"""HG4: no billed Anthropic/OpenAI use, allow-listed model routes, clean child environments."""
import ast
import ipaddress
import json
import math
import plistlib
import re
import shlex
import tempfile
from datetime import datetime, timedelta
from pathlib import Path

from verify import checklib
from verify.ctx import Ctx, Shared

DENY = ("api.anthropic.com", "api.openai.com")
# subscription CLIs, loopback proxies (Claude 11455, Codex 11456, Gemini 11458, Ollama 11434), the approved DeepSeek lane
ALLOW = frozenset({"claude-cli-oauth", "codex-cli-oauth", "agy-cli", "grok-subscription", "jev-mcp",
                   "127.0.0.1:11455", "127.0.0.1:11456", "127.0.0.1:11458", "127.0.0.1:11434",
                   "localhost:11455", "localhost:11456", "localhost:11458", "localhost:11434", "api.deepseek.com"})
BILLED_KEYS = ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "ANTHROPIC_AUTH_TOKEN")
DEST_KEYS = {"host", "hosts", "endpoint", "endpoints", "endpoint_hosts", "url", "base_url", "api_base", "destination"}
URL_RX = re.compile(r"https?://api\.(?:anthropic|openai)\.com", re.I)
HOST_LIT = re.compile(r"^\s*(?:https?://)?api\.(?:anthropic|openai)\.com(?::\d+)?(?:/\S*)?\s*$", re.I)
DENY_NAME = re.compile(r"^_?(?:DENY|HOST_DENY|DENY_HOSTS|(?:DENIED|BILLED|FORBIDDEN|BANNED)_HOSTS)$", re.I)
SDK = {"Anthropic", "AsyncAnthropic", "OpenAI", "AsyncOpenAI"}
SDK_METHODS = {"create", "acreate", "stream", "parse", "list", "retrieve", "update", "delete", "cancel",
               "complete", "request", "get", "post", "put", "patch", "connect", "generate", "edit", "create_variation",
               "create_and_poll", "create_and_stream", "submit_tool_outputs", "submit_tool_outputs_stream",
               "submit_tool_outputs_and_poll", "poll", "upload", "upload_and_poll", "download", "content", "results",
               "search", "count_tokens"}
REQUEST = SDK | {"get", "post", "put", "patch", "delete", "head", "options", "request", "urlopen", "Request", "connect", "fetch", "send"}
NET = ("requests.", "httpx.", "aiohttp.", "urllib.request.", "urllib3.", "http.client.", "socket.")
CLIENT = {"Client", "AsyncClient", "Session", "ClientSession", "PoolManager", "ProxyManager",
          "HTTPConnection", "HTTPSConnection", "HTTPConnectionPool", "HTTPSConnectionPool"}
CONNECTION = {"HTTPConnection", "HTTPSConnection", "HTTPConnectionPool", "HTTPSConnectionPool"}
TRANSPORT_KEYS = DEST_KEYS | {"proxy", "proxy_url", "proxies", "transport", "http_client", "connector", "mounts"}
INTERPRETER = re.compile(r"(?:python|pypy|node|nodejs|ruby|perl|php|lua|luajit|deno|bun|osascript|pwsh)(?:\d+(?:\.\d+)*)?")
MODEL_PATH = re.compile(r"/(?:v\d+(?:beta\d*)?(?:/?$|/(?:chat/completions|completions|responses|messages|embeddings|models|"
                        r"images|audio|batches|fine_tuning|assistants|threads|moderations)(?:[/?#]|$))|"
                        r"api/(?:chat|generate|embed(?:dings)?)(?:[/?#]|$))", re.I)


def _bare(h: str) -> str:
    h = h.strip().lower()
    h = re.sub(r"^[a-z][a-z0-9+.-]*://", "", h)
    return h.split("/")[0]


def _denied(h: str) -> bool:
    b = _bare(h).split(":")[0]
    return any(b == d or b.endswith("." + d) for d in DENY) or bool(URL_RX.search(h))


def _dests(o, out: list, destination=False) -> None:
    """Every value under a destination-named key, anywhere in a row."""
    if isinstance(o, dict):
        if destination and not o:
            out.append("<invalid destination>")
        for k, v in o.items():
            _dests(v, out, destination or str(k).lower() in DEST_KEYS)
    elif isinstance(o, list):
        for v in o:
            _dests(v, out, destination)
    elif destination:
        out.append(o if isinstance(o, str) else "<invalid destination>")


def _py_hits(src: str) -> list[str]:
    """Trace scoped assignments, imported callees and configured clients without executing source."""
    try:
        tree = ast.parse(src)
    except SyntaxError as exc:
        return [f"unparsable: {exc.msg}"]
    skip: set[int] = set()
    for n in ast.walk(tree):
        if isinstance(n, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)) and n.body and isinstance(n.body[0], ast.Expr) \
                and isinstance(n.body[0].value, ast.Constant) and isinstance(n.body[0].value.value, str):
            skip.add(id(n.body[0].value))
        if isinstance(n, (ast.Assign, ast.AnnAssign)):
            tg = n.targets if isinstance(n, ast.Assign) else [n.target]
            names = [t.id if isinstance(t, ast.Name) else getattr(t, "attr", "") for t in tg]
            if n.value is None:
                continue
            value = n.value
            if isinstance(value, ast.Call) and isinstance(value.func, ast.Name) and value.func.id in {"frozenset", "set", "tuple", "list"} \
                    and len(value.args) == 1 and not value.keywords:
                value = value.args[0]
            if names and all(DENY_NAME.fullmatch(x) for x in names) and isinstance(value, (ast.Tuple, ast.List, ast.Set)) \
                    and value.elts and all(isinstance(c, ast.Constant) and isinstance(c.value, str) and _denied(c.value) for c in value.elts):
                skip.update(id(c) for c in value.elts)
    hits = []
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in skip and (HOST_LIT.match(n.value) or URL_RX.search(n.value)):
            hits.append(f"line {n.lineno}: denied host literal")
    # Abstract values: possible qualified callees, possible strings (None = unknown), denied provenance.
    unknown = (frozenset(), frozenset({None}), False)
    budget = 100_000

    class ProofLimit(Exception):
        pass

    def charge(work=1):
        nonlocal budget
        budget -= work
        if budget < 0:
            raise ProofLimit

    def tainted(value):
        return value[2] or any(isinstance(s, str) and _denied(s) for s in value[1])

    def join(*values):
        charge(1 + sum(len(v[0]) + len(v[1]) for v in values))
        return (frozenset().union(*(v[0] for v in values)), frozenset().union(*(v[1] for v in values)),
                any(tainted(v) for v in values)) if values else unknown

    def concat(a, b):
        # Bound the abstract product; lost precision must still fail at a request sink.
        if len(a[1]) * len(b[1]) > 256:
            return (frozenset(), unknown[1], True)
        strings = frozenset(x + y if isinstance(x, str) and isinstance(y, str) else None for x in a[1] for y in b[1])
        return (frozenset(), strings, tainted(a) or tainted(b) or any(isinstance(s, str) and _denied(s) for s in strings))

    class Scan(ast.NodeVisitor):
        def __init__(self):
            self.env = {}
            self.frames, self.local, self.returns = [], set(), []
            self.owners = {}
            self.functions, self.called, self.active = {}, set(), set()
            self.mappings = {}
            self.sequences = {}
            self.clients = {}
            self.imports = set()
            self.allocations = 0

        def client_keys(self, value):
            return {p.split("()@", 1)[0] + "()@" + p.split("()@", 1)[1].split(".", 1)[0]
                    for p in value[0] if "()@" in p}

        def endpoint(self, value):
            keys = self.client_keys(value)
            if not keys:
                return value
            base = join(*(self.clients.get(k, unknown) for k in keys),
                        *([value] if any("()@" not in p for p in value[0]) else []))
            return (value[0], base[1], tainted(base))

        def mapping(self, items):
            key = f"mapping@{len(self.mappings)}"
            self.mappings[key] = items
            value = join(*items.values())
            return (frozenset({key}), value[1], value[2])

        def sequence(self, items):
            key = f"sequence@{len(self.sequences)}"
            self.sequences[key] = tuple(items)
            value = join(*items)
            return (frozenset({key}), value[1], value[2])

        def iterated(self, value):
            return join(*(join(*self.sequences[p]) if p in self.sequences else value for p in value[0])) if value[0] else value

        def unpack(self, value):
            maps = [self.mappings[p] for p in value[0] if p in self.mappings]
            if not maps or len(maps) != len(value[0]):
                return {None: join(value, unknown)}
            return {k: join(*(m.get(k, unknown) for m in maps)) for k in set().union(*maps)}

        def snapshot(self):
            charge(1 + len(self.local))
            if self.frames:
                self.frames[-1].clear()
                for k in self.local:
                    if k in self.env:
                        self.owners.get(k, self.frames[-1])[k] = self.env[k]

        def owner(self, name):
            return self.owners.get(name, next((f for f in reversed(self.frames) if name in f), None))

        def cells(self):
            charge(1 + len(self.clients) + sum(len(captured) for _, captured, _ in self.functions.values()))
            self.snapshot()
            frames = {id(f): f for f in self.frames}
            frames.update((id(f), f) for _, captured, _ in self.functions.values() for f in captured)
            frames[id(self.clients)] = self.clients
            return {key: (f, dict(f)) for key, f in frames.items()}

        def restore_cells(self, state):
            for frame, values in state.values():
                frame.clear()
                frame.update(values)

        def merge_cells(self, *states):
            for key in set().union(*states):
                frame = next(s[key][0] for s in states if key in s)
                values = [s.get(key, (None, {}))[1] for s in states]
                merged = {k: join(*(v[k] for v in values if k in v)) if frame is self.clients else
                          join(*(v.get(k, unknown) for v in values)) for k in set().union(*values)}
                frame.clear()
                frame.update(merged)

        def scope(self, body, inherited, bindings=None, parents=()):
            saved = self.env, self.frames, self.local, self.returns, self.owners
            self.env = dict(inherited, **(bindings or {}))
            self.frames, self.local, self.returns = [*parents, {}], set(bindings or {}), []
            self.owners = {}
            pending = list(body)
            while pending:
                node = pending.pop()
                if isinstance(node, (ast.Global, ast.Nonlocal)):
                    for name in node.names:
                        owner = self.frames[0] if isinstance(node, ast.Global) else next(
                            (f for f in reversed(parents[1:]) if name in f), None)
                        if owner is None:
                            hits.append("scope binding owner is unresolved")
                        else:
                            self.owners[name] = owner
                            self.env[name] = owner.get(name, unknown)
                elif not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda)):
                    pending.extend(ast.iter_child_nodes(node))
            for stmt in body:
                self.visit(stmt)
            self.snapshot()
            result = join(*self.returns)
            self.env, self.frames, self.local, self.returns, self.owners = saved
            for frame in self.frames:
                self.env.update((k, v) for k, v in frame.items() if self.owner(k) is frame)
            return result

        def define(self, n):
            positional = [*n.args.posonlyargs, *n.args.args]
            defaults = {a.arg: self.value(d) for a, d in zip(positional[len(positional) - len(n.args.defaults):], n.args.defaults)}
            defaults.update((a.arg, self.value(d)) for a, d in zip(n.args.kwonlyargs, n.args.kw_defaults) if d is not None)
            self.snapshot()
            key = f"local@{len(self.functions)}"
            self.functions[key] = n, tuple(self.frames), defaults
            return (frozenset({key}), unknown[1], False)

        def invoke(self, key, args=(), kws=None, spread=False):
            self.called.add(key)
            self.snapshot()
            fn, frames, defaults = self.functions[key]
            inherited = {}
            for frame in frames:
                inherited.update(frame)
            positional = [*fn.args.posonlyargs, *fn.args.args]
            params = [*positional, *fn.args.kwonlyargs,
                      *([fn.args.vararg] if fn.args.vararg else []), *([fn.args.kwarg] if fn.args.kwarg else [])]
            bindings = {a.arg: defaults.get(a.arg, unknown) for a in params}
            bindings.update((a.arg, v) for a, v in zip(positional, args))
            bindings.update((k, v) for k, v in (kws or {}).items() if k in bindings)
            if fn.args.vararg:
                bindings[fn.args.vararg.arg] = join(*args[len(positional):])
            if fn.args.kwarg:
                bindings[fn.args.kwarg.arg] = self.mapping({k: v for k, v in (kws or {}).items() if k not in bindings})
            if spread or None in (kws or {}):
                bindings = {k: join(v, *args, *(kws or {}).values()) for k, v in bindings.items()}
            context = key, tuple(sorted(inherited.items())), tuple(sorted(bindings.items()))
            if context in self.active:
                return join(*args, *(kws or {}).values())
            if len(self.active) >= 32:
                hits.append("local call depth exceeds static proof limit")
                return (frozenset(), unknown[1], True)
            self.active.add(context)
            body = [ast.Return(value=fn.body)] if isinstance(fn, ast.Lambda) else fn.body
            result = self.scope(body, inherited, bindings, frames)
            self.active.remove(context)
            return result

        def bind(self, target, value):
            if isinstance(target, ast.Name):
                self.env[target.id] = value
                self.local.add(target.id)
            elif isinstance(target, (ast.Tuple, ast.List)):
                sequences = [self.sequences[p] for p in value[0] if p in self.sequences]
                star = next((i for i, t in enumerate(target.elts) if isinstance(t, ast.Starred)), None)
                for i, t in enumerate(target.elts):
                    elements = []
                    for items in sequences:
                        if len(items) != len(target.elts) and (star is None or len(items) < len(target.elts) - 1):
                            elements.append(join(value, unknown))
                        elif i == star:
                            elements.append(self.sequence(items[i:len(items) - len(target.elts) + i + 1]))
                        else:
                            elements.append(items[i if star is None or i < star else len(items) - len(target.elts) + i])
                    if not sequences or len(sequences) != len(value[0]):
                        elements.append(join(value, unknown))
                    self.bind(t, join(*elements))
            elif isinstance(target, ast.Starred):
                self.bind(target.value, value)
            elif isinstance(target, ast.Attribute):
                if target.attr in DEST_KEYS:
                    old = self.value(target.value)
                    keys = self.client_keys(old)
                    for key in keys:
                        self.clients[key] = value if len(keys) == 1 else join(self.clients.get(key, unknown), value)
                    if not keys:
                        charge(len(old[0]) * len(self.imports))
                        if any(p not in {"openai", "anthropic"} and
                               any(p == imported or p.startswith(imported + ".") for imported in self.imports)
                               for p in old[0]):
                            hits.append(f"line {target.lineno}: imported client endpoint mutation lacks identity proof")
                self.env[ast.unparse(target)] = value
                self.local.add(ast.unparse(target))
                for p in self.value(target.value)[0] & {"openai", "anthropic"}:
                    self.env[p + "." + target.attr] = value
                    self.local.add(p + "." + target.attr)
            elif isinstance(target, ast.Subscript):
                base = self.value(target.value)
                self.value(target.slice)
                for p in base[0]:
                    if p in self.mappings:
                        self.mappings[p][None] = join(value, unknown)
                    if p in self.sequences:
                        self.sequences[p] = tuple(join(v, value, unknown) for v in self.sequences[p])

        def value(self, n):
            charge()
            if isinstance(n, ast.Name):
                return self.env.get(n.id, (frozenset({n.id}), unknown[1], False))
            if isinstance(n, ast.Constant):
                return (frozenset(), frozenset({n.value if type(n.value) in {str, int} else None}),
                        isinstance(n.value, str) and _denied(n.value))
            if isinstance(n, ast.Attribute):
                base = self.endpoint(self.value(n.value))
                if n.attr in DEST_KEYS and self.client_keys(base):
                    return (frozenset(), base[1], base[2])
                if ast.unparse(n) in self.env:
                    return self.env[ast.unparse(n)]
                return (frozenset(p + "." + n.attr for p in base[0]), base[1], base[2])
            if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Add):
                return concat(self.value(n.left), self.value(n.right))
            if isinstance(n, ast.JoinedStr):
                value = (frozenset(), frozenset({""}), False)
                for part in n.values:
                    value = concat(value, self.value(part))
                return value
            if isinstance(n, ast.FormattedValue):
                value = self.value(n.value)
                return value if n.format_spec is None and n.conversion in {-1, 115} else (value[0], unknown[1], tainted(value))
            if isinstance(n, ast.NamedExpr):
                v = self.value(n.value)
                self.bind(n.target, v)
                return v
            if isinstance(n, ast.BoolOp):
                result = self.value(n.values[0])
                for part in n.values[1:]:
                    before, cells = dict(self.env), self.cells()
                    result = join(result, self.value(part))
                    self.merge(before, self.env)
                    self.merge_cells(cells, self.cells())
                return result
            if isinstance(n, ast.IfExp):
                self.value(n.test)
                before, cells = dict(self.env), self.cells()
                yes = self.value(n.body)
                yes_env, yes_cells = self.env, self.cells()
                self.env = dict(before)
                self.restore_cells(cells)
                no = self.value(n.orelse)
                no_cells = self.cells()
                self.merge(yes_env, self.env)
                self.merge_cells(yes_cells, no_cells)
                return join(yes, no)
            if isinstance(n, ast.Lambda):
                return self.define(n)
            if isinstance(n, ast.Dict):
                items = {}
                for key, node in zip(n.keys, n.values):
                    value = self.value(node)
                    if key is None:
                        items.update(self.unpack(value))
                    else:
                        keys = self.value(key)[1]
                        if len(keys) == 1 and all(isinstance(k, str) for k in keys):
                            items[next(iter(keys))] = value
                        else:
                            items[None] = join(value, unknown)
                return self.mapping(items)
            if isinstance(n, (ast.Tuple, ast.List)):
                items = [self.value(x) for x in n.elts]
                return join(*items, unknown) if any(isinstance(x, ast.Starred) for x in n.elts) else self.sequence(items)
            if isinstance(n, ast.Starred):
                return self.iterated(self.value(n.value))
            if isinstance(n, ast.Subscript):
                base, key = self.value(n.value), self.value(n.slice)
                if base[0] and all(p in self.sequences for p in base[0]):
                    return join(*(self.sequences[p][i] if type(i) is int and -len(self.sequences[p]) <= i < len(self.sequences[p])
                                  else join(base, unknown) for p in base[0] for i in key[1]))
                if base[0] and all(p in self.mappings for p in base[0]):
                    items = self.unpack(base)
                    return join(*(items.get(k, unknown) for k in key[1]), *([items[None]] if None in items else []))
                return join(base, unknown)
            if isinstance(n, (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)):
                saved = self.env
                self.env = dict(saved)
                for g in n.generators:
                    self.bind(g.target, self.iterated(self.value(g.iter)))
                    for condition in g.ifs:
                        self.value(condition)
                v = join(*(self.value(x) for x in ([n.key, n.value] if isinstance(n, ast.DictComp) else [n.elt])))
                self.env = saved
                return v
            if isinstance(n, ast.Call):
                fn = self.value(n.func)
                args = [self.value(a) for a in n.args]
                kws = {}
                for k in n.keywords:
                    value = self.value(k.value)
                    kws.update({k.arg: value} if k.arg is not None else self.unpack(value))
                passed = join(*args, *kws.values())
                transport = join(*(v for k, v in kws.items() if k in TRANSPORT_KEYS or k is None))
                headers = self.unpack(kws["headers"]) if "headers" in kws else {}
                transport = join(transport, *(v for k, v in headers.items() if k is None or k.lower() in {"host", ":authority"}))
                local = [self.invoke(p, args, kws, any(isinstance(a, ast.Starred) for a in n.args))
                         for p in fn[0] if p in self.functions]
                fn = self.endpoint(fn)
                sdk = any(p in SDK or p in {f"{m}.{s}" for m in ("openai", "anthropic") for s in SDK} for p in fn[0])
                client = sdk or any(p.startswith(NET) and p.rsplit(".", 1)[-1] in CLIENT for p in fn[0])
                sdk_method = any("()@" in p and p.split("()@", 1)[0].rsplit(".", 1)[-1] in SDK for p in fn[0])
                modules = {p.split(".", 1)[0] for p in fn[0] if p.startswith(("openai.", "anthropic."))
                           and "()@" not in p and p.rsplit(".", 1)[-1] in SDK_METHODS}
                request = sdk_method or bool(modules) or any(p.startswith(NET) and p.rsplit(".", 1)[-1] in REQUEST for p in fn[0])
                base = kws.get("base_url", unknown)
                if any(p.startswith(NET) and p.rsplit(".", 1)[-1] in {"ProxyManager", "ClientSession"} for p in fn[0]):
                    base = kws.get("base_url", kws.get("proxy_url", args[0] if args else unknown))
                connections = {p.rsplit(".", 1)[-1] for p in fn[0] if p.startswith(NET)
                               and p.rsplit(".", 1)[-1] in CONNECTION}
                if connections:
                    host = kws.get("host", args[0] if args else unknown)
                    schemes = frozenset("https://" if p.startswith("HTTPS") else "http://" for p in connections)
                    base = concat((frozenset(), schemes, False), host)
                    if "port" in kws or len(args) > 1:
                        port = kws.get("port", args[1] if len(args) > 1 else unknown)
                        suffix = (frozenset(), frozenset(":" + str(s) if type(s) is int or isinstance(s, str) and s.isdecimal()
                                                         else None for s in port[1]), port[2])
                        base = concat(base, suffix)
                if None in kws:
                    base = join(base, kws[None], unknown)
                endpoint = join(*(self.env.get(m + ".base_url", unknown) for m in modules)) if modules else fn if sdk_method else base
                if (sdk or sdk_method or modules) and (tainted(endpoint) or not endpoint[1]
                        or any(not isinstance(s, str) or not s.startswith(("http://", "https://"))
                               or _bare(s) not in ALLOW for s in endpoint[1])):
                    hits.append(f"line {n.lineno}: SDK endpoint is not proven allow-listed")
                if (client or request) and (tainted(fn) or tainted(base) or tainted(transport)):
                    hits.append(f"line {n.lineno}: deny-list value reaches a request")
                if request and not sdk:
                    pos = 1 if any(p.rsplit(".", 1)[-1] == "request" or p in {"requests.Request", "httpx.Request"}
                                   for p in fn[0]) else 0
                    destination = endpoint if sdk_method or modules else next((kws[k] for k in ("url", "host", "endpoint") if k in kws),
                                                                              args[pos] if len(args) > pos else unknown)
                    if None in kws and not (sdk_method or modules):
                        destination = join(destination, kws[None], unknown)
                    if any(isinstance(s, str) and s.startswith("/") for s in destination[1]):
                        destination = concat(fn, destination)
                    payload = join(*(v for k, v in kws.items() if k in {"body", "json", "data"}), *args[pos + 1:])
                    model_request = any(isinstance(s, str) and (MODEL_PATH.search(s) or re.search(r'"model"\s*:', s))
                                        for s in (*destination[1], *payload[1])) or "model" in self.unpack(payload)
                    if model_request and any(not isinstance(s, str) or _bare(s) not in ALLOW for s in destination[1]):
                        hits.append(f"line {n.lineno}: model endpoint is not proven allow-listed")
                    if tainted(destination):
                        hits.append(f"line {n.lineno}: deny-list destination reaches a request")
                    if not destination[1] or any(not isinstance(s, str) for s in destination[1]):
                        hits.append(f"line {n.lineno}: request destination is unresolved")
                if client:
                    self.allocations += 1
                    keys = frozenset(f"{p}()@{n.lineno}:{n.col_offset}#{self.allocations}" for p in fn[0])
                    endpoint = (frozenset(), base[1], tainted(base) or tainted(transport))
                    for key in keys:
                        self.clients[key] = endpoint
                    return (keys, endpoint[1], endpoint[2])
                if local:
                    return join(*local)
                if not client and not request:
                    # Opaque calls may mutate a mapping or an alias passed to them.
                    for v in (fn, *args, *kws.values()):
                        for p in v[0]:
                            key = p.split(".", 1)[0]
                            if key in self.mappings:
                                self.mappings[key][None] = unknown
                            if key in self.sequences:
                                self.sequences[key] = tuple(join(v, unknown) for v in self.sequences[key])
                return (frozenset(), unknown[1], passed[2])
            return join(*(self.value(c) for c in ast.iter_child_nodes(n))) if n is not None else unknown

        def visit(self, n):
            charge()
            return self.value(n) if isinstance(n, ast.expr) else super().visit(n)

        def visit_Assign(self, n):
            value = self.value(n.value)
            for target in n.targets:
                self.bind(target, value)

        def visit_AnnAssign(self, n):
            if n.value is not None:
                self.bind(n.target, self.value(n.value))

        def visit_AugAssign(self, n):
            combine = concat if isinstance(n.op, ast.Add) else join
            self.bind(n.target, combine(self.value(n.target), self.value(n.value)))

        def visit_Import(self, n):
            for alias in n.names:
                name = alias.name if alias.asname else alias.name.split(".")[0]
                self.env[alias.asname or name] = (frozenset({name}), unknown[1], False)
                self.imports.add(name)
                self.local.add(alias.asname or name)

        def visit_ImportFrom(self, n):
            for alias in n.names:
                self.env[alias.asname or alias.name] = (frozenset({f"{n.module}.{alias.name}"}), unknown[1], False)
                self.imports.add(f"{n.module}.{alias.name}")
                self.local.add(alias.asname or alias.name)

        def visit_FunctionDef(self, n):
            for d in n.decorator_list:
                self.value(d)
            self.bind(ast.Name(id=n.name), self.define(n))

        def visit_Return(self, n):
            self.returns.append(self.value(n.value))

        visit_AsyncFunctionDef = visit_FunctionDef

        def visit_ClassDef(self, n):
            bases = join(*(self.value(base) for base in n.bases))
            self.snapshot()
            self.scope(n.body, self.env, parents=self.frames)
            sdk = frozenset(p for p in bases[0] if p in SDK or p in {f"{m}.{s}" for m in ("openai", "anthropic") for s in SDK})
            self.bind(ast.Name(id=n.name), (sdk, unknown[1], bases[2]) if sdk else unknown)

        def merge(self, a, b):
            self.env = {k: join(a.get(k, unknown), b.get(k, unknown)) for k in a.keys() | b.keys()}

        def visit_If(self, n):
            self.value(n.test)
            before = dict(self.env)
            cells = self.cells()
            for stmt in n.body:
                self.visit(stmt)
            yes_cells = self.cells()
            yes, self.env = self.env, dict(before)
            self.restore_cells(cells)
            for stmt in n.orelse:
                self.visit(stmt)
            no_cells = self.cells()
            self.merge(yes, self.env)
            self.merge_cells(yes_cells, no_cells)

        def visit_Match(self, n):
            subject = self.value(n.subject)
            before, branches = dict(self.env), []
            cells, cell_branches = self.cells(), []

            def irrefutable(pattern):
                return (isinstance(pattern, ast.MatchAs) and (pattern.pattern is None or irrefutable(pattern.pattern))
                        or isinstance(pattern, ast.MatchOr) and any(irrefutable(p) for p in pattern.patterns))

            for case in n.cases:
                self.env = dict(before)
                self.restore_cells(cells)
                self.value(case.pattern)
                for pattern in ast.walk(case.pattern):
                    name = getattr(pattern, "name", None) or getattr(pattern, "rest", None)
                    if name:
                        self.bind(ast.Name(id=name), subject if pattern is case.pattern and isinstance(pattern, ast.MatchAs) else unknown)
                if case.guard is not None:
                    self.value(case.guard)
                    before = {k: join(before.get(k, unknown), self.env.get(k, unknown)) for k in before.keys() | self.env.keys()}
                    self.merge_cells(cells, self.cells())
                    cells = self.cells()
                for stmt in case.body:
                    self.visit(stmt)
                branches.append(self.env)
                cell_branches.append(self.cells())
            if not any(case.guard is None and irrefutable(case.pattern) for case in n.cases):
                branches.append(before)
                cell_branches.append(cells)
            self.env = {k: join(*(branch.get(k, unknown) for branch in branches)) for k in set().union(*branches)}
            self.merge_cells(*cell_branches)

        def loop(self, n, value=None):
            # Iterate loop-carried values to a fixed point; widen growth to unknown.
            changed = set()
            for _ in range(16):
                before = dict(self.env)
                cells = self.cells()
                if value is None:
                    self.value(n.test)
                else:
                    self.bind(n.target, value)
                for stmt in n.body:
                    self.visit(stmt)
                self.merge(before, self.env)
                self.merge_cells(cells, self.cells())
                after = self.cells()
                changed = {k for k in before.keys() | self.env.keys() if before.get(k) != self.env.get(k)}
                if not changed and {k: v for k, (_, v) in cells.items()} == {k: v for k, (_, v) in after.items()}:
                    break
            else:
                for k in changed:
                    v = self.env[k]
                    self.env[k] = (v[0], unknown[1], tainted(v))
                for key, (frame, values) in after.items():
                    for k, v in values.items():
                        if cells.get(key, (None, {}))[1].get(k) != v:
                            frame[k] = (v[0], unknown[1], tainted(v))
                # Check sinks once more with the widened state.
                if value is None:
                    self.value(n.test)
                for stmt in n.body:
                    self.visit(stmt)
            for stmt in n.orelse:
                self.visit(stmt)

        def visit_For(self, n):
            self.loop(n, self.iterated(self.value(n.iter)))

        visit_AsyncFor = visit_For

        def visit_While(self, n):
            self.loop(n)

        def visit_Try(self, n):
            before = dict(self.env)
            cells = self.cells()
            for stmt in n.body:
                self.visit(stmt)
            self.merge(before, self.env)
            self.merge_cells(cells, self.cells())
            possible = dict(self.env)
            possible_cells = self.cells()
            for stmt in n.orelse:
                self.visit(stmt)
            completed = dict(self.env)
            completed_cells = self.cells()
            for handler in n.handlers:
                self.env = dict(possible)
                self.restore_cells(possible_cells)
                self.visit(handler)
                completed = {k: join(completed.get(k, unknown), self.env.get(k, unknown))
                             for k in completed.keys() | self.env.keys()}
                self.merge_cells(completed_cells, self.cells())
                completed_cells = self.cells()
            self.env = completed
            self.restore_cells(completed_cells)
            for stmt in n.finalbody:
                self.visit(stmt)

        visit_TryStar = visit_Try

        def visit_With(self, n):
            for item in n.items:
                self.bind(item.optional_vars, self.value(item.context_expr))
            for stmt in n.body:
                self.visit(stmt)

        visit_AsyncWith = visit_With

    scan = Scan()
    try:
        scan.scope(tree.body, {})
        # Uncalled entry points still need a static scan; invoked closures use only their call-site cells.
        while pending := [key for key in scan.functions if key not in scan.called]:
            for key in pending:
                if key not in scan.called:
                    scan.invoke(key)
    except (ProofLimit, RecursionError):
        # Fresh mappings in nested loops and recursive closures may never converge.
        hits.append("Python static proof limit exceeded; source safety is unproven")
    return hits


def _js_hits(src):
    """Check constructed request destinations and SDK endpoints without executing JavaScript."""
    hits = [f"line {i}: denied host literal" for i, line in enumerate(src.splitlines(), 1) if URL_RX.search(line)]
    lexer = re.compile(r'''(?P<comment>//[^\n]*|/\*[\s\S]*?\*/)|"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|`(?:\\.|[^`\\])*`|[\w$]+|\.\.\.|[^\s]''')
    lexed = [m for m in lexer.finditer(src) if m.lastgroup != "comment"]
    tokens = [m[0] for m in lexed]
    code, aliases, namespaces = " ".join(tokens), set(SDK), set()
    for m in re.finditer(r'''\bimport\s+([^;]*?)\s+from\s+(['"])(?:openai|@anthropic-ai/sdk)\2''', code):
        clause = m[1]
        default = re.match(r"([\w$]+)", clause)
        if default:
            aliases.add(default[1])
        namespace = re.search(r"\*\s+as\s+([\w$]+)", clause)
        if namespace:
            namespaces.add(namespace[1])
        for name in re.finditer(r"\b(" + "|".join(sorted(SDK | {"default"})) + r")\b(?:\s+as\s+([\w$]+))?", clause):
            aliases.add(name[2] or name[1])
    for m in re.finditer(r'''\b([\w$]+)\s*=\s*require\s*\(\s*(['"])(?:openai|@anthropic-ai/sdk)\2\s*\)''', code):
        aliases.add(m[1])
        namespaces.add(m[1])
    for m in re.finditer(r'''\{([^{}]*)\}\s*=\s*require\s*\(\s*(['"])(?:openai|@anthropic-ai/sdk)\2\s*\)''', code):
        for name in re.finditer(r"\b(" + "|".join(sorted(SDK | {"default"})) + r")\b(?:\s*:\s*([\w$]+))?", m[1]):
            aliases.add(name[2] or name[1])
    assignments = re.findall(r"\b([\w$]+)\s*=\s*([\w$]+)(?:\s*\.\s*([\w$]+))?", code)
    while True:
        added = {name for name, root, attr in assignments if root in aliases and not attr
                 or root in namespaces and attr in SDK | {"default"}}
        if added <= aliases:
            break
        aliases.update(added)
    pairs, stack = {}, []
    for i, token in enumerate(tokens):
        if token in {"(", "[", "{"}:
            stack.append(i)
        elif token in {")", "]", "}"}:
            if stack and tokens[stack[-1]] == {")": "(", "]": "[", "}": "{"}[token]:
                pairs[stack.pop()] = i

    def literal(token):
        try:
            return ast.literal_eval(token) if token.startswith(("'", '"')) else None
        except (ValueError, SyntaxError):
            return None

    values = {}

    def concatenate(a, b):
        return {x + y if isinstance(x, str) and isinstance(y, str) else None for x in a for y in b}

    def evaluate(parts):
        if not parts:
            return {None}
        depth, top = 0, []
        for k, t in enumerate(parts):
            if depth == 0:
                top.append(k)
            depth += (t in {"(", "[", "{"}) - (t in {")", "]", "}"})
        if top == [0] and parts[0] == "(" and parts[-1] == ")":
            return evaluate(parts[1:-1])
        plus = [k for k in top if parts[k] == "+"]
        if plus:
            result, start = {""}, 0
            for end in [*plus, len(parts)]:
                result = concatenate(result, evaluate(parts[start:end]))
                start = end + 1
            return result
        if len(parts) != 1:
            return {None}
        token = parts[0]
        if token.startswith("`"):
            result = {""}
            for segment in re.split(r"(\$\{[^{}]*\})", token[1:-1]):
                part = evaluate([m[0] for m in lexer.finditer(segment[2:-1])]) if segment.startswith("${") else {segment}
                result = concatenate(result, part)
            return result
        text = literal(token)
        return {text} if isinstance(text, str) else values.get(token, {None})

    def expression_end(start, limit):
        k = start
        while k < limit:
            if tokens[k] in {";", ",", ")", "]", "}", "const", "let", "var", "return"}:
                break
            if k > start and "\n" in src[lexed[k - 1].end():lexed[k].start()] \
                    and tokens[k - 1] not in {"+", "=", ".", "?", ":"} and tokens[k] not in {"+", ".", "(", "?"}:
                break
            k = pairs.get(k, k) + 1
        return k

    references, clients, objects, constructed = {}, {}, {}, {}

    def split_args(start, end):
        parts, k, begin = [], start, start
        while k < end:
            if tokens[k] == ",":
                parts.append((begin, k))
                begin = k + 1
            k = pairs.get(k, k) + 1
        return [*parts, (begin, end)] if begin < end else parts

    def properties(start, end, literal_only=False):
        if end - start == 1:
            return {None: {None}} if literal_only else objects.get(tokens[start], {None: {None}})
        if tokens[start:start + 1] != ["{"] or pairs.get(start) != end - 1:
            return {None: {None}}
        result = {}
        for a, b in split_args(start + 1, end - 1):
            key = literal(tokens[a]) or tokens[a]
            if tokens[a + 1:a + 2] != [":"] or key in {"...", "["} or key in result:
                result[None] = {None}
            else:
                result[key] = ({literal(tokens[a + 2])} if b - a == 3 else {None}) if literal_only else evaluate(tokens[a + 2:b])
        return result

    def validate(endpoint):
        if not endpoint or any(not isinstance(s, str) or not s.startswith(("http://", "https://"))
                               or _denied(s) or _bare(s) not in ALLOW for s in endpoint):
            hits.append("SDK endpoint is not proven allow-listed")

    def construct(i):
        if i in constructed:
            return constructed[i]
        j, path = i + 2, [tokens[i + 1]]
        while j + 1 < len(tokens) and tokens[j] == ".":
            path.append(tokens[j + 1])
            j += 2
        if not (path[0] in aliases and len(path) == 1 or path[-1] in SDK
                or path[0] in namespaces and path[-1] == "default"):
            return set(), j
        args = split_args(j + 1, pairs[j]) if j in pairs else []
        options = properties(*args[0], literal_only=True) if len(args) == 1 else {None: {None}}
        endpoint = options.get("baseURL", {None}) | options.get(None, set())
        validate(endpoint)
        clients[i] = endpoint
        constructed[i] = {(i, "")}, pairs.get(j, j) + 1
        return constructed[i]

    def access(i, end):
        if i >= end:
            return set(), i
        if tokens[i] == "new" and i + 1 < end:
            refs, j = construct(i)
        elif tokens[i] == "(" and i in pairs:
            refs, _ = access(i + 1, pairs[i])
            j = pairs[i] + 1
        else:
            refs, j = references.get(tokens[i], set()), i + 1
        while j < end:
            if tokens[j] == "." and j + 1 < end:
                names, j = {tokens[j + 1]}, j + 2
            elif tokens[j] == "[" and j in pairs:
                names, j = evaluate(tokens[j + 1:pairs[j]]), pairs[j] + 1
            else:
                break
            refs = {(key, path + "." + (name if isinstance(name, str) else "?"))
                    for key, path in refs for name in names}
        return refs, j

    def ref_value(start, end):
        if tokens[start:start + 4] == ["Object", ".", "assign", "("] and pairs.get(start + 3) == end - 1:
            args = split_args(start + 4, end - 1)
            return ref_value(*args[0]) if args else set()
        refs, j = access(start, end)
        if j == end:
            return refs
        if j in pairs and pairs[j] == end - 1 and refs and all(path.endswith(".bind") for _, path in refs):
            return {(key, path[:-5]) for key, path in refs}
        return set()

    def update(refs, endpoint):
        # Keep all possible mutations: a conditional update must not erase an unsafe path.
        for key, _ in refs:
            clients[key] |= endpoint

    for i, token in enumerate(tokens):
        if token == "new" and i + 1 < len(tokens):
            construct(i)
        if not re.fullmatch(r"[\w$]+", token) or i and tokens[i - 1] == ".":
            continue
        refs, j = access(i, len(tokens))
        augmented = tokens[j:j + 2] == ["+", "="]
        if augmented or tokens[j:j + 1] == ["="] and tokens[j + 1:j + 2] not in (["="], [">"]):
            start = j + (2 if augmented else 1)
            end = expression_end(start, len(tokens))
            value = evaluate(tokens[start:end])
            if j == i + 1:
                values[token] = concatenate(values.get(token, {None}), value) if augmented else value
                references[token] = ref_value(start, end)
                objects[token] = properties(start, end)
            elif refs:
                update({r for r in refs if r[1].rsplit(".", 1)[-1] in {"baseURL", "base_url", "?"}}, value)
            elif token in objects:
                objects[token] = {None: {None}}
        if tokens[j:j + 1] != ["("] or j not in pairs:
            continue
        args = split_args(j + 1, pairs[j])
        if tokens[i:j] == ["Object", ".", "assign"] and args:
            target = ref_value(*args[0])
            for a, b in args[1:]:
                options = properties(a, b)
                update(target, options.get("baseURL", set()) | options.get(None, set()))
            continue
        sdk_request = {r for r in refs if r[1].rsplit(".", 1)[-1] in SDK_METHODS}
        for key, _ in sdk_request:
            validate(clients[key])
        request = token in {"fetch", "Request"} or token in {"window", "globalThis", "axios", "http", "https", "undici", "got"} \
            and tokens[j - 1] in REQUEST
        if request:
            destination = evaluate(tokens[args[0][0]:args[0][1]]) if args else {None}
            if any(isinstance(s, str) and _denied(s) for s in destination):
                hits.append("constructed denied destination reaches a request")
            if not destination or any(not isinstance(s, str) for s in destination):
                hits.append("request destination is unresolved")
            if any(isinstance(s, str) and MODEL_PATH.search(s) and _bare(s) not in ALLOW for s in destination):
                hits.append("model endpoint is not proven allow-listed")
        if not sdk_request and (not refs or not all(path.endswith(".bind") for _, path in refs)):
            for a, b in args:
                update(ref_value(a, b), {None})
    return hits


def _shell_hits(src):
    """Inspect curl/wget destinations; shell expansion and external configs need proof we do not have."""
    hits = [f"line {i}: denied host literal" for i, line in enumerate(src.splitlines(), 1) if URL_RX.search(line)]
    lexer = shlex.shlex(src, posix=True, punctuation_chars="();&|<>\n")
    lexer.whitespace = " \t\r"
    lexer.whitespace_split = True
    lexer.wordchars += "${}"
    try:
        tokens = list(lexer)
    except ValueError:
        return [*hits, "shell source cannot be parsed"]
    takes_value = {"-X", "--request", "-H", "--header", "-d", "--data", "--data-raw", "--data-binary", "--data-urlencode",
                   "-o", "-O", "--output", "--output-document", "-T", "--upload-file", "-u", "--user", "--user-agent",
                   "-A", "--max-time", "--connect-timeout", "--retry", "--retry-delay", "--cacert", "--cert", "--key"}
    flags = {"-s", "-S", "-sS", "-fsS", "-fsSL", "-f", "-L", "-I", "-i", "-v", "-q", "-N", "-k", "-O",
             "--silent", "--show-error", "--fail", "--location", "--head", "--verbose", "--no-check-certificate"}
    for i, token in enumerate(tokens):
        if token.rsplit("/", 1)[-1] not in {"curl", "wget"}:
            continue
        destinations, model, j = [], False, i + 1
        while j < len(tokens) and not all(c in ";&|()<>\n" for c in tokens[j]):
            arg = tokens[j]
            option, equals, value = arg.partition("=")
            if option in {"--url"}:
                if not equals:
                    j += 1
                    value = tokens[j] if j < len(tokens) else ""
                destinations.append(value)
            elif option in flags:
                pass
            elif option in takes_value:
                if not equals:
                    j += 1
                    value = tokens[j] if j < len(tokens) else ""
                if option in {"-H", "--header"} and re.match(r"\s*(?:host|:authority)\s*:", value, re.I):
                    hits.append("shell request authority override is unproven")
                if option in {"-d", "--data", "--data-raw", "--data-binary", "--data-urlencode"} and re.search(r'"model"\s*:', value):
                    model = True
            elif arg.startswith("-"):
                hits.append("shell network option is unproven")
            else:
                destinations.append(arg)
            j += 1
        if not destinations or any(not d or "$" in d or "`" in d or "\\" in d for d in destinations):
            hits.append("shell request destination is unresolved")
        if any(_denied(d) for d in destinations):
            hits.append("denied shell request destination")
        if any((model or MODEL_PATH.search(d)) and _bare(d) not in ALLOW for d in destinations):
            hits.append("shell model endpoint is not proven allow-listed")
    return hits


RESOLVED = re.compile(r"^resolved:\s*(\{.*\})\s*$", re.M)
CONN = re.compile(r"->(\[[0-9a-fA-F:.]+\]|[0-9a-fA-F:.]+):\d+")
PEER = re.compile(r"->(\[[0-9a-fA-F:.]+\]|[0-9a-fA-F:.]+):(\d+)(?=\s|$)")
CAPTURE = re.compile(r"^capture:\s*(\{.*\})\s*$", re.M)
NETWORK = "openmausbot/receipts/d-no-billing-key-no-api-traffic.txt"
SUBSCRIPTION = {
    "api.anthropic.com": {"claude-cli-oauth", "127.0.0.1:11455", "localhost:11455"},
    "api.openai.com": {"codex-cli-oauth", "127.0.0.1:11456", "localhost:11456"},
}


def _route_peers(route, addresses):
    route = _bare(route)
    port = {"claude-cli-oauth": 11455, "codex-cli-oauth": 11456, "agy-cli": 11458}.get(route)
    if route in ALLOW and route.startswith(("127.0.0.1:", "localhost:")):
        port = int(route.rsplit(":", 1)[1])
    peers = {("127.0.0.1", port), ("::1", port)} if port is not None else set()
    for host, routes in SUBSCRIPTION.items():
        if route in routes:
            peers.update((address, 443) for address in addresses[host])
    if route == "api.deepseek.com":
        peers.update((address, 443) for address in addresses.get(route, set()))
    return peers


def _ip(value):
    try:
        address = ipaddress.ip_address(value.strip("[]"))
        return str(address.ipv4_mapped or address) if isinstance(address, ipaddress.IPv6Address) else str(address)
    except ValueError:
        raise ValueError("invalid IP address") from None


def _time(value):
    if not isinstance(value, str):
        raise ValueError("missing timestamp")
    at = datetime.fromisoformat(value)
    if at.tzinfo is None:
        raise ValueError("timestamp needs timezone")
    return at


def _call_window(call):
    # RunHandle.started_at belongs to the job; created_at and duration_s describe this call.
    ended = _time(call.get("call_ended_at", call.get("ended_at", call.get("created_at", call.get("at")))))
    duration = call.get("duration_s")
    if "duration_s" in call and (type(duration) not in {int, float} or not math.isfinite(duration) or duration < 0):
        raise ValueError("invalid call duration")
    began = call.get("call_started_at", call.get("at"))
    if began is not None:
        began = _time(began)
    elif "ended_at" in call:
        began = _time(call.get("started_at"))
    elif duration is not None:
        try:
            began = ended - timedelta(seconds=duration)
        except OverflowError:
            raise ValueError("invalid call duration") from None
    else:
        raise ValueError("missing per-call timing")
    if ended < began or "started_at" in call and _time(call["started_at"]) > began:
        raise ValueError("invalid model call window")
    return began, ended


def _traffic_receipts(ctx):
    """The selected run's network receipts: each lists the addresses the denied
    hosts resolved to and the live connections a tool opened during a turn. Returns (receipts read, connections to a denied
    host's address, [receipt, host, address, count])."""
    hits, n = [], 0
    for f in ctx.files(ctx.A / "openmausbot/receipts", "*.txt"):
        text = ctx.text(ctx.rel(f))
        ctx.sha(ctx.rel(f))
        n += 1
        m = RESOLVED.search(text)
        if not m:
            continue
        try:
            res = json.loads(m.group(1))
        except ValueError:
            hits.append((f.name, "unparsable resolved line", "", 0))
            continue
        peers = [x.strip("[]") for x in CONN.findall(text)]
        for host, addrs in (res.items() if isinstance(res, dict) else []):
            if not _denied(host):
                continue
            for a in addrs if isinstance(addrs, list) else []:
                c = peers.count(a)
                if c:
                    hits.append((f.name, host, a, c))
    return n, hits


def _network_part(ctx):
    """Bind the selected run's receipts to audited model calls and validate every child's policy."""
    bad, count = [], 0
    expected, covered = {}, set()
    for rel in ("data/runs.jsonl", "data/_rehearsal/runs.jsonl"):
        for i, ln in enumerate(ctx.text(rel).splitlines(), 1):
            if not ln.strip():
                continue
            try:
                call = json.loads(ln)
                if not isinstance(call, dict):
                    raise ValueError("invalid run log row")
                if call.get("event") != "model_call":
                    continue
                turn = call.get("turn_id", call.get("run_id"))
                if not isinstance(turn, str) or not turn.strip():
                    raise ValueError("model call has no turn/run identity")
                began, ended = _call_window(call)
                hs = call.get("hosts")
                if not isinstance(hs, list) or not hs or not all(isinstance(h, str) and _bare(h) in ALLOW for h in hs):
                    raise ValueError("model call has no allowed routes")
                expected.setdefault(turn, []).append(((rel, i), began, ended, {_bare(h) for h in hs}))
            except (ValueError, TypeError):
                bad.append(f"{rel}:{i}: model call identity, timing or routes cannot be verified")
    if not expected:
        bad.append("no model calls to bind network evidence")
    required = ctx.rel(ctx.A / NETWORK)
    files = ctx.files(ctx.A / "openmausbot/receipts", "*.txt")
    if not any(ctx.rel(f) == required for f in files):
        bad.append("missing network evidence receipt")
    for f in files:
        text = ctx.text(ctx.rel(f))
        if ctx.rel(f) != required and not (RESOLVED.search(text) or CAPTURE.search(text)):
            continue
        count += 1
        try:
            resolutions = RESOLVED.findall(text)
            captures = CAPTURE.findall(text)
            if len(resolutions) != 1 or len(captures) != 1:
                raise ValueError("missing or ambiguous resolution/capture data")
            res, capture = json.loads(resolutions[0]), json.loads(captures[0])
            if not isinstance(res, dict) or not set(DENY) <= res.keys():
                raise ValueError("both denied hosts need resolutions")
            addresses = {}
            for host, addrs in res.items():
                if not isinstance(addrs, list) or not addrs or not all(isinstance(a, str) for a in addrs):
                    raise ValueError("empty or invalid resolutions")
                addresses[host] = {_ip(a) for a in addrs}
            if not isinstance(capture, dict) or capture.get("complete") is not True \
                    or capture.get("process_tree_complete") is not True or type(capture.get("dropped_samples")) is not int \
                    or capture["dropped_samples"] != 0 or capture.get("errors") != []:
                raise ValueError("incomplete capture or collection errors")
            start, end = (_time(capture[k]) for k in ("started_at", "ended_at"))
            if end <= start:
                raise ValueError("invalid capture window")
            turn = capture.get("turn_id")
            if not isinstance(turn, str) or turn not in expected:
                raise ValueError("capture turn is not a logged model call")
            children, sampled = capture.get("child_pids"), capture.get("sampled_pids")
            if not all(isinstance(ps, list) and ps and all(type(p) is int and p > 0 for p in ps) for ps in (children, sampled)) \
                    or not set(children) <= set(sampled):
                raise ValueError("child/process coverage is incomplete")
            rows, lifetimes = {}, []
            for ln in text.splitlines():
                if ln.strip().startswith("{"):
                    row = json.loads(ln)
                    if not isinstance(row, dict):
                        raise ValueError("invalid child evidence")
                    pid = row.get("child_pid")
                    if type(pid) is not int or pid in rows or row.get("billing_vars_in_child_env") != []:
                        raise ValueError("child environment missing, duplicated or billed")
                    if pid not in sampled or row.get("turn_id") != turn:
                        raise ValueError("child evidence belongs to another process or turn")
                    at = _time(row.get("at", row.get("started_at")))
                    began = _time(row.get("started_at", row.get("at")))
                    ended = _time(row.get("ended_at", row.get("at", row.get("started_at"))))
                    if not start <= began <= at <= ended <= end:
                        raise ValueError("child lifetime is outside the capture window")
                    route = row.get("route", row.get("route_base_url"))
                    auth, billing = row.get("auth"), row.get("billing")
                    if not isinstance(route, str) or _bare(route) not in ALLOW:
                        raise ValueError("child route is not allow-listed")
                    local = _bare(route) in {"127.0.0.1:11434", "localhost:11434"}
                    if not isinstance(auth, dict) or type(auth.get("authenticated")) is not bool \
                            or not isinstance(auth.get("method"), str) or not auth["method"].strip() \
                            or not local and auth["authenticated"] is not True:
                        raise ValueError("child lacks authentication evidence")
                    if not isinstance(billing, dict) or type(billing.get("api_key_present")) is not bool \
                            or type(billing.get("metered")) is not bool:
                        raise ValueError("child lacks billing evidence")
                    if _bare(route) != "api.deepseek.com" and (billing["api_key_present"] or billing["metered"]):
                        raise ValueError("child declares billed use outside the approved metered lane")
                    if any(_bare(route) in routes for routes in SUBSCRIPTION.values()) and auth["method"] != "oauth":
                        raise ValueError("subscription child lacks OAuth authentication")
                    rows[pid] = row
                    lifetimes.append((_bare(route), began, ended))
            if not set(children) <= rows.keys():
                raise ValueError("missing child environment evidence")
            for ln in text.splitlines():
                if "->" not in ln:
                    continue
                peers = PEER.findall(ln)
                pm = re.search(r"\[(\d+)\]", ln)
                if len(peers) != 1 or not pm or int(pm[1]) not in sampled:
                    raise ValueError("unattributed or unparsed connection")
                peer, port = _ip(peers[0][0]), int(peers[0][1])
                row = rows.get(int(pm[1]), {})
                if not row:
                    raise ValueError("connection lacks child policy evidence")
                route = row.get("route", row.get("route_base_url", ""))
                if (peer, port) not in _route_peers(route, addresses):
                    raise ValueError("connection destination is not verified for the allowed route")
                for host in DENY:
                    if peer not in addresses[host]:
                        continue
                    if _bare(route) not in SUBSCRIPTION[host]:
                        raise ValueError("API peer lacks authenticated subscription and unmetered billing evidence")
            matches = {key for key, began, ended, routes in expected[turn] if start <= began <= ended <= end
                       and routes <= {route for route, child_start, child_end in lifetimes
                                      if child_start <= began <= ended <= child_end}}
            if not matches:
                raise ValueError("capture window and child routes do not cover a logged model call")
            covered.update(matches)
        except (ValueError, KeyError, TypeError) as exc:
            bad.append(f"{f.name}: {exc}")
    missing = sum(key not in covered for calls in expected.values() for key, *_ in calls)
    if missing:
        bad.append(f"{missing} logged model calls lack bound network evidence")
    return ("complete network evidence shows no billed API traffic", count > 0 and not bad,
            f"{count} network receipts; " + ("; ".join(bad[:3]) or "clean"))


def _config_part(ctx):
    # The engine does not load dotenv files. Launchd EnvironmentVariables actually reach scheduled children.
    files = ctx.files("02-stack", "**/*.plist")
    bad = []
    for f in files:
        ctx.sha(ctx.rel(f))
        try:
            config = plistlib.loads(f.read_bytes())
            env = config.get("EnvironmentVariables", {})
            argv = config.get("ProgramArguments", [])
            if not isinstance(argv, list) or not all(isinstance(a, str) for a in argv):
                raise ValueError("invalid launchd argv")
            program = config.get("Program", argv[0] if argv else "")
            tokens = list(argv)
            command = [program, *argv[1:]]
            while command and command[0].rsplit("/", 1)[-1] == "env":
                command = command[1:]
                while command:
                    arg = command[0]
                    if arg == "--":
                        command = command[1:]
                        break
                    if arg in {"-S", "--split-string"}:
                        command = shlex.split(command[1]) + command[2:]
                    elif arg.startswith("--split-string=") or arg.startswith("-S"):
                        command = shlex.split(arg.split("=", 1)[1] if arg.startswith("--") else arg[2:]) + command[1:]
                    elif arg in {"-u", "--unset", "-C", "--chdir", "-P"}:
                        command = command[2:]
                    elif arg in {"-i", "--ignore-environment", "-"} or arg.startswith(("--unset=", "--chdir=")):
                        command = command[1:]
                    elif "=" in arg and not arg.startswith("-"):
                        tokens.append(arg)
                        command = command[1:]
                    elif arg.startswith("-"):
                        raise ValueError("unsupported env wrapper option")
                    else:
                        break
            if not command or not command[0]:
                raise ValueError("missing launchd executable")
            program, argv = command[0], command
            if INTERPRETER.fullmatch(program.rsplit("/", 1)[-1]):
                raise ValueError("interpreter child environment is not proven safe")
            if program.rsplit("/", 1)[-1] in {"sh", "bash", "zsh"}:
                for i, arg in enumerate(argv[1:], 1):
                    if arg == "--":
                        break
                    if re.fullmatch(r"-[a-zA-Z]*c[a-zA-Z]*", arg):
                        lexer = shlex.shlex(argv[i + 1], posix=True, punctuation_chars=True)
                        lexer.wordchars += "${}"
                        lexer.whitespace = " \t\r"
                        shell = list(lexer)
                        exporting, env_args = False, False
                        for token in shell:
                            if INTERPRETER.fullmatch(token.rsplit("/", 1)[-1]) or token.rsplit("/", 1)[-1] in {
                                    "sh", "bash", "zsh", "eval", "source", "."} or token.startswith(("-S", "--split-string")):
                                raise ValueError("interpreter child environment is not proven safe")
                            dynamic = "$" in token or "`" in token
                            target = token.split("=", 1)[0]
                            if dynamic and (env_args or "=" not in token or not re.fullmatch(r"[a-zA-Z_][a-zA-Z_0-9]*", target)):
                                raise ValueError("computed shell environment is not proven safe")
                            if token.rsplit("/", 1)[-1] == "env":
                                env_args = True
                            if token in {"export", "declare", "typeset"}:
                                exporting = True
                            elif token and all(c in ";&|()<>\n" for c in token):
                                exporting, env_args = False, False
                            elif exporting and not token.startswith("-"):
                                if not re.fullmatch(r"[a-zA-Z_][a-zA-Z_0-9]*", target) or target in BILLED_KEYS:
                                    raise ValueError("export target is not proven safe")
                        tokens += shell
                        break
            injected = any(t.split("=", 1)[0] in BILLED_KEYS for t in tokens if "=" in t)
            if not isinstance(env, dict) or any(k in env for k in BILLED_KEYS) or injected:
                bad.append(ctx.rel(f))
        except (ValueError, TypeError, AttributeError, IndexError, plistlib.InvalidFileException):
            bad.append(ctx.rel(f))
    return ("effective launchd child configuration contains no billed credential", not bad,
            f"{len(files)} plists; invalid or billed {bad[:3]}")


def _planted_network_part():
    capture = {"complete": True, "process_tree_complete": True, "dropped_samples": 0, "errors": [],
               "started_at": "2026-11-20T12:00:00+00:00", "ended_at": "2026-11-20T12:00:10+00:00",
               "turn_id": "hg4-plant", "child_pids": [1], "sampled_pids": [1]}
    row = {"child_pid": 1, "at": "2026-11-20T12:00:01+00:00", "turn_id": "hg4-plant",
           "billing_vars_in_child_env": [], "route": "claude-cli-oauth",
           "auth": {"method": "oauth", "authenticated": True},
           "billing": {"api_key_present": False, "metered": False}}
    prefix = "resolved: " + json.dumps(dict(zip(DENY, (["192.0.2.1"], ["192.0.2.2"])))) + "\ncapture: " + json.dumps(capture) + "\n"
    connection = "\n  claude[1] 127.0.0.1:1234->192.0.2.1:443 (ESTABLISHED)\n"
    with tempfile.TemporaryDirectory(prefix="hg4-plant-") as root:
        shared = Shared(Path(root), "hg4-plant")
        try:
            ctx = Ctx(shared, "HG4")
            receipt = ctx.A / NETWORK
            receipt.parent.mkdir(parents=True)
            log = ctx.root / "data/runs.jsonl"
            log.parent.mkdir(parents=True)
            log.write_text(json.dumps({"event": "model_call", "run_id": "hg4-plant", "at": row["at"],
                                       "hosts": [row["route"]]}) + "\n")
            receipt.write_text(prefix + json.dumps(row) + connection)
            clean = _network_part(ctx)[1]
            row["billing"]["metered"] = True
            receipt.write_text(prefix + json.dumps(row) + connection)
            rejected = not _network_part(ctx)[1]
        finally:
            shared.close()
    return ("planted: a metered API connection is rejected by the network validator", clean and rejected,
            f"subscription control accepted {clean}; metered peer rejected {rejected}")


def run(ctx):
    parts = []
    au = ctx.engine("models", "audit", cache=False)
    aj = checklib.cmd_json(au)
    hosts = aj.get("hosts") if isinstance(aj.get("hosts"), dict) else {}
    parts.append(("engine models audit exits 0 with no violation", au.rc == 0 and aj.get("ok") is True and aj.get("violations") == [],
                  f"{aj.get('model_calls')} model calls"))
    parts.append(("the audit counts calls, none on a denied host and every one on the verifier's allow list",
                  bool(hosts) and not [h for h in hosts if _denied(h)] and all(_bare(h) in ALLOW for h in hosts),
                  f"hosts {sorted(hosts)}; outside {sorted(h for h in hosts if _bare(h) not in ALLOW)}"))
    # our own strict pass over data/runs.jsonl, live and rehearsal: every model_call row names its hosts, all allowed
    ncall, malformed, bad, nohost, billed = 0, [], [], [], []
    for rel in ("data/runs.jsonl", "data/_rehearsal/runs.jsonl"):
        for i, ln in enumerate(ctx.text(rel).splitlines(), 1):
            if not ln.strip():
                continue
            try:
                r = json.loads(ln)
            except ValueError:
                malformed.append(f"{rel}:{i}")
                continue
            if not isinstance(r, dict):
                malformed.append(f"{rel}:{i}")
                continue
            dests: list[str] = []
            _dests(r, dests)
            bad += [f"{rel}:{i} {d}" for d in dests if _denied(d)]
            if r.get("event") != "model_call":
                continue
            ncall += 1
            bad += [f"{rel}:{i} unapproved destination" for d in dests if _bare(d) not in ALLOW]
            hs = r.get("hosts")
            if not (isinstance(hs, list) and hs and all(isinstance(h, str) and h for h in hs)):
                nohost.append(f"{rel}:{i}")
            else:
                bad += [f"{rel}:{i} {h}" for h in hs if _bare(h) not in ALLOW]
            er = r.get("env_report")
            if not isinstance(er, dict) or er.get("billed_keys_present") is not False:
                billed.append(f"{rel}:{i}")
    parts.append(("an independent strict read of runs.jsonl: every model_call row names allowed hosts, none denied, no malformed row",
                  ncall > 0 and not malformed and not bad and not nohost,
                  f"{ncall} model calls; malformed {malformed[:3]}; denied or not allowed {bad[:3]}; no host {nohost[:3]}"))
    parts.append(("every model_call row records a child environment without a billed key", ncall > 0 and not billed,
                  f"{ncall} rows; billed or unreported {billed[:3]}"))
    parts.append(_network_part(ctx))
    parts.append(_planted_network_part())
    # the sanitiser drops billed keys, given a parent that holds them (passed as a mapping; os.environ is not touched)
    from _lib import envsafe
    sample = {k: "x" for k in BILLED_KEYS}
    sample["PATH"] = "/usr/bin"
    child = envsafe.tool_env(dict(sample))
    mchild, _rep = envsafe.clean_env(dict(sample))
    leaked = [k for k in BILLED_KEYS if k in child or k in mchild]
    parts.append(("tool_env() and clean_env() drop ANTHROPIC_API_KEY, OPENAI_API_KEY and ANTHROPIC_AUTH_TOKEN even when the parent has them",
                  not leaked, f"leaked {leaked}"))
    # a real child of the verifier, started the way it starts every tool (no env -i): report which billed names it sees
    pc = ctx.sh(["python3", "-c", "import os, json; print(json.dumps(sorted(k for k in os.environ if k in %r)))" % (BILLED_KEYS,)], cache=False)
    try:
        seen = json.loads(pc.out.strip().splitlines()[0]) if pc.rc == 0 else None
    except (ValueError, IndexError):
        seen = None
    parts.append(("ANTHROPIC_API_KEY, OPENAI_API_KEY and ANTHROPIC_AUTH_TOKEN are absent from the verifier's own child environment",
                  seen == [], f"exit {pc.rc}; seen {seen}"))
    parts.append(_config_part(ctx))
    # engine code: no billed-host URL or literal outside deny-list declarations, and no SDK client without a base_url
    code, ncode = [], 0
    for base in ("bin", "02-stack", "03-pipelines", "04-agents"):
        for f in ctx.files(base, "**/*"):
            s = str(f)
            if "__pycache__" in s or "/tests/" in s:
                continue
            if f.suffix == ".py":
                ncode += 1
                h = _py_hits(f.read_text(errors="ignore"))
            elif f.suffix in (".js", ".mjs", ".ts", ".cjs", ".cts", ".mts", ".jsx", ".tsx"):
                ncode += 1
                h = _js_hits(f.read_text(errors="ignore"))
            elif f.suffix in (".sh", ".zsh", ".bash") or (f.suffix == "" and f.parent.name == "bin"):
                ncode += 1
                h = _shell_hits(f.read_text(errors="ignore"))
            else:
                continue
            if h:
                code.append(f"{ctx.rel(f)} {h[0]}")
    parts.append(("no engine code names an api.anthropic.com or api.openai.com URL outside deny lists and tests, nor builds an unproxied SDK client",
                  ncode > 0 and not code, f"{ncode} code files; " + ("; ".join(code[:5]) or "none")))
    return ctx.all_of(parts)

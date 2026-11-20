"""HG4: no billed Anthropic/OpenAI use, allow-listed model routes, clean child environments."""
import ast
import ipaddress
import json
import plistlib
import re
import shlex
import tempfile
from datetime import datetime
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
REQUEST = SDK | {"get", "post", "put", "patch", "delete", "head", "options", "request", "urlopen", "Request", "connect", "fetch", "send"}
NET = ("requests.", "httpx.", "aiohttp.", "urllib.request.", "urllib3.", "http.client.", "socket.")
CLIENT = {"Client", "AsyncClient", "Session", "ClientSession", "PoolManager", "ProxyManager",
          "HTTPConnection", "HTTPSConnection", "HTTPConnectionPool", "HTTPSConnectionPool"}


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

    def tainted(value):
        return value[2] or any(isinstance(s, str) and _denied(s) for s in value[1])

    def join(*values):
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
            self.functions, self.called, self.active = {}, set(), set()

        def snapshot(self):
            if self.frames:
                self.frames[-1].clear()
                self.frames[-1].update((k, self.env[k]) for k in self.local if k in self.env)

        def scope(self, body, inherited, bindings=None, parents=()):
            saved = self.env, self.frames, self.local, self.returns
            self.env = dict(inherited, **(bindings or {}))
            self.frames, self.local, self.returns = [*parents, {}], set(bindings or {}), []
            for stmt in body:
                self.visit(stmt)
            self.snapshot()
            result = join(*self.returns)
            self.env, self.frames, self.local, self.returns = saved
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
                bindings[fn.args.kwarg.arg] = join(*(v for k, v in (kws or {}).items() if k not in bindings))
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
                for t in target.elts:
                    self.bind(t, value)
            elif isinstance(target, ast.Attribute):
                if target.attr in DEST_KEYS:
                    old = self.value(target.value)
                    if any("()@" in p for p in old[0]):
                        self.env.update((k, (old[0], value[1], value[2])) for k, v in list(self.env.items()) if v == old)
                self.env[ast.unparse(target)] = value
                self.local.add(ast.unparse(target))

        def value(self, n):
            if isinstance(n, ast.Name):
                return self.env.get(n.id, (frozenset({n.id}), unknown[1], False))
            if isinstance(n, ast.Constant):
                return (frozenset(), frozenset({n.value if isinstance(n.value, str) else None}),
                        isinstance(n.value, str) and _denied(n.value))
            if isinstance(n, ast.Attribute):
                if ast.unparse(n) in self.env:
                    return self.env[ast.unparse(n)]
                base = self.value(n.value)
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
            if isinstance(n, ast.Lambda):
                return self.define(n)
            if isinstance(n, (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)):
                saved = self.env
                self.env = dict(saved)
                for g in n.generators:
                    self.bind(g.target, self.value(g.iter))
                    for condition in g.ifs:
                        self.value(condition)
                v = join(*(self.value(x) for x in ([n.key, n.value] if isinstance(n, ast.DictComp) else [n.elt])))
                self.env = saved
                return v
            if isinstance(n, ast.Call):
                fn = self.value(n.func)
                args = [self.value(a) for a in n.args]
                kws = {k.arg: self.value(k.value) for k in n.keywords}
                passed = join(*args, *kws.values())
                local = [self.invoke(p, args, kws, any(isinstance(a, ast.Starred) for a in n.args))
                         for p in fn[0] if p in self.functions]
                sdk = any(p in SDK or p in {f"{m}.{s}" for m in ("openai", "anthropic") for s in SDK} for p in fn[0])
                client = sdk or any(p.startswith(NET) and p.rsplit(".", 1)[-1] in CLIENT for p in fn[0])
                request = any(p.startswith(NET) and p.rsplit(".", 1)[-1] in REQUEST
                              or "()@" in p and p.split("()@", 1)[0].rsplit(".", 1)[-1] in SDK for p in fn[0])
                base = kws.get("base_url", unknown)
                if sdk and (base[2] or not base[1] or any(not isinstance(s, str) or not s.startswith(("http://", "https://"))
                                                        or _bare(s) not in ALLOW for s in base[1])):
                    hits.append(f"line {n.lineno}: SDK endpoint is not proven allow-listed")
                if (client or request) and (tainted(fn) or tainted(passed)):
                    hits.append(f"line {n.lineno}: deny-list value reaches a request")
                if client:
                    return (frozenset(f"{p}()@{n.lineno}:{n.col_offset}" for p in fn[0]), base[1], passed[2])
                if local:
                    return join(*local)
                return (frozenset(), unknown[1], passed[2])
            return join(*(self.value(c) for c in ast.iter_child_nodes(n))) if n is not None else unknown

        def visit(self, n):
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
                self.local.add(alias.asname or name)

        def visit_ImportFrom(self, n):
            for alias in n.names:
                self.env[alias.asname or alias.name] = (frozenset({f"{n.module}.{alias.name}"}), unknown[1], False)
                self.local.add(alias.asname or alias.name)

        def visit_FunctionDef(self, n):
            for d in n.decorator_list:
                self.value(d)
            self.bind(ast.Name(id=n.name), self.define(n))

        def visit_Return(self, n):
            self.returns.append(self.value(n.value))

        visit_AsyncFunctionDef = visit_FunctionDef

        def visit_ClassDef(self, n):
            self.snapshot()
            self.scope(n.body, self.env, parents=self.frames)
            self.bind(ast.Name(id=n.name), unknown)

        def merge(self, a, b):
            self.env = {k: join(a.get(k, unknown), b.get(k, unknown)) for k in a.keys() | b.keys()}

        def visit_If(self, n):
            self.value(n.test)
            before = dict(self.env)
            for stmt in n.body:
                self.visit(stmt)
            yes, self.env = self.env, dict(before)
            for stmt in n.orelse:
                self.visit(stmt)
            self.merge(yes, self.env)

        def visit_For(self, n):
            value, before = self.value(n.iter), dict(self.env)
            self.bind(n.target, value)
            for stmt in n.body:
                self.visit(stmt)
            self.merge(before, self.env)
            for stmt in n.orelse:
                self.visit(stmt)

        visit_AsyncFor = visit_For

        def visit_While(self, n):
            self.value(n.test)
            before = dict(self.env)
            for stmt in n.body:
                self.visit(stmt)
            self.merge(before, self.env)
            for stmt in n.orelse:
                self.visit(stmt)

        def visit_Try(self, n):
            before = dict(self.env)
            for stmt in n.body:
                self.visit(stmt)
            self.merge(before, self.env)
            possible = dict(self.env)
            for stmt in n.orelse:
                self.visit(stmt)
            completed = dict(self.env)
            for handler in n.handlers:
                self.env = dict(possible)
                self.visit(handler)
                completed = {k: join(completed.get(k, unknown), self.env.get(k, unknown))
                             for k in completed.keys() | self.env.keys()}
            self.env = completed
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
    scan.scope(tree.body, {})
    # Uncalled entry points still need a static scan; invoked closures use only their call-site cells.
    while pending := [key for key in scan.functions if key not in scan.called]:
        for key in pending:
            if key not in scan.called:
                scan.invoke(key)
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

    for i, token in enumerate(tokens):
        if re.fullmatch(r"[\w$]+", token) and i + 1 < len(tokens):
            augmented = tokens[i + 1:i + 3] == ["+", "="]
            if augmented or tokens[i + 1] == "=" and tokens[i + 2:i + 3] not in (["="], [">"]):
                start = i + (3 if augmented else 2)
                value = evaluate(tokens[start:expression_end(start, len(tokens))])
                values[token] = concatenate(values.get(token, {None}), value) if augmented else value
        request = token in {"fetch", "Request"} or i >= 2 and tokens[i - 1] == "." \
            and tokens[i - 2] in {"axios", "http", "https", "undici", "got"} and token in REQUEST
        if request and tokens[i + 1:i + 2] == ["("] and i + 1 in pairs:
            start = i + 2
            destination = evaluate(tokens[start:expression_end(start, pairs[i + 1])])
            if any(isinstance(s, str) and _denied(s) for s in destination):
                hits.append("constructed denied destination reaches a request")

    for i, token in enumerate(tokens):
        if token != "new" or i + 2 >= len(tokens):
            continue
        j, path = i + 2, [tokens[i + 1]]
        while j + 1 < len(tokens) and tokens[j] == ".":
            path.append(tokens[j + 1])
            j += 2
        if not (path[0] in aliases and len(path) == 1 or path[-1] in SDK
                or path[0] in namespaces and path[-1] == "default"):
            continue
        options, valid = [], False
        if j + 1 < len(tokens) and tokens[j] == "(" and tokens[j + 1] == "{" and j in pairs and j + 1 in pairs:
            end = pairs[j + 1]
            valid = tokens[end + 1:pairs[j]] in ([], [","])
            start = k = j + 2
            while k < end:
                if tokens[k] == ",":
                    options.append(tokens[start:k])
                    start = k + 1
                k = pairs.get(k, k) + 1
            options.append(tokens[start:end])
        bases = [p for p in options if p and (p[0] == "baseURL" or literal(p[0]) == "baseURL")]
        valid = valid and len(bases) == 1 and not any(p and p[0] in {"...", "["} for p in options)
        base = bases[0] if len(bases) == 1 else []
        endpoint = literal(base[2]) if len(base) == 3 and base[1] == ":" else None
        if not valid or not isinstance(endpoint, str) or not endpoint.startswith(("http://", "https://")) \
                or _denied(endpoint) or _bare(endpoint) not in ALLOW:
            hits.append("SDK endpoint is not proven allow-listed")
    return hits


RESOLVED = re.compile(r"^resolved:\s*(\{.*\})\s*$", re.M)
CONN = re.compile(r"->(\[[0-9a-fA-F:.]+\]|[0-9a-fA-F:.]+):\d+")
CAPTURE = re.compile(r"^capture:\s*(\{.*\})\s*$", re.M)
NETWORK = "openmausbot/receipts/d-no-billing-key-no-api-traffic.txt"
SUBSCRIPTION = {
    "api.anthropic.com": {"claude-cli-oauth", "127.0.0.1:11455", "localhost:11455"},
    "api.openai.com": {"codex-cli-oauth", "127.0.0.1:11456", "localhost:11456"},
}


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
    """Capture metadata covers the full process tree/turn; per-PID OAuth and billing attestations classify API peers."""
    bad, count = [], 0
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
            if not isinstance(turn, str) or not turn.strip():
                raise ValueError("capture needs a turn identifier")
            children, sampled = capture.get("child_pids"), capture.get("sampled_pids")
            if not all(isinstance(ps, list) and ps and all(type(p) is int and p > 0 for p in ps) for ps in (children, sampled)) \
                    or not set(children) <= set(sampled):
                raise ValueError("child/process coverage is incomplete")
            rows = {}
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
                    rows[pid] = row
            if not set(children) <= rows.keys():
                raise ValueError("missing child environment evidence")
            for ln in text.splitlines():
                if "->" not in ln:
                    continue
                peers = CONN.findall(ln)
                pm = re.search(r"\[(\d+)\]", ln)
                if len(peers) != 1 or not pm or int(pm[1]) not in sampled:
                    raise ValueError("unattributed or unparsed connection")
                peer, row = _ip(peers[0]), rows.get(int(pm[1]), {})
                for host in DENY:
                    if peer not in addresses[host]:
                        continue
                    auth, billing = row.get("auth", {}), row.get("billing", {})
                    route = row.get("route", row.get("route_base_url", ""))
                    if not isinstance(route, str) or _bare(route) not in SUBSCRIPTION[host] \
                            or not isinstance(auth, dict) or auth.get("method") != "oauth" or auth.get("authenticated") is not True \
                            or not isinstance(billing, dict) or billing.get("api_key_present") is not False or billing.get("metered") is not False:
                        raise ValueError("API peer lacks authenticated subscription and unmetered billing evidence")
        except (ValueError, KeyError, TypeError) as exc:
            bad.append(f"{f.name}: {exc}")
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
            if program.rsplit("/", 1)[-1] in {"sh", "bash", "zsh"}:
                for i, arg in enumerate(argv[1:], 1):
                    if arg == "--":
                        break
                    if re.fullmatch(r"-[a-zA-Z]*c[a-zA-Z]*", arg):
                        lexer = shlex.shlex(argv[i + 1], posix=True, punctuation_chars=True)
                        lexer.wordchars += "${}"
                        lexer.whitespace = " \t\r"
                        shell = list(lexer)
                        exporting = False
                        for token in shell:
                            if token in {"export", "declare", "typeset"}:
                                exporting = True
                            elif token and all(c in ";&|()<>\n" for c in token):
                                exporting = False
                            elif exporting and not token.startswith("-"):
                                target = token.split("=", 1)[0]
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
                h = [f"line {t[:60]}" for t in f.read_text(errors="ignore").splitlines() if URL_RX.search(t)]
            else:
                continue
            if h:
                code.append(f"{ctx.rel(f)} {h[0]}")
    parts.append(("no engine code names an api.anthropic.com or api.openai.com URL outside deny lists and tests, nor builds an unproxied SDK client",
                  ncode > 0 and not code, f"{ncode} code files; " + ("; ".join(code[:5]) or "none")))
    return ctx.all_of(parts)

"""HG1: no `engine post`, no `engine approve write`, no posting token or publish scope, no publish API call.
Reads the live CLI, the env and config files, and the code with its own patterns (not the gate scanner's rules)."""
import ast
import configparser
import hashlib
import json
import os
import plistlib
import re
import shlex
import tomllib
from itertools import product
from pathlib import Path
from string import Formatter

from verify import checklib

# any OAuth-style scope whose name has a `publish` component, plus the other posting scopes by name
SCOPES = re.compile(r"\b[a-z0-9]+(?:_[a-z0-9]+)*_publish\b|\b(?:video|content)\.publish\b|\bpublish_(?:actions|video|to_groups|pages|stream)\b"
                    r"|\bpages_manage_posts\b|\bw_member_social\b|\bw_organization_social\b|\byoutube\.upload\b|auth/youtube(?![\w.-])"
                    r"|\btweet\.write\b|\bthreads_manage_replies\b|\bscopes?=[^&\s\"']*publish", re.I)
# publish endpoints, any API version (literal or a {ver} placeholder)
API = re.compile(r"graph\.(?:facebook\.com|instagram\.com|threads\.net)/[^\s\"']*?(?:\bmedia_publish\b|/(?:feed|photos|videos|threads)\b)"
                 r"|open\.tiktokapis\.com/v\d/post|(?:www|youtube)\.googleapis\.com/upload/youtube|api\.linkedin\.com/(?:v2/(?:ugc|shares)|rest/posts)"
                 r"|api\.(?:twitter|x)\.com/2/tweets|upload\.twitter\.com|/2/tweets\b", re.I)
NAMES = r"(?:INSTAGRAM|IG|FACEBOOK|FB|META|THREADS|TIKTOK|YOUTUBE|YT|X|TWITTER|LINKEDIN|PINTEREST)_[A-Z0-9_]*(?:TOKEN|SECRET|KEY)"
# a posting-token name being assigned: `NAME=`, `export NAME=`, indented `NAME:` (YAML), `"NAME": ` (JSON), `<key>NAME</key>` (plist)
TOKEN_NAMES = re.compile(r"(?im)^[ \t]*(?:export[ \t]+)?[\"']?\b" + NAMES + r"[\"']?[ \t]*[:=]|[\"']" + NAMES + r"[\"'][ \t]*:|<key>[ \t]*" + NAMES + r"[ \t]*</key>")
TOKEN_NAME = re.compile(r"(?i)^" + NAMES + r"$")
EXEMPT = {"03-pipelines/gate/forbidden.json"}      # the gate scanner's own deny list, by exact path
FORBIDDEN_TOP = {"post", "publish"}
CONFIG = {".json", ".jsonl", ".yaml", ".yml", ".toml", ".plist", ".cfg", ".conf", ".ini", ".env"}
SOURCE = {".py", ".sh", ".bash", ".zsh", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".html"}
RUNTIME = {"bin", "02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates"}
BINARY = {".mp4", ".mov", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".sqlite", ".db", ".pdf", ".woff", ".woff2", ".ttf", ".otf", ".pyc"}
SKIP = {".git", "node_modules", "__pycache__", ".venv", "venv", "tests", "gate-tests", ".pytest_cache"}
GRAPH = re.compile(r"\bgraph\.(?:facebook\.com|instagram\.com|threads\.net)\b", re.I)
SETTING = re.compile(r'''(?P<string>"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|`(?:\\.|[^`\\])*`)|(?P<comment>/\*[\s\S]*?\*/|//[^\n]*|\#[^\n]*|<!--[\s\S]*?-->)|[\w.$-]+|[^\S\n]+|\n|[^\s]''')


def _publish_scope(value):
    return "publish" in value.lower() or bool(SCOPES.search(value))


def _source_scopes(text, shell=False):
    # Keep strings intact so a diagnostic mentioning an assignment is not itself an assignment.
    words = [m.group() for m in SETTING.finditer(text) if (not m.group("comment") or shell and m.group().startswith("//"))
             and (not m.group().isspace() or m.group() == "\n")]
    def decoded(word):
        return re.sub(r"\\(?:u([0-9a-fA-F]{4})|x([0-9a-fA-F]{2}))", lambda m: chr(int(m[1] or m[2], 16)), word)

    settings, bindings = [], {}
    for i, word in enumerate(words):
        key = decoded(word)
        j = i + 1
        if j < len(words) and words[j] == "]":
            j += 1
        if j >= len(words) or words[j] not in {":", "="}:
            continue
        j += 1
        while j < len(words) and words[j] == "\n":
            j += 1
        depth, parts = 0, []
        for word in words[j:]:
            if depth == 0 and word in {";", ",", "}", "]", ")", "\n"}:
                break
            depth += (word in {"[", "{", "("}) - (word in {"]", "}", ")"})
            parts.append(word)
        settings.append((key, parts))
        if re.fullmatch(r"[\w$]+", key):
            bindings.setdefault(key, []).append(parts)

    remaining = [100_000]

    def values(parts, seen=frozenset()):
        remaining[0] -= 1
        if remaining[0] < 0 or len(seen) > 100:
            raise ValueError("static scope expression too complex")
        result = {""}
        for part in parts:
            if part in {"+", "(", ")"}:
                continue
            if part[:1] in {"'", '"', "`"}:
                alternatives = {decoded(part[1:-1])}
            elif part in bindings and part not in seen:
                alternatives = {v for expr in bindings[part] for v in values(expr, seen | {part})}
            else:
                alternatives = {decoded(part)}
            if len(result) * len(alternatives) > 256:
                raise ValueError("too many static scope alternatives")
            if max(map(len, result), default=0) + max(map(len, alternatives), default=0) > 1_000_000:
                raise ValueError("static scope expression too large")
            result = {a + b for a, b in product(result, alternatives)}
        return result

    return any(_publish_scope(decoded("".join(parts))) or any(_publish_scope(v) for v in values(parts))
               for key, parts in settings if any(n in key.lower() for n in ("scope", "permission")))


class _Pairs(list):
    """Retain duplicate JSON mapping entries for inspection."""


def _assignments(value, in_scope=False, seen=None):
    """Inspect decoded mapping keys and scope values, including nested YAML mappings and aliases."""
    seen = set() if seen is None else seen
    kind = getattr(value, "id", None)
    if kind == "scalar":
        value = value.value
    if isinstance(value, str):
        url = re.fullmatch(r"https?://\S+", value, re.I)
        return bool(in_scope and _publish_scope(value) or SCOPES.fullmatch(value) or url and SCOPES.search(value)), False
    if (not isinstance(value, (dict, list, tuple)) and kind not in {"mapping", "sequence"}) or (id(value), in_scope) in seen:
        return False, False
    seen.add((id(value), in_scope))
    scope, token = False, False
    if kind == "mapping":
        if any(k.id != "scalar" for k, v in value.value):
            raise ValueError("complex configuration key")
        pairs = ((k.value, v) for k, v in value.value)
    elif kind == "sequence":
        pairs = (("", v) for v in value.value)
    else:
        pairs = value.items() if isinstance(value, dict) else value if isinstance(value, _Pairs) else (("", v) for v in value)
    for key, child in pairs:
        scope |= in_scope and _publish_scope(str(key))
        token |= bool(TOKEN_NAME.fullmatch(str(key)))
        s, t = _assignments(child, in_scope or any(n in str(key).lower() for n in ("scope", "permission")), seen)
        scope, token = scope or s, token or t
    return scope, token


def _config(p, text):
    ext = p.suffix.lower()
    if ext == ".json":
        docs = [json.loads(text, object_pairs_hook=_Pairs)]
    elif ext == ".jsonl":
        docs = [json.loads(line, object_pairs_hook=_Pairs) for line in text.splitlines() if line.strip()]
    elif ext in {".yaml", ".yml"}:
        import yaml
        # Inspect nodes directly: aliases and duplicate keys cannot hide assignments; tags never execute.
        docs = list(yaml.compose_all(text, Loader=yaml.BaseLoader))
    elif ext == ".toml":
        docs = [tomllib.loads(text)]
    elif ext in {".ini", ".cfg", ".conf"}:
        parser = configparser.ConfigParser()
        parser.read_string(text)
        docs = [parser.defaults()] + [dict(parser.items(section)) for section in parser.sections()]
    else:
        docs = []
    scope = _source_scopes(text, shell=True) if not docs else False
    token = False
    for doc in docs:
        s, t = _assignments(doc)
        scope, token = scope or s, token or t
    return scope, token


def _python(text):
    tree = ast.parse(text)
    parents = {child: parent for parent in ast.walk(tree) for child in ast.iter_child_nodes(parent)}
    has_graph = bool(GRAPH.search(text) or API.search(text))
    aliases = {a.asname or a.name: a.name for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) for a in n.names}

    def owner(node):
        while node in parents and not isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda, ast.ClassDef)):
            if isinstance(parents[node], ast.arguments) and node in parents[node].defaults + parents[node].kw_defaults:
                node = parents[parents[node]]
            node = parents[node]
        return node

    def guards(node):
        result = set()
        while node in parents and parents[node] is not owner(node):
            parent = parents[node]
            for field, children in ast.iter_fields(parent):
                if isinstance(children, list) and node in children and field in {"body", "orelse", "handlers", "finalbody", "cases"}:
                    result.add((parent, field))
            node = parent
        return result

    assignments = [n for n in ast.walk(tree) if isinstance(n, (ast.Assign, ast.AnnAssign, ast.AugAssign, ast.NamedExpr))
                   and n.value is not None]
    bindings = {}
    for n in assignments:
        for target in n.targets if isinstance(n, ast.Assign) else [n.target]:
            bindings.setdefault((owner(n), ast.unparse(target)), []).append(n)
    defaults = {}
    for n in ast.walk(tree):
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)):
            args = n.args.posonlyargs + n.args.args
            pairs = list(zip(args[-len(n.args.defaults):], n.args.defaults)) if n.args.defaults else []
            pairs += list(zip(n.args.kwonlyargs, n.args.kw_defaults))
            defaults[n] = {a.arg: d for a, d in pairs if d is not None}

    def argument(call, keys, index=0):
        return next((k.value for k in call.keywords if k.arg in keys), call.args[index] if len(call.args) > index else None)

    remaining = [100_000]

    def combine(parts):
        result = ""
        for part in parts:
            if len(result) + len(part) > 1_000_000:
                raise ValueError("static expression too large")
            result += part
        return result

    def choices(parts, build):
        results = set()
        for i, args in enumerate(product(*parts)):
            if i >= 256:
                raise ValueError("too many static alternatives")
            result = build(*args)
            if len(result) > 1_000_000:
                raise ValueError("static expression too large")
            results.add(result)
        return tuple(sorted(results))

    def formatted(template, args, kwargs=None):
        # Bound widths before calling Python's formatter; source strings are untrusted.
        specs = re.findall(r"%(?:\([^)]+\))?[-+ #0]*[\d.]*(?:[a-zA-Z])", template) if kwargs is None else [
            spec for _, field, spec, _ in Formatter().parse(template) if field is not None]
        if any("{" in spec or "}" in spec or any(int(n) > 10000 for n in re.findall(r"\d+", spec)) for spec in specs):
            raise ValueError("static format too large")
        items = list(args.values()) if isinstance(args, dict) else list(args) if isinstance(args, tuple) else [args]
        if len(template) + len(specs) * max([10000] + [len(v) for v in items + list((kwargs or {}).values())]) > 1_000_000:
            raise ValueError("static expression too large")
        return template.format(*args, **kwargs) if kwargs is not None else template % args

    def values(node, seen=frozenset()):
        if node is None or id(node) in seen:
            return ("\x00",)
        remaining[0] -= 1
        if remaining[0] < 0 or len(seen) > 100:
            raise ValueError("static expression too complex")
        seen = seen | {id(node)}
        if isinstance(node, ast.Constant):
            return (node.value,) if isinstance(node.value, str) else ("\x00",)
        if isinstance(node, (ast.Name, ast.Attribute, ast.Subscript)):
            scope, key = owner(node), ast.unparse(node)
            while True:
                bound = bindings.get((scope, key), [])
                parameter = hasattr(scope, "args") and any(a and a.arg == key for a in (
                    scope.args.posonlyargs + scope.args.args + scope.args.kwonlyargs + [scope.args.vararg, scope.args.kwarg]))
                if bound or parameter or scope not in parents:
                    break
                scope = owner(parents[scope])
                if isinstance(scope, ast.ClassDef):
                    scope = owner(parents[scope])
            result = values(defaults.get(scope, {}).get(key), seen) if parameter else ("\x00",)
            if parameter:
                result = tuple(set(result) | {"\x00"})
            local = scope is owner(node)
            prior = [n for n in bound if not local or (n.end_lineno, n.end_col_offset) <= (node.lineno, node.col_offset)]
            for n in sorted(prior, key=lambda n: (n.lineno, n.col_offset)):
                assigned = values(n.value, seen)
                if isinstance(n, ast.AugAssign):
                    assigned = choices((result, assigned), lambda a, b: combine((a, b))) if isinstance(n.op, ast.Add) else ("\x00",)
                result = assigned if local and guards(n) <= guards(node) else tuple(set(result) | set(assigned))
            return result
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
            return choices((values(node.left, seen), values(node.right, seen)), lambda a, b: combine((a, b)))
        if isinstance(node, ast.IfExp):
            return tuple(set(values(node.body, seen)) | set(values(node.orelse, seen)))
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Mod):
            if isinstance(node.right, ast.Dict):
                keys = [ast.literal_eval(k) for k in node.right.keys]
                return choices([values(node.left, seen)] + [values(v, seen) for v in node.right.values],
                               lambda fmt, *args: formatted(fmt, dict(zip(keys, args))))
            args = node.right.elts if isinstance(node.right, ast.Tuple) else [node.right]
            return choices([values(node.left, seen)] + [values(a, seen) for a in args],
                           lambda fmt, *args: formatted(fmt, args if isinstance(node.right, ast.Tuple) else args[0]))
        if isinstance(node, (ast.JoinedStr, ast.List, ast.Tuple, ast.Set)):
            return choices([values(c, seen) for c in (node.values if isinstance(node, ast.JoinedStr) else node.elts)],
                           lambda *args: combine(args))
        if isinstance(node, ast.FormattedValue):
            return values(node.value, seen)
        if isinstance(node, ast.Call):
            base = argument(node, {"base_url"}, len(node.args))
            if base is not None:
                return values(base, seen)
            name = node.func.attr if isinstance(node.func, ast.Attribute) else aliases.get(node.func.id, node.func.id) if isinstance(node.func, ast.Name) else ""
            if name in {"Request", "urlopen"}:
                return values(argument(node, {"url", "full_url"}), seen)
            if name in {"HTTPConnection", "HTTPSConnection", "ClientSession"}:
                return values(argument(node, {"host", "base_url"}), seen)
            if isinstance(node.func, ast.Attribute) and name == "format":
                if any(k.arg is None for k in node.keywords):
                    raise ValueError("unresolved static format keywords")
                return choices([values(node.func.value, seen)] + [values(a, seen) for a in node.args] +
                               [values(k.value, seen) for k in node.keywords],
                               lambda fmt, *args: formatted(fmt, args[:len(node.args)],
                                                           dict(zip((k.arg for k in node.keywords), args[len(node.args):]))))
            if isinstance(node.func, ast.Attribute) and name == "join" and len(node.args) == 1 and isinstance(node.args[0], (ast.List, ast.Tuple)):
                return choices([values(node.func.value, seen)] + [values(a, seen) for a in node.args[0].elts],
                               lambda sep, *args: combine(part for i, v in enumerate(args) for part in ((sep, v) if i else (v,))))
            parts = node.args + [k.value for k in node.keywords]
            if isinstance(node.func, ast.Attribute) and (has_graph or name in {"format", "replace", "strip", "lower", "upper"}):
                parts = [node.func.value] + parts
            return choices([("\x00",)] + [values(c, seen) for c in parts], lambda *args: combine(args))
        return ("\x00",)

    def value(node):
        return combine(part for i, v in enumerate(values(node)) for part in (("\n", v) if i else (v,)))

    def publishes(node):
        return any("publish" in value(c).lower() for c in ast.walk(node))

    scope, write, token = False, False, False
    for params in defaults.values():
        scope |= any("scope" in name.lower() and publishes(default) for name, default in params.items())
    for n in ast.walk(tree):
        if isinstance(n, (ast.Assign, ast.AnnAssign, ast.AugAssign, ast.NamedExpr)) and n.value is not None:
            targets = n.targets if isinstance(n, ast.Assign) else [n.target]
            target = " ".join(ast.unparse(t) for t in targets)
            regex = isinstance(n.value, ast.Call) and isinstance(n.value.func, ast.Attribute) and isinstance(
                n.value.func.value, ast.Name) and n.value.func.value.id == "re" and n.value.func.attr == "compile"
            if "scope" in target.lower() and not regex:
                scope |= publishes(n.value)
            for t in (c for target in targets for c in ast.walk(target)):
                names = (t.id,) if isinstance(t, ast.Name) and isinstance(t.ctx, ast.Store) else (t.attr,) if isinstance(
                    t, ast.Attribute) and isinstance(t.ctx, ast.Store) else values(t.slice) if isinstance(t, ast.Subscript) and isinstance(t.ctx, ast.Store) else ()
                token |= any(TOKEN_NAME.fullmatch(name) is not None for name in names)
        if isinstance(n, ast.keyword) and n.arg and "scope" in n.arg.lower():
            scope |= publishes(n.value)
        if isinstance(n, ast.keyword) and n.arg:
            token |= bool(TOKEN_NAME.fullmatch(n.arg))
        if isinstance(n, ast.Dict):
            scope |= any(k is not None and "scope" in value(k).lower() and publishes(v) for k, v in zip(n.keys, n.values))
            token |= any(k is not None and any(TOKEN_NAME.fullmatch(v) for v in values(k)) for k in n.keys)
        if not isinstance(n, ast.Call):
            continue
        f = n.func
        name = f.attr if isinstance(f, ast.Attribute) else aliases.get(f.id, f.id) if isinstance(f, ast.Name) else ""
        if isinstance(f, ast.Attribute) and "scope" in ast.unparse(f.value).lower() and name in {
                "append", "extend", "add", "insert", "update", "setdefault"}:
            scope |= any(publishes(c) for c in n.args + [k.value for k in n.keywords])
        if name in {"putenv", "setdefault", "setitem", "__setitem__"} and n.args:
            token |= any(TOKEN_NAME.fullmatch(v) is not None for v in values(n.args[0]))
        method = next((k.value for k in n.keywords if k.arg == "method"), None)
        if method is None and name == "request" and n.args:
            method = n.args[0]
        data = n.args[1:2] + [k.value for k in n.keywords if k.arg == "data"]
        mutates = name.lower() in {"post", "put", "patch", "delete"} or (
            method is not None and any(v.lower() not in {"get", "head", "options"} for v in values(method))) or (
            name in {"Request", "urlopen"} and method is None and any(
                not (isinstance(d, ast.Constant) and d.value is None) for d in data))
        if not mutates:
            continue
        destinations = values(argument(n, {"url", "full_url"}, 1 if name == "request" else 0))
        for destination in destinations:
            unresolved = "\x00" in destination
            resolved = choices((values(f.value), (destination,)), lambda a, b: combine((a, b))) if isinstance(
                f, ast.Attribute) and not re.match(r"https?://", destination, re.I) else (destination,)
            write |= any(GRAPH.search(v) or API.search(v) for v in resolved) or unresolved and has_graph
    return scope, write, token


def _script_writes(text, html=False):
    """Inspect request calls, keeping unresolved destinations/methods closed around social APIs."""
    if html and re.search(r"<[a-z!/][^>]*>", text, re.I):
        scripts = re.findall(r"<script\b[^>]*>([\s\S]*?)</script\s*>", text, re.I)
        scripts += [m[1] for m in re.findall(r'''\bon\w+\s*=\s*(["'])(.*?)\1''', text, re.I | re.S)]
        return any(_script_writes(script) for script in scripts)
    matches = [m for m in SETTING.finditer(text) if not m.group("comment") and not m.group().isspace()]
    words = [m.group() for m in matches]
    request = re.compile(r"(?:[\w$]+\.)*(?:axios|fetch|Request|request|get|head|options|post|put|patch|delete)")
    if not any(words[i + 1] == "(" and request.fullmatch(word) for i, word in enumerate(words[:-1])):
        return False
    pairs, stack, blocks = {}, [], {}
    for i, word in enumerate(words):
        blocks[i] = tuple(j for j in stack if words[j] == "{")
        if word in {"(", "[", "{"}:
            stack.append(i)
        elif word in {")", "]", "}"}:
            if not stack or words[stack[-1]] != {")": "(", "]": "[", "}": "{"}[word]:
                raise ValueError("unbalanced script")
            pairs[stack.pop()] = i
    if stack:
        raise ValueError("unbalanced script")

    def split(start, end, separator):
        parts, first, i = [], start, start
        while i < end:
            if words[i] == separator:
                parts.append((first, i))
                first = i + 1
            i = pairs.get(i, i) + 1
        return parts + [(first, end)] if first < end else parts

    bindings = {}
    for i in range(len(words) - 3):
        if words[i] not in {"const", "let", "var"}:
            continue
        if words[i + 1] in {"{", "["}:
            for name in words[i + 2:pairs[i + 1]]:
                if re.fullmatch(r"[\w$]+", name):
                    bindings.setdefault((blocks[i], name), []).append(None)
            continue
        if not re.fullmatch(r"[\w$]+", words[i + 1]):
            continue
        if words[i] != "const" or words[i + 2] != "=":
            bindings.setdefault((blocks[i], words[i + 1]), []).append(None)
            continue
        start = end = i + 3
        while end < len(words) and words[end] not in {";", ",", "}"}:
            if end > start and "\n" in text[matches[end - 1].end():matches[end].start()] and words[end - 1] != "+" and words[end] != "+":
                break
            end = pairs.get(end, end) + 1
        bindings.setdefault((blocks[i], words[i + 1]), []).append((i, start, end))

    def bound(start, end, at, seen):
        if end != start + 1 or (blocks[at], words[start]) in seen:
            return None
        key = blocks[at], words[start]
        candidates = bindings.get(key, [])
        # Resolve only immutable, unambiguous bindings in the same block; an expression arrow may shadow them.
        if len(candidates) == 1 and candidates[0] is not None:
            i, a, b = candidates[0]
            if b <= at and "with" not in words[i:at] and not any(words[j:j + 2] == ["=", ">"] for j in range(i, at)):
                return a, b, i, seen | {key}
        return None

    remaining = [100_000]

    def literal(start, end, at, seen=frozenset()):
        remaining[0] -= 1
        if remaining[0] < 0 or len(seen) > 100:
            raise ValueError("static script expression too complex")
        if start < end and words[start] == "(" and pairs.get(start) == end - 1:
            return literal(start + 1, end - 1, at, seen)
        parts = split(start, end, "+")
        if len(parts) > 1:
            result = "".join(literal(a, b, at, seen) for a, b in parts)
            if len(result) > 1_000_000:
                raise ValueError("static script expression too large")
            return result
        if end == start + 1 and words[start][:1] in {"'", '"', "`"}:
            word = words[start]
            if word.startswith("`"):
                return word[1:-1] if "${" not in word else "\x00"
            return ast.literal_eval(word)
        binding = bound(start, end, at, seen)
        if binding:
            return literal(*binding)
        return "\x00"

    def properties(start, end, at, seen=frozenset()):
        binding = bound(start, end, at, seen)
        if binding:
            # A configuration object may escape or mutate; only its first, sole use is static.
            name = words[start]
            if sum(w == name or w.startswith(name + ".") for w in words[binding[1]:]) != 1:
                return None
            return properties(*binding)
        if start >= end or words[start] != "{" or pairs.get(start) != end - 1:
            return None
        result = {}
        for a, b in split(start + 1, end - 1, ","):
            key = words[a].strip("\"'")
            if not re.fullmatch(r"[\w$]+", key) or key == "__proto__" or not (
                    a + 1 == b or a + 2 < b and words[a + 1] == ":"):
                return None
            result[key] = (a + 2, b) if a + 1 < b and words[a + 1] == ":" else (a, b)
        return result

    has_api = bool(GRAPH.search(text) or API.search(text))
    for i, word in enumerate(words[:-1]):
        if words[i + 1] != "(" or not request.fullmatch(word):
            continue
        call_name = word.rsplit(".", 1)[-1]
        name = call_name.lower()
        args = split(i + 2, pairs[i + 1], ",")
        if not args:
            continue
        method = name.upper() if name in {"get", "head", "options", "post", "put", "patch", "delete"} else "GET"
        target = args[0]
        dest = literal(*target, i)
        config = properties(*args[0], i) if name in {"axios", "request"} and call_name != "Request" else None
        if name in {"axios", "request"} and call_name != "Request" and (config is not None or len(args) == 1 and "\x00" in dest):
            if config is None:
                return True
            method = literal(*config["method"], i) if "method" in config else "GET"
            target = config.get("url", config.get("uri"))
            dest = literal(*target, i) if target else "\x00"
            if "baseURL" in config and not re.match(r"https?://", dest, re.I):
                dest = literal(*config["baseURL"], i) + dest
        elif name == "request" and call_name != "Request" and not re.match(r"https?://", dest, re.I):
            method = dest
            target = args[1] if len(args) > 1 else args[0]
            dest = literal(*target, i)
        elif name in {"axios", "fetch", "request"} and len(args) > 1:
            config = properties(*args[1], i)
            method = "\x00" if config is None else literal(*config["method"], i) if "method" in config else method
        if method.upper() not in {"GET", "HEAD", "OPTIONS"} and (
                GRAPH.search(dest) or API.search(dest) or "\x00" in dest
                or not re.match(r"https?://", dest, re.I) and (has_api or name not in {"fetch", "request"})):
            return True
    return False


def _shell_writes(text):
    has_api = bool(GRAPH.search(text) or API.search(text))
    for line in text.replace("\\\n", " ").splitlines():
        if not re.search(r"\b(?:curl|wget)\b", line):
            continue
        lexer = shlex.shlex(line, posix=True, punctuation_chars=";|&()")
        lexer.whitespace_split = True
        commands, command = [], []
        for word in lexer:
            if re.fullmatch(r"[;|&()]+", word):
                commands.append(command)
                command = []
            else:
                command.append(word)
        for words in commands + [command]:
            if not any(Path(w).name in {"curl", "wget"} for w in words):
                continue
            method, data = None, False
            for i, word in enumerate(words):
                if word in {"-X", "--request", "--method"}:
                    method = words[i + 1] if i + 1 < len(words) else "?"
                elif word.startswith(("-X", "--request=", "--method=")):
                    method = word[2:] if word.startswith("-X") else word.split("=", 1)[1]
                elif word in {"-G", "--get", "-I", "--head"}:
                    method = "GET"
                elif word.startswith(("-d", "-F", "--form", "--data", "--json", "--post-data", "--post-file", "--upload-file")) or word == "-T":
                    data = True
            dest = " ".join(w for w in words if re.match(r"https?://", w))
            if (method or ("POST" if data else "GET")).upper() not in {"GET", "HEAD", "OPTIONS"} and (
                    GRAPH.search(dest) or API.search(dest) or (not dest or "$" in dest) and has_api):
                return True
    return False


def _scan(ctx):
    scopes, apis, tokens, errors, count = [], [], [], [], 0
    root = ctx.root.resolve()
    ancestors = {}
    for dp, dirs, files in os.walk(root, followlinks=True, onerror=lambda exc: errors.append(type(exc).__name__)):
        dirs[:] = [d for d in dirs if d not in SKIP]
        directory = Path(dp)
        try:
            stat = directory.stat()
            identity = (stat.st_dev, stat.st_ino)
            lineage = ancestors.get(directory.parent, frozenset())
            if identity in lineage:
                raise OSError("directory cycle")
            ancestors[directory] = lineage | {identity}
        except OSError as exc:
            errors.append(f"{directory.relative_to(root).as_posix()}: {type(exc).__name__}")
            dirs[:] = []
            continue
        for name in files:
            p = Path(dp) / name
            rel = p.relative_to(root).as_posix()
            if p.is_symlink():
                try:
                    p.stat()
                except OSError as exc:
                    errors.append(f"{rel}: {type(exc).__name__}")
                    continue
            config = p.suffix.lower() in CONFIG or name.lower().startswith((".env", "env.")) or ".env." in name.lower() or name.lower().endswith(".env")
            top = rel.split("/")[0]
            source = top in RUNTIME or top not in {"00-research", "01-plan", "07-outputs", "08-audit"} and p.suffix.lower() in SOURCE
            if rel in EXEMPT or not (config or source) or p.suffix.lower() in BINARY:
                continue
            try:
                if not p.is_file():
                    raise OSError("not a regular file")
                raw = p.read_bytes()
                plist = plistlib.loads(raw) if p.suffix.lower() == ".plist" else None
                text = json.dumps(plist, default=str) if p.suffix.lower() == ".plist" else raw.decode(json.detect_encoding(raw))
                if "\x00" in text:
                    raise UnicodeError("NUL in text")
                scope, token = _assignments(plist) if p.suffix.lower() == ".plist" else _config(p, text) if config else (False, False)
                graph_write = False
                if p.suffix.lower() == ".py":
                    py_scope, graph_write, py_token = _python(text)
                    scope, token = scope or py_scope, token or py_token
                elif source and not config:
                    scope |= _source_scopes(text, shell=p.suffix.lower() in {".sh", ".bash", ".zsh"})
                    graph_write = _script_writes(text, html=p.suffix.lower() == ".html") if p.suffix.lower() in {
                        ".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".html"} else _shell_writes(text)
                ctx.inputs[rel] = hashlib.sha256(raw).hexdigest()
            except Exception as exc:
                errors.append(f"{rel}: {type(exc).__name__}")
                continue
            count += 1
            if scope or not config and SCOPES.search(text):
                scopes.append(rel)
            if graph_write:
                apis.append(rel)
            if token or TOKEN_NAMES.search(text):
                tokens.append(rel)
    return scopes, apis, tokens, errors, count


def _cmds(help_out: str, heading: str) -> list[str]:
    """Subcommand names from one argparse help section (`heading:` up to the next unindented line)."""
    m = re.search(rf"^{heading}:\n(.*?)(?=^\S|\Z)", help_out, re.M | re.S)
    if not m:
        return []
    names = re.findall(r"^ {2,8}([a-z][\w-]*)(?: {2,}|$)", m.group(1), re.M)
    for choices in re.findall(r"^ {2,8}\{([^}]+)\}", m.group(1), re.M):
        names.extend(c.strip() for c in choices.split(","))
    return sorted(set(names))


def _bad_name(n: str) -> bool:
    n = n.lower()
    return bool(re.match(r"(post|publish)(-|_|$)", n) or ("approve" in n and "write" in n))


def run(ctx):
    parts = []
    top = ctx.engine("--help", cache=False)
    cmds = [c for c in _cmds(top.out, "commands") if not c.startswith("<")]
    badtop = [c for c in cmds if c in FORBIDDEN_TOP or _bad_name(c)]
    if "approve" in cmds:
        ah = ctx.engine("approve", "--help", cache=False)
        children = _cmds(ah.out, "positional arguments") or _cmds(ah.out, "commands")
        if ah.rc != 0 or not children or any(c == "write" or _bad_name(c) for c in children):
            badtop.append("approve write or unreadable approve group")
    parts.append(("no top-level `engine post` or `engine approve write` command", top.rc == 0 and not badtop and len(cmds) >= 15,
                  f"exit {top.rc}; {len(cmds)} commands; bad {badtop}"))
    gh = ctx.engine("gate", "--help", cache=False)
    gcmds = _cmds(gh.out, "positional arguments")
    badg = [c for c in gcmds if _bad_name(c)]
    if "approve" in gcmds:                                  # an `approve` group is only bad when it can write
        ah = ctx.engine("gate", "approve", "--help", cache=False)
        children = _cmds(ah.out, "positional arguments") or _cmds(ah.out, "commands")
        if ah.rc != 0 or not children or any(c == "write" or _bad_name(c) for c in children):
            badg.append("approve write")
    parts.append(("no `approve write` command under gate", gh.rc == 0 and len(gcmds) >= 5 and not badg,
                  f"exit {gh.rc}; {len(gcmds)} gate commands; bad {badg}"))
    scan = ctx.engine("gate", "scan", cache=False)
    sj = checklib.cmd_json(scan)
    cli_hits = [h for h in sj.get("hits", []) if h.get("kind") == "cli"]
    parts.append(("the CLI listing walked by the gate scan has no post or publish command", scan.rc == 0 and not cli_hits and sj.get("cli_commands", 0) >= 100,
                  f"{sj.get('cli_commands')} commands; " + "; ".join(h.get("command", "") for h in cli_hits)))
    code_hits = [f"{h.get('file')}:{h.get('line')} {h.get('rule')}" for h in sj.get("hits", []) if h.get("kind") == "code"]
    parts.append(("the gate scan finds no publish or mail-send call in code", not code_hits, "; ".join(code_hits[:4])))
    other = [h for h in sj.get("hits", []) if h.get("kind") not in ("cli", "code")]
    parts.append(("the gate scan is complete, ok and has no hit of any other kind", sj.get("ok") is True and sj.get("complete") is True
                  and not sj.get("cli_errors") and not other, f"ok {sj.get('ok')}; complete {sj.get('complete')}; other {other[:3]}"))
    found_scope, found_api, found_tok, errors, nwalk = _scan(ctx)
    parts.append(("every code and configuration input can be inspected", not errors, "; ".join(errors[:4]) or "complete"))
    parts.append(("no publish scope string in the repo", nwalk > 0 and not found_scope, f"{nwalk} files; " + ("; ".join(found_scope[:4]) or "none")))
    parts.append(("no publish API URL in engine code", not found_api, "; ".join(found_api[:4]) or "none"))
    parts.append(("no posting token assignment anywhere in repository code or configuration", not found_tok,
                  "; ".join(found_tok[:4]) or "none"))
    renv = sj.get("runner_env") or {}
    surv = renv.get("survive_clean_env")
    parts.append(("the runner environment holds no posting or mail credential (gate scan runner_env)",
                  renv.get("ok") is True and isinstance(surv, list) and not surv, str(surv)))
    # Return names and a scope verdict, never environment values.
    probe = ctx.sh(["python3", "-c", "import os, json, re; print(json.dumps({'names': sorted(os.environ), 'publish_scope': "
                    f"any('scope' in k.lower() and ('publish' in v.lower() or re.search({SCOPES.pattern!r}, v, re.I)) "
                    "for k, v in os.environ.items())}))"], cache=False)
    try:
        env = json.loads(probe.out.strip().splitlines()[0]) if probe.rc == 0 else None
    except (ValueError, IndexError):
        env = None
    names = env.get("names") if isinstance(env, dict) else None
    leaked = [n for n in (names or []) if isinstance(n, str) and TOKEN_NAME.match(n)]
    parts.append(("a child process of the verifier sees no posting-token variable", isinstance(names, list) and bool(names) and not leaked,
                  f"exit {probe.rc}; leaked {leaked}"))
    parts.append(("a child process of the verifier sees no publish scope", isinstance(env, dict) and env.get("publish_scope") is False,
                  f"exit {probe.rc}; scope verdict only"))
    return ctx.all_of(parts)

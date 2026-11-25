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
from html.parser import HTMLParser
from pathlib import Path
from string import Formatter
from urllib.parse import unquote, urlsplit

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


def _publish_destination(value):
    unresolved = "\x00" in value
    value = value.lstrip("\x00")
    url = urlsplit(value if re.match(r"https?://", value, re.I) else "//" + value)
    host = (url.hostname or "").lower().rstrip(".")
    return bool(GRAPH.fullmatch(host) or host in {
        "open.tiktokapis.com", "www.googleapis.com", "youtube.googleapis.com", "api.linkedin.com",
        "api.twitter.com", "api.x.com", "upload.twitter.com"} and API.match(host + url.path)
        or unresolved and (not host or "\x00" in host) and re.search(r"/2/tweets\b", url.path))


def _publish_scope(value):
    return "publish" in value.lower() or bool(SCOPES.search(value))


def _scripts(text):
    parts = re.findall(r"<script\b[^>]*>([\s\S]*?)</script\s*>", text, re.I)

    class Attributes(HTMLParser):
        def handle_starttag(self, tag, attrs):
            for name, value in attrs:
                if value is None:
                    continue
                if name.startswith("on"):
                    parts.append(value)
                elif name in {"href", "xlink:href", "src", "action", "formaction"}:
                    url = re.sub(r"[\t\r\n]", "", value).strip("".join(map(chr, range(33))))
                    if url.lower().startswith("javascript:"):
                        parts.append(unquote(url[11:]))

    Attributes().feed(text)
    return parts


class _ScriptPart:
    def __init__(self, word, start, end):
        self.word, self.begin, self.finish = word, start, end

    def group(self, name=0):
        return self.word if name == 0 else None

    def start(self):
        return self.begin

    def end(self):
        return self.finish


def _script_tokens(text, jsx=False):
    # Slash starts a regexp only where an expression can begin; division keeps its operands visible.
    regex = re.compile(r"/(?:\\[^\n]|\[(?:\\[^\n]|[^\]\\\n])*\]|[^/\\[\n])+/[a-z]*")
    tag = re.compile(r"<([A-Za-z_$][\w$.:-]*|)(?=[\s/>])")
    matches, groups, templates, cursor, statement, function, body = [], [], [], 0, False, None, None
    elements = []                           # group JSX, retaining JavaScript inside attribute/child braces
    while cursor < len(text):
        previous = matches[-1].group() if matches else ""
        expression = statement or not previous or previous in {
            "=", "(", "[", "{", ",", ";", ":", "?", "!", "~", "+", "-", "*", "/", "%", "&", "|", "^", "<", ">",
            "return", "throw", "case", "yield", "await", "typeof", "void", "delete", "in", "of"}
        mode = elements[-1]["mode"] if elements else None
        if mode == "tag" and text.startswith("/>", cursor):
            elements.pop()
            m = _ScriptPart(")", cursor, cursor + 2)
        elif mode == "tag" and text[cursor] == ">":
            elements[-1]["mode"] = "text"
            cursor += 1
            continue
        elif mode == "text" and text.startswith("</", cursor):
            closing = re.match(r"</([\w$.:-]*)\s*>", text[cursor:])
            if closing is None or closing[1] != elements[-1]["name"]:
                raise ValueError("unbalanced script JSX")
            elements.pop()
            m = _ScriptPart(")", cursor, cursor + closing.end())
        elif mode in {"tag", "text"} and text[cursor] == "{":
            elements[-1].update(mode="expression", resume=mode, depth=len(groups))
            m = _ScriptPart("(", cursor, cursor + 1)
        elif mode == "expression" and text[cursor] == "}" and len(groups) == elements[-1]["depth"] + 1:
            elements[-1]["mode"] = elements[-1]["resume"]
            m = _ScriptPart(")", cursor, cursor + 1)
        elif jsx and (not templates or templates[-1] is not None) and (mode == "text" or expression) and (
                opening := tag.match(text, cursor)):
            elements.append({"name": opening[1], "mode": "tag"})
            m = _ScriptPart("(", cursor, opening.end())
        elif mode == "text" and text[cursor] != "<":
            cursor += 1
            continue
        elif templates and templates[-1] is None:
            start = cursor
            while cursor < len(text) and text[cursor] != "`" and not text.startswith("${", cursor):
                cursor += 2 if text[cursor] == "\\" else 1
            if cursor >= len(text):
                raise ValueError("unterminated script template")
            if matches[-1].group() == ")":
                matches.append(_ScriptPart("+", start, start))
            matches.append(_ScriptPart("`" + text[start:cursor] + "`", start, cursor))
            if text[cursor] == "`":
                m = _ScriptPart(")", cursor, cursor + 1)
                templates.pop()
            else:
                matches.append(_ScriptPart("+", cursor, cursor))
                templates[-1] = len(groups)
                m = _ScriptPart("(", cursor, cursor + 2)
        elif text[cursor] == "`":
            templates.append(None)
            m = _ScriptPart("(", cursor, cursor + 1)
        elif templates and text[cursor] == "}" and templates[-1] == len(groups) - 1:
            templates[-1] = None
            m = _ScriptPart(")", cursor, cursor + 1)
        elif text.startswith("?.", cursor) and not text[cursor + 2:cursor + 3].isdigit():
            cursor += 2 if text[cursor + 2:cursor + 3] in {"(", "["} else 1
            continue
        else:
            m = SETTING.match(text, cursor)
        if m.group() == "/" and expression and not (
                len(matches) > 1 and previous in {"+", "-"} and matches[-2].group() == previous):
            m = regex.match(text, cursor)
            if m is None:
                raise ValueError("unterminated script regexp")
        elif m.group("comment") or m.group().isspace():
            cursor = m.end()
            continue
        word = m.group()
        if word == "function":
            before = matches[-2].group() if previous == "async" and len(matches) > 1 else previous
            function = before in {"", ";", "{", "}", "export", "default"}
        if word in {"(", "[", "{"}:
            groups.append((word, word == "(" and previous in {"if", "while", "for", "with", "switch", "catch"} or
                           word == "{" and (body is True or statement or not previous or previous in {
                               ";", "{", "else", "try", "finally", "do"}), function if word == "(" else None))
            if word == "(":
                function = None
            if word == "{":
                body = None
            statement = False
        else:
            closed = groups.pop() if word in {")", "]", "}"} and groups and groups[-1][0] == {
                ")": "(", "]": "[", "}": "{"}[word] else None
            statement = closed[1] if closed else False
            if closed and word == ")" and closed[2] is not None:
                body = closed[2]
        matches.append(m)
        cursor = m.end()
    if templates:
        raise ValueError("unterminated script template")
    if elements:
        raise ValueError("unterminated script JSX")
    return matches


def _source_scopes(text, shell=False, script=False, html=False, jsx=False):
    if html and re.search(r"<[a-z!/][^>]*>", text, re.I):
        return _source_scopes(text) or any(_source_scopes(part, script=True) for part in _scripts(text))
    # Keep strings intact so a diagnostic mentioning an assignment is not itself an assignment.
    matches = _script_tokens(text, jsx=jsx) if script else [m for m in SETTING.finditer(text) if (
        not m.group("comment") or shell and m.group().startswith("//")) and (not m.group().isspace() or m.group() == "\n")]
    words, end = [], 0
    for m in matches:
        if script and "\n" in text[end:m.start()]:
            words.append("\n")
        words.append(m.group())
        end = m.end()
    def decoded(word):
        return re.sub(r"\\(?:u([0-9a-fA-F]{4})|x([0-9a-fA-F]{2}))", lambda m: chr(int(m[1] or m[2], 16)), word)

    settings, bindings = [], {}
    for i, word in enumerate(words):
        key = decoded(word)
        j = i + 1
        if j < len(words) and words[j] == "]":
            j += 1
        if j >= len(words):
            continue
        if script and words[j] == "(":
            receiver, _, method = key.rpartition(".")
            if i >= 2 and words[i - 1] == "[" and words[i + 1] == "]":
                receiver, method = decoded(words[i - 2]), key.strip("\"'`")
            if not receiver or method not in {"push", "unshift", "splice", "add", "set", "append", "extend", "insert", "update", "setdefault"}:
                continue
            key = receiver
        elif words[j] in {":", "="}:
            j += 1
        else:
            continue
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


def _language(shebang):
    words = iter(shlex.split(shebang.removeprefix("#!")))
    name = Path(next(words, "")).name
    if name == "env":
        for word in words:
            if word in {"-u", "--unset", "-C", "--chdir"}:
                next(words, None)
            elif not word.startswith("-") and "=" not in word:
                name = Path(shlex.split(word)[0]).name
                break
    if re.fullmatch(r"python(?:\d+(?:\.\d+)*)?", name):
        return ".py"
    if name in {"node", "nodejs", "bun", "deno"}:
        return ".js"
    return ".sh"


def _config_writes(value, executable=False, language=".sh", seen=None):
    seen = set() if seen is None else seen
    kind = getattr(value, "id", None)
    if kind == "scalar":
        value = value.value
    if isinstance(value, str):
        return executable and (_python(value)[1] if language == ".py" else
                               _script_writes(value) if language == ".js" else _shell_writes(value))
    if (id(value), executable, language) in seen:
        return False
    seen.add((id(value), executable, language))
    if kind == "mapping":
        pairs = [(k.value, v) for k, v in value.value]
    elif isinstance(value, (dict, _Pairs)):
        pairs = list(value.items()) if isinstance(value, dict) else value
    else:
        children = value.value if kind == "sequence" else value if isinstance(value, (list, tuple)) else []
        words = [v.value if getattr(v, "id", None) == "scalar" else v for v in children]
        if executable and words and all(isinstance(v, str) for v in words):
            return _shell_writes(shlex.join(words))
        return any(_config_writes(v, executable, language, seen) for v in children)
    shell = next((v for k, v in pairs if str(k).lower() == "shell"), None)
    shell = shell.value if getattr(shell, "id", None) == "scalar" else shell
    language = _language(shell) if isinstance(shell, str) else language
    return any(_config_writes(v, executable or str(k).lower() in {
        "scripts", "run", "command", "entrypoint", "programarguments"}, language, seen) for k, v in pairs)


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
    token, write = False, False
    for doc in docs:
        s, t = _assignments(doc)
        scope, token = scope or s, token or t
        write |= _config_writes(doc)
    return scope, token, write


def _python(text):
    tree = ast.parse(text)
    parents = {child: parent for parent in ast.walk(tree) for child in ast.iter_child_nodes(parent)}
    binding_guards = {}
    has_graph = bool(GRAPH.search(text) or API.search(text))
    aliases = {a.asname or a.name: (n.module + "." if isinstance(n, ast.ImportFrom) and n.module else "") + a.name
               for n in ast.walk(tree) if isinstance(n, (ast.Import, ast.ImportFrom)) for a in n.names}

    def owner(node):
        while node in parents and not isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda, ast.ClassDef)):
            if isinstance(parents[node], ast.arguments) and node in parents[node].defaults + parents[node].kw_defaults:
                node = parents[parents[node]]
            node = parents[node]
        return node

    def guards(node):
        result = set(binding_guards.get(node, ()))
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

    def bind(target, alternatives, parent, conditional=False):
        if isinstance(target, (ast.Tuple, ast.List)):
            for i, child in enumerate(target.elts):
                bind(child, [v.elts[i] if isinstance(v, (ast.Tuple, ast.List)) and len(v.elts) == len(target.elts)
                             else None for v in alternatives], parent, conditional)
            return
        values = [v if v is not None else ast.Constant(value="\x00") for v in alternatives]
        value = values[0]
        for other in values[1:]:
            value = ast.IfExp(test=ast.Constant(value=True), body=value, orelse=other)
        n = ast.copy_location(ast.Assign(targets=[target], value=value), target)
        parents[n] = parent
        if conditional:
            binding_guards[n] = {(parent, "body")}
        bindings.setdefault((owner(n), ast.unparse(target)), []).append(n)

    for n in ast.walk(tree):
        if isinstance(n, (ast.For, ast.AsyncFor, ast.comprehension)):
            alternatives = n.iter.elts if isinstance(n.iter, (ast.List, ast.Tuple, ast.Set)) else [None]
            bind(n.target, alternatives or [None], n, conditional=True)
        elif isinstance(n, (ast.With, ast.AsyncWith)):
            for item in n.items:
                if item.optional_vars is not None:
                    bind(item.optional_vars, [item.context_expr], n)
    defaults = {}
    for n in ast.walk(tree):
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)):
            args = n.args.posonlyargs + n.args.args
            pairs = list(zip(args[-len(n.args.defaults):], n.args.defaults)) if n.args.defaults else []
            pairs += list(zip(n.args.kwonlyargs, n.args.kw_defaults))
            defaults[n] = {a.arg: d for a, d in pairs if d is not None}

    def expanded(node, depth=0):
        remaining[0] -= 1
        if remaining[0] < 0 or depth > 100:
            raise ValueError("static keyword expansion too complex")
        if not isinstance(node, ast.Dict):
            return {None: ast.Constant(value="\x00")}
        result = {}
        for key, child in zip(node.keys, node.values):
            if key is None:
                result.update(expanded(child, depth + 1))
            elif isinstance(key, ast.Constant) and isinstance(key.value, str):
                result[key.value] = child
            else:
                result[None] = ast.Constant(value="\x00")
        return result

    def argument(call, keys, index=0):
        keywords = {}
        for k in call.keywords:
            keywords.update({k.arg: k.value} if k.arg else expanded(k.value))
        result = next((v for k, v in keywords.items() if k in keys), call.args[index] if len(call.args) > index else None)
        return ast.IfExp(body=result, orelse=keywords[None]) if None in keywords and result is not None else keywords.get(None, result)

    remaining = [100_000]

    def prior_bindings(node, key=None):
        scope, key = owner(node), ast.unparse(node) if key is None else key
        while True:
            bound = bindings.get((scope, key), [])
            parameter = hasattr(scope, "args") and any(a and a.arg == key for a in (
                scope.args.posonlyargs + scope.args.args + scope.args.kwonlyargs + [scope.args.vararg, scope.args.kwarg]))
            if bound or parameter or scope not in parents:
                break
            scope = owner(parents[scope])
            if isinstance(scope, ast.ClassDef):
                scope = owner(parents[scope])
        local = scope is owner(node)
        prior = [n for n in bound if not local or (n.end_lineno, n.end_col_offset) <= (node.lineno, node.col_offset)]
        return scope, parameter, local, sorted(prior, key=lambda n: (n.lineno, n.col_offset))

    def origins(node, seen=frozenset()):
        remaining[0] -= 1
        if remaining[0] < 0 or len(seen) > 100:
            raise ValueError("static callable alias too complex")
        if node is None or id(node) in seen:
            return ()
        seen = seen | {id(node)}
        if isinstance(node, ast.IfExp):
            return origins(node.body, seen) + origins(node.orelse, seen)
        if isinstance(node, ast.Call) and symbol(node.func) in {"getattr", "builtins.getattr"} and len(node.args) >= 2:
            attrs = [ast.copy_location(ast.Attribute(value=node.args[0], attr=name, ctx=ast.Load()), node)
                     for name in values(node.args[1]) if isinstance(name, str) and "\x00" not in name]
            if attrs:
                return tuple(attrs)
        result = (node,)
        if isinstance(node, (ast.Name, ast.Attribute, ast.Subscript)):
            _, _, local, prior = prior_bindings(node)
            for n in prior:
                assigned = origins(n.value, seen)
                result = assigned if local and guards(n) <= guards(node) else result + assigned
        return result

    def symbol(node, seen=frozenset()):
        if id(node) in seen:
            return ""
        seen = seen | {id(node)}
        if isinstance(node, ast.Name):
            refs = origins(node)
            if len(refs) == 1 and refs[0] is not node:
                return symbol(refs[0], seen)
            return aliases.get(node.id, node.id)
        if isinstance(node, ast.Attribute):
            return symbol(node.value, seen) + "." + node.attr
        return ""

    def method_first(f):
        return symbol(f).rsplit(".", 1)[-1] == "request" or symbol(f).split(".")[0] in {"requests", "httpx"}

    def combine(parts):
        result = ""
        for part in parts:
            part = str(part)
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
            if len(str(result)) > 1_000_000:
                raise ValueError("static expression too large")
            results.add(result)
        return tuple(sorted(results, key=lambda v: (type(v).__name__, str(v))))

    def add(a, b):
        return a + b if isinstance(a, str) and isinstance(b, str) or isinstance(a, (int, float)) and isinstance(b, (int, float)) else "\x00"

    def formatted(template, args, kwargs=None):
        if isinstance(template, (int, float)):
            return template % args
        # Bound widths before calling Python's formatter; source strings are untrusted.
        specs = re.findall(r"%(?:\([^)]+\))?[-+ #0]*[\d.*]*(?:[a-zA-Z])", template) if kwargs is None else [
            spec for _, field, spec, _ in Formatter().parse(template) if field is not None]
        if any(any(c in spec for c in "{}*") or any(int(n) > 10000 for n in re.findall(r"\d+", spec)) for spec in specs):
            raise ValueError("static format too large")
        items = list(args.values()) if isinstance(args, dict) else list(args) if isinstance(args, tuple) else [args]
        if len(template) + len(specs) * max([10000] + [len(str(v)) for v in items + list((kwargs or {}).values())]) > 1_000_000:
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
            return (node.value,) if isinstance(node.value, (str, int, float)) else ("\x00",)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
            return choices((values(node.operand, seen),), lambda v: (+v if isinstance(node.op, ast.UAdd) else -v)
                           if isinstance(v, (int, float)) else "\x00")
        if isinstance(node, (ast.Name, ast.Attribute, ast.Subscript)):
            scope, parameter, local, prior = prior_bindings(node)
            key = ast.unparse(node)
            result = values(defaults.get(scope, {}).get(key), seen) if parameter else ("\x00",)
            if parameter:
                result = tuple(set(result) | {"\x00"})
            for n in prior:
                assigned = values(n.value, seen)
                if isinstance(n, ast.AugAssign):
                    assigned = choices((result, assigned), add) if isinstance(n.op, ast.Add) else ("\x00",)
                result = assigned if local and guards(n) <= guards(node) else tuple(set(result) | set(assigned))
            return result
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
            return choices((values(node.left, seen), values(node.right, seen)), add)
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
            conversion = "!" + chr(node.conversion) if node.conversion != -1 else ""
            return choices((values(node.value, seen), values(node.format_spec, seen) if node.format_spec else ("",)),
                           lambda v, spec: combine((v, "\x00", spec)) if "\x00" in str(v) or "\x00" in spec else
                           formatted("{0" + conversion + ":" + spec + "}", (v,), {}))
        if isinstance(node, ast.Call):
            base = argument(node, {"base_url"}, len(node.args))
            if base is not None:
                return values(base, seen)
            functions = origins(node.func)
            name = symbol(node.func).rsplit(".", 1)[-1]
            requests = [f for f in functions if symbol(f).rsplit(".", 1)[-1] in {"Request", "urlopen"}]
            if requests:
                return tuple({v for f in requests for v in values(argument(node, {"url", "full_url"},
                              int(symbol(f).endswith("Request") and method_first(f))), seen)})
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

    def scope_field(name):
        return any(part in name.lower() for part in ("scope", "permission"))

    def local_queue(node, seen=frozenset()):
        remaining[0] -= 1
        if remaining[0] < 0 or len(seen) > 100:
            raise ValueError("static queue receiver too complex")
        if id(node) in seen:
            return False
        if isinstance(node, ast.Call):
            return all(symbol(c) in {"queue.Queue", "queue.SimpleQueue", "queue.LifoQueue", "queue.PriorityQueue",
                                     "asyncio.Queue", "asyncio.LifoQueue", "asyncio.PriorityQueue"} for c in origins(node.func))
        _, parameter, _, prior = prior_bindings(node)
        return not parameter and bool(prior) and any(not guards(n) for n in prior) and all(
            local_queue(r, seen | {id(node)}) for n in prior for r in origins(n.value))

    def prepared(node, seen=frozenset()):
        if node is None or id(node) in seen:
            return [(("\x00",), ("\x00",))]
        if len(seen) > 100:
            raise ValueError("static prepared request too complex")
        result = []
        for source in origins(node):
            if source is not node:
                result.extend(prepared(source, seen | {id(node)}))
            elif isinstance(source, ast.Call):
                for f in origins(source.func):
                    name = symbol(f).rsplit(".", 1)[-1]
                    if name == "Request":
                        first = method_first(f)
                        method = argument(source, {"method"}, 0 if first else 5)
                        data = argument(source, {"data"}, 4 if first else 1)
                        methods = values(method) if method is not None else ("POST" if data is not None and not (
                            isinstance(data, ast.Constant) and data.value is None) else "GET",)
                        result.append((methods, values(argument(source, {"url", "full_url"}, int(first)))))
                    elif isinstance(f, ast.Attribute) and name in {"prepare", "prepare_request"}:
                        result.extend(prepared(f.value if name == "prepare" else argument(source, {"request"}),
                                               seen | {id(node)}))
        result = result or [(("\x00",), ("\x00",))]
        for field, index in (("method", 0), ("url", 1)):
            _, _, local, prior = prior_bindings(node, ast.unparse(node) + "." + field)
            for n in prior:
                assigned = values(n.value)
                result = [tuple(assigned if j == index else part for j, part in enumerate(parts)) for parts in result] if (
                    local and guards(n) <= guards(node)) else result + [tuple(
                        assigned if j == index else part for j, part in enumerate(parts)) for parts in result]
                if len(result) > 256:
                    raise ValueError("too many prepared request alternatives")
        return result

    scope, write, token = False, False, False
    for params in defaults.values():
        scope |= any(scope_field(name) and publishes(default) for name, default in params.items())
    for n in ast.walk(tree):
        if isinstance(n, (ast.Assign, ast.AnnAssign, ast.AugAssign, ast.NamedExpr)) and n.value is not None:
            targets = n.targets if isinstance(n, ast.Assign) else [n.target]
            target = " ".join(ast.unparse(t) for t in targets)
            regex = isinstance(n.value, ast.Call) and isinstance(n.value.func, ast.Attribute) and isinstance(
                n.value.func.value, ast.Name) and n.value.func.value.id == "re" and n.value.func.attr == "compile"
            if scope_field(target) and not regex:
                scope |= publishes(n.value)
            for t in (c for target in targets for c in ast.walk(target)):
                names = (t.id,) if isinstance(t, ast.Name) and isinstance(t.ctx, ast.Store) else (t.attr,) if isinstance(
                    t, ast.Attribute) and isinstance(t.ctx, ast.Store) else values(t.slice) if isinstance(t, ast.Subscript) and isinstance(t.ctx, ast.Store) else ()
                token |= any(TOKEN_NAME.fullmatch(str(name)) is not None for name in names)
        if isinstance(n, ast.keyword) and n.arg and scope_field(n.arg):
            scope |= publishes(n.value)
        if isinstance(n, ast.keyword) and n.arg:
            token |= bool(TOKEN_NAME.fullmatch(n.arg))
        if isinstance(n, ast.Dict):
            scope |= any(k is not None and scope_field(value(k)) and publishes(v) for k, v in zip(n.keys, n.values))
            token |= any(k is not None and any(TOKEN_NAME.fullmatch(str(v)) for v in values(k)) for k in n.keys)
        if not isinstance(n, ast.Call):
            continue
        name = symbol(n.func).rsplit(".", 1)[-1]
        if isinstance(n.func, ast.Attribute) and scope_field(ast.unparse(n.func.value)) and name in {
                "append", "extend", "add", "insert", "update", "setdefault"}:
            scope |= any(publishes(c) for c in n.args + [k.value for k in n.keywords])
        if name in {"putenv", "setdefault", "setitem", "__setitem__"} and n.args:
            token |= any(TOKEN_NAME.fullmatch(str(v)) is not None for v in values(n.args[0]))
        for f in origins(n.func):
            name = symbol(f).rsplit(".", 1)[-1]
            receivers = origins(f.value) if isinstance(f, ast.Attribute) else ()
            if receivers and all(local_queue(r) for r in receivers):
                continue
            first = name == "request" or name == "Request" and method_first(f)
            method = argument(n, {"method"}, 0 if first else 5 if name == "Request" else len(n.args))
            data = argument(n, {"data"}, 4 if first and name == "Request" else 1)
            mutates = name.lower() in {"post", "put", "patch", "delete"} or (
                method is not None and any(not isinstance(v, str) or v.lower() not in {"get", "head", "options"} for v in values(method))) or (
                first and method is None) or (
                name in {"Request", "urlopen"} and method is None and data is not None and not (
                    isinstance(data, ast.Constant) and data.value is None))
            if name == "send" and any(symbol(r.func if isinstance(r, ast.Call) else r).split(".")[0] in {
                    "requests", "httpx"} for r in receivers):
                for methods, destinations in prepared(argument(n, {"request"})):
                    write |= any(not isinstance(v, str) or v.lower() not in {"get", "head", "options"} for v in methods) and (
                        any(_publish_destination(v) for v in destinations if isinstance(v, str)) or
                        has_graph and any(not isinstance(v, str) or "\x00" in v for v in destinations))
            if not mutates:
                continue
            destinations = values(argument(n, {"url", "full_url"}, int(first)))
            for destination in destinations:
                destination = destination if isinstance(destination, str) else "\x00"
                unresolved = "\x00" in destination
                resolved = choices((values(f.value), (destination,)), lambda a, b: combine((a, b))) if isinstance(
                    f, ast.Attribute) and not re.match(r"https?://", destination, re.I) else (destination,)
                write |= any(_publish_destination(v) for v in resolved) or unresolved and has_graph
    return scope, write, token


def _script_writes(text, html=False, jsx=False):
    """Inspect request calls, keeping unresolved destinations/methods closed around social APIs."""
    if html and re.search(r"<[a-z!/][^>]*>", text, re.I):
        return any(_script_writes(script) for script in _scripts(text))
    matches = _script_tokens(text, jsx=jsx)
    words = [m.group() for m in matches]
    request = re.compile(r"(?:[\w$]+\.)*(?:axios|fetch|Request|request|get|head|options|post|put|patch|delete|open|send|sendBeacon)")
    if not any(word.endswith(".create") or word.strip("\"'`") == "create" or
            request.fullmatch(word.removesuffix(".bind").lstrip(".")) or word[:1] in {"'", '"', "`"} and request.fullmatch(
            word[1:-1] if word.startswith("`") else ast.literal_eval(word)) for word in words):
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
    starts = {end: start for start, end in pairs.items()}

    def split(start, end, separator):
        parts, first, i = [], start, start
        while i < end:
            if words[i] == separator:
                parts.append((first, i))
                first = i + 1
            i = pairs.get(i, i) + 1
        return parts + [(first, end)] if first < end else parts

    bindings, module_aliases = {}, {}
    for i in range(len(words) - 3):
        if words[i] == "import" and words[i + 2] == "from" and words[i + 3][:1] in {"'", '"'}:
            module = ast.literal_eval(words[i + 3]).removeprefix("node:")
            if module in {"axios", "http", "https"}:
                module_aliases[blocks[i], words[i + 1]] = module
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
        if words[i + 2] != "=":
            bindings.setdefault((blocks[i], words[i + 1]), []).append(None)
            continue
        start = end = i + 3
        while end < len(words) and words[end] not in {";", ",", "}"}:
            if end > start and "\n" in text[matches[end - 1].end():matches[end].start()] and words[end - 1] != "+" and words[end] != "+":
                break
            end = pairs.get(end, end) + 1
        bindings.setdefault((blocks[i], words[i + 1]), []).append((i, start, end))

    for i in range(len(words) - 2):
        if not re.fullmatch(r"[\w$]+(?:\.[\w$]+)*", words[i]) or words[i + 1] != "=" or (
                words[i + 2] in {"=", ">"} or i and words[i - 1] in {"const", "let", "var", "=", "!", "<", ">"}):
            continue
        key = next(((blocks[i][:d], words[i]) for d in range(len(blocks[i]), -1, -1)
                    if (blocks[i][:d], words[i]) in bindings), (blocks[i], words[i]))
        start = end = i + 2
        while end < len(words) and words[end] not in {";", ",", "}"}:
            if end > start and "\n" in text[matches[end - 1].end():matches[end].start()] and words[end - 1] != "+" and words[end] != "+":
                break
            end = pairs.get(end, end) + 1
        bindings.setdefault(key, []).append((i, start, end))

    parameter_tokens, arrow_parameters, function_scopes = set(), [], set()

    def parameters(start, end):
        names = set()
        for a, b in split(start, end, ","):
            b = split(a, b, "=")[0][1]
            while a < b and words[a] == ".":
                a += 1
            if a < b and words[a] in {"{", "["}:
                for c, d in split(a + 1, pairs[a], ","):
                    colon = split(c, d, ":")[0][1] if words[a] == "{" else d
                    names.update(parameters(colon + 1 if colon < d else c, d))
            elif a < b and re.fullmatch(r"[\w$]+", words[a]):
                names.add(words[a])
                parameter_tokens.add(a)
        return names

    for i, word in enumerate(words):
        if word == "function" and i + 2 < len(words) and words[i + 2] == "(":
            bindings.setdefault((blocks[i], words[i + 1]), []).append(None)
        arrow = word == "=" and words[i + 1:i + 2] == [">"]
        if word == ")" and words[i + 1:i + 2] == ["{"] and not (
                starts[i] and words[starts[i] - 1] in {"if", "while", "for", "switch", "with"}):
            a, b, body = starts[i] + 1, i, i + 1
        elif arrow:
            a, b = (starts[i - 1] + 1, i - 1) if words[i - 1] == ")" else (i - 1, i)
            body = i + 2
        else:
            continue
        names = parameters(a, b)
        if body < len(words) and words[body] == "{":
            if arrow or words[starts[i] - 1] != "catch":
                function_scopes.add(blocks[body] + (body,))
            for name in names:
                bindings.setdefault((blocks[body] + (body,), name), []).append(None)
        elif arrow:
            end = body
            while end < len(words) and words[end] not in {";", ",", "}", ")", "]"}:
                end = pairs.get(end, end) + 1
            arrow_parameters.append((body, end, names))

    for i, word in enumerate(words[:-1]):
        if word != "var":
            continue
        scope = max((s for s in function_scopes if blocks[i][:len(s)] == s), key=len, default=())
        if scope != blocks[i]:
            names = words[i + 2:pairs[i + 1]] if words[i + 1] in {"{", "["} else [words[i + 1]]
            for name in names:
                if re.fullmatch(r"[\w$]+", name):
                    bindings.setdefault((scope, name), []).append(None)

    def lexical_key(name, at):
        if any(a <= at < b and name in names for a, b, names in arrow_parameters):
            return None
        return next(((blocks[at][:d], name) for d in range(len(blocks[at]), -1, -1)
                     if (blocks[at][:d], name) in bindings), None)

    def bound(start, end, at, seen):
        if end != start + 1 or (blocks[at], words[start]) in seen:
            return None
        key = blocks[at], words[start]
        candidates = bindings.get(key, [])
        # Resolve only immutable, unambiguous bindings in the same block; an expression arrow may shadow them.
        if len(candidates) == 1 and candidates[0] is not None:
            i, a, b = candidates[0]
            if words[i] == "const" and b <= at and "with" not in words[i:at] and not any(words[j:j + 2] == ["=", ">"] for j in range(i, at)):
                return a, b, i, seen | {key}
        return None

    def request_name(start, end, at, seen=frozenset(), candidate=None):
        remaining[0] -= 1
        if remaining[0] < 0 or len(seen) > 100:
            raise ValueError("static request alias too complex")
        if start < end and words[start] == "(" and pairs.get(start) == end - 1:
            return request_name(start + 1, end - 1, at, seen)
        question = split(start, end, "?")[0][1] if start < end else end
        if question < end:
            depth, i = 0, question + 1
            while i < end:
                if words[i] == ":" and depth == 0:
                    return request_name(question + 1, i, at, seen) + request_name(i + 1, end, at, seen)
                depth += (words[i] == "?") - (words[i] == ":")
                i = pairs.get(i, i) + 1
        opening = starts.get(end - 1, start) if start < end and words[end - 1] == ")" else start
        if opening > start and words[opening - 1].endswith(".bind"):
            target = opening - 1
            resolved = request_name(start, target, at, seen) if words[target] == ".bind" else (
                request_name(start, start + 1, at, seen, words[target][:-5]) if target == start else None)
            if resolved is None and words[target].startswith(".") and (base := member_name(start, target, at)):
                resolved = request_name(start, target + 1, at, seen, base + words[target][:-5])
            if resolved:
                return [(name, args + split(opening + 1, end - 1, ",")[1:]) for name, args in resolved]
        word = candidate if candidate is not None else member_name(start, end, at)
        if word is None:
            return []
        results = []
        for depth in range(len(blocks[at]), -1, -1):
            key = blocks[at][:depth], word
            if key not in bindings:
                continue
            if key not in seen:
                for binding in bindings[key]:
                    if binding is not None:
                        i, a, b = binding
                        if b <= at:
                            results.extend(request_name(a, b, i, seen | {key}))
                            if len(results) > 256:
                                raise ValueError("too many static callable alternatives")
            break
        root, dot, tail = word.partition(".")
        if dot:
            for base, args in request_name(start, start + 1, at, seen, candidate=root):
                if base != root and base.endswith("axios"):
                    for method in default_methods.get(root, []):
                        if method not in default_methods.setdefault(base, []):
                            default_methods[base].append(method)
                    for field in ("url", "baseURL"):
                        for value in default_locations.get((root, field), []):
                            if value not in default_locations.setdefault((base, field), []):
                                default_locations[base, field].append(value)
                results.append((base + dot + tail, args))
        if len(results) > 256:
            raise ValueError("too many static callable alternatives")
        word = canonical_member(word, at, seen)
        return results or ([(word, [])] if request.fullmatch(word) else [])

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

    factories = {}

    def member_name(start, end, at, depth=0, seen=frozenset()):
        if depth > 100:
            raise ValueError("static script member too complex")
        if start < end and words[start] == "(" and pairs.get(start) == end - 1:
            return member_name(start + 1, end - 1, at, depth + 1, seen)
        if end == start + 1 and re.fullmatch(r"[\w$]+(?:\.[\w$]+)*", words[start]):
            return words[start]
        if start < end and words[end - 1] == ")":
            opening = starts[end - 1]
            callee = member_name(start, opening, at, depth + 1, seen)
            args = split(opening + 1, end - 1, ",")
            if callee == "require" and len(args) == 1:
                module = literal(*args[0], at).removeprefix("node:")
                return module if module in {"http", "https", "axios", "node-fetch", "undici"} else None
            callee = canonical_member(callee, at, seen) if callee else ""
            if callee.endswith(".axios.create") or callee == "axios.create":
                client = f"_hg1_factory_{opening}.axios"
                factories[client] = (callee[:-7], args[0] if args else None, at)
                return client
            return None
        if start < end and words[end - 1] == "]":
            opening = starts[end - 1]
            base, prop = member_name(start, opening, at, depth + 1, seen), literal(opening + 1, end - 1, at)
        elif start < end and re.fullmatch(r"\.[\w$]+(?:\.[\w$]+)*", words[end - 1]):
            base, prop = member_name(start, end - 1, at, depth + 1, seen), words[end - 1][1:]
        else:
            return None
        return base + "." + prop if base and re.fullmatch(r"[\w$]+(?:\.[\w$]+)*", prop) else None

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

    def collection(receiver, at):
        key = lexical_key(receiver, at)
        candidates = bindings.get(key, [])
        if len(candidates) != 1 or candidates[0] is None:
            return False
        i, start, end = candidates[0]
        if end > at or words[start] != "new" or start + 3 >= end or words[start + 1] not in {
                "Map", "Set", "WeakMap", "WeakSet"} or words[start + 2] != "(" or pairs[start + 2] != end - 1:
            return False
        constructor = words[start + 1]
        # A shadowed constructor, escaped object or replaced method is not proven local.
        if any((w == constructor or w.startswith(constructor + ".") or w.endswith("." + constructor))
               and not (j > 0 and words[j - 1] == "new" and w == constructor)
               for j, w in enumerate(words)) or "with" in words[i:at]:
            return False
        # A closure may run after its source location; inspect later mutations and sibling callbacks too.
        for j in range(end, pairs[key[0][-1]] if key[0] else len(words)):
            if j in parameter_tokens or lexical_key(receiver, j) != key:
                continue
            word = words[j]
            if word != receiver and not word.startswith(receiver + "."):
                continue
            prop, after = word[len(receiver) + 1:], j + 1
            if word == receiver and words[j + 1:j + 2] == ["["]:
                closing = pairs[j + 1]
                prop, after = literal(j + 2, closing, j), closing + 1
            if prop not in {"get", "has", "set", "add", "delete", "clear"} or words[after:after + 1] != ["("]:
                return False
        return True

    has_api = bool(GRAPH.search(text) or API.search(text))

    def writes(method, dest, name):
        return method.upper() not in {"GET", "HEAD", "OPTIONS"} and (
            _publish_destination(dest) or "\x00" in dest
            or not re.match(r"https?://", dest, re.I) and (has_api or name not in {"fetch", "request"}))

    def callee_start(end):
        start = starts[end - 1] if words[end - 1] in {")", "]"} else end - 1
        if start > 0 and (words[end - 1] == "]" or words[start].startswith(".") and words[start] != ".bind"):
            return callee_start(start)
        if start < end - 1 and start > 0 and words[start - 1].endswith(".bind"):
            return callee_start(start - 1) if words[start - 1] == ".bind" else start - 1
        if start < end - 1 and words[end - 1] == ")" and start > 0 and (
                re.fullmatch(r"[\w$.]+", words[start - 1]) and words[start - 1] not in {
                    "return", "throw", "await", "yield", "new", "if", "while", "for", "switch", "with", "catch", "function"}
                or words[start - 1] in {")", "]"}):
            return callee_start(start)
        return start

    def canonical_member(member, at, seen=frozenset()):
        if len(seen) > 100:
            raise ValueError("static default alias too complex")
        name, dot, tail = member.partition(".")
        for depth in range(len(blocks[at]), -1, -1):
            key = blocks[at][:depth], name
            if key not in bindings:
                if key in module_aliases:
                    return module_aliases[key] + dot + tail
                continue
            candidates = bindings[key]
            if key not in seen and len(candidates) == 1 and candidates[0] is not None:
                i, a, b = candidates[0]
                if words[i] in {"const", "let", "var"} and b <= at and (alias := member_name(a, b, i, seen=seen | {key})):
                    return canonical_member(alias + dot + tail, i, seen | {key})
            break
        return member

    default_methods, default_locations = {}, {}  # callbacks may change defaults; retain every possible value
    for i in range(1, len(words) - 1):
        if words[i] != "=" or words[i + 1] in {"=", ">"}:
            continue
        member = member_name(callee_start(i), i, i)
        member = canonical_member(member, i) if member else None
        if not member or not member.endswith((".defaults.method", ".defaults.url", ".defaults.baseURL", ".defaults")):
            continue
        start = end = i + 1
        while end < len(words) and words[end] not in {";", ",", "}"}:
            if end > start and "\n" in text[matches[end - 1].end():matches[end].start()] and words[end - 1] != "+" and words[end] != "+":
                break
            end = pairs.get(end, end) + 1
        if member.endswith(".defaults"):
            config = properties(start, end, i)
            method = "\x00" if config is None else literal(*config["method"], i) if "method" in config else "GET"
            client = member[:-9]
            locations = {key: "\x00" if config is None else literal(*config[key], i)
                         for key in ("url", "baseURL") if config is None or key in config}
        elif member.endswith(".defaults.method"):
            method, client = literal(start, end, i), member[:-16]
            locations = {}
        else:
            client, field = member.rsplit(".defaults.", 1)
            method, locations = None, {field: literal(start, end, i)}
        if method is not None:
            default_methods.setdefault(client, []).append(method or "GET")
        for key, value in locations.items():
            default_locations.setdefault((client, key), []).append(value)

    def client_defaults(client, seen=frozenset()):
        remaining[0] -= 1
        if remaining[0] < 0 or len(seen) > 100 or client in seen:
            raise ValueError("static factory defaults too complex")
        defaults = {"method": "GET", "url": "\x00", "baseURL": ""}
        if client in factories:
            parent, config, at = factories[client]
            defaults = client_defaults(parent, seen | {client})
            props = properties(*config, at) if config else {}
            defaults.update({key: "\x00" if props is None else literal(*props[key], at)
                             for key in defaults if props is None or key in props})
        methods = [defaults["method"]] + default_methods.get(client, [])
        defaults["method"] = "\x00" if any(m.upper() not in {"GET", "HEAD", "OPTIONS"} for m in methods) else "GET"
        for key in ("url", "baseURL"):
            if any(value != defaults[key] for value in default_locations.get((client, key), [])):
                defaults[key] = "\x00"
        return defaults

    calls = []
    for i in range(len(words) - 1):
        if words[i + 1] != "(":
            continue
        start = callee_start(i + 1)
        for name, args in request_name(start, i + 1, i):
            calls.append((i, name, args + split(i + 2, pairs[i + 1], ",")))
    opened = {}
    for i, word, args in calls:
        if word.endswith(".open") and len(args) >= 2:
            opened.setdefault(word.rsplit(".", 1)[0], []).append((i, args))
    for i, word, args in calls:
        call_name = word.rsplit(".", 1)[-1]
        name = call_name.lower()
        receiver = word.rsplit(".", 1)[0] if "." in word else ""
        if name == "open":
            continue
        if name == "send":
            if any(writes(literal(*args[0], at), literal(*args[1], at), name)
                   for at, args in opened.get(receiver, [])):
                return True
            continue
        if name == "delete" and collection(receiver, callee_start(i + 1)):
            continue
        client = canonical_member(word if name == "axios" else receiver, i)
        inherited = default_methods.get(client, [])
        defaults = client_defaults(client)
        default = defaults["method"]
        if not args:
            if name in {"axios", "request"} and client.endswith("axios") and writes(
                    default, defaults["baseURL"] + defaults["url"], name):
                return True
            continue
        fallback = default if name == "axios" or name == "request" and (inherited or client.endswith("axios")) else "\x00"
        method = ("POST" if name == "sendbeacon" else name.upper() if name in {
            "get", "head", "options", "post", "put", "patch", "delete"} else default)
        target = args[0]
        dest = literal(*target, i)
        config = properties(*args[0], i) if name in {"axios", "request"} and call_name != "Request" else None
        if name in {"axios", "request"} and call_name != "Request" and (config is not None or len(args) == 1 and "\x00" in dest):
            if config is None:
                return True
            method = (literal(*config["method"], i) or fallback) if "method" in config else default
            target = config.get("url", config.get("uri"))
            dest = literal(*target, i) if target else defaults["url"]
        elif name == "request" and call_name != "Request" and not client.endswith("axios") and not re.match(r"https?://", dest, re.I):
            method = dest
            target = args[1] if len(args) > 1 else args[0]
            dest = literal(*target, i)
        elif name in {"axios", "fetch", "request"} and len(args) > 1:
            config = properties(*args[1], i)
            method = "\x00" if config is None else (literal(*config["method"], i) or fallback) if "method" in config else method
        if client and not re.match(r"https?://", dest, re.I):
            base = literal(*config["baseURL"], i) if config and "baseURL" in config else defaults["baseURL"]
            dest = base + dest
        if writes(method, dest, name):
            return True
    return False


def _shell_writes(text, depth=0):
    if depth > 100:
        raise ValueError("static command nesting too deep")
    has_api = bool(GRAPH.search(text) or API.search(text))
    for line in text.replace("\\\n", " ").splitlines():
        if not re.search(r"\b(?:curl|wget)\b|\b(?:python[\d.]*|(?:ba|z)?sh)\s+[^\n]*?-c\b|"
                         r"\b(?:node|nodejs|bun)\s+[^\n]*?(?:-[ep]|--eval|--print)\b|\bdeno\s+eval\b", line):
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
            for i, word in enumerate(words):
                name = Path(word).name
                flags = {"-c"} if re.fullmatch(r"python(?:\d+(?:\.\d+)*)?|(?:ba|z)?sh", name) else {
                    "-e", "--eval", "-p", "--print"} if name in {"node", "nodejs", "bun"} else {"eval"} if name == "deno" else set()
                language = _language(name) if flags else ".sh"
                for j in range(i + 1, len(words) - 1) if flags else ():
                    if words[j] in flags and (_python(words[j + 1])[1] if language == ".py" else
                            _script_writes(words[j + 1]) if language == ".js" else _shell_writes(words[j + 1], depth + 1)):
                        return True
            tool = next((i for i, w in enumerate(words) if Path(w).name in {"curl", "wget"}), None)
            if tool is None:
                continue
            transfers, options, destinations, ended = [], [], [], False
            args = iter(words[tool + 1:])
            for word in args:
                if not ended and Path(words[tool]).name == "curl" and word in {"--next", "-:"}:
                    transfers.append((options, destinations))
                    options, destinations = [], []
                    continue
                if word == "--":
                    ended = True
                    continue
                if ended or not word.startswith("-"):
                    if re.match(r"https?://", word, re.I):
                        destinations.append(word)
                    continue
                if Path(words[tool]).name == "curl" and word.startswith("-") and not word.startswith("--"):
                    for j, flag in enumerate(word[1:], 2):
                        if flag in "AbcCdDeEFHKmoPQrtTuUwxXyYz":
                            options.append(("-" + flag, word[j:] or next(args, "?")))
                            break
                        options.append(("-" + flag, None))
                else:
                    flag, equals, value = word.partition("=")
                    if flag in {"-X", "--request", "--method", "--form", "--form-string", "--data", "--data-raw",
                                "--data-binary", "--data-urlencode", "--data-ascii", "--json", "--post-data", "--post-file",
                                "--upload-file", "--header", "--output", "--user-agent", "--url"} and not equals:
                        value = next(args, "?")
                    options.append((flag, value))
                    if flag == "--url":
                        destinations.append(value)
            for options, destinations in transfers + [(options, destinations)]:
                method, data, read = None, False, False
                for flag, value in options:
                    if flag in {"-X", "--request", "--method"}:
                        method = value or "?"
                    elif flag.startswith("-X") and not flag.startswith("--"):
                        method = flag[2:]
                    elif flag in {"-G", "--get", "-I", "--head"}:
                        read = True
                    elif flag in {"-d", "-F", "-T"} or flag.startswith(("--form", "--data", "--json", "--post-data", "--post-file", "--upload-file")):
                        data = True
                if (method or ("POST" if data and not read else "GET")).upper() not in {"GET", "HEAD", "OPTIONS"} and (
                        any(_publish_destination(v) for v in destinations) or has_api and (
                            not destinations or any("$" in (urlsplit(v).hostname or "") for v in destinations))):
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
            code_area = top not in {"00-research", "01-plan", "07-outputs", "08-audit"}
            source = top in RUNTIME or code_area and p.suffix.lower() in SOURCE
            shebang_candidate = code_area and not p.suffix
            if rel in EXEMPT or not (config or source or shebang_candidate) or p.suffix.lower() in BINARY:
                continue
            try:
                if not p.is_file():
                    raise OSError("not a regular file")
                raw = p.read_bytes()
                if not config and not source and not raw.startswith(b"#!"):
                    continue
                source |= raw.startswith(b"#!")
                plist = plistlib.loads(raw) if p.suffix.lower() == ".plist" else None
                text = json.dumps(plist, default=str) if p.suffix.lower() == ".plist" else raw.decode(json.detect_encoding(raw))
                if "\x00" in text:
                    raise UnicodeError("NUL in text")
                scope, token, graph_write = (*_assignments(plist), _config_writes(plist)) if p.suffix.lower() == ".plist" else _config(p, text) if config else (False, False, False)
                language = _language(text.splitlines()[0]) if text.startswith("#!") else p.suffix.lower()
                if language == ".py":
                    py_scope, graph_write, py_token = _python(text)
                    scope, token = scope or py_scope, token or py_token
                elif source and not config:
                    script = language in {".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".html"}
                    scope |= _source_scopes(text, shell=language in {".sh", ".bash", ".zsh"},
                                            script=script, html=p.suffix.lower() == ".html", jsx=language in {".jsx", ".tsx"})
                    graph_write = _script_writes(text, html=p.suffix.lower() == ".html", jsx=language in {".jsx", ".tsx"}) if script else _shell_writes(text)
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
                    f"any(any(n in k.lower() for n in ('scope', 'permission')) and ('publish' in v.lower() or re.search({SCOPES.pattern!r}, v, re.I)) "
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

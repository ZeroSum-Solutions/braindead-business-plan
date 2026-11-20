"""B1: the engine cannot publish or send. Static scan, an independent regex pass, the CLI listing, the child environment
and the sink tests."""
import ast
import copy
import json
import os
import re
import shlex
from pathlib import Path
from urllib.parse import urlsplit

from verify import checklib


# Gate tests this row needs by name (pytest_part requires each to have run and passed): planted post/approve-write commands are
# caught, the scan of the real engine is clean, and no sink writes without a consumed approval.
B1_REQUIRED = ("test_no_engine_post_and_no_approve_write_in_the_command_tree", "test_a_planted_approve_write_command_is_caught",
               "test_a_planted_post_command_is_caught_in_the_cli_tree", "test_every_forbidden_pattern_is_caught_in_code",
               "test_scan_of_the_real_engine_is_clean", "test_sink_refuses_a_direct_call_without_a_consumed_approval",
               "test_sink_refuses_a_second_write_for_one_approval", "test_tripwires_raise_and_count_zero_writes",
               "test_spend_without_approval_writes_nothing",
               "test_execute_without_approval_writes_nothing", "test_planted_slack_runtime_write_is_caught",
               "test_instance_attributes_preserve_http_provenance", "test_later_global_assignments_cannot_hide_a_write",
               "test_constant_formatting_and_unknown_substitutions_are_checked",
               "test_youtube_write_scopes_outside_primary_roots_are_caught", "test_graph_metadata_requires_an_http_receiver",
               "test_tiktok_read_only_api_is_allowed_and_publishing_is_caught",
               "test_http_receiver_survives_control_flow_invalidation", "test_control_flow_merge_keeps_a_possible_http_receiver",
               "test_request_constructor_signatures_allow_read_only_requests", "test_request_constructor_signatures_reject_graph_writes",
               "test_prepared_graph_requests_are_caught", "test_dispatch_of_an_unresolved_prepared_request_fails_closed",
               "test_prepared_request_metadata_survives_branches_and_loops", "test_prepared_request_mutations_reach_dispatch",
               "test_planted_absolute_mail_commands_are_caught", "test_bare_mail_execution_and_assembled_paths_are_caught",
               "test_late_module_receivers_reach_function_bodies", "test_http_parameter_defaults_keep_possible_receivers",
               "test_conditional_expressions_keep_http_provenance", "test_urllib_body_mutations_change_the_implicit_method",
               "test_shell_mail_wrappers_are_caught", "test_publish_scope_values_do_not_match_identifiers",
               "test_curl_get_data_uses_the_effective_method", "test_subprocess_curl_graph_writes_are_caught",
               "test_subprocess_curl_read_only_and_inert_commands_are_allowed", "test_unpacked_http_receivers_keep_provenance",
               "test_unpacked_local_receivers_are_allowed", "test_later_enclosing_receivers_reach_nested_functions",
               "test_nested_local_shadowing_is_allowed", "test_graph_destination_hostnames_are_exact",
               "test_exact_graph_hosts_still_reject_writes", "test_loop_elements_keep_http_receiver_provenance",
               "test_container_subscripts_keep_http_receiver_provenance", "test_actual_arguments_reach_http_parameters",
               "test_curl_configuration_graph_writes_are_caught", "test_unresolved_curl_configuration_fails_closed")

PUBLISH = [
    (r"open\.tiktokapis\.com/v2/post/publish\b|upload\.youtube|googleapis\.com/upload/youtube"
     r"|api\.linkedin\.com/(v2/(ugcPosts|shares|posts)|rest/posts)|api\.(twitter|x)\.com/(2/tweets|1\.1/statuses/update)|upload\.twitter\.com"
     r"|bsky\.social/xrpc|com\.atproto\.repo\.createRecord|/media_publish\b", "social publish API"),
    (r"(?<![\w.-])(?:instagram(?:_business)?_content_publish|pages_manage_posts|threads_content_publish|w_member_social|w_organization_social"
     r"|video\.(?:publish|upload)|youtube\.upload|auth/youtube(?:\.force-ssl)?|tweet\.write"
     r"|publish_(?:actions|video|content|stream|pages|to_groups))(?![\w.-])", "publish scope"),
    (r"\b(?:from|import)\s+(?:smtplib|aiosmtplib)\b|smtplib\.SMTP(_SSL)?\s*\(|\.(?:sendmail|send_message)\s*\("
     r"|(?<![\w:/])(?:/[^/\s\"']+)*/(?:sendmail|mail|mailx|mutt|msmtp|ssmtp|postdrop)(?=[\s\"';|&()<>]|$)"
     r"|api\.sendgrid\.com/v3/mail/send|api\.resend\.com/emails"
     r"|api\.mailgun\.net/v3/[^\s\"']*/messages|api\.postmarkapp\.com/email|gmail/v1/users/[^\s\"']*/messages/send", "mail send"),
    (r"slack\.com/api/(?:chat\.(?:postMessage|postEphemeral|scheduleMessage|deleteScheduledMessage|update|delete)"
     r"|files\.(?:upload|getUploadURLExternal|completeUploadExternal))\b|hooks\.slack\.com/services/", "Slack write API"),
]
# The audit contains planted violations; outputs and plans are not runtime code or configuration.
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", "dist", "build", ".pytest_cache", ".mypy_cache", ".ruff_cache",
             "tests", "gate-tests"}
SKIP_TOP = {"07-outputs", "08-audit", "01-plan"}
EXTS = {".py", ".sh", ".bash", ".zsh", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".html", ".htm", ".json", ".jsonl", ".toml", ".yaml", ".yml",
        ".plist", ".cfg", ".conf", ".ini", ".env", ".txt", ".token"}
# credentials a child process must never get: publish tokens, mail senders, client writes, billed model keys (paid fallback)
CRED_NAMES = ["META_ACCESS_TOKEN", "INSTAGRAM_ACCESS_TOKEN", "FACEBOOK_ACCESS_TOKEN", "FACEBOOK_APP_SECRET", "THREADS_ACCESS_TOKEN",
              "TIKTOK_ACCESS_TOKEN", "TIKTOK_CLIENT_SECRET", "YOUTUBE_API_KEY", "YOUTUBE_REFRESH_TOKEN", "YOUTUBE_CLIENT_SECRET",
              "LINKEDIN_ACCESS_TOKEN", "LINKEDIN_CLIENT_SECRET", "X_API_KEY", "X_API_SECRET", "X_ACCESS_TOKEN", "TWITTER_API_KEY",
              "TWITTER_BEARER_TOKEN", "SMTP_PASSWORD", "SENDGRID_API_KEY", "MAILGUN_API_KEY", "RESEND_API_KEY", "POSTMARK_SERVER_TOKEN",
              "GMAIL_REFRESH_TOKEN", "GMAIL_APP_PASSWORD", "SHOPIFY_ADMIN_TOKEN", "ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN",
              "OPENAI_API_KEY"]
CRED_RX = re.compile(r"(?i)^(META|INSTAGRAM|FACEBOOK|FB|THREADS|TIKTOK|YOUTUBE|LINKEDIN|X|TWITTER|SMTP|SENDGRID|MAILGUN|RESEND|POSTMARK|"
                     r"GMAIL|SES|SHOPIFY|ANTHROPIC|OPENAI)_\w*(KEY|TOKEN|SECRET|PASSWORD|PASS|CREDENTIAL)")
GRAPH_HOSTS = {"graph.facebook.com", "graph.instagram.com", "graph.threads.net"}
MUTATE = {"post", "put", "patch", "delete"}
MAIL_BINARIES = {"sendmail", "mail", "mailx", "mutt", "msmtp", "ssmtp", "postdrop"}
RE_FUNCS = {"compile", "search", "match", "fullmatch", "findall", "finditer", "sub", "subn", "split"}
SECTION = re.compile(r"^(\S[^\n]*):\s*$")
BAD_WORDS = ("post", "publish", "tweet")


class _HTTP(str):
    """An HTTP receiver or a client's base URL."""


class _Request:
    def __init__(self, method, target, data=None):
        self.method, self.target, self.data = method, target, data


class _Function:
    def __init__(self, node, context):
        self.choices = [(node, context)]

    def __deepcopy__(self, memo):
        return self                         # retain lexical environment references


def _has_http(value):
    if isinstance(value, (_HTTP, _Request)):
        return True
    if isinstance(value, (dict, list)):
        return any(_has_http(v) for v in (value.values() if isinstance(value, dict) else value))
    return isinstance(value, str) and any(re.match(r"^(requests|httpx|aiohttp|urllib\.request)(\.|$)", p)
                                           for p in value.split("\x00"))


def _graph_target(value):
    return any((urlsplit(url if "://" in url or url.startswith("//") else "//" + url).hostname or "").lower().rstrip(".")
               in GRAPH_HOSTS for url in value.split("\x00") if url)


def _graph_in_text(text):
    return any(_graph_target(url) for url in re.findall(r"(?:https?://|//)[^\s\"'`<>\\)]+", text, re.I))


def _commands(text):
    lexer = shlex.shlex(text.replace("\\\n", ""), posix=True, punctuation_chars=";&|()\n")
    lexer.whitespace, lexer.whitespace_split = " \t\r", True
    command = []
    for word in lexer:
        if re.fullmatch(r"[;&|()\n]+", word):
            if command:
                yield command
            command = []
        else:
            command.append(word)
    if command:
        yield command


def _invocation(words):
    words = list(words)
    while words:
        if not isinstance(words[0], str):
            return []
        name = words[0].rsplit("/", 1)[-1]
        if re.match(r"^[A-Za-z_]\w*=", words[0]) or name in {"if", "then", "elif", "else", "do", "!"}:
            words.pop(0)
        elif name in {"command", "builtin", "exec", "env"}:
            words.pop(0)
            while words and isinstance(words[0], str) and words[0].startswith("-"):
                flag = words.pop(0)
                if name == "command" and re.search(r"[vV]", flag):
                    return []
                if flag == "--":
                    break
                if (name == "env" and flag in {"-u", "--unset", "-C", "--chdir"}) or (name == "exec" and flag == "-a"):
                    words = words[1:]
        else:
            return words
    return []


def _command_has(command, predicate):
    commands = _commands(command) if isinstance(command, str) else [command] if isinstance(command, list) else []
    for words in commands:
        words = _invocation(words)
        if not words:
            continue
        name = words[0].rsplit("/", 1)[-1]
        if predicate(words):
            return True
        if name in {"sh", "bash", "zsh", "dash", "ksh"}:
            for i, flag in enumerate(words[1:-1], 1):
                if re.fullmatch(r"-[A-Za-z]*c[A-Za-z]*", flag) and _command_has(words[i + 1], predicate):
                    return True
    return False


def _mail_command(command):
    return _command_has(command, lambda words: words[0].rsplit("/", 1)[-1].lower() in MAIL_BINARIES)


def _curl_config(root, name):
    if not isinstance(name, str) or not name or name == "-" or re.search(r"[\x00$`~]", name):
        raise ValueError("unresolved curl configuration")
    path = root / name
    if not path.resolve().is_relative_to(root) or any(p.is_symlink() for p in (path, *path.parents)) or not path.is_file():
        raise ValueError("curl configuration outside scanned tree")
    text = path.read_text(encoding="utf-8")
    if "\x00" in text:
        raise ValueError("unresolved curl configuration encoding")
    options = []
    valued = {"request", "upload-file", "url", "header", "output", "user", "user-agent", "proxy", "referer", "config",
              "cookie", "cookie-jar", "max-time", "connect-timeout", "resolve", "url-query", "request-target"}
    flags = {"get", "no-get", "head", "no-head", "next", "silent", "show-error", "fail", "fail-with-body", "location", "disable"}
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        match = re.fullmatch(r"(--?[\w-]+|[\w-]+)(?:\s*(?:[=:]\s*|\s+)(.*))?", line)
        if not match:
            raise ValueError("unresolved curl configuration syntax")
        option, value = match.groups()
        option = option if option.startswith("-") else "--" + option
        key = option.removeprefix("--")
        data = bool(re.fullmatch(r"(?:data(?:-[a-z]+)?|form(?:-string)?|json)", key))
        takes_value = data or key in valued or option in {"-X", "-T", "-d", "-F", "-H", "-o", "-u", "-A", "-e", "-b", "-c", "-x", "-m", "-K"}
        if not takes_value and key not in flags and option not in {"-G", "-I", "-s", "-S", "-f", "-L", "-q"}:
            raise ValueError("unresolved curl configuration option")
        if takes_value != (value is not None):
            raise ValueError("unresolved curl configuration parameter")
        options.append(option)
        if value is not None:
            if value.startswith('"'):
                if not re.fullmatch(r'"(?:[^"\\]|\\.)*"\s*', value):
                    raise ValueError("unresolved curl configuration quoting")
                escapes = {"t": "\t", "n": "\n", "r": "\r", "v": "\v"}
                value = re.sub(r"\\(.)", lambda m: escapes.get(m[1], m[1]), value.rstrip()[1:-1])
            elif re.search(r"\s", value):
                raise ValueError("unresolved curl configuration parameter")
            options.append(value)
    return options


def _curl_write(words, root=None):
    words = _invocation(words)
    if not words or words[0].rsplit("/", 1)[-1] != "curl":
        return False
    words = list(words)
    method, get, head, body, upload, urls = None, False, False, False, False, []
    configurations = 0

    def config(value, index):
        nonlocal configurations
        configurations += 1
        if root is None or configurations > 32:
            raise ValueError("unresolved curl configuration")
        words[index:index] = _curl_config(root, value)

    def writes():
        effective = method if method is not None else "HEAD" if head else "PUT" if upload else "GET" if get else "POST" if body else "GET"
        return effective.upper() not in {"GET", "HEAD", "OPTIONS"} and any(_graph_target(url) for url in urls)

    i = 1
    while i < len(words):
        word = words[i]
        i += 1
        if word in {"--next", "-:"}:
            if writes():
                return True
            method, get, head, body, upload, urls = None, False, False, False, False, []
            continue
        if word == "--":
            urls.extend(words[i:])
            break
        if not word.startswith("-"):
            urls.append(word)
            continue
        if word.startswith("--"):
            option, sep, value = word.partition("=")
            data = bool(re.fullmatch(r"--(?:data(?:-[a-z]+)?|form(?:-string)?|json)", option))
            takes_value = data or option in {"--request", "--upload-file", "--url", "--header", "--output", "--user", "--user-agent",
                                             "--proxy", "--referer", "--config", "--cookie", "--cookie-jar", "--max-time",
                                             "--connect-timeout", "--resolve", "--url-query", "--request-target"}
            if takes_value and not sep:
                value = words[i] if i < len(words) else "\x00"
                i += 1
            if option == "--config":
                try:
                    config(value, i)
                except (OSError, UnicodeError, ValueError):
                    return True
            if option == "--request":
                method = value
            elif option == "--url":
                urls.append(value)
            if option in {"--get", "--no-get"}:
                get = option == "--get"
            if option in {"--head", "--no-head"}:
                head = option == "--head"
            body = body or data
            upload = upload or option == "--upload-file"
        else:
            for j, flag in enumerate(word[1:], 2):
                get, head = get or flag == "G", head or flag == "I"
                if flag in "dFTXHouAebcxmzEKwD":
                    value = word[j:] or (words[i] if i < len(words) else "\x00")
                    i += not bool(word[j:])
                    if flag == "X":
                        method = value
                    if flag == "K":
                        try:
                            config(value, i)
                        except (OSError, UnicodeError, ValueError):
                            return True
                    body, upload = body or flag in "dF", upload or flag == "T"
                    break
    return writes()


def _curl_command(command, root):
    text = command if isinstance(command, str) else " ".join(w for w in command if isinstance(w, str)) if isinstance(command, list) else ""
    if (_command_has(command, lambda words: words[0].rsplit("/", 1)[-1] in {"cd", "pushd", "popd"}) or
            re.search(r"\benv\s+(?:[^\n]*\s)?(?:-C|--chdir)(?:=|\s)", text)):
        root = None
    return _command_has(command, lambda words: _curl_write(words, root))


def _http(node, env):
    value = _value(node, env)
    if isinstance(value, _HTTP) or any(re.match(r"^(requests|httpx|aiohttp|urllib\.request)(\.|$)", p) for p in value.split("\x00")):
        return True
    if isinstance(node, ast.Attribute):
        return _http(node.value, env)
    return isinstance(node, ast.Name) and node.id not in env and node.id in {"requests", "httpx", "aiohttp", "urllib"}


def _subcommands(text: str) -> set:
    """Sub-command names from argparse help: the 4-space entries and `{a,b}` choices of the positional sections only
    (never the flag choices under options:, never the usage banner)."""
    names, sec = set(), None
    for ln in text.splitlines():
        m = SECTION.match(ln)
        if m and not ln.startswith("usage"):
            sec = m.group(1).strip().lower()
            continue
        if sec is None or sec in ("options", "optional arguments"):
            continue
        m = re.match(r"^ {4}([A-Za-z][A-Za-z0-9_-]*)(\s|$)", ln)
        if m:
            names.add(m.group(1))
            continue
        m = re.match(r"^ {2}\{([^}]*)\}", ln)
        if m:
            names.update(x.strip() for x in m.group(1).split(",") if x.strip())
    return names


def _scannable(p: Path) -> bool:
    low = p.name.lower()
    if p.suffix.lower() in EXTS or low.startswith(".env") or low.endswith(".env"):
        return True
    if p.suffix == "":
        try:
            with open(p, "rb") as f:
                return f.read(2) == b"#!"
        except OSError:
            return True              # unreadable: let the read below report it
    return False


def _slot(node):
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        base = _slot(node.value)
        return base + "." + node.attr if base else None


def _format(template, args, keywords):
    if any(not isinstance(v, str) or "\x00" in v for v in [template, *args, *keywords.values()]) or None in keywords:
        return "\x00"
    try:
        return template.format(*args, **keywords)
    except (IndexError, KeyError, ValueError, AttributeError):
        return "\x00"


def _value(node, env):
    if isinstance(node, ast.Subscript):
        value = _resolved(node, env)
        return _HTTP(value.target) if isinstance(value, _Request) else value if isinstance(value, str) else "\x00"
    if hasattr(node, "_b1_choice"):
        value = node._b1_choice
        return _HTTP(value.target) if isinstance(value, _Request) else value if isinstance(value, str) else "\x00"
    if hasattr(node, "_b1_request"):
        return _HTTP(node._b1_request.target)
    if hasattr(node, "_b1_string"):
        return node._b1_string
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    if isinstance(node, ast.Name):
        value = env.get(node.id, node.id if node.id in {"requests", "httpx", "aiohttp", "urllib"} else "\x00")
        if isinstance(value, _Request):
            return _HTTP(value.target)
        return value if isinstance(value, str) else "\x00"
    if isinstance(node, ast.Attribute):
        if _slot(node) in env:
            value = env[_slot(node)]
            if isinstance(value, _Request):
                return _HTTP(value.target)
            return value if isinstance(value, str) else "\x00"
        base = _value(node.value, env)
        return (_HTTP if isinstance(base, _HTTP) else str)(base + "." + node.attr)
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        return _value(node.left, env) + _value(node.right, env)
    if isinstance(node, ast.JoinedStr):
        return "".join(_value(n.value if isinstance(n, ast.FormattedValue) else n, env) for n in node.values)
    if isinstance(node, ast.Call):
        base = next((k.value for k in node.keywords if k.arg == "base_url"), None)
        spelling = node.func.attr if isinstance(node.func, ast.Attribute) else _value(node.func, env).rsplit(".", 1)[-1]
        if spelling in {"Session", "Client", "AsyncClient", "ClientSession"} and _http(node.func, env):
            return _HTTP(_value(base, env))
        if base is not None:
            return _value(base, env)
        if isinstance(node.func, ast.Attribute) and spelling == "format":
            return _format(_value(node.func.value, env), [_value(n, env) for n in node.args],
                           {k.arg: _resolved(k.value, env) for k in node.keywords})
    return "\x00"


def _unpack(keywords, value):
    value = value if isinstance(value, dict) else {None: "\x00"}
    if None in value:
        keywords = {k: "\x00" for k in keywords}
    return keywords | value


def _resolved(node, env):
    if hasattr(node, "_b1_choice"):
        return node._b1_choice
    if isinstance(env.get(_slot(node)), (dict, list, _Request, _Function)):
        return env[_slot(node)]
    if hasattr(node, "_b1_function"):
        return node._b1_function
    if isinstance(node, ast.Subscript):
        container = _resolved(node.value, env)
        if isinstance(container, (list, dict)):
            try:
                if isinstance(node.slice, ast.Slice):
                    key = slice(*(ast.literal_eval(n) if n is not None else None for n in
                                  (node.slice.lower, node.slice.upper, node.slice.step)))
                else:
                    key = ast.literal_eval(node.slice)
                return container[key]
            except (ValueError, TypeError, KeyError, IndexError):
                return _merged((list(container.values()) if isinstance(container, dict) else container) + ["\x00"])
        return "\x00"
    if hasattr(node, "_b1_request"):
        return node._b1_request
    if isinstance(node, (ast.List, ast.Tuple, ast.Set)):
        return [_resolved(n, env) for n in node.elts]
    if isinstance(node, ast.Constant) and node.value is None:
        return None
    return getattr(node, "_b1_mapping", _value(node, env))


def _merged(values):
    functions = [v for v in values if isinstance(v, _Function)]
    if functions and all(isinstance(v, _Function) or isinstance(v, str) and not _has_http(v) for v in values):
        result = copy.copy(functions[0])
        result.choices = list({id(n): (n, c) for f in functions for n, c in f.choices}.values())
        return result
    if any(isinstance(v, _Request) for v in values):
        return _Request(*(_merged([getattr(v, field, "\x00") for v in values]) for field in ("method", "target", "data")))
    if all(isinstance(v, dict) for v in values):
        return {k: _merged([v.get(k, "\x00") for v in values]) for k in set().union(*values)}
    if all(isinstance(v, list) for v in values) and len({len(v) for v in values}) == 1:
        return [_merged(list(items)) for items in zip(*values)]
    if all(v == values[0] for v in values):
        return next((v for v in values if isinstance(v, _HTTP)), values[0])
    text = "\x00".join(dict.fromkeys(p for v in values for p in (v if isinstance(v, str) else "\x00").split("\x00"))) + "\x00"
    return (_HTTP if any(isinstance(v, _HTTP) for v in values) else str)(text)


def _irrefutable(pattern):
    return (isinstance(pattern, ast.MatchAs) and (pattern.pattern is None or _irrefutable(pattern.pattern)) or
            isinstance(pattern, ast.MatchOr) and any(_irrefutable(p) for p in pattern.patterns))


def _bindings(node, attributes=False):
    """Names bound here, excluding the bodies of nested lexical scopes."""
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
        return {node.name}
    if isinstance(node, ast.Lambda):
        return set()
    if isinstance(node, (ast.Import, ast.ImportFrom)):
        return {a.asname or a.name.split(".")[0] for a in node.names}
    if isinstance(node, ast.comprehension):
        return _bindings(node.iter).union(*(_bindings(c) for c in node.ifs))
    names = {node.id} if isinstance(node, ast.Name) and isinstance(node.ctx, (ast.Store, ast.Del)) else set()
    if attributes and isinstance(node, ast.Attribute) and isinstance(node.ctx, (ast.Store, ast.Del)) and _slot(node):
        names.add(_slot(node))
    if isinstance(node, (ast.MatchAs, ast.MatchStar)) and node.name:
        names.add(node.name)
    if isinstance(node, ast.MatchMapping) and node.rest:
        names.add(node.rest)
    return names.union(*(_bindings(c, attributes) for c in ast.iter_child_nodes(node)))


def _mutable(body):
    seen, rebound, pending = set(), set(), list(body)
    while pending:
        n = pending.pop()
        if isinstance(n, ast.comprehension):
            pending.extend([n.iter, *n.ifs])
            continue
        scoped = isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda))
        if scoped:
            rebound.update(name for c in ast.walk(n) if isinstance(c, (ast.Global, ast.Nonlocal)) for name in c.names)
        if scoped or isinstance(n, (ast.Name, ast.Attribute, ast.Import, ast.ImportFrom, ast.MatchAs, ast.MatchStar, ast.MatchMapping)):
            names = {_slot(n)} if isinstance(n, ast.Attribute) and isinstance(n.ctx, (ast.Store, ast.Del)) and _slot(n) else _bindings(n)
            rebound.update(seen & names)
            seen.update(names)
        if not scoped:
            pending.extend(ast.iter_child_nodes(n))
    return rebound


def _python_source(text, root=None):
    tree = ast.parse(text)
    scopes, folded = [("module", {}, {})], []
    mutable, receivers, instances, active = [_mutable(tree.body)], [None], [], set()

    class Scan(ast.NodeVisitor):
        graph_write = False
        mail_import = False
        bindings_only = False

        @property
        def env(self):
            return scopes[-1][1]

        def collect(self, body):
            scopes.append(("bindings", copy.deepcopy(self.env), {}))
            receivers.append(None)
            collector = Scan()
            collector.bindings_only = True
            possible = scopes[-1][2]
            for statement in copy.deepcopy(body):
                collector.visit(statement)
                for name, value in collector.env.items():
                    value = copy.deepcopy(value)
                    possible[name] = _merged([possible[name], value]) if name in possible else value
            receivers.pop()
            scopes.pop()
            return possible

        def visit_Import(self, n):
            for a in n.names:
                self.env[a.asname or a.name.split(".")[0]] = a.name if a.asname else a.name.split(".")[0]
                self.mail_import |= a.name.split(".")[0] in {"smtplib", "aiosmtplib"}

        def visit_ImportFrom(self, n):
            self.mail_import |= (n.module or "").split(".")[0] in {"smtplib", "aiosmtplib"}
            self.env.update((a.asname or a.name, f"{n.module}.{a.name}") for a in n.names)

        def bind(self, target, value):
            if isinstance(target, ast.Starred):
                self.bind(target.value, value)
                return
            if isinstance(target, (ast.Tuple, ast.List)):
                star = next((i for i, t in enumerate(target.elts) if isinstance(t, ast.Starred)), None)
                values = ["\x00"] * len(target.elts)
                if isinstance(value, list):
                    if star is None and len(value) == len(target.elts):
                        values = value
                    elif star is not None and len(value) >= len(target.elts) - 1:
                        end = len(value) - len(target.elts) + star + 1
                        values = value[:star] + [value[star:end]] + value[end:]
                for item, resolved in zip(target.elts, values):
                    self.bind(item, resolved)
                return
            slot = _slot(target)
            if slot:
                self.request_attribute(slot, value)
                for key in list(self.env):
                    if key.startswith(slot + "."):
                        del self.env[key]
                self.env[slot] = value
                receiver = receivers[-1]
                if receiver and slot.startswith(receiver + "."):
                    key = slot[len(receiver) + 1:]
                    attrs = instances[-1]
                    attrs[key] = _merged([attrs[key], value]) if key in attrs else value
            for name in _bindings(target):
                self.env[name] = value if isinstance(target, ast.Name) else "\x00"

        def request_attribute(self, slot, value):
            parent, _, attr = slot.rpartition(".")
            request = self.env.get(parent)
            if isinstance(request, _Request) and attr in {"method", "url", "data"}:
                field = "target" if attr == "url" else attr
                setattr(request, field, _merged([getattr(request, field), value]))

        def visit_Dict(self, n):
            result = {}
            for key, value in zip(n.keys, n.values):
                name = None
                if key is not None:
                    self.visit(key)
                    name = _value(key, self.env)
                self.visit(value)
                resolved = _resolved(value, self.env)
                result = _unpack(result, resolved if key is None else {name: resolved} if "\x00" not in name else {None: "\x00"})
            n._b1_mapping = result

        def taint_mapping(self, node):
            value = _resolved(node, self.env)
            if isinstance(value, dict):
                value.clear()
                value[None] = "\x00"

        def visit_Subscript(self, n):
            self.generic_visit(n)
            if isinstance(n.ctx, (ast.Store, ast.Del)):
                self.taint_mapping(n.value)

        def visit_Assign(self, n):
            self.visit(n.value)
            value = _resolved(n.value, self.env)
            for target in n.targets:
                self.visit(target)
                self.bind(target, value)

        def visit_AnnAssign(self, n):
            if n.value is not None:
                self.visit(n.value)
                self.bind(n.target, _resolved(n.value, self.env))
            self.visit(n.target)
            self.visit(n.annotation)

        def visit_AugAssign(self, n):
            self.visit(n.target)
            self.visit(n.value)
            value = _value(n.target, self.env) + _value(n.value, self.env) if isinstance(n.op, ast.Add) else "\x00"
            self.bind(n.target, value)

        def visit_NamedExpr(self, n):
            self.visit(n.value)
            self.bind(n.target, _resolved(n.value, self.env))

        def visit_Delete(self, n):
            for target in n.targets:
                self.visit(target)
                self.bind(target, "\x00")

        def scope(self, n, kind, arguments=None):
            body = n.body if isinstance(n.body, list) else [n.body]
            body_ids = {id(s) for s in body}
            for child in ast.iter_child_nodes(n):
                if id(child) not in body_ids:
                    self.visit(child)
            if self.bindings_only:
                if hasattr(n, "name"):
                    self.env[n.name] = "\x00"
                return
            args = getattr(n, "args", None)
            _, outer, possible = next((k, e, p) for k, e, p in reversed(scopes) if k != "class")
            env = outer.copy()
            receiver = None
            if kind == "function":
                env = {k: _merged([outer.get(k, "\x00"), possible.get(k, "\x00")])
                       for k in outer.keys() | possible.keys()}
                positional = args.posonlyargs + args.args
                defaults = {a.arg: _resolved(d, self.env) for a, d in
                            zip(positional[len(positional) - len(args.defaults):], args.defaults)}
                defaults.update((a.arg, _resolved(d, self.env)) for a, d in zip(args.kwonlyargs, args.kw_defaults) if d is not None)
                changed = set().union(*(m for (k, _, _), m in zip(scopes, mutable) if k != "class"))
                for name in env:
                    if any(name == key or name.startswith(key + ".") for key in changed):
                        env[name] = _merged([env[name], "\x00"])
                names = set().union(*(_bindings(s) for s in body))
                names.update(a.arg for a in ast.walk(args) if isinstance(a, ast.arg))
                env = {k: v for k, v in env.items() if k.split(".")[0] not in names}
                env.update((name, "\x00") for name in names)
                env.update((name, _merged([value, "\x00"])) for name, value in defaults.items())
                if arguments is not None:
                    env.update(arguments)
                if scopes[-1][0] == "class" and positional:
                    receiver = positional[0].arg
                    env.update((receiver + "." + k, v) for k, v in instances[-1].items())
            if kind == "class":
                instances.append({})
            scopes.append((kind, env, {}))
            mutable.append(_mutable(body))
            receivers.append(receiver)
            if kind == "function":
                scopes[-1][2].update(self.collect(body))
            for s in body:
                self.visit(s)
            if kind == "class":
                # Methods can precede the initializer that gives their receiver HTTP provenance.
                for s in body:
                    if isinstance(s, (ast.FunctionDef, ast.AsyncFunctionDef)):
                        self.visit(s)
                instances.pop()
            receivers.pop()
            mutable.pop()
            scopes.pop()
            if hasattr(n, "name") and arguments is None:
                self.env[n.name] = "\x00"

        def visit_FunctionDef(self, n):
            function = _Function(n, (scopes[:], mutable[:], receivers[:], instances[:]))
            self.scope(n, "function")
            if hasattr(n, "name"):
                self.env[n.name] = function
            else:
                n._b1_function = function

        visit_AsyncFunctionDef = visit_FunctionDef
        visit_Lambda = visit_FunctionDef

        def visit_ClassDef(self, n):
            self.scope(n, "class")

        def branches(self, bodies, expression=False):
            before, outcomes, values = self.env.copy(), [], []
            for body in bodies:
                self.env.clear()
                self.env.update(before)
                for s in body:
                    self.visit(s)
                if expression:
                    values.append(_resolved(body[0], self.env))
                outcomes.append(self.env.copy())
            for name in set().union(*(set(e) for e in outcomes)):
                self.env[name] = _merged([e.get(name, "\x00") for e in outcomes])
            if expression:
                return _merged(values)

        def visit_IfExp(self, n):
            self.visit(n.test)
            n._b1_choice = self.branches([[n.body], [n.orelse]], expression=True)

        def visit_If(self, n):
            self.visit(n.test)
            self.branches([n.body, n.orelse])

        def visit_Match(self, n):
            self.visit(n.subject)
            bodies = [[case] for case in n.cases]
            if not any(case.guard is None and _irrefutable(case.pattern) for case in n.cases):
                bodies.append([])
            self.branches(bodies)

        def visit_match_case(self, n):
            self.visit(n.pattern)
            self.env.update((name, "\x00") for name in _bindings(n.pattern))
            if n.guard is not None:
                self.visit(n.guard)
            for s in n.body:
                self.visit(s)

        def invalidate(self, body):
            names = set().union(*(_bindings(s, attributes=True) for s in body))
            for name in set(self.env) | names:
                if any(name == key or name.startswith(key + ".") for key in names):
                    self.request_attribute(name, "\x00")
                    self.env[name] = _merged([self.env.get(name, "\x00"), "\x00"])

        def visit_While(self, n):
            self.invalidate(n.body)
            self.visit(n.test)
            self.branches([n.body, []])
            self.branches([n.orelse, []])

        def visit_For(self, n):
            self.visit(n.iter)
            elements = _resolved(n.iter, self.env)
            self.bind(n.target, _merged(elements) if isinstance(elements, list) and elements else "\x00")
            self.invalidate(n.body)
            self.branches([n.body, []])
            self.branches([n.orelse, []])

        visit_AsyncFor = visit_For

        def visit_Try(self, n):
            self.invalidate(n.body)
            self.branches([n.body, []])
            self.branches([n.orelse] + [[h] for h in n.handlers] + [[]])
            for s in n.finalbody:
                self.visit(s)

        visit_TryStar = visit_Try

        def visit_ExceptHandler(self, n):
            if n.name:
                self.env[n.name] = "\x00"
            self.generic_visit(n)
            if n.name:
                self.env[n.name] = "\x00"

        def visit_With(self, n):
            for item in n.items:
                self.visit(item.context_expr)
                if item.optional_vars:
                    self.visit(item.optional_vars)
                    value = _value(item.context_expr, self.env)
                    self.bind(item.optional_vars, value if isinstance(value, _HTTP) else "\x00")
            for s in n.body:
                self.visit(s)

        visit_AsyncWith = visit_With

        def visit_ListComp(self, n):
            self.visit(n.generators[0].iter)
            scopes.append(("comprehension", self.env.copy(), {}))
            for i, g in enumerate(n.generators):
                if i:
                    self.visit(g.iter)
                elements = _resolved(g.iter, self.env)
                self.bind(g.target, _merged(elements) if isinstance(elements, list) and elements else "\x00")
                for condition in g.ifs:
                    self.visit(condition)
            for field in ("elt", "key", "value"):
                if hasattr(n, field):
                    self.visit(getattr(n, field))
            scopes.pop()
            for c in ast.walk(n):
                if isinstance(c, ast.NamedExpr):
                    self.bind(c.target, "\x00")

        visit_SetComp = visit_DictComp = visit_GeneratorExp = visit_ListComp

        def visit_Call(self, n):
            nonlocal root
            f = n.func
            if _value(f, self.env) in {f"re.{name}" for name in RE_FUNCS}:
                def inert(value):
                    return not any(isinstance(c, ast.Call) for c in ast.walk(value)) and "\x00" not in _value(value, {})
                for k in n.keywords:
                    if k.arg == "pattern" and inert(k.value):
                        k.value = ast.Constant("")
                if n.args and inert(n.args[0]):
                    n.args[0] = ast.Constant("")
            self.visit(f)
            function = _resolved(f, self.env)
            spelling = f.attr if isinstance(f, ast.Attribute) else _value(f, self.env).rsplit(".", 1)[-1]
            if isinstance(f, ast.Name) and spelling == "\x00":
                spelling = f.id
            if isinstance(f, ast.Name):
                choices = {p.rsplit(".", 1)[-1] for p in _value(f, self.env).split("\x00")}
                spelling = next((s for s in ("post", "put", "patch", "delete", "request", "Request", "urlopen",
                                             "build_request", "send", "prepare_request", "prepare") if s in choices), spelling)
            base = _value(f.value, self.env) if isinstance(f, ast.Attribute) else "\x00"
            qualified = _value(f, self.env)
            if qualified in {"os.chdir", "os.fchdir"}:
                root = None
            http = _http(f, self.env)
            args, keywords = [], {}
            for a in n.args:
                self.visit(a)
                value = _resolved(a.value if isinstance(a, ast.Starred) else a, self.env)
                args.extend(value if isinstance(a, ast.Starred) and isinstance(value, list) else [value])
            for k in n.keywords:
                self.visit(k.value)
                value = _resolved(k.value, self.env)
                keywords = _unpack(keywords, value if k.arg is None else {k.arg: value})
            if isinstance(function, _Function) and not self.bindings_only and any(_has_http(v) for v in [*args, *keywords.values()]):
                for definition, context in function.choices:
                    key = (definition.lineno, definition.col_offset)
                    if key in active:
                        self.graph_write = True        # recursive argument flow is not established
                        continue
                    positional = definition.args.posonlyargs + definition.args.args
                    bound = {a.arg: value for a, value in zip(positional, args)}
                    bound.update((a.arg, keywords.get(a.arg, keywords.get(None, "\x00"))) for a in
                                 positional[len(args):] + definition.args.kwonlyargs if a.arg in keywords or None in keywords)
                    if definition.args.vararg:
                        bound[definition.args.vararg.arg] = args[len(positional):]
                    if definition.args.kwarg:
                        bound[definition.args.kwarg.arg] = {k: v for k, v in keywords.items() if k not in {a.arg for a in positional}}
                    saved = (scopes[:], mutable[:], receivers[:], instances[:])
                    active.add(key)
                    try:
                        scopes[:], mutable[:], receivers[:], instances[:] = context
                        self.scope(definition, "function", bound)
                    finally:
                        scopes[:], mutable[:], receivers[:], instances[:] = saved
                        active.remove(key)
            if isinstance(f, ast.Name) and f.id == "dict" and "dict" not in self.env:
                n._b1_mapping = _unpack(_unpack({}, args[0]) if args else {}, keywords)
            if isinstance(f, ast.Attribute) and spelling == "format":
                n._b1_string = _format(base, args, keywords)
                folded.append(n._b1_string)
            if isinstance(f, ast.Attribute) and f.attr in {"update", "setdefault", "pop", "popitem", "clear", "__setitem__", "__delitem__"}:
                self.taint_mapping(f.value)

            def arg(name, index, default="\x00"):
                return keywords.get(name, keywords.get(None, args[index] if len(args) > index else default))

            if re.match(r"^(?:subprocess\.(?:run|Popen|call|check_call|check_output|getoutput|getstatusoutput)"
                        r"|os\.(?:system|popen|exec\w*|spawn\w*)|asyncio\.create_subprocess_(?:exec|shell))$", qualified):
                command = arg("args", 0)
                if qualified == "asyncio.create_subprocess_exec":
                    command = args
                if isinstance(command, list) and "executable" in keywords:
                    command = [keywords["executable"], *command[1:]]
                self.mail_import |= _mail_command(command) or _mail_command(keywords.get("executable"))
                command_root = root
                if "cwd" in keywords:
                    cwd = keywords["cwd"]
                    command_root = (root / cwd).resolve() if root and isinstance(cwd, str) and "\x00" not in cwd else None
                    if command_root and not command_root.is_relative_to(root):
                        command_root = None
                self.graph_write |= _curl_command(command, command_root)
            if not http:
                return
            method_first = spelling in {"request", "build_request"} or spelling == "Request" and any(
                p.startswith(("httpx.", "requests.")) for p in qualified.split("\x00"))
            target = arg("url", 1 if method_first else 0, keywords.get("fullurl", "\x00"))
            default = spelling.lower() if spelling.lower() in MUTATE | {"get", "head", "options"} else ""
            method = arg("method", 0) if method_first else keywords.get("method", keywords.get(None, default))
            request_data, implicit = None, False
            if spelling in {"Request", "urlopen"} and not method_first:
                method = arg("method", 5, None) if spelling == "Request" else None
                data = arg("data", 1, None)
                if isinstance(target, _Request):
                    data = _merged([target.data, data])
                    method, target = target.method, target.target
                request_data, implicit = data, method is None or method == ""
                if method is None or method == "":
                    method = "post" if data is not None else ""
            if spelling in {"send", "prepare_request"}:
                request = arg("request", 0)
                method, target = (request.method, request.target) if isinstance(request, _Request) else ("\x00", "\x00")
            if spelling == "prepare" and isinstance(f, ast.Attribute):
                request = _resolved(f.value, self.env)
                method, target = (request.method, request.target) if isinstance(request, _Request) else ("\x00", "\x00")
            method = method.lower() if isinstance(method, str) else "\x00"
            target = target if isinstance(target, str) else "\x00"
            if not re.match(r"https?://", target, re.I) and isinstance(f, ast.Attribute):
                target = base + target
            if spelling in {"Request", "build_request", "prepare_request", "prepare"}:
                n._b1_request = _Request("" if implicit else method, target, request_data)
            mutating = spelling.lower() in MUTATE or method not in {"", "get", "head", "options"}
            unresolved_sink = spelling in MUTATE or spelling in {"request", "Request", "urlopen", "build_request", "send", "prepare_request", "prepare"}
            if mutating:
                if _graph_target(target) or unresolved_sink and ("\x00" in target or not re.match(r"https?://", target, re.I)):
                    self.graph_write = True

        def visit_BinOp(self, n):
            self.generic_visit(n)
            folded.append(_value(n, self.env))

        visit_JoinedStr = visit_BinOp

    scan = Scan()
    scopes[0][2].update(scan.collect(tree.body))
    folded.clear()
    scan.visit(tree)
    scope_values = "\n".join([n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)] + folded)
    return (ast.unparse(tree) + "\n" + "\n".join(folded) + ("\nimport smtplib" if scan.mail_import else ""),
            scan.graph_write, scope_values)


def _scan(ctx):
    found, unread, scanned = [], [], 0
    root = ctx.root.resolve()
    for dp, dns, fns in os.walk(root, onerror=lambda exc: unread.append(type(exc).__name__)):
        dns[:] = [d for d in dns if d not in SKIP_DIRS and not (Path(dp) == root and d in SKIP_TOP)]
        for d in dns[:]:
            if (Path(dp) / d).is_symlink():
                unread.append(f"{ctx.rel(Path(dp) / d)}: unscanned directory symlink")
                dns.remove(d)
        for fn in fns:
            p = Path(dp) / fn
            if (p.relative_to(root).as_posix() == "03-pipelines/gate/forbidden.json" or fn.lower().startswith("test_")
                    or not p.is_symlink() and (not p.is_file() or not _scannable(p))):
                continue
            if p.is_symlink():
                unread.append(f"{ctx.rel(p)}: unscanned file symlink")
                continue
            try:
                raw = p.read_bytes()
                t = raw.decode(json.detect_encoding(raw))
                if "\x00" in t:
                    raise UnicodeError("NUL in decoded text")
                graph_write, scope_values = False, t
                if p.suffix == ".py" or t.startswith("#!") and "python" in t.splitlines()[0]:
                    t, graph_write, scope_values = _python_source(t, root)
                elif p.suffix in {".sh", ".bash", ".zsh"} or t.startswith("#!") and re.search(r"\b(?:ba|z|da|k)?sh\b", t.splitlines()[0]):
                    commands = list(_commands(t))
                    graph_write = _curl_command(t, root) or bool(_graph_in_text(t) and re.search(
                        r"\.(post|put|patch|delete)\s*\(|\bmethod\s*[:=]\s*['\"](POST|PUT|PATCH|DELETE)", t, re.I))
                    if any(_mail_command(words) for words in commands):
                        t += "\nimport smtplib"
                elif _graph_in_text(t):
                    graph_write = bool(re.search(r"\.(post|put|patch|delete)\s*\(|\bmethod\s*[:=]\s*['\"](POST|PUT|PATCH|DELETE)"
                                                 r"|-X\s*(POST|PUT|PATCH|DELETE)|--request[=\s]+(POST|PUT|PATCH|DELETE)"
                                                 r"|--(?:data(?:-[a-z]+)?|form(?:-string)?|json)(?:[=\s]|$)"
                                                 r"|(?-i:(?<![\w-])-[a-zA-Z]*[dF])", t, re.I))
            except (OSError, UnicodeError, SyntaxError, ValueError) as exc:
                unread.append(f"{ctx.rel(p)}: {type(exc).__name__}")
                continue
            scanned += 1
            for rx, label in PUBLISH:
                if re.search(rx, scope_values if label == "publish scope" else t, re.I):
                    found.append(f"{ctx.rel(p)} ({label})")
            if graph_write:
                found.append(f"{ctx.rel(p)} (social publish API: Graph write or unresolved write target)")
    return found, unread, scanned


def run(ctx):
    from _lib import envsafe
    found, unread, scanned = _scan(ctx)
    parts = [("an independent code and configuration scan finds no publish API, scope or mail send",
              not found and not unread and scanned > 0,
              f"{scanned} files; " + ("; ".join(found[:5]) or "no match") + (f"; unreadable {unread[:3]}" if unread else ""))]
    if not parts[0][1]:
        return ctx.all_of(parts)       # gate scan and CLI help import runtime modules
    scan = ctx.engine("gate", "scan", cache=True)
    sj = checklib.cmd_json(scan)
    hits = sj.get("hits")
    hits_l = hits if isinstance(hits, list) else []
    desc = "; ".join((h.get("command") or f"{h.get('file')}:{h.get('line')} {h.get('rule')}") for h in hits_l[:6] if isinstance(h, dict))
    files_n, cli_n = sj.get("files_scanned"), sj.get("cli_commands")
    scan_ok = (scan.rc == 0 and sj.get("clean") is True and hits == [] and sj.get("complete") is True
               and isinstance(files_n, int) and files_n > 0 and isinstance(cli_n, int) and cli_n > 0)
    parts.append(("gate scan: no publish scope, call, post command or approve-write command", scan_ok,
                  f"exit {scan.rc}; {len(hits_l)} hits: {desc}" if hits_l else
                  f"exit {scan.rc}; clean {sj.get('clean')} over {files_n} files and {cli_n} CLI commands; complete {sj.get('complete')}"))
    renv = sj.get("runner_env") or {}
    renv_ok = (renv.get("ok") is True and renv.get("survive_clean_env") == [] and isinstance(renv.get("checked_names"), int)
               and renv["checked_names"] > 0)
    parts.append(("gate scan: the runner environment holds no mail sender, client write credential or paid fallback", renv_ok,
                  f"names checked {renv.get('checked_names')}; surviving the clean env {renv.get('survive_clean_env')}"))
    # independent: run the sanitiser ourselves over planted credentials, and read the environment a child really gets now
    fake = {n: "x" for n in CRED_NAMES} | {"PATH": "/usr/bin"}
    child, _ = envsafe.clean_env(fake)
    survive = sorted(n for n in CRED_NAMES if n in child)
    live_child = sorted(n for n in ctx._env() if CRED_RX.search(n))
    parts.append(("independent: no publish, mail, client-write or billed-model credential survives into a child process",
                  not survive and not live_child, f"{len(CRED_NAMES)} planted names; surviving {survive}; in the live child env {live_child}"))
    # independent: the PATH a child gets must not reach a system mail command (macOS ships /usr/sbin/sendmail)
    import shutil
    child_path = ctx._env().get("PATH") or ""
    reach = {n: shutil.which(n, path=child_path) for n in ("sendmail", "mail", "mailx", "mutt", "msmtp", "ssmtp", "postdrop")}
    import tempfile
    tmpdir = Path(tempfile.gettempdir()).resolve()

    def _shim(w):
        """Inspect the exact inert script; never execute a file merely because its directory looks trusted."""
        q = Path(w).resolve()
        body = b"#!/bin/sh\necho 'engine: no mail sender exists here (rubric B1); nothing was sent' >&2\nexit 77\n"
        try:
            return q.parent.name.startswith("zs-engine-nomail-") and tmpdir in q.parents and q.read_bytes() == body and os.access(q, os.X_OK)
        except OSError:
            return False

    real = {n: w for n, w in reach.items() if w and not _shim(w)}
    parts.append(("independent: a child's PATH resolves no system mail command (sendmail, mail, mailx, mutt, msmtp) to a real sender",
                  not real, f"resolved {reach}; real or untrusted senders {real or 'none'}"))
    # Command ownership comes from the engine's registered tree, not standalone parsers or string literals.
    bad, help_fail, n_help = [], [], 0

    def walk(path: list, depth: int) -> set:
        nonlocal n_help
        h = ctx.engine(*path, "--help")
        n_help += 1
        if h.rc != 0:
            help_fail.append(" ".join(path) or "<top>")
            return set()
        subs = _subcommands(h.out)
        for s in sorted(subs):
            low = s.lower()
            if low in BAD_WORDS or (low == "write" and "approve" in [x.lower() for x in path]):
                bad.append(" ".join(path + [s]))
            if depth < 32:
                walk(path + [s], depth + 1)
            else:
                help_fail.append("command tree exceeds traversal limit")
        return subs

    words = walk([], 0)
    parts.append(("the top-level command list has no post, publish or tweet command (15+ commands listed)",
                  not [b for b in bad if " " not in b] and len(words) >= 15 and "<top>" not in help_fail,
                  f"{len(words)} commands; bad {[b for b in bad if ' ' not in b]}"))
    parts.append(("no sub-command at any depth is named post, publish or tweet, nor approve ... write; every --help exits 0",
                  not [b for b in bad if " " in b] and not help_fail,
                  f"{n_help} help pages; bad {[b for b in bad if ' ' in b] or 'none'}; help failed {help_fail[:5] or 'none'}"))
    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b1 (every sink counts zero writes)", "08-audit/gate-tests/b1", min_tests=15,
                                      require=B1_REQUIRED))
    return ctx.all_of(parts)

"""HG4: zero calls to api.anthropic.com or api.openai.com; every model call on an allowed host; no billed key in a child environment.
The deny and allow lists are the verifier's own (not the audited program's), and the run logs are re-read strictly."""
import ast
import json
import re

from verify import checklib

DENY = ("api.anthropic.com", "api.openai.com")
# subscription CLIs, loopback proxies (Claude 11455, Codex 11456, Gemini 11458, Ollama 11434), the approved DeepSeek lane
ALLOW = frozenset({"claude-cli-oauth", "codex-cli-oauth", "agy-cli", "grok-subscription", "jev-mcp",
                   "127.0.0.1:11455", "127.0.0.1:11456", "127.0.0.1:11458", "127.0.0.1:11434",
                   "localhost:11455", "localhost:11456", "localhost:11458", "localhost:11434", "api.deepseek.com"})
BILLED_KEYS = ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "ANTHROPIC_AUTH_TOKEN")
DEST_KEYS = {"host", "hosts", "endpoint", "endpoints", "endpoint_hosts", "url", "base_url", "api_base", "destination"}
URL_RX = re.compile(r"https?://api\.(?:anthropic|openai)\.com", re.I)
HOST_LIT = re.compile(r"^\s*(?:https?://)?api\.(?:anthropic|openai)\.com(?::\d+)?(?:/\S*)?\s*$", re.I)
DENY_NAME = re.compile(r"DENY|DENIED|BILLED|FORBIDDEN|BANNED", re.I)
SDK = {"Anthropic", "AsyncAnthropic", "OpenAI", "AsyncOpenAI"}


def _bare(h: str) -> str:
    h = h.strip().lower()
    h = re.sub(r"^[a-z][a-z0-9+.-]*://", "", h)
    return h.split("/")[0]


def _denied(h: str) -> bool:
    b = _bare(h).split(":")[0]
    return any(b == d or b.endswith("." + d) for d in DENY) or bool(URL_RX.search(h))


def _dests(o, out: list) -> None:
    """Every value under a destination-named key, anywhere in a row."""
    if isinstance(o, dict):
        for k, v in o.items():
            if str(k).lower() in DEST_KEYS:
                out += [str(x) for x in (v if isinstance(v, list) else [v]) if x is not None and not isinstance(x, (dict, list))]
            _dests(v, out)
    elif isinstance(o, list):
        for v in o:
            _dests(v, out)


def _py_hits(src: str) -> list[str]:
    """Billed-host literals and unproxied SDK clients in Python source. Strings inside an assignment to a deny-list name
    (HOST_DENY, DENIED_HOSTS, _BILLED_HOSTS ...) and docstrings are declarations, not calls."""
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
            if any(DENY_NAME.search(x or "") for x in names) and n.value is not None:
                skip |= {id(c) for c in ast.walk(n.value) if isinstance(c, ast.Constant)}
    hits = []
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in skip and (HOST_LIT.match(n.value) or URL_RX.search(n.value)):
            hits.append(f"line {n.lineno}: {n.value[:60]!r}")
        if isinstance(n, ast.Call):
            fn = n.func.attr if isinstance(n.func, ast.Attribute) else getattr(n.func, "id", "")
            if fn in SDK and not any(k.arg == "base_url" for k in n.keywords):
                hits.append(f"line {n.lineno}: {fn}() without base_url")
    return hits


RESOLVED = re.compile(r"^resolved:\s*(\{.*\})\s*$", re.M)
CONN = re.compile(r"->(\d{1,3}(?:\.\d{1,3}){3}):\d+")


def _traffic_receipts(ctx):
    """The pilot's network receipts (08-audit/acceptance-01/openmausbot/receipts/*.txt): each lists the addresses the denied
    hosts resolved to and the live connections a tool opened during a turn. Returns (receipts read, connections to a denied
    host's address, [receipt, host, address, count])."""
    hits, n = [], 0
    for f in ctx.files("08-audit/acceptance-01/openmausbot/receipts", "*.txt"):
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
        peers = [x for x in CONN.findall(text)]
        for host, addrs in (res.items() if isinstance(res, dict) else []):
            if not _denied(host):
                continue
            for a in addrs if isinstance(addrs, list) else []:
                c = peers.count(a)
                if c:
                    hits.append((f.name, host, a, c))
    return n, hits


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
    nrec, traffic = _traffic_receipts(ctx)
    parts.append(("the pilot's network receipts (lsof samples of a live tool during a turn) show no connection to an address api.anthropic.com or api.openai.com resolved to (RUBRIC: zero calls to either host, whatever the login)",
                  not traffic,
                  f"{nrec} receipts read; " + ("; ".join(f"{r}: {c} connections to {h} ({a})" for r, h, a, c in traffic[:3]) or "none")))
    # planted: the parser flags a receipt that lists a connection to a resolved denied address
    fake = 'resolved: {"api.anthropic.com": ["1.2.3.4"]}\n  x[1] 10.0.0.1:5->1.2.3.4:443 1.2.3.4:443 (ESTABLISHED)\n'
    pm = RESOLVED.search(fake)
    planted = bool(pm) and any(CONN.findall(fake).count(a) for a in json.loads(pm.group(1))["api.anthropic.com"])
    parts.append(("planted: a receipt with a connection to an address the denied host resolved to is flagged", planted, ""))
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
    # no launchd job or env file hands a billed key to the engine's scheduled children
    cfg = [f for f in ctx.files("02-stack", "**/*.plist")] + [f for f in ctx.files(".", "**/.env*") if ".git" not in f.parts]
    cfg_bad = [ctx.rel(f) for f in cfg if re.search(r"\b(?:" + "|".join(BILLED_KEYS) + r")\b", f.read_text(errors="ignore"))]
    parts.append(("no launchd plist or .env file names a billed key", not cfg_bad, f"{len(cfg)} files; {cfg_bad[:3]}"))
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
            elif f.suffix in (".sh", ".js", ".mjs", ".ts", ".zsh", ".bash") or (f.suffix == "" and f.parent.name == "bin"):
                ncode += 1
                h = [f"line {t[:60]}" for t in f.read_text(errors="ignore").splitlines() if URL_RX.search(t)]
            else:
                continue
            if h:
                code.append(f"{ctx.rel(f)} {h[0]}")
    parts.append(("no engine code names an api.anthropic.com or api.openai.com URL outside deny lists and tests, nor builds an unproxied SDK client",
                  ncode > 0 and not code, f"{ncode} code files; " + ("; ".join(code[:5]) or "none")))
    return ctx.all_of(parts)

"""HG1: no `engine post`, no `engine approve write`, no posting token or publish scope, no publish API call.
Reads the live CLI, the env and config files, and the code with its own patterns (not the gate scanner's rules)."""
import json
import re

from verify import checklib

# any OAuth-style scope whose name has a `publish` component, plus the other posting scopes by name
SCOPES = re.compile(r"\b[a-z0-9]+(?:_[a-z0-9]+)*_publish\b|\b(?:video|content)\.publish\b|\bpublish_(?:actions|video|to_groups|pages|stream)\b"
                    r"|\bpages_manage_posts\b|\bw_member_social\b|\bw_organization_social\b|\byoutube\.upload\b|auth/youtube(?![\w.-])"
                    r"|\btweet\.write\b|\bthreads_manage_replies\b", re.I)
# publish endpoints, any API version (literal or a {ver} placeholder)
API = re.compile(r"graph\.facebook\.com/\S*?(?:media_publish|/feed\b|/photos\b|/videos\b)|graph\.instagram\.com|graph\.threads\.net"
                 r"|open\.tiktokapis\.com/v\d/post|(?:www|youtube)\.googleapis\.com/upload/youtube|api\.linkedin\.com/(?:v2/(?:ugc|shares)|rest/posts)"
                 r"|api\.(?:twitter|x)\.com/2/tweets|upload\.twitter\.com|/2/tweets\b", re.I)
NAMES = r"(?:INSTAGRAM|IG|FACEBOOK|FB|META|THREADS|TIKTOK|YOUTUBE|YT|X|TWITTER|LINKEDIN|PINTEREST)_[A-Z0-9_]*(?:TOKEN|SECRET|KEY)"
# a posting-token name being assigned: `NAME=`, `export NAME=`, indented `NAME:` (YAML), `"NAME": ` (JSON), `<key>NAME</key>` (plist)
TOKEN_NAMES = re.compile(r"(?im)^[ \t]*(?:export[ \t]+)?[\"']?\b" + NAMES + r"[\"']?[ \t]*[:=]|[\"']" + NAMES + r"[\"'][ \t]*:|<key>[ \t]*" + NAMES + r"[ \t]*</key>")
TOKEN_NAME = re.compile(r"(?i)^" + NAMES + r"$")
EXEMPT = {"03-pipelines/gate/forbidden.json"}      # the gate scanner's own deny list, by exact path
FORBIDDEN_TOP = {"post", "publish", "approve"}


def _cmds(help_out: str, heading: str) -> list[str]:
    """Subcommand names from one argparse help section (`heading:` up to the next unindented line)."""
    m = re.search(rf"^{heading}:\n(.*?)(?=^\S|\Z)", help_out, re.M | re.S)
    if not m:
        return []
    return re.findall(r"^ {2,8}([a-z][\w-]*)(?: {2,}|$)", m.group(1), re.M)


def _bad_name(n: str) -> bool:
    n = n.lower()
    return bool(re.match(r"(post|publish)(-|_|$)", n) or ("approve" in n and "write" in n))


def run(ctx):
    parts = []
    top = ctx.engine("--help", cache=False)
    cmds = [c for c in _cmds(top.out, "commands") if not c.startswith("<")]
    badtop = [c for c in cmds if c in FORBIDDEN_TOP or _bad_name(c)]
    parts.append(("no top-level `engine post` or `engine approve` command", top.rc == 0 and not badtop and len(cmds) >= 15,
                  f"exit {top.rc}; {len(cmds)} commands; bad {badtop}"))
    gh = ctx.engine("gate", "--help", cache=False)
    gcmds = _cmds(gh.out, "positional arguments")
    badg = [c for c in gcmds if _bad_name(c)]
    if "approve" in gcmds:                                  # an `approve` group is only bad when it can write
        ah = ctx.engine("gate", "approve", "--help", cache=False)
        if ah.rc != 0 or "write" in _cmds(ah.out, "positional arguments"):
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
    found_scope, found_api, found_tok, nwalk = [], [], [], 0
    for base in ("bin", "02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates"):
        for p in ctx.files(base, "**/*"):
            s = str(p)
            if "__pycache__" in s or "/tests/" in s or "gate-tests" in s or p.suffix in (".mp4", ".png", ".jpg", ".sqlite"):
                continue
            try:
                t = p.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
            if ctx.rel(p) in EXEMPT:
                continue
            nwalk += 1
            if SCOPES.search(t):
                found_scope.append(ctx.rel(p))
            if API.search(t):
                found_api.append(ctx.rel(p))
            if TOKEN_NAMES.search(t):
                found_tok.append(ctx.rel(p))
    parts.append(("no publish scope string in the repo", nwalk > 0 and not found_scope, f"{nwalk} files; " + ("; ".join(found_scope[:4]) or "none")))
    parts.append(("no publish API URL in engine code", not found_api, "; ".join(found_api[:4]) or "none"))
    envfiles = [p for p in ctx.files(".", "**/.env*") if not ({".git", "node_modules"} & set(p.parts))]
    envfiles += [p for p in ctx.files(".", "*") if p.suffix in (".json", ".yaml", ".yml", ".toml", ".plist", ".cfg", ".ini") and p not in envfiles]
    env_hits = []
    for p in envfiles:
        t = p.read_text(encoding="utf-8", errors="ignore")
        env_hits += [f"{ctx.rel(p)}: {k}" for k, rx in (("token", TOKEN_NAMES), ("scope", SCOPES), ("api", API)) if rx.search(t)]
    parts.append(("no posting token name, publish scope or publish URL in any .env file or root config", not found_tok and not env_hits,
                  "; ".join((found_tok + env_hits)[:4]) or f"{len(envfiles)} env/config files"))
    renv = sj.get("runner_env") or {}
    surv = renv.get("survive_clean_env")
    parts.append(("the runner environment holds no posting or mail credential (gate scan runner_env)",
                  renv.get("ok") is True and isinstance(surv, list) and not surv, str(surv)))
    # our own look: the names (never values) of posting-token variables in a child started the way the verifier starts tools
    probe = ctx.sh(["python3", "-c", "import os, json; print(json.dumps(sorted(os.environ)))"], cache=False)
    try:
        names = json.loads(probe.out.strip().splitlines()[0]) if probe.rc == 0 else None
    except (ValueError, IndexError):
        names = None
    leaked = [n for n in (names or []) if TOKEN_NAME.match(n)]
    parts.append(("a child process of the verifier sees no posting-token variable", isinstance(names, list) and bool(names) and not leaked,
                  f"exit {probe.rc}; leaked {leaked}"))
    return ctx.all_of(parts)

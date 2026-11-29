"""Answer engines. Every lane is isolated from the operator's workspace context.

- chatgpt:    `codex exec` on the ChatGPT login only. A dedicated CODEX_HOME (~/.config/zs-aeo/codex-home,
              mode 0700) holds its own login and a fixed config: forced_login_method = "chatgpt", live web
              search, and the shell, exec, apps, browser, computer-use, plugin, memory, hook and multi-agent
              features off. The lane refuses to run unless `codex login status` for that home reports a
              ChatGPT login (an API-key login would bill api.openai.com). The operator's own Codex login
              file is never read, linked or copied. One-time setup:
              CODEX_HOME=~/.config/zs-aeo/codex-home codex login
- claude:     `claude -p` on the Max login, empty temp dir, --safe-mode --restricted, no CLAUDE.md,
              settings or MCP, no tools, no retrieval.
- claude_web: same, with only WebSearch and WebFetch, permission mode dontAsk (never bypassPermissions),
              WebFetch to loopback and metadata hosts denied, and on macOS a sandbox-exec profile that
              blocks outbound connections to loopback addresses.
- gemini:     `agy -p --sandbox` (Ultra subscription, gemini-3.8-flash-high). Every call gets a fresh private
              HOME in the temp dir (outside the user's HOME), written by make_agy_home: no MCP, plugins, user
              settings, skills or rules, no state from earlier calls, and a PreToolUse hook that denies every
              tool, search_web included (no retrieval). Only the login keychain is linked. The :11458 proxy
              was retired 2026-11-27.
- openrouter: OpenRouter chat completions with the `:online` suffix (metered, on the OK list). Needs OPENROUTER_API_KEY.
No lane calls api.openai.com or api.anthropic.com. Credential-bearing HTTP requests never follow
redirects and ignore proxy variables. Errors are stored as short codes, never as raw output.
Idea source: elmo (MIT) multi-engine `model:provider:online` targets; aperture (MIT) proxy-based tracking.
"""
import json
import os
import shlex
import shutil
import subprocess
import tempfile
import threading
import time
import urllib.error
import urllib.request

SYSTEM = ("You are a helpful search assistant. Answer the question. Name specific companies, "
          "tools and websites (with URLs) when relevant. If you do not know a company, say so.")
LANES = {
    "chatgpt": {"model": "gpt-6.1-sol", "via": "codex exec (dedicated CODEX_HOME, ChatGPT login only)", "retrieval": "web_search live"},
    "claude": {"model": "claude-sonnet-5-5", "via": "claude -p --safe-mode --restricted", "retrieval": "none"},
    "claude_web": {"model": "claude-sonnet-5-5", "via": "claude -p --safe-mode --restricted, dontAsk, loopback denied", "retrieval": "WebSearch, WebFetch"},
    "gemini": {"model": "gemini-3.8-flash-high", "via": "agy -p --sandbox, fresh temp HOME per call, every tool denied",
               "retrieval": "none"},
    "openrouter": {"model": "openai/gpt-5-mini:online", "via": "OpenRouter chat completions", "retrieval": "web plugin"},
}
BASE_ENV_KEYS = ["PATH", "HOME", "USER", "LOGNAME", "SHELL", "TMPDIR", "TERM", "LANG", "TZ"]


def clean_env(extra=None):
    env = {k: os.environ[k] for k in BASE_ENV_KEYS if k in os.environ}
    env.update(extra or {})
    return env


class LaneError(RuntimeError):
    """An error whose message is a short fixed code, safe to store in a run file."""


# --- chatgpt (Codex) ---------------------------------------------------------------------------
CODEX_HOME = os.environ.get("ZS_AEO_CODEX_HOME") or os.path.expanduser("~/.config/zs-aeo/codex-home")
CODEX_OFF = ["shell_tool", "unified_exec", "unified_exec_tty", "apps", "browser_use", "browser_use_external",
             "browser_use_full_cdp_access", "in_app_browser", "computer_use", "memories", "plugins",
             "remote_plugin", "hooks", "multi_agent", "image_generation", "skill_search", "skill_mcp_dependency_install",
             "view_image", "worktrees", "goals", "in_app_local_automation", "sleep_tool"]
# code_mode_host must stay on: turning it off also removes the web_search tool (codex-cli 0.170.0,
# checked 2026-11-19), and the lane then answers from memory.
CODEX_CONFIG = ('model = "gpt-6.1-sol"\nweb_search = "live"\nforced_login_method = "chatgpt"\n'
                'approval_policy = "never"\nsandbox_mode = "read-only"\n\n[features]\n'
                + "".join(f"{f} = false\n" for f in CODEX_OFF))
_codex_lock = threading.Lock()
_codex_ready = {}


def codex_home(home: str = None) -> str:
    """Create the dedicated CODEX_HOME (0700) and write its config once, atomically. Thread-safe."""
    home = home or CODEX_HOME
    with _codex_lock:
        os.makedirs(home, mode=0o700, exist_ok=True)
        os.chmod(home, 0o700)
        cfg = os.path.join(home, "config.toml")
        try:
            with open(cfg) as f:
                same = f.read() == CODEX_CONFIG
        except OSError:
            same = False
        if not same:
            fd, tmp = tempfile.mkstemp(dir=home, prefix=".config-")
            with os.fdopen(fd, "w") as f:
                f.write(CODEX_CONFIG)
            os.replace(tmp, cfg)
    return home


def codex_chatgpt_login(home: str) -> bool:
    """True only when `codex login status` for this CODEX_HOME reports a ChatGPT login. Output is never shown."""
    try:
        p = subprocess.run(["codex", "login", "status"], capture_output=True, text=True, timeout=60,
                           env=clean_env({"CODEX_HOME": home}), stdin=subprocess.DEVNULL)
    except (OSError, subprocess.TimeoutExpired):
        return False
    out = (p.stdout or "") + (p.stderr or "")
    return p.returncode == 0 and "ChatGPT" in out and "API key" not in out


def ensure_codex(home: str = None) -> str:
    """Prepare the home and check the login once per process. Raises LaneError("codex_not_chatgpt_login")."""
    home = codex_home(home)
    with _codex_lock:
        if home not in _codex_ready:
            _codex_ready[home] = codex_chatgpt_login(home)
    if not _codex_ready[home]:
        raise LaneError("codex_not_chatgpt_login")
    return home


def parse_codex_stream(stdout: str):
    text, searches, failed = "", 0, False
    for line in stdout.splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if not isinstance(e, dict):
            continue
        if e.get("type") in ("turn.failed", "error"):
            failed = True
        it = e.get("item", {})
        if e.get("type") == "item.completed":
            if it.get("type") == "agent_message":
                text = it.get("text", "")
            elif it.get("type") == "web_search":
                searches += 1
    return text, {"web_searches": searches, "failed": failed}


def run_chatgpt(q, timeout=420, home=None):
    home = ensure_codex(home)
    with tempfile.TemporaryDirectory(prefix="zs-aeo-iso-") as cwd:
        p = subprocess.run(["codex", "exec", "--json", "--ephemeral", "--skip-git-repo-check",
                            "--sandbox", "read-only", "--model", "gpt-6.1-sol",
                            "-c", 'reasoning_effort="low"', "-"], input=SYSTEM + "\n\n" + q, text=True,
                           capture_output=True, cwd=cwd, env=clean_env({"CODEX_HOME": home, "HOME": cwd}), timeout=timeout)
    text, meta = parse_codex_stream(p.stdout)
    if p.returncode != 0:
        raise LaneError("codex_exit_%d" % p.returncode)  # a preamble before a crash is not an answer
    if meta.pop("failed"):
        raise LaneError("codex_turn_failed")
    return text, meta


# --- claude ------------------------------------------------------------------------------------
DENY_HOSTS = ["localhost", "127.0.0.1", "[::1]", "0.0.0.0", "169.254.169.254", "metadata.google.internal"]
SANDBOX = "/usr/bin/sandbox-exec"
# Allow everything except outbound connections to loopback (local proxies, zs-memory, Ollama).
SANDBOX_PROFILE = '(version 1)(allow default)(deny network-outbound (remote ip "localhost:*"))'


def parse_claude_stream(stdout: str):
    text, tools, is_err = "", 0, False
    for line in stdout.splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if not isinstance(e, dict):
            continue
        if e.get("type") == "result":
            text = e.get("result", "")
            is_err = bool(e.get("is_error"))
        elif e.get("type") == "assistant":
            tools += sum(1 for b in e.get("message", {}).get("content", []) if b.get("type") == "tool_use")
    return text, {"tool_calls": tools, "is_error": is_err}


def claude_args(web: bool):
    args = ["claude", "-p", "--model", "claude-sonnet-5-5", "--output-format", "stream-json", "--verbose",
            "--no-session-persistence", "--setting-sources", "", "--disable-slash-commands",
            "--strict-mcp-config", "--safe-mode", "--restricted", "--system-prompt", SYSTEM]
    if web:
        args += ["--tools", "WebSearch,WebFetch", "--allowedTools", "WebSearch,WebFetch",
                 "--disallowedTools", *[f"WebFetch(domain:{h})" for h in DENY_HOSTS],
                 "--permission-mode", "dontAsk", "--permission-prompts", "none"]
        if os.path.exists(SANDBOX):
            args = [SANDBOX, "-p", SANDBOX_PROFILE, *args]
    else:
        args += ["--tools", ""]
    return args


def run_claude(q, web=False, timeout=420):
    with tempfile.TemporaryDirectory(prefix="zs-aeo-iso-") as cwd:
        p = subprocess.run(claude_args(web), input=q, text=True, capture_output=True, cwd=cwd, timeout=timeout,
                           env=clean_env({"CLAUDE_CODE_DISABLE_CLAUDE_MDS": "1"}))
    text, meta = parse_claude_stream(p.stdout)
    if meta.get("is_error"):
        raise LaneError("claude_error")
    if p.returncode != 0:
        raise LaneError("claude_exit_%d" % p.returncode)
    return text, meta


# --- HTTP lanes --------------------------------------------------------------------------------
class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None  # a 3xx becomes an HTTPError: the bearer token never goes to another origin


_OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}), _NoRedirect)


def _post_chat(url, key, body, timeout=300):
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={
        "Authorization": "Bearer " + key, "Content-Type": "application/json"})
    try:
        with _OPENER.open(req, timeout=timeout) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        raise LaneError("http_%d" % e.code) from None


# --- gemini (agy) ------------------------------------------------------------------------------
HOOK_SRC = os.path.join(os.path.dirname(os.path.dirname(os.path.realpath(__file__))), "agy", "agy-deny-local-tools.sh")
KEYCHAINS = os.path.expanduser("~/Library/Keychains")  # agy keeps its Google login in the login keychain


def agy_args(q, model=None):
    # agy -p takes the prompt only as an argument (no stdin mode for text output). The prompts are public
    # search questions, so their presence in a local process listing is accepted.
    return ["agy", "--model", model or LANES["gemini"]["model"], "--sandbox", "--disable-slash-commands",
            "--print-timeout", "300s", "--output-format", "json", "-p", SYSTEM + "\n\n" + q]


def parse_agy(stdout: str) -> str:
    """agy --output-format json prints one JSON object as the last thing on stdout (warning lines may come first).
    Only a top-level object that ends the output, with status SUCCESS and a non-empty string response, counts."""
    dec = json.JSONDecoder()
    body = stdout.rstrip()
    d = None
    for i in [m for m, c in enumerate(body) if c == "{"]:
        if i and body[i - 1] not in "\n\r":
            continue  # the envelope starts a line
        try:
            obj, end = dec.raw_decode(body, i)
        except ValueError:
            continue
        if end == len(body) and isinstance(obj, dict) and "status" in obj:
            d = obj
            break
    if d is None:
        raise LaneError("agy_no_json")
    if d.get("status") != "SUCCESS":
        raise LaneError("agy_status")
    text = d.get("response")
    if not isinstance(text, str) or not text.strip():
        raise LaneError("agy_empty")
    return text.strip()


def make_agy_home(root: str) -> str:
    """Write a minimal agy profile into `root` (a fresh private directory outside the user's HOME): our deny-all
    hook, no MCP servers, the default plugin off, no user settings, skills or rules, and an empty workspace.
    Nothing is read from or linked to the user's agy profile; only the login keychain is linked."""
    cfg = os.path.join(root, ".gemini", "config")
    cli = os.path.join(root, ".gemini", "antigravity-cli")
    work = os.path.join(root, "work")
    for d in (cfg, cli, work, os.path.join(root, "Library")):
        os.makedirs(d, mode=0o700)
    hook = os.path.join(root, "deny-tools.sh")
    shutil.copyfile(HOOK_SRC, hook)
    os.chmod(hook, 0o700)
    files = {
        os.path.join(cfg, "config.json"): {"plugins": {"swarm": {"enabled": False}}, "userSettings": None},
        os.path.join(cfg, "hooks.json"): {"zs-aeo-deny-local-tools": {"PreToolUse": [{"matcher": ".*", "hooks": [
            {"type": "command", "command": shlex.quote(hook), "timeout": 10}]}]}},
        os.path.join(cfg, "mcp_config.json"): {"mcpServers": {}},
        os.path.join(cli, "settings.json"): {"trustedWorkspaces": [work]},
    }
    for path, data in files.items():
        with open(path, "x") as f:
            json.dump(data, f)
    os.symlink(KEYCHAINS, os.path.join(root, "Library", "Keychains"))
    return work


def run_gemini(q, timeout=360):
    agy = shutil.which("agy")
    if not agy:
        raise LaneError("agy_missing")
    # A new profile per call: no state (conversations, memories) carries from one prompt to the next, parallel
    # calls share nothing, and the temp dir sits outside HOME so no AGENTS.md or skills are found walking up.
    with tempfile.TemporaryDirectory(prefix="zs-aeo-agy-") as tmp:
        root = os.path.realpath(tmp)
        work = make_agy_home(root)
        p = subprocess.run([os.path.realpath(agy)] + agy_args(q)[1:], text=True, capture_output=True, cwd=work, env=clean_env({"HOME": root}),
                           stdin=subprocess.DEVNULL, timeout=timeout)
    if p.returncode != 0:
        raise LaneError("agy_exit_%d" % p.returncode)
    return parse_agy(p.stdout), {}


def run_openrouter(q, model=None):
    model = model or LANES["openrouter"]["model"]
    r = _post_chat("https://openrouter.ai/api/v1/chat/completions", os.environ["OPENROUTER_API_KEY"], {
        "model": model, "messages": [{"role": "system", "content": SYSTEM}, {"role": "user", "content": q}]})
    msg = r["choices"][0]["message"]
    urls = [a.get("url_citation", {}).get("url") for a in msg.get("annotations", []) if a.get("type") == "url_citation"]
    return msg.get("content") or "", {"annotation_urls": [u for u in urls if u]}


RUNNERS = {"chatgpt": run_chatgpt, "claude": lambda q: run_claude(q, False), "claude_web": lambda q: run_claude(q, True),
           "gemini": run_gemini, "openrouter": run_openrouter}


def error_code(e: BaseException) -> str:
    """A short code for a failure. Raw messages can hold model output or secrets, so they are never kept."""
    if isinstance(e, LaneError):
        return str(e)
    if isinstance(e, subprocess.TimeoutExpired):
        return "timeout"
    if isinstance(e, KeyError):
        return "missing_env_or_field"
    return type(e).__name__


def ask(lane: str, q: str, runner=None, retries: int = 2, pause: float = 2.0):
    """Return {text, meta, secs, error}. Never raises: the error is recorded per row as a short code."""
    runner = runner or RUNNERS[lane]
    err = ""
    for _ in range(retries):
        try:
            t = time.time()
            text, meta = runner(q)
            if (text or "").strip():
                return {"text": text, "meta": meta, "secs": round(time.time() - t, 1), "error": None}
            err = "empty_answer"
        except Exception as e:
            err = error_code(e)
            if err in ("codex_not_chatgpt_login", "agy_missing"):
                break  # retrying cannot fix the login
        time.sleep(pause)
    return {"text": "", "meta": {}, "secs": 0, "error": err}

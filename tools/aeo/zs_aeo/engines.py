"""Answer engines. Every lane is isolated from the operator's workspace context.

- chatgpt:    `codex exec` on the Codex login, empty temp dir, minimal CODEX_HOME (no AGENTS.md, skills, MCP), live web search.
- claude:     `claude -p` on the Max login, empty temp dir, no CLAUDE.md/settings/MCP/tools, no retrieval.
- claude_web: same with WebSearch and WebFetch.
- gemini:     Gemini proxy :11458 (agy from a stripped HOME), no retrieval. Needs ZS_GEMINI_PROXY_KEY.
- openrouter: OpenRouter chat completions with the `:online` suffix (metered, on the OK list). Needs OPENROUTER_API_KEY.
No lane calls api.openai.com or api.anthropic.com. Lanes return (text, meta); run() adds retries and timing.
Idea source: elmo (MIT) multi-engine `model:provider:online` targets; aperture (MIT) proxy-based tracking.
"""
import json
import os
import subprocess
import tempfile
import time
import urllib.request

SYSTEM = ("You are a helpful search assistant. Answer the question. Name specific companies, "
          "tools and websites (with URLs) when relevant. If you do not know a company, say so.")
LANES = {
    "chatgpt": {"model": "gpt-6.1-sol", "via": "codex exec", "retrieval": "web_search live"},
    "claude": {"model": "claude-sonnet-5-5", "via": "claude -p", "retrieval": "none"},
    "claude_web": {"model": "claude-sonnet-5-5", "via": "claude -p", "retrieval": "WebSearch, WebFetch"},
    "gemini": {"model": "gemini-3.8-flash", "via": "proxy :11458 (agy, stripped HOME)", "retrieval": "none"},
    "openrouter": {"model": "openai/gpt-5-mini:online", "via": "OpenRouter chat completions", "retrieval": "web plugin"},
}
BASE_ENV_KEYS = ["PATH", "HOME", "USER", "LOGNAME", "SHELL", "TMPDIR", "TERM", "LANG", "TZ"]


def clean_env(extra=None):
    env = {k: os.environ[k] for k in BASE_ENV_KEYS if k in os.environ}
    env.update(extra or {})
    return env


def codex_home():
    h = os.path.join(tempfile.gettempdir(), "zs-aeo-codex-home")
    os.makedirs(h, exist_ok=True)
    src, dst = os.path.expanduser("~/.codex/" + "auth" + ".json"), os.path.join(h, "auth.json")
    if not os.path.lexists(dst):
        os.symlink(src, dst)
    with open(os.path.join(h, "config.toml"), "w") as f:
        f.write('model = "gpt-6.1-sol"\nweb_search = "live"\n')
    return h


def parse_codex_stream(stdout: str):
    text, searches = "", 0
    for line in stdout.splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        it = e.get("item", {})
        if e.get("type") == "item.completed":
            if it.get("type") == "agent_message":
                text = it.get("text", "")
            elif it.get("type") == "web_search":
                searches += 1
    return text, {"web_searches": searches}


def parse_claude_stream(stdout: str):
    text, tools, is_err = "", 0, False
    for line in stdout.splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if e.get("type") == "result":
            text = e.get("result", "")
            is_err = bool(e.get("is_error"))
        elif e.get("type") == "assistant":
            tools += sum(1 for b in e.get("message", {}).get("content", []) if b.get("type") == "tool_use")
    return text, {"tool_calls": tools, "is_error": is_err}


def run_chatgpt(q, timeout=420):
    cwd = tempfile.mkdtemp(prefix="zs-aeo-iso-")
    p = subprocess.run(["codex", "exec", "--json", "--ephemeral", "--skip-git-repo-check",
                        "--sandbox", "read-only", "--model", "gpt-6.1-sol",
                        "-c", 'reasoning_effort="low"', "-"], input=SYSTEM + "\n\n" + q, text=True,
                       capture_output=True, cwd=cwd, env=clean_env({"CODEX_HOME": codex_home(), "HOME": cwd}), timeout=timeout)
    text, meta = parse_codex_stream(p.stdout)
    if p.returncode != 0 and not text.strip():
        raise RuntimeError("codex exit %d: %s" % (p.returncode, (p.stderr or "")[-200:]))
    return text, meta


def run_claude(q, web=False, timeout=420):
    cwd = tempfile.mkdtemp(prefix="zs-aeo-iso-")
    args = ["claude", "-p", "--model", "claude-sonnet-5-5", "--output-format", "stream-json", "--verbose",
            "--no-session-persistence", "--setting-sources", "", "--disable-slash-commands",
            "--strict-mcp-config", "--system-prompt", SYSTEM]
    args += ["--tools", "WebSearch,WebFetch", "--permission-mode", "bypassPermissions"] if web else ["--tools", ""]
    p = subprocess.run(args, input=q, text=True, capture_output=True, cwd=cwd, timeout=timeout,
                       env=clean_env({"CLAUDE_CODE_DISABLE_CLAUDE_MDS": "1"}))
    text, meta = parse_claude_stream(p.stdout)
    if meta.get("is_error") or (p.returncode != 0 and not text.strip()):
        raise RuntimeError("claude failed (exit %d): %s" % (p.returncode, text[:200]))
    return text, meta


def _post_chat(url, key, body, timeout=300):
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={
        "Authorization": "Bearer " + key, "Content-Type": "application/json"})
    return json.loads(urllib.request.urlopen(req, timeout=timeout).read())


def run_gemini(q):
    r = _post_chat("http://127.0.0.1:11458/v1/chat/completions", os.environ["ZS_GEMINI_PROXY_KEY"], {
        "model": "gemini-3.8-flash", "messages": [{"role": "system", "content": SYSTEM}, {"role": "user", "content": q}]})
    return r["choices"][0]["message"]["content"], {}


def run_openrouter(q, model=None):
    model = model or LANES["openrouter"]["model"]
    r = _post_chat("https://openrouter.ai/api/v1/chat/completions", os.environ["OPENROUTER_API_KEY"], {
        "model": model, "messages": [{"role": "system", "content": SYSTEM}, {"role": "user", "content": q}]})
    msg = r["choices"][0]["message"]
    urls = [a.get("url_citation", {}).get("url") for a in msg.get("annotations", []) if a.get("type") == "url_citation"]
    return msg.get("content") or "", {"annotation_urls": [u for u in urls if u]}


RUNNERS = {"chatgpt": run_chatgpt, "claude": lambda q: run_claude(q, False), "claude_web": lambda q: run_claude(q, True),
           "gemini": run_gemini, "openrouter": run_openrouter}


def ask(lane: str, q: str, runner=None, retries: int = 2, pause: float = 2.0):
    """Return {text, meta, secs, error}. Never raises: the error is recorded per row."""
    runner = runner or RUNNERS[lane]
    err = ""
    for _ in range(retries):
        try:
            t = time.time()
            text, meta = runner(q)
            if (text or "").strip():
                return {"text": text, "meta": meta, "secs": round(time.time() - t, 1), "error": None}
            err = "empty answer"
        except Exception as e:
            err = str(e)[:300]
        time.sleep(pause)
    return {"text": "", "meta": {}, "secs": 0, "error": err}

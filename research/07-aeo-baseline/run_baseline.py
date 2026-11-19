#!/usr/bin/env python3
"""Run the ZAB-6 prompt set on ChatGPT, Claude and Gemini lanes (v2, isolated, 2026-11-19).

v1 called the local proxies. The Claude proxy ran from a directory with a CLAUDE.md and loaded the
user's global memory, which leaked the owner's name into one answer. v2 isolates each lane:

- chatgpt:    `codex exec` (Codex OAuth, no API key) from an empty temp dir, CODEX_HOME holds only
              the login and a 2-line config (no AGENTS.md, no skills, no MCP). Web search: live.
- claude:     `claude -p` (Max OAuth) from an empty temp dir, CLAUDE_CODE_DISABLE_CLAUDE_MDS=1,
              --setting-sources "", --strict-mcp-config, --tools "", no session persistence. No retrieval.
- claude_web: same, but --tools WebSearch,WebFetch. Retrieval: live.
- gemini:     Gemini proxy :11458. The proxy already runs agy from a stripped HOME and a work dir
              with no repo rules. No retrieval. Needs ZS_GEMINI_PROXY_KEY.
- perplexity: not run here. Free web UI in EGO Lite; see perplexity-free-ui-*.json.

Never calls api.openai.com or api.anthropic.com. Scoring: citation.py (strict).
Run: zsvault run --env ZS_GEMINI_PROXY_KEY=zs_gemini_proxy_key -- python3 run_baseline.py out.json [lane ...]
"""
import json, os, subprocess, sys, tempfile, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from citation import score_answer

HERE = os.path.dirname(os.path.abspath(__file__))
SYSTEM = ("You are a helpful search assistant. Answer the question. Name specific companies, "
          "tools and websites (with URLs) when relevant. If you do not know a company, say so.")
LANES = {
    "chatgpt": {"model": "gpt-6.1-sol", "via": "codex exec", "retrieval": "web_search live"},
    "claude": {"model": "claude-sonnet-5-5", "via": "claude -p", "retrieval": "none (--tools \"\")"},
    "claude_web": {"model": "claude-sonnet-5-5", "via": "claude -p", "retrieval": "WebSearch, WebFetch"},
    "gemini": {"model": "gemini-3.8-flash", "via": "proxy :11458 (agy, stripped HOME)", "retrieval": "none"},
}
BASE_ENV_KEYS = ["PATH", "HOME", "USER", "LOGNAME", "SHELL", "TMPDIR", "TERM", "LANG", "TZ"]


def clean_env(extra=None):
    env = {k: os.environ[k] for k in BASE_ENV_KEYS if k in os.environ}
    env.update(extra or {})
    return env


def codex_home():
    """A CODEX_HOME with the login and a minimal config only: no AGENTS.md, skills or MCP."""
    h = os.path.join(tempfile.gettempdir(), "zs-aeo-codex-home")
    os.makedirs(h, exist_ok=True)
    src, dst = os.path.expanduser("~/.codex/" + "auth" + ".json"), os.path.join(h, "auth.json")
    if not os.path.lexists(dst):
        os.symlink(src, dst)
    open(os.path.join(h, "config.toml"), "w").write('model = "gpt-6.1-sol"\nweb_search = "live"\n')
    return h


def run_chatgpt(q):
    cwd = tempfile.mkdtemp(prefix="zs-aeo-iso-")
    p = subprocess.run(["codex", "exec", "--json", "--ephemeral", "--skip-git-repo-check",
                        "--sandbox", "read-only", "--model", "gpt-6.1-sol",
                        "-c", 'reasoning_effort="low"', "-"], input=SYSTEM + "\n\n" + q, text=True,
                       capture_output=True, cwd=cwd, env=clean_env({"CODEX_HOME": codex_home(), "HOME": cwd}), timeout=420)
    text, searches = "", 0
    if p.returncode != 0 and not p.stdout.strip():
        raise RuntimeError("codex exit %d: %s" % (p.returncode, (p.stderr or "")[-200:]))
    for line in p.stdout.splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        it = e.get("item", {})
        if e.get("type") == "item.completed" and it.get("type") == "agent_message":
            text = it.get("text", "")
        if e.get("type") == "item.completed" and it.get("type") == "web_search":
            searches += 1
    return text, {"web_searches": searches}


def run_claude(q, web):
    cwd = tempfile.mkdtemp(prefix="zs-aeo-iso-")
    args = ["claude", "-p", "--model", "claude-sonnet-5-5", "--output-format", "stream-json", "--verbose",
            "--no-session-persistence", "--setting-sources", "", "--disable-slash-commands",
            "--strict-mcp-config", "--system-prompt", SYSTEM]
    args += ["--tools", "WebSearch,WebFetch", "--permission-mode", "bypassPermissions"] if web else ["--tools", ""]
    p = subprocess.run(args, input=q, text=True, capture_output=True, cwd=cwd, timeout=420,
                       env=clean_env({"CLAUDE_CODE_DISABLE_CLAUDE_MDS": "1"}))
    text, tools, is_err = "", 0, False
    for line in p.stdout.splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if e.get("type") == "result":
            text = e.get("result", "")
            is_err = bool(e.get("is_error"))
        if e.get("type") == "assistant":
            tools += sum(1 for b in e.get("message", {}).get("content", []) if b.get("type") == "tool_use")
    if is_err or (p.returncode != 0 and not text.strip()):
        raise RuntimeError("claude failed (exit %d): %s" % (p.returncode, text[:200]))
    return text, {"tool_calls": tools}


def run_gemini(q):
    body = json.dumps({"model": "gemini-3.8-flash", "messages": [
        {"role": "system", "content": SYSTEM}, {"role": "user", "content": q}]}).encode()
    req = urllib.request.Request("http://127.0.0.1:11458/v1/chat/completions", data=body, headers={
        "Authorization": "Bearer " + os.environ["ZS_GEMINI_PROXY_KEY"], "Content-Type": "application/json"})
    r = json.loads(urllib.request.urlopen(req, timeout=300).read())
    return r["choices"][0]["message"]["content"], {}


def ask(lane, p):
    err = ""
    for _ in range(2):
        try:
            t = time.time()
            text, meta = {"chatgpt": run_chatgpt, "claude": lambda q: run_claude(q, False),
                          "claude_web": lambda q: run_claude(q, True), "gemini": run_gemini}[lane](p["q"])
            if text.strip():
                return {"engine": lane, "model": LANES[lane]["model"], "id": p["id"], "type": p["type"], "q": p["q"],
                        "text": text, **meta, **score_answer(text), "secs": round(time.time() - t, 1)}
            err = "empty answer"
        except Exception as e:  # keep the run going; the error is recorded per row
            err = str(e)[:300]
        time.sleep(3)
    return {"engine": lane, "model": LANES[lane]["model"], "id": p["id"], "type": p["type"], "q": p["q"],
            "text": "", "error": err, **score_answer("")}


if __name__ == "__main__":
    out_path = sys.argv[1]
    lanes = sys.argv[2:] or list(LANES)
    prompts = json.load(open(os.path.join(HERE, "prompts.json")))
    jobs = [(l, p) for l in lanes for p in prompts]
    with ThreadPoolExecutor(max_workers=4) as ex:
        out = list(ex.map(lambda j: ask(*j), jobs))
    json.dump({"date": time.strftime("%Y-%m-%d"), "isolation": "empty cwd, no CLAUDE.md/AGENTS.md/memory/MCP",
               "lanes": {l: LANES[l] for l in lanes}, "results": out}, open(out_path, "w"), indent=1)
    for l in lanes:
        rs = [r for r in out if r["engine"] == l]
        cat = [r for r in rs if r["type"] == "category"]
        print(l, "brand", sum(r["brand_mention"] for r in rs), "citation", sum(r["citation"] for r in rs),
              "visible(cat)", sum(r["visible"] for r in cat), "/", len(cat),
              "denial", sum(r["denial"] for r in rs), "errors", sum(1 for r in rs if r.get("error")), "of", len(rs))

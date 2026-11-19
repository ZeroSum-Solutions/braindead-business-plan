#!/usr/bin/env python3
"""Run buyer prompts against Claude, ChatGPT-family (Codex) and Gemini, subscription lanes only.

Replaces elmohq/elmo for ZAB-50 (elmo needs Postgres, a worker and paid scraper vendors such as
Cloro; see README). Each engine answers with live web search on, as a buyer would see it.
No api.anthropic.com / api.openai.com calls: the three CLIs use Max OAuth, Codex OAuth and agy.

Usage: run_prompts.py [--engines claude,codex,gemini] [--only int-01,cer-02] [--workers 6]
Output: data/raw/<engine>/<prompt-id>.json  (+ .events.jsonl.gz for the full tool trace)
"""
import argparse, concurrent.futures as cf, datetime as dt, gzip, json, os, re, subprocess, sys, tempfile, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
MODELS = {"claude": "claude-sonnet-5-5", "codex": "gpt-6.1-sol", "gemini": "gemini-4-carbon-high"}
URL_RE = re.compile(r"https?://[^\s)\]>\"'`,;]+")
WORKDIR = Path(tempfile.mkdtemp(prefix="zab50-neutral-"))  # empty cwd: no repo context leaks into answers


def clean_urls(text):
    seen, out = set(), []
    for u in URL_RE.findall(text or ""):
        u = u.rstrip(".")
        if u not in seen:
            seen.add(u); out.append(u)
    return out


def run_claude(prompt):
    cmd = ["claude", "-p", "--model", MODELS["claude"], "--allowedTools", "WebSearch", "WebFetch",
           "--output-format", "stream-json", "--verbose", prompt]
    p = subprocess.run(cmd, cwd=WORKDIR, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=900)
    answer, queries, found, events = "", [], [], []
    for line in p.stdout.splitlines():
        try: ev = json.loads(line)
        except Exception: continue
        events.append(ev)
        if ev.get("type") == "result": answer = ev.get("result", "")
        msg = ev.get("message") or {}
        content = msg.get("content")
        if isinstance(content, list):
            for c in content:
                if c.get("type") == "tool_use":
                    i = c.get("input", {})
                    if "query" in i: queries.append(i["query"])
                    if "url" in i: found.append(i["url"])
                if c.get("type") == "tool_result":
                    t = c.get("content")
                    t = t if isinstance(t, str) else json.dumps(t)
                    found += clean_urls(t)
    return answer, queries, found, events, p.returncode, p.stderr[-500:]


def run_codex(prompt):
    cmd = ["codex", "exec", "--skip-git-repo-check", "--json", "-c", 'web_search="live"', "-m", MODELS["codex"], prompt]
    p = subprocess.run(cmd, cwd=WORKDIR, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=1200)
    answer, queries, found, events = "", [], [], []
    for line in p.stdout.splitlines():
        try: ev = json.loads(line)
        except Exception: continue
        events.append(ev)
        it = ev.get("item") or {}
        if ev.get("type") == "item.completed":
            if it.get("type") == "agent_message": answer = it.get("text", "")  # last message is the final answer
            if it.get("type") == "web_search":
                a = it.get("action") or {}
                queries += a.get("queries") or ([a["query"]] if a.get("query") else [])
                found += clean_urls(json.dumps(it.get("results", "")))
    return answer, queries, found, events, p.returncode, p.stderr[-500:]


def run_gemini(prompt):
    cmd = ["agy", "--model", MODELS["gemini"], "--dangerously-skip-permissions", f"-p={prompt}"]
    p = subprocess.run(cmd, cwd=WORKDIR, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=900)
    return p.stdout.strip(), [], [], [], p.returncode, p.stderr[-500:]


RUNNERS = {"claude": run_claude, "codex": run_codex, "gemini": run_gemini}


def job(engine, pr, suffix):
    out = DATA / "raw" / engine / f"{pr['id']}.json"
    if out.exists():
        return engine, pr["id"], "skip"
    full = pr["text"] + suffix
    for attempt in (1, 2):
        t0 = time.time()
        try:
            answer, queries, found, events, rc, err = RUNNERS[engine](full)
        except Exception as e:  # timeout etc.
            answer, queries, found, events, rc, err = "", [], [], [], -1, repr(e)
        if answer.strip():
            break
    out.parent.mkdir(parents=True, exist_ok=True)
    rec = {"prompt_id": pr["id"], "category": pr["category"], "city": pr["city"], "prompt": full,
           "engine": engine, "model": MODELS[engine], "web_search": engine != "gemini" or "unknown (agy tools)",
           "run_at_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
           "elapsed_s": round(time.time() - t0, 1), "exit_code": rc, "stderr_tail": err,
           "answer": answer, "search_queries": queries,
           "urls_in_answer": clean_urls(answer),
           "urls_seen_in_search_results": list(dict.fromkeys(found))}
    out.write_text(json.dumps(rec, indent=2, ensure_ascii=False))
    if events:
        with gzip.open(out.with_suffix(".events.jsonl.gz"), "wt") as f:
            for e in events: f.write(json.dumps(e, ensure_ascii=False) + "\n")
    return engine, pr["id"], "ok" if answer.strip() else "EMPTY"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--engines", default="claude,codex,gemini")
    ap.add_argument("--only", default="")
    ap.add_argument("--workers", type=int, default=6)
    a = ap.parse_args()
    cfg = json.loads((DATA / "prompts.json").read_text())
    only = set(filter(None, a.only.split(",")))
    jobs = [(e, p) for p in cfg["prompts"] if not only or p["id"] in only for e in a.engines.split(",")]
    with cf.ThreadPoolExecutor(a.workers) as ex:
        futs = [ex.submit(job, e, p, cfg["suffix"]) for e, p in jobs]
        for f in cf.as_completed(futs):
            print(*f.result(), flush=True)


if __name__ == "__main__":
    main()

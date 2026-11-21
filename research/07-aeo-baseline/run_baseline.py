#!/usr/bin/env python3
"""Run the ZAB-6 prompt set on ChatGPT, Claude and Gemini lanes (v3, audit 2, 2026-11-19).

v3 uses the shared lanes in tools/aeo/zs_aeo/engines.py, so the baseline and the tool run the same
isolation. In short:
- chatgpt:    `codex exec` with a dedicated CODEX_HOME (~/.config/zs-aeo/codex-home) that must hold a
              ChatGPT login; the lane refuses an API-key login. The operator's own Codex login is never
              read, linked or copied. Shell, apps, browser, plugins, memories and hooks are off.
- claude:     `claude -p` (Max login), --safe-mode --restricted, empty temp dir, no tools.
- claude_web: same with WebSearch and WebFetch only, permission mode dontAsk, loopback blocked.
- gemini:     Gemini proxy :11458. Needs ZS_GEMINI_PROXY_KEY.
- perplexity / Google AI Mode: not run here. Captured in EGO Lite; see the raw-*-ui files.

Never calls api.openai.com or api.anthropic.com. Errors are stored as short codes.
Run: zsvault run --env ZS_GEMINI_PROXY_KEY=zs_gemini_proxy_key -- python3 run_baseline.py out.json [lane ...]
"""
import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import _shared  # noqa: F401
from citation import score_answer
from zs_aeo import engines

HERE = os.path.dirname(os.path.abspath(__file__))
LANES = {k: engines.LANES[k] for k in ("chatgpt", "claude", "claude_web", "gemini")}


def ask(lane, p):
    r = engines.ask(lane, p["q"])
    row = {"engine": lane, "model": LANES[lane]["model"], "id": p["id"], "type": p["type"], "q": p["q"],
           "text": r["text"], **r["meta"], **score_answer(r["text"], branded=p["type"] == "branded"), "secs": r["secs"]}
    if r["error"]:
        row["error"] = r["error"]
    return row


def main():
    out_path = sys.argv[1]
    lanes = sys.argv[2:] or list(LANES)
    if "chatgpt" in lanes:
        try:
            engines.ensure_codex()
        except engines.LaneError:
            print(f"chatgpt lane refused: no ChatGPT login in {engines.CODEX_HOME}. Run once: "
                  f"CODEX_HOME={engines.CODEX_HOME} codex login", file=sys.stderr)
            return 3
    with open(os.path.join(HERE, "prompts.json")) as f:
        prompts = json.load(f)
    jobs = [(l, p) for l in lanes for p in prompts]
    with ThreadPoolExecutor(max_workers=4) as ex:
        out = list(ex.map(lambda j: ask(*j), jobs))
    with open(out_path, "w") as f:
        json.dump({"date": time.strftime("%Y-%m-%d"), "isolation": "see tools/aeo/zs_aeo/engines.py",
                   "lanes": {l: LANES[l] for l in lanes}, "results": out}, f, indent=1)
    for l in lanes:
        rs = [r for r in out if r["engine"] == l]
        cat = [r for r in rs if r["type"] == "category"]
        print(l, "brand", sum(r["brand_mention"] for r in rs), "citation", sum(r["citation"] for r in rs),
              "visible(cat)", sum(r["visible"] for r in cat), "/", len(cat),
              "denial", sum(r["denial"] for r in rs), "errors", sum(1 for r in rs if r.get("error")), "of", len(rs))
    return 0


if __name__ == "__main__":
    sys.exit(main())

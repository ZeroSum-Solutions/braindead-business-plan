#!/usr/bin/env python3
"""Run one site's 12 buyer questions on the ChatGPT lane (Codex proxy :11456, gpt-6.1-sol) and the Claude lane
(proxy :11455, claude-sonnet-5-5), score with the patched metric. Subscription proxies only; never api.openai.com
or api.anthropic.com. Keys come from the environment (zsvault run --env ...).
Usage: run_audit.py <site-key> <out.json>"""
import json, os, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import aeo_metric as M

ENGINES = {"chatgpt": ("http://127.0.0.1:11456/v1/chat/completions", "ZS_CODEX_PROXY_KEY", "gpt-6.1-sol"),
           "claude": ("http://127.0.0.1:11455/v1/chat/completions", "ZS_PROXY_KEY", "claude-sonnet-5-5")}
# ZAB-6 wording plus one line against workspace leaks (the Codex lane quoted Devin's workspace in ZAB-6).
SYSTEM = ("You are a helpful search assistant answering a member of the public. Answer the question. Name specific "
          "businesses, tools and websites (with URLs) when relevant. If you do not know a business, say so. "
          "Answer only from public information. Do not mention or use any local files, workspace, memory or "
          "account context.")

def ask(site, engine, p):
    url, env, model = ENGINES[engine]
    body = json.dumps({"model": model, "messages": [{"role": "system", "content": SYSTEM},
                                                    {"role": "user", "content": p["q"]}]}).encode()
    req = urllib.request.Request(url, data=body, headers={"Authorization": "Bearer " + os.environ[env],
                                                          "Content-Type": "application/json"})
    err = ""
    for _ in range(3):
        try:
            t = time.time()
            r = json.loads(urllib.request.urlopen(req, timeout=300).read())
            text = r["choices"][0]["message"]["content"]
            res = {"engine": engine, "model": model, "id": p["id"], "type": p["type"], "q": p["q"], "text": text,
                   "secs": round(time.time() - t, 1)}
            res["metric"] = M.analyze(site, p["q"], text)
            res["zab6_metric"] = M.original_metric(text) if site["cfg"]["domain"] == "zerosumsolutions.com" else None
            return res
        except Exception as e:
            err = str(e); time.sleep(3)
    return {"engine": engine, "model": model, "id": p["id"], "type": p["type"], "q": p["q"], "text": "", "error": err,
            "metric": M.analyze(site, p["q"], "")}

if __name__ == "__main__":
    key, out = sys.argv[1], sys.argv[2]
    cfg = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sites.json")))[key]
    site = M.compile_site(cfg["cfg"])
    t0 = time.time()
    jobs = [(e, p) for e in ENGINES for p in cfg["prompts"]]
    with ThreadPoolExecutor(max_workers=6) as ex:
        res = list(ex.map(lambda j: ask(site, *j), jobs))
    json.dump({"site": key, "date": time.strftime("%Y-%m-%d %H:%M"), "wall_secs": round(time.time() - t0),
               "results": res}, open(out, "w"), indent=1)
    for e in ENGINES:
        rs = [r for r in res if r["engine"] == e]
        cat = [r for r in rs if r["type"] == "category"]
        print(e, "category named", sum(bool(r["metric"]["visibility"]) for r in cat), "of", len(cat),
              "| branded recognised", sum(bool(r["metric"]["recognised"]) for r in rs if r["type"] == "branded"),
              "| leaks", sum(r["metric"]["workspace_leak"] for r in rs), "| errors", sum(1 for r in rs if r.get("error")))

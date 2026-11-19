#!/usr/bin/env python3
"""Run the ZAB-6 prompt set against ChatGPT, Claude and Gemini through the local
subscription proxies (OpenAI chat/completions wire format, bearer keys from env).
Never calls api.openai.com or api.anthropic.com.

Env: ZS_PROXY_KEY (:11455 Claude), ZS_CODEX_PROXY_KEY (:11456 GPT), ZS_GEMINI_PROXY_KEY (:11458 Gemini).
Run: zsvault run --env ZS_PROXY_KEY=zs_proxy_key --env ZS_CODEX_PROXY_KEY=zs_codex_proxy_key \
       --env ZS_GEMINI_PROXY_KEY=zs_gemini_proxy_key -- python3 run_baseline.py raw.json
"""
import json, os, re, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor

ENGINES = {
    "chatgpt": ("http://127.0.0.1:11456/v1/chat/completions", "ZS_CODEX_PROXY_KEY", "gpt-6.1-sol"),
    "claude": ("http://127.0.0.1:11455/v1/chat/completions", "ZS_PROXY_KEY", "claude-sonnet-5-5"),
    "gemini": ("http://127.0.0.1:11458/v1/chat/completions", "ZS_GEMINI_PROXY_KEY", "gemini-3.8-flash"),
}
SYSTEM = ("You are a helpful search assistant. Answer the question. Name specific companies, "
          "tools and websites (with URLs) when relevant. If you do not know a company, say so.")
BRAND = re.compile(r"zero[\s-]?sum\s+solutions|zerosumsolutions|\bzero sum\b", re.I)
DOMAIN = re.compile(r"zerosumsolutions\.com", re.I)

def ask(engine, p):
    url, env, model = ENGINES[engine]
    body = json.dumps({"model": model, "messages": [
        {"role": "system", "content": SYSTEM}, {"role": "user", "content": p["q"]}]}).encode()
    req = urllib.request.Request(url, data=body, headers={
        "Authorization": "Bearer " + os.environ[env], "Content-Type": "application/json"})
    for attempt in range(3):
        try:
            t = time.time()
            r = json.loads(urllib.request.urlopen(req, timeout=240).read())
            text = r["choices"][0]["message"]["content"]
            return {"engine": engine, "model": model, "id": p["id"], "type": p["type"], "q": p["q"],
                    "text": text, "brand_mention": bool(BRAND.search(text)),
                    "domain_cited": bool(DOMAIN.search(text)), "secs": round(time.time() - t, 1)}
        except Exception as e:
            err = str(e)
            time.sleep(3)
    return {"engine": engine, "model": model, "id": p["id"], "type": p["type"], "q": p["q"],
            "text": "", "error": err, "brand_mention": False, "domain_cited": False}

if __name__ == "__main__":
    prompts = json.load(open(os.path.join(os.path.dirname(__file__), "prompts.json")))
    jobs = [(e, p) for e in ENGINES for p in prompts]
    with ThreadPoolExecutor(max_workers=6) as ex:
        out = list(ex.map(lambda j: ask(*j), jobs))
    json.dump({"date": time.strftime("%Y-%m-%d"), "results": out}, open(sys.argv[1], "w"), indent=1)
    for e in ENGINES:
        rs = [r for r in out if r["engine"] == e]
        print(e, "brand", sum(r["brand_mention"] for r in rs), "domain", sum(r["domain_cited"] for r in rs),
              "errors", sum(1 for r in rs if r.get("error")), "of", len(rs))

#!/usr/bin/env python3
"""Second pass on the stored answers: extract who the engine names instead, and check what it says about the
target against the site's own text. Uses the Claude subscription lane (proxy :11455, claude-sonnet-5-5).
The LLM output is a draft: every claim used in a report is spot-checked against the stored answer text.
Usage: annotate.py <site-key>"""
import glob, json, os, re, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..")
key = sys.argv[1]
cfg = json.load(open(os.path.join(HERE, "sites.json")))[key]
raw = json.load(open(os.path.join(ROOT, f"data/raw-{key}.json")))
truth = ""
for d in cfg["truth_dirs"]:
    for f in sorted(glob.glob(os.path.join(ROOT, d, "*.md"))):
        t = open(f).read()
        t = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", t); t = re.sub(r"\(https?://[^)]*\)", "", t)
        truth += "\n---\n" + re.sub(r"\n\s*\n+", "\n", t)[:2200]
truth = truth[:7000]
PROMPT = """You check an AI answer for a small-business visibility audit. Target business: {name} ({domain}).
SITE TEXT (ground truth, from the business's own site):
{truth}

QUESTION: {q}
ANSWER:
{a}

Return ONLY JSON with keys:
"others": list of up to 8 other specific businesses, directories or marketplaces the answer names or recommends (name only; not generic advice; never the target),
"target_claims": list of up to 5 short factual claims the answer makes about the target (empty if it does not name the target),
"wrong_claims": list of objects {{"claim": ..., "truth": ...}} for claims the SITE TEXT contradicts (empty if none),
"answer_says_unknown": true if the answer says it cannot find or verify the target,
"useful_excerpt": the single most useful quote (max 200 chars, copied exactly from the answer) for a report about this target, or "".
"""
def call(r):
    if not r.get("text"):
        return r
    body = json.dumps({"model": "claude-sonnet-5-5", "messages": [{"role": "user", "content": PROMPT.format(
        name=cfg["label"], domain=cfg["cfg"]["domain"], truth=truth, q=r["q"], a=r["text"][:4500])}]}).encode()
    req = urllib.request.Request("http://127.0.0.1:11455/v1/chat/completions", data=body, headers={
        "Authorization": "Bearer " + os.environ["ZS_PROXY_KEY"], "Content-Type": "application/json"})
    for _ in range(3):
        try:
            t = json.loads(urllib.request.urlopen(req, timeout=240).read())["choices"][0]["message"]["content"]
            r["ann"] = json.loads(re.search(r"\{[\s\S]*\}", t).group(0)); return r
        except Exception as e:
            r["ann_error"] = str(e)
    return r
with ThreadPoolExecutor(max_workers=6) as ex:
    raw["results"] = list(ex.map(call, raw["results"]))
json.dump(raw, open(os.path.join(ROOT, f"data/ann-{key}.json"), "w"), indent=1)
print(key, "annotated", sum("ann" in r for r in raw["results"]), "of", len(raw["results"]))

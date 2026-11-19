#!/usr/bin/env python3
"""Find similar solo operators NOT in the recommendation data set (live web search via the Claude CLI, Max OAuth).

Excludes every domain in data/leaderboard.csv. Output: data/candidates_raw/<category>.json
"""
import csv, json, subprocess, tempfile, concurrent.futures as cf
from pathlib import Path
DATA = Path(__file__).resolve().parent.parent / "data"
lb = list(csv.DictReader(open(DATA / "leaderboard.csv")))
excluded = sorted({r["domain"] for r in lb if r["domain"]})
cats = sorted({c for r in lb for c in r["category"].split("|") if c in
               {"interior designer", "ceramics maker", "fitness coach", "photographer", "bakery", "consultant"}})
SCHEMA = {"type": "object", "properties": {"candidates": {"type": "array", "items": {"type": "object", "properties": {
    "name": {"type": "string"}, "domain": {"type": "string"}, "location": {"type": "string"}, "offer": {"type": "string"},
    "solo_evidence": {"type": "string", "description": "page URL showing it is a solo or tiny operation"},
    "why_similar": {"type": "string"}}, "required": ["name", "domain", "location", "offer", "solo_evidence", "why_similar"]}}}, "required": ["candidates"]}
WORK = Path(tempfile.mkdtemp(prefix="zab50-cand-"))


def go(cat):
    feat = [r for r in lb if cat in r["category"].split("|") and int(r["engines"]) >= 2 and r["kind"] == "solo_or_small_business"][:10]
    prompt = f"""Research task (read-only; do not contact anyone). Category: {cat}.
AI assistants recommended these solo or small businesses in this category: {', '.join(r['name']+' ('+r['domain']+')' for r in feat)}.
Use web search to find 9 SIMILAR real businesses that are NOT in that list and NOT in the excluded domain list below.
Look past page one: small independent operators found via Etsy/Shopify/Squarespace shops, local directories, regional 'best of' pages, craft fairs, Instagram-led brands. Mix US cities (Austin, Portland, Chicago, Denver, Asheville and others). Each must be a solo operator or team of at most about five, with a working own website, offering the same kind of product or service and a similar price tier. Verify each site exists with a search or fetch; never invent a business. Give the page URL that shows it is solo or tiny.
EXCLUDED DOMAINS (do not return any of these): {', '.join(excluded)}"""
    p = subprocess.run(["claude", "-p", "--model", "claude-sonnet-5-5", "--allowedTools", "WebSearch", "WebFetch",
                        "--output-format", "json", "--json-schema", json.dumps(SCHEMA), prompt],
                       cwd=WORK, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=1500)
    try:
        out = json.loads(p.stdout); data = out.get("structured_output") or json.loads(out["result"])
    except Exception as e:
        data = {"error": repr(e), "raw": p.stdout[-400:], "candidates": []}
    (DATA / "candidates_raw").mkdir(exist_ok=True)
    (DATA / "candidates_raw" / f"{cat.replace(' ', '-')}.json").write_text(json.dumps(data, indent=1, ensure_ascii=False))
    return cat, len(data["candidates"])

with cf.ThreadPoolExecutor(6) as ex:
    for r in ex.map(go, cats): print(*r)

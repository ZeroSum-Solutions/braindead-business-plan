#!/usr/bin/env python3
"""Print per-site evidence from the stored answers: engines' named alternatives, cited source domains, branded results."""
import json, re, sys, os
from collections import Counter
from urllib.parse import urlparse
key = sys.argv[1]
d = json.load(open(f"data/ann-{key}.json"))
site = json.load(open("src/sites.json"))[key]["cfg"]["domain"]
others = {"chatgpt": Counter(), "claude": Counter()}
doms = {"chatgpt": Counter(), "claude": Counter()}
for r in d["results"]:
    for o in r.get("ann", {}).get("others", []):
        others[r["engine"]][o.strip()] += 1
    if r["type"] == "category":
        for u in set(re.findall(r"https?://[^\s)\]>\"']+", r["text"])):
            h = urlparse(u).netloc.lower().replace("www.", "")
            if h and site not in h:
                doms[r["engine"]][h] += 1
for e in others:
    print(e, "OTHERS(all prompts):", others[e].most_common(14))
    print(e, "CITED DOMAINS (category prompts):", doms[e].most_common(10))
print("secs avg", {e: round(sum(r["secs"] for r in d["results"] if r["engine"] == e) / 12, 1) for e in others})

#!/usr/bin/env python3
"""Recompute the patched metric on the stored answers (so every number comes from the final metric version)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import aeo_metric as M
sites = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sites.json")))
for k, cfg in sites.items():
    p = f"data/ann-{k}.json"
    d = json.load(open(p)); site = M.compile_site(cfg["cfg"])
    for r in d["results"]:
        r["metric"] = M.analyze(site, r["q"], r["text"])
    json.dump(d, open(p, "w"), indent=1)
    for e in ("chatgpt", "claude"):
        rs = [r for r in d["results"] if r["engine"] == e]
        print(k, e, "category named", sum(bool(r["metric"]["visibility"]) for r in rs if r["type"] == "category"),
              "of", sum(r["type"] == "category" for r in rs), "| branded recognised",
              sum(bool(r["metric"]["recognised"]) for r in rs if r["type"] == "branded"), "of 4")

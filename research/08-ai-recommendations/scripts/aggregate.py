#!/usr/bin/env python3
"""Aggregate mentions.jsonl into data/leaderboard.csv (per business domain)."""
import csv, json, collections
from pathlib import Path
DATA = Path(__file__).resolve().parent.parent / "data"
rows = [json.loads(l) for l in open(DATA / "mentions.jsonl")]
agg = collections.defaultdict(lambda: {"names": collections.Counter(), "prompts": set(), "engines": set(), "ranks": [], "cats": set(), "kinds": collections.Counter(), "locs": collections.Counter()})
for r in rows:
    k = r["domain"] or r["name"].lower()
    a = agg[k]; a["names"][r["name"]] += 1; a["prompts"].add(r["prompt_id"]); a["engines"].add(r["engine"])
    a["ranks"].append(r["rank"]); a["cats"].add(r["category"]); a["kinds"][r["kind"]] += 1; a["locs"][r["location"]] += 1
out = []
for k, a in agg.items():
    out.append({"domain": k, "name": a["names"].most_common(1)[0][0], "kind": a["kinds"].most_common(1)[0][0],
                "location": a["locs"].most_common(1)[0][0], "category": "|".join(sorted(a["cats"])),
                "prompts": len(a["prompts"]), "engines": len(a["engines"]), "engine_list": "|".join(sorted(a["engines"])),
                "mentions": len(a["ranks"]), "mean_rank": round(sum(a["ranks"]) / len(a["ranks"]), 2)})
out.sort(key=lambda r: (-r["engines"], -r["prompts"], r["mean_rank"]))
with open(DATA / "leaderboard.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
print(len(out), "distinct businesses;", sum(1 for r in out if r["engines"] >= 2), "named by 2+ engines")

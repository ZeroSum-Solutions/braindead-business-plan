#!/usr/bin/env python3
"""Which third-party domains do the engines cite or retrieve? Writes data/sources_ranked.csv and prints a summary."""
import csv, json, glob, collections
from urllib.parse import urlparse
DATA = __import__("pathlib").Path(__file__).resolve().parent.parent / "data"
biz = {r["domain"] for r in csv.DictReader(open(DATA / "leaderboard.csv")) if r["domain"]}
dom = lambda u: urlparse(u).netloc.lower().removeprefix("www.")
cited, seen = collections.Counter(), collections.Counter()
cited_by_engine = collections.defaultdict(collections.Counter)
own = third = 0
for f in glob.glob(str(DATA / "raw/*/*.json")):
    r = json.load(open(f))
    for u in r["urls_in_answer"]:
        d = dom(u)
        if d in biz: own += 1
        else: third += 1; cited[d] += 1; cited_by_engine[r["engine"]][d] += 1
    for u in r["urls_seen_in_search_results"]:
        d = dom(u)
        if d not in biz: seen[d] += 1
print("answer links to the recommended business's own site:", own, "| to other sites:", third)
print("top third-party domains linked in answers:", cited.most_common(25))
print("top third-party domains retrieved in search results:", seen.most_common(30))
with open(DATA / "sources_ranked.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["domain", "linked_in_answers", "retrieved_in_search"])
    for d in sorted(set(cited) | set(seen), key=lambda d: -(cited[d] * 3 + seen[d])): w.writerow([d, cited[d], seen[d]])

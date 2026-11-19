#!/usr/bin/env python3
"""Rank unfeatured candidates by AEO gap + similarity. Writes data/targets_ranked.csv (no contact data).

Score = gap points (what we could fix) + fit points (we can serve them). Heuristic, documented in README.
Gap: no JSON-LD +3; no Organization/LocalBusiness/Person/Product schema +2; no FAQ page or FAQPage schema +2;
     no rating markup +1; homepage < 300 words +1; no blog/journal +1; no sitemap +1; robots blocks an AI bot +2;
     no about page +1.
Fit: sells online or takes bookings (shop/services or book/contact path) +2; one of the 4 categories where 2+ engines
     named featured peers +1 (all six qualify, so +1 flat); site loads +1.
"""
import csv, json
from pathlib import Path
DATA = Path(__file__).resolve().parent.parent / "data"
cand = {r["domain"]: r for r in csv.DictReader(open(DATA / "candidates.csv"))}
rows = []
for line in open(DATA / "audit_candidates.jsonl"):
    a = json.loads(line)
    c = cand[a["domain"]]
    if "error" in a or a["domain"] in {"sites.google.com"}:  # shared host, not a business domain
        continue  # cannot verify the site: leave out of the ranking
    types = set(a["jsonld_types"])
    gaps = []
    def g(cond, pts, label):
        if cond: gaps.append((pts, label))
    g(not a["has_jsonld"], 3, "no JSON-LD schema")
    g(not types & {"Organization", "LocalBusiness", "Person", "Product", "ProfessionalService", "Store", "Bakery", "HomeAndConstructionBusiness"}, 2, "no business/person/product schema")
    g(not a["nav"]["faq"] and "FAQPage" not in types, 2, "no FAQ")
    g(not a["aggregate_rating_markup"], 1, "no rating markup")
    g(a["homepage_words"] < 300, 1, f"thin homepage ({a['homepage_words']} words)")
    g(not a["nav"]["blog"], 1, "no blog or journal")
    g(not a["sitemap"], 1, "no sitemap")
    g(bool(a.get("robots_blocks_ai_bots")), 2, "robots.txt blocks AI bots: " + ",".join(a.get("robots_blocks_ai_bots", [])))
    g(not a["nav"]["about"], 1, "no about page")
    gap = sum(p for p, _ in gaps)
    fit = 1 + 1 + (2 if (a["nav"]["shop_or_services"] or a["nav"]["book_or_contact"]) else 0)
    rows.append({"rank": 0, "name": c["name"], "domain": a["domain"], "category": c["category"], "location": c["location"],
                 "offer": c["offer"], "platform": a["platform"], "score": gap + fit, "gap_points": gap, "fit_points": fit,
                 "gaps": "; ".join(l for _, l in gaps), "why_similar": c["why_similar"], "solo_evidence": c["solo_evidence"]})
rows.sort(key=lambda r: (-r["score"], r["category"], r["domain"]))
# keep category balance: at most 5 per category in the top list
per, final = {}, []
for r in rows:
    if per.get(r["category"], 0) >= 5: continue
    per[r["category"]] = per.get(r["category"], 0) + 1; final.append(r)
for i, r in enumerate(final, 1): r["rank"] = i
with open(DATA / "targets_ranked.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(final[0])); w.writeheader(); w.writerows(final)
print(len(rows), "scored;", len(final), "ranked (max 5 per category)")
for r in final: print(r["rank"], r["score"], r["domain"], r["category"], "|", r["gaps"][:70])

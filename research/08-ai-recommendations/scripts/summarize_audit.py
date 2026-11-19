#!/usr/bin/env python3
"""Print signal rates for an audit jsonl. Usage: summarize_audit.py <audit.jsonl>"""
import json, sys, collections
a = [json.loads(l) for l in open(sys.argv[1])]
ok = [x for x in a if "error" not in x]
n = len(ok)
pct = lambda c: f"{c}/{n} ({100*c//max(n,1)}%)"
print("sites audited ok:", n, "of", len(a))
print("platform:", dict(collections.Counter(x["platform"] for x in ok).most_common()))
print("has JSON-LD:", pct(sum(x["has_jsonld"] for x in ok)))
t = collections.Counter(tt for x in ok for tt in x["jsonld_types"]); print("jsonld types:", dict(t.most_common(14)))
print("aggregateRating markup:", pct(sum(x["aggregate_rating_markup"] for x in ok)))
print("FAQPage schema:", pct(sum("FAQPage" in x["jsonld_types"] for x in ok)))
print("og tags:", pct(sum(x["og_tags"] for x in ok)), " meta desc:", pct(sum(x["meta_description"] for x in ok)))
print("llms.txt:", pct(sum(x["llms_txt"] for x in ok)), " sitemap:", pct(sum(x["sitemap"] for x in ok)), " robots:", pct(sum(x["robots"] for x in ok)))
print("robots blocks an AI bot:", pct(sum(bool(x.get("robots_blocks_ai_bots")) for x in ok)))
for k in ["about", "shop_or_services", "book_or_contact", "faq", "blog", "reviews", "pricing"]:
    print("nav", k, pct(sum(x["nav"][k] for x in ok)))
print("on-page review/testimonial words >=3:", pct(sum(x["on_page_review_words"] >= 3 for x in ok)))
print("outbound profiles:", dict(collections.Counter(p for x in ok for p in x["outbound_profiles"]).most_common(10)))
ws = sorted(x["homepage_words"] for x in ok); print("homepage words median:", ws[n // 2] if n else 0)

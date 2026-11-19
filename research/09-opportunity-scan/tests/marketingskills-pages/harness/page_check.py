#!/usr/bin/env python3
"""Single-file version of 07-aeo-baseline/check_site.py page metrics (same regexes, copied, not edited there).
Usage: page_check.py <file.html>   Output: JSON. Stdlib only."""
import json, re, sys, html
h = open(sys.argv[1], encoding="utf-8", errors="replace").read()
WORDS = lambda s: len(s.split())
body = re.sub(r"<(script|style|nav|footer|header)[\s\S]*?</\1>", " ", h, flags=re.I)
ld = []
for m in re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', h, re.S):
    try: ld.append(json.loads(m))
    except Exception: ld.append({"parse_error": True})
def types(x):
    out = []
    if isinstance(x, dict):
        t = x.get("@type")
        if t: out += t if isinstance(t, list) else [t]
        for v in x.values(): out += types(v)
    elif isinstance(x, list):
        for v in x: out += types(v)
    return out
heads = [(lvl, html.unescape(re.sub(r"<[^>]+>", "", t)).strip()) for lvl, t in re.findall(r"<h([1-3])[^>]*>([\s\S]*?)</h\1>", body)]
answers = []
for m in re.finditer(r"<h([23])[^>]*>([\s\S]*?)</h\1>\s*(?:<[^p][^>]*>\s*)*<p[^>]*>([\s\S]*?)</p>", body):
    t = html.unescape(re.sub(r"<[^>]+>", "", m.group(3))).strip()
    answers.append({"heading": html.unescape(re.sub(r"<[^>]+>", "", m.group(2))).strip()[:80], "words": WORDS(t)})
imgs = re.findall(r"<img\b[^>]*>", h); noalt = [i for i in imgs if not re.search(r'\balt="[^"]+"', i)]
title = re.search(r"<title>(.*?)</title>", h, re.S); desc = re.search(r'<meta name="description" content="(.*?)"', h)
ldj = json.dumps(ld)
print(json.dumps({"ld_blocks": len(ld), "ld_parse_errors": sum(1 for x in ld if isinstance(x, dict) and x.get("parse_error")),
 "ld_types": sorted(set(types(ld))), "has_faqpage": "FAQPage" in ldj, "has_logo": "logo" in ldj, "has_sameas": "sameAs" in ldj,
 "has_breadcrumb": "BreadcrumbList" in ldj, "headings": len(heads),
 "question_headings_n": sum(1 for l, t in heads if t.endswith("?")), "question_headings": [t for l, t in heads if t.endswith("?")][:8],
 "answer_blocks_40_60w": sum(1 for a in answers if 40 <= a["words"] <= 60), "answer_blocks_total": len(answers),
 "images": len(imgs), "images_without_alt": len(noalt), "words": WORDS(re.sub(r"<[^>]+>", " ", body)),
 "details_faq": len(re.findall(r"<details", h)), "has_og": "og:title" in h, "has_canonical": 'rel="canonical"' in h,
 "has_date": bool(re.search(r"datePublished|dateModified|<time", h)),
 "title_len": len(html.unescape(title.group(1)).strip()) if title else 0, "desc_len": len(html.unescape(desc.group(1))) if desc else 0}, indent=1))

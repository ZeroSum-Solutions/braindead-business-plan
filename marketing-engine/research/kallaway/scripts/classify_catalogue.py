"""Rebuild the organic / sponsored / boosted classes and era medians for the TikTok catalogue.
Run: python3 scripts/classify_catalogue.py
"""
import re
from catalogue_lib import load_tiktok, median, fmt, SPONSOR_RE, MIN_AGE_DAYS, CATALOGUE_DATE

rows, med = load_tiktok()
tot = sum(r["views"] for r in rows)
print(f"TikTok rows: {len(rows)}  total views {fmt(tot)}")
yg = [r for r in rows if r["cls"] == "young"]
print(f"young (under {MIN_AGE_DAYS} days old on {CATALOGUE_DATE}, not ranked): n={len(yg)}: "
      + "; ".join(f"{r['id']} {r['date']} {fmt(r['views'])} would be {r['raw_cls']}" for r in yg))
for c in ("organic", "sponsored", "boosted"):
    g = [r for r in rows if r["cls"] == c]
    print(f"{c:10s} n={len(g):3d}  views {fmt(sum(r['views'] for r in g)):>7s} ({sum(r['views'] for r in g)/tot*100:4.1f}% of all)"
          f"  median views {fmt(median(r['views'] for r in g)):>6s}  median share rate {median(r['share_rate'] for r in g):.3f}%"
          f"  median eng {median(r['eng'] for r in g):.2f}%")
print()
print("Organic by era (x10 = views >= 10x the era organic median):")
for e in "ABC":
    g = [r for r in rows if r["cls"] == "organic" and r["era"] == e]
    print(f"era {e}  n={len(g):3d}  median views {fmt(med[e]):>6s}  >=1M: {sum(r['views']>=1e6 for r in g):2d}"
          f"  >=10x: {sum(r['x_era']>=10 for r in g):2d} ({sum(r['x_era']>=10 for r in g)/len(g)*100:.0f}%)"
          f"  median share rate {median(r['share_rate'] for r in g):.2f}%")
print()
_b = [r for r in rows if r["raw_cls"] == "boosted"]
_strict = re.compile(r"#ad\b|sponsor|paid partner", re.I)
print(f"'Boosted' is inferred from the rates, not disclosed. Likely-boosted rows (all ages): {len(_b)};"
      f" caption also matches the sponsor pattern: {sum(1 for r in _b if SPONSOR_RE.search(r['title']))};"
      f" matches a strict disclosure pattern (#ad, sponsor, paid partner): {sum(1 for r in _b if _strict.search(r['title']))}")
_s = [r for r in rows if r["cls"] == "sponsored"]
print(f"'Sponsored' rows: {len(_s)}; strict disclosure pattern: {sum(1 for r in _s if _strict.search(r['title']))};"
      f" only an @mention or the word 'partner': {sum(1 for r in _s if not _strict.search(r['title']))}")
print("Boosted posts by year:", {y: sum(1 for r in rows if r['cls']=='boosted' and r['date'][:4]==y) for y in ('2022','2023','2024','2025','2026')})
b = [r for r in rows if r["cls"] == "boosted"]
print(f"Boosted share rate range: {min(r['share_rate'] for r in b):.4f}% to {max(r['share_rate'] for r in b):.4f}%")
print()
print("Check: x_median column in tiktok-ranked.csv is views / one all-post median, not an era median.")
for i in ("7645299083573267742", "7243957380323478830", "7428977458147249450", "7676104609177423134"):
    r = next(x for x in rows if x["id"] == i)
    print(f"  {i} views {fmt(r['views'])}  csv x_median {r['x_all_median']}  implied base {fmt(r['views']/r['x_all_median'])}"
          f"  era {r['era']} x era organic median {r['x_era']:.1f}  class {r['cls']}")
print()
print("Dissection ids (TikTok) with class, era, x era median, share rate:")
ids = ["7428977458147249450","7243957380323478830","7259928144126283050","7420442236481047850","7513943703199681823",
       "7262156987398409514","7269958541543279918","7676104609177423134","7698366238614932766","7695757032971914527",
       "7686279705795841310","7645299083573267742","7690630566726618399","7470255441038134571"]
for i in ids:
    r = next(x for x in rows if x["id"] == i)
    print(f"  {i} {r['date']} {r['cls']:9s} era {r['era']} views {fmt(r['views']):>6s} x_era {r['x_era']:7.1f}"
          f" share {r['share_rate']:.4f}% eng {r['eng']:.2f}% dur {r['dur']:.0f}s  {r['title'][:40]}")


# --- Instagram (@kallaway) date check: shortcodes grow with time, so dates should too ---
import csv as _csv, os as _os
_AL = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"
def _code(c):
    v = 0
    for ch in c:
        v = v * 64 + _AL.index(ch)
    return v
_ig = list(_csv.DictReader(open(_os.path.join(_os.path.dirname(__file__), "..", "accounts", "instagram.csv"))))
_ig.sort(key=lambda r: _code(r["id"]))
_bad = sum(1 for a, b in zip(_ig, _ig[1:]) if a["date"] > b["date"])
_tag = [r for r in _ig if "[PAID PARTNERSHIP" in r["hook_or_caption"]]
print()
print("== Instagram @kallaway data check")
print(f"  rows {len(_ig)}; date steps that run backwards against shortcode order: {_bad} of {len(_ig) - 1}")
print(f"  rows tagged [PAID PARTNERSHIP]: {len(_tag)}; e.g. " + "; ".join(f"{r['id']} {r['views']} views" for r in _tag[:2]))

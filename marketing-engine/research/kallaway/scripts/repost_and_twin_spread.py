"""How far apart do two posts of the same video land?
Run: python3 scripts/repost_and_twin_spread.py
1. TikTok reposts: organic pairs with near-identical caption openings: difflib ratio >= 0.85, or
   ratio >= 0.78 with duration within 1 s. Three or more posts of one story give several pairs.
2. @kallawaymarketing reposts: same first line (ratio >= 0.85) and duration within 1.5 s.
3. Cross-platform twins: TikTok vs YouTube Shorts by title.
A text match does not prove the file is identical. Only the Terafab pair was checked frame by
frame (breakdowns/7698366238614932766/PAIR-COMPARISON.md). Every other pair is a CANDIDATE: it can
be a re-cut or a different video on the same story. The pairs are not independent (some videos
recur, the creator chose what to repost, and post ages differ), so no significance test is run.
Twins are matched one to one: each TikTok and each Short is used once, best title ratio first.
"""
import math, re
from difflib import SequenceMatcher
from catalogue_lib import load_tiktok, load_csv, strip_tags, median, num, fmt, spearman


def norm(t):
    return re.sub(r"[^a-z0-9 ]", "", strip_tags(t)).strip()


def ratio(a, b):
    return SequenceMatcher(None, a, b).ratio()


rows, med = load_tiktok()
org = [dict(r, n=norm(r["title"])) for r in rows if r["cls"] == "organic"]
print("== 1. TikTok organic candidate repost pairs (caption match; only the Terafab pair is a verified same edit)")
pairs = []
for i, a in enumerate(org):
    for b in org[i + 1:]:
        if len(a["n"]) < 15 or len(b["n"]) < 15:
            continue
        rt = ratio(a["n"], b["n"])
        close = a["dur"] is not None and b["dur"] is not None and abs(a["dur"] - b["dur"]) <= 1
        if rt >= 0.85 or (rt >= 0.78 and close):
            first, second = sorted((a, b), key=lambda r: r["date"])
            pairs.append((first, second, rt))
spreads = []
gaps_days = []
for f, s, rt in sorted(pairs, key=lambda p: p[0]["date"]):
    sp = max(f["views"], s["views"]) / min(f["views"], s["views"])
    spreads.append(sp)
    gaps_days.append((__import__('datetime').date.fromisoformat(s['date']) - __import__('datetime').date.fromisoformat(f['date'])).days)
    print(f"  {f['date']} {f['id']} {fmt(f['views']):>6s} {f['dur']:.0f}s share {f['share_rate']:.2f}%  ->  {s['date']} {s['id']} {fmt(s['views']):>6s} {s['dur']:.0f}s share {s['share_rate']:.2f}%"
          f"  gap {sp:5.1f}x  {'first' if f['views']>=s['views'] else 'repost'} wins  | {f['n'][:44]}")
spreads.sort()
print(f"  pairs: {len(spreads)}  view gap median {median(spreads):.1f}x, range {spreads[0]:.1f}x to {spreads[-1]:.1f}x;"
      f" gap >=5x in {sum(s>=5 for s in spreads)} pairs; first post wins in {sum(f['views']>=s['views'] for f,s,_ in pairs)} of {len(pairs)}")
same = [(f, s) for f, s, _ in pairs if abs(f["dur"] - s["dur"]) <= 1]
sg = sorted(max(f["views"], s["views"]) / min(f["views"], s["views"]) for f, s in same)
print(f"  same-length subset (duration within 1 s, the likeliest true reposts): {len(sg)} pairs, gap median {median(sg):.1f}x,"
      f" range {sg[0]:.1f}x to {sg[-1]:.1f}x, >=5x in {sum(g>=5 for g in sg)}, first post wins in {sum(f['views']>=s['views'] for f,s in same)}")
strict = [(f, s_) for f, s_, rt in pairs if abs(f["dur"] - s_["dur"]) <= 1 and rt >= 0.85]
st = sorted(max(f["views"], s_["views"]) / min(f["views"], s_["views"]) for f, s_ in strict)
print(f"  strict subset (duration within 1 s AND caption ratio >= 0.85): {len(st)} pairs, gap median {median(st):.2f}x,"
      f" range {st[0]:.1f}x to {st[-1]:.1f}x, >=5x in {sum(g>=5 for g in st)}, first post wins in {sum(f['views']>=s_['views'] for f,s_ in strict)};"
      f" median repost x era median {median(s_['x_era'] for f, s_ in strict):.2f}")
for _lab, _thr in (("a hit, >= 10x", 10), (">= 2x", 2)):
    _g = [(f, s_) for f, s_ in strict if f["x_era"] >= _thr]
    print(f"    strict subset, first post {_lab} its era median: {len(_g)} pairs, first post wins {sum(f['views'] >= s_['views'] for f, s_ in _g)},"
          f" median repost/first ratio {median(s_['views'] / f['views'] for f, s_ in _g):.2f}, median repost x era median {median(s_['x_era'] for f, s_ in _g):.2f}"
          f" (range {min(s_['x_era'] for f, s_ in _g):.1f} to {max(s_['x_era'] for f, s_ in _g):.1f})")
print(f"  largest duration difference inside a candidate pair: {max(abs(f['dur']-s_['dur']) for f,s_,_ in pairs):.0f} s")
print("  no sign test: pairs share videos, the creator chose which posts to repeat, and post ages differ")
for _lab, _sel in (("first post >= 10x its era median (a hit)", lambda f: f["x_era"] >= 10), ("first post >= 2x its era median", lambda f: f["x_era"] >= 2), ("first post < 2x its era median", lambda f: f["x_era"] < 2)):
    _g = [(f, s_) for f, s_, _ in pairs if _sel(f)]
    print(f"  selection check, {_lab}: {len(_g)} pairs, first post wins {sum(f['views'] >= s_['views'] for f, s_ in _g)};"
          f" median repost/first view ratio {median(s_['views'] / f['views'] for f, s_ in _g):.2f};"
          f" median repost x era median {median(s_['x_era'] for f, s_ in _g):.1f}"
          f" (range {min(s_['x_era'] for f, s_ in _g):.1f} to {max(s_['x_era'] for f, s_ in _g):.1f})")
_ids = {}
for f, s_, _ in pairs:
    _ids[f["id"]] = _ids.get(f["id"], 0) + 1; _ids[s_["id"]] = _ids.get(s_["id"], 0) + 1
print(f"  distinct videos in the pairs: {len(_ids)}; videos that appear in more than one pair: {sum(v > 1 for v in _ids.values())}")
print("  pairs with a larger duration gap can be re-cuts or different videos with a similar caption")
print(f"  days between the two posts: median {median(gaps_days):.0f}, range {min(gaps_days)} to {max(gaps_days)}")
sh = [(f["share_rate"], s["share_rate"]) for f, s, _ in pairs]
print(f"  share rate of the pair member with more views is higher in {sum((f['share_rate']>s['share_rate'])==(f['views']>s['views']) for f,s,_ in pairs)} of {len(pairs)} pairs;"
      f" median share-rate ratio (higher/lower) {median(max(a,b)/max(min(a,b),1e-9) for a,b in sh):.2f}x")
print()

print("== 2. @kallawaymarketing candidate repost pairs (format 2; same first line and length, files not compared)")
km = [r for r in load_csv("instagram-kallawaymarketing.csv") if num(r["views"])]
mk = median(num(r["views"]) for r in km)
kp = []
for i, a in enumerate(km):
    for b in km[i + 1:]:
        na, nb = norm(a["hook_or_caption"]), norm(b["hook_or_caption"])
        if len(na) < 15:
            continue
        if ratio(na, nb) >= 0.85 and abs(num(a["duration_s"]) - num(b["duration_s"])) <= 1.5:
            f, s = sorted((a, b), key=lambda r: r["date"])
            kp.append((f, s))
ks = []
for f, s in sorted(kp, key=lambda p: p[0]["date"]):
    vf, vs = num(f["views"]), num(s["views"])
    ks.append(max(vf, vs) / min(vf, vs))
    print(f"  {f['date']} {f['id']} {fmt(vf):>6s} {f['duration_s']}s {f['cta_keyword']:12s} -> {s['date']} {s['id']} {fmt(vs):>6s} {s['duration_s']}s {s['cta_keyword']:12s}"
          f" gap {ks[-1]:4.1f}x {'first' if vf>=vs else 'repost'} wins | {f['hook_or_caption'][:40]}")
ks.sort()
if ks:
    print(f"  pairs: {len(ks)}  view gap median {median(ks):.1f}x, range {ks[0]:.1f}x to {ks[-1]:.1f}x (account median {fmt(mk)})")
print()

print("== 3. TikTok vs YouTube Shorts twins (one-to-one title match; the Shorts file has no durations, so length is unchecked)")
ys = [r for r in load_csv("yt-shorts-ranked.csv") if num(r["views"])]
ym = median(num(r["views"]) for r in ys)
ys = [dict(id=r["id"], x=num(r["views"]) / ym, views=num(r["views"]), n=norm(r["title"].replace("#shorts", ""))) for r in ys]


def report(label, tw):
    xs = [t["x_era"] for t, _ in tw]
    yy = [y["x"] for _, y in tw]
    print(f"  {label}: {len(tw)} twins (of {len(org)} organic TikToks and {len(ys)} Shorts with views);"
          f" Spearman(TikTok x era median, Shorts x Shorts median) = {spearman(xs, yy):+.2f}")
    print(f"    >=10x on TikTok: {sum(a>=10 for a in xs)}; >=10x on Shorts: {sum(b>=10 for b in yy)}; >=10x on both: {sum(1 for a, b in zip(xs, yy) if a >= 10 and b >= 10)}")


cand = []
for y in ys:
    if len(y["n"]) < 15:
        continue
    for t in org:
        rt = ratio(t["n"], y["n"])
        if rt >= 0.8:
            cand.append((rt, t, y))
print(f"  candidate title matches at ratio >= 0.8: {len(cand)}; extra matches on an already-matched TikTok: "
      f"{len(cand) - len({t['id'] for _, t, _ in cand})}; extra matches on an already-matched Short: {len(cand) - len({y['id'] for _, _, y in cand})}")
cand.sort(key=lambda c: -c[0])
ut, uy, tw, exact = set(), set(), [], []
for rt, t, y in cand:
    if t["id"] in ut or y["id"] in uy:
        continue
    ut.add(t["id"]); uy.add(y["id"])
    tw.append((t, y))
    if t["n"] == y["n"]:
        exact.append((t, y))
report("ratio >= 0.8, one to one", tw)
report("exact same normalised title, one to one", exact)
d = sorted(tw, key=lambda p: abs(math.log10(p[0]['x_era']) - math.log10(p[1]['x'])), reverse=True)[:6]
for t, y in d:
    print(f"    big split: TikTok {t['id']} {fmt(t['views'])} ({t['x_era']:.1f}x) vs Short {y['id']} {fmt(y['views'])} ({y['x']:.0f}x) | {t['n'][:44]}")

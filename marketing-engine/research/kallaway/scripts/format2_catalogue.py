"""Format 2 (@kallawaymarketing Instagram, education motion-graphics reels): catalogue tests.
Run: python3 scripts/format2_catalogue.py
Views only: the catalogue has no share counts. Comment counts are inflated by the "comment KEYWORD"
call to action, so comment rate measures the offer, not the video. Comments are not conversions:
the catalogue holds no DM delivery, opt-in or sales data.
The first-line patterns were written after reading the top reels (post hoc): exploratory.
Section 3b drops later reposts first, then builds the month medians from the rows that are left.
"""
import math, random, re, statistics
from collections import defaultdict
from catalogue_lib import load_csv, median, num, fmt, perm_p, spearman, PERM_TESTS, CATALOGUE_DATE

rows = load_csv("instagram-kallawaymarketing.csv")
print(f"rows {len(rows)}; with a CTA keyword {sum(1 for r in rows if r['cta_keyword'].strip())}; without views {sum(1 for r in rows if not num(r['views']))};"
      f" tagged paid {sum(1 for r in rows if '[PAID' in r['hook_or_caption'])}")
R = []
for r in rows:
    v = num(r["views"])
    if not v:
        continue
    R.append(dict(id=r["id"], date=r["date"], views=v, likes=num(r["likes"]) or 0, comments=num(r["comments"]) or 0,
                  dur=num(r["duration_s"]), kw=r["cta_keyword"].strip().upper(), t=r["hook_or_caption"].lower()))
m = median(r["views"] for r in R)
for r in R:
    r["x"] = r["views"] / m
    r["like_rate"] = r["likes"] / r["views"] * 100
    r["comment_rate"] = r["comments"] / r["views"] * 100
print(f"n with views {len(R)}; median views {fmt(m)}; dates {min(r['date'] for r in R)} to {max(r['date'] for r in R)}")
import datetime as _dt
_ages = [(_dt.date.fromisoformat(CATALOGUE_DATE) - _dt.date.fromisoformat(r["date"])).days for r in R]
print(f"post age on {CATALOGUE_DATE}: youngest {min(_ages)} days (no row is under 14 days); rows under 30 days old: {sum(a < 30 for a in _ages)}")
print(f">=10x median: {sum(r['x']>=10 for r in R)}; >=5x: {sum(r['x']>=5 for r in R)}; top: " + ", ".join(f"{r['id']} {fmt(r['views'])}" for r in sorted(R, key=lambda r: -r['views'])[:5]))
print()

print("== 1. Views by month (is there a time trend to control for?)")
bym = defaultdict(list)
for r in R:
    bym[r["date"][:7]].append(r["views"])
for k in sorted(bym):
    print(f"  {k} n={len(bym[k]):2d} median {fmt(median(bym[k])):>6s} max {fmt(max(bym[k])):>6s}")
print()

print("== 2. Duration")
for lo, hi in ((0, 45), (45, 75), (75, 105), (105, 999)):
    g = [r for r in R if lo <= r["dur"] < hi]
    print(f"  {lo:3d}-{hi if hi<999 else '+':>3} s n={len(g):3d} median x {median(r['x'] for r in g):4.2f}  >=5x {sum(r['x']>=5 for r in g)}  median like rate {median(r['like_rate'] for r in g):.2f}%")
print(f"  Spearman(duration, views) = {spearman([r['dur'] for r in R], [r['views'] for r in R]):+.2f}")
print()

print("== 3. First-line patterns")
P = [
    ("'here's how' / 'this is how'", lambda t: re.match(r"(here.s how|this is how|how to)", t) is not None),
    ("'the reason your ...' (pain diagnosis)", lambda t: "the reason your" in t or t.startswith("if your videos") or "is because" in t),
    ("'if you want/wanna ...'", lambda t: re.match(r"if (you|i)\b", t) is not None),
    ("'these are the N ...' / digit (list)", lambda t: re.search(r"\d", t) is not None),
    ("names Claude/ChatGPT/AI", lambda t: re.search(r"claude|chatgpt|\bai\b", t) is not None),
    ("word 'hook(s)'", lambda t: "hook" in t),
    ("word 'storytelling/story'", lambda t: "story" in t),
    ("superlative promise (impossible/addict/unskippable/so good)", lambda t: re.search(r"impossible|addict|unskippable|so good|so fast", t) is not None),
    ("news: 'just' / 'you can now' / 'new'", lambda t: re.search(r"\bjust\b|you can now|brand new|new type", t) is not None),
    ("opens 'comment' (podcast clip teaser)", lambda t: t.startswith("comment") or "comment “" in t),
]
print(f"  {'pattern':58s} {'n':>3s} {'med x':>6s} {'rest':>5s} {'>=5x':>5s} {'p':>6s}")
for name, fn in P:
    a = [r for r in R if fn(r["t"])]
    b = [r for r in R if not fn(r["t"])]
    if len(a) < 3:
        continue
    print(f"  {name:58s} {len(a):3d} {median(r['x'] for r in a):6.2f} {median(r['x'] for r in b):5.2f} {sum(r['x']>=5 for r in a):5d} "
          f"{perm_p([math.log10(r['x']) for r in a], [math.log10(r['x']) for r in b]):6.3f}")
print()

print("== 3b. Same patterns with two controls: views / month median, and reposts collapsed to the first post")
from difflib import SequenceMatcher as _SM
def _n(t):
    return re.sub(r"[^a-z0-9 ]", "", t.lower())[:60]
_later = set()
_S = sorted(R, key=lambda r: r["date"])
for i, a_ in enumerate(_S):
    for b_ in _S[i + 1:]:
        if len(_n(a_["t"])) >= 15 and _SM(None, _n(a_["t"]), _n(b_["t"])).ratio() >= 0.85 and abs((a_["dur"] or 0) - (b_["dur"] or 0)) <= 1.5:
            _later.add(b_["id"])
R1 = [r for r in R if r["id"] not in _later]
_bm = defaultdict(list)
for r in R1:
    _bm[r["date"][:7]].append(r["views"])
_mm = {k: median(v) for k, v in _bm.items()}
for r in R:
    r["xm"] = r["views"] / _mm[r["date"][:7]]


def _blocked(g, fn, n_iter=5000, seed=7, key="xm"):
    """Permutation p with labels shuffled inside each month."""
    PERM_TESTS[0] += 1
    rng = random.Random(seed)
    fl = [bool(fn(r["t"])) for r in g]
    def stat(f_):
        a = [math.log10(r[key]) for r, f in zip(g, f_) if f]
        b = [math.log10(r[key]) for r, f in zip(g, f_) if not f]
        return abs(statistics.median(a) - statistics.median(b)) if a and b else 0.0
    obs = stat(fl)
    blocks = defaultdict(list)
    for i, r in enumerate(g):
        blocks[r["date"][:7]].append(i)
    hits = 0
    for _ in range(n_iter):
        new = fl[:]
        for idx in blocks.values():
            v = [fl[i] for i in idx]
            rng.shuffle(v)
            for i, x in zip(idx, v):
                new[i] = x
        hits += stat(new) >= obs
    return (hits + 1) / (n_iter + 1)
print(f"  later reposts dropped: {len(_later)}; rows left {len(R1)}")
print(f"  {'pattern':58s} {'n':>3s} {'med xm':>6s} {'rest':>5s} {'>=5xm':>5s} {'p':>6s}")
for name, fn in P:
    a = [r for r in R1 if fn(r["t"])]
    b = [r for r in R1 if not fn(r["t"])]
    if len(a) < 3:
        continue
    print(f"  {name:58s} {len(a):3d} {median(r['xm'] for r in a):6.2f} {median(r['xm'] for r in b):5.2f} {sum(r['xm']>=5 for r in a):5d} "
          f"{perm_p([math.log10(r['xm']) for r in a], [math.log10(r['xm']) for r in b]):6.4f}")
_SUP = dict(P)["superlative promise (impossible/addict/unskippable/so good)"]
_NEWS = dict(P)["news: 'just' / 'you can now' / 'new'"]
print(f"  superlative promise, labels shuffled inside each month: p = {_blocked(R1, _SUP):.4f}")
_bm0 = defaultdict(list)
for r in R:
    _bm0[r["date"][:7]].append(r["views"])
for r in R:
    r["xm_all"] = r["views"] / median(_bm0[r["date"][:7]])
_a0 = [r for r in R1 if _SUP(r["t"])]; _b0 = [r for r in R1 if not _SUP(r["t"])]
print(f"  sensitivity, month medians built from all rows (before the repost drop): superlative median {median(r['xm_all'] for r in _a0):.2f} vs {median(r['xm_all'] for r in _b0):.2f},"
      f" p = {perm_p([math.log10(r['xm_all']) for r in _a0], [math.log10(r['xm_all']) for r in _b0]):.4f}, inside each month p = {_blocked(R1, _SUP, key='xm_all'):.4f}")
_np = [r for r in R1 if "[paid" not in r["t"]]
_a = [r for r in _np if _NEWS(r["t"])]; _b = [r for r in _np if not _NEWS(r["t"])]
print(f"  news words without the {len(R1) - len(_np)} paid-tagged row: n={len(_a)} median xm {median(r['xm'] for r in _a):.2f} vs {median(r['xm'] for r in _b):.2f},"
      f" p = {perm_p([math.log10(r['xm']) for r in _a], [math.log10(r['xm']) for r in _b]):.4f}")
_sup = [r for r in R1 if re.search(r"impossible|addict|unskippable|so good|so fast", r["t"])]
print("  superlative-promise posts left: " + "; ".join(f"{r['id']} {r['date'][:7]} {r['xm']:.1f}xm" for r in sorted(_sup, key=lambda r: -r['xm'])))
print(f"  distinct opening lines (first 40 characters) among them: {len({_n(r['t'])[:40] for r in _sup})} of {len(_sup)}")
_seen = defaultdict(list)
for r in _sup:
    _seen[_n(r["t"])[:40]].append(r["id"])
print("  posts that share an opening line: " + ("; ".join(" + ".join(v) + f" | {k}" for k, v in _seen.items() if len(v) > 1) or "none"))
for i in ("De_5mQ0R8PE", "DdEPZQSOsx2", "Db-zJhiuXP3", "DdJW4CIOK6H"):
    for r in R:
        if r["id"] == i:
            print(f"  dissected {i} ({fmt(r['views'])}, {'later repost, dropped in 3b' if i in _later else 'kept in 3b'}) matches: "
                  + (", ".join(name.split(" (")[0] for name, fn in P if fn(r["t"])) or "no pattern") + f" | {r['t'][:60]}")
print("  dissected reels, x month median: " + "; ".join(f"{i} {r['xm']:.1f}" for i in ("De_5mQ0R8PE", "DdEPZQSOsx2", "Db-zJhiuXP3", "DdJW4CIOK6H") for r in R if r["id"] == i))
print()

print("== 4. CTA keywords used 3+ times (same keyword does not mean same video)")
bk = defaultdict(list)
for r in R:
    bk[r["kw"]].append(r)
for k, g in sorted(bk.items(), key=lambda kv: -len(kv[1])):
    if len(g) >= 3:
        vs = sorted(r["views"] for r in g)
        print(f"  {k or '(none)':13s} n={len(g):2d} median {fmt(median(vs)):>6s} range {fmt(vs[0])}-{fmt(vs[-1])}  median comment rate {median(r['comment_rate'] for r in g):.2f}%")
print(f"  distinct keywords among the {len(R)} reels with views: {len([k for k in bk if k])}")
print("  singular and plural keywords are separate triggers in this data: " + "; ".join(f"{k} n={len(bk[k])}" for k in ("HOOK", "HOOKS", "FORMAT", "FORMATS", "STORY", "STORYTELLING") if k in bk))
print()

print("== 5. Comment rate is an offer measure")
cr = sorted(R, key=lambda r: -r["comment_rate"])
print(f"  median comment rate {median(r['comment_rate'] for r in R):.2f}%, like rate {median(r['like_rate'] for r in R):.2f}%")
for r in cr[:5]:
    print(f"   highest: {r['id']} {fmt(r['views'])} comments {r['comments']:.0f} ({r['comment_rate']:.1f}%) kw {r['kw']} dur {r['dur']:.0f}s | {r['t'][:50]}")
print(f"  Spearman(comment rate, views) = {spearman([r['comment_rate'] for r in R], [r['views'] for r in R]):+.2f};"
      f" Spearman(like rate, views) = {spearman([r['like_rate'] for r in R], [r['views'] for r in R]):+.2f}")
print()

print("== 6. Boosted-post screen (no shares on Instagram, so use likes per view)")
low = sorted([r for r in R if r["views"] >= 2 * m and r["like_rate"] < 1.5], key=lambda r: r["like_rate"])
print(f"  posts >=2x median with like rate <1.5%: {len(low)}")
for r in low:
    print(f"   {r['id']} {r['date']} {fmt(r['views'])} like rate {r['like_rate']:.2f}% comment rate {r['comment_rate']:.2f}% kw {r['kw']} | {r['t'][:46]}")
print("  dissected reels: " + "; ".join(f"{i} like {r['like_rate']:.2f}% comment {r['comment_rate']:.2f}% x {r['x']:.1f}" for i in ("De_5mQ0R8PE", "DdEPZQSOsx2", "Db-zJhiuXP3", "DdJW4CIOK6H") for r in R if r["id"] == i))
print()
print(f"== 7. Test family: this script ran {PERM_TESTS[0]} finite permutation tests. Bonferroni level for 0.05: {0.05/PERM_TESTS[0]:.5f}.")

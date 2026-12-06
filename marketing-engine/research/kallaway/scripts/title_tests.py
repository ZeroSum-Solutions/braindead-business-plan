"""Title, topic, number, duration and rate tests on the full catalogues.
Run: python3 scripts/title_tests.py
Unit: TikTok organic posts at least 14 days old (n=580), outcome = views / era organic median (x_era).
Captions in accounts/tiktok-ranked.csv are cut at about 72 characters, so every test reads the
caption opening only. Replication: @kallaway Instagram and YouTube Shorts (views only).
p = two-sided permutation test on the median of log10(x_era), 5000 shuffles, seed 7.
The word lists and topic rules were written after reading the top posts (post hoc). Treat every p
here as exploratory: the script prints the size of the test family and the Bonferroni level at the end.
"""
import math, random, re, statistics
from catalogue_lib import load_tiktok, load_csv, strip_tags, median, perm_p, spearman, pearson, num, fmt, PERM_TESTS

CELEB = r"taylor swift|drake|messi|neymar|mr\.? ?beast|kanye|rihanna|nolan|bieber|rogan|reynolds|pharrell|kobe|steve jobs|bezos|witherspoon|affleck|rowling|otani|portnoy|beatles|logan paul|bryson|alex cooper|virgil|zuck|elon"
TECH_BRAND = r"openai|chatgpt|gpt-|gpt4|google|gemini|apple|\bmeta\b|microsoft|adobe|claude|nvidia|samsung|sora|runway|midjourney|heygen|ltx|seedance|kling|perplexity|suno|deepseek|copilot|firefly"
OBJECT = (r"\b(?:robot|headset|headband|suit\b|home\b|house|chip|lens|glasses|shoe|satellite|factor(y|ies)|rocket|drone|farm|"
          r"building|brain cell|computer|car\b|cars\b|plane|boat|cannon|city|cities|sphere|stage|cups?\b|ring\b|device|wearable|"
          r"hand\b|fingers|ball\b|tractor|buoy|solar|sunlight|vaccine|superglue|bottles|data center|sneaker|spacesuit|"
          r"3d print|moonwalkers|superconductor|jets?\b|port\b|ports\b|truck|restaurant|store\b|stores\b)")
CREATOR = r"tool|workflow|prompt|cheat code|creator|content|easiest|how to|here.s how|tips|hack|your videos|storytelling|model\b|ai video|ai image|visuals|cinematic"
PATTERNS = [
    ("starts 'Scientist(s)'", lambda t: t.startswith("scientist")),
    ("  starts 'Scientists just'", lambda t: t.startswith("scientists just")),
    ("starts 'This/These' (any)", lambda t: re.match(r"(this|these)\b", t) is not None),
    ("  'This <company|guy|engineer|...>'", lambda t: re.match(r"(this|these)\b.{0,25}\b(company|startup|guy|guys|engineer|farmer|doctor|kid|year old|researcher|brand)\b", t) is not None),
    ("  'This is ...'", lambda t: re.match(r"(this is|these are)\b", t) is not None),
    ("has ' just '", lambda t: " just " in t),
    ("question mark", lambda t: "?" in t),
    ("any digit", lambda t: re.search(r"\d", t) is not None),
    ("money ($ or billion/million)", lambda t: re.search(r"\$|billion|million", t) is not None),
    ("'future of'", lambda t: "future of" in t),
    ("'forever'", lambda t: "forever" in t),
    ("'insane|crazy|wild'", lambda t: re.search(r"insane|crazy|wild|craz", t) is not None),
    ("first person (I/my/we)", lambda t: re.match(r"(i|i.m|i.ve|my|we)\b", t) is not None),
    ("celebrity named", lambda t: re.search(CELEB, t) is not None),
    ("tech brand named", lambda t: re.search(TECH_BRAND, t) is not None),
    ("physical object word (H1 proxy)", lambda t: re.search(OBJECT, t) is not None),
    ("creator/tool words", lambda t: re.search(CREATOR, t) is not None),
]


def topic(t):
    """Ordered keyword rules. A rough bucket, not a hand label."""
    if re.search(r"wknds|vlog|mindset|happiness|routine|creatine|sweet potato|dream bigger|don.t forget|nobody knows|learn how to fail|flow states|bachelor|waffles|wedding|authentic|quit", t):
        return "personal/mindset"
    if re.search(r"tool|workflow|prompt|cheat code|easiest|how to|here.s how|tips|hack|creators?\b|content|storytelling|your videos|visuals|cinematic|ugc|editing", t):
        return "creator tools/how-to"
    if t.startswith("scientist") or re.search(OBJECT, t):
        return "physical tech/science"
    if re.search(CELEB, t) or re.search(r"nfl|nba|coachella|super bowl|hollywood|music|sports", t):
        return "celebrity/culture business"
    if re.search(TECH_BRAND, t) or re.search(r"\bai\b|a\.i\.", t):
        return "AI/software news"
    if re.search(r"nike|disney|netflix|spotify|costco|mcdonald|starbucks|kith|airbnb|chick-fil|chipotle|tesla|amazon|shopify|ftx|brand|business|startup|\$", t):
        return "brand/business story"
    return "other"


def table(title, rows, feats, key="x", share=True):
    print(title)
    print(f"  {'feature':38s} {'n':>4s} {'med x':>6s} {'rest':>6s} {'>=10x':>6s} {'rest':>5s}" + (f" {'share%':>6s} {'rest':>5s}" if share else "") + f" {'p':>6s}")
    for name, fn in feats:
        a = [r for r in rows if fn(r["t"])]
        b = [r for r in rows if not fn(r["t"])]
        if not a or not b:
            continue
        p = perm_p([math.log10(r[key]) for r in a], [math.log10(r[key]) for r in b])
        line = (f"  {name:38s} {len(a):4d} {median(r[key] for r in a):6.2f} {median(r[key] for r in b):6.2f}"
                f" {sum(r[key]>=10 for r in a)/len(a)*100:5.0f}% {sum(r[key]>=10 for r in b)/len(b)*100:4.0f}%")
        if share:
            line += f" {median(r['share_rate'] for r in a):6.2f} {median(r['share_rate'] for r in b):5.2f}"
        print(line + f" {p:6.3f}")
    print()


def blocked_p(g, flag, key="x", n_iter=5000, seed=7):
    """Permutation p with labels shuffled inside each calendar month (controls a time trend)."""
    PERM_TESTS[0] += 1
    rng = random.Random(seed)
    def stat(fl):
        a = [math.log10(r[key]) for r, f in zip(g, fl) if f]
        b = [math.log10(r[key]) for r, f in zip(g, fl) if not f]
        return abs(statistics.median(a) - statistics.median(b)) if a and b else 0.0
    fl = [bool(flag(r)) for r in g]
    obs = stat(fl)
    blocks = {}
    for i, r in enumerate(g):
        blocks.setdefault(r["date"][:7], []).append(i)
    hits = 0
    for _ in range(n_iter):
        new = fl[:]
        for idx in blocks.values():
            vals = [fl[i] for i in idx]
            rng.shuffle(vals)
            for i, v in zip(idx, vals):
                new[i] = v
        if stat(new) >= obs:
            hits += 1
    return (hits + 1) / (n_iter + 1)


rows, med = load_tiktok()
org = [dict(r, t=strip_tags(r["title"]), x=r["x_era"]) for r in rows if r["cls"] == "organic"]
print(f"== 1. TikTok organic, n={len(org)}; x = views / era organic median (A {fmt(med['A'])}, B {fmt(med['B'])}, C {fmt(med['C'])})")
table("Caption-opening patterns (all eras):", org, PATTERNS)

print("Same patterns inside each era (n, median x, share of posts >=10x):")
for name, fn in PATTERNS:
    cells = []
    for e in "ABC":
        a = [r for r in org if r["era"] == e and fn(r["t"])]
        cells.append(f"{e}: n={len(a):3d} med {median(r['x'] for r in a):5.2f} hit {sum(r['x']>=10 for r in a)/len(a)*100 if a else 0:3.0f}%" if a else f"{e}: n=  0")
    print(f"  {name:38s} " + " | ".join(cells))
print()

print("== 2. Topic bucket (ordered keyword rules on the caption opening)")
buckets = sorted({topic(r["t"]) for r in org})
table("", org, [(b, (lambda bb: (lambda t: topic(t) == bb))(b)) for b in buckets])
print("Topic bucket by era (n / median x):")
for b in buckets:
    print(f"  {b:28s} " + " | ".join(f"{e}: n={len([r for r in org if r['era']==e and topic(r['t'])==b]):3d} med {median(r['x'] for r in org if r['era']==e and topic(r['t'])==b):5.2f}" for e in "ABC"))
print()

print("== 3. H1 proxy inside the 'This/These' template: object word vs no object word")
this = [r for r in org if re.match(r"(this|these)\b", r["t"])]
for lab, g in (("object word", [r for r in this if re.search(OBJECT, r["t"])]), ("no object word", [r for r in this if not re.search(OBJECT, r["t"])])):
    print(f"  {lab:16s} n={len(g):3d} median x {median(r['x'] for r in g):5.2f}  >=10x {sum(r['x']>=10 for r in g)/len(g)*100:3.0f}%  median share {median(r['share_rate'] for r in g):.2f}%")
a = [math.log10(r["x"]) for r in this if re.search(OBJECT, r["t"])]
b = [math.log10(r["x"]) for r in this if not re.search(OBJECT, r["t"])]
print(f"  permutation p = {perm_p(a, b):.3f}")
print()

print("  Object word vs rest inside each era, all organic captions:")
for e in "ABC":
    a = [r for r in org if r["era"] == e and re.search(OBJECT, r["t"])]
    b = [r for r in org if r["era"] == e and not re.search(OBJECT, r["t"])]
    print(f"    era {e}: object n={len(a):3d} median x {median(r['x'] for r in a):5.2f} >=10x {sum(r['x']>=10 for r in a)/len(a)*100:3.0f}% | rest n={len(b):3d} median x {median(r['x'] for r in b):5.2f}"
          f" >=10x {sum(r['x']>=10 for r in b)/len(b)*100:3.0f}% | p = {perm_p([math.log10(r['x']) for r in a], [math.log10(r['x']) for r in b]):.3f}")
for e in "BC":
    g = [r for r in org if r["era"] == e]
    print(f"    era {e}, labels shuffled inside each month: p = {blocked_p(g, lambda r: re.search(OBJECT, r['t'])):.4f}")
tc = [r for r in org if PATTERNS[3][1](r["t"])]
print(f"  'This <company|guy|...>' captions: {len(tc)}; without an object word: {sum(1 for r in tc if not re.search(OBJECT, r['t']))}")
print("  Dissected hits and the object proxy: " + "; ".join(f"{i} {'match' if re.search(OBJECT, r['t']) else 'no match'}" for i in
      ("7243957380323478830", "7259928144126283050", "7428977458147249450", "7420442236481047850", "7513943703199681823", "7262156987398409514", "7676104609177423134")
      for r in org if r["id"] == i))
print("  Era split of patterns with a pooled effect that may be a time effect:")
for name in ("question mark", "first person (I/my/we)", "creator/tool words"):
    fn = dict(PATTERNS)[name]
    print(f"    {name:24s} " + " | ".join(
        f"{e}: n={len([r for r in org if r['era']==e and fn(r['t'])]):3d} med {median(r['x'] for r in org if r['era']==e and fn(r['t'])):5.2f}"
        f" hits {sum(r['x']>=10 for r in org if r['era']==e and fn(r['t']))}" for e in "ABC"))
qm = [r for r in org if "?" in r["t"]]
print(f"    question-mark captions at >=10x: {sum(r['x']>=10 for r in qm)} of {len(qm)} ({sum(r['x']>=10 for r in qm)/len(qm)*100:.0f}%);"
      f" other captions: {sum(r['x']>=10 for r in org if '?' not in r['t'])} of {len(org)-len(qm)} ({sum(r['x']>=10 for r in org if '?' not in r['t'])/(len(org)-len(qm))*100:.0f}%)")
miss = sorted([r for r in org if r["x"] >= 50 and not re.search(OBJECT, r["t"])], key=lambda r: -r["x"])
print(f"  Counterexamples: {len(miss)} posts at >=50x with no object word, e.g. " + "; ".join(f"{r['id']} {r['x']:.0f}x '{r['t'][:34]}'" for r in miss[:5]))
flop = [r for r in org if r["x"] < 1 and re.search(OBJECT, r["t"])]
print(f"  Object word but below the era median: {len(flop)} of {len([r for r in org if re.search(OBJECT, r['t'])])}")
print()

print("== 4. H6: every organic caption that names a celebrity (x era median, share rate, money word?)")
cel = sorted([r for r in org if re.search(CELEB, r["t"])], key=lambda r: -r["x"])
for r in cel:
    money = "money" if re.search(r"\$|billion|million|business|contract|paid|sold|money|store|made the|fortune|rights", r["t"]) else "-"
    print(f"  {r['x']:7.1f}x {r['share_rate']:5.2f}% {r['date']} {r['id']} {money:5s} {r['t'][:58]}")
m1 = [r for r in cel if re.search(r"\$|billion|million|business|contract|paid|sold|money|store|made the|fortune|rights", r["t"])]
m0 = [r for r in cel if r not in m1]
print(f"  celebrity + money word: n={len(m1)} median x {median(r['x'] for r in m1):.2f}, >=10x {sum(r['x']>=10 for r in m1)}/{len(m1)}")
print(f"  celebrity, no money word: n={len(m0)} median x {median(r['x'] for r in m0):.2f}, >=10x {sum(r['x']>=10 for r in m0)}/{len(m0)}")
print(f"  permutation p (money word vs none) = {perm_p([math.log10(r['x']) for r in m1], [math.log10(r['x']) for r in m0]):.3f}")
print()

print("== 5. Duration (TikTok organic)")
bk = [(0, 30), (30, 45), (45, 60), (60, 75), (75, 90), (90, 999)]
for lo, hi in bk:
    g = [r for r in org if r["dur"] is not None and lo <= r["dur"] < hi]
    if g:
        print(f"  {lo:3d}-{hi if hi<999 else '+':>3} s  n={len(g):3d}  median x {median(r['x'] for r in g):5.2f}  >=10x {sum(r['x']>=10 for r in g)/len(g)*100:3.0f}%  median share {median(r['share_rate'] for r in g):.2f}%")
d = [r for r in org if r["dur"]]
print(f"  Pearson r(duration, log10 views) = {pearson([r['dur'] for r in d], [math.log10(r['views']) for r in d]):+.2f};"
      f" Spearman(duration, x_era) = {spearman([r['dur'] for r in d], [r['x'] for r in d]):+.2f}")
for e in "ABC":
    g = [r for r in d if r["era"] == e]
    print(f"    era {e}: Spearman {spearman([r['dur'] for r in g], [r['x'] for r in g]):+.2f} (n={len(g)}), median duration {median(r['dur'] for r in g):.0f} s")
d45 = [r for r in d if r["dur"] >= 45]
print(f"  Posts of 45 s or longer only: Spearman(duration, x_era) = {spearman([r['dur'] for r in d45], [r['x'] for r in d45]):+.3f} (n={len(d45)})")
for lo, hi in ((0, 30), (30, 45)):
    g = [r for r in d if lo <= r["dur"] < hi]
    k = sum(r["x"] >= 10 for r in g)
    ub = 1 - 0.05 ** (1 / len(g)) if k == 0 else float("nan")
    print(f"  {lo}-{hi} s: {k} of {len(g)} at >=10x" + (f"; with 0 hits the one-sided 95% upper bound on the hit rate is {ub*100:.0f}%" if k == 0 else ""))
hits = [r for r in d if r["x"] >= 10]
qs = sorted(r["dur"] for r in hits)
print(f"  Posts >=10x (n={len(hits)}): duration 10th-90th percentile {qs[int(len(qs)*0.1)]:.0f}-{qs[int(len(qs)*0.9)]:.0f} s, median {median(qs):.0f} s")
print()

print("== 6. Response rates vs views (TikTok organic, Pearson r with log10 views / Spearman with x_era / Spearman with raw views)")
for k in ("share_rate", "like_rate", "comment_rate"):
    print(f"  {k:13s} r = {pearson([r[k] for r in org], [math.log10(r['views']) for r in org]):+.2f}   rho(x_era) = {spearman([r[k] for r in org], [r['x'] for r in org]):+.2f}"
          f"   rho(raw views) = {spearman([r[k] for r in org], [r['views'] for r in org]):+.2f}")
for e in "ABC":
    g = [r for r in org if r["era"] == e]
    print(f"    era {e}: rho(share rate, views) = {spearman([r['share_rate'] for r in g], [r['views'] for r in g]):+.2f} (n={len(g)})")
wb = [dict(r, x=r["x_era"]) for r in rows if r["cls"] in ("organic", "boosted")]
print(f"  Sensitivity, likely-boosted posts kept in (n={len(wb)}): rho(share rate, x_era) = {spearman([r['share_rate'] for r in wb], [r['x'] for r in wb]):+.2f}."
      " The boosted class is defined by a low share rate, so this drop is partly built in.")
smed = median(r["share_rate"] for r in org)
lo = [r for r in org if r["x"] >= 10 and r["share_rate"] < smed]
print(f"  Posts >=10x with share rate below the organic median {smed:.2f}%: {len(lo)} of {len(hits)} "
      f"(largest: {', '.join(r['id']+' '+fmt(r['views'])+' '+format(r['share_rate'],'.2f')+'%' for r in sorted(lo, key=lambda r: -r['views'])[:4])})")
hi = [r for r in org if r["share_rate"] >= 1.0]
print(f"  Posts with share rate >=1.0%: n={len(hi)}, median x {median(r['x'] for r in hi):.2f}, >=10x {sum(r['x']>=10 for r in hi)/len(hi)*100:.0f}%; "
      f"share rate <0.3%: n={len([r for r in org if r['share_rate']<0.3])}, median x {median(r['x'] for r in org if r['share_rate']<0.3):.2f}, "
      f">=10x {sum(r['x']>=10 for r in org if r['share_rate']<0.3)/len([r for r in org if r['share_rate']<0.3])*100:.0f}%")
print()

print("== 7. Replication on other platforms (views only; x = views / catalogue median of the tested rows)")
ig = load_csv("instagram.csv")
unflag = {"CxOAS47rBlI", "DKZo_4ggAwh", "DN5ntqqABGS", "C67C48WyDLW"}
igo = [r for r in ig if "[PAID PARTNERSHIP" not in r["hook_or_caption"] and r["id"] not in unflag and num(r["views"])]
m = median(num(r["views"]) for r in igo)
igo = [dict(t=r["hook_or_caption"].lower(), x=num(r["views"]) / m, id=r["id"]) for r in igo]
table(f"@kallaway Instagram, non-paid n={len(igo)} (median {fmt(m)}; first line of the reel, not the caption):", igo, PATTERNS, share=False)
ys = [r for r in load_csv("yt-shorts-ranked.csv") if num(r["views"])]
m = median(num(r["views"]) for r in ys)
ys = [dict(t=strip_tags(r["title"]), x=num(r["views"]) / m) for r in ys]
table(f"YouTube Shorts n={len(ys)} (median {fmt(m)}; paid posts not removed):", ys, PATTERNS, share=False)
print()
print(f"== 8. Test family: this script ran {PERM_TESTS[0]} finite permutation tests. Bonferroni level for 0.05: {0.05/PERM_TESTS[0]:.5f}."
      " The word lists were written after reading the top posts, so all of these are exploratory.")

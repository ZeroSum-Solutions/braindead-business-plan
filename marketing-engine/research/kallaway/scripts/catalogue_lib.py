"""Shared loaders for the Kallaway catalogue tests. Stdlib only. Reads accounts/*.csv, writes nothing.

Classes follow findings/FRAMEWORK.md section 1.1:
  boosted   = views >= 300k AND engagement < 3% AND share rate < 0.1%
  sponsored = not boosted AND caption has #ad, partner, sponsor or an @mention
  organic   = everything else
  young     = posted fewer than 14 days before the catalogue date (FRAMEWORK lines 66 and 269: not
              ranked). Young posts are left out of the organic set and of every era median.
"boosted" is an inference from the rates ("likely boosted"), not a disclosed label.
Eras follow section 1.2: A 2022-09..2023-12, B 2024-01..2025-12, C 2026-01.. .
"""
import csv, datetime, math, os, random, re, statistics

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ACC = os.path.join(ROOT, "accounts")
CATALOGUE_DATE = "2026-11-29"
MIN_AGE_DAYS = 14
PERM_TESTS = [0]  # finite permutation tests run by the importing script
SPONSOR_RE = re.compile(r"#ad\b|partner|sponsor|@\w", re.I)


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def era_of(date):
    y = int(date[:4])
    return "A" if y <= 2023 else ("B" if y <= 2025 else "C")


def load_tiktok():
    rows = []
    with open(os.path.join(ACC, "tiktok-ranked.csv"), newline="") as f:
        for r in csv.DictReader(f):
            v = num(r["views"]) or 0.0
            likes, com, sh = (num(r["likes"]) or 0.0, num(r["comments"]) or 0.0, num(r["shares"]) or 0.0)
            eng = (likes + com + sh) / v * 100 if v else 0.0
            share = sh / v * 100 if v else 0.0
            if v >= 300000 and eng < 3 and share < 0.1:
                cls = "boosted"
            elif SPONSOR_RE.search(r["title"]):
                cls = "sponsored"
            else:
                cls = "organic"
            age = (datetime.date.fromisoformat(CATALOGUE_DATE) - datetime.date.fromisoformat(r["date"])).days
            raw_cls = cls
            if age < MIN_AGE_DAYS:
                cls = "young"
            rows.append(dict(id=r["id"], views=v, likes=likes, comments=com, shares=sh, eng=eng,
                             share_rate=share, like_rate=likes / v * 100 if v else 0.0,
                             comment_rate=com / v * 100 if v else 0.0, date=r["date"],
                             dur=num(r["dur"]), title=r["title"], cls=cls, era=era_of(r["date"]),
                             x_all_median=num(r["x_median"]), age_days=age, raw_cls=raw_cls))
    org = [r for r in rows if r["cls"] == "organic"]
    med = {e: statistics.median(r["views"] for r in org if r["era"] == e) for e in "ABC"}
    for r in rows:
        r["x_era"] = r["views"] / med[r["era"]]
    return rows, med


def load_csv(name):
    with open(os.path.join(ACC, name), newline="") as f:
        return list(csv.DictReader(f))


def strip_tags(title):
    """Caption text without hashtags; lower case."""
    return re.sub(r"#\S+", "", title).strip().lower()


def median(xs):
    xs = list(xs)
    return statistics.median(xs) if xs else float("nan")


def pearson(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    sy = math.sqrt(sum((y - my) ** 2 for y in ys))
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / (sx * sy) if sx and sy else float("nan")


def spearman(xs, ys):
    def rank(v):
        order = sorted(range(len(v)), key=lambda i: v[i])
        r = [0.0] * len(v)
        i = 0
        while i < len(order):
            j = i
            while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]:
                j += 1
            for k in range(i, j + 1):
                r[order[k]] = (i + j) / 2 + 1
            i = j + 1
        return r
    return pearson(rank(xs), rank(ys))


def perm_p(in_vals, out_vals, n_iter=5000, seed=7):
    """Two-sided permutation p for the difference of medians of log10 values."""
    if len(in_vals) < 3 or len(out_vals) < 3:
        return float("nan")
    PERM_TESTS[0] += 1
    rng = random.Random(seed)
    obs = abs(statistics.median(in_vals) - statistics.median(out_vals))
    pool = list(in_vals) + list(out_vals)
    k = len(in_vals)
    hits = 0
    for _ in range(n_iter):
        rng.shuffle(pool)
        if abs(statistics.median(pool[:k]) - statistics.median(pool[k:])) >= obs:
            hits += 1
    return (hits + 1) / (n_iter + 1)


def fmt(v):
    if v != v:
        return "n/a"
    if v >= 1e6:
        return f"{v/1e6:.1f}M"
    if v >= 1e3:
        return f"{v/1e3:.1f}k"
    return f"{v:.0f}"

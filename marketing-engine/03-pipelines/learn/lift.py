"""Lift normalisation (SPEC 5 step 2).

    lift = the post's metric at age T / median of the same metric at age T over the trailing 10 comparable posts

Comparable: same platform, same format, same duration band, published earlier, with a clean read (not missed,
not disputed, not unavailable) in the same window. Fewer than MIN_BASELINE comparable posts: the lift is
"unavailable", never a number made from one or two posts.

Winner: lift >= 1.5 on 3-second hold or average watch time. Loser: lift <= 0.6. A post that is a winner on
one metric and a loser on the other is "mixed" and is listed on its own.
"""
from __future__ import annotations

import statistics

from measure.definitions import LIFT_METRICS

TRAILING = 10
MIN_BASELINE = 3
WIN_AT = 1.5
LOSE_AT = 0.6


def _c(name: str, ok: bool, detail: str, **extra) -> dict:
    return {"name": name, "ok": bool(ok), "detail": detail, **extra}


def baseline(values: list[float]) -> tuple[float | None, int]:
    """Median of the trailing TRAILING values (oldest first in, newest last)."""
    tail = values[-TRAILING:]
    return (statistics.median(tail), len(tail)) if tail else (None, 0)


def lift_value(value: float, prior_values: list[float]) -> dict:
    base, n = baseline(prior_values)
    if n < MIN_BASELINE:
        return {"status": "unavailable", "reason": f"only {n} comparable earlier posts with a clean read; needs {MIN_BASELINE}",
                "value": value, "baseline": base, "n": n, "lift": None}
    if not base or base <= 0:
        return {"status": "unavailable", "reason": "the baseline median is zero", "value": value, "baseline": base, "n": n, "lift": None}
    return {"status": "ok", "reason": None, "value": value, "baseline": base, "n": n, "lift": value / base}


def lift_for(post, others: list, window: str, metric: str) -> dict:
    """Lift of one JPost at a window. `others` are all joined posts; this picks the comparable earlier ones."""
    v, st, why = post.metric(window, metric)
    if st != "ok":
        return {"status": "unavailable" if st == "unavailable" else st, "reason": why, "value": None, "baseline": None, "n": 0, "lift": None}
    prior = sorted((o for o in others if o.id != post.id and o.dt < post.dt and o.platform == post.platform
                    and o.format == post.format and o.band == post.band and post.format and post.band),
                   key=lambda o: (o.dt, o.id))           # by UTC time: a text sort mis-orders mixed offsets
    vals, ids = [], []
    for o in prior:
        ov, ost, _ = o.metric(window, metric)
        if ost == "ok":
            vals.append(ov)
            ids.append(o.id)
    r = lift_value(v, vals)
    r["baseline_posts"] = ids[-TRAILING:]
    return r


def classify(lifts: dict[str, dict]) -> str:
    """winner | loser | mixed | none | unavailable from the per-metric lift results."""
    got = [d["lift"] for d in lifts.values() if d.get("lift") is not None]
    if not got:
        return "unavailable"
    win = any(x >= WIN_AT for x in got)
    lose = any(x <= LOSE_AT for x in got)
    return "mixed" if win and lose else "winner" if win else "loser" if lose else "none"


def lifts_for_all(posts: list, window: str) -> dict[str, dict]:
    out = {}
    for p in posts:
        per = {m: lift_for(p, posts, window, m) for m in LIFT_METRICS}
        out[p.id] = {"metrics": per, "class": classify(per)}
    return out


def seeded_check() -> dict:
    """Lift on a seeded set equals a hand calculation (H1).

    Hand calculation. Twelve earlier comparable posts, oldest to newest, hold:
        0.90 0.10 0.30 0.35 0.40 0.45 0.50 0.55 0.60 0.65 0.70 0.25
    Only the newest ten count: 0.30 0.35 0.40 0.45 0.50 0.55 0.60 0.65 0.70 0.25.
    Sorted: 0.25 0.30 0.35 0.40 0.45 0.50 0.55 0.60 0.65 0.70. Ten values: the median is (0.45 + 0.50) / 2 = 0.475.
    A new post with hold 0.57 has lift 0.57 / 0.475 = 1.2. A post with hold 0.76 has lift 1.6 (a winner);
    a post with hold 0.28 has lift 0.28 / 0.475 = 0.5895... (a loser). Two earlier posts give no lift at all.
    """
    prior = [0.90, 0.10, 0.30, 0.35, 0.40, 0.45, 0.50, 0.55, 0.60, 0.65, 0.70, 0.25]
    hand = {"median": 0.475, "lift_0.57": 1.2, "lift_0.76": 1.6, "lift_0.28": 0.28 / 0.475}
    got = {"median": lift_value(0.57, prior)["baseline"], "lift_0.57": lift_value(0.57, prior)["lift"],
           "lift_0.76": lift_value(0.76, prior)["lift"], "lift_0.28": lift_value(0.28, prior)["lift"]}
    ok = all(abs(got[k] - hand[k]) < 1e-9 for k in hand)
    few = lift_value(0.5, [0.4, 0.5])
    ok = ok and few["lift"] is None and few["status"] == "unavailable"
    return _c("lift normalisation equals a hand calculation on a seeded set", ok,
              f"median {got['median']:.4f} (hand 0.4750); lifts {got['lift_0.57']:.4f}, {got['lift_0.76']:.4f}, {got['lift_0.28']:.4f} "
              f"(hand 1.2000, 1.6000, {hand['lift_0.28']:.4f}); two comparable posts give: {few['status']}",
              got=got, hand=hand)

"""Judge calibration (SPEC 5 step 4): Spearman rank correlation of the judge panel's mean score against lift.

Below MIN_POSTS posts that hold both a judge score and a lift the panel is "not tuned": nothing about the judges,
their thresholds or their weights changes. At or above it the correlation is reported and a change is only
proposed; a person decides.
"""
from __future__ import annotations

import math

MIN_POSTS = 30


def ranks(xs: list[float]) -> list[float]:
    """Average ranks (1-based); ties share the mean of the ranks they span."""
    order = sorted(range(len(xs)), key=lambda i: xs[i])
    out = [0.0] * len(xs)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        for k in range(i, j + 1):
            out[order[k]] = (i + j) / 2 + 1
        i = j + 1
    return out


def spearman(xs: list[float], ys: list[float]) -> float | None:
    if len(xs) != len(ys) or len(xs) < 3:
        return None
    rx, ry = ranks(xs), ranks(ys)
    mx, my = sum(rx) / len(rx), sum(ry) / len(ry)
    cov = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    vx, vy = sum((a - mx) ** 2 for a in rx), sum((b - my) ** 2 for b in ry)
    if vx == 0 or vy == 0:
        return None
    return cov / math.sqrt(vx * vy)


def _subject_keys(p) -> list:
    return [p.id, (p.spec or {}).get("id"), p.post.get("script_id"), p.post.get("render_id")]


def judge_scores(store, posts: list, *, rehearsal: bool, judge: str | None = None) -> dict[str, float]:
    """post id -> mean of the mean scores for that post (or its spec, script or render).

    With `judge` set, only that judge's rows count: a panel mean hides a judge that disagrees with the others.
    """
    by_subject: dict[str, list[float]] = {}
    for j in store.current("judgements", rehearsal=rehearsal):
        if j.get("mean") is not None and j.get("subject_id") and (judge is None or j.get("judge") == judge):
            by_subject.setdefault(j["subject_id"], []).append(float(j["mean"]))
    out = {}
    for p in posts:
        vals = [v for k in _subject_keys(p) if k for v in by_subject.get(k, [])]
        if vals:
            out[p.id] = sum(vals) / len(vals)
    return out


def judge_names(store, *, rehearsal: bool) -> list[str]:
    return sorted({j["judge"] for j in store.current("judgements", rehearsal=rehearsal) if j.get("judge") and j.get("mean") is not None})


def _pairs(posts, lifts, scores, metric):
    out = []
    for p in posts:
        lf = (lifts.get(p.id, {}).get("metrics", {}).get(metric) or {}).get("lift")
        if p.id in scores and lf is not None:
            out.append((scores[p.id], lf))
    return out


def status(store, posts: list, lifts: dict, *, rehearsal: bool, metric: str = "three_sec_hold") -> dict:
    """Panel calibration plus one Spearman per judge, each over its own eligible posts.

    The "not tuned" rule applies to each count separately: a judge with fewer than MIN_POSTS eligible posts reports
    its count and no correlation, whatever the panel total is.
    """
    pairs = _pairs(posts, lifts, judge_scores(store, posts, rehearsal=rehearsal), metric)
    n = len(pairs)
    rho = spearman([a for a, _ in pairs], [b for _, b in pairs]) if n >= MIN_POSTS else None
    by_judge = {}
    for name in judge_names(store, rehearsal=rehearsal):
        jp = _pairs(posts, lifts, judge_scores(store, posts, rehearsal=rehearsal, judge=name), metric)
        jn = len(jp)
        jr = spearman([a for a, _ in jp], [b for _, b in jp]) if jn >= MIN_POSTS else None
        by_judge[name] = {"n_pairs": jn, "needed": MIN_POSTS, "rho": jr, "tuned": jr is not None,
                          "line": (f"{name}: not tuned, {jn} of {MIN_POSTS} needed posts have this judge's score and a lift" if jn < MIN_POSTS else
                                   (f"{name}: Spearman rho {jr:.2f} over {jn} posts" if jr is not None else f"{name}: {jn} posts, correlation undefined"))}
    if n < MIN_POSTS:
        line = (f"not tuned: {n} of {MIN_POSTS} needed posts have both a judge score and a lift ({len(posts)} posts exist). "
                f"No judge threshold or weight was changed.")
    else:
        line = (f"calibration over {n} posts: Spearman rho {rho:.2f} between judge mean and {metric} lift. "
                f"A change to the judges is proposed, not applied.") if rho is not None else \
               f"{n} posts, but the correlation is undefined (no spread in one series). Not tuned."
    return {"n_pairs": n, "needed": MIN_POSTS, "tuned": n >= MIN_POSTS and rho is not None, "rho": rho, "line": line,
            "posts": len(posts), "by_judge": by_judge}

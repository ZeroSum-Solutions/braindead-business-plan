"""One experiment per Monday review, with a stop rule (SPEC 5). Organic posts: the comparison is a pointer, not a proof."""
from __future__ import annotations

import statistics
from datetime import timedelta

from measure.windows import parse_ts, valid_ts

from _lib.data import Store

# Spec fields a person can change on purpose, in the order the experiment prefers them.
VARIABLES = ("ending_type", "first_frame_type", "hook_type", "caption_style", "template")
# The metric each variable is judged on: the one the variable acts on first. A first frame or hook decides the 3-second
# hold; an ending or caption shows in how long people keep watching. Nothing else (no sales figure) can be read from organic posts.
METRIC_FOR = {"first_frame_type": "three_sec_hold", "hook_type": "three_sec_hold", "template": "three_sec_hold",
              "ending_type": "avg_watch_s", "caption_style": "avg_watch_s"}
METRIC_LABEL = {"three_sec_hold": "3-second-hold lift", "avg_watch_s": "average-watch lift"}
ARM_POSTS = 6
RUN_DAYS = 42
EARLY_STOP_POSTS = 3
MIN_GAP = 0.3
LOSE_AT = 0.6


def design(contrasts: list[dict], now, *, week: str, fallback_note: str | None = None) -> dict:
    """contrasts: [{"field", "winner", "loser", "n_winner", "n_loser"}]. Returns the experiment as a plain dict."""
    pick = None
    for f in VARIABLES:
        pick = next((c for c in contrasts if c["field"] == f), None)
        if pick:
            break
    if pick:
        var, a, b = pick["field"], pick["winner"], pick["loser"]
        basis = (f"every winner this week shows {var}={a} ({pick['n_winner']} posts) and every loser shows {var}={b} "
                 f"({pick['n_loser']} posts)")
    else:                                           # no clean contrast yet: test the one field that is a script-level enum
        var, a, b = "ending_type", "stakes", "question"
        basis = fallback_note or "no field separates winners from losers yet, so the test starts on the script ending, which the week plan already varies"
    metric = METRIC_FOR[var]
    label = METRIC_LABEL[metric]
    end = (now + timedelta(days=RUN_DAYS)).date().isoformat()
    stop = (f"Post {ARM_POSTS} per arm ({2 * ARM_POSTS} posts), one arm per slot, alternating, every other spec field held the same. "
            f"Stop at the first of: {2 * ARM_POSTS} posts read at 7d; {end}; "
            f"an arm whose first {EARLY_STOP_POSTS} posts all have lift at or below {LOSE_AT} (drop that arm). "
            f"Judge on {label} only (posts on a platform that gives no {metric.replace('_', ' ')} read are left out of the count and not replaced by another metric). "
            f"Call a winner only if its median 7d {label} is at least {MIN_GAP} higher AND it beats its paired post in at least {ARM_POSTS - 1} of {ARM_POSTS} pairs; "
            f"otherwise record 'no difference' and end it.")
    hyp = (f"Posts with {var}={a} get a higher {label} than posts with {var}={b}, "
           f"all else equal. Basis: {basis}. Organic posts, small numbers: a pointer, not proof of cause.")
    return {"variable": var, "arm_a": a, "arm_b": b, "hypothesis": hyp, "stop_rule": stop, "status": "proposed",
            "week": week, "ends_by": end, "basis": basis, "metric": metric}


def record(store: Store, exp: dict, *, rehearsal: bool, source_url: str, rights_note: str) -> dict:
    """Write the proposal. The key holds a hash of the wording, so a changed proposal in the same week is a new row that
    supersedes the earlier undecided one (an append-only store keeps the old row). A week whose experiment a person has
    already decided is left alone: nothing is proposed over a decision."""
    from _lib import hashing
    if exp.get("existing"):                       # a registered experiment is already running: nothing new is proposed over it
        return {"id": exp["id"]}
    week_rows = [r for r in store.current("experiments", rehearsal=rehearsal) if r.get("week") == exp["week"]]
    decided = [r for r in week_rows if r.get("status") != "proposed"]
    if decided:
        return decided[-1]
    row = {"variable": exp["variable"], "hypothesis": exp["hypothesis"], "stop_rule": exp["stop_rule"], "status": "proposed",
           "week": exp["week"], "source_url": source_url, "rights_note": rights_note,
           "data": {"arm_a": exp["arm_a"], "arm_b": exp["arm_b"], "ends_by": exp["ends_by"], "basis": exp["basis"], "metric": exp["metric"],
                    "proposed_by": "analyst-v1.0.0", "decision": "a person starts or drops it"}}
    sha = hashing.sha256_json({"h": exp["hypothesis"], "s": exp["stop_rule"]})[:12]
    key = f"exp:{exp['week']}:{exp['variable']}:{exp['arm_a']}:{exp['arm_b']}:{sha}"
    if week_rows and store.find_idem("experiments", key, rehearsal=rehearsal) is None:
        row["supersedes"] = week_rows[-1]["id"]
    return store.append("experiments", row, rehearsal=rehearsal, idempotency_key=key).row


# ---- registered experiments: progress against the stop rule ------------------------------------------------------
def running(store: Store, *, rehearsal: bool) -> list[dict]:
    """Experiments a person has started and not stopped. A new one is not proposed while one runs."""
    return [r for r in store.current("experiments", rehearsal=rehearsal) if r.get("status") == "running"]


def as_facts(row: dict) -> dict:
    d = row.get("data") or {}
    return {"existing": True, "id": row["id"], "variable": row["variable"], "arm_a": d.get("arm_a"), "arm_b": d.get("arm_b"),
            "hypothesis": row.get("hypothesis") or "", "stop_rule": row.get("stop_rule") or "", "status": row["status"], "week": row.get("week"),
            "ends_by": d.get("ends_by"), "basis": d.get("basis") or "", "metric": d.get("metric") or METRIC_FOR.get(row["variable"], "three_sec_hold")}


def progress(row: dict, posts: list, lifts: dict, now) -> dict:
    """Where one registered experiment stands against its own stop rule, computed from the posts' lifts."""
    d = row.get("data") or {}
    var, a, b = row["variable"], d.get("arm_a"), d.get("arm_b")
    if row.get("status") == "proposed":
        return {"id": row["id"], "variable": var, "arm_a": a, "arm_b": b, "status": "proposed", "week": row.get("week"), "n_a": 0, "n_b": 0,
                "stop_met": False, "stops": [], "result": None,
                "line": f"Experiment {row['id']} ({var}: {a} against {b}) was proposed for week {row.get('week')} and no person has started it. Nothing is counted against its stop rule."}
    metric = d.get("metric") or METRIC_FOR.get(var, "three_sec_hold")
    started = parse_ts(row["started_at"]) if valid_ts(row.get("started_at")) else None
    arms: dict[str, list[float]] = {a: [], b: []}
    for p in sorted(posts, key=lambda p: (p.dt, p.id)):
        if started and p.dt < started:
            continue
        tok = p.tokens().get(var)
        lf = ((lifts.get(p.id) or {}).get("metrics", {}).get(metric) or {}).get("lift")
        if tok in arms and lf is not None:
            arms[tok].append(lf)
    na, nb = len(arms[a]), len(arms[b])
    ends = d.get("ends_by")
    stops = []
    if min(na, nb) >= ARM_POSTS:
        stops.append(f"{ARM_POSTS} posts per arm read at 7d")
    if ends and now.date().isoformat() >= ends:
        stops.append(f"end date {ends} reached")
    dropped = [arm for arm, v in arms.items() if len(v) >= EARLY_STOP_POSTS and all(x <= LOSE_AT for x in v[:EARLY_STOP_POSTS])]
    for arm in dropped:
        stops.append(f"arm {arm} dropped (first {EARLY_STOP_POSTS} posts all at lift {LOSE_AT} or below)")
    result = None
    if stops and row.get("status") == "running":
        ma = statistics.median(arms[a][:ARM_POSTS]) if arms[a] else None
        mb = statistics.median(arms[b][:ARM_POSTS]) if arms[b] else None
        pairs = list(zip(arms[a][:ARM_POSTS], arms[b][:ARM_POSTS]))
        if ma is None or mb is None or not pairs:
            result = "no difference: an arm has no read"
        else:
            lead, trail = (a, b) if ma >= mb else (b, a)
            wins = sum(1 for x, y in pairs if (x > y if lead == a else y > x))
            result = (f"{lead} wins: median lift {max(ma, mb):.2f} against {min(ma, mb):.2f}, ahead in {wins} of {len(pairs)} pairs"
                      if abs(ma - mb) >= MIN_GAP and wins >= ARM_POSTS - 1 else
                      f"no difference: median lift {ma:.2f} against {mb:.2f}, the first arm ahead in {sum(1 for x, y in pairs if x > y)} of {len(pairs)} pairs")
    line = (f"Experiment {row['id']} ({var}: {a} against {b}), status {row.get('status')}: {na} of {ARM_POSTS} posts read in arm {a}, {nb} of {ARM_POSTS} in arm {b}. "
            + (("Stop rule met: " + "; ".join(stops) + ". Result: " + (result or "a person records it") + ". A person ends it and records the result.") if stops else "Stop rule not met yet."))
    return {"id": row["id"], "variable": var, "arm_a": a, "arm_b": b, "status": row.get("status"), "week": row.get("week"), "n_a": na, "n_b": nb,
            "stop_met": bool(stops), "stops": stops, "result": result, "line": line}


def progress_all(store: Store, posts: list, lifts: dict, now, *, week: str, rehearsal: bool) -> list[dict]:
    """Every experiment row from an earlier week, and every started one: a stop rule is checked, not just written down."""
    out = []
    for r in store.current("experiments", rehearsal=rehearsal):
        if r.get("status") in ("running", "stopped", "done") or r.get("week") != week:
            out.append(progress(r, posts, lifts, now))
    return out

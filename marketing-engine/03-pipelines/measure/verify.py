"""H1 checks: the measure pipeline's own proof. `engine verify H1` (P13) imports `run_h1`.

Every check recomputes from the stored rows. Nothing here trusts a flag the importer wrote, except where a
flag is the thing being checked (the `disputed` mark must be on both rows of a conflict).
"""
from __future__ import annotations

from datetime import datetime, timezone

from _lib.data import Store

from . import fixtures
from .definitions import METRIC_NAMES, METRICS, WINDOWS
from .store import is_missed, tier
from .windows import age_hours, classify, closed_windows, parse_ts

MIN_POSTS = 10


def _posts(store: Store, rehearsal: bool) -> list[dict]:
    """Rows the checks look at. In the live store a fixture-marked row is not live data: `check_no_fixture_in_live` reports it."""
    return store.current("posts", rehearsal=True) if rehearsal else fixtures.live_posts(store)


def _metrics(store: Store, rehearsal: bool) -> list[dict]:
    return store.current("metrics", rehearsal=True) if rehearsal else fixtures.live_metrics(store)


def _c(name: str, ok: bool, detail: str, **extra) -> dict:
    return {"name": name, "ok": bool(ok), "detail": detail, **extra}


def check_joins(store: Store, rehearsal: bool) -> dict:
    """Every post joins to a spec and its script; every metric row joins to a post. An orphan fails."""
    posts = _posts(store, rehearsal)
    specs = store.current("specs", rehearsal=rehearsal)
    scripts = {s["id"] for s in store.current("scripts", rehearsal=rehearsal)}
    if rehearsal is False:
        scripts |= {s["id"] for s in store.current("scripts", rehearsal=False)}
    spec_by_post = {s.get("post_id"): s for s in specs if s.get("post_id")}
    pids = {p["id"] for p in posts}
    bad = []
    for p in posts:
        sp = spec_by_post.get(p["id"])
        if sp is None:
            bad.append(f"post {p['id']} has no spec (orphan post)")
        elif not sp.get("script_id") or sp["script_id"] not in scripts:
            bad.append(f"post {p['id']}: its spec {sp['id']} names no known script")
        elif p.get("script_id") and p["script_id"] != sp["script_id"]:
            bad.append(f"post {p['id']}: post.script_id and spec.script_id disagree")
    for m in _metrics(store, rehearsal):
        if m["post_id"] not in pids:
            bad.append(f"metrics row {m['id']} names post {m['post_id']}, which does not exist (orphan metric)")
    return _c("posts join to their spec and script; no orphan post or metric", not bad,
              f"{len(posts)} posts, {len(specs)} specs; " + ("every post joins" if not bad else "; ".join(bad[:5])),
              problems=bad)


def check_coverage(store: Store, rehearsal: bool, min_posts: int = MIN_POSTS, *, demo: bool | None = None) -> dict:
    """The replay must hold `min_posts` posts with three snapshots. A live store reports its count and is not held to the replay size."""
    demo = rehearsal if demo is None else demo
    full = set()
    by: dict[str, set] = {}
    for m in _metrics(store, rehearsal):
        if m.get("window") and not is_missed(m):
            by.setdefault(m["post_id"], set()).add(m["window"])
    # a "snapshot" is a row for the window: a real read or an explicit missed row; 'three snapshots' needs all three
    rows: dict[str, set] = {}
    for m in _metrics(store, rehearsal):
        if m.get("window"):
            rows.setdefault(m["post_id"], set()).add(m["window"])
    full = {p for p, w in rows.items() if w >= set(WINDOWS)}
    real3 = {p for p, w in by.items() if w >= set(WINDOWS)}
    return _c(f"at least {min_posts} posts with three snapshots (24h, 48h, 7d)", (not demo or (len(full) >= min_posts and len(real3) >= min_posts)),
              f"{len(full)} posts hold three snapshot rows; {len(real3)} of them have three real reads",
              posts_with_three_rows=len(full), posts_with_three_real_reads=len(real3))


def check_metric_fields(store: Store, rehearsal: bool, *, demo: bool | None = None) -> dict:
    """Every metric that holds a value also holds numerator, denominator, source, timezone and window. The replay must hold some."""
    demo = rehearsal if demo is None else demo
    bad, cells = [], 0
    for m in _metrics(store, rehearsal):
        d = m.get("data") or {}
        if is_missed(m):
            if any(m.get(k) is not None for k in METRIC_NAMES):
                bad.append(f"{m['id']}: a missed-window row holds a value")
            if not d.get("reason"):
                bad.append(f"{m['id']}: a missed-window row has no reason")
            continue
        meta, nums, dens = d.get("metric_meta") or {}, m.get("numerators") or {}, m.get("denominators") or {}
        for k in METRIC_NAMES:
            v = m.get(k)
            if v is None:
                if (meta.get(k) or {}).get("status") != "unavailable" or not (meta.get(k) or {}).get("reason"):
                    bad.append(f"{m['id']}.{k}: null but not marked unavailable with a reason")
                if k in nums or k in dens:
                    bad.append(f"{m['id']}.{k}: unavailable but holds a numerator or denominator")
                continue
            cells += 1
            mt = meta.get(k) or {}
            for need, got in (("numerator", nums.get(k)), ("denominator", dens.get(k)), ("source", mt.get("source")),
                              ("timezone", mt.get("timezone")), ("native_window", mt.get("native_window"))):
                if got is None or got == "":
                    bad.append(f"{m['id']}.{k}: no {need}")
            if m.get("window") and mt.get("window") != m.get("window"):
                bad.append(f"{m['id']}.{k}: metric window {mt.get('window')!r} != row window {m.get('window')!r}")
            if mt.get("status") != "ok":
                bad.append(f"{m['id']}.{k}: holds a value but is not marked ok")
            n, de = nums.get(k), dens.get(k)
            if isinstance(n, (int, float)) and isinstance(de, (int, float)) and de:
                kind = METRICS[k].kind
                if kind == "count" and n != v:
                    bad.append(f"{m['id']}.{k}: count {v} != numerator {n}")
                if kind == "ratio" and abs(n / de - v) > 1.0 / de + 1e-6:
                    bad.append(f"{m['id']}.{k}: {n}/{de} does not give {v}")
                if kind == "mean" and abs(n / de - v) > 0.01:
                    bad.append(f"{m['id']}.{k}: {n}/{de} does not give {v}")
            elif de == 0:
                bad.append(f"{m['id']}.{k}: denominator is zero")
    return _c("every metric holds numerator, denominator, source, timezone and window", (cells > 0 or not demo) and not bad,
              f"{cells} metric values checked" + ("" if not bad else "; " + "; ".join(bad[:5])), problems=bad, cells=cells)


def check_unavailable(store: Store, rehearsal: bool, *, demo: bool | None = None) -> dict:
    """A missing metric is null and says so; never zero. Counts how many show 'unavailable'.
    `demo` (default: the rehearsal store) also requires that the replay shows at least one unavailable cell; live data
    need not contain one."""
    demo = rehearsal if demo is None else demo
    n_un, zeros = 0, []
    for m in _metrics(store, rehearsal):
        meta = (m.get("data") or {}).get("metric_meta") or {}
        for k in METRIC_NAMES:
            if is_missed(m):
                continue
            if m.get(k) is None:
                n_un += 1
            elif m[k] == 0 and (meta.get(k) or {}).get("status") != "ok":
                zeros.append(f"{m['id']}.{k}")
    return _c("a missing metric is 'unavailable', never zero", (n_un > 0 or not demo) and not zeros,
              f"{n_un} unavailable cells in read rows; zeros standing in for a missing read: {len(zeros)}", unavailable=n_un, zeros=zeros)


def check_windows(store: Store, rehearsal: bool, now: datetime | None = None, *, demo: bool | None = None) -> dict:
    """The window of every row follows from its age; a late read never sits in a window; a closed window with no read has a missed row."""
    demo = rehearsal if demo is None else demo
    now = now or datetime.now(timezone.utc)
    posts = {p["id"]: p for p in _posts(store, rehearsal) if p.get("posted_at")}
    rows = _metrics(store, rehearsal)
    bad, strays, filled = [], 0, {}
    for m in rows:
        p = posts.get(m["post_id"])
        if p is None or is_missed(m):
            continue
        try:
            age = age_hours(p["posted_at"], m["captured_at"])
        except (ValueError, TypeError, AttributeError):
            bad.append(f"{m['id']}: the post time or the read time is not a timezone-aware ISO time")
            continue
        w = classify(age)
        if (m.get("window") or None) != w:
            bad.append(f"{m['id']}: read at {age:.1f}h is in window {w!r} but the row says {m.get('window')!r}")
        if m.get("window") is None:
            strays += 1
        else:
            filled[(m["post_id"], m["window"])] = True
    for pid, p in posts.items():
        try:
            closed = closed_windows(p["posted_at"], now)
        except (ValueError, TypeError, AttributeError):
            bad.append(f"post {pid}: the publication time {p['posted_at']!r} is not a timezone-aware ISO time")
            continue
        for w in closed:
            if not filled.get((pid, w)) and not any(r["post_id"] == pid and r.get("window") == w and is_missed(r) for r in rows):
                bad.append(f"post {pid}: window {w} is over, holds no read and has no missed row")
    missed = sum(1 for r in rows if is_missed(r))
    return _c("a late first read does not fill a missed window", not bad and (not demo or (strays >= 1 and missed >= 1)),
              f"{strays} late reads kept with no window, {missed} missed-window rows; " + ("windows follow the age of every read" if not bad else "; ".join(bad[:4])),
              problems=bad, strays=strays, missed=missed)


def check_dedupe_and_conflicts(store: Store, rehearsal: bool, *, demo: bool | None = None) -> dict:
    demo = rehearsal if demo is None else demo
    rows = [m for m in _metrics(store, rehearsal) if m.get("window") and not is_missed(m)]
    seen: dict[tuple, str] = {}
    dups = []
    groups: dict[tuple, list[dict]] = {}
    for m in rows:
        sig = (m["post_id"], m["window"], m["source"], tuple(m.get(k) for k in METRIC_NAMES))
        if sig in seen:
            dups.append(f"{m['id']} repeats {seen[sig]}")
        seen[sig] = m["id"]
        groups.setdefault((m["post_id"], m["window"]), []).append(m)
    conflicts, unflagged = 0, []
    for g, rs in groups.items():
        if len(rs) < 2:
            continue
        differ = any(a.get(k) is not None and b.get(k) is not None and a[k] != b[k] and tier(a["source"]) == tier(b["source"])
                     for i, a in enumerate(rs) for b in rs[i + 1:] for k in METRIC_NAMES)
        if differ:
            conflicts += 1
            unflagged += [r["id"] for r in rs if not (r.get("data") or {}).get("disputed")]
    return _c("duplicate imports dedupe; conflicting readings both stay, both marked disputed",
              not dups and not unflagged and (conflicts >= 1 or not demo),
              f"exact repeats left in the store: {len(dups)}; conflicting groups: {conflicts}, all rows marked disputed: {not unflagged}",
              repeats=dups, conflict_groups=conflicts, unflagged=unflagged)


def check_hold_provenance(store: Store, rehearsal: bool) -> dict:
    """3-second hold comes from a hold field only; never from average watch time."""
    ok_fields = set(METRICS["three_sec_hold"].fields)
    bad, n = [], 0
    for m in _metrics(store, rehearsal):
        if is_missed(m) or m.get("three_sec_hold") is None:
            continue
        n += 1
        f = (((m.get("data") or {}).get("metric_meta") or {}).get("three_sec_hold") or {}).get("field")
        if f not in ok_fields:
            bad.append(f"{m['id']}: hold filled from {f!r}")
        if m["source"] in ("tiktok_studio_csv", "youtube_analytics", "public_ytdlp"):
            bad.append(f"{m['id']}: {m['source']} has no hold field yet holds a hold")
    return _c("hold is never inferred from average watch", not bad, f"{n} hold values, each from a hold field" if not bad else "; ".join(bad[:4]),
              problems=bad)


def check_no_fixture_in_live(store: Store) -> dict:
    """No fixture or synthetic row sits in a live table, and none is counted. A row that does is named, never silently dropped."""
    ex = fixtures.excluded(store)
    bad = [f"post {x['id']}: {x['reason']}" for x in ex["posts"]] + [f"metric {x['id']}: {x['reason']}" for x in ex["metrics"]]
    return _c("no fixture or synthetic row sits in the live store", not bad,
              "no live row carries a fixture mark" if not bad else f"{len(bad)} fixture-marked live rows (left out of every total): " + "; ".join(bad[:4]),
              problems=bad)


def run_h1(store: Store | None = None, *, rehearsal: bool = True, now: datetime | None = None) -> dict:
    """The H1 report. `rehearsal=True` checks the replay data (the only data before launch)."""
    store = store or Store()
    if now is None:                       # the replay's own clock: every window of every post is over
        now = parse_ts("2026-11-19T12:00:00Z") if rehearsal else datetime.now(timezone.utc)
    checks = [check_joins(store, rehearsal), check_coverage(store, rehearsal), check_metric_fields(store, rehearsal),
              check_unavailable(store, rehearsal), check_windows(store, rehearsal, now),
              check_dedupe_and_conflicts(store, rehearsal), check_hold_provenance(store, rehearsal)]
    if not rehearsal:
        checks.append(check_no_fixture_in_live(store))
    try:
        from learn import lift
        checks.append(lift.seeded_check())
    except ImportError as e:             # learn is a sibling package; its absence is a failure, not a skip
        checks.append(_c("lift normalisation equals a hand calculation", False, f"learn.lift not importable: {e}"))
    return {"id": "H1", "ok": all(c["ok"] for c in checks), "store": "rehearsal" if rehearsal else "live",
            "checks": checks, "failed": [c["name"] for c in checks if not c["ok"]]}

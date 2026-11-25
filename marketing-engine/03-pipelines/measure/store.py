"""Write readings into the `metrics` table and read the window state back.

One metrics row = one source's reading of one post inside one window. Rules:
  * the window comes from the age at capture (actual publication to capture), never from the import date;
  * a read outside every window is kept as a "stray" row with no window. It never fills a window;
  * a window whose time is over with no read gets a "missed" row: all metrics null, a reason, source `missed_window`;
  * a duplicate reading (same post, window, source and values) writes nothing: the idempotency key is a hash of the values;
  * two readings of one post and window with different values are both kept and both marked `disputed`.
"""
from __future__ import annotations

from datetime import datetime, timezone

from _lib import hashing
from _lib.data import Store

from . import fixtures
from .definitions import METRIC_NAMES, PUBLIC_SOURCES, UNAVAILABLE, WINDOWS
from .normalise import Reading
from .windows import age_hours, classify, closed_windows, iso, valid_ts, why_not

MISSED_SOURCE = "missed_window"
REH_SOURCE_URL = "internal:rehearsal-fixture"
REH_RIGHTS = "synthetic rehearsal reading of a rehearsal post; not a real post's performance and never counted as live"


def tier(source: str | None) -> str:
    """"public" for a count read off a public page, "official" for the platform's own analytics. Two readings are compared
    for a conflict only inside one tier: a public page count at hour 24.5 and a Studio export taken later are different
    measurements, and the public one must never make the official one (the only one with hold) disputed."""
    return "public" if source in PUBLIC_SOURCES else "official"


def _live_scope(store: Store, rehearsal: bool) -> list[dict]:
    """The current posts of one store. In the live store a post that carries a fixture mark is not a post (see fixtures.py)."""
    rows = store.current("posts", rehearsal=rehearsal)
    return rows if rehearsal else [p for p in rows if not fixtures.post_fixture_reason(p)]


def _live_metrics(store: Store, rehearsal: bool) -> list[dict]:
    """The current metrics rows of one store. In the live store a fixture-marked metric (a fixture reading, or any row on a
    fixture post) is never a reading: it cannot fill a window, block a missed row, dispute a real import or reach learning."""
    return store.current("metrics", rehearsal=True) if rehearsal else fixtures.live_metrics(store)


def post_index(store: Store, rehearsal: bool) -> dict[tuple[str, str], dict]:
    """(platform, native id) -> current posts row. The native id sits in posts.data.native_id; `data.alt_native_ids` lists other
    ids of the same post (an Instagram Graph media id next to the URL shortcode)."""
    idx = {}
    for p in _live_scope(store, rehearsal):
        d = p.get("data") or {}
        for nid in [d.get("native_id"), *(d.get("alt_native_ids") or [])]:
            if nid:
                idx[(p["platform"], str(nid))] = p
    return idx


def _meta(r: Reading, window: str | None) -> dict:
    meta = {}
    for m in METRIC_NAMES:
        c = r.values.get(m)
        if c is None:
            meta[m] = {"status": UNAVAILABLE, "reason": r.unavailable.get(m, "the source did not report it")}
        else:
            meta[m] = {"status": "ok", "source": r.source, "timezone": r.timezone, "window": window,
                       "native_window": r.native_window, "field": c["field"], "derived": c["derived"],
                       **({"note": c["note"]} if c.get("note") else {})}
    return meta


def _row(r: Reading, post: dict, window: str | None, age_h: float, rehearsal: bool, run_id: str | None) -> dict:
    row = {"post_id": post["id"], "captured_at": r.captured_at, "source": r.source, "timezone": r.timezone}
    if window:
        row["window"] = window
    for m in METRIC_NAMES:
        c = r.values.get(m)
        row[m] = None if c is None else c["value"]
    row["numerators"] = {m: c["numerator"] for m, c in r.values.items()}
    row["denominators"] = {m: c["denominator"] for m, c in r.values.items()}
    data = {"status": "ok" if window else "stray", "age_h": round(age_h, 3), "metric_meta": _meta(r, window),
            "origin": r.origin, "native_window": r.native_window}
    if window:
        data["target_h"] = WINDOWS[window]
    else:
        data["reason"] = why_not(age_h)
    if r.extra:
        data["extra"] = r.extra
    if r.confirmation:
        data["confirmation"] = r.confirmation
    if run_id:
        data["import_run"] = run_id
    row["data"] = data
    if rehearsal:
        row["source_url"], row["rights_note"] = REH_SOURCE_URL, REH_RIGHTS
    else:
        row["source_url"] = post.get("url") or f"{r.platform}:{r.native_id}"
        row["rights_note"] = "Platform analytics of our own post, read-only; no third-party material."
    return row


def _differs(a: dict, b: dict) -> bool:
    """Do two rows of one tier disagree on any metric both of them hold?"""
    if tier(a.get("source")) != tier(b.get("source")):
        return False
    return any(a.get(m) is not None and b.get(m) is not None and a[m] != b[m] for m in METRIC_NAMES)


def is_missed(row: dict) -> bool:
    return (row.get("data") or {}).get("status") == "missed"


def ingest(store: Store, readings: list[Reading], *, rehearsal: bool, run_id: str | None = None) -> dict:
    rep = {"readings": len(readings), "written": 0, "deduped": 0, "disputed": 0, "stray": 0, "orphans": [],
           "by_window": {w: 0 for w in WINDOWS}, "dedupe_examples": [], "dispute_examples": [], "stray_examples": []}
    idx = post_index(store, rehearsal)
    fixture_ids = set() if rehearsal else fixtures.fixture_post_ids(store)
    for r in readings:
        if not rehearsal and (r.confirmation or {}).get("mode") == "fixture":
            rep["orphans"].append({"native_id": r.native_id, "platform": r.platform, "origin": r.origin,
                                   "reason": "a fixture reading can never enter the live store: not stored"})
            continue
        post = idx.get((r.platform, r.native_id))
        if post is None and not rehearsal:
            hit = next((p for p in store.current("posts", rehearsal=False) if p["id"] in fixture_ids
                        and p["platform"] == r.platform and str((p.get("data") or {}).get("native_id")) == r.native_id), None)
            if hit:
                rep["orphans"].append({"native_id": r.native_id, "platform": r.platform, "origin": r.origin,
                                       "reason": f"post {hit['id']} is a fixture ({fixtures.post_fixture_reason(hit)}): a reading never counts as live"})
                continue
        if post is None:
            rep["orphans"].append({"native_id": r.native_id, "platform": r.platform, "origin": r.origin,
                                   "reason": "no post row with this native id: the reading is not stored"})
            continue
        if not post.get("posted_at"):
            rep["orphans"].append({"native_id": r.native_id, "platform": r.platform, "origin": r.origin,
                                   "reason": "the post has no actual publication time, so the window cannot be known"})
            continue
        try:
            age = age_hours(post["posted_at"], r.captured_at)
        except (ValueError, TypeError, AttributeError):
            rep["orphans"].append({"native_id": r.native_id, "platform": r.platform, "origin": r.origin,
                                   "reason": f"the post's publication time {post['posted_at']!r} is not a timezone-aware ISO time: the window cannot be known"})
            continue
        window = classify(age)
        row = _row(r, post, window, age, rehearsal, run_id)
        payload = hashing.sha256_json({"c": r.comparable_payload(), "t": r.captured_at if window is None else None})[:20]
        key = f"met:{post['id']}:{window or 'stray'}:{r.source}:{payload}"
        older = []
        if window:
            older = [x for x in _live_metrics(store, rehearsal)
                     if x["post_id"] == post["id"] and x.get("window") == window and not is_missed(x)
                     and (x.get("data") or {}).get("status") == "ok" and _differs(x, row)]
            if older and store.find_idem("metrics", key, rehearsal=rehearsal) is None:
                row["data"]["disputed"] = True
                row["data"]["conflicts_with"] = sorted(o["id"] for o in older)
        res = store.append("metrics", row, rehearsal=rehearsal, idempotency_key=key)
        if not res.written:
            rep["deduped"] += 1
            if len(rep["dedupe_examples"]) < 3:
                rep["dedupe_examples"].append({"post": post["id"], "window": window, "key": key, "origin": r.origin})
            continue
        rep["written"] += 1
        if window is None:
            rep["stray"] += 1
            rep["stray_examples"].append({"post": post["id"], "age_h": round(age, 1), "reason": row["data"]["reason"],
                                          "row": res.row["id"]})
            continue
        rep["by_window"][window] += 1
        if older:                               # mark the earlier readings too; the old row stays, a flagged copy supersedes it
            rep["disputed"] += 1 + len([o for o in older if not (o.get("data") or {}).get("disputed")])
            for o in older:
                if (o.get("data") or {}).get("disputed"):
                    continue
                d = dict(o.get("data") or {})
                d.update(disputed=True, conflicts_with=[res.row["id"]])
                store.correct("metrics", o["id"], {"data": d}, rehearsal=rehearsal,
                              idempotency_key=f"{o['id']}:disputed-by:{res.row['id']}")
            if len(rep["dispute_examples"]) < 3:
                rep["dispute_examples"].append({"post": post["id"], "window": window,
                                                "kept": sorted([res.row["id"]] + [o["id"] for o in older])})
    return rep


def close_windows(store: Store, *, rehearsal: bool, now: datetime, run_id: str | None = None) -> dict:
    """Write a 'missed' row for every closed window that holds no in-window read. A later read never fills it."""
    rows = _live_metrics(store, rehearsal)
    have: dict[tuple[str, str], bool] = {}
    strays: dict[str, list[dict]] = {}
    for x in rows:
        st = (x.get("data") or {}).get("status")
        if x.get("window") and st == "ok":
            have[(x["post_id"], x["window"])] = True
        if st == "stray":
            strays.setdefault(x["post_id"], []).append(x)
    made = []
    invalid = []
    for p in _live_scope(store, rehearsal):
        if not p.get("posted_at"):
            continue
        if not valid_ts(p["posted_at"]):               # a naive or malformed time: no window can be known, report it
            invalid.append({"post": p["id"], "posted_at": p["posted_at"]})
            continue
        for w in closed_windows(p["posted_at"], now):
            if have.get((p["id"], w)):
                continue
            note = [{"row": s["id"], "age_h": s["data"]["age_h"]} for s in strays.get(p["id"], [])]
            reason = (f"no read inside the {w} window; the first read came late and does not fill it: "
                      + "; ".join(f'{n["age_h"]:.1f}h' for n in note)) if note else f"no read inside the {w} window"
            row = {"post_id": p["id"], "captured_at": iso(now), "window": w, "source": MISSED_SOURCE,
                   "data": {"status": "missed", "reason": reason, "stray_reads": note,
                            "metric_meta": {m: {"status": UNAVAILABLE, "reason": reason} for m in METRIC_NAMES},
                            **({"import_run": run_id} if run_id else {})}}
            if rehearsal:
                row["source_url"], row["rights_note"] = REH_SOURCE_URL, REH_RIGHTS
            else:
                row["source_url"], row["rights_note"] = "internal:engine", "internal record of a missed read window"
            res = store.append("metrics", row, rehearsal=rehearsal, idempotency_key=f"met:{p['id']}:{w}:missed")
            if res.written:
                made.append({"post": p["id"], "window": w, "reason": reason})
    return {"placeholders": len(made), "examples": made[:4], "invalid_posts": invalid}


def snapshots(store: Store, *, rehearsal: bool, now: datetime | None = None) -> dict[str, dict[str, dict]]:
    """post id -> window -> {"state", "rows"}. state: ok | disputed | missed | open (window not over yet)."""
    now = now or datetime.now(timezone.utc)
    by: dict[tuple[str, str], list[dict]] = {}
    for x in _live_metrics(store, rehearsal):
        if x.get("window"):
            by.setdefault((x["post_id"], x["window"]), []).append(x)
    out: dict[str, dict[str, dict]] = {}
    for p in _live_scope(store, rehearsal):
        wins = {}
        closed = closed_windows(p["posted_at"], now) if valid_ts(p.get("posted_at")) else []
        for w in WINDOWS:
            rows = by.get((p["id"], w), [])
            real = sorted((r for r in rows if not is_missed(r)), key=lambda r: (tier(r.get("source")) == "public", r["captured_at"]))
            if real:
                dis = any((r.get("data") or {}).get("disputed") for r in real)
                wins[w] = {"state": "disputed" if dis else "ok", "rows": real}
            elif rows or w in closed:
                wins[w] = {"state": "missed", "rows": rows}
            else:
                wins[w] = {"state": "open", "rows": []}
        out[p["id"]] = wins
    return out

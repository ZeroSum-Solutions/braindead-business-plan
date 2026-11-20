"""H1 (CMD): replay metrics. This check reads data/_rehearsal/metrics.jsonl, posts.jsonl and specs.jsonl itself and recomputes: three window rows per post
(for at least 10 posts), the window of each read from its age (24 h, 48 h, 7 d plus 6, 6 and 12 h), the numerator/denominator/source/timezone/window of every
value, 'unavailable' instead of zero, the late first read that does not fill a window, duplicates and disputed conflicts, hold only from a hold field,
the join of every post to its spec, a planted orphan test, and the pipeline's own H1 run."""
import json
import re
from collections import defaultdict
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

from verify import checklib

R = "data/_rehearsal"
START = {"24h": 24.0, "48h": 48.0, "7d": 168.0}
TOL = {"24h": 6.0, "48h": 6.0, "7d": 12.0}
HOLD_FIELD = re.compile(r"hold|skip[_ -]?rate|(?:3|three)[_ -]?s(?:ec(?:ond)?s?)?[_ -]?(?:view|retention|hold)|past[_ -]?(?:3|three)", re.I)
VALUES = ("views", "three_sec_hold", "avg_watch_s", "sends", "saves", "follows")


def ts(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(timezone.utc)


def window_of(age):
    for w, s in START.items():
        if s <= age <= s + TOL[w]:
            return w
    return None


def run(ctx):
    parts = []
    mets = ctx.jsonl(f"{R}/metrics.jsonl")
    posts = {p["id"]: p for p in ctx.jsonl(f"{R}/posts.jsonl")}
    specs = ctx.jsonl(f"{R}/specs.jsonl")
    scripts = {s["id"] for s in ctx.jsonl(f"{R}/scripts.jsonl")}
    reads = [m for m in mets if m.get("source") != "missed_window"]
    missed = [m for m in mets if m.get("source") == "missed_window"]
    by = defaultdict(set)
    for m in mets:
        if m.get("window"):
            by[m["post_id"]].add(m["window"])
    full = [p for p in posts if by[p] >= set(START)]
    parts.append(("at least 10 rehearsal posts hold a row for each of 24 h, 48 h and 7 d (a read, or an explicit missed row)", len(full) >= 10 and len(posts) >= 10, f"{len(full)} of {len(posts)} posts have all three"))
    # window recomputed from age
    wrong, late = [], []
    for m in reads:
        p = posts.get(m["post_id"])
        if not p:
            continue
        age = (ts(m["captured_at"]) - ts(p["posted_at"])).total_seconds() / 3600
        w = window_of(age)
        if (m.get("window") or None) != w:
            wrong.append(m["id"])
        if m.get("window") is None:
            late.append((m["post_id"], round(age, 1)))
    parts.append(("every read's window is the one this check computes from capture time minus publication time (24 h, 48 h, 7 d with 6, 6 and 12 h of tolerance); reads outside any window carry none", not wrong and bool(reads), f"{len(reads)} reads; wrong window {wrong[:3]}; no-window reads {late}"))
    # a late first read cannot fill a missed window: every window whose end passed before a no-window read, and which has no
    # read of its own, must carry a missed row; a missed row holds no value (nothing copied from the late read), a reason
    # for every metric, and never sits beside a real read of the same window
    def missed_row_ok(m):
        d = m.get("data") or {}
        mm = d.get("metric_meta") or {}
        return (m.get("window") in START and d.get("status") == "missed" and bool(d.get("reason"))
                and all(m.get(k) is None and (mm.get(k) or {}).get("status") == "unavailable" and (mm.get(k) or {}).get("reason") for k in VALUES))
    bad_missed = [m["id"] for m in missed if not missed_row_ok(m)]
    read_w = {(m["post_id"], m["window"]) for m in reads if m.get("window")}
    miss_w = {(m["post_id"], m.get("window")) for m in missed}
    bad_missed += [f"{p}/{w} missed and read" for p, w in miss_w & read_w]
    really_late, unfilled = [], []
    for pid, age in late:
        skipped = [w for w in START if START[w] + TOL[w] < age and (pid, w) not in read_w]
        if skipped:
            really_late.append((pid, age))
        unfilled += [f"{pid}/{w}" for w in skipped if (pid, w) not in miss_w]
    parts.append(("a late first read is kept with no window, every window it passed without a read has a missed row, and each missed row holds no value and a reason for every metric",
                  bool(really_late) and not unfilled and not bad_missed, f"{len(really_late)} late reads; {len(missed)} missed rows; windows with no missed row {unfilled[:3]}; bad missed rows {bad_missed[:3]}"))
    # provenance on every value
    bad, nvals, zeros = [], 0, []
    for m in reads:
        meta = (m.get("data") or {}).get("metric_meta", {})
        for k in VALUES:
            mm = meta.get(k) or {}
            if mm.get("status") == "unavailable":
                if m.get(k) is not None or not mm.get("reason"):
                    bad.append(f"{m['id']}.{k} unavailable but has a value or no reason")
                continue
            nvals += 1
            v = m.get(k)
            num, den = (m.get("numerators") or {}).get(k), (m.get("denominators") or {}).get(k)
            try:
                ZoneInfo(m.get("timezone") or "")
                tz = True
            except Exception:
                tz = False
            if v is None or num is None or not den or not mm.get("source") or not tz or mm.get("window") != m.get("window") or not mm.get("field"):
                bad.append(f"{m['id']}.{k}")
            elif abs(num / den - v) > 0.01 * max(1.0, abs(v)):
                bad.append(f"{m['id']}.{k} numerator/denominator {num}/{den} != {v}")
            if v == 0 and (num is None or not den or not mm.get("source")):
                zeros.append(f"{m['id']}.{k}")
    parts.append(("every value keeps numerator, denominator, source, timezone (IANA), window and field, and numerator/denominator reproduces the value", nvals >= 3 * len(full) and not bad, f"{nvals} values; problems {bad[:3]}"))
    miss_cells = sum(1 for m in reads for k in VALUES if ((m.get('data') or {}).get('metric_meta', {}).get(k) or {}).get('status') == 'unavailable')
    parts.append(("a missing metric reads 'unavailable' with a reason and no value; no zero stands in for a missing read", miss_cells >= 1 and not zeros, f"{miss_cells} unavailable cells; zeros without a count {zeros[:3]}"))
    # hold only from a hold field
    holdbad = []
    for m in reads:
        mm = ((m.get("data") or {}).get("metric_meta") or {}).get("three_sec_hold") or {}
        fld = str(mm.get("field", ""))
        if m.get("three_sec_hold") is not None and (not HOLD_FIELD.search(fld) or re.search(r"avg|average|watch_time|duration", fld, re.I)):
            holdbad.append(m["id"])
        if re.match(r"(?:tiktok|youtube|yt)", str(m.get("source", "")), re.I) and m.get("three_sec_hold") is not None:
            holdbad.append(m["id"])
    nh = sum(1 for m in reads if m.get("three_sec_hold") is not None)
    # a source that has no hold field reads 'unavailable' with a reason: that is the honest read and counts as the hold being handled
    nh_un = sum(1 for m in reads if (((m.get("data") or {}).get("metric_meta") or {}).get("three_sec_hold") or {}).get("status") == "unavailable"
                and str((((m.get("data") or {}).get("metric_meta") or {}).get("three_sec_hold") or {}).get("reason") or "").strip() and m.get("three_sec_hold") is None)
    parts.append(("hold is present only when its source field is a hold or skip-rate field; TikTok and YouTube rows have none", (nh >= 1 or nh_un >= 1) and not holdbad, f"{nh} hold values, {nh_un} unavailable with a reason; bad {holdbad[:3]}"))
    # duplicates and conflicts
    keys = [m.get("idempotency_key") for m in mets]
    dups = len(keys) - len(set(keys))
    grp = defaultdict(list)
    superseded = {k.split(":disputed-by:")[0] for k in keys if k and ":disputed-by:" in k}
    for m in reads:
        if m.get("window") and m["id"] not in superseded:
            grp[(m["post_id"], m["window"], m["source"])].append(m)
    conf = [g for g in grp.values() if len(g) > 1]
    cflag = all((x.get("data") or {}).get("disputed") is True for g in conf for x in g)
    # a conflict group is two different readings, not one import stored twice
    same = [g[0]["id"] for g in conf if len({json.dumps([x.get(k) for k in VALUES]) for x in g}) < len(g)]
    cflag = cflag and not same
    parts.append(("no two stored rows share an idempotency key; a post, window and source with two different readings keeps both, each marked disputed (a marked row supersedes the earlier unmarked version of itself)", dups == 0 and len(conf) >= 1 and cflag, f"duplicate keys {dups}; conflict groups {len(conf)}; all marked and different {cflag}; identical readings {same[:2]}"))
    # joins
    def orphans(spec_rows):
        sb = {s.get("post_id"): s for s in spec_rows}
        return [p for p in posts if p not in sb or sb[p].get("script_id") not in scripts]
    orph = orphans(specs)
    orph_m = [m["id"] for m in mets if m["post_id"] not in posts]
    parts.append(("every post joins to a spec and a known script, and every metric row to a post", not orph and not orph_m and len(posts) >= 10, f"{len(posts)} posts, {len(specs)} specs; orphans {orph[:2]}; orphan metrics {orph_m[:2]}"))
    # planted orphan: the same join logic, run on a copy with one spec removed
    first = next(iter(posts), None)
    planted = orphans([s for s in specs if s.get("post_id") != first]) if first else []
    parts.append(("planted: remove one post's spec and this join check reports that post (and only it) as an orphan", first is not None and not orph and planted == [first], f"planted orphan {first}; reported {planted[:3]}"))
    # lift normalisation: this check's own hand calculation on a seeded set, compared with the engine's lift function
    try:
        from learn import lift as liftmod
        prior = [0.90, 0.10, 0.30, 0.35, 0.40, 0.45, 0.50, 0.55, 0.60, 0.65, 0.70, 0.25]
        last10 = sorted(prior[-10:])
        med = (last10[4] + last10[5]) / 2
        got = {h: liftmod.lift_value(h, prior) for h in (0.57, 0.76, 0.28)}
        lift_ok = abs(med - 0.475) < 1e-12 and all(abs(got[h]["lift"] - h / med) < 1e-9 and abs(got[h]["baseline"] - med) < 1e-9 for h in got) \
            and liftmod.lift_value(0.5, [0.4, 0.5])["lift"] is None
        lift_d = f"hand median {med}; engine lifts {[round(got[h]['lift'], 4) for h in got]} vs hand {[round(h / med, 4) for h in got]}"
    except Exception as e:
        lift_ok, lift_d = False, f"lift not computable: {type(e).__name__}: {str(e)[:80]}"
    parts.append(("lift normalisation equals this check's own hand calculation on a seeded set (median of the newest ten priors; lift = value / median; two priors give none)", lift_ok, lift_d))
    parts.append(checklib.eng_part(ctx, "engine measure verify --rehearsal prints H1 PASS (the pipeline's own seven checks, including the lift hand calculation)", "measure", "verify", "--rehearsal", expect=r"H1 PASS"))
    parts.append(checklib.tests_part(ctx, "engine test --only measure", "measure", min_tests=15))
    return ctx.all_of(parts)

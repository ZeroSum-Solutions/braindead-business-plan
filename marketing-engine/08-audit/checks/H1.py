"""H1 (CMD): replay metrics. This check reads data/_rehearsal/metrics.jsonl, posts.jsonl and specs.jsonl itself and recomputes: three window rows per post
(for at least 10 posts), the window of each read from its age (24 h, 48 h, 7 d plus 6, 6 and 12 h), the numerator/denominator/source/timezone/window of every
value, 'unavailable' instead of zero, the late first read that does not fill a window, duplicates and disputed conflicts, hold only from a hold field,
the join of every post to its spec, a planted orphan test, and the pipeline's own H1 run."""
import csv
import io
import json
import math
import re
from collections import defaultdict
from datetime import datetime, timezone
from urllib.parse import parse_qs, unquote, urlsplit
from zoneinfo import ZoneInfo

from verify import checklib

R = "data/_rehearsal"
EXPORTS = "03-pipelines/measure/replay"
START = {"24h": 24.0, "48h": 48.0, "7d": 168.0}
TOL = {"24h": 6.0, "48h": 6.0, "7d": 12.0}
HOLD_FIELDS = {"reels_skip_rate", "three_sec_hold", "viewed_past_3s_rate"}
VALUES = ("views", "three_sec_hold", "avg_watch_s", "sends", "saves", "follows")


def ts(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(timezone.utc)


def window_of(age):
    for w, s in START.items():
        if s <= age <= s + TOL[w]:
            return w
    return None


def current(rows):
    superseded = {r["supersedes"] for r in rows if r.get("supersedes")}
    return [r for r in rows if r["id"] not in superseded]


def reproduces(k, v, num, den):
    if not all(type(x) in (int, float) and math.isfinite(x) for x in (v, num, den)) or v < 0 or num < 0 or den <= 0:
        return False
    if k in ("views", "sends", "saves", "follows"):
        return v == int(v) and num == int(num) and den == 1 and num == v
    if k == "three_sec_hold":
        # The importer rounds plays * hold to a whole count and hold to six decimals.
        return (0 <= v <= 1 and 0 <= num <= den and num == int(num) and den == int(den)
                and abs(num / den - v) <= 0.5 / den + 1e-6)
    return abs(num / den - v) <= 0.01 * max(1.0, abs(v))


def disagrees(a, b):
    return any(a.get(k) is not None and b.get(k) is not None and a[k] != b[k] for k in VALUES)


def conflict_key(row):
    return row["post_id"], row.get("window"), "public" if row.get("source") == "public_ytdlp" else "official"


def post_keys(post):
    platform = post.get("platform")
    if platform not in ("instagram", "youtube", "tiktok"):
        return set()
    d = post.get("data") or {}
    ids = [d.get("native_id"), *(d.get("alt_native_ids") or [])]
    keys = {(platform, "native", str(n).strip()) for n in ids if type(n) in (str, int) and str(n).strip()}
    u = urlsplit(post.get("url") or "")
    host, path = (u.hostname or "").lower().removeprefix("www.").removeprefix("m."), unquote(u.path).strip("/")
    bits = path.split("/")
    native = None
    if u.scheme == "rehearsal" and host == platform and path:
        native = path
    elif u.scheme in ("http", "https"):
        if platform == "youtube" and host in ("youtube.com", "youtu.be"):
            native = (bits[0] if host == "youtu.be" else (parse_qs(u.query).get("v") or [None])[0]
                      if path == "watch" else bits[1] if len(bits) == 2 and bits[0] in ("shorts", "embed", "live") else None)
        elif platform == "instagram" and host == "instagram.com" and len(bits) == 2 and bits[0] in ("p", "reel", "reels", "tv"):
            native = bits[1]
        elif platform == "tiktok" and host == "tiktok.com" and len(bits) >= 2 and bits[-2] == "video":
            native = bits[-1]
    if native:
        keys.add((platform, "native", native))
    return keys


def source_cells(kind, c):
    """Independent arithmetic over export fields; do not call the importer's normaliser."""
    def number(v):
        x = float(v) if type(v) in (str, int, float) else math.nan
        if not math.isfinite(x) or x < 0:
            raise ValueError("invalid source number")
        return x

    hold = avg = total = None
    hold_field, avg_field = "", ""
    if kind == "ig_graph_insights":
        f = {v["name"]: v["values"][0]["value"] for v in c["data"] if len(v["values"]) == 1}
        if len(f) != len(c["data"]):
            raise ValueError("ambiguous insight")
        platform, native = "instagram", c["media_id"]
        counts = {"views": "views", "sends": "shares", "saves": "saved", "follows": "follows"}
        hold, hold_field = f.get("reels_skip_rate"), "reels_skip_rate"
        avg_field = "ig_reels_avg_watch_time"
        avg = number(f[avg_field]) / 1000 if f.get(avg_field) is not None else None
        total = number(f["ig_reels_video_view_total_time"]) / 1000 if f.get("ig_reels_video_view_total_time") is not None else None
        span = "lifetime to capture"
    elif kind == "youtube_analytics":
        f, platform, native = c["rows"], "youtube", c["video_id"]
        counts = {"views": "views", "sends": "shares", "follows": "subscribersGained"}
        avg, avg_field = f.get("averageViewDuration"), "average_view_duration_s"
        total = number(f["estimatedMinutesWatched"]) * 60 if f.get("estimatedMinutesWatched") is not None else None
        span = f"cumulative, {c.get('start_date', 'publish')} to {c.get('end_date', 'capture')}"
    elif kind == "tiktok_studio_csv":
        raw = c["fields"]
        def col(*names):
            v = next((raw[n] for n in names if n in raw), "").strip().replace(",", "")
            return None if v in ("", "-", "--") else v
        native = col("video id", "post id", "id")
        if not native:
            match = re.search(r"/video/(\d+)", col("video link", "link", "url") or "")
            native = match.group(1) if match else None
        platform, span = "tiktok", "lifetime to export"
        f = {"video_views": col("video views", "views", "total views"), "shares": col("shares", "total shares"),
             "saves": col("saves", "favorites", "total saves", "total favorites"),
             "follows": col("new followers", "followers gained", "total new followers")}
        counts = {"views": "video_views", "sends": "shares", "saves": "saves", "follows": "follows"}
        avg = col("average watch time (s)", "average watch time", "avg watch time (s)", "average time watched (s)")
        total = col("total play time (s)", "total watch time (s)", "total time watched (s)")
        avg_field = "avg_watch_time_s"
    elif kind == "manual_screenshot":
        conf = c.get("confirmation") or {}
        if (conf.get("confirmed") is not True or conf.get("mode") not in ("fixture", "human", "jev")
                or (conf["mode"] != "fixture" and not (isinstance(conf.get("ref"), str) and conf["ref"].strip()))):
            raise ValueError("unconfirmed source record")
        f, platform, native = c["fields"], c["platform"], c["native_id"]
        counts = {k: k for k in ("views", "sends", "saves", "follows")}
        hold, hold_field = f.get("three_sec_hold"), "three_sec_hold"
        avg, avg_field, total = f.get("avg_watch_s"), "avg_watch_s", f.get("total_watch_s")
        span = c.get("native_window", "as shown in the screenshot")
    else:
        raise ValueError("unsupported source export")
    if not native:
        raise ValueError("missing native identity")
    cells = {}
    for k, field in counts.items():
        if f.get(field) is not None:
            v = number(f[field])
            if v != int(v):
                raise ValueError("fractional source count")
            cells[k] = (int(v), int(v), 1, field, False)
    views = cells.get("views", (0,))[0]
    if views > 0:
        if hold is not None:
            rate = number(hold)
            if rate > 1:
                raise ValueError("invalid source rate")
            rate = 1 - rate if hold_field == "reels_skip_rate" else rate
            cells["three_sec_hold"] = (round(rate, 6), round(views * rate), views, hold_field, True)
        if avg is not None:
            value = number(avg)
            numerator = number(total) if total is not None else value * views
            cells["avg_watch_s"] = (round(value, 4), round(numerator, 3), views, avg_field, total is None)
    zone = c["timezone"]
    if not isinstance(zone, str):
        raise ValueError("invalid source timezone")
    zone = zone.strip()
    ZoneInfo(zone)
    return platform, str(native), c["captured_at"], zone, span, cells


def export_reads(ctx):
    out, origins = {}, {}
    base = ctx.path(EXPORTS).resolve()
    for entry in ctx.json(f"{EXPORTS}/replay.json")["files"]:
        name, kind = entry["file"], entry["kind"]
        path = ctx.path(f"{EXPORTS}/{name}")
        if not path.resolve().is_relative_to(base):
            raise ValueError("export path outside replay directory")
        text = ctx.text(path)
        if kind == "tiktok_studio_csv":
            rows = csv.reader(io.StringIO(text))
            header = next(rows, [])
            if not header:
                raise ValueError("empty CSV")
            records = []
            for i, row in enumerate(rows, 2):
                if not any(v.strip() for v in row):
                    continue
                if len(row) != len(header):
                    raise ValueError("CSV row width differs from header")
                records.append((f"{name}:line {i}", {"fields": {k.strip().lower(): v for k, v in zip(header, row)},
                                "captured_at": entry["captured_at"], "timezone": entry["timezone"]}))
        else:
            doc = json.loads(text)
            records = doc.get("records" if kind == "manual_screenshot" else "captures", doc) if isinstance(doc, dict) else doc
            records = records if isinstance(records, list) else [records]
            records = [(f"{name}[{i}]", c) for i, c in enumerate(records)]
        for origin, record in records:
            source = (kind, record)
            if origin in origins and origins[origin] != source:
                raise ValueError("ambiguous source origin")
            origins[origin] = source
            out[origin] = (kind, *source_cells(kind, record))
    return out


def reading_key(pid, window, source, captured, cells):
    # In-window imports dedupe by values and counts; stray captures also keep their time.
    return (pid, window, source, ts(captured) if window is None else None,
            tuple((k, *cells[k][:3]) for k in sorted(cells)))


def run(ctx):
    parts = []
    all_mets = ctx.jsonl(f"{R}/metrics.jsonl")
    mets = current(all_mets)
    posts = {p["id"]: p for p in current(ctx.jsonl(f"{R}/posts.jsonl"))}
    specs = current(ctx.jsonl(f"{R}/specs.jsonl"))
    scripts = {s["id"] for s in current(ctx.jsonl(f"{R}/scripts.jsonl"))}
    reads = [m for m in mets if m.get("source") != "missed_window"]
    missed = [m for m in mets if m.get("source") == "missed_window"]
    by = defaultdict(set)
    for m in mets:
        if m.get("window"):
            by[m["post_id"]].add(m["window"])
    identities, invalid = {}, set()
    for pid, p in posts.items():
        keys = post_keys(p)
        if not keys:
            invalid.add(pid)
        for key in keys:
            if key in identities:
                invalid.update((pid, identities[key]))
            identities[key] = pid
    full = [p for p in posts if by[p] >= set(START)]
    distinct = [p for p in full if p not in invalid]
    parts.append(("at least 10 rehearsal posts hold a row for each of 24 h, 48 h and 7 d (a read, or an explicit missed row)", len(distinct) >= 10 and len(posts) >= 10 and not invalid, f"{len(distinct)} of {len(posts)} distinct posts have all three; duplicate or missing identities {sorted(invalid)[:3]}"))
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
            late.append((m["post_id"], age))
    parts.append(("every read's window is the one this check computes from capture time minus publication time (24 h, 48 h, 7 d with 6, 6 and 12 h of tolerance); reads outside any window carry none", not wrong and bool(reads), f"{len(reads)} reads; wrong window {wrong[:3]}; no-window reads {[(pid, round(age, 1)) for pid, age in late]}"))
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
    # Bind stored reads to source bytes, and every distinct export to a retained read.
    source_bad = []
    try:
        exports = export_reads(ctx)
        retained_ids, represented = {m["id"] for m in reads}, set()
        for m in (m for m in all_mets if m.get("source") != "missed_window"):
            d, p = m.get("data") or {}, posts.get(m["post_id"], {})
            kind, platform, native, captured, zone, span, cells = exports[d["origin"]]
            if (m["source"] != kind or (platform, "native", native) not in post_keys(p)
                    or ts(m["captured_at"]) != ts(captured) or m.get("timezone") != zone or d.get("native_window") != span):
                source_bad.append(f"{m['id']} source identity/time/span")
            for k in VALUES:
                mm = (d.get("metric_meta") or {}).get(k) or {}
                num, den = (m.get("numerators") or {}).get(k), (m.get("denominators") or {}).get(k)
                if k not in cells:
                    if m.get(k) is not None or num is not None or den is not None or mm.get("status") != "unavailable" or not str(mm.get("reason") or "").strip():
                        source_bad.append(f"{m['id']}.{k} absent from export")
                elif ((m.get(k), num, den, mm.get("field"), mm.get("derived")) != cells[k]
                      or mm.get("status") != "ok" or mm.get("source") != kind or mm.get("timezone") != zone
                      or mm.get("native_window") != span or mm.get("window") != m.get("window")):
                    source_bad.append(f"{m['id']}.{k} differs from export")
            if m["id"] in retained_ids:
                represented.add(reading_key(m["post_id"], m.get("window"), kind, captured, cells))
        for origin, (kind, platform, native, captured, zone, span, cells) in exports.items():
            pid = identities.get((platform, "native", native))
            if pid is None:
                source_bad.append(f"{origin} has no matching post")
                continue
            window = window_of((ts(captured) - ts(posts[pid]["posted_at"])).total_seconds() / 3600)
            if reading_key(pid, window, kind, captured, cells) not in represented:
                source_bad.append(f"{origin} has no retained reading")
            if window and (pid, window) in miss_w:
                source_bad.append(f"{pid}/{window} missed despite available export {origin}")
    except (OSError, ValueError, KeyError, TypeError, AttributeError, IndexError) as e:
        source_bad.append(f"source export cannot be verified ({type(e).__name__})")
    parts.append(("every read's values, availability and provenance match independently recomputed source exports; every distinct export is retained and no available window is missed", bool(reads) and not source_bad, f"source mismatches {source_bad[:3]}"))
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
                ZoneInfo(mm.get("timezone") or "")
                tz = True
            except Exception:
                tz = False
            if v is None or num is None or not den or not mm.get("source") or not tz or mm.get("window") != m.get("window") or not mm.get("field"):
                bad.append(f"{m['id']}.{k}")
            elif not reproduces(k, v, num, den):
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
        if m.get("three_sec_hold") is not None and fld not in HOLD_FIELDS:
            holdbad.append(m["id"])
        if re.match(r"(?:tiktok|youtube|yt)", str(m.get("source", "")), re.I) and m.get("three_sec_hold") is not None:
            holdbad.append(m["id"])
    nh = sum(1 for m in reads if m.get("three_sec_hold") is not None)
    # a source that has no hold field reads 'unavailable' with a reason: that is the honest read and counts as the hold being handled
    nh_un = sum(1 for m in reads if (((m.get("data") or {}).get("metric_meta") or {}).get("three_sec_hold") or {}).get("status") == "unavailable"
                and str((((m.get("data") or {}).get("metric_meta") or {}).get("three_sec_hold") or {}).get("reason") or "").strip() and m.get("three_sec_hold") is None)
    parts.append(("hold is present only when its source field is a hold or skip-rate field; TikTok and YouTube rows have none", (nh >= 1 or nh_un >= 1) and not holdbad, f"{nh} hold values, {nh_un} unavailable with a reason; bad {holdbad[:3]}"))
    # duplicates and conflicts
    keys = [m.get("idempotency_key") for m in all_mets]
    dups = len(keys) - len(set(keys))
    grp = defaultdict(list)
    for m in reads:
        if m.get("window"):
            grp[conflict_key(m)].append(m)
    conf = []
    for g in grp.values():
        pairs = [(a, b) for i, a in enumerate(g) for b in g[i + 1:] if disagrees(a, b)]
        if pairs:
            conf.append(pairs)
    cflag = all((x.get("data") or {}).get("disputed") is True for pairs in conf for pair in pairs for x in pair)
    stored = {m["id"]: m for m in all_mets}
    successors = defaultdict(list)
    for m in all_mets:
        if m.get("supersedes"):
            successors[m["supersedes"]].append(m["id"])

    def resolve(rid):
        seen = set()
        while isinstance(rid, str) and rid in stored and rid not in seen:
            seen.add(rid)
            newer = successors.get(rid, [])
            if not newer:
                return stored[rid]
            if len(newer) != 1:
                return None
            rid = newer[0]
        return None

    bad_refs = []
    for m in all_mets:
        refs = (m.get("data") or {}).get("conflicts_with", [])
        if not isinstance(refs, list):
            bad_refs.append(m["id"])
            continue
        a = resolve(m["id"])
        for ref in refs:
            b = resolve(ref)
            if not (a and b and a.get("window") and conflict_key(a) == conflict_key(b) and disagrees(a, b)
                    and all((x.get("data") or {}).get("disputed") is True for x in (a, b))):
                bad_refs.append(m["id"])
    # Stray imports include capture time in their identity; missed rows are unique per post/window/source.
    seen, same = set(), []
    for m in mets:
        identity = (m["post_id"], m.get("window"), m["source"],
                    ts(m["captured_at"]) if not m.get("window") else None,
                    tuple((m.get(k), (m.get("numerators") or {}).get(k),
                           (m.get("denominators") or {}).get(k)) for k in VALUES))
        if identity in seen:
            same.append(m["id"])
        seen.add(identity)
    cflag = cflag and not same
    parts.append(("no two stored rows share an idempotency key; a post, window and source tier with two different readings keeps both, each marked disputed; every conflict reference stays stored and resolves through supersession", dups == 0 and len(conf) >= 1 and cflag and not bad_refs, f"duplicate keys {dups}; conflict groups {len(conf)}; all marked and different {cflag}; identical readings {same[:2]}; invalid conflict references {bad_refs[:3]}"))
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

"""H2 (CMD plus HUMAN): the Monday review and the dashboard. Parses dashboard.html itself: section order, rehearsal figures confined to their own view,
no outside loads; runs every SQL query printed on the page against a private copy of data/engine.sqlite and compares with the printed value (includes the 10
spot-check figures); recomputes live counts and 7 d views from the JSONL rows; parses monday.md for winners, losers, shared fields, one experiment with a stop
rule, three changes and the 'not tuned' line. The person's read-through is the HUMAN half."""
import html
import math
import re
import shutil
import sqlite3
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
from html.parser import HTMLParser
from pathlib import Path

from verify import checklib

SECS = ["business", "content", "rehearsal", "production", "checks"]
EXPORTS = {f"biz_{k}": k for k in ("paid_pilots", "accepted_work", "cash_collected_usd", "booked_calls")}
EXPORTS.update({f"biz_attr_{k}": k for k in ("direct", "self_reported", "unattributed")})


def run(ctx):
    L = ctx.rel(ctx.O / "learning")
    D = data_base(ctx)   # the package's frozen input snapshot when it has one, else the live data folder
    t = ctx.text(f"{L}/dashboard.html")
    parts = dashboard_structure(t)
    ext = network_refs(t)
    parts.append(("dashboard.html loads nothing from outside (no src, href, action, import or url that is not # or data:)", len(t) > 1000 and not ext, f"{ext[:3]}"))
    # SQL on the page, run here
    rows = re.findall(r'<tr><td class="v">([^<]+)</td><td>(.*?)</td><td class="v">([^<]+)</td><td>(.*?)</td></tr>', t, re.S)
    figures = figure_text(t)
    vals = {fid: dv for fid, dv, _ in figures}
    # the visible text of every figure must say what its data-value says (rounded to the digits shown)
    vis_bad = []
    for fid, dv, txt in figures:
        if not visible_matches(dv, txt):
            vis_bad.append(f"{fid}: shows {txt!r}, value {dv!r}")
    parts.append(("every figure's complete visible text equals its data-value (rounded to the digits shown)", len(vals) >= 40 and len(figures) == len(vals) and not vis_bad, f"{len(vals)} figures; mismatches {vis_bad[:3]}"))
    # Numeric figures without SQL need a known export field or an independent derived-value recompute.
    row_ids = [r[0] for r in rows]
    nosql_num = [r[0] for r in rows if not re.search(r"<pre>", r[3]) and _num(vals.get(r[0])) is not None and not is_derived(r[0]) and r[0] not in EXPORTS]
    parts.append(("every figure has one row in the checks table; numeric figures have printed SQL or a known export or derived source recomputed here", set(row_ids) == set(vals) and len(row_ids) == len(set(row_ids)) and not nosql_num,
                  f"{len(rows)} rows, {len(vals)} figures; missing rows {sorted(set(vals) - set(row_ids))[:3]}; numbers without SQL {nosql_num[:3]}"))
    ep = ctx.path(f"{D}data/business_export.json")
    ctx.sha(ep)
    exports = export_values(ctx.json(ep) if ep.is_file() and ep.stat().st_size <= 1_000_000 else None)
    exp_bad = [f for f, v in exports.items() if not number_matches(vals.get(f), v, 0)]
    parts.append(("every business-export figure equals its independently validated field in data/business_export.json (missing or invalid values are unavailable)",
                  not exp_bad, f"{len(exports)} export figures; wrong {exp_bad[:3]}"))
    sources = exports | source_values(ctx, D)
    src_bad = [f for f, v in vals.items() if not is_derived(f) and (f not in sources or not number_matches(v, sources[f]))]
    parts.append(("every non-lift figure has a supported meaning and equals an independent source-row recompute, regardless of its printed SQL",
                  not src_bad, f"unsupported or wrong figures {src_bad[:3]}"))
    tmp = checklib.tempdir("h2-")
    mism, nq, nosrc = [], 0, []
    der_bad, nder = [], 0
    lf, calibration = {}, None
    try:
        # rebuild the SQLite index from the JSONL rows in a temp copy (never the shipped data/engine.sqlite)
        from _lib import db
        from _lib.data import Store
        (tmp / "data" / "_rehearsal").mkdir(parents=True)
        for f in ctx.path(f"{D}data").glob("*.jsonl"):
            shutil.copy(f, tmp / "data" / f.name)
        for f in ctx.path(f"{D}data/_rehearsal").glob("*.jsonl"):
            shutil.copy(f, tmp / "data" / "_rehearsal" / f.name)
        db.rebuild(Store(tmp))
        con = sqlite3.connect(f"file:{tmp / 'data' / db.DB_NAME}?mode=ro", uri=True, cached_statements=0)   # no statement cache: the authorizer must see every query's reads
        reads = set()

        def auth(action, a1, a2, dbname, src):
            if action == sqlite3.SQLITE_READ:
                reads.add(a1)
                return sqlite3.SQLITE_OK
            return sqlite3.SQLITE_OK if action in (sqlite3.SQLITE_SELECT, sqlite3.SQLITE_FUNCTION, getattr(sqlite3, "SQLITE_RECURSIVE", 33)) else sqlite3.SQLITE_DENY
        con.set_authorizer(auth)
        for fid, _, _, chk in rows:
            m = re.search(r"<pre>(.*?)</pre>", chk, re.S)
            if not m:
                continue
            nq += 1
            reads.clear()
            try:
                r = con.execute(html.unescape(m.group(1))).fetchall()
                v = r[0][0] if r else None
                ok = sql_value_matches(vals.get(fid), r)
                if not reads:
                    nosrc.append(fid)
            except Exception as e:
                ok = False
                v = f"error {str(e)[:40]}"
            if not ok:
                mism.append(f"{fid}: page {vals.get(fid)} sql {v}")
        con.close()
        # the derived rehearsal figures, recomputed from the JSONL rows (H1 checks the lift formula itself by hand)
        from learn import join as ljoin, lift as llift
        mt = re.search(r"from the engine data files at (\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)", t)
        if not mt:
            der_bad.append("the page does not state the time it was computed for")
        else:
            now = datetime.strptime(mt.group(1), "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
            posts, _ = ljoin.join_posts(Store(tmp), rehearsal=True, now=now)
            lf = llift.lifts_for_all(posts, "7d")
            calibration = calibration_values(posts, lf, ctx.jsonl(f"{D}data/_rehearsal/judgements.jsonl"))
            for fid in [f for f in vals if f.startswith("lift:")]:
                _, pid, metric, _w = fid.split(":")
                want = ((lf.get(pid) or {}).get("metrics", {}).get(metric) or {}).get("lift")
                nder += 1
                if pid not in lf or _w != "7d" or metric not in lf[pid]["metrics"] or not number_matches(vals[fid], want, 1e-4):
                    der_bad.append(f"{fid}: page {vals[fid]} recomputed {want}")
            cls = [e["class"] for e in lf.values()]
            for fid, c in (("reh_winners", "winner"), ("reh_losers", "loser"), ("reh_nolift", "unavailable")):
                nder += 1
                if _num(vals.get(fid)) != cls.count(c):
                    der_bad.append(f"{fid}: page {vals.get(fid)} recomputed {cls.count(c)}")
    except Exception as e:
        mism.append(f"rebuild or query failed: {type(e).__name__}: {str(e)[:80]}")
        der_bad.append(f"recompute failed: {type(e).__name__}")
    finally:
        checklib.rmtree(tmp)
    parts.append(("every derived rehearsal figure (each lift at 7 d and the winner, loser and no-lift counts) equals a recompute from the JSONL rows at the time the page states",
                  nder >= 4 and not der_bad, f"{nder} derived figures; wrong {der_bad[:3]}"))
    parts.append(("every figure whose SQL the page prints (50, which includes any 10 a spot check could pick) equals that SQL, run read-only (SELECT only) on an index this check rebuilt from the JSONL rows in a temp dir, and each query reads a table",
                  nq >= 40 and not mism and not nosrc, f"{nq} queries run; mismatches {mism[:3]}; queries that read no table {nosrc[:3]}"))
    # independent recompute from the JSONL rows
    arows = ctx.jsonl(f"{D}data/assets.jsonl")
    sup = {a.get("supersedes") for a in arows if a.get("supersedes")}
    assets = len({a.get("id") for a in arows if a.get("id") not in sup})
    shown = vals.get("prod_assets")
    allm = ctx.jsonl(f"{D}data/_rehearsal/metrics.jsonl")
    bad_v = []
    for fid, v in vals.items():
        if fid.startswith("views7d:"):
            pid = fid.split(":", 1)[1]
            try:
                ok = number_matches(v, views7d(allm, pid), 0)
            except ValueError:
                ok = False
            if not ok:
                bad_v.append(fid)
    n7 = sum(1 for f in vals if f.startswith("views7d:"))
    parts.append(("the 7 d view counts on the page equal the values recomputed here from the rehearsal metrics rows, and the production asset count equals the rows of data/assets.jsonl", n7 >= 10 and not bad_v and str(shown) == str(assets), f"{n7} view figures; wrong {bad_v[:3]}; assets on page {shown}, in data {assets}"))
    # monday.md
    md = ctx.text(f"{L}/monday.md")
    cal_ok = calibration_matches((ctx.json(f"{L}/review.facts.json") or {}).get("calibration"), md, calibration)
    parts.append(("calibration matches independently recomputed eligible pairs and correlations; below 30 eligible posts it is not tuned",
                  cal_ok, f"eligible pairs {(calibration or {}).get('n_pairs')}; needed 30"))
    mon_bad = monday_numbers(md, lf, allm)
    parts.append(("every numeric view and lift cell and every winner/loser class in monday.md equals the complete source-row recompute",
                  bool(re.search(r"^\|\s*pst_", md, re.M)) and not mon_bad, f"wrong cells {mon_bad[:3]}"))
    win = md.split("## Winners", 1)[-1].split("\n## ", 1)[0] if "## Winners" in md else ""
    los = md.split("## Losers", 1)[-1].split("\n## ", 1)[0] if "## Losers" in md else ""
    nw = len(re.findall(r"^\| pst_", win, re.M))
    nl = len(re.findall(r"^\| pst_", los, re.M))
    exp = md.split("## One experiment", 1)[-1].split("\n## ", 1)[0] if "## One experiment" in md else ""
    chg = md.split("## Three proposed changes", 1)[-1].split("\n## ", 1)[0] if "## Three proposed changes" in md else ""
    rposts = {p.get("id") for p in ctx.jsonl(f"{D}data/_rehearsal/posts.jsonl")}
    npost = len(rposts)
    # Shared fields must hold on each listed post's spec; monday_numbers checks their classes.
    wid = re.findall(r"^\| (pst_\w+)", win, re.M)
    lid = re.findall(r"^\| (pst_\w+)", los, re.M)
    specs = {s.get("post_id"): s for s in current_rows(ctx.jsonl(f"{D}data/_rehearsal/specs.jsonl"))}
    scripts = {s.get("id"): s for s in current_rows(ctx.jsonl(f"{D}data/_rehearsal/scripts.jsonl"))}

    wl_bad = [p for p in wid + lid if p not in rposts or p not in specs]
    nfield = 0
    for label, ids in (("winner", wid), ("loser", lid)):
        n, bad = shared_fields(win if label == "winner" else los, label, ids, specs, scripts)
        nfield += n
        wl_bad.extend(bad)
    parts.append(("every winner and loser in monday.md is a rehearsal post with a spec, and each shared field named holds on every one of their specs",
                  bool(wid) and bool(lid) and nfield >= 2 and not wl_bad, f"{len(wid)} winners, {len(lid)} losers; {nfield} shared fields checked; problems {wl_bad[:3]}"))
    parts.append(("monday.md lists winners and losers (each with a shared-fields line), exactly one experiment with a stop rule and a variable, three numbered changes with evidence, and 'not tuned' while fewer than 30 posts exist", nw >= 1 and nl >= 1 and "Shared by every winner" in md and "Shared by every loser" in md
                  and len(re.findall(r"\*\*Variable:\*\*", exp)) == 1 and re.search(r"\*\*Stop rule:\*\*\s*\S.{30,}", exp) is not None and re.findall(r"^(\d+)\. ", chg, re.M) == ["1", "2", "3"] and "Evidence:" in chg and ("not tuned" in md or npost >= 30),
                  f"{nw} winners, {nl} losers; {npost} posts; changes {re.findall(r'^(.)[.] ', chg, re.M)}"))
    parts.append(("monday.md is marked as an internal rehearsal and applies nothing (a person decides; no change is marked applied)", "INTERNAL REHEARSAL" in md and "None is applied" in md, ""))
    # the frozen input snapshot (audit 2026-11-19 action 12): every input file is hashed in the manifest, and each frozen
    # JSONL copy is still the exact start of its append-only live file (later appends are fine; a rewrite is not)
    snap_ok, snap_detail = snapshot_part(ctx)
    parts.append(("the package's figures come from its frozen input snapshot: manifest.json verifies, and every frozen JSONL copy is an unchanged prefix of its live file",
                  snap_ok, snap_detail))
    # the pipeline's own H2 checks, run here fresh on the written files (no spot check: it rebuilds data/engine.sqlite;
    # this check's own SQL pass above replaces it), never the stored checks/H2.json
    try:
        from _lib.data import Store
        rec = delegated_h2(Store(ctx.path(D) if D else ctx.root), ctx.path(L), t, cal_ok)
    except Exception as e:
        rec = {"id": "H2", "ok": False, "failed": [f"{type(e).__name__}: {str(e)[:80]}"]}
    parts.append(("learn verify's own H2 checks, run fresh here on the written files, list no failed check", rec.get("id") == "H2" and rec.get("ok") is True and not rec.get("failed"), f"failed {rec.get('failed')}"))
    parts.append(checklib.tests_part(ctx, "engine test --only learn", "learn", min_tests=15))
    pend = []
    hh = ctx.text(f"{L}/human-H2.md")
    if re.search(r"reviewer:\s*_{3,}", hh) or not hh:
        pend.append("a named person reads dashboard.html and monday.md and answers the four questions in human-H2.md, then replies `approve <digest>` in the Slack #agent-inbox thread of the Monday card")
    rec = checklib.human(ctx, parts, record_ids=("H2-monday-read",), pending_extra=pend, who="Devin")
    if rec.get("passed"):
        return ctx.waiting(rec["observed"], "Devin: Monday review read-through (HUMAN)", parts=rec.get("parts"))
    return rec


def is_derived(fid):
    return fid.startswith("lift:") or fid in ("reh_winners", "reh_losers", "reh_nolift")


def _num(x):
    try:
        v = float(str(x).replace(",", "").replace("$", "").replace("%", "").strip())
        return v if math.isfinite(v) else None
    except (TypeError, ValueError):
        return None


def number_matches(shown, want, tol=None):
    if want is None:
        return shown == "unavailable"
    try:
        a, b = Decimal(str(shown).replace(",", "")), Decimal(str(want))
    except (InvalidOperation, TypeError, ValueError):
        return False
    if tol is None:
        tol = 0 if type(want) is int else 1e-6
    return a.is_finite() and b.is_finite() and abs(a - b) <= Decimal(str(tol)) * max(Decimal(1), abs(b))


def sql_value_matches(shown, rows):
    return len(rows) == 1 and len(rows[0]) == 1 and number_matches(shown, rows[0][0])


def data_base(ctx):
    """'' (the live engine root) for a package built before input snapshots, else '<L>/input-snapshot/'."""
    from learn import snapshot
    L = ctx.rel(ctx.O / "learning")
    return f"{L}/{snapshot.SNAP_DIR}/" if ctx.path(f"{L}/{snapshot.RECORD}").is_file() else ""


def snapshot_part(ctx):
    from _lib import manifest as mf
    from learn import snapshot
    L = ctx.rel(ctx.O / "learning")
    if not ctx.path(f"{L}/{snapshot.RECORD}").is_file():
        return False, "no input-snapshot.json: the package was built before frozen inputs; rebuild with `bin/engine learn build --rehearsal`"
    out = ctx.path(L)
    rec = ctx.json(out / snapshot.RECORD)
    manifest = ctx.json(out / "manifest.json")
    entries = rec.get("files") if isinstance(rec, dict) else None
    if not isinstance(entries, list) or not entries or rec.get("schema") != snapshot.SCHEMA or rec.get("dir") != snapshot.SNAP_DIR:
        return False, "invalid or empty snapshot record"
    frozen = out / snapshot.SNAP_DIR
    consumed = {p.relative_to(out).as_posix() for p in (frozen / "data").rglob("*.jsonl") if p.is_file()}
    export = frozen / "data/business_export.json"
    if export.is_file():
        consumed.add(export.relative_to(out).as_posix())
    declared = []
    for e in entries:
        if not isinstance(e, dict) or not isinstance(e.get("source"), str):
            return False, "invalid snapshot entry"
        source = Path(e["source"])
        name = f"{snapshot.SNAP_DIR}/{source.as_posix()}"
        p = out / name
        if source.is_absolute() or ".." in source.parts or not source.is_relative_to("data") or e.get("snapshot") != name \
                or not p.resolve().is_relative_to(frozen.resolve()) or not (ctx.root / source).resolve().is_relative_to(ctx.root.resolve()) \
                or e.get("append_only") is not (source.suffix == ".jsonl") or not p.is_file() \
                or type(e.get("bytes")) is not int or e["bytes"] != p.stat().st_size or ctx.sha(p) != e.get("sha256"):
            return False, "snapshot entry has invalid source, cutoff, hash or append-only flag"
        declared.append(name)
    inputs = {e.get("path") for e in (manifest or {}).get("inputs", []) if isinstance(e, dict)}
    if not consumed or len(declared) != len(set(declared)) or set(declared) != consumed or not consumed <= inputs:
        return False, "snapshot record and manifest must cover every consumed frozen input exactly once"
    rep = snapshot.check_live(ctx.path(L), ctx.root)
    man = mf.verify(ctx.path(f"{L}/manifest.json"))
    states = sorted({f["state"] for f in rep["files"]})
    return rep["ok"] and man.ok, f"cutoff {rep['cutoff_at']}; {len(rep['files'])} frozen files, states {states}; manifest ok {man.ok}; problems {(rep['problems'] + [str(p) for p in man.problems])[:3]}"


def current_rows(rows):
    gone = {r.get("supersedes") for r in rows if r.get("supersedes")}
    return [r for r in rows if r.get("id") not in gone]


def source_values(ctx, D=""):
    from measure import fixtures

    def current(table, rehearsal=False):
        return current_rows(ctx.jsonl(f"{D}data/{'_rehearsal/' if rehearsal else ''}{table}.jsonl"))

    latest = {}
    for r in current("aeo_checks"):
        pid = str(r.get("prompt_id", ""))
        if r.get("engine") == "site-check" or r.get("status") != "ok" or not pid.isdigit() or not 1 <= int(pid) <= 20:
            continue
        key = (r["engine"], pid)
        if key not in latest or r["observed_at"] > latest[key]["observed_at"]:
            latest[key] = r
    observed = {pid for _, pid in latest}
    cited = {pid for (_, pid), r in latest.items() if (r.get("data") or {}).get("citation") is True}
    out = {"cite_prompts_observed": len(observed), "cite_prompts_cited": len(cited) if observed else None}
    for engine in {e for e, _ in latest} | {"chatgpt", "claude", "gemini", "google_ai_mode"}:
        got = [r for (e, _), r in latest.items() if e == engine]
        out[f"cite_{engine}_observed"] = len(got)
        out[f"cite_{engine}_cited"] = sum((r.get("data") or {}).get("citation") is True for r in got) if got else None
    live = ctx.jsonl(f"{D}data/posts.jsonl")
    fixture_ids = {r["id"] for r in live if fixtures.post_fixture_reason(r)}
    out["live_posts"] = sum(not fixtures.post_fixture_reason(r) for r in current_rows(live))
    out["live_metric_rows"] = sum(not fixtures.metric_fixture_reason(r, fixture_ids) for r in current("metrics"))
    for table in ("scripts", "renders", "assets", "judgements"):
        out[f"prod_{table}"] = len(current(table))
    posts, metrics = current("posts", True), current("metrics", True)
    out["reh_posts"] = len(posts)
    for fid, status in (("reh_reads", "ok"), ("reh_stray", "stray"), ("reh_missed", "missed")):
        out[fid] = sum((r.get("data") or {}).get("status") == status for r in metrics)
    out["reh_disputed"] = sum(bool((r.get("data") or {}).get("disputed")) for r in metrics)
    for fid, metric in (("reh_hold_na", "three_sec_hold"), ("reh_watch_na", "avg_watch_s")):
        out[fid] = sum((r.get("data") or {}).get("status") == "ok" and r.get(metric) is None for r in metrics)
    for p in posts:
        out[f"views7d:{p['id']}"] = views7d(metrics, p["id"])
    for platform, metric, fid in [(p, "views", f"reh_views7d_{p}") for p in ("instagram", "tiktok", "youtube")] + [
            ("instagram", "three_sec_hold", "reh_hold7d_instagram_mean")]:
        values = [views7d(metrics, p["id"], metric) for p in posts if p.get("platform") == platform]
        values = [v for v in values if v is not None]
        out[fid] = (sum(values) / len(values) if metric == "three_sec_hold" else sum(values)) if values else None
    return out


def shared_fields(section, label, ids, specs, scripts):
    from measure.definitions import duration_band

    lines = re.findall(rf"^Shared by every {label}[^:\n]*:(.*)$", section, re.M)
    if len(lines) != 1 or not ids:
        return 0, [f"{label}: missing or duplicate shared-fields line or empty group"]
    n, bad = 0, []
    for claim in lines[0].split(". Blocks in common:", 1)[0].rstrip(". ").split(";"):
        m = re.fullmatch(r"\s*(\w+)\s*=\s*(\S(?:.*\S)?)\s*", claim)
        if not m:
            bad.append(f"{label}: unsupported shared-field claim")
            continue
        fld, val = m.groups()
        n += 1
        for pid in ids:
            spec = specs.get(pid, {})
            script = scripts.get(spec.get("script_id"), {})
            data = spec.get("data") or {}
            if fld == "length_band":
                seconds = spec.get("length_s")
                have = duration_band(seconds) if not isinstance(seconds, bool) and _num(seconds) is not None and isinstance(seconds, (int, float)) else None
            elif fld in ("pillar", "ending_type", "format"):
                have = data.get(fld) or ((script.get("data") or {}).get(fld) if fld == "format" else script.get(fld))
            else:
                have = spec.get(fld, data.get(fld))
            if have is None or str(have) != val:
                bad.append(f"{label}s do not all share {fld} = {val}")
                break
    return n, bad


def visible_matches(dv, txt):
    """Percentages display the source ratio times 100, rounded to the shown precision."""
    txt = txt.strip()
    a, b = _num(txt), _num(dv)
    if a is None or b is None:
        return txt == dv == "unavailable"
    dec = len(txt.replace(",", "").rstrip("%").split(".")[1]) if "." in txt else 0
    tol = 0.5 * 10 ** -dec + 1e-9
    return abs(a - (b * 100 if "%" in txt else b)) <= tol


def css_text(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\\(?:\r\n|[\n\r\f])", "", css)

    def unescape(m):
        s = m[1].strip()
        n = int(s, 16) if re.fullmatch(r"[0-9a-fA-F]{1,6}", s) else None
        return (chr(n) if 0 < n <= 0x10ffff and not 0xd800 <= n <= 0xdfff else "\ufffd") if n is not None else m[1]

    return re.sub(r"\\([0-9a-fA-F]{1,6}(?:\r\n|[ \t\r\n\f])?|[^\r\n\f])", unescape, css)


def visibility_styles(css):
    out = []
    allowed = {"display": "none block inline inline-block flex inline-flex grid inline-grid contents table table-row table-cell list-item flow-root",
               "visibility": "visible hidden collapse inherit initial unset", "content-visibility": "visible hidden"}
    for key, value in re.findall(r"(?:^|[;{])\s*([\w-]+)\s*:\s*([^;{}]*)", css_text(css).lower()):
        important = bool(re.search(r"!\s*important\s*$", value))
        value = re.sub(r"!\s*important\s*$", "", value).strip()
        if key in allowed:
            if value not in allowed[key].split():
                raise ValueError("unsupported CSS visibility value")
        elif key == "opacity":
            if _num(value) is None or not 0 <= float(value) <= 1:
                raise ValueError("unsupported CSS opacity")
        elif key in ("font", "font-size"):
            length = r"([+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:e[+-]?\d+)?)(px|pt|pc|in|cm|mm|q|em|rem|ex|ch|lh|rlh|vw|vh|vmin|vmax|%)"
            size = value if key == "font-size" else next(iter(re.findall(
                rf"(?:^|\s)((?:{length})|(?:clamp|min|max)\([^()]*\))(?=[/\s]|$)", value)), ("",))[0]
            sizes = re.fullmatch(r"(clamp|min|max)\(([^()]*)\)", size)
            terms = sizes[2].split(",") if sizes else [size]
            if sizes and sizes[1] == "clamp" and len(terms) != 3:
                raise ValueError("unsupported CSS font size")
            if any(not (m := re.fullmatch(length, term.strip())) or float(m[1]) <= 0 or not math.isfinite(float(m[1])) for term in terms):
                raise ValueError("zero or unresolved font size cannot prove visible text")
            continue
        else:
            continue
        out.append((key, value, important))
    return out


def concealed(key, value):
    return (key == "display" and value == "none" or key == "visibility" and value in ("hidden", "collapse")
            or key == "content-visibility" and value == "hidden" or key == "opacity" and float(value) == 0)


class _Figures(HTMLParser):
    VOID = set("area base br col embed hr img input link meta param source track wbr".split())

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.rows, self.stack = [], []
        self.sections, self.locations, self.text = [], [], {}
        self.styles, self.inline_visibility = [], False

    def handle_starttag(self, tag, attrs):
        if len({k for k, _ in attrs}) != len(attrs):
            raise ValueError("duplicate HTML attributes")
        attrs, row = dict(attrs), None
        style = {k: v for k, v, _ in sorted(visibility_styles(attrs.get("style") or ""), key=lambda d: d[2])}
        self.inline_visibility |= bool(style) or "hidden" in attrs
        blocked = bool(self.stack and self.stack[-1][3]) or "hidden" in attrs or tag in ("head", "script", "style", "template") \
            or any(concealed(k, v) for k, v in style.items() if k != "visibility")
        visibility = style.get("visibility", "inherit")
        if visibility in ("inherit", "unset"):
            visibility = self.stack[-1][4] if self.stack else "visible"
        elif visibility == "initial":
            visibility = "visible"
        section = attrs.get("id") if tag == "section" else None
        if tag == "section":
            self.sections.append(section)
            self.text.setdefault(section, [])
        if "data-figure" in attrs:
            row = (attrs["data-figure"], attrs.get("data-value", ""), [])
            self.rows.append(row)
            ancestors = [sid for _, _, sid, _, _ in self.stack if sid is not None]
            self.locations.append((row[0], ancestors + ([section] if section is not None else [])))
        if tag not in self.VOID:
            self.stack.append((tag, row, section, blocked, visibility))

    def handle_startendtag(self, tag, attrs):
        if tag not in self.VOID:
            raise ValueError("self-closing non-void HTML element")
        self.handle_starttag(tag, attrs)

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break

    def handle_data(self, data):
        if self.stack and self.stack[-1][0] == "style":
            self.styles.append(data)
        if self.stack and (self.stack[-1][3] or self.stack[-1][4] != "visible"):
            return
        for _, row, section, _, _ in self.stack:
            if row is not None:
                row[2].append(data)
            if section is not None:
                self.text[section].append(data)


def parse_figures(page):
    parser = _Figures()
    parser.feed(page)
    parser.close()
    if any(row is not None or section is not None for _, row, section, _, _ in parser.stack):
        raise ValueError("unclosed figure or section element")
    # Refuse concealment or stylesheet overrides that need a selector cascade to resolve.
    styles = visibility_styles("\n".join(parser.styles))
    if any(concealed(k, v) for k, v, _ in styles) or styles and parser.inline_visibility:
        raise ValueError("stylesheet visibility cannot be proved by the static parser")
    return parser


def figure_text(page):
    parser = parse_figures(page)
    return [(fid, dv, "".join(text)) for fid, dv, text in parser.rows]


def dashboard_structure(page):
    parsed = parse_figures(page)
    ids = [fid for fid, _ in parsed.locations]
    duplicates = sorted({fid for fid in ids if ids.count(fid) > 1})
    rehearsal = [(fid, sections) for fid, sections in parsed.locations if fid.startswith(("views7d:", "reh_", "lift:"))]
    outside = [fid for fid, sections in rehearsal if sections != ["rehearsal"]]
    biz = "".join(parsed.text.get("business", []))
    production = [fid for fid, sections in parsed.locations if fid.startswith("prod_") and sections != ["production"]]
    return [
        ("dashboard.html has its five sections in this order: business measures, content learning, rehearsal view, production counts, checks",
         parsed.sections == SECS, str(parsed.sections)),
        ("the business section carries paid pilots, accepted work, cash, booked calls and the citation count, and comes before every asset count",
         parsed.sections == SECS and all(w in biz for w in ("Paid pilots", "Accepted work", "Cash collected", "Booked calls"))
         and not production and bool(re.search(r"citation|cited", biz + "".join(parsed.text.get("content", [])), re.I)),
         f"production figures outside their trailing section {production[:3]}"),
        ("every occurrence of every rehearsal figure sits inside the rehearsal view, which is labelled internal rehearsal; no figure id appears twice",
         len(rehearsal) >= 10 and not outside and not duplicates and "internal_rehearsal" in "".join(parsed.text.get("rehearsal", [])),
         f"{len(rehearsal)} rehearsal figures; outside {outside[:3]}; duplicate ids {duplicates[:3]}")]


class _Network(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.bad, self.styles, self.in_style = [], [], False

    def handle_starttag(self, tag, attrs):
        self.in_style = tag == "style"
        if len({k for k, _ in attrs}) != len(attrs):
            self.bad.append("duplicate HTML attributes")
        for key, value in attrs:
            value = re.sub(r"[\x00-\x20\x7f]", "", value or "")
            if key.startswith("on") or key == "srcdoc":
                self.bad.append("executable HTML attribute")
            if key in ("srcset", "ping") and value:
                self.bad.append("HTML reference list")
            if key in ("src", "href", "xlink:href", "action", "srcset", "poster", "formaction", "background", "ping", "manifest") \
                    and value and not (value.startswith("#") or value.lower().startswith("data:")):
                self.bad.append("nonlocal HTML reference")
            if key == "http-equiv" and value.lower() == "refresh":
                self.bad.append("meta refresh")
            if key == "style":
                self.styles.append(dict(attrs)[key] or "")

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)

    def handle_endtag(self, tag):
        if tag == "style":
            self.in_style = False

    def handle_data(self, data):
        if self.in_style:
            self.styles.append(data)


def network_refs(page):
    from learn.dashboard import network_refs as refs
    parsed = _Network()
    parsed.feed(page)
    parsed.close()
    css = css_text("\n".join(parsed.styles))
    found = refs(html.unescape(page)) + [r for r in refs(css) if r != "url()"]
    stack, resources = [], {"url", "src", "image", "image-set", "-webkit-image-set"}
    for token in re.finditer(r'''([\w-]+)\s*\(|([()])|("[^"]*"|'[^']*')''', css):
        function, bracket, string = token.groups()
        if function or bracket == "(":
            function = (function or "").lower()
            if function in ("var", "attr", "env") and resources.intersection(stack):
                found.append("unresolved CSS resource")
            stack.append(function)
        elif bracket == ")":
            if stack:
                stack.pop()
        elif stack and stack[-1] in resources and not string[1:-1].strip().lower().startswith(("#", "data:")):
            found.append("nonlocal CSS resource")
    return parsed.bad + [ref for ref in found if not re.fullmatch(r"url\(\s*#[^)]*\)", ref, re.S)]


def calibration_values(posts, lifts, judgements):
    from learn.calibrate import spearman
    rows = [r for r in current_rows(judgements) if r.get("mean") is not None and r.get("subject_id")]
    if any(isinstance(r["mean"], bool) or _num(r["mean"]) is None for r in rows):
        raise ValueError("invalid calibration score")

    def values(judge=None):
        pairs = []
        for p in posts:
            subjects = [p.id, (p.spec or {}).get("id"), p.post.get("script_id"), p.post.get("render_id")]
            scores = [float(r["mean"]) for subject in subjects if subject for r in rows
                      if r["subject_id"] == subject and (judge is None or r.get("judge") == judge)]
            lift = ((lifts.get(p.id) or {}).get("metrics", {}).get("three_sec_hold") or {}).get("lift")
            if scores and lift is not None:
                if _num(lift) is None:
                    raise ValueError("invalid calibration lift")
                pairs.append((sum(scores) / len(scores), float(lift)))
        n = len(pairs)
        rho = spearman([a for a, _ in pairs], [b for _, b in pairs]) if n >= 30 else None
        return dict(n_pairs=n, needed=30, rho=rho, tuned=n >= 30 and rho is not None)

    return dict(values(), posts=len(posts), by_judge={j: values(j) for j in sorted({r["judge"] for r in rows if r.get("judge")})})


def calibration_matches(cal, md, want):
    if not isinstance(cal, dict) or want is None:
        return False

    def matches(got, expected):
        return isinstance(got, dict) and all(type(got.get(k)) is int and got[k] == expected[k] for k in ("n_pairs", "needed")) \
            and got.get("tuned") is expected["tuned"] and (got.get("rho") is None if expected["rho"] is None else
                                                          type(got.get("rho")) in (int, float) and number_matches(got["rho"], expected["rho"]))

    def prose(line, expected, judge=None):
        n, needed, rho = (expected[k] for k in ("n_pairs", "needed", "rho"))
        if judge is not None:
            text = (f"{judge}: not tuned, {n} of {needed} needed posts have this judge's score and a lift" if n < needed else
                    f"{judge}: Spearman rho {rho:.2f} over {n} posts" if rho is not None else f"{judge}: {n} posts, correlation undefined")
        elif n < needed:
            text = (f"not tuned: {n} of {needed} needed posts have both a judge score and a lift ({want['posts']} posts exist). "
                    "No judge threshold or weight was changed.")
        elif rho is None:
            text = f"{n} posts, but the correlation is undefined (no spread in one series). Not tuned."
        else:
            prefix = re.escape(f"calibration over {n} posts: Spearman rho {rho:.2f}")
            return isinstance(line, str) and re.fullmatch(prefix + r"(?: between judge mean and three_sec_hold lift\. A change to the judges is proposed, not applied\.|; proposed, not applied\.)", line) is not None
        return line == text

    section = md.split("## Judge calibration", 1)[-1].split("\n## ", 1)[0] if "## Judge calibration" in md else ""
    panel = re.findall(r"^\*\*(.+)\*\*$", section, re.M)
    judges = cal.get("by_judge")
    return matches(cal, want) and type(cal.get("posts")) is int and cal["posts"] == want["posts"] \
        and isinstance(judges, dict) and set(judges) == set(want["by_judge"]) \
        and len(panel) == 1 and panel[0] == cal.get("line") and prose(panel[0], want) \
        and all(matches(judges[j], v) and isinstance(judges[j].get("line"), str) and bool(judges[j]["line"])
                and prose(judges[j]["line"], v, j) for j, v in want["by_judge"].items()) \
        and re.findall(r"^- (.+)$", section, re.M) == [judges[j]["line"].replace("|", r"\|") for j in want["by_judge"]]


def delegated_h2(store, out, page, calibration_ok):
    from learn.verify import run_h2
    rec = run_h2(store, out, spot=False)
    try:
        structure = dashboard_structure(page)
        visible = all(visible_matches(dv, text) for _, dv, text in figure_text(page))
        leading = all(p[1] for p in structure[:2])
    except ValueError:
        visible, leading = False, False
    rec["checks"].append({"name": "complete visible figures match their values", "ok": visible})
    replacements = {"page loads nothing from the network": not network_refs(page),
                    "leads with BRIEF section 8 measures": leading and all(c["ok"] for c in rec["checks"] if c["name"] == "leads with BRIEF section 8 measures"),
                    'calibration follows the eligible post count ("not tuned" below 30)': calibration_ok}
    seen = set()
    for c in rec.get("checks", []):
        if c["name"] in replacements:
            c["ok"] = replacements[c["name"]]
            seen.add(c["name"])
    rec["failed"] = [c["name"] for c in rec.get("checks", []) if c.get("ok") is not True] + sorted(set(replacements) - seen)
    rec["ok"] = not rec["failed"]
    return rec


def export_values(doc):
    values = dict.fromkeys(EXPORTS)
    if not isinstance(doc, dict):
        return values
    try:
        dated = datetime.fromisoformat(doc["as_of"].replace("Z", "+00:00"))
    except (KeyError, TypeError, ValueError, AttributeError):
        return values
    if dated.tzinfo is None or dated.utcoffset() is None:
        return values
    for fid, field in EXPORTS.items():
        source = doc.get("attribution") if fid.startswith("biz_attr_") else doc
        v = source.get(field) if isinstance(source, dict) else None
        if isinstance(v, bool) or not isinstance(v, (int, float)) or _num(v) is None or v < 0:
            continue
        if field == "cash_collected_usd" or v == int(v):
            values[fid] = v
    return values


def views7d(rows, pid, metric="views"):
    superseded = {r.get("supersedes") for r in rows if r.get("supersedes")}
    current = [r for r in rows if r.get("post_id") == pid and r.get("window") == "7d"
               and r.get("source") != "missed_window" and r.get("id") not in superseded]
    if any(json_disputed(r) for r in current):
        return None
    values = [_num(r[metric]) for r in current if (r.get("data") or {}).get("status") == "ok" and r.get(metric) is not None]
    if not values:
        return None
    if None in values or len(set(values)) != 1:
        raise ValueError(f"invalid or conflicting 7d {metric} for {pid}")
    if metric == "views":
        if values[0] != int(values[0]):
            raise ValueError(f"noninteger 7d views for {pid}")
        return int(values[0])
    return values[0]


def monday_numbers(md, lifts, metrics):
    bad, label = [], None
    for line in md.splitlines():
        if line.startswith("## "):
            label = "winner" if line.startswith("## Winners") else "loser" if line.startswith("## Losers") else None
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
        if not cells[0].startswith("pst_"):
            continue
        pid = cells[0]
        if len(cells) < 6 or pid not in lifts:
            bad.append(f"{pid}: missing cells or source post")
            continue
        if label and lifts[pid].get("class") != label:
            bad.append(f"{pid}: not a {label} by the complete recomputed lifts")
        try:
            if not number_matches(cells[3], views7d(metrics, pid), 0):
                bad.append(f"{pid}: views")
        except ValueError:
            bad.append(f"{pid}: conflicting source views")
        for col, metric in ((4, "three_sec_hold"), (5, "avg_watch_s")):
            want = lifts[pid]["metrics"][metric]["lift"]
            if (want is not None and _num(want) is None) or cells[col] != ("unavailable" if want is None else f"{want:.2f}"):
                bad.append(f"{pid}: {metric}")
    return bad


def json_disputed(m):
    return "disputed" in str(m.get("data", {}).get("disputed", "")).lower() or m.get("data", {}).get("disputed") is True

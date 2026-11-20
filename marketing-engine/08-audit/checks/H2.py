"""H2 (CMD plus HUMAN): the Monday review and the dashboard. Parses dashboard.html itself: section order, rehearsal figures confined to their own view,
no outside loads; runs every SQL query printed on the page against a private copy of data/engine.sqlite and compares with the printed value (includes the 10
spot-check figures); recomputes live counts and 7 d views from the JSONL rows; parses monday.md for winners, losers, shared fields, one experiment with a stop
rule, three changes and the 'not tuned' line. The person's read-through is the HUMAN half."""
import html
import re
import shutil
import sqlite3

from verify import checklib

L = "07-outputs/acceptance-01/learning"
SECS = ["business", "content", "rehearsal", "production", "checks"]


def run(ctx):
    parts = []
    t = ctx.text(f"{L}/dashboard.html")
    pos = {s: t.find(f'id="{s}"') for s in SECS}
    parts.append(("dashboard.html has its five sections in this order: business measures, content learning, rehearsal view, production counts, checks", all(v > 0 for v in pos.values()) and [pos[s] for s in SECS] == sorted(pos.values()), str(pos)))
    biz = t[pos["business"]:pos["content"]] if pos["business"] > 0 else ""
    want = ["Paid pilots", "Accepted work", "Cash collected", "Booked calls"]
    parts.append(("the business section carries paid pilots, accepted work, cash, booked calls and the citation count, and comes before every asset count", all(w in biz for w in want) and bool(re.search(r"citation|cited", t[pos["business"]:pos["rehearsal"]], re.I)) and pos["business"] < pos["production"], ""))
    rs, re_ = pos["rehearsal"], pos["production"]
    all_ids = [(m.group(1), m.start()) for m in re.finditer(r'data-figure="([^"]+)"', t)]
    dup_ids = sorted({i for i, _ in all_ids if sum(1 for j, _ in all_ids if j == i) > 1})
    reh_occ = [(i, at) for i, at in all_ids if i.startswith(("views7d:", "reh_", "lift:"))]
    outside = [i for i, at in reh_occ if not (rs < at < re_)]
    parts.append(("every occurrence of every rehearsal figure sits inside the rehearsal view, which is labelled internal rehearsal; no figure id appears twice",
                  len(reh_occ) >= 10 and not outside and not dup_ids and rs > 0 and "internal_rehearsal" in t[rs:re_], f"{len(reh_occ)} rehearsal figures; outside {outside[:3]}; duplicate ids {dup_ids[:3]}"))
    ext = re.findall(r"""(?:src|href|action)=["'](?!#|data:)[^"']+""", t) + re.findall(r"@import|url\((?!['\"]?(?:data:|#))", t)
    parts.append(("dashboard.html loads nothing from outside (no src, href, action, import or url that is not # or data:)", len(t) > 1000 and not ext, f"{ext[:3]}"))
    # SQL on the page, run here
    rows = re.findall(r'<tr><td class="v">([^<]+)</td><td>(.*?)</td><td class="v">([^<]+)</td><td>(.*?)</td></tr>', t, re.S)
    vals = dict(re.findall(r'data-figure="([^"]+)" data-value="([^"]*)"', t))
    # the visible text of every figure must say what its data-value says (rounded to the digits shown)
    vis_bad = []
    for fid, dv, txt in re.findall(r'data-figure="([^"]+)" data-value="([^"]*)"[^>]*>([^<]*)<', t):
        if not visible_matches(dv, html.unescape(txt)):
            vis_bad.append(f"{fid}: shows {txt!r}, value {dv!r}")
    parts.append(("every figure's visible text equals its data-value (rounded to the digits shown)", len(vals) >= 40 and not vis_bad, f"{len(vals)} figures; mismatches {vis_bad[:3]}"))
    # every figure has a row in the checks table; a row with no SQL may only show 'unavailable', except the derived
    # rehearsal figures (lifts and the winner/loser/no-lift counts), which this check recomputes from the JSONL rows below
    row_ids = [r[0] for r in rows]
    nosql_num = [r[0] for r in rows if not re.search(r"<pre>", r[3]) and not _num(vals.get(r[0])) is None and not is_derived(r[0])]
    parts.append(("every figure has one row in the checks table, and a figure without printed SQL shows 'unavailable', never a number (the derived lift figures are recomputed below instead)", set(row_ids) == set(vals) and len(row_ids) == len(set(row_ids)) and not nosql_num,
                  f"{len(rows)} rows, {len(vals)} figures; missing rows {sorted(set(vals) - set(row_ids))[:3]}; numbers without SQL {nosql_num[:3]}"))
    tmp = checklib.tempdir("h2-")
    mism, nq, nosrc = [], 0, []
    der_bad, nder = [], 0
    try:
        # rebuild the SQLite index from the JSONL rows in a temp copy (never the shipped data/engine.sqlite)
        from _lib import db
        from _lib.data import Store
        (tmp / "data" / "_rehearsal").mkdir(parents=True)
        for f in ctx.path("data").glob("*.jsonl"):
            shutil.copy(f, tmp / "data" / f.name)
        for f in ctx.path("data/_rehearsal").glob("*.jsonl"):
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
                ok = abs(float(vals.get(fid)) - float(v)) <= 1e-6 * max(1.0, abs(float(v)))
                if not reads:
                    nosrc.append(fid)
            except Exception as e:
                ok = False
                v = f"error {str(e)[:40]}"
            if not ok:
                mism.append(f"{fid}: page {vals.get(fid)} sql {v}")
        con.close()
        # the derived rehearsal figures, recomputed from the JSONL rows (H1 checks the lift formula itself by hand)
        from datetime import datetime, timezone
        from learn import join as ljoin, lift as llift
        mt = re.search(r"from the engine data files at (\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)", t)
        if not mt:
            der_bad.append("the page does not state the time it was computed for")
        else:
            now = datetime.strptime(mt.group(1), "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
            posts, _ = ljoin.join_posts(Store(tmp), rehearsal=True, now=now)
            lf = llift.lifts_for_all(posts, "7d")
            for fid in [f for f in vals if f.startswith("lift:")]:
                _, pid, metric, _w = fid.split(":")
                want = ((lf.get(pid) or {}).get("metrics", {}).get(metric) or {}).get("lift")
                got = _num(vals[fid])
                nder += 1
                if pid not in lf or (want is None) != (got is None) or (want is not None and abs(want - got) > 1e-4 * max(1.0, abs(want))):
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
    arows = ctx.jsonl("data/assets.jsonl")
    sup = {a.get("supersedes") for a in arows if a.get("supersedes")}
    assets = len({a.get("id") for a in arows if a.get("id") not in sup})
    shown = vals.get("prod_assets")
    allm = ctx.jsonl("data/_rehearsal/metrics.jsonl")
    msup = {m.get("supersedes") for m in allm if m.get("supersedes")}
    mets = [m for m in allm if m.get("window") == "7d" and m.get("source") != "missed_window" and not json_disputed(m)
            and m.get("id") not in msup and (m.get("data") or {}).get("status") == "ok"]
    bad_v = []
    for fid, v in vals.items():
        if fid.startswith("views7d:"):
            pid = fid.split(":", 1)[1]
            mm = [m for m in mets if m["post_id"] == pid and m.get("views") is not None]
            if len(mm) != 1 or str(mm[0]["views"]) != str(v).replace(",", "").split(".")[0]:
                bad_v.append(fid)
    n7 = sum(1 for f in vals if f.startswith("views7d:"))
    parts.append(("the 7 d view counts on the page equal the values recomputed here from the rehearsal metrics rows, and the production asset count equals the rows of data/assets.jsonl", n7 >= 10 and not bad_v and str(shown) == str(assets), f"{n7} view figures; wrong {bad_v[:3]}; assets on page {shown}, in data {assets}"))
    # monday.md
    md = ctx.text(f"{L}/monday.md")
    win = md.split("## Winners", 1)[-1].split("\n## ", 1)[0] if "## Winners" in md else ""
    los = md.split("## Losers", 1)[-1].split("\n## ", 1)[0] if "## Losers" in md else ""
    nw = len(re.findall(r"^\| pst_", win, re.M))
    nl = len(re.findall(r"^\| pst_", los, re.M))
    exp = md.split("## One experiment", 1)[-1].split("\n## ", 1)[0] if "## One experiment" in md else ""
    chg = md.split("## Three proposed changes", 1)[-1].split("\n## ", 1)[0] if "## Three proposed changes" in md else ""
    rposts = {p.get("id") for p in ctx.jsonl("data/_rehearsal/posts.jsonl")}
    npost = len(rposts)
    # winners and losers are real rehearsal posts, classed by the lift figures this check recomputed, and every
    # shared field the review names holds on each of their specs
    wid = re.findall(r"^\| (pst_\w+)", win, re.M)
    lid = re.findall(r"^\| (pst_\w+)", los, re.M)
    specs = {s.get("post_id"): s for s in ctx.jsonl("data/_rehearsal/specs.jsonl")}

    def lifts(pid):
        return [x for x in (_num(v) for f, v in vals.items() if f.startswith(f"lift:{pid}:")) if x is not None]
    wl_bad = [p for p in wid + lid if p not in rposts or p not in specs]
    wl_bad += [f"{p} not a winner" for p in wid if not (lifts(p) and max(lifts(p)) >= 1.5 and min(lifts(p)) > 0.6)]
    wl_bad += [f"{p} not a loser" for p in lid if not (lifts(p) and min(lifts(p)) <= 0.6 and max(lifts(p)) < 1.5)]
    nfield = 0
    for label, ids in (("winner", wid), ("loser", lid)):
        line = re.search(rf"Shared by every {label}[^:]*:(.*)", md)
        for fld, val in re.findall(r"(\w+) = ([\w.-]+)", line.group(1) if line else ""):
            have = [specs.get(p, {}).get(fld, (specs.get(p, {}).get("data") or {}).get(fld)) for p in ids]
            if all(h is None for h in have):
                continue                       # a derived field (such as a length band) the spec does not store
            nfield += 1
            if any(str(h) != val for h in have):
                wl_bad.append(f"{label}s do not all share {fld} = {val}")
    parts.append(("every winner and loser in monday.md is a rehearsal post with a spec, classed by its lift figures on the page (winner 1.5 or more, loser 0.6 or less), and each shared field named holds on every one of their specs",
                  bool(wid) and bool(lid) and nfield >= 2 and not wl_bad, f"{len(wid)} winners, {len(lid)} losers; {nfield} shared fields checked; problems {wl_bad[:3]}"))
    parts.append(("monday.md lists winners and losers (each with a shared-fields line), exactly one experiment with a stop rule and a variable, three numbered changes with evidence, and 'not tuned' while fewer than 30 posts exist", nw >= 1 and nl >= 1 and "Shared by every winner" in md and "Shared by every loser" in md
                  and len(re.findall(r"\*\*Variable:\*\*", exp)) == 1 and re.search(r"\*\*Stop rule:\*\*\s*\S.{30,}", exp) is not None and re.findall(r"^(\d+)\. ", chg, re.M) == ["1", "2", "3"] and "Evidence:" in chg and ("not tuned" in md or npost >= 30),
                  f"{nw} winners, {nl} losers; {npost} posts; changes {re.findall(r'^(.)[.] ', chg, re.M)}"))
    parts.append(("monday.md is marked as an internal rehearsal and applies nothing (a person decides; no change is marked applied)", "INTERNAL REHEARSAL" in md and "None is applied" in md, ""))
    # the pipeline's own H2 checks, run here fresh on the written files (no spot check: it rebuilds data/engine.sqlite;
    # this check's own SQL pass above replaces it), never the stored checks/H2.json
    try:
        from learn.verify import run_h2
        from _lib.data import Store
        rec = run_h2(Store(ctx.root), ctx.path(L), spot=False)
    except Exception as e:
        rec = {"id": "H2", "ok": False, "failed": [f"{type(e).__name__}: {str(e)[:80]}"]}
    parts.append(("learn verify's own H2 checks, run fresh here on the written files, list no failed check", rec.get("id") == "H2" and rec.get("ok") is True and not rec.get("failed"), f"failed {rec.get('failed')}"))
    parts.append(checklib.tests_part(ctx, "engine test --only learn", "learn", min_tests=15))
    pend = []
    hh = ctx.text(f"{L}/human-H2.md")
    if re.search(r"reviewer:\s*_{3,}", hh) or not hh:
        pend.append("a named person reads dashboard.html and monday.md and answers the four questions in human-H2.md, then replies `approve <digest>` in the Slack #agent-inbox thread of the Monday card")
    return checklib.human(ctx, parts, record_ids=("H2-monday-read",), pending_extra=pend, who="Devin")


def is_derived(fid):
    return fid.startswith("lift:") or fid in ("reh_winners", "reh_losers", "reh_nolift")


def _num(x):
    try:
        return float(str(x).replace(",", "").replace("$", "").replace("%", "").strip())
    except (TypeError, ValueError):
        return None


def visible_matches(dv, txt):
    """The shown text says the data-value: equal text, or the same number rounded to the decimals shown (a % sign may scale by 100)."""
    txt = txt.strip()
    if txt == dv.strip():
        return True
    a, b = _num(txt), _num(dv)
    if a is None or b is None:
        return False
    dec = len(txt.replace(",", "").rstrip("%").split(".")[1]) if "." in txt else 0
    tol = 0.5 * 10 ** -dec + 1e-9
    return abs(a - b) <= tol or ("%" in txt and abs(a - b * 100) <= tol)


def json_disputed(m):
    return "disputed" in str(m.get("data", {}).get("disputed", "")).lower() or m.get("data", {}).get("disputed") is True

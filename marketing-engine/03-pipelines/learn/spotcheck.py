"""Spot check (rubric H2): every figure on dashboard.html must equal the SQL answer on data/engine.sqlite.

The page is computed in Python from the JSONL rows. This module takes the page as written, rebuilds the SQLite
index from the JSONL, runs the SQL each figure carries and compares. Lift is derived, so it is recomputed here
a second time from the SQLite rows with its own code (same rule, written again: median of the trailing 10
comparable earlier posts, at least 3, ordered by UTC time). Every reported figure is compared across all the places it appears: the page, `dashboard.json`
(value and display), `monday.md` (views, both lifts, the winner and loser counts), `review.facts.json` and the SQL answer. A Monday file
that a later review versioned (`monday.<sha8>.md`) is checked against its own facts file. Live builds read the live tables.

The report holds all results and a deterministic sample of 10 SQL figures (ordered by a hash of the id and a fixed seed).
"""
from __future__ import annotations

import hashlib
import html as htmllib
import json
import re
import sqlite3
import statistics
from datetime import datetime
from pathlib import Path

from _lib import db
from _lib.data import Store

from measure import business

from .dashboard import OKROW, NOTDISP, cte, fmt

SEED = "zab68-h2"
SAMPLE = 10
FIG = re.compile(r'<span class="([^"]*)" data-figure="([^"]+)" data-value="([^"]*)" data-kind="([^"]*)">(.*?)</span>', re.S)


def page_figures(page: str) -> dict[str, dict]:
    out = {}
    for cls, fid, val, kind, text in FIG.findall(page):
        out[htmllib.unescape(fid)] = {"value": htmllib.unescape(val), "kind": kind, "text": htmllib.unescape(text), "cls": cls}
    return out


def _num(s):
    if s == "unavailable" or s is None:
        return None
    return float(s)


def _same(a, b) -> bool:
    if a is None or b is None:
        return a is None and b is None
    return abs(float(a) - float(b)) <= 1e-6 * max(1.0, abs(float(a)))


def _band(length_s):
    if length_s is None:
        return None
    return "under-15s" if length_s < 15 else "15-45s" if length_s < 45 else "45-75s" if length_s < 75 else "75s-plus"


def sql_lifts(con: sqlite3.Connection, window: str = "7d", *, rehearsal: bool = True) -> dict[str, dict]:
    """Lift per post and metric recomputed from SQLite rows only, for one store."""
    con.row_factory = sqlite3.Row
    r = 1 if rehearsal else 0
    CTE = cte(rehearsal)
    posts = [dict(x) for x in con.execute(CTE + "SELECT id, platform, posted_at, script_id FROM reh_p ORDER BY posted_at, id")]
    specs = {x["post_id"]: dict(x) for x in con.execute(
        f"SELECT post_id, script_id, length_s, data FROM specs WHERE rehearsal={r} AND post_id IS NOT NULL AND id NOT IN "
        f"(SELECT supersedes FROM specs WHERE rehearsal={r} AND supersedes IS NOT NULL)")}
    scripts = {x["id"]: json.loads(x["data"] or "{}") for x in con.execute(f"SELECT id, data FROM scripts WHERE rehearsal={r}")}
    vals: dict[tuple[str, str], float | None] = {}
    for m in ("three_sec_hold", "avg_watch_s"):
        # one reconciled value per post: non-disputed readings agree, so the largest non-null one is the value
        for x in con.execute(CTE + f"SELECT m.post_id, MAX(m.{m}) AS v FROM reh_m m WHERE m.window=? AND {OKROW} AND {NOTDISP} GROUP BY m.post_id", (window,)):
            vals[(x["post_id"], m)] = x["v"]
    info = {}
    for p in posts:
        sp = specs.get(p["id"])
        if not sp:
            continue
        try:
            t = datetime.fromisoformat(p["posted_at"].replace("Z", "+00:00"))
        except (TypeError, ValueError):
            continue
        if t.tzinfo is None:
            continue
        fmt_ = (json.loads(sp["data"] or "{}")).get("format") or (scripts.get(sp["script_id"]) or {}).get("format")
        info[p["id"]] = {"platform": p["platform"], "format": fmt_, "band": _band(sp["length_s"]), "t": t}
    out: dict[str, dict] = {}
    for pid, a in info.items():
        per = {}
        for m in ("three_sec_hold", "avg_watch_s"):
            v = vals.get((pid, m))
            if v is None:
                per[m] = None
                continue
            prior = sorted((o for o, b in info.items() if o != pid and b["t"] < a["t"] and b["platform"] == a["platform"]
                            and b["format"] == a["format"] and b["band"] == a["band"] and a["format"] and a["band"]),
                           key=lambda o: (info[o]["t"], o))                       # UTC order, never the text of the timestamp
            base = [vals[(o, m)] for o in prior if vals.get((o, m)) is not None][-10:]
            per[m] = (v / statistics.median(base)) if len(base) >= 3 and statistics.median(base) > 0 else None
        out[pid] = per
    return out


def _class(per: dict, win=1.5, lose=0.6) -> str:
    got = [x for x in per.values() if x is not None]
    if not got:
        return "unavailable"
    w, l = any(x >= win for x in got), any(x <= lose for x in got)
    return "mixed" if w and l else "winner" if w else "loser" if l else "none"


def _monday_rows(text: str) -> dict[str, list[str]]:
    out = {}
    for line in text.splitlines():
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
        if len(cells) >= 6 and cells[0].startswith("pst_"):
            out[cells[0]] = cells
    return out


def _cell_num(cell: str):
    if cell.startswith("unavailable") or not re.search(r"\d", cell):
        return None
    t = cell.split()[0].replace(",", "")
    try:
        return float(t)
    except ValueError:
        return None


def _cmp(a, b, tol: float = 0.0) -> bool:
    if a is None or b is None:
        return a is None and b is None
    return abs(float(a) - float(b)) <= tol


def _monday_files(out_dir: Path) -> list[tuple[Path, Path]]:
    """(monday file, its facts file): the base pair, then every versioned pair a later review wrote."""
    pairs = []
    for m in sorted(out_dir.glob("monday*.md")):
        tag = m.name[len("monday"):-len(".md")]
        f = out_dir / f"review.facts{tag}.json"
        if f.exists():
            pairs.append((m, f))
    return pairs


def run(store: Store, out_dir: Path, *, rebuild: bool = True) -> dict:
    out_dir = Path(out_dir)
    page = (out_dir / "dashboard.html").read_text(encoding="utf-8")
    doc = json.loads((out_dir / "dashboard.json").read_text(encoding="utf-8"))
    rep_db = db.rebuild(store) if rebuild else None
    con = sqlite3.connect(f"file:{db.db_path(store)}?mode=ro", uri=True)
    pf = page_figures(page)
    rows, bad = [], []

    def record(fid, kind, page_v, sql_v, ok, how, note=None):
        r = {"id": fid, "kind": kind, "page": page_v, "sql": sql_v, "match": bool(ok), "how": how}
        if note:
            r["note"] = note
        rows.append(r)
        if not ok:
            bad.append(r)

    CTE = cte(True)             # the dashboard's rehearsal figures always read the rehearsal tables
    lifts = sql_lifts(con, rehearsal=True)
    n_win = sum(1 for per in lifts.values() if _class(per) == "winner")
    n_lose = sum(1 for per in lifts.values() if _class(per) == "loser")
    n_none = sum(1 for per in lifts.values() if _class(per) == "unavailable")
    ex = business.load(store.root)      # the validated export contract: invalid JSON, a list root or a negative value reads unavailable

    def exp_val(chk):
        return (ex["attribution"] if chk["type"] == "export_attr" else ex["values"]).get(chk["field"])

    json_ids = set()
    for f in doc["figures"]:
        fid = f["id"]
        json_ids.add(fid)
        p = pf.get(fid)
        if p is None:
            record(fid, f["kind"], None, None, False, "figure is not on the page")
            continue
        pv = _num(p["value"])
        # dashboard.json must say what the page says: value and shown text
        jok = _same(f["value"], pv) and f["display"] == p["text"] and f["kind"] == p["kind"]
        record(f"json:{fid}", "json_page", f["value"], pv, jok, "dashboard.json value, display and kind equal the page figure")
        if f["kind"] == "sql" and f["sql"]:
            v = con.execute(f["sql"]).fetchone()[0]
            ok = _same(pv, v) and p["text"] == fmt(v, f["fmt"])
            record(fid, "sql", pv, v, ok, "sql")
        elif f["kind"] == "unavailable":
            chk = f.get("check") or {}
            if chk.get("type") == "sql_zero":
                v = con.execute(chk["sql"]).fetchone()[0]
                record(fid, "unavailable", pv, v, pv is None and v == 0 and p["text"] == "unavailable", "sql_zero: nothing was observed, so no count")
            elif chk.get("type") in ("export_field", "export_attr"):
                v = exp_val(chk)
                record(fid, "unavailable", pv, v, pv is None and v is None and p["text"] == "unavailable", "export file holds no valid value")
            else:
                record(fid, "unavailable", pv, None, False, "no check")
        elif f["kind"] == "export":
            v = exp_val(f["check"])
            record(fid, "export", pv, v, _same(pv, v), "validated export file")
        elif f["kind"] == "state":
            post = fid.split(":", 1)[1]
            n = con.execute(CTE + f"SELECT COUNT(*) FROM reh_m m WHERE m.post_id=? AND m.window='7d' AND {OKROW} AND {NOTDISP}", (post,)).fetchone()[0]
            record(fid, "state", pv, n, pv is None and n == 0, "sql: no clean 7d row")
        elif f["kind"] == "derived":
            if fid.startswith("lift:"):
                _, post, metric, _w = fid.split(":")
                v = (lifts.get(post) or {}).get(metric)
                record(fid, "derived", pv, v, _same(pv, v) and p["text"] == fmt(v, f["fmt"]), "recompute from sqlite rows")
            else:
                v = {"reh_winners": n_win, "reh_losers": n_lose, "reh_nolift": n_none}[fid]
                record(fid, "derived", pv, v, _same(pv, v), "recompute from sqlite rows")
        else:
            record(fid, f["kind"], pv, None, False, "unknown kind")
    for fid in sorted(set(pf) - json_ids):
        record(f"json:{fid}", "json_page", None, pf[fid]["value"], False, "the page shows a figure that dashboard.json does not list")

    # the Monday review: every figure in monday.md and review.facts.json against SQL, for the store the review names
    mrows = []

    def mrec(id_, page_v, sql_v, ok, how):
        r = {"id": id_, "kind": "monday", "page": page_v, "sql": sql_v, "match": bool(ok), "how": how}
        mrows.append(r)
        if not ok:
            bad.append(r)

    for mon, fpath in _monday_files(out_dir):
        facts = json.loads(fpath.read_text(encoding="utf-8"))
        reh = facts.get("store", "rehearsal") == "rehearsal"
        MC = cte(reh)
        ml = lifts if reh else sql_lifts(con, rehearsal=False)
        tag = mon.name
        ents = {e["post_id"]: e for e in facts["entries"]}
        cohort_ids = set((facts.get("cohort") or {}).get("post_ids") or ents)
        for pid, e in ents.items():       # facts against SQL: lift per metric and the class
            per = ml.get(pid, {})
            for m in ("three_sec_hold", "avg_watch_s"):
                mrec(f"facts:{tag}:{pid}:{m}", e["lift"].get(m), per.get(m), _cmp(e["lift"].get(m), per.get(m), 1e-6), "facts lift equals the SQL recompute")
            mrec(f"facts:{tag}:{pid}:class", e["class"], _class(per), e["class"] == _class(per), "facts class equals the SQL class")
        for cls, key in (("winner", "winners"), ("loser", "losers")):
            sql_ids = sorted(pid for pid, per in ml.items() if pid in cohort_ids and _class(per) == cls)
            mrec(f"facts:{tag}:{key}", sorted(e["post_id"] for e in facts[key]), sql_ids, sorted(e["post_id"] for e in facts[key]) == sql_ids,
                 f"facts {key} are the cohort posts SQL classes as {cls}")
        text = mon.read_text(encoding="utf-8")
        for cls, key, word in (("winner", "winners", "Winners"), ("loser", "losers", "Losers")):
            m = re.search(rf"^## {word} \((\d+)\)", text, re.M)
            sql_n = sum(1 for pid, per in ml.items() if pid in cohort_ids and _class(per) == cls)
            mrec(f"monday:{tag}:count:{key}", int(m.group(1)) if m else None, sql_n, bool(m) and int(m.group(1)) == sql_n, "Monday heading count equals the SQL class count")
        for post, cells in _monday_rows(text).items():
            v = con.execute(MC + f"SELECT MAX(m.views) FROM reh_m m WHERE m.post_id=? AND m.window='7d' AND {OKROW} AND {NOTDISP}", (post,)).fetchone()
            sv = v[0] if v else None
            md = _cell_num(cells[3])
            mrec(f"monday:{tag}:views7d:{post}", cells[3], sv, _cmp(md, sv, 0.5), "sql")
            fe = ents.get(post)
            for idx, m in ((4, "three_sec_hold"), (5, "avg_watch_s")):
                sql_l = (ml.get(post) or {}).get(m)
                shown = None if cells[idx].startswith("unavailable") else cells[idx]
                want = None if sql_l is None else f"{sql_l:.2f}"
                mrec(f"monday:{tag}:{m}:{post}", cells[idx], sql_l, shown == want and (fe is None or _cmp(fe["lift"].get(m), sql_l, 1e-6)), "Monday lift text equals the SQL recompute and the facts")
    con.close()

    sql_rows = [r for r in rows if r["kind"] == "sql"]
    # a count of 0 proves little, so non-zero figures are drawn first; the order inside each group is a hash of the id
    ordered = sorted(sql_rows, key=lambda r: (not r["page"], hashlib.sha256((SEED + r["id"]).encode()).hexdigest()))
    sample = ordered[:SAMPLE]
    return {"ok": not bad and len(sample) >= SAMPLE and bool(sql_rows), "seed": SEED, "sqlite_rebuilt": rep_db is not None,
            "sqlite": (rep_db or {}).get("path"), "figures_on_page": len(pf), "figures_checked": len(rows),
            "by_kind": {k: sum(1 for r in rows if r["kind"] == k) for k in sorted({r["kind"] for r in rows})},
            "sql_figures_checked": len(sql_rows), "monday_cells_checked": len(mrows), "mismatches": bad,
            "sample_10": [{k: r[k] for k in ("id", "page", "sql", "match")} for r in sample],
            "monday_sample": mrows[:5]}

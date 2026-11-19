"""Spot check (rubric H2): every figure on dashboard.html must equal the SQL answer on data/engine.sqlite.

The page is computed in Python from the JSONL rows. This module takes the page as written, rebuilds the SQLite
index from the JSONL, runs the SQL each figure carries and compares. Lift is derived, so it is recomputed here
a second time from the SQLite rows with its own code (same rule, written again: median of the trailing 10
comparable earlier posts, at least 3). `monday.md` per-post 7d views are checked the same way.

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

from .dashboard import CTE, OKROW, NOTDISP, fmt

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


def sql_lifts(con: sqlite3.Connection, window: str = "7d") -> dict[str, dict]:
    """Lift per post and metric recomputed from SQLite rows only."""
    con.row_factory = sqlite3.Row
    posts = [dict(r) for r in con.execute(CTE + "SELECT id, platform, posted_at, script_id FROM reh_p ORDER BY posted_at, id")]
    specs = {r["post_id"]: dict(r) for r in con.execute(
        "SELECT post_id, script_id, length_s, data FROM specs WHERE rehearsal=1 AND post_id IS NOT NULL AND id NOT IN "
        "(SELECT supersedes FROM specs WHERE rehearsal=1 AND supersedes IS NOT NULL)")}
    scripts = {r["id"]: json.loads(r["data"] or "{}") for r in con.execute("SELECT id, data FROM scripts WHERE rehearsal=1")}
    vals: dict[tuple[str, str], float | None] = {}
    for m in ("three_sec_hold", "avg_watch_s"):
        for r in con.execute(CTE + f"SELECT m.post_id, m.{m} AS v FROM reh_m m WHERE m.window=? AND {OKROW} AND {NOTDISP}", (window,)):
            vals[(r["post_id"], m)] = r["v"]
    info = {}
    for p in posts:
        sp = specs.get(p["id"])
        if not sp:
            continue
        fmt_ = (json.loads(sp["data"] or "{}")).get("format") or (scripts.get(sp["script_id"]) or {}).get("format")
        info[p["id"]] = {"platform": p["platform"], "format": fmt_, "band": _band(sp["length_s"]),
                         "t": datetime.fromisoformat(p["posted_at"].replace("Z", "+00:00")), "at": p["posted_at"]}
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
                           key=lambda o: (info[o]["at"], o))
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


def _monday_views(text: str) -> dict[str, str]:
    out = {}
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 5 and cells[0].startswith("pst_"):
            out[cells[0]] = cells[3]
    return out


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

    lifts = sql_lifts(con)
    n_win = sum(1 for per in lifts.values() if _class(per) == "winner")
    n_lose = sum(1 for per in lifts.values() if _class(per) == "loser")
    n_none = sum(1 for per in lifts.values() if _class(per) == "unavailable")
    export = store.root / "data" / "business_export.json"
    ex = json.loads(export.read_text(encoding="utf-8")) if export.exists() else {}

    for f in doc["figures"]:
        fid = f["id"]
        p = pf.get(fid)
        if p is None:
            record(fid, f["kind"], None, None, False, "figure is not on the page")
            continue
        pv = _num(p["value"])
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
                src = ex.get("attribution", {}) if chk["type"] == "export_attr" else ex
                v = src.get(chk["field"])
                record(fid, "unavailable", pv, v, pv is None and v is None and p["text"] == "unavailable", "export file holds no value")
            else:
                record(fid, "unavailable", pv, None, False, "no check")
        elif f["kind"] == "export":
            chk = f["check"]
            src = ex.get("attribution", {}) if chk["type"] == "export_attr" else ex
            v = src.get(chk["field"])
            record(fid, "export", pv, v, _same(pv, v), "export file")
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

    # monday.md per-post views at 7d
    mon = out_dir / "monday.md"
    mrows = []
    if mon.exists():
        for post, cell in _monday_views(mon.read_text(encoding="utf-8")).items():
            v = con.execute(CTE + f"SELECT m.views FROM reh_m m WHERE m.post_id=? AND m.window='7d' AND {OKROW} AND {NOTDISP}", (post,)).fetchone()
            sv = v[0] if v else None
            md = None if cell == "unavailable" or cell.startswith("unavailable") else float(re.sub(r"[^0-9.]", "", cell.split()[0]) or "nan") if re.search(r"\d", cell) else None
            ok = (md is None and sv is None) or (md is not None and sv is not None and abs(md - sv) < 0.5)
            r = {"id": f"monday:views7d:{post}", "kind": "monday", "page": cell, "sql": sv, "match": ok, "how": "sql"}
            mrows.append(r)
            if not ok:
                bad.append(r)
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

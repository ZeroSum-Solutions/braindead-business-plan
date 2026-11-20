"""dashboard.html and dashboard.json (rubric H2).

Order is fixed by BRIEF section 8: paid pilots, accepted work, cash collected, booked calls and citations on the 20
target prompts come first; content learning from live posts second; the rehearsal view third, in its own labelled
box; production counts (capacity, not success) last. A figure that is not known reads "unavailable", never 0.

Each figure is computed here in Python from the JSONL rows. `dashboard.json` carries the SQL that gives the same
number on `data/engine.sqlite`, and `spotcheck.py` runs that SQL against the page, so the two paths must agree.
"""
from __future__ import annotations

import base64
import html
import json
import re
from datetime import datetime
from pathlib import Path

from _lib.data import Store
from measure import business, fixtures, store as mstore
from measure.definitions import UNAVAILABLE

from . import VERSION, review
from .join import JPost, join_posts

TARGET_PROMPTS = 20
CITE_ENGINES = ("chatgpt", "claude", "gemini", "google_ai_mode")
PLATFORMS = ("instagram", "tiktok", "youtube")
# BRIEF section 8, in the order the page must lead with: paid pilots, accepted work, cash, booked calls, citations.
BRIEF8_FIRST = ("biz_paid_pilots", "biz_accepted_work", "biz_cash_collected_usd", "biz_booked_calls", "cite_prompts_cited")


def network_refs(page: str) -> list[str]:
    """Everything in the page that could load or send something: a URL, a script tag, a src/href/action that is not an
    in-page anchor or a data: URI, an @import, a url() that is not a data: URI, a meta refresh or a form."""
    p = page.replace("http://www.w3.org/2000/svg", "")
    out = [m for m in re.findall(r"https?://[^\s\"')<>]+", p)]
    out += re.findall(r"<script\b", p, re.I)
    out += re.findall(r"<(?:iframe|object|embed|link|form|base)\b", p, re.I)
    out += [f"{a}={v}" for a, v in re.findall(r"\b(src|href|action|srcset|poster|formaction)\s*=\s*[\"']?([^\s\"'>]*)", p, re.I)
            if not (v.startswith("#") or v.lower().startswith("data:") or v == "")]
    out += re.findall(r"@import\b[^;]*", p, re.I)
    out += [f"url({v})" for v in re.findall(r"url\(\s*[\"']?([^)\"']*)", p, re.I) if not v.strip().lower().startswith("data:")]
    out += re.findall(r"<meta[^>]+http-equiv\s*=\s*[\"']?refresh[^>]*>", p, re.I)
    return out


def _q(v: str) -> str:
    """A value placed in a single-quoted SQL literal in dashboard.json."""
    return str(v).replace("'", "''")

def cte(rehearsal: bool = True) -> str:
    """The metrics and posts tables of one store, minus rows a later row supersedes. The names stay reh_m and reh_p
    so one query text serves both stores."""
    r = 1 if rehearsal else 0
    return (f"WITH reh_m AS (SELECT * FROM metrics WHERE rehearsal={r} AND id NOT IN (SELECT supersedes FROM metrics WHERE rehearsal={r} AND supersedes IS NOT NULL)), "
            f"reh_p AS (SELECT * FROM posts WHERE rehearsal={r} AND id NOT IN (SELECT supersedes FROM posts WHERE rehearsal={r} AND supersedes IS NOT NULL)) ")


CTE = cte(True)
OKROW = "json_extract(m.data,'$.status')='ok'"
NOTDISP = "COALESCE(json_extract(m.data,'$.disputed'),0)=0"
LATEST_CITE = ("WITH latest AS (SELECT engine, prompt_id, MAX(observed_at) AS m FROM live_aeo_checks WHERE engine<>'site-check' AND status='ok' "
               "AND CAST(prompt_id AS INTEGER) BETWEEN 1 AND 20 GROUP BY engine, prompt_id), "
               "cur AS (SELECT a.* FROM live_aeo_checks a JOIN latest l ON a.engine=l.engine AND a.prompt_id=l.prompt_id AND a.observed_at=l.m WHERE a.status='ok') ")


def fmt(v, kind: str) -> str:
    if v is None:
        return UNAVAILABLE
    if kind == "int":
        return f"{int(round(v)):,}"
    if kind == "f3":
        return f"{v:.3f}"
    if kind == "f2":
        return f"{v:.2f}"
    if kind == "usd":
        return f"${v:,.0f}"
    return str(v)


class Figs:
    def __init__(self):
        self.items: list[dict] = []
        self.by_id: dict[str, dict] = {}

    def add(self, id: str, label: str, section: str, value, fmt_kind: str = "int", *, kind: str = "sql", sql: str | None = None,
            store: str = "live", note: str | None = None, check: dict | None = None) -> str:
        f = {"id": id, "label": label, "section": section, "value": value, "fmt": fmt_kind, "kind": kind if value is not None or kind != "sql" else "sql",
             "display": fmt(value, fmt_kind), "sql": sql, "store": store, "note": note, "check": check}
        if id in self.by_id:
            raise ValueError(f"duplicate figure id {id}")
        self.items.append(f)
        self.by_id[id] = f
        return self.span(id)

    def span(self, id: str, cls: str = "") -> str:
        f = self.by_id[id]
        v = "unavailable" if f["value"] is None else (repr(round(f["value"], 6)) if isinstance(f["value"], float) else str(f["value"]))
        klass = "fig" + (" fig-na" if f["value"] is None else "") + (f" {cls}" if cls else "")
        return (f'<span class="{klass}" data-figure="{html.escape(id, True)}" data-value="{html.escape(v, True)}" '
                f'data-kind="{f["kind"]}">{html.escape(f["display"])}</span>')


def _font_css(root: Path) -> str:
    fonts = root / "05-brand" / "fonts"
    out = []
    for fam, f, style, weight in (("Inter", "Inter.woff2", "normal", "100 900"), ("Cormorant Garamond", "CormorantGaramond-normal.woff2", "normal", "300 700"),
                                  ("Cormorant Garamond", "CormorantGaramond-italic.woff2", "italic", "300 700")):
        b = base64.b64encode((fonts / f).read_bytes()).decode()
        out.append(f'@font-face{{font-family:"{fam}";font-style:{style};font-weight:{weight};font-display:swap;'
                   f'src:url(data:font/woff2;base64,{b}) format("woff2")}}')
    return "\n".join(out)


# ---- figure collection -----------------------------------------------------------------------------
def _citations(store: Store) -> dict:
    """Independent Python path for the citation figures: latest ok observation per (engine, prompt), prompts 1 to 20."""
    rows = store.current("aeo_checks", rehearsal=False)
    latest: dict[tuple, dict] = {}
    for r in rows:
        pid = str(r["prompt_id"])
        if r["engine"] == "site-check" or r["status"] != "ok" or not pid.isdigit() or not 1 <= int(pid) <= TARGET_PROMPTS:
            continue
        k = (r["engine"], pid)
        if k not in latest or r["observed_at"] > latest[k]["observed_at"]:
            latest[k] = r
    engines = sorted({e for e, _ in latest} | set(CITE_ENGINES))
    per = {}
    for e in engines:
        got = [r for (en, _), r in latest.items() if en == e]
        per[e] = {"observed": len(got), "cited": sum(1 for r in got if (r.get("data") or {}).get("citation") is True)}
    cited_prompts = {pid for (e, pid), r in latest.items() if (r.get("data") or {}).get("citation") is True}
    observed_prompts = {pid for (_, pid) in latest}
    return {"per": per, "cited_prompts": len(cited_prompts), "observed_prompts": len(observed_prompts)}


def _why_na(biz: dict, key: str) -> str:
    """Why an export figure is unavailable: its own problem line first, then a file-level one, else the export holds no value."""
    own = [p for p in biz["problems"] if p.startswith(f"{key}:") or p.startswith(f"attribution.{key}:")]
    if own:
        return own[0]
    general = [p for p in biz["problems"] if not any(p.startswith(f"{k}:") for k, _, _ in business.FIELDS) and not p.startswith("attribution")]
    return general[0] if general else "the export holds no value for this field"


def collect(store: Store, root: Path, now: datetime) -> tuple[Figs, dict]:
    F = Figs()
    biz = business.load(store.root, now)   # data/business_export.json lives next to the data it describes; the page's own clock dates it
    cit = _citations(store)
    reh_m = store.current("metrics", rehearsal=True)
    reh_p = store.current("posts", rehearsal=True)
    plat = {p["id"]: p["platform"] for p in reh_p}
    spans: dict[str, str] = {}

    # 1 business measures -----------------------------------------------------------------------------
    for key, label, kind in business.FIELDS:
        v = biz["values"][key]
        spans[key] = F.add(f"biz_{key}", label, "business", v, "usd" if kind == "usd" else "int",
                           kind="export" if v is not None else "unavailable", store="export",
                           check={"type": "export_field", "field": key},
                           note=None if v is not None else _why_na(biz, key))
    for a in business.ATTRIBUTION:
        spans[f"attr_{a}"] = F.add(f"biz_attr_{a}", f"Attribution: {a.replace('_', ' ')}", "business", biz["attribution"][a], "int",
                                   kind="export" if biz["attribution"][a] is not None else "unavailable", store="export",
                                   check={"type": "export_attr", "field": a})
    if cit["observed_prompts"]:
        spans["cite"] = F.add("cite_prompts_cited", f"Target prompts with a citation of our site (of {TARGET_PROMPTS})", "business", cit["cited_prompts"], "int",
                              sql=LATEST_CITE + "SELECT COUNT(DISTINCT prompt_id) FROM cur WHERE json_extract(data,'$.citation')=1")
    else:      # nothing observed is not a score of 0: the headline stays unavailable until an observation exists; coverage is its own figure
        spans["cite"] = F.add("cite_prompts_cited", f"Target prompts with a citation of our site (of {TARGET_PROMPTS})", "business", None, "int", kind="unavailable",
                              check={"type": "sql_zero", "sql": LATEST_CITE + "SELECT COUNT(DISTINCT prompt_id) FROM cur"},
                              note="no target prompt has been observed in any engine yet: this is not a score of 0")
    spans["cite_obs"] = F.add("cite_prompts_observed", f"Target prompts observed in at least one engine (of {TARGET_PROMPTS})", "business", cit["observed_prompts"], "int",
                              sql=LATEST_CITE + "SELECT COUNT(DISTINCT prompt_id) FROM cur")
    for e, d in cit["per"].items():
        spans[f"cite_obs_{e}"] = F.add(f"cite_{e}_observed", f"{e}: prompts observed", "business", d["observed"], "int",
                                       sql=LATEST_CITE + f"SELECT COUNT(*) FROM cur WHERE engine='{_q(e)}'")
        if d["observed"]:
            spans[f"cite_cit_{e}"] = F.add(f"cite_{e}_cited", f"{e}: prompts cited", "business", d["cited"], "int",
                                           sql=LATEST_CITE + f"SELECT COUNT(*) FROM cur WHERE engine='{_q(e)}' AND json_extract(data,'$.citation')=1")
        else:
            spans[f"cite_cit_{e}"] = F.add(f"cite_{e}_cited", f"{e}: prompts cited", "business", None, "int", kind="unavailable",
                                           check={"type": "sql_zero", "sql": LATEST_CITE + f"SELECT COUNT(*) FROM cur WHERE engine='{_q(e)}'"},
                                           note="not observed: this is not a score of 0")

    # 2 content learning (live) -----------------------------------------------------------------------
    spans["live_posts"] = F.add("live_posts", "Posts published", "content", len(fixtures.live_posts(store)), "int", sql=f"SELECT COUNT(*) FROM live_posts WHERE NOT {fixtures.sql_post_is_fixture()}")
    spans["live_metrics"] = F.add("live_metric_rows", "Metric rows read", "content", len(fixtures.live_metrics(store)), "int", sql=f"SELECT COUNT(*) FROM live_metrics WHERE NOT {fixtures.sql_metric_is_fixture()}")

    # 3 rehearsal view ---------------------------------------------------------------------------------
    def rc(id, label, value, where, note=None):
        spans[id] = F.add(id, label, "rehearsal", value, "int", store="rehearsal", note=note,
                          sql=CTE + f"SELECT COUNT(*) FROM reh_m m WHERE {where}")
    rc("reh_reads", "In-window reads stored", sum(1 for r in reh_m if (r.get("data") or {}).get("status") == "ok"), OKROW)
    rc("reh_stray", "Late or early reads kept outside every window", sum(1 for r in reh_m if (r.get("data") or {}).get("status") == "stray"),
       "json_extract(m.data,'$.status')='stray'")
    rc("reh_missed", "Windows closed with no read", sum(1 for r in reh_m if mstore.is_missed(r)), "m.source='missed_window'")
    rc("reh_disputed", "Readings in a disputed window", sum(1 for r in reh_m if (r.get("data") or {}).get("disputed")),
       "COALESCE(json_extract(m.data,'$.disputed'),0)=1")
    rc("reh_hold_na", "Reads with no 3-second hold (unavailable)", sum(1 for r in reh_m if (r.get("data") or {}).get("status") == "ok" and r.get("three_sec_hold") is None),
       f"{OKROW} AND m.three_sec_hold IS NULL")
    rc("reh_watch_na", "Reads with no average watch time (unavailable)", sum(1 for r in reh_m if (r.get("data") or {}).get("status") == "ok" and r.get("avg_watch_s") is None),
       f"{OKROW} AND m.avg_watch_s IS NULL")
    spans["reh_posts"] = F.add("reh_posts", "Rehearsal posts", "rehearsal", len(reh_p), "int", store="rehearsal",
                               sql=CTE + "SELECT COUNT(*) FROM reh_p")
    def one_per_post(metric: str, pl: str) -> list[float]:
        """One reconciled value per post for the 7d window. Readings that are not disputed agree on every metric they share,
        so the largest non-null value is the value; a second agreeing source adds a reading, never a post."""
        per: dict[str, float] = {}
        for r in reh_m:
            if ((r.get("data") or {}).get("status") == "ok" and not (r.get("data") or {}).get("disputed") and r.get("window") == "7d"
                    and r.get(metric) is not None and plat.get(r["post_id"]) == pl):
                per[r["post_id"]] = max(per.get(r["post_id"], r[metric]), r[metric])
        return list(per.values())

    def per_post_sql(agg: str, metric: str, pl: str) -> str:
        return (CTE + f"SELECT {agg}(v) FROM (SELECT m.post_id, MAX(m.{metric}) AS v FROM reh_m m JOIN reh_p p ON p.id=m.post_id "
                f"WHERE {OKROW} AND {NOTDISP} AND m.window='7d' AND p.platform='{pl}' GROUP BY m.post_id)")
    for pl in PLATFORMS:
        vals = one_per_post("views", pl)
        spans[f"reh_views_{pl}"] = F.add(f"reh_views7d_{pl}", f"{pl}: views at 7d, all posts (one value per post)", "rehearsal", sum(vals) if vals else None, "int", store="rehearsal",
                                         sql=per_post_sql("SUM", "views", pl))
    hv = one_per_post("three_sec_hold", "instagram")
    spans["reh_hold_ig"] = F.add("reh_hold7d_instagram_mean", "instagram: mean 3-second hold at 7d (one value per post)", "rehearsal", sum(hv) / len(hv) if hv else None, "f3", store="rehearsal",
                                 sql=per_post_sql("AVG", "three_sec_hold", "instagram"))

    # 4 production counts -------------------------------------------------------------------------------
    for t, label in (("scripts", "Scripts written"), ("renders", "Renders"), ("assets", "Assets in the register"), ("judgements", "Judge panel rows")):
        spans[f"prod_{t}"] = F.add(f"prod_{t}", label, "production", len(store.current(t, rehearsal=False)), "int", sql=f"SELECT COUNT(*) FROM live_{t}")
    return F, {"spans": spans, "business": biz, "citations": cit}


# ---- html ---------------------------------------------------------------------------------------------
def _e(s) -> str:
    return html.escape(str(s))


def tile(label: str, span: str, *, na: bool, why: str, src: str, wide: bool = False, unit: str = "") -> str:
    return (f'<div class="tile{" na" if na else ""}{" wide" if wide else ""}"><div class="k">{_e(label)}</div>'
            f'<div class="big">{span}{f" <small>{_e(unit)}</small>" if unit and not na else ""}</div>'
            f'<div class="why">{_e(why)}</div><div class="src">{_e(src)}</div></div>')


def business_section(F: Figs, ctx: dict) -> str:
    sp, biz, cit = ctx["spans"], ctx["business"], ctx["citations"]
    why_biz = lambda key: ("Not published yet. zs-business has not put a read-only aggregate at data/business_export.json; the engine never writes there."
                           if not biz["present"] and not biz["problems"][1:] and "no export file" in (biz["problems"] or [""])[0] else _why_na(biz, key))
    tiles = []
    for key, label, kind in business.FIELDS:
        na = biz["values"][key] is None
        tiles.append(tile(label, sp[key], na=na, why=why_biz(key) if na else (f"As of {biz['as_of']}." + (" STALE: " + next(p for p in biz["problems"] if "stale" in p) if biz["stale"] else "")), src="source: " + (biz["source"] or "zs-business export (none yet)")))
    obs_note = (f"Latest read per engine and prompt. Observed in: " + (", ".join(e for e, d in cit["per"].items() if d["observed"]) or "no engine") +
                "; not observed: " + (", ".join(e for e, d in cit["per"].items() if not d["observed"]) or "none") + ".")
    rows = "".join(f'<tr><td>{_e(e)}</td><td class="num">{sp[f"cite_obs_{e}"]} / {TARGET_PROMPTS}</td><td class="num">{sp[f"cite_cit_{e}"]}</td></tr>' for e in cit["per"])
    cite = (f'<div class="tile wide"><div class="k">Citations of our site on the {TARGET_PROMPTS} target prompts</div>'
            f'<div class="big">{sp["cite"]}{"" if not cit["observed_prompts"] else f" <small>of {TARGET_PROMPTS} prompts cited</small>"}</div>'
            f'<div class="why">{sp["cite_obs"]} of {TARGET_PROMPTS} prompts were observed in at least one engine. {_e(obs_note)}</div>'
            f'<table class="eng"><thead><tr><th>engine</th><th class="num">observed</th><th class="num">cited</th></tr></thead><tbody>{rows}</tbody></table>'
            f'<div class="src">source: data/aeo_checks.jsonl (live rows, latest observation per engine and prompt)</div></div>')
    attr = ("<p class=\"muted\" style=\"margin:14px 0 0\">Attribution of the counts above, never merged into them: direct " + sp["attr_direct"] +
            ", self-reported " + sp["attr_self_reported"] + ", unattributed " + sp["attr_unattributed"] +
            ". Organic social does not prove cause.</p>")
    probs = ("<p class=\"muted\" style=\"margin:10px 0 0\">Export problems: " + _e("; ".join(biz["problems"])) + "</p>") if biz["problems"] else ""
    return ('<section id="business"><h2><span class="n">1</span> Business measures</h2>'
            '<p class="lede">The five measures from BRIEF section 8. They lead because the engine is judged on whether a paid pilot followed, not on how much it made.</p>'
            f'<div class="tiles">{"".join(tiles)}{cite}</div>{attr}{probs}</section>')


def content_section(F: Figs, ctx: dict) -> str:
    sp = ctx["spans"]
    return ('<section id="content"><h2><span class="n">2</span> Content learning</h2>'
            f'<div class="card"><p style="margin-top:0"><strong>{sp["live_posts"]} posts published</strong>, {sp["live_metrics"]} metric rows read. '
            'Lift, winners, losers and the Monday review start when the first posts reach their 7-day window. '
            'The review stays "not tuned" until 30 posts hold both a judge score and a lift.</p>'
            '<p class="muted" style="margin-bottom:0">Nothing on this page below is a live result. The rehearsal view in the next section replays 24 synthetic posts through the same code, so the machine is proven before the first real post.</p></div></section>')


def _bar(lift: float | None, cls: str) -> str:
    if lift is None:
        return '<span class="fig-na">unavailable</span>'
    w = max(0.0, min(lift / 2.5, 1.0)) * 100
    refs = "".join(f'<i class="ref" style="left:{x / 2.5 * 100:.1f}%"></i>' for x in (0.6, 1.0, 1.5))
    return f'<div class="track"><b class="bar {cls}" style="width:{w:.1f}%"></b>{refs}</div>'


def rehearsal_section(F: Figs, ctx: dict, facts: dict, posts: list[JPost]) -> str:
    sp = ctx["spans"]
    ents = {e["post_id"]: e for e in facts["entries"]}
    rows = []
    for p in sorted(posts, key=lambda p: (p.platform, p.posted_at)):
        e = ents[p.id]
        states = "".join(f'<td class="num"><span class="cell st-{(p.snaps.get(w) or {"state": "open"})["state"]}">{(p.snaps.get(w) or {"state": "open"})["state"]}</span></td>' for w in ("24h", "48h", "7d"))
        vid = f"views7d:{p.id}"
        v, st = p.metric("7d", "views")[:2]
        sql = CTE + (f"SELECT MAX(m.views) FROM reh_m m WHERE m.post_id='{p.id}' AND m.window='7d' AND {OKROW} AND {NOTDISP}")
        vs = F.add(vid, f"Views at 7d, {p.id}", "rehearsal", v if st == "ok" else None, "int", store="rehearsal", sql=sql if st == "ok" else None,
                   kind="sql" if st == "ok" else "state", note=None if st == "ok" else st)
        cells = []
        for m, klass in (("three_sec_hold", "hold"), ("avg_watch_s", "watch")):
            lf = e["lift"][m]
            cls = "win" if lf is not None and lf >= facts["thresholds"]["win_at"] else "lose" if lf is not None and lf <= facts["thresholds"]["lose_at"] else ""
            sid = F.add(f"lift:{p.id}:{m}:7d", f"Lift {m}, {p.id}", "rehearsal", lf, "f2", kind="derived", store="rehearsal",
                        note="lift = value / median of the trailing 10 comparable earlier posts; verified by an independent recompute")
            cells.append(f'<td>{_bar(lf, cls)}</td><td class="num">{sid}</td>')
        cls_txt = {"winner": '<span class="pill ok">winner</span>', "loser": '<span class="pill bad">loser</span>', "mixed": '<span class="pill warn">mixed</span>',
                   "none": '<span class="pill info">between</span>', "unavailable": '<span class="pill info">no lift yet</span>'}[e["class"]]
        rows.append(f'<tr><td>{_e(e["label"])}<div class="mono muted" style="font-size:11px">{_e(p.id)}</div></td>{states}'
                    f'<td class="num">{vs if st == "ok" else f"<span class=\"fig-na\">{_e(st)}</span>"}</td>{cells[0]}{cells[1]}<td>{cls_txt}</td></tr>')
    wl = (f'<div class="kpis"><div class="kpi"><div class="k">Winners</div><div class="v">{F.add("reh_winners", "Winners", "rehearsal", len(facts["winners"]), "int", kind="derived", store="rehearsal")}</div></div>'
          f'<div class="kpi"><div class="k">Losers</div><div class="v">{F.add("reh_losers", "Losers", "rehearsal", len(facts["losers"]), "int", kind="derived", store="rehearsal")}</div></div>'
          f'<div class="kpi"><div class="k">No lift yet</div><div class="v">{F.add("reh_nolift", "Posts with no lift yet", "rehearsal", len(facts["no_lift"]), "int", kind="derived", store="rehearsal")}</div></div>'
          f'<div class="kpi"><div class="k">Judge calibration</div><div class="v" style="font-size:24px">{"tuned" if facts["calibration"]["tuned"] else "not tuned"}</div></div></div>')
    sw, sl = facts["shared_winners"], facts["shared_losers"]
    share = (f'<p class="muted">Every winner shares: {_e("; ".join(f"{k} = {v}" for k, v in sw["all"].items()) or "nothing")}. '
             f'Every loser shares: {_e("; ".join(f"{k} = {v}" for k, v in sl["all"].items()) or "nothing")}. '
             f'{_e(facts["calibration"]["line"])}</p>')
    kp = lambda label, id: f'<div class="kpi"><div class="k">{_e(label)}</div><div class="v">{sp[id]}</div></div>'
    kpis = ('<div class="kpis">' + kp("Rehearsal posts", "reh_posts") + kp("In-window reads", "reh_reads") + kp("Windows closed with no read", "reh_missed") +
            kp("Late reads kept out", "reh_stray") + kp("Readings in dispute", "reh_disputed") + kp("Hold unavailable", "reh_hold_na") +
            kp("Watch time unavailable", "reh_watch_na") + kp("IG mean hold at 7d", "reh_hold_ig") + '</div>')
    views = ('<div class="kpis">' + "".join(kp(f"{pl} views at 7d", f"reh_views_{pl}") for pl in PLATFORMS) + '</div>')
    return ('<section id="rehearsal"><h2><span class="n">3</span> Rehearsal view</h2>'
            '<div class="rehearsal"><div class="banner">INTERNAL REHEARSAL. 24 synthetic posts replayed through the real code to prove it. These readings say nothing about how real posts perform. Label: internal_rehearsal.</div>'
            + kpis + views + wl + share +
            '<h3>Every rehearsal post at 7 days</h3><div class="card scroll"><table><thead><tr><th>post</th><th>24h</th><th>48h</th><th>7d</th><th class="num">views 7d</th>'
            '<th>hold lift</th><th class="num"></th><th>watch lift</th><th class="num"></th><th>call</th></tr></thead><tbody>' + "".join(rows) + '</tbody></table>'
            '<div class="legend"><span>bars run 0 to 2.5; dashed lines mark 0.6, 1.0 and 1.5</span><span><i style="background:var(--ok)"></i>winner (1.5 or more)</span>'
            '<span><i style="background:var(--bad)"></i>loser (0.6 or less)</span><span>unavailable: fewer than 3 comparable earlier posts, or the platform gave no figure</span></div></div>'
            '</div></section>')


def production_section(F: Figs, ctx: dict) -> str:
    sp = ctx["spans"]
    k = lambda label, id: f'<div class="kpi"><div class="k">{_e(label)}</div><div class="v">{sp[id]}</div></div>'
    return ('<section id="production"><h2><span class="n">4</span> Production counts</h2>'
            '<p class="lede">Capacity, not success. A high count here with a flat business measure above means the machine is making things nobody buys because of.</p>'
            f'<div class="kpis">{k("Scripts written", "prod_scripts")}{k("Renders", "prod_renders")}{k("Assets registered", "prod_assets")}{k("Judge panel rows", "prod_judgements")}</div></section>')


def checks_section(F: Figs) -> str:
    rows = []
    for f in F.items:
        how = ("<pre>" + _e(f["sql"]) + "</pre>") if f["sql"] else _e({"derived": "derived: independent recompute from sqlite rows (spotcheck)",
                                                                       "export": "read from data/business_export.json",
                                                                       "unavailable": (f["note"] or "unavailable"), "state": "the window is not a clean read: " + str(f["note"])}.get(f["kind"], f["kind"]))
        rows.append(f'<tr><td class="v">{_e(f["id"])}</td><td>{_e(f["label"])}</td><td class="v">{_e(f["store"])}</td><td>{how}</td></tr>')
    return ('<section id="checks"><h2><span class="n">5</span> How figures are checked</h2>'
            '<p class="lede">Each number above is computed from the JSONL rows. The query beside it gives the same number on <span class="mono">data/engine.sqlite</span>; '
            '<span class="mono">bin/engine learn spotcheck</span> runs them and compares them with this page.</p>'
            '<div class="card scroll"><details><summary>Show all ' + str(len(F.items)) + ' figures and their queries</summary><table><thead><tr><th>figure</th><th>what</th><th>store</th><th>check</th></tr></thead><tbody>'
            + "".join(rows) + '</tbody></table></details></div></section>')


def build(store: Store, root: Path, out_dir: Path, *, now: datetime) -> dict:
    from _lib.atomic import atomic_write_json, atomic_write_text
    F, ctx = collect(store, root, now)
    facts = review.build_facts(store, rehearsal=True, now=now)
    posts, _ = join_posts(store, rehearsal=True, now=now)
    # figures that need the facts are added while rendering the rehearsal section
    body = (business_section(F, ctx) + content_section(F, ctx) + rehearsal_section(F, ctx, facts, posts) + production_section(F, ctx) +
            '<div class="foot">Computed by ' + _e(VERSION) + ' from the engine data files at ' + _e(now.strftime("%Y-%m-%dT%H:%M:%SZ")) +
            '. No model wrote a figure. Rehearsal rows are labelled internal_rehearsal and never counted as live. Fonts and styles are inlined; this page loads nothing from the network.</div>')
    body = body.replace("<!--__CHECKS__-->", "")
    body += ""  # the checks table is last so it lists every figure
    body_checks = checks_section(F)
    # insert the checks section before the footer so the page order stays 1 to 5
    i = body.index('<div class="foot">')
    body = body[:i] + body_checks + body[i:]
    tpl = (root / "06-templates" / "dashboard" / "dashboard.template.html").read_text(encoding="utf-8")
    page = (tpl.replace("/*__FONTS__*/", _font_css(root)).replace("__TITLE__", "Weekly measures")
            .replace("__EYEBROW__", "Marketing engine, weekly measures, " + now.strftime("%Y-%m-%d"))
            .replace("__LEDE__", "Business measures first. Production counts last, because making assets is capacity, not success. A number the engine does not know reads unavailable, never 0.")
            .replace("__STAMP__", "rehearsal data labelled; live: " + str(len(fixtures.live_posts(store))) + " posts")
            .replace("<!--__BODY__-->", body))
    if network_refs(page) or "/*__" in page or "__BODY__" in page:
        raise ValueError(f"dashboard.html must load nothing from the network, hold no script and have no unfilled placeholder: {network_refs(page)[:3]}")
    out_dir.mkdir(parents=True, exist_ok=True)
    atomic_write_text(out_dir / "dashboard.html", page)
    doc = {"analyst": VERSION, "generated_for": now.strftime("%Y-%m-%dT%H:%M:%SZ"), "order": ["business", "content", "rehearsal", "production", "checks"],
           "business_first": [i for i in BRIEF8_FIRST if any(f["id"] == i for f in F.items)], "figures": F.items,
           "figure_counts": {k: sum(1 for f in F.items if f["kind"] == k) for k in ("sql", "derived", "export", "unavailable", "state")}}
    atomic_write_json(out_dir / "dashboard.json", doc)
    return {"figures": len(F.items), "counts": doc["figure_counts"], "path": str(out_dir / "dashboard.html")}

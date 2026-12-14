"""Measurement (ZAB-131): the weekly numbers behind the Care plan, from tracking runs and audits over time.

Per run date and engine: how often the business is visible in the answer, cited (linked), or denied, split into
branded and category questions. Between the last two dates: the change, questions newly won and newly lost, and
new wrong facts (the facts checker on the latest runs). Audit scores over time if audits are given.

Search clicks (a Search Console or Bing Webmaster performance export) and AI referral visits (an analytics export
with a source or referrer column) join from CSV files. Whatever is not given is reported as not connected rather
than as zeros.
"""
import csv
import re
import urllib.parse
from collections import defaultdict

from .plan import _truthy
from .sources import facts_check


def _ok(r):
    return r.get("error") in (None, "None", "")


def rates(tracks):
    """{date: {engine: {type: {"n", "visible", "cited", "denied"}}}} plus "all" per engine."""
    out = defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: {"n": 0, "visible": 0, "cited": 0, "denied": 0})))
    for t in tracks:
        d = t.get("date", "?")
        for r in t.get("results", []):
            if not _ok(r):
                continue
            for typ in (r.get("type", "category"), "all"):
                c = out[d][r.get("engine", "?")][typ]
                c["n"] += 1
                c["visible"] += _truthy(r.get("visible"))
                c["cited"] += _truthy(r.get("citation"))
                c["denied"] += _truthy(r.get("denial"))
    return out


def won(tracks_for_date):
    """{(engine, q): True if visible and cited}"""
    out = {}
    for t in tracks_for_date:
        for r in t.get("results", []):
            if _ok(r):   # two files for one date: won if either run won it
                k = (r.get("engine", "?"), r["q"])
                out[k] = out.get(k, False) or (_truthy(r.get("visible")) and _truthy(r.get("citation")))
    return out


def label_repeats(tracks):
    """Two files of one engine on one date (two runs of the same lane) stay apart: the second is "engine (run 2)".
    Counting them as one engine doubled its question count."""
    seen = defaultdict(int)
    out = []
    for t in tracks:
        engines = {r.get("engine", "?") for r in t.get("results", [])}
        rename = {}
        for e in engines:
            seen[(t.get("date"), e)] += 1
            n = seen[(t.get("date"), e)]
            if n > 1:
                rename[e] = f"{e} (run {n})"
        out.append(dict(t, results=[dict(r, engine=rename.get(r.get("engine", "?"), r.get("engine", "?")))
                                    for r in t.get("results", [])]) if rename else t)
    return out


AI_REFERRERS = {"chatgpt.com": "ChatGPT", "chat.openai.com": "ChatGPT", "perplexity.ai": "Perplexity",
                "gemini.google.com": "Gemini", "claude.ai": "Claude", "copilot.microsoft.com": "Copilot",
                "you.com": "You.com", "meta.ai": "Meta AI", "chat.deepseek.com": "DeepSeek", "grok.com": "Grok"}
SOURCE_COLS = ("session source", "source", "referrer", "referrer domain", "referring domain", "page referrer",
               "session source / medium", "source / medium", "referer")
COUNT_COLS = ("sessions", "visits", "entrances")   # visits only: users and page views are other units
MEDIUM_COLS = ("session medium", "medium")
OTHER_UNITS = ("visitors", "users", "total users", "views", "pageviews", "count")
TOTAL_ROW = re.compile(r"^(grand )?totals?$", re.I)
WHOLE = re.compile(r"\d+(\.0+)?")


def read_csv(path):
    """Rows with lower-cased, trimmed headers. Raises ValueError on a file with no header row."""
    with open(path, newline="", encoding="utf-8-sig") as f:
        lines = [ln for ln in f if ln.strip() and not ln.startswith("#")]   # GA4 exports start with # comments
    r = csv.DictReader(lines)
    if not r.fieldnames:
        raise ValueError(f"{path}: no header row")
    cols = [(k or "").strip().lower() for k in r.fieldnames]
    rows = []
    for i, row in enumerate(r, start=2):   # the header is row 1
        if None in row:
            raise ValueError(f"{path}: row {i} has more fields than the header (a number with an unquoted comma?)")
        rows.append({(k or "").strip().lower(): (v or "").strip() for k, v in row.items()})
    return rows, cols


def _count(row, col, label):
    """A whole number of clicks, impressions or visits. Empty is 0; anything else that is not a whole number
    (N/A, 1.234, 12%) is refused, so "not measured" is never shown as a measured number."""
    v = (row.get(col) or "").replace(",", "").strip()
    if not v:
        return 0
    if not WHOLE.fullmatch(v):
        raise ValueError(f"{col} for {label!r} is {row.get(col)!r}, not a whole number")
    return int(float(v))


def _data_rows(rows, label_col):
    return [r for r in rows if not TOTAL_ROW.match(r.get(label_col, ""))]   # a Total row would be counted twice


def search_totals(rows, cols):
    """Clicks and impressions from a Search Console or Bing Webmaster performance export (queries or pages)."""
    if "clicks" not in cols:
        raise ValueError("no Clicks column: export Performance > Queries or Pages as CSV")
    label = cols[0]
    rows = [dict(r, clicks=_count(r, "clicks", r.get(label, "")), impressions=_count(r, "impressions", r.get(label, "")))
            for r in _data_rows(rows, label)]
    top = sorted(rows, key=lambda r: -r["clicks"])[:5]
    return {"clicks": sum(r["clicks"] for r in rows), "impressions": sum(r["impressions"] for r in rows),
            "top": [{"label": r.get(label, ""), "clicks": r["clicks"], "impressions": r["impressions"]} for r in top]}


def _host(v):
    v = v.split(" / ")[0].strip().lower()
    h = urllib.parse.urlsplit(v if "//" in v else "//" + v).hostname or ""
    return h.removeprefix("www.")


def ai_referrals(rows, cols):
    """Visits per AI assistant from an analytics export with a source or referrer column."""
    src = next((c for c in SOURCE_COLS if c in cols), None)
    if not src:
        raise ValueError("no source or referrer column")
    cnt = next((c for c in COUNT_COLS if c in cols), None)
    other = next((c for c in OTHER_UNITS if c in cols), None)
    if not cnt and other:
        raise ValueError(f"no Sessions or Visits column (found {other.title()}): export sessions, so the report counts visits")
    out = {}
    med = next((c for c in MEDIUM_COLS if c in cols), None)
    for r in _data_rows(rows, src):
        value = r.get(src, "")
        medium = (r.get(med, "") if med else value.split(" / ", 1)[1] if " / " in value else "").strip().lower()
        if medium and medium not in ("referral", "(not set)", "(none)"):
            continue   # claude.ai / email is a mail campaign, not a visit sent by the assistant
        h = _host(value)
        eng = next((e for d, e in AI_REFERRERS.items() if h == d or h.endswith("." + d)), None)
        if eng:
            out[eng] = out.get(eng, 0) + (_count(r, cnt, value) if cnt else 1)
    return out


def summary(tracks, facts=None, audits=(), search=(), referrals=()):
    """search: [{"name", "date", "clicks", "impressions", "top"}]; referrals: [{"date", "by_engine"}]."""
    tracks = label_repeats(tracks)
    by_date = defaultdict(list)
    for t in tracks:
        if re.match(r"^\d{4}-\d{2}-\d{2}", str(t.get("date", ""))):   # an undated run cannot be placed in time
            by_date[t["date"][:10]].append(t)
    dates = sorted(by_date)
    rt = rates([t for d in dates for t in by_date[d]])
    res = {"dates": dates, "rates": {d: {e: dict(v) for e, v in rt[d].items()} for d in dates},
           "audits": sorted(({"date": a.get("date") or a.get("audited_on") or "?", "score": a.get("score")} for a in audits),
                            key=lambda x: x["date"]),
           "changes": None, "alerts": [], "search": sorted(search, key=lambda x: (x["name"], x["date"])),
           "referrals": sorted(referrals, key=lambda x: x["date"]),
           "not_connected": ([] if search else ["search clicks (ZAB-129)"]) +
                            ([] if referrals else ["AI referral visits (ZAB-129)"])}
    if len(dates) >= 2:
        before, after = won(by_date[dates[-2]]), won(by_date[dates[-1]])
        common = set(before) & set(after)
        res["changes"] = {"from": dates[-2], "to": dates[-1],
                          "newly_won": sorted(f"{e}: {q}" for e, q in common if after[(e, q)] and not before[(e, q)]),
                          "newly_lost": sorted(f"{e}: {q}" for e, q in common if before[(e, q)] and not after[(e, q)])}
        for e, q in common:
            if before[(e, q)] and not after[(e, q)]:
                res["alerts"].append(f"Lost on {e}: {q}")
    if facts and dates:
        for a in facts_check(by_date[dates[-1]], facts)["answers"]:
            bits = [("does not know the business" if w == "denial" else f"{w} {v}")
                    for w, v, _ in a["issues"] if w in ("email", "phone", "price", "denial")]
            if bits:
                res["alerts"].append(f"{a['engine']} on \"{a['q']}\": " + "; ".join(bits))
    return res


def _pct(c, key):
    return f"{round(100 * c[key] / c['n'])}%" if c["n"] else "-"


def report(s, name):
    out = [f"# AI visibility report: {name}", "",
           f"Runs: {', '.join(s['dates']) or 'none'}. Visible = the answer names the business; cited = it links the "
           "business's site; denied = it says it does not know the business.", ""]
    for d in s["dates"][-2:]:
        out += [f"## {d}", "", "| Engine | Questions | Visible | Cited | Denied | Category visible | Branded visible |",
                "|---|---|---|---|---|---|---|"]
        for e, types in sorted(s["rates"][d].items()):
            a = types["all"]
            cat = types.get("category", {"n": 0})
            br = types.get("branded", {"n": 0})
            out.append(f"| {e} | {a['n']} | {_pct(a, 'visible')} | {_pct(a, 'cited')} | {_pct(a, 'denied')} | "
                       f"{_pct(cat, 'visible') if cat['n'] else '-'} | {_pct(br, 'visible') if br['n'] else '-'} |")
        out.append("")
    if s["changes"]:
        c = s["changes"]
        out += [f"## Change from {c['from']} to {c['to']}", "",
                f"Newly won: {len(c['newly_won'])} · newly lost: {len(c['newly_lost'])}", ""]
        out += [f"- won: {x}" for x in c["newly_won"]] + [f"- lost: {x}" for x in c["newly_lost"]] + [""]
    if s["audits"]:
        out += ["## Site audit", ""] + [f"- {a['date']}: {a['score']}/100" for a in s["audits"]] + [""]
    if s.get("search"):
        out += ["## Search clicks", "", "| Console | Period ending | Clicks | Impressions | Top by clicks |", "|---|---|---|---|---|"]
        for x in s["search"]:
            top = "; ".join(f"{t['label']} ({t['clicks']})" for t in x["top"][:3]) or "-"
            out.append(f"| {x['name']} | {x['date']} | {x['clicks']} | {x['impressions']} | {top} |")
        out.append("")
    if s.get("referrals"):
        out += ["## Visits from AI assistants", ""]
        for x in s["referrals"]:
            by = ", ".join(f"{e} {n}" for e, n in sorted(x["by_engine"].items(), key=lambda kv: -kv[1])) or "none"
            out.append(f"- {x['date']}: {sum(x['by_engine'].values())} ({by})")
        out.append("")
    out += ["## Alerts", ""] + ([f"- {a}" for a in s["alerts"]] or ["- none"]) + [""]
    if s["not_connected"]:
        out += ["Not connected yet: " + ", ".join(s["not_connected"]) + ".", ""]
    return "\n".join(out)

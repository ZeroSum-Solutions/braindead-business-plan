"""Measurement (ZAB-131): the weekly numbers behind the Care plan, from tracking runs and audits over time.

Per run date and engine: how often the business is visible in the answer, cited (linked), or denied, split into
branded and category questions. Between the last two dates: the change, questions newly won and newly lost, and
new wrong facts (the facts checker on the latest runs). Audit scores over time if audits are given.

Search clicks and AI referral visits (ZAB-129) join here once the consoles are connected; until then the report
says they are not connected rather than showing zeros.
"""
import re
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


def summary(tracks, facts=None, audits=()):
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
           "changes": None, "alerts": [], "not_connected": ["search clicks (ZAB-129)", "AI referral visits (ZAB-129)"]}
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
    out += ["## Alerts", ""] + ([f"- {a}" for a in s["alerts"]] or ["- none"]) + [""]
    out += ["Not connected yet: " + ", ".join(s["not_connected"]) + ".", ""]
    return "\n".join(out)

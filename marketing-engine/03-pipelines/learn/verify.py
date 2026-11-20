"""H2 checks: the dashboard and the Monday review (rubric H2, CMD half; the Monday read-through is HUMAN).

`run_h2(store, out_dir)` is importable so `engine verify H2` (P13) can call it. It reads the files as written, so a
page that was hand-edited or is stale fails here.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from _lib.data import Store

from . import spotcheck
from .dashboard import BRIEF8_FIRST, network_refs

SECTION_ORDER = ("business", "content", "rehearsal", "production", "checks")


def _check(name: str, ok: bool, detail: str) -> dict:
    return {"name": name, "ok": bool(ok), "detail": detail}


def _sections(page: str) -> dict[str, str]:
    out = {}
    for m in re.finditer(r'<section id="([a-z]+)">(.*?)</section>', page, re.S):
        out[m.group(1)] = m.group(2)
    return out


def run_h2(store: Store | None = None, out_dir=None, *, spot: bool = True, rebuild: bool = True) -> dict:
    from _lib.data import default_store
    store = store or default_store()
    out = Path(out_dir) if out_dir else store.root / "07-outputs" / "acceptance-01" / "learning"
    checks: list[dict] = []
    files = {n: out / n for n in ("dashboard.html", "dashboard.json", "monday.md", "review.facts.json")}
    missing = [n for n, p in files.items() if not p.exists()]
    checks.append(_check("files written", not missing, "dashboard.html, dashboard.json, monday.md and review.facts.json exist" if not missing else "missing: " + ", ".join(missing)))
    if missing:
        return {"id": "H2", "ok": False, "out_dir": str(out), "checks": checks, "failed": [c["name"] for c in checks if not c["ok"]]}
    page = files["dashboard.html"].read_text(encoding="utf-8")
    doc = json.loads(files["dashboard.json"].read_text(encoding="utf-8"))
    md = files["monday.md"].read_text(encoding="utf-8")
    facts = json.loads(files["review.facts.json"].read_text(encoding="utf-8"))
    secs = _sections(page)

    # 1 order: business measures lead, asset counts come last
    idx = [page.find(f'<section id="{s}">') for s in SECTION_ORDER]
    ok = all(i >= 0 for i in idx) and idx == sorted(idx)
    first = list(doc.get("business_first") or [])
    first_ok = first == list(BRIEF8_FIRST)
    first_page = re.findall(r'data-figure="([^"]+)"', secs.get("business", ""))
    lead = [x for x in first_page if x in BRIEF8_FIRST]
    checks.append(_check("leads with BRIEF section 8 measures", ok and first_ok and lead[:5] == list(BRIEF8_FIRST[:5]) and "prod_assets" not in first_page,
                         f"section order {[s for _, s in sorted(zip(idx, SECTION_ORDER))]}; first figures on the page: {lead[:5]}; production counts sit after the rehearsal view"))

    # 2 rehearsal view separate and labelled
    reh = secs.get("rehearsal", "")
    reh_ids = {f["id"] for f in doc["figures"] if f["store"] == "rehearsal"}
    outside = [i for i in re.findall(r'data-figure="([^"]+)"', page.replace(reh, "")) if i in reh_ids]
    checks.append(_check("rehearsal data is a separate labelled view", "internal_rehearsal" in reh and "INTERNAL REHEARSAL" in reh and not outside,
                         f"banner and label present in section 3; rehearsal figures outside it: {len(outside)}"))

    # 3 no network, no script
    bad = network_refs(page)
    checks.append(_check("page loads nothing from the network", not bad,
                         "no URL, no script tag, no external src, href, action, import or url()" if not bad else f"found {bad[:3]}"))

    # 4 every json figure is on the page once as a data-figure span
    ids = re.findall(r'data-figure="([^"]+)"', page)
    jids = [f["id"] for f in doc["figures"]]
    dup = {i for i in ids if ids.count(i) > 1}
    checks.append(_check("figure list matches the page", set(ids) == set(jids) and not dup,
                         f"{len(jids)} figures in dashboard.json, {len(set(ids))} distinct on the page; duplicates: {sorted(dup)[:3]}"))

    # 5 an unavailable figure never shows 0
    zero_na = [f["id"] for f in doc["figures"] if f["kind"] in ("unavailable", "state") and f["display"] != "unavailable"]
    checks.append(_check("unknown figures read unavailable, never 0", not zero_na,
                         f"{doc['figure_counts'].get('unavailable', 0)} unavailable figures all read 'unavailable'" if not zero_na else f"shown as a number: {zero_na[:3]}"))

    # 6 monday.md structure
    win_h, lose_h = re.search(r"^## Winners \((\d+)\)", md, re.M), re.search(r"^## Losers \((\d+)\)", md, re.M)
    n_win, n_lose = (int(win_h.group(1)) if win_h else -1), (int(lose_h.group(1)) if lose_h else -1)
    sw, sl = facts["shared_winners"], facts["shared_losers"]
    rehearsal = facts.get("store") == "rehearsal"
    # Live invariants hold for every week: the headings agree with the facts, and a group with members names what they share
    # (or says it is empty). The rehearsal demonstration needs more: both groups must exist, to prove the machine finds them.
    counts_ok = n_win == len(facts["winners"]) and n_lose == len(facts["losers"])
    group_ok = lambda n, g, who, empty: ((n > 0 and bool(g["all"] or g["most"] or g["n"]) and f"Shared by every {who}" in md) if n else f"No {empty} this week." in md)
    live_ok = counts_ok and group_ok(n_win, sw, "winner", "winners") and group_ok(n_lose, sl, "loser", "losers")
    demo_ok = n_win > 0 and n_lose > 0 and bool(sw["all"] or sw["most"]) and bool(sl["all"] or sl["most"])
    checks.append(_check("monday.md has winners and losers with shared spec fields", live_ok and (demo_ok or not rehearsal),
                         f"{n_win} winners share {sw['all'] or sw['most']}; {n_lose} losers share {sl['all'] or sl['most']}"
                         + ("; rehearsal demonstration needs both groups" if rehearsal else "; a week with none is valid")))
    exp_sec = md.split("## One experiment", 1)[1].split("\n## ", 1)[0] if "## One experiment" in md else ""
    stops = re.findall(r"\*\*Stop rule:\*\* (.+)", exp_sec)
    vars_ = re.findall(r"\*\*Variable:\*\*", exp_sec)
    checks.append(_check("one experiment with a stop rule", len(vars_) == 1 and len(stops) == 1 and len(stops[0]) > 30,
                         f"{len(vars_)} experiment; stop rule: {stops[0] if stops else 'none'}"))
    ch_sec = md.split("## Three proposed changes", 1)[1].split("\n## ", 1)[0] if "## Three proposed changes" in md else ""
    nums = re.findall(r"^(\d+)\. ", ch_sec, re.M)
    checks.append(_check("three proposed changes", nums == ["1", "2", "3"] and len(facts["changes"]) == 3, f"{len(nums)} numbered changes in monday.md, {len(facts['changes'])} in the facts"))
    cal = facts["calibration"]
    eligible_ok = (cal["tuned"] == (cal["n_pairs"] >= cal["needed"] and cal["rho"] is not None)) and ("not tuned" in md) == (not cal["tuned"]) \
        and all(j["tuned"] == (j["n_pairs"] >= j["needed"] and j["rho"] is not None) for j in (cal.get("by_judge") or {}).values())
    checks.append(_check('calibration follows the eligible post count ("not tuned" below 30)', eligible_ok and (not rehearsal or not cal["tuned"]),
                         cal["line"]))

    # 7 the review is recorded for a person to decide, not applied
    exps = [e for e in store.current("experiments", rehearsal=facts["store"] == "rehearsal") if e.get("week") == facts["week"]]
    revs = [r for r in store.current("reviews", rehearsal=facts["store"] == "rehearsal") if r.get("kind") == "monday" and r.get("week") == facts["week"]]
    running = bool((facts.get("experiment") or {}).get("existing"))
    exp_ok = (len(exps) >= 1 or running) and (all(e["status"] == "proposed" for e in exps) if rehearsal else
                                              all(e["status"] in ("proposed", "running", "stopped", "done") for e in exps))
    checks.append(_check("experiment and review rows stored, nothing applied", exp_ok and len(revs) >= 1,
                         f"{len(exps)} experiment row(s) status {sorted({e['status'] for e in exps})}; {len(revs)} review row(s), decided_by {[r.get('decided_by') for r in revs]}"))

    # 8 spot check against SQL
    if spot:
        sc = spotcheck.run(store, out, rebuild=rebuild)
        (out / "spotcheck.json").write_text(json.dumps(sc, indent=1) + "\n", encoding="utf-8")
        checks.append(_check("figures match the SQL (10-figure spot check plus all)", sc["ok"],
                             f"{sc['figures_checked']} page figures checked ({sc['by_kind']}), {sc['monday_cells_checked']} monday.md cells; mismatches: {len(sc['mismatches'])}; sample of 10 all match: {all(s['match'] for s in sc['sample_10'])}"))
    failed = [c["name"] for c in checks if not c["ok"]]
    return {"id": "H2", "ok": not failed, "out_dir": str(out), "checks": checks, "failed": failed,
            "human": "Monday read-through: a person reads monday.md and says whether the winners and losers make sense; see human-H2.md"}

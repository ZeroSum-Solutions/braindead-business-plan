"""Run prompts on engines, score every answer strictly, summarise per engine and prompt type."""
import json
import time
from concurrent.futures import ThreadPoolExecutor

from . import engines
from .citation import score_answer


def row(engine, p, text, brand, meta=None, links=None, secs=0, error=None, model=""):
    return {"engine": engine, "model": model, "id": p["id"], "type": p["type"], "q": p["q"], "text": text,
            "meta": meta or {}, "secs": secs, "error": error, "source_links": list(links or []),
            **score_answer(text, brand, links, branded=p["type"] == "branded")}


def run_lanes(prompts, brand, lanes, workers=4, runner_for=None):
    jobs = [(l, p) for l in lanes for p in prompts]

    def one(job):
        lane, p = job
        r = engines.ask(lane, p["q"], runner=(runner_for or {}).get(lane))
        return row(lane, p, r["text"], brand, r["meta"], links=r["meta"].get("annotation_urls"), secs=r["secs"],
                   error=r["error"], model=engines.LANES.get(lane, {}).get("model", ""))

    with ThreadPoolExecutor(max_workers=workers) as ex:
        return list(ex.map(one, jobs))


def ui_rows(engine, rows, prompts_by_id, brand):
    """Score UI captures. Fail closed (error row, nothing scored) on a CAPTCHA, an incomplete or empty
    capture, or a capture whose question differs from the configured prompt for that id.

    Google rows carry `surface_state`. `answer` rows are scored; `no_ai_overview` rows are kept apart (no error, no
    score, not in the denominator); `incomplete` rows are error rows. Every row also gets `n_shown`, the citations
    the surface showed."""
    out = []
    for r in rows:
        p = prompts_by_id[r["id"]]
        state = r.get("surface_state")
        extra = {"surface_state": state, "n_shown": r.get("n_shown", len(r.get("links", [])) if r["complete"] else 0)} if state else {}
        err = None
        if r.get("captcha"):
            err = "captcha"
        elif " ".join((r.get("q") or "").split()) != " ".join(p["q"].split()):
            err = "prompt mismatch"
        elif state == "no_ai_overview":
            out.append({**row(engine, p, "", brand, {"complete": False}, model="ui"), **extra})
            continue
        elif not r["complete"] or not (r.get("text") or "").strip():
            err = "incomplete capture: no answer" + (f" ({r['reason']})" if r.get("reason") else "")
        if err:
            if extra:   # a rejected Google row is incomplete before summarize: never in the denominator, never no_ai_overview
                extra = {"surface_state": "incomplete", "n_shown": 0}
            out.append({**row(engine, p, "", brand, {"complete": False}, error=err, model="ui"), **extra})
            continue
        out.append({**row(engine, p, r["text"], brand, {"complete": True, "source_links": len(r["links"])}, links=r["links"], model="ui"), **extra})
    return out


def summarize(rows):
    """Per engine: counts over branded, category and all prompts.

    A row with a `surface_state` other than `answer` is not in `n` (the denominator): `no_ai_overview` and `incomplete`
    are counted apart. `n_shown` is the citations shown across the scored rows."""
    summary = {}
    for e in sorted({r["engine"] for r in rows}):
        rs = [r for r in rows if r["engine"] == e]
        d = {}
        for label, sub in (("all", rs), ("branded", [r for r in rs if r["type"] == "branded"]), ("category", [r for r in rs if r["type"] == "category"])):
            scored = [r for r in sub if r.get("surface_state", "answer") == "answer"]
            n = len(scored)
            d[label] = {"n": n, "visible": sum(r["visible"] for r in scored), "brand_mention": sum(r["brand_mention"] for r in scored),
                        "citation": sum(r["citation"] for r in scored), "denial": sum(r["denial"] for r in scored),
                        "general_disclaimer": sum(r.get("general_disclaimer", False) for r in scored),
                        "errors": sum(1 for r in sub if r.get("error")),
                        "no_ai_overview": sum(1 for r in sub if r.get("surface_state") == "no_ai_overview"),
                        "incomplete": sum(1 for r in sub if r.get("surface_state") == "incomplete"),
                        "n_shown": sum(r.get("n_shown", 0) for r in scored)}
        d["competitors"] = {}
        for r in rs:
            for c in r["competitors"]:
                d["competitors"][c] = d["competitors"].get(c, 0) + 1
        summary[e] = d
    return summary


def save(path, rows, brand, extra=None):
    with open(path, "w") as f:
        json.dump({"date": time.strftime("%Y-%m-%d"), "brand": brand.name, "domain": brand.domain,
                   "lanes": {l: engines.LANES[l] for l in {r["engine"] for r in rows} if l in engines.LANES},
                   "summary": summarize(rows), **(extra or {}), "results": rows}, f, indent=1)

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
    capture, or a capture whose question differs from the configured prompt for that id."""
    out = []
    for r in rows:
        p = prompts_by_id[r["id"]]
        err = None
        if r.get("captcha"):
            err = "captcha"
        elif not r["complete"] or not (r.get("text") or "").strip():
            err = "incomplete capture: no answer"
        elif " ".join((r.get("q") or "").split()) != " ".join(p["q"].split()):
            err = "prompt mismatch"
        if err:
            out.append(row(engine, p, "", brand, {"complete": False}, error=err, model="ui"))
            continue
        out.append(row(engine, p, r["text"], brand, {"complete": True, "source_links": len(r["links"])}, links=r["links"], model="ui"))
    return out


def summarize(rows):
    """Per engine: counts over branded, category and all prompts."""
    summary = {}
    for e in sorted({r["engine"] for r in rows}):
        rs = [r for r in rows if r["engine"] == e]
        d = {}
        for label, sub in (("all", rs), ("branded", [r for r in rs if r["type"] == "branded"]), ("category", [r for r in rs if r["type"] == "category"])):
            n = len(sub)
            d[label] = {"n": n, "visible": sum(r["visible"] for r in sub), "brand_mention": sum(r["brand_mention"] for r in sub),
                        "citation": sum(r["citation"] for r in sub), "denial": sum(r["denial"] for r in sub),
                        "general_disclaimer": sum(r.get("general_disclaimer", False) for r in sub),
                        "errors": sum(1 for r in sub if r.get("error"))}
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

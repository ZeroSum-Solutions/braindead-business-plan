"""AEO tracker: observation rows, baseline replay and the live run (SPEC 3.4 P7).

Rules this module keeps:
  * Mention, denial, link, position and source surface are separate fields (never one score).
  * A missing engine stays missing: its rows carry status "missing" and null fields, and its summary
    reports `observed: 0`, never 0/16. An engine that errored is "error", also not a zero.
  * The 2026-11-19 baseline is replayed from its raw captures with the strict scorer. The replay must
    reproduce its own denominators exactly; the live tracker run is a separate observation.
"""
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path

from . import zsaeo

# What the corrected baseline claims (research/07-aeo-baseline/baseline-2026-11-19.md).
EXPECTED = {
    "google_ai_mode": {"category_visible": (5, 16), "all_citation": (9, 20)},
    "perplexity": {"category_visible": (0, 16), "all_citation": (2, 20)},
}
LIVE_ENGINES = ("chatgpt", "claude", "gemini", "google_ai_mode")   # SPEC 3.4 P7; claude_web, perplexity are baseline extras
FIELDS_UNAVAILABLE = ("mention", "denial", "link", "position", "source_surface", "owned_citation")


def _iso(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def position_of(text: str, brand, zs) -> int | None:
    """1-based order of the brand among the known names in the answer (brand and competitors), by first
    mention. None when the brand is not mentioned. Competitors are the configured list only."""
    m = brand.strong.search(text or "")
    if not m:
        return None
    first = {n: rx.search(text).start() for n, rx in brand.competitor_patterns().items() if rx.search(text)}
    return 1 + sum(1 for s in first.values() if s < m.start())


def source_surface(text: str, links: list[str], brand, zs) -> tuple[str | None, bool | None, bool]:
    """(surface, owned_in_source_list, link_anywhere). surface is where an owned URL shows up."""
    c = zs.citation
    in_text = any(c.host_matches(c.hostname_of(u), brand.domain) for u in c.extract_urls(text or ""))
    in_links = any(c.host_matches(c.hostname_of(u), brand.domain) for u in (links or []))
    surface = "both" if in_text and in_links else "answer_text" if in_text else "source_panel" if in_links else None
    return surface, (in_links if links is not None else None), in_text or in_links


def observation(engine: str, prompt_id: int, scored: dict | None, *, status: str, observed_at: datetime,
                raw_path: str | None, kind: str, text: str = "", links: list[str] | None = None,
                brand=None, zs=None, error: str | None = None, extra: dict | None = None) -> dict:
    """One aeo_checks row (schema 3.5). `scored` is a zs_aeo score_answer dict, or None when not observed."""
    row: dict = {"prompt_id": str(prompt_id), "engine": engine, "observed_at": _iso(observed_at), "status": status,
                 "raw_path": raw_path, "source_url": f"file:{raw_path}" if raw_path else f"engine:{engine}",
                 "rights_note": "Own research capture of public AI answers; only scored flags are stored"}
    d: dict = {"kind": kind}
    if status == "ok" and scored is not None:
        surface, owned_src, link_any = source_surface(text, links, brand, zs)
        row.update(mention=bool(scored["brand_mention"]), denial=bool(scored["denial"]), link=bool(link_any),
                   position=position_of(text, brand, zs), source_surface=surface,
                   owned_citation=owned_src if links else None)
        d.update(visible=bool(scored["visible"]), citation=bool(scored["citation"]),
                 competitors=scored["competitors"], cited_urls=scored["cited_urls"],
                 lookalike_hosts=scored["lookalike_hosts"], email_only=bool(scored["email_only"]),
                 answer_chars=len(text or ""))
    else:
        if error:
            d["error"] = error[:300]
    d.update(extra or {})
    row["data"] = d
    return row


def missing_rows(engine: str, prompts: dict[int, dict], observed_at: datetime, reason: str, kind: str) -> list[dict]:
    return [observation(engine, pid, None, status="missing", observed_at=observed_at, raw_path=None, kind=kind,
                        error=reason) for pid in sorted(prompts)]


# ---- baseline replay ---------------------------------------------------------------------------
def replay_baseline() -> dict:
    """Re-score the raw UI captures of 2026-11-19 with the strict scorer. Returns summary and rows."""
    zs = zsaeo.load()
    brand = zsaeo.brand(zs)
    prompts = zsaeo.prompts()
    at = datetime(2026, 11, 19, 12, 0, tzinfo=timezone.utc)
    scored_rows: list[dict] = []
    observations: list[dict] = []
    for engine in zsaeo.UI_ENGINES:
        f, raw = zsaeo.raw_ui(engine)
        ui = zs.uiimport.load_ui_rows(engine, raw)
        rows = zs.track.ui_rows(engine, ui, prompts, brand)
        scored_rows += rows
        rel = _rel(f)
        for r, u in zip(rows, ui):
            ok = not r.get("error")
            observations.append(observation(engine, r["id"], r if ok else None, status="ok" if ok else "error",
                                            observed_at=at, raw_path=rel, kind="baseline_replay", text=r["text"],
                                            links=list(u["links"]), brand=brand, zs=zs, error=r.get("error")))
    summ = zs.track.summarize(scored_rows)
    return {"summary": summ, "rows": scored_rows, "observations": observations, "checks": check_expected(summ)}


def _rel(p: Path) -> str:
    from _lib import paths
    return paths.rel_to_root(p)


def check_expected(summary: dict) -> list[dict]:
    """One entry per claimed denominator: observed vs expected, pass or fail. An engine absent from the
    summary fails (it is missing, not zero)."""
    out = []
    for eng, exp in EXPECTED.items():
        s = summary.get(eng)
        if s is None:
            for k, (x, n) in exp.items():
                out.append({"engine": eng, "metric": k, "expected": f"{x}/{n}", "observed": "missing", "pass": False})
            continue
        got = {"category_visible": (s["category"]["visible"], s["category"]["n"]),
               "all_citation": (s["all"]["citation"], s["all"]["n"])}
        for k, want in exp.items():
            out.append({"engine": eng, "metric": k, "expected": f"{want[0]}/{want[1]}",
                        "observed": f"{got[k][0]}/{got[k][1]}", "pass": got[k] == want})
    return out


# ---- summaries that keep missing missing -------------------------------------------------------
def summarize_observations(observations: list[dict], engines: list[str]) -> dict:
    """Per requested engine: status counts and, only when something was observed, ratios over observed rows."""
    out: dict = {}
    for eng in engines:
        rows = [o for o in observations if o["engine"] == eng]
        st = {s: sum(1 for o in rows if o["status"] == s) for s in ("ok", "missing", "error")}
        d: dict = {"status_counts": st}
        ok = [o for o in rows if o["status"] == "ok"]
        if not ok:
            d.update(state="missing" if st["missing"] or not rows else "error", observed=0, visible=None,
                     citation=None, note="not observed in this run; this is not a score of 0")
        else:
            cat = [o for o in ok if _is_category(o)]
            d.update(state="observed", observed=len(ok),
                     mentioned=sum(1 for o in ok if o["mention"]),
                     visible=sum(1 for o in ok if o["data"].get("visible")),
                     linked=sum(1 for o in ok if o["link"]), denial=sum(1 for o in ok if o["denial"]),
                     citation=sum(1 for o in ok if o["data"].get("citation")),
                     category_visible=f"{sum(1 for o in cat if o['data'].get('visible'))}/{len(cat)}",
                     not_observed=st["missing"] + st["error"])
        out[eng] = d
    return out


def _is_category(o: dict) -> bool:
    return 5 <= int(o["prompt_id"]) <= 20     # prompts 1-4 are branded (research/07-aeo-baseline/prompts.json)


# ---- live run ----------------------------------------------------------------------------------
LANE_HOSTS = {"chatgpt": ("codex-cli-oauth", "gpt-6.1-sol"), "claude": ("claude-cli-oauth", "claude-sonnet-5-5"),
              "claude_web": ("claude-cli-oauth", "claude-sonnet-5-5"), "gemini": ("127.0.0.1:11458", "gemini-3.8-flash")}


def import_capture(path: Path, prompts: dict) -> dict:
    """Read a browser capture and reconcile it with the requested prompt ids.

    Exactly one non-blank answer per requested prompt id is observed. A duplicate id, a blank answer
    or an omitted prompt is never scored as an observed 0 or 1: it becomes a missing row, with the
    reason. Ids that were not requested are ignored and listed."""
    import json as _json
    doc = _json.loads(path.read_text(encoding="utf-8"))
    results = doc["results"] if isinstance(doc, dict) else doc
    by_id: dict[int, list[dict]] = {}
    extra: list[int] = []
    for r in results:
        try:
            pid = int(r["id"])
        except (KeyError, TypeError, ValueError):
            continue
        if pid not in prompts:
            extra.append(pid)
            continue
        by_id.setdefault(pid, []).append(r)
    answers: list[dict] = []
    missing: dict[int, str] = {}
    for pid in sorted(prompts):
        rows = by_id.get(pid, [])
        if not rows:
            missing[pid] = f"capture {path.name} has no answer for prompt {pid}"
        elif len(rows) > 1:
            missing[pid] = f"capture {path.name} has {len(rows)} answers for prompt {pid}; not scored"
        elif not str(rows[0].get("text") or rows[0].get("answer") or "").strip():
            missing[pid] = f"capture {path.name} has a blank answer for prompt {pid}; not scored"
        else:
            r = dict(rows[0])
            r["id"] = pid
            answers.append(r)
    return {"answers": answers, "missing": missing, "ignored_ids": sorted(set(extra))}


def run_live(engines: list[str], *, now: datetime, ui_files: dict[str, Path] | None = None,
             prompt_ids: list[int] | None = None, workers: int = 4, runner_for: dict | None = None,
             log=print, handle=None, rehearsal: bool = False, store=None) -> list[dict]:
    """Observe `engines` on the prompts. A lane that cannot run, or a UI engine with no capture, is
    recorded as missing for every prompt. Returns observation rows."""
    from _lib import models
    zs = zsaeo.load()
    brand = zsaeo.brand(zs)
    allp = zsaeo.prompts()
    prompts = {i: allp[i] for i in (prompt_ids or sorted(allp))}
    ui_files = ui_files or {}
    obs: list[dict] = []
    for eng in engines:
        if eng in zsaeo.UI_ENGINES or eng == "google_ai_mode":
            f = ui_files.get(eng)
            if f is None:
                log(f"{eng}: no capture file given; recording missing for {len(prompts)} prompts")
                obs += missing_rows(eng, prompts, now, f"{eng} needs a browser capture (--ui {eng}=FILE); none supplied",
                                    "track")
                continue
            capture = import_capture(Path(f), prompts)
            raw = capture["answers"]
            for pid in capture["missing"]:
                obs += missing_rows(eng, {pid: prompts[pid]}, now, capture["missing"][pid], "track")
            if not raw:
                continue
            ui = zs.uiimport.load_ui_rows(eng, raw)
            rows = zs.track.ui_rows(eng, ui, prompts, brand)
            for r, u in zip(rows, ui):
                ok = not r.get("error")
                obs.append(observation(eng, r["id"], r if ok else None, status="ok" if ok else "error", observed_at=now,
                                       raw_path=_rel(Path(f)), kind="track", text=r["text"], links=list(u["links"]),
                                       brand=brand, zs=zs, error=r.get("error")))
            continue
        if eng not in LANE_HOSTS:
            obs += missing_rows(eng, prompts, now, f"unknown engine {eng}", "track")
            continue
        host, model = LANE_HOSTS[eng]
        plist = [prompts[i] for i in sorted(prompts)]
        log(f"{eng}: running {len(plist)} prompts ({model})")
        rows = zs.track.run_lanes(plist, brand, [eng], workers=workers, runner_for=runner_for)
        n_ok = 0
        for r in rows:
            ok = not r.get("error") and bool((r.get("text") or "").strip())
            n_ok += ok
            obs.append(observation(eng, r["id"], r if ok else None, status="ok" if ok else "error", observed_at=now,
                                   raw_path=None, kind="track", text=r.get("text") or "",
                                   links=r.get("source_links") or None, brand=brand, zs=zs, error=r.get("error"),
                                   extra={"model": model, "secs": r.get("secs")}))
        try:
            models.record_external_call(host=host, model=model, pipeline="aeo", step=f"track-{eng}",
                                        prompt=f"{eng} x {len(plist)} prompts", ok=n_ok > 0,
                                        error=None if n_ok else "no answer observed", rehearsal=rehearsal,
                                        store=store, handle=handle)
        except Exception as exc:                      # a logging failure must not hide the observation
            log(f"warning: could not log {eng} model call: {exc}")
    return obs


def write_rows(observations: list[dict], *, run_id: str, rehearsal: bool = False, store=None) -> dict:
    """Append observations to aeo_checks. The key makes a re-run write nothing new."""
    from _lib.data import default_store
    store = store or default_store()
    written = skipped = 0
    for o in observations:
        key = f"aeo:{o['data'].get('kind')}:{o['engine']}:{o['prompt_id']}:{o['observed_at']}"
        if o["data"].get("kind") == "track":
            key += f":{run_id}"
        res = store.append("aeo_checks", dict(o), rehearsal=rehearsal, idempotency_key=key)
        written += 1 if res.written else 0
        skipped += 0 if res.written else 1
    return {"written": written, "already_present": skipped}


def is_unique_per_run(rows: list[dict]) -> bool:
    keys = {(r["engine"], r["prompt_id"]) for r in rows}
    return len(keys) == len(rows)


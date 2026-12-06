"""AEO tracker: observation rows, baseline replay and the live run (SPEC 3.4 P7).

Rules this module keeps:
  * Mention, denial, link, position and source surface are separate fields (never one score).
  * A missing engine stays missing: its rows carry status "missing" and null fields, and its summary
    reports `observed: 0`, never 0/16. An engine that errored is "error", also not a zero.
  * The 2026-11-19 baseline is replayed from its raw captures with the strict scorer. The replay must
    reproduce its own denominators exactly; the live tracker run is a separate observation.
"""
from __future__ import annotations

import contextlib
import importlib
import json
import re
import sys
import tempfile
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from . import zsaeo

# What the corrected baseline claims (research/07-aeo-baseline/baseline-2026-11-19.md).
EXPECTED = {
    "google_ai_mode": {"category_visible": (5, 16), "all_citation": (9, 20)},
    "perplexity": {"category_visible": (0, 16), "all_citation": (1, 20)},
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
                brand=None, zs=None, error: str | None = None, extra: dict | None = None,
                source_url: str | None = None) -> dict:
    """One aeo_checks row (schema 3.5). `scored` is a zs_aeo score_answer dict, or None when not observed.
    `source_url` overrides the default (`file:<raw_path>`), e.g. with an evidence:// URI."""
    row: dict = {"prompt_id": str(prompt_id), "engine": engine, "observed_at": _iso(observed_at), "status": status,
                 "raw_path": raw_path,
                 "source_url": source_url or (f"file:{raw_path}" if raw_path else f"engine:{engine}"),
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
              "claude_web": ("claude-cli-oauth", "claude-sonnet-5-5"), "gemini": ("agy-cli", "gemini-3.8-flash-high")}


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
             log=print, handle=None, rehearsal: bool = False, store=None, google_queue: bool = False,
             evidence_root: Path | None = None) -> list[dict]:
    """Observe `engines` on the prompts. A lane that cannot run, or a UI engine with no capture, is
    recorded as missing for every prompt. Returns observation rows.

    With `google_queue`, google_ai_mode is not captured here: the newest sealed own-site run in the evidence
    store (`evidence_root`, default the configured root) is imported instead. Nothing waits for a drain."""
    from _lib import models
    zs = zsaeo.load()
    brand = zsaeo.brand(zs)
    allp = zsaeo.prompts()
    prompts = {i: allp[i] for i in (prompt_ids or sorted(allp))}
    ui_files = ui_files or {}
    obs: list[dict] = []
    for eng in engines:
        if eng == OWN_SITE_SURFACE and google_queue:
            rows, info = google_queue_rows(prompts, now=now, brand=brand, zs=zs, root=evidence_root)
            n_ok = sum(1 for r in rows if r["status"] == "ok")
            log(f"{eng}: {info['note']}; {n_ok} observed, {len(rows) - n_ok} missing")
            obs += rows
            continue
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
    """Append observations to aeo_checks. The key makes a re-run write nothing new. A row imported from an
    evidence run (`data.source_run`) is keyed by that run, so importing the same run again writes nothing."""
    from _lib.data import default_store
    store = store or default_store()
    written = skipped = 0
    for o in observations:
        key = f"aeo:{o['data'].get('kind')}:{o['engine']}:{o['prompt_id']}:{o['observed_at']}"
        if o["data"].get("source_run"):
            key += f":{o['data']['source_run']}"
        elif o["data"].get("kind") == "track":
            key += f":{run_id}"
        res = store.append("aeo_checks", dict(o), rehearsal=rehearsal, idempotency_key=key)
        written += 1 if res.written else 0
        skipped += 0 if res.written else 1
    return {"written": written, "already_present": skipped}


def is_unique_per_run(rows: list[dict]) -> bool:
    keys = {(r["engine"], r["prompt_id"]) for r in rows}
    return len(keys) == len(rows)



# ---- own site through the zs_aeo queue (ZAB-164) -------------------------------------------------
# The weekly job enqueues one own_site job (20 prompts, Google AI Mode only) when the gate file allows it, and
# `track --google-queue` imports the newest sealed own-site run from the evidence store. Nothing here waits for
# the queue to drain, and nothing here creates the gate file: only the operator turns the queue on.
OWN_SITE_CLIENT = "zerosumsolutions"
OWN_SITE_SURFACE = "google_ai_mode"
OWN_SITE_GATE = ("config", "own-site-queue.json")
OWN_SITE_WINDOW = timedelta(days=7)
OWN_SITE_RAW = f"{OWN_SITE_SURFACE}-run1.json"
GRANTS_PER_QUERY = 2
EVIDENCE_URI = "evidence://aeo/"
_DATE_RX = re.compile(r"\d{4}-\d{2}-\d{2}")
_CAPTURED_RX = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z")
_REFUSAL_RX = re.compile(r"^job \S+ (is already open for|already covers) ")


@contextlib.contextmanager
def _no_bytecode():
    """zs_aeo loads google_capture.py at call time; keep bytecode out of tools/aeo, as zsaeo.load() does."""
    old = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        yield
    finally:
        sys.dont_write_bytecode = old


def _zs_module(name: str):
    zsaeo.load()                                   # puts tools/aeo on sys.path
    with _no_bytecode():
        return importlib.import_module(f"zs_aeo.{name}")


def strict_date(s) -> date | None:
    """A YYYY-MM-DD string as a date, else None."""
    if not isinstance(s, str) or not _DATE_RX.fullmatch(s):
        return None
    try:
        return date.fromisoformat(s)
    except ValueError:
        return None


def studio_today() -> date:
    """Today on the Studio clock (the queue's and the budget's clock)."""
    return datetime.now(_zs_module("queue").STUDIO_TZ).date()


def evidence_root() -> Path:
    """The configured evidence root (ZS_AEO_EVIDENCE or the default). Raises EvidenceError for a refused root."""
    return _zs_module("evidence").root()


def _scrub(msg: str, *paths) -> str:
    """Keep store and home paths out of printed and recorded text."""
    out = str(msg)
    for p, label in [(str(x), "<evidence root>") for x in paths if x] + [(str(Path.home()), "~")]:
        out = out.replace(p, label)
    return out


def _no_duplicate_keys(pairs):
    """json object hook: a key that appears twice is a malformed gate file (the last value would otherwise win)."""
    keys = [k for k, _ in pairs]
    if len(keys) != len(set(keys)):
        raise ValueError("duplicate key")
    return dict(pairs)


def own_site_gate(root, today: date) -> tuple[bool, str]:
    """(on, reason) from <evidence root>/config/own-site-queue.json, shape {"enabled": true, "not_before": "YYYY-MM-DD"}.
    Fails closed: a missing, linked, unreadable or malformed file, enabled not exactly true, a missing or bad
    not_before, or a day before not_before all mean off. Reads only; never creates the file."""
    rel = "/".join(OWN_SITE_GATE)
    f = Path(root).joinpath(*OWN_SITE_GATE)
    try:
        if f.parent.is_symlink() or f.is_symlink():
            return False, f"{rel} is a symlink"
        if not f.exists():
            return False, f"{rel} is absent"
        if not f.is_file():
            return False, f"{rel} is not a regular file"
        doc = json.loads(f.read_text(encoding="utf-8"), object_pairs_hook=_no_duplicate_keys)
    except (OSError, UnicodeDecodeError, ValueError):
        return False, f"{rel} is not readable JSON"
    if not isinstance(doc, dict):
        return False, f"{rel} is not a JSON object"
    if doc.get("enabled") is not True:
        return False, f"{rel} does not set enabled to true"
    nb = strict_date(doc.get("not_before"))
    if nb is None:
        return False, f"{rel} has no valid not_before (YYYY-MM-DD)"
    if today < nb:
        return False, f"today {today} is before not_before {nb}"
    return True, f"{rel} enabled, not_before {nb}"


def own_site_spec() -> dict:
    """The own-site job spec: the 20 tracked prompts on Google AI Mode only. No cell: the queue gives own_site a
    maker cell named after the client."""
    prompts = zsaeo.prompts()
    if sorted(prompts) != list(range(1, 21)):
        raise ValueError(f"expected prompt ids 1-20, found {len(prompts)} prompts")
    return {"prompts": [{"id": pid, "type": p["type"], "q": p["q"], "subject": None} for pid, p in sorted(prompts.items())],
            "surfaces": [OWN_SITE_SURFACE]}


def _open_own_site_job(root, queue) -> dict | None:
    """The open own_site job for the client, read without creating anything: a store with no queue file (or no
    lock file yet) has no job, and is not touched. Raises QueueError for a corrupt queue."""
    qdir = Path(root) / "queue"
    if qdir.is_symlink() or not (qdir / "jobs.jsonl").is_file() or not (qdir / ".lock").is_file():
        return None
    for j in queue.load(root).values():
        if (j.get("priority") == "own_site" and j.get("client") == OWN_SITE_CLIENT
                and j.get("status") in ("queued", "started", "blocked")):
            return j
    return None


def own_site_enqueue(root, *, today: date, dry_run: bool = False, queue_add=None, log=print) -> int:
    """Put one own_site job into the zs_aeo queue when the gate is on. Exit code: 0 queued, skipped, gate off or
    dry run; 1 for any other queue or store error. `queue_add` replaces queue.add_job (same call) in tests."""
    on, reason = own_site_gate(root, today)
    if not on and not dry_run:
        log(f"own-site queue off: {reason}")
        return 0
    queue, ev = _zs_module("queue"), _zs_module("evidence")
    try:
        spec = own_site_spec()
        with _no_bytecode():
            norm = queue.validate_spec(spec, "own_site", OWN_SITE_CLIENT, label="own-site spec")
    except (queue.QueueError, ValueError, OSError) as e:
        log(f"error: {_scrub(e, root)}")
        return 1
    queries = len(norm["prompts"]) * len(norm["surfaces"])
    action = (f"priority own_site, client {OWN_SITE_CLIENT}, {len(norm['prompts'])} prompts, "
              f"surfaces {','.join(norm['surfaces'])}, queries {queries}, grants {queries * GRANTS_PER_QUERY} "
              f"({GRANTS_PER_QUERY} per query), due {today.isoformat()}, runs 1")
    if dry_run:
        log(f"own-site queue {'on' if on else 'off'}: {reason}")
        log(f"would add: {action}")
        try:
            j = _open_own_site_job(root, queue)
            log(f"open own-site job: {j['job_id']} ({j['status']})" if j else "open own-site job: none")
        except queue.QueueError as e:
            log(f"open own-site job: unknown ({_scrub(e, root)})")
        log("dry run: nothing written")
        return 0
    add = queue_add or queue.add_job
    try:
        with tempfile.TemporaryDirectory(prefix="zs-own-site-") as td:
            spec_path = Path(td) / "own-site-spec.json"
            spec_path.write_text(json.dumps(spec, indent=1) + "\n", encoding="utf-8")
            with _no_bytecode():
                jid = add(root, "own_site", client=OWN_SITE_CLIENT, spec_path=str(spec_path),
                          due=today.isoformat(), runs=1)
    except queue.QueueError as e:
        msg = _scrub(e, root)
        if _REFUSAL_RX.match(msg):
            log(f"skipped: {msg}")
            return 0
        log(f"error: {msg}")
        return 1
    except (ev.EvidenceError, OSError) as e:
        log(f"error: {_scrub(e, root)}")
        return 1
    log(f"queued own-site job {jid}: {action}")
    return 0


def _captured_at(row) -> datetime | None:
    s = row.get("captured_at") if isinstance(row, dict) else None
    if not isinstance(s, str) or not _CAPTURED_RX.fullmatch(s):
        return None
    try:
        return datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    except ValueError:
        return None


def _real_dirs(d: Path):
    """Sub-folders of d, never through a symlink."""
    if d.is_symlink() or not d.is_dir():
        return []
    return sorted(c for c in d.iterdir() if c.is_dir() and not c.is_symlink())


def _read_own_site_raw(run_dir: Path) -> tuple[dict, datetime] | None:
    """(raw doc, latest row captured_at) when the run holds a usable own-site Google capture, else None."""
    f = run_dir / "raw" / OWN_SITE_RAW
    if (run_dir / "raw").is_symlink() or f.is_symlink() or not f.is_file():
        return None
    try:
        doc = json.loads(f.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, ValueError):
        return None
    if not isinstance(doc, dict) or not isinstance(doc.get("results"), list):
        return None
    if doc.get("engine") not in (None, OWN_SITE_SURFACE):
        return None
    times = [t for t in (_captured_at(r) for r in doc["results"]) if t]
    return (doc, max(times)) if times else None


def _job_id(run_dir: Path) -> tuple[bool, str | None]:
    """(usable, job id) from out/job-run1.json. A job file that is unreadable or names another priority makes the
    run unusable; no job file means a usable run with no job id."""
    f = run_dir / "out" / "job-run1.json"
    if not f.exists() and not f.is_symlink():
        return True, None
    try:
        if f.is_symlink():
            return False, None
        job = json.loads(f.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, ValueError):
        return False, None
    if not isinstance(job, dict) or job.get("priority", "own_site") != "own_site":
        return False, None
    jid = job.get("job_id")
    return True, (re.sub(r"-r1$", "", jid) if isinstance(jid, str) else None)


def find_own_site_run(root: Path, now: datetime) -> dict | None:
    """The newest sealed, intact own-site Google run whose latest row was captured within the 7 days before
    `now`: {"dir", "raw", "at", "job_id"}. Runs are ranked by their rows' captured_at, not by folder name."""
    ev = _zs_module("evidence")
    base = Path(root) / "clients" / OWN_SITE_CLIENT / "runs"
    if any(p.is_symlink() for p in (Path(root) / "clients", base.parent, base)):
        return None
    cands = []
    for day in _real_dirs(base):
        if not _DATE_RX.fullmatch(day.name):
            continue
        for run_dir in _real_dirs(day):
            got = _read_own_site_raw(run_dir)
            if got and now - OWN_SITE_WINDOW <= got[1] <= now:
                cands.append((got[1], run_dir))
    for _, run_dir in sorted(cands, key=lambda c: (c[0], str(c[1])), reverse=True):
        if ev.verify(run_dir, base=root) != []:
            continue
        usable, jid = _job_id(run_dir)
        got = _read_own_site_raw(run_dir)              # read again after the hash check
        if usable and got and now - OWN_SITE_WINDOW <= got[1] <= now:
            return {"dir": run_dir, "raw": got[0], "at": got[1], "job_id": jid}
    return None


def google_queue_rows(prompts: dict[int, dict], *, now: datetime, brand, zs, root: Path | None = None
                      ) -> tuple[list[dict], dict]:
    """Observations for google_ai_mode from the newest sealed own-site run, and {"note", "source_run", "job_id"}.
    A prompt that was not observed as an answer is missing with its reason, never a scored 0. `observed_at` is
    the row's own captured_at. Any failure gives missing rows for every prompt, never an exception."""
    eng = OWN_SITE_SURFACE
    root_p = None
    try:
        root_p = Path(root) if root is not None else evidence_root()
        run = find_own_site_run(root_p, now)
        if run is None:
            reason = (f"no sealed own-site Google run in the 7 days before "
                      f"{now.astimezone(timezone.utc).date().isoformat()}")
            try:
                j = _open_own_site_job(root_p, _zs_module("queue"))
                if j:
                    reason += f"; open queue job {j['job_id']} ({j['status']})"
            except Exception:                          # queue state is a hint only
                pass
            return missing_rows(eng, prompts, now, reason, "track"), {"note": reason, "source_run": None, "job_id": None}
        return _score_own_site_run(run, root_p, prompts, brand, zs)
    except Exception as e:                             # one boundary: the weekly run still records the gap
        reason = f"own-site Google import failed: {type(e).__name__}: {_scrub(e, root_p)}"[:300]
        return missing_rows(eng, prompts, now, reason, "track"), {"note": reason, "source_run": None, "job_id": None}


def _score_own_site_run(run: dict, root: Path, prompts: dict[int, dict], brand, zs) -> tuple[list[dict], dict]:
    eng = OWN_SITE_SURFACE
    run_dir, raw = run["dir"], run["raw"]
    source_run = EVIDENCE_URI + run_dir.relative_to(root).as_posix()
    raw_uri = EVIDENCE_URI + (run_dir / "raw" / OWN_SITE_RAW).relative_to(root).as_posix()
    capture = raw.get("capture") if isinstance(raw.get("capture"), dict) else {}
    cell = capture.get("cell")                         # None (absent) makes every row incomplete: never guessed
    extra = {"source_run": source_run, "job_id": run["job_id"]}
    by_id: dict[int, list[dict]] = {}
    for r in raw["results"]:
        try:
            if isinstance(r.get("id"), bool):
                raise TypeError
            pid = int(r["id"])
        except (AttributeError, KeyError, TypeError, ValueError):
            continue
        if pid in prompts:
            by_id.setdefault(pid, []).append(r)

    def missing(pid: int, at: datetime, reason: str) -> dict:
        return observation(eng, pid, None, status="missing", observed_at=at, raw_path=raw_uri, source_url=raw_uri,
                           kind="track", error=_scrub(reason, root), extra=extra)

    obs = []
    for pid in sorted(prompts):
        rows = by_id.get(pid, [])
        if not rows:
            obs.append(missing(pid, run["at"], f"run has no row for prompt {pid}"))
            continue
        if len(rows) > 1:
            obs.append(missing(pid, run["at"], f"run has {len(rows)} rows for prompt {pid}; not scored"))
            continue
        row = dict(rows[0], id=pid)
        at = _captured_at(row)
        if at is None:
            obs.append(missing(pid, run["at"], f"row for prompt {pid} has no valid captured_at"))
            continue
        if "state" not in row:
            obs.append(missing(pid, at, f"row for prompt {pid} has no capture state"))
            continue
        try:
            with _no_bytecode():
                u = zs.uiimport.load_ui_rows(eng, [row], base=str(run_dir), cell=cell)[0]
            s = zs.track.ui_rows(eng, [u], prompts, brand)[0]
        except Exception as e:
            obs.append(missing(pid, at, f"google row for prompt {pid} could not be scored: {type(e).__name__}"))
            continue
        state = u.get("surface_state")
        if state != "answer":
            obs.append(missing(pid, at, f"google {state}: {u.get('reason') or ''}"))
        elif s.get("error"):
            obs.append(missing(pid, at, f"google incomplete: {s['error']}"))
        else:
            obs.append(observation(eng, pid, s, status="ok", observed_at=at, raw_path=raw_uri, source_url=raw_uri,
                                   kind="track", text=s["text"], links=list(u["links"]), brand=brand, zs=zs,
                                   extra=extra))
    note = f"imported {source_run}" + (f" (job {run['job_id']})" if run["job_id"] else "")
    return obs, {"note": note, "source_run": source_run, "job_id": run["job_id"]}

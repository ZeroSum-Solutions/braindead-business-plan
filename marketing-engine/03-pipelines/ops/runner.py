"""Run one scheduled job: pick the slot, skip what is done, run the steps, record rows, alert on failure.

Rules (SPEC 3.6)
  * Idempotent: the slot is finished once its watermark is saved; a repeat trigger exits 0 and does nothing.
  * Catch-up once: after sleep, only the newest due slot runs; older ones are closed as `missed`.
  * Every real run writes `runs` rows (start and end) with the slot date; a failure also posts ONE line to
    #agent-alerts with the log path.
  * A quiet scan makes no model call: steps that need work are skipped when the quiet check finds none.
  * `--dry-run` writes rows (data.dry_run) and never touches the watermark; a repeat for the same slot
    exits 0 without writing more. `--force-fail` is a drill: it fails on purpose, posts the alert tagged
    `[drill]`, and never touches the watermark.
"""
from __future__ import annotations

import hashlib
import os
import json
import re
import shlex
import signal
import subprocess
import time
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Callable

from _lib import envsafe
from _lib.data import Store
from _lib.manifest import new_run_id
from _lib.secrets_scan import redact

from ops import alert as alert_mod
from ops import slots, state as st
from ops.jobs import Job, Step

MEDIA_EXT = {".mov", ".mp4", ".m4v", ".mkv", ".avi", ".mxf", ".wav", ".m4a", ".aac", ".mp3", ".aiff", ".aif"}
PARTIAL_SUFFIX = (".part", ".tmp", ".crdownload", ".download", ".partial")
LOG_CAP = 2_000_000


@dataclass
class Outcome:
    job: str
    action: str                   # ran | done | idle | expired | busy | quiet | dry_run | already_dry | drill | not_built
    status: str                   # ok | failed | skipped | idle
    slot: str | None = None
    exit_code: int = 0
    detail: dict = field(default_factory=dict)


# ---- quiet checks ----------------------------------------------------------------------------
def watch_listing(root: Path, job: Job, now: float | None = None) -> tuple[dict[str, dict], dict[str, dict]]:
    """(all files, files that are old enough to count) in the watched folder, keyed `name|size|mtime_ns`."""
    base = (root / (job.watch_path or "")).resolve()
    allf: dict[str, dict] = {}
    stable: dict[str, dict] = {}
    if not base.is_dir():
        return allf, stable
    now = now if now is not None else time.time()
    for p in sorted(base.rglob("*")):
        if not p.is_file() or p.name.startswith(".") or p.suffix.lower() not in MEDIA_EXT or p.name.endswith(PARTIAL_SUFFIX):
            continue
        s = p.stat()
        key = f"{p.relative_to(base).as_posix()}|{s.st_size}|{s.st_mtime_ns}"
        rec = {"path": p.relative_to(base).as_posix(), "size": s.st_size}
        allf[key] = rec
        if now - s.st_mtime >= job.settle_s:
            stable[key] = rec
    return allf, stable


def inbox_hash(root: Path) -> str:
    p = root / "data" / "inbox.txt"
    try:
        text = p.read_text(encoding="utf-8")
    except OSError:
        return "absent"
    lines = [ln.strip() for ln in text.splitlines() if ln.strip() and not ln.lstrip().startswith("#")]
    return "empty" if not lines else hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]


def calendar_days(root: Path) -> set[str]:
    try:
        doc = json.loads((root / "07-outputs" / "acceptance-01" / "calendar.json").read_text("utf-8"))
        return {str(r["date"]) for r in doc.get("rows", []) if isinstance(r, dict) and r.get("date")}
    except (OSError, ValueError):
        return set()


def quiet_check(root: Path, job: Job, state: dict, slot: str | None = None) -> tuple[bool, dict]:
    """True when there is no work for the steps that need it. Reads files only: never a model."""
    if job.quiet == "calendar_day":
        # a day with no row in the content calendar has nothing to brief: before the first day this is a quiet
        # run, not a failure (`plan brief` refuses a date outside the calendar)
        days = calendar_days(root)
        return str(slot) not in days, {"calendar_day": str(slot) in days, "calendar_rows": len(days)}
    if job.quiet == "inbox_unchanged":
        h = inbox_hash(root)
        quiet = h in ("absent", "empty") or h == state.get("inbox_hash")
        return quiet, {"inbox_hash": h}
    if job.quiet == "new_files":
        _, stable = watch_listing(root, job)
        new = [k for k in stable if k not in state.get("seen", {})]
        return not new, {"new_files": [stable[k]["path"] for k in new]}
    return False, {}


# ---- helpers ---------------------------------------------------------------------------------
def engine_cmd(root: Path) -> list[str]:
    override = os.environ.get("ZS_OPS_ENGINE_CMD")
    return shlex.split(override) if override else [str(root / "bin" / "engine")]


def pipeline_built(root: Path, pipeline: str) -> bool:
    return (root / "03-pipelines" / pipeline / "cli.py").is_file()


def model_call_count(store: Store) -> int:
    return sum(1 for r in store.read("runs", rehearsal=None) if r.get("event") == "model_call")


def _row(store: Store, job: Job, run_id: str, event: str, status: str, slot: str | None, started_at: str,
         *, data: dict | None = None, error: str | None = None, log_path: str | None = None,
         exit_code: int | None = None, duration_s: float | None = None, rehearsal: bool = False, key_extra: str = "") -> dict:
    row: dict = {"run_id": run_id, "pipeline": "ops", "step": job.name, "event": event, "status": status,
                 "started_at": started_at}
    if slot:
        row["slot_date"] = slot
    if data is not None:
        row["data"] = data
    if error:
        row["error"] = redact(error)[:500]
    if log_path:
        row["log_path"] = log_path
    if exit_code is not None:
        row["exit_code"] = exit_code
    if duration_s is not None:
        row["duration_s"] = round(duration_s, 3)
    if event == "end":
        row["finished_at"] = st.utc_iso()
    return store.append("runs", row, rehearsal=rehearsal, idempotency_key=f"{run_id}:{job.name}:{event}{key_extra}").row


def _expand(step: Step, slot: str, day: str | None = None) -> list[str]:
    out = [a.replace("{slot}", slot) for a in step.argv]
    return [a.replace("{day}", day) for a in out] if day is not None else out


DAY_FOLDER = re.compile(r"^day-(\d+)/")


def new_days(qinfo: dict) -> list[str]:
    """Footage days (`01`, `02` ...) that hold new files, from the quiet check's `new_files` list."""
    days = {f"{int(m.group(1)):02d}" for p in qinfo.get("new_files", []) if (m := DAY_FOLDER.match(str(p)))}
    return sorted(days)


def has_cut_version(root: Path, day: str) -> bool:
    """True when the day already has a finished cut version (v1, v2 ...). Another cut is a change request."""
    d = root / "07-outputs" / "acceptance-01" / f"day{day}"
    return any((v / "manifest.json").is_file() for v in d.glob("v[0-9]*"))


def _attempt_no(store: Store, job: Job, slot: str, *, dry: bool) -> int:
    n = 0
    for r in store.read("runs", rehearsal=None):
        if r.get("pipeline") == "ops" and r.get("step") == job.name and r.get("slot_date") == slot and r.get("event") == "start":
            if bool((r.get("data") or {}).get("dry_run")) == dry:
                n += 1
    return n + 1


def _has_dry_run(store: Store, job: Job, slot: str) -> bool:
    return any(r.get("pipeline") == "ops" and r.get("step") == job.name and r.get("slot_date") == slot
               and r.get("event") == "end" and r.get("status") == "ok" and (r.get("data") or {}).get("dry_run")
               for r in store.read("runs", rehearsal=None))


def _group_alive(pgid: int) -> bool:
    try:
        os.killpg(pgid, 0)
        return True
    except ProcessLookupError:
        return False
    except PermissionError:
        return True


def _terminate_group(pgid: int, proc: subprocess.Popen | None = None, grace: float = 3.0) -> None:
    """End every process of the child's group: TERM, a short grace, then KILL; reap the leader."""
    try:
        os.killpg(pgid, signal.SIGTERM)
    except ProcessLookupError:
        return
    end = time.monotonic() + grace
    while time.monotonic() < end:
        if proc is not None:
            proc.poll()
        if not _group_alive(pgid):
            return
        time.sleep(0.05)
    try:
        os.killpg(pgid, signal.SIGKILL)
    except ProcessLookupError:
        pass
    if proc is not None:
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            pass
    end = time.monotonic() + 5
    while time.monotonic() < end and _group_alive(pgid):
        time.sleep(0.05)


def _run_child(root: Path, job: Job, step: Step, slot: str, log_path: Path, extra_env: dict,
               timeout_s: float | None = None, day: str | None = None) -> tuple[int, str]:
    """Run one engine step in its own process group. On timeout, and after a normal exit, every process of
    the group is ended and reaped before this returns, so the job lock is never released over live work."""
    argv = [*engine_cmd(root), *_expand(step, slot, day)]
    env = envsafe.tool_env()
    env.update({"ZS_ENGINE_ROOT": str(root), "ZS_OPS_JOB": job.name, "ZS_OPS_SLOT": slot, **extra_env})
    limit = timeout_s if timeout_s is not None else min(step.timeout_s, job.timeout_s)
    t0 = time.monotonic()
    proc = None
    try:
        proc = subprocess.Popen(argv, cwd=str(root), env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, text=True, errors="replace", start_new_session=True)
        try:
            so, se = proc.communicate(timeout=limit)
            rc = proc.returncode
        except subprocess.TimeoutExpired:
            _terminate_group(proc.pid, proc)
            try:
                so, se = proc.communicate(timeout=10)
            except subprocess.TimeoutExpired:
                so, se = "", ""
            rc = 124
            so = f"timeout after {limit}s\n" + (so or "")
        out = (so or "") + (("\n[stderr]\n" + se) if se else "")
    except OSError as exc:
        rc, out = 127, f"{type(exc).__name__}: {exc}"
    finally:
        if proc is not None:
            _terminate_group(proc.pid, proc, grace=1.0)       # descendants that outlived the leader
    text = redact(out)[-LOG_CAP:]
    with open(log_path, "a", encoding="utf-8") as fh:
        fh.write(f"$ engine {' '.join(_expand(step, slot, day))}\n[exit {rc} in {time.monotonic() - t0:.1f}s]\n{text}\n")
    return rc, text


def _tail_reason(text: str) -> str:
    lines = [ln.strip() for ln in text.splitlines() if ln.strip() and not ln.startswith("[")]
    return lines[-1] if lines else "no output"


# ---- the run ---------------------------------------------------------------------------------
def run_job(job: Job, root: Path, *, now: datetime | None = None, dry_run: bool = False, drill: bool = False,
            slot: str | None = None, force: bool = False, store: Store | None = None,
            alert_fn: Callable[..., dict] | None = None, log: Callable[[str], None] = lambda m: None) -> Outcome:
    root = Path(root).resolve()
    now = now or datetime.now()
    store = store or Store(root)
    alert_fn = alert_fn or alert_mod.send
    with st.job_lock(root, job.name) as got:
        if not got:
            return Outcome(job.name, "busy", "skipped", detail={"reason": "another run of this job holds the lock"})
        state = st.load(root, job.name)
        if not dry_run and not drill:
            state = _reconcile(root, job, store, state)
        return _run_locked(job, root, now, state, store, dry_run, drill, slot, force, alert_fn, log)


def _reconcile(root: Path, job: Job, store: Store, state: dict) -> dict:
    """On every trigger, fold the durable completion rows into the state file. A crash between the `end` row
    and the state save, or a deleted state file, then loses nothing: the watermark, the watched-file `seen`
    keys and the inbox hash all come back from the runs table."""
    rebuilt = st.rebuild_from_runs(root, job.name, store)
    new = dict(state)
    changed = False
    rw, sw = rebuilt.get("watermark"), state.get("watermark")
    if job.kind != "watch" and rw and (sw is None or rw > sw):
        new["watermark"] = rw
        if rebuilt.get("inbox_hash"):
            new["inbox_hash"] = rebuilt["inbox_hash"]
        new["last_status"] = "reconciled"
        changed = True
    elif sw is None and rebuilt.get("inbox_hash") and not state.get("inbox_hash"):
        new["inbox_hash"] = rebuilt["inbox_hash"]
        changed = True
    seen = dict(state.get("seen") or {})
    missing = [k for k in rebuilt.get("seen", {}) if k not in seen]
    if missing:
        seen.update({k: True for k in missing})
        new["seen"] = seen
        changed = True
    if changed:
        st.save(root, job.name, new)
    return new


def _choose(job: Job, root: Path, now: datetime, state: dict, slot: str | None, manual: bool) -> tuple[dict, dict]:
    """(plan, extra info). `manual` (dry run, drill, --slot) skips the watermark comparison."""
    if job.kind == "watch":
        allf, stable = watch_listing(root, job)
        new = {k: v for k, v in stable.items() if k not in state.get("seen", {})}
        if slot:
            return {"action": "run", "slot": slot, "missed": []}, {"new_keys": list(new)}
        if not new:
            return {"action": "idle", "slot": None, "missed": []}, {}
        key = "drop-" + hashlib.sha256("\n".join(sorted(new)).encode()).hexdigest()[:12]
        return {"action": "run", "slot": key, "missed": []}, {"new_keys": list(new)}
    if slot:
        return {"action": "run", "slot": slot, "missed": []}, {}
    if manual:
        due = slots.due_slots(job, now)
        if not due:
            return {"action": "idle", "slot": None, "missed": []}, {}
        return {"action": "run", "slot": slots.slot_key(job, due[-1]), "missed": []}, {}
    return slots.plan_catch_up(job, now, state.get("watermark")), {}


def _step_input(step: Step, slot: str, qinfo: dict) -> str:
    """Identity of a step's input: its argv and, for a step that works on fresh input, what the quiet check saw."""
    basis = [_expand(step, slot), qinfo if step.needs_work else None]
    return hashlib.sha256(json.dumps(basis, sort_keys=True, default=str).encode()).hexdigest()[:16]


def _done_steps(store: Store, job: Job, slot: str) -> dict[int, str]:
    """idx -> input id of every step of this job and slot that already finished ok (real runs only)."""
    out: dict[int, str] = {}
    for r in store.read("runs", rehearsal=None):
        if r.get("pipeline") == "ops" and r.get("step") == job.name and r.get("event") == "end" and r.get("slot_date") == slot:
            done = (r.get("data") or {}).get("step_done")
            if done and r.get("status") == "ok":
                out[int(done["idx"])] = done["input"]
    return out


def _write_step_done(store: Store, job: Job, run_id: str, slot: str, started: str, idx: int, step: Step, inp: str) -> None:
    store.append("runs", {"run_id": run_id, "pipeline": "ops", "step": job.name, "event": "end", "status": "ok",
                          "slot_date": slot, "started_at": started, "finished_at": st.utc_iso(),
                          "data": {"step_done": {"idx": idx, "pipeline": step.pipeline, "input": inp}}},
                 idempotency_key=f"{run_id}:{job.name}:step{idx}")


def _run_locked(job, root, now, state, store, dry_run, drill, slot, force, alert_fn, log) -> Outcome:
    manual = dry_run or drill or bool(slot)
    plan, info = _choose(job, root, now, state, slot, manual)
    action, slot_key, missed = plan["action"], plan["slot"], plan.get("missed", [])
    if action in ("idle", "done"):
        return Outcome(job.name, action, "idle", slot_key, detail={"watermark": state.get("watermark")})
    started = st.utc_iso()
    if action == "expired":
        run_id = new_run_id("ops")
        _row(store, job, run_id, "end", "skipped", slot_key, started,
             data={"expired": True, "complete": True, "missed": missed, "age_h": plan.get("age_h"),
                   "catch_up_h": job.catch_up_h}, key_extra=":expired")
        st.mark_success(root, job.name, state, slot_key, missed + [slot_key])
        return Outcome(job.name, "expired", "skipped", slot_key, detail=plan)

    if dry_run and not force and _has_dry_run(store, job, slot_key):
        return Outcome(job.name, "already_dry", "ok", slot_key, detail={"reason": "dry run for this slot already recorded"})

    quiet, qinfo = quiet_check(root, job, state, slot_key)
    real = not dry_run and not drill
    done = _done_steps(store, job, slot_key) if real else {}
    inputs = [_step_input(sp, slot_key, qinfo) for sp in job.steps]
    outstanding = [i for i, sp in enumerate(job.steps)
                   if done.get(i) != inputs[i] and not (sp.needs_work and quiet)]
    if (real and not manual and outstanding and state.get("last_attempt_slot") == slot_key
            and state.get("last_status") in ("not_built", "incomplete")
            and all(not pipeline_built(root, job.steps[i].pipeline) for i in outstanding)):
        # nothing changed since the last trigger: the missing pipelines are still missing. No rows, no alert.
        return Outcome(job.name, "not_built", "skipped", slot_key,
                       detail={"outstanding": [job.steps[i].pipeline for i in outstanding], "reason": "pipelines still not built"})

    run_id = new_run_id("ops")
    base_data = {"slot": slot_key, "missed": missed, "scheduled": bool(os.environ.get("ZS_OPS_SCHEDULED")),
                 **({"dry_run": True} if dry_run else {}), **({"drill": True} if drill else {}), **qinfo}
    attempt = _attempt_no(store, job, slot_key, dry=dry_run)
    base_data["attempt"] = attempt

    models_before = model_call_count(store)
    t0 = time.monotonic()
    log_path = st.log_dir(root) / f"{job.name}-{slot_key.replace(':', '')}-{run_id[-6:]}.log"
    _row(store, job, run_id, "start", "started", slot_key, started, data=base_data)

    steps_report: list[dict] = []
    failed: str | None = None
    for idx, step in enumerate(job.steps):
        entry = {"argv": ["engine", *_expand(step, slot_key)], "models": step.models}
        if real and done.get(idx) == inputs[idx]:
            entry["status"] = "resumed_skip"             # finished ok in an earlier attempt for this slot and input
        elif step.needs_work and quiet:
            entry["status"] = "quiet_skip"
        elif not pipeline_built(root, step.pipeline):
            entry["status"] = "not_built"
        elif dry_run:
            entry["status"] = "would_run"
        elif drill:
            with open(log_path, "a", encoding="utf-8") as fh:
                fh.write(f"[drill] forced failure of job {job.name} slot {slot_key}: no child command was run\n")
            entry["status"] = "failed"
            entry["error"] = "forced failure drill: no child command was run"
            failed = entry["error"]
        elif step.per_day:
            days = new_days(qinfo)
            todo = [d for d in days if not has_cut_version(root, d)]
            entry["days"] = {"new": days, "run": todo, "has_version": [d for d in days if d not in todo]}
            rc, text = 0, ""
            for d in todo:
                rc, text = _run_child(root, job, step, slot_key, log_path, {}, day=d)
                entry["exit_code"] = rc
                if rc != 0:
                    entry["day_failed"] = d
                    break
            if rc != 0:
                entry["status"] = "failed"
                entry["error"] = _tail_reason(text)
                failed = f"step '{step.pipeline}' day {entry['day_failed']} exit {rc}: {entry['error']}"
            elif todo:
                entry["status"] = "ok"
                _write_step_done(store, job, run_id, slot_key, started, idx, step, inputs[idx])
            else:
                entry["status"] = "no_new_day"
                entry["note"] = "new files only in days that already have a cut version; a change goes through `engine cut revise`"
        else:
            rc, text = _run_child(root, job, step, slot_key, log_path, {})
            entry["exit_code"] = rc
            if rc == 0:
                entry["status"] = "ok"
                _write_step_done(store, job, run_id, slot_key, started, idx, step, inputs[idx])
            else:
                entry["status"] = "failed"
                entry["error"] = _tail_reason(text)
                failed = f"step '{step.pipeline}' exit {rc}: {entry['error']}"
        steps_report.append(entry)
        if failed:
            break
    if drill and not failed:                     # a drill on a job with no step to fail still fails on purpose
        with open(log_path, "a", encoding="utf-8") as fh:
            fh.write(f"[drill] forced failure of job {job.name} slot {slot_key}\n")
        failed = "forced failure drill: no child command was run"
        steps_report.append({"argv": [], "status": "failed", "error": failed})

    statuses = [s["status"] for s in steps_report]
    ran_ok = "ok" in statuses
    progressed = ran_ok or "resumed_skip" in statuses
    outstanding_names = [s["argv"][1] for s in steps_report if s["status"] == "not_built"]
    all_not_built = bool(statuses) and all(x == "not_built" for x in statuses)
    delta = model_call_count(store) - models_before
    data = {**base_data, "steps": steps_report, "model_calls": delta,
            "quiet": bool(quiet and not progressed and not failed)}
    dur = time.monotonic() - t0
    if not dry_run and not drill:
        data["log"] = str(log_path) if log_path.exists() else None

    if failed:
        data["complete"] = False
        end = _row(store, job, run_id, "end", "failed", slot_key, started, data=data, error=failed,
                   log_path=str(log_path) if log_path.exists() or drill else None, exit_code=1, duration_s=dur)
        if not drill:
            st.mark_attempt(root, job.name, state, slot_key, "failed")
        key = f"zab-engine:{job.name}:{slot_key}" + (f":drill:{run_id}" if drill else "")
        msg = alert_mod.format_alert(job.name, slot_key, failed, end.get("log_path") or log_path, drill=drill)
        a = alert_fn(msg, key=key)
        data["alert"] = {"line": msg, **a}
        store.append("runs", {"run_id": run_id, "pipeline": "ops", "step": job.name, "event": "end", "status": "failed",
                              "slot_date": slot_key, "data": {"alert": data["alert"], "note": "alert receipt", "complete": False},
                              "started_at": started, "finished_at": st.utc_iso()},
                     idempotency_key=f"{run_id}:{job.name}:alert")
        return Outcome(job.name, "drill" if drill else "ran", "failed", slot_key, 1, {"alert": data["alert"], "error": failed})

    status = "ok" if (progressed or dry_run) else "skipped"
    complete = not dry_run and not outstanding_names
    if not dry_run:
        data["complete"] = complete
        if outstanding_names:
            data["outstanding"] = outstanding_names
    extra: dict = {}
    if complete:
        if job.kind == "watch":
            extra["seen"] = {**state.get("seen", {}), **{k: True for k in info.get("new_keys", [])}}
            data["seen_add"] = list(info.get("new_keys", []))
        if job.quiet == "inbox_unchanged" and "inbox_hash" in qinfo and (progressed or quiet):
            extra["inbox_hash"] = qinfo["inbox_hash"]
        else:
            data.pop("inbox_hash", None)                 # only a finished, recorded hash may be restored later
    else:
        data.pop("inbox_hash", None)
    _row(store, job, run_id, "end", status, slot_key, started, data=data, exit_code=0, duration_s=dur,
         log_path=data.get("log"))
    if dry_run:
        return Outcome(job.name, "dry_run", "ok", slot_key, detail={"steps": steps_report})
    if not complete:
        st.mark_attempt(root, job.name, state, slot_key, "not_built" if all_not_built else "incomplete")
        return Outcome(job.name, "not_built" if all_not_built else "incomplete", "skipped" if all_not_built else "ok",
                       slot_key, detail={"steps": steps_report, "outstanding": outstanding_names})
    st.mark_success(root, job.name, state, slot_key, missed, **extra)
    return Outcome(job.name, "quiet" if data["quiet"] else "ran", status, slot_key, detail={"steps": steps_report, "model_calls": delta})


# ---- baseline at install ----------------------------------------------------------------------
def baseline(job: Job, root: Path, now: datetime | None = None, store: Store | None = None) -> dict:
    """Set the watermark to the newest slot already due, so installing a job never replays the past.
    A completion row records it, so a lost state file restores the baseline too."""
    root = Path(root).resolve()
    now = now or datetime.now()
    store = store or Store(root)
    state = st.load(root, job.name)
    slot = None
    data: dict = {"baseline": True, "complete": True}
    if job.kind == "watch":
        allf, _ = watch_listing(root, job)
        state["seen"] = {k: True for k in allf}
        data["seen_add"] = list(allf)
    else:
        due = slots.due_slots(job, now)
        if due:
            slot = state["watermark"] = slots.slot_key(job, due[-1])
        if job.quiet == "inbox_unchanged":
            state["inbox_hash"] = data["inbox_hash"] = inbox_hash(root)
    state["installed_at"] = st.utc_iso()
    run_id = new_run_id("ops")
    _row(store, job, run_id, "end", "skipped", slot, st.utc_iso(), data=data, key_extra=":baseline")
    st.save(root, job.name, state)
    return state

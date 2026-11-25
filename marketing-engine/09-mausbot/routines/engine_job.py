#!/usr/bin/env python3
"""Start and watch one engine ops job from a MausBot routine.

A routine's bot shell call cannot run for hours (the intel job may take 2 h, the week job 4 h), so the
routine starts the job detached and then waits in short rounds:

    engine_job.py start <job> [--slot today]   # exit 0 started, 4 already running (another run holds the lock)
    engine_job.py wait  <job> [--max 540]      # exit 0 ok, 1 failed, 4 still running (call wait again)
    engine_job.py status <job>                 # one JSON line, no waiting

The job itself is `bin/engine ops run <job> --json`, the same command the launchd timer runs. Both share the
job's flock and slot watermark (03-pipelines/ops/state.py), so the routine and the timer never run one slot
twice: the second one prints `busy` or `idle`. Plain code; no model call here.
"""
from __future__ import annotations

import argparse
import fcntl
import hashlib
import json
import os
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ENGINE = Path(__file__).resolve().parents[2]
JOBS = ("brief", "cut", "inbox", "measure", "intel", "week", "aeo", "digest", "verify")
TZ = ZoneInfo("America/Los_Angeles")


def _root_id(root: Path) -> str:          # same as ops.state.root_id
    return hashlib.sha256(str(root.resolve()).encode()).hexdigest()[:10]


def ops_state_dir() -> Path:
    o = os.environ.get("ZS_OPS_STATE_DIR")
    return Path(o) if o else Path.home() / ".local/state/zs-agent-business/ops" / _root_id(ENGINE)


def my_state_dir() -> Path:
    o = os.environ.get("ZS_MAUSBOT_STATE_DIR")
    d = Path(o) if o else Path.home() / ".local/state/zs-agent-business/mausbot/jobs"
    d.mkdir(parents=True, exist_ok=True)
    return d


def log_dir() -> Path:
    o = os.environ.get("ZS_MAUSBOT_LOG_DIR")
    d = Path(o) if o else Path.home() / "Library/Logs/zs-agent-business/mausbot"
    d.mkdir(parents=True, exist_ok=True)
    return d


def engine_cmd() -> list[str]:
    o = os.environ.get("ZS_ENGINE_JOB_CMD")     # tests point this at a fake
    return o.split() if o else [str(ENGINE / "bin" / "engine")]


def lock_held(job: str) -> bool:
    """True when another process holds the job's ops lock. Probes with a non-blocking flock and lets go at once."""
    p = ops_state_dir() / f"{job}.lock"
    if not p.exists():
        return False
    fd = os.open(p, os.O_RDWR)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        return True
    else:
        fcntl.flock(fd, fcntl.LOCK_UN)
        return False
    finally:
        os.close(fd)


def _alive(pid: int) -> bool:
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    # a finished child we started stays a zombie until reaped; treat it as gone
    try:
        wpid, _ = os.waitpid(pid, os.WNOHANG)
        return wpid == 0
    except ChildProcessError:
        return True


def _record_path(job: str) -> Path:
    return my_state_dir() / f"{job}.json"


def _load(job: str) -> dict:
    try:
        return json.loads(_record_path(job).read_text())
    except (OSError, ValueError):
        return {}


def _last_json(log: Path) -> dict | None:
    try:
        lines = log.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return None
    for ln in reversed(lines):
        ln = ln.strip()
        if ln.startswith("{") and '"status"' in ln:
            try:
                return json.loads(ln)
            except ValueError:
                continue
    return None


def start(job: str, slot: str | None) -> dict:
    if lock_held(job):
        return {"job": job, "state": "running", "by": "another run (timer or earlier routine)", "code": 4}
    if slot == "today":
        slot = datetime.now(TZ).strftime("%Y-%m-%d")
    stamp = datetime.now(TZ).strftime("%Y%m%dT%H%M%S")
    log = log_dir() / f"{job}-{stamp}.log"
    cmd = [*engine_cmd(), "ops", "run", job, "--json", *(["--slot", slot] if slot else [])]
    env = {**os.environ, "ZS_ENGINE_ROOT": str(ENGINE), "ZS_OPS_SCHEDULED": "1"}
    with open(log, "ab") as fh:
        proc = subprocess.Popen(cmd, cwd=ENGINE, stdin=subprocess.DEVNULL, stdout=fh, stderr=subprocess.STDOUT,
                                env=env, start_new_session=True)
    rec = {"job": job, "pid": proc.pid, "started_at": datetime.now(TZ).isoformat(timespec="seconds"),
           "log": str(log), "cmd": cmd[1:] if len(cmd) > 1 else cmd, "slot": slot}
    _record_path(job).write_text(json.dumps(rec, indent=2) + "\n")
    return {**rec, "state": "started", "code": 0}


def status(job: str) -> dict:
    rec = _load(job)
    pid = rec.get("pid")
    if isinstance(pid, int) and _alive(pid):
        return {"job": job, "state": "running", "pid": pid, "log": rec.get("log"), "code": 4}
    if lock_held(job):
        return {"job": job, "state": "running", "by": "another run (timer or earlier routine)", "code": 4}
    result = _last_json(Path(rec["log"])) if rec.get("log") else None
    if result is not None and result.get("action") == "busy":
        result = None            # the timer had it; its outcome is in the ops state file
    if result is None:
        return _from_ops_state(job, rec)
    failed = result.get("status") == "failed" or int(result.get("exit_code") or 0) != 0
    return {"job": job, "state": "finished", "result": result, "log": rec.get("log"), "code": 1 if failed else 0}


def _ts(v) -> datetime | None:
    try:
        t = datetime.fromisoformat(str(v).replace("Z", "+00:00"))
    except ValueError:
        return None
    return t if t.tzinfo else None


def _from_ops_state(job: str, rec: dict) -> dict:
    """No result line in our log (the timer held the slot, or the job died before printing). The ops state
    file counts only as a receipt for this run: written at or after our start, for our slot when we named one,
    with a status of its own. Anything else is a failure, never a quiet success."""
    try:
        st = json.loads((ops_state_dir() / f"{job}.json").read_text())
    except (OSError, ValueError):
        st = {}
    base = {"job": job, "state": "finished", "source": "ops state", "last_status": st.get("last_status"),
            "watermark": st.get("watermark"), "log": rec.get("log")}
    started, attempted = _ts(rec.get("started_at")), _ts(st.get("last_attempt_at"))
    problems = []
    if started is None:
        problems.append("this routine has no start record for the job")
    if attempted is None or (started is not None and attempted < started.replace(microsecond=0)):
        problems.append("the ops state was not written by a run after this start")
    if rec.get("slot") and st.get("last_attempt_slot") != rec.get("slot"):
        problems.append(f"the ops state is for slot {st.get('last_attempt_slot')!r}, not {rec.get('slot')!r}")
    if st.get("last_status") != "ok":
        problems.append(f"the last status is {st.get('last_status')!r}")
    if problems:
        return {**base, "result": None, "reason": "no result for this run: " + "; ".join(problems), "code": 1}
    return {**base, "code": 0}


def wait(job: str, max_s: int, poll_s: float = 5.0) -> dict:
    end = time.monotonic() + max_s
    while True:
        s = status(job)
        if s["state"] != "running" or time.monotonic() >= end:
            return s
        time.sleep(poll_s)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("start"); a.add_argument("job", choices=JOBS); a.add_argument("--slot")
    b = sub.add_parser("wait"); b.add_argument("job", choices=JOBS); b.add_argument("--max", type=int, default=540)
    c = sub.add_parser("status"); c.add_argument("job", choices=JOBS)
    ns = ap.parse_args(argv)
    out = start(ns.job, ns.slot) if ns.cmd == "start" else wait(ns.job, ns.max) if ns.cmd == "wait" else status(ns.job)
    print(json.dumps(out, sort_keys=True, default=str))
    return int(out["code"])


if __name__ == "__main__":
    sys.exit(main())

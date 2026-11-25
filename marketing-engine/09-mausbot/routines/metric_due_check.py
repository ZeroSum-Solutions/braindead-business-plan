#!/usr/bin/env python3
"""Every-30-minute metric due-check. Plain code: it never calls a model.

    metric_due_check.py check [--now ISO] [--dry-run]   # what launchd runs
    metric_due_check.py install | uninstall | status    # the launchd agent com.zs.zab.mausbot.metric-due

`check` reads the live posts and metrics tables (read only, through measure.store.snapshots) and lists each
(post, window) whose read window is open now and has no reading yet. When the list is empty it prints one
`quiet` line and exits 0 without any network call. When something is due it asks MausBot to run the routine
"ZAB · Metric capture" (Analyst) once, through POST /api/routines/<id>/run, and remembers which (post, window)
pairs it already asked for and when, so one window starts one job, not one every 30 minutes. A window still open
RETRY (default 3 h, ZS_METRIC_RETRY_HOURS) after the last ask is asked again, until it closes.

Exit codes: 0 quiet or job started, 1 MausBot could not be reached or refused, 2 the tables could not be read.
"""
from __future__ import annotations

import argparse
import json
import os
import plistlib
import subprocess
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ENGINE / "03-pipelines"))

API = os.environ.get("OMB_API", "http://127.0.0.1:8799")
ROUTINE_NAME = "ZAB · Metric capture"
LABEL = "com.zs.zab.mausbot.metric-due"
PLIST = Path.home() / "Library/LaunchAgents" / f"{LABEL}.plist"


def state_path() -> Path:
    o = os.environ.get("ZS_MAUSBOT_STATE_DIR")
    d = Path(o) if o else Path.home() / ".local/state/zs-agent-business/mausbot"
    d.mkdir(parents=True, exist_ok=True)
    return d / "metric-due.json"


RETRY = timedelta(hours=int(os.environ.get("ZS_METRIC_RETRY_HOURS", "3")))


def _load_asked(sp: Path) -> dict[str, datetime]:
    """{post:window: when it was last asked}. The older list form (no times) counts as asked at `updated`."""
    try:
        doc = json.loads(sp.read_text())
    except (OSError, ValueError):
        return {}
    raw = doc.get("asked") or {}
    if isinstance(raw, list):
        try:
            at = datetime.fromisoformat(str(doc.get("updated")))
        except ValueError:
            at = datetime.min.replace(tzinfo=timezone.utc)
        raw = {k: at.isoformat() for k in raw}
    out = {}
    for k, t in raw.items():
        try:
            out[str(k)] = datetime.fromisoformat(str(t))
        except ValueError:
            continue
    return out


def due_windows(now: datetime, store=None) -> list[dict]:
    """(post, window) pairs whose window is open at `now` and that have no reading. Read only."""
    from _lib.data import Store
    from measure import store as mstore
    from measure.definitions import WINDOWS
    from measure.windows import parse_ts, valid_ts, window_close
    st = store or Store(ENGINE)
    posts = {p["id"]: p for p in mstore._live_scope(st, False)}
    out = []
    for pid, wins in mstore.snapshots(st, rehearsal=False, now=now).items():
        posted = posts.get(pid, {}).get("posted_at")
        if not valid_ts(posted):
            continue
        for w, snap in wins.items():
            opens = parse_ts(posted) + timedelta(hours=WINDOWS[w])
            if snap["state"] == "open" and opens <= now <= window_close(posted, w):
                out.append({"post": pid, "window": w, "closes": window_close(posted, w).isoformat(timespec="minutes")})
    return out


def _http(method: str, path: str, body: dict | None = None) -> dict:
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(API + path, data=data, method=method, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read() or b"{}")


def check(now: datetime, *, dry_run: bool = False, http=None) -> tuple[int, dict]:
    try:
        due = due_windows(now)
    except Exception as exc:  # a broken table must be loud, not quiet
        return 2, {"status": "error", "detail": f"could not read posts/metrics: {type(exc).__name__}: {exc}"}
    if not due:
        return 0, {"status": "quiet", "due": 0, "model_calls": 0, "http_calls": 0}
    sp = state_path()
    asked = _load_asked(sp)
    key = lambda d: f"{d['post']}:{d['window']}"
    # A window asked for less than RETRY ago waits; one asked longer ago and still open is asked again
    # (the first job may have failed or found nothing), so an open window never goes quiet until it closes.
    new = [d for d in due if not (key(d) in asked and now - asked[key(d)] < RETRY)]
    if not new:
        return 0, {"status": "waiting", "due": len(due), "detail": "capture already requested for every due window",
                   "retry_after_min": int(RETRY.total_seconds() // 60), "model_calls": 0}
    if dry_run:
        return 0, {"status": "would_start", "due": new, "model_calls": 0}
    h = http or _http
    try:
        rid = None
        for r in (h("GET", "/api/routines", None).get("routines") or []):
            if r.get("name") == ROUTINE_NAME:
                rid = r.get("id")
        if not rid:
            return 1, {"status": "error", "detail": f"MausBot has no routine named {ROUTINE_NAME!r}; run register.py"}
        res = h("POST", f"/api/routines/{rid}/run", {})
    except (OSError, ValueError, urllib.error.URLError) as exc:
        return 1, {"status": "error", "detail": f"MausBot API unreachable: {type(exc).__name__}"}
    open_keys = {key(d) for d in due}
    asked = {k: t for k, t in asked.items() if k in open_keys}      # closed windows drop out
    asked.update({key(d): now for d in new})
    sp.write_text(json.dumps({"asked": {k: t.isoformat() for k, t in sorted(asked.items())}, "updated": now.isoformat()},
                             indent=1) + "\n")
    run = res.get("run") if isinstance(res, dict) else None
    return 0, {"status": "started", "due": new, "routine": rid, "run": (run or {}).get("id"), "model_calls": 0}


def plist_dict() -> dict:
    logd = Path.home() / "Library/Logs/zs-agent-business/mausbot"
    logd.mkdir(parents=True, exist_ok=True)
    return {
        "Label": LABEL,
        "ProgramArguments": ["/usr/bin/env", "python3", str(Path(__file__).resolve()), "check"],
        "StartInterval": 1800, "RunAtLoad": False, "ProcessType": "Background", "LowPriorityIO": True, "Nice": 5,
        "WorkingDirectory": str(ENGINE),
        "EnvironmentVariables": {"HOME": str(Path.home()), "LANG": "en_US.UTF-8",
                                 "PATH": "/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin"},
        "StandardOutPath": str(logd / "metric-due.log"), "StandardErrorPath": str(logd / "metric-due.log"),
    }


def install() -> int:
    PLIST.write_bytes(plistlib.dumps(plist_dict()))
    uid = os.getuid()
    subprocess.run(["launchctl", "bootout", f"gui/{uid}/{LABEL}"], capture_output=True)
    cp = subprocess.run(["launchctl", "bootstrap", f"gui/{uid}", str(PLIST)], capture_output=True, text=True)
    print(f"installed {PLIST} rc={cp.returncode} {cp.stderr.strip()}")
    return cp.returncode


def uninstall() -> int:
    subprocess.run(["launchctl", "bootout", f"gui/{os.getuid()}/{LABEL}"], capture_output=True)
    PLIST.unlink(missing_ok=True)
    print(f"removed {PLIST}")
    return 0


def lstatus() -> int:
    cp = subprocess.run(["launchctl", "print", f"gui/{os.getuid()}/{LABEL}"], capture_output=True, text=True)
    keep = [ln.strip() for ln in cp.stdout.splitlines() if any(k in ln for k in ("state =", "run interval", "last exit", "runs ="))]
    print(json.dumps({"label": LABEL, "loaded": cp.returncode == 0, "plist": str(PLIST), "info": keep}))
    return 0 if cp.returncode == 0 else 1


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="metric due-check (plain code, no model)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check"); c.add_argument("--now"); c.add_argument("--dry-run", action="store_true")
    sub.add_parser("install"); sub.add_parser("uninstall"); sub.add_parser("status")
    ns = ap.parse_args(argv)
    if ns.cmd == "install":
        return install()
    if ns.cmd == "uninstall":
        return uninstall()
    if ns.cmd == "status":
        return lstatus()
    now = datetime.fromisoformat(ns.now.replace("Z", "+00:00")) if ns.now else datetime.now(timezone.utc)
    code, out = check(now, dry_run=ns.dry_run)
    print(json.dumps({"at": now.isoformat(timespec="seconds"), **out}, sort_keys=True, default=str))
    return code


if __name__ == "__main__":
    sys.exit(main())

"""One-line failure alerts to #agent-alerts through ~/bin/zs-slack (an internal channel: no approval).

The line carries the job, the slot, a short redacted reason and the log path. Nothing else: no
environment, no argv, no output. `zs-slack --key K --every S` rate-limits repeats for one slot.
"""
from __future__ import annotations

import os
import re
import shutil
import subprocess
from pathlib import Path

from _lib import envsafe
from _lib.secrets_scan import redact

ALERT_EVERY_S = 6 * 3600
MAX_REASON = 140


def one_line(text: str, limit: int = MAX_REASON) -> str:
    t = re.sub(r"\s+", " ", redact(text or "")).strip()
    return t[: limit - 1] + "…" if len(t) > limit else t


def format_alert(job: str, slot: str, reason: str, log_path: str | Path | None, *, drill: bool = False) -> str:
    tag = "[drill] " if drill else ""
    where = f" | log {log_path}" if log_path else ""
    return f"{tag}ZAB engine job {job} failed for slot {slot}: {one_line(reason)}{where}"


def zs_slack_path() -> str | None:
    override = os.environ.get("ZS_OPS_ALERT_CMD")
    if override:
        return override
    for cand in (Path.home() / "bin" / "zs-slack", ):
        if cand.is_file():
            return str(cand)
    return shutil.which("zs-slack")


def send(message: str, *, key: str, every: int = ALERT_EVERY_S, timeout: int = 40) -> dict:
    """Post one line to #agent-alerts. Returns {sent, detail}; never raises."""
    if "\n" in message:
        message = one_line(message, 600)
    exe = zs_slack_path()
    if not exe:
        return {"sent": False, "detail": "zs-slack not found"}
    argv = [exe, "--key", key, "--every", str(every), "alerts", message]
    try:
        cp = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, stdin=subprocess.DEVNULL,
                            env=envsafe.tool_env())      # HG4: no billing key reaches the alert child either
    except (OSError, subprocess.TimeoutExpired) as exc:
        return {"sent": False, "detail": f"{type(exc).__name__}: {exc}"}
    out = (cp.stdout or cp.stderr or "").strip().splitlines()
    detail = one_line(out[-1] if out else f"exit {cp.returncode}", 200)
    sent = cp.returncode == 0 and detail.startswith("posted")
    return {"sent": sent, "detail": detail, "returncode": cp.returncode}

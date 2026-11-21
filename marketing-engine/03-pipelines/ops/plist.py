"""Render, lint, install and inspect the nine launchd plists.

The committed copies in `02-stack/launchd/` are templates (`{{ENGINE_ROOT}}`, `{{HOME}}`, `{{LOG_DIR}}`) so they
carry no machine path and render the same on every run. `install` fills the placeholders, writes the plist to
`~/Library/LaunchAgents/`, and loads it into the user's GUI domain.

Sleep and catch-up: launchd runs a calendar job missed during sleep once when the Mac wakes (it coalesces),
and `RunAtLoad` runs every job at login. The runner then compares the slot with its watermark, so a job that
already finished its slot exits 0 and a job that missed slots runs the newest one once (SPEC 3.6).
"""
from __future__ import annotations

import os
import plistlib
import subprocess
from pathlib import Path

from _lib import envsafe
from ops import slots
from ops.jobs import JOBS, Job

ENGINE_ROOT_TOKEN = "{{ENGINE_ROOT}}"
HOME_TOKEN = "{{HOME}}"
LOG_TOKEN = "{{LOG_DIR}}"
PATH_VALUE = f"{HOME_TOKEN}/.local/bin:{HOME_TOKEN}/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"


def launchd_weekday(py_weekday: int) -> int:
    """Python Monday=0 ... Sunday=6 to launchd Sunday=0, Monday=1 ... Saturday=6."""
    return (py_weekday + 1) % 7


def calendar_entries(job: Job) -> list[dict]:
    if job.kind == "daily":
        return [{"Hour": job.hour, "Minute": job.minute}]
    if job.kind == "weekly":
        return [{"Weekday": launchd_weekday(job.weekday), "Hour": job.hour, "Minute": job.minute}]
    if job.kind == "interval":
        # one entry per logical slot, from the same definition the runner uses (no 22:30 trigger past 22:00)
        return [{"Hour": h, "Minute": m} for h, m in slots.interval_times(job)]
    return []


def plist_dict(job: Job) -> dict:
    d: dict = {
        "Label": job.label,
        "ProgramArguments": [f"{ENGINE_ROOT_TOKEN}/bin/engine", "ops", "run", job.name],
        "WorkingDirectory": ENGINE_ROOT_TOKEN,
        "EnvironmentVariables": {"PATH": PATH_VALUE, "HOME": HOME_TOKEN, "ZS_ENGINE_ROOT": ENGINE_ROOT_TOKEN,
                                 "ZS_OPS_SCHEDULED": "1", "LANG": "en_US.UTF-8"},
        "RunAtLoad": True,
        "ProcessType": "Background",
        "Nice": 5,
        "LowPriorityIO": True,
        "ThrottleInterval": 30,
        "ExitTimeOut": 120,
        "StandardOutPath": f"{LOG_TOKEN}/launchd-{job.name}.log",
        "StandardErrorPath": f"{LOG_TOKEN}/launchd-{job.name}.log",
    }
    if job.kind == "watch":
        d["WatchPaths"] = [f"{ENGINE_ROOT_TOKEN}/{job.watch_path}"]
        d["StartInterval"] = 1800                      # sweep for drops in sub-folders, which WatchPaths misses
    else:
        entries = calendar_entries(job)
        d["StartCalendarInterval"] = entries[0] if len(entries) == 1 else entries
    return d


def render_template(job: Job) -> bytes:
    return plistlib.dumps(plist_dict(job), sort_keys=False)


def fill(data: bytes, root: Path, home: Path, log_dir: Path) -> bytes:
    text = data.decode("utf-8")
    for token, value in ((ENGINE_ROOT_TOKEN, str(root)), (HOME_TOKEN, str(home)), (LOG_TOKEN, str(log_dir))):
        text = text.replace(token, value)
    return text.encode("utf-8")


def template_path(root: Path, job: Job) -> Path:
    return Path(root) / "02-stack" / "launchd" / f"{job.label}.plist"


def installed_path(job: Job, home: Path | None = None) -> Path:
    return (home or Path.home()) / "Library" / "LaunchAgents" / f"{job.label}.plist"


def lint(path: Path) -> tuple[bool, str]:
    cp = subprocess.run(["plutil", "-lint", str(path)], capture_output=True, text=True, env=envsafe.tool_env())
    return cp.returncode == 0, (cp.stdout or cp.stderr).strip()


def domain() -> str:
    return f"gui/{os.getuid()}"


def loaded(job: Job) -> tuple[bool, str]:
    cp = subprocess.run(["launchctl", "print", f"{domain()}/{job.label}"], capture_output=True, text=True, env=envsafe.tool_env())
    return cp.returncode == 0, cp.stdout if cp.returncode == 0 else (cp.stderr or cp.stdout).strip()


def print_summary(text: str) -> dict:
    """Pick the facts out of `launchctl print` output."""
    out: dict = {}
    for line in text.splitlines():
        s = line.strip()
        for key in ("state", "runs", "last exit code", "path", "program", "run interval"):
            if s.startswith(key + " = "):
                out.setdefault(key.replace(" ", "_"), s.split(" = ", 1)[1])
    return out


def write_templates(root: Path, jobs: tuple[Job, ...] = JOBS) -> list[Path]:
    out = []
    for job in jobs:
        p = template_path(root, job)
        p.parent.mkdir(parents=True, exist_ok=True)
        data = render_template(job)
        if not p.exists() or p.read_bytes() != data:
            p.write_bytes(data)
        out.append(p)
    return out


def install(job: Job, root: Path, home: Path, log_dir: Path, *, load: bool = True) -> dict:
    root = Path(root).resolve()
    dest = installed_path(job, home)
    dest.parent.mkdir(parents=True, exist_ok=True)
    log_dir.mkdir(parents=True, exist_ok=True)
    data = fill(render_template(job), root, home, log_dir)
    dest.write_bytes(data)
    ok, msg = lint(dest)
    if not ok:
        return {"job": job.name, "installed": False, "lint": msg}
    res = {"job": job.name, "installed": True, "plist": str(dest), "lint": msg}
    if load:
        subprocess.run(["launchctl", "bootout", f"{domain()}/{job.label}"], capture_output=True, env=envsafe.tool_env())
        cp = subprocess.run(["launchctl", "bootstrap", domain(), str(dest)], capture_output=True, text=True, env=envsafe.tool_env())
        res["bootstrap"] = {"returncode": cp.returncode, "detail": (cp.stderr or cp.stdout).strip()}
    return res


def uninstall(job: Job, home: Path) -> dict:
    cp = subprocess.run(["launchctl", "bootout", f"{domain()}/{job.label}"], capture_output=True, text=True, env=envsafe.tool_env())
    dest = installed_path(job, home)
    existed = dest.exists()
    if existed:
        dest.unlink()
    return {"job": job.name, "removed": existed, "bootout": cp.returncode}

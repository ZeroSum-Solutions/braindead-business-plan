"""Every subprocess of the stills pipeline starts here, with the cleaned environment (HG4).

`run` is `subprocess.run` with `env=envsafe.tool_env()`: no API key, token or billed Anthropic or OpenAI
variable reaches ffmpeg, ffprobe, curl, tesseract or the headless browser. `clean_run` is the same for a
lane that needs one approved key (the Jev key for `jev-decide`) and returns the real sanitation report, which
the run log records.
"""
from __future__ import annotations

import re
import shutil
import subprocess
from functools import lru_cache

from _lib import envsafe
from _lib import versions as versions_mod


def run(argv: list[str], **kw) -> subprocess.CompletedProcess:
    """subprocess.run with the sanitised tool environment. A caller may not pass its own `env`."""
    if "env" in kw:
        raise TypeError("stills.procs.run builds the environment itself")
    kw.setdefault("capture_output", True)
    kw.setdefault("text", True)
    kw.setdefault("check", False)
    return subprocess.run(argv, env=envsafe.tool_env(), **kw)


def clean_run(argv: list[str], *, keep: tuple[str, ...] = (), **kw) -> tuple[subprocess.CompletedProcess, dict]:
    """(result, env_report). `keep` names the approved vendor variables for this one lane."""
    if "env" in kw:
        raise TypeError("stills.procs.clean_run builds the environment itself")
    env, report = envsafe.clean_env(keep=keep, extra=envsafe.QUIET_ENV)
    kw.setdefault("capture_output", True)
    kw.setdefault("text", True)
    kw.setdefault("check", False)
    return subprocess.run(argv, env=env, **kw), report


def child_env_report(keep: tuple[str, ...] = ()) -> dict:
    """The sanitation report for a lane, without starting a process (for a run row written by a caller)."""
    return envsafe.clean_env(keep=keep, extra=envsafe.QUIET_ENV)[1]


@lru_cache(maxsize=None)
def tool_version(name: str) -> str:
    """The concrete installed version string of a tool this pipeline uses, or 'not found'."""
    probes = {
        "ffmpeg": (["ffmpeg", "-version"], r"ffmpeg version (\S+)"),
        "ffprobe": (["ffprobe", "-version"], r"ffprobe version (\S+)"),
        "agent-browser": (["agent-browser", "--version"], r"(\d+\.\d+\.\d+\S*)"),
        "tesseract": (["tesseract", "--version"], r"tesseract (\S+)"),
        "higgsfield": (["higgsfield", "--version"], r"higgsfield (\S+)"),
        "curl": (["curl", "--version"], r"curl (\S+)"),
    }
    argv, rx = probes[name]
    if shutil.which(argv[0]) is None:
        return "not found"
    try:
        out = versions_mod._run(argv, 30.0)  # same sanitised probe the doctor uses
    except (subprocess.TimeoutExpired, OSError):
        return "not readable"
    m = re.search(rx, out)
    return m.group(1) if m else "not readable"


def tool_versions(*names: str) -> dict:
    return {n: tool_version(n) for n in names}

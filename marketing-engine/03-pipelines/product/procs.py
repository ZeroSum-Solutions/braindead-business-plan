"""Subprocesses of the product pipeline start here, with the cleaned environment (HG4).

Every child runs in its own process group. On a timeout the whole group is terminated (SIGTERM, then SIGKILL after a
short grace period) and reaped, so a timed-out `npx` cannot leave renderer or browser processes running.
"""
from __future__ import annotations

import os
import signal
import subprocess

from _lib import envsafe

GRACE_S = 3.0


def _kill_group(proc: subprocess.Popen) -> None:
    for sig in (signal.SIGTERM, signal.SIGKILL):
        try:
            os.killpg(proc.pid, sig)
        except (ProcessLookupError, PermissionError):
            break
        try:
            proc.wait(timeout=GRACE_S)
            break
        except subprocess.TimeoutExpired:
            continue
    try:
        os.killpg(proc.pid, signal.SIGKILL)      # stragglers that ignored SIGTERM after their leader exited
    except (ProcessLookupError, PermissionError):
        pass
    try:
        proc.wait(timeout=GRACE_S)
    except subprocess.TimeoutExpired:
        pass


def _run(argv, env, *, text: bool, input=None, timeout=None, capture_output=True, check=False, cwd=None, stdin=None):
    stdout = subprocess.PIPE if capture_output else None
    stderr = subprocess.PIPE if capture_output else None
    if stdin is None and input is None:
        stdin = subprocess.DEVNULL
    elif input is not None:
        stdin = subprocess.PIPE
    proc = subprocess.Popen(argv, env=env, stdout=stdout, stderr=stderr, stdin=stdin, text=text, cwd=cwd, start_new_session=True)
    try:
        out, err = proc.communicate(input=input, timeout=timeout)
    except subprocess.TimeoutExpired as exc:
        _kill_group(proc)
        try:
            proc.communicate(timeout=GRACE_S)
        except (subprocess.TimeoutExpired, ValueError, OSError):
            pass
        raise subprocess.TimeoutExpired(argv, timeout, output=exc.output, stderr=exc.stderr) from None
    except BaseException:
        _kill_group(proc)
        raise
    cp = subprocess.CompletedProcess(argv, proc.returncode, out, err)
    if check:
        cp.check_returncode()
    return cp


def run(argv: list[str], **kw) -> subprocess.CompletedProcess:
    if "env" in kw:
        raise TypeError("product.procs.run builds the environment itself")
    kw.setdefault("text", True)
    return _run(argv, envsafe.tool_env(), **kw)


def clean_run(argv: list[str], *, keep: tuple[str, ...] = (), **kw):
    if "env" in kw:
        raise TypeError("product.procs.clean_run builds the environment itself")
    env, report = envsafe.clean_env(keep=keep, extra=envsafe.QUIET_ENV)
    kw.setdefault("text", True)
    return _run(argv, env, **kw), report


def child_env_report(keep: tuple[str, ...] = ()) -> dict:
    return envsafe.clean_env(keep=keep, extra=envsafe.QUIET_ENV)[1]


def run_bytes(argv, **kw):
    """Like run() but returns stdout as bytes (raw frames)."""
    kw.pop("text", None)
    return _run(argv, envsafe.tool_env(), text=False, **kw).stdout

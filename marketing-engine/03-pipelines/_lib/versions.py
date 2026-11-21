"""Tool version pins (02-stack/versions.lock.json) and the probes that read the installed versions.

Policies
  exact   installed version must equal the pin.
  prefix  installed version must start with the pin (python 3.12 matches 3.12.x).
  min     installed version must be the pin or newer (CLIs that update themselves).

Probe kinds
  cmd       run `argv`, take group 1 of `regex` from stdout+stderr.
  python    the version of the interpreter that runs the engine.
  realpath  resolve the executable's symlink and take group 1 of `regex` from the real path.
"""
from __future__ import annotations

import glob
import json
import os
import re
import shutil
import subprocess
from dataclasses import dataclass, field
from pathlib import Path

from . import envsafe, paths
from .hashing import sha256_file


def lock_path(root: Path | None = None) -> Path:
    return (root or paths.engine_root()) / "02-stack" / "versions.lock.json"


def load_lock(root: Path | None = None) -> dict:
    return json.loads(lock_path(root).read_text(encoding="utf-8"))


def _tuple(v: str) -> tuple:
    out = []
    for part in re.split(r"[.\-_+]", v):
        out.append((0, int(part)) if part.isdigit() else (1, part))
    return tuple(out)


def satisfies(installed: str, pin: str, policy: str) -> bool:
    if policy == "exact":
        return installed == pin
    if policy == "prefix":
        return installed == pin or installed.startswith(pin + ".")
    if policy == "min":
        return _tuple(installed) >= _tuple(pin)
    raise ValueError(f"unknown policy {policy!r}")


@dataclass
class ToolCheck:
    name: str
    pin: str
    policy: str
    installed: str | None
    ok: bool
    detail: str = ""
    extra: dict = field(default_factory=dict)

    def as_dict(self) -> dict:
        d = {"name": self.name, "pin": self.pin, "policy": self.policy, "installed": self.installed,
             "ok": self.ok, "detail": self.detail}
        d.update(self.extra)
        return d


def _run(argv: list[str], timeout: float = 60.0) -> str:
    p = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, check=False,
                       env=envsafe.tool_env())
    return (p.stdout or "") + "\n" + (p.stderr or "")


def probe(spec: dict) -> str | None:
    kind = spec.get("kind", "cmd")
    if kind == "python":
        import platform
        return platform.python_version()
    rx = re.compile(spec["regex"])
    try:
        if kind == "cmd":
            exe = spec["argv"][0]
            if shutil.which(exe) is None:
                return None
            text = _run(spec["argv"], spec.get("timeout", 60.0))
        elif kind == "realpath":
            exe = shutil.which(spec["exe"])
            if exe is None:
                return None
            text = os.path.realpath(exe)
        else:
            raise ValueError(f"unknown probe kind {kind!r}")
    except (subprocess.TimeoutExpired, OSError):
        return None
    m = rx.search(text)
    return m.group(1) if m else None


def check_tool(name: str, spec: dict) -> ToolCheck:
    installed = probe(spec["probe"])
    if installed is None:
        return ToolCheck(name, spec["version"], spec["policy"], None, False, "not found or version not readable")
    ok = satisfies(installed, spec["version"], spec["policy"])
    detail = "" if ok else f"installed {installed} does not satisfy {spec['policy']} {spec['version']}"
    extra: dict = {}
    for f in spec.get("files", []):                                  # pinned data files (whisper model)
        matches = sorted(glob.glob(os.path.expanduser(f["glob"])))
        if not matches:
            ok, detail = False, f"{f['name']}: file not found ({f['glob']})"
            extra[f["name"]] = {"found": False}
            continue
        p = Path(matches[0])
        size = p.stat().st_size
        entry = {"found": True, "bytes": size, "bytes_ok": size == f["bytes"]}
        if f.get("sha256"):
            entry["sha256_ok"] = sha256_file(p) == f["sha256"]
        extra[f["name"]] = entry
        if not entry["bytes_ok"] or entry.get("sha256_ok") is False:
            ok, detail = False, f"{f['name']}: size or SHA-256 differs from the pin"
    return ToolCheck(name, spec["version"], spec["policy"], installed, ok, detail, extra)


def check_all(root: Path | None = None, only: list[str] | None = None) -> list[ToolCheck]:
    lock = load_lock(root)
    out = []
    for name, spec in lock["tools"].items():
        if only and name not in only:
            continue
        out.append(check_tool(name, spec))
    return out

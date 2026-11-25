"""Jev (TypeSafe) yes/no questions for the cut pipeline, through the `jev-decide` CLI, logged as host `jev-mcp`.

Same call shape as `stills.jevlib.ask`, logged under pipeline `cut`. Jev judges text and images; it writes nothing.
Images must be PNG or JPEG, 280-1568 px a side, no EXIF: `prep_image` makes one.
"""
from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path

from _lib import models
from stills import jevlib, procs

JEV_KEYS = jevlib.JEV_KEYS
JEV_MODEL = jevlib.JEV_MODEL_LABEL


class JevUnavailable(RuntimeError):
    pass


class LocalOnlyRefused(JevUnavailable):
    """A local-only run (`--local-only`, real phone footage) asked Jev about an image. Nothing was sent."""


LOCAL_ONLY_ENV = "ZS_CUT_LOCAL_ONLY"                     # the same switch as `sensitive.LOCAL_ONLY_ENV`


def local_only() -> bool:
    return os.environ.get(LOCAL_ONLY_ENV, "").strip() == "1"


def ask(state: dict, questions: dict, images: dict[str, Path] | None = None, *, step: str, handle=None, timeout: float = 90.0,
        runner=None) -> dict:
    if images and local_only():
        raise LocalOnlyRefused(f"step {step}: local-only run, no image leaves this Mac")
    payload = json.dumps({"state": state, "questions": questions, "timeout": timeout,
                          "images": {k: str(v) for k, v in (images or {}).items()}})
    ok, err, doc = True, None, {}
    env_report = procs.child_env_report(JEV_KEYS)
    try:
        if runner is not None:
            raw = runner(payload)
        else:
            p, env_report = procs.clean_run(["jev-decide"], keep=JEV_KEYS, input=payload, timeout=timeout + 30)
            if p.returncode != 0:
                raise JevUnavailable(f"jev-decide exit {p.returncode}: {p.stderr.strip()[-200:]}")
            raw = p.stdout
        doc = json.loads(raw)
        if not isinstance(doc.get("answers"), dict):
            raise JevUnavailable("jev-decide returned no answers")
    except (JevUnavailable, ValueError, OSError, subprocess.TimeoutExpired, FileNotFoundError) as exc:
        ok, err = False, f"{type(exc).__name__}: {exc}"
    try:
        models.record_external_call(host="jev-mcp", model=JEV_MODEL, pipeline="cut", step=step,
                                    prompt=json.dumps({"state": state, "questions": questions})[:4000], ok=ok, error=err,
                                    handle=handle, env_report=env_report)
    except Exception:  # noqa: BLE001 - the log must not break a check
        pass
    if not ok:
        raise JevUnavailable(err or "jev failed")
    return doc


def yes_no(instructions: str) -> dict:
    return {"type": "noul", "instructions": instructions}


def probability(doc: dict, qid: str) -> float:
    return float(doc["answers"][qid].get("noul", 0.0))


def prep_image(src: Path, dst: Path, *, w: int = 882, h: int = 1568) -> Path:
    """A 1080x1920 frame scaled to fit Jev's limits (882x1568: same 9:16 shape), no metadata."""
    return jevlib.resize_png(src, dst, w, h)

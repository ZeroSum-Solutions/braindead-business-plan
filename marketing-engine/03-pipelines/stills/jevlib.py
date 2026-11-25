"""Jev (TypeSafe) calls for the stills pipeline: choice and yes/no questions about images, logged to the run log.

Jev takes PNG or JPEG with both sides from 280 to 1568 px and no EXIF. It judges; it never writes copy.
Every call goes through the `jev-decide` CLI (host `jev-mcp`) and is written to data/runs.jsonl.
"""
from __future__ import annotations

import json
import math
import random
import shutil
import subprocess
from pathlib import Path

from _lib import models

from . import procs

JEV_MODEL_LABEL = "jev-1.14.0"
JEV_KEYS = ("TYPESAFE_API_KEY",)   # the one approved vendor key `jev-decide` may read; no billed key is ever kept


class JevCallError(RuntimeError):
    pass


def ask(state: dict, questions: dict, images: dict[str, Path], *, step: str, handle=None, timeout: float = 90.0,
        runner=None, store=None) -> dict:
    """Return {"model", "answers": {qid: answer}}. `runner(payload_json) -> stdout` is for tests. `store` names the
    engine root whose run log receives the call (default: the real engine root; tests pass their own temp root)."""
    payload = json.dumps({"state": state, "questions": questions, "timeout": timeout,
                          "images": {k: str(v) for k, v in images.items()}})
    ok, err, doc = True, None, {}
    env_report = procs.child_env_report(JEV_KEYS)
    try:
        if runner is not None:
            raw = runner(payload)
        else:
            p, env_report = procs.clean_run(["jev-decide"], keep=JEV_KEYS, input=payload, timeout=timeout + 30)
            if p.returncode != 0:
                raise JevCallError(f"jev-decide exit {p.returncode}: {p.stderr.strip()[-200:]}")
            raw = p.stdout
        doc = json.loads(raw)
        if not isinstance(doc.get("answers"), dict):
            raise JevCallError("jev-decide returned no answers")
    except (JevCallError, ValueError, OSError, subprocess.TimeoutExpired) as exc:
        ok, err = False, f"{type(exc).__name__}: {exc}"
    models.record_external_call(host="jev-mcp", model=JEV_MODEL_LABEL, pipeline="stills", step=step,
                                prompt=json.dumps({"state": state, "questions": questions}), ok=ok, error=err,
                                handle=handle, env_report=env_report, store=store)
    if not ok:
        raise JevCallError(err or "jev failed")
    return doc


def shuffled_options(true_text: str, distractors: list[str], seed: str) -> tuple[dict[str, str], str]:
    """({label: text}, true_label) with a stable shuffle, so the right answer is not always first."""
    texts = [true_text, *distractors]
    order = list(range(len(texts)))
    random.Random(seed).shuffle(order)
    labels = {f"opt{n + 1}": texts[i] for n, i in enumerate(order)}
    true_label = next(k for k, v in labels.items() if v == true_text)
    return labels, true_label


def resize_png(src: Path, dst: Path, w: int, h: int, *, crop: tuple[int, int, int, int] | None = None,
               flags: str = "lanczos") -> Path:
    """ffmpeg resize (optional crop x,y,w,h first). The output has no metadata."""
    if shutil.which("ffmpeg") is None:
        raise JevCallError("ffmpeg is not installed")
    vf = []
    if crop:
        cx, cy, cw, ch = crop
        vf.append(f"crop={cw}:{ch}:{cx}:{cy}")
    vf.append(f"scale={w}:{h}:flags={flags}")
    dst.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(src), "-vf", ",".join(vf), "-frames:v", "1",
           "-map_metadata", "-1", str(dst)]
    r = procs.run(cmd, timeout=60)
    if r.returncode != 0:
        raise JevCallError(f"ffmpeg resize failed: {r.stderr.strip()[:200]}")
    return dst


def choice_of(answer: dict, labels) -> tuple[str, float, dict]:
    """(label, probability of that label, all probabilities). Raises when the answer is not a valid choice."""
    label = answer.get("choice")
    probs = answer.get("probabilities") or {}
    if label not in labels:
        raise JevCallError(f"unexpected choice {label!r}")
    return label, float(probs.get(label, 0.0)), {k: float(v) for k, v in probs.items()}


def distribution_problems(probs: dict, labels, chosen: str | None = None, *, tol: float = 0.03) -> list[str]:
    """A recorded answer distribution must be complete, finite, in [0, 1], sum to 1 (within `tol`) and have
    `chosen` as its top entry. Returns the problems (empty list = valid)."""
    out = []
    if not isinstance(probs, dict) or set(probs) != set(labels):
        return [f"the answer distribution does not cover exactly the offered options ({sorted(probs) if isinstance(probs, dict) else probs!r})"]
    vals = []
    for k, v in probs.items():
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) or not 0 <= v <= 1:
            out.append(f"probability for {k!r} is not a finite number in [0, 1]: {v!r}")
        else:
            vals.append(float(v))
    if out:
        return out
    if abs(sum(vals) - 1.0) > tol:
        out.append(f"the probabilities sum to {sum(vals):.3f}, not 1")
    if chosen is not None:
        if chosen not in probs:
            out.append(f"the chosen option {chosen!r} is not among the options")
        elif probs[chosen] < max(vals) - 1e-9:
            out.append(f"the chosen option {chosen!r} is not the most probable one")
    return out

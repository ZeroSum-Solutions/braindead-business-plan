"""Path B: put real footage behind the hook, in one command.

`engine product swap-footage clip.mp4 --kind phone` normalises the clip for each format (cover-crop to the frame size, 30 fps,
the hook's length, no audio, H.264), keeps the files by content under assets/product-work/footage, records them in
07-outputs/acceptance-01/product/footage.json and rebuilds. Only the hook scenes change hash, so every other scene is the
same cached segment. The pattern is the one P06's `daily-v1 swap` uses.
"""
from __future__ import annotations

import json
import time
from pathlib import Path

from _lib.atomic import atomic_write_json
from _lib.hashing import sha256_file
from _lib.paths import engine_root

from . import checks, plan, procs

FOOTAGE_REL = plan.FOOTAGE_REL
KINDS = plan.FOOTAGE_KINDS


class FootageError(RuntimeError):
    pass


def hook_durations(doc: dict) -> dict[str, float]:
    return {a: float(f["scenes"][0]["dur"]) for a, f in doc["formats"].items()}


def probe_clip(path: Path) -> dict:
    info = checks.probe(path)
    v = next((s for s in info.get("streams", []) if s.get("codec_type") == "video"), None)
    if v is None:
        raise FootageError(f"{path} has no video stream")
    dur = float(info.get("format", {}).get("duration") or v.get("duration") or 0)
    return {"width": v["width"], "height": v["height"], "duration": dur}


def normalise(src: Path, aspect: str, dur: float, dest: Path) -> Path:
    w, h = checks.ASPECT_SIZE[aspect]
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(".tmp.mp4")
    p = procs.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(src), "-t", f"{dur:g}", "-an",
                   "-vf", f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},fps=30,format=yuv420p",
                   "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-movflags", "+faststart", "-map_metadata", "-1", str(tmp)], timeout=900)
    if p.returncode:
        raise FootageError(f"ffmpeg could not normalise the clip for {aspect}: {p.stderr[-300:]}")
    tmp.replace(dest)
    return dest


def swap(clip: str | Path, *, kind: str = "phone", rebuild: bool = True, root: Path | None = None) -> dict:
    root = root or engine_root()
    clip = Path(clip).expanduser()
    if kind not in KINDS:
        raise FootageError(f"kind must be one of {KINDS}")
    if not clip.is_file():
        raise FootageError(f"{clip} is not a file")
    doc = plan.default_scenes(root)
    need = hook_durations(doc)
    info = probe_clip(clip)
    if info["duration"] + 1e-6 < max(need.values()):
        raise FootageError(f"the clip is {info['duration']:.1f} s; the longest hook needs {max(need.values()):g} s")
    if min(info["width"], info["height"]) < 720:
        raise FootageError(f"the clip is {info['width']}x{info['height']}; the short side must be at least 720 px")
    src_sha = sha256_file(clip)
    files, shas = {}, {}
    for aspect, dur in need.items():
        dest = root / FOOTAGE_REL / f"{aspect}-{src_sha[:12]}.mp4"
        if not dest.is_file():
            normalise(clip, aspect, dur, dest)
        files[aspect] = f"{FOOTAGE_REL}/{dest.name}"
        shas[aspect] = sha256_file(dest)
    state = {"schema": "product-footage-1", "kind": kind, "source_sha256": src_sha, "source_name": clip.name,
             "source_size": f"{info['width']}x{info['height']}", "files": files, "sha256": shas,
             "swapped_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
             "note": "Footage of people needs a person's consent and a rights line before any public post (BRIEF rule 6)."}
    atomic_write_json(root / plan.FOOTAGE_STATE_REL, state)
    res = {"footage": state}
    if rebuild:
        from . import build
        res["build"] = build.build()
    return res


def clear(root: Path | None = None) -> bool:
    """Go back to the stand-in hook (broll-01)."""
    p = (root or engine_root()) / plan.FOOTAGE_STATE_REL
    if p.is_file():
        p.unlink()
        return True
    return False

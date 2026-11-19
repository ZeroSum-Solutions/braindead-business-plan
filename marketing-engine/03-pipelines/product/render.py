"""Render the scenes of one format, cache them by content hash, join them without re-encoding.

Every scene is rendered by HyperFrames, then encoded once with one recipe (constant ~9 Mbps, 30 fps, a keyframe every
second, closed GOPs) into a segment named by its hash. A film is the stream-copy join of its segments plus one audio
track. A scene whose hash is unchanged is the very same file, so a revision of one scene leaves every other scene
frame-identical by construction, and `check.py` proves it again from the shipped files with framemd5.
"""
from __future__ import annotations

import json
import os
import shutil
import time
from pathlib import Path

from _lib.atomic import atomic_write_json
from _lib.hashing import sha256_file
from _lib.paths import engine_root

from . import plan, procs

HF = plan.HF
WORK_REL = "assets/product-work"
FPS = 30
VIDEO_BITRATE = "9000k"
ENCODE_ARGS = ["-c:v", "libx264", "-preset", "slow", "-profile:v", "high", "-pix_fmt", "yuv420p", "-r", str(FPS),
               "-b:v", VIDEO_BITRATE, "-minrate", VIDEO_BITRATE, "-maxrate", VIDEO_BITRATE, "-bufsize", "18000k",
               "-g", "30", "-keyint_min", "30", "-sc_threshold", "0", "-bf", "2",
               "-x264-params", "nal-hrd=cbr:force-cfr=1:open-gop=0", "-an", "-movflags", "+faststart"]


class RenderError(RuntimeError):
    pass


def work_dir() -> Path:
    return engine_root() / WORK_REL


def write_project(spec: dict, aspect: str, h12: str, brand: dict | None = None) -> Path:
    root = engine_root()
    proj = work_dir() / "proj" / aspect / f"{spec['id']}-{h12}"
    if proj.exists():
        shutil.rmtree(proj)
    (proj / "assets").mkdir(parents=True)
    (proj / "assets" / "fonts").symlink_to(root / "05-brand" / "fonts")
    if spec["kind"] == "hook":
        shutil.copyfile(plan.hook_media(spec, aspect), proj / "assets" / "broll.mp4")
    (proj / "index.html").write_text(plan.scene_html(spec, aspect, brand))
    (proj / "hyperframes.json").write_text(json.dumps({"$schema": "https://hyperframes.heygen.com/schema/hyperframes.json",
        "registry": "https://raw.githubusercontent.com/heygen-com/hyperframes/main/registry",
        "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"}}, indent=2))
    (proj / "meta.json").write_text(json.dumps({"id": spec["id"], "name": f"product-v1 {aspect} {spec['id']}"}))
    return proj


def frame_count(path: Path) -> int:
    p = procs.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0", "-show_entries", "stream=nb_read_packets",
                   "-of", "csv=p=0", str(path)], timeout=120)
    try:
        return int(p.stdout.strip().split(",")[0])
    except ValueError:
        return -1


def render_scene(spec: dict, aspect: str, *, brand: dict | None = None, force: bool = False) -> dict:
    """Return {path, hash, cached, seconds}. The segment is exactly dur*30 frames or the call fails."""
    h = plan.scene_hash(spec, aspect, brand)
    seg = work_dir() / "seg" / aspect / f"{spec['id']}-{h[:12]}.mp4"
    want = int(round(float(spec["dur"]) * FPS))
    if seg.is_file() and not force and frame_count(seg) == want:
        return {"id": spec["id"], "path": seg, "hash": h, "cached": True, "seconds": 0.0}
    t0 = time.time()
    seg.parent.mkdir(parents=True, exist_ok=True)
    proj = write_project(spec, aspect, h[:12], brand)
    raw = proj / "raw.mp4"
    p = procs.run(["npx", "--yes", HF, "render", str(proj), "-o", str(raw), "--crf", "10", "--fps", str(FPS), "--quiet"], timeout=1200)
    if p.returncode or not raw.is_file():
        raise RenderError(f"hyperframes render failed for {aspect}/{spec['id']}: {(p.stdout + p.stderr)[-500:]}")
    tmp = seg.with_suffix(".tmp.mp4")
    e = procs.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(raw), *ENCODE_ARGS, str(tmp)], timeout=1200)
    if e.returncode or not tmp.is_file():
        raise RenderError(f"encode failed for {aspect}/{spec['id']}: {e.stderr[-400:]}")
    n = frame_count(tmp)
    if n != want:
        raise RenderError(f"{aspect}/{spec['id']}: {n} frames rendered, {want} expected (duration {spec['dur']} s at {FPS} fps)")
    os.replace(tmp, seg)
    shutil.rmtree(proj, ignore_errors=True)
    return {"id": spec["id"], "path": seg, "hash": h, "cached": False, "seconds": round(time.time() - t0, 1)}


def join(segs: list[Path], audio: Path | None, dest: Path) -> Path:
    """Stream-copy join (no re-encode), then mux the one audio track (copied, not re-encoded)."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    lst = dest.with_suffix(".list.txt")
    lst.write_text("".join(f"file '{s}'\n" for s in segs))
    vid = dest.with_suffix(".video.mp4")
    c = procs.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(vid)], timeout=600)
    if c.returncode:
        raise RenderError("concat failed: " + c.stderr[-300:])
    tmp = dest.with_suffix(".tmp.mp4")
    args = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(vid)]
    if audio is not None:
        args += ["-i", str(audio), "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "copy", "-shortest"]
    else:
        args += ["-c", "copy"]
    args += ["-movflags", "+faststart", "-metadata", "comment=zs-agent-business product-v1; simplified recreation; internal_rehearsal", str(tmp)]
    m = procs.run(args, timeout=600)
    if m.returncode:
        raise RenderError("mux failed: " + m.stderr[-300:])
    os.replace(tmp, dest)
    lst.unlink(missing_ok=True)
    vid.unlink(missing_ok=True)
    return dest


def render_format(aspect: str, fmt: dict, dest: Path, audio: Path | None, *, brand: dict | None = None, force: bool = False,
                  force_ids: set[str] | None = None) -> dict:
    """`force_ids` limits a forced render to those scene ids (a revision re-renders only what it changed, so the other segments stay v1's own files)."""
    t0 = time.time()
    results = [render_scene(s, aspect, brand=brand, force=force and (force_ids is None or s["id"] in force_ids)) for s in fmt["scenes"]]
    join([r["path"] for r in results], audio, dest)
    t = 0.0
    scenes = []
    for s, r in zip(fmt["scenes"], results):
        scenes.append({"id": s["id"], "kind": s["kind"], "start": round(t, 3), "dur": float(s["dur"]), "hash": r["hash"],
                       "segment": r["path"].name, "segment_sha256": sha256_file(r["path"]), "cached": r["cached"]})
        t += float(s["dur"])
    return {"aspect": aspect, "output": dest.name, "output_sha256": sha256_file(dest), "duration_s": round(t, 3),
            "scenes": scenes, "seconds": round(time.time() - t0, 1)}

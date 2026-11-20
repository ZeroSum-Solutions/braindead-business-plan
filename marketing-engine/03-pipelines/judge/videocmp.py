"""Matched comparison cuts and caption files for the `video` panel (SPEC 6.3, rubric I2).

The panel judges a shipped film against a matched comparison cut: the same material assembled plainly, with none of the
engine's craft (no tightening, no captions burned in, no zoom, no designed text). A judge sees both as sampled frames,
a timeline and a timed `.vtt` (see `core._expand_video_frames`); carbon and grok, which the probe says accept video, get
the same frames and transcript, so all four families score the same evidence.

    plain_talking_cut(edl, source, out_dir)      a founder cut: the same takes, whole and in order, hard joins
    plain_scene_cut(scenes, shots, audio, out)   a screen film: the same captures as a plain slideshow, same audio
    scene_captions(scenes)                       the film's own on-screen text as a timed VTT (a candidate sidecar)

Stdlib, Pillow and ffmpeg. Nothing here posts, sends or spends.
"""
from __future__ import annotations

import json
import re
import subprocess
import tempfile
from pathlib import Path

LEAD_S = 0.30          # the plain cut keeps this much room before a take and
TAIL_S = 0.50          # this much after it: the pauses and breaths the engine's cut removes
WORDS_PER_CUE = 6


class VideoCutError(RuntimeError):
    pass


def _ts(t: float) -> str:
    ms = int(round(max(0.0, t) * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d}.{ms % 1000:03d}"


def vtt(cues: list[tuple[float, float, str]]) -> str:
    out = ["WEBVTT", ""]
    for n, (a, b, text) in enumerate(cues, 1):
        out += [str(n), f"{_ts(a)} --> {_ts(b)}", text, ""]
    return "\n".join(out)


def _ffmpeg(args: list[str], timeout: float = 600.0) -> None:
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *args], capture_output=True, text=True,
                       timeout=timeout, check=False)
    if r.returncode != 0:
        raise VideoCutError(f"ffmpeg failed: {r.stderr.strip()[:300]}")


def _probe_duration(p: Path) -> float:
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                       capture_output=True, text=True, timeout=60, check=False)
    try:
        return float(r.stdout.strip())
    except ValueError as exc:
        raise VideoCutError(f"cannot read the length of {p}") from exc


def _concat(parts: list[Path], out: Path) -> None:
    lst = out.parent / (out.stem + ".concat.txt")
    lst.write_text("".join(f"file '{p}'\n" for p in parts), "utf-8")
    try:
        _ffmpeg(["-f", "concat", "-safe", "0", "-i", str(lst), "-c:v", "libx264", "-preset", "veryfast", "-crf", "26",
                 "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", str(out)])
    finally:
        lst.unlink(missing_ok=True)


def plain_talking_cut(edl: dict, source: Path, out_dir: Path, *, width: int = 360) -> dict:
    """The same takes the engine picked, each whole (with its lead-in and trailing pause), joined with hard cuts, no zoom
    and no captions burned in. Writes `comparison.mp4` and `comparison.vtt` (the words of those takes at their new times)."""
    out_dir.mkdir(parents=True, exist_ok=True)
    dur_src = _probe_duration(source)
    segs, cues = [], []
    t_out = 0.0
    with tempfile.TemporaryDirectory(prefix="plain-cut-") as td:
        parts = []
        for n, seg in enumerate(edl["segments"]):
            words = seg.get("words") or []
            if not words:
                continue
            s = max(0.0, float(words[0]["src_s"]) - LEAD_S)
            e = min(dur_src, float(words[-1]["src_e"]) + TAIL_S)
            part = Path(td) / f"p{n:02d}.mp4"
            _ffmpeg(["-ss", f"{s:.3f}", "-to", f"{e:.3f}", "-i", str(source), "-vf", f"scale={width}:-2",
                     "-c:v", "libx264", "-preset", "veryfast", "-crf", "26", "-c:a", "aac", "-b:a", "96k", str(part)])
            parts.append(part)
            chunk: list[dict] = []
            for w in words:
                chunk.append(w)
                if len(chunk) == WORDS_PER_CUE or w is words[-1]:
                    a = t_out + float(chunk[0]["src_s"]) - s
                    b = t_out + float(chunk[-1]["src_e"]) - s
                    cues.append((a, b, " ".join(x["w"] for x in chunk)))
                    chunk = []
            t_out += _probe_duration(part)
            segs.append({"line": seg.get("line"), "src_in": round(s, 3), "src_out": round(e, 3)})
        if not parts:
            raise VideoCutError("the EDL holds no segment with words")
        _concat(parts, out_dir / "comparison.mp4")
    (out_dir / "comparison.vtt").write_text(vtt(cues), "utf-8")
    meta = {"kind": "plain-talking-cut", "segments": segs, "duration_s": round(_probe_duration(out_dir / "comparison.mp4"), 2),
            "recipe": f"each picked take whole, {LEAD_S}s lead and {TAIL_S}s tail kept, hard joins, no zoom, no burned captions"}
    (out_dir / "comparison.json").write_text(json.dumps(meta, indent=1) + "\n", "utf-8")
    return meta


def _plain(text: str) -> str:
    return re.sub(r"[*_]", "", text or "").strip()


def scene_cues(scenes: list[dict]) -> list[tuple[float, float, str]]:
    """The film's own on-screen words, one cue per scene across its whole duration (headline, then support line)."""
    cues, t = [], 0.0
    for sc in scenes:
        d = float(sc["dur"])
        text = " - ".join(x for x in (_plain(sc.get("headline", "")), _plain(sc.get("support", ""))) if x)
        if text:
            cues.append((t + 0.05, t + d - 0.05, text))
        t += d
    return cues


def scene_captions(scenes: list[dict]) -> str:
    return vtt(scene_cues(scenes))


def _card(sc: dict, shot: Path | None, size: tuple[int, int]):
    from PIL import Image, ImageDraw, ImageFont
    W, H = size
    im = Image.new("RGB", size, (255, 255, 255))
    d = ImageDraw.Draw(im)
    try:
        f_big = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", int(H * 0.07))
        f_small = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", int(H * 0.04))
    except OSError:
        f_big = f_small = ImageFont.load_default()
    x0 = int(W * 0.04)
    if shot and shot.is_file():
        s = Image.open(shot).convert("RGB")
        box = (int(W * 0.50), int(H * 0.80))
        s.thumbnail(box)
        im.paste(s, (W - s.width - x0, (H - s.height) // 2))
    text_w = int(W * 0.42)

    def wrap(text: str, font) -> list[str]:
        lines, cur = [], ""
        for w in text.split():
            test = (cur + " " + w).strip()
            if d.textlength(test, font=font) <= text_w:
                cur = test
            else:
                lines.append(cur)
                cur = w
        return lines + ([cur] if cur else [])

    y = int(H * 0.2)
    for line in wrap(_plain(sc.get("headline", "")), f_big):
        d.text((x0, y), line, fill=(20, 20, 20), font=f_big)
        y += int(H * 0.09)
    y += int(H * 0.03)
    for line in wrap(_plain(sc.get("support", "")), f_small):
        d.text((x0, y), line, fill=(90, 90, 90), font=f_small)
        y += int(H * 0.055)
    return im


def plain_scene_cut(scenes: list[dict], shots_dir: Path, audio_from: Path, out_dir: Path, *,
                    size: tuple[int, int] = (960, 540)) -> dict:
    """The same scenes as a plain slideshow: each scene's capture beside its headline and support line in default type,
    no motion, no transitions, with the film's own audio track. Writes `comparison.mp4` and `comparison.vtt`."""
    out_dir.mkdir(parents=True, exist_ok=True)
    total = sum(float(s["dur"]) for s in scenes)
    with tempfile.TemporaryDirectory(prefix="plain-scenes-") as td:
        lines = []
        for n, sc in enumerate(scenes):
            cap = sc.get("capture")
            shot = (shots_dir / f"{cap}.png") if cap else None
            png = Path(td) / f"s{n:02d}.png"
            _card(sc, shot, size).save(png)
            lines.append(f"file '{png}'\nduration {float(sc['dur'])}\n")
        lines.append(f"file '{Path(td) / f's{len(scenes) - 1:02d}.png'}'\n")      # the concat demuxer needs the last file twice
        lst = Path(td) / "slides.txt"
        lst.write_text("".join(lines), "utf-8")
        _ffmpeg(["-f", "concat", "-safe", "0", "-i", str(lst), "-i", str(audio_from), "-map", "0:v", "-map", "1:a",
                 "-vf", "fps=15,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "28",
                 "-c:a", "aac", "-b:a", "96k", "-t", f"{total:.3f}", "-movflags", "+faststart", str(out_dir / "comparison.mp4")])
    (out_dir / "comparison.vtt").write_text(scene_captions(scenes), "utf-8")
    meta = {"kind": "plain-scene-cut", "scenes": [s.get("id") for s in scenes], "duration_s": round(total, 2),
            "recipe": "each scene's capture beside default-type headline and support text, no motion, same audio"}
    (out_dir / "comparison.json").write_text(json.dumps(meta, indent=1) + "\n", "utf-8")
    return meta

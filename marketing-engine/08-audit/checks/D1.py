"""D1: container, quantized 30 fps cadence, proxy size and unchanged original footage.
Watermarks: every decoded frame plus enlarged corner reads; metadata is only a hint."""
import json
import math
import re
from fractions import Fraction

from verify import checklib, daylib

TESS = "/opt/homebrew/bin/tesseract"
BRAND = (r"(?:capcut|inshot|kinemaster|filmora|wondershare|veed|clipchamp|canva|splice|vllo|powerdirector|videoleap|"
         r"tiktok|shutterstock|getty\s*images|istock|envato|storyblocks|pond5|adobe\s*stock|stock\.adobe\.com)")
MARK = re.compile(rf"^\s*(?:(?:made|created|edited|designed)\s+(?:with|in|by)\s+|powered\s+by\s+)?"
                  rf"(?:www\.)?{BRAND}(?:\.(?:com|io|net))?(?:\s+(?:{BRAND}|free(?:\s+plan)?|pro|trial|"
                  rf"unregistered|video\s+editor|elements|watermark|@[\w.-]+|\d+))*[\s\u00ae\u2122\u00a9]*$", re.I | re.M)
CORNERS = {"tl": "crop=540:320:0:0", "tr": "crop=540:320:540:0", "bl": "crop=540:320:0:1600", "br": "crop=540:320:540:1600"}


def cadence_part(ctx, v):
    name = f"{v} every presentation timestamp follows the quantized 30 fps schedule"
    f = daylib.rel(v, "final-9x16.mp4")
    ctx.sha(f)
    c = ctx.sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_frames", "-show_streams",
                "-show_entries", "stream=time_base,nb_frames:frame=pts", "-of", "json", str(ctx.path(f))], timeout=120)
    if not c.ok:
        return name, False, "frame timestamp probe failed"
    try:
        pr = json.loads(c.out)
        stream = pr["streams"][0]
        base = Fraction(stream["time_base"])
        pts = [int(frame["pts"]) for frame in pr["frames"]]
        count = stream.get("nb_frames", "N/A")
        complete = count == "N/A" or int(count) == len(pts)
        if base <= 0 or len(pts) < 2:
            raise ValueError("positive time base and at least two frames required")
        step = Fraction(1, 30) / base
        bad = [(i, float((b - a) * base)) for i, (a, b) in enumerate(zip(pts, pts[1:]))
               if b <= a or b - a not in (math.floor(step), math.ceil(step))]
        errors = [p - pts[0] - i * step for i, p in enumerate(pts)]
        # All frames must share a quantization phase; per-interval tolerance alone permits drift.
        spread = max(errors) - min(errors)
    except (ValueError, TypeError, KeyError, IndexError, ZeroDivisionError):
        return name, False, "missing or invalid frame timestamps or time base"
    return (name, complete and not bad and spread <= 1,
            f"{len(pts)} frames; declared {count}; schedule error span {float(spread):.6g} ticks; "
            f"{len(bad)} bad intervals (index, seconds): {bad[:4]}")


def footage_part(ctx, v):
    man = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
    src = [i for i in man.get("inputs", []) if isinstance(i, dict) and i.get("role") == "source-footage"]
    bad = []
    for i in src:
        p = (ctx.path(daylib.rel(v)) / str(i.get("path", ""))).resolve()
        pr = checklib.probe(ctx, p) if p.is_file() else None
        if not pr or not checklib.video_stream(pr):
            bad.append(f"{i.get('path')}: not a readable video")
        elif ctx.sha(p) != i.get("sha256"):
            bad.append(f"{i.get('path')}: changed")
    return (f"{v} the manifest names the original footage (role source-footage), ffprobe reads a video stream in it and it re-hashes",
            bool(src) and not bad, f"{len(src)} footage inputs; {bad}")


def watermark_part(ctx, v, tmp):
    name = f"{v} no watermark: whole-frame OCR on every decoded frame and enlarged corner OCR at 3 times"
    f = daylib.rel(v, "final-9x16.mp4")
    pr = checklib.probe(ctx, f) or {}
    tags = [str(x) for s in [pr.get("format", {})] + pr.get("streams", []) for x in (s.get("tags") or {}).values()]
    tag_hits = [m.group(0) for t in tags if (m := MARK.search(t))]
    dur = float((pr.get("format") or {}).get("duration", 0) or 0)
    if not pr or not math.isfinite(dur) or dur <= 0:
        return name, False, "missing video or invalid duration"
    c = ctx.sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames",
                "-show_entries", "stream=nb_read_frames", "-of", "json", str(ctx.path(f))], timeout=120)
    try:
        count = int(json.loads(c.out)["streams"][0]["nb_read_frames"]) if c.ok else 0
    except (ValueError, TypeError, KeyError, IndexError):
        count = 0
    frames = tmp / f"{v}-frames"
    frames.mkdir()
    c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-xerror", "-y", "-i", str(ctx.path(f)),
                "-map", "0:v:0", "-vf", "scale=iw*2:-1,format=gray", "-fps_mode", "passthrough",
                "-start_number", "0", str(frames / "%06d.png")], timeout=300, cache=False)
    pngs = sorted(frames.glob("*.png"))
    if not c.ok or count <= 0 or len(pngs) != count:
        return name, False, f"frame decode failed or incomplete: {len(pngs)} extracted; {count} probed"
    hits, fails = [], []
    for t in (1.0, round(dur / 2, 2), max(0.0, round(dur - 0.5, 2))):
        for k, crop in CORNERS.items():
            png = tmp / f"{v}-{k}-{t}.png"
            c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", f"{t}", "-i", str(ctx.path(f)), "-frames:v", "1",
                        "-vf", f"{crop},scale=iw*2:-1,format=gray", str(png)], timeout=60, cache=False)
            o = ctx.sh([TESS, str(png), "-", "--psm", "11"], timeout=60, cache=False) if c.ok and png.is_file() else None
            if o is None or not o.ok:
                fails.append(f"{k}@{t}")
                continue
            m = MARK.search(o.out)
            if m:
                hits.append(f"{k}@{t}:{m.group(0)}")
    for i, png in enumerate(pngs):
        o = ctx.sh([TESS, str(png), "-", "--psm", "11"], timeout=90, cache=False)
        if not o.ok:
            fails.append(f"frame {i}")
            continue
        m = MARK.search(o.out)
        if m:
            hits.append(f"frame {i}:{m.group(0)}")
    return (name, not hits and not fails,
            f"{count} decoded frames read; metadata hints {tag_hits}; visual hits {hits[:8]}; failed reads {fails[:8]}")


def run(ctx):
    parts = []
    vs = daylib.versions(ctx)
    parts.append(("Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured)", "v1" in vs and "v2" in vs, str(vs)))
    tmp = checklib.tempdir("d1-")
    try:
        for v in vs:
            parts.extend(daylib.container_parts(ctx, v))
            parts.append(cadence_part(ctx, v))
            parts.append(footage_part(ctx, v))
            parts.append(watermark_part(ctx, v, tmp))
            parts.append(daylib.qc_part(ctx, v, "D1"))
    finally:
        checklib.rmtree(tmp)
    return ctx.all_of(parts)

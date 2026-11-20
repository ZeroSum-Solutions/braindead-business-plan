"""D1: the final's container, measured here with ffprobe on every version; proxy size; original footage unchanged.
No watermark: this check probes the encoder and metadata tags itself and OCRs the four corners of sampled frames for editor or
stock-library marks (tesseract run here; a failed extract or OCR fails the part)."""
import re

from verify import checklib, daylib

TESS = "/opt/homebrew/bin/tesseract"
MARK = re.compile(r"\b(capcut|inshot|kinemaster|filmora|wondershare|veed|clipchamp|canva|splice|vllo|powerdirector|videoleap|"
                  r"tiktok|made with|watermark|shutterstock|getty ?images|istock|envato|storyblocks|pond5|adobe ?stock)\b", re.I)
# P06-W10: a mark need not sit in a corner, so full frames are read at 7 times against the vendor-only list (captions hold
# handles and .com text, which the corner list would wrongly flag).
FULL_TIMES = (0.5, 3.0, 6.0, 9.0, 12.0, 15.0, 18.0)
CORNERS = {"tl": "crop=540:320:0:0", "tr": "crop=540:320:540:0", "bl": "crop=540:320:0:1600", "br": "crop=540:320:540:1600"}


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
    f = daylib.rel(v, "final-9x16.mp4")
    pr = checklib.probe(ctx, f) or {}
    tags = [str(x) for s in [pr.get("format", {})] + pr.get("streams", []) for x in (s.get("tags") or {}).values()]
    tag_hits = [t for t in tags if MARK.search(t)]
    dur = float((pr.get("format") or {}).get("duration", 0) or 0)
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
    for t in [x for x in FULL_TIMES if x < dur - 0.1]:
        png = tmp / f"{v}-full-{t}.png"
        c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", f"{t}", "-i", str(ctx.path(f)), "-frames:v", "1",
                    "-vf", "scale=iw*2:-1,format=gray", str(png)], timeout=60, cache=False)
        o = ctx.sh([TESS, str(png), "-", "--psm", "11"], timeout=90, cache=False) if c.ok and png.is_file() else None
        if o is None or not o.ok:
            fails.append(f"full@{t}")
            continue
        m = MARK.search(o.out)
        if m:
            hits.append(f"full@{t}:{m.group(0)}")
    return (f"{v} no watermark: no editor or stock mark in the container tags, in OCR of the four corners at 3 sampled times, or in OCR of the whole frame at up to 7 sampled times (run here)",
            bool(pr) and dur > 0 and not tag_hits and not hits and not fails, f"tag hits {tag_hits}; corner hits {hits}; failed reads {fails}")


def run(ctx):
    parts = []
    vs = daylib.versions(ctx)
    parts.append(("Day 1 has the v1 and v2 pack folders (rubric: D checks run on v1 and v2; every version present is measured)", "v1" in vs and "v2" in vs, str(vs)))
    tmp = checklib.tempdir("d1-")
    try:
        for v in vs:
            parts.extend(daylib.container_parts(ctx, v))
            parts.append(footage_part(ctx, v))
            parts.append(watermark_part(ctx, v, tmp))
            parts.append(daylib.qc_part(ctx, v, "D1"))
    finally:
        checklib.rmtree(tmp)
    return ctx.all_of(parts)

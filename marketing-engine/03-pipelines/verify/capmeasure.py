"""Independent caption measurements for the Day 1 renders (RUBRIC D3). The verifier reads the final video and captions.vtt
itself; it does not take the pack's qc.json `pass` fields on trust (a producer can edit them). It measures, from the
video bytes:
  - safe zone: the caption text box of each sampled frame lies inside the caption band;
  - font size: the tallest one-line caption is 56 px or more at 1080 wide;
  - contrast: caption text (5th-percentile luminance of its pixels) against the 95th-percentile background luminance
    around the box is 4.5:1 or better (WCAG ratio);
  - timing: each caption cue that follows a pause starts within 200 ms of the first voiced audio frame after the pause
    (median 80 ms or less), measured on a 10 ms loudness curve of the render's own audio.
Frames and audio are decoded with ffmpeg, once per version, into a temporary folder that is removed afterwards."""
from __future__ import annotations

import re
import statistics
from pathlib import Path

import numpy as np
from PIL import Image

from . import checklib

BAND = (120, 780, 1000, 1248)      # x0, x1, y0, y1 of the caption band at 1080x1920 (the pinned safe zone)
BAND_TOL = 6                       # px of anti-aliasing slack on the box edge
MIN_FONT_PX = 56
MIN_CONTRAST = 4.5
TEXT_LUM = 0.20                    # relative luminance above which a pixel in the band counts as caption ink
MAX_FRAMES = 24
ONSET_P95_S, ONSET_MEDIAN_S = 0.200, 0.080


def _lin(c: np.ndarray) -> np.ndarray:
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def lum(img: np.ndarray) -> np.ndarray:
    a = img.astype(np.float64) / 255.0
    return 0.2126 * _lin(a[..., 0]) + 0.7152 * _lin(a[..., 1]) + 0.0722 * _lin(a[..., 2])


def _dilate(m: np.ndarray, r: int) -> np.ndarray:
    out = m.copy()
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            if dy or dx:
                out |= np.roll(np.roll(m, dy, axis=0), dx, axis=1)
    return out


def box_stats(L: np.ndarray) -> dict | None:
    """Caption ink box, one-line height, row groups and contrast in one frame's luminance plane (1920x1080)."""
    y0, y1 = BAND[2], BAND[3] + 20
    band = L[y0:y1]
    mask = band > TEXT_LUM
    if int(mask.sum()) < 300:
        return None
    ys, xs = np.nonzero(mask)
    box = (int(xs.min()), int(ys.min()) + y0, int(xs.max()), int(ys.max()) + y0)
    rows = mask.sum(axis=1) > 2
    groups, start = 0, None
    for i, r in enumerate(list(rows) + [False]):
        if r and start is None:
            start = i
        if not r and start is not None:
            groups += 1 if (i - start) >= 8 else 0
            start = None
    px = max(8, 24)
    x0, x1 = max(0, box[0] - px), min(L.shape[1], box[2] + px)
    ya, yb = max(0, box[1] - px), min(L.shape[0], box[3] + px)
    region = L[ya:yb, x0:x1]
    ink = _dilate(region > TEXT_LUM, 4)          # anti-aliased glyph edges are not background
    bg = region[~ink]
    fg = L[box[1]:box[3] + 1, box[0]:box[2] + 1]
    fg = fg[fg > TEXT_LUM]
    if bg.size < 50 or fg.size < 50:
        return None
    bg95, fg5 = float(np.percentile(bg, 95)), float(np.percentile(fg, 5))
    return {"box": box, "height": box[3] - box[1] + 1, "rows": groups, "contrast": (fg5 + 0.05) / (bg95 + 0.05)}


def cues(vtt: str) -> list[tuple[float, float]]:
    out = []
    for m in re.finditer(r"(\d+):(\d\d):(\d\d\.\d+)\s+-->\s+(\d+):(\d\d):(\d\d\.\d+)", vtt):
        a = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))
        b = int(m.group(4)) * 3600 + int(m.group(5)) * 60 + float(m.group(6))
        out.append((a, b))
    return out


def loudness_curve(raw: bytes) -> np.ndarray:
    """RMS in dBFS of each 10 ms block of 16 kHz mono 16-bit audio."""
    x = np.frombuffer(raw[: len(raw) // 2 * 2], dtype="<i2").astype(np.float64) / 32768.0
    n = len(x) // 160
    if n == 0:
        return np.array([])
    blocks = x[: n * 160].reshape(n, 160)
    return 20 * np.log10(np.sqrt((blocks ** 2).mean(axis=1)) + 1e-9)


def onset_offsets(cs: list[tuple[float, float]], db: np.ndarray) -> list[float]:
    """For each cue that starts after at least 150 ms of silence: its start minus the first voiced block at or after
    that pause begins (seconds, signed). The voiced level is 20 dB under the file's loud level (95th percentile)."""
    if db.size == 0:
        return []
    thr = float(np.percentile(db, 95)) - 20.0
    voiced = db > thr
    out = []
    for a, _b in cs:
        i = int(round(a * 100))
        if i >= len(voiced):
            continue
        lo = max(0, i - 15)
        if voiced[lo:i].any():           # speech runs into the cue start: no pause to measure against
            continue
        j = i - 15 if i - 15 >= 0 else 0
        k = next((x for x in range(max(j, 0), min(len(voiced), i + 60)) if voiced[x]), None)
        if k is not None:
            out.append(a - k / 100.0)
    return out


def measure(ctx, v: str, rel_final: str, rel_vtt: str) -> dict:
    """Measure one version. Returns {ok, why, frames, ...}; `ok` is False with `why` when anything could not be measured."""
    cs = cues(ctx.text(rel_vtt))
    if not cs:
        return {"ok": False, "why": "no cue in captions.vtt"}
    pick = cs if len(cs) <= MAX_FRAMES else [cs[int(i * (len(cs) - 1) / (MAX_FRAMES - 1))] for i in range(MAX_FRAMES)]
    tmp = checklib.tempdir("capmeasure-")
    try:
        final = str(ctx.path(rel_final))
        frames, outside, none = [], [], []
        for n, (a, b) in enumerate(pick):
            png = tmp / f"f{n}.png"
            r = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", f"{(a + b) / 2:.3f}", "-i", final, "-frames:v", "1", str(png)],
                       timeout=60, cache=False)
            if not r.ok or not png.is_file():
                return {"ok": False, "why": f"could not decode a frame at {(a + b) / 2:.2f}s"}
            img = np.asarray(Image.open(png).convert("RGB"))
            if img.shape[:2] != (1920, 1080):
                return {"ok": False, "why": f"frame size {img.shape[1]}x{img.shape[0]}, not 1080x1920"}
            st = box_stats(lum(img))
            if st is None:
                none.append(round((a + b) / 2, 2))
                continue
            x0, y0, x1, y1 = st["box"]
            if x0 < BAND[0] - BAND_TOL or x1 > BAND[1] + BAND_TOL or y0 < BAND[2] - BAND_TOL or y1 > BAND[3] + BAND_TOL:
                outside.append((round((a + b) / 2, 2), st["box"]))
            frames.append(st)
        raw = tmp / "a.raw"
        ar = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", final, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", str(raw)],
                    timeout=120, cache=False)
        if not ar.ok or not raw.is_file():
            return {"ok": False, "why": "could not decode the audio"}
        offs = onset_offsets(cs, loudness_curve(raw.read_bytes()))
    finally:
        checklib.rmtree(tmp)
    one = [f["height"] for f in frames if f["rows"] == 1]
    worst = min((f["contrast"] for f in frames), default=0.0)
    ab = sorted(abs(o) for o in offs)
    p95 = ab[min(len(ab) - 1, int(0.95 * len(ab)))] if ab else None
    med = statistics.median(ab) if ab else None
    res = {
        "ok": True, "frames": len(frames), "no_caption_frames": none, "outside": outside, "tallest_one_line": max(one) if one else 0,
        "worst_contrast": round(worst, 2), "onsets": len(ab), "onset_median": med, "onset_p95": p95,
    }
    res["safe_zone"] = bool(frames) and not none and not outside
    res["font"] = res["tallest_one_line"] >= MIN_FONT_PX
    res["contrast"] = bool(frames) and worst >= MIN_CONTRAST
    res["timing"] = len(ab) >= 3 and p95 is not None and p95 <= ONSET_P95_S and med is not None and med <= ONSET_MEDIAN_S
    return res

"""Measure the rendered PNG itself: text contrast against whatever sits behind the text (gradients, glows and
graphics included), and the text OCR reads from it.

CSS colours lie (an `rgba(250,250,250,0.01)` run has a fine CSS contrast and is invisible). The pixels do not.
Stdlib only: ffmpeg decodes the PNG to raw RGB, tesseract reads text.
"""
from __future__ import annotations

import math
from functools import lru_cache
from pathlib import Path

from . import procs

PAD = 6               # px of background ring measured around a text run
MAX_SAMPLES = 24000   # pixels looked at inside one run (a stride thins big runs)
PERCENTILE = 0.97     # the text pixel is the one that stands out as much as the 97th percentile of the run


class PixelError(RuntimeError):
    pass


def decode_rgb(png: Path, size: tuple[int, int]) -> bytes:
    w, h = size
    r = procs.run(["ffmpeg", "-v", "error", "-i", str(png), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                  capture_output=True, text=False, timeout=60)
    if r.returncode != 0 or len(r.stdout) != w * h * 3:
        raise PixelError(f"cannot decode {Path(png).name} to {w}x{h} RGB ({(r.stderr or b'')[:120]!r})")
    return r.stdout


@lru_cache(maxsize=None)
def _lin_table() -> tuple[float, ...]:
    out = []
    for v in range(256):
        s = v / 255
        out.append(s / 12.92 if s <= 0.03928 else ((s + 0.055) / 1.055) ** 2.4)
    return tuple(out)


def luminance(rgb: tuple[int, int, int]) -> float:
    t = _lin_table()
    return 0.2126 * t[rgb[0]] + 0.7152 * t[rgb[1]] + 0.0722 * t[rgb[2]]


def ratio(a: float, b: float) -> float:
    hi, lo = max(a, b), min(a, b)
    return (hi + 0.05) / (lo + 0.05)


def _px(buf: bytes, w: int, x: int, y: int) -> tuple[int, int, int]:
    i = (y * w + x) * 3
    return buf[i], buf[i + 1], buf[i + 2]


def run_contrast(buf: bytes, size: tuple[int, int], rect: list[int]) -> dict:
    """Contrast of the text inside `rect` against the pixels just outside it. Returns the ratio and both colours."""
    w, h = size
    x0, y0, x1, y1 = rect
    x0, y0, x1, y1 = max(0, x0), max(0, y0), min(w, x1), min(h, y1)
    if x1 - x0 < 2 or y1 - y0 < 2:
        return {"ratio": None, "problem": "the text run has no area on the image (clipped or off the canvas)"}
    # background: the ring of pixels around the run, median per channel (a glow behind the text counts)
    ring = []
    rx0, ry0, rx1, ry1 = max(0, x0 - PAD), max(0, y0 - PAD), min(w, x1 + PAD), min(h, y1 + PAD)
    step_r = max(1, (rx1 - rx0) // 120)
    for x in range(rx0, rx1, step_r):
        ring.append(_px(buf, w, x, ry0))
        ring.append(_px(buf, w, x, ry1 - 1))
    step_c = max(1, (ry1 - ry0) // 120)
    for y in range(ry0, ry1, step_c):
        ring.append(_px(buf, w, rx0, y))
        ring.append(_px(buf, w, rx1 - 1, y))
    bg = tuple(sorted(c[i] for c in ring)[len(ring) // 2] for i in range(3))
    lbg = luminance(bg)
    area = (x1 - x0) * (y1 - y0)
    stride = max(1, int(math.sqrt(area / MAX_SAMPLES)))
    scored = []
    for y in range(y0, y1, stride):
        for x in range(x0, x1, stride):
            p = _px(buf, w, x, y)
            scored.append((ratio(luminance(p), lbg), p))
    scored.sort(key=lambda t: t[0])
    best = scored[min(len(scored) - 1, int(len(scored) * PERCENTILE))]
    return {"ratio": round(best[0], 3), "background": list(bg), "text_pixel": list(best[1])}


def ocr_text(png: Path) -> str:
    """Words tesseract reads from the PNG (sparse-text mode). Raises PixelError when tesseract is missing."""
    r = procs.run(["tesseract", str(png), "-", "--psm", "11"], timeout=120)
    if r.returncode != 0:
        raise PixelError(f"tesseract failed on {Path(png).name}: {(r.stderr or '')[-120:].strip()}")
    return r.stdout

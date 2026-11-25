"""Pixel measurements for QC. Runs as a `uv run --with pillow --with numpy` child (the engine itself is stdlib only).

    python pixels.py captions <video> <times.json> <x0,y0,x1,y1>   -> JSON on stdout

For each time it grabs one frame, finds the white caption text (all channels at or above 235) inside the search
region, and reports the text bounding box, the number of text rows, and the WCAG contrast of white text against the
background around it (a conservative 95th percentile of the background's relative luminance, text and its
anti-aliased halo excluded).
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

TEXT_MIN = 235
ACCENT = np.array([132.0, 125.0, 255.0], dtype=np.float32)   # 05-brand accent #847dff


def lin(c: np.ndarray) -> np.ndarray:
    c = c / 255.0
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def rel_lum(rgb: np.ndarray) -> np.ndarray:
    return 0.2126 * lin(rgb[..., 0]) + 0.7152 * lin(rgb[..., 1]) + 0.0722 * lin(rgb[..., 2])


def grab(video: str, t: float, dst: Path) -> None:
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", video, "-frames:v", "1",
                    "-vf", "setsar=1", str(dst)], check=True, env=dict(os.environ))   # this child was started with the cleaned environment (qc.checks._run); ffmpeg gets exactly that


def dilate(mask: np.ndarray, r: int) -> np.ndarray:
    out = mask.copy()
    for dy in range(-r, r + 1, 2):
        for dx in range(-r, r + 1, 2):
            out |= np.roll(np.roll(mask, dy, 0), dx, 1)
    return out


def row_groups(mask: np.ndarray, gap: int = 8) -> int:
    rows = np.where(mask.any(axis=1))[0]
    if rows.size == 0:
        return 0
    return 1 + int((np.diff(rows) > gap).sum())


def captions(video: str, times: list[float], region: tuple[int, int, int, int]) -> list[dict]:
    x0, y0, x1, y1 = region
    out = []
    with tempfile.TemporaryDirectory() as td:
        for t in times:
            p = Path(td) / "f.png"
            grab(video, t, p)
            im = np.asarray(Image.open(p).convert("RGB")).astype(np.float32)
            crop = im[y0:y1, x0:x1]
            white = (crop >= TEXT_MIN).all(axis=2)
            accent = np.sqrt(((crop - ACCENT) ** 2).sum(axis=2)) < 70.0      # the one emphasised word is brand violet, not white
            # white, brand violet, and the tints between them while a word fades from one to the other
            text = white | accent | (rel_lum(crop) >= 0.22)
            if text.sum() < 40:
                out.append({"t": t, "text_px": int(text.sum()), "bbox": None, "rows": 0, "bg_lum_p95": None, "contrast": None,
                            "fg_lum_p5": None, "contrast_white": None, "violet_px": 0})
                continue
            ys, xs = np.where(text)
            bbox = [int(xs.min()) + x0, int(ys.min()) + y0, int(xs.max()) + x0 + 1, int(ys.max()) + y0 + 1]
            halo = dilate(text, 7)
            near = np.zeros_like(text)
            near[max(0, ys.min() - 20): ys.max() + 20, max(0, xs.min() - 20): xs.max() + 20] = True
            bg = near & ~halo
            lum = rel_lum(crop)[bg]
            p95 = float(np.percentile(lum, 95)) if lum.size else 0.0
            # the foreground is white or brand violet: use the darkest 5% of the solid text pixels, so the violet word counts at
            # its own luminance (0.27) and not as white
            core = white | accent
            core_lum = rel_lum(crop)[core]
            fg = float(np.percentile(core_lum, 5)) if core_lum.size >= 20 else 1.0
            out.append({"t": t, "text_px": int(text.sum()), "bbox": bbox, "rows": row_groups(text),
                        "bg_lum_p95": round(p95, 4), "fg_lum_p5": round(fg, 4), "contrast": round((fg + 0.05) / (p95 + 0.05), 2),
                        "contrast_white": round(1.05 / (p95 + 0.05), 2), "violet_px": int(accent.sum())})
    return out


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "captions":
        reg = tuple(int(v) for v in sys.argv[4].split(","))
        print(json.dumps(captions(sys.argv[2], json.loads(Path(sys.argv[3]).read_text()), reg)))
    else:
        raise SystemExit(f"unknown mode {mode}")

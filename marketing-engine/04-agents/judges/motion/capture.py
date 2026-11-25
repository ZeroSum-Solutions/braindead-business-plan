"""Rebuild the motion type's anchors (private) and slop controls (local) for the blind judge panel.

Anchors: three contact sheets in the same layout as `06-templates/motion/_reports/contact-sheet.png`: one row per
animation, five frames per row at 0/25/50/75/100% of its run. Each row is cut from the recording that a shipped iOS app's
motion shot on 60fps.design links (the shot page's own VideoObject `contentUrl`). The recordings and sheets stay in the
git-ignored `anchors-private/` and are never redistributed (internal study only).
Slop controls: three sheets of the same layout drawn here (generic fade-in text on gradients, dense low-contrast, default
template). Run: `python3 04-agents/judges/motion/capture.py` from the engine root. Needs ffmpeg, ffprobe, Pillow, network.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
FRAME = (250, 444)
GAP = 6
PCTS = (0, 25, 50, 75, 100)
SETS = {
    "anchor-a": ["mymind-onboarding-story", "particle-news-step-check-animation",
                 "shuteye-health-risks-analysis-animation", "one-year-dark-mode-toggle-interaction"],
    "anchor-b": ["mirror-intro-scale-background-particle-animation", "walk-the-world-steps-on-map-path-animation",
                 "intowallet-onboarding-torch-focus-effect", "atlys-roadmap-path-animation"],
    "anchor-c": ["capwords-snap-mask-interaction", "finma-create-budgets-progress-text-onboarding-animation",
                 "ultrahuman-movement-score-pulse-animation", "mimo-onboarding-step-progress-animation"],
}


def fetch(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(req, timeout=60).read()


def video_url(slug: str) -> str:
    html = fetch(f"https://60fps.design/shots/{slug}").decode("utf-8", "replace")
    m = re.search(r'"contentUrl":\s*"(https://[^"]+\.mp4)"', html)
    if not m:
        raise SystemExit(f"no video on {slug}")
    return m.group(1)


def duration(p: Path) -> float:
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def row_from_video(mp4: Path) -> list[Image.Image]:
    d = duration(mp4)
    out = []
    with tempfile.TemporaryDirectory() as t:
        for i, pc in enumerate(PCTS):
            at = max(0.0, min(d - 0.05, d * pc / 100.0))
            f = Path(t) / f"{i}.png"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{at:.3f}", "-i", str(mp4), "-frames:v", "1", str(f)],
                           check=True)
            im = Image.open(f).convert("RGB")
            out.append(im.resize(FRAME, Image.LANCZOS))
    return out


def sheet(rows: list[list[Image.Image]]) -> Image.Image:
    w = len(PCTS) * FRAME[0] + (len(PCTS) - 1) * GAP
    h = len(rows) * FRAME[1] + (len(rows) - 1) * GAP
    s = Image.new("RGB", (w, h), (30, 30, 30))
    for r, row in enumerate(rows):
        for c, im in enumerate(row):
            s.paste(im, (c * (FRAME[0] + GAP), r * (FRAME[1] + GAP)))
    return s


def _font(size: int) -> ImageFont.ImageFont:
    for p in ("/System/Library/Fonts/Supplemental/Times New Roman.ttf", "/System/Library/Fonts/Helvetica.ttc"):
        if Path(p).is_file():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def _slop_row(kind: str, n: int) -> list[Image.Image]:
    row = []
    for pc in PCTS:
        im = Image.new("RGB", FRAME, (255, 255, 255))
        d = ImageDraw.Draw(im)
        a = pc / 100.0
        if kind == "gradient-fade":                    # purple gradient, generic words, a plain linear fade
            for y in range(FRAME[1]):
                t = y / FRAME[1]
                d.line([(0, y), (FRAME[0], y)], fill=(int(110 + 90 * t), int(60 + 40 * t), int(220 - 40 * t)))
            col = tuple(int(c0 + (255 - c0) * a) for c0 in (140, 90, 230))
            d.text((20, 170), ["Unlock your", "full potential", "Level up", "Be unstoppable"][n % 4], fill=col, font=_font(30))
            d.text((20, 230), "Learn more", fill=col, font=_font(20))
        elif kind == "dense-low-contrast":             # dense small light-grey text, no hierarchy, all appear at once
            im = Image.new("RGB", FRAME, (246, 246, 244))
            d = ImageDraw.Draw(im)
            for ln in range(26):
                d.text((10, 10 + ln * 16), "lorem ipsum dolor sit amet consectetur adipiscing elit sed do", fill=(205, 205, 200), font=_font(11))
        else:                                          # default template: logo box, headline, bullets, blue button
            d.rectangle([20, 20, 70, 60], outline=(0, 0, 0))
            d.text((90, 30), "LOGO", fill=(0, 0, 0), font=_font(16))
            x = int(FRAME[0] * (1 - a) * -1)
            d.text((20 + x, 110), "Our Company", fill=(0, 0, 0), font=_font(26))
            for b in range(3):
                d.text((30 + x, 170 + b * 24), f"- Point {b + 1}", fill=(0, 0, 0), font=_font(14))
            d.rectangle([20, 300, 120, 330], fill=(0, 100, 220))
            d.text((34, 306), "Click here", fill=(255, 255, 255), font=_font(13))
        row.append(im)
    return row


def main() -> int:
    priv = HERE / "anchors-private"
    priv.mkdir(exist_ok=True)
    for name, slugs in SETS.items():
        rows = []
        for slug in slugs:
            mp4 = priv / f"{slug}.mp4"
            if not mp4.is_file():
                mp4.write_bytes(fetch(video_url(slug)))
            rows.append(row_from_video(mp4))
        sheet(rows).save(priv / f"{name}.png")
        print("wrote", priv / f"{name}.png")
    slop = HERE / "slop"
    slop.mkdir(exist_ok=True)
    for n, kind in enumerate(("gradient-fade", "dense-low-contrast", "default-template"), 1):
        sheet([_slop_row(kind, r) for r in range(4)]).save(slop / f"slop-{n}.png")
        print("wrote", slop / f"slop-{n}.png")
    return 0


if __name__ == "__main__":
    sys.exit(main())

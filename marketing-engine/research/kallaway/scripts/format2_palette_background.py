"""One rule, four reels: rescore Joseph's palette and background fundamentals for format 2.
Run: uv run --with pillow --with numpy python scripts/format2_palette_background.py
Needs ffmpeg. Reads top-videos/instagram/<id>.mp4, samples 1 frame per second into a temp dir,
writes nothing to the project.

Zone measured: the top 60% of the frame (above the speaker card).
Frames are scaled to 720 px wide. Ground block = 40x40 px block with luma range < 28.
Dark graphic frame = at least 35% of the zone's blocks are ground blocks with mean luma < 16
  (a full-screen face shot has a dim room behind it, not a near-black ground, so it drops out).
Light graphic frame = at least 35% of blocks are ground blocks with mean luma > 150.
BACKGROUND rule: a ground is "textured" when the median luma std dev of its ground blocks is >= 1.0
  (dots, grid or half-tone); below that it is flat.
PALETTE measure: a pixel counts as coloured when it is saturated (S > 0.55 and V > 0.40). The
  script reports red (hue <= 15 or >= 345 deg), green (80-165 deg) and other coloured pixels, each
  as a percentage of ALL pixels in the cropped zone (the top 60% of the frame), not of the coloured
  pixels. A frame "has" a colour when that colour covers more than 0.3% of the zone. This counts
  pixels inside embedded reel thumbnails too, so the final palette call also needs a look at the
  frames (see PLAYBOOK.md 4.7).
Both thresholds matter: a block must pass the ground test (luma range < 28) before its mean luma
  can make the frame dark (< 16) or light (> 150), and a frame needs 35% such blocks to be scored.
"""
import colorsys, glob, os, subprocess, sys, tempfile
import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDS = ["De_5mQ0R8PE", "DdEPZQSOsx2", "Db-zJhiuXP3", "DdJW4CIOK6H"]


def analyse(path):
    im = Image.open(path).convert("RGB")
    a = np.asarray(im).astype(np.float32)
    h = int(a.shape[0] * 0.60)
    z = a[:h]
    luma = 0.299 * z[..., 0] + 0.587 * z[..., 1] + 0.114 * z[..., 2]
    B = 40
    sds, means = [], []
    nb = 0
    for y in range(0, luma.shape[0] - B + 1, B):
        for x in range(0, luma.shape[1] - B + 1, B):
            blk = luma[y:y + B, x:x + B]
            nb += 1
            if blk.max() - blk.min() < 28:
                sds.append(float(blk.std()))
                means.append(float(blk.mean()))
    dk = [s for s, m in zip(sds, means) if m < 16]
    lt = [s for s, m in zip(sds, means) if m > 150]
    kind = "dark" if len(dk) / nb >= 0.35 else ("light" if len(lt) / nb >= 0.35 else "other")
    use = dk if kind == "dark" else lt
    um = [m for m in means if (m < 16 if kind == "dark" else m > 150)]
    hsv = np.asarray(Image.fromarray(z.astype(np.uint8)).convert("HSV")).astype(np.float32)
    hue = hsv[..., 0] * 360 / 255
    sat = (hsv[..., 1] / 255 > 0.55) & (hsv[..., 2] / 255 > 0.40)
    n = z.shape[0] * z.shape[1]
    red = float((sat & ((hue <= 15) | (hue >= 345))).sum()) / n * 100
    green = float((sat & (hue >= 80) & (hue <= 165)).sum()) / n * 100
    other = float(sat.sum()) / n * 100 - red - green
    return dict(kind=kind, sd=float(np.median(use)) if kind != "other" else None, mean=float(np.median(um)) if kind != "other" else None,
                red=red, green=green, other=other)


print(f"{'reel':13s} {'frames':>6s} {'graphic':>7s} | {'dark n':>6s} {'sd med':>6s} {'textured':>8s} {'luma':>5s} | {'light n':>7s} {'sd med':>6s} {'textured':>8s} | red>0.3% green>0.3% other>0.3% (share of graphic frames) | mean red% green% other%")
for vid in IDS:
    src = os.path.join(ROOT, "top-videos", "instagram", vid + ".mp4")
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(["ffmpeg", "-loglevel", "error", "-i", src, "-vf", "fps=1,scale=720:-2", os.path.join(td, "f_%04d.png")], check=True)
        fr = [analyse(p) for p in sorted(glob.glob(os.path.join(td, "f_*.png")))]
    dark = [f for f in fr if f["kind"] == "dark"]
    light = [f for f in fr if f["kind"] == "light"]
    g = dark + light
    def med(xs):
        return float(np.median(xs)) if len(xs) else float("nan")
    def share(xs, fn):
        return sum(1 for x in xs if fn(x)) / len(xs) * 100 if xs else float("nan")
    print(f"{vid:13s} {len(fr):6d} {len(g):7d} | {len(dark):6d} {med([f['sd'] for f in dark]):6.2f} {share(dark, lambda f: f['sd']>=1.0):7.0f}% {med([f['mean'] for f in dark]):5.1f} |"
          f" {len(light):7d} {med([f['sd'] for f in light]):6.2f} {share(light, lambda f: f['sd']>=1.0):7.0f}% |"
          f" {share(g, lambda f: f['red']>0.3):7.0f}% {share(g, lambda f: f['green']>0.3):9.0f}% {share(g, lambda f: f['other']>0.3):9.0f}%"
          f" | {np.mean([f['red'] for f in g]):5.2f} {np.mean([f['green'] for f in g]):5.2f} {np.mean([f['other'] for f in g]):5.2f}")

#!/usr/bin/env -S uv run --quiet --python 3.12 --with pillow python
"""Synthetic test clips for the footage blocks (match-push, presenter-split).

Every clip is made here from ffmpeg lavfi sources (testsrc2, smptehdbars, gradients, color) plus PIL-drawn
labels (this ffmpeg has no drawtext). No downloaded footage. Output goes to _shared/media/, which `mb stage`
links into every staged project as assets/media/.

  synth-screen-a.mp4   stand-in for a screen recording (testsrc2 + label), 1280x720, 5 s
  synth-screen-b.mp4   second screen (SMPTE HD bars + label), 1280x720, 5 s
  synth-presenter.mp4  stand-in for the presenter camera (moving gradient + silhouette + label), 1280x720, 5 s
  fixture-square-a.mp4 / fixture-square-b.mp4   static measurement fixtures: dark frame, one 400 px white square
                       centred on a 1920x1080 frame (b: a 400 px square too, on a different ground). Tests measure the
                       square's rendered width to read the match-push scale.
  fixture-solid-a.mp4 / fixture-solid-b.mp4     static solid fills (red / green) for the column test.
  fixture-alpha-b.webm  a VP9 clip with an alpha channel: fully transparent except one opaque 400 px white square, centred
                       (the wipe test lays it over clip A to prove A does not show through a transparent B).
  fixture-edge-a.mp4 / fixture-edge-b.mp4       saturated grounds (a blue, b orange: both far from the canvas colour and
                       from each other) with the source frame number in an 8-bit code of white cells across the centre
                       (cell i at x = 480 + 120 i, y 480-600; bit i of the frame index). Tests read which source frame
                       shows and whether the canvas or clip A shows at the frame edges.

Usage: make_synth_media.py [outdir]
"""
import subprocess, sys, tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / "_shared" / "media"
FONT = Path(__file__).resolve().parents[3] / "05-brand" / "fonts"
ENC = ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30", "-an", "-movflags", "+faststart"]


def font(size):
    for f in ("RobotoMono.woff2", "Inter.woff2"):
        try:
            return ImageFont.truetype(str(FONT / f), size)
        except Exception:
            pass
    return ImageFont.load_default(size)


def label_png(path, w, h, text, sub=None, silhouette=False):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if silhouette:   # a plain head-and-shoulders shape, so the presenter column reads as a person at a glance
        cx = w // 2
        d.ellipse([cx - 120, h * 0.22, cx + 120, h * 0.22 + 260], fill=(20, 20, 28, 235))
        d.rounded_rectangle([cx - 300, h * 0.62, cx + 300, h + 80], radius=180, fill=(20, 20, 28, 235))
    f = font(44)
    tw = d.textlength(text, font=f)
    d.rounded_rectangle([40, 40, 40 + tw + 48, 40 + 76], radius=10, fill=(5, 5, 5, 210))
    d.text((64, 52), text, font=f, fill=(250, 250, 250, 255))
    if sub:
        d.text((64, 128), sub, font=font(28), fill=(250, 250, 250, 220))
    im.save(path)


def run(args):
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *args], check=True)


def overlay_clip(src, png, out, dur=5, crf="30"):
    run(["-f", "lavfi", "-i", src, "-i", str(png), "-filter_complex", "[0:v][1:v]overlay=0:0,format=yuv420p",
         "-t", str(dur), "-crf", crf, "-preset", "veryfast", "-g", "30", *ENC, str(out)])


EDGE_GROUND = {"a": (40, 90, 216), "b": (224, 122, 30)}
CODE_X0, CODE_Y0, CODE_CELL, CODE_BITS = 480, 480, 120, 8


def edge_clip(tmp, name, out, frames=180):
    """Numbered frames: the ground colour plus the frame index as 8 white cells (1 = white), all-intra."""
    seq = tmp / f"edge-{name}"
    seq.mkdir()
    for n in range(frames):
        im = Image.new("RGB", (1920, 1080), EDGE_GROUND[name])
        d = ImageDraw.Draw(im)
        for i in range(CODE_BITS):
            if n >> i & 1:
                x = CODE_X0 + i * CODE_CELL
                d.rectangle([x + 10, CODE_Y0 + 10, x + CODE_CELL - 11, CODE_Y0 + CODE_CELL - 11], fill=(255, 255, 255))
        im.save(seq / f"{n:04d}.png")
    run(["-framerate", "30", "-i", str(seq / "%04d.png"), "-vf", "format=yuv420p", "-crf", "16", "-g", "1", *ENC, str(out)])


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="synth-") as t:
        make(Path(t))
    for p in sorted([*OUT.glob("*.mp4"), *OUT.glob("*.webm")]):
        print(f"{p}  {p.stat().st_size // 1024} KB")


def make(tmp):
    W, H = 1280, 720
    label_png(tmp / "a.png", W, H, "SCREEN A", "synthetic test clip")
    overlay_clip(f"testsrc2=size={W}x{H}:rate=30", tmp / "a.png", OUT / "synth-screen-a.mp4")
    label_png(tmp / "b.png", W, H, "SCREEN B", "synthetic test clip")
    overlay_clip(f"smptehdbars=size={W}x{H}:rate=30", tmp / "b.png", OUT / "synth-screen-b.mp4")
    label_png(tmp / "p.png", W, H, "PRESENTER CAM", silhouette=True)
    overlay_clip(f"gradients=size={W}x{H}:rate=30:c0=0x3a2f8f:c1=0x1d6fa8:c2=0x6b4fd0:n=3:speed=0.02:seed=7",
                 tmp / "p.png", OUT / "synth-presenter.mp4")
    # static fixtures (6 s, all-intra so every frame is the same picture)
    for name, ground in (("a", "0x101018"), ("b", "0x181010")):
        run(["-f", "lavfi", "-i", f"color=c={ground}:s=1920x1080:r=30:d=6",
             "-vf", "drawbox=x=760:y=340:w=400:h=400:color=white:t=fill,format=yuv420p",
             "-crf", "18", "-g", "1", *ENC, str(OUT / f"fixture-square-{name}.mp4")])
    for name, c in (("a", "0xd03030"), ("b", "0x30c050")):
        run(["-f", "lavfi", "-i", f"color=c={c}:s=1280x720:r=30:d=6", "-crf", "30", "-g", "30", *ENC,
             str(OUT / f"fixture-solid-{name}.mp4")])
    for name in ("a", "b"):
        edge_clip(tmp, name, OUT / f"fixture-edge-{name}.mp4")
    alpha_clip(tmp, OUT / "fixture-alpha-b.webm")


def alpha_clip(tmp, out):
    """Transparent 1920x1080 with one opaque white 400 px square (VP9 yuva420p; libvpx-vp9 writes the alpha_mode tag). The
    frame comes from an RGBA PNG: ffmpeg's lavfi color source drops the alpha."""
    im = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
    ImageDraw.Draw(im).rectangle([760, 340, 1159, 739], fill=(255, 255, 255, 255))
    png = tmp / "alpha-square.png"
    im.save(png)
    run(["-loop", "1", "-framerate", "30", "-i", str(png), "-t", "6",
         "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-auto-alt-ref", "0", "-b:v", "0", "-crf", "30", "-an", str(out)])


if __name__ == "__main__":
    main()

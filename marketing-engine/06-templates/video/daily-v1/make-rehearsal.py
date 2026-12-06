#!/usr/bin/env -S uv run --quiet --python 3.12 --with pillow python
"""Make the rehearsal footage: real build output, drawn as a terminal and scrolled.

Source: 06-templates/motion/_reports/check-all.txt, the real `hyperframes check` output for every block
(written by `mb check`). The 16:9 footage blocks (FOOTAGE in _tools/mb) are skipped, so the footage shows the twelve 9:16
blocks. Only its result lines are kept. They are DRAWN with Pillow in a terminal style and
scrolled for 21 s: this is not a screen recording of a terminal window, and no claim about a "first try" is made.
No person. Label: internal_rehearsal. Replace with phone footage: `build.py swap-footage <clip>`."""
import re, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ME = HERE.parent.parent.parent
src = (ME / "06-templates" / "motion" / "_reports" / "check-all.txt").read_text()
FOOTAGE = re.findall(r'"([a-z-]+)"', re.search(r"^FOOTAGE = \[([^\]\n]*)\]", (ME / "06-templates" / "motion" / "_tools" / "mb").read_text(), re.M).group(1))
lines = []
for blk in re.split(r"^===== ", src, flags=re.M)[1:]:
    name = blk.split(":")[0]
    if name in FOOTAGE:
        continue
    lines.append((f"$ npx hyperframes@0.9.70 check {name}", "cmd"))
    for l in blk.splitlines()[1:]:
        if "◇" in l:
            lines.append((l.rstrip(), "ok"))
    lines.append(("◇  Check passed" if "PASS" in blk.splitlines()[0] else "✗  Check failed", "hot"))
    lines.append(("", ""))
W, STEP = 1080, 52
H = max(1920 + 4200, len(lines) * STEP + 1920)
im = Image.new("RGB", (W, H), (11, 11, 11))
d = ImageDraw.Draw(im)
f = ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", 38)
fb = ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", 38, index=1)
col = {"cmd": (250, 250, 250), "ok": (155, 155, 155), "hot": (132, 125, 255), "": (0, 0, 0)}
y = 120
for t, k in lines:
    d.text((56, y), t[:44], font=fb if k in ("cmd", "hot") else f, fill=col[k])
    y += STEP
tall = HERE / "footage" / "_rehearsal-tall.png"
im.save(tall)
dest = HERE / "footage" / "rehearsal.mp4"
dur = 21
speed = 190
r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", "30", "-i", str(tall), "-t", str(dur),
                    "-vf", f"crop=1080:1920:0:'min(t*{speed},{H}-1920)',format=yuv420p", "-r", "30", "-an", "-c:v", "libx264", "-crf", "18", "-g", "30", "-keyint_min", "30", "-movflags", "+faststart", str(dest)],
                   capture_output=True, text=True)
if r.returncode:
    sys.exit(r.stderr[-500:])
tall.unlink()
print(dest, f"{dest.stat().st_size // 1024} KB", "internal_rehearsal")

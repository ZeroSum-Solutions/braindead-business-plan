"""Draw the real `hyperframes check` output of block hook-title as a terminal-style still.

Source of every line: 06-templates/motion/_reports/check-all.txt (written by `mb check`). Nothing is typed by hand:
if the report changes, this still changes. It is a drawing of captured output, not a screen recording of a terminal
window and not a person. Label: internal_rehearsal.
Run: uv run --with pillow python make_rehearsal_still.py <out.png>"""
import re, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

REPORT = Path(__file__).resolve().parents[1] / "_reports" / "check-all.txt"
out = sys.argv[1]
src = REPORT.read_text()
blk = [b for b in re.split(r"^===== ", src, flags=re.M)[1:] if b.startswith("hook-title:")]
if not blk:
    sys.exit("make_rehearsal_still: hook-title is missing from _reports/check-all.txt; run `mb check` first")
lines = [("$ npx hyperframes@0.9.70 check hook-title", "cmd"), ("", "")]
head = None
for l in blk[0].splitlines()[1:]:
    s = l.rstrip()
    if re.fullmatch(r"(Lint|Runtime|Layout|Motion|Contrast|Craft|Audio)", s):
        lines.append((s, "h"))
    elif s.lstrip().startswith(("\u25c7", "\u2139", "\u26a0")) and len(s) < 90:
        lines.append((s, "ok"))
    elif s.startswith("\u25c7  Check"):
        lines += [("", ""), (s, "hot")]
W, H = 1600, 1000
im = Image.new("RGB", (W, H), (11, 11, 11))
d = ImageDraw.Draw(im)
f = ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", 40)
fb = ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", 40, index=1)
col = {"cmd": (250, 250, 250), "h": (155, 155, 155), "ok": (250, 250, 250), "hot": (132, 125, 255), "": (0, 0, 0)}
y = 48
for t, k in lines[:19]:
    d.text((64, y), t, font=fb if k in ("cmd", "hot") else f, fill=col[k])
    y += 48
im.save(out)
print(out, im.size, "drawn from", REPORT.name)

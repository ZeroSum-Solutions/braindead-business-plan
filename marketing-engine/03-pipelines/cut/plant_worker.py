"""Make a 1080x1920 transparent overlay with one dark box and one line of monospaced text, for the seeded tests.
Runs under `uv run --with pillow` (the engine itself is standard library only).

    plant_worker.py <out.png> <text> [y] [size]
"""
from __future__ import annotations

import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
MENLO = "/System/Library/Fonts/Menlo.ttc"


def main() -> int:
    out, text = sys.argv[1], sys.argv[2]
    y = int(sys.argv[3]) if len(sys.argv) > 3 else 700
    size = int(sys.argv[4]) if len(sys.argv) > 4 else 40
    font = ImageFont.truetype(MENLO, size)
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    l, t, r, b = d.textbbox((0, 0), text, font=font)
    w, h = r - l, b - t
    x = max(24, (W - w) // 2)
    d.rectangle([x - 22, y - 18, x + w + 22, y + h + 22], fill=(14, 14, 18, 255))
    d.text((x - l, y - t), text, font=font, fill=(236, 236, 240, 255))
    img.save(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

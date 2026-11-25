"""P05-W1: block text must sit inside safe-zones.json adopted.content_bands.

Pixel test on the settled frames (50, 75, 100 percent) each block already renders.
Bright text pixels (luminance > 150; the blue glow orb stays below about 70) outside
the stepped content bands count as a breach. A handful of anti-aliased edge pixels is
tolerated.
"""
import json
from pathlib import Path

import pytest

np = pytest.importorskip("numpy")
Image = pytest.importorskip("PIL.Image")

MOTION = Path(__file__).resolve().parents[1]
ENGINE = MOTION.parents[1]
BANDS = json.loads((ENGINE / "05-brand" / "safe-zones.json").read_text())["adopted"]["content_bands"]
BLOCKS = sorted(p.name for p in MOTION.iterdir() if (p / "block.html").exists())
TOLERANCE = 40


@pytest.mark.parametrize("block", BLOCKS)
def test_settled_text_stays_inside_content_bands(block):
    assert BLOCKS, "no blocks found"
    for pct in ("050", "075", "100"):
        png = MOTION / block / f"frame-{pct}.png"
        if not png.exists():
            pytest.skip(f"{png} missing")
        lum = np.asarray(Image.open(png).convert("L"), dtype=np.int16)
        allowed = np.zeros(lum.shape, bool)
        for b in BANDS:
            allowed[b["y"][0]:b["y"][1], b["x"][0]:b["x"][1]] = True
        outside = int(((lum > 150) & ~allowed).sum())
        assert outside <= TOLERANCE, f"{block} {pct}: {outside} bright px outside content bands"

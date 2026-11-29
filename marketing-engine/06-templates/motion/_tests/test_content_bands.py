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
def test_settled_text_stays_inside_content_bands(block, mb):
    assert BLOCKS, "no blocks found"
    if block in mb.FOOTAGE:
        # the platform bands are a 9:16 rule; the footage blocks (mb.FOOTAGE) make 16:9 YouTube frames. presenter-split's tall
        # variant is held to these bands in test_footage_blocks.py. The exemption is the list, not the canvas a block declares.
        pytest.skip(f"{block}: a 16:9 footage block (mb.FOOTAGE)")
    for pct in ("050", "075", "100"):
        png = MOTION / block / f"frame-{pct}.png"
        assert png.exists(), f"{png} missing"
        im = Image.open(png)
        assert im.size == (1080, 1920), f"{block} {pct}: frame is {im.size}; every block outside mb.FOOTAGE is 1080x1920"
        lum = np.asarray(im.convert("L"), dtype=np.int16)
        allowed = np.zeros(lum.shape, bool)
        for b in BANDS:
            allowed[b["y"][0]:b["y"][1], b["x"][0]:b["x"][1]] = True
        outside = int(((lum > 150) & ~allowed).sum())
        assert outside <= TOLERANCE, f"{block} {pct}: {outside} bright px outside content bands"

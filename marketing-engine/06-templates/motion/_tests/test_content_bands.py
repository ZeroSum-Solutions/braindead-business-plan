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
    declared = mb.block_canvas(MOTION, block)
    for pct in ("050", "075", "100"):
        png = MOTION / block / f"frame-{pct}.png"
        if not png.exists():
            pytest.skip(f"{png} missing")
        im = Image.open(png)
        if declared == (1920, 1080):
            # the platform bands are a 9:16 rule; a block that declares a 16:9 canvas (match-push, presenter-split) makes
            # YouTube frames. presenter-split's tall variant is held to these bands in test_footage_blocks.py.
            assert im.size == (1920, 1080), f"{block} {pct}: declares 1920x1080 but its frame is {im.size}"
            pytest.skip(f"{block}: 1920x1080 block, the 1080x1920 content bands do not apply")
        assert declared == (1080, 1920) and im.size == (1080, 1920), f"{block} {pct}: canvas {declared}, frame {im.size}; only 1920x1080 blocks are exempt"
        lum = np.asarray(im.convert("L"), dtype=np.int16)
        allowed = np.zeros(lum.shape, bool)
        for b in BANDS:
            allowed[b["y"][0]:b["y"][1], b["x"][0]:b["x"][1]] = True
        outside = int(((lum > 150) & ~allowed).sum())
        assert outside <= TOLERANCE, f"{block} {pct}: {outside} bright px outside content bands"

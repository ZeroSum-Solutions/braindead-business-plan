"""P05-W1: block text must sit inside safe-zones.json adopted.content_bands.

Pixel test on the settled frames (50, 75, 100 percent) each block already renders.
Bright text pixels (luminance > 150; the blue glow orb stays below about 70) outside
the stepped content bands count as a breach. A handful of anti-aliased edge pixels is
tolerated.

The bands are a 9:16 rule, so a block may skip them only if it is a footage block (mb.FOOTAGE) AND it really is the 16:9
frame it claims: its #root declares 1920x1080 and its settled PNGs are 1920x1080. Every other block must declare 1080x1920.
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
SETTLED = ("050", "075", "100")
WIDE, TALL = (1920, 1080), (1080, 1920)


def settled_sizes(block, prefix="frame"):
    sizes = {}
    for pct in SETTLED:
        png = MOTION / block / f"{prefix}-{pct}.png"
        assert png.exists(), f"{png} missing"
        im = Image.open(png)
        assert im.format == "PNG", f"{png} is a {im.format} file with a .png name"
        im.load()   # a truncated PNG with a readable header fails here
        sizes[pct] = im.size
    return sizes


def test_every_block_is_a_portrait_block_or_a_declared_16_9_footage_block(mb):
    assert BLOCKS, "no blocks found"
    assert set(mb.FOOTAGE) <= set(BLOCKS)
    for block in BLOCKS:
        want = WIDE if block in mb.FOOTAGE else TALL
        assert mb.block_canvas(MOTION, block) == want, f"{block}: #root declares {mb.block_canvas(MOTION, block)}, want {want}"
        pairs = mb.root_attrs(MOTION, block)   # declared, not defaulted (mb reads a root with no size as 1080x1920), once each, by exact name
        sized = [(k, v) for k, v in pairs if k in ("data-width", "data-height")]
        assert sorted(sized) == [("data-height", str(want[1])), ("data-width", str(want[0]))], f"{block}: #root does not declare {want[0]}x{want[1]} exactly once: {sized}"


@pytest.mark.parametrize("block", BLOCKS)
def test_settled_text_stays_inside_content_bands(block, mb):
    assert BLOCKS, "no blocks found"
    declared = mb.block_canvas(MOTION, block)
    if block in mb.FOOTAGE:
        # the platform bands are a 9:16 rule; the footage blocks (mb.FOOTAGE) make 16:9 YouTube frames. The exemption holds only
        # for a block that declares 1920x1080 and whose three settled PNGs are that size; presenter-split's tall variant
        # (1080x1920) is held to these bands in test_footage_blocks.py and its saved frames must be portrait.
        assert declared == WIDE, f"{block} is in mb.FOOTAGE but declares {declared}; it would escape the bands as a 9:16 block"
        assert settled_sizes(block) == {pct: WIDE for pct in SETTLED}, f"{block}: settled frames are not 1920x1080"
        for variant in mb.VARIANTS.get(block, {}).values():
            assert tuple(variant["canvas"]) == TALL
            assert settled_sizes(block, variant["prefix"]) == {pct: TALL for pct in SETTLED}, f"{block}: {variant['prefix']} frames are not 1080x1920"
        return
    assert declared == TALL, f"{block}: a 9:16 block must declare 1080x1920, got {declared}"
    for pct in SETTLED:
        png = MOTION / block / f"frame-{pct}.png"
        assert png.exists(), f"{png} missing"
        im = Image.open(png)
        assert im.size == TALL, f"{block} {pct}: frame is {im.size}; every block outside mb.FOOTAGE is 1080x1920"
        lum = np.asarray(im.convert("L"), dtype=np.int16)
        allowed = np.zeros(lum.shape, bool)
        for b in BANDS:
            allowed[b["y"][0]:b["y"][1], b["x"][0]:b["x"][1]] = True
        outside = int(((lum > 150) & ~allowed).sum())
        assert outside <= TOLERANCE, f"{block} {pct}: {outside} bright px outside content bands"

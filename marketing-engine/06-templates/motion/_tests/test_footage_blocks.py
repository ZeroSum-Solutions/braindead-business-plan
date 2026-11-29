"""The two footage blocks, proved on real renders (about a minute in total).

match-push: the scale is read from the rendered pixels. The fixture clips hold one 400 px white square in the centre of a
1920x1080 frame; the square's rendered width divided by its width before the push is the scale on that frame.
GSAP power3 is a quartic (t^4) curve, so halfway through a 5 percent push A sits at 1 + 0.05 * 0.5^4 = 1.0031 and B at
1 + 0.05 * (1 - 0.5^4) = 1.0469. A linear push would give 1.025 at both points, so these samples prove the eases too.

presenter-split: two solid-colour fixtures make the pane edges measurable; the columns must be 2/3 and 1/3 of
(width - seam) in the wide layout, and 1/2 and 1/2 of (height - seam) in the tall one.
"""
import json
from pathlib import Path

import pytest

np = pytest.importorskip("numpy")
Image = pytest.importorskip("PIL.Image")

FR = 1 / 30
CUT = 2.0
EPS = 0.001          # sample a hair inside each frame so float rounding never lands on the previous one
SQUARE = {"src_a": "assets/media/fixture-square-a.mp4", "src_b": "assets/media/fixture-square-b.mp4", "label_a": "", "label_b": ""}
SOLID = {"src_example": "assets/media/fixture-solid-a.mp4", "src_presenter": "assets/media/fixture-solid-b.mp4", "label": "", "caption": ""}
SEAM = 6


def frames(mb, a, block, times, vars_json, tmp, canvas=None):
    out = tmp / f"{block}-{abs(hash(json.dumps(vars_json, sort_keys=True))) % 10**8}"
    mb.snap_block(a, block, outdir=out, vars_json=vars_json, times=times, canvas=canvas, prefix="t")
    return [np.asarray(Image.open(out / f"t-{i}.png").convert("RGB"), dtype=float) for i in range(len(times))]


def square_width(img, row=540):
    """Sub-pixel width of the white square along one row (anti-aliased edge pixels count by their brightness)."""
    g = img[row].mean(axis=1)
    return float(np.clip((g - 40) / (255 - 40), 0, 1).sum())


def square_centre_x(img, row=540):
    g = np.clip((img[row].mean(axis=1) - 40) / (255 - 40), 0, 1)
    return float((g * np.arange(g.size)).sum() / g.sum())


def ground(img, x0, x1, y0=40, y1=200):
    """'a' or 'b': fixture a's ground is blue-ish (0x101018), fixture b's red-ish (0x181010)."""
    px = img[y0:y1, x0:x1]
    return "a" if px[..., 2].mean() > px[..., 0].mean() else "b"


@pytest.fixture(scope="module")
def footage(tmp_path_factory, mb):
    """One sandbox copy of the motion tree for the module (the renders read media from its _shared/media)."""
    import argparse, shutil
    base = tmp_path_factory.mktemp("footage")
    root = base / "motion"
    shutil.copytree(mb.ROOT_DEFAULT, root, ignore=shutil.ignore_patterns("frame-*.png", "tall-*.png", "demo*.mp4", "_reports", "_tests", "__pycache__"))
    return argparse.Namespace(root=str(root), brand=str(mb.BRAND_DEFAULT), stage=str(base / "stage")), base


# ---------------- match-push ----------------
def test_match_push_scale_is_105_before_the_cut_and_100_after(mb, footage):
    a, tmp = footage
    push = 0.4
    a_end = CUT - FR
    t = {
        "rest": 1.0,
        "a_mid": a_end - push / 2 + EPS,
        "a_last": a_end + EPS,           # clip A's last drawn frame
        "b_first": CUT + EPS,            # clip B's first frame
        "b_mid": CUT + push / 2 + EPS,
        "b_end": CUT + push + 0.2,
    }
    imgs = dict(zip(t, frames(mb, a, "match-push", list(t.values()), SQUARE, tmp)))
    w0 = square_width(imgs["rest"])
    assert 395 < w0 < 405, f"fixture square should render ~400 px wide at rest, got {w0:.1f}"
    s = {k: square_width(v) / w0 for k, v in imgs.items()}
    print({k: round(v, 4) for k, v in s.items()})
    assert ground(imgs["a_last"], 40, 400) == "a" and ground(imgs["b_first"], 40, 400) == "b", "the cut is not at 2.0 s"
    assert s["a_last"] == pytest.approx(1.05, abs=0.003), "clip A must land on 105% on its last drawn frame"
    assert s["b_first"] == pytest.approx(1.00, abs=0.003), "clip B must start at 100% on the cut frame"
    assert s["a_mid"] == pytest.approx(1.0031, abs=0.002), "clip A's push is not ease-in (power3.in)"
    assert s["b_mid"] == pytest.approx(1.0469, abs=0.002), "clip B's push is not ease-out (power3.out)"
    assert s["b_end"] == pytest.approx(1.05, abs=0.003), "clip B must settle at 105%"


def test_match_push_swaps_two_frames_early(mb, footage):
    a, tmp = footage
    v = dict(SQUARE, swap_frames=2)
    pre, swap, cut = frames(mb, a, "match-push", [CUT - 3 * FR + EPS, CUT - 2 * FR + EPS, CUT + EPS], v, tmp)
    w_ref = 400.0
    assert ground(pre, 40, 400) == "a"
    assert ground(swap, 40, 400) == "b", "clip B should already show 2 frames before the cut"
    assert square_width(swap) / w_ref == pytest.approx(1.0, abs=0.004), "B starts at rest when it swaps in"
    # A is cut off mid-push: 2 frames short of its peak, power3.in has it at 1 + 0.05 * (10/12)^4 = 1.024
    assert 1.015 < square_width(pre) / w_ref < 1.04, "A is still mid-push when the early swap cuts it off"


def test_match_push_two_frame_wipe_right(mb, footage):
    a, tmp = footage
    v = dict(SQUARE, wipe="right")
    pre, first, second = frames(mb, a, "match-push", [CUT - FR + EPS, CUT + EPS, CUT + FR + EPS], v, tmp)
    assert ground(pre, 40, 400) == "a" and ground(pre, 1520, 1880) == "a"
    # frame 1 of the wipe: B covers the left half, A still shows on the right
    assert ground(first, 40, 400) == "b" and ground(first, 1520, 1880) == "a", "first wipe frame should be half B (left), half A (right)"
    # frame 2: B fills the frame
    assert ground(second, 40, 400) == "b" and ground(second, 1520, 1880) == "b", "the wipe must finish on its second frame"


def test_match_push_x_property_moves_by_amount_percent_of_width(mb, footage):
    a, tmp = footage
    v = dict(SQUARE, property="x", amount=5)
    rest, last, first = frames(mb, a, "match-push", [1.0, CUT - FR + EPS, CUT + EPS], v, tmp)
    dx_a = square_centre_x(last) - square_centre_x(rest)
    assert dx_a == pytest.approx(0.05 * 1920, abs=2), f"A should travel 5% of 1920 px, went {dx_a:.1f}"
    assert square_centre_x(first) == pytest.approx(square_centre_x(rest), abs=2), "B starts at rest"
    assert square_width(last) == pytest.approx(square_width(rest), abs=2), "an x push must not scale"
    # overscan: the pushed clip never shows the canvas at the trailing edge
    assert last[:, :8].mean() > 10, "x push exposed the canvas at the left edge"


# ---------------- presenter-split ----------------
def spans(line):
    """Lengths of the red (example) and green (presenter) runs along one line of pixels."""
    r, g, b = line[:, 0], line[:, 1], line[:, 2]
    red = (r > 150) & (g < 100)
    green = (g > 140) & (r < 110)
    return int(red.sum()), int(green.sum())


def test_presenter_wide_columns_are_two_thirds_and_one_third(mb, footage):
    a, tmp = footage
    (img,) = frames(mb, a, "presenter-split", [4.9], SOLID, tmp)
    assert img.shape[:2] == (1080, 1920)
    for row in (100, 540, 1000):
        red, green = spans(img[row])
        usable = 1920 - SEAM
        assert red == pytest.approx(usable * 2 / 3, abs=2), f"example column {red}px, want {usable * 2 / 3:.0f}"
        assert green == pytest.approx(usable / 3, abs=2), f"presenter column {green}px, want {usable / 3:.0f}"
        assert red / green == pytest.approx(2.0, abs=0.01)
    # example on the left, presenter on the right
    assert img[540, 10, 0] > 150 and img[540, 1910, 1] > 140


def test_presenter_tall_variant_stacks_example_over_presenter(mb, footage):
    a, tmp = footage
    (img,) = frames(mb, a, "presenter-split", [4.9], dict(SOLID, layout="tall"), tmp, canvas=(1080, 1920))
    assert img.shape[:2] == (1920, 1080)
    red, green = spans(img[:, 540])
    usable = 1920 - SEAM
    assert red == pytest.approx(usable / 2, abs=2) and green == pytest.approx(usable / 2, abs=2), (red, green)
    assert img[10, 540, 0] > 150 and img[1910, 540, 1] > 140, "example must be on top, presenter below"


def test_presenter_tall_text_stays_inside_content_bands(mb, footage):
    """The tall variant is for Reels/TikTok/Shorts: its label and caption must sit inside the platform content bands.
    The solid fixtures stay under the luminance cut (red ~96, green ~136, accent seam ~141), so only text counts."""
    a, tmp = footage
    bands = json.loads((Path(mb.ME) / "05-brand" / "safe-zones.json").read_text())["adopted"]["content_bands"]
    v = dict(SOLID, layout="tall", label="On screen", caption="The check, step by step")
    for img in frames(mb, a, "presenter-split", [2.5, 4.9], v, tmp, canvas=(1080, 1920)):
        lum = img @ np.array([0.299, 0.587, 0.114])
        allowed = np.zeros(lum.shape, bool)
        for b in bands:
            allowed[b["y"][0]:b["y"][1], b["x"][0]:b["x"][1]] = True
        bright = lum > 150
        assert bright.sum() > 500, "label and caption did not render"
        assert int((bright & ~allowed).sum()) <= 40


def test_match_push_rotation_never_shows_the_canvas_corners(mb, footage):
    a, tmp = footage
    (last,) = frames(mb, a, "match-push", [CUT - FR + EPS], dict(SQUARE, property="rotation", amount=5), tmp)
    for y, x in ((2, 2), (2, 1917), (1077, 2), (1077, 1917)):
        assert last[y, x].mean() > 10, f"rotation exposed the canvas at corner ({x},{y})"

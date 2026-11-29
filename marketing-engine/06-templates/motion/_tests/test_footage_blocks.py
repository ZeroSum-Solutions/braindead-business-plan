"""The two footage blocks, proved on real renders (about a minute in total).

match-push: the scale is read from the rendered pixels. The fixture clips hold one 400 px white square in the centre of a
1920x1080 frame; the square's rendered width divided by its width before the push is the scale on that frame.
GSAP power3 is a quartic (t^4) curve, so halfway through a 5 percent push A sits at 1 + 0.05 * 0.5^4 = 1.0031 and B at
1 + 0.05 * (1 - 0.5^4) = 1.0469. A linear push would give 1.025 at both points, so these samples prove the eases too.

presenter-split: two solid-colour fixtures make the pane edges measurable; the columns must be 2/3 and 1/3 of
(width - seam) in the wide layout, and 1/2 and 1/2 of (height - seam) in the tall one.
"""
import hashlib, json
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


def frames(mb, a, block, times, vars_json, tmp, canvas=None, validate=True, slot_clip=False):
    key = json.dumps([block, list(times), vars_json, canvas, validate, slot_clip], sort_keys=True)
    out = tmp / f"{block}-{hashlib.sha1(key.encode()).hexdigest()[:12]}"
    mb.snap_block(a, block, outdir=out, vars_json=vars_json, times=times, canvas=canvas, prefix="t", validate=validate, slot_clip=slot_clip)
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
    assert ground(cut, 40, 400) == "b" and square_width(cut) / w_ref > square_width(swap) / w_ref, "B keeps pushing through the cut"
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


# ---------------- edge fixtures: colour grounds plus a frame-number code ----------------
EDGE = {"src_a": "assets/media/fixture-edge-a.mp4", "src_b": "assets/media/fixture-edge-b.mp4", "label_a": "", "label_b": ""}


def colour(px):
    """'A' (fixture-edge-a blue 40,90,216), 'B' (fixture-edge-b orange 224,122,30) or 'canvas' (#050505) for a pixel block."""
    r, g, b = (float(c) for c in px.reshape(-1, 3).mean(axis=0))
    if b > 170 and r < 90:
        return "A"
    if r > 180 and b < 80 and 80 < g < 170:
        return "B"
    return "canvas" if max(r, g, b) < 40 else f"mixed({r:.0f},{g:.0f},{b:.0f})"


def edges(img, w=6):
    """The colour of each 6 px edge strip, sampled in three spans so a partly exposed edge cannot average out."""
    h, wd = img.shape[:2]
    out = set()
    for name, strip in (("top", img[:w]), ("bottom", img[-w:]), ("left", img[:, :w]), ("right", img[:, -w:])):
        n = strip.shape[1] if name in ("top", "bottom") else strip.shape[0]
        for k in range(3):
            sl = slice(k * n // 3, (k + 1) * n // 3)
            out.add((name, colour(strip[:, sl] if name in ("top", "bottom") else strip[sl])))
    return out


def decode(img):
    """The source frame index drawn by make_synth_media.edge_clip: 8 white cells at x=480+120i, y 480..600, one bit each."""
    n = 0
    for i in range(8):
        x = 480 + 120 * i + 60
        if img[520:560, x - 20:x + 20].mean() > 200:
            n |= 1 << i
    return n


def test_snapshot_returns_frames_in_the_order_asked(mb, footage):
    a, tmp = footage
    late, early = frames(mb, a, "match-push", [1.5 + EPS, 0.5 + EPS], EDGE, tmp)
    assert (decode(late), decode(early)) == (45, 15)


@pytest.mark.parametrize("swap", [0, 1, 2])
def test_b_first_visible_frame_is_source_frame_0_for_every_swap(mb, footage, swap):
    a, tmp = footage
    ts = CUT - swap * FR
    first, third = frames(mb, a, "match-push", [ts + EPS, ts + 3 * FR + EPS], dict(EDGE, swap_frames=swap), tmp)
    assert colour(first[40:200, 40:400]) == "B", "B is not on screen at the swap"
    assert decode(first) == 0 and decode(third) == 3, (swap, decode(first), decode(third))


@pytest.mark.parametrize("prop,amount", [("x", 15), ("rotation", 15), ("y", -15), ("scale", -15)])
def test_wipe_right_never_shows_canvas_or_a_at_the_edges(mb, footage, prop, amount):
    """A must fill the frame to its last push frame, and after the two-frame wipe only B may show at any edge."""
    a, tmp = footage
    v = dict(EDGE, wipe="right", property=prop, amount=amount)
    ts = [CUT - FR + EPS, CUT + EPS, CUT + FR + EPS, CUT + 0.2, CUT + 0.6, 3.967]
    imgs = frames(mb, a, "match-push", ts, v, tmp)
    assert {c for _, c in edges(imgs[0])} == {"A"}, f"A's peak frame shows {sorted(edges(imgs[0]))}"
    first = imgs[1]
    assert colour(first[40:200, 40:400]) == "B" and colour(first[40:200, 1520:1880]) == "A", "first wipe frame: B left, A right"
    for t, img in zip(ts[2:], imgs[2:]):
        assert {c for _, c in edges(img)} == {"B"}, f"t={t}: {sorted(edges(img))}"
        assert colour(img[40:200, 1520:1880]) == "B"


def test_match_push_y_property_moves_by_amount_percent_of_height(mb, footage):
    a, tmp = footage
    rest, last = frames(mb, a, "match-push", [1.0, CUT - FR + EPS], dict(SQUARE, property="y", amount=-5), tmp)

    def cy(img):
        g = np.clip((img[:, 960].mean(axis=1) - 40) / (255 - 40), 0, 1)
        return float((g * np.arange(g.size)).sum() / g.sum())
    assert cy(last) - cy(rest) == pytest.approx(-0.05 * 1080, abs=2)


@pytest.mark.parametrize("push_s,effective,validate", [(0.6, 0.6, True), (0, 0.2, False)])
def test_push_length_and_its_guard(mb, footage, push_s, effective, validate):
    """push_s=0 is refused by the schema; with validation off the block clamps it to 0.2 instead of dividing by zero."""
    a, tmp = footage
    a_end = CUT - FR
    ts = [1.0, a_end - effective / 2 + EPS, a_end + EPS, CUT + effective / 2 + EPS]
    rest, a_mid, a_last, b_mid = frames(mb, a, "match-push", ts, dict(SQUARE, push_s=push_s), tmp, validate=validate)
    w0 = square_width(rest)
    assert square_width(a_mid) / w0 == pytest.approx(1.0031, abs=0.002)
    assert square_width(a_last) / w0 == pytest.approx(1.05, abs=0.003)
    assert square_width(b_mid) / w0 == pytest.approx(1.0469, abs=0.002)


def test_presenter_bad_numbers_fall_back_and_crop_moves(mb, footage):
    a, tmp = footage
    base, junk, moved = (frames(mb, a, "presenter-split", [4.9], v, tmp, validate=False)[0] for v in
                         ({}, {"presenter_x": "abc", "presenter_y": None, "example_x": "NaN"}, {"presenter_x": 1}))
    assert np.abs(base - junk).max() < 4, "non-numeric crop values must render like the defaults"
    assert np.abs(base[:, 1300:] - moved[:, 1300:]).mean() > 3, "presenter_x=1 must shift the presenter crop"


def test_presenter_tall_max_length_copy_stays_inside_bands(mb, footage):
    a, tmp = footage
    bands = json.loads((Path(mb.ME) / "05-brand" / "safe-zones.json").read_text())["adopted"]["content_bands"]
    v = dict(SOLID, layout="tall", label="W" * 24, caption="W" * 40)
    (img,) = frames(mb, a, "presenter-split", [4.9], v, tmp, canvas=(1080, 1920), slot_clip=True)
    lum = img @ np.array([0.299, 0.587, 0.114])
    allowed = np.zeros(lum.shape, bool)
    for b in bands:
        allowed[b["y"][0]:b["y"][1], b["x"][0]:b["x"][1]] = True
    bright = lum > 150
    assert bright.sum() > 2000, "max-length copy did not render"
    assert int((bright & ~allowed).sum()) <= 40, f"{int((bright & ~allowed).sum())} bright px outside the bands"


def test_presenter_tall_fills_a_clipping_host_slot(mb, footage):
    """Mount contract: a 1080x1920 slot with overflow:hidden. The stack must fill it exactly (no gap, no spill)."""
    a, tmp = footage
    (img,) = frames(mb, a, "presenter-split", [4.9], dict(SOLID, layout="tall"), tmp, canvas=(1080, 1920), slot_clip=True)
    assert img.shape[:2] == (1920, 1080)
    red, green = spans(img[:, 540])
    assert red == pytest.approx((1920 - SEAM) / 2, abs=2) and green == pytest.approx((1920 - SEAM) / 2, abs=2), (red, green)
    for x in (4, 1075):
        r, g = spans(img[:, x])
        assert r + g > 1900, f"column {x}: the stack does not reach the slot edge"


@pytest.mark.parametrize("block,variant", [("match-push", None), ("presenter-split", None), ("presenter-split", "tall")])
def test_hyperframes_check_passes(mb, footage, block, variant):
    a, tmp = footage
    vj, cv = (dict(mb.VARIANTS[block][variant]["vars"]), mb.VARIANTS[block][variant]["canvas"]) if variant else (None, None)
    sd = mb.stage_one(a, block, vj, cv)
    r = mb.run(["npx", "--yes", mb.HF, "check", str(sd), "--no-cache"])
    assert r.returncode == 0, (r.stdout + r.stderr)[-3000:]


def test_b_first_frame_holds_in_a_real_render(mb, footage):
    """Snapshots and `hyperframes render` schedule media differently (a script-set data-start reached only the snapshot), so
    swap_frames=2 is also rendered to MP4 and decoded: frame 57 is A's source frame 57, frames 58-60 are B's frames 0-2."""
    import subprocess
    a, tmp = footage
    sd = mb.stage_one(a, "match-push", dict(EDGE, swap_frames=2))
    mp4, fd = tmp / "swap2.mp4", tmp / "swap2-frames"
    r = mb.run(["npx", "--yes", mb.HF, "render", str(sd), "-o", str(mp4)], timeout=900)
    assert r.returncode == 0, (r.stdout + r.stderr)[-2000:]
    fd.mkdir(exist_ok=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(mp4), "-frames:v", "61", str(fd / "%03d.png")], check=True)
    got = []
    for n in range(57, 61):   # ffmpeg numbers files from 1
        img = np.asarray(Image.open(fd / f"{n + 1:03d}.png").convert("RGB"), dtype=float)
        got.append(f"{colour(img[40:200, 40:400])}{decode(img)}")
    assert got == ["A57", "B0", "B1", "B2"], got

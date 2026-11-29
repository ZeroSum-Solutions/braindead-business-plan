"""The two footage blocks, proved on real renders (about a minute in total).

match-push: the scale is read from the rendered pixels. The fixture clips hold one 400 px white square in the centre of a
1920x1080 frame; the square's rendered width divided by its width before the push is the scale on that frame.
GSAP power3 is a quartic (t^4) curve, so halfway through a 5 percent push A sits at 1 + 0.05 * 0.5^4 = 1.0031 and B at
1 + 0.05 * (1 - 0.5^4) = 1.0469. A linear push would give 1.025 at both points, so these samples prove the eases too.

presenter-split: two solid-colour fixtures make the pane edges measurable; the columns must be 2/3 and 1/3 of
(width - seam) in the wide layout, and 1/2 and 1/2 of (height - seam) in the tall one.
"""
import hashlib, json, re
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


def border(img):
    """Counts of the outermost 1-px rows and columns, pixel by pixel: A-blue, B-orange, canvas-dark, or other."""
    px = np.concatenate([img[0], img[-1], img[:, 0], img[:, -1]])
    r, g, b = px[:, 0], px[:, 1], px[:, 2]
    isa = (b > 170) & (r < 90)
    isb = (r > 180) & (b < 80) & (g > 80) & (g < 170)
    dark = px.max(axis=1) < 40
    return {"A": int(isa.sum()), "B": int(isb.sum()), "canvas": int(dark.sum()), "other": int((~(isa | isb | dark)).sum())}


def only(img, clip):
    """True when every outermost pixel is `clip`'s colour: no canvas, no other clip, no blend."""
    c = border(img)
    return c[clip] == sum(c.values())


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


@pytest.mark.parametrize("prop,amount", [("x", 15), ("rotation", 15), ("y", -15), ("scale", -15)])
def test_wipe_right_never_shows_canvas_or_a_at_the_edges(mb, footage, prop, amount):
    """A must fill the frame to its last push frame, and after the two-frame wipe only B may show on any outermost pixel."""
    a, tmp = footage
    v = dict(EDGE, wipe="right", property=prop, amount=amount)
    ts = [CUT - FR + EPS, CUT + EPS, CUT + FR + EPS, CUT + 0.2, CUT + 0.6, 3.967]
    imgs = frames(mb, a, "match-push", ts, v, tmp)
    assert only(imgs[0], "A"), f"A's peak frame edge pixels: {border(imgs[0])}"
    first = imgs[1]
    assert colour(first[40:200, 40:400]) == "B" and colour(first[40:200, 1520:1880]) == "A", "first wipe frame: B left, A right"
    for t, img in zip(ts[2:], imgs[2:]):
        assert only(img, "B"), f"t={t}: edge pixels {border(img)}"
        assert colour(img[40:200, 1520:1880]) == "B"


def test_match_push_y_property_moves_by_amount_percent_of_height(mb, footage):
    a, tmp = footage
    rest, last = frames(mb, a, "match-push", [1.0, CUT - FR + EPS], dict(SQUARE, property="y", amount=-5), tmp)

    def cy(img):
        g = np.clip((img[:, 960].mean(axis=1) - 40) / (255 - 40), 0, 1)
        return float((g * np.arange(g.size)).sum() / g.sum())
    assert cy(last) - cy(rest) == pytest.approx(-0.05 * 1080, abs=2)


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
    out = re.sub(r"\x1b\[[0-9;]*m", "", r.stdout + r.stderr)
    assert r.returncode == 0, out[-3000:]
    warns = re.findall(r"^\s+⚠.*$", out, re.M)
    assert not warns and "outside_safe_zone" not in out, warns or out[-3000:]
    assert re.search(r"\b0 error\(s\), 0 warning\(s\)", out), out[-1500:]


def test_match_push_two_frame_wipe_up(mb, footage):
    """The second wipe direction: up uncovers B from the bottom half on the cut frame, all of B on the next."""
    a, tmp = footage
    pre, first, second = frames(mb, a, "match-push", [CUT - FR + EPS, CUT + EPS, CUT + FR + EPS], dict(EDGE, wipe="up"), tmp)
    assert colour(pre[40:200, 40:400]) == "A" and colour(pre[880:1040, 40:400]) == "A"
    assert colour(first[880:1040, 40:400]) == "B" and colour(first[40:200, 40:400]) == "A", "first wipe-up frame: B bottom, A top"
    assert only(second, "B"), border(second)


def top_edge(img, x):
    """Sub-pixel y of the white square's top edge in column x (its white coverage above the centre row)."""
    g = np.clip((img[:540, x].mean(axis=1) - 40) / (255 - 40), 0, 1)
    return 540 - float(g.sum())


def angle(img, x0=900, x1=1020):
    import math
    return math.degrees(math.atan2(top_edge(img, x1) - top_edge(img, x0), x1 - x0))


@pytest.mark.parametrize("amount", [5, -15])
def test_match_push_rotation_turns_by_amount_degrees(mb, footage, amount):
    """Rotation is read from the square's top-edge slope: 0 at rest, `amount` degrees on A's last frame, 0 on B's first frame
    (B starts at rest), `amount` again once B settles. No outermost pixel shows the canvas."""
    a, tmp = footage
    rest, last, first, settled = frames(mb, a, "match-push", [1.0, CUT - FR + EPS, CUT + EPS, CUT + 0.6],
                                        dict(SQUARE, property="rotation", amount=amount), tmp)
    assert angle(rest) == pytest.approx(0, abs=0.3)
    assert angle(last) == pytest.approx(amount, abs=0.4), f"A turned {angle(last):.2f} deg, want {amount}"
    assert angle(first) == pytest.approx(0, abs=0.3), "B must start unrotated"
    assert angle(settled) == pytest.approx(amount, abs=0.4), f"B settled at {angle(settled):.2f} deg, want {amount}"
    for img in (last, settled):
        px = np.concatenate([img[0], img[-1], img[:, 0], img[:, -1]])
        canvas = (np.abs(px - 5) <= 4).all(axis=1)   # #050505; the square fixture's own ground is about (16, 16, 24)
        assert int(canvas.sum()) == 0, f"rotation exposed the canvas on {int(canvas.sum())} outermost pixels"


def test_presenter_tall_copy_is_a_top_pane_label(mb, footage):
    """In tall the label and caption describe the example: at the 24/40-character maximums, through the whole entrance, every
    text pixel stays inside the top (example) pane, above the seam at y (1920 - 6) / 2 = 957."""
    a, tmp = footage
    v = dict(SOLID, layout="tall", label="W" * 24, caption="W" * 40)
    imgs = frames(mb, a, "presenter-split", [0, 0.85, 4.9], v, tmp, canvas=(1080, 1920), slot_clip=True)
    top = (1920 - SEAM) // 2
    for t, img in zip((0, 0.85, 4.9), imgs):
        bright = (img @ np.array([0.299, 0.587, 0.114])) > 150
        assert int(bright[top:].sum()) == 0, f"t={t}: {int(bright[top:].sum())} text px below the seam"
    assert int(((imgs[2] @ np.array([0.299, 0.587, 0.114])) > 150).sum()) > 2000, "the copy did not render"


def test_remote_or_relative_media_is_refused_before_staging(mb, footage):
    """The src rule is enforced by mb (render fetches the markup src before any script, so the block cannot stop it)."""
    a, tmp = footage
    for bad in ("http://127.0.0.1:9/b.mp4", "../../b.mp4", "assets/media/b.mp4 "):
        with pytest.raises(SystemExit, match="src_b"):
            mb.stage_one(a, "match-push", dict(EDGE, src_b=bad))


def mp4_frames(mb, a, tmp, name, vars_json, last=62):
    """Render the block to MP4 with `hyperframes render` and decode frames 0..last (index n = frame n)."""
    import subprocess
    sd = mb.stage_one(a, "match-push", vars_json)
    mp4, fd = tmp / f"{name}.mp4", tmp / f"{name}-frames"
    r = mb.run(["npx", "--yes", mb.HF, "render", str(sd), "-o", str(mp4)], timeout=900)
    assert r.returncode == 0, (r.stdout + r.stderr)[-2000:]
    fd.mkdir(exist_ok=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(mp4), "-frames:v", str(last + 1), str(fd / "%03d.png")], check=True)
    return lambda n: np.asarray(Image.open(fd / f"{n + 1:03d}.png").convert("RGB"), dtype=float)   # ffmpeg numbers from 1


@pytest.mark.parametrize("name,extra", [("cut-default", {}), ("cut-x", {"property": "x", "amount": -0.5})])
def test_exported_mp4_hard_cut_is_on_frame_60(mb, footage, name, extra):
    """Real export of the hard cut: the block defaults (scale 5, no wipe) on the frame-coded clips, and a fractional x push
    (-0.5 %) so the overscan margin is tested on whole pixels. Frame 59 is A's source frame 59, frame 60 is B's source
    frame 0, frame 61 B's frame 1; every outermost pixel is one clip."""
    a, tmp = footage
    f = mp4_frames(mb, a, tmp, name, dict(EDGE, **extra))
    got = [f"{colour(f(n)[40:200, 40:400])}{decode(f(n))}" for n in (59, 60, 61)]
    assert got == ["A59", "B0", "B1"], got
    assert only(f(59), "A") and only(f(60), "B") and only(f(61), "B"), [border(f(n)) for n in (59, 60, 61)]


def test_exported_mp4_wipe_covers_frames_60_and_61(mb, footage):
    """Real export of the right wipe, with a fractional y push (0.5 %): frame 60 is B on the left half and A on the right,
    frame 61 is all B (source frame 1)."""
    a, tmp = footage
    f = mp4_frames(mb, a, tmp, "wipe", dict(EDGE, wipe="right", property="y", amount=0.5))
    assert f"{colour(f(59)[40:200, 40:400])}{decode(f(59))}" == "A59" and only(f(59), "A"), border(f(59))
    w1 = f(60)
    assert colour(w1[40:200, 40:400]) == "B" and colour(w1[40:200, 1520:1880]) == "A", "frame 60: B left, A right"
    assert colour(w1[880:1040, 40:400]) == "B" and colour(w1[880:1040, 1520:1880]) == "A"
    assert decode(f(61)) == 1 and only(f(61), "B"), border(f(61))


# ---------------- wipe over a clip with an alpha channel ----------------
ALPHA = {"src_a": "assets/media/fixture-edge-a.mp4", "src_b": "assets/media/fixture-alpha-b.webm", "label_a": "", "label_b": ""}
# per direction: (where B has taken over on the cut frame, where A must still show) as (y0, y1, x0, x1) sample boxes, clear of the centre square
WIPE_BOXES = {
    "right": ((40, 200, 40, 400), (40, 200, 1520, 1880)),     # B covers the left half
    "left": ((40, 200, 1520, 1880), (40, 200, 40, 400)),      # B covers the right half
    "down": ((40, 200, 40, 400), (880, 1040, 40, 400)),       # B covers the top half
    "up": ((880, 1040, 40, 400), (40, 200, 40, 400)),         # B covers the bottom half
}


def box(img, b):
    return img[b[0]:b[1], b[2]:b[3]]


@pytest.mark.parametrize("wipe", sorted(WIPE_BOXES))
def test_wipe_over_an_alpha_clip_does_not_show_a_through_bs_half(mb, footage, wipe):
    """B is a VP9 clip that is transparent except for a centre square. On the cut frame B has taken over half the frame: there,
    A must be gone (the canvas shows through B's transparent pixels), while A still fills the other half. On the next frame
    A is gone everywhere. Before A got the complementary clip-path, A showed through B's transparent half on the cut frame."""
    a, tmp = footage
    cut, nxt = frames(mb, a, "match-push", [CUT + EPS, CUT + FR + EPS], dict(ALPHA, wipe=wipe), tmp)
    b_half, a_half = WIPE_BOXES[wipe]
    assert colour(box(cut, a_half)) == "A", f"{wipe}: A must still fill its half on the cut frame"
    assert colour(box(cut, b_half)) == "canvas", f"{wipe}: A shows through B's transparent half: {colour(box(cut, b_half))}"
    assert cut[500:580, 900:1020].mean() > 200, "B's opaque square should be on screen on the cut frame"
    for name, b in (("first", b_half), ("second", a_half)):
        assert colour(box(nxt, b)) == "canvas", f"{wipe}: A is still visible on the frame after the cut ({name} half)"


def test_wipe_over_an_alpha_clip_hides_a_after_the_cut_without_a_wipe(mb, footage):
    a, tmp = footage
    (cut,) = frames(mb, a, "match-push", [CUT + EPS], ALPHA, tmp)
    assert colour(box(cut, (40, 200, 40, 400))) == "canvas" and colour(box(cut, (40, 200, 1520, 1880))) == "canvas"

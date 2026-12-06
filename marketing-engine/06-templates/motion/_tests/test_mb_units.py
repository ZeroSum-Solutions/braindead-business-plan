"""mb helpers that need no render: host escaping, override validation, variants, canvas parsing, the footage list."""
import json, re
from html.parser import HTMLParser
from pathlib import Path

import pytest

MOTION = Path(__file__).resolve().parents[1]
ME = MOTION.parents[1]


class _Slot(HTMLParser):
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if d.get("id") == "slot":
            self.slot = d


@pytest.mark.parametrize("label", ['A &quot; B', "it's <b>&amp;</b> \"quoted\"", "&#34;}{"])
def test_host_variable_values_round_trip_through_the_html_parser(mb, label):
    v = {"label_a": label, "property": "x", "amount": 5}
    p = _Slot()
    p.feed(mb.host_html("mb-x", 4, "compositions/block.html", v, 1920, 1080))
    assert json.loads(p.slot["data-variable-values"]) == v


def test_slot_clip_gives_the_slot_overflow_hidden(mb):
    p = _Slot()
    p.feed(mb.host_html("mb-x", 4, "c.html", None, 1080, 1920, slot_clip=True))
    assert p.slot["style"] == "overflow:hidden" and p.slot["data-width"] == "1080"


@pytest.mark.parametrize("block,vars_json,field", [
    ("match-push", {"amount": 15.25}, "amount"),
    ("match-push", {"amount": 10 ** 400}, "amount"),
    ("match-push", {"amount": -(10 ** 400)}, "amount"),
    ("match-push", {"amount": 10 ** 5000}, "amount"),     # over Python's 4300-digit str() limit: no crash
    ("match-push", {"wipe": 10 ** 5000}, "wipe"),
    ("match-push", {"amount": 1e-10}, "amount"),
    ("match-push", {"amount": float("inf")}, "amount"),
    ("match-push", {"amount": True}, "amount"),
    ("match-push", {"src_a": "assets/media/synth-screen-a.mp4\n"}, "src_a"),
    ("match-push", {"src_a": "x/assets/media/a.mp4"}, "src_a"),
    ("match-push", {"src_a": "assets/media/a.mp4?x=1"}, "src_a"),
    ("match-push", {"swap_frames": 1}, "swap_frames"),
    ("match-push", {"push_s": 0.3}, "push_s"),
    ("match-push", {"src_a": "https://example.com/a.mp4"}, "src_a"),
    ("match-push", {"src_b": "../secret/a.mp4"}, "src_b"),
    ("match-push", {"src_b": ""}, "src_b"),
    ("match-push", {"wipe": "diagonal"}, "wipe"),
    ("match-push", {"label_a": "x" * 29}, "label_a"),
    ("match-push", {"colour": "red"}, "colour"),
    ("presenter-split", {"caption": "W" * 41}, "caption"),
    ("presenter-split", {"presenter_x": float("nan")}, "presenter_x"),
    ("presenter-split", {"presenter_y": "0.5"}, "presenter_y"),
])
def test_bad_overrides_are_refused_and_name_the_field(mb, block, vars_json, field):
    errs = mb.check_vars(mb.ROOT_DEFAULT, block, vars_json)
    assert errs and all(f"{block}.{field}:" in e for e in errs), errs


@pytest.mark.parametrize("block,vars_json", [
    ("match-push", {"amount": a}) for a in (-15, -0.5, 1.5, 5, 15)] + [
    ("match-push", {}),
    ("match-push", {"amount": -15, "src_a": "assets/media/fixture-edge-a.mp4", "src_b": "assets/media/sub/b-1.webm", "wipe": "right"}),
    ("presenter-split", {"presenter_x": 0.35, "presenter_y": 0.07, "example_x": 1, "caption": "W" * 40, "layout": "tall"}),
])
def test_schema_valid_overrides_pass(mb, block, vars_json):
    assert mb.check_vars(mb.ROOT_DEFAULT, block, vars_json) == []


@pytest.mark.parametrize("bad", [[], "amount=5", 5, None.__class__])
def test_non_object_vars_are_refused(mb, bad):
    errs = mb.check_vars(mb.ROOT_DEFAULT, "match-push", bad)
    assert errs and "must be a JSON object" in errs[0]


def test_staging_validates_any_vars_that_are_given(mb, sandbox):
    """{} and [] are vars too: validation runs whenever vars_json is not None (a falsy [] used to skip it)."""
    a = sandbox()
    with pytest.raises(SystemExit, match="JSON object"):
        mb.stage_one(a, "match-push", [])
    assert mb.stage_one(a, "match-push", {}).is_dir()


def test_host_refuses_nan_in_vars(mb):
    with pytest.raises(SystemExit, match="not valid JSON"):
        mb.host_html("mb-x", 4, "c.html", {"presenter_x": float("nan")}, 1920, 1080)


def test_host_declares_the_30_fps_grid(mb):
    m = re.search(r'<div id="main"[^>]*>', mb.host_html("mb-x", 4, "c.html", None, 1920, 1080)).group(0)
    assert 'data-fps="30"' in m


@pytest.mark.parametrize("fps,start,ok", [(30, 0, True), (30, 2 / 30, True), (30, 1.0, True), (60, 0, False), (24, 0, False),
                                          (30, 0.01, False), (30, 0.5 / 30, False), (30, -1 / 30, False), (30, float("nan"), False)])
def test_mount_contract_needs_30_fps_and_a_whole_frame_start(mb, fps, start, ok):
    for n in mb.FOOTAGE:
        assert mb.block_fps(mb.ROOT_DEFAULT, n) == 30
        assert (mb.mount_contract(mb.ROOT_DEFAULT, n, fps, start) == []) is ok


def test_staging_refuses_a_bad_mount_before_writing(mb, sandbox):
    a = sandbox()
    a.fps = 60
    with pytest.raises(SystemExit, match="host fps 60"):
        mb.stage_one(a, "match-push")
    a.fps, a.start = 30, 0.01
    with pytest.raises(SystemExit, match="not on a 30 fps frame"):
        mb.stage_one(a, "match-push")
    assert not (Path(a.stage) / "match-push").exists()


def test_cli_rejects_a_bad_mount_and_misplaced_flags(mb):
    import subprocess
    tool = str(MOTION / "_tools" / "mb")
    r = subprocess.run([tool, "stage", "--only", "match-push", "--fps", "60", "--stage", "/nonexistent-mb-stage"], capture_output=True, text=True)
    assert r.returncode != 0 and "host fps 60" in r.stderr + r.stdout
    for cmd in ("pack", "validate", "judgepack", "all", "lint-motion"):
        r = subprocess.run([tool, cmd, "--only", "presenter-split", "--variant", "tall"], capture_output=True, text=True)
        assert r.returncode == 2 and "--variant is for stage, check and snap" in r.stderr, (cmd, r.stderr)


def test_schema_and_html_defaults_meet_the_schema(mb, sandbox):
    for n in mb.blocks(mb.ROOT_DEFAULT):
        assert mb.check_defaults(mb.ROOT_DEFAULT, n) == [], n
    a = sandbox()
    sp = Path(a.root) / "match-push" / "params.schema.json"
    s = json.loads(sp.read_text())
    s["properties"]["amount"]["default"] = 99
    sp.write_text(json.dumps(s))
    bp = Path(a.root) / "match-push" / "block.html"
    bp.write_text(bp.read_text().replace('"default":"Step one"', '"default":"' + "x" * 40 + '"', 1))
    errs = mb.check_defaults(a.root, "match-push")
    assert any("amount" in e and "schema default" in e for e in errs) and any("label_a" in e and "block.html default" in e for e in errs), errs


def test_pack_refuses_an_empty_portrait_selection(mb, sandbox):
    a = sandbox(only="match-push")
    with pytest.raises(SystemExit, match="no 9:16 block"):
        mb.cmd_pack(a)
    assert not (Path(a.root) / "_reports" / "contact-sheet.png").exists()


def test_all_checks_the_selection_first(mb, sandbox):
    a = sandbox(only="match-push,no-such-block")
    with pytest.raises(SystemExit, match="unknown block"):
        mb.cmd_all(a)


@pytest.mark.parametrize("only,overlay_only", [("match-push", None), ("match-push,hook-title", "hook-title"), (None, None)])
def test_all_runs_the_9_16_steps_only_for_9_16_blocks(mb, sandbox, monkeypatch, only, overlay_only):
    calls = []
    for f in ("cmd_sync", "cmd_validate", "cmd_lint_motion", "cmd_lint_copy", "cmd_check", "cmd_snap", "cmd_overlay", "cmd_pack"):
        monkeypatch.setattr(mb, f, lambda a, f=f: calls.append((f, a.only)))
    mb.cmd_all(sandbox(only=only))
    steps = [f for f, _ in calls]
    assert steps[:6] == ["cmd_sync", "cmd_validate", "cmd_lint_motion", "cmd_lint_copy", "cmd_check", "cmd_snap"]
    if only == "match-push":
        assert steps == steps[:6], "a footage-only selection must not touch the 9:16 overlay or contact sheet"
    else:
        assert steps[6:] == ["cmd_overlay", "cmd_pack"] and calls[6][1] == overlay_only == calls[7][1]


def test_staging_refuses_bad_vars_before_writing(mb, sandbox):
    a = sandbox()
    with pytest.raises(SystemExit, match=r"match-push\.amount"):
        mb.stage_one(a, "match-push", {"amount": 15.25})
    assert not (Path(a.stage) / "match-push").exists()


def test_schema_steps_validate_under_draft_2020_12(mb):
    """No float multipleOf left in a footage schema (0.35 % 0.05 is not 0 in binary floating point)."""
    for n in mb.FOOTAGE:
        for k, p in json.loads((MOTION / n / "params.schema.json").read_text())["properties"].items():
            step = p.get("multipleOf")
            assert step is None or float(step).is_integer() or step in (0.5, 0.25), f"{n}.{k}: multipleOf {step}"
            if k.startswith("src_"):
                assert p["minLength"] == 1 and p["pattern"].startswith("^assets/media/") and p["pattern"].endswith("$")
    props = json.loads((MOTION / "match-push" / "params.schema.json").read_text())["properties"]
    assert "swap_frames" not in props and "push_s" not in props   # removed: early swap and push length are follow-ups


def test_variant_vars_and_canvas_travel_together(mb):
    root = mb.ROOT_DEFAULT
    assert mb.variant_canvas(root, "presenter-split", {"layout": "tall"}) == (1080, 1920)
    assert mb.variant_canvas(root, "presenter-split", {"layout": "tall"}, (1080, 1920)) == (1080, 1920)
    assert mb.variant_canvas(root, "presenter-split", None) == (1920, 1080)
    with pytest.raises(SystemExit):
        mb.variant_canvas(root, "presenter-split", {"layout": "tall"}, (1920, 1080))
    with pytest.raises(SystemExit):
        mb.variant_canvas(root, "presenter-split", {"layout": "wide"}, (1080, 1920))
    with pytest.raises(SystemExit):
        mb.variant_canvas(root, "match-push", None, (1080, 1920))


def test_cli_variant_selects_vars_canvas_and_prefix(mb, sandbox):
    a = sandbox(only="presenter-split")
    a.variant = "tall"
    assert mb.variant_args(a) == ({"layout": "tall"}, (1080, 1920), "tall-frame")
    a.only = "match-push"
    with pytest.raises(SystemExit):
        mb.variant_args(a)


@pytest.mark.parametrize("tag,want", [
    ('<div id="root" data-composition-id="x" data-width="1920" data-height="1080">', (1920, 1080)),
    ('<div id="root" data-height="1080"\n     data-composition-id="x" data-width="1920">', (1920, 1080)),
    ('<div data-width="1920" id="root" data-height="1080">', (1920, 1080)),
    ('<div id="root" data-composition-id="x">', (1080, 1920)),
])
def test_canvas_is_read_by_attribute_name(mb, tmp_path, tag, want):
    (tmp_path / "b").mkdir()
    (tmp_path / "b" / "block.html").write_text(f"<template>{tag}</div></template>")
    assert mb.block_canvas(tmp_path, "b") == want


@pytest.mark.parametrize("tag", ['<div id="root" data-width="1920">', '<div id="root" data-width="19x0" data-height="1080">'])
def test_malformed_canvas_is_an_error(mb, tmp_path, tag):
    (tmp_path / "b").mkdir()
    (tmp_path / "b" / "block.html").write_text(f"<template>{tag}</div></template>")
    with pytest.raises(SystemExit):
        mb.block_canvas(tmp_path, "b")


def frames_of(*times):
    return [{"path": f"/o/frame-{i:02d}-at-{t}s.png", "time": t} for i, t in enumerate(times)]


def test_frames_are_paired_by_the_clis_output_index(mb):
    """Request i gets the CLI's frame i, whatever the file names or reported times say between them."""
    got = mb.pair_frames([2.001, 0.0625, 0, 1.9667], frames_of(2.001, 0.063, 0.0, 1.967))
    assert [Path(p).name for p in got] == ["frame-00-at-2.001s.png", "frame-01-at-0.063s.png", "frame-02-at-0.0s.png", "frame-03-at-1.967s.png"]


def test_two_requests_that_report_the_same_millisecond_are_both_served(mb):
    """1.0 and 1.0004 both come back as time 1: the old time-based matcher refused them as one frame (or paired them crosswise)."""
    got = mb.pair_frames([1.0, 1.0004], frames_of(1, 1))
    assert [Path(p).name for p in got] == ["frame-00-at-1s.png", "frame-01-at-1s.png"]


@pytest.mark.parametrize("ts,frames", [
    ([1.0], frames_of(1.030)),                          # reported time is more than half a frame from the request
    ([1.0, 2.0], frames_of(2.0, 1.0)),                  # the CLI's order is not the request order: refuse, never re-pair by time
    ([1.0], frames_of(1.0, 1.01)),                      # an extra frame nobody asked for
    ([1.0, 2.0], frames_of(1.0)),                       # a missing frame
    ([1.0], [{"path": "/o/f.png"}]),                    # no time
    ([1.0], [{"time": 1.0}]),                           # no path
    ([1.0], None),
])
def test_frame_pairing_refuses_what_it_cannot_prove(mb, ts, frames):
    assert isinstance(mb.pair_frames(ts, frames), str)


def test_snapshot_json_is_read_after_progress_lines(mb):
    out = 'check: starting Chrome\n[hyperframes] loading {the page}\n{\n  "ok": true,\n  "frames": [{"path": "/o/a.png", "time": 1}]\n}\n'
    assert mb.snapshot_json(out) == [{"path": "/o/a.png", "time": 1}]
    assert mb.snapshot_json("no json here") is None and mb.snapshot_json('{"ok": true}') is None


def test_snapshot_json_takes_the_final_top_level_envelope_only(mb):
    """A progress object with a nested `frames` list, or a failed envelope, is not the answer."""
    good = '{"ok": true, "frames": [{"path": "/o/a.png", "time": 1}]}'
    assert mb.snapshot_json('{"meta": {"frames": []}}\n' + good) == [{"path": "/o/a.png", "time": 1}]
    assert mb.snapshot_json('{"ok": false, "frames": [{"path": "/o/x.png", "time": 1}]}') is None
    assert mb.snapshot_json(good + '\n{"meta": {"frames": []}}') == [{"path": "/o/a.png", "time": 1}]


@pytest.mark.parametrize("ts,frames", [
    ([1.0, 1.0004], [{"path": "/o/f.png", "time": 1}, {"path": "/o/f.png", "time": 1}]),   # one image for two requests
    ([1.0], [{"path": "", "time": 1}]),                                                   # an empty path
    ([10 ** 400], [{"path": "/o/f.png", "time": 1}]),                                      # a huge request: an error, not a crash
    ([1.0], [{"path": "/o/f.png", "time": 10 ** 400}]),
    ([float("nan")], [{"path": "/o/f.png", "time": 1}]),
])
def test_frame_pairing_refuses_duplicate_empty_and_extreme_values(mb, ts, frames):
    assert isinstance(mb.pair_frames(ts, frames), str)


PNG = b"\x89PNG\r\n\x1a\n"


def fake_snapshot_run(mb, monkeypatch, tmp, names, paths=None):
    """Stand in for `hyperframes snapshot`: write PNGs named `names` into the -o folder and print the CLI's JSON for them."""
    import subprocess

    def run(cmd, **k):
        out = Path(cmd[cmd.index("-o") + 1])
        out.mkdir(parents=True, exist_ok=True)
        ps = paths if paths is not None else [str(out / n) for n in names]
        for p in ps:
            if p and Path(p).parent.is_dir():
                Path(p).write_bytes(PNG + b"x")
        doc = json.dumps({"ok": True, "frames": [{"path": p, "time": 1} for p in ps]})
        return subprocess.CompletedProcess(cmd, 0, "log line\n" + doc, "")
    monkeypatch.setattr(mb, "run", run)


def test_snapshot_pairs_requests_with_the_cli_frames(mb, tmp_path, monkeypatch):
    import subprocess
    fake_snapshot_run(mb, monkeypatch, tmp_path, ["x0.png", "x1.png"])
    t = tmp_path / "t"
    assert mb.snapshot(tmp_path, [1.0, 1.0004], t, "x") == [t / "x0.png", t / "x1.png"]
    monkeypatch.setattr(mb, "run", lambda *a, **k: subprocess.CompletedProcess(a, 0, "no frames printed", ""))
    with pytest.raises(SystemExit, match="no frame list"):
        mb.snapshot(tmp_path, [1.0], t, "x")


def test_snapshot_refuses_a_duplicate_a_missing_and_an_outside_image(mb, tmp_path, monkeypatch):
    t = tmp_path / "t"
    fake_snapshot_run(mb, monkeypatch, tmp_path, ["x.png", "x.png"])
    with pytest.raises(SystemExit, match="same image path"):
        mb.snapshot(tmp_path, [1.0, 1.0004], t, "x")
    fake_snapshot_run(mb, monkeypatch, tmp_path, [], paths=[str(t / "never-written.png")])
    monkeypatch.setattr(Path, "write_bytes", lambda self, b: 0)       # the image is reported but not on disk
    with pytest.raises(SystemExit, match="not a PNG file inside"):
        mb.snapshot(tmp_path, [1.0], t, "x")
    monkeypatch.undo()
    outside = tmp_path / "elsewhere"
    outside.mkdir()
    fake_snapshot_run(mb, monkeypatch, tmp_path, [], paths=[str(outside / "o.png")])
    with pytest.raises(SystemExit, match="not a PNG file inside"):
        mb.snapshot(tmp_path, [1.0], t, "x")
    fake_snapshot_run(mb, monkeypatch, tmp_path, [], paths=[""])
    with pytest.raises(SystemExit, match="no time or path"):
        mb.snapshot(tmp_path, [1.0], t, "x")


def test_snapshot_refuses_two_paths_for_one_file_and_a_non_png(mb, tmp_path, monkeypatch):
    t = tmp_path / "t"
    alias = [str(t / "x.png"), str(t) + "/./x.png"]          # two path strings, one file
    import subprocess

    def run(cmd, **k):
        out = Path(cmd[cmd.index("-o") + 1])
        out.mkdir(parents=True, exist_ok=True)
        (out / "x.png").write_bytes(PNG + b"x")
        doc = json.dumps({"ok": True, "frames": [{"path": p, "time": 1} for p in alias]})
        return subprocess.CompletedProcess(cmd, 0, doc, "")
    monkeypatch.setattr(mb, "run", run)
    with pytest.raises(SystemExit, match="same file"):
        mb.snapshot(tmp_path, [1.0, 1.0004], t, "x")
    link = ["x.png", "link.png"]

    def run_link(cmd, **k):
        out = Path(cmd[cmd.index("-o") + 1])
        out.mkdir(parents=True, exist_ok=True)
        (out / "x.png").write_bytes(PNG + b"x")
        (out / "link.png").symlink_to("x.png")
        doc = json.dumps({"ok": True, "frames": [{"path": str(out / p), "time": 1} for p in link]})
        return subprocess.CompletedProcess(cmd, 0, doc, "")
    monkeypatch.setattr(mb, "run", run_link)
    with pytest.raises(SystemExit, match="same file"):
        mb.snapshot(tmp_path, [1.0, 1.0004], t, "x")

    def run_text(cmd, **k):
        out = Path(cmd[cmd.index("-o") + 1])
        out.mkdir(parents=True, exist_ok=True)
        (out / "x.png").write_text("not an image")
        doc = json.dumps({"ok": True, "frames": [{"path": str(out / "x.png"), "time": 1}]})
        return subprocess.CompletedProcess(cmd, 0, doc, "")
    monkeypatch.setattr(mb, "run", run_text)
    with pytest.raises(SystemExit, match="not a PNG file"):
        mb.snapshot(tmp_path, [1.0], t, "x")


def test_a_commented_out_root_is_not_the_root(mb, tmp_path):
    (tmp_path / "b").mkdir()
    (tmp_path / "b" / "block.html").write_text('<template><!-- <div id="root" data-width="1080" data-height="1920"> -->'
                                               '<div id="root" data-width="1920" data-height="1080" data-fps="30"></div></template>')
    assert mb.block_canvas(tmp_path, "b") == (1920, 1080) and mb.block_fps(tmp_path, "b") == 30


def test_judgepack_writes_the_portrait_pack_and_the_footage_sheet(mb, sandbox, monkeypatch):
    """Integration on a temp root: a 12-row portrait pack over three sheets, a separate footage sheet, and both times files."""
    from PIL import Image
    a = sandbox()
    seen = {}

    def fake_snapshot(sd, ts, tmp, label):
        tmp.mkdir(parents=True, exist_ok=True)
        w, h = mb.block_canvas(a.root, label)
        seen[label] = list(ts)
        out = []
        for i, t in enumerate(ts):
            p = tmp / f"f{i}-{t}s.png"
            Image.new("RGB", (w, h), (i * 40, 10, 10)).save(p)
            out.append(p)
        return out
    monkeypatch.setattr(mb, "snapshot", fake_snapshot)
    mb.cmd_judgepack(a)
    rep = Path(a.root) / "_reports"
    sheets = sorted((rep / "judge-pack").glob("sheet-*.png"))
    assert [s.name for s in sheets] == ["sheet-1.png", "sheet-2.png", "sheet-3.png"]
    cw, ch = mb.JP_FRAME
    for s in sheets:
        assert Image.open(s).size == (5 * cw + 4 * mb.JP_GAP, 4 * ch + 3 * mb.JP_GAP)   # four rows each: twelve rows in all
    times = json.loads((rep / "judge-pack-times.json").read_text())
    assert sorted(times) == mb.portrait_blocks(a.root) and len(times) == 12
    fw, fh = mb.JP_FRAME_WIDE
    assert Image.open(rep / "judge-pack-footage" / "sheet-footage.png").size == (5 * fw + 4 * mb.JP_GAP, 2 * fh + mb.JP_GAP)
    ft = json.loads((rep / "judge-pack-footage" / "times.json").read_text())
    assert sorted(ft) == mb.FOOTAGE and ft["match-push"]["frames_at_s"] == mb.JP_TIMES["match-push"]
    assert not set(times) & set(mb.FOOTAGE)


def test_footage_list_is_one_list(mb):
    """mb.FOOTAGE feeds the judge pack, overlay and daily builder; D7 keeps its own copy and must agree."""
    d7 = (ME / "08-audit" / "checks" / "D7.py").read_text()
    d7_footage = json.loads(re.search(r"^FOOTAGE = (\[[^\]\n]*\])", d7, re.M).group(1))
    d7_expect = re.findall(r'"([a-z-]+)"', re.search(r"^EXPECT = \[(.*?)\]", d7, re.M | re.S).group(1))
    assert d7_footage == mb.FOOTAGE
    assert mb.portrait_blocks(mb.ROOT_DEFAULT) == sorted(d7_expect) and len(d7_expect) == 12
    for n in mb.FOOTAGE:
        assert mb.block_canvas(mb.ROOT_DEFAULT, n) == (1920, 1080)


def test_daily_builder_catalog_excludes_footage(mb):
    import importlib.util, sys
    build = ME / "06-templates" / "video" / "daily-v1" / "build.py"
    spec = importlib.util.spec_from_file_location("daily_build_for_test", build)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["daily_build_for_test"] = mod
    try:
        spec.loader.exec_module(mod)
        cat = mod.catalog()
    finally:
        sys.modules.pop("daily_build_for_test", None)
    assert cat == set(mb.portrait_blocks(mb.ROOT_DEFAULT)) and not cat & set(mb.FOOTAGE)


def test_overlay_refuses_a_footage_block(mb, sandbox):
    a = sandbox(only="presenter-split")
    with pytest.raises(SystemExit, match="footage"):
        mb.cmd_overlay(a)


def test_judgepack_pack_is_the_twelve(mb):
    names = mb.portrait_blocks(mb.ROOT_DEFAULT)
    assert len(names) == 12 and not set(names) & set(mb.FOOTAGE)
    ts = mb.JP_TIMES["match-push"]
    assert any(1.9667 <= t < 2.0 for t in ts) and any(2.0 <= t < 2.0333 for t in ts), "match-push judge frames must straddle the cut"


# ---------------- mount contract: extreme numbers, and the fps a footage block must declare ----------------
@pytest.mark.parametrize("fps,start", [
    (30, 1e308), (30, 10 ** 400), (30, -(10 ** 400)), (30, float("inf")), (30, 2 ** 40), (30, 1e300),
    (10 ** 400, 0), (1e308, 0), (float("inf"), 0), (30, True), (True, 0), (30, "0"), (None, 0),
])
def test_mount_contract_never_raises_on_an_extreme_number(mb, fps, start):
    errs = mb.mount_contract(mb.ROOT_DEFAULT, "match-push", fps, start)
    assert errs and all(isinstance(e, str) for e in errs)


def test_mount_contract_accepts_a_large_but_whole_frame_start(mb):
    assert mb.mount_contract(mb.ROOT_DEFAULT, "match-push", 30, 3600) == []
    assert mb.mount_contract(mb.ROOT_DEFAULT, "match-push", 30, 10 ** 6) == []


def test_a_footage_block_must_declare_data_fps_30(mb, tmp_path):
    """A footage block with no data-fps used to pass (only a wrong value failed); a portrait block may still omit it."""
    for name in ("match-push", "hook-title"):
        (tmp_path / name).mkdir()
        (tmp_path / name / "block.html").write_text('<template><div id="root" data-composition-id="x"></div></template>')
    errs = mb.mount_contract(tmp_path, "match-push")
    assert any("must declare data-fps=30" in e for e in errs), errs
    assert mb.mount_contract(tmp_path, "hook-title") == []
    (tmp_path / "match-push" / "block.html").write_text('<template><div id="root" data-fps="30"></div></template>')
    assert mb.mount_contract(tmp_path, "match-push") == []
    (tmp_path / "match-push" / "block.html").write_text('<template><div id="root" data-fps="24"></div></template>')
    assert any("data-fps=24" in e for e in mb.mount_contract(tmp_path, "match-push"))


def test_staging_refuses_a_footage_block_without_data_fps(mb, sandbox):
    a = sandbox()
    bp = Path(a.root) / "presenter-split" / "block.html"
    bp.write_text(bp.read_text().replace(' data-fps="30"', "", 1))
    with pytest.raises(SystemExit, match="must declare data-fps=30"):
        mb.stage_one(a, "presenter-split")


# ---------------- media sources must exist under _shared/media before the stage is replaced ----------------
def test_staging_refuses_a_media_source_that_is_not_a_file_and_keeps_the_old_stage(mb, sandbox):
    a = sandbox()
    old = mb.stage_one(a, "match-push")
    keep = old / "marker.txt"
    keep.write_text("the previous stage")
    for bad in ("assets/media/not-there.mp4", "assets/media/sub/x.webm", "assets/media/.."):
        with pytest.raises(SystemExit, match=r"media: match-push\.src_b"):
            mb.stage_one(a, "match-push", {"src_b": bad}, validate=False)
        assert keep.read_text() == "the previous stage", "the stage was replaced before the media check"
    (Path(a.root) / "_shared" / "media" / "dir.mp4").mkdir()   # a directory is not a file
    with pytest.raises(SystemExit, match="src_a"):
        mb.stage_one(a, "match-push", {"src_a": "assets/media/dir.mp4"})
    assert keep.read_text() == "the previous stage"


def test_staging_refuses_a_media_symlink_that_leaves_the_media_folder(mb, sandbox, tmp_path):
    a = sandbox()
    outside = tmp_path / "outside.mp4"
    outside.write_bytes(b"x")
    (Path(a.root) / "_shared" / "media" / "escape.mp4").symlink_to(outside)
    assert mb.media_errors(a.root, "match-push", {"src_a": "assets/media/escape.mp4"})
    with pytest.raises(SystemExit, match="src_a"):
        mb.stage_one(a, "match-push", {"src_a": "assets/media/escape.mp4"})


def test_media_check_covers_the_defaults_and_good_overrides(mb, sandbox):
    a = sandbox()
    assert mb.media_errors(a.root, "match-push") == [] and mb.media_errors(a.root, "presenter-split", {}) == []
    assert mb.media_errors(a.root, "match-push", {"src_a": "assets/media/fixture-alpha-b.webm", "wipe": "right"}) == []
    (Path(a.root) / "_shared" / "media" / "synth-screen-b.mp4").unlink()   # a missing default is caught with no override at all
    errs = mb.media_errors(a.root, "match-push")
    assert errs and "src_b" in errs[0]
    with pytest.raises(SystemExit, match="src_b"):
        mb.stage_one(a, "match-push")


# ---------------- validators: multipleOf must be above 0 ----------------
@pytest.mark.parametrize("bad", [0, 0.0, -1, -0.5, "0.5", None, True, float("inf")])
def test_a_schema_multiple_of_at_or_below_zero_is_an_error_not_a_crash(mb, bad):
    errs = mb.check_value("b.x", {"type": "number", "multipleOf": bad}, 1)
    assert errs and "multipleOf" in errs[0] and "above 0" in errs[0], errs


def test_a_positive_multiple_of_still_judges_the_value(mb):
    assert mb.check_value("b.x", {"type": "number", "multipleOf": 0.5}, 1.5) == []
    assert any("not a multiple" in e for e in mb.check_value("b.x", {"type": "number", "multipleOf": 0.5}, 1.3))


# ---------------- text is cut by code point ----------------
NODE_TXT = r"""
const e = "\u{1F600}", max = 24;
const full = e.repeat(max), over = "a" + e.repeat(max + 5) + "tail";   // odd UTF-16 offset: a UTF-16 slice would split a pair
console.log(JSON.stringify({ n_full: Array.from(txt(full, max)).length, n_over: Array.from(txt(over, max)).length,
  same: txt(full, max) === full, lone: /[\ud800-\udbff](?![\udc00-\udfff])|(?<![\ud800-\udbff])[\udc00-\udfff]/.test(txt(over, max)),
  none: txt(undefined, 5), num: txt(7, 5), plain: txt("abcdef", 3) }));
"""


@pytest.mark.parametrize("name,field", [("match-push", "label_a"), ("presenter-split", "label")])
def test_text_is_cut_by_code_point_like_the_schema_counts(mb, name, field):
    """JSON Schema maxLength and mb's check_vars count code points, so the block's txt() must keep every emoji the schema allows
    and never split one in half. txt() is read from the shipped block.html and run in node (a UTF-16 slice kept 12 of 24)."""
    import shutil, subprocess
    node = shutil.which("node")
    assert node, "node is needed to run the block's own txt()"
    line = re.search(r"^const txt = .*;$", (MOTION / name / "block.html").read_text(), re.M).group(0)
    out = subprocess.run([node, "-e", line + NODE_TXT], capture_output=True, text=True, timeout=30)
    assert out.returncode == 0, out.stderr
    assert json.loads(out.stdout) == {"n_full": 24, "n_over": 24, "same": True, "lone": False, "none": "", "num": "", "plain": "abc"}
    limit = json.loads((MOTION / name / "params.schema.json").read_text())["properties"][field]["maxLength"]
    assert mb.check_vars(mb.ROOT_DEFAULT, name, {field: "\U0001F600" * limit}) == []          # the schema allows `limit` code points
    assert mb.check_vars(mb.ROOT_DEFAULT, name, {field: "\U0001F600" * (limit + 1)})


# ---------------- ZAB-179 round 2: every media source, plan-before-delete, exact attributes ----------------
def keep_marker(mb, a, block="match-push"):
    old = mb.stage_one(a, block)
    (old / "marker.txt").write_text("the previous stage")
    return old / "marker.txt"


@pytest.mark.parametrize("bad", ["assets/media/missing.png", "http://127.0.0.1:9/x.png", "assets/media/../../etc/passwd", "../outside.png", "", None, 7])
def test_screen_frame_zoom_src_is_judged_like_every_media_source(mb, sandbox, bad):
    """screen-frame-zoom names its media key `src`, not `src_*`: it used to bypass the check and replace the old stage."""
    a = sandbox()
    keep = keep_marker(mb, a, "screen-frame-zoom")
    with pytest.raises(SystemExit, match=r"media: screen-frame-zoom\.src"):
        mb.stage_one(a, "screen-frame-zoom", {"src": bad}, validate=False)
    assert keep.read_text() == "the previous stage"
    assert mb.media_errors(a.root, "screen-frame-zoom") == []
    (Path(a.root) / "_shared" / "media" / "rehearsal-terminal.png").unlink()
    with pytest.raises(SystemExit, match=r"media: screen-frame-zoom\.src"):
        mb.stage_one(a, "screen-frame-zoom")
    assert keep.read_text() == "the previous stage"


def test_screen_frame_zoom_schema_carries_the_local_path_pattern(mb):
    errs = mb.check_vars(mb.ROOT_DEFAULT, "screen-frame-zoom", {"src": "https://example.com/a.png"})
    assert errs and "screen-frame-zoom.src" in errs[0]
    assert mb.check_vars(mb.ROOT_DEFAULT, "screen-frame-zoom", {"src": "assets/media/rehearsal-terminal.png"}) == []


@pytest.mark.parametrize("bad", ["../outside.mp4", "/etc/passwd", "http://127.0.0.1/b.mp4", "", None, 3, "assets/media/", "assets/media//x.mp4",
                                 "assets/media/synth-screen-b.mp4/", "assets/media/\\x.mp4"])
def test_a_source_outside_the_media_namespace_is_an_error_not_skipped(mb, sandbox, bad):
    a = sandbox()
    keep = keep_marker(mb, a)
    errs = mb.media_errors(a.root, "match-push", {"src_b": bad})
    assert errs and "src_b" in errs[0], errs
    with pytest.raises(SystemExit, match="src_b"):
        mb.stage_one(a, "match-push", {"src_b": bad}, validate=False)   # validate=False: the media check itself must refuse
    assert keep.read_text() == "the previous stage"


def test_a_schema_default_outside_the_media_folder_fails_a_plain_stage(mb, sandbox):
    """Plain `mb stage` has no override: the schema's own default must be judged, not skipped."""
    a = sandbox()
    keep = keep_marker(mb, a)
    sp = Path(a.root) / "match-push" / "params.schema.json"
    sp.write_text(sp.read_text().replace('"assets/media/synth-screen-b.mp4"', '"../outside.mp4"', 1))
    with pytest.raises(SystemExit, match=r"media: match-push\.src_b"):
        mb.stage_one(a, "match-push")
    assert keep.read_text() == "the previous stage"


def test_the_markup_src_a_render_loads_is_judged_not_only_the_schema_default(mb, sandbox):
    """Change only block.html's video src (schema and variable defaults intact): the render would load the missing file."""
    a = sandbox()
    keep = keep_marker(mb, a)
    bp = Path(a.root) / "match-push" / "block.html"
    t = bp.read_text()
    assert t.count('src="assets/media/synth-screen-b.mp4" data-var-src="src_b"') == 1
    bp.write_text(t.replace('src="assets/media/synth-screen-b.mp4" data-var-src="src_b"', 'src="assets/media/gone.mp4" data-var-src="src_b"'))
    with pytest.raises(SystemExit, match=r"media: match-push\.src_b \(markup src\)"):
        mb.stage_one(a, "match-push")
    assert keep.read_text() == "the previous stage"
    assert mb.media_errors(a.root, "match-push", {"src_b": "assets/media/synth-screen-b.mp4"}) == []   # an override replaces the markup src


def test_a_video_with_no_static_src_is_judged_through_its_binding(mb, sandbox):
    """HyperFrames resolves data-var-src for a video that has no src attribute: staging must accept it when the default is a valid file."""
    a = sandbox()
    bp = Path(a.root) / "match-push" / "block.html"
    t = bp.read_text()
    old = 'src="assets/media/synth-screen-b.mp4" data-var-src="src_b"'
    assert t.count(old) == 1
    bp.write_text(t.replace(old, 'data-var-src="src_b"'))
    assert mb.media_errors(a.root, "match-push") == []
    mb.stage_one(a, "match-push")
    sch = Path(a.root) / "match-push" / "params.schema.json"
    doc = json.loads(sch.read_text())
    doc["properties"]["src_b"]["default"] = "assets/media/gone.mp4"          # the binding's default is still judged
    sch.write_text(json.dumps(doc))
    assert any("src_b" in e and "schema default" in e for e in mb.media_errors(a.root, "match-push"))


def test_a_media_symlink_loop_is_an_error_not_a_crash(mb, sandbox):
    a = sandbox()
    loop = Path(a.root) / "_shared" / "media" / "loop.mp4"
    loop.symlink_to(loop.name)
    errs = mb.media_errors(a.root, "match-push", {"src_a": "assets/media/loop.mp4"})
    assert errs and "src_a" in errs[0]


def test_a_media_folder_that_leaves_the_tree_is_refused(mb, sandbox, tmp_path):
    a = sandbox()
    media = Path(a.root) / "_shared" / "media"
    outside = tmp_path / "elsewhere"
    media.rename(outside)
    media.symlink_to(outside)
    errs = mb.media_errors(a.root, "match-push")
    assert errs and "not a folder inside" in errs[0]


def test_stage_plans_every_selected_block_before_replacing_any_stage(mb, sandbox):
    """A bad later block must not cost an earlier block its stage."""
    a = sandbox(only="match-push,presenter-split")
    mb.stage_one(a, "match-push")
    keep = Path(a.stage) / "match-push" / "marker.txt"
    keep.write_text("the previous stage")
    (Path(a.root) / "_shared" / "media" / "synth-presenter.mp4").unlink()   # presenter-split (sorted after match-push) now fails
    with pytest.raises(SystemExit, match="src_presenter"):
        mb.cmd_stage(a)
    assert keep.read_text() == "the previous stage"


def test_stage_builds_the_host_before_deleting_the_old_stage(mb, sandbox):
    a = sandbox()
    keep = keep_marker(mb, a)
    with pytest.raises(SystemExit, match="not valid JSON"):
        mb.stage_one(a, "match-push", {"amount": float("nan")}, validate=False)
    assert keep.read_text() == "the previous stage"


def test_rebrand_test_judges_media_on_the_real_tree_before_copying(mb, sandbox, tmp_path):
    """copytree dereferences symlinks, so a default linked to a file outside _shared/media would pass in the copy."""
    a = sandbox(only="match-push")
    outside = tmp_path / "outside.mp4"
    outside.write_bytes(b"x")
    f = Path(a.root) / "_shared" / "media" / "synth-screen-b.mp4"
    f.unlink()
    f.symlink_to(outside)
    with pytest.raises(SystemExit, match=r"media: match-push\.src_b"):
        mb.cmd_rebrand(a)


@pytest.mark.parametrize("tag", [
    '<div id="root" x-data-width="1080" x-data-height="1920">',                           # prefixed look-alikes are not the attributes
    '<div id="root" data-width="1920" data-width="1080" data-height="1080">',              # a repeated attribute
    '<div id="root" data-width="1920">',
])
def test_canvas_attributes_match_by_exact_name(mb, tmp_path, tag):
    (tmp_path / "b").mkdir()
    (tmp_path / "b" / "block.html").write_text(f"<template>{tag}</div></template>")
    if "x-data-width" in tag:
        assert mb.block_canvas(tmp_path, "b") == (1080, 1920)      # neither real attribute is declared: the portrait default
        assert "data-width" not in mb.first_attrs(mb.root_attrs(tmp_path, "b"))
    else:
        with pytest.raises(SystemExit):
            mb.block_canvas(tmp_path, "b")


@pytest.mark.parametrize("tag,fps", [
    ('<div id="root" x-data-fps="30">', None), ("<div id=\"root\" data-fps='30'>", 30), ('<div data-fps = "30" id="root">', 30),
    ('<div id="root" data-fps="24" data-fps="30">', 24),
])
def test_fps_attribute_is_read_by_exact_name_and_any_quoting(mb, tmp_path, tag, fps):
    (tmp_path / "b").mkdir()
    (tmp_path / "b" / "block.html").write_text(f"<template>{tag}</div></template>")
    assert mb.block_fps(tmp_path, "b") == fps


def test_a_look_alike_fps_does_not_satisfy_a_footage_block(mb, tmp_path):
    (tmp_path / "match-push").mkdir()
    (tmp_path / "match-push" / "block.html").write_text('<template><div id="root" x-data-fps="30"></div></template>')
    assert any("must declare data-fps=30" in e for e in mb.mount_contract(tmp_path, "match-push"))


@pytest.mark.parametrize("bad", [0, 0.0, -1, "0.5", None])
def test_a_bad_multiple_of_is_an_error_on_a_property_with_a_non_numeric_value_or_no_default(mb, sandbox, bad):
    assert any("multipleOf" in e for e in mb.check_value("b.s", {"type": "string", "multipleOf": bad}, "text"))
    a = sandbox()
    sp = Path(a.root) / "match-push" / "params.schema.json"
    s = json.loads(sp.read_text())
    s["properties"]["wipe"]["multipleOf"] = bad          # a string property with a valid default
    s["properties"]["extra"] = {"type": "string", "multipleOf": bad}   # and one with no default at all
    sp.write_text(json.dumps(s))
    errs = mb.check_defaults(a.root, "match-push")
    assert any("match-push.wipe" in e and "multipleOf" in e for e in errs) and any("match-push.extra" in e and "multipleOf" in e for e in errs), errs


def test_an_oversized_multiple_of_formats_without_crashing(mb):
    errs = mb.check_value("b.x", {"type": "number", "multipleOf": 10 ** 5000}, 1)
    assert errs and all(isinstance(e, str) for e in errs)

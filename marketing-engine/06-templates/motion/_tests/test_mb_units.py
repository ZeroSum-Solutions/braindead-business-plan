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
    ("match-push", {"push_s": 0.33}, "push_s"),
    ("match-push", {"swap_frames": 1.5}, "swap_frames"),
    ("match-push", {"swap_frames": 3}, "swap_frames"),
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
    ("match-push", {"push_s": p}) for p in (0.2, 0.3, 0.35, 0.45, 0.55, 0.6)] + [
    ("match-push", {"amount": -15, "swap_frames": 2, "src_a": "assets/media/fixture-edge-a.mp4", "wipe": "right"}),
    ("presenter-split", {"presenter_x": 0.35, "presenter_y": 0.07, "example_x": 1, "caption": "W" * 40, "layout": "tall"}),
])
def test_schema_valid_overrides_pass(mb, block, vars_json):
    assert mb.check_vars(mb.ROOT_DEFAULT, block, vars_json) == []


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
                assert p["minLength"] == 1 and p["pattern"].startswith("^assets/")
    sw = json.loads((MOTION / "match-push" / "params.schema.json").read_text())["properties"]["swap_frames"]
    assert sw["type"] == "integer"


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


def test_snapshot_refuses_times_that_collide(mb, tmp_path):
    with pytest.raises(SystemExit, match="repeat"):
        mb.snapshot(tmp_path, [1.0, 1.0004], tmp_path / "o", "x")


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

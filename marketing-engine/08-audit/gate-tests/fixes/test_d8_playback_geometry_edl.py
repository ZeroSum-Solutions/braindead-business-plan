"""D8 rejects discontinuous playback, displaced overlays and stale EDL receipts."""
import ast
import importlib.util
import json
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

spec = importlib.util.spec_from_file_location("d8_current_fixtures", Path(__file__).with_name("test_d8_acceptance.py"))
fixtures = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixtures)
d8 = fixtures.d8


class PlaybackTrace(unittest.TestCase):
    def replay(self, target="vCut", defect=None):
        def event(id, kind, t, clock, **kw):
            return dict(id=id, kind=kind, t=t, clock=clock, src="fixture", paused=False,
                        seeking=False, rate=4 if id == target and defect == "fast" else 1) | kw
        events = [event("vCut", "play", 2, 0), event("vOrig", "play", 0, 0)]
        for step in range(1, 81):
            clock = step * 50
            for id, offset in (("vCut", 2), ("vOrig", 0)):
                t = offset + step / 20
                if id == target and defect == "paused":
                    t = offset if step < 80 else offset + 4
                events.append(event(id, "progress", t, clock, paused=id == target and defect == "paused"))
            if step == 40:
                events.append(event("vOrig", "seeked", 2, clock + 1))
        if defect == "paused":
            events.insert(2, event(target, "pause", 2 if target == "vCut" else 0, 1, paused=True))
        if defect == "pause_resume":
            # Full timeline coverage after resuming still does not prove continuous playback.
            for e in events:
                if e["clock"] >= 1000:
                    e["clock"] += 1000
            events += [event(target, "pause", 3 if target == "vCut" else 1, 1000, paused=True),
                       event(target, "play", 3 if target == "vCut" else 1, 2000)]
            events.sort(key=lambda e: e["clock"])
        events.append(event("vCut", "pause", 6, events[-1]["clock"] + 1, paused=True))
        p, row, video, rules = (MagicMock() for _ in range(4))
        row.count.return_value = 1
        row.nth.return_value = row
        row.locator.return_value = row
        row.is_visible.return_value = True
        row.inner_text.return_value = "00:04"
        rules.count.return_value = 9
        video.evaluate.side_effect = lambda code: 8 if "duration" in code else 6
        p.locator.side_effect = lambda s: rules if s == "#ruleRows tr" else video if s in ("#vCut", "#vOrig") else row
        p.evaluate.return_value = events
        expected = dict(rules=[], edl=dict(duration=8, cuts=[dict(out_t=4, src_before=4, src_after=5)]),
                        excerpts=dict(cuts=[dict(before=dict(src_s=2, src_e=4, x_s=0), after=dict(src_s=5, src_e=7, x_s=2))]))
        def require(ok):
            if not ok:
                raise AssertionError("replay rejected")
        scope = dict(p=p, expected=expected, require=require, binding=lambda *a: None, media_url=lambda *a: None)
        node = next(n for n in ast.walk(ast.parse(d8.BROWSER)) if isinstance(n, ast.FunctionDef) and n.name == "replay")
        exec(compile(ast.Module(body=[node], type_ignores=[]), "D8 replay", "exec"), scope)
        scope["replay"]()

    def test_both_continuous_normal_speed_traces_pass(self):
        self.replay()

    def test_each_player_requires_continuous_normal_speed_progress(self):
        for target in ("vCut", "vOrig"):
            for defect in ("paused", "pause_resume", "fast"):
                with self.subTest(target=target, defect=defect), self.assertRaises(AssertionError):
                    self.replay(target, defect)

    def test_init_script_samples_both_players(self):
        self.assertIn("querySelectorAll('#vCut,#vOrig')", d8.BROWSER)


class RenderedOverlays(unittest.TestCase):
    setUp = fixtures.D8Acceptance.setUp
    write = fixtures.D8Acceptance.write
    browser_fixture = fixtures.D8Browser.browser_fixture
    probe_fixture = fixtures.D8Browser.probe_fixture

    def test_aligned_control_and_displaced_or_scaled_overlays(self):
        expected = self.browser_fixture()
        page = self.pack / "review.html"
        original = page.read_text()
        control = self.probe_fixture(expected)
        self.assertTrue(control["checks"]["replay"], control)
        self.assertTrue(control["checks"]["overlays"], control)
        for css in ("#overlay svg{transform:translateX(80px)}",
                    "#overlay svg{height:50%!important}",
                    "#overlay svg rect{transform:translateY(100px)}"):
            page.write_text(original.replace("</style>", css + "</style>"))
            with self.subTest(css=css):
                self.assertFalse(self.probe_fixture(expected)["checks"]["overlays"])


class OverlayGeometry(unittest.TestCase):
    def overlays(self, *, offset=0, scale=1, rect_offset=0, corners_offset=0):
        video = dict(x=10, y=20, width=108, height=192)
        box = dict(video, x=video["x"] + offset, height=video["height"] * scale)
        band = dict(x=[0, 1080], y=[300, 1200])
        caption = dict(x=[80, 880], y=[1000, 1200])
        rects = []
        for b in (band, caption):
            rects.append(dict(x=b["x"][0], y=b["y"][0], w=b["x"][1]-b["x"][0], h=b["y"][1]-b["y"][0],
                              visible=True, fill=True, stroke=True, rendered=dict(
                                  x=10+b["x"][0]/10+rect_offset, y=20+b["y"][0]/10,
                                  width=(b["x"][1]-b["x"][0])/10, height=(b["y"][1]-b["y"][0])/10)))
        p, phone, svg, player, rectangles = (MagicMock() for _ in range(5))
        p.locator.return_value.filter.return_value = phone
        phone.count.return_value = 1
        phone.is_visible.return_value = True
        phone.locator.side_effect = lambda s: player if s == "video" else svg if s == "svg" else rectangles
        player.evaluate.return_value = True
        player.bounding_box.return_value = video
        svg.is_visible.return_value = True
        svg.get_attribute.return_value = "0 0 1080 1920"
        svg.bounding_box.return_value = box
        svg.evaluate.return_value = [[10+corners_offset, 20], [118+corners_offset, 20],
                                     [118+corners_offset, 212], [10+corners_offset, 212]]
        rectangles.evaluate_all.return_value = rects
        expected = dict(zones=dict(platform_clear_bands={k: dict(bands_px=[band]) for k in ("tiktok", "reels")},
                                   adopted=dict(caption_band=caption)))
        def require(ok):
            if not ok:
                raise AssertionError("overlay rejected")
        scope = dict(p=p, expected=expected, require=require, binding=lambda *a: None)
        node = next(n for n in ast.walk(ast.parse(d8.BROWSER)) if isinstance(n, ast.FunctionDef) and n.name == "overlays")
        exec(compile(ast.Module(body=[node], type_ignores=[]), "D8 overlays", "exec"), scope)
        scope["overlays"]()

    def test_aligned_rendered_bands_pass(self):
        self.overlays()

    def test_displaced_or_shrunken_svg_fails(self):
        for mutation in (dict(offset=80), dict(scale=0.5)):
            with self.subTest(mutation=mutation), self.assertRaises(AssertionError):
                self.overlays(**mutation)

    def test_local_rect_coordinates_cannot_hide_rendered_displacement(self):
        with self.assertRaises(AssertionError):
            self.overlays(rect_offset=10)

    def test_matching_outer_boxes_cannot_hide_viewbox_displacement(self):
        with self.assertRaises(AssertionError):
            self.overlays(corners_offset=10)


class CurrentEdlReplay(unittest.TestCase):
    setUp = fixtures.D8Acceptance.setUp
    write = fixtures.D8Acceptance.write

    def prepare(self):
        self.write("edl.json", {"duration": 4, "settings": {"restore_src": []}})
        self.write("inputs.json", {"duration": 4})
        module = self.root / "03-pipelines/cut"
        module.mkdir(parents=True)
        (module / "__init__.py").write_text("")
        (module / "edl.py").write_text("def build_edl(duration):\n    return {'duration': duration, 'settings': {}}\n")
        (module / "run.py").write_text('''import json
from . import edl
def replay(pack):
    inp = json.loads((pack / 'inputs.json').read_text())
    rebuilt = edl.build_edl(inp['duration'])
    rebuilt['settings']['restore_src'] = []
    return {'identical_edl': True, 'model_calls': 0}
''')
        engine = self.root / "bin/engine.py"
        engine.parent.mkdir()
        engine.write_text('''import json, sys
from pathlib import Path
from cut import run
assert sys.argv[3:] == ['cut', 'replay', '--day', '01', '--version', '1']
pack = Path(sys.argv[2]) / '07-outputs/acceptance-01/day01/v1'
print(json.dumps(run.replay(pack)))
''')
        (self.pack.parent / "recovery-test.json").write_text(json.dumps({"ok": True, "edl_replay": {"identical_edl": True, "model_calls": 0}}))
        return module

    def measure(self):
        with patch.object(d8, "isolated", side_effect=lambda tmp, argv, **kw: (list(map(str, argv)), {"PYTHONDONTWRITEBYTECODE": "1"})):
            return d8.edl_replay_part(self.ctx, self.root)

    def test_current_rebuild_matches_including_post_build_settings(self):
        self.prepare()
        part = self.measure()
        self.assertTrue(part[1], part)

    def test_success_receipt_without_rebuild_fails(self):
        module = self.prepare()
        (module / "run.py").write_text("def replay(pack):\n    return {'identical_edl': True, 'model_calls': 0}\n")
        part = self.measure()
        self.assertFalse(part[1], part)
        self.assertIn("exit 1", part[2])

    def test_changed_inputs_fail_despite_old_success_receipt(self):
        self.prepare()
        self.write("inputs.json", {"duration": 5})
        part = self.measure()
        self.assertFalse(part[1], part)
        self.assertIn("independently identical EDL False", part[2])

    def test_broken_builder_fails_despite_successful_command(self):
        module = self.prepare()
        (module / "edl.py").write_text("def build_edl(duration):\n    return {'duration': duration + 1, 'settings': {}}\n")
        part = self.measure()
        self.assertFalse(part[1], part)
        self.assertIn("exit 0", part[2])

    def test_replay_cannot_rewrite_the_pack_to_match(self):
        module = self.prepare()
        script = (module / "run.py").read_text().replace("    return {", "    (pack / 'edl.json').write_text(json.dumps(rebuilt))\n    return {")
        (module / "run.py").write_text(script)
        self.write("inputs.json", {"duration": 5})
        part = self.measure()
        self.assertFalse(part[1], part)
        self.assertIn("packs intact False", part[2])

    def test_retiming_includes_independent_edl_result_even_after_failure(self):
        part = ("current EDL", False, "rebuild differs")
        with patch.object(d8, "scratch_root", side_effect=ValueError("fixture")), \
             patch.object(d8, "edl_replay_part", return_value=part) as replay, \
             patch.object(d8, "recovery_part", return_value=("recovery", True, "")):
            parts = d8.retime_parts(self.ctx)
        replay.assert_called_once()
        self.assertIn(part, parts)


if __name__ == "__main__":
    unittest.main()

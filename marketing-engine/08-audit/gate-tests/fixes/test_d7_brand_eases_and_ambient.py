"""Exercise D7's motion part without running the verifier or remote tools."""
import importlib.util
import json
import sys
import tempfile
import unittest
from contextlib import ExitStack
from pathlib import Path
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("d7_motion", ENGINE / "08-audit/checks/D7.py")
d7 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d7)


class D7Motion(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "d7-motion")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D7")
        self.block = self.ctx.path(f"{d7.M}/hook-title/block.html")
        self.block.parent.mkdir(parents=True)
        self.brand = {"color": {"accent": "#112233"}, "motion": {"ease_arrive": "expo.out"}}
        self.ctx.path("05-brand").mkdir()

    def scan(self, code, css=""):
        self.ctx.path("05-brand/brand.json").write_text(json.dumps(self.brand))
        self.block.write_text(f'<style>{css}</style><div id="seam" class="seam"></div>'
                              f'<h1 id="title">Title</h1><script>{code}</script>')
        with ExitStack() as stack:
            stack.enter_context(patch.object(d7, "scratch_sh", return_value=Cmd([], 0, "PASS", 0)))
            for name in ("direct_validate", "direct_copy", "direct_tokens", "direct_rebrand", "final_blocks_parts"):
                stack.enter_context(patch.object(d7, name, return_value=[]))
            stack.enter_context(patch.object(d7, "motion_panel_part", return_value=("panel", True, "")))
            result = d7.run(self.ctx)
        return next(p for p in result["parts"] if p["name"].startswith("an independent scan"))

    def test_brand_linear_aliases_cannot_pass_ui_entrances(self):
        for alias in ("none", "linear", "power0", "power0.none", "power0.in", "power0.out",
                      "power0.inOut", "Linear.easeNone", "Linear.easeIn", "Power0.easeOut"):
            self.brand["motion"]["ease_arrive"] = alias
            for ref in ("BRAND.motion.ease_arrive", "B.motion.ease_arrive"):
                with self.subTest(alias=alias, ref=ref):
                    part = self.scan(f'tl.to("#title", {{opacity:1, ease:{ref}}}, 0);')
                    self.assertFalse(part["ok"], part)

    def test_missing_brand_ease_fails_closed(self):
        part = self.scan('tl.to("#title", {opacity:1, ease:BRAND.motion.ease_missing}, 0);')
        self.assertFalse(part["ok"], part)

    def test_nonlinear_brand_helpers_still_pass(self):
        part = self.scan('tl.fromTo(targets, {y:20}, {y:0, ease:o.ease || B.motion.ease_arrive}, at);')
        self.assertTrue(part["ok"], part)

    def test_literal_and_legacy_linear_aliases_are_rejected(self):
        for ease in ('"power0"', '"linear.inOut"', '"Power0.easeNone"', "Linear.easeNone", "Power0.easeInOut"):
            with self.subTest(ease=ease):
                self.assertFalse(self.scan(f'tl.to("#title", {{x:1, ease:{ease}}}, 0);')["ok"])

    def test_marked_ambient_rotation_passes(self):
        for code in ('tl.to("#seam", {rotation:360, ease:"none"}, 0); // constant-motion',
                     'tl.fromTo("#seam", {rotation:0}, {rotation:360, /*constant-motion*/ ease:"none"}, 0);',
                     '/*constant-motion*/ gsap.to(\n"#seam", {rotation:360,\nease:"none"});'):
            with self.subTest(code=code):
                self.assertTrue(self.scan(code)["ok"])

    def test_ambient_brand_ease_is_resolved_per_target(self):
        self.brand["motion"]["ease_arrive"] = "power0.none"
        part = self.scan('tl.to("#seam", {rotation:360, ease:BRAND.motion.ease_arrive /*constant-motion*/}, 0);')
        self.assertTrue(part["ok"], part)

    def test_marker_cannot_exempt_ui_or_mixed_targets(self):
        for target in ('"#title"', '"#seam, #title"', '["#seam", "#title"]', "targets"):
            with self.subTest(target=target):
                self.assertFalse(self.scan(f'tl.to({target}, {{x:1, ease:"none"}}, 0); // constant-motion')["ok"])

    def test_ambient_exemption_does_not_leak_to_neighboring_ui(self):
        for separator in (" ", "\n"):
            code = ('tl.to("#seam", {rotation:360, ease:"none" /*constant-motion*/}, 0);' + separator
                    + 'tl.to("#title", {opacity:1, ease:"none"}, 0);')
            self.assertFalse(self.scan(code)["ok"])

    def test_comments_are_not_motion(self):
        self.assertTrue(self.scan('// tl.to("#title", {ease:"none"});\n/* ease:Power0.easeNone */')["ok"])

    def test_ambient_marker_does_not_waive_other_bans(self):
        part = self.scan('tl.to("#seam", {rotation:360, ease:"none" /*constant-motion*/});',
                         '#seam {transform:scale(0); transition:all .5s;}')
        self.assertFalse(part["ok"], part)

    def test_css_ui_remains_checked_with_ambient_marker(self):
        self.assertFalse(self.scan("", '/*constant-motion*/ #title {animation:spin 2s linear;}')["ok"])

    def test_marked_css_ambient_motion_passes(self):
        self.assertTrue(self.scan("", '#seam {animation:spin 2s linear; /*constant-motion*/}')["ok"])

    def test_css_ambient_exemption_cannot_cover_ui(self):
        for css in ('#seam, #title {animation:spin 2s linear; /*constant-motion*/}',
                    '#seam {animation:spin 2s linear; /*constant-motion*/} #title {transition:opacity 1s linear;}'):
            with self.subTest(css=css):
                self.assertFalse(self.scan("", css)["ok"])

    def test_ambient_callback_cannot_hide_linear_ui_tween(self):
        part = self.scan('tl.to("#seam", {rotation:360, ease:"none", onComplete:()=>{'
                         'tl.to("#title", {opacity:1, ease:"none"});} /*constant-motion*/});')
        self.assertFalse(part["ok"], part)


if __name__ == "__main__":
    unittest.main()

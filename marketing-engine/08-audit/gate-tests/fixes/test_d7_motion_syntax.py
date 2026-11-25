"""D7 motion scan controls; rendering is stubbed and all fixture writes use scratch."""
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

spec = importlib.util.spec_from_file_location("d7_motion_syntax", ENGINE / "08-audit/checks/D7.py")
d7 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d7)


class D7MotionSyntax(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "d7-syntax")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D7")
        self.brand = {"color": {"accent": "#112233"}, "motion": {"ease_arrive": "expo.out"}}
        self.ctx.path("05-brand").mkdir()
        self.block = self.ctx.path(f"{d7.M}/hook-title/block.html")
        self.block.parent.mkdir(parents=True)

    def scan(self, script="", markup='<div id="seam" class="seam"></div>', css=""):
        self.ctx.path("05-brand/brand.json").write_text(json.dumps(self.brand))
        self.block.write_text(f'<style>{css}</style>{markup}<h1 id="title">Title</h1><script>{script}</script>')
        with ExitStack() as stack:
            stack.enter_context(patch.object(d7, "scratch_sh", return_value=Cmd([], 0, "PASS", 0)))
            for name in ("direct_validate", "direct_copy", "direct_tokens", "direct_rebrand", "final_blocks_parts"):
                stack.enter_context(patch.object(d7, name, return_value=[]))
            stack.enter_context(patch.object(d7, "motion_panel_part", return_value=("panel", True, "")))
            result = d7.run(self.ctx)
        return next(p for p in result["parts"] if p["name"].startswith("an independent scan"))

    def test_quoted_ease_keys_cannot_hide_linear_ui(self):
        for key in ('"ease"', "'ease'", '["ease"]', '"\\u0065ase"'):
            for method, props in (("to", ""), ("from", ""), ("fromTo", "{x:0},")):
                with self.subTest(key=key, method=method):
                    part = self.scan(f'tl.{method}("#title", {props}{{x:1, {key}:"none"}}, 0);')
                    self.assertFalse(part["ok"], part)

    def test_quoted_nonlinear_and_brand_eases_remain_valid(self):
        for ease in ('"expo.out"', 'BRAND.motion.ease_arrive'):
            with self.subTest(ease=ease):
                self.assertTrue(self.scan(f'tl.to("#title", {{"ease":{ease}, x:1}}, 0);')["ok"])
        self.brand["motion"]["ease_arrive"] = "none"
        self.assertFalse(self.scan('tl.to("#title", {"ease":BRAND.motion.ease_arrive}, 0);')["ok"])

    def test_helper_options_do_not_hide_linear_eases(self):
        for code in ('MB.focus(tl, "#title", 0, {"ease":"none"});',
                     'const opts={"ease":"none"}; tl.to("#title", opts);',
                     'const opts={ease:Linear.easeNone}; MB.focus(tl, "#title", 0, opts);'):
            with self.subTest(code=code):
                self.assertFalse(self.scan(code)["ok"])

    def test_seam_name_does_not_exempt_ui_content(self):
        for markup in ('<h1 id="seam">Label</h1>', '<div id="seam" class="seam">Label</div>',
                       '<div id="seam" class="seam"><span>Label</span></div>',
                       '<button id="seam"></button>', '<div id="seam" aria-label="Label"></div>',
                       '<div id="seam" role="status"></div>', '<div id="seam" tabindex="0"></div>',
                       '<div id="seam" contenteditable="true"></div>',
                       '<div id="seam" class="seam"></div><h1 id="seam">Label</h1>'):
            with self.subTest(markup=markup):
                self.assertFalse(self.scan('tl.to("#seam", {rotation:360, ease:"none"}, 0); // constant-motion', markup)["ok"])
                self.assertFalse(self.scan(markup=markup, css='#seam {animation:spin 2s linear; /*constant-motion*/}')["ok"])

    def test_decorative_target_still_allows_marked_constant_motion(self):
        self.assertTrue(self.scan('tl.to("#seam", {rotation:360, "ease":"none"}, 0); // constant-motion')["ok"])

    def test_dynamic_label_is_not_an_ambient_background(self):
        for prefix in ('document.querySelector("#seam").textContent="Label";',
                       'const el=document.getElementById("seam"); el.innerHTML="Label";',
                       'let el=document.getElementById("title"); el=document.getElementById("seam"); el.textContent="Label";'):
            with self.subTest(prefix=prefix):
                self.assertFalse(self.scan(prefix + 'tl.to("#seam", {"ease":"none"}); // constant-motion')["ok"])

    def test_selector_alias_cannot_broaden_the_ambient_exemption(self):
        code = 'const target="#title"; function f(){const target="#seam";} tl.to(target, {ease:"none"}); // constant-motion'
        self.assertFalse(self.scan(code)["ok"])

    def test_css_generated_label_cannot_gain_ambient_exemption(self):
        css = '#seam::before{content:"Label"} #seam{animation:spin 1s linear; /*constant-motion*/}'
        self.assertFalse(self.scan(css=css)["ok"])
        self.assertFalse(self.scan(css='#seam{content:"constant-motion"; animation:spin 1s linear;}')["ok"])

    def test_alternative_ease_expressions_are_checked(self):
        for ease in ('enabled ? "none" : "expo.out"', 'preferred || "linear"', '`no${"n"}e`'):
            with self.subTest(ease=ease):
                self.assertFalse(self.scan(f'tl.to("#title", {{"ease":{ease}}});')["ok"])

    def test_parser_failure_fails_closed_and_source_is_not_executed(self):
        self.assertFalse(self.scan('tl.to("#title", {"ease":')["ok"])
        self.assertTrue(self.scan('throw new Error("parse only");')["ok"])

    def test_displayed_copy_is_not_executable_style(self):
        for text in ('We removed transition: all', 'We removed scale(0)', 'Avoid animation: spin 1s linear',
                     'ease:"none" and BRAND.motion.ease_missing'):
            with self.subTest(text=text):
                self.assertTrue(self.scan(markup=f'<p>{text}</p>')["ok"])
                self.assertTrue(self.scan(f'document.querySelector("#title").textContent = {json.dumps(text)};')["ok"])
                self.assertTrue(self.scan(markup=f'<script type="application/json">{json.dumps({"copy": text})}</script>')["ok"])
                self.assertTrue(self.scan(css=f'#title::after {{content:{json.dumps(text)};}}')["ok"])
        self.assertTrue(self.scan('const copy={}; copy.transition="all motions are gone";')["ok"])

    def test_actual_css_and_style_expressions_remain_checked(self):
        for css in ('#title{transition:all .2s}', '#title{transform:scale(0)}',
                    '#title{animation:spin 1s linear}', '@media (min-width:1px){#title{transition:opacity 1s linear}}'):
            with self.subTest(css=css):
                self.assertFalse(self.scan(css=css)["ok"])
        for prop, value in (("transition", "all .2s"), ("transform", "scale(0)"), ("animation", "spin 1s linear")):
            with self.subTest(prop=prop):
                self.assertFalse(self.scan(markup=f'<div style="{prop}:{value}"></div>')["ok"])
                self.assertFalse(self.scan(f'gsap.to("#title", {{{prop}:"{value}"}});')["ok"])
                self.assertFalse(self.scan(f'document.querySelector("#title").style.{prop} = "{value}";')["ok"])

    def test_computed_transform_origin_is_not_an_unresolved_transform(self):
        self.assertTrue(self.scan('gsap.set("#title", {transformOrigin:px + "px " + py + "px"});')["ok"])


if __name__ == "__main__":
    unittest.main()

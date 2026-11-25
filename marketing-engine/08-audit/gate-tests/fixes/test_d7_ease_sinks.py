"""Tween easing is resolved at its options sink, without executing source scripts."""
import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("d7_ease_sinks", ENGINE / "08-audit/checks/D7.py")
d7 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d7)


class D7EaseSinks(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        shared = Shared(Path(scratch.name), "d7-ease-sinks")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D7")
        self.brand = {"motion": {"ease_arrive": "expo.out"}}

    def scan(self, code):
        return d7.motion_scan('<div id="seam" class="seam"></div><h1 id="title">Title</h1>'
                              f"<script>{code}</script>", self.brand, self.ctx)

    def test_member_valued_linear_eases_fail_at_tween_sinks(self):
        for code in (
            'const timing={curve:"none"}; tl.to("#title",{"ease":timing.curve,x:1});',
            'const timing={curve:"none"}; gsap.from("#title",{ease:timing["curve"]});',
            'const timing={nested:{curve:"linear"}}; tl.fromTo("#title",{x:0},{ease:timing.nested.curve});',
            'const timing={curve:"none"}; const alias=timing; const curve=alias.curve; tl.to("#title",{ease:curve});',
            'const timing={curve:"none"}; MB.focus(tl,"#title",0,{ease:timing.curve});',
            'const timing={curve:"none"};</script><script>tl.to("#title",{ease:timing.curve});',
            'const config={options:{ease:"none"}}; tl.to("#title",config.options);',
            'const timing={curve:"expo.out"}; timing.curve="none"; tl.to("#title",{ease:timing.curve});',
        ):
            with self.subTest(code=code):
                errors = self.scan(code)
                self.assertTrue(any("linear" in e for e in errors), errors)

    def test_unresolved_easing_cannot_prove_nonlinear_motion(self):
        for value in ('unknownEase', 'timing.curve', 'enabled ? "expo.out" : unknownEase',
                      'preferred || "expo.out"', 'getEase()', '42', 'null'):
            with self.subTest(value=value):
                self.assertTrue(self.scan(f'tl.to("#title",{{ease:{value}}});'))

    def test_resolved_nonlinear_member_and_alias_eases_pass(self):
        for code in (
            'const timing={curve:"expo.out"}; tl.to("#title",{ease:timing.curve});',
            'const timing={curve:"expo.out"}; const opts={ease:timing.curve}; tl.to("#title",opts);',
            'const config={options:{ease:"expo.out"}}; tl.to("#title",config.options);',
            'const timing={curve:BRAND.motion.ease_arrive}; tl.to("#title",{ease:timing.curve});',
            'const timing={curve:"expo.out"}; const opts={}; opts.ease=timing.curve; tl.to("#title",opts);',
        ):
            with self.subTest(code=code):
                self.assertEqual(self.scan(code), [])

    def test_unused_ease_properties_are_not_animation(self):
        for data in ('const copy={"ease":"none"};',
                     'const copy={ease:unknownEase};',
                     'const copy={ease:Linear.easeNone};',
                     'const copy={ease:BRAND.motion.ease_missing};',
                     'const copy={nested:{ease:"linear"}};',
                     'const copy={}; copy.ease="none";'):
            with self.subTest(data=data):
                self.assertEqual(self.scan(data + 'tl.to("#title",{ease:"expo.out",x:1});'), [])

    def test_nested_data_in_tween_options_is_not_an_ease(self):
        self.assertEqual(self.scan('tl.to("#title",{ease:"expo.out",data:{ease:"none"}});'), [])

    def test_aliases_spreads_and_member_writes_are_checked_when_consumed(self):
        for code in (
            'const copy={ease:"none"}; const alias=copy; tl.to("#title",alias);',
            'const copy={ease:"none"}; tl.to("#title",{...copy,x:1});',
            'const copy={ease:"expo.out"}; copy.ease="none"; tl.to("#title",copy);',
        ):
            with self.subTest(code=code):
                self.assertTrue(self.scan(code))

    def test_ambient_exemption_is_applied_at_the_consuming_tween(self):
        prefix = 'const timing={curve:"none"}; const options={ease:timing.curve};'
        ambient = 'tl.to("#seam",options); // constant-motion\n'
        self.assertEqual(self.scan(prefix + ambient), [])
        self.assertTrue(self.scan(prefix + ambient + 'tl.to("#title",options);'))

    def test_helper_defaults_are_proved_from_calls(self):
        helper = ('const MB=(()=>({focus(tl,target,at,o={}){'
                  'tl.to(target,{ease:o.ease || BRAND.motion.ease_arrive});}}))();')
        for options in ('', ',{}', ',{ease:"expo.out"}'):
            with self.subTest(options=options):
                self.assertEqual(self.scan(helper + f'MB.focus(tl,"#title",0{options});'), [])
        for options in ('{ease:"none"}', 'unknownOptions', '{ease:unknownEase}'):
            with self.subTest(options=options):
                self.assertTrue(self.scan(helper + f'MB.focus(tl,"#title",0,{options});'))

    def test_known_falsy_fallbacks_do_not_become_unresolved_eases(self):
        for value in ('null || "expo.out"', '({}).ease || "expo.out"',
                      '({ease:false}).ease || "expo.out"'):
            with self.subTest(value=value):
                self.assertEqual(self.scan(f'tl.to("#title",{{ease:{value}}});'), [])

    def test_helper_member_writes_cannot_bypass_call_bound_easing(self):
        for write in ('o.ease="none";', 'const alias=o; alias.ease="none";'):
            with self.subTest(write=write):
                code = ('const MB=(()=>({focus(tl,target,at,o={}){' + write +
                        'tl.to(target,{ease:o.ease || BRAND.motion.ease_arrive});}}))();'
                        'MB.focus(tl,"#title",0,{});')
                self.assertTrue(self.scan(code))

    def test_helper_option_normalization_preserves_known_defaults(self):
        helper = ('const MB=(()=>({focus(tl,target,at,o){o=o||{};'
                  'tl.to(target,{ease:o.ease || BRAND.motion.ease_arrive});}}))();')
        self.assertEqual(self.scan(helper + 'MB.focus(tl,"#title",0,{});'), [])
        self.assertEqual(self.scan(helper + 'MB.focus(tl,"#title",0);'), [])
        self.assertTrue(self.scan(helper + 'MB.focus(tl,"#title",0,{ease:"none"});'))

    def test_unresolved_option_names_cannot_hide_an_ease(self):
        for code in ('tl.to("#title",{[unknownProperty]:Linear.easeNone});',
                     'const options={}; options[unknownProperty]=Linear.easeNone; tl.to("#title",options);'):
            with self.subTest(code=code):
                self.assertTrue(self.scan(code))


if __name__ == "__main__":
    unittest.main()

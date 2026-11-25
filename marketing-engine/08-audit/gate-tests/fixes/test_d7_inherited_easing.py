"""Local regressions for inherited GSAP easing and animation receiver detection."""
import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("d7_inherited", ENGINE / "08-audit/checks/D7.py")
d7 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d7)


class D7InheritedEasing(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        shared = Shared(Path(scratch.name), "d7-inherited")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D7")

    def scan(self, code):
        return d7.motion_scan('<h1 id="title">Title</h1><script>' + code + '</script>',
                              {"motion": {"ease_arrive": "expo.out"}}, self.ctx)

    def test_timeline_defaults_reach_every_tween_method(self):
        for method, args in (("to", '{x:1}'), ("from", '{x:1}'),
                             ("fromTo", '{x:0},{x:1}')):
            with self.subTest(method=method):
                errors = self.scan('const tl=gsap.timeline({paused:true,defaults:{"ease":"none"}});'
                                   f'tl.{method}("#title",{args});')
                self.assertTrue(any("linear" in error for error in errors), errors)

    def test_timeline_aliases_chains_and_default_aliases_are_checked(self):
        for code in (
            'const tl=gsap.timeline({defaults:{ease:"none"}}); const seq=tl; seq.to("#title",{x:1});',
            'gsap.timeline({defaults:{ease:"none"}}).to("#title",{x:1}).from("#title",{y:1});',
            'const defaults={ease:"none"}; const config={defaults}; const seq=gsap.timeline(config); seq.to("#title",{x:1});',
            'const seq=gsap.timeline({defaults:{ease:BRAND.motion.ease_arrive}});'
            'gsap.defaults({ease:"none"}); gsap.to("#title",{x:1});',
            'const parent=gsap.timeline({defaults:{ease:"none"}});'
            'const child=gsap.timeline({parent}); child.to("#title",{x:1});',
            'const G=gsap; const seq=G.timeline({defaults:{ease:"none"}}); seq.to("#title",{x:1});',
            'const seq=gsap.timeline({defaults:unknownDefaults}); seq.to("#title",{x:1});',
        ):
            with self.subTest(code=code):
                self.assertTrue(self.scan(code))

    def test_global_defaults_apply_to_standalone_tweens_and_timelines(self):
        for prefix in ('gsap.defaults({ease:"none"});',
                       'const defaults={ease:"none"}; gsap.defaults(defaults);',
                       'const G=gsap; G.defaults({ease:Linear.easeNone});',
                       'gsap.defaults({ease:"none"});</script><script>'):
            for tween in ('gsap.to("#title",{x:1});',
                          'const seq=gsap.timeline({paused:true}); seq.from("#title",{x:1});'):
                with self.subTest(prefix=prefix, tween=tween):
                    self.assertTrue(self.scan(prefix + tween))

    def test_conditional_resets_cannot_hide_a_linear_global_default(self):
        self.assertTrue(self.scan('gsap.defaults({ease:"none"});'
                                  'if(enabled) gsap.defaults({ease:"expo.out"}); gsap.to("#title",{x:1});'))

    def test_explicit_and_nearer_nonlinear_eases_override_defaults(self):
        for code in (
            'const seq=gsap.timeline({defaults:{ease:"none"}}); seq.to("#title",{x:1,ease:"expo.out"});',
            'gsap.defaults({ease:"none"}); gsap.to("#title",{x:1,ease:"expo.out"});',
            'gsap.defaults({ease:"none"}); const seq=gsap.timeline({defaults:{ease:"expo.out"}}); seq.to("#title",{x:1});',
            'const parent=gsap.timeline({defaults:{ease:"none"}});'
            'const child=gsap.timeline({parent,defaults:{ease:"expo.out"}}); child.to("#title",{x:1});',
            'gsap.to("#title",{x:1}); gsap.defaults({ease:"none"});',
            'gsap.defaults({ease:"none"}); gsap.defaults({ease:"expo.out"}); gsap.to("#title",{x:1});',
            'const seq=gsap.timeline({defaults:{ease:"none"}}); seq.to("#title",{x:1,inherit:false});',
            'const seq=gsap.timeline({defaults:{ease:"expo.out"}}); seq.fromTo("#title",{x:0},{x:1});',
        ):
            with self.subTest(code=code):
                self.assertEqual(self.scan(code), [])

    def test_unrelated_from_calls_accept_named_mappers(self):
        for code in ('const mapper=x=>x; Array.from([1,2],mapper);',
                     'function mapper(x){return x;} const values=[1,2]; Array.from(values,mapper);',
                     'const {from}=Array; from([1,2],mapper);',
                     'const collection={from(x,f){return x.map(f);}}; const mapper=x=>x; collection.from([1],mapper);'):
            with self.subTest(code=code):
                self.assertEqual(self.scan(code), [])

    def test_gsap_receiver_aliases_still_validate_explicit_easing(self):
        for code in ('const G=gsap; G.from("#title",{ease:"none"});',
                     'const seq=gsap.timeline({}); const alias=seq; alias.to("#title",{ease:"none"});',
                     'function one(){const seq=gsap.timeline(); seq.to("#title",{ease:"none"});}'
                     'function two(){const seq=gsap.timeline(); seq.to("#title",{ease:"expo.out"});}'):
            with self.subTest(code=code):
                self.assertTrue(self.scan(code))

    def test_nested_timelines_and_tween_parent_inherit_defaults(self):
        for code in (
            'const parent=gsap.timeline({defaults:{ease:"none"}});'
            'const child=gsap.timeline(); parent.add(child); child.to("#title",{x:1});',
            'const parent=gsap.timeline({defaults:{ease:"none"}}); gsap.to("#title",{parent,x:1});',
            'function make(){return gsap.timeline({defaults:{ease:"none"}});}'
            'const seq=make(); seq.to("#title",{x:1});',
            'const seq=gsap.timeline({defaults:{ease:"none"}});'
            'function move(timeline){timeline.to("#title",{x:1});} move(seq);',
            'const seq=gsap.timeline({defaults:{ease:"none"}});'
            'let alias; alias=seq; alias.to("#title",{x:1});',
        ):
            with self.subTest(code=code):
                self.assertTrue(self.scan(code))

    def test_later_nesting_does_not_change_existing_tweens(self):
        self.assertEqual(self.scan('const parent=gsap.timeline({defaults:{ease:"none"}});'
                                   'const child=gsap.timeline(); child.to("#title",{x:1}); parent.add(child);'), [])

    def test_web_animations_cannot_bypass_easing_validation(self):
        for options in ('{duration:500 /*long*/,easing:"linear"}',
                        '{duration:500}', '500', 'unknownOptions'):
            with self.subTest(options=options):
                self.assertTrue(self.scan('const element=document.getElementById("title");'
                                         f'element.animate([{{opacity:0}},{{opacity:1}}],{options});'))

    def test_unsupported_web_animations_references_are_rejected(self):
        for code in ('const element=document.getElementById("title");'
                     'const animate=element.animate.bind(element); animate([{opacity:0},{opacity:1}],500);',
                     'new Animation(new KeyframeEffect(document.getElementById("title"),'
                     '[{opacity:0},{opacity:1}],500));',
                     'const Effect=window.KeyframeEffect; new Effect(element,frames,500);'):
            with self.subTest(code=code):
                self.assertTrue(self.scan(code))


if __name__ == "__main__":
    unittest.main()

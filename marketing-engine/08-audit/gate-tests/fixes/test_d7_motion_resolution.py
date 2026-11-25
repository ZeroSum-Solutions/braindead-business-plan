"""D7 motion dataflow regressions; only local parsing and scratch writes run."""
import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("d7_resolution", ENGINE / "08-audit/checks/D7.py")
d7 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d7)


class D7MotionResolution(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        shared = Shared(Path(scratch.name), "d7-resolution")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D7")
        self.brand = {"motion": {"ease_arrive": "expo.out", "ease_move": "power2.inOut",
                                 "ease_exit": "power3.in", "ease_draw": "power3.out"}}

    def scan(self, script="", css="", markup=""):
        return d7.motion_scan('<div id="seam" class="seam"></div><h1 id="title">Title</h1>'
                              + markup + f"<style>{css}</style><script>{script}</script>", self.brand, self.ctx)

    def test_member_writes_to_tween_options_are_checked(self):
        for code in ('const options={}; options.ease="none"; tl.to("#title",options);',
                     'const options={ease:"expo.out"}; options["ease"]="linear"; gsap.from("#title",options);',
                     'const options={}; const alias=options; alias.ease="none"; tl.to("#title",options);',
                     'const options={}; options.ease="none"; tl.fromTo("#title",{x:0},options);',
                     'const options={}; options.ease=Linear.easeNone; tl.to("#title",options);',
                     'const options={}; options.ease=unknownEase; tl.to("#title",options);',
                     'const options={};</script><script>options.ease="none";</script><script>tl.to("#title",options);',
                     'let options; options={}; options.ease="none"; tl.to("#title",options);',
                     'const options={}; options.ease="none"; MB.focus(tl,"#title",0,options);'):
            with self.subTest(code=code):
                self.assertTrue(self.scan(code))

    def test_nonlinear_member_writes_remain_valid(self):
        for value in ('"expo.out"', 'BRAND.motion.ease_arrive'):
            with self.subTest(value=value):
                self.assertEqual(self.scan(f'const options={{}}; options.ease={value}; tl.to("#title",options);'), [])

    def test_unrelated_data_member_is_not_a_tween(self):
        self.assertEqual(self.scan('const copy={}; copy.ease="none";'), [])

    def test_css_variables_cannot_hide_linear_timing(self):
        for css in ('#title{--curve:linear;transition:opacity .5s var(--curve)}',
                    ':root{--curve:linear} #title{transition:opacity .5s var(--curve)}',
                    '#title{--curve:linear;animation:spin .5s var(--curve)}',
                    '#title{--a:var(--b);--b:linear;transition:opacity .5s var(--a)}',
                    '#title{transition:opacity .5s var(--missing,linear)}',
                    '#title{transition:opacity .5s var(--missing,var(--other,linear))}',
                    '#other{--curve:ease-out} #title{transition:opacity .5s var(--curve,linear)}',
                    '#title{--curve:linear;transition-timing-function:var(--curve)}'):
            with self.subTest(css=css):
                self.assertTrue(self.scan(css=css))

    def test_unresolved_or_ambiguous_css_timing_fails_closed(self):
        for css in ('#title{transition:opacity .5s var(--missing)}',
                    '#title{--a:var(--b);--b:var(--a);transition:opacity .5s var(--a)}',
                    ':root{--curve:ease-out} #title{--curve:linear;transition:opacity .5s var(--curve)}'):
            with self.subTest(css=css):
                self.assertTrue(self.scan(css=css))

    def test_resolved_nonlinear_css_timing_is_valid(self):
        for css in ('#title{--curve:ease-out;transition:opacity .5s var(--curve)}',
                    ':root{--curve:cubic-bezier(.2,.5,.3,1)} #title{transition:opacity .5s var(--curve)}',
                    '#title{transition:opacity .5s var(--missing,ease-out)}'):
            with self.subTest(css=css):
                self.assertEqual(self.scan(css=css), [])

    def test_variables_are_checked_in_inline_and_script_styles(self):
        self.assertTrue(self.scan(markup='<div style="--curve:linear;transition:opacity .5s var(--curve)"></div>'))
        self.assertTrue(d7.motion_scan('<style>#title{--curve:linear;transition:opacity .5s var(--curve)}</style>',
                                       self.brand, self.ctx))
        for code in ('document.getElementById("title").style.transition="opacity .5s var(--curve)";',
                     'document.getElementById("title").style.setProperty("--curve","linear");'
                     'document.getElementById("title").style.transition="opacity .5s var(--curve)";'):
            with self.subTest(code=code):
                self.assertTrue(self.scan(code))

    def test_shipped_counter_helpers_do_not_disable_empty_seam(self):
        text = (ENGINE / d7.M / "counter/block.html").read_text()
        text = text.replace('tl.fromTo("#seam", { opacity: 0.15 }, { opacity: 0.8, duration: 2.0, ease: BRAND.motion.ease_arrive }, 0);',
                            'tl.to("#seam", {rotation:360, ease:"none"}); // constant-motion')
        self.assertIn('rotation:360', text)
        self.assertEqual(d7.motion_scan(text, self.brand, self.ctx), [])

    def test_shipped_local_names_do_not_alias_unused_helper_locals(self):
        for path in sorted((ENGINE / d7.M).glob('*/block.html')):
            with self.subTest(block=path.parent.name):
                text = path.read_text().replace('</script>',
                    'tl.to("#seam",{rotation:360,ease:"none"}); // constant-motion\n</script>')
                if not d7.MotionHTML(text).seams:
                    text = '<div id="seam" class="seam"></div>' + text
                self.assertEqual(d7.motion_scan(text, self.brand, self.ctx), [])

    def test_helper_mutation_targets_are_resolved_at_calls(self):
        helper = ('const MB=(()=>({words(el){el.textContent="Label";'
                  'const s=document.createElement("span");s.textContent="word";el.appendChild(s);}}))();')
        tween = 'tl.to("#seam",{rotation:360,ease:"none"}); // constant-motion'
        self.assertEqual(self.scan(helper + 'MB.words(document.getElementById("title"));' + tween), [])
        self.assertTrue(self.scan(helper + 'MB.words(document.getElementById("seam"));' + tween))
        self.assertTrue(self.scan(helper + 'MB.words(unknownTarget);' + tween))
        self.assertTrue(self.scan(helper + '</script><script>MB.words(document.getElementById("seam"));' + tween))

    def test_unknown_and_callback_mutations_still_disable_exemption(self):
        tween = 'tl.to("#seam",{rotation:360,ease:"none"}); // constant-motion'
        for prefix in ('unknownTarget.textContent="Label";',
                       'function label(el){el.textContent="Label";} label(document.getElementById("seam"));',
                       'function label(el){el=document.getElementById("seam");el.textContent="Label";}'
                       'label(document.getElementById("title"));',
                       'window.onload=()=>{document.getElementById("seam").textContent="Label";};',
                       'tl.to("#title",{onUpdate:()=>{document.getElementById("seam").textContent="Label";}});',
                       'items.forEach(()=>{document.getElementById("seam").textContent="Label";});'):
            with self.subTest(prefix=prefix):
                self.assertTrue(self.scan(prefix + tween))

    def test_fresh_nodes_cannot_turn_seam_into_ui(self):
        tween = 'tl.to("#seam",{rotation:360,ease:"none"}); // constant-motion'
        for code in ('const s=document.createElement("span");s.textContent="Label";'
                     'document.getElementById("seam").appendChild(s);',
                     'const s=document.createElement("div");s.id="seam";s.textContent="Label";'
                     'document.getElementById("title").appendChild(s);'):
            with self.subTest(code=code):
                self.assertTrue(self.scan(code + tween))


if __name__ == "__main__":
    unittest.main()

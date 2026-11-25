"""F1 counts painted text, measures flat perspective, and validates alts per image."""
import json
import subprocess
import unittest
from unittest.mock import patch

import test_f1_acceptance as fixtures
import test_f1_source_binding as sources

f1 = fixtures.f1


class F1PaintAndPerspective(unittest.TestCase):
    setUpClass = classmethod(sources.F1SourceBinding.setUpClass.__func__)
    setUp = sources.F1SourceBinding.setUp
    measure = sources.F1SourceBinding.measure

    def gates(self, metrics):
        gate = fixtures.F1Acceptance("test_valid_complete_fixture_passes")
        gate.setUp()
        try:
            gate.metrics = metrics
            for item in gate.alts:
                item["reading_order"] = [metrics[item["file"]]["text"]]
            with patch.object(f1, "carousel_panel", return_value=("panel fixture", True, "fixture")):
                result = gate.run_check()
            return {p["name"].split(",", 1)[0]: p["ok"] for p in result["parts"]}
        finally:
            gate.doCleanups()

    def assert_gate(self, metrics, prefix, expected):
        self.assertEqual(next(ok for name, ok in self.gates(metrics).items() if name.startswith(prefix)), expected)

    def test_transparent_small_note_does_not_affect_word_or_size_gates(self):
        metrics = self.measure('<p data-role="headline">Keep building?</p>'
                               '<aside style="color:transparent;font-size:20px">' + 'note ' * 35 + '</aside>')
        self.assertEqual(f1.words(metrics["slide-01.png"]["text"]), ["Keep", "building"])
        self.assertEqual(metrics["slide-01.png"]["sizes"], [40])
        self.assert_gate(metrics, "30 words or fewer", True)
        self.assert_gate(metrics, "the editable source HTML", True)

    def test_transparent_text_fill_and_shadow_do_not_supply_visible_glyphs(self):
        metrics = self.measure('<p data-role="headline">Keep building?</p>'
                               '<aside style="-webkit-text-fill-color:transparent;font-size:20px;'
                               'text-shadow:0 0 1px transparent">Hidden notes</aside>')
        self.assertEqual(metrics["slide-01.png"]["sizes"], [40])
        self.assertNotIn("Hidden", metrics["slide-01.png"]["text"])
        self.assert_gate(metrics, "the editable source HTML", True)

    def test_unpainted_svg_text_is_excluded(self):
        metrics = self.measure('<p data-role="headline">Keep building?</p><svg width="800" height="100">'
                               '<text x="10" y="40" font-size="20" fill="none">Hidden notes</text></svg>')
        self.assertEqual(metrics["slide-01.png"]["sizes"], [40])
        self.assertNotIn("Hidden", metrics["slide-01.png"]["text"])

    def test_transparent_color_cannot_hide_painted_small_text(self):
        for paint in ('-webkit-text-fill-color:black', '-webkit-text-stroke:1px black',
                      'text-shadow:0 0 1px black'):
            with self.subTest(paint=paint):
                self.setUp()
                metrics = self.measure('<p data-role="headline">Keep building?</p>'
                                       '<aside style="color:transparent;font-size:20px;' + paint + '">Small caption</aside>')
                self.assertIn(20, metrics["slide-01.png"]["sizes"])
                self.assertIn("Small caption", metrics["slide-01.png"]["text"])
                self.assert_gate(metrics, "the editable source HTML", False)

    def test_painted_overlong_note_still_fails_word_gate(self):
        metrics = self.measure('<p data-role="headline">Keep building?</p><aside>' + 'note ' * 31 + '</aside>')
        self.assert_gate(metrics, "30 words or fewer", False)

    def test_flat_text_under_perspective_keeps_40px_measurement(self):
        css = 'body{perspective:1000px}'
        metrics = self.measure('<p data-role="headline">Keep building?</p>', export_css=css, source_css=css)
        self.assertEqual(metrics["slide-01.png"]["sizes"], [40])
        self.assert_gate(metrics, "the editable source HTML", True)

    def test_flat_compression_under_perspective_is_still_measured(self):
        css = 'body{perspective:1000px}p{transform:scale(.5);transform-origin:top left}'
        metrics = self.measure('<p data-role="headline">Keep building?</p>', export_css=css, source_css=css)
        self.assertEqual(metrics["slide-01.png"]["sizes"], [20])
        self.assert_gate(metrics, "the editable source HTML", False)

    def test_depth_projection_cannot_borrow_the_unprojected_font_size(self):
        for transform in ('transform:translateZ(-1000px)', 'translate:0 0 -1000px', 'transform:rotateY(30deg)'):
            with self.subTest(transform=transform):
                self.setUp()
                css = 'body{perspective:1000px}p{' + transform + '}'
                with self.assertRaises(f1.checklib.MeasureError):
                    self.measure('<p data-role="headline">Keep building?</p>', export_css=css, source_css=css)


class F1DuplicateAlts(unittest.TestCase):
    setUp = fixtures.F1Acceptance.setUp
    write = fixtures.F1Acceptance.write
    html = staticmethod(fixtures.F1Acceptance.html)
    pack = fixtures.F1Acceptance.pack
    refresh = fixtures.F1Acceptance.refresh
    ocr = fixtures.F1Acceptance.ocr
    judge = fixtures.F1Acceptance.judge

    def result(self):
        self.write(f"{f1.S}/slide-02.png", self.ctx.path(f"{f1.S}/slide-01.png").read_text())
        self.alts[1].update(alt=self.alts[0]["alt"])
        self.alts[1]["png_sha256"] = self.ctx.sha(f"{f1.S}/slide-02.png")
        with patch.object(f1, "carousel_panel", return_value=("panel fixture", True, "fixture")):
            return fixtures.F1Acceptance.run_check(self)

    def test_identical_slides_can_have_identical_accurate_descriptions(self):
        result = self.result()
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_duplicate_description_still_needs_its_own_current_hash(self):
        self.result()
        self.alts[1]["png_sha256"] = "stale"
        with patch.object(f1, "carousel_panel", return_value=("panel fixture", True, "fixture")):
            self.assertFalse(fixtures.F1Acceptance.run_check(self)["passed"])

    def test_duplicate_description_still_needs_its_own_semantic_validation(self):
        original = self.judge
        calls = []
        def judge(images, questions):
            calls.extend(images)
            answers = original(images, questions)
            if "f1-alt-02" in images:
                answers["own"] = .1
            return answers
        self.judge = judge
        self.assertFalse(self.result()["passed"])
        self.assertEqual(calls, [f"f1-alt-{i:02d}" for i in range(1, 7)])


class F1PaintAndProjectionLogic(unittest.TestCase):
    def evaluate(self, setup, expression):
        functions = 'const painted = el => {' + f1.RENDER.split('const painted = el => {', 1)[1].split('const visible =', 1)[0]
        script = r'''
            class DOMMatrix {
                constructor() { this.a = this.d = 1; this.b = this.c = 0; this.is2D = true; }
                scale(x, y=x, z=1) {
                    const m = new DOMMatrix(); m.a = this.a*x; m.d = this.d*y;
                    m.is2D = this.is2D && z === 1; return m;
                }
                multiply(m) {
                    const n = this.scale(m.a, m.d); n.is2D = this.is2D && m.is2D; return n;
                }
            }
            class CSSTranslate { constructor(z) { this.z = {to:() => ({value:z})}; } }
            const view = {SVGElement:class {}, SVGGraphicsElement:class {}, CSSTranslate,
                          getComputedStyle:(e,p) => e.pseudos?.[p] || e.css};
            const doc = {defaultView:view}, embedded = new Map();
            const parent = e => e.parentElement, style = e => e.css;
            const defaults = {fontSize:'40px', display:'block', rotate:'none', scale:'none',
                transform:'none', translate:'none', perspective:'none', zoom:1,
                color:'rgb(0, 0, 0)', webkitTextFillColor:'rgb(0, 0, 0)',
                webkitTextStrokeWidth:'0px', webkitTextStrokeColor:'rgb(0, 0, 0)',
                fill:'rgb(0, 0, 0)', fillOpacity:'1', stroke:'none', strokeOpacity:'1', strokeWidth:'1px',
                textShadow:'none', backgroundClip:'border-box', backgroundImage:'none', backgroundColor:'rgba(0, 0, 0, 0)'};
            const make = (css={}, parentElement=null) => ({css:{...defaults,...css}, parentElement,
                ownerDocument:doc, computedStyleMap() { return new Map([['transform',this.parts || []]]); }});
        ''' + functions + setup + '''
            try { Promise.resolve(EXPRESSION).then(value => process.stdout.write(JSON.stringify({value})),
                error => process.stdout.write(JSON.stringify({error:error.message}))); }
            catch (error) { process.stdout.write(JSON.stringify({error:error.message})); }
        '''.replace('EXPRESSION', expression)
        result = subprocess.run(['node', '-e', script], capture_output=True, text=True, check=True, timeout=15)
        return json.loads(result.stdout)

    def test_unpainted_text_is_excluded_before_word_and_size_collection(self):
        setup = r'''
            const text = new Set(), headlines = new Set(), sizes = [];
            const visible = () => true, hidden = () => false;
            const glyphSizes = node => [effectiveSize(node.parentElement)];
            const NodeFilter = {SHOW_TEXT:4};
            const el = make({color:'rgba(0, 0, 0, 0)',webkitTextFillColor:'rgba(0, 0, 0, 0)',fontSize:'20px'}, make());
            const heading = make(); heading.closest = () => null;
            const nodes = [{textContent:'Keep building?',parentElement:heading},
                           {textContent:'note '.repeat(35),parentElement:el}];
            doc.body = {querySelectorAll:() => []}; doc.fonts = {ready:Promise.resolve()};
            doc.createTreeWalker = () => { let i=0; return {nextNode:() => nodes[i++]}; };
            doc.createRange = () => ({selectNodeContents:() => {},getClientRects:() => []});
        '''
        setup += 'const walk = async doc => {' + f1.RENDER.split('const walk = async doc => {', 1)[1].split('await walk(document);', 1)[0]
        expression = "walk(doc).then(() => ({text:[...text].map(n => n.textContent).join(' '),sizes}))"
        self.assertEqual(self.evaluate(setup, expression), {'value':{'text':'Keep building?', 'sizes':[40]}})

    def test_painted_channels_cannot_be_hidden_by_transparent_color(self):
        for css in ({'webkitTextFillColor':'rgb(0, 0, 0)'},
                    {'webkitTextStrokeWidth':'1px', 'webkitTextStrokeColor':'rgb(0, 0, 0)'},
                    {'textShadow':'rgb(0, 0, 0) 0px 0px 1px'},
                    {'backgroundClip':'text', 'backgroundImage':'linear-gradient(black, black)'},
                    {'backgroundClip':'text', 'backgroundColor':'rgb(0, 0, 0)'}):
            with self.subTest(css=css):
                css = {'color':'rgba(0, 0, 0, 0)', 'webkitTextFillColor':'rgba(0, 0, 0, 0)', **css}
                self.assertEqual(self.evaluate('const el = make(' + json.dumps(css) + ');', 'painted(el)'), {'value':True})

    def test_ancestor_clipped_background_can_paint_transparent_glyphs(self):
        setup = "const el = make({webkitTextFillColor:'rgba(0, 0, 0, 0)'},make({backgroundClip:'text',backgroundColor:'rgb(0, 0, 0)'}));"
        self.assertEqual(self.evaluate(setup, 'painted(el)'), {'value':True})

    def test_transparent_shadows_do_not_paint(self):
        setup = "const el = make({webkitTextFillColor:'rgba(0, 0, 0, 0)',textShadow:'rgba(0, 0, 0, 0) 0px 0px 1px'});"
        self.assertEqual(self.evaluate(setup, 'painted(el)'), {'value':False})

    def test_visible_pseudo_text_is_not_dropped_with_transparent_base_fill(self):
        setup = "const el = make({webkitTextFillColor:'rgba(0, 0, 0, 0)'}); el.pseudos = {'::first-letter':{...el.css,webkitTextFillColor:'rgb(0, 0, 0)'}};"
        self.assertEqual(self.evaluate(setup, 'painted(el)'), {'value':True})

    def test_svg_fill_and_stroke_are_independent_of_html_text_fill(self):
        for css, expected in (({'fill':'none'}, False), ({'fillOpacity':'0'}, False),
                              ({'fill':'none', 'stroke':'rgb(0, 0, 0)'}, True)):
            with self.subTest(css=css):
                setup = 'const el = Object.assign(new view.SVGElement(), make(' + json.dumps(css) + '));'
                self.assertEqual(self.evaluate(setup, 'painted(el)'), {'value':expected})

    def test_flat_perspective_preserves_measurement_and_compression(self):
        for scale, expected in (('none', 40), ('.5', 20)):
            with self.subTest(scale=scale):
                setup = "const el = make({scale:" + json.dumps(scale) + "}, make({perspective:'1000px'}));"
                self.assertEqual(self.evaluate(setup, 'effectiveSize(el)'), {'value':expected})

    def test_perspective_rejects_both_forms_of_depth_translation(self):
        for css, parts in (("translate:'0px 0px -1000px'", ''),
                           ("transform:'matrix3d(...)'", 'el.parts=[new CSSTranslate(-1000)];')):
            with self.subTest(css=css):
                setup = "const el = make({" + css + "}, make({perspective:'1000px'}));" + parts
                self.assertIn('perspective', self.evaluate(setup, 'effectiveSize(el)').get('error', ''))


if __name__ == "__main__":
    unittest.main()

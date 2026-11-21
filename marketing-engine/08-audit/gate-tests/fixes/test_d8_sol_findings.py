"""D8's acceptance sinks must use independent text, paint and decoded-media evidence."""
import ast
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("d8_fixtures", HERE / "test_d8_acceptance.py")
fixtures = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixtures)
d8 = fixtures.d8


class D8ReviewRegressions(unittest.TestCase):
    setUp = fixtures.D8Acceptance.setUp
    write = fixtures.D8Acceptance.write
    stub_page = fixtures.D8Acceptance.stub_page
    browser_fixture = fixtures.D8Browser.browser_fixture
    probe_fixture = fixtures.D8Browser.probe_fixture

    def scan(self, code):
        with patch.object(d8, "isolated", side_effect=lambda tmp, argv, **kw: (list(map(str, argv)), {})):
            return d8.script_network(self.ctx, [code])

    def test_literals_comments_and_regexes_are_not_network_calls(self):
        self.assertEqual(self.scan(r'''
          const help = "fetch() is unavailable offline";
          const quoted = 'WebSocket()'; const template = `sendBeacon()`;
          const pattern = /fetch\(\)|https:\/\/help/;
          // fetch(endpoint)
          /* new XMLHttpRequest() */
        '''), [])

    def test_executable_calls_including_template_expressions_are_found(self):
        for code in ('fetch(endpoint)', 'new XMLHttpRequest()', 'navigator.sendBeacon(endpoint)',
                     'const help = `offline ${fetch(endpoint)}`', 'window["fetch"](endpoint)',
                     'import("https://example.invalid/module.js")', 'const x = "escaped \\\""; fetch(endpoint)'):
            with self.subTest(code=code):
                self.assertTrue(self.scan(code))

    def test_malformed_javascript_fails_closed(self):
        self.assertTrue(self.scan('const help = "unterminated'))

    def test_help_literal_reaches_browser_verification(self):
        self.stub_page('const help = "fetch() is unavailable offline";')
        checks = {"offline": True, "links_events": True}
        with patch.object(d8, "isolated", side_effect=lambda tmp, argv, **kw: (list(map(str, argv)), {})), \
             patch.object(d8, "browser_probe", return_value={"checks": checks}) as browser:
            parts = d8.review_parts(self.ctx, "v1")
        browser.assert_called_once()
        self.assertTrue(parts[0][1], parts[0])

    def test_verifier_spec_rejects_placeholders_duplicates_and_omissions(self):
        good = [{"n": i + 1, "rule": r} for i, r in enumerate(d8.RULES)]
        self.assertTrue(d8.rules_ok(good))
        for bad in ([{"n": i + 1, "rule": "Rule"} for i in range(9)], good[:-1],
                    [good[0]] * 9, [*good[:-1], {"n": 9, "rule": "Nothing staged"}]):
            self.assertFalse(d8.rules_ok(bad))
        self.stub_page()
        with patch.object(d8, "script_network", return_value=[]), patch.object(d8, "browser_probe", return_value={"checks": {"replay": True}}):
            self.assertFalse(d8.review_parts(self.ctx, "v1")[2][1])

    def test_browser_expectations_are_not_from_page_json(self):
        self.stub_page()
        observed = []
        def command(argv, **kw):
            observed.append(json.loads(argv[-2])["rules"])
            return SimpleNamespace(ok=True, json=lambda: {})
        with patch.object(d8, "isolated", side_effect=lambda tmp, argv, **kw: (argv, {})), patch.object(self.ctx, "sh", side_effect=command):
            d8.browser_probe(self.ctx, "v1", {})
        self.assertEqual(observed, [[{"rule": r} for r in d8.RULES]])

    def test_effective_paint_expression_with_computed_style_doubles(self):
        code = next(ast.literal_eval(n.args[0]) for n in ast.walk(ast.parse(d8.BROWSER))
                    if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == 'evaluate_all'
                    and isinstance(n.args[0], ast.Constant) and 'fillOpacity' in n.args[0].value)
        script = r'''
          const assert=require('assert');
          global.getComputedStyle=e=>Object.assign({display:'block',visibility:'visible',opacity:'1',fill:'red',
            fillOpacity:'1',stroke:'none',strokeOpacity:'1',strokeWidth:'6px'},e.style);
          global.document={createElement:()=>({getContext:()=>({
            clearRect(){},fillRect(){},fillStyle:'transparent',
            getImageData(){return {data:[0,0,0,this.fillStyle==='transparent'||this.fillStyle==='rgba(0,0,0,0)'?0:255]}}
          })})};
          const evaluate=EXPRESSION;
          function sample(style,parent){return evaluate([{style,parentElement:parent?{style:parent}:null,
            getBoundingClientRect:()=>({width:108,height:24}),
            getAttribute:k=>({x:0,y:0,width:1080,height:240})[k]}])[0]}
          assert.equal(sample({}).fill,true);
          assert.equal(sample({fillOpacity:'0',stroke:'red'}).stroke,true);
          for(const result of [sample({fillOpacity:'0',stroke:'red',strokeOpacity:'0'}),
            sample({fill:'rgba(0,0,0,0)',stroke:'transparent'}),sample({}, {opacity:'0'}),
            sample({fillOpacity:'0',stroke:'red',strokeWidth:'0px'})]){
            assert.equal(result.fill||result.stroke,false);
          }
        '''.replace('EXPRESSION', code)
        r = subprocess.run(['node', '-e', script], capture_output=True, text=True, timeout=30, cwd=self.root)
        self.assertEqual(r.returncode, 0, r.stderr)

    def test_invisible_paints_and_parent_opacity_fail(self):
        expected = self.browser_fixture()
        page = self.pack / "review.html"
        original = page.read_text()
        for css in ('svg rect{fill-opacity:0!important;stroke-opacity:0!important}',
                    'svg rect{fill:transparent!important;stroke:rgba(0,0,0,0)!important}',
                    '#overlay svg{opacity:0!important}'):
            page.write_text(original.replace('</style>', css + '</style>'))
            with self.subTest(css=css):
                self.assertFalse(self.probe_fixture(expected)["checks"]["overlays"])

    def test_browser_reads_canonical_rule_cells(self):
        expected = self.browser_fixture()
        expected["rules"] = [{"rule": r} for r in d8.RULES]
        page = self.pack / "review.html"
        original = page.read_text()
        # The existing fixture's 'Rule 1' ... 'Rule 9' must fail against the pinned text.
        self.assertFalse(self.probe_fixture(expected)["checks"]["replay"])
        data = d8.Page(); data.feed(original)
        value = json.loads(data.data)
        value["rules"] = [{"n": i+1, "rule": r, "status": "pass", "how": "fixture"} for i, r in enumerate(d8.RULES)]
        page.write_text(original.replace(data.data, json.dumps(value)))
        self.assertTrue(self.probe_fixture(expected)["checks"]["replay"])


class D8MediaRegressions(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.base, self.new = self.root / "v1", self.root / "v2"
        self.base.mkdir(); self.new.mkdir()
        self.source = self.root / "source.mkv"
        self.ffmpeg('-f', 'lavfi', '-i', "nullsrc=s=108x192:r=30:d=4,geq=lum='128+60*sin(X/8+T*5)+40*cos(Y/7+T*4)':cb=128:cr=128",
                    '-f', 'lavfi', '-i', 'aevalsrc=0.2*sin(2*PI*(200*t+80*t*t)):s=48000:d=4',
                    '-c:v', 'ffv1', '-c:a', 'pcm_s16le', str(self.source))
        for pack, start in ((self.base, 0), (self.new, 1)):
            self.ffmpeg('-ss', str(start), '-i', str(self.source), '-t', '2', '-vf',
                        "scale=1080:1920:flags=lanczos,scale=w='trunc(1080*(1+0.16*t/2)/2)*2':h=-2:eval=frame:flags=bicubic,crop=1080:1920,scale=270:480",
                        '-c:v', 'libx264', '-preset', 'ultrafast', '-crf', '12', '-c:a', 'aac', str(pack / 'final-9x16.mp4'))
        self.edl = {"duration": 2, "words": [{"w": "word", "src_s": 1.3, "src_e": 1.6, "s": 0.3, "e": 0.6}],
                    "segments": [{"src_in": 1, "src_out": 3, "out_in": 0, "out_out": 2, "zoom": 1}]}
        self.reference = {"source": self.source, "sha256": d8.ctx_sha(self.source), "words": [{"w": "word", "s": 1.3, "e": 1.6}]}

    def ffmpeg(self, *argv):
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *argv], check=True, capture_output=True, timeout=60)

    def measure(self, name):
        tmp = self.root / name
        tmp.mkdir()
        # Only the fixture's ffmpeg decoders run; production always uses sandbox-exec.
        def sh(ctx, tmp, argv, **kw):
            r = subprocess.run(list(map(str, argv)), capture_output=True, timeout=kw['timeout'],
                               cwd=tmp, env=dict(os.environ, TMPDIR=str(tmp)))
            return SimpleNamespace(ok=r.returncode == 0)
        with patch.object(d8, 'scratch_sh', side_effect=sh):
            return d8.revision_media(None, tmp, self.base, self.new, self.edl, self.reference)

    def test_changed_source_audio_and_frames_control(self):
        ok, detail = self.measure('control')
        self.assertTrue(ok, detail)

    def test_metadata_only_remux_of_base_cannot_pass(self):
        final = self.new / 'final-9x16.mp4'
        self.ffmpeg('-i', str(self.base / final.name), '-map', '0', '-c', 'copy', '-metadata', 'comment=revised', str(final))
        self.assertNotEqual(d8.ctx_sha(final), d8.ctx_sha(self.base / final.name))
        self.assertFalse(self.measure('remux')[0])

    def test_new_audio_with_base_frames_cannot_pass(self):
        final = self.new / 'final-9x16.mp4'
        saved = self.root / 'revised.mp4'; final.rename(saved)
        self.ffmpeg('-i', str(self.base / final.name), '-i', str(saved), '-map', '0:v:0', '-map', '1:a:0', '-c', 'copy', str(final))
        ok, detail = self.measure('base-video')
        self.assertFalse(ok, detail)
        self.assertIn('frames', detail)

    def test_new_frames_with_base_audio_cannot_pass(self):
        final = self.new / 'final-9x16.mp4'
        saved = self.root / 'revised.mp4'; final.rename(saved)
        self.ffmpeg('-i', str(saved), '-i', str(self.base / final.name), '-map', '0:v:0', '-map', '1:a:0', '-c', 'copy', str(final))
        self.assertFalse(self.measure('base-audio')[0])


if __name__ == '__main__':
    unittest.main()

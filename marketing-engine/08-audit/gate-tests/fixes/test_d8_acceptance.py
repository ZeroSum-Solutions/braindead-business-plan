"""D8 must reject forged packs and review pages without exercising the verifier."""
import importlib.util
import base64
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("d8_acceptance", ENGINE / "08-audit/checks/D8.py")
d8 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d8)


class D8Acceptance(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.shared = Shared(self.root, "d8-test")
        self.addCleanup(self.shared.close)
        self.ctx = Ctx(self.shared, "D8")
        self.pack = self.root / d8.daylib.rel("v1")
        self.pack.mkdir(parents=True)

    def write(self, name, value):
        p = self.pack / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(value) if not isinstance(value, str) else value)
        return p

    def pack_files(self):
        for name in d8.PACK:
            self.write(name, "placeholder")
        outputs = [{"path": n, "sha256": self.ctx.sha(self.pack / n)} for n in d8.PACK if n != "manifest.json"]
        return outputs

    def stub_page(self, executable=""):
        self.write("final-9x16.mp4", "placeholder")
        self.write("edl.json", {"cuts": [{"out_t": 8}]})
        data = {"cuts": [{"out_t": 8}], "rules": [{"rule": f"Rule {i}"} for i in range(9)],
                "zones": {"tiktok": [{}]}, "final_sha256": self.ctx.sha(self.pack / "final-9x16.mp4")}
        text = ''.join(f'<section id="{s}">{s}</section>' for s in d8.SECTIONS)
        text += 'IG TikTok restore the word at 00:12 replay 2 s either side'
        text += '<script id="data" type="application/json">' + json.dumps(data) + '</script>'
        text += '<script>function replayCut(){} replayCut();' + executable + '</script>'
        self.write("review.html", text)

    def test_missing_declared_output_without_digest_fails(self):
        self.write("manifest.json", {"outputs": self.pack_files() + [{"path": "missing-extra.mp4"}]})
        self.assertFalse(d8.pack_parts(self.ctx, "v1")[0][1])

    def test_complete_pack_control(self):
        self.write("manifest.json", {"outputs": self.pack_files()})
        self.assertTrue(d8.pack_parts(self.ctx, "v1")[0][1])

    def test_malformed_output_and_directory_output_fail(self):
        outputs = self.pack_files()
        (self.pack/'folder').mkdir()
        for extra in (17, {'path':'folder'}, {'path':'missing','sha256':'a'*64}):
            self.write('manifest.json',{'outputs':outputs+[extra]})
            self.assertFalse(d8.pack_parts(self.ctx,'v1')[0][1])

    def test_variable_fetch_is_detected(self):
        self.stub_page('const endpoint="https://example.invalid/probe"; fetch(endpoint);')
        self.assertFalse(d8.review_parts(self.ctx, "v1")[0][1])

    def test_inline_handler_is_executable_code(self):
        pg = d8.Page()
        pg.feed('<button onclick="fetch(window.endpoint)">Replay</button>')
        self.assertTrue(any("fetch" in code for code in pg.scripts))

    def test_expected_labels_and_noop_replay_cannot_pass(self):
        self.stub_page()
        self.assertFalse(all(p[1] for p in d8.review_parts(self.ctx, "v1")))

    def test_json_attributes_are_parsed(self):
        for attrs in ('id="data" type="application/json"', "type='application/json' id='data'", 'type="application/json" id="data"'):
            pg = d8.Page()
            pg.feed('<script ' + attrs + '>{"cuts": [1]}</script>')
            self.assertEqual(getattr(pg, "data", None), '{"cuts": [1]}')

    def test_rewriting_old_pack_and_rehashing_cannot_prove_unchanged(self):
        before = d8.pack_snapshot(self.pack.parent)
        self.write("final-9x16.mp4", "rewritten old media")
        self.write("manifest.json", {"outputs": [{"path": "final-9x16.mp4", "sha256": self.ctx.sha(self.pack / "final-9x16.mp4")}]})
        after = d8.pack_snapshot(self.pack.parent)
        self.assertNotEqual(before, after)

    def restoration(self):
        target = {"src_s": 20, "src_e": 21, "what": "Ah", "words": [{"w": "Ah.", "s": 20.2, "e": 20.4}]}
        base = {"cuts": [{"out_t": 8, "src_before": 20}], "removed": [target], "settings": {"restore_src": []}}
        new = {"settings": {"restore_src": [20]}, "segments": [{"src_in": 19, "src_out": 22, "out_in": 7, "out_out": 10}],
               "words": [{"w": "Ah", "src_s": 20.2, "src_e": 20.4, "s": 8.2, "e": 8.4}], "removed": []}
        return base, new

    def test_arbitrary_restore_point_cannot_satisfy_word_request(self):
        base, new = self.restoration()
        new["settings"]["restore_src"] = [123]
        self.assertFalse(d8.restoration_ok(base, new, "WEBVTT\n\n00:00:08.200 --> 00:00:08.500\nAh\n"))

    def test_restored_word_must_appear_in_timed_captions(self):
        base, new = self.restoration()
        self.assertFalse(d8.restoration_ok(base, new, "WEBVTT\n\n00:00:08.200 --> 00:00:08.500\nsomething else\n"))

    def test_restoration_control(self):
        base, new = self.restoration()
        self.assertTrue(d8.restoration_ok(base, new, "WEBVTT\n\n00:00:08.200 --> 00:00:08.500\nAh\n"))

    def test_restore_metadata_without_source_segment_fails(self):
        base, new = self.restoration()
        new['segments'] = []
        self.assertFalse(d8.restoration_ok(base,new,"WEBVTT\n\n00:00:08.200 --> 00:00:08.500\nAh\n"))

    def test_human_row_never_passes_even_with_recorded_decision(self):
        self.write('final-9x16.mp4','v1')
        other = self.root / d8.daylib.rel('v2','final-9x16.mp4')
        other.parent.mkdir(); other.write_text('v2')
        (self.pack.parent/'recovery-test.json').write_text(json.dumps(dict(ok=True,after_kill={'final_exists':False},
            replay=dict(files_in_out_dir=['final-9x16.mp4'],partials_left=[],decodes=True),edl_replay=dict(identical_edl=True,model_calls=0))))
        self.shared.dec = {'D8-timed-review':{'state':'recorded'}}
        with patch.object(d8,'pack_parts',return_value=[]), patch.object(d8,'review_parts',return_value=[]), \
             patch.object(d8,'change_parts',return_value=[]), patch.object(d8,'retime_parts',return_value=[]), \
             patch.object(d8,'approval_part',return_value=('approval',True,'')), patch.object(d8,'pipeline_tests',return_value=('tests',True,'')):
            result=d8.run(self.ctx)
        self.assertFalse(result['passed'])
        self.assertTrue(result['waiting_on_person'])

    def test_successful_recovery_receipt_without_media_fails(self):
        self.write("edl.json", {"duration": 1})
        work = self.root / "assets/renders/day-01/v1"
        work.mkdir(parents=True)
        for name in ("plan.json", "ingest.json"):
            (work / name).write_text('{}')
        module = self.root / "03-pipelines/cut"
        module.mkdir(parents=True)
        (module / "__init__.py").write_text('')
        (module / "render.py").write_text('def render_final(*a):\n    print(\'{"ok":true,"replay":{"decodes":true}}\')\n')
        with patch.object(d8, "isolated", side_effect=lambda tmp, argv, **kw: (list(map(str, argv)), {"PYTHONDONTWRITEBYTECODE": "1"})):
            part = d8.recovery_part(self.ctx, self.root)
        self.assertFalse(part[1])
        self.assertIn("no active render", part[2])

    def test_retime_rejects_rehashed_base_and_checks_every_old_version(self):
        observed = []
        def scratch(ctx, tmp):
            p = tmp / d8.daylib.rel("v1")
            p.mkdir(parents=True)
            (p / "edl.json").write_text(json.dumps({"picked_takes": ["L3-t1"]}))
            (p / "final-9x16.mp4").write_text('v1')
        def revise(ctx, tmp, argv, env, log, timeout):
            day = tmp / d8.daylib.DAY
            ver = 2 if 'use L3-t3' in argv else 3
            observed.append(d8.pack_snapshot(day))
            p = day / f'v{ver}'
            p.mkdir()
            (p / "final-9x16.mp4").write_text(str(ver))
            (p / "edl.json").write_text(json.dumps({"picked_takes": ["L3-t3"]}))
            old = day / 'v1'
            (old / "final-9x16.mp4").write_text(f'rewritten by v{ver}')
            (old / "manifest.json").write_text(json.dumps({"outputs": [{"path": "final-9x16.mp4", "sha256": d8.ctx_sha(old / "final-9x16.mp4") }]}))
            (day / f'change-request-v{ver}.json').write_text('{"v1_unchanged":true}')
            return SimpleNamespace(ok=True, rc=0)
        with patch.object(d8, "scratch_root", side_effect=scratch), patch.object(d8, "render_process", side_effect=revise), \
             patch.object(d8, "ctx_verify", return_value=True), patch.object(d8, "recovery_part", return_value=('recovery', True, '')), \
             patch.object(d8, "isolated", side_effect=lambda tmp,argv,**kw:(argv,{})):
            parts = d8.retime_parts(self.ctx)
        self.assertEqual(len(observed), 2)
        self.assertIn('v2', observed[1])
        self.assertFalse(parts[0][1])
        self.assertIn('independently intact False', parts[0][2])
        self.assertFalse(parts[1][1])


class D8Browser(unittest.TestCase):
    setUp = D8Acceptance.setUp
    write = D8Acceptance.write
    def browser_fixture(self):
        video = self.pack / 'proxy-480.mp4'
        subprocess.run(['ffmpeg','-nostdin','-v','error','-f','lavfi','-i','color=c=blue:s=90x160:r=30:d=8',
                        '-f','lavfi','-i','anullsrc=r=48000:cl=mono','-t','8','-c:v','libx264','-pix_fmt','yuv420p',
                        '-c:a','aac','-movflags','+faststart',str(video)], check=True, capture_output=True)
        (self.pack / 'original-excerpts-360.mp4').write_bytes(video.read_bytes())
        (self.pack / 'proof-shot.png').write_bytes(base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+a9ZkAAAAASUVORK5CYII='))
        (self.pack / 'cover.png').write_bytes((self.pack / 'proof-shot.png').read_bytes())
        (self.pack / 'captions.vtt').write_text('WEBVTT\n\n00:00:02.000 --> 00:00:03.000\nword\n')
        cuts = [{'out_t':4, 'src_before':4, 'src_after':5, 'level_before_db':-60,'level_after_db':-60,'in_silence':True}]
        excerpts = {'cuts':[{'before':{'src_s':2,'src_e':4,'x_s':0},'after':{'src_s':5,'src_e':7,'x_s':2}}],
                    'intervals':[{'src_s':2,'src_e':4,'x_s':0},{'src_s':5,'src_e':7,'x_s':2}]}
        rules = [{'n':i+1,'rule':f'Rule {i+1}','status':'pass','how':'fixture'} for i in range(9)]
        segments = [{'src_in':0,'src_out':4,'out_in':0,'out_out':4},{'src_in':5,'src_out':9,'out_in':4,'out_out':8}]
        data = dict(day=1, day2='01', version=1, title='Fixture', lede='Fixture', internal=False, ai_generated=False,
                    rights=dict(inputs=['fixture'],source='fixture',licence='test',scope='test',ai_disclosure='none'),
                    proof=dict(line='proof',t=3,src_t=3), cues=[{'w':'word','s':2,'e':3}],phrases=[dict(text='word',s=2,e=3)],
                    captionFacts='',source={'duration_s':10},duration=8,segments=segments,cuts=cuts,removed=[],excerpts=excerpts,
                    zones=dict(tiktok=[{'x':[0,1080],'y':[300,1200]}],reels=[{'x':[65,1015],'y':[300,1200]}],
                               shorts=[{'x':[48,888],'y':[300,1200]}],caption_band={'x':[80,880],'y':[1000,1200]}),
                    caption_bbox=None,zoneNote='fixture',rules=rules,redText='fixture',qc=dict(passed=True,required=1,required_passed=1,checks=[]),
                    open=[],final_sha256='a'*64,files=['proxy-480.mp4'])
        template = (ENGINE / '06-templates/review/review.template.html').read_text().replace('/*__FONTS__*/','')
        self.write('review.html',template.replace('/*__DATA__*/',json.dumps(data)))
        zones={'platform_clear_bands':{k:{'bands_px':data['zones'][k]} for k in ('reels','tiktok')},
               'adopted':{'caption_band':data['zones']['caption_band']}}
        return dict(sections=d8.SECTIONS,edl={'duration':8,'cuts':cuts},rules=rules,excerpts=excerpts,zones=zones)

    def probe_fixture(self, expected):
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', TMPDIR=str(self.root))
        r = subprocess.run([sys.executable,'-c',d8.BROWSER,str(self.pack),json.dumps(expected),str(self.root)],
                           capture_output=True,text=True,env=env,timeout=90,cwd=self.root)
        self.assertEqual(r.returncode,0,r.stderr[-1000:])
        return json.loads(r.stdout)

    def recovery_fixture(self, corrupt=False):
        self.browser_fixture()
        self.write('edl.json', {'duration':8})
        work = self.root/'assets/renders/day-01/v1'
        work.mkdir(parents=True)
        (work/'plan.json').write_text('{}')
        (work/'ingest.json').write_text(json.dumps({'video':str(self.pack/'proxy-480.mp4'),'audio48':str(self.pack/'proxy-480.mp4')}))
        module=self.root/'03-pipelines/cut'
        module.mkdir(parents=True)
        (module/'__init__.py').write_text('')
        (module/'render.py').write_text('''import shutil,time
def render_final(edl,plan,src,audio,work,final):
    stage=work/'staging'
    if stage.exists(): shutil.rmtree(stage)
    stage.mkdir(parents=True)
    (stage/'render.partial.mp4').write_bytes(b'partial')
    time.sleep(0.5)
    final.write_bytes(b'bad-media') if plan.get('corrupt') else shutil.copyfile(src,final)
    shutil.rmtree(stage)
''')
        if corrupt: (work/'plan.json').write_text('{"corrupt":true}')
        # Only the self-authored, network-free fixture renderer runs without nested sandbox-exec.
        with patch.object(d8,'isolated',side_effect=lambda tmp,argv,**kw:(list(map(str,argv)),{'PYTHONDONTWRITEBYTECODE':'1'})):
            return d8.recovery_part(self.ctx,self.root)

    def test_recovery_control_observes_kill_and_decodes_media(self):
        part=self.recovery_fixture()
        self.assertTrue(part[1],part)

    def test_corrupt_recovered_media_cannot_pass(self):
        part=self.recovery_fixture(corrupt=True)
        self.assertFalse(part[1],part)
        self.assertIn('decode False',part[2])

    def test_working_browser_control_and_computed_handler_network(self):
        expected=self.browser_fixture()
        clean=self.probe_fixture(expected)
        self.assertTrue(all(clean['checks'].values()), clean)
        page=self.pack/'review.html'
        page.write_text(page.read_text().replace('<body>', '<body onpointerdown="window[\'fe\'+\'tch\'](\'https://example.invalid/probe\')">'))
        bad=self.probe_fixture(expected)
        self.assertFalse(bad['checks']['offline'],bad)
        self.assertGreater(bad['attempts'],0)


if __name__ == "__main__":
    unittest.main()

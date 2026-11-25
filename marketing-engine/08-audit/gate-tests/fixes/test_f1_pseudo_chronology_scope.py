"""F1 rejects unmeasured pseudo text and forged chronology, and isolates slide gates."""
from contextlib import ExitStack, redirect_stdout
import io
import hashlib
import json
import subprocess
import sys
import unittest
from unittest.mock import patch

from PIL import Image
from judge import core
from stills import build, check
import test_f1_source_binding as sources
from test_f1_acceptance import Cmd, ENGINE, f1
import test_f1_review_fixes as pixel_fixtures


class F1PseudoText(unittest.TestCase):
    setUpClass = classmethod(sources.F1SourceBinding.setUpClass.__func__)
    setUp = sources.F1SourceBinding.setUp
    measure = sources.F1SourceBinding.measure

    def test_first_line_size_change_is_rejected_before_masking(self):
        css = 'p{font-size:48px}p::first-line{font-size:20px}'
        with self.assertRaisesRegex(f1.checklib.MeasureError, 'first-line'):
            self.measure('<p>Small caption text</p>', export_css=css, source_css=css)

    def test_first_letter_size_change_is_rejected_before_masking(self):
        css = 'p{font-size:48px}p::first-letter{font-size:20px}'
        with self.assertRaisesRegex(f1.checklib.MeasureError, 'first-letter'):
            self.measure('<p>Small caption text</p>', export_css=css, source_css=css)

    def test_ancestor_pseudo_style_cannot_hide_small_inline_text(self):
        css = 'p{font-size:48px}p::first-line{font-size:20px}'
        with self.assertRaisesRegex(f1.checklib.MeasureError, 'first-line'):
            self.measure('<p><span>Small caption text</span></p>', export_css=css, source_css=css)

    def test_pseudo_colour_alone_keeps_40px_text_measurable(self):
        css = 'p::first-line{color:blue}p::first-letter{color:red}'
        result = self.measure('<p>Keep building</p>', export_css=css, source_css=css)
        self.assertEqual(result['slide-01.png']['sizes'], [40])


class F1AuthenticatedChronology(unittest.TestCase):
    setUp = pixel_fixtures.F1PanelPixels.setUp

    def panel(self, name, passed, at):
        directory = self.ctx.A / 'blind/still' / name
        pack = directory / 'pack'
        slide = self.ctx.O / 'stills/slide-01.png'
        Image.new('RGB', (64, 64), 'black').save(slide)
        with patch.object(core, '_read_text', return_value='The image fills this frame.'):
            public = core.build_pack(pack_dir=pack, type_='still', modality='frames',
                                     brief='Judge the visible image.',
                                     items=[core.ItemSpec(role, slide) for role in f1.checklib.ROLES],
                                     judges=self.judges, pack_id='chronology-' + name, seed='fixture')
        key = core._unseal_key(json.loads((pack / 'sealed/key.enc.json').read_text()), public['pack_id'])
        for judge in self.judges:
            labels = key['labels'][judge]
            items = {label: {'scores': {d: (5 if passed else 3) if role == 'candidate' else 3
                                       for d in core.DIMENSIONS},
                             'cites': {d: {'at': 1, 'note': 'The visible first frame.'} for d in core.DIMENSIONS},
                             'saw': 'An image is visible.', 'last_third': 'The image stays visible.', 'last_third_at': 1}
                     for label, role in labels.items()}
            ranking = [next(label for label, actual in labels.items() if actual == role)
                       for role in f1.checklib.ROLES]
            core.lock_ballot(pack, judge, {'items': items, 'ranking': ranking,
                                          'inputs_consumed': {'modality': 'frames'}})
        core.open_key(pack)
        (directory / 'verdict.json').write_text('{}')
        self.retime(directory, at)
        evaluated = f1.checklib._evaluate_pack(self.ctx, core, directory)
        self.assertIs(evaluated['passed'], passed, evaluated['why'])
        return directory

    def retime(self, directory, at):
        rows = core.ledger_read(directory / 'pack')
        previous = core.GENESIS
        for row in rows:
            if row['event'] == 'open':
                row['at'] = at
            row['prev'] = previous
            row['hash'] = core._entry_hash(row)
            previous = row['hash']
        (directory / 'pack/ledger.jsonl').write_text(''.join(json.dumps(row) + '\n' for row in rows))
        self.assertTrue(core.ledger_verify(rows)[0])

    def test_rehashed_open_time_cannot_hide_authenticated_failure(self):
        passing = self.panel('older-pass', True, '2026-11-20T01:00:00Z')
        self.panel('newer-fail', False, '2026-11-20T02:00:00Z')
        with patch.object(f1, 'SLIDES', ['slide-01.png']):
            self.assertFalse(f1.carousel_panel(self.ctx)[1])
            self.retime(passing, '2099-01-01T00:00:00Z')
            evaluated = f1.checklib._evaluate_pack(self.ctx, core, passing)
            self.assertTrue(evaluated['passed'], evaluated['why'])
            result = f1.carousel_panel(self.ctx)
            self.assertFalse(result[1], result[2])

    def test_later_pass_without_authenticated_chronology_retains_failure(self):
        self.panel('older-fail', False, '2026-11-20T01:00:00Z')
        self.panel('newer-pass', True, '2026-11-20T02:00:00Z')
        with patch.object(f1, 'SLIDES', ['slide-01.png']):
            self.assertFalse(f1.carousel_panel(self.ctx)[1])


class F1PseudoMeasurement(unittest.TestCase):
    def measure(self, pseudo, size):
        function = 'const effectiveSize = el => {' + f1.RENDER.split('const effectiveSize = el => {', 1)[1].split('const visible =', 1)[0]
        script = '''
            class DOMMatrix {
                constructor() { this.a = this.d = 1; this.b = this.c = 0; this.is2D = true; }
                scale() { return this; }
                multiply() { return this; }
            }
            const embedded = new Map(), parent = e => e.parentElement, style = e => e.css;
            const css = {fontSize:'48px', display:'block', rotate:'none', scale:'none',
                         transform:'none', perspective:'none', zoom:1};
            const view = {SVGElement:class {}, SVGGraphicsElement:class {},
                          getComputedStyle:(e,p) => p === PSEUDO ? {...e.css, fontSize:SIZE} : e.css};
            const el = {css, ownerDocument:{defaultView:view}, parentElement:null};
        '''.replace('PSEUDO', json.dumps(pseudo)).replace('SIZE', json.dumps(size))
        script += function + '''
            try { process.stdout.write(JSON.stringify({size:effectiveSize(el)})); }
            catch (error) { process.stdout.write(JSON.stringify({error:error.message})); }
        '''
        result = subprocess.run(['node', '-e', script], capture_output=True, text=True, check=True, timeout=15)
        return json.loads(result.stdout)

    def test_first_line_size_change_cannot_be_measured_as_48px(self):
        self.assertIn('first-line', self.measure('::first-line', '20px').get('error', ''))

    def test_first_letter_size_change_cannot_be_measured_as_48px(self):
        self.assertIn('first-letter', self.measure('::first-letter', '20px').get('error', ''))

    def test_unchanged_pseudo_size_keeps_the_normal_measurement(self):
        self.assertEqual(self.measure('::first-line', '48px'), {'size': 48})


class F1SlideGateScope(unittest.TestCase):
    setUp = sources.F1SourceBinding.setUp

    def prepare(self):
        out = self.ctx.O / 'stills'
        (out / 'source').mkdir(parents=True)
        files, alts, specs = {}, [], []
        for index, name in enumerate(f1.SLIDES, 1):
            text = 'Keep building?' if index == 6 else 'Keep building'
            alt = 'A black slide shows the words ' + text + ' in large white letters.'
            (out / name).write_bytes(b'fixture image ' + bytes([index]))
            audit = {'blocks': [{'role': 'headline', 'text': text, 'rect': [0, 0, 800, 100]}],
                     'runs': [{'text': text, 'size': 48, 'role': 'headline', 'family': 'Inter',
                               'rect': [0, 0, 800, 100], 'color': 'rgb(255,255,255)', 'alpha': 1}],
                     'pseudo': [], 'fonts_loaded': ['Inter 400']}
            files[name] = {'kind': 'slide', 'index': index, 'width': 1080, 'height': 1350,
                           'sha256': self.ctx.sha(out / name), 'audit': audit}
            alts.append({'file': name, 'alt': alt, 'reading_order': [text], 'png_sha256': files[name]['sha256']})
            specs.append({'headline': text, 'alt': alt})
        beat = {'beat': {'sources': []}, 'carousel': {'kicker': '', 'slides': specs},
                'covers': [{'title': 'Forbidden cover copy', 'vars': {'unapproved': 'bad'}}]}
        (out / 'audit.json').write_text(json.dumps({'files': files}))
        (out / 'alt.json').write_text(json.dumps({'items': alts + [{'file': 'cover-01.png', 'alt': ''}]}))
        (out / 'source/beat.json').write_text(json.dumps(beat))
        # This cover record produces the non-prefixed negative-control error in the original combined check.
        evidence = {it['file']: {'png_sha256': it['png_sha256'],
                                'alt_sha256': hashlib.sha256(it['alt'].encode()).hexdigest(),
                                'question_sha256': check.jevcheck.sha_json(check.jevcheck.alt_question('img', 'alt')),
                                'image_file': it['file'], 'image_sha256': it['png_sha256'], 'probability': .9}
                    for it in alts}
        (out / 'jev.json').write_text(json.dumps({'min_probability': .6, 'ffmpeg': 'fixture', 'alt': evidence}))
        tools = self.root / '06-templates/motion/_tools'
        tools.parent.mkdir(parents=True)
        tools.symlink_to(ENGINE / '06-templates/motion/_tools', target_is_directory=True)
        return out

    def result(self):
        def execute(argv, **kwargs):
            output, rc = io.StringIO(), 0
            with patch.object(sys, 'argv', ['-c', *argv[3:]]), redirect_stdout(output):
                try:
                    exec(argv[2], {'__name__': '__main__'})
                except SystemExit as exc:
                    rc = exc.code
            return Cmd(argv, rc, output.getvalue(), 0)
        policy = {'name_gate': False, 'price_gate': False, 'names': [], 'phrases': ['forbidden'],
                  'patterns': [], 'price_patterns': []}
        with ExitStack() as stack:
            for obj, attr, value in ((build, 'OUT_REL', build.OUT_REL), (check, 'COVERS', check.COVERS),
                                     (check, 'check_jev', check.check_jev)):
                stack.enter_context(patch.object(obj, attr, value))
            stack.enter_context(patch.object(check, '_policy', return_value=policy))
            stack.enter_context(patch.object(check.tokens, 'load_brand', return_value={'color': {'canvas': '#000000'}}))
            stack.enter_context(patch.object(check.pixels, 'decode_rgb', return_value=b''))
            stack.enter_context(patch.object(check.pixels, 'run_contrast', return_value={'ratio': 21}))
            stack.enter_context(patch.object(check.pixels, 'ocr_text', return_value='Keep building?'))
            stack.enter_context(patch.object(check.jevcheck.procs, 'tool_version', return_value='fixture'))
            stack.enter_context(patch.object(check.jevcheck, 'alt_image', side_effect=lambda png, *_: png))
            stack.enter_context(patch.object(self.ctx, 'sh', side_effect=execute))
            return f1.carousel_gates(self.ctx)

    def test_missing_cover_control_and_broken_cover_copy_do_not_fail_slides(self):
        self.prepare()
        result = self.result()
        self.assertTrue(result[1], result[2])

    def test_slide_size_failure_is_retained(self):
        out = self.prepare()
        audit = json.loads((out / 'audit.json').read_text())
        audit['files']['slide-02.png']['audit']['runs'][0]['size'] = 20
        (out / 'audit.json').write_text(json.dumps(audit))
        self.assertFalse(self.result()[1])

    def test_missing_slide_still_fails(self):
        out = self.prepare()
        (out / 'slide-03.png').unlink()
        self.assertFalse(self.result()[1])

    def test_slide_copy_failure_is_retained(self):
        out = self.prepare()
        beat = json.loads((out / 'source/beat.json').read_text())
        beat['carousel']['slides'][0]['headline'] = 'Forbidden slide copy'
        (out / 'source/beat.json').write_text(json.dumps(beat))
        self.assertFalse(self.result()[1])

    def test_stale_slide_jev_alt_evidence_still_fails(self):
        out = self.prepare()
        evidence = json.loads((out / 'jev.json').read_text())
        evidence['alt']['slide-02.png']['alt_sha256'] = 'stale'
        (out / 'jev.json').write_text(json.dumps(evidence))
        self.assertFalse(self.result()[1])

    def test_selected_run_is_validated_without_changing_original_files(self):
        self.ctx.O = self.root / '07-outputs/acceptance-02'
        out = self.prepare()
        before = {p.relative_to(out): p.read_bytes() for p in out.rglob('*') if p.is_file()}
        legacy = self.root / '07-outputs/acceptance-01/stills'
        legacy.mkdir(parents=True)
        (legacy / 'audit.json').write_text('{}')
        result = self.result()
        self.assertTrue(result[1], result[2])
        self.assertEqual(before, {p.relative_to(out): p.read_bytes() for p in out.rglob('*') if p.is_file()})


if __name__ == '__main__':
    unittest.main()

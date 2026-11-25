"""F1 counts qualified vision ballots and signed revisions; pseudo glyphs retain their sizes."""
import importlib.util
import json
from pathlib import Path
import unittest
from unittest.mock import patch

from PIL import Image
from judge import core
from test_f1_acceptance import f1
from test_f1_review_fixes import F1PanelPixels
from test_f1_source_binding import F1SourceBinding


class F1QualifiedRevisions(unittest.TestCase):
    setUp = F1PanelPixels.setUp

    def prepare(self):
        self.registry = {
            'one': {'backend': 'codex', 'family': 'openai', 'model': 'gpt-6.1-sol'},
            'two': {'backend': 'claude', 'family': 'anthropic', 'model': 'claude-opus-5-5'},
            'three': {'backend': 'agy', 'family': 'google', 'model': 'gemini-4-carbon-high'},
        }
        self.active = set(self.registry)
        self.image = self.ctx.O / 'stills/slide-01.png'
        Image.new('RGB', (64, 64), 'black').save(self.image)

    def panel(self, subject, *, passed=True, directory=None, model=None, wrong_pixels=False):
        directory = self.ctx.A / 'blind/still' / (directory or subject.replace('/', '_'))
        pack = directory / 'pack'
        strip = core._strip_image
        def materialise(src, dest):
            if wrong_pixels:
                dest.parent.mkdir(parents=True, exist_ok=True)
                Image.new('RGB', (64, 64), 'white').save(dest)
            else:
                strip(src, dest)
        with patch.object(core, '_read_text', return_value='The image fills this frame.'), \
             patch.object(core, '_strip_image', side_effect=materialise):
            pub = core.build_pack(pack_dir=pack, type_='still', modality='frames', brief='Judge this image.',
                                  items=[core.ItemSpec(r, self.image, note=subject if r == 'candidate' else '')
                                         for r in f1.checklib.ROLES],
                                  judges={j: c['family'] for j, c in self.registry.items()}, seed='fixture')
        key = core._unseal_key(json.loads((pack / 'sealed/key.enc.json').read_text()), pub['pack_id'])
        for j, cfg in self.registry.items():
            labels = key['labels'][j]
            items = {label: {'scores': {d: (5 if passed else 3) if role == 'candidate' else 3
                                       for d in core.DIMENSIONS},
                             'cites': {d: {'at': 1, 'note': 'The visible first frame.'} for d in core.DIMENSIONS},
                             'saw': 'An image is visible.', 'last_third': 'The image stays visible.', 'last_third_at': 1}
                     for label, role in labels.items()}
            ranking = [next(label for label, actual in labels.items() if actual == role) for role in f1.checklib.ROLES]
            core.lock_ballot(pack, j, {'items': items, 'ranking': ranking, 'model': model or cfg['model'],
                                       'inputs_consumed': {'modality': 'frames'}})
        core.open_key(pack)
        (directory / 'verdict.json').write_text('{}')
        return directory

    def result(self):
        with patch.object(f1, 'SLIDES', ['slide-01.png']), \
             patch.object(f1, 'panel_eligibility', return_value=(self.registry, self.active, []), create=True):
            return f1.carousel_panel(self.ctx)

    def test_current_qualified_ballots_pass(self):
        self.prepare()
        self.panel('slide-01-r1')
        self.assertTrue(self.result()[1], self.result()[2])

    def test_unqualified_judges_cannot_supply_three_families(self):
        self.prepare()
        self.panel('slide-01-r1')
        self.active.clear()
        self.assertFalse(self.result()[1])

    def test_one_unqualified_ballot_fails_the_panel(self):
        self.prepare()
        self.panel('slide-01-r1')
        self.active.remove('one')
        self.assertFalse(self.result()[1])

    def test_current_registry_family_must_match_sealed_roster(self):
        self.prepare()
        self.panel('slide-01-r1')
        self.registry['one']['family'] = 'other'
        self.assertFalse(self.result()[1])

    def test_authenticated_ballot_model_must_match_current_registry(self):
        self.prepare()
        self.panel('slide-01-r1', model='old-model')
        self.assertFalse(self.result()[1])

    def test_new_signed_revision_supersedes_an_old_failure(self):
        self.prepare()
        old = self.panel('slide-01-r1', passed=False)
        self.panel('slide-01-r2')
        (old / 'verdict.json').write_text(json.dumps({'checked_at': '2099-01-01T00:00:00Z', 'revision': 999}))
        self.assertTrue(self.result()[1], self.result()[2])

    def test_latest_signed_failure_is_not_hidden_by_old_success(self):
        self.prepare()
        self.panel('slide-01-r1')
        self.panel('slide-01-r2', passed=False)
        self.assertFalse(self.result()[1])

    def test_unsigned_revision_cannot_supersede_failure(self):
        self.prepare()
        self.panel('slide-01-r1', passed=False)
        self.panel('slide-01-r1', directory='slide-01-r999')
        self.assertFalse(self.result()[1])

    def test_distinct_subject_cannot_supersede_another_examples_failure(self):
        self.prepare()
        self.panel('slide-01-r1', passed=False)
        self.panel('unrelated-r999')
        self.assertFalse(self.result()[1])

    def test_latest_revision_with_wrong_shown_pixels_cannot_be_skipped(self):
        self.prepare()
        self.panel('slide-01-r1')
        self.panel('slide-01-r2', wrong_pixels=True)
        self.assertFalse(self.result()[1])

    def test_new_revision_can_correct_an_older_wrong_pixel_panel(self):
        self.prepare()
        self.panel('slide-01-r1', wrong_pixels=True)
        self.panel('slide-01-r2')
        self.assertTrue(self.result()[1], self.result()[2])

    def test_six_slides_each_choose_their_own_latest_revision(self):
        self.prepare()
        for index, name in enumerate(f1.SLIDES):
            self.image = self.ctx.O / 'stills' / name
            Image.new('RGB', (64, 64), (index * 30, 0, 0)).save(self.image)
            self.panel(name[:-4] + '-r1', passed=False)
            self.panel(name[:-4] + '-r2')
        with patch.object(f1, 'panel_eligibility', return_value=(self.registry, self.active, [])):
            result = f1.carousel_panel(self.ctx)
        self.assertTrue(result[1], result[2])


class F1EligibilityEvidence(unittest.TestCase):
    setUp = F1PanelPixels.setUp

    def prepare(self):
        spec = importlib.util.spec_from_file_location('f1_test_judge_evidence', Path(f1.__file__).with_name('I1.py'))
        self.evidence = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.evidence)
        self.registry = {'one': {'backend': 'codex', 'family': 'openai', 'model': 'gpt-6.1-sol'}}
        base = self.root / '04-agents/judges'
        (base / 'still/slop').mkdir(parents=True)
        (base / 'judges.json').write_text(json.dumps({'judges': self.registry}))
        for path, obj in [('still/anchors.json', {'anchors': [{'id': f'a{i}'} for i in range(3)]}),
                          ('still/slop/slop.json', {'controls': [{'id': f's{i}'} for i in range(3)]}),
                          ('modality.json', {})]:
            (base / path).write_text(json.dumps(obj))
        self.history = [{'schema': 2, 'type': 'still', 'judge': 'one', 'fingerprint': self.registry['one'],
                         'pack': f'08-audit/judge-runs/calibration-still-{i}', 'pack_id': f'calibration-still-{i}',
                         'valid': True} for i in range(3)]
        (base / 'still/calibration-history.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in self.history))

    def eligible(self, *, calibrated=True, vision=True, ordered=None):
        with patch.object(f1, 'judge_evidence', return_value=self.evidence), \
             patch.object(self.evidence, 'calibration_order', return_value=({('still', 'one'): self.history if ordered is None else ordered}, [])), \
             patch.object(self.evidence, 'recompute_run', return_value=(calibrated, 'fixture evidence')), \
             patch.object(self.evidence, 'recompute_probe', return_value=(vision, 'fixture evidence')):
            return f1.panel_eligibility(self.ctx, core)[1]

    def test_valid_current_calibration_and_vision_are_required(self):
        self.prepare()
        self.assertEqual(self.eligible(), {'one'})
        self.assertEqual(self.eligible(calibrated=False), set())
        self.assertEqual(self.eligible(vision=False), set())
        self.assertEqual(self.eligible(vision=None), set())

    def test_history_cannot_omit_an_authenticated_failed_attempt(self):
        self.prepare()
        later = {**self.history[-1], 'pack': 'later', 'pack_id': 'later', 'valid': False}
        self.assertEqual(self.eligible(ordered=self.history + [later]), set())

    def test_three_distinct_calibration_runs_are_required(self):
        self.prepare()
        self.assertEqual(self.eligible(ordered=self.history[:2]), set())


class F1PseudoGlyphSizes(unittest.TestCase):
    setUpClass = classmethod(F1SourceBinding.setUpClass.__func__)
    setUp = F1SourceBinding.setUp
    measure = F1SourceBinding.measure

    def check_sizes(self, body, css, minimum):
        result = self.measure(body, export_css=css, source_css=css)
        sizes = result['slide-01.png']['sizes']
        self.assertTrue(sizes)
        self.assertAlmostEqual(min(sizes), minimum, places=5)

    def test_larger_first_letter_keeps_valid_headline(self):
        self.check_sizes('<p>Keep building</p>', 'p{font-size:80px}p::first-letter{font-size:90px}', 80)

    def test_first_line_can_enlarge_all_visible_glyphs(self):
        self.check_sizes('<p>Keep building</p>', 'p{font-size:20px}p::first-line{font-size:80px}', 80)

    def test_only_glyph_can_take_its_size_from_first_letter(self):
        self.check_sizes('<p>A</p>', 'p{font-size:20px}p::first-letter{font-size:80px}', 80)

    def test_both_pseudo_styles_measure_the_glyphs_they_affect(self):
        self.check_sizes('<p>Keep building</p>',
                         'p{font-size:20px}p::first-line{font-size:80px}p::first-letter{font-size:90px}', 80)

    def test_first_line_inherits_into_inline_children(self):
        self.check_sizes('<p><span>Keep building</span></p>',
                         'p{font-size:20px}p::first-line{font-size:80px}', 80)

    def test_later_line_retains_its_smaller_base_size(self):
        css = 'p{font-size:20px}p::first-line{font-size:80px}'
        with self.assertRaises(f1.checklib.MeasureError):
            self.measure('<p>Keep building<br>tiny second line</p>', export_css=css, source_css=css)

    def test_pseudo_size_is_composed_with_ancestor_scale(self):
        self.check_sizes('<section><p>Keep building</p></section>',
                         'section{transform:scale(.5);transform-origin:top left}'
                         'p{font-size:160px}p::first-letter{font-size:180px}', 80)

    def test_pseudo_measurement_keeps_zoom(self):
        self.check_sizes('<p>Keep building</p>',
                         'body{zoom:.5}p{font-size:160px}p::first-line{font-size:180px}', 90)


if __name__ == '__main__':
    unittest.main()

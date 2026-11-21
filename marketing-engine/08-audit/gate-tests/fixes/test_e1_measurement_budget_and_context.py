"""E1 acceptance sinks: short-film cadence, contextual watermarks and complete cached scans."""
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / '03-pipelines'))
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location('e1_budget_context', ENGINE / '08-audit/checks/E1.py')
e1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(e1)


class MeasurementTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix='e1-budget-context-')
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, 'budget-context')
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, 'E1')
        self.base = self.ctx.O / 'product'
        self.base.mkdir(parents=True)

    def cadence(self, stamps, count=30, duration='1'):
        probe = {'streams': [
            {'codec_type': 'video', 'width': 1080, 'height': 1080, 'codec_name': 'h264',
             'profile': 'High', 'pix_fmt': 'yuv420p', 'r_frame_rate': '30/1',
             'avg_frame_rate': '30/1', 'duration': duration, 'nb_frames': str(count)},
            {'codec_type': 'audio', 'codec_name': 'aac', 'sample_rate': '48000'}],
            'format': {'duration': duration, 'bit_rate': '10000000'}}
        with patch.dict(e1.FILMS, {'1x1': e1.FILMS['1x1']}, clear=True), \
                patch.object(e1.checklib, 'probe', return_value=probe), \
                patch.object(e1.checklib, 'loudness', return_value={'lufs': -14, 'true_peak': -1}), \
                patch.object(self.ctx, 'sh', return_value=Cmd([], 0, '\n'.join(map(str, stamps)), 0)):
            return next(p[1] for p in e1.film_parts(self.ctx, self.base, '') if 'frame step' in p[0])

    def test_one_second_square_has_no_minimum_timestamp_count(self):
        self.assertTrue(self.cadence([i / 30 for i in range(30)]))
        self.assertTrue(self.cadence([0], count=1, duration=str(1 / 30)))

    def test_truncated_irregular_nonfinite_and_drifting_timestamps_fail(self):
        for stamps in ([i / 30 for i in range(29)], [i / 30 for i in range(31)],
                       [0, float('nan'), *[i / 30 for i in range(2, 30)]],
                       [i * .034 for i in range(30)]):
            with self.subTest(stamps=stamps[:2]):
                self.assertFalse(self.cadence(stamps))

    def clip(self, headline, seconds=1, size=(640, 360), background=None):
        from PIL import Image, ImageDraw, ImageFont
        image = Image.new('RGB', size, '#101010')
        draw = ImageDraw.Draw(image)
        font = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf', round(size[0] / 22))
        draw.text((size[0] * .12, size[1] * .28), headline, font=font, fill='white')
        if background:
            draw.text((0, size[1] * .85), background, font=font, fill='white')
        png = self.root / 'source.png'
        image.save(png)
        film = self.base / 'fixture.mkv'
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-loop', '1', '-i', str(png),
                        '-t', str(seconds), '-r', '30', '-c:v', 'ffv1', str(film)],
                       check=True, capture_output=True, timeout=90)
        (self.base / 'scenes.json').write_text(json.dumps({'formats': {'16x9': {'scenes': [
            {'id': 'hook', 'kind': 'hook', 'dur': seconds, 'headline': headline}]}}}))
        return {'16x9': ('fixture.mkv', size, None)}

    def scan(self, films, *, content=True, watermark=False, repeats=1, changes=()):
        requests = []
        class Judge:
            ready, detail = True, 'controlled visual boundary; media tools are real'
            def check(self, image, edits):
                requests.append(edits)
                measured = {k: True for k in edits}
                for k, v in edits.items():
                    if k.startswith('watermark_content_'):
                        measured[k] = content
                    if k.startswith('caption_line_') and v['box'][0] < 20:
                        measured[k] = False
                return {'watermark': watermark, 'edits': measured}
        judge = Judge()
        with patch.dict(e1.FILMS, films, clear=True):
            results = [e1.ocr_parts(self.ctx, self.base, f'pass-{i} ', [], self.root,
                                    changes=changes, visual=judge) for i in range(repeats)]
        return results, requests

    @unittest.skipUnless(shutil.which('ffmpeg') and Path(e1.TESS).is_file(), 'local media tools required')
    def test_no_watermark_caption_and_incidental_vendor_are_content(self):
        films = self.clip('No watermark', background='Shutterstock')
        results, _ = self.scan(films)
        self.assertTrue(all(p[1] for parts in results for p in parts), results)

    @unittest.skipUnless(shutil.which('ffmpeg') and Path(e1.TESS).is_file(), 'local media tools required')
    def test_attribution_visual_logo_and_unresolved_content_fail(self):
        films = self.clip('Made with CapCut')
        results, _ = self.scan(films)
        self.assertFalse(all(p[1] for parts in results for p in parts))
        films = self.clip('No watermark')
        for options in ({'content': False}, {'watermark': True}):
            # A separate judge is a separate measurement context.
            results, _ = self.scan(films, **options)
            self.assertFalse(all(p[1] for parts in results for p in parts))

    @unittest.skipUnless(shutil.which('ffmpeg') and Path(e1.TESS).is_file(), 'local media tools required')
    def test_identical_frames_reuse_ocr_but_new_edit_queries_need_vision(self):
        films = self.clip('Headline')
        results, requests = self.scan(films, repeats=4, changes=[{'kind': 'hook', 'set': {'headline': 'Headline'}}])
        self.assertTrue(all(p[1] for parts in results for p in parts), results)
        self.assertEqual(len(requests), 2)
        self.assertLessEqual(sum(c['argv'][0] == e1.TESS for c in self.ctx.commands), 1)

    @unittest.skipUnless(shutil.which('ffmpeg') and Path(e1.TESS).is_file(), 'local media tools required')
    def test_missing_ocr_page_and_decoded_frame_fail_closed(self):
        films = self.clip('Headline')
        real = self.ctx.sh
        def command(argv, **kw):
            if argv[0] == e1.TESS:
                return Cmd(argv, 0, 'level\tpage_num\tblock_num\tpar_num\tline_num\tword_num\tleft\ttop\twidth\theight\tconf\ttext\n', 0)
            return real(argv, **kw)
        with patch.object(self.ctx, 'sh', side_effect=command):
            with self.assertRaisesRegex(e1.checklib.MeasureError, 'omitted a frame'):
                self.scan(films)
        doc = json.loads((self.base / 'scenes.json').read_text())
        doc['formats']['16x9']['scenes'][0]['dur'] = 2
        (self.base / 'scenes.json').write_text(json.dumps(doc))
        with self.assertRaisesRegex(e1.checklib.MeasureError, 'complete scene timeline'):
            self.scan(films)

    @unittest.skipUnless(shutil.which('ffmpeg') and Path(e1.TESS).is_file(), 'local media tools required')
    def test_first_middle_and_last_frame_logos_cannot_hide_in_reuse(self):
        from PIL import Image
        films = self.clip('Headline')
        folder = self.root / 'frames'
        folder.mkdir()
        source = self.root / 'source.png'
        for frame in (0, 14, 29):
            for i in range(30):
                with Image.open(source) as image:
                    if i == frame:
                        image.putpixel((0, 0), (255, 0, 0))
                    image.save(folder / f'{i}.png')
            subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-framerate', '30',
                            '-i', str(folder / '%d.png'), '-c:v', 'ffv1', str(self.base / 'fixture.mkv')],
                           check=True, capture_output=True, timeout=30)
            class Judge:
                ready, detail = True, 'controlled single-frame logo'
                def check(self, path, queries):
                    with Image.open(path) as image:
                        marked = image.convert('RGB').getpixel((0, 0)) == (255, 0, 0)
                    return {'watermark': marked, 'edits': dict.fromkeys(queries, True)}
            with patch.dict(e1.FILMS, films, clear=True):
                parts = e1.ocr_parts(self.ctx, self.base, '', [], self.root, visual=Judge())
            self.assertFalse(next(p[1] for p in parts if 'visual watermark' in p[0]), (frame, parts))
            self.assertTrue(all('30/30 frames' in p[2] for p in parts))

    @unittest.skipUnless(shutil.which('ffmpeg') and Path(e1.TESS).is_file(), 'local media tools required')
    def test_parallel_multipage_ocr_keeps_every_distinct_frame(self):
        from PIL import Image
        films = self.clip('Headline', seconds=40 / 30)
        folder = self.root / 'distinct-frames'
        folder.mkdir()
        for i in range(40):
            with Image.open(self.root / 'source.png') as image:
                image.putpixel((0, 0), (i, 0, 0))
                image.save(folder / f'{i}.png')
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-framerate', '30',
                        '-i', str(folder / '%d.png'), '-c:v', 'ffv1', str(self.base / 'fixture.mkv')],
                       check=True, capture_output=True, timeout=30)
        results, requests = self.scan(films)
        self.assertTrue(all(p[1] for parts in results for p in parts), results)
        self.assertTrue(all('40/40 frames' in p[2] for p in results[0]))
        self.assertEqual(len(requests), 40)
        self.assertEqual(sum(c['argv'][0] == e1.TESS for c in self.ctx.commands), 2)

    def test_watermark_context_controls_fail_closed_without_retry(self):
        judge = e1.VisualAudit.__new__(e1.VisualAudit)
        judge.ctx, judge.tmp = self.ctx, self.root
        judge.ready, judge.placement_ready, judge.detail = True, True, 'fixture'
        queries = {'watermark_content_0': {'text': 'No watermark', 'box': [10, 10, 100, 40]}}
        def ask(image, edits):
            return {'watermark': False, 'edits': dict.fromkeys(edits, True)}
        with patch.object(judge, 'ask', side_effect=ask) as provider:
            self.assertIsNone(judge.check(self.root / 'frame.png', queries))
            calls = provider.call_count
            self.assertIsNone(judge.check(self.root / 'frame.png', queries))
            self.assertEqual(provider.call_count, calls)
        self.assertFalse(judge.watermark_ready)

    @unittest.skipUnless(shutil.which('ffmpeg') and Path(e1.TESS).is_file(), 'local media tools required')
    def test_65_second_timeline_four_passes_reuse_only_identical_measurements(self):
        films = self.clip('Headline', seconds=65, size=(1920, 1080))
        self.ctx._e1_deadline = time.monotonic() + 900
        start = time.monotonic()
        results, requests = self.scan(films, repeats=4)
        self.assertTrue(all(p[1] for parts in results for p in parts), results)
        self.assertTrue(all('1950/1950 frames' in p[2] for parts in results for p in parts))
        self.assertLess(time.monotonic() - start, 900)
        ocr = [c for c in self.ctx.commands if c['argv'][0] == e1.TESS]
        self.assertLessEqual(len(ocr), 4, 'identical frames must reuse OCR across the four scans')
        self.assertLessEqual(len(requests), 4, 'identical pixels and queries must reuse vision')


if __name__ == '__main__':
    unittest.main()

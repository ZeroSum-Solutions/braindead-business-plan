"""D2 cut inventory regressions; local synthetic media, no verifier."""
import importlib.util
import json
import random
import shutil
import subprocess
import sys
import tempfile
import unittest
import wave
from array import array
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Ctx, Shared
from cut import render

spec = importlib.util.spec_from_file_location("d2_alignment_glyphs", ENGINE / "08-audit/checks/D2.py")
d2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d2)


@unittest.skipUnless(shutil.which("ffmpeg"), "ffmpeg required")
class D2SourceAlignment(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        shared = Shared(self.root, "d2-source-glyphs")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D2")

    def media(self, path, levels):
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                        "-s", "108x192", "-r", "30", "-i", "pipe:0", "-c:v", "ffv1", str(path)],
                       input=b"".join(bytes([v]) * (108 * 192 * 3) for v in levels), check=True, capture_output=True)

    def parts(self, splice):
        source, final = self.root / "source.mkv", self.root / "render.mkv"
        levels = [80 + 2 * (i % 2) + 3 * (i >= 45) + 60 * (i >= 120) for i in range(180)]
        self.media(source, levels)
        kept = levels[:30] + (levels[45:75] if splice else levels[30:60]) + levels[120:180]
        self.media(final, kept)
        (self.root / "manifest.json").write_text(json.dumps({"inputs": [
            {"role": "source-footage", "path": "source.mkv", "sha256": self.ctx.sha(source)},
        ]}))
        edl = {"cuts": [{"out_t": 2}], "segments": [
            {"src_in": 0, "src_out": 2, "out_in": 0, "out_out": 2, "zoom": 1},
            {"src_in": 4, "src_out": 6, "out_in": 2, "out_out": 4, "zoom": 1},
        ]}
        return d2.cut_detect_parts(self.ctx, "v1", final, edl, dur=4, silence=(True, [(1.9, 2.1)]))

    def test_unlisted_below_threshold_splice_during_speech_fails(self):
        parts = self.parts(splice=True)
        self.assertFalse(all(p[1] for p in parts), parts)
        self.assertTrue(any("source" in p[0] and not p[1] for p in parts), parts)

    def test_complete_source_correspondence_and_silent_cut_pass(self):
        parts = self.parts(splice=False)
        self.assertTrue(all(p[1] for p in parts), parts)

    def test_missing_source_fails_closed(self):
        self.parts(splice=False)
        (self.root / "source.mkv").unlink()
        parts = d2.cut_detect_parts(self.ctx, "v1", self.root / "render.mkv", {"cuts": [{"out_t": 2}]},
                                    dur=4, silence=(True, [(1.9, 2.1)]))
        self.assertFalse(all(p[1] for p in parts), parts)

    def test_compressed_source_with_the_daily_scrim_still_aligns(self):
        import numpy as np
        self.parts(splice=False)
        edl = {"schema": "edl-v1", "duration": 4, "cuts": [{"out_t": 2}], "segments": [
            {"src_in": 0, "src_out": 2, "out_in": 0, "out_out": 2, "zoom": 1},
            {"src_in": 4, "src_out": 6, "out_in": 2, "out_out": 4, "zoom": 1},
        ]}
        footage = self.root / "footage.mp4"
        render.assemble_video(edl, self.root / "source.mkv", footage)
        decoded = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(footage), "-vf",
                                  "scale=108:192,format=rgb24", "-f", "rawvideo", "pipe:1"], check=True, capture_output=True)
        frames = np.frombuffer(decoded.stdout, np.uint8).reshape(-1, 192, 108, 3)
        # Composite the CSS gradient independently, then introduce an H.264 encode.
        alpha = np.interp((np.arange(192) + .5) / 192, [0, .22, .30, .48, .52, .72, 1],
                          [.58, .62, .84, .90, .975, .975, .90])[:, None, None]
        pixels = np.rint(frames * (1 - alpha) + 5 * alpha).astype(np.uint8).tobytes()
        final = self.root / "render.mkv"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                        "-s", "108x192", "-r", "30", "-i", "pipe:0", "-c:v", "libx264", "-pix_fmt", "yuv420p", str(final)],
                       input=pixels, check=True, capture_output=True)
        parts = d2.source_parts(self.ctx, "v1", final, edl, 4, (True, [(1.9, 2.1)]))
        self.assertTrue(all(p[1] for p in parts), parts)

    def overlay(self, picture_change):
        base = Image.new("RGB", (540, 960), (30, 30, 30))
        shown = base.copy()
        if picture_change:
            ImageDraw.Draw(shown).rectangle((40, 202, 450, 270), fill=(75, 75, 75))
        font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 70)
        ImageDraw.Draw(shown).text((40, 190), "REAL TITLE", font=font, fill="white")
        frames = [base, shown]
        for i, frame in enumerate(frames, 1):
            frame.convert("L").save(self.root / f"frame-{i:04d}.png")
        # Use actual FFmpeg YUV, as jumps() does.
        c = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                            "-s", "540x960", "-i", "pipe:0", "-vf", "scale=108:192,format=yuv444p",
                            "-f", "rawvideo", "pipe:1"], input=b"".join(f.tobytes() for f in frames),
                           check=True, capture_output=True)
        (self.root / "small.yuv").write_bytes(c.stdout)
        ocr = {1: [], 2: [{"text": "REAL", "conf": "99", "left": "40", "top": "202", "width": "182", "height": "70"},
                         {"text": "TITLE", "conf": "99", "left": "230", "top": "202", "width": "220", "height": "70"}]}
        return d2.overlay_only((.5, .5, .5), {"real", "title"}, self.root, [0, 1], ocr)

    def test_picture_change_between_caption_glyphs_is_not_overlay_only(self):
        self.assertFalse(self.overlay(picture_change=True))

    def test_unchanged_picture_with_appearing_caption_is_overlay_only(self):
        self.assertTrue(self.overlay(picture_change=False))

    def caption_source_parts(self, change):
        self.parts(splice=False)
        levels = [80 + 2 * (i % 2) + 3 * (i >= 45) + 60 * (i >= 120) for i in range(180)]
        kept = levels[:60] + levels[120:180]
        font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 14)
        frames = []
        for i, level in enumerate(kept):
            frame = Image.new("RGB", (108, 192), (level,) * 3)
            if 30 <= i < 60:
                draw = ImageDraw.Draw(frame)
                if change:
                    draw.rectangle((8, 42, 89, 55), fill=(level + 45,) * 3)
                draw.text((8, 38), "REAL TITLE", font=font, fill="white")
            frames.append(frame.tobytes())
        final = self.root / "render.mkv"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                        "-s", "108x192", "-r", "30", "-i", "pipe:0", "-c:v", "ffv1", str(final)],
                       input=b"".join(frames), check=True, capture_output=True)
        (self.root / "blocks.json").write_text(json.dumps({"blocks": [
            {"block": "hook-title", "start_s": 1, "end_s": 2, "vars": {"title": "REAL TITLE"}},
        ]}))
        edl = {"cuts": [{"out_t": 2}], "segments": [
            {"src_in": 0, "src_out": 2, "out_in": 0, "out_out": 2, "zoom": 1},
            {"src_in": 4, "src_out": 6, "out_in": 2, "out_out": 4, "zoom": 1},
        ]}
        return d2.source_parts(self.ctx, "v1", final, edl, 4, (True, [(1.9, 2.1)]))

    def test_source_alignment_accepts_timed_overlay_ink(self):
        parts = self.caption_source_parts(change=False)
        self.assertTrue(all(p[1] for p in parts), parts)

    def test_source_alignment_retains_picture_between_caption_glyphs(self):
        parts = self.caption_source_parts(change=True)
        self.assertFalse(parts[0][1], parts)

    def audio_part(self, splice):
        rng = random.Random(91)
        samples = array("h", (rng.randint(-4000, 4000) for _ in range(96000)))
        for a, b in [(0, 1600), (30400, 33600), (62400, 65600), (94400, 96000)]:
            samples[a:b] = array("h", [0]) * (b - a)
        kept = samples[:32000] + samples[64000:96000]
        if splice:
            kept[16000:32000] = samples[24000:40000]
        kept = array("h", (2 * v for v in kept))
        source, final = self.root / "source.wav", self.root / "render.wav"
        for path, values in [(source, samples), (final, kept)]:
            with wave.open(str(path), "wb") as wav:
                wav.setparams((1, 2, 16000, 0, "NONE", "not compressed"))
                wav.writeframes(values.tobytes())
        segments = [{"src_in": 0, "src_out": 2, "out_in": 0, "out_out": 2},
                    {"src_in": 4, "src_out": 6, "out_in": 2, "out_out": 4}]
        return d2.source_audio_part(self.ctx, "v1", source, final, segments, 4, self.root)

    def test_audio_only_splice_cannot_hide_behind_unchanged_picture(self):
        part = self.audio_part(splice=True)
        self.assertFalse(part[1], part)
        self.assertIn("unaligned windows", part[2])

    def test_source_audio_alignment_allows_normalization_gain(self):
        part = self.audio_part(splice=False)
        self.assertTrue(part[1], part)

    def test_literal_quotes_in_large_source_ocr_batch_are_not_csv_quotes(self):
        from unittest.mock import patch
        from verify.ctx import Cmd
        real_sh = self.ctx.sh

        def sh(argv, **kwargs):
            c = real_sh(argv, **kwargs)
            if argv[0] == "tesseract":
                header, rows = c.stdout.split("\n", 1)
                quote = '5\t1\t1\t1\t1\t1\t0\t0\t1\t1\t0\t"\n'
                noise = "5\t1\t1\t1\t1\t1\t0\t0\t1\t1\t0\tnoise\n" * 6000
                output = header + "\n" + quote + noise + rows
                return Cmd(argv, c.rc, output, c.secs, stdout=output)
            return c

        with patch.object(self.ctx, "sh", side_effect=sh):
            parts = self.caption_source_parts(False)
        self.assertTrue(all(p[1] for p in parts), parts)

    def test_literal_quotes_in_large_jump_ocr_batch_are_not_csv_quotes(self):
        from unittest.mock import patch
        from verify.ctx import Cmd
        self.caption_source_parts(False)
        (self.root / "edl.json").write_text(json.dumps({"cuts": [{"out_t": 2}]}))
        real_sh = self.ctx.sh

        def sh(argv, **kwargs):
            c = real_sh(argv, **kwargs)
            if argv[0] == "tesseract":
                header, rows = c.stdout.split("\n", 1)
                quote = '5\t1\t1\t1\t1\t1\t0\t0\t1\t1\t0\t"\n'
                noise = "5\t1\t1\t1\t1\t1\t0\t0\t1\t1\t0\tnoise\n" * 6000
                output = header + "\n" + quote + noise + rows
                return Cmd(argv, c.rc, output, c.secs, stdout=output)
            return c

        with patch.object(self.ctx, "sh", side_effect=sh):
            measured = d2.jumps(self.ctx, self.root / "render.mkv")
        self.assertTrue(measured[0], measured)
        self.assertEqual([round(t, 2) for t, _ in measured[2]], [2.0])

    def test_ocr_parser_preserves_literal_quotes_and_large_text_fields(self):
        from verify.ctx import Cmd
        header = "level\tpage_num\tblock_num\tpar_num\tline_num\tword_num\tleft\ttop\twidth\theight\tconf\ttext\n"
        text = '"' + "x" * 150000
        output = header + "5\t1\t1\t1\t1\t1\t0\t0\t1\t1\t99\t" + text + "\n"
        pages = d2.ocr_pages(Cmd([], 0, output, 0, stdout=output), 1)
        self.assertEqual(pages[1][0]["text"], text)

    def test_failed_malformed_or_incomplete_ocr_never_clears_candidates(self):
        from verify.ctx import Cmd
        header = "level\tpage_num\tblock_num\tpar_num\tline_num\tword_num\tleft\ttop\twidth\theight\tconf\ttext\n"
        row = "5\t1\t1\t1\t1\t1\t0\t0\t1\t1\t99\tTITLE\n"
        for output, rc, count, truncated in [
            (header + row, 1, 1, False), (header + row, 0, 1, True),
            (header + row, 0, 2, False), (header, 0, 1, False),
            ("bad header\n" + row, 0, 1, False),
            (header + row + "malformed\trow\n", 0, 1, False),
            (header + row.replace("5\t1", "5\tnan", 1), 0, 1, False),
            (header + row.replace("5\t1", "5\t0", 1), 0, 1, False),
        ]:
            with self.subTest(rc=rc, count=count, truncated=truncated):
                self.assertEqual(d2.ocr_pages(Cmd([], rc, output, 0, stdout=output, truncated=truncated), count), {})


if __name__ == "__main__":
    unittest.main()

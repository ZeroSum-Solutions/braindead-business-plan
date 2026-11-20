"""D1 timing and watermark regressions; fixtures and media stay in temporary directories."""
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from fractions import Fraction
from pathlib import Path
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("d1_sol", ENGINE / "08-audit/checks/D1.py")
d1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d1)


class D1SolFindings(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "d1-sol")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D1")

    def cadence(self, pts, base="1/1000", count=None):
        data = {"streams": [{"time_base": base, "nb_frames": str(len(pts) if count is None else count)}],
                "frames": [{"pts": p} for p in pts]}
        with patch.object(self.ctx, "sh", return_value=Cmd([], 0, json.dumps(data), 0)):
            return d1.cadence_part(self.ctx, "v1")

    def test_millisecond_time_base_accepts_quantized_30_fps(self):
        pts = [round(Fraction(i * 1000, 30)) for i in range(600)]
        self.assertEqual(set(b - a for a, b in zip(pts, pts[1:])), {33, 34})
        self.assertTrue(self.cadence(pts)[1])

    def test_fractional_start_phase_is_valid(self):
        pts = [round(Fraction((i + 1) * 1000, 30)) for i in range(600)]
        self.assertTrue(self.cadence(pts)[1])

    def test_quantization_tolerance_cannot_accumulate_drift(self):
        self.assertFalse(self.cadence([i * 33 for i in range(600)])[1])

    def test_equal_average_does_not_hide_a_bad_frame(self):
        pts = [round(Fraction(i * 1000, 30)) for i in range(600)]
        pts[135] += 2
        self.assertFalse(self.cadence(pts)[1])

    def test_duplicate_dropped_and_missing_frames_fail(self):
        for pts, count in (([0, 1, 1, 3], 4), ([0, 1, 3, 4], 4), ([0, 1, 2], 4)):
            with self.subTest(pts=pts):
                self.assertFalse(self.cadence(pts, "1/30", count)[1])

    def watermark(self, text="", marked=(), fail_ocr=None, extracted=600, decode_ok=True):
        read = set()
        marked = set(marked)
        probe = {"format": {"duration": "20"}, "streams": [{"codec_type": "video"}]}

        def sh(argv, **kw):
            if argv[0] == "ffprobe":
                return Cmd(argv, 0, json.dumps({"streams": [{"nb_read_frames": "600"}]}), 0)
            if argv[0] == "ffmpeg":
                target = str(argv[-1])
                if "%" in target:
                    start = int(argv[argv.index("-start_number") + 1]) if "-start_number" in argv else 1
                    for n in range(extracted):
                        Path(target % (n + start)).write_text(str(n))
                else:
                    t = float(argv[argv.index("-ss") + 1])
                    Path(target).write_text(str(round(t * 30)))
                return Cmd(argv, 0 if decode_ok else 1, "", 0)
            if argv[0] == d1.TESS:
                n = int(Path(argv[1]).read_text())
                read.add(n)
                return Cmd(argv, 1 if n == fail_ocr else 0, "CapCut" if n in marked else text, 0)
            self.fail(f"unexpected command {argv[0]}")

        with patch.object(d1.checklib, "probe", return_value=probe), patch.object(self.ctx, "sh", side_effect=sh):
            result = d1.watermark_part(self.ctx, "v1", self.root)
        return result, read

    def test_watermark_between_old_samples_fails(self):
        result, read = self.watermark(marked=range(123, 148))  # 4.1-4.9 s
        self.assertFalse(result[1], result)
        self.assertIn(135, read)

    def test_every_frame_including_endpoints_is_read(self):
        result, read = self.watermark(text="Made with care")
        self.assertTrue(result[1], result)
        self.assertEqual(read, set(range(600)))

    def test_single_final_frame_watermark_fails(self):
        result, read = self.watermark(marked=[599])
        self.assertFalse(result[1], result)
        self.assertIn(599, read)

    def test_failed_ocr_never_clears_video(self):
        result, _ = self.watermark(fail_ocr=135)
        self.assertFalse(result[1], result)

    def test_incomplete_or_failed_decode_never_clears_video(self):
        for extracted, ok in ((599, True), (600, False), (0, True)):
            with self.subTest(extracted=extracted, ok=ok), tempfile.TemporaryDirectory() as tmp:
                self.root = Path(tmp)
                self.assertFalse(self.watermark(extracted=extracted, decode_ok=ok)[0][1])

    def test_ordinary_caption_is_not_a_watermark_signature(self):
        for text in ("Made with care", "We splice clips together", "We use Canva to edit", "Remove the watermark"):
            with self.subTest(text=text):
                self.assertIsNone(d1.MARK.search(text))

    def test_known_watermark_signatures_still_match(self):
        for text in ("CapCut", "Made with CapCut", "Made with Canva", "Wondershare Filmora", "VEED.IO",
                     "Getty Images", "shutterstock.com", "TikTok\n@creator", "Made with Splice"):
            with self.subTest(text=text):
                self.assertIsNotNone(d1.MARK.search(text))

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
    def test_real_video_with_millisecond_time_base_passes_cadence(self):
        final = self.ctx.path(d1.daylib.rel("v1", "final-9x16.mp4"))
        final.parent.mkdir(parents=True)
        subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-f", "lavfi", "-i", "color=s=16x16:r=30:d=2",
                        "-c:v", "libx264", "-video_track_timescale", "1000", str(final)],
                       check=True, capture_output=True, timeout=30)
        result = d1.cadence_part(self.ctx, "v1")
        self.assertTrue(result[1], result)

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe") and Path(d1.TESS).is_file(),
                         "local media tools required")
    def test_real_inter_sample_watermark_is_decoded_and_recognized(self):
        from PIL import Image, ImageDraw, ImageFont
        font = "/System/Library/Fonts/Supplemental/Arial.ttf"
        if not Path(font).is_file():
            self.skipTest("Arial fixture font required")
        image = Image.new("RGB", (270, 480), "black")
        ImageDraw.Draw(image).text((50, 220), "CapCut", fill="white", font=ImageFont.truetype(font, 42))
        source = self.root / "watermark.png"
        image.save(source)
        final = self.ctx.path(d1.daylib.rel("v1", "final-9x16.mp4"))
        final.parent.mkdir(parents=True)
        subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-f", "lavfi", "-i", "color=s=270x480:r=30:d=20",
                        "-loop", "1", "-i", str(source), "-filter_complex",
                        "[0:v][1:v]overlay=enable='between(t,4.1,4.9)'", "-t", "20", "-c:v", "libx264",
                        "-preset", "ultrafast", "-crf", "18", str(final)],
                       check=True, capture_output=True, timeout=30)
        run_command = self.ctx.sh
        reads, recognized = set(), set()

        def sh(argv, **kw):
            if argv[0] == d1.TESS:
                png = Path(argv[1])
                if png.parent.name == "v1-frames":
                    reads.add(int(png.stem))
                # Keep the media path real; shortcut only the recognizer on black fixture frames.
                with Image.open(png) as frame:
                    blank = frame.getextrema() == (0, 0)
                if blank:
                    return Cmd(argv, 0, "", 0)
                result = run_command(argv, **kw)
                if d1.MARK.search(result.out):
                    recognized.add(int(png.stem))
                return result
            return run_command(argv, **kw)

        corners = {k: f"crop=135:80:{x}:{y}" for k, x, y in
                   (("tl", 0, 0), ("tr", 135, 0), ("bl", 0, 400), ("br", 135, 400))}
        with patch.object(self.ctx, "sh", side_effect=sh), patch.object(d1, "CORNERS", corners):
            result = d1.watermark_part(self.ctx, "v1", self.root)
        self.assertFalse(result[1], result)
        self.assertEqual(reads, set(range(600)))
        self.assertIn(135, recognized)


if __name__ == "__main__":
    unittest.main()

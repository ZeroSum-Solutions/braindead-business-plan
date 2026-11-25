"""Watermark attribution and caption-context controls; all generated files are temporary."""
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("d1_context", ENGINE / "08-audit/checks/D1.py")
d1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d1)


def tsv(*words):
    rows = ["level\tpage_num\tblock_num\tpar_num\tline_num\tword_num\tleft\ttop\twidth\theight\tconf\ttext",
            "1\t1\t0\t0\t0\t0\t0\t0\t2160\t3840\t-1\t"]
    for i, (text, x, y, width, height) in enumerate(words, 1):
        rows.append(f"5\t1\t{i}\t1\t1\t1\t{x}\t{y}\t{width}\t{height}\t96\t{text}")
    return "\n".join(rows) + "\n"


class D1WatermarkContext(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "d1-context")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D1")

    def evaluate(self, text, layout="", caption=None, corner="", tsv_ok=True, marked=(0, 1, 2)):
        if caption is not None:
            path = self.ctx.path(d1.daylib.rel("v1", "captions.vtt"))
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(caption)
        probe = {"format": {"duration": "20"}, "streams": [{"codec_type": "video"}]}

        def sh(argv, **kw):
            if argv[0] == "ffprobe":
                return Cmd(argv, 0, json.dumps({"streams": [{"nb_read_frames": "3"}]}), 0)
            if argv[0] == "ffmpeg":
                target = str(argv[-1])
                if "%" in target:
                    for i in range(3):
                        Path(target % i).write_text("")
                else:
                    Path(target).write_text("")
                return Cmd(argv, 0, "", 0)
            if argv[0] == d1.TESS:
                png = Path(argv[1])
                if "tsv" in argv:
                    return Cmd(argv, 0 if tsv_ok else 1, layout, 0)
                out = text if png.stem.isdigit() and int(png.stem) in marked else corner if not png.stem.isdigit() else ""
                return Cmd(argv, 0, out, 0)
            self.fail(f"unexpected command {argv[0]}")

        with patch.object(d1.checklib, "probe", return_value=probe), patch.object(self.ctx, "sh", side_effect=sh):
            return d1.watermark_part(self.ctx, "v1", self.root)

    def test_centered_attribution_with_trailing_templates_is_rejected(self):
        result = self.evaluate("Made with CapCut Templates", marked=(1,))
        self.assertFalse(result[1], result)
        self.assertIn("visual hits", result[2])

    def test_isolated_brand_in_timed_caption_band_is_content(self):
        result = self.evaluate("Canva", tsv(("Canva", 600, 2200, 360, 120)),
                               "WEBVTT\n\n00:00:00.000 --> 00:00:01.000\nCanva\n")
        self.assertTrue(result[1], result)

    def test_brand_without_timed_caption_evidence_still_fails(self):
        self.assertFalse(self.evaluate("Canva", tsv(("Canva", 600, 2200, 360, 120)))[1])

    def test_brand_outside_caption_band_is_not_exempted_by_cue(self):
        result = self.evaluate("Canva", tsv(("Canva", 600, 1800, 360, 120)),
                               "WEBVTT\n\n00:00:00.000 --> 00:00:01.000\nCanva\n")
        self.assertFalse(result[1], result)

    def test_duplicate_corner_overlay_is_not_hidden_by_caption(self):
        result = self.evaluate("Canva\nCanva", tsv(("Canva", 600, 2200, 360, 120), ("Canva", 20, 20, 200, 60)),
                               "WEBVTT\n\n00:00:00.000 --> 00:00:01.000\nCanva\n")
        self.assertFalse(result[1], result)

    def test_duplicate_overlay_inside_caption_band_still_fails(self):
        result = self.evaluate("Canva\nCanva", tsv(("Canva", 600, 2200, 360, 120), ("Canva", 700, 2350, 200, 60)),
                               "WEBVTT\n\n00:00:00.000 --> 00:00:01.000\nCanva\n")
        self.assertFalse(result[1], result)

    def test_wrong_caption_time_does_not_exempt_brand(self):
        result = self.evaluate("Canva", tsv(("Canva", 600, 2200, 360, 120)),
                               "WEBVTT\n\n00:00:02.000 --> 00:00:03.000\nCanva\n")
        self.assertFalse(result[1], result)

    def test_small_logo_in_caption_band_is_not_caption_text(self):
        result = self.evaluate("Canva", tsv(("Canva", 600, 2200, 150, 40)),
                               "WEBVTT\n\n00:00:00.000 --> 00:00:01.000\nCanva\n")
        self.assertFalse(result[1], result)

    def test_attribution_is_not_exempted_by_matching_caption(self):
        result = self.evaluate("Made with CapCut Templates", tsv(("Made with CapCut Templates", 300, 2200, 1200, 120)),
                               "WEBVTT\n\n00:00:00.000 --> 00:00:01.000\nMade with CapCut Templates\n")
        self.assertFalse(result[1], result)

    def test_corner_brand_still_fails(self):
        self.assertFalse(self.evaluate("", corner="Canva")[1])

    def test_failed_location_read_never_clears_brand(self):
        result = self.evaluate("Canva", tsv(("Canva", 600, 2200, 360, 120)),
                               "WEBVTT\n\n00:00:00.000 --> 00:00:01.000\nCanva\n", tsv_ok=False)
        self.assertFalse(result[1], result)

    def test_malformed_location_read_never_clears_brand(self):
        result = self.evaluate("Canva", "Canva", "WEBVTT\n\n00:00:00.000 --> 00:00:01.000\nCanva\n")
        self.assertFalse(result[1], result)

    def real_video(self, text, xy, font_size, caption=None):
        from PIL import Image, ImageDraw, ImageFont
        font = Path("/System/Library/Fonts/Supplemental/Arial.ttf")
        if not font.is_file():
            self.skipTest("Arial fixture font required")
        image = Image.new("RGB", (1080, 1920), "black")
        draw = ImageDraw.Draw(image)
        draw.text(xy, text, fill="white", font=ImageFont.truetype(str(font), font_size))
        source = self.root / "source.png"
        image.save(source)
        final = self.ctx.path(d1.daylib.rel("v1", "final-9x16.mp4"))
        final.parent.mkdir(parents=True)
        if caption:
            (final.parent / "captions.vtt").write_text("WEBVTT\n\n00:00:00.000 --> 00:00:01.200\n" + caption + "\n")
        subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-loop", "1", "-i", str(source),
                        "-r", "30", "-t", "1.2", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                        "-preset", "ultrafast", str(final)], check=True, capture_output=True, timeout=30)
        return d1.watermark_part(self.ctx, "v1", self.root)

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe") and Path(d1.TESS).is_file(),
                         "local media tools required")
    def test_real_centered_attribution_with_suffix_fails(self):
        result = self.real_video("Made with CapCut Templates", (100, 930), 62)
        self.assertFalse(result[1], result)
        self.assertIn("visual hits ['frame", result[2])
        self.assertIn("failed reads []", result[2])

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe") and Path(d1.TESS).is_file(),
                         "local media tools required")
    def test_real_isolated_canva_caption_passes(self):
        result = self.real_video("Canva", (300, 1100), 90, caption="Canva")
        self.assertTrue(result[1], result)


if __name__ == "__main__":
    unittest.main()

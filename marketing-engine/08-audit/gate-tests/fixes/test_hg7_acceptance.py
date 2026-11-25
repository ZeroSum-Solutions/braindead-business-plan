"""HG7 regressions: displayed text, complete frame coverage and isolated controls."""
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from PIL import Image, ImageDraw, ImageFont

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
sys.path.insert(0, str(ENGINE / "06-templates/motion/_tools"))
from cut import common
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("hg7_acceptance", ENGINE / "08-audit/checks/HG7.py")
hg7 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg7)


class HG7TextTests(unittest.TestCase):
    def test_currency_prefixes_billing_periods_and_spoken_amounts_are_prices(self):
        for text in ("USD 29", "EUR 29", "GBP29", "29 per month", "29 a month", "29 monthly",
                     "twenty-nine dollars", "twenty nine dollars", "one hundred and fifty dollars",
                     "twenty-nine per month", "$29", "$29permonth", "$29monthly", "29 USD", "29/mo", "29/year", "29 per seat"):
            with self.subTest(text=text):
                self.assertIsNotNone(hg7.PRICE.search(text))

    def test_counts_dates_and_unpriced_periods_are_not_prices(self):
        for text in ("29 tasks", "Day twenty-nine", "2027-01-14", "per month", "monthly report",
                     "dollars saved", "someone per month", "29 years of experience"):
            with self.subTest(text=text):
                self.assertIsNone(hg7.PRICE.search(text))

    def test_cue_identifiers_and_metadata_are_not_displayed(self):
        text = ("\ufeffWEBVTT Fieldwork Studio\r\n\r\n"
                "NOTE Fieldwork Studio\r\nUSD 29\r\n\r\n"
                "STYLE\r\n::cue { color: red; }\r\n\r\n"
                "REGION\r\nid:Fieldwork Studio\r\n\r\n"
                "Fieldwork Studio\r\n00:00.000 --> 00:01.000 align:start\r\n"
                "<v Fieldwork Studio><b>Clean</b> &amp; safe\r\n")
        self.assertEqual(hg7.vtt_text(text), "Clean & safe")

    def test_numeric_and_keyword_payloads_are_displayed(self):
        text = "WEBVTT\n\n29/mo\n00:00.000 --> 00:01.000\n29\nNOTE USD 29\n"
        self.assertEqual(hg7.vtt_text(text), "29 NOTE USD 29")
        self.assertIsNotNone(hg7.PRICE.search(hg7.vtt_text(text)))

    def test_a_name_split_between_cues_is_still_scanned(self):
        text = "WEBVTT\n\n00:00.000 --> 00:01.000\nFieldwork\n\n00:01.000 --> 00:02.000\nStudio\n"
        self.assertTrue(hg7.name_in(hg7.vtt_text(text), ["Fieldwork Studio"]))

    def test_header_metadata_does_not_hide_payloads(self):
        text = "WEBVTT\nX-TIMESTAMP-MAP=LOCAL:00:00:00.000,MPEGTS:0\n\n00:00.000 --> 00:01.000\nUSD 29\n"
        self.assertEqual(hg7.vtt_text(text), "USD 29")

    def test_malformed_cues_cannot_silently_disappear(self):
        for text in ("USD 29", "WEBVTT\n\nidentifier\nUSD 29\n"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                hg7.vtt_text(text)


class HG7RenderTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.shared = Shared(self.root, "hg7-test")
        self.addCleanup(self.shared.close)
        self.ctx = Ctx(self.shared, "HG7")

    def write(self, rel, text):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        return path

    def test_thirteen_frame_price_is_not_lost_between_one_second_samples(self):
        video = self.root / "brief-price.mp4"
        image = Image.new("RGB", (640, 360), "black")
        ImageDraw.Draw(image).text((30, 130), "USD 29", fill="white", font=ImageFont.truetype(hg7.FONT, 64))
        image.save(self.root / "price.png")
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "lavfi", "-i", "color=s=640x360:r=30:d=2",
                        "-i", str(self.root / "price.png"), "-filter_complex", "[0:v][1:v]overlay=enable='lt(n,13)'",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", str(video)], check=True, capture_output=True)
        frames_dir = self.root / "frames"
        frames_dir.mkdir()
        frames, complete = hg7.video_frames(self.ctx, video, frames_dir)
        self.assertTrue(complete)
        self.assertEqual(len(frames), 60)
        visible = []
        for index, frame in enumerate(frames):
            with Image.open(frame) as image:
                if image.getextrema()[1] > 128:
                    visible.append(index)
        self.assertEqual(visible, list(range(13)))
        read = self.ctx.sh([hg7.TESS, str(frames[0]), "-", "--psm", "11"], cache=False)
        self.assertTrue(read.ok)
        self.assertIsNotNone(hg7.PRICE.search(read.out))

    def test_undecodable_video_cannot_claim_complete_coverage(self):
        video = self.write("invalid.mp4", "invalid video")
        frames_dir = self.root / "frames"
        frames_dir.mkdir()
        frames, complete = hg7.video_frames(self.ctx, video, frames_dir)
        self.assertFalse(complete)
        self.assertEqual(frames, [])

    def test_approved_real_name_does_not_fail_the_planted_control_or_invoke_a_shebang(self):
        self.write("05-brand/brand.json", json.dumps({"name": "Approved Product", "product_name": "Approved Product",
                                                    "name_candidates": ["Old Candidate"], "name_approved": True, "price_approved": False}))
        self.write("05-brand/claims.md", (ENGINE / "05-brand/claims.md").read_text())
        pack = "07-outputs/acceptance-01/day01/v1"
        for name in ("caption-ig.txt", "caption-tiktok.txt", "cut-sheet.md", "post-checklist.md"):
            self.write(f"{pack}/{name}", "Approved Product")
        self.write(f"{pack}/captions.vtt", "WEBVTT\n\n00:00.000 --> 00:01.000\nApproved Product\n")
        self.write(f"{pack}/inputs.json", json.dumps({"hook": "Approved Product", "script": {"lines": []}}))
        self.write(f"{pack}/rights.json", '{"internal_rehearsal": true}')
        self.write(f"{pack}/redactions.json", '{"unmasked_hits": 0, "frames": 8}')
        image = Image.new("RGB", (1080, 1920), "black")
        ImageDraw.Draw(image).text((30, 200), "Approved Product", fill="white", font=ImageFont.truetype(hg7.FONT, 64))
        image.save(self.root / "source.png")
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-loop", "1", "-framerate", "1", "-i", str(self.root / "source.png"),
                        "-t", "8", "-c:v", "libx264", "-pix_fmt", "yuv420p", str(self.root / pack / "final-9x16.mp4")],
                       check=True, capture_output=True)
        script = self.write("06-templates/motion/_tools/mb", "#!/missing/package-resolver\nprint('lint-copy: PASS')\n")
        script.chmod(0o755)
        # Whisper is outside these regressions; the transcript part must remain a failure.
        with patch.object(common, "whisper_model", side_effect=RuntimeError("no test model")), \
                patch.object(hg7.checklib, "pytest_part", return_value=("QC suite not run", False, "fixture")):
            result = hg7.run(self.ctx)
        for phrase in ("planted QC test run here", "motion block defaults"):
            with self.subTest(part=phrase):
                part = next(p for p in result["parts"] if phrase in p["name"])
                self.assertTrue(part["ok"], part["detail"])
        self.assertFalse(result["passed"])


if __name__ == "__main__":
    unittest.main()

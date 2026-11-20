"""HG7 scans the selected run and distinguishes prices from time and effort."""
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from cut import common
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("hg7_selected_run_and_prices", ENGINE / "08-audit/checks/HG7.py")
hg7 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg7)


class SelectedRunAndPriceTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.shared = Shared(self.root, "hg7-regression", acceptance="selected-run")
        self.addCleanup(self.shared.close)
        self.ctx = Ctx(self.shared, "HG7")
        self.brand = {"name_candidates": ["Nova"], "name_approved": False, "price_approved": False}
        self.write("05-brand/brand.json", json.dumps(self.brand))
        self.media = ("day01/v1/final-9x16.mp4", "product/film-16x9.mp4", "stills/card.png", "day01/v1/cover.png")
        for run in ("acceptance-01", "selected-run"):
            for media in self.media:
                self.write(f"07-outputs/{run}/{media}", "Clean content.")
            self.write(f"07-outputs/{run}/day01/v1/captions.vtt", "WEBVTT\n\n00:00.000 --> 00:01.000\nClean caption\n")
        self.speech = {}

    def write(self, rel, text):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        return path

    def parts(self):
        extracted = {}

        def frames(ctx, video, directory):
            images = []
            for i in range(20):
                image = directory / f"f{i:08d}.png"
                image.write_text(video.read_text())
                images.append(image)
            return images, True

        def sh(argv, **kw):
            if argv[0] == hg7.TESS:
                return Cmd(argv, 0, Path(argv[1]).read_text(), 0)
            if argv[0] == "ffprobe":
                return Cmd(argv, 0, '{"streams": [{"index": 1}]}', 0)
            if argv[0] == "ffmpeg" and str(argv[-1]).endswith(".wav"):
                source = Path(argv[argv.index("-i") + 1])
                extracted[str(argv[-1])] = self.speech.get(source, "Clean speech.")
                Path(argv[-1]).write_bytes(b"audio fixture")
                return Cmd(argv, 0, "", 0)
            if "-otxt" in argv:
                stem = Path(argv[argv.index("-of") + 1])
                stem.with_suffix(".txt").write_text(extracted[argv[argv.index("-f") + 1]])
                return Cmd(argv, 0, "", 0)
            return Cmd(argv, 1, "unrelated sink not exercised", 0)

        with patch.object(self.ctx, "sh", side_effect=sh), \
                patch.object(common, "whisper_model", return_value=self.root / "model.bin"), \
                patch.object(hg7, "video_frames", side_effect=frames), \
                patch.object(hg7.checklib, "pytest_part", return_value=("QC fixture", False, "not exercised")):
            result = hg7.run(self.ctx)
        return [next(p for p in result["parts"] if p["name"].startswith(prefix))
                for prefix in ("no withheld name", "own OCR", "own transcript")]

    def test_selected_run_names_in_videos_stills_and_covers_fail_ocr(self):
        for media in self.media:
            with self.subTest(media=media):
                path = self.write(f"07-outputs/selected-run/{media}", "We call it Nova.")
                part = self.parts()[1]
                self.assertFalse(part["ok"], part["detail"])
                self.assertIn(f"selected-run/{media}", part["detail"])
                path.write_text("Clean content.")

    def test_selected_run_spoken_names_fail_transcript_scan(self):
        for media in self.media[:2]:
            with self.subTest(media=media):
                self.speech = {self.ctx.O / media: "We call it Nova."}
                part = self.parts()[2]
                self.assertFalse(part["ok"], part["detail"])
                self.assertIn(f"selected-run/{media}", part["detail"])

    def test_old_run_cannot_supply_media_evidence(self):
        for media in self.media:
            path = self.write(f"07-outputs/acceptance-01/{media}", "Nova costs USD 29.")
            self.speech[path] = "Nova costs USD 29."
        for part in self.parts():
            self.assertTrue(part["ok"], part["detail"])

    def test_nonmonetary_costs_pass_all_text_sinks(self):
        for text in ("This step costs one minute", "It costs twenty nine minutes.", "Cost: twenty-nine seconds",
                     "It costs one hundred and fifty seconds.", "Cost: 29.99 minutes", "It costs 1,000 clicks."):
            with self.subTest(text=text):
                self.set_text(text)
                for part in self.parts():
                    self.assertTrue(part["ok"], part["detail"])

    def test_colloquial_currencies_and_suffixes_fail_all_text_sinks(self):
        for text in ("Twenty nine bucks a month", "Only 29$ a month", "29.99 $", "twenty-nine quid",
                     "Only 29€ a month", "Only 29£ a month", "It costs one minute and 29 bucks."):
            with self.subTest(text=text):
                self.set_text(text)
                for part in self.parts():
                    self.assertFalse(part["ok"], part["detail"])

    def test_yen_prices_fail_all_text_sinks(self):
        for text in ("¥2900", "2900¥", "￥2900", "JPY 2900", "2900 yen", "twenty-nine yen"):
            with self.subTest(text=text):
                self.set_text(text)
                for part in self.parts():
                    self.assertFalse(part["ok"], part["detail"])

    def test_standalone_throughput_passes_all_text_sinks(self):
        for text in ("Thirty per hour.", "30/hour", "Five per day.", "Five daily.",
                     "Twenty-nine per week.", "Thirty hourly.", "(Thirty per hour.)"):
            with self.subTest(text=text):
                self.set_text(text)
                for part in self.parts():
                    self.assertTrue(part["ok"], part["detail"])

    def test_hourly_rates_with_monetary_context_fail_all_text_sinks(self):
        for text in ("Costs thirty per hour.", "Thirty per hour fee.", "Only thirty per hour.",
                     "Pay 30/hour.", "It's thirty per hour.", "¥2900 per hour."):
            with self.subTest(text=text):
                self.set_text(text)
                for part in self.parts():
                    self.assertFalse(part["ok"], part["detail"])

    def test_rendered_yen_is_caught_and_throughput_is_clean(self):
        from PIL import Image, ImageDraw, ImageFont

        images = []
        for label, text in (("yen", "¥2900"), ("throughput", "Thirty per hour.")):
            path = self.root / f"{label}.png"
            image = Image.new("RGB", (1080, 400), "black")
            ImageDraw.Draw(image).text((30, 150), text, fill="white", font=ImageFont.truetype(hg7.FONT, 64))
            image.save(path)
            images.append((label, path))
        got = hg7.ocr_images(hg7.BoundedCtx(self.ctx, seconds=30), images, {})
        self.assertTrue(all(ok for _, ok, _ in got))
        self.assertRegex(got[0][2], r"[¥￥]\s*2,?900")
        self.assertRegex(got[1][2], r"(?i)thirty\s+per\s+hour")
        self.assertEqual([label for label, _, text in got if hg7.PRICE.search(text)], ["yen"])

    def test_prices_still_require_approval_and_billing_rates_stay_blocked(self):
        for text in ("Cost: twenty-nine", "It costs 29.99", "Costs five per day", "Costs one per minute",
                     "This step costs one minute and USD 29."):
            with self.subTest(text=text):
                self.assertIsNotNone(hg7.PRICE.search(text))
        self.brand["price_approved"] = True
        self.write("05-brand/brand.json", json.dumps(self.brand))
        self.set_text("Twenty nine bucks a month; only 29$ a month.")
        for part in self.parts():
            self.assertTrue(part["ok"], part["detail"])

    def set_text(self, text):
        self.write("07-outputs/selected-run/day01/v1/caption-ig.txt", text)
        path = self.write("07-outputs/selected-run/product/film-16x9.mp4", text)
        self.speech = {path: text}


if __name__ == "__main__":
    unittest.main()

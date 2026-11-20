"""HG7 blocks labelled prices and requires evidence for speech-free audio."""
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

spec = importlib.util.spec_from_file_location("hg7_labels_and_speech", ENGINE / "08-audit/checks/HG7.py")
hg7 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg7)


class LabelAndSpeechTests(unittest.TestCase):
    def part(self, prefix, *, price_approved=False, frame="Clean frame", text="", report='{"transcription": []}', failure=None):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)

            def write(rel, text):
                p = root / rel
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(text)
                return p

            write("05-brand/brand.json", json.dumps(dict(name_candidates=["Nova"], name_approved=False,
                                                        price_approved=price_approved)))
            pack = "07-outputs/acceptance-01/day01/v1"
            write(f"{pack}/captions.vtt", "WEBVTT\n\n00:00.000 --> 00:01.000\nClean caption\n")
            write(f"{pack}/final-9x16.mp4", "fixture")
            write("07-outputs/acceptance-01/product/film-16x9.mp4", "fixture")

            def sh(argv, **kw):
                if argv[0] == "ffprobe":
                    return Cmd(argv, 0, '{"streams": [{"index": 1}]}', 0)
                if argv[0] == "ffmpeg" and str(argv[-1]).endswith(".wav"):
                    if failure == "decode":
                        return Cmd(argv, 1, "decode failed", 0)
                    Path(argv[-1]).write_bytes(b"fixture")
                    return Cmd(argv, 0, "", 0)
                if "-otxt" in argv:
                    stem = Path(argv[argv.index("-of") + 1])
                    if failure != "missing text":
                        stem.with_suffix(".txt").write_text(text)
                    if "-oj" in argv and report is not None:
                        stem.with_suffix(".json").write_text(report)
                    return Cmd(argv, 1 if failure == "whisper" else 0, "", 0,
                               timed_out=failure == "timeout", truncated=failure == "truncated")
                return Cmd(argv, 1, "unrelated sink not exercised", 0)

            shared = Shared(root, "hg7-labels-and-speech")
            try:
                ctx = Ctx(shared, "HG7")
                with patch.object(ctx, "sh", side_effect=sh), \
                        patch.object(common, "whisper_model", return_value=root / "model.bin"), \
                        patch.object(hg7, "video_frames", return_value=([], True)), \
                        patch.object(hg7, "ocr_images", side_effect=lambda ctx, imgs, cache: [("product frame", True, frame)] * 20), \
                        patch.object(hg7.checklib, "pytest_part", return_value=("QC fixture", False, "not exercised")):
                    result = hg7.run(ctx)
                return next(p for p in result["parts"] if p["name"].startswith(prefix))
            finally:
                shared.close()

    def test_labelled_amounts_are_prices_without_currency_or_period(self):
        for text in ("Price: 29", "PRICE = 29.99", "Price 29", "Price: twenty-nine", "Cost: 29", "Fee: 29",
                     "Price is 29", "Pricing starts at 29", "Price:\n29"):
            with self.subTest(text=text):
                self.assertIsNotNone(hg7.PRICE.search(text))

    def test_product_frame_labelled_price_requires_price_approval(self):
        self.assertTrue(self.part("own OCR", frame="Clean frame")["ok"])
        self.assertFalse(self.part("own OCR", frame="Price: 29")["ok"])
        self.assertTrue(self.part("own OCR", frame="Price: 29", price_approved=True)["ok"])

    def test_verified_empty_transcription_passes_audio_scan(self):
        part = self.part("own transcript")
        self.assertTrue(part["ok"], part["detail"])

    def test_empty_transcript_without_valid_no_speech_report_fails(self):
        for report in (None, "", "{}", "[]", '{"transcription": null}', '{"transcription": false}',
                       '{"transcription": [{"text": "Nova costs 29 dollars"}]}'):
            with self.subTest(report=report):
                self.assertFalse(self.part("own transcript", report=report)["ok"])

    def test_failed_or_missing_transcription_cannot_use_no_speech_report(self):
        for failure in ("decode", "whisper", "timeout", "truncated", "missing text"):
            with self.subTest(failure=failure):
                self.assertFalse(self.part("own transcript", failure=failure)["ok"])

    def test_spoken_labelled_price_still_fails(self):
        self.assertFalse(self.part("own transcript", text="Price: 29")["ok"])


if __name__ == "__main__":
    unittest.main()

"""HG7 gate regressions for spoken leaks, name boundaries and nonmonetary rates."""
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

spec = importlib.util.spec_from_file_location("hg7_sol_findings", ENGINE / "08-audit/checks/HG7.py")
hg7 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg7)


class TextTests(unittest.TestCase):
    def test_normalization_does_not_find_names_inside_ordinary_words(self):
        for text, name in (("We finished the renovation", "Nova"), ("An admirable result", "Mira"),
                           ("The fieldwork studiox opened", "Fieldwork Studio"), ("We know a thing", "WAT")):
            with self.subTest(text=text, name=name):
                self.assertFalse(hg7.name_in(text, [name]))

    def test_name_boundaries_still_allow_separators_and_split_cues(self):
        for text in ("Try Nova!", "Try N.O.V.A!", "Try N o v a!", "Try NOVA's features"):
            with self.subTest(text=text):
                self.assertTrue(hg7.name_in(text, ["Nova"]))
        for text in ("Try FieldworkStudio!", "Try Fieldwork-Studio!", "Try Fieldwork\nStudio!"):
            with self.subTest(text=text):
                self.assertTrue(hg7.name_in(text, ["Fieldwork Studio"]))

    def test_throughput_and_frequency_are_not_prices(self):
        for text in ("We ship five per day", "We ship 29 per month", "We finish twenty-nine per week",
                     "We publish 29 monthly", "We process 29/hour", "We complete five daily",
                     "Our throughput is five per day", "We ship only five per day",
                     "We ship from five per day to ten per day"):
            with self.subTest(text=text):
                self.assertIsNone(hg7.PRICE.search(text))

    def test_rates_with_billing_context_and_price_labels_are_still_prices(self):
        for text in ("Costs five per day", "Pay twenty-nine per month", "Plans start at 29 per month",
                     "A 29 per month subscription", "Only five daily", "29/mo", "29 per seat",
                     "twenty-nine per month", "29 monthly", "We ship five per day for USD 29"):
            with self.subTest(text=text):
                self.assertIsNotNone(hg7.PRICE.search(text))

    def test_embedded_offers_and_parenthesized_labels_remain_prices(self):
        for text in ("It's 29 a month.", "Get started for 29 a month.", "Subscribe for five per day.",
                     "Yours for twenty-nine per month.", "(29/mo)"):
            with self.subTest(text=text):
                self.assertIsNotNone(hg7.PRICE.search(text))


class AudioTests(unittest.TestCase):
    def audio_part(self, product_tracks, failure=None, name_approved=False, price_approved=False):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)

            def write(rel, text):
                path = root / rel
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text)
                return path

            write("05-brand/brand.json", json.dumps({"name_candidates": ["Nova"], "name_approved": name_approved,
                                                    "price_approved": price_approved}))
            pack = "07-outputs/acceptance-01/day01/v1"
            for name in ("caption-ig.txt", "caption-tiktok.txt", "cut-sheet.md", "post-checklist.md"):
                write(f"{pack}/{name}", "We finished the build.")
            write(f"{pack}/captions.vtt", "WEBVTT\n\n00:00.000 --> 00:01.000\nWe finished the build.\n")
            daily = write(f"{pack}/final-9x16.mp4", "fixture")
            product = write("07-outputs/acceptance-01/product/film-16x9.mp4", "fixture")
            tracks = {daily: ["We finished the build."], product: product_tracks}
            extracted = {}

            def sh(argv, **kwargs):
                if argv[0] == "ffprobe":
                    source = Path(argv[-1])
                    if failure == "probe" and source == product:
                        return Cmd(argv, 1, "probe failed", 0)
                    return Cmd(argv, 0, json.dumps({"streams": [{"index": i + 1} for i in range(len(tracks[source]))]}), 0)
                if argv[0] == "ffmpeg" and str(argv[-1]).endswith(".wav"):
                    source = Path(argv[argv.index("-i") + 1])
                    if failure == "decode" and source == product:
                        return Cmd(argv, 1, "decode failed", 0)
                    index = int(argv[argv.index("-map") + 1].split(":")[-1]) - 1 if "-map" in argv else 0
                    wav = Path(argv[-1])
                    wav.write_bytes(b"fixture")
                    extracted[str(wav)] = (source, tracks[source][index])
                    return Cmd(argv, 0, "", 0)
                if "-otxt" in argv:
                    source, text = extracted[argv[argv.index("-f") + 1]]
                    if failure == "whisper" and source == product:
                        return Cmd(argv, 1, "transcription failed", 0)
                    if not (failure == "missing" and source == product):
                        Path(argv[argv.index("-of") + 1] + ".txt").write_text(text)
                    return Cmd(argv, 0, "", 0)
                return Cmd(argv, 1, "unrelated sink not exercised", 0)

            shared = Shared(root, "hg7-audio-test")
            try:
                ctx = Ctx(shared, "HG7")
                with patch.object(ctx, "sh", side_effect=sh), \
                        patch.object(common, "whisper_model", return_value=root / "model.bin"), \
                        patch.object(hg7, "video_frames", return_value=([], False)), \
                        patch.object(hg7.checklib, "pytest_part", return_value=("QC fixture", False, "not exercised")):
                    result = hg7.run(ctx)
                return next(p for p in result["parts"] if p["name"].startswith("own transcript"))
            finally:
                shared.close()

    def test_spoken_name_or_price_in_product_film_fails(self):
        for text in ("We built Nova.", "It costs twenty-nine dollars."):
            with self.subTest(text=text):
                part = self.audio_part([text])
                self.assertFalse(part["ok"], part["detail"])
                self.assertIn("product/film-16x9.mp4", part["detail"])

    def test_alternate_audio_track_cannot_hide_a_spoken_name(self):
        part = self.audio_part(["We finished the build.", "We call it Nova."])
        self.assertFalse(part["ok"], part["detail"])

    def test_product_audio_failures_cannot_pass(self):
        for failure in ("probe", "decode", "whisper", "missing"):
            with self.subTest(failure=failure):
                part = self.audio_part(["We finished the build."], failure=failure)
                self.assertFalse(part["ok"], part["detail"])

    def test_empty_transcripts_and_missing_audio_cannot_pass(self):
        for tracks in ([""], []):
            with self.subTest(tracks=tracks):
                part = self.audio_part(tracks)
                self.assertFalse(part["ok"], part["detail"])

    def test_clean_product_audio_passes_the_audio_part(self):
        part = self.audio_part(["We finished the renovation. We ship five per day."])
        self.assertTrue(part["ok"], part["detail"])

    def test_approving_one_flag_does_not_approve_the_other(self):
        for text, name_ok, price_ok in (("We call it Nova.", False, True), ("It costs USD 29.", True, False)):
            with self.subTest(text=text):
                part = self.audio_part([text], name_approved=name_ok, price_approved=price_ok)
                self.assertFalse(part["ok"], part["detail"])
        part = self.audio_part(["Nova costs USD 29."], name_approved=True, price_approved=True)
        self.assertTrue(part["ok"], part["detail"])


if __name__ == "__main__":
    unittest.main()

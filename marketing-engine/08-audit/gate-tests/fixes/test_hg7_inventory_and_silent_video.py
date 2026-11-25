"""HG7 scans embedded subscription labels, recursive media and existing audio streams."""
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

spec = importlib.util.spec_from_file_location("hg7_inventory_and_silent_video", ENGINE / "08-audit/checks/HG7.py")
hg7 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg7)


class InventoryAndSilentVideoTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.shared = Shared(self.root, "hg7-inventory", acceptance="selected-run")
        self.addCleanup(self.shared.close)
        self.ctx = Ctx(self.shared, "HG7")
        self.write("05-brand/brand.json", json.dumps(dict(name_candidates=["Nova"], name_approved=False,
                                                         price_approved=False)))
        self.pack = "07-outputs/selected-run/day01/v1"
        self.write(f"{self.pack}/captions.vtt", "WEBVTT\n\n00:00.000 --> 00:01.000\nClean caption\n")
        self.daily = self.write(f"{self.pack}/final-9x16.mp4", "Clean frame")
        self.product = self.write("07-outputs/selected-run/product/film-16x9.mp4", "Clean frame")
        self.write("07-outputs/selected-run/stills/card.png", "Clean still")
        self.write(f"{self.pack}/cover.png", "Clean cover")
        self.tracks, self.probes, self.ocr_failures = {}, {}, set()
        self.model_missing = False
        self.decoded, self.transcribed = [], []

    def write(self, rel, text):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
        return p

    def parts(self):
        extracted = {}

        def frames(ctx, video, directory):
            self.decoded.append(video)
            images = []
            for i in range(20):
                p = directory / f"f{i:08d}.png"
                p.write_text(video.read_text())
                images.append(p)
            return images, True

        def sh(argv, **kw):
            if argv[0] == hg7.TESS:
                p = Path(argv[1])
                return Cmd(argv, 1 if p in self.ocr_failures else 0, p.read_text(), 0)
            if argv[0] == "ffprobe":
                source = Path(argv[-1])
                if source in self.probes:
                    return self.probes[source]
                tracks = self.tracks.get(source, ["Clean speech"])
                return Cmd(argv, 0, json.dumps({"streams": [{"index": i + 1} for i in range(len(tracks))]}), 0)
            if argv[0] == "ffmpeg" and str(argv[-1]).endswith(".wav"):
                source = Path(argv[argv.index("-i") + 1])
                index = int(argv[argv.index("-map") + 1].split(":")[-1]) - 1
                extracted[str(argv[-1])] = source, self.tracks.get(source, ["Clean speech"])[index]
                Path(argv[-1]).write_bytes(b"audio fixture")
                return Cmd(argv, 0, "", 0)
            if "-otxt" in argv:
                source, text = extracted[argv[argv.index("-f") + 1]]
                self.transcribed.append(source)
                stem = Path(argv[argv.index("-of") + 1])
                stem.with_suffix(".txt").write_text(text)
                stem.with_suffix(".json").write_text('{"transcription": []}')
                return Cmd(argv, 0, "", 0)
            return Cmd(argv, 1, "unrelated sink not exercised", 0)

        model_args = {"side_effect": RuntimeError("no test model")} if self.model_missing else {"return_value": self.root / "model.bin"}
        with patch.object(self.ctx, "sh", side_effect=sh), \
                patch.object(common, "whisper_model", **model_args), \
                patch.object(hg7, "video_frames", side_effect=frames), \
                patch.object(hg7.checklib, "pytest_part", return_value=("QC fixture", False, "not exercised")):
            result = hg7.run(self.ctx)
        return [next(p for p in result["parts"] if p["name"].startswith(prefix))
                for prefix in ("no withheld name", "own OCR", "own transcript")]

    def test_embedded_subscription_labels_fail_text_ocr_and_speech(self):
        for label in ("Starter 29/mo", "Starter: twenty nine per month", "Pro 49 per seat",
                      "Choose the Basic plan: twenty-nine a month today"):
            with self.subTest(label=label):
                self.write(f"{self.pack}/caption-ig.txt", f"Welcome. {label}. Join today.")
                self.product.write_text(f"Welcome. {label}. Join today.")
                self.tracks[self.product] = [f"Welcome. {label}. Join today."]
                for part in self.parts():
                    self.assertFalse(part["ok"], part["detail"])

    def test_recursive_stills_cannot_hide_names_or_prices(self):
        for suffix in (".jpg", ".jpeg", ".JPG", ".JPEG", ".png", ".PNG"):
            for text in ("Nova", "Starter 29/mo"):
                with self.subTest(suffix=suffix, text=text):
                    asset = self.write(f"07-outputs/selected-run/product/nested/card{suffix}", text)
                    part = self.parts()[1]
                    self.assertFalse(part["ok"], part["detail"])
                    self.assertIn(asset.name, part["detail"])
                    asset.unlink()

    def test_recursive_still_ocr_failures_fail_closed(self):
        asset = self.write("07-outputs/selected-run/product/nested/card.jpeg", "Clean still")
        self.ocr_failures.add(asset)
        part = self.parts()[1]
        self.assertFalse(part["ok"], part["detail"])
        self.assertIn(asset.name, part["detail"])

    def test_mov_frames_and_each_audio_track_are_scanned(self):
        for suffix in (".mov", ".MOV", ".webm", ".m4v", ".mkv", ".avi"):
            with self.subTest(suffix=suffix):
                asset = self.write(f"07-outputs/selected-run/product/nested/bonus{suffix}", "Nova")
                self.tracks[asset] = ["Clean speech", "Starter: twenty nine per month"]
                ocr, speech = self.parts()[1:]
                self.assertFalse(ocr["ok"], ocr["detail"])
                self.assertFalse(speech["ok"], speech["detail"])
                self.assertIn(asset, self.decoded)
                self.assertIn(asset, self.transcribed)
                asset.unlink()

    def test_clean_recursive_media_passes_the_scans(self):
        for asset in ("nested/card.JPEG", "nested/clip.MOV", "nested/voice.wav"):
            self.write(f"07-outputs/selected-run/product/{asset}", "Clean content")
        for part in self.parts():
            self.assertTrue(part["ok"], part["detail"])

    def test_standalone_audio_cannot_hide_spoken_prices(self):
        asset = self.write("07-outputs/selected-run/product/nested/voice.WAV", "audio fixture")
        self.tracks[asset] = ["Starter 29/mo"]
        part = self.parts()[2]
        self.assertFalse(part["ok"], part["detail"])
        self.assertIn(asset.name, part["detail"])

    def test_filenames_and_other_seeded_folders_cannot_hide_shipped_media(self):
        for name in ("proxy-offer.MOV", "original-excerpts-offer.MOV", "seeded/card.jpeg"):
            with self.subTest(name=name):
                asset = self.write(f"07-outputs/selected-run/product/{name}", "Nova")
                part = self.parts()[1]
                self.assertFalse(part["ok"], part["detail"])
                self.assertIn(asset.name, part["detail"])
                asset.unlink()

    def test_audio_free_b_roll_needs_no_transcript(self):
        self.tracks[self.product] = []
        part = self.parts()[2]
        self.assertTrue(part["ok"], part["detail"])
        self.assertEqual(self.transcribed, [self.daily])

    def test_all_audio_free_videos_need_no_model(self):
        self.tracks = {self.daily: [], self.product: []}
        self.model_missing = True
        part = self.parts()[2]
        self.assertTrue(part["ok"], part["detail"])
        self.assertEqual(self.transcribed, [])

    def test_existing_audio_still_requires_a_model(self):
        self.tracks[self.product] = []
        self.model_missing = True
        part = self.parts()[2]
        self.assertFalse(part["ok"], part["detail"])

    def test_failed_or_malformed_audio_probe_is_not_silence(self):
        cases = [(1, '{"streams": []}', {}), (0, '{"streams": []}', {"timed_out": True}),
                 (0, '{"streams": []}', {"truncated": True}), (0, "invalid JSON", {}),
                 (0, "{}", {}), (0, '{"streams": null}', {}), (0, '{"streams": {}}', {}),
                 (0, '{"streams": [null]}', {}), (0, '{"streams": [{"index": true}]}', {}),
                 (0, '{"streams": [{"index": -1}]}', {})]
        for rc, output, flags in cases:
            with self.subTest(rc=rc, output=output, flags=flags):
                self.probes[self.product] = Cmd([], rc, output, 0, **flags)
                part = self.parts()[2]
                self.assertFalse(part["ok"], part["detail"])

    def test_silent_extra_video_does_not_hide_a_spoken_leak(self):
        asset = self.write("07-outputs/selected-run/product/nested/bonus.MOV", "Clean frame")
        self.tracks[asset] = []
        self.tracks[self.product] = ["Clean speech", "We call it Nova"]
        part = self.parts()[2]
        self.assertFalse(part["ok"], part["detail"])
        self.assertIn(self.product.name, part["detail"])


if __name__ == "__main__":
    unittest.main()

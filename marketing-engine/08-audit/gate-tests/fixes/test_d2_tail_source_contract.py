"""D2 audio gate regressions; synthetic renders only, no verifier."""
import importlib.util
import json
import shutil
import sys
import tempfile
import unittest
import wave
from array import array
from pathlib import Path
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("d2_tail_source", ENGINE / "08-audit/checks/D2.py")
d2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d2)


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local audio tools required")
class D2AudioContract(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.shared = Shared(self.root, "d2-audio-contract")
        self.addCleanup(self.shared.close)
        self.ctx = Ctx(self.shared, "D2")

    def parts(self, tail, before=-65, after=-65, marked=True):
        final = self.root / d2.daylib.rel("v1", "final-9x16.mp4")
        final.parent.mkdir(parents=True, exist_ok=True)
        voice = array("h", [4000, -4000]) * 8000
        samples = voice + array("h", [0]) * 3200 + voice + array("h", [0]) * round(tail * 16000)
        with wave.open(str(final), "wb") as wav:
            wav.setparams((1, 2, 16000, 0, "NONE", "not compressed"))
            wav.writeframes(samples.tobytes())
        # Forge a short declared hold even when the rendered tail is long.
        (final.parent / "edl.json").write_text(json.dumps({
            "last_word_e": 2.2 + tail - .1,
            "cuts": [{"out_t": 1.1, "in_silence": marked,
                      "level_before_db": before, "level_after_db": after}],
        }))
        # Picture, transcription and QC are independent gates, outside these audio regressions.
        with patch.object(d2, "jumps", return_value=(True, 0, [(1.1, 10)])), \
             patch.object(d2, "cut_detect_parts", return_value=[("picture cuts", True, "")]), \
             patch.object(d2, "visible_part", return_value=("picture rhythm", True, "")), \
             patch.object(d2, "repeat_part", return_value=("speech uniqueness", True, "")), \
             patch.object(d2.daylib, "qc_part", return_value=("QC record", True, "")):
            return d2.version_parts(self.ctx, "v1")

    def test_forged_last_word_cannot_hide_eight_second_silent_tail(self):
        parts = self.parts(8)
        declared = next(p for p in parts if "probed duration minus edl" in p[0])
        self.assertTrue(declared[1], declared)
        self.assertFalse(self.ctx.all_of(parts)["passed"], parts)

    def test_end_hold_limit_is_measured_from_audio(self):
        for tail, allowed in [(0, True), (1.5, True), (2, True), (2.001, False)]:
            with self.subTest(tail=tail):
                parts = self.parts(tail)
                self.assertEqual(self.ctx.all_of(parts)["passed"], allowed, parts)

    def test_source_silence_matches_editor_inclusive_limit(self):
        for before, after, marked, allowed in [
            (-55, -55, True, True), (-48, -48, True, True),
            (-47.9, -65, True, False), (-65, -47.9, True, False),
            (-65, -65, False, False),
        ]:
            with self.subTest(before=before, after=after, marked=marked):
                parts = self.parts(1.5, before, after, marked)
                self.assertEqual(self.ctx.all_of(parts)["passed"], allowed, parts)

    def test_failed_silence_decode_cannot_pass(self):
        detect = d2.det

        def failed(ctx, final, filt, rx):
            return (False, []) if filt.startswith("silencedetect=") else detect(ctx, final, filt, rx)

        with patch.object(d2, "det", side_effect=failed):
            parts = self.parts(1.5)
        self.assertFalse(self.ctx.all_of(parts)["passed"], parts)


if __name__ == "__main__":
    unittest.main()

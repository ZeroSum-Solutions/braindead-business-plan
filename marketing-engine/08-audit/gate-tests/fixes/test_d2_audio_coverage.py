"""D2 decoded audio coverage regressions; temp media only, no verifier."""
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
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("d2_audio_coverage", ENGINE / "08-audit/checks/D2.py")
d2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d2)


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local audio tools required")
class D2AudioCoverage(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        shared = Shared(self.root, "d2-audio-coverage")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D2")

    def parts(self, audio_end=2.3, duration=20, silent_tail=0, offset=0, audio=True):
        final = self.root / d2.daylib.rel("v1", "final-9x16.mp4")
        final.parent.mkdir(parents=True, exist_ok=True)
        argv = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i",
                f"color=c=gray:s=16x16:r=5:d={duration}"]
        if audio:
            voice_end = audio_end - offset - silent_tail
            expr = f"if(between(t,1,1.2)+gte(t,{voice_end}),0,0.25*sin(2*PI*440*t))"
            argv += ["-itsoffset", str(offset), "-f", "lavfi", "-i",
                     f"aevalsrc='{expr}':s=16000:d={audio_end - offset}"]
        argv += ["-map", "0:v"] + (["-map", "1:a", "-c:a", "pcm_s16le"] if audio else [])
        subprocess.run([*argv, "-c:v", "mpeg4", "-f", "mov", str(final)], check=True, capture_output=True)
        (final.parent / "edl.json").write_text(json.dumps({
            "last_word_e": duration - .1,
            "cuts": [{"out_t": 1.1 + offset, "in_silence": True,
                      "level_before_db": -65, "level_after_db": -65}],
        }))
        detect = d2.det

        def audio_detect(ctx, f, filt, rx):
            return detect(ctx, f, filt, rx) if filt.startswith("silencedetect=") else (True, [])

        with patch.object(d2, "det", side_effect=audio_detect), \
             patch.object(d2, "jumps", return_value=(True, 0, [(1.1 + offset, 10)])), \
             patch.object(d2, "cut_detect_parts", return_value=[("picture cuts", True, "")]), \
             patch.object(d2, "visible_part", return_value=("picture rhythm", True, "")), \
             patch.object(d2, "repeat_part", return_value=("speech uniqueness", True, "")), \
             patch.object(d2.daylib, "qc_part", return_value=("QC record", True, "")):
            return d2.version_parts(self.ctx, "v1")

    def test_short_audio_cannot_hide_uncovered_tail_with_forged_edl(self):
        parts = self.parts()
        declared = next(p for p in parts if "probed duration minus edl" in p[0])
        measured = next(p for p in parts if "final voiced endpoint measured" in p[0])
        self.assertTrue(declared[1], declared)
        self.assertFalse(measured[1], measured)
        self.assertIn("endpoint 2.300 s", measured[2])
        self.assertIn("hold 17.700 s", measured[2])
        self.assertFalse(self.ctx.all_of(parts)["passed"], parts)

    def test_uncovered_end_hold_keeps_two_second_limit(self):
        for duration, allowed in [(2.4, True), (4.4, True), (4.6, False)]:
            with self.subTest(duration=duration):
                parts = self.parts(audio_end=2.4, duration=duration)
                self.assertEqual(self.ctx.all_of(parts)["passed"], allowed, parts)

    def test_decoded_and_uncovered_trailing_silence_are_merged(self):
        parts = self.parts(audio_end=2.5, duration=4.4, silent_tail=.3)
        measured = next(p for p in parts if "final voiced endpoint measured" in p[0])
        self.assertFalse(measured[1], measured)
        self.assertIn("endpoint 2.200 s", measured[2])

    def test_declared_stream_duration_cannot_replace_decoded_coverage(self):
        probe = {"format": {"duration": "20"}, "streams": [
            {"codec_type": "video", "duration": "20"},
            {"codec_type": "audio", "duration": "20"},
        ]}
        with patch.object(d2.checklib, "probe", return_value=probe):
            parts = self.parts()
        measured = next(p for p in parts if "final voiced endpoint measured" in p[0])
        self.assertFalse(measured[1], measured)
        self.assertIn("endpoint 2.300 s", measured[2])

    def test_uncovered_leading_time_counts_as_dead_air(self):
        parts = self.parts(audio_end=4.4, duration=4.4, offset=.8)
        dead_air = next(p for p in parts if "no silence over 0.6 s" in p[0])
        self.assertFalse(dead_air[1], dead_air)
        self.assertIn("0.80 s", dead_air[2])

    def test_missing_audio_fails_closed(self):
        parts = self.parts(audio=False)
        self.assertFalse(self.ctx.all_of(parts)["passed"], parts)
        measured = next(p for p in parts if "final voiced endpoint measured" in p[0])
        self.assertFalse(measured[1], measured)


class AudioCoverageIntervals(unittest.TestCase):
    def test_missing_inner_coverage_merges_with_detected_silence(self):
        lines = [
            "[ashowinfo] pts_time:0 rate:16000 nb_samples:16000",
            "silence_start: 0.9", "silence_end: 1.0",
            "[ashowinfo] pts_time:1.8 rate:16000 nb_samples:19200",
        ]
        with patch.object(d2, "det", return_value=(True, lines)):
            self.assertEqual(d2.audio_silences(None, "unused", 3), (True, [(.9, 1.8)]))

    def test_unclosed_silence_merges_with_uncovered_video_tail(self):
        lines = ["[ashowinfo] pts_time:0 rate:16000 nb_samples:36800", "silence_start: 1.9"]
        with patch.object(d2, "det", return_value=(True, lines)):
            self.assertEqual(d2.audio_silences(None, "unused", 20), (True, [(1.9, 20)]))

    def test_failed_or_missing_decoded_coverage_cannot_pass(self):
        for ok, lines in [(False, ["[ashowinfo] pts_time:0 rate:16000 nb_samples:36800"]),
                          (True, []), (True, ["[ashowinfo] pts_time:NOPTS rate:16000 nb_samples:1024"])]:
            with self.subTest(ok=ok, lines=lines), patch.object(d2, "det", return_value=(ok, lines)):
                self.assertFalse(d2.audio_silences(None, "unused", 20)[0])


if __name__ == "__main__":
    unittest.main()

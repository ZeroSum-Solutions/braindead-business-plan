"""D2 cut regressions with lossless synthetic media; never run the verifier."""
import importlib.util
import json
import math
import shutil
import subprocess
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

spec = importlib.util.spec_from_file_location("d2_colour_silence", ENGINE / "08-audit/checks/D2.py")
d2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d2)


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local media tools required")
class D2ColourSilence(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        shared = Shared(self.root, "d2-colour-silence")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D2")

    def render(self, scenes, samples, frames_per_scene=30):
        video, audio = self.root / "picture.mkv", self.root / "audio.wav"
        n = 108 * 192
        frames = b"".join(b"".join(bytes([c]) * n for c in yuv) * frames_per_scene for yuv in scenes)
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "yuv444p",
                        "-s", "108x192", "-r", "30", "-i", "pipe:0", "-c:v", "ffv1", str(video)],
                       input=frames, check=True, capture_output=True)
        with wave.open(str(audio), "wb") as wav:
            wav.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
            wav.writeframes(samples.tobytes())
        final = self.root / d2.daylib.rel("v1", "final-9x16.mp4")
        final.parent.mkdir(parents=True)
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(video), "-i", str(audio),
                        "-c:v", "copy", "-c:a", "pcm_s16le", "-f", "matroska", str(final)],
                       check=True, capture_output=True)
        return final

    def tone(self, duration, db):
        amplitude = round(32767 * 10 ** (db / 20))
        return array("h", [amplitude, -amplitude]) * round(duration * 24000)

    def version_parts(self, final, cut):
        (final.parent / "edl.json").write_text(json.dumps({
            "cuts": [{"out_t": cut, "in_silence": True, "level_before_db": -55, "level_after_db": -55}],
            "last_word_e": 3.8,
        }))
        with patch.object(d2, "visible_part", return_value=("rhythm", True, "")), \
             patch.object(d2, "repeat_part", return_value=("speech", True, "")), \
             patch.object(d2.daylib, "qc_part", return_value=("QC", True, "")):
            return d2.version_parts(self.ctx, "v1")

    def test_unlisted_chroma_cut_during_speech_cannot_pass(self):
        samples = self.tone(4, -20)
        samples[round(1.9 * 48000):round(2.1 * 48000)] = self.tone(.2, -65)
        final = self.render([(100, 64, 192), (100, 192, 64), (180, 192, 64), (180, 192, 64)], samples)
        measured = d2.jumps(self.ctx, final)
        self.assertEqual([round(t, 3) for t, _ in measured[2]], [1.0, 2.0])
        parts = d2.cut_detect_parts(self.ctx, "v1", final, {"cuts": [{"out_t": 2}]}, measured, 4)
        self.assertFalse(parts[0][1], parts)
        self.assertFalse(parts[1][1], parts)

    def test_overlay_mask_cannot_hide_chroma_change_outside_text(self):
        n = 108 * 192
        first = bytes([100]) * n + bytes([64]) * n + bytes([192]) * n
        second = bytes([100]) * n + bytes([192]) * n + bytes([64]) * n
        # Both files let the regression reach the mask before and after the format fix.
        (self.root / "small.gray").write_bytes(first[:n] + second[:n])
        (self.root / "small.yuv").write_bytes(first + second)
        ocr = {1: [{"text": "TITLE", "conf": "99", "left": "50", "top": "50", "width": "100", "height": "30"}], 2: []}
        self.assertFalse(d2.overlay_only((.5, .5, .5), {"title"}, self.root, [0, 1], ocr))

    def test_chroma_motion_does_not_raise_luminance_cut_threshold(self):
        scenes = [(100 if i < 60 else 102, 64 + i % 2, 128) for i in range(120)]
        final = self.render(scenes, self.tone(4, -65), frames_per_scene=1)
        measured = d2.jumps(self.ctx, final, overlays=False)
        self.assertTrue(measured[0], measured)
        self.assertEqual([round(t, 3) for t, _ in measured[2]], [2.0])

    def test_missing_audio_cannot_prove_cut_silence(self):
        final = self.render([(60, 128, 128)] * 2 + [(160, 128, 128)] * 2, self.tone(4, -65))
        parts = d2.cut_detect_parts(self.ctx, "v1", self.root / "picture.mkv", {"cuts": [{"out_t": 2}]}, dur=4)
        self.assertFalse(parts[1][1], parts)
        with patch.object(d2, "audio_silences", return_value=(False, [(0, 4)])):
            parts = d2.cut_detect_parts(self.ctx, "v1", final, {"cuts": [{"out_t": 2}]}, dur=4)
        self.assertFalse(parts[1][1], parts)

    def test_ten_ms_burst_at_cut_fails_even_when_window_mean_is_quiet(self):
        samples = self.tone(4, -10)
        samples[round(1.9 * 48000):round(2.1 * 48000)] = self.tone(.2, -80)
        samples[round(1.995 * 48000):round(2.005 * 48000)] = self.tone(.01, -40)
        final = self.render([(60, 128, 128)] * 2 + [(160, 128, 128)] * 2, samples)
        self.assertLess(d2.level_at(self.ctx, final, 2), -45)
        ok, intervals = d2.audio_silences(self.ctx, final, 4)
        self.assertTrue(ok)
        self.assertFalse(any(a <= 2 < b for a, b in intervals), intervals)
        parts = d2.cut_detect_parts(self.ctx, "v1", final, {"cuts": [{"out_t": 2}]}, dur=4)
        for part in (parts[1], self.version_parts(final, 2)[0]):
            with self.subTest(part=part[0]):
                self.assertFalse(part[1], part)

    def test_minus_49_db_pause_passes_with_loud_file_mean(self):
        samples = self.tone(4, -20)
        samples[round(1.9 * 48000):round(2.1 * 48000)] = self.tone(.2, -49)
        final = self.render([(60, 128, 128)] * 2 + [(160, 128, 128)] * 2, samples)
        rms = math.sqrt(sum(x * x for x in samples) / len(samples)) / 32768
        self.assertAlmostEqual(20 * math.log10(rms), -20.22, delta=.1)
        self.assertTrue(self.version_parts(final, 2)[0][1])

    def test_cut_at_silence_end_is_not_silent(self):
        samples = self.tone(4, -20)
        samples[round(1.8 * 48000):2 * 48000] = self.tone(.2, -80)
        final = self.render([(60, 128, 128)] * 2 + [(160, 128, 128)] * 2, samples)
        parts = d2.cut_detect_parts(self.ctx, "v1", final, {"cuts": [{"out_t": 2}]}, dur=4)
        self.assertFalse(parts[1][1], parts)

    def test_fifty_ms_silence_does_not_require_an_eighty_ms_quiet_window(self):
        samples = self.tone(4, -20)
        samples[round(1.975 * 48000):round(2.025 * 48000)] = self.tone(.05, -65)
        final = self.render([(60, 128, 128)] * 2 + [(160, 128, 128)] * 2, samples)
        parts = d2.cut_detect_parts(self.ctx, "v1", final, {"cuts": [{"out_t": 2}]}, dur=4)
        self.assertTrue(parts[1][1], parts)
        self.assertTrue(self.version_parts(final, 2)[0][1])


if __name__ == "__main__":
    unittest.main()

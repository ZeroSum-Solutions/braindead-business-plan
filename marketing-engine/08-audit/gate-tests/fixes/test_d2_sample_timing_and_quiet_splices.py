"""D2 sample-clock and source-boundary regressions; temporary media, no verifier."""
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
from cut import common, render
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("d2_sample_splices", ENGINE / "08-audit/checks/D2.py")
d2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d2)


class D2SampleClock(unittest.TestCase):
    def measure(self, lines, duration):
        with patch.object(d2, "det", return_value=(True, lines)):
            return d2.audio_silences(None, "unused", duration)

    def test_contiguous_samples_ignore_rounded_decimal_timestamps(self):
        lines = ["[ashowinfo] pts:50176 pts_time:1.04533 rate:48000 nb_samples:1024",
                 "[ashowinfo] pts:51200 pts_time:1.066667 rate:48000 nb_samples:1024"]
        measured = self.measure(lines, 52224 / 48000)
        self.assertTrue(measured[0])
        self.assertFalse(d2.silence_part("cut", [32 / 30], measured)[1], measured)
        self.assertEqual(measured[1], [(0, 50176 / 48000)])

    def test_actual_sample_gap_is_preserved_and_merged_with_silence(self):
        lines = ["[ashowinfo] pts:0 pts_time:0 rate:48000 nb_samples:48000",
                 "silence_start: 0.9", "silence_end: 1",
                 "[ashowinfo] pts:86400 pts_time:1.8 rate:48000 nb_samples:57600"]
        self.assertEqual(self.measure(lines, 3), (True, [(.9, 1.8)]))

    def test_unclosed_silence_merges_with_actual_uncovered_tail(self):
        lines = ["[ashowinfo] pts:0 pts_time:0 rate:16000 nb_samples:36800", "silence_start: 1.9"]
        self.assertEqual(self.measure(lines, 20), (True, [(1.9, 20)]))

    def test_missing_sample_timestamp_fails_closed(self):
        for pts in ("", "pts:NOPTS "):
            with self.subTest(pts=pts):
                self.assertEqual(self.measure([f"[ashowinfo] {pts}pts_time:0 rate:48000 nb_samples:48000"], 1),
                                 (False, []))


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local media tools required")
class D2QuietSplices(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        shared = Shared(self.root, "d2-sample-splices")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D2")

    def ffmpeg(self, *args, data=None):
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *map(str, args)],
                       input=data, capture_output=True, check=True)

    def test_continuous_aac_has_no_silence_at_frame_32(self):
        audio = self.root / "continuous.m4a"
        self.ffmpeg("-f", "lavfi", "-i", "sine=frequency=440:sample_rate=48000:duration=4",
                    "-c:a", "aac", "-b:a", "192k", audio)
        measured = d2.audio_silences(self.ctx, audio, 4)
        self.assertEqual(measured, (True, []))
        self.assertFalse(d2.silence_part("cut", [32 / 30], measured)[1])

    def fixture(self, *, silent=True, mutated=False, declared=2):
        levels = [60 + (i % 40) * 3 for i in range(120)]
        original = levels[:60] + [40] * 60 + levels[60:]
        source, picture = self.root / "source.mkv", self.root / "picture.mkv"
        for path, frames in ((source, original), (picture, levels)):
            frames = list(frames)
            if mutated and path == picture:
                frames[30] += 2
            self.ffmpeg("-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "108x192", "-r", "30", "-i", "pipe:0",
                        "-c:v", "ffv1", path, data=b"".join(bytes([x]) * (108 * 192 * 3) for x in frames))
        muxed = self.root / "muxed.mkv"
        args = ["-i", source, "-f", "lavfi", "-i", "sine=frequency=440:sample_rate=16000:duration=6"]
        if silent:
            args += ["-af", "volume=0:enable='between(t,1.9,2.1)+between(t,3.9,4.1)'"]
        self.ffmpeg(*args, "-c:v", "copy", "-c:a", "pcm_s16le", muxed)
        muxed.replace(source)
        edl = {"last_word_e": 3.9, "cuts": [{"out_t": declared, "in_silence": True,
                "level_before_db": -55, "level_after_db": -55}], "segments": [
            {"src_in": 0, "src_out": 2, "out_in": 0, "out_out": 2},
            {"src_in": 4, "src_out": 6, "out_in": 2, "out_out": 4},
        ]}
        audio = render.assemble_audio(edl, source, self.root / "assembled.wav")
        final = self.root / d2.daylib.rel("v1", "final-9x16.mp4")
        final.parent.mkdir(parents=True)
        self.ffmpeg("-i", picture, "-i", audio, "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "pcm_s16le", "-f", "matroska", final)
        (final.parent / "manifest.json").write_text(json.dumps({"inputs": [
            {"role": "source-footage", "path": str(source), "sha256": self.ctx.sha(source)},
        ]}))
        (final.parent / "edl.json").write_text(json.dumps(edl))
        return final, edl

    def test_verified_silent_splice_passes_below_motion_threshold(self):
        final, edl = self.fixture()
        measured = d2.jumps(self.ctx, final)
        self.assertEqual(measured[1], (3, 0, 0))
        self.assertFalse(any(abs(t - 2) <= d2.TOL for t, _ in measured[2]))
        parts = d2.cut_detect_parts(self.ctx, "v1", final, edl, measured, 4)
        self.assertTrue(all(p[1] for p in parts), parts)

    def test_verified_below_threshold_splice_during_speech_still_fails(self):
        final, edl = self.fixture(silent=False)
        parts = d2.cut_detect_parts(self.ctx, "v1", final, edl, dur=4)
        self.assertFalse(parts[1][1], parts)
        self.assertFalse(all(p[1] for p in parts))

    def test_unverified_below_threshold_splice_still_fails(self):
        final, edl = self.fixture(mutated=True)
        parts = d2.cut_detect_parts(self.ctx, "v1", final, edl, dur=4)
        self.assertFalse(parts[0][1], parts)
        self.assertTrue(any("every rendered frame" in p[0] and not p[1] for p in parts), parts)

    def test_silence_uses_exact_source_boundary_instead_of_nearby_edl_time(self):
        final, edl = self.fixture(declared=2.03)
        parts = d2.cut_detect_parts(self.ctx, "v1", final, edl, dur=4, silence=(True, [(2.02, 2.08)]))
        self.assertTrue(parts[0][1], parts)
        self.assertFalse(parts[1][1], parts)

    def test_repeat_sink_uses_verified_spans_and_rejects_duplicate_takes(self):
        final, _ = self.fixture(declared=2.03)
        real_sh = self.ctx.sh
        for repeated in (False, True):
            spans = []

            def sh(argv, **kwargs):
                if argv[0] == "whisper-cli":
                    stem = Path(argv[argv.index("-of") + 1])
                    text = "first original phrase" if repeated or stem.name == "span-0" else "another different statement"
                    stem.with_suffix(".txt").write_text(text)
                    return Cmd(argv, 0, "", 0)
                if argv[0] == "ffmpeg" and Path(argv[-1]).name.startswith("span-") and "-ss" in argv:
                    spans.append((float(argv[argv.index("-ss") + 1]), float(argv[argv.index("-t") + 1])))
                return real_sh(argv, **kwargs)

            with self.subTest(repeated=repeated), patch.object(common, "whisper_model", return_value=self.root / "model"), \
                 patch.object(self.ctx, "sh", side_effect=sh):
                parts = d2.version_parts(self.ctx, "v1")
                repeat = next(p for p in parts if "no repeated take:" in p[0])
                self.assertEqual(repeat[1], not repeated, repeat)
                self.assertEqual(spans, [(0, 2), (2, 2)])
                self.assertIn("2/2 render spans transcribed", repeat[2])


if __name__ == "__main__":
    unittest.main()

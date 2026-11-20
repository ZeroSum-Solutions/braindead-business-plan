"""D5 stream, precision and AAC regressions; media stays in temporary directories."""
import array
import importlib.util
import json
import math
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import wave
from pathlib import Path
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Ctx, Shared
from cut import render

spec = importlib.util.spec_from_file_location("d5_sol", ENGINE / "08-audit/checks/D5.py")
d5 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d5)


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "ffmpeg required")
class D5SolRegressions(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "d5-sol")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D5")
        self.pack = self.ctx.path(d5.daylib.rel("v1"))
        self.pack.mkdir(parents=True)
        wav = self.root / "input.wav"
        samples = array.array("h", (int(32767 * .28 * math.sin(2 * math.pi * 997 * n / 48000))
                                    for n in range(4 * 48000)))
        if sys.byteorder != "little":
            samples.byteswap()
        with wave.open(str(wav), "wb") as w:
            w.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
            w.writeframes(samples.tobytes())
        self.source = self.root / "source.mp4"
        self.ff("-f", "lavfi", "-i", "color=s=1080x1920:r=30:d=4", "-i", wav,
                "-c:v", "libx264", "-preset", "ultrafast", "-c:a", "aac", "-b:a", "192k", "-shortest", self.source)
        decoded = self.root / "decoded.wav"
        self.ff("-i", self.source, "-vn", "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", decoded)
        edl = {"segments": [{"src_in": 0., "src_out": 4., "out_in": 0., "out_out": 4., "audio_until": 3.5}]}
        self.cut = render.assemble_audio(edl, decoded, self.root / "cut.wav")
        self.norm = self.root / "norm.wav"
        self.ln = render.loudnorm(self.cut, self.norm)
        self.final = self.pack / "final-9x16.mp4"
        self.mux(self.norm)
        self.write("edl.json", edl)
        self.write("manifest.json", {
            "inputs": [{"role": "source-footage", "path": str(self.source), "sha256": self.ctx.sha(self.source)}],
            "outputs": [{"path": "edl.json", "sha256": self.ctx.sha(self.pack / "edl.json")}]})

    def ff(self, *args):
        p = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-y", *map(str, args)],
                           capture_output=True, text=True, timeout=60)
        self.assertEqual(p.returncode, 0, p.stderr[-800:])
        return p

    def write(self, name, data):
        (self.pack / name).write_text(json.dumps(data))

    def bind(self):
        self.write("render.json", {"final_sha256": self.ctx.sha(self.final), "loudnorm": self.ln})

    def mux(self, audio, rate="192k"):
        self.ff("-i", self.source, "-i", audio, "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
                "-c:a", "aac", "-b:a", rate, "-ar", "48000", "-ac", "1", "-shortest", self.final)
        self.bind()

    def replay_ok(self):
        return d5.two_pass_part(self.ctx, "v1", d5.checklib.loudness(self.ctx, self.final))[1]

    def measurement_parts(self):
        with patch.object(d5.daylib, "versions", return_value=["v1", "v2"]), \
             patch.object(d5, "two_pass_part", return_value=("replay isolated", True, "")), \
             patch.object(d5.daylib, "qc_part", return_value=("qc isolated", True, "")):
            return d5.run(self.ctx)["parts"]

    def test_default_stereo_track_cannot_hide_behind_valid_first_track(self):
        original = self.root / "original.mp4"
        shutil.copyfile(self.final, original)
        self.ff("-i", original, "-f", "lavfi", "-i", "sine=frequency=313:duration=4",
                "-map", "0:v:0", "-map", "0:a:0", "-map", "1:a:0", "-c:v", "copy",
                "-c:a:0", "copy", "-c:a:1", "aac", "-ac:a:1", "2",
                "-filter:a:1", "volume=2.5", "-disposition:a:0", "0", "-disposition:a:1", "default", self.final)
        self.bind()
        m = d5.checklib.loudness(self.ctx, self.final)
        self.assertLessEqual(abs(m["lufs"] + 14), 1)
        self.assertLessEqual(m["true_peak"], -1)
        hashes = [self.ff("-v", "error", "-i", path, "-map", "0:a:0", "-c:a", "pcm_f32le",
                          "-f", "hash", "-hash", "sha256", "-").stdout for path in (original, self.final)]
        self.assertEqual(*hashes)
        self.assertFalse(self.replay_ok())
        with self.assertRaisesRegex(ValueError, "exactly one audio stream"):
            d5.measure(self.ctx, self.final)

    def test_128k_two_pass_aac_is_accepted(self):
        self.mux(self.norm, "128k")
        self.assertTrue(d5.two_pass_part(self.ctx, "v1", d5.measure(self.ctx, self.final))[1])

    def test_volume_only_audio_still_fails_at_128k(self):
        self.mux(self.cut, "128k")
        self.assertFalse(self.replay_ok())

    def test_unrelated_audio_at_matching_loudness_fails(self):
        other = self.root / "other.wav"
        self.ff("-f", "lavfi", "-i", "sine=frequency=313:duration=4", "-af", "volume=2.3", other)
        self.mux(other, "128k")
        self.assertLessEqual(abs(d5.measure(self.ctx, self.final)["lufs"] + 14), 1)
        self.assertFalse(self.replay_ok())

    def test_gain_change_within_loudness_limits_still_fails_replay(self):
        changed = self.root / "changed.wav"
        self.ff("-i", self.norm, "-af", "volume=0.1dB", changed)
        self.mux(changed, "128k")
        self.assertLessEqual(abs(d5.measure(self.ctx, self.final)["lufs"] + 14), 1)
        self.assertFalse(self.replay_ok())

    def test_truncated_audio_fails_replay(self):
        changed = self.root / "short.wav"
        self.ff("-i", self.norm, "-t", "3", changed)
        self.mux(changed, "128k")
        self.assertFalse(self.replay_ok())

    def test_silent_lead_in_keeps_valid_measurement(self):
        changed = self.root / "lead-in.wav"
        self.ff("-i", self.norm, "-af", "adelay=300,atrim=duration=4", changed)
        self.mux(changed)
        m = d5.measure(self.ctx, self.final)
        self.assertLessEqual(abs(m["lufs"] + 14), 1)
        self.assertLessEqual(m["true_peak"], -1)

    def test_peak_rounded_to_minus_one_is_rejected(self):
        # Put the decoded peak just above the limit while the summary still prints -1.0.
        original = self.root / "original.mp4"
        shutil.copyfile(self.final, original)
        out = self.ff("-i", original, "-vn", "-af", "astats", "-f", "null", "-")
        peak = float(re.findall(r"Peak level dB: ([-\d.]+)", out.stderr)[-1])
        self.ff("-i", original, "-map", "0:v:0", "-map", "0:a:0", "-c:v", "copy",
                "-af", f"volume={-.99 - peak}dB", "-c:a", "pcm_f32le", "-f", "matroska", self.final)
        self.bind()
        rounded = d5.checklib.loudness(self.ctx, self.final)
        self.assertEqual(rounded["true_peak"], -1.)
        parts = self.measurement_parts()
        peak_parts = [p for p in parts if p["name"] == "v1 true peak -1 dBTP or lower"]
        self.assertEqual(len(peak_parts), 1)
        self.assertFalse(peak_parts[0]["ok"])

    def test_loudness_rounded_to_limit_is_rejected(self):
        original = self.root / "original.mp4"
        shutil.copyfile(self.final, original)
        loud = d5.measure(self.ctx, original)["lufs"]
        self.ff("-i", original, "-map", "0:v:0", "-map", "0:a:0", "-c:v", "copy",
                "-af", f"volume={-12.99 - loud}dB", "-c:a", "pcm_f32le", "-f", "matroska", self.final)
        self.assertEqual(d5.checklib.loudness(self.ctx, self.final)["lufs"], -13.)
        parts = self.measurement_parts()
        loud_parts = [p for p in parts if p["name"] == "v1 integrated loudness -14 +/- 1 LUFS"]
        self.assertEqual(len(loud_parts), 1)
        self.assertFalse(loud_parts[0]["ok"])


if __name__ == "__main__":
    unittest.main()

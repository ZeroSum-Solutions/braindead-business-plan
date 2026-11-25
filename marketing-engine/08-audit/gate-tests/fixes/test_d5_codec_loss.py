"""D5 replay comparisons must account for measured AAC loss; fixtures stay in temp."""
import array
import importlib.util
import json
import math
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from cut import render
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("d5_codec_loss", ENGINE / "08-audit/checks/D5.py")
d5 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d5)


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "ffmpeg required")
class D5CodecLoss(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="d5-codec-loss-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "d5-codec-loss")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D5")
        raw, self.norm, self.final, self.expected = (self.root / n for n in
                                                   ("raw.wav", "norm.wav", "final.m4a", "expected.m4a"))
        d5.ff(self.ctx, ["-f", "lavfi", "-i",
                        "anoisesrc=color=white:amplitude=0.1:sample_rate=48000:duration=8:seed=17",
                        "-c:a", "pcm_s16le", raw])
        render.loudnorm(raw, self.norm)
        d5.ff(self.ctx, ["-i", self.norm, "-c:a", "aac", "-b:a", "192k", self.final])
        self.bitrate = d5.audio_stream(self.ctx, self.final)["bit_rate"]
        d5.ff(self.ctx, ["-i", self.norm, "-c:a", "aac", "-b:a", self.bitrate, self.expected])

    def test_valid_noisy_two_pass_aac_accepts_identical_and_bitrate_replays(self):
        measured = d5.measure(self.ctx, self.final)
        self.assertLessEqual(abs(measured["lufs"] + 14), 1)
        self.assertLessEqual(measured["true_peak"], -1)
        for expected in (self.final, self.expected):
            with self.subTest(expected=expected.name):
                d5.compare_audio(self.ctx, self.norm, expected, self.final, self.root)
        samples = []
        for n in (0, 1):
            data = array.array("f", (self.root / f"decoded-{n}.f32").read_bytes())
            if sys.byteorder != "little":
                data.byteswap()
            samples.append(data)
        reference, encoded = samples
        energy = math.fsum(x * x for x in reference)
        loss = math.fsum((x - y) ** 2 for x, y in zip(reference, encoded))
        gain = math.fsum(x * y for x, y in zip(reference, encoded)) / energy
        self.assertGreater(loss / energy, .001)
        self.assertGreater(abs(20 * math.log10(gain)), .02)

    def test_extra_gain_still_fails_within_loudness_limits(self):
        changed = self.root / "gain.m4a"
        d5.ff(self.ctx, ["-i", self.norm, "-af", "volume=0.1dB", "-c:a", "aac", "-b:a", self.bitrate, changed])
        self.assertLessEqual(abs(d5.measure(self.ctx, changed)["lufs"] + 14), 1)
        with self.assertRaisesRegex(ValueError, "differs from the independently replayed"):
            d5.compare_audio(self.ctx, self.norm, self.expected, changed, self.root)

    def test_noisy_mp4_matches_hashed_source_and_edl_replay(self):
        source, decoded, norm = (self.root / n for n in ("source.mp4", "source.wav", "mp4-norm.wav"))
        d5.ff(self.ctx, ["-f", "lavfi", "-i", "color=s=1080x1920:r=30:d=8", "-i", self.root / "raw.wav",
                        "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p",
                        "-c:a", "aac", "-b:a", "192k", "-shortest", source])
        d5.ff(self.ctx, ["-i", source, "-vn", "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", decoded])
        edl = {"segments": [{"src_in": 0., "src_out": 8., "out_in": 0., "out_out": 8.}]}
        cut = render.assemble_audio(edl, decoded, self.root / "cut.wav")
        loudnorm = render.loudnorm(cut, norm)
        pack = self.ctx.path(d5.daylib.rel("v1"))
        pack.mkdir(parents=True)
        final = pack / "final-9x16.mp4"
        render.mux(source, norm, final)
        (pack / "edl.json").write_text(json.dumps(edl))
        (pack / "manifest.json").write_text(json.dumps({
            "inputs": [{"role": "source-footage", "path": str(source), "sha256": self.ctx.sha(source)}],
            "outputs": [{"path": "edl.json", "sha256": self.ctx.sha(pack / "edl.json")}]}))
        (pack / "render.json").write_text(json.dumps({"final_sha256": self.ctx.sha(final), "loudnorm": loudnorm}))
        measured = d5.measure(self.ctx, final)
        self.assertLessEqual(abs(measured["lufs"] + 14), 1)
        self.assertLessEqual(measured["true_peak"], -1)
        _, ok, detail = d5.two_pass_part(self.ctx, "v1", measured)
        self.assertTrue(ok, detail)

    def test_unencoded_normalized_audio_is_not_an_encoded_replay(self):
        with self.assertRaisesRegex(ValueError, "differs from the independently replayed"):
            d5.compare_audio(self.ctx, self.norm, self.expected, self.norm, self.root)

    def test_unrelated_noise_at_valid_loudness_still_fails(self):
        raw, norm, changed = (self.root / n for n in ("other.wav", "other-norm.wav", "other.m4a"))
        d5.ff(self.ctx, ["-f", "lavfi", "-i",
                        "anoisesrc=color=white:amplitude=0.1:sample_rate=48000:duration=8:seed=23",
                        "-c:a", "pcm_s16le", raw])
        render.loudnorm(raw, norm)
        d5.ff(self.ctx, ["-i", norm, "-c:a", "aac", "-b:a", self.bitrate, changed])
        self.assertLessEqual(abs(d5.measure(self.ctx, changed)["lufs"] + 14), 1)
        with self.assertRaisesRegex(ValueError, "differs from the independently replayed"):
            d5.compare_audio(self.ctx, self.norm, self.expected, changed, self.root)


if __name__ == "__main__":
    unittest.main()

"""D5 replays hash-bound encoder targets without relaxing its audio comparison."""
import importlib.util
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from cut import render
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("d5_render_encoder", ENGINE / "08-audit/checks/D5.py")
d5 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d5)


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "ffmpeg required")
class D5RenderEncoder(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory(prefix="d5-render-encoder-")
        cls.addClassCleanup(tmp.cleanup)
        cls.root = Path(tmp.name)
        shared = Shared(cls.root, "d5-render-encoder")
        cls.addClassCleanup(shared.close)
        cls.ctx = Ctx(shared, "D5")
        cls.source, decoded, cls.norm = (cls.root / n for n in ("source.mp4", "decoded.wav", "norm.wav"))
        d5.ff(cls.ctx, ["-f", "lavfi", "-i", "color=s=1080x1920:r=30:d=8",
                       "-f", "lavfi", "-i", "anoisesrc=color=white:amplitude=0.1:sample_rate=48000:duration=8:seed=17",
                       "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p",
                       "-c:a", "aac", "-b:a", "192k", "-shortest", cls.source])
        d5.ff(cls.ctx, ["-i", cls.source, "-vn", "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", decoded])
        edl = {"segments": [{"src_in": 0., "src_out": 8., "out_in": 0., "out_out": 8.}]}
        cls.cut = render.assemble_audio(edl, decoded, cls.root / "cut.wav")
        cls.loudnorm = render.loudnorm(cls.cut, cls.norm)
        cls.pack = cls.ctx.path(d5.daylib.rel("v1"))
        cls.pack.mkdir(parents=True)
        cls.final = cls.pack / "final-9x16.mp4"
        (cls.pack / "edl.json").write_text(json.dumps(edl))
        (cls.pack / "manifest.json").write_text(json.dumps({
            "inputs": [{"role": "source-footage", "path": str(cls.source), "sha256": cls.ctx.sha(cls.source)}],
            "outputs": [{"path": "edl.json", "sha256": cls.ctx.sha(cls.pack / "edl.json")}]}))

    def setUp(self):
        self.encoder = {"codec": "aac", "bit_rate": 128000, "sample_rate": 48000, "channels": 1}
        self.mux(self.norm)

    def bind(self):
        self.report = {"final_sha256": self.ctx.sha(self.final), "loudnorm": self.loudnorm,
                       "audio_encoder": self.encoder.copy()}
        self.write_report()

    def write_report(self):
        (self.pack / "render.json").write_text(json.dumps(self.report))

    def mux(self, audio, extra=()):
        d5.ff(self.ctx, ["-i", self.source, "-i", audio, "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
                        *extra, "-c:a", "aac", "-b:a", str(self.encoder["bit_rate"]), "-ar", "48000", "-ac", "1",
                        "-movflags", "+faststart", "-shortest", self.final])
        self.bind()

    def result(self):
        measured = d5.measure(self.ctx, self.final)
        self.assertLessEqual(abs(measured["lufs"] + 14), 1)
        self.assertLessEqual(measured["true_peak"], -1)
        return d5.two_pass_part(self.ctx, "v1", measured)

    def test_broadband_128k_two_pass_matches_recorded_target(self):
        self.assertNotEqual(int(d5.audio_stream(self.ctx, self.final)["bit_rate"]), 128000)
        _, ok, detail = self.result()
        self.assertTrue(ok, detail)

    def test_wrong_recorded_target_cannot_pass_broadband_comparison(self):
        self.report["audio_encoder"]["bit_rate"] = 192000
        self.write_report()
        _, ok, detail = self.result()
        self.assertFalse(ok)
        self.assertIn("differs from the independently replayed", detail)

    def test_encoder_report_must_match_final_hash(self):
        self.report["final_sha256"] = "0" * 64
        self.write_report()
        _, ok, detail = self.result()
        self.assertFalse(ok)
        self.assertIn("not bound to this final", detail)

    def test_invalid_encoder_settings_fail_closed(self):
        for settings in (None, [], {}, {**self.encoder, "bit_rate": True},
                         {**self.encoder, "bit_rate": "128k"}, {**self.encoder, "bit_rate": -128000},
                         {**self.encoder, "codec": "copy"}, {**self.encoder, "sample_rate": 44100},
                         {**self.encoder, "channels": 2}, {**self.encoder, "filter": "volume=0.5"}):
            with self.subTest(settings=settings):
                self.report["audio_encoder"] = settings
                self.write_report()
                _, ok, detail = self.result()
                self.assertFalse(ok)
                self.assertIn("encoder", detail)

    def test_recorded_128k_does_not_hide_extra_gain(self):
        self.mux(self.norm, ["-af", "volume=0.1dB"])
        _, ok, detail = self.result()
        self.assertFalse(ok)
        self.assertIn("differs from the independently replayed", detail)

    def test_recorded_128k_does_not_prove_volume_only_audio(self):
        self.mux(self.cut, ["-af", "volume=9dB"])
        _, ok, detail = self.result()
        self.assertFalse(ok)

    def test_legacy_192k_producer_report_still_replays(self):
        self.encoder["bit_rate"] = 192000
        self.mux(self.norm)
        del self.report["audio_encoder"]
        self.write_report()
        _, ok, detail = self.result()
        self.assertTrue(ok, detail)


if __name__ == "__main__":
    unittest.main()

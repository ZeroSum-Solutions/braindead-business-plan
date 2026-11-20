"""D5 rejects recoverable AAC corruption and replays the producer's encoder target."""
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from cut import render
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("d5_decode_encoder", ENGINE / "08-audit/checks/D5.py")
d5 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d5)


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "ffmpeg required")
class D5DecodeAndEncoder(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="d5-decode-encoder-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "d5-decode-encoder")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D5")

    def fixture(self, expression):
        source, decoded, norm = (self.root / n for n in ("source.mp4", "source.wav", "norm.wav"))
        d5.ff(self.ctx, ["-f", "lavfi", "-i", "color=s=1080x1920:r=30:d=20.010666667",
                        "-f", "lavfi", "-i", expression, "-c:v", "libx264", "-preset", "ultrafast",
                        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", source])
        d5.ff(self.ctx, ["-i", source, "-vn", "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", decoded])
        edl = {"segments": [{"src_in": 0., "src_out": 20.010666667, "out_in": 0., "out_out": 20.010666667}]}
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
        return norm, final, measured

    def test_recoverable_silent_tail_decode_error_fails_measurement_and_comparison(self):
        raw, norm, final = (self.root / n for n in ("raw.wav", "norm.wav", "final.m4a"))
        d5.ff(self.ctx, ["-f", "lavfi", "-i", "aevalsrc=0.2*sin(2*PI*375*t)*lt(t\\,18):s=48000:d=20.010666667",
                        "-c:a", "pcm_s16le", raw])
        render.loudnorm(raw, norm)
        d5.ff(self.ctx, ["-i", norm, "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", final])
        d5.compare_audio(self.ctx, norm, final, final, self.root)
        packets = self.ctx.sh(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_packets",
                               "-of", "json", str(final)]).json()["packets"]
        packet = next(p for p in packets if float(p["pts_time"]) > 19.9)
        data = bytearray(final.read_bytes())
        pos, size = int(packet["pos"]), int(packet["size"])
        data[pos:pos + size] = b"\xff" * size
        damaged = self.root / "damaged.mp4"
        damaged.write_bytes(data)
        decoded = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(damaged),
                                  "-map", "0:a:0", "-f", "null", "-"],
                                 capture_output=True, text=True, timeout=60)
        self.assertEqual(decoded.returncode, 0, decoded.stderr)
        self.assertTrue(decoded.stderr.strip(), "fixture must provoke a recoverable decode error")
        for name, check in (("measure", lambda: d5.measure(self.ctx, damaged)),
                            ("compare", lambda: d5.compare_audio(self.ctx, norm, final, damaged, self.root))):
            with self.subTest(sink=name), self.assertRaisesRegex(ValueError, "decode failed"):
                check()

    def test_valid_pink_noise_replays_at_the_producer_target(self):
        norm, final, measured = self.fixture(
            "anoisesrc=color=pink:amplitude=0.1:sample_rate=48000:duration=20.010666667:seed=4")
        self.assertNotEqual(int(d5.audio_stream(self.ctx, final)["bit_rate"]), 192000)
        d5.compare_audio(self.ctx, norm, final, final, self.root)
        _, ok, detail = d5.two_pass_part(self.ctx, "v1", measured)
        self.assertTrue(ok, detail)


if __name__ == "__main__":
    unittest.main()

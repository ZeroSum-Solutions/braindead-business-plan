"""D5 preserves stereo and multichannel audio; all media lives in temp."""
import importlib.util
import json
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("d5_channels", ENGINE / "08-audit/checks/D5.py")
d5 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d5)


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "ffmpeg required")
class D5ChannelLayout(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="d5-channels-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "d5-channels")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D5")
        self.pack = self.ctx.path(d5.daylib.rel("v1"))
        self.pack.mkdir(parents=True)
        self.final = self.pack / "final-9x16.mp4"

    def write(self, name, value):
        (self.pack / name).write_text(json.dumps(value))

    def fixture(self, layout="stereo", native=True):
        channels = 2 if layout == "stereo" else 6
        source, decoded, cut, self.norm = (self.root / n for n in ("source.mp4", "source.wav", "cut.wav", "norm.wav"))
        tones = "|".join(f"0.1*sin(2*PI*{f}*t)" for f in (375, 1125, 173, 601, 829, 1237)[:channels])
        d5.ff(self.ctx, ["-f", "lavfi", "-i", f"color=s={'1080x1920' if native else '64x64'}:r=30:d=4",
                        "-f", "lavfi", "-i", f"aevalsrc={tones}:s=48000:d=4:c={layout}",
                        "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p",
                        "-c:a", "aac", "-b:a", "192k", "-shortest", source])
        ingested = source
        if not native:
            ingested = self.root / "ingested.mp4"
            d5.ff(self.ctx, ["-i", source, "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1",
                            "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-pix_fmt", "yuv420p",
                            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-channel_layout", layout, ingested])
        d5.ff(self.ctx, ["-i", ingested, "-vn", "-ar", "48000", "-c:a", "pcm_s16le", decoded])
        d5.ff(self.ctx, ["-i", decoded, "-af", "atrim=start=0:end=3.5,asetpts=PTS-STARTPTS,"
                        "afade=t=in:st=0:d=0.008,afade=t=out:st=3.492:d=0.008,"
                        "apad=whole_dur=4,aresample=48000", "-c:a", "pcm_s16le", cut])
        first = "loudnorm=I=-14:TP=-4:LRA=11:print_format=json"
        out = d5.ff(self.ctx, ["-i", cut, "-af", first, "-f", "null", "-"])
        measured = json.loads(re.search(r'\{[^{}]*"input_i"[^{}]*\}', out, re.S).group())
        second = (f"loudnorm=I=-14:TP=-4:LRA=11:measured_I={measured['input_i']}:"
                  f"measured_TP={measured['input_tp']}:measured_LRA={measured['input_lra']}:"
                  f"measured_thresh={measured['input_thresh']}:offset={measured['target_offset']}:linear=true,aresample=48000")
        d5.ff(self.ctx, ["-i", cut, "-af", second, "-c:a", "pcm_s16le", self.norm])
        self.source = source
        self.encoder = {"codec": "aac", "bit_rate": 192000, "sample_rate": 48000, "channels": channels}
        self.report = {"loudnorm": {"target_i": -14, "pass1": measured, "pass1_filter": first, "pass2_filter": second},
                       "audio_encoder": self.encoder}
        self.mux()
        self.write("edl.json", {"segments": [{"src_in": 0, "src_out": 4, "out_in": 0, "out_out": 4, "audio_until": 3.5}]})
        self.write("manifest.json", {
            "inputs": [{"role": "source-footage", "path": str(source), "sha256": self.ctx.sha(source)}],
            "outputs": [{"path": "edl.json", "sha256": self.ctx.sha(self.pack / "edl.json")}]})

    def mux(self, extra=()):
        d5.ff(self.ctx, ["-i", self.source, "-i", self.norm, "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
                        *extra, "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", "-shortest", self.final])
        self.report["final_sha256"] = self.ctx.sha(self.final)
        self.write("render.json", self.report)

    def result(self):
        measured = d5.measure(self.ctx, self.final)
        self.assertLessEqual(abs(measured["lufs"] + 14), 1)
        self.assertLessEqual(measured["true_peak"], -1)
        return d5.two_pass_part(self.ctx, "v1", measured)

    def test_native_stereo_two_pass_is_accepted(self):
        self.fixture()
        _, ok, detail = self.result()
        self.assertTrue(ok, detail)

    def test_converted_stereo_two_pass_is_accepted(self):
        self.fixture(native=False)
        _, ok, detail = self.result()
        self.assertTrue(ok, detail)

    def test_surround_two_pass_is_accepted(self):
        self.fixture(layout="5.1")
        _, ok, detail = self.result()
        self.assertTrue(ok, detail)

    def test_stereo_legacy_report_preserves_actual_layout(self):
        self.fixture()
        del self.report["audio_encoder"]
        self.write("render.json", self.report)
        _, ok, detail = self.result()
        self.assertTrue(ok, detail)

    def test_channel_swap_with_unchanged_stereo_loudness_is_rejected(self):
        self.fixture()
        self.mux(["-af", "pan=stereo|c0=c1|c1=c0"])
        _, ok, detail = self.result()
        self.assertFalse(ok, detail)
        self.assertIn("differs from the independently replayed", detail)

    def test_encoder_channel_count_must_match_final(self):
        self.fixture()
        self.report["audio_encoder"]["channels"] = 1
        self.write("render.json", self.report)
        _, ok, detail = self.result()
        self.assertFalse(ok, detail)
        self.assertIn("encoder", detail)


if __name__ == "__main__":
    unittest.main()

"""D5 replays ingest's selected source audio; all media stays in temp."""
import importlib.util
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from cut import common as cm, ingest, render
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("d5_source_audio", ENGINE / "08-audit/checks/D5.py")
d5 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d5)


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "ffmpeg required")
class D5SourceAudioSelection(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="d5-source-audio-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "d5-source-audio")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D5")
        self.pack = self.ctx.path(d5.daylib.rel("v1"))
        self.pack.mkdir(parents=True)
        self.final = self.pack / "final-9x16.mp4"

    def write(self, name, doc):
        (self.pack / name).write_text(json.dumps(doc))

    def fixture(self, *, native, widest=False):
        raw = cm.raw_dir(1, self.root)
        raw.mkdir(parents=True)
        self.source = raw / "source.mkv"
        size = "1080x1920" if native else "64x64"
        cm.ffmpeg(["-f", "lavfi", "-i", f"color=s={size}:r=30:d=4",
                   "-f", "lavfi", "-i", "sine=frequency=313:sample_rate=48000:duration=4",
                   "-f", "lavfi", "-i", "sine=frequency=997:sample_rate=48000:duration=4",
                   "-map", "0:v:0", "-map", "1:a:0", "-map", "2:a:0",
                   "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p",
                   "-c:a", "aac", "-b:a", "192k", "-ac:a:0", "1", "-ac:a:1", "2" if widest else "1",
                   "-disposition:a:0", "0", "-disposition:a:1", "0" if widest else "default", str(self.source)])
        audio = [s for s in cm.probe(self.source)["streams"] if s["codec_type"] == "audio"]
        self.assertEqual(len(audio), 2)
        self.assertEqual([s["disposition"]["default"] for s in audio], [0, 0 if widest else 1])
        (raw / "source.json").write_text(json.dumps({
            "file": self.source.name, "sha256": self.ctx.sha(self.source), "kind": "internal_rehearsal"}))
        doc = ingest.ingest(1, self.root / "ingested", self.root)
        self.assertEqual(doc["normalised"], not native)
        first = self.root / "first.wav"
        cm.ffmpeg(["-i", str(self.source), "-map", "0:a:0", "-vn", "-ac", "1", "-ar", "48000",
                   "-c:a", "pcm_s16le", str(first)])
        self.assertNotEqual(first.read_bytes(), Path(doc["audio48"]).read_bytes())
        self.edl = {"segments": [{"src_in": 0., "src_out": 4., "out_in": 0., "out_out": 4., "audio_until": 3.5}]}
        self.write("edl.json", self.edl)
        self.write("manifest.json", {
            "inputs": [{"role": "source-footage", "path": str(self.source), "sha256": self.ctx.sha(self.source)}],
            "outputs": [{"path": "edl.json", "sha256": self.ctx.sha(self.pack / "edl.json")}]})
        self.build(Path(doc["audio48"]))
        return first

    def build(self, audio):
        cut = render.assemble_audio(self.edl, audio, self.root / "cut.wav")
        norm = self.root / "norm.wav"
        self.loudnorm = render.loudnorm(cut, norm)
        render.mux(self.source, norm, self.final)
        self.bind()

    def bind(self):
        self.write("render.json", {"final_sha256": self.ctx.sha(self.final), "loudnorm": self.loudnorm})

    def result(self):
        measured = d5.measure(self.ctx, self.final)
        self.assertLessEqual(abs(measured["lufs"] + 14), 1)
        self.assertLessEqual(measured["true_peak"], -1)
        return d5.two_pass_part(self.ctx, "v1", measured)

    def test_native_source_replays_default_second_track(self):
        self.fixture(native=True)
        _, ok, detail = self.result()
        self.assertTrue(ok, detail)

    def test_converted_source_replays_default_second_track(self):
        self.fixture(native=False)
        _, ok, detail = self.result()
        self.assertTrue(ok, detail)

    def test_native_source_replays_widest_second_track_without_default(self):
        self.fixture(native=True, widest=True)
        _, ok, detail = self.result()
        self.assertTrue(ok, detail)

    def test_converted_source_replays_widest_second_track_without_default(self):
        self.fixture(native=False, widest=True)
        _, ok, detail = self.result()
        self.assertTrue(ok, detail)

    def test_two_pass_audio_from_unselected_track_is_rejected(self):
        first = self.fixture(native=True)
        self.build(first)
        _, ok, detail = self.result()
        self.assertFalse(ok)
        self.assertIn("pass-1 statistics do not match", detail)

    def test_extra_final_track_still_fails_measurement_and_replay(self):
        self.fixture(native=True)
        original = self.root / "original.mp4"
        shutil.copyfile(self.final, original)
        cm.ffmpeg(["-i", str(original), "-i", str(self.source), "-map", "0:v:0", "-map", "0:a:0",
                   "-map", "1:a:1", "-c", "copy", str(self.final)])
        self.bind()
        with self.assertRaisesRegex(ValueError, "exactly one audio stream"):
            d5.measure(self.ctx, self.final)
        _, ok, detail = d5.two_pass_part(self.ctx, "v1", {"lufs": -14., "true_peak": -1.5})
        self.assertFalse(ok)
        self.assertIn("exactly one audio stream", detail)


if __name__ == "__main__":
    unittest.main()

"""D5 gate regressions with real local ffmpeg audio; all fixtures live in temp."""
import importlib.util
import json
import math
import array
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
from verify.ctx import Cmd, Ctx, Shared
from cut import render

spec = importlib.util.spec_from_file_location("d5_acceptance", ENGINE / "08-audit/checks/D5.py")
d5 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d5)


@unittest.skipUnless(shutil.which("ffmpeg"), "local ffmpeg required")
class D5Acceptance(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        shared = Shared(self.root, "d5-test")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D5")
        self.pack = self.ctx.path(d5.daylib.rel("v1"))
        self.pack.mkdir(parents=True)

    def ff(self, *args):
        p = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-y", *map(str, args)],
                           capture_output=True, text=True, timeout=60)
        self.assertEqual(p.returncode, 0, p.stderr[-800:])
        return p

    def fixture(self, varying=False, integer=False, normalise=True, native=False):
        wav = self.root / "input.wav"
        samples = array.array("h", (int(32767 * (.05 if varying and n < 11 * 48000 else .1 if varying else .28)
                                       * math.sin(2 * math.pi * 997 * n / 48000)) for n in range(22 * 48000)))
        if sys.byteorder != "little":
            samples.byteswap()
        with wave.open(str(wav), "wb") as w:
            w.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
            w.writeframes(samples.tobytes())
        source = self.root / "source.mp4"
        size = "1080x1920" if native else "64x64"
        self.ff("-f", "lavfi", "-i", f"color=s={size}:r=30:d=22", "-i", wav,
                "-c:v", "libx264", "-c:a", "aac", "-b:a", "192k", "-shortest", source)
        # Exercise ingest's AAC conversion for a source that needs normalisation.
        ingested, decoded = source, self.root / "decoded.wav"
        if not native:
            ingested = self.root / "ingested.mp4"
            self.ff("-i", source, "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", ingested)
        self.ff("-i", ingested, "-vn", "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", decoded)
        edl = {"segments": [{"src_in": 0., "src_out": 22., "out_in": 0., "out_out": 22., "audio_until": 21.5}]}
        cut = render.assemble_audio(edl, decoded, self.root / "cut.wav")
        norm = self.root / "norm.wav"
        ln = render.loudnorm(cut, norm)
        if integer:
            ln["pass1_filter"] = ln["pass1_filter"].replace("I=-14.0", "I=-14")
        final = self.pack / "final-9x16.mp4"
        if not normalise:
            norm = cut
        render.mux(source, norm, final)
        self.report = {"final_sha256": self.ctx.sha(final), "loudnorm": ln}
        self.write("render.json", self.report)
        self.write("edl.json", edl)
        self.manifest = {"inputs": [{"role": "source-footage", "path": str(source), "sha256": self.ctx.sha(source)}],
                         "outputs": [{"path": "edl.json", "sha256": self.ctx.sha(self.pack / "edl.json")}]}
        self.write("manifest.json", self.manifest)
        return d5.checklib.loudness(self.ctx, final)

    def write(self, name, doc):
        (self.pack / name).write_text(json.dumps(doc))

    def result(self, measured):
        return d5.two_pass_part(self.ctx, "v1", measured)[1]

    def test_fabricated_report_cannot_prove_volume_only_audio(self):
        m = self.fixture(normalise=False)
        self.assertLessEqual(abs(m["lufs"] + 14), 1.)
        p1 = self.report["loudnorm"]["pass1"]
        p1.update(output_i=m["lufs"], output_tp=m["true_peak"])
        self.write("render.json", self.report)
        self.assertFalse(self.result(m))

    def test_dynamic_first_pass_is_not_a_linear_output_prediction(self):
        m = self.fixture(varying=True)
        self.assertLessEqual(abs(m["lufs"] + 14), 1.)
        self.assertLessEqual(m["true_peak"], -1.)
        self.assertGreater(abs(m["lufs"] - float(self.report["loudnorm"]["pass1"]["output_i"])), .5)
        self.assertTrue(self.result(m))

    def test_integer_target_spelling_accepts_same_chain(self):
        m = self.fixture(integer=True, native=True)
        self.assertTrue(self.result(m))

    def test_final_with_honest_input_statistics_still_needs_replay_match(self):
        m = self.fixture(normalise=False)
        self.assertLessEqual(abs(m["lufs"] + 14), 1.)
        self.assertLessEqual(m["true_peak"], -1.)
        self.assertFalse(self.result(m))

    def test_changed_source_or_edl_cannot_reuse_report(self):
        m = self.fixture()
        self.assertTrue(self.result(m))
        self.manifest["inputs"][0]["sha256"] = "0" * 64
        self.write("manifest.json", self.manifest)
        self.assertFalse(self.result(m))
        self.manifest["inputs"][0]["sha256"] = self.ctx.sha(self.root / "source.mp4")
        self.write("manifest.json", self.manifest)
        self.write("edl.json", {"segments": []})
        self.assertFalse(self.result(m))

    def test_appended_filter_is_rejected(self):
        m = self.fixture()
        self.report["loudnorm"]["pass2_filter"] += ",volume=0.5"
        self.write("render.json", self.report)
        self.assertFalse(self.result(m))

    def test_failed_decode_cannot_use_valid_ebur128_summary(self):
        for v in ("v1", "v2"):
            p = self.ctx.path(d5.daylib.rel(v, "final-9x16.mp4"))
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(b"invalid media")
        summary = "Summary:\nI: -14.0 LUFS\nTrue peak:\nPeak: -1.5 dBFS\n"
        with patch.object(self.ctx, "sh", return_value=Cmd([], 1, summary, 0)):
            result = d5.run(self.ctx)
        self.assertFalse(result["passed"])
        measured = [p for p in result["parts"] if "loudness measured" in p["name"]]
        self.assertEqual(len(measured), 2)
        self.assertTrue(all(not p["ok"] for p in measured))


if __name__ == "__main__":
    unittest.main()

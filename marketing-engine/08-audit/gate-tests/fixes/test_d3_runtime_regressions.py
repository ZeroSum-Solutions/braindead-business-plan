"""D3 stays offline and avoids background-dependent OCR work."""
import json
import subprocess
import tempfile
import unittest
import wave
from pathlib import Path
from unittest.mock import patch

from PIL import Image, ImageDraw, ImageFont

from test_d3_acceptance import d3, FONT
from verify.ctx import Cmd, Ctx, Shared


class D3RuntimeRegressions(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        shared = Shared(self.root, "d3-runtime")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D3")
        self.pack = self.ctx.path(d3.daylib.rel("v1"))
        self.pack.mkdir(parents=True)

    def test_moving_background_does_not_repeat_caption_ocr(self):
        sequence = ["ffconcat version 1.0"]
        for i in range(30):
            image = Image.new("RGB", (1080, 1920), "black")
            draw = ImageDraw.Draw(image)
            draw.rectangle((20 + i * 10, 100, 50 + i * 10, 140), fill="white")
            if 5 <= i < 25:
                draw.text((180, 1070), "minimum", fill="white", font=ImageFont.truetype(FONT, 80))
            image.save(self.root / f"frame{i}.png")
            sequence += [f"file frame{i}.png", "option framerate 10", "duration 0.1"]
        sequence += ["file frame29.png"]
        concat = self.root / "frames.txt"
        concat.write_text("\n".join(sequence) + "\n")
        subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(concat),
                        "-vf", "fps=10", "-t", "3", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "18", "-pix_fmt", "yuv420p",
                        str(self.pack / "final-9x16.mp4")], check=True, capture_output=True)
        cs = [(.5, 2.5, ["minimum"])]
        samples = {}
        d3.caption_parts(self.ctx, "v1", cs, self.root, samples)
        self.ctx.commands.clear()
        spans = d3.rendered_spans(self.ctx, "v1", cs, self.root, samples)
        self.assertEqual(spans, {0: (.5, 2.5)})
        ocr = [c for c in self.ctx.commands if "tesseract" in Path(c["argv"][0]).name]
        self.assertLessEqual(len(ocr), 4, "unchanged caption pixels must reuse their independent OCR")

    def test_cached_alignment_runs_without_installing_or_downloading(self):
        self.cached_alignment()

    def test_gpu_initialisation_failure_retries_real_transcription_on_cpu(self):
        self.cached_alignment(gpu_unavailable=True)

    def test_only_identical_decoded_audio_shares_inference(self):
        self.cached_alignment(reuse_audio=True)

    def cached_alignment(self, gpu_unavailable=False, reuse_audio=False):
        home = self.root / "home"
        runtime = home / ".cache/uv/archive-v0/ctc"
        python = runtime / "bin/python"
        python.parent.mkdir(parents=True)
        python.touch()
        (runtime / "pyvenv.cfg").touch()
        for module in ("torch", "transformers", "numpy"):
            package = runtime / "lib/python3.12/site-packages" / module
            package.mkdir(parents=True)
            (package / "__init__.py").touch()
        model = home / ".cache/huggingface/hub/models--facebook--wav2vec2-base-960h/snapshots/local"
        model.mkdir(parents=True)
        for name in ("config.json", "model.safetensors", "preprocessor_config.json", "vocab.json"):
            (model / name).write_text("{}")

        changed, whisper_runs = False, 0

        def command(argv, **kw):
            nonlocal whisper_runs
            if argv[0] == "ffmpeg":
                with wave.open(argv[-1], "wb") as audio:
                    audio.setparams((1, 2, 16000, 0, "NONE", "not compressed"))
                    audio.writeframes((b"\1\0" if changed else b"\0\0") * 16000)
            elif argv[0] == "whisper-cli":
                whisper_runs += 1
                if gpu_unavailable and "-ng" not in argv:
                    return Cmd(argv, -6, "GGML_ASSERT(buffer) failed", 0)
                Path(argv[argv.index("-of") + 1] + ".txt").write_text("maximum" if changed else "minimum")
            elif argv[0] == str(python):
                self.assertEqual(kw["env"].get("HF_HUB_OFFLINE"), "1")
                Path(argv[-1]).write_text(json.dumps({"chunks": [{"words": [[.1, .9]]}]}))
            else:
                return Cmd(argv, 124, "dependency installation is unavailable", 0, timed_out=True)
            return Cmd(argv, 0, "", 0)

        from cut import common
        with patch.object(Path, "home", return_value=home), patch.object(common, "whisper_model", return_value=model / "model.safetensors"), \
                patch.object(self.ctx, "sh", side_effect=command):
            heard = d3.transcribe(self.ctx, "v1", self.root)
            if reuse_audio:
                self.assertEqual(d3.transcribe(self.ctx, "v2", self.root), heard)
                changed = True
                self.assertEqual(d3.transcribe(self.ctx, "v3", self.root)["text"], "maximum")
                self.assertEqual(whisper_runs, 2)
        self.assertEqual(heard, {"text": "minimum", "words": [{"w": "minimum", "s": .1, "e": .9}]})

    def test_failed_inference_is_not_retried_for_identical_audio(self):
        calls = []

        def command(argv, **kw):
            if argv[0] == "ffmpeg":
                with wave.open(argv[-1], "wb") as audio:
                    audio.setparams((1, 2, 16000, 0, "NONE", "not compressed"))
                    audio.writeframes(b"\0\0" * 16000)
                return Cmd(argv, 0, "", 0)
            calls.append(argv[0])
            return Cmd(argv, -6, "GPU/CPU unavailable", 0)

        from cut import common
        with patch.object(d3, "ctc_runtime", return_value=(self.root / "python", self.root)), \
                patch.object(common, "whisper_model", return_value=self.root / "model"), patch.object(self.ctx, "sh", side_effect=command):
            self.assertIsNone(d3.transcribe(self.ctx, "v1", self.root))
            self.assertIsNone(d3.transcribe(self.ctx, "v2", self.root))
        self.assertEqual(calls, ["whisper-cli", "whisper-cli"])

    def test_neighbouring_caption_with_an_extra_line_ends_the_occurrence(self):
        sequence = ["ffconcat version 1.0"]
        for i in range(5):
            image = Image.new("RGB", (1080, 1920), "black")
            draw = ImageDraw.Draw(image)
            if 1 <= i <= 3:
                draw.text((180, 1070), "minimum", fill="white", font=ImageFont.truetype(FONT, 64))
            if i == 2:
                draw.text((180, 1150), "different neighbouring words", fill="white", font=ImageFont.truetype(FONT, 56))
            image.save(self.root / f"cue{i}.png")
            sequence += [f"file cue{i}.png", "option framerate 10", "duration 1"]
        sequence += ["file cue4.png"]
        concat = self.root / "frames.txt"
        concat.write_text("\n".join(sequence) + "\n")
        subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(concat),
                        "-vf", "fps=10", "-t", "5", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "18", "-pix_fmt", "yuv420p",
                        str(self.pack / "final-9x16.mp4")], check=True, capture_output=True)
        cs = [(1, 2, ["minimum"]), (2, 3, ["minimum", "different neighbouring words"]), (3, 4, ["minimum"])]
        samples = {0: (180, 1080, 500, 1140), 1: (180, 1080, 900, 1210), 2: (180, 1080, 500, 1140)}
        self.assertEqual(d3.rendered_spans(self.ctx, "v1", cs, self.root, samples), {0: (1., 2.), 1: (2., 3.), 2: (3., 4.)})

    def test_missing_alignment_dependencies_fail_without_provisioning(self):
        with patch.object(d3, "ctc_runtime", return_value=None), \
                patch.object(self.ctx, "sh", side_effect=AssertionError("must not provision alignment dependencies")):
            self.assertIsNone(d3.transcribe(self.ctx, "v1", self.root))

    def test_exhausted_measurement_budget_fails_before_another_command(self):
        def caption_parts(ctx, *args):
            ctx.sh(["measurement-must-not-run"])
            return []

        import time
        with patch.object(time, "monotonic", side_effect=[0., 1199.]), \
                patch.object(d3.daylib, "versions", return_value=["v1", "v2"]), \
                patch.object(d3, "transcribe", return_value=None), \
                patch.object(d3.daylib, "qc_part", return_value=("qc", True, "")), \
                patch.object(d3, "caption_parts", side_effect=caption_parts), \
                patch.object(self.ctx, "sh", side_effect=AssertionError("budget exhausted before launch")):
            with self.assertRaisesRegex(d3.checklib.MeasureError, "budget"):
                d3.run(self.ctx)


if __name__ == "__main__":
    unittest.main()

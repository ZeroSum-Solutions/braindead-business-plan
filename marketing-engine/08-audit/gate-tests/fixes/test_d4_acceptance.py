"""D4 gate regressions; media-tool and Jev boundaries are inert, all files are temporary."""
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
import wave
from pathlib import Path
from unittest.mock import patch

from PIL import Image, ImageDraw, ImageFont

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("d4_acceptance", ENGINE / "08-audit/checks/D4.py")
d4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d4)


class D4Acceptance(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="d4-gate-")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        shared = Shared(self.root, "d4-test")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D4")
        self.hook = "Nothing works yet we start anyway"
        self.ending = "Which roadmap should we choose?"
        self.etype = "question"
        self.render_hook = self.hook
        self.missing_v2 = False
        self.text_first = False
        self.speech = True
        self.onset = .237
        self.semantic = True
        self.begging = False
        self.post = ""
        self.commands = []
        for v in ("v1", "v2"):
            pack = self.ctx.path(d4.daylib.rel(v))
            pack.mkdir(parents=True)
            (pack / "final-9x16.mp4").write_bytes(b"render fixture")
        self.real_sha = self.ctx.sha

    def fixture(self):
        for v in ("v1", "v2"):
            p = self.ctx.path(d4.daylib.rel(v))
            if not p.is_dir():
                continue
            (p / "inputs.json").write_text(json.dumps({"hook": self.hook}))
            (p / "edl.json").write_text(json.dumps({"first_word_s": .237}))
            s = p / "script.json"
            s.write_text(json.dumps({"ending": {"type": self.etype, "line": "end"},
                                     "lines": [{"id": "end", "text": self.ending}]}))
            (p / "manifest.json").write_text(json.dumps({"inputs": [
                {"role": "script", "path": "script.json", "sha256": self.real_sha(s)}]}))
            (p / "captions.vtt").write_text(f"WEBVTT\n\n00:15.000 --> 00:16.000\n{self.ending}\n")
            (p / "caption-ig.txt").write_text(self.post)
            (p / "caption-tiktok.txt").write_text("")
            (p / "cut-sheet.md").write_text(self.hook + "\n" + self.ending)
            (p / "qc.json").write_text(json.dumps({"sha256": self.real_sha(p / "final-9x16.mp4"), "checks": [
                {"id": k, "rubric": "D4", "level": "required", "pass": True}
                for k in d4.daylib.REQUIRED_QC["D4"]]}))

    def sh(self, argv, **kw):
        self.commands.append(argv)
        out = ""
        if argv[0] == "ffmpeg":
            dest = Path(argv[-1])
            if dest.suffix == ".png":
                # Red is a bright text-only first frame; the subject appears at 0.1 s.
                red = self.text_first and "-ss" not in argv and "-sseof" not in argv
                Image.new("RGB", (32, 32), "red" if red else "blue").save(dest)
            elif dest.suffix == ".wav":
                with wave.open(str(dest), "wb") as w:
                    w.setparams((1, 2, 16000, 0, "NONE", "not compressed"))
                    w.writeframes(b"\0\0" * 64000)
            out = "Stream #0: Audio\nsilence_start: 0\nsilence_end: 0.1\nYAVG=100"
        elif "tesseract" in argv[0]:
            name = Path(argv[1]).stem
            missing = self.missing_v2 and "v2" in str(argv[1])
            if "tessedit_char_whitelist=0123456789" in argv:
                out = "" if missing else "01"
            elif "dd" in name:
                out = "01"
            elif "dc" in name or "dn" in name:
                out = "" if missing else "DAY 01"
            elif "h" in name:
                out = "" if missing else self.render_hook
            elif "e" in name:
                out = self.ending
        elif argv[0] == "whisper-cli":
            stem = Path(argv[argv.index("-of") + 1])
            Path(str(stem) + ".txt").write_text("Nothing works yet" if self.speech else "[BLANK_AUDIO]")
            Path(str(stem) + ".json").write_text(json.dumps({"transcription": [] if not self.speech else [{
                "text": "Nothing", "tokens": [{"text": "Nothing", "p": .99,
                                                 "offsets": {"from": self.onset * 1000, "to": 500}}]}]}))
        elif argv[0] == "uv":
            job = json.loads(Path(argv[-2]).read_text())
            n = len(job["chunks"][0]["words"])
            Path(argv[-1]).write_text(json.dumps({"chunks": [{"words": [
                [self.onset + i * .5, self.onset + i * .5 + .2] for i in range(n)]}]}))
        return Cmd(argv, 0, out, .001, stdout=out)

    def judge(self, images, questions, **kw):
        pixel = Image.open(next(iter(images.values()))).convert("RGB").getpixel((0, 0))
        red = pixel[0] > pixel[2]
        return {key: (.01 if (red and key == "subject") or (key == "ending" and not self.semantic)
                     or (key == "no_begging" and self.begging) else .99)
                for key in questions}

    def result(self):
        self.fixture()
        with patch.object(self.ctx, "sh", side_effect=self.sh), \
                patch.object(d4.checklib, "jev_noul", side_effect=self.judge), \
                patch("cut.common.whisper_model", return_value=self.root / "model.bin"):
            return d4.run(self.ctx)

    def test_valid_versions_pass(self):
        self.assertTrue(self.result()["passed"])

    def test_v2_missing_hook_and_day_fails_despite_clean_qc(self):
        self.missing_v2 = True
        self.assertFalse(self.result()["passed"])

    def test_missing_required_v2_fails(self):
        shutil.rmtree(self.ctx.path(d4.daylib.rel("v2")))
        self.assertFalse(self.result()["passed"])

    def test_non_speech_with_early_edl_word_fails(self):
        self.speech = False
        self.assertFalse(self.result()["passed"])

    def test_late_spoken_word_with_early_edl_word_fails(self):
        self.onset = .401
        self.assertFalse(self.result()["passed"])

    def test_text_only_first_frame_cannot_use_subject_at_point_one(self):
        self.text_first = True
        self.assertFalse(self.result()["passed"])

    def test_extra_rendered_hook_words_cannot_hide_behind_short_metadata(self):
        self.hook = "Nothing works yet we start"
        self.render_hook = "Nothing works yet we start anyway with seven more words right here"
        self.assertFalse(self.result()["passed"])

    def test_repeated_rendered_words_are_counted(self):
        self.hook = "Nothing works yet"
        self.render_hook = "Nothing works yet yet yet yet yet yet"
        self.assertFalse(self.result()["passed"])

    def test_stakes_declaration_cannot_bypass_semantic_judgment(self):
        self.etype, self.ending, self.semantic = "stakes", "The sky is blue.", False
        self.assertFalse(self.result()["passed"])

    def test_unavailable_semantic_judgment_fails(self):
        judge = self.judge
        with patch.object(self, "judge", side_effect=lambda images, qs, **kw:
                          None if "ending" in qs else judge(images, qs, **kw)):
            self.assertFalse(self.result()["passed"])

    def test_failed_recognizer_cannot_fall_back_to_edl_or_sound(self):
        sh = self.sh
        with patch.object(self, "sh", side_effect=lambda argv, **kw:
                          Cmd(argv, 1, "ASR failed", .001) if argv[0] == "whisper-cli" else sh(argv, **kw)):
            self.assertFalse(self.result()["passed"])

    def test_follow_as_an_ordinary_verb_passes_ending_and_captions(self):
        self.ending = "Which roadmap should we follow?"
        self.post = "Follow our plan. We follow the roadmap and hit the deadline."
        self.assertTrue(self.result()["passed"])

    def test_audience_requests_fail(self):
        self.begging = True
        for request in ("Follow us for more", "Follow for updates", "Subscribe to our channel", "Like this video",
                        "Share this", "Comment below", "Hit the follow button", "Follow the journey"):
            with self.subTest(request=request):
                self.post = request
                self.assertFalse(self.result()["passed"])

    @unittest.skipUnless(shutil.which("ffmpeg") and Path(d4.TESS).is_file(), "local media tools required")
    def test_real_ocr_counts_the_entire_twelve_word_hook(self):
        self.hook = "Nothing works yet we start"
        source, video = self.root / "source.png", self.root / "source.mp4"
        image = Image.new("RGB", (1080, 1920), "black")
        draw = ImageDraw.Draw(image)
        font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 50)
        draw.text((40, 550), "Nothing works yet we start", font=font, fill="white")
        draw.text((40, 650), "with seven more words right here now", font=font, fill="white")
        image.save(source)
        subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-loop", "1", "-i", str(source),
                        "-t", "2", "-r", "30", "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p", str(video)],
                       check=True, capture_output=True, timeout=60)
        sh = self.sh

        def media(argv, **kw):
            if argv[0] == "ffmpeg" and Path(argv[-1]).stem.startswith("h"):
                argv = list(argv)
                argv[argv.index("-i") + 1] = str(video)
            elif not ("tesseract" in argv[0] and Path(argv[1]).stem.startswith("h")):
                return sh(argv, **kw)
            return self.ctx._run(argv, 60, None, None)

        with patch.object(self, "sh", side_effect=media):
            result = self.result()
        hook_parts = [p for p in result["parts"] if "full rendered hook" in p["name"]]
        self.assertEqual(len(hook_parts), 2)
        self.assertTrue(all(not p["ok"] for p in hook_parts), hook_parts)

    @unittest.skipUnless(shutil.which("ffmpeg"), "local ffmpeg required")
    def test_real_decode_does_not_skip_the_text_only_first_frame(self):
        video = self.root / "opening.mp4"
        subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-f", "lavfi", "-i", "color=red:s=64x64:r=30:d=0.1",
                        "-f", "lavfi", "-i", "color=blue:s=64x64:r=30:d=0.3", "-filter_complex", "[0:v][1:v]concat=n=2:v=1:a=0",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", str(video)], check=True, capture_output=True, timeout=60)
        sh = self.sh

        def media(argv, **kw):
            if argv[0] == "ffmpeg" and Path(argv[-1]).name == "f0.png":
                argv = list(argv)
                argv[argv.index("-i") + 1] = str(video)
            elif not (argv[0] == "ffmpeg" and "-i" in argv and Path(argv[argv.index("-i") + 1]).name == "f0.png"):
                return sh(argv, **kw)
            return self.ctx._run(argv, 60, None, None)

        with patch.object(self, "sh", side_effect=media):
            result = self.result()
        luma = [p for p in result["parts"] if "mean luma" in p["name"]]
        subject = [p for p in result["parts"] if "on frame 0 sees" in p["name"]]
        self.assertTrue(all(p["ok"] for p in luma), luma)
        self.assertEqual(len(subject), 2)
        self.assertTrue(all(not p["ok"] for p in subject), subject)


if __name__ == "__main__":
    unittest.main()

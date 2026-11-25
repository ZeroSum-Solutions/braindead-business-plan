"""D4 regressions using real decoding/OCR; speech and semantic services stay offline."""
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from PIL import Image, ImageDraw, ImageFont

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("d4_sol", ENGINE / "08-audit/checks/D4.py")
d4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d4)


@unittest.skipUnless(shutil.which("ffmpeg") and Path(d4.TESS).is_file(), "local media tools required")
class D4SolFindings(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="d4-sol-")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        shared = Shared(self.root, "d4-sol")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D4")
        self.pack = self.ctx.path(d4.daylib.rel("v1"))
        self.pack.mkdir(parents=True)
        self.work = self.root / "work"
        self.work.mkdir()
        self.hook = "Nothing works yet we start anyway"
        self.ending = "Which roadmap should we choose?"
        (self.pack / "inputs.json").write_text(json.dumps({"hook": self.hook}))
        (self.pack / "edl.json").write_text(json.dumps({"first_word_s": .2}))
        script = self.pack / "script.json"
        script.write_text(json.dumps({"ending": {"type": "question", "line": "end"},
                                      "lines": [{"id": "end", "text": self.ending}]}))
        (self.pack / "manifest.json").write_text(json.dumps({"inputs": [
            {"role": "script", "path": "script.json", "sha256": self.ctx.sha(script)}]}))
        (self.pack / "captions.vtt").write_text("WEBVTT\n\n00:00.000 --> 00:01.600\nA separate spoken caption\n\n"
                                               f"00:01.600 --> 00:02.000\n{self.ending}\n")
        (self.pack / "cut-sheet.md").write_text(self.hook + "\n" + self.ending)
        self.font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 50)
        self.small = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 24)
        self.real_sh = self.ctx.sh
        self.real_ocr = d4.ocr
        self.judged = []

    def movie(self, *, overflow=False, blink=False, follow=False, final_only=False, small_overflow=False):
        opening = Image.new("RGB", (1080, 1920), "black")
        draw = ImageDraw.Draw(opening)
        draw.text((40, 550), self.hook, font=self.font, fill="white")
        draw.text((40, 300), "DAY 01", font=self.small, fill="white")
        draw.text((40, 1100), "A separate spoken caption", font=self.small, fill="white")
        if overflow:
            draw.text((40, 1200), "with seven more words right here now", font=self.font, fill="white")
        if small_overflow:
            draw.text((40, 1450), "with seven more words right here now", font=self.small, fill="white")
        closing = Image.new("RGB", (1080, 1920), "black")
        ImageDraw.Draw(closing).text((40, 550), self.ending, font=self.font, fill="white")
        request = Image.new("RGB", (1080, 1920), "black")
        ImageDraw.Draw(request).text((40, 550), "Follow us for more", font=self.font, fill="white")
        blank = Image.new("RGB", (1080, 1920), "black")
        frames = self.root / "source"
        frames.mkdir()
        for n in range(60):
            image = opening if n < 48 else closing
            if blink and 15 <= n <= 45 and n not in (15, 30, 45):
                image = blank
            if follow and n >= (59 if final_only else 57):
                image = request
            image.save(frames / f"{n:03d}.png")
        subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-framerate", "30", "-i",
                        str(frames / "%03d.png"), "-c:v", "libx264", "-preset", "ultrafast", "-crf", "15",
                        "-pix_fmt", "yuv420p", str(self.pack / "final-9x16.mp4")], check=True,
                       capture_output=True, timeout=60)

    def sh(self, argv, **kw):
        if "tessedit_char_whitelist=0123456789" in argv:
            return Cmd(argv, 0, "01", .001, stdout="01")
        return self.real_sh(argv, **kw)

    def judge(self, images, questions, **kw):
        with Image.open(next(iter(images.values()))) as image:
            size = image.size
        self.judged.append((set(questions), size))
        if min(size) < 280 or max(size) > 1568:
            return None
        answers = {key: .99 for key in questions}
        # Reject an audience request only when supplied in the rendered evidence.
        if "no_begging" in questions and "follow us" in questions["no_begging"]["instructions"].lower():
            answers["no_begging"] = .01
        return answers

    def measure(self):
        def label(*args, **kw):
            return "DAY 01" if str(args[6]).startswith(("dc", "dn")) else self.real_ocr(*args, **kw)

        with patch.object(self.ctx, "sh", side_effect=self.sh), \
                patch.object(d4, "ocr", side_effect=label), \
                patch.object(d4, "speech_onset", return_value=.2), \
                patch.object(d4.daylib, "qc_part", return_value=("QC fixture", True, "")), \
                patch.object(d4.checklib, "jev_noul", side_effect=self.judge):
            return d4.measure(self.ctx, self.work, "v1")

    def test_compliant_portrait_frame_reaches_subject_judgment(self):
        self.movie()
        parts = self.measure()
        self.assertTrue(all(ok for _, ok, _ in parts), parts)
        self.assertTrue(any("subject" in keys for keys, _ in self.judged))

    def test_hook_overflow_below_old_crop_fails(self):
        self.movie(overflow=True)
        parts = self.measure()
        self.assertTrue(any("full rendered hook" in name and not ok for name, ok, _ in parts), parts)

    def test_hook_present_only_at_old_sample_times_fails(self):
        self.movie(blink=True)
        parts = self.measure()
        self.assertTrue(any("full rendered hook" in name and not ok for name, ok, _ in parts), parts)

    def test_smaller_overflow_is_still_part_of_hook(self):
        self.movie(small_overflow=True)
        parts = self.measure()
        self.assertTrue(any("full rendered hook" in name and not ok for name, ok, _ in parts), parts)

    def test_request_in_last_point_one_seconds_fails(self):
        self.movie(follow=True)
        parts = self.measure()
        self.assertTrue(any("no audience engagement request" in name and not ok for name, ok, _ in parts), parts)

    def test_request_only_in_actual_final_frame_fails(self):
        self.movie(follow=True, final_only=True)
        parts = self.measure()
        self.assertTrue(any("no audience engagement request" in name and not ok for name, ok, _ in parts), parts)


if __name__ == "__main__":
    unittest.main()

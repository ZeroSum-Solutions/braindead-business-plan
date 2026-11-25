"""D3 regressions using local OCR and synthetic decoded video; no verifier or remote calls."""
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

spec = importlib.util.spec_from_file_location("d3_acceptance", ENGINE / "08-audit/checks/D3.py")
d3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d3)
FONT = "/System/Library/Fonts/Supplemental/Arial.ttf"


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("tesseract") and Path(FONT).is_file(), "local media tools required")
class D3Acceptance(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        shared = Shared(self.root, "d3-test")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D3")
        self.pack = self.ctx.path(d3.daylib.rel("v1"))
        self.pack.mkdir(parents=True)

    def video(self, image=None, delay=0):
        out = self.pack / "final-9x16.mp4"
        if image is not None:
            png = self.root / "source.png"
            image.save(png)
            inputs = ["-loop", "1", "-i", str(png), "-t", "2", "-r", "30"]
        else:
            blank = Image.new("RGB", (1080, 1920), "black")
            caption = blank.copy()
            ImageDraw.Draw(caption).text((180, 1070), "minimum", fill="white", font=ImageFont.truetype(FONT, 80))
            blank.save(self.root / "blank.png")
            caption.save(self.root / "caption.png")
            sequence = ["ffconcat version 1.0"]
            previous = 0
            for s in (1, 3, 5):
                sequence += ["file blank.png", "option framerate 30", f"duration {s + delay - previous:.6f}",
                             "file caption.png", "option framerate 30", f"duration {1 - delay:.6f}"]
                previous = s + 1
            sequence += ["file blank.png", "option framerate 30", "duration 1", "file blank.png"]
            source = self.root / "frames.txt"
            source.write_text("\n".join(sequence) + "\n")
            inputs = ["-f", "concat", "-safe", "0", "-i", str(source), "-vf", "fps=30", "-t", "7"]
        subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", *inputs, "-c:v", "libx264", "-preset", "ultrafast",
                        "-crf", "18", "-pix_fmt", "yuv420p", str(out)], check=True, capture_output=True)
        return out

    def caption(self, rows, size=80, text="minimum"):
        image = Image.new("RGB", (1080, 1920), "black")
        draw = ImageDraw.Draw(image)
        for y in rows:
            draw.text((180, y), text, fill="white", font=ImageFont.truetype(FONT, size))
        self.video(image)
        return d3.caption_parts(self.ctx, "v1", [(0, 2, [text])], self.root)

    def part(self, parts, name):
        return next(p for p in parts if name in p[0])

    def test_duplicate_caption_above_search_band_fails_safe_zone(self):
        parts = self.caption([1070, 700])
        self.assertFalse(self.part(parts, "safe zone")[1], parts)

    def test_disconnected_dots_belong_to_one_large_font_line(self):
        parts = self.caption([1070])
        self.assertTrue(self.part(parts, "56 px")[1], parts)
        self.assertTrue(self.part(parts, "two caption rows")[1], parts)

    def test_small_font_still_fails(self):
        self.assertFalse(self.part(self.caption([1070], size=40), "56 px")[1])

    def test_font_metrics_distinguish_55_and_56_px_with_the_same_ink_height(self):
        for size in (55, 56):
            with self.subTest(size=size):
                parts = self.caption([1070], size=size)
                self.assertEqual(self.part(parts, "56 px")[1], size >= 56, parts)

    def test_rendered_word_substitution_fails_word_error_limits(self):
        image = Image.new("RGB", (1080, 1920), "black")
        ImageDraw.Draw(image).text((180, 1070), "We can skip now.", fill="white", font=ImageFont.truetype(FONT, 64))
        self.video(image)
        cs, read = [(0, 2, ["We can ship now."])], {}
        parts = d3.caption_parts(self.ctx, "v1", cs, self.root, rendered_text=read)
        error = self.part(parts, "WER 2%")
        self.assertFalse(error[1], parts)
        self.assertIn("25.000%", error[2])
        heard = {"text": "We can ship now.", "words": [{"w": w, "s": .1 + .3 * i, "e": .3 + .3 * i}
                                                              for i, w in enumerate(("we", "can", "ship", "now"))]}
        speech = d3.speech_parts("v1", cs, heard, {0: (0, 2)}, read)
        self.assertTrue(speech[0][1], speech)
        self.assertFalse(self.part(speech, "independently read")[1], speech)

    def test_rendered_word_error_keeps_the_two_percent_boundary(self):
        words = [f"word{i}" for i in range(50)]
        cs = [(0, 10, [" ".join(words)])]
        heard = {"text": " ".join(words), "words": [{"w": w, "s": .1 * i, "e": .1 * i + .09} for i, w in enumerate(words)]}
        for errors in (1, 2):
            with self.subTest(errors=errors):
                read = {0: " ".join(["different"] * errors + words[errors:])}
                parts = d3.speech_parts("v1", cs, heard, {0: (0, 10)}, read)
                self.assertEqual(self.part(parts, "independently read")[1], errors == 1, parts)

    def test_three_rendered_lines_still_fail(self):
        self.assertFalse(self.part(self.caption([1010, 1090, 1170]), "two caption rows")[1])

    def test_webvtt_voice_classes_entities_and_adjacent_spans_match_visible_text(self):
        self.pack.joinpath("edl.json").write_text(json.dumps({"words": [{"w": "minimum", "s": 0, "e": .9}]}))
        cs = d3.cues("WEBVTT\n\n00:00.000 --> 00:00.900\n<v Narrator><c.em>mini</c><c>m&#117;m</c></v>\n")
        self.assertTrue(d3.caption_file_parts(self.ctx, "v1", cs)[0][1])
        self.assertEqual(d3.norm(" ".join(cs[0][2])), ["minimum"])
        self.video(Image.new("RGB", (1080, 1920), "black"))
        # Inspect the expectation passed to the real OCR boundary, without requiring visible tags in the image.
        from verify import capmeasure
        with patch.object(capmeasure, "_ocr", wraps=capmeasure._ocr) as ocr:
            d3.caption_parts(self.ctx, "v1", cs, self.root)
        self.assertEqual(ocr.call_args.args[3], "minimum")

    def timing(self, delay):
        video = self.video(delay=delay)
        vtt = "WEBVTT\n\n" + "\n\n".join(f"00:0{s}.000 --> 00:0{s + 1}.000\nminimum" for s in (1, 3, 5)) + "\n"
        for version in ("v1", "v2"):
            pack = self.ctx.path(d3.daylib.rel(version))
            pack.mkdir(exist_ok=True)
            if version != "v1":
                pack.joinpath("final-9x16.mp4").symlink_to(video)
            pack.joinpath("captions.vtt").write_text(vtt)
        heard = {"text": "Minimum. Minimum. Minimum.", "words": [{"w": "minimum", "s": s, "e": s + .8} for s in (1, 3, 5)]}
        with patch.object(d3, "transcribe", return_value=heard), patch.object(d3.daylib, "qc_part", return_value=("qc", True, "")), \
                patch.object(d3.daylib, "qc_for", return_value={}), patch.object(d3, "caption_file_parts", return_value=[]):
            result = d3.run(self.ctx)
        return [p for p in result["parts"] if "median 80 ms" in p["name"]]

    def test_300ms_render_delay_fails_despite_correct_vtt_and_midpoints(self):
        parts = self.timing(.3)
        self.assertEqual(len(parts), 2)
        self.assertTrue(all(not p["ok"] for p in parts), parts)
        self.assertTrue(all("3/3 rendered onsets" in p["detail"] and "median 0.3" in p["detail"] for p in parts), parts)

    def test_on_time_render_passes_independent_timing(self):
        parts = self.timing(0)
        self.assertEqual(len(parts), 2)
        self.assertTrue(all(p["ok"] for p in parts), parts)

    def test_distinct_adjacent_captions_keep_separate_rendered_onsets(self):
        texts = ["We can ship now.", "We can skip now.", "We can ship now."]
        Image.new("RGB", (1080, 1920), "black").save(self.root / "blank.png")
        sequence = ["ffconcat version 1.0", "file blank.png", "option framerate 30", "duration 1"]
        for n, text in enumerate(texts):
            image = Image.new("RGB", (1080, 1920), "black")
            ImageDraw.Draw(image).text((180, 1070), text, fill="white", font=ImageFont.truetype(FONT, 64))
            image.save(self.root / f"cue{n}.png")
            sequence += [f"file cue{n}.png", "option framerate 30", "duration 1"]
        sequence += ["file blank.png", "option framerate 30", "duration 1", "file blank.png"]
        source = self.root / "frames.txt"
        source.write_text("\n".join(sequence) + "\n")
        subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(source),
                        "-vf", "fps=30", "-t", "5", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "18", "-pix_fmt", "yuv420p",
                        str(self.pack / "final-9x16.mp4")], check=True, capture_output=True)
        cs = [(n + 1, n + 2, [text]) for n, text in enumerate(texts)]
        samples = {}
        d3.caption_parts(self.ctx, "v1", cs, self.root, samples)
        spans = d3.rendered_spans(self.ctx, "v1", cs, self.root, samples)
        self.assertEqual(len(spans), 3, spans)
        for n in range(3):
            self.assertAlmostEqual(spans[n][0], n + 1, places=2)
            self.assertAlmostEqual(spans[n][1], n + 2, places=2)
        heard = {"text": " ".join(texts), "words": [{"w": w, "s": n + 1 + .2 * i, "e": n + 1.2 + .2 * i}
                                                          for n, text in enumerate(texts) for i, w in enumerate(d3.norm(text))]}
        parts = d3.speech_parts("v1", cs, heard, spans, dict(enumerate(texts)))
        self.assertTrue(self.part(parts, "median 80 ms")[1], parts)

    def test_unreadable_frame_timestamps_fail_closed(self):
        with patch.object(self.ctx, "sh", return_value=Cmd([], 1, "decode failed", 0)):
            with self.assertRaises(d3.checklib.MeasureError):
                d3.rendered_spans(self.ctx, "v1", [(0, 1, ["minimum"])], self.root, {0: (180, 1070, 500, 1150)})

    def test_markup_does_not_hide_wrong_words_or_six_ms_drift(self):
        self.pack.joinpath("edl.json").write_text(json.dumps({"words": [{"w": "minimum", "s": 0, "e": .9}]}))
        for cue in [(0, .9, ["<c>maximum</c>"]), (.006, .9, ["<c>minimum</c>"])]:
            with self.subTest(cue=cue):
                self.assertFalse(d3.caption_file_parts(self.ctx, "v1", [cue])[0][1])


if __name__ == "__main__":
    unittest.main()

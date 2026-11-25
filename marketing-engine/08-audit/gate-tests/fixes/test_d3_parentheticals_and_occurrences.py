"""D3 speech and full-frame occurrence regressions; no verifier or remote calls."""
import json
import shutil
import subprocess
import tempfile
import unittest
import wave
from pathlib import Path
from unittest.mock import patch

from PIL import Image, ImageDraw, ImageFont

from test_d3_acceptance import d3, FONT
from verify.ctx import Cmd, Ctx, Shared


class D3SpokenParentheticals(unittest.TestCase):
    def transcribe(self, text):
        from cut import common

        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            shared = Shared(root, "d3-parentheticals")
            self.addCleanup(shared.close)
            ctx = Ctx(shared, "D3")
            python = root / "python"

            def command(argv, **kw):
                if argv[0] == "ffmpeg":
                    with wave.open(argv[-1], "wb") as audio:
                        audio.setparams((1, 2, 16000, 0, "NONE", "not compressed"))
                        audio.writeframes(b"\0\0" * 160000)
                elif argv[0] == "whisper-cli":
                    Path(argv[argv.index("-of") + 1] + ".txt").write_text(text)
                elif argv[0] == str(python):
                    words = json.loads(Path(argv[-2]).read_text())["chunks"][0]["words"]
                    spans = [[.2 * i, .15 + .2 * i] for i in range(len(words))]
                    Path(argv[-1]).write_text(json.dumps({"chunks": [{"words": spans}]}))
                else:
                    raise AssertionError("unexpected command")
                return Cmd(argv, 0, "", 0)

            with patch.object(d3, "ctc_runtime", return_value=(python, root)), \
                    patch.object(common, "whisper_model", return_value=root / "model"), \
                    patch.object(ctx, "sh", side_effect=command):
                return d3.transcribe(ctx, "v1", root)

    def parts(self, heard, caption):
        return d3.speech_parts("v1", [(0., 3., [caption])], heard, {0: (0., 3.)}, {0: caption})

    def test_omitted_spoken_parenthetical_fails_wer_and_final_sentence(self):
        for text in ("We can ship (after review).", "We can ship [after review]."):
            with self.subTest(text=text):
                heard = self.transcribe(text)
                parts = self.parts(heard, "We can ship.")
                self.assertFalse(parts[0][1], parts)
                self.assertFalse(parts[2][1], parts)
                self.assertFalse(parts[3][1], parts)

    def test_complete_spoken_parenthetical_passes(self):
        heard = self.transcribe("We can ship (after review).")
        parts = self.parts(heard, "We can ship after review.")
        self.assertTrue(all(p[1] for p in parts), parts)

    def test_explicit_non_speech_annotations_do_not_become_reference_words(self):
        heard = self.transcribe("[MUSIC] We can ship (after review). (APPLAUSE) [BLANK_AUDIO]")
        parts = self.parts(heard, "We can ship after review.")
        self.assertTrue(all(p[1] for p in parts), parts)


class D3FullFrameAssociations(unittest.TestCase):
    def test_adjacent_occurrences_on_one_row_are_both_found(self):
        lines = [[(word, (i * 60, 100, i * 60 + 50, 140))
                  for i, word in enumerate(["We", "can", "ship", "now"] * 2)]]
        self.assertEqual(d3.matching_lines(lines, "We can ship now"), {0})

    def test_unrelated_rows_are_not_absorbed_by_a_fuzzy_caption_window(self):
        lines = [[("ship", (180, 100, 300, 150))],
                 [("We", (180, 1080, 260, 1130)), ("can", (280, 1080, 360, 1130)),
                  ("ship", (380, 1080, 490, 1130)), ("now", (510, 1080, 620, 1130))]]
        self.assertEqual(d3.matching_lines(lines, "We can ship now"), {1})


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("tesseract") and Path(FONT).is_file(), "local media tools required")
class D3FullFrameOccurrences(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        shared = Shared(self.root, "d3-occurrences")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D3")
        self.pack = self.ctx.path(d3.daylib.rel("v1"))
        self.pack.mkdir(parents=True)

    def parts(self, duplicate=False, stagger=False, size=64, fill="white", unrelated=False):
        image = Image.new("RGB", (1080, 1920), "black")
        draw = ImageDraw.Draw(image)
        draw.text((180, 1070), "We can ship now", fill="white", font=ImageFont.truetype(FONT, 64))
        if duplicate:
            for i, word in enumerate(("We", "can", "ship", "now")):
                draw.text((500 if stagger and i % 2 else 180, 100 + 220 * i), word,
                          fill=fill, font=ImageFont.truetype(FONT, size))
        if unrelated:
            draw.text((180, 100), "ship", fill="white", font=ImageFont.truetype(FONT, 64))
        source = self.root / "source.png"
        image.save(source)
        subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-loop", "1", "-i", str(source),
                        "-t", "2", "-r", "10", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "0",
                        "-pix_fmt", "yuv420p", str(self.pack / "final-9x16.mp4")], check=True, capture_output=True)
        return d3.caption_parts(self.ctx, "v1", [(0., 2., ["We can ship now"])], self.root)

    def test_duplicate_split_across_four_spaced_rows_fails_safe_zone_and_line_count(self):
        for stagger in (False, True):
            with self.subTest(stagger=stagger):
                parts = self.parts(duplicate=True, stagger=stagger)
                self.assertFalse(parts[0][1], parts)
                self.assertFalse(parts[3][1], parts)
                self.assertFalse(parts[5][1], parts)

    def test_every_fragmented_occurrence_is_measured_for_font_and_contrast(self):
        parts = self.parts(duplicate=True, size=40, fill=(118, 118, 118))
        self.assertFalse(parts[1][1], parts)
        self.assertFalse(parts[2][1], parts)

    def test_safe_caption_passes_with_unrelated_text_above_the_band(self):
        parts = self.parts(unrelated=True)
        self.assertTrue(all(p[1] for p in parts), parts)


if __name__ == "__main__":
    unittest.main()

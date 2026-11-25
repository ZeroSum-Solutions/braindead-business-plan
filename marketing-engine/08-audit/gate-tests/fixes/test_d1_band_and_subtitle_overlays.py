"""D1 separates caption occurrences and inspects every optional subtitle overlay."""
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Cmd, Ctx, Shared


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


d1 = load("d1_band_subtitles", ENGINE / "08-audit/checks/D1.py")
mixed = load("d1_mixed_fixture", Path(__file__).with_name("test_d1_mixed_caption_and_scene.py"))


class D1BandOccurrences(unittest.TestCase):
    def scan(self, words, **kwargs):
        fixture = mixed.D1MixedCaptionAndScene()
        self.addCleanup(fixture.doCleanups)
        return fixture.scan(words, **kwargs)

    def test_captured_app_lettering_inside_or_outside_band_passes(self):
        for text in ("Canva", "CapCut"):
            for y in (100, 2050, 2380):
                with self.subTest(text=text, y=y):
                    result, inspected = self.scan(((text, 300, y, 240, 80), mixed.CAPTION))
                    self.assertTrue(result[1], result)
                    self.assertEqual(inspected, [mixed.CAPTION_BOXES])

    def test_scene_lettering_with_nonbrand_caption_passes(self):
        words = (("Canva", 300, 2050, 240, 80), ("Welcome", 600, 2200, 500, 120))
        boxes = ((600, 2200, 1100, 2320),)
        result, inspected = self.scan(words, cue="Welcome", expected=boxes)
        self.assertTrue(result[1], result)
        self.assertEqual(inspected, [boxes])

    def test_in_band_remainder_still_needs_positive_scene_evidence(self):
        words = (("Canva", 300, 2050, 240, 80), mixed.CAPTION)
        for scene in ("watermark", "uncertain"):
            with self.subTest(scene=scene):
                self.assertFalse(self.scan(words, scene=scene)[0][1])

    def test_in_band_credit_cannot_borrow_caption_exemption(self):
        words = (("Made with CapCut", 300, 2050, 800, 80), mixed.CAPTION)
        self.assertFalse(self.scan(words)[0][1])

    def test_remaining_lettering_needs_scene_evidence_even_without_a_brand(self):
        words = (("Toolbar", 300, 2050, 240, 80), mixed.CAPTION)
        self.assertTrue(self.scan(words)[0][1])
        for scene in ("watermark", "uncertain"):
            with self.subTest(scene=scene):
                self.assertFalse(self.scan(words, scene=scene)[0][1])

    def test_ambiguous_duplicate_caption_is_not_arbitrarily_exempted(self):
        words = (mixed.CAPTION, ("Canva", 700, 2350, 200, 120))
        self.assertFalse(self.scan(words)[0][1])


class D1SubtitleOverlays(unittest.TestCase):
    def scan(self, codecs=("mov_text",), *, marked=(), failed=None, incomplete=None,
             native="", ocr=None, verdict=None, text_decode_ok=True):
        with tempfile.TemporaryDirectory(prefix="d1-subtitle-test-") as tmp:
            root = Path(tmp)
            shared = Shared(root, "d1-subtitles")
            self.addCleanup(shared.close)
            ctx = Ctx(shared, "D1")
            decoded, inspected = [], []

            def sh(argv, **kwargs):
                if argv[0] == "ffprobe":
                    return Cmd(argv, 0, '{"streams": [{"nb_read_frames": "3"}]}', 0)
                if argv[0] == "ffmpeg":
                    target = str(argv[-1])
                    if "%" in target:
                        filters = " ".join(argv)
                        track = next((i for i in range(len(codecs))
                                      if f"si={i}" in filters or f"[0:s:{i}]" in filters), None)
                        decoded.append(track)
                        if track == failed and failed is not None:
                            return Cmd(argv, 1, "subtitle rendering failed", 0)
                        for i in range(2 if track == incomplete and incomplete is not None else 3):
                            text = "Made with CapCut" if track in marked else ocr if track is not None and ocr else ""
                            Path(target % i).write_text(text)
                    elif Path(target).suffix == ".vtt":
                        Path(target).write_text(native)
                        return Cmd(argv, 0 if text_decode_ok else 1, "", 0)
                    else:
                        Path(target).write_text("")
                    return Cmd(argv, 0, "", 0)
                if argv[0] == d1.TESS:
                    return Cmd(argv, 0, Path(argv[1]).read_text(), 0)
                raise AssertionError("unexpected measurement command")

            def check(png, caption="", **kwargs):
                inspected.append((png.stem, png.read_text()))
                if kwargs.get("scene_text"):
                    return "uncertain"
                if verdict is not None and ("-subtitle-" in png.parent.name or "-subtitle-" in png.name):
                    return verdict
                return "watermark" if png.read_text() else "clean"

            streams = [{"codec_type": "video"}] + [
                {"codec_type": "subtitle", "codec_name": codec, "disposition": {"default": 0}}
                for codec in codecs]
            probe = {"format": {"duration": "20"}, "streams": streams}
            visual = SimpleNamespace(ready=True, detail="controlled subtitle inspection", check=check)
            with patch.object(d1.checklib, "probe", return_value=probe), patch.object(ctx, "sh", side_effect=sh):
                result = d1.watermark_part(ctx, "v1", root, visual)
            return result, decoded, inspected

    def test_clean_text_and_bitmap_subtitle_tracks_are_scanned(self):
        for codecs in (("mov_text",), ("ass",), ("hdmv_pgs_subtitle",), ("mov_text", "mov_text")):
            with self.subTest(codecs=codecs):
                result, decoded, inspected = self.scan(codecs)
                self.assertTrue(result[1], result)
                self.assertEqual(decoded, [None, *range(len(codecs))])
                self.assertEqual(len(inspected), 15 * (len(codecs) + 1))

    def test_watermark_in_nondefault_subtitle_is_rejected(self):
        for codec in ("mov_text", "ass", "hdmv_pgs_subtitle"):
            with self.subTest(codec=codec):
                result, decoded, inspected = self.scan((codec, codec), marked=(1,))
                self.assertFalse(result[1], result)
                self.assertIn(1, decoded)
                self.assertTrue(any(stem == "000002" and text for stem, text in inspected))

    def test_missing_renderer_and_incomplete_render_fail_closed(self):
        for options in ({"failed": 0}, {"incomplete": 0}):
            with self.subTest(options=options):
                result, decoded, _ = self.scan(**options)
                self.assertFalse(result[1], result)
                self.assertIn(0, decoded)
                self.assertIn("incomplete", result[2])

    def test_native_dialogue_exemption_is_bound_to_cue_time_text_and_pixels(self):
        cue = "WEBVTT\n\n00:00:00.000 --> 00:00:01.000\nCanva\n"
        self.assertTrue(self.scan(native=cue, ocr="Canva", verdict="clean")[0][1])
        cases = ({"native": cue.replace("00:00:00.000", "00:00:00.500")},
                 {"native": cue.replace("Canva", "Other dialogue")}, {"ocr": "Canva\nCanva"},
                 {"native": cue.replace("Canva", "Made with Canva"), "ocr": "Made with Canva"},
                 {"verdict": "watermark"}, {"verdict": "uncertain"}, {"text_decode_ok": False})
        for options in cases:
            with self.subTest(options=options):
                args = {"native": cue, "ocr": "Canva", "verdict": "clean", **options}
                self.assertFalse(self.scan(**args)[0][1])


class D1RealSubtitleRendering(unittest.TestCase):
    def scan(self, text):
        renderer = os.environ.get("FFMPEG_SUBTITLE_RENDERER", shutil.which("ffmpeg") or "")
        if not renderer or not shutil.which("ffprobe") or not Path(d1.TESS).is_file():
            self.skipTest("ffmpeg, ffprobe and tesseract required")
        filters = subprocess.run([renderer, "-hide_banner", "-filters"], capture_output=True, text=True, check=True)
        if " subtitles " not in filters.stdout:
            self.skipTest("subtitle-capable ffmpeg required")
        from PIL import Image
        with tempfile.TemporaryDirectory(prefix="d1-real-subtitle-") as tmp:
            root = Path(tmp) / "movie's ,[]; folder"
            root.mkdir()
            shared = Shared(root, "d1-real-subtitles")
            self.addCleanup(shared.close)
            ctx = Ctx(shared, "D1")
            final = ctx.path(d1.daylib.rel("v1", "final-9x16.mp4"))
            final.parent.mkdir(parents=True)
            subtitles = root / "dialogue.srt"
            subtitles.write_text("1\n00:00:00,000 --> 00:00:00,200\n" + text + "\n")
            subprocess.run([renderer, "-nostdin", "-v", "error", "-f", "lavfi", "-i",
                            "color=c=black:s=1080x1920:r=30:d=0.2", "-i", str(subtitles),
                            "-c:v", "libx264", "-preset", "ultrafast", "-c:s", "mov_text", str(final)],
                           check=True, capture_output=True, timeout=30)
            execute, visible, recognized = ctx.sh, set(), set()

            def sh(argv, **kwargs):
                if argv[0] == d1.TESS:
                    result = execute(argv, **kwargs)
                    if Path(argv[1]).stem.isdigit() and text in result.out:
                        recognized.add(int(Path(argv[1]).stem))
                    return result
                if argv[0] == "ffmpeg":
                    argv = [renderer, *argv[1:]]
                return execute(argv, **kwargs)

            def check(png, caption="", **kwargs):
                if png.stem.isdigit():
                    with Image.open(png) as image:
                        if image.convert("L").getextrema()[1] > 100:
                            visible.add(int(png.stem))
                return "uncertain" if kwargs.get("scene_text") else "clean"

            visual = SimpleNamespace(ready=True, detail="controlled pixel inspection", check=check)
            with patch.object(ctx, "sh", side_effect=sh):
                result = d1.watermark_part(ctx, "v1", root, visual)
            self.assertEqual(visible, set(range(6)))
            self.assertEqual(recognized, set(range(6)))
            return result

    def test_mov_text_dialogue_is_visible_to_ocr_and_visual_inspection(self):
        result = self.scan("Hello from the team")
        self.assertTrue(result[1], result)

    def test_mov_text_credit_is_rejected_after_rendering(self):
        result = self.scan("Made with CapCut")
        self.assertFalse(result[1], result)
        self.assertIn("subtitle-0", result[2])
        self.assertIn("visual hits ['frame", result[2])

    def test_native_timed_dialogue_can_name_an_editing_tool(self):
        for text in ("Canva", "We edited in Canva"):
            with self.subTest(text=text):
                result = self.scan(text)
                self.assertTrue(result[1], result)


if __name__ == "__main__":
    unittest.main()

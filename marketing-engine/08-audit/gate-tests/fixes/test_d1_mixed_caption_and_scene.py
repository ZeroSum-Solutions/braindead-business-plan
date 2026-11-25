"""Timed brand captions and captured UI must be validated as separate occurrences."""
import importlib.util
import json
import sys
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("d1_mixed", ENGINE / "08-audit/checks/D1.py")
d1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d1)

CAPTION = ("Canva", 600, 2200, 360, 120)
UI = ("Canva", 60, 100, 240, 80)
CAPTION_BOXES = ((600, 2200, 960, 2320),)


def layout(words):
    rows = ["level\tleft\ttop\twidth\theight\tconf\ttext", "1\t0\t0\t2160\t3840\t-1\t"]
    rows.extend(f"5\t{x}\t{y}\t{w}\t{h}\t96\t{text}" for text, x, y, w, h in words)
    return "\n".join(rows)


class D1MixedCaptionAndScene(unittest.TestCase):
    def scan(self, words=(UI, CAPTION), *, cue="Canva", start=0, scene="clean", verdict="clean",
             expected=CAPTION_BOXES, tsv_ok=True, ocr=None):
        with tempfile.TemporaryDirectory(prefix="d1-mixed-") as tmp:
            root = Path(tmp)
            shared = Shared(root, "d1-mixed")
            self.addCleanup(shared.close)
            ctx = Ctx(shared, "D1")
            if cue is not None:
                path = ctx.path(d1.daylib.rel("v1", "captions.vtt"))
                path.parent.mkdir(parents=True)
                path.write_text(f"WEBVTT\n\n00:00:0{start}.000 --> 00:00:03.000\n{cue}\n")
            inspected = []

            def check(png, caption="", *, scene_text="", caption_boxes=()):
                if not png.stem.isdigit():
                    return "clean"
                if not scene_text:
                    return verdict
                inspected.append(caption_boxes)
                # A real caption cannot serve as scene evidence; exempt only its proven location.
                return scene if tuple(caption_boxes) == expected else "uncertain"

            def sh(argv, **kwargs):
                if argv[0] == "ffprobe":
                    return Cmd(argv, 0, '{"streams": [{"nb_read_frames": "1"}]}', 0)
                if argv[0] == "ffmpeg":
                    target = str(argv[-1])
                    Path(target % 0 if "%" in target else target).write_bytes(b"frame fixture")
                    return Cmd(argv, 0, "", 0)
                if argv[0] == d1.TESS:
                    if not Path(argv[1]).stem.isdigit():
                        return Cmd(argv, 0, "", 0)
                    if "tsv" in argv:
                        return Cmd(argv, 0 if tsv_ok else 1, layout(words), 0)
                    text = "\n".join(word[0] for word in words) if ocr is None else ocr
                    return Cmd(argv, 0, text, 0)
                raise AssertionError("unexpected media command")

            visual = SimpleNamespace(ready=True, detail="controlled occurrence inspection", check=check)
            probe = {"format": {"duration": "20"}, "streams": [{"codec_type": "video"}]}
            with patch.object(d1.checklib, "probe", return_value=probe), patch.object(ctx, "sh", side_effect=sh):
                result = d1.watermark_part(ctx, "v1", root, visual)
            return result, inspected

    def test_timed_canva_caption_and_captured_canva_ui_pass(self):
        result, inspected = self.scan()
        self.assertTrue(result[1], result)
        self.assertEqual(inspected, [CAPTION_BOXES])

    def test_all_remaining_brands_need_scene_evidence(self):
        for words in ((UI, ("CapCut", 100, 400, 300, 100), CAPTION),
                      (("CapCut", 100, 400, 300, 100), CAPTION)):
            with self.subTest(words=words):
                self.assertTrue(self.scan(words)[0][1])
                for scene in ("watermark", "uncertain"):
                    self.assertFalse(self.scan(words, scene=scene)[0][1])

    def test_multiword_caption_occurrence_has_one_complete_box(self):
        words = (("Getty", 60, 100, 240, 80), ("Images", 320, 100, 300, 80),
                 ("Getty", 600, 2200, 240, 120), ("Images", 860, 2200, 300, 120))
        boxes = ((600, 2200, 1160, 2320),)
        result, inspected = self.scan(words, cue="Getty Images", expected=boxes)
        self.assertTrue(result[1], result)
        self.assertEqual(inspected, [boxes])

    def test_caption_alone_needs_no_scene_exemption(self):
        result, inspected = self.scan((CAPTION,))
        self.assertTrue(result[1], result)
        self.assertEqual(inspected, [])

    def test_detached_duplicate_is_not_hidden_by_valid_caption(self):
        words = (UI, CAPTION, ("Canva", 1900, 3000, 200, 80))
        for scene in ("watermark", "uncertain"):
            with self.subTest(scene=scene):
                self.assertFalse(self.scan(words, scene=scene)[0][1])

    def test_general_visual_failure_still_fails(self):
        for verdict in ("watermark", "uncertain"):
            with self.subTest(verdict=verdict):
                self.assertFalse(self.scan(verdict=verdict)[0][1])

    def test_unproven_caption_cannot_be_exempted_from_scene_inspection(self):
        cases = ({"cue": None}, {"start": 2}, {"cue": "Other text"}, {"tsv_ok": False},
                 {"words": (UI, ("Canva", 600, 2200, 150, 40))},
                 {"words": (UI, CAPTION, ("Canva", 700, 2350, 200, 120))},
                 {"ocr": "Canva\nCanva\nCanva"})
        for case in cases:
            with self.subTest(case=case):
                self.assertFalse(self.scan(**case)[0][1])

    def test_credit_is_rejected_even_with_matching_caption(self):
        words = (UI, ("Made with Canva", 600, 2200, 800, 120))
        self.assertFalse(self.scan(words, cue="Made with Canva")[0][1])

    def test_scene_prompt_and_cache_bind_exact_caption_boxes(self):
        from PIL import Image
        with tempfile.TemporaryDirectory(prefix="d1-mixed-prompt-") as tmp:
            root = Path(tmp)
            shared = Shared(root, "d1-mixed-prompt")
            self.addCleanup(shared.close)
            visual = object.__new__(d1.LogoAudit)
            visual.ctx, visual.ready, visual.cache = Ctx(shared, "D1"), True, {}
            visual.deadline = time.monotonic() + 60
            png = root / "frame.png"
            Image.new("RGB", (2160, 3840), "black").save(png)
            response = {"message": {"content": json.dumps({"verdict": "clean"})}}
            with patch.object(visual, "post", return_value=response) as post:
                for boxes in (CAPTION_BOXES, CAPTION_BOXES, ()):
                    self.assertEqual(visual.check(png, scene_text="Canva\nCanva", caption_boxes=boxes), "clean")
            self.assertEqual(post.call_count, 2)
            prompt = post.call_args_list[0].args[1]["messages"][0]["content"]
            self.assertIn(json.dumps(CAPTION_BOXES), prompt)
            self.assertIn("outside", prompt.lower())
            self.assertIn("plain caption text is not scene evidence", prompt)


if __name__ == "__main__":
    unittest.main()

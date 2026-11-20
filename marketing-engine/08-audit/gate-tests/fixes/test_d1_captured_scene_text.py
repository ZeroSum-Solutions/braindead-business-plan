"""OCR brand candidates need scene evidence; fixtures and commands stay temporary."""
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("d1_scene_text", ENGINE / "08-audit/checks/D1.py")
d1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d1)


class D1CapturedSceneText(unittest.TestCase):
    def scan(self, location, *, text="Canva", scene="clean", verdict="clean", ocr_ok=True):
        with tempfile.TemporaryDirectory(prefix="d1-scene-") as tmp:
            root = Path(tmp)
            shared = Shared(root, "d1-scene")
            self.addCleanup(shared.close)
            ctx = Ctx(shared, "D1")
            inspected = set()

            def target(png):
                return png.stem == "000002" if location == "frame" else png.name == "v1-tl-1.0.png"

            def check(png, caption="", *, scene_text=""):
                inspected.add(png.name)
                if target(png):
                    return scene if scene_text else verdict
                return "clean"

            def sh(argv, **kwargs):
                if argv[0] == "ffprobe":
                    return Cmd(argv, 0, '{"streams": [{"nb_read_frames": "3"}]}', 0)
                if argv[0] == "ffmpeg":
                    out = str(argv[-1])
                    paths = [Path(out % i) for i in range(3)] if "%" in out else [Path(out)]
                    for path in paths:
                        path.write_bytes(b"frame fixture")
                    return Cmd(argv, 0, "", 0)
                if argv[0] == d1.TESS:
                    png = Path(argv[1])
                    return Cmd(argv, 0 if ocr_ok or not target(png) else 1,
                               text if target(png) else "", 0)
                raise AssertionError("unexpected media command")

            visual = SimpleNamespace(ready=True, detail="controlled scene inspection", check=check)
            probe = {"format": {"duration": "20"}, "streams": [{"codec_type": "video"}]}
            with patch.object(d1.checklib, "probe", return_value=probe), patch.object(ctx, "sh", side_effect=sh):
                result = d1.watermark_part(ctx, "v1", root, visual)
            return result, inspected

    def test_captured_app_title_and_signage_clear_in_both_loops(self):
        for location in ("corner", "frame"):
            for text in ("Canva", "Getty Images"):
                with self.subTest(location=location, text=text):
                    result, inspected = self.scan(location, text=text)
                    self.assertTrue(result[1], result)
                    self.assertEqual(len(inspected), 15)  # All 12 crops and all three frames.

    def test_general_clean_verdict_cannot_clear_detached_brand(self):
        for location in ("corner", "frame"):
            with self.subTest(location=location):
                self.assertFalse(self.scan(location, scene="watermark")[0][1])

    def test_unknown_scene_context_cannot_clear_ocr_candidate(self):
        for location in ("corner", "frame"):
            for scene in ("uncertain", "", False):
                with self.subTest(location=location, scene=scene):
                    self.assertFalse(self.scan(location, scene=scene)[0][1])

    def test_tool_credit_is_not_exempted_by_scene_verdict(self):
        for location in ("corner", "frame"):
            with self.subTest(location=location):
                self.assertFalse(self.scan(location, text="Made with Canva Templates")[0][1])

    def test_scene_text_cannot_hide_another_overlay_or_visual_failure(self):
        for location in ("corner", "frame"):
            for verdict in ("watermark", "uncertain"):
                with self.subTest(location=location, verdict=verdict):
                    self.assertFalse(self.scan(location, verdict=verdict)[0][1])

    def test_failed_ocr_cannot_be_exempted_as_scene_text(self):
        for location in ("corner", "frame"):
            with self.subTest(location=location):
                self.assertFalse(self.scan(location, ocr_ok=False)[0][1])

    def test_scene_inspection_cannot_reuse_general_clean_cache(self):
        from PIL import Image
        with tempfile.TemporaryDirectory(prefix="d1-scene-cache-") as tmp:
            root = Path(tmp)
            shared = Shared(root, "d1-scene-cache")
            self.addCleanup(shared.close)
            ctx = Ctx(shared, "D1")
            png = root / "frame.png"
            Image.new("RGB", (1080, 1920), "black").save(png)
            replies = [{"capabilities": ["vision"]}] + [
                {"message": {"content": json.dumps({"verdict": v})}}
                for v in ("clean", "watermark", "watermark", "clean", "watermark")]
            with patch.object(d1.LogoAudit, "post", side_effect=replies):
                visual = d1.LogoAudit(ctx, root)
                self.assertTrue(visual.ready)
                self.assertEqual(visual.check(png), "clean")
                self.assertEqual(visual.check(png, scene_text="Canva"), "watermark")
                self.assertEqual(visual.check(png), "clean")
                self.assertEqual(visual.check(png, scene_text="Canva"), "watermark")

    def test_scene_mode_must_detect_planted_logo(self):
        with tempfile.TemporaryDirectory(prefix="d1-scene-control-") as tmp:
            shared = Shared(Path(tmp), "d1-scene-control")
            self.addCleanup(shared.close)
            replies = [{"capabilities": ["vision"]}] + [
                {"message": {"content": json.dumps({"verdict": v})}}
                for v in ("clean", "watermark", "clean")]
            with patch.object(d1.LogoAudit, "post", side_effect=replies):
                self.assertFalse(d1.LogoAudit(Ctx(shared, "D1"), Path(tmp)).ready)


if __name__ == "__main__":
    unittest.main()

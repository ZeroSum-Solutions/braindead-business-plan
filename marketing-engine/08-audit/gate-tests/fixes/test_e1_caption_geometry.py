"""Caption bounds use every OCR confidence and independent, complete visual placement evidence."""
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("e1_geometry", ENGINE / "08-audit/checks/E1.py")
e1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(e1)


class CaptionGeometryTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="e1-geometry-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "geometry-test")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "E1")
        self.base = self.ctx.O / "product"
        self.base.mkdir(parents=True)
        (self.base / "scenes.json").write_text(json.dumps({"formats": {"16x9": {"scenes": [
            {"id": "hook", "kind": "hook", "dur": 1, "headline": "Headline", "support": "Support"}]}}}))
        self.rows = [("Headline", 200, 200, 95, True), ("Support", 200, 300, 95, True)]
        self.bounds = True
        self.omit = set()
        self.requests = []

    def scan(self):
        owner = self
        class Judge:
            detail = "controlled caption measurement"
            def check(self, image, edits):
                owner.requests.append(edits)
                measured = {k: True for k in edits}
                measured["caption_bounds"] = owner.bounds
                for i, row in enumerate(owner.rows):
                    measured[f"caption_line_{i}"] = row[4]
                return {"watermark": False, "edits": {k: v for k, v in measured.items() if k not in owner.omit}}

        def command(argv, **kw):
            if argv[0] == "ffmpeg":
                Path(argv[-1]).write_bytes(b"simulated frame")
                return Cmd(argv, 0, "", 0)
            header = "level\tpage_num\tblock_num\tpar_num\tline_num\tword_num\tleft\ttop\twidth\theight\tconf\ttext"
            rows = [f"5\t1\t{i}\t1\t1\t1\t{x}\t{y}\t100\t30\t{conf}\t{text}"
                    for i, (text, x, y, conf, _) in enumerate(self.rows, 1)]
            return Cmd(argv, 0, "\n".join([header, *rows]), 0)

        with patch.dict(e1.FILMS, {"16x9": e1.FILMS["16x9"]}, clear=True), \
                patch.object(e1.checklib, "probe", return_value={"format": {"duration": "1"}}), \
                patch.object(self.ctx, "sh", side_effect=command):
            return e1.ocr_parts(self.ctx, self.base, "", [], self.root, visual=Judge())

    def caption_part(self):
        return next(p for p in self.scan() if "safe zone" in p[0])

    def test_low_confidence_support_outside_safe_zone_fails(self):
        for conf in (59, 1, -1, "nan", "bad"):
            with self.subTest(conf=conf):
                self.rows[1] = ("Support", 200, 1040, conf, True)
                self.assertFalse(self.caption_part()[1])

    def test_low_confidence_safe_support_keeps_its_geometry(self):
        self.rows[1] = ("Support", 200, 300, 20, True)
        self.assertTrue(self.caption_part()[1])
        self.assertTrue(all("caption_line_1" in q for q in self.requests))

    def test_background_signage_outside_safe_zone_passes(self):
        self.rows.append(("Depot", 0, 1040, 95, False))
        self.assertTrue(self.caption_part()[1])

    def test_background_copy_of_caption_does_not_fail_safe_caption(self):
        self.rows.append(("Headline", 0, 1040, 95, False))
        self.assertTrue(self.caption_part()[1])

    def test_incidental_text_cannot_substitute_for_headline(self):
        self.rows[0] = ("Headline", 200, 200, 95, False)
        self.assertFalse(self.caption_part()[1])

    def test_unresolved_visual_caption_geometry_fails_despite_clean_ocr(self):
        self.bounds = False
        self.assertFalse(self.caption_part()[1])

    def test_ocr_missing_support_needs_independent_geometry(self):
        self.rows.pop()
        self.bounds = False
        self.assertFalse(self.caption_part()[1])

    def test_missing_bounds_or_line_classification_fails_closed(self):
        for missing in ("caption_bounds", "caption_line_1"):
            with self.subTest(missing=missing):
                self.omit = {missing}
                self.assertFalse(self.caption_part()[1])

    def test_visual_measurement_is_requested_for_each_frame_with_scene_and_zone(self):
        self.assertTrue(self.caption_part()[1])
        self.assertEqual(len(self.requests), 30)
        for q in self.requests:
            self.assertEqual(q["caption_bounds"]["expected"]["support"], "Support")
            self.assertEqual(q["caption_bounds"]["size"], [1920, 1080])
            self.assertEqual(q["caption_bounds"]["bands"], [{"x": [96, 1824], "y": [54, 1026]}])


class PlacementControlTests(unittest.TestCase):
    def judge(self, root, wrong=None):
        judge = e1.VisualAudit.__new__(e1.VisualAudit)
        judge.ctx, judge.tmp, judge.ready, judge.placement_ready = type("Ctx", (), {"sha": lambda *a: None})(), root, True, None
        judge.detail = "controlled local measurement"
        from PIL import Image
        Image.new("RGB", (1024, 576), "black").save(root / "visual-clean.png")
        self.requests = []
        def ask(image, edits):
            name = image.name
            self.requests.append((name, edits))
            measured = {"caption_bounds": True, "caption_line_0": True, "caption_line_1": False}
            if name == "visual-unsafe-caption.png":
                measured["caption_bounds"] = False
            if name == "visual-background-text.png":
                measured["caption_line_2"] = False
            measured = {k: v for k, v in measured.items() if k in edits}
            if wrong == (name, "caption_line_0" in edits):
                measured["caption_bounds"] = not measured["caption_bounds"]
            return {"watermark": False, "edits": measured}
        judge.ask = ask
        return judge

    def test_controls_include_unsafe_caption_without_any_ocr_location(self):
        with tempfile.TemporaryDirectory(prefix="e1-controls-") as temp:
            judge = self.judge(Path(temp))
            self.assertIsNotNone(judge.check(Path(temp) / "frame.png", {"caption_bounds": {}}))
            self.assertTrue(judge.placement_ready)
            self.assertTrue(any(name == "visual-unsafe-caption.png" and "caption_line_0" not in q
                                for name, q in self.requests))

    def test_any_failed_placement_control_blocks_measurement_without_retry(self):
        for wrong in (("visual-clean.png", True), ("visual-unsafe-caption.png", True),
                      ("visual-unsafe-caption.png", False), ("visual-background-text.png", True)):
            with self.subTest(wrong=wrong), tempfile.TemporaryDirectory(prefix="e1-controls-") as temp:
                judge = self.judge(Path(temp), wrong)
                self.assertIsNone(judge.check(Path(temp) / "frame.png", {"caption_bounds": {}}))
                self.assertFalse(judge.placement_ready)
                calls = len(self.requests)
                self.assertIsNone(judge.check(Path(temp) / "frame.png", {"caption_bounds": {}}))
                self.assertEqual(len(self.requests), calls)


if __name__ == "__main__":
    unittest.main()

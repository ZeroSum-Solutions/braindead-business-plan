"""Descriptive metadata and captured credits cannot substitute for watermark evidence."""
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

spec = importlib.util.spec_from_file_location("e1_watermark_context", ENGINE / "08-audit/checks/E1.py")
e1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(e1)


class WatermarkContextTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="e1-watermark-context-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "watermark-context")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "E1")
        self.base = self.ctx.O / "product"
        self.base.mkdir(parents=True)

    def metadata_parts(self, tags, stream=False):
        video = {"codec_type": "video", "width": 1080, "height": 1080, "codec_name": "h264",
                 "profile": "High", "pix_fmt": "yuv420p", "r_frame_rate": "30/1",
                 "avg_frame_rate": "30/1", "time_base": "1/90000", "duration": "1", "nb_frames": "30"}
        probe = {"streams": [video, {"codec_type": "audio", "codec_name": "aac", "sample_rate": "48000"}],
                 "format": {"duration": "1", "bit_rate": "10000000"}}
        (video if stream else probe["format"])["tags"] = tags
        stamps = Cmd([], 0, json.dumps({"frames": [{"pts": i * 3000} for i in range(30)]}), 0)
        with patch.dict(e1.FILMS, {"1x1": e1.FILMS["1x1"]}, clear=True), \
                patch.object(e1.checklib, "probe", return_value=probe), \
                patch.object(e1.checklib, "loudness", return_value={"lufs": -14}), \
                patch.object(e1, "true_peak", return_value=.5), \
                patch.object(self.ctx, "sh", return_value=stamps):
            return e1.film_parts(self.ctx, self.base, "")

    def test_negative_watermark_description_passes_container_and_stream_metadata(self):
        for stream in (False, True):
            for comment in ("No watermark", "Export without a watermark", "Watermark-free film"):
                with self.subTest(stream=stream, comment=comment):
                    parts = self.metadata_parts({"comment": comment}, stream)
                    self.assertTrue(all(p[1] for p in parts), parts)

    def test_descriptive_negation_cannot_hide_positive_metadata(self):
        for stream in (False, True):
            for tags in ({"comment": "No watermark", "encoder": "CapCut 11"},
                         {"comment": "No watermark; Shutterstock watermark"},
                         {"comment": "No", "description": "watermark"}):
                with self.subTest(stream=stream, tags=tags):
                    part = next(p for p in self.metadata_parts(tags, stream) if "metadata" in p[0])
                    self.assertFalse(part[1], part)

    def scan(self, *, caption=False, content=True, watermark=False, missing=()):
        (self.base / "scenes.json").write_text(json.dumps({"formats": {"16x9": {"scenes": [
            {"id": "hook", "kind": "hook", "dur": 1, "headline": "Headline"}]}}}))
        header = "level\tpage_num\tblock_num\tpar_num\tline_num\tword_num\tleft\ttop\twidth\theight\tconf\ttext"
        rows = ["5\t1\t1\t1\t1\t1\t200\t200\t150\t30\t95\tHeadline"]
        for i, word in enumerate(("Made", "with", "CapCut"), 1):
            rows.append(f"5\t1\t2\t1\t1\t{i}\t{10 + i * 100}\t1020\t90\t30\t95\t{word}")
        text = "\n".join([header, *rows])

        class Judge:
            ready, detail = True, "controlled contextual vision boundary"

            def check(self, image, edits):
                measured = dict.fromkeys(edits, True)
                measured.update(caption_line_1=caption, watermark_content_1=content)
                return {"watermark": watermark, "edits": {k: v for k, v in measured.items() if k not in missing}}

        frames = [(i, self.root / "frame.png", text) for i in range(30)]
        with patch.dict(e1.FILMS, {"16x9": e1.FILMS["16x9"]}, clear=True), \
                patch.object(e1.checklib, "probe", return_value={"format": {"duration": "1"}}), \
                patch.object(e1, "decoded_measurements", return_value=frames):
            return e1.ocr_parts(self.ctx, self.base, "", [], self.root, visual=Judge())

    def test_captured_ui_credit_passes_with_both_contextual_verdicts(self):
        parts = self.scan()
        self.assertTrue(all(p[1] for p in parts), parts)

    def test_overlaid_tool_credit_still_fails_with_a_clean_global_verdict(self):
        part = next(p for p in self.scan(caption=True) if "no watermark text" in p[0])
        self.assertFalse(part[1], part)

    def test_missing_or_uncertain_credit_context_fails_closed(self):
        for options in ({"content": False}, {"content": None}, {"caption": None},
                        {"missing": ("watermark_content_1",)}, {"missing": ("caption_line_1",)}):
            with self.subTest(options=options):
                parts = self.scan(**options)
                self.assertFalse(all(p[1] for p in parts), parts)

    def test_clean_metadata_or_background_context_never_excuses_a_visual_watermark(self):
        self.assertTrue(all(p[1] for p in self.metadata_parts({"comment": "No watermark"})))
        part = next(p for p in self.scan(watermark=True) if "visual watermark" in p[0])
        self.assertFalse(part[1], part)

    def test_watermark_controls_require_captured_credit_to_be_background(self):
        judge = e1.VisualAudit.__new__(e1.VisualAudit)
        judge.tmp, judge.detail = self.root, "controlled calibration"

        def ask(image, edits):
            # A model that labels every vendor credit as a watermark must fail calibration.
            credit = edits["watermark_content_0"]["text"] == "Made with CapCut"
            return {"watermark": credit, "edits": {"watermark_content_0": not credit}}

        with patch.object(judge, "ask", side_effect=ask):
            self.assertFalse(judge.watermark_controls())

    def test_watermark_controls_accept_distinct_overlay_and_background_verdicts(self):
        from PIL import Image
        judge = e1.VisualAudit.__new__(e1.VisualAudit)
        judge.tmp, judge.detail = self.root, "controlled calibration"

        def ask(image, edits):
            with Image.open(image) as frame:
                background = frame.getpixel((100, 150)) == (255, 255, 255)
            credit = edits["watermark_content_0"]["text"] == "Made with CapCut" and not background
            return {"watermark": credit, "edits": {"watermark_content_0": not credit}}

        with patch.object(judge, "ask", side_effect=ask):
            self.assertTrue(judge.watermark_controls())


if __name__ == "__main__":
    unittest.main()

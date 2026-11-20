"""E1 must inspect transient overlays and exercise the current revision entry point."""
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

spec = importlib.util.spec_from_file_location("e1_timeline", ENGINE / "08-audit/checks/E1.py")
e1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(e1)


class TimelineTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="e1-timeline-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "timeline-test")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "E1")
        self.base = self.ctx.O / "product"
        self.base.mkdir(parents=True)
        (self.base / "scenes.json").write_text(json.dumps({"formats": {"16x9": {"scenes": [
            {"id": "hook", "kind": "hook", "dur": 10, "headline": "A draft waits"}]}}}))

    def scan(self, *, logo=None, unsafe=None, watermark=None, missing=None):
        inspected = set()
        class Judge:
            detail = "controlled image verdict"
            def check(self, image, edits):
                frame = int(image.read_text())
                inspected.add(frame)
                return {"watermark": frame == logo, "edits": {}}

        def command(argv, **kw):
            if argv[0] == "ffmpeg":
                frame = round(float(argv[argv.index("-ss") + 1]) * 30)
                if frame == missing:
                    return Cmd(argv, 1, "decode failed", 0)
                Path(argv[-1]).write_text(str(frame))
                return Cmd(argv, 0, "", 0)
            frame = int(Path(argv[1]).read_text())
            words = ["A", "draft", "waits"] + (["CapCut"] if frame == watermark else [])
            rows = ["level\tpage_num\tblock_num\tpar_num\tline_num\tword_num\tleft\ttop\twidth\theight\tconf\ttext"]
            rows += [f"5\t1\t1\t1\t1\t{i}\t{0 if frame == unsafe else 200 + i * 100}\t200\t30\t30\t95\t{w}"
                     for i, w in enumerate(words)]
            return Cmd(argv, 0, "\n".join(rows), 0)

        with patch.dict(e1.FILMS, {"16x9": e1.FILMS["16x9"]}, clear=True), \
                patch.object(e1.checklib, "probe", return_value={"format": {"duration": "10"}}), \
                patch.object(self.ctx, "sh", side_effect=command):
            parts = e1.ocr_parts(self.ctx, self.base, "", [], self.root, visual=Judge())
        return parts, inspected

    def test_clean_timeline_inspects_every_frame_including_both_endpoints(self):
        parts, inspected = self.scan()
        self.assertTrue(all(p[1] for p in parts), parts)
        self.assertEqual(inspected, set(range(300)))

    def test_opening_and_last_frame_logos_are_rejected(self):
        for frame in (0, 14, 299):
            with self.subTest(frame=frame):
                parts, _ = self.scan(logo=frame)
                self.assertFalse(next(p[1] for p in parts if "visual watermark" in p[0]))

    def test_transient_unsafe_caption_and_watermark_text_are_rejected(self):
        for field in ("unsafe", "watermark"):
            for frame in (0, 14, 299):
                with self.subTest(field=field, frame=frame):
                    parts, _ = self.scan(**{field: frame})
                    self.assertFalse(all(p[1] for p in parts), parts)

    def test_one_unreadable_frame_cannot_count_as_clean(self):
        parts, _ = self.scan(missing=0)
        self.assertFalse(all(p[1] for p in parts), parts)


class FreshRevisionTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="e1-fresh-test-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "source"
        self.root.mkdir()
        self.work = Path(tmp.name) / "work"
        self.work.mkdir()
        shared = Shared(self.root, "fresh-test", "selected-run")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "E1")
        self.product = self.ctx.O / "product"
        (self.product / "v2").mkdir(parents=True)
        (self.product / "v2/old-proof").write_text("saved revision must not be copied")
        (self.product / "scenes.json").write_text('{"formats": {}}')
        for name, _, _ in e1.FILMS.values():
            (self.product / name).write_bytes(b"v1 bytes")
        (self.root / "bin").mkdir()

    def exercise(self, body):
        (self.root / "bin/engine.py").write_text(
            "import json, os, pathlib, sys\n"
            "root = pathlib.Path(os.environ['ZS_ENGINE_ROOT'])\n"
            "assert root.resolve() == pathlib.Path.cwd().resolve()\n"
            "assert sys.argv[3:5] == ['product', 'revise']\n"
            "assert not (root / '07-outputs/acceptance-01/product/v2').exists()\n"
            "(root / 'invoked.json').write_text(json.dumps(sys.argv[1:]))\n" + body)
        with patch.object(e1.checklib, "tests_part", return_value=("product tests", True, "isolated")), \
                patch.object(e1, "film_parts", return_value=[]), \
                patch.object(e1, "ocr_parts", return_value=[]):
            return e1.fresh_revision(self.ctx, self.work, object())

    def test_broken_entry_point_fails_despite_saved_revision(self):
        parts = self.exercise("sys.exit(19)\n")
        self.assertFalse(parts[0][1], parts)
        self.assertIn("exit 19", parts[0][2])
        self.assertTrue((self.work / "engine/invoked.json").is_file())
        self.assertTrue((self.product / "v2/old-proof").is_file())

    def test_success_exit_without_rendering_outputs_is_rejected(self):
        parts = self.exercise("sys.exit(0)\n")
        self.assertTrue(parts[0][1], parts)
        self.assertFalse(all(p[1] for p in parts), parts)

    def test_replayed_note_cannot_satisfy_the_new_note(self):
        parts = self.exercise(
            "v2 = root / '07-outputs/acceptance-01/product/v2'\n"
            "v2.mkdir()\n"
            "(v2 / 'reviewer-note.md').write_text('old note')\n")
        self.assertTrue(parts[0][1], parts)
        self.assertFalse(next(p[1] for p in parts if "consumes this run" in p[0]))


if __name__ == "__main__":
    unittest.main()

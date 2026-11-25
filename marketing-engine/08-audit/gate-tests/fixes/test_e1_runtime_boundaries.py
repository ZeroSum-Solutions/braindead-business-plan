"""E1 must return failed evidence, rather than exhaust the acceptance driver's timeout."""
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import MagicMock, patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("e1_runtime", ENGINE / "08-audit/checks/E1.py")
e1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(e1)


class RuntimeTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="e1-runtime-")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        shared = Shared(self.root, "runtime-test")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "E1")

    def test_missing_local_model_fails_before_any_media_or_revision_work(self):
        visual = SimpleNamespace(ready=False, detail="required local vision model unavailable")
        with patch.object(e1, "VisualAudit", return_value=visual), \
                patch.object(e1, "artifact_parts", return_value=[]) as artifacts, \
                patch.object(e1, "fresh_revision", return_value=[]) as revision:
            result = e1.run(self.ctx)
        self.assertFalse(result["passed"])
        artifacts.assert_not_called()
        revision.assert_not_called()
        self.assertIn("vision model unavailable", result["observed"])

    def test_failed_saved_artifacts_do_not_start_an_expensive_fresh_revision(self):
        with patch.object(e1, "VisualAudit", return_value=SimpleNamespace(ready=True)), \
                patch.object(e1, "artifact_parts", return_value=[("caption bounds unresolved", False, "")]), \
                patch.object(e1, "fresh_revision", return_value=[]) as revision:
            result = e1.run(self.ctx)
        self.assertFalse(result["passed"])
        revision.assert_not_called()

    def test_one_deadline_caps_commands_and_exhaustion_cannot_pass(self):
        clock, calls = [100.0], []

        def command(argv, **kwargs):
            calls.append(kwargs["timeout"])
            clock[0] += 1000
            return Cmd(argv, 0, "", 0)

        def artifacts(ctx, tmp, visual):
            ctx.engine("product", "revise", timeout=3600, cache=False)
            ctx.sh(["ffprobe"], timeout=600, cache=False)
            return [("all measured", True, "")]

        with patch("time.monotonic", side_effect=lambda: clock[0]), \
                patch.object(self.ctx, "sh", side_effect=command), \
                patch.object(e1, "VisualAudit", return_value=SimpleNamespace(ready=True)), \
                patch.object(e1, "artifact_parts", side_effect=artifacts), \
                patch.object(e1, "fresh_revision", return_value=[]):
            result = e1.run(self.ctx)
        self.assertFalse(result["passed"])
        self.assertEqual(len(calls), 1)
        self.assertGreater(calls[0], 0)
        self.assertLessEqual(calls[0], 900)

    def test_last_command_finishing_after_deadline_cannot_pass(self):
        clock = [100.0]

        def revision(*args):
            clock[0] += 1000
            return [("revision", True, "")]

        with patch("time.monotonic", side_effect=lambda: clock[0]), \
                patch.object(e1, "VisualAudit", return_value=SimpleNamespace(ready=True)), \
                patch.object(e1, "artifact_parts", return_value=[("saved", True, "")]), \
                patch.object(e1, "fresh_revision", side_effect=revision):
            self.assertFalse(e1.run(self.ctx)["passed"])

    def test_local_http_timeout_respects_remaining_overall_budget(self):
        judge = e1.VisualAudit.__new__(e1.VisualAudit)
        judge.deadline = 102.0
        connection = MagicMock()
        connection.getresponse.return_value.status = 200
        connection.getresponse.return_value.read.return_value = b'{}'
        with patch("time.monotonic", return_value=100.0), \
                patch.object(e1.http.client, "HTTPConnection", return_value=connection) as connect:
            self.assertEqual(judge.post("/api/show", {}), {})
        self.assertGreater(connect.call_args.kwargs["timeout"], 0)
        self.assertLessEqual(connect.call_args.kwargs["timeout"], 2)
        connection.close.assert_called_once()

    def test_failed_frame_measurement_disables_retry_for_later_frames(self):
        judge = e1.VisualAudit.__new__(e1.VisualAudit)
        judge.ready, judge.placement_ready, judge.detail = True, True, "local controls passed"
        with patch.object(judge, "ask", side_effect=TimeoutError("local inference timed out")) as ask:
            self.assertIsNone(judge.check(self.root / "frame.png", {"caption_bounds": {}}))
            self.assertIsNone(judge.check(self.root / "next.png", {"caption_bounds": {}}))
        self.assertEqual(ask.call_count, 1)
        self.assertFalse(judge.ready)

    def scan(self, fail_at):
        base = self.ctx.O / "product"
        base.mkdir(parents=True)
        (base / "scenes.json").write_text(json.dumps({"formats": {"16x9": {"scenes": [
            {"id": "hook", "kind": "hook", "dur": 1, "headline": "Headline"}]}}}))
        inspected = []

        class Judge:
            detail = "controlled placement"

            def check(self, image, edits):
                frame = int(image.read_text())
                inspected.append(frame)
                if frame == fail_at:
                    return None
                return {"watermark": False, "edits": dict.fromkeys(edits, True)}

        def command(argv, **kwargs):
            if argv[0] == "ffmpeg":
                Path(argv[-1]).write_text(str(round(float(argv[argv.index("-ss") + 1]) * 30)))
                return Cmd(argv, 0, "", 0)
            return Cmd(argv, 0, "level\tpage_num\tblock_num\tpar_num\tline_num\tword_num\tleft\ttop\twidth\theight\tconf\ttext\n"
                       "5\t1\t1\t1\t1\t1\t200\t200\t100\t30\t95\tHeadline", 0)

        with patch.dict(e1.FILMS, {"16x9": e1.FILMS["16x9"]}, clear=True), \
                patch.object(e1.checklib, "probe", return_value={"format": {"duration": "1"}}), \
                patch.object(self.ctx, "sh", side_effect=command):
            parts = e1.ocr_parts(self.ctx, base, "", [], self.root, visual=Judge())
        return parts, inspected

    def test_unresolved_first_frame_stops_scanning_and_fails(self):
        parts, inspected = self.scan(fail_at=0)
        self.assertFalse(all(p[1] for p in parts))
        self.assertEqual(inspected, [0])

    def test_last_frame_is_still_required_for_a_pass(self):
        parts, inspected = self.scan(fail_at=29)
        self.assertFalse(all(p[1] for p in parts))
        self.assertEqual(inspected, list(range(30)))

    def test_clean_timeline_keeps_every_frame(self):
        parts, inspected = self.scan(fail_at=None)
        self.assertTrue(all(p[1] for p in parts), parts)
        self.assertEqual(inspected, list(range(30)))


if __name__ == "__main__":
    unittest.main()

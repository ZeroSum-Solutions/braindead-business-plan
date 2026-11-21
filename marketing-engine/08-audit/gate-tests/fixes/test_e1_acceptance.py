"""E1 regressions; all evidence and simulated media commands stay in a temporary engine."""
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

spec = importlib.util.spec_from_file_location("e1_regressions", ENGINE / "08-audit/checks/E1.py")
e1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(e1)


class E1Tests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="e1-test-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "e1-regression", "another-run")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "E1")
        self.base = self.ctx.O / "product"
        self.base.mkdir(parents=True)
        self.scene = {"id": "scene", "kind": "approve", "dur": 10, "headline": "A person decides",
                      "support": "A new support line", "kicker": "New kicker", "ring": "accent"}
        self.write("scenes.json", {"formats": {"16x9": {"scenes": [self.scene]}}})
        self.words = [("A", 200), ("person", 230), ("decides", 340)]
        self.calls = []

    def write(self, name, doc):
        (self.base / name).write_text(json.dumps(doc))

    def command(self, argv, **kw):
        self.calls.append(argv)
        if argv[0] == "ffmpeg" and argv[-1].endswith(".png"):
            from PIL import Image
            Image.new("RGB", (1920, 1080), "black").save(argv[-1])
            return Cmd(argv, 0, "", 0)
        if Path(argv[0]).name == "tesseract":
            rows = ["level\tpage_num\tblock_num\tpar_num\tline_num\tword_num\tleft\ttop\twidth\theight\tconf\ttext"]
            rows += [f"5\t1\t1\t1\t1\t{i}\t{x}\t200\t12\t30\t95\t{word}"
                     for i, (word, x) in enumerate(self.words, 1)]
            return Cmd(argv, 0, "\n".join(rows), 0)
        return Cmd(argv, 0, "", 0)

    def scan(self, *, changes=(), visual=None):
        class CleanJudge:
            detail = "simulated clean frame"
            def check(self, image, edits):
                return {"watermark": False, "edits": {k: True for k in edits}}
        with patch.dict(e1.FILMS, {"16x9": e1.FILMS["16x9"]}, clear=True), \
                patch.object(e1.checklib, "probe", return_value={"format": {"duration": "10"}}), \
                patch.object(self.ctx, "sh", side_effect=self.command):
            kwargs = {"changes": changes, "visual": visual or CleanJudge()}
            return e1.ocr_parts(self.ctx, self.base, "v2 ", [], self.root, **kwargs)

    def caption(self, parts):
        return next(p for p in parts if "all OCR text" in p[0])

    def test_initial_single_letter_outside_safe_zone_is_rejected(self):
        self.words[0] = ("A", 0)
        self.assertFalse(self.caption(self.scan())[1])

    def test_single_letter_headline_inside_safe_zone_is_accepted(self):
        self.scene["headline"] = "I"
        self.words = [("I", 200)]
        self.write("scenes.json", {"formats": {"16x9": {"scenes": [self.scene]}}})
        self.assertTrue(self.caption(self.scan())[1])

    def test_run_uses_selected_output_directory(self):
        visited = []
        def film_parts(ctx, base, tag):
            visited.append(Path(base))
            return [("missing selected films", False, "")]
        with patch.object(e1, "film_parts", side_effect=film_parts), \
                patch.object(e1, "ocr_parts", return_value=[]), \
                patch.object(e1, "VisualAudit"), \
                patch.object(e1.checklib, "tests_part", return_value=("not run", False, "")):
            e1.run(self.ctx)
        self.assertTrue(visited)
        self.assertEqual(set(visited), {self.base, self.base / "v2"})
        self.assertFalse(any("acceptance-01" in p for p in self.ctx.inputs))

    def test_each_requested_field_must_be_visible_despite_changed_scene_pixels(self):
        class Judge:
            detail = "simulated local vision"
            def check(self, image, edits):
                return {"watermark": False, "edits": {k: k != missing for k in edits}}
        changes = [{"kind": "approve", "set": {k: self.scene[k] for k in ("support", "kicker", "ring")}}]
        self.ctx.path("05-brand").mkdir()
        self.ctx.path("05-brand/brand.json").write_text(json.dumps({"color": {"accent": "#847dff"}}))
        for missing in ("support", "kicker", "ring", None):
            with self.subTest(missing=missing):
                parts = self.scan(changes=changes, visual=Judge())
                edits = [p for p in parts if "requested edit" in p[0]]
                self.assertTrue(edits)
                self.assertEqual(all(p[1] for p in edits), missing is None, edits)
        self.assertTrue(any(round(float(c[c.index("-ss") + 1]) * 30) == 122 for c in self.calls if "-ss" in c),
                        "the transient press ring needs its own frame, not a midpoint")

    def test_non_text_watermark_fails_even_with_clean_ocr(self):
        class Judge:
            detail = "simulated non-text logo detection"
            def check(self, image, edits):
                return {"watermark": True, "edits": {k: True for k in edits}}
        parts = self.scan(visual=Judge())
        visual = [p for p in parts if "visual watermark" in p[0]]
        self.assertTrue(visual)
        self.assertFalse(all(p[1] for p in visual))
        self.assertTrue(self.caption(parts)[1], "clean OCR must not bypass visual inspection")

    def test_unavailable_visual_measurement_fails_closed(self):
        class Judge:
            detail = "local vision unavailable"
            def check(self, image, edits):
                return None
        parts = self.scan(visual=Judge())
        visual = [p for p in parts if "visual watermark" in p[0]]
        self.assertTrue(visual)
        self.assertFalse(all(p[1] for p in visual))

    def test_non_renderable_note_values_are_rejected(self):
        for value in ({"ring": "invisible"}, {"support": None}, {"kicker": []}):
            with self.subTest(value=value):
                self.assertIsNone(e1.note_changes("```json\n" + json.dumps([{"kind": "approve", "set": value}]) + "\n```"))

    def test_edit_outside_the_scene_cannot_be_verified_in_the_next_scene(self):
        self.scene.update(dur=2)
        self.write("scenes.json", {"formats": {"16x9": {"scenes": [self.scene]}}})
        parts = self.scan(changes=[{"kind": "approve", "set": {"ring": "accent"}}])
        self.assertFalse(next(p for p in parts if "requested edit" in p[0])[1])

    def test_made_with_caption_is_not_a_vendor_watermark(self):
        self.scene["headline"] = "Made with real captures"
        self.words = [(word, 200 + 100 * i) for i, word in enumerate(self.scene["headline"].split())]
        self.write("scenes.json", {"formats": {"16x9": {"scenes": [self.scene]}}})
        self.assertTrue(all(p[1] for p in self.scan()))

    def test_vendor_watermark_text_still_fails_with_a_clean_visual_verdict(self):
        for vendor in ("CapCut", "Shutterstock", "Getty Images", "VEED.IO"):
            with self.subTest(vendor=vendor):
                words = ["A", "person", "decides", "Made", "with", *vendor.split()]
                self.words = [(word, 200 + 100 * i) for i, word in enumerate(words)]
                part = next(p for p in self.scan() if "no watermark text" in p[0])
                self.assertFalse(part[1], part)

    def test_only_landscape_and_vertical_have_duration_bounds(self):
        for fmt, seconds, want in (("1x1", 35, True), ("1x1", 5, True), ("1x1", 0, False),
                                   ("1x1", float("nan"), False), ("1x1", float("inf"), False),
                                   ("16x9", 45, True), ("16x9", 75, True), ("16x9", 35, False),
                                   ("16x9", 76, False), ("9x16", 15, True), ("9x16", 30, True),
                                   ("9x16", 14, False), ("9x16", 35, False)):
            with self.subTest(fmt=fmt, seconds=seconds):
                film = e1.FILMS[fmt]
                w, h = film[1]
                probe = {"streams": [{"codec_type": "video", "width": w, "height": h,
                                      "codec_name": "h264", "profile": "High", "pix_fmt": "yuv420p",
                                      "r_frame_rate": "30/1", "avg_frame_rate": "30/1"},
                                     {"codec_type": "audio", "codec_name": "aac", "sample_rate": "48000"}],
                         "format": {"duration": str(seconds), "bit_rate": "10000000"}}
                with patch.dict(e1.FILMS, {fmt: film}, clear=True), \
                        patch.object(e1.checklib, "probe", return_value=probe), \
                        patch.object(e1.checklib, "loudness", return_value={"lufs": -14, "true_peak": -1}), \
                        patch.object(self.ctx, "sh", return_value=Cmd([], 0, "\n".join(str(i / 30) for i in range(90)), 0)):
                    parts = e1.film_parts(self.ctx, self.base, "")
                self.assertEqual(all(p[1] for p in parts), want, parts)


class RevisionPreservationTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="e1-preservation-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "preservation-test")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "E1")
        self.base = self.ctx.O / "product"
        (self.base / "v2").mkdir(parents=True)
        self.ctx.path("05-brand").mkdir()
        self.ctx.path("05-brand/safe-zones.json").write_text(json.dumps({
            "adopted": {"content_bands": [{"x": [100, 900], "y": [100, 1800]}]}}))

    def revision(self, *, all_changed=(), drift=None, truncated=None):
        formats, revised, identity, frame_sets = {}, {}, {}, {}
        changes = [{"kind": "approve", "set": {"headline": "Owners approve"}}]
        for fmt, (name, _, _) in e1.FILMS.items():
            scenes = [{"id": "edited", "kind": "approve", "dur": 1, "headline": "A draft waits"},
                      {"id": "kept", "kind": "approve" if fmt in all_changed else "hook",
                       "dur": 1, "headline": "A real capture"}]
            v2 = [dict(s, headline="Owners approve") if s["kind"] == "approve" else dict(s) for s in scenes]
            formats[fmt], revised[fmt] = {"scenes": scenes}, {"scenes": v2}
            changed = ["edited", "kept"] if fmt in all_changed else ["edited"]
            identity[fmt] = {"changed": changed}
            a, b = ["original"] * 60, ["revised"] * 30 + ["original"] * 30
            if fmt in all_changed or fmt == drift:
                b[30:] = ["revised"] * 30
            if fmt == truncated:
                b = b[:30]
            for folder, frames in ((self.base, a), (self.base / "v2", b)):
                path = folder / name
                path.write_bytes(folder.name.encode())
                frame_sets[str(path)] = frames
            formats[fmt]["render"] = {"output_sha256": self.ctx.sha(self.base / name)}
        self.ctx.path(self.base / "scenes.json").write_text(json.dumps({"formats": formats}))
        note = self.base / "v2/reviewer-note.md"
        note.write_text("```json\n" + json.dumps(changes) + "\n```")
        changed = ["edited", "kept"] if all_changed else ["edited"]
        (self.base / "v2/scenes.json").write_text(json.dumps({
            "formats": revised, "changed_scenes": changed,
            "parent": {"scenes_sha256": self.ctx.sha(self.base / "scenes.json")},
            "note_sha256": self.ctx.sha(note)}))
        films = {version: {fmt: self.ctx.sha(folder / name) for fmt, (name, _, _) in e1.FILMS.items()}
                 for version, folder in (("v1", self.base), ("v2", self.base / "v2"))}
        (self.base / "v2/identity.json").write_text(json.dumps({
            "formats": identity, "films": films, "changed_scenes": changed}))
        for folder in (self.base, self.base / "v2"):
            (folder / "manifest.json").write_text(json.dumps({"outputs": [
                {"path": name, "sha256": self.ctx.sha(folder / name)} for name, _, _ in e1.FILMS.values()]}))

        def command(argv, **kw):
            self.assertEqual(argv[0], "ffmpeg")
            self.assertEqual(argv[-3:], ["-f", "framemd5", "-"])
            frames = frame_sets[argv[argv.index("-i") + 1]]
            return Cmd(argv, 0, "\n".join(f"0, {i}, {value}" for i, value in enumerate(frames)), 0)

        with patch.object(e1, "film_parts", side_effect=lambda *args: []), \
                patch.object(e1, "ocr_parts", return_value=[]), patch.object(e1, "VisualAudit"), \
                patch.object(e1.checklib, "probe", return_value={"format": {"duration": "2"}}), \
                patch.object(e1.checklib, "tests_part", return_value=("product tests", True, "")), \
                patch.object(self.ctx, "sh", side_effect=command):
            return e1.run(self.ctx)

    def test_revision_requires_an_unaffected_scene_in_every_format(self):
        for changed in (tuple(e1.FILMS), ("1x1",)):
            with self.subTest(all_changed=changed):
                result = self.revision(all_changed=changed)
                self.assertFalse(result["passed"], result["parts"])

    def test_revision_preserves_unchanged_scene_frames(self):
        self.assertTrue(self.revision()["passed"])

    def test_unchanged_scene_pixel_drift_fails(self):
        self.assertFalse(self.revision(drift="1x1")["passed"])

    def test_missing_unchanged_scene_frames_fail(self):
        self.assertFalse(self.revision(truncated="1x1")["passed"])


class LocalVisionTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="e1-vision-test-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "vision-test")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "E1")

    def judge(self, answers=(), show=None):
        replies = iter(answers)
        def post(route, body):
            self.assertEqual(body["model"], "qwen2.5vl:7b")
            if route == "/api/show":
                return show if show is not None else {"capabilities": ["vision"]}
            self.assertEqual(route, "/api/chat")
            return {"message": {"content": json.dumps(next(replies))}}
        with patch.object(e1.VisualAudit, "post", side_effect=post):
            return e1.VisualAudit(self.ctx, self.root)

    def controls(self):
        fields = ("headline", "support", "kicker", "ring")
        return [{"watermark": False, "edits": dict.fromkeys(fields, True)},
                {"watermark": False, "edits": dict.fromkeys(fields, False)},
                {"watermark": True, "edits": {}}]

    def test_local_vision_requires_both_watermark_and_edit_controls(self):
        self.assertTrue(self.judge(self.controls()).ready)
        for control, key in ((0, "watermark"), (1, "edits"), (2, "watermark")):
            with self.subTest(control=control):
                answers = self.controls()
                answers[control][key] = dict.fromkeys(answers[control]["edits"], True) if key == "edits" else not answers[control][key]
                self.assertFalse(self.judge(answers).ready)

    def test_absent_text_only_or_remote_model_cannot_fall_back_to_cloud(self):
        for show in ({}, [], "invalid", {"capabilities": ["embedding"]}, {"capabilities": ["vision"], "remote_host": "cloud"},
                     {"capabilities": ["vision"], "remote_model": "other"}):
            with self.subTest(show=show):
                judge = self.judge(show=show)
                self.assertFalse(judge.ready)
                self.assertIsNone(judge.check(self.root / "missing.png", {}))

    def test_missing_model_connection_error_and_malformed_output_fail_closed(self):
        with patch.object(e1.VisualAudit, "post", side_effect=OSError("not available")):
            self.assertFalse(e1.VisualAudit(self.ctx, self.root).ready)
        judge = self.judge(self.controls())
        for content in ('not JSON', '{"watermark": "false", "edits": {}}', '{"watermark": false, "edits": {"ring": 1}}',
                        '{"watermark": false, "edits": {}}'):
            with self.subTest(content=content), patch.object(e1.VisualAudit, "post", return_value={"message": {"content": content}}):
                self.assertIsNone(judge.check(self.root / "visual-clean.png", {"ring": "accent #847dff"}))

    def test_transport_is_loopback_only_and_rejects_redirects(self):
        from unittest.mock import MagicMock
        connection = MagicMock()
        response = connection.getresponse.return_value
        response.status = 302
        response.read.return_value = b'{}'
        judge = e1.VisualAudit.__new__(e1.VisualAudit)
        with patch.object(e1.http.client, "HTTPConnection", return_value=connection) as connect:
            with self.assertRaises(ValueError):
                judge.post("/api/show", {"model": e1.VisualAudit.MODEL})
            connect.assert_called_once_with("127.0.0.1", 11434, timeout=180)
            connection.request.assert_called_once()
            connection.close.assert_called_once()


if __name__ == "__main__":
    unittest.main()

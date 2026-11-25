"""E1 presence timing, revision write confinement and isolated product-test brands."""
import importlib.util
from array import array
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("e1_scene_scratch", ENGINE / "08-audit/checks/E1.py")
e1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(e1)


class E1RegressionTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="e1-scene-scratch-")
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.root, self.work = self.tmp / "source", self.tmp / "scratch"
        self.root.mkdir()
        self.work.mkdir()
        shared = Shared(self.root, "scene-scratch")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "E1")
        self.product = self.ctx.O / "product"
        self.product.mkdir(parents=True)
        self.scenes = [{"id": "hook", "kind": "hook", "dur": 6, "headline": "Opening"},
                       {"id": "approve", "kind": "approve", "dur": 54, "headline": "Approval"}]
        (self.product / "scenes.json").write_text(json.dumps({"formats": {"16x9": {"scenes": self.scenes}}}))

    def scan(self, *, unsafe=None, missing_scene=False, missing_interior=False):
        header = "level\tpage_num\tblock_num\tpar_num\tline_num\tword_num\tleft\ttop\twidth\theight\tconf\ttext"
        measurements, inspected = [], []
        for frame in range(1800):
            start, end, word = (0, 180, "Opening") if frame < 180 else (180, 1800, "Approval")
            visible = start + 27 <= frame < end - 11
            if missing_scene and start == 180:
                visible = False
            if missing_interior and frame == 989:
                visible = False
            row = f"\n5\t1\t1\t1\t1\t1\t{0 if frame == unsafe else 200}\t200\t100\t30\t95\t{word}"
            text = header + (row if visible or frame == unsafe else "")
            measurements.append((frame, self.work / f"{frame}.png", text))

        class Judge:
            detail = "controlled caption pixels"

            def check(self, image, requests):
                inspected.append(int(image.stem))
                return {"watermark": False, "edits": dict.fromkeys(requests, True)}

        with patch.dict(e1.FILMS, {"16x9": e1.FILMS["16x9"]}, clear=True), \
                patch.object(e1.checklib, "probe", return_value={"format": {"duration": "60"}}), \
                patch.object(e1, "decoded_measurements", return_value=measurements):
            parts = e1.ocr_parts(self.ctx, self.product, "", [], self.work, visual=Judge())
        self.assertEqual(inspected, list(range(1800)))
        return parts

    def test_scene_start_at_six_seconds_allows_headline_entrance(self):
        parts = self.scan()
        self.assertTrue(all(ok for _, ok, _ in parts), parts)

    def test_boundary_and_final_frame_caption_geometry_still_fail(self):
        for frame in (0, 180, 1799):
            with self.subTest(frame=frame):
                self.assertFalse(self.scan(unsafe=frame)[0][1])

    def test_missing_scene_caption_still_fails(self):
        self.assertFalse(self.scan(missing_scene=True)[0][1])

    def test_missing_interior_caption_still_fails(self):
        self.assertFalse(self.scan(missing_interior=True)[0][1])

    def prepare_revision(self, body):
        (self.root / "bin").mkdir(exist_ok=True)
        (self.root / "05-brand").mkdir(exist_ok=True)
        self.brand = self.root / "05-brand/brand.json"
        self.brand.write_text(json.dumps({"name_approved": True, "price_approved": True}))
        (self.root / "05-brand/claims.md").write_text("Isolated fixture claims.\n")
        for name, _, _ in e1.FILMS.values():
            (self.product / name).write_bytes(b"v1")
        (self.root / "bin/engine.py").write_text(
            "import json, os, pathlib, sys\n"
            "root = pathlib.Path(os.environ['ZS_ENGINE_ROOT'])\n"
            "if 'test' in sys.argv:\n"
            "    brand = json.loads((root / '05-brand/brand.json').read_text())\n"
            "    assert brand['name_approved'] is not True\n"
            "    assert brand['price_approved'] is not True\n"
            "    print('Ran 20 tests in 0.01s')\n"
            "    sys.exit(0)\n" + body)

    def revise(self):
        return e1.fresh_revision(self.ctx, self.work, object())

    def test_path_bearing_scene_ids_are_rejected_before_revision(self):
        self.prepare_revision("(root / 'launched').write_text('unsafe')\nsys.exit(19)\n")
        for scene_id in (str(self.tmp / "escape"), "../escape", "a/../../escape", "a\\escape",
                         "C:\\escape", ".", "..", "bad\x00id"):
            with self.subTest(scene_id=scene_id):
                self.scenes[0]["id"] = scene_id
                (self.product / "scenes.json").write_text(json.dumps({"formats": {"16x9": {"scenes": self.scenes}}}))
                scratch = self.tmp / f"attempt-{len(list(self.tmp.glob('attempt-*')))}"
                scratch.mkdir()
                parts = e1.fresh_revision(self.ctx, scratch, object())
                self.assertFalse(all(ok for _, ok, _ in parts), parts)
                self.assertFalse((scratch / "engine/launched").exists(), "unsafe scene IDs reached the child")

    def test_revision_cannot_write_outside_scratch(self):
        outside = self.tmp / "outside"
        self.prepare_revision("(root / 'started').write_text('sandbox entered')\n"
                              f"pathlib.Path({str(outside)!r}).write_text('escaped')\nsys.exit(19)\n")
        parts = self.revise()
        self.assertFalse(parts[0][1], parts)
        self.assertFalse(outside.exists())
        self.assertTrue((self.work / "engine/started").is_file(), "sandbox did not launch the write probe")

    def test_descendants_cannot_follow_a_symlink_outside_scratch(self):
        outside = self.tmp / "outside"
        self.prepare_revision(
            "import subprocess\n"
            "(root / 'started').write_text('sandbox entered')\n"
            f"(root / 'escape').symlink_to({str(self.tmp)!r}, target_is_directory=True)\n"
            "child = 'from pathlib import Path; Path(\"escape/outside\").write_text(\"escaped\")'\n"
            "sys.exit(subprocess.run([sys.executable, '-B', '-c', child], cwd=root).returncode or 19)\n")
        self.assertFalse(self.revise()[0][1])
        self.assertFalse(outside.exists())
        self.assertTrue((self.work / "engine/started").is_file(), "sandbox did not launch the descendant probe")

    def test_approved_source_brand_uses_unapproved_test_fixture(self):
        self.prepare_revision("(root / 'launched').write_text('scratch write allowed')\nsys.exit(19)\n")
        original = self.brand.read_bytes()
        sh = self.ctx.sh
        # Exercise brand setup independently of host sandbox support, using only the offline fixture CLI.
        with patch.object(self.ctx, "sh", side_effect=lambda argv, **kw: sh(argv[3:], **kw)):
            parts = self.revise()
        tests = next(p for p in parts if "engine test --only product" in p[0])
        self.assertTrue(tests[1], tests)
        self.assertEqual(self.brand.read_bytes(), original)
        self.assertTrue((self.work / "engine/launched").is_file())
        from product import checks
        from product.tests import test_product
        result = unittest.TestResult()
        with patch.object(test_product, "REAL", self.work / "engine"), \
                patch.object(checks, "engine_root", return_value=self.work / "engine"):
            test_product.PlantedNameAndPrice("test_planted_brand_never_touches_the_real_file").run(result)
        self.assertTrue(result.wasSuccessful(), result.failures + result.errors)
        self.assertEqual(self.brand.read_bytes(), original)

    def test_missing_write_sandbox_fails_without_launching(self):
        self.prepare_revision("(root / 'launched').write_text('unsafe')\nsys.exit(19)\n")
        with patch.object(e1.shutil, "which", return_value=None):
            parts = self.revise()
        self.assertFalse(all(ok for _, ok, _ in parts), parts)
        self.assertFalse((self.work / "engine/launched").exists())

    def test_peak_measurements_remain_inside_revision_scratch(self):
        film = self.root / "audio.mp4"
        film.touch()
        self.ctx._e1_scratch = self.work

        def command(argv, **kwargs):
            dest = Path(argv[-1])
            self.assertTrue(dest.resolve().is_relative_to(self.work.resolve()))
            samples = array("d", [0.125])
            if sys.byteorder != "little":
                samples.byteswap()
            dest.write_bytes(samples.tobytes())
            return Cmd(argv, 0, "", 0)

        with patch.object(self.ctx, "sh", side_effect=command):
            self.assertEqual(e1.true_peak(self.ctx, film), 0.125)


if __name__ == "__main__":
    unittest.main()

"""A3 must reject directories skipped by manifest and index traversal."""
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
spec = importlib.util.spec_from_file_location("a3_symlinks", ENGINE / "08-audit/checks/A3.py")
a3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a3)

from _lib.hashing import sha256_file, sha256_json


def write_run(run):
    run.mkdir(parents=True)
    output = run / "result.txt"
    output.write_text("original output", encoding="utf-8")
    manifest = {
        "run_id": run.name, "pipeline": "fixture", "inputs": [],
        "outputs": [{"path": "result.txt", "sha256": sha256_file(output)}],
        "models": [], "prompt_versions": {}, "tools": {"fixture": "1"},
        "higgsfield": [], "ai_generated": False,
        "rights": {"inputs": ["original fixture"], "source": "fixture",
                   "licence": "CC0-1.0", "scope": "tests", "ai_disclosure": "none"},
    }
    manifest["content_digest"] = sha256_json(manifest)
    (run / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")


class A3DirectorySymlinks(unittest.TestCase):
    def test_ordinary_run_and_file_symlink_remain_discoverable(self):
        with tempfile.TemporaryDirectory(prefix="a3-symlink-") as tmp:
            outputs = Path(tmp) / "O"
            run = outputs / "ordinary"
            write_run(run)
            self.assertEqual(a3._run_dirs(outputs), [run])
            target = Path(tmp) / "original.txt"
            (run / "result.txt").rename(target)
            (run / "result.txt").symlink_to(target)
            self.assertEqual(a3._run_dirs(outputs), [run])

    def test_linked_run_cannot_hide_malformed_manifest_or_stale_hash(self):
        for location in ("linked", "container/.linked", "ordinary/seeded"):
            for defect in ("malformed", "stale"):
                with self.subTest(location=location, defect=defect), tempfile.TemporaryDirectory(prefix="a3-symlink-") as tmp:
                    outputs = Path(tmp) / "O"
                    write_run(outputs / "ordinary")
                    target = Path(tmp) / "hidden-run"
                    write_run(target)
                    if defect == "malformed":
                        (target / "manifest.json").write_text("{", encoding="utf-8")
                    else:
                        (target / "result.txt").write_text("edited output", encoding="utf-8")
                    link = outputs / location
                    link.parent.mkdir(parents=True, exist_ok=True)
                    link.symlink_to(target, target_is_directory=True)
                    with self.assertRaisesRegex(ValueError, "directory symlink"):
                        a3._run_dirs(outputs)

    def test_directory_cycle_is_rejected_without_following_it(self):
        with tempfile.TemporaryDirectory(prefix="a3-symlink-") as tmp:
            outputs = Path(tmp) / "O"
            write_run(outputs / "ordinary")
            (outputs / "ordinary" / "cycle").symlink_to(outputs, target_is_directory=True)
            with self.assertRaisesRegex(ValueError, "directory symlink"):
                a3._run_dirs(outputs)


if __name__ == "__main__":
    unittest.main()

"""A3 run discovery regressions; no verifier or engine command runs."""
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
spec = importlib.util.spec_from_file_location("a3_discovery", ENGINE / "08-audit/checks/A3.py")
a3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a3)


class A3Discovery(unittest.TestCase):
    def test_named_nested_run_is_discovered_with_or_without_its_manifest(self):
        for name in ("rerun", "retry-2026-11-20", "_rerun", ".rerun"):
            with self.subTest(name=name), tempfile.TemporaryDirectory(prefix="a3-discovery-") as tmp:
                outputs = Path(tmp) / "O"
                parent = outputs / "intel"
                run = parent / name
                run.mkdir(parents=True)
                (parent / "manifest.json").write_text('{"outputs": []}', encoding="utf-8")
                (run / "scan.jsonl").write_text("{}\n", encoding="utf-8")
                for manifest in (False, True):
                    with self.subTest(manifest=manifest):
                        if manifest:
                            (run / "manifest.json").write_text("{}", encoding="utf-8")
                        self.assertEqual(a3._run_dirs(outputs), [parent, run])

    def test_named_runs_in_nested_containers_do_not_require_parent_manifests(self):
        with tempfile.TemporaryDirectory(prefix="a3-discovery-") as tmp:
            outputs = Path(tmp) / "O"
            run = outputs / "intel" / "archive" / "rerun"
            run.mkdir(parents=True)
            (run / "scan.jsonl").write_text("{}\n", encoding="utf-8")
            self.assertEqual(a3._run_dirs(outputs), [run])

    def test_declared_artifact_subfolders_do_not_hide_a_nested_run(self):
        with tempfile.TemporaryDirectory(prefix="a3-discovery-") as tmp:
            outputs = Path(tmp) / "O"
            parent = outputs / "intel"
            artifacts = parent / "inputs" / "snapshots"
            artifacts.mkdir(parents=True)
            (artifacts / "source.json").write_text("{}", encoding="utf-8")
            (parent / "manifest.json").write_text(json.dumps({
                "inputs": [{"path": "inputs/snapshots/source.json"}], "outputs": []
            }), encoding="utf-8")
            self.assertEqual(a3._run_dirs(outputs), [parent])
            run = artifacts / "rerun"
            run.mkdir()
            self.assertEqual(a3._run_dirs(outputs), [parent, run])

    def test_top_level_seeded_folder_still_requires_a_manifest(self):
        with tempfile.TemporaryDirectory(prefix="a3-discovery-") as tmp:
            outputs = Path(tmp) / "O"
            run = outputs / "seeded"
            run.mkdir(parents=True)
            (run / "planted-secret-frame.png").write_bytes(b"frame")
            (run / "planted-secret-masked.png").write_bytes(b"masked")
            self.assertEqual(a3._run_dirs(outputs), [run])

    def test_versioned_runs_require_manifests_under_every_top_level_prefix(self):
        for folder in ("extra", "_extra", ".extra"):
            with self.subTest(folder=folder), tempfile.TemporaryDirectory(prefix="a3-discovery-") as tmp:
                outputs = Path(tmp) / "O"
                run = outputs / folder / "v1"
                run.mkdir(parents=True)
                (run / "final.mp4").write_bytes(b"unmanifested output")
                missing = [p.relative_to(outputs).as_posix() for p in a3._run_dirs(outputs)
                           if not (p / "manifest.json").is_file()]
                self.assertEqual(missing, [f"{folder}/v1"])
                (run / "manifest.json").write_text("{}", encoding="utf-8")
                self.assertEqual(a3._run_dirs(outputs), [run])
                self.assertTrue(all((p / "manifest.json").is_file() for p in a3._run_dirs(outputs)))


if __name__ == "__main__":
    unittest.main()

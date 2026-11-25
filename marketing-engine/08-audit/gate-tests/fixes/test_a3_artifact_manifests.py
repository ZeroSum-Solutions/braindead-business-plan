"""Listed application manifests are artifacts, not extra runs; no verifier runs."""
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
spec = importlib.util.spec_from_file_location("a3_artifacts", ENGINE / "08-audit/checks/A3.py")
a3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a3)

from _lib.hashing import sha256_file, sha256_json


def write_run(run, artifact, side="outputs"):
    manifest = {
        "run_id": run.name, "pipeline": "fixture", "inputs": [],
        "outputs": [], "models": [], "prompt_versions": {},
        "tools": {"fixture": "1"}, "higgsfield": [], "ai_generated": False,
        "rights": {"inputs": ["original fixture"], "source": "fixture",
                   "licence": "CC0-1.0", "scope": "tests", "ai_disclosure": "none"},
    }
    manifest[side].append({"path": artifact.relative_to(run).as_posix(),
                           "sha256": sha256_file(artifact)})
    if side == "inputs":
        output = run / "result.txt"
        output.write_text("fixture", encoding="utf-8")
        manifest["outputs"].append({"path": "result.txt", "sha256": sha256_file(output)})
    manifest["content_digest"] = sha256_json(manifest)
    (run / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")


class A3ArtifactManifests(unittest.TestCase):
    def test_listed_application_manifest_is_not_a_run(self):
        for side in ("inputs", "outputs"):
            with self.subTest(side=side), tempfile.TemporaryDirectory(prefix="a3-artifact-") as tmp:
                outputs = Path(tmp) / "O"
                run = outputs / "web" / "v1"
                asset = run / "source" / "manifest.json"
                asset.parent.mkdir(parents=True)
                asset.write_text('{"name":"Fixture app","start_url":"/"}', encoding="utf-8")
                write_run(run, asset, side)
                self.assertEqual(a3._run_dirs(outputs), [run])

    def test_indexed_application_manifest_is_not_a_run(self):
        with tempfile.TemporaryDirectory(prefix="a3-artifact-") as tmp:
            root = Path(tmp)
            outputs = root / "O"
            run = outputs / "web"
            asset = run / "source" / "manifest.json"
            asset.parent.mkdir(parents=True)
            asset.write_text('{"name":"Fixture app"}', encoding="utf-8")
            write_run(run, asset)
            manifest = json.loads((run / "manifest.json").read_text(encoding="utf-8"))
            manifest["outputs"][0] = {"asset_id": "fixture-app", "sha256": sha256_file(asset)}
            (run / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
            by_id = {"fixture-app": {"path": asset.relative_to(root).as_posix()}}
            self.assertEqual(a3._run_dirs(outputs, root, by_id), [run])

    def test_unlisted_manifest_still_requires_run_validation(self):
        for content in ("{}", "{", "[]"):
            with self.subTest(content=content), tempfile.TemporaryDirectory(prefix="a3-artifact-") as tmp:
                outputs = Path(tmp) / "O"
                run = outputs / "web"
                asset = run / "source" / "manifest.json"
                asset.parent.mkdir(parents=True)
                asset.write_text(content, encoding="utf-8")
                write_run(run, asset)
                manifest = json.loads((run / "manifest.json").read_text(encoding="utf-8"))
                manifest["outputs"] = []
                (run / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
                self.assertEqual(a3._run_dirs(outputs), [run, asset.parent])

    def test_artifact_manifest_cannot_declare_coverage_for_unlisted_files(self):
        with tempfile.TemporaryDirectory(prefix="a3-artifact-") as tmp:
            outputs = Path(tmp) / "O"
            run = outputs / "web"
            asset = run / "source" / "manifest.json"
            hidden = asset.parent / "rerun" / "result.txt"
            hidden.parent.mkdir(parents=True)
            hidden.write_text("unmanifested output", encoding="utf-8")
            asset.write_text(json.dumps({"outputs": [{"path": "rerun/result.txt"}]}), encoding="utf-8")
            write_run(run, asset)
            self.assertEqual(a3._run_dirs(outputs), [run, hidden.parent])

    def test_listed_manifest_with_run_identity_still_requires_validation(self):
        for identity in ("run_id", "pipeline"):
            with self.subTest(identity=identity), tempfile.TemporaryDirectory(prefix="a3-artifact-") as tmp:
                outputs = Path(tmp) / "O"
                run = outputs / "web"
                asset = run / "rerun" / "manifest.json"
                asset.parent.mkdir(parents=True)
                asset.write_text(json.dumps({identity: "fixture"}), encoding="utf-8")
                write_run(run, asset)
                self.assertEqual(a3._run_dirs(outputs), [run, asset.parent])


if __name__ == "__main__":
    unittest.main()

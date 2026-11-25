"""Named run manifests receive every A3 check; fixtures write only to temp dirs."""
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
spec = importlib.util.spec_from_file_location("a3_named", ENGINE / "08-audit/checks/A3.py")
a3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a3)

from _lib import manifest
from _lib.hashing import sha256_file, sha256_json
from verify.ctx import Cmd, Ctx, Shared


class FixtureCtx(Ctx):
    """Exercise the real manifest verifier in process; never launch a command."""
    def __init__(self, shared):
        super().__init__(shared, "A3")
        self.verified = []

    def verify(self, path):
        try:
            report = manifest.verify(path, asset_index={"assets": []})
            return Cmd([], 0 if report.ok else 1, json.dumps(report.as_dict()), 0)
        except (ValueError, AttributeError, TypeError):
            return Cmd([], 1, "invalid fixture manifest", 0)

    def engine(self, *args, **kwargs):
        assert len(args) == 3 and args[:2] == ("manifest", "verify")
        self.verified.append(Path(args[2]))
        return self.verify(Path(args[2]))

    def sh(self, argv, **kwargs):
        assert len(argv) == 6 and argv[1] == "--root" and argv[3:5] == ["manifest", "verify"]
        return self.verify(Path(argv[5]))


class A3NamedManifests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="a3-named-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.run = self.root / "07-outputs/acceptance-01/intel"
        self.run.mkdir(parents=True)
        self.canonical = self.write_manifest("manifest.json", "scan.jsonl")
        self.named = self.write_manifest("digest-manifest.json", "digest.html")
        self.shared = Shared(self.root, "a3-named-fixture")
        self.addCleanup(self.shared.close)

    def write_manifest(self, name, output):
        target = self.run / output
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("original fixture", encoding="utf-8")
        doc = {
            "run_id": name, "pipeline": "fixture", "inputs": [],
            "outputs": [{"path": output, "sha256": sha256_file(target)}],
            "models": [], "prompt_versions": {}, "tools": {"fixture": "1"},
            "higgsfield": [], "ai_generated": False,
            "rights": {"inputs": ["original fixture"], "source": "fixture",
                       "licence": "CC0-1.0", "scope": "tests", "ai_disclosure": "none"},
        }
        path = self.run / name
        self.write_doc(path, doc)
        return path

    def write_doc(self, path, doc):
        doc["content_digest"] = sha256_json({k: v for k, v in doc.items() if k != "content_digest"})
        path.write_text(json.dumps(doc), encoding="utf-8")

    def evaluate(self):
        a3.idx.build(self.root)
        cx = FixtureCtx(self.shared)
        return a3.run(cx), cx

    def test_every_named_manifest_is_verified_alongside_canonical(self):
        for name in ("digest-manifest.json", "v2-manifest.json", "manifest-rerun.json"):
            with self.subTest(name=name):
                self.named = self.named.rename(self.run / name)
                result, cx = self.evaluate()
                self.assertTrue(result["passed"], result)
                self.assertEqual(set(cx.verified), {self.canonical, self.named})

    def test_stale_digest_output_fails_after_review_index_is_refreshed(self):
        self.assertTrue(self.evaluate()[0]["passed"])
        (self.run / "digest.html").write_text("edited fixture", encoding="utf-8")
        result, _ = self.evaluate()
        self.assertFalse(result["passed"], result)
        self.assertFalse(result["parts"][2]["ok"], result)
        self.assertFalse(result["parts"][3]["ok"], result)
        self.assertIn("digest-manifest.json", result["parts"][2]["detail"])
        self.assertTrue(result["parts"][5]["ok"], result)

    def test_named_manifest_fields_and_content_digest_are_validated(self):
        original = self.named.read_text(encoding="utf-8")
        for defect in ("tools", "content_digest", "malformed"):
            with self.subTest(defect=defect):
                doc = json.loads(original)
                if defect == "tools":
                    del doc["tools"]
                    self.write_doc(self.named, doc)
                else:
                    self.named.write_text("{" if defect == "malformed" else
                                          json.dumps({**doc, "pipeline": "edited"}), encoding="utf-8")
                result, _ = self.evaluate()
                self.assertFalse(result["passed"], result)
                self.assertFalse(result["parts"][1]["ok"], result)
                self.assertIn("digest-manifest.json", result["parts"][1]["detail"])

    def test_named_manifest_does_not_replace_required_manifest_json(self):
        self.canonical.unlink()
        result, cx = self.evaluate()
        self.assertFalse(result["parts"][0]["ok"], result)
        self.assertFalse(result["passed"], result)
        self.assertIn(self.named, cx.verified)

    def test_named_manifest_covers_its_artifact_subfolders(self):
        self.named.unlink()
        self.named = self.write_manifest("digest-manifest.json", "pages/digest.html")
        result, _ = self.evaluate()
        self.assertTrue(result["passed"], result)

    def test_listed_application_manifest_is_an_artifact(self):
        app = self.run / "source/site-manifest.json"
        app.parent.mkdir()
        app.write_text('{"name":"Fixture app"}', encoding="utf-8")
        doc = json.loads(self.canonical.read_text(encoding="utf-8"))
        doc["outputs"].append({"path": "source/site-manifest.json", "sha256": sha256_file(app)})
        self.write_doc(self.canonical, doc)
        result, cx = self.evaluate()
        self.assertTrue(result["passed"], result)
        self.assertNotIn(app, cx.verified)


if __name__ == "__main__":
    unittest.main()

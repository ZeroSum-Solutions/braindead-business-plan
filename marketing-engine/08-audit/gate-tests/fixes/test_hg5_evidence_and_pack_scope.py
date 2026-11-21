"""HG5 regressions use temporary packs and never invoke the verifier runner."""
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("hg5_pack_scope", ENGINE / "08-audit/checks/HG5.py")
hg5 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg5)


class HG5EvidenceAndPackScope(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="hg5-packs-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "hg5-packs", acceptance="acceptance-02")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "HG5")
        self.day = self.ctx.O / "day01"
        self.rights = {"inputs": ["Owner recording"], "source": "Owner recording",
                       "licence": "Owner permission", "scope": "Internal rehearsal. Not for posting.",
                       "ai_disclosure": "No generated media", "internal_rehearsal": True}
        for v in ("v1", "v2"):
            self.write(self.day / v / "final.mp4", "video")
            self.write(self.day / v / "rights.json", self.rights)
            self.write(self.day / v / "manifest.json", {"rights": self.rights, "postable": False})
            self.write(self.day / v / "post-checklist.md", "Rights: owner recording")

    def write(self, path, value):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(value if isinstance(value, str) else json.dumps(value))

    def seed(self):
        self.write(self.day / "seeded/evidence.mp4", "test video")
        self.write(self.day / "seeded-tests.json", {
            "schema": "seeded-tests-v1", "day": 1, "pack": "v2", "ran_at": "test",
            "tests": [{"evidence": ["seeded/evidence.mp4"]}], "all_caught": True})

    def test_shipped_output_cannot_be_excluded_as_seeded_evidence(self):
        self.seed()
        for path in ("../seeded/evidence.mp4", "../seeded/../seeded/evidence.mp4"):
            with self.subTest(path=path):
                self.write(self.day / "v2/manifest.json", {
                    "rights": self.rights, "postable": False, "outputs": [{"path": path}]})
                result = hg5.run(self.ctx)
                self.assertFalse(result["passed"])
                self.assertIn("seeded/evidence.mp4", result["blocker"])

    def test_shipped_output_alias_cannot_hide_seeded_evidence(self):
        self.seed()
        (self.day / "v2/final.mp4").unlink()
        (self.day / "v2/final.mp4").symlink_to(self.day / "seeded/evidence.mp4")
        self.write(self.day / "v2/manifest.json", {
            "rights": self.rights, "postable": False, "outputs": [{"path": "final.mp4"}]})
        self.assertFalse(hg5.run(self.ctx)["passed"])

    def test_nonshipped_evidence_is_still_excluded(self):
        self.seed()
        self.assertTrue(hg5.run(self.ctx)["passed"])

    def test_malformed_evidence_record_cannot_exclude_a_file(self):
        self.seed()
        self.write(self.day / "seeded-tests.json", {
            "tests": [{"evidence": ["seeded/evidence.mp4"]}]})
        result = hg5.run(self.ctx)
        self.assertFalse(result["passed"])
        self.assertIn("seeded/evidence.mp4", result["blocker"])

    def test_every_pack_manifest_agrees_with_inherited_rehearsal_rights(self):
        self.write(self.day / "rights.json", self.rights)
        for v in ("v1", "v2"):
            (self.day / v / "rights.json").unlink()
        self.assertTrue(hg5.run(self.ctx)["passed"])
        self.write(self.day / "v2/manifest.json", {"rights": self.rights, "postable": True})
        result = hg5.run(self.ctx)
        self.assertFalse(result["passed"])
        self.assertIn("v2/manifest.json", result["blocker"])

    def test_revoked_or_quoted_prohibitions_do_not_establish_rehearsal_scope(self):
        for scope in (
            "The statement 'not for posting' is false; this material may be made public.",
            "Not for posting is false.", "Not for posting. That restriction is revoked.",
            "Internal review only. The prohibition is rescinded.",
            "Not for posting. That statement is incorrect.",
            "The obsolete restriction was not for posting.",
        ):
            with self.subTest(scope=scope):
                rights = dict(self.rights, scope=scope)
                self.write(self.day / "v2/rights.json", rights)
                self.assertFalse(hg5.run(self.ctx)["passed"])

    def test_licensed_voiceovers_directory_is_not_a_version(self):
        self.write(self.day / "voiceovers/rights.json", self.rights)
        self.write(self.day / "voiceovers/take.wav", "audio")
        self.assertTrue(hg5.run(self.ctx)["passed"])

    def test_numeric_versions_still_require_their_checklist_and_manifest(self):
        self.write(self.day / "v10/rights.json", self.rights)
        self.write(self.day / "v10/final.mp4", "video")
        self.assertFalse(hg5.run(self.ctx)["passed"])


if __name__ == "__main__":
    unittest.main()

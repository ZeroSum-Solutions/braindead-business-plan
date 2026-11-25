"""HG5 rights and scope regressions use temporary packs, never the verifier."""
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("hg5_jsonl_scope_formats", ENGINE / "08-audit/checks/HG5.py")
hg5 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg5)


class HG5JsonlScopeAndFormats(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="hg5-jsonl-scope-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "hg5-jsonl-scope", acceptance="acceptance-02")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "HG5")
        self.pack = self.ctx.O / "day01/v2"
        self.rights = {"inputs": ["Owner recording"], "source": "Owner recording",
                       "licence": "Owner permission", "scope": "Not for posting.",
                       "ai_disclosure": "No generated media", "internal_rehearsal": True}
        for version in ("v1", "v2"):
            pack = self.ctx.O / "day01" / version
            self.write(pack / "final.mp4", "video")
            self.write(pack / "rights.json", self.rights)
            self.write(pack / "manifest.json", {"rights": self.rights, "postable": False})
            self.write(pack / "post-checklist.md", "Rights: owner recording")

    def write(self, path, value):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(value if isinstance(value, str) else json.dumps(value))

    def test_unmanifested_jsonl_captions_require_rights(self):
        caption = self.ctx.O / "unlicensed/captions.jsonl"
        self.write(caption, '{"caption": "Publishable caption"}\n')
        result = hg5.run(self.ctx)
        self.assertFalse(result["passed"])
        self.assertIn(caption.relative_to(self.root).as_posix(), result["blocker"])

    def test_ledger_filename_alone_cannot_exempt_captions(self):
        ledger = self.ctx.O / "ledger.jsonl"
        self.write(ledger, '{"caption": "Publishable caption"}\n')
        result = hg5.run(self.ctx)
        self.assertFalse(result["passed"])
        self.assertIn(ledger.relative_to(self.root).as_posix(), result["blocker"])

    def test_unmanifested_jsonl_with_complete_ancestor_rights_passes(self):
        self.write(self.pack / "captions.jsonl", '{"caption": "Publishable caption"}\n')
        self.assertTrue(hg5.run(self.ctx)["passed"])

    def test_revoked_instruction_invalidates_rehearsal(self):
        for scope in ("Not for posting. This instruction has been revoked.",
                      "Not for posting. Posting instructions are rescinded.",
                      "Not for posting. The previous instruction is void."):
            with self.subTest(scope=scope):
                self.write(self.pack / "rights.json", dict(self.rights, scope=scope))
                self.assertFalse(hg5.run(self.ctx)["passed"])

    def test_unrelated_instruction_history_preserves_rehearsal(self):
        for scope in ("Not for posting. Superseded instructions retained for comparison.",
                      "Not for posting. Obsolete camera instructions retained for comparison."):
            with self.subTest(scope=scope):
                self.write(self.pack / "rights.json", dict(self.rights, scope=scope))
                self.assertTrue(hg5.run(self.ctx)["passed"])

    def test_additional_redistribution_restrictions_preserve_rehearsal(self):
        for scope in ("Not for posting; no redistribution.",
                      "Not for posting and no redistribution.",
                      "Not for posting; redistribution is not permitted.",
                      "Not for posting; no redistribution allowed."):
            with self.subTest(scope=scope):
                self.write(self.pack / "rights.json", dict(self.rights, scope=scope))
                self.assertTrue(hg5.run(self.ctx)["passed"])

    def test_redistribution_clause_cannot_hide_publication_permission(self):
        for scope in ("Not for posting; redistribution is allowed.",
                      "Not for posting; no redistribution; publication is approved.",
                      "Not for posting; no redistribution restrictions.",
                      "Not for posting; not no redistribution.",
                      "Not for posting; no redistribution without approval.",
                      "Not for posting; no redistribution is false."):
            with self.subTest(scope=scope):
                self.write(self.pack / "rights.json", dict(self.rights, scope=scope))
                self.assertFalse(hg5.run(self.ctx)["passed"])

    def test_unfamiliar_formats_with_complete_rights_pass(self):
        for name in ("deliverable.odt", "deliverable.unknown", "DELIVERABLE.ODT", "deliverable"):
            with self.subTest(name=name):
                self.write(self.pack / name, "Owner-authored deliverable")
                self.assertTrue(hg5.run(self.ctx)["passed"])

    def test_unfamiliar_formats_without_rights_report_coverage_gap(self):
        for name in ("deliverable.odt", "deliverable.unknown", "deliverable"):
            with self.subTest(name=name):
                target = self.ctx.O / "unlicensed" / name
                self.write(target, "Owner-authored deliverable")
                result = hg5.run(self.ctx)
                self.assertFalse(result["passed"])
                gaps = [part for part in result["parts"] if "has a rights.json" in part["name"]]
                self.assertEqual(len(gaps), 1)
                self.assertFalse(gaps[0]["ok"])
                self.assertIn(target.relative_to(self.root).as_posix(), gaps[0]["detail"])
                target.unlink()

    def test_unfamiliar_formats_still_require_complete_rights(self):
        self.write(self.pack / "deliverable.odt", "Owner-authored deliverable")
        self.write(self.pack / "rights.json", dict(self.rights, licence=""))
        result = hg5.run(self.ctx)
        self.assertFalse(result["passed"])
        self.assertIn("empty or malformed", result["blocker"])

    def test_explicitly_shipped_unfamiliar_formats_use_the_same_coverage(self):
        self.write(self.pack / "deliverable.odt", "Owner-authored deliverable")
        for field in ("outputs", "final"):
            with self.subTest(field=field):
                value = [{"path": "deliverable.odt"}] if field == "outputs" else "deliverable.odt"
                self.write(self.pack / "manifest.json", {"rights": self.rights, "postable": False, field: value})
                self.assertTrue(hg5.run(self.ctx)["passed"])


if __name__ == "__main__":
    unittest.main()

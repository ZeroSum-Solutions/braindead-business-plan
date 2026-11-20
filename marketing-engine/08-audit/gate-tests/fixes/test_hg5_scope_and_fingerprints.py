"""HG5 gate regressions; temporary packs only, no verifier runner."""
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("hg5_scope_fingerprints", ENGINE / "08-audit/checks/HG5.py")
hg5 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg5)


class HG5ScopeAndFingerprints(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="hg5-scope-fp-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "hg5-scope-fp", acceptance="acceptance-02")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "HG5")
        self.rights = {"inputs": ["Owner recording"], "source": "Owner recording",
                       "licence": "Owner permission", "scope": "Internal review only. Not for posting.",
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

    def test_approval_waivers_do_not_establish_posting_prohibitions(self):
        for scope in ("No posting approval is required.", "No publishing approval needed.",
                      "No posting permission is necessary.", "No posting restrictions apply.",
                      "Internal review only. No posting approval is required.",
                      "Not for posting; no posting approval is required.",
                      "Not for posting. No approval is required.",
                      "No posting; approval is not required.",
                      "No posting or approval is required.",
                      "No posting or fees are required.",
                      "No posting (approval is not required).",
                      "Not for posting. Posting approval is optional.",
                      "Internal review only; no approval needed before any public post."):
            with self.subTest(scope=scope):
                self.write(self.ctx.O / "day01/v2/rights.json", dict(self.rights, scope=scope))
                self.assertFalse(hg5.run(self.ctx)["passed"])

    def test_unrelated_negation_preserves_rehearsal_scope(self):
        for scope in ("Internal review only. Not for posting. No generated media.",
                      "Not postable: internal rehearsal, review and QC proof only.",
                      "Not for posting. The media is not generated.",
                      "Internal review only. Not for posting and no generated media.",
                      "No generated media. Internal review only. Not for posting.",
                      "Not for posting. No approval needed for media generation.",
                      "Never generated media; not for posting."):
            with self.subTest(scope=scope):
                self.write(self.ctx.O / "day01/v2/rights.json", dict(self.rights, scope=scope))
                self.assertTrue(hg5.run(self.ctx)["passed"])

    def test_negating_or_qualifying_rehearsal_restrictions_still_fails(self):
        for scope in ("Not not for posting. No generated media.",
                      "Not internal review only. No generated media.",
                      "Not for posting without approval. No generated media.",
                      "Not for posting unless approved. No generated media.",
                      "Not for posting; posting is not forbidden.",
                      "Not for posting is not required.",
                      "Internal review only is not necessary.",
                      "Internal review only. This is not required.",
                      "Not: not for posting.",
                      "Not for posting (except with consent).",
                      "Not for posting, except with consent.",
                      "Not for posting; no posting restrictions."):
            with self.subTest(scope=scope):
                self.write(self.ctx.O / "day01/v2/rights.json", dict(self.rights, scope=scope))
                self.assertFalse(hg5.run(self.ctx)["passed"])

    def test_fp_suffix_does_not_exempt_unlicensed_captions(self):
        for rel in ("unlicensed/caption.fp", "week/_work/events.json.fp"):
            with self.subTest(rel=rel):
                path = self.ctx.O / rel
                self.write(path, "A public caption for the campaign.")
                if rel.endswith(".json.fp"):
                    self.write(path.with_suffix(""), {})
                result = hg5.run(self.ctx)
                self.assertFalse(result["passed"])
                coverage = next(p for p in result["parts"] if p["name"].startswith("every postable file"))
                self.assertIn(path.relative_to(self.root).as_posix(), coverage["detail"])
                path.unlink()

    def test_only_real_cache_fingerprints_are_exempt_and_recorded(self):
        for week, work in (("week", "_work"), ("week", "_work-rehearsal"), ("week-d09", "_work")):
            path = self.ctx.O / week / work / "day-01/draft.json.fp"
            self.write(path, "a" * 24)
            self.write(path.with_suffix(""), {})
            self.write(path.with_name("rights.json"), self.rights)
            self.assertTrue(hg5.internal_fingerprint(self.ctx, path.relative_to(self.ctx.O).as_posix(), path))
            result = hg5.run(self.ctx)
            self.assertTrue(result["passed"])
            self.assertIn(path.relative_to(self.root).as_posix(), self.ctx.inputs)

    def test_fingerprint_shape_alone_does_not_exempt_other_locations(self):
        for rel in ("unlicensed/caption.fp", "week/_work/caption.fp", "week/published.json.fp"):
            with self.subTest(rel=rel):
                path = self.ctx.O / rel
                self.write(path, "a" * 24)
                result = hg5.run(self.ctx)
                self.assertFalse(result["passed"])
                self.assertIn(path.relative_to(self.root).as_posix(), result["blocker"])
                path.unlink()

    def test_cache_fingerprint_without_regular_cached_json_is_not_exempt(self):
        path = self.ctx.O / "week/_work/events.json.fp"
        self.write(path, "a" * 24)
        result = hg5.run(self.ctx)
        self.assertFalse(result["passed"])
        self.assertIn(path.relative_to(self.root).as_posix(), result["blocker"])
        cached = path.with_suffix("")
        cached.symlink_to(self.ctx.O / "day01/v1/manifest.json")
        result = hg5.run(self.ctx)
        self.assertFalse(result["passed"])
        self.assertIn(path.relative_to(self.root).as_posix(), result["blocker"])

    def test_explicitly_shipped_fingerprint_needs_rights(self):
        path = self.ctx.O / "week/_work/events.json.fp"
        self.write(path, "a" * 24)
        self.write(path.with_suffix(""), {})
        self.write(self.ctx.O / "day01/v2/manifest.json", {
            "rights": self.rights, "postable": False, "final": "../../week/_work/events.json.fp"})
        result = hg5.run(self.ctx)
        self.assertFalse(result["passed"])
        self.assertIn(path.relative_to(self.root).as_posix(), result["blocker"])


if __name__ == "__main__":
    unittest.main()

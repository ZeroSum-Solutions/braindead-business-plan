"""HG5 scope and non-use regressions; only temporary packs, no verifier runner."""
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("hg5_sol_findings", ENGINE / "08-audit/checks/HG5.py")
hg5 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg5)


class HG5SolFindings(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="hg5-sol-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "hg5-sol", acceptance="acceptance-02")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "HG5")
        self.rights = {"inputs": ["Owner recording"], "source": "Owner recording",
                       "licence": "Owner permission", "scope": "Internal only. Not for posting.",
                       "ai_disclosure": "No generated media", "internal_rehearsal": True}
        for acceptance in ("acceptance-01", "acceptance-02"):
            for version in ("v1", "v2"):
                self.write_pack(self.root / "07-outputs" / acceptance / "day01" / version)

    def write(self, path, value):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(value if isinstance(value, str) else json.dumps(value))

    def write_pack(self, path):
        self.write(path / "final.mp4", "video")
        self.write(path / "rights.json", self.rights)
        self.write(path / "manifest.json", {"rights": self.rights, "postable": False})
        self.write(path / "post-checklist.md", "Rights: owner recording")

    def test_uncovered_caption_in_selected_output_fails(self):
        caption = self.ctx.O / "unlicensed" / "caption.md"
        self.write(caption, "Public caption")
        result = hg5.run(self.ctx)
        self.assertFalse(result["passed"])
        self.assertIn(caption.relative_to(self.root).as_posix(), result["blocker"])

    def test_unselected_output_does_not_affect_selected_pack(self):
        self.write(self.root / "07-outputs/acceptance-01/unlicensed/caption.md", "Public caption")
        self.assertTrue(hg5.run(self.ctx)["passed"])

    def test_selected_seeded_evidence_is_excluded(self):
        self.write(self.ctx.O / "day01/seeded/evidence.mp4", "Test video")
        self.write(self.ctx.O / "day01/seeded-tests.json", {
            "schema": "seeded-tests-v1", "day": 1, "pack": "v2", "ran_at": "test",
            "tests": [{"evidence": ["seeded/evidence.mp4"]}], "all_caught": True})
        result = hg5.run(self.ctx)
        self.assertTrue(result["passed"])
        self.assertIn("1 declared test evidence", result["observed"])

    def test_unselected_seed_record_cannot_exempt_selected_media(self):
        self.write(self.ctx.O / "day01/seeded/evidence.mp4", "Postable video")
        self.write(self.root / "07-outputs/acceptance-01/day01/seeded-tests.json", {
            "schema": "seeded-tests-v1", "day": 1, "pack": "v2", "ran_at": "test",
            "tests": [{"evidence": ["seeded/evidence.mp4"]}], "all_caught": True})
        self.assertFalse(hg5.run(self.ctx)["passed"])

    def test_versions_are_discovered_in_selected_output(self):
        self.write_pack(self.ctx.O / "day01/v4")
        self.write(self.ctx.O / "day01/v4/post-checklist.md", "No rights line")
        result = hg5.run(self.ctx)
        self.assertFalse(result["passed"])
        self.assertIn("v4 the rights line", result["blocker"])

    def test_selected_pack_still_needs_v1_and_v2(self):
        (self.ctx.O / "day01/v2").rename(self.ctx.O / "day01/v3")
        result = hg5.run(self.ctx)
        self.assertFalse(result["passed"])
        self.assertIn("Day 1 has at least v1 and v2", result["blocker"])

    def test_explicit_video_non_use_needs_no_job_ids(self):
        for disclosure in ("Higgsfield was not used in this video.",
                           "Higgsfield wasn't used in this video.",
                           "No Higgsfield footage was used in these videos.",
                           "We did not use Higgsfield to create this video."):
            with self.subTest(disclosure=disclosure):
                self.assertFalse(hg5.higgsfield_used({"ai_disclosure": disclosure}))
                self.rights["ai_disclosure"] = disclosure
                for version in ("v1", "v2"):
                    self.write(self.ctx.O / "day01" / version / "rights.json", self.rights)
                self.assertTrue(hg5.run(self.ctx)["passed"])

    def test_video_non_use_cannot_hide_actual_use(self):
        for disclosure in ("Higgsfield was not used in this video's intro.",
                           "Higgsfield was not used in this video without permission.",
                           "Higgsfield was not used in this video; generated with Higgsfield.",
                           "It is not true that Higgsfield was not used in this video."):
            with self.subTest(disclosure=disclosure):
                self.assertTrue(hg5.higgsfield_used({"ai_disclosure": disclosure}))
        for field in ("source", "licence", "inputs"):
            with self.subTest(field=field):
                rights = {"ai_disclosure": "Higgsfield was not used in this video.",
                          field: ["Higgsfield generated footage"] if field == "inputs" else "Higgsfield generated footage"}
                self.assertTrue(hg5.higgsfield_used(rights))

    def test_does_not_apply_revokes_rehearsal_restrictions(self):
        for revocation in ("This prohibition does not apply.",
                           "These restrictions do not apply.",
                           "That rule did not apply.",
                           "This prohibition doesn't apply."):
            with self.subTest(revocation=revocation):
                rights = dict(self.rights, scope=f"Not for posting. {revocation}")
                self.write(self.ctx.O / "day01/v2/rights.json", rights)
                result = hg5.run(self.ctx)
                self.assertFalse(result["passed"])
                self.assertIn("scope does not say not for posting", result["blocker"])

    def test_additional_public_use_restrictions_preserve_rehearsal(self):
        for restriction in ("No public exhibition.", "Not for public exhibition.",
                            "No public use.", "No public exhibition permitted."):
            with self.subTest(restriction=restriction):
                rights = dict(self.rights, scope=f"Not for posting. {restriction}")
                self.write(self.ctx.O / "day01/v2/rights.json", rights)
                self.assertTrue(hg5.run(self.ctx)["passed"])

    def test_public_use_restrictions_do_not_hide_permissions_or_revocations(self):
        for scope in ("No public exhibition.",
                      "Not for posting. No public exhibition. Publication is allowed.",
                      "Not for posting. No public exhibition is false.",
                      "Not for posting. No public exhibition restrictions.",
                      "Not for posting. Not no public exhibition.",
                      "Not for posting. No public exhibition without permission.",
                      "Not for posting. No public exhibition. This prohibition does not apply."):
            with self.subTest(scope=scope):
                self.write(self.ctx.O / "day01/v2/rights.json", dict(self.rights, scope=scope))
                self.assertFalse(hg5.run(self.ctx)["passed"])

    def test_explicit_film_non_use_needs_no_job_ids(self):
        for disclosure in ("No Higgsfield footage was used in this film.",
                           "Higgsfield was not used in these films.",
                           "We did not use Higgsfield to create the film."):
            with self.subTest(disclosure=disclosure):
                rights = dict(self.rights, ai_disclosure=disclosure)
                self.assertFalse(hg5.higgsfield_used(rights))
                self.write(self.ctx.O / "day01/v2/rights.json", rights)
                self.assertTrue(hg5.run(self.ctx)["passed"])

    def test_film_non_use_cannot_hide_actual_use(self):
        negative = "No Higgsfield footage was used in this film"
        for disclosure in (f"{negative}; generated with Higgsfield.",
                           f"{negative} and generated with Higgsfield.",
                           f"{negative}'s intro.", f"{negative} without permission.",
                           f"It is not true that {negative}."):
            with self.subTest(disclosure=disclosure):
                rights = dict(self.rights, ai_disclosure=disclosure)
                self.assertTrue(hg5.higgsfield_used(rights))
                self.write(self.ctx.O / "day01/v2/rights.json", rights)
                self.assertFalse(hg5.run(self.ctx)["passed"])
        for field in ("source", "licence", "inputs"):
            with self.subTest(field=field):
                rights = dict(self.rights, ai_disclosure=f"{negative}.")
                rights[field] = ["Higgsfield generated footage"] if field == "inputs" else "Higgsfield generated footage"
                self.write(self.ctx.O / "day01/v2/rights.json", rights)
                self.assertFalse(hg5.run(self.ctx)["passed"])
                rights["job_ids"] = ["generation-job"]
                self.write(self.ctx.O / "day01/v2/rights.json", rights)
                self.assertTrue(hg5.run(self.ctx)["passed"])


if __name__ == "__main__":
    unittest.main()

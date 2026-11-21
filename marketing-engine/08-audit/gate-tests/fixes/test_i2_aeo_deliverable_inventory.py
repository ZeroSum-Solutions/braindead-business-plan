"""I2 binds AEO deliverables outside pages/ to their own current panel evidence."""
import unittest

import test_i2_sol_pairing as fixtures


class I2AEODeliverableInventory(unittest.TestCase):
    def setUp(self):
        self.fx = fixtures.I2SealedPairing()
        self.addCleanup(self.fx.doCleanups)
        self.fx.setUp()

    def test_unjudged_aeo_deliverables_fail_inventory(self):
        result = self.fx.check()
        self.assertTrue(result["passed"], result["parts"])
        for rel in ("aeo/answer.html", "aeo/page.md", "aeo/answer.txt", "aeo/Answer.HTML",
                    "aeo/campaign/answer.html", "aeo/campaign/page.md", "aeo/answer"):
            with self.subTest(rel=rel):
                page = self.fx.write(f"{self.fx.output}/{rel}", "Unjudged AEO answer.")
                try:
                    result = self.fx.check()
                    part = next(p for p in result["parts"] if p["name"] == "every shipped aeo example has passing, byte-bound panel evidence")
                    self.assertFalse(part["ok"], part["detail"])
                    self.assertIn(rel, part["detail"])
                    self.assertFalse(result["passed"])
                finally:
                    page.unlink()

    def test_bound_aeo_deliverables_pass_until_bytes_change(self):
        for n, rel in enumerate(("aeo/answer.html", "aeo/page.md", "aeo/campaign/answer.html")):
            with self.subTest(rel=rel):
                example = f"answer-{n}"
                self.fx.required["aeo"].append(example)
                self.fx.pack("aeo", example, rel)
                result = self.fx.check()
                self.assertTrue(result["passed"], result["parts"])
                page = self.fx.root / self.fx.output / rel
                judged = page.read_bytes()
                page.write_text("Changed since panel judgment.")
                try:
                    self.fx.assert_failure_mentions("bytes")
                finally:
                    page.write_bytes(judged)

    def test_passing_page_cannot_cover_an_unjudged_copy(self):
        self.fx.required["aeo"].append("answer")
        self.fx.pack("aeo", "answer", "aeo/answer.html")
        result = self.fx.check()
        self.assertTrue(result["passed"], result["parts"])
        judged = self.fx.root / self.fx.output / "aeo/answer.html"
        self.fx.write(f"{self.fx.output}/aeo/page.md", judged.read_text())
        self.fx.assert_failure_mentions("aeo/page.md")

    def test_aeo_supporting_evidence_stays_internal(self):
        for rel in ("aeo/claims.md", "aeo/evidence.md", "aeo/campaign/claims.txt",
                    "aeo/evidence/snapshots/source.txt", "aeo/preview/answer.html",
                    "aeo/site-fixes/llms.txt"):
            self.fx.write(f"{self.fx.output}/{rel}", "Supporting artifact.")
        result = self.fx.check()
        self.assertTrue(result["passed"], result["parts"])


if __name__ == "__main__":
    unittest.main()

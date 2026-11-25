"""I2 requires byte-bound panel evidence for every extensionless AEO page."""
import unittest

import test_i2_sol_pairing as fixtures


class I2ExtensionlessAEO(unittest.TestCase):
    def setUp(self):
        self.fx = fixtures.I2SealedPairing()
        self.addCleanup(self.fx.doCleanups)
        self.fx.setUp()

    def test_unjudged_extensionless_pages_fail_inventory(self):
        result = self.fx.check()
        self.assertTrue(result["passed"], result["parts"])
        for rel in ("aeo/pages/extra", "aeo/pages/campaign/extra"):
            with self.subTest(rel=rel):
                page = self.fx.write(f"{self.fx.output}/{rel}", "<html><body>Extra answer.</body></html>")
                try:
                    result = self.fx.check()
                    part = next(p for p in result["parts"] if p["name"] == "every shipped aeo example has passing, byte-bound panel evidence")
                    self.assertFalse(part["ok"], part["detail"])
                    self.assertIn(rel, part["detail"])
                    self.assertFalse(result["passed"])
                finally:
                    page.unlink()

    def test_judged_extensionless_candidate_passes_until_bytes_change(self):
        original = self.fx.root / self.fx.output / "aeo/pages/fixture/index.html"
        original.unlink()
        original.parent.rmdir()
        self.fx.pack("aeo", "aeo-page", "aeo/pages/fixture")
        result = self.fx.check()
        self.assertTrue(result["passed"], result["parts"])
        self.fx.write(f"{self.fx.output}/aeo/pages/fixture", "Changed after judgment")
        self.fx.assert_failure_mentions("bytes")

    def test_judged_page_cannot_cover_another_extensionless_page(self):
        self.fx.required["aeo"].append("extra")
        self.fx.pack("aeo", "extra", "aeo/pages/extra")
        result = self.fx.check()
        self.assertTrue(result["passed"], result["parts"])
        judged = self.fx.root / self.fx.output / "aeo/pages/extra"
        self.fx.write(f"{self.fx.output}/aeo/pages/another", judged.read_text())
        self.fx.assert_failure_mentions("aeo/pages/another")


if __name__ == "__main__":
    unittest.main()

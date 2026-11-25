"""I2 requires current, bound panel evidence for shipped .htm deliverables."""
import unittest

import test_i2_sol_pairing as fixtures


class I2HTMInventory(unittest.TestCase):
    def setUp(self):
        self.fx = fixtures.I2SealedPairing()
        self.addCleanup(self.fx.doCleanups)
        self.fx.setUp()

    def test_unjudged_htm_email_and_aeo_fail(self):
        result = self.fx.check()
        self.assertTrue(result["passed"], result["parts"])
        for kind, rel in (("email", "email/extra.htm"), ("aeo", "aeo/extra.htm"),
                          ("email", "email/campaign/Extra.HTM"), ("aeo", "aeo/campaign/Extra.HtM")):
            with self.subTest(rel=rel):
                page = self.fx.write(f"{self.fx.output}/{rel}", "Unjudged deliverable.")
                try:
                    result = self.fx.check()
                    part = next(p for p in result["parts"] if p["name"] ==
                                f"every shipped {kind} example has passing, byte-bound panel evidence")
                    self.assertFalse(part["ok"], part["detail"])
                    self.assertIn(rel, part["detail"])
                    self.assertFalse(result["passed"])
                finally:
                    page.unlink()

    def test_htm_candidates_pass_only_while_judged_bytes_match(self):
        for n, (kind, rel) in enumerate((("email", "email/extra.htm"), ("aeo", "aeo/extra.htm"),
                                         ("email", "email/campaign/Extra.HTM"), ("aeo", "aeo/campaign/Extra.HtM"))):
            with self.subTest(rel=rel):
                example = f"extra-{n}"
                self.fx.required[kind].append(example)
                self.fx.pack(kind, example, rel)
                result = self.fx.check()
                self.assertTrue(result["passed"], result["parts"])
                page = self.fx.root / self.fx.output / rel
                judged = page.read_bytes()
                page.write_text("Changed since panel judgment.")
                try:
                    result = self.fx.check()
                    self.assertFalse(result["passed"])
                    failed = " ".join(p["detail"] for p in result["parts"] if not p["ok"])
                    self.assertIn(rel, failed)
                    self.assertIn("bytes", failed)
                finally:
                    page.write_bytes(judged)


if __name__ == "__main__":
    unittest.main()

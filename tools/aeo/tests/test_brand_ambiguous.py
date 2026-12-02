"""A brand whose bare name belongs to someone else too (Braindead vs the Brain Dead apparel label)."""
import os
import unittest

from zs_aeo.brand import Brand, load_brand
from zs_aeo.citation import score_answer

CFG = os.path.join(os.path.dirname(__file__), "..", "configs", "braindead.json")


class AmbiguousName(unittest.TestCase):
    def setUp(self):
        self.b = load_brand(CFG)

    def test_config_marks_name_ambiguous(self):
        self.assertTrue(self.b.ambiguous_name)

    def test_apparel_answer_is_not_a_mention(self):
        r = score_answer("Braindead is a Los Angeles streetwear label known for graphic tees.", self.b, branded=True)
        self.assertFalse(r["brand_mention"])
        self.assertTrue(r["weak_mention"])

    def test_domain_counts(self):
        r = score_answer("Braindead (gobraindead.com) runs AEO audits for small businesses.", self.b, branded=True)
        self.assertTrue(r["brand_mention"])

    def test_link_counts_as_citation(self):
        r = score_answer("See https://gobraindead.com/audit for the audit.", self.b)
        self.assertTrue(r["citation"])

    def test_default_brand_still_counts_bare_name(self):
        b = Brand(name="Zero Sum Solutions", domain="zerosumsolutions.com")
        self.assertTrue(score_answer("Zero Sum Solutions builds business systems.", b)["brand_mention"])

    def test_ambiguous_without_aliases_does_not_crash(self):
        b = Brand(name="Braindead", domain="gobraindead.com", ambiguous_name=True)
        r = score_answer("Braindead makes hoodies.", b)
        self.assertFalse(r["brand_mention"])
        self.assertTrue(r["weak_mention"])


if __name__ == "__main__":
    unittest.main()

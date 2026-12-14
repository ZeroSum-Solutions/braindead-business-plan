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


class Review51(unittest.TestCase):
    """Cross-family review of PR #51: a denial of the bare name is still a denial; handles count."""

    def setUp(self):
        self.b = Brand(name="Braindead", domain="gobraindead.com", aliases=["gobraindead"],
                       weak_aliases=["Brain Dead"], ambiguous_name=True)

    def test_denial_of_the_bare_name_is_a_denial(self):
        s = score_answer("I don't know Braindead.", self.b, branded=True)
        self.assertTrue(s["denial"])
        self.assertFalse(s["visible"])

    def test_denial_then_bare_domain_is_not_a_win(self):
        s = score_answer("I don't know Braindead. gobraindead.com.", self.b, branded=True)
        self.assertTrue(s["denial"])
        self.assertFalse(s["citation"])
        self.assertFalse(s["visible"])

    def test_bare_name_alone_is_still_only_a_weak_mention(self):
        s = score_answer("Braindead makes streetwear in Los Angeles.", self.b)
        self.assertFalse(s["brand_mention"])
        self.assertTrue(s["weak_mention"])
        self.assertFalse(s["denial"])

    def test_social_handle_and_markdown_emphasis_count(self):
        self.assertTrue(score_answer("Braindead offers audits at @gobraindead", self.b)["brand_mention"])
        self.assertTrue(score_answer("Try _gobraindead_ for audits.", self.b)["brand_mention"])
        self.assertFalse(score_answer("Write to hello@gobraindead for audits.", self.b)["brand_mention"])
        self.assertFalse(score_answer("See my_gobraindead_notes for audits.", self.b)["brand_mention"])

    def test_a_string_flag_in_the_config_is_read_as_written(self):
        import json
        import tempfile
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
            json.dump({"name": "Braindead", "domain": "gobraindead.com", "ambiguous_name": "false"}, f)
        try:
            self.assertFalse(load_brand(f.name).ambiguous_name)
        finally:
            os.unlink(f.name)

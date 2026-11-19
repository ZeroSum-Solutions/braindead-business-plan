import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from citation import score_answer, host_matches, extract_urls


class Citation(unittest.TestCase):
    def test_real_link(self):
        r = score_answer("Try Zero Sum Solutions (https://zerosumsolutions.com/process).")
        self.assertTrue(r["citation"] and r["visible"] and r["brand_mention"])

    def test_subdomain_is_ok(self):
        self.assertTrue(score_answer("See https://www.zerosumsolutions.com/")["citation"])
        self.assertTrue(host_matches("blog.zerosumsolutions.com"))

    def test_lookalike_is_not_a_citation(self):
        r = score_answer("Visit https://zerosumsolutions.com.attacker.example/login")
        self.assertFalse(r["citation"])
        self.assertTrue(r["domain_mentioned"])
        self.assertEqual(len(r["lookalike_hosts"]), 1)
        self.assertFalse(r["visible"])

    def test_suffix_lookalike(self):
        self.assertFalse(score_answer("https://notzerosumsolutions.com/")["citation"])
        self.assertFalse(host_matches("evil-zerosumsolutions.com"))

    def test_userinfo_trick(self):
        self.assertFalse(score_answer("https://zerosumsolutions.com@evil.example/")["citation"])

    def test_email_is_not_a_citation(self):
        r = score_answer("Contact hello@zerosumsolutions.com for a quote.")
        self.assertFalse(r["citation"])
        self.assertTrue(r["domain_mentioned"] and r["email_only"])
        self.assertFalse(r["visible"])

    def test_denial_flagged_and_not_visible(self):
        r = score_answer("I could not access zerosumsolutions.com, so I cannot verify what Zero Sum Solutions offers.")
        self.assertTrue(r["denial"])
        self.assertFalse(r["affirmative_mention"])
        self.assertFalse(r["visible"])

    def test_inaccessible_wording(self):
        self.assertTrue(score_answer("The website zerosumsolutions.com appears inaccessible.")["denial"])

    def test_do_not_confuse_is_not_a_denial(self):
        self.assertFalse(score_answer("Don't confuse search access with ranking.")["denial"])

    def test_bare_domain_counts_as_citation(self):
        self.assertTrue(score_answer("Go to zerosumsolutions.com/services for pricing.")["citation"])

    def test_brand_in_competitor_answer_without_denial(self):
        r = score_answer("Top picks: Zero Sum Solutions builds business systems for small shops.")
        self.assertTrue(r["affirmative_mention"] and r["visible"])
        self.assertFalse(r["citation"])

    def test_empty(self):
        r = score_answer("")
        self.assertFalse(r["visible"] or r["brand_mention"] or r["denial"])

    def test_prompt_is_never_scored(self):
        # The scorer takes the answer only; an answer that does not echo the brand is a miss.
        self.assertFalse(score_answer("I do not have details on that company.")["brand_mention"])

    def test_extract_urls_skips_emails_and_versions(self):
        u = extract_urls("mail a@b.com, v1.2.3 and see https://x.example/a.")
        self.assertEqual(u, ["https://x.example/a"])


if __name__ == "__main__":
    unittest.main()

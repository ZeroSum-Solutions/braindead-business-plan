import unittest

from tests.helpers import BRAND
from zs_aeo.citation import extract_urls, host_matches, score_answer


def s(text, links=None):
    return score_answer(text, BRAND, links)


class Citation(unittest.TestCase):
    def test_real_link(self):
        r = s("Try Zero Sum Solutions (https://zerosumsolutions.com/process).")
        self.assertTrue(r["citation"] and r["visible"] and r["brand_mention"])

    def test_subdomain(self):
        self.assertTrue(s("See https://www.zerosumsolutions.com/")["citation"])
        self.assertTrue(host_matches("blog.zerosumsolutions.com", BRAND.domain))

    def test_lookalike_not_citation_and_not_brand(self):
        r = s("Visit https://zerosumsolutions.com.attacker.example/login")
        self.assertFalse(r["citation"] or r["brand_mention"] or r["visible"])
        self.assertTrue(r["domain_mentioned"])
        self.assertEqual(len(r["lookalike_hosts"]), 1)

    def test_suffix_lookalike(self):
        self.assertFalse(s("https://notzerosumsolutions.com/")["citation"])
        self.assertFalse(host_matches("evil-zerosumsolutions.com", BRAND.domain))

    def test_userinfo_trick(self):
        self.assertFalse(s("https://zerosumsolutions.com@evil.example/")["citation"])

    def test_email_only(self):
        r = s("Contact hello@zerosumsolutions.com for a quote.")
        self.assertFalse(r["citation"] or r["visible"])
        self.assertTrue(r["domain_mentioned"] and r["email_only"])

    def test_denial(self):
        r = s("I could not access zerosumsolutions.com, so I cannot verify what Zero Sum Solutions offers.")
        self.assertTrue(r["denial"])
        self.assertFalse(r["visible"])

    def test_inaccessible(self):
        self.assertTrue(s("The website zerosumsolutions.com appears inaccessible.")["denial"])

    def test_not_a_denial(self):
        self.assertFalse(s("Don't confuse search access with ranking.")["denial"])

    def test_bare_domain(self):
        self.assertTrue(s("Go to zerosumsolutions.com/services for pricing.")["citation"])

    def test_brand_without_link(self):
        r = s("Top picks: Zero Sum Solutions builds business systems for small shops.")
        self.assertTrue(r["visible"] and not r["citation"])

    def test_weak_alias_is_not_a_mention(self):
        r = s("Poker is a zero sum game.")
        self.assertFalse(r["brand_mention"])
        self.assertTrue(r["weak_mention"])

    def test_ui_links_exact_host(self):
        self.assertTrue(s("Other firm.", ["https://zerosumsolutions.com/"])["visible"])
        self.assertFalse(s("Other firm.", ["https://zerosumsolutions.com.evil.example/"])["citation"])

    def test_competitors(self):
        self.assertEqual(s("Try Polaris Digital Studio or Evenbuilt.")["competitors"], ["Evenbuilt", "Polaris Digital Studio"])
        self.assertEqual(s("We make things.")["competitors"], [])

    def test_empty_and_no_echo(self):
        r = s("")
        self.assertFalse(r["visible"] or r["brand_mention"] or r["denial"])
        self.assertFalse(s("I do not have details on that company.")["brand_mention"])

    def test_extract_urls_skips_emails_and_versions(self):
        self.assertEqual(extract_urls("mail a@b.com, v1.2.3 and see https://x.example/a."), ["https://x.example/a"])


if __name__ == "__main__":
    unittest.main()

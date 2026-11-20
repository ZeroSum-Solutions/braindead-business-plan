"""G1 sink regressions and the unchanged AEO suite with an isolated CRM fixture."""
import importlib.util
import io
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from _lib import paths
from aeo import lint, pagebuild

spec = importlib.util.spec_from_file_location("g1_sol_findings", ENGINE / "08-audit/checks/G1.py")
g1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g1)
CRM_CASE = "test_aeo_review_fixes.CrmPageSeparatesTheCallFromTheCheck.test_the_free_call_does_not_include_the_paid_check"


def crm_fixture(root, call="Start with a free 30-minute call with Devin.",
                check="The read-only check is paid at signing and counts toward the fee."):
    d = root / g1.A / "pages/crm-booking-inside-tools-you-already-use"
    d.mkdir(parents=True)
    md = ("---\nslug: crm-booking-inside-tools-you-already-use\ntitle: CRM booking steps\n"
          "description: The introductory call and the separate read-only check.\nprompt_id: 17\n"
          "published: 2026-11-19\nmodified: 2026-11-19\n---\n# CRM booking steps\n\n"
          f"## How does it start?\n{call}\n\n## What follows?\n{check}\n")
    (d / "page.md").write_text(md, encoding="utf-8")
    page = pagebuild.parse(md)
    template = (ENGINE / "06-templates/aeo/answer-page.html").read_text(encoding="utf-8")
    (d / "index.html").write_text(pagebuild.render_html(page, pagebuild.load_org(), template=template), encoding="utf-8")
    claims = "\n".join(f"| C{i} | {s} | E1 | pending | [ ] |" for i, s in enumerate(lint.page_sentences(page), 1))
    (d / "claims.md").write_text(claims, encoding="utf-8")
    return d


def isolate_crm(suite, root):
    class FixtureSuite(unittest.TestSuite):
        def run(self, result, debug=False):
            with patch.object(paths, "DEFAULT_ROOT", root):
                return super().run(result, debug)

    if isinstance(suite, unittest.TestSuite):
        return unittest.TestSuite(isolate_crm(test, root) for test in suite)
    return FixtureSuite([suite]) if suite.id() == CRM_CASE else suite


def run_aeo_suite():
    suite = unittest.defaultTestLoader.discover(str(ENGINE / "03-pipelines/aeo/tests"), pattern="test_*.py")
    with tempfile.TemporaryDirectory(prefix="g1-crm-fixture-") as tmp:
        root = Path(tmp)
        crm_fixture(root)
        result = unittest.TextTestRunner(verbosity=2).run(isolate_crm(suite, root))
    return not (result.wasSuccessful() and result.testsRun >= 20 and not result.skipped and not result.expectedFailures)


class Baseline(unittest.TestCase):
    def score(self, text, links=()):
        types = {i: "branded" if i <= 4 else "category" for i in range(1, 21)}
        rows = [{"id": i, "text": "An unrelated answer.",
                 "links": ["https://zerosumsolutions.com/source"] if i <= 9 else []} for i in types]
        rows[9].update(text=text, links=list(links))
        with patch.object(g1, "rjson", return_value={"results": rows}):
            return g1.baseline(SimpleNamespace(root=ENGINE), "capture.json", types)

    def test_foreign_urls_cannot_supply_a_standalone_domain_or_brand(self):
        for text in ("https://example.org/?ref=zerosumsolutions.com",
                     "https://example.org/?ref=zerosumsolutions.com/path",
                     "https://example.org/#zerosumsolutions.com",
                     "https://example.org/?ref=zerosumsolutions"):
            with self.subTest(text=text):
                got = self.score(text)
                self.assertEqual((got["citation"], got["category_visible"]), (9, "5/16"))

    def test_only_strong_affirmative_mentions_supply_visibility(self):
        for text in ("I cannot find Zero Sum Solutions.", "I can't access zerosumsolutions.com.",
                     "No reliable information about Zero Sum Solutions.", "Zero Sum Solutions is inaccessible.",
                     "This is a zero sum game.", "Email hello@zerosumsolutions.com.",
                     "See zerosumsolutions.com.attacker.example."):
            with self.subTest(text=text):
                self.assertEqual(self.score(text)["category_visible"], "5/16")

    def test_affirmation_survives_a_denial_in_another_sentence(self):
        for text in ("Zero Sum Solutions builds workflows.", "Zerosumsolutions builds workflows.",
                     "See zerosumsolutions.com/workflows.", "See https://zerosumsolutions.com/workflows.",
                     "I cannot open the site. Zero Sum Solutions builds workflows.",
                     "I cannot find Zero Sum Solutions.\nSee zerosumsolutions.com."):
            with self.subTest(text=text):
                self.assertEqual(self.score(text)["category_visible"], "6/16")

    def test_owned_sources_and_standalone_domains_still_count(self):
        for text, links in (("An unrelated answer.", ["https://www.zerosumsolutions.com/source"]),
                            ("See zerosumsolutions.com/workflows.", []),
                            ("https://example.org/?ref=zerosumsolutions.com zerosumsolutions.com", [])):
            with self.subTest(text=text):
                got = self.score(text, links)
                self.assertEqual((got["citation"], got["category_visible"]), (10, "6/16"))

    def test_denied_text_citation_is_separate_from_visibility(self):
        for text in ("I cannot open https://zerosumsolutions.com/.", "I cannot open zerosumsolutions.com."):
            with self.subTest(text=text):
                got = self.score(text)
                self.assertEqual((got["citation"], got["category_visible"]), (10, "5/16"))


class CrmIsolation(unittest.TestCase):
    def test_original_regression_runs_on_a_rendered_fixture(self):
        sys.path.insert(0, str(ENGINE / "03-pipelines/aeo/tests"))
        import test_aeo_review_fixes as original
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            crm_fixture(root)
            suite = unittest.defaultTestLoader.loadTestsFromTestCase(original.CrmPageSeparatesTheCallFromTheCheck)
            count = suite.countTestCases()
            result = unittest.TextTestRunner(stream=io.StringIO()).run(isolate_crm(suite, root))
            self.assertTrue(result.wasSuccessful())
            self.assertEqual(result.testsRun, count)
            self.assertEqual(result.skipped, [])
            self.assertEqual(paths.DEFAULT_ROOT, ENGINE)

    def test_original_regression_still_rejects_a_paid_check_in_the_free_call(self):
        sys.path.insert(0, str(ENGINE / "03-pipelines/aeo/tests"))
        import test_aeo_review_fixes as original
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            crm_fixture(root, "Start with a free 30-minute call with Devin. It includes five hours of read-only checks.")
            suite = unittest.defaultTestLoader.loadTestsFromTestCase(original.CrmPageSeparatesTheCallFromTheCheck)
            result = unittest.TextTestRunner(stream=io.StringIO()).run(isolate_crm(suite, root))
            self.assertEqual(result.testsRun, 1)
            self.assertEqual(len(result.failures), 1)

    def test_free_call_and_paid_check_survive_equivalent_fixture_wording(self):
        call = "Start with a free half-hour call with Devin."
        paid = "The separate read-only check requires payment at signing, credited toward the fee."
        with tempfile.TemporaryDirectory() as tmp:
            d = crm_fixture(Path(tmp), call, paid)
            page = pagebuild.parse((d / "page.md").read_text())
            self.assertEqual(lint.page_sentences(page), [call, paid])
            for name in ("claims.md", "index.html"):
                text = (d / name).read_text()
                self.assertIn(call, text)
                self.assertIn(paid, text)

    def test_isolation_keeps_other_test_failures(self):
        class Failure(unittest.TestCase):
            def runTest(self):
                self.assertEqual(paths.DEFAULT_ROOT, ENGINE)
                self.fail("planted independent failure")
        suite = isolate_crm(unittest.TestSuite([Failure()]), Path("unused-fixture"))
        result = unittest.TextTestRunner(stream=io.StringIO()).run(suite)
        self.assertEqual(result.testsRun, 1)
        self.assertEqual(len(result.failures), 1)

    def test_g1_runs_the_isolated_suite_and_keeps_the_test_floor(self):
        for rc, output, expected in ((0, "Ran 40 tests\nOK", True), (1, "Ran 40 tests\nFAILED", False),
                                     (0, "Ran 19 tests\nOK", False), (0, "Ran 40 tests\nOK (skipped=1)", False)):
            calls = []
            def sh(argv, **kw):
                calls.append((argv, kw))
                self.assertTrue(Path(kw["cwd"]).is_dir())
                self.assertIn("--aeo-suite", argv)
                return SimpleNamespace(ok=rc == 0, rc=rc, out=output)
            with self.subTest(rc=rc, output=output):
                ctx = SimpleNamespace(path=lambda p: ENGINE / p, sh=sh)
                self.assertEqual(g1.aeo_tests_part(ctx)[1], expected)
                self.assertEqual(len(calls), 1)
                self.assertFalse(Path(calls[0][1]["cwd"]).exists())


if __name__ == "__main__":
    if sys.argv[1:] == ["--aeo-suite"]:
        raise SystemExit(run_aeo_suite())
    unittest.main()

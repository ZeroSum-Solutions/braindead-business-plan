"""C1 outlier quotas and every-row checks require source-bound retained text."""
import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "c1_title_fixtures", Path(__file__).with_name("test_c1_passages_transcripts_graph.py"))
fixtures = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixtures)


class OutlierTitles(unittest.TestCase):
    def setUp(self):
        self.fixture = fixtures.PassageEvidence()
        self.fixture.setUp()
        self.addCleanup(self.fixture.doCleanups)
        self.case = self.fixture.case
        self.outliers = [r for r in self.case.obs if r["kind"] == "outlier"]

    def assert_rejected(self, count):
        result = self.fixture.evaluate()
        quota = self.case.part(result, "at least 30")
        self.assertTrue(quota["detail"].startswith(f"{count} distinct outlier uploads,"), quota)
        self.assertEqual(quota["ok"], count >= 30, quota)
        self.assertFalse(self.case.part(result, "each recorded outlier")["ok"])
        self.assertFalse(result["passed"])

    def test_retained_titles_keep_machine_parts_passing_and_wait_for_a_person(self):
        result = self.fixture.evaluate()
        self.assertTrue(all(p["ok"] for p in result["parts"]), result.get("blocker"))
        self.assertTrue(result.get("waiting_on_person"))
        self.assertFalse(result["passed"])

    def test_invented_titles_do_not_count_as_outliers(self):
        for i, row in enumerate(self.outliers):
            row["title"] = f"Invented outlier headline {i}"
        self.assert_rejected(0)

    def test_one_invented_title_fails_even_when_the_quota_is_met(self):
        self.outliers[0]["title"] = "An invented outlier headline"
        self.assert_rejected(39)

    def test_titles_from_other_retained_uploads_do_not_match(self):
        first, second = self.outliers[:2]
        first["title"], second["title"] = second["title"], first["title"]
        self.assert_rejected(38)

    def test_matching_forged_scan_title_cannot_replace_retained_text(self):
        row = self.outliers[0]
        row["title"] = "An invented matching scan headline"
        next(s for s in self.case.scan if s["url"] == row["source_url"])["title"] = row["title"]
        self.assert_rejected(39)


if __name__ == "__main__":
    unittest.main()

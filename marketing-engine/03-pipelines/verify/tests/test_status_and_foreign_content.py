"""Regressions for selected-run status and foreign-content offline bypasses."""
import argparse
import io
import json
from contextlib import redirect_stdout
from unittest import mock

from verify import cli, index
from verify.tests.test_verify import Tmp


class StatusRunTests(Tmp):
    def score(self, name, passed):
        self.put(f"08-audit/{name}/score.json", json.dumps({
            "run_id": name, "finished_at": "2026-11-20T00:00:00Z",
            "totals": {"earned": 100 if passed else 97, "possible": 100, "pass_mark": 98,
                       "pass": passed, "gates_green": 9, "gates_total": 9,
                       "gates": {f"HG{i}": {"green": True} for i in range(1, 10)},
                       "open_block_findings": [], "failed_rows": [] if passed else ["A1"],
                       "waiting_on_person": []}}))

    def invoke(self, *arguments):
        parser = argparse.ArgumentParser()
        cli.register(parser)
        args = parser.parse_args(["status", *arguments])
        output = io.StringIO()
        with mock.patch.object(cli, "_root", return_value=self.root), redirect_stdout(output):
            rc = cli._main(args)
        return rc, output.getvalue()

    def test_missing_selected_score_cannot_fall_back_to_a_passing_default(self):
        self.score("acceptance-01", True)
        selected = self.root / "08-audit/acceptance-02"
        selected.mkdir()
        rc, output = self.invoke("--run", "acceptance-02")
        self.assertEqual(rc, 1)
        self.assertIn("no score yet", output)
        self.assertIn("--run acceptance-02 --all", output)
        self.assertNotIn("result: PASS", output)
        self.assertEqual(list(selected.iterdir()), [])

    def test_selected_failure_is_reported_instead_of_a_passing_default(self):
        self.score("acceptance-01", True)
        self.score("acceptance-02", False)
        rc, output = self.invoke("--run", "acceptance-02")
        self.assertEqual(rc, 1)
        self.assertIn("run acceptance-02 finished", output)
        self.assertIn("score 97 of 100", output)
        self.assertIn("result: NOT PASSED", output)
        self.assertNotIn("acceptance-01", output)

    def test_selected_pass_is_reported_instead_of_a_failing_default(self):
        self.score("acceptance-01", False)
        self.score("acceptance-02", True)
        rc, output = self.invoke("--run", "acceptance-02")
        self.assertEqual(rc, 0)
        self.assertIn("run acceptance-02 finished", output)
        self.assertIn("result: PASS", output)
        self.assertNotIn("acceptance-01", output)

    def test_status_without_a_run_keeps_the_default(self):
        self.score("acceptance-01", True)
        self.score("acceptance-02", False)
        rc, output = self.invoke()
        self.assertEqual(rc, 0)
        self.assertIn("run acceptance-01 finished", output)
        self.assertIn("result: PASS", output)


class ForeignContentTests(Tmp):
    def setUp(self):
        super().setUp()
        self.put("07-outputs/acceptance-01/example.txt", "example\n")
        self.assertTrue(index.build(self.root)["ok"])
        self.page = self.root / "07-outputs/acceptance-01/review.html"
        self.original = self.page.read_text()

    def test_foreign_style_cannot_hide_an_image_load(self):
        for tag in ("svg", "math", "SVG", "MaTh"):
            with self.subTest(tag=tag):
                self.page.write_text(self.original +
                                     f'<{tag}><style><img src="https://example.invalid/probe.png"></style></{tag}>')
                result = index.check(self.root)
                self.assertFalse(result["ok"])
                self.assertTrue(any(f"{tag.lower()}: foreign content" in error for error in result["bad"]))

    def test_foreign_elements_are_rejected_even_without_loading_attributes(self):
        for element in ("<svg></svg>", "<math></math>", "<svg/>", "<math/>"):
            with self.subTest(element=element):
                self.page.write_text(self.original + element)
                result = index.check(self.root)
                self.assertFalse(result["ok"])
                self.assertTrue(result["bad"])

    def test_literal_foreign_markup_in_text_and_css_remains_allowed(self):
        self.page.write_text(self.original + '<p>&lt;svg&gt;&lt;math&gt;</p>'
                             '<style>body::before{content:"<svg><math>"}</style>')
        result = index.check(self.root)
        self.assertTrue(result["ok"], result)

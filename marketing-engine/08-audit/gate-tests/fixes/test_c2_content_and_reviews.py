"""C2 content, critique and cue regressions; external commands stay mocked."""
import copy
import importlib.util
import json
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "c2_content_fixture", Path(__file__).with_name("test_c2_acceptance.py"))
fixture = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixture)
c2 = fixture.c2


class ContentAndReviews(unittest.TestCase):
    def setUp(self):
        self.case = fixture.C2Acceptance()
        self.case.setUp()
        self.addCleanup(self.case.doCleanups)
        self.rules = fixture.lint.load_rules()
        self.claims = fixture.lint.load_claims(fixture.ENGINE)
        self.brand = {"price_approved": False, "name_approved": False,
                      "name": "Hidden Product", "name_candidates": ["Candidate One"]}
        self.case.write("03-pipelines/script/rules.json", self.rules)
        self.case.write("05-brand/brand.json", self.brand)
        self.case.write("05-brand/claims.md", "```json\n" + json.dumps(self.claims) + "\n```\n")

    def script(self, text):
        self.case.write(f"{c2.W}/day-01.md", text)
        doc = self.case.critique(1)
        doc["script_sha256"] = self.case.digest("day-01.md")
        self.case.write(f"{c2.W}/day-01/critique.json", doc)
        self.case.refresh_hashes()

    def test_all_content_rules_cover_cuts_and_shots_without_pipeline_help(self):
        clean = self.case.script(1)
        for section in ("Cuts", "Shots"):
            for rule, direction in (
                (2, 'Display "You will earn money" on screen.'),
                (2, 'Display "passive income" on screen.'),
                (2, 'Display "25% growth" on screen.'),
                (3, "Show the price $49 per month on screen."),
                (4, "Show Alex's studio in the background."),
                (5, "Show Laura and her client testimonial on screen."),
                (6, "Show Hidden Product on screen."),
                (6, "Show Candidate One on screen."),
                (7, "An AI avatar presents the build."),
            ):
                with self.subTest(section=section, rule=rule, direction=direction):
                    self.script(clean.replace(f"## {section}\n", f"## {section}\n{direction}\n"))
                    result = self.case.evaluate()
                    part = self.case.part(result, "own lint of all eight")
                    self.assertFalse(result["passed"], part)
                    self.assertFalse(part["ok"], part)
                    self.assertIn(f"cut rule {rule} in {section.lower()}", part["detail"])
                    self.assertTrue(self.case.part(result, "week manifest.json")["ok"])

    def test_approved_prices_and_names_and_generic_price_discussion_pass(self):
        for direction in ("We disagreed on price.", "Show $49 per month beside Hidden Product."):
            with self.subTest(direction=direction):
                self.case.write("05-brand/brand.json", {**self.brand, "price_approved": True, "name_approved": True})
                self.script(self.case.script(1).replace("## Cuts\n", f"## Cuts\n{direction}\n"))
                result = self.case.evaluate()
                self.assertTrue(result["passed"], result.get("blocker"))

    def test_malformed_findings_cannot_hide_behind_a_merge_reason(self):
        valid = {"id": "F1", "problem": "The hook overstates the supported facts."}
        for name in ("sol", "carbon"):
            for findings in ([None], [True], ["a critique"], [{}], [{"id": "F1"}],
                             [{"id": "F1", "problem": True}], [{"id": 1, "problem": "Bad claim"}],
                             [valid, None], [valid, valid]):
                with self.subTest(reviewer=name, findings=findings):
                    doc = self.case.critique(1)
                    original = copy.deepcopy(doc)
                    doc["reviewers"][name]["findings"] = findings
                    self.case.write(f"{c2.W}/day-01/critique.json", doc)
                    self.case.refresh_hashes()
                    self.case.assert_critique_rejected(1)
                    self.case.write(f"{c2.W}/day-01/critique.json", original)

    def test_empty_findings_require_typed_substantive_claim_checks(self):
        for name in ("sol", "carbon"):
            for checked in (True, "checked", {"claim": "The hook"}, [], [None], [True], [" "],
                            [{}], [{"claim": "The hook"}],
                            [{"claim": True, "supported_by": "D01"}],
                            [{"claim": "The hook", "supported_by": False}],
                            [{"claim": "The hook", "supported_by": " "}],
                            ["The hook matches the opening.", None]):
                with self.subTest(reviewer=name, checked=checked):
                    doc = self.case.critique(1)
                    original = copy.deepcopy(doc)
                    doc["reviewers"][name].update(findings=[], claims_checked=checked)
                    self.case.write(f"{c2.W}/day-01/critique.json", doc)
                    self.case.refresh_hashes()
                    self.case.assert_critique_rejected(1)
                    self.case.write(f"{c2.W}/day-01/critique.json", original)

    def test_real_findings_and_clean_claim_checks_remain_valid(self):
        for review in (
            {"findings": [{"id": "F1", "problem": "The hook overstates the supported facts."}]},
            {"findings": [{"id": "F1", "text": "The opening needs a concrete moment."}]},
            {"findings": [], "claims_checked": ["The hook matches the opening."]},
            {"findings": [], "claims_checked": [{"claim": "The hook matches the opening.", "supported_by": "D01"}]},
        ):
            with self.subTest(review=review):
                doc = self.case.critique(1)
                doc["reviewers"]["sol"].update(review)
                self.case.write(f"{c2.W}/day-01/critique.json", doc)
                self.case.refresh_hashes()
                result = self.case.evaluate()
                self.assertTrue(result["passed"], result.get("blocker"))

    def test_punctuation_alone_is_not_review_content(self):
        base = {"model": "gpt-6.1-sol", "family": "openai"}
        for content in (
            {"findings": [{"id": "F1", "problem": "..."}]},
            {"findings": [], "claims_checked": ["..."]},
            {"findings": [], "claims_checked": [{"claim": "...", "supported_by": "D01"}]},
        ):
            with self.subTest(content=content):
                self.assertFalse(c2.real_review({**base, **content}))

    def test_punctuation_in_cues_does_not_add_spoken_pauses(self):
        for cue in ("{{Cut. Move.}}", "{{Cut? Move?}}", "(Cut. Move.)"):
            with self.subTest(cue=cue):
                first = "Build. This week is real. " + cue
                text = self.case.script(1).replace('First line: "Monday starts the clock."',
                                                 f'First line: "{first}"').replace(
                    "## Script\nMonday starts the clock.",
                    "## Script\nBuild. This week is real. Cut moves change the picture.")
                report = fixture.lint.lint_text(text, known_events={"event-1"})
                self.assertTrue(report.ok, report.findings)
                self.assertEqual(report.stats["hook_seconds"], 1.92)
                meta, sections = c2.parse(text)
                self.assertEqual(c2.judge_script(meta, sections), [])
                self.script(text)
                result = self.case.evaluate()
                self.assertTrue(result["passed"], result.get("blocker"))

    def test_spoken_sentence_breaks_still_count(self):
        first = "Build. This. Week. Is real. {{Cut. Move.}}"
        text = self.case.script(1).replace('First line: "Monday starts the clock."',
                                         f'First line: "{first}"').replace(
            "## Script\nMonday starts the clock.", "## Script\nBuild. This. Week. Is real.")
        meta, sections = c2.parse(text)
        self.assertTrue(any("spoken hook 5 words, about 2.42 s" in e for e in c2.judge_script(meta, sections)))


if __name__ == "__main__":
    unittest.main()

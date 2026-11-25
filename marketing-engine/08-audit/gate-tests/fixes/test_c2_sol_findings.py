"""C2 regressions with real lint in temporary weeks; no verifier or external calls."""
import argparse
import contextlib
import importlib.util
import io
import json
import shutil
import unittest
from pathlib import Path
from unittest.mock import patch


spec = importlib.util.spec_from_file_location(
    "c2_sol_fixture", Path(__file__).with_name("test_c2_acceptance.py"))
fixture = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixture)
c2 = fixture.c2
from _lib import paths
from script import cli, lint


class SolFindings(unittest.TestCase):
    def setUp(self):
        self.case = fixture.C2Acceptance()
        self.case.setUp()
        self.addCleanup(self.case.doCleanups)
        self.case.write("data/events.jsonl", json.dumps({
            "id": "event-1", "evidence_links": [],
            "human_note": "We checked the build log today."}) + "\n")
        rules = lint.load_rules()
        self.case.write("03-pipelines/script/rules.json", rules)
        self.case.write("05-brand/brand.json", {})
        self.case.write("05-brand/claims.md", "```json\n{}\n```\n")
        for day in range(1, 9):
            critique = self.case.critique(day)
            for name, reviewer in critique["reviewers"].items():
                reviewer["model"] = rules["reviewers"][name]["models"][0]
            self.case.write(f"{c2.W}/day-{day:02d}/critique.json", critique)
        self.case.refresh_hashes()

    def evaluate(self):
        def engine(*args, **kwargs):
            self.assertIn(args[:2], (("script", "lint"), ("script", "verify-planted")))
            if args[:2] != ("script", "lint"):
                return fixture.Cmd(list(args), 0, "PASS", 0)
            output = io.StringIO()
            with patch.object(paths, "engine_root", return_value=self.case.root), \
                 contextlib.redirect_stdout(output):
                rc = cli.cmd_lint(argparse.Namespace(
                    paths=list(args[2:]), no_events=False, no_critique=False, json=False))
            return fixture.Cmd(list(args), rc, output.getvalue(), 0)

        with patch.object(self.case.ctx, "engine", side_effect=engine), \
             patch.object(c2, "script_tests", return_value=("script tests", True, "isolated")), \
             patch.object(c2.checklib, "panel_part", return_value=("panel", True, "isolated")):
            return c2.run(self.case.ctx)

    def write_script(self, text):
        self.case.write(f"{c2.W}/day-01.md", text)
        critique = self.case.critique(1)
        critique["script_sha256"] = self.case.digest("day-01.md")
        self.case.write(f"{c2.W}/day-01/critique.json", critique)
        self.case.refresh_hashes()

    def test_clean_week_passes_real_lint(self):
        result = self.evaluate()
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_duplicate_viewer_and_direction_headings_cannot_hide_begging(self):
        for heading in ("Hook", "Script", "On-screen text", "Ending", "Caption", "Cuts", "Shots"):
            with self.subTest(heading=heading):
                text = self.case.script(1).replace(
                    f"## {heading}\n", f"## {heading}\nPlease follow us.\n\n## {heading.upper()}\n")
                self.write_script(text)
                result = self.evaluate()
                self.assertTrue(self.case.part(result, "engine script lint exits 0")["ok"])
                own = self.case.part(result, "own lint of all eight")
                self.assertFalse(own["ok"], own)
                self.assertIn("duplicate", own["detail"])

    def test_duplicate_empty_sections_are_rejected(self):
        for heading in ("Hook", "Script", "On-screen text", "Ending", "Caption", "Cuts", "Shots"):
            with self.subTest(heading=heading):
                meta, sections = c2.parse(self.case.script(1).replace(
                    f"## {heading}\n", f"## {heading}\n\n##\t{heading}\n"))
                self.assertTrue(any("duplicate" in error for error in c2.judge_script(meta, sections)))

    def test_negated_and_other_future_actions_pass(self):
        for ending in (
            "We won’t find out until tomorrow.", "We will not know until Friday.",
            "Tomorrow, we'll retry the upload.", "Tomorrow, we will compare the takes.",
            "Tomorrow, we're going to reshoot the opening.",
            "Tomorrow, I am going to upload the cut.", "Tomorrow, we won't be ready.",
        ):
            with self.subTest(ending=ending):
                text = self.case.script(1).replace("ending_type: question", "ending_type: stakes").replace(
                    "What should we build tomorrow?", ending)
                self.assertTrue(lint.lint_text(text, claims={}, brand={}, known_events={"event-1"}).ok)
                meta, sections = c2.parse(text)
                self.assertEqual(c2.judge_script(meta, sections), [])

    def test_subject_led_prohibitions_pass_only_in_production_directions(self):
        meta, clean = c2.parse(self.case.script(1))
        for section in ("cuts", "shots"):
            for direction in (
                "I will not use an AI avatar.", "We won't include a digital human.",
                "They must not use a cloned voice.", "Alex does not film Laura.",
                "The team will never show Laura.", "I don’t use an AI avatar as the presenter.",
                "I never show Laura.",
            ):
                with self.subTest(section=section, direction=direction):
                    sections = {**clean, section: clean[section] + "\n" + direction}
                    errors = c2.judge_script(meta, sections) + c2.content_problems(
                        sections, {}, {}, {"private_names": ["Laura"]})
                    self.assertEqual(errors, [])
        for section in ("hook", "script", "on-screen text", "ending", "caption"):
            with self.subTest(section=section):
                sections = {**clean, section: clean[section] + "\nI will not use an AI avatar."}
                self.assertIn(f"cut rule 7 in {section}", c2.judge_script(meta, sections))

    def test_future_auxiliary_with_only_a_time_marker_is_not_a_stake(self):
        for ending in ("We will tomorrow.", "We will not tomorrow.", "We won't until tomorrow.",
                       "Tomorrow, we'll.", "Tomorrow, we're going to."):
            with self.subTest(ending=ending):
                self.assertFalse(c2.forward_stakes(ending))

    def test_subject_led_prohibitions_keep_conditional_and_affirmative_scope(self):
        meta, clean = c2.parse(self.case.script(1))
        for section in ("cuts", "shots"):
            for direction in (
                "I will not use an AI avatar unless the founder is absent.",
                "I will not use an AI avatar, but I will use a digital twin.",
                "I will not use an AI avatar in the opening and I will use it in the outro.",
                "I will not use an AI avatar in the opening, then Alex will show it.",
                "I will not use an AI avatar in the opening or I may use it in the outro.",
                "I will not use an AI avatar in the opening and I’ll use it in the outro.",
                "I will not use an AI avatar in the opening and we're going to feature it later.",
                "I will not use an AI avatar in the opening and I will be using it later.",
                "I will not use an AI avatar. Use a cloned voice.",
                'Display "I will not use an AI avatar."',
            ):
                with self.subTest(section=section, direction=direction):
                    sections = {**clean, section: clean[section] + "\n" + direction}
                    self.assertIn(f"cut rule 7 in {section}", c2.judge_script(meta, sections))

    def select_week(self):
        selected = self.case.root / "07-outputs/selected-run/week"
        shutil.copytree(self.case.root / c2.W, selected)
        shared = fixture.Shared(self.case.root, "selected-week-test", acceptance="selected-run")
        self.addCleanup(shared.close)
        self.case.ctx = fixture.Ctx(shared, "C2")
        return selected

    def test_lint_uses_selected_week_when_default_fails(self):
        self.select_week()
        self.case.write(f"{c2.W}/day-01.md", "Please follow us.")
        result = self.evaluate()
        self.assertTrue(self.case.part(result, "engine script lint exits 0")["ok"], result.get("blocker"))
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_clean_default_cannot_hide_selected_week_lint_failure(self):
        selected = self.select_week()
        (selected / "day-01.md").write_text("Please follow us.\n")
        result = self.evaluate()
        self.assertFalse(self.case.part(result, "engine script lint exits 0")["ok"])
        self.assertFalse(result["passed"])

    def test_missing_producer_hash_still_fails(self):
        for day in range(1, 9):
            critique = self.case.critique(day)
            critique.pop("script_sha256")
            self.case.write(f"{c2.W}/day-{day:02d}/critique.json", critique)
        self.case.refresh_hashes()
        result = self.evaluate()
        self.assertFalse(result["passed"])
        self.assertFalse(self.case.part(result, "every day has real Sol and Carbon critiques")["ok"])


if __name__ == "__main__":
    unittest.main()

"""C2 hook, question and camera-direction regressions; no verifier or engine commands."""
import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "c2_spoken_fixture", Path(__file__).with_name("test_c2_acceptance.py"))
fixture = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixture)
c2 = fixture.c2


class SpokenAndCuts(unittest.TestCase):
    def setUp(self):
        self.meta, self.sections = c2.parse(fixture.C2Acceptance().script(1))

    def judge(self, **changes):
        return c2.judge_script(self.meta, {**self.sections, **changes})

    def test_clean_script_passes(self):
        self.assertEqual(self.judge(), [])

    def test_hook_must_match_complete_spoken_tokens(self):
        for first, opening in (("We can.", "We cannot start the clock."),
                               ("We can.", "We can't start the clock."),
                               ("We start Monday.", "We start Mondays together."),
                               ("We can.", "We can-build this together.")):
            with self.subTest(first=first, opening=opening):
                bad = self.judge(hook='On-screen text: "Start the clock"\nFirst line: "' + first + '"',
                                 script=self.sections["script"].replace("Monday starts the clock.", opening, 1))
                self.assertIn("## Script does not open with the hook's First line", bad)

    def test_hook_normalizes_case_punctuation_and_spoken_cues(self):
        for first, opening in (("MONDAY starts, the clock!", "Monday starts the clock."),
                               ("(quietly) Monday starts the clock.", "{{cut}} Monday starts the clock."),
                               ("We can’t wait.", "We can't wait.")):
            with self.subTest(first=first):
                self.assertEqual(self.judge(
                    hook='On-screen text: "Start the clock"\nFirst line: "' + first + '"',
                    script=self.sections["script"].replace("Monday starts the clock.", opening, 1)), [])

    def test_question_needs_spoken_text_in_every_variant(self):
        for empty in ("?", "...?!?", "— ?", "{{pause}}?", "(pause)?", "123?"):
            for ending in (f'Line: "{empty}"', f'A (if yes): "Why?"\nB (if no): "{empty}"'):
                with self.subTest(ending=ending):
                    self.assertIn("ending is not a real question", self.judge(ending=ending))

    def test_short_real_question_passes(self):
        self.assertEqual(self.judge(ending='Line: "Why?"'), [])

    def test_camera_rules_apply_to_viewer_text_cuts_and_shots_independently(self):
        for section in ("hook", "script", "on-screen text", "ending", "caption", "cuts", "shots"):
            for direction, expected in (("Alex’s studio is in the background.", "cut rule 4"),
                                        ("An AI avatar presents the build.", "cut rule 7")):
                with self.subTest(section=section, direction=direction):
                    bad = self.judge(**{section: self.sections[section] + "\n" + direction})
                    self.assertTrue(any(expected in problem for problem in bad), bad)

    def test_combined_camera_direction_fails_both_rules(self):
        bad = self.judge(shots=self.sections["shots"] + "\nShot list:\n1. An AI avatar presents from Alex’s studio.")
        for rule in (4, 7):
            self.assertTrue(any(f"cut rule {rule}" in problem for problem in bad), bad)

    def test_camera_rule_variants_match_the_forbidden_terms(self):
        for rule, directions in ((4, ("Alex's company", "his studio", "his other company", "side business")),
                                 (7, ("AI avatars", "AI-generated people", "digital humans", "cloned voice",
                                      "voice clones", "synthetic hosts", "virtual presenters"))):
            for direction in directions:
                with self.subTest(direction=direction):
                    bad = self.judge(cuts=direction)
                    self.assertTrue(any(f"cut rule {rule}" in problem for problem in bad), bad)

    def test_each_bad_input_fails_row_even_when_pipeline_reports_pass(self):
        case = fixture.C2Acceptance()
        case.setUp()
        self.addCleanup(case.doCleanups)
        clean = case.script(1)
        attacks = (
            clean.replace('First line: "Monday starts the clock."', 'First line: "We can."').replace(
                "## Script\nMonday starts the clock.", "## Script\nWe cannot start the clock."),
            clean.replace('Line: "What should we build tomorrow?"', 'Line: "?"'),
            clean + "\nShot list:\n1. An AI avatar presents from Alex’s studio.\n",
        )
        for text in attacks:
            with self.subTest(text=text):
                case.write(f"{c2.W}/day-01.md", text)
                critique = case.critique(1)
                critique["script_sha256"] = case.digest("day-01.md")
                case.write(f"{c2.W}/day-01/critique.json", critique)
                case.refresh_hashes()
                result = case.evaluate()
                self.assertFalse(result["passed"])
                self.assertFalse(case.part(result, "own lint of all eight")["ok"])
                self.assertTrue(case.part(result, "week manifest.json")["ok"])


if __name__ == "__main__":
    unittest.main()

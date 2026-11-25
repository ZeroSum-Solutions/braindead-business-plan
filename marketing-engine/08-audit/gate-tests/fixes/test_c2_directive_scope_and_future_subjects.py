"""Pure lint regressions; no verifier, engine commands or external calls."""
import importlib.util
import unittest
from pathlib import Path


spec = importlib.util.spec_from_file_location(
    "c2_scope_fixture", Path(__file__).with_name("test_c2_acceptance.py"))
fixture = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixture)
c2 = fixture.c2


class DirectiveScopeAndFutureSubjects(unittest.TestCase):
    def setUp(self):
        self.text = fixture.C2Acceptance().script(1)
        self.meta, self.sections = c2.parse(self.text)

    def errors(self, section, direction):
        sections = {**self.sections, section: self.sections[section] + "\n" + direction}
        return c2.judge_script(self.meta, sections) + c2.content_problems(
            sections, {}, {}, {"private_names": ["Laura", "Mark"]})

    def test_prohibition_cannot_hide_affirmative_pronoun_reuse(self):
        for section in ("cuts", "shots"):
            for subject, rule in (("an AI avatar", 7), ("Laura", 5)):
                pronoun = "it" if rule == 7 else "her"
                for separator in (" — ", " – ", " - ", ": ", ", ", "; ", ". ", "\n"):
                    direction = (f"Do not use {subject} in the opening{separator}"
                                 f"show {pronoun} in the outro.")
                    with self.subTest(section=section, direction=direction):
                        self.assertIn(f"cut rule {rule} in {section}", self.errors(section, direction))

    def test_ordinary_subjects_with_future_actions_and_deadlines_pass(self):
        for ending in (
            "The upload must work tomorrow, or we miss Monday's release.",
            "The booking form will open tomorrow.",
            "Our first cut needs to ship by Monday.",
            "Tomorrow, the editor is going to test the upload.",
            "The captions have to be ready tomorrow.",
        ):
            with self.subTest(ending=ending):
                text = self.text.replace("ending_type: question", "ending_type: stakes").replace(
                    "What should we build tomorrow?", ending)
                self.assertTrue(fixture.lint.lint_text(
                    text, claims={}, brand={}, known_events={"event-1"}).ok)
                meta, sections = c2.parse(text)
                self.assertEqual(c2.judge_script(meta, sections), [])

    def test_ordinary_subjects_do_not_make_past_events_or_markers_stakes(self):
        for ending in ("The upload worked tomorrow.", "The booking form opened on Monday.",
                       "Our first cut missed the deadline.", "Tomorrow, the editor was going to test.",
                       "The upload must tomorrow.", "The upload will tomorrow."):
            with self.subTest(ending=ending):
                self.assertFalse(c2.forward_stakes(ending))

    def test_shared_negation_covers_coordinated_prohibited_actions(self):
        for section in ("cuts", "shots"):
            for direction in (
                "Do not show Laura or use an AI avatar.",
                "Do not use an AI avatar or show Laura.",
                "Do not show Laura and use an AI avatar.",
                "I will not show Laura or use an AI avatar in any shot.",
                "Do not show Laura or Mark or use an AI avatar or a cloned voice.",
            ):
                with self.subTest(section=section, direction=direction):
                    self.assertEqual(self.errors(section, direction), [])

    def test_shared_negation_does_not_exempt_new_affirmative_subjects(self):
        for section in ("cuts", "shots"):
            for direction in (
                "Do not show Laura or use an AI avatar, but show it in the outro.",
                "Do not show Laura or I will use an AI avatar.",
                "Do not use an AI avatar or Alex will show Laura.",
            ):
                with self.subTest(section=section, direction=direction):
                    self.assertTrue(self.errors(section, direction))

    def test_pronouns_after_a_new_concrete_subject_are_not_avatar_reuse(self):
        for section in ("cuts", "shots"):
            direction = "No AI avatar in any shot. Show the real desk; record it in the outro."
            with self.subTest(section=section):
                self.assertEqual(self.errors(section, direction), [])


if __name__ == "__main__":
    unittest.main()

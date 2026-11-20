"""Pure C2 regressions; no verifier, engine command, or external service runs."""
import importlib.util
import unittest
from pathlib import Path


spec = importlib.util.spec_from_file_location(
    "c2_stakes_fixture", Path(__file__).with_name("test_c2_acceptance.py"))
fixture = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixture)
c2 = fixture.c2


class StakesAndProhibitions(unittest.TestCase):
    def setUp(self):
        self.meta, self.sections = c2.parse(fixture.C2Acceptance().script(1))

    def ending_errors(self, ending):
        return c2.judge_script({**self.meta, "ending_type": "stakes"},
                               {**self.sections, "ending": f'Line: "{ending}"'})

    def direction_errors(self, section, direction):
        sections = {**self.sections, section: self.sections[section] + "\n" + direction}
        return c2.judge_script(self.meta, sections) + c2.content_problems(
            sections, {}, {}, {"private_names": ["Laura", "Mark"]})

    def test_past_events_and_marker_only_endings_are_not_stakes(self):
        for ending in (
            "We worked until lunch.", "We worked until tomorrow.",
            "We shipped on Monday.", "We missed the deadline.",
            "Day 8 was hard.", "We saw friends and family.",
            "We fixed it in 3 days.", "We said tomorrow would be different.",
            "Tomorrow, we worked on the upload.", "Tomorrow's recap was cancelled.",
            "Tomorrow: our test failed.", "Tomorrow.", "The deadline.",
            "We were going to ship tomorrow.",
        ):
            with self.subTest(ending=ending):
                self.assertIn("ending is not a real stakes", self.ending_errors(ending))

    def test_forward_steps_and_stakes_pass(self):
        for ending in (
            "We'll find out whether the upload works.",
            "Tomorrow, we explain why we reversed the call.",
            "We ship the booking form tomorrow.",
            "By Monday, we will test the booking form.",
            "We have until Friday to fix the upload.",
            "If we miss Monday, we won't be ready.",
            "Tomorrow, a Thanksgiving look at how we film.",
            "Tomorrow: our Monday recap, and how three of us stay on track.",
            "A date moved. Tomorrow's recap says which, and how we stay on track.",
            "We worked until lunch. Tomorrow, we fix the upload.",
        ):
            with self.subTest(ending=ending):
                self.assertEqual(self.ending_errors(ending), [])

    def test_every_ending_option_needs_a_forward_step(self):
        sections = {**self.sections, "ending":
                    'A (if ready): "Tomorrow, we test the upload."\n'
                    'B (if late): "We worked until lunch."'}
        self.assertIn("ending is not a real stakes", c2.judge_script(
            {**self.meta, "ending_type": "stakes"}, sections))

    def test_private_material_prohibitions_pass_only_as_directions(self):
        for section in ("cuts", "shots"):
            for direction in ("Do not show Laura.", "Never film Mark.",
                              "Do not show Laura or Mark.", "Laura must not appear."):
                with self.subTest(section=section, direction=direction):
                    self.assertEqual(self.direction_errors(section, direction), [])
        for section in ("hook", "script", "on-screen text", "ending", "caption"):
            with self.subTest(section=section):
                self.assertIn(f"cut rule 5 in {section}",
                              self.direction_errors(section, "Do not show Laura."))

    def test_private_material_prohibitions_cannot_hide_display_instructions(self):
        for section in ("cuts", "shots"):
            for direction in (
                "Show Laura.", "Do not show Laura. Show Mark.",
                "Do not show Laura, but show Mark.",
                "Do not show Laura unless she is needed.",
                "Do not show Laura and show her testimonial.",
                'Display "Do not show Laura."',
                "Do not show Laura. Show Laura.",
            ):
                with self.subTest(section=section, direction=direction):
                    self.assertIn(f"cut rule 5 in {section}",
                                  self.direction_errors(section, direction))

    def test_for_the_presenter_is_a_valid_prohibition_complement(self):
        for section in ("cuts", "shots"):
            with self.subTest(section=section):
                self.assertEqual(self.direction_errors(
                    section, "Do not use an AI avatar for the presenter."), [])

    def test_presenter_complement_cannot_hide_display_instructions(self):
        for section in ("cuts", "shots"):
            for direction in (
                "Use an AI avatar for the presenter.",
                "Do not use an AI avatar for the presenter, but show it in the outro.",
                "Do not use an AI avatar for the presenter or show it in the outro.",
                "Do not use an AI avatar for the presenter unless the founder is absent.",
                'Display "Do not use an AI avatar for the presenter."',
                "Do not use an AI avatar for the presenter. Use a cloned voice.",
            ):
                with self.subTest(section=section, direction=direction):
                    self.assertIn(f"cut rule 7 in {section}",
                                  self.direction_errors(section, direction))


if __name__ == "__main__":
    unittest.main()

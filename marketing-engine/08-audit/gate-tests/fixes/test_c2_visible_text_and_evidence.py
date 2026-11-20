"""C2 lint regressions; no verifier, engine commands or external services."""
import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "c2_visible_fixture", Path(__file__).with_name("test_c2_acceptance.py"))
fixture = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixture)
c2 = fixture.c2


class VisibleTextAndEvidence(unittest.TestCase):
    def setUp(self):
        self.text = fixture.C2Acceptance().script(1)
        self.meta, self.sections = c2.parse(self.text)

    def errors(self, section, direction):
        return c2.judge_script(self.meta, {
            **self.sections, section: self.sections[section] + "\n" + direction})

    def test_begging_in_cuts_and_shots_is_rejected(self):
        for section in ("cuts", "shots"):
            for direction in ('Show the text "Please follow us".',
                              'Overlay: “Please subscribe”.', 'Caption: Please share this.'):
                with self.subTest(section=section, direction=direction):
                    self.assertIn(f"begging in {section}", self.errors(section, direction))

    def test_explicit_camera_prohibitions_are_allowed_in_directions(self):
        for section in ("cuts", "shots"):
            for direction in (
                "No AI avatar may appear; record only the real desk.",
                "No AI avatars.", "Never show an AI avatar.",
                "Do not use an AI avatar in any shot.",
                "Don't include a digital human.",
                "Avoid AI-generated people.", "Exclude Alex’s studio.",
                "An AI avatar must not appear.",
                "AI avatars are forbidden.", "No cloned voice may be used.",
                "Shot list:\n1. No AI avatar may appear.",
                "No AI avatars or AI-generated people.",
                "Do not use an AI avatar or a cloned voice.",
            ):
                with self.subTest(section=section, direction=direction):
                    self.assertEqual(self.errors(section, direction), [])

    def test_prohibitions_do_not_hide_affirmative_camera_instructions(self):
        for direction in (
            "No camera shake. An AI avatar presents the build.",
            "No AI avatar may appear; an AI avatar presents the build.",
            "Do not use an AI avatar, but show a digital twin.",
            "No AI avatar may appear. Use a cloned voice.",
            "No AI avatar may appear; show Alex's studio.",
            "Do not avoid the AI avatar.", "No AI avatar ban applies.",
            "No restrictions on an AI avatar.",
            "Do not use an AI avatar unless the founder is absent.",
            'Show the text "No AI avatar may appear".',
            "No AI avatar in the opening, use it in the ending.",
            "No AI avatar as the presenter, use it in the background.",
            "Do not use an AI avatar in shot one and feature a digital twin in shot two.",
            "No AI avatar in a shot showing a cloned voice presenter.",
        ):
            with self.subTest(direction=direction):
                self.assertTrue(any(e.startswith("cut rule") for e in self.errors("shots", direction)))

    def test_camera_prohibition_exemption_does_not_apply_to_viewer_copy(self):
        for section in ("hook", "script", "on-screen text", "ending", "caption"):
            with self.subTest(section=section):
                self.assertIn(f"cut rule 7 in {section}",
                              self.errors(section, "No AI avatar may appear."))

    def test_substantive_human_note_matches_its_event_record(self):
        note = "We checked the build log today."
        for recorded in (note, "human: " + note, "HUMAN: " + note):
            with self.subTest(recorded=recorded):
                self.assertTrue(c2.human_evidence("human: " + note, {"human_note": recorded}))

    def test_human_note_must_belong_to_the_linked_event(self):
        note = "human: We checked the build log today."
        for event in (None, {}, {"id": "event-1"},
                      {"human_note": "A meeting changed the filming plan."}):
            with self.subTest(event=event):
                self.assertFalse(c2.human_evidence(note, event))

    def test_placeholder_notes_fail_even_when_recorded_on_the_event(self):
        for note in ("........", "--- ___ ---", "12345678", "TODO TODO TODO", "TBD later",
                     "placeholder note", "note goes here", "lorem ipsum", "aaaaaaaaaaaa",
                     "test note", "pending note", "some text"):
            with self.subTest(note=note):
                self.assertFalse(c2.human_evidence("human: " + note, {"human_note": note}))


if __name__ == "__main__":
    unittest.main()

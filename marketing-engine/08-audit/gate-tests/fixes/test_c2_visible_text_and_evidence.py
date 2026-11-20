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

    def test_configured_begging_variants_are_rejected_in_directions(self):
        rules = fixture.lint.load_rules()
        for section in ("cuts", "shots"):
            for line in ("Save this.", "Send this to a friend.", "Tell a friend.",
                         "Hit subscribe.", "Turn on post notifications.", "Comment below.",
                         "Drop a like.", "Leave a comment.", "Support us.",
                         "Help us grow.", "More content like this.", "Please help.", "Please watch."):
                with self.subTest(section=section, line=line):
                    sections = {**self.sections, section: self.sections[section] + f'\nDisplay "{line}"'}
                    errors = c2.judge_script(self.meta, sections) + c2.content_problems(sections, {}, {}, rules)
                    self.assertIn(f"begging in {section}", errors)

    def test_new_configured_begging_patterns_apply_to_every_visible_section(self):
        rules = {"begging_patterns": [r"\bboost this\b"]}
        for section in ("hook", "script", "on-screen text", "ending", "caption", "cuts", "shots"):
            with self.subTest(section=section):
                sections = {**self.sections, section: self.sections[section] + '\nDisplay "BOOST THIS."'}
                self.assertIn(f"begging in {section}", c2.content_problems(sections, {}, {}, rules))

    def test_row_enforces_configured_begging_even_when_pipeline_reports_pass(self):
        case = fixture.C2Acceptance()
        case.setUp()
        self.addCleanup(case.doCleanups)
        case.write("data/events.jsonl", fixture.json.dumps({
            "id": "event-1", "evidence_links": [], "human_note": "We checked the build log today."}) + "\n")
        case.write("03-pipelines/script/rules.json", {"begging_patterns": [r"\bsave this\b", r"\bboost this\b"]})
        for section in ("Cuts", "Shots"):
            for direction, passes in (("Do not use an AI avatar as the presenter.", True),
                                      ('Display "Save this."', False), ('Display "BOOST THIS."', False)):
                with self.subTest(section=section, direction=direction):
                    case.write(f"{c2.W}/day-01.md", case.script(1).replace(
                        f"## {section}\n", f"## {section}\n{direction}\n"))
                    critique = case.critique(1)
                    critique["script_sha256"] = case.digest("day-01.md")
                    case.write(f"{c2.W}/day-01/critique.json", critique)
                    case.refresh_hashes()
                    result = case.evaluate()
                    self.assertEqual(result["passed"], passes, result.get("blocker"))
                    self.assertEqual(case.part(result, "own lint of all eight")["ok"], passes)
                    self.assertTrue(case.part(result, "engine script lint exits 0")["ok"])

    def test_camera_prohibitions_allow_role_and_purpose_complements(self):
        for section in ("cuts", "shots"):
            for direction in (
                "Do not use an AI avatar as the presenter.",
                "Never show a digital human as the host.",
                "Don't include a virtual presenter as our host.",
                "An AI avatar must not be used as the presenter.",
                "No AI avatar as the presenter.",
                "Do not use an AI avatar for narration.",
                "No cloned voice may be used for narration.",
                "Do not use an AI avatar as a presenter in any shot.",
            ):
                with self.subTest(section=section, direction=direction):
                    self.assertEqual(self.errors(section, direction), [])

    def test_camera_complements_do_not_hide_affirmative_or_conditional_instructions(self):
        for section in ("cuts", "shots"):
            for direction in (
                "No AI avatar as the presenter, use it in the background.",
                "Do not use an AI avatar as the presenter or show it in the outro.",
                "Do not use an AI avatar for narration or generate one for the outro.",
                "Do not use an AI avatar as the presenter and use it for the outro.",
                "Do not use an AI avatar as the presenter unless the founder is absent.",
                "No AI avatar as the presenter except in the outro.",
                "Do not use an AI avatar as the presenter. Use a cloned voice.",
                'Display "Do not use an AI avatar as the presenter".',
                "No AI avatar as a host featuring a digital twin.",
                "No AI avatar as the presenter is banned.",
                "No AI avatar for narration is prohibited.",
            ):
                with self.subTest(section=section, direction=direction):
                    self.assertIn(f"cut rule 7 in {section}", self.errors(section, direction))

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

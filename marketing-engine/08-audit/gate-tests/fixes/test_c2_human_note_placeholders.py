"""C2 human-note regressions; temporary fixtures, no verifier or external calls."""
import importlib.util
import unittest
from pathlib import Path


spec = importlib.util.spec_from_file_location(
    "c2_note_fixture", Path(__file__).with_name("test_c2_acceptance.py"))
fixture = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixture)
c2 = fixture.c2

NOTES = (
    "We replaced the placeholder image with an approved team photo.",
    "Placeholder images were replaced with approved team photos today.",
    "We removed the TODO label after completing the booking form.",
    "TODO labels were removed after we finished the booking form.",
    "The delivery date was TBD until we confirmed Monday with the team.",
    "We replaced the lorem ipsum copy with the approved opening line.",
    "We removed the note goes here label after recording the build result.",
    "We chose to add a note explaining why the crop changed.",
    "The wide camera was not available so we filmed on the phone.",
    "The tripod setting was not applicable to the handheld shot we filmed.",
)


class HumanNotePlaceholders(unittest.TestCase):
    def test_substantive_notes_can_mention_placeholder_terms(self):
        for note in NOTES:
            for recorded in (note, "HUMAN: " + note):
                with self.subTest(note=note, recorded=recorded):
                    self.assertTrue(c2.human_evidence("human: " + note, {"human_note": recorded}))

    def test_placeholder_only_notes_still_fail_when_recorded(self):
        for note in ("TODO TODO TODO", "TODO: add a note", "TBD later", "[Placeholder note.]",
                     "PLACEHOLDER HUMAN EVIDENCE", "placeholder text goes here",
                     "lorem ipsum", "note goes here", "add a note", "not available",
                     "not applicable", "test note", "pending note", "some text"):
            with self.subTest(note=note):
                self.assertFalse(c2.human_evidence("human: " + note, {"human_note": note}))

    def test_placeholder_mentions_do_not_bypass_event_binding(self):
        for note in NOTES:
            for event in (None, {}, {"human_note": "We checked the build log today."}):
                with self.subTest(note=note, event=event):
                    self.assertFalse(c2.human_evidence("human: " + note, event))

    def test_substantive_placeholder_note_as_sole_week_evidence(self):
        case = fixture.C2Acceptance()
        case.setUp()
        self.addCleanup(case.doCleanups)
        note = NOTES[0]
        case.write("data/events.jsonl", fixture.json.dumps({
            "id": "event-1", "evidence_links": [], "human_note": note}) + "\n")
        for i in range(1, 9):
            text = case.script(i).replace("We checked the build log today.", note)
            report = fixture.lint.lint_text(text, claims={}, brand={}, known_events={"event-1"})
            self.assertTrue(report.ok, report.findings)
            case.write(f"{c2.W}/day-{i:02d}.md", text)
            critique = case.critique(i)
            critique["script_sha256"] = case.digest(f"day-{i:02d}.md")
            case.write(f"{c2.W}/day-{i:02d}/critique.json", critique)
        case.refresh_hashes()
        result = case.evaluate()
        self.assertTrue(case.part(result, "own lint of all eight")["ok"])
        self.assertTrue(case.part(result, "each script is tied to a real event")["ok"])
        self.assertTrue(result["passed"], result.get("blocker"))


if __name__ == "__main__":
    unittest.main()

"""E2 keeps claim meaning and scopes prospective launch language locally."""
import unittest
from unittest import mock

from test_e2_evidence import e2, TempCase
import test_e2_three_state_coverage as three_state


class DeliveredPunctuation(unittest.TestCase):
    def problems(self, judged, delivered, mapped=None):
        table = f"| s01-hook | 16x9 | headline | {judged if mapped is None else mapped} | C05 |\n"
        bundle = {"claims": [{"id": "C05", "lines": [judged]}]}
        return e2.delivered_coverage("16x9", delivered, table, bundle)

    def test_question_cannot_authorize_an_assertion(self):
        for delivered in ("Messages are encrypted.", "Messages are encrypted", "Messages are encrypted!"):
            with self.subTest(delivered=delivered):
                self.assertTrue(self.problems("Messages are encrypted?", delivered))

    def test_table_cannot_turn_a_judged_question_into_an_assertion(self):
        self.assertTrue(self.problems("Messages are encrypted?", "Messages are encrypted.",
                                      mapped="Messages are encrypted."))

    def test_question_boundary_cannot_move_between_phrases(self):
        table = ("| s01-hook | 16x9 | headline | Messages are encrypted? | C05 |\n"
                 "| s02-test | 16x9 | support | A person approves. | C05 |\n")
        bundle = {"claims": [{"id": "C05", "lines": ["Messages are encrypted?", "A person approves."]}]}
        self.assertTrue(e2.delivered_coverage("16x9", "Messages are encrypted. A person approves?", table, bundle))

    def test_punctuation_and_wrapped_text_are_covered_unchanged(self):
        self.assertEqual(self.problems("Messages are encrypted?", "Messages are\nencrypted?"), [])
        self.assertEqual(self.problems("A person approves.", "A person\napproves."), [])

    def test_meaningful_commas_are_not_discarded(self):
        self.assertTrue(self.problems("No, messages are encrypted.", "No messages are encrypted."))

    def test_capture_question_cannot_authorize_an_assertion(self):
        table = "| s01-hook | 16x9 | headline | A person approves. | C05 |\n"
        behaviour = "A question in the captured interface"
        capture = "dom: `Messages are encrypted?`"
        bundle = {"claims": [{"id": "C05", "lines": ["A person approves."], "evidence": [
            {"id": "B01", "behaviour": behaviour, "evidence": capture.replace("`", "")}]}]}
        fid = f"| B01 | {behaviour} | {capture} | ok |\n"
        self.assertEqual(e2.delivered_coverage("16x9", "Messages are encrypted?", table, bundle, fid), [])
        self.assertTrue(e2.delivered_coverage("16x9", "Messages are encrypted.", table, bundle, fid))


class QuestionSink(TempCase):
    def test_judged_question_cannot_cover_the_delivered_assertion(self):
        coverage = e2.claim_coverage

        def judged_question(sc, cm, bundle):
            for doc in sc["formats"].values():
                for scene in doc["scenes"]:
                    scene["headline"] = "A person approves?"
            cm = cm.replace("A person approves.", "A person approves?")
            bundle["claims"][0]["lines"] = ["A person approves?", "SIMPLIFIED"]
            self.ctx.text = lambda path: cm if str(path).endswith("claims.md") else "recreation invented Simplified:"
            return coverage(sc, cm, bundle)

        with mock.patch.object(e2, "claim_coverage", side_effect=judged_question):
            result = three_state.ThreeStateCoverage.gate(self)
        self.assertTrue(next(p for p in result["parts"] if p["name"].startswith("Sol (GPT"))["ok"])
        self.assertFalse(next(p for p in result["parts"] if p["name"].startswith("every delivered OCR line"))["ok"])
        self.assertFalse(result["passed"])
        self.assertFalse(result.get("waiting_on_person"))


class LaunchTense(unittest.TestCase):
    def test_future_and_conditional_launches_are_not_shipped_assertions(self):
        for text in ("This prototype will be launched in January.",
                     "This prototype will have been launched by January.",
                     "This prototype will soon be publicly launched.",
                     "This prototype would be launched after approval.",
                     "This prototype could be launched in January.",
                     "This prototype is going to be launched in January.",
                     "This prototype is scheduled to be launched in January.",
                     "If the prototype is launched, a person will test it."):
            with self.subTest(text=text):
                self.assertFalse(e2.prohibited(text))

    def test_shipped_assertions_still_fail(self):
        for text in ("This prototype was launched in January.",
                     "This prototype has been launched.", "This prototype is now live.",
                     "This prototype is in production.", "This prototype launched yesterday.",
                     "When this prototype was launched, a person tested it."):
            with self.subTest(text=text):
                self.assertTrue(e2.prohibited(text))

    def test_future_or_conditional_clause_cannot_hide_a_shipped_assertion(self):
        for text in ("This prototype will be launched in January. It is now live.",
                     "This prototype would be launched, but it is now live.",
                     "This prototype will be redesigned and has launched.",
                     "If the prototype is launched, it is now live.",
                     "This prototype will be launched; guaranteed revenue.",
                     "This prototype could be launched and sales will double."):
            with self.subTest(text=text):
                self.assertTrue(e2.prohibited(text))


if __name__ == "__main__":
    unittest.main()

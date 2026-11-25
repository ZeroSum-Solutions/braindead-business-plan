"""G2 opt-out instruction scope and subordinate-action regressions; no verifier or sends."""
import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("g2_instruction_fixture", Path(__file__).with_name("test_g2_sol_optout_postal.py"))
fixture = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixture)
g2 = fixture.g2

ASK = "Do you know one person starting a business who might want this built for them?"
OPT = "Reply no and I will stop."
LINK = "To unsubscribe, click https://sender.invalid/unsubscribe."


class Instructions(unittest.TestCase):
    def setUp(self):
        self.case = fixture.Lint()
        self.case.setUp()

    def raw(self, footer=OPT, ask=ASK):
        msg = fixture.eml.parse_bytes(self.case.draft(footer)).msg
        msg.set_content(msg.get_content().replace(ASK, ask))
        return msg.as_bytes()

    def codes(self, raw):
        return {e.split()[0] for e in g2.lint(raw)[0]}

    def test_negation_separated_from_the_optout_action_is_rejected(self):
        for footer in ("You cannot unsubscribe. Never ever reply STOP to stop receiving emails.",
                       "Do not ever reply STOP to stop receiving emails.",
                       "Never, ever reply STOP to stop receiving emails.",
                       "Never ever\nreply STOP to stop receiving emails.",
                       "If you don't want to ever reply STOP.",
                       "If you don't want more emails never ever reply STOP.",
                       "Reply STOP but I will not stop emailing you.",
                       "Reply no and I will stop. Never ever reply STOP.",
                       "You cannot unsubscribe. Reply STOP."):
            with self.subTest(footer=footer):
                self.assertIn("E05", self.codes(self.raw(footer)))

    def test_relative_actions_do_not_add_an_ask(self):
        for ask in ("Could you reply with the name of the person who will book a room?",
                    "Please reply with the name of the person who can schedule a call.",
                    "Could you send me the name of the person that will book a room?"):
            with self.subTest(ask=ask):
                self.case.assert_valid(self.raw(ask=ask))
                self.assertEqual(len(g2.asks_of(ask)), 1)

    def test_coordinated_requests_still_add_an_ask(self):
        for ask in ("Could you reply with a name and book a room?",
                    "Please reply with a name and schedule a call.",
                    "Could you reply with the name of the person who will book a room, then send me your availability?"):
            with self.subTest(ask=ask):
                self.assertIn("E03", self.codes(self.raw(ask=ask)))

    def test_explicit_unsubscribe_links_are_not_business_asks(self):
        for footer in (LINK, "Unsubscribe: https://sender.invalid/unsubscribe.",
                       "Click https://sender.invalid/unsubscribe to unsubscribe.",
                       "Unsubscribe: https://sender.invalid/not-now.",
                       "Use this link to unsubscribe: https://sender.invalid/unsubscribe."):
            with self.subTest(footer=footer):
                self.case.assert_valid(self.raw(footer))
                self.assertEqual(g2.asks_of(footer), [])
                self.assertIn("E03", self.codes(self.raw(footer, ask="")))
                self.assertIn("E03", self.codes(self.raw(footer, ask=ASK + " Please send me a name.")))

    def test_link_optout_does_not_remove_the_link_limit(self):
        self.assertIn("E04", self.codes(self.raw(LINK + "\nhttps://sender.invalid/details")))

    def test_missing_or_negated_unsubscribe_mechanisms_still_fail(self):
        for footer in ("Unsubscribe.", "Click https://sender.invalid/details.",
                       "Never ever click https://sender.invalid/unsubscribe to unsubscribe.",
                       "Do not use this link to unsubscribe: https://sender.invalid/unsubscribe."):
            with self.subTest(footer=footer):
                self.assertIn("E05", self.codes(self.raw(footer)))

    def test_link_instruction_ends_before_the_next_sentence(self):
        self.case.assert_valid(self.raw(LINK + " I cannot attend the event."))

    def test_recipient_preference_does_not_negate_the_instruction(self):
        self.case.assert_valid(self.raw("If you don't want more emails reply STOP."))


if __name__ == "__main__":
    unittest.main()

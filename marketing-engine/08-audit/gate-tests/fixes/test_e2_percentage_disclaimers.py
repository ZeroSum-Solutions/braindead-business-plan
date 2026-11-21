"""E2 promise scan regressions at percentage and disclaimer boundaries."""
import unittest

from test_e2_evidence import e2


class PercentageDisclaimers(unittest.TestCase):
    def test_percentage_promises_are_caught_at_nonword_terminators(self):
        for text in ("50% ROI", "Sales up 50%.", "50%", "Sales up 50%!", "Sales up 50%, today",
                     "Sales up 50%; guaranteed.", "Sales up 50%\n", "Sales up 12.5%.", "Sales up 50 %."):
            with self.subTest(text=text):
                self.assertTrue(e2.prohibited(text))

    def test_percentage_with_adjacent_word_remains_prohibited(self):
        self.assertTrue(e2.prohibited("50%ROI"))

    def test_local_guaranteed_result_disclaimers_are_allowed(self):
        for text in ("No guaranteed results.", "NO GUARANTEED RESULTS!", "No guaranteed revenue, rankings or results.",
                     "Without guaranteed results."):
            with self.subTest(text=text):
                self.assertFalse(e2.prohibited(text))

    def test_disclaimer_cannot_hide_adjacent_affirmative_promise(self):
        for text in ("No guaranteed results. Guaranteed revenue.", "Guaranteed revenue. No guaranteed results.",
                     "No guaranteed results, guaranteed sales.", "No guaranteed results but triple your sales.",
                     "No guaranteed results; now live.", "No guaranteed results. 50% ROI.",
                     "Sales up 50%. No guaranteed results.", "No guaranteed results are impossible."):
            with self.subTest(text=text):
                self.assertTrue(e2.prohibited(text))


if __name__ == "__main__":
    unittest.main()

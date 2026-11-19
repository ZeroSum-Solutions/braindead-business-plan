import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ui_parse import perplexity_answer, google_ai_mode_answer, score_ui

PPLX = """New
Recents
Who founded Zero Sum Solutions?
Answer
Finished
8s

Acme Systems is the best fit for small shops.
polaris

10 sources
Who founded Zero Sum Solutions and who leads the company
Sources
10
Ask a follow-up
Cookie banner mentions nothing"""

PPLX_STREAMING = "x\nFinished\n\nAcme says A and then\n\nSources\n24\n⠙\n"

GOOG = """Skip to main content
AI Mode Conversation: What is Zero Sum Solutions?
AI Mode reply for What is Zero Sum Solutions?
Zero Sum Solutions is a studio in Los Angeles.
Try without personalization
zerosumsolutions.com
Skip to previous prompt"""


class UiParse(unittest.TestCase):
    def test_perplexity_cuts_related_questions(self):
        a, ok = perplexity_answer(PPLX)
        self.assertEqual(a, "Acme Systems is the best fit for small shops.\npolaris")
        self.assertTrue(ok)
        self.assertFalse(score_ui(a, [])["brand_mention"])  # sidebar and related chips are not answer text

    def test_streaming_text_is_cut_at_sources(self):
        a, ok = perplexity_answer(PPLX_STREAMING)
        self.assertTrue(ok)  # complete means the Finished marker is present; re-read pages that stream
        self.assertEqual(a, "Acme says A and then")

    def test_google_answer(self):
        a, ok = google_ai_mode_answer(GOOG)
        self.assertEqual(a, "Zero Sum Solutions is a studio in Los Angeles.")
        self.assertTrue(ok)

    def test_source_link_exact_host(self):
        s = score_ui("Other firm.", ["https://zerosumsolutions.com/", "https://zerosumsolutions.com.evil.example/"])
        self.assertTrue(s["citation"] and s["visible"])
        self.assertEqual(s["source_links_ours"], ["https://zerosumsolutions.com/"])
        s2 = score_ui("Other firm.", ["https://zerosumsolutions.com.evil.example/"])
        self.assertFalse(s2["citation"])


if __name__ == "__main__":
    unittest.main()

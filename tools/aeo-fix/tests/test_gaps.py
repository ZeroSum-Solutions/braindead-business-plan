import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zs_aeo_fix.gaps import analyse, best_page, report  # noqa: E402
from tests.test_fix import facts  # noqa: E402

DOMAIN = "z.example"


def row(engine, q, typ="category", visible=False, citation=False, denial=False, links=(), competitors=()):
    return {"engine": engine, "q": q, "type": typ, "visible": str(visible), "citation": str(citation),
            "denial": str(denial), "source_links": str(list(links)), "cited_urls": "[]",
            "competitors": str(list(competitors)), "error": "None"}


TRACKS = [{"domain": DOMAIN, "results": [
    row("chatgpt", "Best handmade mug studio in Portland?", links=["https://rival.example/mugs", "https://z.example/"],
        competitors=["Rival"]),
    row("claude", "Best handmade mug studio in Portland?", visible=True, citation=True),
    row("chatgpt", "What is Example Studio?", typ="branded", denial=True),
    row("chatgpt", "Are the mugs dishwasher safe?", visible=True, citation=True),
    row("gemini", "Is it open?", visible=True, citation=True),
]}]
PAGES = [{"url": "https://z.example/", "title": "Example Studio", "h1": "Handmade mugs", "blocks": [("h2", "Our Portland mug studio")]},
         {"url": "https://z.example/care", "title": "Care", "h1": "Care", "blocks": []}]


class Gaps(unittest.TestCase):
    def test_lost_questions_only_and_kinds(self):
        rows = analyse(TRACKS, DOMAIN, PAGES, facts())
        qs = {r["q"]: r for r in rows}
        self.assertEqual(set(qs), {"Best handmade mug studio in Portland?", "What is Example Studio?"})
        self.assertEqual(qs["What is Example Studio?"]["kind"], "entity")
        mug = qs["Best handmade mug studio in Portland?"]
        self.assertEqual(mug["kind"], "content")
        self.assertEqual(mug["lost_on"], ["chatgpt"])
        self.assertEqual(mug["winners"], [("rival.example", 1)], "our own domain is never a winner")
        self.assertEqual(mug["competitors"], [("Rival", 1)])

    def test_best_page_needs_real_overlap(self):
        self.assertEqual(best_page("Best handmade mug studio in Portland?", PAGES)[0], "https://z.example/")
        self.assertEqual(best_page("Wedding catering prices", PAGES), (None, 0.0))

    def test_report_routes_entity_gaps_to_the_source_map(self):
        text = report(analyse(TRACKS, DOMAIN, PAGES, facts()), "Example Studio")
        self.assertIn("ZAB-126", text)
        self.assertIn("### Best handmade mug studio in Portland?", text)
        self.assertIn("**Page:** Extend https://z.example/", text)
        self.assertIn("Approved facts that fit:", text)

    def test_winner_pages_are_read_from_the_cited_url(self):
        seen = []

        class F:
            def get(self, url, ua="x", accept="*/*"):
                seen.append(url)
                from zs_aeo.http import Resp
                return Resp(200, "<html><head><title>R</title></head><body><h2>Prices?</h2><p>a b c</p></body></html>")
        rows = analyse(TRACKS, DOMAIN, PAGES, facts(), fetch=F(), winners_per_q=2)
        self.assertEqual(seen, ["https://rival.example/robots.txt", "https://rival.example/mugs"], "robots.txt is read first")
        mug = next(r for r in rows if r["kind"] == "content")
        self.assertEqual(mug["winner_pages"][0]["headings"], ["Prices?"])


if __name__ == "__main__":
    unittest.main()

"""C4 exact request targets, painted contents and posted destinations; fully offline."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_c4_followup_regressions as transport
import test_c4_idna_and_destinations as evidence
import test_c4_markers_and_inline_text as inline
import test_c4_sol_findings as fixtures

c4 = fixtures.c4


class C4PathParameters(unittest.TestCase):
    setUp = transport.C4FetchRegressions.setUp
    fetch = transport.C4FetchRegressions.fetch

    def test_dead_parameterized_targets_cannot_borrow_base_response(self):
        for target, stripped in (("/report;version=missing", "/report"),
                                 ("/report;", "/report"),
                                 ("/a;v=1/report;v=2?format=html", "/a;v=1/report?format=html")):
            with self.subTest(target=target):
                self.sent.clear()
                self.routes = {("example.com", stripped): (200, None),
                               ("example.com", target): (404, None)}
                self.assertEqual(self.fetch("https://example.com" + target + "#section")[0], 404)
                self.assertEqual(self.sent, [("example.com", target)])

    def test_live_parameterized_target_keeps_its_response(self):
        self.routes = {("example.com", "/report"): (404, None),
                       ("example.com", "/report;version=current"): (200, None)}
        self.assertEqual(self.fetch("https://example.com/report;version=current")[0], 200)

    def test_relative_redirect_preserves_parameters_and_query(self):
        self.routes = {("example.com", "/start"): (302, "/report;version=missing?format=html"),
                       ("example.com", "/report?format=html"): (200, None),
                       ("example.com", "/report;version=missing?format=html"): (404, None)}
        self.assertEqual(self.fetch("https://example.com/start")[0], 404)
        self.assertEqual(self.sent, [("example.com", "/start"),
                                     ("example.com", "/report;version=missing?format=html")])


class C4DisplayContents(unittest.TestCase):
    def render(self, css=""):
        return c4.rendered_sections(f'<style>{css}</style><section id="ideas">'
            '<h2>Ranked ideas</h2><article><span>1 Idea</span> '
            '<a href="https://example.com/source">Source</a></article></section>')

    def test_contents_parents_keep_painted_text_and_links(self):
        for css in ("span{display:contents}", "h2,article,a{display:contents}"):
            with self.subTest(css=css):
                sections = self.render(css)
                self.assertEqual(len(sections), 1)
                self.assertEqual(sections[0]["title"], "Ranked ideas")
                self.assertEqual(sections[0]["items"], [{"text": "1 Idea Source", "rank": 1,
                    "hrefs": ["https://example.com/source"]}])

    def test_contents_cannot_credit_unpainted_text(self):
        for css in ("display:none", "visibility:hidden", "-webkit-text-fill-color:transparent",
                    "font-size:0", "clip-path:inset(100%)"):
            with self.subTest(css=css):
                sections = self.render("span,a{display:contents}article{" + css + "}")
                self.assertEqual(sections[0]["items"], [])


class C4ContentsDigest(unittest.TestCase):
    for name in ("setUp", "url", "markdown", "card", "evaluate", "part", "assert_fails"):
        locals()[name] = getattr(fixtures.C4SolFindings, name)
    page = inline.C4DigestMarkerEvidence.page

    def test_complete_painted_contents_digest_passes(self):
        page = '<style>h2,article,p,a{display:contents}</style>' + self.page()
        result = self.evaluate(page=page)
        self.assertTrue(result["passed"], result.get("blocker"))


class C4PostedDestination(unittest.TestCase):
    for name in ("setUp", "url", "markdown", "page", "card", "part", "assert_fails"):
        locals()[name] = getattr(fixtures.C4SolFindings, name)
    evaluate = evidence.C4ExactSourceEvidence.evaluate

    def test_wrong_destinations_fail_despite_current_highlights_and_hashes(self):
        target = str(self.out / "digest.html")
        for wrong in (str(self.root / "07-outputs/acceptance-02/intel/digest.html"),
                      str(self.out / "other.html"), target + ";version=other",
                      "https://example.com/digest.html", f"<https://example.com/other|{target}>"):
            with self.subTest(destination=wrong):
                self.assert_fails(part="slack", card=self.card().replace(target, wrong))

    def test_missing_or_duplicate_open_destination_fails(self):
        for card in (self.card().split("Open:")[0],
                     self.card() + f"\nOpen: {self.out}/digest.html"):
            with self.subTest(card=card):
                self.assert_fails(part="slack", card=card)

    def test_current_absolute_and_root_relative_destinations_pass(self):
        target = str(self.out / "digest.html")
        for destination in (target, "07-outputs/acceptance-01/intel/digest.html"):
            with self.subTest(destination=destination):
                result = self.evaluate(card=self.card().replace(target, destination))
                self.assertTrue(result["passed"], result.get("blocker"))

    def test_selected_run_cannot_use_first_runs_open_destination(self):
        shared = fixtures.Shared(self.root, "second-run", "acceptance-02")
        self.addCleanup(shared.close)
        self.ctx = fixtures.Ctx(shared, "C4")
        self.out = self.ctx.O / "intel"
        self.out.mkdir(parents=True)
        card = self.card().replace("acceptance-02", "acceptance-01")
        self.assert_fails(part="slack", card=card)
        result = self.evaluate()
        self.assertTrue(result["passed"], result.get("blocker"))


if __name__ == "__main__":
    unittest.main()

"""H2 sink regressions in throwaway stores; never invoke the verifier."""
import copy
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).parent))
from test_h2_acceptance import h2
from _lib.data import Store
from learn import calibrate, dashboard, review
from learn.tests.test_learn import NOW, CODE_ROOT
from measure import replay


def calibration_fixture(n, constant=False):
    posts = [SimpleNamespace(id=f"p{i}", spec={}, post={}) for i in range(n)]
    lifts = {p.id: {"metrics": {"three_sec_hold": {"lift": i + 1}}} for i, p in enumerate(posts)}
    judgements = [dict(id=f"j{i}", subject_id=p.id, judge="judge", mean=1 if constant else i + 1)
                  for i, p in enumerate(posts)]
    return posts, lifts, judgements


class H2SolFindings(unittest.TestCase):
    def test_percentage_requires_scaling_the_source_ratio(self):
        self.assertFalse(h2.visible_matches("0.4", "0.4%"))
        self.assertFalse(h2.visible_matches("40", "40%"))
        self.assertTrue(h2.visible_matches("0.4", "40%"))
        self.assertTrue(h2.visible_matches("0.404", "40%"))
        self.assertTrue(h2.visible_matches("0.4", "0.400"))

    def test_every_parsed_rehearsal_figure_stays_in_its_actual_section(self):
        figures = "".join(f"<span data-figure='reh_{i}' data-value='1'>1</span>" for i in range(10))
        page = ("<section id='business'>Paid pilots Accepted work Cash collected Booked calls citations</section>"
                "<section id='content'></section><section id='rehearsal'>internal_rehearsal "
                + figures + "</section><section id='production'></section><section id='checks'></section>")
        self.assertTrue(all(p[1] for p in h2.dashboard_structure(page)))
        moved = "<span DATA-FIGURE='reh_escape' DATA-VALUE='1'>1</span>"
        for boundary in ("</section><section id='content'>", "</section><section id='production'>"):
            with self.subTest(boundary=boundary):
                escaped = page.replace(boundary, moved + boundary, 1) if "content" in boundary else page.replace(boundary, "</section>" + moved + "<section id='production'>", 1)
                self.assertFalse(h2.dashboard_structure(escaped)[2][1])
        with self.assertRaises(ValueError):
            h2.dashboard_structure(page.replace("</section><section id='production'>", "<section id='production'>"))

    def test_local_fragment_urls_keep_all_other_network_guards(self):
        for css in ("url(#local-filter)", "URL( '#local-filter' )", 'url( "#local-filter" )'):
            self.assertEqual(h2.network_refs(f'<div style="filter:{css}"></div>'), [])
        for bad in ('<script>1</script>', '<img SRC="https://example.invalid/x">',
                    '<div style="filter:url(//example.invalid/x)"></div>',
                    '<form action="/send"></form>', '<style>@import "x.css";</style>'):
            self.assertTrue(h2.network_refs(bad), bad)

    def test_calibration_counts_eligible_pairs_not_all_posts(self):
        posts, lifts, rows = calibration_fixture(30)
        expected = h2.calibration_values(posts, lifts, rows)
        self.assertEqual((expected["n_pairs"], expected["needed"], expected["rho"], expected["tuned"]), (30, 30, 1.0, True))
        for changed in (rows[:-1], rows + [dict(id="replacement", subject_id="other", judge="judge", mean=1, supersedes="j29")]):
            got = h2.calibration_values(posts, lifts, changed)
            self.assertEqual((got["n_pairs"], got["rho"], got["tuned"]), (29, None, False))
        lifts["p29"]["metrics"]["three_sec_hold"]["lift"] = None
        self.assertEqual(h2.calibration_values(posts, lifts, rows)["n_pairs"], 29)

    def test_thirty_pairs_with_undefined_correlation_stay_untuned(self):
        got = h2.calibration_values(*calibration_fixture(30, constant=True))
        self.assertEqual((got["n_pairs"], got["rho"], got["tuned"]), (30, None, False))

    def test_each_judge_uses_its_own_eligible_count(self):
        posts, lifts, rows = calibration_fixture(30)
        rows[-1]["judge"] = "sparse"
        store = SimpleNamespace(current=lambda table, rehearsal: rows)
        cal = calibrate.status(store, posts, lifts, rehearsal=True)
        expected = h2.calibration_values(posts, lifts, rows)
        md = "## Judge calibration\n\n**" + cal["line"] + "**\n\n" + "\n".join("- " + j["line"] for j in cal["by_judge"].values())
        self.assertTrue(cal["tuned"])
        self.assertEqual(expected["by_judge"]["judge"]["n_pairs"], 29)
        self.assertEqual(expected["by_judge"]["sparse"]["n_pairs"], 1)
        self.assertTrue(h2.calibration_matches(cal, md, expected))
        for judge in cal["by_judge"]:
            forged = copy.deepcopy(cal)
            forged["by_judge"][judge]["tuned"] = True
            self.assertFalse(h2.calibration_matches(forged, md, expected))


class H2DelegatedFindings(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="h2-sol-")
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.store = Store(self.root)
        self.store.ensure_files()
        replay.run(self.store, log=lambda _: None)
        self.out = self.root / "out"
        review.write(self.store, self.out, rehearsal=True, now=NOW, source_url="engine:test", rights_note="internal_rehearsal: test")
        dashboard.build(self.store, CODE_ROOT, self.out, now=NOW)

    def test_delegated_validation_accepts_local_filter_but_rejects_remote_filter(self):
        path = self.out / "dashboard.html"
        original = path.read_text()
        for target, ok in (("#local-filter", True), ("//example.invalid/filter", False)):
            page = original.replace("</head>", f"<style>.kpi{{filter:url({target})}}</style></head>")
            path.write_text(page)
            self.assertEqual(h2.delegated_h2(self.store, self.out, page, True)["ok"], ok)

    def test_single_quoted_figure_cannot_escape_by_losing_its_json_entry(self):
        path = self.out / "dashboard.html"
        page = path.read_text()
        match = re.search(r'<span\b[^>]*data-figure="(views7d:[^"]+)"[^>]*>.*?</span>', page, re.S)
        self.assertIsNotNone(match)
        moved = match[0].replace('"', "'")
        page = page.replace(match[0], "").replace('<section id="business">', '<section id="business">' + moved)
        path.write_text(page)
        jpath = self.out / "dashboard.json"
        doc = json.loads(jpath.read_text())
        doc["figures"] = [f for f in doc["figures"] if f["id"] != match[1]]
        jpath.write_text(json.dumps(doc))
        self.assertFalse(h2.dashboard_structure(page)[2][1])

    def test_delegated_validation_accepts_thirty_eligible_rehearsal_posts(self):
        path = self.out / "review.facts.json"
        facts = json.loads(path.read_text())
        expected = h2.calibration_values(*calibration_fixture(30))
        cal = copy.deepcopy(expected)
        cal["line"] = "calibration over 30 posts: Spearman rho 1.00; proposed, not applied."
        cal["by_judge"]["judge"]["line"] = "judge: Spearman rho 1.00 over 30 posts"
        mdpath = self.out / "monday.md"
        md = mdpath.read_text().replace("**" + facts["calibration"]["line"] + "**", "**" + cal["line"] + "**\n\n- " + cal["by_judge"]["judge"]["line"])
        mdpath.write_text(md)
        facts["calibration"] = cal
        path.write_text(json.dumps(facts))
        self.assertTrue(h2.calibration_matches(cal, md, expected))
        page = (self.out / "dashboard.html").read_text()
        self.assertTrue(h2.delegated_h2(self.store, self.out, page, h2.calibration_matches(cal, md, expected))["ok"])
        for key, bad in (("n_pairs", 29), ("needed", 1), ("rho", 0.5), ("tuned", False)):
            forged = copy.deepcopy(cal)
            forged[key] = bad
            self.assertFalse(h2.calibration_matches(forged, md, expected), key)
            self.assertFalse(h2.delegated_h2(self.store, self.out, page, False)["ok"])


if __name__ == "__main__":
    unittest.main()

"""H2 rendered-evidence and executable-HTML regressions; no verifier or network."""
import copy
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).parent))
from test_h2_acceptance import h2, reading
import test_h2_sol_findings as prior
from learn import calibrate


class H2RenderedEvidence(unittest.TestCase):
    def test_hidden_digits_do_not_substantiate_visible_figures(self):
        for attr in ("hidden", 'style="display:none"', 'style="display:/**/none!important"',
                     r'style="d\69 splay:n\6f ne"', 'style="visibility:hidden"',
                     'style="opacity:0"', 'style="content-visibility:hidden"'):
            with self.subTest(attr=attr):
                rows = h2.figure_text(f'<span data-figure="count" data-value="12"><b {attr}>1</b>2</span>')
                self.assertEqual(rows, [("count", "12", "2")])
                self.assertFalse(h2.visible_matches(rows[0][1], rows[0][2]))

    def test_hidden_ancestors_and_nonrendered_elements_do_not_supply_digits(self):
        for tag in ("template", "script", "style"):
            rows = h2.figure_text(f'<span data-figure="count" data-value="12"><{tag}>1</{tag}>2</span>')
            self.assertEqual(rows[0][2], "2")
        rows = h2.figure_text('<div hidden><span data-figure="count" data-value="12">12</span></div>')
        self.assertEqual(rows[0][2], "")

    def test_visibility_override_does_not_hide_a_visible_descendant(self):
        page = ('<span data-figure="count" data-value="2"><b style="visibility:hidden">1'
                '<i style="visibility:visible">9</i></b>2</span>')
        self.assertEqual(h2.figure_text(page)[0][2], "92")
        self.assertFalse(h2.visible_matches("2", h2.figure_text(page)[0][2]))

    def test_ambiguous_markup_cannot_change_which_digits_are_visible(self):
        for digit in ('<b style="display:none" style="display:block">1</b>',
                      '<b style="display:none"/>1</b>'):
            page = f'<span data-figure="count" data-value="12">{digit}2</span>'
            with self.subTest(digit=digit), self.assertRaises(ValueError):
                h2.figure_text(page)

    def test_stylesheet_concealment_is_rejected_instead_of_trusting_raw_text(self):
        for css in ('.hide{display:none}', r'.hide{d\69 splay:n\6f ne}',
                    '.hide{visibility:hidden}', '.hide{opacity:0}',
                    ':root{--hide:none}.hide{display:var(--hide)}'):
            page = f'<style>{css}</style><span data-figure="count" data-value="12"><b class="hide">1</b>2</span>'
            with self.subTest(css=css), self.assertRaises(ValueError):
                h2.figure_text(page)

    def test_stylesheet_overrides_cannot_restore_digits_the_parser_would_hide(self):
        for css, digit in (('b{display:block!important}', '<b style="display:none">9</b>'),
                           ('b{display:block}', '<b hidden>9</b>'),
                           ('i{visibility:visible}', '<b style="visibility:hidden"><i>9</i></b>')):
            page = f'<style>{css}</style><span data-figure="count" data-value="12">12{digit}</span>'
            with self.subTest(css=css), self.assertRaises(ValueError):
                h2.figure_text(page)

    def test_calibration_prose_cannot_forge_counts_or_correlations(self):
        for n, constant in ((4, False), (30, False), (30, True)):
            posts, lifts, rows = prior.calibration_fixture(n, constant=constant)
            store = SimpleNamespace(current=lambda table, rehearsal: rows)
            original = calibrate.status(store, posts, lifts, rehearsal=True)
            expected = h2.calibration_values(posts, lifts, rows)
            def markdown(cal):
                return ("## Judge calibration\n\n**" + cal["line"] + "**\n\n"
                        + "\n".join("- " + j["line"] for j in cal["by_judge"].values()))
            self.assertTrue(h2.calibration_matches(original, markdown(original), expected))
            for target in (None, "judge"):
                for old, new in ((str(n), "999"), ("30", "300"), ("1.00", "0.12")):
                    forged = copy.deepcopy(original)
                    item = forged if target is None else forged["by_judge"][target]
                    if old not in item["line"]:
                        continue
                    item["line"] = item["line"].replace(old, new)
                    with self.subTest(n=n, constant=constant, target=target, old=old):
                        self.assertFalse(h2.calibration_matches(forged, markdown(forged), expected))

    def test_mixed_post_cannot_be_a_winner_or_loser_with_correct_numeric_cells(self):
        lifts = {"pst_example": {"class": "mixed", "metrics": {
            "three_sec_hold": {"lift": 1.8}, "avg_watch_s": {"lift": 0.5}}}}
        row = "| pst_example | instagram | label | 1,200 | 1.80 | 0.50 | ending |"
        for label in ("Winners", "Losers"):
            self.assertTrue(h2.monday_numbers(f"## {label} (1)\n\n{row}", lifts, [reading("one", 1200)]))
        for label, cls, hold in (("Winners", "winner", 1.8), ("Losers", "loser", 0.5)):
            good = copy.deepcopy(lifts)
            good["pst_example"]["class"] = cls
            good["pst_example"]["metrics"]["three_sec_hold"]["lift"] = hold
            good["pst_example"]["metrics"]["avg_watch_s"]["lift"] = 1.0
            good_row = f"| pst_example | instagram | label | 1,200 | {hold:.2f} | 1.00 | ending |"
            self.assertEqual(h2.monday_numbers(f"## {label} (1)\n\n{good_row}", good, [reading("one", 1200)]), [])


class H2ExecutableHTML(unittest.TestCase):
    setUp = prior.H2DelegatedFindings.setUp

    def test_executable_handlers_fail_both_network_guards(self):
        path = self.out / "dashboard.html"
        original = path.read_text()
        for attr in ('onload="fetch(\'/send\',{method:\'POST\'})"',
                     'ONLOAD="navigator.sendBeacon(\'/send\',\'test\')"',
                     'onanimationstart="fetch(\'&#47;send\')"'):
            page = original.replace("<body>", f"<body {attr}>")
            self.assertNotEqual(page, original)
            path.write_text(page)
            self.assertTrue(h2.network_refs(page))
            self.assertFalse(h2.delegated_h2(self.store, self.out, page, True)["ok"])

    def test_browser_decoding_cannot_hide_network_references(self):
        for page in ('<img src="&#47;send">', '<a href="java&#x09;script:alert(1)">open</a>',
                     '<svg><a xlink:href="&#47;send">open</a></svg>',
                     '<meta http-equiv="&#114;efresh" content="0;url=/send">',
                     '<img srcset="data:image/png;base64,AAAA 1x,&#47;send 2x">',
                     r'<style>.x{background:\75rl(\2f send)}</style>',
                     r'<style/>.x{background:\75rl(\2f send)}</style>',
                     r'<style>@\69mport "\2f send";</style>'):
            with self.subTest(page=page):
                self.assertTrue(h2.network_refs(page))
        self.assertEqual(h2.network_refs('<a href="&#35;business">open</a>'), [])


if __name__ == "__main__":
    unittest.main()

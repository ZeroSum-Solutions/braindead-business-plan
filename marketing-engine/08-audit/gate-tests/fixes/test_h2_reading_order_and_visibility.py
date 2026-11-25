"""H2 figure reading order and computed visibility; temporary stores only."""
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from test_h2_acceptance import h2
import test_h2_sol_findings as prior


class H2ReadingOrder(unittest.TestCase):
    def test_reordered_digits_cannot_substantiate_dom_order_value(self):
        for style, text in (
            ("display:flex;flex-direction:row-reverse", "<b>1</b><b>2</b>"),
            ("display:flex;flex-direction:column-reverse", "<b>1</b><b>2</b>"),
            ("display:flex", '<b style="order:1">1</b><b>2</b>'),
            ("display:flex", '<b style="transform:translateX(20px)">1</b><b style="transform:translateX(-20px)">2</b>'),
            ("display:grid;grid-template-columns:20px 20px", '<b style="grid-column:2;grid-row:1">1</b><b style="grid-column:1;grid-row:1">2</b>'),
            ("", '<bdo dir="rtl">12</bdo>'),
        ):
            page = f'<span data-figure="count" data-value="12" style="{style}">{text}</span>'
            with self.subTest(style=style, text=text), self.assertRaises(ValueError):
                h2.figure_text(page)

    def test_ordered_nested_and_generated_digits_remain_valid(self):
        for page in (
            '<span data-figure="count" data-value="12" style="display:flex"><b>1</b><b>2</b></span>',
            '<span data-figure="count" data-value="12"><b>1</b><i>2</i></span>',
            '<span data-figure="count" data-value="12" style="display:inline-block;width:1ch;word-break:break-all">1<b>2</b></span>',
            '<style>span::before{content:"1"}span::after{content:"2"}</style><span data-figure="count" data-value="12"></span>',
        ):
            with self.subTest(page=page):
                self.assertEqual(h2.figure_text(page), [("count", "12", "12")])


class H2ComputedVisibility(unittest.TestCase):
    def test_valid_inline_visibility_values_use_browser_cascade(self):
        for style in ("display:inherit", "display:initial", "display:unset",
                      "display:var(--display);--display:inline", "opacity:inherit",
                      "opacity:calc(1 - 0)", "content-visibility:inherit"):
            page = f'<span data-figure="count" data-value="12" style="{style}">12</span>'
            with self.subTest(style=style):
                self.assertEqual(h2.figure_text(page), [("count", "12", "12")])

    def test_inherited_and_variable_concealment_cannot_supply_digits(self):
        for style in ("display:none", "opacity:0", "content-visibility:hidden"):
            page = (f'<div style="{style}"><span data-figure="count" data-value="12" '
                    'style="display:inherit;opacity:inherit;content-visibility:inherit">12</span></div>')
            with self.subTest(style=style):
                self.assertEqual(h2.figure_text(page), [("count", "12", "")])


class H2DashboardReadingOrder(unittest.TestCase):
    setUp = prior.H2DelegatedFindings.setUp

    def test_unrelated_inherited_display_does_not_reject_dashboard(self):
        path = self.out / "dashboard.html"
        page = path.read_text()
        self.assertIn('<p class="lede">', page)
        page = page.replace('<p class="lede">', '<p class="lede" style="display:inherit">', 1)
        path.write_text(page)
        self.assertTrue(all(p[1] for p in h2.dashboard_structure(page)))
        self.assertTrue(h2.delegated_h2(self.store, self.out, page, True)["ok"])

    def test_delegated_check_rejects_reversed_figure_digits(self):
        path = self.out / "dashboard.html"
        page = path.read_text()
        match = next(m for m in re.finditer(r'(<span\b[^>]*data-figure="[^"]+"[^>]*>)(\d{2,})(</span>)', page)
                     if m[2] != m[2][::-1])
        replacement = (match[1] + '<span style="display:flex;flex-direction:row-reverse">'
                       + ''.join(f'<b>{digit}</b>' for digit in match[2]) + '</span>' + match[3])
        page = page.replace(match[0], replacement, 1)
        path.write_text(page)
        self.assertFalse(h2.delegated_h2(self.store, self.out, page, True)["ok"])


if __name__ == "__main__":
    unittest.main()

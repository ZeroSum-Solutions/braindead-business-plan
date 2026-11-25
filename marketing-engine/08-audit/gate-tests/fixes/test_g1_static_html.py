"""G1 static HTML coverage regressions; all rebuilt artifacts stay in scratch."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import test_g1_rendered_facts as base


class StaticHtml(base.RenderedFacts):
    def test_literal_markdown_link_cannot_hide_an_unreviewed_fact(self):
        literal = "[Reviewed label](Our studio has 250 employees.)"
        self.claim_texts.append("[schema] Reviewed label")
        self.save_claims()
        original = self.template_file.read_text()
        for markup in (f"<p>{literal}</p>", f'<img alt="{literal}">',
                       f'<meta name="description" content="{literal}">'):
            with self.subTest(markup=markup):
                self.template_file.write_text(original.replace("</footer>", markup + "</footer>"))
                self.rebuild()
                self.assert_old_checks_pass()
                result = self.coverage()
                self.assertFalse(result[1], result[2])
                self.assertIn("250 employees", result[2])

    def test_fully_reviewed_literal_markdown_link_is_covered(self):
        literal = "[Reviewed label](Our studio has 250 employees.)"
        self.claim_texts.append(f"[schema] {literal}")
        self.save_claims()
        self.template_file.write_text(self.template_file.read_text().replace("</footer>", f"<p>{literal}</p></footer>"))
        self.rebuild()
        self.assert_old_checks_pass()
        result = self.coverage()
        self.assertTrue(result[1], result[2])

    def test_event_handlers_cannot_mutate_statically_reviewed_html(self):
        original = self.template_file.read_text()
        handler = "document.querySelector('footer').textContent='Our studio has 250 employees.'"
        for old, new in (("<body>", f'<body onload="{handler}">'),
                         ("<body>", f'<body ONLOAD="{handler}">'),
                         ("<body>", f'<body onload="" onload="{handler}">'),
                         ("</footer>", f'<img src="missing.png" oNeRrOr="{handler}" /></footer>'),
                         ("</footer>", f'<svg onload="{handler}"></svg></footer>'),
                         ("<footer>", f'<footer onclick="{handler}">')):
            with self.subTest(markup=new):
                self.assertIn(old, original)
                self.template_file.write_text(original.replace(old, new))
                self.rebuild()
                self.assert_old_checks_pass()
                result = self.coverage()
                self.assertFalse(result[1], result[2])
                self.assertIn("event", result[2])

    def test_event_handler_rejection_does_not_match_ordinary_attribute_values(self):
        self.template_file.write_text(self.template_file.read_text().replace(
            "<body>", '<body class="onload" data-note="onclick=example" data-onload="example">'))
        self.rebuild()
        self.assert_old_checks_pass()
        result = self.coverage()
        self.assertTrue(result[1], result[2])


if __name__ == "__main__":
    unittest.main()

"""C3 paint evidence rejects masked glyphs and ignores unpainted hit-test boxes."""
import importlib.util
import sys
import unittest
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
spec = importlib.util.spec_from_file_location("c3_paint_evidence", ENGINE / "08-audit/checks/C3.py")
c3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c3)
TICKET = "https://tickets.example.test/browse/ZAB-17/"


class C3MaskedTextAndEmptyOverlays(unittest.TestCase):
    def render(self, css="", overlay="", date="2026-11-23"):
        return c3.rendered_rows(
            f"<style>{css}</style><table><thead><tr><th>Date</th><th>Hours D/A/M</th>"
            "<th>Milestone</th></tr></thead><tbody>"
            f'<tr><td>{date}</td><td>6 / 3 / 2</td><td><a href="{TICKET}">ZAB-17</a></td>'
            '</tr></tbody></table><section data-week="2026-11-23"><h3>Week of 11-23</h3>'
            '<div class="hours"><div class="hr">Devin 6 / 40 h</div></div></section>' + overlay)

    def test_masked_dates_headers_links_and_hours_are_not_visible_source_text(self):
        for shape in ("disc", "circle", "square"):
            with self.subTest(shape=shape):
                rendered, external = self.render(f"body {{-webkit-text-security:{shape}}}")
                self.assertEqual([c["text"] for c in rendered["rows"][0]], ["", "", ""])
                self.assertEqual([c["header"] for c in rendered["rows"][0]], ["", "", ""])
                self.assertEqual(rendered["rows"][0][2]["links"], [])
                self.assertEqual(rendered["weeks"][0]["label"], "")
                self.assertEqual(rendered["weeks"][0]["hours"], [""])
                self.assertFalse(external)

    def test_masked_inline_fragments_cannot_complete_a_date(self):
        rendered, _ = self.render(date='2026-<span style="-webkit-text-security:disc">11</span>-23')
        self.assertNotIn("2026-11-23", rendered["rows"][0][0]["text"])

    def test_unmasked_descendant_of_masked_container_is_readable(self):
        rendered, external = self.render("body {-webkit-text-security:disc}"
                                        "table, section {-webkit-text-security:none}")
        self.assertEqual(rendered["rows"][0][0]["text"], "2026-11-23")
        self.assertEqual(rendered["rows"][0][0]["header"], "Date")
        self.assertEqual(rendered["rows"][0][2]["links"], [[TICKET, "ZAB-17"]])
        self.assertEqual(rendered["weeks"][0]["hours"], ["Devin 6 / 40 h"])
        self.assertFalse(external)

    def test_empty_transparent_overlay_preserves_text_and_clickable_links(self):
        for contents in ("", '<div style="position:fixed;inset:0"></div>'):
            with self.subTest(contents=contents):
                rendered, external = self.render(overlay=(
                    '<div style="position:fixed;inset:0;z-index:999999;pointer-events:none">'
                    + contents + '</div>'))
                self.assertEqual([c["text"] for c in rendered["rows"][0]],
                                 ["2026-11-23", "6 / 3 / 2", "ZAB-17"])
                self.assertEqual([c["header"] for c in rendered["rows"][0]],
                                 ["Date", "Hours D/A/M", "Milestone"])
                self.assertEqual(rendered["rows"][0][2]["links"], [[TICKET, "ZAB-17"]])
                self.assertEqual(rendered["weeks"][0]["hours"], ["Devin 6 / 40 h"])
                self.assertFalse(external)

    def test_painted_overlay_and_pseudo_overlay_still_hide_text(self):
        for paint in ("background:white", "background-image:linear-gradient(white,white)", ""):
            with self.subTest(paint=paint):
                pseudo = (".cover::before {content:'';position:fixed;inset:0;background:white}"
                          if not paint else "")
                rendered, _ = self.render(pseudo, (
                    '<div class="cover" style="position:fixed;inset:0;z-index:999999;'
                    f'pointer-events:none;{paint}"></div>'))
                self.assertEqual(rendered["rows"][0][0]["text"], "")
                self.assertEqual(rendered["rows"][0][2]["links"], [])

    def test_overlay_glyphs_cannot_substitute_for_covered_source_characters(self):
        for pseudo in (False, True):
            with self.subTest(pseudo=pseudo):
                css = "body {font:16px monospace}"
                if pseudo:
                    css += ".cover::before {content:'2099-12-31';position:absolute;inset:0;background:white}"
                background = "" if pseudo else "background:white;"
                overlay = ('<div class="cover" style="position:fixed;z-index:999999;'
                           f'{background}pointer-events:none">'
                           + ("" if pseudo else "2099-12-31") + '</div><script>'
                           "const box=document.querySelector('td').getBoundingClientRect();"
                           "Object.assign(document.querySelector('.cover').style,"
                           "{left:box.x+'px',top:box.y+'px',width:box.width+'px',height:box.height+'px'});"
                           "</script>")
                rendered, _ = self.render(css, overlay)
                self.assertEqual(rendered["rows"][0][0]["text"], "")


if __name__ == "__main__":
    unittest.main()

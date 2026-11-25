"""Offline C4 text coverage and native ordered-list numbering regressions."""
import importlib.util
import sys
import unittest
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
spec = importlib.util.spec_from_file_location("c4_painted_ranks", ENGINE / "08-audit/checks/C4.py")
c4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c4)


class C4PaintedRanks(unittest.TestCase):
    def render(self, body, css=""):
        return c4.rendered_sections(f"<style>{css}</style><h2>Ranked ideas</h2>{body}")[0]["items"]

    def test_full_text_and_wrapped_lines_are_retained(self):
        text = "A complete label with its hook and explanation."
        for css in ("", "article{width:150px}", "article{clip-path:inset(0)}",
                    "article{color:#cdbf83;background:#162430}"):
            with self.subTest(css=css):
                self.assertEqual(self.render(f"<article>{text}</article>", css)[0]["text"], text)

    def test_fragments_do_not_credit_the_full_text(self):
        text = "A complete label with its hook and explanation."
        for css in ("article{clip-path:inset(0 99% 0 0)}",
                    "article{clip-path:inset(45% 0 45% 0)}",
                    "article{width:80px;white-space:nowrap;overflow:hidden}"):
            with self.subTest(css=css):
                self.assertEqual(self.render(f"<article>{text}</article>", css), [])

    def test_covering_content_cannot_supply_reference_ink(self):
        css = ('article{position:relative}article::after{content:"";visibility:visible!important;'
               'position:absolute;inset:0 auto 0 0;width:100px;background:white}')
        self.assertEqual(self.render("<article>A complete label with explanation.</article>", css), [])

    def test_other_nodes_cannot_supply_hidden_nodes_ink(self):
        body = '<article><span class="hidden">Invisible required label</span><span>Visible different label</span></article>'
        css = "article{position:relative;height:40px}span{position:absolute;left:0;top:0}.hidden{-webkit-text-fill-color:transparent}"
        items = self.render(body, css)
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]["text"], "Visible different label")

    def test_reversed_default_and_explicit_start(self):
        items = "".join(f"<li>Idea {n}</li>" for n in range(1, 11))
        self.assertEqual([i["rank"] for i in self.render(f"<ol reversed>{items}</ol>")], list(range(10, 0, -1)))
        self.assertEqual([i["rank"] for i in self.render(f"<ol reversed start='15'>{items}</ol>")], list(range(15, 5, -1)))

    def test_value_resets_numbering_in_both_directions(self):
        items = "<li>One</li><li value='7'>Reset</li><li>Next</li><li value='0'>Zero</li><li>Last</li>"
        for attrs, want in (("", [1, 7, 8, 0, 1]), ("reversed", [5, 7, 6, 0, -1])):
            with self.subTest(attrs=attrs):
                self.assertEqual([i["rank"] for i in self.render(f"<ol {attrs}>{items}</ol>")], want)

    def test_reversed_list_with_explicit_ascending_values_is_valid(self):
        body = "<ol reversed>" + "".join(f"<li value='{n}'>Idea {n}</li>" for n in range(1, 11)) + "</ol>"
        self.assertEqual([i["rank"] for i in self.render(body)], list(range(1, 11)))

    def test_numbering_counts_only_direct_list_items(self):
        body = "<ol reversed><li>First</li><div>Other content</div><li>Last</li></ol>"
        self.assertEqual([i["rank"] for i in self.render(body)], [2, 1])

    def test_valid_zero_start_and_invalid_values(self):
        for attrs, item_attrs, want in (("start='0'", "", [0, 1]),
                                        ("start='invalid'", "value='invalid'", [1, 2]),
                                        ("reversed start='invalid'", "value='invalid'", [2, 1])):
            with self.subTest(attrs=attrs):
                body = f"<ol {attrs}><li {item_attrs}>First</li><li>Last</li></ol>"
                self.assertEqual([i["rank"] for i in self.render(body)], want)


if __name__ == "__main__":
    unittest.main()

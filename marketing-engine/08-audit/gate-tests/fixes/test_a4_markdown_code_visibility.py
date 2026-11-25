"""Markdown code is visible text, while real hidden HTML cannot prove A4."""
import importlib.util
from pathlib import Path
import unittest


spec = importlib.util.spec_from_file_location("a4_code_support", Path(__file__).with_name("test_a4_acceptance.py"))
support = importlib.util.module_from_spec(spec)
spec.loader.exec_module(support)
a4 = support.a4


class A4MarkdownCodeVisibility(unittest.TestCase):
    asset_id, digest = "asset-alpha", "a" * 64
    table = f"| ID | SHA-256 |\n|---|---|\n| `{asset_id}` | `{digest}` |\n"

    def pairs(self, text):
        return a4._readme_pairs(text, {self.asset_id})

    def test_inline_code_cannot_hide_the_asset_table(self):
        for code in ("`<script>`", "`<style>`", "`<!--`", "`<div hidden>`",
                     "``one ` and <script>``", "`line one\n<script>`"):
            with self.subTest(code=code):
                self.assertEqual(self.pairs(f"Example: {code}.\n\n" + self.table),
                                 {(self.asset_id, self.digest)})

    def test_fenced_code_cannot_hide_the_asset_table(self):
        for opening, closing in (("```html", "```"), ("~~~html", "~~~"),
                                 ("````html", "`````"), ("   ```html", "   ```")):
            with self.subTest(opening=opening):
                text = f"{opening}\n<script>\n<!--\n`unmatched\n{closing}\n\n" + self.table
                self.assertEqual(self.pairs(text), {(self.asset_id, self.digest)})

    def test_code_text_is_preserved_for_repeated_visibility_filtering(self):
        for text in ("`<script>`", "``one ` and <style>``", "~~~html\n<script>\n~~~\n"):
            with self.subTest(text=text):
                self.assertEqual(a4._visible_md(text), text)
                self.assertEqual(a4._visible_md(a4._visible_md(text)), text)

    def test_code_cannot_reveal_a_hidden_index(self):
        for opening, closing in (("<script>", "</script>"), ("<template>", "</template>"),
                                 ("<div hidden>", "</div>"), ("<!--", "-->")):
            for content in (self.table, "```md\n" + self.table + "```\n"):
                with self.subTest(opening=opening, fenced=content != self.table):
                    self.assertEqual(self.pairs(opening + "\n" + content + closing), set())
                    self.assertEqual(self.pairs("`<script>`\n\n" + opening + "\n" + content + closing), set())

    def test_real_html_in_attributes_and_raw_text_keeps_its_meaning(self):
        for text in ('<div title="`" hidden>\n' + self.table + '\n`</div>',
                     '<script>const text = "`</script><div hidden>\n' + self.table + '\n`</div>',
                     '<!-- ` -->\n<div hidden>\n' + self.table + '\n`</div>'):
            with self.subTest(text=text):
                self.assertEqual(self.pairs(text), set())

    def test_unmatched_inline_delimiters_do_not_hide_real_html(self):
        self.assertEqual(self.pairs("Example: `<script>\n\n" + self.table), set())

    def test_stack_and_routing_tables_survive_code_examples(self):
        table = "| Tool | Fallback |\n|---|---|\n| `uv` | none |\n"
        for prefix in ("`<script>`\n\n", "```html\n<style>\n```\n\n"):
            with self.subTest(prefix=prefix):
                self.assertEqual(a4._md_rows(prefix + table, {"tool"}), [(["uv"], "none")])


if __name__ == "__main__":
    unittest.main()

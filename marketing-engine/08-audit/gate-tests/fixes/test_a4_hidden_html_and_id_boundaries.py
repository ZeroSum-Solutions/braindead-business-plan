"""A4 documentation must be visible and identify whole asset IDs."""
import importlib.util
from pathlib import Path
import unittest


spec = importlib.util.spec_from_file_location("a4_html_support", Path(__file__).with_name("test_a4_acceptance.py"))
support = importlib.util.module_from_spec(spec)
spec.loader.exec_module(support)
a4 = support.a4


class A4HiddenHTMLAndIDBoundaries(unittest.TestCase):
    setUp = support.A4Acceptance.setUp
    write = support.A4Acceptance.write
    routing = support.A4Acceptance.routing
    evaluate = support.A4Acceptance.evaluate
    assert_rejected = support.A4Acceptance.assert_rejected

    documents = (("README.md", "README.md indexes"), ("02-stack/STACK.md", "STACK.md names"),
                 ("04-agents/ROUTING.md", "ROUTING.md names"))

    def test_script_blocks_cannot_supply_required_documentation(self):
        for rel, part in self.documents:
            original = (self.root / rel).read_text()
            with self.subTest(document=rel):
                self.write(rel, "<script>\n" + original + "\n</script>")
                self.assert_rejected(part)
            self.write(rel, original)

    def test_other_hidden_html_cannot_supply_required_documentation(self):
        wrappers = (("<STYLE>", "</STYLE>"), ("<template>", "</template>"),
                    ("<noscript>", "</noscript>"), ("<head>", "</head>"),
                    ("<div hidden>", "</div>"), ("<div hidden='false'>", "</div>"),
                    ("<div style='display: none !important'>", "</div>"),
                    ("<div style='visibility: hidden'>", "</div>"),
                    ("<div style='display:none' style='display:block'>", "</div>"),
                    ("<template><template></template>", "</template>"),
                    ("<div hidden><template></div>", "</template>"),
                    ("<!--", "-->"))
        for rel, part in self.documents:
            original = (self.root / rel).read_text()
            for opening, closing in wrappers:
                with self.subTest(document=rel, opening=opening):
                    self.write(rel, opening + "\n" + original + "\n" + closing)
                    self.assert_rejected(part)
            self.write(rel, original)

    def test_unclosed_and_self_closing_script_still_hide_documentation(self):
        for opening in ("<script>", "<ScRiPt type='text/plain' data-note='>'>", "<script/>", "<!--"):
            with self.subTest(opening=opening):
                self.write("README.md", opening + "\n" + self.readme + "\n".join(
                    f"| {a['id']} | {a['sha256']} |" for a in self.items))
                self.assert_rejected("README.md indexes")

    def test_visible_documents_survive_hidden_noise_and_inline_formatting(self):
        for rel, _ in self.documents:
            original = (self.root / rel).read_text()
            self.write(rel, "<script>\n<!-- <div>not documentation</div> -->\n</script>\n" +
                       "<div>\n\n" + original + "\n\n</div>")
        self.assertTrue(self.evaluate()["passed"])
        self.write("README.md", "\n\n".join(
            f"Asset ID <strong>{a['id']}</strong>: <code>{a['sha256']}</code>" for a in self.items))
        self.assertTrue(self.evaluate()["passed"])

    def test_hidden_digest_cannot_complete_a_visible_entry(self):
        self.write("README.md", "\n\n".join(
            f"Asset ID {a['id']}: <script>{a['sha256']}</script>" for a in self.items))
        self.assert_rejected("README.md indexes")

    def test_sentence_final_periods_allow_readme_prose(self):
        for template in ("Asset ID {id}. SHA-256: {sha256}",
                         "Asset ID {id}.\nSHA-256: {sha256}",
                         "SHA-256: {sha256}. Asset ID {id}.",
                         "Asset ID {id}, SHA-256: {sha256}"):
            with self.subTest(template=template):
                self.write("README.md", "\n\n".join(template.format(**a) for a in self.items))
                self.assertTrue(self.evaluate()["passed"])

    def test_embedded_path_and_identifier_fragments_still_fail(self):
        for prefix, suffix in (("assets/", ""), ("nested.", ""), ("", ".png"), ("", "./clip"),
                               ("", "/clip"), ("", "-copy"), ("", "_copy"), ("x", ""),
                               ("assets\\", ""), ("", "\\clip")):
            with self.subTest(prefix=prefix, suffix=suffix):
                self.write("README.md", "\n\n".join(
                    f"Asset ID {prefix}{a['id']}{suffix}: SHA-256: {a['sha256']}" for a in self.items))
                self.assert_rejected("README.md indexes")

    def test_periods_preserve_the_exact_id_and_digest_pairing(self):
        first, second = self.items
        self.write("README.md", f"Asset ID {first['id']}. SHA-256: {second['sha256']}\n\n"
                   f"Asset ID {second['id']}. SHA-256: {first['sha256']}")
        self.assert_rejected("README.md indexes")


if __name__ == "__main__":
    unittest.main()

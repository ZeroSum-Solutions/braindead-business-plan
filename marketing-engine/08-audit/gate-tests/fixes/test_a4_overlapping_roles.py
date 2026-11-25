"""README ID and digest roles remain distinct even when their values overlap."""
import importlib.util
from pathlib import Path
import unittest


spec = importlib.util.spec_from_file_location("a4_overlap_support", Path(__file__).with_name("test_a4_acceptance.py"))
support = importlib.util.module_from_spec(spec)
spec.loader.exec_module(support)
a4 = support.a4


class A4OverlappingRoles(unittest.TestCase):
    setUp = support.A4Acceptance.setUp
    write = support.A4Acceptance.write
    routing = support.A4Acceptance.routing
    evaluate = support.A4Acceptance.evaluate
    assert_rejected = support.A4Acceptance.assert_rejected

    def use_digest_ids(self):
        for item in self.items:
            item["id"] = item["sha256"]
        self.write("assets/INDEX.json", {"assets": self.items})

    def test_prose_and_tables_accept_an_id_equal_to_its_digest(self):
        self.use_digest_ids()
        for template in ("{id}: {sha256}", "__{id}__: __{sha256}__",
                         "- ID: `{id}`\n  SHA-256: `{sha256}`",
                         "SHA-256: `{sha256}`, ID: `{id}`",
                         "| `{id}` | `{sha256}` |"):
            with self.subTest(template=template):
                header = self.readme if template.startswith("|") else ""
                separator = "\n" if header else "\n\n"
                self.write("README.md", header + separator.join(template.format(**a) for a in self.items))
                self.assertTrue(self.evaluate()["passed"])

    def test_case_normalization_applies_only_to_the_digest_role(self):
        self.use_digest_ids()
        self.write("README.md", "\n\n".join(f"{a['id']}: {a['sha256'].upper()}" for a in self.items))
        self.assertTrue(self.evaluate()["passed"])
        self.write("README.md", "\n\n".join(f"{a['id'].upper()}: {a['sha256'].upper()}" for a in self.items))
        self.assert_rejected("README.md indexes")

    def test_one_occurrence_cannot_supply_both_roles(self):
        self.use_digest_ids()
        self.write("README.md", "\n\n".join(a["id"] for a in self.items))
        self.assert_rejected("README.md indexes")

    def test_wrong_digest_and_grouped_values_still_fail(self):
        self.use_digest_ids()
        a, b = self.items
        for text in (f"{a['id']}: {b['sha256']}; {b['id']}: {a['sha256']}",
                     f"{a['id']}, {b['id']}: {a['sha256']}, {b['sha256']}",
                     f"{a['id']}\n\n{a['sha256']}\n\n{b['id']}\n\n{b['sha256']}"):
            with self.subTest(text=text):
                self.write("README.md", text)
                self.assert_rejected("README.md indexes")

    def test_another_assets_id_can_be_a_digest_in_either_order(self):
        a, b = self.items
        b["id"] = a["sha256"]
        self.write("assets/INDEX.json", {"assets": self.items})
        for template in ("{id}: {sha256}", "{sha256}: {id}"):
            with self.subTest(template=template):
                self.write("README.md", "\n\n".join(template.format(**item) for item in self.items))
                self.assertTrue(self.evaluate()["passed"])

    def test_explicit_roles_disambiguate_multiple_pairs_and_digest_first(self):
        self.use_digest_ids()
        a, b = self.items
        a["id"], b["id"] = b["id"], a["id"]
        self.write("assets/INDEX.json", {"assets": self.items})
        for template in ("ID: {id}, SHA-256: {sha256}", "SHA-256: {sha256}, ID: {id}"):
            with self.subTest(template=template):
                self.write("README.md", ", ".join(template.format(**item) for item in self.items))
                self.assertTrue(self.evaluate()["passed"])

    def test_one_ambiguous_pair_cannot_document_two_assets(self):
        a, b = "a" * 64, "b" * 64
        self.assertEqual(a4._readme_pairs(f"{a}: {b}", {a, b}), {(a, b)})


if __name__ == "__main__":
    unittest.main()

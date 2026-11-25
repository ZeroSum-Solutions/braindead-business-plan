"""A4 requires resolved fallbacks and compares README hex digests by value."""
import importlib.util
from pathlib import Path
import unittest


spec = importlib.util.spec_from_file_location("a4_hex_support", Path(__file__).with_name("test_a4_acceptance.py"))
support = importlib.util.module_from_spec(spec)
spec.loader.exec_module(support)
a4 = support.a4


class A4FallbackAndHex(unittest.TestCase):
    setUp = support.A4Acceptance.setUp
    write = support.A4Acceptance.write
    routing = support.A4Acceptance.routing
    evaluate = support.A4Acceptance.evaluate
    assert_rejected = support.A4Acceptance.assert_rejected

    def test_stack_rejects_placeholder_phrases(self):
        original = (self.root / "02-stack/STACK.md").read_text()
        for fallback in ("TODO: choose fallback", "TBD after testing", "**Todo**: choose fallback",
                         "`TBD`: choose fallback", "unknown until testing", "to be determined",
                         "to be decided", "to be chosen", "to be confirmed"):
            with self.subTest(fallback=fallback):
                self.write("02-stack/STACK.md", original.replace("| `uv` | none |", f"| `uv` | {fallback} |"))
                self.assert_rejected("STACK.md names")

    def test_named_fallback_and_explicit_none_still_pass(self):
        original = (self.root / "02-stack/STACK.md").read_text()
        self.write("02-stack/STACK.md", original.replace("| `uv` | none |", "| `uv` | pip |"))
        self.assertTrue(self.evaluate()["passed"])

    def test_readme_accepts_uppercase_and_mixed_case_digests(self):
        for mode in ("upper", "mixed"):
            for template in ("| `{id}` | `{sha256}` |", "__{id}__: __{sha256}__",
                             "`{sha256}`: `{id}`"):
                with self.subTest(mode=mode, template=template):
                    entries = []
                    for asset in self.items:
                        digest = asset["sha256"].upper() if mode == "upper" else "".join(
                            c.upper() if i % 2 else c for i, c in enumerate(asset["sha256"]))
                        entries.append(template.format(id=asset["id"], sha256=digest))
                    header = self.readme if template.startswith("|") else ""
                    separator = "\n" if template.startswith("|") else "\n\n"
                    self.write("README.md", header + separator.join(entries))
                    self.assertTrue(self.evaluate()["passed"])

    def test_hex_normalization_preserves_id_and_digest_binding(self):
        first, second = self.items
        for text in (f"{first['id'].upper()}: {first['sha256'].upper()}; "
                     f"{second['id']}: {second['sha256'].upper()}",
                     f"{first['id']}: {second['sha256'].upper()}; "
                     f"{second['id']}: {first['sha256'].upper()}"):
            with self.subTest(text=text):
                self.write("README.md", text)
                self.assert_rejected("README.md indexes")

    def test_readme_rejects_malformed_hex_in_tables_and_prose(self):
        for digest in ("A" * 63, "A" * 65, "G" * 64):
            for template in ("| {id} | {sha256} |", "{id}: {sha256}"):
                with self.subTest(digest=digest, template=template):
                    header = self.readme if template.startswith("|") else ""
                    self.write("README.md", header + "\n".join(
                        template.format(id=a["id"], sha256=digest) for a in self.items))
                    self.assert_rejected("README.md indexes")


if __name__ == "__main__":
    unittest.main()

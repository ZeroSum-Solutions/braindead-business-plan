"""Exercise G1 with temporary pages and stored verdicts; no verifier or external commands."""
import hashlib
import sys
import unittest
from contextlib import ExitStack
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parent))
import test_g1_acceptance as base
from aeo import claimcheck, pagebuild

g1 = base.g1
FACT = "Our studio employs 25 engineers."
ANSWER = FACT + " " + " ".join(["word"] * 35) + "."
QUESTIONS = ("How does the team work?", "Where does the team work?", "What does the team build?")
CLAIMS = (FACT, "We build useful software for local businesses.", "2026-11-19", *QUESTIONS, ANSWER)


class PageText(base.TempCase):
    def setUp(self):
        super().setUp()
        self.pages = []
        quote = " ".join(CLAIMS)
        self.write("evidence/source.txt", quote)
        sha = hashlib.sha256(quote.encode()).hexdigest()
        for slug, pid in (("answer", 17), ("second", 18), ("third", 19)):
            self.pages.append(self.out / "pages" / slug)
            self.write(f"pages/{slug}/page.md", f"---\nslug: {slug}\ntitle: {FACT}\n"
                       f"description: {FACT} We build useful software for local businesses.\nprompt_id: {pid}\n"
                       f"published: 2026-11-19\nmodified: 2026-11-19\n---\n# {FACT}\n\n{FACT}\n\n"
                       + "\n\n".join(f"## {q}\n{ANSWER}" for q in QUESTIONS) + "\n")
            self.write(f"pages/{slug}/schema.jsonld", {"@graph": [
                {"@type": "Organization", "@id": "https://example.org/#org", "logo": "logo.png", "sameAs": ["profile"]},
                {"@type": "FAQPage", "mainEntity": [{} for _ in QUESTIONS]}]})
            self.write(f"pages/{slug}/index.html", '<script type="application/ld+json">Organization FAQPage</script>')
            self.write(f"pages/{slug}/evidence.md", f'## E1\n- url: https://example.org/source\n- fetched: 2026-11-19\n'
                       f'- snapshot: evidence/source.txt\n- sha256: {sha}\n- quote: "{quote}"\n')
            self.write(f"pages/{slug}/claims.md", "".join(
                f"| C{i} | {text} | E1 | supported | [ ] |\n" for i, text in enumerate(CLAIMS, 1)))
        self.verdicts()

    def verdicts(self):
        pages = claimcheck.collect(self.out)
        sol = {p["slug"]: {"ok": True, "model": "gpt-6.1-sol", **claimcheck.stamp_verdicts(
            p, claimcheck.SOL_PROMPT, [{"id": c["id"], "verdict": "supported"} for c in p["claims"]])} for p in pages}
        jev = {claimcheck.fingerprint(c): 0.9 for p in pages for c in p["claims"]}
        self.write("claim-check-sol.json", sol)
        self.write("jev-answers.json", {"by_fingerprint": jev})
        self.write("claim-check.json", claimcheck.merge(pages, sol, jev))

    def audit_parts(self):
        with ExitStack() as stack:
            stack.enter_context(patch.object(self.ctx, "engine", return_value=SimpleNamespace(ok=True, rc=0)))
            for obj, names in ((g1, ("preview_part", "aeo_tests_part")),
                               (g1.checklib, ("eng_part", "manifest_part", "panel_part"))):
                for name in names:
                    stack.enter_context(patch.object(obj, name, return_value=("isolated external dependency", True, "")))
            return g1.run(self.ctx)["parts"]

    def claims_ok(self):
        parts = [p for p in self.audit_parts() if "claim" in p["name"] and not p["name"].startswith("three pages")]
        self.assertTrue(parts)
        return all(p["ok"] for p in parts)

    def replace(self, old, new):
        path = self.pages[0] / "page.md"
        path.write_text(path.read_text().replace(old, new, 1))

    def test_spaced_metadata_keeps_prompt_17_and_identical_rendered_content(self):
        path = self.pages[0] / "page.md"
        original = path.read_text()
        for line in ("prompt_id:   17  ", " prompt_id : 17\t", "prompt_id:\t17"):
            with self.subTest(line=line):
                path.write_text(original.replace("prompt_id: 17", line))
                self.assertEqual(pagebuild.parse(path.read_text()), pagebuild.parse(original))
                part = next(p for p in self.audit_parts() if p["name"].startswith("three pages"))
                self.assertTrue(part["ok"], part["detail"])

    def test_missing_prompt_17_still_fails(self):
        self.replace("prompt_id: 17", "prompt_id: 20")
        part = next(p for p in self.audit_parts() if p["name"].startswith("three pages"))
        self.assertFalse(part["ok"])

    def test_all_page_text_with_current_supported_verdicts_passes(self):
        self.assertTrue(self.claims_ok())

    def test_unclaimed_headings_metadata_and_body_fail(self):
        path = self.pages[0] / "page.md"
        original = path.read_text()
        for old, new in ((f"# {FACT}", "# Our studio employs 250 engineers."),
                         (QUESTIONS[0], "Why does our studio employ 250 engineers?"),
                         (f"title: {FACT}", "title: Our studio employs 250 engineers."),
                         (f"description: {FACT}", "description: Our studio employs 250 engineers."),
                         ("published: 2026-11-19", "published: 2026-11-20"),
                         ("modified: 2026-11-19", "modified: 2026-11-20"),
                         (f"\n\n{FACT}\n", "\n\nOur studio employs 250 engineers.\n"),
                         (ANSWER, ANSWER.replace("25", "250"))):
            with self.subTest(field=old):
                path.write_text(original.replace(old, new, 1))
                self.assertFalse(self.claims_ok())

    def test_new_claim_needs_fresh_sol_and_jev_verdicts(self):
        self.replace(f"# {FACT}", "# Our studio employs 250 engineers.")
        path = self.pages[0] / "claims.md"
        path.write_text(path.read_text() + "| C8 | Our studio employs 250 engineers. | E1 | supported | [ ] |\n")
        self.assertFalse(self.claims_ok())


if __name__ == "__main__":
    unittest.main()

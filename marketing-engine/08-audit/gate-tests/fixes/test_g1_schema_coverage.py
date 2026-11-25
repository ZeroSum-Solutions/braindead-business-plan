"""G1 coverage, evidence and stored verdicts agree with real AEO lint in scratch pages."""
import hashlib
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import test_g1_acceptance as base
from aeo import claimcheck, lint, pagebuild

g1 = base.g1


class SchemaCoverage(base.TempCase):
    def setUp(self):
        super().setUp()
        md = ("---\nslug: answer\ntitle: A studio CRM and booking setup\n"
              "description: A practical account of how a studio connects enquiries, bookings and proposal reminders inside its existing tools.\n"
              "prompt_id: 17\npublished: 2026-11-19\nmodified: 2026-11-20\n---\n"
              "# CRM and booking for a small studio\n\nA studio can keep enquiries and bookings together.\n\n")
        answer = ("Form, email and LinkedIn enquiries land in one record, with an owner for each. "
                  "A booking link for discovery calls writes each call to the same record. "
                  "Each open proposal has a next step and a date, and its owner is reminded when it comes due.")
        for q in ("What does the setup cover?", "How are calls recorded?", "How do owners track the next step?"):
            md += f"## {q}\n{answer}\n\n"
        self.page_dir = self.write("pages/answer/page.md", md).parent
        self.page = pagebuild.parse(md)
        org = pagebuild.load_org()
        template = (base.ENGINE / "06-templates/aeo/answer-page.html").read_text()
        self.write("pages/answer/index.html", pagebuild.render_html(self.page, org, template=template))
        self.write("pages/answer/schema.jsonld", pagebuild.graph(self.page, org))
        self.structural = [self.page["h1"], *[s["q"] for s in self.page["sections"]],
                           *[self.page["meta"][k] for k in ("title", "description", "published", "modified")]]
        body = list(dict.fromkeys(lint.page_sentences(self.page)))
        urls = [org["organization"]["logo"]["url"], *org["organization"]["sameAs"]]
        texts = body + [f"[schema] {s}" for t in self.structural for s in lint.sentences(t)] + [f"[schema] {u}" for u in urls]
        quote = " ".join([*body, *self.structural, *urls])
        self.write("evidence/source.txt", quote)
        sha = hashlib.sha256(quote.encode()).hexdigest()
        self.write("pages/answer/evidence.md", f'## E1\n- url: https://example.org/source\n- fetched: 2026-11-20\n'
                   f'- snapshot: evidence/source.txt\n- sha256: {sha}\n- quote: "{quote}"\n')
        self.claims = self.write("pages/answer/claims.md", "".join(
            f"| C{i} | {text} | E1 | pending | [ ] |\n" for i, text in enumerate(texts, 1)))
        self.verdicts()

    def verdicts(self):
        pages = claimcheck.collect(self.out)
        sol = {p["slug"]: {"ok": True, "model": "gpt-6.1-sol", **claimcheck.stamp_verdicts(
            p, claimcheck.SOL_PROMPT, [{"id": c["id"], "verdict": "supported"} for c in p["claims"]])} for p in pages}
        jev = {claimcheck.fingerprint(c): 0.9 for p in pages for c in p["claims"]}
        self.write("claim-check-sol.json", sol)
        self.write("jev-answers.json", {"by_fingerprint": jev})
        self.write("claim-check.json", claimcheck.merge(pages, sol, jev))

    def coverage(self):
        return g1.coverage_part(self.ctx, [self.page_dir])

    def lint(self):
        return lint.lint_page(self.page_dir, out_root=self.out)

    def assert_lint_passes(self):
        result = self.lint()
        self.assertTrue(result["pass"], [c for c in result["checks"] if not c["pass"]])

    def test_schema_rows_cover_structural_text_and_pass_real_lint_and_claim_checks(self):
        self.assert_lint_passes()
        coverage = self.coverage()
        self.assertTrue(coverage[1], coverage[2])
        for check in (g1.evidence_part, g1.claims_part):
            result = check(self.ctx, [self.page_dir])
            self.assertTrue(result[1], result[2])

    def test_bare_structural_rows_still_fail_lint_as_orphans(self):
        text = self.claims.read_text()
        for item in self.structural:
            text = text.replace(f"[schema] {item}", item)
        self.claims.write_text(text)
        self.assertTrue(self.coverage()[1])
        result = self.lint()
        orphan = next(c for c in result["checks"] if c["check"] == "no claim row for text that is not on the page")
        self.assertFalse(result["pass"])
        self.assertFalse(orphan["pass"])

    def test_each_missing_heading_or_metadata_claim_fails_coverage_even_when_lint_passes(self):
        original = self.claims.read_text()
        for item in self.structural:
            with self.subTest(item=item):
                self.claims.write_text("".join(line for line in original.splitlines(keepends=True)
                                               if f"| [schema] {item} |" not in line))
                self.assert_lint_passes()
                self.assertFalse(self.coverage()[1])

    def test_schema_rows_cannot_substitute_for_body_sentence_claims(self):
        intro = self.page["intro"]
        self.claims.write_text(self.claims.read_text().replace(f"| {intro} |", f"| [schema] {intro} |"))
        self.assertFalse(self.coverage()[1])
        self.assertFalse(self.lint()["pass"])

    def test_schema_text_must_match_exactly_after_normalization(self):
        original = self.claims.read_text()
        title = self.page["meta"]["title"]
        for value in (f"Not {title}", f"{title} is unverified", f"[schema] {title}"):
            with self.subTest(value=value):
                self.claims.write_text(original.replace(f"| [schema] {title} |", f"| [schema] {value} |"))
                self.assert_lint_passes()
                self.assertFalse(self.coverage()[1])

    def test_schema_rows_still_require_current_fingerprint_verdicts(self):
        title = self.page["meta"]["title"]
        self.claims.write_text(self.claims.read_text().replace(f"[schema] {title}", f"[schema]  {title}"))
        self.assert_lint_passes()
        self.assertTrue(self.coverage()[1])
        self.assertFalse(g1.claims_part(self.ctx, [self.page_dir])[1])
        self.verdicts()
        self.assertTrue(g1.claims_part(self.ctx, [self.page_dir])[1])


if __name__ == "__main__":
    unittest.main()

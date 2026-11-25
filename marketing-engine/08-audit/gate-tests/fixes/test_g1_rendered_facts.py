"""G1 reads template copy and structured facts, using only scratch pages and verdicts."""
import hashlib
import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parent))
import test_g1_acceptance as base
from aeo import claimcheck, lint, pagebuild

g1 = base.g1
TITLE = "A studio CRM and booking setup"
DESCRIPTION = "A practical account of enquiries, bookings and proposal reminders inside existing tools."
QUESTIONS = ("What does the setup cover?", "How are calls recorded?", "How do owners track the next step?")
ANSWER = ("Form, email and LinkedIn enquiries land in one record, with an owner for each. "
          "A booking link for discovery calls writes each call to the same record. "
          "Each open proposal has a next step and a date, and its owner is reminded when it comes due.")


class RenderedFacts(base.TempCase):
    def setUp(self):
        super().setUp()
        self.org = {"site": "https://example.org", "og_image": "https://example.org/social.png", "organization": {
            "@type": "Organization", "@id": "https://example.org/#organization", "name": "Test Studio",
            "logo": {"@type": "ImageObject", "url": "https://example.org/logo.png", "width": 180},
            "sameAs": ["https://example.org/profile"], "founder": {"@type": "Person", "name": "Ada Founder"},
            "address": {"@type": "PostalAddress", "addressLocality": "Test City"}}}
        self.org_file = self.root / "org.json"
        self.template_file = self.root / "06-templates/aeo/answer-page.html"
        self.template_file.parent.mkdir(parents=True)
        self.template_file.write_text((base.ENGINE / "06-templates/aeo/answer-page.html").read_text())
        p = patch.object(pagebuild, "ORG_FILE", self.org_file)
        p.start()
        self.addCleanup(p.stop)
        p = patch.object(lint, "__file__", str(self.root / "03-pipelines/aeo/lint.py"))
        p.start()
        self.addCleanup(p.stop)
        md = (f"---\nslug: answer\ntitle: {TITLE}\ndescription: {DESCRIPTION}\nprompt_id: 17\n"
              "published: 2026-11-19\nmodified: 2026-11-20\n---\n# CRM and booking for a studio\n\n"
              "A studio can keep enquiries and bookings together.\n\n"
              + "\n\n".join(f"## {q}\n{ANSWER}" for q in QUESTIONS) + "\n")
        self.page_dir = self.write("pages/answer/page.md", md).parent
        self.page = pagebuild.parse(md)
        self.rebuild()
        self.claim_texts = list(dict.fromkeys(lint.page_sentences(self.page)))
        structural = [self.page["h1"], *QUESTIONS, TITLE, DESCRIPTION, "2026-11-19", "2026-11-20",
                      "Test Studio · Test City", "Updated 2026-11-20", "Published 2026-11-19.",
                      "Last updated 2026-11-20.", "Test Studio is a business systems studio in Test City.",
                      "Facts on this page are quoted from the studio's own public pages; the evidence file lists each source.",
                      "Test Studio logo", "Test Studio", "Test Studio: answers", "https://example.org/social.png",
                      "https://example.org/answers/answer"]
        self.claim_texts += [f"[schema] {s}" for s in structural]
        facts = {"Organization.@type": "Organization", "Organization.@id": "https://example.org/#organization", "Organization.name": "Test Studio",
                 "Organization.logo.@type": "ImageObject", "Organization.founder.@type": "Person",
                 "Organization.address.@type": "PostalAddress", "WebPage.@type": "WebPage", "FAQPage.@type": "FAQPage",
                 "Organization.logo.url": "https://example.org/logo.png", "Organization.logo.width": 180,
                 "Organization.sameAs[0]": "https://example.org/profile", "Organization.founder.name": "Ada Founder",
                 "Organization.address.addressLocality": "Test City", "WebPage.@id": "https://example.org/answers/answer#webpage",
                 "WebPage.url": "https://example.org/answers/answer", "WebPage.name": TITLE, "WebPage.description": DESCRIPTION,
                 "WebPage.inLanguage": "en-US", "WebPage.datePublished": "2026-11-19", "WebPage.dateModified": "2026-11-20",
                 "WebPage.about.@id": "https://example.org/#organization", "WebPage.publisher.@id": "https://example.org/#organization",
                 "WebPage.mainEntity.@id": "https://example.org/answers/answer#faq", "FAQPage.@id": "https://example.org/answers/answer#faq"}
        for i, q in enumerate(QUESTIONS):
            facts[f"FAQPage.mainEntity[{i}].@type"] = "Question"
            facts[f"FAQPage.mainEntity[{i}].acceptedAnswer.@type"] = "Answer"
            facts[f"FAQPage.mainEntity[{i}].name"] = q
            facts[f"FAQPage.mainEntity[{i}].acceptedAnswer.text"] = ANSWER
        self.claim_texts += [f"[schema] {path}: {json.dumps(value, ensure_ascii=False)}" for path, value in facts.items()]
        self.save_claims()

    def rebuild(self):
        self.org_file.write_text(json.dumps(self.org))
        self.write("pages/answer/index.html", pagebuild.render_html(self.page, self.org, template=self.template_file.read_text()))
        self.write("pages/answer/schema.jsonld", pagebuild.graph(self.page, self.org))

    def save_claims(self):
        quote = " ".join(self.claim_texts)
        self.write("evidence/source.txt", quote)
        self.write("pages/answer/evidence.md", '## E1\n- url: https://example.org/source\n- fetched: 2026-11-20\n'
                   f'- snapshot: evidence/source.txt\n- sha256: {hashlib.sha256(quote.encode()).hexdigest()}\n- quote: "{quote}"\n')
        self.write("pages/answer/claims.md", "".join(f"| C{i} | {text} | E1 | pending | [ ] |\n"
                   for i, text in enumerate(self.claim_texts, 1)))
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

    def assert_old_checks_pass(self):
        result = lint.lint_page(self.page_dir, out_root=self.out)
        self.assertTrue(result["pass"], [c for c in result["checks"] if not c["pass"]])
        for check in (g1.claims_part, g1.evidence_part):
            result = check(self.ctx, [self.page_dir])
            self.assertTrue(result[1], result[2])

    def test_complete_rendered_facts_pass_without_changing_source_files(self):
        before = {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        self.assert_old_checks_pass()
        result = self.coverage()
        self.assertTrue(result[1], result[2])
        self.assertEqual(before, {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()})

    def test_changed_founder_after_rebuild_is_uncovered_even_with_old_supported_claims(self):
        self.org["organization"]["founder"]["name"] = "Unsupported Founder"
        self.rebuild()
        self.assert_old_checks_pass()
        self.assertFalse(self.coverage()[1])

    def test_added_footer_fact_after_rebuild_is_uncovered(self):
        text = self.template_file.read_text().replace("</footer>", "<p>Our studio has 250 employees.</p></footer>")
        self.template_file.write_text(text)
        self.rebuild()
        self.assert_old_checks_pass()
        self.assertFalse(self.coverage()[1])

    def test_schema_property_is_bound_to_its_field_not_just_a_known_value(self):
        self.org["organization"]["founder"]["name"] = "Test Studio"
        self.rebuild()
        self.assert_old_checks_pass()
        self.assertFalse(self.coverage()[1])

    def test_nested_schema_type_is_a_fact_too(self):
        self.org["organization"]["founder"]["@type"] = "Physician"
        self.rebuild()
        self.assert_old_checks_pass()
        self.assertFalse(self.coverage()[1])

    def test_dynamic_text_cannot_bypass_static_coverage(self):
        original = self.template_file.read_text()
        for markup in ('<script>document.write("Our studio has 250 employees.")</script>',
                       '<style>footer::after { content: "Our studio has 250 employees."; }</style>',
                       '<input readonly value="Our studio has 250 employees.">'):
            with self.subTest(markup=markup):
                self.template_file.write_text(original.replace("</footer>", markup + "</footer>"))
                self.rebuild()
                self.assert_old_checks_pass()
                self.assertFalse(self.coverage()[1])

    def test_extra_nested_schema_facts_in_either_artifact_are_uncovered(self):
        for filename in ("index.html", "schema.jsonld"):
            with self.subTest(filename=filename):
                self.rebuild()
                path = self.page_dir / filename
                if filename == "index.html":
                    extra = '<SCRIPT TYPE="application/ld+json">{"@type":"Organization","award":"Best studio"}</SCRIPT>'
                    path.write_text(path.read_text().replace("</head>", extra + "</head>"))
                else:
                    graph = json.loads(path.read_text())
                    graph["@graph"][0]["award"] = "Best studio"
                    path.write_text(json.dumps(graph))
                self.assertFalse(self.coverage()[1])

    def test_template_inline_text_alt_and_metadata_are_covered(self):
        original = self.template_file.read_text()
        for markup in ('<p>Our studio <strong>has 250</strong> employees.</p>',
                       '<img alt="Our studio has 250 employees.">',
                       '<meta name="description" content="Our studio has 250 employees.">'):
            with self.subTest(markup=markup):
                self.template_file.write_text(original.replace("</footer>", markup + "</footer>"))
                self.rebuild()
                self.assertFalse(self.coverage()[1])

    def test_covering_new_fact_still_requires_fresh_fingerprint_verdicts(self):
        self.org["organization"]["founder"]["name"] = "New Founder"
        self.rebuild()
        path = self.page_dir / "claims.md"
        path.write_text(path.read_text().replace('Organization.founder.name: "Ada Founder"',
                                                'Organization.founder.name: "New Founder"'))
        self.assertTrue(self.coverage()[1])
        self.assertFalse(g1.claims_part(self.ctx, [self.page_dir])[1])

    def test_missing_or_malformed_rendered_artifacts_fail_closed(self):
        for filename in ("index.html", "schema.jsonld"):
            for value in (None, "{}", '<script type="application/ld+json">not JSON</script>'):
                with self.subTest(filename=filename, value=value):
                    self.rebuild()
                    path = self.page_dir / filename
                    path.unlink() if value is None else path.write_text(value)
                    self.assertFalse(self.coverage()[1])


if __name__ == "__main__":
    unittest.main()

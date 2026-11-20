"""G2 polite requests, conditional opt-outs and source quotations; no verifier or sends."""
import importlib.util
import json
import tempfile
import unittest
from email.message import EmailMessage
from hashlib import sha256
from pathlib import Path

spec = importlib.util.spec_from_file_location("g2_quote_fixture", Path(__file__).with_name("test_g2_sol_optout_postal.py"))
fixture = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixture)
g2 = fixture.g2
evidence = fixture.case.mod("evidence")
from verify.ctx import Ctx, Shared


class Lint(unittest.TestCase):
    def setUp(self):
        self.case = fixture.Lint()
        self.case.setUp()

    def test_polite_imperatives_are_additional_requests(self):
        raw = self.case.draft("Reply no and I will stop.")
        self.case.assert_valid(raw)
        for request in ("Kindly call me tomorrow.", "Kindly phone me tomorrow.",
                        "Kindly text me tomorrow.", "Kindly email me tomorrow.",
                        "Kindly contact me tomorrow.", "Please kindly call me tomorrow."):
            with self.subTest(request=request):
                msg = fixture.eml.parse_bytes(raw).msg
                msg.set_content(msg.get_content() + "\n" + request + "\n")
                self.assertIn("E03", {e.split()[0] for e in g2.lint(msg.as_bytes())[0]})
                self.assertEqual(len(g2.asks_of(request)), 1)
                self.assertEqual(len(g2.asks_of("Would this help, and " + request.lower())), 2)

    def test_conditional_negation_does_not_negate_the_optout_action(self):
        for footer in ("If this is not relevant, say so and I will stop.",
                       "If this isn't relevant, say so and I will stop.",
                       "If the timing is not right, reply STOP and I will stop.",
                       "If these notes are not useful, tell me and I will stop."):
            with self.subTest(footer=footer):
                self.case.assert_valid(self.case.draft(footer))
                self.assertEqual(g2.asks_of(footer), [])
                errors = g2.lint(self.case.draft(footer, ask=False))[0]
                self.assertIn("E03", {e.split()[0] for e in errors})

    def test_negated_optout_actions_remain_invalid_after_a_condition(self):
        for footer in ("If this is not relevant, do not reply STOP.",
                       "If this is not relevant, never, ever reply STOP.",
                       "If this is not relevant, do not, ever reply STOP.",
                       "If this is not relevant, reply STOP but I will not stop emailing you.",
                       "If you do not want to unsubscribe, reply STOP.",
                       "If you are not interested in unsubscribing, reply STOP.",
                       "If you cannot reply, say so and I will stop."):
            with self.subTest(footer=footer):
                errors = g2.lint(self.case.draft(footer))[0]
                self.assertIn("E05", {e.split()[0] for e in errors})


class SourceEvidence(unittest.TestCase):
    def part(self, quote, snapshot, *, drift=False, url="https://www.evensendesign.com/about"):
        with tempfile.TemporaryDirectory(prefix="g2-quotes-") as tmp:
            root = Path(tmp)
            folder = root / "07-outputs/selected/email"
            (folder / "evidence").mkdir(parents=True)
            page = folder / "evidence/page.txt"
            page.write_text(snapshot, encoding="utf-8")
            digest = sha256(page.read_bytes()).hexdigest()
            if drift:
                page.write_text(snapshot + " changed", encoding="utf-8")
            cold, rows = [], []
            for i in range(6):
                msg = EmailMessage()
                for key, value in {"X-ZS-Kind": "cold", "X-ZS-Draft-Id": f"source-{i}",
                                   "X-ZS-Source-Url": url, "X-ZS-Source-Quote": quote}.items():
                    msg[key] = value
                msg.set_content("Source evidence fixture.")
                path = folder / f"cold-{i}.eml"
                path.write_bytes(msg.as_bytes())
                cold.append(path)
                rows.append({"draft": f"source-{i}", "url": url, "snapshot": page.name,
                             "sha256": digest, "pass": True})
            (folder / "evidence-check.json").write_text(json.dumps({"pass": True, "drafts": rows}))
            (folder / "evidence/evidence-index.json").write_text(json.dumps({"pages": [
                {"url": url, "file": page.name, "sha256": digest}]}))
            pipeline = evidence.check(folder, cold)
            shared = Shared(root, "fixture", "selected")
            try:
                part = g2.source_evidence_part(Ctx(shared, "G2"), "07-outputs/selected/email", cold)
                return part, pipeline
            finally:
                shared.close()

    def test_equivalent_quote_marks_match_in_both_directions(self):
        for straight, curly in (("the studio's process", "the studio’s process"),
                                ("'bespoke interiors'", "‘bespoke interiors’"),
                                ('the "design process"', 'the “design process”')):
            for quote, snapshot in ((straight, curly), (curly, straight)):
                with self.subTest(quote=quote, snapshot=snapshot):
                    part, pipeline = self.part(quote, snapshot)
                    self.assertTrue(pipeline["pass"], pipeline)
                    self.assertTrue(part[1], part)

    def test_quote_normalization_preserves_content_hash_and_public_host_checks(self):
        for quote, snapshot, kwargs in (("the studio's process", "the agency’s process", {}),
                                         ("the studio's process", "the studio’s process", {"drift": True}),
                                         ("the studio's process", "the studio’s process", {"url": "https://source.invalid/about"}),
                                         ("", "the studio’s process", {})):
            with self.subTest(quote=quote, kwargs=kwargs):
                self.assertFalse(self.part(quote, snapshot, **kwargs)[0][1])


if __name__ == "__main__":
    unittest.main()

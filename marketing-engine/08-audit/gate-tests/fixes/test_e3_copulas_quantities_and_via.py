"""E3 price and canvas regressions using temporary shipped outputs."""
import importlib.util
import json
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location("e3_copula_fixture", Path(__file__).with_name("test_e3_sol_findings.py"))
fixture = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixture)
e3 = fixture.e3


class E3CopulaQuantityViaTests(unittest.TestCase):
    setUp = fixture.E3GateTests.setUp
    write = fixture.E3GateTests.write
    command = fixture.E3GateTests.command
    ocr_gate = fixture.E3GateTests.ocr_gate
    run_check = fixture.E3GateTests.run_check
    part = fixture.E3GateTests.part

    def test_tier_copulas_and_financial_verbs_still_detect_prices(self):
        for text in ("Pro is 29/month.", "Starter was twenty-nine a month.",
                     "Our Pro plan is 29/month.", "Enterprise tiers are 29 per user.",
                     "We charge two dollars.", "We charge two per month.", "We charge 29.",
                     "We pay two pounds.", "We paid two.", "It costs 29 thousand.",
                     "The fee is a flat twenty-nine."):
            with self.subTest(text=text):
                self.assertIsNotNone(e3.PRICE.search(text))

    def test_ambiguous_verbs_do_not_make_object_quantities_into_prices(self):
        for text in ("We charge two phones at once.", "We charge 2.5 phones at once.",
                     "We charge two\nphones at once.", "We pay two developers.",
                     "The outage costs two hours.", "Our plan is two per week."):
            with self.subTest(text=text):
                self.assertIsNone(e3.PRICE.search(text))

    def test_via_claims_keep_negation_and_positive_clause_controls(self):
        for text in ("This film was created via the canvas.", "Rendered via our canvas.",
                     "This film was not only created via the canvas.",
                     "It was not filmed, but created via the canvas."):
            with self.subTest(text=text):
                self.assertTrue(e3.canvas_claim(text))
        for text in ("This film was not created via the canvas.",
                     "This film wasn't created via the canvas.",
                     "This film was never created via the canvas.",
                     "This film was created not via the canvas.",
                     "This film was created never via the canvas.",
                     "This film was created not entirely via the canvas."):
            with self.subTest(text=text):
                self.assertFalse(e3.canvas_claim(text))

    def scan_all_sinks(self, text):
        self.write(f"{e3.O}/aeo/pages/answer/index.html", f"<p>{text}</p>")
        self.shown[str(self.root / e3.O / "product/film-16x9.mp4")] = text
        self.heard["product-0-0"] = text
        return self.run_check()[0]

    def test_tier_copula_requires_price_approval_in_aeo_frames_and_audio(self):
        for approved in (False, True):
            with self.subTest(approved=approved):
                self.brand["price_approved"] = approved
                parts = self.scan_all_sinks("Pro is 29/month.")
                for phrase in ("shipped text (film plans", "this check's own OCR", "own transcript"):
                    self.assertEqual(self.part(parts, phrase)["ok"], approved)
                self.assertTrue(self.part(parts, "planted lines:")["ok"])

    def test_charging_phones_is_clean_in_aeo_frames_and_audio(self):
        parts = self.scan_all_sinks("We charge two phones at once.")
        for phrase in ("shipped text (film plans", "this check's own OCR", "own transcript", "planted lines:"):
            self.assertTrue(self.part(parts, phrase)["ok"])

    def test_via_claims_in_aeo_frames_and_audio_require_bound_evidence(self):
        for sink in ("aeo", "frame", "audio"):
            with self.subTest(sink=sink):
                self.shown, self.heard = {}, {}
                self.write(f"{e3.O}/canvas-claims.json", "[]")
                text = "This film was created via the canvas."
                page = self.write(f"{e3.O}/aeo/pages/answer/index.html",
                                  f"<p>{text if sink == 'aeo' else 'A person decides.'}</p>")
                asset = self.write(f"{e3.O}/product/film-16x9.mp4", "film bytes")
                if sink == "frame":
                    self.shown[str(asset)] = text
                elif sink == "audio":
                    self.heard["product-0-0"] = text
                claim = page if sink == "aeo" else asset
                parts, _ = self.run_check()
                self.assertFalse(self.part(parts, "every shipped text that says")["ok"])
                proof = {"project_id": "project-one", "file": str(asset.relative_to(self.root)),
                         "sha256": self.ctx.sha(asset), "ok": True, "tool": "canvas.export"}
                receipt = self.write("receipt.json", json.dumps(proof))
                trace = self.write("trace.jsonl", json.dumps(proof))
                record = dict(project_id=proof["project_id"], file=str(claim.relative_to(self.root)),
                              asset=proof["file"], export_receipt=str(receipt), tool_trace=str(trace))
                for missing in ("project_id", "export_receipt", "tool_trace", None):
                    with self.subTest(missing=missing):
                        self.write(f"{e3.O}/canvas-claims.json", json.dumps([
                            {k: v for k, v in record.items() if k != missing}]))
                        parts, _ = self.run_check()
                        self.assertEqual(self.part(parts, "every shipped text that says")["ok"], missing is None)
                asset.write_text("changed film bytes")
                parts, _ = self.run_check()
                self.assertFalse(self.part(parts, "every shipped text that says")["ok"])

    def test_negated_via_claim_does_not_need_evidence(self):
        parts = self.scan_all_sinks("This film was not created via the canvas.")
        self.assertTrue(self.part(parts, "every shipped text that says")["ok"])
        self.assertTrue(self.part(parts, "planted lines:")["ok"])


if __name__ == "__main__":
    unittest.main()

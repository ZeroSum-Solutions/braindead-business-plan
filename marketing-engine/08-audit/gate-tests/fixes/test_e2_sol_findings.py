"""E2 regressions for raw verdict cardinality, rendered claims and negation."""
import copy
import hashlib
import json
import unittest
from unittest import mock

from test_e2_evidence import e2, TempCase
from product import claimcheck


class SolVerdicts(unittest.TestCase):
    def setUp(self):
        self.bundle = {"version": "v1", "claims": [{"id": "C05", "claim": "An owner approves.",
                                                   "lines": ["An owner approves."], "evidence": []}]}
        self.rows = [{"id": "C05", "verdict": "supported", "reason": "Owner approval is captured."},
                     {"id": "X99", "verdict": "unsupported", "reason": "Approval is required."}]
        self.doc = {"claims": [{"id": r["id"], "sol": {k: r[k] for k in ("verdict", "reason")}} for r in self.rows]}
        self.record(self.rows)

    def record(self, rows):
        raw = json.dumps(rows)
        self.doc["sol"] = {"output": raw, "output_sha256": hashlib.sha256(raw.encode()).hexdigest(),
                           "prompt_sha256": hashlib.sha256(claimcheck.sol_prompt(self.bundle).encode()).hexdigest()}
        self.logs = [{"event": "model_call", "status": "ok", "pipeline": "product", "models": ["gpt-6.1-sol"],
                      "data": {"backend": "codex", "prompt_sha256": self.doc["sol"]["prompt_sha256"],
                               "output_sha256": self.doc["sol"]["output_sha256"]}}]

    def problems(self):
        return e2.sol_verdicts(self.doc, self.bundle, self.logs)

    def test_one_authenticated_verdict_per_claim_and_control_passes(self):
        self.assertEqual(self.problems(), [])

    def test_duplicate_every_id_cannot_skip_summary_comparison(self):
        self.record(self.rows * 2)
        self.assertTrue(self.problems())

    def test_duplicate_one_id_fails(self):
        self.record(self.rows + self.rows[:1])
        self.assertTrue(self.problems())

    def test_missing_control_fails(self):
        self.record(self.rows[:1])
        self.assertTrue(self.problems())

    def test_empty_raw_verdicts_fail(self):
        self.record([])
        self.assertTrue(self.problems())

    def test_unasked_verdict_fails(self):
        self.record(self.rows + [{"id": "C99", "verdict": "supported"}])
        self.assertTrue(self.problems())

    def test_raw_rejection_cannot_be_replaced_by_passing_summary(self):
        raw = copy.deepcopy(self.rows)
        raw[0]["verdict"] = "unsupported"
        self.record(raw)
        self.assertTrue(self.problems())

    def test_reason_must_also_match_raw_output(self):
        self.doc["claims"][0]["sol"]["reason"] = "Invented evidence."
        self.assertTrue(self.problems())

    def test_rehashed_raw_output_without_matching_log_fails(self):
        logs = self.logs
        self.record(self.rows * 2)
        self.logs = logs
        self.assertTrue(self.problems())

    def test_prompt_only_log_cannot_authenticate_sol_output(self):
        self.logs[0]["data"].pop("output_sha256")
        self.assertTrue(self.problems())

    def test_non_sol_model_cannot_authenticate_sol_output(self):
        self.logs[0]["models"] = ["other-model"]
        self.assertTrue(self.problems())

    def test_duplicate_summary_rows_fail(self):
        self.doc["claims"].append(copy.deepcopy(self.doc["claims"][0]))
        self.assertTrue(self.problems())


class RenderedClaims(unittest.TestCase):
    def setUp(self):
        self.scene = {"id": "s01-hook", "kind": "hook", "headline": "A person *approves.*", "support": "A draft waits.",
                      "kicker": "Replies are encrypted end to end", "claims": ["C05"]}
        self.scenes = {"formats": {"16x9": {"scenes": [self.scene]}}}
        self.table = ("| C05 | Approval | proof | B01 | capture | yes |\n"
                      "| s01-hook | 16x9 | headline | A person approves. | C05 |\n"
                      "| s01-hook | 16x9 | support | A draft waits. | C05 |\n"
                      "| s01-hook | 16x9 | kicker | Replies are encrypted end to end | C05 |\n")
        self.bundle = {"version": "v1", "claims": [{"id": "C05", "lines": ["A person approves.", "A draft waits.",
                                                                               "Replies are encrypted end to end"]}]}

    def problems(self):
        return e2.claim_coverage(self.scenes, self.table, self.bundle)

    def test_every_rendered_field_in_table_and_judged_bundle_passes(self):
        self.assertEqual(self.problems(), [])

    def test_kicker_omitted_from_table_fails_even_when_regex_is_clean(self):
        self.assertFalse(e2.prohibited(self.scene["kicker"]))
        self.table = "\n".join(ln for ln in self.table.splitlines() if "| kicker |" not in ln)
        self.assertTrue(self.problems())

    def test_kicker_in_table_but_absent_from_judged_bundle_fails(self):
        self.bundle["claims"][0]["lines"].remove(self.scene["kicker"])
        self.assertTrue(self.problems())

    def test_changed_kicker_voids_old_judged_bundle(self):
        self.scene["kicker"] = "Replies are retained forever"
        self.table = self.table.replace("Replies are encrypted end to end", self.scene["kicker"])
        self.assertTrue(self.problems())

    def test_substring_elsewhere_in_claims_is_not_a_line_row(self):
        self.table = self.table.replace("| s01-hook | 16x9 | kicker |", "| s02-other | 9x16 | kicker |")
        self.assertTrue(self.problems())

    def test_wrong_claim_mapping_fails(self):
        self.table = self.table.replace("end to end | C05", "end to end | C06")
        self.assertTrue(self.problems())

    def test_duplicate_line_rows_fail(self):
        self.table += self.table.splitlines()[-1] + "\n"
        self.assertTrue(self.problems())

    def test_rendered_step_cannot_add_an_unjudged_feature_claim(self):
        self.scene["step"] = "Encrypted end to end"
        self.assertTrue(self.problems())


class AffirmativeClaims(unittest.TestCase):
    def test_explicit_shipped_negations_are_not_affirmative_claims(self):
        for text in ("This prototype is not in production.", "This is not generally available.",
                     "This prototype isn't available today.", "It has never launched.", "It is not yet out now."):
            with self.subTest(text=text):
                self.assertFalse(e2.prohibited(text))

    def test_factual_mentions_are_not_result_promises(self):
        for text in ("The screen shows a revenue column.", "The ranking column is empty.", "This draft tracks profits and ROI."):
            with self.subTest(text=text):
                self.assertFalse(e2.prohibited(text))

    def test_negated_result_promises_are_not_affirmative_claims(self):
        for text in ("This does not increase sales.", "We never promise more leads.", "We don't guarantee revenue."):
            with self.subTest(text=text):
                self.assertFalse(e2.prohibited(text))

    def test_local_negations_cannot_hide_other_affirmative_claims(self):
        for text in ("It is not in production, but available today.", "Not launched. Now live.",
                     "It isn't out now; triple your sales.", "This does not increase sales, but guarantees results.",
                     "Not only in production, available now.", "It is not not in production."):
            with self.subTest(text=text):
                self.assertTrue(e2.prohibited(text))

    def test_affirmative_result_promises_still_fail(self):
        for text in ("Your revenue will grow.", "Rank higher.", "Guaranteed profits.", "More bookings.",
                     "Revenue doubles.", "Revenue promise", "Top 3 on Google", "Generate revenue.",
                     "Our tool grows revenue.", "Boost profits.", "Improve ROI.", "Drive earnings.", "Rank on Google."):
            with self.subTest(text=text):
                self.assertTrue(e2.prohibited(text))


class SolGate(TempCase):
    def claim_part(self, *, duplicate=False, kicker=None):
        fixture = SolVerdicts()
        fixture.setUp()
        if duplicate:
            fixture.record(fixture.rows * 2)
        fixture.doc["jev"] = {"outputs": {}, "output_sha256": {}}
        for c in fixture.bundle["claims"] + [claimcheck.control(fixture.bundle)]:
            cid = c["id"]
            p = 0.1 if cid == "X99" else 0.9
            raw = json.dumps({"answers": {cid: {"noul": p}}})
            digest = hashlib.sha256(raw.encode()).hexdigest()
            fixture.doc["jev"]["outputs"][cid] = raw
            fixture.doc["jev"]["output_sha256"][cid] = digest
            next(r for r in fixture.doc["claims"] if r["id"] == cid)["jev_p_supported"] = p
            fixture.logs.append({"event": "model_call", "status": "ok", "pipeline": "product", "hosts": ["jev-mcp"],
                                 "models": ["jev-1.14.0"], "data": {"prompt_sha256": claimcheck.jev_prompt_sha(fixture.bundle, c),
                                                                 "output_sha256": digest}})
        scene = {"id": "s01-hook", "headline": "An owner approves.", "claims": ["C05"]}
        if kicker:
            scene["kicker"] = kicker
        scenes = {"formats": {"16x9": {"scenes": [scene]}}}
        table = ("| C05 | Approval | proof | B01 | capture | yes |\n"
                 "| s01-hook | 16x9 | headline | An owner approves. | C05 |\n")
        ctx = self.ctx
        ctx.json = lambda path, default=None: (fixture.doc if str(path).endswith("claimcheck.json") else
                                               scenes if str(path).endswith("scenes.json") else default)
        ctx.text = lambda path: table if str(path).endswith("claims.md") else ""
        ctx.jsonl = lambda path: fixture.logs
        with mock.patch.object(claimcheck, "validate", return_value=[]), \
             mock.patch.object(claimcheck, "bundle", return_value=fixture.bundle), \
             mock.patch("product.jevcheck.validate", return_value=[]), \
             mock.patch.object(e2, "timeline_text", return_value=iter([])), \
             mock.patch.object(ctx, "sh", return_value=mock.Mock(ok=True, out="Ran 100 tests", rc=0)), \
             mock.patch.object(ctx, "engine", return_value=mock.Mock(ok=True, out="OK:", rc=0)):
            result = e2.run(ctx)
        return next(p for p in result["parts"] if p["name"].startswith("Sol (GPT"))

    def test_run_accepts_the_complete_machine_claim_evidence(self):
        self.assertTrue(self.claim_part()["ok"])

    def test_run_does_not_delegate_away_the_raw_sol_cardinality_check(self):
        claim_part = self.claim_part(duplicate=True)
        self.assertFalse(claim_part["ok"])
        self.assertIn("raw Sol", claim_part["detail"])

    def test_run_rejects_unjudged_kicker_even_if_delegated_validator_passes(self):
        self.assertFalse(self.claim_part(kicker="Replies are encrypted end to end")["ok"])


if __name__ == "__main__":
    unittest.main()

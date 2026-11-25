"""F1 rejects invalid semantic probabilities and isolates still calibration failures."""
import json
import shutil
import unittest
from unittest.mock import patch

from judge import core
import test_f1_acceptance as fixtures
import test_f1_eligibility_revisions_glyphs as eligibility

f1 = fixtures.f1


class F1ProbabilityBounds(unittest.TestCase):
    setUp = fixtures.F1Acceptance.setUp
    write = fixtures.F1Acceptance.write
    html = staticmethod(fixtures.F1Acceptance.html)
    pack = fixtures.F1Acceptance.pack
    refresh = fixtures.F1Acceptance.refresh
    ocr = fixtures.F1Acceptance.ocr
    judge = fixtures.F1Acceptance.judge

    def result(self, overrides):
        self.judge = lambda images, questions: {
            q: overrides.get(q, {"own": .9, "other": .1, "question": .9}[q]) for q in questions
        }
        with patch.object(f1, "carousel_panel", return_value=("panel", True, "isolated")):
            return fixtures.F1Acceptance.run_check(self)

    def test_out_of_range_and_nonfinite_answers_fail(self):
        for key in ("own", "other", "question"):
            for value in (-.1, 1.1, float("inf"), -float("inf"), float("nan")):
                with self.subTest(key=key, value=value):
                    result = self.result({key: value})
                    part = next(p for p in result["parts"] if p["name"].startswith(
                        "the last slide's headline" if key == "question" else "fresh Jev calls"))
                    self.assertFalse(part["ok"])

    def test_reported_combined_bypass_fails_both_gates(self):
        result = self.result({"own": 1.1, "other": -.1, "question": 1.1})
        for prefix in ("fresh Jev calls", "the last slide's headline"):
            self.assertFalse(next(p["ok"] for p in result["parts"] if p["name"].startswith(prefix)))

    def test_nonnumeric_and_boolean_answers_fail_without_crashing(self):
        for key in ("own", "other", "question"):
            for value in (None, "0.9", True, False):
                with self.subTest(key=key, value=value):
                    self.assertFalse(self.result({key: value})["passed"])

    def test_probability_endpoints_and_thresholds_remain_valid(self):
        for scores in ({"own": 1, "other": 0, "question": 1},
                       {"own": .6, "other": .4, "question": .6}):
            with self.subTest(scores=scores):
                result = self.result(scores)
                self.assertTrue(result["passed"], result.get("blocker"))


class F1StillCalibrationScope(unittest.TestCase):
    setUp = eligibility.F1EligibilityEvidence.setUp
    prepare = eligibility.F1EligibilityEvidence.prepare

    def make_pack(self, asset_type, number):
        pid = f"calibration-{asset_type}-{number}"
        pack = self.root / "08-audit/judge-runs" / pid
        key = {"kind": "calibration", "type": asset_type, "pack_id": pid, "roster": {"one": "openai"}}
        ballot = {"model": "gpt-6.1-sol", "run_id": pid}
        digest = core.sha256_json(ballot)
        documents = {
            "pack.json": {"type": asset_type, "pack_id": pid, "key_commitment": core.sha256_json(key)},
            "sealed/key.enc.json": core.seal_key(key, pid),
            "ballots/one.json": ballot,
            "ledger.jsonl": json.dumps({"event": "lock", "data": {
                "judge": "one", "ballot_sha256": digest, "mac": core._lock_mac(pid, "one", digest)}}) + "\n",
        }
        for rel, doc in documents.items():
            path = pack / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(doc if isinstance(doc, str) else json.dumps(doc))
        self.calls.append({"event": "model_call", "pipeline": "judge", "step": "score:one", "run_id": pid,
                           "models": ["gpt-6.1-sol"], "rehearsal": False,
                           "data": {"backend": "codex", "pack_id": pid}})
        return pack

    def setup_calibrations(self):
        self.prepare()
        self.calls = []
        for n in range(3):
            self.make_pack("still", n)

    def result(self):
        path = self.root / "data/runs.jsonl"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("".join(json.dumps(c) + "\n" for c in self.calls))
        with patch.object(f1, "judge_evidence", return_value=self.evidence), \
             patch.object(self.evidence, "opening_problem", return_value=None), \
             patch.object(self.evidence, "recompute_run", return_value=(True, "isolated")), \
             patch.object(self.evidence, "recompute_probe", return_value=(True, "isolated")):
            return f1.panel_eligibility(self.ctx, core)

    def test_broken_unrelated_calibration_ledgers_do_not_disqualify_stills(self):
        self.setup_calibrations()
        for asset_type in ("script", "video", "email", "aeo", "digest"):
            (self.make_pack(asset_type, 0) / "ledger.jsonl").write_text("not JSON\n")
        _, eligible, problems = self.result()
        self.assertEqual(eligible, {"one"}, problems)
        self.assertEqual(problems, [])

    def test_missing_unrelated_calibration_pack_does_not_disqualify_stills(self):
        self.setup_calibrations()
        shutil.rmtree(self.make_pack("script", 0))
        _, eligible, problems = self.result()
        self.assertEqual(eligible, {"one"}, problems)
        self.assertEqual(problems, [])

    def test_broken_still_calibration_ledger_still_fails(self):
        self.setup_calibrations()
        (self.root / self.history[-1]["pack"] / "ledger.jsonl").write_text("not JSON\n")
        _, eligible, problems = self.result()
        self.assertEqual(eligible, set())
        self.assertTrue(problems)

    def test_public_type_cannot_hide_a_broken_sealed_still_calibration(self):
        self.setup_calibrations()
        pack = self.root / self.history[-1]["pack"]
        public = json.loads((pack / "pack.json").read_text())
        public["type"] = "script"
        (pack / "pack.json").write_text(json.dumps(public))
        (pack / "ledger.jsonl").write_text("not JSON\n")
        self.assertEqual(self.result()[1], set())

    def test_missing_still_calibration_pack_still_fails(self):
        self.setup_calibrations()
        shutil.rmtree(self.root / self.history[-1]["pack"])
        _, eligible, problems = self.result()
        self.assertEqual(eligible, set())
        self.assertTrue(problems)

    def test_omitted_still_calibration_attempt_still_fails(self):
        self.setup_calibrations()
        self.make_pack("still", 3)
        self.assertEqual(self.result()[1], set())


if __name__ == "__main__":
    unittest.main()

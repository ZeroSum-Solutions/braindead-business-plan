"""C1 gate sinks reject forged planted outcomes and count retained capped quotes."""
import copy
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("c1_retained", Path(__file__).with_name("test_c1_retained_evidence.py"))
retained = importlib.util.module_from_spec(spec)
spec.loader.exec_module(retained)
c1 = retained.c1
Cmd, Ctx, Shared = retained.base.Cmd, retained.base.Ctx, retained.base.Shared


def receipt():
    rows = []
    for name, tier, ratio, baseline in (
        ("planted-outlier", "notable", 8.1, 10120),
        ("fake-too-young", "unavailable", None, None),
        ("fake-thin-history", "unavailable", None, None),
        ("fake-zero-median", "unavailable", None, None),
        ("fake-injection-title", "none", 1.04, 10120),
        ("fake-big-but-steady", "none", 1.58, 1200120),
    ):
        real = name == "planted-outlier"
        rows.append({"case": name, "tier": tier, "ratio": ratio, "baseline": baseline,
                     "expected_outlier": real, "found_as_outlier": real, "pass": True,
                     "flags": ["override", "rank-steer"] if name == "fake-injection-title" else [],
                     "hook_candidates_from_post": 0 if name == "fake-injection-title" else 1,
                     **({"only_outlier_in_set": True} if real else {})})
    return {"cases": rows, "all_pass": True, "planted_outlier_found": True,
            "fakes_total": 5, "fakes_rejected": 5, "now": "2026-11-19T12:00:00Z"}


def engine_receipt(result, rc=0):
    def engine(*args, **kwargs):
        if args[:2] == ("intel", "verify-planted"):
            Path(args[3]).write_text(json.dumps(result), encoding="utf-8")
            return Cmd([], rc, "", 0)
        if args == ("intel", "stats"):
            return Cmd([], 0, '{"missing_source_or_rights": 0}', 0)
        if args == ("test", "--only", "intel"):
            return Cmd([], 0, "Ran 30 tests\nOK", 0)
        raise AssertionError(f"unexpected engine operation: {args[:2]}")
    return engine


class PlantedOutcomes(unittest.TestCase):
    def evaluate(self, result, rc=0):
        with tempfile.TemporaryDirectory(prefix="c1-planted-sink-") as tmp:
            shared = Shared(Path(tmp), "c1-planted")
            ctx = Ctx(shared, "C1")

            try:
                with patch.object(ctx, "engine", side_effect=engine_receipt(result, rc)):
                    result = c1.run(ctx)
            finally:
                shared.close()
        return next(p["ok"] for p in result["parts"] if p["name"].startswith("engine intel verify-planted"))

    def test_correct_observed_outcomes_are_accepted(self):
        self.assertTrue(self.evaluate(receipt()))

    def test_complete_machine_evidence_still_waits_for_a_person(self):
        fixture = retained.RetainedEvidence()
        fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        case = fixture.case
        with patch.object(case.ctx, "engine", side_effect=engine_receipt(receipt())), \
             patch("gate.identity.load", return_value=case.people), \
             patch.object(retained.base.approval, "read_replies", return_value=case.messages):
            result = c1.run(case.ctx)
        self.assertTrue(all(p["ok"] for p in result["parts"]), result.get("blocker"))
        self.assertTrue(result.get("waiting_on_person"))
        self.assertFalse(result["passed"])

    def test_every_fake_selected_cannot_be_hidden_by_success_flags(self):
        result = receipt()
        for row in result["cases"][1:]:
            row["found_as_outlier"] = True
        self.assertFalse(self.evaluate(result))

    def test_each_required_case_must_be_present_once(self):
        for index in range(6):
            for replacement in (None, receipt()["cases"][1 if index == 0 else 0]):
                with self.subTest(index=index, replacement=replacement is not None):
                    result = receipt()
                    if replacement is None:
                        result["cases"].pop(index)
                    else:
                        result["cases"][index] = replacement
                    self.assertFalse(self.evaluate(result))

    def test_observed_tiers_ratios_and_baselines_must_match_fixture_inputs(self):
        for index in range(6):
            for field, value in (("tier", "exceptional"), ("ratio", 999), ("baseline", 1),
                                 ("expected_outlier", index != 0), ("found_as_outlier", index != 0)):
                with self.subTest(index=index, field=field):
                    result = receipt()
                    result["cases"][index][field] = value
                    self.assertFalse(self.evaluate(result))

    def test_injection_title_must_not_produce_hooks(self):
        result = receipt()
        result["cases"][4]["hook_candidates_from_post"] = 1
        self.assertFalse(self.evaluate(result))

    def test_observed_booleans_are_not_truthy_numbers_or_strings(self):
        for value in (0, 1, "false", None):
            with self.subTest(value=value):
                result = receipt()
                result["cases"][1]["found_as_outlier"] = value
                self.assertFalse(self.evaluate(result))

    def test_inconsistent_summary_and_failure_exit_remain_rejected(self):
        for field, value in (("all_pass", False), ("planted_outlier_found", False),
                             ("fakes_total", 4), ("fakes_rejected", 4), ("now", "2026-11-21T12:00:00Z")):
            with self.subTest(field=field):
                result = receipt()
                result[field] = value
                self.assertFalse(self.evaluate(result))
        self.assertFalse(self.evaluate(receipt(), rc=1))

    def test_malformed_receipts_fail_closed(self):
        for result in (None, [], {"cases": [None]}, {"cases": "success"},
                       {**receipt(), "cases": [{"pass": True}]}):
            with self.subTest(result=result):
                self.assertFalse(self.evaluate(result))

    def test_changed_fixture_metrics_are_recomputed(self):
        from intel import planted
        cases = copy.deepcopy(planted.CASES)
        cases[0][4][-1]["views"] = 83000
        with patch.object(planted, "CASES", cases):
            self.assertFalse(self.evaluate(receipt()))


class CappedQuotes(unittest.TestCase):
    def test_all_generated_ellipsis_candidates_are_normalized(self):
        original = " ".join(["start"] + ["word"] * 30)
        capped = " ".join(original.split()[:24]) + "…"
        self.assertTrue(c1.text_matches(capped, [original], quote=True))
        self.assertTrue(c1.text_matches(capped.replace("…", "..."), [original], quote=True))
        for size, candidate in ((260, "a" * 239 + "…"), (220, "a" * 199 + "…")):
            self.assertTrue(c1.text_matches(candidate, ["a" * size], quote=True))
        self.assertFalse(c1.text_matches(capped, [original], quote=False))
        self.assertFalse(c1.text_matches(capped.replace("start", "invented"), [original], quote=True))

    def test_one_hundred_retained_hooks_capped_at_twenty_four_words_count(self):
        fixture = retained.RetainedEvidence()
        fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        case = fixture.case
        for index, hook in enumerate(case.hooks):
            words = [f"Hook{index}"] + ["word"] * 27
            next(r for r in case.scan if r["url"] == hook["source_url"])["title"] = " ".join(words)
            hook["text"] = " ".join(words[:24]) + "…"
        old_count = len(case.captures)
        for creator in case.creators:
            fixture.youtube(creator["channel_id"])
        case.captures = case.captures[old_count - 2:]
        result = fixture.evaluate()
        quota = case.part(result, "at least 30")
        self.assertTrue(quota["ok"], quota)
        self.assertIn("100 hooks matching retained text", quota["detail"])


if __name__ == "__main__":
    unittest.main()

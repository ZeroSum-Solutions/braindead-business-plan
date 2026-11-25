"""E4 probe, live policy and Jev regressions; temporary stores and no remote calls."""
import hashlib
import importlib.util
import json
import shlex
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("e4_binding_fixture", Path(__file__).with_name("test_e4_probe_and_spend_binding.py"))
binding = importlib.util.module_from_spec(spec)
spec.loader.exec_module(binding)
e4 = binding.e4
from gate import spend
from _lib.budget import Decision


class ProbePolicyProbabilities(unittest.TestCase):
    def setUp(self):
        self.f = binding.ProbeAndSpendBinding()
        self.addCleanup(self.f.doCleanups)
        self.f.setUp()
        self.f.row["created_at"] = "2026-11-19T10:02:00Z"
        self.f.save_row()
        self.budget = {"caps": {"monthly_metered_usd": 10, "higgsfield_needs_owner_request": True},
                       "vendors": {"higgsfield": {"units": ["credits"], "recurring": False}}}
        self.save_budget()
        people = {"people": [{"id": "devin"}], "gate_approvers": {"spend": {"default": ["devin"]}},
                  "bots": {}, "carriers": {}}
        dest = self.f.root / "05-brand/people.json"
        dest.parent.mkdir()
        dest.write_text(json.dumps(people))

    def save_budget(self):
        dest = self.f.root / "02-stack/budget.json"
        dest.parent.mkdir(exist_ok=True)
        dest.write_text(json.dumps(self.budget))

    def record(self):
        argv = shlex.split(self.f.command)
        argv[argv.index("--prompt") + 1] = "<prompt>"
        return {"schema": "higgsfield-cost-probe-v1", "started_at": "2026-11-21T10:00:00Z",
                "finished_at": "2026-11-21T10:00:01Z", "argv": argv,
                "prompt_sha256": hashlib.sha256(self.f.prompt.encode()).hexdigest(),
                "output": "10 credits", "stderr": "", "returncode": 0}

    def probes(self, record, ledger=None):
        self.f.row["created_at"] = "2026-11-21T10:02:00Z"
        self.f.probe(json.dumps(record), json.dumps(record if ledger is None else ledger))

    def test_shared_digest_receipt_passes_both_cost_parts(self):
        self.probes(self.record())
        self.assertTrue(self.f.part("`higgsfield generate cost`"))
        self.assertTrue(self.f.part("the ledger row holds"))

    def test_receipt_rejects_wrong_digest_status_and_time(self):
        mutations = ({"prompt_sha256": "0" * 64}, {"returncode": 1}, {"returncode": False},
                     {"stderr": "Error: failed"}, {"output": "Error: expected 10 credits"},
                     {"output": "10 credits\nError: failed"}, {"finished_at": "2026-11-21T10:01:01Z"},
                     {"started_at": "2026-11-21T10:00:02Z"}, {"started_at": "2026-11-21T10:00:00"},
                     {"argv": ["higgsfield", "generate", "create", "fixture-model"]})
        for mutation in mutations:
            with self.subTest(fields=list(mutation)):
                self.probes({**self.record(), **mutation})
                self.assertFalse(self.f.part("`higgsfield generate cost`"))
        self.probes(self.record(), {**self.record(), "prompt_sha256": "0" * 64})
        self.assertTrue(self.f.part("`higgsfield generate cost`"))
        self.assertFalse(self.f.part("the ledger row holds"))

    def test_digest_receipt_still_binds_every_generation_setting(self):
        params = {"duration": 2, "resolution": "180p", "aspect_ratio": "16:9", "mode": "std", "generate_audio": False}
        job_path = self.f.broll / "job.json"
        job = json.loads(job_path.read_text())
        job["params"].update(params)
        self.f.write("job.json", job)
        record = self.record()
        for key, value in params.items():
            record["argv"] += ["--" + key.replace("_", "-"), str(value).lower()]
        self.probes(record)
        self.assertTrue(self.f.part("`higgsfield generate cost`"))
        self.assertTrue(self.f.part("the ledger row holds"))
        for key in params:
            with self.subTest(parameter=key):
                changed = {**record, "argv": list(record["argv"])}
                flag = changed["argv"].index("--" + key.replace("_", "-"))
                changed["argv"][flag + 1] = "different"
                self.probes(changed)
                self.assertFalse(self.f.part("`higgsfield generate cost`"))
                self.probes(record, changed)
                self.assertFalse(self.f.part("the ledger row holds"))

    def test_ledger_preserves_output_instead_of_replacing_it_with_same_amount(self):
        self.probes(self.record(), {**self.record(), "output": "10.0 credits"})
        self.assertTrue(self.f.part("`higgsfield generate cost`"))
        self.assertFalse(self.f.part("the ledger row holds"))

    def test_placeholder_without_bound_digest_still_fails(self):
        record = self.record()
        record.pop("prompt_sha256")
        self.probes(record)
        self.assertFalse(self.f.part("`higgsfield generate cost`"))
        self.f.probe(f"2026-11-21T10:00:00Z\n$ {self.f.command.replace(shlex.quote(self.f.prompt), '<prompt>')}\n10 credits\n")
        self.assertFalse(self.f.part("`higgsfield generate cost`"))

    def test_old_rows_do_not_mask_disabled_missing_or_capped_live_policy(self):
        for caps in ({"higgsfield_needs_owner_request": False}, {},
                     {"higgsfield_needs_owner_request": True, "higgsfield_weekly_credits": 300},
                     {"higgsfield_needs_owner_request": True, "higgsfield_package_credits": 150}):
            with self.subTest(caps=caps):
                self.budget["caps"] = {"monthly_metered_usd": 10, **caps}
                self.save_budget()
                self.assertFalse(self.f.part("no Higgsfield credit cap"))
        (self.f.root / "02-stack/budget.json").unlink()
        self.assertFalse(self.f.part("no Higgsfield credit cap"))

    def test_current_gate_refuses_in_temporary_store_and_keeps_inputs_unchanged(self):
        before = {str(p): p.read_bytes() for p in self.f.root.rglob("*") if p.is_file()}
        with patch.object(spend, "gate", wraps=spend.gate) as gate:
            self.assertTrue(self.f.part("no Higgsfield credit cap"))
        self.assertTrue(gate.called, "the live gate must be exercised")
        for call in gate.call_args_list:
            store = call.args[0]
            self.assertNotEqual(store.root, self.f.root)
            self.assertFalse(store.root.exists(), "scratch store must be removed")
            self.assertTrue(call.kwargs["execute"])
        self.assertEqual(before, {str(p): p.read_bytes() for p in self.f.root.rglob("*") if p.is_file()})

    def test_bypassed_budget_approval_cannot_certify_saved_flag(self):
        with patch.object(spend.budget_mod, "check", return_value=Decision(True, [], 0, 0, 0)):
            self.assertFalse(self.f.part("no Higgsfield credit cap"))

    def test_unrelated_gate_refusal_is_not_approval_enforcement(self):
        self.budget["vendors"] = {}
        self.save_budget()
        self.assertFalse(self.f.part("no Higgsfield credit cap"))

    def frame_part(self, answer):
        def extract(argv, **kwargs):
            Path(argv[-1]).write_bytes(b"local frame fixture")
            return SimpleNamespace(ok=True)
        with patch.object(e4.checklib, "probe", return_value={"format": {"duration": 2}}), \
                patch.object(self.f.ctx, "sh", side_effect=extract), \
                patch.object(e4.checklib, "jev_noul", return_value=answer):
            return self.f.part("a fresh Jev call")

    def test_jev_requires_valid_probabilities_before_safety_thresholds(self):
        self.assertTrue(self.frame_part({"person": 0, "ui": .2}))
        for bad in (-.01, float("-inf"), float("inf"), float("nan"), 1.01, None, False, "0"):
            for key in ("person", "ui"):
                with self.subTest(value=repr(bad), key=key):
                    answer = {"person": .01, "ui": .01, key: bad}
                    self.assertFalse(self.frame_part(answer))
        for answer in ({"person": .01}, {}, None, [], {"person": .01, "ui": .21}):
            with self.subTest(answer=answer):
                self.assertFalse(self.frame_part(answer))


if __name__ == "__main__":
    unittest.main()

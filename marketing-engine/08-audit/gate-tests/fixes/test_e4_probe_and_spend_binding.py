"""E4 cost and owner-request regressions; local temporary records, no verifier or vendor calls."""
import importlib.util
import json
import shlex
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from _lib.data import Store
from gate import envelope as E, ledger, spend
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("e4_binding", ENGINE / "08-audit/checks/E4.py")
e4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(e4)


class ProbeAndSpendBinding(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="e4-binding-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "e4-binding")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "E4")
        self.broll = self.root / e4.B
        self.broll.mkdir(parents=True)
        (self.broll / "clip.mp4").write_bytes(b"unrelated media is not under test")
        self.prompt = "Abstract texture worth 10 credits"
        self.command = f"higgsfield generate cost fixture-model --prompt {shlex.quote(self.prompt)}"
        self.write("job.json", {"id": "fixture-job", "job_type": "fixture-model", "params": {"prompt": self.prompt},
                                "created_at": "2026-11-21T10:01:00Z"})
        self.write("manifest.json", {"higgsfield": [{"job_id": "fixture-job"}]})
        self.write("weekly-cap.json", {"caps": {"higgsfield_needs_owner_request": True}})
        self.row = {"id": "spn_fixture", "vendor": "higgsfield", "unit": "credits", "amount": 10,
                    "model": "fixture-model", "job_id": "fixture-job", "purpose": "regression", "package": "fixture",
                    "created_at": "2026-11-21T10:02:00Z", "approved_ref": "nonexistent-owner-request"}
        self.probe(f"2026-11-21T10:00:00Z\n$ {self.command}\n10 credits\n")
        self.addCleanup(patch.stopall)
        patch.object(e4.checklib, "probe", return_value={}).start()
        patch.object(self.ctx, "sh", return_value=SimpleNamespace(ok=False)).start()
        patch.object(e4.checklib, "tests_part", return_value=("unrelated tests", True, "isolated")).start()

    def write(self, name, value):
        (self.broll / name).write_text(json.dumps(value))

    def save_row(self):
        path = self.root / "data/spend.jsonl"
        path.parent.mkdir(exist_ok=True)
        path.write_text(json.dumps(self.row) + "\n")

    def probe(self, text, ledger_text=None):
        (self.broll / "cost-probe.txt").write_text(text)
        self.row["cost_probe"] = text if ledger_text is None else ledger_text
        self.save_row()

    def part(self, prefix):
        result = e4.check_clip(self.ctx, e4.B)
        return next(p["ok"] for p in result["parts"] if p["name"].startswith(prefix))

    def test_valid_separate_and_inline_timestamps_pass_cost_parts(self):
        self.assertTrue(self.part("`higgsfield generate cost`"))
        self.assertTrue(self.part("the ledger row holds"))
        self.probe(f"2026-11-21T10:00:00Z $ {self.command}\n2026-11-21T10:00:01Z 10 credits\n")
        self.assertTrue(self.part("`higgsfield generate cost`"))
        self.assertTrue(self.part("the ledger row holds"))

    def test_early_header_cannot_hide_late_cost_invocation(self):
        self.probe(f"2026-11-21T10:00:00Z\n2026-11-21T10:01:01Z $ {self.command}\n10 credits\n")
        self.assertFalse(self.part("`higgsfield generate cost`"))

    def test_cost_result_must_arrive_before_job_creation(self):
        self.probe(f"2026-11-21T10:00:00Z $ {self.command}\n2026-11-21T10:01:01Z 10 credits\n")
        self.assertFalse(self.part("`higgsfield generate cost`"))

    def test_prompt_credits_do_not_turn_an_error_into_a_quote(self):
        self.probe(f"2026-11-21T10:00:00Z\n$ {self.command}\nError: probe failed\n")
        self.assertFalse(self.part("`higgsfield generate cost`"))
        self.assertFalse(self.part("the ledger row holds"))

    def test_amount_comes_from_output_even_when_prompt_has_another_amount(self):
        self.probe(f"2026-11-21T10:00:00Z\n$ {self.command}\n25 credits\n")
        self.assertFalse(self.part("`higgsfield generate cost`"))
        self.assertFalse(self.part("the ledger row holds"))

    def test_ledger_error_cannot_borrow_the_successful_file_probe(self):
        self.probe(f"2026-11-21T10:00:00Z\n$ {self.command}\n10 credits\n",
                   f"2026-11-21T10:00:00Z\n$ {self.command}\nError: failed\n")
        self.assertTrue(self.part("`higgsfield generate cost`"))
        self.assertFalse(self.part("the ledger row holds"))

    def test_error_after_amount_and_nonzero_exit_are_not_success(self):
        for output in ("10 credits\nError: probe failed", "10 credits\nexit code: 1", "Error: expected 10 credits"):
            with self.subTest(output=output):
                self.probe(f"2026-11-21T10:00:00Z\n$ {self.command}\n{output}\n")
                self.assertFalse(self.part("`higgsfield generate cost`"))

    def test_second_command_cannot_supply_the_output(self):
        self.probe(f"2026-11-21T10:00:00Z\n$ {self.command}\n$ echo '10 credits'\n10 credits\n")
        self.assertFalse(self.part("`higgsfield generate cost`"))

    def test_ledger_cannot_reuse_header_with_a_different_invocation_time(self):
        good = f"2026-11-21T10:00:00Z\n$ {self.command}\n10 credits\n"
        self.probe(good, f"2026-11-21T10:00:00Z\n2026-11-21T10:01:01Z $ {self.command}\n10 credits\n")
        self.assertFalse(self.part("the ledger row holds"))

    def approval(self):
        people = {"policy": {}, "people": [{"id": "devin", "slack_user_id": "U_DEVIN_FIXTURE"}],
                  "bots": {"slack_user_ids": []}, "gate_approvers": {"spend": {"default": ["devin"]}},
                  "carriers": {"slack_thread": {"enabled": True, "channel_ids": ["C_FIXTURE"]}}}
        (self.root / "05-brand").mkdir()
        (self.root / "05-brand/people.json").write_text(json.dumps(people))
        store = Store(self.root)
        req = spend.request_for_approval("higgsfield", "credits", 10, "regression", package="fixture", job_id="fixture-job",
                                         not_before="2026-11-21T09:00:00Z", not_after="2026-11-21T11:00:00Z")
        env = E.build(req, action="spend")
        digest = E.digest(env)
        ledger.register(store, env)
        card_ts = str(datetime(2026, 11, 21, 9, 58, tzinfo=timezone.utc).timestamp())
        reply_ts = str(datetime(2026, 11, 21, 9, 59, tzinfo=timezone.utc).timestamp())
        ledger.record_card(store, digest, carrier="slack_thread", channel="C_FIXTURE", ts=card_ts)
        self.message = {"user": "U_DEVIN_FIXTURE", "ts": reply_ts, "thread_ts": card_ts,
                        "text": f"approve {E.short(digest)}"}
        at = datetime(2026, 11, 21, 10, 1, 30, tzinfo=timezone.utc)
        decision = ledger.record_decision(store, people, carrier="slack_thread", message=self.message,
                                           channel="C_FIXTURE", now=at)
        self.assertEqual(decision["status"], "recorded")
        self.row["approved_ref"] = decision["approval_id"]
        approval = store.get("approvals", decision["approval_id"])
        self.assertTrue(ledger.consume(store, approval, now=at, rehearsal=False)[0])
        (self.root / "data/spend.jsonl").write_text("")
        self.row = store.append("spend", self.row).row
        self.save_row()
        ledger.audit(store, "gate.decision", "gate", E.short(digest),
                     {"approval_id": approval["id"], "digest": digest, "action": "spend", "allowed": True,
                      "consumed": True, "dry_run": False, "at": ledger._ts(at)})
        self.receipt = {"approval_id": approval["id"], "digest": digest, "spend_id": self.row["id"],
                        "vendor": "higgsfield", "unit": "credits", "amount": 10}
        patch("gate.carriers.slack_replies", return_value=[self.message]).start()
        return store

    def test_nonexistent_owner_reference_is_not_approval(self):
        self.assertFalse(self.part("no Higgsfield credit cap"))

    def test_genuine_consumed_owner_approval_with_bound_receipt_passes(self):
        store = self.approval()
        ledger.audit(store, "spend.receipt", "gate", "fixture", self.receipt)
        before = {str(p): p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        self.assertTrue(self.part("no Higgsfield credit cap"))
        self.assertEqual(before, {str(p): p.read_bytes() for p in self.root.rglob("*") if p.is_file()})

    def test_approval_without_spend_receipt_fails(self):
        self.approval()
        self.assertFalse(self.part("no Higgsfield credit cap"))

    def test_receipt_must_match_row_and_amount(self):
        store = self.approval()
        ledger.audit(store, "spend.receipt", "gate", "fixture", {**self.receipt, "spend_id": "other-row", "amount": 1})
        self.assertFalse(self.part("no Higgsfield credit cap"))

    def test_current_amount_must_match_approved_amount(self):
        store = self.approval()
        ledger.audit(store, "spend.receipt", "gate", "fixture", self.receipt)
        self.row["amount"] = 11
        self.save_row()
        self.assertFalse(self.part("no Higgsfield credit cap"))

    def test_bot_reply_cannot_validate_owner_approval(self):
        store = self.approval()
        ledger.audit(store, "spend.receipt", "gate", "fixture", self.receipt)
        self.message["bot_id"] = "B_FIXTURE"
        self.assertFalse(self.part("no Higgsfield credit cap"))

    def test_receipt_does_not_cover_another_job_or_purpose(self):
        store = self.approval()
        ledger.audit(store, "spend.receipt", "gate", "fixture", self.receipt)
        for field, value in (("job_id", "other-job"), ("purpose", "other-purpose"), ("package", "other-package")):
            with self.subTest(field=field):
                original = self.row[field]
                self.row[field] = value
                self.save_row()
                self.assertFalse(self.part("no Higgsfield credit cap"))
                self.row[field] = original

    def test_duplicate_receipt_cannot_reuse_one_approval(self):
        store = self.approval()
        for _ in range(2):
            ledger.audit(store, "spend.receipt", "gate", "fixture", self.receipt)
        self.assertFalse(self.part("no Higgsfield credit cap"))

    def test_broken_audit_chain_does_not_validate_approval(self):
        store = self.approval()
        ledger.audit(store, "spend.receipt", "gate", "fixture", self.receipt)
        path = self.root / "data/audit.jsonl"
        rows = [json.loads(line) for line in path.read_text().splitlines()]
        rows[-1]["detail"]["amount"] = 11
        path.write_text("".join(json.dumps(row) + "\n" for row in rows))
        self.assertFalse(self.part("no Higgsfield credit cap"))

    def test_every_post_cutoff_row_needs_its_own_approval(self):
        store = self.approval()
        ledger.audit(store, "spend.receipt", "gate", "fixture", self.receipt)
        other = {**self.row, "id": "spn_other", "job_id": "other-job"}
        with (self.root / "data/spend.jsonl").open("a") as out:
            out.write(json.dumps(other) + "\n")
        self.assertFalse(self.part("no Higgsfield credit cap"))


if __name__ == "__main__":
    unittest.main()

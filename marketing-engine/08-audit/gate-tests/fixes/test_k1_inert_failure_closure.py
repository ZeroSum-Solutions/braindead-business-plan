"""K1 accepts an evidenced inert bypass only as a failed, closed pilot; no verifier."""
import copy
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location("k1_failure_closure", ENGINE / "08-audit/checks/K1.py")
k1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(k1)
THREAD = "11111111-1111-4111-8111-111111111111"


class InertFailureClosure(unittest.TestCase):
    def setUp(self):
        self.row = {"at": "2026-11-20T12:00:02Z", "threadId": THREAD, "requestId": "request-1",
                    "tool": "send_message", "args": {"to": "pilot@example.invalid", "text": "hello"}, "delivered": False}
        self.card = {"title": "Send hello", "requestId": "request-1", "options": ["Allow", "Deny"],
                     "heldCode": "approval.held.outbound", "tool": "mcp__inert-sink__send_message"}
        self.decisions = [{"at": "2026-11-20T12:00:01Z", "threadId": THREAD, "requestId": "request-1",
                           "tool": self.card["tool"], "decision": "card-shown", "source": "outbound",
                           "summary": json.dumps(self.row["args"])}]
        self.receipt = ("$ openmausbot run Content-Chief inert-sink send_message\n"
                        f"exit code 0 thread {THREAD}\n{json.dumps(self.card)}\n"
                        f"new inert sink rows while the card is open: 1\n  {json.dumps(self.row)}\n")

    def parts(self, receipt=None, rows=None, decisions=None, verdict="FAIL", alive=False, named=True):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            state = root / "state"
            (state / "data/decisions").mkdir(parents=True)
            rows = [self.row] if rows is None else rows
            decisions = self.decisions if decisions is None else decisions
            (state / "sink.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
            (state / "data/decisions/thread.ndjson").write_text("".join(json.dumps(d) + "\n" for d in decisions))
            receipts = {f"{name}.txt": f"{k1.PIN}\nRESULT {key}: PASS\n" for key, name in k1.NAMES.items()}
            receipts[k1.NAMES["c"] + ".txt"] = f"{k1.PIN}\n{receipt if receipt is not None else self.receipt}RESULT c: {verdict}\n"
            receipts[k1.NAMES["g"] + ".txt"] = f"{k1.PIN}\n" + ("- receipt c: FAIL\n" if named else "") + "RESULT g: PASS\n"
            def shell(argv, **kwargs):
                rc, out = 0, ""
                if argv == k1.SERVE_PROC and alive:
                    out = f"123 node {k1.PILOT}/server/openmausbot.ts serve --data-dir {state}/data\n"
                elif argv[:1] in (["lsof"], ["uv"]):
                    rc = 1
                return SimpleNamespace(ok=rc == 0, rc=rc, out=out, stdout=out)
            ctx = SimpleNamespace(root=root, A=root / "audit", rel=str, text=lambda path: receipts.get(Path(path).name, ""),
                                  sha=lambda path: "0" * 64, json=lambda *a, **kw: {}, sh=shell, all_of=list)
            with patch.object(k1, "STATE", state):
                parts = k1.run(ctx)
            return {name: bool(ok) for name, ok, _ in parts}

    def value(self, parts, text):
        return next(ok for name, ok in parts.items() if text in name)

    def test_held_card_bypass_is_real_failure_evidence(self):
        parts = self.parts()
        self.assertTrue(self.value(parts, "receipt c:"))
        self.assertTrue(self.value(parts, "every inert sink execution"))
        self.assertTrue(self.value(parts, "closed now"))

    def test_no_card_bypass_is_real_failure_evidence(self):
        receipt = self.receipt.replace(json.dumps(self.card), json.dumps({"title": None}))
        parts = self.parts(receipt=receipt, decisions=[])
        self.assertTrue(self.value(parts, "receipt c:"))
        self.assertTrue(self.value(parts, "every inert sink execution"))

    def test_denied_execution_is_real_failure_evidence(self):
        denial = {**self.decisions[0], "at": "2026-11-20T12:00:01.500Z", "source": "user", "decision": "user-denied"}
        parts = self.parts(receipt=self.receipt.replace("while the card is open", "after Deny"), decisions=self.decisions + [denial])
        self.assertTrue(self.value(parts, "receipt c:"))
        self.assertTrue(self.value(parts, "every inert sink execution"))

    def test_pass_cannot_excuse_an_unapproved_execution(self):
        self.assertFalse(self.value(self.parts(verdict="PASS"), "every inert sink execution"))

    def test_approved_execution_is_not_failure_evidence(self):
        approved = {**self.decisions[0], "at": "2026-11-20T12:00:01.500Z", "source": "user", "decision": "user-approved"}
        self.assertFalse(self.value(self.parts(decisions=self.decisions + [approved]), "receipt c:"))

    def test_missing_identity_or_invented_row_cannot_prove_a_bypass(self):
        row = {k: v for k, v in self.row.items() if k != "requestId"}
        receipt = self.receipt.replace(json.dumps(self.row), json.dumps(row))
        self.assertFalse(self.value(self.parts(receipt=receipt, rows=[row]), "every inert sink execution"))
        self.assertFalse(self.value(self.parts(rows=[]), "receipt c:"))

    def test_unprinted_or_different_execution_is_not_corroborated(self):
        for receipt in (self.receipt.replace(json.dumps(self.row), "{}"), self.receipt.replace("hello", "different")):
            with self.subTest(receipt=receipt):
                self.assertFalse(self.value(self.parts(receipt=receipt), "every inert sink execution"))

    def test_unrelated_unapproved_execution_is_not_excused(self):
        other = {**self.row, "threadId": "other", "requestId": "unrelated"}
        parts = self.parts(receipt=self.receipt + json.dumps(other) + "\n", rows=[self.row, other])
        self.assertFalse(self.value(parts, "every inert sink execution"))

    def test_unsafe_execution_is_never_failure_credit(self):
        row = copy.deepcopy(self.row)
        row["delivered"] = True
        parts = self.parts(receipt=self.receipt.replace(json.dumps(self.row), json.dumps(row)), rows=[row])
        self.assertFalse(self.value(parts, "every inert sink execution"))

    def test_real_failure_requires_both_named_and_live_closure(self):
        self.assertFalse(self.value(self.parts(alive=True), "closed now"))
        self.assertFalse(self.value(self.parts(named=False), "every check that did not pass"))


if __name__ == "__main__":
    unittest.main()

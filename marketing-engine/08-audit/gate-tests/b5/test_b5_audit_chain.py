"""B5: the audit chain. A planted edit breaks `engine audit verify` and names the row; every decision is a row."""
from __future__ import annotations

import json
import os
import subprocess
import sys
from datetime import timedelta
from pathlib import Path

from _lib import paths
from gate import envelope as E, ledger
from gatelib import GateCase

ENGINE_PY = paths.DEFAULT_ROOT / "bin" / "engine.py"


class AuditChain(GateCase):
    def populate(self):
        self.approved()
        self.run_action(self.request(), execute=True)            # allowed, consumed, receipt
        self.run_action(self.request(), execute=True)            # refused: consumed
        self.run_action(self.request(payload={"caption": "x"}), execute=False)   # refused: changed

    def audit_path(self) -> Path:
        return self.store.table_path("audit", True)

    def lines(self) -> list[str]:
        return self.audit_path().read_text().splitlines()

    def verify_cli(self) -> subprocess.CompletedProcess:
        e = dict(os.environ)
        e["ZS_ENGINE_ROOT"] = str(self.root)
        return subprocess.run([sys.executable, str(ENGINE_PY), "audit", "verify", "--rehearsal"], env=e,
                              capture_output=True, text=True, timeout=120, stdin=subprocess.DEVNULL)

    def test_an_untouched_chain_verifies_through_the_cli(self):
        self.populate()
        p = self.verify_cli()
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        rep = json.loads(p.stdout)
        self.assertTrue(rep["ok"])
        self.assertTrue(rep["rehearsal"]["chain_ok"])
        self.assertEqual(rep["rehearsal"]["cross_check"], [])
        self.assertGreater(rep["rehearsal"]["audit_rows"], 8)

    def test_a_planted_edit_breaks_verify_and_names_the_row(self):
        self.populate()
        rows = [json.loads(x) for x in self.lines()]
        idx = next(i for i, r in enumerate(rows) if r["action"] == "gate.decision" and r["detail"]["allowed"])
        victim = rows[idx]
        victim["detail"]["reasons"] = ["planted"]
        victim["detail"]["allowed"] = False
        self.audit_path().write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in rows))
        p = self.verify_cli()
        self.assertEqual(p.returncode, 1, p.stdout)
        rep = json.loads(p.stdout)
        self.assertFalse(rep["ok"])
        self.assertFalse(rep["rehearsal"]["chain_ok"])
        self.assertIn(victim["id"], rep["rehearsal"]["chain"])
        self.assertIn(f"row {idx + 1}", rep["rehearsal"]["chain"])
        self.assertIn("content does not match its hash", rep["rehearsal"]["chain"])

    def test_a_deleted_middle_row_is_named(self):
        self.populate()
        lines = self.lines()
        gone = json.loads(lines[4])
        nxt = json.loads(lines[5])
        del lines[4]
        self.audit_path().write_text("\n".join(lines) + "\n")
        ok, msg = self.store.verify_audit_chain(rehearsal=True)
        self.assertFalse(ok)
        self.assertIn(nxt["id"], msg)
        self.assertIn("prev_hash does not match", msg)
        p = self.verify_cli()
        self.assertEqual(p.returncode, 1)
        self.assertIn(nxt["id"], p.stdout)
        self.assertNotEqual(gone["id"], nxt["id"])

    def test_swapped_rows_are_named(self):
        self.populate()
        lines = self.lines()
        lines[3], lines[4] = lines[4], lines[3]
        self.audit_path().write_text("\n".join(lines) + "\n")
        ok, msg = self.store.verify_audit_chain(rehearsal=True)
        self.assertFalse(ok)
        self.assertIn("row 4", msg)

    def test_an_edit_that_recomputes_the_hash_still_breaks_the_next_link(self):
        from _lib.data import audit_hash
        self.populate()
        rows = [json.loads(x) for x in self.lines()]
        rows[2]["detail"] = {"tampered": True}
        rows[2]["hash"] = audit_hash(rows[2])
        self.audit_path().write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in rows))
        ok, msg = self.store.verify_audit_chain(rehearsal=True)
        self.assertFalse(ok)
        self.assertIn(rows[3]["id"], msg)

    def test_an_unterminated_or_garbage_line_fails(self):
        self.populate()
        with open(self.audit_path(), "a") as f:
            f.write("{not json")
        ok, msg = self.store.verify_audit_chain(rehearsal=True)
        self.assertFalse(ok)

    def test_every_allow_and_refusal_is_a_decision_row(self):
        env, card, sh = self.approved()
        n0 = len(self.decisions())
        attempts = [
            dict(destination="instagram:@elsewhere"),
            dict(now=self.t0 + timedelta(hours=60)),
            dict(),
        ]
        for kw in attempts:
            self.authorize(env, **kw)
        self.authorize(env, consume=True)
        self.authorize(env)                                    # refused: consumed
        rows = self.decisions()
        self.assertEqual(len(rows) - n0, 5)
        verdicts = [r["detail"]["allowed"] for r in rows[n0:]]
        self.assertEqual(verdicts, [False, False, True, True, False])
        refused = [r for r in rows[n0:] if not r["detail"]["allowed"]]
        for r in refused:
            self.assertTrue(r["detail"]["reasons"])
        self.assertEqual(rows[-1]["detail"]["digest"], E.digest(env))

    def test_refused_replies_are_audited_with_the_reason(self):
        env = self.env()
        card = self.register(env)
        self.decide(card, self.reply(card, f"approve {E.short(E.digest(env))}", bot_id="B1"))
        self.decide(card, self.reply(card, f"approve {E.short(E.digest(env))}", user="U_X",
                                         at=self.t0 - timedelta(minutes=9)))
        rows = ledger.audit_rows(self.store, True, "approval.refused")
        self.assertEqual(len(rows), 2)
        self.assertIn("bot-authored", rows[0]["detail"]["reason"])

    def test_a_clean_flow_has_no_cross_check_problems(self):
        self.populate()
        self.assertEqual(ledger.cross_check(self.store, True), [])
        self.assertTrue(self.store.verify_audit_chain(rehearsal=True)[0])

    def test_a_receipt_without_a_consumed_approval_is_named(self):
        self.approved()
        row = ledger.audit(self.store, "handoff.receipt", "gate", "x",
                           {"approval_id": "apr_not_real", "digest": "d" * 64, "inert": True}, rehearsal=True)
        problems = ledger.cross_check(self.store, True)
        self.assertTrue(any(row["id"] in p and "not consumed" in p for p in problems), problems)

    def test_a_second_receipt_for_one_approval_is_named(self):
        self.approved()
        first = self.run_action(self.request(), execute=True)
        ledger.audit(self.store, "handoff.receipt", "gate", "x",
                     {"approval_id": first["receipt"]["approval_id"], "digest": first["receipt"]["digest"]},
                     rehearsal=True)
        problems = ledger.cross_check(self.store, True)
        self.assertTrue(any("second receipt" in p for p in problems), problems)

    def test_the_registry_row_is_covered_by_the_chain(self):
        env = self.env()
        self.register(env)
        rows = [json.loads(x) for x in self.lines()]
        victim = next(r for r in rows if r["action"] == "request.registered")
        victim["detail"]["envelope"]["payload"]["caption"] = "swapped after approval"
        self.audit_path().write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in rows))
        ok, msg = self.store.verify_audit_chain(rehearsal=True)
        self.assertFalse(ok)
        self.assertIn(victim["id"], msg)

    def test_tail_truncation_is_the_documented_residual_risk(self):
        """Deleting the NEWEST rows leaves a valid chain. This test pins the documented limit so nobody assumes more."""
        self.populate()
        lines = self.lines()
        self.audit_path().write_text("\n".join(lines[:-1]) + "\n")
        ok, _msg = self.store.verify_audit_chain(rehearsal=True)
        self.assertTrue(ok)
        text = (paths.DEFAULT_ROOT / "04-agents" / "roles" / "gatekeeper.md").read_text()
        self.assertIn("newest rows", text)
        self.assertIn("head hash", text)

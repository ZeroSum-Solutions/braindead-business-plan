"""B4: concurrent handoffs on one approval give at most one receipt."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from gate import ledger, sinks
from gatelib import GateCase

WORKER = Path(__file__).with_name("_worker.py")
CALLERS = 8


class ConcurrentUse(GateCase):
    def race(self, req: dict, action: str, n: int = CALLERS) -> list[dict]:
        rf = self.root / "request.json"
        rf.write_text(json.dumps(req))
        go = self.root / "go"
        procs = [subprocess.Popen([sys.executable, str(WORKER), str(self.root), str(rf), str(go), action],
                                  stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, stdin=subprocess.DEVNULL)
                 for _ in range(n)]
        go.write_text("go")
        out = []
        for p in procs:
            so, se = p.communicate(timeout=120)
            self.assertEqual(p.returncode, 0, se)
            out.append(json.loads(so.strip().splitlines()[-1]))
        return out

    def test_eight_concurrent_handoffs_give_exactly_one_receipt(self):
        self.approved()
        results = self.race(self.request(), "handoff")
        self.assertEqual(sum(r["allowed"] for r in results), 1, results)
        self.assertEqual(sum(r["receipt"] for r in results), 1, results)
        self.assertEqual(self.writes("handoff"), 1)
        self.assertEqual(len(ledger.audit_rows(self.store, True, "handoff.receipt")), 1)
        self.assertEqual(len(ledger.audit_rows(self.store, True, "approval.consumed")), 1)
        losers = [r for r in results if not r["allowed"]]
        self.assertEqual(len(losers), CALLERS - 1)
        for r in losers:
            self.assertIn("consumed", " ".join(r["reasons"]))

    def test_the_audit_chain_and_cross_check_hold_after_the_race(self):
        self.approved()
        self.race(self.request(), "handoff")
        ok, msg = self.store.verify_audit_chain(rehearsal=True)
        self.assertTrue(ok, msg)
        self.assertEqual(ledger.cross_check(self.store, True), [])

    def test_two_approvals_allow_at_most_two_receipts(self):
        env, card, sh = self.approved()
        from datetime import timedelta
        from gatelib import ALEX
        self.decide(card, self.reply(card, f"approve {sh}", user=ALEX, at=self.t0 - timedelta(minutes=3)))
        results = self.race(self.request(), "handoff")
        self.assertEqual(sum(r["receipt"] for r in results), 2, results)
        self.assertEqual(self.writes("handoff"), 2)

    def test_concurrent_sends_give_exactly_one_receipt(self):
        req = self.send_request()
        self.approved(req, "send")
        results = self.race(req, "send")
        self.assertEqual(sum(r["receipt"] for r in results), 1, results)
        self.assertEqual(self.writes("send"), 1)

    def test_a_replayed_receipt_key_does_not_add_a_second_sink_write(self):
        self.approved()
        first = self.run_action(self.request(), execute=True)
        self.assertTrue(first["receipt"])
        replay = self.race(self.request(), "handoff", n=3)
        self.assertEqual(sum(r["receipt"] for r in replay), 0)
        self.assertEqual(sinks.count(self.store, "handoff", rehearsal=True), 1)

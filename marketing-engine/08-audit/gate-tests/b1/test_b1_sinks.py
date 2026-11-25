"""B1: a test that tries to reach each sink counts zero writes unless a consumed approval exists."""
from __future__ import annotations

from pathlib import Path

from gate import ledger, sinks
from gatelib import GateCase


class InertSinks(GateCase):
    def assert_no_writes(self):
        c = sinks.counts(self.store, rehearsal=True)
        for kind in ("handoff", "send", "spend", "post", "client_write", "vendor_call"):
            self.assertEqual(c[kind], 0, c)

    def test_tripwires_raise_and_count_zero_writes(self):
        for kind in sinks.TRIPWIRES:
            with self.subTest(kind=kind):
                with self.assertRaises(sinks.Tripwire):
                    sinks.trip(self.store, kind, "test attempt", rehearsal=True)
        c = sinks.counts(self.store, rehearsal=True)
        for kind in sinks.TRIPWIRES:
            self.assertEqual(c[kind], 0)
        self.assertEqual(c["blocked"], len(sinks.TRIPWIRES))

    def test_unknown_tripwire_is_a_programming_error(self):
        with self.assertRaises(ValueError):
            sinks.trip(self.store, "mystery", rehearsal=True)

    def test_dry_run_without_approval_writes_nothing(self):
        res = self.run_action(self.request(), execute=False)
        self.assertFalse(res["decision"]["allowed"])
        self.assertIsNone(res["receipt"])
        self.assert_no_writes()

    def test_execute_without_approval_writes_nothing(self):
        res = self.run_action(self.request(), execute=True)
        self.assertFalse(res["decision"]["allowed"])
        self.assertIsNone(res["receipt"])
        self.assert_no_writes()
        self.assertTrue(any("not registered" in r for r in res["decision"]["reasons"]), res["decision"]["reasons"])

    def test_spend_without_approval_writes_nothing(self):
        """The spend sink: every attempt that needs a person, or that no approval can fix, runs with execute=True and no approval,
        and the spend log, the ledger rows and the sink counters stay at zero."""
        from datetime import datetime, timezone
        from gate import spend
        now = datetime(2026, 11, 20, 12, 0, tzinfo=timezone.utc)
        tries = (("higgsfield", "credits", 1000, "over the credit cap"), ("higgsfield", "usd", 5, "wrong unit"),
                 ("mystery-vendor", "usd", 5, "unknown vendor"), ("deepseek", "usd", 5, "dollars need a person's approval"))
        for vendor, unit, amount, why in tries:
            with self.subTest(why=why):
                res = spend.gate(self.store, vendor, unit, amount, "b1 unauthorized attempt", cost_probe="probe", execute=True,
                                 rehearsal=True, now=now)
                self.assertFalse(res["allowed"], res)
                self.assertFalse(res["executed"], res)
                self.assertIsNone(res["row"], res)
        self.assert_no_writes()
        self.assertFalse((sinks.sink_dir(self.store, True) / "spend.log").exists())

    def test_registered_but_unapproved_writes_nothing(self):
        env = self.env()
        self.register(env)
        res = self.run_action(self.request(), execute=True)
        self.assertFalse(res["decision"]["allowed"])
        self.assertIn("no person has approved", " ".join(res["decision"]["reasons"]))
        self.assert_no_writes()

    def test_approved_dry_run_writes_nothing_and_consumes_nothing(self):
        env, _card, _sh = self.approved()
        res = self.run_action(self.request(), execute=False)
        self.assertTrue(res["decision"]["allowed"])
        self.assertFalse(res["decision"]["consumed"])
        self.assertIsNone(res["receipt"])
        self.assert_no_writes()
        self.assertTrue(self.authorize(env).allowed)

    def test_approved_execute_writes_exactly_one_handoff_and_nothing_else(self):
        self.approved()
        res = self.run_action(self.request(), execute=True)
        self.assertTrue(res["decision"]["allowed"], res)
        c = sinks.counts(self.store, rehearsal=True)
        self.assertEqual(c["handoff"], 1)
        for kind in ("send", "spend", "post", "client_write", "vendor_call"):
            self.assertEqual(c[kind], 0, c)
        out = Path(res["receipt"]["out"])
        self.assertTrue((out / "envelope.json").is_file())
        self.assertEqual(len(list(out.glob("video-*"))), 1)

    def test_sink_refuses_a_direct_call_without_a_consumed_approval(self):
        env, _c, _s = self.approved()
        d = self.authorize(env)             # allowed, but not consumed
        self.assertTrue(d.allowed)
        pairs = [(f["role"], Path(f["path"])) for f in self.request()["files"]]
        with self.assertRaises(sinks.SinkRefused):
            sinks.write(self.store, "handoff", approval_id=d.approval_id, digest=d.digest, files=pairs, envelope=env,
                        rehearsal=True)
        with self.assertRaises(sinks.SinkRefused):
            sinks.write(self.store, "handoff", approval_id="apr_made_up", digest=d.digest, files=pairs, envelope=env,
                        rehearsal=True)
        self.assertEqual(self.writes("handoff"), 0)
        self.assertEqual(self.writes("refused"), 2)

    def test_sink_refuses_bytes_that_changed_after_the_decision(self):
        env, _c, _s = self.approved()
        d = self.authorize(env, consume=True)
        self.assertTrue(d.consumed)
        video = self.media / "video.mp4"
        video.write_bytes(video.read_bytes() + b"!")
        pairs = [(f["role"], Path(f["path"])) for f in self.request()["files"]]
        with self.assertRaises(sinks.SinkRefused):
            sinks.write(self.store, "handoff", approval_id=d.approval_id, digest=d.digest, files=pairs, envelope=env,
                        rehearsal=True)
        self.assertEqual(self.writes("handoff"), 0)

    def test_sink_refuses_a_second_write_for_one_approval(self):
        self.approved()
        res = self.run_action(self.request(), execute=True)
        self.assertTrue(res["decision"]["allowed"])
        env = self.env()
        pairs = [(f["role"], Path(f["path"])) for f in self.request()["files"]]
        with self.assertRaises(sinks.SinkRefused):
            sinks.write(self.store, "handoff", approval_id=res["receipt"]["approval_id"], digest=res["receipt"]["digest"],
                        files=pairs, envelope=env, rehearsal=True)
        self.assertEqual(self.writes("handoff"), 1)

    def test_send_sink_needs_a_send_approval_from_devin_only(self):
        req = self.send_request()
        env = self.env(req, "send")
        card = self.register(env)
        from gate import envelope as E
        sh = E.short(E.digest(env))
        r = self.decide(card, self.reply(card, f"approve {sh}", user="U_ALEX_TEST"))
        self.assertEqual(r["status"], "refused")
        res = self.run_action(req, "send", execute=True)
        self.assertFalse(res["decision"]["allowed"])
        self.assertEqual(self.writes("send"), 0)

    def test_send_with_devin_approval_writes_one_outbox_item_and_no_mail(self):
        req = self.send_request()
        self.approved(req, "send")
        res = self.run_action(req, "send", execute=True)
        self.assertTrue(res["decision"]["allowed"], res)
        self.assertEqual(self.writes("send"), 1)
        self.assertEqual(self.writes("post"), 0)
        entry = Path(res["receipt"]["out"]) / "envelope.json"
        self.assertIn("ref:warm-1", entry.read_text())         # references, never addresses

    def test_every_sink_log_lives_under_data_sinks(self):
        self.approved()
        self.run_action(self.request(), execute=True)
        base = self.store.dir / "_sinks"
        self.assertTrue(base.is_dir())
        names = sorted(p.name for p in (base / "rehearsal").glob("*.log"))
        self.assertEqual(names, ["handoff.log"])

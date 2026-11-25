"""Regression tests for the Sol review of P02 (08-audit/reviews/P02-fixes.md). One class per finding."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
from datetime import timedelta
from pathlib import Path
from unittest import mock

from _lib import paths
from gate import carriers, cli as gate_cli, core, envelope as E, ledger, scan as SC, sinks, spend as S
from gatelib import CHANNEL, DEVIN, GateCase, iso


class LiveCase(GateCase):
    """A LIVE (not rehearsal) store in a throwaway root. Slack is a function the test supplies."""

    def live_approved(self, req=None, action="handoff"):
        env = self.env(req, action)
        card = self.register(env, rehearsal=False)
        sh = E.short(E.digest(env))
        msg = self.reply(card, f"approve {sh}")
        r = self.decide(card, msg, rehearsal=False)
        self.assertEqual(r["status"], "recorded", r)
        root = {"ts": card, "user": "U0CFWUFG90X", "bot_id": "B0CGG1BHL9J", "text": "card"}
        return env, card, sh, msg, root

    def authorize_live(self, env, thread, **kw):
        side = thread if callable(thread) else (lambda c, t: thread)
        with mock.patch.object(carriers, "slack_replies", side_effect=side):
            return core.authorize(self.store, env, destination=env["destination"], now=self.t0, rehearsal=False,
                                  consume=kw.pop("consume", True), **kw)


def rewrite_rows(store, table, rehearsal, fn):
    path = store.table_path(table, rehearsal)
    rows = [json.loads(x) for x in path.read_text().splitlines() if x.strip()]
    fn(rows)
    path.write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in rows))


class F01_RejectionCannotBecomeApproval(GateCase):
    def test_edited_rejection_is_refused_and_named(self):
        env = self.env()
        card = self.register(env)
        sh = E.short(E.digest(env))
        self.assertEqual(self.decide(card, self.reply(card, f"reject {sh}"))["status"], "recorded")

        def edit(rows):
            self.assertEqual(rows[0]["decision"], "reject")
            rows[0].update(decision="approve", status="active", expires_at=ledger._ts(self.t0 + timedelta(hours=40)))
        rewrite_rows(self.store, "approvals", True, edit)
        d = self.authorize(env, consume=True)
        self.assertFalse(d.allowed)
        self.assertFalse(d.consumed)
        self.assertIn("recorded as a 'reject'", " ".join(d.reasons))
        self.assertTrue(any("decision 'approve' differs" in p for p in ledger.cross_check(self.store, True)))

    def test_a_row_with_no_expiry_is_refused(self):
        env, _c, _s = self.approved()
        rewrite_rows(self.store, "approvals", True, lambda rows: rows[0].pop("expires_at"))
        d = self.authorize(env, consume=True)
        self.assertFalse(d.allowed)
        self.assertIn("no expiry", " ".join(d.reasons))

    def test_live_reply_text_must_still_read_approve_for_this_digest(self):
        env = self.env()
        sh = E.short(E.digest(env))
        card = self.register(env)
        msg = self.reply(card, f"reject {sh}")
        ev = {"channel": CHANNEL, "thread_ts": card, "ts": msg["ts"], "user": DEVIN,
              "text_sha256": hashlib.sha256(msg["text"].encode()).hexdigest(),
              "expect": {"verb": "approve", "short": sh}}
        ok, why = carriers.verify_slack_evidence(self.load_people(), ev, reader=lambda c, t: [msg])
        self.assertFalse(ok)
        self.assertIn("does not read 'approve", why)


class F02_LiveConsumeAlwaysVerifies(LiveCase):
    def test_injected_verifier_and_people_are_ignored_on_the_live_store(self):
        env, card, sh, msg, root = self.live_approved()

        def thread(c, t):
            raise RuntimeError("slack is down")
        d = self.authorize_live(env, thread, verifier=lambda p, e: (True, "fake"), people={"people": []})
        self.assertFalse(d.allowed)
        self.assertFalse(d.consumed)
        self.assertIn("live carrier check", " ".join(d.reasons))

    def test_consume_with_no_require_live_flag_still_asks_slack(self):
        env, card, sh, msg, root = self.live_approved()
        calls = []

        def thread(c, t):
            calls.append(t)
            return [root, dict(msg)]
        d = self.authorize_live(env, thread, require_live=False)
        self.assertTrue(d.allowed and d.consumed, d.reasons)
        self.assertEqual(len(calls), 1)

    def test_rehearsal_may_still_inject(self):
        env, _c, _s = self.approved()
        d = self.authorize(env, require_live=True, verifier=lambda p, e: (True, "ok"))
        self.assertTrue(d.allowed)


class F03_ExecutionVerifiesTheStores(GateCase):
    def test_extended_expiry_blocks_execution(self):
        self.approved()
        rewrite_rows(self.store, "approvals", True,
                     lambda rows: rows[0].update(expires_at=ledger._ts(self.t0 + timedelta(days=300))))
        res = self.run_action(self.request(), execute=True)
        self.assertFalse(res["decision"]["allowed"])
        self.assertIn("inconsistent records", " ".join(res["decision"]["reasons"]))
        self.assertEqual(self.writes("handoff"), 0)
        self.assertEqual(len(ledger.audit_rows(self.store, True, "approval.consumed")), 0)

    def test_a_broken_audit_chain_blocks_execution(self):
        self.approved()
        path = self.store.table_path("audit", True)
        lines = path.read_text().splitlines()
        row = json.loads(lines[0])
        row["detail"]["tampered"] = True
        lines[0] = json.dumps(row, sort_keys=True)
        path.write_text("\n".join(lines) + "\n")
        res = self.run_action(self.request(), execute=True)
        self.assertFalse(res["decision"]["allowed"])
        self.assertIn("audit chain is broken", " ".join(res["decision"]["reasons"]))
        self.assertEqual(self.writes("handoff"), 0)

    def test_clean_stores_still_execute(self):
        self.approved()
        res = self.run_action(self.request(), execute=True)
        self.assertTrue(res["decision"]["allowed"], res)
        self.assertEqual(self.writes("handoff"), 1)


class F04_LaterRevokeStopsExecution(LiveCase):
    def test_a_later_human_revoke_in_the_thread_refuses_before_consume(self):
        env, card, sh, msg, root = self.live_approved()
        revoke = self.reply(card, f"revoke {sh}", at=self.t0 - timedelta(minutes=5))
        d = self.authorize_live(env, [root, dict(msg), revoke])
        self.assertFalse(d.allowed)
        self.assertFalse(d.consumed)
        self.assertIn("later revoke", " ".join(d.reasons))
        self.assertEqual(len(ledger.audit_rows(self.store, False, "approval.consumed")), 0)

    def test_a_later_reject_also_refuses(self):
        env, card, sh, msg, root = self.live_approved()
        rej = self.reply(card, f"reject {sh}", at=self.t0 - timedelta(minutes=5))
        d = self.authorize_live(env, [root, dict(msg), rej])
        self.assertFalse(d.allowed)

    def test_a_bot_authored_revoke_text_does_not_block(self):
        env, card, sh, msg, root = self.live_approved()
        noise = self.reply(card, f"revoke {sh}", at=self.t0 - timedelta(minutes=5), bot_id="B1")
        d = self.authorize_live(env, [root, dict(msg), noise])
        self.assertTrue(d.allowed, d.reasons)

    def test_a_revoke_for_another_digest_does_not_block(self):
        env, card, sh, msg, root = self.live_approved()
        other = self.reply(card, "revoke " + ("0" * 12), at=self.t0 - timedelta(minutes=5))
        d = self.authorize_live(env, [root, dict(msg), other])
        self.assertTrue(d.allowed, d.reasons)

    def test_an_unchanged_thread_passes(self):
        env, card, sh, msg, root = self.live_approved()
        d = self.authorize_live(env, [root, dict(msg)])
        self.assertTrue(d.allowed and d.consumed, d.reasons)


class F05_SinkBindsToTheApproval(GateCase):
    def consumed(self):
        env, _c, _s = self.approved()
        d = self.authorize(env, consume=True)
        self.assertTrue(d.consumed)
        return env, d, [(f["role"], Path(f["path"])) for f in self.request()["files"]]

    def test_there_is_no_way_to_skip_the_approval_check(self):
        env, d, pairs = self.consumed()
        with self.assertRaises(TypeError):
            sinks.write(self.store, "handoff", approval_id=d.approval_id, digest=d.digest, files=pairs, envelope=env,
                        rehearsal=True, require_approval=False)
        with self.assertRaises(sinks.SinkRefused):
            sinks.write(self.store, "handoff", approval_id="apr_made_up", digest="0" * 64, files=pairs, envelope=env,
                        rehearsal=True)

    def test_a_substituted_envelope_is_refused(self):
        env, d, pairs = self.consumed()
        other = json.loads(json.dumps(env))
        other["payload"]["caption"] = "something else entirely"
        with self.assertRaises(sinks.SinkRefused) as cm:
            sinks.write(self.store, "handoff", approval_id=d.approval_id, digest=d.digest, files=pairs, envelope=other,
                        rehearsal=True)
        self.assertIn("does not hash", str(cm.exception))
        self.assertEqual(self.writes("handoff"), 0)

    def test_a_handoff_approval_cannot_release_a_send(self):
        env, d, pairs = self.consumed()
        with self.assertRaises(sinks.SinkRefused):
            sinks.write(self.store, "send", approval_id=d.approval_id, digest=d.digest, files=pairs, envelope=env,
                        rehearsal=True)
        self.assertEqual(self.writes("send"), 0)

    def test_a_send_envelope_under_a_handoff_approval_is_refused(self):
        env, d, pairs = self.consumed()
        send_env = self.env(self.send_request(), "send")
        with self.assertRaises(sinks.SinkRefused):
            sinks.write(self.store, "handoff", approval_id=d.approval_id, digest=E.digest(send_env),
                        files=pairs, envelope=send_env, rehearsal=True)
        self.assertEqual(self.writes("handoff"), 0)

    def test_the_right_call_writes_once(self):
        env, d, pairs = self.consumed()
        entry = sinks.write(self.store, "handoff", approval_id=d.approval_id, digest=d.digest, files=pairs,
                            envelope=env, rehearsal=True)
        self.assertTrue(Path(entry["out"], "envelope.json").is_file())
        self.assertEqual(self.writes("handoff"), 1)


CRED_NAMES = ["GMAIL_REFRESH_TOKEN", "SHOPIFY_ADMIN_TOKEN", "TWITTER_BEARER_TOKEN", "YOUTUBE_REFRESH_TOKEN"]


class F06_RunnerEnvironment(GateCase):
    def test_clean_env_strips_every_listed_credential_and_this_test_never_skips(self):
        rep = SC.runner_env(SC.load_rules(), {})
        self.assertEqual(rep["survive_clean_env"], [])

    def test_scan_of_the_real_engine_is_ok_including_the_runner_check(self):
        rep = SC.scan(paths.DEFAULT_ROOT)
        self.assertTrue(rep["ok"], rep["runner_env"])
        self.assertTrue(rep["complete"])


class F07_ChildProcessesGetACleanEnvironment(GateCase):
    BAD = ["ANTHROPIC_API_KEY", "OPENAI_API_KEY", "HTTPS_PROXY", "ZS_MEMORY_TOKEN_CLAUDE", "FAL_KEY", "SLACK_BOT_TOKEN"]

    def parent(self):
        bad = {n: "x" for n in CRED_NAMES + self.BAD}
        return mock.patch.dict(os.environ, bad)

    def test_child_env_is_an_allow_list(self):
        with self.parent():
            env = carriers.child_env()
        for name in CRED_NAMES + self.BAD:
            self.assertNotIn(name, env)
        self.assertIn("PATH", env)

    def capture(self, fn):
        seen = {}

        def fake_run(cmd, **kw):
            seen["env"] = kw.get("env")
            return subprocess.CompletedProcess(cmd, 0, stdout='{"ok": true, "messages": []}\nposted ts=1.2\n', stderr="")
        with self.parent(), mock.patch("subprocess.run", fake_run):
            try:
                fn()
            except Exception:
                pass
        return seen.get("env")

    def assert_clean(self, env):
        self.assertIsNotNone(env, "the child was started without an explicit environment")
        for name in CRED_NAMES + self.BAD:
            self.assertNotIn(name, env)

    def test_slack_helper_gets_the_clean_env(self):
        self.assert_clean(self.capture(lambda: carriers.slack_replies("C1", "1.1")))

    def test_card_poster_gets_the_clean_env(self):
        self.assert_clean(self.capture(lambda: gate_cli._post_card(self.store, self.env(), "a" * 64)))

    def test_carrier_probe_poster_gets_the_clean_env(self):
        from gate import carrier_probe
        self.assert_clean(self.capture(lambda: carrier_probe._zs_slack("inbox", "x")))


class F08_SpendCliWorksLive(LiveCase):
    def setUp(self):
        super().setUp()
        req = S.request_for_approval("deepseek", "usd", 2.0, "bulk caption drafts",
                                     not_before=iso(self.t0 - timedelta(hours=1)), not_after=iso(self.t0 + timedelta(days=3)))
        self.env_ = E.build(req, action="spend")
        self.card = self.register(self.env_, rehearsal=False)
        self.sh = E.short(E.digest(self.env_))
        self.msg = self.reply(self.card, f"approve {self.sh}")
        self.assertEqual(self.decide(self.card, self.msg, rehearsal=False)["status"], "recorded")
        self.root = {"ts": self.card, "user": "U0CFWUFG90X", "bot_id": "B0CGG1BHL9J", "text": "card"}

    def run_cli(self, thread):
        a = argparse.Namespace(vendor="deepseek", unit="usd", amount=2.0, purpose="bulk caption drafts", package=None,
                               job_id=None, model=None, ticket=None, run_id=None, cost_probe=None, execute=True,
                               rehearsal=False)
        with mock.patch.object(gate_cli, "_store", return_value=self.store), \
                mock.patch.object(carriers, "slack_replies", side_effect=thread), \
                mock.patch("builtins.print"):
            return gate_cli.spend_cmd(a)

    def test_a_valid_devin_approval_passes_through_the_cli_with_the_live_check(self):
        rc = self.run_cli(lambda c, t: [self.root, dict(self.msg)])
        self.assertEqual(rc, 0)
        self.assertEqual(len(self.store.current("spend", rehearsal=False)), 1)
        self.assertEqual(sinks.count(self.store, "spend", rehearsal=False), 1)

    def test_the_cli_refuses_when_slack_cannot_be_read(self):
        def boom(c, t):
            raise RuntimeError("down")
        rc = self.run_cli(boom)
        self.assertEqual(rc, 1)
        self.assertEqual(self.store.current("spend", rehearsal=False), [])
        self.assertEqual(sinks.count(self.store, "spend", rehearsal=False), 0)


class W01_ReplayedRevokeAndRejectAreInert(GateCase):
    def test_an_old_revoke_cannot_revoke_a_newer_approval(self):
        env = self.env()
        card = self.register(env)
        sh = E.short(E.digest(env))
        a1 = self.reply(card, f"approve {sh}", at=self.t0 - timedelta(minutes=20))
        rv = self.reply(card, f"revoke {sh}", at=self.t0 - timedelta(minutes=15))
        a2 = self.reply(card, f"approve {sh}", at=self.t0 - timedelta(minutes=10))
        for m in (a1, rv, a2):
            self.assertEqual(self.decide(card, m)["status"], "recorded")
        self.assertTrue(self.authorize(env).allowed)
        r = self.decide(card, rv)
        self.assertEqual(r["status"], "recorded")
        self.assertTrue(r.get("replayed"))
        self.assertTrue(self.authorize(env).allowed, "the newer approval must survive a replay")
        self.assertEqual(ledger.cross_check(self.store, True), [])

    def test_an_old_reject_cannot_void_a_newer_approval(self):
        env = self.env()
        card = self.register(env)
        sh = E.short(E.digest(env))
        rj = self.reply(card, f"reject {sh}", at=self.t0 - timedelta(minutes=20))
        a2 = self.reply(card, f"approve {sh}", at=self.t0 - timedelta(minutes=10))
        self.assertEqual(self.decide(card, rj)["status"], "recorded")
        self.assertEqual(self.decide(card, a2)["status"], "recorded")
        self.assertTrue(self.authorize(env).allowed)
        self.assertTrue(self.decide(card, rj).get("replayed"))
        self.assertTrue(self.authorize(env).allowed)

    def test_an_approve_older_than_a_recorded_revoke_is_refused(self):
        env = self.env()
        card = self.register(env)
        sh = E.short(E.digest(env))
        self.assertEqual(self.decide(card, self.reply(card, f"approve {sh}", at=self.t0 - timedelta(minutes=20)))["status"], "recorded")
        self.assertEqual(self.decide(card, self.reply(card, f"revoke {sh}", at=self.t0 - timedelta(minutes=15)))["status"], "recorded")
        late = self.decide(card, self.reply(card, f"approve {sh}", at=self.t0 - timedelta(minutes=17)))
        self.assertEqual(late["status"], "refused")
        self.assertFalse(self.authorize(env).allowed)


class W02_SpendRetry(GateCase):
    def spend(self, *a, **kw):
        kw.setdefault("rehearsal", True)
        kw.setdefault("now", self.t0)
        return S.gate(self.store, *a, **kw)

    def test_a_retry_of_a_job_writes_nothing_new(self):
        first = self.spend("higgsfield", "credits", 40, "cover", package="P02", job_id="job1", cost_probe="c", execute=True)
        self.assertTrue(first["executed"])
        again = self.spend("higgsfield", "credits", 40, "cover", package="P02", job_id="job1", cost_probe="c", execute=True)
        self.assertTrue(again["allowed"])
        self.assertFalse(again["executed"])
        self.assertTrue(again["duplicate"])
        self.assertEqual(len(self.store.current("spend", rehearsal=True)), 1)
        self.assertEqual(self.writes("spend"), 1)
        self.assertEqual(len(ledger.audit_rows(self.store, True, "spend.receipt")), 1)

    def test_a_retry_with_a_different_amount_is_refused(self):
        self.spend("higgsfield", "credits", 40, "cover", package="P02", job_id="job1", cost_probe="c", execute=True)
        res = self.spend("higgsfield", "credits", 41, "cover", package="P02", job_id="job1", cost_probe="c", execute=True)
        self.assertFalse(res["allowed"])
        self.assertEqual(self.writes("spend"), 1)

    def test_a_retry_at_the_cap_is_not_a_new_spend(self):
        self.spend("higgsfield", "credits", 150, "all", package="P02", job_id="jbig", cost_probe="c", execute=True)
        again = self.spend("higgsfield", "credits", 150, "all", package="P02", job_id="jbig", cost_probe="c", execute=True)
        self.assertTrue(again["allowed"] and again["duplicate"])
        self.assertEqual(self.writes("spend"), 1)


class W03_SinkStagesAndVerifiesTheCopy(GateCase):
    def test_a_source_swapped_during_the_copy_is_caught_and_leaves_nothing(self):
        env, _c, _s = self.approved()
        d = self.authorize(env, consume=True)
        pairs = [(f["role"], Path(f["path"])) for f in self.request()["files"]]
        real = sinks.shutil.copyfile

        def swap(src, dst, *a, **kw):
            real(src, dst, *a, **kw)
            if str(src).endswith("video.mp4"):
                Path(dst).write_bytes(b"SWAPPED")
            return dst
        with mock.patch.object(sinks.shutil, "copyfile", swap):
            with self.assertRaises(sinks.SinkRefused):
                sinks.write(self.store, "handoff", approval_id=d.approval_id, digest=d.digest, files=pairs, envelope=env,
                            rehearsal=True)
        self.assertEqual(self.writes("handoff"), 0)
        base = sinks.sink_dir(self.store, True) / "handoff"
        self.assertEqual([p.name for p in base.iterdir()], [])

    def test_a_copy_failure_leaves_no_partial_output(self):
        env, _c, _s = self.approved()
        d = self.authorize(env, consume=True)
        pairs = [(f["role"], Path(f["path"])) for f in self.request()["files"]]
        real = sinks.shutil.copyfile
        n = {"i": 0}

        def flaky(src, dst, *a, **kw):
            n["i"] += 1
            if n["i"] == 2:
                raise OSError("disk full")
            return real(src, dst, *a, **kw)
        with mock.patch.object(sinks.shutil, "copyfile", flaky):
            with self.assertRaises(sinks.SinkRefused):
                sinks.write(self.store, "handoff", approval_id=d.approval_id, digest=d.digest, files=pairs, envelope=env,
                            rehearsal=True)
        base = sinks.sink_dir(self.store, True) / "handoff"
        self.assertEqual([p.name for p in base.iterdir()], [])
        self.assertEqual(self.writes("handoff"), 0)


class W04_ClockIsReadAgainBeforeConsume(GateCase):
    def test_an_approval_that_expires_during_the_live_check_is_refused(self):
        env, _c, _s = self.approved()
        times = iter([self.t0] + [self.t0 + timedelta(days=30)] * 50)
        with mock.patch.object(ledger, "now_utc", lambda: next(times)):
            d = core.authorize(self.store, env, destination=env["destination"], now=None, consume=True, rehearsal=True,
                               people=self.load_people(), require_live=True, verifier=lambda p, e: (True, "ok"))
        self.assertFalse(d.allowed)
        self.assertFalse(d.consumed)
        self.assertTrue(any("expired" in r or "window closed" in r for r in d.reasons), d.reasons)
        self.assertEqual(len(ledger.audit_rows(self.store, True, "approval.consumed")), 0)


class W05_CardShowsEverything(GateCase):
    def test_all_payload_keys_and_all_recipients_are_on_the_card(self):
        recipients = [f"ref:warm-{i:02d}" for i in range(30)]
        req = self.send_request(recipients=recipients)
        req["payload"]["subject"] = "A subject line"
        req["payload"]["utm"] = {"source": "mail", "campaign": "day1"}
        env = self.env(req, "send")
        text = E.card_text(env, E.digest(env))
        for r in recipients:
            self.assertIn(r, text)
        self.assertIn("subject: A subject line", text)
        self.assertIn("utm:", text)
        self.assertIn("recipients (30)", text)


class W06_ScanCoversEntrypointsAndEnvVariants(GateCase):
    def setUp(self):
        super().setUp()
        self.tree = self.root / "scan"
        (self.tree / "bin").mkdir(parents=True)
        (self.tree / "05-brand").mkdir()

    def hits(self):
        h, _n, _e = SC.code_hits(self.tree, SC.load_rules())
        return h

    def test_an_extensionless_entrypoint_is_scanned(self):
        (self.tree / "bin" / "engine").write_text("#!/usr/bin/env bash\ncurl https://graph.facebook.com/v19/1/media_" + "publish\n")
        self.assertTrue(any(h["file"] == "bin/engine" for h in self.hits()))

    def test_env_file_variants_are_scanned(self):
        (self.tree / "05-brand" / ".env.production").write_text("SCOPE=w_member_" + "social\n")
        (self.tree / "05-brand" / "prod.env").write_text("SCOPE=tweet." + "write\n")
        files = {h["file"] for h in self.hits()}
        self.assertIn("05-brand/.env.production", files)
        self.assertIn("05-brand/prod.env", files)

    def test_a_plain_extensionless_text_file_is_not_a_hit(self):
        (self.tree / "bin" / "NOTES").write_text("just notes\n")
        self.assertEqual(self.hits(), [])


class W07_SubsecondWindowsAreDifferentBytes(GateCase):
    def test_fractional_seconds_change_the_digest(self):
        a, b, c = self.request(), self.request(), self.request()
        a["window"]["not_after"] = "2030-01-01T00:00:00.100000Z"
        b["window"]["not_after"] = "2030-01-01T00:00:00.900000Z"
        c["window"]["not_after"] = "2030-01-01T00:00:00Z"
        self.assertNotEqual(E.digest(self.env(a)), E.digest(self.env(b)))
        self.assertEqual(self.env(c)["window"]["not_after"], "2030-01-01T00:00:00Z")


class W09_UnhashableEnvelopeIsAudited(GateCase):
    def test_refusal_leaves_an_audit_row(self):
        bad = {"action": "handoff", "gate": "post", "payload": {"x": {1, 2}}}
        before = len(self.decisions())
        d = core.authorize(self.store, bad, destination="x", rehearsal=True, people=self.load_people())
        self.assertFalse(d.allowed)
        rows = self.decisions()
        self.assertEqual(len(rows), before + 1)
        self.assertFalse(rows[-1]["detail"]["allowed"])
        self.assertIn("cannot be hashed", " ".join(rows[-1]["detail"]["reasons"]))
        self.assertTrue(self.store.verify_audit_chain(rehearsal=True)[0])

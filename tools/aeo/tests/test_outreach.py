import json
import os
import subprocess
import sys
import tempfile
import threading
import unittest
from pathlib import Path

from tests import helpers  # noqa: F401
from zs_aeo import evidence, outreach

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GOOD = (b"Hi Sam, Can I send you a one-page check of how AI assistants describe your studio? "
        b"If you would rather not hear from me, say so and I will stop.\nRiley Example")
SHA = outreach.sha256_bytes(GOOD)
OTHER = b"Hi Sam, May I send you the check? Tell me if you would rather not hear from me.\nRiley Example"
SENDER = "Riley Example"


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name).resolve() / "ev"
        self.env = {evidence.ENV_ROOT: str(self.root)}
        evidence.init(self.env)
        self.set_policy(approvers=["Pat Example"])
        self.log = outreach.Log(self.root)

    def set_policy(self, **kw):
        p = self.root / "config" / "studio.json"
        cfg = json.loads(p.read_text())
        cfg.update(kw)
        p.write_text(json.dumps(cfg))

    def snapshot(self):
        out = []
        for n in ("log.jsonl", "suppression.jsonl"):
            p = self.root / "outreach" / n
            out.append(p.read_bytes() if p.exists() else None)
        return out

    def refused(self, fn, *a, **kw):
        before = self.snapshot()
        with self.assertRaises(outreach.OutreachError):
            fn(*a, **kw)
        self.assertEqual(self.snapshot(), before, "ledger changed on a refusal")

    def draft(self, ref="c-001", data=GOOD):
        return self.log.add(event="drafted", contact_ref=ref, message_bytes=data, channel="email", sender=SENDER)

    def approve(self, ref="c-001", sha=SHA, **kw):
        base = dict(event="approved", contact_ref=ref, message_sha256=sha, approver="Pat Example", sender=SENDER, channel="email",
                    sender_domain="zerosumsolutions.com", warm=True)
        base.update(kw)
        return self.log.add(**base)

    def send(self, ref="c-001", sha=SHA, **kw):
        base = dict(event="sent", contact_ref=ref, warm=True, channel="email", sender=SENDER,
                    sender_domain="zerosumsolutions.com", message_sha256=sha)
        base.update(kw)
        return self.log.add(**base)


class OutreachTests(Base):
    def test_sent_without_approval_is_refused(self):
        self.draft()
        self.refused(self.send)
        self.refused(self.approve, approver="")
        self.approve()
        self.draft(data=OTHER)
        self.refused(self.send, sha=outreach.sha256_bytes(OTHER))   # approval is for one message
        self.draft("c-002")
        self.refused(self.send, ref="c-002")                          # one contact
        self.refused(self.send, sender="Someone Else")                # one sender
        self.assertEqual(self.send()["event"], "sent")

    def test_approval_replay_is_refused(self):
        self.draft()
        self.approve()
        self.send()
        self.refused(self.send)
        self.approve()
        self.assertEqual(self.send()["event"], "sent")   # a second approval buys a second send

    def test_concurrent_sends_use_one_approval_once(self):
        self.draft()
        self.approve()
        results = []

        def go():
            try:
                self.send()
                results.append("ok")
            except outreach.OutreachError:
                results.append("refused")

        ts = [threading.Thread(target=go) for _ in range(4)]
        for t in ts:
            t.start()
        for t in ts:
            t.join(30)
        self.assertEqual(sorted(results), ["ok", "refused", "refused", "refused"])
        self.assertEqual(len([r for r in self.log.rows() if r["event"] == "sent"]), 1)

    def test_approver_not_on_list_or_no_list_is_refused(self):
        self.draft()
        self.refused(self.approve, approver="Mallory Example")
        self.set_policy(approvers=[])
        self.refused(self.approve)
        self.set_policy(approvers="Pat Example")
        self.refused(self.approve)
        self.assertEqual(self.log.rows()[-1]["event"], "drafted")

    def test_approve_and_send_need_a_linted_draft(self):
        self.refused(self.approve)                       # nothing drafted
        self.refused(self.log.add, event="drafted", contact_ref="c-001", message_sha256=SHA, channel="email")  # hash only
        self.refused(self.log.add, event="drafted", contact_ref="c-001", channel="email",
                     message_bytes=b"We guarantee results for $500.")
        self.assertEqual(self.log.rows(), [])

    def test_cold_contact_on_primary_domain_is_refused(self):
        self.draft()
        self.approve(warm=False)
        self.refused(self.send, warm=False)
        self.refused(self.send, warm=False, sender_domain="ZEROSUMSOLUTIONS.COM.")   # canonicalised
        self.refused(self.send, warm="yes")                                          # literal bool only
        self.approve(warm=False, sender_domain="mail.zerosumsolutions.com")
        self.refused(self.send, warm=False, sender_domain="mail.zerosumsolutions.com")   # subdomain counts as primary
        self.approve(warm=False, sender_domain="outreach.example")
        self.assertEqual(self.send(warm=False, sender_domain="outreach.example")["event"], "sent")

    def test_send_must_match_every_approved_field(self):
        self.draft()
        self.approve(warm=False, sender_domain="outreach.example")
        self.refused(self.send, warm=True, sender_domain="outreach.example")     # cold approval, warm send
        self.refused(self.send, warm=False, sender_domain="other.example")
        self.refused(self.send, warm=False, sender_domain="outreach.example", sender="Someone Else")
        self.draft(data=OTHER)
        self.refused(self.send, warm=False, sender_domain="outreach.example", sha=outreach.sha256_bytes(OTHER))
        self.assertEqual(self.send(warm=False, sender_domain="outreach.example")["event"], "sent")

    def test_stored_approval_with_blank_or_revoked_approver_is_refused(self):
        self.draft()
        row = self.approve()
        rows = self.log.rows()
        for approver in ("", None, "  ", "Mallory Example"):
            (self.root / "outreach" / "log.jsonl").write_text(
                "".join(json.dumps({**r, "approver": approver} if r["event"] == "approved" else r) + "\n" for r in rows))
            self.refused(self.send)
        self.set_policy(approvers=["Someone Else"])
        (self.root / "outreach" / "log.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
        self.refused(self.send)   # approver was removed from the list
        self.assertTrue(row["approval_id"])

    def test_sent_row_carries_the_approvers_name(self):
        self.set_policy(approvers=["Pat Example", "Lee Example"])
        self.draft()
        self.approve()
        self.refused(self.send, approver="Lee Example")          # a different person than the one who approved
        self.assertEqual(self.send()["approver"], "Pat Example")   # copied from the approval
        self.approve()
        self.assertEqual(self.send(approver="pat example")["approver"], "Pat Example")

    def test_empty_approval_id_is_an_error_not_a_wildcard(self):
        self.draft()
        self.approve()
        for bad in ("", "  "):
            self.refused(self.send, approval_id=bad)
        self.refused(self.send, approval_id="nope")
        self.assertEqual(self.send()["event"], "sent")

    def test_suppression_is_transitive(self):
        ta, tb = "aa" * 32, "bb" * 32
        self.draft("c-001")
        self.approve("c-001")
        self.log.add(event="reply", contact_ref="c-001", mailbox_tag=ta)
        self.log.add(event="reply", contact_ref="c-002", mailbox_tag=ta)    # c-001 and c-002 share ta
        self.log.add(event="reply", contact_ref="c-002", mailbox_tag=tb)    # c-002 also carries tb
        self.log.add(event="opt_out", contact_ref="c-003", mailbox_tag=tb)  # untagged-or-tagged opt-out of the far end
        self.refused(self.send, ref="c-001")                                # c-001 -> ta -> c-002 -> tb -> c-003
        self.assertIsNotNone(self.log.suppressed("c-002"))
        self.assertIsNone(self.log.suppressed("c-099"))

    def test_untagged_manual_suppress_reaches_the_group(self):
        tag = "ee" * 32
        self.log.add(event="reply", contact_ref="c-001", mailbox_tag=tag)
        self.log.add(event="reply", contact_ref="c-002", mailbox_tag=tag)
        self.log.suppress("c-002", "stop")
        self.assertIsNotNone(self.log.suppressed("c-001"))

    def test_outreach_dir_symlink_into_a_repo_is_refused(self):
        repo = Path(self.tmp.name).resolve() / "checkout"
        (repo / ".git").mkdir(parents=True)
        os.rename(self.root / "outreach", self.root / "outreach.bak")
        os.symlink(repo, self.root / "outreach")
        with self.assertRaises(evidence.EvidenceError):
            outreach.Log(self.root)
        self.assertEqual([p.name for p in repo.iterdir()], [".git"])

    def test_suppression_sees_every_tag_logged_for_the_contact(self):
        tag = "ab" * 32
        self.draft()
        self.log.add(event="reply", contact_ref="c-001", mailbox_tag=tag)
        self.approve()
        self.log.suppress("c-009", "bounce", mailbox_tag=tag)       # another ref, same mailbox
        self.refused(self.send)                                     # c-001 earlier carried the tag; this send omits it

    def test_suppress_records_a_new_tag_for_an_already_suppressed_contact(self):
        tag = "cd" * 32
        self.assertTrue(self.log.suppress("c-001", "stop"))
        self.assertFalse(self.log.suppress("c-001", "again"))
        self.assertTrue(self.log.suppress("c-001", "stop", mailbox_tag=tag))
        self.assertFalse(self.log.suppress("c-001", "stop", mailbox_tag=tag))
        self.assertTrue(self.log.suppressed("c-002", tag))           # the tag now blocks another ref

    def test_invalid_domains_and_policy_are_refused(self):
        self.draft()
        self.approve()
        self.refused(self.send, sender_domain="not a domain")
        self.refused(self.send, sender_domain=None)
        self.set_policy(primary_domain="bad domain")
        self.refused(self.send)

    def test_suppressed_contact_is_refused(self):
        self.draft()
        self.approve()
        self.log.suppress("c-001", "asked to stop")
        self.refused(self.send)

    def test_suppression_by_mailbox_tag_and_tag_format(self):
        self.draft()
        self.approve()
        tag = "ab" * 32
        self.log.suppress("c-009", "bounce", mailbox_tag=tag)
        self.refused(self.send, mailbox_tag=tag)
        self.refused(self.log.suppress, "c-010", "x", mailbox_tag="not-hex")
        self.refused(self.log.suppress, "c-010", "x", mailbox_tag="AB" * 32)

    def test_non_email_channel_is_refused(self):
        self.draft()
        self.approve()
        for ch in ("instagram", "contact_form", None):
            self.refused(self.send, channel=ch)
        self.refused(self.approve, channel="instagram")

    def test_opt_out_is_one_line_that_suppresses(self):
        self.log.add(event="opt_out", contact_ref="c-001")
        self.log.add(event="bounce", contact_ref="c-002")
        self.assertEqual(len(self.log.rows()), 2)
        self.assertFalse((self.root / "outreach" / "suppression.jsonl").exists())
        self.assertTrue(self.log.suppressed("c-001"))
        self.assertTrue(self.log.suppressed("c-002"))
        self.assertIsNone(self.log.suppressed("c-003"))

    def test_send_racing_a_suppression_never_sends_after_it(self):
        self.draft()
        self.approve()
        out = {}

        def sup():
            self.log.suppress("c-001", "stop")
            out["sup"] = True

        def snd():
            try:
                self.send()
                out["send"] = "ok"
            except outreach.OutreachError:
                out["send"] = "refused"

        ts = [threading.Thread(target=sup), threading.Thread(target=snd)]
        for t in ts:
            t.start()
        for t in ts:
            t.join(30)
        sup_rows = [json.loads(x) for x in (self.root / "outreach" / "suppression.jsonl").read_text().splitlines()]
        self.assertEqual(len(sup_rows), 1)
        sent = [r for r in self.log.rows() if r["event"] == "sent"]
        if out["send"] == "ok":
            self.assertTrue(sent[0]["ts"] <= sup_rows[0]["ts"])   # the send won the lock; nothing sent after
        else:
            self.assertEqual(sent, [])
        self.refused(self.send)

    def test_bad_input_is_refused(self):
        self.refused(self.log.add, event="reply", contact_ref="someone@mail.example")
        self.refused(self.log.add, event="reply", contact_ref="c-001\n")
        self.refused(self.log.add, event="reply", contact_ref="c-001", note="write to me at x@mail.example")
        self.refused(self.log.add, event="reply", contact_ref="c-001", ts="2026-02-31T10:00:00Z")
        self.refused(self.log.add, event="reply", contact_ref="c-001", ts="yesterday")
        self.refused(self.log.add, event="reply", contact_ref="c-001", warm=1)
        self.refused(self.log.add, event="reply", contact_ref="c-001", bogus="x")
        self.refused(self.log.add, event="drafted", contact_ref="c-001", message_sha256=SHA + "\n", channel="email")
        self.refused(self.log.add, event="nonsense", contact_ref="c-001")

    def test_log_base_gets_the_git_check(self):
        repo = Path(self.tmp.name).resolve() / "repo"
        (repo / ".git").mkdir(parents=True)
        with self.assertRaises(evidence.EvidenceError):
            outreach.Log(repo / "ev")
        with self.assertRaises(outreach.OutreachError):
            outreach.Log(Path(self.tmp.name).resolve() / "nowhere")

    def test_lint(self):
        self.assertEqual(outreach.lint_draft(GOOD.decode()), [])
        bad = "Hi, we guarantee results for $500 a month. See https://a.example and b.example <b>now</b> attached."
        found = " ".join(outreach.lint_draft(bad))
        for code in ("E01", "E04", "E05", "E08", "E09", "permission"):
            self.assertIn(code, found)
        self.assertIn("E07", " ".join(outreach.lint_draft("word " * 200)))
        self.assertIn("MIME", " ".join(outreach.lint_draft("Content-Type: multipart/mixed\nhi")))
        follow = "Following up. If you would rather not hear from me, say so."
        self.assertEqual(outreach.lint_draft(follow, first_contact=False), [])
        self.assertTrue(outreach.lint_draft(follow, first_contact=True))

    def test_message_hash_uses_exact_bytes(self):
        crlf = GOOD.replace(b"\n", b"\r\n")
        self.assertNotEqual(outreach.sha256_bytes(crlf), SHA)
        self.assertEqual(self.draft(data=crlf)["message_sha256"], outreach.sha256_bytes(crlf))

    def test_report_empty_and_counts(self):
        self.assertEqual(outreach.table(self.log.report()).count("\n"), 0)
        self.log.add(event="reply", contact_ref="c-001", ts="2026-12-02T10:00:00Z")
        self.log.add(event="call", contact_ref="c-001", ts="2026-12-02T11:00:00Z")
        self.assertEqual(self.log.report(), [("2026-W49", {"reply": 1, "call": 1})])


class CliTests(Base):
    def cli(self, *a):
        env = dict(os.environ, PYTHONPATH=PKG, **self.env)
        return subprocess.run([sys.executable, "-m", "zs_aeo", "outreach", *a], env=env, capture_output=True, text=True)

    def test_report_empty_log_prints_header_only(self):
        r = self.cli("report")
        self.assertEqual(r.returncode, 0, r.stderr)
        lines = r.stdout.strip().splitlines()
        self.assertEqual(len(lines), 1)
        self.assertIn("drafted", lines[0])

    def test_refusal_exits_1_and_writes_nothing(self):
        r = self.cli("log", "--event", "sent", "--contact-ref", "c-001", "--warm", "--channel", "email", "--sender", SENDER,
                     "--sender-domain", "zerosumsolutions.com", "--message-sha256", SHA)
        self.assertEqual(r.returncode, 1)
        self.assertIn("refused", r.stderr)
        self.assertEqual((self.root / "outreach" / "log.jsonl").stat().st_size, 0)   # init makes it empty; a refusal adds nothing

    def test_full_flow_through_the_cli(self):
        f = Path(self.tmp.name) / "draft.txt"
        f.write_bytes(GOOD)
        common = ["--contact-ref", "c-001", "--channel", "email", "--sender", SENDER, "--message-file", str(f)]
        self.assertEqual(self.cli("log", "--event", "drafted", *common).returncode, 0)
        r = self.cli("log", "--event", "approved", "--approver", "Pat Example", "--warm", "--sender-domain", "zerosumsolutions.com", *common)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("approval_id=", r.stdout)
        r = self.cli("log", "--event", "sent", "--warm", "--sender-domain", "zerosumsolutions.com", *common)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(self.cli("log", "--event", "sent", "--warm", "--sender-domain", "zerosumsolutions.com", *common).returncode, 1)
        f.write_bytes(b"We guarantee it. $5.")
        self.assertEqual(self.cli("log", "--event", "drafted", *common).returncode, 1)
        self.assertEqual(len(self.log.rows()), 3)
        self.assertEqual(self.cli("suppress", "--contact-ref", "c-001", "--reason", "asked").returncode, 0)
        self.assertEqual(self.cli("check", "--contact-ref", "c-001").returncode, 1)


if __name__ == "__main__":
    unittest.main()

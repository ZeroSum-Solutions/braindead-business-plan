import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tests import helpers  # noqa: F401
from zs_aeo import evidence, outreach

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GOOD = ("Hi Sam, Can I send you a one-page check of how AI assistants describe your studio? "
        "If you would rather not hear from me, say so and I will stop.\nRiley Example")
SHA = "a" * 64


class OutreachTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name).resolve() / "ev"
        self.env = {evidence.ENV_ROOT: str(self.root)}
        evidence.init(self.env)
        self.log = outreach.Log(self.root)

    def sent(self, **kw):
        base = dict(event="sent", contact_ref="c-001", warm=True, channel="email", sender="Riley Example",
                    sender_domain="zerosumsolutions.com", message_sha256=SHA)
        base.update(kw)
        return self.log.add(**base)

    def approve(self, **kw):
        base = dict(event="approved", contact_ref="c-001", message_sha256=SHA, approver="Pat Example", warm=True)
        base.update(kw)
        return self.log.add(**base)

    def test_sent_without_approval_is_refused(self):
        with self.assertRaises(outreach.OutreachError):
            self.sent()
        self.assertEqual(self.log.rows(), [])
        with self.assertRaises(outreach.OutreachError):
            self.approve(approver="")
        self.approve()
        with self.assertRaises(outreach.OutreachError):   # approval is for one message only
            self.sent(message_sha256="b" * 64)
        with self.assertRaises(outreach.OutreachError):   # and for one contact
            self.sent(contact_ref="c-002")
        self.assertEqual(self.sent()["event"], "sent")

    def test_cold_contact_on_primary_domain_is_refused(self):
        self.approve(warm=False)
        with self.assertRaises(outreach.OutreachError):
            self.sent(warm=False)
        self.assertEqual(self.sent(warm=False, sender_domain="outreach.example")["event"], "sent")

    def test_suppressed_contact_is_refused(self):
        self.approve()
        self.log.suppress("c-001", "asked to stop")
        with self.assertRaises(outreach.OutreachError):
            self.sent()
        self.assertEqual([r["event"] for r in self.log.rows()], ["approved"])

    def test_suppression_by_mailbox_tag(self):
        self.approve()
        self.log.suppress("c-009", "bounce", mailbox_tag="tag123")
        with self.assertRaises(outreach.OutreachError):
            self.log.add(event="sent", contact_ref="c-001", warm=True, channel="email", sender_domain="x.example",
                         message_sha256=SHA, mailbox_tag="tag123")

    def test_non_email_channel_is_refused(self):
        self.approve()
        for ch in ("instagram", "contact_form", None):
            with self.assertRaises(outreach.OutreachError):
                self.sent(channel=ch)

    def test_opt_out_and_bounce_suppress_in_same_call(self):
        self.log.add(event="opt_out", contact_ref="c-001")
        self.log.add(event="bounce", contact_ref="c-002")
        self.assertTrue(self.log.suppressed("c-001"))
        self.assertTrue(self.log.suppressed("c-002"))
        self.assertIsNone(self.log.suppressed("c-003"))

    def test_address_as_contact_ref_is_refused(self):
        with self.assertRaises(outreach.OutreachError):
            self.log.add(event="reply", contact_ref="someone@mail.example")

    def test_lint(self):
        self.assertEqual(outreach.lint_draft(GOOD), [])
        bad = "Hi, we guarantee results for $500 a month. See https://a.example and https://b.example <b>now</b> attached."
        found = " ".join(outreach.lint_draft(bad))
        for code in ("E01", "E04", "E05", "E08", "E09", "permission"):
            self.assertIn(code, found)
        self.assertIn("E07", " ".join(outreach.lint_draft("word " * 200)))

    def test_report_empty_and_counts(self):
        self.assertEqual(outreach.table(self.log.report()).count("\n"), 0)
        self.log.add(event="drafted", contact_ref="c-001", message_sha256=SHA, ts="2026-12-01T10:00:00Z")
        self.log.add(event="reply", contact_ref="c-001", ts="2026-12-02T10:00:00Z")
        rep = self.log.report()
        self.assertEqual(rep, [("2026-W49", {"drafted": 1, "reply": 1})])

    def cli(self, *a):
        env = dict(os.environ, PYTHONPATH=PKG, **self.env)
        return subprocess.run([sys.executable, "-m", "zs_aeo", "outreach", *a], env=env, capture_output=True, text=True)

    def test_cli_report_empty_log_prints_header_only(self):
        r = self.cli("report")
        self.assertEqual(r.returncode, 0, r.stderr)
        lines = r.stdout.strip().splitlines()
        self.assertEqual(len(lines), 1)
        self.assertIn("drafted", lines[0])
        self.assertIn("payments", lines[0])

    def test_cli_refusal_exits_1_and_writes_nothing(self):
        r = self.cli("log", "--event", "sent", "--contact-ref", "c-001", "--warm", "--channel", "email",
                     "--sender-domain", "zerosumsolutions.com", "--message-sha256", SHA)
        self.assertEqual(r.returncode, 1)
        self.assertIn("refused", r.stderr)
        self.assertFalse(self.log.path.exists())

    def test_cli_draft_file_lint_and_flow(self):
        f = Path(self.tmp.name) / "draft.txt"
        f.write_text(GOOD)
        self.assertEqual(self.cli("log", "--event", "drafted", "--contact-ref", "c-001", "--message-file", str(f)).returncode, 0)
        self.assertEqual(self.cli("log", "--event", "approved", "--contact-ref", "c-001", "--message-file", str(f),
                                  "--approver", "Pat Example").returncode, 0)
        r = self.cli("log", "--event", "sent", "--contact-ref", "c-001", "--warm", "--channel", "email",
                     "--sender-domain", "zerosumsolutions.com", "--message-file", str(f))
        self.assertEqual(r.returncode, 0, r.stderr)
        f.write_text("We guarantee it. $5.")
        self.assertEqual(self.cli("log", "--event", "drafted", "--contact-ref", "c-001", "--message-file", str(f)).returncode, 1)
        self.assertEqual(len(self.log.rows()), 3)
        self.assertEqual(self.cli("suppress", "--contact-ref", "c-001", "--reason", "asked").returncode, 0)
        self.assertEqual(self.cli("check", "--contact-ref", "c-001").returncode, 1)


if __name__ == "__main__":
    unittest.main()

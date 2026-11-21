"""Plane carrier fixtures and fresh, read-only evidence for B3."""
import copy
import io
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
import urllib.request

import test_b3_identity as identity_tests
from gate import carrier_probe, carriers, identity, ledger
from gatelib import GateCase
from verify.ctx import Ctx, Shared

ENGINE = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location("b3_plane_open", ENGINE / "08-audit/checks/B3.py")
b3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b3)


class PlaneInitiallyOpen(GateCase):
    def setUp(self):
        super().setUp()
        self.people["carriers"]["plane_comment"]["enabled"] = True
        self.write_people()
        self.envelope = self.env()
        self.card = self.register(self.envelope)
        self.sh = identity_tests.E.short(identity_tests.E.digest(self.envelope))

    test_plane_comment_carrier_is_closed = identity_tests.GrammarAndCarriers.test_plane_comment_carrier_is_closed

    def test_enabled_plane_distinguishes_human_and_bot(self):
        people = self.load_people()
        self.assertTrue(identity.carrier_status(people, "plane_comment")[0])
        human = next(p["plane_user_id"] for p in people["people"] if p.get("plane_user_id"))
        bot = people["bots"]["plane_user_ids"][0]
        self.assertTrue(identity.classify(people, "plane_comment", {"actor": human}).ok)
        message = {"actor": bot, "created_by": bot, "text": f"approve {self.sh}", "ts": "9999999999.1"}
        self.assertFalse(identity.classify(people, "plane_comment", message).ok)
        result = ledger.record_decision(self.store, people, carrier="plane_comment", message=message,
                                        rehearsal=True, now=self.t0)
        self.assertEqual(result["status"], "refused")
        self.assertIn("bot user", result["reason"])
        self.assertEqual(ledger.approval_rows(self.store, True), [])


class OpenPlaneEvidence(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="b3-plane-")
        self.addCleanup(tmp.cleanup)
        shared = Shared(Path(tmp.name), "b3-plane-test")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "B3")
        self.people = {
            "people": [{"id": "reviewer", "plane_user_id": "plane-human"}],
            "bots": {"slack_user_ids": ["U_BOT"], "slack_bot_ids": ["B_BOT"], "plane_user_ids": ["plane-bot"]},
            "carriers": {"slack_thread": {"enabled": False, "reason": "No reply scope", "channel_ids": ["C_TEST"]},
                         "plane_comment": {"enabled": True}, "mausbot_card": {"enabled": False, "reason": "No device"}},
        }
        self.live = {"ok": True, "carrier": "open", "key_authenticates_as_user_id": "plane-bot",
                     "is_allowlisted_person": None, "agent_users_with_own_key": 1}
        self.probe = {"workspace_slug": "test", "project_id": "project", "issue_id": "issue", "bot_comment_id": "comment"}
        self.comment = {"id": "comment", "actor": "plane-bot", "created_by": "plane-bot"}
        self.record = {"probed_at": "2026-11-20T12:00:00Z", "carriers": {"slack_thread": "closed", "plane_comment": "open"},
                       "slack": {"reason": "No reply scope", "has_files_write": False, "has_users_read": False,
                                 "can_read_private_thread_replies_scope": False},
                       "plane_comment": {**self.live, "probe": self.probe}}

    def result(self, slack_open=False):
        self.people["carriers"]["slack_thread"]["enabled"] = slack_open
        self.record["carriers"]["slack_thread"] = "open" if slack_open else "closed"
        self.record["slack"].update(channel="C_TEST", probe={"card_ts": "1", "bot_reply_ts": "2"})
        with patch.object(self.ctx, "json", return_value=self.record), \
             patch.object(identity, "load", return_value=self.people), \
             patch.object(b3, "_planted_refusals", return_value=("refusals", True, "isolated")), \
             patch.object(b3, "_carrier_tests", return_value=("tests", True, "isolated")), \
             patch.object(b3, "_closed_fallback", return_value=("closed", True, "isolated")), \
             patch.object(b3, "_genuine_approval", return_value=(True, "isolated")), \
             patch.object(carriers, "slack_whoami", return_value={"ok": True, "user_id": "U_BOT", "bot_id": "B_BOT", "scopes": ["chat:write"]}), \
             patch.object(carriers, "slack_replies", return_value=[{"ts": "2", "thread_ts": "1", "user": "U_BOT", "bot_id": "B_BOT"}]), \
             patch.object(carrier_probe, "plane_probe", return_value=self.live) as who, \
             patch.object(b3, "_plane_comment", create=True, return_value=self.comment) as read:
            result = b3.run(self.ctx)
        return result, who, read

    def test_open_plane_rechecks_identity_and_comment_with_either_slack_state(self):
        for slack in (False, True):
            with self.subTest(slack_open=slack):
                result, who, read = self.result(slack)
                self.assertTrue(all(p["ok"] for p in result["parts"]), result["parts"])
                self.assertTrue(result["waiting_on_person"])
                self.assertFalse(result["passed"])
                who.assert_called_once_with(self.people)
                read.assert_called_once_with(self.probe)

    def test_stale_open_plane_cannot_use_a_current_human_or_unknown_identity(self):
        for uid in ("plane-human", "plane-unknown", None):
            for slack in (False, True):
                with self.subTest(uid=uid, slack_open=slack):
                    self.live["key_authenticates_as_user_id"] = uid
                    result, _, _ = self.result(slack)
                    self.assertTrue(any(not p["ok"] for p in result["parts"]))

    def test_open_plane_requires_successful_matching_current_identity(self):
        control = copy.deepcopy(self.live)
        for change in ({"ok": False}, {"carrier": "closed"}, {"key_authenticates_as_user_id": "other-bot"}):
            with self.subTest(change=change):
                self.live = {**control, **change}
                result, _, _ = self.result()
                self.assertTrue(any(not p["ok"] for p in result["parts"]))

    def test_missing_or_human_or_mismatched_bot_comment_cannot_prove_open(self):
        for comment in ({}, {"id": "other", "actor": "plane-bot"}, {"id": "comment", "actor": "plane-human"},
                        {"id": "comment", "actor": "plane-bot", "created_by": "plane-human"}):
            with self.subTest(comment=comment):
                self.comment = comment
                result, _, _ = self.result()
                self.assertTrue(any(not p["ok"] for p in result["parts"]))

    def test_open_plane_read_errors_fail_closed(self):
        with patch.object(carrier_probe, "plane_probe", return_value=self.live), \
             patch.object(b3, "_plane_comment", side_effect=OSError("unavailable")):
            part = b3._open_plane_record(self.record, self.people)
        self.assertFalse(part[1])


class PlaneReadOnlyProbe(unittest.TestCase):
    probe = {"workspace_slug": "test", "project_id": "project", "issue_id": "issue", "bot_comment_id": "comment"}

    def test_comment_is_read_with_get_and_only_identity_fields_leave_the_child(self):
        response = {"id": "comment", "actor": "plane-bot", "created_by": "plane-bot", "comment_html": "not evidence"}
        seen = []

        def child(argv, **kwargs):
            self.assertIsNone(kwargs.get("input"))
            self.assertEqual(kwargs["stdin"], subprocess.DEVNULL)
            out = io.StringIO()

            def read(req, **_):
                self.assertEqual(req.get_method(), "GET")
                self.assertIsNone(req.data)
                self.assertEqual(req.full_url, carrier_probe.PLANE_URL +
                                 "/api/v1/workspaces/test/projects/project/issues/issue/comments/comment/")
                seen.append(req.full_url)
                return io.BytesIO(json.dumps(response).encode())

            with patch.dict(os.environ, {"PLANE_API_KEY": "fixture"}, clear=True), \
                 patch.object(sys, "argv", ["-c", argv[-1]]), \
                 patch.object(urllib.request, "urlopen", side_effect=read), redirect_stdout(out):
                exec(compile(argv[-2], "plane-comment-read", "exec"), {})
            self.assertNotIn("comment_html", out.getvalue())
            return SimpleNamespace(returncode=0, stdout=out.getvalue())

        with patch.object(subprocess, "run", side_effect=child):
            result = b3._plane_comment(self.probe)
        self.assertEqual(result["id"], "comment")
        self.assertEqual(len(seen), 1)

    def test_missing_or_path_shaped_probe_ids_never_start_a_child(self):
        with patch.object(subprocess, "run") as child:
            for probe in ({}, {**self.probe, "issue_id": "../other"}, {**self.probe, "workspace_slug": "https://other"}):
                with self.subTest(probe=probe), self.assertRaises(ValueError):
                    b3._plane_comment(probe)
            child.assert_not_called()

    def test_failed_or_malformed_read_is_not_comment_evidence(self):
        for code, output in ((1, '{"ok": true, "comment": {}}'), (0, '{"ok": false}'), (0, 'unreadable')):
            with self.subTest(code=code, output=output), \
                 patch.object(subprocess, "run", return_value=SimpleNamespace(returncode=code, stdout=output)), \
                 self.assertRaises(ValueError):
                b3._plane_comment(self.probe)

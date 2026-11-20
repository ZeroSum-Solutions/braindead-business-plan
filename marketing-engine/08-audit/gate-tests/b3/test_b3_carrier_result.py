"""B3: the carrier test result is written to 08-audit/gate-tests/carrier.json and the gate matches what it found."""
from __future__ import annotations

import json
import unittest
from pathlib import Path

from _lib import paths
from gate import identity

CARRIER = paths.DEFAULT_ROOT / "08-audit" / "gate-tests" / "carrier.json"


class CarrierResult(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        assert CARRIER.is_file(), "run `bin/engine gate carrier --post` once, then `--read`"
        cls.res = json.loads(CARRIER.read_text())
        cls.people = identity.load()

    def test_the_file_answers_the_two_questions(self):
        self.assertEqual(self.res["schema"], "zs-carrier-test/1")
        self.assertIn("slack", self.res)
        self.assertIn("plane_comment", self.res)
        self.assertIn("carriers", self.res)
        self.assertTrue(self.res["decision"])

    def test_the_bot_can_read_thread_replies(self):
        s = self.res["slack"]
        self.assertTrue(s["can_read_private_thread_replies_scope"])
        self.assertTrue(s["bot_can_read_replies"])
        self.assertGreaterEqual(s["replies_read"], 1)

    def test_the_bots_own_reply_carries_markers_and_the_gate_refuses_it(self):
        s = self.res["slack"]
        self.assertTrue(s["bot_reply_refused_by_gate"])
        bot = [r for r in s["replies"] if r["has_bot_id"]]
        self.assertTrue(bot)
        for r in bot:
            self.assertFalse(r["gate_accepts_as_human"])
            self.assertTrue(r["has_bot_profile"] or r["has_app_id"] or r["has_bot_id"])

    def test_the_bot_cannot_post_files_or_look_up_users(self):
        self.assertFalse(self.res["slack"]["has_files_write"])
        self.assertFalse(self.res["slack"]["has_users_read"])

    def expected(self, carrier: str) -> str:
        """open or closed, read from 05-brand/people.json (the gate's own source), never written in this test."""
        ok, _why = identity.carrier_status(self.people, carrier)
        return "open" if ok else "closed"

    def test_plane_comment_state_follows_people_json_and_the_probe(self):
        p = self.res["plane_comment"]
        want = self.expected("plane_comment")
        self.assertEqual(p["carrier"], want)
        self.assertEqual(self.res["carriers"]["plane_comment"], want)
        ids = {x["id"] for x in self.people["people"]}
        if want == "closed":
            self.assertTrue(self.people["carriers"]["plane_comment"].get("reason"), "a closed carrier states why in people.json")
            # closed because the only key on this machine belongs to a listed person, or no agent has a key of its own
            self.assertTrue(p["is_allowlisted_person"] in ids or p["agent_users_with_own_key"] == 0, p)
        else:
            self.assertIsNone(p["is_allowlisted_person"])
            self.assertGreaterEqual(p["agent_users_with_own_key"], 1)

    def test_people_json_matches_the_finding(self):
        for name in ("slack_thread", "plane_comment"):
            ok, why = identity.carrier_status(self.people, name)
            self.assertEqual(self.res["carriers"][name], "open" if ok else "closed", name)
            if not ok:
                self.assertIn("closed", why)
        if self.expected("slack_thread") == "open":
            self.assertIn(self.res["slack"]["channel"], self.people["carriers"]["slack_thread"]["channel_ids"])

    def test_the_human_part_is_a_clear_placeholder_or_received(self):
        h = self.res["human_reply"]
        self.assertIn(h["status"], ("pending", "received"))
        if h["status"] == "pending":
            self.assertIn("replies `approve`", h["needed"])
            self.assertIn("Alex and Meagan", h["also_needed"])

    def test_the_file_holds_no_secret(self):
        text = CARRIER.read_text()
        for needle in ("xoxb-", "xoxp-", "plane_api_", "Bearer "):
            self.assertNotIn(needle, text)
        self.assertNotIn("api_key", text.lower().replace("agent_users_with_own_key", ""))

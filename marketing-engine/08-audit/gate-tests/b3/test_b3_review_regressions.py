"""Exercise B3's carrier evidence with isolated reads; never run the verifier."""
import copy
import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from gate import carrier_probe, carriers, identity
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("b3_review_regressions", ENGINE / "08-audit/checks/B3.py")
b3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b3)


class B3CarrierEvidence(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="b3-evidence-")
        self.addCleanup(tmp.cleanup)
        shared = Shared(Path(tmp.name), "b3-test")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "B3")
        self.people = {
            "people": [{"id": "reviewer", "slack_user_id": "U_HUMAN", "plane_user_id": "plane-human"}],
            "bots": {"slack_user_ids": ["U_BOT"], "slack_bot_ids": ["B_BOT"], "plane_user_ids": ["plane-bot"]},
            "carriers": {"slack_thread": {"enabled": True, "channel_ids": ["C_TEST"]},
                         "plane_comment": {"enabled": False, "reason": "No independent agent key"},
                         "mausbot_card": {"enabled": False, "reason": "No enrolled device"}},
        }
        self.probe = {"card_ts": "1700000000.000001", "bot_reply_ts": "1700000000.000002"}
        self.root = {"ts": self.probe["card_ts"], "user": "U_BOT", "bot_id": "B_BOT"}
        self.reply = {**self.root, "ts": self.probe["bot_reply_ts"], "thread_ts": self.probe["card_ts"]}
        self.live = {"ok": True, "carrier": "closed", "key_authenticates_as_user_id": "plane-human",
                     "is_allowlisted_person": "reviewer", "agent_users_with_own_key": 0}
        self.record = {"probed_at": "2026-11-20T12:00:00Z", "carriers": {"slack_thread": "open", "plane_comment": "closed"},
                       "slack": {"channel": "C_TEST", "probe": self.probe}, "plane_comment": copy.deepcopy(self.live)}
        auth = patch.object(carriers, "slack_whoami", return_value={"ok": True, "user_id": "U_BOT", "bot_id": "B_BOT"})
        self.whoami = auth.start()
        self.addCleanup(auth.stop)

    def open_result(self, messages):
        with patch.object(self.ctx, "json", return_value=self.record), \
             patch.object(identity, "load", return_value=self.people), \
             patch.object(b3, "_planted_refusals", return_value=("planted control", True, "isolated")), \
             patch.object(b3, "_carrier_tests", return_value=("carrier control", True, "isolated")), \
             patch.object(b3, "_closed_fallback", return_value=("closed control", True, "isolated")), \
             patch.object(b3, "_genuine_approval", return_value=(True, "isolated genuine approval control")), \
             patch.object(carrier_probe, "plane_probe", return_value=self.live), \
             patch.object(carriers, "slack_replies", return_value=messages):
            return b3.run(self.ctx)

    def slack_part(self, messages):
        result = self.open_result(messages)
        self.assertFalse(result["passed"])
        return next(p for p in result["parts"] if p["name"].startswith("the Slack probe thread re-read now"))

    def closed_result(self):
        with patch.object(carrier_probe, "plane_probe", return_value=self.live):
            return b3._closed_record(self.record, self.record["carriers"], self.people, {"slack_thread"})

    def test_distinct_later_bot_reply_passes_machine_parts_but_human_stays_waiting(self):
        result = self.open_result([self.root, self.reply])
        self.assertTrue(all(p["ok"] for p in result["parts"]), result["parts"])
        self.assertTrue(result["waiting_on_person"])
        self.assertFalse(result["passed"])

    def test_allowlisted_human_credential_cannot_prove_slack_open(self):
        self.whoami.return_value = {"ok": True, "user_id": "U_HUMAN", "bot_id": None}
        self.assertFalse(self.slack_part([self.root, self.reply])["ok"])
        self.whoami.assert_called_once_with()

    def test_current_slack_identity_requires_success_and_both_allowlisted_ids(self):
        for change in ({"ok": False}, {"user_id": "U_OTHER"}, {"bot_id": "B_OTHER"},
                       {"user_id": None}, {"bot_id": None}):
            with self.subTest(change=change):
                self.whoami.return_value = {"ok": True, "user_id": "U_BOT", "bot_id": "B_BOT", **change}
                self.assertFalse(self.slack_part([self.root, self.reply])["ok"])

    def test_probe_reply_must_match_both_ids_of_the_authenticated_bot(self):
        self.people["bots"]["slack_user_ids"].append("U_SECOND_BOT")
        self.people["bots"]["slack_bot_ids"].append("B_SECOND_BOT")
        for change in ({"user_id": "U_SECOND_BOT"}, {"bot_id": "B_SECOND_BOT"},
                       {"user_id": "U_SECOND_BOT", "bot_id": "B_SECOND_BOT"}):
            with self.subTest(change=change):
                self.whoami.return_value = {"ok": True, "user_id": "U_BOT", "bot_id": "B_BOT", **change}
                self.assertFalse(self.slack_part([self.root, self.reply])["ok"])

    def test_slack_authentication_error_fails_closed(self):
        self.whoami.side_effect = carriers.CarrierError("authentication unavailable")
        self.assertFalse(self.slack_part([self.root, self.reply])["ok"])
        self.whoami.assert_called_once_with()

    def test_root_card_cannot_be_its_own_reply_when_slack_returns_zero_replies(self):
        self.probe["bot_reply_ts"] = self.probe["card_ts"]
        self.assertFalse(self.slack_part([self.root])["ok"])

    def test_numerically_equal_or_earlier_timestamp_is_not_a_later_reply(self):
        for ts in ("1700000000.0000010", "1699999999.999999"):
            with self.subTest(ts=ts):
                self.probe["bot_reply_ts"] = ts
                self.assertFalse(self.slack_part([self.root, {**self.reply, "ts": ts}])["ok"])

    def test_unusable_probe_timestamps_fail(self):
        for field in ("card_ts", "bot_reply_ts"):
            for ts in (None, "", "invalid", "NaN", "Infinity", "-Infinity", "0", "-1"):
                with self.subTest(field=field, ts=ts):
                    probe = {**self.probe, field: ts}
                    self.record["slack"]["probe"] = probe
                    reply = {**self.reply, "ts": probe["bot_reply_ts"], "thread_ts": probe["card_ts"]}
                    self.assertFalse(self.slack_part([self.root, reply])["ok"])

    def test_reply_must_explicitly_belong_to_the_probe_thread(self):
        for thread in (None, "1700000000.000009"):
            with self.subTest(thread=thread):
                reply = {**self.reply, "thread_ts": thread}
                self.assertFalse(self.slack_part([self.root, reply])["ok"])

    def test_missing_reply_or_unlisted_bot_fails(self):
        for messages in ([self.root], [self.root, {**self.reply, "user": "U_OTHER"}],
                         [self.root, {**self.reply, "bot_id": "B_OTHER"}]):
            with self.subTest(messages=messages):
                self.assertFalse(self.slack_part(messages)["ok"])

    def test_listed_plane_identity_is_independent_evidence_for_closure(self):
        self.live["agent_users_with_own_key"] = 1
        self.record["plane_comment"] = copy.deepcopy(self.live)
        self.assertTrue(self.closed_result()[1])

    def test_unlisted_plane_identity_with_no_agent_keys_is_valid_closed_evidence(self):
        self.live.update(key_authenticates_as_user_id="plane-unlisted", is_allowlisted_person=None)
        self.record["plane_comment"] = copy.deepcopy(self.live)
        self.assertTrue(self.closed_result()[1])

    def test_unlisted_plane_identity_without_a_verified_zero_key_count_fails(self):
        self.live.update(key_authenticates_as_user_id="plane-unlisted", is_allowlisted_person=None)
        self.record["plane_comment"] = copy.deepcopy(self.live)
        for count in (1, None):
            with self.subTest(count=count):
                self.live["agent_users_with_own_key"] = count
                self.assertFalse(self.closed_result()[1])

    def test_recorded_plane_evidence_must_match_the_live_probe(self):
        for field, value in (("key_authenticates_as_user_id", "plane-other"), ("is_allowlisted_person", None),
                             ("agent_users_with_own_key", 1), ("ok", False)):
            with self.subTest(field=field):
                self.record["plane_comment"] = {**self.live, field: value}
                self.assertFalse(self.closed_result()[1])

    def test_failed_or_open_plane_probe_cannot_prove_closure(self):
        control = copy.deepcopy(self.live)
        for change in ({"ok": False}, {"carrier": "open"}, {"key_authenticates_as_user_id": "plane-bot"}):
            with self.subTest(change=change):
                self.live = {**control, **change}
                self.record["plane_comment"] = copy.deepcopy(self.live)
                self.assertFalse(self.closed_result()[1])


if __name__ == "__main__":
    unittest.main()

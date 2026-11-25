"""MausBot approval evidence resolves an enrolled session to its allowlisted person."""
import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from _lib.data import Store
from gate import ledger, mausbot

spec = importlib.util.spec_from_file_location("b3_mausbot_person_resolution", ENGINE / "08-audit/checks/B3.py")
b3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b3)


class MausbotPersonResolution(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="b3-mausbot-person-")
        self.addCleanup(tmp.cleanup)
        self.store = Store(Path(tmp.name))
        self.device = {"person": "reviewer", "session_id": "enrolled-device",
                       "person_key": mausbot.person_key({"id": "enrolled-device"})}
        self.people = {"people": [{"id": "reviewer"}, {"id": "other-reviewer"}],
                       "carriers": {"mausbot_card": {"enabled": True, "devices": [self.device]}}}
        self.row = {"digest": "a" * 64, "carrier": "mausbot_card", "approver": "reviewer"}
        self.evidence = {"carrier": "mausbot_card", "channel": "review-thread", "thread_ts": "1700000000.000001",
                         "ts": "1700000000.000002", "person_key": self.device["person_key"],
                         "session_id": self.device["session_id"]}
        ledger.record_card(self.store, self.row["digest"], carrier="mausbot_card",
                           channel=self.evidence["channel"], ts=self.evidence["thread_ts"])

    def problem(self, **changes):
        return b3._card_problem(self.store, self.row, {**self.evidence, **changes}, self.people)

    def test_enrolled_session_resolves_to_the_recorded_person(self):
        self.assertNotEqual(self.device["person_key"], self.row["approver"])
        self.assertEqual(self.problem(), "")

    def test_same_person_key_on_an_unenrolled_session_is_refused(self):
        self.assertTrue(self.problem(session_id="new-device"))

    def test_wrong_person_key_on_the_enrolled_session_is_refused(self):
        self.assertTrue(self.problem(person_key=mausbot.person_key({"id": "another-device"})))

    def test_internal_person_id_cannot_replace_the_person_key(self):
        self.assertTrue(self.problem(person_key=self.row["approver"]))

    def test_missing_session_or_person_key_is_refused(self):
        for field in ("session_id", "person_key"):
            for value in (None, ""):
                with self.subTest(field=field, value=value):
                    self.assertTrue(self.problem(**{field: value}))

    def test_enrolled_person_must_match_the_recorded_approver(self):
        self.row["approver"] = "other-reviewer"
        self.assertTrue(self.problem())

    def test_unenrolled_device_is_refused(self):
        self.people["carriers"]["mausbot_card"]["devices"] = []
        self.assertTrue(self.problem())

    def test_removed_person_is_refused_even_if_the_device_remains(self):
        self.people["people"] = [{"id": "other-reviewer"}]
        self.assertTrue(self.problem())

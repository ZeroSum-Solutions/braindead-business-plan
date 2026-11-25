"""B3's selected carrier assertions accept equivalent shapes and still reject mismatches."""
import copy
import importlib.util
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


ENGINE = Path(__file__).resolve().parents[3]
b3 = load("b3_record_shapes", ENGINE / "08-audit/checks/B3.py")
assertions = load("b3_record_assertions", Path(__file__).with_name("test_b3_carrier_result.py"))


class CarrierRecordShapes(unittest.TestCase):
    def check_shape(self, raw):
        record = {"carriers": copy.deepcopy(raw), "slack": {"channel": "fixture-channel"},
                  "plane_comment": {"carrier": "closed", "is_allowlisted_person": "reviewer",
                                    "agent_users_with_own_key": 0}}
        people = {"people": [{"id": "reviewer"}], "carriers": {
            "slack_thread": {"enabled": True, "channel_ids": ["fixture-channel"]},
            "plane_comment": {"enabled": False, "reason": "No independent agent identity"}}}
        case = type("CarrierResult", (assertions.CarrierResult,), {"res": record, "people": people})
        source = copy.deepcopy(raw)

        def selected(ctx, name, *paths, **kwargs):
            self.assertEqual(paths[0], "08-audit/gate-tests/b3")
            self.assertEqual(kwargs, {"min_tests": 10, "require": b3.B3_REQUIRED})
            adapter = load("b3_shape_adapter", Path(paths[-1]) / "conftest.py")
            item = SimpleNamespace(path=Path(assertions.__file__), cls=case)
            adapter.pytest_collection_modifyitems([item, item])
            for method in ("test_people_json_matches_the_finding",
                           "test_plane_comment_state_follows_people_json_and_the_probe"):
                test = case(method)
                test.setUp()
                getattr(test, method)()
            return name, True, "isolated carrier assertions"

        with patch.object(b3.checklib, "pytest_part", side_effect=selected):
            self.assertTrue(b3._carrier_tests(SimpleNamespace(), {"slack_thread"})[1])
        self.assertEqual(raw, source)

    def test_flat_nested_and_list_carriers_run_the_same_original_assertions(self):
        shapes = (
            {"slack_thread": "open", "plane_comment": "closed"},
            {"slack_thread": {"status": " OPEN "}, "plane_comment": {"state": "closed"}},
            {"slack_thread": {"carrier": "open"}, "plane_comment": {"status": "closed"}},
            [{"name": "slack_thread", "status": "open"}, {"name": "plane_comment", "state": "closed"}],
            [{"carrier": "slack_thread", "status": "open"}, {"carrier": "plane_comment", "status": "closed"}],
        )
        for raw in shapes:
            with self.subTest(raw=raw):
                self.check_shape(raw)

    def test_normalization_preserves_carrier_state_failures(self):
        shapes = (
            {"slack_thread": {"status": "closed"}, "plane_comment": {"state": "closed"}},
            [{"name": "slack_thread", "status": "open"}, {"name": "plane_comment", "state": "open"}],
            {"slack_thread": {"status": "unknown"}, "plane_comment": {"state": "closed"}},
        )
        for raw in shapes:
            with self.subTest(raw=raw), self.assertRaises(AssertionError):
                self.check_shape(raw)

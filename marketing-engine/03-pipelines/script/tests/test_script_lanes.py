"""Tests for the model lanes: JSON repair, strict replies, and the DeepSeek approval gate."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "03-pipelines"))

from script import lanes   # noqa: E402


class Json(unittest.TestCase):
    def test_repair_a_cut_off_list(self):
        self.assertEqual(lanes.repair_json('noise [{"a": 1}, {"a": 2}, {"a": 3'), [{"a": 1}, {"a": 2}])

    def test_repair_starts_at_the_first_bracket(self):
        self.assertEqual(lanes.repair_json('Here: {"x": [1, 2]} trailing'), {"x": [1, 2]})
        self.assertIsNone(lanes.repair_json("no json here"))

    def test_strict_mode_refuses_a_cut_off_reply(self):
        cut = '{"findings": [{"id": "f1"}, {"id": "f2"'
        with self.assertRaises(lanes.LaneError):
            lanes._json(cut, "Strict", salvage=False)
        self.assertIsNotNone(lanes._json(cut, "Loose", salvage=True))

    def test_required_keys_are_checked(self):
        with self.assertRaises(lanes.LaneError):
            lanes._json('{"a": 1}', "Req", required={"findings": list})
        self.assertEqual(lanes._json('{"findings": []}', "Req", required={"findings": list}), {"findings": []})

    def test_fence_wraps_data(self):
        f = lanes.fence("FACT PACK", "D01 | x")
        self.assertTrue(f.startswith("<<DATA FACT PACK ") and "<<END FACT PACK " in f)


class DeepSeekGate(unittest.TestCase):
    def test_no_approval_id_refuses_before_any_call(self):
        called = []
        with self.assertRaises(lanes.NotApproved):
            lanes.deepseek_json("p", step="s", handle=None, approval_id=None, runner=lambda *a, **k: called.append(1))
        self.assertEqual(called, [])

    def test_a_denied_gate_raises_not_approved(self):
        decide = lambda *a, **k: {"allowed": False, "approval_id": None, "reasons": ["no SPEND approval"]}
        with self.assertRaises(lanes.NotApproved) as cm:
            lanes.deepseek_approval("2026-W48", store=object(), rehearsal=True, decide=decide)
        self.assertIn("no SPEND approval", str(cm.exception))

    def test_an_allowed_gate_returns_the_approval_id(self):
        decide = lambda *a, **k: {"allowed": True, "approval_id": "appr_1", "reasons": []}
        self.assertEqual(lanes.deepseek_approval("2026-W48", store=object(), rehearsal=True, decide=decide), "appr_1")

    def test_the_approval_is_rechecked_live_before_every_call(self):
        seen, called = [], []

        def decide(*a, **k):
            seen.append(k.get("live"))
            return {"allowed": False, "approval_id": None, "reasons": ["the approval was revoked"]}
        with self.assertRaises(lanes.NotApproved) as cm:
            lanes.deepseek_json("p", step="s", handle=None, approval_id="appr_1", scope="2026-W48", store=object(),
                                rehearsal=True, decide=decide, runner=lambda *a, **k: called.append(1))
        self.assertIn("revoked", str(cm.exception))
        self.assertEqual(seen, [True], "the dry-run gate is asked to re-read the carrier")
        self.assertEqual(called, [])

    def test_another_live_approval_id_is_refused(self):
        decide = lambda *a, **k: {"allowed": True, "approval_id": "appr_2", "reasons": []}
        with self.assertRaises(lanes.NotApproved):
            lanes.deepseek_json("p", step="s", handle=None, approval_id="appr_1", scope="2026-W48", store=object(),
                                rehearsal=True, decide=decide, runner=lambda *a, **k: None)

    def test_a_call_without_a_scope_is_refused(self):
        with self.assertRaises(lanes.NotApproved):
            lanes.deepseek_json("p", step="s", handle=None, approval_id="appr_1", runner=lambda *a, **k: None)

    def test_an_allowed_gate_without_an_id_is_refused(self):
        decide = lambda *a, **k: {"allowed": True, "approval_id": None, "reasons": []}
        with self.assertRaises(lanes.NotApproved):
            lanes.deepseek_approval("2026-W48", store=object(), rehearsal=True, decide=decide)


class AdapterErrors(unittest.TestCase):
    def test_a_judge_error_becomes_a_lane_error(self):
        from intel import judge as ijudge
        orig = ijudge.claude_json

        def boom(*a, **k):
            raise ijudge.JudgeError("claude returned nothing")
        ijudge.claude_json = boom
        try:
            with self.assertRaises(lanes.LaneError):
                lanes.claude_json("p", model="m", step="s", handle=None)
            from script import pipeline
            calls = []

            def fn():
                calls.append(1)
                return lanes.claude_json("p", model="m", step="s", handle=None)
            with self.assertRaises((lanes.LaneError, pipeline.StepError)):
                pipeline.retry(fn)
            self.assertGreater(len(calls), 1, "the failure is retried")
        finally:
            ijudge.claude_json = orig


if __name__ == "__main__":
    unittest.main()

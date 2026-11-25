"""E2 scene coverage uses complete mappings and three states, not a word count."""
from contextlib import ExitStack
from pathlib import Path
from unittest import mock
import unittest

from test_e2_evidence import e2, TempCase
from product import claimcheck, jevcheck, tick
from gate import identity


class ThreeStateCoverage(TempCase):
    def gate(self, *, states=("inbox-list", "thread-open", "draft-saved"),
             count=3, empty_format=None, missing_line=False, unknown_capture=False):
        scenes = {"formats": {fmt: {"scenes": [
            {"id": f"s{i:02d}-test", "headline": "A person approves.", "support": "SIMPLIFIED",
             "claims": ["C05"], "capture": states[i % len(states)], "dur": 1}
            for i in range(count)],
            "timeline": [{"id": f"s{i:02d}-test", "start": i} for i in range(count)]}
            for fmt in e2.FILMS}}
        if empty_format:
            scenes["formats"][empty_format] = {"scenes": [], "timeline": []}
        if unknown_capture:
            scenes["formats"]["16x9"]["scenes"][0]["capture"] = "uncaptured-state"
        table = "| C05 | Approval | proof | B01 | capture | yes |\n" + "".join(
            f"| {s['id']} | {fmt} | {field} | {s[field]} | C05 |\n"
            for fmt, doc in scenes["formats"].items() for s in doc["scenes"]
            for field in ("headline", "support")
            if not (missing_line and fmt == "16x9" and s["id"] == "s00-test" and field == "support"))
        bundle = {"version": "v1", "claims": [{"id": "C05", "lines": ["A person approves.", "SIMPLIFIED"]}]}
        digest = "0" * 64
        receipts = {"receipts": [{"state": state, "screenshot": "shot.png", "dom_text": "dom.txt",
                                  "screenshot_sha256": digest, "dom_sha256": digest,
                                  "build": {"served_build_id": "build", "next_build_id": "build"}}
                                 for state in states]}
        self.ctx.json = lambda path, default=None: (receipts if str(path).endswith("receipts.json") else
            scenes if str(path).endswith("scenes.json") else {"fixture": True})
        self.ctx.text = lambda path: table if str(path).endswith("claims.md") else "recreation invented Simplified:"
        self.ctx.sha = lambda path: digest
        self.ctx.jsonl = lambda path: []

        def command(argv, **kwargs):
            if argv[0] == "ffmpeg":
                Path(argv[-1]).write_bytes(b"temporary frame")
            return mock.Mock(ok=True, out="SIMPLIFIED" if argv[0] == e2.TESS else "Ran 100 tests", rc=0)

        with ExitStack() as stack:
            for target, name, value in (
                (e2, "receipt_ok", True), (claimcheck, "validate", []),
                (claimcheck, "bundle", bundle), (e2, "sol_verdicts", []),
                (e2, "claim_probabilities", []), (e2, "pair_probabilities", []),
                (e2, "fidelity_problems", []), (e2, "timeline_audio", []),
                (e2, "timeline_text", [("frame 1/1", "A person approves.\nSIMPLIFIED")]),
                (jevcheck, "validate", []),
                (e2.checklib, "tests_part", ("product tests", True, "fixture")),
                (identity, "load", {}), (tick, "verify", (True, "fixture")),
            ):
                stack.enter_context(mock.patch.object(target, name, return_value=value))
            stack.enter_context(mock.patch.object(self.ctx, "sh", side_effect=command))
            return e2.run(self.ctx)

    def test_three_states_and_eighteen_fully_mapped_lines_reach_human_wait(self):
        result = self.gate()
        self.assertFalse(result["passed"])
        self.assertTrue(result.get("waiting_on_person"), result)
        parts = [p for p in result["parts"] if "scenes.json has all three formats" in p["name"]]
        self.assertEqual(len(parts), 2)
        self.assertTrue(all(p["ok"] and "18 lines" in p["detail"] for p in parts))

    def test_two_states_fail_even_with_twenty_four_mapped_lines(self):
        result = self.gate(states=("inbox-list", "thread-open"), count=4)
        self.assertFalse(result["passed"])
        self.assertFalse(result.get("waiting_on_person"))

    def test_an_empty_format_fails_even_with_twenty_four_mapped_lines(self):
        result = self.gate(count=6, empty_format="1x1")
        self.assertFalse(result["passed"])
        self.assertFalse(result.get("waiting_on_person"))
        parts = [p for p in result["parts"] if "scenes.json has all three formats" in p["name"]]
        self.assertEqual(len(parts), 2)
        self.assertTrue(all(not p["ok"] for p in parts))

    def test_missing_line_mapping_still_fails(self):
        result = self.gate(missing_line=True)
        self.assertFalse(result["passed"])
        part = next(p for p in result["parts"] if p["name"].startswith("Sol (GPT"))
        self.assertFalse(part["ok"])
        self.assertIn("claims.md line table", part["detail"])

    def test_uncaptured_state_still_fails(self):
        result = self.gate(unknown_capture=True)
        self.assertFalse(result["passed"])
        self.assertFalse(result.get("waiting_on_person"))


if __name__ == "__main__":
    unittest.main()

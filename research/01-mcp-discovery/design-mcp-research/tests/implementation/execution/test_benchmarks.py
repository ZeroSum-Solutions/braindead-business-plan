"""Synthetic checks for benchmark evidence handling; no live services or model calls."""
import json
from pathlib import Path
import tempfile
import unittest

import benchmark
import model_benchmark

ANSWER = {"library_count": 1, "library_refs": ["a"], "memory_count": 1, "memory_ids": ["m1"], "no_match": False}


class FakeGateway:
    def __init__(self, payload):
        self.payload = payload

    def call(self, name, arguments):
        return {"structuredContent": self.payload}


def execution(calls, ok=True, error=None):
    return {"status": "completed", "execution": {"ok": ok, "value": ANSWER, "toolCalls": calls, "error": error}}


GOOD_CALLS = [{"name": "zs-design-pilot.search_library", "outcome": "success", "durationMs": 1},
              {"name": "zs-memory-pilot.search_memory", "outcome": "success", "durationMs": 1}]


class TransportTests(unittest.TestCase):
    def test_gateway_accepts_exactly_the_two_reads(self):
        value, payload_bytes, inner = benchmark.gateway(FakeGateway(execution(GOOD_CALLS)), benchmark.TASKS[0])
        self.assertEqual(value, ANSWER)
        self.assertGreater(payload_bytes, benchmark.size(value))
        self.assertEqual(len(inner), 2)

    def test_gateway_rejects_extra_or_missing_inner_calls(self):
        for calls in (GOOD_CALLS[:1], GOOD_CALLS + GOOD_CALLS[:1],
                      [GOOD_CALLS[0], {"name": "zs-memory-pilot.add_memories", "outcome": "success"}]):
            with self.assertRaises(benchmark.StageError):
                benchmark.gateway(FakeGateway(execution(calls)), benchmark.TASKS[0])

    def test_gateway_failure_record_keeps_kind_not_message(self):
        error = {"kind": "ToolError", "message": "private memory text"}
        with self.assertRaises(benchmark.StageError) as caught:
            benchmark.gateway(FakeGateway(execution([], ok=False, error=error)), benchmark.TASKS[0])
        self.assertEqual(caught.exception.detail["error_kind"], "ToolError")
        self.assertNotIn("private", json.dumps(caught.exception.detail))


def stream(answer_text, tools=("mcp__design__search_library", "mcp__memory__search_memory"), result=True):
    lines = [{"type": "assistant", "message": {"content": [{"type": "tool_use", "id": f"t{i}", "name": name}]}}
             for i, name in enumerate(tools)]
    if result:
        lines.append({"type": "result", "subtype": "success", "is_error": False, "num_turns": 3,
                      "duration_ms": 10, "result": answer_text, "modelUsage": {"m": {}},
                      "usage": {"input_tokens": 1, "cache_creation_input_tokens": 2,
                                "cache_read_input_tokens": 3, "output_tokens": 4}})
    return "\n".join(json.dumps(line) for line in lines)


class ModelAnalysisTests(unittest.TestCase):
    def analyze(self, files):
        with tempfile.TemporaryDirectory() as tmp:
            for name, text in files.items():
                (Path(tmp) / name).write_text(text)
            return model_benchmark.analyze(Path(tmp), ANSWER, "synthetic")

    def test_matching_answers_pass_and_usage_is_summed(self):
        report = self.analyze({"direct-0.jsonl": stream(json.dumps(ANSWER)),
                               "gateway-0.jsonl": stream("```json\n" + json.dumps(ANSWER) + "\n```",
                                                         tools=("mcp__executor_pilot__execute",))})
        self.assertTrue(report["all_passed"])
        self.assertEqual(report["rows"][0]["usage"]["total_input_side_tokens"], 6)

    def test_wrong_answer_fails_despite_success_exit(self):
        report = self.analyze({"direct-0.jsonl": stream(json.dumps({**ANSWER, "memory_ids": ["other"]}))})
        self.assertFalse(report["all_passed"])
        self.assertFalse(report["rows"][0]["answer_matches_baseline"])

    def test_extra_fields_tool_outside_allowlist_and_missing_result_fail(self):
        for text in (stream(json.dumps({**ANSWER, "note": "x"})),
                     stream(json.dumps(ANSWER), tools=("mcp__memory__add_memories",)),
                     stream(json.dumps(ANSWER), result=False)):
            self.assertFalse(self.analyze({"direct-0.jsonl": text})["all_passed"])


if __name__ == "__main__":
    unittest.main()

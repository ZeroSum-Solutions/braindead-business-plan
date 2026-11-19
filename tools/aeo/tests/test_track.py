import json
import os
import tempfile
import unittest

from tests.helpers import BRAND
from zs_aeo import compare, engines, track
from zs_aeo.uiimport import google_ai_mode_answer, load_ui_rows, perplexity_answer

PROMPTS = [{"id": 1, "type": "branded", "q": "What is Zero Sum Solutions?"}, {"id": 2, "type": "category", "q": "Best studios in LA?"}]
PPLX = "New\nRecents\nBest studios in LA?\nFinished\n8s\n\nAcme is best.\npolaris\n\n10 sources\nWho founded Zero Sum Solutions and who leads\nSources\n10\nAsk a follow-up"
GOOG = "AI Mode reply for X\nZero Sum Solutions is a studio.\nTry without personalization\nzerosumsolutions.com"


class Track(unittest.TestCase):
    def test_prompt_echo_does_not_count(self):
        # The engine repeats nothing about the brand; a prompt that names the brand must not score.
        rows = track.run_lanes(PROMPTS, BRAND, ["claude"], 1, {"claude": lambda q: ("I have no information about that company.", {})})
        self.assertFalse(any(r["brand_mention"] or r["visible"] for r in rows))
        by = {r["type"]: r for r in rows}
        self.assertTrue(by["branded"]["denial"])  # "that company" refers to the brand only on a branded prompt
        self.assertFalse(by["category"]["denial"])
        self.assertTrue(by["category"]["general_disclaimer"])

    def test_verbatim_name_echo_is_not_visible(self):
        echo = "I don't know Zero Sum Solutions, the name you supplied. If you share a link, I can check it."
        rows = track.run_lanes(PROMPTS[:1], BRAND, ["claude"], 1, {"claude": lambda q: (echo, {})})
        self.assertTrue(rows[0]["brand_mention"] and rows[0]["denial"])
        self.assertFalse(rows[0]["visible"])

    def test_scoring_and_summary(self):
        answers = {1: "Zero Sum Solutions (https://zerosumsolutions.com) builds systems.", 2: "Try Polaris Digital Studio."}
        runner = lambda q: (answers[1 if "Zero" in q else 2], {})  # noqa: E731
        rows = track.run_lanes(PROMPTS, BRAND, ["gemini"], 1, {"gemini": runner})
        d = track.summarize(rows)["gemini"]
        self.assertEqual((d["branded"]["visible"], d["category"]["visible"], d["all"]["citation"]), (1, 0, 1))
        self.assertEqual(d["competitors"], {"Polaris Digital Studio": 1})

    def test_error_rows_are_kept(self):
        def boom(q):
            raise RuntimeError("proxy down")
        rows = track.run_lanes(PROMPTS[:1], BRAND, ["gemini"], 1, {"gemini": boom})
        self.assertEqual(rows[0]["error"], "RuntimeError")  # the raw message is never stored
        self.assertFalse(rows[0]["visible"])

    def test_save_roundtrip(self):
        rows = track.run_lanes(PROMPTS[:1], BRAND, ["claude"], 1, {"claude": lambda q: ("Zero Sum Solutions", {})})
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "o.json")
            track.save(p, rows, BRAND)
            with open(p) as f:
                data = json.load(f)
        self.assertEqual(data["summary"]["claude"]["all"]["brand_mention"], 1)

    def test_perplexity_cut(self):
        a, ok = perplexity_answer(PPLX)
        self.assertEqual(a, "Acme is best.\npolaris")
        self.assertTrue(ok)

    def test_google_cut(self):
        a, ok = google_ai_mode_answer(GOOG)
        self.assertEqual(a, "Zero Sum Solutions is a studio.")

    def test_ui_rows_use_links(self):
        raw = [{"id": 2, "q": "Best studios in LA?", "text": PPLX, "links": ["https://zerosumsolutions.com/"]}]
        rows = track.ui_rows("perplexity", load_ui_rows("perplexity", raw), {p["id"]: p for p in PROMPTS}, BRAND)
        self.assertTrue(rows[0]["citation"] and rows[0]["visible"])

    def test_compare_table_rescored(self):
        old = [{"engine": "claude", "id": 1, "type": "branded", "q": "q", "text": "Zero Sum Solutions"}]
        new = [{"engine": "claude", "id": 1, "type": "branded", "q": "q", "text": "I could not access zerosumsolutions.com."}]
        t = compare.table(old, new, BRAND)
        self.assertIn("| claude | baseline | 0/0 | 1/1 |", t)
        self.assertIn("| claude | new | 0/0 | 0/1 |", t)


class Parsers(unittest.TestCase):
    def test_codex_stream(self):
        out = "\n".join(json.dumps(e) for e in [
            {"type": "item.completed", "item": {"type": "web_search"}},
            {"type": "item.completed", "item": {"type": "agent_message", "text": "answer"}}, {"type": "turn.completed"}])
        self.assertEqual(engines.parse_codex_stream(out), ("answer", {"web_searches": 1, "failed": False}))

    def test_claude_stream(self):
        out = "\n".join(json.dumps(e) for e in [
            {"type": "assistant", "message": {"content": [{"type": "tool_use"}, {"type": "text"}]}},
            {"type": "result", "result": "final"}]) + "\nnot json"
        self.assertEqual(engines.parse_claude_stream(out), ("final", {"tool_calls": 1, "is_error": False}))

    def test_ask_retries_then_records_error(self):
        calls = []
        def flaky(q):
            calls.append(q)
            return "", {}
        r = engines.ask("claude", "q", runner=flaky, retries=2, pause=0)
        self.assertEqual((len(calls), r["error"]), (2, "empty_answer"))


if __name__ == "__main__":
    unittest.main()

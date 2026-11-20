"""P09 review fixes: stale or partial Sol verdicts, and the UI capture import (one non-blank answer per prompt)."""
from __future__ import annotations

import copy
import json
import tempfile
import unittest
from pathlib import Path

from aeo import claimcheck, tracker

PROMPTS = {1: {"q": "a"}, 2: {"q": "b"}, 3: {"q": "c"}, 4: {"q": "d"}}


def page(claim="A.", quote="q"):
    return {"slug": "p", "claims": [{"id": "C1", "claim": claim, "evidence": [{"id": "E1", "url": "https://x.test/", "quote": quote}]}]}


def verdict(pg, v="supported", prompt=claimcheck.SOL_PROMPT):
    c = pg["claims"][0]
    return {"p": {"model": "m", "verdicts": {"C1": {"id": "C1", "verdict": v, "reason": "r"}},
                  "fingerprints": {"C1": claimcheck.sol_fingerprint(c, prompt)}}}


class SolVerdictsAreStrict(unittest.TestCase):
    def merged(self, pg, sol, p=0.9):
        return claimcheck.merge([pg], sol, {claimcheck.fingerprint(pg["claims"][0]): p})

    def test_supported_with_matching_fingerprint_and_jev_passes(self):
        pg = page()
        self.assertTrue(self.merged(pg, verdict(pg))["totals"]["pass"])

    def test_partial_fails(self):
        pg = page()
        doc = self.merged(pg, verdict(pg, "partial"))
        self.assertEqual(doc["pages"]["p"]["unsourced"], ["C1"])

    def test_unrecognised_verdict_fails(self):
        pg = page()
        self.assertEqual(self.merged(pg, verdict(pg, "mostly"))["pages"]["p"]["unsourced"], ["C1"])

    def test_changed_claim_reuses_no_old_verdict(self):
        old = page("A.")
        sol = verdict(old)
        new = page("A, and B.")
        doc = self.merged(new, sol)
        self.assertEqual(doc["pages"]["p"]["unsourced"], ["C1"])
        self.assertIn("stale", doc["pages"]["p"]["claims"][0]["problems"][0])

    def test_changed_evidence_or_prompt_retires_the_verdict(self):
        pg = page()
        sol = verdict(pg)
        self.assertEqual(self.merged(page(quote="other quote"), sol)["pages"]["p"]["unsourced"], ["C1"])
        self.assertEqual(claimcheck.merge([pg], sol, {claimcheck.fingerprint(pg["claims"][0]): 0.9}, "a different prompt")
                         ["pages"]["p"]["unsourced"], ["C1"])

    def test_verdict_without_fingerprint_is_stale(self):
        pg = page()
        sol = verdict(pg)
        sol["p"].pop("fingerprints")
        self.assertEqual(self.merged(pg, sol)["pages"]["p"]["unsourced"], ["C1"])

    def test_no_verdict_and_low_jev_fail(self):
        pg = page()
        self.assertEqual(self.merged(pg, {})["pages"]["p"]["unsourced"], ["C1"])
        self.assertEqual(self.merged(pg, verdict(pg), p=0.2)["pages"]["p"]["unsourced"], ["C1"])

    def test_email_covers_change_the_identity(self):
        pg = page()
        c2 = copy.deepcopy(pg)
        c2["claims"][0]["covers"] = ["The email says more than the claim."]
        self.assertNotEqual(claimcheck.fingerprint(pg["claims"][0]), claimcheck.fingerprint(c2["claims"][0]))
        self.assertNotEqual(claimcheck.sol_fingerprint(pg["claims"][0], "x"), claimcheck.sol_fingerprint(c2["claims"][0], "x"))

    def test_verdict_for_an_unasked_or_repeated_id_is_dropped(self):
        pg = page()
        arr = [{"id": "C1", "verdict": "supported"}, {"id": "C1", "verdict": "unsupported"}, {"id": "C9", "verdict": "supported"}]
        out = claimcheck.stamp_verdicts(pg, claimcheck.SOL_PROMPT, arr)
        self.assertEqual(out["verdicts"], {})


class UiCaptureImport(unittest.TestCase):
    def capture(self, results):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        f = Path(t.name) / "cap.json"
        f.write_text(json.dumps({"results": results}), encoding="utf-8")
        return f

    def test_one_answer_per_prompt_is_accepted(self):
        f = self.capture([{"id": i, "q": "q", "text": f"answer {i}"} for i in PROMPTS])
        got = tracker.import_capture(f, PROMPTS)
        self.assertEqual([r["id"] for r in got["answers"]], [1, 2, 3, 4])
        self.assertEqual(got["missing"], {})

    def test_blank_duplicate_and_absent_prompts_are_missing_not_scored(self):
        f = self.capture([{"id": 1, "q": "q", "text": "fine"},
                          {"id": 2, "q": "q", "text": "   "},
                          {"id": 3, "q": "q", "text": "one"}, {"id": 3, "q": "q", "text": "two"},
                          {"id": 99, "q": "q", "text": "not requested"}])
        got = tracker.import_capture(f, PROMPTS)
        self.assertEqual([r["id"] for r in got["answers"]], [1])
        self.assertEqual(sorted(got["missing"]), [2, 3, 4])
        self.assertIn("blank", got["missing"][2])
        self.assertIn("2 answers", got["missing"][3])
        self.assertIn("no answer", got["missing"][4])
        self.assertEqual(got["ignored_ids"], [99])

    def test_run_live_turns_a_bad_capture_into_missing_rows(self):
        from datetime import datetime, timezone
        f = self.capture([{"id": 1, "q": "q", "text": "   "}, {"id": 2, "q": "q", "text": "x"}, {"id": 2, "q": "q", "text": "y"}])
        obs = tracker.run_live(["google_ai_mode"], now=datetime(2026, 11, 19, tzinfo=timezone.utc), ui_files={"google_ai_mode": f},
                               prompt_ids=[1, 2, 3], log=lambda *_: None)
        self.assertEqual(sorted(str(o["prompt_id"]) for o in obs), ["1", "2", "3"])
        self.assertTrue(all(o["status"] == "missing" for o in obs), [(o["prompt_id"], o["status"]) for o in obs])
        out = tracker.summarize_observations(obs, ["google_ai_mode"])
        self.assertEqual(out["google_ai_mode"]["state"], "missing")
        self.assertEqual(out["google_ai_mode"]["observed"], 0)


class CrmPageSeparatesTheCallFromTheCheck(unittest.TestCase):
    def test_the_free_call_does_not_include_the_paid_check(self):
        from _lib import paths
        d = paths.DEFAULT_ROOT / "07-outputs" / "acceptance-01" / "aeo" / "pages" / "crm-booking-inside-tools-you-already-use"
        text = (d / "page.md").read_text(encoding="utf-8")
        self.assertNotIn("It includes five hours", text)
        # The page now lists the steps as a numbered list: step 1 is the free call, step 2 the read-only
        # check, and the page says the check is paid (so the free call does not include it).
        for name in ("page.md", "claims.md", "index.html"):
            got = (d / name).read_text(encoding="utf-8")
            self.assertIn("free 30-minute call with Devin", got, name)
            self.assertIn("The read-only check is paid at signing and counts toward the fee", got, name)


if __name__ == "__main__":
    unittest.main()

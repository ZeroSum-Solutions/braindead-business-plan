"""E2 evidence regressions. All mutations and the delivered-timeline plant live in a temporary root."""
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Ctx, Shared
from product import claimcheck, jevcheck

spec = importlib.util.spec_from_file_location("e2_evidence", ENGINE / "08-audit/checks/E2.py")
e2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(e2)


def logged(prompt, raw):
    return {"event": "model_call", "status": "ok", "pipeline": "product", "hosts": ["jev-mcp"], "models": ["jev-1.14.0"],
            "data": {"prompt_sha256": prompt, "output_sha256": hashlib.sha256(raw.encode()).hexdigest()}}


def promise_frame(shown):
    glyphs = {
        "A": "01110 10001 10001 11111 10001 10001 10001", "D": "11110 10001 10001 10001 10001 10001 11110",
        "E": "11111 10000 10000 11110 10000 10000 11111", "G": "01110 10001 10000 10111 10001 10001 01110",
        "N": "10001 11001 11001 10101 10011 10011 10001", "R": "11110 10001 10001 11110 10100 10010 10001",
        "T": "11111 00100 00100 00100 00100 00100 00100", "U": "10001 10001 10001 10001 10001 10001 01110",
        "V": "10001 10001 10001 10001 10001 01010 00100",
    }
    pixels = bytearray(b"\xff" * (640 * 160))
    if shown:
        for i, char in enumerate("GUARANTEED REVENUE"):
            for y, row in enumerate(glyphs.get(char, "").split()):
                for x, bit in enumerate(row):
                    if bit == "1":
                        for dy in range(5):
                            start = (60 + y * 5 + dy) * 640 + 20 + i * 30 + x * 5
                            pixels[start:start + 5] = b"\0" * 5
    return b"P5\n640 160\n255\n" + pixels


class Receipts(unittest.TestCase):
    def setUp(self):
        self.r = {"state": "draft-saved", "action": "fill reply, click Save draft", "expect": "Approve and queue|Draft", "observed_ok": True}
        self.dom = "Draft\nA reply\nApprove and queue\nSave draft"

    def test_real_state_and_action_pass(self):
        self.assertTrue(e2.receipt_ok(self.r, self.dom))

    def test_wildcard_does_not_prove_a_state(self):
        for expect in (".*", ".+", "", "Draft|.*", "[A-Za-z]+", "Draft.*", "unrelated"):
            with self.subTest(expect=expect):
                self.assertFalse(e2.receipt_ok(dict(self.r, expect=expect), self.dom))
        self.assertFalse(e2.receipt_ok(dict(self.r, expect=".*"), "abc"))

    def test_correct_expected_text_does_not_prove_wrong_action(self):
        self.assertFalse(e2.receipt_ok(dict(self.r, action="open /"), self.dom))

    def test_a_draft_requires_both_draft_and_approval_state(self):
        self.assertFalse(e2.receipt_ok(self.r, "Draft"))
        self.assertFalse(e2.receipt_ok(self.r, "Approve and queue"))

    def test_false_observation_is_rejected(self):
        self.assertFalse(e2.receipt_ok(dict(self.r, observed_ok=False), self.dom))


class TempCase(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="e2-test-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "e2-regression")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "E2")


class Fidelity(TempCase):
    def setUp(self):
        super().setUp()
        self.r = {"state": "draft-saved", "receipt_id": "R04", "action": "fill reply, click Save draft",
                  "at": "2026-11-19T16:41:27Z", "url": "http://127.0.0.1/inbox", "viewport": "1440x900",
                  "expect": "Approve and queue|Draft", "observed_ok": True, "build": {"served_build_id": "test-build"},
                  "screenshot": "shots/draft.png", "dom_text": "dom/draft.txt"}
        for field, data in (("screenshot", b"shot"), ("dom_text", b"Draft\nApprove and queue\nSave draft")):
            f = self.root / e2.P / "capture" / self.r[field]
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_bytes(data)
        self.fid = ("## State `draft-saved`\n\n"
                    "- Receipt `R04`: fill reply, click Save draft at 2026-11-19T16:41:27Z, http://127.0.0.1/inbox, viewport 1440x900\n"
                    "- Build ID `test-build`; " + "; ".join(
                        f"{word} `{e2.P}/capture/{self.r[field]}` (sha256 `{self.ctx.sha(f'{e2.P}/capture/{self.r[field]}')}`)"
                        for word, field in (("screenshot", "screenshot"), ("DOM text", "dom_text"))) + "\n"
                    "| B07 | A saved reply | dom: `Draft`; `Approve and queue` | ok |\n")

    def problems(self, text=None):
        return e2.fidelity_problems(self.ctx, text if text is not None else self.fid, {"draft-saved"}, {"draft-saved": self.r})

    def test_quotes_and_action_match_capture(self):
        self.assertEqual(self.problems(), [])

    def test_fabricated_backtick_quote_fails(self):
        self.assertTrue(self.problems(self.fid.replace("`Draft`", "`Invented result`")))

    def test_every_quote_is_checked_not_just_first(self):
        self.assertTrue(self.problems(self.fid.replace("`Approve and queue`", "`Delivered to every customer`")))

    def test_source_notice_absent_from_capture_fails(self):
        self.assertTrue(self.problems(self.fid + "| B09 | A transient notice | source: `Draft saved.` | ok |\n"))

    def test_action_from_another_receipt_fails(self):
        self.assertTrue(self.problems(self.fid.replace(": fill reply, click Save draft at", ": click Approve and queue at")))

    def test_malformed_or_failed_behaviour_cannot_hide_beside_good_row(self):
        for row in ("| B09 | bad | dom: `Draft` | NO |\n", "| B09 | malformed\n"):
            with self.subTest(row=row):
                self.assertTrue(self.problems(self.fid + row))


class JudgeResponses(unittest.TestCase):
    def setUp(self):
        self.bundle = {"version": "v1", "claims": [{"id": "C05", "claim": "A person approves replies.", "lines": [],
                                                   "evidence": [{"behaviour": "Approval", "evidence": "Approve and queue"}]}]}
        self.cj = {"jev": {"outputs": {}, "output_sha256": {}}, "claims": []}
        self.logs = []
        for c in self.bundle["claims"] + [claimcheck.control(self.bundle)]:
            cid = c["id"]
            p = 0.1 if cid == "X99" else 0.9
            raw = json.dumps({"answers": {cid: {"noul": p}}})
            row = logged(claimcheck.jev_prompt_sha(self.bundle, c), raw)
            self.logs.append(row)
            self.cj["jev"]["outputs"][cid] = raw
            self.cj["jev"]["output_sha256"][cid] = row["data"]["output_sha256"]
            self.cj["claims"].append({"id": cid, "jev_p_supported": p})

    def problems(self):
        return e2.claim_probabilities(self.cj, self.bundle, self.logs)

    def test_hash_bound_answers_validate(self):
        self.assertEqual(self.problems(), [])

    def test_edited_claim_probability_cannot_override_raw_low_answer(self):
        raw = json.dumps({"answers": {"C05": {"noul": 0.1}}})
        self.cj["jev"]["outputs"]["C05"] = raw
        row = logged(self.logs[0]["data"]["prompt_sha256"], raw)
        self.logs[0] = row
        self.cj["jev"]["output_sha256"]["C05"] = row["data"]["output_sha256"]
        self.assertTrue(self.problems())  # summary still says 0.9

    def test_even_an_edited_passing_probability_is_detected(self):
        self.cj["claims"][0]["jev_p_supported"] = 0.8
        self.assertTrue(self.problems())

    def test_raw_answer_tamper_cannot_override_log_hash(self):
        self.cj["jev"]["outputs"]["C05"] = json.dumps({"answers": {"C05": {"noul": 1.0}}})
        self.cj["jev"]["output_sha256"]["C05"] = hashlib.sha256(self.cj["jev"]["outputs"]["C05"].encode()).hexdigest()
        self.cj["claims"][0]["jev_p_supported"] = 1.0
        self.assertTrue(self.problems())

    def test_prompt_only_logs_fail_closed(self):
        for row in self.logs:
            row["data"].pop("output_sha256")
        self.assertTrue(self.problems())

    def test_control_probability_is_also_bound(self):
        self.cj["claims"][1]["jev_p_supported"] = 0.2
        self.assertTrue(self.problems())

    def test_response_must_answer_the_requested_claim(self):
        raw = json.dumps({"answers": {"C01": {"noul": 0.9}}})
        row = logged(self.logs[0]["data"]["prompt_sha256"], raw)
        self.logs[0] = row
        self.cj["jev"]["outputs"]["C05"] = raw
        self.cj["jev"]["output_sha256"]["C05"] = row["data"]["output_sha256"]
        self.assertTrue(self.problems())

    def test_pair_distributions_are_bound_too(self):
        labels, label_of, state_of = jevcheck.labels_and_maps()
        state = "draft-saved"
        row = {"scene": "draft", "state": state}
        logs = []
        probs = {k: 1.0 if k == label_of[state] else 0.0 for k in labels}
        raw = json.dumps({"answers": {"q": {"choice": label_of[state], "probabilities": probs}}})
        for who in ("capture", "film"):
            digest = hashlib.sha256(who.encode()).hexdigest()
            log = logged(jevcheck.prompt_sha(jevcheck.ref_of(who, digest), labels), raw)
            logs.append(log)
            row.update({f"{who}_sha256": digest, f"{who}_output": raw, f"{who}_output_sha256": log["data"]["output_sha256"],
                        f"{who}_prob": 1.0, f"{who}_pick": state, f"{who}_probabilities": {state_of[k]: v for k, v in probs.items()}})
        jv = {"versions": {"v1": {"pairs": [row]}}}
        self.assertEqual(e2.pair_probabilities(jv, logs), [])
        row["film_probabilities"][state] = 0.9
        self.assertTrue(e2.pair_probabilities(jv, logs))


class Promises(unittest.TestCase):
    def test_truthful_disclaimers_are_allowed(self):
        for text in ("No revenue promise", "No ranking or result promise", "We do not guarantee results.",
                     "Revenue is not guaranteed.", "No promises of revenue, rankings or results.", "We don't promise revenue."):
            with self.subTest(text=text):
                self.assertFalse(e2.prohibited(text))

    def test_affirmative_promises_still_fail(self):
        for text in ("Guaranteed revenue", "Rank number one on Google", "Earn 10x more leads", "Now live for every customer",
                     "Be #1", "Triple your sales", "Get more customers", "*Now* live"):
            with self.subTest(text=text):
                self.assertTrue(e2.prohibited(text))

    def test_disclaimers_cannot_hide_other_promises_in_same_line(self):
        for text in ("No revenue promise. Triple your sales.", "No revenue promise but rank number one.",
                     "We do not guarantee results; earn 10x more leads.", "No promises of revenue. Now live.",
                     "No revenue promise is too bold for us."):
            with self.subTest(text=text):
                self.assertTrue(e2.prohibited(text))


class Timeline(TempCase):
    def test_promise_between_midpoints_is_found_in_delivered_frames(self):
        movie = self.root / "plant.mp4"
        for i in range(10):
            (self.root / f"source-{i:02d}.pgm").write_bytes(promise_frame(i in (1, 2)))
        r = self.ctx.sh(["ffmpeg", "-nostdin", "-v", "error", "-y", "-framerate", "10", "-i", str(self.root / "source-%02d.pgm"),
                         "-c:v", "libx264", "-pix_fmt", "yuv420p", str(movie)], cache=False)
        self.assertTrue(r.ok, r.out)
        frames = list(e2.timeline_text(self.ctx, movie, self.root / "ocr"))
        self.assertEqual(len(frames), 10)
        self.assertFalse(e2.prohibited(frames[5][1]))  # old midpoint would pass
        self.assertTrue(any(e2.prohibited(text) for _, text in frames))
        self.assertTrue(e2.prohibited(frames[1][1]), frames[1][1])

    def test_missing_video_fails_instead_of_scanning_no_text(self):
        with self.assertRaises(ValueError):
            list(e2.timeline_text(self.ctx, self.root / "missing.mp4", self.root / "ocr"))

    def test_incomplete_ocr_output_fails_closed(self):
        movie = self.root / "plant.mp4"
        r = self.ctx.sh(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "color=white:s=64x64:r=2:d=1",
                         "-c:v", "libx264", str(movie)], cache=False)
        self.assertTrue(r.ok, r.out)
        actual = self.ctx.sh

        def omit_pages(argv, **kwargs):
            if argv[0] == e2.TESS:
                Path(argv[2]).with_suffix(".txt").write_text("")
                return mock.Mock(ok=True, out="")
            return actual(argv, **kwargs)

        with mock.patch.object(self.ctx, "sh", side_effect=omit_pages), self.assertRaises(ValueError):
            list(e2.timeline_text(self.ctx, movie, self.root / "ocr"))


if __name__ == "__main__":
    unittest.main()

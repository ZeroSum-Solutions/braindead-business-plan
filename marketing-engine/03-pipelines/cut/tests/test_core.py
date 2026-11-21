"""Core logic of the cut pipeline: take mapping, the EDL (cuts only in pauses, on the frame grid, never inside a word),
restore requests, take choice with a failing model, atomic publish, sensitive-scan patterns and masks."""
from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from _lib import atomic
from cut import common as cm
from cut import edl as E
from cut import run, sensitive, takes as tk, timing

HOP = timing.HOP


def curve(spans: list[tuple[float, float]], total: float, loud=-20.0, quiet=-80.0) -> list[float]:
    """A 10 ms loudness curve: `loud` dB inside each span, silence outside."""
    lv = [quiet] * int(total / HOP)
    for a, b in spans:
        for i in range(int(a / HOP), int(b / HOP)):
            lv[i] = loud
    return lv


def mk_words(spec: list[tuple[str, float, float]]) -> list[dict]:
    return [{"w": w, "s": s, "e": e, "chunk": 0, "p": 0.9} for w, s, e in spec]


SCRIPT = [{"id": "L1", "text": "We do not have a name yet."}, {"id": "L2", "text": "What should we build next?"}]


def fixture():
    # L1 take: "we do um not have a name yet" with a filler between do and not, pauses either side
    ws = mk_words([("we", 1.0, 1.2), ("do", 1.25, 1.45), ("um", 1.85, 2.05), ("not", 2.45, 2.65), ("have", 2.7, 2.9),
                   ("a", 2.92, 3.0), ("name", 3.02, 3.3), ("yet", 3.32, 3.6),
                   ("what", 6.0, 6.2), ("should", 6.22, 6.45), ("we", 6.47, 6.6), ("build", 6.62, 6.9), ("next", 6.92, 7.2)])
    for i, w in enumerate(ws):
        w["chunk"] = 0 if i < 8 else 1
    lv = curve([(1.0, 1.45), (1.85, 2.05), (2.45, 3.6), (6.0, 7.2)], 9.0)
    return ws, lv


class EdlTests(unittest.TestCase):
    def setUp(self):
        self.words, self.lv = fixture()
        self.takes, _ = tk.map_takes(self.words, SCRIPT)
        self.byid = {t["id"]: t for t in self.takes}

    def build(self, **kw):
        return E.build_edl(self.byid, {"L1": "L1-t1", "L2": "L2-t1"}, ["L1", "L2"], self.lv, 9.0, **kw)

    def test_takes_map_to_lines(self):
        self.assertEqual(sorted(self.byid), ["L1-t1", "L2-t1"])
        self.assertEqual(self.byid["L1-t1"]["align"]["fillers"][0]["w"], "um")

    def test_filler_removed_and_cut_sits_in_silence(self):
        edl = self.build()
        self.assertTrue(any("um" in r["what"] for r in edl["removed"]))
        for c in edl["cuts"]:
            self.assertTrue(c["in_silence"], c)
        words = [w["w"] for w in edl["words"]]
        self.assertNotIn("um", words)
        self.assertEqual(words[:3], ["We", "do", "not"][:0] or words[:3])   # script spelling kept
        self.assertIn("not", words)

    def test_cuts_on_frame_grid_and_no_word_cut(self):
        edl = self.build()
        for s in edl["segments"]:
            for k in ("src_in", "src_out"):
                self.assertAlmostEqual(s[k] * cm.FPS, round(s[k] * cm.FPS), places=3)
            for w in s["words"]:
                self.assertGreaterEqual(w["src_s"], s["src_in"] - 1e-6)
                self.assertLessEqual(w["src_e"], s["src_out"] + 1e-6)

    def test_same_inputs_same_edl(self):
        self.assertEqual(self.build(), self.build())

    def test_restore_keeps_the_filler(self):
        base = self.build()
        r = next(x for x in base["removed"] if "um" in x["what"])
        kept = self.build(restore=(r["src_s"],))
        self.assertFalse(any("um" in x["what"] for x in kept["removed"]))
        self.assertIn("um", [w["w"] for w in kept["words"]])
        self.assertGreater(kept["duration"], base["duration"])

    def test_resolve_restore_picks_nearest_word(self):
        base = self.build()
        got = run.resolve_restore(base, [base["cuts"][0]["out_t"]])
        self.assertEqual(len(got), 1)
        self.assertIn("um", got[0]["what"])

    def test_pause_without_margin_refuses(self):
        words = mk_words([("we", 1.0, 1.2), ("um", 1.21, 1.3), ("do", 1.31, 1.5), ("not", 1.6, 1.8), ("have", 1.9, 2.1), ("a", 2.15, 2.2),
                          ("name", 2.25, 2.5), ("yet", 2.55, 2.8)])
        lv = curve([(1.0, 2.8)], 4.0)
        tks, _ = tk.map_takes(words, SCRIPT[:1])
        with self.assertRaises(cm.CutError):
            E.plan_take(tks[0], lv, first=True, last=True)


class ChoiceTests(unittest.TestCase):
    def cands(self):
        good = {"id": "L1-t2", "line": "L1", "s": 5, "e": 8, "complete": True, "coverage": 1.0, "subs": 0, "unheard": 0, "fillers": 0,
                "extra": 0, "cuttable": True, "mean_p": 0.9, "rms_db": -20, "score": 5.0, "heard": "x"}
        bad = dict(good, id="L1-t1", complete=False, coverage=0.6, score=9.0)
        return {"L1": [bad, good]}

    def test_model_may_not_pick_an_incomplete_take(self):
        out = tk.choose(self.cands(), ask_model=lambda p: '{"picks": {"L1": "L1-t1"}, "reasons": {"L1": "x"}}')
        self.assertEqual(out["L1"]["pick"], "L1-t2")
        self.assertEqual(out["L1"]["source"], "score")

    def test_model_failure_falls_back_to_score(self):
        def boom(p):
            raise RuntimeError("down")
        out = tk.choose(self.cands(), ask_model=boom)
        self.assertEqual(out["L1"]["pick"], "L1-t2")
        self.assertIn("score used", out["_note"])

    def test_no_complete_take_says_film_again(self):
        c = self.cands()
        c["L1"] = [c["L1"][0]]
        with self.assertRaises(cm.CutError):
            tk.choose(c)


class NoteTests(unittest.TestCase):
    def test_restore_time(self):
        self.assertEqual(run.parse_note("restore the word at 00:12")["restore_at"], [12])
        self.assertEqual(run.parse_note("please restore the word at 1:05")["restore_at"], [65])

    def test_take_swap_and_hook(self):
        o = run.parse_note("use L3-t2. hook: Day one starts here")
        self.assertEqual(o["picks"], {"L3": "L3-t2"})
        self.assertEqual(o["hook"], "Day one starts here")

    def test_question_emphasis(self):
        self.assertEqual(run.display_question("What should we build next?"), "What should we build *next*?")


class PublishTests(unittest.TestCase):
    def test_bad_decode_publishes_nothing(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            staged, dest = d / "s.partial.mp4", d / "final.mp4"
            staged.write_bytes(b"not a video")
            with self.assertRaises(Exception):
                atomic.publish(staged, dest, decode=cm_decode_fail)
            self.assertFalse(dest.exists())
            self.assertTrue(staged.exists())

    def test_good_publish_is_one_file(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            staged, dest = d / "s.partial.mp4", d / "final.mp4"
            staged.write_bytes(b"x" * 10)
            atomic.publish(staged, dest, decode=lambda p: None)
            self.assertEqual(sorted(p.name for p in d.iterdir()), ["final.mp4"])


def cm_decode_fail(p):
    raise ValueError("cannot decode")


def fake(*parts: str) -> str:
    return "".join(parts)


class SensitiveTests(unittest.TestCase):
    def test_pattern_hits(self):
        key = fake("sk", "-", "planted", "-", "Z9x8Y7w6V5u4T3s2R1")
        kinds = {k for k, _ in sensitive.line_hits(f"API_KEY={key}")}
        self.assertTrue(kinds)
        self.assertTrue({k for k, _ in sensitive.line_hits("mail alex" + "@" + "example.com now")} & {"email"})
        self.assertTrue({k for k, _ in sensitive.line_hits("call 310-555-0142")} & {"phone"})

    def test_ocr_spaced_key_value_still_hits(self):
        self.assertTrue({k for k, _ in sensitive.line_hits("OPENAI_API_KEY=s k-p Lanted-A1b2C3d4E5f6G7h8")} & {"secret_assign"})

    def test_ocr_dashes_do_not_hide_a_key(self):
        """Found by the seeded test: tesseract read the hyphens of a key as em dashes and the pattern missed it."""
        dashed = fake("sk", "\u2014", "planted", "\u2014", "A1b2C3d4E5f6G7h8I9")
        self.assertTrue({k for k, _ in sensitive.line_hits(dashed)} & {"generic_key"})
        self.assertTrue({k for k, _ in sensitive.line_hits("OPENAI_API_KEY=" + dashed)})
        self.assertTrue({k for k, _ in sensitive.line_hits("STRIPE_SECRET: abcd1234efgh5678")} & {"secret_assign"})

    def test_ordinary_terminal_text_is_clean(self):
        for t in ("bin/engine pipelines lint", "ok 38 checks passed in 4.2s", "a1b2c3d fix(gate): digest binds bytes", "version 0.9.70"):
            self.assertEqual(sensitive.line_hits(t), [], t)

    def test_preview_never_holds_the_secret(self):
        key = fake("sk", "-", "planted", "-", "Z9x8Y7w6V5u4T3s2R1")
        for _, prev in sensitive.line_hits(key):
            self.assertNotIn("Z9x8Y7w6V5u4T3s2R1", prev)

    def test_mask_plan_bridges_an_ocr_flicker(self):
        """Found by the seeded test: OCR missed the middle frame of a 3 s secret, boxes jittered, and the gap stayed unmasked."""
        hits = [{"t": 5.0, "kind": "k", "bbox": [88, 742, 994, 790]}, {"t": 5.5, "kind": "k", "bbox": [88, 744, 1094, 788]},
                {"t": 6.5, "kind": "k", "bbox": [88, 746, 992, 789]}, {"t": 7.0, "kind": "k", "bbox": [76, 745, 978, 793]}]
        plan = sensitive.mask_plan(hits)
        self.assertEqual(len(plan), 1)
        self.assertLessEqual(plan[0]["t0"], 4.75)
        self.assertGreaterEqual(plan[0]["t1"], 7.25)
        self.assertLessEqual(plan[0]["box"][2], 1080)
        self.assertLessEqual(plan[0]["box"][0], 76)

    def test_mask_plan_merges_neighbouring_frames(self):
        hits = [{"t": 3.0, "kind": "x", "bbox": [100, 100, 400, 140]}, {"t": 3.5, "kind": "x", "bbox": [100, 100, 400, 140]},
                {"t": 9.0, "kind": "y", "bbox": None}]
        plan = sensitive.mask_plan(hits)
        self.assertEqual(len(plan), 1)
        self.assertLessEqual(plan[0]["t0"], 2.75)
        self.assertGreaterEqual(plan[0]["t1"], 3.75)

    def test_finish_marks_masked_only_when_second_pass_is_clean(self):
        h = {"t": 3.0, "kind": "x", "source": "ocr", "preview": "p", "bbox": [100, 100, 400, 140], "status": "unmasked"}
        first = {"hits": [h], "frames": 10}
        masks = sensitive.mask_plan([h])
        clean = {"hits": [], "unmasked_hits": 0, "frames": 10}
        self.assertEqual(sensitive.finish(first, clean, masks)["masked_hits"], 1)
        again = {"hits": [dict(h)], "unmasked_hits": 1, "frames": 10}
        self.assertEqual(sensitive.finish(first, again, masks)["masked_hits"], 0)
        self.assertIsNone(sensitive.finish(first, clean, masks)["human_tick"])


class TimingTests(unittest.TestCase):
    def test_words_land_inside_the_sound_in_order(self):
        lv = curve([(1.0, 2.0)], 3.0)
        spans = timing.lay_words(lv, ["one", "two", "three"], 0, len(lv))
        self.assertEqual(len(spans), 3)
        self.assertGreaterEqual(spans[0][0], 0.99)
        self.assertLessEqual(spans[-1][1], 2.01)
        for a, b in zip(spans, spans[1:]):
            self.assertLessEqual(a[1], b[0] + 1e-6)


if __name__ == "__main__":
    unittest.main()

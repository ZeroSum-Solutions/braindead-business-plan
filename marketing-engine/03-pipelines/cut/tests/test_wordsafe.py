"""Word-safe cuts (Devin, 2026-11-20: "it would make more sense if the last word was finished"). Phone footage has a
room floor near -50 dBFS and word ends that the aligner places early; every cut must still land after the word's sound
ends, never pull in the next word, and QC must see a cut that is not quiet."""
from __future__ import annotations

import random
import unittest

from cut import edl as E
from cut import takes as tk
from cut import timing
from cut import wordsafe as W

HOP = timing.HOP


def phone_curve(spans, total, loud=-22.0, floor=-51.0, jitter=2.5, seed=7):
    """A noisy phone room: the floor wobbles around -51 dBFS, so it is often above -48. Speech is `loud`."""
    rnd = random.Random(seed)
    lv = [floor + rnd.uniform(-jitter, jitter) for _ in range(int(total / HOP))]
    for a, b in spans:
        for i in range(int(a / HOP), int(b / HOP)):
            lv[i] = loud
    return lv


def words(spec):
    return [{"w": w, "s": s, "e": e, "chunk": 0, "p": 0.9} for w, s, e in spec]


SCRIPT = [{"id": "L1", "text": "Wish me luck."}, {"id": "L2", "text": "We will see."}]


class Threshold(unittest.TestCase):
    def test_quiet_room_keeps_minus_48(self):
        self.assertEqual(W.threshold([-80.0] * 500 + [-20.0] * 100), -48.0)

    def test_noisy_room_uses_floor_plus_6(self):
        t = W.threshold(phone_curve([(1, 2)], 5))
        self.assertGreater(t, -48.0)
        self.assertLessEqual(t, -40.0)


class EdlWordEnd(unittest.TestCase):
    def setUp(self):
        # the aligner ends "luck" at 1.70 but its sound runs to 2.05 (a long release); "um" follows at 2.40, then L2
        self.ws = words([("wish", 1.0, 1.2), ("me", 1.25, 1.4), ("luck", 1.45, 1.70), ("um", 2.40, 2.55),
                         ("we", 5.0, 5.15), ("will", 5.2, 5.4), ("see", 5.45, 5.7)])
        for i, w in enumerate(self.ws):
            w["chunk"] = 0 if i < 4 else 1
        self.lv = phone_curve([(1.0, 1.4), (1.45, 2.05), (2.40, 2.55), (5.0, 5.7)], 8.0)
        takes, _ = tk.map_takes(self.ws, SCRIPT)
        self.byid = {t["id"]: t for t in takes}

    def build(self, **kw):
        return E.build_edl(self.byid, {"L1": "L1-t1", "L2": "L2-t1"}, ["L1", "L2"], self.lv, 8.0, **kw)

    def test_out_point_waits_for_the_word_to_finish(self):
        edl = self.build()
        seg = edl["segments"][0]
        self.assertGreaterEqual(seg["src_out"], 2.05)   # after the real sound, not the aligner's end
        self.assertLess(seg["src_out"], 2.40)                                # and before "um" starts
        self.assertTrue(all(c["in_silence"] for c in edl["cuts"]), edl["cuts"])
        self.assertIn("word_safe", edl["settings"])

    def test_in_point_keeps_a_soft_onset(self):
        edl = self.build()
        seg = edl["segments"][1]                                             # "we" aligned at 5.0; its soft start is earlier
        self.assertLessEqual(seg["src_in"], 5.0 - E.ONSET_LEAD + 1e-6)

    def test_old_rule_still_replays(self):
        edl = self.build(word_safe=False)
        self.assertNotIn("word_safe", edl["settings"])
        self.assertLess(edl["segments"][0]["src_out"], 2.05)                 # the fault Devin heard: "luck" clipped

    def test_no_quiet_point_is_reported_not_hidden(self):
        lv = list(self.lv)
        for i in range(int(1.4 / HOP), int(5.0 / HOP)):                      # voice everywhere between the lines
            lv[i] = -30.0
        edl = E.build_edl(self.byid, {"L1": "L1-t1", "L2": "L2-t1"}, ["L1", "L2"], lv, 8.0)
        self.assertFalse(all(c["in_silence"] for c in edl["cuts"]))


class LongChunk(unittest.TestCase):
    def test_a_chunk_past_whisper_window_splits_at_the_quietest_point(self):
        lv = [-25.0] * 3200                                  # 32 s of tight-cut speech, no 0.35 s pause
        for i in range(1500, 1506):
            lv[i] = -44.0                                    # one short dip between two words
        parts = timing.split_long([(0, 3200)], lv)
        self.assertEqual(len(parts), 2)
        self.assertTrue(all(b - a <= timing.MAX_CHUNK_S / HOP for a, b in parts))
        self.assertTrue(1500 <= parts[0][1] <= 1506)

    def test_short_chunks_stay_as_they_are(self):
        self.assertEqual(timing.split_long([(0, 100), (200, 2400)], [-25.0] * 2400), [(0, 100), (200, 2400)])


class RangeSnap(unittest.TestCase):
    lv = phone_curve([(1.0, 1.5), (1.62, 2.30), (2.70, 3.2)], 6.0)
    thr = W.threshold(lv)

    def test_end_inside_a_word_lets_it_finish(self):
        r = W.snap_range(self.lv, 0.5, 2.0, 6.0, self.thr)                   # asked end in the word 1.62-2.30
        self.assertTrue(r["b_quiet"])
        self.assertGreaterEqual(r["b"], 2.30)
        self.assertLess(r["b"], 2.70)                                        # the next word stays out

    def test_end_as_a_word_starts_moves_back(self):
        r = W.snap_range(self.lv, 0.5, 2.75, 6.0, self.thr)                  # word 2.70 only just began: left-out part
        self.assertTrue(r["b_quiet"])
        self.assertLessEqual(r["b"], 2.70)
        self.assertGreaterEqual(r["b"], 2.30)

    def test_start_inside_a_word_keeps_its_onset(self):
        r = W.snap_range(self.lv, 1.75, 3.5, 6.0, self.thr)                  # asked start inside 1.62-2.30
        self.assertTrue(r["a_quiet"])
        self.assertLessEqual(r["a"], 1.62)
        self.assertGreaterEqual(r["a"], 1.5)

    def test_connected_speech_uses_the_gap_between_words(self):
        lv = phone_curve([(1.0, 1.50), (1.57, 2.30), (2.37, 3.5)], 6.0)  # 70 ms gaps, no full pause
        for i in range(int(1.50 / HOP), int(1.57 / HOP)):
            lv[i] = -45.0                                                # a word gap sits well above the floor
        r = W.snap_range(lv, 0.5, 1.40, 6.0, W.threshold(lv))
        self.assertEqual(r["b_quiet"], "word-gap")
        self.assertGreaterEqual(r["b"], 1.50)
        self.assertLessEqual(r["b"], 1.57)

    def test_quiet_edges_do_not_move(self):
        r = W.snap_range(self.lv, 0.5, 2.5, 6.0, self.thr)
        self.assertEqual(r["moved"], [0.0, 0.0])


if __name__ == "__main__":
    unittest.main()

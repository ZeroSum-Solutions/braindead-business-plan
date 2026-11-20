"""Real-footage support in the cut pipeline: named lanes keep real packs apart from the acceptance rehearsal, local-only
runs never send a frame to the Jev API, and `cut assemble` / `cut script` refuse bad input."""
from __future__ import annotations

import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from cut import assemble as A
from cut import common as cm
from cut import sensitive
from cut import takes as tk


class LaneTests(unittest.TestCase):
    def test_no_lane_keeps_the_acceptance_paths(self):
        root = Path("/x")
        with mock.patch.dict(os.environ, {cm.LANE_ENV: ""}):
            self.assertIsNone(cm.lane())
            self.assertEqual(cm.raw_dir(1, root), root / "assets/raw/day-01")
            self.assertEqual(cm.work_dir(1, 2, root), root / "assets/renders/day-01/v2")
            self.assertEqual(cm.pack_dir(1, 2, root), root / "07-outputs/acceptance-01/day01/v2")

    def test_named_lane_moves_every_path(self):
        root = Path("/x")
        with mock.patch.dict(os.environ, {cm.LANE_ENV: "real-footage"}):
            self.assertEqual(cm.raw_dir(1, root), root / "assets/raw/real-footage/day-01")
            self.assertEqual(cm.work_dir(1, 1, root), root / "assets/renders/real-footage/day-01/v1")
            self.assertEqual(cm.pack_dir(1, 1, root), root / "07-outputs/real-footage/day01/v1")

    def test_bad_lane_names_are_refused(self):
        for bad in ("../x", "Real", "a b", "-x", "x" * 41):
            with mock.patch.dict(os.environ, {cm.LANE_ENV: bad}):
                with self.assertRaises(cm.CutError):
                    cm.lane()


class LocalOnlyTests(unittest.TestCase):
    def test_local_only_refuses_an_explicit_jev_scan(self):
        with mock.patch.dict(os.environ, {sensitive.LOCAL_ONLY_ENV: "1"}):
            self.assertTrue(sensitive.local_only())
            with tempfile.TemporaryDirectory() as d:
                with self.assertRaises(cm.CutError):
                    sensitive.scan(Path(d) / "none.mp4", Path(d) / "w", use_jev=True)

    def test_local_only_never_calls_jev(self):
        with mock.patch.dict(os.environ, {sensitive.LOCAL_ONLY_ENV: "1"}), tempfile.TemporaryDirectory() as d:
            with mock.patch.object(sensitive, "extract_frames", return_value=[]), \
                    mock.patch.object(sensitive, "extract_window", return_value=[]), \
                    mock.patch.object(sensitive.cm, "duration", return_value=5.0), \
                    mock.patch.object(sensitive.jev, "ask", side_effect=AssertionError("Jev called")) as ask:
                (Path(d) / "v.mp4").write_bytes(b"x")
                doc = sensitive.scan(Path(d) / "v.mp4", Path(d) / "w")
        ask.assert_not_called()
        self.assertTrue(doc["local_only"])
        self.assertEqual(doc.get("jev_frames", 0), 0)

    def test_default_is_not_local_only(self):
        with mock.patch.dict(os.environ, {sensitive.LOCAL_ONLY_ENV: ""}):
            self.assertFalse(sensitive.local_only())


class RangeTests(unittest.TestCase):
    def test_ranges_parse_and_sort(self):
        r = A.parse_ranges(["IMG_1=4-6", "IMG_1=0.5-2", "IMG_2=1.25-3"])
        self.assertEqual(r, {"IMG_1": [(0.5, 2.0), (4.0, 6.0)], "IMG_2": [(1.25, 3.0)]})

    def test_bad_ranges_are_refused(self):
        for bad in (["IMG_1"], ["IMG_1=3-2"], ["IMG_1=0-3", "IMG_1=2-4"], ["IMG_1=a-b"]):
            with self.assertRaises(cm.CutError):
                A.parse_ranges(bad)


def script(**kw):
    doc = {"schema": "script-v1", "day": 1, "title": "t", "hook": "56 days left",
           "ending": {"type": "question", "line": "L2"},
           "lines": [{"id": "L1", "text": "One."}, {"id": "L2", "text": "What next?"}]}
    doc.update(kw)
    return doc


class ScriptTests(unittest.TestCase):
    def run_set(self, doc, with_source=True):
        with tempfile.TemporaryDirectory() as d, mock.patch.dict(os.environ, {cm.LANE_ENV: "t-lane"}):
            root = Path(d)
            raw = cm.raw_dir(1, root)
            raw.mkdir(parents=True)
            if with_source:
                (raw / "source.json").write_text("{}")
            p = root / "s.json"
            p.write_text(json.dumps(doc))
            out = A.set_script(1, p, root)
            return out, json.loads((raw / "script.json").read_text())

    def test_good_script_is_written_to_the_lane(self):
        out, written = self.run_set(script())
        self.assertEqual(out["lane"], "t-lane")
        self.assertEqual(written["ending"]["line"], "L2")

    def test_bad_scripts_are_refused(self):
        bad = [script(schema="x"), script(day=2), script(ending={"type": "question", "line": "L9"}),
               script(lines=[{"id": "L1", "text": "a"}, {"id": "L1", "text": "b"}]),
               script(lines=[{"id": "L1", "text": " "}, {"id": "L2", "text": "b"}])]
        for doc in bad:
            with self.assertRaises(cm.CutError):
                self.run_set(doc)

    def test_script_needs_an_assembled_source(self):
        with self.assertRaises(cm.CutError):
            self.run_set(script(), with_source=False)


def words(spec, chunk=0):
    return [{"w": w, "s": a, "e": b, "chunk": chunk, "p": 0.9} for w, a, b in spec]


LINES = [{"id": "L1", "text": "Well, we have 58 days."}, {"id": "L2", "text": "You want to direct our social media campaign?"}]


class MultiLineChunkTests(unittest.TestCase):
    def test_one_chunk_with_two_lines_gives_two_takes(self):
        ws = words([("well", 1.0, 1.2), ("we", 1.25, 1.4), ("have", 1.42, 1.6), ("58", 1.62, 1.9), ("days", 1.92, 2.2),
                    ("you", 2.9, 3.0), ("want", 3.02, 3.2), ("to", 3.22, 3.3), ("direct", 3.32, 3.6), ("our", 3.62, 3.7),
                    ("social", 3.72, 4.0), ("media", 4.02, 4.3), ("campaign", 4.32, 4.8)])
        takes, chatter = tk.map_takes(ws, LINES)
        self.assertEqual([t["id"] for t in takes], ["L1-t1", "L2-t1"])
        self.assertEqual(takes[1]["s"], 2.9)
        self.assertEqual(chatter, [])

    def test_one_line_with_a_pause_stays_one_take(self):
        ws = words([("well", 1.0, 1.2), ("we", 1.25, 1.4), ("have", 2.0, 2.2), ("58", 2.22, 2.5), ("days", 2.52, 2.8)])
        takes, _ = tk.map_takes(ws, LINES)
        self.assertEqual(len(takes), 1)
        self.assertEqual(len(takes[0]["words"]), 5)

    def test_a_line_split_by_a_pause_keeps_its_words(self):
        ws = words([("well", 0.2, 0.4), ("we", 1.0, 1.2), ("have", 1.25, 1.4), ("58", 1.62, 1.9),
                    ("days", 1.92, 2.2), ("you", 2.9, 3.0), ("want", 3.02, 3.2), ("to", 3.22, 3.3), ("direct", 3.32, 3.6),
                    ("our", 3.62, 3.7), ("social", 3.72, 4.0), ("media", 4.02, 4.3), ("campaign", 4.32, 4.8)])
        takes, chatter = tk.map_takes(ws, LINES)
        self.assertEqual([t["line"] for t in takes], ["L1", "L2"])
        self.assertEqual(takes[0]["words"][0]["w"], "well")
        self.assertEqual(sum(len(t["words"]) for t in takes), len(ws))

    def test_other_talk_after_a_line_is_chatter(self):
        ws = words([("well", 1.0, 1.2), ("we", 1.25, 1.4), ("have", 1.42, 1.6), ("58", 1.62, 1.9), ("days", 1.92, 2.2),
                    ("you", 2.9, 3.0), ("want", 3.02, 3.2), ("to", 3.22, 3.3), ("direct", 3.32, 3.6), ("our", 3.62, 3.7),
                    ("social", 3.72, 4.0), ("media", 4.02, 4.3), ("campaign", 4.32, 4.8),
                    ("i'm", 5.5, 5.6), ("caught", 5.62, 5.9), ("off", 5.92, 6.0), ("guard", 6.02, 6.3)])
        takes, chatter = tk.map_takes(ws, LINES)
        self.assertEqual(takes[1]["e"], 4.8)
        self.assertEqual([c["text"].lower().strip(".") for c in chatter], ["i'm caught off guard"])


class RunDecideTests(unittest.TestCase):
    """`cut run --decide` gives v1 the same reasoned editor say-so as `revise --decide`; no reason, no decision."""

    def test_decisions_reach_the_v1_overrides(self):
        from cut import run as R
        with mock.patch.object(R, "day_lock"), mock.patch.object(R, "latest_version", return_value=0), \
                mock.patch.object(R, "produce", return_value={"ok": 1}) as prod:
            R.run_day(1, root=Path("/x"), decide=["L3-t1:meagan:an introduction, not part of L3"])
        ov = prod.call_args.kwargs["overrides"]
        self.assertEqual(ov["decisions"], [{"take": "L3-t1", "word": "meagan", "reason": "an introduction, not part of L3"}])

    def test_no_decide_keeps_the_default_overrides(self):
        from cut import run as R
        with mock.patch.object(R, "day_lock"), mock.patch.object(R, "latest_version", return_value=0), \
                mock.patch.object(R, "produce", return_value={}) as prod:
            R.run_day(1, root=Path("/x"))
        self.assertIsNone(prod.call_args.kwargs["overrides"])

    def test_a_decision_without_a_reason_is_refused(self):
        from cut import run as R
        for bad in ("L3-t1:meagan:", "L3-t1:meagan", "L3:meagan:why"):
            with self.assertRaises(cm.CutError):
                R.run_day(1, root=Path("/x"), decide=[bad])


class CaptionAndBoxTests(unittest.TestCase):
    def test_two_words_with_one_start_do_not_overlap(self):
        from cut import edl as E
        ws = [{"w": "a", "s": 5.247, "e": 5.297, "line": "L4"}, {"w": "company", "s": 5.247, "e": 5.786, "line": "L4"},
              {"w": "that", "s": 5.9, "e": 6.1, "line": "L4"}]
        cues = E.caption_cues({"words": ws})
        for a, b in zip(cues, cues[1:]):
            self.assertGreater(b["s"], a["s"])
            self.assertLessEqual(a["e"], b["s"])
            self.assertGreater(a["e"], a["s"])

    def test_fixed_boxes_stay_out_unless_asked(self):
        from cut import render as rnd
        ws = [{"w": w, "s": 1.0 + i, "e": 1.8 + i, "line": ln} for i, (w, ln) in enumerate(
            [("hi", "L1"), ("x", "L2"), ("loop", "L3"), ("loop", "L3"), ("loop", "L3"), ("c", "L4"), ("c", "L4"),
             ("d", "L5"), ("d", "L5"), ("q", "L6")])]
        edl = {"duration": 14.0, "words": ws}
        names = lambda plan: [b["block"] for b in plan["blocks"]]
        with mock.patch.object(rnd, "line_span", side_effect=lambda e, ln: (min(w["s"] for w in ws if w["line"] == ln),
                                                                            max(w["e"] for w in ws if w["line"] == ln))):
            on = rnd.make_plan(1, 66, edl, "Hook", "Q?")
            off = rnd.make_plan(1, 66, edl, "Hook", "Q?", boxes=False)
        self.assertIn("timeline", names(on))
        self.assertIn("checklist-reveal", names(on))
        self.assertNotIn("timeline", names(off))
        self.assertNotIn("checklist-reveal", names(off))
        self.assertIn("end-question", names(off))


class RevisionNoteTests(unittest.TestCase):
    """MAUSBOT-JOB-01 v2 note: "tighten the opening to under 3 s and end on the question card"."""

    def test_note_is_understood(self):
        from cut import run as R
        o = R.parse_note("tighten the opening to under 3 s and end on the question card")
        self.assertEqual(o["tight_opening_s"], 3.0)
        self.assertTrue(o["end_on_question"])
        self.assertNotIn("hook", R.parse_note("tighten the opening to under 2.5s"))

    def base_edl(self):
        return {"segments": [{"line": "L1", "out_in": 0.0}, {"line": "L1", "out_in": 1.3}, {"line": "L2", "out_in": 2.3},
                             {"line": "L3", "out_in": 3.1}, {"line": "L7", "out_in": 20.0}]}

    def test_opening_lines_start_before_the_target_and_never_include_the_ending(self):
        from cut import run as R
        self.assertEqual(R.opening_lines(self.base_edl(), 3.0), ["L1", "L2"])
        self.assertEqual(R.opening_lines(self.base_edl(), 99.0), ["L1", "L2", "L3"])   # the ending line is never tightened
        self.assertEqual(R.opening_lines(self.base_edl(), 0.0), [])

    def edl(self, next_s, silent=True):
        return {"words": [{"w": "oh", "s": 0.2, "line": "L1"}, {"w": "terrible", "s": 2.2, "line": "L2"}, {"w": "58", "s": next_s, "line": "L3"}],
                "segments": [{"line": "L1"}, {"line": "L2"}, {"line": "L3"}],
                "cuts": [{"out_t": 2.1, "in_silence": True}, {"out_t": 2.9, "in_silence": silent}]}

    def test_tight_opening_is_checked_not_assumed(self):
        from cut import run as R
        ov = {"tight_opening_s": 3.0, "tight_lines": ["L1", "L2"]}
        self.assertEqual(R.check_tight_opening(self.edl(2.95), ov)["opening_ends_s"], 2.95)
        with self.assertRaises(cm.CutError):
            R.check_tight_opening(self.edl(3.01), ov)                     # still over: refused with the measured value
        with self.assertRaises(cm.CutError):
            R.check_tight_opening(self.edl(2.95, silent=False), ov)       # a tightened cut outside silence: refused
        with self.assertRaises(cm.CutError):
            R.check_tight_opening(self.edl(2.95), {"tight_opening_s": 3.0, "tight_lines": []})
        self.assertIsNone(R.check_tight_opening(self.edl(5.0), {}))

    def test_end_on_question_card(self):
        from cut import run as R
        good = {"duration": 27.1, "blocks": [{"block": "word-caption", "start": 0, "dur": 22.0},
                                             {"block": "end-question", "start": 22.2, "dur": 4.9}]}
        self.assertEqual(R.check_end_on_question(good)["card_end_s"], 27.1)
        bad = {"duration": 27.1, "blocks": [{"block": "end-question", "start": 22.2, "dur": 3.0}, {"block": "day-label", "start": 0, "dur": 27.1}]}
        with self.assertRaises(cm.CutError):
            R.check_end_on_question(bad)
        # the daily case: the day label runs the whole cut and ends with the card (card floored to ms)
        daily = {"duration": 27.167, "blocks": [{"block": "day-label", "start": 0, "dur": 27.167},
                                                {"block": "word-caption", "start": 0, "dur": 22.0},
                                                {"block": "end-question", "start": 22.3, "dur": 4.866}]}
        self.assertEqual(R.check_end_on_question(daily)["card_end_s"], 27.166)
        late = {"duration": 27.1, "blocks": [{"block": "end-question", "start": 22.2, "dur": 4.9},
                                             {"block": "teaser", "start": 26.0, "dur": 1.5}]}
        with self.assertRaises(cm.CutError):
            R.check_end_on_question(late)                                 # a block after the card: refused
        with self.assertRaises(cm.CutError):
            R.check_end_on_question({"duration": 27.1, "blocks": [{"block": "day-label", "start": 0, "dur": 27.1}]})

    def test_tight_lines_change_only_the_air(self):
        from cut import edl as E
        def take(tid, line, ws, s, e):
            return {"id": tid, "line": line, "s": s, "e": e, "words": [{"w": w, "s": a, "e": b} for w, a, b in ws],
                    "align": {"items": [{"h": j, "script": w, "kind": "match"} for j, (w, _a, _b) in enumerate(ws)]}}
        tks = {"L1-t1": take("L1-t1", "L1", [("oh", 1.0, 1.3), ("no", 1.4, 1.7)], 1.0, 1.7),
               "L2-t1": take("L2-t1", "L2", [("then", 3.0, 3.4), ("what", 3.5, 3.9)], 3.0, 3.9)}
        lv = [-90.0] * 2000
        picks, order = {"L1": "L1-t1", "L2": "L2-t1"}, ["L1", "L2"]
        base = E.build_edl(tks, picks, order, lv, 10.0)
        tight = E.build_edl(tks, picks, order, lv, 10.0, tight_lines=("L1",))
        self.assertNotIn("tight_lines", base["settings"])
        self.assertEqual(tight["settings"]["tight_lines"], ["L1"])
        self.assertEqual([w["w"] for w in tight["words"]], [w["w"] for w in base["words"]])   # no word lost
        nb = next(w for w in base["words"] if w["line"] == "L2")["s"]
        nt = next(w for w in tight["words"] if w["line"] == "L2")["s"]
        self.assertLess(nt, nb)
        self.assertTrue(all(c["in_silence"] for c in tight["cuts"]))


if __name__ == "__main__":
    unittest.main()

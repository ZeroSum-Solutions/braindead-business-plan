"""ZAB-68 GPT-6.2 Sol review: 'end on the question card' works on its own and is checked on the rendered final."""
from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from cut import common as cm, run


def mounted(card_end_s: float, duration: float) -> dict:
    fr = lambda t: int(round(t * cm.FPS))
    return {"duration": duration, "fps": cm.FPS, "blocks": [
        {"block": "day-label", "start_s": 0, "end_s": duration, "start_frame": 0, "end_frame": fr(duration)},
        {"block": "end-question", "start_s": 22.3, "end_s": card_end_s, "start_frame": fr(22.3), "end_frame": fr(card_end_s)}]}


class FinalCheck(unittest.TestCase):
    def test_the_card_on_the_last_rendered_frame_passes(self):
        out = run.check_end_on_question_final(mounted(27.166, 27.167), 27.167)
        self.assertEqual(out["final_frames"], 815)

    def test_a_final_longer_than_the_mounted_project_is_refused(self):
        with self.assertRaisesRegex(cm.CutError, "the last frame is not the one the card was placed on"):
            run.check_end_on_question_final(mounted(27.166, 27.167), 28.5)

    def test_a_card_that_stops_before_the_last_frame_is_refused(self):
        with self.assertRaisesRegex(cm.CutError, "before the final's last frame"):
            run.check_end_on_question_final(mounted(25.0, 27.167), 27.167)

    def test_no_mounted_card_is_refused(self):
        rec = mounted(27.0, 27.1)
        rec["blocks"] = rec["blocks"][:1]
        with self.assertRaisesRegex(cm.CutError, "mounted no end-question card"):
            run.check_end_on_question_final(rec, 27.1)


class StandaloneNote(unittest.TestCase):
    def test_end_on_the_question_card_alone_is_a_change_request(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            pk = cm.pack_dir("03", 1, root)
            pk.mkdir(parents=True)
            (pk / "manifest.json").write_text("{}")
            (pk / "inputs.json").write_text(json.dumps({"overrides": {"picks": {}, "decisions": []}}))
            (pk / "edl.json").write_text(json.dumps({"removed": [], "segments": [], "cuts": []}))
            seen = {}

            def fake_produce(day, version, **kw):
                seen.update(kw["overrides"])
                raise cm.CutError("stop here")
            with mock.patch.object(run, "produce", fake_produce):
                with self.assertRaisesRegex(cm.CutError, "stop here"):
                    run.revise("03", "end on the question card", root=root)
                self.assertTrue(seen["end_on_question"])
                with self.assertRaisesRegex(cm.CutError, "changes nothing"):
                    run.revise("03", "make it nicer", root=root)


class CutFeedback(unittest.TestCase):
    def test_accepted_cut_rules_are_cited_in_the_inputs(self):
        from intel import feedback as fb
        rules = [{"id": "fb_a", "rule": "No day count in the first three seconds", "status": "active", "applies_to": ["cut"]}]
        with mock.patch.object(fb, "state", lambda root=None: rules):
            out = run.cut_feedback_rules(Path(tempfile.gettempdir()))
        self.assertEqual(out["rules"], [{"id": "fb_a", "rule": "No day count in the first three seconds"}])
        with mock.patch.object(fb, "state", lambda root=None: [{**rules[0], "status": "proposed"}]):
            self.assertEqual(run.cut_feedback_rules(Path(tempfile.gettempdir()))["rules"], [])


if __name__ == "__main__":
    unittest.main()

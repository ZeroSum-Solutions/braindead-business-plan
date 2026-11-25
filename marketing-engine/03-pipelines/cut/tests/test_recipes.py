"""Edit recipes (cut/recipes.py, PLAYBOOK.md section 2): a recipe is selectable from the CLI, an unbuilt one is refused with
the reason, its format checks run in place of the universal checks it breaks, and no recipe can replace a hard rule."""
from __future__ import annotations

import argparse
import io
import unittest
from contextlib import redirect_stdout

from cut import cli as cutcli
from cut import common as cm
from cut import edl as E
from cut import recipes as R
from cut import render as rnd
from cut import takes as tk
from qc import checks as ck
from qc import cli as qccli

from .test_core import curve, mk_words

SCRIPT = [{"id": "L1", "text": "We do not have a name yet."}, {"id": "L2", "text": "What should we build next?"}]
L1 = [("we", 0.0, 0.2), ("do", 0.25, 0.45), ("not", 0.5, 0.7), ("have", 0.75, 0.95), ("a", 0.97, 1.05), ("name", 1.07, 1.35), ("yet", 1.37, 1.65)]
L2 = [("what", 0.0, 0.2), ("should", 0.22, 0.45), ("we", 0.47, 0.6), ("build", 0.62, 0.9), ("next", 0.92, 1.2)]


def say(spec, at, chunk):
    ws = mk_words([(w, round(s + at, 3), round(e + at, 3)) for w, s, e in spec])
    for w in ws:
        w["chunk"] = chunk
    return ws


def one_take_fixture():
    """L1 then L2 in one breath: 0.8 s of natural pause between them (a daily cut trims it, one-take keeps it)."""
    ws = say(L1, 1.0, 0) + say(L2, 3.45, 1)
    lv = curve([(1.0, 2.65), (3.45, 4.65)], 7.0)
    return ws, lv


def ladder_fixture():
    """L1 said three times (recorded order t1, t2, t3), then L2 once."""
    ws = say(L1, 1.0, 0) + say(L1, 5.0, 1) + say(L1, 9.0, 2) + say(L2, 13.0, 3)
    lv = curve([(1.0, 2.65), (5.0, 6.65), (9.0, 10.65), (13.0, 14.2)], 17.0)
    return ws, lv


def by_id(ws):
    takes, _ = tk.map_takes(ws, SCRIPT)
    return {t["id"]: t for t in takes}


def cands(byid):
    out: dict[str, list[dict]] = {}
    for t in byid.values():
        out.setdefault(t["line"], []).append({"id": t["id"], "line": t["line"], "s": t["s"], "e": t["e"], "complete": True})
    return out


class RegistryTests(unittest.TestCase):
    def test_every_recipe_obeys_the_policy_and_the_playbook_is_covered(self):
        self.assertEqual([r["code"] for r in R.RECIPES.values()], [f"R{i}" for i in range(19)])
        for r in R.RECIPES.values():
            R.check_policy(r)
            self.assertTrue(r["selectable"] or r["why_not"], r["id"])

    def test_every_recipe_carries_picks_evidence_and_the_queue_follows_it(self):
        import json, os
        for r in R.RECIPES.values():
            self.assertIn(r["evidence"]["verdict"], ("promote", "keep", "demote", "drop-source", "new", "blocked"), r["code"])
        q = R.build_queue()
        self.assertTrue(all(not r["selectable"] for r in q))
        self.assertEqual([r["evidence"]["score"] for r in q], sorted((r["evidence"]["score"] for r in q), reverse=True))
        self.assertNotIn("premise-label", [r["id"] for r in q])          # R7: every source was skipped
        self.assertIn("flash-forward", [r["id"] for r in q])             # R17: labelled exception approved 2026-11-20
        self.assertIn("R17 teaser", R.HARD_RULES[0])
        self.assertEqual(q[0]["code"], "R14")
        here = os.path.dirname(os.path.abspath(__file__))
        picks = json.load(open(os.path.join(here, "..", "..", "..", "00-research", "reference-videos", "picks.json")))["picks"]
        self.assertEqual(len(picks), 91)
        self.assertEqual(sum(p["rating"] == "LOVE" for p in picks), 42)

    def test_selectable_formats(self):
        sel = [r["id"] for r in R.RECIPES.values() if r["kind"] == "format" and r["selectable"]]
        self.assertEqual(sorted(sel), ["daily", "one-take", "retake-ladder"])
        self.assertEqual(R.selectable_format(None)["id"], "daily")
        self.assertEqual(R.selectable_format("R3")["id"], "one-take")
        self.assertEqual(R.selectable_format("Retake-Ladder")["id"], "retake-ladder")

    def test_unbuilt_recipe_layer_and_unknown_are_refused(self):
        with self.assertRaisesRegex(cm.CutError, "time-card block"):
            R.selectable_format("verdict-first")
        with self.assertRaisesRegex(cm.CutError, "is a layer"):
            R.selectable_format("day-label-spine")
        with self.assertRaisesRegex(cm.CutError, "unknown recipe"):
            R.selectable_format("jump-cut-frenzy")

    def test_no_recipe_can_replace_a_hard_rule(self):
        for hard in ("truth.quiet_words", "truth.removed_words", "captions.contrast", "captions.safe_zone", "captions.wer",
                     "rules.consent", "audio.loudness", "audio.true_peak", "sensitive.hits", "cuts.word", "hook.words", "ending.question"):
            bad = {**R.RECIPES["one-take"], "replaces": {hard: "would be easier"}}
            with self.assertRaisesRegex(cm.CutError, "hard rule"):
                R.check_policy(bad)
            with self.assertRaisesRegex(cm.CutError, "hard rule"):
                R.apply_qc([], bad, {})


class EdlTests(unittest.TestCase):
    def test_daily_edl_has_no_recipe_settings(self):
        ws, lv = one_take_fixture()
        b = by_id(ws)
        edl = E.build_edl(b, {"L1": "L1-t1", "L2": "L2-t1"}, ["L1", "L2"], lv, 7.0, **R.edl_kwargs(R.get("daily")))
        self.assertNotIn("recipe_edl", edl["settings"])
        self.assertEqual(edl["settings"]["max_pause"], E.MAX_PAUSE)
        self.assertEqual(sorted({s["zoom"] for s in edl["segments"]}), [1.0, E.ZOOM])

    def test_one_take_keeps_the_pause_and_has_no_visible_cut(self):
        ws, lv = one_take_fixture()
        b = by_id(ws)
        daily = E.build_edl(b, {"L1": "L1-t1", "L2": "L2-t1"}, ["L1", "L2"], lv, 7.0)
        one = E.build_edl(b, {"L1": "L1-t1", "L2": "L2-t1"}, ["L1", "L2"], lv, 7.0, **R.edl_kwargs(R.get("one-take")))
        self.assertFalse(R.same_framing(daily)["pass"])                       # the daily cut alternates zoom
        self.assertTrue(R.same_framing(one)["pass"])
        self.assertTrue(R.one_take_shots(one, max_jumps=0)["pass"], one["cuts"])
        self.assertFalse(R.one_take_shots(daily, max_jumps=0)["pass"])        # the daily cut jumps over the pause
        self.assertGreater(one["duration"], daily["duration"])
        self.assertEqual(one["settings"]["recipe_edl"]["seamless_joins"], 1)
        self.assertEqual([w["w"] for w in one["words"]], [w["w"] for w in daily["words"]])   # same words, nothing invented

    def test_one_take_never_runs_on_over_a_removed_word(self):
        ws, lv = one_take_fixture()
        b = by_id(ws)
        segs = [{"src_in": 0.9, "src_out": 2.0, "words": [{"s": 1.0, "e": 1.9}]}, {"src_in": 2.6, "src_out": 3.0, "words": [{"s": 2.7, "e": 2.9}]}]
        self.assertEqual(E.join_runs([dict(s) for s in segs], [{"src_s": 2.1, "src_e": 2.3}], 1.2), 0)
        self.assertEqual(E.join_runs([dict(s) for s in segs], [], 1.2), 1)

    def test_retake_ladder_plays_every_take_in_recorded_order(self):
        ws, lv = ladder_fixture()
        b = by_id(ws)
        self.assertEqual(sorted(b), ["L1-t1", "L1-t2", "L1-t3", "L2-t1"])
        line, seq = R.ladder_sequence(cands(b), ["L1", "L2"], {"L1": "L1-t2", "L2": "L2-t1"}, ladder_line=None, ending_line="L2")
        self.assertEqual((line, seq), ("L1", ["L1-t1", "L1-t2", "L1-t3", "L2-t1"]))
        edl = E.build_edl(b, {"L1": "L1-t2", "L2": "L2-t1"}, ["L1", "L2"], lv, 17.0, **R.edl_kwargs(R.get("retake-ladder"), seq))
        self.assertEqual(sorted(edl["picked_takes"]), ["L1-t1", "L1-t2", "L1-t3", "L2-t1"])
        order, rungs = R.ladder_checks(edl, "L1")
        self.assertTrue(order["pass"], order)
        self.assertTrue(rungs["pass"], rungs)
        self.assertTrue(R.same_framing(edl)["pass"])
        for c in edl["cuts"]:
            self.assertTrue(c["in_silence"], c)
        # the universal repeat rule fails this cut on purpose, which is why the recipe replaces it
        sim, multi = ck.repeat_stats(edl["segments"])
        self.assertIn("L1", multi)
        # out of recorded order, or one take shown twice, fails the ladder check
        swapped = {**edl, "segments": [edl["segments"][1], edl["segments"][0]] + edl["segments"][2:]}
        self.assertFalse(R.ladder_checks(swapped, "L1")[0]["pass"])
        twice = {**edl, "segments": edl["segments"][:3] + [edl["segments"][0]] + edl["segments"][3:]}
        self.assertFalse(R.ladder_checks(twice, "L1")[0]["pass"])

    def test_ladder_needs_three_takes_and_not_the_ending_line(self):
        ws, lv = ladder_fixture()
        b = by_id(ws)
        with self.assertRaisesRegex(cm.CutError, "ending question"):
            R.ladder_sequence(cands(b), ["L1", "L2"], {"L1": "L1-t1", "L2": "L2-t1"}, ladder_line="L2", ending_line="L2")
        with self.assertRaisesRegex(cm.CutError, "3 or more"):
            R.ladder_sequence(cands(b), ["L1", "L2"], {"L1": "L1-t1", "L2": "L2-t1"}, ladder_line="L2", ending_line="L1")


def fake_checks():
    ids = ["container.duration", "container.codec", "cuts.silence", "cuts.word", "cuts.dead_air", "cuts.repeat", "rhythm.visual",
           "captions.contrast", "captions.wer", "captions.safe_zone", "hook.words", "hook.visible", "hook.day_label", "ending.question",
           "audio.loudness", "audio.true_peak", "truth.quiet_words", "truth.removed_words", "rules.consent", "sensitive.hits"]
    return [{"id": i, "rubric": "X", "name": i, "pass": True, "value": None, "limit": None, "detail": "", "level": "required"} for i in ids]


def recipe_blocks(recipe, dur, q_start):
    bl = R.plan_blocks(recipe, dur=dur, last_cue_e=q_start + 1.0, q_start=q_start, question="What would you build?")
    return {"blocks": [{"block": b["block"], "start_s": b["start"], "end_s": round(b["start"] + b["dur"], 3), "dur_s": b["dur"]} for b in bl]}


class QcTests(unittest.TestCase):
    def ctx(self, edl, dur, recipe, reads=(["DAY 03"], True, True), sil=()):
        seen = {}

        def read(times):
            seen["times"] = times
            return reads
        c = {"edl": edl, "dur": dur, "day": 3, "schedule": {"chunks": [{"in_s": t} for t in (0.2, 2.0, 4.0, 6.0, 8.0)]},
             "blocks": recipe_blocks(recipe, dur, dur - 2.0), "ladder_line": "L1", "silences": lambda: list(sil), "read_day_label": read}
        return c, seen

    def test_ladder_qc_swaps_repeat_for_order_and_keeps_every_hard_rule(self):
        ws, lv = ladder_fixture()
        b = by_id(ws)
        rec = R.get("retake-ladder")
        _, seq = R.ladder_sequence(cands(b), ["L1", "L2"], {"L1": "L1-t1", "L2": "L2-t1"}, ladder_line="L1", ending_line="L2")
        edl = E.build_edl(b, {"L1": "L1-t1", "L2": "L2-t1"}, ["L1", "L2"], lv, 17.0, **R.edl_kwargs(rec, seq))
        ctx, seen = self.ctx(edl, 30.0, rec)
        out = R.apply_qc(fake_checks(), rec, ctx)
        ids = [c["id"] for c in out]
        for gone in ("cuts.repeat", "cuts.dead_air", "container.duration", "hook.day_label"):
            self.assertNotIn(gone, ids)
        for kept in ("truth.quiet_words", "truth.removed_words", "captions.contrast", "captions.wer", "captions.safe_zone", "rules.consent",
                     "audio.loudness", "audio.true_peak", "sensitive.hits", "cuts.word", "cuts.silence", "hook.words", "ending.question",
                     "rhythm.visual"):
            self.assertIn(kept, ids)
        for added in ("recipe.ladder_order", "recipe.ladder_rungs", "recipe.same_framing", "recipe.silence_beats", "recipe.duration",
                      "recipe.day_label", "recipe.day_label_timing"):
            self.assertIn(added, ids)
        self.assertTrue(all(c["pass"] for c in out), [c for c in out if not c["pass"]])
        self.assertGreaterEqual(min(seen["times"]), 2.6)                    # the label is read after the hook, where R5 puts it
        # a hard rule failing still fails the cut under a recipe
        bad = [dict(c, **({"pass": False} if c["id"] == "truth.quiet_words" else {})) for c in fake_checks()]
        self.assertFalse(ck.summarize(R.apply_qc(bad, rec, ctx))["passed"])

    def test_one_take_checks_run_and_fail_on_real_problems(self):
        ws, lv = one_take_fixture()
        b = by_id(ws)
        rec = R.get("one-take")
        edl = E.build_edl(b, {"L1": "L1-t1", "L2": "L2-t1"}, ["L1", "L2"], lv, 7.0, **R.edl_kwargs(rec))
        ctx, _ = self.ctx(edl, 20.0, rec, sil=[(2.7, 3.45)])               # a 0.75 s kept pause is a beat, not dead air
        out = {c["id"]: c for c in R.apply_qc(fake_checks(), rec, ctx)}
        self.assertNotIn("rhythm.visual", out)
        self.assertIn("cuts.repeat", out)                                   # one-take does not replace the repeat rule
        for cid in ("recipe.one_take_shots", "recipe.silence_beats", "recipe.caption_rate", "recipe.duration", "recipe.day_label_timing"):
            self.assertTrue(out[cid]["pass"], out[cid])
        ctx2, _ = self.ctx(edl, 40.0, rec, sil=[(2.7, 4.3)], reads=(["DAY 08"], False, False))
        ctx2["schedule"] = {"chunks": [{"in_s": 0.2}, {"in_s": 6.0}]}
        out2 = {c["id"]: c for c in R.apply_qc(fake_checks(), rec, ctx2)}
        for cid in ("recipe.silence_beats", "recipe.caption_rate", "recipe.duration", "recipe.day_label"):
            self.assertFalse(out2[cid]["pass"], cid)
        self.assertFalse(ck.summarize(list(out2.values()))["passed"])

    def test_day_label_after_the_hook(self):
        rec = R.get("one-take")
        bl = R.plan_blocks(rec, dur=20.0, last_cue_e=18.0, q_start=17.0, question="Q?")
        lab = next(b for b in bl if b["block"] == "day-label")
        self.assertEqual((lab["start"], lab["dur"]), (2.6, 3.0))
        self.assertNotIn("timeline", [b["block"] for b in bl])
        self.assertTrue(R.day_label_timing(recipe_blocks(rec, 20.0, 17.0))["pass"])
        daily_like = {"blocks": [{"block": "day-label", "start_s": 0, "end_s": 20, "dur_s": 20},
                                 {"block": "hook-title", "start_s": 0, "end_s": 2.6, "dur_s": 2.6}]}
        self.assertFalse(R.day_label_timing(daily_like)["pass"])

    def test_make_plan_uses_the_recipe(self):
        ws, lv = one_take_fixture()
        edl = E.build_edl(by_id(ws), {"L1": "L1-t1", "L2": "L2-t1"}, ["L1", "L2"], lv, 7.0, **R.edl_kwargs(R.get("one-take")))
        plan = rnd.make_plan(3, 66, edl, "We have no name", "What should we build next?", recipe=R.get("one-take"))
        self.assertEqual(plan["recipe"], "one-take")
        daily = rnd.make_plan(3, 66, edl, "We have no name", "What should we build next?")
        self.assertNotIn("recipe", daily)
        self.assertEqual(daily["blocks"][0], {"block": "day-label", "start": 0, "dur": daily["duration"]})


class ReviewFixTests(unittest.TestCase):
    """Second-model review (GPT-6.1 Sol, 2026-11-19): four holes, each pinned here."""

    def test_a_stretch_played_again_fails_the_ladder(self):
        ws, lv = ladder_fixture()
        b = by_id(ws)
        _, seq = R.ladder_sequence(cands(b), ["L1", "L2"], {"L1": "L1-t1", "L2": "L2-t1"}, ladder_line="L1", ending_line="L2")
        edl = E.build_edl(b, {"L1": "L1-t1", "L2": "L2-t1"}, ["L1", "L2"], lv, 17.0, **R.edl_kwargs(R.get("retake-ladder"), seq))
        again = {**edl, "segments": [edl["segments"][0], dict(edl["segments"][0])] + edl["segments"][1:]}   # t1, t1, t2, t3
        self.assertFalse(R.ladder_checks(again, "L1")[0]["pass"])

    def test_one_take_does_not_run_on_over_a_long_pause(self):
        ws = say(L1, 1.0, 0) + say(L2, 3.95, 1)                              # 1.3 s between the last and the first word
        lv = curve([(1.0, 2.65), (3.95, 5.15)], 8.0)
        edl = E.build_edl(by_id(ws), {"L1": "L1-t1", "L2": "L2-t1"}, ["L1", "L2"], lv, 8.0, **R.edl_kwargs(R.get("one-take")))
        self.assertEqual(edl["settings"]["recipe_edl"]["seamless_joins"], 0)
        gaps = [b["s"] - a["e"] for a, b in zip(edl["words"], edl["words"][1:])]
        self.assertLessEqual(max(gaps), 1.25)

    def test_one_long_card_fails_the_caption_rate(self):
        self.assertFalse(R.caption_rate({"chunks": [{"in_s": 0.2}]}, 28.0)["pass"])
        self.assertFalse(R.caption_rate({"chunks": [{"in_s": 0.2}, {"in_s": 3.0}]}, 9.0)["pass"])
        self.assertTrue(R.caption_rate({"chunks": [{"in_s": 0.2}, {"in_s": 3.0}]}, 6.0)["pass"])

    def test_revise_keeps_the_named_ladder_line(self):
        import json
        import tempfile
        from pathlib import Path
        from unittest import mock
        from cut import run
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            pk = cm.pack_dir("03", 1, root)
            pk.mkdir(parents=True)
            (pk / "manifest.json").write_text("{}")
            (pk / "inputs.json").write_text(json.dumps({"overrides": {"picks": {}, "decisions": [],
                                                                      "recipe": {"id": "retake-ladder", "ladder_line": "L2"}}}))
            (pk / "edl.json").write_text(json.dumps({"removed": [], "segments": [], "cuts": []}))
            seen = {}

            def fake_produce(day, version, **kw):
                seen.update(kw["overrides"])
                raise cm.CutError("stop here")
            with mock.patch.object(run, "produce", fake_produce):
                for kw in ({"recipe": "retake-ladder"}, {}):
                    seen.clear()
                    with self.assertRaisesRegex(cm.CutError, "stop here"):
                        run.revise("03", "hook: A new hook", root=root, **kw)
                    self.assertEqual(seen["recipe"], {"id": "retake-ladder", "ladder_line": "L2"}, kw)
                with self.assertRaisesRegex(cm.CutError, "stop here"):
                    run.revise("03", "one take please", root=root, recipe="one-take")
                self.assertEqual(seen["recipe"], {"id": "one-take"})
                with self.assertRaisesRegex(cm.CutError, "changes nothing"):
                    run.revise("03", "no change", root=root, recipe="retake-ladder")


class CliTests(unittest.TestCase):
    def parser(self, register):
        p = argparse.ArgumentParser()
        register(p)
        return p

    def test_recipe_is_selectable_from_the_cli(self):
        p = self.parser(cutcli.register)
        a = p.parse_args(["run", "--day", "03", "--recipe", "retake-ladder", "--ladder-line", "L2"])
        self.assertEqual((a.recipe, a.ladder_line), ("retake-ladder", "L2"))
        a = p.parse_args(["revise", "--day", "03", "--note", "ladder cut", "--recipe", "one-take"])
        self.assertEqual(a.recipe, "one-take")
        a = p.parse_args(["recipes", "one-take", "--json"])
        buf = io.StringIO()
        with redirect_stdout(buf):
            self.assertEqual(a.func(a), 0)
        self.assertIn('"replaces"', buf.getvalue())
        q = self.parser(qccli.register).parse_args(["run", "/tmp/pack", "--recipe", "one-take", "--no-write"])
        self.assertEqual(q.recipe, "one-take")

    def test_unbuilt_recipe_stops_before_any_work(self):
        a = self.parser(cutcli.register).parse_args(["run", "--day", "97", "--recipe", "split-stack"])
        buf = io.StringIO()
        with redirect_stdout(buf):
            self.assertEqual(a.func(a), 2)
        self.assertIn("two-panel", buf.getvalue())


if __name__ == "__main__":
    unittest.main()

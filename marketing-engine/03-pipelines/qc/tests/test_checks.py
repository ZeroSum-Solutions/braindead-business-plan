"""QC logic on synthetic data: edit distance, percentile, cue alignment, the quiet-word check (a lost negation must fail),
onset check, summary."""
from __future__ import annotations

import unittest

from qc import checks as ck

HOP = 0.01


def curve(spans, total, loud=-20.0, quiet=-80.0):
    lv = [quiet] * int(total / HOP)
    for a, b, db in spans:
        for i in range(int(a / HOP), int(b / HOP)):
            lv[i] = db
    return lv


def cue(w, s, e):
    return {"w": w, "s": s, "e": e}


class MathTests(unittest.TestCase):
    def test_edit_distance(self):
        self.assertEqual(ck.edit_distance(list("kitten"), list("sitting")), 3)
        self.assertEqual(ck.edit_distance([], ["a"]), 1)
        self.assertEqual(ck.edit_distance(["a", "b"], ["a", "b"]), 0)

    def test_percentile(self):
        self.assertEqual(ck.percentile([1, 2, 3, 4, 5], 0.5), 3)
        self.assertAlmostEqual(ck.percentile([0, 10], 0.95), 9.5)
        self.assertEqual(ck.percentile([], 0.5), 0.0)

    def test_align_cues_pairs_words_through_a_miss(self):
        cues = [cue("We", 0, .2), cue("do", .2, .4), cue("not", .4, .6), cue("know", .6, .9)]
        hyp = [{"w": "we", "s": 0.0, "e": .2}, {"w": "do", "s": .2, "e": .4}, {"w": "know", "s": .6, "e": .9}]
        pairs = ck.align_cues(cues, hyp)
        self.assertIsNone(pairs[2][1])
        self.assertEqual(pairs[3][1]["w"], "know")


class QuietWordTests(unittest.TestCase):
    cues = [cue("We", 1.0, 1.2), cue("do", 1.2, 1.4), cue("not", 1.4, 1.6), cue("know", 1.6, 1.9)]
    hyp_all = [{"w": "we", "s": 1.0, "e": 1.2}, {"w": "do", "s": 1.2, "e": 1.4}, {"w": "not", "s": 1.4, "e": 1.6}, {"w": "know", "s": 1.6, "e": 1.9}]

    def test_all_heard_passes(self):
        lv = curve([(1.0, 1.9, -20.0)], 3.0)
        q = ck.quiet_words(self.cues, self.hyp_all, lv)
        self.assertEqual((q["lost"], q["misheard"], q["lost_negations"]), ([], [], []))

    def test_lost_negation_is_caught(self):
        # the audio under "not" is 40 dB down: the cutter's gate removed it; the captions still say not
        lv = curve([(1.0, 1.4, -20.0), (1.4, 1.6, -64.0), (1.6, 1.9, -20.0)], 3.0)
        hyp = [h for h in self.hyp_all if h["w"] != "not"]
        checks, q = ck.truth(self.cues, hyp, lv)
        self.assertEqual([x["word"] for x in q["lost_negations"]], ["not"])
        neg = next(c for c in checks if c["id"] == "truth.negation")
        self.assertFalse(neg["pass"])

    def test_transcript_miss_with_sound_present_is_misheard_not_lost(self):
        lv = curve([(1.0, 1.9, -20.0)], 3.0)
        hyp = [h for h in self.hyp_all if h["w"] != "know"]
        q = ck.quiet_words(self.cues, hyp, lv)
        self.assertEqual([x["word"] for x in q["misheard"]], ["know"])
        self.assertEqual(q["lost"], [])

    def test_lost_content_word_needs_a_decision(self):
        cues = [cue("We", 1.0, 1.2), cue("build", 1.2, 1.6)]
        lv = curve([(1.0, 1.2, -20.0), (1.2, 1.6, -70.0)], 3.0)
        hyp = [{"w": "we", "s": 1.0, "e": 1.2}]
        q = ck.quiet_words(cues, hyp, lv)
        self.assertEqual(len(q["unresolved"]), 1)
        q2 = ck.quiet_words(cues, hyp, lv, decisions=[{"word": "build", "s": 1.2, "decision": "drop the caption"}])
        self.assertEqual(q2["unresolved"], [])


class OnsetTests(unittest.TestCase):
    def test_onset_after_pause_matches_cue_start(self):
        lv = curve([(1.0, 1.5, -20.0), (2.0, 2.5, -20.0)], 3.0)
        cues = [cue("a", 1.0, 1.5), cue("b", 2.0, 2.5)]
        d = ck.onset_check(cues, lv)
        self.assertTrue(d)
        self.assertLess(max(d), 0.03)

    def test_late_caption_shows_up(self):
        lv = curve([(1.0, 1.5, -20.0), (2.0, 2.5, -20.0)], 3.0)
        cues = [cue("a", 1.0, 1.5), cue("b", 2.25, 2.5)]
        self.assertGreater(max(ck.onset_check(cues, lv)), 0.2)


class SummaryTests(unittest.TestCase):
    def test_summary_counts_levels(self):
        cs = [ck.chk("a", "D1", "a", True), ck.chk("b", "D1", "b", False, level="warn"), ck.chk("c", "D6", "c", False, level="human"),
              ck.chk("d", "D1", "d", False)]
        s = ck.summarize(cs)
        self.assertFalse(s["passed"])
        self.assertEqual((s["required"], s["required_passed"]), (2, 1))
        self.assertEqual(s["warnings"], ["b"])
        self.assertEqual(s["needs_person"], ["c"])


if __name__ == "__main__":
    unittest.main()


# ---- review fixes (P06 B1-B8, W1-W18) -------------------------------------------------------
import json
import tempfile
from pathlib import Path


def ffprobe_doc(**over):
    v = {"codec_type": "video", "codec_name": "h264", "pix_fmt": "yuv420p", "profile": "High", "width": 1080, "height": 1920,
         "r_frame_rate": "30/1", "avg_frame_rate": "30/1", "bit_rate": "9500000", "sample_aspect_ratio": "1:1"}
    a = {"codec_type": "audio", "codec_name": "aac", "sample_rate": "48000", "channels": 2}
    v.update(over.pop("video", {}))
    a.update(over.pop("audio", {}))
    return {"streams": [v, a], "format": {"duration": over.pop("duration", "30.0"), "tags": over.pop("tags", {})}}


def by_id(checks):
    return {c["id"]: c for c in checks}


class ContainerTests(unittest.TestCase):
    PROXY = {"streams": [{"codec_type": "video", "width": 480, "height": 854}]}

    def run_(self, info=None, proxy="ok", size=3_000_000, corners=None):
        corners = {"top-left@0.5": ""} if corners is None else corners
        px = self.PROXY if proxy == "ok" else None
        return by_id(ck.container_checks(info or ffprobe_doc(), px, size if px else None, corners=corners))

    def test_clean_passes_everything(self):
        self.assertTrue(all(c["pass"] for c in self.run_().values()))

    def test_each_doctored_property_fails_its_own_check(self):
        cases = [("container.size", dict(video={"width": 720})), ("container.codec", dict(video={"pix_fmt": "yuv444p"})),
                 ("container.profile", dict(video={"profile": "Main"})), ("container.fps", dict(video={"r_frame_rate": "2997/100"})),
                 ("container.audio", dict(audio={"sample_rate": "44100"})), ("container.duration", dict(duration="12.0")),
                 ("container.bitrate", dict(video={"bit_rate": "4000000"}))]
        for cid, over in cases:
            with self.subTest(cid):
                r = self.run_(ffprobe_doc(**over))
                self.assertFalse(r[cid]["pass"], cid)
                self.assertEqual([k for k, c in r.items() if not c["pass"]], [cid])

    def test_missing_proxy_fails_and_oversize_proxy_fails(self):
        self.assertFalse(self.run_(proxy=None)["container.proxy"]["pass"])
        self.assertFalse(self.run_(size=5_000_000)["container.proxy"]["pass"])

    def test_watermark_text_or_unread_corners_fail(self):
        self.assertFalse(self.run_(corners={"bottom-right@8": "Made with CapCut"})["container.watermark"]["pass"])
        self.assertFalse(self.run_(ffprobe_doc(tags={"encoder": "InShot 1.2"}))["container.watermark"]["pass"])
        self.assertFalse(ck.container_checks(ffprobe_doc(), self.PROXY, 1, corners=None)[-1]["pass"])

    def test_mid_frame_vendor_mark_fails_but_caption_handles_do_not(self):
        """P06-W10: a mark away from the corners fails; a caption with a handle or .com in the full frame is not a watermark."""
        self.assertFalse(self.run_(corners={"full@6": "Edited in CapCut"})["container.watermark"]["pass"])
        self.assertTrue(self.run_(corners={"full@6": "email me @someone or visit example.com", "top-left@6": ""})["container.watermark"]["pass"])


class RepeatTests(unittest.TestCase):
    def seg(self, take, line, text):
        return {"take": take, "line": line, "words": [{"w": w} for w in text.split()]}

    def test_two_takes_of_one_line_fail(self):
        sim, multi = ck.repeat_stats([self.seg("L1-t1", "L1", "the quick brown fox"), self.seg("L1-t2", "L1", "jumps over the dog")])
        self.assertEqual(multi, {"L1": ["L1-t1", "L1-t2"]})

    def test_near_identical_different_takes_have_high_similarity(self):
        sim, _ = ck.repeat_stats([self.seg("L1-t1", "L1", "we shipped the first version today"), self.seg("L2-t1", "L2", "we shipped the first version today")])
        self.assertGreater(sim, 0.8)

    def test_distinct_lines_pass(self):
        sim, multi = ck.repeat_stats([self.seg("L1-t1", "L1", "the first thing we built"), self.seg("L2-t1", "L2", "nothing posted without a person")])
        self.assertLess(sim, 0.8)
        self.assertEqual(multi, {})


class CaptionHelperTests(unittest.TestCase):
    BAND = {"x": [60, 1020], "y": [850, 1500]}

    def test_empty_frame_fails_safe_zone(self):
        r = ck.safe_zone_check([{"t": 1, "bbox": [100, 900, 900, 1000]}, {"t": 2, "bbox": None}], self.BAND)
        self.assertFalse(r["pass"])
        self.assertFalse(ck.safe_zone_check([], self.BAND)["pass"])

    def test_outside_band_fails_inside_passes(self):
        self.assertFalse(ck.safe_zone_check([{"t": 1, "bbox": [10, 900, 900, 1000]}], self.BAND)["pass"])
        self.assertTrue(ck.safe_zone_check([{"t": 1, "bbox": [100, 900, 900, 1000]}], self.BAND)["pass"])

    def test_contrast_uses_each_frame_and_fails_on_a_missing_read(self):
        self.assertTrue(ck.contrast_check([{"t": 1, "contrast": 7.0}, {"t": 2, "contrast": 4.6}])["pass"])
        self.assertFalse(ck.contrast_check([{"t": 1, "contrast": 7.0}, {"t": 2, "contrast": 3.1}])["pass"])
        self.assertFalse(ck.contrast_check([{"t": 1, "contrast": 7.0}, {"t": 2, "contrast": None}])["pass"])
        self.assertFalse(ck.contrast_check([])["pass"])

    def test_font_check(self):
        self.assertTrue(ck.font_check(64, [60])["pass"])
        self.assertFalse(ck.font_check(48, [60])["pass"])
        self.assertFalse(ck.font_check(64, [30])["pass"])

    def test_overlap_frames_fail_on_three_rows_or_double_text(self):
        vis = [{"t": 1, "rows": 1, "text_px": 1000}, {"t": 2, "rows": 2, "text_px": 1100}]
        self.assertTrue(ck.overlap_frame_check(vis, [{"t": 1.2, "rows": 2, "text_px": 1200}])["pass"])
        self.assertFalse(ck.overlap_frame_check(vis, [{"t": 1.2, "rows": 3, "text_px": 1200}])["pass"])
        self.assertFalse(ck.overlap_frame_check(vis, [{"t": 1.2, "rows": 2, "text_px": 2400}])["pass"])
        self.assertFalse(ck.overlap_frame_check(vis, [])["pass"])

    def test_ocr_phrase_threshold(self):
        good = [{"i": k, "want": "a b", "got": "a b", "score": 0.95} for k in range(10)]
        self.assertTrue(ck.ocr_phrase_check(good)["pass"])
        bad = good[:5] + [{"i": k, "want": "a b", "got": "x", "score": 0.2} for k in range(5)]
        self.assertFalse(ck.ocr_phrase_check(bad)["pass"])
        self.assertFalse(ck.ocr_phrase_check([])["pass"])

    def test_ocr_text_left_over_from_another_chunk_fails_at_once(self):
        """Found in the v1 render: 'simple.' was never faded out and showed behind every later chunk ('thenle.')."""
        good = [{"i": k, "want": "Run every check, then", "got": "Run every check, then", "score": 1.0} for k in range(19)]
        stale = {"i": 19, "want": "Run every check, then", "got": "Run every check, thenle.", "score": 0.95}
        r = ck.ocr_phrase_check(good + [stale])
        self.assertFalse(r["pass"], r)
        self.assertIn("stray", r["value"])


def vtt_of(cues):
    from cut import pack as pk
    ph = pk.phrases(cues)
    ts = lambda t: "00:00:%06.3f" % t                                              # noqa: E731
    return "WEBVTT\n\n" + "\n\n".join(f"{ts(p['s'])} --> {ts(p['e'])}\n{p['text']}" for p in ph) + "\n"


class VttScheduleTests(unittest.TestCase):
    CUES = [cue("We", 0.5, 0.7), cue("built", 0.75, 1.0), cue("this", 1.05, 1.3), cue("today", 1.35, 1.8), cue("really", 2.5, 2.9), cue("fast", 2.95, 3.3)]

    def test_vtt_matches_and_detects_a_changed_word_or_time(self):
        text = vtt_of(self.CUES)
        self.assertTrue(ck.vtt_check(text, self.CUES)["pass"])
        self.assertFalse(ck.vtt_check(text.replace("built", "bought"), self.CUES)["pass"])
        self.assertFalse(ck.vtt_check(None, self.CUES)["pass"])
        self.assertFalse(ck.vtt_check(text.replace("00:00:00.500", "00:00:00.700"), self.CUES)["pass"])

    def chunks(self, overlap=False):
        return {"chunks": [{"i": 0, "text": "We built this today", "first_s": 0.5, "last_e": 1.8, "in_s": 0.44, "late_by": 0.0, "out_s": 2.0, "out_e": 2.2},
                           {"i": 1, "text": "really fast", "first_s": 2.5, "last_e": 3.3, "in_s": 2.1 if overlap else 2.44, "late_by": 0.0, "out_s": 3.4, "out_e": 3.6}]}

    def test_schedule_passes_when_clean(self):
        r = by_id(ck.schedule_checks(self.chunks(), self.CUES))
        self.assertTrue(r["captions.schedule"]["pass"] and r["captions.no_overlap"]["pass"] and r["captions.late"]["pass"])

    def test_overlapping_chunks_fail(self):
        self.assertFalse(by_id(ck.schedule_checks(self.chunks(overlap=True), self.CUES))["captions.no_overlap"]["pass"])

    def test_wrong_words_or_no_schedule_fail(self):
        s = self.chunks()
        s["chunks"][1]["text"] = "really slow"
        self.assertFalse(by_id(ck.schedule_checks(s, self.CUES))["captions.schedule"]["pass"])
        r = by_id(ck.schedule_checks(None, self.CUES))
        self.assertFalse(r["captions.schedule"]["pass"] or r["captions.no_overlap"]["pass"])

    def test_late_chunk_is_a_warning(self):
        s = self.chunks()
        s["chunks"][1]["late_by"] = 0.4
        c = by_id(ck.schedule_checks(s, self.CUES))["captions.late"]
        self.assertFalse(c["pass"])
        self.assertEqual(c["level"], "warn")


class HookEndingTests(unittest.TestCase):
    def test_day_label_strict_vs_loose(self):
        self.assertEqual(ck.day_label_match("DAY 01", 1), (True, True))
        self.assertEqual(ck.day_label_match("DAY 1", 1)[0], False)
        self.assertFalse(ck.day_label_match("DAY 02", 1)[0])
        self.assertEqual(ck.day_label_match("noise", 1), (False, False))
        self.assertFalse(ck.day_label_match("ODAY 01 x", 1)[0])

    def test_begging_in_any_part_fails(self):
        self.assertTrue(ck.no_begging_check({"speech": "we built a thing", "question": "what next?"})["pass"])
        for phrase in ("please follow us", "subscribe now", "link in bio", "smash that like"):
            self.assertFalse(ck.no_begging_check({"speech": "x", "last frame": phrase})["pass"], phrase)

    def test_first_frame_goes_to_a_person_when_jev_is_down(self):
        def down(*a, **k):
            raise RuntimeError("no jev")
        with tempfile.TemporaryDirectory() as t:
            vid = Path(t) / "v.mp4"
            subprocess_run = __import__("subprocess").run
            subprocess_run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=s=270x480:d=1:r=30", str(vid)], check=True)
            r = by_id(ck.first_frame_checks(vid, Path(t), ask=down))
        self.assertEqual((r["hook.first_frame"]["level"], r["hook.first_frame"]["pass"]), ("human", False))
        self.assertEqual((r["rules.ai_person"]["level"], r["rules.ai_person"]["pass"]), ("human", False))

    def test_local_only_first_frame_never_asks_jev(self):
        """MAUSBOT-JOB-01: a --local-only real-footage cut sent its first frame to Jev from QC. A local pack goes to a person."""
        def boom(*a, **k):
            raise AssertionError("Jev was asked about a local-only frame")
        with tempfile.TemporaryDirectory() as t:
            vid = Path(t) / "v.mp4"
            __import__("subprocess").run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=s=270x480:d=1:r=30", str(vid)], check=True)
            r = by_id(ck.first_frame_checks(vid, Path(t), ask=boom, local=True))
            self.assertFalse((Path(t) / "first-frame.png").exists())
        for cid in ("hook.first_frame", "rules.ai_person"):
            self.assertEqual((r[cid]["level"], r[cid]["pass"]), ("human", False))
            self.assertIn("local-only", r[cid]["value"])

    def test_jev_ask_refuses_images_when_local_only(self):
        import os
        from unittest import mock
        from cut import jev
        sent = []
        with mock.patch.dict(os.environ, {jev.LOCAL_ONLY_ENV: "1"}):
            with self.assertRaises(jev.LocalOnlyRefused):
                jev.ask({"x": 1}, {"q": jev.yes_no("q?")}, {"img": Path("/nope.png")}, step="t", runner=sent.append)
        self.assertEqual(sent, [])


class RemovedWordsTests(unittest.TestCase):
    def take(self):
        return {"L1-t1": {"words": [{"w": "this", "s": 0.5, "e": 0.8}, {"w": "um", "s": 1.0, "e": 1.2}, {"w": "ready", "s": 1.6, "e": 2.0}]}}

    def edl(self, removed):
        return {"picked_takes": {"L1-t1": "L1"}, "words": [{"take": "L1-t1", "src_s": 0.5}, {"take": "L1-t1", "src_s": 1.6}],
                "removed": [{"take": "L1-t1", "words": removed}] if removed is not None else []}

    def test_recorded_filler_is_fine(self):
        p, n = ck.removed_words_problems(self.edl([{"w": "um", "s": 1.0, "e": 1.2, "kind": "filler"}]), self.take())
        self.assertEqual((p, n), ([], 3))

    def test_unrecorded_word_is_a_problem(self):
        p, _ = ck.removed_words_problems(self.edl(None), self.take())
        self.assertEqual(len(p), 1)

    def test_negation_or_undecided_content_is_a_problem(self):
        t = self.take()
        t["L1-t1"]["words"][1]["w"] = "not"
        p, _ = ck.removed_words_problems(self.edl([{"w": "not", "s": 1.0, "e": 1.2, "kind": "negation"}]), t)
        self.assertIn("negation", p[0]["why"])
        p, _ = ck.removed_words_problems(self.edl([{"w": "um", "s": 1.0, "e": 1.2, "kind": "content"}]), self.take())
        self.assertIn("decision", p[0]["why"])
        p, _ = ck.removed_words_problems(self.edl([{"w": "um", "s": 1.0, "e": 1.2, "kind": "content", "decision": "aside"}]), self.take())
        self.assertEqual(p, [])

    def test_missing_take_is_a_problem(self):
        p, _ = ck.removed_words_problems(self.edl([]), {})
        self.assertEqual(len(p), 1)


class PublishScanTests(unittest.TestCase):
    def test_real_code_is_clean(self):
        r = ck.publish_scan(Path(__file__).resolve().parents[2])
        self.assertGreater(r["files"], 10)
        self.assertEqual(r["hits"], [])

    def test_network_import_and_posting_host_are_found(self):
        with tempfile.TemporaryDirectory() as t:
            for sub in ("cut", "qc"):
                (Path(t) / sub).mkdir()
            (Path(t) / "cut" / "x.py").write_text("import requests\n")
            (Path(t) / "qc" / "y.py").write_text("U = 'https://graph." + "instagram.com/v1'\n")
            r = ck.publish_scan(Path(t))
        self.assertEqual(len(r["hits"]), 2)


class SensitiveCheckTests(unittest.TestCase):
    def scan(self, **over):
        s = {"unmasked_hits": 0, "masked_hits": 0, "frames": 60, "ocr_frames": 60, "jev_frames": 30, "jev_expected": 30, "jev_ok": True,
             "jev_note": "", "video_sha256": "a" * 64, "excerpts": {"residual_hits": 0, "frames": 20, "ocr_frames": 20, "jev_ok": True, "jev_frames": 10, "jev_expected": 10}}
        s.update(over)
        return s

    def run_(self, s, tick=None):
        return by_id(ck.sensitive(s, video_sha="a" * 64, duration=30.0, tick=tick))

    def test_clean_scan_passes_but_the_tick_is_still_human(self):
        r = self.run_(self.scan())
        self.assertTrue(all(r[k]["pass"] for k in ("sensitive.hits", "sensitive.file", "sensitive.coverage", "sensitive.jev", "sensitive.excerpts")))
        self.assertFalse(r["sensitive.human_tick"]["pass"])
        self.assertEqual(r["sensitive.human_tick"]["level"], "human")

    def test_scan_of_another_file_fails(self):
        self.assertFalse(self.run_(self.scan(video_sha256="b" * 64))["sensitive.file"]["pass"])

    def test_short_or_partial_coverage_fails(self):
        self.assertFalse(self.run_(self.scan(frames=20, ocr_frames=20))["sensitive.coverage"]["pass"])
        self.assertFalse(self.run_(self.scan(ocr_frames=55))["sensitive.coverage"]["pass"])

    def test_jev_gap_fails(self):
        self.assertFalse(self.run_(self.scan(jev_ok=False))["sensitive.jev"]["pass"])
        self.assertFalse(self.run_(self.scan(jev_frames=10))["sensitive.jev"]["pass"])

    def test_excerpt_residual_or_missing_record_fails(self):
        self.assertFalse(self.run_(self.scan(excerpts={"residual_hits": 1, "frames": 20, "ocr_frames": 20, "jev_ok": True, "jev_frames": 10, "jev_expected": 10}))["sensitive.excerpts"]["pass"])
        self.assertFalse(self.run_(self.scan(excerpts=None))["sensitive.excerpts"]["pass"])

    def test_only_a_verified_tick_turns_the_tick_on(self):
        self.assertTrue(self.run_(self.scan(), {"ok": True, "approver": "devin", "digest": "d" * 64, "reasons": []})["sensitive.human_tick"]["pass"])
        self.assertFalse(self.run_(self.scan(), {"ok": False, "reasons": ["no approval"], "digest": None})["sensitive.human_tick"]["pass"])
        # a pack file named tick.json in the scan record changes nothing
        self.assertFalse(self.run_(self.scan(human_tick={"by": "me"}))["sensitive.human_tick"]["pass"])


if __name__ == "__main__":
    unittest.main()


class ConfirmBannedFramesTests(unittest.TestCase):
    """The 1 fps OCR read of dim terminal text came back as 'results P' for 'result: PASS' and hit the banned word. A second read decides."""

    class Hg7:
        def __init__(self, second):
            self.second = second

        def scan_text(self, text, pol, where):
            return [f"{where}: banned phrase 'results': '{text[:10]}'"] if self.second in text else []

    def test_only_banned_phrase_frame_hits_are_second_read_and_non_frame_findings_stay(self):
        import re
        from qc import runner
        self.assertTrue(re.match(runner._FRAME_HIT, "frame at 22s: banned phrase 'results': 'x'"))
        self.assertTrue(re.match(runner._FRAME_HIT, "frame at 22s: shows a price (price_approved is false): '$5'"))
        self.assertIsNone(re.match(runner._FRAME_HIT, "frame at 22s: shows the withheld product name (name_approved is false): 'x'"))
        self.assertIsNone(re.match(runner._FRAME_HIT, "hook: banned phrase 'best'"))
        kept, dropped = runner.confirm_banned_frames(Path("/nonexistent.mp4"), ["hook: banned phrase 'best'", "frame at 3s: price '$5'"], None, self.Hg7("zz"), Path(tempfile.mkdtemp()))
        self.assertEqual((len(kept), dropped), (2, []))

    def test_a_price_hit_needs_a_second_read_and_a_real_price_stands(self):
        """P13-D8-7: '€ 0' read from a dim cursor glyph failed one render of three identical edits. A price on screen reads again; noise does not."""
        import shutil
        import subprocess
        from qc import runner

        class PriceHg7:
            def __init__(self, text):
                self.text = text

            def scan_text(self, t, pol, where):
                return [f"{where}: shows a price (price_approved is false): {t[:6]!r}"] if self.text in t else []

        tmp = Path(tempfile.mkdtemp())
        try:
            from cut import seeded
            png = seeded._plant_png(tmp / "p.png", "$49 per month", y=900, size=72)
            vid = tmp / "v.mp4"
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-loop", "1", "-i", str(png), "-t", "1", "-r", "5", "-pix_fmt", "yuv420p", str(vid)],
                           capture_output=True)
            self.assertTrue(vid.is_file())
            f = ["frame at 0s: shows a price (price_approved is false): 'x'"]
            kept, dropped = runner.confirm_banned_frames(vid, f, None, PriceHg7("49"), tmp)
            self.assertEqual((kept, dropped), (f, []))
            kept, dropped = runner.confirm_banned_frames(vid, f, None, PriceHg7("zzzz"), tmp)
            self.assertEqual((kept, dropped), ([], f))
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

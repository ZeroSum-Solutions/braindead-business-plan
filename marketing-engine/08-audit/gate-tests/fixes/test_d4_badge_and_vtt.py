"""D4 badge and WebVTT regressions; all media and service boundaries stay offline."""
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("d4_badge_vtt", ENGINE / "08-audit/checks/D4.py")
d4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d4)

HOOK = "Nothing works yet we start anyway"
CAPTION = "A separate spoken caption"
ENDING = "Which roadmap should we choose?"


def rows(*lines):
    return [dict(block_num=str(i), par_num="1", line_num="1", top=str(top),
                 left=str(40 + 100 * j), height="30", text=word)
            for i, (text, top) in enumerate(lines, 1) for j, word in enumerate(text.split())]


def vtt(text):
    return f"WEBVTT\n\n00:00.200 --> 00:01.600\n{text}\n"


def speech():
    return {"text": CAPTION, "words": d4.words(CAPTION),
            "spans": [[.2, .4], [.5, .7], [.8, 1.0], [1.1, 1.6]]}


class BadgeAndVtt(unittest.TestCase):
    def test_same_day_badges_use_the_day_label_validation_forms(self):
        for n in (1, 7, 10):
            for badge in (f"DAY {n}", f"DAY {n:02d}", f"DAY O{n}", f"DAY{n}"):
                with self.subTest(day=n, badge=badge), patch.object(d4.daylib, "DAY", f"day{n:02d}"):
                    self.assertEqual(d4.hook_words(rows((badge, 310), (HOOK, 550)), d4.words(HOOK), []),
                                     d4.words(HOOK))

    def test_wrong_day_extra_label_words_and_label_outside_zone_still_count(self):
        for badge, top in (("DAY 2", 310), ("DAY 1 extra words", 310), ("DAY 1", 370)):
            with self.subTest(badge=badge, top=top), patch.object(d4.daylib, "DAY", "day01"):
                got = d4.hook_words(rows((badge, top), (HOOK, 550)), d4.words(HOOK), [])
                self.assertEqual(got, d4.words(badge + " " + HOOK))
                self.assertGreater(len(got), 7)

    def test_vtt_markup_and_entities_become_displayed_text(self):
        for markup in ("<i>A separate spoken caption</i>",
                       "<v Narrator><c.highlight>A <b>separate</b> spoken caption</c></v>",
                       "A&nbsp;separate spoken <00:01.100>caption",
                       "&#65; separate spoken caption"):
            with self.subTest(markup=markup):
                cues = d4.caption_cues(vtt(markup))
                self.assertEqual(cues, [(.2, 1.6, CAPTION)])
                self.assertEqual(d4.verified_cues(cues, speech()), cues)
                self.assertEqual(d4.hook_words(rows((HOOK, 550), (CAPTION, 1100)), d4.words(HOOK),
                                              [d4.words(t) for _, _, t in d4.verified_cues(cues, speech())]),
                                 d4.words(HOOK))

    def test_entities_decode_once_after_tags_are_removed(self):
        text = "<i>We&#39;re here &amp; ready &lt;i&gt; literal &lt;/i&gt; &amp;lt;</i>"
        self.assertEqual(d4.caption_cues(vtt(text))[0][2], "We're here & ready <i> literal </i> &lt;")

    def test_markup_cannot_make_unspoken_or_mistimed_captions_exempt(self):
        for text, evidence in (("<i>with seven more words right here now</i>", speech()),
                               (f"<i>{CAPTION}</i>", dict(speech(), spans=[[2, 2.2]] * 4))):
            with self.subTest(text=text):
                cues = d4.caption_cues(vtt(text))
                verified = d4.verified_cues(cues, evidence)
                self.assertEqual(verified, [])
                displayed = cues[0][2]
                got = d4.hook_words(rows((HOOK, 550), (displayed, 1100)), d4.words(HOOK), verified)
                self.assertEqual(got, d4.words(HOOK + " " + displayed))
                self.assertGreater(len(got), 7)

    def test_measure_accepts_normalized_badge_and_tagged_spoken_and_closing_cues(self):
        with tempfile.TemporaryDirectory(prefix="d4-badge-vtt-") as temp:
            shared = Shared(Path(temp), "d4-badge-vtt")
            self.addCleanup(shared.close)
            ctx = Ctx(shared, "D4")
            pack = ctx.path(d4.daylib.rel("v1"))
            pack.mkdir(parents=True)
            (pack / "inputs.json").write_text(json.dumps({"hook": HOOK}))
            (pack / "edl.json").write_text(json.dumps({"first_word_s": .2}))
            script = pack / "script.json"
            script.write_text(json.dumps({"ending": {"type": "question", "line": "end"},
                                          "lines": [{"id": "end", "text": ENDING}]}))
            (pack / "manifest.json").write_text(json.dumps({"inputs": [
                {"role": "script", "path": "script.json", "sha256": ctx.sha(script)}]}))
            (pack / "captions.vtt").write_text(vtt(f"<i>{CAPTION}</i>") +
                "\n00:02.000 --> 00:02.480\n<b>Which roadmap should we choose&#63;</b>\n")
            (pack / "cut-sheet.md").write_text(HOOK + "\n" + ENDING)
            work = Path(temp) / "work"
            work.mkdir()
            pngs = [work / f"frame-{i}.png" for i in range(5)]
            readings = [rows(("DAY 1", 310), (HOOK, 550), (CAPTION, 1100)) for _ in range(4)]
            readings.append(rows((ENDING, 550)))

            def sh(argv, **kwargs):
                if argv[0] == "ffmpeg" and Path(argv[-1]).suffix == ".png":
                    Path(argv[-1]).touch()
                return Cmd(argv, 0, "YAVG=100", .001, stdout="01")

            def onset(*args, evidence, **kwargs):
                evidence.update(speech())
                return .2

            with patch.object(ctx, "sh", side_effect=sh), \
                    patch.object(d4, "frame_times", return_value=[0, .5, 1, 1.5, 2.5]), \
                    patch.object(d4, "frames", return_value=pngs), \
                    patch.object(d4, "scan", return_value=readings), \
                    patch.object(d4, "speech_onset", side_effect=onset), \
                    patch.object(d4, "ocr", return_value="DAY 1"), \
                    patch.object(d4, "jev_image", side_effect=lambda path: path), \
                    patch.object(d4.daylib, "qc_part", return_value=("fixture QC", True, "")), \
                    patch.object(d4.checklib, "jev_noul", side_effect=lambda images, questions:
                                 {key: .99 for key in questions}):
                parts = d4.measure(ctx, work, "v1")
            self.assertTrue(all(ok for _, ok, _ in parts), parts)


if __name__ == "__main__":
    unittest.main()

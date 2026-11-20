"""Tests for `engine script lint` (lint.py): a clean script passes, each rule fails when its fault is planted."""
from __future__ import annotations

import json
import unittest

from script import lint

RULES = lint.load_rules()
CLAIMS = {"banned_phrases": ["guaranteed", "passive income", "#1"], "banned_patterns": [r"\bmake \$\d+"],
          "price_patterns": [r"\$\s?\d[\d,]*(?:\.\d+)?", r"\b\d[\d,]*\s?(?:dollars|usd)\b"]}
BRAND = {"name_approved": False, "price_approved": False, "name": "Hidden Name", "product_name": "Hidden Product",
         "name_candidates": ["Candidate One"]}

GOOD = """---
day: 1
date: 2026-11-23
pillar: story
format: short
target_seconds: 30
event: evt_0001
evidence:
  - https://github.com/ZeroSum-Solutions/zs-agent-business/pull/5
  - human: Devin said the name pick is on Monday
ending_type: stakes
ending_known: true
---

## Hook
Picture: Devin at the desk, the plan open on the laptop.
On-screen text: "Three of us. No product name yet."
First line: "We still have no name."

## Script
We still have no name. Three of us started on the same day. Devin builds it. Alex sells it. Meagan makes it look right. We kept a log of every decision since the first meeting. The first big one was the date: soft launch on January 14, public on January 27. Then hours. Devin gets forty a week, Alex fifteen, Meagan fifteen. Then the channel. We picked short video, shot on a phone, no actors. Today we vote on the name. I will show you the result tomorrow, whatever it is.

## Cuts
0:00 close on Devin. 0:08 the decisions log scrolling. 0:20 the three names on a whiteboard.

## On-screen text
0:00 Three of us. No product name yet.
0:12 Soft launch January 14.
0:24 Name vote today.

## Ending
Line: "Tomorrow I show you the name we picked, even if it is the wrong one."

## Caption
Day 1. Three people, one plan, no name yet.

## Check before posting
- Name placeholder stays unset until the vote is recorded.

## Shots
Framing: waist up, window light on the left.
Location: the desk at home.
Capture: vertical 9:16, 4K, 30 fps
"""


def good(**subs) -> str:
    t = GOOD
    for a, b in subs.items():
        t = t.replace(a.replace("__", " "), b)
    return t


def run(text: str, events: set | None = None, rules: dict | None = None):
    return lint.lint_text(text, rules=rules or RULES, claims=CLAIMS, brand=BRAND, known_events=events)


def ids(rep) -> set:
    return {f.id.split(".")[0] if f.id.startswith("S11") else f.id for f in rep.findings if f.severity == "error"}


class CleanScript(unittest.TestCase):
    def test_clean_script_passes(self):
        rep = run(GOOD, {"evt_0001"})
        self.assertTrue(rep.ok, [f.as_dict() for f in rep.findings])

    def test_hook_stats(self):
        rep = run(GOOD)
        self.assertEqual(rep.stats["hook_words"], 7)
        self.assertLessEqual(rep.stats["hook_seconds"], 2.0)


class PlantedFailures(unittest.TestCase):
    def test_nine_word_hook_and_begging_ending_fail(self):
        """The done_when test: a 9-word hook plus a begging ending must fail."""
        bad = good(**{
            "Three of us. No product name yet.": "Here is why we have no product name yet",
            "Tomorrow I show you the name we picked, even if it is the wrong one.": "Like and follow for more of this.",
        })
        rep = run(bad)
        self.assertFalse(rep.ok)
        got = ids(rep)
        self.assertIn("S03", got)
        self.assertIn("S08", got)
        self.assertIn("S09", got)
        self.assertTrue(any("9 words" in f.msg for f in rep.findings), [f.msg for f in rep.findings])

    def test_missing_section(self):
        rep = run(GOOD.replace("## Shots", "## Notes"))
        self.assertIn("S01", ids(rep))

    def test_unknown_pillar(self):
        self.assertIn("S02", ids(run(good(**{"pillar: story": "pillar: hustle"}))))

    def test_slow_spoken_hook(self):
        rep = run(good(**{
            'First line: "We still have no name."':
            'First line: "We have no name for this business yet and nobody knows why we keep going."'}))
        self.assertIn("S04", ids(rep))

    def test_hook_opens_with_greeting(self):
        rep = run(good(**{'First line: "We still': 'First line: "Hey everyone, we still'}))
        self.assertIn("S05", ids(rep))

    def test_day_count_first_is_not_a_hook(self):
        rep = run(good(**{'On-screen text: "Three of us. No product name yet."': 'On-screen text: "Day 1 of 66"'}))
        self.assertIn("S05", ids(rep))

    def test_too_short(self):
        rep = run(GOOD.replace(GOOD.split("## Script")[1].split("## Cuts")[0], "\nWe still have no name. That is all.\n\n"))
        self.assertIn("S06", ids(rep))

    def test_emoji_and_exclamation(self):
        self.assertIn("S07", ids(run(GOOD.replace("Name vote today.", "Name vote today \U0001F525"))))
        self.assertIn("S07", ids(run(GOOD.replace("Name vote today.", "Name vote today!"))))

    def test_shouting_on_screen(self):
        self.assertIn("S07", ids(run(GOOD.replace("Name vote today.", "NAME VOTE HAPPENS TODAY"))))

    def test_question_ending_must_be_a_question(self):
        t = good(**{"ending_type: stakes": "ending_type: question"})
        self.assertIn("S08", ids(run(t)))

    def test_stakes_ending_needs_a_stake(self):
        t = good(**{"Tomorrow I show you the name we picked, even if it is the wrong one.": "That is where we are."})
        self.assertIn("S08", ids(run(t)))

    def test_begging_variants(self):
        for line in ("Follow for part two.", "Comment below and tell me.", "Link in bio.", "Share this with a friend.",
                     "Smash that subscribe button."):
            t = good(**{"Day 1. Three people, one plan, no name yet.": line})
            self.assertIn("S09", ids(run(t)), line)

    def test_evidence_needs_link_or_human_note(self):
        t = GOOD.replace("  - https://github.com/ZeroSum-Solutions/zs-agent-business/pull/5\n  - human: Devin said the name pick is on Monday\n",
                         "  - trust me\n")
        self.assertIn("S10", ids(run(t)))

    def test_http_evidence_flagged(self):
        t = GOOD.replace("https://github.com/ZeroSum", "http://github.com/ZeroSum")
        self.assertIn("S10", ids(run(t)))

    def test_event_must_exist(self):
        self.assertIn("S10", ids(run(GOOD, {"evt_9999"})))

    def test_claims_rules(self):
        self.assertIn("S11", ids(run(good(**{"Devin builds it.": "Devin builds it. Guaranteed results."}))))      # rule 2
        self.assertIn("S11", ids(run(good(**{"Devin builds it.": "Devin builds it. It costs $49 a month."}))))   # rule 3
        self.assertIn("S11", ids(run(good(**{"Devin builds it.": "Devin builds it. Alex has another business."}))))
        self.assertIn("S11", ids(run(good(**{"Devin builds it.": "Devin builds it. Mark tested it."}))))         # rule 5
        self.assertIn("S11", ids(run(good(**{"Devin builds it.": "Devin builds it. Candidate One won."}))))      # rule 6
        self.assertIn("S11", ids(run(good(**{"Devin builds it.": "Devin builds it. An AI avatar reads it."})))) # rule 7

    def test_name_placeholder_is_not_a_name(self):
        rep = run(good(**{"Devin builds it.": "Devin builds it. [NAME] is coming."}))
        self.assertTrue(rep.ok, [f.as_dict() for f in rep.findings])

    def test_shots_need_capture(self):
        self.assertIn("S12", ids(run(GOOD.replace("Capture: vertical 9:16, 4K, 30 fps", "Capture: phone"))))
        self.assertIn("S12", ids(run(GOOD.replace("Location: the desk at home.\n", ""))))

    def test_unknown_ending_needs_two(self):
        t = good(**{"ending_known: true": "ending_known: false"})
        self.assertIn("S13", ids(run(t)))
        two = t.replace('Line: "Tomorrow I show you the name we picked, even if it is the wrong one."',
                        'A (if the vote lands): "Tomorrow I show you the name we picked."\nB (if the vote splits): "Tomorrow we vote again, and I show you."')
        self.assertTrue(run(two).ok, [f.as_dict() for f in run(two).findings])


class Critique(unittest.TestCase):
    def doc(self, **kw):
        d = {"reviewers": {
            "sol": {"model": "gpt-6.1-sol", "family": "openai", "findings": [{"id": "s1", "text": "x"}]},
            "carbon": {"model": "gemini-4-neon-medium", "family": "google", "findings": [{"id": "c1", "text": "y"}]}},
            "merged": {"accepted": [{"from": "sol", "finding": "s1", "applied_text": "Three of us. No product name yet."}],
                       "rejected": [{"from": "carbon", "finding": "c1", "reason": "the hook already starts on the moment"}], "reason": ""}}
        d.update(kw)
        return d

    def test_valid(self):
        self.assertEqual(lint.check_critique(self.doc(), GOOD), [])

    def test_missing_reviewer(self):
        d = self.doc()
        del d["reviewers"]["carbon"]
        self.assertTrue(lint.check_critique(d, GOOD))

    def test_accepted_change_must_be_in_script(self):
        d = self.doc()
        d["merged"]["accepted"][0]["applied_text"] = "words that are not in the script anywhere"
        self.assertTrue(lint.check_critique(d, GOOD))

    def test_reason_only_is_accepted(self):
        d = self.doc()
        d["merged"] = {"accepted": [], "rejected": [{"from": "sol", "finding": "s1", "reason": "the hook already starts on the moment"},
                                                      {"from": "carbon", "finding": "c1", "reason": "the facts say otherwise"}],
                       "reason": "Both reviewers called the draft clean."}
        self.assertEqual(lint.check_critique(d, GOOD), [])

    def test_no_findings(self):
        d = self.doc()
        d["reviewers"]["sol"]["findings"] = []
        self.assertTrue(lint.check_critique(d, GOOD))

    def test_a_finding_cannot_disappear(self):
        d = self.doc()
        d["merged"]["rejected"] = []                                                   # carbon c1 has no decision
        self.assertTrue(any("no decision" in f.msg for f in lint.check_critique(d, GOOD)))

    def test_decision_must_point_at_a_real_finding(self):
        d = self.doc()
        d["merged"]["rejected"][0]["finding"] = "nope"
        msgs = " ".join(f.msg for f in lint.check_critique(d, GOOD))
        self.assertIn("does not exist", msgs)
        d = self.doc()
        d["merged"]["rejected"][0]["from"] = "grok"
        self.assertIn("does not exist", " ".join(f.msg for f in lint.check_critique(d, GOOD)))

    def test_a_finding_is_decided_once(self):
        d = self.doc()
        d["merged"]["rejected"].append({"from": "sol", "finding": "s1", "reason": "also no"})
        self.assertIn("more than once", " ".join(f.msg for f in lint.check_critique(d, GOOD)))

    def test_reviewer_identity_is_checked(self):
        d = self.doc()
        d["reviewers"]["sol"]["model"] = "some-model"
        self.assertIn("expected one of", " ".join(f.msg for f in lint.check_critique(d, GOOD)))
        d = self.doc()
        d["reviewers"]["carbon"]["family"] = "openai"
        self.assertIn("family", " ".join(f.msg for f in lint.check_critique(d, GOOD)))

    def test_finding_ids_are_unique(self):
        d = self.doc()
        d["reviewers"]["sol"]["findings"].append({"id": "s1", "text": "again"})
        self.assertIn("repeated id", " ".join(f.msg for f in lint.check_critique(d, GOOD)))


def as_day(n: int, text: str = GOOD) -> str:
    from datetime import date, timedelta
    return text.replace("day: 1\n", f"day: {n}\n", 1).replace("date: 2026-11-23", f"date: {date(2026, 11, 23) + timedelta(days=n - 1)}", 1)


class MeaganAndWeek(unittest.TestCase):
    def test_meagan_only_in_the_video_she_said_yes_to(self):
        with_meagan = GOOD.replace("Framing: waist up, window light on the left.", "Framing: Meagan at the desk, window light on the left.")
        self.assertEqual(lint.meagan_days(RULES), set(), "no yes on record yet: she is in no video")
        self.assertIn("S15", ids(run(with_meagan)))                                     # Day 1 without her yes: refused
        said_yes_first = dict(RULES, meagan_on_camera_days=[1])
        self.assertNotIn("S15", ids(run(with_meagan, rules=said_yes_first)))           # Day 1 with her yes: allowed
        self.assertIn("S15", ids(run(as_day(2, with_meagan), rules=said_yes_first)))   # Day 2: never
        self.assertEqual(lint.meagan_days(dict(said_yes_first, meagan_on_camera_days=[1, 66])), {1},
                         "the first OR the last: at most one video")
        self.assertEqual(lint.meagan_days(dict(said_yes_first, meagan_on_camera_days=[8])), set(), "Day 8 is neither")

    def test_date_must_be_real(self):
        self.assertIn("S01", ids(run(GOOD.replace("date: 2026-11-23", "date: 2026-13-45"))))

    def test_week_needs_each_day_once_with_its_date(self):
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as td:
            wd = Path(td)
            for n in (1, 2, 3):
                (wd / f"day-{n:02d}.md").write_text(as_day(n))
            (wd / "day-04.md").write_text(as_day(3))                                    # says Day 3 inside day-04.md
            reps, wk = lint.lint_week(wd, check_events=False, check_critique_file=False)
            msgs = " ".join(f.msg for f in wk)
            self.assertIn("missing", msgs)                                              # Days 5 to 8
            self.assertIn("day-04.md says Day 3", msgs)
            (wd / "day-09.md").write_text(as_day(9))
            reps, wk = lint.lint_week(wd, check_events=False, check_critique_file=False)
            self.assertIn("unexpected ['day-09.md']", " ".join(f.msg for f in wk))

    def test_week_date_is_checked_against_the_day(self):
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as td:
            wd = Path(td)
            for n in range(1, 9):
                (wd / f"day-{n:02d}.md").write_text(as_day(n))
            (wd / "day-05.md").write_text(as_day(5).replace("date: 2026-11-27", "date: 2026-11-28"))
            reps, wk = lint.lint_week(wd, check_events=False, check_critique_file=False)
            self.assertIn("day-05.md is dated 2026-11-28; Day 5 is 2026-11-27", " ".join(f.msg for f in wk))
            (wd / "day-05.md").write_text(as_day(5).replace("date: 2026-11-27", "date: 2026-02-30"))
            reps, wk = lint.lint_week(wd, check_events=False, check_critique_file=False)
            self.assertIn("not a real calendar date", " ".join(f.msg for f in wk))

    def test_later_batch_week(self):
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as td:
            wd = Path(td)
            (wd / "day-09.md").write_text(as_day(9))
            reps, wk = lint.lint_week(wd, first_day=9, last_day=9, check_events=False, check_critique_file=False)
            self.assertEqual([f.id for f in wk], [])


class Parsing(unittest.TestCase):
    def test_no_front_matter(self):
        self.assertIn("S01", ids(run("## Hook\nPicture: x\n")))

    def test_hook_seconds(self):
        self.assertLess(lint.hook_seconds("We have no name yet.", RULES), 2.0)
        self.assertGreater(lint.hook_seconds("Hold on. " * 4, RULES), 2.0)

    def test_strip_stage(self):
        self.assertEqual(lint.strip_stage("We (laughs) go {{cut}} now"), "We go now")

    def test_rules_file_is_valid_json(self):
        self.assertEqual(set(RULES["pillars"]), {"story", "decisions", "aeo", "build", "human"})
        json.dumps(RULES)


if __name__ == "__main__":
    unittest.main()

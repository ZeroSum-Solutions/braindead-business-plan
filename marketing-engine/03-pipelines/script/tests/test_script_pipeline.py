"""The whole week end to end with fake lanes: mine, plan, hooks, draft, critique, write. No model is called."""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import tempfile
import unittest
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve()
REAL_ROOT = HERE.parents[3]


def _vec(text: str):
    h = hashlib.sha256(text.encode()).digest()
    return [b / 255 for b in h[:8]]


FACTS = [{"id": f"D{i:02d}", "kind": "decision", "date": f"2026-11-{10 + i:02d}", "zab": "ZAB-1",
          "text": f"The team decided item {i} about the plan and wrote it in the log.", "links": [f"https://github.com/ZeroSum-Solutions/zs-agent-business/pull/{i}"],
          "human": ""} for i in range(1, 11)]
FACTS.append({"id": "E01", "kind": "engine-review", "date": "2026-11-19", "zab": "ZAB-68", "text": "A second model reviewed the first engine code.",
              "links": [], "human": "human: build record `x.md` in the working tree"})
FACTS2 = FACTS + [{"id": f"D{i:02d}", "kind": "decision", "date": f"2026-11-{10 + i:02d}", "zab": "ZAB-1",
                   "text": f"The team decided item {i} about the plan and wrote it in the log.",
                   "links": [f"https://github.com/ZeroSum-Solutions/zs-agent-business/pull/{i}"], "human": ""} for i in range(11, 21)]
PILLARS = ["story", "decisions", "aeo", "build", "human"]
WORDS = "we sat down and wrote the plan on a small whiteboard then argued about it until the coffee ran cold".split()


def body(n: int) -> str:
    out = []
    while len(" ".join(out).split()) < n:
        out.append(" ".join(WORDS[:8]).capitalize() + ".")
    return " ".join(out)


class Fake:
    """Every lane, with switches a test sets: `jev_mode` (ok, down, hype3, nosupport), `merge_mode` (normal, undecided,
    undecided_once, hookfix), `seed` (the planner's hook seed), `retitle_on_retry`."""

    def __init__(self):
        self.calls = []
        self.jev_mode = "ok"
        self.merge_mode = "normal"
        self.seed = "We still wrote it down"
        self.retitle_on_retry = True
        self.deepseek_error = None
        self.deepseek_lines = None
        self.variant_calls = 0
        self._merge_calls = 0

    def sonnet(self, prompt, step):
        self.calls.append(step)
        if step == "mine-events":
            pack = re.search(r"<<DATA FACT PACK \w+>>(.*?)<<END", prompt, re.S).group(1)
            nums = sorted({int(n) for n in re.findall(r"\bD(\d{2})\b", pack)})
            return [{"fact_ids": [f"D{i:02d}"], "pillar": PILLARS[i % 5], "actor": "team", "happened_on": f"2026-11-{10 + i:02d}",
                     "summary": "The team sat down together and wrote the plan on a whiteboard and then argued about every line of it for a long while.",
                     "viewer_learns": "How three people agree on a plan.", "privacy": "public", "needs_footage": "The whiteboard."} for i in nums] \
                + [{"fact_ids": ["D01"], "pillar": "story", "summary": "A price of $49 a month.", "privacy": "public"}]    # must be rejected
        if step.startswith("hook-variants"):
            return self.variants(step)
        return self.sections(prompt)

    def sections(self, prompt):
        hook = re.search(r"Use these exact words as the first line and the on-screen hook: (.+)", prompt).group(1).strip()
        fmt = re.search(r"FORMAT\b.*?\n(\w+), target", prompt, re.S).group(1)
        n = {"short": 80, "recap": 200, "moment": 25}[fmt]
        known = "The ending is NOT known" in prompt
        ends = [{"label": "A", "when": "if the vote lands", "text": "Tomorrow we show you the pick."},
                {"label": "B", "when": "if the vote splits", "text": "Tomorrow we vote again and show you."}] if known else \
               [{"label": "", "when": "", "text": "Tomorrow we show you what comes next."}]
        return {"picture": "Three people at a table.", "onscreen_hook": hook, "first_line": hook, "script": hook + " " + body(n),
                "cuts": "0:00 table. 0:10 board.", "onscreen_text": ["0:00 " + hook], "endings": ends, "caption": "A plain caption.",
                "check_before_posting": ["Check the date."],
                "shots": {"framing": "waist up", "location": "the kitchen table", "capture": "vertical 9:16, 4K, 30 fps", "list": ["Table", "Board"]}}

    def plan(self, prompt, step):
        events = re.findall(r"^\[(\d+)\] pillar=(\w+)", prompt, re.M)
        days = [(int(d), wd) for d, wd in re.findall(r"^Day (\d+): (\w+day) ", prompt, re.M)]
        free = dict(events)
        items = []
        for d, wd in days:
            want = PILLARS[(d - 1) % 5] if d > 1 else "story"
            idx = next((i for i, p in free.items() if p == want), None) or next(iter(free))
            pillar = free.pop(idx)
            recap = d > 1 and wd == "Monday"
            retitle = self.retitle_on_retry and not step.endswith("-0")
            items.append({"day": d, "event": int(idx), "pillar": pillar, "format": "recap" if recap else "short",
                          "target_seconds": 90 if recap else 30, "ending_type": "stakes", "ending_known": not (d == 1 or recap),
                          "title": f"{'Replan' if retitle else 'Plan'} day {d}", "angle": "Three people agree on a plan.",
                          "hook_seed": self.seed, "needs_footage": "The board.", "next_day_tease": "Tomorrow, the next decision."})
        return items

    def opus(self, prompt, step):
        self.calls.append(step)
        if step.startswith("plan-week"):
            return self.plan(prompt, step)
        if step.startswith("critique-merge"):
            self._merge_calls += 1
            sec = json.loads(re.search(r"SHEET [0-9a-f]+>>\n(.*?)\n<<END", prompt, re.S).group(1))
            sec["caption"] = "A calmer plain caption."
            sol = {"from": "sol", "finding": "f1", "applied_text": "A calmer plain caption."}
            carbon = {"from": "carbon", "finding": "f1", "reason": "the hook already starts on the moment"}
            out = {"sections": sec, "accepted": [sol], "rejected": [carbon], "reason": "Sol's caption fix taken."}
            if self.merge_mode == "undecided" or (self.merge_mode == "undecided_once" and "without a decision" not in prompt):
                out["rejected"] = []                                # carbon's finding has no decision
            if self.merge_mode == "hookfix":
                old = sec["onscreen_hook"]
                sec["onscreen_hook"] = sec["first_line"] = "We wrote the plan down"
                sec["script"] = sec["script"].replace(old, "We wrote the plan down", 1)
            return out
        if step.startswith("final-") or step.startswith("repair-"):
            return self.sections(prompt)
        raise AssertionError(step)

    def sol(self, prompt, step):
        return {"verdict": "revise", "claims_checked": [{"claim": "the plan was written", "supported_by": "D01"}],
                "findings": [{"id": "f1", "severity": "warn", "quote": "A plain caption.", "problem": "dull", "fix": "A calmer plain caption."}]}

    def carbon(self, prompt, step):
        return {"verdict": "ship", "claims_checked": [{"claim": "all", "supported_by": "D01"}],
                "findings": [{"id": "f1", "severity": "nit", "quote": "x", "problem": "ok", "fix": "x"}]}

    def grok(self, prompt, step):
        return {"pick": 2, "reason": "reads honest", "scores": [3, 4, 3, 2, 3]}

    def deepseek(self, prompt, step):
        if self.deepseek_error:
            raise self.deepseek_error
        return self.variants(step)

    def variants(self, step=""):
        self.variant_calls += 1
        r2 = step.endswith("-r2")
        if self.deepseek_lines is not None:
            return [{"text": x, "type": "stakes"} for x in self.deepseek_lines]
        subs = ["We", "I", "Nobody", "Three of us", "Our team"]
        verbs = ["wrote it down", "argued all night", "still disagree", "changed the plan", "lost the vote", "kept the whiteboard", "skipped lunch"]
        return [{"text": f"{'Later ' if r2 else ''}{s} {v}".replace("Later We", "Later we").replace("Later I ", "Later I "), "type": ["stakes", "confession", "reveal", "question"][(i + j) % 4]}
                for i, s in enumerate(subs) for j, v in enumerate(verbs)][:50] + [{"text": "Like and follow for more", "type": "stakes"},
                                                                                    {"text": "This changes everything for you now yes", "type": "reveal"}]

    def embed(self, texts):
        return [_vec(t) for t in texts]

    def jev(self, payload: str) -> str:
        from intel.judge import JudgeError
        if self.jev_mode == "down":
            raise JudgeError("Jev is down")
        doc = json.loads(payload)
        ans = {}
        for k, q in doc["questions"].items():
            ins = q["instructions"]
            crit = q["criteria"]
            if "facts" in doc["state"]:                                     # the support gate
                texts = [str(v) for kk, v in doc["state"].items() if kk != "facts"]
                round2 = any(x.startswith("Later") for x in texts)
                y = 0.1 if (self.jev_mode == "nosupport" or (self.jev_mode == "nosupport_round1" and not round2)) else 0.9
                ans[k] = {"choice": "yes" if y > 0.5 else "no", "confidence": 0.9, "probabilities": {"yes": y, "no": round(1 - y, 2)}}
            elif k.startswith("p_"):
                ans[k] = {"choice": "A", "confidence": 0.8, "probabilities": {"A": 0.6, "B": 0.4}}
            elif k.endswith("_strength"):
                ans[k] = {"choice": "strong", "confidence": 0.7, "probabilities": {"strong": 0.7, "ok": 0.2, "weak": 0.1}}
            elif k.endswith("_hype") and self.jev_mode == "hype3" and doc["state"].get(k[:-5], {}).get("title") == "Plan day 3":
                ans[k] = {"choice": "yes", "confidence": 0.9, "probabilities": {"yes": 0.9, "no": 0.1}}
            elif "everyday stranger" in ins:
                ans[k] = {"choice": "yes", "confidence": 0.8, "probabilities": {"yes": 0.8, "no": 0.2}}
            else:
                ans[k] = {"choice": "no", "confidence": 0.9, "probabilities": {"yes": 0.1, "no": 0.9}}
            assert ans[k]["choice"] in crit
        return json.dumps({"answers": ans})


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="script-pipeline-test-"))
        self.root = self.tmp / "marketing-engine"
        (self.root / "04-agents").mkdir(parents=True)
        shutil.copytree(REAL_ROOT / "04-agents" / "roles", self.root / "04-agents" / "roles")
        shutil.copytree(REAL_ROOT / "05-brand", self.root / "05-brand", ignore=shutil.ignore_patterns("fonts", "references"))
        (self.root / "data").mkdir()
        self.acc = self.root / "07-outputs" / "acceptance-01"
        self.week = self.acc / "week"
        os.environ["ZS_ENGINE_ROOT"] = str(self.root)
        self.addCleanup(lambda: (os.environ.pop("ZS_ENGINE_ROOT", None), shutil.rmtree(self.tmp, ignore_errors=True)))
        self.store = None

    def ctx(self, fake=None, facts=FACTS, batch=None, folder=None, rehearsal=True):
        from _lib import runlog
        from _lib.data import Store
        from script import hooks as H, pipeline
        if self.store is None:
            self.store = Store(self.root)
            for i, t in enumerate(["Why did nobody watch", "The sink was full again", "Ten tiny rules for apps", "Look at this old phone"]):
                self.store.append("hooks", {"text": t, "origin": "outlier", "hook_type": "question", "source_url": "https://example.com/v/%d" % i,
                                            "rights_note": "structure only"}, rehearsal=True)
        h = runlog.begin("script", "week", store=self.store, rehearsal=True)
        fake = fake or Fake()
        lanes_ = H.Lanes(sonnet=fake.sonnet, opus=fake.opus, sol=fake.sol, carbon=fake.carbon, grok=fake.grok, deepseek=fake.deepseek,
                         embed=fake.embed, jev=fake.jev)
        batch = batch or pipeline.Batch()
        ctx = pipeline.make_ctx(root=self.root, store=self.store, handle=h, lanes_=lanes_, facts=facts, rehearsal=rehearsal, log=lambda m: None,
                                week_dir=self.acc / (folder or batch.folder), batch=batch)
        orig = H.load_outlier_hooks
        H.load_outlier_hooks = lambda s: [r for r in s.current("hooks", rehearsal=True) if r.get("origin") == "outlier"]
        self.addCleanup(lambda: setattr(H, "load_outlier_hooks", orig))
        return ctx, fake

    def run_week(self, fake=None, **kw):
        from script import pipeline
        ctx, fake = self.ctx(fake, **kw)
        return ctx, pipeline.run_week(ctx), fake


class WeekEndToEnd(Base):
    def test_full_week(self):
        from script import lint
        ctx, doc, fake = self.run_week()
        self.assertEqual(len(doc["days"]), 8)
        self.assertEqual(doc["week"], "2026-W48")
        self.assertTrue(doc["all_lint_ok"], [d for d in doc["days"] if not d["lint_ok"]])
        week = self.week
        for d in range(1, 9):
            self.assertTrue((week / f"day-{d:02d}.md").is_file())
            crit = json.loads((week / f"day-{d:02d}" / "critique.json").read_text())
            self.assertEqual(lint.check_critique(crit, (week / f"day-{d:02d}.md").read_text()), [])
            hk = json.loads((week / f"day-{d:02d}" / "hooks.json").read_text())
            self.assertGreaterEqual(hk["generated"], 35)
            self.assertIn("final", hk)
            self.assertEqual(hk["generator"]["lane"], "deepseek")
            self.assertTrue(any(x["reason"] for x in hk["filter_dropped"]))
        evs = ctx.store.current("events", rehearsal=True)
        self.assertEqual(len(evs), 10)                                                    # the rejected price event never became a row
        self.assertEqual(len(ctx.store.current("ideas", rehearsal=True)), 8)
        self.assertEqual(len(ctx.store.current("scripts", rehearsal=True)), 8)
        reps, wk = lint.lint_week(week, check_events=False)
        self.assertEqual([f.id for f in wk], [])
        self.assertTrue(all(r.ok for r in reps), [(r.path, [f.msg for f in r.findings]) for r in reps if not r.ok])
        mf = json.loads((week / "manifest.json").read_text())
        self.assertTrue(mf["inputs"], "the manifest hashes what the run read")
        roles = {o["role"] for o in mf["outputs"]}
        self.assertTrue({"script", "critique", "hooks", "batch-sheet", "index", "rights"} <= roles, roles)
        self.assertTrue(all(i["sha256"] for i in mf["inputs"]))
        rj = json.loads((week / "rights.json").read_text())                    # HG5: a rights.json beside the postable scripts
        self.assertEqual(rj, mf["rights"])
        self.assertTrue(all(rj[k] for k in ("inputs", "source", "licence", "scope", "ai_disclosure")))
        sheet = (week / "batch.md").read_text()
        self.assertIn("Meagan is on camera only in the one video she said yes to", sheet)
        self.assertNotIn("Day 8.", sheet.split("Meagan")[1][:80])

    def test_resume_uses_the_work_cache(self):
        ctx, _, fake = self.run_week()
        self.assertGreater(len(fake.calls), 0)
        fake2 = Fake()
        from script import pipeline
        ctx.lanes.sonnet, ctx.lanes.opus = fake2.sonnet, fake2.opus
        pipeline.run_week(ctx)
        self.assertEqual(fake2.calls, [])                       # every step came from _work/

    def test_a_changed_input_runs_the_steps_again(self):
        ctx, _, _ = self.run_week()
        from script import pipeline
        fake2 = Fake()
        ctx.lanes.sonnet, ctx.lanes.opus = fake2.sonnet, fake2.opus
        ctx.brand = {**ctx.brand, "probe": 1}                    # a brand flag changed: nothing may be reused
        pipeline.run_week(ctx)
        self.assertTrue(any(s.startswith("draft-day") for s in fake2.calls), fake2.calls)
        self.assertTrue(any(s.startswith("critique-merge") for s in fake2.calls))

    def test_rehearsal_and_live_caches_are_apart(self):
        a, _ = self.ctx(rehearsal=True)
        b, _ = self.ctx(rehearsal=False)
        self.assertNotEqual(a.work, b.work)
        self.assertNotEqual(a.base, b.base)

    def test_repeat_write_adds_no_duplicate_rows(self):
        ctx, _, _ = self.run_week()
        from script import pipeline
        pipeline.run_week(ctx)
        self.assertEqual(len(ctx.store.read("scripts", rehearsal=True)), 8)


class Gates(Base):
    def test_jev_outage_stops_the_week_before_any_draft(self):
        from script import pipeline
        fake = Fake()
        fake.jev_mode = "down"
        with self.assertRaises(pipeline.StepError) as cm:
            self.run_week(fake)
        self.assertIn("no usable answer", str(cm.exception))
        self.assertFalse([s for s in fake.calls if s.startswith(("draft", "final", "critique"))])
        self.assertEqual(len(self.store.current("scripts", rehearsal=True)), 0)

    def test_a_blocked_idea_is_sent_back_to_the_planner(self):
        fake = Fake()
        fake.jev_mode = "hype3"
        ctx, doc, fake = self.run_week(fake)
        self.assertIn("plan-week-1", fake.calls)
        titles = [i["title"] for i in json.loads((ctx.work / "plan.json").read_text())]
        self.assertNotIn("Plan day 3", titles)
        self.assertTrue(all(not i["idea_blocked"] for i in json.loads((ctx.work / "plan.json").read_text())))

    def test_an_idea_that_stays_blocked_is_refused(self):
        from script import pipeline
        fake = Fake()
        fake.jev_mode = "hype3"
        fake.retitle_on_retry = False
        with self.assertRaises(pipeline.StepError) as cm:
            self.run_week(fake)
        self.assertIn("idea gates", str(cm.exception))
        self.assertFalse([s for s in fake.calls if s.startswith("draft")])

    def test_every_hook_rejected_and_an_unsupported_seed_stops_the_day(self):
        from script import pipeline
        fake = Fake()
        fake.jev_mode = "nosupport"
        with self.assertRaises(pipeline.StepError) as cm:
            self.run_week(fake)
        self.assertIn("planner's seed fails the same checks", str(cm.exception))

    def test_a_failed_first_round_gets_one_more_round_with_the_reasons(self):
        fake = Fake()
        fake.jev_mode = "nosupport_round1"                      # round 1 (days 1 to 8) is unsupported; round 2 is clean
        ctx, doc, fake = self.run_week(fake)
        hk = json.loads((self.week / "day-01" / "hooks.json").read_text())
        self.assertEqual(hk["first_round"]["error"], "no variant passed the Jev gates")
        self.assertEqual(fake.variant_calls, 16)                 # two rounds a day, never a third
        self.assertTrue(hk["final"]["text"].startswith("Later"), hk["final"])
        self.assertTrue(doc["all_lint_ok"])

    def test_a_seed_that_breaks_a_filter_is_refused(self):
        from script import pipeline
        fake = Fake()
        fake.deepseek_lines = ["Like and follow for more"]
        fake.seed = "Like and follow for more"
        with self.assertRaises(pipeline.StepError) as cm:
            self.run_week(fake)
        self.assertIn("seed fails", str(cm.exception))

    def test_a_good_seed_passes_the_same_gates(self):
        fake = Fake()
        fake.deepseek_lines = ["Like and follow for more"]
        ctx, doc, _ = self.run_week(fake)
        hk = json.loads((self.week / "day-01" / "hooks.json").read_text())
        self.assertTrue(hk["final"]["chosen_by"].startswith("planner-seed"))
        self.assertTrue(hk["seed_check"]["ok"])

    def test_deepseek_without_approval_falls_back_to_sonnet(self):
        from script import lanes
        fake = Fake()
        fake.deepseek_error = lanes.NotApproved("no person approved it")
        ctx, doc, fake = self.run_week(fake)
        hk = json.loads((self.week / "day-01" / "hooks.json").read_text())
        self.assertEqual(hk["generator"]["lane"], "sonnet")
        self.assertIn("not used", hk["generator"]["why"])
        self.assertIn("hook-variants-day01", fake.calls)
        self.assertEqual(doc["hooks"]["1"]["generator"]["lane"], "sonnet")
        mf = json.loads((self.week / "manifest.json").read_text())
        self.assertNotIn("deepseek-flash", mf["models"])


class Critique(Base):
    def test_a_false_hook_is_replaced_everywhere(self):
        fake = Fake()
        fake.merge_mode = "hookfix"
        ctx, doc, fake = self.run_week(fake)
        text = (self.week / "day-01.md").read_text()
        self.assertIn("We wrote the plan down", text)
        old = json.loads((ctx.work / "day-01" / "hooks.json").read_text())["final"]["text"]
        self.assertNotIn(old.rstrip("."), text)
        hk = json.loads((self.week / "day-01" / "hooks.json").read_text())
        self.assertEqual(hk["final"]["text"], "We wrote the plan down")
        self.assertIn("critique correction", hk["final"]["chosen_by"])
        crit = json.loads((self.week / "day-01" / "critique.json").read_text())
        self.assertEqual(crit["merged"]["hook_replaced"]["to"], "We wrote the plan down")
        self.assertTrue(doc["all_lint_ok"])
        hooks = [r for r in ctx.store.current("hooks", rehearsal=True) if r.get("origin") == "ours" and r["text"] == "We wrote the plan down"]
        self.assertTrue(hooks)

    def test_a_replacement_hook_must_pass_the_gates(self):
        fake = Fake()
        fake.merge_mode = "hookfix"
        ctx, _ = self.ctx(fake)
        from script import pipeline
        orig = fake.jev

        def jev(payload):
            doc = json.loads(payload)
            if "facts" in doc["state"] and any("We wrote the plan down" in str(v) for k, v in doc["state"].items() if k != "facts"):     # the new line is not supported
                return json.dumps({"answers": {k: {"choice": "no", "confidence": 0.9, "probabilities": {"yes": 0.1, "no": 0.9}} for k in doc["questions"]}})
            return orig(payload)
        ctx.lanes.jev = jev
        pipeline.run_week(ctx)
        text = (self.week / "day-01.md").read_text()
        self.assertNotIn("We wrote the plan down", text)                        # the old hook stands
        crit = json.loads((self.week / "day-01" / "critique.json").read_text())
        self.assertIn("hook_change_refused", crit["merged"])

    def test_the_merge_must_decide_every_finding(self):
        from script import pipeline
        fake = Fake()
        fake.merge_mode = "undecided"
        with self.assertRaises(pipeline.StepError) as cm:
            self.run_week(fake)
        self.assertIn("undecided", str(cm.exception))

    def test_an_undecided_finding_is_asked_again(self):
        fake = Fake()
        fake.merge_mode = "undecided_once"
        ctx, doc, fake = self.run_week(fake)
        self.assertTrue(any(s.endswith("-1") and s.startswith("critique-merge") for s in fake.calls))
        crit = json.loads((self.week / "day-02" / "critique.json").read_text())
        self.assertEqual(len(crit["merged"]["accepted"]) + len(crit["merged"]["rejected"]), 2)


class LaterWeeks(Base):
    def test_batch_from(self):
        from script import pipeline
        b = pipeline.batch_from(date(2026, 11, 23))
        self.assertEqual((b.first, b.last, b.label, b.folder), (1, 8, "2026-W48", "week"))
        b = pipeline.batch_from(date(2026, 12, 1))
        self.assertEqual((b.first, b.last, b.label, b.folder), (9, 15, "2026-W49", "week-d09"))
        b = pipeline.batch_from(date(2027, 1, 26))
        self.assertEqual((b.first, b.last), (65, 66))                                      # the run ends at Day 66
        self.assertEqual((pipeline.batch_from(date(2027, 1, 27)).first, pipeline.batch_from(date(2027, 1, 27)).last), (66, 66))
        with self.assertRaises(pipeline.StepError):
            pipeline.batch_from(date(2027, 1, 28))
        with self.assertRaises(pipeline.StepError):
            pipeline.batch_from(date(2026, 11, 22))

    def test_the_second_week_uses_fresh_events_and_its_own_folder(self):
        from script import lint, pipeline
        ctx1, doc1, _ = self.run_week(facts=FACTS2)
        batch = pipeline.batch_from(date(2026, 12, 1))
        ctx2, fake = self.ctx(facts=FACTS2, batch=batch)
        self.assertTrue(ctx2.used)                                                            # week 1's facts are known
        doc2 = pipeline.run_week(ctx2)
        self.assertEqual([d["day"] for d in doc2["days"]], list(range(9, 16)))
        self.assertEqual(doc2["week"], "2026-W49")
        wd = self.acc / "week-d09"
        self.assertTrue((wd / "day-09.md").is_file() and (wd / "day-15.md").is_file())
        facts1 = set(pipeline.scripted_facts(self.root, self.acc / "week-d09", ctx1.store, True))
        self.assertEqual(len(facts1), 8)
        facts2 = {f for e in json.loads((ctx2.work / "events.json").read_text())["events"] for f in e["fact_ids"]}
        self.assertFalse(facts1 & facts2)
        reps, wk = lint.lint_week(wd, check_events=False)
        self.assertEqual([f.id for f in wk], [])
        self.assertTrue(all(r.ok for r in reps), [(r.path, [f.msg for f in r.findings]) for r in reps if not r.ok])
        self.assertIn("recap", (wd / "day-15.md").read_text())                                # Day 15 is a Monday
        self.assertTrue((self.acc / "week" / "day-01.md").is_file())                          # the first week is untouched

    def test_a_week_with_no_fresh_events_stops(self):
        from script import pipeline
        self.run_week(facts=FACTS)
        ctx2, _ = self.ctx(facts=FACTS, batch=pipeline.batch_from(date(2026, 12, 1)))
        with self.assertRaises(pipeline.StepError):
            pipeline.run_week(ctx2)


class PlanValidation(unittest.TestCase):
    def test_plan_rules(self):
        from script import lint, pipeline
        rules = lint.load_rules()
        events = [{"pillar": PILLARS[i % 5]} for i in range(10)]
        self.assertTrue(pipeline.validate_plan([], events, rules))
        self.assertTrue(pipeline.validate_plan("nope", events, rules))

    def item(self, d, pillar, **kw):
        base = {"day": d, "event": d - 65 if d >= 65 else 0, "pillar": pillar, "format": "short", "target_seconds": 30, "ending_type": "stakes",
                "ending_known": True, "title": "t", "angle": "a", "hook_seed": "We wrote it down", "needs_footage": "The board.", "next_day_tease": "n"}
        base.update(kw)
        return base

    def test_the_last_partial_batch_and_the_rules_it_keeps(self):
        from script import lint, pipeline
        rules = lint.load_rules()
        events = [{"pillar": "story"}, {"pillar": "build"}]
        ok = [self.item(65, "story", event=0), self.item(66, "build", event=1)]
        self.assertEqual(pipeline.validate_plan(ok, events, rules, [65, 66]), [])
        self.assertTrue(pipeline.validate_plan(ok, events, rules, [64, 65]))                  # wrong days
        bad = [self.item(65, "story", event=0, needs_footage="Meagan at the desk."), ok[1]]
        self.assertTrue(any("Meagan" in p for p in pipeline.validate_plan(bad, events, rules, [65, 66])))

    def test_a_monday_after_day_one_must_be_the_recap(self):
        from script import lint, pipeline
        rules = lint.load_rules()
        events = [{"pillar": "story"}, {"pillar": "build"}]
        mon = [self.item(14, "story", event=0), self.item(15, "build", event=1)]               # Day 15 is Monday 2026-12-07
        self.assertTrue(any("Monday" in p for p in pipeline.validate_plan(mon, events, rules, [14, 15])))


if __name__ == "__main__":
    unittest.main()

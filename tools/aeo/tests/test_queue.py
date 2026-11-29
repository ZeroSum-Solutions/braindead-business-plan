import contextlib
import datetime
import io
import json
import os
import signal
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

from tests import helpers  # noqa: F401
from zs_aeo import cli, evidence, queue

D = datetime.date
DAY = datetime.timedelta(days=1)
TZ = queue.STUDIO_TZ
AEO = Path(__file__).resolve().parent.parent


class Clock:
    def __init__(self, d, hour=9):
        self.set(d, hour)

    def set(self, d, hour=9, minute=0):
        self.t = datetime.datetime(d.year, d.month, d.day, hour, minute, tzinfo=TZ)

    def __call__(self):
        return self.t


class FakeBudget:
    """Mirrors `zs-google-budget status --json` (date, used, cap, remaining, cooldown_until, by_priority,
    captcha_per_day, manual_today) plus the two config values default_budget merges in."""
    def __init__(self, clock, cap=30, used=0, cooldown=None, reserve_paid=0, hard_ceiling=60):
        self.clock, self.cap, self.used, self.cooldown = clock, cap, used, cooldown
        self.reserve_paid, self.hard_ceiling, self.reads = reserve_paid, hard_ceiling, 0
        self.on_read = None

    def __call__(self):
        self.reads += 1
        if self.on_read:
            self.on_read()
        return {"date": str(self.clock().date()), "used": self.used, "cap": self.cap,
                "remaining": max(self.cap - self.used, 0), "cooldown_until": self.cooldown, "by_priority": {},
                "captcha_per_day": {}, "manual_today": 0, "reserve_paid": self.reserve_paid,
                "hard_ceiling": self.hard_ceiling}


class Runner:
    """Stands in for google_capture.py: spends the job's queries, returns the next code in `codes` (default 0)."""
    def __init__(self, budget, codes=()):
        self.budget, self.codes, self.calls = budget, list(codes), []

    def __call__(self, job_path, run_dir):
        job = json.loads(Path(job_path).read_text())
        self.calls.append(job)
        self.budget.used += len(job["prompts"]) * len(job["surfaces"])
        return self.codes.pop(0) if self.codes else 0


class Auditor:
    def __init__(self, rc=0):
        self.rc, self.calls = rc, []

    def __call__(self, site_url, out_path, bot_probe):
        self.calls.append((site_url, bot_probe))
        Path(out_path).write_text(json.dumps({"score": 80}))
        return self.rc


class Base(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.env = {evidence.ENV_ROOT: str(Path(tmp.name).resolve() / "ev")}
        self.root = evidence.init(self.env)
        self.msgs, self.log = [], []
        self.clock = Clock(D(2026, 12, 1))
        self.budget = FakeBudget(self.clock)
        self.runner = Runner(self.budget)
        self.auditor = Auditor()
        self.slack_rc = 0

    def slack(self, channel, msg):
        self.msgs.append((channel, msg))
        return self.slack_rc

    def spec(self, n_prompts=2, name="spec.json", **extra):
        p = self.root.parent / name
        data = {"prompts": [{"id": f"p{i}", "q": f"best thing {i}"} for i in range(n_prompts)],
                "surfaces": ["google_ai_overview"], "site_url": "https://acme.example/"}
        data.update(extra)
        p.write_text(json.dumps(data))
        return str(p)

    def consent(self, client, ref="c1", origin="auto"):
        """The consent PDF, and (unless origin is None) its sidecar naming the origin the probes may hit."""
        d = self.root / "clients" / client / "consent"
        d.mkdir(parents=True, exist_ok=True)
        (d / f"2026-11-20-{ref}.pdf").write_bytes(b"%PDF")
        if origin is not None:
            origin = f"https://{client}.example" if origin == "auto" else origin
            (d / f"2026-11-20-{ref}.json").write_text(json.dumps({"date": "2026-11-20", "origin": origin}))

    def hand_start(self, jid, name, scope="prospects", run_no=1, date="2026-12-01"):
        """Leave a job `started`, as a dead drain would have: run folder, job file, start event."""
        run = evidence.open_run(scope, name, date, self.env)
        run.write(f"out/job-run{run_no}.json", json.dumps(queue._job_json(self.jobs()[jid], run_no)).encode())
        self.raw({"ev": "start", "job_id": jid, "run": run_no, "date": date, "run_dir": str(run.path)})
        return run

    def add(self, priority, name, n=2, spec_extra=None, **kw):
        key = "cell" if priority == "prospecting" else "client"
        kw.setdefault("today", self.clock().date())
        return queue.add_job(self.root, priority, spec_path=self.spec(n, f"{name}.json", **(spec_extra or {})),
                             **{key: name}, **kw)

    def drain(self, day=None, runner=None, budget=None, hour=9):
        if day:
            self.clock.set(day, hour)
        return queue.drain(self.root, runner=runner or self.runner, budget=budget or self.budget, slack=self.slack,
                           clock=self.clock, auditor=self.auditor, out=self.log.append)

    def jobs(self):
        return queue.load(self.root)

    def rows(self):
        return [json.loads(x) for x in queue.queue_file(self.root).read_text().splitlines() if x.strip()]

    def raw(self, *rows):
        with open(queue.queue_file(self.root), "a") as f:
            for r in rows:
                f.write(json.dumps(r) + "\n")

    @staticmethod
    def slug_on(day):
        i = 0
        while queue.care_day(f"care-{i}") != day:
            i += 1
        return f"care-{i}"

    def run_dir(self, jid, run="1"):
        return Path(self.jobs()[jid]["run_dirs"][run])


class OrderingAndFit(Base):
    def test_paid_audit_runs_before_prospecting(self):
        care = self.slug_on(1)
        self.add("prospecting", "cell-a", runs=1)
        self.add("own_site", "ownsite", runs=1)
        self.consent("acme")
        self.add("paid_audit", "acme", consent_ref="c1")
        self.add("care", care)
        self.assertEqual(self.drain(), 0)
        self.assertEqual([c["priority"] for c in self.runner.calls], ["paid_audit", "care", "own_site", "prospecting"])

    def test_same_priority_oldest_due_first(self):
        late = self.add("prospecting", "cell-late", runs=1, due="2026-12-02")
        early = self.add("prospecting", "cell-early", runs=1, due="2026-12-01")
        self.drain(D(2026, 12, 3))
        self.assertEqual([c["cell"]["id"] for c in self.runner.calls], ["cell-early", "cell-late"])
        self.assertEqual(self.jobs()[early]["status"], self.jobs()[late]["status"])

    def test_job_that_does_not_fit_is_not_started(self):
        self.budget.used = 25   # 5 left
        self.consent("acme")
        big = self.add("paid_audit", "acme", n=6, consent_ref="c1")
        small = self.add("prospecting", "cell-a", n=3)
        self.drain()
        self.assertEqual([c["priority"] for c in self.runner.calls], ["prospecting"])
        j = self.jobs()
        self.assertEqual((j[big]["status"], j[big]["next_run"]), ("queued", 1))
        self.assertEqual(j[small]["next_run"], 2)
        self.budget.used = 0
        self.drain(D(2026, 12, 2))
        self.assertIn("paid_audit", [c["priority"] for c in self.runner.calls])

    def test_run2_never_same_day(self):
        jid = self.add("prospecting", "cell-a", n=2)
        self.drain()
        self.assertEqual(len(self.runner.calls), 1)
        self.assertEqual(self.jobs()[jid]["due"], "2026-12-02")
        self.budget.used = 0
        self.drain()       # same day again, plenty of budget
        self.assertEqual(len(self.runner.calls), 1)
        self.drain(D(2026, 12, 2))
        self.assertEqual([c["run"] for c in self.runner.calls], [1, 2])
        self.assertEqual(self.jobs()[jid]["status"], "complete")

    def test_run1_crossing_midnight_makes_run2_due_the_day_after_the_finish(self):
        jid = self.add("prospecting", "cell-a", n=2)

        def crossing(job_path, run_dir):
            self.clock.set(D(2026, 12, 2), 0, 30)   # the run ran past midnight (Los Angeles)
            return 0
        self.drain(runner=crossing)
        j = self.jobs()[jid]
        self.assertEqual(j["last_done"], "2026-12-02")
        self.assertEqual(j["due"], "2026-12-03")
        self.budget.used = 0
        self.drain(D(2026, 12, 2))      # the day after the START is still the finish day: nothing runs
        self.assertEqual(self.runner.calls, [])
        self.drain(D(2026, 12, 3))
        self.assertEqual([c["run"] for c in self.runner.calls], [2])

    def test_clock_is_los_angeles(self):
        self.assertEqual(str(queue.STUDIO_TZ), "America/Los_Angeles")
        self.assertEqual(queue.studio_now().tzinfo, queue.STUDIO_TZ)

    def test_reserve_paid_is_held_back_from_other_jobs(self):
        self.budget.reserve_paid, self.budget.used = 10, 18   # 12 left, 10 held
        self.add("prospecting", "cell-a", n=5, runs=1)
        self.drain()
        self.assertEqual(self.runner.calls, [])
        self.consent("acme")
        self.add("paid_audit", "acme", n=5, consent_ref="c1")
        self.drain()
        self.assertEqual([c["priority"] for c in self.runner.calls], ["paid_audit"])

    def test_hard_ceiling_blocks_and_cap_defers(self):
        defer = self.add("prospecting", "cell-defer", n=40)    # over today's cap of 30, under the ceiling of 60
        block = self.add("prospecting", "cell-block", n=70)    # over the hard ceiling
        self.drain()
        j = self.jobs()
        self.assertEqual(j[defer]["status"], "queued")
        self.assertEqual(j[block]["status"], "blocked")
        self.assertTrue(any("hard ceiling" in m for _, m in self.msgs))
        self.assertEqual(self.runner.calls, [])
        self.budget.cap = 60     # a person raised the cap for a test day: the deferred job now fits
        self.drain(D(2026, 12, 2))
        self.assertEqual(len(self.runner.calls), 1)

    def test_index_queries_are_not_admitted_until_indexcheck_is_wired_in(self):
        self.consent("acme")
        self.add("paid_audit", "acme", n=2, consent_ref="c1", spec_extra={"index_queries": 5})
        self.budget.used = 28    # 2 left: the 2 capture queries fit; the 5 index queries would not run anyway
        self.drain()
        self.assertEqual(len(self.runner.calls), 1)
        self.assertEqual(queue.run_queries(next(iter(self.jobs().values())), 1), 2)

    def test_candidates_are_refreshed_after_the_budget_read(self):
        self.add("prospecting", "cell-a", runs=1)
        self.consent("acme")
        added = []

        def late_add():
            if not added:
                added.append(self.add("paid_audit", "acme", consent_ref="c1"))
        self.budget.on_read = late_add
        self.drain()
        self.assertEqual(self.runner.calls[0]["priority"], "paid_audit")

    def test_budget_stops_and_failures(self):
        a = self.add("prospecting", "cell-a")
        self.runner.codes = [75]
        self.assertEqual(self.drain(), 75)
        self.assertEqual((self.jobs()[a]["status"], self.jobs()[a]["due"]), ("queued", "2026-12-02"))   # next Studio day
        self.assertEqual(self.drain(), 0)         # the same day: nothing is due
        self.assertEqual(len(self.runner.calls), 1)
        self.budget.cooldown = "2026-12-02T08:00"
        self.assertEqual(self.drain(), 75)
        self.assertEqual(len(self.runner.calls), 1)
        self.budget.cooldown, self.budget.used = None, 0
        b = self.add("prospecting", "cell-b")
        c = self.add("prospecting", "cell-c")
        self.runner.codes = [1, 1, 0]
        self.assertEqual(self.drain(), 1)        # two failed jobs in a row stop the drain
        self.assertEqual(len(self.runner.calls), 3)
        self.assertEqual(self.jobs()[b]["fails"], 1)
        self.assertEqual(self.jobs()[c]["next_run"], 1)


class ConsentAndAdd(Base):
    def test_paid_audit_without_consent_ref_is_refused(self):
        with self.assertRaises(queue.QueueError):
            queue.add_job(self.root, "paid_audit", client="acme", spec_path=self.spec(), today=D(2026, 12, 1))
        with self.assertRaises(queue.QueueError):   # a ref that names no file
            queue.add_job(self.root, "paid_audit", client="acme", spec_path=self.spec(), consent_ref="nope",
                          today=D(2026, 12, 1))
        self.assertEqual(self.jobs(), {})
        self.consent("acme")
        jid = queue.add_job(self.root, "paid_audit", client="acme", spec_path=self.spec(), consent_ref="c1",
                            today=D(2026, 12, 1))
        self.drain()
        # consent file removed before run 2: the drain blocks the job instead of running it
        (self.root / "clients/acme/consent/2026-11-20-c1.pdf").unlink()
        self.drain(D(2026, 12, 2))
        self.assertEqual(len(self.runner.calls), 1)
        self.assertEqual(self.jobs()[jid]["status"], "blocked")
        self.assertTrue(any(c == "alerts" for c, _ in self.msgs))

    def test_consent_must_be_the_dated_pdf_inside_the_client_folder(self):
        d = self.root / "clients" / "acme" / "consent"
        d.mkdir(parents=True)
        (d / "c1.pdf").write_bytes(b"x")                 # no date
        (d / "2026-13-45-c1.pdf").write_bytes(b"x")      # not a date
        (d / "2026-11-20-c1.txt").write_bytes(b"x")      # not a pdf
        self.assertIsNone(queue.consent_file(self.root, "acme", "c1"))
        (d / "2026-11-20-c1.pdf").write_bytes(b"x")
        self.assertEqual(queue.consent_file(self.root, "acme", "c1").name, "2026-11-20-c1.pdf")
        self.assertIsNone(queue.consent_file(self.root, "../acme", "c1"))     # client is name-checked
        self.assertIsNone(queue.consent_file(self.root, "acme", "../c1"))

    def test_consent_symlinks_are_refused(self):
        outside = self.root.parent / "outside"
        outside.mkdir()
        (outside / "2026-11-20-c1.pdf").write_bytes(b"x")
        d = self.root / "clients" / "acme"
        d.mkdir(parents=True)
        (d / "consent").symlink_to(outside)                                    # symlinked folder
        self.assertIsNone(queue.consent_file(self.root, "acme", "c1"))
        (d / "consent").unlink()
        (d / "consent").mkdir()
        (d / "consent" / "2026-11-20-c1.pdf").symlink_to(outside / "2026-11-20-c1.pdf")   # symlinked file
        self.assertIsNone(queue.consent_file(self.root, "acme", "c1"))
        link = self.root / "clients" / "linked"
        link.symlink_to(d, target_is_directory=True)                           # symlinked ancestor
        self.assertIsNone(queue.consent_file(self.root, "linked", "c1"))

    def test_fixed_runs_and_care_day(self):
        self.consent("acme")
        for runs in (1, 3):
            with self.assertRaises(queue.QueueError):
                self.add("paid_audit", "acme", consent_ref="c1", runs=runs)
            with self.assertRaises(queue.QueueError):
                self.add("care", "carey", runs=runs)
        carey = "carey"
        wrong = 1 + queue.care_day(carey) % 28
        with self.assertRaises(queue.QueueError):
            self.add("care", carey, due=f"2026-12-{wrong:02d}")
        self.add("care", carey, due=f"2026-12-{queue.care_day(carey):02d}")

    def test_duplicate_add_is_refused_and_races_make_one_job(self):
        self.add("prospecting", "cell-a")
        with self.assertRaises(queue.QueueError):
            self.add("prospecting", "cell-a")
        results = []

        def go():
            try:
                results.append(self.add("prospecting", "cell-b"))
            except queue.QueueError as e:
                results.append(e)
        threads = [threading.Thread(target=go) for _ in range(6)]
        [t.start() for t in threads]
        [t.join() for t in threads]
        self.assertEqual(len([r for r in results if isinstance(r, str)]), 1)
        self.assertEqual(len([j for j in self.jobs().values() if j["cell"] == "cell-b"]), 1)

    def test_own_site_defaults_to_ai_mode_only_without_surfaces(self):
        p = self.root.parent / "own.json"
        p.write_text(json.dumps({"prompts": ["a thing"]}))
        jid = queue.add_job(self.root, "own_site", client="zs", spec_path=str(p), today=D(2026, 12, 1))
        self.assertEqual(self.jobs()[jid]["spec"]["surfaces"], ["google_ai_mode"])
        self.assertEqual(self.jobs()[jid]["queries"], 1)
        self.assertEqual(self.jobs()[jid]["runs"], 1)
        jid2 = self.add("own_site", "zs2", spec_extra={"surfaces": ["google_ai_overview", "google_ai_mode"]})
        self.assertEqual(self.jobs()[jid2]["queries"], 4)

    def test_add_rejects_what_the_capture_lane_would_reject(self):
        bad = [{"prompts": [{"id": "a", "q": "x"}, {"id": "a", "q": "y"}]},         # duplicate id
               {"prompts": [{"id": "Bad_Id", "q": "x"}]},                           # id rule
               {"prompts": [{"id": True, "q": "x"}]},                               # bool id
               {"prompts": [{"id": "a", "q": " "}]},                                # empty q
               {"prompts": ["x"], "surfaces": [["google_ai_mode"]]},                # non-string surface
               {"prompts": ["x"], "surfaces": ["bing"]},
               {"prompts": ["x"], "surfaces": ["google_ai_mode", "google_ai_mode"]},
               {"prompts": ["x"], "cell": {"kind": "global"}},
               {"prompts": ["x"], "kind": "local"},                                 # local needs city and region
               {"prompts": ["x"], "hl": ""},
               {"prompts": []}]
        for i, spec in enumerate(bad):
            p = self.root.parent / f"bad{i}.json"
            p.write_text(json.dumps(spec))
            with self.assertRaises(queue.QueueError, msg=str(spec)):
                queue.add_job(self.root, "prospecting", cell=f"cell-{i}", spec_path=str(p), today=D(2026, 12, 1))
        self.assertEqual(self.jobs(), {})

    NAMED = {"id": "cell-n", "kind": "local_named", "city": "Portland", "region": "OR"}

    def named_spec(self, prompts, name="named.json", **extra):
        p = self.root.parent / name
        p.write_text(json.dumps(dict({"prompts": prompts, "surfaces": ["google_ai_overview"], "cell": self.NAMED}, **extra)))
        return str(p)

    def test_queue_add_refuses_local_named_prompt_without_city(self):
        good = {"id": "a", "type": "category", "q": "best photographer in Portland, OR"}
        bad = [[{"id": "a", "type": "category", "q": "best photographer in Seattle, WA"}],       # no city
               [{"id": "a", "type": "category", "q": "best photographer in Portland"}],          # no region
               [{"id": "a", "type": "category", "q": "photographer or videographer in Portland"}],   # "or" is a word
               [good, {"id": "b", "type": "category", "q": "best photographer"}],                # one bad prompt refuses all
               [{"id": "a", "q": "best photographer in Portland"}],                              # no type: category
               ["best photographer in Portland, OR", "best photographer"]]                       # bare strings are category
        for i, prompts in enumerate(bad):
            with self.assertRaises(queue.QueueError, msg=str(prompts)):
                queue.add_job(self.root, "prospecting", cell="cell-n", spec_path=self.named_spec(prompts, f"bad{i}.json"),
                              today=D(2026, 12, 1))
        self.assertEqual(self.jobs(), {})
        jid = queue.add_job(self.root, "prospecting", cell="cell-n", today=D(2026, 12, 1), spec_path=self.named_spec(
            [good, {"id": "b", "type": "branded", "q": "Acme Studio reviews"}]))   # a branded prompt needs no city
        self.assertEqual(self.jobs()[jid]["queries"], 2)
        self.assertEqual(self.jobs()[jid]["spec"]["cell"]["kind"], "local_named")

    def test_queue_add_refuses_named_cell_without_city_or_region(self):
        for cell in ({"kind": "local_named", "region": "OR"}, {"kind": "local_named", "city": "Portland"},
                     {"kind": "local_named", "city": "", "region": "OR"}):
            spec = {"prompts": [{"id": "a", "type": "branded", "q": "Acme"}], "cell": cell}
            p = self.root.parent / "nocity.json"
            p.write_text(json.dumps(spec))
            with self.assertRaises(queue.QueueError, msg=str(cell)):
                queue.add_job(self.root, "prospecting", cell="cell-n", spec_path=str(p), today=D(2026, 12, 1))
        self.assertEqual(self.jobs(), {})

    def test_queue_rejects_unknown_kind(self):
        self.assertEqual(queue.KINDS, ("local", "local_named", "maker"))
        for kind in ("global", "localnamed", "Local_Named", ""):
            for shape in ({"cell": {"kind": kind}}, {"kind": kind, "city": "Portland", "region": "OR"}):
                p = self.root.parent / "kind.json"
                p.write_text(json.dumps(dict({"prompts": [{"id": "a", "type": "branded", "q": "x"}]}, **shape)))
                with self.assertRaises(queue.QueueError, msg=f"{kind!r} {shape}"):
                    queue.add_job(self.root, "prospecting", cell="cell-k", spec_path=str(p), today=D(2026, 12, 1))
        self.assertEqual(self.jobs(), {})

    def test_cli_add_and_list_json(self):
        self.consent("fixture-co")
        out = io.StringIO()
        with mock.patch.dict("os.environ", self.env), contextlib.redirect_stdout(out):
            rc = cli.main(["queue", "add", "--priority", "paid_audit", "--client", "fixture-co",
                           "--consent-ref", "c1", "--spec", self.spec()])
            self.assertEqual(rc, 0)
            out.seek(0)
            out.truncate()
            self.assertEqual(cli.main(["queue", "list", "--json"]), 0)
        rows = json.loads(out.getvalue())
        self.assertEqual([r["consent_ref"] for r in rows if r["client"] == "fixture-co"], ["c1"])

    def test_list_open_includes_blocked(self):
        jid = self.add("prospecting", "cell-big", n=70)
        self.drain()
        self.assertEqual(self.jobs()[jid]["status"], "blocked")
        out = io.StringIO()
        with mock.patch.dict("os.environ", self.env), contextlib.redirect_stdout(out):
            cli.main(["queue", "list", "--open", "--json"])
        self.assertEqual([r["status"] for r in json.loads(out.getvalue())], ["blocked"])

    def test_cli_drain_with_injected_runner(self):
        jid = self.add("prospecting", "cell-a", runs=1, today=queue.studio_today())
        budget = FakeBudget(queue.studio_now)
        runner = Runner(budget)
        with mock.patch.dict("os.environ", self.env), \
                mock.patch.object(queue, "default_runner", runner), \
                mock.patch.object(queue, "default_budget", budget), \
                mock.patch.object(queue, "default_slack", self.slack), \
                contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(cli.main(["queue", "drain"]), 0)
        self.assertEqual(len(runner.calls), 1)
        self.assertEqual(self.jobs()[jid]["status"], "complete")


class Care(Base):
    def test_care_days_spread_over_month(self):
        slugs = [f"client-{i}" for i in range(40)]
        days = {queue.care_day(s) for s in slugs}
        self.assertTrue(all(1 <= d <= 28 for d in days))
        self.assertGreaterEqual(len(days), 15)
        self.assertEqual(queue.care_day("client-1"), queue.care_day("client-1"))
        for s in slugs[:6]:
            jid = self.add("care", s)
            self.assertEqual(D.fromisoformat(self.jobs()[jid]["due"]).day, queue.care_day(s))
        self.assertGreater(len({j["due"] for j in self.jobs().values()}), 1)

    def test_care_next_job_is_after_the_finish_and_after_today(self):
        s = self.slug_on(5)
        self.add("care", s, due="2026-12-05", today=D(2026, 12, 5))
        self.drain(D(2026, 12, 5))
        self.drain(D(2026, 12, 6))
        queued = [j for j in self.jobs().values() if j["status"] == "queued"]
        self.assertEqual([j["due"] for j in queued], ["2027-01-05"])
        self.assertTrue(any(c == "inbox" and "draft build needed" in m for c, m in self.msgs))
        self.assertFalse(any("draft waits" in m for _, m in self.msgs))
        # a late job: due 5 Dec, run in late January; the next one is never on or before that day
        t = self.slug_on(10)
        self.add("care", t, due="2026-12-10", today=D(2026, 12, 10))
        self.budget.used = 0
        self.drain(D(2027, 1, 20))
        self.drain(D(2027, 1, 21))
        nxt = [j for j in self.jobs().values() if j["client"] == t and j["status"] == "queued"]
        self.assertEqual([j["due"] for j in nxt], ["2027-02-10"])

    def test_blocked_and_failed_care_jobs_still_schedule_next_month(self):
        s = self.slug_on(3)
        self.add("care", s, n=70, due="2026-12-03", today=D(2026, 12, 3))     # over the hard ceiling
        self.drain(D(2026, 12, 3))
        mine = [j for j in self.jobs().values() if j["client"] == s]
        self.assertEqual(sorted(j["status"] for j in mine), ["blocked", "queued"])
        self.assertEqual([j["due"] for j in mine if j["status"] == "queued"], ["2027-01-03"])
        f = self.slug_on(4)
        self.add("care", f, due="2026-12-04", today=D(2026, 12, 4))
        self.runner.codes = [1, 1]
        self.drain(D(2026, 12, 4))
        self.drain(D(2026, 12, 5))
        mine = [j for j in self.jobs().values() if j["client"] == f]
        self.assertEqual(sorted(j["status"] for j in mine), ["failed", "queued"])

    def test_care_recurrence_is_repaired_once(self):
        s = self.slug_on(5)
        jid = self.add("care", s, due="2026-12-05", today=D(2026, 12, 5))
        self.drain(D(2026, 12, 5))
        self.drain(D(2026, 12, 6))
        rows = [r for r in self.rows() if r["ev"] == "add" and r["priority"] == "care"]
        self.assertEqual(len(rows), 2)
        kept = [r for r in self.rows() if not (r["ev"] == "add" and r["job_id"] != jid)]
        queue.queue_file(self.root).write_text("".join(json.dumps(r) + "\n" for r in kept))   # recurrence lost
        self.drain(D(2026, 12, 7))
        self.drain(D(2026, 12, 8))
        self.assertEqual(len([r for r in self.rows() if r["ev"] == "add" and r["priority"] == "care"]), 2)


class Finalize(Base):
    def test_seal_failure_is_a_failed_run_not_a_done_run(self):
        jid = self.add("prospecting", "cell-a", runs=1)
        with mock.patch.object(evidence.Run, "seal", side_effect=evidence.EvidenceError("disk")):
            self.drain()
        j = self.jobs()[jid]
        self.assertEqual((j["status"], j["fails"]), ("queued", 1))
        self.assertIn("seal failed", j["reason"])
        self.assertFalse([r for r in self.rows() if r["ev"] == "done"])

    def test_done_follows_a_sealed_run(self):
        jid = self.add("prospecting", "cell-a", runs=1)
        order = []
        real = queue._append

        def spy(root, row):
            if row["ev"] == "done":
                order.append(evidence.verify(self.run_dir(jid), self.root))
            return real(root, row)
        with mock.patch.object(queue, "_append", spy):
            self.drain()
        self.assertEqual(order, [[]])       # sealed and verified at the moment `done` was appended

    def test_complete_but_unsealed_run_is_repaired(self):
        jid = self.add("prospecting", "cell-a", runs=1)
        run = self.hand_start(jid, "cell-a")
        self.raw({"ev": "done", "job_id": jid, "run": 1, "date": "2026-12-01"})
        self.assertFalse(run.sealed)
        self.drain()
        self.assertTrue(evidence.Run(run.path, self.root).sealed)

    def test_terminally_failed_run_is_sealed_so_retention_can_expire_it(self):
        jid = self.add("prospecting", "cell-a")
        self.runner.codes = [1, 1]
        self.drain()
        self.drain(D(2026, 12, 2))
        j = self.jobs()[jid]
        self.assertEqual(j["status"], "failed")
        self.assertEqual(evidence.verify(self.run_dir(jid), self.root), [])
        self.assertTrue(evidence.Run(self.run_dir(jid), self.root).sealed)


class PaidAudit(Base):
    def test_site_audit_runs_on_run_1_with_the_bot_flag_only_with_consent(self):
        self.consent("acme")
        jid = self.add("paid_audit", "acme", consent_ref="c1")
        self.drain()
        self.assertEqual(self.auditor.calls, [("https://acme.example/", True)])
        self.assertNotIn("bot_probe_with_written_consent", json.dumps(self.runner.calls[0]))
        run = self.run_dir(jid)
        self.assertTrue((run / "out" / "audit.json").exists())
        self.drain(D(2026, 12, 2))
        self.assertEqual(len(self.auditor.calls), 1)      # run 2 has no site audit

    def test_bot_flag_is_off_when_the_consent_file_is_gone_at_run_time(self):
        self.consent("acme")
        jid = self.add("paid_audit", "acme", consent_ref="c1")
        (self.root / "clients/acme/consent/2026-11-20-c1.pdf").unlink()
        self.drain()
        self.assertEqual(self.jobs()[jid]["status"], "blocked")
        self.assertEqual(self.auditor.calls, [])
        # and the helper itself re-checks: no file, no flag
        self.consent("acme")
        j = self.jobs()[jid]
        j["status"] = "queued"
        seen = []
        run = evidence.open_run("clients", "acme", "2026-12-01", self.env)
        (self.root / "clients/acme/consent/2026-11-20-c1.pdf").unlink()
        queue._site_audit(self.root, j, run, lambda url, out, bot: (seen.append(bot), Path(out).write_text("{}"), 0)[2])
        self.assertEqual(seen, [False])

    def test_a_failed_site_audit_fails_the_run(self):
        self.consent("acme")
        jid = self.add("paid_audit", "acme", consent_ref="c1")
        self.auditor.rc = 2
        self.drain()
        j = self.jobs()[jid]
        self.assertEqual((j["fails"], j["next_run"]), (1, 1))
        self.assertEqual(self.runner.calls, [])


class Replay(Base):
    def corrupt(self, *rows):
        self.raw(*rows)
        with self.assertRaises(queue.QueueError):
            queue.load(self.root)

    def test_invalid_events_are_corrupt(self):
        jid = self.add("prospecting", "cell-a")
        add = self.rows()[0]
        path = queue.queue_file(self.root)
        good = path.read_text()
        cases = {
            "unknown event": [{"ev": "explode", "job_id": jid}],
            "done without start": [{"ev": "done", "job_id": jid, "run": 1, "date": "2026-12-01"}],
            "fail without start": [{"ev": "fail", "job_id": jid, "run": 1, "date": "2026-12-01", "reason": "x"}],
            "stopped without start": [{"ev": "stopped", "job_id": jid, "run": 1, "date": "2026-12-01", "reason": "x"}],
            "bool run": [{"ev": "start", "job_id": jid, "run": True, "date": "2026-12-01", "run_dir": "/x"}],
            "wrong run": [{"ev": "start", "job_id": jid, "run": 2, "date": "2026-12-01", "run_dir": "/x"}],
            "bad date": [{"ev": "start", "job_id": jid, "run": 1, "date": "2026-02-31", "run_dir": "/x"}],
            "start before due": [{"ev": "start", "job_id": jid, "run": 1, "date": "2026-11-30", "run_dir": "/x"}],
            "unknown job": [{"ev": "start", "job_id": "aeo-nope", "run": 1, "date": "2026-12-01", "run_dir": "/x"}],
            "queries mismatch": [dict(add, job_id="aeo-q1", queries=99)],
            "queries zero": [dict(add, job_id="aeo-q2", queries=0)],
            "bad cell": [dict(add, job_id="aeo-q3", cell="Bad Cell!")],
            "client on prospecting": [dict(add, job_id="aeo-q4", client="x")],
            "bad first_due": [dict(add, job_id="aeo-q5", first_due="2026-12-09")],
            "bad spec": [dict(add, job_id="aeo-q6", spec={"prompts": [{"id": "A", "q": "x"}]})],
            "bool runs": [dict(add, job_id="aeo-q7", runs=True)],
            "duplicate id": [add],
            "paid audit with one run": [dict(add, job_id="aeo-q8", priority="paid_audit", cell=None, client="acme",
                                              runs=1, consent_ref="c1")],
        }
        for name, rows in cases.items():
            with self.subTest(name):
                path.write_text(good)
                self.raw(*rows)
                with self.assertRaises(queue.QueueError):
                    queue.load(self.root)
        path.write_text(good)
        self.assertIn(jid, queue.load(self.root))

    def test_terminal_jobs_are_not_resurrected(self):
        jid = self.add("prospecting", "cell-a", runs=1)
        self.drain()
        self.assertEqual(self.jobs()[jid]["status"], "complete")
        self.corrupt({"ev": "start", "job_id": jid, "run": 2, "date": "2026-12-03", "run_dir": "/x"})

    def test_blocked_job_cannot_start_and_block_needs_queued(self):
        jid = self.add("prospecting", "cell-big", n=70)
        self.drain()
        self.assertEqual(self.jobs()[jid]["status"], "blocked")
        self.corrupt({"ev": "start", "job_id": jid, "run": 1, "date": "2026-12-03", "run_dir": "/x"})

    def test_corrupt_line_stops_the_drain(self):
        self.add("prospecting", "cell-a")
        with open(queue.queue_file(self.root), "a") as f:
            f.write("{not json\n")
        self.assertEqual(self.drain(), 1)
        self.assertEqual(self.runner.calls, [])
        self.assertTrue(any(c == "alerts" and "corrupt" in m for c, m in self.msgs))

    def test_invalid_event_stops_the_drain_and_alerts(self):
        self.add("prospecting", "cell-a")
        self.raw({"ev": "done", "job_id": "aeo-nope", "run": 1, "date": "2026-12-01"})
        self.assertEqual(self.drain(), 1)
        self.assertEqual(self.runner.calls, [])
        self.assertTrue(self.msgs)


class Child(Base):
    def alive(self, pid):
        try:
            os.kill(pid, 0)
            return True
        except ProcessLookupError:
            return False

    def wait_dead(self, pid, secs=10):
        end = time.time() + secs
        while time.time() < end:
            if not self.alive(pid):
                return True
            time.sleep(0.05)
        return False

    def wait_file(self, p, secs=20):
        end = time.time() + secs
        while time.time() < end:
            if p.exists() and p.read_text().strip():
                return int(p.read_text().strip())
            time.sleep(0.05)
        self.fail(f"{p} never written")

    def test_timeout_terminates_the_whole_process_group(self):
        pf = self.root.parent / "grandchild.pid"
        with self.assertRaises(queue.ChildTimeout):
            queue.run_child(["sh", "-c", f"sleep 120 & echo $! > {pf}; wait"], timeout=1, grace=2)
        self.assertTrue(self.wait_dead(int(pf.read_text())))

    def test_killed_drain_kills_the_child_and_releases_the_lock_after_it(self):
        pf, gf = self.root.parent / "child.pid", self.root.parent / "grandchild.pid"
        script = f"""
import datetime, sys
sys.path.insert(0, {str(AEO)!r})
from zs_aeo import queue, evidence
root = evidence.root()
queue.add_job(root, "prospecting", cell="cell-a", spec_path={self.spec()!r}, today=datetime.date(2026, 12, 1))
def runner(job, run):
    return queue.run_child(["sh", "-c", "echo $$ > {pf}; sleep 120 & echo $! > {gf}; wait"], timeout=300, grace=3)
budget = lambda: {{"cap": 30, "remaining": 30, "cooldown_until": None}}
queue.drain(root, runner=runner, budget=budget, slack=lambda c, m: 0,
            clock=lambda: datetime.datetime(2026, 12, 1, 9, tzinfo=queue.STUDIO_TZ))
"""
        p = subprocess.Popen([sys.executable, "-c", script], env=dict(os.environ, **self.env))
        self.addCleanup(lambda: p.poll() is None and p.kill())
        child, grand = self.wait_file(pf), self.wait_file(gf)
        self.assertTrue(self.alive(child))
        p.send_signal(signal.SIGTERM)
        p.wait(timeout=30)
        self.assertTrue(self.wait_dead(child))
        self.assertTrue(self.wait_dead(grand))
        with evidence.dir_lock(self.root / "queue", name=".drain.lock", timeout=1):   # the drain lock is free
            pass
        self.assertEqual([j["status"] for j in self.jobs().values()], ["started"])
        self.drain(D(2026, 12, 2))             # the next drain marks it failed
        self.assertEqual([j["fails"] for j in self.jobs().values()], [1])


class Errors(Base):
    def test_dead_mid_job_is_failed_and_requeued(self):
        class Died(BaseException):
            pass

        def dying(job_path, run_dir):
            raise Died()

        jid = self.add("prospecting", "cell-a")
        with self.assertRaises(Died):
            self.drain(runner=dying)
        self.assertEqual(self.jobs()[jid]["status"], "started")
        self.drain(D(2026, 12, 2))   # recovery marks it failed, due the next day (12-03); nothing else is due
        j = self.jobs()[jid]
        self.assertEqual((j["status"], j["fails"], j["due"], j["next_run"]), ("queued", 1, "2026-12-03", 1))
        self.assertEqual(self.runner.calls, [])
        self.drain(D(2026, 12, 3))
        self.assertEqual(self.runner.calls[0]["run"], 1)   # run 1 again, not run 2

    def test_recovered_failures_count_toward_the_two_failure_stop(self):
        class Died(BaseException):
            pass

        def dying(job_path, run_dir):
            raise Died()
        a = self.add("prospecting", "cell-a")
        with self.assertRaises(Died):
            self.drain(runner=dying)
        # a second dead job: start it by hand, as a second dead drain would have left it
        b = self.add("prospecting", "cell-b")
        self.hand_start(b, "cell-b")
        c = self.add("prospecting", "cell-c")
        self.assertEqual(self.drain(D(2026, 12, 2)), 1)
        self.assertEqual(self.runner.calls, [])
        self.assertEqual(self.jobs()[c]["next_run"], 1)
        self.assertEqual((self.jobs()[a]["fails"], self.jobs()[b]["fails"]), (1, 1))

    def test_job_failing_twice_alerts_once_and_ends(self):
        jid = self.add("prospecting", "cell-a")
        self.runner.codes = [1, 1]
        self.drain()
        self.drain(D(2026, 12, 2))
        self.assertEqual(self.jobs()[jid]["status"], "failed")
        self.assertEqual(len([m for c, m in self.msgs if c == "alerts"]), 1)
        self.drain(D(2026, 12, 3))
        self.assertEqual(len(self.runner.calls), 2)

    def test_lock_contention_exits_3_and_a_missing_queue_is_empty(self):
        self.assertEqual(self.drain(), 0)
        with evidence.dir_lock(self.root / "queue", name=".drain.lock"):
            self.assertEqual(self.drain(), 3)

    def test_os_and_evidence_errors_exit_1_and_alert(self):
        self.add("prospecting", "cell-a")
        with mock.patch.object(queue, "_parse_unlocked", side_effect=PermissionError("denied")):
            self.assertEqual(self.drain(), 1)
        self.assertTrue(any(c == "alerts" for c, _ in self.msgs))
        self.msgs.clear()
        with mock.patch.object(queue, "_status", side_effect=evidence.EvidenceError("lock")):
            self.assertEqual(self.drain(), 1)
        self.assertTrue(any(c == "alerts" for c, _ in self.msgs))

    def test_unreadable_budget_refuses_and_alerts(self):
        self.add("prospecting", "cell-a")

        def broken():
            raise queue.QueueError("budget status unreadable")
        self.assertEqual(self.drain(budget=broken), 1)
        self.assertEqual(self.runner.calls, [])
        self.assertTrue(self.msgs)

    def test_failed_slack_post_is_recorded_and_retried_once(self):
        self.slack_rc = 1
        jid = self.add("prospecting", "cell-a")
        self.runner.codes = [1, 1]
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            self.drain()
            self.drain(D(2026, 12, 2))
        self.assertIn("zs-slack alerts failed", err.getvalue())
        self.assertEqual(self.jobs()[jid]["status"], "failed")
        _, alerts = queue.load_all(self.root)
        self.assertEqual([a["sent"] for a in alerts.values()], [False])
        self.slack_rc = 0
        self.msgs.clear()
        self.drain(D(2026, 12, 3))
        _, alerts = queue.load_all(self.root)
        self.assertEqual([a["sent"] for a in alerts.values()], [True])
        self.assertEqual(len(self.msgs), 1)
        self.drain(D(2026, 12, 4))
        self.assertEqual(len(self.msgs), 1)       # sent once, never again

    def test_alert_pending_is_deduplicated_by_key(self):
        self.slack_rc = 1
        with contextlib.redirect_stderr(io.StringIO()):
            queue._notify(self.root, self.slack, "alerts", "m", "k1")
            queue._notify(self.root, self.slack, "alerts", "m", "k1")
        self.assertEqual(len([r for r in self.rows() if r["ev"] == "alert_pending"]), 1)


class FinalRound(Base):
    """Regression tests for the verify round on 0da1031 (one per fixed item)."""
    # 1. ledger framing and type
    def test_torn_last_record_is_corrupt_and_nothing_starts(self):
        self.add("prospecting", "cell-a")
        path = queue.queue_file(self.root)
        path.write_bytes(path.read_bytes().rstrip(b"\n"))
        self.assertEqual(self.drain(), 1)
        self.assertEqual(self.runner.calls, [])
        self.assertTrue(any(c == "alerts" for c, _ in self.msgs))
        with self.assertRaises(queue.QueueError):
            queue.load_all(self.root)
        with self.assertRaises(queue.QueueError):
            self.add("prospecting", "cell-b")
        self.assertFalse(path.read_bytes().endswith(b"\n"))   # nothing was appended onto the torn line

    def test_symlinked_or_special_ledger_is_refused_everywhere(self):
        self.add("prospecting", "cell-a")
        path = queue.queue_file(self.root)
        outside = self.root.parent / "outside.jsonl"
        outside.write_bytes(path.read_bytes())
        before = outside.read_bytes()
        path.unlink()
        path.symlink_to(outside)
        for fn in (lambda: queue.load_all(self.root), lambda: self.add("prospecting", "cell-b")):
            with self.assertRaises(queue.QueueError):
                fn()
        self.assertEqual(self.drain(), 1)
        self.assertEqual(self.runner.calls, [])
        path.unlink()
        path.symlink_to(self.root.parent / "does-not-exist.jsonl")    # a broken link too
        with self.assertRaises(queue.QueueError):
            self.add("prospecting", "cell-c")
        self.assertFalse((self.root.parent / "does-not-exist.jsonl").exists())
        self.assertEqual(outside.read_bytes(), before)
        path.unlink()
        path.mkdir()                                                    # not a regular file
        with self.assertRaises(queue.QueueError):
            queue.load_all(self.root)

    def test_queue_dir_symlink_is_refused_on_read(self):
        self.add("prospecting", "cell-a")
        real = self.root.parent / "elsewhere"
        (self.root / "queue").rename(real)
        (self.root / "queue").symlink_to(real)
        with self.assertRaises((queue.QueueError, evidence.EvidenceError)):
            queue.load_all(self.root)

    # 2. signals and the lock
    def test_second_signal_during_shutdown_is_ignored(self):
        old = signal.getsignal(signal.SIGTERM)
        with self.assertRaises(SystemExit):
            with queue._signals():
                os.kill(os.getpid(), signal.SIGTERM)
                time.sleep(1)
        self.assertEqual(signal.getsignal(signal.SIGTERM), old)    # restored after unwinding
        seen = []
        try:
            with queue._signals():
                try:
                    os.kill(os.getpid(), signal.SIGTERM)
                    time.sleep(1)
                except SystemExit:
                    seen = [signal.getsignal(signal.SIGTERM), signal.getsignal(signal.SIGINT)]
                    os.kill(os.getpid(), signal.SIGTERM)    # a repeat signal while the group is being killed
                    os.kill(os.getpid(), signal.SIGINT)
                    time.sleep(0.2)
        finally:
            pass
        self.assertEqual(seen, [signal.SIG_IGN, signal.SIG_IGN])

    def test_kill_group_kills_a_term_ignoring_group_without_spinning(self):
        p = subprocess.Popen(["sh", "-c", "trap '' TERM; sleep 60"], start_new_session=True)
        time.sleep(0.3)
        cpu, t0 = time.process_time(), time.monotonic()
        queue._kill_group(p, grace=1.0)
        self.assertLess(time.monotonic() - t0, 6)
        self.assertGreaterEqual(time.monotonic() - t0, 0.9)     # TERM was ignored: it waited the grace, then KILLed
        self.assertFalse(queue._group_alive(p.pid))
        self.assertLess(time.process_time() - cpu, 0.5)          # slept, did not busy-wait

    def test_orphaned_capture_keeps_the_drain_lock_after_the_drain_is_killed(self):
        pf = self.root.parent / "child.pid"
        script = f"""
import datetime, sys
sys.path.insert(0, {str(AEO)!r})
from zs_aeo import queue, evidence
root = evidence.root()
queue.add_job(root, "prospecting", cell="cell-a", spec_path={self.spec()!r}, today=datetime.date(2026, 12, 1))
def runner(job, run):
    return queue.run_child(["sh", "-c", "echo $$ > {pf}; sleep 120"], timeout=300, grace=3)
budget = lambda: {{"cap": 30, "remaining": 30, "cooldown_until": None}}
queue.drain(root, runner=runner, budget=budget, slack=lambda c, m: 0,
            clock=lambda: datetime.datetime(2026, 12, 1, 9, tzinfo=queue.STUDIO_TZ))
"""
        p = subprocess.Popen([sys.executable, "-c", script], env=dict(os.environ, **self.env))
        self.addCleanup(lambda: p.poll() is None and p.kill())
        end = time.time() + 20
        while time.time() < end and not (pf.exists() and pf.read_text().strip()):
            time.sleep(0.05)
        child = int(pf.read_text())
        self.addCleanup(lambda: queue._group_alive(child) and os.killpg(child, signal.SIGKILL))
        p.kill()
        p.wait(timeout=10)
        self.assertTrue(queue._group_alive(child))
        with self.assertRaises(evidence.EvidenceError):    # a second drain cannot start while the capture lives
            with evidence.dir_lock(self.root / "queue", name=".drain.lock", timeout=0.3):
                pass
        self.assertEqual(self.drain(D(2026, 12, 1)), 3)
        os.killpg(child, signal.SIGKILL)
        end = time.time() + 10
        while queue._group_alive(child) and time.time() < end:
            time.sleep(0.05)
        with evidence.dir_lock(self.root / "queue", name=".drain.lock", timeout=2):
            pass

    # 3. seal before done
    def test_sealed_started_job_is_completed_not_failed(self):
        jid = self.add("prospecting", "cell-a", runs=1)
        run = self.hand_start(jid, "cell-a")
        run.seal()
        self.assertEqual(self.drain(D(2026, 12, 2)), 0)
        j = self.jobs()[jid]
        self.assertEqual((j["status"], j["fails"], j["last_done"]), ("complete", 0, "2026-12-02"))
        self.assertEqual(self.runner.calls, [])
        self.assertEqual(self.drain(D(2026, 12, 3)), 0)       # idempotent: nothing more happens
        self.assertEqual([r["ev"] for r in self.rows()].count("done"), 1)

    def test_sealed_run_of_another_job_is_not_adopted(self):
        a = self.add("prospecting", "cell-a", runs=1)
        other = self.add("prospecting", "cell-b", runs=1)
        # the folder's job file names another job: not this job's own
        run2 = evidence.open_run("prospects", "cell-a", "2026-12-01", self.env)
        run2.write("out/job-run1.json", json.dumps({"job_id": f"{other}-r1"}).encode())
        run2.seal()
        with self.assertRaises(queue.QueueError):
            queue._owned_run(self.root, self.jobs()[a], 1, str(run2.path))

    # 4. run-dir ownership
    def test_start_with_another_subject_run_dir_is_corrupt(self):
        a = self.add("prospecting", "cell-a")
        self.add("prospecting", "cell-b")
        foreign = evidence.open_run("prospects", "cell-b", "2026-12-01", self.env)
        self.raw({"ev": "start", "job_id": a, "run": 1, "date": "2026-12-01", "run_dir": str(foreign.path)})
        with self.assertRaises(queue.QueueError):
            queue.load_all(self.root)
        self.assertEqual(self.drain(D(2026, 12, 2)), 1)
        self.assertEqual(self.runner.calls, [])

    def test_manifest_naming_another_job_is_refused_before_reuse(self):
        a = self.add("prospecting", "cell-a")
        run = self.hand_start(a, "cell-a")
        run.write("out/job-run1.json", json.dumps({"job_id": "aeo-other-r1"}).encode())   # not this job's folder
        self.assertEqual(self.drain(D(2026, 12, 2)), 1)
        self.assertEqual(self.runner.calls, [])
        self.assertEqual(self.jobs()[a]["status"], "started")     # nothing was failed, resumed or sealed
        self.assertFalse(run.sealed)

    # 6. consent
    def test_probes_need_a_valid_consent_record_for_the_same_origin(self):
        pdf = self.root / "clients" / "acme" / "consent"
        url = "https://acme.example/page"
        self.consent("acme", origin=None)
        self.assertFalse(queue.probe_authorized(self.root, "acme", "c1", url))       # PDF alone: no probes
        side = pdf / "2026-11-20-c1.json"
        for body in ("", "not json", "[]", json.dumps({"origin": "https://acme.example"}),
                     json.dumps({"date": "2026-11-20"}), json.dumps({"date": "2026-11-20", "origin": "https://other.example"}),
                     json.dumps({"date": "2026-11-20", "origin": "http://acme.example"}),
                     json.dumps({"date": "2026-13-45", "origin": "https://acme.example"})):
            side.write_text(body)
            self.assertFalse(queue.probe_authorized(self.root, "acme", "c1", url), body)
        side.write_text(json.dumps({"date": "2026-11-20", "origin": "https://ACME.example/"}))
        self.assertTrue(queue.probe_authorized(self.root, "acme", "c1", url))
        self.assertFalse(queue.probe_authorized(self.root, "acme", "c1", "https://acme.example:8443/"))
        self.assertFalse(queue.probe_authorized(self.root, "acme", "c1", "https://www.acme.example/"))

    def test_audit_gets_the_probe_flag_only_for_the_consented_origin(self):
        self.consent("acme", origin="https://other.example")
        self.add("paid_audit", "acme", consent_ref="c1")
        self.drain()
        self.assertEqual(self.auditor.calls, [("https://acme.example/", False)])

    # 7. chronology and parse errors
    def test_events_dated_before_their_start_are_corrupt(self):
        for ev in ("done", "fail", "stopped"):
            self.setUp()
            a = self.add("prospecting", "cell-a")
            self.hand_start(a, "cell-a", date="2026-12-05")
            self.raw({"ev": ev, "job_id": a, "run": 1, "date": "2026-12-01", "reason": "x"})
            with self.assertRaises(queue.QueueError, msg=ev):
                queue.load_all(self.root)

    def test_overflowing_dates_and_bad_urls_become_queue_errors(self):
        a = self.add("prospecting", "cell-a")
        self.hand_start(a, "cell-a", date="2026-12-01")
        self.raw({"ev": "done", "job_id": a, "run": 1, "date": "9999-12-31"})
        with self.assertRaises(queue.QueueError):
            queue.load_all(self.root)
        self.assertEqual(self.drain(), 1)               # an alert, not a traceback
        self.assertTrue(any(c == "alerts" for c, _ in self.msgs))
        self.setUp()
        self.consent("acme")
        for url in ("https://[::1", "https://acme.example:99999/", "https://acme.example:bad/", "https://:443/",
                    "https://acme .example/", "https://user:pw@acme.example/"):
            with self.assertRaises(queue.QueueError, msg=url):
                self.add("paid_audit", "acme", consent_ref="c1", spec_extra={"site_url": url})

    def test_run2_is_due_the_day_after_run1_done(self):
        self.consent("acme")
        jid = self.add("paid_audit", "acme", consent_ref="c1")
        self.clock.set(D(2026, 12, 1), 23, 59)
        queue.drain(self.root, runner=self.runner, budget=self.budget, slack=self.slack, clock=self.clock,
                    auditor=self.auditor, out=lambda s: None)
        self.assertEqual((self.jobs()[jid]["next_run"], self.jobs()[jid]["due"]), (2, "2026-12-02"))

    # 9. admission
    def test_budget_snapshot_for_another_studio_day_is_not_used(self):
        self.add("prospecting", "cell-a")
        stale = lambda: {"date": "2026-11-30", "cap": 30, "remaining": 30, "cooldown_until": None}   # noqa: E731
        self.assertEqual(self.drain(budget=stale), 1)
        self.assertEqual(self.runner.calls, [])

    # 10. audit timeout
    def test_audit_timeout_covers_the_page_cap_at_the_crawl_delay_cap(self):
        self.assertGreaterEqual(queue.audit_timeout(), 15 * 60)
        self.assertGreater(queue.audit_timeout(), 38.5 * 60)    # a 30-page audit paced at 30 s took 38.5 minutes

    # 11. budget config path
    def test_budget_config_path_follows_zs_google_budget(self):
        import pwd
        home = Path(pwd.getpwuid(os.getuid()).pw_dir)
        with mock.patch.dict("os.environ", {"HOME": "/nonexistent-home"}):
            os.environ.pop("ZS_GOOGLE_BUDGET_CONFIG", None)
            self.assertEqual(queue.budget_config_path(), home / ".config/zs-google-budget/config.json")
        cfg = self.root.parent / "budget.json"
        cfg.write_text(json.dumps({"reserve_paid": 7, "hard_ceiling": 44}))
        status = subprocess.CompletedProcess([], 0, stdout=json.dumps({"date": "2026-12-01", "cap": 30, "remaining": 30}))
        with mock.patch.dict("os.environ", {"ZS_GOOGLE_BUDGET_CONFIG": str(cfg)}), \
                mock.patch.object(subprocess, "run", return_value=status):
            self.assertEqual(queue.budget_config_path(), cfg)
            st = queue.default_budget()
        self.assertEqual((st["reserve_paid"], st["hard_ceiling"]), (7, 44))

    # 12. alert intent
    def test_alert_intent_is_recorded_before_the_post(self):
        seen = []

        def slack(channel, msg):
            seen.append([r["ev"] for r in self.rows()])
            return 0
        self.add("prospecting", "cell-a")
        self.runner.codes = [1, 1]
        queue.drain(self.root, runner=self.runner, budget=self.budget, slack=slack, clock=self.clock,
                    auditor=self.auditor, out=lambda s: None)
        self.clock.set(D(2026, 12, 2))
        queue.drain(self.root, runner=self.runner, budget=self.budget, slack=slack, clock=self.clock,
                    auditor=self.auditor, out=lambda s: None)
        self.assertEqual(len(seen), 1)
        self.assertEqual(seen[0].count("alert_pending"), 1)       # on the ledger when the post was made
        self.assertEqual([r["ev"] for r in self.rows()].count("alert_sent"), 1)

    def test_terminal_alert_lost_to_a_crash_is_sent_by_the_next_drain(self):
        jid = self.add("prospecting", "cell-a")
        self.runner.codes = [1, 1]
        with mock.patch.object(queue, "_notify", return_value=False):   # the drain died right after the `fail` event
            self.drain()
            self.drain(D(2026, 12, 2))
        self.assertEqual(self.jobs()[jid]["status"], "failed")
        self.assertEqual(self.msgs, [])
        self.drain(D(2026, 12, 3))
        self.assertEqual(len([m for c, m in self.msgs if c == "alerts" and "failed twice" in m]), 1)
        self.drain(D(2026, 12, 4))
        self.assertEqual(len([m for c, m in self.msgs if "failed twice" in m]), 1)

    def test_misconfigured_evidence_root_still_alerts(self):
        import argparse
        with mock.patch.object(evidence, "root", side_effect=evidence.EvidenceError("inside a git repo")), \
                mock.patch.object(queue, "default_slack", return_value=0) as sl, \
                contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(queue.main(argparse.Namespace(qcmd="drain")), 1)
        sl.assert_called_once()
        self.assertEqual(sl.call_args.args[0], "alerts")

    # 13. wording
    def test_inbox_does_not_claim_a_draft_is_waiting(self):
        self.consent("acme")
        self.add("paid_audit", "acme", consent_ref="c1")
        self.drain()
        self.drain(D(2026, 12, 2))
        inbox = [m for c, m in self.msgs if c == "inbox"]
        self.assertEqual(len(inbox), 1)
        self.assertIn("capture finished; draft build needed", inbox[0])
        self.assertNotIn("waiting", inbox[0])


if __name__ == "__main__":
    unittest.main()

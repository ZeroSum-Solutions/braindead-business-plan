import contextlib
import datetime
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from tests import helpers  # noqa: F401
from zs_aeo import cli, evidence, queue

D = datetime.date
DAY = datetime.timedelta(days=1)


class FakeBudget:
    def __init__(self, cap=30, used=0, cooldown=None):
        self.cap, self.used, self.cooldown = cap, used, cooldown

    def __call__(self):
        return {"cap": self.cap, "remaining": max(self.cap - self.used, 0), "used": self.used,
                "cooldown_until": self.cooldown}


class Runner:
    """Stands in for google_capture.py: spends the job's queries, returns the next code in `codes` (default 0)."""
    def __init__(self, budget, codes=()):
        self.budget, self.codes, self.calls = budget, list(codes), []

    def __call__(self, job_path, run_dir):
        job = json.loads(Path(job_path).read_text())
        self.calls.append(job)
        self.budget.used += len(job["prompts"]) * len(job["surfaces"])
        return self.codes.pop(0) if self.codes else 0


class Base(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.env = {evidence.ENV_ROOT: str(Path(tmp.name).resolve() / "ev")}
        self.root = evidence.init(self.env)
        self.msgs, self.log = [], []
        self.budget = FakeBudget()
        self.runner = Runner(self.budget)

    def slack(self, channel, msg):
        self.msgs.append((channel, msg))

    def spec(self, n_prompts=2, name="spec.json"):
        p = self.root.parent / name
        p.write_text(json.dumps({"prompts": [{"id": f"p{i}", "q": f"best thing {i}"} for i in range(n_prompts)],
                                 "surfaces": ["google_ai_overview"]}))
        return str(p)

    def consent(self, client, ref="c1"):
        d = self.root / "clients" / client / "consent"
        d.mkdir(parents=True, exist_ok=True)
        (d / f"2026-11-20-{ref}.pdf").write_bytes(b"%PDF")

    def add(self, priority, name, n=2, **kw):
        key = "cell" if priority == "prospecting" else "client"
        kw.setdefault("today", D(2026, 12, 1))
        return queue.add_job(self.root, priority, spec_path=self.spec(n, f"{name}.json"), **{key: name}, **kw)

    def drain(self, today, runner=None, budget=None):
        return queue.drain(self.root, runner=runner or self.runner, budget=budget or self.budget, slack=self.slack,
                           today=today, out=self.log.append)

    def jobs(self):
        return queue.load(self.root)


class QueueTests(Base):
    def test_paid_audit_runs_before_prospecting(self):
        self.add("prospecting", "cell-a", runs=1)
        self.add("own_site", "ownsite", runs=1)
        self.consent("acme")
        self.add("paid_audit", "acme", consent_ref="c1", runs=1)
        self.add("care", "carey", runs=1, due="2026-12-01")
        self.assertEqual(self.drain(D(2026, 12, 1)), 0)
        self.assertEqual([c["priority"] for c in self.runner.calls], ["paid_audit", "care", "own_site", "prospecting"])

    def test_job_that_does_not_fit_is_not_started(self):
        self.budget.used = 25   # 5 left
        self.consent("acme")
        big = self.add("paid_audit", "acme", n=6, consent_ref="c1")
        small = self.add("prospecting", "cell-a", n=3)
        self.drain(D(2026, 12, 1))
        self.assertEqual([c["priority"] for c in self.runner.calls], ["prospecting"])   # the smaller job fits
        j = self.jobs()
        self.assertEqual((j[big]["status"], j[big]["next_run"]), ("queued", 1))
        self.assertEqual(j[small]["next_run"], 2)
        self.budget.used = 0
        self.drain(D(2026, 12, 2))
        self.assertIn("paid_audit", [c["priority"] for c in self.runner.calls])

    def test_run2_never_same_day(self):
        jid = self.add("prospecting", "cell-a", n=2)
        self.drain(D(2026, 12, 1))
        self.assertEqual(len(self.runner.calls), 1)
        self.assertEqual(self.jobs()[jid]["due"], "2026-12-02")
        self.budget.used = 0
        self.drain(D(2026, 12, 1))       # same day again, plenty of budget
        self.assertEqual(len(self.runner.calls), 1)
        self.drain(D(2026, 12, 2))
        self.assertEqual([c["run"] for c in self.runner.calls], [1, 2])
        self.assertEqual(self.jobs()[jid]["status"], "complete")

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
        self.drain(D(2026, 12, 1))
        self.assertTrue(self.runner.calls[0]["bot_probe_with_written_consent"])
        # consent file removed before run 2: the drain blocks the job instead of running it
        (self.root / "clients/acme/consent/2026-11-20-c1.pdf").unlink()
        self.drain(D(2026, 12, 2))
        self.assertEqual(len(self.runner.calls), 1)
        self.assertEqual(self.jobs()[jid]["status"], "blocked")
        self.assertTrue(any(c == "alerts" for c, _ in self.msgs))

    def test_care_days_spread_over_month(self):
        slugs = [f"client-{i}" for i in range(40)]
        days = {queue.care_day(s) for s in slugs}
        self.assertTrue(all(1 <= d <= 28 for d in days))
        self.assertGreaterEqual(len(days), 15)
        self.assertEqual(queue.care_day("client-1"), queue.care_day("client-1"))
        today = D(2026, 12, 1)
        for s in slugs[:6]:
            jid = self.add("care", s, today=today)
            self.assertEqual(D.fromisoformat(self.jobs()[jid]["due"]).day, queue.care_day(s))
        self.assertGreater(len({j["due"] for j in self.jobs().values()}), 1)
        # a care job is not due before its day
        s = "client-late"
        d = queue.care_day(s)
        jid = self.add("care", s, today=today)
        self.assertEqual(self.jobs()[jid]["due"], f"2026-12-{d:02d}")

    def test_care_requeues_next_month(self):
        s = "carey"
        d = queue.care_day(s)
        self.add("care", s, due=f"2026-12-{d:02d}")
        self.drain(D(2026, 12, d))
        self.drain(D(2026, 12, d) + DAY)
        queued = [j for j in self.jobs().values() if j["status"] == "queued"]
        self.assertEqual([j["due"] for j in queued], [f"2027-01-{d:02d}"])
        self.assertTrue(any(c == "inbox" for c, _ in self.msgs))

    def test_corrupt_line_stops_the_drain(self):
        self.add("prospecting", "cell-a")
        with open(queue.queue_file(self.root), "a") as f:
            f.write("{not json\n")
        self.assertEqual(self.drain(D(2026, 12, 1)), 1)
        self.assertEqual(self.runner.calls, [])
        self.assertTrue(any(c == "alerts" and "corrupt" in m for c, m in self.msgs))

    def test_dead_mid_job_is_failed_and_requeued(self):
        class Died(BaseException):
            pass

        def dying(job_path, run_dir):
            raise Died()

        jid = self.add("prospecting", "cell-a")
        with self.assertRaises(Died):
            self.drain(D(2026, 12, 1), runner=dying)
        self.assertEqual(self.jobs()[jid]["status"], "started")
        self.drain(D(2026, 12, 2))   # recovery marks it failed, due the next day (12-03); nothing else is due
        j = self.jobs()[jid]
        self.assertEqual((j["status"], j["fails"], j["due"], j["next_run"]), ("queued", 1, "2026-12-03", 1))
        self.assertEqual(self.runner.calls, [])
        self.drain(D(2026, 12, 3))
        self.assertEqual(self.runner.calls[0]["run"], 1)   # run 1 again, not run 2

    def test_stops_and_failures(self):
        a = self.add("prospecting", "cell-a")
        self.runner.codes = [75]
        self.assertEqual(self.drain(D(2026, 12, 1)), 75)       # CAPTCHA or block: stays queued, due unchanged
        self.assertEqual((self.jobs()[a]["status"], self.jobs()[a]["due"]), ("queued", "2026-12-01"))
        self.budget.cooldown = "2026-12-02T08:00"
        self.assertEqual(self.drain(D(2026, 12, 1)), 75)
        self.assertEqual(len(self.runner.calls), 1)
        self.budget.cooldown = None
        self.budget.used = 0
        b = self.add("prospecting", "cell-b")
        c = self.add("prospecting", "cell-c")
        self.runner.codes = [1, 1, 0]
        self.assertEqual(self.drain(D(2026, 12, 1)), 1)        # two failed jobs in a row stop the drain
        self.assertEqual(len(self.runner.calls), 3)
        self.assertEqual(self.jobs()[b]["fails"], 1)
        self.assertEqual(self.jobs()[c]["next_run"], 1)

    def test_job_failing_twice_alerts_once_and_ends(self):
        jid = self.add("prospecting", "cell-a")
        self.runner.codes = [1, 1]
        self.drain(D(2026, 12, 1))
        self.drain(D(2026, 12, 2))
        self.assertEqual(self.jobs()[jid]["status"], "failed")
        self.assertEqual(len([m for c, m in self.msgs if c == "alerts"]), 1)
        self.drain(D(2026, 12, 3))
        self.assertEqual(len(self.runner.calls), 2)

    def test_second_drain_is_refused(self):
        self.assertEqual(self.drain(D(2026, 12, 1)), 0)   # a missing queue file is an empty queue
        with evidence.dir_lock(self.root / "queue", name=".drain.lock"):
            self.assertEqual(self.drain(D(2026, 12, 1)), 3)

    def test_unreadable_budget_refuses_and_alerts(self):
        self.add("prospecting", "cell-a")

        def broken():
            raise queue.QueueError("budget status unreadable")
        self.assertEqual(self.drain(D(2026, 12, 1), budget=broken), 1)
        self.assertEqual(self.runner.calls, [])
        self.assertTrue(self.msgs)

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


if __name__ == "__main__":
    unittest.main()

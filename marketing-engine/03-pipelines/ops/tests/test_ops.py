"""engine ops: slot maths, catch-up once, idempotent reruns, quiet scans, failure alert, plist rendering."""
from __future__ import annotations

import json
import os
import plistlib
import stat
import tempfile
import time
import signal
import unittest
from datetime import datetime
from pathlib import Path
from unittest import mock

from _lib.tests.helpers import REAL_ROOT, RootCase
from ops import alert, jobs, plist, runner, slack_read, slots, state

FAKE_ENGINE = """#!/bin/sh
# fake engine for tests: log the call, fail when $ZS_ENGINE_ROOT/fail exists, flag a leaked billing key
echo "$*" >> "$ZS_ENGINE_ROOT/calls.txt"
[ -n "${ANTHROPIC_API_KEY:-}" ] && echo "LEAK ANTHROPIC_API_KEY" >> "$ZS_ENGINE_ROOT/calls.txt"
[ -n "${OPENAI_API_KEY:-}" ] && echo "LEAK OPENAI_API_KEY" >> "$ZS_ENGINE_ROOT/calls.txt"
if [ -f "$ZS_ENGINE_ROOT/fail" ] || [ -f "$ZS_ENGINE_ROOT/fail-$1" ]; then echo "boom: step failed with token sk-ant-api03-$(printf 'A%.0s' $(seq 1 40))"; exit 1; fi
exit 0
"""


def dt(s: str) -> datetime:
    return datetime.fromisoformat(s)


class OpsCase(RootCase):
    """A throwaway engine root with a fake engine binary, its own state and log dirs, and a recording alert."""

    def setUp(self) -> None:
        super().setUp()
        self.st = Path(tempfile.mkdtemp(prefix="ops-state-"))
        self.lg = Path(tempfile.mkdtemp(prefix="ops-log-"))
        fake = self.root / "fake-engine.sh"
        fake.write_text(FAKE_ENGINE)
        fake.chmod(fake.stat().st_mode | stat.S_IEXEC)
        patcher = mock.patch.dict(os.environ, {"ZS_OPS_STATE_DIR": str(self.st), "ZS_OPS_LOG_DIR": str(self.lg),
                                               "ZS_OPS_ENGINE_CMD": str(fake), "ANTHROPIC_API_KEY": "sk-test-billing"})
        patcher.start()
        self.addCleanup(patcher.stop)
        self.alerts: list[tuple[str, str]] = []
        self.root_stub_pipelines("gate", "intel", "plan", "script", "learn", "cut", "measure", "aeo", "digest", "verify")
        from datetime import date, timedelta
        cal = self.root / "07-outputs" / "acceptance-01" / "calendar.json"       # every test date has a calendar row
        cal.parent.mkdir(parents=True, exist_ok=True)
        cal.write_text(json.dumps({"rows": [{"date": (date(2026, 11, 1) + timedelta(days=i)).isoformat()} for i in range(120)]}))

    def root_stub_pipelines(self, *names: str) -> None:
        for n in names:
            d = self.root / "03-pipelines" / n
            d.mkdir(parents=True, exist_ok=True)
            (d / "cli.py").write_text("SUMMARY = 'stub'\n")

    def alert_fn(self, message: str, *, key: str, **kw) -> dict:
        self.alerts.append((message, key))
        return {"sent": True, "detail": "posted ts=1.0", "returncode": 0}

    def go(self, name: str, now: str, **kw):
        return runner.run_job(jobs.get(name), self.root, now=dt(now), store=self.store, alert_fn=self.alert_fn, **kw)

    def calls(self) -> list[str]:
        p = self.root / "calls.txt"
        return p.read_text().splitlines() if p.exists() else []

    def rows(self, step: str | None = None, *, with_steps: bool = False) -> list[dict]:
        """Ops rows of the runs table; the per-step completion records are left out unless asked for."""
        return [r for r in self.store.read("runs", rehearsal=None)
                if r.get("pipeline") == "ops" and (step is None or r.get("step") == step)
                and (with_steps or not (r.get("data") or {}).get("step_done"))]


class TestSlots(unittest.TestCase):
    def test_keys_and_parse(self):
        brief, inbox = jobs.get("brief"), jobs.get("inbox")
        self.assertEqual(slots.slot_key(brief, dt("2026-11-23T06:31")), "2026-11-23")
        self.assertEqual(slots.slot_key(inbox, dt("2026-11-23T07:30")), "2026-11-23T07:30")
        self.assertEqual(slots.parse_slot(brief, "2026-11-23"), dt("2026-11-23T06:30"))
        self.assertEqual(slots.parse_slot(inbox, "2026-11-23T07:30"), dt("2026-11-23T07:30"))

    def test_weekly_slot_is_only_its_weekday(self):
        week = jobs.get("week")                       # Monday 07:00
        due = slots.due_slots(week, dt("2026-11-26T12:00"), since=dt("2026-11-01T00:00"))
        self.assertEqual([slots.slot_key(week, t) for t in due], ["2026-11-02", "2026-11-09", "2026-11-16", "2026-11-23"])

    def test_interval_slots_stay_in_the_window(self):
        inbox = jobs.get("inbox")                     # every 30 min, 07:00 to 22:00
        due = slots.slots_between(inbox, dt("2026-11-23T00:00"), dt("2026-11-23T23:59"))
        self.assertEqual(due[0], dt("2026-11-23T07:00"))
        self.assertEqual(due[-1], dt("2026-11-23T22:00"))
        self.assertEqual(len(due), 31)

    def test_next_slot(self):
        self.assertEqual(slots.next_slot(jobs.get("week"), dt("2026-11-23T07:00")), dt("2026-11-30T07:00"))
        self.assertEqual(slots.next_slot(jobs.get("brief"), dt("2026-11-23T05:00")), dt("2026-11-23T06:30"))

    def test_catch_up_plan(self):
        brief = jobs.get("brief")                     # catch-up window 14 h
        self.assertEqual(slots.plan_catch_up(brief, dt("2026-11-23T06:29"), "2026-11-22")["action"], "done")
        p = slots.plan_catch_up(brief, dt("2026-11-23T08:00"), "2026-11-22")
        self.assertEqual((p["action"], p["slot"], p["missed"]), ("run", "2026-11-23", []))
        p = slots.plan_catch_up(brief, dt("2026-11-23T08:00"), "2026-11-19")        # slept through three mornings
        self.assertEqual((p["action"], p["slot"], p["missed"]), ("run", "2026-11-23", ["2026-11-20", "2026-11-21", "2026-11-22"]))
        p = slots.plan_catch_up(brief, dt("2026-11-23T22:00"), "2026-11-22")        # 15.5 h late: too old to run
        self.assertEqual((p["action"], p["slot"]), ("expired", "2026-11-23"))
        self.assertEqual(slots.plan_catch_up(brief, dt("2026-11-23T08:00"), "2026-11-23")["action"], "done")


class TestRunner(OpsCase):
    def test_run_once_then_rerun_is_a_no_op(self):
        o = self.go("measure", "2026-11-23T21:05")
        self.assertEqual((o.action, o.status, o.slot, o.exit_code), ("ran", "ok", "2026-11-23", 0))
        self.assertEqual(self.calls(), ["measure run --due"])
        self.assertEqual(state.load(self.root, "measure")["watermark"], "2026-11-23")
        rows = self.rows("measure")
        self.assertEqual([(r["event"], r["status"]) for r in rows], [("start", "started"), ("end", "ok")])
        self.assertTrue(all(r["slot_date"] == "2026-11-23" for r in rows))
        o2 = self.go("measure", "2026-11-23T21:35")           # same slot again: exit 0, nothing repeated
        self.assertEqual((o2.action, o2.exit_code), ("done", 0))
        self.assertEqual(self.calls(), ["measure run --due"])
        self.assertEqual(len(self.rows("measure")), 2)

    def test_catch_up_after_sleep_runs_once_and_closes_the_rest(self):
        state.save(self.root, "brief", {**state.blank("brief"), "watermark": "2026-11-19"})
        o = self.go("brief", "2026-11-23T08:00")
        self.assertEqual((o.action, o.slot), ("ran", "2026-11-23"))
        self.assertEqual(self.calls(), ["plan brief --date 2026-11-23 --post-card"])
        s = state.load(self.root, "brief")
        self.assertEqual((s["watermark"], s["missed"]), ("2026-11-23", ["2026-11-20", "2026-11-21", "2026-11-22"]))
        self.assertEqual(self.go("brief", "2026-11-23T08:01").action, "done")
        self.assertEqual(len(self.calls()), 1)

    def test_expired_slot_is_closed_without_a_run(self):
        state.save(self.root, "brief", {**state.blank("brief"), "watermark": "2026-11-22"})
        o = self.go("brief", "2026-11-23T22:00")
        self.assertEqual((o.action, o.status), ("expired", "skipped"))
        self.assertEqual(self.calls(), [])
        self.assertEqual(state.load(self.root, "brief")["watermark"], "2026-11-23")
        self.assertEqual(self.alerts, [])

    def test_failure_posts_one_alert_line_with_the_log_path_and_keeps_the_slot_open(self):
        (self.root / "fail").write_text("")
        o = self.go("measure", "2026-11-23T21:05")
        self.assertEqual((o.status, o.exit_code), ("failed", 1))
        self.assertEqual(len(self.alerts), 1)
        line, key = self.alerts[0]
        self.assertNotIn("\n", line)
        self.assertIn("measure", line)
        self.assertIn("2026-11-23", line)
        self.assertIn(str(self.lg), line)                      # the log path
        self.assertNotIn("sk-ant-api03", line)                 # redacted
        self.assertEqual(key, "zab-engine:measure:2026-11-23")
        log = next(self.lg.glob("measure-2026-11-23-*.log"))
        self.assertNotIn("sk-ant-api03-AAAA", log.read_text())
        self.assertIsNone(state.load(self.root, "measure")["watermark"])
        end = [r for r in self.rows("measure") if r["event"] == "end" and r["status"] == "failed"][0]
        self.assertEqual((end["exit_code"], end["log_path"]), (1, line.split("log ")[1]))
        (self.root / "fail").unlink()                          # the next trigger retries the same slot
        o2 = self.go("measure", "2026-11-23T21:35")
        self.assertEqual((o2.status, o2.slot), ("ok", "2026-11-23"))

    def test_child_gets_no_billing_key(self):
        self.go("measure", "2026-11-23T21:05")
        self.assertFalse([c for c in self.calls() if c.startswith("LEAK")], self.calls())

    def test_drill_alerts_tagged_and_never_moves_the_watermark(self):
        o = self.go("week", "2026-11-23T08:00", drill=True)
        self.assertEqual((o.action, o.status, o.exit_code), ("drill", "failed", 1))
        self.assertTrue(self.alerts[0][0].startswith("[drill] ZAB engine job week failed"))
        self.assertEqual(self.calls(), [])
        self.assertIsNone(state.load(self.root, "week")["watermark"])
        self.assertTrue(next(self.lg.glob("week-2026-11-23-*.log")).exists())     # the log path in the alert is real

    def test_dry_run_writes_rows_leaves_state_alone_and_repeats_as_a_no_op(self):
        o = self.go("week", "2026-11-23T08:00", dry_run=True)
        self.assertEqual((o.action, o.exit_code), ("dry_run", 0))
        rows = self.rows("week")
        self.assertEqual([r["event"] for r in rows], ["start", "end"])
        self.assertTrue(all((r["data"] or {}).get("dry_run") for r in rows))
        self.assertEqual(self.calls(), [])
        self.assertIsNone(state.load(self.root, "week")["watermark"])
        o2 = self.go("week", "2026-11-23T08:30", dry_run=True)
        self.assertEqual((o2.action, o2.exit_code), ("already_dry", 0))
        self.assertEqual(len(self.rows("week")), 2)
        # a real run is still due afterwards: the dry run did not close the slot
        self.assertEqual(self.go("week", "2026-11-23T08:31").action, "ran")

    def test_pipeline_not_built_is_skipped_quietly_and_retried_later(self):
        import shutil
        shutil.rmtree(self.root / "03-pipelines" / "measure")
        o = self.go("measure", "2026-11-23T21:05")
        self.assertEqual((o.action, o.status), ("not_built", "skipped"))
        self.assertEqual((self.alerts, self.calls()), ([], []))
        self.assertIsNone(state.load(self.root, "measure")["watermark"])
        self.root_stub_pipelines("measure")
        self.assertEqual(self.go("measure", "2026-11-23T21:20").action, "ran")

    def test_lost_state_file_is_rebuilt_from_the_runs_table(self):
        self.go("measure", "2026-11-23T21:05")
        (self.st / "measure.json").unlink()
        o = self.go("measure", "2026-11-23T21:40")
        self.assertEqual(o.action, "done")
        self.assertEqual(self.calls(), ["measure run --due"])

    def test_a_second_process_on_the_same_job_backs_off(self):
        with state.job_lock(self.root, "measure") as got:
            self.assertTrue(got)
            o = self.go("measure", "2026-11-23T21:05")
        self.assertEqual((o.action, o.exit_code), ("busy", 0))
        self.assertEqual(self.calls(), [])

    def test_weekly_job_runs_its_steps_in_order(self):
        self.go("week", "2026-11-23T07:10")
        self.assertEqual(self.calls(), ["learn build", "plan week --from 2026-11-23", "script week --from 2026-11-23"])

    def test_a_failing_step_stops_the_steps_after_it(self):
        (self.root / "fail").write_text("")
        self.go("week", "2026-11-23T07:10")
        self.assertEqual(self.calls(), ["learn build"])


class TestQuietScan(OpsCase):
    def inbox(self, text: str | None) -> None:
        (self.root / "data").mkdir(exist_ok=True)
        p = self.root / "data" / "inbox.txt"
        p.write_text(text) if text is not None else (p.unlink() if p.exists() else None)

    def test_quiet_inbox_runs_no_model_step(self):
        self.inbox("# comments only\n")
        o = self.go("inbox", "2026-11-23T09:00")
        self.assertEqual(o.status, "ok")
        self.assertEqual(self.calls(), ["gate ingest"])         # the Slack read runs; the model step does not
        end = [r for r in self.rows("inbox") if r["event"] == "end"][-1]
        self.assertEqual(end["data"]["model_calls"], 0)
        self.assertEqual([s["status"] for s in end["data"]["steps"]], ["ok", "quiet_skip"])

    def test_new_inbox_text_runs_the_model_step_once(self):
        self.inbox("https://example.test/a\n")
        self.go("inbox", "2026-11-23T09:00")
        self.assertEqual(self.calls(), ["gate ingest", "intel inbox"])
        self.go("inbox", "2026-11-23T09:30")                   # same text again: quiet
        self.assertEqual(self.calls(), ["gate ingest", "intel inbox", "gate ingest"])
        self.inbox("https://example.test/a\nhttps://example.test/b\n")
        self.go("inbox", "2026-11-23T10:00")
        self.assertEqual(self.calls()[-2:], ["gate ingest", "intel inbox"])

    def test_cut_ignores_an_empty_folder_and_a_file_still_being_written(self):
        raw = self.root / "assets" / "raw"
        raw.mkdir(parents=True)
        self.assertEqual(self.go("cut", "2026-11-23T10:00").action, "idle")
        f = raw / "clip1.mov"
        f.write_bytes(b"x" * 10)
        self.assertEqual(self.go("cut", "2026-11-23T10:00").action, "idle")     # younger than the 60 s settle time
        self.assertEqual(self.calls(), [])

    def _drop(self, rel: str, size: int = 10):
        f = self.root / "assets" / "raw" / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_bytes(b"x" * size)
        old = time.time() - 300
        os.utime(f, (old, old))
        return f

    def test_cut_runs_once_per_drop_and_once_per_new_day(self):
        self._drop("day-02/clip1.mov")
        (self.root / "assets" / "raw" / "day-02" / "notes.txt").write_text("not media")
        o = self.go("cut", "2026-11-23T10:00")
        self.assertEqual((o.action, o.status), ("ran", "ok"))
        self.assertTrue(o.slot.startswith("drop-"))
        self.assertEqual(self.calls(), ["cut run --day 02"])
        self.assertEqual(self.go("cut", "2026-11-23T10:05").action, "idle")     # same file: nothing new
        self._drop("day-03/clip2.mp4")
        self._drop("day-04/clip3.mp4")
        self.assertEqual(self.go("cut", "2026-11-23T10:10").action, "ran")
        self.assertEqual(self.calls(), ["cut run --day 02", "cut run --day 03", "cut run --day 04"])

    def test_cut_skips_a_day_that_already_has_a_version(self):
        v1 = self.root / "07-outputs" / "acceptance-01" / "day01" / "v1"
        v1.mkdir(parents=True)
        (v1 / "manifest.json").write_text("{}")
        self._drop("day-01/clip1.mov")
        o = self.go("cut", "2026-11-23T10:00")
        self.assertEqual(o.status, "skipped")                                    # recorded and closed, not a failure
        self.assertEqual(self.calls(), [])
        step = o.detail["steps"][0]
        self.assertEqual((step["status"], step["days"]["has_version"]), ("no_new_day", ["01"]))
        self.assertEqual(self.go("cut", "2026-11-23T10:05").action, "idle")     # the files count as seen


class TestBriefCalendar(OpsCase):
    def _calendar(self, *days):
        p = self.root / "07-outputs" / "acceptance-01" / "calendar.json"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps({"rows": [{"date": d} for d in days]}))

    def test_a_day_outside_the_calendar_is_a_quiet_run_not_a_failure(self):
        self._calendar("2026-11-23", "2026-11-24")
        o = self.go("brief", "2026-11-19T07:00")
        self.assertEqual((o.action, o.status), ("quiet", "skipped"))
        self.assertEqual(self.calls(), [])
        self.assertEqual(o.detail["model_calls"], 0)

    def test_a_calendar_day_runs_the_brief(self):
        self._calendar("2026-11-23", "2026-11-24")
        o = self.go("brief", "2026-11-23T07:00")
        self.assertEqual((o.action, o.status), ("ran", "ok"))
        self.assertEqual(self.calls(), ["plan brief --date 2026-11-23 --post-card"])


class TestBaseline(OpsCase):
    def test_install_baseline_prevents_a_surprise_backfill(self):
        runner.baseline(jobs.get("week"), self.root, dt("2026-11-24T10:00"))
        self.assertEqual(state.load(self.root, "week")["watermark"], "2026-11-23")
        self.assertEqual(self.go("week", "2026-11-24T10:05").action, "done")
        self.assertEqual(self.calls(), [])


class TestAlert(unittest.TestCase):
    def test_line_is_one_line_redacted_and_bounded(self):
        msg = alert.format_alert("brief", "2026-11-23", "line one\nline two key=sk-ant-api03-" + "Z" * 40 + " " + "x" * 400,
                                 "/tmp/x.log")
        self.assertNotIn("\n", msg)
        self.assertNotIn("sk-ant-api03", msg)
        self.assertTrue(msg.endswith("| log /tmp/x.log"))
        self.assertLess(len(msg), 330)

    def test_send_uses_zs_slack_with_a_key_and_the_alerts_channel(self):
        with tempfile.TemporaryDirectory() as d:
            sink = Path(d) / "args.txt"
            exe = Path(d) / "fake-zs-slack"
            exe.write_text(f'#!/bin/sh\necho "$@" > {sink}\necho "posted ts=1.2"\n')
            exe.chmod(0o755)
            with mock.patch.dict(os.environ, {"ZS_OPS_ALERT_CMD": str(exe)}):
                res = alert.send("hello", key="k1", every=60)
            self.assertTrue(res["sent"])
            self.assertEqual(sink.read_text().split(), ["--key", "k1", "--every", "60", "alerts", "hello"])

    def test_send_never_raises_when_the_tool_is_missing(self):
        with mock.patch.dict(os.environ, {"ZS_OPS_ALERT_CMD": "/nonexistent/zs-slack"}):
            res = alert.send("hello", key="k")
        self.assertFalse(res["sent"])


class TestSlackReadback(unittest.TestCase):
    """J1 / P13-J1-7: a sent=true receipt is read back from Slack history; a fabricated one is caught."""

    LINE = "ZAB engine job brief failed for slot 2026-11-19: step 'plan' exit 1 & more | log /tmp/x.log"

    def runs(self, d: str, *rows: tuple[str, str, str]) -> Path:
        p = Path(d) / "runs.jsonl"
        with p.open("w") as fh:
            for rid, ts, line in rows:
                fh.write(json.dumps({"run_id": rid, "data": {"note": "alert receipt",
                                     "alert": {"sent": True, "detail": f"posted ts={ts}", "line": line}}}) + "\n")
            fh.write(json.dumps({"run_id": "r9", "data": {"alert": {"sent": False, "detail": "skipped (sent within 60s)"}}}) + "\n")
        return p

    def fake(self, store: dict, calls: list | None = None):
        def fetch(params: dict) -> dict:
            if calls is not None:
                calls.append(dict(params))
            lo, hi = float(params["oldest"]), float(params["latest"])
            msgs = [{"ts": t, "text": x} for t, x in store.items() if lo <= float(t) <= hi]
            return {"ok": True, "messages": msgs, "has_more": False}
        return fetch

    def test_a_receipt_slack_holds_with_the_same_text_is_verified(self):
        with tempfile.TemporaryDirectory() as d:
            runs = self.runs(d, ("r1", "1795125478.298199", self.LINE))
            calls: list = []
            store = {"1795125478.298199": self.LINE.replace("&", "&amp;")}      # Slack escapes & in stored text
            res = slack_read.readback(runs, fetch=self.fake(store, calls))
            self.assertTrue(res["verified"], res)
            self.assertEqual((res["matched"], res["receipts"]), (1, 1))
            self.assertEqual(calls[0]["channel"], slack_read.CHANNELS["alerts"])    # reads #agent-alerts, one GET page

    def test_a_fabricated_receipt_is_not_verified(self):
        with tempfile.TemporaryDirectory() as d:
            runs = self.runs(d, ("r1", "1795125478.298199", self.LINE), ("r2", "1795125999.000100", self.LINE))
            res = slack_read.readback(runs, fetch=self.fake({"1795125478.298199": self.LINE}))
            self.assertFalse(res["verified"])
            self.assertTrue(any("no message at ts 1795125999.000100" in p for p in res["problems"]), res)

    def test_a_message_with_other_text_is_not_verified(self):
        with tempfile.TemporaryDirectory() as d:
            runs = self.runs(d, ("r1", "1795125478.298199", self.LINE))
            res = slack_read.readback(runs, fetch=self.fake({"1795125478.298199": "hello"}))
            self.assertFalse(res["verified"])
            self.assertIn("differs", " ".join(res["problems"]))

    def test_no_token_or_a_slack_error_is_never_a_pass(self):
        with tempfile.TemporaryDirectory() as d:
            runs = self.runs(d, ("r1", "1795125478.298199", self.LINE))
            with mock.patch.object(slack_read, "read_token", return_value=""):
                res = slack_read.readback(runs)
            self.assertFalse(res["verified"])
            self.assertIn("token", " ".join(res["problems"]))
            res = slack_read.readback(runs, fetch=lambda p: {"ok": False, "error": "missing_scope"})
            self.assertFalse(res["verified"])
            self.assertIn("missing_scope", " ".join(res["problems"]))

    def test_no_receipts_and_malformed_receipts_are_not_a_pass(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertFalse(slack_read.readback(Path(d) / "none.jsonl", fetch=self.fake({}))["verified"])
            runs = self.runs(d, ("r1", "not-a-ts", self.LINE))
            runs.write_text(runs.read_text().replace("posted ts=not-a-ts", "posted ts=oops"))
            res = slack_read.readback(runs, fetch=self.fake({}))
            self.assertFalse(res["verified"])
            self.assertIn("no ts", " ".join(res["problems"]))

    def test_pages_are_followed_and_only_history_is_called(self):
        pages = [{"ok": True, "messages": [{"ts": "5.000001", "text": "a"}], "has_more": True,
                  "response_metadata": {"next_cursor": "c2"}},
                 {"ok": True, "messages": [{"ts": "6.000001", "text": "b"}], "has_more": False}]
        seen = []

        def fetch(params):
            seen.append(params.get("cursor"))
            return pages[len(seen) - 1]
        got, err = slack_read.history("C1", "5.0", "7.0", fetch=fetch)
        self.assertIsNone(err)
        self.assertEqual(got, {"5.000001": "a", "6.000001": "b"})
        self.assertEqual(seen, [None, "c2"])
        self.assertIn("conversations.history", slack_read.API)
        self.assertNotIn("postMessage", Path(slack_read.__file__).read_text())


class TestPlists(unittest.TestCase):
    def test_nine_jobs_render_and_lint(self):
        self.assertEqual(len(jobs.JOBS), 9)
        self.assertEqual(sorted(jobs.NAMES), sorted(["brief", "cut", "inbox", "measure", "intel", "week", "aeo", "digest", "verify"]))
        with tempfile.TemporaryDirectory() as d:
            for j in jobs.JOBS:
                p = Path(d) / f"{j.label}.plist"
                p.write_bytes(plist.fill(plist.render_template(j), Path("/engine/root"), Path("/home/x"), Path("/logs")))
                ok, msg = plist.lint(p)
                self.assertTrue(ok, msg)
                data = plistlib.loads(p.read_bytes())
                self.assertEqual(data["Label"], "com.zs.zab.engine." + j.name)
                self.assertEqual(data["ProgramArguments"], ["/engine/root/bin/engine", "ops", "run", j.name])
                self.assertTrue(data["RunAtLoad"])
                self.assertNotIn("{{", p.read_text())
                self.assertNotIn("ANTHROPIC", p.read_text())

    def test_calendar_shapes(self):
        week = plistlib.loads(plist.render_template(jobs.get("week")))
        self.assertEqual(week["StartCalendarInterval"], {"Weekday": 1, "Hour": 7, "Minute": 0})        # Monday
        intel = plistlib.loads(plist.render_template(jobs.get("intel")))
        self.assertEqual(intel["StartCalendarInterval"]["Weekday"], 0)                                  # Sunday
        inbox = plistlib.loads(plist.render_template(jobs.get("inbox")))
        self.assertEqual(len(inbox["StartCalendarInterval"]), 31)      # one trigger per logical slot, none at 22:30
        cut = plistlib.loads(plist.render_template(jobs.get("cut")))
        self.assertEqual(cut["WatchPaths"], ["{{ENGINE_ROOT}}/assets/raw"])
        self.assertNotIn("StartCalendarInterval", cut)

    def test_weekday_map(self):
        self.assertEqual([plist.launchd_weekday(i) for i in range(7)], [1, 2, 3, 4, 5, 6, 0])


class TestResumeAndReconcile(OpsCase):
    """Review P12 WARN fixes: incomplete slots stay open, a failed job resumes, a crash loses nothing."""

    def test_a_slot_with_a_missing_step_stays_open_and_resumes_only_what_is_left(self):
        import shutil
        for n in ("plan", "script"):
            shutil.rmtree(self.root / "03-pipelines" / n)
        o = self.go("week", "2026-11-23T07:10")
        self.assertEqual((o.action, o.exit_code), ("incomplete", 0))
        self.assertEqual(self.calls(), ["learn build"])
        self.assertIsNone(state.load(self.root, "week")["watermark"])             # the slot is NOT closed
        n_rows = len(self.rows("week"))
        o = self.go("week", "2026-11-23T07:40")                                  # nothing changed: no work, no rows
        self.assertEqual((o.action, len(self.rows("week"))), ("not_built", n_rows))
        self.root_stub_pipelines("plan", "script")
        o = self.go("week", "2026-11-23T08:10")
        self.assertEqual((o.action, o.status), ("ran", "ok"))
        self.assertEqual(self.calls(), ["learn build", "plan week --from 2026-11-23", "script week --from 2026-11-23"])
        self.assertEqual(state.load(self.root, "week")["watermark"], "2026-11-23")

    def test_a_failure_in_a_later_step_does_not_repeat_the_earlier_steps(self):
        (self.root / "fail-script").write_text("")
        o = self.go("week", "2026-11-23T07:10")
        self.assertEqual(o.status, "failed")
        self.assertEqual(self.calls(), ["learn build", "plan week --from 2026-11-23", "script week --from 2026-11-23"])
        (self.root / "fail-script").unlink()
        o = self.go("week", "2026-11-23T07:40")
        self.assertEqual((o.action, o.status), ("ran", "ok"))
        self.assertEqual(self.calls()[3:], ["script week --from 2026-11-23"])    # only the step that failed ran again
        end = [r for r in self.rows("week") if r["event"] == "end"][-1]
        self.assertEqual([x["status"] for x in end["data"]["steps"]], ["resumed_skip", "resumed_skip", "ok"])

    def test_crash_after_the_end_row_but_before_the_state_save_repeats_nothing(self):
        self.go("measure", "2026-11-23T21:05")
        state.save(self.root, "measure", state.blank("measure"))                 # the save never happened
        o = self.go("measure", "2026-11-23T21:35")
        self.assertEqual(o.action, "done")
        self.assertEqual(self.calls(), ["measure run --due"])
        # older watermark (not missing): reconcile still lifts it from the durable rows
        state.save(self.root, "measure", {**state.blank("measure"), "watermark": "2026-11-22"})
        self.assertEqual(self.go("measure", "2026-11-23T21:50").action, "done")
        self.assertEqual(len(self.calls()), 1)

    def test_deleted_state_restores_watched_file_keys_and_the_inbox_hash(self):
        raw = self.root / "assets" / "raw"
        raw.mkdir(parents=True)
        f = raw / "clip1.mov"
        f.write_bytes(b"x" * 10)
        old = time.time() - 300
        os.utime(f, (old, old))
        self.assertEqual(self.go("cut", "2026-11-23T10:00").action, "ran")
        (self.st / "cut.json").unlink()
        self.assertEqual(self.go("cut", "2026-11-23T10:05").action, "idle")      # the file is not processed twice
        (self.root / "data").mkdir(exist_ok=True)
        (self.root / "data" / "inbox.txt").write_text("https://example.test/a\n")
        self.go("inbox", "2026-11-23T09:00")
        self.assertEqual(self.calls()[-2:], ["gate ingest", "intel inbox"])
        (self.st / "inbox.json").unlink()
        self.go("inbox", "2026-11-23T09:30")
        self.assertEqual(self.calls()[-1], "gate ingest")                         # the same text stays quiet
        self.assertNotEqual(self.calls()[-2:], ["gate ingest", "intel inbox"])

    def test_install_baseline_survives_a_lost_state_file(self):
        runner.baseline(jobs.get("week"), self.root, dt("2026-11-24T10:00"), store=self.store)
        (self.st / "week.json").unlink()
        self.assertEqual(self.go("week", "2026-11-24T10:05").action, "done")
        self.assertEqual(self.calls(), [])


class TestProcessGroup(OpsCase):
    def test_timeout_ends_the_children_of_the_step_before_it_returns(self):
        pidfile = self.root / "child.pid"
        slow = self.root / "slow-engine.sh"
        slow.write_text(f'#!/bin/sh\nsleep 300 &\necho $! > {pidfile}\nwait\n')
        slow.chmod(0o755)
        step = jobs.Step("measure", ("run",))
        with mock.patch.dict(os.environ, {"ZS_OPS_ENGINE_CMD": str(slow)}):
            rc, text = runner._run_child(self.root, jobs.get("measure"), step, "2026-11-23", self.lg / "x.log", {}, timeout_s=1)
        self.assertEqual(rc, 124)
        self.assertIn("timeout", text)
        pid = int(pidfile.read_text())
        with self.assertRaises(ProcessLookupError):
            os.kill(pid, 0)                                                      # the grandchild is gone, reaped by init

    def test_a_child_left_behind_after_a_normal_exit_is_ended_too(self):
        pidfile = self.root / "left.pid"
        eng = self.root / "leaver.sh"
        eng.write_text(f'#!/bin/sh\n(sleep 300 >/dev/null 2>&1 </dev/null &) ; sleep 0.2\npgrep -n -f "sleep 300" > {pidfile} || true\nexit 0\n')
        eng.chmod(0o755)
        step = jobs.Step("measure", ("run",))
        with mock.patch.dict(os.environ, {"ZS_OPS_ENGINE_CMD": str(eng)}):
            rc, _ = runner._run_child(self.root, jobs.get("measure"), step, "2026-11-23", self.lg / "y.log", {})
        self.assertEqual(rc, 0)
        time.sleep(0.3)
        pid = int(pidfile.read_text().strip())
        with self.assertRaises(ProcessLookupError):
            os.kill(pid, 0)


class TestScheduledArguments(unittest.TestCase):
    """The schedule must call commands the real parsers accept (the fake engine accepts anything)."""

    def _engine(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("engine_cli_under_test", REAL_ROOT / "bin" / "engine.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod

    def test_every_step_with_a_built_pipeline_parses_with_the_real_parser(self):
        eng = self._engine()
        checked = []
        for job in jobs.JOBS:
            for step in job.steps:
                if not (REAL_ROOT / "03-pipelines" / step.pipeline / "cli.py").is_file():
                    continue                                                       # not built yet: reported by the runner
                argv = [a.replace("{slot}", "2026-11-23").replace("{day}", "01") for a in step.argv]
                ap = eng.build_parser(argv[0])
                try:
                    args = ap.parse_args(argv)
                except SystemExit as exc:
                    self.fail(f"job {job.name}: `engine {' '.join(argv)}` is refused by its parser (exit {exc.code})")
                self.assertNotEqual(getattr(args.func, "__name__", ""), "_no_cli", argv)
                checked.append((job.name, " ".join(argv)))
        names = {c[0] for c in checked}
        self.assertTrue({"aeo", "digest", "inbox"} <= names, checked)             # the ones Sol found are really covered

    def test_aeo_and_digest_schedules_name_the_implemented_commands(self):
        aeo = jobs.get("aeo")
        self.assertEqual(len(aeo.steps), 2)
        self.assertEqual(aeo.steps[0].argv, ["aeo", "track", "--record", "--google-queue"])
        self.assertEqual(aeo.steps[1].argv, ["aeo", "own-site-enqueue"])
        self.assertTrue(aeo.steps[0].models)
        self.assertFalse(aeo.steps[1].models)
        self.assertEqual(jobs.get("digest").steps[0].argv, ["digest", "build", "--post"])

    def test_plist_triggers_equal_logical_slots(self):
        for j in jobs.JOBS:
            if j.kind == "watch":
                continue
            entries = plist.calendar_entries(j)
            day = dt("2026-11-23T00:00")                                           # a Monday
            logical = {(t.hour, t.minute) for t in slots.slots_between(j, day, day.replace(hour=23, minute=59)) } \
                if j.kind == "interval" else {(j.hour, j.minute)}
            self.assertEqual({(e["Hour"], e["Minute"]) for e in entries}, logical, j.name)
            self.assertEqual(len(entries), len(logical), j.name)

    def test_the_alert_child_gets_no_billing_key(self):
        with tempfile.TemporaryDirectory() as d:
            envdump = Path(d) / "env.txt"
            exe = Path(d) / "fake-zs-slack"
            exe.write_text(f'#!/bin/sh\nenv > {envdump}\necho "posted ts=1.2"\n')
            exe.chmod(0o755)
            parent = {"ZS_OPS_ALERT_CMD": str(exe), "ANTHROPIC_API_KEY": "sk-ant-api03-LEAK", "OPENAI_API_KEY": "sk-LEAK",
                      "ANTHROPIC_AUTH_TOKEN": "tok-LEAK", "SLACK_BOT_TOKEN": "xoxb-LEAK"}
            with mock.patch.dict(os.environ, parent):
                res = alert.send("hello", key="k1", every=60)
            self.assertTrue(res["sent"])
            dumped = envdump.read_text()
            self.assertNotIn("LEAK", dumped)
            self.assertNotIn("ANTHROPIC_API_KEY", dumped)
            self.assertIn("HOME=", dumped)


if __name__ == "__main__":
    unittest.main()

"""Tests for the MausBot routine helpers. Run: python3 -m unittest 09-mausbot/routines/tests/test_routines.py"""
from __future__ import annotations

import fcntl
import importlib.util
import json
import os
import sys
import tempfile
import unittest
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parents[1]
ENGINE = HERE.parents[1]
sys.path.insert(0, str(ENGINE / "03-pipelines"))


def load(name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class NoNetwork:
    """Any HTTP attempt fails the test: proves a path makes no call (and so no model call through MausBot)."""
    def __enter__(self):
        self.p = mock.patch.object(urllib.request, "urlopen", side_effect=AssertionError("network call made"))
        self.p.start()
        return self

    def __exit__(self, *a):
        self.p.stop()


class FakeStore:
    def __init__(self, posts, metrics):
        self.rows = {"posts": posts, "metrics": metrics}

    def current(self, table, rehearsal=False):
        return list(self.rows[table])

    def read(self, table, rehearsal=False):      # every version; this fake keeps one version per row
        return list(self.rows[table])


def post(pid, posted):
    return {"id": pid, "posted_at": posted.isoformat().replace("+00:00", "Z"), "platform": "tiktok", "data": {}}


class DueCheck(unittest.TestCase):
    def setUp(self):
        self.m = load("metric_due_check")
        self.tmp = tempfile.TemporaryDirectory()
        os.environ["ZS_MAUSBOT_STATE_DIR"] = self.tmp.name
        self.now = datetime(2026, 11, 25, 18, 0, tzinfo=timezone.utc)

    def tearDown(self):
        os.environ.pop("ZS_MAUSBOT_STATE_DIR", None)
        self.tmp.cleanup()

    def test_quiet_makes_no_call(self):
        store = FakeStore([post("p1", self.now - timedelta(hours=10))], [])   # 24h window not open yet
        real = self.m.due_windows
        with mock.patch.object(self.m, "due_windows", lambda now: real(now, store)), NoNetwork():
            code, out = self.m.check(self.now)
        self.assertEqual((code, out["status"], out["http_calls"], out["model_calls"]), (0, "quiet", 0, 0))

    def test_due_windows_reads_open_window(self):
        store = FakeStore([post("p1", self.now - timedelta(hours=25)), post("p2", self.now - timedelta(hours=10))], [])
        due = self.m.due_windows(self.now, store)
        self.assertEqual([(d["post"], d["window"]) for d in due], [("p1", "24h")])

    def test_due_window_with_reading_is_quiet(self):
        p = post("p1", self.now - timedelta(hours=25))
        m = {"post_id": "p1", "window": "24h", "captured_at": self.now.isoformat(), "source": "api", "data": {}}
        self.assertEqual(self.m.due_windows(self.now, FakeStore([p], [m])), [])

    def test_due_starts_routine_once(self):
        calls = []
        def http(method, path, body):
            calls.append((method, path))
            if method == "GET":
                return {"routines": [{"id": "r1", "name": self.m.ROUTINE_NAME}]}
            return {"run": {"id": "run1"}}
        due = [{"post": "p1", "window": "24h", "closes": "x"}]
        with mock.patch.object(self.m, "due_windows", lambda now: due):
            c1, o1 = self.m.check(self.now, http=http)
            c2, o2 = self.m.check(self.now, http=http)
        self.assertEqual((c1, o1["status"], o1["run"]), (0, "started", "run1"))
        self.assertEqual((c2, o2["status"]), (0, "waiting"))
        self.assertEqual(calls, [("GET", "/api/routines"), ("POST", "/api/routines/r1/run")])

    def test_an_open_window_is_asked_again_after_the_retry_interval(self):
        calls = []
        def http(method, path, body):
            calls.append(method)
            return {"routines": [{"id": "r1", "name": self.m.ROUTINE_NAME}]} if method == "GET" else {"run": {"id": "run"}}
        due = [{"post": "p1", "window": "24h", "closes": "x"}]
        with mock.patch.object(self.m, "due_windows", lambda now: due):
            self.assertEqual(self.m.check(self.now, http=http)[1]["status"], "started")
            self.assertEqual(self.m.check(self.now + timedelta(hours=1), http=http)[1]["status"], "waiting")
            later = self.now + self.m.RETRY + timedelta(minutes=1)
            self.assertEqual(self.m.check(later, http=http)[1]["status"], "started")
        self.assertEqual(calls.count("POST"), 2)

    def test_the_old_list_state_still_counts_as_asked(self):
        (Path(self.tmp.name) / "metric-due.json").write_text(json.dumps({"asked": ["p1:24h"], "updated": self.now.isoformat()}))
        with mock.patch.object(self.m, "due_windows", lambda now: [{"post": "p1", "window": "24h", "closes": "x"}]):
            self.assertEqual(self.m.check(self.now, dry_run=True)[1]["status"], "waiting")
            self.assertEqual(self.m.check(self.now + self.m.RETRY, dry_run=True)[1]["status"], "would_start")

    def test_the_capture_routine_notifies(self):
        spec = json.loads((HERE / "spec.json").read_text())
        cap = next(r for r in spec["routines"] if r["name"] == "ZAB · Metric capture")
        self.assertIn("measure run --due --notify", cap["prompt"])

    def test_api_down_is_an_error_not_quiet(self):
        def http(*a):
            raise OSError("refused")
        with mock.patch.object(self.m, "due_windows", lambda now: [{"post": "p", "window": "24h", "closes": "x"}]):
            code, out = self.m.check(self.now, http=http)
        self.assertEqual((code, out["status"]), (1, "error"))

    def test_unreadable_tables_are_loud(self):
        def boom(now):
            raise ValueError("bad row")
        with mock.patch.object(self.m, "due_windows", boom):
            code, out = self.m.check(self.now)
        self.assertEqual((code, out["status"]), (2, "error"))


class EngineJob(unittest.TestCase):
    def setUp(self):
        self.m = load("engine_job")
        self.tmp = Path(tempfile.mkdtemp())
        for k, sub in (("ZS_OPS_STATE_DIR", "ops"), ("ZS_MAUSBOT_STATE_DIR", "mb"), ("ZS_MAUSBOT_LOG_DIR", "log")):
            (self.tmp / sub).mkdir()
            os.environ[k] = str(self.tmp / sub)
        fake = self.tmp / "fake-engine"
        fake.write_text("#!/bin/sh\nsleep ${FAKE_SLEEP:-0}\n"
                        "echo '{\"job\": \"brief\", \"action\": \"ran\", \"status\": \"'${FAKE_STATUS:-ok}'\", "
                        "\"exit_code\": '${FAKE_RC:-0}', \"detail\": {}}'\n")
        fake.chmod(0o755)
        os.environ["ZS_ENGINE_JOB_CMD"] = str(fake)

    def tearDown(self):
        for k in ("ZS_OPS_STATE_DIR", "ZS_MAUSBOT_STATE_DIR", "ZS_MAUSBOT_LOG_DIR", "ZS_ENGINE_JOB_CMD",
                  "FAKE_SLEEP", "FAKE_STATUS", "FAKE_RC"):
            os.environ.pop(k, None)

    def test_start_then_wait_ok(self):
        s = self.m.start("brief", None)
        self.assertEqual(s["state"], "started")
        w = self.m.wait("brief", 20, poll_s=0.2)
        self.assertEqual((w["state"], w["code"], w["result"]["status"]), ("finished", 0, "ok"))

    def test_failed_job_exits_1(self):
        os.environ.update(FAKE_STATUS="failed", FAKE_RC="1")
        self.m.start("brief", None)
        w = self.m.wait("brief", 20, poll_s=0.2)
        self.assertEqual(w["code"], 1)

    def test_still_running_exits_4(self):
        os.environ["FAKE_SLEEP"] = "3"
        self.m.start("brief", None)
        w = self.m.wait("brief", 0, poll_s=0.1)
        self.assertEqual((w["state"], w["code"]), ("running", 4))
        self.assertEqual(self.m.wait("brief", 20, poll_s=0.2)["code"], 0)

    def silent_run(self, slot=None):
        (self.tmp / "fake-engine").write_text("#!/bin/sh\necho 'crashed before any result'\nexit 3\n")
        self.m.start("brief", slot)
        return self.m.wait("brief", 20, poll_s=0.2)

    def test_a_run_with_no_result_is_a_failure(self):
        w = self.silent_run()
        self.assertEqual((w["state"], w["code"]), ("finished", 1))
        self.assertIn("no result for this run", w["reason"])

    def test_an_old_ops_receipt_does_not_count(self):
        (self.tmp / "ops" / "brief.json").write_text(json.dumps(
            {"last_status": "ok", "last_attempt_at": "2020-01-01T00:00:00Z", "last_attempt_slot": "2020-01-01"}))
        w = self.silent_run()
        self.assertEqual(w["code"], 1)
        self.assertIn("not written by a run after this start", w["reason"])

    def test_an_ops_receipt_for_another_slot_does_not_count(self):
        far = "2999-01-01T00:00:00Z"
        (self.tmp / "ops" / "brief.json").write_text(json.dumps(
            {"last_status": "ok", "last_attempt_at": far, "last_attempt_slot": "2026-11-19"}))
        self.assertEqual(self.silent_run("2026-11-20")["code"], 1)
        (self.tmp / "ops" / "brief.json").write_text(json.dumps(
            {"last_status": "ok", "last_attempt_at": far, "last_attempt_slot": "2026-11-20"}))
        self.assertEqual(self.silent_run("2026-11-20")["code"], 0)

    def test_lock_held_by_timer_does_not_start(self):
        fd = os.open(self.tmp / "ops" / "brief.lock", os.O_RDWR | os.O_CREAT)
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        try:
            s = self.m.start("brief", None)
            self.assertEqual((s["state"], s["code"]), ("running", 4))
            self.assertFalse(list((self.tmp / "log").iterdir()))     # nothing was spawned
        finally:
            os.close(fd)

    def test_slot_today_is_a_pacific_date(self):
        s = self.m.start("week", "today")
        self.assertRegex(s["slot"], r"^\d{4}-\d{2}-\d{2}$")
        self.assertIn("--slot", s["cmd"])
        self.m.wait("week", 20, poll_s=0.2)


class Spec(unittest.TestCase):
    def test_spec_fills_and_matches_jobs(self):
        reg = load("register")
        from ops import jobs
        spec = json.loads((HERE / "spec.json").read_text())
        bots = {r["bot"]: f"id-{r['bot']}" for r in spec["routines"]}
        want = reg.desired(spec, bots)
        self.assertEqual(len(want), 7)
        for w, r in zip(want, spec["routines"]):
            self.assertNotIn("{", w["prompt"].replace("{\"", ""), w["name"])  # every placeholder filled
            self.assertEqual(w["schedule"]["timeZone"], "America/Los_Angeles")
            if r.get("engine_job"):
                self.assertIn(r["engine_job"], jobs.NAMES)
                self.assertIn(f"engine_job.py start {r['engine_job']}", w["prompt"])
                self.assertTrue(jobs.OWNERSHIP[r["engine_job"]].startswith("mausbot"))
        self.assertEqual(set(jobs.OWNERSHIP), set(jobs.NAMES))
        capture = next(w for w in want if w["name"] == "ZAB · Metric capture")
        self.assertFalse(capture["enabled"])


if __name__ == "__main__":
    unittest.main()

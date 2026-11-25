"""J1 gate sinks: install baselines, live state paths and distinct failure messages."""
import importlib.util
import json
import os
import plistlib
import unittest
from datetime import datetime
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("j1_binding_fixture", Path(__file__).with_name("test_j1_acceptance.py"))
fixture = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixture)
j1 = fixture.j1


class J1StateAndAlertBinding(unittest.TestCase):
    def setUp(self):
        self.case = fixture.J1Acceptance("test_valid_evidence_control")
        self.addCleanup(self.case.doCleanups)
        self.case.setUp()
        self.decoy = self.case.sd
        self.actual = self.case.home / ".local/state/zs-agent-business/ops" / fixture.state.root_id(self.case.root)
        self.actual.mkdir(parents=True)
        for p in self.decoy.glob("*.json"):
            (self.actual / p.name).write_bytes(p.read_bytes())
        self.case.sd = self.actual
        self.enterContext(patch.dict(os.environ, {"ZS_OPS_STATE_DIR": str(self.actual)}))
        self.enterContext(patch.object(j1, "_slack_history", side_effect=self.history))
        for job in j1.JOBS:
            self.live(job)
        for row in self.case.rows:
            if row["data"].get("alert"):
                row["data"]["alert"]["detail"] = "posted ts=" + self.stamp(row["finished_at"])

    @staticmethod
    def stamp(at):
        return f"{datetime.fromisoformat(at.replace('Z', '+00:00')).timestamp():.6f}"

    def history(self, oldest, latest):
        return {r["data"]["alert"]["detail"].removeprefix("posted ts="): r["data"]["alert"]["line"]
                for r in self.case.rows if (r["data"].get("alert") or {}).get("sent") is True}, None

    def live(self, job, *, state_dir=None, template=True):
        rel = f"{j1.L}/com.zs.zab.engine.{job}.plist"
        inst = self.case.home / "Library/LaunchAgents" / Path(rel).name
        d = plistlib.loads(inst.read_bytes())
        if state_dir is not None:
            d["EnvironmentVariables"]["ZS_OPS_STATE_DIR"] = str(state_dir)
            if template:
                src = plistlib.loads(self.case.ctx.path(rel).read_bytes())
                src["EnvironmentVariables"]["ZS_OPS_STATE_DIR"] = str(state_dir)
                self.case.ctx.path(rel).write_bytes(plistlib.dumps(src))
                inst.write_bytes(plistlib.dumps(d))
        text = self.case.loaded(job, d, inst)
        for key, field in (("WorkingDirectory", "working directory"), ("StandardOutPath", "stdout path"),
                           ("StandardErrorPath", "stderr path")):
            text += f"\t{field} = {d[key]}\n"
        text += "\tenvironment = {\n"
        text += "".join(f"\t\t{k} => {v}\n" for k, v in d["EnvironmentVariables"].items()) + "\t}\n"
        self.case.live[job] = text

    def part(self, prefix):
        return self.case.part(self.case.check(), prefix)["ok"]

    def future_baseline(self, slot="2026-11-23", **extra):
        self.case.watermark(slot, **extra)
        for row in self.case.rows:
            if row["run_id"] == "baseline-week":
                row["slot_date"] = slot

    def post(self, run_id, at, *, stamp=None, same_as=None, drill=False):
        failure = self.case.failure(run_id, at=at, drill=drill)
        receipt = self.case.receipt(run_id, at=at, drill=drill)
        alert = receipt["data"]["alert"]
        alert["detail"] = "posted ts=" + (stamp or self.stamp(at))
        if same_as:
            failure["log_path"] = same_as[0]["log_path"]
            alert["line"] = same_as[1]["data"]["alert"]["line"]
        return failure, receipt

    def test_valid_live_state_and_independent_slack_control(self):
        for prefix in ("launchctl print", "each job has a persisted", "failure alerts",
                       "every sent alert receipt is read back"):
            self.assertTrue(self.part(prefix), prefix)

    def test_success_timestamps_cannot_excuse_a_post_install_baseline(self):
        for extra in ({}, {"watermark_at": "2026-11-23T15:01:00Z"},
                      {"last_success_at": "2026-11-23T15:01:00Z"},
                      {"watermark_at": "2026-11-23T15:01:00Z", "last_success_at": "2026-11-23T15:01:00Z"}):
            with self.subTest(extra=tuple(extra)):
                self.future_baseline(watermark_at=None, last_success_at=None)
                self.case.watermark("2026-11-23", **extra)
                self.assertFalse(self.part("each job has a persisted"))

    def test_same_day_baseline_must_already_be_due_at_installation(self):
        self.future_baseline("2026-11-16", watermark_at="2026-11-16T15:01:00Z")
        self.assertFalse(self.part("each job has a persisted"))

    def test_recovered_baseline_cannot_postdate_its_durable_record(self):
        self.future_baseline(installed_at=None, watermark_at="2026-11-23T15:01:00Z")
        self.assertFalse(self.part("each job has a persisted"))

    def test_real_completion_may_advance_past_installation(self):
        self.case.watermark("2026-11-23", watermark_at="2026-11-23T15:01:00Z")
        self.case.row("week", "real-week", "2026-11-23", at="2026-11-23T15:01:00Z", data={"complete": True})
        self.assertTrue(self.part("each job has a persisted"))

    def test_recovered_valid_baselines_still_pass(self):
        for path in self.actual.glob("*.json"):
            state = json.loads(path.read_text())
            state["installed_at"] = None
            path.write_text(json.dumps(state))
        self.assertTrue(self.part("each job has a persisted"))

    def test_verifier_override_cannot_replace_missing_live_state(self):
        for path in self.actual.glob("*.json"):
            path.unlink()
        with patch.dict(os.environ, {"ZS_OPS_STATE_DIR": str(self.decoy)}):
            self.assertTrue(self.part("launchctl print"))
            self.assertFalse(self.part("each job has a persisted"))
        self.assertFalse(list(self.actual.glob("*.json")))

    def test_verifier_override_is_irrelevant_when_live_default_state_exists(self):
        with patch.dict(os.environ, {"ZS_OPS_STATE_DIR": str(self.case.root / "absent")}):
            self.assertTrue(self.part("each job has a persisted"))
        self.assertFalse((self.case.root / "absent").exists())

    def test_each_job_uses_its_own_validated_state_override(self):
        for job in ("week", "inbox"):
            directory = self.case.root / f"{job}-state"
            directory.mkdir()
            (self.actual / f"{job}.json").rename(directory / f"{job}.json")
            self.live(job, state_dir=directory)
        self.assertTrue(self.part("launchctl print"))
        self.assertTrue(self.part("each job has a persisted"))
        self.assertTrue(self.part("`engine ops status`"))

    def test_unvalidated_live_override_cannot_supply_state(self):
        self.live("week", state_dir=self.actual, template=False)
        self.assertFalse(self.part("launchctl print"))
        self.assertFalse(self.part("each job has a persisted"))

    def test_two_failures_seven_hours_apart_cannot_reuse_one_message(self):
        first = self.post("first", "2026-11-16T14:02:00Z")
        self.post("second", "2026-11-16T21:02:00Z", stamp=self.stamp("2026-11-16T14:02:00Z"), same_as=first)
        self.assertFalse(self.part("failure alerts"))
        self.assertFalse(self.part("every sent alert receipt is read back"))

    def test_simultaneous_drills_cannot_reuse_one_message(self):
        first = self.post("first", "2026-11-16T14:02:00Z", drill=True)
        self.post("second", "2026-11-16T14:02:00Z", same_as=first, drill=True)
        self.assertFalse(self.part("failure alerts"))

    def test_distinct_message_timestamp_cannot_predate_failure(self):
        self.post("old-message", "2026-11-16T21:02:00Z", stamp=self.stamp("2026-11-16T14:02:00Z"))
        self.assertFalse(self.part("failure alerts"))

    def test_failure_time_is_required_to_bind_message(self):
        failure, _ = self.post("no-time", "2026-11-16T14:02:00Z")
        failure.pop("started_at")
        failure.pop("finished_at")
        self.assertFalse(self.part("failure alerts"))

    def test_distinct_posts_after_window_still_pass(self):
        first = self.post("first", "2026-11-16T14:02:00Z")
        self.post("second", "2026-11-16T21:02:00Z", same_as=first)
        for prefix in ("failure alerts", "every sent alert receipt is read back", "a repeated failure"):
            self.assertTrue(self.part(prefix), prefix)

    def test_valid_suppression_still_passes(self):
        self.post("first", "2026-11-16T14:02:00Z")
        self.case.failure("second", at="2026-11-16T14:03:00Z")
        self.case.receipt("second", at="2026-11-16T14:03:00Z", sent=False)
        self.assertTrue(self.part("failure alerts"))
        self.assertTrue(self.part("a repeated failure"))


if __name__ == "__main__":
    unittest.main()

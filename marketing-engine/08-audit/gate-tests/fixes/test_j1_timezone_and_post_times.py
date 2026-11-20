"""J1 gate regressions for live timezone overrides and alert event times."""
import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "j1_post_time_fixture", Path(__file__).with_name("test_j1_state_and_alert_binding.py"))
fixture = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixture)
j1 = fixture.j1


class J1Timezone(unittest.TestCase):
    def live(self, block, *, declared=None, value="Pacific/Honolulu"):
        root = Path("/tmp/j1-timezone-root")
        env = {"ZS_ENGINE_ROOT": str(root)}
        if declared is not None:
            env["TZ"] = declared
        expected = {"EnvironmentVariables": env, "WorkingDirectory": str(root)}
        live_env = {**env, **({"TZ": value} if block == "environment" else {})}
        text = f"\tworking directory = {root}\n\tenvironment = {{\n"
        text += "".join(f"\t\t{k} => {v}\n" for k, v in live_env.items()) + "\t}\n"
        if block != "environment":
            text += f"\t{block} = {{\n\t\tTZ => {value}\n\t}}\n"
        return j1._live_execution(text, expected, root)

    def test_undeclared_timezone_is_rejected_in_every_live_block(self):
        for block in ("environment", "inherited environment", "default environment"):
            with self.subTest(block=block):
                self.assertIs(self.live(block), False)

    def test_conflicting_timezone_is_rejected_even_when_shadowed(self):
        for block in ("environment", "inherited environment", "default environment"):
            with self.subTest(block=block):
                self.assertIs(self.live(block, declared="America/Los_Angeles"), False)

    def test_matching_declared_timezone_is_allowed_in_every_live_block(self):
        for block in ("environment", "inherited environment", "default environment"):
            with self.subTest(block=block):
                self.assertTrue(self.live(block, declared="America/Los_Angeles", value="America/Los_Angeles"))


class J1AlertPostTimes(unittest.TestCase):
    def setUp(self):
        self.binding = fixture.J1StateAndAlertBinding("test_valid_live_state_and_independent_slack_control")
        self.addCleanup(self.binding.doCleanups)
        self.binding.setUp()
        self.case = self.binding.case

    def post(self, run_id, posted_at, recorded_at):
        _, receipt = self.binding.post(run_id, posted_at)
        receipt.update(started_at=recorded_at, finished_at=recorded_at)
        return receipt

    def suppression(self, at):
        self.case.failure("retry", at=at)
        self.case.receipt("retry", at=at, sent=False)

    def assert_alerts(self, rate_ok=True, receipts_ok=True):
        result = self.case.check()
        for prefix, want in (("failure alerts", receipts_ok), ("a repeated failure", rate_ok),
                             ("every sent alert receipt is read back", True)):
            self.assertEqual(self.case.part(result, prefix)["ok"], want, prefix)

    def test_posts_six_hours_five_seconds_apart_allow_a_late_first_receipt(self):
        self.post("first", "2026-11-16T14:02:00Z", "2026-11-16T14:02:30Z")
        self.post("second", "2026-11-16T20:02:05Z", "2026-11-16T20:02:05Z")
        self.assert_alerts()

    def test_late_second_receipt_cannot_hide_posts_inside_six_hours(self):
        self.post("first", "2026-11-16T14:02:00Z", "2026-11-16T14:02:00Z")
        self.post("second", "2026-11-16T20:01:55Z", "2026-11-16T20:02:30Z")
        self.assert_alerts(rate_ok=False)

    def test_posts_exactly_six_hours_apart_are_allowed(self):
        self.post("first", "2026-11-16T14:02:00Z", "2026-11-16T14:03:00Z")
        self.post("second", "2026-11-16T20:02:00Z", "2026-11-16T20:02:00Z")
        self.assert_alerts()

    def test_posts_one_microsecond_inside_six_hours_are_rejected(self):
        self.post("first", "2026-11-16T14:02:00.000001Z", "2026-11-16T14:02:01Z")
        self.post("second", "2026-11-16T20:02:00Z", "2026-11-16T20:02:01Z")
        self.assert_alerts(rate_ok=False)

    def test_receipt_order_cannot_reverse_the_order_of_posts(self):
        self.post("first", "2026-11-16T14:02:00Z", "2026-11-16T21:04:00Z")
        self.post("second", "2026-11-16T21:02:00Z", "2026-11-16T21:03:00Z")
        self.assert_alerts()

    def test_late_post_receipt_cannot_extend_the_suppression_window(self):
        self.post("first", "2026-11-16T14:02:00Z", "2026-11-16T14:02:30Z")
        self.suppression("2026-11-16T20:02:05Z")
        self.assert_alerts(receipts_ok=False)

    def test_suppression_after_post_but_before_its_receipt_is_valid(self):
        self.post("first", "2026-11-16T14:02:00Z", "2026-11-16T14:03:00Z")
        self.suppression("2026-11-16T14:02:30Z")
        self.assert_alerts()

    def test_suppression_exactly_six_hours_after_post_is_rejected(self):
        self.post("first", "2026-11-16T14:02:00Z", "2026-11-16T14:03:00Z")
        self.suppression("2026-11-16T20:02:00Z")
        self.assert_alerts(receipts_ok=False)


if __name__ == "__main__":
    unittest.main()

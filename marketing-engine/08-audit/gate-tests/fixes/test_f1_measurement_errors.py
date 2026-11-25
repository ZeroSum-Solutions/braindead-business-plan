"""F1 must expose render failures without accepting unmeasured slides."""
import unittest
from unittest.mock import patch

import test_f1_acceptance as fixtures

Cmd, f1 = fixtures.Cmd, fixtures.f1


class F1MeasurementErrors(unittest.TestCase):
    setUp = fixtures.F1Acceptance.setUp
    write = fixtures.F1Acceptance.write
    html = staticmethod(fixtures.F1Acceptance.html)
    pack = fixtures.F1Acceptance.pack
    refresh = fixtures.F1Acceptance.refresh

    def test_render_failure_preserves_its_cause(self):
        failure = Cmd([], 1, "Chromium bootstrap_check_in: Permission denied (1100)", 0)
        with patch.object(self.ctx, "sh", return_value=failure):
            with self.assertRaisesRegex(f1.checklib.MeasureError, "Permission denied"):
                f1.source_metrics(self.ctx)

    def test_render_failure_returns_failed_result(self):
        failure = Cmd([], 1, "Chromium bootstrap_check_in: Permission denied (1100)", 0)
        with patch.object(self.ctx, "sh", return_value=failure):
            result = f1.run(self.ctx)
        self.assertIs(result["passed"], False)
        self.assertIn("Permission denied", result["blocker"])

    def test_pixel_mismatch_stays_a_failure_and_names_the_export(self):
        failure = Cmd([], 1, "ValueError: slide-02.png differs from its fresh source render", 0)
        with patch.object(self.ctx, "sh", return_value=failure):
            result = f1.run(self.ctx)
        self.assertIs(result["passed"], False)
        self.assertIn("slide-02.png differs", result["blocker"])

    def test_render_diagnostic_is_redacted(self):
        private = "sensitive" + "-fixture-value"
        failure = Cmd([], 1, "render failed; password=" + private, 0)
        with patch.object(self.ctx, "sh", return_value=failure):
            result = f1.run(self.ctx)
        self.assertIs(result["passed"], False)
        self.assertNotIn(private, result["blocker"])


if __name__ == "__main__":
    unittest.main()

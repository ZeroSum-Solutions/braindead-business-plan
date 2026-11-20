"""B3's forged-row proof must complete; fixture and authorization errors prove nothing."""
import importlib.util
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))

spec = importlib.util.spec_from_file_location("b3_forged_probe_errors", ENGINE / "08-audit/checks/B3.py")
b3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b3)


class ForgedProbeErrors(unittest.TestCase):
    def probe(self, alter=None, setup_error=None):
        original = b3._gate_case
        calls = 0

        def fixture(ctx):
            nonlocal calls
            calls += 1
            if calls == 2 and setup_error is not None:
                raise setup_error
            mod, case = original(ctx)
            self.addCleanup(case.doCleanups)
            if calls == 2 and alter is not None:
                alter(case)
            return mod, case

        with patch.object(b3, "_gate_case", side_effect=fixture):
            result = b3._planted_refusals(SimpleNamespace(root=ENGINE))
        self.assertEqual(calls, 2)
        return result

    def change(self, case, owner, name, **kwargs):
        target = case if owner == "case" else case.store
        change = patch.object(target, name, **kwargs)
        change.start()
        self.addCleanup(change.stop)

    def test_real_forged_row_is_explicitly_refused(self):
        self.assertTrue(self.probe()[1])

    def test_second_fixture_failure_fails(self):
        self.assertFalse(self.probe(setup_error=RuntimeError("fixture unavailable"))[1])

    def test_forged_envelope_and_registration_errors_fail(self):
        for method in ("env", "register"):
            with self.subTest(method=method):
                self.assertFalse(self.probe(lambda c: self.change(
                    c, "case", method, side_effect=RuntimeError("fixture incomplete")))[1])

    def test_authorization_error_is_not_a_refusal(self):
        self.assertFalse(self.probe(lambda c: self.change(
            c, "case", "authorize", side_effect=RuntimeError("authorization failed")))[1])

    def test_store_error_is_not_a_verified_rejection(self):
        from _lib.schema import ValidationError
        for error in (RuntimeError("store unavailable"), OSError("write failed"),
                      ValidationError("approvals", ["unexpected validation failure"])):
            with self.subTest(error=type(error).__name__):
                def fail_forgery(case):
                    append = case.store.append

                    def fail(table, row, **kwargs):
                        if table == "approvals":
                            raise error
                        return append(table, row, **kwargs)

                    self.change(case, "store", "append", side_effect=fail)

                self.assertFalse(self.probe(fail_forgery)[1])

    def test_allowed_forged_row_fails(self):
        self.assertFalse(self.probe(lambda c: self.change(
            c, "case", "authorize", return_value=SimpleNamespace(allowed=True, reasons=[])))[1])

    def test_unrelated_refusal_does_not_prove_forged_row_rejection(self):
        self.assertFalse(self.probe(lambda c: self.change(
            c, "case", "authorize", return_value=SimpleNamespace(
                allowed=False, reasons=["store unavailable"])))[1])

    def test_unwritten_forged_row_does_not_prove_rejection(self):
        def discard_forgery(case):
            append = case.store.append

            def discard(table, row, **kwargs):
                if table == "approvals":
                    return SimpleNamespace(written=False, row={**row, "id": "unwritten-row"})
                return append(table, row, **kwargs)

            self.change(case, "store", "append", side_effect=discard)

        self.assertFalse(self.probe(discard_forgery)[1])


if __name__ == "__main__":
    unittest.main()

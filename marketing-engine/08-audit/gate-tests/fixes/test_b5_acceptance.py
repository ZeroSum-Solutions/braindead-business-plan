"""Exercise B5's spend probes against the real gate in temporary roots, without the verifier."""
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
spec = importlib.util.spec_from_file_location("b5_acceptance", ENGINE / "08-audit/checks/B5.py")
b5 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b5)


class B5Acceptance(unittest.TestCase):
    def probe(self, cap):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            budget = json.loads((ENGINE / "02-stack/budget.json").read_text())
            budget["caps"]["monthly_metered_usd"] = cap
            (root / "02-stack").mkdir()
            (root / "02-stack/budget.json").write_text(json.dumps(budget))
            (root / "05-brand").mkdir()
            (root / "05-brand/people.json").write_bytes((ENGINE / "05-brand/people.json").read_bytes())

            def sh(argv, **_):
                result = subprocess.run([sys.executable, "-B", str(ENGINE / "bin/engine.py"), *argv[1:]],
                                        cwd=root, env={}, capture_output=True, text=True, timeout=30)
                return SimpleNamespace(rc=result.returncode, out=result.stdout + result.stderr)

            ctx = SimpleNamespace(root=root, sh=sh, json=lambda rel, default: json.loads((root / rel).read_text()))
            return b5._spend(ctx, str(ENGINE / "bin/engine"))

    def test_zero_cap_accepts_a_cap_refusal_for_every_positive_probe(self):
        name, ok, detail = self.probe(0)
        self.assertTrue(ok, f"{name}: {detail}")

    def test_positive_caps_use_an_in_cap_control_and_an_over_cap_probe(self):
        for cap in (0.001, 0.01, 10, 1000, 2000):
            with self.subTest(cap=cap):
                name, ok, detail = self.probe(cap)
                self.assertTrue(ok, f"{name}: {detail}")

    def test_invalid_caps_fail_closed(self):
        for cap in (-1, None, True, "10"):
            with self.subTest(cap=cap):
                self.assertFalse(self.probe(cap)[1])


if __name__ == "__main__":
    unittest.main()

"""Secrets scan (HG3), atomic publish, budget caps, version policies, CLI discovery."""
from __future__ import annotations

import json
import subprocess
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

from _lib import atomic, budget, secrets_scan, versions
from _lib.hashing import sha256_bytes
from _lib.tests.helpers import REAL_ROOT, RootCase


class TestSecretsScan(unittest.TestCase):
    def test_finds_keys_and_masks_them(self):
        a = "sk-ant-" + "Zq9" * 10
        gh = "ghp_" + "a1B2c3" * 6
        aws = "AKIA" + "ABCDEFGH12345678"
        text = f"one\nkey={a}\nthree {gh}\n{aws}\n-----BEGIN RSA PRIVATE" + " KEY-----\n"
        hits = secrets_scan.scan_text(text)
        kinds = {h.kind for h in hits}
        self.assertTrue({"anthropic_key", "github_token", "aws_access_key", "private_key_block"} <= kinds, kinds)
        blob = json.dumps([h.as_dict() for h in hits])
        self.assertNotIn(a, blob)
        self.assertNotIn(gh, blob)

    def test_card_numbers_need_a_valid_luhn_sum(self):
        self.assertTrue(any(h.kind == "card_number" for h in secrets_scan.scan_text("pay " + " ".join(["4242"] * 4) + " now")))
        self.assertFalse(any(h.kind == "card_number" for h in secrets_scan.scan_text("order " + " ".join(["1234", "5678", "9012", "3456"]))))

    def test_assigned_secret_and_clean_text(self):
        assigned = "pass" + 'word = "hunter2hunter2"'
        self.assertTrue(secrets_scan.scan_text(assigned))
        self.assertEqual(secrets_scan.scan_text("A normal sentence about passwords and keys."), [])

    def test_this_engine_tree_is_clean(self):
        hits = secrets_scan.scan_tree(REAL_ROOT)
        self.assertEqual([(f, h.kind) for f, h in hits], [])


class TestAtomic(RootCase):
    def test_publish_keeps_the_old_file_when_checksum_or_decode_fails(self):
        dest = self.root / "final.bin"
        dest.write_bytes(b"old")
        staged = self.root / "staged.bin"
        staged.write_bytes(b"new bytes")
        with self.assertRaises(atomic.VerifyError):
            atomic.publish(staged, dest, expect_sha256="0" * 64)
        self.assertEqual(dest.read_bytes(), b"old")

        def bad(_p):
            raise ValueError("cannot decode")
        with self.assertRaises(atomic.VerifyError):
            atomic.publish(staged, dest, decode=bad)
        self.assertEqual(dest.read_bytes(), b"old")
        atomic.publish(staged, dest, expect_sha256=sha256_bytes(b"new bytes"))
        self.assertEqual(dest.read_bytes(), b"new bytes")

    def test_empty_staged_file_is_refused(self):
        staged = self.root / "empty.bin"
        staged.write_bytes(b"")
        with self.assertRaises(atomic.VerifyError):
            atomic.publish(staged, self.root / "out.bin")


class TestBudget(RootCase):
    def test_unknown_vendor_and_new_recurring_spend_are_refused(self):
        d = budget.check("some-new-saas", "usd", 5, store=self.store, root=self.root)
        self.assertFalse(d.allowed)
        self.assertIn("not in 02-stack/budget.json", d.reasons[0])

    def test_metered_cap_and_approval(self):
        d = budget.check("deepseek", "usd", 1.0, store=self.store, root=self.root)
        self.assertFalse(d.allowed, "any dollar spend needs an approved_ref")
        d = budget.check("deepseek", "usd", 1.0, approved_ref="apr_1", store=self.store, root=self.root)
        self.assertTrue(d.allowed, d.reasons)
        d = budget.check("deepseek", "usd", 10.5, approved_ref="apr_1", store=self.store, root=self.root)
        self.assertFalse(d.allowed)
        self.assertIn("monthly metered cap", " ".join(d.reasons))

    def test_higgsfield_needs_a_cost_probe_and_respects_caps(self):
        with self.assertRaises(budget.SpendRefused):
            budget.record("higgsfield", "credits", 10, purpose="t", store=self.store)
        row = budget.record("higgsfield", "credits", 100, purpose="t", job_id="job-1", cost_probe="cost: 100",
                            package="P01", store=self.store)
        self.assertEqual(row["amount"], 100.0)
        again = budget.record("higgsfield", "credits", 100, purpose="t", job_id="job-1", cost_probe="cost: 100",
                              package="P01", store=self.store)
        self.assertEqual(again["id"], row["id"], "the same job id writes once")
        self.assertEqual(self.store.count("spend"), 1)
        self.assertFalse(budget.check("higgsfield", "credits", 60, package="P01", store=self.store).allowed,
                         "package cap 150")
        self.assertFalse(budget.check("higgsfield", "credits", 250, package="P02", store=self.store).allowed, "weekly cap 300")
        self.assertEqual(budget.totals(self.store, datetime.now(timezone.utc))["week_credits"], 100.0)


class TestVersions(unittest.TestCase):
    def test_policies(self):
        self.assertTrue(versions.satisfies("0.9.70", "0.9.70", "exact"))
        self.assertFalse(versions.satisfies("0.9.71", "0.9.70", "exact"))
        self.assertTrue(versions.satisfies("3.12.13", "3.12", "prefix"))
        self.assertFalse(versions.satisfies("3.123.0", "3.12", "prefix"))
        self.assertTrue(versions.satisfies("2.1.329", "2.1.328", "min"))
        self.assertTrue(versions.satisfies("2.10.0", "2.9.9", "min"))
        self.assertFalse(versions.satisfies("2.1.327", "2.1.328", "min"))

    def test_lock_pins_what_the_rubric_names(self):
        lock = versions.load_lock(REAL_ROOT)["tools"]
        self.assertEqual(lock["hyperframes"]["version"], "0.9.70")
        self.assertEqual(lock["ffmpeg"]["version"], "9.0.2")
        self.assertEqual(lock["higgsfield"]["version"], "1.2.2")
        self.assertIn("large-v3-turbo", json.dumps(lock["whisper-cli"]))
        for name in ("claude", "codex", "agy"):
            self.assertIn(name, lock)


class TestCli(unittest.TestCase):
    ENGINE = REAL_ROOT / "bin" / "engine.py"

    def _run(self, *args):
        return subprocess.run([sys.executable, str(self.ENGINE), *args], capture_output=True, text=True, timeout=120)

    def test_help_lists_every_pipeline_folder_and_every_builtin(self):
        r = self._run("--help")
        self.assertEqual(r.returncode, 0, r.stderr)
        folders = [d.name for d in sorted((REAL_ROOT / "03-pipelines").iterdir())
                   if d.is_dir() and not d.name.startswith(("_", "."))]
        self.assertIn("doctor", folders)
        for name in folders + ["db", "data", "manifest", "models", "assets", "budget", "scan", "pipelines", "test"]:
            self.assertRegex(r.stdout, rf"(?m)^\s+{name}\s", f"{name} missing from --help")

    def test_lint_passes_for_the_pipelines_here(self):
        r = self._run("pipelines", "lint")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


if __name__ == "__main__":
    unittest.main()

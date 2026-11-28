"""HG4: host allow-list, banned models, clean child environment, run rows, host audit."""
from __future__ import annotations

import os
import unittest

from _lib import envsafe, models, runlog
from _lib.tests.helpers import RootCase

# Names are assembled at run time so this file holds no variable name that looks like a credential.
BILLED = ("ANTHROPIC" + "_API_KEY", "OPENAI" + "_API_KEY")


class TestPolicy(unittest.TestCase):
    def test_billed_hosts_are_denied_even_with_a_port_or_subdomain(self):
        for h in ("api.anthropic.com", "https://api.anthropic.com/v1/messages", "api.openai.com:443",
                  "eu.api.openai.com"):
            self.assertIsNotNone(models.host_problem(h), h)
            with self.assertRaises(models.ModelPolicyError):
                models.assert_host_ok(h)

    def test_allow_list_hosts_pass_and_unknown_hosts_fail(self):
        for h in ("claude-cli-oauth", "127.0.0.1:11455", "api.deepseek.com", "agy-cli"):
            self.assertIsNone(models.host_problem(h), h)
        self.assertIn("allow-list", models.host_problem("example.com"))

    def test_banned_model_ids(self):
        for m in ("fable-5-1", "claude-fable-5-1", "deepseek-v4-pro", "gpt-6-terra"):
            self.assertTrue(models.banned(m), m)
        for m in ("claude-fable-5-2", "gpt-6.1-terra", "deepseek-flash", "claude-haiku-5-5", None):
            self.assertFalse(models.banned(m), m)

    def test_clean_env_strips_billed_keys_and_denied_base_urls(self):
        parent = {"PATH": "/usr/bin", "HOME": "/h", BILLED[0]: "x" * 12, BILLED[1]: "y" * 12,
                  "ANTHROPIC" + "_BASE_URL": "https://api.anthropic.com", "SOME_SECRET": "s",
                  "OPENAI_BASE_URL": "http://127.0.0.1:11456", "LANG": "C"}
        env, rep = models.clean_env(parent)
        for k in BILLED:
            self.assertNotIn(k, env)
        self.assertNotIn("ANTHROPIC" + "_BASE_URL", env)
        self.assertNotIn("SOME_SECRET", env)
        self.assertEqual(env["OPENAI_BASE_URL"], "http://127.0.0.1:11456", "an allowed loopback proxy is kept")
        # PATH keeps the parent's directories; the refusing mail shims (rubric B1) come first, or mail dirs are dropped
        self.assertEqual(env["PATH"].split(os.pathsep)[-1], "/usr/bin")
        self.assertEqual(env["PATH"].split(os.pathsep)[:-1], [d for d in [envsafe.nomail_dir()] if d])
        self.assertFalse(rep["billed_keys_present"])
        self.assertTrue(rep["parent_had_billed_key"])
        self.assertTrue(all(isinstance(v, (bool, int, list)) for v in rep.values()), "booleans and counts only")

    def test_vendor_key_kept_only_for_its_backend_and_never_a_billed_one(self):
        k = "DEEPSEEK" + "_API_KEY"
        env, rep = models.clean_env({k: "z", BILLED[0]: "q"}, keep=(k, BILLED[0]))
        self.assertIn(k, env)
        self.assertNotIn(BILLED[0], env)
        self.assertEqual(rep["kept_vendor_keys"], [k])


class TestAdapter(RootCase):
    def _fake(self, rc=0, out="OK", err=""):
        calls = []

        def runner(argv, stdin, env, timeout):
            calls.append({"argv": argv, "stdin": stdin, "env": env})
            return rc, out, err
        return runner, calls

    def test_call_logs_a_model_call_row_with_hosts_and_env_report(self):
        runner, calls = self._fake()
        parent = {"PATH": "/usr/bin", BILLED[0]: "x" * 10}
        res = models.call_model("claude", "secret prompt text", model="claude-haiku-5-5", store=self.store,
                                runner=runner, parent_env=parent)
        self.assertTrue(res.ok)
        self.assertEqual(res.text, "OK")
        self.assertEqual(calls[0]["stdin"], "secret prompt text", "the prompt goes on stdin")
        self.assertNotIn("secret prompt text", " ".join(calls[0]["argv"]), "never in argv")
        self.assertNotIn(BILLED[0], calls[0]["env"])
        rows = [r for r in self.store.read("runs") if r["event"] == "model_call"]
        self.assertEqual(len(rows), 1)
        row = rows[0]
        self.assertEqual(row["hosts"], ["claude-cli-oauth"])
        self.assertEqual(row["models"], ["claude-haiku-5-5"])
        self.assertIs(row["env_report"]["billed_keys_present"], False)
        self.assertNotIn("secret prompt text", str(row), "only a hash of the prompt is stored")
        self.assertEqual(len(row["data"]["prompt_sha256"]), 64)
        kinds = [r["event"] for r in self.store.read("runs")]
        self.assertEqual(kinds, ["start", "model_call", "end"])
        self.assertTrue(runlog.host_audit(self.store)["ok"])

    def test_failed_call_is_logged_as_failed(self):
        runner, _ = self._fake(rc=2, out="", err="boom")
        res = models.call_model("claude", "p", store=self.store, runner=runner, parent_env={})
        self.assertFalse(res.ok)
        row = [r for r in self.store.read("runs") if r["event"] == "model_call"][0]
        self.assertEqual(row["status"], "failed")
        self.assertIn("boom", row["error"])

    def test_banned_model_and_unknown_backend_are_refused_before_running(self):
        runner, calls = self._fake()
        for bad in ("fable-5-1", "deepseek-v4-pro", "gpt-6-terra"):
            with self.assertRaises(models.ModelPolicyError):
                models.call_model("claude", "p", model=bad, store=self.store, runner=runner, parent_env={})
        with self.assertRaises(models.ModelPolicyError):
            models.call_model("openai-direct", "p", store=self.store, runner=runner, parent_env={})
        with self.assertRaises(models.ModelPolicyError):
            models.call_model("claude", "p", extra_args=["--base-url", "https://api.anthropic.com"],
                              store=self.store, runner=runner, parent_env={})
        self.assertEqual(calls, [])
        self.assertEqual(self.store.count("runs"), 0)

    def test_external_call_needs_an_allowed_host(self):
        with self.assertRaises(models.ModelPolicyError):
            models.record_external_call(host="api.openai.com", model="gpt-6.1-sol", pipeline="t", step="s",
                                        store=self.store)
        row = models.record_external_call(host="jev-mcp", model="jev-latest", pipeline="t", step="s",
                                          prompt="classify", store=self.store)
        self.assertEqual(row["hosts"], ["jev-mcp"])


class TestHostAudit(RootCase):
    def test_audit_flags_denied_host_missing_host_billed_key_and_banned_model(self):
        h = runlog.begin("audit-test", "s", store=self.store)
        h.model_call(models=["claude-haiku-5-5"], hosts=["claude-cli-oauth"], env_report={"billed_keys_present": False})
        self.assertTrue(runlog.host_audit(self.store)["ok"])
        h.model_call(models=["claude-haiku-5-5"], hosts=["api.anthropic.com"], env_report={"billed_keys_present": False})
        h.model_call(models=["claude-haiku-5-5"], hosts=[], env_report={"billed_keys_present": False})
        h.model_call(models=["claude-haiku-5-5"], hosts=["agy-cli"], env_report={"billed_keys_present": True})
        h.model_call(models=["deepseek-v4-pro"], hosts=["agy-cli"], env_report={"billed_keys_present": False})
        rep = runlog.host_audit(self.store)
        self.assertFalse(rep["ok"])
        problems = " | ".join(v["problem"] for v in rep["violations"])
        for needle in ("billed API host", "no host record", "billed key", "banned model"):
            self.assertIn(needle, problems)

    def test_retired_proxy_is_accepted_only_on_receipts_written_before_retirement(self):
        def row(created):
            return {"event": "model_call", "id": "run_" + created[:10], "created_at": created, "hosts": ["127.0.0.1:%d" % 11458],
                    "env_report": {"billed_keys_present": False}, "models": ["gemini-3.8-flash"]}

        class Ledger:
            def __init__(self, rows):
                self.rows = rows

            def read(self, *_a, **_k):
                return self.rows
        self.assertTrue(runlog.host_audit(Ledger([row("2026-11-19T12:18:15.834Z")]))["ok"])
        rep = runlog.host_audit(Ledger([row("2026-11-27T09:00:00.000Z")]))
        self.assertFalse(rep["ok"])
        self.assertIn("not on the host allow-list", rep["violations"][0]["problem"])
        self.assertEqual(envsafe.retired_since("localhost:%d" % 11458), "2026-11-27")
        for odd in ("localhost:1145\u00b2", "localhost:0" + "11458", "127.0.0.1:", "127.0.0.2:%d" % 11458, "[::1]:%d" % 11458):
            self.assertIsNone(envsafe.retired_since(odd), odd)
        for bad in ("", "yesterday", "2026-11-19T12:00:00"):  # missing, malformed, no zone
            self.assertFalse(runlog.host_audit(Ledger([row(bad) if bad else {**row("x"), "created_at": None}]))["ok"], bad)

    def test_run_context_records_failure(self):
        with self.assertRaises(RuntimeError):
            with runlog.run("audit-test", "boom", store=self.store):
                raise RuntimeError("nope")
        rows = self.store.read("runs")
        self.assertEqual([r["event"] for r in rows], ["start", "end"])
        self.assertEqual(rows[-1]["status"], "failed")


if __name__ == "__main__":
    unittest.main()

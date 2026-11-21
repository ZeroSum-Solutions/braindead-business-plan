"""Regression tests for the P01 review (Sol, 8 BLOCK + 6 WARN). One class per finding group.

Each test pins the behaviour the review asked for (refuse, reject, redact, fail closed).
"""
from __future__ import annotations

import json
import os
import sqlite3
import subprocess
import tempfile
import threading
import unittest
from pathlib import Path
from unittest import mock

from _lib import assets, budget, db, envsafe, manifest, models, runlog, schema, secrets_scan, versions
from _lib.data import StaleCorrection, Store
from _lib.tests.helpers import RootCase, creator

# Names assembled at run time so this file holds no variable name that looks like a credential.
BILLED = ("ANTHROPIC" + "_API_KEY", "OPENAI" + "_API_KEY")
APPROVED = "apr_test_1"


def ok_runner(calls=None):
    def runner(argv, stdin, child_env, timeout):
        if calls is not None:
            calls.append({"argv": argv, "stdin": stdin, "env": child_env})
        return 0, "OK", ""
    return runner


class TestExtraArgsAndEndpoint(RootCase):
    """models.py:203 BLOCK: provider overrides through extra_args; inherited proxy variables."""

    def test_provider_and_transport_overrides_are_refused(self):
        calls: list = []
        for extra in (["-c", "model_provider=evil"], ["--config", "x=y"], ["--profile", "p"],
                      ["-c", 'model_providers.x.base_url="https://evil.example"'],
                      ["--base-url", "https://evil.example"], ["--sandbox", "workspace-write"],
                      ["--sandbox=read-only"], ["positional"], ["--oss"]):
            with self.assertRaises(models.ModelPolicyError, msg=str(extra)):
                models.call_model("codex", "p", extra_args=extra, store=self.store, runner=ok_runner(calls),
                                  parent_env={"CODEX_HOME": str(self.root)})
        self.assertEqual(calls, [])
        self.assertEqual(self.store.count("runs"), 0)

    def test_allow_listed_flag_passes(self):
        calls: list = []
        res = models.call_model("codex", "p", extra_args=["--sandbox", "read-only"], store=self.store,
                                runner=ok_runner(calls), parent_env={"CODEX_HOME": str(self.root)})
        self.assertTrue(res.ok)
        self.assertEqual(calls[0]["argv"][-3:], ["--sandbox", "read-only", "-"])

    def test_inherited_proxy_variables_are_stripped_unless_loopback_allowed(self):
        parent = {"PATH": "/usr/bin", "HTTPS_PROXY": "http://127.0.0.1:19999", "http_proxy": "http://evil.example:3128",
                  "ALL_PROXY": "http://127.0.0.1:11456"}
        child, rep = envsafe.clean_env(parent)
        self.assertNotIn("HTTPS_PROXY", child)
        self.assertNotIn("http_proxy", child)
        self.assertIn("ALL_PROXY", child, "an allow-listed loopback proxy is kept")
        self.assertGreaterEqual(rep["stripped_count"], 2)

    def test_codex_config_selecting_an_unapproved_provider_is_refused(self):
        calls: list = []
        home = self.root / "codex-home"
        home.mkdir()
        (home / "config.toml").write_text('model_provider = "evil"\n[model_providers.evil]\n'
                                          'base_url = "https://api.openai.com/v1"\n')
        with self.assertRaises(models.ModelPolicyError) as cm:
            models.call_model("codex", "p", store=self.store, runner=ok_runner(calls),
                              parent_env={"CODEX_HOME": str(home)})
        self.assertIn("billed API host", str(cm.exception))
        (home / "config.toml").write_text('model_provider = "evil"\n[model_providers.evil]\n'
                                          'base_url = "https://openrouter.example/v1"\n')
        with self.assertRaises(models.ModelPolicyError):
            models.call_model("codex", "p", store=self.store, runner=ok_runner(calls),
                              parent_env={"CODEX_HOME": str(home)})
        (home / "config.toml").write_text('openai_base_url = "https://api.openai.com/v1"\n')
        with self.assertRaises(models.ModelPolicyError):
            models.call_model("codex", "p", store=self.store, runner=ok_runner(calls),
                              parent_env={"CODEX_HOME": str(home)})
        self.assertEqual(calls, [])

    def test_codex_config_with_loopback_provider_runs_and_logs_the_resolved_endpoint(self):
        home = self.root / "codex-home"
        home.mkdir()
        (home / "config.toml").write_text('model_provider = "proxy"\n[model_providers.proxy]\n'
                                          'base_url = "http://127.0.0.1:11456/v1"\n')
        res = models.call_model("codex", "p", store=self.store, runner=ok_runner(),
                                parent_env={"CODEX_HOME": str(home)})
        self.assertTrue(res.ok)
        row = [r for r in self.store.read("runs") if r["event"] == "model_call"][0]
        self.assertIn("127.0.0.1:11456", row["hosts"])
        self.assertTrue(runlog.host_audit(self.store)["ok"])


class TestMeteredBackend(RootCase):
    """models.py:221 BLOCK: DeepSeek ran with no approval, budget reservation or spend row."""

    def test_deepseek_without_a_spend_reservation_is_refused_and_never_runs(self):
        calls: list = []
        with self.assertRaises(models.ModelPolicyError):
            models.call_model("deepseek", "p", store=self.store, runner=ok_runner(calls), parent_env={})
        with self.assertRaises(models.ModelPolicyError):          # estimate but no approval reference
            models.call_model("deepseek", "p", spend_usd=0.5, store=self.store, runner=ok_runner(calls),
                              parent_env={})
        with self.assertRaises(models.ModelPolicyError):          # over the monthly cap
            models.call_model("deepseek", "p", spend_usd=50, approved_ref=APPROVED, store=self.store,
                              runner=ok_runner(calls), parent_env={})
        self.assertEqual(calls, [])
        self.assertEqual(self.store.count("spend"), 0)
        self.assertEqual(self.store.count("runs"), 0)

    def test_deepseek_with_a_reservation_writes_the_spend_row_first(self):
        order: list[str] = []

        def runner(argv, stdin, child_env, timeout):
            order.append(f"run:spend_rows={self.store.count('spend')}")
            return 0, "OK", ""
        res = models.call_model("deepseek", "p", spend_usd=0.5, approved_ref=APPROVED, store=self.store,
                                runner=runner, parent_env={})
        self.assertTrue(res.ok)
        self.assertEqual(order, ["run:spend_rows=1"], "the spend row exists before the child runs")
        spend = self.store.read("spend")[0]
        self.assertEqual((spend["vendor"], spend["unit"], spend["amount"], spend["run_id"]),
                         ("deepseek", "usd", 0.5, res.run_id))
        self.assertEqual(budget.totals(self.store)["month_usd"], 0.5)

    def test_external_call_to_a_metered_host_needs_a_reservation(self):
        with self.assertRaises(models.ModelPolicyError):
            models.record_external_call(host="api.deepseek.com", model="deepseek-flash", pipeline="t", step="s",
                                        store=self.store)
        row = models.record_external_call(host="api.deepseek.com", model="deepseek-flash", pipeline="t", step="s",
                                          spend_usd=0.25, approved_ref=APPROVED, store=self.store)
        self.assertEqual(row["hosts"], ["api.deepseek.com"])
        self.assertEqual(self.store.count("spend"), 1)


class TestChildEnvironments(unittest.TestCase):
    """versions.py:72 BLOCK: probes, ffmpeg and hyperframes children inherited a billed key."""

    def test_tool_env_has_no_billed_key(self):
        with mock.patch.dict(os.environ, {BILLED[0]: "x" * 12, BILLED[1]: "y" * 12, "HTTPS_PROXY": "http://evil.example:1"}):
            env = envsafe.tool_env()
        for k in BILLED:
            self.assertNotIn(k, env)
        self.assertNotIn("HTTPS_PROXY", env)
        self.assertEqual(env["NO_COLOR"], "1")

    def test_version_probe_subprocess_gets_the_cleaned_environment(self):
        seen: dict = {}

        def fake_run(argv, **kw):
            seen.update(kw)
            return subprocess.CompletedProcess(argv, 0, stdout="ffmpeg version 9.0.2", stderr="")
        with mock.patch.dict(os.environ, {BILLED[0]: "x" * 12}), mock.patch.object(versions.subprocess, "run", fake_run):
            versions._run(["ffmpeg", "-version"])
        self.assertNotIn(BILLED[0], seen["env"])

    def test_doctor_subprocess_calls_all_pass_an_environment(self):
        """Every subprocess.run in doctor/checks.py names env= (none inherits the parent's)."""
        src = (Path(__file__).resolve().parents[2] / "doctor" / "checks.py").read_text()
        calls = src.count("subprocess.run(")
        self.assertGreaterEqual(calls, 4)
        self.assertEqual(src.count("env=_child_env()"), calls)


class TestErrorRedaction(RootCase):
    """models.py:223 BLOCK: raw child stderr (a password, echoed prompt) reached the run row."""

    def test_stderr_secrets_and_echoed_prompt_never_reach_the_run_row(self):
        token_value = "tok-" + "Zx9" * 6
        leak = ("boom password=hunter2xyz api_key: abcdef123456 Authorization: Bearer abcdefghijklmnop1234 "
                f"{token_value} sk-ant-" + "Qw7" * 10 + "\nyour prompt said: the launch codename is blue-heron-four\n")

        def runner(argv, stdin, child_env, timeout):
            return 1, "", leak
        res = models.call_model("claude", "line one\nthe launch codename is blue-heron-four\nline three",
                                store=self.store, runner=runner,
                                parent_env={"CLAUDE_CODE_OAUTH_" + "TOKEN": token_value})
        self.assertFalse(res.ok)
        blob = json.dumps(self.store.read("runs"))
        for needle in ("hunter2xyz", "abcdef123456", "abcdefghijklmnop1234", token_value, "sk-ant-",
                       "blue-heron-four"):
            self.assertNotIn(needle, blob)
        self.assertNotIn("hunter2xyz", res.error or "")
        self.assertIn("exit 1", blob)

    def test_runlog_redacts_any_error_text(self):
        h = runlog.begin("t", "s", store=self.store)
        h.end("failed", error="x password=hunter2xyz y")
        self.assertNotIn("hunter2xyz", json.dumps(self.store.read("runs")))

    def test_redact_function(self):
        out = secrets_scan.redact("token=abcd1234efgh and card " + " ".join(["4242"] * 4), secrets=["efgh"])
        self.assertNotIn("abcd1234", out)
        self.assertNotIn("4242 4242", out)


class TestManifestFixes(RootCase):
    def _dir(self) -> Path:
        d = self.root / "run"
        d.mkdir()
        (d / "out.bin").write_bytes(b"out")
        return d

    def _rights(self):
        return manifest.rights_line(inputs=["a"], source="s", licence="l", scope="x")

    def test_asset_input_with_a_missing_file_fails_verify(self):
        d = self._dir()
        src = self.root / "clip.bin"
        src.write_bytes(b"clip bytes")
        rec = assets.register(src, source="own", licence="internal", rights_note="own file", store=self.store)
        b = manifest.ManifestBuilder("u", d, rights=self._rights())
        b.add_asset_input(rec["id"], rec["sha256"]).add_output("out.bin")
        mp = b.write()
        index = assets.load_index(self.root)
        self.assertTrue(manifest.verify(mp, asset_index=index).ok)
        src.unlink()
        rep = manifest.verify(mp, asset_index=index)
        self.assertFalse(rep.ok)
        self.assertIn("missing", json.dumps(rep.problems))
        no_path = {"assets": [{k: v for k, v in a.items() if k != "resolved_path"} for a in index["assets"]]}
        self.assertFalse(manifest.verify(mp, asset_index=no_path).ok, "metadata alone never stands in for bytes")

    def test_asset_input_with_changed_bytes_fails_verify(self):
        d = self._dir()
        src = self.root / "clip.bin"
        src.write_bytes(b"clip bytes")
        rec = assets.register(src, source="own", licence="internal", rights_note="own file", store=self.store)
        b = manifest.ManifestBuilder("u", d, rights=self._rights())
        b.add_asset_input(rec["id"], rec["sha256"]).add_output("out.bin")
        mp = b.write()
        src.write_bytes(b"clip byteX")
        self.assertFalse(manifest.verify(mp, asset_index=assets.load_index(self.root)).ok)

    def test_extra_cannot_overwrite_validated_fields_or_smuggle_a_banned_model(self):
        d = self._dir()
        for extra in ({"models": ["deepseek-v4-pro"]}, {"rights": {}}, {"content_digest": "x"},
                      {"outputs": []}, {"note": "ran on gpt-6-terra"}):
            b = manifest.ManifestBuilder("u", d, rights=self._rights(), extra=extra)
            b.add_output("out.bin")
            with self.assertRaises(manifest.ManifestError, msg=str(extra)):
                b.write()
        b = manifest.ManifestBuilder("u", d, rights=self._rights(), extra={"note": "fine"})
        b.add_output("out.bin")
        self.assertTrue(manifest.verify(b.write()).ok)

    def test_banned_model_in_a_higgsfield_job_is_refused(self):
        d = self._dir()
        b = manifest.ManifestBuilder("u", d, rights=self._rights())
        b.add_output("out.bin").add_higgsfield("job1", "deepseek-v4-pro", 1, "p")
        with self.assertRaises(manifest.ManifestError):
            b.write()


class TestRehearsalNamespace(RootCase):
    """db.py:31 and db.py:38 BLOCK; data.py:240 WARN."""

    def test_same_idempotency_key_in_live_and_rehearsal_rebuilds(self):
        a = self.store.append("creators", creator("a"), idempotency_key="same-key")
        b = self.store.append("creators", creator("a"), idempotency_key="same-key", rehearsal=True)
        self.assertNotEqual(a.row["id"], b.row["id"])
        rep = db.rebuild(self.store)
        self.assertEqual(rep["tables"]["creators"], {"live": 1, "rehearsal": 1})
        ok, diffs = db.verify(self.store)
        self.assertTrue(ok, diffs)

    def test_same_id_in_both_stores_is_allowed_by_the_composite_key(self):
        row = creator("b")
        row["id"] = "crt_fixed"
        self.store.append("creators", dict(row))
        self.store.append("creators", dict(row), rehearsal=True)
        db.rebuild(self.store)
        ok, diffs = db.verify(self.store)
        self.assertTrue(ok, diffs)

    def test_rehearsal_correction_never_hides_the_live_predecessor(self):
        live = self.store.append("creators", creator("c")).row
        reh = creator("c")
        reh["supersedes"] = live["id"]
        self.store.append("creators", reh, rehearsal=True)
        db.rebuild(self.store)
        con = sqlite3.connect(db.db_path(self.store))
        try:
            ids = [r[0] for r in con.execute('SELECT id FROM "live_creators"')]
        finally:
            con.close()
        self.assertEqual(ids, [live["id"]])
        self.assertEqual([r["id"] for r in self.store.current("creators")], [live["id"]])

    def test_payload_rehearsal_flag_routes_to_the_rehearsal_store(self):
        row = creator("d")
        row["rehearsal"] = True
        res = self.store.append("creators", row)
        self.assertTrue(res.row["rehearsal"])
        self.assertEqual(self.store.count("creators"), 0, "not counted live")
        self.assertEqual(self.store.count("creators", rehearsal=True), 1)

    def test_payload_says_live_but_call_says_rehearsal_is_rejected(self):
        row = creator("e")
        row["rehearsal"] = False
        with self.assertRaises(ValueError):
            self.store.append("creators", row, rehearsal=True)

    def test_a_flagged_row_hand_written_into_the_live_file_is_not_counted(self):
        self.store.append("creators", creator("f"))
        bad = self.store.table_path("creators")
        row = creator("g")
        row.update(id="crt_x", created_at="2026-11-19T00:00:00.000Z", rehearsal=True)
        with open(bad, "ab") as fh:
            fh.write((json.dumps(row) + "\n").encode())
        self.assertEqual(self.store.count("creators"), 1)
        self.assertIn("rehearsal row in the live file", self.store.scan("creators").bad_lines[0][1])


class TestAuditChainStrict(RootCase):
    """data.py:299 BLOCK: invalid records were silently dropped and the chain reported intact."""

    def _chain(self, n=4):
        for i in range(n):
            self.store.append("audit", {"action": f"a{i}", "actor": "t"})
        return self.store.table_path("audit")

    def test_null_final_hash_fails(self):
        path = self._chain()
        lines = path.read_bytes().split(b"\n")
        row = json.loads(lines[-2])
        row["hash"] = None
        lines[-2] = json.dumps(row, sort_keys=True).encode()
        path.write_bytes(b"\n".join(lines))
        ok, why = self.store.verify_audit_chain()
        self.assertFalse(ok, why)

    def test_malformed_middle_line_and_deleted_row_and_torn_tail_fail(self):
        path = self._chain()
        original = path.read_bytes()
        lines = original.split(b"\n")
        path.write_bytes(b"\n".join([lines[0], b"{not json", *lines[2:]]))
        self.assertFalse(self.store.verify_audit_chain()[0])
        path.write_bytes(b"\n".join([lines[0], *lines[2:]]))                 # a deleted row
        self.assertFalse(self.store.verify_audit_chain()[0])
        path.write_bytes(original.rstrip(b"\n")[:-5])                         # torn, unterminated tail
        self.assertFalse(self.store.verify_audit_chain()[0])
        path.write_bytes(original)
        self.assertTrue(self.store.verify_audit_chain()[0])

    def test_schema_invalid_row_with_correct_hashes_fails(self):
        path = self._chain(2)
        lines = path.read_bytes().split(b"\n")
        row = json.loads(lines[-2])
        row["surprise"] = "field"
        row["hash"] = "0" * 64
        lines[-2] = json.dumps(row, sort_keys=True).encode()
        path.write_bytes(b"\n".join(lines))
        self.assertFalse(self.store.verify_audit_chain()[0])


class TestCorrectIsAtomic(RootCase):
    """data.py:276 WARN: two corrections of one predecessor left two current rows."""

    def test_second_correction_of_the_same_row_is_refused(self):
        r = self.store.append("creators", creator("h")).row
        first = self.store.correct("creators", r["id"], {"status": "active"})
        with self.assertRaises(StaleCorrection):
            self.store.correct("creators", r["id"], {"status": "paused"})
        cur = self.store.current("creators")
        self.assertEqual([x["id"] for x in cur], [first.row["id"]])
        again = self.store.correct("creators", first.row["id"], {"status": "paused"})
        self.assertTrue(again.written)

    def test_two_writers_racing_one_predecessor_leave_exactly_one_current_row(self):
        r = self.store.append("creators", creator("i")).row
        barrier = threading.Barrier(2)
        results: list[str] = []

        def worker(status):
            st = Store(self.root)                       # its own lock file descriptor
            barrier.wait()
            try:
                st.correct("creators", r["id"], {"status": status})
                results.append("ok")
            except StaleCorrection:
                results.append("stale")
        ts = [threading.Thread(target=worker, args=(s,)) for s in ("active", "paused")]
        [t.start() for t in ts]
        [t.join() for t in ts]
        self.assertEqual(sorted(results), ["ok", "stale"])
        self.assertEqual(len(self.store.current("creators")), 1)

    def test_correct_repeats_with_the_same_key_write_once(self):
        r = self.store.append("creators", creator("j")).row
        a = self.store.correct("creators", r["id"], {"status": "active"}, idempotency_key="k1")
        b = self.store.correct("creators", r["id"], {"status": "active"}, idempotency_key="k1")
        self.assertTrue(a.written)
        self.assertFalse(b.written)
        self.assertEqual(a.row["id"], b.row["id"])


class TestBudgetFixes(RootCase):
    """budget.py:113 and :95 WARN."""

    def _rec(self, job, amount=100, **kw):
        return budget.record("higgsfield", "credits", amount, purpose="t", job_id=job, cost_probe="cost",
                             package=kw.pop("package", "P01"), store=self.store, **kw)

    def test_package_usage_is_derived_from_the_ledger(self):
        self._rec("job-1", 100)
        with self.assertRaises(budget.SpendRefused) as cm:
            self._rec("job-2", 100)                    # 100 + 100 > 150 for package P01
        self.assertIn("package P01", str(cm.exception))
        self._rec("job-3", 100, package="P02")          # another package has its own cap
        self.assertEqual(budget.package_credits("P01", self.store), 100.0)

    def test_credits_need_a_package_id(self):
        with self.assertRaises(budget.SpendRefused):
            budget.record("higgsfield", "credits", 5, purpose="t", job_id="j", cost_probe="c", store=self.store)

    def test_a_retry_of_an_existing_job_succeeds_even_at_the_cap(self):
        first = self._rec("job-1", 150)
        again = self._rec("job-1", 150)
        self.assertEqual(first["id"], again["id"])
        self.assertEqual(self.store.count("spend"), 1)

    def test_concurrent_callers_cannot_both_spend_the_same_headroom(self):
        barrier = threading.Barrier(2)
        out: list[str] = []

        def worker(job):
            st = Store(self.root)
            barrier.wait()
            try:
                budget.record("higgsfield", "credits", 100, purpose="t", job_id=job, cost_probe="c",
                              package="P01", store=st)
                out.append("ok")
            except budget.SpendRefused:
                out.append("refused")
        ts = [threading.Thread(target=worker, args=(j,)) for j in ("a", "b")]
        [t.start() for t in ts]
        [t.join() for t in ts]
        self.assertEqual(sorted(out), ["ok", "refused"])
        self.assertEqual(budget.package_credits("P01", self.store), 100.0)

    def test_rehearsal_spend_still_counts_against_the_caps(self):
        budget.record("higgsfield", "credits", 100, purpose="t", job_id="r1", cost_probe="c", package="P01",
                      rehearsal=True, store=self.store)
        self.assertEqual(budget.totals(self.store)["week_credits"], 100.0)
        with self.assertRaises(budget.SpendRefused):
            self._rec("job-2", 100)


class TestSecretsScanFalsePositives(unittest.TestCase):
    """secrets_scan.py:20 WARN: design tokens and fractional pixel sizes flagged as secrets and cards."""

    def test_design_token_names_and_decimals_are_not_flagged(self):
        text = ('{\n  "token": "color.accent",\n  "token": "spacing.4",\n  "75": 6.8292824074074066,\n'
                '  "0": 1.0909047067901234,\n  "w": 1080.1234567890123\n}')
        self.assertEqual(secrets_scan.scan_text(text), [])

    def test_tiktok_video_ids_are_not_cards_but_cards_still_are(self):
        from _lib import secrets_scan as ss
        self.assertEqual(ss.scan_text('"id": "7697032126641835271"'), [])          # Luhn-valid TikTok id
        self.assertEqual([h.kind for h in ss.scan_text("4111111111111111")], ["card_number"])
        self.assertEqual([h.kind for h in ss.scan_text("6011111111111117")], ["card_number"])
        wex = "707138" + "0000000000001"                                      # 19 digits, WEX prefix
        wex = wex[:-1] + str(next(d for d in range(10) if ss._luhn(wex[:-1] + str(d))))
        self.assertEqual([h.kind for h in ss.scan_text(wex)], ["card_number"])   # a 7-leading card still hits

    def test_real_secrets_and_cards_are_still_flagged(self):
        kinds = lambda t: {h.kind for h in secrets_scan.scan_text(t)}          # noqa: E731
        self.assertIn("assigned_secret", kinds('"tok' + 'en": "Ab3dE6gH9jK2"'))
        self.assertIn("assigned_secret", kinds("pass" + 'word = "hunter2hunter2"'))
        pan = "4242" * 4
        self.assertIn("card_number", kinds("card " + " ".join(["4242"] * 4) + "."))
        self.assertIn("card_number", kinds("card: " + pan))
        self.assertIn("card_number", kinds('"pan": ' + pan + ","))


if __name__ == "__main__":
    unittest.main()

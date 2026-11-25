"""Acceptance-core regressions. Evidence and mutations stay in throwaway roots."""
import importlib.util
import json
import os
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from _lib.hashing import sha256_file, sha256_json
from _lib.tests.helpers import REAL_ROOT
from judge import core
from verify import astra, capmeasure, checklib, ctx as ctxmod, daylib, findings, runner, vrubric


def load_file(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class EvidenceCase(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="verify-core-test-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve() / "engine"
        self.root.mkdir()
        self.shared = ctxmod.Shared(self.root, "core-test")
        self.addCleanup(self.shared.close)
        self.ctx = ctxmod.Ctx(self.shared, "D1")

    def put(self, rel, text):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
        return p


class EvidenceHashTests(EvidenceCase):
    def test_same_size_rewrite_with_restored_mtime_invalidates_manifest(self):
        p = self.put("output/item.txt", "original")
        before = p.stat()
        self.put("output/manifest.json", json.dumps({"outputs": [{"path": "item.txt", "sha256": sha256_file(p)}]}))
        self.assertTrue(checklib.manifest_part(self.ctx, "output")[1])
        p.write_text("modified")
        os.utime(p, ns=(before.st_atime_ns, before.st_mtime_ns))
        self.assertEqual((p.stat().st_size, p.stat().st_mtime_ns), (before.st_size, before.st_mtime_ns))
        self.assertFalse(checklib.manifest_part(self.ctx, "output")[1])
        other = ctxmod.Ctx(self.shared, "D2")
        self.assertEqual(other.sha(p), sha256_file(p))
        self.assertEqual(self.ctx.inputs["output/item.txt"], sha256_file(p))


class SelectedDayTests(EvidenceCase):
    def setUp(self):
        super().setUp()
        self.shared.acceptance = "acceptance-02"
        self.ctx = ctxmod.Ctx(self.shared, "D1")
        for v in ("v1", "v2"):
            p = self.put(f"07-outputs/acceptance-01/day01/{v}/final-9x16.mp4", "old video")
            qc = {"sha256": sha256_file(p), "checks": [{"id": i, "rubric": "D1", "level": "required", "pass": True}
                                                       for i in daylib.REQUIRED_QC["D1"]]}
            self.put(f"07-outputs/acceptance-01/day01/{v}/qc.json", json.dumps(qc))

    def test_missing_selected_packs_do_not_borrow_another_run(self):
        self.assertEqual(daylib.versions(self.ctx), [])
        self.assertEqual(daylib.qc_for(self.ctx, "v1"), {})
        self.assertFalse(daylib.qc_part(self.ctx, "v1", "D1")[1])
        self.assertFalse(self.ctx.path(daylib.rel("v1", "final-9x16.mp4")).exists())

    def test_legacy_check_paths_and_helpers_inspect_selected_bytes(self):
        selected = self.ctx.O / "day01"
        shutil.copytree(self.root / "07-outputs/acceptance-01/day01", selected)
        self.assertEqual(daylib.versions(self.ctx), ["v1", "v2"])
        self.assertTrue(daylib.qc_part(self.ctx, "v1", "D1")[1])
        final = selected / "v1/final-9x16.mp4"
        self.assertEqual(self.ctx.path(daylib.rel("v1", "final-9x16.mp4")), final)
        self.assertEqual(self.ctx.path(daylib.DAY), selected)
        final.write_text("corrupt selected bytes")
        self.assertFalse(daylib.qc_part(self.ctx, "v1", "D1")[1])
        self.assertTrue(all("acceptance-02" in p for p in self.ctx.inputs))


class FindingIdentityTests(EvidenceCase):
    def compile(self, bullets, fixes, rerun=False):
        source = findings.RERUNS["P11"] if rerun else "08-audit/reviews/P98-sol.md"
        pk = "P11" if rerun else "P98"
        self.put(source, "header\ncodex\n" + bullets + "\ntokens used\n1\n")
        self.put(f"08-audit/reviews/{pk}{'R' if rerun else ''}-fixes.md", fixes)
        with mock.patch.object(findings, "PACKAGES", [pk]), mock.patch.object(findings, "TRACKED", {}):
            return findings.summary(findings.compile_findings(self.root))

    def test_unrelated_fixed_disposition_cannot_replace_reviewer_block(self):
        result = self.compile("- BLOCK [a.py:10](a): evidence is unauthenticated",
                              "| B1 | b.py:20 unrelated issue | FIXED | tested the unrelated fix |\n")
        self.assertTrue(result["open_block"])

    def test_actual_finding_matches_even_with_global_numbering(self):
        result = self.compile("- WARN [a.py:1](a): warning\n- BLOCK [b.py:2](b): broken lock",
                              "| W1 | a.py:1 warning | FIXED | tested |\n| B2 | b.py:2 broken lock | FIXED | tested |\n")
        self.assertEqual(result["open_block"], [])

    def test_dispositions_cannot_both_cover_one_finding(self):
        result = self.compile("- BLOCK [a.py:1](a): first\n- BLOCK [b.py:2](b): second",
                              "| B1 | a.py:1 first | FIXED | tested |\n| B2 | a.py:1 first | FIXED | tested again |\n")
        self.assertTrue(result["open_block"])

    def test_unrelated_rerun_disposition_cannot_close_a_block(self):
        result = self.compile("- BLOCK [a.py:1](a): broken lock",
                              "| B1 | b.py:2 unrelated | FIXED | tested |\n", rerun=True)
        self.assertIn("P11R-B1", result["open_block"])

    def test_unrelated_disposition_cannot_overwrite_the_unaccounted_id(self):
        result = self.compile("- BLOCK [a.py:1](a): broken lock",
                              "| # | Finding | Verdict | Fix |\n| B-unaccounted-1 | b.py:2 unrelated | FIXED | tested |\n")
        self.assertIn("P98-B-unaccounted-1", result["open_block"])


helpers = load_file("verifier_judge_helpers", REAL_ROOT / "03-pipelines/judge/tests/judge_helpers.py")


class PanelAuthenticationTests(helpers.PackCase):
    def setUp(self):
        super().setUp()
        self.lock_all()
        core.open_key(self.pack)
        shared = ctxmod.Shared(self.root, "panel-test")
        self.addCleanup(shared.close)
        self.ctx = ctxmod.Ctx(shared, "I2")

    def evaluate(self):
        return checklib._evaluate_pack(self.ctx, core, self.pack.parent)

    def rewrite_ledger(self, rows):
        prev = core.GENESIS
        for i, row in enumerate(rows):
            row.update(seq=i, prev=prev)
            row["hash"] = core._entry_hash(row)
            prev = row["hash"]
        (self.pack / "ledger.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))

    def test_authentic_opened_pack_passes_without_writes(self):
        before = core.tree_files(self.pack)
        self.assertTrue(self.evaluate()["passed"])
        self.assertEqual(core.tree_files(self.pack), before)

    def test_opened_key_and_rehashed_ledger_cannot_replace_a_sealed_key(self):
        (self.pack / "sealed/key.enc.json").unlink()
        result = self.evaluate()
        self.assertFalse(result["passed"])
        self.assertTrue(result["why"])

    def test_rehashed_locks_without_authentication_fail(self):
        rows = core.ledger_read(self.pack)
        for row in rows:
            if row["event"] == "lock":
                row["data"].pop("mac", None)
        self.rewrite_ledger(rows)
        self.assertTrue(core.ledger_verify(rows)[0])
        self.assertFalse(self.evaluate()["passed"])

    def test_rewritten_ballot_and_rehashed_lock_fail_with_old_mac(self):
        rows = core.ledger_read(self.pack)
        bp = self.pack / "ballots/j1.json"
        ballot = json.loads(bp.read_text())
        label = next(l for l, r in self.key()["labels"]["j1"].items() if r == "candidate")
        ballot["items"][label]["scores"][core.DIMENSIONS[0]] = 4
        bp.write_text(json.dumps(ballot))
        for row in rows:
            if row["event"] == "lock" and row["data"]["judge"] == "j1":
                row["data"]["ballot_sha256"] = sha256_json(ballot)
        self.rewrite_ledger(rows)
        self.assertFalse(self.evaluate()["passed"])


class ReadOnlyTests(EvidenceCase):
    def test_full_read_only_run_never_starts_the_product_producer(self):
        self.put("01-plan/RUBRIC.md", (REAL_ROOT / "01-plan/RUBRIC.md").read_text())
        commands = []

        def run(cx, argv, *_a):
            commands.append(argv)
            # Model the producer's actual QC side effect, without invoking any real tools.
            if "product" in argv and "check" in argv:
                self.put("assets/product-work/qc/measurement.txt", "producer wrote here")
            return ctxmod.Cmd(argv, 0, "", 0)

        before = {p.relative_to(self.root).as_posix(): p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        with mock.patch.object(ctxmod.Ctx, "_run", run):
            runner.run_all(self.root, write=False, offline=True, rebuild_db=False, index=False, say=lambda _: None)
        after = {p.relative_to(self.root).as_posix(): p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        self.assertEqual(after, before)
        self.assertFalse(any("product" in argv and "check" in argv for argv in commands))

    def test_caption_measurement_scratch_is_temporary_and_removed_on_failure(self):
        self.put("captions.vtt", "WEBVTT\n\n00:00.000 --> 00:01.000\nA caption\n")
        paths = []

        def decode(argv, **_kw):
            paths.append(Path(argv[-1]))
            return ctxmod.Cmd(argv, 1, "decode failed", 0)

        self.ctx.sh = decode
        result = capmeasure.measure(self.ctx, "v1", "film.mp4", "captions.vtt")
        self.assertFalse(result["ok"])
        self.assertEqual(len(paths), 1)
        self.assertFalse(paths[0].is_relative_to(self.root))
        self.assertFalse(paths[0].parent.exists())


class AstraLaunchTests(EvidenceCase):
    def test_launcher_retains_an_i4_snapshot_and_uses_the_supported_reader(self):
        i4 = load_file("verifier_launch_i4", REAL_ROOT / "08-audit/checks/I4.py")
        rubric = self.put("01-plan/RUBRIC.md", (REAL_ROOT / "01-plan/RUBRIC.md").read_text())
        self.put("01-plan/SPEC.md", "spec evidence\n")
        self.put("data/evidence.jsonl", '{"proof":true}\n')
        self.put("07-outputs/acceptance-01/item.txt", "output evidence\n")
        for rel in ("08-audit/acceptance-01/checks/A1.json", "08-audit/verify/old/score.json",
                    "07-outputs/acceptance-01/scorecard.md", "data/__pycache__/cached.pyc"):
            self.put(rel, "forbidden generated answer")
        rows = vrubric.load(self.root)
        launched = {}

        def launch(argv, **kw):
            launched.update(argv=argv, **kw)
            return mock.Mock()

        with mock.patch.object(astra.subprocess, "Popen", side_effect=launch):
            astra.run_section(self.root, "foundation", ["A1"], rows)
        snapshot = Path(launched["cwd"]).resolve()
        if snapshot != self.root and not snapshot.is_relative_to(self.root):
            self.addCleanup(shutil.rmtree, snapshot, True)
        base, files = i4._snapshot(self.root, snapshot)
        self.assertEqual(launched["argv"][launched["argv"].index("-C") + 1], str(base))
        self.assertIn("--skip-git-repo-check", launched["argv"])   # the authenticated snapshot cannot contain .git
        self.assertIn("--ignore-user-config", launched["argv"])
        self.assertEqual(launched["argv"][-1], astra.PROMPT.format(rows=astra._rows_text(rows, ["A1"])))
        self.assertEqual(files["01-plan/RUBRIC.md"], sha256_file(rubric))
        self.assertIn("07-outputs/acceptance-01/item.txt", files)
        self.assertFalse(any("scorecard.md" in p or "checks/" in p or "__pycache__" in p for p in files))
        receipt = astra._read_receipt(self.root, "foundation")
        self.assertEqual(receipt["snapshot"], str(snapshot))
        prompt = launched["argv"][-1]
        self.assertIn("/bin/sh", prompt)
        self.assertIn('"login": false', prompt)
        self.assertIn("/bin/cat -- 01-plan/RUBRIC.md", prompt)
        args = {"cmd": "/bin/cat -- 01-plan/RUBRIC.md", "shell": "/bin/sh", "login": False, "workdir": str(base)}
        pl = {"type": "function_call", "name": "exec_command", "arguments": json.dumps(args)}
        self.assertEqual(i4._read_call(pl, base, files), ["01-plan/RUBRIC.md"])
        self.assertEqual(i4._inspection(pl, base, ["01-plan/RUBRIC.md"])[0], rubric.read_text())

        # Authenticate the launcher-selected cwd, canonical prompt, completed rubric/supporting reads,
        # and final answer together through the real I4 validators, without making a model call.
        sid = "00000000-0000-0000-0000-000000000014"
        answer = json.dumps({"rows": [{"id": "A1", "status": "fail", "reason": "Fixture evidence lacks the required proof.",
                                        "evidence": ["01-plan/SPEC.md", "data/evidence.jsonl"]}]})
        records = [{"type": "session_meta", "payload": {"id": sid, "cwd": str(base)}},
                   {"type": "turn_context", "payload": {"model": astra.MODEL, "sandbox_policy": {"type": "read-only"}}},
                   {"type": "response_item", "payload": {"type": "message", "role": "user",
                    "content": [{"type": "input_text", "text": prompt}]}}]
        for n, rel in enumerate(("01-plan/RUBRIC.md", "01-plan/SPEC.md", "data/evidence.jsonl")):
            args = {"cmd": f"/bin/cat -- {rel}", "shell": "/bin/sh", "login": False, "workdir": str(base)}
            records += [{"type": "response_item", "payload": {"type": "function_call", "name": "exec_command",
                         "call_id": str(n), "arguments": json.dumps(args)}},
                        {"type": "response_item", "payload": {"type": "function_call_output", "call_id": str(n),
                         "output": json.dumps({"exit_code": 0, "output": (base / rel).read_text()})}}]
        records.append({"type": "event_msg", "payload": {"type": "task_complete", "last_agent_message": answer}})
        store = self.root.parent / "sessions"
        rollout = store / "2026/11/20" / f"rollout-test-{sid}.jsonl"
        rollout.parent.mkdir(parents=True)
        rollout.write_text("".join(json.dumps(r) + "\n" for r in records))
        text = f"session id: {sid}\n\ncodex\n{answer}\ntokens used\n1\n"
        with mock.patch.object(i4.codegate, "_sessions_dir", return_value=store):
            self.assertTrue(i4.codegate._authenticate_session(text, self.root, model_expected=astra.MODEL)[0])
            self.assertEqual(i4._prompt_problems(self.root, text, ["A1"]), [])
            self.assertEqual(i4._session_problems(self.root, text), [])

    def test_snapshot_copies_regular_bytes_and_rejects_linked_output_evidence(self):
        self.put("01-plan/RUBRIC.md", "rubric\n")
        source = self.put("07-outputs/acceptance-01/item.txt", "output\n")
        link = source.with_name("linked.txt")
        link.symlink_to(source)
        with self.assertRaisesRegex(ValueError, "linked"):
            astra.evidence_snapshot(self.root)

"""engine verify: rubric parse, score arithmetic, the CODE gate (a changed check scores 0), the review index, human records
(forged replies are refused), the findings parse and the Astra comparison and staleness."""
from __future__ import annotations

import json
import os
import re
import shlex
import shutil
import tempfile
import importlib.util
import unittest
import uuid
from pathlib import Path
from unittest import mock

from _lib.hashing import sha256_bytes, sha256_file, sha256_json
from _lib.tests.helpers import REAL_ROOT
from verify import astra, capmeasure, checklib, codegate, daylib, decisions, findings, index, runner, vrubric
from verify import ctx as ctxmod

HEAD = "OpenAI Codex v0\n--------\nmodel: gpt-6.1-sol\nsandbox: read-only\n--------\nuser\nthe prompt\n"


def decision_card(root, thread="100.1", name=decisions.ACCEPT):
    """The logged card and its Slack parent, as returned by the real thread reader."""
    text = decisions.card_text(root, name=name)
    return ({"kind": "card", "channel": decisions.CHANNEL, "ts": thread, "text_sha256": sha256_bytes(text.encode())},
            {"ts": thread, "bot_id": "BFIXTURE", "text": text})


def mkrow(i, w=1, kind="row"):
    return vrubric.Row(i, w, kind, i[0], "CMD", "A/x", "t")


def rec(passed=True, points=0, **kw):
    d = {"passed": passed, "points": points, "status": "pass" if passed else "fail", "blocker": None}
    d.update(kw)
    return d


class Tmp(unittest.TestCase):
    def setUp(self):
        self._t = tempfile.TemporaryDirectory(prefix="verify-test-")
        self.addCleanup(self._t.cleanup)
        self.root = Path(self._t.name).resolve()
        self.store = self.root.parent / (self.root.name + "-codex-sessions")
        self.addCleanup(shutil.rmtree, self.store, True)
        patch = mock.patch.dict(os.environ, {"ZS_CODEX_SESSIONS": str(self.store)})
        patch.start()
        self.addCleanup(patch.stop)
        # The CLI's unittest argv varies by launcher; opt fixtures into the existing test-only store hook.
        patch = mock.patch.object(codegate, "_under_tests", return_value=True)
        patch.start()
        self.addCleanup(patch.stop)

    def session(self, out, model="gpt-6.1-sol", sandbox="read-only", complete=True, sid=None, *, prompt=None, reads=None):
        """A fake Codex session store entry for a Sol review whose final message is `out` (the text after the `codex` marker).
        Returns the transcript text a `codex exec` run would have printed."""
        sid = sid or str(uuid.uuid4())
        d = self.store / "2026" / "11" / "19"
        d.mkdir(parents=True, exist_ok=True)
        if reads is None:
            reads = sorted({p for p in re.findall(r"(?:03-pipelines/verify|01-plan|08-audit/checks)/[\w./-]+", out)
                            if (self.root / p).is_file()})
        prompt = prompt if prompt is not None else codegate.review_prompt(reads)
        rows = [{"type": "session_meta", "payload": {"id": sid, "cwd": str(self.root)}},
                {"type": "turn_context", "payload": {"model": model, "sandbox_policy": {"type": sandbox}}}]
        rows.append({"type": "response_item", "payload": {"type": "message", "role": "user",
                     "content": [{"type": "input_text", "text": prompt}]}})
        for i, rel in enumerate(reads):
            rows += [{"type": "response_item", "payload": {"type": "function_call", "name": "exec_command", "call_id": str(i),
                      "arguments": json.dumps({"cmd": "/bin/cat -- " + shlex.quote(rel), "workdir": str(self.root), "shell": "/bin/sh", "login": False})}},
                     {"type": "response_item", "payload": {"type": "function_call_output", "call_id": str(i),
                      "output": json.dumps({"exit_code": 0, "output": (self.root / rel).read_text()})}}]
        if complete:
            rows.append({"type": "event_msg", "payload": {"type": "task_complete", "last_agent_message": out}})
        (d / f"rollout-2026-11-19T00-00-00-{sid}.jsonl").write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")
        head = HEAD.replace("sandbox: read-only\n", f"sandbox: {sandbox}\n").replace("gpt-6.1-sol", model) + f"session id: {sid}\n"
        return head + "codex\n" + out

    def put(self, rel, text):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
        return p


class RubricTests(unittest.TestCase):
    def test_real_rubric_is_100_points_and_nine_gates(self):
        rows = vrubric.load(REAL_ROOT)
        self.assertEqual(sum(r.weight for r in rows if r.kind == "row"), 100)
        self.assertEqual([r.id for r in rows if r.kind == "gate"], [f"HG{n}" for n in range(1, 10)])
        self.assertEqual(vrubric.by_id(rows)["I4"].weight, 2)

    def test_a_dropped_row_is_refused(self):
        t = (REAL_ROOT / "01-plan" / "RUBRIC.md").read_text(encoding="utf-8")
        lines = [ln for ln in t.splitlines() if not ln.startswith("| H1 |")]
        d = Path(tempfile.mkdtemp(prefix="rub-"))
        self.addCleanup(shutil.rmtree, d, True)
        (d / "01-plan").mkdir()
        (d / "01-plan" / "RUBRIC.md").write_text("\n".join(lines), encoding="utf-8")
        with self.assertRaises(vrubric.RubricError):
            vrubric.load(d)

    def test_a_missing_gate_is_refused(self):
        t = (REAL_ROOT / "01-plan" / "RUBRIC.md").read_text(encoding="utf-8")
        lines = [ln for ln in t.splitlines() if not ln.startswith("| HG9 |")]
        d = Path(tempfile.mkdtemp(prefix="rub-"))
        self.addCleanup(shutil.rmtree, d, True)
        (d / "01-plan").mkdir()
        (d / "01-plan" / "RUBRIC.md").write_text("\n".join(lines), encoding="utf-8")
        with self.assertRaises(vrubric.RubricError):
            vrubric.load(d)

    def test_moving_points_between_rows_is_refused(self):
        t = (REAL_ROOT / "01-plan" / "RUBRIC.md").read_text(encoding="utf-8")
        lines = [ln for ln in t.splitlines() if not ln.startswith("| B3 |")]                  # drop B3 (3 points)
        lines = [ln.replace("| A1 | 2 |", "| A1 | 5 |", 1) if ln.startswith("| A1 |") else ln for ln in lines]   # A1 2 -> 5
        d = Path(tempfile.mkdtemp(prefix="rub-"))
        self.addCleanup(shutil.rmtree, d, True)
        (d / "01-plan").mkdir()
        (d / "01-plan" / "RUBRIC.md").write_text("\n".join(lines), encoding="utf-8")
        with self.assertRaises(vrubric.RubricError):
            vrubric.load(d)


class ScoreTests(unittest.TestCase):
    def setUp(self):
        self.rows = [mkrow(f"A{n}", 49) for n in (1, 2)] + [mkrow("B1", 2)] + [mkrow(f"HG{n}", 0, "gate") for n in (1, 2)]
        self.ok = {r.id: rec(True, r.weight) for r in self.rows}
        self.nofind = {"open_block": []}

    def test_all_green_passes(self):
        s = runner.score(self.rows, self.ok, self.nofind)
        self.assertEqual((s["earned"], s["pass"], s["gates_green"]), (100, True, 2))

    def test_97_fails_even_with_gates_green(self):
        recs = dict(self.ok, B1=rec(False, 0), A1=rec(True, 48))
        s = runner.score(self.rows, recs, self.nofind)
        self.assertEqual(s["earned"], 97)
        self.assertFalse(s["pass"])

    def test_98_passes_at_the_mark(self):
        recs = dict(self.ok, B1=rec(False, 0))
        self.assertTrue(runner.score(self.rows, recs, self.nofind)["pass"])      # 98

    def test_a_red_gate_fails_a_perfect_score(self):
        recs = dict(self.ok, HG2=rec(False, 0))
        s = runner.score(self.rows, recs, self.nofind)
        self.assertEqual(s["earned"], 100)
        self.assertFalse(s["pass"])
        self.assertEqual(s["gates_green"], 1)

    def test_an_open_block_fails_a_perfect_score(self):
        self.assertFalse(runner.score(self.rows, self.ok, {"open_block": ["P11R-B1"]})["pass"])

    def test_a_row_that_did_not_run_is_not_a_pass(self):
        recs = {k: v for k, v in self.ok.items() if k != "B1"}
        self.assertFalse(runner.score(self.rows, recs, self.nofind)["pass"])

    def test_waiting_is_zero_and_listed(self):
        recs = dict(self.ok, B1=rec(False, 0, status="waiting"))
        s = runner.score(self.rows, recs, self.nofind)
        self.assertEqual(s["waiting_on_person"], ["B1"])
        self.assertEqual(s["earned"], 98)

    def test_an_astra_gap_over_two_fails_the_run_at_98(self):
        rows = self.rows[:2] + [mkrow("I4", 2)] + self.rows[3:]
        mand = [{"name": n + " (full text)", "ok": True, "detail": "d"} for n in runner.ASTRA_MANDATORY]
        gap = {"name": runner.ASTRA_GAP_PART + " over the same 98 points", "ok": False, "detail": "gap 20"}
        parts = [gap if p["name"].startswith(runner.ASTRA_GAP_PART) else p for p in mand]
        recs = dict({r.id: rec(True, r.weight) for r in rows}, I4=rec(False, 0, parts=parts))
        s = runner.score(rows, recs, self.nofind)
        self.assertEqual((s["earned"], s["pass"], s["astra_gap_ok"]), (98, False, False))
        planted = {"name": "planted: a code pass over an Astra fail is flagged", "ok": False, "detail": "x"}
        recs["I4"] = rec(False, 0, parts=mand + [planted])                    # I4 lost its 2 points on a planted part alone, gap held
        self.assertTrue(runner.score(rows, recs, self.nofind)["pass"])      # 98 passes
        recs["I4"] = rec(False, 0, parts=[p for p in mand if not p["name"].startswith("the scorecard is not stale")])
        s = runner.score(rows, recs, self.nofind)
        self.assertFalse(s["pass"])                                          # a missing mandatory part (staleness) fails the run
        recs["I4"] = rec(False, 0, parts=[dict(p, ok=False) if p["name"].startswith("the 8 Astra sections") else p for p in mand])
        self.assertFalse(runner.score(rows, recs, self.nofind)["pass"])      # so does a failed independence part

    def test_scorecard_has_one_row_per_id(self):
        doc = {"totals": runner.score(self.rows, self.ok, self.nofind), "run_id": "r", "finished_at": "t", "root": "/x", "rubric_sha256": "0" * 64}
        for r in self.rows:
            self.ok[r.id].update({"code_gate": {"ok": True, "reason": "", "check_sha256": "a" * 64}, "command": "c", "check_file": "f.py", "seconds": 0, "actor": "a",
                                  "checked_at": "t", "inputs": {}, "inputs_sha256": "0" * 64, "artefacts": [], "commands": [], "observed": "o"})
        md = runner.scorecard_md(doc, self.rows, self.ok)
        for r in self.rows:
            self.assertEqual(md.count(f"| {r.id} |"), 1)


class CodeGateTests(Tmp):
    """The planted test: a changed check with no Sol review record scores 0."""

    def review(self, rid="Z1", body="print(1)\n", verdict="clean", model="gpt-6.1-sol", sandbox="read-only", model_out=None, confirm=False):
        rel = f"08-audit/checks/{rid}.py"
        self.put(rel, body)
        sha = sha256_file(self.root / rel)
        out = model_out if model_out is not None else f"No findings. {codegate.token(rel, sha)}\nVERDICT: CLEAN\n"
        tdir = "08-audit/checks/reviews/transcripts"
        self.put(f"{tdir}/{rid}.md", self.session(out, model=model, sandbox=sandbox))
        self.put(f"{tdir}/{rid}.exit", "0\n")
        conf = None
        if confirm:
            conf = f"{tdir}/{rid}-confirm.md"
            self.put(conf, self.session(f"Final bytes reviewed {codegate.token(rel, sha)}\nVERDICT: CLEAN\n"))
            self.put(f"{tdir}/{rid}-confirm.exit", "0\n")
        codegate.write_record(self.root, rid, rel, transcript_rel=f"{tdir}/{rid}.md", verdict=verdict, confirm_transcript_rel=conf)
        return rel

    def test_a_reviewed_check_is_accepted(self):
        rel = self.review()
        self.assertTrue(codegate.check_record(self.root, "Z1", rel).ok)

    def test_no_record_scores_zero(self):
        rel = "08-audit/checks/Z2.py"
        self.put(rel, "x=1\n")
        v = codegate.check_record(self.root, "Z2", rel)
        self.assertFalse(v.ok)
        self.assertIn("no Sol review record", v.reason)

    def test_one_changed_byte_voids_the_record(self):
        rel = self.review()
        (self.root / rel).write_text("print(2)\n", encoding="utf-8")
        v = codegate.check_record(self.root, "Z1", rel)
        self.assertFalse(v.ok)
        self.assertIn("changed since its Sol review", v.reason)

    def test_token_only_in_the_prompt_does_not_count(self):
        rel = "08-audit/checks/Z3.py"
        self.put(rel, "x=3\n")
        sha = sha256_file(self.root / rel)
        # the prompt echo holds the token; the model's own output does not
        self.put("08-audit/checks/reviews/transcripts/Z3.md", self.session("looks fine\n").replace("the prompt", f"print {codegate.token(rel, sha)}"))
        codegate.write_record(self.root, "Z3", rel, transcript_rel="08-audit/checks/reviews/transcripts/Z3.md", verdict="clean")
        self.assertFalse(codegate.check_record(self.root, "Z3", rel).ok)

    def test_a_transcript_that_changed_voids_the_record(self):
        rel = self.review()
        t = self.root / "08-audit/checks/reviews/transcripts/Z1.md"
        t.write_text(t.read_text(encoding="utf-8") + "extra\n", encoding="utf-8")
        self.assertFalse(codegate.check_record(self.root, "Z1", rel).ok)

    def test_other_model_or_writable_sandbox_is_refused(self):
        rel = self.review(rid="Z4", model="gpt-6-luna")
        self.assertFalse(codegate.check_record(self.root, "Z4", rel).ok)
        rel = self.review(rid="Z5", sandbox="workspace-write")
        self.assertFalse(codegate.check_record(self.root, "Z5", rel).ok)

    def test_fixed_after_escalation_needs_closed_findings(self):
        rel = self.review(rid="Z6", verdict="fixed-after-escalation", model_out="- BLOCK [08-audit/checks/Z6.py:1]: x\n", confirm=True)
        tdir = "08-audit/checks/reviews/transcripts"
        v = codegate.check_record(self.root, "Z6", rel)
        self.assertFalse(v.ok)                                  # lists no findings
        self.put("08-audit/findings.jsonl", json.dumps({"id": "F1", "status": "open", "severity": "BLOCK"}) + "\n")
        codegate.write_record(self.root, "Z6", rel, transcript_rel=f"{tdir}/Z6.md", verdict="fixed-after-escalation", closed_findings=["F1"],
                              confirm_transcript_rel=f"{tdir}/Z6-confirm.md")
        self.assertFalse(codegate.check_record(self.root, "Z6", rel).ok)          # F1 still open
        self.put("08-audit/findings.jsonl", json.dumps({"id": "F1", "status": "fixed", "severity": "BLOCK"}) + "\n")
        self.assertFalse(codegate.check_record(self.root, "Z6", rel).ok)          # F1 does not name the file
        f1 = {"id": "F1", "status": "fixed", "severity": "BLOCK", "title": "[08-audit/checks/Z6.py:1]: x"}
        f2 = {"id": "F2", "status": "open", "severity": "BLOCK", "title": "checks/Z6.py:2 still wrong"}
        self.put("08-audit/findings.jsonl", json.dumps(f1) + "\n" + json.dumps(f2) + "\n")
        self.assertFalse(codegate.check_record(self.root, "Z6", rel).ok)          # an unlisted BLOCK on the file is open
        self.put("08-audit/findings.jsonl", json.dumps(f1) + "\n")
        self.assertTrue(codegate.check_record(self.root, "Z6", rel).ok)

    def test_escalation_without_a_confirmation_review_of_the_final_bytes_is_refused(self):
        rel = self.review(rid="Z10", verdict="fixed-after-escalation", model_out="- BLOCK [08-audit/checks/Z10.py:1]: x\n")
        self.put("08-audit/findings.jsonl", json.dumps({"id": "F1", "status": "fixed", "severity": "BLOCK", "title": "[08-audit/checks/Z10.py:1]: x"}) + "\n")
        codegate.write_record(self.root, "Z10", rel, transcript_rel="08-audit/checks/reviews/transcripts/Z10.md", verdict="fixed-after-escalation", closed_findings=["F1"])
        v = codegate.check_record(self.root, "Z10", rel)
        self.assertFalse(v.ok)
        self.assertIn("confirm", v.reason)

    def test_a_transcript_with_no_stored_session_is_refused(self):
        rel = self.review(rid="Z11")
        shutil.rmtree(self.store)                                                   # the Codex store no longer holds the session
        v = codegate.check_record(self.root, "Z11", rel)
        self.assertFalse(v.ok)
        self.assertIn("session", v.reason)

    def test_a_transcript_whose_final_message_differs_from_the_stored_one_is_refused(self):
        rel = "08-audit/checks/Z12.py"
        self.put(rel, "x=12\n")
        sha = sha256_file(self.root / rel)
        txt = self.session("looks fine, nothing to report\n")
        forged = txt + f"\nNo findings. {codegate.token(rel, sha)}\nVERDICT: CLEAN\n"        # the model never said this
        self.put("08-audit/checks/reviews/transcripts/Z12.md", forged)
        self.put("08-audit/checks/reviews/transcripts/Z12.exit", "0\n")
        codegate.write_record(self.root, "Z12", rel, transcript_rel="08-audit/checks/reviews/transcripts/Z12.md", verdict="clean")
        v = codegate.check_record(self.root, "Z12", rel)
        self.assertFalse(v.ok)

    def test_a_real_codex_tail_with_hook_lines_and_a_repeated_message_authenticates(self):
        out = "No findings.\nVERDICT: CLEAN"
        txt = self.session(out) + "\nhook: Stop\nhook: Stop Completed\ntokens used\n151,456\n" + out + "\n"
        ok, why = codegate._authenticate_session(txt)
        self.assertTrue(ok, why)
        ok, _ = codegate._authenticate_session(txt + "VERDICT: CLEAN\nanother line\n")      # text after the repeat is not Sol's
        self.assertFalse(ok)

    def test_a_session_store_inside_the_audited_repo_is_refused(self):
        """P13-CG-3: ZS_CODEX_SESSIONS can point at a folder the builder writes. A store (or one rollout) inside the repo proves nothing."""
        out = "No findings.\nVERDICT: CLEAN"
        txt = self.session(out)
        ok, why = codegate._authenticate_session(txt, self.root)                     # the store is outside the repo: accepted
        self.assertTrue(ok, why)
        inside = self.root / "forged-sessions"
        shutil.copytree(self.store, inside)
        with mock.patch.dict(os.environ, {"ZS_CODEX_SESSIONS": str(inside)}):
            ok, why = codegate._authenticate_session(txt, self.root)
        self.assertFalse(ok)
        self.assertIn("inside the audited repo", why)

    def test_a_rollout_that_links_out_of_the_store_into_the_repo_is_refused(self):
        out = "No findings.\nVERDICT: CLEAN"
        txt = self.session(out)
        rollout = next(self.store.glob("*/*/*/rollout-*.jsonl"))
        forged = self.put("08-audit/forged-rollout.jsonl", rollout.read_text(encoding="utf-8"))
        rollout.unlink()
        rollout.symlink_to(forged)
        ok, why = codegate._authenticate_session(txt, self.root)
        self.assertFalse(ok)
        self.assertIn("inside the audited repo", why)

    def test_a_stored_session_that_never_completed_is_refused(self):
        rel = "08-audit/checks/Z13.py"
        self.put(rel, "x=13\n")
        sha = sha256_file(self.root / rel)
        self.put("08-audit/checks/reviews/transcripts/Z13.md", self.session(f"ok {codegate.token(rel, sha)}\nVERDICT: CLEAN\n", complete=False))
        self.put("08-audit/checks/reviews/transcripts/Z13.exit", "0\n")
        codegate.write_record(self.root, "Z13", rel, transcript_rel="08-audit/checks/reviews/transcripts/Z13.md", verdict="clean")
        self.assertFalse(codegate.check_record(self.root, "Z13", rel).ok)

    def test_run_check_scores_zero_for_a_changed_check_and_full_points_when_reviewed(self):
        rel = self.review(rid="Z7", body="def run(ctx):\n    return ctx.passed('fine')\n")
        self.put("03-pipelines/verify/core.py", "x = 1\n")
        self.put("01-plan/RUBRIC.md", "# r\n")
        tr = "08-audit/checks/reviews/transcripts/core.md"
        files = {k: sha256_file(self.root / k) for k in codegate.core_members(self.root)}
        self.put(tr, self.session("\n".join(codegate.token(k, v) for k, v in files.items()) + "\nVERDICT: CLEAN\n"))
        self.put(tr.replace(".md", ".exit"), "0\n")
        codegate.write_core_record(self.root, transcript_rel=tr, verdict="clean")
        core = codegate.check_core(self.root)
        self.assertTrue(core.ok, core.reason)
        sh = ctxmod.Shared(self.root, "t1")
        try:
            row = mkrow("Z7", 5)
            r1 = runner.run_check(sh, row, core_ok=core.ok, core_reason=core.reason, started="0")
            self.assertEqual((r1["passed"], r1["points"]), (True, 5))
            (self.root / rel).write_text("def run(ctx):\n    return ctx.passed('changed')\n", encoding="utf-8")
            r2 = runner.run_check(sh, row, core_ok=core.ok, core_reason=core.reason, started="0")
            self.assertEqual((r2["passed"], r2["points"]), (False, 0))
            self.assertTrue(r2["would_pass_without_code_gate"])
            self.assertIn("CODE gate", r2["blocker"])
        finally:
            sh.close()

    def test_waiting_on_a_person_beats_a_machine_pass(self):
        rel = self.review(rid="Z8", body="def run(ctx):\n    return {'passed': True, 'waiting_on_person': ['tick'], 'observed': 'x'}\n")
        sh = ctxmod.Shared(self.root, "t2")
        try:
            r = runner.run_check(sh, mkrow("Z8", 5), core_ok=True, core_reason="", started="0", write=False)
            self.assertEqual((r["passed"], r["status"], r["points"]), (False, "waiting", 0))
        finally:
            sh.close()

    def test_a_string_false_is_not_a_pass(self):
        self.review(rid="Z9", body="def run(ctx):\n    return {'passed': 'false', 'observed': 'x'}\n")
        sh = ctxmod.Shared(self.root, "t3")
        try:
            r = runner.run_check(sh, mkrow("Z9", 5), core_ok=True, core_reason="", started="0", write=False)
            self.assertEqual((r["passed"], r["status"], r["points"]), (False, "fail", 0))
        finally:
            sh.close()

    def test_a_human_row_needs_its_reverified_records_even_when_the_check_passes(self):
        self.review(rid="I3", body="def run(ctx):\n    return ctx.passed('fine')\n")
        sh = ctxmod.Shared(self.root, "t4")
        try:
            row = vrubric.Row("I3", 1, "row", "I", "HUMAN", "A/decisions.jsonl", "t")
            sh.dec = {"I3-video-devin": {"state": "recorded"}}
            r = runner.run_check(sh, row, core_ok=True, core_reason="", started="0", write=False)
            self.assertEqual((r["passed"], r["status"], r["points"]), (False, "waiting", 0))
            sh.dec = {i["id"]: {"state": "recorded"} for i in decisions.RECORDS if "I3" in i["rubric"]}
            r = runner.run_check(sh, row, core_ok=True, core_reason="", started="0", write=False)
            self.assertEqual((r["passed"], r["status"], r["points"]), (True, "pass", 1))
        finally:
            sh.close()

    def test_a_changed_core_file_voids_the_core_record(self):
        self.put("03-pipelines/verify/core.py", "x = 1\n")
        self.put("01-plan/RUBRIC.md", "# r\n")
        files = {k: sha256_file(self.root / k) for k in codegate.core_members(self.root)}
        tr = "08-audit/checks/reviews/transcripts/core.md"
        self.put(tr, self.session("\n".join(codegate.token(k, v) for k, v in files.items()) + "\nVERDICT: CLEAN\n"))
        self.put(tr.replace(".md", ".exit"), "0\n")
        codegate.write_core_record(self.root, transcript_rel=tr, verdict="clean")
        self.assertTrue(codegate.check_core(self.root).ok)
        (self.root / "01-plan/RUBRIC.md").write_text("# r edited\n", encoding="utf-8")
        self.assertFalse(codegate.check_core(self.root).ok)


class IndexTests(Tmp):
    def setUp(self):
        super().setUp()
        self.put("07-outputs/acceptance-01/day01/a.txt", "alpha\n")
        self.put("07-outputs/acceptance-01/product/b.json", "{}\n")

    def test_every_link_resolves_and_hashes(self):
        res = index.build(self.root, phase=1)
        self.assertTrue(res["ok"], res)
        self.assertEqual(res["links"], res["hash_ok"])
        self.assertGreaterEqual(res["links"], 2)
        self.assertEqual(res["external"], [])

    def test_a_changed_file_fails_the_check(self):
        index.build(self.root, phase=1)
        (self.root / "07-outputs/acceptance-01/day01/a.txt").write_text("alpha!\n", encoding="utf-8")
        self.assertFalse(index.check(self.root)["ok"])

    def test_a_deleted_file_fails_the_check(self):
        index.build(self.root, phase=1)
        (self.root / "07-outputs/acceptance-01/day01/a.txt").unlink()
        res = index.check(self.root)
        self.assertFalse(res["ok"])
        self.assertTrue(any("no such file" in b for b in res["bad"]))

    def test_a_new_unlisted_file_fails_the_check(self):
        index.build(self.root, phase=1)
        self.put("07-outputs/acceptance-01/day01/new.txt", "x\n")
        self.assertFalse(index.check(self.root)["ok"])

    def test_digest_moves_with_one_byte_and_not_with_order(self):
        e = [{"path": "a", "sha256": "0" * 64}, {"path": "b", "sha256": "1" * 64}]
        e2 = [{"path": "a", "sha256": "0" * 64}, {"path": "b", "sha256": "1" * 63 + "2"}]
        self.assertNotEqual(index.o_digest(e), index.o_digest(e2))
        self.assertEqual(index.o_digest(e), index.o_digest(list(reversed(e))))

    def test_the_index_files_are_not_part_of_the_digest(self):
        d1 = index.digest_of_outputs(self.root)
        index.build(self.root, phase=1)
        self.assertEqual(d1, index.digest_of_outputs(self.root))

    def test_evidence_links_resolve_by_relative_path(self):
        self.put("08-audit/findings.jsonl", "{}\n")
        self.put("08-audit/acceptance-01/scorecard.md", "# s\n")
        res = index.build(self.root, phase=2)
        self.assertTrue(res["ok"], res)
        man = json.loads((self.root / "07-outputs/acceptance-01/manifest.json").read_text(encoding="utf-8"))
        self.assertTrue(any(e["path"].startswith("../../08-audit") for e in man["evidence"]))


class DecisionTests(Tmp):
    CH, TH = "C0CGC45FS2E", "100.1"

    def setUp(self):
        super().setUp()
        self.put("05-brand/people.json", (REAL_ROOT / "05-brand" / "people.json").read_text(encoding="utf-8"))
        self.put("08-audit/findings.jsonl", "{}\n")
        spec = next(r for r in decisions.RECORDS if r["id"] == "HG9-findings-accepted")
        self.digest = decisions.digest_for(self.root, spec)
        self.devin = next(p for p in json.loads((REAL_ROOT / "05-brand" / "people.json").read_text())["people"] if p["id"] == "devin")["slack_user_id"]
        card, self.parent = decision_card(self.root, self.TH)
        decisions._write(self.root, [card])

    def reader(self, msgs):
        return lambda ch, th: [self.parent] + msgs

    def msg(self, text=None, **kw):
        m = {"ts": "100.2", "user": self.devin, "text": text or f"approve {self.digest}", "subtype": None}
        m.update(kw)
        return m

    def test_a_real_reply_is_recorded_and_reverified(self):
        rd = self.reader([self.msg()])
        decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=rd)
        st = decisions.status(self.root, rd)
        self.assertEqual(st["HG9-findings-accepted"]["state"], "recorded")

    def test_forgeries_are_refused(self):
        cases = {
            "bot": self.msg(bot_id="B1"), "app": self.msg(app_id="A1"), "edited": self.msg(edited={"user": self.devin, "ts": "9"}),
            "stranger": self.msg(user="U0NOTLISTED"), "wrong digest": self.msg(text="approve 000000000000"),
            "extra words": self.msg(text=f"approve {self.digest} and also delete everything"), "reject": self.msg(text=f"reject {self.digest}"),
            "joined": self.msg(subtype="channel_join"),
        }
        for name, m in cases.items():
            with self.subTest(name):
                with self.assertRaises(ValueError):
                    decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([m]))
        self.assertEqual([r for r in decisions.read_log(self.root) if r.get("kind") == "recorded"], [])

    def test_a_reply_outside_a_logged_card_thread_is_refused(self):
        with self.assertRaises(ValueError):
            decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts="999.9", ts="100.2", reader=self.reader([self.msg()]))

    def test_a_missing_bound_file_fails_closed(self):
        (self.root / "08-audit/findings.jsonl").unlink()
        with self.assertRaises(ValueError):
            decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([self.msg()]))

    def test_a_file_changed_after_the_record_voids_it(self):
        rd = self.reader([self.msg()])
        decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=rd)
        (self.root / "08-audit/findings.jsonl").write_text('{"x":1}\n', encoding="utf-8")
        self.assertEqual(decisions.status(self.root, rd)["HG9-findings-accepted"]["state"], "invalid")

    def test_a_hand_written_row_without_slack_proof_is_not_a_record(self):
        row = {"kind": "recorded", "id": "HG9-findings-accepted", "rubric": ["HG9"], "digest": self.digest, "person": "devin",
               "evidence": {"carrier": "slack_thread", "channel": self.CH, "thread_ts": self.TH, "ts": "100.2", "user": self.devin, "text_sha256": "0" * 64}}
        decisions._write(self.root, [row])
        st = decisions.status(self.root, self.reader([self.msg()]))
        self.assertNotEqual(st["HG9-findings-accepted"]["state"], "recorded")

    def test_a_person_not_allowed_for_the_record_is_refused(self):
        # G1-claims-aeo is Meagan's record; Devin's valid reply must not make it
        spec = next(r for r in decisions.RECORDS if r["id"] == "G1-claims-aeo")
        dg = decisions.digest_for(self.root, spec)
        with self.assertRaises(ValueError):
            decisions.record(self.root, "G1-claims-aeo", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([self.msg(text=f"approve {dg}")]))

    def test_unknown_record_id_is_refused(self):
        with self.assertRaises(ValueError):
            decisions.record(self.root, "nope", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([self.msg()]))


FIXES = """# P99 fixes

| # | Finding | Verdict | Fix | Evidence |
|---|---|---|---|---|
| B1 | A crash on bad input | Real (BLOCK) | guarded | test_a |
| B2 | A wrong claim | False (BLOCK) | none | none |
| B3 | Needs a person | PARTIAL (BLOCK) | code done | row C1 |
| W1 | Escaped \\| pipe in cell | Real (WARN) | fixed | t |
"""


class FindingsTests(Tmp):
    def test_parse_fixes_reads_severity_and_status(self):
        rows = {r["id"]: r for r in findings.parse_fixes(FIXES, "P99")}
        self.assertEqual(rows["P99-B1"]["severity"], "BLOCK")
        self.assertEqual(rows["P99-B1"]["status"], "fixed")
        self.assertEqual(rows["P99-B2"]["status"], "false")
        self.assertEqual(rows["P99-B3"]["status"], "partial")
        self.assertEqual(rows["P99-W1"]["severity"], "WARN")
        self.assertIn("|", rows["P99-W1"]["title"])

    def test_open_and_partial_blocks_are_the_ones_that_fail_the_gate(self):
        rows = [{"id": "a", "severity": "BLOCK", "status": "open"}, {"id": "b", "severity": "BLOCK", "status": "partial"},
                {"id": "c", "severity": "BLOCK", "status": "tracked"}, {"id": "d", "severity": "BLOCK", "status": "fixed"},
                {"id": "e", "severity": "WARN", "status": "open"}]
        s = findings.summary(rows)
        self.assertEqual(sorted(s["open_block"]), ["a", "b"])
        self.assertEqual(s["tracked_block"], ["c"])

    def test_a_later_row_supersedes_an_earlier_one(self):
        rows = [{"id": "a", "severity": "BLOCK", "status": "open"}, {"id": "a", "severity": "BLOCK", "status": "closed-after-escalation"}]
        self.assertEqual(findings.summary(rows)["open_block"], [])

    def test_review_row_needs_model_sandbox_exit_and_answer(self):
        self.put("08-audit/reviews/P50-sol.md", HEAD + "codex\n- WARN [a.py:1](x): thing\ntokens used\n")
        self.put("08-audit/reviews/P50-sol.exit", "0\n")
        self.assertTrue(findings.review_row(self.root, "P50")["complete"])
        self.put("08-audit/reviews/P51-sol.md", HEAD + "codex\n- WARN [a.py:1](x): thing\ntokens used\n")
        self.assertFalse(findings.review_row(self.root, "P51")["complete"])          # no exit file
        self.put("08-audit/reviews/P52-sol.md", HEAD.replace("gpt-6.1-sol", "gpt-6-luna") + "codex\ntokens used\n")
        self.put("08-audit/reviews/P52-sol.exit", "0\n")
        self.assertFalse(findings.review_row(self.root, "P52")["complete"])          # wrong model

    def test_rerun_bullets_become_open_findings(self):
        self.put(findings.RERUNS["P11"], HEAD + "codex\ntokens used\n12\n\n- BLOCK [a.py:1](x): bad\n- WARN [b.py:2](y): meh\n")
        rows = findings.parse_rerun(self.root, "P11")
        self.assertEqual([(r["id"], r["status"]) for r in rows], [("P11R-B1", "open"), ("P11R-W1", "open")])

    def test_unfinished_verdicts_never_read_as_fixed(self):
        for v, want in {"CONFIRMED, not fixed": "open", "REAL (partly)": "partial", "REAL, PERSON": "open", "REAL (false pass)": "fixed",
                        "Real, partly closed": "partial", "unresolved": "open", "False (by design)": "false", "Real": "fixed"}.items():
            self.assertEqual(findings._status(v), want, v)

    def test_final_answer_excludes_the_prompt_and_needs_text(self):
        self.put("08-audit/reviews/P53-sol.md", HEAD + "user\n- BLOCK echoed\ncodex\ntokens used\n9\n")
        self.put("08-audit/reviews/P53-sol.exit", "0\n")
        self.assertFalse(findings.review_row(self.root, "P53")["complete"])
        self.assertEqual(findings.sol_counts(self.root, "P53")["BLOCK"], 0)

    def test_a_headerless_table_and_a_verdict_with_no_fix(self):
        rows = {r["id"]: r for r in findings.parse_fixes("| B1 | score passes on an empty list | OPEN |\n"
                                                         "| B2 | watermark still in the file | CONFIRMED |\n"
                                                         "| W1 | thing | REAL | guarded and tested |\n", "P98")}
        self.assertEqual({k: v["status"] for k, v in rows.items()}, {"P98-B1": "open", "P98-B2": "open", "P98-W1": "fixed"})

    def test_a_usage_footer_alone_is_not_a_final_answer(self):
        self.put("08-audit/reviews/P54-sol.md", HEAD + "codex\ntokens used\n9\nDone.\n")
        self.put("08-audit/reviews/P54-sol.exit", "0\n")
        self.assertFalse(findings.review_row(self.root, "P54")["complete"])
        self.put("08-audit/reviews/P55-sol.md", HEAD + "codex\nNo findings.\ntokens used\n9\n")
        self.put("08-audit/reviews/P55-sol.exit", "0\n")
        self.assertTrue(findings.review_row(self.root, "P55")["complete"])

    def test_a_sol_block_with_no_fixes_row_is_open(self):
        self.put("08-audit/reviews/P02-sol.md", HEAD + "codex\n- BLOCK [a.py:1](x): bad\ntokens used\n9\n")
        s = findings.summary(findings.compile_findings(self.root))
        self.assertIn("P02-B-unaccounted-1", s["open_block"])

    def test_a_damaged_findings_line_fails_closed(self):
        self.put("08-audit/findings.jsonl", '{"id":"X","severity":"BLOCK","status":"open"\n')
        self.assertEqual(len(findings.summary(findings.read(self.root))["open_block"]), 1)

    def test_tracked_blocks_name_real_rubric_rows(self):
        ids = {r.id for r in vrubric.load(REAL_ROOT)}
        for k, v in findings.TRACKED.items():
            self.assertTrue(set(v) <= ids, k)


class ConfirmationTests(Tmp):
    """P13-find-source-binding: a review is bound to the file bytes it reviewed by a confirmation record."""

    def make(self, pk="P01", body="x = 1\n", final=None, bad_token=False):
        self.put("03-pipelines/a.py", body)
        files, tok = findings.manifest_for(self.root, ["03-pipelines/a.py"])
        out = final if final is not None else f"{'manifest@0000000000000000' if bad_token else tok}\nVERDICT: CLEAN\n"
        tr = f"08-audit/reviews/confirm/{pk}-confirm.md"
        self.put(tr, self.session(out, reads=sorted(files)))
        self.put(tr.replace(".md", ".exit"), "0\n")
        rec = {"schema": "review-confirm-v1", "package": pk, "verdict": "clean", "files": files,
               "manifest_sha256": sha256_json(files), "transcript": tr, "transcript_sha256": sha256_file(self.root / tr)}
        self.put(f"{findings.CONFIRM}/{pk}-confirm.json", json.dumps(rec))
        return files

    def test_a_record_that_names_the_manifest_token_binds_the_bytes(self):
        self.make()
        c = findings.confirmation(self.root, "P01")
        self.assertTrue(c["ok"], c["reason"])

    def test_a_missing_record_binds_nothing_and_is_not_an_error(self):
        c = findings.confirmation(self.root, "P01")
        self.assertEqual((c["present"], c["ok"]), (False, False))
        rows = findings.compile_findings(self.root)
        self.assertFalse([r for r in rows if str(r.get("id", "")).endswith("confirm-invalid")])

    def test_a_changed_reviewed_file_voids_the_record(self):
        self.make()
        (self.root / "03-pipelines/a.py").write_text("x = 2\n", encoding="utf-8")
        c = findings.confirmation(self.root, "P01")
        self.assertFalse(c["ok"])
        self.assertIn("changed after", c["reason"])
        ids = [r["id"] for r in findings.compile_findings(self.root) if r.get("status") == "open"]
        self.assertIn("P01-confirm-invalid", ids)

    def test_a_transcript_that_does_not_print_the_token_is_refused(self):
        self.make(bad_token=True)
        self.assertFalse(findings.confirmation(self.root, "P01")["ok"])

    def test_a_transcript_with_a_finding_is_refused(self):
        self.make(final="- BLOCK a.py:1: bad\nVERDICT: CLEAN\n")
        self.assertFalse(findings.confirmation(self.root, "P01")["ok"])

    def test_an_edited_manifest_is_refused(self):
        files = self.make()
        p = self.root / f"{findings.CONFIRM}/P01-confirm.json"
        rec = json.loads(p.read_text(encoding="utf-8"))
        rec["files"]["03-pipelines/a.py"] = "0" * 64
        p.write_text(json.dumps(rec), encoding="utf-8")
        self.assertFalse(findings.confirmation(self.root, "P01")["ok"])

    def test_a_path_outside_the_repo_is_refused(self):
        self.make()
        p = self.root / f"{findings.CONFIRM}/P01-confirm.json"
        rec = json.loads(p.read_text(encoding="utf-8"))
        rec["files"]["../x.py"] = "0" * 64
        p.write_text(json.dumps(rec), encoding="utf-8")
        self.assertIn("unsafe", findings.confirmation(self.root, "P01")["reason"])

    def test_source_binding_findings_close_only_when_every_package_is_bound(self):
        self.put("08-audit/findings.jsonl", json.dumps({"id": "P13-HGb-9.3", "package": "P13", "severity": "BLOCK", "status": "open", "title": "t"}) + "\n")
        self.put(findings.ROUND_FIXES["P13"], "## BLOCK\n\n| # | finding | verdict | fix |\n|---|---|---|---|\n| HGb-9.3 | t | REAL | closed by records |\n")
        rows = {r["id"]: r for r in findings.compile_findings(self.root)}
        self.assertEqual(rows["P13-HGb-9.3"]["status"], "open")           # no confirmation records: the close is refused

    def test_a_round_fix_row_updates_a_ledger_finding_by_id(self):
        self.put("08-audit/findings.jsonl", json.dumps({"id": "P13-X-1", "package": "P13", "severity": "BLOCK", "status": "open", "title": "t"}) + "\n")
        self.put(findings.ROUND_FIXES["P13"], "## BLOCK\n\n| # | finding | verdict | fix |\n|---|---|---|---|\n| X-1 | t | REAL | fixed in a.py, test passes |\n"
                                              "| X-2 | unknown id | REAL | ignored |\n")
        rows = {r["id"]: r for r in findings.compile_findings(self.root)}
        self.assertEqual((rows["P13-X-1"]["status"], rows["P13-X-1"]["severity"]), ("fixed", "BLOCK"))
        self.assertNotIn("P13-X-2", rows)


class AstraTests(Tmp):
    def test_parse_answer_and_independence(self):
        good = 'codex\n```json\n{"rows": [{"id": "A1", "status": "pass", "evidence": ["x"], "reason": "r"}]}\n```\n'
        self.assertIsNotNone(astra.parse_answer(astra.final_answer(good)))
        self.assertIsNone(astra.parse_answer("codex\nno json here\n"))
        tx = "head\nexec\n/bin/zsh -lc 'cat 08-audit/acceptance-01/score.json'\n succeeded\nexec\n/bin/zsh -lc 'ls 07-outputs'\n"
        self.assertEqual(len(astra.independence(tx)), 1)
        self.assertEqual(astra.independence("head\nexec\n/bin/zsh -lc 'ls 07-outputs'\n"), [])

    def test_the_run_log_may_grow_after_launch_but_its_first_lines_stay_bound(self):
        """A scheduled job appends to data/runs.jsonl while Astra reads. The evidence digest binds the first N lines (N kept at launch)."""
        self.put("data/runs.jsonl", '{"n": 1}\n{"n": 2}\n')
        n = astra.runs_line_count(self.root)
        before = astra.evidence_digest(self.root, n)
        self.put("data/runs.jsonl", '{"n": 1}\n{"n": 2}\n{"n": 3}\n')               # a later run appended a line
        self.assertEqual(astra.evidence_digest(self.root, n), before)
        self.assertNotEqual(astra.evidence_digest(self.root), before)                  # the unbound digest sees the new count
        self.put("data/runs.jsonl", '{"n": 1}\n{"n": 9}\n{"n": 3}\n')               # an earlier line was edited
        self.assertNotEqual(astra.evidence_digest(self.root, n), before)
        self.put("data/runs.jsonl", '{"n": 1}\n')                                      # the log is shorter than at launch
        self.assertNotEqual(astra.evidence_digest(self.root, n), before)

    def rows(self):
        return [mkrow("A1", 5), mkrow("A2", 5), mkrow("HG1", 0, "gate"), mkrow("I4", 2)]

    def test_a_code_pass_over_an_astra_fail_is_a_violation(self):
        res = {"A1": rec(True, 5), "A2": rec(False, 0, blocker="part x failed"), "HG1": rec(True, 0)}
        data = {"rows": {"A1": {"status": "fail", "reason": "no"}, "A2": {"status": "fail", "reason": "no"}, "HG1": {"status": "pass", "reason": "ok"}}}
        c = astra.compare(res, data, self.rows())
        self.assertEqual(c["violations"], ["A1: code passed, Astra said fail"])
        self.assertEqual((c["code"], c["astra"]), (5, 0))

    def test_matching_scores_have_no_differences_and_self_row_is_skipped(self):
        res = {"A1": rec(True, 5), "A2": rec(True, 5), "HG1": rec(True, 0)}
        data = {"rows": {"A1": {"status": "pass", "reason": "r"}, "A2": {"status": "pass", "reason": "r"}, "HG1": {"status": "pass", "reason": "r"}}}
        c = astra.compare(res, data, self.rows())
        self.assertEqual((c["code"], c["astra"], c["differences"], c["violations"], c["rows"]), (10, 10, [], [], 3))

    def test_a_difference_without_a_code_reason_is_unexplained(self):
        res = {"A1": rec(False, 0, blocker=None), "A2": rec(True, 5)}
        data = {"rows": {"A1": {"status": "pass", "reason": "r"}, "A2": {"status": "pass", "reason": "r"}}}
        c = astra.compare(res, data, self.rows()[:2])
        self.assertEqual(c["unexplained"], ["A1"])

    def test_a_waiting_row_is_explained_by_the_person(self):
        res = {"A1": rec(False, 0, status="waiting", waiting_on_person=True, waiting_for="Meagan")}
        data = {"rows": {"A1": {"status": "pass", "reason": "the file exists"}}}
        c = astra.compare(res, data, self.rows()[:1])
        self.assertEqual(c["unexplained"], [])
        self.assertIn("Meagan", c["differences"][0]["why_code"])

    def test_a_code_gate_zero_is_explained_by_the_gate(self):
        res = {"A1": rec(False, 0, would_pass_without_code_gate=True, code_gate={"ok": False, "reason": "no Sol review record for A1"}, blocker="CODE gate: x")}
        data = {"rows": {"A1": {"status": "pass", "reason": "r"}}}
        c = astra.compare(res, data, self.rows()[:1])
        self.assertIn("CODE gate", c["differences"][0]["why_code"])

    def test_read_returns_none_for_a_missing_scorecard(self):
        self.assertIsNone(astra.read(self.root))
        self.put(astra.OUT, "# x\n\n```json\n{\"schema\": \"astra-v1\"}\n```\n")
        self.assertEqual(astra.read(self.root)["schema"], "astra-v1")


class ClearTests(Tmp):
    def test_clear_outputs_deletes_only_verifier_outputs(self):
        for rel in ("08-audit/acceptance-01/score.json", "08-audit/acceptance-01/scorecard.md", "08-audit/acceptance-01/checks/A1.json",
                    "07-outputs/acceptance-01/review.html", "07-outputs/acceptance-01/manifest.json"):
            self.put(rel, "{}")
        keep = self.put("07-outputs/acceptance-01/day01/a.txt", "keep")
        keep2 = self.put("08-audit/acceptance-01/astra-scorecard.md", "keep")
        gone = runner.clear_outputs(self.root)
        self.assertEqual(len(gone), 5)
        self.assertTrue(keep.is_file() and keep2.is_file())


class RunNameTests(Tmp):
    def test_ctx_derives_a_and_o_from_the_run_name(self):
        sh = ctxmod.Shared(self.root, "r1", "other-run")
        try:
            c = ctxmod.Ctx(sh, "Z9")
            self.assertEqual(c.A, self.root / "08-audit" / "other-run")
            self.assertEqual(c.O, self.root / "07-outputs" / "other-run")
        finally:
            sh.close()
        sh = ctxmod.Shared(self.root, "r2")
        try:
            self.assertEqual(ctxmod.Ctx(sh, "Z9").A, self.root / "08-audit" / "acceptance-01")
        finally:
            sh.close()

    def test_a_bad_run_name_is_refused(self):
        for bad in ("../x", "A B", "", "x/y", "UP"):
            with self.assertRaises(ValueError, msg=bad):
                ctxmod.Shared(self.root, "r", bad)

    def test_clear_outputs_follows_the_run_name_and_keeps_the_pilot_record(self):
        self.put("08-audit/run-x/score.json", "{}")
        self.put("08-audit/run-x/checks/K1.json", "{}")
        rec = self.put("08-audit/run-x/openmausbot/receipts/a.txt", "receipt")
        other = self.put("08-audit/acceptance-01/score.json", "{}")
        gone = runner.clear_outputs(self.root, "run-x")
        self.assertEqual(sorted(gone), ["08-audit/run-x/checks/K1.json", "08-audit/run-x/score.json"])
        self.assertTrue(rec.is_file() and other.is_file())     # the pilot receipts survive a clear; another run is untouched

    def test_paths_follow_the_run_name(self):
        P = runner.paths(self.root, "run-y")
        self.assertEqual(P["score"], self.root / "08-audit" / "run-y" / "score.json")
        self.assertEqual(P["manifest"], self.root / "07-outputs" / "run-y" / "manifest.json")


def _np():
    import numpy as np
    return np


class HumanRowTests(Tmp):
    def ctx(self, dec=None):
        sh = ctxmod.Shared(self.root, "th")
        self.addCleanup(sh.close)
        sh.dec = dec or {}
        return ctxmod.Ctx(sh, "Z1")

    def test_a_bare_ledger_row_cannot_pass_a_human_row(self):
        r = checklib.human(self.ctx(), [("machine part", True, "ok")])
        self.assertEqual((r["passed"], bool(r.get("waiting_on_person"))), (False, True))

    def test_an_external_carrier_the_check_re_verified_clears_the_wait(self):
        r = checklib.human(self.ctx(), [("machine part", True, "ok")], external=True)
        self.assertTrue(r["passed"])

    def test_an_external_carrier_does_not_hide_a_pending_approval(self):
        r = checklib.human(self.ctx(), [("machine part", True, "ok")], external=True, pending_extra=["tick is not signed"])
        self.assertEqual((r["passed"], bool(r.get("waiting_on_person"))), (False, True))

    def test_a_failed_machine_part_fails_before_any_wait(self):
        r = checklib.human(self.ctx({"I3-x": {"state": "recorded"}}), [("machine part", False, "bad")], record_ids=["I3-x"], external=True)
        self.assertFalse(r["passed"])
        self.assertFalse(r.get("waiting_on_person"))


class HardeningTests(Tmp):
    def test_redact_argv_hides_the_value_after_a_credential_flag(self):
        out = ctxmod.redact_argv(["tool", "--password", "hunter2", "--name", "ok", "--api-key=abc123"])
        self.assertNotIn("hunter2", out)
        self.assertNotIn("abc123", " ".join(out))
        self.assertEqual(out[0], "tool")
        self.assertIn("ok", out)
        self.assertEqual(out[out.index("--password") + 1], "[redacted]")

    def test_the_approval_digest_binds_the_statement_and_the_approvers(self):
        self.put("a.txt", "x")
        rec = {"id": "R1", "rubric": ["I3"], "what": "approve the video", "who": ["devin", "alex"], "files": ["a.txt"]}
        base = decisions.digest_for(self.root, rec)
        self.assertEqual(base, decisions.digest_for(self.root, dict(rec, who=["alex", "devin"])))         # order does not matter
        self.assertNotEqual(base, decisions.digest_for(self.root, dict(rec, what="approve a different video")))
        self.assertNotEqual(base, decisions.digest_for(self.root, dict(rec, who=["devin"])))
        (self.root / "a.txt").write_text("y", encoding="utf-8")
        self.assertNotEqual(base, decisions.digest_for(self.root, rec))

    def test_a_second_run_on_the_same_root_is_refused(self):
        fh = runner._take_run_lock(self.root)
        try:
            with self.assertRaises(runner.RunLocked):
                runner._take_run_lock(self.root)
        finally:
            fh.close()
        runner._take_run_lock(self.root).close()                                 # released when the first run ends

    def test_a_duplicate_disposition_id_is_an_open_block_and_counts_are_by_distinct_id(self):
        self.put("08-audit/reviews/P98-sol.md", HEAD + "codex\n- BLOCK [a.py:1](x): one\n- BLOCK [b.py:2](y): two\ntokens used\n9\n")
        self.put("08-audit/reviews/P98-sol.exit", "0\n")
        self.put("08-audit/reviews/P98-fixes.md", "| B1 | one | REAL | fixed |\n| B1 | two | REAL | fixed |\n")
        with mock.patch.object(findings, "PACKAGES", ["P98"]), mock.patch.object(findings, "TRACKED", {}), mock.patch.object(findings, "RERUNS", {}):
            rows = findings.compile_findings(self.root)
        ids = {r["id"]: r for r in rows}
        self.assertEqual(ids["P98-duplicate-B1"]["status"], "open")
        self.assertTrue(any(r.get("severity") == "BLOCK" and r.get("status") == "open" and r["id"] != "P98-duplicate-B1" for r in rows))   # B2 has no row

    def test_a_clean_environment_pass_clears_the_command_cache(self):
        sh = ctxmod.Shared(self.root, "tc")
        self.addCleanup(sh.close)
        c = ctxmod.Ctx(sh, "Z2")
        self.assertFalse(c.nocache)
        c.nocache = True
        self.assertTrue(c.nocache)


class CapmeasureTests(unittest.TestCase):
    def frame(self, y0, y1, x0=200, x1=800):
        np = _np()
        L = np.zeros((1920, 1080))
        L[y0:y1, x0:x1] = 1.0
        return L

    def test_a_caption_block_inside_the_band_is_measured(self):
        st = capmeasure.box_stats(self.frame(1050, 1112))
        self.assertIsNotNone(st)
        self.assertGreaterEqual(st["height"], capmeasure.MIN_FONT_PX)
        self.assertGreaterEqual(st["contrast"], capmeasure.MIN_CONTRAST)
        self.assertTrue(capmeasure.BAND[2] <= st["box"][1] and st["box"][3] <= capmeasure.BAND[3] + 20)

    def test_a_small_font_is_measured_as_small(self):
        st = capmeasure.box_stats(self.frame(1050, 1080))
        self.assertLess(st["height"], capmeasure.MIN_FONT_PX)

    def test_ink_outside_the_band_is_not_a_caption(self):
        self.assertIsNone(capmeasure.box_stats(self.frame(1500, 1600)))

    def test_low_contrast_text_fails_the_contrast_bar(self):
        np = _np()
        L = np.full((1920, 1080), 0.15)
        L[1050:1112, 200:800] = 0.25
        st = capmeasure.box_stats(L)
        self.assertIsNotNone(st)
        self.assertLess(st["contrast"], capmeasure.MIN_CONTRAST)

    def test_cues_and_onsets(self):
        np = _np()
        cs = capmeasure.cues("WEBVTT\n\n00:00:00.980 --> 00:00:02.000\nhi\n\n00:00:00.500 --> 00:00:00.900\nlate\n")
        self.assertEqual(cs, [(0.98, 2.0), (0.5, 0.9)])
        db = np.full(400, -80.0)
        db[100:160] = -20.0
        offs = capmeasure.onset_offsets(cs, db)
        self.assertAlmostEqual(offs[0], -0.02, places=2)
        self.assertAlmostEqual(offs[1], -0.50, places=2)
        raw = (np.concatenate([np.zeros(1600), 8000 * np.ones(1600)]).astype("<i2")).tobytes()
        curve = capmeasure.loudness_curve(raw)
        self.assertEqual(len(curve), 20)
        self.assertGreater(curve[15], curve[2] + 40)


    def test_a_second_caption_line_below_the_band_is_ink_outside_the_band(self):
        """P13-daylib-qc: the scan stopped 20 px under the band, so a second line at y 1300-1360 was never seen."""
        np = _np()
        L = np.zeros((1920, 1080))
        L[1050:1112, 200:800] = 1.0                       # the caption, inside the band
        L[1300:1360, 200:800] = 1.0                       # a second line far below it
        st = capmeasure.box_stats(L)
        self.assertIsNotNone(st)
        self.assertGreater(st["box"][3], capmeasure.BAND[3] + capmeasure.BAND_TOL)

    def test_a_cue_with_no_hour_field_is_read(self):
        """P13-daylib-qc: WebVTT allows mm:ss.ttt; the parser read only hh:mm:ss.ttt and returned no cue."""
        vtt = "WEBVTT\n\n01:05.250 --> 01:07.000\nhello there\n\n1:00:01.000 --> 1:00:02.500\nlong\none\n"
        self.assertEqual(capmeasure.cues(vtt), [(65.25, 67.0), (3601.0, 3602.5)])
        self.assertEqual([t for _a, _b, t in capmeasure.cue_texts(vtt)], ["hello there", "long one"])


class _FakeCtx:
    """The one ctx method capmeasure._ocr uses: sh(argv) returning a Cmd-like result."""
    def __init__(self, out, ok=True):
        self.out, self.ok_ = out, ok

    def sh(self, argv, **kw):
        return ctxmod.Cmd(argv, 0 if self.ok_ else 1, self.out, 0.0)


class CapmeasureOcrTests(unittest.TestCase):
    def img(self):
        return _np().zeros((1920, 1080, 3), dtype="uint8")

    def test_the_caption_read_back_is_scored_against_the_cue_text(self):
        d = Path(tempfile.mkdtemp(prefix="ocr-"))
        self.addCleanup(shutil.rmtree, d, True)
        r = capmeasure._ocr(_FakeCtx("Nothing works yet.\n"), self.img(), d / "o.png", "Nothing works yet.", 1.0, (200, 1100, 700, 1160))
        self.assertGreaterEqual(r["score"], 0.99)
        r = capmeasure._ocr(_FakeCtx("a different line of words entirely\n"), self.img(), d / "o.png", "Nothing works yet.", 1.0, (200, 1100, 700, 1160))
        self.assertLess(r["score"], capmeasure.OCR_READ)

    def test_a_failed_ocr_and_a_frame_with_no_caption_are_not_reads(self):
        d = Path(tempfile.mkdtemp(prefix="ocr-"))
        self.addCleanup(shutil.rmtree, d, True)
        self.assertIsNone(capmeasure._ocr(_FakeCtx("", ok=False), self.img(), d / "o.png", "x y", 1.0, (200, 1100, 700, 1160))["score"])
        self.assertEqual(capmeasure._ocr(_FakeCtx("anything"), self.img(), d / "o.png", "x y", 1.0, None)["score"], 0.0)


class DaylibQcTests(Tmp):
    """P13-CL-3 and P13-daylib-qc: the verifier does not take a producer's qc.json `pass` as the measurement."""
    def ctx(self):
        sh = ctxmod.Shared(self.root, "tq")
        self.addCleanup(sh.close)
        return ctxmod.Ctx(sh, "D1")

    def pack(self, entries, sha_of_final=True, final=b"not really a video"):
        self.put("07-outputs/acceptance-01/day01/v1/final-9x16.mp4", "x")
        f = self.root / "07-outputs/acceptance-01/day01/v1/final-9x16.mp4"
        f.write_bytes(final)
        qc = {"sha256": sha256_file(f) if sha_of_final else "0" * 64, "checks": entries}
        self.put("07-outputs/acceptance-01/day01/v1/qc.json", json.dumps(qc))

    def all_pass(self, rubric):
        return [{"id": i, "rubric": rubric, "pass": True, "level": "required"} for i in daylib.REQUIRED_QC[rubric]]

    def test_every_pinned_qc_entry_names_the_measurement_that_covers_it(self):
        pinned = {i for ids in daylib.REQUIRED_QC.values() for i in ids}
        self.assertEqual(pinned - set(daylib.MEASURED), set(), "a required qc entry has no re-measurement named")
        self.assertEqual(set(daylib.MEASURED) - pinned, set(), "MEASURED names an entry that is not pinned")

    def test_a_producer_qc_of_all_passes_does_not_make_a_container_pass(self):
        """The qc.json says every D1 entry passes; the file is not a video. The measuring parts fail; the row cannot pass on the qc.json."""
        self.pack(self.all_pass("D1"))
        c = self.ctx()
        parts = daylib.container_parts(c, "v1")
        self.assertFalse(all(ok for _n, ok, _d in parts))
        self.assertTrue(any("ffprobe reads" in n and not ok for n, ok, _d in parts))
        n, ok, _d = daylib.qc_part(c, "v1", "D1")
        self.assertTrue(ok)                                   # structural: complete, bound, no producer failure ...
        self.assertTrue(daylib.MEASURED["container.size"])    # ... and the credit comes only from the measuring parts above

    def test_a_producer_failure_a_missing_entry_and_a_stale_hash_each_fail_the_part(self):
        ents = self.all_pass("D1")
        ents[0]["pass"] = False
        self.pack(ents)
        self.assertFalse(daylib.qc_part(self.ctx(), "v1", "D1")[1])
        self.pack(self.all_pass("D1")[1:])
        self.assertFalse(daylib.qc_part(self.ctx(), "v1", "D1")[1])
        self.pack(self.all_pass("D1"), sha_of_final=False)
        self.assertFalse(daylib.qc_part(self.ctx(), "v1", "D1")[1])

    def test_a_required_entry_with_no_named_measurement_fails_the_part(self):
        self.pack(self.all_pass("D1"))
        with mock.patch.dict(daylib.MEASURED, clear=False):
            gone = daylib.MEASURED.pop("container.audio")
            try:
                n, ok, d = daylib.qc_part(self.ctx(), "v1", "D1")
            finally:
                daylib.MEASURED["container.audio"] = gone
        self.assertFalse(ok)
        self.assertIn("container.audio", d)

    def test_a_black_wrong_size_video_fails_the_measured_container_parts(self):
        import shutil as sh_
        if not sh_.which("ffmpeg"):
            self.skipTest("ffmpeg missing")
        d = self.root / "07-outputs/acceptance-01/day01/v1"
        d.mkdir(parents=True)
        r = __import__("subprocess").run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-f", "lavfi", "-i", "color=black:s=320x240:d=1",
                                           "-f", "lavfi", "-i", "anullsrc=r=44100", "-t", "1", "-c:v", "libx264", "-c:a", "aac", str(d / "final-9x16.mp4")])
        self.assertEqual(r.returncode, 0)
        qc = {"sha256": sha256_file(d / "final-9x16.mp4"), "checks": self.all_pass("D1")}
        self.put("07-outputs/acceptance-01/day01/v1/qc.json", json.dumps(qc))
        parts = daylib.container_parts(self.ctx(), "v1")
        failed = [n for n, ok, _d in parts if not ok]
        self.assertTrue(any("1080x1920" in n for n in failed), failed)
        self.assertTrue(any("30 fps" in n or "AAC 48" in n for n in failed), failed)


class PytestPartTests(Tmp):
    """P13-CL-4: a green pytest run is not proof that the tests a row needs ran."""
    def setUp(self):
        super().setUp()
        patch = mock.patch.dict(os.environ, {"UV_CACHE_DIR": str(self.root / "uv-cache")})
        patch.start()
        self.addCleanup(patch.stop)

    def ctx(self):
        sh = ctxmod.Shared(self.root, "tpy")
        self.addCleanup(sh.close)
        return ctxmod.Ctx(sh, "B1")

    def run_part(self, body, **kw):
        self.put("pt/test_sample.py", body)
        return checklib.pytest_part(self.ctx(), "sample", "pt/test_sample.py", **kw)

    GOOD = "def test_alpha():\n    assert True\n\ndef test_beta():\n    assert True\n"

    def test_the_named_tests_must_have_run_and_passed(self):
        _n, ok, d = self.run_part(self.GOOD, min_tests=2, require=("test_alpha", "test_beta"))
        self.assertTrue(ok, d)
        _n, ok, d = self.run_part(self.GOOD, min_tests=2, require=("test_alpha", "test_gamma"))
        self.assertFalse(ok)
        self.assertIn("test_gamma", d)

    def test_a_skipped_or_expected_failed_named_test_is_not_a_pass(self):
        body = ("import pytest\n\ndef test_alpha():\n    assert True\n\n@pytest.mark.skip(reason='later')\ndef test_beta():\n    assert False\n")
        _n, ok, d = self.run_part(body, min_tests=1, require=("test_alpha", "test_beta"))
        self.assertFalse(ok, d)
        body = "def test_alpha():\n    assert True\n"
        _n, ok, d = self.run_part(body, min_tests=1, extra=("-k", "nomatch"))               # everything deselected: nothing ran
        self.assertFalse(ok, d)

    def test_a_failing_test_fails_the_part_even_when_the_named_ones_passed(self):
        body = self.GOOD + "\ndef test_broken():\n    assert False\n"
        _n, ok, d = self.run_part(body, min_tests=2, require=("test_alpha",))
        self.assertFalse(ok)

    def test_every_row_that_runs_pytest_names_its_tests(self):
        """The caller passes `require`: no check file calls pytest_part without naming what must run."""
        import re as re_
        bare = []
        for f in sorted((REAL_ROOT / "08-audit" / "checks").glob("*.py")):
            t = f.read_text(encoding="utf-8")
            for m in re_.finditer(r"pytest_part\((?:[^()]|\([^()]*\))*\)", t):
                if "require=" not in m.group(0) and "needed" not in m.group(0):
                    bare.append(f.name)
        self.assertEqual(bare, [])


class Hg4ReceiptTests(Tmp):
    def load(self):
        spec = importlib.util.spec_from_file_location("hg4_under_test", REAL_ROOT / "08-audit" / "checks" / "HG4.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod

    def receipts(self, text):
        self.put("08-audit/acceptance-01/openmausbot/receipts/c.txt", text)
        sh = ctxmod.Shared(self.root, "th4")
        self.addCleanup(sh.close)
        return self.load()._traffic_receipts(ctxmod.Ctx(sh, "HG4"))

    def test_a_connection_to_an_address_a_denied_host_resolved_to_is_a_hit(self):
        n, hits = self.receipts('resolved: {"api.anthropic.com": ["1.2.3.4"]}\n  x 10.0.0.1:5->1.2.3.4:443 (ESTABLISHED)\n')
        self.assertEqual((n, [(h[1], h[2], h[3]) for h in hits]), (1, [("api.anthropic.com", "1.2.3.4", 1)]))

    def test_a_clean_receipt_has_no_hit(self):
        n, hits = self.receipts('resolved: {"api.anthropic.com": ["1.2.3.4"]}\n  x 10.0.0.1:5->127.0.0.1:11455 (ESTABLISHED)\n')
        self.assertEqual((n, hits), (1, []))

    def test_an_unparsable_resolved_line_is_a_hit(self):
        n, hits = self.receipts("resolved: {not json}\n")
        self.assertEqual(len(hits), 1)


class RunExitTests(Tmp):
    """The CLI exit code: a run that cannot take the lock exits 2 and says so; a run exits with the runner's return code."""

    def test_a_locked_root_exits_2_with_a_message(self):
        import argparse
        import io
        from contextlib import redirect_stderr
        from verify import cli
        args = argparse.Namespace(ids=[], run=None, all=True, offline=True, no_rebuild=True, json=False)
        fh = runner._take_run_lock(self.root)
        try:
            err = io.StringIO()
            with redirect_stderr(err):
                rc = cli._run(args, self.root)
        finally:
            fh.close()
        self.assertEqual(rc, 2)
        self.assertIn("run.lock", err.getvalue())

    def test_the_return_code_of_run_all_is_the_exit_code(self):
        import argparse
        from verify import cli
        args = argparse.Namespace(ids=[], run="acceptance-01", all=True, offline=True, no_rebuild=True, json=False)
        doc = {"totals": {"earned": 10, "possible": 100, "pass_mark": 98, "gates_green": 0, "gates_total": 9, "open_block_findings": [],
                          "pass": False, "failed_rows": ["A1"], "waiting_on_person": [], "gates": {}}}
        for rc in (0, 1):
            with mock.patch.object(runner, "run_all", return_value=(doc, rc)):
                with mock.patch("builtins.print"):
                    self.assertEqual(cli._run(args, self.root), rc)


class RunAllTests(Tmp):
    """run_all on an isolated root that holds only the real rubric: every row has no check file, so nothing passes."""

    def setUp(self):
        super().setUp()
        self.put("01-plan/RUBRIC.md", (REAL_ROOT / "01-plan" / "RUBRIC.md").read_text(encoding="utf-8"))
        self.put("08-audit/acceptance-01/score.json", '{"stale": true}')                        # a verifier output from an earlier run
        self.put("08-audit/acceptance-01/checks/A1.json", '{"stale": true}')
        self.keep = self.put("07-outputs/acceptance-01/day01/a.txt", "keep")

    def run_it(self, **kw):
        return runner.run_all(self.root, offline=True, rebuild_db=False, index=False, say=lambda _s: None, **kw)

    def test_a_full_run_starts_from_empty_outputs_and_emits_a_failing_score(self):
        doc, rc = self.run_it()
        self.assertNotEqual(rc, 0)
        self.assertFalse(doc["totals"]["pass"])
        self.assertEqual(doc["totals"]["possible"], 100)
        score = json.loads((self.root / "08-audit/acceptance-01/score.json").read_text(encoding="utf-8"))
        self.assertNotIn("stale", score)                                                         # the old record was cleared, the new one written
        self.assertFalse((self.root / "08-audit/acceptance-01/checks/A1.json").read_text(encoding="utf-8").count("stale"))
        self.assertTrue(self.keep.is_file())                                                     # a shipped output is not a verifier output

    def test_a_second_full_run_is_refused_while_the_first_holds_the_root(self):
        fh = runner._take_run_lock(self.root)
        try:
            with self.assertRaises(runner.RunLocked):
                self.run_it()
        finally:
            fh.close()


class PanelPartTests(Tmp):
    def ctx(self):
        sh = ctxmod.Shared(self.root, "tp")
        self.addCleanup(sh.close)
        return ctxmod.Ctx(sh, "Z3")

    def test_no_pack_for_the_type_fails(self):
        name, ok, detail = checklib.panel_part(self.ctx(), "aeo")
        self.assertFalse(ok)
        self.assertIn("no pack", detail)

    def test_a_named_example_with_no_pack_judging_its_bytes_fails(self):
        self.put("07-outputs/acceptance-01/day01/script.txt", "a script\n")
        name, ok, detail = checklib.panel_part(self.ctx(), "script", examples=["07-outputs/acceptance-01/day01/script.txt"])
        self.assertFalse(ok)

    def test_an_empty_example_list_fails(self):
        self.put("08-audit/acceptance-01/blind/script/p1/verdict.json", json.dumps({"checked_at": "2026-11-01"}))
        self.put("08-audit/acceptance-01/blind/script/p1/pack/x.txt", "x")
        name, ok, detail = checklib.panel_part(self.ctx(), "script", examples=[])
        self.assertFalse(ok)
        self.assertIn("no shipped example", detail)


if __name__ == "__main__":
    unittest.main()

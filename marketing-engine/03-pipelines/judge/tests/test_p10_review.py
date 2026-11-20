"""Tests for the second P10 review (GPT-6.1 Sol): one or more per BLOCK and WARN finding."""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from judge import core, panel, runs
from judge.pngmake import solid_png
from judge_helpers import GOOD, PackCase, ROLES


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


class TestBlock1JudgeInputsBound(PackCase):
    def test_edited_judge_folder_with_rewritten_pack_json_fails(self):
        self.lock_all()
        jdir = self.pack / "judges" / "j1"
        label = sorted(p.name for p in (jdir / "items").iterdir())[0]
        (jdir / "items" / label / "content.txt").write_text("something else entirely, edited later", "utf-8")
        pj = self.pack / "pack.json"
        pub = json.loads(pj.read_text("utf-8"))
        pub["judge_pack_sha256"]["j1"] = core.pack_sha256(jdir)          # the tamperer fixes the public hash too
        pj.write_text(json.dumps(pub), "utf-8")
        r = core.check_pack(self.pack)
        self.assertFalse(r["passed"])
        self.assertTrue(any("folder" in f or "key" in f for f in r["failures"]), r["failures"])

    def test_lock_refuses_a_folder_that_no_longer_matches(self):
        jdir = self.pack / "judges" / "j1"
        label = sorted(p.name for p in (jdir / "items").iterdir())[0]
        b = self.ballot("j1")
        (jdir / "items" / label / "content.txt").write_text("changed before the lock", "utf-8")
        with self.assertRaises(core.JudgeError):
            core.lock_ballot(self.pack, "j1", b)

    def test_key_commits_to_every_judge_folder(self):
        key = self.key()
        for j in self.judges:
            self.assertEqual(key["judge_pack_sha256"][j], core.pack_sha256(self.pack / "judges" / j))


class TestBlock2KeyStaysSealed(PackCase):
    def test_empty_expected_judges_and_no_locks_leaves_the_key_sealed(self):
        pj = self.pack / "pack.json"
        pub = json.loads(pj.read_text("utf-8"))
        pub["expected_judges"] = []
        pj.write_text(json.dumps(pub), "utf-8")
        with self.assertRaises(core.KeySealed):
            core.open_key(self.pack)
        self.assertFalse((self.pack / "sealed" / "key.opened.json").exists())
        self.assertTrue(core.check_pack(self.pack).get("sealed"))

    def test_a_forged_narrow_event_does_not_open_the_key(self):
        core.ledger_append(self.pack, "narrow", {"dropped_for_no_ballot": sorted(self.judges)})
        with self.assertRaises(core.KeySealed):
            core.open_key(self.pack, allow_narrowed=True)

    def test_an_authentic_narrow_event_opens_the_key_for_the_rest(self):
        self.lock_all(only=["j1", "j2"])
        core.narrow_pack(self.pack, ["j3"])
        key = core.open_key(self.pack, allow_narrowed=True)
        self.assertIn("labels", key)

    def test_open_refuses_a_lock_without_a_valid_mac(self):
        self.lock_all()
        rows = core.ledger_read(self.pack)
        # rebuild the chain with the lock MAC of j1 removed
        out, prev = [], core.GENESIS
        for e in rows:
            e = json.loads(json.dumps(e))
            if e["event"] == "lock" and e["data"]["judge"] == "j1":
                e["data"].pop("mac")
            e["prev"] = prev
            e["hash"] = core._entry_hash({k: v for k, v in e.items() if k != "hash"}) \
                if "hash" in e else None
            prev = e["hash"]
            out.append(e)
        (self.pack / "ledger.jsonl").write_text("".join(json.dumps(e, sort_keys=True) + "\n" for e in out), "utf-8")
        with self.assertRaises(core.JudgeError):
            core.open_key(self.pack)

    def test_open_refuses_when_a_ballot_file_changed_after_the_lock(self):
        self.lock_all()
        p = self.pack / "ballots" / "j2.json"
        d = json.loads(p.read_text("utf-8"))
        d["model"] = "other"
        p.write_text(json.dumps(d), "utf-8")
        with self.assertRaises(core.JudgeError):
            core.open_key(self.pack)

    def test_opening_twice_still_verifies(self):
        self.lock_all()
        core.open_key(self.pack)
        p = self.pack / "ballots" / "j2.json"
        d = json.loads(p.read_text("utf-8"))
        d["model"] = "other"
        p.write_text(json.dumps(d), "utf-8")
        with self.assertRaises(core.JudgeError):
            core.open_key(self.pack)


class TestBlock3NoRoleCopiesInThePack(PackCase):
    def test_unopened_pack_gives_no_role_mapping(self):
        roles = ("candidate", "comparison", "slop-1", "slop-2", "slop-3")
        judge_files = {_sha(p) for p in (self.pack / "judges").rglob("*") if p.is_file()}
        for p in self.pack.rglob("*"):
            rel = p.relative_to(self.pack).as_posix()
            for r in roles:
                self.assertNotIn(r, rel, f"{rel} names a role")
            if p.is_file() and not rel.startswith("judges/") and rel != "sealed/key.enc.json":
                self.assertNotIn(_sha(p), judge_files, f"{rel} repeats a judge file byte for byte")
        self.assertFalse((self.pack / "sealed" / "items").exists())
        self.assertFalse((self.pack / "sealed" / "source-snapshot").exists())

    def test_role_copies_live_in_the_escrow_and_a_failed_build_leaves_nothing(self):
        self.assertTrue((core.stage_dir(self.pub["pack_id"]) / "items" / "candidate" / "content.txt").is_file())
        bad = self.root / "bad"
        items = [core.ItemSpec(r, self.sources[r]) for r in ROLES]
        with mock.patch.object(core, "lint_folder", return_value=[{"file": "x", "kind": "text", "term": "t"}]):
            with self.assertRaises(core.JudgeError):
                core.build_pack(pack_dir=bad, type_="script", modality="text", brief="b", items=items,
                                judges=self.judges, pack_id="run-script-fail0001")
        self.assertFalse(bad.exists())
        self.assertFalse(core.stage_dir("run-script-fail0001").exists())
        self.assertFalse((core.escrow_dir() / "run-script-fail0001.secret").exists())

    def test_gitignore_covers_calibration_judge_folders(self):
        text = (core.runs_dir() / ".gitignore").read_text("utf-8")
        self.assertIn("calibration-*/judges/", text)
        self.assertIn(".escrow/", text)


class TestBlock4TypedCitations(PackCase):
    def _lock_with(self, mutate):
        b = self.ballot("j1")
        first = sorted(b["items"])[0]
        mutate(b["items"][first])
        return core.lock_ballot(self.pack, "j1", b)

    def test_null_citation_is_refused(self):
        with self.assertRaises(core.JudgeError):
            self._lock_with(lambda it: it["cites"]["voice"].update(at=None))

    def test_boolean_and_float_and_zero_citations_are_refused(self):
        for bad in (True, 1.5, 0, -3):
            with self.assertRaises(core.JudgeError, msg=repr(bad)):
                self._lock_with(lambda it, bad=bad: it["cites"]["voice"].update(at=bad))

    def test_line_outside_the_item_is_refused(self):
        with self.assertRaises(core.JudgeError):
            self._lock_with(lambda it: it["cites"]["voice"].update(at=99))
        with self.assertRaises(core.JudgeError):
            self._lock_with(lambda it: it["cites"]["voice"].update(at="line 40"))

    def test_quote_not_in_the_item_is_refused_and_quote_in_the_item_accepted(self):
        with self.assertRaises(core.JudgeError):
            self._lock_with(lambda it: it["cites"]["voice"].update(at="this sentence is not in the item"))
        self._lock_with(lambda it: it["cites"]["voice"].update(at="a plain note about a dentist"))

    def test_numeric_or_empty_note_is_refused(self):
        for bad in (123, "x", "12345678", "", None):
            with self.assertRaises(core.JudgeError, msg=repr(bad)):
                self._lock_with(lambda it, bad=bad: it["cites"]["voice"].update(note=bad))

    def test_last_third_position_must_be_in_the_last_third(self):
        # the item is one line: a quote from its start is not the last third
        with self.assertRaises(core.JudgeError):
            self._lock_with(lambda it: it.update(last_third_at="Item text for"))
        with self.assertRaises(core.JudgeError):
            self._lock_with(lambda it: it.pop("last_third_at"))
        with self.assertRaises(core.JudgeError):
            self._lock_with(lambda it: it.update(last_third_at=None))

    def test_position_fraction_for_frames_video_and_stills(self):
        fr = {"kind": "frames", "n": 7, "times": [0, 0.5, 2, 8, 14, 20, 26], "span": 26}
        self.assertAlmostEqual(core.position_fraction(7, fr), 1.0)
        self.assertAlmostEqual(core.position_fraction("t=13s", fr), 0.5)
        self.assertAlmostEqual(core.position_fraction("004.png", fr), 8 / 26)
        for bad in (0, "frame 9", "t=90s", None, "somewhere"):
            with self.assertRaises(core.PositionError, msg=repr(bad)):
                core.position_fraction(bad, fr)
        vid = {"kind": "video", "duration": 20.0}
        self.assertAlmostEqual(core.position_fraction("0:10", vid), 0.5)
        with self.assertRaises(core.PositionError):
            core.position_fraction("45s", vid)
        still = {"kind": "frames", "n": 1, "times": None, "span": None}
        self.assertGreaterEqual(core.position_fraction("bottom button", still, for_last_third=True), 2 / 3)
        with self.assertRaises(core.PositionError):
            core.position_fraction("top headline", still, for_last_third=True)
        with self.assertRaises(core.PositionError):
            core.position_fraction("t=3s", still)


class TestWarnRegistryDrift(PackCase):
    def _registry(self, **over):
        reg = {j: {"family": f, "backend": "x", "model": "m"} for j, f in self.judges.items()}
        for j, f in over.items():
            reg[j] = {**reg[j], "family": f}
        return reg

    def test_matching_registry_passes(self):
        self.lock_all()
        r = core.check_pack(self.pack, registry=self._registry())
        self.assertTrue(r["passed"], r["failures"])

    def test_registry_family_change_fails(self):
        self.lock_all()
        r = core.check_pack(self.pack, registry=self._registry(j3="fam-a"))
        self.assertFalse(r["passed"])
        self.assertTrue(any("registry" in f for f in r["failures"]))


class TestWarnCalibrationRepeatability(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory(prefix="judge-hist-")
        self.addCleanup(self._tmp.cleanup)
        root = Path(self._tmp.name).resolve()
        (root / "04-agents" / "judges" / "script").mkdir(parents=True)
        p = mock.patch.dict("os.environ", {"ZS_ENGINE_ROOT": str(root)})
        p.start()
        self.addCleanup(p.stop)
        self.reg = {"a": {"family": "f1", "backend": "b", "model": "m1"}}

    def _add(self, *valid, model="m1"):
        runs.append_history("script", [{"schema": runs.CAL_SCHEMA, "judge": "a", "valid": v,
                                        "fingerprint": {"backend": "b", "model": model, "family": "f1"}}
                                       for v in valid])

    def test_one_valid_run_is_not_enough(self):
        self._add(True)
        self.assertFalse(runs.compute_active("script", self.reg)["a"]["active"])

    def test_three_valid_runs_activate(self):
        self._add(True, True, True)
        self.assertTrue(runs.compute_active("script", self.reg)["a"]["active"])

    def test_a_failed_run_stays_in_the_window(self):
        self._add(True, True, False, True, True)
        self.assertFalse(runs.compute_active("script", self.reg)["a"]["active"])
        self._add(True)
        self.assertTrue(runs.compute_active("script", self.reg)["a"]["active"])

    def test_a_changed_model_resets_the_judge(self):
        self._add(True, True, True)
        reg = {"a": {"family": "f1", "backend": "b", "model": "m2"}}
        self.assertFalse(runs.compute_active("script", reg)["a"]["active"])


class TestWarnVideoEvidence(PackCase):
    def _frames(self, name, times, transcript="the quick brown fox jumps over the lazy dog again and again today"):
        d = self.root / "vid" / name
        for i, _ in enumerate(times, 1):
            solid_png(d / f"f{i:02d}.png", 8, 8, (i * 10 % 255, 40, 90))
        (d / "timeline.json").write_text(json.dumps([{"t": t} for t in times]), "utf-8")
        if transcript is not None:
            (d / "transcript.txt").write_text(transcript, "utf-8")
        return d

    def _build(self, items, roles=core.ROLES_CALIBRATION, kind="calibration", cand="anchor-1"):
        specs = [core.ItemSpec(r, items[n]) for n, r in enumerate(roles)]
        out = self.root / f"vp{len(list(self.root.glob('vp*')))}"
        return core.build_pack(pack_dir=out, type_="video", modality="video", brief="b", items=specs,
                               judges=self.judges, kind=kind, candidate_role=cand)

    def test_complete_frames_with_a_transcript_are_accepted(self):
        good = [self._frames(f"g{n}", [0, 0.5, 2, 8, 14, 20, 26]) for n in range(6)]
        self.assertTrue(self._build(good)["lint"]["ok"])

    def test_evidence_failures_are_refused(self):
        ok = [self._frames(f"g{n}", [0, 0.5, 2, 8, 14, 20, 26]) for n in range(5)]
        cases = {
            "too few frames": self._frames("c1", [0, 5, 10]),
            "no transcript": self._frames("c2", [0, 0.5, 2, 8, 14, 20, 26], transcript=None),
            "a gap": self._frames("c3", [0, 0.5, 2, 20, 26, 30, 36]),
            "late start": self._frames("c4", [5, 6, 7, 8, 9, 10, 11]),
            "short transcript": self._frames("c5", [0, 0.5, 2, 8, 14, 20, 26], transcript="too short"),
        }
        for why, bad in cases.items():
            with self.assertRaises(core.JudgeError, msg=why):
                self._build([bad] + ok)

    def test_untimed_timeline_and_single_png_are_refused(self):
        ok = [self._frames(f"g{n}", [0, 0.5, 2, 8, 14, 20, 26]) for n in range(5)]
        untimed = self.root / "vid" / "untimed"
        for i in range(1, 8):
            solid_png(untimed / f"f{i:02d}.png", 8, 8, (i * 9, 40, 90))
        (untimed / "transcript.txt").write_text("the quick brown fox jumps over the lazy dog again and again", "utf-8")
        with self.assertRaises(core.JudgeError):
            self._build([untimed] + ok)
        single = solid_png(self.root / "vid" / "one.png", 8, 8)
        with self.assertRaises(core.JudgeError):
            self._build([single] + ok)

    def _vtt_item(self, name, end="00:26.500"):
        d = self._frames(name, [0, 0.5, 2, 8, 14, 20, 26], transcript=None)
        (d / "captions.vtt").write_text(
            "WEBVTT\n\n00:00.000 --> 00:10.000\nthe quick brown fox jumps over\n\n"
            f"00:10.000 --> {end}\nthe lazy dog again and again today\n", "utf-8")
        return d

    def test_a_run_candidate_needs_a_timed_vtt(self):
        roles = core.ROLES_PACK
        txt = self._frames("t1", [0, 0.5, 2, 8, 14, 20, 26])
        rest = [self._vtt_item(f"o{n}") for n in range(4)]
        with self.assertRaises(core.JudgeError):                       # candidate with an untimed transcript
            self._build([txt] + rest, roles=roles, kind="run", cand="candidate")
        self.assertTrue(self._build([self._vtt_item("t2")] + rest, roles=roles, kind="run",
                                    cand="candidate")["lint"]["ok"])
        with self.assertRaises(core.JudgeError):                       # captions stop 21 s before the last frame
            self._build([self._vtt_item("t3", end="00:05.000")] + rest, roles=roles, kind="run", cand="candidate")


class TestWarnAttributionLint(unittest.TestCase):
    def test_attribution_forms_are_found_and_redacted(self):
        for bad in ("model: Sol", "Model = something odd", "prompt: scriptwriter", "made with Carbon",
                    "Written by Sol", "Generated by Astra", "- engine: x1", "**Model:** lunar"):
            self.assertTrue(core.lint_text(bad), bad)
            out, n = core.redact_text(bad)
            self.assertEqual(core.lint_text(out), [], f"{bad!r} -> {out!r}")

    def test_ordinary_sentences_are_untouched(self):
        for ok in ("The fashion model walked in and sat down.", "She answered the prompt reply with a smile.",
                   "Built by hand, made with love and butter.", "The system of record is a spreadsheet.",
                   "A model home on a quiet street."):
            self.assertEqual(core.lint_text(ok), [], ok)


class TestSubjectNamesStayReadable(unittest.TestCase):
    """P03-W7: a vendor or model name that is only the subject of a digest becomes a stable alias, not a `[tool]` lead."""

    def test_a_bare_or_cut_off_gpt_in_a_title_is_aliased_too(self):
        out, n = core.redact_text('"Gemini Carbon, Fable 5.2, Meta Muse Ember, GPT..." and a gptq paper')
        self.assertEqual(core.lint_text(out), [])
        self.assertIn("gptq", out)                                  # only the whole word is a model name
        self.assertGreaterEqual(n, 3)

    def test_subject_names_get_one_stable_alias_and_no_bare_tool_token(self):
        text = ("Snapchat lets developers build Lenses with assistants like Claude Code and Cursor. "
                "See https://example.org/llm-gemini-0-38/ and https://example.org/claude-code-tips.")
        out, n = core.redact_text(text)
        self.assertEqual(core.lint_text(out), [])
        self.assertNotIn(core.REDACTION, out)
        self.assertGreaterEqual(n, 3)
        alias = out.split("like ")[1].split(" Code")[0]
        self.assertIn(f"{alias} Code", out)                         # the sentence still reads
        self.assertIn(f"{alias}-code-tips", out)                    # the same name, the same alias, inside a URL slug too
        self.assertIn("Cursor", out)                                # a name no lint term matches is left alone

    def test_different_names_get_different_aliases(self):
        out, _ = core.redact_text("Claude and Gemini and Grok and Perplexity")
        words = out.split(" and ")
        self.assertEqual(len(set(words)), 4)

    def test_attribution_and_our_own_file_names_stay_bare_tokens(self):
        out, _ = core.redact_text("see qc.json\nmodel: x1")
        self.assertEqual(out.count(core.REDACTION), 2)


class TestSandbox(PackCase):
    @unittest.skipUnless(Path(panel.SANDBOX_EXEC).is_file(), "sandbox-exec is not available")
    def test_judge_process_cannot_read_or_write_the_engine_tree(self):
        canary = self.root / "04-agents" / "canary.txt"
        canary.write_text("secret", "utf-8")
        work = Path(tempfile.mkdtemp(prefix="judge-sbx-", dir="/tmp"))
        self.addCleanup(shutil.rmtree, work, True)
        (work / "ok.txt").write_text("fine", "utf-8")
        argv = panel.sandbox_wrap(["cat", str(work / "ok.txt")], work, str(work))
        self.assertEqual(argv[0], panel.SANDBOX_EXEC)
        r = subprocess.run(argv, capture_output=True, text=True)
        self.assertEqual((r.returncode, r.stdout), (0, "fine"))
        r = subprocess.run(panel.sandbox_wrap(["cat", str(canary)], work, str(work)), capture_output=True, text=True)
        self.assertNotEqual(r.returncode, 0)
        self.assertNotIn("secret", r.stdout)
        r = subprocess.run(panel.sandbox_wrap(["sh", "-c", f"echo x > {self.root}/04-agents/new.txt"], work, str(work)),
                           capture_output=True, text=True)
        self.assertNotEqual(r.returncode, 0)
        self.assertFalse((self.root / "04-agents" / "new.txt").exists())

    @unittest.skipUnless(Path(panel.SANDBOX_EXEC).is_file(), "sandbox-exec is not available")
    def test_judge_process_cannot_read_another_repo_or_the_inbox(self):
        """P10-W2: the profile also closes ~/projects, ~/Inbox and ~/Backups (other repos and outputs). A folder that
        holds the judge's own cwd is never denied, so a judge folder in a temp dir still reads its own files."""
        home = Path(tempfile.mkdtemp(prefix="judge-home-", dir="/tmp")).resolve()
        self.addCleanup(shutil.rmtree, home, True)
        for d in ("projects", "Inbox", "Backups"):
            (home / d).mkdir()
        (home / "projects" / "other.txt").write_text("other repo", "utf-8")
        work = Path(tempfile.mkdtemp(prefix="judge-sbx-", dir="/tmp"))
        self.addCleanup(shutil.rmtree, work, True)
        with mock.patch("os.path.expanduser", return_value=str(home)):
            argv = panel.sandbox_wrap(["cat", str(home / "projects" / "other.txt")], work, str(work))
            prof = Path(argv[2]).read_text("utf-8")
            for d in ("projects", "Inbox", "Backups"):
                self.assertIn(f'(deny file-read* (subpath "{home / d}"))', prof)
            r = subprocess.run(argv, capture_output=True, text=True)
            self.assertNotEqual(r.returncode, 0)
            self.assertNotIn("other repo", r.stdout)
            inner = home / "projects" / "judge-folder"
            inner.mkdir()
            prof2 = Path(panel.sandbox_wrap(["echo"], work, str(inner))[2]).read_text("utf-8")
            self.assertNotIn(f'(deny file-read* (subpath "{home / "projects"}"))', prof2)
            self.assertIn(f'(deny file-read* (subpath "{home / "Inbox"}"))', prof2)

    def test_switch_off_leaves_argv_alone(self):
        with mock.patch.dict("os.environ", {"ZS_JUDGE_SANDBOX": "0"}):
            self.assertEqual(panel.sandbox_wrap(["echo"], Path("/tmp"), "/tmp"), ["echo"])


class TestSummaryDoesNotHideFailures(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory(prefix="judge-sum-")
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name).resolve()
        (self.root / "04-agents" / "judges").mkdir(parents=True)
        p = mock.patch.dict("os.environ", {"ZS_ENGINE_ROOT": str(self.root)})
        p.start()
        self.addCleanup(p.stop)
        (self.root / "04-agents" / "judges" / "required-examples.json").write_text(
            json.dumps({"required": {"script": ["alpha", "beta"]}}), "utf-8")
        (self.root / "04-agents" / "judges" / "modality.json").write_text(
            json.dumps({"probe_id": "p", "accepted": {}}), "utf-8")

    def _verdict(self, subject, passed, at):
        d = core.blind_dir() / "script" / subject
        d.mkdir(parents=True)
        (d / "verdict.json").write_text(json.dumps({"subject_id": subject, "passed": passed, "checked_at": at,
                                                    "failures": [], "pack": f"x/{subject}"}), "utf-8")

    def _summary(self):
        # revalidation is replaced by the recorded bit, so this test is about aggregation only
        def fake(v, vpath, registry, mod_ok):
            return bool(v["passed"]), []
        with mock.patch.object(runs, "revalidate_verdict", fake):
            return runs.summarize_types(registry={})["script"]

    def test_a_failed_required_example_is_not_hidden_by_a_newer_different_pass(self):
        self._verdict("alpha", False, "2026-11-19T10:00:00Z")
        self._verdict("beta", True, "2026-11-19T11:00:00Z")
        s = self._summary()
        self.assertFalse(s["latest_passed"])
        self.assertEqual(s["failing_examples"], ["alpha"])

    def test_a_missing_required_example_fails(self):
        self._verdict("alpha", True, "2026-11-19T10:00:00Z")
        s = self._summary()
        self.assertFalse(s["latest_passed"])
        self.assertEqual(s["missing_required"], ["beta"])

    def test_a_later_revision_of_the_same_example_can_pass(self):
        self._verdict("alpha", False, "2026-11-19T10:00:00Z")
        self._verdict("alpha-r2", True, "2026-11-19T11:00:00Z")
        self._verdict("beta", True, "2026-11-19T11:30:00Z")
        s = self._summary()
        self.assertTrue(s["latest_passed"])
        self.assertEqual(len(s["runs"]), 3)

    def test_a_cached_pass_that_no_longer_verifies_counts_as_failure(self):
        self._verdict("alpha", True, "2026-11-19T10:00:00Z")
        self._verdict("beta", True, "2026-11-19T11:00:00Z")
        s = runs.summarize_types(registry={})["script"]      # the packs do not exist: nothing can be revalidated
        self.assertFalse(s["latest_passed"])
        self.assertTrue(all(not r["passed"] and r["recorded_passed"] for r in s["runs"]))


if __name__ == "__main__":
    unittest.main()


class TestProbeBoundToRegistry(unittest.TestCase):
    def test_probe_evidence_is_void_after_a_model_swap(self):
        reg = {"a": {"family": "f", "backend": "b", "model": "m2"}, "c": {"family": "g", "backend": "b", "model": "m"}}
        doc = {"probe_id": "p", "accepted": {"text": ["a", "c"]},
               "judges": {"a": {"family": "f", "model": "m1"}, "c": {"family": "g", "model": "m"}}}
        ok, no = runs.judges_for("text", reg, doc)
        self.assertEqual(list(ok), ["c"])
        self.assertIn("a", no)
        self.assertEqual(runs.modality_ok_map(doc, reg), {"c": {"text"}})


class TestLegacyPackHashes(unittest.TestCase):
    """A key sealed before the packer put `judge_pack_sha256` in it must not raise KeyError (verify I1/I2 saw
    `key: 'judge_pack_sha256'` on every legacy digest pack); its hashes come from the ledger row that commits to that key."""
    KEY = {"pack_id": "p", "roster": {"j1": "anthropic"}, "items": {}}

    def rows(self, key, hashes, commit=None):
        from _lib.hashing import canonical_json, sha256_bytes
        return [{"event": "pack", "data": {"judge_pack_sha256": hashes, "key_commitment": commit or sha256_bytes(canonical_json(key))}}]

    def test_a_current_key_returns_its_own_hashes(self):
        key = {**self.KEY, "judge_pack_sha256": {"j1": "a" * 64}}
        self.assertEqual(core.sealed_pack_hashes(Path("."), key, []), {"j1": "a" * 64})

    def test_a_legacy_key_takes_the_hashes_of_the_ledger_row_that_commits_to_it(self):
        self.assertEqual(core.sealed_pack_hashes(Path("."), self.KEY, self.rows(self.KEY, {"j1": "b" * 64})), {"j1": "b" * 64})

    def test_a_ledger_row_that_commits_to_a_different_key_gives_nothing(self):
        self.assertEqual(core.sealed_pack_hashes(Path("."), self.KEY, self.rows(self.KEY, {"j1": "b" * 64}, commit="0" * 64)), {})

    def test_no_pack_row_gives_nothing(self):
        self.assertEqual(core.sealed_pack_hashes(Path("."), self.KEY, []), {})


class TurnBudget(unittest.TestCase):
    """A Read-only judge opens one image per turn at worst; a long film (75 frames) ran opus and grok out of turns."""

    def test_the_budget_grows_with_the_images_and_never_falls_below_the_base(self):
        from judge import panel
        self.assertEqual(panel.turn_budget(10, 0), 10)
        self.assertGreater(panel.turn_budget(10, 75), panel.turn_budget(10, 42))
        self.assertGreaterEqual(panel.turn_budget(8, 75), 8 + 75 // 6)

    def test_the_claude_arguments_carry_the_budget(self):
        from judge import panel
        a = panel.extra_args_for("claude", "frames", 75)
        self.assertEqual(a[a.index("--max-turns") + 1], str(panel.turn_budget(10, 75)))

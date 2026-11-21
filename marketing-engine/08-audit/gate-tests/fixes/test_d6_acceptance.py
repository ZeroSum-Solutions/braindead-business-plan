"""D6 acceptance sinks: forged evidence must not clear truth or privacy checks."""
import importlib.util
import hashlib
import array
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from types import SimpleNamespace

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("d6_acceptance", ENGINE / "08-audit/checks/D6.py")
d6 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d6)


class D6Acceptance(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.shared = Shared(self.root, "d6-test")
        self.addCleanup(self.shared.close)
        self.ctx = Ctx(self.shared, "D6")

    def write(self, rel, value):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(value))
        return p

    def test_one_content_word_cannot_hide_in_high_similarity(self):
        words = "today we built a small working booking page for local shops and tested every button before showing our friends tonight".split()
        self.assertFalse(d6.diff_verdict(words, words[:8] + words[9:])[0])

    def test_duplicate_word_loss_is_an_occurrence_not_a_set(self):
        self.assertFalse(d6.diff_verdict("we test test the page today".split(), "we test the page today".split())[0])

    def test_correct_transcript_without_negation_passes(self):
        words = "today we tested every booking button".split()
        self.assertTrue(d6.diff_verdict(words, words)[0])

    def test_trace_checks_v2_and_rejects_non_line_entries(self):
        self.write("data/events.jsonl", {"id": "event-1"})
        for v, lines in (("v1", [{"id": "L1", "text": "done", "evidence_ref": "event-1"}]),
                         ("v2", [{"id": "L1", "text": "done"}])):
            script = self.write(f"scripts/{v}.json", {"lines": lines})
            self.write(d6.daylib.rel(v, "manifest.json"), {"inputs": [{"role": "script", "path": str(script), "sha256": self.ctx.sha(script)}]})
        self.assertTrue(d6.trace_part(self.ctx, "v1")[1])
        self.assertFalse(d6.trace_part(self.ctx, "v2")[1])
        script = self.write("scripts/v2.json", {"lines": ["not a script line"]})
        self.write(d6.daylib.rel("v2", "manifest.json"), {"inputs": [{"role": "script", "path": str(script), "sha256": self.ctx.sha(script)}]})
        self.assertFalse(d6.trace_part(self.ctx, "v2")[1])

    def test_latest_version_is_numeric(self):
        for n in range(1, 11):
            (self.root / d6.daylib.rel(f"v{n}")).mkdir(parents=True)
        self.assertEqual(d6.versions(self.ctx)[-1], "v10")

    def test_missing_rule_entries_fail_even_with_one_passing_entry(self):
        self.write(d6.daylib.rel("v1", "final-9x16.mp4"), "video")
        self.write(d6.daylib.rel("v1", "qc.json"), {
            "sha256": self.ctx.sha(d6.daylib.rel("v1", "final-9x16.mp4")),
            "checks": [{"id": "truth.negation", "rubric": "D6", "level": "required", "pass": True}]})
        self.assertFalse(d6.qc_part(self.ctx, "v1", False)[1])

    def test_one_decision_does_not_cover_another_content_occurrence(self):
        words = "today we built a small working booking page for local shops and tested every button before showing our friends tonight".split()
        damaged = words[:8] + words[9:]
        self.assertTrue(d6.diff_verdict(words, damaged, {8})[0])
        self.assertFalse(d6.diff_verdict(words, damaged, {7})[0])
        self.assertFalse(d6.diff_verdict(["we", "do", "not", "publish"], ["we", "do", "publish"], {2})[0])

    def policy(self):
        tools = self.root / "06-templates/motion/_tools"
        tools.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ENGINE / "06-templates/motion/_tools/hg7.py", tools / "hg7.py")
        self.write("05-brand/brand.json", {"name_candidates": ["Hidden Studio"], "name_approved": False, "price_approved": False})
        p = self.root / "05-brand/claims.md"
        p.write_text('```json\n' + json.dumps({"banned_phrases": ["guaranteed revenue"], "banned_patterns": [], "price_patterns": [r"\$\d+"]}) + '\n```')
        self.write("03-pipelines/cut/inert.py", "local only")

    def footage(self):
        self.policy()
        words = "today we built a small working booking page for local shops and tested every button before showing our friends tonight".split()
        orig = [{"w": w, "s": i * .4 + .1, "e": i * .4 + .3} for i, w in enumerate(words)]
        source = self.write("assets/raw/day-01/source.mp4", "original video bytes")
        self.write("assets/raw/day-01/source.json", {"file": "source.mp4", "sha256": self.ctx.sha(source)})
        script = self.write("assets/raw/day-01/script.json", {"lines": [{"id": "L1", "text": "Today we built the page"}]})
        self.write(d6.daylib.rel("v1", "manifest.json"), {"inputs": [
            {"role": "source-footage", "path": str(source), "sha256": self.ctx.sha(source)},
            {"role": "script", "path": str(script), "sha256": self.ctx.sha(script)}]})
        self.write(d6.daylib.rel("v1", "final-9x16.mp4"), "final video bytes")
        self.write(d6.daylib.rel("v1", "edl.json"), {"segments": [{"src_in": 0, "src_out": 9, "take": "t1"}], "words": orig})
        self.write(d6.daylib.rel("v1", "inputs.json"), {"picked_takes": {"t1": {"s": 0, "e": 9}}})
        return orig

    def transcription(self, values):
        from cut import common
        values = iter(values)
        def measured_words(ctx, video, work):
            work.mkdir()
            common.write_wav(work / "audio.wav", array.array("h", [4096]) * 128000, 16000)
            return next(values)
        return patch.object(d6, "transcribe", side_effect=measured_words)

    def test_mutable_cache_cannot_hide_a_damaged_final(self):
        orig = self.footage()
        damaged = orig[:8] + orig[9:]
        sha = self.ctx.sha("assets/raw/day-01/source.mp4")
        self.write(f"assets/renders/day-01/_cache/transcript-{sha[:8]}.json", damaged)
        with self.transcription([orig, damaged]):
            parts = d6.transcript_diff_parts(self.ctx, "v1", self.root)
        self.assertFalse(all(ok for _, ok, _ in parts))
        self.assertEqual(sum(not ok for _, ok, _ in parts), 2, parts)

    def test_changed_source_bytes_cannot_be_transcribed_as_verified(self):
        orig = self.footage()
        self.write("assets/raw/day-01/source.mp4", "changed original bytes")
        with patch.object(d6, "transcribe", return_value=orig):
            parts = d6.transcript_diff_parts(self.ctx, "v1", self.root)
        self.assertFalse(all(ok for _, ok, _ in parts))

    def test_clean_no_negation_and_identical_unused_retake_are_accepted(self):
        orig = self.footage()
        retake = [dict(w, s=w["s"] + 12, e=w["e"] + 12) for w in orig]
        with self.transcription([orig + retake, orig]):
            parts = d6.transcript_diff_parts(self.ctx, "v1", self.root)
        self.assertTrue(all(ok for _, ok, _ in parts), parts)
        self.assertTrue(d6.diff_control_part()[1])

    def test_content_in_a_removed_stretch_still_needs_a_decision(self):
        orig = self.footage()
        self.write(d6.daylib.rel("v1", "edl.json"), {"segments": [
            {"src_in": 0, "src_out": 3.2, "take": "t1"}, {"src_in": 3.6, "src_out": 9, "take": "t1"}], "words": orig})
        with self.transcription([orig, orig[:8] + orig[9:]]):
            parts = d6.transcript_diff_parts(self.ctx, "v1", self.root)
        self.assertTrue(parts[0][1], parts)
        self.assertFalse(parts[1][1], parts)

    def test_explicit_decisions_allow_content_cuts_without_relaxing_kept_audio_similarity(self):
        orig = self.footage()
        removed = [dict(w, decision="remove off-topic aside") for w in orig[8:14]]
        self.write(d6.daylib.rel("v1", "edl.json"), {"segments": [
            {"src_in": 0, "src_out": 3.2, "take": "t1"}, {"src_in": 5.6, "src_out": 9, "take": "t1"}],
            "words": orig[:8] + orig[14:], "removed": [{"take": "t1", "words": removed}]})
        with self.transcription([orig, orig[:8] + orig[14:]]):
            parts = d6.transcript_diff_parts(self.ctx, "v1", self.root)
        self.assertTrue(all(ok for _, ok, _ in parts), parts)

    def test_rules_are_recomputed_on_fresh_speech_and_frame_text(self):
        self.footage()
        for heard, ocr in (([{"w": "guaranteed revenue"}], []), ([], ["Hidden Studio"]), ([], ["$250"])):
            with self.subTest(heard=heard, ocr=ocr):
                self.assertFalse(all(ok for _, ok, _ in d6.rule_parts(self.ctx, "v1", heard, ocr)))

    def test_forged_quiet_word_pass_cannot_hide_a_caption_over_silent_audio(self):
        orig = self.footage()
        edl = self.ctx.json(d6.daylib.rel("v1", "edl.json"))
        edl["words"].append({"w": "not", "s": 9, "e": 9.2})
        self.write(d6.daylib.rel("v1", "edl.json"), edl)
        with self.transcription([orig, orig]):
            parts = d6.transcript_diff_parts(self.ctx, "v1", self.root)
        self.assertFalse(all(ok for _, ok, _ in parts), parts)

    def qc(self, genuine):
        self.write(d6.daylib.rel("v1", "final-9x16.mp4"), "final")
        human = {"sensitive.human_tick"} | (set(d6.HUMAN_RULES) if genuine else set())
        doc = {"sha256": self.ctx.sha(d6.daylib.rel("v1", "final-9x16.mp4")), "checks": [
            {"id": cid, "rubric": "D6", "level": "human" if cid in human else "required", "pass": cid not in human}
            for cid in d6.REQUIRED]}
        self.write(d6.daylib.rel("v1", "qc.json"), doc)
        return doc

    def test_real_footage_human_rule_failures_wait_instead_of_machine_failure(self):
        self.qc(True)
        self.assertTrue(d6.qc_part(self.ctx, "v1", True)[1])
        pending = d6.human_rule_pending(self.ctx, "v1")
        self.assertEqual(len(pending), 3)
        result = d6.human_result(self.ctx, [("machine parts", True, "measured")], pending)
        self.assertFalse(result["passed"])
        self.assertTrue(result["waiting_on_person"])

    def test_no_expected_machine_check_can_be_removed_or_downgraded(self):
        doc = self.qc(True)
        for cid in d6.REQUIRED - set(d6.HUMAN_RULES) - {"sensitive.human_tick"}:
            with self.subTest(cid=cid):
                self.write(d6.daylib.rel("v1", "qc.json"), dict(doc, checks=[c for c in doc["checks"] if c["id"] != cid]))
                self.assertFalse(d6.qc_part(self.ctx, "v1", True)[1])
                checks = [dict(c, level="human") if c["id"] == cid else c for c in doc["checks"]]
                self.write(d6.daylib.rel("v1", "qc.json"), dict(doc, checks=checks))
                self.assertFalse(d6.qc_part(self.ctx, "v1", True)[1])

    def test_human_row_never_returns_pass_even_with_no_pending_decisions(self):
        result = d6.human_result(self.ctx, [("machine parts", True, "measured")], [])
        self.assertFalse(result["passed"])
        self.assertTrue(result["waiting_on_person"])
        failed = d6.human_result(self.ctx, [("machine parts", False, "failed")], [])
        self.assertFalse(failed["passed"])
        self.assertFalse(failed.get("waiting_on_person", False))

    def test_rule_decisions_require_live_human_evidence_for_exact_bytes(self):
        from gate import carriers
        from verify import decisions
        self.write("05-brand/people.json", {"carriers": {"slack_thread": {"enabled": True}},
            "people": [{"id": "devin", "slack_user_id": "U_TEST_PERSON"}], "gate_approvers": {}, "bots": {}})
        for name in ("final-9x16.mp4", "manifest.json", "rights.json"):
            self.write(d6.daylib.rel("v1", name), "reviewed bytes")
        self.write("data/events.jsonl", {"id": "event-1"})
        messages, rows = [], []
        for i, (cid, statement) in enumerate(d6.HUMAN_RULES.items()):
            spec = {"id": f"D6-v1-{cid}", "rubric": ["D6"], "who": ["devin", "alex", "meagan"], "what": statement,
                    "files": [d6.daylib.rel("v1", name) for name in ("final-9x16.mp4", "manifest.json", "rights.json")] + ["data/events.jsonl"]}
            digest = decisions.digest_for(self.root, spec)
            text, ts = f"approve {digest}", f"10.{i}"
            messages.append({"type": "message", "user": "U_TEST_PERSON", "text": text, "ts": ts, "thread_ts": "1.0"})
            rows.append({"kind": "recorded", "id": spec["id"], "digest": digest, "person": "devin", "evidence": {
                "carrier": "slack_thread", "channel": "C_TEST", "thread_ts": "1.0", "ts": ts, "user": "U_TEST_PERSON",
                "text_sha256": hashlib.sha256(text.encode()).hexdigest()}})
        log = self.ctx.A / "decisions.jsonl"
        log.parent.mkdir(parents=True, exist_ok=True)
        log.write_text("".join(json.dumps(row) + "\n" for row in rows))
        with patch.object(carriers, "slack_replies", side_effect=lambda *args: messages):
            self.assertEqual(d6.human_rule_pending(self.ctx, "v1"), [])
            messages[0]["bot_id"] = "B_TEST"
            self.assertEqual(len(d6.human_rule_pending(self.ctx, "v1")), 1)
            messages[0].pop("bot_id")
            self.write(d6.daylib.rel("v1", "final-9x16.mp4"), "changed bytes")
            self.assertEqual(len(d6.human_rule_pending(self.ctx, "v1")), 3)

    def test_forged_jev_ok_with_zero_images_does_not_clear_record(self):
        self.write(d6.daylib.rel("v1", "final-9x16.mp4"), "final")
        ex = self.write(d6.daylib.rel("v1", "original-excerpts-360.mp4"), "excerpt")
        r = {"video_sha256": self.ctx.sha(d6.daylib.rel("v1", "final-9x16.mp4")), "fps": 2, "unmasked_hits": 0,
             "frames_expected": 2, "frames": 2, "ocr_frames": 2, "jev_ok": True, "jev_frames": 0, "jev_expected": 0,
             "jev_p": {}, "pending_masks": [], "excerpts": {"video_sha256": self.ctx.sha(ex), "residual_hits": 0,
                 "frames": 2, "ocr_frames": 2, "jev_ok": True, "jev_frames": 1, "jev_expected": 1}}
        self.write(d6.daylib.rel("v1", "redactions.json"), r)
        self.assertFalse(d6.redaction_part(self.ctx, "v1", 1)[1])
        r.update(jev_frames=1, jev_expected=1, jev_p={"0.0": .01})
        self.write(d6.daylib.rel("v1", "redactions.json"), r)
        self.assertTrue(d6.redaction_part(self.ctx, "v1", 1)[1])

    def test_final_images_need_fresh_successful_judgments(self):
        def fake_ffmpeg(argv, **kw):
            target = Path(argv[-1])
            if "%04d" in target.name:
                for i in (1, 2):
                    target.with_name(f"f{i:04d}.png").write_bytes(b"test image")
            else:
                target.write_bytes(b"test prepared image")
            return SimpleNamespace(ok=True)
        for ans, expected in ((None, False), ({"private": .99, "ai_person": .01}, False),
                              ({"private": .01, "ai_person": .99}, False), ({"private": .01, "ai_person": .01}, True)):
            with self.subTest(ans=ans), tempfile.TemporaryDirectory(dir=self.root) as scan:
                with patch.object(self.ctx, "sh", side_effect=fake_ffmpeg), patch.object(d6.checklib, "probe", return_value={"format": {"duration": 1}}), \
                     patch.object(d6, "ocr_png", return_value="clean frame"), patch.object(d6.checklib, "jev_noul", return_value=ans):
                    parts, _, _ = d6.scan_version(self.ctx, "v1", Path(scan))
                self.assertEqual(parts[1][1], expected, parts)

    def test_latest_approval_checks_v10_even_when_given_lexical_order(self):
        self.write(d6.daylib.rel("v10", "final-9x16.mp4"), "v10")
        self.qc(False)
        from gate import identity
        from qc import tick
        def only_old_approved(path, *args, **kw):
            return {"ok": path.parent.name == "v9"}
        with patch.object(identity, "load", return_value={}), patch.object(tick, "verify_tick", side_effect=only_old_approved):
            pending = d6.privacy_pending(self.ctx, ["v1", "v10", "v9"])
        self.assertEqual(len(pending), 1)
        self.assertIn("v10/final-9x16.mp4", pending[0])

    def test_seeded_replay_uses_numeric_latest_and_only_scratch_writes(self):
        for n in (9, 10):
            self.write(d6.daylib.rel(f"v{n}", "final-9x16.mp4"), f"v{n}")
            self.write(f"assets/renders/day-01/v{n}/plan.json", {"v": n})
        def seed_command(argv, **kw):
            scratch = Path(argv[-1])
            (scratch / "data/write-test").write_text("temp only")
            pack = scratch / d6.daylib.rel("v10")
            if not pack.is_dir():
                return SimpleNamespace(ok=False, rc=1)
            (pack / "seeded-write").write_text("temp only")
            return SimpleNamespace(ok=True, rc=0, json=lambda: {"caught": True})
        with patch.object(self.ctx, "sh", side_effect=seed_command):
            parts = d6.rerun_parts(self.ctx, ["v10", "v9"])
        self.assertTrue(all(ok for _, ok, _ in parts), parts)
        self.assertFalse((self.root / "data/write-test").exists())
        self.assertFalse((self.root / d6.daylib.rel("v10", "seeded-write")).exists())

    def test_removal_decisions_survive_independent_alignment_drift(self):
        orig = self.footage()
        removed = [dict(w, s=w["s"] - .08, e=w["e"] - .08, decision="remove off-topic aside") for w in orig[8:14]]
        self.write(d6.daylib.rel("v1", "edl.json"), {"segments": [
            {"src_in": 0, "src_out": 3.2, "take": "t1"}, {"src_in": 5.6, "src_out": 9, "take": "t1"}],
            "words": orig[:8] + orig[14:], "removed": [{"take": "t1", "words": removed}]})
        with self.transcription([orig, orig[:8] + orig[14:]]):
            parts = d6.transcript_diff_parts(self.ctx, "v1", self.root)
        self.assertTrue(all(ok for _, ok, _ in parts), parts)

    def test_decisions_match_distinct_bounded_occurrences_in_the_same_take(self):
        words = [{"w": "test", "s": 1.0, "e": 1.05, "take": "t1"},
                 {"w": "test", "s": 1.1, "e": 1.15, "take": "t1"}]
        rec = {"w": "test", "s": 1.08, "e": 1.13, "decision": "remove repeat"}
        self.assertEqual(d6.decided_occurrences(words, [{"take": "t1", "words": [rec]}]), {1})
        self.assertEqual(d6.decided_occurrences(words, [{"take": "t2", "words": [rec]}]), set())
        self.assertEqual(d6.decided_occurrences(words, [{"take": "t1", "words": [dict(rec, s=2, e=2.05)]}]), set())
        self.assertEqual(d6.decided_occurrences(words, [{"take": "t1", "words": [dict(rec, e=2)]}]), set())
        self.assertEqual(d6.decided_occurrences(words, [{"take": "t1", "words": [dict(rec, decision=" ")]}]), set())
        self.assertEqual(d6.decided_occurrences(words, [{"take": "t1", "words": [rec, dict(rec, s=1.2, e=1.25)]}]), {0, 1})
        with self.assertRaises(ValueError):
            d6.decided_occurrences(words, [{"take": "t1", "words": [rec, dict(rec)]}])

    def test_negation_replay_plants_known_scratch_speech_without_real_negations(self):
        import contextlib
        import io
        import math
        from cut import common, seeded, timing
        from qc import checks
        self.write(d6.daylib.rel("v1", "edl.json"), {"words": [{"w": "ready", "s": 1, "e": 2}]})
        self.write("assets/renders/day-01/v1/plan.json", {})
        self.write("assets/raw/day-01/ground-truth.json", {"timeline": [{"id": "L2-t3", "start": 0, "end": 4}]})
        sr = 16000
        samples = array.array("h", (int((128 if 2.55 < i / sr < 2.95 else 4096) * math.sin(i * 440 * 2 * math.pi / sr))
                                     for i in range(4 * sr)))
        common.write_wav(self.root / "assets/raw/day-01/rehearsal-audio.wav", samples, sr)
        known = [{"w": w, "s": .2 + i * .3, "e": .4 + i * .3}
                 for i, w in enumerate("three friends one company we do not have a name yet".split())]

        def transcribed(wav, **kw):
            # These controls isolate fixture construction and the real noise gate from ASR availability.
            if Path(wav).stem == "fixture":
                return known
            return [dict(w, s=w["s"] - .2, e=w["e"] - .2) for w in known
                    if Path(wav).stem == "neg-clean" or w["w"] != "not"]

        original = seeded.seeded_negation
        def negation(day, root):
            pack, _, _ = seeded._latest(day, root)
            edl = json.loads((pack / "edl.json").read_text())
            self.assertTrue(any(checks.squash(w["w"]) == "not" for w in edl["words"]))
            result = original(day, root)
            self.assertTrue(result["clean_control"]["negation_check_pass"])
            self.assertFalse(result["gated"]["negation_check_pass"])
            return result

        def child(argv, **kw):
            output = io.StringIO()
            with patch.object(sys, "argv", ["-c", *argv[4:]]), contextlib.redirect_stdout(output):
                exec(compile(argv[3], "<seeded-replay>", "exec"), {})
            return SimpleNamespace(ok=True, rc=0, json=lambda: json.loads(output.getvalue().splitlines()[-1]))

        with patch.object(self.ctx, "sh", side_effect=child), patch.object(seeded, "seeded_negation", side_effect=negation), \
             patch.object(seeded, "seeded_edl", return_value={"caught": True}), \
             patch.object(seeded, "seeded_name", return_value={"caught": True}), \
             patch.object(timing, "transcribe_timed", side_effect=transcribed):
            parts = d6.rerun_parts(self.ctx, ["v1"])
        self.assertTrue(all(ok for _, ok, _ in parts), parts)
        self.assertEqual(self.ctx.json(d6.daylib.rel("v1", "edl.json"))["words"][0]["w"], "ready")

    def test_closed_privacy_bookkeeping_requires_verified_approval_and_still_waits(self):
        from contextlib import ExitStack
        for v in ("v1", "v2"):
            self.write(d6.daylib.rel(v, "manifest.json"), {})
        self.write("assets/raw/day-01/source.json", {"kind": "internal_rehearsal"})
        self.write(f"{d6.daylib.DAY}/seeded-tests.json", {"all_caught": True, "tests": [
            {"id": k, "caught": True} for k in ("negation", "edl_negation", "secret", "name")]})
        for status, pending, waiting in (("closed", [], True), ("done", [], True),
                                         ("closed", ["approval not verified"], False),
                                         ("pending", ["approval not verified"], True)):
            with self.subTest(status=status, pending=pending), ExitStack() as stack:
                self.write(f"{d6.daylib.DAY}/human-open.json", {"items": [{"id": "D6.human_tick", "status": status}]})
                stack.enter_context(patch.object(d6, "versions", return_value=["v1", "v2"]))
                for name in ("qc_part", "trace_part", "redaction_part"):
                    stack.enter_context(patch.object(d6, name, return_value=(name, True, "measured")))
                stack.enter_context(patch.object(d6.checklib, "manifest_part", return_value=("manifest", True, "hashed")))
                stack.enter_context(patch.object(d6, "scan_version", return_value=([("scan", True, "measured")], 1, [])))
                for name in ("rule_parts", "transcript_diff_parts", "rerun_parts"):
                    stack.enter_context(patch.object(d6, name, return_value=[(name, True, "measured")]))
                stack.enter_context(patch.object(d6, "ocr_png", side_effect=["contact@example.com", "clean"]))
                stack.enter_context(patch.object(d6, "png_size", return_value=(10, 10)))
                stack.enter_context(patch.object(d6, "privacy_pending", return_value=pending))
                result = d6.run(self.ctx)
            self.assertFalse(result["passed"])
            self.assertEqual(bool(result.get("waiting_on_person")), waiting, result)


    def test_shrunk_take_boundaries_cannot_hide_lost_edge_words(self):
        for edge, word in (("start", "never"), ("start", "today"), ("end", "never"), ("end", "tonight")):
            with self.subTest(edge=edge, word=word), tempfile.TemporaryDirectory(dir=self.root) as work:
                orig = self.footage()
                orig[0 if edge == "start" else -1]["w"] = word
                damaged = orig[1:] if edge == "start" else orig[:-1]
                start, end = (damaged[0]["s"], 9) if edge == "start" else (0, damaged[-1]["e"])
                self.write(d6.daylib.rel("v1", "inputs.json"), {"picked_takes": {"t1": {"s": start, "e": end}}})
                self.write(d6.daylib.rel("v1", "edl.json"), {
                    "segments": [{"src_in": start, "src_out": end, "take": "t1"}], "words": damaged})
                with self.transcription([orig, damaged]):
                    parts = d6.transcript_diff_parts(self.ctx, "v1", Path(work))
                self.assertFalse(all(ok for _, ok, _ in parts), parts)

    def test_edge_content_removal_with_complete_take_and_decision_passes(self):
        orig = self.footage()
        self.write(d6.daylib.rel("v1", "edl.json"), {
            "segments": [{"src_in": orig[1]["s"], "src_out": 9, "take": "t1"}], "words": orig[1:],
            "removed": [{"take": "t1", "words": [dict(orig[0], decision="remove opening aside")]}]})
        with self.transcription([orig, orig[1:]]):
            parts = d6.transcript_diff_parts(self.ctx, "v1", self.root)
        self.assertTrue(all(ok for _, ok, _ in parts), parts)

    def test_policy_channels_cannot_form_a_name_across_speech_and_title(self):
        self.footage()
        self.write("05-brand/brand.json", {"name_candidates": ["Fieldwork Studio"], "name_approved": False})
        script = self.write("assets/raw/day-01/script.json", {"title": "Studio notes", "lines": []})
        manifest = self.ctx.json(d6.daylib.rel("v1", "manifest.json"))
        manifest["inputs"] = [dict(i, sha256=self.ctx.sha(script)) if i["role"] == "script" else i
                              for i in manifest["inputs"]]
        self.write(d6.daylib.rel("v1", "manifest.json"), manifest)
        parts = d6.rule_parts(self.ctx, "v1", [{"w": "we finished fieldwork"}], ["ordinary frame"])
        self.assertTrue(all(ok for _, ok, _ in parts), parts)

    def test_withheld_name_split_across_consecutive_text_in_each_channel_is_caught(self):
        for channel in ("speech", "title", "captions", "script", "VTT", "OCR"):
            with self.subTest(channel=channel):
                self.footage()
                self.write("05-brand/brand.json", {"name_candidates": ["Fieldwork Studio"], "name_approved": False})
                script = self.write("assets/raw/day-01/script.json", {
                    "title": "Fieldwork Studio" if channel == "title" else "Notes",
                    "lines": [{"text": w} for w in ("Fieldwork", "Studio")] if channel == "script" else []})
                manifest = self.ctx.json(d6.daylib.rel("v1", "manifest.json"))
                manifest["inputs"] = [dict(i, sha256=self.ctx.sha(script)) if i["role"] == "script" else i
                                      for i in manifest["inputs"]]
                self.write(d6.daylib.rel("v1", "manifest.json"), manifest)
                self.write(d6.daylib.rel("v1", "edl.json"), {
                    "words": [{"w": "Fieldwork"}, {"w": "Studio"}] if channel == "captions" else []})
                vtt = self.root / d6.daylib.rel("v1", "captions.vtt")
                vtt.write_text("WEBVTT\n\n1\n00:00:00.000 --> 00:00:01.000\nFieldwork\n\n"
                               "2\n00:00:01.000 --> 00:00:02.000\nStudio\n" if channel == "VTT" else "WEBVTT\n")
                heard = [{"w": "Fieldwork"}, {"w": "Studio"}] if channel == "speech" else []
                parts = d6.rule_parts(self.ctx, "v1", heard, ["Fieldwork Studio"] if channel == "OCR" else [])
                name_rule = next(p for p in parts if "rule 6 " in p[0])
                self.assertFalse(name_rule[1], parts)


if __name__ == "__main__":
    unittest.main()

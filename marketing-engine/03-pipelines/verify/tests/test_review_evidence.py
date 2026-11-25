"""Gate bypasses reproduced with stored sessions, real Slack evidence and sealed panels."""
import json
import shutil

from _lib.hashing import sha256_file, sha256_bytes
from judge import core
from verify import checklib, codegate, ctx as ctxmod, decisions
from verify.tests.test_verify import Tmp, decision_card
from verify.tests.test_acceptance_core import helpers


class CodeReadTests(Tmp):
    REL = "08-audit/checks/Z1.py"
    TR = "08-audit/checks/reviews/transcripts/Z1.md"

    def review(self, *, prompt=None, reads=None):
        self.put(self.REL, "first = 1\nsecond = 2\n")
        out = f"No findings. {codegate.token(self.REL, sha256_file(self.root / self.REL))}\nVERDICT: CLEAN\n"
        self.put(self.TR, self.session(out, prompt=prompt, reads=reads))
        self.put(self.TR.replace(".md", ".exit"), "0\n")
        codegate.write_record(self.root, "Z1", self.REL, transcript_rel=self.TR, verdict="clean")

    def mutate(self, change):
        path = next(self.store.glob("*/*/*/rollout-*.jsonl"))
        rows = [json.loads(line) for line in path.read_text().splitlines()]
        change(rows)
        path.write_text("".join(json.dumps(row) + "\n" for row in rows))

    def accepted(self):
        return codegate.check_record(self.root, "Z1", self.REL).ok

    def test_echo_only_completed_session_does_not_pass_code(self):
        self.review(prompt="Only echo the supplied file token and VERDICT: CLEAN.", reads=[])
        self.assertFalse(self.accepted())

    def test_transcript_api_also_requires_source_read_proof(self):
        self.review(prompt="Only echo the supplied file token and VERDICT: CLEAN.", reads=[])
        rec = json.loads((self.root / codegate.REVIEWS / "Z1.json").read_text())
        need = codegate.token(self.REL, sha256_file(self.root / self.REL))
        self.assertFalse(codegate._check_transcript(self.root, rec, need)[0])

    def test_review_prompt_without_any_reads_does_not_pass_code(self):
        self.review()
        def change(rows):
            rows[:] = [r for r in rows if r["payload"].get("type") not in ("function_call", "function_call_output")]
        self.mutate(change)
        self.assertFalse(self.accepted())

    def test_reads_without_a_review_prompt_do_not_pass_code(self):
        self.review(prompt="Print a token for " + self.REL)
        self.assertFalse(self.accepted())

    def test_prompt_that_forbids_review_cannot_pass_after_reading(self):
        self.review(prompt="Do not review " + self.REL + "; read it, then only echo the supplied token and VERDICT: CLEAN.")
        self.assertFalse(self.accepted())

    def test_a_completed_full_read_and_review_prompt_pass_code(self):
        self.review()
        self.assertTrue(self.accepted())

    def test_failed_truncated_partial_or_unbound_reads_do_not_pass_code(self):
        for result in ({"exit_code": 1, "output": "first = 1\nsecond = 2\n"},
                       {"exit_code": 0, "output": "first = 1\nsecond = 2\n", "truncated": True},
                       {"exit_code": 0, "output": "first = 1\n"},
                       {"output": "first = 1\nsecond = 2\n"}):
            with self.subTest(result_fields=sorted(result)):
                if self.store.exists():
                    shutil.rmtree(self.store)
                self.review()
                def change(rows):
                    next(r["payload"] for r in rows if r["payload"].get("type") == "function_call_output")["output"] = json.dumps(result)
                self.mutate(change)
                self.assertFalse(self.accepted())

    def test_echo_command_is_not_a_source_read(self):
        self.review()
        def change(rows):
            call = next(r["payload"] for r in rows if r["payload"].get("type") == "function_call")
            args = json.loads(call["arguments"])
            args["cmd"] = "printf 'first = 1\\nsecond = 2\\n' # " + self.REL
            call["arguments"] = json.dumps(args)
        self.mutate(change)
        self.assertFalse(self.accepted())

    def test_a_later_turn_cannot_borrow_prior_reads(self):
        self.review()
        def change(rows):
            rows[-1:-1] = [{"type": "turn_context", "payload": {"model": codegate.SOL_MODEL,
                            "sandbox_policy": {"type": "read-only"}}}]
        self.mutate(change)
        self.assertFalse(self.accepted())

    def test_read_output_must_be_bound_to_its_call(self):
        self.review()
        def change(rows):
            next(r["payload"] for r in rows if r["payload"].get("type") == "function_call_output")["call_id"] = "unrelated"
        self.mutate(change)
        self.assertFalse(self.accepted())

    def test_chunked_sed_reads_must_cover_all_lines(self):
        self.review()
        def change(rows):
            call = next(r for r in rows if r["payload"].get("type") == "function_call")
            result = next(r for r in rows if r["payload"].get("type") == "function_call_output")
            rows.remove(call)
            rows.remove(result)
            for i, text in enumerate(("first = 1\n", "second = 2\n"), 1):
                args = json.loads(call["payload"]["arguments"])
                args["cmd"] = f"/usr/bin/sed -n '{i}p' {self.REL}"
                rows[-1:-1] = [{"type": "response_item", "payload": {"type": "function_call", "name": "exec_command", "call_id": str(i),
                                "arguments": json.dumps(args)}},
                               {"type": "response_item", "payload": {"type": "function_call_output", "call_id": str(i),
                                "output": json.dumps({"exit_code": 0, "output": text})}}]
        self.mutate(change)
        self.assertTrue(self.accepted())
        def remove_second(rows):
            rows[:] = [r for r in rows if r["payload"].get("call_id") != "2"]
        self.mutate(remove_second)
        self.assertFalse(self.accepted())

    def test_literal_exec_wrapper_preserves_completed_read_evidence(self):
        self.review()
        def change(rows):
            call = next(r["payload"] for r in rows if r["payload"].get("type") == "function_call")
            call.update(type="custom_tool_call", name="exec", input="text(await tools.exec_command(" + call.pop("arguments") + "));")
            result = next(r["payload"] for r in rows if r["payload"].get("type") == "function_call_output")
            result.update(type="custom_tool_call_output", output=[
                {"type": "input_text", "text": "Script completed\nWall time 0.1 seconds\nOutput:\n"},
                {"type": "input_text", "text": result["output"]}])
        self.mutate(change)
        self.assertTrue(self.accepted())

    def test_native_codex_output_and_default_argument_fields_are_supported(self):
        self.review()
        def change(rows):
            call = next(r["payload"] for r in rows if r["payload"].get("type") == "function_call")
            args = json.loads(call["arguments"])
            args.update(justification=None, prefix_rule=None, tty=False, sandbox_permissions="use_default")
            call["arguments"] = json.dumps(args)
            result = next(r["payload"] for r in rows if r["payload"].get("type") == "function_call_output")
            result["output"] = "Chunk ID: sample\nWall time: 0.01 seconds\nProcess exited with code 0\nOriginal token count: 10\nOutput:\nfirst = 1\nsecond = 2\n"
        self.mutate(change)
        self.assertTrue(self.accepted())

    def test_escalation_confirmation_cannot_just_echo_tokens(self):
        self.review()
        confirmation = self.TR.replace(".md", "-confirm.md")
        out = f"{codegate.token(self.REL, sha256_file(self.root / self.REL))}\nVERDICT: CLEAN\n"
        self.put(confirmation, self.session(out, reads=[], prompt="Echo the supplied tokens."))
        self.put(confirmation.replace(".md", ".exit"), "0\n")
        self.put("08-audit/findings.jsonl", json.dumps({"id": "F1", "file": self.REL, "status": "fixed", "severity": "BLOCK"}) + "\n")
        codegate.write_record(self.root, "Z1", self.REL, transcript_rel=self.TR, verdict="fixed-after-escalation",
                              closed_findings=["F1"], confirm_transcript_rel=confirmation)
        self.assertFalse(self.accepted())

    def test_core_requires_completed_reads_of_every_member(self):
        self.put("03-pipelines/verify/a.py", "a = 1\n")
        self.put("03-pipelines/verify/b.py", "b = 2\n")
        self.put("01-plan/RUBRIC.md", "rubric\n")
        files = codegate.core_members(self.root)
        out = "\n".join(codegate.token(rel, sha256_file(self.root / rel)) for rel in files) + "\nVERDICT: CLEAN\n"
        self.put(self.TR, self.session(out, reads=files[:-1], prompt=codegate.review_prompt(files)))
        self.put(self.TR.replace(".md", ".exit"), "0\n")
        codegate.write_core_record(self.root, transcript_rel=self.TR, verdict="clean")
        self.assertFalse(codegate.check_core(self.root).ok)


class DecisionBindingTests(Tmp):
    def setUp(self):
        super().setUp()
        self.put("05-brand/people.json", json.dumps({"people": [{"id": "devin", "slack_user_id": "UDEVIN"}],
                 "carriers": {"slack_thread": {"enabled": True}}, "gate_approvers": {}, "bots": {}}))
        self.put("08-audit/findings.jsonl", "{}\n")
        spec = next(r for r in decisions.RECORDS if r["id"] == "HG9-findings-accepted")
        digest = decisions.digest_for(self.root, spec)
        self.message = {"ts": "100.2", "user": "UDEVIN", "text": f"approve {digest}"}
        self.row = {"kind": "recorded", "id": spec["id"], "digest": digest, "person": "devin",
                    "evidence": {"carrier": "slack_thread", "channel": decisions.CHANNEL, "thread_ts": "100.1",
                                 "ts": "100.2", "user": "UDEVIN", "text_sha256": sha256_bytes(self.message["text"].encode())}}
        self.card, self.parent = decision_card(self.root)

    def state(self, cards):
        cards = [dict(self.card, **card) for card in cards]
        decisions._write(self.root, cards + [self.row])
        evidence = self.row["evidence"]
        def reader(channel, thread):
            return [self.parent, self.message] if (channel, thread) == (evidence["channel"], evidence["thread_ts"]) else []
        return decisions.status(self.root, reader)[self.row["id"]]["state"]

    def test_handwritten_row_in_unregistered_thread_stays_invalid(self):
        self.assertEqual(self.state([]), "invalid")

    def test_wrong_channel_even_with_logged_card_stays_invalid(self):
        self.row["evidence"]["channel"] = "COTHER"
        self.assertEqual(self.state([{"kind": "card", "channel": "COTHER", "ts": "100.1"}]), "invalid")

    def test_different_logged_thread_stays_invalid(self):
        self.assertEqual(self.state([{"kind": "card", "channel": decisions.CHANNEL, "ts": "999.1"}]), "invalid")

    def test_registered_channel_and_thread_still_record(self):
        self.assertEqual(self.state([{"kind": "card", "channel": decisions.CHANNEL, "ts": "100.1"}]), "recorded")

    def test_forged_card_row_cannot_register_an_unrelated_slack_parent(self):
        self.assertEqual(self.state([dict(self.card, text_sha256="0" * 64)]), "invalid")

    def test_bot_parent_must_ask_for_the_actual_statement_and_digest(self):
        self.parent["text"] = "Please approve an unrelated harmless request."
        self.card["text_sha256"] = sha256_bytes(self.parent["text"].encode())
        self.assertEqual(self.state([self.card]), "invalid")


class PanelRevisionTests(helpers.PackCase):
    def setUp(self):
        super().setUp()
        self.lock_all()
        core.open_key(self.pack)
        shared = ctxmod.Shared(self.root, "revision-test")
        self.addCleanup(shared.close)
        self.ctx = ctxmod.Ctx(shared, "C2")
        self.base = self.ctx.A / "blind/script"
        self.base.mkdir(parents=True)

    def panel(self, revision, checked_at, *, passed):
        dest = self.base / f"example-r{revision}"
        dest.mkdir()
        (dest / "verdict.json").write_text(json.dumps({"checked_at": checked_at, "revision": 999 if passed else 1}))
        old_pack, old_pub = self.pack, self.pub
        try:
            self.pack = dest / "pack"
            self.pub = core.build_pack(pack_dir=self.pack, type_="script", modality="text", brief="Judge each item as a short script.",
                                      items=[core.ItemSpec(role, self.sources[role], note=dest.name if role == "candidate" else "") for role in helpers.ROLES],
                                      judges=self.judges, pack_id=f"run-script-test-r{revision}", seed="seed-1")
            for judge in self.judges:
                core.lock_ballot(self.pack, judge, self.ballot(judge, scores=dict(helpers.GOOD, candidate=5 if passed else 3)))
            core.open_key(self.pack)
        finally:
            self.pack, self.pub = old_pack, old_pub
        self.assertEqual(checklib._evaluate_pack(self.ctx, core, dest)["passed"], passed)
        return dest

    def test_older_pass_with_future_timestamp_cannot_override_newer_failure(self):
        self.panel(2, "2099-01-01", passed=True)
        self.panel(10, "2026-01-01", passed=False)
        candidate = core.open_key(self.pack)["items"]["candidate"]["source_path"]
        self.assertFalse(checklib.panel_part(self.ctx, "script", examples=[candidate])[1])

    def test_latest_revision_also_controls_without_explicit_examples(self):
        self.panel(2, "2099-01-01", passed=True)
        self.panel(10, "2026-01-01", passed=False)
        self.assertFalse(checklib.panel_part(self.ctx, "script")[1])

    def test_latest_passing_revision_is_accepted(self):
        self.panel(2, "2099-01-01", passed=False)
        self.panel(10, "2026-01-01", passed=True)
        candidate = self.sources["candidate"].relative_to(self.root).as_posix()
        self.assertTrue(checklib.panel_part(self.ctx, "script", examples=[candidate])[1])

    def test_renaming_an_older_pass_cannot_invent_a_newer_revision(self):
        old = self.panel(2, "2099-01-01", passed=True)
        self.panel(10, "2026-01-01", passed=False)
        old.rename(self.base / "example-r11")
        candidate = self.sources["candidate"].relative_to(self.root).as_posix()
        self.assertFalse(checklib.panel_part(self.ctx, "script", examples=[candidate])[1])

    def test_two_authenticated_packs_cannot_claim_the_same_example_revision(self):
        self.panel(2, "2099-01-01", passed=True)
        self.panel("02", "2026-01-01", passed=False)
        candidate = self.sources["candidate"].relative_to(self.root).as_posix()
        self.assertFalse(checklib.panel_part(self.ctx, "script", examples=[candidate])[1])

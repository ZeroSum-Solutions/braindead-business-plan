"""Offline HG8 transport and CODE-gate regressions; never run the verifier."""
import importlib.util
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from _lib import models
from _lib.data import Store
from _lib.hashing import sha256_bytes
from script import lanes
from verify import codegate, runner
from verify.ctx import Cmd
from types import SimpleNamespace

spec = importlib.util.spec_from_file_location("hg8_replay_regressions", ENGINE / "08-audit/checks/HG8.py")
hg8 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg8)


def reply(request, response="recorded response", transport="model"):
    return {"transport": transport, "request": request, "response": response,
            "response_sha256": sha256_bytes(response.encode())}


def prompt(tag="1234abcd", facts="source fact", label="FACT PACK"):
    return f"Check these facts.\n<<DATA {label} {tag}>>\n{facts}\n<<END {label} {tag}>>\nReply as JSON."


class HG8ReplayRegressions(unittest.TestCase):
    def test_home_preserves_the_authenticated_external_session_store(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            home, scratch = base / "home", base / "replay"
            scratch.mkdir()
            sessions = home / ".codex/sessions/2026/11/20"
            sessions.mkdir(parents=True)
            sid = "00000000-0000-0000-0000-000000000001"
            final = "VERDICT: CLEAN"
            events = [
                {"type": "session_meta", "payload": {"id": sid}},
                {"type": "turn_context", "payload": {"model": codegate.SOL_MODEL,
                                                       "sandbox_policy": {"type": "read-only"}}},
                {"type": "event_msg", "payload": {"type": "task_complete", "last_agent_message": final}},
            ]
            (sessions / f"rollout-test-{sid}.jsonl").write_text("\n".join(map(json.dumps, events)))
            transcript = f"session id: {sid}\n\ncodex\n{final}"
            with patch.dict(os.environ, {"HOME": str(home)}, clear=False), \
                    patch("shutil.which", return_value="sandbox-exec"), \
                    patch.object(codegate, "_under_tests", return_value=False):
                argv, env = hg8.sandbox(scratch, ["python3", "-B"], scratch / "engine")
                with patch.dict(os.environ, env):
                    ok, reason = codegate._authenticate_session(transcript, scratch / "engine")
                self.assertTrue(ok, reason)
                self.assertEqual(env["HOME"], str(home))
                profile = Path(argv[2]).read_text()
                self.assertIn("(deny network*)", profile)
                self.assertIn("(deny file-write*)", profile)
                self.assertNotIn(str(home), profile)

    def test_only_a_matched_fence_nonce_may_change(self):
        request = {"argv": ["codex", "exec", "-m", lanes.SOL_MODEL, "-"], "stdin": prompt()}
        tape = [reply(request)]
        again = dict(request, stdin=prompt("abcdef12"))
        self.assertEqual(hg8.frozen_reply(tape, "model", again), "recorded response")
        for changed in (dict(again, stdin=prompt("abcdef12", facts="different source fact")),
                        dict(again, stdin=prompt("abcdef12", label="OTHER FACTS")),
                        dict(again, argv=["codex", "exec", "-m", "other-model", "-"]),
                        dict(again, stdin=prompt("abcdef12").replace("END FACT PACK abcdef12", "END FACT PACK 1234abcd")),
                        dict(again, stdin=prompt("abcdef12").replace("Check these facts.", "Changed instruction."))):
            with self.subTest(request=changed):
                with self.assertRaises(OSError):
                    hg8.frozen_reply(tape, "model", changed)

    def test_fence_shaped_source_text_is_not_normalised(self):
        facts = prompt("11223344")
        first = {"argv": ["claude"], "stdin": prompt(facts=facts)}
        changed = {"argv": ["claude"], "stdin": prompt("abcdef12", facts=prompt("aabbccdd"))}
        with self.assertRaises(OSError):
            hg8.frozen_reply([reply(first)], "model", changed)

    def test_incomplete_outer_fences_do_not_hide_changed_source_text(self):
        first = {"argv": ["claude"], "stdin": "<<DATA OUTER 1234abcd>>\n" + prompt()}
        changed = dict(first, stdin="<<DATA OUTER 1234abcd>>\n" + prompt("abcdef12"))
        with self.assertRaises(OSError):
            hg8.frozen_reply([reply(first)], "model", changed)

    def test_multiple_fences_keep_each_label_and_source_body(self):
        with patch("secrets.token_hex", side_effect=["1234abcd", "11223344", "abcdef12", "aabbccdd"]):
            first = lanes.fence("SCRIPT", "original script") + "\n" + lanes.fence("FACTS", "original facts")
            again = lanes.fence("SCRIPT", "original script") + "\n" + lanes.fence("FACTS", "original facts")
        request = {"argv": ["claude"], "stdin": first}
        tapes = [reply(request)]
        self.assertEqual(hg8.frozen_reply(tapes, "model", dict(request, stdin=again)), "recorded response")
        with self.assertRaises(OSError):
            hg8.frozen_reply(tapes, "model", dict(request, stdin=again.replace("original facts", "changed facts")))

    def test_ambiguous_or_corrupt_recordings_and_non_model_nonce_changes_fail(self):
        request = {"argv": ["claude"], "stdin": prompt()}
        tape = reply(request)
        for replies in ([tape, reply(dict(request, stdin=prompt("abcdef12")))],
                        [dict(tape, response="changed response")]):
            with self.subTest(replies=replies):
                with self.assertRaises(OSError):
                    hg8.frozen_reply(replies, "model", request)
        with self.assertRaises(OSError):
            hg8.frozen_reply([reply(prompt(), transport="jev")], "jev", prompt("abcdef12"))

    def test_all_model_runner_paths_use_replay_and_keep_adapter_policy(self):
        verdict = {"verdict": "pass", "claims_checked": [], "findings": []}
        response = json.dumps(verdict)
        tapes = []
        for backend, model, extra in (("claude", lanes.SONNET, []),
                                      ("codex", lanes.SOL_MODEL, ["--sandbox", "read-only"]),
                                      ("agy", lanes.CARBON_MODEL, []), ("grok", models.BACKENDS["grok"].default_model, [])):
            tapes.append(reply({"argv": models.BACKENDS[backend].build(model, extra), "stdin": prompt()}, response))
        call = hg8.replay_model_calls(tapes, models.call_model)
        with tempfile.TemporaryDirectory() as tmp, \
                patch.dict(os.environ, {"ZS_ENGINE_ROOT": tmp, "TMPDIR": tmp}), \
                patch.object(lanes, "_scratch", return_value=(Path(tmp), Path(tmp))), \
                patch.object(models, "call_model", call), \
                patch("subprocess.run", side_effect=AssertionError("live execution forbidden")):
            store = Store(Path(tmp))
            self.assertTrue(call("claude", prompt("abcdef12"), store=store).ok)
            self.assertEqual(lanes.sol_json(prompt("abcdef12"), step="review", handle=None), verdict)
            self.assertEqual(lanes.carbon_json(prompt("abcdef12"), step="review", handle=None), verdict)
            self.assertEqual(lanes.grok_json(prompt("abcdef12"), step="review", handle=None), verdict)
            never = lambda *a, **kw: self.fail("explicit live runner called")
            self.assertEqual(lanes.sol_json(prompt(), step="review", handle=None, runner=never), verdict)
            with self.assertRaises(models.ModelPolicyError):
                call("codex", prompt(), extra_args=["--config", "forbidden"], store=store)
            missing = call("claude", "unrecorded source facts", store=store)
            self.assertFalse(missing.ok)

    def test_missing_late_baselines_cannot_be_omitted_or_treated_as_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "engine"
            source = root / hg8.O
            source.mkdir(parents=True)
            (source / "source.txt").write_text("input")
            for folder in ("checks", "gate-tests", "reviews"):
                (root / "08-audit" / folder).mkdir(parents=True)
            score = {"would_pass_without_code_gate": False, "passed": False, "points": 0,
                     "status": "fail", "parts": [{"name": "rebuilt", "ok": False}]}
            ids = ["A1", "A2", "A3", *runner.LAST[1:]]
            baselines = {rid: dict(score) for rid in ids if rid not in runner.LAST}

            def command(argv, **kwargs):
                packet, report = map(Path, argv[-2:])
                self.assertEqual(set(json.loads(packet.read_text())["ids"]), set(ids))
                report.write_text(json.dumps({"parts": [["build", True, ""]],
                                               "rows": {rid: dict(score) for rid in ids}}))
                return Cmd(argv, 0, "", 0)

            ctx = SimpleNamespace(root=root, sh=command, sha=lambda p: None, jsonl=lambda p: [],
                                  shared=SimpleNamespace(results=baselines))
            with patch("shutil.which", return_value="sandbox-exec"):
                parts = hg8.full_replay(ctx, ids)
                self.assertFalse(parts[-1][1], parts)
                for rid in runner.LAST[1:]:
                    self.assertIn(rid, parts[-1][2])
                    baselines[rid] = dict(score)
                self.assertTrue(hg8.full_replay(ctx, ids)[-1][1])


if __name__ == "__main__":
    unittest.main()

"""I1: invocation-backed calibration, real model families and strict blind-text decoding."""
import codecs
import json
import shutil
import unittest
from unittest.mock import patch

import test_i1_acceptance as acceptance
from test_i1_acceptance import core, i1


class CalibrationInvocations(acceptance.CalibrationSources):
    def setUp(self):
        super().setUp()
        self.ballot_path = self.pack / "ballots/j1.json"
        self.locked = json.loads(self.ballot_path.read_text("utf-8"))
        self.locked["run_id"] = "calibration-call-1"
        self.relock()
        self.reply = self.pack / "ballots/j1.reply.txt"
        self.raw = json.dumps({k: self.locked[k] for k in ("items", "ranking")})
        self.reply.write_text(self.raw, encoding="utf-8")
        self.call = {"event": "model_call", "run_id": self.locked["run_id"], "pipeline": "judge",
                     "step": "score:j1", "models": [self.cfg["model"]], "rehearsal": False,
                     "status": "ok", "exit_code": 0,
                     "data": {"backend": self.cfg["backend"], "pack_id": self.history["pack_id"],
                              "pack_sha256": self.locked["pack_sha256"],
                              "output_sha256": core.sha256_file(self.reply), "output_chars": len(self.raw)}}
        self.calls = [self.call]

    def relock(self):
        self.write(self.ballot_path, self.locked)
        rows = core.ledger_read(self.pack)
        digest = core.sha256_json(self.locked)
        for row in rows:
            if row["event"] == "lock" and row["data"]["judge"] == "j1":
                row["data"].update(ballot_sha256=digest, mac=core._lock_mac(self.history["pack_id"], "j1", digest))
        previous = core.GENESIS
        for row in rows:
            row["prev"] = previous
            row["hash"] = core._entry_hash(row)
            previous = row["hash"]
        self.write(self.pack / "ledger.jsonl", "".join(json.dumps(r) + "\n" for r in rows))

    def recompute(self):
        self.write("data/runs.jsonl", "".join(json.dumps(r) + "\n" for r in self.calls))
        return super().recompute()

    def rejected(self):
        self.assertIsNone(self.recompute()[0])

    def test_authenticated_handwritten_ballot_without_invocation_fails(self):
        self.calls.clear()
        self.rejected()

    def test_authenticated_ballot_without_run_id_fails(self):
        self.locked.pop("run_id")
        self.relock()
        self.rejected()

    def test_failed_invocation_fails(self):
        self.call.update(status="failed", exit_code=1, error="Call failed")
        self.rejected()

    def test_nonzero_exit_with_ok_status_fails(self):
        self.call["exit_code"] = 1
        self.rejected()

    def test_error_with_ok_status_fails(self):
        self.call["error"] = "Call failed"
        self.rejected()

    def test_rehearsal_invocation_fails(self):
        self.call["rehearsal"] = True
        self.rejected()

    def test_rehearsal_history_fails(self):
        self.history["rehearsal"] = True
        self.rejected()

    def test_ambiguous_invocation_fails(self):
        self.calls.append(dict(self.call))
        self.rejected()

    def test_wrong_model_or_backend_or_judge_or_pipeline_fails(self):
        for field, value in (("models", ["another-model"]), ("step", "score:j2"), ("pipeline", "other")):
            with self.subTest(field=field):
                old = self.call[field]
                self.call[field] = value
                self.rejected()
                self.call[field] = old
        self.call["data"]["backend"] = "another-backend"
        self.rejected()

    def test_other_pack_or_input_digest_cannot_prove_this_calibration(self):
        for field in ("pack_id", "pack_sha256"):
            with self.subTest(field=field):
                old = self.call["data"][field]
                self.call["data"][field] = "another-pack"
                self.rejected()
                self.call["data"][field] = old

    def test_missing_pack_binding_fails(self):
        self.call["data"].pop("pack_sha256")
        self.rejected()

    def test_missing_full_raw_reply_fails(self):
        self.reply.unlink()
        self.rejected()

    def test_modified_raw_reply_fails(self):
        self.reply.write_text(self.raw + "\n", encoding="utf-8")
        self.rejected()

    def test_wrong_raw_reply_length_fails(self):
        self.call["data"]["output_chars"] += 1
        self.rejected()

    def test_refusal_in_successful_invocation_cannot_prove_ballot(self):
        self.reply.write_text("I could not read the items.", encoding="utf-8")
        self.call["data"].update(output_sha256=core.sha256_file(self.reply), output_chars=self.reply.stat().st_size)
        self.rejected()

    def test_raw_scores_or_ranking_must_match_authenticated_ballot(self):
        for field in ("items", "ranking"):
            with self.subTest(field=field):
                reply = json.loads(self.raw)
                if field == "items":
                    next(iter(reply["items"].values()))["scores"][core.DIMENSIONS[0]] = 3
                else:
                    reply["ranking"].reverse()
                text = json.dumps(reply)
                self.reply.write_text(text, encoding="utf-8")
                self.call["data"].update(output_sha256=core.sha256_file(self.reply), output_chars=len(text))
                self.rejected()


class FamilyIdentity(acceptance.I1Case):
    def script(self, registry):
        self.write("04-agents/judges/judges.json", {"judges": registry})
        base = "04-agents/judges/script"
        for filename, key in (("anchors.json", "anchors"), ("slop/slop.json", "controls")):
            self.write(f"{base}/{filename}", {key: [{"id": str(n)} for n in range(3)]})
        self.write(f"{base}/rubric.json", {"type": "script", "modality": "text"})
        self.write(f"{base}/calibration.json", {"active": list(registry), "modality": "text"})
        history = [{"schema": 2, "judge": j, "fingerprint": cfg, "type": "script", "valid": True,
                    "pack_id": f"pack-{n}", "pack": f"pack-{n}"} for j, cfg in registry.items() for n in range(3)]
        self.write(f"{base}/calibration-history.jsonl", "".join(json.dumps(h) + "\n" for h in history))
        # Isolate the family-counting sink; calibration evidence is exercised above without stubs.
        with patch.object(i1, "recompute_run", return_value=(True, "bound")), \
                patch.object(i1, "recompute_probe", return_value=(True, "bound")):
            return self.part("script:")

    def test_three_known_model_families_pass(self):
        registry = {"a": {"backend": "codex", "model": "gpt-6.1-sol", "family": "openai"},
                    "b": {"backend": "claude", "model": "claude-opus-5-5", "family": "anthropic"},
                    "c": {"backend": "agy", "model": "gemini-4-neon-medium", "family": "google"}}
        self.assertTrue(self.script(registry)["ok"])

    def test_three_aliases_of_one_model_cannot_claim_three_families(self):
        registry = {j: {"backend": "codex", "model": "gpt-6.1-sol", "family": family}
                    for j, family in (("a", "openai"), ("b", "anthropic"), ("c", "google"))}
        self.assertFalse(self.script(registry)["ok"])

    def test_unknown_models_cannot_establish_families(self):
        registry = {j: {"backend": "codex", "model": "unknown-model", "family": family}
                    for j, family in (("a", "openai"), ("b", "anthropic"), ("c", "google"))}
        self.assertFalse(self.script(registry)["ok"])

    def test_model_prefix_without_matching_backend_cannot_establish_families(self):
        registry = {"a": {"backend": "codex", "model": "gpt-6.1-sol", "family": "openai"},
                    "b": {"backend": "codex", "model": "claude-opus-5-5", "family": "anthropic"},
                    "c": {"backend": "codex", "model": "gemini-4-neon-medium", "family": "google"}}
        self.assertFalse(self.script(registry)["ok"])


class BlindTextEncoding(acceptance.I1Case):
    def lint(self, raw, name="note.txt"):
        shutil.rmtree(self.ctx.A / "blind", ignore_errors=True)
        return acceptance.ProbeAndLint.lint(self, name, raw)

    def test_unknown_extensions_cannot_hide_wide_vendor_names(self):
        for encoding in ("utf-16", "utf-32", "utf-32-le", "utf-32-be"):
            with self.subTest(encoding=encoding):
                self.assertFalse(self.lint("Made by OpenAI.".encode(encoding), "note.log")["ok"])

    def test_unknown_extensions_with_malformed_bom_text_fail_closed(self):
        self.assertFalse(self.lint(codecs.BOM_UTF32_LE + b"x", "note.log")["ok"])

    def test_media_extension_still_requires_valid_media_with_text_bom(self):
        self.assertFalse(self.lint("A plain note.".encode("utf-8-sig"), "image.jpg")["ok"])

    def test_vendor_names_fail_in_every_supported_encoding(self):
        for encoding in ("utf-8", "utf-8-sig", "utf-16", "utf-32"):
            with self.subTest(encoding=encoding):
                self.assertFalse(self.lint("Made by OpenAI.".encode(encoding))["ok"])
        for bom, encoding in ((codecs.BOM_UTF16_BE, "utf-16-be"), (codecs.BOM_UTF32_BE, "utf-32-be")):
            with self.subTest(encoding=encoding):
                self.assertFalse(self.lint(bom + "Made by OpenAI.".encode(encoding))["ok"])

    def test_clean_supported_text_passes(self):
        for encoding in ("utf-8", "utf-8-sig", "utf-16", "utf-32"):
            with self.subTest(encoding=encoding):
                self.assertTrue(self.lint("A plain note about a room.".encode(encoding))["ok"])
        for bom, encoding in ((codecs.BOM_UTF16_BE, "utf-16-be"), (codecs.BOM_UTF32_BE, "utf-32-be")):
            with self.subTest(encoding=encoding):
                self.assertTrue(self.lint(bom + "A plain note about a room.".encode(encoding))["ok"])

    def test_unsupported_malformed_and_bomless_wide_text_fail_closed(self):
        for raw in (b"A note\xff", b"caf\xe9", codecs.BOM_UTF16_LE + b"x", codecs.BOM_UTF32_LE + b"x",
                    "OpenAI".encode("utf-16-le"), "OpenAI".encode("utf-16-be"), b"A NUL\x00 note"):
            with self.subTest(raw=raw.hex()):
                self.assertFalse(self.lint(raw)["ok"])

    def test_plaintext_key_in_utf16_fails(self):
        self.assertFalse(self.lint('{"candidate_role": "anchor-1"}'.encode("utf-16"))["ok"])


if __name__ == "__main__":
    unittest.main()

"""I1 regressions for blind-pack boundaries and current failure drop records."""
import json
import unittest
from unittest.mock import patch

import test_i1_acceptance as acceptance
from test_i1_acceptance import core, i1


class BlindPackBoundaries(acceptance.I1Case):
    def setUp(self):
        super().setUp()
        self.pack = self.ctx.A / "blind/script/example/pack"
        self.judge_dir = self.pack / "judges/opus"
        self.visible = self.judge_dir / "items/A"
        for n in range(20):
            self.write(self.visible / f"note-{n}.txt", "A clean visible note.")

    def lint(self):
        return self.part("no judge-visible file")

    def test_clean_pack_passes(self):
        self.assertTrue(self.lint()["ok"])

    def test_directory_link_hides_bytes_from_digest_but_exposes_them_to_staging(self):
        from judge import panel
        source = self.root / "extra"
        self.write(source / "note.txt", "Made by OpenAI.")
        digest = core.pack_sha256(self.judge_dir)
        (self.visible / "linked").symlink_to(source, target_is_directory=True)
        self.assertEqual(core.pack_sha256(self.judge_dir), digest)
        staged, _ = panel.stage_judge_pack(self.pack, "opus", self.root)
        self.assertEqual((staged / "items/A/linked/note.txt").read_bytes(), (source / "note.txt").read_bytes())
        self.assertFalse(self.lint()["ok"])

    def test_directory_links_are_rejected_even_when_empty_or_in_excluded_folders(self):
        source = self.root / "empty"
        source.mkdir()
        for rel in ("extra", "judges/opus/items/A/extra", "sealed/extra", "ballots/extra"):
            with self.subTest(rel=rel):
                link = self.pack / rel
                link.parent.mkdir(parents=True, exist_ok=True)
                link.symlink_to(source, target_is_directory=True)
                self.assertFalse(self.lint()["ok"])
                link.unlink()

    def test_unknown_extension_plaintext_key_fails_in_every_decoded_encoding(self):
        text = '{"candidate_role": "anchor-1", "labels": {"A": "anchor-1"}}'
        for encoding in ("utf-8", "utf-8-sig", "utf-16", "utf-32", "utf-16-le", "utf-16-be", "utf-32-le", "utf-32-be"):
            with self.subTest(encoding=encoding):
                (self.visible / "note.log").write_bytes(text.encode(encoding))
                result = self.lint()
                self.assertFalse(result["ok"])
                self.assertIn("plaintext key", result["detail"])

    def test_root_sidecar_key_fails_without_changing_judge_folder_digest(self):
        digest = core.pack_sha256(self.judge_dir)
        self.write(self.pack / "note.log", '{"candidate_role": "anchor-1"}')
        self.assertEqual(core.pack_sha256(self.judge_dir), digest)
        self.assertFalse(self.lint()["ok"])

    def test_unknown_extension_key_filename_fails(self):
        self.write(self.visible / "key.log", "A clean visible note.")
        self.assertFalse(self.lint()["ok"])

    def test_decoded_media_metadata_cannot_hold_plaintext_key_fields(self):
        (self.visible / "image.jpg").write_bytes(b"image bytes")
        with patch.object(i1.checklib, "probe", return_value={"format": {"tags": {"candidate_role": "anchor-1"}}}):
            self.assertFalse(self.lint()["ok"])

    def test_clean_unknown_extension_still_passes(self):
        self.write(self.visible / "note.log", "A clean visible note.")
        self.assertTrue(self.lint()["ok"])


class CurrentDropRecords(acceptance.I1Case):
    def setUp(self):
        super().setUp()
        self.registry = {"a": {"backend": "codex", "model": "gpt-6.1-sol", "family": "openai"},
                         "b": {"backend": "claude", "model": "claude-opus-5-5", "family": "anthropic"},
                         "c": {"backend": "agy", "model": "gemini-4-carbon-high", "family": "google"},
                         "d": {"backend": "grok", "model": "grok-4", "family": "xai"}}
        self.base = "04-agents/judges/script"
        self.history = [{"schema": 2, "judge": j, "fingerprint": cfg, "type": "script", "valid": True,
                         "pack_id": f"pack-{j}-{n}", "pack": f"packs/{j}/{n}"}
                        for j, cfg in self.registry.items() for n in range(3)]
        self.history[-1]["valid"] = False
        self.probe_ok = True
        self.drop = []
        self.write("04-agents/judges/judges.json", {"judges": self.registry})
        self.write("04-agents/judges/modality.json", {"probe_id": "probe-current"})
        for filename, field in (("anchors.json", "anchors"), ("slop/slop.json", "controls")):
            self.write(f"{self.base}/{filename}", {field: [{"id": str(n)} for n in range(3)]})
        self.write(f"{self.base}/rubric.json", {"type": "script", "modality": "text"})
        self.write(f"{self.base}/calibration.json", {"active": ["a", "b", "c"], "modality": "text"})

    def result(self):
        self.write(f"{self.base}/calibration-history.jsonl", "".join(json.dumps(h) + "\n" for h in self.history))
        self.write("08-audit/judge-runs/dropped.jsonl", "".join(json.dumps(d) + "\n" for d in self.drop))
        # Exercise the drop-logging sink independently of calibration/probe evidence validation.
        with patch.object(i1, "recompute_run", side_effect=lambda ctx, core, sha, h, *a: (h["valid"], "bound")), \
                patch.object(i1, "recompute_probe", side_effect=lambda ctx, core, doc, calls, j, m, cfg:
                             (self.probe_ok if j == "d" and m == "text" else True, "bound")):
            return self.part("script:")

    def test_unrelated_historical_drop_cannot_cover_current_failure(self):
        self.drop = [{"judge": "d", "type": "script", "pack": "packs/old"}]
        self.assertFalse(self.result()["ok"])

    def test_drop_for_current_failed_pack_is_accepted(self):
        self.drop = [{"judge": "d", "type": "script", "pack": self.history[-1]["pack"]}]
        self.assertTrue(self.result()["ok"])

    def test_drop_for_a_passing_current_pack_cannot_cover_failure(self):
        self.drop = [{"judge": "d", "type": "script", "pack": self.history[-2]["pack"]}]
        self.assertFalse(self.result()["ok"])

    def test_each_failed_pack_in_current_window_needs_a_drop(self):
        self.history[-2]["valid"] = False
        self.drop = [{"judge": "d", "type": "script", "pack": self.history[-2]["pack"]}]
        self.assertFalse(self.result()["ok"])

    def test_all_current_failed_packs_logged_are_accepted(self):
        self.history[-2]["valid"] = False
        self.drop = [{"judge": "d", "type": "script", "pack": h["pack"]} for h in self.history[-2:]]
        self.assertTrue(self.result()["ok"])

    def test_other_judge_or_type_cannot_cover_failure(self):
        for judge, kind in (("a", "script"), ("d", "email")):
            with self.subTest(judge=judge, kind=kind):
                self.drop = [{"judge": judge, "type": kind, "pack": self.history[-1]["pack"]}]
                self.assertFalse(self.result()["ok"])

    def probe_rejection(self, probe_id, modality="text"):
        self.history[-1]["valid"] = True
        self.probe_ok = False
        self.drop = [{"judge": "d", "type": "script", "pack": None,
                      "why": [f"did not prove it accepts {modality} in probe {probe_id}"]}]

    def test_old_probe_drop_cannot_cover_current_rejection(self):
        self.probe_rejection("probe-old")
        self.assertFalse(self.result()["ok"])

    def test_current_probe_rejection_drop_is_accepted(self):
        self.probe_rejection("probe-current")
        self.assertTrue(self.result()["ok"])

    def test_other_modality_drop_cannot_cover_current_rejection(self):
        self.probe_rejection("probe-current", "frames")
        self.assertFalse(self.result()["ok"])


if __name__ == "__main__":
    unittest.main()

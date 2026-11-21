"""I1 gate regressions for ordinary openings, discovery, directory names and PNG chunks."""
import json
import shutil
import struct
import unittest
import zlib

import test_i1_acceptance as acceptance
from test_i1_acceptance import core, i1, pngmake, PackCase
import test_i1_history_and_prompts as history


class OrdinaryOpening(acceptance.I1Case):
    def setUp(self):
        super().setUp()
        self.pack = self.ctx.A / "blind/script/example/pack"
        self.judges = {"j1": "family-a", "j2": "family-b", "j3": "family-c"}
        items = [core.ItemSpec(role, self.write(f"sources/{n}.txt", "A plain room. The closing line describes a window.\n"))
                 for n, role in enumerate(core.ROLES_PACK)]
        self.pub = core.build_pack(pack_dir=self.pack, type_="script", modality="text", brief="Read each note.",
                                   items=items, judges=self.judges)
        self.sealed = core._unseal_key(json.loads((self.pack / "sealed/key.enc.json").read_text()), self.pub["pack_id"])

    def key(self):
        return self.sealed

    def lock(self, judges):
        for judge in judges:
            core.lock_ballot(self.pack, judge, PackCase.ballot(self, judge))

    def result(self):
        return self.part("every blind pack's ledger chain")

    def test_ordinary_pack_with_every_ballot_locked_passes(self):
        self.lock(self.judges)
        core.open_key(self.pack)
        self.assertTrue(self.result()["ok"])

    def test_narrowing_every_ordinary_judge_cannot_open_with_zero_locks(self):
        core.narrow_pack(self.pack, list(self.judges))
        core.open_key(self.pack, allow_narrowed=True)
        self.assertFalse(self.result()["ok"])

    def test_narrowing_one_ordinary_judge_cannot_excuse_its_missing_lock(self):
        self.lock(["j1", "j2"])
        core.narrow_pack(self.pack, ["j3"])
        core.open_key(self.pack, allow_narrowed=True)
        self.assertFalse(self.result()["ok"])

    def test_public_calibration_kind_cannot_override_sealed_ordinary_kind(self):
        core.narrow_pack(self.pack, list(self.judges))
        core.open_key(self.pack, allow_narrowed=True)
        self.write(self.pack / "pack.json", {**self.pub, "kind": "calibration"})
        self.assertFalse(self.result()["ok"])


class CalibrationDiscovery(history.CalibrationEvidence):
    def setUp(self):
        super().setUp()
        for number in range(3):
            self.make_pack(number)

    def test_unrelated_asset_pack_does_not_invalidate_calibration(self):
        self.write("assets/pack.json", {"name": "Reference assets"})
        self.assertTrue(self.result()["ok"])

    def test_authenticated_calibration_narrowing_remains_valid(self):
        self.make_pack(3, no_ballot="a")
        self.assertTrue(self.result(active=["b", "c", "d"])["ok"])

    def test_unrelated_malformed_or_nonobject_pack_does_not_invalidate_calibration(self):
        for n, value in enumerate(("{", "[]", '{"pack_id": []}')):
            self.write(f"assets/{n}/pack.json", value)
        self.assertTrue(self.result()["ok"])

    def test_invocation_linked_pack_with_no_judge_files_still_fails(self):
        pack = self.ctx.path(self.history[0]["pack"])
        shutil.rmtree(pack / "sealed")
        shutil.rmtree(pack / "judges")
        (pack / "ledger.jsonl").unlink()
        self.assertFalse(self.result()["ok"])

    def test_missing_public_pack_with_sealing_evidence_still_fails(self):
        self.ctx.path(self.history[0]["pack"]).joinpath("pack.json").unlink()
        self.assertFalse(self.result()["ok"])

    def test_unlinked_judge_pack_with_missing_sealed_key_still_fails(self):
        self.write("other/pack.json", {"pack_id": "calibration-missing"})
        (self.root / "other/judges").mkdir()
        self.assertFalse(self.result()["ok"])


class VisibleDirectories(acceptance.I1Case):
    def setUp(self):
        super().setUp()
        self.pack = self.ctx.A / "blind/script/example/pack"
        self.judge_dir = self.pack / "judges/opus"
        self.visible = self.judge_dir / "items/A"
        for n in range(20):
            self.write(self.visible / f"note-{n}.txt", "A clean visible note.")

    def lint(self):
        return self.part("no judge-visible file")

    def test_vendor_named_empty_directory_fails_without_changing_hash(self):
        digest = core.pack_sha256(self.judge_dir)
        (self.visible / "OpenAI").mkdir()
        self.assertEqual(core.pack_sha256(self.judge_dir), digest)
        self.assertFalse(self.lint()["ok"])

    def test_pipeline_lint_also_applies_to_empty_directories(self):
        (self.visible / "higgsfield").mkdir()
        self.assertFalse(self.lint()["ok"])

    def test_clean_empty_directory_and_judge_wrapper_name_pass(self):
        (self.visible / "references").mkdir()
        self.assertTrue(self.lint()["ok"])

    def test_internal_directory_names_are_not_shown(self):
        for name in ("sealed/OpenAI", "ballots/OpenAI"):
            (self.pack / name).mkdir(parents=True)
        self.assertTrue(self.lint()["ok"])


class PngChunks(acceptance.I1Case):
    lint = acceptance.ProbeAndLint.lint

    def chunk_result(self, kind, payload):
        data = pngmake.solid_png(self.root / "clean.png", 2, 2).read_bytes()
        chunk = struct.pack(">I", len(payload)) + kind + payload + struct.pack(">I", zlib.crc32(kind + payload))
        shutil.rmtree(self.ctx.A / "blind", ignore_errors=True)
        return self.lint("image.png", data[:33] + chunk + data[33:])

    def test_private_ancillary_attribution_fails(self):
        self.assertFalse(self.chunk_result(b"vpAg", b"Made by OpenAI.")["ok"])

    def test_compressed_private_ancillary_attribution_fails(self):
        self.assertFalse(self.chunk_result(b"vpAg", zlib.compress(b"Made by OpenAI."))["ok"])

    def test_unknown_chunk_without_attribution_is_not_assumed_safe(self):
        self.assertFalse(self.chunk_result(b"vpAg", b"A plain note.")["ok"])

    def test_safe_physical_and_colour_chunks_pass(self):
        for kind, payload in ((b"pHYs", struct.pack(">IIB", 3780, 3780, 1)),
                              (b"gAMA", struct.pack(">I", 45455)), (b"sRGB", b"\x00"),
                              (b"cICP", b"\x01\x01\x00\x01")):
            with self.subTest(kind=kind):
                self.assertTrue(self.chunk_result(kind, payload)["ok"])

    def test_attribution_appended_inside_safe_chunk_fails(self):
        self.assertFalse(self.chunk_result(b"pHYs", struct.pack(">IIB", 3780, 3780, 1) + b"Made by OpenAI.")["ok"])


if __name__ == "__main__":
    unittest.main()

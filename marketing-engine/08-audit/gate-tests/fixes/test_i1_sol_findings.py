"""I1: full calibration rosters, authenticated legacy inputs and real PNG bytes."""
import json
import shutil
import struct
import unittest
import zlib

import test_i1_acceptance as acceptance
from test_i1_acceptance import core, i1, pngmake


class CalibrationOpening(acceptance.CalibrationSources):

    def rebuild(self, *, fourth=False, narrow=None, late_lock=False, legacy=False):
        old = {r: self.ballot["items"][l] for l, r in self.labels.items()}
        shutil.rmtree(self.pack)
        roster = {"j1": "family-a", "j2": "family-b", "j3": "family-c", "j4": "family-d"}
        items = [core.ItemSpec(r, self.root / self.base / f"sources/{n}.txt", note=f"reference-{n} | study")
                 for n, r in enumerate(core.ROLES_CALIBRATION)]
        self.pub = core.build_pack(pack_dir=self.pack, type_="script", modality="text", brief="Read each note.",
                                   items=items, judges=roster, kind="calibration")
        self.key = core._unseal_key(json.loads((self.pack / "sealed/key.enc.json").read_text()), self.pub["pack_id"])
        if legacy:
            for field in ("judge_pack_sha256", "brief_sha256"):
                self.key.pop(field)
            blob = core.seal_key(self.key, self.pub["pack_id"])
            self.pub["key_commitment"] = blob["plain_sha256"]
            self.write(self.pack / "sealed/key.enc.json", blob)
            self.write(self.pack / "pack.json", self.pub)
            rows = core.ledger_read(self.pack)
            rows[0]["data"]["key_commitment"] = blob["plain_sha256"]
            self.rechain(rows)
        locked = roster if fourth and not late_lock else ["j1", "j2", "j3"]
        for j in locked:
            labels = self.key["labels"][j]
            body = {"items": {l: old[r] for l, r in labels.items()},
                    "ranking": sorted(labels, key=lambda l: labels[l]), "model": self.cfg["model"],
                    "inputs_consumed": {"modality": "text"}}
            core.lock_ballot(self.pack, j, body)
        if narrow == "before":
            core.narrow_pack(self.pack, ["j4"])
        if narrow == "forged":
            core.ledger_append(self.pack, "narrow", {"dropped_for_no_ballot": ["j4"]})
        # An attacker can publish the plaintext and rebuild the public chain after learning the key.
        self.write(self.pack / "sealed/key.opened.json", self.key)
        core.ledger_append(self.pack, "open", {"key_sha256": self.pub["key_commitment"], "locked": list(locked)})
        if narrow == "after":
            core.narrow_pack(self.pack, ["j4"])
        if late_lock:
            labels = self.key["labels"]["j4"]
            ballot = {"judge": "j4", "family": roster["j4"], "model": self.cfg["model"],
                      "pack_id": self.pub["pack_id"], "pack_sha256": self.pub["judge_pack_sha256"]["j4"],
                      "modality": "text", "inputs_consumed": {"modality": "text"},
                      "items": {l: old[r] for l, r in labels.items()}, "ranking": sorted(labels, key=lambda l: labels[l])}
            self.write(self.pack / "ballots/j4.json", ballot)
            digest = core.sha256_json(ballot)
            core.ledger_append(self.pack, "lock", {"judge": "j4", "ballot_sha256": digest,
                                                   "mac": core._lock_mac(self.pub["pack_id"], "j4", digest)})
        self.history["pack_id"] = self.pub["pack_id"]

    def rechain(self, rows):
        previous = core.GENESIS
        for n, row in enumerate(rows):
            row.update(seq=n, prev=previous)
            row["hash"] = core._entry_hash(row)
            previous = row["hash"]
        self.write(self.pack / "ledger.jsonl", "".join(json.dumps(r) + "\n" for r in rows))

    def update_public_folder_hash(self, judge):
        digest = core.pack_sha256(self.pack / "judges" / judge)
        self.pub["judge_pack_sha256"][judge] = digest
        self.write(self.pack / "pack.json", self.pub)
        rows = core.ledger_read(self.pack)
        rows[0]["data"]["judge_pack_sha256"][judge] = digest
        self.rechain(rows)

    def test_complete_four_judge_calibration_is_valid(self):
        self.rebuild(fourth=True)
        self.assertIs(self.recompute()[0], True)

    def test_opening_without_fourth_lock_invalidates_every_other_judge(self):
        self.rebuild()
        for j in ("j1", "j2", "j3"):
            result = i1.recompute_run(self.ctx, core, core.sha256_json, self.history, j,
                                      {x["id"] for x in self.anchors}, {x["id"] for x in self.slops})
            self.assertIsNone(result[0], j)

    def test_unsigned_narrowing_cannot_excuse_missing_lock(self):
        self.rebuild(narrow="forged")
        self.assertIsNone(self.recompute()[0])

    def test_authenticated_narrowing_before_opening_is_valid(self):
        self.rebuild(narrow="before")
        self.assertIs(self.recompute()[0], True)

    def test_authenticated_narrowing_after_opening_is_too_late(self):
        self.rebuild(narrow="after")
        self.assertIsNone(self.recompute()[0])

    def test_authenticated_fourth_lock_after_opening_is_too_late(self):
        self.rebuild(fourth=True, late_lock=True)
        self.assertIsNone(self.recompute()[0])

    def test_corrupt_other_judge_ballot_invalidates_calibration(self):
        self.rebuild(fourth=True)
        ballot = json.loads((self.pack / "ballots/j4.json").read_text())
        ballot["model"] = "a different model"
        self.write(self.pack / "ballots/j4.json", ballot)
        self.assertIsNone(self.recompute()[0])

    def test_unchanged_legacy_pack_still_passes(self):
        self.rebuild(fourth=True, legacy=True)
        self.assertIs(self.recompute()[0], True)

    def test_rechained_legacy_input_cannot_replace_authenticated_ballot_folder_hash(self):
        self.rebuild(fourth=True, legacy=True)
        p = self.pack / "judges/j1/brief.md"
        p.write_text(p.read_text() + "\nA replaced instruction.")
        self.update_public_folder_hash("j1")
        self.assertIsNone(self.recompute()[0])

    def test_legacy_item_must_match_sealed_commitment_even_with_authenticated_folder_hash(self):
        self.rebuild(fourth=True, legacy=True)
        label = next(iter(self.key["labels"]["j1"]))
        p = self.pack / "judges/j1/items" / label / "content.txt"
        p.write_text("A different opening. " + p.read_text())
        self.update_public_folder_hash("j1")
        ballot = json.loads((self.pack / "ballots/j1.json").read_text())
        ballot["pack_sha256"] = core.pack_sha256(self.pack / "judges/j1")
        self.write(self.pack / "ballots/j1.json", ballot)
        rows = core.ledger_read(self.pack)
        for row in rows:
            if row["event"] == "lock" and row["data"]["judge"] == "j1":
                digest = core.sha256_json(ballot)
                row["data"].update(ballot_sha256=digest, mac=core._lock_mac(self.pub["pack_id"], "j1", digest))
        self.rechain(rows)
        self.assertIsNone(self.recompute()[0])


class PngContents(acceptance.I1Case):
    lint = acceptance.ProbeAndLint.lint

    def png(self):
        return pngmake.solid_png(self.root / "clean.png", 2, 2).read_bytes()

    def test_clean_png_passes(self):
        self.assertTrue(self.lint("image.png", self.png())["ok"])

    def test_attribution_disguised_as_png_fails(self):
        self.assertFalse(self.lint("image.png", b"Made by OpenAI.")["ok"])

    def test_non_image_without_attribution_still_fails(self):
        self.assertFalse(self.lint("image.png", b"Just plain text.")["ok"])

    def test_png_signature_without_chunks_fails(self):
        self.assertFalse(self.lint("image.png", b"\x89PNG\r\n\x1a\n")["ok"])

    def test_truncated_png_fails(self):
        self.assertFalse(self.lint("image.png", self.png()[:-5])["ok"])

    def test_bad_crc_fails(self):
        data = bytearray(self.png())
        data[29] ^= 1
        self.assertFalse(self.lint("image.png", bytes(data))["ok"])

    def test_valid_chunks_with_undecodable_pixels_fail(self):
        data = self.png()
        pixels = b"invalid compressed pixels"
        chunk = struct.pack(">I", len(pixels)) + b"IDAT" + pixels + struct.pack(">I", zlib.crc32(b"IDAT" + pixels))
        self.assertFalse(self.lint("image.png", data[:33] + chunk + data[-12:])["ok"])

    def test_png_trailing_attribution_fails(self):
        self.assertFalse(self.lint("image.png", self.png() + b"Made by OpenAI.")["ok"])

    def test_png_metadata_still_fails(self):
        data = self.png()
        content = b"Comment\x00A visible note"
        chunk = struct.pack(">I", len(content)) + b"tEXt" + content + struct.pack(">I", zlib.crc32(b"tEXt" + content))
        self.assertFalse(self.lint("image.png", data[:-12] + chunk + data[-12:])["ok"])


class ProbeArtifacts(acceptance.I1Case):
    fixture = acceptance.BoundProbe.fixture
    result = acceptance.BoundProbe.result

    def test_missing_full_reply_is_not_replaced_by_excerpt(self):
        self.fixture()
        (self.evid / "replies/j1-text.txt").unlink()
        self.assertIsNone(self.result()[0])

    def test_missing_original_text_fixture_is_not_reconstructed(self):
        self.fixture()
        (self.evid / "note.txt").unlink()
        self.assertIsNone(self.result()[0])

    def test_missing_original_video_fixture_is_not_reconstructed(self):
        self.fixture("video")
        (self.evid / "clip.mp4").unlink()
        self.assertIsNone(self.result()[0])

    def test_public_fixture_digest_cannot_replace_invocation_binding(self):
        self.fixture()
        self.calls[0]["data"].pop("fixture_sha256")
        self.assertIsNone(self.result()[0])


if __name__ == "__main__":
    unittest.main()

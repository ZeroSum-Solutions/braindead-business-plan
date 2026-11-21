"""Footage index: copy never move, ids and hashes, rights and consent, original <-> current edit, tamper check."""
from __future__ import annotations

import json
import shutil
import subprocess
import unittest
from pathlib import Path

from _lib import assets, footage
from _lib.hashing import sha256_file
from _lib.tests.helpers import RootCase


def make_clip(path: Path, seconds: float = 1.0, size: str = "64x112", creation: str | None = None) -> None:
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"testsrc=duration={seconds}:size={size}:rate=10",
           "-f", "lavfi", "-i", f"sine=duration={seconds}", "-shortest", "-c:v", "libx264", "-c:a", "aac"]
    if creation:
        cmd += ["-metadata", f"creation_time={creation}"]
    subprocess.run(cmd + [str(path)], check=True)


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "ffmpeg is required")
class TestFootage(RootCase):
    def setUp(self) -> None:
        super().setUp()
        self.src = self.root / "src"
        self.src.mkdir()
        # 03:30 UTC on the 18th is 19:30 on the 17th in Los Angeles
        make_clip(self.src / "IMG_1.MOV", creation="2026-11-18T03:30:09.000000Z")
        make_clip(self.src / "IMG_2.MOV", creation="2026-11-19T18:05:13.000000Z")
        # different lengths: the engine ids are content-addressed, so identical bytes would share one id
        make_clip(self.src / "edit-v1.mp4", 1.0)
        make_clip(self.src / "edit-v2.mp4", 1.5)
        make_clip(self.src / "edit-x.mp4", 2.0)
        person = lambda n, c: {"name": n, "role": "on camera", "consent": c, "note": ""}  # noqa: E731
        self.spec = {
            "schema": "footage-intake-v1", "owner": "ZS Agent Business", "recorded_by": "Devin",
            "timezone": "America/Los_Angeles", "source_dir": str(self.src),
            "clips": [
                {"stem": "IMG_1", "alias": "clip-IMG_1", "summary": "kickoff",
                 "people": [person("Devin", "owner"), person("Meagan", "pending")]},
                {"stem": "IMG_2", "alias": "clip-IMG_2", "summary": "solo", "people": [person("Devin", "owner")],
                 "claim_flags": ["money claim"]}],
            "edits": [
                {"alias": "edit-B-v1", "family": "B", "version": 1, "current": False, "title": "B v1",
                 "file": "edit-v1.mp4", "src_dir": str(self.src), "segments": [["IMG_1", 0, 0.5], ["IMG_2", 0, 0.5]]},
                {"alias": "edit-B-v2", "family": "B", "version": 2, "current": True, "title": "B v2",
                 "file": "edit-v2.mp4", "src_dir": str(self.src), "segments": [["IMG_1", 0, 0.5], ["IMG_2", 0, 0.5]]},
                {"alias": "edit-X", "family": "X", "version": 1, "current": True, "title": "X",
                 "file": "edit-x.mp4", "src_dir": str(self.src), "segments": [["IMG_2", 0.1, 0.9]]}]}
        self.spec_path = self.root / "spec.json"
        self.spec_path.write_text(json.dumps(self.spec))

    def run_intake(self) -> dict:
        return footage.intake(self.spec_path, store=self.store)

    def test_copies_never_moves_and_hashes_match(self):
        before = sha256_file(self.src / "IMG_1.MOV")
        self.run_intake()
        self.assertTrue((self.src / "IMG_1.MOV").is_file())           # the original is still where it was
        dst = self.root / "assets" / "raw" / "2026-11-17" / "IMG_1.MOV"   # local date, not the UTC date
        self.assertEqual(sha256_file(dst), before)
        self.assertTrue((self.root / "assets" / "raw" / "2026-11-19" / "IMG_2.MOV").is_file())

    def test_index_records_id_hash_date_probe_and_rights(self):
        self.run_intake()
        idx = json.loads((footage.out_dir(self.root) / "footage-index.json").read_text())
        c1 = next(c for c in idx["clips"] if c["alias"] == "clip-IMG_1")
        self.assertTrue(c1["id"].startswith("ast_"))
        self.assertEqual(c1["source_date"], "2026-11-17")
        self.assertEqual((c1["probe"]["width"], c1["probe"]["height"]), (64, 112))
        self.assertEqual(len(c1["sha256"]), 64)
        self.assertEqual(assets.find(c1["id"], root=self.root)["sha256"], c1["sha256"])    # engine asset row exists
        rights = json.loads((footage.out_dir(self.root) / "rights.json").read_text())["records"]
        r1 = next(r for r in rights if r["alias"] == "clip-IMG_1")
        r2 = next(r for r in rights if r["alias"] == "clip-IMG_2")
        self.assertFalse(r1["postable"])      # Meagan has not said yes
        self.assertTrue(r2["postable"])
        self.assertIn("ZS Agent Business", r1["licence"])
        self.assertEqual(r2["claim_flags"], ["money claim"])

    def test_show_original_returns_its_current_edit_and_marks_old_ones(self):
        self.run_intake()
        doc = footage.show("clip-IMG_1", self.root)
        self.assertEqual(doc["kind"], "original")
        self.assertEqual([e["alias"] for e in doc["current_edits"]], ["edit-B-v2"])
        self.assertEqual([e["alias"] for e in doc["older_edits"]], ["edit-B-v1"])
        self.assertEqual(doc["older_edits"][0]["superseded_by"], "edit-B-v2")
        self.assertFalse(doc["postable"])
        self.assertTrue(Path(doc["current_edits"][0]["path"]).is_file())
        # by engine id and by sha prefix
        self.assertEqual(footage.show(doc["original"]["id"], self.root)["original"]["alias"], "clip-IMG_1")
        self.assertEqual(footage.show(doc["original"]["sha256"][:12], self.root)["original"]["alias"], "clip-IMG_1")
        # IMG_2 sits in two families, so it has two current edits
        self.assertEqual(sorted(e["alias"] for e in footage.show("IMG_2", self.root)["current_edits"]),
                         ["edit-B-v2", "edit-X"])

    def test_show_edit_returns_its_originals_and_paths(self):
        self.run_intake()
        doc = footage.show("edit-B-v1", self.root)
        self.assertFalse(doc["edit"]["current"])
        self.assertEqual(doc["edit"]["superseded_by"], "edit-B-v2")
        self.assertEqual([o["alias"] for o in doc["originals"]], ["clip-IMG_1", "clip-IMG_2"])
        ps = footage.paths_for("clip-IMG_2", self.root)
        self.assertTrue(ps[0].endswith("assets/raw/2026-11-19/IMG_2.MOV"))
        self.assertTrue(all(Path(p).is_file() for p in ps))

    def test_unknown_key_is_an_error(self):
        self.run_intake()
        with self.assertRaises(footage.FootageError):
            footage.show("IMG_9999", self.root)

    def test_second_run_changes_nothing(self):
        self.run_intake()
        first = (footage.out_dir(self.root) / "footage-index.json").read_bytes()
        rows = self.store.count("assets")
        out = self.run_intake()
        self.assertEqual((footage.out_dir(self.root) / "footage-index.json").read_bytes(), first)
        self.assertEqual(self.store.count("assets"), rows)
        self.assertTrue(all("present" in a or "edit" in a for a in out["actions"]))

    def test_verify_passes_then_fails_on_a_changed_byte(self):
        self.run_intake()
        self.assertTrue(footage.verify(self.root)["ok"])
        f = self.root / "assets" / "raw" / "2026-11-17" / "IMG_1.MOV"
        data = bytearray(f.read_bytes())
        data[200] ^= 1
        f.write_bytes(bytes(data))
        rep = footage.verify(self.root)
        self.assertFalse(rep["ok"])
        self.assertEqual(rep["problems"][0]["alias"], "clip-IMG_1")

    def test_refuses_to_overwrite_different_bytes(self):
        self.run_intake()
        dst = self.root / "assets" / "raw" / "2026-11-17" / "IMG_1.MOV"
        dst.write_bytes(b"not the original")
        with self.assertRaises(footage.FootageError):
            self.run_intake()

    def test_spec_rules(self):
        bad = json.loads(json.dumps(self.spec))
        bad["edits"][0]["current"] = True                      # two current edits in family B
        p = self.root / "bad.json"
        p.write_text(json.dumps(bad))
        with self.assertRaises(footage.FootageError):
            footage.load_spec(p)
        bad = json.loads(json.dumps(self.spec))
        bad["clips"][0]["people"][1]["consent"] = "maybe"      # not a known consent state
        p.write_text(json.dumps(bad))
        with self.assertRaises(footage.FootageError):
            footage.load_spec(p)
        bad = json.loads(json.dumps(self.spec))
        bad["edits"][0]["segments"][0][0] = "IMG_404"          # unknown clip
        p.write_text(json.dumps(bad))
        with self.assertRaises(footage.FootageError):
            footage.load_spec(p)

    def test_missing_original_stops_before_writing_anything(self):
        (self.src / "IMG_2.MOV").unlink()
        with self.assertRaises(footage.FootageError):
            self.run_intake()
        self.assertFalse((footage.out_dir(self.root) / "footage-index.json").exists())


if __name__ == "__main__":
    unittest.main()

"""A3: manifests re-hash clean; one changed byte fails; an edited manifest fails; rights are required."""
from __future__ import annotations

import json
import unittest
from pathlib import Path

from _lib import assets, manifest
from _lib.tests.helpers import RootCase


def rights(**kw):
    base = dict(inputs=["input.txt"], source="our own file", licence="internal", scope="test only")
    base.update(kw)
    return manifest.rights_line(**base)


class TestManifest(RootCase):
    def _run_dir(self) -> Path:
        d = self.root / "07-outputs" / "run-1"
        d.mkdir(parents=True)
        (d / "input.txt").write_bytes(b"input bytes\n")
        (d / "final.mp4").write_bytes(bytes(range(256)) * 40)
        return d

    def _write(self, d: Path, **kw) -> Path:
        b = manifest.ManifestBuilder("unit", d, rights=kw.pop("rights", rights()), models=["claude-sonnet-5-5"],
                                     prompt_versions={"hook": "v3"}, tools={"ffmpeg": "9.0.2"}, **kw)
        b.add_input("input.txt", "source").add_output("final.mp4", "final")
        return b.write()

    def test_clean_manifest_verifies(self):
        d = self._run_dir()
        mp = self._write(d)
        doc = json.loads(mp.read_text())
        for key in ("run_id", "pipeline", "inputs", "outputs", "models", "prompt_versions", "tools",
                    "higgsfield", "ai_generated", "rights", "content_digest"):
            self.assertIn(key, doc)
        self.assertEqual(len(doc["outputs"][0]["sha256"]), 64)
        rep = manifest.verify(mp)
        self.assertTrue(rep.ok, rep.problems)
        self.assertEqual(rep.checked, 2)

    def test_one_changed_byte_fails(self):
        d = self._run_dir()
        mp = self._write(d)
        f = d / "final.mp4"
        data = bytearray(f.read_bytes())
        data[100] ^= 0x01
        f.write_bytes(bytes(data))
        rep = manifest.verify(mp)
        self.assertFalse(rep.ok)
        self.assertEqual(rep.problems[0]["problem"], "sha256 mismatch")
        self.assertEqual(rep.problems[0]["path"], "final.mp4")

    def test_changed_input_and_missing_file_fail(self):
        d = self._run_dir()
        mp = self._write(d)
        (d / "input.txt").write_bytes(b"input bytes!\n")
        (d / "final.mp4").unlink()
        rep = manifest.verify(mp)
        self.assertFalse(rep.ok)
        self.assertEqual({p["problem"] for p in rep.problems}, {"sha256 mismatch", "file missing"})

    def test_edited_manifest_fails(self):
        d = self._run_dir()
        mp = self._write(d)
        doc = json.loads(mp.read_text())
        doc["rights"]["licence"] = "CC0 (edited)"
        mp.write_text(json.dumps(doc))
        rep = manifest.verify(mp)
        self.assertFalse(rep.ok)
        self.assertIn("edited", rep.problems[0]["problem"])

    def test_rights_block_is_required_and_complete(self):
        d = self._run_dir()
        with self.assertRaises(manifest.ManifestError):
            manifest.ManifestBuilder("unit", d).write()
        with self.assertRaises(manifest.ManifestError):
            manifest.rights_line(inputs=[], source="s", licence="l", scope="x")
        with self.assertRaises(manifest.ManifestError):
            manifest.rights_line(inputs=["a"], source="s", licence=" ", scope="x")
        self.assertIn("no AI-generated material", manifest.rights_text(rights()))

    def test_listing_a_missing_file_is_refused(self):
        d = self._run_dir()
        with self.assertRaises(manifest.ManifestError):
            manifest.ManifestBuilder("unit", d, rights=rights()).add_output("nope.mp4")

    def test_banned_model_never_enters_a_manifest(self):
        d = self._run_dir()
        for bad in ("fable-5-1", "deepseek-v4-pro", "gpt-6-terra"):
            b = manifest.ManifestBuilder("unit", d, rights=rights(), models=[{"model": bad}])
            with self.assertRaises(manifest.ManifestError):
                b.write()

    def test_secret_like_text_is_refused(self):
        d = self._run_dir()
        fake = "sk-ant-" + "A1b2" * 8                      # built at run time so this file stays clean
        b = manifest.ManifestBuilder("unit", d, rights=rights(source=f"copied from {fake}"))
        with self.assertRaises(manifest.ManifestError):
            b.write()

    def test_higgsfield_job_marks_ai_generated(self):
        d = self._run_dir()
        b = manifest.ManifestBuilder("unit", d, rights=rights(ai_disclosure="Higgsfield video"))
        b.add_higgsfield("job_123", "seedance-2.0", 12.5, "a prompt", cost_probe="probe ok")
        doc = b.build()
        self.assertTrue(doc["ai_generated"])
        self.assertEqual(doc["higgsfield"][0]["job_id"], "job_123")

    def test_asset_id_inputs_resolve_through_the_index(self):
        f = self.root / "clip.bin"
        f.write_bytes(b"clip")
        rec = assets.register(f, source="own", licence="internal", rights_note="own clip", store=self.store)
        d = self._run_dir()
        b = manifest.ManifestBuilder("unit", d, rights=rights())
        b.add_asset_input(rec["id"], rec["sha256"], "clip").add_output("final.mp4")
        mp = b.write()
        idx = assets.load_index(self.root)
        self.assertTrue(manifest.verify(mp, asset_index=idx).ok)
        f.write_bytes(b"clip!")
        rep = manifest.verify(mp, asset_index=assets.load_index(self.root))
        self.assertFalse(rep.ok)


class TestAssets(RootCase):
    def test_register_is_content_addressed_and_needs_a_rights_line(self):
        f = self.root / "a.bin"
        f.write_bytes(b"abc")
        r1 = assets.register(f, source="own", licence="internal", rights_note="own", store=self.store)
        r2 = assets.register(f, source="own", licence="internal", rights_note="own", store=self.store)
        self.assertEqual(r1["id"], r2["id"])
        self.assertEqual(self.store.count("assets"), 1)
        with self.assertRaises(ValueError):
            assets.register(f, source="own", licence="", rights_note="own", store=self.store)
        self.assertEqual(assets.find(sha256=r1["sha256"], root=self.root)["id"], r1["id"])

    def test_index_rebuild_and_verify(self):
        f = self.root / "a.bin"
        f.write_bytes(b"abc")
        assets.register(f, source="own", licence="internal", rights_note="own", store=self.store)
        (self.root / "assets" / "INDEX.json").unlink()
        rep = assets.rebuild_index(self.store)
        self.assertEqual(rep["count"], 1)
        self.assertTrue(assets.verify_index(self.root)["ok"])
        f.write_bytes(b"abd")
        v = assets.verify_index(self.root)
        self.assertFalse(v["ok"])
        self.assertEqual(v["mismatched"], 1)


if __name__ == "__main__":
    unittest.main()

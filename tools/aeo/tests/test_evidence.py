import json
import os
import subprocess
import sys
import stat
import tempfile
import threading
import time
import unittest
from unittest import mock
from pathlib import Path

from tests import helpers  # noqa: F401
from zs_aeo import evidence

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHILD = """
import sys
from zs_aeo import evidence
p, tag, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
for i in range(n):
    evidence.append_line(p, {"who": tag, "i": i, "pad": "x" * 3000})
"""


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name).resolve() / "ev"
        self.env = {evidence.ENV_ROOT: str(self.root)}
        evidence.init(self.env)

    def run_(self):
        return evidence.open_run("prospects", "cell-a.example", "2026-12-01", self.env)

    def test_root_inside_git_repo_is_refused(self):
        repo = Path(self.tmp.name).resolve() / "repo"
        (repo / ".git").mkdir(parents=True)
        with self.assertRaises(evidence.EvidenceError):
            evidence.root({evidence.ENV_ROOT: str(repo / "sub" / "ev")})
        with self.assertRaises(evidence.EvidenceError):
            evidence.init({evidence.ENV_ROOT: str(repo / "ev")})
        self.assertFalse((repo / "ev").exists())

    def test_init_mode_and_layout(self):
        self.assertEqual(oct(self.root.stat().st_mode & 0o777), "0o700")
        for d in evidence.SUBDIRS:
            self.assertTrue((self.root / d).is_dir())
        self.assertEqual(json.loads((self.root / "config/studio.json").read_text())["gl"], "us")

    def test_write_append_seal_verify(self):
        r = self.run_()
        r.append({"q": 1})
        r.write("raw/a.txt", b"hello")
        r.write("shots/s.png", b"\x89PNG")
        m = r.seal()
        self.assertEqual(m["files"]["raw/a.txt"]["bytes"], 5)
        self.assertEqual(evidence.verify(r.path, self.root), [])
        self.assertTrue(r.sealed)

    def test_sealed_run_refuses_writes(self):
        r = self.run_()
        r.seal()
        with self.assertRaises(evidence.EvidenceError):
            r.write("raw/b.txt", b"x")
        with self.assertRaises(evidence.EvidenceError):
            r.append({"q": 2})

    def test_tamper_is_detected(self):
        r = self.run_()
        r.write("raw/a.txt", b"hello")
        r.seal()
        p = r.path / "raw/a.txt"
        os.chmod(p, 0o600)
        p.write_bytes(b"HELLO")
        self.assertEqual(evidence.verify(r.path, self.root), ["raw/a.txt: hash or size mismatch"])
        (r.path / "raw/extra.txt").write_bytes(b"z")
        self.assertIn("raw/extra.txt: not in manifest", evidence.verify(r.path, self.root))

    def test_bad_paths_and_names_refused(self):
        r = self.run_()
        for bad in ("../x", "/etc/x", "manifest.json"):
            with self.assertRaises(evidence.EvidenceError):
                r.write(bad, b"x")
        with self.assertRaises(evidence.EvidenceError):
            evidence.open_run("prospects", "../x", "2026-12-01", self.env)
        with self.assertRaises(evidence.EvidenceError):
            evidence.open_run("other", "a", "2026-12-01", self.env)

    def test_two_process_append(self):
        p = self.root / "outreach" / "race.jsonl"
        n = 150
        env = dict(os.environ, PYTHONPATH=PKG)
        procs = [subprocess.Popen([sys.executable, "-c", CHILD, str(p), tag, str(n)], env=env) for tag in ("A", "B")]
        for pr in procs:
            self.assertEqual(pr.wait(timeout=120), 0)
        rows = [json.loads(x) for x in p.read_text().splitlines()]
        self.assertEqual(len(rows), 2 * n)
        for tag in ("A", "B"):
            self.assertEqual([r["i"] for r in rows if r["who"] == tag], list(range(n)))

    def test_bad_names_dates_and_reserved_writes(self):
        for bad in ("a\n", "A", "a b"):
            with self.assertRaises(evidence.EvidenceError):
                evidence.open_run("prospects", bad, "2026-12-01", self.env)
        for bad in ("2026-13-45", "2026-12-01\n", "2026-2-1"):
            with self.assertRaises(evidence.EvidenceError):
                evidence.open_run("prospects", "ok", bad, self.env)
        r = self.run_()
        before = (r.path / "manifest.json").read_bytes()
        for bad in ("observations.jsonl", "OBSERVATIONS.JSONL", "RAW/a.txt", "raw/x.tmp", "raw/.hidden", "raw/.lock",
                    "raw", "other/a.txt", "raw/../observations.jsonl", ".lock", "manifest.json"):
            with self.assertRaises(evidence.EvidenceError, msg=bad):
                r.write(bad, b"x")
        self.assertEqual((r.path / "manifest.json").read_bytes(), before)
        self.assertEqual((r.path / "observations.jsonl").read_bytes(), b"")

    def test_seal_races_append_under_one_lock(self):
        r = self.run_()
        fd = os.open(r.path / ".lock", os.O_RDWR | os.O_CREAT, 0o600)
        import fcntl
        fcntl.flock(fd, fcntl.LOCK_EX)
        results = {}

        def do(name, fn):
            try:
                fn()
                results[name] = "ok"
            except evidence.EvidenceError as e:
                results[name] = str(e)

        ts = [threading.Thread(target=do, args=("seal", r.seal)),
              threading.Thread(target=do, args=("append", lambda: r.append({"q": 1})))]
        for t in ts:
            t.start()
        time.sleep(0.3)
        self.assertEqual(results, {})   # both wait on the run lock
        fcntl.flock(fd, fcntl.LOCK_UN)
        os.close(fd)
        for t in ts:
            t.join(10)
        self.assertEqual(evidence.verify(r.path, self.root), [])   # whichever won, the seal matches the log
        if results["append"] == "ok":
            self.assertIn(b'"q"', (r.path / "observations.jsonl").read_bytes())
        else:
            self.assertEqual((r.path / "observations.jsonl").read_bytes(), b"")

    def test_redirected_run_path_is_refused(self):
        outside = Path(self.tmp.name).resolve() / "elsewhere"
        outside.mkdir()
        with self.assertRaises(evidence.EvidenceError):
            evidence.Run(outside, self.root)
        link = self.root / "prospects" / "link"
        os.symlink(outside, link)
        with self.assertRaises(evidence.EvidenceError):
            evidence.Run(link, self.root)
        self.assertTrue(evidence.verify(outside, self.root))

    def test_git_guard_destination_bare_repo_and_env(self):
        r = self.run_()
        (r.path / "raw" / ".git").write_text("gitdir: /x")
        with self.assertRaises(evidence.EvidenceError):
            r.write("raw/a.txt", b"x")
        os.unlink(r.path / "raw" / ".git")
        bare = Path(self.tmp.name).resolve() / "bare"
        for d in ("objects", "refs"):
            (bare / d).mkdir(parents=True)
        (bare / "HEAD").write_text("ref: refs/heads/main\n")
        with self.assertRaises(evidence.EvidenceError):
            evidence.root({evidence.ENV_ROOT: str(bare / "ev")})
        for var in ("GIT_DIR", "GIT_WORK_TREE"):
            with self.assertRaises(evidence.EvidenceError):
                evidence.root({evidence.ENV_ROOT: str(self.root), var: "/somewhere"})
        with self.assertRaises(evidence.EvidenceError):
            evidence.Run(r.path, Path(self.tmp.name).resolve() / "repo2" / ".git")

    def test_explicit_paths_get_the_git_check(self):
        repo = Path(self.tmp.name).resolve() / "repo"
        (repo / ".git").mkdir(parents=True)
        with self.assertRaises(evidence.EvidenceError):
            evidence.check_root(repo / "ev")

    def test_malformed_manifests_fail_verify(self):
        r = self.run_()
        r.write("raw/a.txt", b"hi")
        r.seal()
        mp = r.path / "manifest.json"
        good = json.loads(mp.read_text())
        os.chmod(mp, 0o600)

        def put(m):
            mp.write_text(json.dumps(m))
            return evidence.verify(r.path, self.root)

        self.assertTrue(put({}))
        self.assertTrue(put({**good, "sealed": False}))   # a stripped seal is not a clean verify
        self.assertTrue(put({**good, "files": {"/etc/passwd": good["files"]["raw/a.txt"]}}))
        self.assertTrue(put({**good, "files": {"raw/../../x": good["files"]["raw/a.txt"]}}))
        self.assertTrue(put({**good, "files": {k: v for k, v in good["files"].items() if k != "raw/a.txt"}}))
        self.assertTrue(put({**good, "files": {**good["files"], "raw/a.txt": {"sha256": "zz", "bytes": 2}}}))
        mp.write_text("not json")
        self.assertTrue(evidence.verify(r.path, self.root))
        mp.write_text(json.dumps(good))
        self.assertEqual(evidence.verify(r.path, self.root), [])

    def test_unsealed_run_is_not_a_final_verify(self):
        r = self.run_()
        self.assertEqual(evidence.verify(r.path, self.root), ["run is not sealed"])
        self.assertEqual(evidence.verify(r.path, self.root, require_sealed=False), [])

    def test_seal_refuses_artifact_changed_after_write(self):
        r = self.run_()
        r.write("raw/a.txt", b"hello")
        (r.path / "raw" / "a.txt").write_bytes(b"HELLO")
        with self.assertRaises(evidence.EvidenceError):
            r.seal()
        self.assertFalse(r.sealed)

    def test_half_finished_seal_is_repaired_by_retry(self):
        r = self.run_()
        r.write("raw/a.txt", b"hello")
        with mock.patch("zs_aeo.evidence.atomic_write", side_effect=OSError("disk")):
            with self.assertRaises(OSError):
                r.seal()
        self.assertFalse(r.sealed)   # the flag is last
        r.seal()
        self.assertEqual(evidence.verify(r.path, self.root), [])

    def test_short_write_is_rolled_back(self):
        p = self.root / "queue" / "jobs.jsonl"
        evidence.append_line(p, {"a": 1})
        before = p.read_bytes()
        real = os.write

        def short(fd, data):
            return real(fd, data[: len(data) // 2])

        with mock.patch("zs_aeo.evidence.os.write", side_effect=short):
            with self.assertRaises(evidence.EvidenceError):
                evidence.append_line(p, {"b": 2})
        self.assertEqual(p.read_bytes(), before)

    def test_corrupt_ledger_line_is_reported(self):
        p = self.root / "queue" / "jobs.jsonl"
        p.write_text('{"a":1}\n{"b":\n')
        with self.assertRaises(evidence.EvidenceError):
            evidence.read_lines(p)

    def test_lock_timeout_raises_and_writes_nothing(self):
        import fcntl
        p = self.root / "queue" / "jobs.jsonl"
        fd = os.open(self.root / "queue" / ".lock", os.O_RDWR | os.O_CREAT, 0o600)
        fcntl.flock(fd, fcntl.LOCK_EX)
        try:
            with self.assertRaises(evidence.EvidenceError):
                evidence.append_line(p, {"a": 1}, timeout=0.2)
        finally:
            os.close(fd)
        self.assertFalse(p.exists())

    def test_one_lock_protocol_for_append_and_readers(self):
        r = self.run_()
        import fcntl
        fd = os.open(r.path / ".lock", os.O_RDWR | os.O_CREAT, 0o600)
        fcntl.flock(fd, fcntl.LOCK_EX)
        try:
            with self.assertRaises(evidence.EvidenceError):
                evidence.read_lines(r.path / "observations.jsonl", timeout=0.2)
            with self.assertRaises(evidence.EvidenceError):
                evidence.append_line(r.path / "observations.jsonl", {"q": 1}, timeout=0.2)
        finally:
            os.close(fd)

    def test_read_never_changes_modes(self):
        r = self.run_()
        r.append({"q": 1})
        r.seal()
        obs = r.path / "observations.jsonl"
        evidence.read_lines(obs)
        evidence.verify(r.path, self.root)
        self.assertEqual(stat.S_IMODE(obs.stat().st_mode), 0o400)
        self.assertEqual(stat.S_IMODE(r.path.stat().st_mode), 0o700)

    def test_modes_at_creation(self):
        r = self.run_()
        self.assertEqual(stat.S_IMODE(r.path.stat().st_mode), 0o700)
        self.assertEqual(stat.S_IMODE((r.path / "observations.jsonl").stat().st_mode), 0o600)
        self.assertEqual(stat.S_IMODE((r.path / "manifest.json").stat().st_mode), 0o600)

    def test_stray_tmp_is_reported_and_blocks_seal(self):
        r = self.run_()
        r.write("raw/a.txt", b"x")
        (r.path / "raw" / ".extra.tmp").write_bytes(b"junk")
        with self.assertRaises(evidence.EvidenceError):
            r.seal()
        os.unlink(r.path / "raw" / ".extra.tmp")
        r.seal()
        os.chmod(r.path / "raw", 0o700)
        (r.path / "raw" / ".payload.tmp").write_bytes(b"junk")
        self.assertTrue(evidence.verify(r.path, self.root))

    def test_git_metadata_inside_a_run_blocks_seal(self):
        r = self.run_()
        (r.path / "raw" / "sub" / ".git").mkdir(parents=True)
        with self.assertRaises(evidence.EvidenceError):
            r.seal()
        self.assertFalse(r.sealed)

    def test_symlink_in_run_blocks_seal_and_symlinked_run_is_refused(self):
        r = self.run_()
        victim = Path(self.tmp.name).resolve() / "victim.txt"
        victim.write_text("keep")
        os.chmod(victim, 0o644)
        os.symlink(victim, r.path / "raw" / "link.txt")
        with self.assertRaises(evidence.EvidenceError):
            r.seal()
        self.assertEqual(stat.S_IMODE(victim.stat().st_mode), 0o644)
        link = self.root / "prospects" / "runlink"
        os.symlink(r.path, link)
        with self.assertRaises(evidence.EvidenceError):
            evidence.Run(link, self.root)

    def test_root_symlink_is_refused(self):
        link = Path(self.tmp.name).resolve() / "rootlink"
        os.symlink(self.root, link)
        with self.assertRaises(evidence.EvidenceError):
            evidence.root({evidence.ENV_ROOT: str(link)})

    def test_verify_does_not_litter_a_non_run_folder(self):
        folder = self.root / "prospects"
        self.assertTrue(evidence.verify(folder, self.root))
        self.assertFalse((folder / ".lock").exists())

    def test_case_variant_collision_is_refused(self):
        r = self.run_()
        r.write("raw/A.txt", b"1")
        with self.assertRaises(evidence.EvidenceError):
            r.write("raw/a.txt", b"2")

    def test_symlinked_destinations_are_refused_everywhere(self):
        repo = Path(self.tmp.name).resolve() / "checkout"
        (repo / ".git").mkdir(parents=True)
        # open_run: a symlinked scope folder
        os.symlink(repo, self.root / "prospects" / "linked.example")
        with self.assertRaises(evidence.EvidenceError):
            evidence.open_run("prospects", "linked.example", "2026-12-01", self.env)
        self.assertEqual([p.name for p in repo.iterdir()], [".git"])
        # Run.write: raw/ replaced by a symlink into the checkout
        r = self.run_()
        os.rmdir(r.path / "raw")
        os.symlink(repo, r.path / "raw")
        with self.assertRaises(evidence.EvidenceError):
            r.write("raw/a.txt", b"x")
        self.assertEqual([p.name for p in repo.iterdir()], [".git"])
        # init: config/ is a symlink
        os.rename(self.root / "config", self.root / "config.bak")
        os.symlink(repo, self.root / "config")
        with self.assertRaises(evidence.EvidenceError):
            evidence.init(self.env)
        self.assertEqual([p.name for p in repo.iterdir()], [".git"])

    def test_inventory_catches_case_variants_tmp_dirs_and_bare_repos(self):
        for make in (lambda p: (p / "raw" / ".GIT").mkdir(),
                     lambda p: (p / "raw" / "x.TMP").write_bytes(b"x"),
                     lambda p: (p / "raw" / "d.tmp").mkdir(),
                     lambda p: [(p / "raw" / "bare" / d).mkdir(parents=True) for d in ("objects", "refs")]
                     + [(p / "raw" / "bare" / "HEAD").write_text("ref")]):
            r = self.run_()
            make(r.path)
            with self.assertRaises(evidence.EvidenceError):
                r.seal()
            self.assertFalse(r.sealed)

    def test_seal_validates_before_chmod(self):
        r = self.run_()
        r.write("raw/a.txt", b"x")
        with mock.patch("zs_aeo.evidence._check_manifest", side_effect=evidence.EvidenceError("bad")):
            with self.assertRaises(evidence.EvidenceError):
                r.seal()
        self.assertEqual(stat.S_IMODE((r.path / "raw" / "a.txt").stat().st_mode), 0o600)
        r.seal()
        self.assertEqual(stat.S_IMODE((r.path / "manifest.json").stat().st_mode), 0o400)

    def test_run_id_collision_retries(self):
        import uuid as _uuid
        taken = self.root / "prospects" / "cell-a.example" / "runs" / "2026-12-01" / "000000-cccccc"
        taken.mkdir(parents=True)
        (taken / "keep.txt").write_text("mine")
        calls = []
        real = _uuid.uuid4

        def fake():
            calls.append(1)
            return type("U", (), {"hex": "cccccc" + "0" * 26})() if len(calls) == 1 else real()

        with mock.patch("zs_aeo.evidence.uuid.uuid4", side_effect=fake), \
                mock.patch("zs_aeo.evidence.time.strftime", return_value="000000"):
            r = self.run_()
        self.assertNotEqual(r.path, taken)
        self.assertEqual((taken / "keep.txt").read_text(), "mine")

    def test_interrupt_during_append_is_rolled_back(self):
        p = self.root / "queue" / "jobs.jsonl"
        evidence.append_line(p, {"a": 1})
        before = p.read_bytes()
        with mock.patch("zs_aeo.evidence.os.fsync", side_effect=KeyboardInterrupt):
            with self.assertRaises(KeyboardInterrupt):
                evidence.append_line(p, {"b": 2})
        self.assertEqual(p.read_bytes(), before)

    def test_cli_verify_exit_codes(self):
        r = self.run_()
        r.write("raw/a.txt", b"hi")
        r.seal()
        env = dict(os.environ, PYTHONPATH=PKG, **self.env)
        ok = subprocess.run([sys.executable, "-m", "zs_aeo", "evidence", "verify", str(r.path)], env=env, capture_output=True, text=True)
        self.assertEqual(ok.returncode, 0, ok.stderr)
        os.chmod(r.path / "raw/a.txt", 0o600)
        (r.path / "raw/a.txt").write_bytes(b"no")
        bad = subprocess.run([sys.executable, "-m", "zs_aeo", "evidence", "verify", str(r.path)], env=env, capture_output=True, text=True)
        self.assertEqual(bad.returncode, 1)


if __name__ == "__main__":
    unittest.main()

import json
import os
import subprocess
import sys
import tempfile
import unittest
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
        self.assertEqual(evidence.verify(r.path), [])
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
        self.assertEqual(evidence.verify(r.path), ["raw/a.txt: hash or size mismatch"])
        (r.path / "raw/extra.txt").write_bytes(b"z")
        self.assertIn("raw/extra.txt: not in manifest", evidence.verify(r.path))

    def test_bad_paths_and_names_refused(self):
        r = self.run_()
        for bad in ("../x", "/etc/x", "manifest.json"):
            with self.assertRaises(evidence.EvidenceError):
                r.write(bad, b"x")
        with self.assertRaises(evidence.EvidenceError):
            evidence.open_run("prospects", "../x", "2026-12-01", self.env)
        with self.assertRaises(evidence.EvidenceError):
            evidence.open_run("other", "a", "2026-12-01", self.env)

    def test_lock_timeout_raises_and_writes_nothing(self):
        import fcntl
        p = self.root / "queue" / "jobs.jsonl"
        fd = os.open(p, os.O_RDWR | os.O_CREAT)
        fcntl.flock(fd, fcntl.LOCK_EX)
        try:
            with self.assertRaises(evidence.EvidenceError):
                evidence.append_line(p, {"a": 1}, timeout=0.2)
        finally:
            os.close(fd)
        self.assertEqual(p.read_text(), "")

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

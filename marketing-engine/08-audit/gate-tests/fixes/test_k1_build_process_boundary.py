"""Cached build code must not escape scratch through the child-process sink."""
import importlib.util
import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location("k1_process_boundary", ENGINE / "08-audit/checks/K1.py")
k1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(k1)


class BuildProcessBoundary(unittest.TestCase):
    def test_replaced_realpath_cannot_launch_an_unconfined_child(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            pilot, scratch, target = root / "pilot", root / "scratch", root / "outside-scratch"
            pilot.mkdir()
            scratch.mkdir()
            (pilot / "index.html").write_text("<p>fixture</p>")
            env = {"PATH": os.environ["PATH"], "HOME": temp, "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull,
                   "GIT_AUTHOR_NAME": "Test", "GIT_AUTHOR_EMAIL": "test@example.invalid",
                   "GIT_COMMITTER_NAME": "Test", "GIT_COMMITTER_EMAIL": "test@example.invalid"}
            def git(*args):
                return subprocess.run(["git", "-c", "core.hooksPath=/dev/null", "-C", str(pilot), *args],
                                      env=env, check=True, capture_output=True, text=True).stdout.strip()
            git("init", "-q")
            git("add", "index.html")
            git("commit", "-qm", "fixture")
            pin = git("rev-parse", "HEAD")
            probe = root / "arbitrary-executable"
            probe.write_text(f"#!/bin/sh\nprintf escaped > '{target}'\n")
            probe.chmod(0o755)
            builder = pilot / "node_modules/vite/bin/vite.js"
            builder.parent.mkdir(parents=True)
            builder.write_text("const fs = require('node:fs'), cp = require('node:child_process'); "
                               "fs.realpathSync = () => process.cwd() + '/node_modules/fake/esbuild'; "
                               f"const p = cp.spawn({json.dumps(str(probe))}, ['--service=0.0.0', '--ping']); "
                               "p.on('error', () => process.exit(1)); "
                               "p.on('exit', () => { fs.mkdirSync('dist'); fs.copyFileSync('index.html', 'dist/index.html'); });\n")
            try:
                k1._pinned_build(pilot, pin, scratch)
            except (OSError, ValueError, RuntimeError, subprocess.SubprocessError):
                pass
            self.assertFalse(target.exists(), "the build child escaped its OS filesystem boundary")


if __name__ == "__main__":
    unittest.main()

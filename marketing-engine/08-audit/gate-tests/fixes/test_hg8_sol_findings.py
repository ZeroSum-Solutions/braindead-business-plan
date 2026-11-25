"""HG8's scratch Git context and offline judgment sinks; never run the verifier."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify import checklib


def load(name):
    spec = importlib.util.spec_from_file_location("hg8_sol_" + name, ENGINE / "08-audit/checks" / (name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


hg8, f2 = load("HG8"), load("F2")


def tape(request, response):
    return {"transport": "jev", "request": request, "response": response,
            "response_sha256": hashlib.sha256(response.encode()).hexdigest()}


class HG8SolFindings(unittest.TestCase):
    def test_identical_validated_recordings_are_deduplicated(self):
        saved = tape("same request", "same response")
        self.assertEqual(hg8.frozen_reply([saved, dict(saved)], "jev", "same request"), "same response")

    def test_conflicting_or_corrupt_duplicates_fail_in_either_order(self):
        saved = tape("same request", "same response")
        for other in (tape("same request", "conflicting response"), dict(saved, response_sha256="0" * 64)):
            for recordings in ([saved, other], [other, saved]):
                with self.subTest(recordings=recordings), self.assertRaises(OSError):
                    hg8.frozen_reply(recordings, "jev", "same request")

    def test_scratch_preserves_all_refs_and_engine_history_prefix(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            repo = base / "repo"
            engine = repo / "nested/engine"
            engine.mkdir(parents=True)
            env = dict(os.environ, HOME=str(base), GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")

            def git(cwd, *args):
                return subprocess.run(["git", *args], cwd=cwd, env=env, check=True, capture_output=True, text=True).stdout

            git(repo, "init", "-q")
            (engine / "old.txt").write_text("historical engine input")
            (repo / "outside.txt").write_text("outside engine")
            git(repo, "add", ".")
            commit = ("-c", "user.name=HG8 Test", "-c", "user.email=hg8@example.invalid",
                      "-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null", "commit", "-qm")
            git(repo, *commit, "original")
            git(repo, "branch", "retained")
            (engine / "old.txt").unlink()
            (engine / "current.txt").write_text("current engine input")
            git(repo, "add", ".")
            git(repo, *commit, "replacement")
            linked = base / "linked"
            git(repo, "worktree", "add", "--detach", str(linked), "HEAD")
            for source in (engine, linked / "nested/engine"):
                with self.subTest(source=source):
                    copy = hg8.copy_engine(source, base / ("copy-" + source.parents[1].name))
                    args = ("rev-list", "--all", "--full-history", "--", ".")
                    self.assertEqual(git(copy, *args), git(source, *args))
                    self.assertEqual(git(copy, "rev-parse", "--show-prefix"), "nested/engine/\n")
                    self.assertEqual(git(copy, "rev-parse", "--is-shallow-repository"), "false\n")
                    self.assertEqual(git(copy, "ls-tree", "-rz", "retained", "--", "."),
                                     git(source, "ls-tree", "-rz", "retained", "--", "."))
                    self.assertFalse((copy / "old.txt").exists())
                    self.assertEqual((copy / "current.txt").read_text(), "current engine input")

    def test_shared_and_direct_image_transports_replay_only_matching_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            png = base / "regenerated.png"
            png.write_bytes(b"recorded image bytes")
            image = {"sha256": hashlib.sha256(png.read_bytes()).hexdigest()}
            questions = {"visible": {"type": "noul", "instructions": "Is the title visible?"}}
            request = {"state": {"frame": "test-frame"}, "questions": questions, "timeout": 90.0,
                       "images": {"test-frame": image}}
            response = json.dumps({"answers": {"visible": {"noul": 0.9}}})
            choice = {"ev": {"type": "choice", "criteria": {"true": "Title", "unreadable": "No event can be told from the cover."},
                             "instructions": "The image in state key frame is a small social video cover. Which option is the event or news the cover announces? Judge only from the words and numbers printed on it."}}
            direct_request = dict(request, questions=choice)
            direct_response = json.dumps({"answers": {"ev": {"choice": "true", "probabilities": {"true": 0.9, "unreadable": 0.1}}}})
            packet = base / "packet.json"
            packet.write_text(json.dumps({"replies": [tape(request, response), tape(direct_request, direct_response)]}))
            bindir = hg8.install_jev_replay(base, ENGINE, packet)
            with patch.dict(os.environ, {"PATH": str(bindir) + os.pathsep + os.environ.get("PATH", ""),
                                        "TMPDIR": str(base), "PYTHONDONTWRITEBYTECODE": "1"}):
                self.assertEqual(shutil.which("jev-decide"), str(bindir / "jev-decide"))
                self.assertEqual(checklib.jev_noul({"test-frame": png}, questions), {"visible": 0.9})
                self.assertEqual(f2.jev_choice("test-frame", png, {"true": "Title"}),
                                 ("true", {"true": 0.9, "unreadable": 0.1}))
                questions["visible"]["instructions"] = "Changed question"
                self.assertIsNone(checklib.jev_noul({"test-frame": png}, questions))
                png.write_bytes(b"changed image bytes")
                self.assertIsNone(f2.jev_choice("test-frame", png, {"true": "Title"}))
                self.assertTrue((base / "jev-replay-misses").is_file())

    def test_saved_paths_without_image_hashes_are_not_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            png = base / "frame.png"
            png.write_bytes(b"image bytes")
            request = {"state": {"frame": "test-frame"}, "questions": {"q": {"type": "noul"}},
                       "timeout": 90.0, "images": {"test-frame": str(png)}}
            packet = base / "packet.json"
            packet.write_text(json.dumps({"replies": [tape(json.dumps(request), '{"answers":{"q":{"noul":0.9}}}')] }))
            bindir = hg8.install_jev_replay(base, ENGINE, packet)
            result = subprocess.run([str(bindir / "jev-decide")], input=json.dumps(request), capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertTrue((base / "jev-replay-misses").is_file())


if __name__ == "__main__":
    unittest.main()

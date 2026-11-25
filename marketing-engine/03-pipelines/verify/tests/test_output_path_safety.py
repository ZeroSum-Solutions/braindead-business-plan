"""Verifier cleanup and index writes must stay in real directories under the engine."""
import argparse
import io
from contextlib import redirect_stderr, redirect_stdout
from unittest import mock

from _lib.tests.helpers import REAL_ROOT
from verify import cli, runner
from verify.tests.test_verify import Tmp


class OutputPathSafetyTests(Tmp):
    def setUp(self):
        super().setUp()
        self.engine = self.root / "workspace" / "engine"
        (self.engine / "07-outputs").mkdir(parents=True)

    def put_engine(self, rel, text="keep\n"):
        return self.put(str(self.engine.relative_to(self.root) / rel), text)

    def link_directory(self, rel, target):
        link = self.engine / rel
        link.parent.mkdir(parents=True, exist_ok=True)
        link.symlink_to(target, target_is_directory=True)

    def invoke(self, *arguments):
        parser = argparse.ArgumentParser()
        cli.register(parser)
        args = parser.parse_args(list(arguments))
        with mock.patch.object(cli, "_root", return_value=self.engine), \
                redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            return cli._main(args)

    def test_cleanup_rejects_symlinked_directories_before_deleting_anything(self):
        for rel in ("08-audit", "08-audit/acceptance-01", "08-audit/acceptance-01/checks",
                    "07-outputs", "07-outputs/acceptance-01"):
            for inside in (False, True):
                with self.subTest(rel=rel, target_inside_engine=inside):
                    target = self.engine / "unrelated" if inside else self.root / "unrelated"
                    target.mkdir(exist_ok=True)
                    sentinel = target / "unrelated.json"
                    sentinel.write_text("keep unrelated\n")
                    stale = self.put_engine("08-audit/acceptance-01/checks/A1.json", "keep stale\n")
                    directory = self.engine / rel
                    # Move the real directory aside so every case can verify all outputs survive rejection.
                    saved = directory.with_name(directory.name + "-saved")
                    if directory.exists():
                        directory.rename(saved)
                    saved_stale = saved / stale.relative_to(directory) if stale.is_relative_to(directory) else stale
                    self.link_directory(rel, target)
                    try:
                        with self.assertRaises(ValueError):
                            runner.clear_outputs(self.engine)
                        self.assertEqual(sentinel.read_text(), "keep unrelated\n")
                        self.assertEqual(saved_stale.read_text(), "keep stale\n")
                    finally:
                        directory.unlink()
                        if saved.exists():
                            saved.rename(directory)

    def test_full_run_rejects_a_checks_symlink_before_creating_outputs(self):
        self.put_engine("01-plan/RUBRIC.md", (REAL_ROOT / "01-plan/RUBRIC.md").read_text())
        target = self.root / "unrelated"
        target.mkdir()
        sentinel = target / "unrelated.json"
        sentinel.write_text("keep unrelated\n")
        self.link_directory("08-audit/acceptance-01/checks", target)
        with self.assertRaises(ValueError):
            runner.run_all(self.engine, offline=True, rebuild_db=False, index=False, say=lambda _: None)
        self.assertEqual(sentinel.read_text(), "keep unrelated\n")
        self.assertFalse((self.engine / "08-audit/verify").exists())

    def test_full_run_cli_reports_an_unsafe_directory_without_writing(self):
        self.put_engine("01-plan/RUBRIC.md", (REAL_ROOT / "01-plan/RUBRIC.md").read_text())
        target = self.root / "unrelated"
        target.mkdir()
        self.link_directory("08-audit/acceptance-01/checks", target)
        self.assertEqual(self.invoke("--run", "acceptance-01", "--all", "--offline", "--no-rebuild"), 2)
        self.assertEqual(list(target.iterdir()), [])
        self.assertFalse((self.engine / "08-audit/verify").exists())

    def test_cleanup_rejects_a_run_that_escapes_the_engine(self):
        target = self.root / "workspace/other"
        target.mkdir()
        sentinel = target / "score.json"
        sentinel.write_text("keep score\n")
        with self.assertRaises(ValueError):
            runner.clear_outputs(self.engine, "../../other")
        self.assertEqual(sentinel.read_text(), "keep score\n")

    def test_index_commands_reject_invalid_slugs_without_overwriting_files(self):
        target = self.root / "workspace/other"
        target.mkdir()
        saved = {target / name: "keep " + name for name in ("manifest.json", "review.html")}
        for command in (("index",), ("index-check",), ("index", "--check")):
            for name in ("../../other", str(target), "../other", "nested/run", "UPPER", "has space", "x" * 65, ""):
                with self.subTest(command=command, name=name):
                    for path, content in saved.items():
                        path.write_text(content)
                    rc = self.invoke(*command, "--run", name)
                    self.assertEqual({p: p.read_text() for p in saved}, saved)
                    self.assertEqual(rc, 2)
        self.assertEqual(list((self.engine / "07-outputs").iterdir()), [])

    def test_index_rejects_symlinked_destination_and_ancestors_before_writing(self):
        for rel in ("07-outputs/acceptance-01", "07-outputs"):
            with self.subTest(rel=rel):
                target = self.root / "unrelated"
                target.mkdir(exist_ok=True)
                destination = target / "acceptance-01" if rel == "07-outputs" else target
                destination.mkdir(exist_ok=True)
                saved = {destination / name: "keep " + name for name in ("manifest.json", "review.html")}
                for path, content in saved.items():
                    path.write_text(content)
                directory = self.engine / rel
                if directory.exists():
                    directory.rmdir()
                self.link_directory(rel, target)
                try:
                    rc = self.invoke("index", "--run", "acceptance-01")
                    self.assertEqual({p: p.read_text() for p in saved}, saved)
                    self.assertEqual(rc, 2)
                finally:
                    directory.unlink()

    def test_index_can_create_a_valid_named_run(self):
        self.put_engine("07-outputs/acceptance-02/example.txt", "example\n")
        self.put_engine("08-audit/acceptance-02/scorecard.md", "evidence\n")
        self.assertEqual(self.invoke("index", "--run", "acceptance-02"), 0)
        self.assertTrue((self.engine / "07-outputs/acceptance-02/manifest.json").is_file())
        self.assertTrue((self.engine / "07-outputs/acceptance-02/review.html").is_file())

"""J1 execution regressions with temporary plists and parse-only child probes."""
import importlib.util
import plistlib
import unittest
from dataclasses import replace
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("j1_execution_fixture", Path(__file__).with_name("test_j1_acceptance.py"))
fixture = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixture)
from ops import jobs

j1 = fixture.j1


class J1LoadedExecution(unittest.TestCase):
    def setUp(self):
        self.case = fixture.J1Acceptance("test_valid_evidence_control")
        self.addCleanup(self.case.doCleanups)
        self.case.setUp()
        self.case.enterContext(patch.object(j1, "_slack_history", return_value=({}, "offline test")))
        for job in j1.JOBS:
            self.live(job)

    def live(self, job="intel", *, changes=None, omit=(), extra="", fields=None):
        inst = self.case.home / "Library/LaunchAgents" / f"com.zs.zab.engine.{job}.plist"
        d = plistlib.loads(inst.read_bytes())
        env = {**d["EnvironmentVariables"], **(changes or {})}
        env = {k: v for k, v in env.items() if k not in omit}
        values = {"working directory": d["WorkingDirectory"], "stdout path": d["StandardOutPath"],
                  "stderr path": d["StandardErrorPath"], **(fields or {})}
        text = self.case.loaded(job, d, inst)
        text += "".join(f"\t{k} = {v}\n" for k, v in values.items())
        text += "\tenvironment = {\n" + "".join(f"\t\t{k} => {v}\n" for k, v in env.items()) + "\t}\n"
        self.case.live[job] = text + extra

    def part(self, prefix):
        return self.case.part(self.case.check(), prefix)["ok"]

    def intel_step(self, pipeline, args):
        job = jobs.get("intel")
        changed = replace(job, steps=(replace(job.steps[0], pipeline=pipeline, args=tuple(args)),))
        return patch.object(jobs, "JOBS", tuple(changed if j.name == "intel" else j for j in jobs.JOBS))

    def test_rendered_execution_control(self):
        self.assertTrue(self.part("launchctl print"))
        self.assertTrue(self.part("every step of every job"))

    def test_loaded_root_must_match_despite_correct_plists_argv_and_schedule(self):
        self.live(changes={"ZS_ENGINE_ROOT": str(self.case.root / "other-engine")})
        self.assertTrue(self.part("the installed plists"))
        self.assertFalse(self.part("launchctl print"))

    def test_loaded_environment_requires_every_rendered_value(self):
        for key in ("ZS_ENGINE_ROOT", "ZS_OPS_SCHEDULED", "HOME", "PATH", "LANG"):
            for changes, omit in (({key: "wrong"}, ()), ({}, (key,))):
                with self.subTest(key=key, missing=bool(omit)):
                    self.live(changes=changes, omit=omit)
                    self.assertFalse(self.part("launchctl print"))

    def test_loaded_execution_overrides_cannot_redirect_commands_or_state(self):
        for key in ("ZS_OPS_ENGINE_CMD", "ZS_OPS_ALERT_CMD", "ZS_OPS_STATE_DIR", "ZS_OPS_LOG_DIR",
                    "PYTHONPATH", "PYTHONHOME", "UV_PYTHON", "DYLD_INSERT_LIBRARIES"):
            for block in ("environment", "inherited environment", "default environment"):
                with self.subTest(key=key, block=block):
                    if block == "environment":
                        self.live(changes={key: "/unexpected"})
                    else:
                        self.live(extra=f"\t{block} = {{\n\t\t{key} => /unexpected\n\t}}\n")
                    self.assertFalse(self.part("launchctl print"))

    def test_launchd_metadata_and_shadowed_defaults_do_not_change_execution(self):
        self.live(changes={"OSLogRateLimit": "64", "XPC_SERVICE_NAME": "com.zs.zab.engine.intel"},
                  extra="\tdefault environment = {\n\t\tPATH => /usr/bin:/bin\n\t}\n"
                        "\tinherited environment = {\n\t\tHOME => /other-home\n\t}\n")
        self.assertTrue(self.part("launchctl print"))

    def test_loaded_working_directory_logs_and_root_directory_must_match(self):
        for field in ("working directory", "stdout path", "stderr path", "root directory"):
            with self.subTest(field=field):
                self.live(fields={field: "/unexpected"})
                self.assertFalse(self.part("launchctl print"))

    def test_missing_or_ambiguous_environment_fails_closed(self):
        original = self.case.live["intel"]
        for text in (original.split("\tenvironment = {", 1)[0],
                     original + "\tenvironment = {\n\t}\n",
                     original.replace("\t\tLANG =>", "\t\tLANG => duplicate\n\t\tLANG =>"),
                     original.replace("\t\tLANG =>", "\t\tunparseable\n\t\tLANG =>")):
            with self.subTest(text=text[-50:]):
                self.case.live["intel"] = text
                self.assertFalse(self.part("launchctl print"))

    def test_bare_intel_and_other_missing_subcommands_are_rejected(self):
        for pipeline, args in (("intel", ()), ("plan", ()), ("ops", ()), ("email", ("suppress",))):
            with self.subTest(pipeline=pipeline, args=args), self.intel_step(pipeline, args):
                self.assertFalse(self.part("every step of every job"))

    def test_leaf_inheriting_a_help_fallback_is_rejected_without_dispatch(self):
        root = self.case.root / "parser"
        (root / "03-pipelines").mkdir(parents=True)
        (root / "bin").mkdir()
        marker = self.case.root / "handler-ran"
        source = f'''import argparse, importlib.util
from pathlib import Path
loader = importlib.util.spec_from_file_location("real_engine", {str(fixture.ENGINE / "bin/engine.py")!r})
real = importlib.util.module_from_spec(loader)
loader.loader.exec_module(real)
_no_cli = real._no_cli
def build_parser(selected):
    parser = real.build_parser(selected)
    if selected == "intel":
        pipeline = next(a for a in parser._actions if isinstance(a, argparse._SubParsersAction)).choices["intel"]
        def help_only(args):
            Path({str(marker)!r}).touch()
            pipeline.print_help()
            return 2
        pipeline.set_defaults(func=help_only)
        commands = next(a for a in pipeline._actions if isinstance(a, argparse._SubParsersAction))
        commands.choices["run"].set_defaults(func=help_only)
    return parser
'''
        (root / "bin/engine.py").write_text(source)
        path = self.case.ctx.path
        with patch.object(self.case.ctx, "path", side_effect=lambda rel: root / rel if rel == "03-pipelines" else path(rel)):
            self.assertFalse(self.part("every step of every job"))
        self.assertFalse(marker.exists())


if __name__ == "__main__":
    unittest.main()

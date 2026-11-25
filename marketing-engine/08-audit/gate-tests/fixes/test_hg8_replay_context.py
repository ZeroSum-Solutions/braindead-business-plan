"""Offline HG8 replay regressions; builders and verifier execution are replaced."""
import importlib.util
import json
from pathlib import Path
import shutil
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from _lib import db, models
from intel import judge
from script import lanes
from verify import codegate, ctx as cxmod, index, runner, vrubric

spec = importlib.util.spec_from_file_location("hg8_replay_context", ENGINE / "08-audit/checks/HG8.py")
hg8 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg8)


class HG8ReplayContext(unittest.TestCase):
    def child(self, *, human=False, machine_pass=False, gate_ok=True, revision=True, note_exists=True):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp).resolve()
            root, deployed = base / "scratch", base / "deployed"
            (root / hg8.O).mkdir(parents=True)
            (root / "08-audit/acceptance-01").mkdir(parents=True)
            (root / "bin").mkdir()
            (root / "evidence.txt").write_text("rebuilt evidence")
            deployed.mkdir()
            (deployed / "evidence.txt").write_text("old evidence")
            (root / "bin/engine.py").write_text('''import json
from pathlib import Path
def main(argv):
    root = Path(argv[1])
    args = argv[2:]
    if args[:2] == ["product", "build"]:
        (root / "v1-built").touch()
    if args[:2] == ["product", "revise"]:
        assert (root / "v1-built").is_file()
        note = Path(args[args.index("--note") + 1]).read_text()
        dest = root / "07-outputs/acceptance-01/product/v2"
        dest.mkdir(parents=True)
        (dest / "film.mp4").write_text(note)
    return 0
''')
            note = base / "saved-note.md"
            if note_exists:
                note.write_text("custom reviewer changes")
            packet, report = base / "packet.json", base / "report.json"
            packet.write_text(json.dumps({
                "replies": [{"transport": t} for t in ("model", "jev", "embed")],
                "inputs": [], "cuts": [], "ids": ["J1", "H1"] if human else ["J1"],
                "outputs": ["product/v2/film.mp4"] if revision else [],
                "deployment_root": str(deployed), "product_revision_note": str(note) if revision else None,
            }))
            rows = [SimpleNamespace(id="J1", methods=("CMD",))]
            if human:
                rows.append(SimpleNamespace(id="H1", methods=("CMD", "HUMAN")))
            (root / "08-audit/checks").mkdir()
            (root / "08-audit/checks/J1.py").write_text(
                "def run(ctx):\n"
                f"    return {{'host_identity': str(ctx.root) == {str(deployed)!r},\n"
                "            'scratch_evidence': ctx.text('evidence.txt') == 'rebuilt evidence'}\n")
            original_loader = runner.load_check

            def fake_check(shared, row, **kwargs):
                if row.id == "J1":
                    return runner.load_check(root / "08-audit/checks/J1.py")(cxmod.Ctx(shared, row.id))
                return {"passed": machine_pass, "would_pass_without_code_gate": machine_pass,
                        "status": "pass" if machine_pass else "fail", "points": 2 if machine_pass else 0,
                        "code_gate": {"ok": gate_ok}, "parts": [{"name": "machine", "ok": machine_pass}]}

            with patch.object(db, "rebuild", return_value={"skipped_lines": 0}), \
                    patch.object(models, "call_model", models.call_model), \
                    patch.object(judge, "_jev_cli", judge._jev_cli), patch.object(lanes, "embed", lanes.embed), \
                    patch.object(codegate, "check_core", return_value=SimpleNamespace(ok=True, reason="")), \
                    patch.object(index, "build", return_value={"ok": True}), \
                    patch.object(index, "check", return_value={"ok": True}), \
                    patch.object(vrubric, "load", return_value=rows), patch.object(runner, "run_check", fake_check):
                hg8.replay_child(root, packet, report)
            self.assertIs(runner.load_check, original_loader)
            doc = json.loads(report.read_text())
            doc["revision_bytes"] = (root / hg8.O / "product/v2/film.mp4").read_text() if (root / hg8.O / "product/v2/film.mp4").is_file() else None
            return doc

    def test_saved_revision_is_replayed_after_v1_before_inventory(self):
        doc = self.child()
        self.assertEqual(doc["revision_bytes"], "custom reviewer changes")
        inventory = next(p for p in doc["parts"] if p[0] == "every saved output is regenerated from inputs")
        self.assertTrue(inventory[1], inventory)

    def test_j1_retains_deployment_identity_but_reads_rebuilt_evidence(self):
        row = self.child(revision=False)["rows"]["J1"]
        self.assertTrue(row["host_identity"], row)
        self.assertTrue(row["scratch_evidence"], row)

    def test_human_machine_failure_keeps_identical_score(self):
        row = self.child(human=True, revision=False)["rows"]["H1"]
        first = {"passed": False, "would_pass_without_code_gate": False, "status": "fail", "points": 0,
                 "parts": [{"name": "machine", "ok": False}]}
        self.assertTrue(hg8.same_score(first, row), row)

    def test_human_machine_success_still_waits(self):
        row = self.child(human=True, machine_pass=True, revision=False)["rows"]["H1"]
        self.assertFalse(row["passed"])
        self.assertEqual((row["status"], row["points"], row["waiting_on_person"]), ("waiting", 0, True))

    def test_human_machine_success_cannot_hide_a_failed_code_gate(self):
        row = self.child(human=True, machine_pass=True, gate_ok=False, revision=False)["rows"]["H1"]
        self.assertFalse(row["passed"])
        self.assertEqual((row["status"], row["points"]), ("fail", 0))

    def test_missing_saved_note_cannot_generate_default_v2(self):
        doc = self.child(note_exists=False)
        self.assertIsNone(doc["revision_bytes"])
        revision = next(p for p in doc["parts"] if p[0].startswith("rebuild product revise"))
        self.assertFalse(revision[1], revision)
        inventory = next(p for p in doc["parts"] if p[0] == "every saved output is regenerated from inputs")
        self.assertFalse(inventory[1], inventory)

    def test_host_probe_imports_scratch_code_with_original_identity_and_engine_stays_scratch(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp).resolve()
            root, deployed = base / "scratch", base / "deployed"
            lib = root / "03-pipelines/_lib"
            lib.mkdir(parents=True)
            (lib / "__init__.py").touch()
            shutil.copyfile(ENGINE / "03-pipelines/_lib/paths.py", lib / "paths.py")
            (root / "bin").mkdir()
            script = root / "bin/engine"
            script.write_text(f"#!{sys.executable} -B\nimport os\nprint(os.environ['ZS_ENGINE_ROOT'])\n")
            script.chmod(0o755)
            shared = cxmod.Shared(root, "offline-test")
            try:
                ctx = hg8.DeploymentContext(cxmod.Ctx(shared, "J1"), deployed)
                code = ("import json,sys; from pathlib import Path; "
                        "sys.path.insert(0,str(Path(sys.argv[1])/'03-pipelines')); "
                        "from _lib.paths import DEFAULT_ROOT, engine_root; "
                        "print(json.dumps([str(DEFAULT_ROOT), str(engine_root())]))")
                probe = ctx.sh([sys.executable, "-B", "-c", code, str(deployed)], cache=False)
                self.assertTrue(probe.ok, probe.out)
                self.assertEqual(json.loads(probe.out), [str(root), str(deployed)])
                engine = ctx.engine("--help", cache=False)
                self.assertTrue(engine.ok, engine.out)
                self.assertEqual(engine.out.strip(), str(root))
            finally:
                shared.close()

    def test_packet_retains_note_even_when_manifest_declares_it_an_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "engine"
            v2 = root / hg8.O / "product/v2"
            v2.mkdir(parents=True)
            (v2 / "reviewer-note.md").write_text("custom note")
            (v2 / "manifest.json").write_text(json.dumps({"outputs": [{"path": "reviewer-note.md"}]}))
            for folder in ("checks", "gate-tests", "reviews"):
                (root / "08-audit" / folder).mkdir(parents=True)
            recs = {rid: {"passed": False, "would_pass_without_code_gate": False,
                          "parts": [{"name": "machine", "ok": False}]} for rid in ("A1", "A2", "A3")}
            seen = {}

            def command(argv, **kwargs):
                clone, packet, report = map(Path, argv[-3:])
                seen.update(json.loads(packet.read_text()))
                self.assertFalse(any((clone / hg8.O).iterdir()))
                seen["note_bytes"] = Path(seen["product_revision_note"]).read_text() if seen.get("product_revision_note") else None
                report.write_text(json.dumps({"parts": [["build", True, ""]], "rows": recs}))
                return cxmod.Cmd(argv, 0, "", 0)

            ctx = SimpleNamespace(root=root, sh=command, sha=lambda p: None, jsonl=lambda p: [],
                                  shared=SimpleNamespace(results=recs))
            with patch("shutil.which", return_value="sandbox-exec"):
                hg8.full_replay(ctx, list(recs))
            self.assertEqual(seen.get("deployment_root"), str(root.resolve()))
            self.assertEqual(seen.get("note_bytes"), "custom note")


if __name__ == "__main__":
    unittest.main()

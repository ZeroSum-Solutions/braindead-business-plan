"""HG8 rejects incomplete rebuilds without running the verifier."""
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify import index
from verify.ctx import Cmd

spec = importlib.util.spec_from_file_location("hg8_acceptance", ENGINE / "08-audit/checks/HG8.py")
hg8 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg8)


class HG8Acceptance(unittest.TestCase):
    def derived(self, *, calendar_page=True, review_page=True, index_rc=0, bad_empty_manifest=False):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "engine"
            src = root / hg8.O
            src.mkdir(parents=True)
            (root / "05-brand").mkdir()
            (root / "05-brand/brand.json").write_text("{}")
            calendar = {"rows": [{"day": n} for n in range(66)], "weeks": []}
            (src / "calendar.json").write_text(json.dumps(calendar))
            (src / "calendar.html").write_text("<html>calendar</html>")
            (src / "source.txt").write_text("source")

            def command(argv, **kwargs):
                eng = Path(argv[argv.index("--root") + 1])
                out = eng / hg8.O
                out.mkdir(parents=True, exist_ok=True)
                if "plan" in argv:
                    (out / "calendar.json").write_text(json.dumps(calendar))
                    if calendar_page:
                        (out / "calendar.html").write_text("<html>calendar</html>")
                    return Cmd(argv, 0, "", 0)
                report = index.build(eng, phase=1)
                empty = not index.o_files(out)
                if empty and bad_empty_manifest:
                    manifest = json.loads((out / "manifest.json").read_text())
                    manifest["files"] = [{"path": "missing-output.txt", "sha256": "0" * 64}]
                    (out / "manifest.json").write_text(json.dumps(manifest))
                if not review_page and not empty:
                    (out / "review.html").unlink()
                rc = 1 if empty else index_rc
                return Cmd(argv, rc, json.dumps(report), 0)

            with patch("plan.render.render", return_value="<html>calendar</html>"), patch("shutil.which", return_value="sandbox-exec"):
                return hg8.empty_o_rebuild(SimpleNamespace(root=root, sh=command))

    def test_complete_derived_rebuild_passes(self):
        parts = self.derived()
        self.assertTrue(all(p[1] for p in parts), parts)

    def test_missing_calendar_page_fails(self):
        parts = self.derived(calendar_page=False)
        self.assertFalse(parts[0][1], parts)

    def test_matching_manifest_without_review_page_fails(self):
        parts = self.derived(review_page=False)
        self.assertFalse(parts[-1][1], parts)

    def test_index_command_failure_cannot_pass_on_matching_manifest(self):
        parts = self.derived(index_rc=1)
        self.assertFalse(parts[-1][1], parts)

    def test_empty_manifest_with_invented_entry_fails(self):
        parts = self.derived(bad_empty_manifest=True)
        self.assertFalse(parts[1][1], parts)

    def test_repeat_selection_has_no_timing_cliff_or_eight_row_cap(self):
        records = {f"A{i}": {"seconds": 4.1 + i} for i in range(12)}
        ids = hg8.repeat_ids(list(records), records)
        self.assertEqual(ids, list(records))
        records["A11"]["seconds"] = 3.9
        self.assertEqual(hg8.repeat_ids(list(records), records)[0], "A11")
        self.assertEqual(set(hg8.repeat_ids(list(records), records)), set(records))

    def test_score_comparison_includes_each_part_and_human_wait(self):
        first = {"would_pass_without_code_gate": True, "parts": [{"name": "built", "ok": True}]}
        self.assertTrue(hg8.same_score(first, {"passed": True, "parts": first["parts"]}))
        self.assertFalse(hg8.same_score(first, {"passed": True, "parts": []}))
        self.assertFalse(hg8.same_score(first, {"passed": True, "parts": first["parts"], "waiting_on_person": True}))

    def test_score_change_is_not_hidden_by_same_raw_verdict(self):
        first = {"would_pass_without_code_gate": True, "passed": True, "points": 2,
                 "parts": [{"name": "built", "ok": True}]}
        again = dict(first, points=0)
        self.assertFalse(hg8.same_score(first, again))
        again.pop("points")
        self.assertFalse(hg8.same_score(first, again))

    def test_missing_replay_inputs_fail_before_any_tool_or_check_runs(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / hg8.O).mkdir(parents=True)
            (root / "08-audit/acceptance-01").mkdir(parents=True)
            packet, report = root / "packet.json", root / "report.json"
            packet.write_text(json.dumps({"replies": []}))
            with patch("subprocess.run", side_effect=AssertionError("no tool may run")):
                hg8.replay_child(root, packet, report)
            data = json.loads(report.read_text())
            self.assertTrue(data["parts"][0][1])
            self.assertFalse(data["parts"][1][1])
            self.assertEqual(data["rows"], {})

    def test_empty_replay_retains_only_inputs_and_compares_all_rows(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "engine"
            src = root / hg8.O
            src.mkdir(parents=True)
            for folder in ("checks", "gate-tests", "reviews"):
                (root / "08-audit" / folder).mkdir(parents=True)
            (src / "source.json").write_text("{}")
            (src / "derived.txt").write_text("saved output")
            (src / "manifest.json").write_text(json.dumps({"inputs": [{"path": "source.json"}, {"path": "derived.txt"}],
                                                          "outputs": [{"path": "derived.txt"}]}))
            records = {f"A{i}": {"seconds": 4.1 + i, "would_pass_without_code_gate": True,
                                "parts": [{"name": "rebuilt", "ok": True}]} for i in range(12)}

            def command(argv, **kwargs):
                clone, packet, report = map(Path, argv[-3:])
                self.assertFalse(any((clone / hg8.O).iterdir()))
                self.assertFalse(any((clone / "08-audit/acceptance-01").iterdir()))
                data = json.loads(packet.read_text())
                self.assertEqual(data["inputs"], [hg8.O + "/source.json"])
                self.assertEqual(set(data["ids"]), set(records))
                replayed = {i: dict(r, passed=True) for i, r in records.items()}
                replayed["A11"]["parts"] = [{"name": "rebuilt", "ok": False}]
                report.write_text(json.dumps({"parts": [["builders", True, ""]], "rows": replayed}))
                return Cmd(argv, 0, "", 0)

            ctx = SimpleNamespace(root=root, sh=command, sha=lambda p: None, jsonl=lambda p: [],
                                  shared=SimpleNamespace(results=records))
            with patch("shutil.which", return_value="sandbox-exec"):
                parts = hg8.full_replay(ctx, list(records))
            self.assertFalse(parts[-1][1], parts)
            self.assertIn("A11", parts[-1][2])


if __name__ == "__main__":
    unittest.main()

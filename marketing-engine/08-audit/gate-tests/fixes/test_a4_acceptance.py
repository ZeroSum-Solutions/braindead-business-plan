"""A4 regressions use temporary assets and a local git repo; no verifier or engine command runs."""
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("a4_acceptance", ENGINE / "08-audit/checks/A4.py")
a4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a4)


class A4Acceptance(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="a4-test-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "a4-regression")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "A4")
        folders = ["01-plan", "02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates",
                   "07-outputs", "08-audit", "data", "assets", "bin", "08-audit/gate-tests",
                   "08-audit/judge-runs", "data/_rehearsal", "assets/raw", "assets/renders",
                   "04-agents/judges/script/anchors-private"]
        for folder in folders:
            (self.root / folder).mkdir(parents=True, exist_ok=True)
        self.write("01-plan/SPEC.md", "## 9. Folder map\n```\n" + "\n".join(
            f"$ME/{folder}/" for folder in folders[:11]) + "\n```\n")
        self.items = []
        for name, rel in (("asset-alpha", "assets/audio/clip.wav"), ("asset-beta", "assets/generated/card.webp")):
            self.write(rel, name)
            self.items.append({"id": name, "path": rel, "sha256": self.ctx.sha(rel)})
        self.write("assets/INDEX.json", {"assets": self.items})
        self.write("assets/audio/LICENCES.md", "Licence notes, not a media asset.\n")
        self.readme = "assets/INDEX.json; 07-outputs; 08-audit; verify\n| ID | SHA-256 |\n|---|---|\n"
        self.write("README.md", self.readme + "\n".join(
            f"| `{a['id']}` | `{a['sha256']}` |" for a in self.items))
        self.write("02-stack/versions.lock.json", {"tools": {"uv": {}, "whisper-cli": {}}})
        self.write("02-stack/STACK.md", "| Tool | Fallback |\n|---|---|\n| `uv` | none |\n| `whisper-cli` | none |\n")
        self.models = {"model-alpha": {"fallback": ["model-beta"]}, "model-beta": {"fallback": []}}
        self.write("04-agents/routing.json", {"models": self.models})
        self.routing("model-beta")
        self.write(".gitignore", "data/engine.sqlite\nassets/raw/\nassets/renders/\n04-agents/judges/*/anchors-private/\n")
        self.assertTrue(self.ctx.sh(["git", "init", "-q", str(self.root)], cache=False).ok)

    def write(self, rel, value):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(value if isinstance(value, str) else json.dumps(value))

    def routing(self, fallback, empty="none"):
        self.write("04-agents/ROUTING.md", "| Key | Fallback |\n|---|---|\n"
                   f"| model-alpha | {fallback} |\n| model-beta | {empty} |\n")

    def evaluate(self):
        report = {"ok": True, "verified": len(self.items), "missing": 0}
        with patch.object(self.ctx, "engine", return_value=Cmd([], 0, json.dumps(report), 0)):
            return a4.run(self.ctx)

    def assert_rejected(self, prefix):
        result = self.evaluate()
        self.assertFalse(result["passed"], result.get("observed"))
        self.assertTrue(any(p["name"].startswith(prefix) and not p["ok"] for p in result["parts"]), result)

    def test_complete_fixture_with_licence_metadata_passes(self):
        result = self.evaluate()
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_unindexed_flac_fails(self):
        self.write("assets/audio/bed.flac", "unregistered audio")
        self.assert_rejected("every ")

    def test_inventory_covers_root_new_folders_and_unknown_formats(self):
        for rel in ("assets/poster.heic", "assets/fonts/custom.woff2", "assets/new-folder/clip.opus",
                    "assets/generated/scene.json", "assets/stills/no-extension"):
            with self.subTest(rel=rel):
                self.write(rel, "unregistered asset")
                self.assert_rejected("every ")
                (self.root / rel).unlink()

    def test_nested_symlink_directory_is_inventoried(self):
        self.write("external/bed.flac", "unregistered linked audio")
        (self.root / "assets/linked").symlink_to(self.root / "external", target_is_directory=True)
        self.assert_rejected("every ")

    def test_unindexed_output_media_fails(self):
        for rel in ("07-outputs/acceptance-01/video/unlisted.mp4", "07-outputs/week-02/card.PNG",
                    "07-outputs/acceptance-01/audio/bed.flac", "07-outputs/acceptance-01/stills/card.avif",
                    "07-outputs/week-02/phone.3gp"):
            with self.subTest(rel=rel):
                self.write(rel, "unregistered output")
                self.assert_rejected("every ")
                (self.root / rel).unlink()

    def test_linked_output_media_is_inventoried(self):
        self.write("external/clip.mov", "unregistered linked video")
        (self.root / "07-outputs/linked").symlink_to(self.root / "external", target_is_directory=True)
        (self.root / "external/loop").symlink_to(self.root / "07-outputs", target_is_directory=True)
        self.assert_rejected("every ")

    def test_unindexed_wav_with_missing_or_misleading_extension_fails(self):
        import wave

        for name in ("audio-master", "audio-master.txt", "audio-master.json"):
            with self.subTest(name=name):
                path = self.root / "07-outputs/week-02" / name
                path.parent.mkdir(parents=True, exist_ok=True)
                with wave.open(str(path), "wb") as audio:
                    audio.setparams((1, 2, 8000, 0, "NONE", "not compressed"))
                    audio.writeframes(b"\0\0" * 80)
                result = self.evaluate()
                inventory = next(p for p in result["parts"] if p["name"].startswith("every asset and output"))
                self.assertFalse(result["passed"])
                self.assertFalse(inventory["ok"])
                self.assertIn(path.relative_to(self.root).as_posix(), inventory["detail"])
                path.unlink()

    def test_output_metadata_is_not_an_asset(self):
        self.write("07-outputs/week-02/report.json", {"status": "complete"})
        self.write("07-outputs/week-02/notes", "Notes about this run.\n")
        result = self.evaluate()
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_media_detection_failure_cannot_pass(self):
        self.write("07-outputs/week-02/unknown", "unclassified output")
        original = self.ctx.sh
        for rc, output in ((127, "unavailable"), (0, "not a MIME type")):
            with self.subTest(rc=rc, output=output):
                def sh(argv, **kwargs):
                    return Cmd(argv, rc, output, 0) if argv[0] == "file" else original(argv, **kwargs)

                with patch.object(self.ctx, "sh", side_effect=sh):
                    with self.assertRaises(a4.checklib.MeasureError):
                        self.evaluate()

    def test_indexed_output_requires_its_readme_pair_and_actual_hash(self):
        rel = "07-outputs/acceptance-01/video/final.mp4"
        self.write(rel, "registered video")
        item = {"id": "output-video", "path": rel, "sha256": self.ctx.sha(rel)}
        self.items.append(item)
        self.write("assets/INDEX.json", {"assets": self.items})
        self.assert_rejected("README.md indexes")
        self.write("README.md", self.readme + "\n".join(
            f"| {a['id']} | {a['sha256']} |" for a in self.items))
        result = self.evaluate()
        self.assertTrue(result["passed"], result.get("blocker"))
        item["sha256"] = "0" * 64
        self.write("assets/INDEX.json", {"assets": self.items})
        self.write("README.md", self.readme + "\n".join(
            f"| {a['id']} | {a['sha256']} |" for a in self.items))
        self.assert_rejected("every indexed asset")

    def test_swapped_readme_hashes_on_one_line_fail(self):
        a, b = self.items
        self.write("README.md", self.readme + f"{a['id']} {b['sha256']}; {b['id']} {a['sha256']}\n")
        self.assert_rejected("README.md indexes")

    def test_correct_individual_readme_entries_on_one_line_pass(self):
        self.write("README.md", self.readme + "; ".join(f"{a['id']} {a['sha256']}" for a in self.items))
        result = self.evaluate()
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_multiline_markdown_asset_entries_pass(self):
        for template in ("- `{id}`\n  SHA-256: `{sha256}`", "1. `{id}`\n   SHA-256: `{sha256}`",
                         "- ID: `{id}`\n  - SHA-256: `{sha256}`", "- `{id}`\n\n  SHA-256: `{sha256}`",
                         "- ID: `{id}` | audio\n  SHA-256: `{sha256}`",
                         "ID: `{id}`\nSHA-256: `{sha256}`"):
            with self.subTest(template=template):
                self.write("README.md", self.readme + "\n\n".join(template.format(**a) for a in self.items))
                result = self.evaluate()
                self.assertTrue(result["passed"], result.get("blocker"))

    def test_readme_entries_cannot_borrow_hashes_from_other_entries(self):
        a, b = self.items
        for entries in (f"- {a['id']}\n- {a['sha256']}\n- {b['id']}\n- {b['sha256']}",
                        f"{a['id']}\n\n{a['sha256']}\n\n{b['id']}\n\n{b['sha256']}",
                        f"| {a['id']} | |\n| | {a['sha256']} |\n| {b['id']} | |\n| | {b['sha256']} |",
                        f"ID | SHA-256\n---|---\n{a['id']} | missing\nmissing | {a['sha256']}\n{b['id']} | missing\nmissing | {b['sha256']}",
                        f"- {a['id']}\n  {b['sha256']}\n- {b['id']}\n  {a['sha256']}"):
            with self.subTest(entries=entries):
                self.write("README.md", self.readme + entries)
                self.assert_rejected("README.md indexes")

    def test_complete_readme_index_needs_no_folder_or_command_mentions(self):
        self.write("README.md", "| ID | SHA-256 |\n|---|---|\n" + "\n".join(
            f"| `{a['id']}` | `{a['sha256']}` |" for a in self.items))
        result = self.evaluate()
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_grouped_ids_and_hashes_do_not_prove_pairs(self):
        a, b = self.items
        self.write("README.md", self.readme + f"{a['id']}, {b['id']}: {a['sha256']}, {b['sha256']}\n")
        self.assert_rejected("README.md indexes")

    def test_uvicorn_cannot_document_uv(self):
        self.write("02-stack/STACK.md", "| Tool | Fallback |\n|---|---|\n| uvicorn | none |\n| whisper-cli | none |\n")
        self.assert_rejected("STACK.md names")

    def test_other_columns_cannot_document_a_pinned_tool(self):
        self.write("02-stack/versions.lock.json", {"tools": {"uv": {}, "ffmpeg": {}}})
        for column in ("Note", "Pin", "Piece"):
            with self.subTest(column=column):
                self.write("02-stack/STACK.md", f"| Tool | {column} | Fallback |\n|---|---|---|\n"
                           "| uv | ffmpeg is undocumented | none |\n")
                self.assert_rejected("STACK.md names")

    def test_tool_matches_use_declared_column_regardless_of_position(self):
        for column in ("Tool", "Command", "Choice", "Lane"):
            with self.subTest(column=column):
                self.write("02-stack/STACK.md", f"| Note | Fallback | {column} |\n|---|---|---|\n"
                           "| local runner | none | `uv` |\n| transcript | none | `whisper-cli` |\n")
                result = self.evaluate()
                self.assertTrue(result["passed"], result.get("blocker"))

    def test_table_without_tool_or_command_column_cannot_document_tools(self):
        self.write("02-stack/STACK.md", "| Note | Fallback |\n|---|---|\n| uv, whisper-cli | none |\n")
        self.assert_rejected("STACK.md names")

    def test_tool_prefixes_and_generic_cli_suffix_removal_do_not_pass(self):
        for tool, documented in (("uv", "uv-wrapper"), ("uv", "uv.py"), ("alpha-cli", "alphabet")):
            with self.subTest(documented=documented):
                self.write("02-stack/versions.lock.json", {"tools": {tool: {}}})
                self.write("02-stack/STACK.md", f"| Tool | Fallback |\n|---|---|\n| {documented} | none |\n")
                self.assert_rejected("STACK.md names")

    def test_markdown_formatted_routing_fallbacks_pass(self):
        for fallback in ("`model-beta`", "**model-beta**", "[model-beta](#model-beta)"):
            with self.subTest(fallback=fallback):
                self.routing(fallback, "`none`")
                result = self.evaluate()
                self.assertTrue(result["passed"], result.get("blocker"))

    def test_formatted_wrong_missing_or_extra_fallbacks_still_fail(self):
        for fallback in ("`model-gamma`", "`model-beta-extra`", "`model-beta`, `model-gamma`", "`TBD`", ""):
            with self.subTest(fallback=fallback):
                self.routing(fallback)
                self.assert_rejected("ROUTING.md names")

    def test_multiple_formatted_fallbacks_preserve_order_and_identifiers(self):
        self.models["model-alpha"]["fallback"] = ["model_beta", "model-gamma"]
        self.write("04-agents/routing.json", {"models": self.models})
        self.routing("`model_beta`, `model-gamma`")
        result = self.evaluate()
        self.assertTrue(result["passed"], result.get("blocker"))
        self.routing("`model-gamma`, `model_beta`")
        self.assert_rejected("ROUTING.md names")
        self.routing("`modelbeta`, `model-gamma`")
        self.assert_rejected("ROUTING.md names")

    def test_media_cannot_hide_under_metadata_names(self):
        import wave

        for rel in ("assets/audio/LICENCES.md", "assets/INDEX.json", "assets/.gitkeep", "assets/.DS_Store"):
            with self.subTest(rel=rel):
                path = self.root / rel
                original = path.read_bytes() if path.exists() else None
                with wave.open(str(path), "wb") as audio:
                    audio.setparams((1, 2, 8000, 0, "NONE", "not compressed"))
                    audio.writeframes(b"\0\0" * 80)
                result = self.evaluate()
                inventory = next(p for p in result["parts"] if p["name"].startswith("every asset and output"))
                self.assertFalse(inventory["ok"], result)
                self.assertIn(rel, inventory["detail"])
                if original is None:
                    path.unlink()
                else:
                    path.write_bytes(original)

    def test_valid_placeholder_and_desktop_metadata_remain_exempt(self):
        self.write("assets/.gitkeep", "")
        (self.root / "assets/.DS_Store").write_bytes(b"\0\0\0\1Bud1" + b"\0" * 24)
        result = self.evaluate()
        self.assertTrue(result["passed"], result.get("blocker"))

    def document_model_identities(self):
        for key, model in self.models.items():
            model.update(name=f"Model {key}", model_id=f"{key}-v1")
        self.write("04-agents/routing.json", {"models": self.models})
        self.write("04-agents/ROUTING.md", "| Key | Model | Id | Fallback |\n|---|---|---|---|\n" + "\n".join(
            f"| {key} | **{model['name']}** | `{model['model_id']}` | {', '.join(model['fallback']) or 'none'} |"
            for key, model in self.models.items()))

    def test_changed_model_names_and_ids_cannot_keep_stale_documentation(self):
        self.document_model_identities()
        result = self.evaluate()
        self.assertTrue(result["passed"], result.get("blocker"))
        for changes in ({"name": "Replacement model"}, {"model_id": "replacement-v2"},
                        {"name": "Replacement model", "model_id": "replacement-v2"}):
            with self.subTest(changes=changes):
                models = {key: dict(model) for key, model in self.models.items()}
                models["model-alpha"].update(changes)
                self.write("04-agents/routing.json", {"models": models})
                self.assert_rejected("ROUTING.md names")

    def test_model_identities_must_be_in_their_own_columns_and_rows(self):
        self.document_model_identities()
        original = (self.root / "04-agents/ROUTING.md").read_text()
        for text in (original.replace("| Model | Id |", "| Note | Extra |"),
                     original.replace("Model model-alpha", "Model model-beta"),
                     original.replace("`model-alpha-v1`", "`model-beta-v1`")):
            with self.subTest(text=text):
                self.write("04-agents/ROUTING.md", text)
                self.assert_rejected("ROUTING.md names")

    def test_complete_tables_accept_optional_outer_pipes(self):
        self.document_model_identities()
        paths = ("02-stack/STACK.md", "04-agents/ROUTING.md")
        originals = {rel: (self.root / rel).read_text() for rel in paths}
        for left, right in (("", ""), ("|", ""), ("", "|"), ("|", "|")):
            with self.subTest(left=left, right=right):
                for rel, text in originals.items():
                    self.write(rel, "\n".join(left + line.strip().strip("|") + right for line in text.splitlines()))
                result = self.evaluate()
                self.assertTrue(result["passed"], result.get("blocker"))

    def test_outer_pipe_free_tables_still_reject_missing_tools_and_wrong_fallbacks(self):
        self.write("02-stack/STACK.md", "Tool | Fallback\n---|---\nuv | none\n")
        self.assert_rejected("STACK.md names")
        self.write("04-agents/ROUTING.md", "Key | Fallback\n---|---\nmodel-alpha | none\nmodel-beta | none\n")
        self.assert_rejected("ROUTING.md names")


if __name__ == "__main__":
    unittest.main()

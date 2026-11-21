"""A3 provenance regressions; no verifier or engine commands run."""
import importlib.util
from pathlib import Path
import sys
import unittest

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
spec = importlib.util.spec_from_file_location("a3_provenance", ENGINE / "08-audit/checks/A3.py")
a3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a3)

from _lib.hashing import sha256_bytes, sha256_json


def manifest(**overrides):
    doc = {
        "run_id": "fixture", "pipeline": "unit", "inputs": [],
        "outputs": [{"path": "output.txt", "sha256": sha256_bytes(b"fixture")}],
        "models": ["fixture"], "prompt_versions": {"agent": "v1"},
        "tools": {"python": "3.13"}, "higgsfield": [], "ai_generated": True,
        "rights": {"inputs": ["original fixture"], "source": "fixture",
                   "licence": "CC0-1.0", "scope": "tests", "ai_disclosure": "fixture"},
    }
    doc.update(overrides)
    doc["content_digest"] = sha256_json(doc)
    return doc


class A3VersionsAndRights(unittest.TestCase):
    def test_named_version_maps_and_records_are_valid(self):
        for field in ("tools", "prompt_versions"):
            for value in ({"fixture": "v1"}, [{"name": "fixture", "version": "v1"}]):
                with self.subTest(field=field, value=value):
                    self.assertEqual(a3._fields(manifest(**{field: value})), [])
        self.assertEqual(a3._fields(manifest(tools={
            "python": "3.13", "versions": {"ffmpeg": "9.0.2"},
        })), [])

    def test_versions_require_names_and_nonblank_version_strings(self):
        invalid = (
            ["python"], ["agent"], [1], [["python", "3.13"]],
            [{"name": "python"}], [{"version": "3.13"}],
            [{"name": " ", "version": "3.13"}],
            [{"name": "python", "version": " "}],
            [{"name": "python", "version": 3}],
            {"python": ""}, {"python": " \t"}, {"python": 3},
            {"python": False}, {" ": "3.13"},
            {"python": ["3.13"]}, {"python": {"name": "python"}},
            {"versions": {"python": " "}},
            [{"name": "python", "version": "3.13"}, "agent"],
        )
        for field in ("tools", "prompt_versions"):
            for value in invalid:
                with self.subTest(field=field, value=value):
                    self.assertTrue(any(field in problem for problem in
                                        a3._fields(manifest(**{field: value}))))

    def test_tools_and_used_prompts_cannot_be_empty(self):
        for field in ("tools", "prompt_versions"):
            for value in ({}, []):
                with self.subTest(field=field, value=value):
                    self.assertIn(f"{field} empty", a3._fields(manifest(**{field: value})))

    def test_unused_prompt_versions_can_be_empty(self):
        for value in ({}, []):
            with self.subTest(value=value):
                self.assertEqual(a3._fields(manifest(
                    models=[], ai_generated=False, prompt_versions=value)), [])

    def test_every_rights_input_must_be_a_nonblank_string(self):
        for value in (None, "", " \t\n", 0, False, {}, []):
            for inputs in ([value], ["original fixture", value]):
                with self.subTest(inputs=inputs):
                    rights = manifest()["rights"]
                    rights["inputs"] = inputs
                    self.assertIn("rights", a3._fields(manifest(rights=rights)))

    def test_nonblank_rights_inputs_are_valid(self):
        rights = manifest()["rights"]
        rights["inputs"] = ["original fixture", " licensed source "]
        self.assertEqual(a3._fields(manifest(rights=rights)), [])


if __name__ == "__main__":
    unittest.main()

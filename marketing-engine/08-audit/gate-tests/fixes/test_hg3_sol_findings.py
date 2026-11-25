"""Regression coverage for HG3's independent credential and history scans."""
import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from _lib import secrets_scan
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("hg3_sol_findings", ENGINE / "08-audit/checks/HG3.py")
hg3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg3)


def assignment(name, expression):
    return name + " = " + expression + "\n"


class HG3SolFindings(unittest.TestCase):
    def history(self, source, suffix):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            def git(*args):
                subprocess.run(["git", *args], cwd=root, check=True, capture_output=True)

            git("init", "-q")
            (root / "README").write_text("clean baseline\n")
            git("add", ".")
            commit = ("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm")
            git(*commit, "baseline")
            path = root / ("fixture" + suffix)
            path.write_text(source)
            git("add", ".")
            git(*commit, "fixture")
            path.unlink()
            git("add", "-u")
            git(*commit, "remove fixture")
            shared = Shared(root, "hg3-sol-test")
            try:
                return hg3.history_part(Ctx(shared, "HG3"))[1]
            finally:
                shared.close()

    def test_wrapped_literals_are_detected_without_executing_source(self):
        value = repr("".join(("orchard", "meadow")))
        for form, expression in enumerate((f"builtins.str({value})", f"str({value})", f"custom(value={value})",
                                           f"wrap(\n    str({value})\n)", f"store[{value}]", f"[{value}][0]")):
            for prefix, suffix in (("password = ", ""), ("PASSWORD = ", ""), ('config = {"token": ', "}")):
                with self.subTest(form=form, target=prefix):
                    self.assertTrue(hg3.scan_text(prefix + expression + suffix + "\n", python_source=True),
                                    "embedded credential literal was missed")

    def test_deleted_wrapped_password_fails_history(self):
        source = "import builtins\n" + assignment("password", "builtins.str(" + repr("".join(("orchard", "meadow"))) + ")")
        self.assertFalse(secrets_scan.scan_text(source))
        self.assertFalse(self.history(source, ".py"))

    def test_every_engine_bearer_case_and_length_is_detected(self):
        for scheme in ("bearer", "Bearer", "bEaReR"):
            for size in (24, 25, 29, 30):
                source = "Authorization: " + scheme + " " + ("AB3._-" * 5)[:size] + "\n"
                with self.subTest(scheme=scheme, size=size):
                    self.assertTrue(secrets_scan.scan_text(source))
                    self.assertIn("bearer token", hg3.scan_text(source))

    def test_deleted_bearer_variants_fail_history(self):
        for scheme, size in (("bearer", 30), ("Bearer", 24), ("bEaReR", 29)):
            with self.subTest(scheme=scheme, size=size):
                source = "Authorization: " + scheme + " " + ("AB3._-" * 5)[:size] + "\n"
                self.assertFalse(self.history(source, ".txt"))

    def test_nonliteral_assignments_are_clean_in_source_and_history(self):
        source = ("import os\n" + assignment("password", 'os.environ["SERVICE_PASSWORD"]')
                  + assignment("PASSWORD", "DEFAULT_PASSWORD") + assignment("token", "config.DEFAULT_TOKEN")
                  + 'settings = {"café": 1, ' + repr("secret") + ': config["SERVICE_SECRET"]}\n'
                  + assignment("password", 'os.getenv("SERVICE_PASSWORD")'))
        self.assertFalse(hg3.scan_text(source, python_source=True))
        self.assertTrue(self.history(source, ".py"))

    def test_lookup_and_getter_defaults_cannot_hide_literals(self):
        value = repr("".join(("orchard", "meadow")))
        for form, expression in enumerate((f'os.environ.get("SERVICE_PASSWORD", {value})',
                                           f'os.getenv("SERVICE_PASSWORD", {value})', f"config[{value}]")):
            with self.subTest(form=form):
                self.assertTrue(hg3.scan_text("import os\n" + assignment("password", expression), python_source=True))

    def test_only_verified_regex_declarations_exempt_pattern_literals(self):
        pattern = repr(r"[a-zA-Z0-9_-]{24,}")
        self.assertFalse(hg3.scan_text("import re\n" + assignment("token", "re.compile(" + pattern + ")"), python_source=True))
        for prefix, call in (("import builtins\n", "builtins.str"), ("", "custom.compile"),
                             ("import re\nre = custom\n", "re.compile")):
            with self.subTest(call=call, shadowed="custom" in prefix):
                self.assertTrue(hg3.scan_text(prefix + assignment("token", call + "(" + pattern + ")"), python_source=True))

    def test_rebound_regex_imports_do_not_exempt_literal_arguments(self):
        pattern = repr(r"[a-zA-Z0-9_-]{24,}")
        for source in ("import re\nimport custom as re\n", "import re\nre.compile = custom\n"):
            with self.subTest(rebinding=source.splitlines()[1]):
                self.assertTrue(hg3.scan_text(source + assignment("token", "re.compile(" + pattern + ")"), python_source=True))

    def test_regex_category_labels_and_question_schema_are_clean(self):
        source = ('import re\nPATTERNS = {' + repr("slack token") + ': re.compile(r"[a-zA-Z0-9_-]{24,}")}\n'
                  + 'questions = {' + repr("secret") + ': {"type": "noul", "instructions": QUESTION}}\n')
        self.assertFalse(hg3.scan_text(source, python_source=True))

    def test_quoted_prefixed_assignments_detect_each_quote_and_name(self):
        for name in ("SERVICE_TOKEN", "SERVICE_API_KEY", "APP_PASSWORD", "SERVICE_SECRET", "APP_PASSWD"):
            for quote in (chr(34), chr(39)):
                for prefix in ("", "export "):
                    with self.subTest(name=name, quote=ord(quote), exported=bool(prefix)):
                        source = prefix + name + " = " + quote + "".join(("orchard", "meadow")) + quote + "\n"
                        self.assertIn("env assignment", hg3.scan_text(source))
                        self.assertIn("env assignment", hg3.scan_text(source, python_source=True))

    def test_question_metadata_does_not_exempt_credential_values(self):
        value = repr("".join(("orchard", "meadow")))
        for body in ('{"value": ' + value + '}', '{"type": "noul", "instructions": QUESTION, "value": ' + value + '}',
                     '{"type": "unknown", "instructions": ' + value + '}',
                     '{"type": "noul", "instructions": wrap(' + value + ')}',
                     '{"type": "noul", "instructions": "PASSWORD=' + "".join(("orchard", "meadow")) + '"}'):
            with self.subTest(shape=body.split(":")[0]):
                self.assertTrue(hg3.scan_text('questions = {"secret": ' + body + '}\n', python_source=True))

    def test_dynamic_regex_declarations_are_clean(self):
        source = "import re\n" + assignment("token", 're.compile(r"\\b(?:" + names + r")\\s*[:=]")')
        self.assertFalse(hg3.scan_text(source, python_source=True))

    def test_credential_condition_does_not_turn_next_statement_into_an_assignment(self):
        source = 'if token:\n    req.add_header("Authorization", f"Bearer {token}")\n'
        self.assertFalse(hg3.scan_text(source, python_source=True))

    def test_direct_regex_string_keeps_raw_pattern_semantics(self):
        for pattern in (r'''[^"' ]+''', r'''[^"' ]{1,64}'''):
            source = "import re\n" + assignment("token", repr(pattern)) + "re.fullmatch(token, value)\n"
            self.assertFalse(hg3.scan_text(source, python_source=True))

    def test_unparsed_python_and_plain_text_stay_fail_closed(self):
        source = "PASSWORD=" + "orchard(meadow)" + "\n"
        self.assertTrue(hg3.scan_text(source))
        self.assertTrue(hg3.scan_text(source + "invalid python ???\n", python_source=True))


if __name__ == "__main__":
    unittest.main()

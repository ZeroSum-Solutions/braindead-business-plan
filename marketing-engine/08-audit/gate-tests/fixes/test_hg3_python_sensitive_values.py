"""HG3 must inspect credential values, not just their source spelling."""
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

spec = importlib.util.spec_from_file_location("hg3_python_values", ENGINE / "08-audit/checks/HG3.py")
hg3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg3)


def credential():
    return "".join(("orchard", "meadow"))


def literal_sources():
    for prefix in ("r", "u", "b", "br", "rb", "f", "rf", "R", "U", "B"):
        for quote in (chr(34), chr(39), chr(34) * 3, chr(39) * 3):
            yield "password = " + prefix + quote + credential() + quote + "\n"
    yield "password = " + chr(34) * 3 + credential() + chr(34) * 3 + "\n"
    yield "password = " + chr(39) * 3 + "orchard\nmeadow" + chr(39) * 3 + "\n"


def argument_sources(value):
    expression = 'os.getenv("SERVICE_PASSWORD", ' + value + ")"
    for body in (
        "connect(password=" + expression + ")\n",
        "result = connect(password=" + expression + ")\n",
        "def connect(password=" + expression + "):\n    return password\n",
        "async def connect(password: str=" + expression + "):\n    return password\n",
        "def connect(first, password=" + expression + ", /):\n    return password\n",
        "def connect(*, password=" + expression + "):\n    return password\n",
        "connect = lambda password=" + expression + ": password\n",
    ):
        yield "import os\n" + body
    yield 'import os\nconnect(password=os.environ.get("SERVICE_PASSWORD", ' + value + "))\n"


def pattern_sources():
    pattern = repr(credential() + ".*")
    call = "re.compile(" + pattern + ")"
    for body in (
        "password = " + call + ".pattern\n",
        'settings = {"password": ' + call + ".pattern}\n",
        "connect(password=" + call + ".pattern)\n",
        "def connect(password=" + call + ".pattern):\n    return password\n",
        "rule = " + call + "\npassword = rule.pattern\n",
        "rule = " + call + "\nalias = rule\npassword = alias.pattern\n",
        "settings.rule = " + call + "\nsettings.password = settings.rule.pattern\n",
    ):
        yield "import re\n" + body


class HG3PythonSensitiveValues(unittest.TestCase):
    def assert_detected(self, source):
        self.assertIn("key assignment", hg3.scan_text(source, python_source=True), "credential value was missed")

    def history_is_clean(self, source):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            def git(*args):
                subprocess.run(["git", *args], cwd=root, check=True, capture_output=True)

            git("init", "-q")
            path = root / "fixture.py"
            path.write_text(source, encoding="utf-8")
            git("add", ".")
            commit = ("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm")
            git(*commit, "fixture")
            path.unlink()
            (root / "README").write_text("clean current tree\n", encoding="utf-8")
            git("add", "-A")
            git(*commit, "remove fixture")
            shared = Shared(root, "hg3-python-values")
            try:
                return hg3.history_part(Ctx(shared, "HG3"))[1]
            finally:
                shared.close()

    def test_prefixed_and_triple_quoted_constants_are_detected(self):
        for form, source in enumerate(literal_sources()):
            with self.subTest(form=form):
                self.assert_detected(source)

    def test_sensitive_constant_threshold_uses_the_decoded_value(self):
        for length in (7, 8, 9):
            for prefix in ("r", "u", "b", ""):
                with self.subTest(length=length, prefix=prefix):
                    source = "password = " + prefix + chr(34) * 3 + credential()[:length] + chr(34) * 3 + "\n"
                    self.assertEqual(bool(hg3.scan_text(source, python_source=True)), length >= 8)

    def test_keyword_arguments_and_function_defaults_inspect_fallbacks(self):
        for form, source in enumerate(argument_sources(repr(credential()))):
            with self.subTest(form=form):
                self.assertFalse(secrets_scan.scan_text(source))
                self.assert_detected(source)

    def test_environment_lookups_without_literal_defaults_remain_clean(self):
        for form, source in enumerate(argument_sources("None")):
            with self.subTest(form=form):
                self.assertFalse(hg3.scan_text(source, python_source=True))

    def test_pattern_text_extracted_into_credentials_is_detected(self):
        for form, source in enumerate(pattern_sources()):
            with self.subTest(form=form):
                self.assertFalse(secrets_scan.scan_text(source))
                self.assert_detected(source)

    def test_compiled_pattern_declarations_remain_clean(self):
        for expression in ('re.compile(r"[A-Za-z0-9_-]{24,}")',
                           're.compile(r"\\b(?:" + names + r")\\s*[:=]")'):
            source = "import re\ntoken = " + expression + "\n"
            self.assertFalse(hg3.scan_text(source, python_source=True))

    def test_deleted_sensitive_constants_fail_history(self):
        for form, source in enumerate((next(literal_sources()), list(literal_sources())[-1])):
            with self.subTest(form=form):
                self.assertFalse(secrets_scan.scan_text(source))
                self.assertFalse(self.history_is_clean(source))

    def test_deleted_argument_fallbacks_fail_history(self):
        sources = list(argument_sources(repr(credential())))
        for form in (0, 2, 5, 6):
            with self.subTest(form=form):
                self.assertFalse(self.history_is_clean(sources[form]))

    def test_deleted_extracted_pattern_text_fails_history(self):
        sources = list(pattern_sources())
        for form in (0, 4, 5):
            with self.subTest(form=form):
                self.assertFalse(self.history_is_clean(sources[form]))


if __name__ == "__main__":
    unittest.main()

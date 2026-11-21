"""Credential scans distinguish quoted values, field selectors and CLI help."""
import argparse
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("hg3_quoted_selectors_help", ENGINE / "08-audit/checks/HG3.py")
hg3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg3)


def phrase():
    return " ".join(("orchard", "meadow"))


def help_text():
    parser = argparse.ArgumentParser(prog="engine")
    parser.add_argument("--password")
    return parser.format_help()


class HG3QuotedSelectorsAndHelp(unittest.TestCase):
    def history_clean(self, source, suffix):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            def git(*args):
                subprocess.run(["git", *args], cwd=root, check=True, capture_output=True)

            git("init", "-q")
            path = root / ("fixture" + suffix)
            path.write_text(source, encoding="utf-8")
            git("add", ".")
            commit = ("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm")
            git(*commit, "fixture")
            path.unlink()
            (root / "README").write_text("clean current tree\n", encoding="utf-8")
            git("add", "-A")
            git(*commit, "remove fixture")
            shared = Shared(root, "hg3-quoted-selectors-help")
            try:
                return hg3.history_part(Ctx(shared, "HG3"))[1]
            finally:
                shared.close()

    def test_json_and_yaml_quoted_passphrases_are_detected(self):
        for key in ("password", "token", "secret", "api_key"):
            for quote in (chr(34), chr(39)):
                for source in (json.dumps({key: phrase()}), key + ": " + quote + phrase() + quote):
                    self.assertTrue(hg3.scan_text(source), "quoted credential was missed")

    def test_both_assignment_scanners_consume_complete_quoted_values(self):
        for name, prefix in (("key assignment", "password: "), ("env assignment", "APP_PASSWORD=")):
            for value in (phrase(), "  " + phrase() + "  ", "orchard ' meadow", 'orchard \\" meadow'):
                source = prefix + json.dumps(value)
                match = hg3.PATTERNS[name].search(source)
                self.assertTrue(match is not None and match.end() == len(source), "quoted value was not fully scanned")

    def test_deleted_json_and_yaml_passphrases_fail_history(self):
        for source, suffix in ((json.dumps({"password": phrase()}), ".json"),
                               ("password: " + repr(phrase()) + "\n", ".yaml")):
            self.assertFalse(self.history_clean(source, suffix))

    def test_quoted_backslashes_and_yaml_apostrophes_remain_detected(self):
        for source in ("APP_PASSWORD='" + phrase() + "\\'", "password: 'a'' " + phrase() + "'"):
            self.assertTrue(hg3.scan_text(source), "quoted credential was missed")

    def test_lowercase_sensitive_field_selectors_are_clean(self):
        for expression in ('config["password"]', "config['password']", 'config["password"]["password"]'):
            self.assertFalse(hg3.scan_text("password = " + expression + "\n", python_source=True), "selector was treated as a value")
        self.assertTrue(self.history_clean('password = config["password"]\n', ".py"))

    def test_selector_exemption_keeps_literal_bases_and_credential_selectors(self):
        value = repr("".join(phrase().split()))
        for expression in ('{"password": ' + value + '}["password"]',
                           "[" + value + '][0]["password"]', "config[" + value + "]"):
            self.assertTrue(hg3.scan_text("password = " + expression + "\n", python_source=True), "embedded literal was missed")

    def test_argparse_help_and_serialized_help_records_are_clean(self):
        for source in (help_text(), json.dumps({"stdout": help_text()}),
                       "  --password PASSCODE  Password to use.\n"):
            self.assertFalse(hg3.scan_text(source), "help metavar was treated as a credential")
        self.assertTrue(self.history_clean(help_text(), ".txt"))

    def test_uppercase_argument_values_without_help_context_stay_detected(self):
        value = "".join(("ORCHARD", "MEADOW"))
        for source in ("engine --password " + value, "engine --password=" + value,
                       json.dumps({"argv": ["engine", "--password", value]}), "--password PASSWORD"):
            self.assertTrue(hg3.scan_text(source), "uppercase credential argument was exempted")

    def test_help_does_not_hide_another_credential(self):
        for value in ("".join(("orchard", "meadow")), "".join(("ORCHARD", "MEADOW"))):
            for prefix in ("engine ", "  "):
                self.assertTrue(hg3.scan_text(help_text() + "\n" + prefix + "--password " + value),
                                "help context hid another credential")


if __name__ == "__main__":
    unittest.main()

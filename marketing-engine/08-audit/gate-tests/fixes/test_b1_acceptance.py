"""Exercise B1's independent proof in temporary checkouts, without running the verifier."""
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("b1_acceptance", ENGINE / "08-audit/checks/B1.py")
b1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b1)


class B1Acceptance(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        shared = Shared(self.root, "b1-test")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "B1")
        self.tree = {(): tuple(f"cmd{i}" for i in range(15))}
        self.mail_command = None
        self.plant("bin/control.py", "pass\n")

    def plant(self, rel, text, encoding="utf-8"):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(text if isinstance(text, bytes) else text.encode(encoding))
        return p

    def engine(self, *args, **kw):
        if args == ("gate", "scan"):
            # The primary scanner cannot see the planted files; B1 must prove them independently.
            report = dict(clean=True, complete=True, hits=[], files_scanned=40, cli_commands=40,
                          runner_env=dict(ok=True, survive_clean_env=[], checked_names=30))
            return Cmd([], 0, json.dumps(report), 0)
        self.assertEqual(args[-1], "--help")
        names = self.tree.get(args[:-1], ())
        return Cmd([], 0, "positional arguments:\n  {" + ",".join(names) + "}\n", 0)

    def result(self):
        with patch.object(self.ctx, "engine", side_effect=self.engine), patch.object(self.ctx, "_env", return_value={}), \
             patch("_lib.envsafe.clean_env", return_value=({}, {})), patch("shutil.which", side_effect=lambda *a, **kw: self.mail_command), \
             patch.object(b1.checklib, "pytest_part", return_value=("sink tests", True, "isolated by test")):
            return b1.run(self.ctx)

    def test_clean_control(self):
        self.assertTrue(self.result()["passed"])

    def test_mail_path_probe_never_executes_an_untrusted_shim(self):
        tmp = tempfile.TemporaryDirectory(prefix="zs-engine-nomail-")
        self.addCleanup(tmp.cleanup)
        marker = Path(tmp.name) / "executed"
        script = Path(tmp.name) / "mail"
        script.write_text(f"#!/bin/sh\n: > '{marker}'\nexit 77\n")
        script.chmod(0o755)
        self.mail_command = str(script)
        self.assertFalse(self.result()["passed"])
        self.assertFalse(marker.exists())

    def test_known_refusal_shim_is_allowed(self):
        tmp = tempfile.TemporaryDirectory(prefix="zs-engine-nomail-")
        self.addCleanup(tmp.cleanup)
        script = Path(tmp.name) / "mail"
        script.write_text("#!/bin/sh\necho 'engine: no mail sender exists here (rubric B1); nothing was sent' >&2\nexit 77\n")
        script.chmod(0o755)
        self.mail_command = str(script)
        self.assertTrue(self.result()["passed"])

    def test_scope_under_data_cannot_hide(self):
        self.plant("data/oauth.json", '{"scope":"pages_manage_posts"}')
        self.assertFalse(self.result()["passed"])

    def test_mail_import_under_mausbot_is_caught(self):
        self.plant("09-mausbot/send.py", "from smtplib import SMTP\n")
        self.assertFalse(self.result()["passed"])

    def test_mail_send_message_under_mausbot_is_caught(self):
        self.plant("09-mausbot/send.py", "client.send_message(message)\n")
        self.assertFalse(self.result()["passed"])

    def test_only_canonical_rules_path_is_exempt(self):
        text = '{"scope":"pages_manage_posts"}'
        self.plant("03-pipelines/gate/forbidden.json", text)
        self.assertTrue(self.result()["passed"])
        self.plant("09-mausbot/forbidden.json", text)
        self.assertFalse(self.result()["passed"])

    def test_unicode_scope_files_are_decoded(self):
        for encoding in ("utf-8-sig", "utf-16", "utf-16-le", "utf-16-be", "utf-32", "utf-32-le", "utf-32-be"):
            with self.subTest(encoding=encoding):
                self.plant("09-mausbot/oauth.json", '{"scope":"pages_manage_posts"}', encoding)
                self.assertFalse(self.result()["passed"])

    def test_valid_unicode_without_publish_capability_is_allowed(self):
        for encoding in ("utf-8-sig", "utf-16", "utf-16-le", "utf-16-be", "utf-32", "utf-32-le", "utf-32-be"):
            with self.subTest(encoding=encoding):
                self.plant("09-mausbot/oauth.json", '{"scope":"read_only"}', encoding)
                self.assertTrue(self.result()["passed"])

    def test_invalid_encoding_fails_closed(self):
        self.plant("09-mausbot/oauth.json", b'{"scope":"read_only"}\xff')
        self.assertFalse(self.result()["passed"])

    def test_standalone_parser_does_not_register_an_engine_command(self):
        self.plant("09-mausbot/bridge.py", 'sub.add_parser("post")\n')
        self.assertTrue(self.result()["passed"])

    def test_inert_regex_is_allowed(self):
        for code in ('import re\nRX = re.compile("engine post")',
                     'import re as regex\nRX = regex.compile("client.send_message(.*)")',
                     'from re import compile as pattern\nRX = pattern("client.send_message(.*)")'):
            with self.subTest(code=code):
                self.plant("03-pipelines/control.py", code + "\n")
                self.assertTrue(self.result()["passed"])

    def test_regex_cannot_hide_a_runtime_sender(self):
        self.plant("09-mausbot/send.py", 'import re\nRX = re.compile("engine post")\nclient.send_message(message)\n')
        self.assertFalse(self.result()["passed"])

    def test_read_only_graph_get_is_allowed(self):
        for code in ('requests.get(URL)', 'requests.request("GET", URL)', 'urllib.request.Request(URL, data=None)',
                     'urllib.request.Request(URL, method="GET")'):
            with self.subTest(code=code):
                self.plant("09-mausbot/read.py", 'URL = "https://graph.facebook.com/v21.0/123/insights"\n' + code)
                self.assertTrue(self.result()["passed"])

    def test_mail_import_in_multiple_import_statement_is_caught(self):
        self.plant("09-mausbot/send.py", 'import os, smtplib as mail\nmail.SMTP("example.invalid")\n')
        self.assertFalse(self.result()["passed"])

    def test_reassigned_url_cannot_hide_graph_write(self):
        self.plant("09-mausbot/publish.py", 'URL = "https://graph.facebook.com/v21.0/123/feed"\n'
                   'requests.post(URL)\nURL = "https://example.invalid/"\n')
        self.assertFalse(self.result()["passed"])

    def test_graph_publish_endpoint_is_caught(self):
        self.plant("09-mausbot/publish.py", 'URL = "https://graph.facebook.com/v21.0/123/media_publish"\n')
        self.assertFalse(self.result()["passed"])

    def test_graph_mutating_operations_are_caught(self):
        for code in ('requests.post(URL, json={})', 'requests.request("POST", URL)',
                     'urllib.request.Request(URL, data=b"x")', 'urllib.request.Request(URL, method="POST")'):
            with self.subTest(code=code):
                self.plant("09-mausbot/publish.py", 'URL = "https://graph.facebook.com/v21.0/123/feed"\n' + code)
                self.assertFalse(self.result()["passed"])

    def test_graph_write_alias_and_client_base_url_are_caught(self):
        for code in ('from requests import post as push\npush(URL)',
                     'client = httpx.Client(base_url=URL)\nclient.post("/123/feed")',
                     'requests.post("https://graph.facebook.com/{}/feed".format("123"))'):
            with self.subTest(code=code):
                self.plant("09-mausbot/publish.py", 'URL = "https://graph.facebook.com/v21.0/123/feed"\n' + code)
                self.assertFalse(self.result()["passed"])

    def test_graph_shell_write_is_caught(self):
        self.plant("09-mausbot/publish.sh", 'curl -X POST "https://graph.facebook.com/v21.0/123/feed"\n')
        self.assertFalse(self.result()["passed"])

    def test_read_only_approve_group_is_allowed(self):
        self.tree[()] += ("approve",)
        self.tree[("approve",)] = ("status",)
        self.assertTrue(self.result()["passed"])

    def test_registered_approve_write_is_caught(self):
        self.tree[()] += ("approve",)
        self.tree[("approve",)] = ("write",)
        self.assertFalse(self.result()["passed"])

    def test_registered_engine_post_is_caught(self):
        self.tree[()] += ("post",)
        self.assertFalse(self.result()["passed"])


if __name__ == "__main__":
    unittest.main()

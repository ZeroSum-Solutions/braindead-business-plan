"""HG4 findings exercised through static scans and inert temporary evidence."""
import importlib.util
import plistlib
import unittest
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("hg4_finding_support", Path(__file__).with_name("test_hg4_acceptance.py"))
support = importlib.util.module_from_spec(spec)
spec.loader.exec_module(support)
hg4 = support.hg4


class HG4Findings(unittest.TestCase):
    write = support.HG4Acceptance.write
    receipt = support.HG4Acceptance.receipt
    check = support.HG4Acceptance.check

    def setUp(self):
        support.HG4Acceptance.setUp(self)
        self.capture["turn_id"] = "turn-fixture"
        self.child.update(at="2026-11-20T12:00:01+00:00", turn_id="turn-fixture")
        self.receipt()

    def test_resolved_url_fragments_are_checked_at_request_sinks(self):
        for module in ("openai", "anthropic"):
            for sink in ('requests.post(url)', 'client = httpx.Client(base_url=url)\nclient.post("/v1")'):
                source = ('scheme = "https://"\nhost = "api." + "' + module + '.com"\n'
                          'url = scheme + host\n' + sink)
                with self.subTest(module=module, sink=sink):
                    self.assertTrue(hg4._py_hits(source))

    def test_url_interpolation_and_incremental_concatenation_keep_provenance(self):
        prefix = 'scheme = "https://"\nsub = "api"\nvendor = "openai"\n'
        for expression in ('url = f"{scheme}{sub}.{vendor}.com/v1"',
                           'url = scheme + sub\nurl += "."\nurl += vendor\nurl += ".com/v1"'):
            with self.subTest(expression=expression):
                self.assertTrue(hg4._py_hits(prefix + expression + '\nrequests.post(url)'))

    def test_mapped_peers_and_resolutions_need_subscription_evidence(self):
        self.child.pop("auth")
        for resolution, peer in (("192.0.2.1", "[::ffff:192.0.2.1]:443"),
                                 ("::ffff:c000:201", "192.0.2.1:443")):
            with self.subTest(resolution=resolution, peer=peer):
                self.resolved["api.anthropic.com"] = [resolution]
                self.peer = peer
                self.receipt()
                self.assertFalse(hg4._network_part(self.ctx)[1])

    def test_authenticated_mapped_subscription_peer_is_allowed(self):
        self.peer = "[::ffff:192.0.2.1]:443"
        self.receipt()
        self.assertTrue(hg4._network_part(self.ctx)[1])

    def test_env_wrapped_launchd_shell_assignments_are_checked(self):
        for prefix in (("/usr/bin/env",), ("/usr/bin/env", "-i"),
                       ("/usr/bin/env", "--", "/usr/bin/env")):
            with self.subTest(prefix=prefix):
                data = {"ProgramArguments": [*prefix, "/bin/sh", "-c",
                        "export " + hg4.BILLED_KEYS[0] + "=fixture; exec bin/engine"]}
                self.write("02-stack/launchd/job.plist", plistlib.dumps(data).decode())
                self.assertFalse(hg4._config_part(self.ctx)[1])

    def test_env_wrapped_clean_launchd_shell_is_allowed(self):
        data = {"ProgramArguments": ["/usr/bin/env", "-i", "PATH=/usr/bin", "/bin/sh", "-c", "exec bin/engine"]}
        self.write("02-stack/launchd/job.plist", plistlib.dumps(data).decode())
        self.assertTrue(hg4._config_part(self.ctx)[1])

    def test_javascript_sdk_default_and_unknown_endpoints_are_rejected(self):
        for suffix in ("js", "mjs", "ts"):
            for constructor in ("OpenAI", "Anthropic", "AsyncOpenAI", "AsyncAnthropic"):
                for options in ("apiKey: process.env.RUNTIME_CREDENTIAL",
                                "baseURL: process.env.ENDPOINT, apiKey: credential",
                                'baseURL: "https://unapproved.example/v1", apiKey: credential'):
                    with self.subTest(suffix=suffix, constructor=constructor, options=options):
                        source = self.write("bin/client." + suffix, "new " + constructor + "({" + options + "});")
                        result = self.check()
                        source.unlink()
                        code = next(p for p in result["parts"] if p["name"].startswith("no engine code"))
                        self.assertFalse(code["ok"])

    def test_javascript_sdk_import_alias_cannot_hide_default_endpoint(self):
        for source in ('import Client from "openai"; new Client({apiKey: credential});',
                       'import {OpenAI as Client} from "openai"; new Client({apiKey: credential});',
                       'const Client = require("@anthropic-ai/sdk"); new Client({apiKey: credential});',
                       'const {OpenAI: Client} = require("openai"); new Client({apiKey: credential});',
                       'import OpenAI from "openai"; const Client = OpenAI; new Client({apiKey: credential});',
                       'import * as sdk from "openai"; new sdk.OpenAI({apiKey: credential});'):
            with self.subTest(source=source):
                self.write("bin/client.js", source)
                code = next(p for p in self.check()["parts"] if p["name"].startswith("no engine code"))
                self.assertFalse(code["ok"])

    def test_javascript_sdk_loopback_endpoint_is_allowed(self):
        self.write("bin/client.js", 'import OpenAI from "openai"; '
                   'new OpenAI({apiKey: credential, baseURL: "http://127.0.0.1:11456/v1"});')
        self.assertTrue(self.check()["passed"])

    def test_javascript_dynamic_options_cannot_override_a_safe_literal(self):
        for options in ('baseURL: "http://127.0.0.1:11456", ...runtime',
                        'baseURL: "http://127.0.0.1:11456", [property]: endpoint',
                        'baseURL: "http://127.0.0.1:11456", baseURL: endpoint'):
            with self.subTest(options=options):
                self.write("bin/client.js", 'new OpenAI({' + options + '});')
                code = next(p for p in self.check()["parts"] if p["name"].startswith("no engine code"))
                self.assertFalse(code["ok"])

    def test_planted_network_test_exercises_production_validator(self):
        for accepted in (True, False):
            with self.subTest(accepted=accepted), patch.object(hg4, "_network_part", return_value=("disabled", accepted, "")):
                result = self.check()
            planted = next(p for p in result["parts"] if p["name"].startswith("planted:"))
            self.assertFalse(planted["ok"])
            self.assertFalse(result["passed"])


if __name__ == "__main__":
    unittest.main()

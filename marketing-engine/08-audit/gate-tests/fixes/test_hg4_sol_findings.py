"""HG4 Sol findings: static scans and inert, run-scoped evidence only."""
import importlib.util
import plistlib
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("hg4_sol_support", Path(__file__).with_name("test_hg4_review_regressions.py"))
support = importlib.util.module_from_spec(spec)
spec.loader.exec_module(support)
hg4 = support.hg4


class HG4SolFindings(unittest.TestCase):
    write = support.previous.HG4Acceptance.write
    receipt = support.previous.HG4Acceptance.receipt

    def setUp(self):
        support.previous.HG4Acceptance.setUp(self)
        self.capture["turn_id"] = "turn-fixture"
        self.child.update(at="2026-11-20T12:00:01+00:00", turn_id="turn-fixture")
        self.receipt()

    def selected_run(self):
        shared = support.previous.Shared(self.root, "hg4-second-run", acceptance="acceptance-02")
        self.addCleanup(shared.close)
        return support.previous.Ctx(shared, "HG4")

    def test_selected_run_cannot_borrow_a_clean_predecessor_receipt(self):
        ctx = self.selected_run()
        self.assertFalse(hg4._network_part(ctx)[1])

    def test_selected_run_checks_its_own_billed_receipt(self):
        ctx = self.selected_run()
        clean = self.receipt().read_text()
        rel = "08-audit/acceptance-02/openmausbot/receipts/d-no-billing-key-no-api-traffic.txt"
        self.write(rel, clean)
        self.assertTrue(hg4._network_part(ctx)[1])
        self.child["billing"]["metered"] = True
        self.peer = "192.0.2.1:443"
        billed = self.receipt().read_text()
        self.receipt().write_text(clean)
        self.write(rel, billed)
        self.assertFalse(hg4._network_part(ctx)[1])
        count, hits = hg4._traffic_receipts(ctx)
        self.assertEqual(count, 1)
        self.assertTrue(hits)

    def test_computed_export_targets_cannot_inject_a_billed_variable(self):
        for target in ("$name=fixture", '"${name}=fixture"', '"$name"'):
            for declaration in ("export", "declare -x", "typeset -x"):
                with self.subTest(target=target, declaration=declaration):
                    script = "name=OPENAI_; name=${name}API_KEY; " + declaration + " " + target + "; exec bin/engine"
                    self.write("02-stack/launchd/job.plist", plistlib.dumps({
                        "ProgramArguments": ["/bin/bash", "-lc", script]}).decode())
                    self.assertFalse(hg4._config_part(self.ctx)[1])

    def test_literal_safe_exports_remain_allowed(self):
        for script in ('export PATH="$PATH"; export MODE; exec bin/engine',
                       'export PATH="$PATH"\nexec bin/engine'):
            with self.subTest(script=script):
                self.write("02-stack/launchd/job.plist", plistlib.dumps({
                    "ProgramArguments": ["/bin/sh", "-c", script]}).decode())
                self.assertTrue(hg4._config_part(self.ctx)[1])

    def test_python_wrapper_receives_actual_positional_and_keyword_destinations(self):
        for invocation in ('send(url)', 'send(destination=url)', 'alias = send\nalias(url)'):
            for vendor in ("openai", "anthropic"):
                with self.subTest(invocation=invocation, vendor=vendor):
                    src = ('import requests\ndef send(destination):\n    requests.post(destination)\n'
                           'url = "https://" + "api." + "' + vendor + '.com/v1"\n' + invocation)
                    self.assertTrue(hg4._py_hits(src))

    def test_python_nested_wrappers_and_returned_destinations_keep_values(self):
        for src in (
            'def inner(destination):\n    requests.post(destination)\n'
            'def outer(destination):\n    inner(destination)\n'
            'outer("https://" + "api." + "openai.com")',
            'def destination(vendor):\n    return "https://" + "api." + vendor + ".com"\n'
            'requests.post(destination("openai"))',
            'def send(destination="https://" + "api." + "openai.com"):\n    requests.post(destination)\nsend()',
        ):
            with self.subTest(src=src):
                self.assertTrue(hg4._py_hits(src))

    def test_python_safe_wrapper_arguments_are_allowed(self):
        self.assertEqual(hg4._py_hits('def send(destination):\n    requests.post(destination)\n'
                                     'send("http://127.0.0.1:11456")'), [])

    def test_python_large_string_products_cannot_hide_a_request_destination(self):
        source = 'url = "https://"\n' + ''.join('for part in ("", "' + c + '"):\n    url += part\n'
                                                for c in 'api.openai.com')
        self.assertEqual(hg4._py_hits(source), [])
        self.assertTrue(hg4._py_hits(source + 'requests.post(url)'))

    def test_python_recursive_forwarding_keeps_each_call_argument(self):
        self.assertTrue(hg4._py_hits(
            'def send(destination):\n    if condition:\n'
            '        send("https://" + "api." + "openai.com")\n'
            '    else:\n        requests.post(destination)\n'
            'send("http://127.0.0.1:11456")'))

    def test_javascript_constructed_destinations_are_checked_at_fetch(self):
        for vendor in ("openai", "anthropic"):
            for expression in ('scheme + host', 'url', '`' + '${scheme}${host}/v1' + '`'):
                with self.subTest(vendor=vendor, expression=expression):
                    src = ('const scheme = "https://"; const host = "api." + "' + vendor + '.com"; '
                           'const url = scheme + host; fetch(' + expression + ');')
                    self.assertTrue(hg4._js_hits(src))

    def test_javascript_inline_and_reassigned_destinations_are_checked(self):
        for src in ('fetch("https://" + "api." + "openai.com")',
                    'let url = "https://"; url += "api."; url += "openai.com"; fetch(url)',
                    'const scheme = "https://"\nconst host = "api." + "openai.com"\nfetch(scheme + host)',
                    'const host = "api." + "openai.com"; window.fetch("https://" + host)'):
            with self.subTest(src=src):
                self.assertTrue(hg4._js_hits(src))

    def test_javascript_constructed_loopback_fetch_is_allowed(self):
        self.assertEqual(hg4._js_hits('const scheme = "http://"; const host = "127.0.0.1:11456"; '
                                     'fetch(`${scheme}${host}/v1`);'), [])

    def test_python_closures_use_bindings_at_each_invocation(self):
        prefix = ('HOST_DENY = ("api.openai.com",)\nhost = HOST_DENY[0]\n'
                  'def send():\n    requests.post(host)\n')
        safe = 'host = "http://127.0.0.1:11456"\nsend()'
        self.assertEqual(hg4._py_hits(prefix + safe), [])
        self.assertTrue(hg4._py_hits(prefix + 'send()\n' + safe))
        self.assertTrue(hg4._py_hits(prefix + safe + '\nhost = HOST_DENY[0]\nsend()'))

    def test_python_nested_closure_tracks_reassigned_outer_binding(self):
        self.assertEqual(hg4._py_hits(
            'HOST_DENY = ("api.openai.com",)\ndef outer():\n    host = HOST_DENY[0]\n'
            '    def send():\n        requests.post(host)\n'
            '    host = "http://127.0.0.1:11456"\n    send()\nouter()'), [])

    def test_python_escaped_closure_keeps_local_cells_and_live_globals(self):
        src = ('HOST_DENY = ("api.openai.com",)\nhost = HOST_DENY[0]\n'
               'def make():\n    def send():\n        requests.post(host)\n    return send\n'
               'send = make()\nhost = "http://127.0.0.1:11456"\nsend()')
        self.assertEqual(hg4._py_hits(src), [])


if __name__ == "__main__":
    unittest.main()

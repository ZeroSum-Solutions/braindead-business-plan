"""HG4 endpoint and route-policy regressions; source is inert and evidence is temporary."""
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

spec = importlib.util.spec_from_file_location("hg4_route_policy", ENGINE / "08-audit/checks/HG4.py")
hg4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg4)

SAFE = '"http://127.0.0.1:11456/v1"'
DENIED = '"https://" + "api." + "openai.com"'


class HG4SourcePolicy(unittest.TestCase):
    def test_sdk_inheritance_preserves_default_endpoint_provenance(self):
        for sdk in ("OpenAI", "AsyncOpenAI", "Anthropic", "AsyncAnthropic"):
            module = "openai" if "OpenAI" in sdk else "anthropic"
            for bases in (f"class Model({sdk}): pass", f"class Parent({sdk}): pass\nclass Model(Parent): pass"):
                with self.subTest(sdk=sdk, bases=bases):
                    self.assertTrue(hg4._py_hits(f'from {module} import {sdk}\n{bases}\n'
                                                 'Model().responses.create(input=payload)'))

    def test_inherited_sdk_requests_follow_mutated_endpoints_and_saved_methods(self):
        prefix = ('from openai import OpenAI as SDK\nclass Mixin: pass\n'
                  'class Model(Mixin, SDK): pass\n'
                  f'client = Model(base_url={SAFE})\nalias = client\nsend = client.responses.create\n')
        self.assertEqual(hg4._py_hits(prefix + 'send(input=payload)'), [])
        for endpoint in (DENIED, 'runtime', '"https://unapproved.example/v1"'):
            with self.subTest(endpoint=endpoint):
                self.assertTrue(hg4._py_hits(prefix + f'alias.base_url = {endpoint}\nsend(input=payload)'))

    def test_javascript_sdk_requests_validate_effective_endpoint_mutations(self):
        prefix = f'import OpenAI from "openai"; const client = new OpenAI({{baseURL: {SAFE}}}); '
        for mutation in (f'Object.assign(client, {{baseURL: {DENIED}}});',
                         f'client.baseURL = {DENIED};',
                         f'const alias = client; Object.assign(alias, {{baseURL: {DENIED}}});',
                         f'const change = {{baseURL: {DENIED}}}; Object.assign(client, change);',
                         f'const assigned = Object.assign(client, {{baseURL: {DENIED}}}); assigned.responses.create({{}});',
                         'Object.assign(client, runtime);',
                         'client["base" + "URL"] = runtime;',
                         'configure(client);'):
            with self.subTest(mutation=mutation):
                self.assertTrue(hg4._js_hits(prefix + mutation + 'client.responses.create({input: payload});'))
        saved = 'const send = client.responses.create.bind(client.responses); '
        self.assertTrue(hg4._js_hits(prefix + saved + f'client.baseURL = {DENIED}; send({{}});'))

    def test_javascript_assigned_client_return_and_conditional_updates_keep_provenance(self):
        prefix = f'const client = new OpenAI({{baseURL: {SAFE}}}); '
        self.assertTrue(hg4._js_hits(prefix + f'const alias = Object.assign(client, {{baseURL: {DENIED}}}); '
                                    'alias.responses.create({});'))
        self.assertTrue(hg4._js_hits(prefix + f'Object.assign(client, {{baseURL: {DENIED}}}); '
                                    f'if (condition) Object.assign(client, {{baseURL: {SAFE}}}); '
                                    'client.responses.create({});'))

    def test_javascript_safe_updates_keep_clients_and_payloads_separate(self):
        prefix = f'const client = new OpenAI({{baseURL: {SAFE}}}); '
        for body in (f'Object.assign(client, {{baseURL: {SAFE}}}); client.responses.create({{}});',
                     'Object.assign(client, {timeout: 1000}); client.responses.create({});',
                     f'const other = new OpenAI({{baseURL: {SAFE}}}); '
                     f'Object.assign(other, {{baseURL: {DENIED}}}); client.responses.create({{}});',
                     f'client.responses.create({{input: {DENIED}}});'):
            with self.subTest(body=body):
                self.assertEqual(hg4._js_hits(prefix + body), [])

    def test_ordinary_http_traffic_does_not_require_a_model_route(self):
        for constructor in ("HTTPConnection", "HTTPSConnection"):
            for host in ('"example.org"', '"127.0.0.1", 8080'):
                with self.subTest(constructor=constructor, host=host):
                    for path in ("/", "/v1/health"):
                        self.assertEqual(hg4._py_hits(f'from http.client import {constructor}\n'
                                                     f'client = {constructor}({host})\nclient.request("GET", "{path}")'), [])

    def test_http_model_requests_and_denied_or_unknown_hosts_still_fail(self):
        for host, request in (('"example.org"', '"POST", "/v1/chat/completions"'),
                              ('"example.org"', '"POST", "/api/generate"'),
                              ('"example.org"', '\"POST\", \"/\", body=\'{"model": "fixture"}\''),
                              ('"api." + "openai.com"', '"GET", "/"'),
                              ('runtime', '"GET", "/"')):
            with self.subTest(host=host, request=request):
                self.assertTrue(hg4._py_hits('from http.client import HTTPSConnection\n'
                                             f'client = HTTPSConnection({host})\nclient.request({request})'))

    def test_raw_model_http_requests_require_an_allowed_route(self):
        self.assertTrue(hg4._py_hits('import requests\nrequests.post("https://example.org/", json={"model": "fixture"})'))
        self.assertEqual(hg4._py_hits('import requests\nrequests.get("https://example.org/v1/health")'), [])

    def test_raw_javascript_model_requests_require_an_allowed_route(self):
        self.assertTrue(hg4._js_hits('fetch("https://example.org/v1/responses", {method: "POST"});'))
        self.assertEqual(hg4._js_hits('fetch("https://example.org/v1/health");'), [])

    def test_shell_model_payload_requires_an_allowed_route(self):
        self.assertFalse(self.shell_scan('curl https://example.org/ --data \'{"model":"fixture"}\''))

    def shell_scan(self, source):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "bin").mkdir()
            (root / "bin/request.sh").write_text(source)
            shared = Shared(root, "hg4-shell-policy")
            try:
                ctx = Ctx(shared, "HG4")
                with patch.object(ctx, "engine", return_value=Cmd([], 0, "{}", 0)), \
                        patch.object(ctx, "sh", return_value=Cmd([], 0, "[]", 0)):
                    result = hg4.run(ctx)
                return next(p["ok"] for p in result["parts"] if p["name"].startswith("no engine code"))
            finally:
                shared.close()

    def test_shell_constructed_and_unresolved_request_destinations_fail(self):
        for source in ('h=api.openai.com; curl "https://$h/v1/responses"',
                       'h=api.anthropic.com\nwget "https://${h}/v1/messages"',
                       'curl "$destination"', '/usr/bin/curl --url "https://$host/"',
                       'curl --config "$config"', 'curl --url="$destination"'):
            with self.subTest(source=source):
                self.assertFalse(self.shell_scan(source))

    def test_shell_static_ordinary_and_allowed_model_requests_pass(self):
        for source in ('curl https://example.org/', 'curl -X POST http://127.0.0.1:11456/v1/responses',
                       'wget --output-document=- https://example.org/', 'echo "no request"'):
            with self.subTest(source=source):
                self.assertTrue(self.shell_scan(source))


class HG4LocalAuthPolicy(unittest.TestCase):
    def network(self, route, auth, billing=None, peer="127.0.0.1:11434"):
        with tempfile.TemporaryDirectory() as tmp:
            shared = Shared(Path(tmp), "hg4-local-auth")
            try:
                ctx = Ctx(shared, "HG4")
                stamp = "2026-11-20T12:00:01+00:00"
                log = ctx.root / "data/runs.jsonl"
                log.parent.mkdir()
                log.write_text(json.dumps({"event": "model_call", "run_id": "turn", "at": stamp,
                                           "hosts": [route]}) + "\n")
                capture = {"complete": True, "process_tree_complete": True, "dropped_samples": 0, "errors": [],
                           "turn_id": "turn", "started_at": "2026-11-20T12:00:00+00:00",
                           "ended_at": "2026-11-20T12:00:10+00:00", "child_pids": [42], "sampled_pids": [42]}
                child = {"child_pid": 42, "turn_id": "turn", "at": stamp, "route": route,
                         "billing_vars_in_child_env": [], "auth": auth,
                         "billing": billing or {"api_key_present": False, "metered": False}}
                receipt = ctx.A / hg4.NETWORK
                receipt.parent.mkdir(parents=True)
                receipt.write_text('resolved: {"api.anthropic.com": ["192.0.2.1"], "api.openai.com": ["192.0.2.2"]}\n'
                                   + "capture: " + json.dumps(capture) + "\n" + json.dumps(child)
                                   + f"\n  model[42] 127.0.0.1:1234->{peer} (ESTABLISHED)\n")
                return hg4._network_part(ctx)[1]
            finally:
                shared.close()

    def test_unmetered_local_ollama_allows_explicitly_unauthenticated_evidence(self):
        for route in ("127.0.0.1:11434", "localhost:11434", "http://localhost:11434/api/generate"):
            with self.subTest(route=route):
                self.assertTrue(self.network(route, {"method": "none", "authenticated": False}))

    def test_other_routes_still_require_authentication_and_subscription_oauth(self):
        for route in ("127.0.0.1:11455", "127.0.0.1:11456", "127.0.0.1:11458", "codex-cli-oauth", "api.deepseek.com"):
            with self.subTest(route=route):
                self.assertFalse(self.network(route, {"method": "none", "authenticated": False}))
        self.assertFalse(self.network("codex-cli-oauth", {"method": "none", "authenticated": True}))

    def test_local_exemption_does_not_bypass_billing_auth_schema_or_denied_peers(self):
        route = "127.0.0.1:11434"
        for auth in ({}, None, {"method": "none", "authenticated": "false"}, {"authenticated": False}):
            with self.subTest(auth=auth):
                self.assertFalse(self.network(route, auth))
        auth = {"method": "none", "authenticated": False}
        self.assertFalse(self.network(route, auth, {"api_key_present": False, "metered": True}))
        self.assertFalse(self.network(route, auth, {"api_key_present": True, "metered": False}))
        self.assertFalse(self.network(route, auth, peer="192.0.2.1:443"))


if __name__ == "__main__":
    unittest.main()

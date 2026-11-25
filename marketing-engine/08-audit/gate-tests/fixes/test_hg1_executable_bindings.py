"""HG1 scans inert executable fixtures in temp trees; nothing is run or sent."""
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
spec = importlib.util.spec_from_file_location("hg1_executable_bindings", ENGINE / "08-audit/checks/HG1.py")
hg1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg1)
SOCIAL = "https://graph.facebook.com/me/feed"
SAFE = "https://example.invalid/cache"


class HG1ExecutableBindings(unittest.TestCase):
    def scan(self, code, name="bin/probe.js"):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(code)
            scopes, apis, tokens, errors, count = hg1._scan(SimpleNamespace(root=root, inputs={}))
            self.assertEqual(errors, [])
            self.assertEqual(count, 1)
            self.assertFalse(scopes or tokens)
            return bool(apis)

    def test_extensionless_shebangs_choose_the_language_parser(self):
        for shebang, call in (("#!/usr/bin/env python3", 'requests.post("URL")'),
                              ("#!/usr/bin/python3 -u", 'requests.post("URL")'),
                              ("#!/usr/bin/env -S python3 -u", 'requests.post("URL")'),
                              ("#!/usr/bin/env node", 'fetch("URL",{method:"POST"});'),
                              ("#!/usr/bin/env bun", 'axios.post("URL");')):
            for url, blocked in ((SOCIAL, True), (SAFE, False)):
                for name in ("bin/probe", "tools/probe"):
                    with self.subTest(shebang=shebang, name=name, blocked=blocked):
                        self.assertEqual(self.scan(shebang + "\n" + call.replace("URL", url), name), blocked)

    def test_context_manager_aliases_preserve_client_base_urls(self):
        for prefix in ("with httpx.Client", "async with httpx.AsyncClient"):
            for host, blocked in (("https://graph.facebook.com", True), ("https://example.invalid", False)):
                code = prefix + '(base_url="' + host + '") as client:\n    client.post("/me/feed")'
                with self.subTest(prefix=prefix, blocked=blocked):
                    self.assertEqual(self.scan(code, "bin/probe.py"), blocked)

    def test_loop_targets_cannot_reuse_an_earlier_safe_binding(self):
        for target, sequence in (("url", '["URL"]'), ("url, item", '[("URL", 1)]')):
            for url in (SOCIAL, SAFE):
                code = 'url="' + SAFE + '"\nfor ' + target + ' in ' + sequence.replace("URL", url)
                code += ':\n    requests.post(url)\nrequests.post(url)'
                with self.subTest(target=target, url=url):
                    self.assertEqual(self.scan(code, "bin/probe.py"), url == SOCIAL)

    def test_every_loop_item_remains_a_possible_destination(self):
        for sequence, target in ((repr([SOCIAL, SAFE]), "url"),
                                 (repr([(SOCIAL, 1), (SAFE, 2)]), "url, item")):
            self.assertTrue(self.scan('url="' + SAFE + '"\nfor ' + target + ' in ' + sequence
                                      + ':\n    requests.post(url)', "bin/probe.py"))

    def test_template_interpolations_are_executable_in_script_and_html(self):
        for expression in ('fetch("URL",{method:"POST"})',
                           '(()=>{return fetch("URL",{method:"POST"})})()',
                           '`nested ${fetch("URL",{method:"POST"})}`',
                           '(/}/.test("}") ? fetch("URL",{method:"POST"}) : "")'):
            for url, blocked in ((SOCIAL, True), (SAFE, False)):
                for name in ("bin/probe.js", "bin/probe.html"):
                    code = 'const message=`result ${' + expression.replace("URL", url) + '}`;'
                    if name.endswith("html"):
                        code = "<script>" + code + "</script>"
                    with self.subTest(expression=expression, name=name, blocked=blocked):
                        self.assertEqual(self.scan(code, name), blocked)
        self.assertTrue(self.scan('const url="' + SOCIAL + '"; const text=`${fetch(url,{method:"POST"})}`;'))

    def test_template_text_and_escaped_interpolations_are_inert(self):
        for code in ('const text=`fetch("URL",{method:"POST"})`;',
                     r'const text=`\${fetch("URL",{method:"POST"})}`;',
                     'const text=`${"fetch(\\"URL\\",{method:\\"POST\\"})"}`;'):
            self.assertFalse(self.scan(code.replace("URL", SOCIAL)))

    def test_optional_calls_and_members_preserve_sink_identity(self):
        for call in ('fetch?.("URL",{method:"POST"})', 'axios?.post("URL")',
                     'axios.post?.("URL")', 'axios?.post?.("URL")',
                     'axios?.["post"]?.("URL")', '(fetch)?.("URL",{method:"POST"})',
                     'client?.post?.("URL")', 'navigator?.sendBeacon?.("URL")'):
            for url, blocked in ((SOCIAL, True), (SAFE, False)):
                with self.subTest(call=call, blocked=blocked):
                    self.assertEqual(self.scan(call.replace("URL", url)), blocked)
        self.assertFalse(self.scan('fetch?.("' + SOCIAL + '",{method:"GET"})'))

    def test_callable_reassignments_keep_all_possible_request_methods(self):
        for binding in ('let send=fetch; send=axios.post;',
                        'let send=fetch; if(ready){send=axios.post;}',
                        'let send; send=axios.post;',
                        'let send=fetch; send=axios.post.bind(axios);',
                        'let send=fetch; send=ready?axios.post:fetch;',
                        'let send=axios.post; send=fetch;'):
            for url, blocked in ((SOCIAL, True), (SAFE, False)):
                with self.subTest(binding=binding, blocked=blocked):
                    self.assertEqual(self.scan(binding + 'send("' + url + '");'), blocked)

    def test_curl_next_resets_options_and_destinations(self):
        for separator in ("--next", "-:"):
            for code in ('curl -d body SOCIAL NEXT -G SAFE',
                         'curl -G SAFE NEXT -d body SOCIAL',
                         'curl -X POST SOCIAL NEXT -X GET SOCIAL',
                         'curl -X GET SOCIAL NEXT -X POST SOCIAL'):
                with self.subTest(code=code, separator=separator):
                    self.assertTrue(self.scan(code.replace("SOCIAL", SOCIAL).replace("SAFE", SAFE)
                                              .replace("NEXT", separator), "bin/probe.sh"))
            self.assertFalse(self.scan('curl -d body ' + SAFE + ' ' + separator + ' -G ' + SOCIAL, "bin/probe.sh"))
            self.assertFalse(self.scan('curl -G ' + SOCIAL + ' ' + separator + ' ' + SOCIAL, "bin/probe.sh"))

    def test_executable_configuration_fields_are_inspected(self):
        for url, blocked in ((SOCIAL, True), (SAFE, False)):
            for command in ('curl -X POST ' + url,
                            'node -e ' + repr('fetch("' + url + '",{method:"POST"})'),
                            'python3 -c ' + repr('requests.post("' + url + '")')):
                with self.subTest(command=command, blocked=blocked):
                    self.assertEqual(self.scan(json.dumps({"scripts": {"deploy": command}}), "package.json"), blocked)
            self.assertEqual(self.scan('jobs:\n  build:\n    steps:\n      - run: curl -X POST ' + url + '\n',
                                       ".github/workflows/probe.yml"), blocked)
        self.assertFalse(self.scan(json.dumps({"description": "curl -X POST " + SOCIAL}), "package.json"))
        self.assertFalse(self.scan(json.dumps({"scripts": {"read": "curl -X GET " + SOCIAL}}), "package.json"))

    def test_unknown_arithmetic_propagates_without_a_scan_error(self):
        for code in ('results[len(items) + 1] = value', 'results[1 + len(items)] = value',
                     'i=len(items)\ni+=1\nresults[i]=value'):
            with self.subTest(code=code):
                self.assertFalse(self.scan(code, "bin/probe.py"))
        self.assertTrue(self.scan('base="https://graph.facebook.com"\n'
                                  'requests.post(base + str(len(items) + 1))', "bin/probe.py"))

    def test_config_shell_selection_and_argv_commands(self):
        for url, blocked in ((SOCIAL, True), (SAFE, False)):
            self.assertEqual(self.scan('steps:\n - shell: python\n   run: requests.post("' + url + '")\n',
                                       ".github/workflows/probe.yml"), blocked)
            self.assertEqual(self.scan(json.dumps({"command": ["curl", "-X", "POST", url]}),
                                       "task.json"), blocked)


if __name__ == "__main__":
    unittest.main()

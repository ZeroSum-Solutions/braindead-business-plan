"""HG4 request sinks are scanned statically; fixture source is never executed."""
import importlib.util
import sys
import unittest
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
spec = importlib.util.spec_from_file_location("hg4_expression_state", ENGINE / "08-audit/checks/HG4.py")
hg4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg4)

SAFE = '"http://127.0.0.1:11456"'
DENIED = '"https://" + "api." + "openai.com"'


class HG4ExpressionStateAndUnpacking(unittest.TestCase):
    def test_optional_expression_assignments_preserve_skipped_destinations(self):
        for expression in (f'condition and (url := {SAFE})', f'condition or (url := {SAFE})',
                           f'(url := {SAFE}) if condition else None',
                           f'None if condition else (url := {SAFE})',
                           f'condition and other and (url := {SAFE})'):
            with self.subTest(expression=expression):
                source = f'import requests\nurl = {DENIED}\n{expression}\nrequests.post(url)'
                self.assertTrue(hg4._py_hits(source))

    def test_conditional_expression_branches_start_from_the_same_state(self):
        source = (f'import requests\nurl = {DENIED}\n'
                  f'(url := {SAFE}) if condition else requests.post(url)')
        self.assertTrue(hg4._py_hits(source))

    def test_optional_calls_merge_global_and_nonlocal_cells(self):
        for binding, outer in (('global', ''), ('nonlocal', 'def outer():\n')):
            for expression in ('condition and configure()', 'condition or configure()',
                               'configure() if condition else None', 'None if condition else configure()'):
                with self.subTest(binding=binding, expression=expression):
                    body = (f'url = {DENIED}\ndef configure():\n    {binding} url\n'
                            f'    url = {SAFE}\n{expression}\nrequests.post(url)\n')
                    if outer:
                        body = outer + ''.join('    ' + line + '\n' for line in body.splitlines()) + 'outer()'
                    self.assertTrue(hg4._py_hits('import requests\n' + body))

    def test_allowed_expression_paths_remain_allowed(self):
        for expression in (f'condition and (url := {SAFE})', f'condition or (url := {SAFE})',
                           f'(url := {SAFE}) if condition else (url := {SAFE})'):
            with self.subTest(expression=expression):
                self.assertEqual(hg4._py_hits(f'import requests\nurl = {SAFE}\n{expression}\nrequests.post(url)'), [])

    def test_saved_methods_follow_endpoint_mutations_through_client_aliases(self):
        for constructor, call in (('httpx.Client', 'send("/v1")'),
                                  ('openai.OpenAI', 'send(input=payload)')):
            method = 'post' if constructor == 'httpx.Client' else 'responses.create'
            for mutation in (f'client.base_url = {DENIED}', f'alias.base_url = {DENIED}',
                             f'if condition:\n    client.base_url = {DENIED}',
                             f'condition and (configure())'):
                with self.subTest(constructor=constructor, mutation=mutation):
                    source = (f'import httpx, openai\nclient = {constructor}(base_url={SAFE})\n'
                              f'alias = client\nsend = client.{method}\n'
                              f'def configure():\n    client.base_url = {DENIED}\n'
                              f'{mutation}\n{call}')
                    self.assertTrue(hg4._py_hits(source))

    def test_saved_method_stays_bound_when_client_name_is_reassigned(self):
        source = (f'import httpx\nclient = httpx.Client(base_url={SAFE})\nsend = client.post\n'
                  f'client = httpx.Client(base_url={SAFE})\nclient.base_url = {DENIED}\nsend("/v1")')
        self.assertEqual(hg4._py_hits(source), [])

    def test_client_identity_survives_factory_returns_and_branch_merges(self):
        factory = f'import httpx\ndef make():\n    return httpx.Client(base_url={SAFE})\n'
        source = factory + 'client = make()\nsend = client.post\n'
        self.assertEqual(hg4._py_hits(source + 'send("/v1")'), [])
        self.assertTrue(hg4._py_hits(source + f'client.base_url = {DENIED}\nsend("/v1")'))
        distinct = source + f'other = make()\nother.base_url = {DENIED}\nsend("/v1")'
        self.assertEqual(hg4._py_hits(distinct), [])
        branches = factory + 'if condition:\n    client = make()\nelse:\n    client = make()\n'
        self.assertEqual(hg4._py_hits(branches + 'client.post("/v1")'), [])

    def test_optional_endpoint_updates_cannot_erase_a_denied_path(self):
        prefix = (f'import httpx\nclient = httpx.Client(base_url={SAFE})\nsend = client.post\n'
                  f'client.base_url = {DENIED}\n')
        for expression in (f'if condition:\n    client.base_url = {SAFE}',
                           f'def reset():\n    client.base_url = {SAFE}\ncondition and reset()',
                           f'def reset():\n    client.base_url = {SAFE}\nreset() if condition else None'):
            with self.subTest(expression=expression):
                self.assertTrue(hg4._py_hits(prefix + expression + '\nsend("/v1")'))
        self.assertEqual(hg4._py_hits(prefix + f'client.base_url = {SAFE}\nsend("/v1")'), [])

    def test_known_tuple_and_list_elements_bind_individually(self):
        for value in (f'{SAFE}, 30', f'[{SAFE}, 30]', f'({SAFE}, [30, 2])'):
            target = 'url, (timeout, retries)' if '[30, 2]' in value else 'url, timeout'
            for assignment in (f'{target} = {value}', f'options = {value}\n{target} = options'):
                with self.subTest(assignment=assignment):
                    self.assertEqual(hg4._py_hits('import requests\n' + assignment +
                                                 '\nrequests.post(url, timeout=timeout)'), [])

    def test_unpacked_denied_and_unknown_destinations_still_fail(self):
        for value in (f'({DENIED}, 30)', '(runtime, 30)', 'runtime'):
            with self.subTest(value=value):
                self.assertTrue(hg4._py_hits(f'import requests\nurl, timeout = {value}\nrequests.post(url)'))

    def test_unpacking_preserves_branch_values_and_mutated_list_uncertainty(self):
        for source in (f'options = ({SAFE}, 30) if condition else ({DENIED}, 30)',
                       f'options = [{SAFE}, 30]\noptions[0] = {DENIED}',
                       f'options = [{SAFE}, 30]\nmutate(options)'):
            with self.subTest(source=source):
                self.assertTrue(hg4._py_hits('import requests\n' + source +
                                           '\nurl, timeout = options\nrequests.post(url)'))
        self.assertEqual(hg4._py_hits(f'import requests\nurl, unused = {SAFE}, {DENIED}\nrequests.post(url)'), [])

    def test_starred_and_returned_sequences_keep_known_elements(self):
        for source in (f'url, *rest = [{SAFE}, 30, 2]',
                       f'*rest, url = [30, 2, {SAFE}]',
                       f'def options():\n    return {SAFE}, 30\nurl, timeout = options()'):
            with self.subTest(source=source):
                self.assertEqual(hg4._py_hits('import requests\n' + source + '\nrequests.post(url)'), [])

    def test_sequence_iteration_and_starred_arguments_preserve_request_callees(self):
        for source in (f'for send in [requests.post]:\n    send({DENIED})',
                       f'for send, url in [(requests.post, {DENIED})]:\n    send(url)',
                       f'[send({DENIED}) for send in [requests.post]]',
                       f'def forward(send):\n    send({DENIED})\nforward(*[requests.post])'):
            with self.subTest(source=source):
                self.assertTrue(hg4._py_hits('import requests\n' + source))


if __name__ == "__main__":
    unittest.main()

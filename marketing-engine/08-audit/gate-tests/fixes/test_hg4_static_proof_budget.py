"""Static source analysis must terminate and fail closed when proof is exhausted."""
import json
import os
import subprocess
import sys
import unittest
from pathlib import Path


ENGINE = Path(__file__).resolve().parents[3]
PROBE = '''
import importlib.util, json, sys
from pathlib import Path
root = Path(sys.argv[1])
sys.path.insert(0, str(root / "03-pipelines"))
spec = importlib.util.spec_from_file_location("hg4_budget", root / "08-audit/checks/HG4.py")
hg4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg4)
print(json.dumps(hg4._py_hits(sys.stdin.read())))
'''


class HG4StaticProofBudget(unittest.TestCase):
    def scan(self, source):
        child = subprocess.run(
            [sys.executable, "-B", "-c", PROBE, str(ENGINE)], input=source,
            capture_output=True, text=True, timeout=5,
            env={"PATH": os.defpath, "PYTHONDONTWRITEBYTECODE": "1"})
        self.assertEqual(child.returncode, 0, child.stderr)
        return json.loads(child.stdout)

    def assert_unproven(self, source):
        hits = self.scan(source)
        self.assertTrue(any("static proof limit exceeded" in hit for hit in hits), hits)

    def test_recursive_closure_discovery_terminates_without_a_pass(self):
        self.assert_unproven('def outer():\n    def child():\n        outer()\nouter()\n')

    def test_nested_loop_allocations_cannot_exhaust_the_gate_runtime(self):
        source = ''.join('    ' * level + f'for item{level} in items:\n' for level in range(6))
        source += '    ' * 6 + 'value = {"item": item5}\n'
        self.assert_unproven(source)

    def test_exhaustion_before_a_request_sink_is_a_failure(self):
        self.assert_unproven('def outer():\n    def child():\n        outer()\nouter()\n'
                             'import requests\nrequests.post("https://" + "api." + "openai.com")\n')

    def test_safe_and_denied_controls_are_still_decided(self):
        prefix = 'import requests\nurl = "http://127.0.0.1:11456"\n'
        self.assertEqual(self.scan(prefix + 'for item in items:\n    requests.post(url)\n'), [])
        self.assertTrue(self.scan(prefix + 'def configure():\n    global url\n'
                                  '    url = "https://" + "api." + "openai.com"\n'
                                  'configure()\nrequests.post(url)\n'))


if __name__ == "__main__":
    unittest.main()

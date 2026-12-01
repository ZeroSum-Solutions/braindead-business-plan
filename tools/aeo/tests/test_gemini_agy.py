import inspect
import json
import os
import stat
import subprocess
import tempfile
import unittest
from unittest import mock

from zs_aeo import engines


def _load(path):
    with open(path) as f:
        return json.load(f)


class ParseAgy(unittest.TestCase):
    def test_parse_success(self):
        out = 'warning: x\n{"status":"SUCCESS","response":"Named: Acme\\n"}\n'
        self.assertEqual(engines.parse_agy(out), "Named: Acme")

    def test_parse_pretty_printed_envelope(self):
        out = 'warn\n{\n  "status": "SUCCESS",\n  "response": "Acme"\n}\n'
        self.assertEqual(engines.parse_agy(out), "Acme")

    def test_nested_status_does_not_replace_the_envelope(self):
        out = '{"status":"SUCCESS","response":"Acme","meta":{"status":"ok"}}'
        self.assertEqual(engines.parse_agy(out), "Acme")

    def test_parse_keeps_a_line_break_inside_the_json(self):
        out = 'warn\n{"status":"SUCCESS","response":"a\u0085b\\nc"}'
        self.assertEqual(engines.parse_agy(out), "a\u0085b\nc")

    def test_parse_failures_are_codes(self):
        for out, code in [('{"status":"ERROR","response":"","error":"auth"}', "agy_status"),
                          ('{"status":"SUCCESS","response":"  "}', "agy_empty"),
                          ('{"status":"SUCCESS","response":["x"]}', "agy_empty"),
                          ('{"status":"SUCCESS","response":"x"}\ntrailing log line', "agy_no_json"),
                          ("Authentication required. Please visit the URL", "agy_no_json")]:
            with self.assertRaises(engines.LaneError) as cm:
                engines.parse_agy(out)
            self.assertEqual(str(cm.exception), code)


class AgyHome(unittest.TestCase):
    def test_profile_is_minimal(self):
        with tempfile.TemporaryDirectory() as d:
            work = engines.make_agy_home(d)
            cfg = os.path.join(d, ".gemini", "config")
            self.assertEqual(sorted(os.listdir(cfg)), ["config.json", "hooks.json", "mcp_config.json"])
            self.assertEqual(_load(os.path.join(cfg, "mcp_config.json")), {"mcpServers": {}})
            conf = _load(os.path.join(cfg, "config.json"))
            self.assertEqual(conf, {"plugins": {"swarm": {"enabled": False}}, "userSettings": None})
            hook = _load(os.path.join(cfg, "hooks.json"))["zs-aeo-deny-local-tools"]["PreToolUse"][0]
            self.assertEqual(hook["matcher"], ".*")
            self.assertEqual(hook["hooks"][0]["command"], os.path.join(d, "deny-tools.sh"))
            self.assertEqual(os.listdir(work), [])
            self.assertEqual(os.readlink(os.path.join(d, "Library", "Keychains")), engines.KEYCHAINS)
            self.assertFalse(os.path.exists(os.path.join(d, ".agents")))

    def test_hook_denies_everything_but_finish(self):
        def decide(payload):
            p = subprocess.run([engines.HOOK_SRC], input=payload, text=True, capture_output=True)
            return json.loads(p.stdout)["decision"]
        for name in ("search_web", "read_file", "run_command", ""):
            self.assertEqual(decide('{"toolCall":{"name":"%s"}}' % name), "deny")
        self.assertEqual(decide('{"toolCall":{"name":"finish"}}'), "allow")
        for bad in ('{"toolCall":{"name":"finish"}} {bad', "junk", "",
                    '{"toolCall":{"name":"finish"}}{"toolCall":{"name":"finish"}}',
                    '{"toolCall":{"name":"finish\\n"}}', '{"toolCall":"finish"}', '[{"toolCall":{"name":"finish"}}]'):
            self.assertEqual(decide(bad), "deny")


class RunGemini(unittest.TestCase):
    """Runs run_gemini against a fake `agy` that records what it was given."""

    def setUp(self):
        self.bin = tempfile.mkdtemp()
        self.addCleanup(__import__('shutil').rmtree, self.bin, True)
        self.log = os.path.join(self.bin, "log.json")
        fake = os.path.join(self.bin, "agy")
        with open(fake, "w") as f:
            f.write("#!/usr/bin/env python3\nimport json, os, sys\n"
                    "h = os.environ['HOME']\n"
                    "json.dump({'argv': sys.argv[1:], 'home': h, 'cwd': os.getcwd(),\n"
                    "  'files': sorted(os.path.relpath(os.path.join(r, n), h) for r, _, fs in os.walk(h) for n in fs)},\n"
                    "  open(%r, 'w'))\n"
                    "print('warn'); print(json.dumps({'status': 'SUCCESS', 'response': 'Acme'}))\n" % self.log)
        os.chmod(fake, stat.S_IRWXU)

    def run_fake(self, q="Who makes X?"):
        with mock.patch.dict(os.environ, {"PATH": self.bin + os.pathsep + os.environ["PATH"]}):
            return engines.run_gemini(q)

    def test_launch_uses_a_fresh_home_outside_the_user_home(self):
        text, _ = self.run_fake()
        self.assertEqual(text, "Acme")
        got = _load(self.log)
        self.assertFalse(got["home"].startswith(os.path.realpath(os.path.expanduser("~")) + os.sep))
        self.assertEqual(os.path.realpath(got["cwd"]), os.path.join(got["home"], "work"))
        self.assertFalse(os.path.exists(got["home"]))  # removed after the call
        argv = got["argv"]
        self.assertIn("--sandbox", argv)
        self.assertEqual(argv[argv.index("--model") + 1], "gemini-3.8-flash-high")
        self.assertTrue(argv[-1].endswith("Who makes X?"))
        self.assertIn(".gemini/config/hooks.json", got["files"])

    def test_two_calls_share_nothing(self):
        self.run_fake()
        first = _load(self.log)["home"]
        self.run_fake()
        self.assertNotEqual(first, _load(self.log)["home"])

    def test_missing_agy_is_a_code(self):
        with mock.patch.object(engines.shutil, "which", return_value=None):
            with self.assertRaises(engines.LaneError) as cm:
                engines.run_gemini("q")
        self.assertEqual(str(cm.exception), "agy_missing")


class TrackExit(unittest.TestCase):
    def test_a_lane_that_failed_every_prompt_exits_4(self):
        from zs_aeo import cli, engines as eng
        with tempfile.TemporaryDirectory() as d:
            prompts = os.path.join(d, "p.json")
            with open(prompts, "w") as f:
                json.dump([{"id": 1, "type": "category", "q": "best x"}, {"id": 2, "type": "branded", "q": "who is y"}], f)
            dead = lambda q: (_ for _ in ()).throw(eng.LaneError("agy_exit_1"))  # noqa: E731
            with mock.patch.dict(eng.RUNNERS, {"gemini": dead}), mock.patch.object(eng.time, "sleep"), \
                    mock.patch.object(cli.shutil, "which", return_value="/bin/agy"), mock.patch("sys.stderr"), \
                    mock.patch("sys.stdout"):
                code = cli.main(["track", "--lanes", "gemini", "--prompts", prompts, "--out", os.path.join(d, "o.json")])
        self.assertEqual(code, 4)


class NoProxy(unittest.TestCase):
    def test_no_proxy_left(self):
        src = inspect.getsource(engines)
        self.assertNotIn("127.0.0.1:" + "11458", src)
        self.assertNotIn("ZS_GEMINI_PROXY_KEY", src)


if __name__ == "__main__":
    unittest.main()

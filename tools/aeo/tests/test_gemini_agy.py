import tempfile
import unittest

from zs_aeo import engines


class GeminiAgyLane(unittest.TestCase):
    def test_parse_success(self):
        out = 'warning: x\n{"status":"SUCCESS","response":"Named: Acme\\n"}\n'
        self.assertEqual(engines.parse_agy(out), "Named: Acme")

    def test_parse_failures_are_codes(self):
        for out, code in [('{"status":"ERROR","response":"","error":"auth"}', "agy_status"),
                          ('{"status":"SUCCESS","response":"  "}', "agy_empty"),
                          ("Authentication required. Please visit the URL", "agy_no_json")]:
            with self.assertRaises(engines.LaneError) as cm:
                engines.parse_agy(out)
            self.assertEqual(str(cm.exception), code)

    def test_missing_home_refuses_before_running(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(engines.LaneError) as cm:
                engines.run_gemini("q", home=d)
            self.assertEqual(str(cm.exception), "agy_home_missing")

    def test_parse_keeps_a_line_break_inside_the_json(self):
        out = 'warn\n{"status":"SUCCESS","response":"a\u0085b\\nc"}'
        self.assertEqual(engines.parse_agy(out), "a\u0085b\nc")

    def test_parse_non_string_response_is_a_code(self):
        with self.assertRaises(engines.LaneError) as cm:
            engines.parse_agy('{"status":"SUCCESS","response":["x"]}')
        self.assertEqual(str(cm.exception), "agy_empty")

    def _home(self, d, hooks=None, work_files=()):
        import json, os
        cfg = os.path.join(d, ".gemini", "config")
        os.makedirs(cfg)
        os.makedirs(os.path.join(d, "work"))
        want = {"zs-aeo-deny-local-tools": {"PreToolUse": [{"matcher": ".*", "hooks": [
            {"type": "command", "command": engines.DENY_HOOK, "timeout": 10}]}]}}
        json.dump(want if hooks is None else hooks, open(os.path.join(cfg, "hooks.json"), "w"))
        json.dump({"mcpServers": {}}, open(os.path.join(cfg, "mcp_config.json"), "w"))
        for f in work_files:
            open(os.path.join(d, "work", f), "w").write("secret")

    def test_home_checks(self):
        with tempfile.TemporaryDirectory() as d:
            self._home(d)
            engines.check_agy_home(d)  # the good home passes
        for kw in ({"hooks": {}}, {"work_files": ["notes.md"]}):
            with tempfile.TemporaryDirectory() as d:
                self._home(d, **kw)
                with self.assertRaises(engines.LaneError) as cm:
                    engines.run_gemini("q", home=d)
                self.assertEqual(str(cm.exception), "agy_home_unsafe")

    def test_hook_denies_search_and_files_allows_finish(self):
        import subprocess
        def decide(name):
            p = subprocess.run([engines.DENY_HOOK], input='{"toolCall":{"name":"%s"}}' % name, text=True, capture_output=True)
            return p.stdout.strip()
        for name in ("search_web", "read_file", "run_command", ""):
            self.assertIn('"deny"', decide(name))
        self.assertIn('"allow"', decide("finish"))

    def test_no_proxy_left(self):
        import inspect
        src = inspect.getsource(engines)
        self.assertNotIn("127.0.0.1:" + "11458", src)
        self.assertNotIn("ZS_GEMINI_PROXY_KEY", src)


if __name__ == "__main__":
    unittest.main()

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

    def test_no_proxy_left(self):
        import inspect
        src = inspect.getsource(engines)
        self.assertNotIn("127.0.0.1:11458", src)
        self.assertNotIn("ZS_GEMINI_PROXY_KEY", src)


if __name__ == "__main__":
    unittest.main()

"""The planted outlier is found; the planted fakes are not."""
from __future__ import annotations

import unittest

from intel import planted


class Planted(unittest.TestCase):
    def test_all(self):
        r = planted.run_planted()
        self.assertTrue(r["planted_outlier_found"], r)
        self.assertEqual((r["fakes_rejected"], r["fakes_total"]), (5, 5), r)
        for c in r["cases"]:
            self.assertTrue(c["pass"], c)
        for k, v in r["trend_cases"].items():
            self.assertTrue(v["pass"], (k, v))
        self.assertTrue(r["all_pass"])

    def test_feed_roundtrip_keeps_format(self):
        from intel import runner
        c = {"handle": "h", "channel_id": "UC" + "x" * 22, "name": "n"}
        xml = planted.feed(c["channel_id"], "n", [{"id": "SHORT000001", "title": "A short one", "age": 5, "views": 10, "short": True},
                                                  {"id": "LONG0000001", "title": "A long one", "age": 5, "views": 10}])
        fm = {s.vid: s.entry["format"] for s in runner.scan_feed(c, xml, planted.NOW)}
        self.assertEqual(fm, {"SHORT000001": "short", "LONG0000001": "long"})


if __name__ == "__main__":
    unittest.main()

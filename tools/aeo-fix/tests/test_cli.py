import contextlib
import io
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from zs_aeo_fix.cli import main  # noqa: E402

AUDIT = {"base": "https://z.example", "score": 90, "grade": "Excellent", "checks": []}
TRACK = {"domain": "z.example", "results": []}


class Out(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.audit = os.path.join(self.tmp.name, "audit.json")
        self.track = os.path.join(self.tmp.name, "track.json")
        for p, d in ((self.audit, AUDIT), (self.track, TRACK)):
            with open(p, "w") as f:
                json.dump(d, f)

    def run_cli(self, *args):
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            try:
                return main(list(args)), err.getvalue()
            except SystemExit as e:
                return e.code, err.getvalue()

    def unchanged(self, path, d):
        with open(path) as f:
            self.assertEqual(json.load(f), d)

    def test_out_same_as_audit_is_refused_and_input_survives(self):
        code, err = self.run_cli("plan", "--audit", self.audit, "--out", self.audit)
        self.assertEqual(code, 2)
        self.assertIn("same file", err)
        self.unchanged(self.audit, AUDIT)

    def test_out_same_as_track_is_refused(self):
        code, err = self.run_cli("plan", "--audit", self.audit, "--track", self.track, "--out", self.track)
        self.assertEqual(code, 2)
        self.unchanged(self.track, TRACK)

    def test_same_file_through_a_relative_path_or_a_symlink_is_refused(self):
        sub = os.path.join(self.tmp.name, "sub")
        os.mkdir(sub)
        dotted = os.path.join(sub, "..", "audit.json")
        link = os.path.join(sub, "link.json")
        os.symlink(self.audit, link)
        for out in (dotted, link):
            code, _ = self.run_cli("plan", "--audit", self.audit, "--out", out)
            self.assertEqual(code, 2, out)
        self.unchanged(self.audit, AUDIT)

    def test_hard_link_is_refused(self):
        hard = os.path.join(self.tmp.name, "hard.json")
        os.link(self.audit, hard)
        code, _ = self.run_cli("plan", "--audit", self.audit, "--out", hard)
        self.assertEqual(code, 2)
        self.unchanged(self.audit, AUDIT)

    def test_llms_out_same_as_audit_is_refused(self):
        code, _ = self.run_cli("llms", "--url", "https://z.example", "--name", "Z", "--audit", self.audit, "--out", self.audit)
        self.assertEqual(code, 2)
        self.unchanged(self.audit, AUDIT)

    def test_other_out_path_is_written(self):
        out = os.path.join(self.tmp.name, "work-order.md")
        code, _ = self.run_cli("plan", "--audit", self.audit, "--track", self.track, "--out", out)
        self.assertEqual(code, 0)
        with open(out) as f:
            self.assertTrue(f.read().startswith("# Fix sprint work order"))

    def test_track_of_another_site_exits_with_a_clear_message(self):
        other = os.path.join(self.tmp.name, "other.json")
        with open(other, "w") as f:
            json.dump({"domain": "other.example", "results": []}, f)
        code, err = self.run_cli("plan", "--audit", self.audit, "--track", other)
        self.assertEqual(code, 2)
        self.assertIn("other.example", err)


if __name__ == "__main__":
    unittest.main()

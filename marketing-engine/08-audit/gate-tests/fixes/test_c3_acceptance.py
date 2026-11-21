"""C3 regressions on temporary evidence; engine commands are stubbed, never the verifier."""
import importlib.util
import json
import sys
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("c3_acceptance", ENGINE / "08-audit/checks/C3.py")
c3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c3)
PLANE = "https://devdevs-mac-mini-worker.tail908c18.ts.net:8443/zerosum/browse/{key}/"


class C3Acceptance(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="c3-test-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "engine"
        self.out = self.root / "07-outputs/acceptance-01"
        self.out.mkdir(parents=True)
        shared = Shared(self.root, "c3-test")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "C3")
        self.rows = []
        for n in range(1, 67):
            d = date(2026, 11, 23) + timedelta(days=n - 1)
            key = {1: "ZAB-51", 53: "ZAB-45", 66: "ZAB-45"}.get(n, "ZAB-17")
            self.rows.append({"day": n, "date": d.isoformat(), "weekday": d.strftime("%A"),
                              "label": f"Day {n} of 66", "pillar": "build", "milestone": key,
                              "milestone_url": PLANE.format(key=key), "owner": "devin",
                              "status": "scripted" if n <= 8 else "planned",
                              "script_id": f"script-{n}" if n <= 8 else None,
                              "hours": {"devin": 0, "alex": 0, "meagan": 0}})
        self.write_inventory(["ZAB-17", "ZAB-45", "ZAB-51"])
        self.write(self.out / "week/scripts.json", {"days": [
            {"day": n, "script_id": f"script-{n}", "pillar": "build"} for n in range(1, 9)]})

    def write(self, path, data):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(data if isinstance(data, str) else json.dumps(data), encoding="utf-8")

    def write_inventory(self, keys):
        self.write(self.root.parent / "plane/zab-keys.json", {"issues": [{"key": k} for k in keys]})

    def html_row(self, row):
        return (f'<tr><td>{row["day"]}</td><td>{row["date"]}<br>{row["weekday"][:3]}</td>'
                f'<td>{row["pillar"]}</td><td><a href="{row["milestone_url"]}">{row["milestone"]}</a></td>'
                f'<td>{row["owner"]}</td><td>{row["status"]}</td></tr>')

    def html(self):
        return '<table><tbody>' + ''.join(map(self.html_row, self.rows)) + '</tbody></table>'

    def evaluate(self, html=None):
        self.write(self.out / "calendar.json", {"rows": self.rows, "soft_launch": "2027-01-14", "go_live": "2027-01-27"})
        self.write(self.out / "calendar.html", self.html() if html is None else html)
        def engine(argv, **kw):
            args = tuple(argv[4:])
            if args == ("plan", "check"):
                return Cmd([], 1, "calendar check: FAIL", 0)
            if args == ("test", "--only", "plan"):
                return Cmd([], 0, "Ran 12 tests\nOK", 0)
            raise AssertionError(args)
        with patch.object(self.ctx, "sh", side_effect=engine):
            return c3.run(self.ctx)

    def test_valid_calendar_with_hours_below_caps_passes(self):
        result = self.evaluate()
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_wrong_launch_milestone_fails_even_with_matching_html(self):
        for n in (1, 53, 66):
            with self.subTest(day=n):
                r = self.rows[n - 1]
                original = r["milestone"], r["milestone_url"]
                r.update(milestone="ZAB-17", milestone_url=PLANE.format(key="ZAB-17"))
                self.assertFalse(self.evaluate()["passed"])
                r["milestone"], r["milestone_url"] = original

    def test_wrong_launch_label_fails(self):
        for n in (1, 53, 66):
            with self.subTest(day=n):
                self.rows[n - 1]["label"] = "Day 2 of 66"
                self.assertFalse(self.evaluate()["passed"])
                self.rows[n - 1]["label"] = f"Day {n} of 66"

    def test_nonexistent_ticket_with_well_formed_url_fails(self):
        self.rows[8].update(milestone="ZAB-9999", milestone_url=PLANE.format(key="ZAB-9999"))
        self.assertFalse(self.evaluate()["passed"])

    def test_missing_inventory_fails_closed(self):
        (self.root.parent / "plane/zab-keys.json").unlink()
        self.assertFalse(self.evaluate()["passed"])

    def test_duplicate_html_date_fails(self):
        page = self.html().replace('</tbody>', self.html_row(self.rows[8]) + '</tbody>')
        self.assertFalse(self.evaluate(page)["passed"])

    def test_hidden_calendar_fails(self):
        for attr in ('hidden', 'style="display:none"', 'style="visibility:hidden"', 'style="opacity:0"'):
            with self.subTest(attr=attr):
                self.assertFalse(self.evaluate(self.html().replace('<table>', f'<table {attr}>'))["passed"])

    def test_stylesheet_hidden_required_field_fails(self):
        page = '<style>.concealed{display:none}</style>' + self.html().replace(
            '<td>devin</td>', '<td><span class="concealed">devin</span></td>', 1)
        self.assertFalse(self.evaluate(page)["passed"])

    def test_later_supported_script_batch_passes(self):
        self.rows[8].update(script_id="script-9", status="scripted")
        self.write(self.out / "week-d09/scripts.json", {"days": [
            {"day": 9, "script_id": "script-9", "pillar": "build", "file": "day-09.md"}]})
        result = self.evaluate()
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_later_script_mismatch_still_fails(self):
        self.rows[8].update(script_id="script-9", status="scripted")
        self.write(self.out / "week-d09/scripts.json", {"days": [
            {"day": 9, "script_id": "different", "pillar": "build"}]})
        self.assertFalse(self.evaluate()["passed"])


if __name__ == "__main__":
    unittest.main()

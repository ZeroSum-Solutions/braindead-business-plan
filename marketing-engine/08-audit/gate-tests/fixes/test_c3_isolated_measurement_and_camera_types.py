"""C3 rejects forged browser measurements and malformed camera participants."""
import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "c3_isolation_fixtures", Path(__file__).with_name("test_c3_contrast_days_optional_weeks.py"))
fixtures = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixtures)
c3 = fixtures.c3


class C3IsolatedMeasurement(unittest.TestCase):
    def render(self, css="", script=""):
        return c3.rendered_rows(
            f"<style>body {{background:white}} {css}</style>"
            "<table><thead><tr><th>Date</th><th>Hours D/A/M</th></tr></thead><tbody>"
            "<tr><td>2026-11-23</td><td>6 / 3 / 2</td></tr></tbody></table>"
            '<section data-week="2026-11-23"><h3>Week of 11-23</h3><div class="hours">'
            '<div class="hr">Devin 6 / 40 h</div></div></section>'
            f"<script>{script}</script>")

    def test_forged_nonzero_canvas_pixels_cannot_reveal_white_text(self):
        rendered, external = self.render(
            "table, table *, section, section * {color:white !important}",
            "CanvasRenderingContext2D.prototype.getImageData = () => "
            "({data:new Uint8ClampedArray([255,255,255,255])});")
        self.assertEqual([c["text"] for c in rendered["rows"][0]], ["", ""])
        self.assertEqual([c["header"] for c in rendered["rows"][0]], ["", ""])
        self.assertEqual(rendered["weeks"][0]["label"], "")
        self.assertEqual(rendered["weeks"][0]["hours"], [""])
        self.assertFalse(external)

    def test_visible_script_generated_text_uses_pristine_canvas_and_dom_apis(self):
        rendered, external = self.render(script=(
            "document.querySelector('td').textContent = '2026-11-24';"
            "CanvasRenderingContext2D.prototype.getImageData = () => {throw Error('canvas override')};"
            "Document.prototype.querySelectorAll = () => {throw Error('DOM override')};"))
        self.assertEqual([c["text"] for c in rendered["rows"][0]], ["2026-11-24", "6 / 3 / 2"])
        self.assertEqual([c["header"] for c in rendered["rows"][0]], ["Date", "Hours D/A/M"])
        self.assertEqual(rendered["weeks"][0]["hours"], ["Devin 6 / 40 h"])
        self.assertFalse(external)


class C3CameraTypes(unittest.TestCase):
    setUp = fixtures.C3CalendarDataSink.setUp
    evaluate = fixtures.C3CalendarDataSink.evaluate

    def test_scalar_or_malformed_participants_fail_consent_part(self):
        for people in ("meagan", "devin", "", None, False, 0, {"meagan": True},
                       [None], [False], [1], [{}], [["meagan"]], ["unknown"], ["devin,meagan"]):
            with self.subTest(people=people):
                self.case.rows[19]["on_camera"] = people
                result = self.evaluate()
                part = next(p for p in result["parts"] if p["name"].startswith("Meagan "))
                self.assertFalse(part["ok"], part)
                self.assertFalse(result["passed"])

    def test_allowed_lists_preserve_consent_limits(self):
        for people, day, consent, expected in (
                ([], 20, [], True), ([" Devin ", "ALEX"], 20, [], True),
                ([" Meagan "], 20, [], False), (["meagan"], 1, [], False),
                (["meagan"], 1, [1], True), (["meagan"], 66, [66], True),
                (["meagan"], 20, [1], False)):
            with self.subTest(people=people, day=day, consent=consent):
                for row in self.case.rows:
                    row["on_camera"] = []
                self.case.rows[day - 1]["on_camera"] = people
                self.case.write(self.case.root / "03-pipelines/script/rules.json",
                                {"meagan_on_camera_days": consent})
                result = self.evaluate()
                part = next(p for p in result["parts"] if p["name"].startswith("Meagan "))
                self.assertIs(part["ok"], expected, part)
                self.assertIs(result["passed"], expected, result.get("blocker"))


if __name__ == "__main__":
    unittest.main()

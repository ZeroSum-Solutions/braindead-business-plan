"""H2 numeric evidence regressions; no verifier, commands or live writes."""
import importlib.util
import sys
import unittest
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
spec = importlib.util.spec_from_file_location("h2_acceptance", ENGINE / "08-audit/checks/H2.py")
h2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(h2)


def reading(id_, value, **extra):
    return {"id": id_, "post_id": "pst_example", "window": "7d", "source": "official",
            "views": value, "data": {"status": "ok"}, **extra}


class H2Evidence(unittest.TestCase):
    def test_nested_digit_changes_complete_visible_number(self):
        for nested in ("<b>9</b>", "<span><strong>9</strong></span>"):
            fid, value, text = h2.figure_text(f'<span data-figure="count" data-value="12">12{nested}</span>')[0]
            self.assertEqual((fid, value, text), ("count", "12", "129"))
            self.assertFalse(h2.visible_matches(value, text))

    def test_nested_formatting_entities_attributes_and_voids_are_parsed(self):
        rows = h2.figure_text("<span DATA-VALUE='1200' DATA-FIGURE='count'><b>1</b>,200<br></span>")
        self.assertEqual(rows, [("count", "1200", "1,200")])
        self.assertTrue(h2.visible_matches(rows[0][1], rows[0][2]))

    def test_nonfinite_figures_never_match_even_when_both_strings_agree(self):
        for bad in ("NaN", "nan", "Infinity", "-Infinity", "1e309"):
            with self.subTest(value=bad):
                self.assertIsNone(h2._num(bad))
                self.assertFalse(h2.visible_matches(bad, bad))
                self.assertFalse(h2.number_matches(bad, 1.2, 1e-4))
                self.assertFalse(h2.number_matches(bad, None))
                self.assertFalse(h2.number_matches("1.2", float(bad)))
        self.assertTrue(h2.number_matches("1.20001", 1.2, 1e-4))
        self.assertTrue(h2.number_matches("unavailable", None))
        self.assertFalse(h2.number_matches("wrong", None))
        for wrong_unit in ("1200%", "$1200"):
            self.assertFalse(h2.number_matches(wrong_unit, 1200))

    def test_export_values_are_independent_of_page_metadata(self):
        doc = {"as_of": "2026-11-20T00:00:00Z", "paid_pilots": 3, "accepted_work": 2,
               "cash_collected_usd": 1234.56, "booked_calls": 0,
               "attribution": {"direct": 1, "self_reported": 2, "unattributed": 0}}
        values = h2.export_values(doc)
        self.assertEqual(values["biz_paid_pilots"], 3)
        self.assertEqual(values["biz_cash_collected_usd"], 1234.56)
        self.assertEqual(values["biz_attr_self_reported"], 2)
        for fid, value in values.items():
            self.assertTrue(h2.number_matches(str(value), value), fid)
            self.assertFalse(h2.number_matches(str(value + 1), value), fid)
            self.assertFalse(h2.number_matches("unavailable", value), fid)

    def test_missing_undated_and_invalid_export_values_are_unavailable(self):
        for doc in (None, [], {}, {"as_of": "wrong", "paid_pilots": 1},
                    {"as_of": "2026-11-20T00:00:00", "paid_pilots": 1}):
            self.assertTrue(all(v is None for v in h2.export_values(doc).values()))
        for bad in (True, -1, "3", 1.5, float("nan"), float("inf")):
            self.assertIsNone(h2.export_values({"as_of": "2026-11-20T00:00:00Z", "paid_pilots": bad})["biz_paid_pilots"])

    def test_agreeing_sources_and_complementary_readings_reconcile(self):
        rows = [reading("one", 1200), reading("two", 1200, source="manual"), reading("three", None)]
        self.assertEqual(h2.views7d(rows, "pst_example"), 1200)
        rows += [reading("old", 99), reading("new", 1200, supersedes="old")]
        self.assertEqual(h2.views7d(rows, "pst_example"), 1200)

    def test_conflicting_or_nonfinite_surviving_views_fail(self):
        for bad in (1201, float("nan"), float("inf")):
            with self.subTest(value=bad), self.assertRaises(ValueError):
                h2.views7d([reading("one", 1200), reading("two", bad)], "pst_example")
        self.assertIsNone(h2.views7d([reading("one", 1200, data={"status": "ok", "disputed": True})], "pst_example"))

    def test_monday_numeric_cells_equal_source_values_at_display_precision(self):
        lifts = {"pst_example": {"metrics": {"three_sec_hold": {"lift": 1.734}, "avg_watch_s": {"lift": 1.415}}}}
        good = "| pst_example | instagram | label | 1,200 | 1.73 | 1.42 | ending |"
        rows = [reading("one", 1200)]
        self.assertEqual(h2.monday_numbers(good, lifts, rows), [])
        for old, new in (("1,200", "1,201"), ("1.73", "9.99"), ("1.42", "NaN"),
                         ("1.73", "unavailable"), ("1,200", "1200 trailing")):
            with self.subTest(cell=new):
                self.assertTrue(h2.monday_numbers(good.replace(old, new), lifts, rows))
        self.assertTrue(h2.monday_numbers("| pst_example | truncated |", lifts, rows))
        self.assertTrue(h2.monday_numbers(good.replace("pst_example", "pst_unknown"), lifts, rows))


if __name__ == "__main__":
    unittest.main()

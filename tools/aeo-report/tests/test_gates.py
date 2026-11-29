"""One test per gate (spec 2.5): Verbatim, Two-run, Claim lint, One page, No error rows."""
import json
from unittest import mock

from tests import support
from tests.fixtures import make_fixtures
from zs_aeo_report import check, gates


class GateTests(support.Case):
    def test_gate_verbatim(self):
        # The fixture check passes, and every named answer quote it prints is an exact substring of the sealed answer.
        doc = self.ok()
        for r in doc["payload"]["rows"]:
            raw = self.raw_row("run1" if r["run"] == 1 else "run2", r["surface"], r["prompt_id"])
            for e in r["named"]:
                if e["source"] == "answer":
                    self.assertIn(e["quote"], raw["answer"])

        # A byte changed in a sealed page: the hash check refuses the run.
        self.reset("verbatim-1")
        page = self.sealed("run2") / self.raw_row("run2", "google_ai_overview", "c1")["html"]
        self.tamper(page, page.read_bytes().replace(b"Sample Loaf Co", b"Sample Loaf Cx", 1))
        self.assertRejected("verbatim", where="run2", reason="hash or size mismatch")

        # A derived quote that the sealed answer does not hold.
        self.reset("verbatim-2")
        def fake_quote(row):
            e = next(e for e in row["named"] if e["source"] == "answer" and e["name"] == "Sample Loaf Co")
            e["quote"] = "Sample Loaf Co bakes the best bread in town."
        self.edit_derived("run1", "google_ai_overview", "c1", fake_quote)
        self.assertRejected("verbatim", where="google_ai_overview:run1:c1", reason="not in the sealed answer")

        # A Google quote for the lead that no sealed branded answer holds.
        self.reset("verbatim-3")
        self.edit_subject(lambda d: d["facts"]["hours"].__setitem__("ai_quote", "Fixture Bakehouse is open around the clock"))
        self.assertRejected("verbatim", where="facts.hours.ai_quote", reason="not in a sealed branded answer")

        # A Places name that is not in the sealed Places block.
        self.reset("verbatim-4")

        def fake_place(row):
            row["named"].append({"name": "Invented Bakery", "source": "places", "quote": "Invented Bakery",
                                 "tag": "business"})
        self.edit_derived("run2", "google_ai_mode", "c2", fake_place)
        self.assertRejected("verbatim", where="google_ai_mode:run2:c2", reason="not in the sealed Places block")

    def test_gate_two_run(self):
        # Run 2 must start on a later Studio date than run 1 ends; the refusal names both dates.
        f = gates.two_run(["2026-11-30", "2026-12-01"], ["2026-11-29", "2026-12-02"], {})
        self.assertEqual(len(f), 1)
        self.assertIn("2026-11-29", f[0].reason)
        self.assertIn("2026-12-01", f[0].reason)
        # The two rows of one prompt and surface must carry different dates.
        f = gates.two_run(["2026-11-30"], ["2026-12-02"], {"google_ai_mode:c1": ("2026-11-30", "2026-11-30")})
        self.assertEqual([x.where for x in f], ["google_ai_mode:c1"])
        self.assertEqual(gates.two_run(["2026-11-30"], ["2026-12-02"], {"x": ("2026-11-30", "2026-12-02")}), [])

        # The one-day fixture: run 2 was captured on 2026-12-01, the last date of run 1.
        g = self.assertRejected("two_run", runs=("run1", "run-one-day-only"), where="runs",
                                reason="run 2 starts on 2026-12-01, not later than the last date of run 1 (2026-12-01)")
        self.assertTrue(all(x["gate"] == "two_run" for x in g))

        # The order of --runs does not matter; two copies of one run are refused.
        self.reset("two-run-2")
        self.assertEqual(self.build(runs=("run2", "run1")), 0, self.stderr)
        self.reset("two-run-3")
        self.assertRejected("input", runs=("run1", "run1"), reason="run_no 1 and run_no 2")

    def test_gate_claim_lint(self):
        self.assertEqual(gates.lint_text("We rank you and guarantee revenue"), ["rank", "guarantee", "revenue"])
        self.assertEqual(gates.lint_text("Google may be wrong"), ["wrong"])
        self.assertEqual(gates.lint_text("Google may be wrong", flag_confirmed=True), [])
        self.assertEqual(gates.lint_text("Fixtureville cranks out bread, and frankly…"), [])   # whole words only

        # Builder text is linted; recorded data in a data-src span is not; attributes and comments are.
        self.assertTrue(gates.lint_html("<p>You always appear</p>"))
        self.assertEqual(gates.lint_html('<p>Search <span data-src="q">always open bakery</span></p>'), [])
        self.assertTrue(gates.lint_html('<img alt="our ranking">'))
        self.assertTrue(gates.lint_html("<!-- never shown -->"))
        self.assertEqual(gates.lint_html("<style>.never{}</style>"), [])

        # Every fixed sentence of the builder passes.
        for t in check.FIXED_TEXT:
            self.assertEqual(gates.lint_text(t), [], t)

        # check.json: keys are always linted; values under data keys are not.
        self.assertTrue(gates.lint_json({"ranking": 1}, check.EXEMPT_KEYS))
        self.assertEqual(gates.lint_json({"quote": "always fresh"}, check.EXEMPT_KEYS), [])
        self.assertTrue(gates.lint_json({"note": "always fresh"}, check.EXEMPT_KEYS))

        # A refused word in builder text stops the build.
        with mock.patch.object(check, "NEXT_STEP", "Next step: a guaranteed call."):
            self.assertRejected("claim_lint", where="check.html", reason="'guaranteed'")
        # The fixture check holds no refused word outside recorded data.
        self.reset("claim-2")
        doc = self.ok()
        self.assertEqual(gates.lint_html(self.page()), [])
        self.assertEqual(gates.lint_json(doc, check.EXEMPT_KEYS), [])
        self.assertNotIn("wrong", self.text().lower())

    def test_gate_one_page(self):
        g = self.assertRejected("one_page", pdf=True, pages=2, reason="2 pages, not 1")
        self.assertEqual([x["gate"] for x in g], ["one_page"])
        self.reset("one-page-2")
        doc = self.ok(pdf=True, pages=1)
        self.assertEqual(doc["payload"]["gates"]["one_page"], "pass")
        self.assertEqual(doc["payload"]["gates"]["pages"], 1)
        self.assertTrue((self.out / "check.pdf").is_file())
        # A renderer that fails is a failure, never a pass.
        self.reset("one-page-3")

        def broken(html_path, pdf_path):
            raise RuntimeError("agent-browser not found on PATH")
        self.assertRejected("one_page", pdf=True, render=broken, reason="could not render")
        # A page wider than its sheet would print shrunk to fit, hiding an overflow: refused before printing.
        self.reset("one-page-wide")

        def wide(html_path, pdf_path):
            raise gates.PageTooWide("the page is 876px wide, wider than its 816px sheet; the printer would shrink it")
        self.assertRejected("one_page", pdf=True, render=wide, where="check.html", reason="876px wide")
        # Without --pdf the gate is recorded as not run.
        self.reset("one-page-4")
        self.assertEqual(self.ok()["payload"]["gates"]["one_page"], "not_run")

    def test_gate_no_error_rows(self):
        # Run 1 holds an incomplete row for b3, a branded search of the other subject. Unused, so it does not fail.
        self.assertEqual(self.raw_row("run1", "google_ai_overview", "b3")["state"], "incomplete")
        self.ok()
        # For the subject whose branded searches include b3, the same row is used and fails the gate.
        self.reset("no-error-2")
        doc = make_fixtures.subject_doc("fixture-subject-b")
        doc["facts"] = {}
        self.subject.write_text(json.dumps(doc))
        g = self.assertRejected("no_error_rows", where="google_ai_overview:run1:b3", reason="capture state incomplete")
        self.assertEqual({x["gate"] for x in g}, {"no_error_rows"})
        # The row checks themselves.
        ok = {"surface_state": "answer"}
        self.assertIsNone(gates.row_error("answer", ok, {"state": "answer"}))
        self.assertIsNone(gates.row_error("no_ai_overview", {"surface_state": "no_ai_overview"},
                                          {"state": "no_ai_overview"}))
        self.assertEqual(gates.row_error("captcha", ok, {"state": "answer"}), "capture state captcha")
        self.assertEqual(gates.row_error("answer", ok, {"state": "answer", "captcha": True}), "captcha")
        self.assertEqual(gates.row_error("answer", {**ok, "error": "x"}, {"state": "answer"}), "row has an error")

"""The check as a whole: the envelope, the page, the inputs it refuses, and what it leaves untouched."""
import base64
import hashlib
import json
import os
import re
import shutil
import time
import unittest
from pathlib import Path
from unittest import mock

from tests import support
from tests.fixtures import make_fixtures
from zs_aeo_report import check, gates, inputs
from zs_aeo_report._aeo import contract

SECTION_ORDER = ["lead", "named", "site_facts", "screenshot", "next_step", "footer"]


class CheckTests(support.Case):
    def test_check_json_is_valid_envelope(self):
        doc = self.ok()
        contract.validate(doc)
        contract.validate(doc, kind="check")
        self.assertEqual((doc["kind"], doc["status"], doc["errors"]), ("check", "ok", []))
        self.assertEqual(doc["job_id"], make_fixtures.JOB)
        p = doc["payload"]
        self.assertEqual(p["check_version"], check.CHECK_VERSION)
        self.assertEqual([s["id"] for s in p["sections"]], SECTION_ORDER)
        # The input digest covers both derive files, both sealed manifests and the subject file.
        sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
        parts = [sha((self.base / "run1" / "derive.json").read_bytes()), sha((self.base / "run2" / "derive.json").read_bytes()),
                 sha((self.sealed("run1") / "manifest.json").read_bytes()),
                 sha((self.sealed("run2") / "manifest.json").read_bytes()), sha(self.subject.read_bytes()), []]
        digest = sha(json.dumps(parts, separators=(",", ":")).encode())
        self.assertEqual(p["provenance"]["input_digest"], digest)
        self.assertEqual(doc["idempotency_key"],
                         contract.idempotency_key(doc["job_id"], "check", doc["producer"]["version"], digest))
        # Every evidence item is a sealed file with its manifest hash.
        for item in doc["evidence"]:
            self.assertTrue(item["storage_key"].startswith("evidence://aeo/prospects/fixture-cell/runs/"))

    def test_subject_slug_is_never_printed(self):
        # With the documented layout (subjects/<slug>.json) the slug is in the subject file name. The page never prints
        # it; check.json carries it only in the input file paths.
        f = self.tmp / "subjects" / "fixture-subject-a.json"
        f.parent.mkdir()
        f.write_bytes(self.subject.read_bytes())
        doc = self.ok(subject=f)
        self.assertNotIn("fixture-subject-a", self.page())
        self.assertIn("fixture-subject-a", doc["payload"]["provenance"]["subject_file"])
        d = json.loads(json.dumps(doc))
        del d["payload"]["provenance"]["subject_file"]
        d["payload"]["lead"]["site"].pop("input_file")
        for c in d["payload"]["sections"][2]["columns"]:
            c.pop("input_file")
        self.assertNotIn("fixture-subject-a", json.dumps(d))

    def test_absence_wording_is_the_fixed_sentence(self):
        doc = self.ok()
        expected = [
            "In two expanded Google searches run from Fixtureville, OR on 2026-11-30 and 2026-12-02, these businesses "
            "appeared: Sample Loaf Co, Demo Crumb Bakery, Placeholder Pastry. Fixture Bakehouse did not appear.",
            "In two expanded Google searches run from Fixtureville, OR on 2026-11-30 and 2026-12-02, these businesses "
            "appeared: Demo Crumb Bakery, Sample Loaf Co. Fixture Bakehouse did not appear."]
        a = doc["payload"]["absence"]
        self.assertEqual([p["sentence"] for p in a["printed"]], expected)
        self.assertEqual([(p["surface"], p["prompt_id"]) for p in a["printed"]],
                         [("google_ai_overview", "c1"), ("google_ai_mode", "c2")])
        self.assertEqual(a["template"], check.ABSENCE)
        text = self.text()
        for s in expected:
            self.assertIn(s, text)
        self.assertEqual(text.count("did not appear"), 2)   # only in the fixed sentence, at most one per surface
        # Pairs that do not qualify carry their reasons: the brand in organic results, page text or the answer.
        why = {(p["surface"], p["prompt_id"]): p["reasons"] for p in a["not_qualifying"]}
        self.assertIn("brand_in_organic", why[("google_ai_overview", "c2")])
        self.assertIn("brand_in_page_text", why[("google_ai_mode", "c1")])
        self.assertIn("not_an_answer", why[("google_ai_overview", "c3")])
        self.assertIn("brand_in_answer_score", why[("google_ai_overview", "c4")])

        # No Studio region: no sentence, and the reason is recorded.
        self.variant("no-region", region="")
        doc = self.ok()
        a = doc["payload"]["absence"]
        self.assertEqual(a["printed"], [])
        self.assertTrue(all("no_studio_region" in p["reasons"] for p in a["not_qualifying"]))
        self.assertNotIn("did not appear", self.text())

    def test_row_dates_come_from_captured_at(self):
        # A UTC time after midnight is the evening before in Los Angeles, whatever the process timezone is.
        old = os.environ.get("TZ")
        try:
            for tz in ("UTC", "Asia/Tokyo", "America/New_York"):
                os.environ["TZ"] = tz
                time.tzset()
                self.assertEqual(gates.studio_date("2026-12-01T00:05:00Z"), "2026-11-30")
                self.assertEqual(gates.studio_date("2026-12-01T08:05:00Z"), "2026-12-01")
        finally:
            if old is None:
                os.environ.pop("TZ", None)
            else:
                os.environ["TZ"] = old
            time.tzset()
        for bad in ("2026-12-01T00:05:00", "2026-12-01T00:05:00+00:00", "2026-12-01", None, 7):
            with self.assertRaises(ValueError):
                gates.studio_date(bad)

        doc = self.ok()
        row = next(r for r in doc["payload"]["rows"]
                   if (r["run"], r["surface"], r["prompt_id"]) == (1, "google_ai_mode", "c2"))
        self.assertEqual((row["captured_at"], row["studio_date"]), ("2026-12-01T00:05:00Z", "2026-11-30"))
        # The surface file's own `date` (the latest row) is 2026-12-01; the page uses the row's Studio date.
        surface = json.loads((self.base / "run1" / "fixture-subject-a" / "google_ai_mode.json").read_text())
        self.assertEqual(surface["date"], "2026-12-01")
        named = next(p for p in doc["payload"]["sections"][1]["prompts"] if p["prompt_id"] == "c2")
        self.assertEqual(named["surfaces"]["google_ai_mode"][0]["date"], "2026-11-30")

    def test_no_lead_without_site_quote(self):
        def no_site_quote(d):
            for k in ("price", "hours"):
                d["facts"][k]["quote"] = None
        self.edit_subject(no_site_quote)
        doc = self.ok()
        p = doc["payload"]
        self.assertIsNone(p["lead"])
        self.assertEqual(p["lead_skipped"], "no_site_quote")
        self.assertEqual(p["lead_considered"], [{"fact": "price", "state": "no_site_quote"},
                                                {"fact": "hours", "state": "no_site_quote"}])
        self.assertEqual(p["sections"][0], {"id": "lead", "shown": False})
        self.assertNotIn("what your site says", self.text())

        # A site quote without a Google quote is skipped with its own reason.
        self.reset("lead-2")
        self.edit_subject(lambda d: d["facts"]["hours"].__setitem__("ai_quote", None))
        p = self.ok()["payload"]
        self.assertEqual((p["lead"], p["lead_skipped"]), (None, "no_ai_quote"))

        # With both sides the lead is shown, the site side is person-supplied, and the flag is unconfirmed.
        self.reset("lead-3")
        p = self.ok()["payload"]
        self.assertEqual(p["lead"]["fact"], "hours")
        self.assertEqual(p["lead"]["site"]["supplied_by"], "person_supplied")
        self.assertEqual(p["lead"]["site"]["input_file"], "subject.json")
        self.assertEqual(p["lead"]["flag"], {"state": "unconfirmed"})
        self.assertNotIn("lead_skipped", p)

    def test_local_named_prints_the_recorded_label(self):
        self.variant("local-named", kind="local_named")
        doc = self.ok()
        shot = doc["payload"]["sections"][3]
        raw = self.raw_row("run2", shot["surface"], shot["prompt_id"])
        label = raw["location_label"]
        self.assertEqual(shot["location_label"], label)
        text = self.text()
        # The screenshot caption keeps the date and the label.
        self.assertIn(f"Studio date {shot['date']} · Google showed: {label}", text)
        # Every line of a column has the same label, so it prints once, in each surface column header, and on no line.
        self.assertIn(f"SearchGoogle AI Overview · Google showed: {label}Google AI Mode · Google showed: {label}", text)
        self.assertEqual(text.count("Google showed:"), 3)
        labels = doc["payload"]["sections"][1]["location_labels"]
        self.assertEqual([(h["surface"], h["by_run"], h["location_label"], h["every_line_same"], h["lines_with_own_label"])
                          for h in labels["headers"]],
                         [("google_ai_overview", False, label, True, 0), ("google_ai_mode", False, label, True, 0)])
        self.assertEqual([[(r["run"], r["location_label"], r["every_line_same"]) for r in h["runs"]]
                          for h in labels["headers"]], [[(1, label, True), (2, label, True)]] * 2)
        self.assertIsNone(labels["run_band"])
        self.assertEqual(doc["payload"]["cell"]["kind"], "local_named")
        # A local cell prints no label.
        self.reset("local")
        self.ok()
        self.assertNotIn("Google showed:", self.text())

    def test_local_named_label_that_differs_or_is_empty_prints_on_its_line(self):
        other = make_fixtures.OTHER_LABEL

        def change(name, surface, row):
            if surface == "google_ai_mode" and (name, row["id"]) == ("run2", "c4"):
                row["location_label"] = other
            if surface == "google_ai_mode" and (name, row["id"]) == ("run1", "c1"):
                row["location_label"] = "  "
        self.variant("two-labels", kind="local_named", change=change)
        doc = self.ok()
        text = self.text()
        label = make_fixtures.LABEL
        # The AI Mode column has two labels and one empty one: the header holds the label most lines share, and only
        # the two lines that differ print theirs. The empty one is stated, never left out.
        self.assertIn(f"Google AI Mode · Google showed: {label}", text)
        self.assertIn("Studio date 2026-12-03 · Google showed: " + other, text)
        self.assertIn("Studio date 2026-11-30 · Google showed: no location", text)
        self.assertEqual(text.count("Google showed:"), 5)   # 2 headers, 2 lines, 1 caption
        heads = {h["surface"]: h for h in doc["payload"]["sections"][1]["location_labels"]["headers"]}
        self.assertEqual((heads["google_ai_mode"]["every_line_same"], heads["google_ai_mode"]["lines_with_own_label"]),
                         (False, 2))
        self.assertEqual((heads["google_ai_overview"]["every_line_same"],
                          heads["google_ai_overview"]["lines_with_own_label"]), (True, 0))
        lines = {(x["run"], s, row["prompt_id"]): x["label_on_line"]
                 for row in doc["payload"]["sections"][1]["prompts"] for s, xs in row["surfaces"].items() for x in xs}
        self.assertEqual(sorted(k for k, on in lines.items() if on),
                         [(1, "google_ai_mode", "c1"), (2, "google_ai_mode", "c4")])

        # Every label empty: both headers and the caption state it.
        self.reset("base")

        def blank(name, surface, row):
            row["location_label"] = ""
        self.variant("no-labels", kind="local_named", change=blank)
        self.ok()
        text = self.text()
        self.assertEqual(text.count("Google showed: no location"), 3)
        self.assertEqual(text.count("Google showed:"), 3)

    def test_local_named_label_that_drifts_between_runs_prints_per_run(self):
        """zab-master ruling of 2026-11-28 on label drift: the header label is per run, a line prints its own label only
        when it differs from its own run's label, and an empty label is stated per run as well."""
        label, other = make_fixtures.LABEL, make_fixtures.OTHER_LABEL

        def labelled(**odd):
            def change(name, surface, row):
                row["location_label"] = other if name == "run2" else label
                row["location_label"] = odd.get(f"{name}_{surface}_{row['id']}", row["location_label"])
            return change

        def payload_labels(doc):
            return doc["payload"]["sections"][1]["location_labels"]

        def own_label_lines(doc):
            return sorted((x["run"], s, row["prompt_id"]) for row in doc["payload"]["sections"][1]["prompts"]
                          for s, xs in row["surfaces"].items() for x in xs if x["label_on_line"])

        # All of run 2 under another label, in both columns: the two run labels print once, above both column names,
        # and no line prints its own.
        self.variant("drift", kind="local_named", change=labelled())
        doc = self.ok()
        text = self.text()
        self.assertIn(f"Run 1 · Google showed: {label}Run 2 · Google showed: {other}SearchGoogle AI OverviewGoogle AI Mode",
                      text)
        self.assertEqual(text.count("Google showed:"), 3)   # 2 run lines, 1 caption
        lb = payload_labels(doc)
        self.assertEqual(lb["run_band"], [{"run": 1, "location_label": label}, {"run": 2, "location_label": other}])
        self.assertEqual([(h["by_run"], h["location_label"], h["every_line_same"], h["lines_with_own_label"])
                          for h in lb["headers"]], [(True, None, False, 0)] * 2)
        self.assertEqual(own_label_lines(doc), [])

        # One line inside the drifted run still shows run 1's label: only that line prints it.
        self.reset("base")
        self.variant("drift-odd", kind="local_named", change=labelled(run2_google_ai_mode_c3=label))
        doc = self.ok()
        text = self.text()
        self.assertIn("Studio date 2026-12-02 · Google showed: " + label, text)
        self.assertEqual(text.count("Google showed:"), 4)
        self.assertEqual(own_label_lines(doc), [(2, "google_ai_mode", "c3")])
        modes = {h["surface"]: h for h in payload_labels(doc)["headers"]}["google_ai_mode"]
        self.assertEqual([(r["run"], r["location_label"], r["every_line_same"], r["lines_with_own_label"])
                          for r in modes["runs"]], [(1, label, True, 0), (2, other, False, 1)])

        # Only one column drifted, with a tie inside run 2 (two lines each): that column's header prints one line per
        # run, the run's label is the one met first, and the other column keeps its single header label.
        self.reset("base")

        def one_column(name, surface, row):
            row["location_label"] = label
            if (name, surface) == ("run2", "google_ai_mode") and row["id"] in ("c1", "c2"):
                row["location_label"] = other
        self.variant("drift-tie", kind="local_named", change=one_column)
        doc = self.ok()
        text = self.text()
        self.assertIn(f"SearchGoogle AI Overview · Google showed: {label}"
                      f"Google AI ModeRun 1 · Google showed: {label}Run 2 · Google showed: {other}", text)
        self.assertIsNone(payload_labels(doc)["run_band"])
        self.assertEqual(own_label_lines(doc), [(2, "google_ai_mode", "c3"), (2, "google_ai_mode", "c4")])

        # Run 2 shows no location at all: stated, per run.
        self.reset("base")
        self.variant("drift-empty", kind="local_named", change=labelled(**{
            f"run2_{s}_{p}": " " for s in ("google_ai_overview", "google_ai_mode") for p in ("c1", "c2", "c3", "c4")}))
        doc = self.ok()
        self.assertIn(f"Run 1 · Google showed: {label}Run 2 · Google showed: no location", self.text())
        self.assertEqual(payload_labels(doc)["run_band"][1], {"run": 2, "location_label": None})

    def test_check_json_is_validated_as_a_check_before_it_is_stored(self):
        real_validate, real_wrap = contract.validate, check.wrap_envelope
        kinds = []

        def spy(doc, kind=None):
            kinds.append(kind)
            return real_validate(doc, kind)
        with mock.patch.object(check.contract, "validate", spy):
            self.ok()
        self.assertIn("check", kinds)

        def refuses(doc, kind=None):
            if kind == "check":
                raise contract.ContractError("payload: refused for the test")
            return real_validate(doc, kind)
        with mock.patch.object(check.contract, "validate", refuses):
            self.assertRejected("contract", where="check.json", reason="refused for the test", force=True)

        # A valid envelope that is not ok is not stored either.
        def partial(*a, **kw):
            doc = real_wrap(*a, **kw)
            doc.update(status="partial", errors=[{"code": "test", "where": "check", "message": "partial for the test"}])
            return doc
        with mock.patch.object(check, "wrap_envelope", partial):
            self.assertRejected("contract", where="check.json", reason="only an ok check is stored", force=True)

    def test_marketplace_is_not_listed_as_a_competitor(self):
        doc = self.ok()
        p = doc["payload"]
        self.assertNotIn("Mockmart", self.page())
        self.assertTrue(p["not_competitors"])
        self.assertTrue(all(e["name"] == "Mockmart" and e["tag"] == "marketplace" for e in p["not_competitors"]))
        names = {n for s in p["absence"]["printed"] for n in s["names"]}
        names |= {c["name"] for c in p["sections"][2]["columns"]}
        for prompt in p["sections"][1]["prompts"]:
            for lines in prompt["surfaces"].values():
                for line in lines:
                    names |= set(line["names"])
        self.assertNotIn("Mockmart", names)
        # Without --named-homefacts the other businesses' site facts read "not checked".
        self.assertIn("not checked", self.text())

    def test_rejected_build_writes_only_rejected_json(self):
        self.assertEqual(self.build(runs=("run1", "run-one-day-only"), pdf=True), 1)
        self.assertEqual(os.listdir(self.out), ["rejected.json"])
        # A passing build over it removes rejected.json; a later rejected build (with --force) removes the check.
        self.assertEqual(self.build(pdf=True), 0, self.stderr)
        self.assertEqual(sorted(os.listdir(self.out)), ["check.html", "check.json", "check.pdf"])
        self.assertEqual(self.build(runs=("run1", "run-one-day-only")), 2)   # an existing check needs --force
        self.assertEqual(sorted(os.listdir(self.out)), ["check.html", "check.json", "check.pdf"])
        self.assertEqual(self.build(runs=("run1", "run-one-day-only"), force=True), 1)
        self.assertEqual(os.listdir(self.out), ["rejected.json"])
        # An unexpected error is a rejection too.
        self.reset("rejected-2")
        with mock.patch.object(check, "named_section", side_effect=KeyError("boom")):
            self.assertEqual(self.build(), 1)
        self.assertEqual(self.rejected(), [{"gate": "builder", "where": "check", "reason": "unexpected KeyError"}])

    def test_screenshot_hash_must_match_the_sealed_manifest(self):
        doc = self.ok()
        shot = doc["payload"]["sections"][3]
        rel = shot["storage_key"].split("/runs/", 1)[1].split("/", 2)[2]
        manifest = json.loads((self.sealed("run2") / "manifest.json").read_text())
        self.assertEqual(shot["sha256"], manifest["files"][rel]["sha256"])
        uri = re.search(r'src="data:image/png;base64,([^"]+)"', self.page()).group(1)
        self.assertEqual(hashlib.sha256(base64.b64decode(uri)).hexdigest(), shot["sha256"])
        self.assertIn({"id": "screenshot", "sha256": shot["sha256"], "media_type": "image/png", "bytes": shot["bytes"],
                       "storage_key": shot["storage_key"]}, doc["evidence"])
        # A crop that differs from the manifest stops the build.
        self.reset("shot-2")
        crop = self.sealed("run2") / rel
        self.tamper(crop, make_fixtures.png(560, 220, seed=99))
        self.assertRejected("verbatim", where="run2", reason=f"{rel}: hash or size mismatch")
        # The file read itself re-checks the hash against the manifest.
        self.reset("shot-3")
        run = inputs.SealedRun(self.ev, str(self.sealed("run2").relative_to(self.ev)), "run2")
        self.tamper(self.sealed("run2") / rel, b"\x89PNG\r\n\x1a\nnot the sealed crop")
        with self.assertRaises(inputs.Refused):
            run.read(rel)
        self.assertTrue(gates.png_ok(make_fixtures.png(2, 2)))
        self.assertFalse(gates.png_ok(b"GIF89a"))
        self.assertFalse(gates.png_ok(make_fixtures.png(2, 2)[:-12]))   # truncated: no IEND chunk

    def test_two_run_gate_uses_captured_at_dates(self):
        # The one-day run sits in a folder dated 2026-12-04 and its derive capture_dates are correct (2026-12-01):
        # the gate reads the rows' captured_at, so the folder date does not let it pass.
        self.assertIn("/runs/2026-12-04/", json.loads((self.base / "run-one-day-only" / "derive.json").read_text())["source_run"])
        g = self.assertRejected("two_run", runs=("run1", "run-one-day-only"))
        self.assertNotIn("2026-12-04", json.dumps(g))
        # Later `date` fields in the derived surface files do not help either.
        self.reset("dates-2")
        for s in ("google_ai_overview", "google_ai_mode"):
            self.edit_json(self.base / "run-one-day-only" / "fixture-subject-a" / f"{s}.json",
                           lambda d: d.__setitem__("date", "2026-12-09"))
        self.assertRejected("two_run", runs=("run1", "run-one-day-only"), reason="2026-12-01")
        # And derive capture_dates that disagree with the sealed rows are refused.
        self.reset("dates-3")
        self.edit_json(self.base / "run-one-day-only" / "derive.json",
                       lambda d: d.__setitem__("capture_dates", ["2026-12-04"]))
        self.assertRejected("input", runs=("run1", "run-one-day-only"), reason="capture_dates")

    def test_sealed_run_is_unchanged_after_check(self):
        locks = sorted(str(p) for p in self.ev.rglob(".lock"))
        self.assertEqual(len(locks), 3)
        before = self.snapshots()
        self.ok(pdf=True)
        self.assertEqual(self.snapshots(), before)
        self.assertEqual(sorted(str(p) for p in self.ev.rglob(".lock")), locks)
        # Without a lock file, the check relies on its own hash check and creates no .lock.
        self.reset("no-lock")
        for r in ("run1", "run2"):
            (self.sealed(r) / ".lock").unlink()
        before = self.snapshots()
        doc = self.ok()
        self.assertEqual(self.snapshots(), before)
        self.assertFalse((self.sealed("run1") / ".lock").exists())
        self.assertTrue(all(r["integrity"].startswith("own hash check") for r in doc["payload"]["provenance"]["runs"]))
        # A rejected build leaves the runs untouched too.
        self.reset("rejected")
        before = self.snapshots()
        self.build(runs=("run1", "run-one-day-only"))
        self.assertEqual(self.snapshots(), before)

    def test_out_inside_git_tree_is_refused(self):
        repo = self.tmp / "repo"
        (repo / ".git").mkdir(parents=True)
        out = repo / "reports" / "check"
        self.assertEqual(self.build(out=out), 2)
        self.assertIn("inside a git repository", self.stderr)
        self.assertFalse((repo / "reports").exists())
        # GIT_DIR or GIT_WORK_TREE set: refused.
        with mock.patch.dict(os.environ, {"GIT_DIR": str(repo / ".git")}):
            self.assertEqual(self.build(out=self.tmp / "elsewhere"), 2)
        self.assertFalse((self.tmp / "elsewhere").exists())
        # Inside a sealed run, a derived run or the evidence store's runs folder: refused.
        for bad in (self.sealed("run1") / "check-out", self.base / "run1" / "check-out", self.ev / "prospects" / "fixture-cell" / "runs" / "x"):
            self.assertEqual(self.build(out=bad), 2, bad)
            self.assertFalse(bad.exists())
        # A folder with other files in it, and a symlink: refused.
        busy = self.tmp / "busy"
        busy.mkdir()
        (busy / "notes.txt").write_text("x")
        self.assertEqual(self.build(out=busy), 2)
        link = self.tmp / "link"
        link.symlink_to(self.tmp / "target", target_is_directory=True)
        self.assertEqual(self.build(out=link), 2)

    def test_highlight_markers_are_stripped_for_display_after_the_raw_quote_is_verified(self):
        doc = self.ok()
        p = doc["payload"]
        q = p["sections"][3]["quote"]
        raw = self.raw_row("run2", "google_ai_overview", "c1")
        self.assertIn("[Highlight start]", q["quote"])
        self.assertIn(q["quote"], raw["answer"])          # verified raw, markers and all
        self.assertEqual(q["display_quote"],
                         "For bakeries in Fixtureville, Sample Loaf Co is known for its sourdough and morning buns.")
        self.assertTrue(q["markers_stripped"])
        self.assertTrue(p["display"]["highlight_markers_stripped"])
        self.assertNotIn("[Highlight", self.page())
        self.assertIn(q["display_quote"], self.text())
        # The display form alone is not proof: a derived quote without the raw markers is refused.
        self.reset("markers-2")

        def stripped(row):
            e = next(e for e in row["named"] if "[Highlight start]" in e["quote"])
            e["quote"] = gates.strip_markers(e["quote"])
        self.edit_derived("run2", "google_ai_overview", "c1", stripped)
        self.assertRejected("verbatim", where="google_ai_overview:run2:c1", reason="not in the sealed answer")

    def test_derived_row_must_match_the_sealed_row(self):
        self.edit_derived("run2", "google_ai_mode", "c1", lambda row: row.__setitem__("visible", True))
        self.assertRejected("input", where="google_ai_mode:run2:c1", reason="derived visible differs")
        self.reset("derived-2")
        self.edit_json(self.base / "run2" / "derive.json", lambda d: d.__setitem__("job_id", None))
        self.assertRejected("input", reason="job_id")
        self.reset("derived-3")
        self.edit_json(self.base / "run2" / "derive.json",
                       lambda d: d.__setitem__("source_manifest_sha256", "0" * 64))
        self.assertRejected("verbatim", reason="source_manifest_sha256")
        self.reset("derived-4")
        self.edit_json(self.base / "run2" / "derive.json",
                       lambda d: d.__setitem__("source_run", d["source_run"].replace("/runs/", "/runs/../runs/")))
        self.assertRejected("input", reason="source_run")

    def test_named_homefacts_must_name_a_business_the_answers_named(self):
        hf = dict(json.loads(self.subject.read_text())["homefacts"], name="Sample Loaf Co", home_words=980,
                  url="https://sample-loaf.test/", final_url="https://sample-loaf.test/")
        f = self.tmp / "sample-loaf.json"
        f.write_text(json.dumps(hf))
        doc = self.ok(named_homefacts=[str(f)])
        cols = doc["payload"]["sections"][2]["columns"]
        self.assertEqual([c["name"] for c in cols], ["Fixture Bakehouse", "Sample Loaf Co"])
        self.assertEqual(cols[1]["facts"]["home_words"], 980)
        rt = doc["payload"]["sections"][5]["rights"]
        self.assertEqual(rt["sites"], ["fixture-bakehouse.test", "sample-loaf.test"])
        self.assertIn("public pages of fixture-bakehouse.test and sample-loaf.test", rt["sentence"])
        self.assertIn("public pages of fixture-bakehouse.test and sample-loaf.test", self.text())
        self.reset("homefacts-2")
        g = Path(self.tmp / "stranger.json")
        g.write_text(json.dumps(dict(hf, name="Stranger Bakery")))
        self.assertRejected("input", named_homefacts=[str(g)], reason="no used answer named")

    def test_recorded_data_with_refused_words_passes_claim_lint(self):
        # Claim lint reads only the builder's words. Names, the brand, domains, the region, the location label, a search
        # and a file name that hold refused words are recorded data, on the page and in check.json.
        self.variant("hostile", kind="local_named", region="Never Summer, OR", rename={
            "Demo Crumb Bakery": "Always Fresh Bakery", "fixture-bakehouse.test": "never-stale-bakehouse.test",
            "Fixture Bakehouse": "Guaranteed Rise Bakehouse", "Fixtureville, OR, USA": "Wrong Turn Junction, OR, USA",
            "best bakery in Fixtureville": "best bakery in Fixtureville that never closes"})
        hf = dict(json.loads(self.subject.read_text())["homefacts"], name="Always Fresh Bakery",
                  url="https://always-fresh-bakery.test/", final_url="https://always-fresh-bakery.test/")
        f = self.tmp / "always-fresh-ranking-homefacts.json"
        f.write_text(json.dumps(hf))
        doc = self.ok(named_homefacts=[str(f)])
        text = self.text()
        for seen in ("Always Fresh Bakery", "never-stale-bakehouse.test", "Guaranteed Rise Bakehouse", "Never Summer, OR",
                     "Wrong Turn Junction, OR, USA", "that never closes", "always-fresh-bakery.test"):
            self.assertIn(seen, text)
        self.assertTrue(gates.lint_text(text))   # the words are there; only the data-src spans keep them out of lint
        self.assertEqual(gates.lint_html(self.page()), [])
        self.assertEqual(gates.lint_json(doc, check.EXEMPT_KEYS), [])
        a = doc["payload"]["sections"][1]["absence"]
        self.assertTrue(any("Always Fresh Bakery" in x["sentence"] and "Never Summer, OR" in x["sentence"] for x in a))
        self.assertIn("always-fresh-ranking-homefacts.json", doc["payload"]["sections"][2]["columns"][1]["input_file"])
        # Builder text is still linted: the same data beside a refused word in a template is refused.
        self.reset("hostile-2")
        with mock.patch.object(check, "SAMPLE_NOTE", "Dated sample, answers always change."):
            self.assertRejected("claim_lint", reason="'always'")

    def test_check_json_must_be_json_safe(self):
        # The contract's validate will refuse values JSON changes; the builder refuses them first, as `contract`.
        for bad in ({"x": float("nan")}, {"x": float("inf")}, {"x": (1, 2)}, {1: "x"}, {"x": "\ud800"}, {"x": b"1"}):
            with self.assertRaises(inputs.Refused) as cm:
                check.json_text(bad)
            self.assertEqual(cm.exception.failures[0].gate, "contract")
        self.assertEqual(json.loads(check.json_text({"x": [1, "é"]})), {"x": [1, "é"]})
        doc = self.ok()
        self.assertEqual(json.loads(json.dumps(doc, allow_nan=False)), doc)


BROWSER = os.environ.get("ZS_AEO_BROWSER_TESTS") == "1" and shutil.which("agent-browser") and shutil.which("pdfinfo")


@unittest.skipUnless(BROWSER, "real PDF tests need ZS_AEO_BROWSER_TESTS=1, agent-browser and pdfinfo")
class RealPdfTests(support.Case):
    """The one-page gate with the real printer: a local_named check with 16 dated lines and the longest realistic
    location labels prints on one page, with two labels in one column and with all of run 2 under another label."""

    def test_local_named_with_long_labels_prints_on_one_page(self):
        long_label, other = make_fixtures.LONG_LABEL, make_fixtures.OTHER_LABEL

        def change(name, surface, row):
            row["location_label"] = long_label
            if surface == "google_ai_mode" and row["id"] in ("c2", "c4") and name == "run2":
                row["location_label"] = other
            if surface == "google_ai_mode" and (name, row["id"]) == ("run1", "c3"):
                row["location_label"] = ""
        self.variant("long-labels", kind="local_named", change=change)
        doc = self.ok(pdf=True, render=gates.render_pdf, count=gates.pdf_pages)
        self.assertEqual(doc["payload"]["gates"]["pages"], 1)
        text = self.text()
        self.assertIn(f"Google AI Overview · Google showed: {long_label}", text)
        self.assertEqual(text.count("Google showed: " + other), 2)
        self.assertIn("Google showed: no location", text)

    def test_local_named_with_long_labels_drifted_between_runs_prints_on_one_page(self):
        long_label, other = make_fixtures.LONG_LABEL, make_fixtures.OTHER_LABEL
        for name, odd in (("drift", None), ("drift-odd", ("run2", "google_ai_mode", "c3"))):
            with self.subTest(name):
                self.reset("base")

                def change(run, surface, row):
                    row["location_label"] = other if run == "run2" else long_label
                    if (run, surface, row["id"]) == odd:
                        row["location_label"] = long_label
                self.variant(name, kind="local_named", change=change)
                doc = self.ok(pdf=True, render=gates.render_pdf, count=gates.pdf_pages)
                self.assertEqual(doc["payload"]["gates"]["pages"], 1)
                text = self.text()
                self.assertIn(f"Run 1 · Google showed: {long_label}Run 2 · Google showed: {other}", text)
                self.assertEqual(text.count("Google showed: " + long_label), 2 if odd else 1)

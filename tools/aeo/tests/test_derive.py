"""ZAB-169: the scoring import (`python3 -m zs_aeo.derive`): one sealed capture run -> per-subject derived track files.

Every store is built in a temporary folder from the invented fixture in tests/fixtures/derive/ (build_store.py)."""
import contextlib
import hashlib
import importlib.util
import io
import json
import os
import re
import shutil
import stat
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from tests import helpers  # noqa: F401
from zs_aeo import __version__, derive, evidence
from zs_aeo.brand import Brand

FIX = Path(__file__).resolve().parent / "fixtures" / "derive"
_spec = importlib.util.spec_from_file_location("derive_build_store", FIX / "build_store.py")
bs = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(bs)

OV, MODE = "google_ai_overview", "google_ai_mode"
ALPHA, BETA, GAMMA = "alpha-sample-clay", "beta-placeholder-kiln", "gamma-sample-glaze"


def snapshot(top):
    """{relative path: (kind, bytes, mtime_ns, mode)} for every entry under top, top included."""
    top = Path(top)
    out = {}
    for p in [top, *sorted(top.rglob("*"))]:
        st = p.lstat()
        data = p.read_bytes() if stat.S_ISREG(st.st_mode) else None
        out[str(p.relative_to(top))] = (stat.S_IFMT(st.st_mode), data, st.st_mtime_ns, stat.S_IMODE(st.st_mode))
    return out


class DeriveCase(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name).resolve()
        self.addCleanup(self._tmp.cleanup)

    def build(self, **kw):
        s = bs.build(self.tmp, **kw)
        self.root, self.cell_dir = s["root"], s["cell_dir"]
        return s

    def derive(self, *argv):
        """(exit code, stdout, stderr) of the command, run in process against the temporary store."""
        out, err = io.StringIO(), io.StringIO()
        with mock.patch.dict(os.environ, {evidence.ENV_ROOT: str(self.root)}), \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                code = derive.cli([str(a) for a in argv])
            except SystemExit as e:   # argparse usage errors
                code = e.code
        return code, out.getvalue(), err.getvalue()

    def run_ok(self, s, *extra):
        code, out, err = self.derive("--run", s["run_dir"], "--cell-dir", s["cell_dir"], *extra)
        self.assertEqual(code, 0, out + err)
        return out, err

    def target(self, s, out=None):
        return Path(out or s["cell_dir"] / "derived") / s["run_id"]

    def surface(self, s, subject, surface, out=None):
        return json.loads((self.target(s, out) / subject / f"{surface}.json").read_text())

    def rows(self, s, subject, surface):
        return {r["id"]: r for r in self.surface(s, subject, surface)["results"]}

    def raw(self, s, surface):
        rows = json.loads((s["run_dir"] / "raw" / f"{surface}-run1.json").read_text())["results"]
        return {r["id"]: r for r in rows}

    def assert_refused(self, s, needle, *extra, out=None):
        before = snapshot(s["run_dir"])
        code, so, err = self.derive("--run", s["run_dir"], "--cell-dir", s["cell_dir"], *extra)
        self.assertEqual(code, 1, so + err)
        self.assertIn(needle, err)
        self.assertFalse((s["cell_dir"] / "derived").exists(), "a refusal wrote the default derived root")
        if out is not None:
            self.assertFalse(Path(out).exists() and any(Path(out).iterdir()), "a refusal wrote into --out")
        self.assertEqual(snapshot(s["run_dir"]), before, "the sealed run changed")
        return err


class Dates(DeriveCase):
    def test_date_is_capture_date_not_import_date(self):
        # The run folder says 2026-12-05 (the drain day); one row is stamped 2026-12-01T07:30:00Z, which is
        # 2026-11-30 23:30 at the Studio. Every date comes from captured_at in Studio time, never from the folder,
        # the import day or a slice of the stamp.
        s = self.build(run_date="2026-12-05")
        self.assertEqual(self.raw(s, MODE)["b4"]["captured_at"], "2026-12-01T07:30:00Z")
        self.run_ok(s)
        d = json.loads((self.target(s) / "derive.json").read_text())
        self.assertEqual(d["capture_dates"], ["2026-11-30"])
        for subject in (ALPHA, BETA):
            for surface in (OV, MODE):
                self.assertEqual(self.surface(s, subject, surface)["date"], "2026-11-30")
        self.assertEqual(self.rows(s, BETA, MODE)["b4"]["captured_at"], "2026-12-01T07:30:00Z")

    def test_studio_date_converts_and_never_slices(self):
        self.assertEqual(derive.studio_date("2026-11-29T00:50:55Z"), "2026-11-28")
        self.assertEqual(derive.studio_date("2026-11-29T07:59:59Z"), "2026-11-28")
        self.assertEqual(derive.studio_date("2026-11-29T08:00:00Z"), "2026-11-29")
        self.assertEqual(derive.studio_date("2026-07-01T06:30:00Z"), "2026-06-30")   # PDT, not PST
        self.assertEqual(derive.studio_date("2026-11-29T00:50:55.123+00:00"), "2026-11-28")
        for bad in (None, "", "2026-11-29", "2026-11-29T00:50:55", "2026-13-01T00:00:00Z", "yesterday", 1764377455):
            self.assertIsNone(derive.studio_date(bad), bad)

    def test_row_without_valid_captured_at_is_refused(self):
        def edit(surface, rows):
            if surface == MODE:
                rows[2]["captured_at"] = "2026-11-30"
        s = self.build(edit_rows=edit)
        self.assert_refused(s, "row 'c3': no valid captured_at")

    def test_resumed_run_lists_both_capture_dates(self):
        # A resumed drain: b1 was captured again on a later day (with a day between) and, like google_capture does,
        # its row moved to the end of the results list.
        def edit(surface, rows):
            row = next(r for r in rows if r["id"] == "b1")
            rows.remove(row)
            row["captured_at"] = "2026-12-02T17:00:00Z"
            rows.append(row)
        s = self.build(edit_rows=edit)
        self.run_ok(s)
        d = json.loads((self.target(s) / "derive.json").read_text())
        self.assertEqual(d["capture_dates"], ["2026-11-30", "2026-12-02"])   # 2026-12-01 is not invented
        self.assertEqual(self.surface(s, ALPHA, MODE)["date"], "2026-12-02")    # alpha holds b1
        self.assertEqual(self.surface(s, BETA, MODE)["date"], "2026-11-30")     # beta does not
        self.assertEqual([r["id"] for r in self.surface(s, ALPHA, MODE)["results"]], ["c1", "c2", "c3", "c4", "b1", "b2"])


class Prompts(DeriveCase):
    def test_prompts_filtered_to_category_plus_subject_branded(self):
        s = self.build()
        self.run_ok(s)
        cell = json.loads((FIX / "cell.json").read_text())
        q = {p["id"]: p for p in cell["prompts"]}
        want = {ALPHA: ["c1", "c2", "c3", "c4", "b1", "b2"], BETA: ["c1", "c2", "c3", "c4", "b3", "b4"]}
        for subject, ids in want.items():
            for surface in (OV, MODE):
                rows = self.surface(s, subject, surface)["results"]
                self.assertEqual([r["id"] for r in rows], ids, (subject, surface))
                for r in rows:
                    self.assertEqual(r["type"], q[r["id"]]["type"])
                    self.assertEqual(r["q"], q[r["id"]]["q"])
                    self.assertEqual(r["engine"], surface)

    def test_error_rows_are_kept(self):
        s = self.build()
        self.run_ok(s)
        alpha_mode, alpha_ov = self.rows(s, ALPHA, MODE), self.rows(s, ALPHA, OV)
        self.assertEqual(len(alpha_mode), 6)
        self.assertEqual(alpha_mode["c4"]["error"], "prompt mismatch")
        self.assertEqual(alpha_mode["b2"]["error"], "incomplete capture: no answer (saved page missing)")   # capture error
        self.assertEqual(alpha_mode["c3"]["error"], "incomplete capture: no answer (location mismatch)")
        self.assertEqual(alpha_ov["b2"]["error"], "captcha")
        self.assertEqual(alpha_ov["c4"]["error"], "incomplete capture: no answer (unbounded)")
        for rows in (alpha_mode, alpha_ov):
            for r in rows.values():
                if r["error"]:
                    self.assertFalse(r["visible"])
                    self.assertEqual(r["surface_state"], "incomplete")
        summary = self.surface(s, ALPHA, MODE)["summary"][MODE]["all"]
        self.assertEqual(summary["errors"], 3)
        self.assertEqual(summary["n"], 3)

    def test_homefacts_only_file_is_skipped(self):
        s = self.build()
        out, _ = self.run_ok(s)
        self.assertIn(f"skipped subjects/{GAMMA}.json: no branded_prompts (homefacts only)", out)
        d = json.loads((self.target(s) / "derive.json").read_text())
        self.assertEqual(d["subjects"], [ALPHA, BETA])
        self.assertFalse((self.target(s) / GAMMA).exists())
        self.assertEqual(sorted(p.name for p in self.target(s).iterdir()), [ALPHA, BETA, "derive.json"])


class Named(DeriveCase):
    def test_named_from_places_and_answer_with_verbatim_quote(self):
        s = self.build()
        self.run_ok(s)
        raw = self.raw(s, MODE)["c1"]
        answer = raw["answer"]
        named = self.rows(s, ALPHA, MODE)["c1"]["named"]
        self.assertEqual([(n["name"], n["source"]) for n in named], [
            ("Cedar Sample Lab 7", "places"), ("Oak Placeholder Lab 7", "places"),
            ("Pine Example Pottery", "answer"), ("Cedar Sample Lab 7", "answer"),
            ("Etsy", "answer"), ("Amazon Handmade", "answer"), ("Yelp", "answer"),
            ("Beta Placeholder Kiln", "answer")])
        by = {(n["name"], n["source"]): n for n in named}
        # places: the quote is the raw name exactly (padding kept), the name is stripped
        self.assertEqual(by[("Oak Placeholder Lab 7", "places")]["quote"], " Oak Placeholder Lab 7 ")
        self.assertIn(" Oak Placeholder Lab 7 ", [p["name"] for p in raw["places"]])
        # answer: the quote is the raw sentence, highlight markers kept, an exact substring of the sealed answer
        pine = by[("Pine Example Pottery", "answer")]["quote"]
        self.assertEqual(pine, "Pine Example Pottery and Cedar Sample Lab 7 both offer [Highlight start] six-week "
                               "courses near downtown [Highlight end] .")
        for n in named:
            if n["source"] == "answer":
                self.assertIn(n["quote"], answer)
                self.assertIn(n["name"], n["quote"])   # no alias hit in this answer; see the alias test
        # the subject itself is never listed, from Places or from the answer
        self.assertNotIn("Alpha Sample Clay", [n["name"] for n in named])
        beta = self.rows(s, BETA, MODE)["c1"]["named"]
        self.assertIn(("Alpha Sample Clay", "places"), [(n["name"], n["source"]) for n in beta])
        self.assertIn(("Alpha Sample Clay", "answer"), [(n["name"], n["source"]) for n in beta])
        self.assertNotIn("Beta Placeholder Kiln", [n["name"] for n in beta])
        # one entry per (name, source)
        self.assertEqual(len({(n["name"], n["source"]) for n in named}), len(named))
        # a row that is not an answer lists its Places names only
        ov = self.rows(s, ALPHA, OV)["c1"]
        self.assertEqual(ov["surface_state"], "incomplete")
        self.assertEqual({n["source"] for n in ov["named"]}, {"places"})
        self.assertEqual([n["name"] for n in ov["named"]], [p["name"] for p in ov["places"]])
        # an incomplete row with the same answer text names nothing from the answer
        self.assertEqual(self.rows(s, BETA, MODE)["b3"]["named"], [])

    def test_case_only_candidate_is_flagged_not_named(self):
        brand = Brand(name="Alpha Sample Clay", domain="alpha-sample-clay.example", competitors={"Pine Pottery": []})
        row = {"answer": "Please do not yelp in class. Try pine pottery. Then do not yelp again.",
               "places": [{"name": "Oak Lab"}]}
        named, review = derive.named_and_review(row, "answer", brand)
        self.assertEqual([(n["name"], n["source"]) for n in named], [("Oak Lab", "places")])
        self.assertEqual(review, [
            {"name": "Yelp", "source": "answer", "quote": "Please do not yelp in class.", "reason": "case"},
            {"name": "Pine Pottery", "source": "answer", "quote": "Try pine pottery.", "reason": "case"}])
        for r in review:
            self.assertIn(r["quote"], row["answer"])
        # a name that also has an `answer` entry (a capitalised hit) is not flagged
        row = {"answer": "Try Pine Pottery. Or try pine pottery.", "places": []}
        named, review = derive.named_and_review(row, "answer", brand)
        self.assertEqual([(n["name"], n["source"]) for n in named], [("Pine Pottery", "answer")])
        self.assertEqual(review, [])
        # a Places name found only in another case in the answer
        row = {"answer": "oak lab is near.", "places": [{"name": "Oak Lab"}]}
        named, review = derive.named_and_review(row, "answer", brand)
        self.assertEqual([(n["name"], n["source"]) for n in named], [("Oak Lab", "places")])
        self.assertEqual([(r["name"], r["reason"], r["quote"]) for r in review], [("Oak Lab", "case", "oak lab is near.")])
        # a row that is not an answer has no answer entries and no review entries
        self.assertEqual(derive.named_and_review({"answer": "do not yelp", "places": []}, "incomplete", brand), ([], []))
        # the store: every row of every file, error rows included, carries the field; the doc describes it
        s = self.build()
        self.run_ok(s)
        for subject in (ALPHA, BETA):
            for surface in (OV, MODE):
                for r in self.surface(s, subject, surface)["results"]:
                    self.assertIsInstance(r["named_review"], list, (subject, surface, r["id"]))
        self.assertEqual(self.rows(s, ALPHA, MODE)["b2"]["named_review"], [])   # a capture error row
        self.assertTrue("named_review" in (Path(derive.__file__).parent.parent / "DERIVE.md").read_text())

    def test_weak_alias_goes_to_review_and_domain_matches_as_host(self):
        brand = derive.load_brand(FIX / "subjects" / f"{ALPHA}.json")
        places = ["Alpha Sample Pottery", "notalpha-sample-clay.example Studio", "alpha-sample-clay.example Studio",
                  "ALPHA-SAMPLE-CLAY.EXAMPLE", "alpha-sample-clay.example.evil.example", "Cedar Sample Lab 7"]
        row = {"answer": "Alpha Sample Pottery is near.", "places": [{"name": n} for n in places]}
        named, review = derive.named_and_review(row, "answer", brand)
        self.assertEqual([(n["name"], n["source"]) for n in named], [
            ("notalpha-sample-clay.example Studio", "places"), ("alpha-sample-clay.example.evil.example", "places"),
            ("Cedar Sample Lab 7", "places")])
        self.assertEqual(review, [{"name": "Alpha Sample Pottery", "source": "places", "quote": "Alpha Sample Pottery",
                                   "reason": "weak_alias"}])

    def test_name_edges_respect_combining_marks_and_punctuation(self):
        brand = Brand(name="Alpha Sample Clay", domain="alpha-sample-clay.example",
                      competitors={"Cafe": [], "C++": []})

        def names(answer, places=()):
            row = {"answer": answer, "places": [{"name": p} for p in places]}
            named, review = derive.named_and_review(row, "answer", brand)
            return [(n["name"], n["source"]) for n in named], review

        self.assertEqual(names("Cafe\u0301 Studio has openings."), ([], []))
        self.assertEqual(names("C+++ Studio is open."), ([], []))
        self.assertEqual(names("Try C++ today."), ([("C++", "answer")], []))
        self.assertEqual(names("Try C++, or Cafe."), ([("C++", "answer"), ("Cafe", "answer")], []))
        self.assertEqual(names('She said "C++". Then (Cafe) or \u201cCafe\u201d.'), ([("C++", "answer"), ("Cafe", "answer")], []))
        # every finder: a Places name, and a list name with a mark before or after it
        self.assertEqual(names("Cafe\u0301 is open.", places=["Cafe"]), ([("Cafe", "places")], []))
        self.assertEqual(names("Sell on Etsy\u0301 today."), ([], []))
        self.assertEqual(names("Sell on e\u0301Etsy today."), ([], []))
        self.assertEqual(names("Sell on Etsy today."), ([("Etsy", "answer")], []))

    def test_distinct_places_spellings_survive(self):
        brand = derive.load_brand(FIX / "subjects" / f"{ALPHA}.json")
        row = {"answer": "Stra\u00dfe Pottery and Strasse Pottery are near.",
               "places": [{"name": "Stra\u00dfe Pottery"}, {"name": "Strasse Pottery"}]}
        named = derive.named_for(row, "answer", brand)
        self.assertEqual([(n["name"], n["source"]) for n in named], [
            ("Stra\u00dfe Pottery", "places"), ("Strasse Pottery", "places"),
            ("Stra\u00dfe Pottery", "answer"), ("Strasse Pottery", "answer")])

    def test_quote_that_is_not_verbatim_is_dropped(self):
        brand = derive.load_brand(FIX / "subjects" / f"{ALPHA}.json")
        row = {"answer": "Pine Example Pottery is near.", "places": []}
        # The extra space sits after the name, so the competitor pattern still matches and only the verbatim guard can
        # drop the entry.
        with mock.patch.object(derive, "split_sentences", return_value=["Pine Example Pottery  is near."]):
            self.assertEqual(derive.named_for(row, "answer", brand), [])
        self.assertEqual([n["name"] for n in derive.named_for(row, "answer", brand)], ["Pine Example Pottery"])
        self.assertEqual(derive.named_for(row, "incomplete", brand), [])

    def test_competitor_found_by_alias_keeps_its_canonical_name(self):
        # The subject file lists "Pine Example" as an alias of the competitor "Pine Example Pottery". The scrubbed
        # expanded Overview holds "Pine Example Guild": the scorer counts it as that competitor (citation.score_answer),
        # and `named` says the same, under the canonical name. The quote holds the alias text, not the canonical name:
        # a reader checks the quote against the sealed answer, never the name against the quote.
        s = self.build()
        self.run_ok(s)
        raw_answer = self.raw(s, OV)["c2"]["answer"]
        row = self.rows(s, ALPHA, OV)["c2"]
        hits = [n for n in row["named"] if n["name"] == "Pine Example Pottery"]
        self.assertEqual(len(hits), 1)
        quote = hits[0]["quote"]
        self.assertEqual((hits[0]["source"], hits[0]["tag"]), ("answer", "business"))
        self.assertIn(quote, raw_answer)
        self.assertIn("Pine Example", quote)
        self.assertNotIn("Pine Example Pottery", quote)
        self.assertIn("Pine Example Pottery", row["competitors"])   # the scorer agrees
        self.assertNotIn("Pine Example Pottery", [n["name"] for n in self.rows(s, BETA, OV)["c2"]["named"]])

    def test_longer_list_name_claims_every_span(self):
        brand = derive.load_brand(FIX / "subjects" / f"{ALPHA}.json")
        row = {"answer": "Sell on Amazon Handmade or Etsy, and again on Amazon Handmade.", "places": []}
        self.assertEqual([n["name"] for n in derive.named_for(row, "answer", brand)], ["Amazon Handmade", "Etsy"])
        row = {"answer": "Sell on Amazon Handmade, or on Amazon itself.", "places": []}
        self.assertEqual([n["name"] for n in derive.named_for(row, "answer", brand)], ["Amazon Handmade", "Amazon"])

    def test_list_names_in_an_answer_match_case_sensitively(self):
        # Master ruling (zab-master, 2026-11-28): in the answer text, list names and Places names match case-sensitively
        # with word boundaries; `tag` stays case-insensitive. "tie the knot" is no entry; "The Knot" is the directory.
        brand = derive.load_brand(FIX / "subjects" / f"{ALPHA}.json")
        row = {"answer": "Some couples tie the knot at the studio, then sell on etsy or check yelp.", "places": []}
        self.assertEqual(derive.named_for(row, "answer", brand), [])
        row = {"answer": "Some couples book the studio through The Knot.", "places": []}
        self.assertEqual([(n["name"], n["source"], n["tag"]) for n in derive.named_for(row, "answer", brand)],
                         [("The Knot", "answer", "directory")])
        row = {"answer": "Oak placeholder lab 7 is near.", "places": [{"name": "Oak Placeholder Lab 7"}]}
        self.assertEqual([(n["name"], n["source"]) for n in derive.named_for(row, "answer", brand)],
                         [("Oak Placeholder Lab 7", "places")])
        self.assertEqual(derive.tag_of("the knot"), "directory")

    def test_marketplace_and_directory_tags(self):
        s = self.build()
        self.run_ok(s)
        tags = {n["name"]: n["tag"] for n in self.rows(s, ALPHA, MODE)["c1"]["named"]}
        self.assertEqual(tags["Etsy"], "marketplace")
        self.assertEqual(tags["Amazon Handmade"], "marketplace")
        self.assertEqual(tags["Yelp"], "directory")
        self.assertEqual(tags["Pine Example Pottery"], "business")
        self.assertNotIn("Amazon", tags)       # inside the longer "Amazon Handmade"
        self.assertNotIn("The Knot", tags)     # "tie the knot" is not the directory
        for name, tag in (("Etsy", "marketplace"), ("etsy shop of a maker", "marketplace"), ("Amazon", "marketplace"),
                          ("Faire", "marketplace"), ("Yelp", "directory"), ("yelp", "directory"),
                          ("Thumbtack Pros", "directory"), ("Angi", "directory"), ("Angie's List", "directory"),
                          ("The Knot", "directory"), ("Better Business Bureau", "directory"),
                          ("Angina Clinic", "business"), ("Etsyland Studio", "business"), ("Knotwork Pottery", "business"),
                          ("Cedar Sample Lab 7", "business")):
            self.assertEqual(derive.tag_of(name), tag, name)


class StateAndTag(DeriveCase):
    def test_state_and_tag_copied(self):
        s = self.build()
        self.run_ok(s)
        mode, ov = self.rows(s, ALPHA, MODE), self.rows(s, ALPHA, OV)
        beta_mode = self.rows(s, BETA, MODE)
        self.assertEqual(mode["c2"]["state"], "answer")                 # an answer row
        self.assertEqual(mode["b2"]["state"], "incomplete")             # a capture error row
        self.assertEqual(ov["c4"]["state"], "incomplete")               # an incomplete row with a tag
        self.assertEqual(mode["c3"]["state"], "location_mismatch")      # a location_mismatch row
        self.assertEqual(ov["c3"]["state"], "no_ai_overview")
        self.assertEqual(ov["b2"]["state"], "captcha")
        self.assertEqual(mode["c4"]["state"], "answer")                 # raw state, even when scoring says error
        self.assertEqual(mode["c4"]["surface_state"], "incomplete")
        self.assertEqual(ov["c4"]["tag"], "unbounded")
        self.assertEqual(beta_mode["b3"]["tag"], "surface_mismatch")
        for subject in (ALPHA, BETA):
            for surface in (OV, MODE):
                raw = self.raw(s, surface)
                for r in self.surface(s, subject, surface)["results"]:
                    self.assertEqual(r["state"], raw[r["id"]]["state"])
                    self.assertEqual("tag" in r, "tag" in raw[r["id"]], (subject, surface, r["id"]))
                    self.assertEqual("url" in r, "url" in raw[r["id"]])

    def test_url_is_copied_when_present(self):
        def edit(surface, rows):
            rows[0]["url"] = "https://search.example/?q=example"
        s = self.build(edit_rows=edit)
        self.run_ok(s)
        self.assertEqual(self.rows(s, ALPHA, OV)["c1"]["url"], "https://search.example/?q=example")
        self.assertNotIn("url", self.rows(s, ALPHA, OV)["c2"])


class Shape(DeriveCase):
    def test_derive_json_shape(self):
        s = self.build()
        self.run_ok(s)
        t = self.target(s)
        data = (t / "derive.json").read_bytes()
        d = json.loads(data)
        self.assertEqual(data, (json.dumps(d, indent=1) + "\n").encode())
        manifest = (s["run_dir"] / evidence.MANIFEST).read_bytes()
        self.assertEqual(d, {
            "schema": "zs.aeo.derive/1",
            "cell": {"id": "fixture-la-pottery", "kind": "local", "city": "Los Angeles", "region": "CA"},
            "job_id": "aeo-fixture0001",
            "run_no": 1,
            "run_id": s["run_id"],
            "source_run": f"evidence://aeo/prospects/fixture-la-pottery/runs/2026-11-30/{s['run_id']}",
            "source_manifest_sha256": hashlib.sha256(manifest).hexdigest(),
            "capture_dates": ["2026-11-30"],
            "studio_region": "Example City, CA",
            "studio_region_source": "run",
            "producer": {"name": "zs_aeo.derive", "version": __version__},
            "subjects": [ALPHA, BETA],
        })
        self.assertEqual(list(d), ["schema", "cell", "job_id", "run_no", "run_id", "source_run", "source_manifest_sha256",
                                   "capture_dates", "studio_region", "studio_region_source", "producer", "subjects"])
        f = self.surface(s, ALPHA, MODE)
        self.assertEqual(list(f), ["date", "brand", "domain", "lanes", "summary", "results"])
        self.assertEqual((f["brand"], f["domain"], f["lanes"]), ("Alpha Sample Clay", "alpha-sample-clay.example", {}))
        row = self.rows(s, ALPHA, MODE)["c1"]
        for k in ("captured_at", "shot", "crop", "html", "location_label", "places", "named", "state",
                  "surface_state", "error", "visible", "brand_mention", "competitors"):
            self.assertIn(k, row)
        self.assertEqual(row["html"], "raw/google_ai_mode-run1/c1.html")
        self.assertEqual(row["shot"], "shots/google_ai_mode-run1/c1.full.png")
        self.assertEqual(row["places"][2], {"name": "Oak Placeholder Lab 7", "rating": 4.5, "reviews": 8})
        self.assertEqual(set(row["named"][0]), {"name", "source", "tag", "quote"})
        self.assertEqual(stat.S_IMODE(t.stat().st_mode), 0o700)
        self.assertEqual(stat.S_IMODE((t / "derive.json").stat().st_mode), 0o600)
        self.assertEqual(stat.S_IMODE((t / ALPHA / f"{MODE}.json").stat().st_mode), 0o600)

    def test_studio_region_from_config_or_none(self):
        cap = dict(bs.spec()["capture"], studio_region="")
        s = self.build(capture=cap)
        (self.root / "config" / "studio.json").write_text(json.dumps(dict(evidence.STUDIO_DEFAULT, studio_region="Example Valley, CA")))
        self.run_ok(s)
        d = json.loads((self.target(s) / "derive.json").read_text())
        self.assertEqual((d["studio_region"], d["studio_region_source"]), ("Example Valley, CA", "config"))
        (self.root / "config" / "studio.json").write_text(json.dumps(evidence.STUDIO_DEFAULT))
        _, err = self.run_ok(s, "--force")
        d = json.loads((self.target(s) / "derive.json").read_text())
        self.assertEqual((d["studio_region"], d["studio_region_source"]), ("", "none"))
        self.assertIn("warning: run", err)
        self.assertIn("studio_region is empty", err)

    def test_job_file_absent_gives_null_job_id_and_a_warning(self):
        s = self.build(job_id=None)
        _, err = self.run_ok(s)
        self.assertIsNone(json.loads((self.target(s) / "derive.json").read_text())["job_id"])
        self.assertIn("out/job-run1.json absent; job_id is null", err)

    def test_dry_run_prints_the_plan_and_writes_nothing(self):
        s = self.build()
        out_dir = self.tmp / "dry"
        code, out, err = self.derive("--run", s["run_dir"], "--cell-dir", s["cell_dir"], "--out", out_dir, "--dry-run")
        self.assertEqual(code, 0, err)
        self.assertIn(f"target {out_dir / s['run_id']} (new)", out)
        self.assertIn("capture_dates 2026-11-30", out)
        self.assertIn(f"subject {ALPHA}: google_ai_overview 6 rows, google_ai_mode 6 rows", out)
        self.assertIn("dry run: nothing written", out)
        self.assertFalse(out_dir.exists())


class Refusals(DeriveCase):
    def test_unsealed_or_mismatched_run_is_refused(self):
        s = self.build(seal=False)
        self.assert_refused(s, "run is not sealed")

        with tempfile.TemporaryDirectory() as other:
            self.tmp = Path(other).resolve()
            s = self.build()
            f = s["run_dir"] / "raw" / f"{MODE}-run1.json"
            data = bytearray(f.read_bytes())
            data[-2] = ord(" ") if data[-2] != ord(" ") else ord("\t")   # one changed byte
            os.chmod(f, 0o600)
            f.write_bytes(bytes(data))
            os.chmod(f, 0o400)
            self.assert_refused(s, f"raw/{MODE}-run1.json: hash or size mismatch")

    def test_out_inside_sealed_run_or_git_tree_is_refused(self):
        s = self.build()
        git = self.tmp / "repo"
        (git / ".git").mkdir(parents=True)
        link = self.tmp / "link"
        link.symlink_to(self.tmp / "elsewhere", target_is_directory=True)
        cases = [
            (s["run_dir"], "inside a run folder"),
            (s["run_dir"] / "out" / "derived", "inside a run folder"),
            (s["cell_dir"] / "runs" / "derived", "under a runs/ folder"),
            (s["cell_dir"] / "runs" / "2026-11-30" / "derived", "under a runs/ folder"),
            (git / "derived", "inside a git repository"),
            (link, "is a symlink"),
        ]
        for out, needle in cases:
            with self.subTest(out=str(out)):
                self.assert_refused(s, needle, "--out", out)
                self.assertFalse((Path(out) / s["run_id"]).exists())
        self.assertFalse((self.tmp / "elsewhere").exists())
        (self.tmp / "afile").write_text("x")
        self.assert_refused(s, "exists and is not a folder", "--out", self.tmp / "afile")

    def test_inputs_that_do_not_fit_are_refused(self):
        def rows(fn, surface=MODE):
            return {"edit_rows": lambda s, r: fn(r) if s == surface else None}

        def summary(fn, surface=MODE):
            return {"edit_summary": lambda s, d: fn(d) if s == surface else None}

        def other_cell(d):
            d["capture"]["cell"] = dict(d["capture"]["cell"], city="Example Town")

        def region(d):
            d["capture"]["studio_region"] = "Example Other, CA"

        cases = [
            (rows(lambda r: r.pop(2)), "row 'c3': no row for this cell.json prompt (partial run)"),
            (rows(lambda r: r.append(dict(r[0]))), "row 'c1': id appears twice"),
            (rows(lambda r: r[1].update(id="zz")), "row 'zz': id is not a prompt in cell.json"),
            (rows(lambda r: r[1].update(state="weird")), "row 'c2': unknown capture state 'weird'"),
            (rows(lambda r: r[1].pop("captured_at")), "row 'c2': no valid captured_at"),
            (summary(lambda d: d.update(engine=OV)), f"raw/{MODE}-run1.json: engine '{OV}' is not {MODE}"),
            (summary(other_cell), "capture cell city 'Example Town' is not 'Los Angeles' (cell.json)"),
            (summary(region), "the raw files disagree on capture.studio_region"),
            ({"surfaces": [OV]}, f"no raw/{MODE}-run1.json for cell.json surface {MODE}"),
            ({"extra_files": {f"raw/{MODE}-run2.json": b"{}"}}, "exactly one run number, found [1, 2]"),
            ({"extra_files": {"out/job-run2.json": b"{}"}}, "job file of another run number"),
            ({"job_id": "aeo-fixture0001-r7"}, "does not end in -r1"),
        ]
        for kw, needle in cases:
            with self.subTest(needle=needle), tempfile.TemporaryDirectory() as t:
                self.tmp = Path(t).resolve()
                self.assert_refused(self.build(**kw), needle)

    def test_cell_and_subject_files_that_do_not_fit_are_refused(self):
        s = self.build()
        cj = json.loads((self.cell_dir / "cell.json").read_text())
        sub = self.cell_dir / "subjects" / f"{BETA}.json"
        beta = json.loads(sub.read_text())
        cases = [
            (lambda: sub.write_text(json.dumps(dict(beta, branded_prompts=["b3"]))),
             "branded prompt b4 of beta-placeholder-kiln is in no subject file's branded_prompts"),
            (lambda: sub.write_text(json.dumps(dict(beta, branded_prompts=["b3", "b4", "b1"]))),
             "'b1' is not a branded prompt of beta-placeholder-kiln"),
            (lambda: sub.write_text(json.dumps(dict(beta, cell="another-cell"))), "cell 'another-cell' is not"),
            (lambda: sub.write_text(json.dumps(dict(beta, competitors=["x"]))), "Brand keys"),
            (lambda: (self.cell_dir / "cell.json").write_text(json.dumps(dict(cj, surfaces=[OV]))),
             f"surface {MODE} is not in cell.json surfaces"),
            (lambda: (self.cell_dir / "cell.json").write_text(json.dumps(dict(cj, cell=dict(cj["cell"], region="NV")))),
             "capture cell region 'CA' is not 'NV' (cell.json)"),
        ]
        for change, needle in cases:
            with self.subTest(needle=needle):
                change()
                self.assert_refused(s, needle)
                sub.write_text(json.dumps(beta))
                (self.cell_dir / "cell.json").write_text(json.dumps(cj))
        code, _, err = self.derive("--run", s["run_dir"], "--cell-dir", self.root / "prospects")
        self.assertEqual(code, 1)
        self.assertIn("is not <evidence root>/prospects/<cell>", err)

    def test_blank_domain_or_alias_is_refused(self):
        s = self.build()
        sub = self.cell_dir / "subjects" / f"{BETA}.json"
        beta = json.loads(sub.read_text())
        cases = [
            dict(beta, domain=""), dict(beta, domain="   "), dict(beta, aliases=[" "]), dict(beta, aliases=["Ok", ""]),
            dict(beta, weak_aliases=[""]), dict(beta, competitors={"": []}), dict(beta, competitors={" ": ["x"]}),
            dict(beta, competitors={"Pine Example Pottery": [" "]}), dict(beta, name="  "),
        ]
        for case in cases:
            with self.subTest(case={k: case[k] for k in ("name", "domain", "aliases", "weak_aliases", "competitors")}):
                sub.write_text(json.dumps(case))
                self.assert_refused(s, "must not be blank" if case["name"].strip() else "Brand keys")
        # a blank competitor alias would otherwise name that competitor in every answer
        brand = derive.load_brand(FIX / "subjects" / f"{ALPHA}.json")
        self.assertTrue(brand.domain)

    def test_three_branded_ids_of_one_subject_are_refused(self):
        s = self.build()
        cj = json.loads((self.cell_dir / "cell.json").read_text())
        cj["prompts"].append({"id": "b5", "type": "branded", "q": "Beta Placeholder Kiln parking", "subject": BETA})
        (self.cell_dir / "cell.json").write_text(json.dumps(cj))
        sub = self.cell_dir / "subjects" / f"{BETA}.json"
        sub.write_text(json.dumps(dict(json.loads(sub.read_text()), branded_prompts=["b3", "b4", "b5"])))
        self.assert_refused(s, "exactly two branded prompts")

    def test_out_refuses_runs_tree_of_any_store_in_any_case(self):
        s = self.build()
        with tempfile.TemporaryDirectory() as other:
            other = Path(other).resolve()
            cases = [
                s["cell_dir"] / "RUNS" / "2026-11-30",
                s["cell_dir"] / "Runs" / "2026-11-30" / "derived",
                self.root / "PROSPECTS" / "fixture-la-pottery" / "runs" / "2026-11-30",
                other / "prospects" / "other-cell" / "runs" / "2026-11-30",
                other / "clients" / "other-client" / "RUNS" / "2026-11-30" / "x",
            ]
            for out in cases:
                with self.subTest(out=str(out)):
                    self.assert_refused(s, "under a runs/ folder", "--out", out)
            self.assertFalse(any(other.iterdir()), "a refusal created a folder in another store")
            self.assertFalse(any(p.name.lower() == "runs" and p.name != "runs"
                                 for p in s["cell_dir"].iterdir()), "a refusal created a runs-like folder")
            # a folder that only looks like a runs path is fine: no scope and cell name before it
            ok = other / "scratch" / "runs" / "derived"
            self.run_ok(s, "--out", ok)
            self.assertTrue((ok / s["run_id"] / "derive.json").is_file())

    def test_empty_path_argument_exits_2(self):
        s = self.build()
        run, cell = s["run_dir"], s["cell_dir"]
        for argv in (["--run", "", "--cell-dir", cell], ["--run", run, "--cell-dir", ""],
                     ["--run", run, "--cell-dir", cell, "--out", ""], ["--run", "  ", "--cell-dir", cell],
                     ["--job", "aeo-fixture0001", "--cell-dir", "", "--out", ""]):
            with self.subTest(argv=[str(a) for a in argv]):
                code, so, err = self.derive(*argv)
                self.assertEqual(code, 2, so + err)
        self.assertFalse((cell / "derived").exists())

    def test_usage_errors_exit_2(self):
        s = self.build()
        for argv in ([], ["--cell-dir", s["cell_dir"]], ["--run", s["run_dir"], "--job", "aeo-x", "--cell-dir", s["cell_dir"]],
                     ["--job", "../bad", "--cell-dir", s["cell_dir"]], ["--run", s["run_dir"]]):
            with self.subTest(argv=argv):
                code, _, _ = self.derive(*argv)
                self.assertEqual(code, 2)


class Writing(DeriveCase):
    def test_out_folder_is_created(self):
        s = self.build()
        out = self.tmp / "new" / "derived-root"
        self.run_ok(s, "--out", out)
        self.assertEqual(stat.S_IMODE(out.stat().st_mode), 0o700)
        self.assertEqual(stat.S_IMODE((self.tmp / "new").stat().st_mode), 0o700)
        self.assertTrue((out / s["run_id"] / "derive.json").is_file())
        self.assertFalse((s["cell_dir"] / "derived").exists())
        self.assertEqual([p.name for p in out.iterdir() if not p.name.startswith(".")], [s["run_id"]])   # no staging left
        self.run_ok(s)   # the default: <cell dir>/derived
        self.assertTrue((s["cell_dir"] / "derived" / s["run_id"] / "derive.json").is_file())
        self.assertEqual(stat.S_IMODE((s["cell_dir"] / "derived").stat().st_mode), 0o700)

    def test_rerun_is_idempotent(self):
        s = self.build()
        run_before = snapshot(s["run_dir"])
        self.run_ok(s)
        root = s["cell_dir"] / "derived"
        first = snapshot(root)
        out, _ = self.run_ok(s)
        self.assertIn(f"{self.target(s)}: exists, skipped", out)
        self.assertEqual(snapshot(root), first, "a skipped rerun changed a byte, a mode or an mtime")
        self.run_ok(s, "--force")
        forced = snapshot(root)
        files = {k: v[1] for k, v in first.items() if v[1] is not None}
        self.assertEqual({k: v[1] for k, v in forced.items() if v[1] is not None}, files, "--force output differs")
        self.assertEqual(set(forced), set(first), "--force left a staging or old folder")
        self.assertEqual(snapshot(s["run_dir"]), run_before, "the sealed run changed")
        self.assertEqual(evidence.verify(s["run_dir"], self.root), [])

    def test_target_without_derive_json_needs_force(self):
        s = self.build()
        partial = s["cell_dir"] / "derived" / s["run_id"]
        evidence.ensure_dir(partial)
        code, _, err = self.derive("--run", s["run_dir"], "--cell-dir", s["cell_dir"])
        self.assertEqual(code, 1)
        self.assertIn("exists without derive.json", err)
        self.run_ok(s, "--force")
        self.assertTrue((partial / "derive.json").is_file())

    def test_force_replaces_only_derived_output(self):
        s = self.build()
        self.run_ok(s)
        t = self.target(s)
        good = (t / "derive.json").read_bytes()

        def reset(kind):
            if t.is_dir():
                shutil.rmtree(t)
            else:
                t.unlink()
            evidence.ensure_dir(t)
            if kind == "manifest":
                (t / evidence.MANIFEST).write_text("{}")
            elif kind == "git":
                (t / ".git").mkdir()
            elif kind == "foreign":
                (t / "derive.json").write_text(json.dumps({"schema": "zs.other/1"}))
            elif kind == "broken":
                (t / "derive.json").write_text("{")
            elif kind == "file":
                t.rmdir()
                t.write_text("not a folder")

        for kind in ("manifest", "git", "foreign", "broken", "file"):
            reset(kind)
            before = snapshot(t) if t.is_dir() else t.read_bytes()
            for extra in ((), ("--force",)):
                with self.subTest(kind=kind, force=bool(extra)):
                    code, so, err = self.derive("--run", s["run_dir"], "--cell-dir", s["cell_dir"], *extra)
                    self.assertEqual(code, 1, so + err)
                    self.assertIn("not derived output; move it by hand", err)
                    self.assertEqual(snapshot(t) if t.is_dir() else t.read_bytes(), before)
                    self.assertEqual([p.name for p in t.parent.iterdir() if p != t], [".lock"] if (t.parent / ".lock").exists() else [])
        # an empty folder and a derived run (with extra files in it) are still replaced
        reset("empty")
        self.run_ok(s, "--force")
        self.assertEqual((t / "derive.json").read_bytes(), good)
        (t / "stray.txt").write_text("x")
        self.run_ok(s, "--force")
        self.assertFalse((t / "stray.txt").exists())
        self.assertEqual((t / "derive.json").read_bytes(), good)

    def test_skip_refuses_incomplete_or_symlinked_target(self):
        s = self.build()
        self.run_ok(s)
        root = s["cell_dir"] / "derived"
        t = self.target(s)
        # a surface file missing after a partial restore
        (t / ALPHA / f"{MODE}.json").unlink()
        broken = snapshot(root)
        code, so, err = self.derive("--run", s["run_dir"], "--cell-dir", s["cell_dir"])
        self.assertEqual(code, 1, so + err)
        self.assertIn(f"{ALPHA}/{MODE}.json", err)
        self.assertNotIn("exists, skipped", so)
        self.assertEqual(snapshot(root), broken, "a refusal changed a byte or an mtime")
        self.run_ok(s, "--force")   # the repair
        out, _ = self.run_ok(s)
        self.assertIn("exists, skipped", out)
        # a derive.json of another sealed manifest
        d = json.loads((t / "derive.json").read_text())
        (t / "derive.json").write_text(json.dumps(dict(d, source_manifest_sha256="0" * 64), indent=1) + "\n")
        other = snapshot(root)
        code, so, err = self.derive("--run", s["run_dir"], "--cell-dir", s["cell_dir"])
        self.assertEqual(code, 1, so + err)
        self.assertIn("source_manifest_sha256", err)
        self.assertEqual(snapshot(root), other)
        # a symlinked target, with and without --force
        shutil.rmtree(t)
        elsewhere = self.tmp / "elsewhere"
        evidence.ensure_dir(elsewhere)
        t.symlink_to(elsewhere, target_is_directory=True)
        linked = snapshot(root)
        for extra in ((), ("--force",)):
            code, so, err = self.derive("--run", s["run_dir"], "--cell-dir", s["cell_dir"], *extra)
            self.assertEqual(code, 1, so + err)
            self.assertIn("symlink", err)
            self.assertNotIn("exists, skipped", so)
            self.assertEqual(snapshot(root), linked)
        self.assertEqual(list(elsewhere.iterdir()), [])

    def test_interrupt_during_force_publish_exits_1_and_restores(self):
        s = self.build()
        self.run_ok(s)
        root = s["cell_dir"] / "derived"
        first = snapshot(self.target(s))
        real = os.rename

        def at_publish(src, dst, *a, **k):   # Ctrl-C on the staging-to-target rename
            if Path(src).name.endswith(".staging") and Path(dst).name == s["run_id"]:
                raise KeyboardInterrupt
            return real(src, dst, *a, **k)

        def after_move_aside(src, dst, *a, **k):   # Ctrl-C right after the old target moved aside
            real(src, dst, *a, **k)
            if Path(dst).name.endswith(".old"):
                raise KeyboardInterrupt

        for name, hook in (("publish", at_publish), ("move-aside", after_move_aside)):
            with self.subTest(at=name), mock.patch.object(derive.os, "rename", hook):
                code, so, err = self.derive("--run", s["run_dir"], "--cell-dir", s["cell_dir"], "--force")
            self.assertEqual(code, 1, so + err)
            self.assertIn("error: interrupted", err)
            self.assertEqual(snapshot(self.target(s)), first, "the old target did not come back unchanged")
            self.assertEqual(sorted(p.name for p in root.iterdir()), [".lock", s["run_id"]])   # no .staging, no .old

    def test_out_is_synced_before_old_folders_are_removed(self):
        s = self.build()
        self.run_ok(s)
        root = (s["cell_dir"] / "derived").resolve()
        events = []
        real_sync, real_rm = derive._fsync, derive._remove
        with mock.patch.object(derive, "_fsync", lambda p: (events.append(("sync", Path(p))), real_sync(p))[1]), \
                mock.patch.object(derive, "_remove", lambda p: (events.append(("remove", Path(p))), real_rm(p))[1]):
            self.run_ok(s, "--force")
        kinds = [(k, p) for k, p in events if k == "sync" and p == root or k == "remove"]
        self.assertEqual([k for k, _ in kinds], ["sync", "remove"], events)

    def test_derived_target_that_also_holds_a_checkout_or_run_is_not_replaced(self):
        s = self.build()
        self.run_ok(s)
        t = self.target(s)
        for name, make in ((".git", lambda p: p.mkdir()), (evidence.MANIFEST, lambda p: p.write_text("{}"))):
            make(t / name)
            before = snapshot(t)
            for extra in ((), ("--force",)):
                with self.subTest(name=name, force=bool(extra)):
                    code, so, err = self.derive("--run", s["run_dir"], "--cell-dir", s["cell_dir"], *extra)
                    self.assertEqual(code, 1, so + err)
                    self.assertIn("not derived output; move it by hand", err)
                    self.assertEqual(snapshot(t), before)
            if (t / name).is_dir():
                shutil.rmtree(t / name)
            elif (t / name).exists():
                (t / name).unlink()

    def test_lost_race_to_another_import_skips_instead_of_refusing(self):
        s = self.build()
        real = derive.evidence.dir_lock
        calls = []

        def lock_after_other_import(out, *a, **k):   # the other import finishes between our check and our lock
            if Path(out).name == "derived" and not calls:   # (verify also takes a lock, on the run folder)
                calls.append(1)
                self.run_ok(s)
            return real(out, *a, **k)

        with mock.patch.object(derive.evidence, "dir_lock", lock_after_other_import):
            code, so, err = self.derive("--run", s["run_dir"], "--cell-dir", s["cell_dir"])
        self.assertEqual(code, 0, so + err)
        self.assertIn("exists, skipped", so)
        self.assertEqual(sorted(p.name for p in (s["cell_dir"] / "derived").iterdir()), [".lock", s["run_id"]])

    def test_skip_refuses_symlinked_subject_folder(self):
        s = self.build()
        self.run_ok(s)
        t = self.target(s)
        outside = self.tmp / "outside"
        shutil.copytree(t / ALPHA, outside)
        shutil.rmtree(t / ALPHA)
        (t / ALPHA).symlink_to(outside, target_is_directory=True)
        before = snapshot(t)
        code, so, err = self.derive("--run", s["run_dir"], "--cell-dir", s["cell_dir"])
        self.assertEqual(code, 1, so + err)
        self.assertNotIn("exists, skipped", so)
        self.assertEqual(snapshot(t), before)

    def test_interrupt_while_staging_or_cleaning_up_leaves_nothing_behind(self):
        s = self.build()
        root = s["cell_dir"] / "derived"
        real_mk, real_rm = derive.tempfile.mkdtemp, derive._remove

        def mk_then_interrupt(*a, **k):   # Ctrl-C right after the staging folder exists
            real_mk(*a, **k)
            raise KeyboardInterrupt

        with mock.patch.object(derive.tempfile, "mkdtemp", mk_then_interrupt):
            code, so, err = self.derive("--run", s["run_dir"], "--cell-dir", s["cell_dir"])
        self.assertEqual((code, "error: interrupted" in err), (1, True), so + err)
        self.assertEqual([p.name for p in root.iterdir()], [".lock"])   # no .staging
        self.run_ok(s)
        first = snapshot(self.target(s))

        def rm_interrupt(path):   # Ctrl-C while the old folder is removed, after the new run is in place
            raise KeyboardInterrupt

        with mock.patch.object(derive, "_remove", rm_interrupt):
            code, so, err = self.derive("--run", s["run_dir"], "--cell-dir", s["cell_dir"], "--force")
        self.assertEqual(code, 1, so + err)
        self.assertIn("error: interrupted", err)
        self.assertIn(".old", err)   # names the folder left behind
        self.assertEqual({k: v[1] for k, v in snapshot(self.target(s)).items()}, {k: v[1] for k, v in first.items()})
        for p in root.iterdir():
            if p.name.endswith(".old"):
                real_rm(p)

    def test_failure_while_writing_removes_staging(self):
        s = self.build()
        with mock.patch.object(derive.track, "save", side_effect=OSError("disk full (invented)")):
            code, _, err = self.derive("--run", s["run_dir"], "--cell-dir", s["cell_dir"])
        self.assertEqual(code, 1)
        self.assertIn("disk full", err)
        root = s["cell_dir"] / "derived"
        self.assertEqual([p.name for p in root.iterdir()], [".lock"])   # no target, no staging folder
        self.run_ok(s)
        first = snapshot(self.target(s))
        with mock.patch.object(derive, "_fill", side_effect=OSError("disk full (invented)")):
            code, _, err = self.derive("--run", s["run_dir"], "--cell-dir", s["cell_dir"], "--force")
        self.assertEqual(code, 1)
        self.assertEqual(snapshot(self.target(s)), first, "a failed --force changed the derived run")
        self.assertEqual(sorted(p.name for p in root.iterdir()), [".lock", s["run_id"]])   # staging removed


class Hosts(DeriveCase):
    def test_new_files_link_only_example_hosts(self):
        aeo = Path(derive.__file__).resolve().parent.parent
        files = [aeo / "zs_aeo" / "derive.py", aeo / "DERIVE.md", Path(__file__).resolve(),
                 *sorted(p for p in (FIX).rglob("*") if p.is_file() and "__pycache__" not in p.parts)]
        rx = re.compile(r"https?://([^\s/?#\"'<>)\]\\]+)", re.I)
        bad = []
        for f in files:
            for m in rx.finditer(f.read_text(errors="replace")):
                host = m.group(1).rsplit("@", 1)[-1].split(":")[0].lower().rstrip(".")
                if not host.endswith(".example"):
                    bad.append(f"{f.relative_to(aeo)}: {m.group(0)}")
        self.assertEqual(bad, [])


class JobForm(DeriveCase):
    def test_job_form_imports_every_sealed_run(self):
        r1 = self.build()
        r2 = self.build(run_no=2, job_id="aeo-fixture0001-r2", run_date="2026-12-01")
        other = self.build(job_id="aeo-other0002-r1")
        code, out, err = self.derive("--job", "aeo-fixture0001", "--cell-dir", self.cell_dir)
        self.assertEqual(code, 0, out + err)
        root = self.cell_dir / "derived"
        self.assertEqual(sorted(p.name for p in root.iterdir() if not p.name.startswith(".")),
                         sorted([r1["run_id"], r2["run_id"]]))
        self.assertFalse((root / other["run_id"]).exists())
        for s, n in ((r1, 1), (r2, 2)):
            d = json.loads((root / s["run_id"] / "derive.json").read_text())
            self.assertEqual((d["job_id"], d["run_no"]), ("aeo-fixture0001", n))
        self.assertLess(out.index(r1["run_id"]), out.index(r2["run_id"]))   # run order

    def test_job_form_refuses_when_any_run_is_not_clean(self):
        self.build()
        self.build(run_no=2, job_id="aeo-fixture0001-r2", seal=False)
        code, _, err = self.derive("--job", "aeo-fixture0001", "--cell-dir", self.cell_dir)
        self.assertEqual(code, 1)
        self.assertIn("run is not sealed", err)
        self.assertFalse((self.cell_dir / "derived").exists())
        code, _, err = self.derive("--job", "aeo-nothing0003", "--cell-dir", self.cell_dir)
        self.assertEqual(code, 1)
        self.assertIn("no run of job aeo-nothing0003", err)


if __name__ == "__main__":
    unittest.main()

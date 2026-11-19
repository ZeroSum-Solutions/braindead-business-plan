"""Learn (P11) in a throwaway store: lift against a hand calculation, thresholds, Spearman, review, dashboard, spot check, H2."""
from __future__ import annotations

import json
import math
import re
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from _lib import paths
from _lib.data import Store
from learn import calibrate, dashboard, experiments, lift, review, spotcheck
from learn.join import join_posts
from learn.verify import run_h2
from measure import replay

NOW = datetime(2026, 11, 19, 12, 0, tzinfo=timezone.utc)
CODE_ROOT = paths.DEFAULT_ROOT


class Lift(unittest.TestCase):
    """Hand calculation on a seeded set. Prior holds, oldest first: 0.90 0.10 then ten values. Only the newest ten count:
    sorted 0.25 0.30 0.35 0.40 0.45 0.50 0.55 0.60 0.65 0.70, so the median is (0.45 + 0.50) / 2 = 0.475."""
    PRIOR = [0.90, 0.10, 0.30, 0.35, 0.40, 0.45, 0.50, 0.55, 0.60, 0.65, 0.70, 0.25]

    def test_median_and_lift_equal_the_hand_calculation(self):
        r = lift.lift_value(0.57, self.PRIOR)
        self.assertAlmostEqual(r["baseline"], 0.475, places=12)
        self.assertAlmostEqual(r["lift"], 1.2, places=12)
        self.assertAlmostEqual(lift.lift_value(0.76, self.PRIOR)["lift"], 1.6, places=12)
        self.assertAlmostEqual(lift.lift_value(0.28, self.PRIOR)["lift"], 0.28 / 0.475, places=12)

    def test_older_than_ten_do_not_count(self):
        self.assertEqual(lift.baseline(self.PRIOR)[1], 10)

    def test_fewer_than_three_comparables_is_unavailable_not_zero(self):
        r = lift.lift_value(0.5, [0.4, 0.5])
        self.assertIsNone(r["lift"])
        self.assertEqual(r["status"], "unavailable")

    def test_seeded_check_helper_passes(self):
        self.assertTrue(lift.seeded_check()["ok"])

    def test_thresholds(self):
        c = lambda **kw: lift.classify({k: {"lift": v} for k, v in kw.items()})
        self.assertEqual(c(a=1.5, b=1.0), "winner")
        self.assertEqual(c(a=1.49, b=1.0), "none")
        self.assertEqual(c(a=0.6, b=1.0), "loser")
        self.assertEqual(c(a=0.61, b=1.0), "none")
        self.assertEqual(c(a=1.8, b=0.5), "mixed")
        self.assertEqual(c(a=None, b=None), "unavailable")


class Calibrate(unittest.TestCase):
    def test_spearman_by_hand(self):
        # x ranks 1..5; y = 5 6 7 8 7 has ranks 1 2 3.5 5 3.5; d = 0 0 -0.5 -1 1.5 relative to x ranks 1 2 3 4 5
        # rho = cov / sqrt(vx * vy) = 8 / sqrt(10 * 9.5)
        self.assertAlmostEqual(calibrate.spearman([1, 2, 3, 4, 5], [5, 6, 7, 8, 7]), 8 / math.sqrt(10 * 9.5), places=12)
        self.assertAlmostEqual(calibrate.spearman([1, 2, 3], [3, 2, 1]), -1.0)
        self.assertIsNone(calibrate.spearman([1, 2, 3], [4, 4, 4]))

    def test_ties_share_the_mean_rank(self):
        self.assertEqual(calibrate.ranks([10, 20, 20, 30]), [1.0, 2.5, 2.5, 4.0])


    def test_at_thirty_pairs_the_correlation_is_reported_and_nothing_is_applied(self):
        from types import SimpleNamespace as NS
        class FakeStore:
            def current(self, table, rehearsal):
                return [{"mean": float(i), "subject_id": f"p{i}"} for i in range(30)]
        posts = [NS(id=f"p{i}", spec={}, post={}) for i in range(30)]
        lifts = {f"p{i}": {"metrics": {"three_sec_hold": {"lift": 0.5 + i / 20}}} for i in range(30)}
        r = calibrate.status(FakeStore(), posts, lifts, rehearsal=True)
        self.assertEqual(r["n_pairs"], 30)
        self.assertAlmostEqual(r["rho"], 1.0)
        self.assertTrue(r["tuned"])
        self.assertIn("proposed, not applied", r["line"])
        r29 = calibrate.status(FakeStore(), posts[:29], lifts, rehearsal=True)
        self.assertFalse(r29["tuned"])
        self.assertIn("not tuned", r29["line"])


class Experiments(unittest.TestCase):
    def test_metric_follows_the_variable_and_the_stop_rule_names_it(self):
        for var, metric in (("hook_type", "three_sec_hold"), ("ending_type", "avg_watch_s")):
            e = experiments.design([{"field": var, "winner": "a", "loser": "b", "n_winner": 2, "n_loser": 2}], NOW, week="2026-W47")
            self.assertEqual(e["metric"], metric)
            label = experiments.METRIC_LABEL[metric]
            self.assertIn(label, e["hypothesis"])
            self.assertIn(label, e["stop_rule"])
            other = experiments.METRIC_LABEL["avg_watch_s" if metric == "three_sec_hold" else "three_sec_hold"]
            self.assertNotIn(other, e["hypothesis"])
        self.assertIn("Stop at the first of", e["stop_rule"])


class Pipeline(unittest.TestCase):
    """One replayed store shared by the class: it is the slow part."""

    @classmethod
    def setUpClass(cls):
        cls._tmp = tempfile.TemporaryDirectory(prefix="learn-test-")
        cls.root = Path(cls._tmp.name) / "root"
        cls.store = Store(cls.root)
        cls.store.ensure_files()
        replay.run(cls.store, log=lambda m: None)
        cls.out = cls.root / "out"
        cls.r = review.write(cls.store, cls.out, rehearsal=True, now=NOW, source_url="engine:test", rights_note="internal_rehearsal: test")
        cls.d = dashboard.build(cls.store, CODE_ROOT, cls.out, now=NOW)

    @classmethod
    def tearDownClass(cls):
        cls._tmp.cleanup()

    def test_winners_and_losers_are_the_planted_ones(self):
        f = self.r["facts"]
        self.assertEqual(sorted(e["label"] for e in f["winners"]), ["instagram day 05", "instagram day 06"])
        self.assertEqual(sorted(e["label"] for e in f["losers"]), ["instagram day 09", "instagram day 10"])

    def test_posts_without_a_baseline_have_no_lift(self):
        e = {x["label"]: x for x in self.r["facts"]["entries"]}["instagram day 01"]
        self.assertIsNone(e["lift"]["three_sec_hold"])
        self.assertEqual(e["class"], "unavailable")

    def test_disputed_window_is_not_used(self):
        posts, _ = join_posts(self.store, rehearsal=True, now=NOW)
        d = [p for p in posts if p.snaps.get("48h", {}).get("state") == "disputed"]
        self.assertEqual(len(d), 1)
        self.assertEqual(d[0].metric("48h", "views")[1], "disputed")

    def test_review_has_three_changes_one_experiment_and_not_tuned(self):
        f = self.r["facts"]
        md = (self.out / "monday.md").read_text()
        self.assertEqual(len(f["changes"]), 3)
        self.assertEqual(len(re.findall(r"\*\*Stop rule:\*\*", md)), 1)
        self.assertIn("not tuned", md)
        self.assertFalse(f["calibration"]["tuned"])
        self.assertIn("Shared by every winner", md)
        self.assertIn("Shared by every loser", md)

    def test_review_is_recorded_but_nothing_is_applied(self):
        exps = self.store.current("experiments", rehearsal=True)
        self.assertEqual([e["status"] for e in exps], ["proposed"])
        revs = self.store.current("reviews", rehearsal=True)
        self.assertEqual(len(revs), 1)
        self.assertIsNone(revs[0].get("decided_by"))

    def test_review_row_carries_the_content_hash_and_a_changed_review_is_a_new_row(self):
        from _lib import hashing
        md = (self.out / "monday.md").read_text().replace(self.r["facts"]["generated_for"], "")
        rev = self.store.current("reviews", rehearsal=True)[0]
        self.assertEqual(rev["data"]["monday_md_content_sha256"], hashing.sha256_bytes(md.encode("utf-8")))
        later = review.write(self.store, self.out, rehearsal=True, now=NOW.replace(minute=5), source_url="engine:test", rights_note="internal_rehearsal: test")
        self.assertEqual(later["rows"]["review"], rev["id"])           # same rows, later clock: the same review

    def test_a_changed_proposal_supersedes_the_undecided_one_and_a_decided_week_is_left_alone(self):
        t = tempfile.TemporaryDirectory(prefix="learn-supersede-")
        self.addCleanup(t.cleanup)
        st = Store(Path(t.name) / "root")
        st.ensure_files()
        replay.run(st, log=lambda m: None)
        kw = dict(rehearsal=True, now=NOW, source_url="engine:test", rights_note="internal_rehearsal: test")
        review.write(st, Path(t.name) / "o", **kw)
        first = st.current("experiments", rehearsal=True)[0]
        old = dict(first)
        review.write(st, Path(t.name) / "o", **kw)                       # same content: nothing new
        self.assertEqual([r["id"] for r in st.current("experiments", rehearsal=True)], [old["id"]])
        # a changed proposal in the same week replaces the undecided one
        e = dict(review.build_facts(st, rehearsal=True, now=NOW)["experiment"], hypothesis="changed", metric="three_sec_hold")
        new = experiments.record(st, e, rehearsal=True, source_url="engine:test", rights_note="x")
        cur = st.current("experiments", rehearsal=True)
        self.assertEqual([r["id"] for r in cur], [new["id"]])
        self.assertEqual(new["supersedes"], old["id"])
        # once a person has decided the week, nothing is proposed over it
        st.append("experiments", {**{k: v for k, v in new.items() if k not in ("id", "created_at", "idempotency_key", "rehearsal")},
                                  "status": "running", "supersedes": new["id"]}, rehearsal=True, idempotency_key="decide")
        again = experiments.record(st, e | {"hypothesis": "yet another"}, rehearsal=True, source_url="engine:test", rights_note="x")
        self.assertEqual(again["status"], "running")
        self.assertEqual(len(st.current("experiments", rehearsal=True)), 1)

    def test_pipes_in_values_do_not_break_the_table(self):
        row = {"post_id": "p1", "platform": "instagram", "label": "a | b\nc", "views": None,
               "lift": {"three_sec_hold": None, "avg_watch_s": None},
               "tokens": {"ending_type": "x|y", "first_frame_type": None, "hook_type": None, "length_band": None}}
        line = review._table([row])[2]
        self.assertEqual(len(re.findall(r"(?<!\\)\|", line)), 11)       # 10 cells -> 11 unescaped pipes
        self.assertIn("a \\| b c", line)

    def test_review_rerun_does_not_duplicate_rows(self):
        review.write(self.store, self.out, rehearsal=True, now=NOW, source_url="engine:test", rights_note="internal_rehearsal: test")
        self.assertEqual(len(self.store.current("experiments", rehearsal=True)), 1)
        self.assertEqual(len(self.store.current("reviews", rehearsal=True)), 1)

    def test_dashboard_order_and_labels(self):
        page = (self.out / "dashboard.html").read_text()
        order = [page.index(f'<section id="{s}">') for s in ("business", "content", "rehearsal", "production", "checks")]
        self.assertEqual(order, sorted(order))
        self.assertIn("INTERNAL REHEARSAL", page)
        self.assertNotIn("<script", page)
        self.assertEqual(re.findall(r"https?://[^\s\"')<]+", page.replace("http://www.w3.org/2000/svg", "")), [])

    def test_business_tiles_are_unavailable_without_an_export(self):
        doc = json.loads((self.out / "dashboard.json").read_text())
        biz = {f["id"]: f for f in doc["figures"] if f["id"].startswith("biz_") and "attr" not in f["id"]}
        self.assertEqual(len(biz), 4)
        self.assertTrue(all(f["display"] == "unavailable" and f["value"] is None for f in biz.values()))

    def test_dashboard_json_leads_with_the_brief_measures(self):
        doc = json.loads((self.out / "dashboard.json").read_text())
        self.assertEqual(doc["business_first"], list(dashboard.BRIEF8_FIRST))

    def test_malformed_export_does_not_break_the_build(self):
        p = self.root / "data" / "business_export.json"
        p.write_text('{"as_of":"2026-11-19T00:00:00Z","paid_pilots":NaN,"accepted_work":[1],"cash_collected_usd":1.5,"booked_calls":2}')
        try:
            out = self.root / "out-malformed"
            dashboard.build(self.store, CODE_ROOT, out, now=NOW)
            f = {x["id"]: x for x in json.loads((out / "dashboard.json").read_text())["figures"]}
            self.assertEqual(f["biz_paid_pilots"]["display"], "unavailable")
            self.assertEqual(f["biz_accepted_work"]["display"], "unavailable")
            self.assertEqual(f["biz_booked_calls"]["display"], "2")
        finally:
            p.unlink()

    def test_the_network_check_catches_every_way_to_load_something(self):
        from learn.verify import network_refs
        clean = '<a href="#x">a</a><style>@font-face{src:url(data:font/woff2;base64,AAAA//wB)}</style><svg xmlns="http://www.w3.org/2000/svg"></svg>'
        self.assertEqual(network_refs(clean), [])
        for bad in ('<img src="//cdn.example/a.png">', '<link rel="stylesheet" href="x.css">', '<a href="page.html">x</a>',
                    '<style>@import "x.css";</style>', '<div style="background:url(x.png)"></div>', '<form action="/p"></form>',
                    '<script>1</script>', '<meta http-equiv="refresh" content="0;url=x">', "see https://example.com"):
            self.assertTrue(network_refs(bad), bad)

    def test_sql_in_dashboard_json_escapes_quotes(self):
        self.assertEqual(dashboard._q("o'brien"), "o''brien")

    def test_business_export_is_shown_when_present(self):
        (self.root / "data" / "business_export.json").write_text(json.dumps({"as_of": "2026-11-19T00:00:00Z", "source": "test", "paid_pilots": 0,
                                                                              "cash_collected_usd": 1500}))
        try:
            out = self.root / "out2"
            dashboard.build(self.store, CODE_ROOT, out, now=NOW)
            f = {x["id"]: x for x in json.loads((out / "dashboard.json").read_text())["figures"]}
            self.assertEqual(f["biz_paid_pilots"]["display"], "0")                 # the export says zero, so zero is shown
            self.assertEqual(f["biz_cash_collected_usd"]["display"], "$1,500")
            self.assertEqual(f["biz_booked_calls"]["display"], "unavailable")      # absent field
        finally:
            (self.root / "data" / "business_export.json").unlink()

    def test_spot_check_matches_the_sql(self):
        sc = spotcheck.run(self.store, self.out)
        self.assertTrue(sc["ok"], sc["mismatches"])
        self.assertEqual(len(sc["sample_10"]), 10)
        self.assertTrue(all(s["match"] for s in sc["sample_10"]))
        self.assertGreater(sc["monday_cells_checked"], 0)

    def test_spot_check_catches_a_wrong_figure(self):
        out = self.root / "out3"
        out.mkdir()
        for n in ("dashboard.json", "monday.md"):
            (out / n).write_text((self.out / n).read_text())
        page = (self.out / "dashboard.html").read_text()
        page = page.replace('data-figure="reh_posts" data-value="24"', 'data-figure="reh_posts" data-value="25"')
        (out / "dashboard.html").write_text(page)
        sc = spotcheck.run(self.store, out, rebuild=False)
        self.assertFalse(sc["ok"])
        self.assertEqual([m["id"] for m in sc["mismatches"]], ["reh_posts"])

    def test_h2_passes_and_fails_when_production_leads(self):
        rep = run_h2(self.store, self.out)
        self.assertTrue(rep["ok"], rep["failed"])
        out = self.root / "out4"
        out.mkdir()
        for n in ("dashboard.json", "monday.md", "review.facts.json"):
            (out / n).write_text((self.out / n).read_text())
        page = (self.out / "dashboard.html").read_text()
        prod = re.search(r'<section id="production">.*?</section>', page, re.S).group(0)
        page = page.replace(prod, "").replace('<section id="business">', prod + '<section id="business">')
        (out / "dashboard.html").write_text(page)
        bad = run_h2(self.store, out, spot=False)
        self.assertFalse(bad["ok"])
        self.assertIn("leads with BRIEF section 8 measures", bad["failed"])

    def test_orphan_post_is_reported(self):
        t = tempfile.TemporaryDirectory(prefix="learn-orphan-")
        self.addCleanup(t.cleanup)
        s = Store(Path(t.name) / "root")
        s.ensure_files()
        replay.run(s, log=lambda m: None)
        sc = s.current("scripts", rehearsal=True)[0]
        from measure import store as mstore
        s.append("posts", {"script_id": sc["id"], "platform": "instagram", "url": "https://example.test/orphan", "posted_at": "2026-11-01T18:00:00Z",
                           "approved_by": "internal_rehearsal", "approval_ref": "rehearsal:no-public-post", "poster": "rehearsal-fixture",
                           "ai_label": False, "source_url": mstore.REH_SOURCE_URL, "rights_note": mstore.REH_RIGHTS, "data": {"native_id": "orphan-1"}},
                 rehearsal=True)
        _, orphans = join_posts(s, rehearsal=True, now=NOW)
        self.assertEqual(len(orphans), 1)
        self.assertIn("no spec", orphans[0])


if __name__ == "__main__":
    unittest.main()

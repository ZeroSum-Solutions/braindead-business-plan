"""Digest build end to end in a temporary store with injected model runners: no network, no model, no Slack."""
from __future__ import annotations

import json
import re
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from _lib.data import Store
from digest import build, compose, render, slack

NOW = datetime(2026, 11, 19, 12, 0, tzinfo=timezone.utc)
RIGHTS = "Public metadata, internal study."


def jev_stub(payload: str) -> str:
    doc = json.loads(payload)
    ans = {}
    for k, q in doc["questions"].items():
        if k.endswith("_hype") or k.endswith("_promise"):
            ans[k] = {"type": "choice", "choice": "no", "probabilities": {"yes": 0.05, "no": 0.95}}
        elif k.endswith("_strength"):
            n = int(re.match(r"i(\d+)_", k).group(1))
            s = max(0.1, 0.9 - n * 0.03)
            ans[k] = {"type": "choice", "choice": "strong", "probabilities": {"strong": s, "ok": 1 - s, "weak": 0.0}}
        else:
            ans[k] = {"type": "choice", "choice": "core" if "core" in q["criteria"] else list(q["criteria"])[0], "confidence": 0.9}
    return json.dumps({"answers": ans})


def claude_stub(argv, prompt, env, timeout):
    if "that report a real CHANGE" in prompt:
        return 0, json.dumps({"picks": [
            {"key": "A1", "changed": "Google now shows citations in AI Mode.", "for_us": "We have no llms.txt.", "site_check": "file:/llms.txt"},
            {"key": "A2", "changed": "A study measured a 12 percent traffic drop.", "for_us": "No action for us yet.", "site_check": None},
            {"key": "A9", "changed": "ghost", "for_us": "ghost", "site_check": None},
            {"key": "A3", "changed": "Perplexity changed how it cites sources.", "for_us": "No action for us yet.", "site_check": None}]}), ""
    if "short-video ideas" in prompt:
        ideas = []
        for i in range(16):
            ideas.append({"title": f"Idea {i}", "pillar": ["story", "decisions", "aeo", "build", "human"][i % 5], "hook": f"We tried number {i} today",
                          "angle": "One sentence.", "needs_footage": "Screen capture of the real test", "why_now": "Outlier O1 beat its median.",
                          "evidence": ["O1", "T1"]})
        ideas.append({"title": "Hype", "pillar": "build", "hook": "This changes everything now", "angle": "x", "needs_footage": "y",
                      "why_now": "z", "evidence": ["O1"]})
        return 0, json.dumps(ideas), ""
    if "editor of a weekly" in prompt:
        return 0, json.dumps({"intro": "Agents drew the biggest outlier at 49.0x. That tells us what to film.", "outliers": "Specific results win.",
                              "signals": "Watch agents.", "keywords": "One term rose.", "aeo": "Add llms.txt first.", "ideas": "Pick by footage."}), ""
    return 0, "[]", ""


def seed(store: Store):
    cid = store.append("creators", {"platform": "youtube", "handle": "@a", "url": "https://www.youtube.com/@a", "niche": "ai", "why_follow": "x",
                                    "added_by": "agent", "status": "proposed", "source_url": "https://www.youtube.com/@a", "rights_note": RIGHTS}).row["id"]
    for i in range(1, 8):
        o = store.append("outliers", {"creator_id": cid, "platform": "youtube", "post_url": f"https://www.youtube.com/watch?v={i}", "views": 1000 * i,
                                      "baseline_views": 100, "outlier_score": 50.0 - i, "tier": "exceptional", "provisional": False, "topic": "ai agents",
                                      "hook_text": f"Outlier hook number {i} here", "format": "video", "why_it_worked": "Likely a named result.",
                                      "scanned_at": "2026-11-19T00:00:00Z", "posted_at": "2026-11-10T00:00:00Z",
                                      "source_url": f"https://www.youtube.com/watch?v={i}", "rights_note": RIGHTS, "data": {"creator": f"Creator {i}"}},
                         idempotency_key=f"o{i}").row
        store.append("hooks", {"outlier_id": o["id"], "text": o["hook_text"], "hook_type": "number", "origin": "outlier", "weight": 1.0,
                               "source_url": o["source_url"], "rights_note": RIGHTS}, idempotency_key=f"h{i}")
    for t in range(6):
        topic = f"topic {t}"
        for j, org in enumerate(("a.com", "b.com", "c.com")):
            store.append("signals", {"source": "blog", "url": f"https://{org}/{t}", "title": f"Headline {t} {org}", "seen_at": "2026-11-18T00:00:00Z",
                                     "topic": topic, "strength": 0.3, "origin_domain": org, "source_url": f"https://{org}/{t}", "rights_note": RIGHTS},
                         idempotency_key=f"s{t}{j}")
        store.append("trends", {"topic": topic, "first_seen": "2026-11-10T00:00:00Z", "signal_count": 3, "status": "promoted", "note": "n",
                                "origins": ["a.com", "b.com", "c.com"], "source_url": f"https://a.com/{t}", "rights_note": RIGHTS,
                                "data": {"independent": 3}}, idempotency_key=f"t{t}")
    titles = ("Google adds AI Mode citations", "Study: traffic to the open web fell 12 percent in AI search", "Perplexity changes how it cites sources")
    for j, title in enumerate(titles):
        store.append("signals", {"source": "blog", "url": f"https://news{j}.com/x", "title": title, "seen_at": f"2026-11-{18 - j}T00:00:00Z",
                                 "topic": "ai search and aeo", "strength": 0.3, "origin_domain": f"news{j}.com",
                                 "source_url": f"https://news{j}.com/x", "rights_note": RIGHTS}, idempotency_key=f"aeo{j}")
    for i in range(6):
        store.append("keywords", {"term": f"term {i}", "source": "hn-algolia", "kind": "rising", "seen_at": "2026-11-19T00:00:00Z",
                                  "pillar": "build" if i % 2 else None, "source_url": f"https://hn.algolia.com/api/v1/search?q={i}",
                                  "rights_note": RIGHTS, "data": {"ratio": 2.0 + i, "recent_7d": 10 + i, "prior_21d": 14, "prior_weekly_avg": 4.7}},
                     idempotency_key=f"k{i}")
    store.append("aeo_checks", {"prompt_id": "file:/llms.txt", "engine": "site-check", "observed_at": "2026-11-19T00:00:00Z", "status": "missing",
                                "source_surface": "https://zerosumsolutions.com/llms.txt", "source_url": "https://zerosumsolutions.com/llms.txt",
                                "rights_note": RIGHTS, "data": {"http": 404}}, idempotency_key="chk1")


class Compose(unittest.TestCase):
    def test_numbers_must_come_from_the_facts(self):
        self.assertTrue(compose.numbers_grounded("It rose 12 percent.", "a 12 percent change"))
        self.assertFalse(compose.numbers_grounded("It rose 99 percent.", "a 12 percent change"))


class Prose(unittest.TestCase):
    def test_evidence_keys_are_stripped_from_idea_prose(self):
        from digest import choose
        idea = {"pillar": "build", "hook": "We read our robots file", "title": "t", "angle": "a", "needs_footage": "screen",
                "why_now": "The guide (T2b) is one of 8 sources.", "evidence": ["T2b"]}
        ok, bad = choose.vet_ideas([idea], {"T2b": {}}, [])
        self.assertEqual(ok[0]["why_now"], "The guide is one of 8 sources.")

    def test_rising_prefers_on_niche_terms_and_drops_off_niche_when_enough_remain(self):
        from digest import choose
        rows = [{"id": f"r{i}", "kind": "rising", "term": f"term {i}", "pillar": None, "created_at": "2026-11-19", "source_url": "https://x.com",
                 "rights_note": "r", "data": {"ratio": 10 - i, "recent_7d": 5, "prior_weekly_avg": 1}} for i in range(7)]
        rel = {"r0": "off", "r1": "off", "r2": "core", "r3": "adjacent", "r4": "core", "r5": "adjacent", "r6": "core"}
        got = choose.pick_rising(rows, 5, rel)
        self.assertEqual({g["term"] for g in got}, {"term 2", "term 3", "term 4", "term 5", "term 6"})   # chosen by fit
        self.assertEqual([g["ratio"] for g in got], sorted((g["ratio"] for g in got), reverse=True))        # listed by rise
        few = choose.pick_rising(rows[:3], 5, {"r0": "off", "r1": "core", "r2": "core"})
        self.assertEqual(len(few), 3)                       # off-niche kept only because there are too few otherwise


class EndToEnd(unittest.TestCase):
    def run_build(self, d: Path, **kw):
        store = Store(d / "root")
        seed(store)
        cfg = build.BuildConfig(out_dir=d / "out", now=NOW, rehearsal=True, from_rehearsal=False, jev_runner=jev_stub,
                                claude_runner=claude_stub, fonts_dir=d / "nofonts", **kw)
        return store, cfg, build.build(cfg, store=store, log=lambda m: None)

    def test_counts_files_and_idea_rows(self):
        with tempfile.TemporaryDirectory() as t:
            store, cfg, doc = self.run_build(Path(t))
            self.assertEqual(doc["counts"], {"outliers": 5, "signals": 5, "rising": 5, "aeo": 3, "ideas": 10})
            self.assertTrue(all(doc["meets"].values()))
            self.assertEqual([i["rank"] for i in doc["ideas"]], list(range(1, 11)))
            self.assertNotIn("This changes everything now", [i["hook"] for i in doc["ideas"]])        # voice gate
            self.assertFalse(any(a["key"] == "A9" for a in doc["aeo"]))                              # ghost key ignored
            rows = store.read("ideas", rehearsal=True)
            self.assertEqual(len(rows), 10)
            self.assertTrue(all(r["status"] == "judged" and r["source_url"].startswith("https://") and r["rights_note"] for r in rows))
            self.assertTrue(all(r["judge_json"]["evidence"] for r in rows))
            self.assertEqual(store.count("ideas", rehearsal=False), 0)
            md = (cfg.out_dir / "digest.md").read_text()
            page = (cfg.out_dir / "digest.html").read_text()
            for s in ("## 1. Five outliers", "## 2. Five signals", "## 3. Five rising keywords", "## 4. Three AEO changes", "## 5. Ten ranked ideas"):
                self.assertIn(s, md)
            self.assertNotIn("!", md)
            self.assertTrue(page.startswith("<!doctype html>"))
            self.assertTrue((cfg.out_dir / "digest-manifest.json").exists())
            urls = {l["url"] for l in doc["links"]}
            self.assertTrue(urls and all(u.startswith("https://") for u in urls))
            hidden = {it["url"] for sg in doc["signals"] for it in sg["items"][2:]}   # the phone page shows two headlines per signal
            for u in urls - hidden:                           # every other link in the data appears in the markdown
                self.assertIn(u, md)
            for u in hidden:                                  # the full list stays on the web page
                self.assertIn(u, page.replace("&amp;", "&"))

    def test_rerun_adds_no_duplicate_ideas(self):
        with tempfile.TemporaryDirectory() as t:
            store, cfg, doc = self.run_build(Path(t))
            build.build(cfg, store=store, log=lambda m: None)
            self.assertEqual(len(store.read("ideas", rehearsal=True)), 10)

    def test_skip_models_still_writes_the_layout(self):
        with tempfile.TemporaryDirectory() as t:
            d = Path(t)
            store = Store(d / "root")
            seed(store)
            cfg = build.BuildConfig(out_dir=d / "out", now=NOW, rehearsal=True, skip_models=True, fonts_dir=d / "nofonts")
            doc = build.build(cfg, store=store, log=lambda m: None)
            self.assertEqual(doc["counts"]["outliers"], 5)
            self.assertEqual(doc["counts"]["ideas"], 0)
            self.assertFalse(doc["meets"]["ideas"])


class Render(unittest.TestCase):
    def doc(self):
        return {"week_of": "2026-11-16", "lines": {k: "Line." for k in ("intro", "outliers", "signals", "keywords", "aeo", "ideas")},
                "counts": {"outliers": 1, "signals": 0, "rising": 0, "aeo": 0, "ideas": 0}, "counts_line": "x", "outliers": [{
                    "key": "o", "creator": "Evil <b>Co</b>", "hook": '<script>alert(1)</script> "hook"', "hook_type": "number", "opener": None,
                    "why": "w", "score": 12.34, "views": 1234, "baseline": 100, "provisional": True, "format": "video",
                    "url": "javascript:alert(1)"}],
                "signals": [], "rising": [], "questions": [], "aeo": [], "site_facts": [], "ideas": [], "watchlist_note": ""}

    def test_html_escapes_and_drops_unsafe_links(self):
        page = render.to_html(self.doc(), None)
        self.assertNotIn("<script>alert", page)
        self.assertNotIn('href="javascript:', page)
        self.assertIn("&lt;script&gt;", page)
        self.assertIn("provisional pool", page)


class Slack(unittest.TestCase):
    def test_post_once_and_record_receipt(self):
        with tempfile.TemporaryDirectory() as t:
            out = Path(t)
            (out / "digest.md").write_text("x")
            d = {"week_of": "2026-11-16", "counts": {"outliers": 5, "signals": 5, "rising": 5, "aeo": 3, "ideas": 10},
                 "outliers": [{"creator": "A", "hook": "H", "score": 9.9}],
                 "ideas": [{"hook": "We tried it", "pillar": "build", "needs_footage": "the screen"}], "watchlist_note": "waiting"}
            sent = []

            def fake(text):
                sent.append(text)
                return 0, "posted ts=1763554031.123456"
            r = slack.post(d, out, runner=fake, now=NOW)
            self.assertTrue(r["ok"])
            self.assertEqual(r["ts"], "1763554031.123456")
            self.assertIn(f"{out}/digest.html", sent[0])
            r2 = slack.post(d, out, runner=fake, now=NOW)
            self.assertEqual(len(sent), 1)
            self.assertIn("skipped", r2)
            slack.post(d, out, runner=fake, repost=True, now=NOW)
            self.assertEqual(len(sent), 2)

    def test_failure_is_recorded_not_hidden(self):
        with tempfile.TemporaryDirectory() as t:
            out = Path(t)
            (out / "digest.md").write_text("x")
            d = {"week_of": "w", "counts": {"outliers": 0, "signals": 0, "rising": 0, "aeo": 0, "ideas": 0}, "outliers": [], "ideas": [],
                 "watchlist_note": ""}
            r = slack.post(d, out, runner=lambda text: (1, "zs-slack error: channel_not_found"), now=NOW)
            self.assertFalse(r["ok"])
            self.assertIsNone(r["ts"])
            self.assertTrue((out / "slack-receipt.json").exists())


if __name__ == "__main__":
    unittest.main()


class SignalReads(unittest.TestCase):
    """Each signal gets one checked sentence on what it tells the team; a sentence with an invented number is left out (fixloop2, script-digest)."""

    def sigs(self):
        return [{"topic": "agent tooling", "independent": 3, "items": [{"title": "Sandboxes for coding agents", "origin": "a.com", "url": "https://a.com/x"}]},
                {"topic": "ai search", "independent": 8, "items": [{"title": "Robots.txt guide", "origin": "b.com", "url": "https://b.com/x"}]}]

    def runner(self, argv, prompt, env, timeout):
        return 0, json.dumps({"reads": [{"key": "S1", "read": "Three outlets cover sandboxes for coding agents, so we could film ours."},
                                        {"key": "S2", "read": "Eight sources and 99 percent of sites changed, so we check our robots.txt."}]}), ""

    def test_reads_kept_only_when_numbers_are_grounded(self):
        sigs, left_out = compose.signal_reads(self.sigs(), handle=None, runner=self.runner)
        self.assertIn("read", sigs[0])
        self.assertNotIn("read", sigs[1])
        self.assertEqual(left_out, 1)

    def test_read_is_rendered_under_its_signal(self):
        sigs, _ = compose.signal_reads(self.sigs(), handle=None, runner=self.runner)
        self.assertTrue(sigs[0]["read"].startswith("Three outlets"))


class ValidatedAeoOnly(unittest.TestCase):
    """A reported AEO change is counted only when the model check passed; other headlines never fill the list (review B4)."""

    def one_pick(self, argv, prompt, env, timeout):
        if "that report a real CHANGE" in prompt:
            return 0, json.dumps({"picks": [{"key": "A1", "changed": "Google now shows citations in AI Mode.",
                                             "for_us": "We have no llms.txt.", "site_check": "file:/llms.txt"}]}), ""
        return claude_stub(argv, prompt, env, timeout)

    def test_pick_aeo_returns_only_what_passed(self):
        cands = [{"key": f"s{i}", "title": f"Headline {i}", "url": f"https://n{i}.com/x", "origin": f"n{i}.com", "seen_at": "2026-11-18T00:00:00Z",
                  "rights": "r"} for i in range(4)]
        picks = compose.pick_aeo(cands, [], handle=None, runner=self.one_pick, n=3)
        self.assertEqual([p["key"] for p in picks], ["A1"])
        self.assertTrue(all(p["validated"] for p in picks))

    def test_model_failure_gives_an_empty_list_not_filler(self):
        cands = [{"key": "s0", "title": "Headline", "url": "https://n.com/x", "origin": "n.com", "seen_at": "2026-11-18T00:00:00Z", "rights": "r"}]
        self.assertEqual(compose.pick_aeo(cands, [], handle=None, runner=lambda a, p, e, t: (1, "", "boom"), n=3), [])

    def test_build_reports_the_shortfall(self):
        with tempfile.TemporaryDirectory() as t:
            d = Path(t)
            store = Store(d / "root")
            seed(store)
            cfg = build.BuildConfig(out_dir=d / "out", now=NOW, rehearsal=True, jev_runner=jev_stub, claude_runner=self.one_pick,
                                    fonts_dir=d / "nofonts")
            doc = build.build(cfg, store=store, log=lambda m: None)
            self.assertEqual(doc["counts"]["aeo"], 1)
            self.assertFalse(doc["meets"]["aeo"])
            self.assertTrue(any("AEO shortfall" in n for n in doc["notes"]))
            md = (cfg.out_dir / "digest.md").read_text()
            self.assertIn("## 4. One AEO change", md)
            self.assertIn("Nothing was added to reach three", md)
            self.assertIn("One confirmed change in how AI search", (cfg.out_dir / "digest.html").read_text())

    def test_skip_models_gives_no_aeo_filler(self):
        with tempfile.TemporaryDirectory() as t:
            d = Path(t)
            store = Store(d / "root")
            seed(store)
            cfg = build.BuildConfig(out_dir=d / "out", now=NOW, rehearsal=True, skip_models=True, fonts_dir=d / "nofonts")
            self.assertEqual(build.build(cfg, store=store, log=lambda m: None)["counts"]["aeo"], 0)


class SnapshotsAndBaselines(unittest.TestCase):
    def test_one_row_per_post_newest_snapshot(self):
        from digest import choose
        mk = lambda i, day, score: {"id": i, "post_url": "https://y/1", "scanned_at": f"2026-11-{day}T00:00:00Z", "created_at": f"2026-11-{day}T00:00:00Z",
                                    "posted_at": "2026-11-10T00:00:00Z", "outlier_score": score}
        got = choose.latest_snapshots([mk("a", 17, 5.0), mk("b", 19, 6.0), mk("c", 18, 7.0)], NOW)
        self.assertEqual([o["id"] for o in got], ["b"])

    def test_posts_outside_the_reporting_window_are_dropped(self):
        from digest import choose
        old = {"id": "o", "post_url": "https://y/2", "scanned_at": "2026-11-19T00:00:00Z", "created_at": "2026-11-19T00:00:00Z",
               "posted_at": "2026-08-01T00:00:00Z", "outlier_score": 9.0}
        self.assertEqual(choose.latest_snapshots([old], NOW, 45), [])

    def test_daily_snapshots_do_not_crowd_the_digest(self):
        with tempfile.TemporaryDirectory() as t:
            d = Path(t)
            store = Store(d / "root")
            seed(store)
            for day in (15, 16, 17, 18):                       # four more daily snapshots of the biggest post
                o = [r for r in store.read("outliers") if r["post_url"].endswith("=1")][0]
                row = {k: v for k, v in o.items() if k not in ("id", "created_at", "idempotency_key")}
                store.append("outliers", {**row, "scanned_at": f"2026-11-{day}T00:00:00Z"}, idempotency_key=f"snap{day}")
            cfg = build.BuildConfig(out_dir=d / "out", now=NOW, rehearsal=True, jev_runner=jev_stub, claude_runner=claude_stub, fonts_dir=d / "nofonts")
            doc = build.build(cfg, store=store, log=lambda m: None)
            self.assertEqual(len({o["url"] for o in doc["outliers"]}), 5)
            self.assertEqual(doc["stats"]["outlier_snapshots"], 11)
            self.assertEqual(doc["stats"]["outlier_posts"], 7)

    def test_rise_line_shows_measured_counts(self):
        text = render._rise_text({"recent": 24, "prior": 14, "avg": 4.7, "ratio": 4.38})
        self.assertIn("24 Hacker News stories this week against 14 in the 3 weeks before (a weekly average of 4.7)", text)
        self.assertIn("Rise score 4.38x", text)
        self.assertEqual(compose._rise({"recent": 24, "prior": 14, "avg": 4.7, "ratio": 4.38}),
                         "24 Hacker News stories this week against 14 in the 3 weeks before, a weekly average of 4.7 (rise score 4.38x)")

    def test_opener_label_names_its_source(self):
        doc = ValidatedAeoOnly  # layout only; the label comes from opener_kind
        base = Render().doc()
        base["outliers"][0].update({"url": "https://y/1", "opener": "It is time", "opener_kind": "description-line"})
        self.assertIn("From the description", render.to_html(base, None))
        base["outliers"][0]["opener_kind"] = "spoken-opener"
        self.assertIn("Spoken opener", render.to_html(base, None))


class IdeaCache(unittest.TestCase):
    def test_cache_for_another_selection_is_not_reused_and_bad_gates_are_dropped(self):
        with tempfile.TemporaryDirectory() as t:
            d = Path(t)
            store = Store(d / "root")
            seed(store)
            cfg = build.BuildConfig(out_dir=d / "out", now=NOW, rehearsal=True, jev_runner=jev_stub, claude_runner=claude_stub, fonts_dir=d / "nofonts")
            build.build(cfg, store=store, log=lambda m: None)
            cache = cfg.out_dir / "ideas.json"
            doc = json.loads(cache.read_text())
            self.assertIn("binding", doc)
            # 1: tamper with one idea's gates: it must be held out on reuse
            doc["ideas"][0]["gates"]["hype"] = {}
            cache.write_text(json.dumps(doc))
            cfg2 = build.BuildConfig(out_dir=cfg.out_dir, now=NOW, rehearsal=True, reuse_ideas=True, jev_runner=jev_stub,
                                     claude_runner=claude_stub, fonts_dir=d / "nofonts")
            d2 = build.build(cfg2, store=store, log=lambda m: None)
            self.assertEqual(len(d2["ideas"]), 9)
            man = json.loads((cfg.out_dir / "digest-manifest.json").read_text())
            self.assertGreaterEqual(man["extra"]["idea_rejects"] if "extra" in man else man["idea_rejects"], 1)
            # 2: a cache made for another week is ignored and ideas are regenerated
            doc["binding"]["week"] = "2026-01-05"
            cache.write_text(json.dumps(doc))
            d3 = build.build(cfg2, store=store, log=lambda m: None)
            self.assertEqual(len(d3["ideas"]), 10)
            self.assertTrue(any("not reused" in n for n in d3["notes"]))

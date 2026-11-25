"""One negative test per gate of the product pipeline (the Sol review of P08): each gate must fail on the input it exists to refuse.
No network, no model, no spend. Slack is a fake reader. The ffmpeg tests use a synthetic clip and skip when ffmpeg is absent."""
from __future__ import annotations

import copy
import json
import os
import shutil
import subprocess
import tempfile
import time
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest import mock

from _lib.paths import engine_root
from gate import identity
from product import build, capture, checks, claims, fidelity, jevcheck, plan, procs, qc, revise, tick

REAL = engine_root()
OUT = REAL / plan.OUT_REL
HAVE_FFMPEG = shutil.which("ffmpeg") is not None and shutil.which("ffprobe") is not None
HAVE_SHIPPED = (OUT / "scenes.json").is_file() and (OUT / "manifest.json").is_file()
DEVIN = "U0BUD0MBFBN"


def by_id(rows):
    return {r["id"]: r for r in rows}


def shipped_doc() -> dict:
    return json.loads((OUT / "scenes.json").read_text())


def alive(pid: int) -> bool:
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    return True


class Procs(unittest.TestCase):
    """BLOCK 5 and WARN 7: HG4 environment and process-group kill."""

    def test_billed_keys_never_reach_a_child(self):
        with mock.patch.dict(os.environ, {"ANTHROPIC_API_KEY": "sk-test-not-real", "OPENAI_API_KEY": "sk-test-not-real", "MY_SECRET_TOKEN": "x"}):
            p = procs.run(["sh", "-c", 'echo "[${ANTHROPIC_API_KEY-unset}][${OPENAI_API_KEY-unset}][${MY_SECRET_TOKEN-unset}]"'], timeout=20)
        self.assertEqual(p.stdout.strip(), "[unset][unset][unset]")

    def test_a_timeout_kills_the_descendants_too(self):
        with tempfile.TemporaryDirectory() as t:
            pidfile = Path(t) / "grandchild.pid"
            with self.assertRaises(subprocess.TimeoutExpired):
                procs.run(["sh", "-c", f"sleep 300 & echo $! > {pidfile}; wait"], timeout=1)
            pid = int(pidfile.read_text().strip())
            for _ in range(40):
                if not alive(pid):
                    break
                time.sleep(0.1)
            self.assertFalse(alive(pid), "the grandchild survived the timeout")

    def test_env_argument_is_refused(self):
        with self.assertRaises(TypeError):
            procs.run(["true"], env={"A": "b"})

    def test_hg7_ocr_and_ffmpeg_go_through_procs(self):
        src = (Path(checks.__file__)).read_text()
        self.assertNotIn("subprocess.run(", src, "checks.py must start processes through procs only")


class CaptureDestination(unittest.TestCase):
    """BLOCK 6: capture refuses a destination that is not a demo, before any click."""

    def test_live_origin_is_refused(self):
        with mock.patch.object(capture, "demo_origins", return_value=[]):
            for url in ("https://app.example.com", "http://10.0.0.5:3000", "ftp://127.0.0.1", "not a url"):
                with self.assertRaises(capture.CaptureError, msg=url):
                    capture.check_destination(url)

    def test_loopback_and_listed_demo_origin_are_allowed(self):
        with mock.patch.object(capture, "demo_origins", return_value=["https://demo.example.com"]):
            self.assertEqual(capture.check_destination("http://127.0.0.1:3231/inbox"), "http://127.0.0.1:3231")
            self.assertEqual(capture.check_destination("https://demo.example.com/x"), "https://demo.example.com")
            with self.assertRaises(capture.CaptureError):
                capture.check_destination("https://demo.example.com.evil.test")

    def test_the_shipped_origin_list_is_empty(self):
        self.assertEqual(json.loads(capture.DEMO_ORIGINS_FILE.read_text())["approved"], [])

    def test_page_without_the_invented_tenant_is_refused_and_nothing_is_clicked(self):
        with mock.patch.object(capture, "fetch", return_value=(200, b"<html>Acme Real Customer Inbox</html>")), \
                mock.patch.object(capture, "ab", side_effect=AssertionError("clicked")):
            with self.assertRaises(capture.CaptureError) as cm:
                capture.run(out_dir=Path(tempfile.mkdtemp()), url="http://127.0.0.1:9", hyperframes=False)
            self.assertIn("invented tenant", str(cm.exception))

    def test_redirect_or_error_status_is_refused(self):
        with mock.patch.object(capture, "fetch", return_value=(302, b"")):
            with self.assertRaises(capture.CaptureError):
                capture.preflight("http://127.0.0.1:9")

    def test_demo_page_passes_and_records_the_served_build(self):
        html = f'<html>{capture.TENANT_MARKER} <script src="/_next/static/abc123XYZ789/_buildManifest.js"></script></html>'.encode()
        with mock.patch.object(capture, "fetch", return_value=(200, html)):
            pre = capture.preflight("http://127.0.0.1:9")
        self.assertEqual(pre["served_build_id"], "abc123XYZ789")
        self.assertEqual(len(pre["served_html_sha256"]), 64)


class MirrorTraversal(unittest.TestCase):
    """BLOCK 7: a mirrored path can never leave the mirror folder."""

    def test_safe_target_rejects_every_escape(self):
        with tempfile.TemporaryDirectory() as t:
            dest = Path(t) / "mirror"
            dest.mkdir()
            for bad in ("/_next/../../outside", "/_next/static/../../../x", "/_next/%2e%2e/x", "/_next/a%2Fb", "/other/x", "/_next//x",
                        "/_next/a\\b", "/_next/./x", "_next/x", "/_next/a\x00b"):
                self.assertIsNone(capture.safe_target(dest, bad), bad)
            ok = capture.safe_target(dest, "/_next/static/chunks/a.js")
            self.assertIsNotNone(ok)
            ok.relative_to(dest.resolve())

    def test_mirror_page_never_writes_outside_and_records_the_rejected_reference(self):
        with tempfile.TemporaryDirectory() as t:
            base = Path(t)
            dest = base / "mirror"
            html = '<html><script src="/_next/../../outside.js"></script><script src="/_next/static/ok.js"></script></html>'

            def fake_fetch(url, timeout=30):
                return 200, (html.encode() if url.endswith("/inbox") else b"console.log(1)")
            with mock.patch.object(capture, "fetch", side_effect=fake_fetch):
                capture.mirror_page("http://127.0.0.1:9", "/inbox", dest)
            self.assertFalse((base / "outside.js").exists())
            self.assertFalse((base.parent / "outside.js").exists())
            self.assertTrue((dest / "_next/static/ok.js").is_file())
            self.assertIn("/_next/../../outside.js", json.loads((dest / "rejected-refs.json").read_text()))


class FidelityDenominator(unittest.TestCase):
    """BLOCK 8: a missing receipt fails its behaviours and stays in the denominator."""

    def test_removing_receipts_cannot_raise_the_score(self):
        full = fidelity.evaluate()
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            shutil.copytree(REAL / capture.CAPTURE_REL, root / capture.CAPTURE_REL, ignore=shutil.ignore_patterns("hyperframes*", "mirror"))
            rp = root / capture.CAPTURE_REL / "receipts.json"
            rec = json.loads(rp.read_text())
            dropped = [r["state"] for r in rec["receipts"]][:3]
            rec["receipts"] = [r for r in rec["receipts"] if r["state"] not in dropped]
            rp.write_text(json.dumps(rec))
            ev = fidelity.evaluate(root)
        self.assertEqual(ev["behaviours_total"], full["behaviours_total"])
        self.assertLess(ev["behaviours_ok"], full["behaviours_ok"])
        self.assertTrue(any(s.get("problem") for s in ev["states"]))

    def test_build_problems_name_each_gap(self):
        self.assertTrue(fidelity.build_problems({}))
        good = {"git_head": "a" * 40, "served_build_id": "x1", "next_build_id": "x1", "served_html_sha256": "b" * 64, "source_clean": True}
        self.assertEqual(fidelity.build_problems(good), [])
        self.assertTrue(fidelity.build_problems({**good, "served_build_id": "other"}))
        self.assertTrue(fidelity.build_problems({**good, "source_clean": False}))
        self.assertTrue(fidelity.build_problems({**good, "served_html_sha256": None}))

    def test_source_evidence_needs_a_recorded_revision(self):
        self.assertFalse(fidelity.source_has("app/page.tsx", "x", None))
        self.assertFalse(fidelity.source_has("app/page.tsx", "x", "not-a-sha"))


class Timelines(unittest.TestCase):
    """WARN 3 and WARN 5: strict timelines, derived change sets, hook caption geometry."""

    def sc(self, *rows):
        return [{"id": i, "start": s, "dur": d} for i, s, d in rows]

    def test_timeline_problems(self):
        self.assertEqual(checks.timeline_problems(self.sc(("a", 0.0, 1.0), ("b", 1.0, 2.0)), "v1"), [])
        self.assertTrue(checks.timeline_problems([], "v1"))
        self.assertTrue(checks.timeline_problems(self.sc(("a", 0.0, 1.0), ("b", 1.5, 1.0)), "v1"))        # gap
        self.assertTrue(checks.timeline_problems(self.sc(("a", 0.0, 1.015)), "v1"))                        # not whole frames
        self.assertTrue(checks.timeline_problems([{"id": "a"}], "v1"))                                      # no start or dur

    def test_identity_checks_fail_when_the_report_has_problems_or_misses_the_changed_scene(self):
        rep = {"scenes": [{"id": "a", "frames": 30, "frames_v1": 30, "frames_v2": 30, "identical": True, "differing_frames": 0}], "problems": ["v2 film has 10 video frames; its timeline covers 30"]}
        rows = by_id(checks.identity_checks("16x9", rep, ["b"]))
        self.assertFalse(rows["16x9.v2-timeline"]["pass"])
        self.assertFalse(rows["16x9.v2-identical"]["pass"])
        self.assertFalse(rows["16x9.v2-changed"]["pass"])

    @unittest.skipUnless(HAVE_FFMPEG, "ffmpeg not installed")
    def test_a_truncated_or_mismatched_timeline_is_a_problem_not_a_shorter_comparison(self):
        with tempfile.TemporaryDirectory() as t:
            clip = Path(t) / "a.mp4"
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=red:s=64x64:r=30:d=2", "-c:v", "libx264", "-pix_fmt", "yuv420p", str(clip)], check=True)
            two = self.sc(("x", 0.0, 1.0), ("y", 1.0, 1.0))
            one = self.sc(("x", 0.0, 1.0))
            rep = checks.identity_report(clip, clip, two, one)
            self.assertTrue(rep["problems"])
            self.assertEqual(rep["scenes"], [])
            rows = by_id(checks.identity_checks("16x9", rep, ["y"]))
            self.assertFalse(rows["16x9.v2-timeline"]["pass"])
            short = checks.identity_report(clip, clip, self.sc(("x", 0.0, 1.0)), self.sc(("x", 0.0, 1.0)))
            self.assertTrue(any("video frames" in p for p in short["problems"]))

    def plan_pair(self):
        d1 = {"formats": {"16x9": {"scenes": [{"id": "a", "headline": "h"}, {"id": "b", "headline": "h"}]}}}
        return d1, copy.deepcopy(d1)

    def test_changed_set_is_derived_from_the_plans(self):
        d1, d2 = self.plan_pair()
        self.assertEqual(revise.changed_between(d1, d2), {"16x9": []})
        d2["formats"]["16x9"]["scenes"][1]["headline"] = "new"
        self.assertEqual(revise.changed_between(d1, d2), {"16x9": ["b"]})

    def test_mismatched_scene_lists_are_refused(self):
        d1, d2 = self.plan_pair()
        d2["formats"]["16x9"]["scenes"].pop()
        with self.assertRaises(revise.ReviseError):
            revise.changed_between(d1, d2)
        d3, d4 = self.plan_pair()
        d4["formats"]["1x1"] = d4["formats"].pop("16x9")
        with self.assertRaises(revise.ReviseError):
            revise.changed_between(d3, d4)

    def tsv(self, *words):
        head = "level\tpage_num\tblock_num\tpar_num\tline_num\tword_num\tleft\ttop\twidth\theight\tconf\ttext"
        return "\n".join([head] + [f"5\t1\t1\t1\t1\t{i}\t{x}\t{y}\t{w}\t{h}\t{c}\t{txt}" for i, (x, y, w, h, c, txt) in enumerate(words, 1)])

    def test_caption_words_are_parsed_and_noise_is_dropped(self):
        got = checks.parse_tsv_words(self.tsv((100, 400, 200, 50, 90, "Drawn"), (320, 400, 90, 50, 20, "noise"), (10, 10, 20, 20, 95, "a")))
        self.assertEqual([w["text"] for w in got], ["Drawn"])

    def test_caption_in_a_forbidden_band_is_a_violation(self):
        rects = checks.forbidden_rects("9x16")
        inside = checks.parse_tsv_words(self.tsv((300, 600, 300, 50, 90, "Centered")))
        outside_top = checks.parse_tsv_words(self.tsv((300, 40, 300, 50, 90, "Cropped")))
        self.assertEqual(checks.box_violations(inside, rects), [])
        self.assertTrue(checks.box_violations(outside_top, rects))
        self.assertGreaterEqual(len(checks.hook_sample_times(0.0, 5.0)), 4)

    def test_the_safe_zone_check_looks_at_hook_scenes(self):
        src = (Path(checks.__file__)).read_text()
        body = src[src.index("def safe_zone_check"):src.index("# ---- v2 frame identity")]
        self.assertIn("hook_geometry", body)
        self.assertNotIn('== "hook":\n            continue', body)


class ClaimsGate(unittest.TestCase):
    """BLOCK 1 and 2: the claims table is validated row by row, never by a text fragment."""

    @classmethod
    def setUpClass(cls):
        cls.doc = shipped_doc()
        cls.ev = fidelity.evaluate(REAL, docs=[cls.doc])
        cls.films = {"16x9": "a" * 64, "9x16": "b" * 64, "1x1": "c" * 64}
        with tempfile.TemporaryDirectory() as t:
            p = Path(t) / "claims.md"
            claims.write_md(p, cls.doc, cls.ev, [], 10, version="v1", films=cls.films)
            cls.text = p.read_text()

    def test_the_real_table_validates(self):
        self.assertEqual(claims.validate_md(self.text, self.doc, self.ev), [])

    def test_a_fragment_is_not_a_table(self):
        self.assertTrue(claims.validate_md("evidence ok\n- [x] reviewed\n", self.doc, self.ev))
        self.assertTrue(claims.validate_md(self.text[:len(self.text) // 2], self.doc, self.ev))

    def test_a_ticked_box_changes_nothing(self):
        ticked = self.text.replace("- [ ] Reviewed", "- [x] Reviewed")
        self.assertEqual(tick.body(ticked), tick.body(self.text))

    def test_a_changed_line_is_caught(self):
        self.assertIn("Saved as a draft first.", self.text)
        bad = self.text.replace("Saved as a draft first.", "You will double your bookings in a week.")
        self.assertTrue(claims.validate_md(bad, self.doc, self.ev))

    def test_an_unknown_claim_id_cannot_build(self):
        d = copy.deepcopy(self.doc)
        d["formats"]["16x9"]["scenes"][1]["claims"] = ["C99"]
        self.assertTrue(any("C99" in e for e in claims.validate_plan(d)))
        self.assertTrue(any("C99" in e or "differs" in e for e in claims.validate_md(self.text, d, self.ev)))

    def test_a_scene_with_no_claim_cannot_build(self):
        d = copy.deepcopy(self.doc)
        d["formats"]["16x9"]["scenes"][0]["claims"] = []
        self.assertTrue(claims.validate_plan(d))
        d2 = copy.deepcopy(self.doc)
        d2["formats"]["16x9"]["scenes"][0]["headline"] = "a | b"
        self.assertTrue(claims.validate_plan(d2))

    def test_failing_evidence_fails_the_row_even_when_the_file_says_yes(self):
        ev = copy.deepcopy(self.ev)
        for st in ev["states"]:
            for b in st.get("behaviours", []):
                b["ok"] = False
        self.assertTrue(claims.validate_md(self.text, self.doc, ev))

    def test_every_format_lists_its_own_lines(self):
        want = {(r["aspect"], r["scene"]) for r in claims.lines_of(self.doc)}
        for aspect, fmt in self.doc["formats"].items():
            for s in fmt["scenes"]:
                self.assertIn((aspect, s["id"]), want)


class TickGate(unittest.TestCase):
    """BLOCK 1: the human tick is a person's reply in the allowlisted Slack thread, bound to the film bytes and the claims."""

    TS = "1795000000.000100"

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = Path(self.tmp.name)
        for n, name in build.OUT_NAMES.items():
            (self.d / name).write_bytes(f"film {n}".encode())
        (self.d / "claims.md").write_text("# Claims\n\n| C01 | claim |\n\n" + tick.TICK_MARK + "\n\nOpen.\n- [ ] Reviewed\n")
        self.people = identity.load()
        self.req = tick.post_request(self.d, "v1", poster=lambda card: (True, self.TS))
        self.digest = self.req["digest"]
        self.now = datetime.fromtimestamp(float(self.TS) + 3600, timezone.utc)
        self.reply_ts = "1795000100.000200"

    def tearDown(self):
        self.tmp.cleanup()

    def reader(self, *replies):
        msgs = [{"ts": self.TS, "bot_id": "B1", "text": "card"}] + list(replies)
        return lambda channel, ts: msgs

    def human(self, text=None, user=DEVIN, **extra):
        return {"ts": self.reply_ts, "user": user, "text": text or f"approve {self.digest}", **extra}

    def apply(self, *replies, version="v1", now=None):
        return tick.apply(self.d, version, reader=self.reader(*replies), people=self.people, now=now or self.now)

    def test_a_posting_failure_is_an_error(self):
        with self.assertRaises(RuntimeError):
            tick.post_request(self.d, "v1", poster=lambda card: (False, None))

    def test_nothing_in_the_thread_records_nothing(self):
        ok, why = self.apply()
        self.assertFalse(ok)
        self.assertFalse((self.d / tick.TICK_NAME).exists())

    def test_a_person_in_people_json_approves_and_the_tick_verifies(self):
        ok, why = self.apply(self.human())
        self.assertTrue(ok, why)
        ok2, why2 = tick.verify(self.d, "v1", reader=self.reader(self.human()), people=self.people, now=self.now)
        self.assertTrue(ok2, why2)

    def test_replies_that_must_not_count(self):
        cases = {
            "unknown user": self.human(user="U0UNKNOWN99"),
            "a bot": self.human(bot_id="B2"),
            "an app": self.human(app_id="A1"),
            "wrong digest": self.human(text="approve 000000000000"),
            "edited": self.human(edited={"user": DEVIN, "ts": "1"}),
            "other subtype": self.human(subtype="channel_join"),
            "free text": self.human(text="looks good to me"),
        }
        for label, msg in cases.items():
            ok, _ = self.apply(msg)
            self.assertFalse(ok, label)
            self.assertFalse((self.d / tick.TICK_NAME).exists(), label)

    def test_a_later_reject_or_revoke_cancels_the_approval(self):
        later = dict(self.human(text=f"revoke {self.digest}"), ts="1795000200.000300")
        ok, _ = self.apply(self.human(), later)
        self.assertFalse(ok)

    def test_an_old_approval_is_refused_at_apply(self):
        ok, why = self.apply(self.human(), now=datetime.fromtimestamp(float(self.reply_ts), timezone.utc) + timedelta(hours=200))
        self.assertFalse(ok)
        self.assertIn("hours old", why)

    def test_changing_a_film_byte_voids_the_approval(self):
        self.assertTrue(self.apply(self.human())[0])
        (self.d / build.OUT_NAMES["1x1"]).write_bytes(b"film 1x1 revised")
        ok, why = tick.verify(self.d, "v1", reader=self.reader(self.human()), people=self.people, now=self.now)
        self.assertFalse(ok)
        self.assertIn("now", why)

    def test_changing_a_claim_line_voids_the_approval(self):
        self.assertTrue(self.apply(self.human())[0])
        (self.d / "claims.md").write_text((self.d / "claims.md").read_text().replace("| claim |", "| claim, reworded |"))
        self.assertFalse(tick.verify(self.d, "v1", reader=self.reader(self.human()), people=self.people, now=self.now)[0])

    def test_a_v1_tick_is_not_a_v2_tick(self):
        self.assertTrue(self.apply(self.human())[0])
        ok, why = tick.verify(self.d, "v2", reader=self.reader(self.human()), people=self.people, now=self.now)
        self.assertFalse(ok)
        self.assertIn("v1", why)

    def test_a_forged_tick_file_fails_without_the_reply(self):
        self.assertTrue(self.apply(self.human())[0])
        ok, _ = tick.verify(self.d, "v1", reader=self.reader(), people=self.people, now=self.now)       # the reply is gone from the thread
        self.assertFalse(ok)
        forged = {"schema": "product-tick-1", "version": "v1", "digest": self.digest, "request": {"channel": self.req["channel"], "ts": self.TS, "digest": self.digest},
                  "approval": {"person": "devin", "ts": self.reply_ts, "user": DEVIN}}
        (self.d / tick.TICK_NAME).write_text(json.dumps(forged))
        self.assertFalse(tick.verify(self.d, "v1", reader=self.reader(self.human(user="U0UNKNOWN99")), people=self.people, now=self.now)[0])

    def test_a_ticked_box_in_claims_md_is_never_read(self):
        (self.d / "claims.md").write_text((self.d / "claims.md").read_text().replace("- [ ]", "- [x]"))
        self.assertFalse(tick.verify(self.d, "v1", reader=self.reader(), people=self.people, now=self.now)[0])

    def test_an_unreadable_thread_fails_closed(self):
        def boom(channel, ts):
            raise RuntimeError("slack down")
        self.assertFalse(tick.apply(self.d, "v1", reader=boom, people=self.people, now=self.now)[0])


class JevEvidence(unittest.TestCase):
    """BLOCK 3: Jev evidence is rebuilt from the shipped files and the run log; a claim of `passed` proves nothing."""

    @classmethod
    def setUpClass(cls):
        cls.ev = json.loads((OUT / "jev.json").read_text()) if (OUT / "jev.json").is_file() else None

    def test_a_missing_or_wrong_schema_fails(self):
        self.assertTrue(jevcheck.validate({}))
        self.assertTrue(jevcheck.validate({"schema": "product-jev-1", "passed": True}))
        self.assertTrue(jevcheck.validate(None))

    @unittest.skipUnless(HAVE_SHIPPED, "no shipped outputs")
    def test_zero_pairs_with_passed_true_fails(self):
        forged = {"schema": jevcheck.SCHEMA, "passed": True, "total": 0, "consistent": 0, "versions": {}}
        probs = jevcheck.validate(forged, work=Path(tempfile.mkdtemp()))
        self.assertTrue(probs)
        self.assertTrue(any("no Jev pair" in p or "covers versions" in p for p in probs))

    @unittest.skipUnless(HAVE_SHIPPED and (OUT / "jev.json").is_file(), "no shipped jev.json")
    def test_dropping_the_pairs_of_a_version_fails(self):
        ev = copy.deepcopy(self.ev)
        for v in ev["versions"].values():
            v["pairs"] = []
        probs = jevcheck.validate(ev, work=Path(tempfile.mkdtemp()))
        self.assertGreaterEqual(len([p for p in probs if "no Jev pair" in p]), 6)

    @unittest.skipUnless(HAVE_SHIPPED and (OUT / "jev.json").is_file(), "no shipped jev.json")
    def test_a_film_changed_after_judging_fails(self):
        ev = copy.deepcopy(self.ev)
        ev["versions"]["v1"]["films"]["16x9"] = "0" * 64
        ev["versions"]["v1"]["pairs"] = []
        self.assertTrue(any("changed since Jev judged" in p for p in jevcheck.validate(ev, work=Path(tempfile.mkdtemp()))))

    @unittest.skipUnless(HAVE_SHIPPED and (OUT / "jev.json").is_file(), "no shipped jev.json")
    def test_other_receipts_fail(self):
        ev = copy.deepcopy(self.ev)
        ev["receipts_sha256"] = "0" * 64
        ev["versions"] = {}
        self.assertTrue(any("other capture receipts" in p for p in jevcheck.validate(ev, work=Path(tempfile.mkdtemp()))))

    def test_only_successful_product_jev_calls_in_the_log_count(self):
        def row(sha, **kw):
            base = {"event": "model_call", "status": "ok", "hosts": ["jev-mcp"], "pipeline": "product", "data": {"prompt_sha256": sha}}
            return json.dumps({**base, **kw})
        with tempfile.TemporaryDirectory() as t:
            p = Path(t) / "runs.jsonl"
            p.write_text("\n".join([row("good"), row("failed", status="error"), row("wronghost", hosts=["x"]), row("otherpipe", pipeline="stills"),
                                    row("wrongevent", event="other"), "not json {\"prompt_sha256\": jev-mcp"]) + "\n")
            self.assertEqual(jevcheck.logged_prompt_hashes(p), {"good"})
            self.assertEqual(jevcheck.logged_prompt_hashes(Path(t) / "missing.jsonl"), set())

    def test_the_prompt_hash_binds_the_image_and_the_options(self):
        labels = {"A": "one", "B": "two"}
        a = jevcheck.prompt_sha(jevcheck.ref_of("film", "1" * 64), labels)
        self.assertNotEqual(a, jevcheck.prompt_sha(jevcheck.ref_of("film", "2" * 64), labels))
        self.assertNotEqual(a, jevcheck.prompt_sha(jevcheck.ref_of("capture", "1" * 64), labels))
        self.assertNotEqual(a, jevcheck.prompt_sha(jevcheck.ref_of("film", "1" * 64), {"A": "one", "B": "changed"}))


@unittest.skipUnless(HAVE_SHIPPED, "no shipped outputs")
class MediaDeclarations(unittest.TestCase):
    """WARN 6: E4 compares what the manifest, rights and human list declare with the media the plan renders."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.v = Path(self.tmp.name)
        for n in ("manifest.json", "rights.json", "HUMAN-needed.json"):
            shutil.copy(OUT / n, self.v / n)
        self.doc = shipped_doc()

    def tearDown(self):
        self.tmp.cleanup()

    def rows(self, doc=None):
        return by_id(qc.media_checks("v1", self.v, doc or self.doc, REAL))

    def test_the_shipped_records_agree_with_the_media(self):
        r = self.rows()
        self.assertTrue(r["broll.job"]["pass"], r["broll.job"])
        self.assertTrue(r["build.fresh"]["pass"], r["build.fresh"])

    def test_a_footage_swap_with_the_old_declarations_fails(self):
        doc = copy.deepcopy(self.doc)
        clip = self.v / "assets" / "clip.mp4"
        clip.parent.mkdir()
        clip.write_bytes(b"footage bytes")
        for aspect, fmt in doc["formats"].items():
            for s in fmt["scenes"]:
                if s["kind"] == "hook":
                    s["footage"] = {"files": {a: "assets/clip.mp4" for a in doc["formats"]}}
        with mock.patch.object(plan, "hook_media", lambda spec, aspect: clip):
            r = by_id(qc.media_checks("v1", self.v, doc, self.v))
        self.assertFalse(r["broll.job"]["pass"])

    def test_a_manifest_that_names_other_media_fails(self):
        m = json.loads((self.v / "manifest.json").read_text())
        m["hook_media"][0]["sha256"] = "0" * 64
        (self.v / "manifest.json").write_text(json.dumps(m))
        self.assertFalse(self.rows()["broll.job"]["pass"])

    def test_rights_that_lose_the_job_fail(self):
        r = json.loads((self.v / "rights.json").read_text())
        r["job_ids"] = []
        (self.v / "rights.json").write_text(json.dumps(r))
        self.assertFalse(self.rows()["broll.job"]["pass"])

    def test_a_stale_scene_hash_fails(self):
        doc = copy.deepcopy(self.doc)
        doc["formats"]["16x9"]["timeline"][0]["hash"] = "0" * 64
        self.assertFalse(self.rows(doc)["build.fresh"]["pass"])

    def test_footage_adds_a_consent_item_and_its_own_manifest_inputs(self):
        foot = {"kind": "phone", "source_name": "clip.mp4", "source_sha256": "a" * 64}
        ids = {i["id"]: i for i in build.human_items("phone", foot)}
        self.assertIn("Consent", ids["H2"]["what"])
        stand_in = {i["id"]: i for i in build.human_items("internal_rehearsal", None)}
        self.assertNotIn("Consent", stand_in["H2"]["what"])


class CacheKeys(unittest.TestCase):
    """WARN 2: a font, template or renderer change, or a different length, can never be a cache hit."""

    def make_root(self, base: Path, font: bytes, template: bytes) -> Path:
        (base / plan.FONTS_REL).mkdir(parents=True)
        (base / plan.FONTS_REL / "a.woff2").write_bytes(font)
        (base / plan.TEMPLATE_REL).parent.mkdir(parents=True, exist_ok=True)
        (base / plan.TEMPLATE_REL).write_bytes(template)
        return base

    def test_render_deps_follow_font_template_and_renderer_bytes(self):
        with tempfile.TemporaryDirectory() as t:
            a = self.make_root(Path(t) / "a", b"font-1", b"tpl-1")
            b = self.make_root(Path(t) / "b", b"font-2", b"tpl-1")
            c = self.make_root(Path(t) / "c", b"font-1", b"tpl-2")
            d = self.make_root(Path(t) / "d", b"font-1", b"tpl-1")
            ha = plan.render_deps_hash(a)
            self.assertEqual(ha, plan.render_deps_hash(d))
            self.assertNotEqual(ha, plan.render_deps_hash(b))
            self.assertNotEqual(ha, plan.render_deps_hash(c))
            with mock.patch.object(plan, "HF", "hyperframes@9.9.9"):
                self.assertNotEqual(ha, plan.render_deps_hash(a))

    def test_scene_hash_includes_the_render_dependencies(self):
        spec = plan.default_scenes()["formats"]["16x9"]["scenes"][1]
        with mock.patch.object(plan, "render_deps_hash", return_value="x" * 64):
            h1 = plan.scene_hash(spec, "16x9")
        with mock.patch.object(plan, "render_deps_hash", return_value="y" * 64):
            h2 = plan.scene_hash(spec, "16x9")
        self.assertNotEqual(h1, h2)

    def test_the_audio_bed_recipe_follows_the_exact_length(self):
        self.assertEqual(build.bed_recipe(65.0), build.bed_recipe(65.0))
        self.assertNotEqual(build.bed_recipe(65.0), build.bed_recipe(65.4))


if __name__ == "__main__":
    unittest.main()

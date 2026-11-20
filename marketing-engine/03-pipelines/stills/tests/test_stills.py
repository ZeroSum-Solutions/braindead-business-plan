"""Stills pipeline: gates fail on bad input, pure helpers, Jev wrapper with a stub runner, b-roll parsing and HG6 verdict.
No network, no model, no Higgsfield call, no spend."""
from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from _lib.tests.helpers import RootCase
from _lib.paths import engine_root
from stills import broll, build, check, facts, jevlib, pixels, render

CANVAS = "#050505"
REAL = engine_root()


def audit(blocks=None, runs=None, **kw):
    a = {"blocks": blocks or [], "runs": runs or [], "fonts_loaded": ["Inter 400", "Roboto Mono 500"], "decor": []}
    a.update(kw)
    return a


def block(role, text, rect=(90, 500, 900, 700)):
    return {"role": role, "text": text, "rect": list(rect), "size": 60}


def run(text="x", size=60, role="headline", family="Inter", color="rgb(240, 240, 240)", rect=(0, 0, 1, 1)):
    return {"text": text, "size": size, "role": role, "family": family, "color": color, "rect": list(rect)}


class Gates(unittest.TestCase):
    def test_sizes(self):
        self.assertEqual(check.check_sizes("slide-01.png", {"width": 1080, "height": 1350}), [])
        self.assertTrue(check.check_sizes("slide-01.png", {"width": 1080, "height": 1920}))
        self.assertTrue(check.check_sizes("cover-01.png", {"width": 1080, "height": 1350}))

    def test_words_limit_is_thirty(self):
        ok = audit([block("headline", " ".join(["w"] * 30))])
        bad = audit([block("headline", " ".join(["w"] * 31))])
        self.assertEqual(check.check_words("s", ok), [])
        self.assertIn("31 words", check.check_words("s", bad)[0])

    def test_text_size_and_role(self):
        self.assertEqual(check.check_text_size("s", audit(runs=[run(size=40)])), [])
        self.assertTrue(check.check_text_size("s", audit(runs=[run(size=39)])))
        self.assertTrue(check.check_text_size("s", audit(runs=[run(role=None)])))

    def test_hook_nine_words(self):
        self.assertEqual(check.check_hook("s", audit([block("headline", "one two three four five six seven eight nine")])), [])
        self.assertTrue(check.check_hook("s", audit([block("headline", "one two three four five six seven eight nine ten")])))
        self.assertTrue(check.check_hook("s", audit([block("kicker", "x")])))

    def test_last_slide_is_question(self):
        self.assertEqual(check.check_question("s", audit([block("headline", "What did we miss?")])), [])
        self.assertTrue(check.check_question("s", audit([block("headline", "We missed it.")])))

    def test_title_zone(self):
        inside = audit([block("title", "45 problems", (90, 470, 990, 1470))])
        above = audit([block("title", "45 problems", (90, 100, 990, 600))])
        self.assertEqual(check.check_title_zone("c", inside), [])
        self.assertTrue(check.check_title_zone("c", above))
        two = audit([block("title", "a"), block("title", "b")])
        self.assertTrue(check.check_title_zone("c", two))

    def test_title_run_outside_zone_fails_although_block_is_inside(self):
        a = audit([block("title", "45 problems", (90, 470, 990, 1470))],
                  runs=[run(role="title", rect=(90, 480, 900, 600)), run(role="title", rect=(90, 1700, 900, 1800))])
        self.assertTrue(any("outside the centre zone" in x for x in check.check_title_zone("c", a)))

    def test_title_overlapping_graphic_fails(self):
        a = audit([block("title", "x", (90, 470, 990, 1470))],
                  runs=[run(role="title", rect=(800, 1200, 900, 1300))])
        a["decor"] = [{"name": "phone-outline", "rect": [770, 1120, 990, 1470]}]
        self.assertTrue(check.check_title_zone("c", a))

    def test_bounds_overflow_and_generated_text(self):
        ok = audit([block("headline", "x")], runs=[run(rect=(10, 10, 100, 100))], pseudo=[])
        self.assertEqual(check.check_bounds("s", ok, (1080, 1350)), [])
        off = audit(runs=[run(rect=(10, 10, 1200, 100))], pseudo=[])
        self.assertTrue(any("leaves the" in x for x in check.check_bounds("s", off, (1080, 1350))))
        clipped = audit([{**block("headline", "x"), "overflow": True}], pseudo=[])
        self.assertTrue(any("overflows" in x for x in check.check_bounds("s", clipped, (1080, 1350))))
        gen = audit(pseudo=[{"el": "title", "which": "::after", "content": '"999 problems"'}])
        self.assertTrue(any("generated text" in x for x in check.check_bounds("s", gen, (1080, 1350))))
        self.assertTrue(any("older audit" in x for x in check.check_bounds("s", audit(), (1080, 1350))))

    def test_contrast(self):
        self.assertEqual(check.check_contrast("s", audit(runs=[run(color="rgb(240, 240, 240)")]), CANVAS), [])
        self.assertTrue(check.check_contrast("s", audit(runs=[run(color="rgb(20, 20, 20)")]), CANVAS))

    def test_contrast_uses_alpha_and_visibility(self):
        near_invisible = run(color="rgba(250, 250, 250, 0.01)")
        self.assertTrue(check.check_contrast("s", audit(runs=[near_invisible]), CANVAS))
        faded_by_parent = {**run(color="rgb(250, 250, 250)"), "alpha": 0.05}
        self.assertTrue(check.check_contrast("s", audit(runs=[faded_by_parent]), CANVAS))
        hidden = {**run(color="rgb(250, 250, 250)"), "visible": False}
        self.assertTrue(any("hidden" in x for x in check.check_contrast("s", audit(runs=[hidden]), CANVAS)))

    def test_pixel_contrast_sees_what_css_cannot(self):
        w, h = 120, 60
        bg = bytes([8, 8, 8]) * (w * h)
        buf = bytearray(bg)
        for y in range(20, 40):                      # a bright text block
            for x in range(30, 90):
                i = (y * w + x) * 3
                buf[i:i + 3] = bytes([245, 245, 245])
        rect = [30, 20, 90, 40]
        good = pixels.run_contrast(bytes(buf), (w, h), rect)
        self.assertGreater(good["ratio"], 10)
        flat = pixels.run_contrast(bg, (w, h), rect)        # CSS says white, the picture says nothing is there
        self.assertLess(flat["ratio"], 1.5)
        a = audit(runs=[run(rect=tuple(rect), color="rgb(250, 250, 250)")])
        self.assertEqual(check.check_pixel_contrast("s", a, bytes(buf), (w, h)), [])
        self.assertTrue(check.check_pixel_contrast("s", a, bg, (w, h)))
        off = audit(runs=[run(rect=(500, 500, 600, 600))])
        self.assertTrue(check.check_pixel_contrast("s", off, bg, (w, h)))

    def test_ocr_must_find_headline_and_add_no_number(self):
        a = audit([block("headline", "We found 45 problems"), block("index", "01/06")])
        pol = check._policy(REAL)
        self.assertEqual(check.check_ocr("s", a, "We found 45 problems\n61", pol), [])      # index misread tolerated
        self.assertTrue(check.check_ocr("s", a, "We found 45 problems\n999", pol))
        self.assertTrue(check.check_ocr("s", a, "Nothing readable here", pol))

    def test_fonts(self):
        self.assertEqual(check.check_fonts("s", audit(runs=[run(family="Inter")])), [])
        self.assertIn("not a brand font", check.check_fonts("s", audit(runs=[run(family="Arial")]))[0])
        self.assertIn("did not load", check.check_fonts("s", audit(runs=[run(family="Lyondisplay App")]))[0])

    COMP = {"total": 45, "block": 20, "warn": 25, "fixed": 44, "open": 1, "false_alarms": 0, "packages": 3,
            "per_package": [{"package": "P01", "total": 14, "block": 6, "warn": 8, "fixed": 13}]}

    def _bind(self, text, claims, alt="", blocks=None):
        blocks = blocks or [block("headline", text)]
        return facts.check_bindings("s", blocks, claims, self.COMP, alt)

    def test_numbers_must_be_bound_to_a_fact_and_its_label(self):
        good = {"role": "headline", "nth": 0, "text": "45", "fact": "total", "label": "problems"}
        self.assertEqual(self._bind("found 45 problems", [good]), [])
        self.assertTrue(self._bind("found 45 problems", []))                       # unbound number
        self.assertTrue(self._bind("found 54 problems", [{**good, "text": "54"}]))  # wrong value
        self.assertTrue(self._bind("45 could break it", [{**good, "label": "could break it"}]))   # wrong label for the fact
        self.assertTrue(self._bind("none here", [good]))                            # claim not on the image
        self.assertTrue(self._bind("found 45 problems", [{**good, "fact": "nope"}]))
        self.assertTrue(self._bind("found 45 problems", [{**good, "nth": 3}]))
        self.assertTrue(self._bind("found 45 problems and 999 more", [good]))       # a second number nobody bound
        self.assertTrue(self._bind("found 45 problems", [{**good, "value": 54}]))

    def test_number_words_are_numbers_too(self):
        self.assertTrue(self._bind("Three builds", []))
        ok = {"role": "headline", "nth": 0, "text": "Three", "fact": "packages", "label": "builds"}
        self.assertEqual(self._bind("Three builds", [ok]), [])

    def test_alt_text_numbers_must_come_from_the_image_or_a_fact(self):
        good = {"role": "headline", "nth": 0, "text": "45", "fact": "total", "label": "problems"}
        self.assertEqual(self._bind("found 45 problems", [good], alt="A headline: found 45 problems."), [])
        self.assertTrue(self._bind("found 45 problems", [good], alt="A headline about 999 problems."))

    def test_alt(self):
        f = {"slide-01.png": {"sha256": "aa", "audit": audit([block("headline", "Hi there")])}}
        good = {"items": [{"file": "slide-01.png", "alt": "x" * 50, "reading_order": ["Hi there"], "png_sha256": "aa"}]}
        self.assertEqual(check.check_alt(f, good), [])
        stale = {"items": [{**good["items"][0], "png_sha256": "bb"}]}
        self.assertTrue(check.check_alt(f, stale))
        short = {"items": [{**good["items"][0], "alt": "short"}]}
        self.assertTrue(check.check_alt(f, short))
        self.assertTrue(check.check_alt(f, {"items": []}))

    def test_jev_gate_refuses_missing_or_unverifiable_evidence(self):
        files = {"cover-01.png": {"sha256": "aa"}}
        self.assertTrue(check.check_jev(files, None))
        self.assertTrue(check.check_jev(files, {"passed": True, "covers": {}}))            # a stored pass proves nothing
        self.assertTrue(check.check_jev(files, {"passed": True}, beat={"covers": []}, alt={"items": []}, out_dir=Path(".")))

    def test_distribution_problems_reject_nan_and_bad_sums(self):
        labels = {"a": "x", "b": "y"}
        self.assertEqual(jevlib.distribution_problems({"a": 0.9, "b": 0.1}, labels), [])
        self.assertTrue(jevlib.distribution_problems({"a": float("nan"), "b": 0.1}, labels))
        self.assertTrue(jevlib.distribution_problems({"a": 1.0, "b": 1.0}, labels))
        self.assertTrue(jevlib.distribution_problems({"a": 0.9}, labels))
        self.assertTrue(jevlib.distribution_problems(None, labels))


class Facts(unittest.TestCase):
    COMP = {"total": 45, "block": 20, "per_package": [{"package": "P01", "total": 14}]}

    def test_resolve(self):
        self.assertEqual(facts.resolve(self.COMP, "total"), 45)
        self.assertEqual(facts.resolve(self.COMP, "per.P01.total"), 14)
        for bad in ("nope", "per.P09.total", "per.P01.nope"):
            with self.assertRaises(KeyError):
                facts.resolve(self.COMP, bad)

    def test_read_review_counts(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "P01-fixes.md"
            p.write_text("# P01 review fixes (6 BLOCK + 8 WARN)\n\n13 of 14 findings were fully fixed.\nNo finding was false.\n")
            r = facts.read_review(p)
            self.assertEqual((r["total"], r["fixed"], r["false_alarms"]), (14, 13, 0))
            p.write_text("# P01 review fixes (6 BLOCK + 8 WARN)\n\n13 of 15 findings were fully fixed.\n")
            with self.assertRaises(ValueError):
                facts.read_review(p)
            p.write_text("no heading\n")
            with self.assertRaises(ValueError):
                facts.read_review(p)


class Templates(unittest.TestCase):
    def test_fill_escapes_and_raw(self):
        self.assertEqual(render.fill("{{a}}|{{{b}}}", {"a": "<b>&", "b": "<i>"}), "&lt;b&gt;&amp;|<i>")

    def test_fill_missing_value_is_an_error(self):
        with self.assertRaises(KeyError):
            render.fill("{{a}}", {})

    def test_word_counter(self):
        self.assertEqual(len(build.words("A second AI found 45 problems.")), 6)
        self.assertEqual(len(build.words("")), 0)


class JevLib(RootCase):
    def test_shuffle_is_stable_and_keeps_truth(self):
        a = jevlib.shuffled_options("true", ["a", "b", "c"], "seed")
        b = jevlib.shuffled_options("true", ["a", "b", "c"], "seed")
        self.assertEqual(a, b)
        labels, truth = a
        self.assertEqual(labels[truth], "true")
        self.assertEqual(len(labels), 4)

    def test_choice_of(self):
        ans = {"choice": "opt2", "probabilities": {"opt1": 0.1, "opt2": 0.9}}
        self.assertEqual(jevlib.choice_of(ans, {"opt1": "x", "opt2": "y"})[:2], ("opt2", 0.9))
        with self.assertRaises(jevlib.JevCallError):
            jevlib.choice_of({"choice": "zzz"}, {"opt1": "x"})

    def test_ask_with_runner_logs_and_returns(self):
        doc = jevlib.ask({"s": 1}, {"q": {"type": "noul", "instructions": "i"}}, {},
                         step="t", runner=lambda payload: json.dumps({"answers": {"q": {"probability": 0.8}}}),
                         store=self.store)
        self.assertEqual(doc["answers"]["q"]["probability"], 0.8)
        # the call is logged in this test's own root, never in the real engine's data/runs.jsonl
        self.assertTrue((self.root / "data" / "runs.jsonl").is_file())
        self.assertIn('"step": "t"', (self.root / "data" / "runs.jsonl").read_text())

    def test_ask_raises_on_bad_output(self):
        with self.assertRaises(jevlib.JevCallError):
            jevlib.ask({}, {}, {}, step="t", runner=lambda p: json.dumps({"oops": 1}), store=self.store)


class Broll(RootCase):
    def test_default_prompt_is_clean(self):
        self.assertEqual(broll.prompt_problems(broll.PROMPT), [])

    def test_prompt_with_person_or_ui_is_refused(self):
        self.assertTrue(broll.prompt_problems("A person types on a laptop screen. Avoid: no people, no hands, no faces, no screens, no interface, no text, no logos."))
        self.assertTrue(broll.prompt_problems("Graphite block, violet light."))
        self.assertTrue(broll.prompt_problems("Graphite block. Avoid: no people."))

    def test_parse_credits_and_balance(self):
        self.assertEqual(broll.parse_credits("22.5 credits"), 22.5)
        with self.assertRaises(broll.BrollError):
            broll.parse_credits("free")
        self.assertEqual(broll.parse_balance("balance 4,919.93 credits"), 4919.93)

    def test_parse_job_id_is_strict(self):
        jid = "0b3f9d1e-5c2a-4e7b-9a10-1c2d3e4f5a6b"
        self.assertEqual(broll.parse_job_id(json.dumps({"id": jid})), jid)
        self.assertEqual(broll.parse_job_id(json.dumps([{"id": jid}])), jid)
        for bad in (f"started job {jid} ok", "nothing", json.dumps({"jobs": [{"id": jid}]}),
                    json.dumps([{"id": jid}, {"id": jid}]), json.dumps({"id": "not-a-uuid"}),
                    json.dumps({"log": jid, "id": None})):
            with self.assertRaises(broll.BrollError, msg=bad):
                broll.parse_job_id(bad)

    def test_names_cannot_leave_the_clip_folder(self):
        for bad in ("../x", "a/b", "/abs", "UP", "", ".hidden", "a" * 60, "x\n"):
            with self.assertRaises(broll.BrollError, msg=repr(bad)):
                broll.clip_dir(self.root, bad)
        self.assertEqual(broll.clip_dir(self.root, "broll-02").name, "broll-02")
        base = self.root / "assets" / "generated"
        base.mkdir(parents=True)
        (self.root / "elsewhere").mkdir()
        (base / "linked").symlink_to(self.root / "elsewhere")
        with self.assertRaises(broll.BrollError):
            broll.clip_dir(self.root, "linked")

    def test_frame_times(self):
        self.assertEqual(broll.frame_times(5.0), [0.5, 1.5, 2.5, 3.5, 4.5])

    def test_judge_frames_hg6(self):
        ok = broll.judge_frames([0.01] * 5, [0.02] * 5, [0.9] * 5)
        self.assertTrue(ok["passed"])
        person = broll.judge_frames([0.01, 0.5, 0.01, 0.01, 0.01], [0.02] * 5, [0.9] * 5)
        self.assertFalse(person["passed"])
        ui = broll.judge_frames([0.01] * 5, [0.01, 0.01, 0.4, 0.01, 0.01], [0.9] * 5)
        self.assertFalse(ui["passed"])
        blank = broll.judge_frames([0.01] * 5, [0.01] * 5, [0.1] * 5)
        self.assertFalse(blank["passed"])
        self.assertFalse(broll.judge_frames([0.01] * 3, [0.01] * 3, [0.9] * 3)["passed"])

    def test_judge_frames_rejects_nan_none_and_out_of_range(self):
        nan = float("nan")
        for bad in (nan, None, True, -0.1, 1.5, "0.1", float("inf")):
            for slot in range(3):
                cols = [[0.01] * 5, [0.01] * 5, [0.9] * 5]
                cols[slot][2] = bad
                self.assertFalse(broll.judge_frames(*cols)["passed"], msg=f"{bad!r} in column {slot}")

    def test_audio_track_fails_hg6(self):
        v = broll.judge_frames([0.01] * 5, [0.01] * 5, [0.9] * 5, has_audio=True)
        self.assertFalse(v["passed"])
        self.assertTrue(any("audio" in x for x in v["problems"]))
        self.assertTrue(broll.judge_frames([0.01] * 5, [0.01] * 5, [0.9] * 5,
                                           meta_problems=broll.meta_problems({"width": 640, "height": 360, "duration_s": 5.0})))

    def test_bind_record_refuses_another_prompt_or_model(self):
        rec = FakeHF.job("0b3f9d1e-5c2a-4e7b-9a10-1c2d3e4f5a6b")
        self.assertEqual(broll.bind_record(rec, broll.PROMPT, rec["id"]), [])
        self.assertTrue(broll.bind_record({**rec, "params": {**rec["params"], "prompt": "other"}}, broll.PROMPT))
        self.assertTrue(broll.bind_record({**rec, "job_type": "other_model"}, broll.PROMPT))
        self.assertTrue(broll.bind_record({**rec, "params": {**rec["params"], "generate_audio": True}}, broll.PROMPT))
        self.assertTrue(broll.bind_record(rec, broll.PROMPT, "someone-else"))

    def test_spend_gate_refuses_without_cost_probe_or_package(self):
        from gate import spend
        r = spend.gate(self.store, "higgsfield", "credits", 22.5, "b-roll", package="P07", job_id="j1",
                       model="seedance_2_0", execute=False)
        self.assertFalse(r["allowed"])
        self.assertTrue(r["reasons"])
        r2 = spend.gate(self.store, "higgsfield", "credits", 22.5, "b-roll", job_id="j1", model="seedance_2_0",
                        cost_probe="22.5 credits", execute=False)
        self.assertFalse(r2["allowed"])

    def test_spend_gate_allows_with_probe_and_refuses_over_package_cap(self):
        from gate import spend
        ok = spend.gate(self.store, "higgsfield", "credits", 22.5, "b-roll", package="P07", job_id="j1",
                        model="seedance_2_0", cost_probe="22.5 credits", execute=False)
        self.assertTrue(ok["allowed"], ok["reasons"])
        big = spend.gate(self.store, "higgsfield", "credits", 151, "b-roll", package="P07", job_id="j2",
                         model="seedance_2_0", cost_probe="151 credits", execute=False)
        self.assertFalse(big["allowed"])


class FakeHF:
    """A stand-in for the higgsfield CLI: records every call, no network, no credits."""
    JID = "0b3f9d1e-5c2a-4e7b-9a10-1c2d3e4f5a6b"

    @staticmethod
    def job(jid, status="completed", prompt=None):
        return {"id": jid, "job_type": broll.MODEL, "status": status, "created_at": broll.now_z(),
                "result_url": "https://example.test/clip.mp4" if status == "completed" else None,
                "params": {"prompt": prompt or broll.PROMPT, "duration": 5, "resolution": "720p", "aspect_ratio": "16:9",
                           "mode": "std", "generate_audio": False}}

    def __init__(self, *, create="ok", status="completed"):
        self.calls, self.create_mode, self.status = [], create, status
        self.jobs = []

    def __call__(self, args):
        self.calls.append(list(args))
        if args[:2] == ["generate", "cost"]:
            return "This generation costs 22.5 credits"
        if args[:2] == ["account", "status"]:
            return "balance 4,000.0 credits"
        if args[:2] == ["generate", "create"]:
            assert "--wait" not in args
            if self.create_mode == "timeout":
                self.jobs.append(self.job(self.JID))       # the job exists at Higgsfield, the CLI call never answered
                raise broll.BrollError("higgsfield generate create timed out after 300s")
            if self.create_mode == "garbage":
                self.jobs.append(self.job(self.JID))
                return "created something, see the dashboard"
            self.jobs.append(self.job(self.JID))
            return json.dumps(self.jobs[-1])
        if args[:2] == ["generate", "wait"]:
            return ""
        if args[:2] == ["generate", "get"]:
            rec = next(j for j in self.jobs if j["id"] == args[2])
            return json.dumps({**rec, "status": self.status, "result_url": rec["result_url"] if self.status == "completed" else None})
        if args[:2] == ["generate", "list"]:
            return json.dumps(self.jobs)
        raise AssertionError(f"unexpected higgsfield call {args}")

    def count(self, verb):
        return sum(1 for c in self.calls if c[:2] == ["generate", verb])


class FakeMedia:
    def __init__(self, *, audio=False, size=(1280, 720), duration=5.0):
        self.meta = {"width": size[0], "height": size[1], "duration_s": duration, "fps": "24/1", "has_audio": audio}
        self.downloads = 0

    def probe(self, path):
        return dict(self.meta)

    def cut_frames(self, clip, out_dir, duration):
        out_dir.mkdir(parents=True, exist_ok=True)
        files = []
        for i in range(1, 6):
            f = out_dir / f"frame-{i}.png"
            f.write_bytes(b"\x89PNG fake frame %d" % i)
            files.append(f)
        return files

    def download(self, url, dst):
        self.downloads += 1
        dst.write_bytes(b"fake mp4 bytes " * 1000)


def jev_ok(payload):
    return json.dumps({"answers": {"person": {"noul": 0.02}, "ui": {"noul": 0.03}, "scene": {"noul": 0.95}}})


class BrollRuns(RootCase):
    def setUp(self):
        super().setUp()
        self.old_wait = broll.LOCK_WAIT_S
        broll.LOCK_WAIT_S = 0.3
        self.addCleanup(setattr, broll, "LOCK_WAIT_S", self.old_wait)

    def go(self, hf, media=None, **kw):
        return broll.run(self.root, name="clip-t", runner=hf, jev_runner=jev_ok, store=self.store,
                         media=media or FakeMedia(), **kw)

    def rows(self):
        return self.store.current("spend", rehearsal=None)

    def test_happy_path_books_credits_before_create_and_binds_the_job_id(self):
        hf = FakeHF()
        res = self.go(hf)
        self.assertTrue(res["jev_passed"], res["problems"])
        rows = self.rows()
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["job_id"], FakeHF.JID)
        self.assertEqual(rows[0]["idempotency_key"], f"higgsfield:{FakeHF.JID}")
        self.assertEqual(rows[0]["amount"], 22.5)
        # the reservation row existed (superseded) and the order was reserve -> create
        allrows = self.store.read("spend")
        self.assertEqual(len(allrows), 2)
        self.assertTrue(allrows[0]["job_id"].startswith("reserve-"))
        self.assertEqual(hf.count("create"), 1)
        d = broll.clip_dir(self.root, "clip-t")
        self.assertTrue((d / "create.raw.txt").is_file())
        self.assertEqual(json.loads((d / "intent.json").read_text())["state"], "registered")
        self.assertEqual(json.loads((d / "create.json").read_text())["job_id"], FakeHF.JID)

    def test_a_reserved_intent_without_a_ledger_row_never_creates(self):
        # ZAB-68 Sol: the intent file alone is not proof of booked credits; the ledger is re-read before create
        hf = FakeHF()
        orig = broll.reserve
        broll.reserve = lambda store, intent, prompt: {"id": "spend_not_in_the_ledger"}
        self.addCleanup(setattr, broll, "reserve", orig)
        with self.assertRaises(broll.BrollError) as cm:
            self.go(hf)
        self.assertIn("no reservation row", str(cm.exception))
        self.assertEqual(hf.count("create"), 0)

    def test_owner_request_budget_needs_an_approved_reservation_before_create(self):
        hf = FakeHF()
        orig = broll.verify_reservation
        rows = []

        def once(store, intent):
            rows.append(intent)
            raise broll.BrollError("stop before create")
        broll.verify_reservation = once
        self.addCleanup(setattr, broll, "verify_reservation", orig)
        with self.assertRaises(broll.BrollError):
            self.go(hf)
        broll.verify_reservation = orig
        bp = self.root / "02-stack" / "budget.json"
        b = json.loads(bp.read_text())
        b["caps"]["higgsfield_needs_owner_request"] = True
        bp.write_text(json.dumps(b))
        with self.assertRaises(broll.BrollError) as cm:
            broll.verify_reservation(self.store, rows[0])
        self.assertIn("no SPEND approval", str(cm.exception))
        self.assertEqual(hf.count("create"), 0)

    def test_rerun_after_success_spends_nothing_and_creates_nothing(self):
        hf = FakeHF()
        self.go(hf)
        before = (self.store.read("spend"), hf.count("create"))
        self.go(hf)
        self.assertEqual((self.store.read("spend"), hf.count("create")), before)

    def test_create_timeout_keeps_one_reservation_and_never_creates_twice(self):
        hf = FakeHF(create="timeout")
        with self.assertRaises(broll.BrollError):
            self.go(hf)
        self.assertEqual(len(self.rows()), 1)                          # the credits are booked, under the reservation id
        self.assertTrue(self.rows()[0]["job_id"].startswith("reserve-"))
        shown, hf.jobs = hf.jobs, []                                   # Higgsfield lists nothing yet
        with self.assertRaises(broll.BrollError) as cm:                # a plain re-run must not create again
            self.go(hf)
        self.assertIn("reconcile", str(cm.exception).lower().replace("`", ""))
        hf.jobs = shown
        self.assertEqual(hf.count("create"), 1)
        self.assertEqual(len(self.rows()), 1)
        out = broll.reconcile(self.root, name="clip-t", runner=hf, store=self.store)    # binds the job Higgsfield holds
        self.assertEqual(out["job_id"], FakeHF.JID)
        self.assertEqual(self.rows()[0]["job_id"], FakeHF.JID)
        self.assertEqual(len(self.rows()), 1)
        res = self.go(hf)                                              # and the run finishes with no new spend
        self.assertTrue(res["jev_passed"], res["problems"])
        self.assertEqual((hf.count("create"), len(self.rows())), (1, 1))

    def test_unparseable_create_output_is_reconciled_not_repeated(self):
        hf = FakeHF(create="garbage")
        with self.assertRaises(broll.BrollError):
            self.go(hf)
        self.assertEqual(hf.count("create"), 1)
        broll.reconcile(self.root, name="clip-t", runner=hf, store=self.store)
        self.assertEqual(self.rows()[0]["job_id"], FakeHF.JID)
        self.assertEqual(hf.count("create"), 1)

    def test_reconcile_with_no_job_needs_the_explicit_flag_and_books_nothing(self):
        hf = FakeHF(create="timeout")
        with self.assertRaises(broll.BrollError):
            self.go(hf)
        hf.jobs.clear()                                               # Higgsfield lists nothing
        with self.assertRaises(broll.BrollError):
            broll.reconcile(self.root, name="clip-t", runner=hf, store=self.store)
        out = broll.reconcile(self.root, name="clip-t", runner=hf, store=self.store, retry_create=True)
        self.assertEqual(out["state"], "reserved")
        hf.create_mode = "ok"
        self.go(hf)
        self.assertEqual(len(self.rows()), 1)                          # still one booking: the reservation was reused

    def test_two_matching_jobs_are_not_guessed(self):
        hf = FakeHF(create="timeout")
        with self.assertRaises(broll.BrollError):
            self.go(hf)
        hf.jobs.append(FakeHF.job("1c3f9d1e-5c2a-4e7b-9a10-1c2d3e4f5a6b"))
        with self.assertRaises(broll.BrollError) as cm:
            broll.reconcile(self.root, name="clip-t", runner=hf, store=self.store)
        self.assertIn("2 jobs", str(cm.exception))

    def test_package_cap_refuses_before_create(self):
        from gate import spend
        spend.gate(self.store, "higgsfield", "credits", 140, "earlier work", package="P07", job_id="old-1",
                   model=broll.MODEL, cost_probe="140 credits", execute=True)
        hf = FakeHF()
        with self.assertRaises(broll.BrollError):
            self.go(hf)
        self.assertEqual(hf.count("create"), 0)

    def test_failed_job_keeps_the_ledger_row_and_registers_nothing(self):
        hf = FakeHF(status="failed")
        with self.assertRaises(broll.BrollError):
            self.go(hf)
        self.assertEqual(len(self.rows()), 1)
        self.assertEqual(self.rows()[0]["job_id"], FakeHF.JID)
        hf.status = "completed"
        self.assertTrue(self.go(hf)["jev_passed"])
        self.assertEqual((hf.count("create"), len(self.rows())), (1, 1))

    def test_clip_with_audio_is_not_registered(self):
        res = self.go(FakeHF(), FakeMedia(audio=True))
        self.assertFalse(res["jev_passed"])
        self.assertIsNone(res["asset_id"])
        self.assertTrue(any("audio" in x for x in res["problems"]))

    def test_wrong_size_clip_is_not_registered(self):
        res = self.go(FakeHF(), FakeMedia(size=(640, 360)))
        self.assertFalse(res["jev_passed"])

    def test_second_run_on_a_locked_folder_is_refused(self):
        d = broll.clip_dir(self.root, "clip-t")
        with broll.clip_lock(d):
            with self.assertRaises(broll.BrollError) as cm:
                self.go(FakeHF())
        self.assertIn("another broll run", str(cm.exception))
        self.assertEqual(len(self.store.read("spend")), 0)

    def test_changed_prompt_cannot_reuse_a_booked_folder(self):
        self.go(FakeHF())
        with self.assertRaises(broll.BrollError):
            broll.run(self.root, name="clip-t", prompt=broll.PROMPT.replace("violet", "amber"), runner=FakeHF(),
                      jev_runner=jev_ok, store=self.store, media=FakeMedia())

    def test_legacy_folder_is_adopted_without_spending(self):
        from gate import spend
        hf = FakeHF()
        hf.jobs.append(FakeHF.job(FakeHF.JID))
        spend.gate(self.store, "higgsfield", "credits", 22.5, broll.PURPOSE, package="P07", job_id=FakeHF.JID,
                   model=broll.MODEL, cost_probe="22.5 credits", execute=True)
        d = broll.clip_dir(self.root, "clip-t")
        d.mkdir(parents=True)
        (d / "create.json").write_text(json.dumps({"job_id": FakeHF.JID}))
        before = self.store.read("spend")
        res = self.go(hf)
        self.assertTrue(res["jev_passed"], res["problems"])
        self.assertEqual(self.store.read("spend"), before)
        self.assertEqual((hf.count("create"), hf.count("cost")), (0, 0))

    def test_legacy_folder_with_a_job_for_another_prompt_is_refused(self):
        hf = FakeHF()
        hf.jobs.append(FakeHF.job(FakeHF.JID, prompt="something else entirely"))
        d = broll.clip_dir(self.root, "clip-t")
        d.mkdir(parents=True)
        (d / "create.json").write_text(json.dumps({"job_id": FakeHF.JID}))
        with self.assertRaises(broll.BrollError):
            self.go(hf)


class BuildGates(RootCase):
    def test_cover_vars_cannot_inject_css_or_markup(self):
        for bad in ({"num-size": "9px;} body{display:none"}, {"x": "1px"}, {"ln-size": "url(http://x)"},
                    {"num-size": "10px</style><script>1</script>"}, {"cover-weight": 900}, "num-size:10px"):
            with self.assertRaises(render.UnsafeSource, msg=repr(bad)):
                render.checked_vars(bad)
        self.assertEqual(render.checked_vars({"num-size": "180px", "cover-weight": "300"}),
                         {"num-size": "180px", "cover-weight": "300"})

    def test_beat_problems_run_hg7_over_every_string_and_the_vars(self):
        beat = json.loads((REAL / "07-outputs/acceptance-01/stills/source/beat.json").read_text())
        pol = check._policy(REAL)
        self.assertEqual(build.beat_problems(beat, pol), [])
        priced = json.loads(json.dumps(beat))
        priced["covers"][0]["footer"] = "Only $99 a month"
        self.assertTrue(build.beat_problems(priced, pol))
        injected = json.loads(json.dumps(beat))
        injected["covers"][1]["vars"] = {"num-size": "1px;} *{display:none"}
        self.assertTrue(any("cover-02" in x for x in build.beat_problems(injected, pol)))

    def test_build_refuses_before_writing_anything(self):
        import shutil
        shutil.copytree(REAL / "05-brand", self.root / "05-brand")
        shutil.copytree(REAL / "06-templates", self.root / "06-templates")
        shutil.copytree(REAL / "08-audit", self.root / "08-audit")
        src = REAL / "07-outputs/acceptance-01/stills/source"
        dst = self.root / "07-outputs/acceptance-01/stills/source"
        dst.mkdir(parents=True)
        beat = json.loads((src / "beat.json").read_text())
        beat["covers"][0]["footer"] = "Only $99 a month"
        (dst / "beat.json").write_text(json.dumps(beat))
        with self.assertRaises(build.BuildRefused):
            build.build(self.root)
        self.assertEqual(sorted(p.name for p in dst.iterdir()), ["beat.json"])    # no html, no png, no audit written

    def test_a_broken_cover_does_not_hide_the_slide_gates(self):
        """P13-F1-stills-gates: the files gate fails alone; every other gate still runs, so F1 reads the slide gates."""
        import shutil
        for d in ("05-brand", "06-templates"):
            shutil.copytree(REAL / d, self.root / d)
        (self.root / "08-audit").mkdir()
        shutil.copytree(REAL / "08-audit/reviews", self.root / "08-audit/reviews")
        out = self.root / "07-outputs/acceptance-01/stills"
        shutil.copytree(REAL / "07-outputs/acceptance-01/stills", out)
        good = check.run_check(self.root, jev=False, measure=False)
        self.assertTrue(good["ok"], [g for g in good["gates"] if not g["ok"]])
        with open(out / "cover-02.png", "ab") as fh:
            fh.write(b"\0")                                   # the PNG now differs from the audited bytes
        res = check.run_check(self.root, jev=False, measure=False)
        gates = {g["gate"]: g for g in res["gates"]}
        self.assertEqual(len(res["gates"]), len(good["gates"]))   # no gate was skipped
        files_gate = next(g for n, g in gates.items() if n.startswith("files"))
        self.assertFalse(files_gate["ok"])
        self.assertTrue(all(pr.startswith("cover-02") for pr in files_gate["problems"]))
        for n, g in gates.items():
            if not n.startswith("files"):
                self.assertTrue(g["ok"], (n, g["problems"]))      # slides (and the other covers) are judged on their own


if __name__ == "__main__":
    unittest.main()

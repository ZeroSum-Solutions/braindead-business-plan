"""Product film pipeline: gates fail on bad input, pure helpers, scene hashing, reviewer notes and the footage swap.
No network, no model, no Higgsfield call, no spend. The ffmpeg tests use a synthetic clip and skip when ffmpeg is absent."""
from __future__ import annotations

import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from _lib.paths import engine_root
from product import capture, checks, fidelity, footage, plan, revise

REAL = engine_root()
HAVE_FFMPEG = shutil.which("ffmpeg") is not None and shutil.which("ffprobe") is not None


def good_probe(w=1920, h=1080, dur=65.0, bitrate=9_000_000):
    return {"streams": [
        {"codec_type": "video", "codec_name": "h264", "profile": "High", "pix_fmt": "yuv420p", "width": w, "height": h,
         "r_frame_rate": "30/1", "avg_frame_rate": "30/1", "bit_rate": str(bitrate), "sample_aspect_ratio": "1:1"},
        {"codec_type": "audio", "codec_name": "aac", "sample_rate": "48000", "channels": 2}],
        "format": {"duration": str(dur), "size": "1000", "tags": {"encoder": "Lavf61"}}}


def by_id(rows):
    return {r["id"]: r for r in rows}


class ContainerChecks(unittest.TestCase):
    def test_good_file_passes_every_check(self):
        rows = checks.container_checks("16x9", good_probe())
        self.assertTrue(all(r["pass"] for r in rows), [r for r in rows if not r["pass"]])

    def test_wrong_size_codec_fps_audio_duration_bitrate_each_fail(self):
        bad = good_probe(w=1280, h=720, dur=30.0, bitrate=3_000_000)
        bad["streams"][0]["profile"] = "Main"
        bad["streams"][0]["r_frame_rate"] = "25/1"
        bad["streams"][1]["sample_rate"] = "44100"
        rows = by_id(checks.container_checks("16x9", bad))
        for k in ("size", "codec", "fps", "audio", "duration", "bitrate"):
            self.assertFalse(rows[f"16x9.{k}"]["pass"], k)

    def test_duration_ranges_differ_by_aspect(self):
        self.assertTrue(by_id(checks.container_checks("9x16", good_probe(1080, 1920, 25.0)))["9x16.duration"]["pass"])
        self.assertFalse(by_id(checks.container_checks("9x16", good_probe(1080, 1920, 65.0)))["9x16.duration"]["pass"])
        self.assertFalse(by_id(checks.container_checks("16x9", good_probe(dur=25.0)))["16x9.duration"]["pass"])

    def test_foreign_watermark_tag_fails(self):
        p = good_probe()
        p["format"]["tags"] = {"encoder": "CapCut 11"}
        self.assertFalse(by_id(checks.container_checks("16x9", p))["16x9.watermark"]["pass"])

    def test_proxy_limits(self):
        px = {"streams": [{"codec_type": "video", "width": 480, "height": 270}]}
        ok = by_id(checks.container_checks("16x9", good_probe(), proxy=px, proxy_size=900_000))
        self.assertTrue(ok["16x9.proxy"]["pass"])
        big = by_id(checks.container_checks("16x9", good_probe(), proxy=px, proxy_size=9_000_000))
        self.assertFalse(big["16x9.proxy"]["pass"])


class Loudness(unittest.TestCase):
    LOG = "  Integrated loudness:\n    I:         -13.9 LUFS\n  True peak:\n    Peak:       -4.6 dBFS\n"

    def test_parse_ebur128(self):
        m = checks.parse_ebur128(self.LOG)
        self.assertEqual(m, {"integrated": -13.9, "true_peak": -4.6})

    def test_parse_empty_log_is_none_and_fails(self):
        m = checks.parse_ebur128("nothing here")
        self.assertEqual(m, {"integrated": None, "true_peak": None})
        self.assertFalse(any(r["pass"] for r in checks.loudness_checks("16x9", m)))

    def test_tolerances(self):
        self.assertTrue(all(r["pass"] for r in checks.loudness_checks("16x9", {"integrated": -14.8, "true_peak": -1.2})))
        rows = by_id(checks.loudness_checks("16x9", {"integrated": -17.0, "true_peak": -0.2}))
        self.assertFalse(rows["16x9.lufs"]["pass"])
        self.assertFalse(rows["16x9.truepeak"]["pass"])


class PlanGates(unittest.TestCase):
    def setUp(self):
        self.tpl = plan.load_template()
        self.doc = plan.default_scenes()

    def test_shipped_plan_validates(self):
        for aspect, fmt in self.doc["formats"].items():
            self.assertEqual(plan.validate_format(aspect, fmt, self.tpl), [], aspect)

    def test_durations_are_whole_frames(self):
        for fmt in self.doc["formats"].values():
            for s in fmt["scenes"]:
                self.assertAlmostEqual(float(s["dur"]) * self.tpl.FPS, round(float(s["dur"]) * self.tpl.FPS), places=6)

    def test_fractional_frame_duration_is_rejected(self):
        fmt = json.loads(json.dumps(self.doc["formats"]["16x9"]))
        fmt["scenes"][1]["dur"] = 8.01
        self.assertTrue(any("whole number of frames" in e for e in plan.validate_format("16x9", fmt, self.tpl)))

    def test_total_length_limits(self):
        fmt = json.loads(json.dumps(self.doc["formats"]["16x9"]))
        fmt["scenes"] = fmt["scenes"][:3]
        self.assertTrue(any("outside 45-75" in e for e in plan.validate_format("16x9", fmt, self.tpl)))
        cut = json.loads(json.dumps(self.doc["formats"]["9x16"]))
        cut["scenes"][1]["dur"] = 40
        self.assertTrue(any("outside 15-30" in e for e in plan.validate_format("9x16", cut, self.tpl)))

    def test_hook_over_seven_words_and_unknown_kind_and_missing_field(self):
        fmt = json.loads(json.dumps(self.doc["formats"]["16x9"]))
        fmt["scenes"][0]["headline"] = "one two three four five six seven eight"
        fmt["scenes"][1]["kind"] = "carousel"
        del fmt["scenes"][2]["support"]
        errs = " | ".join(plan.validate_format("16x9", fmt, self.tpl))
        self.assertIn("hook has 8 words", errs)
        self.assertIn("unknown kind", errs)
        self.assertIn("missing support", errs)

    def test_duplicate_ids(self):
        fmt = json.loads(json.dumps(self.doc["formats"]["16x9"]))
        fmt["scenes"][1]["id"] = fmt["scenes"][0]["id"]
        self.assertTrue(any("duplicate scene ids" in e for e in plan.validate_format("16x9", fmt, self.tpl)))

    def test_shipped_plan_is_clean_under_hg7(self):
        findings, n = plan.scan_scenes(self.doc)
        self.assertEqual(findings, [])
        self.assertGreater(n, 50)


class PlantedNameAndPrice(unittest.TestCase):
    """A planted name or price fails the text gate while the approval flags are false."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.brand_path = checks.planted_brand(Path(self._tmp.name) / "brand.json")

    def test_planted_brand_never_touches_the_real_file(self):
        real = json.loads((REAL / "05-brand/brand.json").read_text())
        planted = json.loads(self.brand_path.read_text())
        self.assertIsNot(real.get("name_approved"), True)
        self.assertIsNot(planted.get("name_approved"), True)
        self.assertIsNot(planted.get("price_approved"), True)
        self.assertNotEqual(self.brand_path.resolve(), (REAL / "05-brand/brand.json").resolve())

    def test_planted_name_and_price_fail_text_gate(self):
        doc = plan.default_scenes()
        doc["formats"]["16x9"]["scenes"][0]["planted"] = "Halcyon Ledger, only $49 a month"
        findings, _ = plan.scan_scenes(doc, brand_path=self.brand_path)
        self.assertTrue(any("withheld product name" in f for f in findings), findings)
        self.assertTrue(any("shows a price" in f for f in findings), findings)

    def test_price_field_in_a_scene_fails(self):
        doc = plan.default_scenes()
        doc["formats"]["9x16"]["scenes"][4]["price"] = "$49"
        findings, _ = plan.scan_scenes(doc, brand_path=self.brand_path)
        self.assertTrue(any("shows a price" in f for f in findings), findings)

    def test_template_withholds_until_the_flag_is_true(self):
        tpl = plan.load_template()
        spec = {"kind": "close", "name": "Halcyon Ledger", "price": "$49"}
        off = {"name_approved": False, "price_approved": False, "name": "Halcyon Ledger"}
        self.assertEqual((tpl.name_text(spec, off), tpl.price_text(spec, off)), ("NAME PENDING", "PRICE PENDING"))
        on = dict(off, name_approved=True, price_approved=True)
        self.assertEqual((tpl.name_text(spec, on), tpl.price_text(spec, on)), ("Halcyon Ledger", "$49"))
        # truthy but not literally true must not unlock
        for val in ("true", 1, "yes"):
            odd = dict(off, name_approved=val, price_approved=val)
            self.assertEqual((tpl.name_text(spec, odd), tpl.price_text(spec, odd)), ("NAME PENDING", "PRICE PENDING"))

    def test_withheld_name_never_appears_in_rendered_html(self):
        tpl = plan.load_template()
        brand = plan.load_brand(self.brand_path)
        flags = dict(plan.flags_of(brand), name="Halcyon Ledger")
        spec = dict(plan.default_scenes()["formats"]["16x9"]["scenes"][-1], name="Halcyon Ledger", price="$49")
        html = tpl.scene_html(spec, "16x9", brand, flags)
        self.assertNotIn("Halcyon", html)
        self.assertNotIn("$49", html)
        self.assertIn("NAME PENDING", html)
        self.assertIn("PRICE PENDING", html)


class SceneHash(unittest.TestCase):
    def test_hash_is_deterministic_and_sensitive(self):
        doc = plan.default_scenes()
        s = doc["formats"]["9x16"]["scenes"][1]
        a = plan.scene_hash(s, "9x16")
        self.assertEqual(a, plan.scene_hash(json.loads(json.dumps(s)), "9x16"))
        changed = dict(s, headline="Something *else.*")
        self.assertNotEqual(a, plan.scene_hash(changed, "9x16"))
        self.assertNotEqual(a, plan.scene_hash(s, "1x1"))

    def test_hash_covers_the_whole_scene(self):
        s = plan.default_scenes()["formats"]["16x9"]["scenes"][3]
        for k, v in (("kicker", "Other"), ("support", "Other support."), ("dur", 11)):
            self.assertNotEqual(plan.scene_hash(s, "16x9"), plan.scene_hash(dict(s, **{k: v}), "16x9"), k)


class Safezones(unittest.TestCase):
    def test_vertical_rects_cover_the_bands(self):
        rects = checks.forbidden_rects("9x16")
        self.assertIn((0, 0, 1080, 288), rects)
        self.assertIn((0, 288, 120, 1249), rects)
        self.assertEqual(len(rects), 5)

    def test_title_safe_insets(self):
        self.assertEqual(checks.forbidden_rects("16x9")[:2], [(0, 0, 1920, 54), (0, 1026, 1920, 1080)])
        self.assertEqual(checks.forbidden_rects("1x1")[1], (0, 1026, 1080, 1080))

    def test_region_max_finds_a_bright_pixel(self):
        w = 40
        buf = bytearray(w * 10)
        self.assertEqual(checks.region_max(bytes(buf), w, 0, 0, 40, 10), 0)
        buf[5 * w + 7] = 200
        self.assertEqual(checks.region_max(bytes(buf), w, 0, 0, 40, 10), 200)
        self.assertEqual(checks.region_max(bytes(buf), w, 10, 0, 40, 10), 0)


class IdentityLogic(unittest.TestCase):
    def rows(self, **ident):
        return {"scenes": [{"id": i, "frames": 30, "frames_v1": 30, "frames_v2": 30, "identical": ok, "differing_frames": 0 if ok else 30}
                           for i, ok in ident.items()]}

    def test_only_the_changed_scene_may_differ(self):
        rows = by_id(checks.identity_checks("16x9", self.rows(a=True, b=False, c=True), ["b"]))
        self.assertTrue(rows["16x9.v2-identical"]["pass"])
        self.assertTrue(rows["16x9.v2-changed"]["pass"])

    def test_an_unaffected_scene_that_differs_fails(self):
        rows = by_id(checks.identity_checks("16x9", self.rows(a=False, b=False), ["b"]))
        self.assertFalse(rows["16x9.v2-identical"]["pass"])

    def test_a_revision_that_changed_nothing_fails(self):
        rows = by_id(checks.identity_checks("16x9", self.rows(a=True, b=True), ["b"]))
        self.assertFalse(rows["16x9.v2-changed"]["pass"])

    @unittest.skipUnless(HAVE_FFMPEG, "ffmpeg not installed")
    def test_framemd5_tells_identical_from_different(self):
        with tempfile.TemporaryDirectory() as t:
            t = Path(t)
            a, b = t / "a.mp4", t / "b.mp4"
            for dest, colour in ((a, "red"), (b, "blue")):
                subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c={colour}:s=64x64:r=30:d=2",
                                "-c:v", "libx264", "-pix_fmt", "yuv420p", str(dest)], check=True)
            same = checks.framemd5(a, 0, 30)
            self.assertEqual(len(same), 30)
            self.assertEqual(same, checks.framemd5(a, 0, 30))
            self.assertNotEqual(same, checks.framemd5(b, 0, 30))
            scenes = [{"id": "x", "start": 0.0, "dur": 1.0}, {"id": "y", "start": 1.0, "dur": 1.0}]
            rep = checks.identity_report(a, a, scenes, scenes)
            self.assertTrue(all(r["identical"] for r in rep["scenes"]))
            rep2 = checks.identity_report(a, b, scenes, scenes)
            self.assertFalse(any(r["identical"] for r in rep2["scenes"]))


class ReviewerNote(unittest.TestCase):
    NOTE = "Please change.\n```json\n[{\"kind\": \"approve\", \"set\": {\"headline\": \"Nothing goes out until a *person approves.*\", \"ring\": \"accent\"}}]\n```\n"

    def test_parse_note(self):
        ch = revise.parse_note(self.NOTE)
        self.assertEqual(ch[0]["kind"], "approve")
        self.assertEqual(ch[0]["set"]["ring"], "accent")

    def test_bad_notes_are_refused(self):
        for text in ("no json block", "```json\n{not json}\n```", "```json\n[]\n```",
                     "```json\n[{\"kind\": \"nope\", \"set\": {\"headline\": \"x\"}}]\n```",
                     "```json\n[{\"kind\": \"approve\", \"set\": {\"price\": \"$49\"}}]\n```",
                     "```json\n[{\"kind\": \"approve\", \"set\": {\"dur\": 3}}]\n```"):
            with self.assertRaises(revise.ReviseError, msg=text):
                revise.parse_note(text)

    def test_apply_touches_only_the_matching_scene_in_every_format(self):
        doc = plan.default_scenes()
        new, touched = revise.apply(doc, revise.parse_note(self.NOTE))
        self.assertEqual(sorted(touched), ["c03-approve", "s05-approve"])
        self.assertEqual(new["version"], "v2")
        self.assertEqual(doc["version"], "v1")   # the input is not mutated
        for aspect, fmt in new["formats"].items():
            for s0, s1 in zip(doc["formats"][aspect]["scenes"], fmt["scenes"]):
                if s0["id"] in touched:
                    self.assertNotEqual(plan.scene_hash(s0, aspect), plan.scene_hash(s1, aspect))
                else:
                    self.assertEqual(plan.scene_hash(s0, aspect), plan.scene_hash(s1, aspect), s0["id"])

    def test_a_note_that_changes_nothing_is_refused(self):
        doc = plan.default_scenes()
        same = [{"kind": "approve", "set": {"ring": "accent-alt"}}]
        with self.assertRaises(revise.ReviseError):
            revise.apply(doc, same)


@unittest.skipUnless((REAL / capture.CAPTURE_REL / "receipts.json").is_file(), "no capture in this checkout (assets are shared storage)")
class Fidelity(unittest.TestCase):
    def test_every_behaviour_maps_to_a_capture(self):
        ev = fidelity.evaluate()
        self.assertGreaterEqual(len(ev["states"]), 3)
        self.assertEqual(ev["behaviours_ok"], ev["behaviours_total"], [b for s in ev["states"] for b in s.get("behaviours", []) if not b["ok"]])
        for st in ev["states"]:
            self.assertTrue(st["receipt"] and st["files_match_receipt"])
        self.assertTrue(ev["build"])

    def test_a_missing_string_is_caught(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            src = REAL / capture.CAPTURE_REL
            dst = root / capture.CAPTURE_REL
            shutil.copytree(src, dst, ignore=shutil.ignore_patterns("hyperframes*", "mirror"))
            rec = json.loads((dst / "receipts.json").read_text())
            first = next(r for r in rec["receipts"] if r["state"] == "thread-open")
            (dst / first["dom_text"]).write_text("empty page")   # no longer matches the receipt hash or the strings
            ev = fidelity.evaluate(root)
            self.assertLess(ev["behaviours_ok"], ev["behaviours_total"])

    def test_pair_time_is_inside_the_scene(self):
        for dur in (4, 6, 8, 10):
            t = fidelity.pair_frame_time({"dur": dur})
            self.assertTrue(0 < t < dur)


@unittest.skipUnless(HAVE_FFMPEG, "ffmpeg not installed")
class FootageSwap(unittest.TestCase):
    def test_swap_normalises_every_aspect_and_records_state(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t).resolve()
            clip = root / "phone.mp4"
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=s=1280x720:r=24:d=6",
                            "-f", "lavfi", "-i", "sine=f=440:d=6", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", str(clip)], check=True)
            res = footage.swap(clip, kind="phone", rebuild=False, root=root)
            st = res["footage"]
            self.assertEqual(st["kind"], "phone")
            self.assertEqual(sorted(st["files"]), ["16x9", "1x1", "9x16"])
            for aspect, rel in st["files"].items():
                info = checks.probe(root / rel)
                v = next(s for s in info["streams"] if s["codec_type"] == "video")
                self.assertEqual((v["width"], v["height"]), checks.ASPECT_SIZE[aspect])
                self.assertEqual(v["r_frame_rate"], "30/1")
                self.assertFalse(any(s["codec_type"] == "audio" for s in info["streams"]), "footage is stored silent")
            state = plan.footage_state(root)
            self.assertEqual(state["source_sha256"], st["source_sha256"])
            doc = plan.default_scenes(root)
            for aspect, fmt in doc["formats"].items():
                self.assertEqual(fmt["scenes"][0]["footage"]["kind"], "phone")
                self.assertEqual(fmt["scenes"][0]["footage"]["files"][aspect], st["files"][aspect])
            self.assertTrue(footage.clear(root) in (True, None, False))
            self.assertIsNone(plan.footage_state(root))

    def test_swap_refuses_short_clips_bad_kind_and_missing_files(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t).resolve()
            short = root / "short.mp4"
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=s=1280x720:r=30:d=2",
                            "-c:v", "libx264", "-pix_fmt", "yuv420p", str(short)], check=True)
            with self.assertRaises(footage.FootageError):
                footage.swap(short, rebuild=False, root=root)
            with self.assertRaises(footage.FootageError):
                footage.swap(short, kind="stock", rebuild=False, root=root)
            with self.assertRaises(footage.FootageError):
                footage.swap(root / "missing.mp4", rebuild=False, root=root)


class Labels(unittest.TestCase):
    def test_every_scene_html_carries_the_simplified_label(self):
        tpl = plan.load_template()
        brand = plan.load_brand()
        flags = plan.flags_of(brand)
        for aspect, fmt in plan.default_scenes()["formats"].items():
            for s in fmt["scenes"]:
                html = tpl.scene_html(s, aspect, brand, flags)
                self.assertIn("SIMPLIFIED RECREATION", html, f"{aspect}/{s['id']}")
                self.assertIn("INVENTED BUSINESS", html)


if __name__ == "__main__":
    unittest.main()

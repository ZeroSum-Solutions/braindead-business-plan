"""The UX audit's movement and sound checks on made-up motion logs. No browser, no ffmpeg."""
import json
import os
import sys
import tempfile
import types
import unittest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for p in (HERE, os.path.join(os.path.dirname(HERE), "capture"), os.path.join(os.path.dirname(HERE), "ui-audit")):
    sys.path.insert(0, p)
from zs_capture import Missing, capture  # noqa: E402
from zs_ui.report import markdown  # noqa: E402
from zs_ux import audit as au  # noqa: E402
from zs_ux import checks as ck  # noqa: E402

A = "https://z.example/"


def anim(**kw):
    return dict({"kind": "animation", "name": "slide", "el": "div.hero", "ms": 300, "delay": 0, "loops": 1, "easing": "ease", "props": ["transform"],
                 "area": 90000, "at": 4000}, **kw)


def log(**kw):
    return dict({"animations": [], "peak_running": 0, "shifts": [], "cls": 0, "media_started": [], "audio_contexts": 0, "watched_ms": 9000,
                 "clip": None, "recorded": False, "clip_still_seconds": 3, "reduced": {"animations": []}}, **kw)


def run(check_id, m, *a):
    return next(c for c in ck.CHECKS if c["id"] == check_id)["fn"](m, *a)


class Checks(unittest.TestCase):
    def test_a_calm_page_passes_everything_that_can_run(self):
        for c in ck.CHECKS:
            if not c.get("needs_clip"):
                self.assertEqual(c["fn"](log()), [], c["id"])

    def test_layout_jumps_have_two_levels_and_never_count_twice(self):
        small = log(cls=0.15, shifts=[{"t": 1200, "v": 0.15, "el": "img.hero"}])
        big = log(cls=0.4, shifts=[{"t": 1200, "v": 0.4, "el": "div.banner"}])
        self.assertEqual((len(run("layout-jumps", small)), run("big-layout-jumps", small)), (1, []))
        self.assertEqual((run("layout-jumps", big), len(run("big-layout-jumps", big))), ([], 1))
        self.assertIn("div.banner", run("big-layout-jumps", big)[0]["sel"])

    def test_endless_motion_spares_a_small_loader_and_scroll_driven_motion(self):
        self.assertTrue(run("endless-motion", log(animations=[anim(loops="forever", ms=4000)])))
        self.assertEqual(run("endless-motion", log(animations=[anim(loops="forever", ms=800, area=1600)])), [], "a spinner")
        self.assertEqual(run("endless-motion", log(animations=[anim(loops="forever", ms=None)])), [], "moves only when the visitor scrolls")

    def test_slow_and_layout_animations(self):
        self.assertTrue(run("slow-transitions", log(animations=[anim(kind="transition", name="opacity", ms=900, props=["opacity"])])))
        self.assertEqual(run("slow-transitions", log(animations=[anim(kind="animation", ms=900)])), [], "an entrance animation is not a response")
        self.assertIn("height", run("layout-animated", log(animations=[anim(props=["height", "opacity"])]))[0]["detail"])

    def test_reduced_motion(self):
        still_moving = log(reduced={"animations": [anim(ms=600)]})
        self.assertTrue(run("reduced-motion", still_moving))
        self.assertEqual(run("reduced-motion", log(reduced={"animations": [anim(ms=300, props=["opacity"])]})), [], "a fade is the right substitute")
        with self.assertRaises(LookupError):
            run("reduced-motion", log(reduced={"error": "timeout"}))
        with self.assertRaises(LookupError):
            run("reduced-motion", log(reduced=None))

    def test_sound(self):
        loud = {"tag": "video", "el": "video.hero", "muted": False, "volume": 1, "controls": False, "loop": True, "src": "x.mp4", "at": 900}
        self.assertTrue(run("sound-by-itself", log(media_started=[loud])))
        self.assertEqual(run("sound-by-itself", log(media_started=[dict(loud, muted=True)])), [])
        self.assertTrue(run("loop-without-stop", log(media_started=[dict(loud, muted=True)])))
        self.assertEqual(run("loop-without-stop", log(media_started=[dict(loud, controls=True)])), [])

    def test_flash_counting(self):
        steady = [200] * 90
        self.assertEqual(ck.count_flashes(steady), 0)
        loading = [255] * 10 + [40] * 80   # a white page that turns dark once is one change, not a flash
        self.assertEqual(ck.count_flashes(loading), 0)
        strobe = [255 if (i // 3) % 2 == 0 else 30 for i in range(60)]   # 5 flashes a second
        self.assertGreater(ck.count_flashes(strobe), 3)
        slow = [255 if (i // 15) % 2 == 0 else 30 for i in range(90)]   # once a second
        self.assertLessEqual(ck.count_flashes(slow), 3)
        self.assertEqual(ck.count_flashes([200, 190, 205, 195] * 20), 0, "small flicker under 10% is not a flash")

    def test_flashing_needs_a_clip_and_is_a_safety_risk(self):
        with self.assertRaises(LookupError):
            run("flashing", log(), None)
        with tempfile.NamedTemporaryFile(suffix=".webm") as f:
            strobe = bytes(v for i in range(60) for v in [255 if (i // 3) % 2 == 0 else 30] * 256)
            self.assertTrue(ck.flashes(log(), f.name, run=lambda: strobe))
            self.assertEqual(ck.flashes(log(), f.name, run=lambda: bytes([200] * 256 * 60)), [])
        self.assertEqual(next(c for c in ck.CHECKS if c["id"] == "flashing")["risk"]["kind"], "safety")


def browser(logs):
    def br(job):
        pages = []
        for url in job["pages"]:
            d = os.path.join(job["out"], job["slugs"][url])
            os.makedirs(d, exist_ok=True)
            views = []
            for name, size in job["viewports"].items():
                v = {"viewport": name, "size": size, "requested": url, "final_url": url, "status": 200, "timing": {"ttfb": 1}}
                for need in ("rendered", "layout", "motion"):
                    rel = f"{job['slugs'][url]}/{need}-{name}.{'html' if need == 'rendered' else 'json'}"
                    with open(os.path.join(job["out"], rel), "w") as f:
                        f.write("<html></html>" if need == "rendered" else json.dumps(logs[name] if need == "motion" else {"elements": []}))
                    v[need] = rel
                views.append(v)
            pages.append({"url": url, "views": views})
        return types.SimpleNamespace(stdout=json.dumps({"pages": pages, "stats": {"page_loads": 3, "requests": 1, "bytes": 1, "blocked_writes": 0, "seconds": 1}}), stderr="")
    return br


class Audit(unittest.TestCase):
    def audit(self, logs, audits=("ux",)):
        with tempfile.TemporaryDirectory() as out:
            return au.run(capture([A], list(audits), out=out, run=browser(logs)))

    def test_no_clip_means_flashing_is_not_checked_never_passed(self):
        a = self.audit({"phone": log(), "desktop": log()})
        self.assertEqual([n["id"] for n in a["not_checked"]], ["flashing"])
        self.assertNotIn("flashing", [p["id"] for p in a["passed"]])
        self.assertEqual(a["score"], 100)
        self.assertIn("Not checked: Nothing on the page flashes (no clip of this page was recorded)", markdown(a, "UX"))

    def test_findings_score_and_carry_their_risk_and_links(self):
        phone = log(cls=0.4, shifts=[{"t": 900, "v": 0.4, "el": "div.banner"}], reduced={"animations": [anim(ms=600)]})
        a = self.audit({"phone": phone, "desktop": log(media_started=[{"tag": "video", "el": "video", "muted": False, "volume": 1, "controls": True, "loop": False, "src": "x", "at": 5}])})
        self.assertEqual([f["id"] for f in a["findings"]], ["big-layout-jumps", "reduced-motion", "sound-by-itself"])
        self.assertEqual(a["score"], 100 - 10 - 5 - 5)
        self.assertEqual(a["findings"][1]["also"], ["a11y"])
        self.assertEqual(a["findings"][0]["sizes"], ["phone"])
        self.assertIn("nothing was clicked", a["limits"][0])
        self.assertTrue(any("walked through step by step" in x for x in a["person_checks"]))

    def test_a_capture_without_motion_is_refused(self):
        with tempfile.TemporaryDirectory() as out:
            cap = capture([A], ["ui"], out=out, run=browser({"phone": log(), "tablet": log(), "desktop": log()}))
            for pg in cap.pages.values():
                for v in pg["views"].values():
                    v.pop("motion", None)
            with self.assertRaises(Missing):
                au.run(cap)


if __name__ == "__main__":
    unittest.main()

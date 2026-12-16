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
            if not c.get("needs_clip") and c.get("data") != "journeys":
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


def walk(**over):
    base = {"menu": {"applies": True, "ok": True, "ms": 110, "toggle": {"name": "Menu", "sel": "header > button", "hasName": True, "expanded": "false"}, "says_open": True, "escape_closes": True, "detail": "opens 5 more links"},
            "action": {"applies": True, "ok": True, "ms": 240, "button": {"name": "See the mugs", "sel": "main > a"}, "outcome": "new-page", "url": A + "shop", "status": 200, "detail": "opens the shop"},
            "back": {"applies": True, "ok": True, "detail": "Back returns to the page"},
            "contact": {"applies": True, "ok": True, "ms": 130, "steps": 1, "link": {"name": "Contact", "href": A + "contact", "where": "menu", "external": False}, "url": A + "contact", "there": {"form": True}, "detail": "in the menu"},
            "offer": {"applies": True, "ok": True, "ms": 120, "steps": 1, "link": {"name": "Shop", "href": A + "shop", "where": "menu", "external": False}, "url": A + "shop", "there": {"prices": 12, "next_steps": ["Add to cart"]}, "detail": "in the menu"},
            "form": {"applies": True, "ok": True, "field": {"sel": "form > input"}, "told_while_typing": True, "detail": "says the email is wrong"},
            "notfound": {"applies": True, "ok": True, "status": 404, "says_so": True, "way_back": True, "detail": "says the page is missing"}}
    for k, v in over.items():
        base[k] = dict(base[k], **v) if isinstance(v, dict) else v
    return {"viewport": "phone", "entry": A, "journeys": [dict(v, id=k) for k, v in base.items() if v is not None]}


GOOD_WALK = walk()


def jrun(check_id, w):
    return next(c for c in ck.CHECKS if c["id"] == check_id)["fn"](w)


class Journeys(unittest.TestCase):
    def test_a_site_that_works_passes_every_walkthrough_check(self):
        for c in ck.JOURNEY_CHECKS:
            self.assertEqual(c["fn"](GOOD_WALK), [], c["id"])

    def test_each_journey_fails_its_own_check(self):
        cases = {"menu-opens": walk(menu={"ok": False, "detail": "pressing Menu showed no new links"}),
                 "menu-button-named": walk(menu={"toggle": {"name": "", "sel": "header > button", "hasName": False, "expanded": "false"}}),
                 "menu-says-open": walk(menu={"says_open": False}), "menu-escape": walk(menu={"escape_closes": False}),
                 "action-works": walk(action={"ok": False, "outcome": "nothing", "detail": "pressing it did nothing a visitor could see"}),
                 "back-works": walk(back={"ok": False, "detail": "Back returns to a blank page"}),
                 "contact-findable": walk(contact={"ok": False, "url": None, "detail": "no link for it was found"}),
                 "contact-arrives": walk(contact={"there": {}}), "offer-findable": walk(offer={"ok": None, "url": None, "detail": "no link for it was found"}),
                 "offer-next-step": walk(offer={"there": {"prices": 3, "next_steps": []}}), "slow-to-respond": walk(action={"ms": 4200}),
                 "form-feedback": walk(form={"ok": False, "detail": "a wrong email is accepted without a word"}),
                 "notfound-status": walk(notfound={"status": 200, "ok": False, "detail": "a wrong address answers 200"}),
                 "notfound-helps": walk(notfound={"ok": False, "way_back": False, "detail": "offers no link back"})}
        self.assertEqual(set(cases), {c["id"] for c in ck.JOURNEY_CHECKS}, "every walkthrough check has a failing case")
        for cid, w in cases.items():
            self.assertTrue(jrun(cid, w), cid)

    def test_a_new_page_gets_longer_than_a_change_on_the_page(self):
        self.assertEqual(jrun("slow-to-respond", walk(action={"ms": 2400})), [], "2.4 s to open a new page is not slow")
        self.assertTrue(jrun("slow-to-respond", walk(menu={"ms": 1400})), "1.4 s for a menu to open is")

    def test_what_does_not_apply_or_did_not_run_is_never_passed(self):
        for cid, w in (("menu-opens", walk(menu={"applies": False, "detail": "the menu is already showing (13 links)"})),
                       ("form-feedback", walk(form={"applies": False, "detail": "no form that asks for an email was found"})),
                       ("action-works", walk(action={"applies": None, "error": "Navigation timeout"})), ("contact-findable", walk(contact=None)),
                       ("menu-escape", walk(menu={"ok": False})), ("notfound-helps", walk(notfound={"status": 200, "ok": False}))):
            with self.assertRaises(LookupError, msg=cid):
                jrun(cid, w)

    def test_an_external_contact_link_counts_as_found_but_its_page_is_not_judged(self):
        w = walk(contact={"link": {"name": "Book a call", "href": "https://cal.com/z", "where": "menu", "external": True}, "url": None, "there": None})
        self.assertEqual(jrun("contact-findable", w), [])
        with self.assertRaises(LookupError):
            jrun("contact-arrives", w)


def browser(logs, walks=None):
    def br(job):
        pages = []
        for url in job["pages"]:
            d = os.path.join(job["out"], job["slugs"][url])
            os.makedirs(d, exist_ok=True)
            views = []
            for name, size in job["viewports"].items():
                v = {"viewport": name, "size": size, "requested": url, "final_url": url, "status": 200, "timing": {"ttfb": 1}}
                for need in ("rendered", "layout", "motion", "journeys"):
                    rel = f"{job['slugs'][url]}/{need}-{name}.{'html' if need == 'rendered' else 'json'}"
                    with open(os.path.join(job["out"], rel), "w") as f:
                        f.write("<html></html>" if need == "rendered" else json.dumps(logs[name] if need == "motion" else (walks or {}).get(name, GOOD_WALK) if need == "journeys" else {"elements": []}))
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
        self.assertEqual(a["checks_run"], len(ck.CHECKS) - 1)
        self.assertEqual([j["id"] for j in a["walkthrough"]["phone"]], ["menu", "action", "back", "contact", "offer", "form", "notfound"])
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
        self.assertIn("nothing was sent, bought or booked", a["limits"][1])
        self.assertTrue(any("never send anything on a live site" in x for x in a["person_checks"]))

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


class CoolFactor(unittest.TestCase):
    """A second score, apart from "does it work" (Alex, 2026-12-16): a plain site that works well scores high on
    function and low here, and loses nothing for it."""

    def layout(self, **craft):
        base = {"gradients": 0, "shadows": 0, "blurs": 0, "blends": 0, "clips": 0, "canvases": 0, "webgl": 0, "videos": 0, "background_videos": 0, "svgs": 0,
                "images": 0, "interactive": 10, "responds": 0, "hero_media": 0, "hero_kind": "", "text_gradients": 0}
        return {"craft": dict(base, **craft), "body_style": {"size": 16, "family": "Arial"},
                "elements": [{"kind": "heading", "style": {"family": "Arial", "size": 32}}]}

    def test_a_plain_site_scores_low_and_gets_ideas_not_faults(self):
        from zs_ux import cool
        c = cool.score(log(), self.layout())
        self.assertEqual((c["score"], c["band"], c["harm"]), (0, "Plain", []))
        self.assertTrue(any("Nothing moves" in i for i in c["ideas"]))
        self.assertEqual([p["name"] for p in c["parts"]], ["Movement", "Response to touch", "Imagery", "Depth and texture", "Character"])

    def test_a_site_with_craft_scores_high(self):
        from zs_ux import cool
        m = log(animations=[anim(name=f"in{i}", at=3000 + i * 400) for i in range(8)] + [anim(name="scrolly", ms=None)], parallax_count=2, smooth_scroll=True, libraries=["GSAP"])
        lay = self.layout(gradients=4, shadows=6, blurs=1, clips=1, videos=1, images=9, svgs=3, responds=10, hero_media=0.45, hero_kind="video")
        lay["elements"] = [{"kind": "heading", "style": {"family": "Canela", "size": 96}}]
        c = cool.score(m, lay, {"accent_families": ["blue"]})
        self.assertGreaterEqual(c["score"], 80)
        self.assertEqual(c["band"], "Striking")
        self.assertTrue(any("parallax" in s for p in c["parts"] for s in p["seen"]))

    def test_cool_that_hurts_people_is_taken_back_off(self):
        from zs_ux import cool
        m = log(animations=[anim(name=f"in{i}", at=3000) for i in range(8)], smooth_scroll=True)
        clean = cool.score(m, self.layout(gradients=2, shadows=2, responds=10))
        hurt = cool.score(m, self.layout(gradients=2, shadows=2, responds=10), None, ["flashing", "reduced-motion"])
        self.assertEqual(hurt["score"], max(0, clean["score"] - 38))
        self.assertEqual(hurt["before_harm"], clean["score"])
        self.assertEqual([h["id"] for h in hurt["harm"]], ["flashing", "reduced-motion"])

    def test_it_never_changes_the_audit_score_and_an_old_capture_says_not_measured(self):
        from zs_ux import cool
        with self.assertRaises(LookupError):
            cool.score(log(), {"elements": []})
        with tempfile.TemporaryDirectory() as out:
            a = au.run(capture([A], ["ux"], out=out, run=browser({"phone": log(), "desktop": log()})))
        self.assertEqual(a["score"], 100)
        self.assertIn("not_measured", a["cool"])

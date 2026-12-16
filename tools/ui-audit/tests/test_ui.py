"""The UI audit on made-up layouts: each check fails on what it should and passes on a sound page. No browser."""
import json
import os
import sys
import tempfile
import types
import unittest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "capture"))
from zs_capture import Missing, capture  # noqa: E402
from zs_ui import audit as au  # noqa: E402
from zs_ui import checks as ck  # noqa: E402
from zs_ui.report import markdown  # noqa: E402

A = "https://z.example/"
INK, PAPER = "rgb(20, 20, 20)", "rgb(255, 255, 255)"


def el(kind, rect, text="Some words", **kw):
    style = {"size": 16, "family": "Inter", "weight": "400", "line": 24, "color": INK, "bg": {"color": PAPER}, "align": "start",
             "transform": "none", "radius": "0px", "border": "", "ownbg": "", "pad": [0, 0], "decoration": "none", "cursor": "auto"}
    style.update(kw.pop("style", {}))
    return dict({"kind": kind, "tag": {"link": "a", "button": "button", "heading": "h1", "image": "img", "field": "input"}.get(kind, "p"),
                 "sel": f"main > {kind}", "rect": list(rect), "text": text, "chars": len(text), "style": style}, **kw)


def page(size=(1440, 900), elements=None, **kw):
    w, h = size
    base = [el("nav", (0, 0, w, 60), ""), el("link", (20, 20, 80, 44), "Z Studio", href=A, **{"in": "nav"}),
            el("heading", (20, 100, 400, 60), "Mugs made by hand", level=1, style={"size": 48}),
            el("button", (20, 200, 180, 48), "See the mugs", **{"in": "body"}, style={"ownbg": INK, "color": PAPER, "bg": {"color": INK}}),
            el("text", (20, 300, min(w - 40, 640), 120), "Each mug is thrown, trimmed and glazed by one person in a small studio. " * 3)]
    return dict({"url": A, "title": "Z", "lang": "en", "viewport": [w, h], "viewport_meta": "width=device-width, initial-scale=1",
                 "doc": {"width": w, "height": 3000, "client_width": w}, "elements": base + (elements or []), "elements_skipped": 0, "fixed": []}, **kw)


def run(check_id, layout):
    return next(c for c in ck.CHECKS if c["id"] == check_id)["fn"](layout)


class Registry(unittest.TestCase):
    def test_every_check_is_complete_and_unique(self):
        ids = [c["id"] for c in ck.CHECKS]
        self.assertEqual(len(ids), len(set(ids)))
        for c in ck.CHECKS:
            self.assertIn(c["lens"], ("human", "agent", "both"), c["id"])
            self.assertIn(c["severity"], au.WEIGHT, c["id"])
            self.assertTrue(c["sizes"] and set(c["sizes"]) <= set(ck.ALL), c["id"])
            self.assertTrue(set(c["also"]) <= set(au.ALSO_NOTE), c["id"])
            for k in ("area", "title", "why", "fix", "src"):
                self.assertTrue(c[k].strip(), (c["id"], k))

    def test_a_sound_page_passes_every_check_at_every_size(self):
        for size in ((390, 844), (820, 1180), (1440, 900)):
            for c in ck.CHECKS:
                self.assertEqual(c["fn"](page(size)), [], (c["id"], size))

    def test_both_readers_are_covered(self):
        lenses = {c["lens"] for c in ck.CHECKS}
        self.assertEqual(lenses, {"human", "agent", "both"})


class Checks(unittest.TestCase):
    def test_contrast(self):
        self.assertAlmostEqual(ck.contrast("rgb(0,0,0)", "rgb(255,255,255)"), 21, 0)
        self.assertIsNone(ck.contrast("red", "rgb(0,0,0)"))
        self.assertTrue(run("low-contrast", page(elements=[el("text", (0, 500, 300, 20), "Pale", style={"color": "rgb(170, 170, 170)"})])))
        big = el("heading", (0, 500, 300, 40), "Big pale", level=2, style={"color": "rgb(140, 140, 140)", "size": 30})
        self.assertEqual(run("low-contrast", page(elements=[big])), [], "large text needs 3:1 only")
        on_photo = el("text", (0, 500, 300, 20), "On a photo", style={"color": PAPER, "bg": {"image": True}})
        self.assertEqual(run("low-contrast", page(elements=[on_photo])), [], "not measurable: listed for a person, not failed")
        half = el("text", (0, 500, 300, 20), "See-through", style={"color": "rgba(20, 20, 20, 0.3)"})
        self.assertTrue(run("low-contrast", page(elements=[half])), "a see-through colour is blended first")

    def test_sideways_scroll_names_what_sticks_out(self):
        wide = el("image", (0, 400, 600, 200), "", natural=[1200, 400], alt="x", sized=True, fit="cover", src="a.jpg")
        got = run("sideways-scroll", page((390, 844), elements=[wide], doc={"width": 600, "height": 3000, "client_width": 390}))
        self.assertIn("210 px past the screen edge", got[0]["detail"])

    def test_tap_targets_follow_the_spacing_exception(self):
        lone = el("link", (20, 700, 120, 20), "Alone", **{"in": "footer"})
        self.assertEqual(run("tap-too-small", page((390, 844), elements=[lone])), [], "small but with clear space around it")
        self.assertEqual(len(run("tap-small", page((390, 844), elements=[lone]))), 1)
        stack = [el("link", (20, 700 + i * 22, 120, 20), f"Link {i}", **{"in": "footer"}) for i in range(3)]
        self.assertEqual(len(run("tap-too-small", page((390, 844), elements=stack))), 3)
        self.assertEqual(run("tap-small", page((390, 844), elements=stack)), [], "counted once, in the stronger check")

    def test_first_screen(self):
        p = page((390, 844))
        p["elements"] = [e for e in p["elements"] if e["kind"] not in ("heading", "button")] + [el("heading", (20, 1200, 300, 40), "Later", level=1)]
        self.assertTrue(run("heading-first-screen", p))
        self.assertTrue(run("action-first-screen", p))

    def test_forms(self):
        f = el("field", (20, 600, 300, 44), "", type="text", name="email", label="", placeholder="Your email", autocomplete="", inputmode="")
        p = page((390, 844), elements=[f])
        self.assertIn("disappears", run("placeholder-labels", p)[0]["detail"])
        self.assertIn("email", run("wrong-keyboard", p)[0]["detail"])
        self.assertTrue(run("no-autofill", page(elements=[f])))
        ok = dict(f, type="email", label="Email", autocomplete="email")
        self.assertEqual([run(i, page((390, 844), elements=[ok])) for i in ("placeholder-labels", "wrong-keyboard", "no-autofill")], [[], [], []])

    def test_pictures(self):
        squashed = el("image", (0, 500, 400, 100), "", natural=[400, 400], alt="mug", sized=True, fit="fill", src="a.jpg")
        self.assertTrue(run("stretched-images", page(elements=[squashed])))
        self.assertEqual(run("stretched-images", page(elements=[dict(squashed, fit="cover")])), [], "cropped, not stretched")
        soft = el("image", (0, 500, 380, 380), "", natural=[300, 300], alt="mug", sized=True, fit="cover", src="a.jpg")
        self.assertTrue(run("blurry-images", page((390, 844), elements=[soft])))
        self.assertTrue(run("no-alt", page(elements=[dict(soft, alt=None)])))
        self.assertEqual(run("no-alt", page(elements=[dict(soft, alt="")])), [], "an empty alt marks decoration")

    def test_labels_and_headings(self):
        self.assertTrue(run("vague-labels", page(elements=[el("link", (0, 500, 90, 44), "Click here", href=A + "x", **{"in": "body"})])))
        self.assertTrue(run("unnamed-controls", page(elements=[el("button", (0, 500, 44, 44), "", **{"in": "body"})])))
        two = [el("link", (0, 500, 90, 44), "Shop", href=A + "a", **{"in": "body"}), el("link", (0, 560, 90, 44), "Shop", href=A + "b", **{"in": "body"})]
        self.assertIn("2 different pages", run("same-words-different-places", page(elements=two))[0]["detail"])
        bigger = el("heading", (0, 500, 300, 80), "Louder", level=2, style={"size": 64})
        self.assertIn("bigger than every h1", run("heading-order", page(elements=[bigger]))[0]["detail"])


def fake_capture(layouts, out):
    """A capture folder holding the given {size: layout}, made through zs_capture with a stand-in browser."""
    def br(job):
        pages = []
        for url in job["pages"]:
            d = os.path.join(job["out"], job["slugs"][url])
            os.makedirs(d, exist_ok=True)
            views = []
            for name, size in job["viewports"].items():
                v = {"viewport": name, "size": size, "requested": url, "final_url": url, "status": 200, "timing": {"ttfb": 1}}
                for need in ("rendered", "layout"):
                    rel = f"{job['slugs'][url]}/{need}-{name}.{'json' if need == 'layout' else 'html'}"
                    with open(os.path.join(job["out"], rel), "w") as f:
                        f.write(json.dumps(layouts[name]) if need == "layout" else "<html></html>")
                    v[need] = rel
                v["screenshots"] = {"fold": "f.png", "full": f"{job['slugs'][url]}/full-{name}.png"}
                views.append(v)
            pages.append({"url": url, "views": views})
        return types.SimpleNamespace(stdout=json.dumps({"pages": pages, "stats": {"page_loads": 3, "requests": 1, "bytes": 1, "blocked_writes": 0, "seconds": 1}}), stderr="")
    return br


class Audit(unittest.TestCase):
    def audit(self, layouts, audits=("ui",)):
        with tempfile.TemporaryDirectory() as out:
            cap = capture([A], list(audits), out=out, run=fake_capture(layouts, out))
            return au.run(cap)

    def sound(self):
        return {"phone": page((390, 844)), "tablet": page((820, 1180)), "desktop": page((1440, 900))}

    def test_a_sound_site_scores_100_and_says_what_a_person_must_still_check(self):
        a = self.audit(self.sound())
        self.assertEqual((a["score"], a["findings"], a["not_checked"]), (100, [], []))
        self.assertEqual(a["checks_run"], len(ck.CHECKS))
        self.assertTrue(a["person_checks"])
        self.assertIn("What a person still has to look at", markdown(a))

    def test_findings_are_scored_ordered_and_linked_to_the_other_audits(self):
        lay = self.sound()
        lay["phone"]["elements"].append(el("text", (0, 500, 300, 20), "Pale", style={"color": "rgb(170, 170, 170)"}))
        lay["desktop"]["elements"].append(el("link", (0, 500, 90, 44), "Click here", href=A + "x", **{"in": "body"}, style={"decoration": "underline"}))
        a = self.audit(lay)
        self.assertEqual([f["id"] for f in a["findings"]], ["low-contrast", "vague-labels"], "the costliest first")
        self.assertEqual(a["score"], 100 - 10 - 5)
        con = a["findings"][0]
        self.assertEqual((con["also"], con["sizes"], con["examples"][0]["size"]), (["a11y"], ["phone"], "phone"))
        self.assertIn("accessibility audit too", con["also_notes"][0])
        self.assertTrue(con["examples"][0]["screenshot"].endswith("full-phone.png"))
        md = markdown(a)
        for want in ("Score: 85 of 100 (Good)", "## Highlights", "Also an accessibility issue", "Also matters to search and AI assistants", "Needs fixing: Text stands out"):
            self.assertIn(want, md)

    def test_a_check_that_cannot_run_is_not_checked_never_passed(self):
        lay = self.sound()
        for l in lay.values():
            del l["viewport_meta"]
            l["doc"] = {}
        a = self.audit(lay)
        ids = {n["id"] for n in a["not_checked"]}
        self.assertIn("sideways-scroll", ids)
        self.assertNotIn("sideways-scroll", {p["id"] for p in a["passed"]})
        self.assertIn("Not checked: Nothing spills past the edge", markdown(a))

    def test_a_capture_without_what_ui_needs_is_refused(self):
        with tempfile.TemporaryDirectory() as out:
            cap = capture([A], ["policies"], out=out, run=fake_capture(self.sound(), out))
            with self.assertRaises(Missing):
                au.run(cap)

    def test_a_page_too_big_to_measure_whole_is_said_so(self):
        lay = self.sound()
        lay["desktop"]["elements_skipped"] = 40
        self.assertIn("was not checked", self.audit(lay)["limits"][0])


if __name__ == "__main__":
    unittest.main()

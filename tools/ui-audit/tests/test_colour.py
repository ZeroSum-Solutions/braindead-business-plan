"""Colour: the measured palette, the scored colour checks, the unscored opportunities, and contrast confirmed on
the picture. Also what the Stripe run taught: decoration, inline links and picture-named controls. No browser."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tests.test_ui import INK, PAPER, el, page, run  # noqa: E402
from zs_ui import checks as ck  # noqa: E402
from zs_ui import colour, pixels  # noqa: E402

ACCENT = "rgb(96, 80, 255)"


class Palette(unittest.TestCase):
    def test_families(self):
        self.assertEqual([colour.family(colour.rgb(c)) for c in ("rgb(20,20,20)", "rgb(250,250,250)", "rgb(128,128,128)", "rgb(220,30,30)", "rgb(30,90,220)", "rgb(40,160,70)")],
                         ["neutral", "neutral", "neutral", "red", "blue", "green"])

    def test_palette_measures_designed_colours_and_leaves_decoration_out(self):
        mock = el("text", (0, 900, 400, 400), "Fake app label", style={"color": "rgb(220, 30, 30)"}, decor=True)
        p = colour.palette(page(elements=[el("button", (20, 500, 200, 48), "Buy", style={"ownbg": ACCENT, "color": PAPER}), mock]))
        self.assertEqual(p["accent_families"], ["blue"], "the red label is inside a decorative mock-up")
        self.assertGreater(p["neutral_share"], 0.8)
        self.assertEqual(p["colours"][0]["hex"], "#ffffff")

    def test_simulation_keeps_greys_and_collapses_red_and_green(self):
        grey = colour.simulate((120, 120, 120, 1), "deutan")
        self.assertTrue(all(abs(v - 120) < 3 for v in grey[:3]))
        red, green = colour.simulate((200, 40, 40, 1), "deutan"), colour.simulate((60, 140, 40, 1), "deutan")
        self.assertLess(colour.ratio(red, green), 1.6, "red and green of similar lightness look alike")


class ColourChecks(unittest.TestCase):
    def test_a_button_that_blends_in(self):
        pale = el("button", (20, 500, 200, 48), "Send", **{"in": "body"}, style={"ownbg": "rgb(238, 238, 238)", "color": INK})
        self.assertIn("3:1", run("button-blends-in", page(elements=[pale]))[0]["detail"])
        self.assertEqual(run("button-blends-in", page(elements=[dict(pale, style=dict(pale["style"], border="rgb(20, 20, 20)"))])), [], "a border marks the edge")

    def test_colours_that_look_alike_to_colour_blind_visitors(self):
        pair = [el("text", (0, 500 + i * 40, 300, 20), w, style={"color": c}) for i, (w, c) in enumerate((("In stock", "rgb(60, 140, 40)"), ("Sold out", "rgb(200, 40, 40)")))]
        got = run("alike-to-colour-blind", page(elements=pair))
        self.assertIn("look almost the same", got[0]["detail"])
        blue = [pair[0], el("text", (0, 600, 300, 20), "Info", style={"color": "rgb(30, 90, 220)"})]
        self.assertEqual(run("alike-to-colour-blind", page(elements=blue)), [], "green and blue stay apart")
        self.assertEqual(run("alike-to-colour-blind", page()), [])

    def test_competing_accents(self):
        many = [el("link", (0, 500 + i * 50, 90, 44), f"Link {i}", href=f"https://z.example/{i}", **{"in": "body"}, style={"color": c, "decoration": "underline"})
                for i, c in enumerate(("rgb(220,30,30)", "rgb(30,90,220)", "rgb(40,160,70)", "rgb(230,130,20)")) for _ in (0, 1)]
        self.assertIn("4 colour families", run("competing-accents", page(elements=many))[0]["detail"])


class Opportunities(unittest.TestCase):
    def ids(self, layout):
        return [o["id"] for o in colour.opportunities(layout)]

    def test_no_accent_and_unexpected_pop(self):
        self.assertEqual(self.ids(page()), ["no-accent"])
        one = page(elements=[el("button", (20, 500, 200, 48), "Buy", style={"ownbg": ACCENT, "color": PAPER}), el("link", (20, 600, 90, 44), "More", style={"color": ACCENT})])
        self.assertEqual(self.ids(one), ["unexpected-pop"])
        o = colour.opportunities(one)[0]
        self.assertIn("rule of thumb", o["idea"])
        self.assertEqual(o["guide"], "unexpected-pop")

    def test_every_opportunity_names_an_entry_in_the_guide(self):
        with open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "colour-guide.md")) as f:
            guide = f.read()
        for src in ("one-accent", "unexpected-pop", "sixty-thirty-ten", "avoid-pure-extremes", "non-text-contrast", "colour-blind-simulation"):
            self.assertIn("### " + src, guide)


class Pixels(unittest.TestCase):
    HIT = {"sel": "h1", "text": "Headline", "rect": [0, 0, 200, 40], "detail": "contrast 2.4:1, needs 3:1"}

    def raw(self, bg, fg, share=0.2, n=64 * 32):
        k = int(n * share)
        return bytes(list(fg) * k + list(bg) * (n - k))

    def test_a_style_finding_is_cleared_when_the_picture_shows_enough_contrast(self):
        dark_photo = self.raw((20, 30, 60), (255, 255, 255))   # white text on what is really a dark picture
        confirmed, cleared, unseen = pixels.confirm_low_contrast([self.HIT], "x.png", [1440, 900], run=lambda: dark_photo)
        self.assertEqual((confirmed, len(cleared), unseen), ([], 1, []))

    def test_a_real_failure_is_confirmed_with_what_the_picture_showed(self):
        pale = self.raw((255, 255, 255), (200, 200, 200))
        confirmed, cleared, unseen = pixels.confirm_low_contrast([self.HIT], "x.png", [1440, 900], run=lambda: pale)
        self.assertEqual((cleared, unseen), ([], []))
        self.assertIn("on the page as drawn", confirmed[0]["detail"])

    def test_what_cannot_be_read_is_kept_and_says_so(self):
        confirmed, cleared, unseen = pixels.confirm_low_contrast([self.HIT], None, [1440, 900])
        self.assertIn("not confirmed on the picture", confirmed[0]["detail"])
        flat = bytes([255, 255, 255] * 64 * 32)   # nothing but background where the text should be
        self.assertEqual([len(x) for x in pixels.confirm_low_contrast([self.HIT], "x.png", [1440, 900], run=lambda: flat)], [0, 0, 1], "text that was not drawn is not a contrast failure")
        below = dict(self.HIT, rect=[0, 13000, 200, 40])
        self.assertIn("not confirmed", pixels.confirm_low_contrast([below], "x.png", [1440, 900], run=lambda: b"")[0][0]["detail"])


class LearnedOnARealSite(unittest.TestCase):
    def test_decoration_is_not_text_anyone_has_to_read(self):
        mock = el("text", (0, 500, 80, 12), "Pay Roastery", style={"size": 10}, decor=True)
        self.assertEqual(run("tiny-text", page(elements=[mock])), [])
        self.assertTrue(run("tiny-text", page(elements=[dict(mock, decor=False)])))

    def test_a_link_inside_a_sentence_is_exempt_from_target_size_but_must_look_like_a_link(self):
        inline = el("link", (20, 700, 66, 15), "unsubscribe", href="https://z.example/u", inline=True, **{"in": "footer"})
        near = el("link", (90, 700, 60, 15), "privacy", href="https://z.example/p", inline=True, **{"in": "footer"})
        self.assertEqual(run("tap-too-small", page((390, 844), elements=[inline, near])), [])
        self.assertEqual(run("tap-small", page((390, 844), elements=[inline, near])), [])
        self.assertTrue(run("links-look-like-text", page(elements=[inline])))
        card = el("link", (20, 700, 400, 200), "Lovable grows into a vibe-coding juggernaut", href="https://z.example/c", **{"in": "body"})
        self.assertEqual(run("links-look-like-text", page(elements=[card])), [], "a whole card that is a link is not a link in a sentence")

    def test_names_that_are_products_or_plain_actions_are_not_vague(self):
        for name in ("Link", "Continue", "Submit"):
            self.assertEqual(run("vague-labels", page(elements=[el("link", (0, 500, 90, 44), name, href="https://z.example/x", **{"in": "body"}, style={"decoration": "underline"})])), [], name)

    def test_a_picture_is_soft_only_when_stretched_past_its_own_pixels(self):
        fine = el("image", (0, 500, 358, 300), "", natural=[389, 326], alt="x", sized=True, fit="cover", src="a.jpg")
        self.assertEqual(run("blurry-images", page((390, 844), elements=[fine])), [])


if __name__ == "__main__":
    unittest.main()

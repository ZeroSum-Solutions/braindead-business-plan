"""Client review page (ZAB-218): page data from audits and plan, safe rendering, decisions back into the plan."""
import json
import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from zs_fix.review import band, build, decide, render  # noqa: E402

F = lambda i, sev, ok, area="web", detail="": {"id": i, "area": area, "severity": sev, "ok": ok, "title": i, "detail": detail, "fix": ""}  # noqa: E731
SEC = {"audit": {"domain": "shop.test", "date": "2026-12-04", "mail_provider": "google", "score": 64, "findings": [
    F("https", "high", True), F("http-redirect", "high", True), F("dmarc-policy", "medium", False, "email", "p=none"),
    F("domain-lock", "medium", False, "domain"), F("frame", "medium", False), F("nosniff", "low", False),
    F("dnssec", "low", False, "domain"), F("security-txt", "info", False), F("cert-key", "info", False),
    F("forms-bots", "low", True)]},
    "facts": {"rdap": {"registrar": "Example Registrar Inc."},
              "lookalikes": {"checked": 50, "registered": [{"name": "shoop.test", "web": True, "mail": True},
                                                           {"name": "shop-test.test", "web": True, "mail": False, "confirmed": True}]},
              "forms": {"pages": [{"url": "https://shop.test/"}], "not_public": [{"url": "https://shop.test/x"}]}}}
PLAN = {"site": "shop.test", "actions": [
    {"id": "sec-dmarc", "source": "security", "finding": "dmarc", "target": "dns", "status": "proposed"},
    {"id": "sec-transfer-lock", "source": "security", "finding": "domain-lock", "target": "registrar", "status": "proposed"},
    {"id": "sec-headers", "source": "security", "finding": "headers", "target": "headers", "status": "proposed"},
    {"id": "sec-owner-1", "source": "security", "finding": "owner", "target": "owner", "title": "Turn on two-step login",
     "change": {"guide": "two-step-login"}, "status": "proposed"},
    {"id": "a11y-focus-0", "source": "accessibility", "finding": "keyboard-focus-visible", "target": "site-files", "status": "proposed",
     "page": "https://shop.test/cart", "change": {"selector": "button.buy:focus-visible", "props": {}},
     "preview_context": ["a11y-focus-0-context-before.png", "a11y-focus-0-context-after.png"], "preview_label": "Buy <now>"},
    {"id": "a11y-contrast-0", "source": "accessibility", "finding": "color-contrast", "target": "site-files", "status": "proposed",
     "page": "https://shop.test/", "change": {"selector": "a.login", "props": {"opacity": "0.7"}, "refined": "opacity"},
     "preview": {"desktop": ["c-before.png", "c-after.png"]}}]}
A11Y = {"score": 80, "pages": ["https://shop.test/", "https://shop.test/cart"], "lighthouse_avg": 97, "lighthouse_min": 95,
        "hidden": [], "explored": [{"url": "https://shop.test/", "states": ["default view", "Menu"], "keyboard": {"skip_link": "Skip"}}],
        "issues": [{"rule": "keyboard-focus-visible", "severity": "serious", "pages": ["https://shop.test/cart"], "count": 1, "examples": []},
                   {"rule": "color-contrast", "severity": "serious", "pages": ["https://shop.test/"], "count": 1, "examples": []},
                   {"rule": "heading-order", "severity": "moderate", "pages": ["https://shop.test/p"], "count": 1, "examples": ["h1 → h3"]}]}


def data():
    return build("shop.test", PLAN, lambda n: "img/" + n, SEC, A11Y)


class Build(unittest.TestCase):
    def test_products_separate_with_their_own_scores(self):
        d = data()
        self.assertEqual([p["key"] for p in d["products"]], ["sec", "a11y"])
        self.assertEqual([p["score"] for p in d["products"]], [64, 80])

    def test_security_tiers_points_and_projection(self):
        sec = data()["products"][0]
        by = {i["id"]: i for i in sec["items"]}
        self.assertEqual(by["sec-dmarc"]["tier"], "first")
        self.assertEqual(by["sec-lock"]["tier"], "first")
        self.assertEqual(by["sec-headers"]["tier"], "should")
        self.assertEqual(by["sec-headers"]["points"], 8)          # frame 6 + nosniff 2
        self.assertEqual(by["sec-dnssec"]["tier"], "nice")
        self.assertEqual(by["sec-owner-two-step-login"]["tier"], "first")
        self.assertEqual(sec["gain"], {"first": 76, "all": 86})   # +6 dmarc +6 lock, then +8 headers +2 dnssec
        self.assertEqual(by["sec-dmarc"]["actions"], ["sec-dmarc"])
        self.assertIn("Example Registrar", " ".join(by["sec-lock"]["steps"]))
        self.assertIn("sec-sectxt", by)                            # open info check offered, not scored
        self.assertNotIn("cert-key", json.dumps(sec["items"]))      # info check with nothing to do: left out
        self.assertEqual(by["sec-lookalike"]["where"], "shoop.test")  # the one the client confirmed is theirs is left out
        self.assertIn("Three changes matter most", sec["headline"])  # dmarc, lock and two-step login
        self.assertTrue(sec["headline"].startswith("Fair"))

    def test_accessibility_cards_use_context_shots_and_plain_fix(self):
        a = data()["products"][1]
        by = {i["id"]: i for i in a["items"]}
        f = by["a11y-keyboard-focus-visible"]
        self.assertEqual(f["tier"], "first")
        self.assertEqual(f["body"]["shots"][0]["before"], "img/a11y-focus-0-context-before.png")
        self.assertEqual(f["body"]["shots"][0]["label"], "Buy <now>")
        c = by["a11y-color-contrast"]
        self.assertIn("70%", c["do"])
        self.assertEqual(by["a11y-heading-order"]["body"]["sug"]["rows"][1][0], "H2")
        self.assertIn("Menus, filters and views opened, the way a visitor would".lower(), " ".join(a["checked"]).lower())

    def test_step_by_step_lists_every_check(self):
        d = data()
        sec, a11y = d["products"]
        titles = [s["title"] for s in sec["steps"]]
        self.assertTrue(titles[0].startswith("Email"))
        email = sec["steps"][0]
        self.assertEqual(email["status"], "warn")                       # dmarc-policy is medium
        self.assertIn("dmarc-policy", [c["title"] for c in email["checks"]])
        web = next(s for s in sec["steps"] if s["title"].startswith("Website"))
        self.assertIn("passed", web["summary"])
        self.assertEqual(sec["steps"][-1]["status"], "owner")
        page_checks = next(s for s in a11y["steps"] if s["title"] == "Our page checks")
        by = {c["title"]: c["status"] for c in page_checks["checks"]}
        self.assertEqual(by["Headings don't skip levels"], "warn")
        self.assertEqual(by["Images have descriptions"], "pass")
        self.assertIn("Step by step", render(d))

    def test_bands(self):
        self.assertEqual([band(s) for s in (95, 80, 64, 40)], ["Strong", "Good", "Fair", "Needs work"])


class Render(unittest.TestCase):
    def test_data_cannot_close_the_script(self):
        d = data()
        d["products"][1]["items"][0]["title"] = "</script><script>alert(1)</script>"
        html = render(d)
        self.assertNotIn("</script><script>alert(1)", html)
        self.assertIn("<\\/script>", html)
        self.assertNotIn("/*REVIEW_DATA*/null", html)

    def test_page_script_parses(self):
        html = render(data())
        js = html.split("<script>", 1)[1].rsplit("</script>", 1)[0]
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as f:
            f.write(js)
        try:
            p = subprocess.run(["node", "--check", f.name], capture_output=True, text=True)
        except FileNotFoundError:
            self.skipTest("no node")
        finally:
            os.unlink(f.name)
        self.assertEqual(p.returncode, 0, p.stderr)


class Decide(unittest.TestCase):
    def test_choices_become_statuses(self):
        plan = json.loads(json.dumps(PLAN))
        got = decide(plan, {"decisions": {
            "sec-dmarc": {"v": "accept", "actions": ["sec-dmarc"]},
            "sec-headers": {"v": "reject", "actions": ["sec-headers"]},
            "a11y-keyboard-focus-visible": {"v": "redesign", "alt": "Thicker ring", "note": "try terracotta", "actions": ["a11y-focus-0"]},
            "x": {"v": "accept", "actions": ["no-such-action"]}, "y": {"v": "delete-everything", "actions": ["sec-transfer-lock"]}}})
        st = {a["id"]: a for a in plan["actions"]}
        self.assertEqual(st["sec-dmarc"]["status"], "approved")
        self.assertEqual(st["sec-headers"]["status"], "rejected")
        self.assertEqual(st["a11y-focus-0"]["status"], "redesign")
        self.assertEqual(st["a11y-focus-0"]["owner_note"], "Thicker ring try terracotta")
        self.assertEqual(st["sec-transfer-lock"]["status"], "proposed")
        self.assertEqual(got, {"approved": 1, "rejected": 1, "redesign": 1})

    def test_applied_changes_stay_applied(self):
        plan = {"actions": [{"id": "a", "status": "applied"}]}
        decide(plan, {"decisions": {"i": {"v": "reject", "actions": ["a"]}}})
        self.assertEqual(plan["actions"][0]["status"], "applied")


if __name__ == "__main__":
    unittest.main()


class FixOrIgnore(unittest.TestCase):
    """The owner's two choices (Alex, 2026-12-16): Fix or Ignore, with the impact, and a warning before ignoring a
    security, legal or safety item."""

    def test_scored_security_and_accessibility_items_carry_a_risk_and_an_impact(self):
        from zs_fix.review import impact_of, risk_of
        sec = {"points": 15, "tier": "first", "why": "Anyone can send email as you."}
        self.assertEqual(risk_of("sec", sec)["kind"], "security")
        self.assertIn("Anyone can send email as you.", risk_of("sec", sec)["warning"])
        a11y = risk_of("a11y", {"points": 4, "tier": "should"})
        self.assertEqual((a11y["kind"], a11y["label"]), ("legal", "Legal risk"))
        self.assertIn("not legal advice", a11y["warning"])
        self.assertNotIn("compliant", a11y["warning"].lower())
        self.assertIsNone(risk_of("a11y", {"points": 0, "tier": "nice"}), "a design choice carries no warning")
        self.assertIsNone(risk_of("sec", {"points": 2, "tier": "nice"}))
        self.assertEqual(risk_of("ui", {"points": 3, "tier": "first", "risk": {"kind": "safety", "warning": "x"}})["label"], "Safety risk")
        self.assertEqual(impact_of(62, {"points": 6}), {"now": 62, "fixed": 68, "points": 6})
        self.assertEqual(impact_of(97, {"points": 6})["fixed"], 100)
        self.assertIsNone(impact_of(None, {"points": 6}))
        self.assertIsNone(impact_of(62, {"points": 0}))

    def plan(self):
        return {"plan_id": "p1", "actions": [{"id": "a", "status": "proposed"}, {"id": "b", "status": "proposed"}, {"id": "c", "status": "proposed"}]}

    def test_fix_and_ignore_go_into_the_plan(self):
        p = self.plan()
        got = decide(p, {"plan": "p1", "decisions": {"i": {"v": "fix", "actions": ["a"]}, "j": {"v": "ignore", "actions": ["b"]}}})
        self.assertEqual(got, {"approved": 1, "rejected": 1})
        self.assertEqual([a["status"] for a in p["actions"]], ["approved", "rejected", "proposed"])

    def test_ignoring_a_risk_counts_only_once_confirmed_and_is_put_on_record(self):
        p = self.plan()
        got = decide(p, {"plan": "p1", "decisions": {"i": {"v": "ignore", "risk": "security", "actions": ["a"]},
                                                      "j": {"v": "ignore", "risk": "legal", "ack": True, "actions": ["b"]},
                                                      "k": {"v": "ignore", "risk": "made-up", "actions": ["c"]}}})
        self.assertEqual(got, {"ignore_not_confirmed": 1, "rejected": 2})
        a, b, c = p["actions"]
        self.assertEqual(a["status"], "proposed", "no confirmation: nothing is decided")
        self.assertEqual((b["status"], b["owner_ignored_risk"]), ("rejected", "legal"))
        self.assertNotIn("owner_ignored_risk", c)
        decide(p, {"plan": "p1", "decisions": {"j": {"v": "fix", "risk": "legal", "actions": ["b"]}}})
        self.assertEqual(b["status"], "approved")
        self.assertNotIn("owner_ignored_risk", b, "a later Fix clears the record")

    def test_the_page_offers_fix_and_ignore_and_shows_the_warning_first(self):
        with open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "zs_fix", "review-page.html")) as f:
            page = f.read()
        for want in ('data-a="fix"', 'data-a="ignore"', 'data-a="ignore-yes"', "Ignore anyway", "read this before you ignore it", "Impact: this fix takes your score"):
            self.assertIn(want, page)
        for gone in ('data-a="accept"', 'data-a="reject"', ">Reject<"):
            self.assertNotIn(gone, page)


class MeasuredAudits(unittest.TestCase):
    """The UI and UX audits on the page a customer reads (Alex, 2026-12-16: reports are designed pages, never markdown)."""

    def audit(self, **kw):
        f = {"id": "tiny-text", "area": "Text", "title": "No text is too small to read", "problem": "Some text is too small to read", "lens": "human", "severity": "medium",
             "why": "Text under 12 px is hard to read.", "fix": "Raise it to at least 12 px.", "src": "readability practice", "points": 5, "count": 3,
             "pages": ["https://z.example/"], "sizes": ["phone"], "also": ["a11y"], "also_notes": ["Also an accessibility issue."],
             "examples": [{"sel": "p.note", "text": "Fine print", "rect": [20, 300, 200, 14], "detail": "10 px", "page": "https://z.example/", "size": "phone", "screenshot": "home/full-phone.png"}]}
        return dict({"site": "https://z.example/", "date": "2026-12-16", "score": 95, "band": "Strong", "findings": [f],
                     "passed": [{"id": "x", "area": "Text", "title": "Lines of text are a readable length", "why": "", "fix": "", "src": "", "lens": "human", "severity": "low"}],
                     "not_checked": [{"id": "y", "area": "Forms", "title": "Every field keeps its label", "reason": "no form on the page", "why": "", "fix": "", "src": "", "lens": "both", "severity": "medium"}],
                     "person_checks": ["Visual order"], "limits": [], "pages": ["https://z.example/"], "sizes": ["phone", "tablet", "desktop"], "checks_run": 2, "checks_total": 3}, **kw)

    def test_a_finding_becomes_a_card_with_the_problem_the_fix_the_impact_and_a_picture(self):
        from zs_fix.review import measured_product
        p = measured_product("ui", "User interface", self.audit(), lambda rel: "img/" + rel.replace("/", "-"))
        it = p["items"][0]
        self.assertEqual((it["title"], it["tier"], it["points"], it["actions"]), ("Some text is too small to read", "should", 5, []))
        self.assertEqual(it["impact"], {"now": 95, "fixed": 100, "points": 5})
        self.assertTrue(it["do"].startswith("raise it"))
        self.assertIn("Also an accessibility issue.", it["note"])
        crop = it["body"]["crops"][0]
        self.assertEqual((crop["src"], crop["view"], crop["mark"]), ("img/home-full-phone.png", 390, [20, 300, 200, 14]))
        self.assertLessEqual(crop["win"][0] + crop["win"][2], 390, "the window stays inside the picture")
        statuses = {c["title"]: c["status"] for s in p["steps"] for c in s["checks"]}
        self.assertEqual(statuses, {"Some text is too small to read": "warn", "Lines of text are a readable length": "pass", "Every field keeps its label": "skip"})
        self.assertIn("1 check did not apply", " ".join(p["checked"]))

    def test_a_safety_risk_from_the_audit_reaches_the_card_and_a_missing_picture_falls_back_to_words(self):
        from zs_fix.review import measured_product
        a = self.audit()
        a["findings"][0].update(severity="high", points=10, risk={"kind": "safety", "warning": "Can trigger seizures."})
        it = measured_product("ux", "User experience", a, lambda rel: "")["items"][0]
        self.assertEqual((it["risk"]["label"], it["risk"]["warning"], it["tier"]), ("Safety risk", "Can trigger seizures.", "first"))
        self.assertIsNone(it["body"])
        self.assertEqual(it["examples"][0]["detail"], "10 px")

    def test_the_page_builds_with_only_measured_audits_and_no_plan(self):
        with tempfile.TemporaryDirectory() as cap, tempfile.TemporaryDirectory() as out:
            os.makedirs(os.path.join(cap, "home"))
            with open(os.path.join(cap, "home", "full-phone.png"), "wb") as f:
                f.write(b"png")
            from zs_fix.review import write
            data = write(out, "z.example", None, None, ui=self.audit(capture=cap, palette={"colours": [{"hex": "#000000", "family": "neutral", "share": 1, "roles": ["background"]}],
                                                                                            "neutral_share": 1, "accent_families": []},
                                                                     opportunities=[{"id": "no-accent", "title": "Give the eye one place to land", "seen": "s", "idea": "i", "guide": "one-accent"}]))
            self.assertTrue(os.path.exists(os.path.join(out, "img", "home-full-phone.png")))
            with open(os.path.join(out, "index.html")) as f:
                page = f.read()
            for want in ("Some text is too small to read", "img/home-full-phone.png", "Give the eye one place to land", "#000000"):
                self.assertIn(want, page)
            self.assertEqual(data["products"][0]["key"], "ui")
            self.assertEqual(os.path.exists(os.path.join(out, "img", "..", "..", "etc")), False)

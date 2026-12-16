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

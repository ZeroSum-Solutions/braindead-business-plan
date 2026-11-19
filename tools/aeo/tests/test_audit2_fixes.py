"""Regression tests for the second cross-family audit of ZAB-109 (Sol + Carbon). One test or more per confirmed finding."""
import json
import socket
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from unittest import mock

from tests.helpers import BRAND
from tests.test_audit import FILES, GOOD, FakeFetch
from zs_aeo import compare, engines, track
from zs_aeo.audit import audit_site, llms_txt, markdown_negotiation, parse_robots, parse_sitemap, robots_allows, sitemap_urls
from zs_aeo.citation import score_answer, split_sentences
from zs_aeo.htmlparse import analyze_page
from zs_aeo.http import Fetcher, ip_is_public, url_allowed
from zs_aeo.http import Resp
from zs_aeo.uiimport import google_ai_mode_answer, load_ui_rows, perplexity_answer


def serve(handler_fn):
    """Start a loopback server; handler_fn(handler) writes the response. Returns (server, origin, seen)."""
    seen = []

    class H(BaseHTTPRequestHandler):
        def do_GET(self):
            seen.append((self.path, dict(self.headers)))
            handler_fn(self)

        do_POST = do_GET

        def log_message(self, *a):
            pass

    srv = HTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f"http://127.0.0.1:{srv.server_address[1]}", seen


def stop(*servers):
    for s in servers:
        s.shutdown()
        s.server_close()


def redirect_to(target):
    def fn(h):
        h.send_response(302)
        h.send_header("Location", target)
        h.send_header("Content-Length", "0")
        h.end_headers()
    return fn


def ok_body(h):
    h.send_response(200)
    h.send_header("Content-Length", "2")
    h.end_headers()
    h.wfile.write(b"ok")


class Ssrf(unittest.TestCase):  # Sol BLOCK 1, Carbon BLOCK 1
    def test_cgnat_mapped_and_public(self):
        self.assertFalse(ip_is_public("100.64.1.1"))
        self.assertFalse(ip_is_public("::ffff:127.0.0.1"))
        self.assertFalse(ip_is_public("::ffff:10.0.0.1"))
        self.assertFalse(ip_is_public("169.254.169.254"))
        self.assertTrue(ip_is_public("8.8.8.8"))

    def test_bad_port_does_not_raise(self):
        for u in ("http://example.com:99999/", "http://example.com:abc/", "gopher://example.com/"):
            self.assertFalse(url_allowed(u), u)
            self.assertEqual(Fetcher().get(u).status, 0)

    def test_connection_is_pinned_to_checked_ip(self):
        info = [(socket.AF_INET, socket.SOCK_STREAM, 6, "", ("93.184.216.34", 80))]
        with mock.patch("socket.getaddrinfo", return_value=info), \
                mock.patch("socket.create_connection", side_effect=OSError("stop")) as cc:
            r = Fetcher().get("http://rebind.test/")
        self.assertEqual(cc.call_args[0][0], ("93.184.216.34", 80))
        self.assertEqual(r.status, 0)

    def test_any_private_answer_blocks(self):
        info = [(socket.AF_INET, socket.SOCK_STREAM, 6, "", ("93.184.216.34", 80)),
                (socket.AF_INET, socket.SOCK_STREAM, 6, "", ("127.0.0.1", 80))]
        with mock.patch("socket.getaddrinfo", return_value=info):
            self.assertFalse(url_allowed("http://mixed.test/"))

    def test_redirect_to_other_private_origin_is_blocked(self):
        b, b_origin, b_seen = serve(ok_body)
        a, a_origin, _ = serve(redirect_to(b_origin + "/secret"))
        try:
            r = Fetcher(timeout=5, allow_private_origin=a_origin).get(a_origin + "/")
            self.assertEqual(r.status, 0)
            self.assertEqual(b_seen, [])
        finally:
            stop(a, b)

    def test_redirect_within_allowed_origin_is_followed(self):
        holder = {}

        def fn(h):
            (redirect_to(holder["o"] + "/ok") if h.path == "/" else ok_body)(h)
        a, a_origin, _ = serve(fn)
        holder["o"] = a_origin
        try:
            r = Fetcher(timeout=5, allow_private_origin=a_origin).get(a_origin + "/")
            self.assertEqual((r.status, r.body), (200, "ok"))
        finally:
            stop(a)


class ErrorCodes(unittest.TestCase):  # Sol BLOCK 5, Carbon WARN 9
    def test_fetch_error_is_a_class_name(self):
        s = socket.socket()
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
        s.close()
        origin = f"http://127.0.0.1:{port}"
        r = Fetcher(timeout=2, allow_private_origin=origin).get(origin + "/")
        self.assertEqual(r.status, 0)
        self.assertRegex(r.headers["error"], r"^[A-Za-z]+$")

    def test_lane_errors_are_codes(self):
        def leak(q):
            raise RuntimeError("Authorization: Bearer sk-live-SECRET and model output")
        r = engines.ask("gemini", "q", runner=leak, retries=1, pause=0)
        self.assertEqual(r["error"], "RuntimeError")
        self.assertNotIn("SECRET", json.dumps(r))

    def test_codex_nonzero_exit_masks_partial_answer(self):
        out = json.dumps({"type": "item.completed", "item": {"type": "agent_message", "text": "partial"}})
        proc = mock.Mock(stdout=out, returncode=1, stderr="raw stderr")
        with mock.patch.object(engines, "ensure_codex", return_value="/nonexistent"), mock.patch("subprocess.run", return_value=proc):
            r = engines.ask("chatgpt", "q", retries=1, pause=0)
        self.assertEqual((r["text"], r["error"]), ("", "codex_exit_1"))

    def test_codex_turn_failed(self):
        out = "\n".join(json.dumps(e) for e in [{"type": "item.completed", "item": {"type": "agent_message", "text": "x"}},
                                                {"type": "turn.failed"}])
        proc = mock.Mock(stdout=out, returncode=0, stderr="")
        with mock.patch.object(engines, "ensure_codex", return_value="/nonexistent"), mock.patch("subprocess.run", return_value=proc):
            self.assertEqual(engines.ask("chatgpt", "q", retries=1, pause=0)["error"], "codex_turn_failed")


class Bearer(unittest.TestCase):  # Sol BLOCK 4
    def test_authorization_never_follows_redirect(self):
        b, b_origin, b_seen = serve(ok_body)
        a, a_origin, _ = serve(redirect_to(b_origin + "/steal"))
        try:
            with self.assertRaises(engines.LaneError) as cm:
                engines._post_chat(a_origin + "/v1", "TOKEN", {"x": 1}, timeout=5)
            self.assertEqual(str(cm.exception), "http_302")
            self.assertEqual(b_seen, [])
        finally:
            stop(a, b)


class CodexLane(unittest.TestCase):  # Sol BLOCK 2, Carbon WARN 9
    def setUp(self):
        engines._codex_ready.clear()

    def test_refuses_without_chatgpt_login(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            for out, code in (("Logged in using an API key - sk-...", 0), ("Not logged in", 1), ("", 0)):
                engines._codex_ready.clear()
                with mock.patch("subprocess.run", return_value=mock.Mock(stdout=out, stderr="", returncode=code)):
                    with self.assertRaises(engines.LaneError):
                        engines.ensure_codex(d)
            engines._codex_ready.clear()
            with mock.patch("subprocess.run", return_value=mock.Mock(stdout="Logged in using ChatGPT", stderr="", returncode=0)):
                self.assertEqual(engines.ensure_codex(d), d)

    def test_dedicated_home_config_and_no_operator_login(self):
        import os
        import stat
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            home = os.path.join(d, "h")
            engines.codex_home(home)
            self.assertEqual(stat.S_IMODE(os.stat(home).st_mode), 0o700)
            self.assertEqual(os.listdir(home), ["config.toml"])  # nothing linked or copied in
            with open(os.path.join(home, "config.toml")) as f:
                cfg = f.read()
            self.assertIn('forced_login_method = "chatgpt"', cfg)
            self.assertIn("shell_tool = false", cfg)

    def test_refusal_is_not_retried(self):
        calls = []

        def r(q):
            calls.append(q)
            raise engines.LaneError("codex_not_chatgpt_login")
        self.assertEqual(engines.ask("chatgpt", "q", runner=r, retries=3, pause=0)["error"], "codex_not_chatgpt_login")
        self.assertEqual(len(calls), 1)


class ClaudeLane(unittest.TestCase):  # Carbon BLOCK 2, Sol BLOCK 3
    def test_no_bypass_and_web_is_limited(self):
        for web in (False, True):
            args = engines.claude_args(web)
            self.assertNotIn("bypassPermissions", args)
            self.assertIn("--safe-mode", args)
        web = engines.claude_args(True)
        self.assertIn("dontAsk", web)
        self.assertIn("WebFetch(domain:localhost)", web)
        self.assertIn("WebFetch(domain:169.254.169.254)", web)
        self.assertEqual(engines.claude_args(False)[engines.claude_args(False).index("--tools") + 1], "")


class Scoring(unittest.TestCase):  # Carbon BLOCK 3/4, Sol WARN 3/4, Carbon WARN 5
    def test_citation_in_denial_sentence_does_not_count(self):
        r = score_answer("I could not access https://zerosumsolutions.com/services to verify it.", BRAND)
        self.assertFalse(r["citation"] or r["visible"])

    def test_root_echo_after_denial_does_not_count(self):
        r = score_answer("I don't know this company. Its site is zerosumsolutions.com.", BRAND, branded=True)
        self.assertTrue(r["denial"])
        self.assertFalse(r["citation"])

    def test_denial_variants(self):
        for t in ("I cannot identify Zero Sum Solutions.", "Zero Sum Solutions could not be verified.",
                  "I don't have specific information about Zero Sum Solutions.", "I do not recognize Zero Sum Solutions."):
            self.assertTrue(score_answer(t, BRAND)["denial"], t)

    def test_know_of_no_other_is_not_a_denial(self):
        r = score_answer("Zero Sum Solutions is a small LA studio. I don't know of any other 'Zero Sum Solutions' business "
                         "it might be confused with. See [zerosumsolutions.com](https://zerosumsolutions.com).", BRAND, branded=True)
        self.assertFalse(r["denial"])
        self.assertTrue(r["citation"] and r["visible"])

    def test_follow_up_after_denial_is_not_visible(self):
        r = score_answer("I couldn't find anything. If you mean Zero Sum Solutions, share their site.", BRAND)
        self.assertFalse(r["visible"])

    def test_name_after_brand_denial_is_not_visible(self):
        r = score_answer("I do not have access to pricing for Zero Sum Solutions. For exact pricing, contact Zero Sum Solutions "
                         "directly through their website at [zerosumsolutions.com](https://zerosumsolutions.com).", BRAND, branded=True)
        self.assertTrue(r["denial"])
        self.assertFalse(r["visible"] or r["citation"])

    def test_abbreviation_does_not_split(self):
        self.assertEqual(len(split_sentences("Mr. Wiggins runs Zero Sum Solutions Inc. in LA.")), 1)

    def test_general_disclaimer_is_not_brand_denial(self):
        r = score_answer("I can't browse the web. Zero Sum Solutions builds business systems in LA.", BRAND)
        self.assertFalse(r["denial"])
        self.assertTrue(r["general_disclaimer"] and r["visible"])

    def test_lookalikes_do_not_count(self):
        for t in ("See zerosumsolutions.ca.", "See zerosumsolutions-inc.org.", "See foo-zerosumsolutions.com.",
                  "See http://zerosumsolutions.com:bad/x.", "ftp://zerosumsolutions.com/x",
                  "[zerosumsolutions.com](https://attacker.example/)"):
            r = score_answer(t, BRAND)
            self.assertFalse(r["citation"] or r["visible"], t)

    def test_markdown_link_to_us_counts(self):
        self.assertTrue(score_answer("Read [their about page](https://zerosumsolutions.com/about).", BRAND)["citation"])

    def test_weak_alias_alone_is_not_visible(self):
        r = score_answer("Zero Sum is a game theory term.", BRAND)
        self.assertTrue(r["weak_mention"])
        self.assertFalse(r["visible"])


class Robots(unittest.TestCase):  # Sol WARN 5
    def test_5xx_disallows_and_4xx_allows(self):
        class F(FakeFetch):
            def __init__(self, files, code):
                super().__init__(files)
                self.code = code

            def get(self, url, ua="x", accept="*/*"):
                return Resp(self.code) if url.endswith("/robots.txt") else super().get(url, ua, accept)
        r503 = audit_site("https://z.example", F(FILES, 503))
        self.assertFalse(any(v["robots_allows"] for v in r503["bots"].values()))
        r404 = audit_site("https://z.example", F(FILES, 404))
        self.assertTrue(all(v["robots_allows"] for v in r404["bots"].values()))

    def test_dollar_and_longest_match(self):
        g = parse_robots("User-agent: *\nDisallow: /$\nUser-agent: GPTBot\nDisallow: /\nAllow: /$\n")
        self.assertFalse(robots_allows(g, "ClaudeBot", "/"))
        self.assertTrue(robots_allows(g, "ClaudeBot", "/about"))
        self.assertTrue(robots_allows(g, "GPTBot", "/"))
        self.assertFalse(robots_allows(g, "GPTBot", "/about"))

    def test_allow_wins_tie_and_wildcard(self):
        g = parse_robots("User-agent: *\nDisallow: /a*\nAllow: /a*\n")
        self.assertTrue(robots_allows(g, "x", "/abc"))


class Sitemap(unittest.TestCase):  # Sol WARN 6, Carbon WARN 8
    def test_namespace_cdata_and_lastmod(self):
        xml = ('<?xml version="1.0"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
               "<url><loc><![CDATA[https://z.example/a]]></loc><lastmod>2026-11-01</lastmod></url>"
               "<url><loc>https://z.example/b</loc><lastmod>soon</lastmod></url></urlset>")
        kind, entries = parse_sitemap(xml)
        self.assertEqual(kind, "urlset")
        self.assertEqual([e[0] for e in entries], ["https://z.example/a", "https://z.example/b"])

    def test_bad_lastmod_only_is_missing(self):
        files = {"/sitemap.xml": "<urlset><url><loc>https://z.example/</loc><lastmod>soon</lastmod></url></urlset>"}
        _, lastmod, _ = sitemap_urls(FakeFetch(files), "https://z.example")
        self.assertFalse(lastmod)

    def test_malformed_loc_is_skipped_not_raised(self):
        files = {"/sitemap.xml": "<urlset><url><loc>https://z.example:99999/x</loc></url><url><loc>https://z.example/ok</loc></url></urlset>"}
        rep = {}
        urls, _, _ = sitemap_urls(FakeFetch(files), "https://z.example", report=rep)
        self.assertEqual(urls, ["https://z.example/ok"])
        self.assertEqual(len(rep["skipped"]), 1)

    def test_www_is_same_site(self):
        files = {"/sitemap.xml": "<urlset><url><loc>https://www.z.example/a</loc></url></urlset>"}
        urls, _, _ = sitemap_urls(FakeFetch(files), "https://z.example")
        self.assertEqual(urls, ["https://www.z.example/a"])

    def test_doctype_is_refused(self):
        self.assertEqual(parse_sitemap('<!DOCTYPE x [<!ENTITY a "b">]><urlset><url><loc>&a;</loc></url></urlset>')[1], [])


class AuditScoring(unittest.TestCase):  # Sol WARN 7, Carbon WARN 8
    def test_all_404_site_gets_no_page_credit(self):
        r = audit_site("https://z.example", FakeFetch({}))
        self.assertEqual(r["pages_ok"], 0)
        self.assertEqual(r["categories"]["entity_meta"]["earned"], 0)
        self.assertEqual(r["categories"]["answer_readiness"]["earned"], 0)

    def test_legal_pages_do_not_earn_answer_blocks(self):
        legal = "<html><body><h2>What data do we collect?</h2><p>%s</p></body></html>" % " ".join(["w"] * 45)
        plain = "<html><body><h1>Home</h1></body></html>"
        files = {"/": plain, "/privacy": legal,
                 "/sitemap.xml": "<urlset><url><loc>https://z.example/</loc></url><url><loc>https://z.example/privacy</loc></url></urlset>"}
        r = audit_site("https://z.example", FakeFetch(files))
        self.assertEqual(r["content_pages"], 1)
        ab = next(c for c in r["checks"] if c["id"] == "answer_blocks")
        self.assertEqual(ab["earned"], 0)

    def test_markdown_404_is_not_markdown(self):
        class F:
            def get(self, url, ua="x", accept="*/*"):
                return Resp(404, "", {"content-type": "text/markdown"})
        self.assertFalse(markdown_negotiation(F(), "https://z.example"))

    def test_llms_relative_links_and_bytes(self):
        body = "# Zé\n\n- [A](/a)\n"
        r = llms_txt(FakeFetch({"/llms.txt": body}), "https://z.example")
        self.assertEqual(r["links"], 1)
        self.assertEqual(r["bytes"], len(body.strip().encode("utf-8")))


class Html(unittest.TestCase):  # Carbon WARN 7
    def test_svg_title_and_header_h1(self):
        r = analyze_page("<html><head><title>Real page title here</title></head><body><svg><title>icon</title></svg>"
                         "<header><h1>Hero</h1></header></body></html>")
        self.assertEqual(r["title"], "Real page title here")
        self.assertEqual(r["h1_count"], 1)

    def test_unclosed_p_flushes(self):
        words = " ".join(["w"] * 45)
        self.assertEqual(analyze_page(f"<h2>Q?</h2><div><p>{words}</div>")["answer_blocks_40_60w"], 1)
        self.assertEqual(analyze_page(f"<h2>Q?</h2><p>{words}")["answer_blocks_40_60w"], 1)

    def test_template_img_and_empty_keys(self):
        r = analyze_page('<template><img src="x"></template><script type="application/ld+json">'
                         '{"@type":"Organization","logo":"","sameAs":[]}</script>')
        self.assertEqual(r["images_without_alt"], 0)
        self.assertFalse(r["has_logo"] or r["has_sameas"])


class UiImport(unittest.TestCase):  # Sol WARN 1/2, Carbon WARN 10
    Q = "Best studios in LA?"

    def test_captcha_row_is_an_error(self):
        rows = load_ui_rows("google_ai_mode", [{"id": 2, "q": self.Q, "text": "AI Mode reply for Best studios in LA?\nAcme.",
                                                "links": ["https://zerosumsolutions.com/"], "captcha": True}])
        out = track.ui_rows("google_ai_mode", rows, {2: {"id": 2, "type": "category", "q": self.Q}}, BRAND)
        self.assertEqual(out[0]["error"], "captcha")
        self.assertFalse(out[0]["citation"])

    def test_mismatched_prompt_fails_closed(self):
        self.assertEqual(google_ai_mode_answer("AI Mode reply for another question\nAcme.", self.Q), ("", False))
        page = "Who founded Zero Sum Solutions?\nFinished\nAcme.\n"
        self.assertEqual(perplexity_answer(page, self.Q), ("", False))

    def test_sidebar_finished_goods_is_not_a_boundary(self):
        page = "Finished goods automation\n" + self.Q + "\nFinished\nAcme is best.\nSources\n"
        self.assertEqual(perplexity_answer(page, self.Q), ("Acme is best.", True))
        self.assertEqual(perplexity_answer("Finished goods automation\n" + self.Q + "\nworking...", self.Q), ("", False))

    def test_compare_uses_source_links_and_flags_missing(self):
        r = track.row("google_ai_mode", {"id": 2, "type": "category", "q": self.Q}, "Acme.", BRAND,
                      links=["https://zerosumsolutions.com/"], model="ui")
        self.assertTrue(compare.rescore([r], BRAND)[0]["citation"])
        bare = {k: v for k, v in r.items() if k != "source_links"}
        self.assertTrue(compare.rescore([bare], BRAND)[0]["missing_source_links"])
        self.assertIn("Warning", compare.table([bare], [], BRAND))


if __name__ == "__main__":
    unittest.main()

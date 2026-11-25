"""C3 browser sinks: intercepted activation and painted occlusion, using scratch profiles."""
import importlib.util
import sys
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
spec = importlib.util.spec_from_file_location("c3_activation", ENGINE / "08-audit/checks/C3.py")
c3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c3)
TICKET = "https://tickets.example.test/browse/ZAB-17/"


class C3ActivationAndOcclusion(unittest.TestCase):
    def render(self, attributes="", before="", after="", href=TICKET):
        html = (before + '<table><thead><tr><th>Date</th><th>Milestone</th></tr></thead><tbody>'
                '<tr><td>2026-11-23</td><td>'
                f'<a href="{href}" {attributes}>ZAB-17</a></td></tr></tbody></table>' + after)
        return c3.rendered_rows(html)

    def test_same_tab_and_new_tab_links_activate(self):
        for attributes in ("", 'target="_blank"'):
            with self.subTest(attributes=attributes):
                rendered, external = self.render(attributes)
                self.assertEqual(rendered["rows"][0][1]["links"], [[TICKET, "ZAB-17"]])
                self.assertFalse(external)

    def test_cancelled_click_does_not_count_as_a_milestone_link(self):
        for attributes, after in (
                ('onclick="return false"', ""),
                ("", '<script>document.addEventListener("click", e => e.preventDefault())</script>')):
            with self.subTest(attributes=attributes):
                rendered, _ = self.render(attributes, after=after)
                self.assertEqual(rendered["rows"][0][1]["links"], [])

    def test_click_redirect_to_another_ticket_fails(self):
        rendered, _ = self.render(
            'onclick="location.href=\'https://tickets.example.test/browse/ZAB-18/\';return false"')
        self.assertEqual(rendered["rows"][0][1]["links"], [])

    def test_iframe_navigation_cannot_substitute_for_opening_a_ticket(self):
        rendered, _ = self.render(
            'target="hidden-ticket"', after='<iframe name="hidden-ticket" hidden></iframe>')
        self.assertEqual(rendered["rows"][0][1]["links"], [])

    def test_transparent_layers_do_not_hide_painted_text(self):
        for css in ("opacity:0", "filter:opacity(0)", "filter:opacity(0%)"):
            with self.subTest(css=css):
                overlay = ('<div style="position:fixed;inset:0;z-index:999999;background:white;'
                           f'pointer-events:none;{css}"><div style="position:fixed;inset:0"></div></div>')
                rendered, external = self.render(after=overlay)
                self.assertEqual(rendered["rows"][0][0]["text"], "2026-11-23")
                self.assertEqual(rendered["rows"][0][1]["links"], [[TICKET, "ZAB-17"]])
                self.assertFalse(external)

    def test_opaque_noninteractive_layer_still_hides_text(self):
        rendered, _ = self.render(after=(
            '<div style="position:fixed;inset:0;z-index:999999;'
            'background:white;pointer-events:none"></div>'))
        self.assertEqual(rendered["rows"][0][0]["text"], "")
        self.assertEqual(rendered["rows"][0][1]["links"], [])

    def test_navigation_and_click_side_effects_never_reach_a_server(self):
        requests = []

        class Sink(BaseHTTPRequestHandler):
            def do_GET(self):
                requests.append(self.command)
                self.send_response(204)
                self.end_headers()

            do_POST = do_GET

            def log_message(self, *args):
                pass

        server = ThreadingHTTPServer(("127.0.0.1", 0), Sink)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            url = f"http://127.0.0.1:{server.server_port}/browse/ZAB-17/"
            rendered, external = self.render(href=url)
            self.assertEqual(rendered["rows"][0][1]["links"], [[url, "ZAB-17"]])
            self.assertFalse(external)
            _, external = self.render(f'onclick="fetch(\'{url}\', {{method:\'POST\'}})"')
            self.assertTrue(external)
            self.assertEqual(requests, [])
        finally:
            server.shutdown()
            server.server_close()
            thread.join()


if __name__ == "__main__":
    unittest.main()

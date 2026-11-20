"""D8 proves source playback, accepts unchanged footage and resolves offline CSS."""
import ast
import importlib.util
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(filename))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


fixtures = load("d8_replay_fixtures", "test_d8_acceptance.py")
media = load("d8_stationary_fixtures", "test_d8_sol_findings.py")
d8 = fixtures.d8


class OriginalPlayback(unittest.TestCase):
    setUp = fixtures.D8Acceptance.setUp
    write = fixtures.D8Acceptance.write
    browser_fixture = fixtures.D8Browser.browser_fixture
    probe_fixture = fixtures.D8Browser.probe_fixture

    def replay(self, script=""):
        expected = self.browser_fixture()
        page = self.pack / "review.html"
        page.write_text(page.read_text().replace("</body>", "<script>" + script + "</script></body>"))
        return self.probe_fixture(expected)["checks"]["replay"]

    def test_both_source_windows_play_control(self):
        self.assertTrue(self.replay())

    def test_original_immediately_paused_and_seeked_cannot_pass(self):
        self.assertFalse(self.replay("vO.addEventListener('play',()=>vO.pause())"))

    def test_only_after_window_plays_cannot_pass(self):
        self.assertFalse(self.replay("vO.addEventListener('play',()=>{if(vC.currentTime<4)vO.pause()})"))

    def test_only_before_window_plays_cannot_pass(self):
        self.assertFalse(self.replay("vC.addEventListener('timeupdate',()=>{if(vC.currentTime>=4)vO.pause()})"))

    def test_fast_original_playback_cannot_pass(self):
        self.assertFalse(self.replay("vO.playbackRate=4"))


class ReplayTrace(unittest.TestCase):
    def replay(self, before=True, after=True, rate=1):
        def event(kind, t, clock, paused=False, seeking=False, id="vOrig"):
            return dict(id=id, kind=kind, t=t, clock=clock, paused=paused, seeking=seeking,
                        rate=rate, src="fixture")
        events = [event("play", 2, 0, id="vCut"), event("play", 0, 0)]
        for clock in range(50, 2000, 50):
            events.append(event("progress", min(2, clock/1000*rate) if before else 0, clock, paused=not before))
        events += [event("seeking", 2, 2000, seeking=True), event("seeked", 2, 2001)]
        for clock in range(2050, 4001, 50):
            events.append(event("progress", 2+min(2, (clock-2000)/1000*rate) if after else 2, clock, paused=not after))
        events.append(event("pause", 6, 4001, paused=True, id="vCut"))
        p = MagicMock()
        row, video, rules = MagicMock(), MagicMock(), MagicMock()
        row.count.return_value = 1
        row.nth.return_value = row
        row.locator.return_value = row
        row.is_visible.return_value = True
        row.inner_text.return_value = "00:04"
        rules.count.return_value = 9
        video.evaluate.side_effect = lambda code: 8 if "duration" in code else 6
        p.locator.side_effect = lambda selector: rules if selector == "#ruleRows tr" else video if selector in ("#vCut", "#vOrig") else row
        p.evaluate.return_value = events
        expected = dict(rules=[], edl=dict(duration=8, cuts=[dict(out_t=4, src_before=4, src_after=5)]),
                        excerpts=dict(cuts=[dict(before=dict(src_s=2, src_e=4, x_s=0), after=dict(src_s=5, src_e=7, x_s=2))]))
        def require(ok):
            if not ok:
                raise AssertionError("replay rejected")
        scope = dict(p=p, expected=expected, require=require, binding=lambda *a: None, media_url=lambda *a: None)
        node = next(n for n in ast.walk(ast.parse(d8.BROWSER)) if isinstance(n, ast.FunctionDef) and n.name == "replay")
        exec(compile(ast.Module(body=[node], type_ignores=[]), "D8 replay", "exec"), scope)
        scope["replay"]()

    def test_complete_source_trace_passes(self):
        self.replay()

    def test_paused_original_trace_fails(self):
        with self.assertRaises(AssertionError):
            self.replay(before=False, after=False)

    def test_each_source_window_requires_progress(self):
        for before, after in ((False, True), (True, False)):
            with self.subTest(before=before, after=after), self.assertRaises(AssertionError):
                self.replay(before=before, after=after)

    def test_fast_source_trace_fails(self):
        with self.assertRaises(AssertionError):
            self.replay(rate=4)


class StationaryRevision(unittest.TestCase):
    setUp = media.D8MediaRegressions.setUp
    measure = media.D8MediaRegressions.measure

    def ffmpeg(self, *argv):
        argv = tuple(a.replace("X/8+T*5", "X/8").replace("Y/7+T*4", "Y/7") for a in argv)
        media.D8MediaRegressions.ffmpeg(self, *argv)

    def test_matching_stationary_footage_with_revised_speech_passes(self):
        ok, detail = self.measure("stationary")
        self.assertTrue(ok, detail)

    def test_stationary_footage_with_old_speech_still_fails(self):
        media.D8MediaRegressions.test_new_frames_with_base_audio_cannot_pass(self)

    def test_unrelated_frames_with_revised_speech_still_fail(self):
        final = self.new / "final-9x16.mp4"
        saved = self.root / "revised.mp4"
        final.rename(saved)
        self.ffmpeg("-f", "lavfi", "-i", "testsrc2=s=270x480:r=30:d=2", "-i", str(saved),
                    "-map", "0:v:0", "-map", "1:a:0", "-c:v", "libx264", "-c:a", "copy", str(final))
        self.assertFalse(self.measure("unrelated")[0])


class OfflineStylesheets(unittest.TestCase):
    setUp = fixtures.D8Acceptance.setUp
    write = fixtures.D8Acceptance.write
    stub_page = fixtures.D8Acceptance.stub_page

    def offline(self, css):
        self.stub_page()
        page = self.pack / "review.html"
        page.write_text(page.read_text() + '<link rel="stylesheet" href="css/main.css">')
        self.write("css/main.css", css)
        # Exercise the static asset sink; browser/media behavior has separate real fixtures.
        with patch.object(d8, "script_network", return_value=[]), \
             patch.object(d8, "browser_probe", return_value={"checks": {"offline": True, "links_events": True}}):
            return d8.review_parts(self.ctx, "v1")[0]

    def test_nested_local_imports_resolve_from_the_importing_file(self):
        self.write("css/nested/theme.css", '@import "../base.css"; .x{background:url("../../tile.svg")}')
        self.write("css/base.css", ".x{color:blue}")
        self.write("tile.svg", '<svg xmlns="http://www.w3.org/2000/svg"/>')
        part = self.offline('@import url("nested/theme.css") screen;')
        self.assertTrue(part[1], part)
        self.assertIn(self.ctx.rel(self.pack / "css/base.css"), self.ctx.inputs)

    def test_import_cycle_terminates_and_still_scans_every_file(self):
        self.write("css/other.css", '@import "main.css";')
        part = self.offline('@import "other.css";')
        self.assertTrue(part[1], part)

    def test_embedded_data_and_fragment_urls_remain_offline(self):
        part = self.offline('.x{background:url(data:image/svg+xml;base64,PHN2Zy8+);filter:url(#mask)}')
        self.assertTrue(part[1], part)

    def test_escaped_import_and_url_names_still_resolve(self):
        self.write("css/base.css", ".x{color:blue}")
        part = self.offline(r'@\69mport u\72l("base.css");')
        self.assertTrue(part[1], part)

    def test_missing_escaping_and_network_destinations_fail_recursively(self):
        outside = self.root / "outside.css"
        outside.write_text(".x{color:red}")
        (self.pack / "css").mkdir(exist_ok=True)
        (self.pack / "css/escape.css").symlink_to(outside)
        for css in ('@import "missing.css";', '@import "../../outside.css";',
                    '@import "escape.css";', '@import "https://example.invalid/a.css";',
                    '@import url(//example.invalid/a.css);',
                    r'@\69mport "https://example.invalid/a.css";',
                    r'.x{background:u\72l(\68ttps://example.invalid/a.svg)}',
                    '.x{background:url("missing.svg")}', '.x{background:url("../../outside.css")}',
                    '.x{background:url("https://example.invalid/a.svg")}'):
            with self.subTest(css=css):
                self.write("css/nested.css", css)
                self.assertFalse(self.offline('@import "nested.css";')[1])


if __name__ == "__main__":
    unittest.main()

"""A4 inventories subtitles and probes playlists with their local dependencies."""
import importlib.util
from pathlib import Path
import unittest
import wave


spec = importlib.util.spec_from_file_location("a4_subtitle_support", Path(__file__).with_name("test_a4_acceptance.py"))
support = importlib.util.module_from_spec(spec)
spec.loader.exec_module(support)
a4 = support.a4
VTT = "WEBVTT\n\n00:00:00.000 --> 00:00:00.200\nCaption text.\n"


class A4SubtitlesAndPlaylists(unittest.TestCase):
    setUp = support.A4Acceptance.setUp
    write = support.A4Acceptance.write
    routing = support.A4Acceptance.routing
    evaluate = support.A4Acceptance.evaluate
    assert_rejected = support.A4Acceptance.assert_rejected

    def index(self, rel):
        self.items.append({"id": "output-" + str(len(self.items)), "path": rel, "sha256": self.ctx.sha(rel)})
        self.write("assets/INDEX.json", {"assets": self.items})

    def update_readme(self):
        self.write("README.md", "| ID | SHA-256 |\n|---|---|\n" + "\n".join(
            f"| {a['id']} | {a['sha256']} |" for a in self.items))

    def test_subtitle_streams_require_index_and_readme_entries(self):
        for name in ("captions.vtt", "captions", "captions.dat"):
            with self.subTest(name=name):
                rel = "07-outputs/acceptance-01/" + name
                self.write(rel, VTT)
                self.assert_rejected("every asset and output")
                self.index(rel)
                self.assert_rejected("README.md indexes")
                self.update_readme()
                self.assertTrue(self.evaluate()["passed"])

    def test_subtitle_formats_still_need_indexing_when_malformed(self):
        for ext in ("vtt", "srt", "ass", "ssa", "sub", "ttml", "dfxp", "scc", "sbv", "smi", "stl", "sup"):
            with self.subTest(ext=ext):
                rel = "07-outputs/acceptance-01/captions." + ext
                self.write(rel, "damaged subtitle output")
                try:
                    self.assert_rejected("every asset and output")
                finally:
                    (self.root / rel).unlink()

    def test_subtitle_stream_cannot_use_the_licence_metadata_exemption(self):
        self.write("assets/audio/LICENCES.md", VTT)
        self.assert_rejected("every asset and output")

    def test_concat_preserves_adjacent_nested_and_parent_dependencies(self):
        rel = "07-outputs/acceptance-01/segment.wav"
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        with wave.open(str(path), "wb") as audio:
            audio.setparams((1, 2, 8000, 0, "NONE", "not compressed"))
            audio.writeframes(b"\0\0" * 1600)
        self.index(rel)
        for playlist, segment in (("adjacent.ffconcat", "segment.wav"),
                                  ("nested/parent.ffconcat", "../segment.wav"),
                                  ("nested.ffconcat", "nested/../segment.wav")):
            with self.subTest(playlist=playlist):
                rel = "07-outputs/acceptance-01/" + playlist
                self.write(rel, "ffconcat version 1.0\nfile '" + segment + "'\n")
                self.index(rel)
        self.update_readme()
        self.assertTrue(self.evaluate()["passed"])

    def test_missing_concat_dependency_remains_a_measurement_failure(self):
        rel = "07-outputs/acceptance-01/missing.ffconcat"
        self.write(rel, "ffconcat version 1.0\nfile 'missing.wav'\n")
        with self.assertRaises(a4.checklib.MeasureError):
            a4._output_media(self.ctx, self.root / rel)

    def test_disguised_hls_preserves_its_relative_segments(self):
        rel = "07-outputs/acceptance-01/segment.ts"
        self.write(rel, "")
        result = self.ctx.sh(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i",
                              "color=s=32x32:r=25:d=0.4", "-c:v", "mpeg2video", "-f", "mpegts",
                              str(self.root / rel)], cache=False)
        self.assertTrue(result.ok, result.out)
        self.index(rel)
        rel = "07-outputs/acceptance-01/playlist.dat"
        self.write(rel, "#EXTM3U\n#EXT-X-TARGETDURATION:1\n#EXTINF:0.4,\nsegment.ts\n#EXT-X-ENDLIST\n")
        self.assert_rejected("every asset and output")
        self.index(rel)
        self.assert_rejected("README.md indexes")
        self.update_readme()
        self.assertTrue(self.evaluate()["passed"])


if __name__ == "__main__":
    unittest.main()

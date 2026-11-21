"""A4 inventories disguised media and binds visible README IDs to asset digests."""
import importlib.util
import json
from pathlib import Path
import unittest
from unittest.mock import patch


spec = importlib.util.spec_from_file_location("a4_output_support", Path(__file__).with_name("test_a4_acceptance.py"))
support = importlib.util.module_from_spec(spec)
spec.loader.exec_module(support)
a4 = support.a4


class A4OutputAndReadme(unittest.TestCase):
    setUp = support.A4Acceptance.setUp
    write = support.A4Acceptance.write
    routing = support.A4Acceptance.routing
    evaluate = support.A4Acceptance.evaluate
    assert_rejected = support.A4Acceptance.assert_rejected

    def test_transport_stream_with_unknown_extension_requires_both_indexes(self):
        rel = "07-outputs/week-02/clip.dat"
        path = self.root / rel
        path.parent.mkdir(parents=True)
        result = self.ctx.sh(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "color=s=32x32:r=25:d=0.4",
                              "-c:v", "mpeg2video", "-f", "mpegts", str(path)], cache=False)
        self.assertTrue(result.ok, result.out)
        self.assertEqual(a4._file_mime(self.ctx, path), "application/octet-stream")
        self.assert_rejected("every asset and output")
        self.items.append({"id": "transport-output", "path": rel, "sha256": self.ctx.sha(path)})
        self.write("assets/INDEX.json", {"assets": self.items})
        self.assert_rejected("README.md indexes")
        self.write("README.md", self.readme + "\n".join(f"| {a['id']} | {a['sha256']} |" for a in self.items))
        self.assertTrue(self.evaluate()["passed"])

    def test_unknown_output_probe_failure_cannot_be_excluded(self):
        path = self.root / "07-outputs/unknown.dat"
        path.write_bytes(b"not a media format")
        original = self.ctx.sh
        cases = [(127, "unavailable", {}), (0, "{}", {}), (0, "not JSON", {}),
                 (0, '{"streams": [null]}', {}),
                 (0, '{"streams": []}', {"timed_out": True}),
                 (0, '{"streams": []}', {"truncated": True}),
                 (1, json.dumps({"error": {"code": -13}}), {}),
                 (1, json.dumps({"streams": [{"codec_type": "audio"}], "error": {"code": -1094995529}}), {})]
        for rc, output, flags in cases:
            with self.subTest(rc=rc, output=output, flags=flags):
                def sh(argv, **kwargs):
                    return support.Cmd(argv, rc, output, 0, **flags) if argv[0] == "ffprobe" else original(argv, **kwargs)

                with patch.object(self.ctx, "sh", side_effect=sh):
                    with self.assertRaises(a4.checklib.MeasureError):
                        a4._output_media(self.ctx, path)

    def test_plain_text_output_is_not_video_from_its_extension(self):
        self.write("07-outputs/week-02/notes.txt", "Notes about this run.\n" * 100)
        self.assertTrue(self.evaluate()["passed"])

    def test_inline_markdown_readme_pairs_pass(self):
        for template in ("{id}: __{sha256}__", "__{id}__: __{sha256}__",
                         "__`{id}`__: __`{sha256}`__", "[{id}](#asset): __{sha256}__"):
            with self.subTest(template=template):
                self.write("README.md", "\n\n".join(template.format(**a) for a in self.items))
                self.assertTrue(self.evaluate()["passed"])

    def test_formatted_wrong_and_grouped_readme_pairs_still_fail(self):
        a, b = self.items
        for text in (f"__{a['id']}__ __{b['sha256']}__; __{b['id']}__ __{a['sha256']}__",
                     f"__{a['id']}__, __{b['id']}__: __{a['sha256']}__, __{b['sha256']}__"):
            with self.subTest(text=text):
                self.write("README.md", text)
                self.assert_rejected("README.md indexes")

    def test_formatted_table_cells_and_escaped_pipes_preserve_asset_pair(self):
        digest = "a" * 64
        for separator in ("-", "---"):
            with self.subTest(separator=separator):
                text = ("| __ID__ | Note | __Source SHA-256__ | __Asset SHA-256__ |\n" +
                        "|" + "|".join([separator] * 4) + "|\n" +
                        f"| __asset_alpha__ | source \\| note | {'0' * 64} | __{digest}__ |\n")
                self.assertEqual(a4._readme_pairs(text, {"asset_alpha"}), {("asset_alpha", digest)})

    def test_table_pairs_use_declared_asset_hash_column(self):
        for headings in (("ID", "Source SHA-256", "Asset SHA-256"),
                         ("Asset SHA-256", "Source SHA-256", "ID"),
                         ("ID", "SHA-256", "Asset SHA-256"),
                         ("ID", "Source SHA-256", "SHA-256")):
            for outer in (True, False):
                with self.subTest(headings=headings, outer=outer):
                    rows = [list(headings), ["---"] * 3]
                    for item in self.items:
                        rows.append([item["id"] if h == "ID" else item["sha256"] if
                                     h == "Asset SHA-256" or h == "SHA-256" and "Asset SHA-256" not in headings
                                     else "0" * 64 for h in headings])
                    self.write("README.md", "\n".join(("| " if outer else "") + " | ".join(row) +
                                                      (" |" if outer else "") for row in rows))
                    self.assertTrue(self.evaluate()["passed"])

    def test_source_or_note_digest_cannot_replace_declared_asset_hash(self):
        for asset in ("", "0" * 64):
            with self.subTest(asset=asset):
                self.write("README.md", "| ID | Source SHA-256 | Asset SHA-256 | Note |\n|---|---|---|---|\n" +
                           "\n".join(f"| {a['id']} | {a['sha256']} | {asset} | {a['sha256']} |" for a in self.items))
                self.assert_rejected("README.md indexes")
        self.write("README.md", "| ID | Source SHA-256 |\n|---|---|\n" +
                   "\n".join(f"| {a['id']} | {a['sha256']} |" for a in self.items))
        self.assert_rejected("README.md indexes")


if __name__ == "__main__":
    unittest.main()

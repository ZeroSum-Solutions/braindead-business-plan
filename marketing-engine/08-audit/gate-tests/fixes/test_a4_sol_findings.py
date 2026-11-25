"""A4 bypass regressions; all fixtures and subprocess outputs stay in temporary folders."""
import importlib.util
import json
from pathlib import Path
import struct
import unittest


spec = importlib.util.spec_from_file_location("a4_test_support", Path(__file__).with_name("test_a4_acceptance.py"))
support = importlib.util.module_from_spec(spec)
spec.loader.exec_module(support)
a4 = support.a4


def desktop_metadata():
    data = bytearray(8196)
    struct.pack_into(">I4sIII16s", data, 0, 1, b"Bud1", 2048, 2048, 2048, bytes(16))
    struct.pack_into(">IIIII", data, 36, 2, 0, 0, 1, 4096)
    struct.pack_into(">II3I", data, 2052, 3, 0, 2048 | 11, 32 | 5, 4096 | 12)
    struct.pack_into(">IB4sI", data, 3084, 1, 4, b"DSDB", 1)
    return bytes(data)


class A4SolFindings(unittest.TestCase):
    setUp = support.A4Acceptance.setUp
    write = support.A4Acceptance.write
    routing = support.A4Acceptance.routing
    evaluate = support.A4Acceptance.evaluate
    assert_rejected = support.A4Acceptance.assert_rejected

    def test_escaped_command_pipe_cannot_supply_an_empty_fallback(self):
        for left, right in (("|", "|"), ("", ""), ("|", ""), ("", "|")):
            with self.subTest(left=left, right=right):
                self.write("02-stack/STACK.md", "\n".join(left + line + right for line in (
                    " Tool | Command | Fallback ", "---|---|---", r" uv | printf a \| b | ",
                    " whisper-cli | transcribe | none ")))
                self.assert_rejected("STACK.md names")

    def test_escaped_command_pipe_preserves_a_real_fallback(self):
        text = "| Tool | Command | Fallback |\n|---|---|---|\n| uv | printf a \\| b | local runner |\n"
        self.write("02-stack/STACK.md", text + "| whisper-cli | transcribe | none |\n")
        self.assertTrue(self.evaluate()["passed"])
        self.assertEqual(a4._md_rows(text, {"tool", "command"}),
                         [(["uv", "printf a | b"], "local runner")])

    def test_escaped_routing_note_cannot_supply_a_fallback(self):
        self.write("04-agents/ROUTING.md", "| Key | Note | Fallback |\n|---|---|---|\n"
                   "| model-alpha | alpha \\| model-beta | |\n| model-beta | terminal | none |\n")
        self.assert_rejected("ROUTING.md names")

    def test_even_backslashes_leave_a_real_column_separator(self):
        text = "| Tool | Command | Fallback |\n|---|---|---|\n" + r"| uv | printf a \\| none |" + "\n"
        self.assertEqual(a4._md_rows(text, {"tool"}), [(["uv"], "none")])

    def test_escaped_final_pipe_is_cell_content(self):
        text = "Tool | Fallback\n---|---\n" + r"uv | local \|" + "\n"
        self.assertEqual(a4._md_rows(text, {"tool"}), [(["uv"], "local |")])

    def test_header_prefixed_mp3_is_not_exempt_from_either_index(self):
        audio = self.root / "audio.mp3"
        command = self.ctx.sh(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono",
                               "-t", "0.2", "-c:a", "libmp3lame", str(audio)], cache=False)
        self.assertTrue(command.ok, command.out)
        path = self.root / "assets/.DS_Store"
        path.write_bytes(b"\0\0\0\1Bud1" + audio.read_bytes())
        probe = self.ctx.sh(["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(path)], cache=False)
        self.assertTrue(probe.ok, probe.out)
        self.assertTrue(any(s.get("codec_type") == "audio" for s in json.loads(probe.out)["streams"]))
        self.assert_rejected("every asset and output")
        item = {"id": "disguised-audio", "path": "assets/.DS_Store", "sha256": self.ctx.sha(path)}
        self.items.append(item)
        self.write("assets/INDEX.json", {"assets": self.items})
        self.assert_rejected("README.md indexes")
        self.write("README.md", self.readme + "\n".join(f"| {a['id']} | {a['sha256']} |" for a in self.items))
        self.assertTrue(self.evaluate()["passed"])

    def test_complete_desktop_metadata_is_exempt(self):
        (self.root / "assets/.DS_Store").write_bytes(desktop_metadata())
        self.assertTrue(self.evaluate()["passed"])

    def test_allocator_may_reserve_more_than_the_tree_page_size(self):
        data = bytearray(desktop_metadata() + bytes(8192))
        struct.pack_into(">I", data, 2068, 8192 | 13)
        self.assertTrue(a4._ds_store(bytes(data)))

    def test_complete_records_are_required_not_just_an_allocator_header(self):
        for kind, value in ((b"bool", b"\1"), (b"long", bytes(4)), (b"shor", bytes(4)),
                            (b"type", b"icnv"), (b"comp", bytes(8)), (b"dutc", bytes(8)),
                            (b"blob", struct.pack(">I", 3) + b"abc"),
                            (b"ustr", struct.pack(">I", 3) + "abc".encode("utf-16be"))):
            with self.subTest(kind=kind):
                data = bytearray(desktop_metadata())
                struct.pack_into(">I", data, 44, 1)
                struct.pack_into(">I", data, 4104, 1)
                record = struct.pack(">I", 1) + "x".encode("utf-16be") + b"note" + kind + value
                data[4108:4108 + len(record)] = record
                self.assertTrue(a4._ds_store(bytes(data)))
                data[4118:4122] = b"junk"
                self.assertFalse(a4._ds_store(bytes(data)))

    def test_incomplete_and_corrupt_desktop_metadata_need_indexing(self):
        good = desktop_metadata()
        invalid = [good[:8], b"\0\0\0\1Bud1" + bytes(24), good[:3097], good + b"unregistered payload"]
        for offset, value in ((16, 4096), (2052, 1000), (3093, 99), (36, 99), (44, 1), (4100, 99)):
            corrupt = bytearray(good)
            struct.pack_into(">I", corrupt, offset, value)
            invalid.append(corrupt)
        for n, data in enumerate(invalid):
            with self.subTest(case=n):
                (self.root / "assets/.DS_Store").write_bytes(data)
                self.assert_rejected("every asset and output")


if __name__ == "__main__":
    unittest.main()

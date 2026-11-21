"""D1 logo-only watermarks and rendered WebVTT text; fixtures stay in temporary directories."""
import base64
import http.client
import importlib.util
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from PIL import Image, ImageDraw

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("d1_logos", ENGINE / "08-audit/checks/D1.py")
d1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d1)

LAYOUT = ("level\tleft\ttop\twidth\theight\tconf\ttext\n"
          "1\t0\t0\t2160\t3840\t-1\t\n"
          "5\t600\t2200\t360\t120\t96\tCanva\n")


class D1LogosAndVtt(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "d1-logos")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "D1")

    def caption(self, cue, text="Canva", layout=LAYOUT):
        cues = d1.capmeasure.cue_texts("WEBVTT\n\n00:00:00.000 --> 00:00:01.000\n" + cue + "\n")
        with patch.object(self.ctx, "sh", return_value=Cmd([], 0, layout, 0)):
            return d1.caption_content(self.ctx, self.root / "caption.png", 0.5, cues, text)

    def test_rendered_markup_matches_ocr(self):
        for cue in ("<c>Canva</c>", "<c.brand><b>Canva</b></c>", "<v Narrator>Canva</v>",
                    "<lang en>Canva</lang>", "<00:00:00.250>Canva", "Can&#118;a"):
            with self.subTest(cue=cue):
                self.assertTrue(self.caption(cue))

    def test_entities_are_decoded_after_markup_is_stripped(self):
        # Escaped angle brackets are visible caption text, not formatting.
        self.assertFalse(self.caption("&lt;c&gt;Canva&lt;/c&gt;"))

    def test_markup_does_not_exempt_attribution_or_wrong_content(self):
        self.assertFalse(self.caption("<v Canva>Other words</v>"))
        layout = LAYOUT.replace("Canva", "Made with Canva")
        self.assertFalse(self.caption("<c>Made with Canva</c>", "Made with Canva", layout))

    def scan(self, *, logo_frame=None, corner_logo=False, mode="pixels", remote=False, unavailable=False, caption=None):
        seen = []
        if caption is not None:
            path = self.ctx.path(d1.daylib.rel("v1", "captions.vtt"))
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("WEBVTT\n\n00:00:00.000 --> 00:00:01.000\n" + caption + "\n")

        class Connection:
            def __init__(inner, host, port, timeout):
                if (host, port) != ("127.0.0.1", 11434):
                    raise AssertionError("only loopback vision is allowed")

            def request(inner, method, route, body, headers):
                if unavailable:
                    raise OSError("vision unavailable")
                payload = json.loads(body)
                if method != "POST" or route not in ("/api/show", "/api/chat"):
                    raise AssertionError("unexpected vision route")
                if route == "/api/show":
                    inner.body = {"capabilities": ["vision"], "remote_host": "cloud" if remote else ""}
                    return
                png = base64.b64decode(payload["messages"][0]["images"][0])
                with Image.open(io.BytesIO(png)) as image:
                    seen.append(image.getpixel((0, 0)))
                    w, h = image.size
                    marked = image.convert("L").crop((int(w * .7), int(h * .7), w, h)).getextrema()[1] > 200
                verdict = "watermark" if marked else "clean"
                if mode == "blind":
                    verdict = "clean"
                elif mode == "always_marked":
                    verdict = "watermark"
                elif mode == "uncertain" and len(seen) > 2:
                    verdict = "uncertain"
                elif mode == "malformed" and len(seen) > 2:
                    verdict = False
                inner.body = {"message": {"content": json.dumps({"verdict": verdict})}}

            def getresponse(inner):
                return inner

            status = 200

            def read(inner, limit):
                return json.dumps(inner.body).encode()

            def close(inner):
                pass

        def frame(path, marked, index):
            image = Image.new("RGB", (1080, 1920), (24, 28, 32))
            image.putpixel((0, 0), (index, 0, 0))
            if marked:
                draw = ImageDraw.Draw(image)
                draw.line([(840, 1710), (1020, 1710), (840, 1830), (1020, 1830)], fill="white", width=14)
                draw.line([(840, 1710), (1020, 1830)], fill="white", width=14)
            image.save(path)

        def sh(argv, **kw):
            if argv[0] == "ffprobe":
                return Cmd(argv, 0, json.dumps({"streams": [{"nb_read_frames": "3"}]}), 0)
            if argv[0] == "ffmpeg":
                target = str(argv[-1])
                if "%" in target:
                    for i in range(3):
                        frame(Path(target % i), i == logo_frame, 10 + i)
                else:
                    frame(Path(target), corner_logo, 20)
                return Cmd(argv, 0, "", 0)
            if argv[0] == d1.TESS:
                if caption is not None and Path(argv[1]).stem.isdigit():
                    return Cmd(argv, 0, LAYOUT if "tsv" in argv else "Canva", 0)
                return Cmd(argv, 0, "", 0)  # Successful OCR sees no text in the symbol.
            raise AssertionError("unexpected media command")

        probe = {"format": {"duration": "20"}, "streams": [{"codec_type": "video"}]}
        with patch.object(d1.checklib, "probe", return_value=probe), patch.object(self.ctx, "sh", side_effect=sh), \
                patch.object(http.client, "HTTPConnection", Connection):
            result = d1.watermark_part(self.ctx, "v1", self.root)
        return result, seen

    def test_no_matching_ocr_cannot_clear_logo_on_last_frame(self):
        result, _ = self.scan(logo_frame=2)
        self.assertFalse(result[1], result)
        self.assertIn("logo", result[2].lower())

    def test_enlarged_corner_also_gets_visual_inspection(self):
        result, _ = self.scan(corner_logo=True)
        self.assertFalse(result[1], result)

    def test_clean_pixels_require_complete_visual_coverage(self):
        result, seen = self.scan()
        self.assertTrue(result[1], result)
        self.assertTrue({(10, 0, 0), (11, 0, 0), (12, 0, 0), (20, 0, 0)} <= set(seen))

    def test_blind_detector_fails_planted_nontext_control(self):
        result, _ = self.scan(mode="blind")
        self.assertFalse(result[1], result)

    def test_detector_cannot_reject_the_clean_caption_control(self):
        self.assertFalse(self.scan(mode="always_marked")[0][1])

    def test_caption_markup_is_accepted_through_watermark_sink(self):
        result, _ = self.scan(caption="<v Narrator><c.brand>Can&#118;a</c></v>")
        self.assertTrue(result[1], result)

    def test_unavailable_local_vision_cannot_pass(self):
        self.assertFalse(self.scan(unavailable=True)[0][1])

    def test_remote_model_is_refused(self):
        result, seen = self.scan(remote=True)
        self.assertFalse(result[1], result)
        self.assertEqual(seen, [])

    def test_uncertain_or_malformed_frame_verdict_cannot_pass(self):
        for mode in ("uncertain", "malformed"):
            with self.subTest(mode=mode), tempfile.TemporaryDirectory() as tmp:
                self.root = Path(tmp)
                self.assertFalse(self.scan(mode=mode)[0][1])


if __name__ == "__main__":
    unittest.main()

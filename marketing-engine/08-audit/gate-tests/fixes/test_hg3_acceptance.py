"""HG3 acceptance sinks: every file and video needs authentic scan coverage."""
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from _lib import secrets_scan
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("hg3_acceptance", ENGINE / "08-audit/checks/HG3.py")
hg3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg3)


class HG3Acceptance(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.shared = Shared(self.root, "hg3-test")
        self.addCleanup(self.shared.close)
        self.ctx = Ctx(self.shared, "HG3")
        self.calls = []
        self.out = "07-outputs/acceptance-01/day01/v1"
        for rel in ("review.html", "manifest.json"):
            self.write(f"{self.out}/{rel}", "{}")
        for rel in ("08-audit/acceptance-01/checks/X.json", "data/runs.jsonl", "data/audit.jsonl", "data/_rehearsal/runs.jsonl"):
            self.write(rel, "{}\n")
        self.video = self.root / self.out / "final-9x16.mp4"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "lavfi", "-i", "color=s=64x64:r=2:d=7",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", str(self.video)], check=True, capture_output=True)
        self.report = {"schema": "redactions-v1", "video": self.video.name, "video_sha256": self.ctx.sha(self.video),
                       "fps": 2, "duration_s": 7, "frames": 14, "frames_expected": 14, "ocr_frames": 14,
                       "jev_frames": 3, "jev_expected": 3, "jev_ok": True,
                       "jev_p": {"0.0": 0.01, "3.0": 0.02, "6.0": 0.03},
                       "hits": [], "unmasked_hits": 0, "pending_masks": []}
        self.save_report()
        self.git("init", "-q")
        self.git("add", ".")
        self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "clean baseline")

    def write(self, rel, text):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
        return p

    def git(self, *args):
        return subprocess.run(["git", *args], cwd=self.root, check=True, capture_output=True)

    def save_report(self):
        self.write(f"{self.out}/redactions.json", json.dumps(self.report))

    def engine(self, *args, **kwargs):
        self.assertEqual(args[:2], ("scan", "secrets"))
        base = self.ctx.path(args[2])
        hits = [{"file": name, "kind": h.kind} for name, h in secrets_scan.scan_tree(base)]
        return Cmd(list(args), int(bool(hits)), json.dumps({"clean": not hits, "hits": hits}), 0)

    def jev(self, images, questions):
        self.calls.extend(images)
        return {"secret": 0.01}

    def check(self):
        with patch.object(self.ctx, "engine", side_effect=self.engine), patch.object(hg3.checklib, "jev_noul", side_effect=self.jev):
            return hg3.run(self.ctx)

    def part(self, result, phrase):
        return next(p for p in result["parts"] if phrase in p["name"])

    def test_clean_complete_evidence_passes(self):
        self.assertTrue(self.check()["passed"])

    def test_quoted_prefixed_credentials_fail_the_current_file_scan(self):
        text = "\n".join(prefix + name + "=" + quote + "".join(("orchard", "meadow")) + quote
                         for prefix in ("SERVICE_", "export APP_")
                         for name in ("TOKEN", "API_KEY", "PASSWORD", "SECRET", "PASSWD") for quote in (chr(34), chr(39)))
        self.write("quoted.env", text)
        result = self.check()
        self.assertFalse(self.part(result, "own patterns over every text file")["ok"])

    def test_deleted_quoted_prefixed_credentials_fail_history(self):
        p = self.write("quoted.env", "\n".join("SERVICE_" + name + "=" + quote + "".join(("orchard", "meadow")) + quote
                       for name in ("TOKEN", "API_KEY", "PASSWORD", "SECRET", "PASSWD") for quote in (chr(34), chr(39))))
        self.git("add", ".")
        self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "quoted fixture")
        p.unlink()
        self.git("add", "-u")
        self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "remove fixture")
        self.assertFalse(hg3.history_part(self.ctx)[1])

    def test_inline_jev_question_schema_is_clean_in_files_and_history(self):
        self.write("questions.py", 'questions = {"secret": {"type": "noul", "instructions": '
                   '"Does the image in state key frame show any private credentials?"}}\n')
        self.git("add", ".")
        self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "question schema")
        self.assertTrue(self.check()["passed"])

    def test_selected_run_can_hold_the_only_argv_records(self):
        selected = self.root / "08-audit/acceptance-02"
        (self.root / "08-audit/acceptance-01").rename(selected)
        shared = Shared(self.root, "hg3-selected-test", "acceptance-02")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "HG3")
        self.assertTrue(self.check()["passed"])
        self.write("08-audit/acceptance-02/checks/X.json", json.dumps({"argv": ["--token", "".join(("orchard", "meadow"))]}))
        self.assertFalse(self.part(self.check(), "check records (argv)")["ok"])

    def test_product_film_without_redactions_is_independently_scanned(self):
        dst = self.root / "07-outputs/acceptance-01/product/film-16x9.mp4"
        dst.parent.mkdir(parents=True)
        shutil.copyfile(self.video, dst)
        self.assertTrue(self.check()["passed"])
        self.assertEqual(len(self.calls), 6)

    def test_product_film_private_frame_fails_fresh_jev(self):
        dst = self.root / "07-outputs/acceptance-01/product/v2/vertical-9x16.mp4"
        dst.parent.mkdir(parents=True)
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "lavfi", "-i", "color=c=white:s=64x64:r=2:d=1",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", str(dst)], check=True, capture_output=True)

        def judge(images, questions):
            raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(next(iter(images.values()))),
                                  "-pix_fmt", "gray", "-f", "rawvideo", "-"], check=True, capture_output=True).stdout
            return {"secret": 0.99 if max(raw) > 200 else 0.01}

        self.jev = judge
        self.assertFalse(self.part(self.check(), "fresh Jev scan")["ok"])

    def test_every_still_receives_a_fresh_privacy_scan(self):
        from PIL import Image

        for rel in ("stills/slide-01.png", "stills/cover-01.jpg", "product/v2/preview.webp"):
            dst = self.root / "07-outputs/acceptance-01" / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            Image.new("RGB", (64, 64), "black").save(dst)
        self.assertTrue(self.check()["passed"])
        self.assertEqual(len(self.calls), 6)

    def test_private_still_fails_jev_and_ocr_independently(self):
        from PIL import Image, ImageDraw, ImageFont

        dst = self.root / "07-outputs/acceptance-01/stills/slide-01.png"
        dst.parent.mkdir(parents=True)
        image = Image.new("RGB", (960, 240), "white")
        ImageDraw.Draw(image).text((20, 80), "PASSWORD = " + "".join(("orchard", "meadow")),
                                  fill="black", font=ImageFont.load_default(size=48))
        image.save(dst)
        result = self.check()
        self.assertFalse(self.part(result, "fresh OCR scan")["ok"])
        image = Image.new("RGB", (64, 64), "white")
        image.save(dst)

        def judge(images, questions):
            raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(next(iter(images.values()))),
                                  "-pix_fmt", "gray", "-f", "rawvideo", "-"], check=True, capture_output=True).stdout
            return {"secret": 0.99 if max(raw) > 200 else 0.01}

        self.jev = judge
        result = self.check()
        self.assertTrue(self.part(result, "fresh OCR scan")["ok"])
        self.assertFalse(self.part(result, "fresh Jev scan")["ok"])

    def test_unreadable_product_media_fails_closed(self):
        for rel in ("product/film-16x9.mp4", "stills/slide-01.png"):
            with self.subTest(media=rel):
                dst = self.write("07-outputs/acceptance-01/" + rel, "invalid media")
                try:
                    self.assertFalse(self.part(self.check(), "fresh OCR scan")["ok"])
                finally:
                    dst.unlink()

    def test_uncommitted_manifests_in_omitted_directories_fail(self):
        for folder in ("00-research", "09-mausbot", "new-directory"):
            with self.subTest(folder=folder):
                p = self.write(f"{folder}/manifest.json", json.dumps({"note": "sk-" + "Ab3" * 12}))
                try:
                    result = self.check()
                    self.assertFalse(result["passed"])
                    self.assertFalse(self.part(result, "own patterns over every text file")["ok"])
                finally:
                    p.unlink()

    def test_deleted_unquoted_assignment_in_history_fails(self):
        p = self.write("09-mausbot/old.env", "SERVICE_TOKEN=" + "Alpha9" * 3 + "\n")
        self.git("add", ".")
        self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "temporary fixture")
        p.unlink()
        self.git("add", "-u")
        self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "remove fixture")
        result = self.check()
        self.assertFalse(self.part(result, "full git history")["ok"])

    def test_second_final_video_cannot_borrow_first_report(self):
        shutil.copyfile(self.video, self.video.with_name("final-extra.mp4"))
        self.assertFalse(self.check()["passed"])

    def test_single_frame_report_cannot_claim_complete_coverage(self):
        self.report.update(frames=1, jev_frames=1)
        self.report.pop("jev_expected")
        self.report.pop("jev_p")
        self.save_report()
        self.assertFalse(self.check()["passed"])

    def test_probabilities_must_cover_the_actual_sample_times(self):
        for probabilities in ({"0.0": 0.01, "0": 0.02, "6.0": 0.03}, {"0.0": 0.01, "3.0": 0.02},
                              {"0.0": 0.01, "3.0": 0.02, "99.0": 0.03}):
            with self.subTest(keys=list(probabilities)):
                self.report["jev_p"] = probabilities
                self.save_report()
                self.assertFalse(self.check()["passed"])

    def test_invalid_or_flagged_probability_fails(self):
        for probability in (True, "0.01", -0.1, float("nan"), float("inf"), 0.85):
            with self.subTest(value=type(probability).__name__):
                self.report["jev_p"]["3.0"] = probability
                self.save_report()
                self.assertFalse(self.check()["passed"])

    def test_incomplete_ocr_evidence_fails(self):
        self.report["ocr_frames"] = 1
        self.save_report()
        self.assertFalse(self.check()["passed"])

    def excerpt(self, name="original-excerpts-360.mp4"):
        video = self.video.with_name(name)
        shutil.copyfile(self.video, video)
        self.report["excerpts"] = {**self.report, "video": name, "video_sha256": self.ctx.sha(video), "residual_hits": 0}
        self.save_report()
        return video

    def test_missing_excerpt_target_cannot_hide_actual_clip(self):
        self.excerpt()
        self.report["excerpts"]["video"] = "missing.mp4"
        self.save_report()
        self.assertFalse(self.check()["passed"])

    def test_second_excerpt_needs_its_own_evidence(self):
        video = self.excerpt()
        shutil.copyfile(video, video.with_name("original-excerpts-extra.mp4"))
        self.assertFalse(self.check()["passed"])

    def test_orphan_excerpt_without_final_still_needs_a_scan(self):
        self.excerpt()
        self.video.unlink()
        self.write("07-outputs/other/original-excerpts-360.mp4", "unscanned")
        result = self.check()
        self.assertIn("07-outputs/other/original-excerpts-360.mp4", self.part(result, "every final video")["detail"])

    def test_clean_excerpt_is_independently_spot_checked(self):
        self.excerpt()
        self.assertTrue(self.check()["passed"])
        self.assertEqual(len(self.calls), 6)

    def test_excerpt_alone_cannot_replace_required_final_video(self):
        self.excerpt()
        self.video.unlink()
        self.assertFalse(self.check()["passed"])

    def test_history_does_not_exempt_tracked_dependency_paths(self):
        self.write("node_modules/old.env", "SERVICE_TOKEN=" + "Alpha9" * 3 + "\n")
        self.git("add", ".")
        self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "tracked fixture")
        self.assertFalse(hg3.history_part(self.ctx)[1])

    def test_history_scans_nested_engine_bytes_on_other_refs(self):
        branch = self.git("branch", "--show-current").stdout.decode().strip()
        self.git("checkout", "-qb", "other-ref")
        self.write("marketing-engine/00-research/old.env", "SERVICE_TOKEN=" + "Alpha9" * 3 + "\n")
        self.git("add", ".")
        self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "branch fixture")
        self.git("checkout", "-q", branch)
        nested = self.root / "marketing-engine"
        nested.mkdir(exist_ok=True)
        shared = Shared(nested, "nested-hg3-test")
        self.addCleanup(shared.close)
        self.assertFalse(hg3.history_part(Ctx(shared, "HG3"))[1])

    def test_deleted_short_quoted_assignments_in_history_fail(self):
        text = "\n".join(name + " = " + json.dumps(value) for name, value in (
            ("password", "Ab9!" * 3), ("passwd", "Cd7?" * 2), ("PASSWORD", "Ef5@" * 5),
            ("api_key", "Gh3+" * 3), ("secret", "Ij1/" * 3), ("token", "Kl9=" * 3)))
        self.assertTrue(secrets_scan.scan_text(text))
        p = self.write("old-config.txt", text)
        self.git("add", ".")
        self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "quoted fixture")
        p.unlink()
        self.git("add", "-u")
        self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "remove quoted fixture")
        self.assertFalse(hg3.history_part(self.ctx)[1])
        for line in text.splitlines():
            self.assertTrue(hg3.scan_text(line))

    def test_deleted_card_assignment_in_history_fails(self):
        text = "card=" + "4" + "1" * 15 + "\n"
        self.assertTrue(secrets_scan.scan_text(text))
        p = self.write("old-card.txt", text)
        self.git("add", ".")
        self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "card fixture")
        p.unlink()
        self.git("add", "-u")
        self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "remove card fixture")
        self.assertFalse(hg3.history_part(self.ctx)[1])

    def test_forged_clean_probabilities_cannot_hide_opening_private_frame(self):
        staged = self.root / "opening.mp4"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "lavfi", "-i", "color=s=640x360:r=2:d=7",
                        "-vf", "drawbox=x=20:y=100:w=400:h=36:color=white:t=fill:enable='lt(t,1)'",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", str(staged)], check=True, capture_output=True)
        staged.replace(self.video)
        self.report["video_sha256"] = self.ctx.sha(self.video)
        self.save_report()

        def judge(images, questions):
            # An inert bright opening marker stands for private content in the local judge.
            self.calls.extend(images)
            raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(next(iter(images.values()))),
                                  "-pix_fmt", "gray", "-f", "rawvideo", "-"], check=True, capture_output=True).stdout
            return {"secret": 0.99 if max(raw) > 200 else 0.01}

        self.jev = judge
        self.assertFalse(self.check()["passed"])

    def test_fresh_scan_covers_all_required_frames(self):
        self.assertTrue(self.check()["passed"])
        self.assertEqual(len(self.calls), 3)

    def test_alphabetic_and_numeric_credentials_cannot_evade_patterns(self):
        for value in ("".join(("orchard", "meadow")), "".join(("1234", "5678"))):
            for text in ("PASSWORD=" + value, "SERVICE_TOKEN=" + value, "password=" + value,
                         "password: " + value, "--password " + value, "--token=" + value,
                         json.dumps(["--api-key", value])):
                with self.subTest(form=text.split(value)[0], value_type="numeric" if value.isdigit() else "alphabetic"):
                    self.assertTrue(hg3.scan_text(text), "credential pattern was missed")

    def test_deleted_alphabetic_and_numeric_credentials_fail_history(self):
        for value in ("".join(("orchard", "meadow")), "".join(("1234", "5678"))):
            clone = self.root / ("numeric" if value.isdigit() else "alphabetic")
            self.git("clone", "--quiet", self.root.as_uri(), str(clone))

            def git(*args):
                return subprocess.run(["git", *args], cwd=clone, check=True, capture_output=True)

            p = clone / "old.env"
            p.write_text("PASSWORD=" + value + "\n")
            git("add", ".")
            git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "credential fixture")
            p.unlink()
            git("add", "-u")
            git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "remove credential fixture")
            shared = Shared(clone, "credential-history-test")
            self.addCleanup(shared.close)
            self.assertFalse(hg3.history_part(Ctx(shared, "HG3"))[1])

    def test_shallow_history_cannot_claim_complete_coverage(self):
        p = self.write("old.env", "SERVICE_TOKEN=" + "Alpha9" * 3 + "\n")
        self.git("add", ".")
        self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "historical fixture")
        p.unlink()
        self.git("add", "-u")
        self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "remove historical fixture")
        clone = self.root / "shallow"
        self.git("clone", "--quiet", "--depth=1", self.root.as_uri(), str(clone))
        shared = Shared(clone, "shallow-hg3-test")
        self.addCleanup(shared.close)
        self.assertFalse(hg3.history_part(Ctx(shared, "HG3"))[1])

    def test_secret_between_jev_samples_fails_fresh_ocr(self):
        from PIL import Image, ImageDraw, ImageFont

        clean_video = self.video.read_bytes()
        for excerpt in (False, True):
            with self.subTest(excerpt=excerpt):
                self.video.write_bytes(clean_video)
                self.report["video_sha256"] = self.ctx.sha(self.video)
                target = self.excerpt() if excerpt else self.video
                for i in range(14):
                    image = Image.new("RGB", (960, 240), "white")
                    if i in (2, 3):
                        ImageDraw.Draw(image).text((20, 80), "PASSWORD = " + "".join(("orchard", "meadow")),
                                                   fill="black", font=ImageFont.load_default(size=48))
                    image.save(self.root / f"between-{i:02d}.png")
                staged = self.root / "between.mp4"
                subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-framerate", "2", "-i", str(self.root / "between-%02d.png"),
                                "-c:v", "libx264", "-pix_fmt", "yuv420p", str(staged)], check=True, capture_output=True)
                staged.replace(target)
                doc = self.report["excerpts"] if excerpt else self.report
                doc["video_sha256"] = self.ctx.sha(target)
                self.save_report()
                result = self.check()
                self.assertFalse(result["passed"])
                self.assertTrue(self.part(result, "own patterns over every text file")["ok"])
                self.assertFalse(self.part(result, "fresh OCR scan")["ok"])

    def test_every_decoded_frame_needs_successful_ocr(self):
        real_sh = self.ctx.sh
        for mode in ("command_error", "missing_text", "unreadable_text", "non_sample_frame"):
            with self.subTest(mode=mode):
                seen = []

                def sh(argv, **kwargs):
                    if argv[0] == "tesseract":
                        seen.append(Path(argv[1]).name)
                        if mode == "command_error" or (mode == "non_sample_frame" and Path(argv[1]).name == "f000003.png"):
                            return Cmd(argv, 1, "OCR failed", 0)
                        if mode == "missing_text":
                            return Cmd(argv, 0, "", 0)
                        result = real_sh(argv, **kwargs)
                        if mode == "unreadable_text":
                            Path(argv[2] + ".txt").write_bytes(b"\xff")
                        return result
                    return real_sh(argv, **kwargs)

                with patch.object(self.ctx, "sh", side_effect=sh):
                    result = self.check()
                self.assertFalse(result["passed"])
                self.assertEqual(set(seen), {f"f{i:06d}.png" for i in range(1, 15)})

    def test_incomplete_fresh_extraction_fails(self):
        real_sh = self.ctx.sh

        def sh(argv, **kwargs):
            result = real_sh(argv, **kwargs)
            if argv[0] == "ffmpeg" and argv[-1].endswith("f%06d.png"):
                next(Path(argv[-1]).parent.glob("f*.png")).unlink()
            return result

        with patch.object(self.ctx, "sh", side_effect=sh):
            self.assertFalse(self.check()["passed"])

    def test_credential_named_regex_expressions_are_clean_source_and_history(self):
        source = ('import re\nPATTERNS = {"café": 1, ' + repr("token") + ': re.compile(r"[a-z]+"),\n'
                  + repr("secret") + ': re.compile(r"[0-9]+"),}\n'
                  + "TOKEN" + ' = re.compile(r"[a-z]+")\n')
        self.write("patterns.py", source)
        self.assertFalse(secrets_scan.scan_text(source))
        self.assertFalse(hg3.scan_text(source, python_source=True))
        self.git("add", ".")
        self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "clean source")
        self.assertTrue(self.check()["passed"])

    def test_code_expression_cannot_hide_a_later_literal_credential(self):
        for assignment in ('token = ', 'TOKEN = ', 'config = {"token": '):
            source = 'import re\n' + assignment + 're.compile(r"[a-z]+")' + ('}' if '{' in assignment else '') + '\n'
            source += assignment + repr("".join(("orchard", "meadow"))) + ('}' if '{' in assignment else '') + '\n'
            self.assertTrue(hg3.scan_text(source, python_source=True))

    def test_call_shaped_plain_text_credentials_are_not_exempt(self):
        text = "PASSWORD=" + "orchard(meadow)" + "\n"
        self.assertTrue(hg3.scan_text(text))
        self.write("call-shaped.env", text)
        self.git("add", ".")
        self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "literal fixture")
        self.assertFalse(hg3.history_part(self.ctx)[1])

    def test_unparsed_source_and_credentials_inside_calls_are_not_exempt(self):
        prefix = "token" + ' = re.compile(r"[a-z]+")\n'
        self.assertTrue(hg3.scan_text(prefix + "invalid python ???\n", python_source=True))
        source = "token" + ' = re.compile("password=' + "".join(("orchard", "meadow")) + '")\n'
        self.assertTrue(hg3.scan_text(source, python_source=True))

    def assert_deleted_unassigned_fixture_fails_history(self, prefix, size):
        text = prefix + "AB3C" * size + "\n"
        self.assertTrue(secrets_scan.scan_text(text))
        p = self.write("historical-fixture.txt", text)
        self.git("add", ".")
        self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "historical fixture")
        p.unlink()
        self.git("add", "-u")
        self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "remove fixture")
        self.assertFalse(hg3.history_part(self.ctx)[1])

    def test_deleted_unassigned_fine_grained_github_token_fails_history(self):
        self.assert_deleted_unassigned_fixture_fails_history("github_" + "pat_", 12)

    def test_deleted_unassigned_temporary_aws_key_fails_history(self):
        self.assert_deleted_unassigned_fixture_fails_history("AS" + "IA", 4)

    def test_actual_excerpt_producer_keeps_the_last_scan_probabilities(self):
        from cut import run as cut_run

        src = self.root / "source-with-audio.mp4"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(self.video), "-f", "lavfi", "-i",
                        "anullsrc=r=48000:cl=mono", "-c:v", "copy", "-c:a", "aac", "-shortest", str(src)],
                       check=True, capture_output=True)
        dst = self.video.with_name(cut_run.EXCERPTS)
        with patch.object(cut_run.sens, "local_only", return_value=False), patch.object(
                cut_run.sens.jev, "ask", return_value={"answers": {"secret": {"noul": 0.01}}}):
            ex = cut_run.make_excerpts(src, {"cuts": [{"src_before": 3.5, "src_after": 3.5}]}, 7,
                                       self.root / "excerpt-work", dst, use_jev=True)
        doc = {"video": ex["video"], "video_sha256": ex["video_sha256"], **ex["scan"]}
        why, _ = hg3.video_evidence(self.ctx, dst, doc, excerpt=True)
        self.assertEqual(why, [], "the real producer must retain complete probabilities from its last scan")
        self.assertEqual(doc["jev_p"], {"0.0": 0.01, "3.0": 0.01})


if __name__ == "__main__":
    unittest.main()

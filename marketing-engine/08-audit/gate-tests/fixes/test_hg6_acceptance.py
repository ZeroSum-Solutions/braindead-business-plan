"""HG6 sink regressions: local media only; Jev's external boundary is replaced."""
import array
import hashlib
import importlib.util
import json
import math
import shutil
import subprocess
import sys
import tempfile
import unittest
import wave
from pathlib import Path
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from cut import provenance, render
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("hg6_acceptance", ENGINE / "08-audit/checks/HG6.py")
hg6 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg6)


class Fixture(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        shared = Shared(self.root, "hg6-test")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "HG6")

    def write(self, path, doc):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(doc))


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
class Audio(Fixture):
    def fixture(self, master=False):
        raw = self.root / "assets/raw/day-01"
        raw.mkdir(parents=True)
        self.pack = self.ctx.path(hg6.daylib.rel("v1"))
        self.pack.mkdir(parents=True)
        wav = raw / "voice.wav"
        samples = array.array("h", (int((2500 + (n // 1600 * 7919 % 6000)) * math.sin(n * .173)) for n in range(6 * 48000)))
        if sys.byteorder != "little":
            samples.byteswap()
        with wave.open(str(wav), "wb") as f:
            f.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
            f.writeframes(samples.tobytes())
        self.source = raw / "source.mp4"
        self.ff("-f", "lavfi", "-i", "color=s=64x64:r=30:d=6", "-i", wav,
                "-c:v", "libx264", "-c:a", "aac", "-b:a", "192k", "-shortest", self.source)
        self.doc = {"file": self.source.name, "sha256": self.ctx.sha(self.source), "kind": "phone_footage"}
        if master:
            self.doc["audio_master"] = {"file": wav.name, "sha256": self.ctx.sha(wav)}
        self.write(raw / "source.json", self.doc)
        # Non-native footage receives ingest's additional AAC encode before cutting.
        converted, pcm = self.root / "ingest.m4a", self.root / "pcm.wav"
        self.ff("-i", self.source, "-vn", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", converted)
        self.ff("-i", converted, "-vn", "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", pcm)
        edl = {"segments": [{"src_in": .5, "src_out": 5.5, "out_in": 0., "out_out": 5., "audio_until": 5.2}]}
        cut = render.assemble_audio(edl, pcm, self.root / "cut.wav")
        norm = self.root / "norm.wav"
        loud = render.loudnorm(cut, norm)
        self.final = self.pack / "final-9x16.mp4"
        render.mux(self.source, norm, self.final)
        self.rec = provenance.audio_provenance(raw, self.doc, tmp=self.root / "prov")
        self.report = {"audio_provenance": self.rec, "final_sha256": self.ctx.sha(self.final), "loudnorm": loud}
        self.write(self.pack / "edl.json", edl)
        self.write(self.pack / "render.json", self.report)
        self.write(self.pack / "manifest.json", {
            "inputs": [{"role": "source-footage", "path": str(self.source), "sha256": self.ctx.sha(self.source)}],
            "outputs": [{"path": "edl.json", "sha256": self.ctx.sha(self.pack / "edl.json")}],
            "ai_generated": master, "postable": not master})
        self.write(self.pack / "rights.json", {"source": "synthetic voice" if master else "recorded human voice"})

    def ff(self, *args):
        p = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", *map(str, args)],
                           capture_output=True, text=True, timeout=60)
        self.assertEqual(p.returncode, 0, p.stderr[-500:])

    def test_recorded_source_without_master_accepts_null_correlation(self):
        self.fixture()
        parts = hg6.provenance_parts(self.ctx)
        self.assertTrue(all(ok for _, ok, _ in parts), parts)

    def test_source_record_cannot_measure_an_unrelated_file(self):
        self.fixture(master=True)
        other = self.source.parent / "other.mp4"
        shutil.copyfile(self.source, other)
        self.doc.update(file=other.name, audio_master=None)
        self.write(self.source.parent / "source.json", self.doc)
        self.report["audio_provenance"] = provenance.audio_provenance(other.parent, self.doc, tmp=self.root / "other-prov")
        self.write(self.pack / "render.json", self.report)
        parts = hg6.provenance_parts(self.ctx)
        self.assertTrue(any(not ok for name, ok, _ in parts if name.startswith("the source audio is measured")), parts)

    def test_replaced_final_audio_fails_even_with_updated_final_hash(self):
        self.fixture(master=True)
        replacement = self.root / "replacement.mp4"
        self.ff("-i", self.final, "-f", "lavfi", "-i", "sine=frequency=900:duration=5",
                "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-shortest", replacement)
        shutil.copyfile(replacement, self.final)
        self.report["final_sha256"] = self.ctx.sha(self.final)
        self.write(self.pack / "render.json", self.report)
        parts = hg6.provenance_parts(self.ctx)
        self.assertTrue(any(not ok for _, ok, _ in parts), parts)

    def test_unchanged_synthetic_rehearsal_replays_successfully(self):
        self.fixture(master=True)
        parts = hg6.provenance_parts(self.ctx)
        self.assertTrue(all(ok for _, ok, _ in parts), parts)

    def test_audio_outside_day1_requires_provenance(self):
        self.fixture()
        product = self.ctx.path(f"{hg6.O}/product/film-16x9.mp4")
        product.parent.mkdir(parents=True)
        shutil.copyfile(self.final, product)
        self.write(product.parent / "manifest.json", {"pipeline": "product", "ai_generated": False,
                   "outputs": [{"path": product.name, "sha256": self.ctx.sha(product)}]})
        self.write(product.parent / "rights.json", {"source": "original synthesised music bed"})
        parts = hg6.provenance_parts(self.ctx)
        self.assertTrue(any(not ok for _, ok, _ in parts), parts)

    def test_audio_only_shipped_file_requires_provenance(self):
        self.fixture()
        audio = self.ctx.path(f"{hg6.O}/extra/narration.m4a")
        audio.parent.mkdir(parents=True)
        self.ff("-i", self.source, "-vn", "-c:a", "copy", audio)
        parts = hg6.provenance_parts(self.ctx)
        self.assertTrue(any(not ok for _, ok, _ in parts), parts)

    def test_added_audio_stream_cannot_hide_behind_the_first(self):
        self.fixture()
        extra = self.root / "two-streams.mp4"
        self.ff("-i", self.final, "-f", "lavfi", "-i", "sine=frequency=900:duration=5",
                "-map", "0:v:0", "-map", "0:a:0", "-map", "1:a:0", "-c:v", "copy", "-c:a:0", "copy", "-c:a:1", "aac", extra)
        shutil.copyfile(extra, self.final)
        self.report["final_sha256"] = self.ctx.sha(self.final)
        self.write(self.pack / "render.json", self.report)
        parts = hg6.provenance_parts(self.ctx)
        self.assertTrue(any(not ok for _, ok, _ in parts), parts)

    def voice_part(self):
        with patch.object(hg6, "visual_parts", return_value=[]), patch.object(hg6, "provenance_parts", return_value=[]):
            result = hg6.run(self.ctx)
        return next(p for p in result["parts"] if "a postable pack with audio" in p["name"])

    def test_producer_phone_rights_with_ticket_consent_are_recorded_audio(self):
        from cut.pack import rights_for
        self.fixture()
        self.doc.update(postable=True, consent_source="ZAB-17")
        self.write(self.source.parent / "source.json", self.doc)
        self.write(self.pack / "rights.json", rights_for(1, self.doc, "script.json", self.final.name))
        self.assertTrue(self.voice_part()["ok"])

    def test_phone_rights_do_not_substitute_for_verified_source_consent(self):
        from cut.pack import rights_for
        self.fixture()
        claimed = dict(self.doc, postable=True, consent_source="ZAB-17")
        self.write(self.pack / "rights.json", rights_for(1, claimed, "script.json", self.final.name))
        self.assertFalse(self.voice_part()["ok"])

    def test_cut_proxy_audio_replays_from_verified_final(self):
        self.fixture()
        render.make_proxy(self.final, self.pack / "proxy-480.mp4")
        parts = hg6.provenance_parts(self.ctx)
        self.assertTrue(all(ok for _, ok, _ in parts), parts)

    def test_cut_outside_day1_receives_the_same_source_replay(self):
        self.fixture()
        other = self.ctx.path(f"{hg6.O}/day02/v1")
        shutil.copytree(self.pack, other)
        man = self.ctx.json(other / "manifest.json")
        man["pipeline"] = "cut"
        self.write(other / "manifest.json", man)
        parts = hg6.provenance_parts(self.ctx)
        self.assertTrue(all(ok for _, ok, _ in parts), parts)
        self.assertTrue(any("day02" in name and "delivered audio" in name for name, _, _ in parts))

    def test_original_excerpt_audio_replays_from_verified_source(self):
        from cut import run as cutrun
        self.fixture()
        edl = self.ctx.json(self.pack / "edl.json")
        edl["cuts"] = [{"src_before": 2., "src_after": 3.}]
        self.write(self.pack / "edl.json", edl)
        man = self.ctx.json(self.pack / "manifest.json")
        man["outputs"][0]["sha256"] = self.ctx.sha(self.pack / "edl.json")
        self.write(self.pack / "manifest.json", man)
        ingested = self.root / "ingested.mp4"
        self.ff("-i", self.source, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", ingested)
        intervals, _ = cutrun.excerpt_intervals(edl, 6.)
        video = [f"[0:v]trim=start={v['src_s']:.4f}:end={v['src_e']:.4f},setpts=PTS-STARTPTS[v{k}]" for k, v in enumerate(intervals)]
        audio = [f"[0:a]atrim=start={v['src_s']:.4f}:end={v['src_e']:.4f},asetpts=PTS-STARTPTS[a{k}]" for k, v in enumerate(intervals)]
        concat = "".join(f"[v{k}][a{k}]" for k in range(len(intervals))) + f"concat=n={len(intervals)}:v=1:a=1[v][a]"
        full = self.root / "excerpts.mp4"
        self.ff("-i", ingested, "-filter_complex", ";".join(video + audio + [concat]), "-map", "[v]", "-map", "[a]",
                "-c:v", "libx264", "-r", "30", "-c:a", "aac", "-b:a", "96k", full)
        cutrun.make_original_proxy(full, self.pack / "original-excerpts-360.mp4")
        parts = hg6.provenance_parts(self.ctx)
        self.assertTrue(all(ok for _, ok, _ in parts), parts)

    def test_phone_consent_must_match_the_verified_source_record(self):
        from cut.pack import rights_for
        self.fixture()
        self.doc.update(postable=True, consent_source="ZAB-17")
        self.write(self.source.parent / "source.json", self.doc)
        rights = rights_for(1, dict(self.doc, consent_source="ZAB-18"), "script.json", self.final.name)
        self.write(self.pack / "rights.json", rights)
        self.assertFalse(self.voice_part()["ok"])


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
class ProductAudio(Fixture):
    ff = Audio.ff

    def fixture(self):
        from product import music
        self.pack = self.ctx.path(f"{hg6.O}/product")
        self.pack.mkdir(parents=True)
        bed = self.root / "music.m4a"
        music.build_bed(bed, 2., self.root / "music-work")
        self.film = self.pack / "film-16x9.mp4"
        self.proxy = self.pack / "proxy-16x9.mp4"
        self.ff("-f", "lavfi", "-i", "color=s=64x64:r=30:d=2", "-i", bed,
                "-map", "0:v:0", "-map", "1:a:0", "-c:v", "libx264", "-c:a", "copy", "-shortest", self.film)
        self.ff("-i", self.film, "-c:v", "copy", "-c:a", "aac", "-b:a", "64k", "-ac", "2", self.proxy)
        self.record()

    def record(self):
        scenes = self.pack / "scenes.json"
        self.write(scenes, {"formats": {"16x9": {"scenes": [{"dur": 2.}], "render": {
            "output": self.film.name, "output_sha256": self.ctx.sha(self.film),
            "proxy": {"file": self.proxy.name, "sha256": self.ctx.sha(self.proxy)}}}}})
        self.write(self.pack / "manifest.json", {"pipeline": "product", "outputs": [
            {"path": p.name, "sha256": self.ctx.sha(p)} for p in (scenes, self.film, self.proxy)]})

    def parts(self):
        work = self.root / "replay"
        work.mkdir()
        media = [(p, hg6.checklib.probe(self.ctx, p)) for p in (self.film, self.proxy)]
        return hg6.shipped_audio_parts(self.ctx, media, {}, {}, work)

    def test_original_instrumental_music_and_proxy_pass(self):
        self.fixture()
        parts = self.parts()
        self.assertEqual(len(parts), 2)
        self.assertTrue(all(ok for _, ok, _ in parts), parts)

    def test_replaced_film_audio_fails_even_with_updated_records(self):
        self.fixture()
        replacement = self.root / "replacement.mp4"
        self.ff("-i", self.film, "-f", "lavfi", "-i", "sine=frequency=900:duration=2",
                "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-ac", "2", "-shortest", replacement)
        shutil.copyfile(replacement, self.film)
        self.record()
        parts = self.parts()
        self.assertFalse(parts[0][1], parts)

    def test_replaced_proxy_audio_fails_even_with_updated_records(self):
        self.fixture()
        replacement = self.root / "replacement.mp4"
        self.ff("-i", self.proxy, "-f", "lavfi", "-i", "sine=frequency=900:duration=2",
                "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-ac", "2", "-shortest", replacement)
        shutil.copyfile(replacement, self.proxy)
        self.record()
        parts = self.parts()
        self.assertFalse(parts[1][1], parts)


class VisualAndJobs(Fixture):
    def fake_grab(self, ctx, src, t, png):
        png.write_bytes(Path(src).read_bytes())
        return True

    def visual(self, marker, suffix, day=False, unavailable=False):
        path = self.ctx.path(hg6.daylib.rel("v1", "final-9x16.mp4") if day else f"{hg6.O}/product/asset{suffix}")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(marker)
        def jev(images, questions):
            if unavailable:
                return None
            data = next(iter(images.values())).read_bytes()
            return {q: (.95 if (q == "genperson" and data == b"face") or (q == "genui" and data == b"fake-ui") else .01)
                    for q in questions}
        def probe(ctx, src):
            return {"format": {"duration": "24"} if Path(src).suffix == ".mp4" else {}, "streams": [{"codec_type": "video"}]}
        with patch.object(hg6, "_grab", self.fake_grab), patch.object(hg6.checklib, "probe", side_effect=probe), \
             patch.object(hg6.checklib, "jev_noul", side_effect=jev):
            return hg6.visual_parts(self.ctx, self.root / "frames")

    def test_generated_face_in_product_film_is_rejected(self):
        self.assertTrue(any(not ok for name, ok, _ in self.visual(b"face", ".mp4") if "shipped" in name))

    def test_generated_face_in_still_is_rejected(self):
        self.assertTrue(any(not ok for name, ok, _ in self.visual(b"face", ".png") if "shipped" in name))

    def test_day1_generated_screen_without_person_is_rejected(self):
        parts = self.visual(b"fake-ui", ".mp4", day=True)
        self.assertTrue(any(not ok for name, ok, _ in parts if "Day 1" in name), parts)

    def test_recorded_interface_is_allowed(self):
        parts = self.visual(b"real-ui", ".mp4")
        self.assertTrue(all(ok for name, ok, _ in parts if "shipped" in name), parts)

    def test_jev_failure_cannot_clear_a_shipped_image(self):
        self.assertTrue(any(not ok for name, ok, _ in self.visual(b"real-ui", ".png", unavailable=True) if "shipped" in name))

    def job(self, credits=4.5, prompt="abstract light"):
        folder = self.ctx.path("assets/generated/extra")
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "clip.mp4").write_bytes(b"clip")
        self.write(folder / "job.json", {"id": "extra-job", "params": {"prompt": "abstract light"}})
        self.write(folder / "intent.json", {"job_id": "extra-job", "credits": 4.5,
                   "clip_sha256": self.ctx.sha(folder / "clip.mp4"),
                   "prompt_sha256": hashlib.sha256(b"abstract light").hexdigest()})
        self.write(self.ctx.path(f"{hg6.O}/product/manifest.json"), {
            "higgsfield": [{"job_id": "extra-job", "credits": credits, "prompt": prompt}]})
        return hg6.job_part(self.ctx, [folder])[1]

    def test_extra_job_rejects_unknown_boolean_negative_and_nonfinite_costs(self):
        for value in ("unknown", True, -1, 6.0, float("nan"), float("inf")):
            with self.subTest(value=value):
                self.assertFalse(self.job(credits=value))

    def test_extra_job_prompt_must_match_job_record(self):
        self.assertFalse(self.job(prompt="unrelated prompt"))

    def test_extra_job_accepts_consistent_numeric_cost_and_prompt(self):
        self.assertTrue(self.job())

    def test_local_job_manifest_cannot_replace_shipped_job_references(self):
        self.assertTrue(self.job())
        folder = self.ctx.path("assets/generated/extra")
        output = self.ctx.path(f"{hg6.O}/product/manifest.json")
        output.rename(folder / "manifest.json")
        self.assertFalse(hg6.job_part(self.ctx, [folder])[1])

    def test_unreferenced_generated_clip_needs_prompt_cost_and_intent(self):
        self.assertTrue(self.job())
        folder = self.ctx.path("assets/generated/orphan")
        folder.mkdir()
        (folder / "clip.mp4").write_bytes(b"orphan")
        self.write(folder / "job.json", {"id": "orphan-job"})
        self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])

    def test_shipped_generated_input_needs_its_own_job_reference(self):
        self.assertTrue(self.job())
        original = self.ctx.path("assets/generated/extra")
        folder = self.ctx.path("assets/generated/second")
        folder.mkdir()
        (folder / "clip.mp4").write_bytes(b"second")
        self.write(folder / "job.json", {"id": "second-job", "params": {"prompt": "abstract light"}})
        intent = self.ctx.json(original / "intent.json")
        intent.update(job_id="second-job", clip_sha256=self.ctx.sha(folder / "clip.mp4"))
        self.write(folder / "intent.json", intent)
        self.write(folder / "manifest.json", {"higgsfield": [{"job_id": "second-job", "credits": 4.5, "prompt": "abstract light"}]})
        manifest = self.ctx.path(f"{hg6.O}/product/manifest.json")
        doc = self.ctx.json(manifest)
        doc["inputs"] = [{"path": str(folder / "clip.mp4"), "sha256": self.ctx.sha(folder / "clip.mp4"), "role": "b-roll"}]
        self.write(manifest, doc)
        self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])

    def test_copied_generated_clip_needs_an_owning_manifest_reference(self):
        self.assertTrue(self.job())
        clip = self.ctx.path(f"{hg6.O}/unlisted/extra.mp4")
        clip.parent.mkdir(parents=True)
        shutil.copyfile(self.ctx.path("assets/generated/extra/clip.mp4"), clip)
        self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])

    def test_generated_asset_input_hash_must_match_its_job(self):
        self.assertTrue(self.job())
        folder = self.ctx.path("assets/generated/extra")
        self.write(folder / "manifest.json", {"asset_id": "generated-asset", "higgsfield": [
            {"job_id": "extra-job", "credits": 4.5, "prompt": "abstract light"}]})
        manifest = self.ctx.path(f"{hg6.O}/product/manifest.json")
        doc = self.ctx.json(manifest)
        doc["inputs"] = [{"asset_id": "generated-asset", "sha256": "wrong", "role": "b-roll"}]
        self.write(manifest, doc)
        self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])


if __name__ == "__main__":
    unittest.main()

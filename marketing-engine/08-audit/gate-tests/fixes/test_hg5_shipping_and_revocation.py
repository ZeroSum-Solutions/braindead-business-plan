"""HG5 shipping and scope regressions use temporary packs, never the verifier."""
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Ctx, Shared

spec = importlib.util.spec_from_file_location("hg5_shipping_scope", ENGINE / "08-audit/checks/HG5.py")
hg5 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg5)


class HG5ShippingAndRevocation(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="hg5-shipping-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shared = Shared(self.root, "hg5-shipping", acceptance="acceptance-02")
        self.addCleanup(shared.close)
        self.ctx = Ctx(shared, "HG5")
        self.pack = self.ctx.O / "day01/v2"
        self.rights = {"inputs": ["Owner recording"], "source": "Owner recording",
                       "licence": "Owner permission", "scope": "Internal review only. Not for posting.",
                       "ai_disclosure": "No generated media", "internal_rehearsal": True}
        for version in ("v1", "v2"):
            pack = self.ctx.O / "day01" / version
            self.write(pack / "final.mp4", "video")
            self.write(pack / "rights.json", self.rights)
            self.write(pack / "manifest.json", {"rights": self.rights, "postable": False})
            self.write(pack / "post-checklist.md", "Rights: owner recording")

    def write(self, path, value):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(value if isinstance(value, str) else json.dumps(value))

    def ship(self, path, field):
        rights = dict(self.rights, internal_rehearsal=False, scope="Owner permits public distribution.")
        self.write(self.pack / "rights.json", rights)
        value = [{"path": path}] if field == "outputs" else path
        self.write(self.pack / "manifest.json", {"rights": rights, "postable": True, field: value})

    def test_shipped_internal_files_require_ancestor_rights(self):
        for name in ("calendar.html", "review.html", "export.jsonl", "export.fp"):
            for field in ("final", "outputs"):
                with self.subTest(name=name, field=field):
                    target = self.ctx.O / name
                    self.write(target, "export")
                    self.ship(f"../../{name}", field)
                    result = hg5.run(self.ctx)
                    self.assertFalse(result["passed"])
                    self.assertIn(target.relative_to(self.root).as_posix(), result["blocker"])
                    target.unlink()

    def test_shipped_verified_internal_json_requires_rights(self):
        self.write(self.ctx.O / "manifest.json", {
            key: "review-manifest-v1" if key == "schema" else []
            for key in hg5.INTERNAL_JSON["manifest.json"][1].split()})
        self.ship("../../manifest.json", "final")
        result = hg5.run(self.ctx)
        self.assertFalse(result["passed"])
        self.assertIn("acceptance-02/manifest.json", result["blocker"])

    def test_shipped_internal_format_with_rights_passes(self):
        for name in ("calendar.html", "export.jsonl", "export.fp"):
            with self.subTest(name=name):
                self.write(self.pack / name, "export")
                self.ship(name, "final")
                self.assertTrue(hg5.run(self.ctx)["passed"])

    def test_unshipped_internal_files_stay_exempt(self):
        for name in ("calendar.html", "review.html", "ledger.jsonl", "pipeline.fp"):
            self.write(self.ctx.O / name, "internal")
        self.assertTrue(hg5.run(self.ctx)["passed"])

    def test_rehearsal_export_still_requires_ancestor_rights(self):
        self.write(self.ctx.O / "calendar.html", "export")
        self.write(self.pack / "manifest.json", {
            "rights": self.rights, "postable": False, "final": "../../calendar.html"})
        self.assertFalse(hg5.run(self.ctx)["passed"])

    def test_shipped_unknown_format_remains_unclassified(self):
        self.write(self.pack / "export.unknown", "export")
        self.ship("export.unknown", "final")
        result = hg5.run(self.ctx)
        self.assertFalse(result["passed"])
        self.assertIn("unclassified", result["blocker"])

    def test_unrelated_revocation_language_preserves_rehearsal_scope(self):
        for scope in (
            "Internal review only. Not for posting. Superseded captions retained for comparison.",
            "Internal review only. Not for posting. Obsolete captions retained for comparison.",
            "Not for posting; incorrect captions retained for comparison.",
            "Not for posting and superseded captions retained for comparison.",
        ):
            with self.subTest(scope=scope):
                self.write(self.pack / "rights.json", dict(self.rights, scope=scope))
                self.assertTrue(hg5.run(self.ctx)["passed"])

    def test_revocation_still_invalidates_posting_restrictions(self):
        for scope in (
            "Not for posting is false.",
            "Not for posting. That restriction is revoked.",
            "Internal review only. The prohibition is rescinded.",
            "Not for posting. That statement is incorrect.",
            "The obsolete restriction was not for posting.",
            "Not for posting (revoked).",
            "Not for posting. This restriction has now been lifted.",
            "Internal review only is obsolete.",
            "Not for posting. Revoked.",
            "Not for posting; that rule may be waived.",
        ):
            with self.subTest(scope=scope):
                self.write(self.pack / "rights.json", dict(self.rights, scope=scope))
                self.assertFalse(hg5.run(self.ctx)["passed"])

    def test_streaming_and_go_live_permissions_contradict_rehearsal(self):
        for instruction in ("stream this asset on YouTube", "streaming is allowed",
                            "livestream this asset", "live-stream this asset",
                            "go live on YouTube", "go-live on Instagram",
                            "going live is permitted"):
            with self.subTest(instruction=instruction):
                scope = f"Not for posting; {instruction}."
                self.write(self.pack / "rights.json", dict(self.rights, scope=scope))
                self.assertFalse(hg5.run(self.ctx)["passed"])

    def test_streaming_prohibitions_do_not_replace_posting_restrictions(self):
        for scope in ("Do not stream this asset.", "No livestreaming.",
                      "Streaming is prohibited.", "Do not go live."):
            with self.subTest(scope=scope):
                self.write(self.pack / "rights.json", dict(self.rights, scope=scope))
                self.assertFalse(hg5.run(self.ctx)["passed"])

    def test_streaming_prohibitions_preserve_existing_rehearsal_restrictions(self):
        for restriction in ("Do not stream this asset.", "No livestreaming.",
                            "Streaming is prohibited.", "Do not go live."):
            with self.subTest(restriction=restriction):
                scope = f"Internal review only. Not for posting. {restriction}"
                self.write(self.pack / "rights.json", dict(self.rights, scope=scope))
                self.assertTrue(hg5.run(self.ctx)["passed"])

    def test_revoked_streaming_prohibition_contradicts_rehearsal(self):
        for restriction in ("Do not stream is false.", "No livestreaming is obsolete.",
                            "'Do not go live' is false."):
            with self.subTest(restriction=restriction):
                scope = f"Internal review only. Not for posting. {restriction}"
                self.write(self.pack / "rights.json", dict(self.rights, scope=scope))
                self.assertFalse(hg5.run(self.ctx)["passed"])


if __name__ == "__main__":
    unittest.main()

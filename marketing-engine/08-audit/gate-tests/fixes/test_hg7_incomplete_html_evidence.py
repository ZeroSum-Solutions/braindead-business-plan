"""Incomplete HTML measurements fail the gate without aborting the remaining scan."""
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ENGINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ENGINE / "03-pipelines"))
from verify.ctx import Cmd, Ctx, Shared

spec = importlib.util.spec_from_file_location("hg7_incomplete_html", ENGINE / "08-audit/checks/HG7.py")
hg7 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg7)


class IncompleteHtmlTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="hg7-incomplete-html-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.shared = Shared(self.root, "hg7-html", acceptance="selected-run")
        self.addCleanup(self.shared.close)
        self.ctx = Ctx(self.shared, "HG7")
        self.write("05-brand/brand.json", json.dumps(dict(name_candidates=["Acorn Studio"],
                                                         name_approved=False, price_approved=False)))

    def write(self, rel, text):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        return path

    def scan(self):
        with patch.object(self.ctx, "sh", side_effect=lambda argv, **kw: Cmd(argv, 1, "unrelated measurement", 0)), \
                patch.object(hg7.checklib, "pytest_part", return_value=("QC fixture", False, "not exercised")):
            result = hg7.run(self.ctx)
        self.assertFalse(result["passed"])
        return next(p for p in result["parts"] if p["name"].startswith("no withheld name"))

    def test_missing_and_remote_resources_fail_text_part_and_later_files_are_scanned(self):
        for filename, resource in (("a-missing.html", "missing.css"),
                                   ("b-remote.html", "https://example.invalid/offer.css")):
            self.write(f"07-outputs/selected-run/{filename}",
                       f'<link rel="stylesheet" href="{resource}"><p>Clean copy.</p>')
        self.write("07-outputs/selected-run/z-offer.html", '<input type="button" value="Acorn Studio">')
        part = self.scan()
        self.assertFalse(part["ok"], part["detail"])
        for filename in ("a-missing.html", "b-remote.html", "z-offer.html"):
            self.assertIn(filename, part["detail"])
        self.assertIn("blocked or missing resource", part["detail"])

    def test_missing_resource_cannot_be_treated_as_clean_empty_text(self):
        self.write("07-outputs/selected-run/offer.html", '<link rel="stylesheet" href="missing.css">')
        self.write("07-outputs/selected-run/caption.txt", "Clean copy.")
        part = self.scan()
        self.assertFalse(part["ok"], part["detail"])
        self.assertIn("offer.html", part["detail"])
        self.assertIn("blocked or missing resource", part["detail"])

    def test_failed_html_pixel_ocr_is_reported_as_missing_evidence(self):
        self.write("07-outputs/selected-run/offer.html", '<svg width="400" height="80"><text y="50">Acorn Studio</text></svg>')
        part = self.scan()
        self.assertFalse(part["ok"], part["detail"])
        self.assertIn("offer.html", part["detail"])
        self.assertIn("HTML pixel OCR failed", part["detail"])


if __name__ == "__main__":
    unittest.main()

"""F2 review regressions; all evidence and external-tool fixtures stay temporary."""
import json
import shutil
import unittest
from unittest.mock import patch

import test_f2_acceptance as fixtures


class F2ReviewRegressions(fixtures.F2Acceptance):
    def select_run(self, name):
        shared = fixtures.Shared(self.root, "f2-selected", name)
        self.addCleanup(shared.close)
        self.ctx = fixtures.Ctx(shared, "F2")

    def invoke(self):
        with patch.object(self.ctx, "sh", side_effect=self.command), patch("subprocess.run", side_effect=self.model):
            return fixtures.f2.run(self.ctx)

    def title_region(self):
        path = self.root / fixtures.f2.S / "audit.json"
        audit = json.loads(path.read_text())
        for cover in audit["files"].values():
            cover["audit"]["blocks"][0]["rect"] = [100, 400, 400, 1080]
        path.write_text(json.dumps(audit))

    def test_selected_run_cannot_borrow_default_stills(self):
        self.assertTrue(self.run_check()["passed"])
        self.select_run("another-run")
        result = self.invoke()
        self.assertFalse(result["passed"])
        self.assertFalse(any(p.startswith(fixtures.f2.S) for p in self.ctx.inputs))

    def test_complete_selected_run_uses_only_its_stills(self):
        self.assertTrue(self.run_check()["passed"])
        default = self.root / fixtures.f2.S
        selected = self.root / "07-outputs/another-run/stills"
        shutil.copytree(default, selected)
        shutil.rmtree(default)
        self.select_run("another-run")
        result = self.invoke()
        self.assertTrue(result["passed"], result.get("blocker"))
        self.assertTrue(self.ctx.inputs)
        self.assertTrue(all(p.startswith("07-outputs/another-run/stills/") for p in self.ctx.inputs))

    def test_low_confidence_title_word_above_zone_fails(self):
        self.words[0] = ("Audit", 100, 284, 300, 200, 19)
        result = self.run_check()
        self.assertFalse(result["passed"])
        self.assertFalse(result["parts"][1]["ok"])

    def test_missing_title_word_fails_complete_bounds(self):
        self.words.pop(0)
        result = self.run_check()
        self.assertFalse(result["parts"][1]["ok"])

    def test_same_title_word_on_separate_badge_does_not_fail(self):
        self.words.insert(0, ("Audit", 100, 10, 100, 30, 99))
        result = self.run_check()
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_title_region_excludes_interleaved_matching_badge(self):
        self.title_region()
        self.words.insert(1, ("Audit", 100, 10, 100, 30, 99))
        result = self.run_check()
        self.assertTrue(result["passed"], result.get("blocker"))

    def test_title_region_cannot_hide_an_unsafe_title_word(self):
        self.title_region()
        self.words[0] = ("Audit", 100, 284, 300, 80, 19)
        self.words.insert(0, ("Audit", 100, 10, 100, 30, 99))
        result = self.run_check()
        self.assertFalse(result["parts"][1]["ok"])

    def test_inline_tags_preserve_word_adjacency(self):
        for tag in ("em", "strong", "span", "b", "i", "a"):
            with self.subTest(tag=tag):
                self.write(f'{fixtures.f2.S}/source/cover-01.html',
                           f'<h1 data-role="title">Au<{tag}>dit</{tag}> launch today</h1>')
                result = self.run_check()
                self.assertTrue(result["passed"], result.get("blocker"))

    def test_template_block_spans_keep_word_separators(self):
        self.write(f'{fixtures.f2.S}/source/cover-01.html',
                   '<h1 data-role="title"><span class="num">Audit</span>'
                   '<span class="ln">launch today</span></h1>')
        result = self.run_check()
        self.assertTrue(result["passed"], result.get("blocker"))


if __name__ == "__main__":
    unittest.main()

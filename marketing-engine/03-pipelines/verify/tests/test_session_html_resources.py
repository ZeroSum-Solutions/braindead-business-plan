"""Regressions for environment-selected sessions and hidden offline-page loads."""
import html
import os
import shutil
from unittest import mock

from verify import codegate, index
from verify.tests import test_review_evidence as evidence
from verify.tests.test_verify import Tmp


class SessionStoreTests(Tmp):
    REL, TR = evidence.CodeReadTests.REL, evidence.CodeReadTests.TR

    def test_production_refuses_a_complete_review_under_caller_controlled_home(self):
        evidence.CodeReadTests.review(self)
        self.assertTrue(codegate.check_record(self.root, "Z1", self.REL).ok)
        fake_home = self.store.with_name(self.store.name + "-home")
        self.addCleanup(shutil.rmtree, fake_home, True)
        shutil.copytree(self.store, fake_home / ".codex" / "sessions")
        trusted_home = self.store.with_name(self.store.name + "-account")
        with mock.patch.object(codegate, "_under_tests", return_value=False), \
                mock.patch("pwd.getpwuid", return_value=mock.Mock(pw_dir=str(trusted_home))), \
                mock.patch.dict(os.environ, {"HOME": str(fake_home), "CODEX_HOME": str(fake_home / ".codex"),
                                             "ZS_CODEX_SESSIONS": str(self.store)}):
            self.assertFalse(codegate.check_record(self.root, "Z1", self.REL).ok)
            self.assertEqual(codegate._sessions_dir(), trusted_home / ".codex" / "sessions")

    def test_production_uses_account_store_despite_home_environment_overrides(self):
        evidence.CodeReadTests.review(self)
        account_home = self.store.with_name(self.store.name + "-account")
        self.addCleanup(shutil.rmtree, account_home, True)
        shutil.copytree(self.store, account_home / ".codex" / "sessions")
        fake_home = self.root / "caller-home"
        with mock.patch.object(codegate, "_under_tests", return_value=False), \
                mock.patch("pwd.getpwuid", return_value=mock.Mock(pw_dir=str(account_home))), \
                mock.patch.dict(os.environ, {"HOME": str(fake_home), "CODEX_HOME": str(fake_home / ".codex"),
                                             "ZS_CODEX_SESSIONS": str(fake_home / "sessions")}):
            self.assertTrue(codegate.check_record(self.root, "Z1", self.REL).ok)


class OfflineResourceTests(Tmp):
    def setUp(self):
        super().setUp()
        self.put("07-outputs/acceptance-01/example.txt", "example\n")

    def check_element(self, element):
        self.assertTrue(index.build(self.root)["ok"])
        page = self.root / "07-outputs/acceptance-01/review.html"
        page.write_text(page.read_text() + element)
        return index.check(self.root)

    def test_duplicate_attributes_cannot_hide_a_resource_or_script(self):
        for element in ('<img src="https://example.invalid/probe.png" src="">',
                        '<img SRC="https://example.invalid/probe.png" src=""/>',
                        '<img src="" src="https://example.invalid/probe.png">',
                        '<div style="background:url(https://example.invalid/probe.png)" style=""></div>',
                        '<meta http-equiv="refresh" http-equiv="" content="0;url=https://example.invalid/">',
                        '<div onclick="alert(1)" onclick=""></div>',
                        '<div class="a" CLASS="b"></div>'):
            with self.subTest(element=element):
                result = self.check_element(element)
                self.assertFalse(result["ok"])
                self.assertTrue(any("duplicate attribute" in error for error in result["bad"]))

    def test_image_set_strings_cannot_load_resources(self):
        for function in ("image-set", "-webkit-image-set", "IMAGE-SET", r"im\61ge-set"):
            for argument in ('"https://example.invalid/probe.png" 1x',
                             "'https://example.invalid/probe.png' 2x",
                             '"probe.png" 1x',
                             '"#local" 1x, "https://example.invalid/probe.png" 2x',
                             'linear-gradient(red, blue) 1x, "https://example.invalid/probe.png" 2x',
                             '"https://example.invalid/probe.png" type("image/png") 1x'):
                for inline in (False, True):
                    with self.subTest(function=function, argument=argument, inline=inline):
                        css = f"background-image:{function}({argument})"
                        element = (f'<div style="{html.escape(css, quote=True)}"></div>' if inline
                                   else f"<style>body{{{css}}}</style>")
                        result = self.check_element(element)
                        self.assertFalse(result["ok"])
                        self.assertTrue(result["external"])

    def test_image_strings_and_unresolved_substitutions_cannot_hide_resources(self):
        for css in ('body{background-image:image("https://example.invalid/probe.png")}',
                    r'body{background-image:image-set/**/("\68ttps://example.invalid/probe.png" 1x)}',
                    'body{--source:"https://example.invalid/probe.png";background-image:image-set(var(--source) 1x)}',
                    'body{background-image:image-set(env(--source, "https://example.invalid/probe.png") 1x)}',
                    'body{background-image:image-set(attr(data-source) 1x)}',
                    'body{background-image:image-set("https://example.invalid/probe.png'):
            with self.subTest(css=css):
                result = self.check_element(f"<style>{css}</style>")
                self.assertFalse(result["ok"])
                self.assertTrue(result["external"])

    def test_non_resource_css_strings_and_generated_images_still_pass(self):
        for css in ('body::before{content:"image-set(https://example.invalid/probe.png)"}',
                    'body{font-family:"image-set"}',
                    'body{background-image:image-set(linear-gradient(red, blue) type("image/png") 1x)}',
                    'body{background-image:image-set("#local" 1x)}'):
            with self.subTest(css=css):
                result = self.check_element(f"<style>{css}</style>")
                self.assertTrue(result["ok"], result)


if __name__ == "__main__":
    import unittest
    unittest.main()

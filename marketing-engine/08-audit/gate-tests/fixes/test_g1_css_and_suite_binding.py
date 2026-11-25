"""G1 CSS and suite binding regressions; only scratch fixtures are written."""
import json
import os
import shutil
import subprocess
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).parent))
import test_g1_rendered_facts as rendered
import test_g1_schema_coverage as schema
from aeo import pagebuild

g1 = rendered.g1
ENGINE = rendered.base.ENGINE


class GeneratedCss(rendered.RenderedFacts):
    def test_commented_generated_declarations_fail_after_a_lint_clean_rebuild(self):
        original = self.template_file.read_text()
        for css in ('footer::after { content/**/: "Unreviewed fact"; }',
                    'footer::after { CoNtEnT /* first */ /* second */ : attr(data-fact); }',
                    '@media screen { footer::after { content/**/\n: "Unreviewed fact"; } }',
                    '@supports (display: grid) { footer::before { content/**/: var(--fact); } }',
                    '@keyframes fact { to { content/**/: "Unreviewed fact"; } }'):
            with self.subTest(css=css):
                self.template_file.write_text(original.replace('</style>', css + '</style>'))
                self.rebuild()
                self.assert_old_checks_pass()
                result = self.coverage()
                self.assertFalse(result[1], result[2])
                self.assertIn('CSS', result[2])

    def test_inline_declarations_cannot_bypass_the_same_css_policy(self):
        original = self.template_file.read_text()
        for attrs in ('style="content/**/: attr(data-fact)"',
                      'style="content/**/: attr(data-fact)" style="color: black"'):
            with self.subTest(attrs=attrs):
                self.template_file.write_text(original.replace('<footer>', f'<footer {attrs}>'))
                self.rebuild()
                self.assert_old_checks_pass()
                self.assertFalse(self.coverage()[1])

    def test_bad_url_quotes_cannot_hide_a_generated_declaration_from_tokenization(self):
        css = ('aside { background: url(a"); } footer::after { content/**/: "Unreviewed fact"; } '
               'aside { background: url(b"); }')
        self.template_file.write_text(self.template_file.read_text().replace('</style>', css + '</style>'))
        self.rebuild()
        self.assert_old_checks_pass()
        self.assertFalse(self.coverage()[1])

    def test_ordinary_styles_and_quoted_content_property_text_stay_covered(self):
        css = ('footer { --example: "content/**/: quoted example"; color: black; '
               'background-image: url("https://example.org/a)b.png"); }')
        self.template_file.write_text(self.template_file.read_text().replace('</style>', css + '</style>'))
        self.rebuild()
        self.assert_old_checks_pass()
        result = self.coverage()
        self.assertTrue(result[1], result[2])


class SelectedSuite(unittest.TestCase):
    def setUp(self):
        self.fixture = schema.SchemaCoverage()
        self.fixture.setUp()
        self.addCleanup(self.fixture.doCleanups)
        f = self.fixture
        self.selected = f.root / '07-outputs/alternate-run/aeo'
        shutil.copytree(f.out, self.selected)
        for slug, pid in (('second', 18), ('third', 19)):
            dest = self.selected / 'pages' / slug
            shutil.copytree(self.selected / 'pages/answer', dest)
            md = (dest / 'page.md').read_text().replace('slug: answer', f'slug: {slug}').replace('prompt_id: 17', f'prompt_id: {pid}')
            (dest / 'page.md').write_text(md)
            page = pagebuild.parse(md)
            template = (ENGINE / '06-templates/aeo/answer-page.html').read_text()
            (dest / 'index.html').write_text(pagebuild.render_html(page, pagebuild.load_org(), template=template))
            (dest / 'schema.jsonld').write_text(json.dumps(pagebuild.graph(page, pagebuild.load_org())))
        f.out = self.selected
        f.verdicts()
        shutil.rmtree(f.root / '07-outputs/acceptance-01')

    def audit(self):
        # Reject even import-time reads of the unrelated live acceptance pages.
        guard = '''import os, runpy, sys
forbidden = os.path.realpath(sys.argv[1])
def audit(event, args):
    if event in ("open", "os.listdir", "os.scandir") and isinstance(args[0], (str, bytes, os.PathLike)):
        path = os.path.realpath(os.fsdecode(args[0]))
        if path == forbidden or path.startswith(forbidden + os.sep):
            raise AssertionError("unrelated acceptance pages were read")
sys.addaudithook(audit)
sys.argv = sys.argv[2:]
if sys.argv[0] == "-c":
    source = sys.argv.pop(1)
    exec(compile(source, "<g1-suite>", "exec"), {"__name__": "__main__"})
else:
    runpy.run_path(sys.argv[0], run_name="__main__")
'''
        def sh(argv, **kw):
            env = dict(os.environ, ZS_ENGINE_ROOT=str(ENGINE), **kw['env'])
            r = subprocess.run([sys.executable, '-B', '-c', guard, str(ENGINE / g1.A), *argv[2:]],
                               cwd=kw['cwd'], env=env, capture_output=True, text=True, timeout=60)
            return SimpleNamespace(ok=r.returncode == 0, rc=r.returncode, out=r.stdout + r.stderr)
        ctx = SimpleNamespace(path=lambda p: self.selected if p == g1.A else ENGINE / p, sh=sh)
        before = {p: p.read_bytes() for p in self.fixture.root.rglob('*') if p.is_file()}
        result = g1.aeo_tests_part(ctx)
        self.assertEqual(before, {p: p.read_bytes() for p in self.fixture.root.rglob('*') if p.is_file()})
        return result

    def test_full_suite_uses_selected_pages_with_no_unrelated_acceptance_reads(self):
        result = self.audit()
        self.assertTrue(result[1], result[2])

    def test_invalid_selected_page_still_fails_the_full_suite(self):
        (self.selected / 'pages/answer/index.html').write_text('<html>Stale page</html>')
        self.assertFalse(self.audit()[1])


if __name__ == '__main__':
    unittest.main()

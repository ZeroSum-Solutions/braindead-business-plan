"""G1 embedded-document and selected-run sinks use scratch pages and local CLI calls."""
import argparse
import io
import shutil
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parent))
import test_g1_rendered_facts as base
from aeo import cli
from verify.ctx import Ctx, Shared

g1 = base.g1


class EmbeddedAndSelectedRun(base.RenderedFacts):
    def test_embedded_documents_cannot_hide_unsupported_facts_after_rebuild(self):
        original = self.template_file.read_text()
        for markup in (
            '<iframe srcdoc="&lt;p&gt;Our studio has 250 employees.&lt;/p&gt;"></iframe>',
            '<IFRAME SRCDOC="&lt;p&gt;Our studio has 250 employees.&lt;/p&gt;" />',
            '<iframe src="https://example.org/unreviewed"></iframe>',
            '<object data="data:text/html,&lt;p&gt;Our studio has 250 employees.&lt;/p&gt;"></object>',
            '<embed src="data:text/html,&lt;p&gt;Our studio has 250 employees.&lt;/p&gt;">',
            '<frameset><frame src="https://example.org/unreviewed"></frameset>',
        ):
            with self.subTest(markup=markup):
                self.template_file.write_text(original.replace("</footer>", markup + "</footer>"))
                self.rebuild()
                self.assert_old_checks_pass()
                result = self.coverage()
                self.assertFalse(result[1], result[2])
                self.assertIn("embedded", result[2])

    def test_lint_and_evidence_follow_selected_run_without_writing_reports(self):
        selected = self.root / "07-outputs/alternate-run/aeo"
        shutil.copytree(self.out, selected)
        for slug in ("second", "third"):
            shutil.copytree(selected / "pages/answer", selected / "pages" / slug)
        # The selected run owns the valid snapshot; acceptance-01 deliberately differs.
        (self.out / "evidence/source.txt").write_text("An unrelated old snapshot.")
        shared = Shared(self.root, "selected-run-regression", "alternate-run")
        self.addCleanup(shared.close)
        ctx = Ctx(shared, "G1")
        parser = argparse.ArgumentParser()
        cli.register(parser)
        results = {}

        def engine(*args, **kwargs):
            if args[:2] == ("aeo", "track"):
                return SimpleNamespace(ok=False, rc=1, out="replay not exercised")
            self.assertEqual(args[0], "aeo")
            self.assertIn(args[1], ("lint", "evidence-check"))
            parsed = parser.parse_args(args[1:])
            if args[1] == "lint":
                parsed.pages = [str(ctx.path(p)) for p in parsed.pages]
            output = io.StringIO()
            with redirect_stdout(output):
                rc = parsed.func(parsed)
            results[args[1]] = rc
            return SimpleNamespace(ok=rc == 0, rc=rc, out=output.getvalue())

        before = {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        with patch.object(cli, "_root", return_value=self.root), patch.object(ctx, "engine", side_effect=engine), \
                patch.object(g1, "preview_part", return_value=("preview not exercised", False, "")), \
                patch.object(g1, "aeo_tests_part", return_value=("suite not exercised", False, "")):
            result = g1.run(ctx)
        parts = [p for p in result["parts"] if p["name"].startswith(("engine aeo lint", "engine aeo evidence-check"))]
        self.assertEqual(results, {"lint": 0, "evidence-check": 0})
        self.assertEqual(len(parts), 2)
        self.assertTrue(all(p["ok"] for p in parts), parts)
        self.assertEqual(before, {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()})


if __name__ == "__main__":
    unittest.main()

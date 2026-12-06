"""Shared test set-up: a private copy of the fixture store and derived runs per test, and a build helper.

The committed fixtures (tests/fixtures, made by make_fixtures.py) are invented data only: the `fixture-cell` cell,
`.test` domains, no real business. Tests never touch ~/zs-evidence: every build gets ZS_AEO_EVIDENCE set to the copy.
`variant()` builds a fresh store with another cell kind, Studio region or changed rows.
"""
import html.parser
import io
import json
import os
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from tests.fixtures import make_fixtures
from zs_aeo_report import check, inputs

FIX = Path(__file__).resolve().parent / "fixtures"
RUNS = ("run1", "run2", "run-one-day-only")


class _Text(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in ("style", "script", "head"):
            self.skip += 1

    def handle_endtag(self, tag):
        if tag in ("style", "script", "head"):
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


def page_text(page):
    """The visible text of a page with whitespace collapsed."""
    p = _Text()
    p.feed(page)
    return " ".join("".join(p.parts).split())


class Case(unittest.TestCase):
    maxDiff = None

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="zs-aeo-report-test-")).resolve()
        self.addCleanup(self._cleanup)
        self.reset()

    def _cleanup(self):
        for dirpath, dirnames, filenames in os.walk(self.tmp):
            for n in dirnames + filenames:
                p = os.path.join(dirpath, n)
                if not os.path.islink(p):
                    os.chmod(p, 0o700)
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _use(self, base):
        self.base = base
        self.ev = base / "evidence"
        self.env = {"ZS_AEO_EVIDENCE": str(self.ev)}
        patcher = mock.patch.dict(os.environ, self.env)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.subject = base / "subject.json"
        self.out = self.tmp / f"out-{base.name}"

    def reset(self, name="base"):
        """A fresh private copy of the committed fixtures."""
        base = self.tmp / name
        if base.exists():
            self._rm(base)
        base.mkdir()
        shutil.copytree(FIX / "evidence", base / "evidence")
        for n in RUNS:
            shutil.copytree(FIX / n, base / n)
        shutil.copy(FIX / "subject.json", base / "subject.json")
        self._use(base)

    def _rm(self, path):
        for dirpath, dirnames, filenames in os.walk(path):
            for n in dirnames + filenames:
                os.chmod(os.path.join(dirpath, n), 0o700)
        shutil.rmtree(path)

    def variant(self, name, **kw):
        """A freshly built store and derived runs (make_fixtures.build_all) with `kw` (kind, region, change)."""
        base = self.tmp / name
        base.mkdir()
        make_fixtures.build_all(base, **kw)
        self._use(base)

    def build(self, runs=("run1", "run2"), subject=None, out=None, pdf=False, pages=1, render=None, count=None, **kw):
        def fake_render(html_path, pdf_path):
            Path(pdf_path).write_bytes(b"%PDF-1.4\n% one page fake for tests\n")

        err, std = io.StringIO(), io.StringIO()
        rc = check.run(str(subject or self.subject), [str(self.base / r) for r in runs], str(out or self.out), pdf=pdf,
                       render_pdf=render or fake_render, count_pages=count or (lambda p: pages), environ=self.env, stdout=std,
                       stderr=err, **kw)
        self.stdout, self.stderr = std.getvalue(), err.getvalue()
        return rc

    def ok(self, **kw):
        rc = self.build(**kw)
        self.assertEqual(rc, 0, self.stderr)
        return self.doc()

    def doc(self, out=None):
        return json.loads(((out or self.out) / "check.json").read_text())

    def page(self, out=None):
        return ((out or self.out) / "check.html").read_text()

    def text(self, out=None):
        return page_text(self.page(out))

    def rejected(self, out=None):
        out = out or self.out
        self.assertEqual(sorted(os.listdir(out)), ["rejected.json"])
        return json.loads((out / "rejected.json").read_text())["gates"]

    def assertRejected(self, gate, rc=None, where=None, reason=None, **kw):
        rc = self.build(**kw) if rc is None else rc
        self.assertEqual(rc, 1, self.stdout)
        gates = self.rejected()
        hits = [g for g in gates if g["gate"] == gate and (where is None or where in g["where"])
                and (reason is None or reason in g["reason"])]
        self.assertTrue(hits, f"no {gate} failure (where {where!r}, reason {reason!r}) in {gates}")
        return gates

    def edit_json(self, path, fn):
        p = Path(path)
        d = json.loads(p.read_text())
        fn(d)
        p.write_text(json.dumps(d, indent=1) + "\n")

    def edit_subject(self, fn):
        self.edit_json(self.subject, fn)

    def edit_derived(self, run, surface, pid, fn, slug="fixture-subject-a"):
        def change(doc):
            row = next(r for r in doc["results"] if r["id"] == pid)
            fn(row)
        self.edit_json(self.base / run / slug / f"{surface}.json", change)

    def sealed(self, run):
        d = json.loads((self.base / run / "derive.json").read_text())
        return self.ev / d["source_run"][len("evidence://aeo/"):]

    def raw_row(self, run, surface, pid):
        run_no = json.loads((self.base / run / "derive.json").read_text())["run_no"]
        doc = json.loads((self.sealed(run) / "raw" / f"{surface}-run{run_no}.json").read_text())
        return next(r for r in doc["results"] if r["id"] == pid)

    def tamper(self, path, data):
        os.chmod(path, 0o600)
        Path(path).write_bytes(data)

    def snapshots(self):
        return {r: inputs.snapshot(self.sealed(r)) for r in RUNS}


__all__ = ["Case", "check", "page_text", "make_fixtures", "FIX"]

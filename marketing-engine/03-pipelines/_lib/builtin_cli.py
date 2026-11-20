"""Built-in `engine` subcommands: db, data, manifest, models, assets, budget, scan, pipelines, test.

Every command prints JSON (or plain lines for `pipelines list` and `test`) and returns an exit code:
0 good, 1 a check failed, 2 bad input.
"""
from __future__ import annotations

import argparse
import ast
import json
import sys
import unittest
from pathlib import Path

from . import assets as assets_mod
from . import footage as footage_mod
from . import budget as budget_mod
from . import db as db_mod
from . import manifest as manifest_mod
from . import models as models_mod
from . import paths, runlog, schema, secrets_scan
from .atomic import atomic_write_json
from .data import Store
from .schema import ValidationError

BUILTIN_NAMES = ("db", "data", "manifest", "models", "assets", "budget", "scan", "pipelines", "test")


def _out(obj) -> None:
    print(json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=False, default=str))


def _store() -> Store:
    return Store()


# ---- db ----------------------------------------------------------------------------------------
def _db_rebuild(a) -> int:
    st = _store()
    st.ensure_files()
    rep = db_mod.rebuild(st)
    eq, diffs = db_mod.verify(st)
    rep["counts_equal"] = eq
    rep["differences"] = diffs
    rep["rows_live"] = sum(t["live"] for t in rep["tables"].values())
    rep["rows_rehearsal"] = sum(t["rehearsal"] for t in rep["tables"].values())
    if a.quiet:
        rep.pop("tables")
    _out(rep)
    return 0 if eq else 1


def _db_verify(a) -> int:
    eq, diffs = db_mod.verify(_store())
    _out({"counts_equal": eq, "differences": diffs, "jsonl": db_mod.jsonl_counts(_store())})
    return 0 if eq else 1


def _db_schema(a) -> int:
    doc = schema.schema_document()
    out = _store().dir / "schema.json"
    atomic_write_json(out, doc)
    _out({"written": str(out), "tables": len(doc["tables"])})
    return 0


def _db_scan(a) -> int:
    st = _store()
    reps = []
    for t in schema.TABLE_NAMES:
        for flag in (False, True):
            r = st.scan(t, rehearsal=flag)
            if st.table_path(t, flag).exists():
                reps.append({"table": t, "rehearsal": flag, "rows": r.rows, "bad_lines": r.bad_lines,
                             "torn_tail": r.torn_tail, "ok": r.ok})
    bad = [r for r in reps if not r["ok"]]
    _out({"files": len(reps), "problems": bad, "audit_chain": st.verify_audit_chain()[1]})
    return 1 if bad else 0


def _db_repair(a) -> int:
    st = _store()
    tables = [a.table] if a.table else list(schema.TABLE_NAMES)
    res = [st.repair(t, rehearsal=r) for t in tables for r in (False, True) if st.table_path(t, r).exists()]
    _out({"repaired": [r for r in res if r["tail"] or r["moved"]], "checked": len(res)})
    return 0


# ---- data --------------------------------------------------------------------------------------
def _data_init(a) -> int:
    st = _store()
    st.ensure_files()
    atomic_write_json(st.dir / "schema.json", schema.schema_document())
    _out({"tables": len(schema.TABLE_NAMES), "data_dir": str(st.dir)})
    return 0


def _data_append(a) -> int:
    try:
        row = json.loads(a.json)
        res = _store().append(a.table, row, rehearsal=a.rehearsal, idempotency_key=a.key)
    except (json.JSONDecodeError, ValidationError, KeyError, ValueError) as exc:
        print(f"refused: {exc}", file=sys.stderr)
        return 2
    _out({"id": res.row["id"], "written": res.written, "repaired": res.repaired})
    return 0


def _data_read(a) -> int:
    rows = _store().read(a.table, rehearsal={"live": False, "rehearsal": True, "both": None}[a.which])
    _out(rows[-a.last:] if a.last else rows)
    return 0


def _data_counts(a) -> int:
    st = _store()
    _out({"live": st.counts(rehearsal=False), "rehearsal": st.counts(rehearsal=True)})
    return 0


# ---- manifest ----------------------------------------------------------------------------------
def _manifest_verify(a) -> int:
    rep = manifest_mod.verify(a.path)
    _out(rep.as_dict())
    return 0 if rep.ok else 1


# ---- models ------------------------------------------------------------------------------------
def _models_list(a) -> int:
    _out(models_mod.describe())
    return 0


def _models_audit(a) -> int:
    rep = runlog.host_audit(_store())
    _out(rep)
    return 0 if rep["ok"] else 1


def _models_call(a) -> int:
    try:
        res = models_mod.call_model(a.backend, a.prompt, model=a.model, pipeline="adapter", step="cli",
                                    timeout=a.timeout, rehearsal=a.rehearsal)
    except models_mod.ModelPolicyError as exc:
        print(f"refused: {exc}", file=sys.stderr)
        return 2
    _out({"ok": res.ok, "text": res.text.strip(), "model": res.model, "host": res.host,
          "exit_code": res.exit_code, "duration_s": res.duration_s, "run_id": res.run_id,
          "row_id": res.row_id, "error": res.error})
    return 0 if res.ok else 1


# ---- assets ------------------------------------------------------------------------------------
def _assets_register(a) -> int:
    rec = assets_mod.register(a.path, source=a.source, licence=a.licence, rights_note=a.rights_note,
                              scope=a.scope, kind=a.kind, job_ids=a.job_id or None, ai_generated=a.ai,
                              rehearsal=a.rehearsal)
    _out({"id": rec["id"], "path": rec["path"], "sha256": rec["sha256"]})
    return 0


def _assets_rebuild(a) -> int:
    _out(assets_mod.rebuild_index(_store()))
    return 0


def _assets_verify(a) -> int:
    rep = assets_mod.verify_index()
    _out(rep)
    return 0 if rep["ok"] else 1


def _assets_find(a) -> int:
    rec = assets_mod.find(a.id, a.sha256)
    _out(rec)
    return 0 if rec else 1


def _assets_show(a) -> int:
    try:
        if a.paths:
            print("\n".join(footage_mod.paths_for(a.id)))
        else:
            _out(footage_mod.show(a.id))
    except footage_mod.FootageError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    return 0


def _assets_intake(a) -> int:
    try:
        spec = Path(a.spec) if a.spec else footage_mod.out_dir() / footage_mod.SPEC_NAME
        _out(footage_mod.intake(spec, store=_store()))
    except (footage_mod.FootageError, FileNotFoundError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    return 0


def _assets_footage_verify(a) -> int:
    try:
        rep = footage_mod.verify()
    except footage_mod.FootageError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    _out(rep)
    return 0 if rep["ok"] else 1


# ---- budget ------------------------------------------------------------------------------------
def _budget_show(a) -> int:
    _out(budget_mod.summary(_store()))
    return 0


def _budget_check(a) -> int:
    d = budget_mod.check(a.vendor, a.unit, a.amount, approved_ref=a.approved_ref, package=a.package,
                          store=_store())
    _out(d.as_dict())
    return 0 if d.allowed else 1


# ---- scan --------------------------------------------------------------------------------------
def _scan_secrets(a) -> int:
    root = Path(a.path or paths.engine_root())
    hits = secrets_scan.scan_tree(root) if root.is_dir() else [(root.name, h) for h in secrets_scan.scan_file(root)]
    _out({"root": str(root), "hits": [{"file": f, **h.as_dict()} for f, h in hits], "clean": not hits})
    return 1 if hits else 0


# ---- pipelines / test --------------------------------------------------------------------------
def _pipeline_dirs() -> list[Path]:
    pd = paths.pipelines_dir()
    return [d for d in sorted(pd.iterdir()) if d.is_dir() and not d.name.startswith(("_", "."))]


def _pipelines_list(a) -> int:
    for d in _pipeline_dirs():
        cli = d / "cli.py"
        summary = "(no cli.py yet)"
        if cli.is_file():
            try:
                tree = ast.parse(cli.read_text(encoding="utf-8"))
                for n in tree.body:
                    if isinstance(n, ast.Assign) and any(getattr(t, "id", "") == "SUMMARY" for t in n.targets):
                        summary = ast.literal_eval(n.value)
            except (OSError, SyntaxError, ValueError):
                summary = "(cli.py unreadable)"
        print(f"{d.name:<22} {summary}")
    return 0


def _pipelines_lint(a) -> int:
    problems: list[dict] = []
    ok_names: list[str] = []
    for d in _pipeline_dirs():
        issues = []
        cli = d / "cli.py"
        if not cli.is_file():
            issues.append("no cli.py")
        else:
            try:
                tree = ast.parse(cli.read_text(encoding="utf-8"))
                has_summary = any(isinstance(n, ast.Assign) and any(getattr(t, "id", "") == "SUMMARY" for t in n.targets)
                                  for n in tree.body)
                has_register = any(isinstance(n, ast.FunctionDef) and n.name == "register" for n in tree.body)
                if not has_summary:
                    issues.append("cli.py has no module-level SUMMARY")
                if not has_register:
                    issues.append("cli.py has no register(parser)")
            except SyntaxError as exc:
                issues.append(f"cli.py does not parse: {exc}")
        if not (d / "PIPELINE.md").is_file():
            issues.append("no PIPELINE.md")
        (problems.append({"pipeline": d.name, "issues": issues}) if issues else ok_names.append(d.name))
    _out({"ok": not problems, "clean": ok_names, "problems": problems})
    return 1 if problems else 0


def _test_run(a) -> int:
    pd = paths.pipelines_dir()
    if str(pd) not in sys.path:
        sys.path.insert(0, str(pd))
    suite = unittest.TestSuite()
    loader = unittest.defaultTestLoader
    dirs = [pd / "_lib" / "tests"] + [d / "tests" for d in _pipeline_dirs()]
    for t in dirs:
        if not t.is_dir():
            continue
        if a.only and a.only not in str(t):
            continue
        if (t / "__init__.py").is_file():
            suite.addTests(loader.discover(str(t), top_level_dir=str(pd)))
        else:
            suite.addTests(loader.discover(str(t)))
    res = unittest.TextTestRunner(verbosity=2 if a.verbose else 1, stream=sys.stdout).run(suite)
    return 0 if res.wasSuccessful() else 1


# ---- registration ------------------------------------------------------------------------------
def register_all(sub) -> None:
    def add(name, help_, **kw):
        return sub.add_parser(name, help=f"[built-in] {help_}", description=help_, **kw)

    p = add("db", "SQLite index: rebuild from JSONL, verify counts, schema, scan, repair")
    s = p.add_subparsers(dest="sub", required=True)
    r = s.add_parser("rebuild", help="delete-safe rebuild of data/engine.sqlite from JSONL; checks equal counts")
    r.add_argument("--quiet", action="store_true")
    r.set_defaults(func=_db_rebuild)
    s.add_parser("verify", help="compare SQLite and JSONL row counts").set_defaults(func=_db_verify)
    s.add_parser("schema", help="write data/schema.json").set_defaults(func=_db_schema)
    s.add_parser("scan", help="report torn tails and invalid lines in every JSONL file").set_defaults(func=_db_scan)
    rp = s.add_parser("repair", help="quarantine a torn tail and invalid lines")
    rp.add_argument("table", nargs="?")
    rp.set_defaults(func=_db_repair)

    p = add("data", "JSONL tables: init, append, read, counts")
    s = p.add_subparsers(dest="sub", required=True)
    s.add_parser("init", help="create an empty JSONL file per table and data/schema.json").set_defaults(func=_data_init)
    ap = s.add_parser("append", help="append one validated row")
    ap.add_argument("table", choices=schema.TABLE_NAMES)
    ap.add_argument("json", help="the row as a JSON object")
    ap.add_argument("--key", help="idempotency key: the same key writes once")
    ap.add_argument("--rehearsal", action="store_true")
    ap.set_defaults(func=_data_append)
    rd = s.add_parser("read", help="print rows")
    rd.add_argument("table", choices=schema.TABLE_NAMES)
    rd.add_argument("--which", choices=("live", "rehearsal", "both"), default="live")
    rd.add_argument("--last", type=int, default=0)
    rd.set_defaults(func=_data_read)
    s.add_parser("counts", help="row counts per table, live and rehearsal").set_defaults(func=_data_counts)

    p = add("manifest", "verify a run manifest: re-hash every listed file")
    s = p.add_subparsers(dest="sub", required=True)
    v = s.add_parser("verify", help="exit 1 when any hash differs, a file is missing or the manifest was edited")
    v.add_argument("path")
    v.set_defaults(func=_manifest_verify)

    p = add("models", "model adapter: backends, host allow-list, host audit (HG4), one call")
    s = p.add_subparsers(dest="sub", required=True)
    s.add_parser("list", help="backends, allow-list, deny list, banned ids").set_defaults(func=_models_list)
    s.add_parser("audit", help="audit every model_call row in data/runs.jsonl").set_defaults(func=_models_audit)
    c = s.add_parser("call", help="one logged call through the adapter")
    c.add_argument("backend", choices=sorted(models_mod.BACKENDS))
    c.add_argument("prompt")
    c.add_argument("--model")
    c.add_argument("--timeout", type=float, default=300.0)
    c.add_argument("--rehearsal", action="store_true")
    c.set_defaults(func=_models_call)

    p = add("assets", "asset index: register, rebuild assets/INDEX.json, verify, find, show, intake, footage-verify")
    s = p.add_subparsers(dest="sub", required=True)
    g = s.add_parser("register", help="index one file with its rights line")
    g.add_argument("path")
    g.add_argument("--source", required=True)
    g.add_argument("--licence", required=True)
    g.add_argument("--rights-note", required=True)
    g.add_argument("--scope")
    g.add_argument("--kind")
    g.add_argument("--job-id", action="append")
    g.add_argument("--ai", action="store_true", help="the asset is AI-generated")
    g.add_argument("--rehearsal", action="store_true")
    g.set_defaults(func=_assets_register)
    s.add_parser("rebuild", help="regenerate assets/INDEX.json from data/assets.jsonl").set_defaults(func=_assets_rebuild)
    s.add_parser("verify", help="re-hash every indexed file that is present").set_defaults(func=_assets_verify)
    f = s.add_parser("find")
    f.add_argument("--id")
    f.add_argument("--sha256")
    f.set_defaults(func=_assets_find)
    w = s.add_parser("show", help="one footage record: an original with its current edit, or an edit with its originals")
    w.add_argument("id", help="asset id, alias (clip-IMG_0285, edit-B-v3), file stem or SHA-256 prefix")
    w.add_argument("--paths", action="store_true", help="print only the absolute file paths")
    w.set_defaults(func=_assets_show)
    w = s.add_parser("intake", help="copy phone footage and edits in, register them, write the footage index and rights")
    w.add_argument("--spec", help="intake spec (default 07-outputs/phone-edits/intake-spec.json)")
    w.set_defaults(func=_assets_intake)
    s.add_parser("footage-verify", help="re-hash every footage original and edit against the footage index").set_defaults(
        func=_assets_footage_verify)

    p = add("budget", "spend caps and ledger (02-stack/budget.json, data/spend.jsonl)")
    s = p.add_subparsers(dest="sub", required=True)
    s.add_parser("show").set_defaults(func=_budget_show)
    k = s.add_parser("check", help="would this spend be allowed? exit 1 when not")
    k.add_argument("vendor")
    k.add_argument("unit", choices=("usd", "credits"))
    k.add_argument("amount", type=float)
    k.add_argument("--approved-ref")
    k.add_argument("--package", help="work package id (P01..); required for credits")
    k.set_defaults(func=_budget_check)

    p = add("scan", "secret and card-number scan (HG3)")
    s = p.add_subparsers(dest="sub", required=True)
    sc = s.add_parser("secrets", help="scan a file or folder; values are masked in the output")
    sc.add_argument("path", nargs="?")
    sc.set_defaults(func=_scan_secrets)

    p = add("pipelines", "list or lint the pipeline folders under 03-pipelines")
    s = p.add_subparsers(dest="sub", required=True)
    s.add_parser("list").set_defaults(func=_pipelines_list)
    s.add_parser("lint", help="each pipeline needs cli.py (SUMMARY, register) and PIPELINE.md").set_defaults(func=_pipelines_lint)

    p = add("test", "run the unit tests of _lib and every pipeline")
    p.add_argument("--only", help="substring of the tests folder path")
    p.add_argument("-v", "--verbose", action="store_true")
    p.set_defaults(func=_test_run)

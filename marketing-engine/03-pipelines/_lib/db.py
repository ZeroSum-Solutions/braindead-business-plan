"""Disposable SQLite index (data/engine.sqlite), rebuilt from the JSONL files.

Delete the file at any time: `engine db rebuild` recreates it and the row counts match the JSONL.
Each table has the declared columns plus `rehearsal` (0/1) and `raw` (the full row as JSON).
Views `live_<table>` hide rehearsal rows and the live rows a later live row supersedes (a rehearsal
row never hides a live one). The primary key is (id, rehearsal).
"""
from __future__ import annotations

import json
import os
import sqlite3
from pathlib import Path

from . import schema
from .atomic import fsync_dir
from .data import Store, utc_now

DB_NAME = "engine.sqlite"
USER_VERSION = 1


def db_path(store: Store) -> Path:
    return store.dir / DB_NAME


def _ddl(t: schema.Table) -> list[str]:
    cols = []
    for f in t.all_fields():
        if f.name == "rehearsal":
            continue
        cols.append(f'"{f.name}" {schema.ddl_type(f)}')
    cols.append('"rehearsal" INTEGER NOT NULL DEFAULT 0')
    cols.append('"raw" TEXT NOT NULL')
    cols.append('PRIMARY KEY ("id", "rehearsal")')          # the same id may exist once per store
    stmts = [f'CREATE TABLE "{t.name}" ({", ".join(cols)})',
             f'CREATE INDEX "ix_{t.name}_created" ON "{t.name}" ("created_at")',
             f'CREATE INDEX "ix_{t.name}_supersedes" ON "{t.name}" ("supersedes")',
             f'CREATE VIEW "live_{t.name}" AS SELECT * FROM "{t.name}" WHERE rehearsal = 0 '
             f'AND id NOT IN (SELECT supersedes FROM "{t.name}" WHERE supersedes IS NOT NULL AND rehearsal = 0)']
    return stmts


def _cell(f: schema.Field, v):
    if v is None:
        return None
    if f.type in ("json", "strs"):
        return json.dumps(v, ensure_ascii=False, sort_keys=True)
    if f.type == "bool":
        return 1 if v else 0
    return v


def rebuild(store: Store | None = None) -> dict:
    """Rebuild the index from JSONL into a temp file, check counts, then rename into place."""
    store = store or Store()
    target = db_path(store)
    store.dir.mkdir(parents=True, exist_ok=True)
    tmp = target.with_name(f".{DB_NAME}.{os.getpid()}.tmp")
    for stale in (tmp, Path(str(tmp) + "-journal"), Path(str(tmp) + "-wal")):
        if stale.exists():
            stale.unlink()
    report: dict = {"tables": {}, "skipped_lines": 0, "built_at": utc_now()}
    con = sqlite3.connect(tmp)
    try:
        con.execute("PRAGMA journal_mode=DELETE")
        for t in schema.TABLES.values():
            for stmt in _ddl(t):
                con.execute(stmt)
            names = [f.name for f in t.all_fields() if f.name != "rehearsal"] + ["rehearsal", "raw"]
            q = f'INSERT INTO "{t.name}" ({", ".join(chr(34) + n + chr(34) for n in names)}) ' \
                f'VALUES ({", ".join("?" * len(names))})'
            fmap = t.field_map()
            expect = {False: 0, True: 0}
            inserted = {False: 0, True: 0}
            with store.writer_lock():                      # a consistent read of the files
                for flag in (False, True):
                    path = store.table_path(t.name, flag)
                    for _, row, err in store._iter_file(t.name, path):
                        if row is None:
                            report["skipped_lines"] += 1
                            continue
                        expect[flag] += 1
                        vals = [_cell(fmap[n], row.get(n)) for n in names[:-2]]
                        vals += [1 if flag else 0, json.dumps(row, ensure_ascii=False, sort_keys=True)]
                        con.execute(q, vals)
                        inserted[flag] += 1
            report["tables"][t.name] = {"live": inserted[False], "rehearsal": inserted[True]}
            if inserted != expect:
                raise RuntimeError(f"{t.name}: inserted {inserted} but read {expect}")
        con.execute(f"PRAGMA user_version={USER_VERSION}")
        con.commit()
    except BaseException:
        con.close()
        tmp.unlink(missing_ok=True)
        raise
    con.close()
    fd = os.open(tmp, os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)
    os.replace(tmp, target)
    fsync_dir(target.parent)
    report["path"] = str(target)
    return report


def sqlite_counts(store: Store | None = None) -> dict[str, dict[str, int]]:
    store = store or Store()
    con = sqlite3.connect(f"file:{db_path(store)}?mode=ro", uri=True)
    try:
        out = {}
        for name in schema.TABLE_NAMES:
            live = con.execute(f'SELECT COUNT(*) FROM "{name}" WHERE rehearsal = 0').fetchone()[0]
            reh = con.execute(f'SELECT COUNT(*) FROM "{name}" WHERE rehearsal = 1').fetchone()[0]
            out[name] = {"live": live, "rehearsal": reh}
        return out
    finally:
        con.close()


def jsonl_counts(store: Store | None = None) -> dict[str, dict[str, int]]:
    store = store or Store()
    return {name: {"live": store.count(name, rehearsal=False), "rehearsal": store.count(name, rehearsal=True)}
            for name in schema.TABLE_NAMES}


def verify(store: Store | None = None) -> tuple[bool, list[str]]:
    """Compare SQLite counts with JSONL counts. Returns (equal, differences)."""
    store = store or Store()
    if not db_path(store).exists():
        return False, ["data/engine.sqlite is missing (run `engine db rebuild`)"]
    a, b = jsonl_counts(store), sqlite_counts(store)
    diffs = [f"{t}: jsonl {a[t]} != sqlite {b[t]}" for t in schema.TABLE_NAMES if a[t] != b[t]]
    return not diffs, diffs

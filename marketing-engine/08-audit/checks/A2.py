"""A2: JSONL tables with schema validation; rebuild equal; concurrent writers; torn tail; idempotency; rehearsal excluded."""
import base64
import fcntl
import json
import re
import shutil
import sqlite3
import subprocess
import sys
import time

from _lib import schema
from _lib.data import Store
from verify import checklib


TORN = b'{"id": "torn-row", "platform": "youtu'      # the whole planted torn record: quarantine must hold exactly these bytes
COMMON_REQUIRED = ("id", "created_at", "source_url", "rights_note")


def run(ctx):
    parts = []
    spec = ctx.text("01-plan/SPEC.md")
    i = spec.find("### 3.5")
    sentence = spec[i:i + 2500]
    m = re.search(r"Tables:(.*?)\. The DDL", sentence, re.S)
    named = re.findall(r"`([a-z_]+)`", m.group(1)) if m else []
    parts.append(("SPEC 3.5 names the table list (24 or more)", len(named) >= 24, f"{len(named)} named"))
    missing = [t for t in named if t not in schema.TABLES]
    parts.append(("every SPEC table has a schema", not missing, f"missing {missing}"))
    nofile = [t for t in named if not ctx.path(f"data/{t}.jsonl").is_file()]
    parts.append(("every table has a JSONL file in data/", not nofile, f"no file for {nofile}"))
    weak = [t for t in named if t in schema.TABLES and not schema.validate(t, {})]
    parts.append(("every SPEC table's schema refuses an empty row", not weak, f"accepts {{}}: {weak}"))
    parts += _schema_parts(named)
    # rebuild in a temp copy of data/ (no engine.sqlite), then count the JSONL and the new SQLite ourselves
    parts += _rebuild_parts(ctx)
    # planted tests in a throwaway engine root; every outcome is read back from the bytes on disk
    tmp = checklib.tempdir("a2-")
    try:
        st = Store(tmp)
        st.ensure_files()
        path = st.table_path("creators")
        worker = ctx.root / "03-pipelines" / "_lib" / "tests" / "_worker.py"
        n, per = 4, 25
        procs = [subprocess.Popen([sys.executable, "-B", str(worker), str(tmp), "creators", f"w{k}", str(per)], stdout=subprocess.DEVNULL,
                                  stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL) for k in range(n)]
        rcs = [p.wait(timeout=120) for p in procs]
        rows, bad, torn = _file_rows(path, "creators", False)
        want = {f"w{k}-{i}" for k in range(n) for i in range(per)}
        got = [r.get("handle") for r in rows]
        parts.append(("4 concurrent writers: every row landed once", all(r == 0 for r in rcs) and len(got) == len(want) and set(got) == want
                      and len({r.get("id") for r in rows}) == len(rows), f"{len(got)} rows, {len(set(got) & want)} of {len(want)} distinct, exits {rcs}"))
        parts.append(("4 concurrent writers: no torn or invalid row on disk", not bad and not torn, f"bad {bad[:2]}, torn tail {torn}"))
        procs = [subprocess.Popen([sys.executable, "-B", str(worker), str(tmp), "creators", f"s{k}", "10", "shared"], stdout=subprocess.DEVNULL,
                                  stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL) for k in range(3)]
        rcs = [p.wait(timeout=120) for p in procs]
        rows, bad, torn = _file_rows(path, "creators", False)
        keys = [r.get("idempotency_key") for r in rows if str(r.get("idempotency_key", "")).startswith("shared-")]
        parts.append(("3 concurrent writers with shared keys: each key lands once", all(r == 0 for r in rcs) and sorted(keys) == sorted(f"shared-{i}" for i in range(10))
                      and len(rows) == len(want) + 10 and not bad and not torn, f"{len(keys)} shared-key rows, {len(rows)} rows, exits {rcs}"))
        # idempotency: the same key from two Store instances (no shared memory) must leave one line on disk
        row = {"platform": "youtube", "handle": "dup", "url": "https://example.test/dup", "added_by": "t", "status": "proposed",
               "source_url": "https://example.test/dup", "rights_note": "test row"}
        a = st.append("creators", dict(row), idempotency_key="same-key")
        after_first = path.read_bytes()
        b = Store(tmp).append("creators", dict(row, handle="retry-1"), idempotency_key="same-key")
        b_preserved = path.read_bytes() == after_first
        c2 = Store(tmp).append("creators", dict(row, handle="retry-2"), idempotency_key="same-key")
        c_preserved = path.read_bytes() == after_first
        rows, bad, torn = _file_rows(path, "creators", False)
        same = [r for r in rows if r.get("idempotency_key") == "same-key"]
        parts.append(("a repeated idempotency key writes once", a.written and not b.written and not c2.written and len(same) == 1
                      and b_preserved and c_preserved and not bad and not torn,
                      f"{len(same)} line(s) with the key on disk; written {a.written}/{b.written}/{c2.written}; bytes preserved {b_preserved}/{c_preserved}"))
        before = len(rows)
        with open(path, "ab") as f:
            f.write(TORN)                                                  # a torn last record, no newline
        torn = st.scan("creators")
        parts.append(("a planted torn last record is detected", not torn.ok and torn.torn_tail, str(torn)[:120]))
        c = Store(tmp).append("creators", dict(row, handle="after"), idempotency_key="after-key")
        raw = path.read_bytes()
        rows, bad, torn_after = _file_rows(path, "creators", False)
        q = [e for e in Store(tmp).quarantined("creators") if base64.b64decode(e.get("raw_b64") or "") == TORN]
        parts.append(("the next append quarantines the torn record and writes cleanly",
                      c.written and len(q) == 1 and b"torn-row" not in raw and raw.endswith(b"\n") and not bad and not torn_after
                      and len(rows) == before + 1 and rows[-1].get("handle") == "after",
                      f"quarantine holds exactly the planted torn bytes {len(q)}x; live rows {before} -> {len(rows)}"))
        parts.append(("a bad row is refused by the schema and not written", _refused(st, path), "creators row without source_url"))
        for table in named:
            if table in schema.TABLES:
                parts.append((f"{table}: a malformed append is refused and leaves JSONL bytes unchanged",
                              _refused(st, st.table_path(table), table, {"source_url": 0}), "non-string source_url"))
        live_before = path.read_bytes()
        rp = st.table_path("creators", True)
        reh_before = rp.read_bytes() if rp.is_file() else b""
        st.append("creators", dict(row, handle="reh"), rehearsal=True, idempotency_key="reh-1")
        reh_rows, reh_bad, reh_torn = _file_rows(rp, "creators", True)
        new_reh = [r for r in reh_rows if r.get("handle") == "reh"]
        parts.append(("rehearsal rows sit in data/_rehearsal and stay out of live totals",
                      path.read_bytes() == live_before and len(new_reh) == 1 and new_reh[0].get("rehearsal") is True and not reh_bad and not reh_torn
                      and rp.read_bytes().startswith(reh_before) and st.count("creators", rehearsal=False) == len(rows),
                      f"live file unchanged {path.read_bytes() == live_before}; rehearsal file holds {len(new_reh)} 'reh' row(s); torn tail {reh_torn}"))
    finally:
        checklib.rmtree(tmp)
    return ctx.all_of(parts)


def _reject_constant(_value):
    raise ValueError("non-standard JSON constant")


def _schema_parts(tables):
    out = []
    values = {"str": "probe", "ts": "2026-01-01T00:00:00Z", "int": 1, "float": 1.0,
              "bool": True, "json": {}, "strs": ["probe"]}
    tmp = checklib.tempdir("a2-schema-")
    try:
        st = Store(tmp)
        st.ensure_files()
        for table in tables:
            if table not in schema.TABLES:
                continue
            fields = schema.TABLES[table].all_fields()
            row = {f.name: f.enum[0] if f.enum else values[f.type] for f in fields if f.req or f.type == "int"}
            row.update(id="a2-probe", created_at=values["ts"], source_url="https://example.test/probe", rights_note="test row")
            if table == "approvals":
                row["digest"] = "0" * 64
            if table == "posts":
                row.update(approved_by="test", approval_ref="test-approval")
            errs = schema.validate(table, row)
            out.append((f"{table}: a complete schema probe is valid", not errs, "; ".join(errs) or "valid"))
            accepted = []
            for field in COMMON_REQUIRED:
                probe = dict(row)
                del probe[field]
                if not schema.validate(table, probe):
                    accepted.append(field)
            out.append((f"{table}: schema refuses each missing SPEC common field", not accepted, f"accepts missing {accepted}"))
            for field in (f for f in fields if f.type == "int"):
                for value in ("not-an-integer", 1.5, True):
                    probe = dict(row, **{field.name: value})
                    errs = schema.validate(table, probe)
                    refused = _refused(st, st.table_path(table), table, probe, field=field.name)
                    out.append((f"{table}.{field.name}: rejects {type(value).__name__} and preserves JSONL bytes",
                                any(f"field {field.name!r}" in e for e in errs) and refused,
                                f"schema rejection {bool(errs)}; append refused without byte changes {refused}"))
    finally:
        checklib.rmtree(tmp)
    return out


def _file_rows(path, table, rehearsal):
    """Read a JSONL file from bytes: (valid rows, bad lines, torn tail). A live row must not carry the rehearsal flag
    and a rehearsal row must carry it."""
    if not path.is_file():
        return [], [(0, "missing or non-regular JSONL file")] if not rehearsal or path.exists() else [], False
    data = path.read_bytes()
    lines = data.split(b"\n")
    rows, bad = [], []
    for n, raw in enumerate(lines[:-1], 1):
        if not raw.strip():
            continue
        try:
            r = json.loads(raw.decode("utf-8"), parse_constant=_reject_constant)
        except (UnicodeDecodeError, ValueError):
            bad.append((n, "not JSON"))
            continue
        if not isinstance(r, dict):
            bad.append((n, "not an object"))
            continue
        errs = [f"SPEC field {k!r} must be a nonempty string" for k in COMMON_REQUIRED
                if not isinstance(r.get(k), str) or not r[k].strip()]
        errs += schema.validate(table, r)
        if errs:
            bad.append((n, errs[0]))
        elif bool(r.get("rehearsal")) != rehearsal:
            bad.append((n, "rehearsal flag does not match the folder"))
        else:
            rows.append(r)
    return rows, bad, bool(lines[-1])


def _snapshot(src, dst):
    lock_path = src / ".writer.lock"
    deadline = time.monotonic() + 60
    while True:
        if time.monotonic() >= deadline:
            raise TimeoutError("could not take a consistent data/ snapshot in 60s")
        try:
            lock = open(lock_path, "rb")
        except FileNotFoundError:
            lock = None
        try:
            if lock is not None:
                try:
                    fcntl.flock(lock.fileno(), fcntl.LOCK_SH | fcntl.LOCK_NB)
                except BlockingIOError:
                    time.sleep(0.005)
                    continue
            error = None
            try:
                for t in schema.TABLE_NAMES:
                    for sub in ("", "_rehearsal"):
                        source, target = src / sub / f"{t}.jsonl", dst / sub / f"{t}.jsonl"
                        if source.is_file():
                            shutil.copy2(source, target)
                        elif not sub or source.exists():
                            raise FileNotFoundError(f"not a regular JSONL file: {source}")
                        else:
                            target.unlink(missing_ok=True)
                missing = [t for t in schema.TABLE_NAMES if not (dst / f"{t}.jsonl").is_file()]
                if missing:
                    raise FileNotFoundError(f"snapshot missing required JSONL files: {missing}")
            except OSError as exc:
                error = exc
            # Writers create the lock before changing data and never remove it. Discard a copy raced by its creation.
            if lock is None and lock_path.exists():
                continue
            if error is not None:
                raise error
            return
        finally:
            if lock is not None:
                lock.close()


def _rebuild_parts(ctx):
    src = ctx.root / "data"
    tmp = checklib.tempdir("a2-rebuild-")
    out = []
    try:
        (tmp / "data" / "_rehearsal").mkdir(parents=True)
        want, current, bad = {}, {}, []
        # Snapshot data/ consistently, then count the copies, never the live files.
        try:
            _snapshot(src, tmp / "data")
        except Exception as exc:        # a lock that cannot be taken is a failure to report, not a reason to read unlocked
            return [("consistent data/ snapshot with every required JSONL file", False, f"{type(exc).__name__}: {exc}"[:160])]
        env = {"ZS_ENGINE_ROOT": str(tmp), "UV_CACHE_DIR": str(tmp / "uv-cache"), "UV_PYTHON_DOWNLOADS": "never"}
        sc = ctx.sh([str(ctx.root / "bin" / "engine"), "--root", str(tmp), "db", "scan"], cache=False, env=env)
        out.append(("engine db scan: no torn or invalid line in the consistent snapshot", sc.ok,
                    sc.out.strip().splitlines()[-1][:120] if sc.out.strip() else f"exit {sc.rc}"))
        for t in schema.TABLE_NAMES:
            counts = {}
            for flag, sub in ((False, ""), (True, "_rehearsal")):
                f = tmp / "data" / sub / f"{t}.jsonl"
                rows, b, torn = _file_rows(f, t, flag)
                counts["rehearsal" if flag else "live"] = len(rows)
                if not flag:
                    gone = {r["supersedes"] for r in rows if r.get("supersedes")}
                    current[t] = sorted(r["id"] for r in rows if r["id"] not in gone)
                bad += [f"{sub + '/' if sub else ''}{t}.jsonl:{n} {why}" for n, why in b]
                if torn:
                    bad.append(f"{sub + '/' if sub else ''}{t}.jsonl: torn tail")
            want[t] = counts
        out.append(("every live and rehearsal JSONL line parses and validates (read here)", not bad, "; ".join(bad[:3]) or "clean"))
        reh_total = sum(c["rehearsal"] for c in want.values())
        out.append(("rehearsal rows exist in data/_rehearsal", reh_total > 0, f"{reh_total} rehearsal rows"))
        r = ctx.sh([str(ctx.root / "bin" / "engine"), "--root", str(tmp), "db", "rebuild"], timeout=300, cache=False,
                   env=env)
        db = tmp / "data" / "engine.sqlite"
        if not r.ok or not db.is_file():
            out.append(("engine db rebuild recreates engine.sqlite from JSONL", False, f"exit {r.rc}: {r.out.strip()[-120:]}"))
            return out
        con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
        diffs, view_diffs = [], []
        try:
            for t, c in want.items():
                live = con.execute(f'SELECT COUNT(*) FROM "{t}" WHERE rehearsal = 0').fetchone()[0]
                reh = con.execute(f'SELECT COUNT(*) FROM "{t}" WHERE rehearsal = 1').fetchone()[0]
                every = con.execute(f'SELECT COUNT(*) FROM "{t}"').fetchone()[0]
                odd = con.execute(f'SELECT COUNT(*) FROM "{t}" WHERE rehearsal IS NULL OR rehearsal NOT IN (0, 1)').fetchone()[0]
                if (live, reh) != (c["live"], c["rehearsal"]) or every != c["live"] + c["rehearsal"] or odd:
                    diffs.append(f"{t}: jsonl {c['live']}/{c['rehearsal']} sqlite {live}/{reh}, all rows {every}, odd rehearsal values {odd}")
                view = con.execute(f'SELECT id, rehearsal FROM "live_{t}"').fetchall()
                if sorted(r[0] for r in view) != current[t] or any(r[1] != 0 for r in view):
                    view_diffs.append(f"live_{t}: expected {len(current[t])} current live JSONL rows; got {len(view)}, row identities or rehearsal flags differ")
        except sqlite3.Error as exc:
            diffs.append(f"sqlite: {exc}")
            view_diffs.append(f"sqlite: {exc}")
        finally:
            con.close()
        total = sum(c["live"] for c in want.values())
        out.append(("engine db rebuild recreates engine.sqlite with equal live and rehearsal counts", not diffs,
                    "; ".join(diffs[:3]) or f"{len(want)} tables, {total} live and {reh_total} rehearsal rows"))
        out.append(("live views exclude rehearsal rows and match current live JSONL totals", not view_diffs,
                    "; ".join(view_diffs[:3]) or f"{len(current)} live views match"))
    finally:
        checklib.rmtree(tmp)
    return out


def _refused(st, path, table="creators", row=None, *, field="source_url"):
    before = path.read_bytes()
    try:
        st.append(table, {"platform": "youtube", "handle": "x"} if row is None else row)
    except schema.ValidationError as exc:
        return path.read_bytes() == before and exc.table == table and any(field in e for e in exc.errors)
    except Exception:
        return False
    return False

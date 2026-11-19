"""JSONL store: the durable record (SPEC 3.5). SQLite is a disposable index built from these files.

Guarantees
  * One writer at a time: an exclusive `flock` on data/.writer.lock covers check, repair and append.
  * Each row is one `write()` of a full line to an O_APPEND file, then `fsync`. A crash leaves at most
    one unterminated tail.
  * A torn tail (bytes after the last newline) is quarantined before the next append. If the tail is a
    complete valid row, only the missing newline is repaired.
  * An idempotency key writes once per table. A repeat returns the first row and writes nothing.
  * Rehearsal rows go to data/_rehearsal/ and never count as live.
  * Corrections append a superseding row. Rows are never edited in place.
  * `audit` rows form a hash chain computed under the same lock.
"""
from __future__ import annotations

import base64
import fcntl
import json
import os
import secrets
import time
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterator

from . import paths, schema
from .atomic import atomic_write_bytes, fsync_dir
from .hashing import sha256_bytes, sha256_json

LOCK_TIMEOUT_S = 60.0
GENESIS_HASH = "0" * 64


class LockTimeout(RuntimeError):
    pass


class StaleCorrection(RuntimeError):
    """The row to correct was already superseded (two writers corrected the same predecessor)."""


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")


def new_id(prefix: str, idem: str | None = None, table: str = "", rehearsal: bool = False) -> str:
    """Row id. A key-derived id is namespaced by table and by store (live or rehearsal), so the same key
    written to both stores gives two different ids."""
    if idem is not None:
        ns = table + (":rehearsal" if rehearsal else "")
        return f"{prefix}_{sha256_bytes((ns + ':' + idem).encode())[:20]}"
    return f"{prefix}_{time.time_ns():x}{secrets.token_hex(3)}"


@dataclass
class AppendResult:
    row: dict
    written: bool            # False when an idempotency key already existed
    repaired: str | None = None   # "quarantined" | "newline_added" when a torn tail was handled


@dataclass
class ScanReport:
    table: str
    path: str
    rows: int
    bad_lines: list[tuple[int, str]]      # (line number, reason)
    torn_tail: bool

    @property
    def ok(self) -> bool:
        return not self.bad_lines and not self.torn_tail


class _Index:
    """Incremental id and idempotency-key index for one JSONL file (valid while the file only grows)."""
    __slots__ = ("inode", "offset", "ids", "idem")

    def __init__(self) -> None:
        self.inode = -1
        self.offset = 0
        self.ids: set[str] = set()
        self.idem: dict[str, dict] = {}


class Store:
    def __init__(self, root: str | Path | None = None):
        self.root = Path(root).resolve() if root else paths.engine_root()
        self.dir = paths.data_dir(self.root)
        self.rehearsal_dir = self.dir / "_rehearsal"
        self.quarantine_dir = self.dir / "_quarantine"
        self.lock_path = self.dir / ".writer.lock"
        self._indexes: dict[str, _Index] = {}
        self._lock_depth = 0
        self._lock_fd: int | None = None

    # ---- paths ----------------------------------------------------------------------------
    def table_path(self, table: str, rehearsal: bool = False) -> Path:
        if table not in schema.TABLES:
            raise KeyError(f"unknown table {table!r}")
        return (self.rehearsal_dir if rehearsal else self.dir) / f"{table}.jsonl"

    def ensure_files(self) -> None:
        """Create an empty JSONL file for every table (live) and the rehearsal folder."""
        self.dir.mkdir(parents=True, exist_ok=True)
        self.rehearsal_dir.mkdir(parents=True, exist_ok=True)
        with self.writer_lock():
            for t in schema.TABLE_NAMES:
                p = self.table_path(t)
                if not p.exists():
                    p.touch()

    # ---- the one writer lock --------------------------------------------------------------
    @contextmanager
    def writer_lock(self, timeout: float = LOCK_TIMEOUT_S) -> Iterator[None]:
        if self._lock_depth:                       # re-entrant inside one process
            self._lock_depth += 1
            try:
                yield
            finally:
                self._lock_depth -= 1
            return
        self.dir.mkdir(parents=True, exist_ok=True)
        fd = os.open(self.lock_path, os.O_RDWR | os.O_CREAT, 0o644)
        deadline = time.monotonic() + timeout
        try:
            while True:
                try:
                    fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                    break
                except BlockingIOError:
                    if time.monotonic() > deadline:
                        raise LockTimeout(f"could not take {self.lock_path} in {timeout}s") from None
                    time.sleep(0.005)
            self._lock_fd, self._lock_depth = fd, 1
            try:
                yield
            finally:
                self._lock_depth, self._lock_fd = 0, None
                fcntl.flock(fd, fcntl.LOCK_UN)
        finally:
            os.close(fd)

    # ---- quarantine -----------------------------------------------------------------------
    def _quarantine(self, table: str, raw: bytes, reason: str, source: Path, line_no: int | None = None) -> None:
        self.quarantine_dir.mkdir(parents=True, exist_ok=True)
        entry = {
            "table": table, "quarantined_at": utc_now(), "reason": reason, "source": source.name,
            "line": line_no, "bytes": len(raw), "sha256": sha256_bytes(raw),
            "raw_b64": base64.b64encode(raw).decode("ascii"),
            "raw_text": raw.decode("utf-8", errors="replace")[:2000],
        }
        qp = self.quarantine_dir / f"{table}.quarantine.jsonl"
        with open(qp, "ab") as f:
            f.write((json.dumps(entry, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8"))
            f.flush()
            os.fsync(f.fileno())
        fsync_dir(self.quarantine_dir)

    def quarantined(self, table: str) -> list[dict]:
        qp = self.quarantine_dir / f"{table}.quarantine.jsonl"
        if not qp.exists():
            return []
        return [json.loads(ln) for ln in qp.read_text(encoding="utf-8").splitlines() if ln.strip()]

    def _repair_tail(self, table: str, path: Path) -> str | None:
        """Under the lock: handle bytes after the last newline. Returns what was done."""
        if not path.exists() or path.stat().st_size == 0:
            return None
        with open(path, "rb") as f:
            data = f.read()
        if data.endswith(b"\n"):
            return None
        cut = data.rfind(b"\n") + 1
        tail = data[cut:]
        ok = False
        try:
            row = json.loads(tail.decode("utf-8"))
            ok = isinstance(row, dict) and not schema.validate(table, row)
        except (UnicodeDecodeError, json.JSONDecodeError):
            ok = False
        if ok:
            with open(path, "ab") as f:
                f.write(b"\n")
                f.flush()
                os.fsync(f.fileno())
            self._indexes.pop(str(path), None)
            return "newline_added"
        self._quarantine(table, tail, "torn_tail", path)
        fd = os.open(path, os.O_RDWR)
        try:
            os.ftruncate(fd, cut)
            os.fsync(fd)
        finally:
            os.close(fd)
        self._indexes.pop(str(path), None)
        return "quarantined"

    # ---- index ----------------------------------------------------------------------------
    def _index(self, path: Path) -> _Index:
        key = str(path)
        idx = self._indexes.get(key)
        if idx is None:
            idx = self._indexes[key] = _Index()
        try:
            st = path.stat()
        except FileNotFoundError:
            idx.inode, idx.offset, idx.ids, idx.idem = -1, 0, set(), {}
            return idx
        if st.st_ino != idx.inode or st.st_size < idx.offset:
            idx.inode, idx.offset, idx.ids, idx.idem = st.st_ino, 0, set(), {}
        if st.st_size > idx.offset:
            with open(path, "rb") as f:
                f.seek(idx.offset)
                chunk = f.read()
            end = chunk.rfind(b"\n") + 1            # only complete lines
            for line in chunk[:end].splitlines():
                try:
                    row = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if isinstance(row, dict):
                    if "id" in row:
                        idx.ids.add(row["id"])
                    if row.get("idempotency_key") is not None:
                        idx.idem.setdefault(row["idempotency_key"], row)
            idx.offset += end
        return idx

    # ---- append ---------------------------------------------------------------------------
    def append(self, table: str, row: dict, *, rehearsal: bool = False,
               idempotency_key: str | None = None) -> AppendResult:
        t = schema.TABLES.get(table)
        if t is None:
            raise KeyError(f"unknown table {table!r}")
        row = dict(row)
        if "rehearsal" in row and not isinstance(row["rehearsal"], bool):
            raise schema.ValidationError(table, ["field 'rehearsal' must be bool"])
        if row.get("rehearsal") is False and rehearsal:
            raise ValueError(f"{table}: payload says rehearsal=false but the call routes to the rehearsal store")
        rehearsal = bool(rehearsal or row.get("rehearsal"))      # a payload flag routes the row too
        row.pop("rehearsal", None)
        idem = idempotency_key if idempotency_key is not None else row.get("idempotency_key")
        if idem is not None:
            row["idempotency_key"] = idem
        row.setdefault("id", new_id(t.prefix, idem, table, rehearsal))
        row.setdefault("created_at", utc_now())
        if t.internal:
            row.setdefault("source_url", schema.INTERNAL_SOURCE)
            row.setdefault("rights_note", schema.INTERNAL_RIGHTS)
        if rehearsal:
            row["rehearsal"] = True
        if table == "audit":                       # real values are computed under the lock below
            row["prev_hash"], row["hash"] = GENESIS_HASH, GENESIS_HASH
        errs = schema.validate(table, row)
        if errs:
            raise schema.ValidationError(table, errs)
        path = self.table_path(table, rehearsal)
        path.parent.mkdir(parents=True, exist_ok=True)
        with self.writer_lock():
            repaired = self._repair_tail(table, path)
            idx = self._index(path)
            if idem is not None and idem in idx.idem:
                return AppendResult(idx.idem[idem], False, repaired)
            if row["id"] in idx.ids:
                raise ValueError(f"{table}: id {row['id']!r} already exists")
            if table == "audit":
                row["prev_hash"] = self._last_audit_hash(path)
                row["hash"] = audit_hash(row)
            line = (json.dumps(row, ensure_ascii=False, sort_keys=True, allow_nan=False) + "\n").encode("utf-8")
            new_file = not path.exists()
            fd = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o644)
            try:
                n = os.write(fd, line)
                while n < len(line):                       # a short write must not leave a torn row
                    n += os.write(fd, line[n:])
                os.fsync(fd)
            finally:
                os.close(fd)
            if new_file:
                fsync_dir(path.parent)
            return AppendResult(row, True, repaired)

    def find_idem(self, table: str, key: str, *, rehearsal: bool = False) -> dict | None:
        """The row already written under this idempotency key in this store, or None."""
        path = self.table_path(table, rehearsal)
        with self.writer_lock():
            self._repair_tail(table, path)
            return self._index(path).idem.get(key)

    def correct(self, table: str, old_id: str, changes: dict, *, rehearsal: bool = False,
                idempotency_key: str | None = None) -> AppendResult:
        """Append a superseding row: the old row's fields with `changes` applied.

        Runs under the writer lock: the old row must still be current in its own store (live or
        rehearsal). A second correction of an already-superseded row raises `StaleCorrection`; correct
        the newest row instead. A repeated idempotency key returns the first result."""
        with self.writer_lock():
            if idempotency_key is not None:
                hit = self.find_idem(table, idempotency_key, rehearsal=rehearsal)
                if hit is not None:
                    return AppendResult(hit, False)
            old = self.get(table, old_id, rehearsal=rehearsal)
            if old is None:
                raise KeyError(f"{table}: no {'rehearsal ' if rehearsal else ''}row {old_id!r}")
            newer = [r["id"] for r in self.read(table, rehearsal=rehearsal) if r.get("supersedes") == old_id]
            if newer:
                raise StaleCorrection(f"{table}: row {old_id!r} is already superseded by {newer}; correct the newest row")
            new = {k: v for k, v in old.items()
                   if k not in ("id", "created_at", "idempotency_key", "supersedes", "rehearsal")}
            new.update({k: v for k, v in changes.items() if k != "rehearsal"})
            new["supersedes"] = old_id
            return self.append(table, new, rehearsal=rehearsal, idempotency_key=idempotency_key)

    # ---- audit chain ----------------------------------------------------------------------
    def _last_audit_hash(self, path: Path) -> str:
        last = None
        if path.exists():
            with open(path, "rb") as f:
                for line in f:
                    if line.strip():
                        last = line
        if last is None:
            return GENESIS_HASH
        return json.loads(last)["hash"]

    def verify_audit_chain(self, rehearsal: bool = False) -> tuple[bool, str]:
        """Verify the chain from the raw file bytes. A malformed, schema-invalid, unterminated or
        wrongly-placed line is a failure, never skipped; so is a null or missing hash."""
        path = self.table_path("audit", rehearsal)
        if not path.exists():
            return True, "chain intact (no audit file)"
        data = path.read_bytes()
        if data and not data.endswith(b"\n"):
            return False, "audit file ends with an unterminated line"
        prev = GENESIS_HASH
        seen: set[str] = set()
        n = 0
        for raw in data.split(b"\n")[:-1]:
            n += 1
            if not raw.strip():
                return False, f"line {n}: blank line inside the audit chain"
            try:
                row = json.loads(raw.decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError):
                return False, f"line {n}: not valid JSON"
            if not isinstance(row, dict):
                return False, f"line {n}: not a JSON object"
            errs = schema.validate("audit", row) or self._placement_errors(row, path)
            if errs:
                return False, f"line {n} ({row.get('id')}): " + "; ".join(errs)
            if not (isinstance(row.get("hash"), str) and isinstance(row.get("prev_hash"), str)):
                return False, f"line {n} ({row.get('id')}): hash or prev_hash is not a string"
            if row["id"] in seen:
                return False, f"line {n} ({row['id']}): duplicate id"
            seen.add(row["id"])
            if row["prev_hash"] != prev:
                return False, f"row {n} ({row['id']}): prev_hash does not match the row before it"
            if audit_hash(row) != row["hash"]:
                return False, f"row {n} ({row['id']}): content does not match its hash"
            prev = row["hash"]
        return True, "chain intact"

    # ---- read -----------------------------------------------------------------------------
    def _iter_file(self, table: str, path: Path) -> Iterator[tuple[int, dict | None, str | None]]:
        if not path.exists():
            return
        with open(path, "rb") as f:
            data = f.read()
        lines = data.split(b"\n")
        # The last element is b"" (file ends with a newline) or a torn tail: never yield it as a row.
        for n, raw in enumerate(lines[:-1], 1):
            if not raw.strip():
                continue
            try:
                row = json.loads(raw.decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError):
                yield n, None, "not valid JSON"
                continue
            if not isinstance(row, dict):
                yield n, None, "not a JSON object"
                continue
            errs = schema.validate(table, row) or self._placement_errors(row, path)
            if errs:
                yield n, None, "; ".join(errs)
                continue
            yield n, row, None

    def _placement_errors(self, row: dict, path: Path) -> list[str]:
        """A row's rehearsal flag must match the store it sits in (live rows never carry the flag)."""
        in_rehearsal = path.parent == self.rehearsal_dir
        if bool(row.get("rehearsal")) == in_rehearsal:
            return []
        return ["rehearsal row in the live file" if not in_rehearsal
                else "row in the rehearsal folder is not flagged rehearsal"]

    def read(self, table: str, *, rehearsal: bool | None = False) -> list[dict]:
        """Valid rows. rehearsal False = live only, True = rehearsal only, None = both."""
        out: list[dict] = []
        for flag in ((False,) if rehearsal is False else (True,) if rehearsal is True else (False, True)):
            for _, row, _err in self._iter_file(table, self.table_path(table, flag)):
                if row is not None:
                    out.append(row)
        return out

    def current(self, table: str, *, rehearsal: bool | None = False) -> list[dict]:
        """Rows that no later row supersedes."""
        rows = self.read(table, rehearsal=rehearsal)
        gone = {r["supersedes"] for r in rows if r.get("supersedes")}
        return [r for r in rows if r["id"] not in gone]

    def get(self, table: str, row_id: str, *, rehearsal: bool | None = None) -> dict | None:
        for r in self.read(table, rehearsal=rehearsal):
            if r["id"] == row_id:
                return r
        return None

    def count(self, table: str, *, rehearsal: bool | None = False) -> int:
        return len(self.read(table, rehearsal=rehearsal))

    def counts(self, *, rehearsal: bool | None = False) -> dict[str, int]:
        return {t: self.count(t, rehearsal=rehearsal) for t in schema.TABLE_NAMES}

    # ---- scan / repair --------------------------------------------------------------------
    def scan(self, table: str, *, rehearsal: bool = False) -> ScanReport:
        path = self.table_path(table, rehearsal)
        bad: list[tuple[int, str]] = []
        rows = 0
        for n, row, err in self._iter_file(table, path):
            if row is None:
                bad.append((n, err or "invalid"))
            else:
                rows += 1
        torn = path.exists() and path.stat().st_size > 0 and not path.read_bytes().endswith(b"\n")
        return ScanReport(table, str(path), rows, bad, torn)

    def repair(self, table: str, *, rehearsal: bool = False) -> dict:
        """Quarantine a torn tail and any invalid lines; rewrite the file atomically. Under the lock."""
        path = self.table_path(table, rehearsal)
        with self.writer_lock():
            tail = self._repair_tail(table, path)
            if not path.exists():
                return {"table": table, "tail": tail, "moved": 0}
            keep: list[bytes] = []
            moved = 0
            for n, raw in enumerate(path.read_bytes().split(b"\n")[:-1], 1):
                if not raw.strip():
                    continue
                bad = None
                try:
                    obj = json.loads(raw.decode("utf-8"))
                    errs = ((schema.validate(table, obj) or self._placement_errors(obj, path))
                            if isinstance(obj, dict) else ["not a JSON object"])
                    bad = "; ".join(errs) if errs else None
                except (UnicodeDecodeError, json.JSONDecodeError):
                    bad = "not valid JSON"
                if bad:
                    self._quarantine(table, raw, f"invalid_line: {bad}", path, n)
                    moved += 1
                else:
                    keep.append(raw)
            if moved:
                atomic_write_bytes(path, b"".join(k + b"\n" for k in keep))
                self._indexes.pop(str(path), None)
            return {"table": table, "tail": tail, "moved": moved}


def audit_hash(row: dict) -> str:
    body = {k: v for k, v in row.items() if k != "hash"}
    return sha256_json(body)


_default: Store | None = None


def default_store() -> Store:
    global _default
    root = paths.engine_root()
    if _default is None or _default.root != root:
        _default = Store(root)
    return _default


def append(table: str, row: dict, **kw: Any) -> AppendResult:
    return default_store().append(table, row, **kw)


def read(table: str, **kw: Any) -> list[dict]:
    return default_store().read(table, **kw)

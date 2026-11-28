"""Retention (spec 2.7, SS-044): move prospect runs to trash 90 days after they were sealed, purge trash after 14.

Threat model: one trusted user on his own Mac. The risks are program and agent mistakes and our own concurrent
runs. A hostile local process is out of scope.

Two phases.
  Plan: read and validate everything, build the full candidate list. Any problem stops the run with nothing changed:
  a symlink in prospects, outreach or clients; a missing or unreadable outreach log; a malformed row; a KEEP event
  that resolves to no cell; an unreadable clients/ or subjects/ folder; a git repo inside a run.
  Act (live runs only): hold the outreach writer lock (outreach/.log.lock, the one Log.add takes) from the final plan
  through the end. For each run: append an intent record, rename the run into retention/trash/<UTC stamp>/<cell>/
  <date>/<run id>/ (same filesystem, atomic), append a done record. Live runs are never rmtree'd. Empty date folders stay.
  Trash older than 14 days is purged at the end of a live run; the nightly backup covers that window.

A cell is KEPT when the outreach logs hold a reply, call, payment, opt_out or bounce for it: on the row's own cell and
on every cell linked to that contact (same contact_ref, or same mailbox_tag through the union-find in outreach.py,
across log.jsonl and suppression.jsonl). A cell is also kept when it, or one of its subjects, became a client (a
non-hidden entry in clients/ named like it, with or without .json). Names compare after strip().casefold().

Age comes from the run's manifest.json (sealed_at, else date), UTC. A run with no readable manifest, or one that is
not sealed or not a prospects run, is kept and reported. The live cutoff is fixed at 90 days; `days` and a clock
other than now are for dry runs. A dry run creates nothing, not even a lock file. Stdlib only.
"""
import datetime
import hashlib
import json
import os
import re
import shutil
import sys
from pathlib import Path

from . import evidence, outreach

DAYS = 90
TRASH_DAYS = 14
KEEP_EVENTS = ("reply", "call", "payment", "opt_out", "bounce")
_DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
_STAMP = re.compile(r"\d{8}T\d{6}Z")
_STAMP_FMT = "%Y%m%dT%H%M%SZ"
_TS_FMT = "%Y-%m-%dT%H:%M:%SZ"


class RetentionError(Exception):
    pass


def _norm(v):
    return v.strip().casefold()


def _check_no_symlinks(top):
    """Refuse a symlink anywhere under top (top included)."""
    top = Path(top)
    if top.is_symlink():
        raise RetentionError(f"symlink: {top}; refused")
    if not top.is_dir():
        return
    stack = [top]
    while stack:
        try:
            entries = list(os.scandir(stack.pop()))
        except OSError as e:
            raise RetentionError(f"cannot read a folder under {top}: {e}")
        for e in entries:
            if e.is_symlink():
                raise RetentionError(f"symlink: {e.path}; refused")
            if e.is_dir():
                stack.append(e.path)


def _read_rows(path, required):
    """Parse a JSONL ledger without locking or creating anything. A bad line raises; it is never skipped."""
    p = Path(path)
    if not p.exists():
        if required:
            raise RetentionError(f"{p} is missing; the store is initialised with it, so this is an error")
        return []
    if not p.is_file():
        raise RetentionError(f"{p} is not a regular file")
    try:
        data = p.read_bytes()
    except OSError as e:
        raise RetentionError(f"cannot read {p}: {e}")
    rows = []
    for n, raw in enumerate(data.split(b"\n"), 1):
        if not raw.strip():
            continue
        try:
            row = json.loads(raw)
        except ValueError:
            row = None
        if not isinstance(row, dict):
            raise RetentionError(f"{p}: malformed row {n}")
        for k in ("event", "contact_ref", "cell", "mailbox_tag"):
            if row.get(k) is not None and not isinstance(row[k], str):
                raise RetentionError(f"{p}: row {n} has a bad {k}")
        if not required:
            row.setdefault("event", "suppress")
        if not row.get("contact_ref") or not row.get("event"):
            raise RetentionError(f"{p}: row {n} lacks event or contact_ref")
        rows.append(row)
    return rows


def protected_cells(rows):
    """{normalised cell: reason} for every cell a KEEP row protects, directly or through its contact group."""
    find = outreach.contact_groups(rows)
    group_cells = {}
    for r in rows:
        if r.get("cell") and r["cell"].strip():
            group_cells.setdefault(find(("r", r["contact_ref"])), set()).add(_norm(r["cell"]))
    kept = {}
    for r in rows:
        ev = r["event"]
        if ev not in KEEP_EVENTS:
            continue
        cells = set(group_cells.get(find(("r", r["contact_ref"])), ()))
        if r.get("cell") and r["cell"].strip():
            cells.add(_norm(r["cell"]))
        if not cells:
            raise RetentionError(f"a {ev} event for {r['contact_ref']!r} resolves to no cell; nothing deleted")
        for c in cells:
            kept.setdefault(c, f"log shows {ev}")
    return kept


def client_names(base):
    """Normalised names of the non-hidden entries in clients/, with and without .json."""
    d = base / "clients"
    if not d.is_dir():
        raise RetentionError(f"{d} is missing or not a folder")
    names = set()
    try:
        for e in d.iterdir():
            if e.name.startswith("."):
                continue
            n = _norm(e.name)
            names.add(n[:-5] if n.endswith(".json") else n)
    except OSError as e:
        raise RetentionError(f"cannot read {d}: {e}")
    return names


def _subject_slugs(cell_dir):
    d = cell_dir / "subjects"
    if not d.exists():
        return set()
    try:
        return {_norm(f.stem) for f in d.iterdir() if f.suffix == ".json" and not f.name.startswith(".")}
    except OSError as e:
        raise RetentionError(f"cannot read {d}: {e}")


def _parse_ts(v):
    try:
        return datetime.datetime.strptime(v, _TS_FMT).replace(tzinfo=datetime.timezone.utc)
    except (TypeError, ValueError):
        return None


def _run_age_basis(run_dir):
    """(manifest, sha256, datetime) or (None, None, reason) when the run cannot be aged safely."""
    try:
        raw = (run_dir / evidence.MANIFEST).read_bytes()
        m = evidence._check_manifest(json.loads(raw))
    except (OSError, ValueError, evidence.EvidenceError) as e:
        return None, None, f"no readable manifest ({e})"
    if m["scope"] != "prospects":
        return None, None, f"manifest scope is {m['scope']!r}"
    if not m["sealed"]:
        return None, None, "run is not sealed"
    ts = _parse_ts(m.get("sealed_at"))
    if ts is None:
        try:
            ts = datetime.datetime.fromisoformat(m["date"]).replace(tzinfo=datetime.timezone.utc)
        except ValueError:
            return None, None, "manifest has no usable date"
    return m, hashlib.sha256(raw).hexdigest(), ts


def plan(base, now, days=DAYS):
    """Read everything. Returns (candidates, kept). candidate = dict; kept = list of (cell, date, run_id, reason)."""
    for part in ("prospects", "outreach", "clients"):
        _check_no_symlinks(base / part)
    rows = _read_rows(base / "outreach" / "log.jsonl", required=True)
    rows += _read_rows(base / "outreach" / "suppression.jsonl", required=False)
    keep_cells = protected_cells(rows)
    clients = client_names(base)
    cutoff = now - datetime.timedelta(days=days)
    candidates, kept = [], []
    pdir = base / "prospects"
    cells = sorted(p for p in pdir.iterdir() if p.is_dir() and not p.name.startswith(".")) if pdir.is_dir() else []
    for cell in cells:
        key = _norm(cell.name)
        why = keep_cells.get(key) or ("became a client" if key in clients or _subject_slugs(cell) & clients else None)
        runs = cell / "runs"
        if not runs.is_dir():
            continue
        for day in sorted(p for p in runs.iterdir() if p.is_dir() and _DATE.fullmatch(p.name)):
            for rd in sorted(p for p in day.iterdir() if p.is_dir()):
                evidence.Run(rd, base)   # inside the store and outside any git repo
                m, sha, basis = _run_age_basis(rd)
                if m is None:
                    kept.append((cell.name, day.name, rd.name, basis))
                elif basis >= cutoff:
                    continue
                elif why:
                    kept.append((cell.name, day.name, rd.name, why))
                else:
                    candidates.append({"cell": cell.name, "date": day.name, "run_id": rd.name, "path": rd,
                                       "files": len(m["files"]), "manifest_sha256": sha, "sealed": True,
                                       "sealed_at": basis.strftime(_TS_FMT)})
    return candidates, kept


def _append(base, rec):
    d = evidence.safe_dir(base, "retention")
    if (d / "log.jsonl").is_symlink():
        raise RetentionError("retention/log.jsonl is a symlink; refused")
    evidence.append_line(d / "log.jsonl", rec)


def purge_trash(base, now, out=sys.stdout):
    trash = base / "retention" / "trash"
    if not trash.is_dir():
        return []
    gone = []
    for d in sorted(trash.iterdir()):
        if d.is_symlink() or not d.is_dir() or not _STAMP.fullmatch(d.name):
            continue
        stamp = datetime.datetime.strptime(d.name, _STAMP_FMT).replace(tzinfo=datetime.timezone.utc)
        if now - stamp > datetime.timedelta(days=TRASH_DAYS):
            shutil.rmtree(d)
            _append(base, {"ts": now.strftime(_TS_FMT), "phase": "purged", "trash": d.name})
            print(f"PURGED trash/{d.name}", file=out)
            gone.append(d.name)
    return gone


def run(environ=None, now=None, days=DAYS, dry_run=False, out=sys.stdout):
    """Returns (moved, kept). A live run always uses 90 days and the real clock unless a test injects `now`."""
    if not dry_run and days != DAYS:
        raise RetentionError("--days is allowed only with --dry-run")
    base = evidence.root(environ)
    if not base.is_dir():
        raise RetentionError(f"evidence root {base} does not exist")
    now = now or datetime.datetime.now(datetime.timezone.utc)
    prefix = "WOULD MOVE" if dry_run else "MOVED"
    if dry_run:
        cands, kept = plan(base, now, days)
        moved = cands
        for c in cands:
            print(f"{prefix} {c['cell']}/{c['date']}/{c['run_id']}", file=out)
    else:
        outdir = base / "outreach"
        if not outdir.is_dir():
            raise RetentionError(f"{outdir} is missing")
        moved = []
        with evidence.dir_lock(outdir, name=".log.lock"):
            cands, kept = plan(base, now, days)   # the final eligibility check, under the writer lock
            stamp = now.strftime(_STAMP_FMT)
            for c in cands:
                rec = {"ts": now.strftime(_TS_FMT), "cell": c["cell"], "date": c["date"], "run_id": c["run_id"],
                       "files": c["files"], "manifest_sha256": c["manifest_sha256"], "sealed": c["sealed"],
                       "sealed_at": c["sealed_at"], "days": days, "cutoff": (now - datetime.timedelta(days=days)).strftime(_TS_FMT),
                       "root": str(base)}
                _append(base, {**rec, "phase": "intent"})
                dest = evidence.safe_dir(base, "retention", "trash", stamp, c["cell"], c["date"]) / c["run_id"]
                if dest.exists():
                    raise RetentionError(f"{dest} already exists; refused")
                c["path"].rename(dest)
                _append(base, {**rec, "phase": "done", "trash": f"{stamp}/{c['cell']}/{c['date']}/{c['run_id']}"})
                print(f"{prefix} {c['cell']}/{c['date']}/{c['run_id']}", file=out)
                moved.append(c)
        purge_trash(base, now, out)
    for cell, day, rid, why in kept:
        print(f"KEEP {cell}/{day}/{rid} ({why})", file=out)
    print(f"{'dry run: ' if dry_run else ''}{len(moved)} run(s) {'would be ' if dry_run else ''}moved to trash, "
          f"{len(kept)} kept ({days} days)", file=out)
    return moved, kept


def add_arguments(ap):
    ap.add_argument("--dry-run", action="store_true", help="list what would move; create and change nothing")
    ap.add_argument("--days", type=int, default=None, help="dry run only (live runs use 90)")
    ap.add_argument("--today", default=None, help="dry run only: YYYY-MM-DD, 00:00 UTC")


def main(args):
    try:
        if (args.days is not None or args.today) and not args.dry_run:
            raise RetentionError("--days and --today are allowed only with --dry-run")
        days = DAYS if args.days is None else args.days
        if days < 1:
            raise RetentionError("--days must be at least 1")
        now = None
        if args.today:
            now = datetime.datetime.fromisoformat(args.today).replace(tzinfo=datetime.timezone.utc)
        run(now=now, days=days, dry_run=args.dry_run)
    except (RetentionError, evidence.EvidenceError, ValueError, OSError) as e:
        print(f"refused: {e}", file=sys.stderr)
        return 1
    return 0

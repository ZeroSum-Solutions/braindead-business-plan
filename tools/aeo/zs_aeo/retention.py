"""Retention (spec 2.7, SS-044): move prospect runs to trash 90 days after they were sealed, purge trash after 14.

Threat model: one trusted user on his own Mac. The risks are program and agent mistakes and our own concurrent
runs. A hostile local process is out of scope.

Two phases.
  Plan: read and validate everything, build the full candidate list. Any problem stops the run with nothing changed:
  a symlink in prospects, outreach or clients; a missing prospects/ folder; a missing or unreadable outreach log; a
  malformed row or an unknown event; a KEEP event that resolves to no cell; an unreadable clients/ or subjects/ folder;
  a git repo inside a candidate run.
  Act (live runs only): a lock-free preflight plan runs first; then the outreach writer lock (outreach/.log.lock, the one
  Log.add takes) is held from the final re-plan through the end. For each run: append an intent record, rename the run
  into retention/trash/<UTC stamp>/<cell>/<date>/<run id>/ (same filesystem, atomic), append a done record. Live runs are
  never rmtree'd. Empty date folders stay. A failure on one run is reported and the others continue (exit 3).
  Purge, inside the same lock: trash buckets older than 14 days are re-checked with the same keep rules. A run that
  gained a reply, call, payment, opt-out, bounce or client link goes back to its original path (or stays in trash and
  is reported). Otherwise an intent record is written, then the run is rmtree'd, then a done record.

A cell is KEPT when the outreach logs hold a reply, call, payment, opt_out or bounce for it: on the row's own cell and
on every cell linked to that contact (same contact_ref, or same mailbox_tag through the union-find in outreach.py,
across log.jsonl and suppression.jsonl). A cell is also kept when it, or one of its subjects, became a client (a
non-hidden entry in clients/ named like it, with or without .json). Names compare after strip().casefold().

Age comes from the run's manifest.json `sealed_at`, UTC. A run with no readable manifest, no parsable `sealed_at`, or
one that is not sealed or not a prospects run is kept and reported. The live cutoff is fixed at 90 days and the live
entry point takes no clock; `days` and a test clock (`_run(_now=)`) work only for dry runs and tests. A dry run
creates nothing, not even a lock file. Stdlib only.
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
MAX_DAYS = 3650
TRASH_DAYS = 14
KEEP_EVENTS = ("reply", "call", "payment", "opt_out", "bounce")
_DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
_STAMP = re.compile(r"\d{8}T\d{6}Z")
_STAMP_FMT = "%Y%m%dT%H%M%SZ"
_TS_FMT = "%Y-%m-%dT%H:%M:%SZ"
LOCKNAME = ".log.lock"


class RetentionError(Exception):
    pass


def _norm(v):
    return v.strip().casefold()


def _is_json(name):
    return name.lower().endswith(".json")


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


def _check_no_git(run_dir):
    """Walk a run as evidence._inventory does and refuse a nested .git or bare repo."""
    stack = [Path(run_dir)]
    while stack:
        d = stack.pop()
        try:
            entries = list(os.scandir(d))
        except OSError as e:
            raise RetentionError(f"cannot read {d}: {e}")
        for e in entries:
            if e.name.lower() == ".git":
                raise RetentionError(f"git metadata in run: {e.path}; refused")
            if e.is_dir(follow_symlinks=False):
                if evidence._is_bare(Path(e.path)):
                    raise RetentionError(f"bare git repository in run: {e.path}; refused")
                stack.append(e.path)


def _read_rows(path, required):
    """Parse a JSONL ledger without locking or creating anything. A bad line raises; it is never skipped."""
    p = Path(path)
    if not p.exists():
        if required:
            raise RetentionError(f"{p} is missing. A store made by `evidence init` always has it, so something removed "
                                 "it: restore it from the backup before running retention")
        return []
    if not p.is_file():
        raise RetentionError(f"{p} is not a regular file")
    try:
        data = p.read_bytes()
    except OSError as e:
        raise RetentionError(f"cannot read {p}: {e}")
    allowed = outreach.EVENTS if required else ("suppress",)
    rows = []
    for n, raw in enumerate(data.split(b"\n"), 1):
        if not raw.strip():
            continue
        try:
            row = json.loads(raw)
        except ValueError:
            row = None
        if not isinstance(row, dict):
            raise RetentionError(f"{p}: malformed row at line {n}")
        for k in ("event", "contact_ref", "cell", "mailbox_tag"):
            if row.get(k) is not None and not isinstance(row[k], str):
                raise RetentionError(f"{p}: line {n} has a bad {k}")
        if not required:
            row.setdefault("event", "suppress")
        if row.get("event") not in allowed:
            raise RetentionError(f"{p}: unknown event {row.get('event')!r} at line {n}")
        if not row.get("contact_ref"):
            raise RetentionError(f"{p}: line {n} lacks contact_ref")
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
            names.add(n[:-5] if _is_json(n) else n)
    except OSError as e:
        raise RetentionError(f"cannot read {d}: {e}")
    return names


def _subject_slugs(cell_dir):
    d = cell_dir / "subjects"
    if not d.exists():
        return set()
    try:
        return {_norm(f.name[:-5]) for f in d.iterdir() if _is_json(f.name) and not f.name.startswith(".")}
    except OSError as e:
        raise RetentionError(f"cannot read {d}: {e}")


def _parse_ts(v):
    try:
        return datetime.datetime.strptime(v, _TS_FMT).replace(tzinfo=datetime.timezone.utc)
    except (TypeError, ValueError):
        return None


def _run_age_basis(run_dir):
    """(manifest, sha256, sealed_at) or (None, None, reason) when the run cannot be aged safely."""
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
        return None, None, "manifest sealed_at is malformed"
    return m, hashlib.sha256(raw).hexdigest(), ts


def _protection(base):
    """Read the logs and clients once. Returns keep_why(cell_name, cell_dir) -> reason or None."""
    rows = _read_rows(base / "outreach" / "log.jsonl", required=True)
    rows += _read_rows(base / "outreach" / "suppression.jsonl", required=False)
    keep_cells = protected_cells(rows)
    clients = client_names(base)

    def keep_why(name, cell_dir):
        key = _norm(name)
        return keep_cells.get(key) or ("became a client" if key in clients or _subject_slugs(cell_dir) & clients else None)
    return keep_why


def plan(base, now, days=DAYS):
    """Read everything. Returns (candidates, kept, keep_why). candidate = dict; kept = [(cell, date, run, reason)]."""
    for part in ("prospects", "outreach", "clients"):
        _check_no_symlinks(base / part)
    pdir = base / "prospects"
    if not pdir.is_dir():
        raise RetentionError(f"{pdir} is missing or not a folder")
    keep_why = _protection(base)
    cutoff = now - datetime.timedelta(days=days)
    candidates, kept = [], []
    for cell in sorted(p for p in pdir.iterdir() if p.is_dir() and not p.name.startswith(".")):
        why = keep_why(cell.name, cell)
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
                    _check_no_git(rd)
                    candidates.append({"cell": cell.name, "date": day.name, "run_id": rd.name, "path": rd,
                                       "files": len(m["files"]), "manifest_sha256": sha, "sealed": True,
                                       "sealed_at": basis.strftime(_TS_FMT)})
    return candidates, kept, keep_why


def _append(base, rec):
    d = evidence.safe_dir(base, "retention")
    if (d / "log.jsonl").is_symlink():
        raise RetentionError("retention/log.jsonl is a symlink; refused")
    evidence.append_line(d / "log.jsonl", rec)


def _rmdir_quiet(*paths):
    for p in paths:
        try:
            Path(p).rmdir()
        except OSError:
            return


def purge_trash(base, now, keep_why, out=sys.stdout):
    """Inside the writer lock. Returns (purged, restored, failed) run labels."""
    trash = base / "retention" / "trash"
    purged, restored, failed = [], [], []
    if not trash.is_dir():
        return purged, restored, failed
    ts = now.strftime(_TS_FMT)
    for bucket in sorted(trash.iterdir()):
        if bucket.is_symlink() or not bucket.is_dir() or not _STAMP.fullmatch(bucket.name):
            continue
        try:
            stamp = datetime.datetime.strptime(bucket.name, _STAMP_FMT).replace(tzinfo=datetime.timezone.utc)
        except ValueError:
            print(f"SKIPPED trash/{bucket.name} (not a real timestamp)", file=out)
            continue
        if now - stamp <= datetime.timedelta(days=TRASH_DAYS):
            continue
        try:
            cells = sorted(p for p in bucket.iterdir() if p.is_dir() and not p.is_symlink())
            for cell in cells:
                for day in sorted(p for p in cell.iterdir() if p.is_dir() and not p.is_symlink()):
                    for rd in sorted(p for p in day.iterdir() if p.is_dir() and not p.is_symlink()):
                        label = f"{bucket.name}/{cell.name}/{day.name}/{rd.name}"
                        try:
                            orig = base / "prospects" / cell.name / "runs" / day.name / rd.name
                            why = keep_why(cell.name, base / "prospects" / cell.name)
                            rec = {"ts": ts, "cell": cell.name, "date": day.name, "run_id": rd.name,
                                   "trash": label, "root": str(base)}
                            if why:
                                if orig.exists():
                                    print(f"KEPT in trash/{label} ({why}; {orig} exists)", file=out)
                                    continue
                                _append(base, {**rec, "phase": "restore-intent", "why": why})
                                evidence.safe_dir(base, "prospects", cell.name, "runs", day.name)
                                rd.rename(orig)
                                _append(base, {**rec, "phase": "restored"})
                                print(f"RESTORED trash/{label} ({why})", file=out)
                                restored.append(label)
                            else:
                                _append(base, {**rec, "phase": "purge-intent"})
                                shutil.rmtree(rd)
                                _append(base, {**rec, "phase": "purged"})
                                print(f"PURGED trash/{label}", file=out)
                                purged.append(label)
                        except FileNotFoundError:
                            continue   # vanished meanwhile
                        except (RetentionError, OSError, evidence.EvidenceError) as e:
                            print(f"FAILED purge trash/{label}: {e}", file=out)
                            failed.append(label)
                    _rmdir_quiet(day)
                _rmdir_quiet(cell)
        except FileNotFoundError:
            continue   # the bucket vanished meanwhile
        _rmdir_quiet(bucket)
    return purged, restored, failed


def _move(base, c, now, days, stamp):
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


def run(environ=None, dry_run=False, out=sys.stdout):
    """The live entry point: real clock, fixed 90 days. Returns (moved, kept, failed)."""
    return _run(environ, dry_run, DAYS, out)


def _run(environ=None, dry_run=False, days=DAYS, out=sys.stdout, _now=None):
    """`days` and `_now` are for tests and dry runs; a live run is always 90 days from the real clock in main()."""
    if not dry_run and days != DAYS:
        raise RetentionError("--days is allowed only with --dry-run")
    base = evidence.root(environ)
    if not base.is_dir():
        raise RetentionError(f"evidence root {base} does not exist")
    now = _now or datetime.datetime.now(datetime.timezone.utc)
    cands, kept, _ = plan(base, now, days)   # lock-free preflight; a dry run stops here
    moved, failed = [], []
    if dry_run:
        moved = cands
        for c in cands:
            print(f"WOULD MOVE {c['cell']}/{c['date']}/{c['run_id']}", file=out)
    else:
        outdir = base / "outreach"
        lockfile = outdir / LOCKNAME
        if not lockfile.exists():   # no writer has run yet; make the file once so the lock opens without O_CREAT
            os.close(os.open(lockfile, os.O_RDWR | os.O_CREAT, 0o600))
        with evidence.dir_lock(outdir, name=LOCKNAME, create=False):
            cands, kept, keep_why = plan(base, now, days)   # the final eligibility check, under the writer lock
            stamp = now.strftime(_STAMP_FMT)
            for c in cands:
                label = f"{c['cell']}/{c['date']}/{c['run_id']}"
                try:
                    _move(base, c, now, days, stamp)
                    print(f"MOVED {label}", file=out)
                    moved.append(c)
                except (RetentionError, OSError, evidence.EvidenceError) as e:
                    print(f"FAILED {label}: {e}", file=out)
                    failed.append(label)
            purged, restored, pfailed = purge_trash(base, now, keep_why, out)
            failed += pfailed
    for cell, day, rid, why in kept:
        print(f"KEEP {cell}/{day}/{rid} ({why})", file=out)
    print(f"{'dry run: ' if dry_run else ''}{len(moved)} run(s) {'would be ' if dry_run else ''}moved to trash, "
          f"{len(kept)} kept, {len(failed)} failed ({days} days)", file=out)
    return moved, kept, failed


def add_arguments(ap):
    ap.add_argument("--dry-run", action="store_true", help="list what would move; create and change nothing")
    ap.add_argument("--days", type=int, default=None, help=f"dry run only, 1..{MAX_DAYS} (live runs use 90)")
    ap.add_argument("--today", default=None, help="dry run only: YYYY-MM-DD, 00:00 UTC")


def main(args):
    try:
        if (args.days is not None or args.today is not None) and not args.dry_run:
            raise RetentionError("--days and --today are allowed only with --dry-run")
        days = DAYS if args.days is None else args.days
        if not 1 <= days <= MAX_DAYS:
            raise RetentionError(f"--days must be 1..{MAX_DAYS}")
        now = None
        if args.today is not None:
            if not _DATE.fullmatch(args.today):
                raise RetentionError("--today must be YYYY-MM-DD")
            now = datetime.datetime.fromisoformat(args.today).replace(tzinfo=datetime.timezone.utc)
        _, _, failed = _run(dry_run=args.dry_run, days=days, _now=now)
        if failed:
            print(f"partial run: {len(failed)} failed: {', '.join(failed)}", file=sys.stderr)
            return 3
    except (RetentionError, evidence.EvidenceError, ValueError, OverflowError, OSError) as e:
        print(f"refused: {e}", file=sys.stderr)
        return 1
    return 0

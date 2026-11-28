"""Retention (spec 2.7, SS-044): delete prospect run folders 90 days after capture.

Rule: for each prospects/<cell>/runs/<YYYY-MM-DD>/<run_id>/ whose capture date is more than 90 days old, delete the
run folder, unless the cell is KEPT. A cell is kept when the outreach log shows a reply, a call or a payment for it,
or when one of its subjects became a client (clients/<slug> exists for a file in prospects/<cell>/subjects/).
A reply logged without a cell counts for every cell its contact_ref was ever logged under.

Fail closed: an unreadable outreach log, a symlink or a path outside the store stops the run with nothing deleted.
Only run folders go. cell.json, subjects/ and every client folder stay. Each deletion is recorded (cell, date, run id,
file count, bytes; no contents) in <root>/retention/log.jsonl. Stdlib only.
"""
import datetime
import re
import shutil
import sys
from pathlib import Path

from . import evidence

DAYS = 90
KEEP_EVENTS = ("reply", "call", "payment")
_DATE = re.compile(r"\d{4}-\d{2}-\d{2}")


class RetentionError(Exception):
    pass


def _log_rows(base):
    p = base / "outreach" / "log.jsonl"
    try:
        return evidence.read_lines(p)   # a corrupt line raises; never skipped
    except evidence.EvidenceError as e:
        raise RetentionError(f"outreach log unusable, nothing deleted: {e}")


def kept_cells(base, rows):
    """{cell: reason} for every cell that must keep its evidence."""
    contact_cells = {}
    for r in rows:
        if r.get("cell") and r.get("contact_ref"):
            contact_cells.setdefault(r["contact_ref"], set()).add(r["cell"])
    kept = {}
    for r in rows:
        ev = r.get("event")
        if ev not in KEEP_EVENTS:
            continue
        cells = {r["cell"]} if r.get("cell") else contact_cells.get(r.get("contact_ref"), set())
        for c in cells:
            kept.setdefault(c, f"log shows {ev}")
    clients = base / "clients"
    clients_have = {p.name for p in clients.iterdir() if p.is_dir()} if clients.is_dir() else set()
    subjects = base / "prospects"
    if subjects.is_dir():
        for cell in subjects.iterdir():
            sub = cell / "subjects"
            if sub.is_dir() and any(f.stem in clients_have for f in sub.glob("*.json")):
                kept.setdefault(cell.name, "became a client")
    return kept


def _tree_stats(p):
    n = b = 0
    for f in p.rglob("*"):
        if f.is_file() and not f.is_symlink():
            n += 1
            b += f.stat().st_size
    return n, b


def run(environ=None, today=None, days=DAYS, dry_run=False, out=sys.stdout):
    """Returns (deleted, kept_count). With dry_run nothing is changed or logged."""
    base = evidence.root(environ)
    if not base.is_dir():
        raise RetentionError(f"evidence root {base} does not exist")
    today = today or datetime.date.today()
    cutoff = today - datetime.timedelta(days=days)
    rows = _log_rows(base)
    kept = kept_cells(base, rows)
    pdir = base / "prospects"
    deleted, kept_n = [], 0
    if pdir.is_dir():
        if pdir.is_symlink():
            raise RetentionError("prospects folder is a symlink; refused")
        for cell in sorted(pdir.iterdir()):
            runs = cell / "runs"
            if cell.is_symlink() or not cell.is_dir() or not runs.is_dir():
                continue
            if runs.is_symlink():
                raise RetentionError(f"{runs} is a symlink; refused")
            for day in sorted(runs.iterdir()):
                if day.is_symlink() or not day.is_dir() or not _DATE.fullmatch(day.name):
                    continue
                try:
                    captured = datetime.date.fromisoformat(day.name)
                except ValueError:
                    continue
                if captured >= cutoff:
                    continue
                if cell.name in kept:
                    kept_n += 1
                    print(f"KEEP   {cell.name}/{day.name} ({kept[cell.name]})", file=out)
                    continue
                for rd in sorted(day.iterdir()):
                    if rd.is_symlink() or not rd.is_dir():
                        continue
                    real = rd.resolve()
                    if pdir.resolve() not in real.parents:
                        raise RetentionError(f"{rd} resolves outside prospects/; refused")
                    n, b = _tree_stats(rd)
                    print(f"{'WOULD DELETE' if dry_run else 'DELETE'} {cell.name}/{day.name}/{rd.name} "
                          f"({n} files, {b} bytes)", file=out)
                    if not dry_run:
                        shutil.rmtree(rd)
                        evidence.append_line(evidence.safe_dir(base, "retention") / "log.jsonl", {
                            "ts": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                            "cell": cell.name, "date": day.name, "run_id": rd.name, "files": n, "bytes": b,
                            "cutoff": cutoff.isoformat()})
                    deleted.append((cell.name, day.name, rd.name))
                if not dry_run and not any(day.iterdir()):
                    day.rmdir()
    print(f"{'dry run: ' if dry_run else ''}{len(deleted)} run folder(s) "
          f"{'would be ' if dry_run else ''}deleted, {kept_n} dated folder(s) kept (cutoff {cutoff}, {days} days)", file=out)
    return deleted, kept_n


def add_arguments(ap):
    ap.add_argument("--dry-run", action="store_true", help="list what would go; change nothing")
    ap.add_argument("--days", type=int, default=DAYS)
    ap.add_argument("--today", default=None, help="YYYY-MM-DD (tests)")


def main(args):
    try:
        today = datetime.date.fromisoformat(args.today) if args.today else None
        if args.days < 1:
            raise RetentionError("--days must be at least 1")
        run(today=today, days=args.days, dry_run=args.dry_run)
    except (RetentionError, evidence.EvidenceError, ValueError, OSError) as e:
        print(f"refused: {e}", file=sys.stderr)
        return 1
    return 0

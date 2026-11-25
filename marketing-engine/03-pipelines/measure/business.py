"""Business measures from BRIEF section 8: paid pilots, accepted work, cash collected, booked calls.

The engine never writes to zs-business and reads no money system itself. It reads one export file that the
owner (or a read-only job in zs-business) puts at `data/business_export.json`:

    {"as_of": "<iso>", "source": "<where it came from>", "paid_pilots": 0, "accepted_work": 0,
     "cash_collected_usd": 0, "booked_calls": 0,
     "attribution": {"direct": 0, "self_reported": 0, "unattributed": 0}}

A field that is absent or invalid is "unavailable". A file that is absent, not an object or without a dated
`as_of` makes every field "unavailable". A zero is only ever shown when the export says zero. Attribution is held apart from the counts and never merged:
organic social does not prove causation.
"""
from __future__ import annotations

import json
import math
from datetime import datetime, timedelta, timezone
from pathlib import Path

from .definitions import UNAVAILABLE
from .windows import iso, parse_ts

FIELDS = (("paid_pilots", "Paid pilots", "count"), ("accepted_work", "Accepted work", "count"),
          ("cash_collected_usd", "Cash collected", "usd"), ("booked_calls", "Booked calls", "count"))
ATTRIBUTION = ("direct", "self_reported", "unattributed")


def export_path(root: Path) -> Path:
    return Path(root) / "data" / "business_export.json"


MAX_BYTES = 1_000_000
STALE_DAYS = 8


def _count(v) -> bool:
    """A whole, finite, non-negative number that is not a bool."""
    return (not isinstance(v, bool) and isinstance(v, (int, float)) and math.isfinite(v) and v >= 0 and float(v) == int(v))


def _amount(v) -> bool:
    return (not isinstance(v, bool) and isinstance(v, (int, float)) and math.isfinite(v) and v >= 0)


def load(root: Path, now: datetime | None = None) -> dict:
    """Read and validate the export. Anything that is not a clean value reads "unavailable"; nothing here raises.

    The path is fixed (`data/business_export.json` under the engine root); no caller supplies one. A counts field must be
    a whole non-negative number, cash a non-negative finite number; NaN, Infinity, booleans, strings and negatives are
    refused with a reason. A file without a parseable timezone-aware `as_of` cannot be dated, so every value is unavailable.
    A file older than STALE_DAYS is shown with a `stale` flag and a problem line.
    """
    now = now or datetime.now(timezone.utc)
    p = export_path(root)
    base = {"present": False, "as_of": None, "source": None, "stale": False, "path": str(p), "values": {k: None for k, _, _ in FIELDS},
            "attribution": {k: None for k in ATTRIBUTION}, "problems": []}
    if not p.exists():
        base["problems"].append("no export file: zs-business has not published a read-only aggregate yet")
        return base
    try:
        if p.stat().st_size > MAX_BYTES:
            base["problems"].append(f"export file is larger than {MAX_BYTES} bytes: not read")
            return base
        doc = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        base["problems"].append(f"export file unreadable: {e}")
        return base
    if not isinstance(doc, dict):
        base["problems"].append("export file is not a JSON object: every figure is unavailable")
        return base
    base["present"] = True
    src = doc.get("source")
    base["source"] = src if isinstance(src, str) and src.strip() else None
    try:
        as_of = parse_ts(doc["as_of"])
    except (KeyError, TypeError, ValueError, AttributeError):
        base["problems"].append("as_of is missing or not a timezone-aware ISO time: the file cannot be dated, every figure is unavailable")
        return base
    base["as_of"] = iso(as_of)
    if now - as_of > timedelta(days=STALE_DAYS):
        base["stale"] = True
        base["problems"].append(f"export is stale: as of {base['as_of']}, more than {STALE_DAYS} days before this page")
    for k, _, kind in FIELDS:
        v = doc.get(k)
        if v is None:
            continue
        if not (_amount(v) if kind == "usd" else _count(v)):
            base["problems"].append(f"{k}: {v!r} is not a {'non-negative number' if kind == 'usd' else 'whole non-negative count'}, shown as unavailable")
            continue
        base["values"][k] = v
    att = doc.get("attribution")
    if att is not None and not isinstance(att, dict):
        base["problems"].append("attribution is not an object: shown as unavailable")
        att = {}
    for k in ATTRIBUTION:
        v = (att or {}).get(k)
        if v is None:
            continue
        if _count(v):
            base["attribution"][k] = int(v)
        else:
            base["problems"].append(f"attribution.{k}: {v!r} is not a whole non-negative count, shown as unavailable")
    return base


def show(kind: str, v) -> str:
    if v is None:
        return UNAVAILABLE
    return f"${v:,.0f}" if kind == "usd" else f"{int(v):,}"

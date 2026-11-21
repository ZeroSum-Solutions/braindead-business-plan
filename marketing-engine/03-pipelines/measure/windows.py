"""Window arithmetic. Age is counted from the actual publication time, in UTC."""
from __future__ import annotations

from datetime import datetime, timedelta, timezone

from .definitions import TOLERANCE_H, WINDOWS


def parse_ts(s: str) -> datetime:
    d = datetime.fromisoformat(s.replace("Z", "+00:00"))
    if d.tzinfo is None:
        raise ValueError(f"timestamp {s!r} has no timezone: write it with Z or an offset")
    return d.astimezone(timezone.utc)


def valid_ts(s) -> bool:
    """True for a timezone-aware ISO time. A post whose publication time is not one has no windows: callers skip and report it."""
    try:
        parse_ts(s)
        return True
    except (ValueError, TypeError, AttributeError):
        return False


def iso(d: datetime) -> str:
    return d.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def age_hours(posted_at: str, captured_at: str) -> float:
    return (parse_ts(captured_at) - parse_ts(posted_at)).total_seconds() / 3600.0


def classify(age_h: float) -> str | None:
    """The window an age fills: age in [start, start + tolerance]. None for an early or late read."""
    for name, start in WINDOWS.items():
        if start <= age_h <= start + TOLERANCE_H[name]:
            return name
    return None


def why_not(age_h: float) -> str:
    """Plain words for a read that fills no window."""
    if age_h < WINDOWS["24h"]:
        return f"read at {age_h:.1f}h, before the 24h window opens"
    for name, start in WINDOWS.items():
        end = start + TOLERANCE_H[name]
        if age_h < end:
            continue
        nxt = [(n, s) for n, s in WINDOWS.items() if s > start]
        if not nxt or age_h < nxt[0][1]:
            return (f"read at {age_h:.1f}h, after the {name} window closed at {end:.0f}h "
                    f"and before the next one opens")
    return f"read at {age_h:.1f}h, after every window closed"


def window_close(posted_at: str, window: str) -> datetime:
    return parse_ts(posted_at) + timedelta(hours=WINDOWS[window] + TOLERANCE_H[window])


def closed_windows(posted_at: str, now: datetime) -> list[str]:
    """Windows whose read time is over at `now`."""
    return [w for w in WINDOWS if now > window_close(posted_at, w)]

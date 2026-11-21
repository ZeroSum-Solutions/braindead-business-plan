"""Turn one source reading into metric cells: value, numerator, denominator, source field, derived flag.

A cell is a dict. A metric that the source did not give is `None` in `values` and gets a reason in
`unavailable`. Nothing here ever returns zero for "not read".
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field

from .definitions import METRIC_NAMES, METRICS, UNAVAILABLE


class ParseError(ValueError):
    pass


@dataclass
class Reading:
    native_id: str
    platform: str
    captured_at: str            # ISO 8601 UTC with Z
    source: str
    timezone: str
    native_window: str          # what span the source's numbers cover, in its own words
    values: dict = field(default_factory=dict)        # metric -> cell
    unavailable: dict = field(default_factory=dict)   # metric -> reason
    extra: dict = field(default_factory=dict)
    origin: str = ""            # file and record, for error messages and the audit trail
    confirmation: dict | None = None

    def complete(self) -> "Reading":
        """Every metric ends up either in `values` or in `unavailable` with a reason."""
        for m in METRIC_NAMES:
            if self.values.get(m) is None and m not in self.unavailable:
                self.unavailable[m] = "the source did not report it"
        for m in list(self.values):
            if self.values[m] is None:
                self.values.pop(m)
        return self

    def comparable_payload(self) -> dict:
        """What dedupe and conflict checks compare: values and numerators, not the capture time."""
        return {m: {"v": c["value"], "n": c["numerator"], "d": c["denominator"]}
                for m, c in sorted(self.values.items())}


def num(v, what: str, *, lo: float | None = 0.0, hi: float | None = None) -> float:
    if isinstance(v, bool) or v is None:
        raise ParseError(f"{what}: {v!r} is not a number")
    try:
        x = float(v)
    except (TypeError, ValueError):
        raise ParseError(f"{what}: {v!r} is not a number") from None
    if not math.isfinite(x):
        raise ParseError(f"{what}: {v!r} is not finite")
    if lo is not None and x < lo:
        raise ParseError(f"{what}: {x} is below {lo}")
    if hi is not None and x > hi:
        raise ParseError(f"{what}: {x} is above {hi} (write rates as fractions from 0 to 1)")
    return x


def count_cell(v, field_name: str, what: str) -> dict:
    x = num(v, what)
    if x != int(x):
        raise ParseError(f"{what}: {v!r} is not a whole count")
    return {"value": int(x), "numerator": int(x), "denominator": 1, "field": field_name, "derived": False}


def hold_cell(skip_rate, views: int | None, field_name: str = "reels_skip_rate", *, is_hold: bool = False) -> dict | None:
    """3-second hold from a field that measures it: either the hold itself or the 3-second skip rate (hold = 1 - skip).
    Needs the play count for the denominator; without it the hold has no denominator and stays unavailable."""
    if views is None or views <= 0:
        return None
    r = num(skip_rate, field_name, hi=1.0)
    hold = r if is_hold else 1.0 - r
    kept = int(round(views * hold))
    return {"value": round(hold, 6), "numerator": kept, "denominator": int(views), "field": field_name,
            "derived": True,   # the count is views x rate; the source gave the rate only
            "note": "hold = 1 - skip rate; the count is rounded from the rate" if not is_hold
            else "the count is rounded from the rate"}


def mean_watch_cell(avg_s, total_s, views: int | None, field_name: str) -> dict | None:
    if views is None or views <= 0 or avg_s is None:
        return None
    avg = num(avg_s, field_name)
    if total_s is None:
        return {"value": round(avg, 4), "numerator": round(avg * views, 3), "denominator": int(views),
                "field": field_name, "derived": True, "note": "total seconds = average x plays"}
    tot = num(total_s, "total watch time")
    return {"value": round(avg, 4), "numerator": round(tot, 3), "denominator": int(views),
            "field": field_name, "derived": False}


def finish(r: Reading) -> Reading:
    """Reasons for the common gaps, then fill the rest with the generic one."""
    if "views" not in r.values:
        r.unavailable.setdefault("views", "the source did not report it")
    for m in ("three_sec_hold", "avg_watch_s"):
        if m not in r.values and m not in r.unavailable and "views" not in r.values:
            r.unavailable[m] = "needs the play count as its denominator, and the source gave none"
    return r.complete()


def display(metric: str, value) -> str:
    """How a figure reads on a page. None is always the word 'unavailable'."""
    if value is None:
        return UNAVAILABLE
    m = METRICS[metric]
    if m.kind == "ratio":
        return f"{value * 100:.1f}%"
    if m.kind == "mean":
        return f"{value:.1f}s"
    return f"{int(value):,}"

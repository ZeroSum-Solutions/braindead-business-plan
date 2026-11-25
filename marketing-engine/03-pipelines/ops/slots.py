"""Logical slots: pure date maths, no clock reads and no files.

A slot is one scheduled occurrence of a job, named by its local date (daily and weekly jobs) or by its
local date and time (interval jobs). The runner compares the newest slot that is due with the job's
watermark (the last slot it finished). Everything between them is "missed" and is closed, not replayed:
a Mac that slept through three mornings runs the newest brief once.
"""
from __future__ import annotations

from datetime import date, datetime, timedelta

from ops.jobs import Job

LOOKBACK_DAYS = 15          # how far back a slot can still be found (longer than the longest catch-up)


def slot_key(job: Job, when: datetime) -> str:
    return when.strftime("%Y-%m-%dT%H:%M") if job.kind == "interval" else when.strftime("%Y-%m-%d")


def parse_slot(job: Job, key: str) -> datetime:
    """Slot key -> the local naive datetime the slot is due."""
    if job.kind == "interval":
        return datetime.strptime(key, "%Y-%m-%dT%H:%M")
    d = datetime.strptime(key, "%Y-%m-%d")
    return d.replace(hour=job.hour, minute=job.minute)


def slots_between(job: Job, start: datetime, end: datetime) -> list[datetime]:
    """Every slot with start < slot <= end, oldest first (local naive datetimes)."""
    if job.kind == "watch":
        return []
    out: list[datetime] = []
    day = (start - timedelta(days=1)).date()
    last = end.date()
    while day <= last:
        for t in _slots_on(job, day):
            if start < t <= end:
                out.append(t)
        day += timedelta(days=1)
    return sorted(out)


def _slots_on(job: Job, day: date) -> list[datetime]:
    if job.kind == "daily":
        return [datetime(day.year, day.month, day.day, job.hour, job.minute)]
    if job.kind == "weekly":
        if day.weekday() != job.weekday:
            return []
        return [datetime(day.year, day.month, day.day, job.hour, job.minute)]
    if job.kind == "interval":
        return [datetime(day.year, day.month, day.day, h, m) for h, m in interval_times(job)]
    return []


def interval_times(job: Job) -> list[tuple[int, int]]:
    """(hour, minute) of every slot of an interval job in one day: the single definition the plist reads too."""
    first, last = job.hours
    out, minutes = [], first * 60
    while minutes <= last * 60:
        out.append((minutes // 60, minutes % 60))
        minutes += job.every_min
    return out


def due_slots(job: Job, now: datetime, since: datetime | None = None) -> list[datetime]:
    """Slots due by `now`, oldest first, looking back to `since` (default LOOKBACK_DAYS)."""
    start = since if since is not None else now - timedelta(days=LOOKBACK_DAYS)
    return slots_between(job, start, now)


def next_slot(job: Job, now: datetime) -> datetime | None:
    for add in range(0, 15):
        day = (now + timedelta(days=add)).date()
        for t in _slots_on(job, day):
            if t > now:
                return t
    return None


def plan_catch_up(job: Job, now: datetime, watermark: str | None) -> dict:
    """What a trigger at `now` should do, given the last finished slot.

    Returns {"action": "idle" | "done" | "run" | "expired", "slot": key | None, "missed": [keys]}.
      idle     no slot has fallen due in the look-back window
      done     the newest due slot is at or before the watermark (nothing to repeat)
      run      the newest due slot is newer than the watermark and within the catch-up window
      expired  the newest due slot is newer than the watermark but older than the window: close it unrun
    `missed` lists the due slots after the watermark that are older than the one chosen."""
    wm = parse_slot(job, watermark) if watermark else None
    due = due_slots(job, now, since=wm)
    if not due:
        newest_any = due_slots(job, now)
        return {"action": "done" if newest_any else "idle", "slot": None, "missed": []}
    newest = due[-1]
    missed = [slot_key(job, t) for t in due[:-1]]
    age_h = (now - newest).total_seconds() / 3600
    key = slot_key(job, newest)
    if age_h > job.catch_up_h:
        return {"action": "expired", "slot": key, "missed": missed, "age_h": round(age_h, 2)}
    return {"action": "run", "slot": key, "missed": missed, "age_h": round(age_h, 2)}

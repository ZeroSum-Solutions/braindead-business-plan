"""The nine scheduled jobs (SPEC 3.6). One table: the plists, the runner and the tests all read it.

A job has a schedule (when its logical slots fall), a catch-up window (how late a missed slot may still
run) and ordered steps. A step is one `engine <pipeline> <args>` command. A step whose pipeline folder has
no cli.py yet is `not_built`: the job records it and goes on, so a schedule can be installed before every
pipeline exists. `{slot}` in an argument is replaced by the slot key.

`models`: True when a real run of the step may call a model. A quiet scan never reaches such a step.
"""
from __future__ import annotations

from dataclasses import dataclass, field

LABEL_PREFIX = "com.zs.zab.engine."


@dataclass(frozen=True)
class Step:
    pipeline: str                 # folder under 03-pipelines/
    args: tuple[str, ...]         # arguments after the pipeline name
    models: bool = False          # may call a model on a real run
    needs_work: bool = False      # skipped on a quiet scan (only reached when the quiet check finds work)
    timeout_s: int = 3600

    @property
    def argv(self) -> list[str]:
        return [self.pipeline, *self.args]

    @property
    def per_day(self) -> bool:
        """`{day}` in an argument: the runner runs the step once for each new footage day that has no cut version."""
        return any("{day}" in a for a in self.args)


@dataclass(frozen=True)
class Job:
    name: str
    kind: str                     # daily | weekly | interval | watch
    summary: str
    steps: tuple[Step, ...]
    hour: int = 0
    minute: int = 0
    weekday: int | None = None    # Python weekday: Monday = 0 ... Sunday = 6 (weekly only)
    hours: tuple[int, int] = (0, 23)   # interval jobs: first and last hour of the day
    every_min: int = 0            # interval jobs
    catch_up_h: float = 24.0      # a missed slot older than this is closed as expired, not run
    quiet: str | None = None      # name of the quiet check in runner.QUIET_CHECKS
    watch_path: str | None = None # watch jobs: folder relative to the engine root
    settle_s: int = 60            # watch jobs: a file must be this old before it counts
    timeout_s: int = 3600
    extra: dict = field(default_factory=dict)

    @property
    def label(self) -> str:
        return LABEL_PREFIX + self.name

    def schedule_text(self) -> str:
        days = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
        if self.kind == "daily":
            return f"daily {self.hour:02d}:{self.minute:02d}"
        if self.kind == "weekly":
            return f"{days[self.weekday]} {self.hour:02d}:{self.minute:02d}"
        if self.kind == "interval":
            return f"every {self.every_min} min, {self.hours[0]:02d}:00-{self.hours[1]:02d}:00"
        return f"on a file drop in {self.watch_path}"


JOBS: tuple[Job, ...] = (
    Job("brief", "daily", "P3 for today and the daily brief card", hour=6, minute=30, catch_up_h=14,
        quiet="calendar_day",
        steps=(Step("plan", ("brief", "--date", "{slot}", "--post-card"), models=True, needs_work=True),), timeout_s=1800),
    Job("cut", "watch", "P4 on a file drop in assets/raw/", watch_path="assets/raw", settle_s=60, quiet="new_files",
        catch_up_h=24, steps=(Step("cut", ("run", "--day", "{day}"), models=True, needs_work=True, timeout_s=3600),),
        timeout_s=3600),
    Job("inbox", "interval", "route drops and read approvals", hours=(7, 22), every_min=30, catch_up_h=2,
        quiet="inbox_unchanged",
        steps=(Step("gate", ("ingest",)),                       # reads Slack replies; never a model call
               Step("intel", ("inbox",), models=True, needs_work=True, timeout_s=900)), timeout_s=1200),
    Job("measure", "daily", "P10 metric snapshots", hour=21, minute=0, catch_up_h=24,
        steps=(Step("measure", ("run", "--due"), timeout_s=1800),), timeout_s=1800),
    Job("intel", "weekly", "P1 intel scan", weekday=6, hour=18, minute=0, catch_up_h=36,
        steps=(Step("intel", ("run",), models=True, timeout_s=7200),), timeout_s=7200),
    Job("week", "weekly", "P11 learn, then P2 and a week of scripts", weekday=0, hour=7, minute=0, catch_up_h=48,
        steps=(Step("learn", ("build",), models=True, timeout_s=3600),
               Step("plan", ("week", "--from", "{slot}"), models=True, timeout_s=3600),
               Step("script", ("week", "--from", "{slot}"), models=True, timeout_s=7200)), timeout_s=14400),
    Job("aeo", "weekly", "P7 AEO check (Google AI Mode through the zs_aeo queue)", weekday=2, hour=7, minute=0, catch_up_h=48,
        steps=(Step("aeo", ("track", "--record", "--google-queue"), models=True, timeout_s=3600),   # last week's sealed run
               Step("aeo", ("own-site-enqueue",), timeout_s=300)),                               # this week's job; gate file
        timeout_s=3600),
    Job("digest", "weekly", "P9 Friday digest", weekday=4, hour=15, minute=0, catch_up_h=48,
        steps=(Step("digest", ("build", "--post"), models=True, timeout_s=3600),), timeout_s=3600),
    Job("verify", "daily", "engine verify --all; a score drop posts to #agent-alerts", hour=23, minute=0,
        catch_up_h=24, steps=(Step("verify", ("--all",), models=True, timeout_s=7200),), timeout_s=7200),
)

# Who drives each job now (audit 2026-11-19, action 6). "mausbot" = a MausBot routine in
# 09-mausbot/routines/spec.json runs `bin/engine ops run <job>`; the launchd timer stays as the
# fallback. Both share this job's lock and watermark, so a slot never runs twice. "engine" = the
# timer alone still owns it. Remove a superseded timer only after a clean week of routine runs.
OWNERSHIP = {
    "intel": "mausbot: ZAB · Sunday intel refresh (Intel Scout); timer kept as fallback",
    "week": "mausbot: ZAB · Monday review and plan (Marketing Chief, 06:00); timer kept as fallback",
    "brief": "mausbot: ZAB · Daily brief (Marketing Chief); timer kept as fallback",
    "aeo": "mausbot: ZAB · AEO check (Writer); timer kept as fallback",
    "digest": "mausbot: ZAB · Weekly digest (Marketing Chief); timer kept as fallback",
    "measure": "mausbot: metric due-check every 30 min (plain code) starts ZAB · Metric capture (Analyst); "
               "21:00 timer kept as fallback",
    "inbox": "engine",
    "cut": "engine",
    "verify": "engine",
}

BY_NAME = {j.name: j for j in JOBS}
NAMES = tuple(j.name for j in JOBS)


def get(name: str) -> Job:
    try:
        return BY_NAME[name]
    except KeyError:
        raise SystemExit(f"unknown job {name!r}; jobs: {', '.join(NAMES)}") from None

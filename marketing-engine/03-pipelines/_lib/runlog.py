"""Run log (data/runs.jsonl) and the host audit for HG4.

Every job writes a `start` row and an `end` row; every model call writes a `model_call` row with the
hosts it contacted and an `env_report` of booleans (never values). `host_audit()` reads those rows and
reports any call to a denied host, any host that is not on the allow-list, any call with no host
record and any child environment that held a billed key.
"""
from __future__ import annotations

import time
import uuid
from contextlib import contextmanager
from dataclasses import dataclass, field
from typing import Iterator

from . import envsafe
from .data import Store, default_store, utc_now
from .manifest import new_run_id
from .secrets_scan import redact


def _safe_err(error: str | None) -> str | None:
    return redact(error)[:500] if error else None


@dataclass
class RunHandle:
    run_id: str
    pipeline: str
    step: str
    store: Store
    rehearsal: bool = False
    slot_date: str | None = None
    started_mono: float = field(default_factory=time.monotonic)
    started_at: str = field(default_factory=utc_now)
    ended: bool = False

    def _row(self, event: str, status: str, **kw) -> dict:
        row = {"run_id": self.run_id, "pipeline": self.pipeline, "step": self.step,
               "event": event, "status": status, "started_at": self.started_at}
        if self.slot_date:
            row["slot_date"] = self.slot_date
        row.update({k: v for k, v in kw.items() if v is not None})
        return row

    def start(self) -> "RunHandle":
        self.store.append("runs", self._row("start", "started"), rehearsal=self.rehearsal,
                          idempotency_key=f"{self.run_id}:{self.step}:start")
        return self

    def model_call(self, *, models: list[str], hosts: list[str], env_report: dict, status: str = "ok",
                   exit_code: int | None = None, duration_s: float | None = None,
                   error: str | None = None, data: dict | None = None, seq: str | None = None) -> dict:
        row = self._row("model_call", status, models=models, hosts=hosts, env_report=env_report,
                        exit_code=exit_code, duration_s=duration_s, error=_safe_err(error))
        if data:
            row["data"] = data
        # a letter first, then hex: never a long all-digit run, which the card scanner reads as a card number
        key = f"{self.run_id}:{self.step}:call:{seq or 'c' + uuid.uuid4().hex[:20]}"
        return self.store.append("runs", row, rehearsal=self.rehearsal, idempotency_key=key).row

    def end(self, status: str = "ok", *, error: str | None = None, exit_code: int | None = None,
            log_path: str | None = None) -> dict:
        self.ended = True
        dur = round(time.monotonic() - self.started_mono, 3)
        row = self._row("end", status, finished_at=utc_now(), duration_s=dur, exit_code=exit_code,
                        log_path=log_path, error=_safe_err(error))
        return self.store.append("runs", row, rehearsal=self.rehearsal,
                                 idempotency_key=f"{self.run_id}:{self.step}:end").row


def begin(pipeline: str, step: str, *, run_id: str | None = None, store: Store | None = None,
          rehearsal: bool = False, slot_date: str | None = None) -> RunHandle:
    h = RunHandle(run_id or new_run_id(pipeline), pipeline, step, store or default_store(), rehearsal, slot_date)
    return h.start()


@contextmanager
def run(pipeline: str, step: str, **kw) -> Iterator[RunHandle]:
    """Record start and end. An exception becomes a failed end row and is re-raised."""
    h = begin(pipeline, step, **kw)
    try:
        yield h
    except BaseException as exc:
        if not h.ended:
            h.end("failed", error=f"{type(exc).__name__}: {exc}")
        raise
    else:
        if not h.ended:
            h.end("ok")


# ---- HG4 host audit --------------------------------------------------------------------------
def _before(created, day: str) -> bool:
    """True only for a valid ISO timestamp earlier than `day` (YYYY-MM-DD, UTC). Missing or malformed is False."""
    from datetime import datetime, timezone
    try:
        t = datetime.fromisoformat(str(created).replace("Z", "+00:00"))
    except ValueError:
        return False
    if t.tzinfo is None:
        return False
    return t < datetime.fromisoformat(day).replace(tzinfo=timezone.utc)


def host_audit(store: Store | None = None) -> dict:
    """Audit every model_call row (live and rehearsal). `ok` is true only when nothing is wrong."""
    from . import models
    store = store or default_store()
    calls = 0
    host_counts: dict[str, int] = {}
    violations: list[dict] = []
    for row in store.read("runs", rehearsal=None):
        if row.get("event") != "model_call":
            continue
        calls += 1
        hosts = row.get("hosts") or []
        if not hosts:
            violations.append({"id": row["id"], "problem": "model call has no host record"})
        for h in hosts:
            host_counts[h] = host_counts.get(h, 0) + 1
            why = models.host_problem(h)
            retired = envsafe.retired_since(h)
            if why and retired and _before(row.get("created_at"), retired):
                why = None  # allowed when the call was made; retired since
            if why:
                violations.append({"id": row["id"], "host": h, "problem": why})
        env = row.get("env_report") or {}
        if not env:
            violations.append({"id": row["id"], "problem": "model call has no env_report"})
        elif env.get("billed_keys_present") is not False:
            violations.append({"id": row["id"], "problem": "child environment held a billed key (or the report is unclear)"})
        for m in row.get("models") or []:
            if models.banned(m):
                violations.append({"id": row["id"], "model": m, "problem": "banned model id"})
    return {"model_calls": calls, "hosts": host_counts, "violations": violations, "ok": not violations,
            "allow_list": sorted(models.HOST_ALLOW), "deny_list": sorted(models.HOST_DENY)}

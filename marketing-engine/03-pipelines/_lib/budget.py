"""Spend ledger and caps (SPEC 6, rule: a person approves every new spend).

`02-stack/budget.json` holds the caps. `check()` answers whether a spend may go ahead; `record()`
writes the `spend` row only when `check()` allows it. A new recurring cost is always refused here:
it needs a person's approval and a changed budget file, which only a person edits.

Units: `usd` for metered dollars, `credits` for Higgsfield credits.
"""
from __future__ import annotations

import json
import time
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path

from . import paths
from .data import Store, default_store


class SpendRefused(RuntimeError):
    pass


def budget_path(root: Path | None = None) -> Path:
    return (root or paths.engine_root()) / "02-stack" / "budget.json"


def load(root: Path | None = None) -> dict:
    return json.loads(budget_path(root).read_text(encoding="utf-8"))


@dataclass
class Decision:
    allowed: bool
    reasons: list[str]
    month_usd: float
    week_credits: float
    package_credits: float

    def as_dict(self) -> dict:
        return {"allowed": self.allowed, "reasons": self.reasons, "month_usd": self.month_usd,
                "week_credits": self.week_credits, "package_credits": self.package_credits}


def _ts(s: str) -> datetime:
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def totals(store: Store | None = None, now: datetime | None = None) -> dict:
    """Spend so far: dollars this calendar month (UTC) and credits in the last 7 days and in total.
    Rehearsal rows count too: a rehearsal render still spends real money, so no spend row hides in the
    rehearsal store."""
    store = store or default_store()
    now = now or datetime.now(timezone.utc)
    month_start = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    week_start = now - timedelta(days=7)
    usd = credits_week = credits_total = 0.0
    for r in store.current("spend", rehearsal=None):
        at = _ts(r["created_at"])
        if r["unit"] == "usd" and at >= month_start:
            usd += r["amount"]
        if r["unit"] == "credits":
            credits_total += r["amount"]
            if at >= week_start:
                credits_week += r["amount"]
    return {"month_usd": round(usd, 4), "week_credits": round(credits_week, 4),
            "total_credits": round(credits_total, 4)}


def package_credits(package: str, store: Store | None = None) -> float:
    """Credits already recorded against a work package, derived from the ledger (never caller-supplied)."""
    store = store or default_store()
    return round(sum(r["amount"] for r in store.current("spend", rehearsal=None)
                     if r["unit"] == "credits" and r.get("package") == package), 4)


def check(vendor: str, unit: str, amount: float, *, approved_ref: str | None = None,
          package: str | None = None, store: Store | None = None, root: Path | None = None,
          now: datetime | None = None) -> Decision:
    """Would this spend pass? Credits need a `package` id; usage is read from the ledger. Call it inside
    `store.writer_lock()` (as `record` does) when the answer must still hold at write time."""
    store = store or default_store()
    b = load(root or store.root)
    t = totals(store, now)
    reasons: list[str] = []
    if not isinstance(amount, (int, float)) or isinstance(amount, bool) or amount != amount or amount < 0:
        reasons.append("amount must be a number that is not negative")
        amount = 0.0
    vendors = b.get("vendors", {})
    v = vendors.get(vendor)
    if v is None:
        reasons.append(f"vendor {vendor!r} is not in 02-stack/budget.json: a new vendor is new spend and needs a person's approval")
    else:
        if unit not in v.get("units", []):
            reasons.append(f"vendor {vendor!r} is not budgeted in {unit}")
        if v.get("recurring") and not approved_ref:
            reasons.append(f"{vendor} is recurring spend; approved_ref is required")
    used = 0.0
    if unit == "usd":
        cap = b["caps"]["monthly_metered_usd"]
        if t["month_usd"] + amount > cap:
            reasons.append(f"monthly metered cap ${cap} would be passed ({t['month_usd']} + {amount})")
    elif unit == "credits":
        # BRIEF section 6 removed the Higgsfield credit cap (ZAB-20, 2026-11-17). A cap is enforced only when a
        # person writes one back into budget.json. `higgsfield_needs_owner_request` holds every credit spend
        # until Devin asks for that job (a SPEND approval), which `approved_ref` carries.
        wcap = b["caps"].get("higgsfield_weekly_credits")
        if wcap is not None and t["week_credits"] + amount > wcap:
            reasons.append(f"Higgsfield weekly cap {wcap} credits would be passed ({t['week_credits']} + {amount})")
        pcap = b["caps"].get("higgsfield_package_credits", wcap)
        if not package:
            reasons.append("credit spend needs a `package` id (for example P01) so the job is traced to its work package")
        else:
            used = package_credits(package, store)
            if pcap is not None and used + amount > pcap:
                reasons.append(f"package {package} cap {pcap} credits would be passed ({used} + {amount})")
        if b["caps"].get("higgsfield_needs_owner_request") and not approved_ref:
            reasons.append("Higgsfield runs only when Devin asks: this job needs Devin's SPEND approval (approved_ref)")
    else:
        reasons.append(f"unknown unit {unit!r}")
    if amount > b["caps"].get("single_spend_needs_approval_above_usd", 0) and unit == "usd" and not approved_ref:
        reasons.append("this spend is above the no-approval limit; approved_ref is required")
    return Decision(not reasons, reasons, t["month_usd"], t["week_credits"], used)


def record(vendor: str, unit: str, amount: float, *, purpose: str, job_id: str | None = None,
           model: str | None = None, ticket: str | None = None, run_id: str | None = None,
           approved_ref: str | None = None, cost_probe: str | None = None,
           package: str | None = None, rehearsal: bool = False, store: Store | None = None,
           idempotency_key: str | None = None) -> dict:
    """Write a spend row, or raise SpendRefused. Higgsfield rows must name the cost probe that preceded
    them. The idempotency lookup, the cap check and the append run under one writer lock, so a retry
    returns the first row (even at the cap) and two concurrent callers cannot both spend the same
    headroom."""
    store = store or default_store()
    if vendor == "higgsfield" and not cost_probe:
        raise SpendRefused("higgsfield spend needs `cost_probe` (the `higgsfield generate cost` output) first")
    key = idempotency_key or (f"{vendor}:{job_id}" if job_id else None)
    row = {"vendor": vendor, "unit": unit, "amount": amount, "purpose": purpose, "job_id": job_id,
           "model": model, "ticket": ticket, "run_id": run_id, "approved_ref": approved_ref,
           "cost_probe": cost_probe, "package": package}
    row = {k: v for k, v in row.items() if v is not None}
    with store.writer_lock():
        if key is not None:
            hit = store.find_idem("spend", key, rehearsal=rehearsal)
            if hit is not None:
                return hit
        d = check(vendor, unit, amount, approved_ref=approved_ref, package=package, store=store)
        if not d.allowed:
            raise SpendRefused("; ".join(d.reasons))
        row["amount"] = float(amount)
        return store.append("spend", row, rehearsal=rehearsal, idempotency_key=key).row


def summary(store: Store | None = None, root: Path | None = None) -> dict:
    b = load(root)
    t = totals(store)
    return {"caps": b["caps"], "used": t,
            "headroom": {"month_usd": round(b["caps"]["monthly_metered_usd"] - t["month_usd"], 4),
                         "week_credits": (None if b["caps"].get("higgsfield_weekly_credits") is None
                                          else round(b["caps"]["higgsfield_weekly_credits"] - t["week_credits"], 4))},
            "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}

"""B4: approvals expire, are consumed once, can be revoked and name one destination; concurrent handoffs give one receipt.

Besides the b4 tests, the check drives the gate itself in a temporary engine root: the life of a recorded approval is the
policy TTL (72 hours), it authorizes at 71 hours and is refused once expired; the second use, a revoked approval and a wrong
destination are refused; eight processes racing one approval get exactly one receipt, one sink write and one consumed row.
"""
import importlib.util
import json
import subprocess
import sys
from datetime import datetime

from verify import checklib


# Lifecycle tests this row needs by name; pytest_part requires each to have run and passed.
B4_REQUIRED = ("test_an_expired_approval_writes_nothing", "test_valid_at_71_hours_and_refused_at_73",
               "test_ttl_never_passes_168_hours_whatever_people_json_says", "test_second_use_of_one_approval_is_refused",
               "test_revoked_before_use_is_refused", "test_wrong_destination_through_the_action_writes_nothing",
               "test_concurrent_sends_give_exactly_one_receipt", "test_eight_concurrent_handoffs_give_exactly_one_receipt")

CALLERS = 8


def _gate_case(ctx):
    spec = importlib.util.spec_from_file_location("b4_gatelib", ctx.root / "08-audit" / "gate-tests" / "gatelib.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    t = mod.GateCase("setUp")
    t.setUp()
    return mod, t


def _when(s):
    return datetime.fromisoformat(str(s).replace("Z", "+00:00"))


def _probe(ctx, name, fn):
    try:
        g, t = _gate_case(ctx)
    except Exception as exc:                          # noqa: BLE001
        return (name, False, f"fixture failed: {exc}")
    try:
        ok, det = fn(g, t)
    except Exception as exc:                          # noqa: BLE001  a probe that crashes proves nothing
        ok, det = False, f"probe raised {type(exc).__name__}: {exc}"
    finally:
        t.doCleanups()
    return (name, ok, det)


def _expiry(g, t):
    from gate import ledger
    req = t.request(window={"not_before": g.iso(t.t0 - g.timedelta(hours=1)), "not_after": g.iso(t.t0 + g.timedelta(days=10))})
    env, _card, _sh = t.approved(req)
    row = next(r for r in ledger.approval_rows(t.store, True) if r.get("decision") == "approve")
    life = (_when(row["expires_at"]) - _when(row["approved_at"])).total_seconds() / 3600
    start = _when(row["approved_at"])
    at71 = t.authorize(env, now=start + g.timedelta(hours=71))
    late = t.authorize(env, now=_when(row["expires_at"]) + g.timedelta(minutes=1))
    late_why = " ".join(late.reasons)
    ok = abs(life - 72) < 1e-6 and at71.allowed and not late.allowed and "expired" in late_why
    return ok, f"recorded life {life:g} h; at 71 h allowed {at71.allowed}; after expiry allowed {late.allowed} ({late_why[:90]})"


def _consumed(g, t):
    env, _card, _sh = t.approved()
    first = t.authorize(env, consume=True)
    second = t.authorize(env, consume=True)
    why = " ".join(second.reasons)
    return (first.allowed and not second.allowed and "consumed" in why,
            f"first use allowed {first.allowed}; second allowed {second.allowed} ({why[:90]})")


def _revoked(g, t):
    env, card, sh = t.approved()
    before = t.authorize(env).allowed
    r = t.decide(card, t.reply(card, f"revoke {sh}", at=t.t0 - g.timedelta(minutes=5)))
    after = t.authorize(env)
    why = " ".join(after.reasons)
    return (before and r.get("status") == "recorded" and not after.allowed and "revoked" in why,
            f"allowed before {before}; revoke {r.get('status')}; allowed after {after.allowed} ({why[:90]})")


def _destination(g, t):
    env, _card, _sh = t.approved()
    right = t.authorize(env).allowed
    wrong = t.authorize(env, destination="instagram:@someone-else")
    return (right and not wrong.allowed,
            f"own destination allowed {right}; other destination allowed {wrong.allowed} ({' '.join(wrong.reasons)[:90]})")


def _race(ctx):
    def fn(g, t):
        from gate import ledger
        t.approved()
        rf = t.root / "request.json"
        rf.write_text(json.dumps(t.request()))
        go = t.root / "go"
        worker = ctx.root / "08-audit" / "gate-tests" / "b4" / "_worker.py"
        env = {**ctx._env(), "ZS_ENGINE_ROOT": str(t.root)}
        procs = [subprocess.Popen([sys.executable, str(worker), str(t.root), str(rf), str(go), "handoff"], env=env,
                                  stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, stdin=subprocess.DEVNULL)
                 for _ in range(CALLERS)]
        go.write_text("go")
        out, errs = [], []
        for p in procs:
            try:
                so, se = p.communicate(timeout=90)
            except subprocess.TimeoutExpired:
                p.kill()
                so, se = p.communicate()
                errs.append("timed out")
                continue
            if p.returncode != 0 or not so.strip():
                errs.append(f"rc {p.returncode}: {se.strip()[-160:]}")
                continue
            out.append(json.loads(so.strip().splitlines()[-1]))
        receipts = sum(bool(r.get("receipt")) for r in out)
        allowed = sum(bool(r.get("allowed")) for r in out)
        writes = t.writes("handoff")
        consumed = len(ledger.audit_rows(t.store, True, "approval.consumed"))
        ok = not errs and len(out) == CALLERS and receipts == 1 and allowed == 1 and writes == 1 and consumed == 1
        return ok, (f"{len(out)}/{CALLERS} callers answered; allowed {allowed}, receipts {receipts}, sink writes {writes}, "
                    f"consumed rows {consumed}" + (f"; errors: {errs[:2]}" if errs else ""))
    return _probe(ctx, f"{CALLERS} processes racing one approval get exactly one receipt, one write and one consumed row", fn)


def run(ctx):
    from gate import identity
    parts = [checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b4 (expired, consumed, revoked, wrong destination, concurrent)",
                                  "08-audit/gate-tests/b4", min_tests=10, require=B4_REQUIRED)]
    ctx.sha("05-brand/people.json")
    ctx.sha("03-pipelines/gate/identity.py")
    try:
        people, perr = identity.load(ctx.root), ""
    except identity.PeopleError as exc:
        people, perr = None, str(exc)
    pol = (people or {}).get("policy")
    ttl = pol.get("approval_ttl_hours") if isinstance(pol, dict) else None
    default = identity.ttl_hours({"policy": {}})
    live = identity.ttl_hours(people) if people is not None else None
    parts.append(("the approval life is 72 hours: people.json policy, the gate's default and the life the gate applies",
                  ttl == 72 and default == 72 and live == 72,
                  perr or f"people.json policy.approval_ttl_hours {ttl}; gate default {default}; applied {live}"))
    parts.append(_probe(ctx, "a recorded approval lives 72 hours: it authorizes at 71 hours and is refused once expired", _expiry))
    parts.append(_probe(ctx, "one approval is used once: the second use is refused as consumed", _consumed))
    parts.append(_probe(ctx, "a revoked approval is refused", _revoked))
    parts.append(_probe(ctx, "an approval authorizes only its own destination", _destination))
    parts.append(_race(ctx))
    return ctx.all_of(parts)

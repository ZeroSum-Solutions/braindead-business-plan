"""engine email proof: the send path against an inert sink, in a throwaway engine root.

The approval in these scenarios is a Slack-shaped message written to the REHEARSAL ledger with test Slack IDs, then
checked by the same gate code a live send uses. The live ledger, real Slack and real mail are never touched: the
sink is a folder. A live approval needs a person's real Slack reply (HUMAN).

Scenarios (each reports the sink count: 0 for every refusal, 1 after one valid approval):
  S1  no approval                       S5  cold blocked_until not cleared      S8  cold preflight fails
  S2  changed address (two ways)        S6  cold step 2 before step 1           S9  dry run is the default
  S3  suppressed recipient              S7  cold sequence sends in order
  S4  one valid approval sends once; the same approval cannot send twice
"""
from __future__ import annotations

import json
import shutil
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

from _lib.data import Store

from . import eml, sendflow, suppress

CHANNEL = "C0CGC45FS2E"
DEVIN, ALEX, MEAGAN = "U0BUD0MBFBN", "U_ALEX_TEST", "U_MEAGAN_TEST"


def make_root(real_root: Path, tmp: Path) -> tuple[Path, Store, dict]:
    """A throwaway engine root: budget, people with test Slack IDs, brand files and the email templates."""
    root = tmp / "root"
    for rel in ("02-stack/budget.json", "05-brand/brand.json", "05-brand/claims.md", "05-brand/voice.md",
                "06-templates/email/footers.json", "06-templates/email/blockers.json", "06-templates/email/fixture-directory.json",
                "06-templates/email/segments.json"):
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(real_root / rel, root / rel)
    people = json.loads((real_root / "05-brand" / "people.json").read_text(encoding="utf-8"))
    for p in people["people"]:
        if p["id"] == "alex":
            p["slack_user_id"] = ALEX
        if p["id"] == "meagan":
            p["slack_user_id"] = MEAGAN
    (root / "05-brand" / "people.json").write_text(json.dumps(people, indent=2), encoding="utf-8")
    store = Store(root)
    store.ensure_files()
    return root, store, people


def approve(store: Store, people: dict, request: dict, eml_file: Path, *, now: datetime, n: int = 1, user: str = DEVIN) -> str:
    """Register the exact envelope, bind a card and record one `approve <12 hex>` reply. Returns the short digest."""
    from gate import envelope as E, ledger
    req = {**request, "files": [{"role": "eml", "path": str(eml_file)}]}
    env = E.build(req, action="send")
    d = E.digest(env)
    ledger.register(store, env, rehearsal=True)
    card_ts = f"{(now - timedelta(minutes=30)).timestamp():.0f}.{n:06d}"
    ledger.record_card(store, d, carrier="slack_thread", channel=CHANNEL, ts=card_ts, rehearsal=True)
    msg = {"type": "message", "user": user, "text": f"approve {E.short(d)}",
           "ts": f"{(now - timedelta(minutes=10)).timestamp():.0f}.{n + 7:06d}", "thread_ts": card_ts}
    r = ledger.record_decision(store, people, carrier="slack_thread", message=msg, channel=CHANNEL, thread_ts=card_ts,
                               rehearsal=True, now=now)
    if r["status"] != "recorded":
        raise RuntimeError(f"approval was not recorded: {r}")
    return E.short(d)


def sink_count(store: Store) -> int:
    from gate import sinks
    return sinks.count(store, "send", rehearsal=True)


def _summ(res: dict) -> dict:
    g = res.get("gate") or {}
    return {"allowed": res.get("allowed"), "executed": res.get("executed"),
            "refusal_codes": [r["code"] for r in res.get("refusals", [])],
            "refusals": [r["why"] for r in res.get("refusals", [])],
            "gate_allowed": g.get("allowed"), "gate_reasons": g.get("reasons")}


def run_all(real_root: Path, out_dir: Path, *, now: datetime | None = None) -> dict:
    now = now or datetime.now(timezone.utc)
    srcs = out_dir / "src"
    footers = eml.load_footers(real_root)
    results: list[dict] = []

    def stub_pass(dom: str) -> dict:
        return {"overall": "pass", "checks": [], "domain": dom}

    def stub_fail(dom: str) -> dict:
        return {"overall": "fail", "domain": dom, "checks": [{"check": "SPF", "status": "fail", "detail": "no SPF record"}]}

    with tempfile.TemporaryDirectory(prefix="email-proof-") as t:
        tmp = Path(t)
        root, store, people = make_root(real_root, tmp)
        work = tmp / "work"
        work.mkdir()

        def draft(name: str, **over) -> Path:
            s = json.loads((srcs / f"{name}.json").read_text(encoding="utf-8"))
            s.update(over)
            p = work / f"{s['id']}.eml"
            p.write_bytes(eml.build(s, footers))
            return p

        def go(req: dict, *, execute: bool, preflight_fn=None, dirs: dict | None = None) -> dict:
            return sendflow.run(store, root, req, base=work, execute=execute, rehearsal=True, people=people, now=now,
                                preflight_fn=preflight_fn, env=dirs)

        def rec(sid: str, title: str, expect: str, res: dict, ok: bool, **extra) -> None:
            results.append({"id": sid, "title": title, "expect": expect, "observed": _summ(res),
                            "sink_writes_total": sink_count(store), "pass": bool(ok), **extra})

        def codes(res: dict) -> list[str]:
            return [x["code"] for x in res.get("refusals", [])]

        # S1 no approval
        p = draft("warm")
        req = sendflow.pack(root, p, now=now)
        r = go(req, execute=True)
        rec("S1", "no approval", "refused, sink 0", r, not r["allowed"] and not r["executed"] and sink_count(store) == 0)

        # S2 changed address, after a valid approval exists
        short = approve(store, people, req, p, now=now, n=1)
        alt = tmp / "private-directory.json"
        alt.write_text(json.dumps({"refs": {"ref:fixture-warm-1": "someone.else@recipient.invalid"}}), encoding="utf-8")
        r = go(req, execute=True, dirs={"ZS_EMAIL_DIRECTORY": str(alt)})
        rec("S2a", "the address on record changed after the approval", "refused (address_changed), sink 0", r,
            "address_changed" in codes(r) and not r["executed"] and sink_count(store) == 0, approval=short)
        edited = work / "edited.eml"
        edited.write_bytes(p.read_bytes().replace(b"To: sam.rivera@recipient.invalid", b"To: other.person@recipient.invalid"))
        r = go({**req, "files": [{"role": "eml", "path": "edited.eml"}]}, execute=True)
        rec("S2b", "the To header was edited after the approval", "refused (address_changed and bytes), sink 0", r,
            {"address_changed", "bytes"} <= set(codes(r)) and not r["executed"] and sink_count(store) == 0, approval=short)

        r = go({**req, "recipients": ["ref:fixture-warm-2"], "destination": "mail:ref:fixture-warm-2"}, execute=True)
        rec("S2c", "the request's recipient was swapped after the approval", "refused (the approval covers the old recipient), sink 0", r,
            not r["executed"] and not r["allowed"] and sink_count(store) == 0, approval=short)

        # S3 suppressed recipient with a valid approval
        sp = draft("warm", id="warm-suppressed-1", recipient_ref="ref:fixture-suppressed", to="opted.out@recipient.invalid")
        sreq = sendflow.pack(root, sp, now=now)
        approve(store, people, sreq, sp, now=now, n=2)
        added = suppress.add(store, root, "ref:fixture-suppressed", "replied no to an earlier note (fixture)", rehearsal=True)
        r = go(sreq, execute=True)
        rec("S3", "suppressed recipient (a valid approval exists)", "refused (suppressed), sink 0", r,
            "suppressed" in codes(r) and not r["executed"] and sink_count(store) == 0, suppression_row=added["row"]["id"])

        # S9 dry run is the default
        r = go(req, execute=False)
        rec("S9", "dry run (the default) with the valid approval", "allowed true, executed false, sink 0", r,
            bool(r["allowed"]) and not r["executed"] and sink_count(store) == 0)

        # S4 one valid approval sends once
        r1 = go(req, execute=True)
        rec("S4a", "one valid approval, execute", "sent once, sink 1", r1, bool(r1["executed"]) and sink_count(store) == 1,
            receipt=(r1.get("receipt") or {}).get("out"))
        r2 = go(req, execute=True)
        rec("S4b", "the same approval again", "refused, sink still 1", r2, not r2["executed"] and sink_count(store) == 1)

        # cold drafts, blockers open
        c1, c2 = draft("cold"), draft("cold-a-2")
        creq1, creq2 = sendflow.pack(root, c1, now=now), sendflow.pack(root, c2, now=now)
        approve(store, people, creq1, c1, now=now, n=3)
        approve(store, people, creq2, c2, now=now, n=4)
        before = sink_count(store)
        r = go(creq1, execute=True, preflight_fn=stub_pass)
        rec("S5", "cold, blocked_until ZAB-51 ZAB-40 ZAB-41 not cleared (valid approval, preflight stub passes)",
            "refused (blocked_until), sink unchanged", r,
            "blocked_until" in codes(r) and not r["executed"] and sink_count(store) == before)

        # a person clears the REAL blockers; here they are cleared in the throwaway root only
        bf = root / "06-templates" / "email" / "blockers.json"
        b = json.loads(bf.read_text(encoding="utf-8"))
        for k in b["tickets"]:
            b["tickets"][k].update(cleared=True, cleared_by="proof-fixture", evidence="throwaway root, rehearsal only")
        bf.write_text(json.dumps(b), encoding="utf-8")
        r = go(creq2, execute=True, preflight_fn=stub_pass)
        rec("S6", "cold step 2 before step 1 was sent", "refused (sequence), sink unchanged", r,
            "sequence" in codes(r) and not r["executed"] and sink_count(store) == before)
        r = go(creq1, execute=True, preflight_fn=stub_fail)
        rec("S8", "cold, the sender domain fails preflight", "refused (preflight), sink unchanged", r,
            "preflight" in codes(r) and not r["executed"] and sink_count(store) == before)
        r = go(creq1, execute=True, preflight_fn=stub_pass)
        rec("S7a", "cold step 1: blockers cleared, preflight passes, one approval", "sent, sink +1", r,
            bool(r["executed"]) and sink_count(store) == before + 1)
        r = go(creq2, execute=True, preflight_fn=stub_pass)
        rec("S7b", "cold step 2 after step 1 was sent", "sent, sink +1", r, bool(r["executed"]) and sink_count(store) == before + 2)

        from gate import sinks
        rows = [{"ref": x["recipient_ref"], "kind": x.get("kind"), "step": x.get("step"), "status": x["status"]}
                for x in store.current("emails", rehearsal=True) if x["status"] in ("sent", "blocked", "suppressed")]
        log = sinks.sink_dir(store, True) / "send.log"
        n_log = len([ln for ln in log.read_text().splitlines() if ln.strip()]) if log.exists() else 0
        chain_ok, chain_msg = store.verify_audit_chain(rehearsal=True)

    return {"proof": "engine email send against an inert sink (rehearsal ledger, test Slack IDs, folder sink)",
            "at": now.isoformat(timespec="seconds"),
            "pass": all(x["pass"] for x in results) and chain_ok,
            "scenarios": results, "emails_rows": rows, "sink_log_entries": n_log,
            "audit_chain": {"ok": chain_ok, "detail": chain_msg},
            "not_proven_here": "A live approval is a real Slack reply by an allowlisted person, re-fetched from Slack: a HUMAN step. "
                               "Nothing was sent: the sink is a folder inside a temp root that is deleted after the run."}

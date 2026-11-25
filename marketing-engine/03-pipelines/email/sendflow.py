"""The guarded send: everything the gate does not check, then the gate.

The gate (03-pipelines/gate) checks one thing about a send: an allowlisted person approved these exact bytes and
this exact envelope, once, within 72 hours. It does not know about suppression, a changed address, the cold
blockers or the cold sequence. This module checks those first and calls the gate only when every one passes.

  pack    build a gate request for one .eml (payload carries the keyed commitment)
  guard   every refusal this layer can find, without consuming anything
  run     guard, then gate.actions.run (dry run by default; --execute consumes the approval and writes the inert sink)

A refusal never consumes an approval. Nothing here sends mail: the sink is a folder.
"""
from __future__ import annotations

import json
import shutil
import tempfile
from contextlib import nullcontext
from datetime import datetime, timedelta, timezone
from pathlib import Path

from . import commit, eml, preflight as pf, rules, suppress

SRC = "internal:engine"
RIGHTS = "Mail draft record: reference, keyed commitment and file path only. No address is stored. Internal."


def _iso(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def load_blockers(root: Path) -> dict:
    return json.loads((root / "06-templates" / "email" / "blockers.json").read_text(encoding="utf-8"))["tickets"]


def uncleared(root: Path, tickets: list[str]) -> list[str]:
    b = load_blockers(root)
    return [t for t in tickets if not (b.get(t) or {}).get("cleared")]


def receipt_sends(store, rehearsal: bool) -> list[dict]:
    """Sends the gate's own ledger proves happened: one row per `send.receipt` audit row, with the commitment read back
    from the envelope that was registered under the receipt's digest. This survives a crash between the sink write
    and the `emails` row, and does not depend on that row."""
    from gate import ledger
    out = []
    for r in ledger.audit_rows(store, rehearsal, "send.receipt"):
        d = r.get("detail") or {}
        reg = ledger.registration_for_digest(store, d.get("digest"), rehearsal)
        pay = (((reg or {}).get("detail") or {}).get("envelope") or {}).get("payload") or {}
        if pay.get("recipient_commitment"):
            out.append({"status": "sent", "commitment": pay["recipient_commitment"], "recipient_ref": pay.get("recipient_ref"),
                        "kind": pay.get("kind"), "step": pay.get("step"), "segment": pay.get("segment"),
                        "from_receipt": True, "digest": d.get("digest"), "receipt_out": d.get("out"),
                        "approval_id": d.get("approval_id"), "draft": pay.get("subject")})
    return out


def sent_rows(store, rehearsal: bool) -> list[dict]:
    """Every send that is on record: `emails` rows with status sent, plus receipts that have no such row (yet)."""
    rows = [r for r in store.current("emails", rehearsal=rehearsal) if r.get("status") == "sent"]
    have = {r.get("commitment") for r in rows}
    return rows + [r for r in receipt_sends(store, rehearsal) if r["commitment"] not in have]


def reconcile(store, *, rehearsal: bool) -> list[str]:
    """Write the `emails` row a crashed run did not get to write. Call it with the writer lock held."""
    done = []
    for r in sent_rows(store, rehearsal):
        if not r.get("from_receipt"):
            continue
        row = {"recipient_ref": r["recipient_ref"], "segment": r.get("segment"), "kind": r["kind"], "step": r.get("step"),
               "commitment": r["commitment"], "status": "sent", "source_url": SRC, "rights_note": RIGHTS,
               "data": {"receipt_out": r.get("receipt_out"), "approval_id": r.get("approval_id"), "inert": True,
                        "recovered_from_receipt": True}}
        done.append(store.append("emails", row, rehearsal=rehearsal, idempotency_key=f"sent:{r['commitment']}").row["id"])
    return done


def pack(root: Path, eml_path: Path, *, out_dir: Path | None = None, now: datetime | None = None, hours: int = 72,
         env: dict | None = None) -> dict:
    """Build the gate request for one draft. The recipient address is resolved only to compute the commitment."""
    m = eml.parse(eml_path)
    ref = m.h("X-ZS-Recipient-Ref")
    addr, _ = commit.resolve(root, ref, env)
    com = commit.commitment(ref, addr, m.sha256, env)
    now = now or datetime.now(timezone.utc)
    kind = m.kind
    payload = {"commitment": f"Send this one {kind} message to {ref}: {m.h('Subject')!r}",
               "recipient_ref": ref, "kind": kind, "segment": m.h("X-ZS-Segment"), "step": m.step,
               "subject": m.h("Subject"), "from": m.from_addr, "eml_sha256": m.sha256, "recipient_commitment": com,
               "blocked_until": m.blocked_until, "lint": "pass"}
    req = {"gate": "send", "target_ref": f"email:{m.h('X-ZS-Draft-Id') or Path(eml_path).stem}", "surface": "email",
           "account": m.from_addr, "audience": f"{kind} one-to-one", "destination": f"mail:{ref}",
           "payload": payload, "files": [{"role": "eml", "path": Path(eml_path).name}], "recipients": [ref],
           "window": {"not_before": _iso(now - timedelta(minutes=5)), "not_after": _iso(now + timedelta(hours=hours))}}
    if out_dir:
        out_dir.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(eml_path, out_dir / Path(eml_path).name)
        (out_dir / "request.json").write_text(json.dumps(req, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return req


def guard(store, root: Path, request: dict, eml_file: Path, *, rehearsal: bool, env: dict | None = None,
          preflight_fn=None, ctx=None) -> dict:
    """Return {"refusals": [{code, why}], "lint": {...}, "message": Msg}. Reads only; writes nothing."""
    refusals: list[dict] = []

    def no(code: str, why: str) -> None:
        refusals.append({"code": code, "why": why})

    m = eml.parse(eml_file)
    ctx = ctx or rules.load_context(root)
    lint = rules.lint(m, ctx)
    if not lint["pass"]:
        no("lint", "the draft fails engine email lint: " + ", ".join(lint["failed_rules"]))
    pay = request.get("payload") or {}
    ref = m.h("X-ZS-Recipient-Ref")
    recips = request.get("recipients") or []
    if recips != [ref]:
        no("recipient", f"the request names {recips} but the draft is for {ref!r} (one message, one recipient)")
    if pay.get("recipient_ref") != ref:
        no("recipient", "payload.recipient_ref differs from the draft's X-ZS-Recipient-Ref")
    if pay.get("eml_sha256") != m.sha256:
        no("bytes", "payload.eml_sha256 does not match the draft file")
    if not pay.get("recipient_commitment"):
        no("commitment", "the request carries no recipient_commitment (build it with `engine email pack`)")

    addr = None
    try:
        addr, source = commit.resolve(root, ref, env)
        to = m.to_addrs
        if to != [addr]:
            no("address_changed", f"the To header {to} no longer matches the address on record for {ref}")
        want = commit.commitment(ref, addr, m.sha256, env)
        if pay.get("recipient_commitment") and not commit.same(want, str(pay.get("recipient_commitment"))):
            no("address_changed", "the keyed commitment no longer matches: the address or the message changed after it was approved")
        if not commit.is_fixture_address(addr) and source == "fixture-directory":
            no("directory", "a real address came from the fixture directory")
    except commit.DirectoryError as exc:
        no("directory", str(exc))

    sup = suppress.check(store, root, ref, env=env)
    if sup:
        no("suppressed", f"{ref} is on the suppression list ({sup['store']}: {sup['reason']}); permanent")

    if m.kind == "cold":
        open_t = uncleared(root, m.blocked_until or eml.BLOCKED_COLD)
        if open_t:
            no("blocked_until", "cold mail is blocked until these are cleared by a person: " + ", ".join(open_t))
        if m.step > 1:
            prior = [r for r in sent_rows(store, rehearsal)
                     if r.get("recipient_ref") == ref and r.get("kind") == "cold" and r.get("step") == m.step - 1]
            if not prior:
                no("sequence", f"step {m.step} needs step {m.step - 1} sent to {ref} first")
        dom = m.from_addr.split("@")[-1]
        doc = (preflight_fn or (lambda d: pf.run(d, headers={k: str(v) for k, v in m.msg.items()}, kind="cold")))(dom)
        if doc.get("overall") == "fail":
            no("preflight", f"sender domain {dom} fails the SPF/DKIM/DMARC/unsubscribe preflight: "
               + "; ".join(f"{c['check']} {c['status']}" for c in doc["checks"] if c["status"] == "fail"))

    com = pay.get("recipient_commitment")
    if com:
        dup = [r for r in sent_rows(store, rehearsal) if r.get("commitment") == com]
        if dup:
            no("duplicate", "this exact message to this exact recipient was already sent")
    return {"refusals": refusals, "lint": lint, "message": m, "address_resolved": bool(addr)}


def _record(store, m: eml.Msg, request: dict, status: str, *, rehearsal: bool, key: str, data: dict, name: str) -> dict:
    cold = m.kind == "cold"
    row = {"recipient_ref": m.h("X-ZS-Recipient-Ref"), "segment": m.h("X-ZS-Segment"), "kind": m.kind, "step": m.step,
           "commitment": (request.get("payload") or {}).get("recipient_commitment"), "status": status,
           "blocked_until": m.blocked_until, "eml_path": name,
           "source_url": m.h("X-ZS-Source-Url") if cold and m.h("X-ZS-Source-Url").startswith("https://") else SRC,
           "rights_note": RIGHTS, "data": data}
    return store.append("emails", row, rehearsal=rehearsal, idempotency_key=key).row


def run(store, root: Path, request: dict, *, base: Path, execute: bool = False, rehearsal: bool = False,
        people: dict | None = None, verifier=None, now: datetime | None = None, env: dict | None = None,
        preflight_fn=None) -> dict:
    """Guard, then the gate. Dry run (execute=False) changes nothing and consumes nothing.

    With execute, the guard checks, the gate's consume-and-write and the `sent` record all happen under one hold of the
    store's writer lock (it is re-entrant, so the gate and the store take it again inside). A suppression added at the
    same moment therefore waits and is seen by the next guard, and two approvals for the same message cannot both pass
    the duplicate check. DNS (cold preflight) is looked up before the lock is taken."""
    from gate import actions
    files = request.get("files") or []
    if len(files) != 1 or files[0].get("role") != "eml":
        return {"allowed": False, "executed": False, "refusals": [{"code": "request", "why": "exactly one file with role 'eml'"}]}
    src = Path(files[0]["path"])
    src = src if src.is_absolute() else Path(base) / src
    if not src.is_file():
        return {"allowed": False, "executed": False, "refusals": [{"code": "request", "why": f"file not found: {files[0]['path']}"}]}
    with tempfile.TemporaryDirectory(prefix="email-send-") as tmp:
        snap = Path(tmp) / src.name
        shutil.copyfile(src, snap)   # check and stage read the same bytes
        req = {**request, "files": [{"role": "eml", "path": str(snap)}]}
        pf_fn = preflight_fn
        if execute:
            m0 = eml.parse(snap)
            if m0.kind == "cold":
                doc = (preflight_fn or (lambda d: pf.run(d, headers={k: str(v) for k, v in m0.msg.items()}, kind="cold")))(m0.from_addr.split("@")[-1])
                pf_fn = lambda d: doc   # noqa: E731  (the lookup is done; the guard only reads the result)
        with (store.writer_lock() if execute else nullcontext()):
            if execute:
                reconcile(store, rehearsal=rehearsal)
            g = guard(store, root, req, snap, rehearsal=rehearsal, env=env, preflight_fn=pf_fn)
            m = g["message"]
            out = {"allowed": False, "executed": False, "dry_run": not execute, "rehearsal": rehearsal,
                   "draft": m.h("X-ZS-Draft-Id"), "recipient_ref": m.h("X-ZS-Recipient-Ref"), "kind": m.kind, "step": m.step,
                   "lint_pass": g["lint"]["pass"], "refusals": g["refusals"]}
            if g["refusals"]:
                if execute:   # leave a record; the approval is untouched
                    code = g["refusals"][0]["code"]   # the suppression row itself is written only by `suppress add`
                    out["recorded"] = _record(store, m, req, "blocked", rehearsal=rehearsal, key=f"blocked:{m.sha256}:{code}",
                                              data={"refusals": g["refusals"]}, name=src.name)["id"]
                return out
            res = actions.run(store, req, action="send", base=None, execute=execute, rehearsal=rehearsal, now=now,
                              people=people, verifier=verifier)
            out["gate"] = res["decision"]
            out["allowed"] = bool(res["decision"].get("allowed"))
            if res["receipt"]:
                out["executed"] = True
                out["receipt"] = res["receipt"]
                out["recorded"] = _record(store, m, req, "sent", rehearsal=rehearsal, key=f"sent:{req['payload']['recipient_commitment']}",
                                          data={"receipt_out": res["receipt"]["out"], "approval_id": res["receipt"]["approval_id"],
                                                "inert": True}, name=src.name)["id"]
            return out

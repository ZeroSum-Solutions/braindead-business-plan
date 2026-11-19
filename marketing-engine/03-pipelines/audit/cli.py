"""engine audit: verify the audit hash chain and the gate's cross-checks."""
from __future__ import annotations

import json

SUMMARY = "verify the audit hash chain and the approval records; names the first broken row"


def _verify(args) -> int:
    from _lib.data import default_store
    from gate import ledger
    store = default_store()
    report = {}
    ok_all = True
    for label, reh in (("live", False), ("rehearsal", True)):
        if args.rehearsal and not reh and not args.both:
            continue
        if not args.rehearsal and reh and not args.both:
            continue
        ok, msg = store.verify_audit_chain(rehearsal=reh)
        problems = ledger.cross_check(store, reh) if ok else []
        report[label] = {"chain_ok": ok, "chain": msg, "cross_check": problems, "audit_rows": len(store.read("audit", rehearsal=reh))}
        ok_all = ok_all and ok and not problems
    report["ok"] = ok_all
    report["note"] = ("tail truncation (deleting the newest rows) leaves a valid chain: pin the head hash outside "
                      "the repo (see 04-agents/roles/gatekeeper.md)")
    if report.get("live"):
        report["head_hash"] = (store.read("audit")[-1]["hash"] if store.read("audit") else None)
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if ok_all else 1


def register(parser) -> None:
    sub = parser.add_subparsers(dest="audit_cmd", metavar="<audit command>")
    p = sub.add_parser("verify", help="verify the chain; exit 1 and name the row when it is broken")
    p.add_argument("--rehearsal", action="store_true", help="verify the rehearsal store instead of the live one")
    p.add_argument("--both", action="store_true", help="verify both")
    p.set_defaults(func=_verify)
    parser.set_defaults(func=lambda a: (parser.print_help(), 0)[1])

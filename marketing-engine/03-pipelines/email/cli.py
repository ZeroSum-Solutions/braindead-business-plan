"""engine email: draft, lint, review and release plain-text mail drafts (P09). See PIPELINE.md.

This folder is named `email`, which is also a standard-library package, so it has no __init__.py. The engine loads
this file by path; `_pkg()` registers the folder as the package `zsemail` so the modules can use relative imports.
"""
from __future__ import annotations

import importlib.machinery
import importlib.util
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

SUMMARY = "lint plain-text mail drafts, check their evidence, run the sender preflight, and release one approved message to an inert outbox"
HERE = Path(__file__).resolve().parent


def _pkg():
    if "zsemail" not in sys.modules:
        spec = importlib.machinery.ModuleSpec("zsemail", None, is_package=True)
        spec.submodule_search_locations = [str(HERE)]
        sys.modules["zsemail"] = importlib.util.module_from_spec(spec)
    return sys.modules["zsemail"]


def register(parser) -> None:
    sub = parser.add_subparsers(dest="email_cmd", metavar="<command>")

    p = sub.add_parser("lint", help="check drafts: plain text, one ask, named sender, opt-out, word limit, no promise or price")
    p.add_argument("files", nargs="+", help=".eml files")
    p.add_argument("--json", action="store_true", help="print the JSON report")
    p.add_argument("--expect-fail", action="store_true",
                   help="planted bad drafts: pass only when lint fails each file on the rules in its X-ZS-Expect-Fail header")
    p.add_argument("--out", help="also write the JSON report here")
    p.set_defaults(func=cmd_lint)

    p = sub.add_parser("build", help="build .eml files from the draft sources (src/*.json); optionally record draft rows")
    p.add_argument("--src", help="folder of draft source JSON (default: acceptance-01/email/src)")
    p.add_argument("--out", help="output folder (default: acceptance-01/email)")
    p.add_argument("--record", action="store_true", help="append an emails row (status draft) per message; idempotent")
    p.add_argument("--rehearsal", action="store_true", help="record to the rehearsal store")
    p.set_defaults(func=cmd_build)

    p = sub.add_parser("bad-drafts", help="write the planted bad drafts to bad/")
    p.add_argument("--out", help="email output folder")
    p.set_defaults(func=cmd_bad)

    p = sub.add_parser("evidence-check", help="every cold first line cites a public page that is in the dated snapshots")
    p.add_argument("--out", help="email output folder")
    p.add_argument("--build-index", action="store_true", help="(re)build evidence-index.json from evidence/pages.json")
    p.set_defaults(func=cmd_evidence)

    p = sub.add_parser("preflight", help="SPF, DKIM, DMARC and unsubscribe-header check for a sender domain (read-only DNS)")
    p.add_argument("domain")
    p.add_argument("--kind", choices=["warm", "cold"], default="cold")
    p.add_argument("--selector", action="append", default=[], help="DKIM selector to try (repeatable; default: common ones)")
    p.add_argument("--eml", help="a draft whose headers are checked for the unsubscribe headers")
    p.add_argument("--json", action="store_true")
    p.add_argument("--out", help="also write the JSON report here")
    p.set_defaults(func=cmd_preflight)

    p = sub.add_parser("suppress", help="the suppression list: add, list, check (permanent)")
    ss = p.add_subparsers(dest="sup_cmd", required=True)
    a = ss.add_parser("add"); a.add_argument("ref"); a.add_argument("--reason", required=True); a.add_argument("--rehearsal", action="store_true")
    a.set_defaults(func=cmd_suppress)
    a = ss.add_parser("list"); a.set_defaults(func=cmd_suppress)
    a = ss.add_parser("check"); a.add_argument("ref"); a.set_defaults(func=cmd_suppress)

    p = sub.add_parser("pack", help="build the gate request (request.json) for one draft")
    p.add_argument("eml")
    p.add_argument("--out", required=True, help="folder for request.json and a copy of the draft")
    p.add_argument("--hours", type=int, default=72)
    p.set_defaults(func=cmd_pack)

    p = sub.add_parser("send", help="guard (lint, address, suppression, blockers, sequence, preflight), then the gate. Dry run by default")
    p.add_argument("request")
    p.add_argument("--base", help="folder the request's file path is relative to (default: the request's folder)")
    p.add_argument("--execute", action="store_true", help="consume one approval and write the inert outbox item")
    p.add_argument("--rehearsal", action="store_true", help="rehearsal store and sink")
    p.set_defaults(func=cmd_send)

    p = sub.add_parser("proof", help="run the send scenarios against an inert sink in a throwaway root and write send-proof.json")
    p.add_argument("--out", help="email output folder")
    p.set_defaults(func=cmd_proof)

    p = sub.add_parser("review", help="lint, evidence, claim check (Sol + Jev) and the record of what a person must still do")
    p.add_argument("--out", help="email output folder")
    p.add_argument("--sol", action="store_true", help="run Sol (codex exec) on every draft's claims")
    p.add_argument("--jev-file", help="Jev answers by fingerprint (shared with the AEO claim check)")
    p.add_argument("--write-jev-requests", action="store_true")
    p.set_defaults(func=cmd_review)
    p = sub.add_parser("package", help="write rights.json, HUMAN-needed.json and manifest.json for the output folder")
    p.add_argument("--out", help="email output folder")
    p.set_defaults(func=cmd_package)
    parser.set_defaults(func=lambda a: (parser.print_help(), 2)[1])


# ---- helpers -----------------------------------------------------------------------------------
def _root() -> Path:
    from _lib import paths
    return paths.engine_root()


def _out(a) -> Path:
    return Path(a.out) if getattr(a, "out", None) else _root() / "07-outputs" / "acceptance-01" / "email"


def _emls(out: Path, include_bad: bool = False) -> list[Path]:
    fs = sorted(p for p in out.glob("*.eml"))
    return fs + (sorted((out / "bad").glob("*.eml")) if include_bad else [])


def _write_json(path: Path, doc) -> None:
    from _lib.atomic import atomic_write_json
    atomic_write_json(path, doc)


# ---- commands ----------------------------------------------------------------------------------
def cmd_lint(a) -> int:
    _pkg()
    from zsemail import eml, rules
    ctx = rules.load_context(_root())
    reports, rc = [], 0
    for f in a.files:
        m = eml.parse(f)
        rep = rules.lint(m, ctx)
        if a.expect_fail:
            want = [x.strip() for x in m.h("X-ZS-Expect-Fail").split(",") if x.strip()]
            ok = (not rep["pass"]) and bool(want) and set(want) <= set(rep["failed_rules"])
            rep["expected_fail"] = want
            rep["as_expected"] = ok
        else:
            ok = rep["pass"]
        rc |= 0 if ok else 1
        reports.append(rep)
        if not a.json:
            name = Path(f).name
            if a.expect_fail:
                print(f"{'OK  ' if ok else 'MISS'} {name}: lint {'PASS' if rep['pass'] else 'FAIL'}; planted {rep['expected_fail']}, failed {rep['failed_rules']}")
            else:
                print(f"{'PASS' if ok else 'FAIL'} {name}: {rep['kind']} step {rep['step']}, {rep['words']}/{rep['limit']} words, failed {rep['failed_rules'] or 'none'}")
            for fi in rep["findings"]:
                if fi["level"] == "fail" or not a.expect_fail:
                    print(f"       {fi['rule']} {fi['level']}: {fi['message']}")
    doc = {"checked": len(reports), "all_ok": rc == 0, "mode": "expect-fail" if a.expect_fail else "pass", "reports": reports}
    if a.json:
        print(json.dumps(doc, indent=2))
    if a.out:
        _write_json(Path(a.out), doc)
    return rc


def cmd_build(a) -> int:
    _pkg()
    from zsemail import commit, eml
    root = _root()
    out = _out(a)
    src = Path(a.src) if a.src else out / "src"
    footers = eml.load_footers(root)
    store = None
    if a.record:
        from _lib.data import default_store
        store = default_store()
    n = 0
    for f in sorted(src.glob("*.json")):
        s = json.loads(f.read_text(encoding="utf-8"))
        raw = eml.build(s, footers)
        dst = out / f"{f.stem}.eml"
        from _lib.atomic import atomic_write_bytes
        atomic_write_bytes(dst, raw)
        m = eml.parse_bytes(raw, str(dst))
        print(f"built {dst.name}: {m.kind} step {m.step}, {len(eml.words(m.body))} words, sha256 {m.sha256[:12]}")
        n += 1
        if store is not None:
            try:
                addr, _ = commit.resolve(root, m.h("X-ZS-Recipient-Ref"))
                com = commit.commitment(m.h("X-ZS-Recipient-Ref"), addr, m.sha256)
            except commit.DirectoryError:
                com = None
            cold = m.kind == "cold"
            res = store.append("emails", {
                "recipient_ref": m.h("X-ZS-Recipient-Ref"), "segment": m.h("X-ZS-Segment"), "kind": m.kind, "step": m.step,
                "commitment": com, "status": "draft", "blocked_until": m.blocked_until,
                "eml_path": str(dst.relative_to(root)) if str(dst).startswith(str(root)) else dst.name,
                "source_url": m.h("X-ZS-Source-Url") if cold else "internal:engine",
                "rights_note": "Draft for a fictional .invalid recipient; first line from a public page (snapshot in evidence/)." if cold
                else "Draft for a fictional .invalid recipient; the relationship is a rehearsal fixture. Internal.",
                "data": {"draft_id": m.h("X-ZS-Draft-Id"), "sha256": m.sha256, "fixture": True}},
                rehearsal=a.rehearsal, idempotency_key=f"draft:{m.sha256}")
            print(f"  recorded {res.row['id']} ({'new' if res.written else 'already there'})")
    print(f"built {n} drafts into {out}")
    return 0 if n else 1


def cmd_bad(a) -> int:
    _pkg()
    from zsemail import badcases, eml
    root = _root()
    out = _out(a)
    src = {k: json.loads((out / "src" / f"{k}.json").read_text(encoding="utf-8")) for k in ("warm", "cold")}
    footers = eml.load_footers(root)
    from _lib.atomic import atomic_write_bytes
    n = 0
    for name, rules_, raw in badcases.cases(src, footers):
        atomic_write_bytes(out / "bad" / f"{name}.eml", raw)
        n += 1
    print(f"wrote {n} planted bad drafts to {out / 'bad'}")
    return 0


def cmd_evidence(a) -> int:
    _pkg()
    from zsemail import evidence
    out = _out(a)
    if a.build_index:
        pages = json.loads((out / "evidence" / "pages.json").read_text(encoding="utf-8"))["pages"]
        doc = evidence.build_index(out, pages)
        print(f"indexed {len(doc['pages'])} snapshots")
    res = evidence.check(out, _emls(out))
    for r in res["drafts"]:
        print(f"{'PASS' if r['pass'] else 'FAIL'} {r['draft']}: {r['url']} {r.get('sha256', '')[:12]} {'; '.join(r['problems'])}")
    _write_json(out / "evidence-check.json", res)
    print(f"evidence check: {'PASS' if res['pass'] else 'FAIL'}")
    return 0 if res["pass"] else 1


def cmd_preflight(a) -> int:
    _pkg()
    from zsemail import eml, preflight
    headers = None
    if a.eml:
        m = eml.parse(a.eml)
        headers = {k: str(v) for k, v in m.msg.items()}
    doc = preflight.run(a.domain, selectors=a.selector or None, headers=headers, kind=a.kind)
    print(json.dumps(doc, indent=2) if a.json else preflight.render(doc))
    if a.out:
        _write_json(Path(a.out), doc)
    return 1 if doc["overall"] == "fail" else 0


def cmd_suppress(a) -> int:
    _pkg()
    from zsemail import suppress
    from _lib.data import default_store
    store, root = default_store(), _root()
    if a.sup_cmd == "add":
        r = suppress.add(store, root, a.ref, a.reason, rehearsal=a.rehearsal)
        print(json.dumps({"written": r["written"], "id": r["row"]["id"], "store": "rehearsal" if a.rehearsal else "live"}))
        return 0
    if a.sup_cmd == "list":
        print(json.dumps(suppress.listing(store), indent=2))
        return 0
    hit = suppress.check(store, root, a.ref)
    print(json.dumps({"ref": a.ref, "suppressed": bool(hit), **(hit or {})}))
    return 1 if hit else 0


def cmd_pack(a) -> int:
    _pkg()
    from zsemail import sendflow
    req = sendflow.pack(_root(), Path(a.eml), out_dir=Path(a.out), hours=a.hours)
    print(json.dumps({"request": str(Path(a.out) / "request.json"), "target_ref": req["target_ref"], "recipients": req["recipients"],
                      "window": req["window"]}, indent=2))
    return 0


def cmd_send(a) -> int:
    _pkg()
    from zsemail import sendflow
    from _lib.data import default_store
    req = json.loads(Path(a.request).read_text(encoding="utf-8"))
    base = Path(a.base) if a.base else Path(a.request).resolve().parent
    verifier = None
    if a.execute and not a.rehearsal:
        from gate import carriers
        verifier = carriers.verify_slack_evidence
    res = sendflow.run(default_store(), _root(), req, base=base, execute=a.execute, rehearsal=a.rehearsal, verifier=verifier)
    print(json.dumps(res, indent=2, sort_keys=True, default=str))
    return 0 if res.get("allowed") else 1


def cmd_proof(a) -> int:
    _pkg()
    from zsemail import proof
    out = _out(a)
    doc = proof.run_all(_root(), out)
    _write_json(out / "send-proof.json", doc)
    for s in doc["scenarios"]:
        print(f"{'PASS' if s['pass'] else 'FAIL'} {s['id']:4} {s['title']}: {s['expect']}; observed {s['observed']['refusal_codes'] or ('executed' if s['observed']['executed'] else 'allowed' if s['observed']['allowed'] else s['observed']['gate_reasons'])}; sink {s['sink_writes_total']}")
    print(f"audit chain: {doc['audit_chain']['detail']}; sink log entries {doc['sink_log_entries']}")
    print(f"send proof: {'PASS' if doc['pass'] else 'FAIL'} -> {out / 'send-proof.json'}")
    return 0 if doc["pass"] else 1


def cmd_review(a) -> int:
    _pkg()
    from zsemail import evidence, review
    from aeo import claimcheck
    from _lib import paths
    root = _root()
    out = _out(a)
    repo_root = root.parent
    emls = _emls(out)
    drafts = review.load_claims(out)
    pages = review.as_pages(drafts)
    if a.write_jev_requests:
        answered = claimcheck.load_jev(a.jev_file)
        reqs = {p["slug"]: r for p in pages if (r := claimcheck.jev_request(p, answered))}
        _write_json(out / "claim-check-jev-requests.json", reqs)
        print(f"wrote {out / 'claim-check-jev-requests.json'} ({sum(len(r['questions']) for r in reqs.values())} questions)")
        return 0
    lint_reports = review.lint_all(root, emls)
    ev = evidence.check(out, emls)
    bad_pub, bad_int = review.public_check(out, drafts), review.internal_check(repo_root, drafts)
    cache = out / "claim-check-sol.json"
    sol: dict = json.loads(cache.read_text(encoding="utf-8")) if cache.is_file() and not a.sol else {}
    if a.sol:
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(max_workers=4) as ex:   # one codex exec per draft, four at a time
            for p, res in zip(pages, ex.map(review.run_sol, pages)):
                sol[p["slug"]] = res
                print(f"Sol: {p['slug']} ({len(p['claims'])} claims) ok={res['ok']} {res.get('error') or ''}", flush=True)
        _write_json(cache, sol)
    jev = {k: float(v) for k, v in claimcheck.load_jev(a.jev_file).items()}
    cc = claimcheck.merge(pages, sol, jev, review.SOL_PROMPT)
    for p in pages:
        cc["pages"][p["slug"]]["eml_sha256"] = p["eml_sha256"]
    bound = review.bind_check(root, emls, drafts)
    cc["bound_to_bytes"] = bound["pass"]
    _write_json(out / "claim-check.json", cc)
    ids = {Path(f).name: f for f in emls}
    doc = {
        "scope": "engine email review: lint, evidence, claim check. A person's approval is separate and is never written here.",
        "checked_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "lint": {"all_pass": all(r["pass"] for r in lint_reports),
                 "drafts": [{"file": Path(r["file"]).name, "kind": r["kind"], "step": r["step"], "words": r["words"], "limit": r["limit"],
                             "pass": r["pass"], "failed_rules": r["failed_rules"]} for r in lint_reports]},
        "evidence": {"pass": ev["pass"] and not bad_pub, "cold_sources": ev["drafts"], "public_quote_problems": bad_pub},
        "internal_quotes": {"pass": not bad_int, "problems": bad_int},
        "claims_bound_to_messages": bound,
        "claim_check": {**cc["totals"], "by_draft": {k: v["unsourced"] for k, v in cc["pages"].items()}, "file": "claim-check.json"},
        "human": review.human_record(emls),
    }
    _write_json(out / "review.json", doc)
    for p in pages:
        d = cc["pages"][p["slug"]]
        print(f"{p['slug']}: {len(p['claims'])} claims, unsourced {d['unsourced'] or 'none'}")
    print(f"lint all pass: {doc['lint']['all_pass']}; evidence pass: {doc['evidence']['pass']}; internal quotes pass: {doc['internal_quotes']['pass']}; "
          f"claim check: {cc['totals']}")
    print(f"claims bound to message bytes and every statement covered: {bound['pass']}" + "".join(f"\n  {b['draft']}: {b['problem']}" for b in bound["problems"]))
    ok = (doc["lint"]["all_pass"] and doc["evidence"]["pass"] and doc["internal_quotes"]["pass"] and cc["totals"]["pass"]
          and bound["pass"])
    print(f"review: {'PASS' if ok else 'FAIL'}; human items open: {len(doc['human']['to_do'])} (see review.json)")
    return 0 if ok else 1


def cmd_package(a) -> int:
    _pkg()
    from zsemail import package
    res = package.run(_root(), _out(a))
    print(json.dumps(res, indent=2))
    return 0

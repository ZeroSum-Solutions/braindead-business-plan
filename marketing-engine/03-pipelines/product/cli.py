"""engine product: the product sales film (Path A: recreated UI from real captures; Path B: speaker footage swap-in)."""
from __future__ import annotations

import json
import sys

SUMMARY = "product sales film: capture the real build, render 16:9 / 9:16 / 1:1 with a simplified-recreation label, revise, check, swap in phone footage"


def _print(obj) -> None:
    print(json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=False))


def cmd_capture(a) -> int:
    from product import capture
    try:
        _print(capture.run(url=a.url, hyperframes=not a.no_hyperframes))
    except capture.CaptureError as exc:
        print(f"engine product capture: {exc}", file=sys.stderr)
        return 1
    return 0


def cmd_build(a) -> int:
    from product import build
    try:
        _print(build.build(force=a.force))
    except (build.BuildRefused, build.render.RenderError) as exc:
        print(f"engine product build: refused: {exc}", file=sys.stderr)
        return 1
    return 0


def cmd_jev(a) -> int:
    from product import jevcheck
    try:
        ev = jevcheck.run(rebuild=not a.no_rebuild)
    except jevcheck.JevCheckError as exc:
        print(f"engine product jev: {exc}", file=sys.stderr)
        return 1
    _print({"consistent": ev["consistent"], "total": ev["total"], "passed": ev["passed"],
            "pairs": [{"version": v, "format": p["aspect"], "scene": p["scene"], "state": p["state"], "consistent": p["consistent"]}
                      for v, vv in sorted(ev["versions"].items()) for p in vv["pairs"]]})
    return 0 if ev["passed"] else 1


def cmd_claimcheck(a) -> int:
    from product import claimcheck
    try:
        docs = claimcheck.run(version=a.version)
    except (claimcheck.ClaimCheckError, claimcheck.jevcheck.JevCheckError, claimcheck.jevlib.JevCallError) as exc:
        print(f"engine product claimcheck: {exc}", file=sys.stderr)
        return 1
    _print({v: {"passed": d["passed"], "claims": [{"id": r["id"], "sol": (r["sol"] or {}).get("verdict"), "jev": r["jev_p_supported"], "ok": r["ok"]}
                                                  for r in d["claims"]]} for v, d in sorted(docs.items())})
    return 0 if all(d["passed"] for d in docs.values()) else 1


def cmd_revise(a) -> int:
    from product import revise
    try:
        _print(revise.run(note=a.note, force=a.force))
    except revise.ReviseError as exc:
        print(f"engine product revise: {exc}", file=sys.stderr)
        return 1
    return 0


def cmd_swap(a) -> int:
    from product import footage
    try:
        _print(footage.swap(a.clip, kind=a.kind, rebuild=not a.no_rebuild))
    except footage.FootageError as exc:
        print(f"engine product swap-footage: {exc}", file=sys.stderr)
        return 1
    return 0


def cmd_check(a) -> int:
    from product import qc
    res = qc.run_check(skip_planted=a.skip_planted, jev=not a.no_jev)
    print(json.dumps(res, indent=2) if a.json else qc.render_text(res))
    return 0 if res["ok"] else 1


def cmd_tick(a) -> int:
    from product import plan, tick
    from _lib.paths import engine_root
    dest = engine_root() / plan.OUT_REL / ("v2" if a.version == "v2" else "")
    if a.action == "request":
        try:
            _print(tick.post_request(dest, a.version))
        except (RuntimeError, OSError) as exc:
            print(f"engine product tick request: {exc}", file=sys.stderr)
            return 1
        return 0
    if a.action == "apply":
        ok, why = tick.apply(dest, a.version)
    else:
        ok, why = tick.verify(dest, a.version)
    print(f"{'OK' if ok else 'OPEN'}: {why}")
    return 0 if ok else 1


def register(parser) -> None:
    sub = parser.add_subparsers(dest="pcmd", metavar="<command>")
    p = sub.add_parser("capture", help="drive the real dashboard, screenshot and receipt each state; run `hyperframes capture` on it")
    p.add_argument("--url", default=None, help="the product URL (default: the local pilot build on 127.0.0.1:3231)")
    p.add_argument("--no-hyperframes", action="store_true", help="skip the `hyperframes capture` design extraction")
    p.set_defaults(func=cmd_capture)
    p = sub.add_parser("build", help="gate the plan, render 16:9 / 9:16 / 1:1, write scenes.json, fidelity.md, claims.md, manifest")
    p.add_argument("--force", action="store_true", help="re-render every scene instead of using cached segments")
    p.set_defaults(func=cmd_build)
    p = sub.add_parser("jev", help="Jev judges each capture against the rendered frame of its scene")
    p.add_argument("--no-rebuild", action="store_true", help="do not rewrite fidelity.md and the manifest afterwards")
    p.set_defaults(func=cmd_jev)
    p = sub.add_parser("claimcheck", help="Sol and Jev check every claim and on-screen line against its evidence (E2); writes claimcheck.json per version")
    p.add_argument("--version", choices=["v1", "v2"], default=None, help="one version (default: every delivered version)")
    p.set_defaults(func=cmd_claimcheck)
    p = sub.add_parser("revise", help="apply a reviewer note to one scene and build v2/; every other scene stays frame-identical")
    p.add_argument("--note", default=None, help="path of the reviewer note (default: v2/reviewer-note.md, written for the acceptance run)")
    p.add_argument("--force", action="store_true")
    p.set_defaults(func=cmd_revise)
    p = sub.add_parser("swap-footage", help="Path B: put real phone footage behind the hook, then rebuild (one command)")
    p.add_argument("clip", help="the footage file")
    p.add_argument("--kind", choices=["phone", "screen_recording", "internal_rehearsal"], default="phone")
    p.add_argument("--no-rebuild", action="store_true")
    p.set_defaults(func=cmd_swap)
    p = sub.add_parser("check", help="container, loudness, label, safe zones, v2 identity, planted-name and planted-price gate, fidelity, Jev")
    p.add_argument("--skip-planted", action="store_true", help="skip the planted-clip render (slower proof)")
    p.add_argument("--no-jev", action="store_true", help="do not require jev.json")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_check)
    p = sub.add_parser("tick", help="the claims approval (E2): `request` posts the card, a person replies `approve <digest>`, `apply` records it, `verify` re-reads it")
    p.add_argument("action", choices=["request", "apply", "verify"])
    p.add_argument("--version", choices=["v1", "v2"], default="v1")
    p.set_defaults(func=cmd_tick)

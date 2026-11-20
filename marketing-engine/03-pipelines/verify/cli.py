"""engine verify: score the rubric from bytes.

    engine verify --run acceptance-01 --all     the acceptance run: start from empty outputs, run every check, write
                                                score.json and scorecard.md, exit 0 only at 98 with every gate green
    engine verify --all                         the nightly run (launchd): the same run, a dated copy in 08-audit/verify/,
                                                one line to #agent-alerts when the score drops
                                                (written to alert.txt beside it; with --offline nothing is sent)
    engine verify B2 HG4                        run named checks; the record is written, the score is not
    engine verify decisions [--ingest|--post-card|--record ID --ts TS]
    engine verify findings [--compile]
    engine verify index [--check]
    engine verify astra [--only SECTION ...]    the independent scorer (rubric I4)
    engine verify status                        print the last score
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from pathlib import Path

SUMMARY = "score the rubric from bytes: every row and hard gate, a score file, exit 0 only at 98 with all gates green"
WORDS = {"decisions", "findings", "index", "index-check", "astra", "status", "rubric"}


def _root() -> Path:
    from _lib.paths import engine_root
    return Path(engine_root())


def _print_totals(doc: dict, say=print) -> None:
    t = doc["totals"]
    say("")
    say(f"score {t['earned']} of {t['possible']} (pass mark {t['pass_mark']}); hard gates green {t['gates_green']} of {t['gates_total']}; "
        f"open BLOCK findings {len(t['open_block_findings'])}")
    say("result: " + ("PASS" if t["pass"] else "NOT PASSED"))
    if t["failed_rows"]:
        say("failed rows: " + ", ".join(t["failed_rows"]))
    if t["waiting_on_person"]:
        say("waiting on a person: " + ", ".join(t["waiting_on_person"]))
    red = [g for g, v in t["gates"].items() if not v["green"]]
    if red:
        say("red gates: " + ", ".join(red))


def _nightly(root: Path, doc: dict, offline: bool = False) -> None:
    from datetime import datetime, timezone
    from _lib.atomic import atomic_write_json
    day = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    d = root / "08-audit" / "verify" / day
    d.mkdir(parents=True, exist_ok=True)
    prev = sorted(p for p in (root / "08-audit" / "verify").glob("20??-??-??") if p.name < day)
    last = None
    if prev and (prev[-1] / "score.json").is_file():
        try:
            last = json.loads((prev[-1] / "score.json").read_text(encoding="utf-8"))["totals"]
        except (ValueError, KeyError):
            last = None
    atomic_write_json(d / "score.json", doc)
    src = root / "08-audit" / "acceptance-01" / "scorecard.md"
    if src.is_file():
        shutil.copyfile(src, d / "scorecard.md")
    t = doc["totals"]
    drop = last is not None and (t["earned"] < last["earned"] or t["gates_green"] < last["gates_green"])
    if drop or (not t["pass"] and last is None):
        from ops import alert
        gone = [r for r in (last or {}).get("failed_rows", []) if r not in t["failed_rows"]]
        newly = [r for r in t["failed_rows"] if r not in (last or {}).get("failed_rows", [])]
        msg = (f"ZAB verify {day}: score {t['earned']}/{t['possible']}"
               + (f" (was {last['earned']})" if last else "") + f", gates {t['gates_green']}/{t['gates_total']}"
               + (f", newly failing {','.join(newly[:8])}" if newly else "") + f" | {d / 'scorecard.md'}")
        (d / "alert.txt").write_text(msg + "\n", encoding="utf-8")     # the local record; delivery is the internal ops channel
        if not offline:                                                # --offline never touches the network
            alert.send(msg, key=f"zab-verify-{day}", every=20 * 3600)


def _run(args, root: Path) -> int:
    from verify import runner
    only = [i.upper() for i in args.ids] or None
    name = args.run or "acceptance-01"
    if name != "acceptance-01" and (not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,63}", name) or not (
            (root / "08-audit" / name).is_dir() or (root / "07-outputs" / name).is_dir())):
        print(f"engine verify: unknown run {name!r}; a run is a folder under 08-audit/ or 07-outputs/ (acceptance-01)", file=sys.stderr)
        return 2
    if not args.all and not only:
        print(__doc__)
        return 2
    if args.all and only:
        only = None
    try:
        doc, rc = runner.run_all(root, only=only, offline=args.offline, reader=None, rebuild_db=not args.no_rebuild, name=name)
    except (runner.RunLocked, ValueError) as exc:
        print(f"engine verify: {exc}", file=sys.stderr)
        return 2
    _print_totals(doc)
    if args.json:
        print(json.dumps(doc["totals"], indent=2, sort_keys=True))
    if args.all and not args.run:
        _nightly(root, doc, offline=args.offline)
    return rc


def _decisions(args, root: Path) -> int:
    from verify import decisions
    name = args.run or decisions.ACCEPT
    if args.post_card:
        decisions.refresh(root, offline=True, name=name)
        row = decisions.post_card(root, name=name)
        print(f"card posted to {row['channel']} ts {row['ts']}")
        return 0
    if args.ingest:
        done = decisions.ingest(root, name=name)
        print("recorded: " + (", ".join(done) or "none"))
    if args.record:
        row = decisions.record(root, args.record, channel=args.channel, thread_ts=args.thread_ts, ts=args.ts, name=name)
        print(f"recorded {row['id']} by {row['person']}")
    st = decisions.refresh(root, offline=args.offline, name=name)
    for k, v in st.items():
        print(f"{k:<18} {v['state']:<12} code {v['digest']}  {v['reason']}")
    return 0


def _findings(args, root: Path) -> int:
    from verify import findings
    if args.compile:
        rows = findings.compile_findings(root)
        findings.write(root, rows)
    s = findings.summary(findings.read(root))
    print(json.dumps(s, indent=2, sort_keys=True))
    return 0 if not s["open_block"] else 1


def _index(args, root: Path, check_only: bool) -> int:
    from verify import index, runner
    name = index.ACCEPT if args.run is None else args.run
    try:
        runner.paths(root, name)
    except ValueError as exc:
        print(f"engine verify index: {exc}", file=sys.stderr)
        return 2
    res = index.check(root, name=name) if (check_only or args.check) else index.build(root, phase=2, name=name)
    print(json.dumps({k: v for k, v in res.items() if k != "bad"} | {"bad": res["bad"][:10]}, indent=2, sort_keys=True))
    return 0 if res["ok"] else 1


def _astra(args, root: Path) -> int:
    from verify import astra
    if args.run not in (None, "acceptance-01"):
        print("engine verify astra: only --run acceptance-01 is supported; no verifier outputs were changed", file=sys.stderr)
        return 2
    if args.assemble:
        from verify import index, vrubric
        rows = vrubric.load(root)
        return astra.assemble(root, rows, index.digest_of_outputs(root))
    return astra.run(root, only=args.only or None, parallel=args.parallel)


def _status(root: Path, name: str = "acceptance-01") -> int:
    p = root / "08-audit" / name / "score.json"
    if not p.is_file():
        print(f"no score yet: run `engine verify --run {name} --all`")
        return 1
    doc = json.loads(p.read_text(encoding="utf-8"))
    print(f"run {doc['run_id']} finished {doc['finished_at']}")
    _print_totals(doc)
    return 0 if doc["totals"]["pass"] else 1


def _main(args) -> int:
    root = _root()
    word = args.ids[0] if args.ids and args.ids[0] in WORDS else None
    if word == "decisions":
        return _decisions(args, root)
    if word == "findings":
        return _findings(args, root)
    if word in ("index", "index-check"):
        return _index(args, root, word == "index-check")
    if word == "astra":
        return _astra(args, root)
    if word == "status":
        return _status(root, name=args.run or "acceptance-01")
    if word == "rubric":
        from verify import vrubric
        for r in vrubric.load(root):
            print(f"{r.id:<4} {r.weight or 'gate':>4}  {r.judge}")
        return 0
    return _run(args, root)


def register(parser) -> None:
    parser.add_argument("ids", nargs="*", help="check IDs (B2 HG4) or a word: decisions findings index index-check astra status rubric")
    parser.add_argument("--run", metavar="NAME", help="the acceptance run (acceptance-01)")
    parser.add_argument("--all", action="store_true", help="every row and hard gate")
    parser.add_argument("--json", action="store_true", help="print the totals as JSON")
    parser.add_argument("--offline", action="store_true", help="do not re-read Slack for human records")
    parser.add_argument("--no-rebuild", action="store_true", help="keep data/engine.sqlite as it is (tests)")
    g = parser.add_argument_group("decisions")
    g.add_argument("--ingest", action="store_true", help="record valid human replies from the card thread")
    g.add_argument("--post-card", action="store_true", help="post one card to #agent-inbox")
    g.add_argument("--record", metavar="ID", help="record one reply (needs --channel --thread-ts --ts)")
    g.add_argument("--channel", default="C0CGC45FS2E")
    g.add_argument("--thread-ts")
    g.add_argument("--ts")
    g2 = parser.add_argument_group("findings / index / astra")
    g2.add_argument("--compile", action="store_true", help="findings: rebuild findings.jsonl from the review files")
    g2.add_argument("--check", action="store_true", help="index: only check, do not rebuild")
    g2.add_argument("--only", nargs="*", help="astra: section names")
    g2.add_argument("--assemble", action="store_true", help="astra: rebuild the scorecard from the transcripts")
    g2.add_argument("--parallel", type=int, default=4)
    parser.set_defaults(func=_main)

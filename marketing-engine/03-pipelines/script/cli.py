"""engine script: lint cut sheets, build the week of eight scripts, check a critique file. See PIPELINE.md."""
from __future__ import annotations

import json
import sys
from pathlib import Path

SUMMARY = "write and lint the daily scripts (fact pack, events, hooks, draft, Sol and Carbon critique, lint gate)"


def register(parser) -> None:
    sub = parser.add_subparsers(dest="script_cmd", metavar="<command>")

    p = sub.add_parser("lint", help="lint day-NN.md files (default: the acceptance week); exit 1 on any error")
    p.add_argument("paths", nargs="*", help="script files or a folder; default 07-outputs/acceptance-01/week")
    p.add_argument("--no-critique", action="store_true", help="skip the critique.json check (S14)")
    p.add_argument("--no-events", action="store_true", help="skip the event-id check (S10 against data/events.jsonl)")
    p.add_argument("--json", action="store_true", help="print the full report as JSON")
    p.set_defaults(func=cmd_lint)

    p = sub.add_parser("week", help="run the whole pipeline: mine, plan, hooks, draft, critique, write the week")
    p.add_argument("--out", help="week folder (default 07-outputs/acceptance-01/week)")
    p.add_argument("--fresh", action="store_true", help="ignore the _work cache and call the models again")
    p.add_argument("--rehearsal", action="store_true", help="write rehearsal rows, never live rows")
    p.add_argument("--from", dest="from_date", help="batch start date (default 2026-11-23: Days 1 to 8). A later date builds from that day "
                   "to the next Monday into 07-outputs/acceptance-01/week-dNN, using events no earlier week used; the last batch ends at Day 66")
    p.set_defaults(func=cmd_week)

    p = sub.add_parser("facts", help="print the fact pack the story miner may use")
    p.set_defaults(func=cmd_facts)

    p = sub.add_parser("verify-planted", help="prove the lint fails a planted script (9-word hook, begging ending)")
    p.set_defaults(func=cmd_planted)

    parser.set_defaults(func=lambda a: (parser.print_help(), 2)[1])


def _week(root: Path) -> Path:
    return root / "07-outputs" / "acceptance-01" / "week"


def cmd_lint(args) -> int:
    from _lib import paths
    from script import lint
    root = paths.engine_root()
    targets = [Path(p) for p in args.paths] or [_week(root)]
    kw = {"check_events": not args.no_events, "check_critique_file": not args.no_critique, "root": root}
    reps, week_f = [], []
    for t in targets:
        if t.is_dir():
            r, w = lint.lint_week(t, **kw)
            reps += r
            week_f += w
        else:
            reps.append(lint.lint_file(t, **kw))
    bad = 0
    if args.json:
        print(json.dumps({"reports": [r.as_dict() for r in reps], "week": [f.as_dict() for f in week_f]}, indent=2))
    for r in reps:
        errs = [f for f in r.findings if f.severity == "error"]
        bad += bool(errs)
        if not args.json:
            s = r.stats
            print(f"{'PASS' if r.ok else 'FAIL'} {Path(r.path).name}  pillar={s.get('pillar')} format={s.get('format')} words={s.get('words')} "
                  f"hook_words={s.get('hook_words')} hook_s={s.get('hook_seconds')} ending={s.get('ending_type')}")
            for f in r.findings:
                print(f"   {f.severity} {f.id}: {f.msg}")
    for f in week_f:
        if not args.json:
            print(f"WEEK {f.severity} {f.id}: {f.msg}")
    ok = not bad and not any(f.severity == "error" for f in week_f)
    if not args.json:
        pillars = sorted({r.stats.get("pillar") for r in reps if r.stats.get("pillar")})
        print(f"{len(reps)} scripts, {len(pillars)} pillars {pillars}: {'PASS' if ok else 'FAIL'}")
    return 0 if ok else 1


def cmd_week(args) -> int:
    from datetime import date
    from script import pipeline
    start = None
    if args.from_date:
        try:
            start = date.fromisoformat(args.from_date)
            pipeline.batch_from(start)
        except (ValueError, pipeline.StepError) as exc:
            print(f"script week: --from {args.from_date!r} is not a day of the run (2026-11-23 to 2027-01-27): {exc}", file=sys.stderr)
            return 2
    try:
        doc = pipeline.run(fresh=args.fresh, rehearsal=args.rehearsal, week_dir=Path(args.out) if args.out else None, start=start)
    except (pipeline.StepError, pipeline.lanes.LaneError) as exc:
        print(f"script week failed: {exc}", file=sys.stderr)
        return 1
    for d in doc["days"]:
        print(f"day {d['day']:02d} {d['pillar']:<9} {d['format']:<6} lint={'ok' if d['lint_ok'] else 'FAIL'} hook={d['hook']!r}")
    return 0 if doc["all_lint_ok"] else 1


def cmd_facts(args) -> int:
    from script import corpus
    print(corpus.prompt_block(corpus.build()))
    return 0


PLANTED = """---
day: 2
date: 2026-11-24
pillar: decisions
format: short
target_seconds: 30
event: evt_planted
evidence:
  - https://github.com/ZeroSum-Solutions/zs-agent-business/blob/main/meeting/decisions.md
ending_type: stakes
ending_known: true
---

## Hook
Picture: Devin at the desk.
On-screen text: "Here is why we have no product name yet"
First line: "Here is why we have no product name yet"

## Script
Here is why we have no product name yet. We met on Monday and talked about it for an hour. Devin builds the software. Alex talks to customers. Meagan makes it look right. We wrote down every decision in a shared log so nobody forgets what we agreed. Soft launch is January 14 and the public launch is January 27, so the clock is real. That is the whole story for today and there is more to come.

## Cuts
0:00 Devin. 0:10 the log. 0:25 the calendar.

## On-screen text
0:00 No product name yet
0:20 Soft launch January 14

## Ending
Line: "Like and follow for more of this."

## Caption
Day 2. We have no name yet.

## Check before posting
- Check the dates.

## Shots
Framing: waist up.
Location: the desk at home.
Capture: vertical 9:16, 4K, 30 fps
"""


def cmd_planted(args) -> int:
    from script import lint
    rep = lint.lint_text(PLANTED, rules=lint.load_rules(), claims=lint.load_claims(), brand=lint.load_brand(), known_events=None)
    for f in rep.findings:
        print(f"{f.severity} {f.id}: {f.msg}")
    ids = {f.id for f in rep.findings if f.severity == "error"}
    want = {"S03", "S08", "S09"}
    ok = (not rep.ok) and want <= ids
    print(f"planted script (9-word hook, begging ending): {'FAILED LINT AS REQUIRED' if ok else 'DID NOT FAIL AS REQUIRED'}; needed {sorted(want)}, got {sorted(ids)}")
    return 0 if ok else 1

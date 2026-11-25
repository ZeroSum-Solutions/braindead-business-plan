# calendar

A thin front door so `engine calendar check` works. The work is done by `03-pipelines/plan/` (see `../plan/PIPELINE.md`).
This folder has no `__init__.py`: a Python package named `calendar` would shadow the standard library.

## Steps

| step | tool | inputs | output | owner | approval |
|---|---|---|---|---|---|
| 1 build | `plan/cli.py` build | launch plan, scripts, ZAB keys | `calendar.json`, `calendar.html`, `data/calendar.jsonl` | plan | none |
| 2 check | `plan/cli.py` check | `calendar.json` | PASS or FAIL lines | plan | none |

## Commands

    bin/engine calendar check
    bin/engine calendar build [--no-themes] [--fresh]
    bin/engine calendar html

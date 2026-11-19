# ZS Agent Business: marketing engine

The marketing and video-production system for ZAB (anchor ticket ZAB-68). It takes ideas and footage
and turns them into approved posts, videos, AEO pages and emails. A person approves every public
post, every send to a real person and every new spend (BRIEF.md §6).

Started 2026-11-19. Spec: `01-plan/SPEC.md`. Done check: `01-plan/RUBRIC.md` (pass mark 98/100).

| Folder | What |
|---|---|
| `00-research/` | Video briefs (`video-briefs/`) and tool research: Mousebot, video stack, distribution, intel, local inventory |
| `01-plan/` | Planner briefs and specs (Fable 5.2, GPT-6.2 Astra), merged `SPEC.md`, `RUBRIC.md`, `WORKLIST.json` |
| `02-stack/` | Tool decisions, model routing per step, install and config notes |
| `03-pipelines/` | Runnable pipelines (scripts and CLIs): research, script, cut, render, package, approve, publish, learn |
| `04-agents/` | Agent roles, prompts, skills and schedules |
| `05-brand/` | Voice, visual system, motion tokens, caption styles |
| `06-templates/` | HyperFrames compositions, cover and carousel templates, email and AEO page templates |
| `07-outputs/` | Real example outputs, one folder per run, each with `manifest.json` (inputs, models, job IDs, rights line) |
| `08-audit/` | Multi-model audits, rubric scores, fixes |
| `assets/` | Large media (git-ignored): `raw/`, `generated/`, `renders/`, `stills/`, `audio/`. Index: `assets/INDEX.json` |

Large media stays out of git (ZAB-97 decision: raw footage lives on Devin's drive). Every asset in
`07-outputs/` and `assets/` has an entry in an index with its source, licence and job IDs.

## Index of assets

`assets/INDEX.json` lists every asset by ID and SHA-256, with source, licence and rights note. The
tracked copy is `data/assets.jsonl` (the index file lives in git-ignored shared storage and is
rebuilt from it). `bin/engine assets register|rebuild|verify|find`. Anything in `07-outputs/` is
also listed in its run's `manifest.json`.

## Command line

    bin/engine --help            every built-in and every folder under 03-pipelines
    bin/engine doctor            versions vs 02-stack/versions.lock.json, tone-map, golden diff, data health
    bin/engine test              unit tests of _lib and every pipeline
    bin/engine pipelines lint    each pipeline has cli.py (SUMMARY, register) and PIPELINE.md

Built-ins (from `03-pipelines/_lib/builtin_cli.py`): `db` (rebuild, verify, schema, scan, repair),
`data` (init, append, read, counts), `manifest verify`, `models` (list, audit, call), `assets`,
`budget` (show, check), `scan secrets`, `pipelines`, `test`.

### Pipeline contract

A pipeline is a folder `03-pipelines/<name>/` with:

- `cli.py`: a module-level `SUMMARY = "one line"` and `register(parser)`. `register` adds
  arguments and calls `parser.set_defaults(func=fn)` where `fn(args) -> int` is the exit code.
  `bin/engine` imports it only when that subcommand runs.
- `PIPELINE.md`: one table with columns step, tool, inputs, output, owner, approval.
- `tests/` (optional): `unittest` modules, picked up by `bin/engine test`.

Shared code is `03-pipelines/_lib/`: `data` (Store), `db`, `manifest`, `models`, `runlog`, `budget`,
`assets`, `atomic`, `hashing`, `secrets_scan`, `versions`, `schema`, `paths`. A pipeline imports
it with `from _lib import ...`.

## Data rules

- JSONL files in `data/` are the record, one file per table (24 tables, `data/schema.json`).
  `data/engine.sqlite` is a disposable index: delete it and run `bin/engine db rebuild`.
- One writer at a time (`data/.writer.lock`). Each row is one append plus fsync. A torn last
  record moves to `data/_quarantine/`. A repeated idempotency key writes once.
- Rehearsal rows go in `data/_rehearsal/` and never count in live totals.
- A correction is a new row with `supersedes`. Nothing is edited in place.
- Every run writes `manifest.json` (inputs and outputs with SHA-256, models, prompt versions, tool
  versions, Higgsfield jobs, `ai_generated`, rights block). `bin/engine manifest verify <path>`
  re-hashes everything and fails on one changed byte.
- Models are called only through `_lib/models.py`: subscription CLIs or loopback proxies. The
  billed hosts `api.anthropic.com` and `api.openai.com` are refused. `bin/engine models audit`
  checks every logged call.
- Secrets come from ZS Vault and never appear in files, argv, logs or manifests.
  `bin/engine scan secrets <path>` checks for them.
- Spend: `02-stack/budget.json` holds the caps. A person edits it. `bin/engine budget check`
  says whether a spend is allowed; a new vendor or a passed cap is refused.

Stack and fallbacks: `02-stack/STACK.md`. Platform status: `02-stack/platform-apps.md`.

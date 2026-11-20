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

Assets indexed now (re-check with `bin/engine assets verify`; the verify check fails if this table and `assets/INDEX.json` drift):

| ID | Kind | File | SHA-256 |
|---|---|---|---|
| `ast_1c48c6995b277184b1f0` | audio | `assets/audio/product-bed-25s.m4a` | `c95e9ad903503256fdd82354aba9557af1f2b853f488bca4e54bf39ff295e09f` |
| `ast_207a75b8f21e019de3d1` | footage-edit | `07-outputs/phone-edits/B-56-days-left-v2.mp4` | `c1b63d0a9def38d9ea7c8e72d484d7a04cf81e3d58cd354a58c94905bb677542` |
| `ast_2f240fe9d2a0c9bd0508` | footage-original | `assets/raw/2026-11-19/IMG_0308.MOV` | `32cf4dbcce78a56fbea70d53e7e2532736698134103136020c428e15c0ecf67c` |
| `ast_5c64f958a3f0aaf5347f` | golden-render | `03-pipelines/doctor/golden/golden.mp4` | `7a53bc47f26a96d48f1639d5bb09acf8a0c7ad7ea538e582156f6569f7b58abe` |
| `ast_5f2b41f30070d8ec146e` | footage-edit | `07-outputs/phone-edits/C-hook-15s.mp4` | `aa6ee8a1e7cacf9154cb1ebb0b996e9c1185a16685173f7ac66190836eac51a9` |
| `ast_7501ab0efcc7ac80ed0b` | generative-broll | `assets/generated/broll-01/clip.mp4` | `b692585003dea0588c0cae9a74127bf37fc40757b7c33f1b8375aa4b58f73b74` |
| `ast_77e029a8a95cd43e45de` | footage-edit | `07-outputs/phone-edits/A-take-5.mp4` | `fc4b2328160a6815f8e2cc514d0e3cc793a42605fa40da583a411e551d3b8375` |
| `ast_7e5c44e15011613defda` | rehearsal-proof | `assets/generated/p05-safe-zone-proof.mp4` | `341ed7bef82ccf5ad79c251d03913143d3bcc5c9b7cebda2b628f8c0052d69e6` |
| `ast_90227728ba11b4910660` | footage-original | `assets/raw/2026-11-17/IMG_0286.MOV` | `7596312c8395a72f498e0dc5ca35a7bf8ad4f371517c9fa745b24be4984e0329` |
| `ast_9471a7329c6d29c3ad8d` | footage-original | `assets/raw/2026-11-17/IMG_0285.MOV` | `62fa5ac4c88ed153fa0e6f529a98bd95361bd8c2e8a1a1149713443ef8d9483b` |
| `ast_a9d80192abe2ebb70b15` | rehearsal-proof | `assets/generated/p05-daily-v1/footage/clip.mp4` | `b51e3a6cb33e5953c78ca6e91d9f89b415d05d7e4e643f6e0f70fc461a74dbf5` |
| `ast_ad59885952d0febbe949` | footage-edit | `07-outputs/phone-edits/B-56-days-left-v3.mp4` | `f3c206814066edc234b0fca70488cfffacc3a327b5625e9504661a33577630e9` |
| `ast_c33d681eb6701fa0b0e1` | footage-original | `assets/raw/2026-11-17/IMG_0284.MOV` | `89cb8fa5b3ac1cb92afc8e5e175886722d3389dc31fcde3b3ca47ccb0ba127be` |
| `ast_ce90a145de313775db18` | footage-original | `assets/raw/2026-11-19/IMG_0311.MOV` | `4f06afa0ada330c36fa922f85d5a02e9658d8cec7a4178a24de47a34c8635178` |
| `ast_d0d84c9c64b27eabd82b` | footage-original | `assets/raw/2026-11-19/IMG_0309.MOV` | `05c96ea8bc532c1dcc50ef9bc68d23ea25099ed463c6f5f2ee7dafb70b2a438c` |
| `ast_e7b48c9613a0b900a391` | footage-original | `assets/raw/2026-11-19/IMG_0307.MOV` | `62a8e1f3decac8031a0ea218cc677caee2c87f5b3e4cac237e099efd1d20ac18` |
| `ast_ee04ba367de4ae6ba787` | audio | `assets/audio/product-bed-65s.m4a` | `0e2f4e07b94d813a976d97738d0ba00368258679cc874ce8f59de90691aca1bf` |
| `ast_f2b939e5e11293ec5977` | footage-original | `assets/raw/2026-11-19/IMG_0310.MOV` | `d83376466bbac70cf0e634865e05561991317c92be90227a5b641ba278d85643` |
| `ast_f3dd7cbab35e9d4d174f` | footage-original | `assets/raw/2026-11-19/IMG_0306.MOV` | `105fd0e8cb8571fd242c24a8bdaf37f7c89562670acb32eedb80ec842e3e1906` |
| `ast_fe8a20379facb52537c8` | footage-edit | `07-outputs/phone-edits/B-56-days-left.mp4` | `42a1fc0fd6c18f504be3a0f6faab4ab2ba7288ba232ab9f7b35bcd083bd024b2` |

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

# Review brief: marketing-engine package P01 (Core runtime, data model and doctor)

Root: /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
Spec: 01-plan/SPEC.md. Rubric: 01-plan/RUBRIC.md. Worklist entry: 01-plan/WORKLIST.json (id P01). Nothing is committed; use `git status` and read the files directly.

## Files owned by P01 (paths in WORKLIST.json point at the main checkout; the same files live under the root above)
- bin/ (engine, engine.py)
- 03-pipelines/_lib/ (db, models, paths, manifest, budget, secrets_scan, builtin_cli, assets, runlog, versions, atomic, hashing, data, schema, tests/)
- 03-pipelines/doctor/ (cli.py, checks.py, PIPELINE.md, golden/)
- data/ (24 JSONL tables, schema.json, rehearsal and quarantine folders)
- 02-stack/STACK.md, versions.lock.json, budget.json, platform-apps.md
- README.md, .gitignore, assets/INDEX.json, assets/audio/
(05-brand/ and 06-templates/ belong to other packages: out of scope.)

## done_when
`bin/engine --help` lists every subcommand found under 03-pipelines; `bin/engine doctor` exits 0 and prints versions equal to 02-stack/versions.lock.json plus tone-map support and a hyperframes golden-diff result; a test appends from two concurrent processes with no lost or torn row, quarantines a planted torn record, writes a repeated idempotency key once, and `engine db rebuild` after deleting data/engine.sqlite gives equal row counts; a manifest written by the library re-hashes clean and fails after one byte changes.

## Rubric criteria: A1, A2, A3, A4, HG3, HG4, HG8
- A1 (2): `engine doctor` exits 0, prints versions matching versions.lock.json (HyperFrames 0.9.70, ffmpeg 9.0.2, whisper-cli large-v3-turbo, Higgsfield 1.2.2, claude, codex, agy), reports tone-map support yes/no, runs `hyperframes diff` against a golden render.
- A2 (3): JSONL tables for every SPEC 3.5 table with schema validation. `engine db rebuild` recreates data/engine.sqlite with equal counts. Two concurrent writers: no lost or torn row; planted torn last record quarantined. Repeated idempotency key writes once. Rehearsal rows in data/_rehearsal/ and excluded from live totals.
- A3 (3): Every run folder has manifest.json with run_id, pipeline, input and output SHA-256, models, prompt versions, tool versions, Higgsfield jobs, ai_generated and rights block. Re-hash matches; an edited file fails.
- A4 (2): SPEC 9 folder map exists. README.md and assets/INDEX.json index every asset by ID and SHA-256. .gitignore excludes data/engine.sqlite, assets/raw/, assets/renders/, private anchors folder. STACK.md and 04-agents/ROUTING.md name every tool and model with fallback. (ROUTING.md is P10's: not a P01 defect.)
- HG3: No secrets in repo, manifests, logs, argv records, review pages (key, token, password, card patterns). Full check is P13's.
- HG4: No calls to api.anthropic.com or api.openai.com; every model call on an allow-listed host; ANTHROPIC_API_KEY absent from every child environment.
- HG8: Deleting data/engine.sqlite and `engine db rebuild` gives identical counts.

## Builder claims
58 unit tests pass (`bin/engine test`); `bin/engine doctor` exits 0 (tone-map: no; golden ssim 1); delete-and-rebuild gives equal counts; manifest verify fails after a one-byte change; secrets scan clean. You may run `bin/engine test` and `bin/engine doctor` read-only if the sandbox allows; otherwise read the code.

## What to review
Give BLOCK / WARN / NIT findings on:
1. Correctness: locking (one-writer, cross-process), idempotency, torn-record quarantine, supersede/correct semantics, atomic writes, SQLite rebuild fidelity, manifest hashing and verify, version checks, budget accounting, race conditions, path traversal.
2. Gate safety: no publish path (HG1: no `engine post`, no approve-write, no publish API call or scope), approvals bound to bytes (HG2 foundations), no billed API (adapter host allow-list, env stripping, banned model ids fable-5-1, deepseek-v4-pro, gpt-6-terra, bypass routes such as env proxies or alternate hosts), no secrets (scan patterns, logging of prompts/argv/env, secrets in manifests or runs rows).
3. Test quality: do the tests actually prove the done_when claims (real processes, real torn bytes, real byte flip), or can they pass vacuously? Missing negative tests.
4. Output quality versus the rubric: A1-A4, HG3, HG4, HG8; spec fidelity to SPEC 3.5 tables; honesty of doctor output (does it truly compare versions, does the golden diff actually run).

Output a markdown list. Each item: severity (BLOCK/WARN/NIT), file:line, problem, fix.

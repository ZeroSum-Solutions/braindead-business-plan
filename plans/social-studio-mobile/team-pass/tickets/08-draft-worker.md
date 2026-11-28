# Ticket 08 — Draft worker, queue policy, events, receipt

Tier: **High** (draft worker and durable events), per `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/constraints.md`. Phase 1. Estimate 1.75 d.
Blocked by: 04, 07. Blocks: 09, 10.
Read: §§2, 5 and D1 of `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/05-spec.md`; BUILD-SPEC §§4, 7, 9; `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/04-risk-review.md` fix 3.

## Build
- Job queue in SQLite (`bridge/migrations/0001.sql`, `PRAGMA user_version=1`), serial. A running master is not interrupted; a draft goes next, ahead of any waiting master or refresh. The receipt logs the queue wait.
- Child process per job: ingest, transcribe, align, take choice by score, pauses from word gaps, fillers from `takes.FILLERS`, `build_edl`, caption lines (new code, parity test), `timeline-v1` JSON validated against `bridge/schemas/timeline-v1.json`.
- SSE with `id:` and `Last-Event-ID`; snapshot resync for an expired event.
- Receipt: seconds per stage, slowest stage, cache, aligner, upload and queue wait. Read `auto-edit` `speech_spans` for 2 hours; note differences in `THIRD_PARTY.md`.

## Acceptance (written before code)
- The same job twice makes one draft.
- Under 5 GB free refuses plainly.
- A receipt never stands in for a pass.

## Done check
`python3 -m unittest discover -s bridge/tests -p test_drafts.py` passes; `scripts/verify.sh --tier mac` exits 0. Mac step (no player needed): three uploads of the 60 s fixture on an idle Mac; the median from upload finish to the draft-ready event is logged in the receipt. The Done-tap-to-first-captioned-frame pass is measured in ticket 09, where the player exists.

## Created by this ticket
`test_drafts.py`, the migration and the schema file are created by this ticket.

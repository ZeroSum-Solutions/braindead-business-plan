# Ticket 02 — Repos, engine pin, verify script, synthetic fixtures

Tier: **Medium** (tooling and a fully synthetic fixture; no real speech or footage), per `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/constraints.md`. Phase 0. Estimate 0.5 d.
Blocked by: 01. Blocks: 03, 04, 05.
Read: `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/03-verify.proposal.sh`, `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/03-verification.md`, PLAN §5.1, `/Users/zero-suminc./projects/plant-stager-ios/ios/project.yml` (template).

## Build
- Create `/Users/zero-suminc./projects/social-studio` (git, no remote) and `/Users/zero-suminc./projects/social-studio-engine` (engine worktree per PLAN §5.1).
- `ENGINE_PIN` holds the engine SHA. Reviewed commits on the engine branch only: (a) `02-stack/versions.lock.json` records installed ffmpeg 9.1, ffprobe 9.1 and whisper-cli 1.9.6; (b) `07-outputs/phone-edits/footage-index.json` paths for the nine clips become absolute paths under `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/assets/raw/`; (c) `.gitignore` gains `07-outputs/real-footage*/` so new pack JSON and HTML stay private. The 38 day-01 pack files under `07-outputs/real-footage/day01/` are already tracked upstream; they stay tracked and must not be modified.
- `scripts/verify.sh` from the proposal, plus `--ticket NN` running `checks/NN.sh`. `checks/required.txt` lists the checks that exist so far; each ticket appends its own. A listed check that is missing or skipped fails. `--selftest` runs the guard and keyless steps only.
- `bridge/.venv` (Python 3.12), one placeholder test, `scripts/device_check.sh` (fails unless the phone state is `available`; ticket 09 adds the timed loop), `checks/known-failures.txt` (`test_review_fixes.py:259 test_intact_pack_verifies`).
- Fixtures, fully synthetic: `say` speech over `testsrc2` (`checks/make-fixtures.sh`) gives `/Users/zero-suminc./Library/Application Support/Social Studio/fixtures/sdr60.mov`, kept out of git; a `say` plus `adelay` clip with a negation, a repeated word, a clap and a flash, in git. `checks/fixtures.sha256`. `THIRD_PARTY.md`.

## Acceptance (written before code)
- `--selftest` fails when a `.env` file is planted and passes when removed.
- Scaffold invocation runs no bridge suite.

## Done check
`cd /Users/zero-suminc./projects/social-studio && scripts/verify.sh --selftest` exits 0; `scripts/verify.sh --ticket 02` exits 0 (guard, keyless, pin, engine cut tests against the known failure, simulator build, placeholder test). `git -C /Users/zero-suminc./projects/social-studio-engine status --porcelain --untracked-files=all` and the same in `/Users/zero-suminc./projects/social-studio` print nothing. A python one-liner over `footage-index.json` finds all nine IMG_ originals on disk.

## Created by this ticket
Both repos, `ENGINE_PIN`, `verify.sh`, `checks/*`, `scripts/device_check.sh`, `bridge/.venv` and the fixtures are created by this ticket.

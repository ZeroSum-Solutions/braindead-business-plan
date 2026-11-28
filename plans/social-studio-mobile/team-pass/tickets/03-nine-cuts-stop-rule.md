# Ticket 03 — Rate nine no-model first cuts (stop rule)

Tier: **High** (real footage and real user data, per Addy's ruling (board, 2026-11-28)), per `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/constraints.md`. Phase 0. Estimate 0.25 d.
Blocked by: 02. Blocks: 06.
Read: §2 of `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/05-spec.md`; clips in `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/assets/raw/2026-11-17` and `2026-11-19` (read only).

## Build
- For each clip, N = 1–9, day 5N, in `/Users/zero-suminc./projects/social-studio-engine/marketing-engine`: `bin/engine cut assemble --day 5N --clips <key> --transcript --lane real-footage-ss-p0` (the SDR copy runs here); write `script.json` from the transcript, one line per spoken sentence, into `/Users/zero-suminc./Library/Application Support/Social Studio/p0/scripts/`; `bin/engine cut script '/Users/zero-suminc./Library/Application Support/Social Studio/p0/scripts/5N.json' --day 5N --lane real-footage-ss-p0`; `bin/engine cut run --day 5N --no-model --local-only --lane real-footage-ss-p0`.
- Packs stay in the ignored `07-outputs/real-footage-ss-p0/`. Write `/Users/zero-suminc./Library/Application Support/Social Studio/p0/ratings.md`: nine rows `| clip | seconds | LOVE/LIKE/SKIP |`.
- M1: copy (no symlink) `/Users/zero-suminc./projects/zs-agent-business/marketing-engine/assets/raw/real-footage/day-01` and the day-01 render folder into the engine worktree, then `bin/engine cut studio --day 01 --lane real-footage` for the 10-minute side-by-side. If `cut studio` changes a tracked day-01 file, restore it with `git checkout -- 07-outputs/real-footage/day01` after the feel test.
- Write the last line: `GO` or `STOP` (most SKIP).

## Acceptance (written before code)
- Nine packs exist; none from a model call.
- No private artifact is visible to git.

## Done check
`for d in 51 52 53 54 55 56 57 58 59; do bin/engine cut status --day $d --lane real-footage-ss-p0; done` shows a version for each and no lane error; `bin/engine cut status --day 01 --lane real-footage` prints no error and `ls 07-outputs/real-footage/day01` lists both `v1` and `v2`; `git diff --quiet -- 07-outputs/real-footage/day01` exits 0; `git status --porcelain --untracked-files=all -- . ':(exclude)marketing-engine/data'` is empty in `/Users/zero-suminc./projects/social-studio-engine` (`cut run` appends to the tracked `data/runs.jsonl`) and plain `git status --porcelain --untracked-files=all` is empty in `/Users/zero-suminc./projects/social-studio`; `grep -c -E '\| (LOVE|LIKE|SKIP) \|' '/Users/zero-suminc./Library/Application Support/Social Studio/p0/ratings.md'` = 9; the last line reads `GO` or `STOP`. Owner step: rate (30 min), M1 (10 min). On `STOP` post a comment; do not start ticket 06.

## Created by this ticket
`/Users/zero-suminc./Library/Application Support/Social Studio/p0/` is created by this ticket.

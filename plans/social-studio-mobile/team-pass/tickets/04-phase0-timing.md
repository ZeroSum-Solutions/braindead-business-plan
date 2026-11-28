# Ticket 04 — Phase 0 timing script with exit codes

Tier: **Medium** (synthetic clip timing, engine import, fixture replay (no real footage)), per `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/constraints.md`. Phase 0. Estimate 0.5 d.
Blocked by: 02. Blocks: 06, 08.
Read: §4 L14, A3 and §5 of `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/05-spec.md`; BUILD-SPEC §10.

## Build
- Create `bridge/scripts/phase0.py` with an optional `--fixture <path>` (default `sdr60.mov`), as `verify.sh --tier mac` calls it. Each engine step runs in a child process (`uv run --no-project --python 3.12 python -m …`) with `ZS_CUT_LANE` and `ZS_ENGINE_ROOT` set only there.
- Fixture day 70 in lane `real-footage-ss-p0`: `bin/engine cut swap-footage <sdr60.mov> --day 70 --script <fixture script.json> --lane real-footage-ss-p0`, then `cut run --day 70 --no-model --local-only --lane real-footage-ss-p0`. Log cold, warm and busy runs (busy = a master running; the draft waits, then goes next), cache hit, aligner, upload and queue-wait seconds, and the slowest stage.
- L1 round trip: `cut studio --day 70`, `cut where --day 70 --at 5-8`, `cut studio-apply --day 70 --dry-run`, each with `--lane real-footage-ss-p0`. Compare with the fixture EDL.
- Pad regression: `bin/engine cut replay --day 70 --lane real-footage-ss-p0` matches; PRE_ROLL 0.25 and LINE_PAD 0.12 unchanged.
- Exit non-zero when a warm step exceeds 30 s, a master exceeds 5 min, the live-tree hash (ignored files included) changes after a draft and a master, or a step is missing.

## Acceptance (written before code)
- One number per step.
- A missing fixture exits non-zero.

## Done check
`cd /Users/zero-suminc./projects/social-studio && bridge/.venv/bin/python bridge/scripts/phase0.py; echo $?` prints 0 and the table; `scripts/verify.sh --tier mac` exits 0.

## Created by this ticket
`bridge/scripts/phase0.py` and `checks/04.sh` are created by this ticket. The `cut` commands exist in `cut/cli.py`.

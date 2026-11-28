# Ticket 15 — Edit-diff distiller and day-1 baseline replay

Tier: **High** (real Learn overrides, input provenance), per `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/constraints.md`. Phase 5. Estimate 1.25 d.
Blocked by: 14. Blocks: 16, 17.
Read: R2, R3, K1 and §5 gate in `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/05-spec.md`; PLAN §9.

## Build
- Gate to build the automatic move: Devin's real log meets the pass line (2 of 3 real videos). Once built, each setting follows the cadence rule: same diff in 3 of the last 4 videos, median of finals, one-frame deadband, `overrides.json`. If the gate is unmet the card says "not enough repeats yet".
- Day-1 baseline: `bin/engine cut replay --day 01 --lane real-footage`. Proof rows: `bin/engine learn review --rehearsal --no-record --out '/Users/zero-suminc./Library/Application Support/Social Studio/learn-proof'`.
- Read endpoint `GET /v1/learn/summary` (created by this ticket): read-only rows for the Learn charts, each row labelled real or SIMULATED. Ticket 17 reads only this.
- Training replays and simulated metrics never change evaluation counts or weights. With no disjoint holdout the card shows insufficient evidence.

## Acceptance (written before code)
- Holdout uses disjoint source IDs; the evaluation count shows.

## Done check
`python3 -m unittest discover -s bridge/tests -p test_distill.py` passes (gate and cadence cases apart, and the read endpoint returns labelled rows and accepts no writes); the day-1 replay equals the baseline EDL; `git -C /Users/zero-suminc./projects/social-studio-engine status --porcelain --untracked-files=all -- . ':(exclude)marketing-engine/data'` is empty after the learn run (`learn review` appends to the tracked `data/_rehearsal/runs.jsonl`).

## Created by this ticket
`test_distill.py`, `overrides.json` and the read endpoint `GET /v1/learn/summary` are created by this ticket.

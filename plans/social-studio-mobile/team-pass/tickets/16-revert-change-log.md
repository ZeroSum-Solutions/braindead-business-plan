# Ticket 16 — Revert, change log, freeze

Tier: **High** (mutation and revert of real overrides), per `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/constraints.md`. Phase 5. Estimate 0.75 d.
Blocked by: 15. Blocks: none.
Read: PLAN §9.2; `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/05-spec.md` §5.

## Build
- Change log lists each automatic change with before and after. Revert restores the value and freezes that setting.
- A reverted setting is not moved again until Devin unfreezes it.

## Acceptance (written before code)
- Revert is one tap and survives relaunch.

## Done check
`python3 -m unittest discover -s bridge/tests -p test_distill.py` includes the revert cases and passes. Device step: revert a change, relaunch, the value and the freeze remain.

## Created by this ticket
Revert and the change log view are created by this ticket.

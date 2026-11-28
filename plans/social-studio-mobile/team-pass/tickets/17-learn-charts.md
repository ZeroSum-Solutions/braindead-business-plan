# Ticket 17 — Learn tab with two charts (fixture UI)

Tier: **Medium** (read-only charts behind the reviewed endpoint of ticket 15), per `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/constraints.md`. Phase 5. Estimate 0.5 d.
Blocked by: 15, 16. Blocks: none.
Read: PLAN §8.6; `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/constraints.md` (accessibility).

## Build
- Two read-only charts from `/Users/zero-suminc./projects/social-studio-engine/marketing-engine/data/_rehearsal` rows, drawn through ticket 15's reviewed read endpoint only; each has a text alternative.
- The "What you fixed" strip links to the change log.

## Acceptance (written before code)
- Largest Dynamic Type does not clip a chart label.

## Done check
`scripts/verify.sh` exits 0; device step: open Learn with VoiceOver on, each chart reads its summary.

## Created by this ticket
The Learn tab is created by this ticket.

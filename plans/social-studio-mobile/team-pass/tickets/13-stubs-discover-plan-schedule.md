# Ticket 13 — Read-only Discover, Plan, Schedule stubs (fixture UI)

Tier: **Medium** (fixture UI behind existing reviewed interfaces; no real script, post or log access), per `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/constraints.md`. Phase 3. Estimate 1.5 d.
Blocked by: 09. Blocks: none.
Read: D4 in `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/05-spec.md`; PLAN §8.2, §8.5.

## Build
- Discover lists rows from `/Users/zero-suminc./projects/social-studio-engine/marketing-engine/data/_rehearsal/hooks.jsonl` and `outliers.jsonl`, served read-only. Plan and Schedule show `scripts.jsonl` and `posts.jsonl` from the same folder (synthetic rows), never the real script store or feed.
- "Turn into script" passes text to the script step of ticket 07 through its existing interface; this ticket adds no storage path.
- No refresh, no Rising, no campaigns.

## Acceptance (written before code)
- No screen writes a row.

## Done check
`scripts/verify.sh` exits 0; device step: Discover shows rows, "Turn into script" opens the script step with text.

## Created by this ticket
The three screens and their read-only endpoints are created by this ticket.

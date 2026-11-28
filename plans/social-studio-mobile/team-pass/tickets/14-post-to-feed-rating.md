# Ticket 14 — Post to local feed and rating

Tier: **High** (approval snapshot, feed pinning, rating writes), per `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/constraints.md`. Phase 4. Estimate 1 d.
Blocked by: 11, 12. Blocks: 15.
Read: A4 and L12 in `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/05-spec.md`; BUILD-SPEC §8.

## Build
- Post resolves a snapshot on the bridge: source, revision bytes, exact caption, simulated destination, hashed with `gate/envelope.py` `digest()`. Fixed test vector. No demo screen.
- Swipe player in a local feed; ratings LOVE, LIKE, SKIP are written.
- A changed caption, media or destination needs a fresh Post. A failed-QC master stays out of defaults.

## Acceptance (written before code)
- The phone's `video_sha256` is never trusted.
- Nothing leaves the Mac.

## Done check
`python3 -m unittest discover -s bridge/tests -p test_approval.py` passes, including a lost response with a retry (one snapshot) and three separate cases, a changed caption, changed media and a changed destination, each of which leaves the old snapshot unchanged and requires a fresh Post. Device step: Post, then render a master; the feed still plays the posted bytes; rate one LOVE. Rehearsal: use the clap/flash clip to Post a failed-QC master (one extra run, 10 min).

## Created by this ticket
`test_approval.py` and the feed are created by this ticket.

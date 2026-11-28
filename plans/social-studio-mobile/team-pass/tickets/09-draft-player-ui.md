# Ticket 09 — Draft player, progress, accessible controls, device loop

Tier: **High** (the timed 60 s gate runs on three real takes; the rest is UI on fixtures, caption painter, progress, accessibility), per `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/constraints.md`. Phase 1. Estimate 1 d.
Blocked by: 08. Blocks: 10, 13.
Read: `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/constraints.md` (accessibility); `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/04-risk-review.md` fix 3.

## Build
- Caption painter reads the bridge's line breaks and schedule; parity test against the fixture, identical line breaks in both painters, phone, proxy and master within one frame.
- Progress UI from SSE; reopening shows the draft that finished while away, also with an expired event cursor.
- Read-only brand and fixture screen. VoiceOver and the largest Dynamic Type reach Done, Retry, Play.
- Extend `scripts/device_check.sh` with the timed Done-to-playback loop (cold, warm, busy).

## Acceptance (written before code)
- Painter output matches the bridge schedule frame for frame on the fixture.

## Done check
`scripts/verify.sh --tier device` exits 0 (full device verification starts here). Timed step: three fresh 60 s takes on an idle Mac; the median from Done tap to first captioned frame is under 60 s. If not, the ticket is not done: post the figure and the idle-Mac target to Devin. Device step: kill the app during a draft, reopen with an expired cursor, one playable draft appears; VoiceOver reaches Done and Retry at the largest size. No notification is claimed without its own device proof.

## Created by this ticket
The player, painter, progress views and `checks/09.sh` are created by this ticket.

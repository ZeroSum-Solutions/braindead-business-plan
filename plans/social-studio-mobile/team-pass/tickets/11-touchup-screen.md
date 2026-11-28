# Ticket 11 — Touch-up screen, pause and filler list

Tier: **High** (real timeline writes on user media), per `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/constraints.md`. Phase 2. Estimate 1.25 d.
Blocked by: 10. Blocks: none.
Read: A5 and S1 in `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/05-spec.md`; PLAN §§6.3, 8.4.

## Build
- Thumb actions from PLAN §6.3 write ops through ticket 10.
- Pause and filler list (4 pauses, 2 fillers from `takes.FILLERS`): one tap restores each.
- Every proposed cut is checked against the final snapped EDL, whole sentence included, with adjacent words.
- A "What you fixed" strip; VoiceOver reaches every action.

## Acceptance (written before code)
- A cut that would drop a negation or clip a neighbouring word fails whole; no partial write.

## Done check
`python3 -m unittest discover -s bridge/tests -p test_policy.py` passes (negation case reuses `cut/tests/test_asked_cut.py:53`). Device step: remove a pause, restore it, undo, redo; the strip lists the fixes.

## Created by this ticket
`test_policy.py` and the Touch-up screen are created by this ticket.

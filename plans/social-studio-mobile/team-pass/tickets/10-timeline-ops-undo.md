# Ticket 10 — Timeline ops, undo and redo, fix log

Tier: **High** (real timeline writes, undo/redo), per `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/constraints.md`. Phase 2. Estimate 1.5 d.
Blocked by: 08, 09. Blocks: 11, 12.
Read: A4 and L8 in `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/05-spec.md`; BUILD-SPEC §5; `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/04-risk-review.md` fix 4.

## Build
- Op batches with IDs and `base_rev`; a stale head is rejected. Batch, head and receipt commit together; an identical retry returns the first receipt; `ops.jsonl` is an export.
- Undo, redo, final, with `client_id`. `set_pad` needs a `build_edl` pad argument: add it on a branch in `/Users/zero-suminc./projects/social-studio-engine`, update `ENGINE_PIN`, test after the change.
- Every fix kind is appended to `fixes.jsonl` (M3). Force-quit mid-edit: relaunch gives the same timeline, undo stack and playhead.

## Acceptance (written before code)
- A lost response and a retry apply once.
- Changed reuse of an ID, an invalid batch and a stale batch write nothing.
- Undo restores the exact timeline content.

## Done check
`python3 -m unittest discover -s bridge/tests -p test_revisions.py` passes; `bin/engine cut replay --day 70 --lane real-footage-ss-p0` matches; `bin/engine test --only pipelines/cut` fails only the listed known failure. Device step: edit, force-quit, relaunch, same state.

## Created by this ticket
`test_revisions.py`, `fixes.jsonl` and the pad argument are created by this ticket.

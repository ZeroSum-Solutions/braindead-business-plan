# Ticket 07 — Photos picker, resumable upload, script step, Film lines

Tier: **High** (real data capture, project store, uploads and resume), per `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/constraints.md`. Phase 1. Estimate 1.25 d.
Blocked by: 06. Blocks: 08.
Read: A2, A3 in `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/05-spec.md`; BUILD-SPEC §3; `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/04-risk-review.md` fix 2.

## Build
- Photos picker first, then Film. Each line and take is written to disk before the next shows; one tap goes back a line. A rejected recording is kept, with the line to refilm.
- Script step: lines typed or pasted, saved in the project store.
- `bridge/migrations/0001.sql` (`projects`, `uploads`, `jobs`; `PRAGMA user_version=1`) is created here. Resumable upload: durable offsets, 8 MB PATCH, 1 GB per upload, 20 GB staging, 5 GB free-space floor, idempotent finish and enqueue, server-owned paths under `~/Library/Application Support/Social Studio/uploads/<upload_id>`.
- `checks/make-250mb.sh` loops the fixture to 250 MB; kept out of git. Its hash goes in a separate `checks/250mb.sha256`, never in `checks/fixtures.sha256`.

## Acceptance (written before code)
- Matching bytes make one source and one job.
- Mismatched retransmission, invalid media, wrong project and low disk make no runnable source.

## Done check
`python3 -m unittest discover -s bridge/tests -p test_upload.py` passes, with overlapping retries and an interrupt between commit and enqueue. Device step: lock the iPhone mid-upload of the 250 MB file, reattach before resuming, finish; sha256 matches `checks/fixtures.sha256`. Owner step: about 10 min.

## Created by this ticket
`test_upload.py`, `bridge/migrations/0001.sql`, `checks/make-250mb.sh` and the picker and Film screens are created by this ticket.

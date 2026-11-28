# Ticket 12 — Reel proposals and master with QC

Tier: **High** (Reel proposals, master storage and QC), per `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/constraints.md`. Phase 2. Estimate 1.25 d.
Blocked by: 10. Blocks: 14.
Read: A1, A3, A4 in `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/05-spec.md`; BUILD-SPEC §6; `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/marketing-engine/03-pipelines/intel/judge.py` lines 90–111 (pattern).

## Build
- Reel messages with typed fields and no tool authority. A model call (subscription lane only, never `api.anthropic.com`) carries typed fields only: op kinds, counts, seconds. No transcript text, no media.
- Master job (HyperFrames), `qc` as `{check, ok}` list reported apart from playback; a failed-QC master is labelled and never the default.
- Phone-export fallback, timed through transfer, loudness and QC.

## Acceptance (written before code)
- Master under 5 minutes on the fixture.
- No private payload reaches a provider call, a log or Git.

## Done check
`python3 -m unittest discover -s bridge/tests -p test_master.py` passes; `bridge/.venv/bin/python bridge/scripts/phase0.py` exits 0 with the master and fallback times and an unchanged live-tree hash after a draft and a master. Device step: the master plays; a forced QC failure shows the label. Devin films the three real videos only after tickets 11 and 12 are both done.

## Created by this ticket
`test_master.py` and the Reel endpoints are created by this ticket.

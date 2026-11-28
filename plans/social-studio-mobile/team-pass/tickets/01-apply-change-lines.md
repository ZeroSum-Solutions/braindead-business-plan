# Ticket 01 — Apply the change lines to PLAN.md and BUILD-SPEC.md

Tier: **Low** (docs, no runtime change), per `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/constraints.md`. Phase 0. Estimate 0.25 d.
Blocked by: none (starts after G2). Blocks: 02.
Read: §4 of `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/05-spec.md`; targets `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/PLAN.md` and `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/BUILD-SPEC.md`.

## Build
- Apply every change line R1–R6, S1–S4, K1–K5, L1–L16, A1–A5, D1–D4 exactly as written. Edit only those two files and `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile/team-pass/change-log.md`.
- `change-log.md` has one row per ID: file, line before, line after.
- One commit on the worktree branch. No push.

## Acceptance (written before code)
- Each change ID appears once in `change-log.md`.
- No other file changes.

## Done check
In `/Users/zero-suminc./projects/zs-agent-business-wt/social-studio-team-pass/plans/social-studio-mobile`: `grep -c 'tail908c18' BUILD-SPEC.md` ≥ 1; `grep -c 'media-signing key' BUILD-SPEC.md` ≥ 1; `grep -c '16 to 19 s' PLAN.md` ≥ 1; `grep -c 'If most are SKIP' PLAN.md` ≥ 1; `grep -c 'raw-source-v1' BUILD-SPEC.md` ≥ 1; `grep -c 'takes.FILLERS' PLAN.md` ≥ 1; `grep -c 'never Funnel' PLAN.md` ≥ 1; `git diff --stat HEAD~1` lists only PLAN.md, BUILD-SPEC.md and change-log.md.

## Created by this ticket
`change-log.md` is created by this ticket.

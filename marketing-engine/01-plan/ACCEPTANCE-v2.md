# Acceptance v2 — frozen definition

Source: audit 2026-11-19, action 12
(`/Users/zero-suminc./Inbox/notes/zs-agent-business/2026-11/2026-11-19-zs-agent-business-sol-audit-videos-vs-engine.md`).
Frozen on 2026-11-20. This file replaces score-chasing. The 100-point rubric (`01-plan/RUBRIC.md`) stays a
diagnostic. A rubric score (98/100 or any other) is NOT the acceptance bar. Acceptance passes only when every
criterion A1 to A9 below passes on one revision, with the evidence named in each row.

Do not change a criterion to make it pass. A change to this file needs a decision from Devin
(`plane/decide.sh ZAB-68 "..."`), and the change is a new version (ACCEPTANCE-v3.md), not an edit.

## Criteria

| ID | Criterion | Passes when | Evidence (where to measure) |
|---|---|---|---|
| A1 | Fixed revision | One commit SHA on `zab-68-marketing-engine`. `git status --porcelain` is empty at that SHA (outside ignored paths). Every other row is measured at that SHA. | `git rev-parse HEAD`, `git status --porcelain \| wc -l` = 0 |
| A2 | Frozen input snapshot | The learning package is built from a snapshot, not the live store. `learn build` copies its inputs under the writer lock into `<out>/input-snapshot/`, cuts each JSONL at its last complete row, and the manifest hashes only those copies. `learn snapshot-check` prints `SNAPSHOT PASS`: the manifest verifies, and each live append-only file still starts with the frozen bytes (`unchanged` or `appended`, never `rewritten` or `missing`). | `bin/engine learn build --rehearsal`, then `bin/engine learn snapshot-check --rehearsal --json`; `07-outputs/acceptance-01/learning/input-snapshot.json` (`cutoff_at`) |
| A3 | No unresolved critical findings | In `08-audit/findings.jsonl`, taking the last row per `id`: zero BLOCK rows with status `open` or `tracked`. A `tracked` BLOCK counts as unresolved. A fix counts only with a test or a check that proves it. Changed check files have a Sol review on record (no "CODE gate: changed since its Sol review" blocker). | the query in `08-audit/acceptance-02/result.md` ("Reproduce"); `bin/engine verify <ID> --offline --json` blockers |
| A4 | Completed MausBot job | A MausBot job made the real cut end to end: state `completed`, every node `completed` (a failed node is a fail, even when a later node did its work), a final export with `job.json`, the cut manifest, the QC report and the rights line. | `07-outputs/mausbot-job-01/final-export/job.json`; `07-outputs/mausbot-job-01/README.md` |
| A5 | Unattended repeat | A registered MausBot routine fires on its own schedule (not a `--run` trigger and not an operator prompt), completes, and leaves a receipt. Nobody types in the job thread between start and finish. | `~/.openmausbot/routines.json` (`last_run_at`, trigger kind); the routine's receipt in `07-outputs/` or the routine log |
| A6 | First cut in 25 min or less | `first_cut_ready_at − job_created_at` ≤ 25 min 00 s. `job_created_at` is `job.json.since` (epoch ms). `first_cut_ready_at` is `created_at` of the first cut manifest (v1) that passes the cut's own checks. Failed attempts count inside the time; they are not reset. | `final-export/job.json` (`since`); `07-outputs/mausbot-job-01/final-export/revisions/v1-manifest.json` (`created_at`) |
| A7 | Human work 20 min or less | Sum of recorded human work for the job ≤ 20 min 00 s. Human work = the time a person spends on the job: the revision note, approvals, person checks, watching the cut. It is measured from recorded timestamps only: each human turn has a start (`opened_at`, the card or file was shown) and an end (`answered_at`, the reply was recorded). A turn with no start time counts as unmeasured, and the criterion then fails as "not measurable". Operator-agent turns ("Devin's session") are not human work, but each operator intervention that changes engine code during the job fails A5 and A8 for that job. | the human-turn log in the job export (to be added: `human_turns.jsonl` with `opened_at`, `answered_at`, `who`, `what`) |
| A8 | Repeatable without code changes | The job ran on the A1 revision with no engine code change during the job. | `git log` between job start and end; job thread |
| A9 | No new spend | No paid call during the job and the repeat: Higgsfield 0 credits, no billed api.anthropic.com or api.openai.com, metered vendors only from `~/.claude/billing-lanes.md` and only with Devin's approval for new spend. | job export cost record; `data/runs.jsonl` cost fields |

### Tella / Sizzle comparison (optional, rule only)

A comparison with Tella or Sizzle counts only when both sides use the same footage, the same revision note, an
elapsed-time record for each side, a cost record for each side, and a person's preference recorded blind. A
comparison that needs a paid plan is new spend and needs Devin's approval first. No comparison exists today.

## Human-only items

Agents cannot do these. Acceptance cannot pass without them.

1. Written consent from Meagan and Alex for their faces and voices in the footage.
2. The six person checks in QC: `hook.first_frame`, `rules.other_business`, `rules.consent`, `rules.staged`,
   `rules.ai_person`, `sensitive.human_tick`.
3. Confirm the posting account (`@zsagent`) and the posting window.
4. Approve the exact final bytes: reply `approve <digest>` in the card thread in #agent-inbox.
5. The H2 Monday read: read `monday.md` and record the verdict in `human-H2.md`.
6. Watch the final cut on a physical phone, with sound (the phone checks in QC).
7. Record the time spent on items 2, 4, 5 and 6 (A7 needs `opened_at` and `answered_at`).

Agent-side but not done by this change: a Sol review of the changed `08-audit/checks/H2.py`, so the H2 code gate
clears (A3).

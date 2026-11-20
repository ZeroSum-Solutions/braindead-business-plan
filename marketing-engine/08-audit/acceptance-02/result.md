# Acceptance 02 — result against ACCEPTANCE-v2

Measured 2026-11-20 at about 11:10 UTC against
`/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/01-plan/ACCEPTANCE-v2.md`.
Job measured: MausBot job 01, thread `acfaac9d-e905-40ed-8e56-d6db4c4a0854`.

**Verdict: FAIL.** 2 of 9 criteria pass (A2, A9). The 98/100 rubric score does not change this.

| ID | Criterion | Result | Measured |
|---|---|---|---|
| A1 | Fixed revision | FAIL | HEAD `fffa41fc0fae6f8be2d5191e819a2a51780a7b7d`, 878 dirty paths. The orchestrator commit fixes the SHA; re-measure there. |
| A2 | Frozen input snapshot | PASS | `learn snapshot-check --rehearsal`: `SNAPSHOT PASS`, manifest verifies (23 files), 14 frozen files, cutoff `2026-11-20T11:05:32Z`, all `unchanged`. The old package failed the same check (sha256 mismatch on `data/scripts.jsonl`: stored 498603 B, live 732640 B; and on `data/judgements.jsonl`). |
| A3 | No unresolved critical findings | FAIL | Last row per id in `08-audit/findings.jsonl` (641 rows, 617 ids): BLOCK open 4 (P05-B4, P13-HGb-9.3, P13-find-source-binding, P13S-B5), BLOCK tracked 3 (P03-B5, P03-B6, P04-B7). WARN open 1, partial 4. H2 has a CODE-gate blocker: `08-audit/checks/H2.py` changed since its Sol review (record 144d8701e720, now 0b7b94816300). |
| A4 | Completed MausBot job | FAIL | Job state `completed`, but 1 of 31 nodes failed: Video Editor `84dee1e4`, `provider_error` at 08:09:01 UTC. Reason line: "Marketing Chief finished; 1 teammate task did not complete (Video Editor)". Final QC v2: 42/52 required checks pass, QC FAIL, 6 checks need a person. |
| A5 | Unattended repeat | FAIL | 7 ZAB routines registered (6 enabled, Metric capture disabled). `last_run_at` is empty on all of them: zero scheduled firings. Only manual `--run` triggers of Day-end report (07:03, 07:05, 07:07 UTC). First scheduled firing: Daily brief at 2026-11-20T14:30Z. The metric due-check (launchd, 30 min) logged 7 quiet runs 07:03–10:50 UTC (0 HTTP, 0 model calls); the 09:03 run is missing. |
| A6 | First cut ≤ 25 min | FAIL | Job start 08:02:53Z (`job.json.since` 1795161773000). v1 cut manifest `created_at` 09:08:27Z. **65 min 34 s** (target 25 min). Five failed v1 attempts first (08:12:09, 08:18:45, 08:20:21, 08:23:27, 08:27:08). The good v1 run alone took 34 min 23 s (08:34:04–09:08:27). v2 revise: 3 failed attempts, then 10:34:33–10:46:37, `wall_s` 724.1 against a 600 s limit (`within_limit: false`). Job span 08:02:53–10:57:02 (2 h 54 min). |
| A7 | Human work ≤ 20 min | FAIL (not measurable) | One direct human input: Devin's revision note ("tighten the opening to under 3 s and end on the question card"), relayed at about 10:20:28Z. No `opened_at` is recorded, so its duration is unknown. The 6 person checks, the approval and the phone check are not done, so their time is not recorded either. The job export has no human-turn log. |
| A8 | No code changes during the job | FAIL | 7 root prompts: 1 start plus 6 operator-agent interventions (08:11:27, 08:16:50, 09:19:05, 10:20:28, 10:35:14, 10:48:29). Several changed engine code to unblock the cut. |
| A9 | No new spend | PASS | No paid call during the job: Higgsfield 0 credits, no billed Anthropic or OpenAI API calls. |

Tella / Sizzle comparison: none exists. No same-footage, same-note run on either tool.

Approval state: v2 digest `9e672a6a83ac…`, no approval and no card posted; v1 superseded.

## What this change did (A2)

- `03-pipelines/learn/snapshot.py` (new): copies the inputs under the writer lock into `<out>/input-snapshot/`,
  cuts each JSONL at the last complete row, writes `input-snapshot.json`; `check_live()` reports
  `unchanged`, `appended`, `rewritten`, `missing` or `snapshot-altered`.
- `03-pipelines/learn/cli.py`: `learn build` builds the review, dashboard, spot check, H1 and H2 from the snapshot;
  the manifest hashes only snapshot copies; new `learn snapshot-check`.
- `03-pipelines/learn/tests/test_snapshot.py` (new): 7 tests.
- `08-audit/checks/H2.py`: reads the package's snapshot, and adds a part that fails when there is no snapshot
  record, the manifest does not verify, or a live file was rewritten. This makes H2 stricter.
- Rebuilt `07-outputs/acceptance-01/learning/` on the real rehearsal data (no `--now`). `monday.md` text is the
  same except timestamps. No new rehearsal review or experiment rows were written.
- Side effect: `bin/engine verify H2` rewrote `08-audit/acceptance-01/checks/H2.json` and 5 digests in
  `08-audit/acceptance-01/decisions.jsonl` (the learning files' hashes changed, so the pending-approval digests
  changed).

## Reproduce

```sh
cd /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
git rev-parse HEAD; git status --porcelain | wc -l                         # A1
bin/engine learn snapshot-check --rehearsal                                 # A2
python3 -c "import json,collections as c;L={};[L.__setitem__(r.get('id'),r) for r in map(json.loads,filter(str.strip,open('08-audit/findings.jsonl')))];print(sorted((k,r['status']) for k,r in L.items() if r.get('severity')=='BLOCK' and r.get('status') in('open','tracked')))"   # A3
python3 -c "import json;print(json.load(open('07-outputs/mausbot-job-01/final-export/job.json'))['reason'])"   # A4
python3 -c "import json;[print(x['name'],x.get('lastRunAt'),x.get('nextRunAt')) for x in json.load(open('/Users/zero-suminc./.openmausbot/routines.json'))['routines']]"   # A5
grep -o '"created_at": *"[^"]*"' 07-outputs/mausbot-job-01/final-export/revisions/v1-manifest.json   # A6, minus job.json since
bin/engine test --only learn
```

## Next to pass

1. Commit, then re-measure A1 on that SHA (orchestrator).
2. Sol review of `08-audit/checks/H2.py`; close or fix the 7 BLOCK rows (P11R-B2 and P11R-B3 already have fixes and
   tests and are no longer open).
3. Make the Video Editor provider error and the failed cut attempts not happen, so job 02 runs with no operator
   code change (A4, A8).
4. Add a human-turn log (`opened_at`, `answered_at`) to the job export (A7).
5. Let the 14:30Z Daily brief fire, then run job 02 from a routine, and measure A5 to A7 again.

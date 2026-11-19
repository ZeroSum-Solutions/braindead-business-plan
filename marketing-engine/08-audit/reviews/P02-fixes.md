# P02 review fixes (Sol review, 8 BLOCK and 9 WARN)

All 17 findings checked against the code. All 17 are real. None were false. Regression tests for each live in
`08-audit/gate-tests/fixes/test_p02_review_fixes.py` (42 tests); two existing tests were also corrected.

Cross-package note: one edit outside P02. `03-pipelines/_lib/envsafe.py` (P01) `_SECRET_NAME` now also matches
`TOKEN` and `KEY` as name words, `REFRESH`, `BEARER` and `CREDENTIAL`. `models.py` still keeps
`CLAUDE_CODE_OAUTH_TOKEN` through `keep_env`. The P01 suite was re-run: no new failure.

| Finding | Verdict | Fix | Evidence |
|---|---|---|---|
| B-1 core.py:94 rejection edited into approval | Real | `core._evaluate` checks recorded decision is `approve`, expiry present and inside the window, and audit verb and expiry match. `ledger.cross_check` names verb mismatch, missing expiry and root-status mismatch. Live verifier requires the reply text `approve <short>`. | `F01_RejectionCannotBecomeApproval` (3 tests) |
| B-2 core.py:109 consume skips live check | Real | On the live store `authorize` ignores injected people and verifier and always runs the live check when consuming. Rehearsal may still inject. | `F02_LiveConsumeAlwaysVerifies` (3 tests) |
| B-3 core.py:125 execution skips chain and cross-check | Real | `authorize` runs `verify_audit_chain` and `cross_check` first and refuses on any problem. | `F03_ExecutionVerifiesTheStores` (3 tests) |
| B-4 carriers.py:66 later revoke or reject ignored | Real | `verify_slack_evidence` scans later human replies in the thread for `revoke` or `reject` of this digest and refuses. Bot-authored text and other digests do not count. | `F04_LaterRevokeStopsExecution` (5 tests) |
| B-5 sinks.py:96 bypass and no binding | Real | `require_approval` removed. `_receipt_ok` binds action, envelope digest, destination, gate, target and registration to the consumed approval. | `F05_SinkBindsToTheApproval` (5 tests) |
| B-6 test_b1:154 skip hides failure | Real | Envsafe widened (see note). The skip is now a hard `assertEqual`; plus `F06` runs the same check and the full scan. | `F06_RunnerEnvironment`, `b1/test_b1_no_publish.py` |
| B-7 carriers.py:29 children inherit parent env | Real | `carriers.child_env()` is an allow-list. Used by the Slack helper, the card poster (`cli.py`) and `carrier_probe.py`. | `F07_ChildProcessesGetACleanEnvironment` (5 tests); a live `whoami` read worked with this env |
| B-8 cli.py:162 spend CLI has no verifier | Real | Live spend goes through the live verifier path in `authorize`; the CLI no longer needs an injected one. | `F08_SpendCliWorksLive` (2 tests: valid approval passes, unreadable Slack refuses) |
| W-1 ledger.py:269 replayed revoke or reject | Real | A replayed reject or revoke returns `replayed: True` with no side effect. An approve older than a recorded reject or revoke is refused. | `W01_ReplayedRevokeAndRejectAreInert` (3 tests) |
| W-2 spend.py:71 retry adds sink write | Real | `job_id` reconciliation: a duplicate returns the existing row with no sink write or receipt; a different amount is refused. | `W02_SpendRetry` (3 tests) |
| W-3 sinks.py:103 copy hashes not checked | Real | Copy to staging, hash-verify staged bytes, atomic `os.rename`; a failure removes staging. Folder name `<digest12>-<approval_id>`. | `W03_SinkStagesAndVerifiesTheCopy` (2 tests) |
| W-4 core.py:111 stale clock | Real | The clock is read again after the live check; expiry and window are rechecked before consume. | `W04_ClockIsReadAgainBeforeConsume` |
| W-5 envelope.py:165 card hides values | Real | `card_text` lists every payload key and every recipient. | `W05_CardShowsEverything` |
| W-6 scan.py:107 skips bin/engine and .env variants | Real | `_scannable` includes `.env*`, `*.env` and extensionless shebang files. | `W06_ScanCoversEntrypointsAndEnvVariants` (3 tests) |
| W-7 envelope.py:44 fractional seconds dropped | Real | `utc()` keeps microseconds when non-zero. Whole seconds keep the old form, so existing digests do not change. | `W07_SubsecondWindowsAreDifferentBytes` |
| W-8 test_b3:278 forged row never written | Real | The test now appends the forged row to the approvals file, adds a positive control (the other digest is unapproved first) and runs `authorize` with consume and `run_action --execute`. The store's id check ignores the duplicate row, so the refusal comes from "no person has approved". | `b3/test_b3_identity.py::ForgedRows` |
| W-9 core.py:116 unhashable envelope unaudited | Real | The refusal writes an audit row with the reason. | `W09_UnhashableEnvelopeIsAudited` |

## Results after fixes

- `python3 -m pytest 08-audit/gate-tests -q`: 199 passed, 47 subtests, 0 skipped.
- `bin/engine gate scan`: exit 0. `bin/engine audit verify`: ok. `bin/engine doctor --skip-golden`: pass.
- `bin/engine test`: 175 run, 2 failures that are not P02 (`test_lint_passes_for_the_pipelines_here`: intel and
  judge lack PIPELINE.md; `test_this_engine_tree_is_clean`: `card_number` hit in `data/runs.jsonl`).

## Residual risk (unchanged)

- Tail truncation of the audit chain is not detectable; pin the head hash outside the repo.
- The gate trusts the approver's Slack login.
- Rehearsal skips the live Slack check by design.
- B3 HUMAN part still open: Devin replies `approve` in the probe thread (card ts 1795087327.508989), then
  `bin/engine gate carrier --read` is run. Alex's and Meagan's Slack IDs are still null in `05-brand/people.json`.

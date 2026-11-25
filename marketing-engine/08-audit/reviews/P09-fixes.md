# P09 review fixes (ZAB-68, AEO and email drafts pipelines)

Source: GPT-6.1 Sol review of P09, 14 findings (2 BLOCK, 12 WARN). Each finding was checked
against the code before a fix. Result: 14 real, 0 false. Nothing was committed, pushed or stashed.

## Cross-package edit (flag for the P02 owner)

One file outside P09's folders was changed on purpose, because BLOCK 1 cannot be closed inside P09:

- `/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/gate/runner.py` (P02-owned).
  `run(args, "send")` now routes every `engine send` and `engine email send` through
  `sendflow.run(...)` (the mail guard), and returns 0 only when `res["allowed"]`. A new `_mail_guard()`
  loads the `zsemail` package. The handoff path is unchanged. Review this edit in the P02 audit.

## Findings

| # | Sev | Finding | Verdict | Fix | Evidence |
|---|---|---|---|---|---|
| 1 | BLOCK | `engine send` bypassed the mail guard (suppression, warm-up, cold preflight, sequence) | real | `gate/runner.py` routes sends through `sendflow.run` (see above) | `test_email_review_fixes` (send route tests); `send-proof.json` S1-S9 PASS |
| 2 | BLOCK | Guard check and send were not atomic; a crash after send lost the record, so a rerun could send twice | real | `sendflow.run` holds `store.writer_lock()` around reconcile, guard, `actions.run` and the record. New `receipt_sends`, `sent_rows`, `reconcile` rebuild missing sent rows from `send.receipt` audit rows (digest, approval_id). Cold DNS preflight runs before the lock | lock and crash-recovery tests; proof S7a/S7b |
| 3 | WARN | Claims were not bound to the message bytes; a claim could cover text it did not check | real | `claims.json` now needs `eml_sha256`, `covers`, `not_claims`. `review.bind_check` rejects a hash mismatch, uncovered sentences and claims whose cover text is absent. `engine email review` includes `claims_bound_to_messages` in the overall result | `claim-check.json` has `bound_to_bytes: true`; 14 claims, 0 unsourced |
| 4 | WARN | Stale Sol verdicts were reused after the claim or evidence changed | real | `claimcheck.sol_fingerprint` (prompt, claim, covers, evidence id/url/quote); `merge` is strict and treats a missing or different fingerprint as unchecked | AEO and email merge tests |
| 5 | WARN | A Sol "partial" verdict passed | real | Pass needs Sol exactly `supported` with a matching fingerprint and Jev p >= 0.5. cold-b-2 was reworded because it was only partial | AEO 85 claims and email 14 claims, 0 unsourced |
| 6 | WARN | CRM page said the free call "includes" a paid assessment | real | Page, `claims.md` C20, `evidence.md` E23, `index.html` and `schema.jsonld` rebuilt: "Step 1 of the work is a paid read-only check: five hours on your own systems, a live sample, a written go or no-go and a fixed quote." No price (price not approved) | `engine aeo lint` 21/21 for all pages; `evidence-check` 0 problems; CRM page test |
| 7 | WARN | Subjects could carry a promise or price that E08/E09 did not see | real | `rules.subject_and_body` feeds E08, E09 and E13; E09 also catches the word "price" and currency. Subjects and messages reworded ("founding offer") | email lint 9/9 PASS; bad-draft lint fails as expected |
| 8 | WARN | An ask after the signature escaped the one-ask and length rules | real | `split_body` returns tail lines (`extra`); E03 and E05 count them | rules tests |
| 9 | WARN | E17 accepted a missing or wrong step and segment | real | E17 needs explicit `X-ZS-Step` in 1-3, a segment in `06-templates/email/segments.json` whose kind equals `X-ZS-Kind`, and a step within that segment. Missing file fails. `proof.make_root` copies `segments.json` | rules tests; lint PASS |
| 10 | WARN | The AEO tracker accepted blank, duplicate or absent UI captures as answers | real | `tracker.import_capture` needs exactly one non-blank answer per requested prompt; others become `missing` rows (never a score of 0) | `test_aeo_review_fixes.py`; `--replay-baseline --drop perplexity` shows perplexity missing, exit 1 |
| 11 | WARN | A plus-alias or dotted Gmail address escaped the suppression list | real | `commit.canonical_mailbox` and `canonical_tag`; `suppress.add` stores the canonical tag; `check` matches by ref, canonical, exact and legacy tags | suppression tests |
| 12 | WARN | SPF check ignored include, redirect and lookup limits | real | Recursive SPF walk: include and redirect, 10-lookup limit, loop detection, `ip4`/`ip6`, duplicate tags | preflight tests; zerosumsolutions.com WARN (`~all`) |
| 13 | WARN | DMARC check accepted several records and had no organizational-domain fallback | real | Multiple DMARC records fail; fallback to the organizational domain; policy parsed from tags | preflight tests; DMARC `p=none` WARN |
| 14 | WARN | DKIM check accepted any non-empty `p=` | real | Key must parse: RSA >= 1024 bits (DER), ed25519 32 bytes; revoked or empty `p=` rejected | preflight tests; selectors google, resend PASS |

## Artifacts regenerated

All 9 `.eml` files, `claims.json`, `jev-answers.json`, `claim-check-sol.json`, `claim-check.json`,
`review.json`, `send-proof.json` (email); `jev-answers.json`, `claim-check-sol.json`, `claim-check.json`,
the CRM page, `index.html`, `schema.jsonld` (AEO); both packages rebuilt last (manifests, rights, HUMAN-needed).

## Re-run of done_when (2026-11-19)

- `engine test --only email`: 48 OK. `engine test --only aeo`: 37 OK.
- `engine email lint` (9 drafts): PASS. `lint --expect-fail` on bad drafts: OK.
- `engine email proof`: S1, S2a-c, S3, S4a-b, S5, S6, S7a-b, S8, S9 PASS; audit chain intact.
- `engine email review`: PASS (14 claims, 0 unsourced). AEO claim check: 85 claims, 0 unsourced.
- `engine aeo track --replay-baseline`: 5/16 and 9/20 (Google AI Mode), 0/16 and 2/20 (Perplexity), exit 0.
- `engine aeo track --replay-baseline --drop perplexity`: perplexity MISSING, exit 1.
- `engine aeo lint`: all pages 21/21. `engine aeo preview-check`: score 100 (min 90), pass.
- `engine email preflight zerosumsolutions.com`: WARN, exit 0. `cold-sender.invalid`: FAIL, exit 1.
- `engine send` is a dry run unless `--execute` is given.
- `engine scan secrets`: clean.

## Not caused by P09

- Full `engine test`: 482 tests, 1 failure, `test_lint_passes_for_the_pipelines_here`. Cause: `pipelines lint`
  reports `cut` and `qc` with no `cli.py` and no `PIPELINE.md` (other packages, not built in this worktree).
  All other pipelines are clean.
- A mistaken `engine aeo track --drop perplexity` without `--replay-baseline` started a live run. I stopped it
  after about a minute. It wrote nothing under `07-outputs/acceptance-01/aeo/`.

## Still needs a person (not a code issue)

- Meagan ticks the 85 AEO claims (ZAB-69). Email claims also need a person tick.
- A live approval for any real send; real postal address and sending domain (the fixtures are placeholders).
- Blockers ZAB-51, ZAB-40, ZAB-41.

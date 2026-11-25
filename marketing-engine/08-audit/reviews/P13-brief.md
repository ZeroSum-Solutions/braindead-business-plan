# Review brief: marketing-engine package P13 (Verifier, review index and independent audit)

Root: /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
Spec: 01-plan/SPEC.md. Rubric: 01-plan/RUBRIC.md. Worklist entry: 01-plan/WORKLIST.json (id P13). Nothing is committed; read files directly. You are read-only: do not send anything, call any model, or modify files. Do not run `engine verify --all` or anything that writes to 07-outputs or 08-audit (it can make the Astra scorecard stale); read code and records only. Running `bin/engine test --only verify` is allowed only if it writes nothing outside a temp dir; prefer reading.

## Files owned by P13 (WORKLIST paths point at the main checkout; the same files live under the root above)
- 03-pipelines/verify/ (runner, codegate, findings, index, astra, _lib, checklib, tests)
- 08-audit/checks/ (46 check files <ID>.py, one per rubric row and hard gate; checks/reviews/ holds 46 Sol review records, the _core.json record and audit transcripts)
- 08-audit/verify/ (eight gpt-6.2-astra transcripts under astra/)
- 08-audit/findings.jsonl (598 lines, 370 of them P13 rows from the four-reviewer audit and fix round)
- 08-audit/acceptance-01/checks/ (one JSON per row), score.json, scorecard.md, astra-scorecard.md, decisions.jsonl
- 07-outputs/acceptance-01/review.html and manifest.json

## done_when (WORKLIST P13)
`engine verify --run acceptance-01 --all` starts from empty outputs, writes 08-audit/acceptance-01/score.json and scorecard.md with one row per rubric ID and HG1-HG9, and exits 0 only at 98 or more with every hard gate green; a changed check with no Sol review record scores 0 (planted test); Astra's evidence-based scorecard is within 2 points of the code score with every difference explained; 07-outputs/acceptance-01/review.html opens offline and every link resolves by relative path and SHA-256; decisions.jsonl lists each human record still outstanding. Paste score.json totals, the failed rows if any, and the Astra comparison.
Rubric rows owned: I3 (1 pt, HUMAN would-post record), I4 (2 pts, ASTRA within 2 points, every difference explained, no code-pass over Astra-fail), HG5 (rights line on every shipped asset), HG8 (reproducible from empty: verify rebuilds every score, `engine db rebuild` gives identical counts), HG9 (every engine and gate change has a Sol review record; no open BLOCK in findings.jsonl; plus HUMAN).
Scoring rules (RUBRIC.md "How scoring works"): every criterion all or nothing; pass mark 98 and all nine hard gates green; gate CODE: a changed check with no Sol review record scores 0; Astra scores from evidence, not from score.json; a gap over 2 points fails the run; the run writes a score even on failure and exits nonzero unless it passes. Human-only rows (B3, D6, D8, E2, G1, H2, I3) stay 0 and are reported "waiting on a person" until a signed record exists; a model must not be able to write that record.

## Builder report (verbatim summary)
P13 is built and runs end to end, but the acceptance run fails: score 0 of 100, 0 of 9 hard gates green, 34 open BLOCK findings. Done_when bars (98 or more, all gates green, Astra within 2 points) are not met. `bin/engine test --only verify` ran 60 tests, OK.

Output of `bin/engine verify --run acceptance-01 --all`:
```
score 0 of 100 (pass mark 98); hard gates green 0 of 9; open BLOCK findings 34
result: NOT PASSED
failed rows: A1..K1 (all 37 point rows)
red gates: HG1 HG2 HG3 HG4 HG5 HG6 HG7 HG8 HG9
exit 1
```
- Astra comparison: code 0, Astra 25 of 98 (I4 excluded), gap 25. Astra's total equals the sum of its pass weights, no row is code-pass over Astra-fail, its scorecard is not stale. I4 fails on the gap alone. 13 rows differ and each carries a reason; Astra passes A1, A2, B2, B4, C3, E1, E3, E4, F2, H1, HG1, HG2, K1 and marks B3 and I3 waiting.
- Review index: `engine verify index-check` reports ok, 543 links, bad [].
- Planted test: a changed check with no Sol record scores 0 (unit tests).
- Why everything is 0: the core review record is invalid. Four open BLOCK findings name core files (P13-CL-3, P13-CL-4, P13-CG-3, P13-daylib-qc) and the code gate treats any open core BLOCK as zero for every row.
- Rows that would pass without the code gate (34 points): A1, A2, B2, B4, B5, C3, D1, D2, D3, D5, E1, E3, E4, H1, HG2..HG8 (HG8 second-pass bug fixed; HG3 scan clean).
- Rows failing on real defects in other packages: A3 (intel watchlist.json and learning spotcheck.json hash mismatch), A4 (two videos not indexed), B1/HG1 (`engine gate scan` 4 hits), C1 (81 hooks vs 100), C2/C4 (script blind panel failed; digest has 1 AEO change vs 3), D rows (Day 1 video black frames, 4.18:1 contrast, TTS audio), D4 (jev-decide HTTPError on every call), D6/D7, F1/G1/G2/I2 (panels without verdicts), I1/I2 (`KeyError 'judge_pack_sha256'` on legacy digest packs), H2 (stale dashboard), J1 (scheduler names missing commands), K1 (receipts b and d PARTIAL and FAIL).
- Waiting on a person: B3, D8, E2, I3. decisions.jsonl lists 8 outstanding human records (H2-monday-read, D8-timed-review, G1-claims-aeo, I3-video-devin, I3-video-second, I3-aeo, I3-email, HG9-findings-accepted). A record is a Slack thread reply in #agent-inbox reading `approve <12hex>` from an ID in 05-brand/people.json; only Devin has one.
- Open BLOCKs blocking HG9: 34, including P05-B4, P11R-B1..B3, P03-B5, P03-B6, P04-B3, P04-B7 and P13 clusters (D2-3, D7-3, E2-10, E4-29, F1-panel, HG1-3, I3-score-and-coverage, I4-evidence-staleness, J1-7, K1-1, K1-13 and others). Several WARNs left open need edits in other packages' files.
- CLI: `engine verify [IDs] [--run acceptance-01] [--all] [--no-rebuild] [--offline] [--json]`; sub-commands status, rubric, decisions, findings [--compile], index, index-check, astra [--only SECTION ...]. Nightly job is `engine verify --all`. A check's `run(ctx)` returns `ctx.all_of([(name, ok, detail)])`. Review rule: a finding counts only if fixed, false or tracked; no P13 `kind: review` row because HG9 needs exactly P01..P12. Astra must never name verifier outputs in any command; `astra.scrub_transcript` redacts transcripts.

## What to review
Give BLOCK / WARN / NIT findings on:
1. **Correctness.** The verifier core (runner, codegate, findings, index, astra, _lib, checklib): code-gate logic (what counts as a core file, stale-record detection by hash, core-BLOCK-zeroes-everything semantics, planted-test coverage), scoring arithmetic and weights (37 point rows sum to 100, HG1..HG9), exit codes, start-from-empty behaviour, findings compile and dedupe, HG9 rule (exactly P01..P12 review rows, open BLOCK handling, "fixed, false or tracked" accounting), review index (relative path plus SHA-256, offline, bad-link detection, rebuild on every run), decisions log (outstanding-record listing, human-record carrier parsing), Astra comparison logic (gap rule, "Astra total equals sum of pass weights", staleness check, I4 excluded from the total, difference explanations), the HG8 second-pass fix, race and atomic-write handling, Python bugs and silent exception swallowing that could turn a failure into a pass.
2. **Gate safety.** No publish path anywhere in the verifier or checks (no post/upload/publish call or scope, no network sender); human approvals bound to bytes and a model cannot forge a human decision record (only an allowlisted human ID in 05-brand/people.json; bot-authored, journal, typed-name and screenshot records refused); no billed API (no api.anthropic.com or api.openai.com use, ANTHROPIC_API_KEY scrubbed from every child environment including the Astra and Sol runs); no secrets in transcripts, records, scorecards, review.html, argv or logs (check `astra.scrub_transcript` is sound); Astra isolation (it must not be shown verifier outputs or score.json); checks cannot be made to pass by editing the thing they test (self-grading, check files that read their own previous results, rubber-stamp Sol review records).
3. **Test quality.** Do the 60 verify tests prove the done_when claims with real behaviour or can they pass vacuously? Look for negative tests: changed check with no Sol record scores 0; stale record; open core BLOCK zeroes rows; planted bad link in the index; tampered file fails SHA; stale Astra scorecard; Astra gap over 2; missing human record stays waiting; bot-written record refused; empty-outputs start; nonzero exit on fail. Are the Sol review records in 08-audit/checks/reviews genuine (hash of the exact check bytes, real reviewer output) or hand-assembled?
4. **Output quality versus the rubric.** I3, I4, HG5, HG8, HG9 line by line against RUBRIC.md; is the scorecard honest and complete (one row per rubric ID and HG1-HG9, fields ID, weight, command, input hashes, observed result, artefact paths, actor, UTC time, blocker)? Do score.json, scorecard.md, astra-scorecard.md and review.html agree with each other and with the builder report above? Is reporting a 0 of 100 run with exit 1 honest and does anything in the build hide or soften a failure (for example a check that errors being reported as a clean fail with a misleading reason)? Is the claim "rows would pass without the code gate" backed by records?

Output a markdown list. Each item: severity (BLOCK/WARN/NIT), file:line, problem, fix. End with a count of each severity.

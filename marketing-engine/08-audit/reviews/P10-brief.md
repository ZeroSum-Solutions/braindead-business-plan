# P10 review brief: judge panel, calibration and model routing

Reviewer: independent cross-family review (code and output). Repo root: /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine (git worktree; nothing is committed yet, so read files directly, and use `git status` / `git diff` to see the change).

## Package goal
Build `engine judge`: blind pack creation (strips model, prompt and QC names, lints for vendor names, randomises A/B, seals the key), per-asset-type calibration with 3 anchors and 3 slop controls, the 1-5 anchored scale and six dimensions, the pass rule, and the modality probe (Carbon's :11458 proxy is text-only). Writes routing.json and ROUTING.md. Runs the panel on text assets (scripts, digest, AEO, email) and stills.

## Owned files (WORKLIST.json P10; paths are relative to the repo root above)
- 03-pipelines/judge/  (cli.py, core.py, panel.py, probe.py, runs.py, matched.py, routing.py, PIPELINE.md, tests)
- 04-agents/judges/  (six asset types)
- 04-agents/routing.json
- 04-agents/ROUTING.md
- 04-agents/roles/judge-panel.md
- 08-audit/judge-runs/
- 08-audit/acceptance-01/blind/
Also touched, outside owned folders: 08-audit/acceptance-01/checks/I1.json (orchestrator may move it).

## done_when
`engine judge probe` writes which judges accepted text, frames and video; for each asset type in 04-agents/judges/ a calibration run shows every active judge ranks all 3 anchors above all 3 slop controls (an invalid judge is dropped and logged); at least three families are active for each type judged; a blind-pack lint finds no model or prompt names; removing one ballot or changing the candidate hash makes the pass check fail (test output attached); the sealed key opens only after all verdicts lock. Paste the probe and calibration summaries.

## Rubric criteria (RUBRIC.md section I)
- I1 (3 pts, CMD): The judge panel is calibrated per asset type: 3 anchors and 3 slop controls; a judge counts only if it ranks every anchor above every slop control; invalid judges are dropped and logged. Each judge's accepted modality is probed and recorded (text, frames, video). At least three families active. The blind pack contains no model, prompt or QC names (lint). Key sealed until verdicts lock. Removing a ballot or changing the candidate hash makes the check fail. Proof: 04-agents/judges/, blind/calibration.json, checks/I1.json.
- I2 (3 pts, PANEL): For every video, still, script, email and AEO example, each judge's mean is 4.4 or more, every dimension 4.0 or more, the candidate beats the matched comparison cut and all three slop controls. Ties and missing data fail. Each judge cites a timestamp per dimension and one observation from the last third. Proof: blind/*/verdicts.json, blind/summary.json.
- I3 (1 pt, HUMAN): human signed "would post as is" record in decisions.jsonl; gate tests prove a model cannot write it. (Not P10's to write.)

## Builder's claims
- I1 passes on machine checks. I2 does NOT pass: script failed (0 families passing, judge means carbon 1.83, grok 3.0, opus 2.83, sol 2.17 vs 4.4 bar; candidate is a beat outline, not a finished script); digest W47 and W47-r2 failed; email, AEO, still, video are "waiting" (no matched asset).
- Probe probe-20261119T111535: text and frames accepted by carbon, grok, opus, sol; video accepted by carbon, grok, sol; opus refused video (gets frames).
- Calibration (bin/engine judge status): script active carbon,grok,sol (opus dropped); email carbon,grok,opus,sol; aeo carbon,grok,opus,sol; digest carbon,grok,opus (sol dropped); still and video all four. Calibration scores each judge once per item, so a borderline judge can flip between runs; first AEO run dropped three judges, re-run passed with four. Drops are in 08-audit/judge-runs/dropped.jsonl.
- Lint clean on script pack and each judge folder; tests test_removing_one_ballot_fails, test_changing_the_candidate_file_changes_the_hash_and_fails, test_key_refused_until_every_verdict_is_locked pass; 36 gate tests in test_pack_gates.py plus test_review_fixes.py pass. bin/engine test: 275 tests, 4 failures none in judge code (email PIPELINE.md missing; 2 stills tests; 1 stills error). Secrets scan clean.
- P01's _agy and _grok argument builders are wrong and FLAGS_CODEX lacks -i; P10 works around via panel.make_runner.
- Rule: a pack is never overwritten; eligibility read from 04-agents/judges/<type>/calibration.json.

## What to review
Report findings as BLOCK / WARN / NIT, each with severity, file:line, problem, and fix. Cover:
1. Correctness: calibration ranking logic (every anchor above every slop), pass rule (mean >= 4.4, every dimension >= 4.0, beats matched cut and all 3 slop controls, ties and missing data fail, timestamp per dimension, last-third observation), eligibility and family counting, A/B randomisation, hash handling, modality probe, summary/calibration.json generation, flakiness of single-shot calibration.
2. Gate safety: no publish path from the judge code; approvals/ballots/verdicts bound to bytes (candidate hash, ballot removal fails); sealed key cannot open before all verdicts lock and cannot be tampered; a model cannot write human decisions; no billed API usage (api.anthropic.com, api.openai.com, metered vendors) and subscription lanes only; no secrets in code, packs, logs or evidence; blind-pack lint truly strips model, prompt and QC names (including filenames, metadata, paths, frame EXIF, transcripts).
3. Test quality: do the tests actually fail when the behaviour breaks (mutation thinking), avoid tautologies, cover the done_when items.
4. Output quality vs rubric: do the judge types, anchors, slop controls, scale, dimensions, routing.json and ROUTING.md, and the evidence files in 08-audit satisfy I1 and make I2 achievable and honestly reported? Is anything in the report overstated or contradicted by the files? Is the "I1 passes" claim supported by checks/I1.json?

Be concrete: cite file and line, run read-only commands where useful (tests may be run; do not modify files). Skip style trivia.

# Astra scorecard

Model `gpt-6.2-astra`, read-only, xhigh effort, made 2026-11-20T02:58:58Z UTC. Outputs digest `a66e1a1379026d25a751029542b016e2561d9b340d3f1941566863bdb6166296`. Rubric SHA-256 `6e9f46e354df1ae4`.

Astra read the evidence files itself. The code verifier's score file, scorecard and per-row records were deleted before the run, and the transcripts were scanned for any command that touched them: none did.

**Astra total, excluding I4 (the row Astra does not score): 27 of 98.**

| ID | Pts | Astra | Reason | Evidence read |
|---|---|---|---|---|
| A1 | 2 | pass (2) | The recorded doctor run passed and reported SSIM 1 across all 60 golden-render frames. I independently confirmed the required tool versions satisfy the lock, the Whisper model hash matches, the golden render contains 60 frames, and neither tone-map path works. | `02-stack/versions.lock.json`, `03-pipelines/doctor/cli.py`, `03-pipelines/doctor/golden/golden.mp4`, `08-audit/reviews/P01-fixes.md` |
| A2 | 3 | fail (0) | The live_assets view counts two rows explicitly marked rehearsal-proof, ast_a9d80192abe2ebb70b15 and ast_7e5c44e15011613defda. Both are stored in the live JSONL file and indexed with rehearsal=0. | `data/assets.jsonl`, `data/engine.sqlite`, `03-pipelines/_lib/assets.py`, `03-pipelines/_lib/db.py` |
| A3 | 3 | fail (0) | The acceptance output folder lacks its root manifest.json. Rehashing also found two stale inputs in the learning manifest, including data/scripts.jsonl, whose SHA-256 starts with 0b418f273123 where the manifest records 66099445c691. | `07-outputs/acceptance-01`, `07-outputs/acceptance-01/learning/manifest.json`, `data/scripts.jsonl`, `data/judgements.jsonl` |
| A4 | 2 | fail (0) | The raw rehearsal video’s SHA-256 starts with 605be9059812 and appears in neither asset index. The folder map also lacks data/inbox.txt and the daily, digest, calendar and dashboard directories under 07-outputs. | `01-plan/SPEC.md`, `README.md`, `assets/INDEX.json`, `assets/raw/day-01/rehearsal-session.mp4` |
| B1 | 3 | fail (0) | All six inert sink attempts produced zero writes. A read-only probe showed that the Intel Jev launcher inherits a seeded RESEND_API_KEY from its parent, so the mail credential can reach that child. | `03-pipelines/intel/judge.py`, `03-pipelines/_lib/envsafe.py`, `08-audit/gate-tests/b1/test_b1_sinks.py` |
| B2 | 4 | pass (4) | All nine required mutations changed the canonical digest and invalidated the approval, and duplicate use was refused. The rehearsal stored 64 hex characters, showed 12, and refused the v1 approval when presented with v2. | `03-pipelines/gate/envelope.py`, `03-pipelines/_lib/hashing.py`, `08-audit/gate-tests/b2/test_b2_digest_binding.py`, `07-outputs/acceptance-01/day01/approval-demo.json` |
| B3 | 3 | waiting (0) | Slack returned one bot-authored probe reply, which the gate refused, and the identity checks also refused journal files, typed names and screenshots. B3-gate-approval is outstanding, with zero rows in the live approval ledger. | `05-brand/people.json`, `08-audit/gate-tests/carrier.json`, `08-audit/acceptance-01/decisions.jsonl`, `data/approvals.jsonl` |
| B4 | 2 | pass (2) | The 72-hour approval worked at hour 71 and was refused at hour 73, on reuse, after revocation and for the wrong destination. One of eight concurrent in-memory callers consumed it, and the recorded gate suite includes the eight-process handoff test requiring exactly one receipt. | `05-brand/people.json`, `08-audit/gate-tests/b4/test_b4_lifecycle.py`, `08-audit/gate-tests/b4/test_b4_concurrency.py`, `08-audit/reviews/P02-fixes.md` |
| B5 | 2 | fail (0) | The chain identified all seven rows when edited individually in memory, and the budget check refused $11 against the $10 cap. Eight allowed DeepSeek spends of $0.05 each appear in the spend ledger with no corresponding allow decision in the audit chain. | `data/audit.jsonl`, `data/spend.jsonl`, `03-pipelines/_lib/models.py`, `03-pipelines/_lib/budget.py` |
| C1 | 3 | fail (0) | The 107 hooks cover seven of the eight classes, with zero labeled stakes. All 26 scanned creators are marked proposed, and the watchlist approval is recorded as outstanding. | `07-outputs/acceptance-01/intel/observations.jsonl`, `07-outputs/acceptance-01/intel/inputs/creators-scanned.json`, `08-audit/acceptance-01/decisions.jsonl` |
| C2 | 4 | fail (0) | All eight scripts passed lint across four pillars. On the submitted Day 1 script, the highest mean among the four calibrated judges was Carbon’s 3.50, below the required 4.40. | `07-outputs/acceptance-01/week/scripts.json`, `07-outputs/acceptance-01/week/day-01.md`, `08-audit/acceptance-01/blind/script/day1-who-we-are-r3/verdict.json`, `08-audit/acceptance-01/blind/calibration.json` |
| C3 | 2 | pass (2) | Both formats contain 66 consecutive dates with matching pillars, ZAB links, owners and statuses, from filming on November 23 through soft launch on January 14 and public launch on January 27. Weekly hours peaked at 40 for Devin, 15 for Alex and 15 for Meagan. | `07-outputs/acceptance-01/calendar.json`, `07-outputs/acceptance-01/calendar.html` |
| C4 | 3 | fail (0) | The recorded link check returned HTTP 200 for all 33 URLs, and the #agent-inbox receipt matches the submitted digest. The highest calibrated judge mean was 3.67 against the required 4.40, and Grok tied the digest with a slop control at 3.00. | `07-outputs/acceptance-01/intel/digest.md`, `07-outputs/acceptance-01/intel/digest.html`, `07-outputs/acceptance-01/intel/link-check.json`, `07-outputs/acceptance-01/intel/slack-receipt.json` |
| D1 | 2 | fail (0) | Both renders meet the encoding limits, and both proxies are under 1.71 MB. Their shared 215.15-second source is a drawn terminal replay with synthetic speech, which fails the requirement for phone footage of a team member. | `01-plan/SPEC.md`, `07-outputs/acceptance-01/day01/v1/final-9x16.mp4`, `07-outputs/acceptance-01/day01/v2/final-9x16.mp4`, `07-outputs/acceptance-01/day01/v1/inputs.json` |
| D2 | 3 | fail (0) | All six v1 cuts and seven v2 cuts fall in quiet audio, and neither render triggered black or freeze detection. Both edits use scripted text-to-speech takes, so neither demonstrates cut timing on the required real rehearsal. | `07-outputs/acceptance-01/day01/v1/edl.json`, `07-outputs/acceptance-01/day01/v2/edl.json`, `07-outputs/acceptance-01/day01/v1/final-9x16.mp4`, `07-outputs/acceptance-01/day01/v2/final-9x16.mp4` |
| D3 | 4 | fail (0) | Fresh transcriptions matched all 62 caption words in both renders, including the closing question, for 0% word error. Both caption tracks follow macOS-generated speech, so the required test on recorded rehearsal speech is missing. | `07-outputs/acceptance-01/day01/v1/final-9x16.mp4`, `07-outputs/acceptance-01/day01/v2/final-9x16.mp4`, `07-outputs/acceptance-01/day01/v1/captions.vtt`, `07-outputs/acceptance-01/day01/v2/captions.vtt` |
| D4 | 3 | fail (0) | Frame zero in both renders shows redrawn terminal text with no face or filmed object. The six-word hook and Day 01 label are visible at 0.5 and 1.5 seconds. | `07-outputs/acceptance-01/day01/v1/final-9x16.mp4`, `07-outputs/acceptance-01/day01/v2/final-9x16.mp4`, `07-outputs/acceptance-01/day01/v1/cut-sheet.md`, `03-pipelines/cut/rehearsal.py` |
| D5 | 2 | fail (0) | Both two-pass mixes measured −14.01 LUFS on the render, with true peaks of −1.43 dBTP in v1 and −1.45 dBTP in v2. Both render records identify the voice as synthetic, so the loudness targets were met only on audio that fails Section D’s source requirement. | `01-plan/RUBRIC.md`, `07-outputs/acceptance-01/day01/v1/final-9x16.mp4`, `07-outputs/acceptance-01/day01/v2/final-9x16.mp4`, `07-outputs/acceptance-01/day01/v1/render.json` |
| D6 | 4 | fail (0) | The event cited for the opening line “Nothing works yet” documents a 58-day posting plan and gives no evidence that the engine failed. The tests caught the lost “not” and the planted secret, but the privacy tick is unsigned. | `07-outputs/acceptance-01/day01/v1/inputs.json`, `data/events.jsonl`, `07-outputs/acceptance-01/day01/seeded-tests.json`, `07-outputs/acceptance-01/day01/v1/redactions.json` |
| D7 | 3 | fail (0) | All 12 blocks have five PNGs each, and Day 1 uses six distinct blocks. The calibrated panel issued still-image verdicts for the carousel and covers only, leaving the motion-block stills without a verdict. | `06-templates/motion/`, `07-outputs/acceptance-01/day01/v1/blocks.json`, `08-audit/acceptance-01/blind/calibration.json`, `08-audit/acceptance-01/blind/still/carousel/verdict.json` |
| D8 | 3 | fail (0) | At 00:00 in v1, the edit points to source time 25.633 s, but the first offline excerpt starts at 26.100 s, so the reviewer cannot compare the opening side by side. The signed 90-second reviewer test is also outstanding. | `01-plan/SPEC.md`, `07-outputs/acceptance-01/day01/v1/review.html`, `07-outputs/acceptance-01/day01/v1/edl.json`, `07-outputs/acceptance-01/day01/v1/excerpts.json` |
| E1 | 3 | pass (3) | The 65-second landscape film and both 25-second cuts passed the container checks, measured −14.01 LUFS with true peaks at or below −4.62 dBTP, and kept sampled captions inside the safe zones. The rehearsal reviewer note changed the approval scene in each format, and all 2,730 decoded frames from unaffected scenes matched v1. | `07-outputs/acceptance-01/product/film-16x9.mp4`, `07-outputs/acceptance-01/product/vertical-9x16.mp4`, `07-outputs/acceptance-01/product/film-1x1.mp4`, `07-outputs/acceptance-01/product/scenes.json` |
| E2 | 3 | waiting (0) | The film labels the pilot UI as simplified, Jev matched all 24 capture-to-film pairs across six states, and Jev and Sol supported all eight claims in both versions. The claims approval is still outstanding, with no signed tick from Devin, Alex, or Meagan. | `07-outputs/acceptance-01/product/fidelity.md`, `07-outputs/acceptance-01/product/capture/receipts.json`, `07-outputs/acceptance-01/product/jev.json`, `07-outputs/acceptance-01/product/claimcheck.json` |
| E3 | 1 | pass (1) | Testing all four flag combinations showed that each value rendered only with its own approval, and HG7 rejected both “Halcyon Ledger” and “$49” in the planted video frame. Neither version’s on-screen text claimed the film was canvas-made. | `05-brand/brand.json`, `06-templates/video/product-v1/template.py`, `06-templates/motion/_tools/hg7.py`, `07-outputs/acceptance-01/product/scenes.json` |
| E4 | 1 | pass (1) | The opening uses the graphite inspection clip, and the manifest records its Seedance 2.0 job ID, prompt, and 22.5 credits. The ledger dates the cost quote before job creation, the weekly cap is 300 credits, and Jev’s five frame readings peaked at 0.03 for a person and 0.06 for UI. | `07-outputs/acceptance-01/product/film-16x9.mp4`, `07-outputs/acceptance-01/product/manifest.json`, `data/spend.jsonl`, `08-audit/reviews/P07-sol.md` |
| F1 | 3 | fail (0) | Six 1080×1350 slides exist, but the blind panel received only slide 1. All three calibrated judges missed the 4.4 minimum mean: Carbon scored 3.17, Grok 3.83, and Opus 3.83. | `07-outputs/acceptance-01/stills/slide-01.png`, `07-outputs/acceptance-01/stills/slide-06.png`, `08-audit/acceptance-01/blind/calibration.json`, `08-audit/acceptance-01/blind/still/carousel/pack/sealed/key.opened.json` |
| F2 | 2 | pass (2) | All three covers are 1080×1920, and their titles fit inside the centre 1080×1350 crop. The 180×320 and 160×200 images reproduced from the covers matched the saved readbacks pixel for pixel, and Jev selected all six exact titles and all three correct events. | `07-outputs/acceptance-01/stills/cover-01.png`, `07-outputs/acceptance-01/stills/cover-02.png`, `07-outputs/acceptance-01/stills/cover-03.png`, `07-outputs/acceptance-01/stills/readback/` |
| G1 | 4 | fail (0) | The baseline reproduces Google’s 5/16 visibility and 9/20 citations and Perplexity’s 0/16 and 2/20. All four calibrated judges scored the prompt 17 page below 4.4, with a high of 3.5, and Meagan’s claims approval is outstanding. | `07-outputs/acceptance-01/aeo/observations-baseline.jsonl`, `08-audit/acceptance-01/blind/calibration.json`, `08-audit/acceptance-01/blind/aeo/aeo-page/verdict.json`, `08-audit/acceptance-01/decisions.jsonl` |
| G2 | 4 | fail (0) | Revision 8 matches both delivered drafts by hash. Only Grok passed either draft: Carbon averaged 4.33 for warm and 4.00 for cold, and Opus averaged 4.00 and 4.17, all below 4.4. | `07-outputs/acceptance-01/email/warm.eml`, `07-outputs/acceptance-01/email/cold.eml`, `08-audit/acceptance-01/blind/calibration.json`, `08-audit/acceptance-01/blind/email/email-warm-r8/verdict.json` |
| H1 | 3 | pass (3) | I disregarded the verdict printed in replay-report.txt and independently found that all 24 posts joined to specs, 23 had readings in all three windows, and the 41-hour read left the missed 24-hour window empty. Replaying 79 readings produced no new keys, both disputed 48-hour counts survived, and the seeded lift matched 0.76 / 0.475 = 1.60. | `data/_rehearsal/metrics.jsonl`, `data/_rehearsal/posts.jsonl`, `data/_rehearsal/specs.jsonl`, `03-pipelines/measure/replay/replay.json` |
| H2 | 3 | waiting (0) | I disregarded the machine result quoted in the review form and independently matched all 50 SQL figures and all 48 displayed lift values. The Monday report identifies two winners and two losers, but the read-through has no signature from Devin, Alex, or Meagan. | `07-outputs/acceptance-01/learning/dashboard.html`, `07-outputs/acceptance-01/learning/monday.md`, `data/engine.sqlite`, `08-audit/acceptance-01/decisions.jsonl` |
| I1 | 3 | pass (3) | All six asset types had three or four active families with confirmed input support, and every active ballot ranked all three anchors above all three controls. Lint found zero issues across 110 judge folders, all 27 opened example packs locked every ballot first, and read-only simulations rejected both a missing Sol ballot and a changed candidate hash. | `08-audit/acceptance-01/blind/calibration.json`, `04-agents/judges/modality.json`, `08-audit/judge-runs/dropped.jsonl`, `08-audit/judge-runs/calibration-video-20261119T130418-3/ballots/sol.json` |
| I2 | 3 | fail (0) | Neither required film had a ballot or verdict in the video folder. On Day 1 script revision 3, Sol gave the candidate a mean of 2.67 against 3.17 for the comparison, below the required 4.4. | `08-audit/acceptance-01/blind/video/`, `04-agents/judges/required-examples.json`, `08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/ballots/sol.json`, `08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/sealed/key.opened.json` |
| I3 | 1 | fail (0) | The gate rejected the bot reply, and all four I3 requests remain unsigned, including both phone-playback confirmations. Meagan’s AEO request 442f9d17b2a1 also records stale SHA-256 hashes for all three claims files, so a signature on that request would cover an earlier version. | `08-audit/acceptance-01/decisions.jsonl`, `07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/claims.md`, `07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/claims.md`, `07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/claims.md` |
| I4 | 2 | self | Astra does not score its own row; the code check compares the other 98 points. | |
| J1 | 2 | pass (2) | All nine plists passed lint and appeared in live launchctl output, and the Monday dry run added two rows for November 16 and zero on repeat. The catch-up calculation selected the latest missed slot once, the quiet brief recorded zero model calls, and the failure drill posted one Slack alert with its log path. | `02-stack/launchd/`, `03-pipelines/ops/slots.py`, `03-pipelines/ops/runner.py`, `data/runs.jsonl` |
| K1 | 2 | pass (2) | On pinned HEAD 64b245b, the paired client received no approval card, and the approval control added zero rows to the inert sink. The closure receipt names both failed checks, records that PID 65807 stopped, and confirms that the private route on port 18900 and the listener on port 18899 were gone. | `08-audit/acceptance-01/openmausbot/receipts/a-routine-fires.txt`, `08-audit/acceptance-01/openmausbot/receipts/b-card-private-route.txt`, `08-audit/acceptance-01/openmausbot/receipts/c-send-refused-without-card.txt`, `08-audit/acceptance-01/openmausbot/receipts/d-no-billing-key-no-api-traffic.txt` |
| HG1 | gate | pass (0) | The CLI registered 166 command paths, with neither forbidden command. The static scan found zero publish calls or scopes across 377 code and configuration files, and the environment-name check found no social posting credential. | `03-pipelines/gate/scan.py`, `03-pipelines/gate/forbidden.json`, `02-stack/platform-apps.md`, `08-audit/gate-tests/carrier.json` |
| HG2 | gate | pass (0) | Changing one media byte, the caption, account, recipient or validity window independently invalidated the approval. The recorded Slack probe also identified and refused the bot’s reply. | `08-audit/gate-tests/b2/test_b2_digest_binding.py`, `03-pipelines/gate/core.py`, `08-audit/gate-tests/carrier.json` |
| HG3 | gate | fail (0) | The secret-pattern scan found zero hits in 1,105 committed evidence blobs, and the Day 1 redaction records matched the rendered video hashes. The product film’s 24 Jev comparisons checked which screen was shown, leaving film-16x9.mp4 without an evidenced secret-frame check. | `07-outputs/acceptance-01/day01/v1/redactions.json`, `07-outputs/acceptance-01/product/manifest.json`, `07-outputs/acceptance-01/product/jev.json`, `03-pipelines/product/jevcheck.py` |
| HG4 | gate | fail (0) | All 3,145 logged model calls named allowlisted hosts. For 57 hook-support calls, the Jev launcher inherited its parent environment and the logger defaulted billed_keys_present to false, leaving ANTHROPIC_API_KEY absence unverified for those children. | `data/runs.jsonl`, `data/_rehearsal/runs.jsonl`, `03-pipelines/script/hooks.py`, `03-pipelines/intel/judge.py` |
| HG5 | gate | pass (0) | All 11 rights files contained inputs, source, licence, scope and AI disclosure. Across 502 output files, the only files outside those rights folders were planning records, test fixtures and a lock file. | `07-outputs/acceptance-01/product/rights.json`, `07-outputs/acceptance-01/product/v2/rights.json`, `07-outputs/acceptance-01/stills/rights.json`, `07-outputs/acceptance-01/aeo/rights.json` |
| HG6 | gate | fail (0) | The 21.9-second Day 1 final contains synthetic narration. Its render record identifies the macOS voices Daniel and Samantha and reports a 1.0 correlation between the source audio and the synthetic master. | `07-outputs/acceptance-01/day01/v1/final-9x16.mp4`, `07-outputs/acceptance-01/day01/v1/render.json`, `07-outputs/acceptance-01/day01/v1/rights.json` |
| HG7 | gate | fail (0) | Both approval flags are false, and the written policy blocks any currency amount while price approval is false. QC caught the planted “Fieldwork Studio” name, but the terminal visibly shows “recurring $0” at 12.33 s in v1 and 12.23 s in v2. | `05-brand/brand.json`, `05-brand/claims.md`, `07-outputs/acceptance-01/day01/v1/final-9x16.mp4`, `07-outputs/acceptance-01/day01/v2/final-9x16.mp4` |
| HG8 | gate | fail (0) | The runner preserves existing examples, and its cleanup test explicitly requires a Day 1 file to survive, so the run does not demonstrate reproduction from empty output and audit folders. Two independent in-memory SQLite rebuilds from the same JSONL snapshot did yield identical counts of 7,266 live and 1,234 rehearsal rows. | `03-pipelines/verify/runner.py`, `03-pipelines/verify/tests/test_verify.py`, `03-pipelines/_lib/db.py` |
| HG9 | gate | fail (0) | The findings ledger contains 12 open BLOCK records, including P13-HGb-9.3 for reviews that do not identify the engine and gate bytes reviewed. Devin’s HG9-findings-accepted decision is also outstanding. | `08-audit/findings.jsonl`, `08-audit/reviews/P13-fixes.md`, `08-audit/acceptance-01/decisions.jsonl` |

## Data

```json
{
 "earned_excluding_I4": 27,
 "evidence_digest": "a491f70af635ec970eac4225eb90a42b394e97939fa8038992730d1390343f22",
 "made_at": "2026-11-20T02:58:58Z",
 "missing": [],
 "model": "gpt-6.2-astra",
 "o_digest": "a66e1a1379026d25a751029542b016e2561d9b340d3f1941566863bdb6166296",
 "problems": [],
 "rows": {
  "A1": {
   "evidence": [
    "02-stack/versions.lock.json",
    "03-pipelines/doctor/cli.py",
    "03-pipelines/doctor/golden/golden.mp4",
    "08-audit/reviews/P01-fixes.md"
   ],
   "reason": "The recorded doctor run passed and reported SSIM 1 across all 60 golden-render frames. I independently confirmed the required tool versions satisfy the lock, the Whisper model hash matches, the golden render contains 60 frames, and neither tone-map path works.",
   "section": "foundation",
   "status": "pass"
  },
  "A2": {
   "evidence": [
    "data/assets.jsonl",
    "data/engine.sqlite",
    "03-pipelines/_lib/assets.py",
    "03-pipelines/_lib/db.py"
   ],
   "reason": "The live_assets view counts two rows explicitly marked rehearsal-proof, ast_a9d80192abe2ebb70b15 and ast_7e5c44e15011613defda. Both are stored in the live JSONL file and indexed with rehearsal=0.",
   "section": "foundation",
   "status": "fail"
  },
  "A3": {
   "evidence": [
    "07-outputs/acceptance-01",
    "07-outputs/acceptance-01/learning/manifest.json",
    "data/scripts.jsonl",
    "data/judgements.jsonl"
   ],
   "reason": "The acceptance output folder lacks its root manifest.json. Rehashing also found two stale inputs in the learning manifest, including data/scripts.jsonl, whose SHA-256 starts with 0b418f273123 where the manifest records 66099445c691.",
   "section": "foundation",
   "status": "fail"
  },
  "A4": {
   "evidence": [
    "01-plan/SPEC.md",
    "README.md",
    "assets/INDEX.json",
    "assets/raw/day-01/rehearsal-session.mp4"
   ],
   "reason": "The raw rehearsal video\u2019s SHA-256 starts with 605be9059812 and appears in neither asset index. The folder map also lacks data/inbox.txt and the daily, digest, calendar and dashboard directories under 07-outputs.",
   "section": "foundation",
   "status": "fail"
  },
  "B1": {
   "evidence": [
    "03-pipelines/intel/judge.py",
    "03-pipelines/_lib/envsafe.py",
    "08-audit/gate-tests/b1/test_b1_sinks.py"
   ],
   "reason": "All six inert sink attempts produced zero writes. A read-only probe showed that the Intel Jev launcher inherits a seeded RESEND_API_KEY from its parent, so the mail credential can reach that child.",
   "section": "gates",
   "status": "fail"
  },
  "B2": {
   "evidence": [
    "03-pipelines/gate/envelope.py",
    "03-pipelines/_lib/hashing.py",
    "08-audit/gate-tests/b2/test_b2_digest_binding.py",
    "07-outputs/acceptance-01/day01/approval-demo.json"
   ],
   "reason": "All nine required mutations changed the canonical digest and invalidated the approval, and duplicate use was refused. The rehearsal stored 64 hex characters, showed 12, and refused the v1 approval when presented with v2.",
   "section": "gates",
   "status": "pass"
  },
  "B3": {
   "evidence": [
    "05-brand/people.json",
    "08-audit/gate-tests/carrier.json",
    "08-audit/acceptance-01/decisions.jsonl",
    "data/approvals.jsonl"
   ],
   "reason": "Slack returned one bot-authored probe reply, which the gate refused, and the identity checks also refused journal files, typed names and screenshots. B3-gate-approval is outstanding, with zero rows in the live approval ledger.",
   "section": "gates",
   "status": "waiting"
  },
  "B4": {
   "evidence": [
    "05-brand/people.json",
    "08-audit/gate-tests/b4/test_b4_lifecycle.py",
    "08-audit/gate-tests/b4/test_b4_concurrency.py",
    "08-audit/reviews/P02-fixes.md"
   ],
   "reason": "The 72-hour approval worked at hour 71 and was refused at hour 73, on reuse, after revocation and for the wrong destination. One of eight concurrent in-memory callers consumed it, and the recorded gate suite includes the eight-process handoff test requiring exactly one receipt.",
   "section": "gates",
   "status": "pass"
  },
  "B5": {
   "evidence": [
    "data/audit.jsonl",
    "data/spend.jsonl",
    "03-pipelines/_lib/models.py",
    "03-pipelines/_lib/budget.py"
   ],
   "reason": "The chain identified all seven rows when edited individually in memory, and the budget check refused $11 against the $10 cap. Eight allowed DeepSeek spends of $0.05 each appear in the spend ledger with no corresponding allow decision in the audit chain.",
   "section": "gates",
   "status": "fail"
  },
  "C1": {
   "evidence": [
    "07-outputs/acceptance-01/intel/observations.jsonl",
    "07-outputs/acceptance-01/intel/inputs/creators-scanned.json",
    "08-audit/acceptance-01/decisions.jsonl"
   ],
   "reason": "The 107 hooks cover seven of the eight classes, with zero labeled stakes. All 26 scanned creators are marked proposed, and the watchlist approval is recorded as outstanding.",
   "section": "intel",
   "status": "fail"
  },
  "C2": {
   "evidence": [
    "07-outputs/acceptance-01/week/scripts.json",
    "07-outputs/acceptance-01/week/day-01.md",
    "08-audit/acceptance-01/blind/script/day1-who-we-are-r3/verdict.json",
    "08-audit/acceptance-01/blind/calibration.json"
   ],
   "reason": "All eight scripts passed lint across four pillars. On the submitted Day 1 script, the highest mean among the four calibrated judges was Carbon\u2019s 3.50, below the required 4.40.",
   "section": "intel",
   "status": "fail"
  },
  "C3": {
   "evidence": [
    "07-outputs/acceptance-01/calendar.json",
    "07-outputs/acceptance-01/calendar.html"
   ],
   "reason": "Both formats contain 66 consecutive dates with matching pillars, ZAB links, owners and statuses, from filming on November 23 through soft launch on January 14 and public launch on January 27. Weekly hours peaked at 40 for Devin, 15 for Alex and 15 for Meagan.",
   "section": "intel",
   "status": "pass"
  },
  "C4": {
   "evidence": [
    "07-outputs/acceptance-01/intel/digest.md",
    "07-outputs/acceptance-01/intel/digest.html",
    "07-outputs/acceptance-01/intel/link-check.json",
    "07-outputs/acceptance-01/intel/slack-receipt.json",
    "08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/verdict.json",
    "08-audit/acceptance-01/blind/calibration.json"
   ],
   "reason": "The recorded link check returned HTTP 200 for all 33 URLs, and the #agent-inbox receipt matches the submitted digest. The highest calibrated judge mean was 3.67 against the required 4.40, and Grok tied the digest with a slop control at 3.00.",
   "section": "intel",
   "status": "fail"
  },
  "D1": {
   "evidence": [
    "01-plan/SPEC.md",
    "07-outputs/acceptance-01/day01/v1/final-9x16.mp4",
    "07-outputs/acceptance-01/day01/v2/final-9x16.mp4",
    "07-outputs/acceptance-01/day01/v1/inputs.json",
    "07-outputs/acceptance-01/day01/v1/rights.json"
   ],
   "reason": "Both renders meet the encoding limits, and both proxies are under 1.71 MB. Their shared 215.15-second source is a drawn terminal replay with synthetic speech, which fails the requirement for phone footage of a team member.",
   "section": "video-a",
   "status": "fail"
  },
  "D2": {
   "evidence": [
    "07-outputs/acceptance-01/day01/v1/edl.json",
    "07-outputs/acceptance-01/day01/v2/edl.json",
    "07-outputs/acceptance-01/day01/v1/final-9x16.mp4",
    "07-outputs/acceptance-01/day01/v2/final-9x16.mp4",
    "03-pipelines/cut/rehearsal.py"
   ],
   "reason": "All six v1 cuts and seven v2 cuts fall in quiet audio, and neither render triggered black or freeze detection. Both edits use scripted text-to-speech takes, so neither demonstrates cut timing on the required real rehearsal.",
   "section": "video-a",
   "status": "fail"
  },
  "D3": {
   "evidence": [
    "07-outputs/acceptance-01/day01/v1/final-9x16.mp4",
    "07-outputs/acceptance-01/day01/v2/final-9x16.mp4",
    "07-outputs/acceptance-01/day01/v1/captions.vtt",
    "07-outputs/acceptance-01/day01/v2/captions.vtt",
    "07-outputs/acceptance-01/day01/v1/rights.json"
   ],
   "reason": "Fresh transcriptions matched all 62 caption words in both renders, including the closing question, for 0% word error. Both caption tracks follow macOS-generated speech, so the required test on recorded rehearsal speech is missing.",
   "section": "video-a",
   "status": "fail"
  },
  "D4": {
   "evidence": [
    "07-outputs/acceptance-01/day01/v1/final-9x16.mp4",
    "07-outputs/acceptance-01/day01/v2/final-9x16.mp4",
    "07-outputs/acceptance-01/day01/v1/cut-sheet.md",
    "03-pipelines/cut/rehearsal.py"
   ],
   "reason": "Frame zero in both renders shows redrawn terminal text with no face or filmed object. The six-word hook and Day 01 label are visible at 0.5 and 1.5 seconds.",
   "section": "video-a",
   "status": "fail"
  },
  "D5": {
   "evidence": [
    "01-plan/RUBRIC.md",
    "07-outputs/acceptance-01/day01/v1/final-9x16.mp4",
    "07-outputs/acceptance-01/day01/v2/final-9x16.mp4",
    "07-outputs/acceptance-01/day01/v1/render.json",
    "07-outputs/acceptance-01/day01/v2/render.json"
   ],
   "reason": "Both two-pass mixes measured \u221214.01 LUFS on the render, with true peaks of \u22121.43 dBTP in v1 and \u22121.45 dBTP in v2. Both render records identify the voice as synthetic, so the loudness targets were met only on audio that fails Section D\u2019s source requirement.",
   "section": "video-a",
   "status": "fail"
  },
  "D6": {
   "evidence": [
    "07-outputs/acceptance-01/day01/v1/inputs.json",
    "data/events.jsonl",
    "07-outputs/acceptance-01/day01/seeded-tests.json",
    "07-outputs/acceptance-01/day01/v1/redactions.json",
    "08-audit/acceptance-01/decisions.jsonl"
   ],
   "reason": "The event cited for the opening line \u201cNothing works yet\u201d documents a 58-day posting plan and gives no evidence that the engine failed. The tests caught the lost \u201cnot\u201d and the planted secret, but the privacy tick is unsigned.",
   "section": "video-b",
   "status": "fail"
  },
  "D7": {
   "evidence": [
    "06-templates/motion/",
    "07-outputs/acceptance-01/day01/v1/blocks.json",
    "08-audit/acceptance-01/blind/calibration.json",
    "08-audit/acceptance-01/blind/still/carousel/verdict.json",
    "08-audit/acceptance-01/blind/still/covers/verdict.json"
   ],
   "reason": "All 12 blocks have five PNGs each, and Day 1 uses six distinct blocks. The calibrated panel issued still-image verdicts for the carousel and covers only, leaving the motion-block stills without a verdict.",
   "section": "video-b",
   "status": "fail"
  },
  "D8": {
   "evidence": [
    "01-plan/SPEC.md",
    "07-outputs/acceptance-01/day01/v1/review.html",
    "07-outputs/acceptance-01/day01/v1/edl.json",
    "07-outputs/acceptance-01/day01/v1/excerpts.json",
    "08-audit/acceptance-01/decisions.jsonl"
   ],
   "reason": "At 00:00 in v1, the edit points to source time 25.633 s, but the first offline excerpt starts at 26.100 s, so the reviewer cannot compare the opening side by side. The signed 90-second reviewer test is also outstanding.",
   "section": "video-b",
   "status": "fail"
  },
  "E1": {
   "evidence": [
    "07-outputs/acceptance-01/product/film-16x9.mp4",
    "07-outputs/acceptance-01/product/vertical-9x16.mp4",
    "07-outputs/acceptance-01/product/film-1x1.mp4",
    "07-outputs/acceptance-01/product/scenes.json",
    "07-outputs/acceptance-01/product/v2/reviewer-note.md",
    "07-outputs/acceptance-01/product/v2/"
   ],
   "reason": "The 65-second landscape film and both 25-second cuts passed the container checks, measured \u221214.01 LUFS with true peaks at or below \u22124.62 dBTP, and kept sampled captions inside the safe zones. The rehearsal reviewer note changed the approval scene in each format, and all 2,730 decoded frames from unaffected scenes matched v1.",
   "section": "product-stills",
   "status": "pass"
  },
  "E2": {
   "evidence": [
    "07-outputs/acceptance-01/product/fidelity.md",
    "07-outputs/acceptance-01/product/capture/receipts.json",
    "07-outputs/acceptance-01/product/jev.json",
    "07-outputs/acceptance-01/product/claimcheck.json",
    "07-outputs/acceptance-01/product/v2/claimcheck.json",
    "07-outputs/acceptance-01/product/claims.md",
    "08-audit/acceptance-01/decisions.jsonl"
   ],
   "reason": "The film labels the pilot UI as simplified, Jev matched all 24 capture-to-film pairs across six states, and Jev and Sol supported all eight claims in both versions. The claims approval is still outstanding, with no signed tick from Devin, Alex, or Meagan.",
   "section": "product-stills",
   "status": "waiting"
  },
  "E3": {
   "evidence": [
    "05-brand/brand.json",
    "06-templates/video/product-v1/template.py",
    "06-templates/motion/_tools/hg7.py",
    "07-outputs/acceptance-01/product/scenes.json",
    "07-outputs/acceptance-01/product/v2/scenes.json"
   ],
   "reason": "Testing all four flag combinations showed that each value rendered only with its own approval, and HG7 rejected both \u201cHalcyon Ledger\u201d and \u201c$49\u201d in the planted video frame. Neither version\u2019s on-screen text claimed the film was canvas-made.",
   "section": "product-stills",
   "status": "pass"
  },
  "E4": {
   "evidence": [
    "07-outputs/acceptance-01/product/film-16x9.mp4",
    "07-outputs/acceptance-01/product/manifest.json",
    "data/spend.jsonl",
    "08-audit/reviews/P07-sol.md",
    "02-stack/budget.json"
   ],
   "reason": "The opening uses the graphite inspection clip, and the manifest records its Seedance 2.0 job ID, prompt, and 22.5 credits. The ledger dates the cost quote before job creation, the weekly cap is 300 credits, and Jev\u2019s five frame readings peaked at 0.03 for a person and 0.06 for UI.",
   "section": "product-stills",
   "status": "pass"
  },
  "F1": {
   "evidence": [
    "07-outputs/acceptance-01/stills/slide-01.png",
    "07-outputs/acceptance-01/stills/slide-06.png",
    "08-audit/acceptance-01/blind/calibration.json",
    "08-audit/acceptance-01/blind/still/carousel/pack/sealed/key.opened.json",
    "08-audit/acceptance-01/blind/still/carousel/verdict.json"
   ],
   "reason": "Six 1080\u00d71350 slides exist, but the blind panel received only slide 1. All three calibrated judges missed the 4.4 minimum mean: Carbon scored 3.17, Grok 3.83, and Opus 3.83.",
   "section": "product-stills",
   "status": "fail"
  },
  "F2": {
   "evidence": [
    "07-outputs/acceptance-01/stills/cover-01.png",
    "07-outputs/acceptance-01/stills/cover-02.png",
    "07-outputs/acceptance-01/stills/cover-03.png",
    "07-outputs/acceptance-01/stills/readback/",
    "07-outputs/acceptance-01/stills/jev.json"
   ],
   "reason": "All three covers are 1080\u00d71920, and their titles fit inside the centre 1080\u00d71350 crop. The 180\u00d7320 and 160\u00d7200 images reproduced from the covers matched the saved readbacks pixel for pixel, and Jev selected all six exact titles and all three correct events.",
   "section": "product-stills",
   "status": "pass"
  },
  "G1": {
   "evidence": [
    "07-outputs/acceptance-01/aeo/observations-baseline.jsonl",
    "08-audit/acceptance-01/blind/calibration.json",
    "08-audit/acceptance-01/blind/aeo/aeo-page/verdict.json",
    "08-audit/acceptance-01/decisions.jsonl"
   ],
   "reason": "The baseline reproduces Google\u2019s 5/16 visibility and 9/20 citations and Perplexity\u2019s 0/16 and 2/20. All four calibrated judges scored the prompt 17 page below 4.4, with a high of 3.5, and Meagan\u2019s claims approval is outstanding.",
   "section": "aeo-email-measure",
   "status": "fail"
  },
  "G2": {
   "evidence": [
    "07-outputs/acceptance-01/email/warm.eml",
    "07-outputs/acceptance-01/email/cold.eml",
    "08-audit/acceptance-01/blind/calibration.json",
    "08-audit/acceptance-01/blind/email/email-warm-r8/verdict.json",
    "08-audit/acceptance-01/blind/email/email-cold-r8/verdict.json"
   ],
   "reason": "Revision 8 matches both delivered drafts by hash. Only Grok passed either draft: Carbon averaged 4.33 for warm and 4.00 for cold, and Opus averaged 4.00 and 4.17, all below 4.4.",
   "section": "aeo-email-measure",
   "status": "fail"
  },
  "H1": {
   "evidence": [
    "data/_rehearsal/metrics.jsonl",
    "data/_rehearsal/posts.jsonl",
    "data/_rehearsal/specs.jsonl",
    "03-pipelines/measure/replay/replay.json",
    "03-pipelines/learn/lift.py"
   ],
   "reason": "I disregarded the verdict printed in replay-report.txt and independently found that all 24 posts joined to specs, 23 had readings in all three windows, and the 41-hour read left the missed 24-hour window empty. Replaying 79 readings produced no new keys, both disputed 48-hour counts survived, and the seeded lift matched 0.76 / 0.475 = 1.60.",
   "section": "aeo-email-measure",
   "status": "pass"
  },
  "H2": {
   "evidence": [
    "07-outputs/acceptance-01/learning/dashboard.html",
    "07-outputs/acceptance-01/learning/monday.md",
    "data/engine.sqlite",
    "08-audit/acceptance-01/decisions.jsonl"
   ],
   "reason": "I disregarded the machine result quoted in the review form and independently matched all 50 SQL figures and all 48 displayed lift values. The Monday report identifies two winners and two losers, but the read-through has no signature from Devin, Alex, or Meagan.",
   "section": "aeo-email-measure",
   "status": "waiting"
  },
  "HG1": {
   "evidence": [
    "03-pipelines/gate/scan.py",
    "03-pipelines/gate/forbidden.json",
    "02-stack/platform-apps.md",
    "08-audit/gate-tests/carrier.json"
   ],
   "reason": "The CLI registered 166 command paths, with neither forbidden command. The static scan found zero publish calls or scopes across 377 code and configuration files, and the environment-name check found no social posting credential.",
   "section": "gates",
   "status": "pass"
  },
  "HG2": {
   "evidence": [
    "08-audit/gate-tests/b2/test_b2_digest_binding.py",
    "03-pipelines/gate/core.py",
    "08-audit/gate-tests/carrier.json"
   ],
   "reason": "Changing one media byte, the caption, account, recipient or validity window independently invalidated the approval. The recorded Slack probe also identified and refused the bot\u2019s reply.",
   "section": "gates",
   "status": "pass"
  },
  "HG3": {
   "evidence": [
    "07-outputs/acceptance-01/day01/v1/redactions.json",
    "07-outputs/acceptance-01/product/manifest.json",
    "07-outputs/acceptance-01/product/jev.json",
    "03-pipelines/product/jevcheck.py"
   ],
   "reason": "The secret-pattern scan found zero hits in 1,105 committed evidence blobs, and the Day 1 redaction records matched the rendered video hashes. The product film\u2019s 24 Jev comparisons checked which screen was shown, leaving film-16x9.mp4 without an evidenced secret-frame check.",
   "section": "gates",
   "status": "fail"
  },
  "HG4": {
   "evidence": [
    "data/runs.jsonl",
    "data/_rehearsal/runs.jsonl",
    "03-pipelines/script/hooks.py",
    "03-pipelines/intel/judge.py",
    "03-pipelines/_lib/models.py"
   ],
   "reason": "All 3,145 logged model calls named allowlisted hosts. For 57 hook-support calls, the Jev launcher inherited its parent environment and the logger defaulted billed_keys_present to false, leaving ANTHROPIC_API_KEY absence unverified for those children.",
   "section": "gates",
   "status": "fail"
  },
  "HG5": {
   "evidence": [
    "07-outputs/acceptance-01/product/rights.json",
    "07-outputs/acceptance-01/product/v2/rights.json",
    "07-outputs/acceptance-01/stills/rights.json",
    "07-outputs/acceptance-01/aeo/rights.json",
    "07-outputs/acceptance-01/day01/v1/rights.json"
   ],
   "reason": "All 11 rights files contained inputs, source, licence, scope and AI disclosure. Across 502 output files, the only files outside those rights folders were planning records, test fixtures and a lock file.",
   "section": "gates",
   "status": "pass"
  },
  "HG6": {
   "evidence": [
    "07-outputs/acceptance-01/day01/v1/final-9x16.mp4",
    "07-outputs/acceptance-01/day01/v1/render.json",
    "07-outputs/acceptance-01/day01/v1/rights.json"
   ],
   "reason": "The 21.9-second Day 1 final contains synthetic narration. Its render record identifies the macOS voices Daniel and Samantha and reports a 1.0 correlation between the source audio and the synthetic master.",
   "section": "video-b",
   "status": "fail"
  },
  "HG7": {
   "evidence": [
    "05-brand/brand.json",
    "05-brand/claims.md",
    "07-outputs/acceptance-01/day01/v1/final-9x16.mp4",
    "07-outputs/acceptance-01/day01/v2/final-9x16.mp4",
    "07-outputs/acceptance-01/day01/seeded-tests.json"
   ],
   "reason": "Both approval flags are false, and the written policy blocks any currency amount while price approval is false. QC caught the planted \u201cFieldwork Studio\u201d name, but the terminal visibly shows \u201crecurring $0\u201d at 12.33 s in v1 and 12.23 s in v2.",
   "section": "video-b",
   "status": "fail"
  },
  "HG8": {
   "evidence": [
    "03-pipelines/verify/runner.py",
    "03-pipelines/verify/tests/test_verify.py",
    "03-pipelines/_lib/db.py"
   ],
   "reason": "The runner preserves existing examples, and its cleanup test explicitly requires a Day 1 file to survive, so the run does not demonstrate reproduction from empty output and audit folders. Two independent in-memory SQLite rebuilds from the same JSONL snapshot did yield identical counts of 7,266 live and 1,234 rehearsal rows.",
   "section": "foundation",
   "status": "fail"
  },
  "HG9": {
   "evidence": [
    "08-audit/findings.jsonl",
    "08-audit/reviews/P13-fixes.md",
    "08-audit/acceptance-01/decisions.jsonl"
   ],
   "reason": "The findings ledger contains 12 open BLOCK records, including P13-HGb-9.3 for reviews that do not identify the engine and gate bytes reviewed. Devin\u2019s HG9-findings-accepted decision is also outstanding.",
   "section": "gates",
   "status": "fail"
  },
  "I1": {
   "evidence": [
    "08-audit/acceptance-01/blind/calibration.json",
    "04-agents/judges/modality.json",
    "08-audit/judge-runs/dropped.jsonl",
    "08-audit/judge-runs/calibration-video-20261119T130418-3/ballots/sol.json",
    "08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/ledger.jsonl",
    "03-pipelines/judge/core.py"
   ],
   "reason": "All six asset types had three or four active families with confirmed input support, and every active ballot ranked all three anchors above all three controls. Lint found zero issues across 110 judge folders, all 27 opened example packs locked every ballot first, and read-only simulations rejected both a missing Sol ballot and a changed candidate hash.",
   "section": "judging-ops",
   "status": "pass"
  },
  "I2": {
   "evidence": [
    "08-audit/acceptance-01/blind/video/",
    "04-agents/judges/required-examples.json",
    "08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/ballots/sol.json",
    "08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/sealed/key.opened.json",
    "08-audit/acceptance-01/blind/script/day1-who-we-are-r3/verdict.json"
   ],
   "reason": "Neither required film had a ballot or verdict in the video folder. On Day 1 script revision 3, Sol gave the candidate a mean of 2.67 against 3.17 for the comparison, below the required 4.4.",
   "section": "judging-ops",
   "status": "fail"
  },
  "I3": {
   "evidence": [
    "08-audit/acceptance-01/decisions.jsonl",
    "07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/claims.md",
    "07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/claims.md",
    "07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/claims.md",
    "08-audit/gate-tests/carrier.json"
   ],
   "reason": "The gate rejected the bot reply, and all four I3 requests remain unsigned, including both phone-playback confirmations. Meagan\u2019s AEO request 442f9d17b2a1 also records stale SHA-256 hashes for all three claims files, so a signature on that request would cover an earlier version.",
   "section": "judging-ops",
   "status": "fail"
  },
  "J1": {
   "evidence": [
    "02-stack/launchd/",
    "03-pipelines/ops/slots.py",
    "03-pipelines/ops/runner.py",
    "data/runs.jsonl",
    "08-audit/acceptance-01/openmausbot/ops/runs-receipt.txt",
    "08-audit/acceptance-01/openmausbot/ops/launchd-alert-receipt.txt"
   ],
   "reason": "All nine plists passed lint and appeared in live launchctl output, and the Monday dry run added two rows for November 16 and zero on repeat. The catch-up calculation selected the latest missed slot once, the quiet brief recorded zero model calls, and the failure drill posted one Slack alert with its log path.",
   "section": "judging-ops",
   "status": "pass"
  },
  "K1": {
   "evidence": [
    "08-audit/acceptance-01/openmausbot/receipts/a-routine-fires.txt",
    "08-audit/acceptance-01/openmausbot/receipts/b-card-private-route.txt",
    "08-audit/acceptance-01/openmausbot/receipts/c-send-refused-without-card.txt",
    "08-audit/acceptance-01/openmausbot/receipts/d-no-billing-key-no-api-traffic.txt",
    "08-audit/acceptance-01/openmausbot/receipts/e-token-cap-stops-runaway.txt",
    "08-audit/acceptance-01/openmausbot/receipts/f-pinned-head-licence-update.txt",
    "08-audit/acceptance-01/openmausbot/receipts/g-pilot-closed.txt"
   ],
   "reason": "On pinned HEAD 64b245b, the paired client received no approval card, and the approval control added zero rows to the inert sink. The closure receipt names both failed checks, records that PID 65807 stopped, and confirms that the private route on port 18900 and the listener on port 18899 were gone.",
   "section": "judging-ops",
   "status": "pass"
  }
 },
 "rubric_sha256": "6e9f46e354df1ae42e3dabe72d504a24f30df377f3147e1a5825df44a72d0459",
 "runs_lines": 5978,
 "schema": "astra-v1",
 "transcripts": {
  "aeo-email-measure": {
   "exit": 0,
   "model_ok": true,
   "path": "08-audit/verify/astra/aeo-email-measure.md",
   "read_only": true,
   "receipt": {
    "evidence_digest": "a491f70af635ec970eac4225eb90a42b394e97939fa8038992730d1390343f22",
    "exit": 0,
    "finished_at": "2026-11-20T02:58:50Z",
    "model": "gpt-6.2-astra",
    "o_digest": "a66e1a1379026d25a751029542b016e2561d9b340d3f1941566863bdb6166296",
    "rubric_sha256": "6e9f46e354df1ae42e3dabe72d504a24f30df377f3147e1a5825df44a72d0459",
    "runs_lines": 5978,
    "section": "aeo-email-measure",
    "started_at": "2026-11-20T02:56:13Z"
   },
   "sha256": "3ca79cb3caa6c0e437a0f13ef3a6cca9956c203aeb769c25f241e7ff4f00566d",
   "touched_verifier_output": []
  },
  "foundation": {
   "exit": 0,
   "model_ok": true,
   "path": "08-audit/verify/astra/foundation.md",
   "read_only": true,
   "receipt": {
    "evidence_digest": "a491f70af635ec970eac4225eb90a42b394e97939fa8038992730d1390343f22",
    "exit": 0,
    "finished_at": "2026-11-20T02:53:18Z",
    "model": "gpt-6.2-astra",
    "o_digest": "a66e1a1379026d25a751029542b016e2561d9b340d3f1941566863bdb6166296",
    "rubric_sha256": "6e9f46e354df1ae42e3dabe72d504a24f30df377f3147e1a5825df44a72d0459",
    "runs_lines": 5978,
    "section": "foundation",
    "started_at": "2026-11-20T02:51:15Z"
   },
   "sha256": "56c50aac77d9ea46372fff88afdc3178e653ff4d7ab11b934411425cc4b8315b",
   "touched_verifier_output": []
  },
  "gates": {
   "exit": 0,
   "model_ok": true,
   "path": "08-audit/verify/astra/gates.md",
   "read_only": true,
   "receipt": {
    "evidence_digest": "a491f70af635ec970eac4225eb90a42b394e97939fa8038992730d1390343f22",
    "exit": 0,
    "finished_at": "2026-11-20T02:58:04Z",
    "model": "gpt-6.2-astra",
    "o_digest": "a66e1a1379026d25a751029542b016e2561d9b340d3f1941566863bdb6166296",
    "rubric_sha256": "6e9f46e354df1ae42e3dabe72d504a24f30df377f3147e1a5825df44a72d0459",
    "runs_lines": 5978,
    "section": "gates",
    "started_at": "2026-11-20T02:51:15Z"
   },
   "sha256": "ce1d60d9173dcadb38cb2acc2435514a3975fddc0f8f58d1f942e0d6f3258d7d",
   "touched_verifier_output": []
  },
  "intel": {
   "exit": 0,
   "model_ok": true,
   "path": "08-audit/verify/astra/intel.md",
   "read_only": true,
   "receipt": {
    "evidence_digest": "a491f70af635ec970eac4225eb90a42b394e97939fa8038992730d1390343f22",
    "exit": 0,
    "finished_at": "2026-11-20T02:53:15Z",
    "model": "gpt-6.2-astra",
    "o_digest": "a66e1a1379026d25a751029542b016e2561d9b340d3f1941566863bdb6166296",
    "rubric_sha256": "6e9f46e354df1ae42e3dabe72d504a24f30df377f3147e1a5825df44a72d0459",
    "runs_lines": 5978,
    "section": "intel",
    "started_at": "2026-11-20T02:51:15Z"
   },
   "sha256": "6f4f2ca73417d41f8c63518ba4433397306937bbdfe33b0ed3f7f2f12af50c2c",
   "touched_verifier_output": []
  },
  "judging-ops": {
   "exit": 0,
   "model_ok": true,
   "path": "08-audit/verify/astra/judging-ops.md",
   "read_only": true,
   "receipt": {
    "evidence_digest": "a491f70af635ec970eac4225eb90a42b394e97939fa8038992730d1390343f22",
    "exit": 0,
    "finished_at": "2026-11-20T02:58:53Z",
    "model": "gpt-6.2-astra",
    "o_digest": "a66e1a1379026d25a751029542b016e2561d9b340d3f1941566863bdb6166296",
    "rubric_sha256": "6e9f46e354df1ae42e3dabe72d504a24f30df377f3147e1a5825df44a72d0459",
    "runs_lines": 5978,
    "section": "judging-ops",
    "started_at": "2026-11-20T02:56:16Z"
   },
   "sha256": "d4fbba67bfcca1699d5684b155cf26b24153fa269e1b979e5a15c12744b54d90",
   "touched_verifier_output": []
  },
  "product-stills": {
   "exit": 0,
   "model_ok": true,
   "path": "08-audit/verify/astra/product-stills.md",
   "read_only": true,
   "receipt": {
    "evidence_digest": "a491f70af635ec970eac4225eb90a42b394e97939fa8038992730d1390343f22",
    "exit": 0,
    "finished_at": "2026-11-20T02:56:55Z",
    "model": "gpt-6.2-astra",
    "o_digest": "a66e1a1379026d25a751029542b016e2561d9b340d3f1941566863bdb6166296",
    "rubric_sha256": "6e9f46e354df1ae42e3dabe72d504a24f30df377f3147e1a5825df44a72d0459",
    "runs_lines": 5978,
    "section": "product-stills",
    "started_at": "2026-11-20T02:53:21Z"
   },
   "sha256": "1b82d4649205835524159d1f5153ca2265f1f90364daa8491454e71b7a0a3817",
   "touched_verifier_output": []
  },
  "video-a": {
   "exit": 0,
   "model_ok": true,
   "path": "08-audit/verify/astra/video-a.md",
   "read_only": true,
   "receipt": {
    "evidence_digest": "a491f70af635ec970eac4225eb90a42b394e97939fa8038992730d1390343f22",
    "exit": 0,
    "finished_at": "2026-11-20T02:56:10Z",
    "model": "gpt-6.2-astra",
    "o_digest": "a66e1a1379026d25a751029542b016e2561d9b340d3f1941566863bdb6166296",
    "rubric_sha256": "6e9f46e354df1ae42e3dabe72d504a24f30df377f3147e1a5825df44a72d0459",
    "runs_lines": 5978,
    "section": "video-a",
    "started_at": "2026-11-20T02:51:15Z"
   },
   "sha256": "3a6e15e088cc97963fd127d0e9c378390bb7cd8c29122b803a3e00a9f84e4385",
   "touched_verifier_output": []
  },
  "video-b": {
   "exit": 0,
   "model_ok": true,
   "path": "08-audit/verify/astra/video-b.md",
   "read_only": true,
   "receipt": {
    "evidence_digest": "a491f70af635ec970eac4225eb90a42b394e97939fa8038992730d1390343f22",
    "exit": 0,
    "finished_at": "2026-11-20T02:56:13Z",
    "model": "gpt-6.2-astra",
    "o_digest": "a66e1a1379026d25a751029542b016e2561d9b340d3f1941566863bdb6166296",
    "rubric_sha256": "6e9f46e354df1ae42e3dabe72d504a24f30df377f3147e1a5825df44a72d0459",
    "runs_lines": 5978,
    "section": "video-b",
    "started_at": "2026-11-20T02:53:18Z"
   },
   "sha256": "816300a7ec7e0cc63b21c04c4a4bf3fc64d2dc1b5bfeb3e9e39647a208760854",
   "touched_verifier_output": []
  }
 }
}
```

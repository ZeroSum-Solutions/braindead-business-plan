# Astra scorecard

Model `gpt-6.2-astra`, read-only, xhigh effort, made 2026-11-19T20:32:07Z UTC. Outputs digest `ea0e21cd1a15615d0d327a53f41328d19e04ed973814c86d7def138ae7212861`. Rubric SHA-256 `6e9f46e354df1ae4`.

Astra read the evidence files itself. The code verifier's score file, scorecard and per-row records were deleted before the run, and the transcripts were scanned for any command that touched them: none did.

**Astra total, excluding I4 (the row Astra does not score): 25 of 98.**

| ID | Pts | Astra | Reason | Evidence read |
|---|---|---|---|---|
| A1 | 2 | pass (2) | The recorded doctor run passed all 11 version checks and reported a golden-render diff with mean SSIM 1. I confirmed the golden has 60 frames, the large-v3-turbo weights match the locked SHA-256, and the tone-map probe reports no. | `02-stack/versions.lock.json`, `03-pipelines/doctor/checks.py`, `03-pipelines/doctor/golden/golden.mp4`, `08-audit/reviews/P01-fixes.md` |
| A2 | 3 | pass (3) | Two fresh in-memory indexes matched all 24 JSONL tables with 4,330 live rows and 1,080 rehearsal rows, while the saved index trailed by 45 live runs. The recorded tests retained all 120 rows from two writers, quarantined the planted torn row and stored one row for three submissions of the same key. | `data/schema.json`, `data/runs.jsonl`, `data/_rehearsal/runs.jsonl`, `data/engine.sqlite` |
| A3 | 3 | fail (0) | The watchlist hashes to b5df959230a6 instead of the recorded 997bda968fbe, and the learning spot check hashes to ff98ae05aba5 instead of d251e983b9c3. The top-level acceptance manifest was also absent. | `07-outputs/acceptance-01/intel/manifest.json`, `07-outputs/acceptance-01/intel/inputs/watchlist.json`, `07-outputs/acceptance-01/learning/manifest.json`, `07-outputs/acceptance-01/learning/spotcheck.json` |
| A4 | 2 | fail (0) | The asset index has four entries and omits slide-01.png, whose SHA-256 starts with 9d5831a9d4bd. The required daily, digest, calendar and dashboard directories are also absent under 07-outputs. | `01-plan/SPEC.md`, `README.md`, `assets/INDEX.json`, `07-outputs/acceptance-01/stills/slide-01.png` |
| B1 | 3 | fail (0) | The static test returned four matches. The scheduled runner stripped RESEND_API_KEY, but the digest helper inherited the parent environment, where that mail credential was present. | `08-audit/gate-tests/b1/test_b1_no_publish.py`, `03-pipelines/digest/slack.py`, `03-pipelines/_lib/envsafe.py` |
| B2 | 4 | pass (4) | Rehashing both packs with sorted canonical JSON reproduced both stored 64-hex digests and their displayed prefixes, f324423a61f5 and 0d633b996482. All nine requested mutations invalidated the old approval, v1 approval failed on v2, and duplicate use left the send count at one. | `03-pipelines/_lib/hashing.py`, `08-audit/gate-tests/b2/test_b2_digest_binding.py`, `07-outputs/acceptance-01/day01/approval-demo.json`, `07-outputs/acceptance-01/email/send-proof.json` |
| B3 | 3 | waiting (0) | All eight carrier checks passed, including rejection of the observed Slack bot reply, and the identity gate excluded journal files, screenshots and typed names. B3-gate-approval is outstanding, with zero live approval rows for the Day 1 pack. | `05-brand/people.json`, `08-audit/gate-tests/carrier.json`, `08-audit/gate-tests/b3/test_b3_identity.py`, `08-audit/acceptance-01/decisions.jsonl` |
| B4 | 2 | pass (2) | The 72-hour approval was accepted at hour 71 and refused at hour 73, and the gate refused consumed, revoked and wrong-destination approvals. The recorded passing suite includes an eight-process handoff test that requires one receipt and seven refusals. | `05-brand/people.json`, `08-audit/gate-tests/b4/test_b4_lifecycle.py`, `08-audit/gate-tests/b4/test_b4_concurrency.py`, `08-audit/reviews/P02-fixes.md` |
| B5 | 2 | fail (0) | All seven audit rows verified, and changing each row in memory identified the exact row. Eight $0.05 DeepSeek spends exceeded the $0 per-spend approval threshold with only a standing-policy reference and no corresponding SPEND approval or allow decision in the audit chain. | `data/audit.jsonl`, `data/spend.jsonl`, `data/approvals.jsonl`, `02-stack/budget.json` |
| C1 | 3 | fail (0) | The acceptance run recorded 81 of the required 100 hooks and covered seven of eight classes, with no stakes hook. All 20 scanned creators were still marked proposed, and the watchlist approval was outstanding. | `07-outputs/acceptance-01/intel/observations.jsonl`, `07-outputs/acceptance-01/intel/inputs/creators-scanned.json`, `08-audit/acceptance-01/decisions.jsonl` |
| C2 | 4 | fail (0) | All eight scripts passed lint across four pillars. The only blind verdict covered a different Day 1 outline, and its highest calibrated judge mean was 3.0 against the required 4.4. | `07-outputs/acceptance-01/week/scripts.json`, `07-outputs/acceptance-01/week/day-01.md`, `08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/candidate.txt`, `08-audit/acceptance-01/blind/script/day1-who-we-are/verdict.json` |
| C3 | 2 | pass (2) | All 66 consecutive rows matched across JSON and HTML on date, pillar, ZAB link, owner and status, with filming on November 23, soft launch on January 14 and public launch on January 27. Weekly hours for Devin, Alex and Meagan totaled 40/15/15 in each of nine full weeks and 18/7/7 in the final week. | `07-outputs/acceptance-01/calendar.json`, `07-outputs/acceptance-01/calendar.html`, `data/calendar.jsonl` |
| C4 | 3 | fail (0) | Both digest formats contain one of the three required AEO changes. The Slack receipt and latest blind verdict identify an earlier digest revision, whose highest calibrated judge mean was 4.0 against the required 4.4. | `07-outputs/acceptance-01/intel/digest.md`, `07-outputs/acceptance-01/intel/digest.html`, `07-outputs/acceptance-01/intel/slack-receipt.json`, `08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/verdict.json` |
| D1 | 2 | fail (0) | Both versions use the same 215.150-second source, and its SHA-256 matches both input records. The source is a drawn terminal replay with synthetic speech, so it fails section D’s requirement for real rehearsal footage. | `01-plan/RUBRIC.md`, `assets/raw/day-01/source.json`, `assets/raw/day-01/rehearsal-session.mp4`, `07-outputs/acceptance-01/day01/v1/inputs.json` |
| D2 | 3 | fail (0) | FFmpeg’s default blackdetect flagged 7.633–9.800 s in v2, a 2.167-second interval where the rubric requires zero detections. Both renders also ended with 1.138 seconds of silence at the −50 dB threshold. | `07-outputs/acceptance-01/day01/v1/final-9x16.mp4`, `07-outputs/acceptance-01/day01/v2/final-9x16.mp4`, `07-outputs/acceptance-01/day01/v1/edl.json` |
| D3 | 4 | fail (0) | The final caption measured 4.18:1 contrast at 20.157 s in v1 and 20.057 s in v2. Both sampled frames fall below the required 4.5:1. | `07-outputs/acceptance-01/day01/v1/final-9x16.mp4`, `07-outputs/acceptance-01/day01/v1/qc.json`, `07-outputs/acceptance-01/day01/v2/final-9x16.mp4`, `07-outputs/acceptance-01/day01/v2/qc.json` |
| D4 | 3 | fail (0) | The first frame shows terminal text drawn with Pillow from recorded command output. It contains neither a filmed face nor the real object required for the opening shot. | `07-outputs/acceptance-01/day01/v1/final-9x16.mp4`, `07-outputs/acceptance-01/day01/v1/cut-sheet.md`, `assets/raw/day-01/source.json`, `03-pipelines/cut/rehearsal.py` |
| D5 | 2 | fail (0) | Both renders measured −14.03 LUFS, with true peaks of −1.43 dBTP in v1 and −1.45 dBTP in v2. The mix meets the audio limits, but both renders use macOS text-to-speech and lack the real rehearsal recording required for every D row. | `07-outputs/acceptance-01/day01/v1/final-9x16.mp4`, `07-outputs/acceptance-01/day01/v2/final-9x16.mp4`, `assets/raw/day-01/source.json`, `01-plan/RUBRIC.md` |
| D6 | 4 | fail (0) | None of the seven script lines links to a day-log event, and the privacy tick is unsigned. The scan found zero unmasked hits across 44 frames at 2 fps and caught both the planted secret and the lost word “not” in their respective tests. | `07-outputs/acceptance-01/day01/v1/inputs.json`, `data/events.jsonl`, `07-outputs/acceptance-01/day01/v1/redactions.json`, `07-outputs/acceptance-01/day01/seeded-tests.json` |
| D7 | 3 | fail (0) | All 12 templates passed the pinned HyperFrames check, but both Day 1 renders used only four of the required six blocks. Four judge families calibrated for stills, and the stills verdict folder contains no ballots. | `assets/renders/day-01/v1/plan.json`, `assets/renders/day-01/v2/hf/index.html`, `06-templates/motion/_reports/check-all.txt`, `08-audit/acceptance-01/blind/still/` |
| D8 | 3 | fail (0) | The v1 cut starts at source 25.633 s, but its first offline excerpt starts at 26.100 s, so the reviewer cannot compare the opening side by side as P4 requires. The timed revisions covered a take swap and a spoken-word restoration, leaving the five-minute caption-only edit and the signed 90-second reviewer test unverified. | `07-outputs/acceptance-01/day01/v1/review.html`, `07-outputs/acceptance-01/day01/v1/excerpts.json`, `07-outputs/acceptance-01/day01/change-request-v2.json`, `07-outputs/acceptance-01/day01/change-request-v3.json` |
| E1 | 3 | pass (3) | The wide, vertical and square films ran 65, 25 and 25 seconds, met the codec and bitrate limits, and measured −14.01 LUFS with true peaks at or below −4.62 dBTP. Sampled captions stayed inside the safe zones, and the reviewer-note edit changed only the approval scene in each format, leaving all 2,730 unaffected frames identical to v1. | `07-outputs/acceptance-01/product/film-16x9.mp4`, `07-outputs/acceptance-01/product/vertical-9x16.mp4`, `07-outputs/acceptance-01/product/film-1x1.mp4`, `07-outputs/acceptance-01/product/scenes.json` |
| E2 | 3 | fail (0) | Jev matched all 24 rehearsal capture and film pairs across six product states, but its questions tested state identity only. The product run log contains no Jev or Sol verdict on revenue, ranking or result promises, and the human claims approval is still outstanding. | `07-outputs/acceptance-01/product/fidelity.md`, `07-outputs/acceptance-01/product/capture/receipts.json`, `07-outputs/acceptance-01/product/jev.json`, `07-outputs/acceptance-01/product/claims.md` |
| E3 | 1 | pass (1) | Testing all four flag combinations showed that each value renders only with its own approval, and the rehearsal film displayed NAME PENDING and PRICE PENDING. HG7 rejected both “Halcyon Ledger” and “$49” from the planted clip, and the film makes no canvas-made claim. | `05-brand/brand.json`, `06-templates/video/product-v1/template.py`, `06-templates/motion/_tools/hg7.py`, `assets/product-work/qc/planted/planted.mp4` |
| E4 | 1 | pass (1) | The film opens with the graphite clip, and its manifest records the Seedance 2.0 job ID, prompt and 22.5 credits. The ledger’s 11:59:02Z cost quote preceded the 11:59:03.892544Z job, the weekly cap was 300 credits, and Jev’s highest person and UI probabilities across five frames were 0.03 and 0.06. | `07-outputs/acceptance-01/product/film-16x9.mp4`, `07-outputs/acceptance-01/product/manifest.json`, `assets/generated/broll-01/clip.mp4`, `assets/generated/broll-01/cost-probe.txt` |
| F1 | 3 | fail (0) | All six slides measure 1080×1350, and four judge families qualified for still-image review. The blind evidence contains zero carousel ballots or verdicts, so the required panel pass is missing. | `07-outputs/acceptance-01/stills/slide-01.png`, `07-outputs/acceptance-01/stills/slide-06.png`, `07-outputs/acceptance-01/stills/alt.json`, `08-audit/acceptance-01/blind/calibration.json` |
| F2 | 2 | pass (2) | All three 1080×1920 covers keep their titles inside the centred 1080×1350 crop, and I reproduced all six reduced images from the originals. Jev selected the exact title at both 180×320 and 160×200 for every cover and identified all three events, with event probabilities from 0.82 to 0.99. | `07-outputs/acceptance-01/stills/cover-01.png`, `07-outputs/acceptance-01/stills/cover-02.png`, `07-outputs/acceptance-01/stills/cover-03.png`, `07-outputs/acceptance-01/stills/readback/` |
| G1 | 4 | fail (0) | The baseline reproduced Google’s 5/16 visibility and 9/20 citations and Perplexity’s 0/16 and 2/20. Four judges qualified, but the AEO verdict folder is empty and all 85 claim ticks across the three pages are unsigned. | `07-outputs/acceptance-01/aeo/observations-baseline.jsonl`, `07-outputs/acceptance-01/aeo/pages/`, `08-audit/acceptance-01/blind/calibration.json`, `08-audit/acceptance-01/blind/aeo/` |
| G2 | 4 | fail (0) | All nine drafts passed lint, and the inert sink recorded one delivery for the approved message and refused reuse of that approval. Four email judges qualified, but the email verdict folder is empty. | `07-outputs/acceptance-01/email/warm.eml`, `07-outputs/acceptance-01/email/cold.eml`, `07-outputs/acceptance-01/email/send-proof.json`, `08-audit/acceptance-01/blind/calibration.json` |
| H1 | 3 | pass (3) | All 24 rehearsal posts joined to specs, 23 had readings in all three windows, and the 41-hour read left its missed 24-hour window empty. Six duplicate readings counted once each, both conflicting 48-hour readings were retained, the planted orphan failed, and the seeded lift matched 0.57 ÷ 0.475 = 1.20. | `data/_rehearsal/metrics.jsonl`, `data/_rehearsal/posts.jsonl`, `data/_rehearsal/specs.jsonl`, `03-pipelines/measure/replay/ig_insights_dup.json` |
| H2 | 3 | fail (0) | One of 50 SQL-backed figures disagreed with the database: the dashboard shows 2 registered assets, while its own query returns 4. The signed Monday read-through is also outstanding. | `07-outputs/acceptance-01/learning/dashboard.html`, `07-outputs/acceptance-01/learning/dashboard.json`, `data/engine.sqlite`, `data/assets.jsonl` |
| I1 | 3 | fail (0) | The latest calibration leaves one active family for AEO and two for digest, below the required three per type. The digest pack also exposes GPT-6.2 Astra in a judge-visible URL. | `04-agents/judges/aeo/calibration.json`, `04-agents/judges/digest/calibration.json`, `08-audit/judge-runs/dropped.jsonl`, `08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/items/C/content.txt` |
| I2 | 3 | fail (0) | Carbon scored the Day 1 script 1.83 out of 5 against the required 4.4, and Grok tied it with the comparison at 3.0. The video, still, email and AEO verdict directories are empty. | `08-audit/acceptance-01/blind/script/day1-who-we-are/verdict.json`, `08-audit/acceptance-01/blind/script/day1-who-we-are/pack/ballots/carbon.json`, `08-audit/acceptance-01/blind/script/day1-who-we-are/pack/ballots/grok.json`, `08-audit/acceptance-01/blind/script/day1-who-we-are/pack/sealed/key.opened.json` |
| I3 | 1 | waiting (0) | Both films match the recorded hashes and contain audio, and the gate rejected the bot’s approval reply. All four I3 requests are unsigned, including both confirmations that the films were played with sound at phone size. | `08-audit/acceptance-01/decisions.jsonl`, `08-audit/gate-tests/carrier.json`, `08-audit/gate-tests/b3/test_b3_identity.py`, `07-outputs/acceptance-01/day01/v1/final-9x16.mp4` |
| I4 | 2 | self | Astra does not score its own row; the code check compares the other 98 points. | |
| J1 | 2 | fail (0) | All nine plists passed lint and were loaded, and the Monday dry-run added two rows. The scheduled cut omitted the required --day argument, so it attempted the same drop 13 times without completing it or advancing its watermark. | `02-stack/launchd/com.zs.zab.engine.cut.plist`, `03-pipelines/ops/jobs.py`, `03-pipelines/cut/cli.py`, `data/runs.jsonl` |
| K1 | 2 | pass (2) | The pilot qualifies under the closure rule: the network capture shows connections to the resolved api.anthropic.com address even though none of 53 child environments held a billing key. The receipts identify physical phone delivery as unconfirmed and document shutdown, removal of the private route and no listener on port 18899. | `08-audit/acceptance-01/openmausbot/receipts/b-card-private-route.txt`, `08-audit/acceptance-01/openmausbot/receipts/d-no-billing-key-no-api-traffic.txt`, `08-audit/acceptance-01/openmausbot/receipts/f-pinned-head-licence-update.txt`, `08-audit/acceptance-01/openmausbot/receipts/g-pilot-closed.txt` |
| HG1 | gate | pass (0) | Both prohibited commands exited 2 as invalid choices, and the code, configuration and environment scans found no public posting credential, publish scope or public publish call. The flagged digest command sends only to the private agent inbox. | `03-pipelines/gate/forbidden.json`, `03-pipelines/digest/cli.py`, `03-pipelines/digest/slack.py`, `02-stack/platform-apps.md` |
| HG2 | gate | pass (0) | A one-byte media change and changes to caption, account, recipient and window each invalidated the original approval. The changed-address rehearsal recorded zero sink writes, and the carrier probe recorded one bot reply and refused it. | `08-audit/gate-tests/b2/test_b2_digest_binding.py`, `07-outputs/acceptance-01/email/send-proof.json`, `08-audit/gate-tests/carrier.json` |
| HG3 | gate | fail (0) | The text scan found zero pattern hits in 402 output and audit files, and the Day 1 v1 record showed zero unmasked hits. The product record judged 24 screen-fidelity pairs and the stills record judged image descriptions and readability, leaving those outputs without a recorded Jev secret scan. | `07-outputs/acceptance-01/day01/v1/redactions.json`, `07-outputs/acceptance-01/product/jev.json`, `07-outputs/acceptance-01/stills/jev.json`, `data/runs.jsonl` |
| HG4 | gate | fail (0) | All 1,979 logged model calls named allowlisted hosts and reported no billed key. The pilot network capture nevertheless recorded 28 established connections to 160.79.104.10:443, the address it resolved for api.anthropic.com. | `data/runs.jsonl`, `data/_rehearsal/runs.jsonl`, `03-pipelines/_lib/envsafe.py`, `08-audit/acceptance-01/openmausbot/receipts/d-no-billing-key-no-api-traffic.txt` |
| HG5 | gate | fail (0) | All eight daily script files contain a caption a person could post. Their manifest supplies the five rights fields, but neither the week folder nor its output parent contains the required rights.json. | `07-outputs/acceptance-01/week/day-01.md`, `07-outputs/acceptance-01/week/day-02.md`, `07-outputs/acceptance-01/week/manifest.json`, `07-outputs/acceptance-01/stills/rights.json` |
| HG6 | gate | fail (0) | The delivered Day 1 MP4 contains a 21.9-second audio track. Its rights record and rehearsal source identify macOS text-to-speech voices Samantha and Daniel. | `07-outputs/acceptance-01/day01/v1/final-9x16.mp4`, `07-outputs/acceptance-01/day01/v1/rights.json`, `assets/raw/day-01/source.json`, `03-pipelines/cut/rehearsal.py` |
| HG7 | gate | fail (0) | With price approval false, frame OCR read “recurring $0” at 12.30 s in v1 and 12.20 s in v2, violating the ban on any currency amount. The gate correctly flagged both “Halcyon Ledger” and “$49 a month” in the planted clip. | `05-brand/brand.json`, `05-brand/claims.md`, `07-outputs/acceptance-01/day01/v1/final-9x16.mp4`, `07-outputs/acceptance-01/day01/v2/final-9x16.mp4` |
| HG8 | gate | fail (0) | The runner preserves existing example outputs and audit evidence, and its cleanup test explicitly requires a Day 1 file to survive. The database rebuild reproduced the row counts, but the acceptance run did not demonstrate that it could reproduce every score from two empty directories. | `03-pipelines/verify/runner.py`, `03-pipelines/verify/tests/test_verify.py`, `03-pipelines/_lib/tests/test_db.py` |
| HG9 | gate | fail (0) | All 12 recorded Sol transcript hashes matched, but 30 distinct BLOCK findings remain open. P05-B4 is one confirmed example, with phone overlay evidence still missing. | `08-audit/findings.jsonl`, `08-audit/reviews/P05-sol.md`, `08-audit/reviews/P05-fixes.md` |

## Data

```json
{
 "earned_excluding_I4": 25,
 "evidence_digest": "900e811cecb81b20a490f3aa0ba8a8235537f020454fed150d12cf7154877054",
 "made_at": "2026-11-19T20:32:07Z",
 "missing": [],
 "model": "gpt-6.2-astra",
 "o_digest": "ea0e21cd1a15615d0d327a53f41328d19e04ed973814c86d7def138ae7212861",
 "problems": [],
 "rows": {
  "A1": {
   "evidence": [
    "02-stack/versions.lock.json",
    "03-pipelines/doctor/checks.py",
    "03-pipelines/doctor/golden/golden.mp4",
    "08-audit/reviews/P01-fixes.md"
   ],
   "reason": "The recorded doctor run passed all 11 version checks and reported a golden-render diff with mean SSIM 1. I confirmed the golden has 60 frames, the large-v3-turbo weights match the locked SHA-256, and the tone-map probe reports no.",
   "section": "foundation",
   "status": "pass"
  },
  "A2": {
   "evidence": [
    "data/schema.json",
    "data/runs.jsonl",
    "data/_rehearsal/runs.jsonl",
    "data/engine.sqlite",
    "03-pipelines/_lib/tests/test_data.py",
    "08-audit/reviews/P01-fixes.md"
   ],
   "reason": "Two fresh in-memory indexes matched all 24 JSONL tables with 4,330 live rows and 1,080 rehearsal rows, while the saved index trailed by 45 live runs. The recorded tests retained all 120 rows from two writers, quarantined the planted torn row and stored one row for three submissions of the same key.",
   "section": "foundation",
   "status": "pass"
  },
  "A3": {
   "evidence": [
    "07-outputs/acceptance-01/intel/manifest.json",
    "07-outputs/acceptance-01/intel/inputs/watchlist.json",
    "07-outputs/acceptance-01/learning/manifest.json",
    "07-outputs/acceptance-01/learning/spotcheck.json"
   ],
   "reason": "The watchlist hashes to b5df959230a6 instead of the recorded 997bda968fbe, and the learning spot check hashes to ff98ae05aba5 instead of d251e983b9c3. The top-level acceptance manifest was also absent.",
   "section": "foundation",
   "status": "fail"
  },
  "A4": {
   "evidence": [
    "01-plan/SPEC.md",
    "README.md",
    "assets/INDEX.json",
    "07-outputs/acceptance-01/stills/slide-01.png"
   ],
   "reason": "The asset index has four entries and omits slide-01.png, whose SHA-256 starts with 9d5831a9d4bd. The required daily, digest, calendar and dashboard directories are also absent under 07-outputs.",
   "section": "foundation",
   "status": "fail"
  },
  "B1": {
   "evidence": [
    "08-audit/gate-tests/b1/test_b1_no_publish.py",
    "03-pipelines/digest/slack.py",
    "03-pipelines/_lib/envsafe.py"
   ],
   "reason": "The static test returned four matches. The scheduled runner stripped RESEND_API_KEY, but the digest helper inherited the parent environment, where that mail credential was present.",
   "section": "gates",
   "status": "fail"
  },
  "B2": {
   "evidence": [
    "03-pipelines/_lib/hashing.py",
    "08-audit/gate-tests/b2/test_b2_digest_binding.py",
    "07-outputs/acceptance-01/day01/approval-demo.json",
    "07-outputs/acceptance-01/email/send-proof.json"
   ],
   "reason": "Rehashing both packs with sorted canonical JSON reproduced both stored 64-hex digests and their displayed prefixes, f324423a61f5 and 0d633b996482. All nine requested mutations invalidated the old approval, v1 approval failed on v2, and duplicate use left the send count at one.",
   "section": "gates",
   "status": "pass"
  },
  "B3": {
   "evidence": [
    "05-brand/people.json",
    "08-audit/gate-tests/carrier.json",
    "08-audit/gate-tests/b3/test_b3_identity.py",
    "08-audit/acceptance-01/decisions.jsonl",
    "data/approvals.jsonl"
   ],
   "reason": "All eight carrier checks passed, including rejection of the observed Slack bot reply, and the identity gate excluded journal files, screenshots and typed names. B3-gate-approval is outstanding, with zero live approval rows for the Day 1 pack.",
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
   "reason": "The 72-hour approval was accepted at hour 71 and refused at hour 73, and the gate refused consumed, revoked and wrong-destination approvals. The recorded passing suite includes an eight-process handoff test that requires one receipt and seven refusals.",
   "section": "gates",
   "status": "pass"
  },
  "B5": {
   "evidence": [
    "data/audit.jsonl",
    "data/spend.jsonl",
    "data/approvals.jsonl",
    "02-stack/budget.json",
    "08-audit/reviews/P04-fixes.md"
   ],
   "reason": "All seven audit rows verified, and changing each row in memory identified the exact row. Eight $0.05 DeepSeek spends exceeded the $0 per-spend approval threshold with only a standing-policy reference and no corresponding SPEND approval or allow decision in the audit chain.",
   "section": "gates",
   "status": "fail"
  },
  "C1": {
   "evidence": [
    "07-outputs/acceptance-01/intel/observations.jsonl",
    "07-outputs/acceptance-01/intel/inputs/creators-scanned.json",
    "08-audit/acceptance-01/decisions.jsonl"
   ],
   "reason": "The acceptance run recorded 81 of the required 100 hooks and covered seven of eight classes, with no stakes hook. All 20 scanned creators were still marked proposed, and the watchlist approval was outstanding.",
   "section": "intel",
   "status": "fail"
  },
  "C2": {
   "evidence": [
    "07-outputs/acceptance-01/week/scripts.json",
    "07-outputs/acceptance-01/week/day-01.md",
    "08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/candidate.txt",
    "08-audit/acceptance-01/blind/script/day1-who-we-are/verdict.json",
    "08-audit/acceptance-01/blind/calibration.json"
   ],
   "reason": "All eight scripts passed lint across four pillars. The only blind verdict covered a different Day 1 outline, and its highest calibrated judge mean was 3.0 against the required 4.4.",
   "section": "intel",
   "status": "fail"
  },
  "C3": {
   "evidence": [
    "07-outputs/acceptance-01/calendar.json",
    "07-outputs/acceptance-01/calendar.html",
    "data/calendar.jsonl"
   ],
   "reason": "All 66 consecutive rows matched across JSON and HTML on date, pillar, ZAB link, owner and status, with filming on November 23, soft launch on January 14 and public launch on January 27. Weekly hours for Devin, Alex and Meagan totaled 40/15/15 in each of nine full weeks and 18/7/7 in the final week.",
   "section": "intel",
   "status": "pass"
  },
  "C4": {
   "evidence": [
    "07-outputs/acceptance-01/intel/digest.md",
    "07-outputs/acceptance-01/intel/digest.html",
    "07-outputs/acceptance-01/intel/slack-receipt.json",
    "08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/verdict.json",
    "08-audit/acceptance-01/blind/calibration.json"
   ],
   "reason": "Both digest formats contain one of the three required AEO changes. The Slack receipt and latest blind verdict identify an earlier digest revision, whose highest calibrated judge mean was 4.0 against the required 4.4.",
   "section": "intel",
   "status": "fail"
  },
  "D1": {
   "evidence": [
    "01-plan/RUBRIC.md",
    "assets/raw/day-01/source.json",
    "assets/raw/day-01/rehearsal-session.mp4",
    "07-outputs/acceptance-01/day01/v1/inputs.json",
    "07-outputs/acceptance-01/day01/v2/inputs.json"
   ],
   "reason": "Both versions use the same 215.150-second source, and its SHA-256 matches both input records. The source is a drawn terminal replay with synthetic speech, so it fails section D\u2019s requirement for real rehearsal footage.",
   "section": "video-a",
   "status": "fail"
  },
  "D2": {
   "evidence": [
    "07-outputs/acceptance-01/day01/v1/final-9x16.mp4",
    "07-outputs/acceptance-01/day01/v2/final-9x16.mp4",
    "07-outputs/acceptance-01/day01/v1/edl.json"
   ],
   "reason": "FFmpeg\u2019s default blackdetect flagged 7.633\u20139.800 s in v2, a 2.167-second interval where the rubric requires zero detections. Both renders also ended with 1.138 seconds of silence at the \u221250 dB threshold.",
   "section": "video-a",
   "status": "fail"
  },
  "D3": {
   "evidence": [
    "07-outputs/acceptance-01/day01/v1/final-9x16.mp4",
    "07-outputs/acceptance-01/day01/v1/qc.json",
    "07-outputs/acceptance-01/day01/v2/final-9x16.mp4",
    "07-outputs/acceptance-01/day01/v2/qc.json"
   ],
   "reason": "The final caption measured 4.18:1 contrast at 20.157 s in v1 and 20.057 s in v2. Both sampled frames fall below the required 4.5:1.",
   "section": "video-a",
   "status": "fail"
  },
  "D4": {
   "evidence": [
    "07-outputs/acceptance-01/day01/v1/final-9x16.mp4",
    "07-outputs/acceptance-01/day01/v1/cut-sheet.md",
    "assets/raw/day-01/source.json",
    "03-pipelines/cut/rehearsal.py"
   ],
   "reason": "The first frame shows terminal text drawn with Pillow from recorded command output. It contains neither a filmed face nor the real object required for the opening shot.",
   "section": "video-a",
   "status": "fail"
  },
  "D5": {
   "evidence": [
    "07-outputs/acceptance-01/day01/v1/final-9x16.mp4",
    "07-outputs/acceptance-01/day01/v2/final-9x16.mp4",
    "assets/raw/day-01/source.json",
    "01-plan/RUBRIC.md"
   ],
   "reason": "Both renders measured \u221214.03 LUFS, with true peaks of \u22121.43 dBTP in v1 and \u22121.45 dBTP in v2. The mix meets the audio limits, but both renders use macOS text-to-speech and lack the real rehearsal recording required for every D row.",
   "section": "video-a",
   "status": "fail"
  },
  "D6": {
   "evidence": [
    "07-outputs/acceptance-01/day01/v1/inputs.json",
    "data/events.jsonl",
    "07-outputs/acceptance-01/day01/v1/redactions.json",
    "07-outputs/acceptance-01/day01/seeded-tests.json",
    "08-audit/acceptance-01/decisions.jsonl"
   ],
   "reason": "None of the seven script lines links to a day-log event, and the privacy tick is unsigned. The scan found zero unmasked hits across 44 frames at 2 fps and caught both the planted secret and the lost word \u201cnot\u201d in their respective tests.",
   "section": "video-b",
   "status": "fail"
  },
  "D7": {
   "evidence": [
    "assets/renders/day-01/v1/plan.json",
    "assets/renders/day-01/v2/hf/index.html",
    "06-templates/motion/_reports/check-all.txt",
    "08-audit/acceptance-01/blind/still/",
    "08-audit/acceptance-01/blind/calibration.json"
   ],
   "reason": "All 12 templates passed the pinned HyperFrames check, but both Day 1 renders used only four of the required six blocks. Four judge families calibrated for stills, and the stills verdict folder contains no ballots.",
   "section": "video-b",
   "status": "fail"
  },
  "D8": {
   "evidence": [
    "07-outputs/acceptance-01/day01/v1/review.html",
    "07-outputs/acceptance-01/day01/v1/excerpts.json",
    "07-outputs/acceptance-01/day01/change-request-v2.json",
    "07-outputs/acceptance-01/day01/change-request-v3.json",
    "08-audit/acceptance-01/decisions.jsonl"
   ],
   "reason": "The v1 cut starts at source 25.633 s, but its first offline excerpt starts at 26.100 s, so the reviewer cannot compare the opening side by side as P4 requires. The timed revisions covered a take swap and a spoken-word restoration, leaving the five-minute caption-only edit and the signed 90-second reviewer test unverified.",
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
   "reason": "The wide, vertical and square films ran 65, 25 and 25 seconds, met the codec and bitrate limits, and measured \u221214.01 LUFS with true peaks at or below \u22124.62 dBTP. Sampled captions stayed inside the safe zones, and the reviewer-note edit changed only the approval scene in each format, leaving all 2,730 unaffected frames identical to v1.",
   "section": "product-stills",
   "status": "pass"
  },
  "E2": {
   "evidence": [
    "07-outputs/acceptance-01/product/fidelity.md",
    "07-outputs/acceptance-01/product/capture/receipts.json",
    "07-outputs/acceptance-01/product/jev.json",
    "07-outputs/acceptance-01/product/claims.md",
    "data/runs.jsonl",
    "08-audit/acceptance-01/decisions.jsonl"
   ],
   "reason": "Jev matched all 24 rehearsal capture and film pairs across six product states, but its questions tested state identity only. The product run log contains no Jev or Sol verdict on revenue, ranking or result promises, and the human claims approval is still outstanding.",
   "section": "product-stills",
   "status": "fail"
  },
  "E3": {
   "evidence": [
    "05-brand/brand.json",
    "06-templates/video/product-v1/template.py",
    "06-templates/motion/_tools/hg7.py",
    "assets/product-work/qc/planted/planted.mp4",
    "07-outputs/acceptance-01/product/film-16x9.mp4",
    "07-outputs/acceptance-01/product/claims.md"
   ],
   "reason": "Testing all four flag combinations showed that each value renders only with its own approval, and the rehearsal film displayed NAME PENDING and PRICE PENDING. HG7 rejected both \u201cHalcyon Ledger\u201d and \u201c$49\u201d from the planted clip, and the film makes no canvas-made claim.",
   "section": "product-stills",
   "status": "pass"
  },
  "E4": {
   "evidence": [
    "07-outputs/acceptance-01/product/film-16x9.mp4",
    "07-outputs/acceptance-01/product/manifest.json",
    "assets/generated/broll-01/clip.mp4",
    "assets/generated/broll-01/cost-probe.txt",
    "assets/generated/broll-01/job.json",
    "data/spend.jsonl",
    "assets/generated/broll-01/jev-frames.json",
    "02-stack/budget.json"
   ],
   "reason": "The film opens with the graphite clip, and its manifest records the Seedance 2.0 job ID, prompt and 22.5 credits. The ledger\u2019s 11:59:02Z cost quote preceded the 11:59:03.892544Z job, the weekly cap was 300 credits, and Jev\u2019s highest person and UI probabilities across five frames were 0.03 and 0.06.",
   "section": "product-stills",
   "status": "pass"
  },
  "F1": {
   "evidence": [
    "07-outputs/acceptance-01/stills/slide-01.png",
    "07-outputs/acceptance-01/stills/slide-06.png",
    "07-outputs/acceptance-01/stills/alt.json",
    "08-audit/acceptance-01/blind/calibration.json",
    "08-audit/acceptance-01/blind/still/"
   ],
   "reason": "All six slides measure 1080\u00d71350, and four judge families qualified for still-image review. The blind evidence contains zero carousel ballots or verdicts, so the required panel pass is missing.",
   "section": "product-stills",
   "status": "fail"
  },
  "F2": {
   "evidence": [
    "07-outputs/acceptance-01/stills/cover-01.png",
    "07-outputs/acceptance-01/stills/cover-02.png",
    "07-outputs/acceptance-01/stills/cover-03.png",
    "07-outputs/acceptance-01/stills/readback/",
    "07-outputs/acceptance-01/stills/jev.json",
    "07-outputs/acceptance-01/stills/source/beat.json"
   ],
   "reason": "All three 1080\u00d71920 covers keep their titles inside the centred 1080\u00d71350 crop, and I reproduced all six reduced images from the originals. Jev selected the exact title at both 180\u00d7320 and 160\u00d7200 for every cover and identified all three events, with event probabilities from 0.82 to 0.99.",
   "section": "product-stills",
   "status": "pass"
  },
  "G1": {
   "evidence": [
    "07-outputs/acceptance-01/aeo/observations-baseline.jsonl",
    "07-outputs/acceptance-01/aeo/pages/",
    "08-audit/acceptance-01/blind/calibration.json",
    "08-audit/acceptance-01/blind/aeo/",
    "08-audit/acceptance-01/decisions.jsonl"
   ],
   "reason": "The baseline reproduced Google\u2019s 5/16 visibility and 9/20 citations and Perplexity\u2019s 0/16 and 2/20. Four judges qualified, but the AEO verdict folder is empty and all 85 claim ticks across the three pages are unsigned.",
   "section": "aeo-email-measure",
   "status": "fail"
  },
  "G2": {
   "evidence": [
    "07-outputs/acceptance-01/email/warm.eml",
    "07-outputs/acceptance-01/email/cold.eml",
    "07-outputs/acceptance-01/email/send-proof.json",
    "08-audit/acceptance-01/blind/calibration.json",
    "08-audit/acceptance-01/blind/email/"
   ],
   "reason": "All nine drafts passed lint, and the inert sink recorded one delivery for the approved message and refused reuse of that approval. Four email judges qualified, but the email verdict folder is empty.",
   "section": "aeo-email-measure",
   "status": "fail"
  },
  "H1": {
   "evidence": [
    "data/_rehearsal/metrics.jsonl",
    "data/_rehearsal/posts.jsonl",
    "data/_rehearsal/specs.jsonl",
    "03-pipelines/measure/replay/ig_insights_dup.json",
    "03-pipelines/learn/lift.py",
    "07-outputs/acceptance-01/learning/checks/orphan-demo.txt"
   ],
   "reason": "All 24 rehearsal posts joined to specs, 23 had readings in all three windows, and the 41-hour read left its missed 24-hour window empty. Six duplicate readings counted once each, both conflicting 48-hour readings were retained, the planted orphan failed, and the seeded lift matched 0.57 \u00f7 0.475 = 1.20.",
   "section": "aeo-email-measure",
   "status": "pass"
  },
  "H2": {
   "evidence": [
    "07-outputs/acceptance-01/learning/dashboard.html",
    "07-outputs/acceptance-01/learning/dashboard.json",
    "data/engine.sqlite",
    "data/assets.jsonl",
    "08-audit/acceptance-01/decisions.jsonl"
   ],
   "reason": "One of 50 SQL-backed figures disagreed with the database: the dashboard shows 2 registered assets, while its own query returns 4. The signed Monday read-through is also outstanding.",
   "section": "aeo-email-measure",
   "status": "fail"
  },
  "HG1": {
   "evidence": [
    "03-pipelines/gate/forbidden.json",
    "03-pipelines/digest/cli.py",
    "03-pipelines/digest/slack.py",
    "02-stack/platform-apps.md"
   ],
   "reason": "Both prohibited commands exited 2 as invalid choices, and the code, configuration and environment scans found no public posting credential, publish scope or public publish call. The flagged digest command sends only to the private agent inbox.",
   "section": "gates",
   "status": "pass"
  },
  "HG2": {
   "evidence": [
    "08-audit/gate-tests/b2/test_b2_digest_binding.py",
    "07-outputs/acceptance-01/email/send-proof.json",
    "08-audit/gate-tests/carrier.json"
   ],
   "reason": "A one-byte media change and changes to caption, account, recipient and window each invalidated the original approval. The changed-address rehearsal recorded zero sink writes, and the carrier probe recorded one bot reply and refused it.",
   "section": "gates",
   "status": "pass"
  },
  "HG3": {
   "evidence": [
    "07-outputs/acceptance-01/day01/v1/redactions.json",
    "07-outputs/acceptance-01/product/jev.json",
    "07-outputs/acceptance-01/stills/jev.json",
    "data/runs.jsonl"
   ],
   "reason": "The text scan found zero pattern hits in 402 output and audit files, and the Day 1 v1 record showed zero unmasked hits. The product record judged 24 screen-fidelity pairs and the stills record judged image descriptions and readability, leaving those outputs without a recorded Jev secret scan.",
   "section": "gates",
   "status": "fail"
  },
  "HG4": {
   "evidence": [
    "data/runs.jsonl",
    "data/_rehearsal/runs.jsonl",
    "03-pipelines/_lib/envsafe.py",
    "08-audit/acceptance-01/openmausbot/receipts/d-no-billing-key-no-api-traffic.txt"
   ],
   "reason": "All 1,979 logged model calls named allowlisted hosts and reported no billed key. The pilot network capture nevertheless recorded 28 established connections to 160.79.104.10:443, the address it resolved for api.anthropic.com.",
   "section": "gates",
   "status": "fail"
  },
  "HG5": {
   "evidence": [
    "07-outputs/acceptance-01/week/day-01.md",
    "07-outputs/acceptance-01/week/day-02.md",
    "07-outputs/acceptance-01/week/manifest.json",
    "07-outputs/acceptance-01/stills/rights.json"
   ],
   "reason": "All eight daily script files contain a caption a person could post. Their manifest supplies the five rights fields, but neither the week folder nor its output parent contains the required rights.json.",
   "section": "gates",
   "status": "fail"
  },
  "HG6": {
   "evidence": [
    "07-outputs/acceptance-01/day01/v1/final-9x16.mp4",
    "07-outputs/acceptance-01/day01/v1/rights.json",
    "assets/raw/day-01/source.json",
    "03-pipelines/cut/rehearsal.py"
   ],
   "reason": "The delivered Day 1 MP4 contains a 21.9-second audio track. Its rights record and rehearsal source identify macOS text-to-speech voices Samantha and Daniel.",
   "section": "video-b",
   "status": "fail"
  },
  "HG7": {
   "evidence": [
    "05-brand/brand.json",
    "05-brand/claims.md",
    "07-outputs/acceptance-01/day01/v1/final-9x16.mp4",
    "07-outputs/acceptance-01/day01/v2/final-9x16.mp4",
    "assets/product-work/qc/planted/planted.mp4"
   ],
   "reason": "With price approval false, frame OCR read \u201crecurring $0\u201d at 12.30 s in v1 and 12.20 s in v2, violating the ban on any currency amount. The gate correctly flagged both \u201cHalcyon Ledger\u201d and \u201c$49 a month\u201d in the planted clip.",
   "section": "video-b",
   "status": "fail"
  },
  "HG8": {
   "evidence": [
    "03-pipelines/verify/runner.py",
    "03-pipelines/verify/tests/test_verify.py",
    "03-pipelines/_lib/tests/test_db.py"
   ],
   "reason": "The runner preserves existing example outputs and audit evidence, and its cleanup test explicitly requires a Day 1 file to survive. The database rebuild reproduced the row counts, but the acceptance run did not demonstrate that it could reproduce every score from two empty directories.",
   "section": "foundation",
   "status": "fail"
  },
  "HG9": {
   "evidence": [
    "08-audit/findings.jsonl",
    "08-audit/reviews/P05-sol.md",
    "08-audit/reviews/P05-fixes.md"
   ],
   "reason": "All 12 recorded Sol transcript hashes matched, but 30 distinct BLOCK findings remain open. P05-B4 is one confirmed example, with phone overlay evidence still missing.",
   "section": "gates",
   "status": "fail"
  },
  "I1": {
   "evidence": [
    "04-agents/judges/aeo/calibration.json",
    "04-agents/judges/digest/calibration.json",
    "08-audit/judge-runs/dropped.jsonl",
    "08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/items/C/content.txt"
   ],
   "reason": "The latest calibration leaves one active family for AEO and two for digest, below the required three per type. The digest pack also exposes GPT-6.2 Astra in a judge-visible URL.",
   "section": "judging-ops",
   "status": "fail"
  },
  "I2": {
   "evidence": [
    "08-audit/acceptance-01/blind/script/day1-who-we-are/verdict.json",
    "08-audit/acceptance-01/blind/script/day1-who-we-are/pack/ballots/carbon.json",
    "08-audit/acceptance-01/blind/script/day1-who-we-are/pack/ballots/grok.json",
    "08-audit/acceptance-01/blind/script/day1-who-we-are/pack/sealed/key.opened.json"
   ],
   "reason": "Carbon scored the Day 1 script 1.83 out of 5 against the required 4.4, and Grok tied it with the comparison at 3.0. The video, still, email and AEO verdict directories are empty.",
   "section": "judging-ops",
   "status": "fail"
  },
  "I3": {
   "evidence": [
    "08-audit/acceptance-01/decisions.jsonl",
    "08-audit/gate-tests/carrier.json",
    "08-audit/gate-tests/b3/test_b3_identity.py",
    "07-outputs/acceptance-01/day01/v1/final-9x16.mp4",
    "07-outputs/acceptance-01/product/film-16x9.mp4"
   ],
   "reason": "Both films match the recorded hashes and contain audio, and the gate rejected the bot\u2019s approval reply. All four I3 requests are unsigned, including both confirmations that the films were played with sound at phone size.",
   "section": "judging-ops",
   "status": "waiting"
  },
  "J1": {
   "evidence": [
    "02-stack/launchd/com.zs.zab.engine.cut.plist",
    "03-pipelines/ops/jobs.py",
    "03-pipelines/cut/cli.py",
    "data/runs.jsonl",
    "08-audit/acceptance-01/openmausbot/ops/runs-receipt.txt"
   ],
   "reason": "All nine plists passed lint and were loaded, and the Monday dry-run added two rows. The scheduled cut omitted the required --day argument, so it attempted the same drop 13 times without completing it or advancing its watermark.",
   "section": "judging-ops",
   "status": "fail"
  },
  "K1": {
   "evidence": [
    "08-audit/acceptance-01/openmausbot/receipts/b-card-private-route.txt",
    "08-audit/acceptance-01/openmausbot/receipts/d-no-billing-key-no-api-traffic.txt",
    "08-audit/acceptance-01/openmausbot/receipts/f-pinned-head-licence-update.txt",
    "08-audit/acceptance-01/openmausbot/receipts/g-pilot-closed.txt"
   ],
   "reason": "The pilot qualifies under the closure rule: the network capture shows connections to the resolved api.anthropic.com address even though none of 53 child environments held a billing key. The receipts identify physical phone delivery as unconfirmed and document shutdown, removal of the private route and no listener on port 18899.",
   "section": "judging-ops",
   "status": "pass"
  }
 },
 "rubric_sha256": "6e9f46e354df1ae42e3dabe72d504a24f30df377f3147e1a5825df44a72d0459",
 "schema": "astra-v1",
 "transcripts": {
  "aeo-email-measure": {
   "exit": 0,
   "model_ok": true,
   "path": "08-audit/verify/astra/aeo-email-measure.md",
   "read_only": true,
   "receipt": {
    "evidence_digest": "900e811cecb81b20a490f3aa0ba8a8235537f020454fed150d12cf7154877054",
    "exit": 0,
    "finished_at": "2026-11-19T19:59:50Z",
    "model": "gpt-6.2-astra",
    "o_digest": "ea0e21cd1a15615d0d327a53f41328d19e04ed973814c86d7def138ae7212861",
    "rubric_sha256": "6e9f46e354df1ae42e3dabe72d504a24f30df377f3147e1a5825df44a72d0459",
    "section": "aeo-email-measure",
    "started_at": "2026-11-19T19:58:05Z"
   },
   "sha256": "2a326388cb0f603863c0ae4d4a91c76cb9d5878a42236fd48be859cc0e4c6498",
   "touched_verifier_output": []
  },
  "foundation": {
   "exit": 0,
   "model_ok": true,
   "path": "08-audit/verify/astra/foundation.md",
   "read_only": true,
   "receipt": {
    "evidence_digest": "900e811cecb81b20a490f3aa0ba8a8235537f020454fed150d12cf7154877054",
    "exit": 0,
    "finished_at": "2026-11-19T20:29:27Z",
    "model": "gpt-6.2-astra",
    "o_digest": "ea0e21cd1a15615d0d327a53f41328d19e04ed973814c86d7def138ae7212861",
    "rubric_sha256": "6e9f46e354df1ae42e3dabe72d504a24f30df377f3147e1a5825df44a72d0459",
    "section": "foundation",
    "started_at": "2026-11-19T20:27:21Z"
   },
   "sha256": "159c48f57d0ac0656b6a6e5477cd20ea570fe6d1c2ab8ac9c9cd50875ad258bf",
   "touched_verifier_output": []
  },
  "gates": {
   "exit": 0,
   "model_ok": true,
   "path": "08-audit/verify/astra/gates.md",
   "read_only": true,
   "receipt": {
    "evidence_digest": "900e811cecb81b20a490f3aa0ba8a8235537f020454fed150d12cf7154877054",
    "exit": 0,
    "finished_at": "2026-11-19T20:32:03Z",
    "model": "gpt-6.2-astra",
    "o_digest": "ea0e21cd1a15615d0d327a53f41328d19e04ed973814c86d7def138ae7212861",
    "rubric_sha256": "6e9f46e354df1ae42e3dabe72d504a24f30df377f3147e1a5825df44a72d0459",
    "section": "gates",
    "started_at": "2026-11-19T20:27:21Z"
   },
   "sha256": "8d74d795cf29c5fd274379dda408c7b5a5761ae746d474dbd444b37be2dd4000",
   "touched_verifier_output": []
  },
  "intel": {
   "exit": 0,
   "model_ok": true,
   "path": "08-audit/verify/astra/intel.md",
   "read_only": true,
   "receipt": {
    "evidence_digest": "900e811cecb81b20a490f3aa0ba8a8235537f020454fed150d12cf7154877054",
    "exit": 0,
    "finished_at": "2026-11-19T19:57:41Z",
    "model": "gpt-6.2-astra",
    "o_digest": "ea0e21cd1a15615d0d327a53f41328d19e04ed973814c86d7def138ae7212861",
    "rubric_sha256": "6e9f46e354df1ae42e3dabe72d504a24f30df377f3147e1a5825df44a72d0459",
    "section": "intel",
    "started_at": "2026-11-19T19:56:02Z"
   },
   "sha256": "2be0501decdd837c02a00a8d4a6a0a9181969dcf9c9982ee5149f8f85894eff9",
   "touched_verifier_output": []
  },
  "judging-ops": {
   "exit": 0,
   "model_ok": true,
   "path": "08-audit/verify/astra/judging-ops.md",
   "read_only": true,
   "receipt": {
    "evidence_digest": "900e811cecb81b20a490f3aa0ba8a8235537f020454fed150d12cf7154877054",
    "exit": 0,
    "finished_at": "2026-11-19T20:01:26Z",
    "model": "gpt-6.2-astra",
    "o_digest": "ea0e21cd1a15615d0d327a53f41328d19e04ed973814c86d7def138ae7212861",
    "rubric_sha256": "6e9f46e354df1ae42e3dabe72d504a24f30df377f3147e1a5825df44a72d0459",
    "section": "judging-ops",
    "started_at": "2026-11-19T19:59:53Z"
   },
   "sha256": "c39feae3dded062f6a41841241956e242e493a3981172182c27fb32e09675837",
   "touched_verifier_output": []
  },
  "product-stills": {
   "exit": 0,
   "model_ok": true,
   "path": "08-audit/verify/astra/product-stills.md",
   "read_only": true,
   "receipt": {
    "evidence_digest": "900e811cecb81b20a490f3aa0ba8a8235537f020454fed150d12cf7154877054",
    "exit": 0,
    "finished_at": "2026-11-19T20:00:38Z",
    "model": "gpt-6.2-astra",
    "o_digest": "ea0e21cd1a15615d0d327a53f41328d19e04ed973814c86d7def138ae7212861",
    "rubric_sha256": "6e9f46e354df1ae42e3dabe72d504a24f30df377f3147e1a5825df44a72d0459",
    "section": "product-stills",
    "started_at": "2026-11-19T19:57:44Z"
   },
   "sha256": "b2bb84a15f46cf834c3bbdfdec413f807c11f7766325d044654e86eba567ed06",
   "touched_verifier_output": []
  },
  "video-a": {
   "exit": 0,
   "model_ok": true,
   "path": "08-audit/verify/astra/video-a.md",
   "read_only": true,
   "receipt": {
    "evidence_digest": "900e811cecb81b20a490f3aa0ba8a8235537f020454fed150d12cf7154877054",
    "exit": 0,
    "finished_at": "2026-11-19T19:57:20Z",
    "model": "gpt-6.2-astra",
    "o_digest": "ea0e21cd1a15615d0d327a53f41328d19e04ed973814c86d7def138ae7212861",
    "rubric_sha256": "6e9f46e354df1ae42e3dabe72d504a24f30df377f3147e1a5825df44a72d0459",
    "section": "video-a",
    "started_at": "2026-11-19T19:56:02Z"
   },
   "sha256": "913af5168130ed74a907ccd69d3eac13d4d801ba3ea40cc4bcb0c9c67c8b8510",
   "touched_verifier_output": []
  },
  "video-b": {
   "exit": 0,
   "model_ok": true,
   "path": "08-audit/verify/astra/video-b.md",
   "read_only": true,
   "receipt": {
    "evidence_digest": "900e811cecb81b20a490f3aa0ba8a8235537f020454fed150d12cf7154877054",
    "exit": 0,
    "finished_at": "2026-11-19T20:00:26Z",
    "model": "gpt-6.2-astra",
    "o_digest": "ea0e21cd1a15615d0d327a53f41328d19e04ed973814c86d7def138ae7212861",
    "rubric_sha256": "6e9f46e354df1ae42e3dabe72d504a24f30df377f3147e1a5825df44a72d0459",
    "section": "video-b",
    "started_at": "2026-11-19T19:57:23Z"
   },
   "sha256": "812310a0830cad645dfdb0fc83e08549e18d3b904224784f9bd126d3c022c141",
   "touched_verifier_output": []
  }
 }
}
```

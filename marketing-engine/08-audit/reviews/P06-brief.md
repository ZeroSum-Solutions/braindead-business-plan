# Review brief: marketing-engine package P06 (Cut pipeline, QC and review pack)

Root: marketing-engine
Spec: 01-plan/SPEC.md (section 3.4 P4 lists the review pack). Rubric: 01-plan/RUBRIC.md. Worklist entry: 01-plan/WORKLIST.json (id P06). Nothing is committed; use `git status` and read files directly. You are read-only: do not run renders, whisper, torch workers or anything that spends money; read code and outputs.

## Files owned by P06 (WORKLIST paths point at the main checkout; the same files live under the root above)
- 03-pipelines/cut/ (run.py, sensitive.py, seeded.py, review.py, ctc_worker.py, plant_worker.py, cli.py, edl.py, ingest.py, jev.py, pack.py, render.py, takes.py, timing.py, common.py, draw_worker.py, rehearsal*.py, PIPELINE.md, tests/)
- 03-pipelines/qc/ (checks.py, runner.py, pixels.py, cli.py, PIPELINE.md, tests/)
- 06-templates/review/review.template.html
- 07-outputs/acceptance-01/day01/ (v1/, v2/ with full review pack, inputs.json, proof-shot.png, qc.json, change-request-v2.json, seeded-tests.json, recovery-test.json, approval-demo.json, human-open.json)
- assets/renders/day-01/ (work files), assets/raw/, 07-outputs/daily/
- 04-agents/roles/editor.md, 04-agents/roles/qc-inspector.md

## done_when
`engine cut run --day 01` on the rehearsal footage produces 07-outputs/acceptance-01/day01/v1/ with every file in the review pack and `qc.json` all green (1080x1920 H.264 yuv420p 30 fps, duration 20-45 s, WER 2% or less, caption offset median 80 ms or less and p95 200 ms or less, loudness -14 +/- 1 LUFS and true peak -1 dBTP or lower, zero unmasked sensitive hits); seeded tests are caught (lost negation, planted secret frame, planted product name); a change request gives v2 in 10 minutes or less with v1 intact and the v1 approval failing on v2; a render killed mid-job replays to one canonical file; a slow human can find proof shot, rights line and captions from review.html in 90 s or less. Paste qc.json and the seeded-test output.

## Rubric criteria: D1, D2, D3, D4, D5, D6, D8, HG5 (also HG3 no secrets, HG4 no billed API)
- D1 (2): 1080x1920, H.264 high, yuv420p, constant 30 fps, AAC 48 kHz, 8-12 Mbps, 20-45 s, no watermark. proxy-480.mp4 4 MB or less. Original footage hashed and unchanged.
- D2 (3): every cut in silence; no dead air over 0.6 s; blackdetect/freezedetect empty; no repeated take (similarity under 0.8); a visible change at least every 4 s.
- D3 (4): re-transcribe render, WER 2% or less vs captions; caption offset median 80 ms / p95 200 ms; no zero/negative cue; last spoken sentence covered; at most two lines; caption box inside safe zone in every sampled frame; font 56 px+; contrast 4.5:1+.
- D4 (3): first frame shows face or real object; hook 7 words or fewer, on screen by 0.5 s until 1.5 s+; first spoken word by 0.4 s; day label present; ending a real question or stakes, never a follow request.
- D5 (2): two-pass loudnorm, -14 LUFS +/- 1, true peak -1 dBTP or lower, measured on the render.
- D6 (4): quiet-word check compares original and post-cut transcripts, every lost content word has an editor decision, seeded lost negation caught; every line traces to day log; sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and planted secret frame caught; redactions.json exists and a human ticks "I looked for anything private" (HUMAN item, must stay open; a model must not be able to write it). Rules 1-9 pass.
- D8 (3): review pack complete; review.html runs offline, replay 2 s either side of each cut, IG and TikTok overlay crops, nine rules, "restore the word at 00:12" entry; v2 in 10 minutes or less, v1 intact, v1 approval fails on v2; unfamiliar-reviewer 90 s test (HUMAN, timed record); killed render replays to one canonical file.
- HG5: rights.json on every postable file with inputs, source, licence, scope, ai_disclosure.

## Builder claims
- v1 and v2 both QC 38/38; only sensitive.human_tick needs a person. 90 s reviewer test has not been run (human item).
- Format 1080x1920 H.264 yuv420p 30 fps 21.4 s, proxy 1.64 MB; WER 0.00% (0/60 words); caption offset median 5 ms p95 25 ms; onset check median 7 ms p95 10 ms; -14.0 LUFS, TP -1.4 dBTP; sensitive scan 0 unmasked over 43 frames (8 Jev-checked, max p(secret) 0.25); negations lost 0.
- `cut seeded` printed ALL CAUGHT (noise-gate-removed "not"; planted secret found 5.5 s and 6.0 s, 7 masks, 0 unmasked on rescan, control 0 hits; planted name fails rule 6 in caption and frame, control passes).
- `cut revise --pick L3=L3-t2` made v2 in 97.7 s; v1_unchanged true; `cut approval-demo` v1 approval fails on v2 (throwaway rehearsal gate store); `cut recover` killed a render mid-job, replay left one final-9x16.mp4 (21.37 s), no partials or staging; `cut replay` identical_edl true with 0 model calls; `pipelines lint` and `scan secrets` clean; 34 unit tests pass.
- Known caveats: final mp4s about 25 MB each and `.gitignore` has `!07-outputs/**/*.mp4` (about 61 MB under day01 gets committed); captions.offset uses the same CTC aligner on both sides (only checks pipeline shift; captions.onset is the independent loudness-based check); hook.day_label OCR reads "DAY 61" for "DAY 01" and the regex was loosened to accept it (weak); ctc_worker.py needs torch/transformers via uv with cached open-weights wav2vec2 (CPU, no spend); v1 edl.removed is empty so "restore the word at 00:MM" cannot resolve; footage is rehearsal, not postable (rights.json internal_rehearsal); safe-zone phone check pending; seeded tests drove fixes (dash and secret-assign patterns, mask bridging, tight-crop OCR).
- Gate bindings for P07: gate.envelope.build, gate.core.authorize, gate.ledger; the request carries video, cover and caption files so approval binds to exact bytes.

## What to review
Give BLOCK / WARN / NIT findings on:
1. Correctness: EDL and take picking, silencedetect clamp, cut-in-silence logic, quiet-word and negation check (can a lost negation slip through, content-word list, stemming), caption timing and CTC alignment, loudnorm two-pass, QC check math (percentiles, thresholds, off-by-one, checks that can pass vacuously or are loosened to pass such as the day-label regex), sensitive scan coverage (2 fps sampling gaps, mask bridging, OCR regexes, Jev thresholds), versioning (versions never overwrite, manifest verifies, race between concurrent revise), kill/replay atomicity (staging dir, rename), review.html offline behaviour and replay windows, seeded tests actually exercising the production code path rather than a mock.
2. Gate safety: no publish path (no post, upload, publish call or scope anywhere in cut/ or qc/); approvals bound to exact bytes (video, cover, caption hashes) and an old approval fails on a new version; the human tick (redactions.json, privacy tick) cannot be written by a model or by any pipeline code; no billed API (no api.anthropic.com / api.openai.com, no ANTHROPIC_API_KEY in child env); no secrets in manifests, logs, argv records, inputs.json, review.html or the committed outputs (including the planted secret fixtures: are they safe to commit); rehearsal footage clearly marked not postable in rights.json and every shipped file; approval-demo uses a throwaway store and does not touch the real gate ledger; commit of 61 MB of mp4s via the .gitignore exception: judge if that is acceptable or should be avoided.
3. Test quality: do the 34 tests plus the seeded tests prove the done_when claims with real media and measurements, or can they pass vacuously (mocked ffmpeg, no negative cases)? Negative tests present for each QC check (WER over 2%, offset over 80 ms, LUFS off, true peak high, unmasked secret, lost negation, repeated take, dead air, caption outside safe zone, small font, low contrast, hook too long, follow-request ending, version tamper)? Could qc.json be forged and still pass verify_pack?
4. Output quality versus the rubric: D1-D6, D8, HG5 line by line; open the PNG proof-shot, qc.json, rights.json, human-open.json, seeded-tests.json, recovery-test.json, approval-demo.json, change-request-v2.json yourself; do the claims match the files; honest handling of human-open items (D6 tick, D8 90 s test, safe-zone, phone footage); is the weak day-label check recorded as a WARN item in the output; does the review pack contain every file in SPEC 3.4 P4.

Output a markdown list. Each item: severity (BLOCK/WARN/NIT), file:line, problem, fix.

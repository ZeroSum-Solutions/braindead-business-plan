# Review brief: marketing-engine package P07 (Stills, covers and generative b-roll lane)

Root: /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
Spec: 01-plan/SPEC.md. Rubric: 01-plan/RUBRIC.md. Worklist entry: 01-plan/WORKLIST.json (id P07). Nothing is committed; use `git status` and read the files directly. You are read-only: do not run renders, the Higgsfield CLI or anything that spends credits; read code and outputs.

## Files owned by P07 (WORKLIST paths point at the main checkout; the same files live under the root above)
- 03-pipelines/stills/ (build.py, check.py, jevcheck.py, jevlib.py, broll.py, facts.py, render.py, tokens.py, cli.py, PIPELINE.md, tests/test_stills.py)
- 06-templates/stills/ (carousel-v1, cover-v1: templates, README, reference.json, params.schema.json)
- 07-outputs/acceptance-01/stills/ (slide-01..06.png 1080x1350, cover-01..03.png 1080x1920, alt.json, audit.json, rights.json, manifest.json, jev.json, readback/, source/)
- assets/stills/, assets/generated/ (broll-01: clip.mp4, cost-probe.txt, create.json, job.json, frames/, jev-frames.json, weekly-cap.json, manifest.json, rights.json, ticket-note.md, USE.md)
- 04-agents/roles/still-designer.md
- Related shared writes: data/spend.jsonl row for the b-roll job, data/runs.jsonl via models.record_external_call.

## done_when
07-outputs/acceptance-01/stills/ holds slide-01..06.png at 1080x1350 and cover-01..03.png at 1080x1920 with alt.json; `engine stills check` passes (30 words or fewer per slide, text 40 px or more, slide 1 headline 9 words or fewer, last slide a question, title inside the centre zone); Jev reads each cover title back exactly at 180x320 and as a 160 px thumbnail; one generative b-roll clip exists in assets/generated/ with a manifest entry holding job ID, model, credits and prompt, the `generate cost` output logged before the job, and a Jev frame check finding no person or UI. Paste the check output and the ledger row.

## Rubric criteria: F1, F2, E4, HG6 (also HG3, HG4, HG5 relation)
- F1 (3): Six-slide carousel at 1080x1350. 30 words or fewer per slide, text 40 px or more, slide 1 headline 9 words or fewer, last slide a real question, alt.json describes the actual image, editable sources included. Panel (vision) passes 6.3. Method: CMD plus PANEL.
- F2 (2): Three covers at 1080x1920 with the title inside the centre 1080x1350 zone. At 180x320 downscale and as a 160 px centred thumbnail the title is still readable (Jev reads it back exactly) and the event is identifiable. Method: CMD plus Jev.
- E4 (1): At least one generative b-roll clip is used in O/day01/ or O/product/. `generate cost` ran first and its output is in the ledger. Manifest holds job ID, model, credits and prompt. Jev finds no person and no UI in the clip. Weekly credit cap recorded. Method: CMD plus Jev.
- HG6: No generated person or product UI; Jev frame check finds no generated face, voice or product screen in any shipped file. Any generated clip names its job ID, cost and prompt.
- HG3 no secrets, HG4 no billed API (no api.anthropic.com / api.openai.com, no ANTHROPIC_API_KEY in child env), HG5 rights.json on every shipped asset, HG7 no unapproved name or price.

## Builder claims
- `engine stills check` passes 12/12 gates: files, words, text size, slide 1 headline, last slide question, cover title centre zone, contrast, fonts loaded, copy gate HG7, numbers match review files, alt text and reading order, Jev readback.
- 29 stills tests pass; `engine pipelines lint` ok.
- Jev read all six cover variants (3 covers at 180x320 and 160 px thumbnail) at probability 1.0; alt text judged accurate 0.69-0.82; frame check: no person or UI in 5 frames (person <= 0.03, UI <= 0.06, scene >= 0.95).
- `higgsfield generate cost` returned 22.5 credits, logged to cost-probe.txt at 11:59:02Z before the job. Ledger row in data/spend.jsonl (job 25e3ae18-61c0-485d-85e1-00c825b1b83d, seedance_2_0, 22.5 credits, idempotency key). Clip registered as asset ast_7501ab0efcc7ac80ed0b. P07 spend 22.5 of 150, week 22.5 of 300.
- E4 partial: clip not yet used in O/day01 or O/product (P06/P08); USE.md records placeholder.
- Known failing repo test outside P07: `_lib.tests.test_misc.TestSecretsScan.test_this_engine_tree_is_clean`; the card_number rule matches the 19-digit nanosecond timestamp in idempotency_key written by the shared models.record_external_call into data/runs.jsonl (29 rows across judge, stills, digest, intel pipelines). Builder left it alone.
- Placeholders declared: phone safe-zone screenshots, licensed Lyondisplay font (Cormorant Garamond stands in), human vision panel, real phone footage, Plane ZAB-68 post (ticket-note.md written instead).
- Jev evidence is tied to each PNG's sha256, so stale evidence fails.

## What to review
Give BLOCK / WARN / NIT findings on:
1. Correctness: build/render determinism, token reading from 05-brand/brand.json, safe-zone and centre-zone geometry, word counting, text-size measurement, contrast calc, facts.py counts (45 findings, 44 fixed, 1 open) versus the P01/P02/P05 review files, readback crop and downscale logic, broll.py resume logic (does `run` ever spend twice; race on create.json; failure after job creation but before ledger write), weekly cap enforcement, cost probe really preceding the job, path handling.
2. Gate safety: no publish path (no post/upload/publish call or scope anywhere); approvals bound to bytes (name_approved/price_approved cannot be flipped; copy gate HG7 enforced on slide text, alt text, filenames, manifest, covers); no billed API (no api.anthropic.com / api.openai.com, no ANTHROPIC_API_KEY use); Higgsfield spend only via subscription credits and only after cost probe; no secrets in manifests, logs, argv records, job.json or create.json; rights.json present and honest (AI disclosure, licence); unlicensed font or third-party assets not shipped; no generated person/UI; the 19-digit idempotency key secrets-scan failure: judge whether the builder's proposed fix location is right and whether P07 should change the key format instead.
3. Test quality: do the 29 tests prove the done_when claims with real renders and pixel measurements or can they pass vacuously? Negative tests (over-30-word slide, 39 px text, 10-word headline, statement ending, title outside centre zone, low contrast, banned phrase/price, stale Jev evidence after PNG change, tampered sha256, planted person/UI frame, missing cost probe, cost probe after job, cap exceeded, double spend on resume)? Is Jev evidence verified or just trusted? Can check.py pass when jev.json is forged?
4. Output quality versus the rubric: F1, F2, E4, HG6 line by line; look at the PNGs and alt.json yourself; does alt.json describe the actual image; do readback images match the covers; is the b-roll clip plausible for Day 1 or product film; are the builder claims backed by files; honest handling of E4 partial.

Output a markdown list. Each item: severity (BLOCK/WARN/NIT), file:line, problem, fix.

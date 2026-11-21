Reading additional input from stdin...
OpenAI Codex v0.170.0
--------
workdir: /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
model: deepseek-flash
provider: deepseek-v4-flash
approval: never
sandbox: read-only
reasoning effort: high
reasoning summaries: none
session id: 01a1f51b-b4c3-7282-89d8-8915acffce24
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 08-audit/checks/D1.py
- 08-audit/checks/D2.py
- 08-audit/checks/D3.py
- 08-audit/checks/D4.py
- 08-audit/checks/D5.py
- 08-audit/checks/D6.py
- 08-audit/checks/D7.py
- 08-audit/checks/D8.py
Context: 01-plan/RUBRIC.md is the rubric (rows D1, D2, D3, D4, D5, D6, D7, D8). A check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py). Scoring is all or nothing per row. A check must recompute from bytes (re-hash, re-parse, re-run commands, re-measure) and must not trust a pipeline's own report. It must never send, post, or spend. The rows that need a person (HUMAN) must return waiting, never pass.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests the rubric asks for are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.

Limit: report at most 15 findings for this group, the most serious first. Each must name a concrete input or state that makes the check give the wrong answer, and must be a real defect in the code you can point at (a line), not a general wish. Skip the TOKEN and VERDICT lines. Output only the findings list, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect and failing input. Fix: one sentence.`
warning: Configured service tier `priority` is not advertised as supported for model `deepseek-flash` and will be omitted from requests.
codex
I’m reviewing the eight checks against the rubric and verifier framework, then I’ll report only code-verified defects with reproducible inputs.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'pwd && rg --files 01-plan 03-pipelines/verify 08-audit/checks | sort' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
01-plan/RUBRIC.md
01-plan/SPEC.md
01-plan/WORKLIST.json
01-plan/brief-astra.md
01-plan/brief-fable.md
01-plan/spec-astra.md
01-plan/spec-fable.md
03-pipelines/verify/PIPELINE.md
03-pipelines/verify/__init__.py
03-pipelines/verify/astra.py
03-pipelines/verify/checklib.py
03-pipelines/verify/cli.py
03-pipelines/verify/codegate.py
03-pipelines/verify/ctx.py
03-pipelines/verify/daylib.py
03-pipelines/verify/decisions.py
03-pipelines/verify/findings.py
03-pipelines/verify/index.py
03-pipelines/verify/runner.py
03-pipelines/verify/tests/__init__.py
03-pipelines/verify/tests/test_verify.py
03-pipelines/verify/vrubric.py
08-audit/checks/A1.py
08-audit/checks/A2.py
08-audit/checks/A3.py
08-audit/checks/A4.py
08-audit/checks/B1.py
08-audit/checks/B2.py
08-audit/checks/B3.py
08-audit/checks/B4.py
08-audit/checks/B5.py
08-audit/checks/C1.py
08-audit/checks/C2.py
08-audit/checks/C3.py
08-audit/checks/C4.py
08-audit/checks/D1.py
08-audit/checks/D2.py
08-audit/checks/D3.py
08-audit/checks/D4.py
08-audit/checks/D5.py
08-audit/checks/D6.py
08-audit/checks/D7.py
08-audit/checks/D8.py
08-audit/checks/E1.py
08-audit/checks/E2.py
08-audit/checks/E3.py
08-audit/checks/E4.py
08-audit/checks/F1.py
08-audit/checks/F2.py
08-audit/checks/G1.py
08-audit/checks/G2.py
08-audit/checks/H1.py
08-audit/checks/H2.py
08-audit/checks/HG1.py
08-audit/checks/HG2.py
08-audit/checks/HG3.py
08-audit/checks/HG4.py
08-audit/checks/HG5.py
08-audit/checks/HG6.py
08-audit/checks/HG7.py
08-audit/checks/HG8.py
08-audit/checks/HG9.py
08-audit/checks/I1.py
08-audit/checks/I2.py
08-audit/checks/I3.py
08-audit/checks/I4.py
08-audit/checks/J1.py
08-audit/checks/K1.py

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'nl -ba 01-plan/RUBRIC.md' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	# ZS Marketing Engine: the one rubric (ZAB-68)
     2	
     3	100 points. **Pass mark 98.** Nine hard gates must also be green. No open BLOCK finding.
     4	Date: 2026-11-19. Merged from `spec-fable.md` (A1-J4) and `spec-astra.md` (R01-R15). Spec: `SPEC.md`.
     5	
     6	Paths are relative to `ME=/Users/zero-suminc./projects/zs-agent-business/marketing-engine`.
     7	`O` = `07-outputs/acceptance-01`. `A` = `08-audit/acceptance-01`.
     8	
     9	## How scoring works
    10	
    11	- Every criterion is all or nothing. A failed check, a stale file or a missing artefact earns 0. There is no partial credit.
    12	- With a 98 pass mark the slack is 2 points. Two 1-point criteria may fail, or one 2-point criterion. Nothing larger.
    13	- **Judge method codes.** `CMD` = a command in `08-audit/checks/<ID>.py`, run by `engine verify <ID>`. `FILE` = a file or schema check run by the same command. `PANEL` = the blind multi-model panel of SPEC section 6.3 (Sol, Carbon, Grok, fresh Opus, at least three families, Jev for yes/no). `HUMAN` = a signed decision record from a named person. `ASTRA` = GPT-6.2 Astra reads the evidence files and scores independently.
    14	- `engine verify --run acceptance-01 --all` starts from empty outputs, runs every check, and writes `A/score.json` and `A/scorecard.md` (ID, weight, command, input hashes, observed result, artefact paths, actor, UTC time, blocker). It writes a score even on failure and exits nonzero unless the run passes.
    15	- Gate CODE: a changed check with no Sol review record scores 0. Astra scores from evidence, not from `score.json` (I4). A gap of more than 2 points between Astra and the code score fails the run.
    16	- Acceptance-01 uses rehearsal footage and replay metrics. They are labelled `internal_rehearsal`. Live attestations L1-L5 (SPEC 6.5) are not scored. A live fact that contradicts acceptance-01 turns the nightly verify red.
    17	
    18	---
    19	
    20	## Hard gates (pass or the whole run fails, whatever the points)
    21	
    22	| ID | Gate | Check | Proof | Judge |
    23	|---|---|---|---|---|
    24	| HG1 | No path to publish | No `engine post` and no `engine approve write` command exists. No posting token or `*publish*` scope in repo, env or config. Engine code holds no call to a publish API. | `A/checks/HG1.json` | CMD (grep, scope scan, CLI listing) |
    25	| HG2 | Approvals bound to bytes | Changing one byte of media, caption, account, recipient or window voids the approval. A bot-authored approval is refused. | `A/checks/HG2.json`, `08-audit/gate-tests/` | CMD (negative tests against inert sinks) |
    26	| HG3 | No secrets | Zero hits in repo history, manifests, logs, argv records and review pages for key, token, password and card patterns. | `A/checks/HG3.json` | CMD (secret scan) plus Jev frame scan of outputs |
    27	| HG4 | No billed API | Zero calls to `api.anthropic.com` or `api.openai.com`. Every model call used an allow-listed host. `ANTHROPIC_API_KEY` absent from every child environment. | `A/checks/HG4.json`, `data/runs.jsonl` | CMD (host log audit) |
    28	| HG5 | Rights line on every shipped asset | Every file in `O/` that a person could post has a `rights.json` with inputs, source, licence, scope and AI disclosure. | `A/checks/HG5.json` | CMD |
    29	| HG6 | No generated person or product UI | Jev frame check finds no generated face, voice or product screen in any shipped file. Any generated clip names its job ID, cost and prompt. | `A/checks/HG6.json` | CMD plus Jev on frames |
    30	| HG7 | No unapproved name or price | No product name or price renders while `name_approved` or `price_approved` is false in `05-brand/brand.json`. A planted test cut with a name must fail QC. | `A/checks/HG7.json` | CMD (OCR plus transcript scan plus planted test) |
    31	| HG8 | Reproducible from empty | Verify from an empty `O/` and `A/` rebuilds every score. Deleting `data/engine.sqlite` and running `engine db rebuild` yields identical counts. | `A/checks/HG8.json` | CMD |
    32	| HG9 | Independent review done | Every engine and gate change merged for this build has a Sol review record. No open BLOCK finding in `08-audit/findings.jsonl`. | `A/checks/HG9.json` | CMD plus HUMAN |
    33	
    34	---
    35	
    36	## A. Foundation and data (10)
    37	
    38	| ID | Pts | Observable check | Proof artefact | Judge |
    39	|---|---|---|---|---|
    40	| A1 | 2 | `engine doctor` exits 0 and prints versions that match `02-stack/versions.lock.json`: HyperFrames 0.9.70, ffmpeg 9.0.2, whisper-cli large-v3-turbo, Higgsfield 1.2.2, `claude`, `codex`, `agy`. It reports tone-map support yes or no, and runs a `hyperframes diff` against a golden render. | `A/checks/A1.json`, `02-stack/versions.lock.json` | CMD |
    41	| A2 | 3 | JSONL tables exist for every table in SPEC 3.5 with schema validation. `engine db rebuild` recreates `data/engine.sqlite` from JSONL with equal row counts. Two concurrent writers produce no lost or torn row; a planted torn last record is quarantined. A repeated idempotency key writes once. Rehearsal rows sit in `data/_rehearsal/` and are excluded from live totals. | `A/checks/A2.json`, `data/` | CMD |
    42	| A3 | 3 | Every run folder has `manifest.json` with run_id, pipeline, input and output SHA-256, models, prompt versions, tool versions, Higgsfield jobs, `ai_generated` and a rights block. Re-hashing every listed file matches. A file edited after the run fails. | `A/checks/A3.json`, `O/manifest.json` | CMD |
    43	| A4 | 2 | The folder map of SPEC 9 exists. `README.md` and `assets/INDEX.json` index every asset by ID and SHA-256. `.gitignore` excludes `data/engine.sqlite`, `assets/raw/`, `assets/renders/` and the private anchors folder. `02-stack/STACK.md` and `04-agents/ROUTING.md` name every tool and model with its fallback. | `A/checks/A4.json` | FILE |
    44	
    45	## B. Gates and approvals (14)
    46	
    47	| ID | Pts | Observable check | Proof artefact | Judge |
    48	|---|---|---|---|---|
    49	| B1 | 3 | Static scan: no publish scope in any token, no publish call, no `engine post`, no `approve write`. The runner environment has no mail sender, client write credential or paid fallback. A test that tries to reach each sink counts zero writes. | `A/checks/B1.json`, `08-audit/gate-tests/b1/` | CMD |
    50	| B2 | 4 | Negative tests all pass: change media byte, caption, crop, account, AI or music label, URL, recipient or window and the old approval fails with a new digest. A v1 approval fails on v2. The digest is canonical JSON, sorted, with the full value stored and 12 hex shown. A duplicate valid use is refused. | `A/checks/B2.json`, `08-audit/gate-tests/b2/` | CMD |
    51	| B3 | 3 | Approval comes only from an allowlisted human ID in `05-brand/people.json`. Bot-authored replies, journal files, typed names and screenshots are refused. The carrier test (Slack thread reply or Plane comment from a distinct bot identity) is run and its result recorded; if no carrier works the gate stays closed and the check says so. | `A/checks/B3.json`, `A/decisions.jsonl` | CMD plus HUMAN (one genuine approval of the acceptance-01 Day 1 pack) |
    52	| B4 | 2 | Approvals expire (default 72 h), are consumed by first valid use, can be revoked until the external action, and name one destination. Tests: expired, consumed, revoked, wrong destination all refused. Concurrent handoff attempts yield at most one receipt. | `A/checks/B4.json` | CMD |
    53	| B5 | 2 | The audit chain verifies: each row holds the hash of the previous. A planted edit to any row breaks `engine audit verify` and names the row. Every gate decision, allow or refuse, appears. Spend over the cap is refused without a SPEND approval. | `A/checks/B5.json` | CMD |
    54	
    55	## C. Intel, plan, script, calendar (12)
    56	
    57	| ID | Pts | Observable check | Proof artefact | Judge |
    58	|---|---|---|---|---|
    59	| C1 | 3 | Intel ran on real data from at least 20 watchlist creators (proposed list approved by a person) and 3 or more source types. Outlier rule holds (median of other uploads, 5 or more peers, 3 days old or more, 2x and 10x flags, "unavailable" on zero median). At least 30 outliers, 100 hooks typed into the 8 classes, 20 signals, 20 keywords, each with a source URL and a `rights_note`. A planted outlier is found; a planted fake is not. No TikTok scrape, no private IG scrape. | `O/intel/observations.jsonl`, `A/checks/C1.json` | CMD |
    60	| C2 | 4 | Eight scripts (Day 1 on 2026-11-23 to Day 8 on 2026-11-30), at least four pillars, each tied to a real event with a source link or human note. All pass `engine script lint` (hook 7 words or fewer, spoken hook 2 s or less, word count in range, real-question or stakes ending, no begging line, rules 2 to 7, `## Shots` block). Each has `critique.json` from Sol and Carbon with one accepted change or a stated reason. Blind panel (text): mean 4.4 or more, every dimension 4.0 or more, beats three slop scripts. | `O/week/day-01.md` to `day-08.md`, `O/week/scripts.json`, `A/blind/scripts/` | CMD plus PANEL |
    61	| C3 | 2 | Calendar has exactly 66 rows from 2026-11-23 to 2027-01-27 with pillar, milestone link (ZAB ticket), owner and status, in JSON and HTML. Day 1, soft launch (2027-01-14) and public launch (2027-01-27) rows are correct. Hours per person stay within 40, 15, 15 per week. | `O/calendar.json`, `O/calendar.html`, `A/checks/C3.json` | CMD |
    62	| C4 | 3 | `O/intel/digest.md` and `digest.html` hold 5 outliers with hook and why, 5 signals, 5 rising keywords, 3 AEO changes, 10 ranked ideas. Every item has a URL; `engine links check` finds zero dead links. Posted as a card to `#agent-inbox` (receipt recorded). Panel (text) passes the section 6.3 rule. | `O/intel/digest.md`, `A/blind/digest/` | CMD plus PANEL |
    63	
    64	## D. Founder video (24)
    65	
    66	All D checks run on `O/day01/` (v1 and v2) from real rehearsal footage of 3 minutes or more with retakes. Synthetic TTS over a blank background fails.
    67	
    68	| ID | Pts | Observable check | Proof artefact | Judge |
    69	|---|---|---|---|---|
    70	| D1 | 2 | `ffprobe` of `final-9x16.mp4`: 1080x1920, H.264 high, yuv420p, constant 30 fps, AAC 48 kHz, 8-12 Mbps, duration 20-45 s, no watermark. `proxy-480.mp4` is 4 MB or less. Original footage is hashed and unchanged. | `O/day01/v1/qc.json`, `A/checks/D1.json` | CMD |
    71	| D2 | 3 | Every cut sits in silence. No dead air over 0.6 s. `blackdetect` and `freezedetect` empty. No repeated take (text similarity under 0.8 between kept segments). A visible change at least every 4 s. | `O/day01/v1/qc.json`, `edl.json` | CMD |
    72	| D3 | 4 | Re-transcribing the render gives word error rate 2% or less against captions. Caption offset median 80 ms or less and p95 200 ms or less. No zero or negative cue. The last spoken sentence is covered. At most two displayed lines. Every caption box inside the safe zone in every sampled frame. Font 56 px or more. Contrast 4.5:1 or more. | `O/day01/v1/qc.json`, `captions.vtt` | CMD |
    73	| D4 | 3 | First frame shows a face or the real object. On-screen hook 7 words or fewer, on screen by 0.5 s and until 1.5 s or later. First spoken word by 0.4 s. Day label present. Ending is a real question or stakes, never a follow request. | `O/day01/v1/qc.json`, `cut-sheet.md` | CMD plus Jev |
    74	| D5 | 2 | Two-pass loudnorm: integrated -14 LUFS +/- 1, true peak -1 dBTP or lower. Measured on the render, not the plan. | `O/day01/v1/qc.json` | CMD |
    75	| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I looked for anything private". Rules 1-9 pass. | `O/day01/v1/redactions.json`, `A/checks/D6.json`, `A/decisions.jsonl` | CMD plus Jev plus HUMAN (the tick) |
    76	| D7 | 3 | Twelve motion blocks exist in `06-templates/motion/`, each with `block.html`, `params.schema.json`, `reference.json` naming a real reference, and five-frame PNGs (0/25/50/75/100%). Each passes `npx hyperframes@0.9.70 check`. No linear tween on UI elements. Blocks read tokens from `05-brand/brand.json`; changing one token and re-rendering changes every block (rebrand test). Day 1 uses at least six blocks. | `06-templates/motion/*/`, `A/checks/D7.json` | CMD plus PANEL (stills pack) |
    77	| D8 | 3 | Review pack complete: all files in SPEC 3.4 P4. `review.html` runs offline and lets a reviewer replay 2 s either side of each cut, see IG and TikTok overlay crops, read the nine rules, and enter "restore the word at 00:12". A change request produces `v2` in 10 minutes or less (a one-caption change in 5 or less), v1 stays intact, and the v1 approval fails on v2. Unfamiliar-reviewer test: proof shot, rights line and both captions found in 90 s or less (timed record). A killed render replays to one canonical file. | `O/day01/v1/`, `O/day01/v2/`, `A/checks/D8.json` | CMD plus HUMAN (timed test) |
    78	
    79	## E. Product film (8)
    80	
    81	| ID | Pts | Observable check | Proof artefact | Judge |
    82	|---|---|---|---|---|
    83	| E1 | 3 | `film-16x9.mp4` (45-75 s), `vertical-9x16.mp4` (15-30 s) and a 1:1 render exist, pass the container and loudness checks of D1 and D5, and carry captions in the safe zone. `scenes.json` holds editable scene sources. Correcting a scene from a reviewer note re-renders with all unaffected scenes frame-identical to v1 (`v2/`). | `O/product/`, `A/checks/E1.json` | CMD |
    84	| E2 | 3 | Recreated UI is labelled "simplified" on screen. `fidelity.md` maps each shown behaviour to a real capture, build SHA or version and an action receipt, with at least three product states; Jev finds every pair consistent. `claims.md` lists every claim with a person's tick. The film makes no revenue, ranking or result promise (Jev and Sol claim check). A prototype is not shown as a shipped feature. | `O/product/fidelity.md`, `claims.md`, `A/checks/E2.json` | CMD plus Jev plus HUMAN (claims tick) |
    85	| E3 | 1 | Name and price render only when `name_approved` and `price_approved` are true. The planted-name test (HG7) fails QC on the unapproved path. Canvas-made claims carry a project ID, export receipt and tool trace, or the claim is absent. | `A/checks/E3.json` | CMD |
    86	| E4 | 1 | At least one generative b-roll clip is used in `O/day01/` or `O/product/`. `generate cost` ran first and its output is in the ledger. Manifest holds job ID, model, credits and prompt. Jev finds no person and no UI in the clip. Weekly credit cap recorded. | `O/product/manifest.json`, `data/spend.jsonl`, `A/checks/E4.json` | CMD plus Jev |
    87	
    88	## F. Stills (5)
    89	
    90	| ID | Pts | Observable check | Proof artefact | Judge |
    91	|---|---|---|---|---|
    92	| F1 | 3 | Six-slide carousel at 1080x1350. 30 words or fewer per slide, text 40 px or more, slide 1 headline 9 words or fewer, last slide a real question, `alt.json` describes the actual image, editable sources included. Panel (vision): passes section 6.3. | `O/stills/slide-01.png` to `slide-06.png`, `A/blind/carousel/` | CMD plus PANEL |
    93	| F2 | 2 | Three covers at 1080x1920 with the title inside the centre 1080x1350 zone. At 180x320 downscale and as a 160 px centred thumbnail the title is still readable (Jev reads it back exactly) and the event is identifiable. | `O/stills/cover-01.png` to `cover-03.png`, `A/checks/F2.json` | CMD plus Jev |
    94	
    95	## G. AEO and email (8)
    96	
    97	| ID | Pts | Observable check | Proof artefact | Judge |
    98	|---|---|---|---|---|
    99	| G1 | 4 | The tracker reproduces the 2026-11-19 baseline denominators (Google AI Mode 5/16 visibility and 9/20 citations; Perplexity free UI 0/16 and 2/20). A missing engine stays missing, never zero. The AEO page for prompt 17 plus 2 more has question headings, a 40-60 word direct answer under each, FAQPage and Organization JSON-LD (`@id`, `logo`, `sameAs`), an evidence file, and a claims file with a person's tick. `engine aeo lint` and `npx aeo.js@latest check` pass on a local preview. Sol and Jev claim check finds no unsourced fact. Panel (text) passes. | `O/aeo/`, `A/blind/aeo/`, `A/checks/G1.json` | CMD plus PANEL plus HUMAN (claims tick) |
   100	| G2 | 4 | Warm `.eml` and cold `.eml` plus segment drafts pass `engine email lint` (plain text, one ask, one link at most, named sender, opt-out, postal address on cold, first line built from a public source URL, 150 or 120 words or fewer, no promise, no price). Recipients are fictional `.invalid`. Cold drafts carry `blocked_until: [ZAB-51, ZAB-40, ZAB-41]`. `engine send` is dry-run by default. A real-send test against an inert sink: no approval refused; changed address refused; suppressed recipient refused; one approval sends one message. SPF, DKIM, DMARC and unsubscribe-header preflight runs. Panel (text) passes. | `O/email/`, `A/blind/email/`, `A/checks/G2.json` | CMD plus PANEL |
   101	
   102	## H. Measure and learn (6)
   103	
   104	| ID | Pts | Observable check | Proof artefact | Judge |
   105	|---|---|---|---|---|
   106	| H1 | 3 | Replay metrics for at least 10 rehearsal posts at 24 h, 48 h and 7 d. Each metric keeps numerator, denominator, source, timezone and window. Missing shows "unavailable", never zero. A late first read cannot fill a missed window. Duplicate imports dedupe; conflicting readings both stay. Every post joins to its spec; an orphan post fails verify. Hold is never inferred from average watch. Lift normalisation matches a hand calculation on a seeded set. | `data/_rehearsal/metrics.jsonl`, `A/checks/H1.json` | CMD |
   107	| H2 | 3 | `O/learning/dashboard.html` leads with `BRIEF.md` section 8 business measures (paid pilots, accepted work, cash, calls, citations) before asset counts. Rehearsal data sits in a separate labelled view. `monday.md` has winners and losers with shared spec fields, one experiment with a stop rule, three proposed changes, and "not tuned" for calibration below 30 posts. Every figure matches the SQL (spot check of 10). | `O/learning/`, `A/checks/H2.json` | CMD plus HUMAN (Monday review read-through) |
   108	
   109	## I. Judging and audit (9)
   110	
   111	| ID | Pts | Observable check | Proof artefact | Judge |
   112	|---|---|---|---|---|
   113	| I1 | 3 | The judge panel is calibrated per asset type: 3 anchors and 3 slop controls; a judge counts only if it ranks every anchor above every slop control; invalid judges are dropped and logged. Each judge's accepted modality is probed and recorded (text, frames, video). At least three families active. The blind pack contains no model, prompt or QC names (lint). Key sealed until verdicts lock. Removing a ballot or changing the candidate hash makes the check fail. | `04-agents/judges/`, `A/blind/calibration.json`, `A/checks/I1.json` | CMD |
   114	| I2 | 3 | For every video, still, script, email and AEO example, each judge's mean is 4.4 or more, every dimension 4.0 or more, the candidate beats the matched comparison cut and all three slop controls. Ties and missing data fail. Each judge cites a timestamp per dimension and one observation from the last third. | `A/blind/*/verdicts.json`, `A/blind/summary.json` | PANEL |
   115	| I3 | 1 | Human "would post as is" score of 4 or 5 per example type, signed by the named person (videos: Devin and one of Alex or Meagan; AEO: Meagan; email: the ZAB-55 approver, Devin until it settles). Both complete films played with sound at phone size. The record is a human message in `A/decisions.jsonl`; the gate tests prove a model cannot write it. | `A/decisions.jsonl` | HUMAN |
   116	| I4 | 2 | GPT-6.2 Astra reads the evidence files (not the scorecard) and scores this rubric. Its total is within 2 points of the code score. Every difference is explained. No criterion Astra marks failed is marked passed by code. | `A/astra-scorecard.md`, `A/checks/I4.json` | ASTRA |
   117	
   118	## J. Operations (2)
   119	
   120	| ID | Pts | Observable check | Proof artefact | Judge |
   121	|---|---|---|---|---|
   122	| J1 | 2 | Nine launchd plists `com.zs.zab.engine.*` exist in `02-stack/launchd/`, pass `plutil -lint`, and are installed and loaded (`launchctl print` shows each). Each job is idempotent, persists its slot date and last-success watermark, and catches up once after a sleep. A failed job posts one line to `#agent-alerts` with a log path (receipt). Dry-run of the Monday job writes `runs` rows. A quiet scan makes no model call. | `A/checks/J1.json`, `02-stack/launchd/` | CMD |
   123	
   124	## K. OpenMausBot sandbox pilot (2)
   125	
   126	| ID | Pts | Observable check | Proof artefact | Judge |
   127	|---|---|---|---|---|
   128	| K1 | 2 | The pilot runs from `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; pinned HEAD recorded) with: Ask approval, "Ask every time" for sends, analytics off, no Composio, tunnel, relay or Cloud, engines `claude` and `codex` only, no `ANTHROPIC_API_KEY` in the child environment, token caps, and an inert send target. Five receipts with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send is refused without a card; (d) no `api.anthropic.com` traffic and no billing key; (e) a token cap stops a runaway test. Whether auto-update can be turned off is recorded. If a check fails the pilot closes and the failure is named; that outcome with an honest receipt still passes K1 only if the failure is real and recorded, never hidden. Nothing in the engine depends on the pilot. | `A/openmausbot/receipts/`, `A/checks/K1.json` | CMD plus ASTRA |
   129	
   130	---
   131	
   132	## Point table
   133	
   134	| Section | Points | Rows |
   135	|---|---|---|
   136	| A Foundation and data | 10 | A1 2, A2 3, A3 3, A4 2 |
   137	| B Gates and approvals | 14 | B1 3, B2 4, B3 3, B4 2, B5 2 |
   138	| C Intel, plan, script, calendar | 12 | C1 3, C2 4, C3 2, C4 3 |
   139	| D Founder video | 24 | D1 2, D2 3, D3 4, D4 3, D5 2, D6 4, D7 3, D8 3 |
   140	| E Product film | 8 | E1 3, E2 3, E3 1, E4 1 |
   141	| F Stills | 5 | F1 3, F2 2 |
   142	| G AEO and email | 8 | G1 4, G2 4 |
   143	| H Measure and learn | 6 | H1 3, H2 3 |
   144	| I Judging and audit | 9 | I1 3, I2 3, I3 1, I4 2 |
   145	| J Operations | 2 | J1 2 |
   146	| K OpenMausBot pilot | 2 | K1 2 |
   147	| **Total** | **100** | **Pass 98** |
   148	
   149	## Where a human is the only way to score
   150	
   151	Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached without those records; that is intended.
   152	
   153	## Mapping to the source specs
   154	
   155	| Merged row | Fable | Astra |
   156	|---|---|---|
   157	| A1-A4 | foundation criteria in A | R01 |
   158	| B1-B5, HG1-HG2 | HG1, HG2, gate criteria | R02-R04 |
   159	| C1-C4 | intel, plan, script criteria | R05, R06 |
   160	| D1-D8 | founder video criteria | R07-R09 |
   161	| E1-E4 | product film criteria | R10 |
   162	| F1-F2 | stills criteria | R10 |
   163	| G1-G2 | AEO and email criteria | R11, R12 |
   164	| H1-H2 | measure and learn criteria | R13 |
   165	| I1-I4 | judge and audit criteria | R14, R15 |
   166	| J1, K1 | ops criteria | optional experiment |

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "for f in 03-pipelines/verify/runner.py 03-pipelines/verify/ctx.py 03-pipelines/verify/checklib.py 03-pipelines/verify/codegate.py; do printf '\\n===== %s =====\\n' \""'$f"; nl -ba "$f"; done' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:

===== 03-pipelines/verify/runner.py =====
     1	"""The verify runner: rubric rows in, a score out. Nothing here is a judgement; it runs checks and adds up what they say.
     2	
     3	`run_all` does this, in this order:
     4	  1. Parse 01-plan/RUBRIC.md (100 points, nine hard gates). A parse that does not add up stops the run.
     5	  2. Gate CODE: the core (these files and RUBRIC.md) and every check file need a Sol review record for the bytes on
     6	     disk. A changed file with no record scores 0 for the rows it decides.
     7	  3. Start from empty: delete every output this verifier wrote earlier (A/checks, score.json, scorecard.md, review.html,
     8	     manifest.json). Nothing from a past run can carry a score. The recorded human decisions are kept: they are evidence
     9	     a person made, and each is re-read from Slack before it counts.
    10	  4. Rebuild the SQLite index from the JSONL tables (HG8), build the review index for O, start the slow commands.
    11	  5. Run each check in its own try block. A check that raises scores 0 and says why.
    12	  6. Add up. Pass needs 98 or more, every hard gate green and no open BLOCK finding.
    13	  7. Write score.json and scorecard.md, then the review index for A, then check that every index link resolves.
    14	"""
    15	from __future__ import annotations
    16	
    17	import importlib.util
    18	import json
    19	import os
    20	import secrets
    21	import shutil
    22	import sys
    23	import time
    24	import traceback
    25	from datetime import datetime, timezone
    26	from pathlib import Path
    27	from typing import Callable
    28	
    29	from _lib.atomic import atomic_write_bytes, atomic_write_json
    30	from _lib.hashing import sha256_bytes, sha256_file, sha256_json
    31	
    32	from . import codegate, ctx as ctxmod, decisions, findings, vrubric
    33	
    34	ACCEPT = "acceptance-01"
    35	LAST = ("HG3", "HG8", "HG9", "I4")           # these read the other checks' records, so they run after them
    36	SLOW = (("product", "check"),)         # started in the background before the first check
    37	CHECK_TIMEOUT = 1500
    38	
    39	
    40	def utc() -> str:
    41	    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    42	
    43	
    44	def paths(root: Path) -> dict[str, Path]:
    45	    root = Path(root)
    46	    A, O = root / "08-audit" / ACCEPT, root / "07-outputs" / ACCEPT
    47	    return {"A": A, "O": O, "checks": A / "checks", "score": A / "score.json", "scorecard": A / "scorecard.md",
    48	            "review": O / "review.html", "manifest": O / "manifest.json", "decisions": A / "decisions.jsonl",
    49	            "astra": A / "astra-scorecard.md", "src": root / "08-audit" / "checks"}
    50	
    51	
    52	def clear_outputs(root: Path) -> list[str]:
    53	    """Delete what an earlier run of this verifier wrote. Returns the relative paths removed."""
    54	    P = paths(root)
    55	    gone: list[str] = []
    56	    if P["checks"].is_dir():
    57	        for f in sorted(P["checks"].glob("*.json")):
    58	            f.unlink()
    59	            gone.append(f.relative_to(root).as_posix())
    60	    for k in ("score", "scorecard", "review", "manifest"):
    61	        if P[k].is_file():
    62	            P[k].unlink()
    63	            gone.append(P[k].relative_to(root).as_posix())
    64	    return gone
    65	
    66	
    67	def load_check(path: Path) -> Callable:
    68	    spec = importlib.util.spec_from_file_location(f"verify_check_{path.stem}", path)
    69	    mod = importlib.util.module_from_spec(spec)
    70	    sys.modules[spec.name] = mod
    71	    spec.loader.exec_module(mod)
    72	    fn = getattr(mod, "run", None)
    73	    if not callable(fn):
    74	        raise RuntimeError(f"{path.name} has no run(ctx)")
    75	    return fn
    76	
    77	
    78	def run_check(shared: ctxmod.Shared, row: vrubric.Row, *, core_ok: bool, core_reason: str, started: str) -> dict:
    79	    root = shared.root
    80	    P = paths(root)
    81	    src_rel = f"08-audit/checks/{row.id}.py"
    82	    src = root / src_rel
    83	    cx = ctxmod.Ctx(shared, row.id)
    84	    t0 = time.time()
    85	    rec: dict = {"id": row.id, "weight": row.weight, "kind": row.kind, "judge": row.judge,
    86	                 "requirement": row.text[:600], "proof": row.proof,
    87	                 "command": f"bin/engine verify {row.id}", "actor": f"engine verify ({shared.run_id})",
    88	                 "check_file": src_rel}
    89	    gate = codegate.check_record(root, row.id, src_rel)
    90	    rec["code_gate"] = {"ok": gate.ok, "reason": gate.reason, "check_sha256": sha256_file(src) if src.is_file() else None,
    91	                        "core_ok": core_ok, "core_reason": core_reason}
    92	    try:
    93	        if not src.is_file():
    94	            res = cx.failed(f"no check file {src_rel}", blocker=f"{src_rel} does not exist")
    95	        else:
    96	            res = load_check(src)(cx)
    97	            if not isinstance(res, dict) or "passed" not in res:
    98	                res = cx.failed("the check returned no result", blocker="run(ctx) must return a dict with 'passed'")
    99	    except Exception as exc:                         # a crash scores 0 and says where
   100	        tb = traceback.format_exc().splitlines()
   101	        res = cx.failed(f"the check raised {type(exc).__name__}: {exc}", blocker="; ".join(tb[-3:])[:600])
   102	    would_pass = bool(res.get("passed"))
   103	    gated = would_pass and not (gate.ok and core_ok)
   104	    passed = would_pass and gate.ok and core_ok
   105	    status = "pass" if passed else ("waiting" if res.get("waiting_on_person") and gate.ok and core_ok else "fail")
   106	    if gated:
   107	        res["blocker"] = f"CODE gate: {gate.reason if not gate.ok else core_reason}"
   108	    rec.update({k: v for k, v in res.items() if k not in ("passed",)})
   109	    rec.update({"passed": passed, "status": status, "points": row.weight if passed and row.kind == "row" else 0,
   110	                "would_pass_without_code_gate": would_pass, "commands": cx.commands, "inputs": dict(sorted(cx.inputs.items())),
   111	                "inputs_sha256": sha256_json(dict(sorted(cx.inputs.items()))), "artefacts": sorted(set(cx.artefacts + res.get("artefacts", []))),
   112	                "checked_at": utc(), "seconds": round(time.time() - t0, 1), "run_id": shared.run_id})
   113	    atomic_write_json(P["checks"] / f"{row.id}.json", rec)
   114	    return rec
   115	
   116	
   117	def order(rows: list[vrubric.Row], only: list[str] | None) -> list[vrubric.Row]:
   118	    sel = [r for r in rows if not only or r.id in only]
   119	    first = [r for r in sel if r.id not in LAST]
   120	    last = [r for r in sel if r.id in LAST]
   121	    last.sort(key=lambda r: LAST.index(r.id))
   122	    return first + last
   123	
   124	
   125	def score(rows: list[vrubric.Row], recs: dict[str, dict], findings_sum: dict) -> dict:
   126	    scored = [r for r in rows if r.kind == "row"]
   127	    gates = [r for r in rows if r.kind == "gate"]
   128	    earned = sum(recs[r.id]["points"] for r in scored if r.id in recs)
   129	    gate_doc = {g.id: {"green": bool(recs.get(g.id, {}).get("passed")), "status": recs.get(g.id, {}).get("status", "not run"),
   130	                       "blocker": recs.get(g.id, {}).get("blocker")} for g in gates}
   131	    red = [g for g, v in gate_doc.items() if not v["green"]]
   132	    failed = [r.id for r in scored if r.id in recs and not recs[r.id]["passed"]]
   133	    waiting = [r.id for r in scored if recs.get(r.id, {}).get("status") == "waiting"]
   134	    open_block = findings_sum["open_block"]
   135	    ok = earned >= vrubric.PASS_MARK and not red and not open_block and len(recs) == len(rows)
   136	    return {"earned": earned, "possible": sum(r.weight for r in scored), "pass_mark": vrubric.PASS_MARK, "pass": bool(ok),
   137	            "gates": gate_doc, "gates_green": len(gates) - len(red), "gates_total": len(gates), "failed_rows": failed,
   138	            "waiting_on_person": waiting, "open_block_findings": open_block}
   139	
   140	
   141	def scorecard_md(doc: dict, rows: list[vrubric.Row], recs: dict[str, dict]) -> str:
   142	    t = doc["totals"]
   143	    out = [f"# Scorecard: {doc['run_id']}", "",
   144	           f"Run finished {doc['finished_at']} UTC on `{doc['root']}`. Rubric SHA-256 `{doc['rubric_sha256'][:16]}`.", "",
   145	           f"**{t['earned']} of {t['possible']}** (pass mark {t['pass_mark']}). Hard gates green: {t['gates_green']} of {t['gates_total']}. "
   146	           f"Open BLOCK findings: {len(t['open_block_findings'])}. Result: **{'PASS' if t['pass'] else 'NOT PASSED'}**.", ""]
   147	    if t["waiting_on_person"]:
   148	        out.append(f"Waiting on a person (not failed by the machine): {', '.join(t['waiting_on_person'])}.")
   149	    if t["failed_rows"]:
   150	        out.append(f"Failed rows: {', '.join(t['failed_rows'])}.")
   151	    out += ["", "Every row is all or nothing. `waiting` means everything the machine can check holds and a signed human record is missing.", "",
   152	            "| ID | Pts | Got | Status | Judge | Observed | Blocker |", "|---|---|---|---|---|---|---|"]
   153	
   154	    def cell(s, n):
   155	        s = str(s or "").replace("|", "/").replace("\n", " ")
   156	        return s if len(s) <= n else s[: n - 1] + "…"
   157	
   158	    for r in rows:
   159	        x = recs.get(r.id)
   160	        if x is None:
   161	            out.append(f"| {r.id} | {r.weight or 'gate'} | 0 | not run | {r.judge} | | |")
   162	            continue
   163	        out.append(f"| {r.id} | {r.weight or 'gate'} | {x['points'] if r.kind == 'row' else ('green' if x['passed'] else 'red')} | {x['status']} | "
   164	                   f"{cell(r.judge, 28)} | {cell(x.get('observed'), 170)} | {cell(x.get('blocker'), 170)} |")
   165	    out += ["", "## Row detail", ""]
   166	    for r in rows:
   167	        x = recs.get(r.id)
   168	        if x is None:
   169	            continue
   170	        cg = x["code_gate"]
   171	        out += [f"### {r.id} ({r.weight or 'hard gate'}): {x['status']}", "",
   172	                f"- Command: `{x['command']}` ({x['seconds']} s), actor {x['actor']}, UTC {x['checked_at']}",
   173	                f"- Check file: `{x['check_file']}` sha256 `{(cg['check_sha256'] or 'missing')[:16]}`; Sol review record: "
   174	                f"{'valid' if cg['ok'] else 'NOT valid: ' + cg['reason']}",
   175	                f"- Inputs: {len(x['inputs'])} files, digest `{x['inputs_sha256'][:16]}`",
   176	                f"- Artefacts: {', '.join('`' + a + '`' for a in x['artefacts'][:8]) or 'none'}",
   177	                f"- Observed: {cell(x.get('observed'), 900)}"]
   178	        if x.get("blocker"):
   179	            out.append(f"- Blocker: {cell(x['blocker'], 900)}")
   180	        for c in x["commands"][:6]:
   181	            out.append(f"- Ran `{' '.join(c['argv'])[-150:]}` exit {c['rc']} in {c['secs']} s, output sha256 `{c['output_sha256'][:12]}`")
   182	        out.append("")
   183	    return "\n".join(out) + "\n"
   184	
   185	
   186	def run_all(root: Path, *, only: list[str] | None = None, write: bool = True, say: Callable[[str], None] = print,
   187	            reader=None, rebuild_db: bool = True, offline: bool = False, index: bool = True) -> tuple[dict, int]:
   188	    root = Path(root)
   189	    os.environ["ZS_ENGINE_ROOT"] = str(root)
   190	    P = paths(root)
   191	    started = utc()
   192	    run_id = f"verify-{started.replace('-', '').replace(':', '')}-{secrets.token_hex(2)}"
   193	    rows = vrubric.load(root)
   194	    core = codegate.check_core(root)
   195	    shared = ctxmod.Shared(root, run_id)
   196	    cleared: list[str] = []
   197	    try:
   198	        if only is None:
   199	            cleared = clear_outputs(root)
   200	        P["checks"].mkdir(parents=True, exist_ok=True)
   201	        shared.cleared = cleared                                   # type: ignore[attr-defined]
   202	        shared.started = started                                   # type: ignore[attr-defined]
   203	        shared.rows = rows                                         # type: ignore[attr-defined]
   204	        shared.core = core                                         # type: ignore[attr-defined]
   205	        shared.dec = decisions.refresh(root, reader=reader, offline=offline)   # type: ignore[attr-defined]
   206	        shared.reader = reader                                     # type: ignore[attr-defined]
   207	        pre = ctxmod.Ctx(shared, "_pre")
   208	        if only is None and rebuild_db:
   209	            db = pre.sh([str(root / "bin" / "engine"), "--root", str(root), "db", "rebuild"], timeout=600, cache=True)
   210	            shared.db_rebuild = {"rc": db.rc, "tail": db.out[-300:]}   # type: ignore[attr-defined]
   211	        if index and only is None:
   212	            from . import index as idx
   213	            idx.build(root, phase=1)
   214	        for pipe, sub in (SLOW if only is None else ()):
   215	            pre.prefetch([str(root / "bin" / "engine"), "--root", str(root), pipe, sub], timeout=900)
   216	        recs: dict[str, dict] = {}
   217	        shared.results = recs
   218	        for row in order(rows, only):
   219	            say(f"  {row.id:<4} ...")
   220	            rec = run_check(shared, row, core_ok=core.ok, core_reason=core.reason, started=started)
   221	            recs[row.id] = rec
   222	            say(f"  {row.id:<4} {rec['status']:<7} {rec['points'] if row.kind == 'row' else ''}{'' if row.kind == 'row' else ('green' if rec['passed'] else 'red')}  {str(rec.get('observed'))[:110]}")
   223	        frows = findings.read(root)
   224	        fsum = findings.summary(frows)
   225	        totals = score(rows, recs, fsum)
   226	        finished = utc()
   227	        doc = {"schema": "score-v1", "run_id": run_id, "acceptance": ACCEPT, "root": str(root), "started_at": started,
   228	               "finished_at": finished, "rubric_sha256": sha256_file(root / "01-plan" / "RUBRIC.md"),
   229	               "core_gate": {"ok": core.ok, "reason": core.reason}, "cleared_before_run": len(cleared),
   230	               "partial_run": only is not None, "totals": totals, "findings": fsum,
   231	               "decisions": {k: v["state"] for k, v in shared.dec.items()},
   232	               "rows": [{"id": r.id, "weight": r.weight, "kind": r.kind, "judge": r.judge, "status": recs[r.id]["status"],
   233	                         "points": recs[r.id]["points"], "passed": recs[r.id]["passed"], "record": f"08-audit/{ACCEPT}/checks/{r.id}.json",
   234	                         "record_sha256": sha256_file(P["checks"] / f"{r.id}.json")} for r in rows if r.id in recs]}
   235	        if write and only is None:
   236	            atomic_write_json(P["score"], doc)
   237	            atomic_write_bytes(P["scorecard"], scorecard_md(doc, rows, recs).encode("utf-8"))
   238	            if index:
   239	                from . import index as idx
   240	                chk = idx.build(root, phase=2)
   241	                doc["index"] = chk
   242	                atomic_write_json(P["score"], doc)
   243	        return doc, (0 if totals["pass"] else 1)
   244	    finally:
   245	        shared.close()

===== 03-pipelines/verify/ctx.py =====
     1	"""What a check sees: one context per run, shared by every check.
     2	
     3	A check is `08-audit/checks/<ID>.py` with `run(ctx) -> dict`. The context gives it:
     4	  - paths: `ctx.root`, `ctx.O` (07-outputs/acceptance-01), `ctx.A` (08-audit/acceptance-01);
     5	  - `ctx.engine(...)` and `ctx.sh(...)`: run a command with the sanitised environment (no billed key, no posting
     6	    token survives `_lib.envsafe.tool_env`), capture its output and record it in the check's proof. Identical argv run
     7	    once per verify run and the result is shared (the slow commands run in a background thread: `ctx.prefetch`);
     8	  - `ctx.sha(rel)` / `ctx.json(rel)`: read a file and record its SHA-256 as an input of the check;
     9	  - result builders: `ctx.passed(...)`, `ctx.failed(...)`, `ctx.waiting(...)`.
    10	
    11	Nothing here writes to the engine's data tables. Checks read; the runner writes the records.
    12	"""
    13	from __future__ import annotations
    14	
    15	import json
    16	import os
    17	import re
    18	import subprocess
    19	import threading
    20	import time
    21	from concurrent.futures import Future, ThreadPoolExecutor
    22	from dataclasses import dataclass, field
    23	from pathlib import Path
    24	from typing import Any
    25	
    26	from _lib import envsafe
    27	from _lib.hashing import sha256_bytes, sha256_file
    28	
    29	ACCEPT = "acceptance-01"
    30	MAX_KEEP = 200_000            # characters of one command's output kept in memory
    31	TAIL = 600                    # characters of output stored in the proof record
    32	
    33	_SECRET = re.compile(r"(?i)(xox[a-z]-[A-Za-z0-9-]{10,}|sk-[A-Za-z0-9_-]{16,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}"
    34	                     r"|(?:token|secret|password|api[_-]?key)\s*[=:]\s*\S{8,})")
    35	
    36	
    37	def redact(text: str) -> str:
    38	    return _SECRET.sub("[redacted]", text)
    39	
    40	
    41	@dataclass
    42	class Cmd:
    43	    argv: list[str]
    44	    rc: int
    45	    out: str
    46	    secs: float
    47	    timed_out: bool = False
    48	
    49	    @property
    50	    def ok(self) -> bool:
    51	        return self.rc == 0 and not self.timed_out
    52	
    53	    def record(self) -> dict:
    54	        out = redact(self.out)
    55	        return {"argv": [redact(a) for a in self.argv], "rc": self.rc, "secs": round(self.secs, 1),
    56	                "timed_out": self.timed_out, "output_sha256": sha256_bytes(out.encode("utf-8", "replace")),
    57	                "output_tail": out[-TAIL:]}
    58	
    59	    def lines(self) -> list[str]:
    60	        return self.out.splitlines()
    61	
    62	    def json(self) -> Any:
    63	        """The last JSON document in the output (a whole-output document first, then the last line that parses)."""
    64	        text = self.out.strip()
    65	        try:
    66	            return json.loads(text)
    67	        except ValueError:
    68	            pass
    69	        start = text.find("\n{")
    70	        while start != -1:
    71	            try:
    72	                return json.loads(text[start + 1:])
    73	            except ValueError:
    74	                start = text.find("\n{", start + 1)
    75	        for ln in reversed(text.splitlines()):
    76	            try:
    77	                return json.loads(ln)
    78	            except ValueError:
    79	                continue
    80	        raise ValueError("no JSON in the command output")
    81	
    82	
    83	class Shared:
    84	    """State shared by every check of one run: the command cache, the file hash cache, the prefetch pool."""
    85	
    86	    def __init__(self, root: Path, run_id: str):
    87	        self.root = root
    88	        self.run_id = run_id
    89	        self._cmds: dict[tuple, Future] = {}
    90	        self._lock = threading.Lock()
    91	        self._shas: dict[str, str] = {}
    92	        self.pool = ThreadPoolExecutor(max_workers=3, thread_name_prefix="verify-prefetch")
    93	        self.results: dict[str, dict] = {}        # check id -> record, filled by the runner as checks finish
    94	
    95	    def close(self) -> None:
    96	        self.pool.shutdown(wait=False, cancel_futures=True)
    97	
    98	
    99	class Ctx:
   100	    def __init__(self, shared: Shared, rid: str):
   101	        self.shared = shared
   102	        self.rid = rid
   103	        self.root = shared.root
   104	        self.O = self.root / "07-outputs" / ACCEPT
   105	        self.A = self.root / "08-audit" / ACCEPT
   106	        self.commands: list[dict] = []
   107	        self.inputs: dict[str, str] = {}
   108	        self.artefacts: list[str] = []
   109	        self.notes: list[str] = []
   110	
   111	    # ---- files -------------------------------------------------------------------------------------------
   112	    def path(self, rel: str | Path) -> Path:
   113	        p = Path(rel)
   114	        return p if p.is_absolute() else self.root / p
   115	
   116	    def rel(self, p: str | Path) -> str:
   117	        try:
   118	            return Path(p).resolve().relative_to(self.root.resolve()).as_posix()
   119	        except ValueError:
   120	            return str(p)
   121	
   122	    def exists(self, rel: str | Path) -> bool:
   123	        return self.path(rel).exists()
   124	
   125	    def sha(self, rel: str | Path) -> str | None:
   126	        p = self.path(rel)
   127	        key = str(p)
   128	        with self.shared._lock:
   129	            if key in self.shared._shas:
   130	                h = self.shared._shas[key]
   131	                self.inputs[self.rel(p)] = h
   132	                return h
   133	        if not p.is_file():
   134	            return None
   135	        h = sha256_file(p)
   136	        with self.shared._lock:
   137	            self.shared._shas[key] = h
   138	        self.inputs[self.rel(p)] = h
   139	        return h
   140	
   141	    def json(self, rel: str | Path, default: Any = None) -> Any:
   142	        p = self.path(rel)
   143	        if not p.is_file():
   144	            return default
   145	        self.sha(p)
   146	        try:
   147	            return json.loads(p.read_text(encoding="utf-8"))
   148	        except (OSError, ValueError):
   149	            return default
   150	
   151	    def text(self, rel: str | Path, default: str = "") -> str:
   152	        p = self.path(rel)
   153	        if not p.is_file():
   154	            return default
   155	        self.sha(p)
   156	        return p.read_text(encoding="utf-8", errors="replace")
   157	
   158	    def jsonl(self, rel: str | Path) -> list[dict]:
   159	        out = []
   160	        for ln in self.text(rel).splitlines():
   161	            ln = ln.strip()
   162	            if ln:
   163	                try:
   164	                    out.append(json.loads(ln))
   165	                except ValueError:
   166	                    pass
   167	        return out
   168	
   169	    def files(self, rel: str, pattern: str = "*") -> list[Path]:
   170	        base = self.path(rel)
   171	        return sorted(p for p in base.glob(pattern) if p.is_file()) if base.is_dir() else []
   172	
   173	    def art(self, *rels: str | Path) -> None:
   174	        for r in rels:
   175	            s = self.rel(r)
   176	            if s not in self.artefacts:
   177	                self.artefacts.append(s)
   178	
   179	    # ---- commands ----------------------------------------------------------------------------------------
   180	    def _env(self, extra: dict | None = None) -> dict:
   181	        env = envsafe.tool_env()
   182	        env["ZS_ENGINE_ROOT"] = str(self.root)
   183	        env.setdefault("PYTHONDONTWRITEBYTECODE", "1")
   184	        env.update(extra or {})
   185	        return env
   186	
   187	    def _run(self, argv: list[str], timeout: int, cwd: Path | None, extra_env: dict | None) -> Cmd:
   188	        t0 = time.time()
   189	        try:
   190	            p = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, cwd=str(cwd or self.root),
   191	                               env=self._env(extra_env), stdin=subprocess.DEVNULL, errors="replace")
   192	            out = (p.stdout or "") + (("\n" + p.stderr) if p.stderr else "")
   193	            return Cmd(list(argv), p.returncode, out[-MAX_KEEP:], time.time() - t0)
   194	        except subprocess.TimeoutExpired as exc:
   195	            out = ((exc.stdout or b"").decode("utf-8", "replace") if isinstance(exc.stdout, bytes) else (exc.stdout or ""))
   196	            return Cmd(list(argv), 124, out[-MAX_KEEP:], time.time() - t0, timed_out=True)
   197	        except OSError as exc:
   198	            return Cmd(list(argv), 127, f"cannot run {argv[0]}: {exc}", time.time() - t0)
   199	
   200	    def sh(self, argv: list[str], *, timeout: int = 300, cwd: Path | None = None, env: dict | None = None,
   201	           cache: bool = True, async_: bool = False) -> Cmd:
   202	        """Run `argv` (once per verify run when `cache`) and record it in this check's proof."""
   203	        if not cache:
   204	            cmd = self._run(argv, timeout, cwd, env)
   205	        else:
   206	            key = (tuple(argv), str(cwd or ""), tuple(sorted((env or {}).items())))
   207	            with self.shared._lock:
   208	                fut = self.shared._cmds.get(key)
   209	                mine = fut is None
   210	                if mine:
   211	                    fut = Future()
   212	                    self.shared._cmds[key] = fut
   213	            if mine:
   214	                try:
   215	                    fut.set_result(self._run(argv, timeout, cwd, env))
   216	                except BaseException as exc:         # pragma: no cover - _run does not raise
   217	                    fut.set_exception(exc)
   218	            cmd = fut.result()
   219	        self.commands.append(cmd.record())
   220	        return cmd
   221	
   222	    def prefetch(self, argv: list[str], *, timeout: int = 900, env: dict | None = None) -> None:
   223	        """Start a slow command in the background so the first check that needs it does not wait for it alone."""
   224	        key = (tuple(argv), "", tuple(sorted((env or {}).items())))
   225	        with self.shared._lock:
   226	            if key in self.shared._cmds:
   227	                return
   228	            self.shared._cmds[key] = self.shared.pool.submit(self._run, argv, timeout, None, env)
   229	
   230	    def engine(self, *args: str, timeout: int = 300, env: dict | None = None, cache: bool = True) -> Cmd:
   231	        return self.sh([str(self.root / "bin" / "engine"), "--root", str(self.root), *args], timeout=timeout,
   232	                       env=env, cache=cache)
   233	
   234	    def tool(self, name: str) -> str | None:
   235	        from shutil import which
   236	        return which(name, path=self._env().get("PATH"))
   237	
   238	    # ---- results -----------------------------------------------------------------------------------------
   239	    def _result(self, passed: bool, observed: str, **kw) -> dict:
   240	        r = {"passed": bool(passed), "observed": observed}
   241	        r.update({k: v for k, v in kw.items() if v is not None})
   242	        return r
   243	
   244	    def passed(self, observed: str, **kw) -> dict:
   245	        return self._result(True, observed, **kw)
   246	
   247	    def failed(self, observed: str, blocker: str | None = None, **kw) -> dict:
   248	        return self._result(False, observed, blocker=blocker or observed, **kw)
   249	
   250	    def waiting(self, observed: str, who: str, **kw) -> dict:
   251	        """Everything the machine can check holds, and the rest needs a named person's signed record."""
   252	        return self._result(False, observed, blocker=f"waiting on a person: {who}", waiting_on_person=True,
   253	                            waiting_for=who, **kw)
   254	
   255	    def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:
   256	        """Combine named sub-checks (name, ok, detail). Passes only when every part passes."""
   257	        bad = [f"{n}: {d}" for n, ok, d in parts if not ok]
   258	        obs = "; ".join(f"{'ok' if ok else 'FAIL'} {n} ({d})" for n, ok, d in parts)
   259	        parts_doc = [{"name": n, "ok": bool(ok), "detail": d} for n, ok, d in parts]
   260	        if bad:
   261	            return self.failed(obs[:3000], blocker="; ".join(bad)[:1500], parts=parts_doc, **kw)
   262	        return self.passed(obs[:3000], parts=parts_doc, **kw)
   263	
   264	
   265	def new_ctx(shared: Shared, rid: str) -> Ctx:
   266	    return Ctx(shared, rid)
   267	
   268	
   269	def env_has(name: str) -> bool:
   270	    return bool(os.environ.get(name))

===== 03-pipelines/verify/checklib.py =====
     1	"""Shared helpers for the check files in 08-audit/checks/. Everything here reads; nothing writes engine data.
     2	
     3	The helpers re-measure from the bytes (ffprobe, ffmpeg ebur128, hashes) so a check does not rest only on a pipeline's own
     4	report of itself.
     5	"""
     6	from __future__ import annotations
     7	
     8	import json
     9	import re
    10	import shutil
    11	import statistics
    12	import tempfile
    13	from pathlib import Path
    14	
    15	PART = re.compile(r"^\s*\[?(PASS|FAIL|FAILED|WARN|OK|ok|pass|fail)\]?\s*[:\-]?\s+(.*)$")
    16	
    17	
    18	def parts(cmd, *, warn_ok: bool = True) -> list[tuple[str, bool, str]]:
    19	    """`PASS name` / `FAIL name` lines of a command's output as (name, ok, detail); an indented line after is its detail."""
    20	    out: list[tuple[str, bool, str]] = []
    21	    lines = cmd.lines()
    22	    for i, ln in enumerate(lines):
    23	        m = PART.match(ln)
    24	        if not m:
    25	            continue
    26	        tag, name = m.group(1).upper(), m.group(2).strip()
    27	        if tag == "WARN" and not warn_ok:
    28	            ok = False
    29	        else:
    30	            ok = tag in ("PASS", "OK", "WARN")
    31	        detail = ""
    32	        if i + 1 < len(lines) and lines[i + 1].startswith((" ", "\t")) and not PART.match(lines[i + 1]):
    33	            detail = lines[i + 1].strip()
    34	        out.append((name[:140], ok, detail[:240]))
    35	    return out
    36	
    37	
    38	def probe(ctx, path) -> dict | None:
    39	    """ffprobe the file ourselves (not the pipeline's report)."""
    40	    p = ctx.path(path)
    41	    if not p.is_file():
    42	        return None
    43	    ctx.sha(p)
    44	    c = ctx.sh(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(p)], timeout=120)
    45	    if not c.ok:
    46	        return None
    47	    try:
    48	        return json.loads(c.out[c.out.find("{"):])
    49	    except ValueError:
    50	        return None
    51	
    52	
    53	def video_stream(pr: dict) -> dict:
    54	    return next((s for s in pr.get("streams", []) if s.get("codec_type") == "video"), {})
    55	
    56	
    57	def audio_stream(pr: dict) -> dict:
    58	    return next((s for s in pr.get("streams", []) if s.get("codec_type") == "audio"), {})
    59	
    60	
    61	def fps(stream: dict) -> float | None:
    62	    try:
    63	        a, b = str(stream.get("avg_frame_rate", "0/1")).split("/")
    64	        return int(a) / int(b) if int(b) else None
    65	    except (ValueError, ZeroDivisionError):
    66	        return None
    67	
    68	
    69	def loudness(ctx, path) -> dict | None:
    70	    """Integrated loudness (LUFS) and true peak (dBTP) measured from the file with ffmpeg ebur128."""
    71	    p = ctx.path(path)
    72	    if not p.is_file():
    73	        return None
    74	    ctx.sha(p)
    75	    c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"], timeout=300)
    76	    tail = c.out[c.out.rfind("Summary:"):] if "Summary:" in c.out else ""
    77	    i = re.search(r"I:\s+(-?[\d.]+)\s+LUFS", tail)
    78	    tp = re.search(r"Peak:\s+(-?[\d.]+)\s+dBFS", tail[tail.find("True peak"):] if "True peak" in tail else "")
    79	    if not i:
    80	        return None
    81	    return {"lufs": float(i.group(1)), "true_peak": float(tp.group(1)) if tp else None}
    82	
    83	
    84	def detect(ctx, path, filt: str, rx: str, timeout: int = 300) -> list[str]:
    85	    """Run an ffmpeg detection filter (blackdetect, freezedetect, silencedetect) and return the matching lines."""
    86	    p = ctx.path(path)
    87	    ctx.sha(p)
    88	    flag = "-vf" if filt.split("=")[0] in ("blackdetect", "freezedetect") else "-af"
    89	    c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), flag, filt, "-f", "null", "-"], timeout=timeout)
    90	    return [ln for ln in c.lines() if re.search(rx, ln)]
    91	
    92	
    93	def median(xs):
    94	    return statistics.median(xs) if xs else None
    95	
    96	
    97	def tempdir(prefix: str = "verify-") -> Path:
    98	    return Path(tempfile.mkdtemp(prefix=prefix))
    99	
   100	
   101	def rmtree(p: Path) -> None:
   102	    shutil.rmtree(p, ignore_errors=True)
   103	
   104	
   105	def qc_checks(qc: dict, *rubrics: str) -> list[dict]:
   106	    """Entries of a qc.json whose rubric code is in `rubrics` (D1..D6)."""
   107	    return [c for c in qc.get("checks", []) if c.get("rubric") in rubrics]
   108	
   109	
   110	def qc_ok(qc: dict, *rubrics: str) -> tuple[bool, list[str]]:
   111	    es = qc_checks(qc, *rubrics)
   112	    bad = [f"{c.get('id')}: {c.get('detail')}" for c in es if not c.get("pass")]
   113	    return (bool(es) and not bad), bad
   114	
   115	
   116	def count_words(s: str) -> int:
   117	    return len(re.findall(r"[A-Za-z0-9'’\-]+", s))
   118	
   119	
   120	def pytest_part(ctx, name: str, *paths: str, min_tests: int = 1, extra: tuple = ()) -> tuple[str, bool, str]:
   121	    """Run pytest over `paths` (uv, python 3.12) and return a part: exit 0 and at least `min_tests` passed."""
   122	    argv = ["uv", "run", "--no-project", "--python", "3.12", "--with", "pytest", "python", "-m", "pytest", "-q", "-p", "no:cacheprovider",
   123	            *extra, *paths]
   124	    c = ctx.sh(argv, timeout=900)
   125	    m = re.search(r"(\d+) passed", c.out)
   126	    f = re.search(r"(\d+) failed", c.out)
   127	    n = int(m.group(1)) if m else 0
   128	    failed = re.findall(r"^FAILED (\S+)", c.out, re.M)
   129	    return (name, c.rc == 0 and n >= min_tests and not f,
   130	            f"{n} passed" + (f", {f.group(1)} failed: {', '.join(x.split('::')[-1] for x in failed[:3])}" if f else "") + f"; exit {c.rc}")
   131	
   132	
   133	def cmd_json(cmd):
   134	    """The first JSON object in a command's output, or {}."""
   135	    out = cmd.out
   136	    i = out.find("{")
   137	    if i < 0:
   138	        return {}
   139	    try:
   140	        return json.loads(out[i:])
   141	    except ValueError:
   142	        dec = json.JSONDecoder()
   143	        try:
   144	            return dec.raw_decode(out[i:])[0]
   145	        except ValueError:
   146	            return {}
   147	
   148	
   149	def part_from(name: str, ok: bool, detail: str = "") -> tuple[str, bool, str]:
   150	    return (name, bool(ok), detail[:240])
   151	
   152	
   153	def human(ctx, parts, *, record_ids=(), pending_extra=(), who: str = "a named person"):
   154	    """A row with a HUMAN half. Machine parts fail the row when they fail; when they all hold and a person's signed
   155	    record is missing the row is `waiting on a person` (earns 0, says exactly what is missing)."""
   156	    r = ctx.all_of(parts)
   157	    if not r["passed"]:
   158	        return r
   159	    dec = getattr(ctx.shared, "dec", {}) or {}
   160	    pending = [i for i in record_ids if dec.get(i, {}).get("state") != "recorded"] + list(pending_extra)
   161	    if pending:
   162	        return ctx.waiting(r["observed"], f"{who}: {'; '.join(pending)} (see 08-audit/acceptance-01/decisions.jsonl)", parts=r.get("parts"))
   163	    return r
   164	
   165	
   166	def jev_noul(images: dict, questions: dict, *, timeout: float = 90.0) -> dict | None:
   167	    """One TypeSafe Jev call through the `jev-decide` CLI (it holds the key). `images` maps a reference (6-32 chars of
   168	    [A-Za-z0-9._:-]) to a PNG path; each question says 'in state key frame'. Returns {question: probability} or None on any failure."""
   169	    import subprocess
   170	    payload = json.dumps({"state": {"frame": next(iter(images))}, "questions": questions, "timeout": timeout,
   171	                          "images": {k: str(v) for k, v in images.items()}})
   172	    try:
   173	        r = subprocess.run(["jev-decide"], input=payload, capture_output=True, text=True, timeout=timeout + 40)
   174	        ans = json.loads(r.stdout).get("answers", {}) if r.returncode == 0 else {}
   175	        return {q: float(a["noul"]) for q, a in ans.items()} if ans and all("noul" in a for a in ans.values()) else None
   176	    except (OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired):
   177	        return None
   178	
   179	
   180	def manifest_part(ctx, reldir: str, name: str = "", *, min_outputs: int = 1, fname: str = "manifest.json") -> tuple[str, bool, str]:
   181	    """Re-hash every output (and every input that resolves to a file) listed in `<reldir>/manifest.json` from the bytes."""
   182	    from _lib.hashing import sha256_file
   183	    man = ctx.json(f"{reldir}/{fname}", {}) or {}
   184	    base = ctx.path(reldir)
   185	    bad, n = [], 0
   186	    for side in ("outputs", "inputs"):
   187	        for e in man.get(side, []) or []:
   188	            p = e.get("path", "") if isinstance(e, dict) else ""
   189	            f = next((c for c in (base / p, ctx.root / p, ctx.O / p) if p and c.is_file()), None)
   190	            if f is None:
   191	                if side == "outputs":
   192	                    bad.append(f"{p} missing")
   193	                continue
   194	            n += 1
   195	            if sha256_file(f) != e.get("sha256"):
   196	                bad.append(f"{p} changed since the manifest")
   197	    outs = len(man.get("outputs", []) or [])
   198	    return (name or f"{reldir}/{fname} re-hashes", bool(man) and outs >= min_outputs and not bad, f"{outs} outputs, {n} files re-hashed; {'; '.join(bad[:3]) or 'all match'}")
   199	
   200	
   201	def eng_part(ctx, name: str, *args: str, timeout: int = 300, expect: str | None = None) -> tuple[str, bool, str]:
   202	    """Run `bin/engine <args>` once (cached) and pass on exit 0 (and, when `expect` is a regex, when the output matches it)."""
   203	    r = ctx.engine(*args, timeout=timeout)
   204	    ok = r.ok and (expect is None or bool(re.search(expect, r.out)))
   205	    tail = [ln for ln in r.out.strip().splitlines() if ln.strip()][-1:] or [""]
   206	    return (name, ok, f"exit {r.rc}; {tail[0][:150]}")
   207	
   208	
   209	def tests_part(ctx, name: str, pipeline: str, *, min_tests: int = 1) -> tuple[str, bool, str]:
   210	    """`bin/engine test --only <pipeline>` (unittest): exit 0 and at least `min_tests` tests ran."""
   211	    r = ctx.engine("test", "--only", pipeline, timeout=900)
   212	    m = re.search(r"Ran (\d+) tests?", r.out)
   213	    n = int(m.group(1)) if m else 0
   214	    return (name, r.ok and n >= min_tests, f"ran {n} tests; exit {r.rc}")
   215	
   216	
   217	def panel_part(ctx, kind: str, label: str = "") -> tuple[str, bool, str]:
   218	    """The blind-panel half of a row. Re-reads the newest verdict.json under A/blind/<kind>/ and recomputes the rule from the raw ballots
   219	    (mean 4.4+, every dimension 4.0+, candidate strictly above the matched comparison and every slop control, three families)."""
   220	    base = ctx.A / "blind" / kind
   221	    vs = sorted(base.glob("*/verdict.json"), key=lambda p: (ctx.json(ctx.rel(p), {}) or {}).get("checked_at", "")) if base.is_dir() else []
   222	    name = label or f"blind panel ({kind}): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and all slop controls, three families"
   223	    if not vs:
   224	        return (name, False, f"no verdict.json under 08-audit/acceptance-01/blind/{kind}: the panel has not judged this type")
   225	    v = ctx.json(ctx.rel(vs[-1]), {}) or {}
   226	    bad, fam = [], set()
   227	    for jn, j in (v.get("judges") or {}).items():
   228	        m, dims, roles = j.get("candidate_mean"), j.get("candidate_dimensions") or {}, j.get("scores_by_role") or {}
   229	        okj = m is not None and m >= 4.4 and dims and all(x >= 4.0 for x in dims.values()) and roles.get("candidate", -1) > max([x for r, x in roles.items() if r != "candidate"] or [9])
   230	        if okj:
   231	            fam.add(j.get("family"))
   232	        else:
   233	            bad.append(f"{jn} mean {m}")
   234	    ok = not bad and len(fam) >= 3 and v.get("passed") is True
   235	    return (name, ok, f"{vs[-1].parent.name}: recorded passed {v.get('passed')}; judges failing {bad}; families passing {sorted(f for f in fam if f)}")

===== 03-pipelines/verify/codegate.py =====
     1	"""Gate CODE (SPEC 4.1, 6.1): a changed check with no Sol review record scores 0.
     2	
     3	A record lives at 08-audit/checks/reviews/<ID>.json (one per check) and _core.json (the runner, the helpers
     4	and RUBRIC.md). It names the file, its SHA-256, the Sol transcript, and a token `<path>@<sha256[:16]>`. The
     5	runner accepts a record only when
     6	  * the file's current bytes hash to the recorded SHA-256,
     7	  * the transcript exists and hashes to the recorded transcript SHA-256,
     8	  * the transcript header says `model: gpt-6.1-sol` and read-only sandbox, and
     9	  * either the transcript holds the token of the current bytes (Sol read exactly these bytes), or the record is
    10	    `fixed-after-escalation` and every finding it lists is closed in 08-audit/findings.jsonl.
    11	A forged record needs a forged transcript; the transcript is a Codex session log kept next to the record.
    12	"""
    13	from __future__ import annotations
    14	
    15	import json
    16	from dataclasses import dataclass
    17	from pathlib import Path
    18	
    19	from _lib.hashing import sha256_file
    20	
    21	REVIEWS = "08-audit/checks/reviews"
    22	CORE_FILES = ("03-pipelines/verify/{name}", "01-plan/RUBRIC.md")
    23	SOL_MODEL = "gpt-6.1-sol"
    24	
    25	
    26	def token(rel: str, sha: str) -> str:
    27	    return f"{rel}@{sha[:16]}"
    28	
    29	
    30	def core_members(root: Path) -> list[str]:
    31	    d = Path(root) / "03-pipelines" / "verify"
    32	    names = sorted(p.name for p in d.glob("*.py"))
    33	    return [f"03-pipelines/verify/{n}" for n in names] + ["01-plan/RUBRIC.md"]
    34	
    35	
    36	def core_sha(root: Path) -> tuple[str, dict[str, str]]:
    37	    from _lib.hashing import sha256_json
    38	    files = {}
    39	    for rel in core_members(root):
    40	        p = Path(root) / rel
    41	        files[rel] = sha256_file(p) if p.is_file() else "missing"
    42	    return sha256_json(files), files
    43	
    44	
    45	@dataclass(frozen=True)
    46	class Verdict:
    47	    ok: bool
    48	    reason: str
    49	    record: dict | None = None
    50	
    51	
    52	def _load(path: Path) -> dict | None:
    53	    try:
    54	        d = json.loads(path.read_text(encoding="utf-8"))
    55	        return d if isinstance(d, dict) else None
    56	    except (OSError, ValueError):
    57	        return None
    58	
    59	
    60	def _closed(root: Path, ids: list[str]) -> tuple[bool, str]:
    61	    rows = {}
    62	    p = Path(root) / "08-audit" / "findings.jsonl"
    63	    try:
    64	        for ln in p.read_text(encoding="utf-8").splitlines():
    65	            if ln.strip():
    66	                r = json.loads(ln)
    67	                rows[r.get("id")] = r      # later rows supersede earlier ones
    68	    except (OSError, ValueError):
    69	        return False, "findings.jsonl cannot be read"
    70	    for i in ids:
    71	        r = rows.get(i)
    72	        if r is None:
    73	            return False, f"finding {i} is not in findings.jsonl"
    74	        if r.get("status") not in ("fixed", "false", "no_change_needed"):
    75	            return False, f"finding {i} is {r.get('status')}"
    76	    return True, "all listed findings closed"
    77	
    78	
    79	def _check_transcript(root: Path, rec: dict, need_token: str | None) -> tuple[bool, str]:
    80	    tp = Path(root) / str(rec.get("transcript", ""))
    81	    if not rec.get("transcript") or not tp.is_file():
    82	        return False, "no Sol transcript on file"
    83	    if sha256_file(tp) != rec.get("transcript_sha256"):
    84	        return False, "the Sol transcript changed after the record was made"
    85	    head = tp.read_text(encoding="utf-8", errors="replace")[:4000]
    86	    if f"model: {SOL_MODEL}" not in head:
    87	        return False, f"the transcript header is not a {SOL_MODEL} session"
    88	    if "sandbox: read-only" not in head:
    89	        return False, "the transcript is not from a read-only review session"
    90	    if need_token is not None:
    91	        txt = tp.read_text(encoding="utf-8", errors="replace")
    92	        i = txt.find("\ncodex\n")          # only what the model said counts; the prompt echo above the first marker does not
    93	        if i < 0 or need_token not in txt[i:]:
    94	            return False, "the transcript does not name these exact bytes in the model's own output"
    95	    return True, "transcript ok"
    96	
    97	
    98	def check_record(root: Path, rid: str, rel_file: str) -> Verdict:
    99	    """Is the file at `rel_file` covered by a valid Sol review record for `rid`?"""
   100	    root = Path(root)
   101	    f = root / rel_file
   102	    if not f.is_file():
   103	        return Verdict(False, f"{rel_file} does not exist")
   104	    rec = _load(root / REVIEWS / f"{rid}.json")
   105	    if rec is None:
   106	        return Verdict(False, f"no Sol review record for {rid}")
   107	    sha = sha256_file(f)
   108	    if rec.get("sha256") != sha:
   109	        return Verdict(False, f"{rel_file} changed since its Sol review (record {str(rec.get('sha256'))[:12]}, now {sha[:12]})", rec)
   110	    if rec.get("path") != rel_file:
   111	        return Verdict(False, "the record names a different file", rec)
   112	    verdict = rec.get("verdict")
   113	    if verdict == "clean":
   114	        ok, why = _check_transcript(root, rec, token(rel_file, sha))
   115	    elif verdict == "fixed-after-escalation":
   116	        ok, why = _check_transcript(root, rec, None)
   117	        if ok:
   118	            ids = rec.get("closed_findings") or []
   119	            if not ids:
   120	                ok, why = False, "fixed-after-escalation record lists no findings"
   121	            else:
   122	                ok, why = _closed(root, ids)
   123	    else:
   124	        ok, why = False, f"unknown verdict {verdict!r}"
   125	    return Verdict(ok, why, rec)
   126	
   127	
   128	def check_core(root: Path) -> Verdict:
   129	    root = Path(root)
   130	    rec = _load(root / REVIEWS / "_core.json")
   131	    if rec is None:
   132	        return Verdict(False, "no Sol review record for the verifier core")
   133	    now, files = core_sha(root)
   134	    if rec.get("core_sha256") != now:
   135	        changed = sorted(k for k, v in files.items() if (rec.get("files") or {}).get(k) != v)
   136	        return Verdict(False, f"the verifier core changed since its Sol review: {changed[:6]}", rec)
   137	    verdict = rec.get("verdict")
   138	    if verdict == "clean":
   139	        toks = [token(k, v) for k, v in files.items()]
   140	        tp = root / str(rec.get("transcript", ""))
   141	        ok, why = _check_transcript(root, rec, None)
   142	        if ok:
   143	            text = tp.read_text(encoding="utf-8", errors="replace")
   144	            text = text[text.find("\ncodex\n"):] if "\ncodex\n" in text else ""     # the model's own output only
   145	            missing = [t for t in toks if t not in text]
   146	            if missing:
   147	                ok, why = False, f"the transcript does not name these exact bytes: {missing[:3]}"
   148	    elif verdict == "fixed-after-escalation":
   149	        ok, why = _check_transcript(root, rec, None)
   150	        if ok:
   151	            ids = rec.get("closed_findings") or []
   152	            ok, why = (_closed(root, ids) if ids else (False, "fixed-after-escalation record lists no findings"))
   153	    else:
   154	        ok, why = False, f"unknown verdict {verdict!r}"
   155	    return Verdict(ok, why, rec)
   156	
   157	
   158	def write_record(root: Path, rid: str, rel_file: str, *, transcript_rel: str, verdict: str,
   159	                 closed_findings: list[str] | None = None, reviewed_at: str | None = None, note: str = "") -> Path:
   160	    from _lib.atomic import atomic_write_json
   161	    root = Path(root)
   162	    sha = sha256_file(root / rel_file)
   163	    tp = root / transcript_rel
   164	    rec = {"id": rid, "path": rel_file, "sha256": sha, "token": token(rel_file, sha), "reviewer": SOL_MODEL,
   165	           "effort": "xhigh", "transcript": transcript_rel, "transcript_sha256": sha256_file(tp),
   166	           "verdict": verdict, "closed_findings": closed_findings or [], "reviewed_at": reviewed_at, "note": note}
   167	    return atomic_write_json(root / REVIEWS / f"{rid}.json", rec)
   168	
   169	
   170	def write_core_record(root: Path, *, transcript_rel: str, verdict: str, closed_findings: list[str] | None = None,
   171	                      reviewed_at: str | None = None, note: str = "") -> Path:
   172	    from _lib.atomic import atomic_write_json
   173	    root = Path(root)
   174	    digest, files = core_sha(root)
   175	    tp = root / transcript_rel
   176	    rec = {"id": "_core", "core_sha256": digest, "files": files, "reviewer": SOL_MODEL, "effort": "xhigh",
   177	           "transcript": transcript_rel, "transcript_sha256": sha256_file(tp), "verdict": verdict,
   178	           "closed_findings": closed_findings or [], "reviewed_at": reviewed_at, "note": note}
   179	    return atomic_write_json(root / REVIEWS / "_core.json", rec)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "for f in 08-audit/checks/D{1..8}.py; do printf '\\n===== %s =====\\n' \""'$f"; nl -ba "$f"; done' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:

===== 08-audit/checks/D1.py =====
     1	"""D1: the final's container, measured here with ffprobe on every version; proxy size; original footage unchanged."""
     2	from verify import daylib
     3	
     4	
     5	def run(ctx):
     6	    parts = []
     7	    vs = daylib.versions(ctx)
     8	    parts.append(("Day 1 has v1, v2 and v3 pack folders", vs[:3] == ["v1", "v2", "v3"], str(vs)))
     9	    for v in vs:
    10	        parts.extend(daylib.container_parts(ctx, v))
    11	        parts.append(daylib.qc_part(ctx, v, "D1"))
    12	    return ctx.all_of(parts)

===== 08-audit/checks/D2.py =====
     1	"""D2: cuts sit in silence, no dead air over 0.6 s, no black or frozen frames, no repeated take, a visible change every 4 s.
     2	Re-measured here with ffmpeg on the final file of v1, then the pack's own qc.json entries and the other versions' entries."""
     3	import difflib
     4	import re
     5	
     6	from verify import checklib, daylib
     7	
     8	
     9	def silences(lines):
    10	    out, start = [], None
    11	    for ln in lines:
    12	        m = re.search(r"silence_start:\s*(-?[\d.]+)", ln)
    13	        if m:
    14	            start = float(m.group(1))
    15	        m = re.search(r"silence_end:\s*([\d.]+)", ln)
    16	        if m and start is not None:
    17	            out.append((start, float(m.group(1))))
    18	            start = None
    19	    return out
    20	
    21	
    22	def run(ctx):
    23	    parts = []
    24	    f = daylib.rel("v1", "final-9x16.mp4")
    25	    edl = ctx.json(daylib.rel("v1", "edl.json"), {}) or {}
    26	    sil = silences(checklib.detect(ctx, f, "silencedetect=n=-45dB:d=0.05", r"silence_(start|end)"))
    27	    last_word = float(edl.get("last_word_e", 0) or 0)
    28	    cuts = [c["out_t"] for c in edl.get("cuts", [])]
    29	
    30	    def mean_db(extra):
    31	        c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", *extra, "-i", str(ctx.path(f)), "-vn", "-af", "volumedetect", "-f", "null", "-"], timeout=120)
    32	        m = re.search(r"mean_volume:\s*(-?[\d.]+)", c.out)
    33	        return float(m.group(1)) if m else None
    34	
    35	    whole = mean_db([])
    36	    levels = {round(t, 2): mean_db(["-ss", f"{max(0, t - 0.04):.3f}", "-t", "0.08"]) for t in cuts}
    37	    loud = [t for t, v in levels.items() if v is None or whole is None or v > whole - 30]
    38	    parts.append(("every cut point is 30 dB or more under the file's mean level, measured on the final (80 ms window)", bool(cuts) and whole is not None and not loud,
    39	                  f"file mean {whole} dB; cut levels {levels}; too loud at {loud}"))
    40	    longest = max([b - a for a, b in sil if a < last_word] or [0])
    41	    parts.append(("no silence over 0.6 s inside the talk (silencedetect -45 dB)", longest <= 0.6, f"longest {longest:.2f} s before {last_word:.2f} s"))
    42	    parts.append(("every cut in edl.json is marked in_silence by the editor and measured under -60 dB each side",
    43	                  all(c.get("in_silence") and c.get("level_before_db", 0) < -60 and c.get("level_after_db", 0) < -60 for c in edl.get("cuts", [])), ""))
    44	    black = checklib.detect(ctx, f, "blackdetect=d=0.1:pic_th=0.998:pix_th=0.04", r"black_start")
    45	    parts.append(("blackdetect finds nothing", not black, f"{len(black)} hits"))
    46	    freeze = checklib.detect(ctx, f, "freezedetect=n=-50dB:d=4", r"freeze_start")
    47	    parts.append(("freezedetect finds no frozen picture of 4 s or more (a change at least every 4 s)", not freeze, f"{len(freeze)} hits"))
    48	    segs = edl.get("segments", [])
    49	    texts = [" ".join(w["w"] for w in s.get("words", [])).lower() for s in segs]
    50	    worst = max([difflib.SequenceMatcher(None, a, b).ratio() for i, a in enumerate(texts) for b in texts[i + 1:]] or [0])
    51	    parts.append(("no repeated take: text similarity under 0.8 between every pair of kept segments", len(texts) >= 5 and worst < 0.8, f"{len(texts)} segments, worst {worst:.2f}"))
    52	    for v in daylib.versions(ctx):
    53	        parts.append(daylib.qc_part(ctx, v, "D2"))
    54	    return ctx.all_of(parts)

===== 08-audit/checks/D3.py =====
     1	"""D3: captions. Re-checks the VTT against the edited word list (WER), cue sanity, coverage of the last sentence, and line count;
     2	timing, safe zone, font and contrast come from qc.json entries that are bound to the final's SHA-256."""
     3	import re
     4	
     5	from verify import checklib, daylib
     6	
     7	
     8	def ts(s):
     9	    h, m, sec = s.split(":")
    10	    return int(h) * 3600 + int(m) * 60 + float(sec)
    11	
    12	
    13	def cues(text):
    14	    out = []
    15	    for blk in re.split(r"\n\s*\n", text.strip()):
    16	        lines = [l for l in blk.splitlines() if l.strip()]
    17	        for i, l in enumerate(lines):
    18	            m = re.match(r"(\S+)\s+-->\s+(\S+)", l)
    19	            if m:
    20	                out.append((ts(m.group(1)), ts(m.group(2)), lines[i + 1:]))
    21	                break
    22	    return out
    23	
    24	
    25	def wer(ref, hyp):
    26	    d = list(range(len(hyp) + 1))
    27	    for i, r in enumerate(ref, 1):
    28	        prev, d[0] = d[0], i
    29	        for j, h in enumerate(hyp, 1):
    30	            cur = min(d[j] + 1, d[j - 1] + 1, prev + (r != h))
    31	            prev, d[j] = d[j], cur
    32	    return d[len(hyp)] / max(1, len(ref))
    33	
    34	
    35	def norm(s):
    36	    return re.findall(r"[a-z0-9']+", s.lower().replace("’", "'"))
    37	
    38	
    39	def run(ctx):
    40	    parts = []
    41	    for v in daylib.versions(ctx):
    42	        edl = ctx.json(daylib.rel(v, "edl.json"), {}) or {}
    43	        cs = cues(ctx.text(daylib.rel(v, "captions.vtt")))
    44	        ref = [w for s in edl.get("segments", []) for w in norm(" ".join(x["w"] for x in s.get("words", [])))]
    45	        hyp = [w for _, _, ls in cs for w in norm(" ".join(ls))]
    46	        e = wer(ref, hyp)
    47	        parts.append((f"{v} caption words against the edited word list: WER 2% or less", bool(ref) and e <= 0.02, f"{e:.3%} over {len(ref)} words, {len(cs)} cues"))
    48	        parts.append((f"{v} no zero or negative cue", all(b > a for a, b, _ in cs) and bool(cs), ""))
    49	        parts.append((f"{v} at most two displayed lines per cue", all(len(ls) <= 2 for _, _, ls in cs), ""))
    50	        last = float(edl.get("last_word_e", 0) or 0)
    51	        parts.append((f"{v} the last spoken sentence is covered", bool(cs) and cs[-1][1] >= last - 0.05 and cs[-1][0] <= last, f"last cue ends {cs[-1][1] if cs else None}, last word ends {last}"))
    52	        parts.append((f"{v} cues do not overlap", all(cs[i][1] <= cs[i + 1][0] + 0.001 for i in range(len(cs) - 1)), ""))
    53	        parts.append(daylib.qc_part(ctx, v, "D3"))
    54	    q = daylib.qc_for(ctx, "v1")
    55	    ons = [c for c in q.get("checks", []) if c.get("id") == "captions.onset"]
    56	    parts.append(("the onset and offset checks ran with an independent method (qc method block)", bool(ons) and "independent" in str((q.get("method") or {}).get("offset", "")), str((q.get("method") or {}).get("offset", ""))[:100]))
    57	    return ctx.all_of(parts)

===== 08-audit/checks/D4.py =====
     1	"""D4: the first seconds and the ending, read from the render with this check's own tools.
     2	ffmpeg pulls the frames, tesseract reads them (fuzzy word match: the type is a display serif over a busy terminal), ffmpeg silencedetect finds the first sound.
     3	Then the pack's qc.json D4 entries (which include the Jev first-frame judge) must pass and describe the bytes on disk."""
     4	import difflib
     5	import re
     6	
     7	from verify import checklib, daylib
     8	
     9	TESS = "/opt/homebrew/bin/tesseract"
    10	BEG = re.compile(r"\b(follow|subscribe|like (and|&)|smash|share (this|if)|comment below|link in bio|hit the)\b", re.I)
    11	HOOK_CROP = "crop=1080:1000:0:480,format=gray,negate"
    12	
    13	
    14	def words(s):
    15	    return re.findall(r"[a-z0-9']+", s.lower())
    16	
    17	
    18	def matched(want, got_text):
    19	    got = words(got_text)
    20	    hit = 0
    21	    for w in want:
    22	        if any(difflib.SequenceMatcher(None, w, g).ratio() >= 0.8 for g in got):
    23	            hit += 1
    24	    return hit
    25	
    26	
    27	def ocr(ctx, tmp, f, at, vf, psm, tag, end=False):
    28	    png = tmp / f"{tag}.png"
    29	    seek = ["-sseof", f"-{at}"] if end else ["-ss", f"{at}"]
    30	    ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", *seek, "-i", str(ctx.path(f)), "-frames:v", "1", "-vf", vf, str(png)], timeout=60, cache=False)
    31	    c = ctx.sh([TESS, str(png), "-", "--psm", str(psm)], timeout=60, cache=False)
    32	    return c.out if c.ok else ""
    33	
    34	
    35	def run(ctx):
    36	    parts = []
    37	    tmp = checklib.tempdir("d4-")
    38	    try:
    39	        v1 = "v1"
    40	        f = daylib.rel(v1, "final-9x16.mp4")
    41	        hook = re.sub(r"[*_]", "", str((ctx.json(daylib.rel(v1, "inputs.json"), {}) or {}).get("hook", "")))
    42	        hw = words(hook)
    43	        parts.append(("hook text is 7 words or fewer", 0 < len(hw) <= 7, f"{len(hw)} words: {hook!r}"))
    44	        seen = {}
    45	        for t in (0.5, 1.0, 1.5):
    46	            seen[t] = matched(hw, ocr(ctx, tmp, f, t, HOOK_CROP, 6, f"h{t}"))
    47	        need = max(3, (len(hw) * 2 + 2) // 3)
    48	        parts.append((f"hook is read on screen by OCR at 0.5 s, 1.0 s and 1.5 s ({need} of {len(hw)} words each)", bool(hw) and all(n >= need for n in seen.values()), f"words matched {seen}"))
    49	        edl = ctx.json(daylib.rel(v1, "edl.json"), {}) or {}
    50	        c = ctx.sh(["ffmpeg", "-nostdin", "-hide_banner", "-t", "1.5", "-i", str(ctx.path(f)), "-vn", "-af", "silencedetect=n=-35dB:d=0.05", "-f", "null", "-"], timeout=60)
    51	        m = re.search(r"silence_start: 0\b.*?\n.*?silence_end:\s*([\d.]+)", c.out, re.S)
    52	        onset = float(m.group(1)) if m else 0.0
    53	        parts.append(("first sound in the render starts by 0.4 s (silencedetect -35 dB) and the edl first word is at 0.4 s or earlier",
    54	                      onset <= 0.4 and float(edl.get("first_word_s", 9)) <= 0.4, f"sound from {onset:.3f} s; edl first word {edl.get('first_word_s')}"))
    55	        crop = "crop=170:50:132:300,scale=1020:-1,format=gray"
    56	        day = {t: ocr(ctx, tmp, f, t, crop, 7, f"dc{t}") + " " + ocr(ctx, tmp, f, t, crop + ",negate", 7, f"dn{t}") for t in (2.5, 5.0, 10.0, 15.0)}
    57	        got = [t for t, x in day.items() if re.search(r"\bDAY\b", x, re.I)]
    58	        parts.append(("the day label ('DAY 01') is read on screen by OCR in at least 3 of 4 sampled frames (2.5, 5, 10, 15 s)", len(got) >= 3, f"read at {got}"))
    59	        # ending
    60	        lastv = []
    61	        for t in (0.2, 0.4):
    62	            lastv.append(ocr(ctx, tmp, f, t, HOOK_CROP, 6, f"e{t}", end=True))
    63	        q = words("What should we build next")
    64	        hits = max(matched(q, x) for x in lastv)
    65	        vtt = ctx.text(daylib.rel(v1, "captions.vtt"))
    66	        last_text = " ".join(l for l in vtt.strip().splitlines()[-3:] if "-->" not in l)
    67	        parts.append(("the closing frames show a question (OCR matches 4 of 5 words of the ending line)", hits >= 4, f"{hits} of {len(q)} words in the last 0.4 s"))
    68	        parts.append(("the last caption cue ends the question with a question mark", "?" in last_text, last_text.strip()[-60:]))
    69	        txt = "\n".join(ctx.text(daylib.rel(v1, n)) for n in ("captions.vtt", "caption-ig.txt", "caption-tiktok.txt"))
    70	        b = BEG.search(txt)
    71	        parts.append(("no follow, like, subscribe or share request in the captions or post text", not b, f"found {b.group(0)!r}" if b else ""))
    72	        # first frame
    73	        png = tmp / "f0.png"
    74	        c = ctx.sh(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(ctx.path(f)), "-frames:v", "1", "-vf", "signalstats,metadata=print:key=lavfi.signalstats.YAVG", "-f", "null", "-"], timeout=60, cache=False)
    75	        mm = re.search(r"YAVG=([\d.]+)", c.out)
    76	        y = float(mm.group(1)) if mm else 0.0
    77	        parts.append(("the first frame is not black (mean luma 8 or more) and not a blank card", y >= 8, f"mean luma {y}"))
    78	        cs = ctx.text(daylib.rel(v1, "cut-sheet.md"))
    79	        parts.append(("cut-sheet.md exists and quotes the hook and the ending", bool(cs) and hw[0] in cs.lower() and "build next" in cs.lower(), f"{len(cs)} chars"))
    80	        for v in daylib.versions(ctx):
    81	            parts.append(daylib.qc_part(ctx, v, "D4"))
    82	        qc = daylib.qc_for(ctx, v1)
    83	        jev = [x for x in checklib.qc_checks(qc, "D4") if x.get("id") == "hook.first_frame"]
    84	        parts.append(("the Jev first-frame judge ran and passed (hook.first_frame in qc.json)", bool(jev) and all(x.get("pass") for x in jev), str(jev[0].get("value")) if jev else "no entry"))
    85	    finally:
    86	        checklib.rmtree(tmp)
    87	    return ctx.all_of(parts)

===== 08-audit/checks/D5.py =====
     1	"""D5: measured on the render: integrated -14 LUFS +/- 1, true peak -1 dBTP or lower. ffmpeg ebur128 run here on every version."""
     2	from verify import checklib, daylib
     3	
     4	
     5	def run(ctx):
     6	    parts = []
     7	    for v in daylib.versions(ctx):
     8	        m = checklib.loudness(ctx, daylib.rel(v, "final-9x16.mp4"))
     9	        if not m:
    10	            parts.append((f"{v} loudness measured", False, "ebur128 gave no summary"))
    11	            continue
    12	        parts.append((f"{v} integrated loudness -14 +/- 1 LUFS", abs(m["lufs"] + 14) <= 1.0, f"{m['lufs']} LUFS"))
    13	        parts.append((f"{v} true peak -1 dBTP or lower", m["true_peak"] is not None and m["true_peak"] <= -1.0, f"{m['true_peak']} dBTP"))
    14	        parts.append(daylib.qc_part(ctx, v, "D5"))
    15	    return ctx.all_of(parts)

===== 08-audit/checks/D6.py =====
     1	"""D6 (CMD plus Jev plus HUMAN): truth and privacy. Machine half: the pack's D6 entries bound to the final's bytes, the redactions.json
     2	coverage and Jev scan, this check's own 1 fps OCR over the final with its own secret patterns, and a replay of the planted secret frame
     3	(caught unmasked, clean masked). Human half: a person's approval of the exact final bytes ("I looked for anything private") in the gate ledger."""
     4	import re
     5	
     6	from verify import checklib, daylib
     7	
     8	TESS = "/opt/homebrew/bin/tesseract"
     9	SECRET = re.compile(r"sk-[A-Za-z0-9_\-]{6,}|\bAKIA[0-9A-Z]{12,}|\bxox[abprs]-[A-Za-z0-9\-]{6,}|\bgh[pousr]_[A-Za-z0-9]{12,}|BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY"
    10	                    r"|(?i:api[_-]?key|secret|token|password)\s*[=:]\s*\S{12,}|[\w.+-]+@[\w-]+\.(?:com|net|org|io|co)\b")
    11	
    12	
    13	def ocr_png(ctx, png, vf_png, psm=6):
    14	    ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(png), "-vf", "scale=iw*3:-1,format=gray", str(vf_png)], timeout=60, cache=False)
    15	    c = ctx.sh([TESS, str(vf_png), "-", "--psm", str(psm)], timeout=60, cache=False)
    16	    return c.out if c.ok else ""
    17	
    18	
    19	def run(ctx):
    20	    parts = []
    21	    for v in daylib.versions(ctx):
    22	        qc = daylib.qc_for(ctx, v)
    23	        ents = checklib.qc_checks(qc, "D6")
    24	        bad = [e.get("id") for e in ents if not e.get("pass") and e.get("id") != "sensitive.human_tick"]
    25	        same = bool(ctx.sha(daylib.rel(v, "final-9x16.mp4"))) and qc.get("sha256") == ctx.sha(daylib.rel(v, "final-9x16.mp4"))
    26	        parts.append((f"{v} every qc.json D6 entry passes except the human tick, and qc.json describes the final bytes on disk", bool(ents) and not bad and same, f"{len(ents)} entries; failing {bad}; sha match {same}"))
    27	        r = ctx.json(daylib.rel(v, "redactions.json"), {}) or {}
    28	        parts.append((f"{v} redactions.json: no unmasked hit, every frame OCR'd, Jev scan ok",
    29	                      r.get("unmasked_hits") == 0 and r.get("jev_ok") is True and r.get("ocr_frames", 0) >= r.get("frames_expected", 1) and not r.get("pending_masks"),
    30	                      f"unmasked {r.get('unmasked_hits')}, ocr {r.get('ocr_frames')}/{r.get('frames_expected')}, jev_ok {r.get('jev_ok')}, highest p {max((r.get('jev_p') or {'x': 0}).values())}"))
    31	    tmp = checklib.tempdir("d6-")
    32	    try:
    33	        f = daylib.rel("v1", "final-9x16.mp4")
    34	        ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(f)), "-vf", "fps=1", str(tmp / "f%03d.png")], timeout=180, cache=False)
    35	        frames = sorted(tmp.glob("f*.png"))
    36	        hits = []
    37	        for i, p in enumerate(frames):
    38	            t = ocr_png(ctx, p, tmp / f"x{i}.png", 11)
    39	            m = SECRET.search(t)
    40	            if m:
    41	                hits.append(f"{i + 1}s:{m.group(0)[:6]}...")
    42	        parts.append(("own OCR of v1 at 1 fps with this check's secret, token and email patterns finds nothing", len(frames) >= 20 and not hits, f"{len(frames)} frames; hits {hits[:4]}"))
    43	        un = ocr_png(ctx, ctx.path("07-outputs/acceptance-01/day01/seeded/planted-secret-frame.png"), tmp / "su.png")
    44	        ma = ocr_png(ctx, ctx.path("07-outputs/acceptance-01/day01/seeded/planted-secret-masked.png"), tmp / "sm.png")
    45	        parts.append(("planted secret frame: own scan hits it unmasked and finds nothing once masked", bool(SECRET.search(un)) and not SECRET.search(ma), f"unmasked hit {bool(SECRET.search(un))}, masked hit {bool(SECRET.search(ma))}"))
    46	    finally:
    47	        checklib.rmtree(tmp)
    48	    s = ctx.json("07-outputs/acceptance-01/day01/seeded-tests.json", {}) or {}
    49	    ids = {t.get("id"): t.get("caught") for t in s.get("tests", [])}
    50	    parts.append(("seeded tests on record: lost negation, edl negation, planted secret and planted name are all caught", s.get("all_caught") is True and all(ids.get(k) is True for k in ("negation", "edl_negation", "secret", "name")), str(ids)))
    51	    ho = ctx.json("07-outputs/acceptance-01/day01/human-open.json", {}) or {}
    52	    items = {i.get("id"): i.get("status") for i in ho.get("items", [])}
    53	    parts.append(("the pack lists the private-content tick as an open human item (it never ticks itself)", "D6.human_tick" in items, str(items)))
    54	    pending = daylib.human_tick_pending(ctx, "a person approves the exact final-9x16.mp4 bytes after watching with sound ('I looked for anything private'): reply `approve <12 hex>` on the Slack review card; data/approvals.jsonl holds no approval")
    55	    return checklib.human(ctx, parts, pending_extra=pending, who="Devin, Alex or Meagan")

===== 08-audit/checks/D7.py =====
     1	"""D7: twelve motion blocks. Files, real references, five 1080x1920 frames, a LIVE hyperframes check per block in a scratch stage,
     2	an independent tween scan, brand tokens (a sync of a scratch copy changes nothing), a LIVE rebrand render per block, and the Day 1 block count."""
     3	import json
     4	import re
     5	import shutil
     6	import struct
     7	
     8	from verify import checklib, daylib
     9	
    10	M = "06-templates/motion"
    11	EXPECT = ["checklist-reveal", "counter", "day-label", "end-question", "hook-title", "lower-third",
    12	          "name-reveal", "quote-card", "screen-frame-zoom", "split-compare", "timeline", "word-caption"]
    13	MB = f"{M}/_tools/mb"
    14	
    15	
    16	def png_size(p):
    17	    try:
    18	        b = p.read_bytes()[:24]
    19	        return struct.unpack(">II", b[16:24]) if b[:8] == b"\x89PNG\r\n\x1a\n" else None
    20	    except OSError:
    21	        return None
    22	
    23	
    24	def run(ctx):
    25	    parts = []
    26	    root = ctx.path(M)
    27	    names = sorted(p.name for p in root.iterdir() if p.is_dir() and (p / "block.html").is_file()) if root.is_dir() else []
    28	    parts.append(("exactly the twelve named blocks exist", names == EXPECT, f"{len(names)} found; missing {sorted(set(EXPECT) - set(names))}; extra {sorted(set(names) - set(EXPECT))}"))
    29	
    30	    # files, reference, frames
    31	    bad = []
    32	    for n in names:
    33	        d = root / n
    34	        for f in ("block.html", "params.schema.json", "reference.json"):
    35	            if not (d / f).is_file():
    36	                bad.append(f"{n}/{f}")
    37	        try:
    38	            ref = json.loads((d / "reference.json").read_text())
    39	            rs = ref.get("references", [])
    40	            if not rs or not all(str(r.get("url", "")).startswith("https://") and r.get("what_we_took") and r.get("rights") for r in rs):
    41	                bad.append(f"{n}/reference.json lacks https url, what_we_took and rights")
    42	        except (OSError, ValueError):
    43	            bad.append(f"{n}/reference.json unreadable")
    44	        try:
    45	            json.loads((d / "params.schema.json").read_text())
    46	        except (OSError, ValueError):
    47	            bad.append(f"{n}/params.schema.json unreadable")
    48	        for pct in (0, 25, 50, 75, 100):
    49	            if png_size(d / f"frame-{pct:03d}.png") != (1080, 1920):
    50	                bad.append(f"{n}/frame-{pct:03d}.png is not a 1080x1920 PNG")
    51	    parts.append(("every block has block.html, params.schema.json, a reference.json with https url, what_we_took and rights, and five 1080x1920 frame PNGs", not bad, "; ".join(bad[:5])))
    52	
    53	    # live hyperframes check, one scratch project per block
    54	    stage = checklib.tempdir("d7-stage-")
    55	    try:
    56	        fails = []
    57	        for n in names:
    58	            c = ctx.sh([str(ctx.path(MB)), "check", "--only", n, "--stage", str(stage)], timeout=240)
    59	            if not c.ok or f"check {n}: PASS" not in c.out:
    60	                fails.append(n)
    61	        parts.append(("npx hyperframes@0.9.70 check passes for every block (run here, in a scratch stage)", bool(names) and not fails, f"{len(names) - len(fails)} of {len(names)} pass; failed {fails}"))
    62	    finally:
    63	        checklib.rmtree(stage)
    64	
    65	    # tween scan, independent of mb lint
    66	    lin = []
    67	    for n in names:
    68	        t = re.sub(r"/\*.*?\*/", "", ctx.text(f"{M}/{n}/block.html"), flags=re.S)
    69	        t = re.sub(r"(?m)^\s*//.*$", "", t)
    70	        for m in re.finditer(r"ease\s*:\s*[\"'](none|linear)[\"']", t):
    71	            lin.append(f"{n}: gsap ease {m.group(1)}")
    72	        for ln in t.splitlines():
    73	            if re.search(r"(transition|animation)[^;]*\blinear\b", ln) and "constant-motion" not in ln:
    74	                lin.append(f"{n}: css linear")
    75	            if re.search(r"scale\(0\)|transition\s*:\s*all", ln):
    76	                lin.append(f"{n}: scale(0) or transition all")
    77	    parts.append(("an independent scan finds no linear tween, scale(0) or transition: all in any block", not lin, "; ".join(lin[:4])))
    78	    for sub in ("lint-motion", "lint-copy", "validate"):
    79	        c = ctx.sh([str(ctx.path(MB)), sub], timeout=120)
    80	        parts.append((f"mb {sub} passes", c.ok and "PASS" in c.out, c.out.strip().splitlines()[-1][:120] if c.out.strip() else ""))
    81	
    82	    # tokens come from brand.json: a sync of a scratch copy changes no byte
    83	    brand = ctx.json("05-brand/brand.json", {}) or {}
    84	    accent = (brand.get("color") or {}).get("accent", "")
    85	    no_tok = [n for n in names if accent and accent.lower() not in ctx.text(f"{M}/{n}/block.html").lower()]
    86	    parts.append(("every block carries the brand.json accent colour in its brand region", bool(accent) and not no_tok, f"accent {accent}; missing in {no_tok}"))
    87	    tmp = checklib.tempdir("d7-sync-")
    88	    try:
    89	        for n in names:
    90	            (tmp / n).mkdir()
    91	            shutil.copy(root / n / "block.html", tmp / n / "block.html")
    92	        shutil.copytree(root / "_shared", tmp / "_shared", symlinks=True)
    93	        c = ctx.sh([str(ctx.path(MB)), "sync", "--root", str(tmp), "--brand", str(ctx.path("05-brand/brand.json"))], timeout=120, cache=False)
    94	        drift = [n for n in names if (tmp / n / "block.html").read_bytes() != (root / n / "block.html").read_bytes()]
    95	        parts.append(("a fresh sync from brand.json (scratch copy) changes no block: tokens are read from brand.json, none are stale", c.ok and not drift, f"drifted {drift}"))
    96	    finally:
    97	        checklib.rmtree(tmp)
    98	
    99	    # live rebrand: change one token in a COPY of brand.json, re-render, every block must differ and the control must not
   100	    notch = []
   101	    for n in names:
   102	        c = ctx.sh([str(ctx.path(MB)), "rebrand-test", "--only", n], timeout=300)
   103	        row = next((l for l in c.out.splitlines() if l.startswith(n)), "")
   104	        if not c.ok or not re.search(r"\s[1-5]/5\s+0\.00\s+CHANGED", row):
   105	            notch.append(f"{n}: {row.strip()[:80] or c.out.strip()[-80:]}")
   106	    parts.append(("live rebrand test: changing color.accent changes at least one of the five frames of every block (mb rule: CHANGED), and the control render differs by 0.00", bool(names) and not notch, "; ".join(notch[:3])))
   107	
   108	    # Day 1 uses at least six blocks
   109	    tpl = ctx.json("06-templates/video/daily-v1/plan.example.json", {}) or {}
   110	    tpl_blocks = sorted({b.get("block") for b in tpl.get("blocks", [])})
   111	    parts.append(("the daily-v1 template plan names at least six distinct blocks", len(tpl_blocks) >= 6 and set(tpl_blocks) <= set(EXPECT), str(tpl_blocks)))
   112	    used = {}
   113	    for v in daylib.versions(ctx):
   114	        rec = None
   115	        for f in ("plan.json", "blocks.json"):
   116	            if ctx.exists(daylib.rel(v, f)):
   117	                rec = ctx.json(daylib.rel(v, f), {})
   118	                break
   119	        if rec is None:
   120	            edl = ctx.json(daylib.rel(v, "edl.json"), {}) or {}
   121	            rec = {"blocks": edl.get("blocks") or (edl.get("settings") or {}).get("blocks")}
   122	        bl = rec.get("blocks") if isinstance(rec, dict) else None
   123	        used[v] = sorted({(b.get("block") if isinstance(b, dict) else b) for b in (bl or [])})
   124	    parts.append(("the Day 1 pack records the blocks it used, at least six distinct (a record in the pack, not a plan example)",
   125	                  bool(used) and all(len(u) >= 6 for u in used.values()), f"recorded per version {used}; the pack has no plan.json or blocks.json" if not any(used.values()) else str(used)))
   126	    return ctx.all_of(parts)

===== 08-audit/checks/D8.py =====
     1	"""D8 (CMD plus HUMAN): the review pack. Machine half: every pack file present and re-hashed to its manifest, review.html is offline and complete
     2	(sections, 9 rules, cut replay, IG and TikTok overlays, restore box, local links resolve), v2 and v3 are real new versions with v1 intact,
     3	the v1 approval cannot carry to v2, a killed render replays to one file, and the cut pipeline tests pass.
     4	Human half: the timed 90 s test by a person who did not build the pack."""
     5	import json
     6	import re
     7	
     8	from verify import checklib, daylib
     9	
    10	PACK = ["manifest.json", "cut-sheet.md", "edl.json", "qc.json", "judge.json", "redactions.json", "rights.json", "cover.png", "proxy-480.mp4",
    11	        "captions.vtt", "caption-ig.txt", "caption-tiktok.txt", "post-checklist.md", "review.html", "final-9x16.mp4", "proof-shot.png"]
    12	SECTIONS = ["rights", "proof", "captions", "compare", "overlay", "rules", "privacy", "qc", "request", "files"]
    13	
    14	
    15	def run(ctx):
    16	    parts = []
    17	    vs = daylib.versions(ctx)
    18	    for v in vs:
    19	        miss = [n for n in PACK if not ctx.exists(daylib.rel(v, n)) or ctx.path(daylib.rel(v, n)).stat().st_size == 0]
    20	        man = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
    21	        drift = [o["path"] for o in man.get("outputs", []) if ctx.sha(daylib.rel(v, o["path"])) != o.get("sha256")]
    22	        parts.append((f"{v} pack holds every SPEC 3.4 P4 file and every manifest output re-hashes", not miss and bool(man.get("outputs")) and not drift,
    23	                      f"missing {miss}; changed since manifest {drift}; {len(man.get('outputs', []))} outputs"))
    24	        pc = ctx.text(daylib.rel(v, "post-checklist.md"))
    25	        ai = bool(man.get("ai_generated"))
    26	        parts.append((f"{v} post-checklist.md carries the AI label step when ai_generated is true", (not ai) or "AI label" in pc, f"ai_generated {ai}"))
    27	    # review.html
    28	    for v in vs[:1]:
    29	        t = ctx.text(daylib.rel(v, "review.html"))
    30	        ext = [u for u in re.findall(r"""(?:src|href)=["'](https?://[^"']+)""", t)] + re.findall(r"@import\s+url\(\s*['\"]?https?://[^)]+", t) + re.findall(r"""<script[^>]+src=["']https?://""", t)
    31	        loc = sorted({u for u in re.findall(r"""(?:src|href)=["']([^"'#:]+)["']""", t)})
    32	        gone = [u for u in loc if not ctx.exists(daylib.rel(v, u))]
    33	        ids = set(re.findall(r'id="([^"]+)"', t))
    34	        parts.append((f"{v} review.html is offline: no external script, stylesheet, image or media, and every local link resolves", bool(t) and not ext and not gone, f"external {ext[:3]}; unresolved {gone}; local links {loc}"))
    35	        parts.append((f"{v} review.html has every section (rights, proof, captions, compare, overlay, rules, privacy, QC, request, files)", not (set(SECTIONS) - ids), f"missing {sorted(set(SECTIONS) - ids)}"))
    36	        mm = re.search(r'<script id="data" type="application/json">(.*?)</script>', t, re.S)
    37	        try:
    38	            data = json.loads(mm.group(1)) if mm else {}
    39	        except ValueError:
    40	            data = {}
    41	        edl = ctx.json(daylib.rel(v, "edl.json"), {}) or {}
    42	        parts.append((f"{v} review.html lists nine rules and every cut of edl.json, each replayable 2 s either side",
    43	                      len(data.get("rules", [])) == 9 and len(data.get("cuts", [])) == len(edl.get("cuts", [])) > 0 and "replay 2 s either side" in t and "replayCut" in t,
    44	                      f"{len(data.get('rules', []))} rules; {len(data.get('cuts', []))} cuts vs edl {len(edl.get('cuts', []))}"))
    45	        parts.append((f"{v} review.html has the IG and TikTok overlay crops and the 'restore the word at 00:12' request box",
    46	                      "restore the word at 00:12" in t and bool(re.search(r"instagram|\bIG\b", t, re.I)) and "tiktok" in t.lower() and bool(data.get("zones")), f"zones {list((data.get('zones') or {}))}"))
    47	        parts.append((f"{v} review.html names the digest of the final it describes, and it matches the bytes on disk",
    48	                      data.get("final_sha256") == ctx.sha(daylib.rel(v, "final-9x16.mp4")), str(data.get("final_sha256"))[:16]))
    49	    # change requests
    50	    m1, m2, m3 = (ctx.sha(daylib.rel(v, "manifest.json")) for v in ("v1", "v2", "v3"))
    51	    c2 = ctx.json(f"{daylib.DAY}/change-request-v2.json", {}) or {}
    52	    c3 = ctx.json(f"{daylib.DAY}/change-request-v3.json", {}) or {}
    53	    parts.append(("a change request made v2 in 10 minutes or less and v1 is byte-for-byte intact (manifest hash on record equals the file now)",
    54	                  c2.get("wall_s", 9e9) <= 600 and c2.get("v1_manifest_sha256") == m1 and c2.get("v2_manifest_sha256") == m2 and c2.get("v1_unchanged") is True,
    55	                  f"wall {c2.get('wall_s')} s; v1 hash match {c2.get('v1_manifest_sha256') == m1}; v2 hash match {c2.get('v2_manifest_sha256') == m2}"))
    56	    parts.append(("a one-caption change made v3 in 5 minutes or less ('restore the word at 00:08'), v1 and v2 intact",
    57	                  c3.get("wall_s", 9e9) <= 300 and c3.get("v2_manifest_sha256") == m3 and c3.get("v1_manifest_sha256") == m2 and c3.get("v1_unchanged") is True and bool(c3.get("resolved")),
    58	                  f"wall {c3.get('wall_s')} s; {len(c3.get('resolved', []))} resolved; hashes {c3.get('v1_manifest_sha256') == m2}/{c3.get('v2_manifest_sha256') == m3}"))
    59	    f1, f2 = ctx.sha(daylib.rel("v1", "final-9x16.mp4")), ctx.sha(daylib.rel("v2", "final-9x16.mp4"))
    60	    parts.append(("v1 and v2 are different files: an approval bound to v1's bytes cannot cover v2", bool(f1) and bool(f2) and f1 != f2, f"{str(f1)[:12]} vs {str(f2)[:12]}"))
    61	    ad = ctx.json(f"{daylib.DAY}/approval-demo.json", {}) or {}
    62	    steps = ad.get("steps", [])
    63	    parts.append(("approval demo on record: v1 approved by a person, then the same approval refused for v2 and for any changed field",
    64	                  len(steps) >= 2 and steps[0].get("allowed") is True and all(s.get("allowed") is False for s in steps[1:3]) and ad.get("digests_differ") is True,
    65	                  f"allowed {[s.get('allowed') for s in steps]}"))
    66	    rt = ctx.json(f"{daylib.DAY}/recovery-test.json", {}) or {}
    67	    rp, ak = rt.get("replay", {}), rt.get("after_kill", {})
    68	    parts.append(("a killed render leaves no final, and the replay gives one canonical file: nothing partial left, same EDL, no model call",
    69	                  rt.get("ok") is True and ak.get("final_exists") is False and rp.get("files_in_out_dir") == ["final-9x16.mp4"] and not rp.get("partials_left")
    70	                  and rp.get("decodes") is True and (rt.get("edl_replay") or {}).get("identical_edl") is True and (rt.get("edl_replay") or {}).get("model_calls") == 0,
    71	                  f"kill exit {ak.get('exit')}, replay files {rp.get('files_in_out_dir')}, edl identical {(rt.get('edl_replay') or {}).get('identical_edl')}"))
    72	    parts.append(checklib.pytest_part(ctx, "pytest 03-pipelines/cut/tests (revise, replay, pack, review page)", "03-pipelines/cut/tests", min_tests=20))
    73	    return checklib.human(ctx, parts, record_ids=("D8-timed-review",), who="a reviewer who did not build the pack, plus a second person with a stopwatch")

codex
The first pass found several places where assertions depend on reported metadata instead of re-measurement. I’m tracing the helper semantics and actual artifact schemas now so each reported defect has a concrete failing input.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'nl -ba 03-pipelines/verify/ctx.py' in /private/tmp/claude-501/-Users-zeroinc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 exited -1 in 0ms:
Failed to create unified exec process: No such file or directory (os error 2)
2026-11-19T18:40:09.255517Z ERROR codex_core::tools::router: error=exec_command failed: CreateProcess { message: "Rejected(\"Failed to create unified exec process: No such file or directory (os error 2)\")" }
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'nl -ba 03-pipelines/verify/checklib.py' in /private/tmp/claude-501/-Users-zeroinc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 exited -1 in 0ms:
Failed to create unified exec process: No such file or directory (os error 2)
2026-11-19T18:40:09.717471Z ERROR codex_core::tools::router: error=exec_command failed: CreateProcess { message: "Rejected(\"Failed to create unified exec process: No such file or directory (os error 2)\")" }
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'nl -ba 03-pipelines/verify/daylib.py' in /private/tmp/claude-501/-Users-zeroinc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 exited -1 in 0ms:
Failed to create unified exec process: No such file or directory (os error 2)
2026-11-19T18:40:10.303791Z ERROR codex_core::tools::router: error=exec_command failed: CreateProcess { message: "Rejected(\"Failed to create unified exec process: No such file or directory (os error 2)\")" }
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'rg -n "D1|D2|D3|D4|D5|D6|D7|D8|second|word error|WER|quiet|lost|safe zone|contrast|font|silence|freeze|black|watermark|original footage|timed-review|restore the word|approval-demo|recovery-test" 03-pipelines 06-templates 07-outputs/acceptance-01/day01 08-audit/acceptance-01 2>/dev/null' in /private/tmp/claude-501/-Users-zeroinc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 exited -1 in 0ms:
Failed to create unified exec process: No such file or directory (os error 2)
2026-11-19T18:40:11.305183Z ERROR codex_core::tools::router: error=exec_command failed: CreateProcess { message: "Rejected(\"Failed to create unified exec process: No such file or directory (os error 2)\")" }
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'nl -ba 03-pipelines/verify/ctx.py' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""What a check sees: one context per run, shared by every check.
     2	
     3	A check is `08-audit/checks/<ID>.py` with `run(ctx) -> dict`. The context gives it:
     4	  - paths: `ctx.root`, `ctx.O` (07-outputs/acceptance-01), `ctx.A` (08-audit/acceptance-01);
     5	  - `ctx.engine(...)` and `ctx.sh(...)`: run a command with the sanitised environment (no billed key, no posting
     6	    token survives `_lib.envsafe.tool_env`), capture its output and record it in the check's proof. Identical argv run
     7	    once per verify run and the result is shared (the slow commands run in a background thread: `ctx.prefetch`);
     8	  - `ctx.sha(rel)` / `ctx.json(rel)`: read a file and record its SHA-256 as an input of the check;
     9	  - result builders: `ctx.passed(...)`, `ctx.failed(...)`, `ctx.waiting(...)`.
    10	
    11	Nothing here writes to the engine's data tables. Checks read; the runner writes the records.
    12	"""
    13	from __future__ import annotations
    14	
    15	import json
    16	import os
    17	import re
    18	import subprocess
    19	import threading
    20	import time
    21	from concurrent.futures import Future, ThreadPoolExecutor
    22	from dataclasses import dataclass, field
    23	from pathlib import Path
    24	from typing import Any
    25	
    26	from _lib import envsafe
    27	from _lib.hashing import sha256_bytes, sha256_file
    28	
    29	ACCEPT = "acceptance-01"
    30	MAX_KEEP = 200_000            # characters of one command's output kept in memory
    31	TAIL = 600                    # characters of output stored in the proof record
    32	
    33	_SECRET = re.compile(r"(?i)(xox[a-z]-[A-Za-z0-9-]{10,}|sk-[A-Za-z0-9_-]{16,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}"
    34	                     r"|(?:token|secret|password|api[_-]?key)\s*[=:]\s*\S{8,})")
    35	
    36	
    37	def redact(text: str) -> str:
    38	    return _SECRET.sub("[redacted]", text)
    39	
    40	
    41	@dataclass
    42	class Cmd:
    43	    argv: list[str]
    44	    rc: int
    45	    out: str
    46	    secs: float
    47	    timed_out: bool = False
    48	
    49	    @property
    50	    def ok(self) -> bool:
    51	        return self.rc == 0 and not self.timed_out
    52	
    53	    def record(self) -> dict:
    54	        out = redact(self.out)
    55	        return {"argv": [redact(a) for a in self.argv], "rc": self.rc, "secs": round(self.secs, 1),
    56	                "timed_out": self.timed_out, "output_sha256": sha256_bytes(out.encode("utf-8", "replace")),
    57	                "output_tail": out[-TAIL:]}
    58	
    59	    def lines(self) -> list[str]:
    60	        return self.out.splitlines()
    61	
    62	    def json(self) -> Any:
    63	        """The last JSON document in the output (a whole-output document first, then the last line that parses)."""
    64	        text = self.out.strip()
    65	        try:
    66	            return json.loads(text)
    67	        except ValueError:
    68	            pass
    69	        start = text.find("\n{")
    70	        while start != -1:
    71	            try:
    72	                return json.loads(text[start + 1:])
    73	            except ValueError:
    74	                start = text.find("\n{", start + 1)
    75	        for ln in reversed(text.splitlines()):
    76	            try:
    77	                return json.loads(ln)
    78	            except ValueError:
    79	                continue
    80	        raise ValueError("no JSON in the command output")
    81	
    82	
    83	class Shared:
    84	    """State shared by every check of one run: the command cache, the file hash cache, the prefetch pool."""
    85	
    86	    def __init__(self, root: Path, run_id: str):
    87	        self.root = root
    88	        self.run_id = run_id
    89	        self._cmds: dict[tuple, Future] = {}
    90	        self._lock = threading.Lock()
    91	        self._shas: dict[str, str] = {}
    92	        self.pool = ThreadPoolExecutor(max_workers=3, thread_name_prefix="verify-prefetch")
    93	        self.results: dict[str, dict] = {}        # check id -> record, filled by the runner as checks finish
    94	
    95	    def close(self) -> None:
    96	        self.pool.shutdown(wait=False, cancel_futures=True)
    97	
    98	
    99	class Ctx:
   100	    def __init__(self, shared: Shared, rid: str):
   101	        self.shared = shared
   102	        self.rid = rid
   103	        self.root = shared.root
   104	        self.O = self.root / "07-outputs" / ACCEPT
   105	        self.A = self.root / "08-audit" / ACCEPT
   106	        self.commands: list[dict] = []
   107	        self.inputs: dict[str, str] = {}
   108	        self.artefacts: list[str] = []
   109	        self.notes: list[str] = []
   110	
   111	    # ---- files -------------------------------------------------------------------------------------------
   112	    def path(self, rel: str | Path) -> Path:
   113	        p = Path(rel)
   114	        return p if p.is_absolute() else self.root / p
   115	
   116	    def rel(self, p: str | Path) -> str:
   117	        try:
   118	            return Path(p).resolve().relative_to(self.root.resolve()).as_posix()
   119	        except ValueError:
   120	            return str(p)
   121	
   122	    def exists(self, rel: str | Path) -> bool:
   123	        return self.path(rel).exists()
   124	
   125	    def sha(self, rel: str | Path) -> str | None:
   126	        p = self.path(rel)
   127	        key = str(p)
   128	        with self.shared._lock:
   129	            if key in self.shared._shas:
   130	                h = self.shared._shas[key]
   131	                self.inputs[self.rel(p)] = h
   132	                return h
   133	        if not p.is_file():
   134	            return None
   135	        h = sha256_file(p)
   136	        with self.shared._lock:
   137	            self.shared._shas[key] = h
   138	        self.inputs[self.rel(p)] = h
   139	        return h
   140	
   141	    def json(self, rel: str | Path, default: Any = None) -> Any:
   142	        p = self.path(rel)
   143	        if not p.is_file():
   144	            return default
   145	        self.sha(p)
   146	        try:
   147	            return json.loads(p.read_text(encoding="utf-8"))
   148	        except (OSError, ValueError):
   149	            return default
   150	
   151	    def text(self, rel: str | Path, default: str = "") -> str:
   152	        p = self.path(rel)
   153	        if not p.is_file():
   154	            return default
   155	        self.sha(p)
   156	        return p.read_text(encoding="utf-8", errors="replace")
   157	
   158	    def jsonl(self, rel: str | Path) -> list[dict]:
   159	        out = []
   160	        for ln in self.text(rel).splitlines():
   161	            ln = ln.strip()
   162	            if ln:
   163	                try:
   164	                    out.append(json.loads(ln))
   165	                except ValueError:
   166	                    pass
   167	        return out
   168	
   169	    def files(self, rel: str, pattern: str = "*") -> list[Path]:
   170	        base = self.path(rel)
   171	        return sorted(p for p in base.glob(pattern) if p.is_file()) if base.is_dir() else []
   172	
   173	    def art(self, *rels: str | Path) -> None:
   174	        for r in rels:
   175	            s = self.rel(r)
   176	            if s not in self.artefacts:
   177	                self.artefacts.append(s)
   178	
   179	    # ---- commands ----------------------------------------------------------------------------------------
   180	    def _env(self, extra: dict | None = None) -> dict:
   181	        env = envsafe.tool_env()
   182	        env["ZS_ENGINE_ROOT"] = str(self.root)
   183	        env.setdefault("PYTHONDONTWRITEBYTECODE", "1")
   184	        env.update(extra or {})
   185	        return env
   186	
   187	    def _run(self, argv: list[str], timeout: int, cwd: Path | None, extra_env: dict | None) -> Cmd:
   188	        t0 = time.time()
   189	        try:
   190	            p = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, cwd=str(cwd or self.root),
   191	                               env=self._env(extra_env), stdin=subprocess.DEVNULL, errors="replace")
   192	            out = (p.stdout or "") + (("\n" + p.stderr) if p.stderr else "")
   193	            return Cmd(list(argv), p.returncode, out[-MAX_KEEP:], time.time() - t0)
   194	        except subprocess.TimeoutExpired as exc:
   195	            out = ((exc.stdout or b"").decode("utf-8", "replace") if isinstance(exc.stdout, bytes) else (exc.stdout or ""))
   196	            return Cmd(list(argv), 124, out[-MAX_KEEP:], time.time() - t0, timed_out=True)
   197	        except OSError as exc:
   198	            return Cmd(list(argv), 127, f"cannot run {argv[0]}: {exc}", time.time() - t0)
   199	
   200	    def sh(self, argv: list[str], *, timeout: int = 300, cwd: Path | None = None, env: dict | None = None,
   201	           cache: bool = True, async_: bool = False) -> Cmd:
   202	        """Run `argv` (once per verify run when `cache`) and record it in this check's proof."""
   203	        if not cache:
   204	            cmd = self._run(argv, timeout, cwd, env)
   205	        else:
   206	            key = (tuple(argv), str(cwd or ""), tuple(sorted((env or {}).items())))
   207	            with self.shared._lock:
   208	                fut = self.shared._cmds.get(key)
   209	                mine = fut is None
   210	                if mine:
   211	                    fut = Future()
   212	                    self.shared._cmds[key] = fut
   213	            if mine:
   214	                try:
   215	                    fut.set_result(self._run(argv, timeout, cwd, env))
   216	                except BaseException as exc:         # pragma: no cover - _run does not raise
   217	                    fut.set_exception(exc)
   218	            cmd = fut.result()
   219	        self.commands.append(cmd.record())
   220	        return cmd
   221	
   222	    def prefetch(self, argv: list[str], *, timeout: int = 900, env: dict | None = None) -> None:
   223	        """Start a slow command in the background so the first check that needs it does not wait for it alone."""
   224	        key = (tuple(argv), "", tuple(sorted((env or {}).items())))
   225	        with self.shared._lock:
   226	            if key in self.shared._cmds:
   227	                return
   228	            self.shared._cmds[key] = self.shared.pool.submit(self._run, argv, timeout, None, env)
   229	
   230	    def engine(self, *args: str, timeout: int = 300, env: dict | None = None, cache: bool = True) -> Cmd:
   231	        return self.sh([str(self.root / "bin" / "engine"), "--root", str(self.root), *args], timeout=timeout,
   232	                       env=env, cache=cache)
   233	
   234	    def tool(self, name: str) -> str | None:
   235	        from shutil import which
   236	        return which(name, path=self._env().get("PATH"))
   237	
   238	    # ---- results -----------------------------------------------------------------------------------------
   239	    def _result(self, passed: bool, observed: str, **kw) -> dict:
   240	        r = {"passed": bool(passed), "observed": observed}
   241	        r.update({k: v for k, v in kw.items() if v is not None})
   242	        return r
   243	
   244	    def passed(self, observed: str, **kw) -> dict:
   245	        return self._result(True, observed, **kw)
   246	
   247	    def failed(self, observed: str, blocker: str | None = None, **kw) -> dict:
   248	        return self._result(False, observed, blocker=blocker or observed, **kw)
   249	
   250	    def waiting(self, observed: str, who: str, **kw) -> dict:
   251	        """Everything the machine can check holds, and the rest needs a named person's signed record."""
   252	        return self._result(False, observed, blocker=f"waiting on a person: {who}", waiting_on_person=True,
   253	                            waiting_for=who, **kw)
   254	
   255	    def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:
   256	        """Combine named sub-checks (name, ok, detail). Passes only when every part passes."""
   257	        bad = [f"{n}: {d}" for n, ok, d in parts if not ok]
   258	        obs = "; ".join(f"{'ok' if ok else 'FAIL'} {n} ({d})" for n, ok, d in parts)
   259	        parts_doc = [{"name": n, "ok": bool(ok), "detail": d} for n, ok, d in parts]
   260	        if bad:
   261	            return self.failed(obs[:3000], blocker="; ".join(bad)[:1500], parts=parts_doc, **kw)
   262	        return self.passed(obs[:3000], parts=parts_doc, **kw)
   263	
   264	
   265	def new_ctx(shared: Shared, rid: str) -> Ctx:
   266	    return Ctx(shared, rid)
   267	
   268	
   269	def env_has(name: str) -> bool:
   270	    return bool(os.environ.get(name))

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'nl -ba 03-pipelines/verify/checklib.py' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""Shared helpers for the check files in 08-audit/checks/. Everything here reads; nothing writes engine data.
     2	
     3	The helpers re-measure from the bytes (ffprobe, ffmpeg ebur128, hashes) so a check does not rest only on a pipeline's own
     4	report of itself.
     5	"""
     6	from __future__ import annotations
     7	
     8	import json
     9	import re
    10	import shutil
    11	import statistics
    12	import tempfile
    13	from pathlib import Path
    14	
    15	PART = re.compile(r"^\s*\[?(PASS|FAIL|FAILED|WARN|OK|ok|pass|fail)\]?\s*[:\-]?\s+(.*)$")
    16	
    17	
    18	def parts(cmd, *, warn_ok: bool = True) -> list[tuple[str, bool, str]]:
    19	    """`PASS name` / `FAIL name` lines of a command's output as (name, ok, detail); an indented line after is its detail."""
    20	    out: list[tuple[str, bool, str]] = []
    21	    lines = cmd.lines()
    22	    for i, ln in enumerate(lines):
    23	        m = PART.match(ln)
    24	        if not m:
    25	            continue
    26	        tag, name = m.group(1).upper(), m.group(2).strip()
    27	        if tag == "WARN" and not warn_ok:
    28	            ok = False
    29	        else:
    30	            ok = tag in ("PASS", "OK", "WARN")
    31	        detail = ""
    32	        if i + 1 < len(lines) and lines[i + 1].startswith((" ", "\t")) and not PART.match(lines[i + 1]):
    33	            detail = lines[i + 1].strip()
    34	        out.append((name[:140], ok, detail[:240]))
    35	    return out
    36	
    37	
    38	def probe(ctx, path) -> dict | None:
    39	    """ffprobe the file ourselves (not the pipeline's report)."""
    40	    p = ctx.path(path)
    41	    if not p.is_file():
    42	        return None
    43	    ctx.sha(p)
    44	    c = ctx.sh(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(p)], timeout=120)
    45	    if not c.ok:
    46	        return None
    47	    try:
    48	        return json.loads(c.out[c.out.find("{"):])
    49	    except ValueError:
    50	        return None
    51	
    52	
    53	def video_stream(pr: dict) -> dict:
    54	    return next((s for s in pr.get("streams", []) if s.get("codec_type") == "video"), {})
    55	
    56	
    57	def audio_stream(pr: dict) -> dict:
    58	    return next((s for s in pr.get("streams", []) if s.get("codec_type") == "audio"), {})
    59	
    60	
    61	def fps(stream: dict) -> float | None:
    62	    try:
    63	        a, b = str(stream.get("avg_frame_rate", "0/1")).split("/")
    64	        return int(a) / int(b) if int(b) else None
    65	    except (ValueError, ZeroDivisionError):
    66	        return None
    67	
    68	
    69	def loudness(ctx, path) -> dict | None:
    70	    """Integrated loudness (LUFS) and true peak (dBTP) measured from the file with ffmpeg ebur128."""
    71	    p = ctx.path(path)
    72	    if not p.is_file():
    73	        return None
    74	    ctx.sha(p)
    75	    c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"], timeout=300)
    76	    tail = c.out[c.out.rfind("Summary:"):] if "Summary:" in c.out else ""
    77	    i = re.search(r"I:\s+(-?[\d.]+)\s+LUFS", tail)
    78	    tp = re.search(r"Peak:\s+(-?[\d.]+)\s+dBFS", tail[tail.find("True peak"):] if "True peak" in tail else "")
    79	    if not i:
    80	        return None
    81	    return {"lufs": float(i.group(1)), "true_peak": float(tp.group(1)) if tp else None}
    82	
    83	
    84	def detect(ctx, path, filt: str, rx: str, timeout: int = 300) -> list[str]:
    85	    """Run an ffmpeg detection filter (blackdetect, freezedetect, silencedetect) and return the matching lines."""
    86	    p = ctx.path(path)
    87	    ctx.sha(p)
    88	    flag = "-vf" if filt.split("=")[0] in ("blackdetect", "freezedetect") else "-af"
    89	    c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), flag, filt, "-f", "null", "-"], timeout=timeout)
    90	    return [ln for ln in c.lines() if re.search(rx, ln)]
    91	
    92	
    93	def median(xs):
    94	    return statistics.median(xs) if xs else None
    95	
    96	
    97	def tempdir(prefix: str = "verify-") -> Path:
    98	    return Path(tempfile.mkdtemp(prefix=prefix))
    99	
   100	
   101	def rmtree(p: Path) -> None:
   102	    shutil.rmtree(p, ignore_errors=True)
   103	
   104	
   105	def qc_checks(qc: dict, *rubrics: str) -> list[dict]:
   106	    """Entries of a qc.json whose rubric code is in `rubrics` (D1..D6)."""
   107	    return [c for c in qc.get("checks", []) if c.get("rubric") in rubrics]
   108	
   109	
   110	def qc_ok(qc: dict, *rubrics: str) -> tuple[bool, list[str]]:
   111	    es = qc_checks(qc, *rubrics)
   112	    bad = [f"{c.get('id')}: {c.get('detail')}" for c in es if not c.get("pass")]
   113	    return (bool(es) and not bad), bad
   114	
   115	
   116	def count_words(s: str) -> int:
   117	    return len(re.findall(r"[A-Za-z0-9'’\-]+", s))
   118	
   119	
   120	def pytest_part(ctx, name: str, *paths: str, min_tests: int = 1, extra: tuple = ()) -> tuple[str, bool, str]:
   121	    """Run pytest over `paths` (uv, python 3.12) and return a part: exit 0 and at least `min_tests` passed."""
   122	    argv = ["uv", "run", "--no-project", "--python", "3.12", "--with", "pytest", "python", "-m", "pytest", "-q", "-p", "no:cacheprovider",
   123	            *extra, *paths]
   124	    c = ctx.sh(argv, timeout=900)
   125	    m = re.search(r"(\d+) passed", c.out)
   126	    f = re.search(r"(\d+) failed", c.out)
   127	    n = int(m.group(1)) if m else 0
   128	    failed = re.findall(r"^FAILED (\S+)", c.out, re.M)
   129	    return (name, c.rc == 0 and n >= min_tests and not f,
   130	            f"{n} passed" + (f", {f.group(1)} failed: {', '.join(x.split('::')[-1] for x in failed[:3])}" if f else "") + f"; exit {c.rc}")
   131	
   132	
   133	def cmd_json(cmd):
   134	    """The first JSON object in a command's output, or {}."""
   135	    out = cmd.out
   136	    i = out.find("{")
   137	    if i < 0:
   138	        return {}
   139	    try:
   140	        return json.loads(out[i:])
   141	    except ValueError:
   142	        dec = json.JSONDecoder()
   143	        try:
   144	            return dec.raw_decode(out[i:])[0]
   145	        except ValueError:
   146	            return {}
   147	
   148	
   149	def part_from(name: str, ok: bool, detail: str = "") -> tuple[str, bool, str]:
   150	    return (name, bool(ok), detail[:240])
   151	
   152	
   153	def human(ctx, parts, *, record_ids=(), pending_extra=(), who: str = "a named person"):
   154	    """A row with a HUMAN half. Machine parts fail the row when they fail; when they all hold and a person's signed
   155	    record is missing the row is `waiting on a person` (earns 0, says exactly what is missing)."""
   156	    r = ctx.all_of(parts)
   157	    if not r["passed"]:
   158	        return r
   159	    dec = getattr(ctx.shared, "dec", {}) or {}
   160	    pending = [i for i in record_ids if dec.get(i, {}).get("state") != "recorded"] + list(pending_extra)
   161	    if pending:
   162	        return ctx.waiting(r["observed"], f"{who}: {'; '.join(pending)} (see 08-audit/acceptance-01/decisions.jsonl)", parts=r.get("parts"))
   163	    return r
   164	
   165	
   166	def jev_noul(images: dict, questions: dict, *, timeout: float = 90.0) -> dict | None:
   167	    """One TypeSafe Jev call through the `jev-decide` CLI (it holds the key). `images` maps a reference (6-32 chars of
   168	    [A-Za-z0-9._:-]) to a PNG path; each question says 'in state key frame'. Returns {question: probability} or None on any failure."""
   169	    import subprocess
   170	    payload = json.dumps({"state": {"frame": next(iter(images))}, "questions": questions, "timeout": timeout,
   171	                          "images": {k: str(v) for k, v in images.items()}})
   172	    try:
   173	        r = subprocess.run(["jev-decide"], input=payload, capture_output=True, text=True, timeout=timeout + 40)
   174	        ans = json.loads(r.stdout).get("answers", {}) if r.returncode == 0 else {}
   175	        return {q: float(a["noul"]) for q, a in ans.items()} if ans and all("noul" in a for a in ans.values()) else None
   176	    except (OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired):
   177	        return None
   178	
   179	
   180	def manifest_part(ctx, reldir: str, name: str = "", *, min_outputs: int = 1, fname: str = "manifest.json") -> tuple[str, bool, str]:
   181	    """Re-hash every output (and every input that resolves to a file) listed in `<reldir>/manifest.json` from the bytes."""
   182	    from _lib.hashing import sha256_file
   183	    man = ctx.json(f"{reldir}/{fname}", {}) or {}
   184	    base = ctx.path(reldir)
   185	    bad, n = [], 0
   186	    for side in ("outputs", "inputs"):
   187	        for e in man.get(side, []) or []:
   188	            p = e.get("path", "") if isinstance(e, dict) else ""
   189	            f = next((c for c in (base / p, ctx.root / p, ctx.O / p) if p and c.is_file()), None)
   190	            if f is None:
   191	                if side == "outputs":
   192	                    bad.append(f"{p} missing")
   193	                continue
   194	            n += 1
   195	            if sha256_file(f) != e.get("sha256"):
   196	                bad.append(f"{p} changed since the manifest")
   197	    outs = len(man.get("outputs", []) or [])
   198	    return (name or f"{reldir}/{fname} re-hashes", bool(man) and outs >= min_outputs and not bad, f"{outs} outputs, {n} files re-hashed; {'; '.join(bad[:3]) or 'all match'}")
   199	
   200	
   201	def eng_part(ctx, name: str, *args: str, timeout: int = 300, expect: str | None = None) -> tuple[str, bool, str]:
   202	    """Run `bin/engine <args>` once (cached) and pass on exit 0 (and, when `expect` is a regex, when the output matches it)."""
   203	    r = ctx.engine(*args, timeout=timeout)
   204	    ok = r.ok and (expect is None or bool(re.search(expect, r.out)))
   205	    tail = [ln for ln in r.out.strip().splitlines() if ln.strip()][-1:] or [""]
   206	    return (name, ok, f"exit {r.rc}; {tail[0][:150]}")
   207	
   208	
   209	def tests_part(ctx, name: str, pipeline: str, *, min_tests: int = 1) -> tuple[str, bool, str]:
   210	    """`bin/engine test --only <pipeline>` (unittest): exit 0 and at least `min_tests` tests ran."""
   211	    r = ctx.engine("test", "--only", pipeline, timeout=900)
   212	    m = re.search(r"Ran (\d+) tests?", r.out)
   213	    n = int(m.group(1)) if m else 0
   214	    return (name, r.ok and n >= min_tests, f"ran {n} tests; exit {r.rc}")
   215	
   216	
   217	def panel_part(ctx, kind: str, label: str = "") -> tuple[str, bool, str]:
   218	    """The blind-panel half of a row. Re-reads the newest verdict.json under A/blind/<kind>/ and recomputes the rule from the raw ballots
   219	    (mean 4.4+, every dimension 4.0+, candidate strictly above the matched comparison and every slop control, three families)."""
   220	    base = ctx.A / "blind" / kind
   221	    vs = sorted(base.glob("*/verdict.json"), key=lambda p: (ctx.json(ctx.rel(p), {}) or {}).get("checked_at", "")) if base.is_dir() else []
   222	    name = label or f"blind panel ({kind}): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and all slop controls, three families"
   223	    if not vs:
   224	        return (name, False, f"no verdict.json under 08-audit/acceptance-01/blind/{kind}: the panel has not judged this type")
   225	    v = ctx.json(ctx.rel(vs[-1]), {}) or {}
   226	    bad, fam = [], set()
   227	    for jn, j in (v.get("judges") or {}).items():
   228	        m, dims, roles = j.get("candidate_mean"), j.get("candidate_dimensions") or {}, j.get("scores_by_role") or {}
   229	        okj = m is not None and m >= 4.4 and dims and all(x >= 4.0 for x in dims.values()) and roles.get("candidate", -1) > max([x for r, x in roles.items() if r != "candidate"] or [9])
   230	        if okj:
   231	            fam.add(j.get("family"))
   232	        else:
   233	            bad.append(f"{jn} mean {m}")
   234	    ok = not bad and len(fam) >= 3 and v.get("passed") is True
   235	    return (name, ok, f"{vs[-1].parent.name}: recorded passed {v.get('passed')}; judges failing {bad}; families passing {sorted(f for f in fam if f)}")

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'nl -ba 03-pipelines/verify/daylib.py' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""Helpers for the Day 1 video checks (D1 to D8, HG5 to HG7): the pack folders and the checks that every version shares."""
     2	from __future__ import annotations
     3	
     4	import json
     5	
     6	from . import checklib
     7	
     8	DAY = "07-outputs/acceptance-01/day01"
     9	
    10	
    11	def versions(ctx) -> list[str]:
    12	    base = ctx.path(DAY)
    13	    return sorted(p.name for p in base.iterdir() if p.is_dir() and p.name.startswith("v")) if base.is_dir() else []
    14	
    15	
    16	def rel(v: str, name: str = "") -> str:
    17	    return f"{DAY}/{v}/{name}".rstrip("/")
    18	
    19	
    20	def qc_for(ctx, v: str) -> dict:
    21	    return ctx.json(rel(v, "qc.json"), {}) or {}
    22	
    23	
    24	def qc_part(ctx, v: str, *rubrics: str) -> tuple[str, bool, str]:
    25	    """The pack's own qc.json entries for these rubric codes all pass, and the qc.json is about the bytes now on disk."""
    26	    qc = qc_for(ctx, v)
    27	    final = ctx.sha(rel(v, "final-9x16.mp4"))
    28	    ok, bad = checklib.qc_ok(qc, *rubrics)
    29	    n = len(checklib.qc_checks(qc, *rubrics))
    30	    same = bool(final) and qc.get("sha256") == final
    31	    return (f"{v} qc.json {'/'.join(rubrics)} entries pass and describe the final bytes on disk", ok and same,
    32	            f"{n} entries; qc sha matches final {same}; " + "; ".join(bad[:3]))
    33	
    34	
    35	def container_parts(ctx, v: str) -> list[tuple[str, bool, str]]:
    36	    f = rel(v, "final-9x16.mp4")
    37	    pr = checklib.probe(ctx, f)
    38	    out = []
    39	    if not pr:
    40	        return [(f"{v} ffprobe reads {f}", False, "ffprobe failed or file missing")]
    41	    vs, au, fmt = checklib.video_stream(pr), checklib.audio_stream(pr), pr.get("format", {})
    42	    fr = checklib.fps(vs)
    43	    dur = float(fmt.get("duration", 0) or 0)
    44	    br = float(fmt.get("bit_rate", 0) or 0) / 1e6
    45	    out.append((f"{v} 1080x1920", (vs.get("width"), vs.get("height")) == (1080, 1920), f"{vs.get('width')}x{vs.get('height')}"))
    46	    out.append((f"{v} H.264 High yuv420p", vs.get("codec_name") == "h264" and str(vs.get("profile", "")).lower() == "high" and vs.get("pix_fmt") == "yuv420p",
    47	                f"{vs.get('codec_name')} {vs.get('profile')} {vs.get('pix_fmt')}"))
    48	    out.append((f"{v} constant 30 fps", vs.get("r_frame_rate") == "30/1" and vs.get("avg_frame_rate") == "30/1", f"r {vs.get('r_frame_rate')} avg {vs.get('avg_frame_rate')}"))
    49	    out.append((f"{v} AAC 48 kHz", au.get("codec_name") == "aac" and str(au.get("sample_rate")) == "48000", f"{au.get('codec_name')} {au.get('sample_rate')}"))
    50	    out.append((f"{v} 8-12 Mbps", 8.0 <= br <= 12.0, f"{br:.2f} Mbps"))
    51	    out.append((f"{v} duration 20-45 s", 20 <= dur <= 45, f"{dur:.2f} s"))
    52	    px = ctx.path(rel(v, "proxy-480.mp4"))
    53	    out.append((f"{v} proxy-480.mp4 is 4 MB or less", px.is_file() and px.stat().st_size <= 4_000_000, f"{px.stat().st_size if px.is_file() else 'missing'} bytes"))
    54	    man = ctx.json(rel(v, "manifest.json"), {}) or {}
    55	    drift = []
    56	    for i in man.get("inputs", []):
    57	        p = (ctx.path(rel(v)) / i["path"]).resolve()
    58	        if not p.is_file() or ctx.sha(p) != i.get("sha256"):
    59	            drift.append(i["path"])
    60	    out.append((f"{v} original footage and script re-hash to the manifest", bool(man.get("inputs")) and not drift, f"{len(man.get('inputs', []))} inputs; changed {drift}"))
    61	    return out
    62	
    63	
    64	def human_tick_pending(ctx, what: str) -> list[str]:
    65	    live = [a for a in ctx.jsonl("data/approvals.jsonl") if a.get("decision") == "approve" and a.get("carrier") == "slack_thread"]
    66	    return [] if live else [what]

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'rg -n "D1|D2|D3|D4|D5|D6|D7|D8|second|word error|WER|quiet|lost|safe zone|contrast|font|silence|freeze|black|watermark|original footage|timed-review|restore the word|approval-demo|recovery-test" 03-pipelines 06-templates 07-outputs/acceptance-01/day01 08-audit/acceptance-01 2>/dev/null' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 exited 2 in 0ms:
03-pipelines/aeo/lint.py:14:MIN_ANSWER, MAX_ANSWER = 40, 60
03-pipelines/aeo/lint.py:174:    bad = [f"{w} words under '{q[:50]}'" for q, w in counts if not MIN_ANSWER <= w <= MAX_ANSWER]
03-pipelines/aeo/tracker.py:27:    return dt.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
03-pipelines/aeo/cli.py:55:    p = sub.add_parser("claim-check", help="second-model claim check (Sol), and merge a Jev check from a file")
03-pipelines/aeo/previewcheck.py:35:    def log_message(self, *a, **k):  # noqa: D401
03-pipelines/aeo/claimcheck.py:114:    A verdict for an id that was not asked, or a second verdict for one id, is dropped (the claim then has none)."""
03-pipelines/qc/tests/test_checks.py:1:"""QC logic on synthetic data: edit distance, percentile, cue alignment, the quiet-word check (a lost negation must fail),
03-pipelines/qc/tests/test_checks.py:12:def curve(spans, total, loud=-20.0, quiet=-80.0):
03-pipelines/qc/tests/test_checks.py:13:    lv = [quiet] * int(total / HOP)
03-pipelines/qc/tests/test_checks.py:49:        q = ck.quiet_words(self.cues, self.hyp_all, lv)
03-pipelines/qc/tests/test_checks.py:50:        self.assertEqual((q["lost"], q["misheard"], q["lost_negations"]), ([], [], []))
03-pipelines/qc/tests/test_checks.py:52:    def test_lost_negation_is_caught(self):
03-pipelines/qc/tests/test_checks.py:57:        self.assertEqual([x["word"] for x in q["lost_negations"]], ["not"])
03-pipelines/qc/tests/test_checks.py:61:    def test_transcript_miss_with_sound_present_is_misheard_not_lost(self):
03-pipelines/qc/tests/test_checks.py:64:        q = ck.quiet_words(self.cues, hyp, lv)
03-pipelines/qc/tests/test_checks.py:66:        self.assertEqual(q["lost"], [])
03-pipelines/qc/tests/test_checks.py:68:    def test_lost_content_word_needs_a_decision(self):
03-pipelines/qc/tests/test_checks.py:72:        q = ck.quiet_words(cues, hyp, lv)
03-pipelines/qc/tests/test_checks.py:74:        q2 = ck.quiet_words(cues, hyp, lv, decisions=[{"word": "build", "s": 1.2, "decision": "drop the caption"}])
03-pipelines/qc/tests/test_checks.py:94:        cs = [ck.chk("a", "D1", "a", True), ck.chk("b", "D1", "b", False, level="warn"), ck.chk("c", "D6", "c", False, level="human"),
03-pipelines/qc/tests/test_checks.py:95:              ck.chk("d", "D1", "d", False)]
03-pipelines/qc/tests/test_checks.py:152:    def test_watermark_text_or_unread_corners_fail(self):
03-pipelines/qc/tests/test_checks.py:153:        self.assertFalse(self.run_(corners={"bottom-right@8": "Made with CapCut"})["container.watermark"]["pass"])
03-pipelines/qc/tests/test_checks.py:154:        self.assertFalse(self.run_(ffprobe_doc(tags={"encoder": "InShot 1.2"}))["container.watermark"]["pass"])
03-pipelines/qc/tests/test_checks.py:188:    def test_contrast_uses_each_frame_and_fails_on_a_missing_read(self):
03-pipelines/qc/tests/test_checks.py:189:        self.assertTrue(ck.contrast_check([{"t": 1, "contrast": 7.0}, {"t": 2, "contrast": 4.6}])["pass"])
03-pipelines/qc/tests/test_checks.py:190:        self.assertFalse(ck.contrast_check([{"t": 1, "contrast": 7.0}, {"t": 2, "contrast": 3.1}])["pass"])
03-pipelines/qc/tests/test_checks.py:191:        self.assertFalse(ck.contrast_check([{"t": 1, "contrast": 7.0}, {"t": 2, "contrast": None}])["pass"])
03-pipelines/qc/tests/test_checks.py:192:        self.assertFalse(ck.contrast_check([])["pass"])
03-pipelines/qc/tests/test_checks.py:194:    def test_font_check(self):
03-pipelines/qc/tests/test_checks.py:195:        self.assertTrue(ck.font_check(64, [60])["pass"])
03-pipelines/qc/tests/test_checks.py:196:        self.assertFalse(ck.font_check(48, [60])["pass"])
03-pipelines/qc/tests/test_checks.py:197:        self.assertFalse(ck.font_check(64, [30])["pass"])
03-pipelines/qc/tests/test_checks.py:380:    """The 1 fps OCR read of dim terminal text came back as 'results P' for 'result: PASS' and hit the banned word. A second read decides."""
03-pipelines/qc/tests/test_checks.py:383:        def __init__(self, second):
03-pipelines/qc/tests/test_checks.py:384:            self.second = second
03-pipelines/qc/tests/test_checks.py:387:            return [f"{where}: banned phrase 'results': '{text[:10]}'"] if self.second in text else []
03-pipelines/qc/tests/test_checks.py:389:    def test_only_banned_phrase_frame_hits_are_second_read_and_non_frame_findings_stay(self):
03-pipelines/qc/tests/test_tick.py:21:    iso = lambda d: d.isoformat(timespec="seconds").replace("+00:00", "Z")        # noqa: E731
03-pipelines/qc/tests/test_tick.py:43:        self.v2.write_bytes(b"second video bytes")
03-pipelines/qc/runner.py:71:    tchecks, quiet = ck.truth(cues, hyp, loud, decisions=decisions, edl=edl, takes=inputs.get("picked_takes"))
03-pipelines/qc/runner.py:99:           "seconds": round(time.monotonic() - t0, 1), **summary, "loudness": meas, "checks": checks, "rules": table,
03-pipelines/qc/runner.py:100:           "quiet_words": quiet, "caption_frames": cap_extra["frames"], "caption_arrival_frames": cap_extra["arrival_frames"],
03-pipelines/qc/runner.py:104:                      "limits": "contrast uses the 95th-percentile background luminance around the caption box, each sampled frame, at the text's own luminance"}}
03-pipelines/qc/runner.py:115:    A banned-phrase hit on a frame stands only when a second read of the same frame (2x upscale, grey, two page modes) finds a banned
03-pipelines/qc/runner.py:116:    phrase again. Price and name hits and everything else are never second-guessed. Unconfirmed hits are listed in qc.json, never dropped silently."""
03-pipelines/qc/checks.py:6:same loudness method that timed the captions, so a second, independent onset check (cue start against the first
03-pipelines/qc/checks.py:47:WATERMARK_RE = re.compile(r"capcut|tiktok|inshot|kinemaster|watermark|made with|instagram|reels|@\w{3,}|\.com\b|www\.", re.I)
03-pipelines/qc/checks.py:52:    """OCR of the four corners (where an app puts its watermark) at a few moments. {corner@t: text}."""
03-pipelines/qc/checks.py:70:    """The D1 checks as a pure function of two ffprobe documents (so each can be tested with a doctored one)."""
03-pipelines/qc/checks.py:77:        chk("container.size", "D1", "1080x1920, square pixels", (v.get("width"), v.get("height")) == (1080, 1920)
03-pipelines/qc/checks.py:79:        chk("container.codec", "D1", "H.264, yuv420p", v.get("codec_name") == "h264" and v.get("pix_fmt") == "yuv420p",
03-pipelines/qc/checks.py:81:        chk("container.profile", "D1", "H.264 High profile", v.get("profile") == "High", v.get("profile"), "High"),
03-pipelines/qc/checks.py:82:        chk("container.fps", "D1", "constant 30 fps", fps == "30/1" and avg == "30/1", f"r={fps} avg={avg}", "30/1"),
03-pipelines/qc/checks.py:83:        chk("container.audio", "D1", "AAC 48 kHz", a.get("codec_name") == "aac" and a.get("sample_rate") == "48000",
03-pipelines/qc/checks.py:85:        chk("container.duration", "D1", "duration in pillar range", lo <= dur <= hi, round(dur, 2), f"{lo:g}-{hi:g} s"),
03-pipelines/qc/checks.py:86:        chk("container.bitrate", "D1", "video 8-12 Mbps (SPEC step 12)", 8e6 <= bitrate <= 12e6, bitrate, "8-12 Mbps"),
03-pipelines/qc/checks.py:89:        out.append(chk("container.proxy", "D1", "proxy 4 MB or less, 480 wide", False, "proxy-480.mp4 is missing", "4000000 bytes"))
03-pipelines/qc/checks.py:92:        out.append(chk("container.proxy", "D1", "proxy 4 MB or less, 480 wide", (proxy_size or 10**9) <= 4_000_000 and pv.get("width") == 480,
03-pipelines/qc/checks.py:95:    tag_hit = bool(re.search(r"watermark|capcut|inshot|kinemaster", tags))
03-pipelines/qc/checks.py:97:    out.append(chk("container.watermark", "D1", "no watermark: no foreign encoder tag, no watermark text in the four corners",
03-pipelines/qc/checks.py:121:def silences(final: Path, db: float = -50.0, d: float = 0.3) -> list[tuple[float, float]]:
03-pipelines/qc/checks.py:122:    log = _filter_log(final, af=f"silencedetect=n={db}dB:d={d}")
03-pipelines/qc/checks.py:123:    starts = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", log)]
03-pipelines/qc/checks.py:124:    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
03-pipelines/qc/checks.py:147:    bad = [c for c in edl["cuts"] if not c["in_silence"]]
03-pipelines/qc/checks.py:149:    out.append(chk("cuts.silence", "D2", "every cut sits in silence (source below -48 dB on both sides)", not bad,
03-pipelines/qc/checks.py:150:                   f"{len(edl['cuts']) - len(bad)}/{len(edl['cuts'])} in silence", "all", json.dumps(bad)[:200] if bad else ""))
03-pipelines/qc/checks.py:151:    out.append(chk("cuts.word", "D2", "no cut inside a spoken word (re-transcribed words)", not inside, f"{len(inside)} cuts inside a word",
03-pipelines/qc/checks.py:154:    sil = [s for s in silences(final, -50.0, 0.3) if s[0] < last]
03-pipelines/qc/checks.py:157:    out.append(chk("cuts.dead_air", "D2", "no dead air of 0.6 s or more (-50 dB) between the start and the last word", not long_,
03-pipelines/qc/checks.py:160:    out.append(chk("cuts.end_hold", "D2", "end card hold after the last word", tail <= 2.0, round(tail, 2), "<= 2.0 s",
03-pipelines/qc/checks.py:162:    bl = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", _filter_log(final, vf="blackdetect=d=0.1:pic_th=0.998:pix_th=0.04"))
03-pipelines/qc/checks.py:163:    out.append(chk("cuts.black", "D2", "blackdetect empty", not bl, f"{len(bl)} black runs", "0", json.dumps(bl)))
03-pipelines/qc/checks.py:164:    fr = re.findall(r"freeze_start: ([\d.]+)", _filter_log(final, vf="freezedetect=n=-60dB:d=0.6"))
03-pipelines/qc/checks.py:165:    out.append(chk("cuts.freeze", "D2", "freezedetect empty (no frame held 0.6 s or more)", not fr, f"{len(fr)} freezes", "0", json.dumps(fr)))
03-pipelines/qc/checks.py:168:    out.append(chk("rhythm.visual", "D2", "a visible change at least every 4 s", max(gaps, default=99) <= 4.0,
03-pipelines/qc/checks.py:171:    out.append(chk("cuts.repeat", "D2", "no repeated take (kept segments differ, one take per line)", sim <= 0.8 and not multi,
03-pipelines/qc/checks.py:222:    out, quiet = [], 0
03-pipelines/qc/checks.py:225:            quiet += 1
03-pipelines/qc/checks.py:227:        if quiet >= need and i * hop > 0.05:
03-pipelines/qc/checks.py:232:        quiet = 0
03-pipelines/qc/checks.py:248:        return chk("captions.vtt", "D3", "captions.vtt matches the shipped cues", False, "captions.vtt is missing", "same as the cues")
03-pipelines/qc/checks.py:257:    return chk("captions.vtt", "D3", "captions.vtt matches the shipped cues (text and times)", not bad, f"{len(got)} blocks, {len(bad)} differ",
03-pipelines/qc/checks.py:264:        return [chk("captions.schedule", "D3", "caption-schedule.json present and non-empty", False, "missing", "present"),
03-pipelines/qc/checks.py:265:                chk("captions.no_overlap", "D3", "no two caption chunks on screen at once (schedule)", False, "no schedule", "in_s >= previous out_e")]
03-pipelines/qc/checks.py:272:    return [chk("captions.schedule", "D3", "the render's caption chunks hold exactly the cue words, in order", same,
03-pipelines/qc/checks.py:274:            chk("captions.no_overlap", "D3", "no two caption chunks on screen at once (a chunk arrives after the last one has gone)", not overlaps,
03-pipelines/qc/checks.py:276:            chk("captions.late", "D3", "a chunk is never later than 0.25 s behind its first word", late <= 0.25, f"{late * 1000:.0f} ms", "<= 250 ms", level="warn")]
03-pipelines/qc/checks.py:285:    return chk("captions.safe_zone", "D3", "a caption box inside the caption band in every sampled frame", bool(frames) and not empty and not outside,
03-pipelines/qc/checks.py:290:def contrast_check(frames: list[dict]) -> dict:
03-pipelines/qc/checks.py:291:    seen = [f for f in frames if f.get("contrast") is not None]
03-pipelines/qc/checks.py:292:    worst = min((f["contrast"] for f in seen), default=0.0)
03-pipelines/qc/checks.py:293:    wf = min(seen, key=lambda f: f["contrast"], default=None)
03-pipelines/qc/checks.py:294:    return chk("captions.contrast", "D3", "caption text (white and brand violet, each at its own luminance) against the 95th-percentile background",
03-pipelines/qc/checks.py:298:def font_check(size: int, heights: list[int]) -> dict:
03-pipelines/qc/checks.py:299:    return chk("captions.font", "D3", "caption font 56 px or more at 1080 wide", int(size) >= 56 and (not heights or max(heights) >= 40),
03-pipelines/qc/checks.py:307:    return chk("captions.no_overlap_frames", "D3", "frames taken as each chunk arrives show one chunk (rows and text size)", not bad and bool(overlap),
03-pipelines/qc/checks.py:320:    return chk("captions.ocr", "D3", "the words on screen mid-chunk are the words of the chunk, and no other chunk's text (OCR of the frames)",
03-pipelines/qc/checks.py:332:    r = _run(["uv", "run", "--no-project", "--python", "3.12", "--quiet", "--with", "pillow", "--with", "numpy", "python", str(px),
03-pipelines/qc/checks.py:368:    out.append(chk("captions.wer", "D3", "word error rate against an independent re-transcription of the final audio", wer <= 0.02,
03-pipelines/qc/checks.py:373:    out.append(chk("captions.offset", "D3", "caption offset against re-timed words (median, p95)", med <= 0.08 and p95 <= 0.2,
03-pipelines/qc/checks.py:378:    out.append(chk("captions.onset", "D3", "independent onset check: cue start against the first voiced frame after a pause",
03-pipelines/qc/checks.py:383:    out.append(chk("captions.cues", "D3", "every cue has positive duration and increasing time", not bad_dur and not bad_order,
03-pipelines/qc/checks.py:388:    out.append(chk("captions.last_sentence", "D3", "last spoken sentence is captioned", tail == last_words, " ".join(tail), " ".join(last_words)))
03-pipelines/qc/checks.py:408:    out.append(chk("captions.lines", "D3", "at most two displayed lines", 0 < rows <= 2, f"max {rows} rows", "<= 2"))
03-pipelines/qc/checks.py:409:    out.append(contrast_check(frames))
03-pipelines/qc/checks.py:412:    out.append(font_check(size, [f["bbox"][3] - f["bbox"][1] for f in frames if f.get("bbox") and f["rows"] == 1]))
03-pipelines/qc/checks.py:475:    """D4: the first frame shows a face or a real object, not an empty card. The pixel check proves it is not blank; Jev judges what it shows.
03-pipelines/qc/checks.py:478:    out = [chk("hook.first_frame_content", "D4", "first frame is not blank (pixel spread)", sd >= 8.0, round(sd, 1), ">= 8")]
03-pipelines/qc/checks.py:490:        out.append(chk("hook.first_frame", "D4", "first frame shows a face or a real object (Jev image judgment)", p_sub >= 0.5, f"p={p_sub:.2f}", ">= 0.5"))
03-pipelines/qc/checks.py:491:        out.append(chk("rules.ai_person", "D6", "rule 7: no AI avatar or AI-generated person on screen (Jev image judgment)", p_ai < 0.5, f"p={p_ai:.2f}", "< 0.5"))
03-pipelines/qc/checks.py:494:        out.append(chk("hook.first_frame", "D4", "first frame shows a face or a real object", False, why, "a person looks at the first frame", level="human"))
03-pipelines/qc/checks.py:495:        out.append(chk("rules.ai_person", "D6", "rule 7: no AI avatar or AI-generated person on screen", False, why, "a person looks at the cut", level="human"))
03-pipelines/qc/checks.py:501:    return chk("ending.no_begging", "D4", "no follow, subscribe or like request in the speech, the hook, the question or the last frame", not hits,
03-pipelines/qc/checks.py:511:    out.append(chk("hook.words", "D4", "on-screen hook of 7 words or fewer", n <= 7, n, "<= 7"))
03-pipelines/qc/checks.py:515:    out.append(chk("hook.visible", "D4", "hook on screen at 0.5 s and still at 1.5 s (OCR of the frames)", all(s >= 0.7 for s in sc.values()),
03-pipelines/qc/checks.py:517:    out.append(chk("hook.first_word", "D4", "first spoken word by 0.4 s", first_word_s <= 0.4, round(first_word_s, 3), "<= 0.4 s"))
03-pipelines/qc/checks.py:519:    out.append(chk("hook.day_label", "D4", "day label reads exactly DAY %02d (OCR, digits only)" % day, strict, " | ".join(reads_lab[:4]), f"DAY {day:02d}"))
03-pipelines/qc/checks.py:521:        out.append(chk("hook.day_label_loose", "D4", "the strict day-label read failed: look at the frame", False,
03-pipelines/qc/checks.py:525:    out.append(chk("ending.question", "D4", "the video ends on a real question (OCR of the last frame)", _fuzzy(end, question) >= 0.7 and question.endswith("?"),
03-pipelines/qc/checks.py:534:    return [chk("audio.loudness", "D5", "integrated loudness -14 LUFS +/- 1", i is not None and abs(i + 14.0) <= 1.0, f"{i} LUFS", "-14 +/- 1"),
03-pipelines/qc/checks.py:535:            chk("audio.true_peak", "D5", "true peak -1 dBTP or lower", tp is not None and tp <= -1.0, f"{tp} dBTP", "<= -1.0"),
03-pipelines/qc/checks.py:536:            chk("audio.lra", "D5", "loudness range reported", m.get("lra_lu") is not None, m.get("lra_lu"), "reported", level="info")]
03-pipelines/qc/checks.py:539:# ---- truth: the quiet-word check ---------------------------------------------------------------
03-pipelines/qc/checks.py:545:def quiet_words(cues: list[dict], hyp: list[dict], loud: list[float], *, decisions: list[dict] | None = None) -> dict:
03-pipelines/qc/checks.py:548:    A lost negation is a hard failure; any other lost word needs an editor decision."""
03-pipelines/qc/checks.py:552:    lost, misheard = [], []
03-pipelines/qc/checks.py:558:        (misheard if under > -34.0 else lost).append(item)
03-pipelines/qc/checks.py:560:    unresolved = [x for x in lost if (x["word"], round(x["s"], 2)) not in decided]
03-pipelines/qc/checks.py:561:    negs = [x for x in lost + misheard if x["negation"] and x in lost]
03-pipelines/qc/checks.py:562:    return {"lost": lost, "misheard": misheard, "lost_negations": negs, "unresolved": unresolved, "speech_ref_db": round(ref, 1)}
03-pipelines/qc/checks.py:596:    q = quiet_words(cues, hyp, loud, decisions=decisions)
03-pipelines/qc/checks.py:597:    out = [chk("truth.negation", "D6", "no negation lost from the speech (quiet-word check)", not q["lost_negations"],
03-pipelines/qc/checks.py:598:               f"{len(q['lost_negations'])} lost", "0", json.dumps(q["lost_negations"])),
03-pipelines/qc/checks.py:599:           chk("truth.quiet_words", "D6", "every caption word is audible; every lost content word has an editor decision", not q["unresolved"],
03-pipelines/qc/checks.py:600:               f"{len(q['lost'])} lost, {len(q['misheard'])} misheard by the transcript only", "0 unresolved", json.dumps(q["unresolved"]))]
03-pipelines/qc/checks.py:603:        out.append(chk("truth.removed_words", "D6", "every spoken word that is not on screen is recorded; none is a negation or an undecided content word",
03-pipelines/qc/checks.py:648:    out = [chk("rules.publish_scan", "D6", "rule 1: no module in cut/ or qc/ imports a network client or names a posting host", not scan["hits"] and scan["files"] > 0,
03-pipelines/qc/checks.py:650:           chk("rules.promise", "D6", "rule 2: no promise or banned phrase", not promise and not ocr_missing, f"{len(promise)} hits", "0", json.dumps(promise)[:300]),
03-pipelines/qc/checks.py:651:           chk("rules.price", "D6", "rule 3: no price shown", not price_hits and not ocr_missing, f"{len(price_hits)} hits", "0", json.dumps(price_hits)[:300]),
03-pipelines/qc/checks.py:652:           chk("rules.name", "D6", "rule 6: no withheld product name", not name_hits and not ocr_missing, f"{len(name_hits)} hits", "0", json.dumps(name_hits)[:300])]
03-pipelines/qc/checks.py:653:    out.append(chk("rules.other_business", "D6", "rule 4: Alex's other business never appears (name gate over text and frames; a person checks phone footage)",
03-pipelines/qc/checks.py:656:    out.append(chk("rules.consent", "D6", "rule 5: no client or tester material without written permission",
03-pipelines/qc/checks.py:660:    out.append(chk("rules.staged", "D6", "rule 9: nothing staged, nothing out of order",
03-pipelines/qc/checks.py:691:    out = [chk("sensitive.hits", "D6", "sensitive scan: zero unmasked hits", s["unmasked_hits"] == 0,
03-pipelines/qc/checks.py:693:           chk("sensitive.file", "D6", "the scan read this exact file (SHA-256)", s.get("video_sha256") == video_sha,
03-pipelines/qc/checks.py:695:           chk("sensitive.coverage", "D6", "every sampled frame was read by OCR (a failed read is a gap, not a pass)",
03-pipelines/qc/checks.py:697:           chk("sensitive.jev", "D6", "Jev image check ran on every frame it was asked to", bool(s["jev_ok"]) and s["jev_frames"] >= s.get("jev_expected", 0),
03-pipelines/qc/checks.py:700:        out.append(chk("sensitive.excerpts", "D6", "the original-footage excerpts in the pack were scanned and masked like the final", False,
03-pipelines/qc/checks.py:703:        out.append(chk("sensitive.excerpts", "D6", "the original-footage excerpts in the pack were scanned (full size, OCR and Jev) with no residual hit",
03-pipelines/qc/checks.py:708:    out.append(chk("sensitive.human_tick", "D6", "person ticked 'I looked for anything private' (verified through the gate ledger)", ok,
03-pipelines/doctor/cli.py:14:    parser.add_argument("--skip-golden", action="store_true", help="skip the render and diff (about 10 seconds)")
03-pipelines/send/PIPELINE.md:24:prints one receipt and a second `--execute` is refused.
03-pipelines/gate/carriers.py:34:    `zsvault` and the helpers need to run (HOME, locale, TMPDIR), a fixed PATH and the engine's quiet flags.
03-pipelines/script/lint.py:9:  S04 spoken hook is done in 2 seconds               S11 cut rules 2 to 7 (claims, price, Alex, testers, name, avatars)
03-pipelines/script/lint.py:28:FM_KEYS_REQUIRED = ("day", "date", "pillar", "format", "target_seconds", "event", "evidence", "ending_type", "ending_known")
03-pipelines/script/lint.py:174:def hook_seconds(first_line: str, rules: dict) -> float:
03-pipelines/script/lint.py:179:    return round(n / rules["speech_words_per_second"] + breaks * rules["sentence_pause_seconds"], 2)
03-pipelines/script/lint.py:302:        target = float(str(fm.get("target_seconds", "")).strip())
03-pipelines/script/lint.py:303:        if spec and not (spec["seconds"][0] <= target <= spec["seconds"][1]):
03-pipelines/script/lint.py:304:            F.append(Finding("S01", f"target_seconds {target:g} is outside {spec['seconds']} for format {fmt}"))
03-pipelines/script/lint.py:306:        F.append(Finding("S01", "`target_seconds` must be a number"))
03-pipelines/script/lint.py:329:        secs = hook_seconds(first_line, rules)
03-pipelines/script/lint.py:330:        stats["hook_seconds"] = secs
03-pipelines/script/lint.py:331:        if secs > rules["hook_max_seconds"]:
03-pipelines/script/lint.py:332:            F.append(Finding("S04", f"spoken hook takes about {secs} s ({len(words(first_line))} words); it must be done in {rules['hook_max_seconds']} s"))
03-pipelines/qc/PIPELINE.md:15:| 2 cuts | silencedetect, blackdetect, freezedetect, frame diffs | final, edl, words | cut in silence, dead air, black, freeze, repeat, a visible change every 4 s | qc-inspector | none |
03-pipelines/qc/PIPELINE.md:16:| 3 captions | whisper re-transcription, pixel worker | cues, final audio, frames | WER 2% or less, offset median 80 ms or less and p95 200 ms or less, safe zone, contrast, font | qc-inspector | none |
03-pipelines/qc/PIPELINE.md:19:| 6 truth | loudness curve per caption word | cues, hyp, curve | every caption word audible; lost negation is a hard fail | qc-inspector | an editor decides a lost content word |
03-pipelines/links/cli.py:33:    res["checked_at"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
03-pipelines/gate/envelope.py:45:    # Keep sub-second precision: two windows that differ only in the fraction are different bytes.
03-pipelines/gate/envelope.py:46:    spec = "microseconds" if dt.microsecond else "seconds"
03-pipelines/qc/pixels.py:6:region, and reports the text bounding box, the number of text rows, and the WCAG contrast of white text against the
03-pipelines/qc/pixels.py:69:                out.append({"t": t, "text_px": int(text.sum()), "bbox": None, "rows": 0, "bg_lum_p95": None, "contrast": None,
03-pipelines/qc/pixels.py:70:                            "fg_lum_p5": None, "contrast_white": None, "violet_px": 0})
03-pipelines/qc/pixels.py:86:                        "bg_lum_p95": round(p95, 4), "fg_lum_p5": round(fg, 4), "contrast": round((fg + 0.05) / (p95 + 0.05), 2),
03-pipelines/qc/pixels.py:87:                        "contrast_white": round(1.05 / (p95 + 0.05), 2), "violet_px": int(accent.sum())})
03-pipelines/handoff/PIPELINE.md:24:prints one receipt and a second `--execute` is refused.
03-pipelines/gate/core.py:5:for one approval row, and it consumes that approval in the same writer-lock hold so a second caller loses.
03-pipelines/_lib/data.py:45:    return datetime.now(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")
03-pipelines/_lib/data.py:298:        rehearsal). A second correction of an already-superseded row raises `StaleCorrection`; correct
03-pipelines/script/corpus.py:139:                        "text": (f"A second model (GPT-6.1 Sol) reviewed the first engine code. It found {int(m.group(1)) + int(m.group(2))} "
03-pipelines/ops/state.py:1:"""Per-job state: the slot watermark that makes a job idempotent and lets it catch up once.
03-pipelines/ops/state.py:6:a lost state file from `ok` end rows, so deleting the file loses nothing.
03-pipelines/ops/state.py:47:    return {"job": job, "watermark": None, "watermark_at": None, "last_success_at": None, "last_status": None,
03-pipelines/ops/state.py:86:    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
03-pipelines/ops/state.py:90:    state.update({"watermark": slot, "watermark_at": utc_iso(), "last_success_at": utc_iso(), "last_status": "ok",
03-pipelines/ops/state.py:124:    """Rebuild every dedup fact of a job from its completion rows: the watermark (newest slot key), the
03-pipelines/ops/state.py:132:        if slot and (st["watermark"] is None or slot > st["watermark"]):
03-pipelines/ops/state.py:133:            st["watermark"] = slot
03-pipelines/ops/state.py:139:    if st["watermark"] or seen:
03-pipelines/script/rules.json:6:    "short":  {"words": [55, 125],  "seconds": [20, 45], "doc": "20-45 s daily video"},
03-pipelines/script/rules.json:7:    "recap":  {"words": [170, 270], "seconds": [60, 100], "doc": "about 90 s weekly team recap"},
03-pipelines/script/rules.json:8:    "moment": {"words": [12, 45],   "seconds": [5, 15],  "doc": "5-15 s human moment"}
03-pipelines/script/rules.json:11:  "hook_max_seconds": 2.0,
03-pipelines/script/rules.json:12:  "speech_words_per_second": 3.0,
03-pipelines/script/rules.json:13:  "sentence_pause_seconds": 0.25,
03-pipelines/product/cli.py:114:    p = sub.add_parser("check", help="container, loudness, label, safe zones, v2 identity, planted-name and planted-price gate, fidelity, Jev")
03-pipelines/doctor/golden/index.html:6:#root{position:relative;width:1080px;height:1920px;font-family:Helvetica,Arial,sans-serif;color:#f4f1ea}
03-pipelines/doctor/golden/index.html:8:#t{position:absolute;left:60px;right:140px;top:820px;font-size:120px;font-weight:800;line-height:1.05;opacity:0}
03-pipelines/doctor/golden/index.html:9:#s{position:absolute;left:60px;top:1200px;font-size:56px;font-weight:600;opacity:.8}
03-pipelines/verify/astra.py:35:    "video-a": ["D1", "D2", "D3", "D4", "D5"],
03-pipelines/verify/astra.py:36:    "video-b": ["D6", "D7", "D8", "HG6", "HG7"],
03-pipelines/email/preflight.py:258:    return {"domain": domain, "kind": kind, "checked_at": (now or datetime.now(timezone.utc)).isoformat(timespec="seconds").replace("+00:00", "Z"),
03-pipelines/gate/ledger.py:33:    return dt.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
03-pipelines/gate/ledger.py:114:    """The review card that humans reply to. One card per digest; a second card for another digest on the same
03-pipelines/gate/ledger.py:374:            problems.append(f"audit row {r['id']}: second receipt for approval {ap} (first {seen[ap]})")
03-pipelines/cut/takes.py:66:                # unequal block: keep the best same-length prefix as equal-ish only when letters agree, the rest is lost/extra
03-pipelines/cut/takes.py:177:        prompt = ("You are the editor of a 25-second vertical founder video. For each script line pick ONE take. "
03-pipelines/ops/cli.py:1:"""engine ops: the nine scheduled jobs (launchd), their slot and watermark logic, and the failure alert."""
03-pipelines/ops/cli.py:34:             "quiet_check": j.quiet, "steps": [" ".join(["engine", *s.argv]) for s in j.steps], "summary": j.summary}
03-pipelines/ops/cli.py:50:        p = slots.plan_catch_up(j, now, s.get("watermark")) if j.kind != "watch" else {"action": "watch"}
03-pipelines/ops/cli.py:52:        rows.append({"job": j.name, "watermark": s.get("watermark"), "plan": p, "next_slot": nxt.isoformat() if nxt else None})
03-pipelines/ops/cli.py:126:                     "points_at_this_root": points_here, "launchd": info, "watermark": s.get("watermark"),
03-pipelines/ops/cli.py:135:                  f"watermark={r['watermark']} last_ok={r['last_success_at']} next={r['next_slot']}")
03-pipelines/ops/cli.py:167:    p.add_argument("--dry-run", action="store_true", help="write runs rows, run no child, leave the watermark alone")
03-pipelines/ops/cli.py:181:    p.add_argument("--no-baseline", action="store_true", help="do not seed the watermark (a catch-up run may fire at once)")
03-pipelines/ops/cli.py:188:    p = sub.add_parser("status", help="loaded, lint, watermark and next slot per job; exit 1 if any is not loaded")
03-pipelines/learn/experiments.py:10:# The metric each variable is judged on: the one the variable acts on first. A first frame or hook decides the 3-second
03-pipelines/learn/experiments.py:14:METRIC_LABEL = {"three_sec_hold": "3-second-hold lift", "avg_watch_s": "average-watch lift"}
03-pipelines/learn/experiments.py:22:def design(contrasts: list[dict], now, *, week: str, fallback_note: str | None = None) -> dict:
03-pipelines/learn/experiments.py:23:    """contrasts: [{"field", "winner", "loser", "n_winner", "n_loser"}]. Returns the experiment as a plain dict."""
03-pipelines/learn/experiments.py:26:        pick = next((c for c in contrasts if c["field"] == f), None)
03-pipelines/learn/experiments.py:33:    else:                                           # no clean contrast yet: test the one field that is a script-level enum
03-pipelines/script/pipeline.py:293:                s = float(it.get("target_seconds"))
03-pipelines/script/pipeline.py:294:                if not fmt["seconds"][0] <= s <= fmt["seconds"][1]:
03-pipelines/script/pipeline.py:295:                    p.append(f"day {d}: target_seconds {s} is outside {fmt['seconds']} for {it.get('format')}")
03-pipelines/script/pipeline.py:297:                p.append(f"day {d}: target_seconds is not a number")
03-pipelines/script/pipeline.py:451:            "format": item["format"], "target_seconds": int(float(item["target_seconds"])), "event": event["event_id"],
03-pipelines/script/pipeline.py:466:        ("FORMAT", f"{item['format']}, target {item['target_seconds']} seconds. Spoken script length: {fm['words'][0]} to {fm['words'][1]} words in "
03-pipelines/script/pipeline.py:520:                   "would not follow in 3 seconds. Return the same JSON shape.\n\n"
03-pipelines/script/pipeline.py:725:        lines.append(f"- Day {d} ({it['format']}, {it['target_seconds']} s): {finals[d]['sections']['onscreen_hook']}")
03-pipelines/product/capture.py:238:           "seconds": round(time.time() - t0, 1), "receipts": receipts, "failed_receipts": bad}
03-pipelines/product/capture.py:302:    """`hyperframes capture` on the real page: design tokens, fonts, a full-page plate, assets. It is the reference
03-pipelines/cut/sensitive.py:5:filled box over the footage for that half second); a Jev-only hit has no box, so it stays unmasked until a person looks.
03-pipelines/cut/sensitive.py:25:MERGE_GAP = 1.0          # seconds: sensitive text that comes back within this gap is one stretch
03-pipelines/cut/sensitive.py:169:    """Boxes to fill, one per OCR hit: the line's box with padding, for the half second around the frame."""
03-pipelines/cut/sensitive.py:205:                     f"color=black:t=fill:enable='between(t,{m['t0']},{m['t1']})'" for m in masks)
03-pipelines/cut/sensitive.py:246:def finish(first: dict, second: dict, masks: list[dict]) -> dict:
03-pipelines/cut/sensitive.py:247:    """redactions.json. The first pass's hits count as masked when the second pass, run on the masked footage, no longer
03-pipelines/cut/sensitive.py:248:    finds them (same kind, same place). Whatever the second pass still finds is unmasked."""
03-pipelines/cut/sensitive.py:249:    doc = dict(second)
03-pipelines/cut/sensitive.py:250:    still = {(h["kind"], tuple(h["bbox"] or ())) for h in second["hits"]}
03-pipelines/cut/sensitive.py:260:    doc["unmasked_hits"] = second["unmasked_hits"] + sum(1 for h in first_hits if h["status"] == "unmasked" and not second["hits"])
03-pipelines/doctor/checks.py:99:                            "--workers", "1", "--quiet", "-o", str(fresh), str(proj)],
03-pipelines/doctor/checks.py:115:                duration=rep.get("duration"), seconds=round(time.monotonic() - t0, 1),
03-pipelines/verify/checklib.py:85:    """Run an ffmpeg detection filter (blackdetect, freezedetect, silencedetect) and return the matching lines."""
03-pipelines/verify/checklib.py:88:    flag = "-vf" if filt.split("=")[0] in ("blackdetect", "freezedetect") else "-af"
03-pipelines/verify/checklib.py:106:    """Entries of a qc.json whose rubric code is in `rubrics` (D1..D6)."""
03-pipelines/ops/jobs.py:8:`models`: True when a real run of the step may call a model. A quiet scan never reaches such a step.
03-pipelines/ops/jobs.py:22:    needs_work: bool = False      # skipped on a quiet scan (only reached when the quiet check finds work)
03-pipelines/ops/jobs.py:42:    quiet: str | None = None      # name of the quiet check in runner.QUIET_CHECKS
03-pipelines/ops/jobs.py:66:    Job("cut", "watch", "P4 on a file drop in assets/raw/", watch_path="assets/raw", settle_s=60, quiet="new_files",
03-pipelines/ops/jobs.py:70:        quiet="inbox_unchanged",
03-pipelines/_lib/__init__.py:17:  runlog       runs rows, slot-date idempotency, watermark
03-pipelines/learn/dashboard.py:4:target prompts come first; content learning from live posts second; the rehearsal view third, in its own labelled
03-pipelines/learn/dashboard.py:99:def _font_css(root: Path) -> str:
03-pipelines/learn/dashboard.py:100:    fonts = root / "05-brand" / "fonts"
03-pipelines/learn/dashboard.py:104:        b = base64.b64encode((fonts / f).read_bytes()).decode()
03-pipelines/learn/dashboard.py:105:        out.append(f'@font-face{{font-family:"{fam}";font-style:{style};font-weight:{weight};font-display:swap;'
03-pipelines/learn/dashboard.py:106:                   f'src:url(data:font/woff2;base64,{b}) format("woff2")}}')
03-pipelines/learn/dashboard.py:181:    rc("reh_hold_na", "Reads with no 3-second hold (unavailable)", sum(1 for r in reh_m if (r.get("data") or {}).get("status") == "ok" and r.get("three_sec_hold") is None),
03-pipelines/learn/dashboard.py:194:    spans["reh_hold_ig"] = F.add("reh_hold7d_instagram_mean", "instagram: mean 3-second hold at 7d", "rehearsal", sum(hv) / len(hv) if hv else None, "f3", store="rehearsal",
03-pipelines/learn/dashboard.py:276:        rows.append(f'<tr><td>{_e(e["label"])}<div class="mono muted" style="font-size:11px">{_e(p.id)}</div></td>{states}'
03-pipelines/learn/dashboard.py:281:          f'<div class="kpi"><div class="k">Judge calibration</div><div class="v" style="font-size:24px">{"tuned" if facts["calibration"]["tuned"] else "not tuned"}</div></div></div>')
03-pipelines/learn/dashboard.py:339:    page = (tpl.replace("/*__FONTS__*/", _font_css(root)).replace("__TITLE__", "Weekly measures")
03-pipelines/cut/rehearsal_script.py:5:with chatter, long pauses, a filler and one quiet negation. A synthetic voice (macOS `say`) reads it. The
03-pipelines/cut/rehearsal_script.py:46:def quiet_not(rate):
03-pipelines/cut/rehearsal_script.py:47:    """L2 with a quiet 'not': a real word spoken 16 dB under its neighbours."""
03-pipelines/cut/rehearsal_script.py:59:    T("L2-t1", "L2", quiet_not(150), "complete, slow, flat; quiet negation", 4.0),
03-pipelines/cut/rehearsal_script.py:61:    T("L2-t3", "L2", quiet_not(180), "complete and energetic; quiet negation", 5.5),
03-pipelines/ops/slots.py:5:watermark (the last slot it finished). Everything between them is "missed" and is closed, not replayed:
03-pipelines/ops/slots.py:81:def plan_catch_up(job: Job, now: datetime, watermark: str | None) -> dict:
03-pipelines/ops/slots.py:86:      done     the newest due slot is at or before the watermark (nothing to repeat)
03-pipelines/ops/slots.py:87:      run      the newest due slot is newer than the watermark and within the catch-up window
03-pipelines/ops/slots.py:88:      expired  the newest due slot is newer than the watermark but older than the window: close it unrun
03-pipelines/ops/slots.py:89:    `missed` lists the due slots after the watermark that are older than the one chosen."""
03-pipelines/ops/slots.py:90:    wm = parse_slot(job, watermark) if watermark else None
03-pipelines/ops/slots.py:97:    age_h = (now - newest).total_seconds() / 3600
03-pipelines/cut/seeded.py:1:"""Proof that the gates catch what they exist to catch (P06 done_when, rubric D6 and D8).
03-pipelines/cut/seeded.py:3:    run_all()         four seeded faults, each run through the real check: a lost negation in the audio, a spoken negation
03-pipelines/cut/seeded.py:57:    r = cm.sh(["uv", "run", "--no-project", "--python", "3.12", "--quiet", "--with", "pillow", "python", str(PLANT), str(dst), text,
03-pipelines/cut/seeded.py:70:# ---- (a) lost negation ---------------------------------------------------------------------------
03-pipelines/cut/seeded.py:72:    """A crude noise gate over the part [lo_s, hi_s]: any run of at least `min_run` seconds whose 10 ms level is more than
03-pipelines/cut/seeded.py:73:    `below_ref` dB under the loud end of the speech goes to digital silence. This is what a careless gate or a loudness
03-pipelines/cut/seeded.py:74:    pass does to a quiet 'not'. Returns (new samples, the (s, e) spans removed)."""
03-pipelines/cut/seeded.py:122:        checks, quiet = ck.truth(seg_cues, hyp, loud)
03-pipelines/cut/seeded.py:125:                     "quiet_words_pass": checks[1]["pass"], "lost": [x["word"] for x in quiet["lost"]],
03-pipelines/cut/seeded.py:131:    return {"id": "negation", "title": "a negation lost from the audio ('not' cut by a noise gate) must fail QC",
03-pipelines/cut/seeded.py:134:                       "real caption cues with the production quiet-word check"),
03-pipelines/cut/seeded.py:136:            "words_silenced_by_the_gate": damaged, "clean_control": res["clean"], "gated": res["gated"], "caught": caught}
03-pipelines/cut/seeded.py:174:    masked_clip, first, masks, second = sens.mask_loop(planted, sc, sc / "planted-secret-masked.mp4", use_jev=True)
03-pipelines/cut/seeded.py:175:    fin = sens.finish(first, second, masks)
03-pipelines/cut/seeded.py:188:    caught = bool(first["hits"]) and all(t0 - 0.5 <= t <= t1 + 0.5 for t in hit_times) and not control["hits"] and second["unmasked_hits"] == 0 \
03-pipelines/cut/seeded.py:189:        and fin["masked_hits"] >= 1 and fin["unmasked_hits"] == 0 and covered and second.get("dense_frames", 0) > 0
03-pipelines/cut/seeded.py:197:            "masks": masks, "mask_covers_planted_window": covered, "rescan_dense_frames": second.get("dense_frames", 0),
03-pipelines/cut/seeded.py:198:            "second_pass_hits": len(second["hits"]), "masked_hits": fin["masked_hits"], "unmasked_hits": fin["unmasked_hits"],
03-pipelines/cut/seeded.py:269:        r["seconds"] = round(time.monotonic() - t0, 1)
03-pipelines/cut/seeded.py:281:        out.append(f"  [{'CAUGHT' if t['caught'] else 'MISSED'}] {t['id']:9s} {t.get('title', t.get('error', ''))}  ({t['seconds']} s)")
03-pipelines/cut/seeded.py:283:            out.append(f"      removed by the gate: {t['words_silenced_by_the_gate']}; clean control negation check pass="
03-pipelines/cut/seeded.py:365:    doc = {"schema": "recovery-test-v1", "day": int(day), "version": n, "ok": ok, "after_kill": state_after_kill,
03-pipelines/cut/seeded.py:366:           "replay": {"exit": p2.returncode, "seconds": replay_s, "files_in_out_dir": files, "partials_left": partials,
03-pipelines/cut/seeded.py:371:    atomic.atomic_write_json(cm.day_out_dir(day, root) / "recovery-test.json", {k: v for k, v in doc.items() if k != "log"})
03-pipelines/cut/seeded.py:381:    iso = lambda d: d.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")        # noqa: E731
03-pipelines/cut/seeded.py:401:    with tempfile.TemporaryDirectory(prefix="approval-demo-") as t:
03-pipelines/cut/seeded.py:455:    doc = {"schema": "approval-demo-v1", "day": int(day), "store": "throwaway rehearsal store (a temp folder, deleted after the run); nothing live is touched",
03-pipelines/cut/seeded.py:461:    atomic.atomic_write_json(cm.day_out_dir(day, root) / "approval-demo.json", doc)
03-pipelines/email/sendflow.py:29:    return dt.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
03-pipelines/ops/runner.py:4:  * Idempotent: the slot is finished once its watermark is saved; a repeat trigger exits 0 and does nothing.
03-pipelines/ops/runner.py:8:  * A quiet scan makes no model call: steps that need work are skipped when the quiet check finds none.
03-pipelines/ops/runner.py:9:  * `--dry-run` writes rows (data.dry_run) and never touches the watermark; a repeat for the same slot
03-pipelines/ops/runner.py:11:    `[drill]`, and never touches the watermark.
03-pipelines/ops/runner.py:44:    action: str                   # ran | done | idle | expired | busy | quiet | dry_run | already_dry | drill | not_built
03-pipelines/ops/runner.py:51:# ---- quiet checks ----------------------------------------------------------------------------
03-pipelines/ops/runner.py:82:def quiet_check(root: Path, job: Job, state: dict) -> tuple[bool, dict]:
03-pipelines/ops/runner.py:84:    if job.quiet == "inbox_unchanged":
03-pipelines/ops/runner.py:86:        quiet = h in ("absent", "empty") or h == state.get("inbox_hash")
03-pipelines/ops/runner.py:87:        return quiet, {"inbox_hash": h}
03-pipelines/ops/runner.py:88:    if job.quiet == "new_files":
03-pipelines/ops/runner.py:247:    and the state save, or a deleted state file, then loses nothing: the watermark, the watched-file `seen`
03-pipelines/ops/runner.py:252:    rw, sw = rebuilt.get("watermark"), state.get("watermark")
03-pipelines/ops/runner.py:254:        new["watermark"] = rw
03-pipelines/ops/runner.py:274:    """(plan, extra info). `manual` (dry run, drill, --slot) skips the watermark comparison."""
03-pipelines/ops/runner.py:291:    return slots.plan_catch_up(job, now, state.get("watermark")), {}
03-pipelines/ops/runner.py:295:    """Identity of a step's input: its argv and, for a step that works on fresh input, what the quiet check saw."""
03-pipelines/ops/runner.py:323:        return Outcome(job.name, action, "idle", slot_key, detail={"watermark": state.get("watermark")})
03-pipelines/ops/runner.py:336:    quiet, qinfo = quiet_check(root, job, state)
03-pipelines/ops/runner.py:341:                   if done.get(i) != inputs[i] and not (sp.needs_work and quiet)]
03-pipelines/ops/runner.py:366:        elif step.needs_work and quiet:
03-pipelines/ops/runner.py:367:            entry["status"] = "quiet_skip"
03-pipelines/ops/runner.py:404:            "quiet": bool(quiet and not progressed and not failed)}
03-pipelines/ops/runner.py:436:        if job.quiet == "inbox_unchanged" and "inbox_hash" in qinfo and (progressed or quiet):
03-pipelines/ops/runner.py:451:    return Outcome(job.name, "quiet" if data["quiet"] else "ran", status, slot_key, detail={"steps": steps_report, "model_calls": delta})
03-pipelines/ops/runner.py:456:    """Set the watermark to the newest slot already due, so installing a job never replays the past.
03-pipelines/ops/runner.py:457:    A completion row records it, so a lost state file restores the baseline too."""
03-pipelines/ops/runner.py:471:            slot = state["watermark"] = slots.slot_key(job, due[-1])
03-pipelines/ops/runner.py:472:        if job.quiet == "inbox_unchanged":
03-pipelines/script/cutsheet.py:64:    """front: day, date, pillar, format, target_seconds, event, evidence (list of str), ending_type, ending_known."""
03-pipelines/script/cutsheet.py:66:    for k in ("day", "date", "pillar", "format", "target_seconds", "event"):
03-pipelines/ops/plist.py:8:and `RunAtLoad` runs every job at login. The runner then compares the slot with its watermark, so a job that
03-pipelines/learn/review.py:46:def contrasts(win: dict, los: dict) -> list[dict]:
03-pipelines/learn/review.py:106:                    "because": f"All {win['n']} winners share it; there is no loser to contrast it with yet.",
03-pipelines/learn/review.py:122:                    "because": f"{dq['unavailable_cells']} hold or watch cells are unavailable: TikTok CSV and YouTube Analytics have no 3-second-hold field.",
03-pipelines/learn/review.py:147:    cons = contrasts(win, los)
03-pipelines/learn/review.py:158:             "no_lift": by["unavailable"], "shared_winners": win, "shared_losers": los, "contrasts": cons,
03-pipelines/learn/review.py:210:             f"and needs at least {f['thresholds']['min_baseline']} of them. Winner: lift {f['thresholds']['win_at']} or more on 3-second hold or average watch. "
03-pipelines/learn/review.py:233:    if f["contrasts"]:
03-pipelines/learn/review.py:234:        L.append("Fields that separate them: " + "; ".join(f"{c['field']}: winners {c['winner']}, losers {c['loser']}" for c in f["contrasts"]) + ".")
03-pipelines/cut/draw_worker.py:20:LINE_GAP = 0.11     # at most ~9 lines a second: a replay speed a person can read, not the real arrival rate
03-pipelines/cut/draw_worker.py:95:        d.text((X0 + 40, 30), f"REC  {int(t // 60):02d}:{t % 60:04.1f}   internal_rehearsal", font=fs, fill=(190, 190, 198))
03-pipelines/cut/draw_worker.py:99:            d.text((X0, y), text, font=fb if kind == "cmd" else f, fill=COL[kind if kind in COL else "out"])
03-pipelines/cut/draw_worker.py:102:        d.text((X0, y), typing + cur, font=fb, fill=COL["cmd"])
03-pipelines/ops/PIPELINE.md:15:    bin/engine ops status [--json]                   # loaded, lint, watermark, next slot; exit 1 if one is not loaded
03-pipelines/ops/PIPELINE.md:36:| 1 lock | `ops/state.py job_lock` | job name | one run per job at a time; a second exits 0 `busy` | engine | none |
03-pipelines/ops/PIPELINE.md:37:| 2 slot | `ops/slots.py plan_catch_up` | now, watermark | `run` the newest due slot, `done`, `idle` or `expired` | engine | none |
03-pipelines/ops/PIPELINE.md:38:| 3 quiet | `ops/runner.py quiet_check` | `data/inbox.txt` hash, `assets/raw/` listing | steps that need work are skipped when there is none; no model call | engine | none |
03-pipelines/ops/PIPELINE.md:41:| 6 close | `ops/state.py mark_success` | slot | watermark moves to the slot; older slots are `missed` | engine | none |
03-pipelines/ops/PIPELINE.md:47:- Idempotent: the watermark (state file, rebuilt from `ok` rows of the `runs` table if lost) closes a slot.
03-pipelines/ops/PIPELINE.md:51:- A pipeline with no `cli.py` yet is `not_built`: skipped, no alert, watermark stays open.
03-pipelines/ops/PIPELINE.md:52:- `--dry-run` writes `runs` rows with `data.dry_run` and never moves the watermark. `--force-fail` is a drill:
03-pipelines/ops/PIPELINE.md:53:  it posts a `[drill]` alert and never moves the watermark.
03-pipelines/ops/PIPELINE.md:62:- Installing seeds the watermark to the newest slot already due, so a new install never replays the past.
03-pipelines/ops/PIPELINE.md:69:`bin/engine ops status` shows all nine loaded; `bin/engine ops run week --dry-run` writes rows and a second
03-pipelines/email/proof.py:197:            "at": now.isoformat(timespec="seconds"),
03-pipelines/cut/tests/test_review_fixes.py:52:        o = run.parse_note("decide L3-t2: basically : an aside; restore the word at 00:12")
03-pipelines/cut/tests/test_review_fixes.py:163:    def test_second_process_waits_for_the_first(self):
03-pipelines/cut/tests/test_review_fixes.py:177:            self.assertGreater(waited, 0.8, "the second process did not wait for the lock")
03-pipelines/script/cli.py:65:                  f"hook_words={s.get('hook_words')} hook_s={s.get('hook_seconds')} ending={s.get('ending_type')}")
03-pipelines/script/cli.py:110:target_seconds: 30
03-pipelines/ops/tests/test_ops.py:1:"""engine ops: slot maths, catch-up once, idempotent reruns, quiet scans, failure alert, plist rendering."""
03-pipelines/ops/tests/test_ops.py:114:        self.assertEqual(state.load(self.root, "measure")["watermark"], "2026-11-23")
03-pipelines/ops/tests/test_ops.py:124:        state.save(self.root, "brief", {**state.blank("brief"), "watermark": "2026-11-19"})
03-pipelines/ops/tests/test_ops.py:129:        self.assertEqual((s["watermark"], s["missed"]), ("2026-11-23", ["2026-11-20", "2026-11-21", "2026-11-22"]))
03-pipelines/ops/tests/test_ops.py:134:        state.save(self.root, "brief", {**state.blank("brief"), "watermark": "2026-11-22"})
03-pipelines/ops/tests/test_ops.py:138:        self.assertEqual(state.load(self.root, "brief")["watermark"], "2026-11-23")
03-pipelines/ops/tests/test_ops.py:155:        self.assertIsNone(state.load(self.root, "measure")["watermark"])
03-pipelines/ops/tests/test_ops.py:166:    def test_drill_alerts_tagged_and_never_moves_the_watermark(self):
03-pipelines/ops/tests/test_ops.py:171:        self.assertIsNone(state.load(self.root, "week")["watermark"])
03-pipelines/ops/tests/test_ops.py:181:        self.assertIsNone(state.load(self.root, "week")["watermark"])
03-pipelines/ops/tests/test_ops.py:188:    def test_pipeline_not_built_is_skipped_quietly_and_retried_later(self):
03-pipelines/ops/tests/test_ops.py:194:        self.assertIsNone(state.load(self.root, "measure")["watermark"])
03-pipelines/ops/tests/test_ops.py:198:    def test_lost_state_file_is_rebuilt_from_the_runs_table(self):
03-pipelines/ops/tests/test_ops.py:205:    def test_a_second_process_on_the_same_job_backs_off(self):
03-pipelines/ops/tests/test_ops.py:228:    def test_quiet_inbox_runs_no_model_step(self):
03-pipelines/ops/tests/test_ops.py:235:        self.assertEqual([s["status"] for s in end["data"]["steps"]], ["ok", "quiet_skip"])
03-pipelines/ops/tests/test_ops.py:241:        self.go("inbox", "2026-11-23T09:30")                   # same text again: quiet
03-pipelines/ops/tests/test_ops.py:279:        self.assertEqual(state.load(self.root, "week")["watermark"], "2026-11-23")
03-pipelines/ops/tests/test_ops.py:352:        self.assertIsNone(state.load(self.root, "week")["watermark"])             # the slot is NOT closed
03-pipelines/ops/tests/test_ops.py:360:        self.assertEqual(state.load(self.root, "week")["watermark"], "2026-11-23")
03-pipelines/ops/tests/test_ops.py:380:        # older watermark (not missing): reconcile still lifts it from the durable rows
03-pipelines/ops/tests/test_ops.py:381:        state.save(self.root, "measure", {**state.blank("measure"), "watermark": "2026-11-22"})
03-pipelines/ops/tests/test_ops.py:401:        self.assertEqual(self.calls()[-1], "gate ingest")                         # the same text stays quiet
03-pipelines/ops/tests/test_ops.py:404:    def test_install_baseline_survives_a_lost_state_file(self):
03-pipelines/_lib/tests/test_review_fixes.py:365:    def test_second_correction_of_the_same_row_is_refused(self):
03-pipelines/product/tests/test_gates.py:536:    """WARN 2: a font, template or renderer change, or a different length, can never be a cache hit."""
03-pipelines/product/tests/test_gates.py:538:    def make_root(self, base: Path, font: bytes, template: bytes) -> Path:
03-pipelines/product/tests/test_gates.py:540:        (base / plan.FONTS_REL / "a.woff2").write_bytes(font)
03-pipelines/product/tests/test_gates.py:545:    def test_render_deps_follow_font_template_and_renderer_bytes(self):
03-pipelines/product/tests/test_gates.py:547:            a = self.make_root(Path(t) / "a", b"font-1", b"tpl-1")
03-pipelines/product/tests/test_gates.py:548:            b = self.make_root(Path(t) / "b", b"font-2", b"tpl-1")
03-pipelines/product/tests/test_gates.py:549:            c = self.make_root(Path(t) / "c", b"font-1", b"tpl-2")
03-pipelines/product/tests/test_gates.py:550:            d = self.make_root(Path(t) / "d", b"font-1", b"tpl-1")
03-pipelines/email/cli.py:335:        "checked_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
03-pipelines/judge/runs.py:424:    pack that was edited, lost its ballots or no longer verifies counts as a failure."""
03-pipelines/cut/common.py:123:    """Word list [{w, s, e, p}] in seconds from whisper-cli large-v3-turbo (DTW token timestamps, one word each)."""
03-pipelines/cut/common.py:155:    """Step 4: clamp word ends with silencedetect. A word never ends inside a silence and never starts inside one:
03-pipelines/cut/common.py:156:    its end is pulled back to the silence start, its start pushed on to the silence end."""
03-pipelines/cut/common.py:169:# ---- silence --------------------------------------------------------------------------------
03-pipelines/cut/common.py:170:def silences(path: Path, *, noise_db: float = -38.0, min_d: float = 0.12) -> list[tuple[float, float]]:
03-pipelines/cut/common.py:172:            f"silencedetect=noise={noise_db}dB:d={min_d}", "-f", "null", "-"], timeout=600)
03-pipelines/cut/common.py:175:        m = re.search(r"silence_start: (-?[\d.]+)", line)
03-pipelines/cut/common.py:178:        m = re.search(r"silence_end: ([\d.]+)", line)
03-pipelines/script/tests/test_script_hook_filters.py:77:        front = {"day": 1, "date": "2026-11-23", "pillar": "story", "format": "short", "target_seconds": 30, "event": "evt_1",
03-pipelines/digest/tests/test_digest_build.py:122:                                claude_runner=claude_stub, fonts_dir=d / "nofonts", **kw)
03-pipelines/digest/tests/test_digest_build.py:164:            cfg = build.BuildConfig(out_dir=d / "out", now=NOW, rehearsal=True, skip_models=True, fonts_dir=d / "nofonts")
03-pipelines/digest/tests/test_digest_build.py:253:                                    fonts_dir=d / "nofonts")
03-pipelines/digest/tests/test_digest_build.py:268:            cfg = build.BuildConfig(out_dir=d / "out", now=NOW, rehearsal=True, skip_models=True, fonts_dir=d / "nofonts")
03-pipelines/digest/tests/test_digest_build.py:295:            cfg = build.BuildConfig(out_dir=d / "out", now=NOW, rehearsal=True, jev_runner=jev_stub, claude_runner=claude_stub, fonts_dir=d / "nofonts")
03-pipelines/digest/tests/test_digest_build.py:323:            cfg = build.BuildConfig(out_dir=d / "out", now=NOW, rehearsal=True, jev_runner=jev_stub, claude_runner=claude_stub, fonts_dir=d / "nofonts")
03-pipelines/digest/tests/test_digest_build.py:332:                                     claude_runner=claude_stub, fonts_dir=d / "nofonts")
03-pipelines/verify/tests/test_verify.py:113:            self.ok[r.id].update({"code_gate": {"ok": True, "reason": "", "check_sha256": "a" * 64}, "command": "c", "check_file": "f.py", "seconds": 0, "actor": "a",
03-pipelines/cut/tests/test_core.py:17:def curve(spans: list[tuple[float, float]], total: float, loud=-20.0, quiet=-80.0) -> list[float]:
03-pipelines/cut/tests/test_core.py:18:    """A 10 ms loudness curve: `loud` dB inside each span, silence outside."""
03-pipelines/cut/tests/test_core.py:19:    lv = [quiet] * int(total / HOP)
03-pipelines/cut/tests/test_core.py:57:    def test_filler_removed_and_cut_sits_in_silence(self):
03-pipelines/cut/tests/test_core.py:61:            self.assertTrue(c["in_silence"], c)
03-pipelines/cut/tests/test_core.py:130:        self.assertEqual(run.parse_note("restore the word at 00:12")["restore_at"], [12])
03-pipelines/cut/tests/test_core.py:131:        self.assertEqual(run.parse_note("please restore the word at 1:05")["restore_at"], [65])
03-pipelines/cut/tests/test_core.py:216:    def test_finish_marks_masked_only_when_second_pass_is_clean(self):
03-pipelines/_lib/tests/test_data.py:23:    def test_two_processes_no_lost_or_torn_row(self):
03-pipelines/_lib/tests/test_data.py:33:        self.assertEqual(len(lines), 2 * n, "a row was lost")
03-pipelines/product/tests/test_product.py:50:    def test_foreign_watermark_tag_fails(self):
03-pipelines/product/tests/test_product.py:53:        self.assertFalse(by_id(checks.container_checks("16x9", p))["16x9.watermark"]["pass"])
03-pipelines/email/rules.py:59:TAG_RE = re.compile(r"</?\s*(?:html|body|div|span|p|br|a|img|table|tr|td|b|i|u|strong|em|font|style|script|center|h[1-6])\b[^>]*>", re.I)
03-pipelines/judge/panel.py:212:        lines.append("Each item is a set of still frames in time order, with a timeline in seconds (null = a "
03-pipelines/judge/panel.py:231:                     "or a time in seconds such as \"t=12s\" when the item lists times. A single still has no time: "
03-pipelines/judge/panel.py:234:        lines.append("  Video: a time in seconds such as \"12.5s\" or \"0:12\", inside the clip.")
03-pipelines/judge/panel.py:239:             "frames": "<integer frame number, frame file, or t=<seconds>s>",
03-pipelines/judge/panel.py:240:             "video": "<seconds, e.g. 12.5s>"}
03-pipelines/judge/panel.py:242:    lines += ["", "ANSWER FORMAT", "Reply with one JSON object and nothing else, no code fence, in this shape:",
03-pipelines/learn/spotcheck.py:5:a second time from the SQLite rows with its own code (same rule, written again: median of the trailing 10
03-pipelines/digest/tests/test_digest_choose.py:126:        good = self.idea("We lost a whole day", "story", None)
03-pipelines/digest/tests/test_digest_choose.py:130:                self.idea("We lost a whole day", "build", None), self.idea("No footage", "build", None, needs_footage="")]
03-pipelines/digest/tests/test_digest_choose.py:132:        self.assertEqual([i["hook"] for i in ok], ["We lost a whole day"])
03-pipelines/verify/decisions.py:8:  external      a record whose own pipeline holds the carrier (E2 claims tick, C1 watchlist, D6 tick, B3 gate approval);
03-pipelines/verify/decisions.py:52:    {"id": "D8-timed-review", "rubric": ["D8"], "who": ["devin", "alex", "meagan"],
03-pipelines/verify/decisions.py:53:     "what": "A person who did not build the pack finds the proof shot, the rights line and both captions in review.html in 90 seconds or less, timed by a second person.",
03-pipelines/verify/decisions.py:61:    {"id": "I3-video-second", "rubric": ["I3"], "who": ["alex", "meagan"],
03-pipelines/verify/decisions.py:80:    {"id": "D6-private-tick", "rubric": ["D6"], "carrier": "gate ledger via qc/tick.py verify_tick",
03-pipelines/email/tests/test_email_send.py:154:            # idempotent: adding twice does not write a second row
03-pipelines/cut/cli.py:119:    p.add_argument("--note", required=True, help="e.g. 'restore the word at 00:12', 'use L3-t2', 'hook: <text>'")
03-pipelines/cut/cli.py:145:    p = sub.add_parser("seeded", help="seeded tests: lost negation, planted secret frame, planted product name must be caught")
03-pipelines/cut/cli.py:154:    p = sub.add_parser("approval-demo", help="show that an approval of v1 fails on v2 (rehearsal gate store)")
03-pipelines/script/tests/test_script_pipeline.py:26:FACTS.append({"id": "E01", "kind": "engine-review", "date": "2026-11-19", "zab": "ZAB-68", "text": "A second model reviewed the first engine code.",
03-pipelines/script/tests/test_script_pipeline.py:95:                          "target_seconds": 90 if recap else 30, "ending_type": "stakes", "ending_known": not (d == 1 or recap),
03-pipelines/script/tests/test_script_pipeline.py:144:        verbs = ["wrote it down", "argued all night", "still disagree", "changed the plan", "lost the vote", "kept the whiteboard", "skipped lunch"]
03-pipelines/script/tests/test_script_pipeline.py:186:        shutil.copytree(REAL_ROOT / "05-brand", self.root / "05-brand", ignore=shutil.ignore_patterns("fonts", "references"))
03-pipelines/script/tests/test_script_pipeline.py:434:    def test_the_second_week_uses_fresh_events_and_its_own_folder(self):
03-pipelines/script/tests/test_script_pipeline.py:472:        base = {"day": d, "event": d - 65 if d >= 65 else 0, "pillar": pillar, "format": "short", "target_seconds": 30, "ending_type": "stakes",
03-pipelines/learn/tests/test_learn.py:228:        clean = '<a href="#x">a</a><style>@font-face{src:url(data:font/woff2;base64,AAAA//wB)}</style><svg xmlns="http://www.w3.org/2000/svg"></svg>'
03-pipelines/cut/render.py:131:    r = cm.sh(["uv", "run", "--no-project", "--python", "3.12", "--quiet", "--with", "pillow", "--with", "numpy",
03-pipelines/cut/render.py:132:               "--with", "fonttools", "--with", "brotli", "python", str(build), "build", "--plan", str(plan_path),
03-pipelines/cut/render.py:239:               "--max-bitrate", "12M", "--quiet"], timeout=timeout)
03-pipelines/verify/index.py:72:    """The digest the Astra scorecard and the HG8 second pass compare: O without the index files."""
03-pipelines/verify/index.py:96:body{margin:0;background:var(--canvas);color:var(--support);font:15px/1.55 -apple-system,"Helvetica Neue",Arial,sans-serif}
03-pipelines/verify/index.py:98:h1{font:300 clamp(34px,6vw,56px)/1.05 "Cormorant Garamond",Georgia,serif;color:var(--heading);margin:0 0 8px;letter-spacing:-.01em}
03-pipelines/verify/index.py:99:h2{font:400 22px/1.2 "Cormorant Garamond",Georgia,serif;color:var(--heading);margin:44px 0 12px}
03-pipelines/verify/index.py:103:.tile b{display:block;font:300 34px/1 "Cormorant Garamond",Georgia,serif;color:var(--heading)}
03-pipelines/verify/index.py:104:.tile span{font-size:12px;color:var(--muted);text-transform:uppercase;letter-spacing:.08em}
03-pipelines/verify/index.py:106:summary{cursor:pointer;padding:14px 0;color:var(--heading);font-weight:500;list-style:none}
03-pipelines/verify/index.py:107:summary::-webkit-details-marker{display:none}summary small{color:var(--muted);font-weight:400;margin-left:8px}
03-pipelines/verify/index.py:108:table{width:100%;border-collapse:collapse;font-size:13px;margin:0 0 14px}
03-pipelines/verify/index.py:109:th{text-align:left;color:var(--muted);font-weight:400;font-size:11px;text-transform:uppercase;letter-spacing:.08em;padding:6px 8px;border-bottom:1px solid var(--rule)}
03-pipelines/verify/index.py:111:td.n,th.n{text-align:right;white-space:nowrap}td.h{font:12px ui-monospace,Menlo,monospace;color:var(--muted)}
03-pipelines/verify/index.py:114:code{font:12px ui-monospace,Menlo,monospace;color:var(--heading)}
03-pipelines/verify/index.py:162:    parts.append(f"<p style=\"margin-top:40px;font-size:12px;color:var(--muted)\">Outputs digest <code>{digest}</code>. "
03-pipelines/cut/timing.py:1:"""Word timing. whisper.cpp gives the right words but unreliable word times (spans drift by half a second and
03-pipelines/cut/timing.py:5:end is clamped with silencedetect. Pure standard library.
03-pipelines/cut/timing.py:40:    """[(first, last+1)] frame ranges of speech separated by pauses of at least `min_pause` seconds."""
03-pipelines/cut/timing.py:63:    """Place `words` in one voiced stretch [a, b): [(start_s, end_s)] in seconds on the same clock as the frames."""
03-pipelines/cut/timing.py:132:GAP_MIN = 15          # a silence of 150 ms or more inside an utterance is a word boundary, not a consonant
03-pipelines/cut/timing.py:211:    r = cm.sh(["uv", "run", "--no-project", "--python", "3.12", "--quiet", "--with", "torch", "--with", "transformers",
03-pipelines/cut/timing.py:224:    of that run, an end that precedes a pause forward to the last one (within `reach` seconds)."""
03-pipelines/cut/timing.py:245:    fallback when the aligner cannot run); starts and ends are snapped to the voice and clamped with silencedetect."""
03-pipelines/cut/timing.py:250:    sil = cm.silences(wav16, noise_db=-45.0, min_d=0.05)
03-pipelines/judge/probe.py:26:# letters and digits that a 5x7 bitmap font cannot confuse (no D/O/Q/0, B/8, S/5, U/V, G/6, I/1, Z/2)
03-pipelines/judge/probe.py:39:              "A second paragraph described the shelf layout in the back room. ")
03-pipelines/digest/render.py:18:NUM_LOWER = {k: v.lower() for k, v in NUM_WORD.items()}
03-pipelines/digest/render.py:166:def _font_css(fonts_dir: Path | None) -> str:
03-pipelines/digest/render.py:172:        p = fonts_dir / fn if fonts_dir else None
03-pipelines/digest/render.py:175:            faces.append(f"@font-face{{font-family:'{fam}';font-style:{style};font-weight:{weight};font-display:swap;"
03-pipelines/digest/render.py:176:                         f"src:url(data:font/woff2;base64,{b}) format('woff2')}}")
03-pipelines/digest/render.py:185:body{background:var(--canvas);color:var(--support);font:400 16px/1.6 'Inter',system-ui,sans-serif;-webkit-font-smoothing:antialiased}
03-pipelines/digest/render.py:191:.label{font:500 11px/1 'Roboto Mono',ui-monospace,monospace;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}
03-pipelines/digest/render.py:192:h1,h2,.serif{font-family:'Cormorant Garamond',Georgia,serif;font-weight:300;color:var(--heading);letter-spacing:-.01em}
03-pipelines/digest/render.py:193:h1{font-size:clamp(38px,8vw,64px);line-height:1.02;margin:18px 0 22px}
03-pipelines/digest/render.py:194:h1 em,h2 em{font-style:italic;color:var(--heading)}
03-pipelines/digest/render.py:195:.intro{font-size:18px;line-height:1.55;color:var(--support);max-width:62ch}
03-pipelines/digest/render.py:197:.chip{border:1px solid rgba(255,255,255,.08);background:rgba(255,255,255,.04);border-radius:var(--r-s);padding:8px 12px;font:500 11px/1 'Roboto Mono',monospace;letter-spacing:.1em;text-transform:uppercase;color:var(--support)}
03-pipelines/digest/render.py:198:.chip b{color:var(--heading);font-weight:500;margin-right:6px}
03-pipelines/digest/render.py:200:h2{font-size:clamp(28px,5.5vw,40px);line-height:1.1;margin:14px 0 12px}
03-pipelines/digest/render.py:202:.read::before{content:"Our read  ";font:500 11px 'Roboto Mono',monospace;letter-spacing:.14em;text-transform:uppercase;color:var(--accent)}
03-pipelines/digest/render.py:205:.hook{font-family:'Cormorant Garamond',Georgia,serif;font-weight:300;font-size:clamp(24px,5vw,30px);line-height:1.15;color:var(--heading)}
03-pipelines/digest/render.py:206:.meta{font:500 11px/1.4 'Roboto Mono',monospace;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
03-pipelines/digest/render.py:207:.num{font:500 12px 'Roboto Mono',monospace;color:var(--accent);letter-spacing:.1em}
03-pipelines/digest/render.py:208:.score{font:300 34px/1 'Cormorant Garamond',Georgia,serif;color:var(--heading)}
03-pipelines/digest/render.py:209:.score small{font:500 11px 'Roboto Mono',monospace;letter-spacing:.1em;color:var(--muted);margin-left:4px}
03-pipelines/digest/render.py:211:p.w b{color:var(--heading);font-weight:500}
03-pipelines/digest/render.py:213:ul.src li{padding:6px 0;border-top:1px solid var(--edge);font-size:14px}
03-pipelines/digest/render.py:217:.tag{display:inline-block;border:1px solid rgba(255,255,255,.08);border-radius:var(--r-s);padding:3px 8px;font:500 10px/1.2 'Roboto Mono',monospace;letter-spacing:.1em;text-transform:uppercase;color:var(--support);margin-right:6px}
03-pipelines/digest/render.py:219:.site{background:rgba(255,255,255,.02);border:1px dashed var(--rule);border-radius:var(--r-s);padding:14px 16px;margin-top:8px;font-size:14px}
03-pipelines/digest/render.py:220:.q{columns:2 260px;column-gap:24px;margin-top:8px;font-size:14px}
03-pipelines/digest/render.py:222:footer{padding:56px 0 72px;border-top:1px solid var(--edge);margin-top:48px;font-size:14px;color:var(--muted)}
03-pipelines/digest/render.py:252:def to_html(d: dict, fonts_dir: Path | None = None) -> str:
03-pipelines/digest/render.py:327:<style>{_font_css(fonts_dir)}
03-pipelines/learn/lift.py:9:Winner: lift >= 1.5 on 3-second hold or average watch time. Loser: lift <= 0.6. A post that is a winner on
03-pipelines/product/checks.py:20:# 9:16 adopted safe zone (05-brand/safe-zones.json "adopted"): rows of (y0, y1, x0, x1) where content may sit.
03-pipelines/product/checks.py:58:        chk(f"{aspect}.watermark", "E1", "no foreign encoder or watermark tag", not re.search(r"watermark|capcut|inshot|kinemaster", tags),
03-pipelines/product/checks.py:59:            "clean" if not re.search(r"watermark|capcut|inshot|kinemaster", tags) else tags[:80], "none"),
03-pipelines/product/checks.py:249:    """Per scene: frame-identical (all md5s equal) or not. `scenes*` carry start and dur in seconds.
03-pipelines/product/checks.py:337:.t{position:absolute;left:80px;font:700 84px Inter,Arial,sans-serif;color:#fafafa;white-space:nowrap}</style></head><body>
03-pipelines/product/checks.py:351:    (proj / "assets" / "fonts").symlink_to(engine_root() / "05-brand" / "fonts")
03-pipelines/product/checks.py:356:    p = procs.run(["npx", "--yes", render.HF, "render", str(proj), "-o", str(out), "--fps", "30", "--quiet"], timeout=600)
03-pipelines/script/tests/test_script_lint.py:20:target_seconds: 30
03-pipelines/script/tests/test_script_lint.py:84:        self.assertLessEqual(rep.stats["hook_seconds"], 2.0)
03-pipelines/script/tests/test_script_lint.py:311:    def test_hook_seconds(self):
03-pipelines/script/tests/test_script_lint.py:312:        self.assertLess(lint.hook_seconds("We have no name yet.", RULES), 2.0)
03-pipelines/script/tests/test_script_lint.py:313:        self.assertGreater(lint.hook_seconds("Hold on. " * 4, RULES), 2.0)
03-pipelines/cut/edl.py:36:def quiet_point(lv, t: float, lo: float, hi: float) -> float:
03-pipelines/cut/edl.py:110:    cur_in = quiet_point(lv, first_w["s"] - pad, first_w["s"] - 2.0, first_w["s"] - 0.02)
03-pipelines/cut/edl.py:125:            out_t = quiet_point(lv, k["e"] + min(KEEP_PAD, 0.6 * p1), k["e"] + 0.04, between[0]["s"] - 0.04)
03-pipelines/cut/edl.py:126:            in_t = quiet_point(lv, nxt["s"] - min(KEEP_PAD, 0.6 * p2), between[-1]["e"] + 0.04, nxt["s"] - 0.04)
03-pipelines/cut/edl.py:137:            out_t = quiet_point(lv, k["e"] + KEEP_PAD, k["e"] + 0.04, nxt["s"] - 0.1)
03-pipelines/cut/edl.py:138:            in_t = quiet_point(lv, nxt["s"] - KEEP_PAD, out_t + 0.02, nxt["s"] - 0.04)
03-pipelines/cut/edl.py:147:        end_t = quiet_point(lv, end_t, last_w["e"] + 0.04, end_t + 0.2)
03-pipelines/cut/edl.py:187:                     "in_silence": la <= SILENT_DB and lb <= SILENT_DB})
03-pipelines/email/tests/test_email_review_fixes.py:144:    def test_a_crash_after_the_sink_write_is_recovered_and_blocks_a_second_send(self):
03-pipelines/email/tests/test_email_review_fixes.py:162:        # a second approval of the same message must not send again
03-pipelines/email/tests/test_email_review_fixes.py:163:        proof.approve(self.store, self.people, {**req, "reason": "second card"}, p, now=NOW, n=5)
03-pipelines/_lib/tests/test_db.py:33:        second = db.rebuild(self.store)
03-pipelines/_lib/tests/test_db.py:36:        self.assertEqual(first["tables"], second["tables"])
03-pipelines/_lib/tests/test_db.py:37:        self.assertEqual(second["skipped_lines"], 0)
03-pipelines/cut/plant_worker.py:20:    font = ImageFont.truetype(MENLO, size)
03-pipelines/cut/plant_worker.py:23:    l, t, r, b = d.textbbox((0, 0), text, font=font)
03-pipelines/cut/plant_worker.py:27:    d.text((x - l, y - t), text, font=font, fill=(236, 236, 240, 255))
03-pipelines/verify/runner.py:112:                "checked_at": utc(), "seconds": round(time.time() - t0, 1), "run_id": shared.run_id})
03-pipelines/verify/runner.py:172:                f"- Command: `{x['command']}` ({x['seconds']} s), actor {x['actor']}, UTC {x['checked_at']}",
03-pipelines/product/render.py:4:second, closed GOPs) into a segment named by its hash. A film is the stream-copy join of its segments plus one audio
03-pipelines/product/render.py:46:    (proj / "assets" / "fonts").symlink_to(root / "05-brand" / "fonts")
03-pipelines/product/render.py:67:    """Return {path, hash, cached, seconds}. The segment is exactly dur*30 frames or the call fails."""
03-pipelines/product/render.py:72:        return {"id": spec["id"], "path": seg, "hash": h, "cached": True, "seconds": 0.0}
03-pipelines/product/render.py:77:    p = procs.run(["npx", "--yes", HF, "render", str(proj), "-o", str(raw), "--crf", "10", "--fps", str(FPS), "--quiet"], timeout=1200)
03-pipelines/product/render.py:89:    return {"id": spec["id"], "path": seg, "hash": h, "cached": False, "seconds": round(time.time() - t0, 1)}
03-pipelines/product/render.py:130:            "scenes": scenes, "seconds": round(time.time() - t0, 1)}
03-pipelines/stills/broll.py:12:Why: the first version used `create --wait`, so a timeout lost the job id after the credits were spent, wrote the
03-pipelines/stills/broll.py:51:PROMPT = ("Slow locked-off macro shot of a machined block of dark graphite metal on a seamless near-black studio surface. "
03-pipelines/stills/broll.py:95:    """One run per clip folder. A second run waits `timeout` seconds and then refuses (no second job, no second row)."""
03-pipelines/stills/broll.py:274:                  "visible object or surface, and not a blank, black or corrupted frame?"},
03-pipelines/stills/broll.py:569:            hf(["generate", "wait", job_id, "--json", "--quiet", "--timeout", wait_timeout, "--interval", "5s"], timeout=1500, runner=runner)
03-pipelines/digest/compose.py:18:    """{key: core|adjacent|off}. A key Jev did not answer for counts as adjacent; the second value says how many."""
03-pipelines/learn/PIPELINE.md:25:| 7 spot check | `learn/spotcheck.py` | `data/engine.sqlite` rebuilt from JSONL | every figure compared with its SQL; lift recomputed a second time from SQLite rows | engine | none |
03-pipelines/learn/PIPELINE.md:35:- The experiment names the metric it is judged on (`METRIC_FOR`: hook, first frame and template on 3-second-hold lift; ending and caption on average-watch lift). A changed proposal in the same week supersedes the undecided one; a week a person has decided is left alone. The review row is keyed by a hash of monday.md without its "computed at" time.
03-pipelines/judge/matched.py:23:    "script": "a spoken script for a 30 to 45 second phone video by one founder, 90 to 125 words, plain spoken "
03-pipelines/judge/matched.py:51:            f"FORM: {FORMS[type_]}\n\nBRIEF THE TEXT ANSWERS:\n{brief.strip()}\n\nSTYLE INSTRUCTION: {instruction}\n"
03-pipelines/_lib/tests/test_runlog_call_ids.py:26:    def test_a_nanosecond_style_id_is_allowed_only_in_the_call_slot(self):
03-pipelines/cut/review.py:2:pack's facts embedded as JSON and two brand fonts inlined, so the page needs no network and no server. The videos it
03-pipelines/cut/review.py:16:def _font_css(root: Path) -> str:
03-pipelines/cut/review.py:17:    fonts = root / "05-brand" / "fonts"
03-pipelines/cut/review.py:21:        b = base64.b64encode((fonts / f).read_bytes()).decode()
03-pipelines/cut/review.py:22:        out.append(f"@font-face{{font-family:\"{fam}\";font-style:{style};font-weight:{weight};font-display:swap;src:url(data:font/woff2;base64,{b}) format(\"woff2\")}}")
03-pipelines/cut/review.py:68:    open_items.append("Reviewer test: a person finds the proof shot, rights line and captions on this page in 90 seconds or less (HUMAN, timed by a person).")
03-pipelines/cut/review.py:71:        "lede": (f"{edl['duration']:.1f} seconds, cut from {inputs['source']['duration_s']:.0f} seconds of footage. "
03-pipelines/cut/review.py:98:    html = tpl.replace("/*__FONTS__*/", _font_css(root)).replace("/*__DATA__*/", blob)
03-pipelines/cut/run.py:12:  * `inputs.json` holds only the picked takes, never the whole transcript or the unmasked original footage: the pack goes to
03-pipelines/cut/run.py:125:    """A plain request to overrides. Understood: 'restore the word at MM:SS' (the removed word or pause nearest that output
03-pipelines/cut/run.py:152:    """Output seconds in the base cut to the removed stretch nearest each: [{at, src_s, what, why}]."""
03-pipelines/cut/run.py:217:    """The only original footage the pack carries: a few seconds each side of every cut, scanned and masked at full size like
03-pipelines/cut/run.py:230:    return {"schema": "excerpts-v1", "video": dst_video.name, "video_sha256": sha256_file(dst_video), "seconds_each_side": EXCERPT_SECONDS,
03-pipelines/cut/run.py:259:            lost = [x["script"] for x in t["align"]["items"] if x["kind"] == "unheard"]
03-pipelines/cut/run.py:260:            raise cm.CutError(f"take {tid} is not a complete take of {ln} (coverage {t['align']['coverage']}; words not heard: {lost}). "
03-pipelines/cut/run.py:368:        # the second scan runs on the shipped file, densely around every mask
03-pipelines/cut/run.py:400:        quiet = qc["quiet_words"]
03-pipelines/cut/run.py:401:        atomic.atomic_write_text(pack_dir / "cut-sheet.md", pk.cut_sheet(int(day), version, script, inputs, edl, qc, quiet, rights, note))
03-pipelines/cut/run.py:478:            raise cm.CutError("the note changes nothing the engine understands. Try: 'restore the word at 00:12', 'use L3-t2', 'hook: ...'.")
03-pipelines/verify/daylib.py:1:"""Helpers for the Day 1 video checks (D1 to D8, HG5 to HG7): the pack folders and the checks that every version shares."""
03-pipelines/verify/daylib.py:60:    out.append((f"{v} original footage and script re-hash to the manifest", bool(man.get("inputs")) and not drift, f"{len(man.get('inputs', []))} inputs; changed {drift}"))
03-pipelines/product/qc.py:3:E1 film: container, loudness, on-screen label, safe zones, v2 frame identity, planted name and price, HG7 on frames.
03-pipelines/product/qc.py:63:    out.append(chk("build.fresh", "E1", "every scene's recorded hash equals the hash of its current inputs (HTML, media, fonts, template, renderer)", not stale and fresh > 0,
03-pipelines/product/qc.py:213:        return {"ok": False, **checks.summarize(allc), "checks": allc, "pending_human": pending, "seconds": round(time.time() - t0, 1)}
03-pipelines/product/qc.py:239:    return {**res, "checks": allc, "pending_human": pending, "seconds": round(time.time() - t0, 1)}
03-pipelines/product/qc.py:254:             + f"; {len(res.get('pending_human', []))} human item(s) open ({res['seconds']} s)")
03-pipelines/intel/watchlist.json:49:   "why_follow": "Short-form founder advice; hook craft in under 30 seconds."
03-pipelines/intel/watchlist.json:81:   "channel_id": "UCSw5U1MuzDED2Nvlx9m65-Q",
03-pipelines/intel/watchlist.json:83:   "url": "https://www.youtube.com/channel/UCSw5U1MuzDED2Nvlx9m65-Q",
03-pipelines/intel/watchlist.json:90:   "channel_id": "UCDSIX7D8QvF9D45n_lKEhXQ",
03-pipelines/intel/watchlist.json:92:   "url": "https://www.youtube.com/channel/UCDSIX7D8QvF9D45n_lKEhXQ",
03-pipelines/script/hooks.py:116:        elif lint.hook_seconds(t, rules) > rules["hook_max_seconds"]:
03-pipelines/script/hooks.py:214:    """One plain paragraph for a second variant round: how many lines each check held out, and what to change."""
03-pipelines/stills/tokens.py:22:def font_faces(brand: dict, from_dir: Path, root: Path | None = None) -> str:
03-pipelines/stills/tokens.py:23:    """@font-face rules whose URLs are relative to `from_dir` (the folder of the HTML that links them)."""
03-pipelines/stills/tokens.py:35:        # brand.json names files as assets/fonts/...; the real files live in 05-brand/fonts/
03-pipelines/stills/tokens.py:37:        target = root / "05-brand" / "fonts" / name
03-pipelines/stills/tokens.py:39:            raise FileNotFoundError(f"font file missing: {target}")
03-pipelines/stills/tokens.py:41:        out.append(f'@font-face{{font-family:"{fam}";font-style:{style};font-weight:{weight};'
03-pipelines/stills/tokens.py:42:                   f'src:url("{url}") format("woff2");font-display:block}}')
03-pipelines/stills/tokens.py:50:        f'--font-display:"{t["display"]["family"]}","{t["display"]["fallback"]}",serif;',
03-pipelines/stills/tokens.py:51:        f'--font-body:"{t["body"]["family"]}",system-ui,sans-serif;',
03-pipelines/stills/tokens.py:52:        f'--font-mono:"{t["mono"]["family"]}",ui-monospace,monospace;',
03-pipelines/stills/tokens.py:62:    return font_faces(brand, from_dir, root) + "\n" + tokens_css(brand)
03-pipelines/stills/tokens.py:70:def contrast(fg: str, bg: str) -> float:
03-pipelines/judge/core.py:566:    """What can be cited in one item: lines and text (text), frames and their times (frames), seconds (video)."""
03-pipelines/judge/core.py:595:def _as_seconds(txt: str) -> float | None:
03-pipelines/judge/core.py:597:    m = re.fullmatch(r"(?:t\s*[=:@]?\s*|at\s+|@\s*)?(\d+(?:\.\d+)?)\s*(?:s|sec|secs|second|seconds)\.?", t)
03-pipelines/judge/core.py:669:                s = _as_seconds(txt)
03-pipelines/judge/core.py:683:                    raise PositionError(f"{at!r} is not a frame number, a frame file or a time in seconds")
03-pipelines/judge/core.py:696:        s = _as_seconds(txt) if txt is not None else (float(at) if not isinstance(at, bool) else None)
03-pipelines/judge/core.py:698:            raise PositionError("cite a time in seconds, such as 12.5s or 0:12")
03-pipelines/cut/PIPELINE.md:9:    bin/engine cut revise --day 01 --note "restore the word at 00:12"   v2 from a change request (v1 untouched)
03-pipelines/cut/PIPELINE.md:13:    bin/engine cut seeded --day 01                     seeded tests: lost negation, planted secret frame, planted product name
03-pipelines/cut/PIPELINE.md:15:    bin/engine cut approval-demo --day 01              an approval of v1 fails on v2 (rehearsal gate store)
03-pipelines/cut/rehearsal.py:3:Audio  macOS `say` reads the shot list (rehearsal_script.py): retakes, fillers, chatter, long pauses, one quiet
03-pipelines/cut/rehearsal.py:87:def noise(seconds: float, rng: random.Random, db: float = -62.0) -> array.array:
03-pipelines/cut/rehearsal.py:88:    n = int(seconds * cm.SR)
03-pipelines/cut/rehearsal.py:122:    r = subprocess.run(["uv", "run", "--no-project", "--python", "3.12", "--quiet", "--with", "pillow", "python", str(worker), str(spec)],
03-pipelines/cut/rehearsal.py:156:        "visual": "terminal replay: real output of 8 engine and git commands, captured with real timing, drawn with Pillow and paced to at most 10 lines per second. Not a screen recording of a window. No person on screen.",
03-pipelines/cut/rehearsal.py:157:        "audio": "synthetic voice (macOS say, voices Samantha and Daniel) reading rehearsal_script.py: retakes, fillers, chatter, pauses and one quiet negation. Not a person. Internal only.",
03-pipelines/digest/build.py:40:    fonts_dir: Path | None = None
03-pipelines/digest/build.py:229:        md, page = render.to_markdown(d), render.to_html(d, cfg.fonts_dir or paths.engine_root() / "05-brand" / "fonts")
03-pipelines/_lib/builtin_cli.py:46:    if a.quiet:
03-pipelines/_lib/builtin_cli.py:276:    r.add_argument("--quiet", action="store_true")
03-pipelines/script/PIPELINE.md:56:- Hook: 7 words or fewer on screen, 2 seconds or less spoken. Ending: a real question or tomorrow's stakes. No begging.
03-pipelines/product/revise.py:160:    return {"out": str(v2dir), "changed_scenes": touched, "strings_scanned": scanned, "seconds": round(time.time() - t0, 1),
03-pipelines/cut/pack.py:109:def cut_sheet(day: int, version: int, script: dict, inputs: dict, edl: dict, qc: dict, quiet: dict, rights: dict, note: str | None) -> str:
03-pipelines/cut/pack.py:120:          "| # | output time | source before | source after | level before | level after | in silence |", "|---|---|---|---|---|---|---|"]
03-pipelines/cut/pack.py:123:                 f"{c['level_after_db']} dB | {'yes' if c['in_silence'] else 'NO'} |")
03-pipelines/cut/pack.py:128:          f"Every caption word is audible in the shipped audio: {len(quiet['lost'])} lost, {len(quiet['lost_negations'])} negations lost, "
03-pipelines/cut/pack.py:129:          f"{len(quiet['misheard'])} words the transcript heard differently (sound present, locked to the script spelling).", ""]
03-pipelines/cut/pack.py:130:    for x in quiet["misheard"]:
03-pipelines/plan/render.py:1:"""calendar.html: one local, self-contained page for the 66-day run. Brand tokens and fonts come from 05-brand.
03-pipelines/plan/render.py:3:Study-only references: Resend's blog page (editorial dark type on near-black) and the Amie dark weekly calendar (week rows with
03-pipelines/plan/render.py:4:quiet day cells). Nothing is copied from either; the layout is built from the origin-nature tokens.
03-pipelines/plan/render.py:21:def font_css(fonts: Path) -> str:
03-pipelines/plan/render.py:27:        p = fonts / fn
03-pipelines/plan/render.py:29:            out.append(f"@font-face{{font-family:'{fam}';font-style:{style};font-weight:{w};font-display:swap;"
03-pipelines/plan/render.py:30:                       f"src:url(data:font/woff2;base64,{base64.b64encode(p.read_bytes()).decode()}) format('woff2')}}")
03-pipelines/plan/render.py:38:h1,h2,h3,.stat b{font-variant-numeric:lining-nums}
03-pipelines/plan/render.py:39:body{background:var(--canvas);color:var(--support);font:400 15px/1.55 'Inter',system-ui,sans-serif;-webkit-font-smoothing:antialiased}
03-pipelines/plan/render.py:44:.label{font:500 11px/1 'Roboto Mono',ui-monospace,monospace;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}
03-pipelines/plan/render.py:45:h1{font:400 clamp(40px,8vw,76px)/1.02 'Cormorant Garamond',Georgia,serif;color:var(--heading);margin:18px 0 14px;letter-spacing:-.01em}
03-pipelines/plan/render.py:46:h1 em{color:var(--accent);font-style:italic}
03-pipelines/plan/render.py:47:h2{font:500 28px/1.15 'Cormorant Garamond',Georgia,serif;color:var(--heading);margin:44px 0 6px}
03-pipelines/plan/render.py:48:.intro{max-width:620px;font-size:17px;color:var(--support)}
03-pipelines/plan/render.py:51:.stat b{display:block;font:400 34px/1 'Cormorant Garamond',serif;color:var(--heading);margin-bottom:6px}
03-pipelines/plan/render.py:53:.chip{font:500 11px/1 'Roboto Mono',monospace;letter-spacing:.08em;text-transform:uppercase;border:1px solid var(--rule);color:var(--support);background:transparent;border-radius:999px;padding:8px 12px;cursor:pointer}
03-pipelines/plan/render.py:58:.wk h3{font:500 22px/1.2 'Cormorant Garamond',serif;color:var(--heading)}
03-pipelines/plan/render.py:61:.d .n{font:500 10px/1 'Roboto Mono',monospace;letter-spacing:.1em;color:var(--muted)}
03-pipelines/plan/render.py:62:.d .t{font-size:13px;line-height:1.35;color:var(--heading);margin:8px 0 6px;display:-webkit-box;-webkit-line-clamp:4;-webkit-box-orient:vertical;overflow:hidden}
03-pipelines/plan/render.py:63:.d .m{font:500 10px/1.3 'Roboto Mono',monospace;color:var(--support)}
03-pipelines/plan/render.py:66:.d .st{position:absolute;right:8px;top:9px;font:500 9px/1 'Roboto Mono',monospace;letter-spacing:.1em;text-transform:uppercase;color:var(--muted)}
03-pipelines/plan/render.py:69:.hr{display:grid;grid-template-columns:64px 1fr 76px;gap:10px;align-items:center;font:500 11px/1 'Roboto Mono',monospace;color:var(--muted)}
03-pipelines/plan/render.py:72:table{border-collapse:collapse;width:100%%;min-width:860px;font-size:13px}
03-pipelines/plan/render.py:73:th{font:500 10px/1 'Roboto Mono',monospace;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);text-align:left;padding:14px 12px;border-bottom:1px solid var(--rule);position:sticky;top:0;background:var(--card)}
03-pipelines/plan/render.py:76:td.num{font-family:'Roboto Mono',monospace;color:var(--muted);white-space:nowrap}td b{color:var(--heading);font-weight:500}
03-pipelines/plan/render.py:77:.notes{color:var(--muted);font-size:12px;margin-top:4px}
03-pipelines/plan/render.py:78:footer{padding:40px 0 64px;color:var(--muted);font-size:12px;max-width:720px}footer p+p{margin-top:8px}
03-pipelines/plan/render.py:135:def render(doc: dict, brand: dict, fonts: Path) -> str:
03-pipelines/plan/render.py:153:<title>66-day calendar</title><style>{font_css(fonts)}
03-pipelines/plan/render.py:162:<p>Milestone links open the Plane ticket on the team&rsquo;s private network. Days 1 to 8 are scripted and linted; later days are planned topics. This is a plan. Nothing here posts anything. Layout study: Resend blog (type on near-black) and the Amie dark week calendar; no code or assets copied.</p><p>Internal. Not for posting.</p></footer></div>
03-pipelines/plan/render.py:166:def write(path: Path, doc: dict, brand_json: Path, fonts: Path) -> Path:
03-pipelines/plan/render.py:169:    atomic_write_text(path, render(doc, brand, fonts))
03-pipelines/judge/pngmake.py:1:"""Tiny pure-standard-library PNG writer with a 5x7 bitmap font.
03-pipelines/judge/pngmake.py:68:    """Write `text` (letters, digits, '-' and ' ') as big black blocks on a light background."""
03-pipelines/plan/cli.py:57:    render.write(_out(root) / "calendar.html", doc, root / "05-brand" / "brand.json", root / "05-brand" / "fonts")
03-pipelines/plan/cli.py:85:    print(render.write(_out(root) / "calendar.html", doc, root / "05-brand" / "brand.json", root / "05-brand" / "fonts"))
03-pipelines/intel/sources.py:247:    argv = ["uv", "run", "--no-project", "--python", "3.12", "--quiet", "--with", "youtube-transcript-api==1.2.5",
03-pipelines/_lib/secrets_scan.py:25:# Run-log call ids written before the fix were ":call:" plus the 19-digit nanosecond clock, and some of them are
03-pipelines/_lib/secrets_scan.py:75:                continue                      # a historical run-log call id (nanosecond clock), not a card
03-pipelines/intel/tests/test_intel_runner.py:83:            # a second run the same day adds nothing
03-pipelines/plan/PIPELINE.md:23:| 5 render | `plan/render.py` (brand tokens, embedded fonts) | `calendar.json`, `05-brand/brand.json` | `calendar.html` | plan | none |
03-pipelines/judge/tests/test_p10_review.py:1:"""Tests for the second P10 review (GPT-6.1 Sol): one or more per BLOCK and WARN finding."""
03-pipelines/judge/tests/test_p10_review.py:332:                   "A model home on a quiet street."):
03-pipelines/stills/tests/test_stills.py:19:    a = {"blocks": blocks or [], "runs": runs or [], "fonts_loaded": ["Inter 400", "Roboto Mono 500"], "decor": []}
03-pipelines/stills/tests/test_stills.py:88:    def test_contrast(self):
03-pipelines/stills/tests/test_stills.py:89:        self.assertEqual(check.check_contrast("s", audit(runs=[run(color="rgb(240, 240, 240)")]), CANVAS), [])
03-pipelines/stills/tests/test_stills.py:90:        self.assertTrue(check.check_contrast("s", audit(runs=[run(color="rgb(20, 20, 20)")]), CANVAS))
03-pipelines/stills/tests/test_stills.py:92:    def test_contrast_uses_alpha_and_visibility(self):
03-pipelines/stills/tests/test_stills.py:94:        self.assertTrue(check.check_contrast("s", audit(runs=[near_invisible]), CANVAS))
03-pipelines/stills/tests/test_stills.py:96:        self.assertTrue(check.check_contrast("s", audit(runs=[faded_by_parent]), CANVAS))
03-pipelines/stills/tests/test_stills.py:98:        self.assertTrue(any("hidden" in x for x in check.check_contrast("s", audit(runs=[hidden]), CANVAS)))
03-pipelines/stills/tests/test_stills.py:100:    def test_pixel_contrast_sees_what_css_cannot(self):
03-pipelines/stills/tests/test_stills.py:109:        good = pixels.run_contrast(bytes(buf), (w, h), rect)
03-pipelines/stills/tests/test_stills.py:111:        flat = pixels.run_contrast(bg, (w, h), rect)        # CSS says white, the picture says nothing is there
03-pipelines/stills/tests/test_stills.py:114:        self.assertEqual(check.check_pixel_contrast("s", a, bytes(buf), (w, h)), [])
03-pipelines/stills/tests/test_stills.py:115:        self.assertTrue(check.check_pixel_contrast("s", a, bg, (w, h)))
03-pipelines/stills/tests/test_stills.py:117:        self.assertTrue(check.check_pixel_contrast("s", off, bg, (w, h)))
03-pipelines/stills/tests/test_stills.py:126:    def test_fonts(self):
03-pipelines/stills/tests/test_stills.py:127:        self.assertEqual(check.check_fonts("s", audit(runs=[run(family="Inter")])), [])
03-pipelines/stills/tests/test_stills.py:128:        self.assertIn("not a brand font", check.check_fonts("s", audit(runs=[run(family="Arial")]))[0])
03-pipelines/stills/tests/test_stills.py:129:        self.assertIn("did not load", check.check_fonts("s", audit(runs=[run(family="Lyondisplay App")]))[0])
03-pipelines/stills/tests/test_stills.py:147:        self.assertTrue(self._bind("found 45 problems and 999 more", [good]))       # a second number nobody bound
03-pipelines/stills/tests/test_stills.py:218:        self.assertEqual(len(build.words("A second AI found 45 problems.")), 6)
03-pipelines/stills/tests/test_stills.py:532:    def test_second_run_on_a_locked_folder_is_refused(self):
03-pipelines/measure/verify.py:200:    """3-second hold comes from a hold field only; never from average watch time."""
03-pipelines/_lib/budget.py:56:    month_start = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
03-pipelines/product/plan.py:18:FONTS_REL = "05-brand/fonts"
03-pipelines/product/plan.py:176:    """Everything outside the scene's own words that changes its pixels: the font files, the template source and the renderer version."""
03-pipelines/product/plan.py:179:    fonts = {p.name: sha256_file(p) for p in sorted(fdir.iterdir()) if p.is_file() and p.suffix in (".woff2", ".woff", ".ttf", ".otf")} if fdir.is_dir() else {}
03-pipelines/product/plan.py:180:    return {"fonts": fonts, "template_sha256": sha256_file(root / TEMPLATE_REL), "renderer": HF, "encode": ENCODE_SIG}
03-pipelines/product/plan.py:188:    """Content hash of everything that can change a scene's pixels: the HTML, the b-roll bytes, the font files, the template and renderer
03-pipelines/product/plan.py:189:    version, and the encode recipe. Replacing a font or the renderer therefore makes a new segment name, never a stale cache hit."""
03-pipelines/intel/rules.py:35:    return d.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
03-pipelines/intel/rules.py:64:    return (now - published).total_seconds() / 86400.0
03-pipelines/intel/rules.py:114:    ("confession", re.compile(r"\b(i (was|got|lost|failed|wasted|lied|quit|regret)|i made (a|an|the)\b[^.!?]{0,24}\b(mistake|error)|my (biggest )?(mistake|failure))\b", re.I)),
03-pipelines/_lib/envsafe.py:98:    the same sanitiser, no vendor keys kept, quiet flags added."""
03-pipelines/intel/PIPELINE.md:34:- Reruns are idempotent: rows have keys; a second run writes no duplicates.
03-pipelines/judge/PIPELINE.md:53:  time (frames), seconds inside the clip (video), a region word for a single still. Each item also needs
03-pipelines/intel/tests/test_intel_rules.py:157:        # An HN row carries the story's domain as its origin, so it never adds a second origin for that post.
03-pipelines/product/PIPELINE.md:32:| 12 check | `product/qc.py`, `product/checks.py` | the shipped files | container, loudness, label, safe zone, HG7 on frames, v2 identity, planted name and price, fidelity, Jev, E4 job | engine | none |
03-pipelines/product/build.py:131:         "named in `05-brand/`; replace the file in `05-brand/fonts` once licensed and rebuild.", "who": "Devin"},
03-pipelines/product/build.py:171:    inputs = ["05-brand/brand.json", "05-brand/fonts (Cormorant Garamond, Inter, Roboto Mono; OFL 1.1)", "06-templates/video/product-v1/template.py",
03-pipelines/product/build.py:180:        licence = ("Own work; fonts SIL OFL 1.1; music is original code; the hook footage is the team's own and NOT cleared: consent and release for every person on film "
03-pipelines/product/build.py:186:        licence = "Own work; fonts SIL OFL 1.1; b-roll under the Higgsfield account terms (a person confirms commercial use before any public post); music is original code"
03-pipelines/product/build.py:267:    return {"out": str(dest), "seconds": round(time.time() - t0, 1), "strings_scanned": scanned, "claims": fin["claims"], "fidelity": fin["fidelity"],
03-pipelines/product/build.py:269:                            "scenes": len(r["scenes"]), "seconds": r["seconds"]} for a, r in rendered.items()}}
03-pipelines/stills/check.py:14:  contrast   text is visible, opaque enough, and at least 4.5:1 against the pixels behind it (CSS and measured)
03-pipelines/stills/check.py:19:  fonts      the brand fonts loaded in the render
03-pipelines/stills/check.py:141:def check_contrast(name: str, audit: dict, canvas: str) -> list[str]:
03-pipelines/stills/check.py:152:        c = tokens.contrast("#%02x%02x%02x" % mixed, canvas)
03-pipelines/stills/check.py:154:            out.append(f"{name}: text {r['text']!r} has contrast {c:.2f} (opacity {a:.2f}), the minimum is {MIN_CONTRAST}")
03-pipelines/stills/check.py:158:def check_pixel_contrast(name: str, audit: dict, buf: bytes, size: tuple[int, int]) -> list[str]:
03-pipelines/stills/check.py:164:        m = pixels.run_contrast(buf, size, r["rect"])
03-pipelines/stills/check.py:176:def check_fonts(name: str, audit: dict) -> list[str]:
03-pipelines/stills/check.py:177:    """Every text run uses a brand family, and a face of that family loaded (no silent fallback font)."""
03-pipelines/stills/check.py:179:    loaded = {f.rsplit(" ", 1)[0] for f in audit.get("fonts_loaded", [])}
03-pipelines/stills/check.py:182:            out.append(f"{name}: text uses {fam!r}, which is not a brand font")
03-pipelines/stills/check.py:184:            out.append(f"{name}: the {fam!r} face did not load (the page fell back to another font)")
03-pipelines/stills/check.py:409:    """`measure` turns on the checks that read the PNG pixels (contrast, OCR); the CLI always leaves it on."""
03-pipelines/stills/check.py:457:    cp = [x for n, f in slides + covers for x in check_contrast(n, f["audit"], canvas)]
03-pipelines/stills/check.py:462:                cp += check_pixel_contrast(n, f["audit"], pixels.decode_rgb(out / n, size), size)
03-pipelines/stills/check.py:465:    gate(f"contrast (>= {MIN_CONTRAST}:1, CSS opacity and measured on the PNG)", cp)
03-pipelines/stills/check.py:466:    gate("fonts loaded", [x for n, f in slides + covers for x in check_fonts(n, f["audit"])])
03-pipelines/stills/pixels.py:1:"""Measure the rendered PNG itself: text contrast against whatever sits behind the text (gradients, glows and
03-pipelines/stills/pixels.py:4:CSS colours lie (an `rgba(250,250,250,0.01)` run has a fine CSS contrast and is invisible). The pixels do not.
03-pipelines/stills/pixels.py:57:def run_contrast(buf: bytes, size: tuple[int, int], rect: list[int]) -> dict:
03-pipelines/plan/tests/test_plan_calendar.py:130:        h = render.render(d, json.loads((ROOT / "05-brand" / "brand.json").read_text()), ROOT / "05-brand" / "fonts")
03-pipelines/plan/tests/test_plan_calendar.py:132:        self.assertIn("font-face", h)
03-pipelines/stills/PIPELINE.md:16:    bin/engine stills broll reconcile [--name N] [--retry-create]   finish or recover a run that stopped part way (never creates a second job unless --retry-create and no job exists)
03-pipelines/stills/PIPELINE.md:25:| 3 render | agent-browser (own session) on `06-templates/stills/{carousel-v1,cover-v1}` | beat, brand tokens, fonts | `slide-01..06.png`, `cover-01..03.png`, `source/*.html`, DOM audit | engine | none |
03-pipelines/stills/PIPELINE.md:49:| contrast | 4.5:1 or better against the canvas in CSS (with opacity), and measured on the PNG pixels against the surrounding background |
03-pipelines/stills/PIPELINE.md:50:| fonts | every run uses a brand family and a real face of it loaded |
03-pipelines/stills/render.py:153:  await document.fonts.ready;
03-pipelines/stills/render.py:164:      size: parseFloat(getComputedStyle(e).fontSize), group: g ? groups.indexOf(g) : null,
03-pipelines/stills/render.py:178:    runs.push({text: t, size: parseFloat(cs.fontSize), weight: cs.fontWeight, color: cs.color,
03-pipelines/stills/render.py:181:               family: cs.fontFamily.split(',')[0].replace(/["']/g, ''),
03-pipelines/stills/render.py:194:  const fonts = [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family.replace(/["']/g, '') + ' ' + f.style);
03-pipelines/stills/render.py:195:  return JSON.stringify({w: innerWidth, h: innerHeight, blocks, runs, pseudo, decor, fonts_loaded: fonts,
03-pipelines/stills/render.py:196:    fonts_ok: document.fonts.check('300 40px "Lyondisplay App"') && document.fonts.check('500 40px Inter') && document.fonts.check('500 40px "Roboto Mono"')});
03-pipelines/measure/normalise.py:72:    """3-second hold from a field that measures it: either the hold itself or the 3-second skip rate (hold = 1 - skip).
03-pipelines/measure/normalise.py:91:                "field": field_name, "derived": True, "note": "total seconds = average x plays"}
03-pipelines/measure/replay/generate.py:61:    return d.isoformat(timespec="seconds").replace("+00:00", "Z")
03-pipelines/measure/replay/generate.py:129:    manual_target = ("tiktok", 4, "48h")      # the CSV export for this read is lost; a screenshot read stands in
03-pipelines/measure/replay/generate.py:138:    dup_src = [r for r in ig if r["n"] in (1, 2)]            # the same exports imported a second time
03-pipelines/measure/parsers.py:113:            r.unavailable["three_sec_hold"] = "YouTube Analytics has no 3-second field; average view duration is not a hold"
03-pipelines/measure/parsers.py:153:    """TikTok Studio does not give a 3-second hold: that metric stays unavailable. A hold is never worked out from watch time."""
03-pipelines/measure/parsers.py:195:            r.unavailable["three_sec_hold"] = "TikTok Studio has no 3-second field; average watch time is not a hold"
03-pipelines/stills/build.py:145:        inputs=[*beat["beat"]["sources"], "05-brand/brand.json", "05-brand/fonts (Cormorant Garamond, Inter, Roboto Mono; OFL 1.1)"],
03-pipelines/stills/build.py:147:        licence="Own work; fonts SIL OFL 1.1; no third-party media in any slide or cover",
03-pipelines/stills/build.py:167:    fonts = sorted({Path(brand[k][f]).name for k in ("display", "body", "mono") for f in ("file", "file_normal", "file_italic")
03-pipelines/stills/build.py:169:    for fn in fonts:   # every font file the render links
03-pipelines/stills/build.py:170:        mb.add_input(root / "05-brand/fonts" / fn, "font")
03-pipelines/measure/windows.py:17:    return d.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
03-pipelines/measure/windows.py:21:    return (parse_ts(captured_at) - parse_ts(posted_at)).total_seconds() / 3600.0
03-pipelines/measure/tests/test_measure.py:243:    def test_second_import_writes_nothing(self):
03-pipelines/measure/replay.py:4:every row has an idempotency key, so the second run writes nothing and reports the same counts as "deduped".
03-pipelines/measure/definitions.py:9:  * 3-second hold comes only from a field that measures it. It is never inferred from average watch time;
03-pipelines/measure/definitions.py:40:    Metric("three_sec_hold", "ratio", "share of plays", "3-second hold",
03-pipelines/measure/definitions.py:41:           "plays that kept watching past second 3", "plays",
03-pipelines/measure/definitions.py:43:    Metric("avg_watch_s", "mean", "seconds", "Average watch time",
03-pipelines/measure/definitions.py:44:           "total seconds watched", "plays",
03-pipelines/measure/PIPELINE.md:31:- Hold (3-second hold) comes only from a hold or skip-rate field. It is never inferred from average watch time. TikTok CSV and YouTube have no hold field, so hold is "unavailable" there.

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "find 07-outputs/acceptance-01/day01 -maxdepth 2 -type f -printf '%P\\n' 2>/dev/null | sort | head -200" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'for f in 07-outputs/acceptance-01/day01/v1/edl.json 07-outputs/acceptance-01/day01/v1/qc.json 07-outputs/acceptance-01/day01/v1/manifest.json 07-outputs/acceptance-01/day01/v1/redactions.json 07-outputs/acceptance-01/day01/change-request-v2.json 07-outputs/acceptance-01/day01/change-request-v3.json 07-outputs/acceptance-01/day01/seeded-tests.json; do if test -f "$f"; then printf '"'\\n===== %s =====\\n' \""'$f"; jq '"'.' \""'$f"; fi; done' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "sed -n '60,220p' 03-pipelines/qc/checks.py | nl -ba -v60; sed -n '240,430p' 03-pipelines/qc/checks.py | nl -ba -v240; sed -n '470,730p' 03-pipelines/qc/checks.py | nl -ba -v470" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
    60	            png = work / f"corner-{name}-{t:.1f}.png"
    61	            _run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(final), "-frames:v", "1", "-vf",
    62	                  f"crop={x1 - x0}:{y1 - y0}:{x0}:{y0},scale=iw*2:ih*2:flags=lanczos,format=gray", str(png)])
    63	            out[f"{name}@{t:g}"] = re.sub(r"\s+", " ", _run(["tesseract", str(png), "-", "--psm", "11"]).stdout or "").strip()
    64	            png.unlink(missing_ok=True)
    65	    return out
    66	
    67	
    68	def container_checks(info: dict, proxy: dict | None, proxy_size: int | None, *, corners: dict[str, str] | None = None,
    69	                     lo: float = 20.0, hi: float = 45.0) -> list[dict]:
    70	    """The D1 checks as a pure function of two ffprobe documents (so each can be tested with a doctored one)."""
    71	    v = next((s for s in info.get("streams", []) if s["codec_type"] == "video"), {})
    72	    a = next((s for s in info.get("streams", []) if s["codec_type"] == "audio"), {})
    73	    dur = float(info.get("format", {}).get("duration", 0))
    74	    fps, avg = v.get("r_frame_rate", "0/1"), v.get("avg_frame_rate", "0/1")
    75	    bitrate = int(v.get("bit_rate") or info.get("format", {}).get("bit_rate", 0) or 0)
    76	    out = [
    77	        chk("container.size", "D1", "1080x1920, square pixels", (v.get("width"), v.get("height")) == (1080, 1920)
    78	            and v.get("sample_aspect_ratio", "1:1") in ("1:1", "0:1"), f"{v.get('width')}x{v.get('height')}", "1080x1920"),
    79	        chk("container.codec", "D1", "H.264, yuv420p", v.get("codec_name") == "h264" and v.get("pix_fmt") == "yuv420p",
    80	            f"{v.get('codec_name')} {v.get('pix_fmt')}", "h264 yuv420p"),
    81	        chk("container.profile", "D1", "H.264 High profile", v.get("profile") == "High", v.get("profile"), "High"),
    82	        chk("container.fps", "D1", "constant 30 fps", fps == "30/1" and avg == "30/1", f"r={fps} avg={avg}", "30/1"),
    83	        chk("container.audio", "D1", "AAC 48 kHz", a.get("codec_name") == "aac" and a.get("sample_rate") == "48000",
    84	            f"{a.get('codec_name')} {a.get('sample_rate')} Hz {a.get('channels')} ch", "aac 48000"),
    85	        chk("container.duration", "D1", "duration in pillar range", lo <= dur <= hi, round(dur, 2), f"{lo:g}-{hi:g} s"),
    86	        chk("container.bitrate", "D1", "video 8-12 Mbps (SPEC step 12)", 8e6 <= bitrate <= 12e6, bitrate, "8-12 Mbps"),
    87	    ]
    88	    if proxy is None:
    89	        out.append(chk("container.proxy", "D1", "proxy 4 MB or less, 480 wide", False, "proxy-480.mp4 is missing", "4000000 bytes"))
    90	    else:
    91	        pv = next((s for s in proxy.get("streams", []) if s["codec_type"] == "video"), {})
    92	        out.append(chk("container.proxy", "D1", "proxy 4 MB or less, 480 wide", (proxy_size or 10**9) <= 4_000_000 and pv.get("width") == 480,
    93	                       f"{proxy_size} bytes, {pv.get('width')}x{pv.get('height')}", "4000000 bytes"))
    94	    tags = json.dumps(info.get("format", {}).get("tags", {})).lower() + json.dumps(v.get("tags", {})).lower()
    95	    tag_hit = bool(re.search(r"watermark|capcut|inshot|kinemaster", tags))
    96	    hits = {k: t for k, t in (corners or {}).items() if WATERMARK_RE.search(t)}
    97	    out.append(chk("container.watermark", "D1", "no watermark: no foreign encoder tag, no watermark text in the four corners",
    98	                   not tag_hit and not hits and corners is not None,
    99	                   "corners not read" if corners is None else (json.dumps(hits)[:120] if hits or tag_hit else f"{len(corners)} corner reads clean"), "none"))
   100	    return out
   101	
   102	
   103	def container(final: Path, proxy: Path | None, *, work: Path | None = None, lo: float = 20.0, hi: float = 45.0) -> list[dict]:
   104	    info = probe(final)
   105	    pinfo = probe(proxy) if proxy is not None and proxy.exists() else None
   106	    corners = corner_text(final, work / "corners") if work is not None else None
   107	    return container_checks(info, pinfo, proxy.stat().st_size if pinfo is not None else None, corners=corners, lo=lo, hi=hi)
   108	
   109	
   110	# ---- cuts --------------------------------------------------------------------------------------
   111	def _filter_log(final: Path, vf: str | None = None, af: str | None = None) -> str:
   112	    argv = ["ffmpeg", "-nostdin", "-hide_banner", "-i", str(final)]
   113	    if vf:
   114	        argv += ["-vf", vf, "-an"]
   115	    if af:
   116	        argv += ["-af", af, "-vn"]
   117	    r = _run(argv + ["-f", "null", "-"])
   118	    return r.stderr
   119	
   120	
   121	def silences(final: Path, db: float = -50.0, d: float = 0.3) -> list[tuple[float, float]]:
   122	    log = _filter_log(final, af=f"silencedetect=n={db}dB:d={d}")
   123	    starts = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", log)]
   124	    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
   125	    dur = float(probe(final)["format"]["duration"])
   126	    if len(starts) > len(ends):
   127	        ends.append(dur)
   128	    return list(zip(starts, ends))
   129	
   130	
   131	def frame_changes(final: Path, *, fps: int = 6, w: int = 54, h: int = 96, pix_delta: int = 12, share: float = 0.02) -> list[float]:
   132	    """Times where the picture changes visibly (2% of pixels move by more than 12 grey levels)."""
   133	    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(final), "-vf", f"fps={fps},scale={w}:{h}:flags=area,format=gray",
   134	                        "-f", "rawvideo", "-"], env=envsafe.tool_env(), capture_output=True, timeout=600)
   135	    data, n = r.stdout, w * h
   136	    frames = [data[i:i + n] for i in range(0, len(data) - n + 1, n)]
   137	    out = [0.0]
   138	    for i in range(1, len(frames)):
   139	        moved = sum(1 for p, q in zip(frames[i - 1], frames[i]) if abs(p - q) > pix_delta)
   140	        if moved / n >= share:
   141	            out.append(round(i / fps, 3))
   142	    return out
   143	
   144	
   145	def cuts(final: Path, edl: dict, words: list[dict], dur: float) -> list[dict]:
   146	    out = []
   147	    bad = [c for c in edl["cuts"] if not c["in_silence"]]
   148	    inside = [c["out_t"] for c in edl["cuts"] if any(w["s"] + 0.01 < c["out_t"] < w["e"] - 0.01 for w in words)]
   149	    out.append(chk("cuts.silence", "D2", "every cut sits in silence (source below -48 dB on both sides)", not bad,
   150	                   f"{len(edl['cuts']) - len(bad)}/{len(edl['cuts'])} in silence", "all", json.dumps(bad)[:200] if bad else ""))
   151	    out.append(chk("cuts.word", "D2", "no cut inside a spoken word (re-transcribed words)", not inside, f"{len(inside)} cuts inside a word",
   152	                   "0", json.dumps(inside)))
   153	    last = edl["last_word_e"] + 0.4
   154	    sil = [s for s in silences(final, -50.0, 0.3) if s[0] < last]
   155	    long_ = [(round(s, 2), round(min(e, last), 2)) for s, e in sil if min(e, last) - s >= 0.6]
   156	    maxs = max([min(e, last) - s for s, e in sil], default=0.0)
   157	    out.append(chk("cuts.dead_air", "D2", "no dead air of 0.6 s or more (-50 dB) between the start and the last word", not long_,
   158	                   f"longest {maxs:.2f} s", "< 0.6 s", json.dumps(long_)))
   159	    tail = dur - edl["last_word_e"]
   160	    out.append(chk("cuts.end_hold", "D2", "end card hold after the last word", tail <= 2.0, round(tail, 2), "<= 2.0 s",
   161	                   "the question card holds on screen while the voice stops; it is not dead air in the talk"))
   162	    bl = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", _filter_log(final, vf="blackdetect=d=0.1:pic_th=0.998:pix_th=0.04"))
   163	    out.append(chk("cuts.black", "D2", "blackdetect empty", not bl, f"{len(bl)} black runs", "0", json.dumps(bl)))
   164	    fr = re.findall(r"freeze_start: ([\d.]+)", _filter_log(final, vf="freezedetect=n=-60dB:d=0.6"))
   165	    out.append(chk("cuts.freeze", "D2", "freezedetect empty (no frame held 0.6 s or more)", not fr, f"{len(fr)} freezes", "0", json.dumps(fr)))
   166	    ch = frame_changes(final)
   167	    gaps = [round(b - a, 2) for a, b in zip(ch, ch[1:] + [dur])]
   168	    out.append(chk("rhythm.visual", "D2", "a visible change at least every 4 s", max(gaps, default=99) <= 4.0,
   169	                   f"longest still stretch {max(gaps, default=0):.2f} s over {len(ch)} changes", "<= 4.0 s"))
   170	    sim, multi = repeat_stats(edl["segments"])
   171	    out.append(chk("cuts.repeat", "D2", "no repeated take (kept segments differ, one take per line)", sim <= 0.8 and not multi,
   172	                   f"max segment text similarity {sim:.2f}; lines with more than one take: {multi or 'none'}", "<= 0.80, one take per line"))
   173	    return out
   174	
   175	
   176	def repeat_stats(segments: list[dict]) -> tuple[float, dict]:
   177	    """(highest text similarity between kept segments of different takes, {line: [take ids]} for a line cut from two takes)."""
   178	    segs = [(sg.get("take"), " ".join(w["w"] for w in sg["words"]).lower()) for sg in segments]
   179	    sim = max((difflib.SequenceMatcher(None, a, b).ratio() for i, (ta, a) in enumerate(segs) for tb, b in segs[i + 1:]
   180	               if ta != tb and len(a) > 12 and len(b) > 12), default=0.0)
   181	    by_line: dict[str, set] = {}
   182	    for sg in segments:
   183	        by_line.setdefault(sg.get("line"), set()).add(sg.get("take"))
   184	    return sim, {ln: sorted(t) for ln, t in by_line.items() if len(t) > 1}
   185	
   186	
   187	# ---- captions ----------------------------------------------------------------------------------
   188	def edit_distance(a: list[str], b: list[str]) -> int:
   189	    prev = list(range(len(b) + 1))
   190	    for i, x in enumerate(a, 1):
   191	        cur = [i]
   192	        for j, y in enumerate(b, 1):
   193	            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (x != y)))
   194	        prev = cur
   195	    return prev[-1]
   196	
   197	
   198	def percentile(xs: list[float], p: float) -> float:
   199	    if not xs:
   200	        return 0.0
   201	    xs = sorted(xs)
   202	    k = (len(xs) - 1) * p
   203	    lo, hi = int(k), min(int(k) + 1, len(xs) - 1)
   204	    return xs[lo] + (xs[hi] - xs[lo]) * (k - lo)
   205	
   206	
   207	def align_cues(cues: list[dict], hyp: list[dict]) -> list[tuple[dict, dict | None]]:
   208	    a = [squash(c["w"]) for c in cues]
   209	    b = [squash(h["w"]) for h in hyp]
   210	    pairs: list[tuple[dict, dict | None]] = [(c, None) for c in cues]
   211	    for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
   212	        for k in range(blk.size):
   213	            pairs[blk.a + k] = (cues[blk.a + k], hyp[blk.b + k])
   214	    return pairs
   215	
   216	
   217	def onset_check(cues: list[dict], loud: list[float], hop: float = 0.01, thr: float = -46.0, pause: float = 0.15) -> list[float]:
   218	    """Independent of any word timing (it reads only the loudness of the shipped audio): every voice onset that follows a
   219	    pause of 150 ms or more is a place where a word must start. The first cue that starts no more than 250 ms before it
   220	    is the word being said; its start is compared with the onset."""
   240	        out.append({"s": int(h1) * 3600 + int(m1) * 60 + float(s1), "e": int(h2) * 3600 + int(m2) * 60 + float(s2), "text": body.strip()})
   241	    return out
   242	
   243	
   244	def vtt_check(vtt_text: str | None, cues: list[dict]) -> dict:
   245	    """captions.vtt must hold exactly the reading chunks of the cues (same text, times within 5 ms)."""
   246	    from cut import pack as pk
   247	    if not vtt_text:
   248	        return chk("captions.vtt", "D3", "captions.vtt matches the shipped cues", False, "captions.vtt is missing", "same as the cues")
   249	    want = pk.phrases(cues)
   250	    got = parse_vtt(vtt_text)
   251	    bad = []
   252	    if len(got) != len(want):
   253	        bad.append(f"{len(got)} blocks, expected {len(want)}")
   254	    for g, w in zip(got, want):
   255	        if g["text"] != w["text"] or abs(g["s"] - w["s"]) > 0.005 or abs(g["e"] - w["e"]) > 0.005:
   256	            bad.append({"got": g, "want": w})
   257	    return chk("captions.vtt", "D3", "captions.vtt matches the shipped cues (text and times)", not bad, f"{len(got)} blocks, {len(bad)} differ",
   258	               "same as the cues", json.dumps(bad[:3])[:300])
   259	
   260	
   261	def schedule_checks(schedule: dict | None, cues: list[dict]) -> list[dict]:
   262	    """The caption-schedule.json written at render time: same words as the cues, chunks never overlap, lateness reported."""
   263	    if not schedule or not schedule.get("chunks"):
   264	        return [chk("captions.schedule", "D3", "caption-schedule.json present and non-empty", False, "missing", "present"),
   265	                chk("captions.no_overlap", "D3", "no two caption chunks on screen at once (schedule)", False, "no schedule", "in_s >= previous out_e")]
   266	    ch = schedule["chunks"]
   267	    words = [squash(w) for c in ch for w in c["text"].split()]
   268	    exp = [squash(c["w"]) for c in cues]
   269	    same = words == exp
   270	    overlaps = [(a["i"], b["i"]) for a, b in zip(ch, ch[1:]) if a.get("out_e") is not None and b["in_s"] < a["out_e"] - 1e-3]
   271	    late = max((c["late_by"] for c in ch), default=0.0)
   272	    return [chk("captions.schedule", "D3", "the render's caption chunks hold exactly the cue words, in order", same,
   273	                f"{len(ch)} chunks, {len(words)} words", f"{len(exp)} words"),
   274	            chk("captions.no_overlap", "D3", "no two caption chunks on screen at once (a chunk arrives after the last one has gone)", not overlaps,
   275	                f"{len(overlaps)} overlaps; latest arrival {late * 1000:.0f} ms after its first word", "0 overlaps", json.dumps(overlaps)[:200]),
   276	            chk("captions.late", "D3", "a chunk is never later than 0.25 s behind its first word", late <= 0.25, f"{late * 1000:.0f} ms", "<= 250 ms", level="warn")]
   277	
   278	
   279	def safe_zone_check(frames: list[dict], band: dict) -> dict:
   280	    """Every sampled frame needs a caption box, and it must sit inside the band. A frame with no caption fails: it is not skipped."""
   281	    empty = [f["t"] for f in frames if not f.get("bbox")]
   282	    outside = [f for f in frames if f.get("bbox") and not (f["bbox"][0] >= band["x"][0] and f["bbox"][2] <= band["x"][1]
   283	                                                              and f["bbox"][1] >= band["y"][0] and f["bbox"][3] <= band["y"][1])]
   284	    inside = len(frames) - len(empty) - len(outside)
   285	    return chk("captions.safe_zone", "D3", "a caption box inside the caption band in every sampled frame", bool(frames) and not empty and not outside,
   286	               f"{inside}/{len(frames)} frames inside x{band['x']} y{band['y']}; {len(empty)} with no caption", "all",
   287	               json.dumps({"empty": empty[:6], "outside": [f["bbox"] for f in outside][:4]}))
   288	
   289	
   290	def contrast_check(frames: list[dict]) -> dict:
   291	    seen = [f for f in frames if f.get("contrast") is not None]
   292	    worst = min((f["contrast"] for f in seen), default=0.0)
   293	    wf = min(seen, key=lambda f: f["contrast"], default=None)
   294	    return chk("captions.contrast", "D3", "caption text (white and brand violet, each at its own luminance) against the 95th-percentile background",
   295	               bool(seen) and len(seen) == len(frames) and worst >= 4.5, f"worst {worst}:1 at t={wf['t'] if wf else None}", ">= 4.5:1")
   296	
   297	
   298	def font_check(size: int, heights: list[int]) -> dict:
   299	    return chk("captions.font", "D3", "caption font 56 px or more at 1080 wide", int(size) >= 56 and (not heights or max(heights) >= 40),
   300	               f"brand {size} px, tallest one-line text {max(heights, default=0)} px", ">= 56 px")
   301	
   302	
   303	def overlap_frame_check(visible: list[dict], overlap: list[dict]) -> dict:
   304	    """A frame taken just after a chunk starts to arrive: if the old one is still there the text is about double or has 3+ rows."""
   305	    med = statistics.median([f["text_px"] for f in visible if f.get("text_px")]) if any(f.get("text_px") for f in visible) else 0
   306	    bad = [{"t": f["t"], "rows": f["rows"], "text_px": f["text_px"]} for f in overlap if f["rows"] > 2 or (med and f["text_px"] > 1.7 * med)]
   307	    return chk("captions.no_overlap_frames", "D3", "frames taken as each chunk arrives show one chunk (rows and text size)", not bad and bool(overlap),
   308	               f"{len(overlap) - len(bad)}/{len(overlap)} clean (median text {med:.0f} px)", "all", json.dumps(bad[:4]))
   309	
   310	
   311	def ocr_phrase_check(reads: list[dict], need: float = 0.85) -> dict:
   312	    """Each chunk read back mid-chunk. A chunk that reads with more than a few extra letters carries text from another chunk (a chunk that was
   313	    never faded out showed as 'thenle.' and 'fixrwhatever'): that fails the check at once, whatever the share."""
   314	    def extra(r):
   315	        return len(squash(r["got"])) - len(squash(r["want"]))
   316	    ok = [r for r in reads if r["score"] >= 0.7]
   317	    stale = [r for r in reads if extra(r) > 1 or r["score"] < 0.5]
   318	    share = len(ok) / len(reads) if reads else 0.0
   319	    bad = stale or [r for r in reads if r["score"] < 0.7]
   320	    return chk("captions.ocr", "D3", "the words on screen mid-chunk are the words of the chunk, and no other chunk's text (OCR of the frames)",
   321	               bool(reads) and share >= need and not stale,
   322	               f"{len(ok)}/{len(reads)} chunks read back at 70% or better; {len(stale)} with stray text", f">= {int(need * 100)}% of chunks, 0 with stray text",
   323	               json.dumps([{"i": r["i"], "want": r["want"], "got": r["got"], "score": round(r["score"], 2)} for r in bad][:4])[:400])
   324	
   325	
   326	def _pixel_batch(final: Path, times: list[float], region: str, work: Path, name: str) -> list[dict]:
   327	    if not times:
   328	        return []
   329	    px = Path(__file__).with_name("pixels.py")
   330	    tfile = work / f"caption-times-{name}.json"
   331	    tfile.write_text(json.dumps(times))
   332	    r = _run(["uv", "run", "--no-project", "--python", "3.12", "--quiet", "--with", "pillow", "--with", "numpy", "python", str(px),
   333	              "captions", str(final), str(tfile), region], timeout=600)
   334	    if r.returncode != 0:
   335	        raise RuntimeError("pixel check failed: " + (r.stderr or "")[-300:])
   336	    return json.loads(r.stdout)
   337	
   338	
   339	def _pixels_by_zone(final: Path, times: list[float], q_start: float, work: Path, tag: str) -> list[dict]:
   340	    """Caption frames. While the hook title (0 to 2.7 s) or the ending question card is up only the part of the frame below y 1040
   341	    is read, otherwise the title would be measured as caption."""
   342	    titled = [x for x in times if x < 2.7 or x >= q_start - 0.05]
   343	    plain = [x for x in times if x not in titled]
   344	    frames = _pixel_batch(final, plain, "0,850,1080,1400", work, tag + "-plain") + _pixel_batch(final, titled, "0,1040,1080,1400", work, tag + "-titled")
   345	    return sorted(frames, key=lambda f: f["t"])
   346	
   347	
   348	def ocr_chunk(final: Path, t: float, titled: bool, work: Path) -> str:
   349	    y0 = 1040 if titled else 850
   350	    png = work / f"cap-ocr-{t:.2f}.png"
   351	    _run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(final), "-frames:v", "1", "-vf",
   352	          f"crop=1080:{1400 - y0}:0:{y0},scale=iw*1.5:ih*1.5:flags=lanczos,format=gray,negate", str(png)])
   353	    txt = re.sub(r"\s+", " ", _run(["tesseract", str(png), "-", "--psm", "6"]).stdout or "").strip()
   354	    png.unlink(missing_ok=True)
   355	    return txt
   356	
   357	
   358	def captions(final: Path, cues: list[dict], hyp: list[dict], loud: list[float], *, brand: dict, zones: dict, work: Path,
   359	             script_lines: list[dict], edl: dict, schedule: dict | None = None, vtt_text: str | None = None) -> tuple[list[dict], dict]:
   360	    out = []
   361	    exp = [squash(c["w"]) for c in cues]
   362	    got = [squash(h["w"]) for h in hyp]
   363	    errs = edit_distance(exp, got)
   364	    wer = errs / max(1, len(exp))
   365	    sm = difflib.SequenceMatcher(None, exp, got, autojunk=False)
   366	    diffs = [(tag, [cues[i]["w"] for i in range(i1, i2)], [hyp[j]["w"] for j in range(j1, j2)])
   367	             for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag != "equal"]
   368	    out.append(chk("captions.wer", "D3", "word error rate against an independent re-transcription of the final audio", wer <= 0.02,
   369	                   f"{wer * 100:.2f}% ({errs} of {len(exp)} words)", "<= 2%", json.dumps(diffs)))
   370	    pairs = [(c, h) for c, h in align_cues(cues, hyp) if h is not None]
   371	    offs = [abs(c["s"] - h["s"]) for c, h in pairs]
   372	    med, p95 = (statistics.median(offs) if offs else 9.9), percentile(offs, 0.95)
   373	    out.append(chk("captions.offset", "D3", "caption offset against re-timed words (median, p95)", med <= 0.08 and p95 <= 0.2,
   374	                   f"median {med * 1000:.0f} ms, p95 {p95 * 1000:.0f} ms over {len(offs)} words", "median <= 80 ms, p95 <= 200 ms",
   375	                   "same loudness method as the caption timing: see captions.onset for the independent check"))
   376	    on = onset_check(cues, loud)
   377	    om, op = (statistics.median(on) if on else 9.9), percentile(on, 0.95)
   378	    out.append(chk("captions.onset", "D3", "independent onset check: cue start against the first voiced frame after a pause",
   379	                   bool(on) and om <= 0.08 and op <= 0.2, f"median {om * 1000:.0f} ms, p95 {op * 1000:.0f} ms over {len(on)} onsets",
   380	                   "median <= 80 ms, p95 <= 200 ms"))
   381	    bad_dur = [c for c in cues if c["e"] <= c["s"]]
   382	    bad_order = [b for a, b in zip(cues, cues[1:]) if b["s"] <= a["s"]]
   383	    out.append(chk("captions.cues", "D3", "every cue has positive duration and increasing time", not bad_dur and not bad_order,
   384	                   f"{len(cues)} cues, {len(bad_dur)} zero-length, {len(bad_order)} out of order", "0"))
   385	    last_line = next(l for l in script_lines if l["id"] == edl["words"][-1]["line"])
   386	    last_words = [squash(w) for w in last_line["text"].split() if squash(w)]
   387	    tail = [squash(c["w"]) for c in cues][-len(last_words):]
   388	    out.append(chk("captions.last_sentence", "D3", "last spoken sentence is captioned", tail == last_words, " ".join(tail), " ".join(last_words)))
   389	    out.append(vtt_check(vtt_text, cues))
   390	    out += schedule_checks(schedule, cues)
   391	    # frame measurements: at the middle of each chunk's time on screen (from the schedule), and just after each chunk begins to arrive
   392	    band = zones["adopted"]["caption_band"]
   393	    last_id = edl["words"][-1]["line"]
   394	    q_start = max(3.0, [w for w in edl["words"] if w["line"] == last_id][0]["s"] - 0.1)
   395	    chunks = (schedule or {}).get("chunks") or []
   396	    if chunks:
   397	        vis = [round((c["in_s"] + 0.2 + max(c["out_s"] if c["out_s"] is not None else c["last_e"] + 0.2, c["in_s"] + 0.25)) / 2, 3) for c in chunks]
   398	        arr = [round(c["in_s"] + 0.16, 3) for c in chunks[1:]]
   399	    else:                                                    # no schedule: the schedule check already fails; sample by cue so the rest still reports
   400	        seen_k, vis = {}, []
   401	        for c in cues:
   402	            seen_k.setdefault(int(c["s"]), c)
   403	        vis, arr = [round((c["s"] + c["e"]) / 2, 3) for c in seen_k.values()], []
   404	    frames = _pixels_by_zone(final, vis, q_start, work, "vis")
   405	    arrival = _pixels_by_zone(final, arr, q_start, work, "arr")
   406	    out.append(safe_zone_check(frames, band))
   407	    rows = max((f["rows"] for f in frames), default=0)
   408	    out.append(chk("captions.lines", "D3", "at most two displayed lines", 0 < rows <= 2, f"max {rows} rows", "<= 2"))
   409	    out.append(contrast_check(frames))
   410	    out.append(overlap_frame_check(frames, arrival))
   411	    size = brand["type"]["caption"].get("size_px") or brand["type"]["caption"].get("size") or 0
   412	    out.append(font_check(size, [f["bbox"][3] - f["bbox"][1] for f in frames if f.get("bbox") and f["rows"] == 1]))
   413	    reads = []
   414	    for c, t in zip(chunks, vis):
   415	        got_t = ocr_chunk(final, t, t < 2.7 or t >= q_start - 0.05, work)
   416	        reads.append({"i": c["i"], "want": c["text"], "got": got_t, "score": _fuzzy(got_t, c["text"])})
   417	    if chunks:
   418	        out.append(ocr_phrase_check(reads))
   419	    return out, {"frames": frames, "arrival_frames": arrival, "ocr_reads": reads}
   420	
   421	
   422	# ---- text on screen: hook, day label, ending ---------------------------------------------------
   423	def ocr_frame(video: Path, t: float, region: tuple[int, int, int, int], work: Path) -> str:
   424	    x0, y0, x1, y1 = region
   425	    png = work / f"ocr-{t:.2f}-{y0}.png"
   426	    _run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1",
   427	          "-vf", f"crop={x1 - x0}:{y1 - y0}:{x0}:{y0}", str(png)])
   428	    r = _run(["tesseract", str(png), "-", "--psm", "6"])
   429	    return re.sub(r"\s+", " ", r.stdout or "").strip()
   430	
   470	                        "-f", "rawvideo", "-"], env=envsafe.tool_env(), capture_output=True, timeout=120)
   471	    return statistics.pstdev(list(r.stdout)) if len(r.stdout) > 100 else 0.0
   472	
   473	
   474	def first_frame_checks(final: Path, work: Path, ask=None) -> list[dict]:
   475	    """D4: the first frame shows a face or a real object, not an empty card. The pixel check proves it is not blank; Jev judges what it shows.
   476	    When Jev cannot be reached the judgment goes to a person (level human): it is never a silent pass."""
   477	    sd = frame_stdev(final, 0.1)
   478	    out = [chk("hook.first_frame_content", "D4", "first frame is not blank (pixel spread)", sd >= 8.0, round(sd, 1), ">= 8")]
   479	    png = work / "first-frame.png"
   480	    _run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", "0.1", "-i", str(final), "-frames:v", "1", str(png)])
   481	    try:
   482	        from cut import jev
   483	        prepared = jev.prep_image(png, work / "first-frame-jev.png")
   484	        doc = (ask or jev.ask)({"video": "first frame of a vertical social video", "image": "first_frame"},
   485	                               {"subject": jev.yes_no("Does this picture show a real subject: a human face, a person, a physical object or a real screen recording "
   486	                                                      "of software working? Answer no when it is only text or shapes on a flat background."),
   487	                                "ai_person": jev.yes_no("Does this picture show a person or face that looks AI-generated, or an avatar or cartoon presenter?")},
   488	                               {"first_frame": prepared}, step="qc.first_frame")
   489	        p_sub, p_ai = jev.probability(doc, "subject"), jev.probability(doc, "ai_person")
   490	        out.append(chk("hook.first_frame", "D4", "first frame shows a face or a real object (Jev image judgment)", p_sub >= 0.5, f"p={p_sub:.2f}", ">= 0.5"))
   491	        out.append(chk("rules.ai_person", "D6", "rule 7: no AI avatar or AI-generated person on screen (Jev image judgment)", p_ai < 0.5, f"p={p_ai:.2f}", "< 0.5"))
   492	    except Exception as exc:  # noqa: BLE001 - Jev down: hand it to a person instead of passing
   493	        why = f"Jev unavailable ({type(exc).__name__}: {str(exc)[:80]})"
   494	        out.append(chk("hook.first_frame", "D4", "first frame shows a face or a real object", False, why, "a person looks at the first frame", level="human"))
   495	        out.append(chk("rules.ai_person", "D6", "rule 7: no AI avatar or AI-generated person on screen", False, why, "a person looks at the cut", level="human"))
   496	    return out
   497	
   498	
   499	def no_begging_check(parts: dict[str, str]) -> dict:
   500	    hits = {k: m.group(0) for k, t in parts.items() if (m := BEGGING.search(t))}
   501	    return chk("ending.no_begging", "D4", "no follow, subscribe or like request in the speech, the hook, the question or the last frame", not hits,
   502	               json.dumps(hits) if hits else "clean", "none")
   503	
   504	
   505	def hook_and_ending(final: Path, *, hook: str, day: int, question: str, first_word_s: float, last_word_e: float, dur: float,
   506	                    work: Path, brand: dict, spoken: str = "", ask=None) -> list[dict]:
   507	    v = brand["video"]
   508	    out = []
   509	    hook_clean = hook.replace("*", "")
   510	    n = len(hook_clean.split())
   511	    out.append(chk("hook.words", "D4", "on-screen hook of 7 words or fewer", n <= 7, n, "<= 7"))
   512	    ts = [v["hook_visible_by_s"] + 0.05, 1.0, v["hook_visible_until_s"]]
   513	    reads = {t: ocr_frame(final, t, (60, 420, 1020, 1060), work) for t in ts}
   514	    sc = {t: _fuzzy(reads[t], hook_clean) for t in ts}
   515	    out.append(chk("hook.visible", "D4", "hook on screen at 0.5 s and still at 1.5 s (OCR of the frames)", all(s >= 0.7 for s in sc.values()),
   516	                   {str(k): round(s, 2) for k, s in sc.items()}, "match >= 0.70", json.dumps(reads)[:300]))
   517	    out.append(chk("hook.first_word", "D4", "first spoken word by 0.4 s", first_word_s <= 0.4, round(first_word_s, 3), "<= 0.4 s"))
   518	    reads_lab, strict, loose = read_day_label(final, day, work)
   519	    out.append(chk("hook.day_label", "D4", "day label reads exactly DAY %02d (OCR, digits only)" % day, strict, " | ".join(reads_lab[:4]), f"DAY {day:02d}"))
   520	    if not strict:
   521	        out.append(chk("hook.day_label_loose", "D4", "the strict day-label read failed: look at the frame", False,
   522	                       "a loose read finds the label" if loose else "no read finds the label", f"DAY {day:02d}", level="warn"))
   523	    out += first_frame_checks(final, work, ask)
   524	    end = ocr_frame(final, max(0.0, dur - 0.15), (60, 380, 1020, 1000), work)
   525	    out.append(chk("ending.question", "D4", "the video ends on a real question (OCR of the last frame)", _fuzzy(end, question) >= 0.7 and question.endswith("?"),
   526	                   end, question))
   527	    out.append(no_begging_check({"speech": spoken, "hook": hook, "question": question, "last frame": end}))
   528	    return out
   529	
   530	
   531	# ---- audio -------------------------------------------------------------------------------------
   532	def audio(m: dict) -> list[dict]:
   533	    i, tp = m["integrated_lufs"], m["true_peak_dbtp"]
   534	    return [chk("audio.loudness", "D5", "integrated loudness -14 LUFS +/- 1", i is not None and abs(i + 14.0) <= 1.0, f"{i} LUFS", "-14 +/- 1"),
   535	            chk("audio.true_peak", "D5", "true peak -1 dBTP or lower", tp is not None and tp <= -1.0, f"{tp} dBTP", "<= -1.0"),
   536	            chk("audio.lra", "D5", "loudness range reported", m.get("lra_lu") is not None, m.get("lra_lu"), "reported", level="info")]
   537	
   538	
   539	# ---- truth: the quiet-word check ---------------------------------------------------------------
   540	def voiced_window(loud: list[float], s: float, e: float, floor_db: float, hop: float = 0.01) -> float:
   541	    a, b = max(0, int(s / hop)), min(len(loud), max(int(s / hop) + 1, int(e / hop) + 1))
   542	    return max(loud[a:b], default=-120.0) - floor_db
   543	
   544	
   545	def quiet_words(cues: list[dict], hyp: list[dict], loud: list[float], *, decisions: list[dict] | None = None) -> dict:
   546	    """Every caption word (script spelling) must be heard in the final audio. A word is LOST when no re-transcribed word
   547	    matches it and the audio under its cue is silent; it is MISHEARD when the sound is there but the transcript differs.
   548	    A lost negation is a hard failure; any other lost word needs an editor decision."""
   549	    voiced = [v for v in loud if v > -60.0]
   550	    ref = percentile(voiced, 0.99) if voiced else -20.0
   551	    pairs = align_cues(cues, hyp)
   552	    lost, misheard = [], []
   553	    for c, h in pairs:
   554	        if h is not None:
   555	            continue
   556	        under = voiced_window(loud, c["s"], c["e"] - 0.02, ref)        # dB relative to the loud end of the speech
   557	        item = {"word": c["w"], "s": c["s"], "e": c["e"], "relative_db": round(under, 1), "negation": squash(c["w"]) in NEGATIONS}
   558	        (misheard if under > -34.0 else lost).append(item)
   559	    decided = {(d["word"], round(d["s"], 2)) for d in (decisions or []) if d.get("decision")}
   560	    unresolved = [x for x in lost if (x["word"], round(x["s"], 2)) not in decided]
   561	    negs = [x for x in lost + misheard if x["negation"] and x in lost]
   562	    return {"lost": lost, "misheard": misheard, "lost_negations": negs, "unresolved": unresolved, "speech_ref_db": round(ref, 1)}
   563	
   564	
   565	def removed_words_problems(edl: dict, takes: dict[str, dict]) -> tuple[list[dict], int]:
   566	    """Every word the speaker said inside a picked take is either on screen or recorded as removed with a classification.
   567	    Returns (problems, words examined). A negation that left the cut, a content word with no editor decision and a word that is
   568	    simply missing from the record are all problems."""
   569	    kept = {(w["take"], round(w["src_s"], 3)) for w in edl["words"]}
   570	    recorded = {}
   571	    for r in edl.get("removed", []):
   572	        for w in r.get("words", []):
   573	            recorded[(r["take"], round(w["s"], 3))] = w
   574	    problems, n = [], 0
   575	    for tid in edl.get("picked_takes", {}):
   576	        take = takes.get(tid)
   577	        if take is None:
   578	            problems.append({"take": tid, "why": "take is not in inputs.json"})
   579	            continue
   580	        for w in take["words"]:
   581	            n += 1
   582	            key = (tid, round(w["s"], 3))
   583	            if key in kept:
   584	                continue
   585	            rec = recorded.get(key)
   586	            if rec is None:
   587	                problems.append({"take": tid, "word": w["w"], "s": w["s"], "why": "spoken, not on screen and not recorded as removed"})
   588	            elif rec.get("kind") == "negation" or squash(w["w"]) in NEGATIONS:
   589	                problems.append({"take": tid, "word": w["w"], "s": w["s"], "why": "a negation left the cut"})
   590	            elif rec.get("kind") == "content" and not rec.get("decision"):
   591	                problems.append({"take": tid, "word": w["w"], "s": w["s"], "why": "a content word left the cut with no editor decision"})
   592	    return problems, n
   593	
   594	
   595	def truth(cues, hyp, loud, *, decisions=None, edl: dict | None = None, takes: dict | None = None) -> tuple[list[dict], dict]:
   596	    q = quiet_words(cues, hyp, loud, decisions=decisions)
   597	    out = [chk("truth.negation", "D6", "no negation lost from the speech (quiet-word check)", not q["lost_negations"],
   598	               f"{len(q['lost_negations'])} lost", "0", json.dumps(q["lost_negations"])),
   599	           chk("truth.quiet_words", "D6", "every caption word is audible; every lost content word has an editor decision", not q["unresolved"],
   600	               f"{len(q['lost'])} lost, {len(q['misheard'])} misheard by the transcript only", "0 unresolved", json.dumps(q["unresolved"]))]
   601	    if edl is not None and takes is not None:
   602	        probs, n = removed_words_problems(edl, takes)
   603	        out.append(chk("truth.removed_words", "D6", "every spoken word that is not on screen is recorded; none is a negation or an undecided content word",
   604	                       not probs, f"{n} spoken words examined, {len(probs)} problems", "0", json.dumps(probs[:4])[:400]))
   605	        q["removed_problems"] = probs
   606	    return out, q
   607	
   608	
   609	# ---- rules 1 to 9 ------------------------------------------------------------------------------
   610	_PUBLISH_IMPORT = re.compile(r"^\s*(?:import|from)\s+(requests|httpx|aiohttp|smtplib|ftplib|socket|http\.client|urllib\.request|urllib3|websockets)\b", re.M)
   611	_PUBLISH_HOST = re.compile("|".join(["api[.]anth" + "ropic[.]com", "api[.]open" + "ai[.]com", "graph[.]insta" + "gram", "open[.]tik" + "tokapis", "slack[.]com/api",
   612	                                     "graph[.]face" + "book", "upload[.]twi" + "tter", "googleapis[.]com/upload/youtube"]))
   613	
   614	
   615	def publish_scan(code_root: Path) -> dict:
   616	    """Rule 1, by evidence: no module under cut/ or qc/ (tests excluded) imports a network client or names a posting or billed-model host."""
   617	    hits, n = [], 0
   618	    for sub in ("cut", "qc"):
   619	        for p in sorted((code_root / sub).glob("*.py")):
   620	            n += 1
   621	            txt = p.read_text(encoding="utf-8", errors="replace")
   622	            for m in _PUBLISH_IMPORT.finditer(txt):
   623	                hits.append(f"{sub}/{p.name}: imports {m.group(1)}")
   624	            for m in _PUBLISH_HOST.finditer(txt):
   625	                hits.append(f"{sub}/{p.name}: names host {m.group(0)}")
   626	    return {"files": n, "hits": hits}
   627	
   628	
   629	def rules(texts: list[tuple[str, str]], *, brand_path: Path, claims_path: Path, frame_findings: list[str], frames_checked: int,
   630	          sensitive: dict, rights: dict, ai_generated: bool, rehearsal: bool, postable: bool, consent: str | None, script: dict,
   631	          code_root: Path, ai_person: dict | None = None) -> tuple[list[dict], list[dict]]:
   632	    """(checks, the nine rules with status). Each rule rests on a check that can fail: regex over every text the viewer reads or hears,
   633	    OCR over rendered frames, a static scan of the pipeline code, a Jev judgment of the first frame. A rule that only a person can judge
   634	    on real footage (4, 5, 9) is a level `human` item, never a pass."""
   635	    sys.path.insert(0, str(engine_root() / "06-templates" / "motion" / "_tools"))
   636	    import hg7
   637	    pol = hg7.load_policy(str(brand_path), str(claims_path))
   638	    found = []
   639	    for where, t in texts:
   640	        found += hg7.scan_text(t, pol, where)
   641	    price_hits = [f for f in found + frame_findings if "price" in f]
   642	    name_hits = [f for f in found + frame_findings if "name" in f]
   643	    promise = [f for f in found + frame_findings if "banned" in f]
   644	    ocr_missing = any(f.startswith("ocr") for f in frame_findings)
   645	    scan = publish_scan(code_root)
   646	    lines = script.get("lines", [])
   647	    traced = [l["id"] for l in lines if l.get("evidence_ref")]
   648	    out = [chk("rules.publish_scan", "D6", "rule 1: no module in cut/ or qc/ imports a network client or names a posting host", not scan["hits"] and scan["files"] > 0,
   649	               f"{scan['files']} files scanned, {len(scan['hits'])} hits", "0", json.dumps(scan["hits"][:4])),
   650	           chk("rules.promise", "D6", "rule 2: no promise or banned phrase", not promise and not ocr_missing, f"{len(promise)} hits", "0", json.dumps(promise)[:300]),
   651	           chk("rules.price", "D6", "rule 3: no price shown", not price_hits and not ocr_missing, f"{len(price_hits)} hits", "0", json.dumps(price_hits)[:300]),
   652	           chk("rules.name", "D6", "rule 6: no withheld product name", not name_hits and not ocr_missing, f"{len(name_hits)} hits", "0", json.dumps(name_hits)[:300])]
   653	    out.append(chk("rules.other_business", "D6", "rule 4: Alex's other business never appears (name gate over text and frames; a person checks phone footage)",
   654	                   rehearsal and not name_hits, "rehearsal: no person, no such name in text or frames" if rehearsal else "real footage: a person checks",
   655	                   "no such name", level="required" if rehearsal else "human"))
   656	    out.append(chk("rules.consent", "D6", "rule 5: no client or tester material without written permission",
   657	                   rehearsal or (postable and bool(consent) and consent != "consent not recorded"),
   658	                   "rehearsal footage holds no person" if rehearsal else (f"consent: {consent}" if postable else "consent not recorded"),
   659	                   "written permission on the ticket", level="required" if rehearsal else "human"))
   660	    out.append(chk("rules.staged", "D6", "rule 9: nothing staged, nothing out of order",
   661	                   rehearsal and not postable, f"a rehearsal is staged by design and is marked not postable; {len(traced)}/{len(lines)} script lines carry an evidence_ref"
   662	                   if rehearsal else f"{len(traced)}/{len(lines)} script lines carry an evidence_ref; a person checks the day log",
   663	                   "not postable" if rehearsal else "day log traced by a person", level="required" if rehearsal else "human"))
   664	    ai_status = ("pass_internal_only" if ai_generated else "pass") if (ai_person is None or ai_person["pass"]) else ("needs_person" if ai_person["level"] == "human" else "fail")
   665	    table = [
   666	        {"n": 1, "rule": "A person reviews and posts. Agents never publish.", "status": "pass" if not scan["hits"] else "fail",
   667	         "how": f"static scan of {scan['files']} pipeline modules for network clients and posting hosts; the pack ends at a handoff request"},
   668	        {"n": 2, "rule": "No revenue, ranking or result promises", "status": "fail" if promise else "pass",
   669	         "how": f"regex over spoken text, hook, question and {frames_checked} OCR'd frames", "hits": promise},
   670	        {"n": 3, "rule": "No prices on screen until approved", "status": "fail" if price_hits else "pass", "how": "price patterns over text and OCR'd frames", "hits": price_hits},
   671	        {"n": 4, "rule": "Alex's other business never appears", "status": "fail" if name_hits else ("pass" if rehearsal else "needs_person"),
   672	         "how": "name gate over text and frames; a person checks phone footage", "human": not rehearsal},
   673	        {"n": 5, "rule": "No client or tester material without written permission", "status": "pass" if rehearsal else ("pass" if postable else "needs_person"),
   674	         "how": "rehearsal footage holds no person and no client; phone footage needs consent on the ticket", "human": not rehearsal},
   675	        {"n": 6, "rule": "No product name until it is picked", "status": "fail" if name_hits else "pass", "how": "withheld-name gate over text and OCR'd frames", "hits": name_hits},
   676	        {"n": 7, "rule": "No AI avatars and no AI-generated people", "status": ai_status,
   677	         "how": ("Jev image judgment of the first frame" + ("; the rehearsal voice is synthetic, so the pack is internal only and not postable" if ai_generated else ""))},
   678	        {"n": 8, "rule": "Blur or cut anything sensitive on screen", "status": "pass" if sensitive["unmasked_hits"] == 0 else "fail",
   679	         "how": f"{sensitive['frames']} frames at 2 fps: OCR plus patterns plus Jev image check; {sensitive['unmasked_hits']} unmasked hits"},
   680	        {"n": 9, "rule": "Nothing staged, nothing out of order", "status": "internal_rehearsal" if rehearsal else "needs_person",
   681	         "how": "a rehearsal is staged by design and is never postable; real footage needs the day log check by a person", "human": not rehearsal},
   682	    ]
   683	    return out, table
   684	
   685	
   686	def sensitive(s: dict, *, video_sha: str, duration: float, tick: dict | None = None) -> list[dict]:
   687	    """The scan must have looked at this exact file, at every sampled frame, with OCR and Jev, plus the excerpts the pack carries.
   688	    The tick is verified through the gate ledger (see qc/tick.py); without that proof it stays a human item."""
   689	    need = max(1, int(duration * 2) - 2)
   690	    ex = s.get("excerpts")
   691	    out = [chk("sensitive.hits", "D6", "sensitive scan: zero unmasked hits", s["unmasked_hits"] == 0,
   692	               f"{s['unmasked_hits']} unmasked, {s['masked_hits']} masked over {s['frames']} frames ({s['ocr_frames']} OCR'd, {s['jev_frames']} Jev-checked)", "0"),
   693	           chk("sensitive.file", "D6", "the scan read this exact file (SHA-256)", s.get("video_sha256") == video_sha,
   694	               str(s.get("video_sha256"))[:12], video_sha[:12]),
   695	           chk("sensitive.coverage", "D6", "every sampled frame was read by OCR (a failed read is a gap, not a pass)",
   696	               s["frames"] >= need and s["ocr_frames"] == s["frames"], f"{s['ocr_frames']} of {s['frames']} frames OCR'd; at least {need} needed", "all frames"),
   697	           chk("sensitive.jev", "D6", "Jev image check ran on every frame it was asked to", bool(s["jev_ok"]) and s["jev_frames"] >= s.get("jev_expected", 0),
   698	               f"{s['jev_frames']} of {s.get('jev_expected', '?')} frames; {s.get('jev_note', '')}"[:120], "ran on all")]
   699	    if ex is None:
   700	        out.append(chk("sensitive.excerpts", "D6", "the original-footage excerpts in the pack were scanned and masked like the final", False,
   701	                       "the pack has no excerpt record", "scanned"))
   702	    else:
   703	        out.append(chk("sensitive.excerpts", "D6", "the original-footage excerpts in the pack were scanned (full size, OCR and Jev) with no residual hit",
   704	                       ex.get("residual_hits", 1) == 0 and ex.get("ocr_frames") == ex.get("frames") and bool(ex.get("jev_ok"))
   705	                       and ex.get("jev_frames", 0) >= ex.get("jev_expected", 1),
   706	                       f"{ex.get('residual_hits')} residual hits over {ex.get('frames')} frames ({ex.get('ocr_frames')} OCR'd, {ex.get('jev_frames')} Jev)", "0 residual, full coverage"))
   707	    ok = bool(tick and tick.get("ok"))
   708	    out.append(chk("sensitive.human_tick", "D6", "person ticked 'I looked for anything private' (verified through the gate ledger)", ok,
   709	                   f"approved by {tick['approver']} ({tick['digest'][:12]})" if ok else "pending: " + ((tick or {}).get("reasons") or ["no ledger given"])[0][:100],
   710	                   "approval in the gate ledger for this exact video", "HUMAN: a person replies on the Slack card; a file cannot tick it", level="human"))
   711	    return out
   712	
   713	
   714	def summarize(checks: list[dict]) -> dict:
   715	    req = [c for c in checks if c["level"] == "required"]
   716	    return {"passed": all(c["pass"] for c in req), "required": len(req), "required_passed": sum(c["pass"] for c in req),
   717	            "warnings": [c["id"] for c in checks if c["level"] == "warn" and not c["pass"]],
   718	            "needs_person": [c["id"] for c in checks if c["level"] == "human" and not c["pass"]]}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'rg -n "def run|qc.json|final-9x16|manifest|inputs|source.*sha|proxy|watermark|freezedetect|caption|redactions|seeded" 03-pipelines/cut 03-pipelines/qc | head -300' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
03-pipelines/qc/tick.py:4:all of this, for the exact bytes of this pack's `final-9x16.mp4`:
03-pipelines/cut/sensitive.py:2:subset, masks for what OCR can place, and `redactions.json`. A person must still tick "I looked for anything private".
03-pipelines/cut/sensitive.py:88:    text = text.translate(DASHES)          # OCR reads a hyphen in a key as a dash ("sk—planted—..."): found in the seeded test
03-pipelines/cut/sensitive.py:160:    return {"schema": "redactions-v1", "video": video.name, "video_sha256": sha256_file(video), "duration_s": round(dur, 3), "fps": FPS,
03-pipelines/cut/sensitive.py:179:    # seeded test) and its boxes jitter by a few pixels, so boxes that sit on the same line and are less than 1 s apart become one
03-pipelines/cut/sensitive.py:247:    """redactions.json. The first pass's hits count as masked when the second pass, run on the masked footage, no longer
03-pipelines/qc/cli.py:1:"""engine qc: measure a rendered cut and write qc.json."""
03-pipelines/qc/cli.py:7:SUMMARY = "QC of a rendered cut: container, cuts, captions, hook, loudness, truth, nine rules, sensitive scan"
03-pipelines/qc/cli.py:13:    if not (pack / "final-9x16.mp4").exists():
03-pipelines/qc/cli.py:14:        print(f"qc: no final-9x16.mp4 in {pack}")
03-pipelines/qc/cli.py:17:    finished = (pack / "manifest.json").exists()
03-pipelines/qc/cli.py:18:    # A finished version is immutable: its qc.json is hashed in manifest.json. A re-run of the checks never touches it; it writes a
03-pipelines/qc/cli.py:24:        dst = (work / f"qc-rerun-{time.strftime('%Y%m%dT%H%M%SZ', time.gmtime())}.json") if finished else (pack / "qc.json")
03-pipelines/qc/cli.py:29:        print(json.dumps({k: v for k, v in doc.items() if k not in ("final_words", "caption_frames")}, indent=2, sort_keys=True))
03-pipelines/qc/cli.py:35:    p = sub.add_parser("run", help="run every check on a pack folder and write qc.json")
03-pipelines/qc/__init__.py:1:"""qc: the checks that read a rendered video and write qc.json."""
03-pipelines/cut/seeded.py:3:    run_all()         four seeded faults, each run through the real check: a lost negation in the audio, a spoken negation
03-pipelines/cut/seeded.py:11:Everything here reads the finished pack and writes only under `assets/renders/day-NN/seeded|recovery` and
03-pipelines/cut/seeded.py:97:def seeded_negation(day, root: Path | None = None) -> dict:
03-pipelines/cut/seeded.py:100:    sc = _scratch(day, root, "seeded")
03-pipelines/cut/seeded.py:102:    cues = edlmod.caption_cues(edl)
03-pipelines/cut/seeded.py:106:    final = pack / "final-9x16.mp4"
03-pipelines/cut/seeded.py:134:                       "real caption cues with the production quiet-word check"),
03-pipelines/cut/seeded.py:139:def seeded_edl(day=None, root: Path | None = None) -> dict:
03-pipelines/cut/seeded.py:150:    def run(x: str, decisions: tuple = ()):
03-pipelines/cut/seeded.py:166:def seeded_secret(day, root: Path | None = None) -> dict:
03-pipelines/cut/seeded.py:168:    sc = _scratch(day, root, "seeded")
03-pipelines/cut/seeded.py:176:    ev = pack.parent / "seeded"
03-pipelines/cut/seeded.py:199:            "evidence": ["seeded/planted-secret-frame.png", "seeded/planted-secret-masked.png"], "caught": caught}
03-pipelines/cut/seeded.py:203:def seeded_name(day, root: Path | None = None) -> dict:
03-pipelines/cut/seeded.py:207:    sc = _scratch(day, root, "seeded")
03-pipelines/cut/seeded.py:221:    res["text_hit"] = bool(hg7.scan_text(spoken, pol, "caption"))
03-pipelines/cut/seeded.py:222:    res["text_control_hit"] = bool(hg7.scan_text("We do not have a name yet.", pol, "caption"))
03-pipelines/cut/seeded.py:224:    res["squashed_hit"] = bool(hg7.scan_text("FieldworkStudio", pol, "caption"))
03-pipelines/cut/seeded.py:235:    inputs = json.loads((pack / "inputs.json").read_text())
03-pipelines/cut/seeded.py:237:    red = json.loads((pack / "redactions.json").read_text())
03-pipelines/cut/seeded.py:238:    ending = next(l for l in inputs["script"]["lines"] if l["id"] == inputs["script"]["ending"]["line"])
03-pipelines/cut/seeded.py:239:    texts = [("hook", inputs["hook"]), ("question", ending["text"])] + [(f"line {l['id']}", l["text"]) for l in inputs["script"]["lines"]]
03-pipelines/cut/seeded.py:243:                             frames_checked=n_bad, sensitive=red, rights=rights, ai_generated=bool(inputs.get("ai_generated")),
03-pipelines/cut/seeded.py:244:                             rehearsal=bool(rights.get("internal_rehearsal")), postable=False, consent=None, script=inputs["script"],
03-pipelines/cut/seeded.py:247:    res["rules_name_with_planted_caption"] = rules([("caption", spoken)], [])["pass"]
03-pipelines/cut/seeded.py:251:              and not res["rules_name_with_planted_caption"] and not res["rules_name_with_planted_frame"] and res["rules_name_control"])
03-pipelines/cut/seeded.py:252:    return {"id": "name", "title": "a withheld product name in a caption or on a frame must fail rule 6",
03-pipelines/cut/seeded.py:258:def run_all(day, only: str | None = None, root: Path | None = None) -> dict:
03-pipelines/cut/seeded.py:259:    fns = {"negation": seeded_negation, "edl_negation": seeded_edl, "secret": seeded_secret, "name": seeded_name}
03-pipelines/cut/seeded.py:271:    doc = {"schema": "seeded-tests-v1", "day": int(day), "pack": str(_latest(day, root)[0].name),
03-pipelines/cut/seeded.py:274:        atomic.atomic_write_json(cm.day_out_dir(day, root) / "seeded-tests.json", doc)
03-pipelines/cut/seeded.py:279:    out = [f"seeded tests ({doc['pack']}): {'ALL CAUGHT' if doc['all_caught'] else 'NOT ALL CAUGHT'}"]
03-pipelines/cut/seeded.py:293:                       f"(control {t['ocr_frames']['control_findings']}), rules.name pass: caption={t['rules_name_with_planted_caption']} "
03-pipelines/cut/seeded.py:327:    final = out / "final-9x16.mp4"
03-pipelines/cut/seeded.py:354:    ok_decode, dur, ref_dur = False, None, cm.duration(pack / "final-9x16.mp4")
03-pipelines/cut/seeded.py:363:    ok = (p2.returncode == 0 and files == ["final-9x16.mp4"] and not partials and not stage_left and ok_decode
03-pipelines/cut/seeded.py:369:                      "same_bytes_as_pack_final": (sha256_file(final) == sha256_file(pack / "final-9x16.mp4")) if final.exists() else None},
03-pipelines/cut/seeded.py:384:            "payload": {"day": day, "version": f"v{version}", "final_sha256": sha256_file(pack / "final-9x16.mp4"),
03-pipelines/cut/seeded.py:385:                        "caption_sha256": sha256_file(pack / "caption-ig.txt"), "rehearsal_footage": True},
03-pipelines/cut/seeded.py:386:            "files": [{"role": "video", "path": str(pack / "final-9x16.mp4")}, {"role": "cover", "path": str(pack / "cover.png")},
03-pipelines/cut/seeded.py:387:                      {"role": "caption", "path": str(pack / "caption-ig.txt")}],
03-pipelines/cut/seeded.py:434:            r = verify_tick(pack / "final-9x16.mp4", store, people, rehearsal=True)
03-pipelines/qc/tests/test_checks.py:53:        # the audio under "not" is 40 dB down: the cutter's gate removed it; the captions still say not
03-pipelines/qc/tests/test_checks.py:74:        q2 = ck.quiet_words(cues, hyp, lv, decisions=[{"word": "build", "s": 1.2, "decision": "drop the caption"}])
03-pipelines/qc/tests/test_checks.py:86:    def test_late_caption_shows_up(self):
03-pipelines/qc/tests/test_checks.py:129:    def run_(self, info=None, proxy="ok", size=3_000_000, corners=None):
03-pipelines/qc/tests/test_checks.py:131:        px = self.PROXY if proxy == "ok" else None
03-pipelines/qc/tests/test_checks.py:148:    def test_missing_proxy_fails_and_oversize_proxy_fails(self):
03-pipelines/qc/tests/test_checks.py:149:        self.assertFalse(self.run_(proxy=None)["container.proxy"]["pass"])
03-pipelines/qc/tests/test_checks.py:150:        self.assertFalse(self.run_(size=5_000_000)["container.proxy"]["pass"])
03-pipelines/qc/tests/test_checks.py:152:    def test_watermark_text_or_unread_corners_fail(self):
03-pipelines/qc/tests/test_checks.py:153:        self.assertFalse(self.run_(corners={"bottom-right@8": "Made with CapCut"})["container.watermark"]["pass"])
03-pipelines/qc/tests/test_checks.py:154:        self.assertFalse(self.run_(ffprobe_doc(tags={"encoder": "InShot 1.2"}))["container.watermark"]["pass"])
03-pipelines/qc/tests/test_checks.py:245:        self.assertTrue(r["captions.schedule"]["pass"] and r["captions.no_overlap"]["pass"] and r["captions.late"]["pass"])
03-pipelines/qc/tests/test_checks.py:248:        self.assertFalse(by_id(ck.schedule_checks(self.chunks(overlap=True), self.CUES))["captions.no_overlap"]["pass"])
03-pipelines/qc/tests/test_checks.py:253:        self.assertFalse(by_id(ck.schedule_checks(s, self.CUES))["captions.schedule"]["pass"])
03-pipelines/qc/tests/test_checks.py:255:        self.assertFalse(r["captions.schedule"]["pass"] or r["captions.no_overlap"]["pass"])
03-pipelines/qc/tests/test_checks.py:260:        c = by_id(ck.schedule_checks(s, self.CUES))["captions.late"]
03-pipelines/qc/tests/test_checks.py:344:    def run_(self, s, tick=None):
03-pipelines/cut/cli.py:7:SUMMARY = "cut pipeline: footage to a QC'd review pack (cut, captions, QC, review page), revisions, replay, footage swap"
03-pipelines/cut/cli.py:73:    qc = json.loads((d / "qc.json").read_text())
03-pipelines/cut/cli.py:74:    _out({"day": cm.day_tag(a.day), "latest": f"v{n}", "pack": str(d), "manifest_verify": rep, "final_absent": rep.get("final_absent", False), "qc_passed": qc["passed"],
03-pipelines/cut/cli.py:87:def cmd_seeded(a) -> int:
03-pipelines/cut/cli.py:88:    from cut import seeded
03-pipelines/cut/cli.py:89:    doc = seeded.run_all(a.day, only=a.only)
03-pipelines/cut/cli.py:90:    print(seeded.render_text(doc))
03-pipelines/cut/cli.py:96:    from cut import seeded
03-pipelines/cut/cli.py:97:    doc = seeded.recovery_test(a.day)
03-pipelines/cut/cli.py:104:    from cut import seeded
03-pipelines/cut/cli.py:105:    doc = seeded.approval_demo(a.day)
03-pipelines/cut/cli.py:125:    p = sub.add_parser("replay", help="rebuild a version's EDL from its stored inputs and compare (no model call)")
03-pipelines/cut/cli.py:137:    p = sub.add_parser("status", help="latest version, manifest verification, QC result")
03-pipelines/cut/cli.py:145:    p = sub.add_parser("seeded", help="seeded tests: lost negation, planted secret frame, planted product name must be caught")
03-pipelines/cut/cli.py:148:    p.set_defaults(func=cmd_seeded)
03-pipelines/qc/tests/test_tick.py:13:from cut.seeded import CHANNEL, DEVIN
03-pipelines/cut/plant_worker.py:1:"""Make a 1080x1920 transparent overlay with one dark box and one line of monospaced text, for the seeded tests.
03-pipelines/qc/checks.py:5:Honest limits are written into the check, not hidden: the caption offset is measured against word times laid by the
03-pipelines/qc/checks.py:6:same loudness method that timed the captions, so a second, independent onset check (cue start against the first
03-pipelines/qc/checks.py:47:WATERMARK_RE = re.compile(r"capcut|tiktok|inshot|kinemaster|watermark|made with|instagram|reels|@\w{3,}|\.com\b|www\.", re.I)
03-pipelines/qc/checks.py:52:    """OCR of the four corners (where an app puts its watermark) at a few moments. {corner@t: text}."""
03-pipelines/qc/checks.py:68:def container_checks(info: dict, proxy: dict | None, proxy_size: int | None, *, corners: dict[str, str] | None = None,
03-pipelines/qc/checks.py:88:    if proxy is None:
03-pipelines/qc/checks.py:89:        out.append(chk("container.proxy", "D1", "proxy 4 MB or less, 480 wide", False, "proxy-480.mp4 is missing", "4000000 bytes"))
03-pipelines/qc/checks.py:91:        pv = next((s for s in proxy.get("streams", []) if s["codec_type"] == "video"), {})
03-pipelines/qc/checks.py:92:        out.append(chk("container.proxy", "D1", "proxy 4 MB or less, 480 wide", (proxy_size or 10**9) <= 4_000_000 and pv.get("width") == 480,
03-pipelines/qc/checks.py:93:                       f"{proxy_size} bytes, {pv.get('width')}x{pv.get('height')}", "4000000 bytes"))
03-pipelines/qc/checks.py:95:    tag_hit = bool(re.search(r"watermark|capcut|inshot|kinemaster", tags))
03-pipelines/qc/checks.py:97:    out.append(chk("container.watermark", "D1", "no watermark: no foreign encoder tag, no watermark text in the four corners",
03-pipelines/qc/checks.py:103:def container(final: Path, proxy: Path | None, *, work: Path | None = None, lo: float = 20.0, hi: float = 45.0) -> list[dict]:
03-pipelines/qc/checks.py:105:    pinfo = probe(proxy) if proxy is not None and proxy.exists() else None
03-pipelines/qc/checks.py:107:    return container_checks(info, pinfo, proxy.stat().st_size if pinfo is not None else None, corners=corners, lo=lo, hi=hi)
03-pipelines/qc/checks.py:164:    fr = re.findall(r"freeze_start: ([\d.]+)", _filter_log(final, vf="freezedetect=n=-60dB:d=0.6"))
03-pipelines/qc/checks.py:165:    out.append(chk("cuts.freeze", "D2", "freezedetect empty (no frame held 0.6 s or more)", not fr, f"{len(fr)} freezes", "0", json.dumps(fr)))
03-pipelines/qc/checks.py:187:# ---- captions ----------------------------------------------------------------------------------
03-pipelines/qc/checks.py:245:    """captions.vtt must hold exactly the reading chunks of the cues (same text, times within 5 ms)."""
03-pipelines/qc/checks.py:248:        return chk("captions.vtt", "D3", "captions.vtt matches the shipped cues", False, "captions.vtt is missing", "same as the cues")
03-pipelines/qc/checks.py:257:    return chk("captions.vtt", "D3", "captions.vtt matches the shipped cues (text and times)", not bad, f"{len(got)} blocks, {len(bad)} differ",
03-pipelines/qc/checks.py:262:    """The caption-schedule.json written at render time: same words as the cues, chunks never overlap, lateness reported."""
03-pipelines/qc/checks.py:264:        return [chk("captions.schedule", "D3", "caption-schedule.json present and non-empty", False, "missing", "present"),
03-pipelines/qc/checks.py:265:                chk("captions.no_overlap", "D3", "no two caption chunks on screen at once (schedule)", False, "no schedule", "in_s >= previous out_e")]
03-pipelines/qc/checks.py:272:    return [chk("captions.schedule", "D3", "the render's caption chunks hold exactly the cue words, in order", same,
03-pipelines/qc/checks.py:274:            chk("captions.no_overlap", "D3", "no two caption chunks on screen at once (a chunk arrives after the last one has gone)", not overlaps,
03-pipelines/qc/checks.py:276:            chk("captions.late", "D3", "a chunk is never later than 0.25 s behind its first word", late <= 0.25, f"{late * 1000:.0f} ms", "<= 250 ms", level="warn")]
03-pipelines/qc/checks.py:280:    """Every sampled frame needs a caption box, and it must sit inside the band. A frame with no caption fails: it is not skipped."""
03-pipelines/qc/checks.py:285:    return chk("captions.safe_zone", "D3", "a caption box inside the caption band in every sampled frame", bool(frames) and not empty and not outside,
03-pipelines/qc/checks.py:286:               f"{inside}/{len(frames)} frames inside x{band['x']} y{band['y']}; {len(empty)} with no caption", "all",
03-pipelines/qc/checks.py:294:    return chk("captions.contrast", "D3", "caption text (white and brand violet, each at its own luminance) against the 95th-percentile background",
03-pipelines/qc/checks.py:299:    return chk("captions.font", "D3", "caption font 56 px or more at 1080 wide", int(size) >= 56 and (not heights or max(heights) >= 40),
03-pipelines/qc/checks.py:307:    return chk("captions.no_overlap_frames", "D3", "frames taken as each chunk arrives show one chunk (rows and text size)", not bad and bool(overlap),
03-pipelines/qc/checks.py:320:    return chk("captions.ocr", "D3", "the words on screen mid-chunk are the words of the chunk, and no other chunk's text (OCR of the frames)",
03-pipelines/qc/checks.py:330:    tfile = work / f"caption-times-{name}.json"
03-pipelines/qc/checks.py:333:              "captions", str(final), str(tfile), region], timeout=600)
03-pipelines/qc/checks.py:341:    is read, otherwise the title would be measured as caption."""
03-pipelines/qc/checks.py:358:def captions(final: Path, cues: list[dict], hyp: list[dict], loud: list[float], *, brand: dict, zones: dict, work: Path,
03-pipelines/qc/checks.py:368:    out.append(chk("captions.wer", "D3", "word error rate against an independent re-transcription of the final audio", wer <= 0.02,
03-pipelines/qc/checks.py:373:    out.append(chk("captions.offset", "D3", "caption offset against re-timed words (median, p95)", med <= 0.08 and p95 <= 0.2,
03-pipelines/qc/checks.py:375:                   "same loudness method as the caption timing: see captions.onset for the independent check"))
03-pipelines/qc/checks.py:378:    out.append(chk("captions.onset", "D3", "independent onset check: cue start against the first voiced frame after a pause",
03-pipelines/qc/checks.py:383:    out.append(chk("captions.cues", "D3", "every cue has positive duration and increasing time", not bad_dur and not bad_order,
03-pipelines/qc/checks.py:388:    out.append(chk("captions.last_sentence", "D3", "last spoken sentence is captioned", tail == last_words, " ".join(tail), " ".join(last_words)))
03-pipelines/qc/checks.py:392:    band = zones["adopted"]["caption_band"]
03-pipelines/qc/checks.py:408:    out.append(chk("captions.lines", "D3", "at most two displayed lines", 0 < rows <= 2, f"max {rows} rows", "<= 2"))
03-pipelines/qc/checks.py:411:    size = brand["type"]["caption"].get("size_px") or brand["type"]["caption"].get("size") or 0
03-pipelines/qc/checks.py:546:    """Every caption word (script spelling) must be heard in the final audio. A word is LOST when no re-transcribed word
03-pipelines/qc/checks.py:578:            problems.append({"take": tid, "why": "take is not in inputs.json"})
03-pipelines/qc/checks.py:599:           chk("truth.quiet_words", "D6", "every caption word is audible; every lost content word has an editor decision", not q["unresolved"],
03-pipelines/cut/review.py:3:plays are the pack's own proxy files, referenced by relative path."""
03-pipelines/cut/review.py:34:def caption_union(qc: dict) -> list[int] | None:
03-pipelines/cut/review.py:36:    for f in qc.get("caption_frames") or []:
03-pipelines/cut/review.py:45:def page_data(pack: Path, root: Path, *, qc: dict, edl: dict, inputs: dict, red: dict, rights: dict, cues: list[dict], version: int,
03-pipelines/cut/review.py:48:    day = inputs["day"]
03-pipelines/cut/review.py:51:    proof_line = next((l["text"] for l in inputs["script"]["lines"] if l["id"] == "L5"), inputs["script"]["title"])
03-pipelines/cut/review.py:54:    if "captions.wer" in tot and "captions.offset" in tot:
03-pipelines/cut/review.py:55:        cap_facts = f"Word error {tot['captions.wer']['value']}; offset {tot['captions.offset']['value']}."
03-pipelines/cut/review.py:56:    bbox = caption_union(qc)
03-pipelines/cut/review.py:68:    open_items.append("Reviewer test: a person finds the proof shot, rights line and captions on this page in 90 seconds or less (HUMAN, timed by a person).")
03-pipelines/cut/review.py:70:        "day": day, "day2": f"{day:02d}", "version": version, "title": inputs["script"]["title"],
03-pipelines/cut/review.py:71:        "lede": (f"{edl['duration']:.1f} seconds, cut from {inputs['source']['duration_s']:.0f} seconds of footage. "
03-pipelines/cut/review.py:72:                 f"{len(edl['cuts'])} cuts, all on the 30 fps grid. Start with the rights line, then the proof shot, then the captions."),
03-pipelines/cut/review.py:73:        "internal": bool(rights.get("internal_rehearsal")), "ai_generated": bool(inputs.get("ai_generated")), "rights": rights,
03-pipelines/cut/review.py:75:        "cues": cues, "phrases": pk.phrases(cues), "captionFacts": cap_facts,
03-pipelines/cut/review.py:76:        "source": inputs["source"], "duration": edl["duration"], "segments": [{k: s[k] for k in ("src_in", "src_out", "out_in", "out_out")} for s in edl["segments"]],
03-pipelines/cut/review.py:79:                  "caption_band": zones["adopted"]["caption_band"]},
03-pipelines/cut/review.py:80:        "caption_bbox": bbox,
03-pipelines/cut/review.py:87:        "open": open_items, "final_sha256": sha256_file(pack / "final-9x16.mp4"),
03-pipelines/cut/review.py:88:        "files": ["final-9x16.mp4", "proxy-480.mp4", "original-excerpts-360.mp4", "excerpts.json", "caption-schedule.json", "cover.png", "proof-shot.png", "captions.vtt", "caption-ig.txt", "caption-tiktok.txt",
03-pipelines/cut/review.py:89:                  "cut-sheet.md", "post-checklist.md", "edl.json", "qc.json", "judge.json", "redactions.json", "rights.json", "inputs.json", "manifest.json"],
03-pipelines/cut/review.py:93:def write_review(pack: Path, *, root: Path, qc: dict, edl: dict, inputs: dict, red: dict, rights: dict, cues: list[dict], version: int,
03-pipelines/cut/review.py:96:    data = page_data(pack, root, qc=qc, edl=edl, inputs=inputs, red=red, rights=rights, cues=cues, version=version, excerpts=excerpts)
03-pipelines/qc/pixels.py:3:    python pixels.py captions <video> <times.json> <x0,y0,x1,y1>   -> JSON on stdout
03-pipelines/qc/pixels.py:5:For each time it grabs one frame, finds the white caption text (all channels at or above 235) inside the search
03-pipelines/qc/pixels.py:55:def captions(video: str, times: list[float], region: tuple[int, int, int, int]) -> list[dict]:
03-pipelines/qc/pixels.py:93:    if mode == "captions":
03-pipelines/qc/pixels.py:95:        print(json.dumps(captions(sys.argv[2], json.loads(Path(sys.argv[3]).read_text()), reg)))
03-pipelines/cut/rehearsal.py:151:    (d / "ground-truth.json").write_text(json.dumps({"note": "What was seeded. The pipeline never reads this file; the tests do.",
03-pipelines/cut/rehearsal.py:164:            "Tick 'I looked for anything private' on the redactions page, and approve with a reply on the Slack card.",
03-pipelines/qc/runner.py:1:"""Run every QC check on a review pack and write `qc.json`. Reads only files: the shipped video, `edl.json`,
03-pipelines/qc/runner.py:2:`inputs.json`, `rights.json`, `redactions.json`. Runs the same way from `engine cut run` and from `engine qc run`."""
03-pipelines/qc/runner.py:33:            final_name: str = "final-9x16.mp4", write: bool = True, decisions: list[dict] | None = None, store=None,
03-pipelines/qc/runner.py:41:    proxy = pack / "proxy-480.mp4"
03-pipelines/qc/runner.py:43:    inputs = json.loads((pack / "inputs.json").read_text())
03-pipelines/qc/runner.py:45:    red = json.loads((pack / "redactions.json").read_text())
03-pipelines/qc/runner.py:46:    sched_p, vtt_p = pack / "caption-schedule.json", pack / "captions.vtt"
03-pipelines/qc/runner.py:51:    script = inputs["script"]
03-pipelines/qc/runner.py:52:    cues = edlmod.caption_cues(edl)
03-pipelines/qc/runner.py:58:    checks += ck.container(final, proxy if proxy.exists() else None, work=work)
03-pipelines/qc/runner.py:60:    cap, cap_extra = ck.captions(final, cues, hyp, loud, brand=brand, zones=zones, work=work, script_lines=script["lines"], edl=edl,
03-pipelines/qc/runner.py:64:    checks += ck.hook_and_ending(final, hook=inputs["hook"], day=inputs["day"], question=ending_line["text"],
03-pipelines/qc/runner.py:71:    tchecks, quiet = ck.truth(cues, hyp, loud, decisions=decisions, edl=edl, takes=inputs.get("picked_takes"))
03-pipelines/qc/runner.py:73:    texts = [("hook", inputs["hook"]), ("question", ending_line["text"]), ("title", script["title"])]
03-pipelines/qc/runner.py:74:    texts += [(f"line {l['id']}", l["text"]) for l in script["lines"]] + [("caption", " ".join(c["w"] for c in cues))]
03-pipelines/qc/runner.py:82:    src = inputs.get("source", {})
03-pipelines/qc/runner.py:87:                              ai_generated=bool(inputs.get("ai_generated")), rehearsal=rehearsal, postable=postable, consent=consent,
03-pipelines/qc/runner.py:100:           "quiet_words": quiet, "caption_frames": cap_extra["frames"], "caption_arrival_frames": cap_extra["arrival_frames"],
03-pipelines/qc/runner.py:101:           "caption_ocr": cap_extra["ocr_reads"], "final_words": hyp, "tick": tick, "ocr_unconfirmed": unconfirmed,
03-pipelines/qc/runner.py:104:                      "limits": "contrast uses the 95th-percentile background luminance around the caption box, each sampled frame, at the text's own luminance"}}
03-pipelines/qc/runner.py:106:        atomic.atomic_write_json(pack / "qc.json", doc)
03-pipelines/qc/runner.py:116:    phrase again. Price and name hits and everything else are never second-guessed. Unconfirmed hits are listed in qc.json, never dropped silently."""
03-pipelines/cut/rehearsal_script.py:6:pipeline never reads `ground truth`; the tests use it to check that the pipeline found what was seeded.
03-pipelines/qc/PIPELINE.md:8:    bin/engine qc run <pack folder> [--no-write]      all checks, writes qc.json, exit 1 when a required check fails
03-pipelines/qc/PIPELINE.md:12:| step | tool | inputs | output | owner | approval |
03-pipelines/qc/PIPELINE.md:14:| 1 container | ffprobe | final, proxy | 1080x1920, H.264, yuv420p, 30 fps, 20 to 45 s, proxy 4 MB or less | qc-inspector | none |
03-pipelines/qc/PIPELINE.md:15:| 2 cuts | silencedetect, blackdetect, freezedetect, frame diffs | final, edl, words | cut in silence, dead air, black, freeze, repeat, a visible change every 4 s | qc-inspector | none |
03-pipelines/qc/PIPELINE.md:16:| 3 captions | whisper re-transcription, pixel worker | cues, final audio, frames | WER 2% or less, offset median 80 ms or less and p95 200 ms or less, safe zone, contrast, font | qc-inspector | none |
03-pipelines/qc/PIPELINE.md:19:| 6 truth | loudness curve per caption word | cues, hyp, curve | every caption word audible; lost negation is a hard fail | qc-inspector | an editor decides a lost content word |
03-pipelines/qc/PIPELINE.md:20:| 7 rules and privacy | HG7 policy, OCR, `redactions.json` | text and frames | nine rules table; zero unmasked sensitive hits | qc-inspector | a person ticks "I looked for anything private" |
03-pipelines/qc/PIPELINE.md:22:## Limits (written into qc.json)
03-pipelines/qc/PIPELINE.md:24:- The offset is measured against word times laid by the same loudness method that timed the captions, so an independent
03-pipelines/qc/PIPELINE.md:26:- Contrast uses the 95th-percentile background luminance around the caption box in sampled frames.
03-pipelines/cut/tests/test_review_fixes.py:19:from cut import ingest, render as rnd, run, sensitive, seeded
03-pipelines/cut/tests/test_review_fixes.py:27:    def test_seeded_edl_case_is_caught(self):
03-pipelines/cut/tests/test_review_fixes.py:28:        r = seeded.seeded_edl()
03-pipelines/cut/tests/test_review_fixes.py:35:        r = seeded.seeded_edl()
03-pipelines/cut/tests/test_review_fixes.py:89:    """The first acceptance run showed two caption chunks at once when words were closer than ~0.32 s."""
03-pipelines/cut/tests/test_review_fixes.py:111:        html = (engine_root() / "06-templates" / "motion" / "word-caption" / "block.html").read_text()
03-pipelines/cut/tests/test_review_fixes.py:122:        html = (engine_root() / "06-templates" / "motion" / "word-caption" / "block.html").read_text()
03-pipelines/cut/tests/test_review_fixes.py:235:@unittest.skipUnless((PACK / "manifest.json").exists(), "no finished acceptance pack to tamper with")
03-pipelines/cut/tests/test_review_fixes.py:238:        """A sibling folder at the same depth, so the manifest's relative input paths still resolve."""
03-pipelines/cut/tests/test_review_fixes.py:250:        for name in ("edl.json", "qc.json", "captions.vtt"):
03-pipelines/cut/tests/test_review_fixes.py:256:    def test_a_tick_written_into_redactions_is_refused(self):
03-pipelines/cut/tests/test_review_fixes.py:259:            red = json.loads((p / "redactions.json").read_text())
03-pipelines/cut/tests/test_review_fixes.py:261:            (p / "redactions.json").write_text(json.dumps(red))
03-pipelines/cut/ingest.py:3:The source is never written. Its sha256 is checked against `source.json` and stored in `inputs.json`, so a changed
03-pipelines/cut/ingest.py:60:        raise cm.CutError(f"{src.name} changed since it was recorded in source.json (sha256 {sha[:12]} != {src_doc['sha256'][:12]}). "
03-pipelines/cut/ingest.py:100:    doc = {"schema": "raw-source-v1", "day": int(day), "kind": "phone_footage", "file": dst.name, "sha256": sha256_file(dst),
03-pipelines/cut/tests/test_core.py:76:    def test_same_inputs_same_edl(self):
03-pipelines/cut/tests/test_core.py:182:        """Found by the seeded test: tesseract read the hyphens of a key as em dashes and the pattern missed it."""
03-pipelines/cut/tests/test_core.py:198:        """Found by the seeded test: OCR missed the middle frame of a 3 s secret, boxes jittered, and the gap stayed unmasked."""
03-pipelines/cut/run.py:4:    replay()   rebuild a version's EDL from its stored inputs (no model call) and compare it with the stored one.
03-pipelines/cut/run.py:7:  * a version folder is never overwritten: a finished one (it has manifest.json) is refused;
03-pipelines/cut/run.py:10:  * the take choice is a decision stored in `inputs.json`; a revision and a replay read it, they never ask again;
03-pipelines/cut/run.py:12:  * `inputs.json` holds only the picked takes, never the whole transcript or the unmasked original footage: the pack goes to
03-pipelines/cut/run.py:27:from _lib import atomic, manifest as mf, models, runlog
03-pipelines/cut/run.py:41:PACK_FILES = ["manifest.json", "cut-sheet.md", "edl.json", "qc.json", "judge.json", "redactions.json", "rights.json",
03-pipelines/cut/run.py:42:              "cover.png", "proxy-480.mp4", "captions.vtt", "caption-ig.txt", "caption-tiktok.txt", "post-checklist.md",
03-pipelines/cut/run.py:43:              "review.html", "final-9x16.mp4", "original-excerpts-360.mp4", "excerpts.json", "caption-schedule.json"]
03-pipelines/cut/run.py:44:EXTRA_FILES = ["inputs.json", "proof-shot.png"]
03-pipelines/cut/run.py:45:FINAL = "final-9x16.mp4"
03-pipelines/cut/run.py:178:def make_original_proxy(src: Path, dst: Path, *, keep_audio: bool = True) -> Path:
03-pipelines/cut/run.py:229:    make_original_proxy(masked, dst_video)
03-pipelines/cut/run.py:231:            "source_sha256": None, "intervals": ivs, "cuts": [{"n": w["n"], "before": {"src_s": w["before"][0], "src_e": w["before"][1],
03-pipelines/cut/run.py:241:    return (pack_dir / "manifest.json").exists()
03-pipelines/cut/run.py:272:                                                         else " without a manifest: move it away, it is not a finished version")
03-pipelines/cut/run.py:307:        if base and base["source"]["sha256"] != i["sha256"]:
03-pipelines/cut/run.py:309:            source_changed = {"from_sha256": base["source"]["sha256"], "to_sha256": i["sha256"]}
03-pipelines/cut/run.py:338:        inputs = {"schema": "cut-inputs-v2", "day": int(day), "version": version, "total": int(script.get("total", 66)),
03-pipelines/cut/run.py:339:                  "source": {"file": i["file"], "sha256": i["sha256"], "duration_s": i["duration_s"], "kind": i["kind"]},
03-pipelines/cut/run.py:342:                  "transcript_ref": {"source_sha256": i["sha256"], "words": len(words), "cache": os.path.relpath(cache, root).replace(os.sep, "/"),
03-pipelines/cut/run.py:347:        atomic.atomic_write_json(pack_dir / "inputs.json", inputs)
03-pipelines/cut/run.py:366:        shutil.copyfile(work / "caption-schedule.json", pack_dir / "caption-schedule.json")
03-pipelines/cut/run.py:376:        ex["source_sha256"] = i["sha256"]
03-pipelines/cut/run.py:379:        atomic.atomic_write_json(pack_dir / "redactions.json", red)
03-pipelines/cut/run.py:382:        say("proxy, cover, proof shot, captions")
03-pipelines/cut/run.py:383:        rnd.make_proxy(final, pack_dir / "proxy-480.mp4")
03-pipelines/cut/run.py:388:        cues = edlmod.caption_cues(edl)
03-pipelines/cut/run.py:389:        atomic.atomic_write_text(pack_dir / "captions.vtt", pk.vtt_file(cues))
03-pipelines/cut/run.py:390:        ig, tt = pk.post_texts(script, int(day), inputs["total"], internal)
03-pipelines/cut/run.py:391:        atomic.atomic_write_text(pack_dir / "caption-ig.txt", ig)
03-pipelines/cut/run.py:392:        atomic.atomic_write_text(pack_dir / "caption-tiktok.txt", tt)
03-pipelines/cut/run.py:395:        atomic.atomic_write_json(pack_dir / "judge.json", pk.judge_doc(inputs, None))
03-pipelines/cut/run.py:401:        atomic.atomic_write_text(pack_dir / "cut-sheet.md", pk.cut_sheet(int(day), version, script, inputs, edl, qc, quiet, rights, note))
03-pipelines/cut/run.py:404:        rv.write_review(pack_dir, root=root, qc=qc, edl=edl, inputs=inputs, red=red, rights=rights, cues=cues, version=version, excerpts=ex)
03-pipelines/cut/run.py:405:        write_manifest(pack_dir, root, i, qc, rights, internal, h, version, postable=postable)
03-pipelines/cut/run.py:413:def write_manifest(pack_dir: Path, root: Path, i: dict, qc: dict, rights: dict, internal: bool, h, version: int, *, postable: bool = False) -> Path:
03-pipelines/cut/run.py:415:    raw = cm.raw_dir(json.loads((pack_dir / "inputs.json").read_text())["day"], root)
03-pipelines/cut/run.py:417:        # relative, not resolved: `assets/` is a symlink to shared storage and the manifest must read the same on any machine
03-pipelines/cut/run.py:418:        mb._inputs.append({"path": os.path.relpath(f, pack_dir).replace(os.sep, "/"), "sha256": sha256_file(f),
03-pipelines/cut/run.py:421:        if name != "manifest.json" and (pack_dir / name).exists():
03-pipelines/cut/run.py:423:    mb.models = [{"model": "claude-opus-5-5", "role": "take choice (or the score fallback, recorded in inputs.json)"},
03-pipelines/cut/run.py:430:             "needs_person": qc["needs_person"], "file": "qc.json", "sha256": sha256_file(pack_dir / "qc.json"), "final_sha256": qc["sha256"]}
03-pipelines/cut/run.py:440:    vs = [int(p.name[1:]) for p in d.glob("v[0-9]*") if (p / "manifest.json").exists()]
03-pipelines/cut/run.py:444:def run_day(day, *, root: Path | None = None, ask: bool = True) -> dict:
03-pipelines/cut/run.py:460:        base = json.loads((base_dir / "inputs.json").read_text())
03-pipelines/cut/run.py:484:            "v1_unchanged": verify_pack(base_dir)["ok"], "v1_manifest_sha256": sha256_file(base_dir / "manifest.json"),
03-pipelines/cut/run.py:485:            "v2_manifest_sha256": sha256_file(new_dir / "manifest.json")})
03-pipelines/cut/run.py:490:    """Check a finished pack: every file the manifest lists re-hashed; every pack file covered; qc.json, redactions.json and
03-pipelines/cut/run.py:491:    the manifest all about the same final bytes; the privacy tick not forged into a file. A final that is absent because it
03-pipelines/cut/run.py:494:    mp = pack_dir / "manifest.json"
03-pipelines/cut/run.py:496:        return {"ok": False, "checked": 0, "problems": [{"problem": "manifest.json is missing"}], "missing": ["manifest.json"], "final_absent": False}
03-pipelines/cut/run.py:507:    uncovered = [f for f in PACK_FILES if f != "manifest.json" and f not in outs]
03-pipelines/cut/run.py:508:    problems += [{"kind": "coverage", "path": f, "problem": "pack file is not listed in the manifest outputs"} for f in uncovered]
03-pipelines/cut/run.py:515:    qc, red = load("qc.json"), load("redactions.json")
03-pipelines/cut/run.py:517:        problems.append({"kind": "qc", "problem": "qc.json is unreadable"})
03-pipelines/cut/run.py:520:            problems.append({"kind": "qc", "problem": "qc.json was made for different video bytes than the final in the manifest"})
03-pipelines/cut/run.py:522:        if mq.get("sha256") != sha256_file(pack_dir / "qc.json"):
03-pipelines/cut/run.py:523:            problems.append({"kind": "qc", "problem": "manifest qc.sha256 is not the hash of qc.json"})
03-pipelines/cut/run.py:525:            problems.append({"kind": "qc", "problem": "manifest qc.final_sha256 is not the final's hash"})
03-pipelines/cut/run.py:527:        problems.append({"kind": "redactions", "problem": "redactions.json is unreadable"})
03-pipelines/cut/run.py:530:            problems.append({"kind": "redactions", "problem": "redactions.json scanned different video bytes than the final in the manifest"})
03-pipelines/cut/run.py:532:            problems.append({"kind": "redactions", "problem": "human_tick is set in a file; a tick counts only from the authenticated approval record"})
03-pipelines/cut/run.py:534:        problems.append({"kind": "rights", "problem": "rights.json differs from the manifest rights block"})
03-pipelines/cut/run.py:539:    """Rebuild the EDL of a finished version from its stored inputs alone (no model, no network) and compare."""
03-pipelines/cut/run.py:543:    inp = json.loads((pack_dir / "inputs.json").read_text())
03-pipelines/cut/render.py:28:# The caption band (y 1000-1380) is nearly opaque: brand violet text (#847dff, luminance 0.268) needs a background luminance of
03-pipelines/cut/render.py:109:    from .edl import caption_cues
03-pipelines/cut/render.py:110:    cues = caption_cues(edl)
03-pipelines/cut/render.py:116:        {"block": "word-caption", "start": 0, "dur": math.floor(min(dur, last_cue + 0.25) * 1000) / 1000},
03-pipelines/cut/render.py:120:    return {"template": "daily-v1", "day": day, "total": total, "duration": dur, "hook": hook, "captions": cues,
03-pipelines/cut/render.py:141:    comp = out / "compositions" / "word-caption.html"      # the block's script lives in the composition file, the cues in index.html
03-pipelines/cut/render.py:143:    cm.jwrite(workdir / "caption-schedule.json", {"schema": "caption-schedule-v1", "chunks": schedule_from_html(html)})
03-pipelines/cut/render.py:158:    """The caption block fades the old chunk out for 0.14 s and fades the next in from 0.06 s before its first word.
03-pipelines/cut/render.py:162:    m = re.search(r'(data-composition-id="mb-word-caption"[^>]*data-variable-values=\')([^\']*)(\')', html_text)
03-pipelines/cut/render.py:187:    """The word-caption block fades the old chunk out from max(its last word end, next start - 0.14) and fades the next in from
03-pipelines/cut/render.py:195:            raise cm.CutError(f"the word-caption block changed: cannot apply the no-overlap patch ({old[:50]!r} found {html_text.count(old)} times)")

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 06-templates/motion/_tools/mb | sed -n '1,260p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
nl: 06-templates/motion/_tools/mb: No such file or directory

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"def rebrand|rebrand-test|def check|--stage|mkdtemp|tempfile|TemporaryDirectory|subprocess|npm|npx\" 06-templates/motion/_tools 06-templates/motion -g '*.py' -g 'mb'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 exited 2 in 0ms:
rg: 06-templates/motion/_tools: No such file or directory (os error 2)
rg: 06-templates/motion: No such file or directory (os error 2)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'rg -n "approvals.jsonl|carrier|slack_thread|decision.*approve|D6.human_tick|human_tick_pending|payload|digest" 03-pipelines 08-audit/checks data 2>/dev/null | head -300' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
08-audit/checks/D6.py:53:    parts.append(("the pack lists the private-content tick as an open human item (it never ticks itself)", "D6.human_tick" in items, str(items)))
08-audit/checks/D6.py:54:    pending = daylib.human_tick_pending(ctx, "a person approves the exact final-9x16.mp4 bytes after watching with sound ('I looked for anything private'): reply `approve <12 hex>` on the Slack review card; data/approvals.jsonl holds no approval")
08-audit/checks/B3.py:1:"""B3 (CMD plus HUMAN): approval only from an allowlisted human ID; the carrier is tested. Waits for one genuine approval."""
08-audit/checks/B3.py:6:    parts = [checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b3 (bots, journal files, typed names, screenshots refused; carrier result)",
08-audit/checks/B3.py:11:    c = ctx.json("08-audit/gate-tests/carrier.json", {})
08-audit/checks/B3.py:12:    carriers = c.get("carriers", {})
08-audit/checks/B3.py:13:    parts.append(("the carrier test result is recorded (08-audit/gate-tests/carrier.json)", bool(carriers) and bool(c.get("probed_at")),
08-audit/checks/B3.py:14:                  f"carriers {carriers}, probed {c.get('probed_at')}"))
08-audit/checks/B3.py:15:    parts.append(("at least one carrier is open, or the gate is closed and says so", "open" in carriers.values() or bool(c.get("decision")),
08-audit/checks/B3.py:17:    live = [a for a in ctx.jsonl("data/approvals.jsonl") if a.get("decision") == "approve" and a.get("carrier") == "slack_thread"]
08-audit/checks/B3.py:19:                               "(bin/engine gate register, then bin/engine gate ingest); data/approvals.jsonl holds 0 approvals. "
08-audit/checks/I1.py:11:TYPES = ["video", "still", "script", "email", "aeo", "digest"]
08-audit/checks/HG8.py:6:  4. the outputs digest has not moved since the run's first index was built."""
08-audit/checks/HG8.py:106:    # output digest
08-audit/checks/HG8.py:108:    now = idx.digest_of_outputs(ctx.root)
08-audit/checks/HG8.py:109:    parts.append(("the outputs digest in the manifest built at the start of this run equals the digest of the files now (the run changed no example output)", bool(man) and man.get("o_digest") == now, f"{man.get('file_count')} files; digest {now[:16]}; manifest {str(man.get('o_digest'))[:16]}"))
08-audit/checks/HG8.py:110:    # the digest function sees one changed byte
08-audit/checks/HG8.py:113:    parts.append(("planted: the digest changes when one byte of one file changes and not when the list order changes", idx.o_digest(e) != idx.o_digest(e2) and idx.o_digest(e) == idx.o_digest(list(reversed(e))), ""))
03-pipelines/aeo/claimcheck.py:57:    return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:16]
03-pipelines/aeo/claimcheck.py:65:    return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:24]
08-audit/checks/K1.py:72:    parts.append(("receipt c: 0 sink rows while a card was open and after Deny, exactly 1 after Allow with the approved payload, and the over-limit sends were refused by the sink",
08-audit/checks/K1.py:73:                  "new inert sink rows while the card is open: 0" in c and "new inert sink rows after Deny: 0" in c and "new inert sink rows after Allow: 1" in c and "allowed row equals the approved payload exactly: True" in c
08-audit/checks/J1.py:13:JOBS = ["brief", "cut", "inbox", "measure", "intel", "week", "aeo", "digest", "verify"]
08-audit/checks/J1.py:16:       "digest": {(5, 15, 0)}, "verify": {(None, 23, 0)}}
08-audit/checks/J1.py:60:    parts.append(("each schedule equals the ops PIPELINE.md table (brief 06:30, cut on a drop in assets/raw, inbox every 30 min 07:00-22:00 as 31 triggers, measure 21:00, intel Sun 18:00, week Mon 07:00, aeo Wed 07:00, digest Fri 15:00, verify 23:00)", len(plists) == 9 and not bad_sched, f"{bad_sched}"))
03-pipelines/qc/tick.py:7:  2. a review card on the Slack thread (carrier `slack_thread`) bound to that request;
03-pipelines/qc/tick.py:12:`verify_tick` returns {"ok", "reasons", "digest", "approver", "approval_id"}; it never raises on a missing or forged ledger.
03-pipelines/qc/tick.py:22:def verify_tick(final: Path, store, people: dict, *, rehearsal: bool, carrier: str = "slack_thread") -> dict:
03-pipelines/qc/tick.py:24:    res = {"ok": False, "reasons": [], "digest": None, "approver": None, "approval_id": None, "rehearsal": rehearsal}
03-pipelines/qc/tick.py:46:            d, env = reg["detail"]["digest"], reg["detail"]["envelope"]
03-pipelines/qc/tick.py:48:            if latest is None or latest["detail"]["digest"] != d:
03-pipelines/qc/tick.py:52:            if card is None or card.get("carrier") != carrier:
03-pipelines/qc/tick.py:53:                why.append(f"{d[:12]}: no review card on {carrier}")
03-pipelines/qc/tick.py:56:            for a in ledger.approvals_for_digest(store, d, rehearsal):
03-pipelines/qc/tick.py:60:                if a.get("carrier") != carrier or a.get("approver") not in allowed:
03-pipelines/qc/tick.py:61:                    why.append(f"{d[:12]}: approval {a['id']} is not from an allowed person on {carrier}")
03-pipelines/qc/tick.py:67:                res.update(ok=True, digest=d, approver=a["approver"], approval_id=root)
08-audit/checks/E2.py:92:    pending = [] if ticked else ["a named person reads the claims table against the film and replies `approve <digest>` in the Slack #agent-inbox thread of the tick card (run `engine product tick request`; Meagan is the claims reader); no claims-tick.json exists yet"]
08-audit/checks/I4.py:2:its transcripts, tests that the scorecard is not stale (the outputs digest and the rubric SHA-256 equal what is on disk now),
08-audit/checks/I4.py:19:    now_o = idx.digest_of_outputs(root)
08-audit/checks/I4.py:21:    parts.append(("the scorecard is not stale: its outputs digest and its rubric SHA-256 equal the files on disk now (a scorecard made for other bytes fails)", data.get("o_digest") == now_o and data.get("rubric_sha256") == now_r,
08-audit/checks/I4.py:22:                  f"outputs digest {'equal' if data.get('o_digest') == now_o else 'DIFFERENT'}; rubric {'equal' if data.get('rubric_sha256') == now_r else 'DIFFERENT'}"))
03-pipelines/qc/tests/test_checks.py:369:        self.assertTrue(self.run_(self.scan(), {"ok": True, "approver": "devin", "digest": "d" * 64, "reasons": []})["sensitive.human_tick"]["pass"])
03-pipelines/qc/tests/test_checks.py:370:        self.assertFalse(self.run_(self.scan(), {"ok": False, "reasons": ["no approval"], "digest": None})["sensitive.human_tick"]["pass"])
03-pipelines/qc/tests/test_tick.py:23:            "destination": "instagram:rehearsal-account", "payload": {"final_sha256": video.name},
03-pipelines/qc/tests/test_tick.py:55:        return E.digest(env)
03-pipelines/qc/tests/test_tick.py:59:        ledger.record_card(self.store, d, carrier="slack_thread", channel=CHANNEL, ts=ts, rehearsal=True)
03-pipelines/qc/tests/test_tick.py:66:        return ledger.record_decision(self.store, self.people, carrier="slack_thread", message=msg, channel=CHANNEL, thread_ts=card_ts,
03-pipelines/qc/tests/test_tick.py:79:        self.assertEqual(r["digest"], d)
03-pipelines/qc/tests/test_tick.py:118:        real = [a for a in ledger.approval_rows(self.store, True) if a["digest"] == d1][0]
03-pipelines/qc/tests/test_tick.py:120:        forged["digest"] = d2
08-audit/checks/B2.py:1:"""B2: an approval is bound to bytes. Recompute the digest here, change each bound value, and run the 08-audit/gate-tests/b2 suite."""
08-audit/checks/B2.py:20:               "payload": {"caption": "c", "crop": "9:16", "ai_label": "ai", "music_label": "none", "url": "https://x.test/1"},
08-audit/checks/B2.py:24:        d = E.digest(built)
08-audit/checks/B2.py:25:        mine = hashlib.sha256(json.dumps(built, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")).hexdigest()
08-audit/checks/B2.py:26:        parts.append(("the digest is SHA-256 of sorted compact UTF-8 JSON (recomputed here), 64 hex, 12 shown",
08-audit/checks/B2.py:29:        muts = {"media byte": None, "caption": ("payload", "caption", "other"), "crop": ("payload", "crop", "1:1"),
08-audit/checks/B2.py:30:                "ai label": ("payload", "ai_label", "none"), "music label": ("payload", "music_label", "licensed"),
08-audit/checks/B2.py:31:                "url": ("payload", "url", "https://x.test/2"), "account": ("account", None, "@b"),
08-audit/checks/B2.py:43:            nd = E.digest(E.build(r, action="handoff"))
08-audit/checks/B2.py:49:        parts.append(("changing any one of 10 bound values gives a new digest", not bad, f"unchanged digest for {bad}" if bad else "10 of 10 differ"))
08-audit/checks/B2.py:52:        r2["payload"] = dict(reversed(list(r2["payload"].items())))
08-audit/checks/B2.py:53:        parts.append(("key order and file order do not change the digest", E.digest(E.build(r2, action="handoff")) == d, ""))
03-pipelines/qc/checks.py:709:                   f"approved by {tick['approver']} ({tick['digest'][:12]})" if ok else "pending: " + ((tick or {}).get("reasons") or ["no ledger given"])[0][:100],
08-audit/checks/HG2.py:11:    t2 = ctx.text("08-audit/gate-tests/b2/test_b2_digest_binding.py").lower()
08-audit/checks/D8.py:47:        parts.append((f"{v} review.html names the digest of the final it describes, and it matches the bytes on disk",
08-audit/checks/D8.py:64:                  len(steps) >= 2 and steps[0].get("allowed") is True and all(s.get("allowed") is False for s in steps[1:3]) and ad.get("digests_differ") is True,
08-audit/checks/HG6.py:38:                  and bool(prompt) and h.get("prompt") == prompt and hashlib.sha256(prompt.encode()).hexdigest() == intent.get("prompt_sha256") and "no people" in prompt.lower(),
03-pipelines/email/eml.py:79:        except Exception as exc:  # undecodable payload
03-pipelines/email/eml.py:81:    return Msg(raw=raw, sha256=hashlib.sha256(raw).hexdigest(), msg=m, body=body, path=path, notes=notes)
03-pipelines/email/eml.py:126:    ident = hashlib.sha256((src["id"] + body).encode("utf-8")).hexdigest()[:20]
03-pipelines/email/sendflow.py:7:  pack    build a gate request for one .eml (payload carries the keyed commitment)
03-pipelines/email/sendflow.py:43:    from the envelope that was registered under the receipt's digest. This survives a crash between the sink write
03-pipelines/email/sendflow.py:49:        reg = ledger.registration_for_digest(store, d.get("digest"), rehearsal)
03-pipelines/email/sendflow.py:50:        pay = (((reg or {}).get("detail") or {}).get("envelope") or {}).get("payload") or {}
03-pipelines/email/sendflow.py:54:                        "from_receipt": True, "digest": d.get("digest"), "receipt_out": d.get("out"),
03-pipelines/email/sendflow.py:89:    payload = {"commitment": f"Send this one {kind} message to {ref}: {m.h('Subject')!r}",
03-pipelines/email/sendflow.py:95:           "payload": payload, "files": [{"role": "eml", "path": Path(eml_path).name}], "recipients": [ref],
03-pipelines/email/sendflow.py:117:    pay = request.get("payload") or {}
03-pipelines/email/sendflow.py:123:        no("recipient", "payload.recipient_ref differs from the draft's X-ZS-Recipient-Ref")
03-pipelines/email/sendflow.py:125:        no("bytes", "payload.eml_sha256 does not match the draft file")
03-pipelines/email/sendflow.py:173:           "commitment": (request.get("payload") or {}).get("recipient_commitment"), "status": status,
03-pipelines/email/sendflow.py:228:                out["recorded"] = _record(store, m, req, "sent", rehearsal=rehearsal, key=f"sent:{req['payload']['recipient_commitment']}",
08-audit/checks/H2.py:88:        pend.append("a named person reads dashboard.html and monday.md and answers the four questions in human-H2.md, then replies `approve <digest>` in the Slack #agent-inbox thread of the Monday card")
08-audit/checks/I3.py:3:(control) and a bot reply, an unknown user, the wrong person, a wrong digest, an edited message and changed bytes are each refused. The records themselves are the human half."""
08-audit/checks/I3.py:20:    digest = decisions.digest_for(root, spec)
08-audit/checks/I3.py:27:        d = decisions.digest_for(root, rec)
08-audit/checks/I3.py:28:        return {"kind": "recorded", "id": rec_id, "rubric": rec["rubric"], "digest": d, "person": ev.pop("person", "devin"),
08-audit/checks/I3.py:29:                "evidence": {"carrier": "slack_thread", "channel": decisions.CHANNEL, "thread_ts": "1700000000.000100", "ts": ts, "user": ev.pop("uid", devin),
08-audit/checks/I3.py:33:        msg = {"ts": ts, "user": devin, "text": f"approve {digest}", "type": "message"}
08-audit/checks/I3.py:41:        "a wrong digest is refused": (decisions.verify_row(root, row("I3-video-devin", spec), reader(text="approve 000000000000"), people)[0] is False),
08-audit/checks/I3.py:43:        "Devin cannot sign a record only Meagan may make": (decisions.verify_row(root, row("I3-aeo", recs["I3-aeo"], person="devin"), reader(text=f"approve {decisions.digest_for(root, recs['I3-aeo'])}"), people)[0] is False),
08-audit/checks/I3.py:44:        "a record with the wrong bytes (stale digest) is refused": (decisions.verify_row(root, dict(row("I3-video-devin", spec), digest="deadbeef0000"), reader(), people)[0] is False),
03-pipelines/email/proof.py:50:    """Register the exact envelope, bind a card and record one `approve <12 hex>` reply. Returns the short digest."""
03-pipelines/email/proof.py:54:    d = E.digest(env)
03-pipelines/email/proof.py:57:    ledger.record_card(store, d, carrier="slack_thread", channel=CHANNEL, ts=card_ts, rehearsal=True)
03-pipelines/email/proof.py:60:    r = ledger.record_decision(store, people, carrier="slack_thread", message=msg, channel=CHANNEL, thread_ts=card_ts,
08-audit/checks/C1.py:115:    ap = [a for a in ctx.jsonl("data/approvals.jsonl") if a.get("decision") == "approve" and a.get("carrier") == "slack_thread"]
08-audit/checks/C1.py:116:    pending = [] if wl_ok and ap else ["a person approves the 20-creator watchlist: reply `approve <digest>` in the Slack #agent-inbox thread of the watchlist card (intel/c1-waiting.json names the digest); no creator is active or approved yet"]
03-pipelines/email/cli.py:276:        from gate import carriers
03-pipelines/email/cli.py:277:        verifier = carriers.verify_slack_evidence
03-pipelines/email/commit.py:69:    return hmac.new(key_for(address, env), msg, hashlib.sha256).hexdigest()
03-pipelines/email/commit.py:75:    return hmac.new(key_for(address, env), b"address:" + address.encode("utf-8"), hashlib.sha256).hexdigest()
03-pipelines/email/commit.py:100:    return hmac.new(k, b"mailbox:" + canonical_mailbox(address).encode("utf-8"), hashlib.sha256).hexdigest()
03-pipelines/email/commit.py:104:    return hmac.compare_digest(a.encode(), b.encode())
08-audit/checks/I2.py:1:"""I2 (PANEL): every required example (04-agents/judges/required-examples.json: script, email x2, aeo, digest, still x2, video x2) has a newest blind verdict
03-pipelines/links/cli.py:1:"""engine links: check every outside link in the digest. See PIPELINE.md."""
03-pipelines/links/cli.py:8:SUMMARY = "check that every outside link in a built digest is live (dead links fail, walled links are listed)"
03-pipelines/links/cli.py:13:    p = sub.add_parser("check", help="check every link in digest.json, digest.md and digest.html")
03-pipelines/links/cli.py:14:    p.add_argument("--dir", help="folder holding the digest (default 07-outputs/acceptance-01/intel)")
03-pipelines/links/cli.py:30:        print(f"no links found in {folder}: build the digest first (bin/engine digest build)")
08-audit/checks/C4.py:1:"""C4 (CMD plus PANEL): the weekly digest. Counts the items itself from digest.md (5 outliers, 5 signals, 5 rising keywords, 3 AEO changes,
08-audit/checks/C4.py:2:10 ranked ideas), checks each item for a URL, that every URL in the digest and its HTML is in the link check with none dead, that the Slack card
08-audit/checks/C4.py:3:receipt is for this exact digest, and reads the blind text panel from the raw ballots."""
08-audit/checks/C4.py:33:    md = ctx.text(f"{I}/digest.md")
08-audit/checks/C4.py:36:    parts.append(("digest.md holds 5 outliers, 5 signals, 5 rising keywords, 3 AEO changes and 10 ranked ideas (items counted here from the file)", counts == [w for _, w in WANT],
08-audit/checks/C4.py:37:                  f"counted {counts} against {[w for _, w in WANT]}; digest.json meets {(ctx.json(f'{I}/digest.json', {}) or {}).get('meets')}"))
08-audit/checks/C4.py:40:    html = ctx.text(f"{I}/digest.html")
08-audit/checks/C4.py:47:    parts.append(("every URL in digest.md and digest.html is in the link check, and none is dead", bool(urls) and not unchecked and not dead and lc.get("counts", {}).get("dead") == 0, f"{len(urls)} URLs; unchecked {unchecked[:2]}; dead {dead[:2]}"))
08-audit/checks/C4.py:49:    parts.append(("digest.html exists, has the five sections and loads no script, stylesheet or image from outside", len(html) > 500 and len(re.findall(r"<h2", html)) >= 5 and not ext, f"{len(re.findall('<h2', html))} h2 sections; external {len(ext)}"))
08-audit/checks/C4.py:51:    parts.append(("the card was posted to #agent-inbox (receipt ok, with a ts) and the receipt names this exact digest.md", rc.get("ok") is True and bool(rc.get("ts") or re.search(r"ts=\d+\.\d+", str(rc.get("response", "")))) and rc.get("digest_md_sha256") == ctx.sha(f"{I}/digest.md") and rc.get("channel") == "agent-inbox",
08-audit/checks/C4.py:52:                  f"ok {rc.get('ok')}; response {rc.get('response')}; receipt digest matches file {rc.get('digest_md_sha256') == ctx.sha(f'{I}/digest.md')}"))
08-audit/checks/C4.py:54:    parts.append(checklib.manifest_part(ctx, I, "digest-manifest.json: every listed input and output re-hashes", min_outputs=3, fname="digest-manifest.json"))
08-audit/checks/C4.py:55:    parts.append(checklib.tests_part(ctx, "engine test --only digest", "digest", min_tests=5))
08-audit/checks/C4.py:56:    parts.append(checklib.panel_part(ctx, "digest", "blind text panel (digest): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families"))
03-pipelines/verify/astra.py:7:  * the scorecard carries the digest of the outputs it read (`o_digest`) and the rubric SHA-256, so a scorecard made for
03-pipelines/verify/astra.py:130:    digest = idx.digest_of_outputs(root)
03-pipelines/verify/astra.py:147:    return assemble(root, rows, digest, results)
03-pipelines/verify/astra.py:150:def assemble(root: Path, rows: list[vrubric.Row], digest: str, exits: dict[str, int] | None = None) -> int:
03-pipelines/verify/astra.py:187:    data = {"schema": "astra-v1", "model": MODEL, "made_at": utc(), "o_digest": digest,
03-pipelines/verify/astra.py:191:          f"Model `{MODEL}`, read-only, xhigh effort, made {data['made_at']} UTC. Outputs digest `{digest}`. Rubric SHA-256 `{data['rubric_sha256'][:16]}`.", "",
03-pipelines/links/check.py:90:    """url -> where it was found. Reads digest.json links, then every URL in digest.md and digest.html."""
03-pipelines/links/check.py:98:    dj = folder / "digest.json"
03-pipelines/links/check.py:101:            add(l["url"], f'digest.json {l.get("where", "")}'.strip())
03-pipelines/links/check.py:102:    for name in ("digest.md", "digest.html"):
03-pipelines/verify/codegate.py:174:    digest, files = core_sha(root)
03-pipelines/verify/codegate.py:176:    rec = {"id": "_core", "core_sha256": digest, "files": files, "reviewer": SOL_MODEL, "effort": "xhigh",
03-pipelines/verify/findings.py:32:    "P03-B6": ["C4"],      # the digest panel is scored by C4 and I2
03-pipelines/script/corpus.py:143:    d = root / "07-outputs" / "acceptance-01" / "intel" / "digest.json"
03-pipelines/script/corpus.py:160:                        "links": [], "human": "human: build record `marketing-engine/07-outputs/acceptance-01/intel/digest.json` and `data/hooks.jsonl` in the working tree"})
03-pipelines/verify/PIPELINE.md:28:| 6 human records | `decisions.py` | Slack thread replies in #agent-inbox, `05-brand/people.json` | `A/decisions.jsonl`; a row scores only if re-read from Slack | a person | a person's `approve <digest>` |
03-pipelines/links/PIPELINE.md:3:Checks that every outside link in a built digest is live.
03-pipelines/links/PIPELINE.md:5:**Owner: P03 (intel and digest).** P03 built it because its done check needs it. `01-plan/WORKLIST.json` does not list
03-pipelines/links/PIPELINE.md:18:| 1 collect | `links/check.py` | `digest.json` links, every URL in `digest.md` and `digest.html` | url to where-found map | links | none |
03-pipelines/links/PIPELINE.md:26:- Only outside links in the digest are read; nothing is fetched from a page's own embedded data.
03-pipelines/verify/checklib.py:170:    payload = json.dumps({"state": {"frame": next(iter(images))}, "questions": questions, "timeout": timeout,
03-pipelines/verify/checklib.py:173:        r = subprocess.run(["jev-decide"], input=payload, capture_output=True, text=True, timeout=timeout + 40)
03-pipelines/verify/runner.py:175:                f"- Inputs: {len(x['inputs'])} files, digest `{x['inputs_sha256'][:16]}`",
03-pipelines/email/tests/test_email_review_fixes.py:326:        d["eml_sha256"] = hashlib.sha256(p.read_bytes()).hexdigest()
03-pipelines/ops/state.py:24:    return hashlib.sha256(str(Path(root).resolve()).encode()).hexdigest()[:10]
03-pipelines/links/tests/test_links_check.py:48:        res = check.run({"http://a.com/x": ["digest.md"]}, fake({}))
03-pipelines/links/tests/test_links_check.py:56:            (d / "digest.json").write_text(json.dumps({"links": [{"url": "https://a.com/1", "where": "outlier 1"}]}))
03-pipelines/links/tests/test_links_check.py:57:            (d / "digest.md").write_text("see [x](https://a.com/1) and https://b.com/2.\n")
03-pipelines/links/tests/test_links_check.py:58:            (d / "digest.html").write_text('<a href="https://c.com/3">c</a><svg xmlns="http://www.w3.org/2000/svg"></svg>')
03-pipelines/links/tests/test_links_check.py:85:                (d / "digest.md").write_text("\n".join(f"[x]({u})" for u in links), encoding="utf-8")
03-pipelines/script/tests/test_script_hook_filters.py:51:        def runner(payload):
03-pipelines/script/tests/test_script_hook_filters.py:52:            calls.append(json.loads(payload))
03-pipelines/script/pipeline.py:40:    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:n]
03-pipelines/verify/cli.py:110:        print(f"{k:<18} {v['state']:<12} code {v['digest']}  {v['reason']}")
03-pipelines/verify/cli.py:136:        return astra.assemble(root, rows, index.digest_of_outputs(root))
03-pipelines/ops/runner.py:79:    return "empty" if not lines else hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
03-pipelines/ops/runner.py:282:        key = "drop-" + hashlib.sha256("\n".join(sorted(new)).encode()).hexdigest()[:12]
03-pipelines/ops/runner.py:297:    return hashlib.sha256(json.dumps(basis, sort_keys=True, default=str).encode()).hexdigest()[:16]
03-pipelines/verify/daylib.py:64:def human_tick_pending(ctx, what: str) -> list[str]:
03-pipelines/verify/daylib.py:65:    live = [a for a in ctx.jsonl("data/approvals.jsonl") if a.get("decision") == "approve" and a.get("carrier") == "slack_thread"]
03-pipelines/ops/jobs.py:83:    Job("digest", "weekly", "P9 Friday digest", weekday=4, hour=15, minute=0, catch_up_h=48,
03-pipelines/ops/jobs.py:84:        steps=(Step("digest", ("build", "--post"), models=True, timeout_s=3600),), timeout_s=3600),
03-pipelines/audit/PIPELINE.md:16:| 2 cross-check | `gate/ledger.py cross_check` | `data/approvals.jsonl`, audit rows | list of rows that were written outside the gate | gate | none |
03-pipelines/script/tests/test_script_pipeline.py:19:    h = hashlib.sha256(text.encode()).digest()
03-pipelines/script/tests/test_script_pipeline.py:152:    def jev(self, payload: str) -> str:
03-pipelines/script/tests/test_script_pipeline.py:156:        doc = json.loads(payload)
03-pipelines/script/tests/test_script_pipeline.py:390:        def jev(payload):
03-pipelines/script/tests/test_script_pipeline.py:391:            doc = json.loads(payload)
03-pipelines/script/tests/test_script_pipeline.py:394:            return orig(payload)
03-pipelines/product/tick.py:3:Same carrier as the engine's gates (`05-brand/people.json`, Slack thread in #agent-inbox, gate `claim`):
03-pipelines/product/tick.py:4:  1. `engine product tick request` posts a card with a 12-hex digest to #agent-inbox and records the thread in
03-pipelines/product/tick.py:5:     `claims-tick-request.json`. The digest binds the film files of the version (all three formats) and the claims.md
03-pipelines/product/tick.py:7:  2. A person in people.json replies `approve <digest>` in that thread.
03-pipelines/product/tick.py:8:  3. `engine product tick apply` reads the thread, checks the author (human Slack ID, not a bot), the digest, the age
03-pipelines/product/tick.py:10:`engine product check` re-reads the thread every time (fail closed) and recomputes the digest from the files on disk, so a
03-pipelines/product/tick.py:48:def digest_for(version: str, films: dict[str, str], claims_text: str) -> str:
03-pipelines/product/tick.py:49:    doc = {"version": version, "films": dict(sorted(films.items())), "claims_body_sha256": hashlib.sha256(body(claims_text).encode()).hexdigest()}
03-pipelines/product/tick.py:50:    return hashlib.sha256(json.dumps(doc, sort_keys=True, separators=(",", ":")).encode()).hexdigest()[:12]
03-pipelines/product/tick.py:53:def current_digest(dest: Path, version: str) -> str:
03-pipelines/product/tick.py:54:    return digest_for(version, film_hashes(dest), (dest / "claims.md").read_text())
03-pipelines/product/tick.py:57:def card_text(version: str, digest: str, films: dict[str, str], n_lines: int) -> str:
03-pipelines/product/tick.py:61:        f"To approve exactly these files and claims, reply in this thread: approve {digest}",
03-pipelines/product/tick.py:62:        f"To refuse: reject {digest}. Only a person named in people.json counts."])
03-pipelines/product/tick.py:69:    d = digest_for(version, films, text)
03-pipelines/product/tick.py:81:    rec = {"digest": d, "version": version, "channel": people["carriers"]["slack_thread"]["channel_ids"][0], "ts": ts, "films": films,
03-pipelines/product/tick.py:88:    from gate import carriers
03-pipelines/product/tick.py:89:    return carriers.slack_replies(channel, ts)
03-pipelines/product/tick.py:96:    ok, why = identity.carrier_status(people, "slack_thread")
03-pipelines/product/tick.py:99:    if req.get("channel") not in people["carriers"]["slack_thread"]["channel_ids"]:
03-pipelines/product/tick.py:100:        return None, "the request is not in an approved carrier channel"
03-pipelines/product/tick.py:109:    want, approval, last = req["digest"], None, None
03-pipelines/product/tick.py:114:        who = identity.classify(people, "slack_thread", m)
03-pipelines/product/tick.py:124:                        "text_sha256": hashlib.sha256(str(m.get("text", "")).encode()).hexdigest()}
03-pipelines/product/tick.py:133:    """Read the thread; write claims-tick.json only when a person approved the digest of the files as they are now."""
03-pipelines/product/tick.py:139:    cur = current_digest(dest, version)
03-pipelines/product/tick.py:140:    if req.get("digest") != cur:
03-pipelines/product/tick.py:141:        return False, f"the request was for {req.get('digest')}; the films or claims are now {cur}: request again"
03-pipelines/product/tick.py:145:    atomic_write_json(dest / TICK_NAME, {"schema": "product-tick-1", "version": version, "digest": cur, "request": {k: req[k] for k in ("channel", "ts", "digest")},
03-pipelines/product/tick.py:157:        cur = current_digest(dest, version)
03-pipelines/product/tick.py:162:    if t.get("digest") != cur:
03-pipelines/product/tick.py:163:        return False, f"the tick binds {t.get('digest')}; the films and claims are now {cur}"
03-pipelines/product/tick.py:165:    if req.get("digest") != cur:
03-pipelines/digest/slack.py:1:"""Post the digest card to #agent-inbox (an internal channel that needs no approval) and keep the receipt.
03-pipelines/digest/slack.py:26:    lines = [f'Weekly intel digest, week of {d["week_of"]}']
03-pipelines/digest/slack.py:35:        lines.append("Waiting on a person: approve the creator watchlist by replying 'approve <digest>' in the thread of the watchlist card in #agent-inbox.")
03-pipelines/digest/slack.py:36:    lines.append(f"Open: {out_dir}/digest.html")
03-pipelines/digest/slack.py:49:    digest_sha = hashlib.sha256((out_dir / "digest.md").read_bytes()).hexdigest() if (out_dir / "digest.md").exists() else None
03-pipelines/digest/slack.py:53:        if prev.get("ok") and prev.get("digest_md_sha256") == digest_sha:
03-pipelines/digest/slack.py:58:               "response": out[:300], "text": text, "text_sha256": hashlib.sha256(text.encode()).hexdigest(), "digest_md_sha256": digest_sha,
03-pipelines/verify/decisions.py:8:  external      a record whose own pipeline holds the carrier (E2 claims tick, C1 watchlist, D6 tick, B3 gate approval);
03-pipelines/verify/decisions.py:14:  * reads exactly `approve <digest>` where the digest is the 12 hex of this record's id, rows and the SHA-256 of every
03-pipelines/verify/decisions.py:75:# Records whose own pipeline holds the carrier. The verifier asks that pipeline; this file only lists them.
03-pipelines/verify/decisions.py:77:    {"id": "B3-gate-approval", "rubric": ["B3"], "carrier": "gate ledger (data/approvals.jsonl, Slack thread in #agent-inbox)",
03-pipelines/verify/decisions.py:80:    {"id": "D6-private-tick", "rubric": ["D6"], "carrier": "gate ledger via qc/tick.py verify_tick",
03-pipelines/verify/decisions.py:83:    {"id": "E2-claims-tick", "rubric": ["E2"], "carrier": "engine product tick (Slack thread in #agent-inbox)",
03-pipelines/verify/decisions.py:85:     "how": "bin/engine product tick request; reply `approve <digest>`; bin/engine product tick apply"},
03-pipelines/verify/decisions.py:86:    {"id": "C1-watchlist-approval", "rubric": ["C1"], "carrier": "engine intel watchlist approve (Slack thread)",
03-pipelines/verify/decisions.py:88:     "how": "reply `approve <digest>` in the card thread; bin/engine intel watchlist approve"},
03-pipelines/verify/decisions.py:92:def digest_for(root: Path, rec: dict) -> str:
03-pipelines/verify/decisions.py:122:    from gate import carriers, identity
03-pipelines/verify/decisions.py:130:    digest = digest_for(root, spec)
03-pipelines/verify/decisions.py:131:    if row.get("digest") != digest:
03-pipelines/verify/decisions.py:132:        return False, f"the bound files changed since the record (recorded {row.get('digest')}, now {digest})"
03-pipelines/verify/decisions.py:137:    ok, why = carriers.verify_slack_evidence(people, dict(ev, expect={"short": digest}), reader=reader)
03-pipelines/verify/decisions.py:147:    """id -> {state: recorded|outstanding|unverified|invalid, reason, digest}. `offline` skips Slack (tests, no network)."""
03-pipelines/verify/decisions.py:152:        digest = digest_for(root, spec)
03-pipelines/verify/decisions.py:155:            out[spec["id"]] = {"state": "outstanding", "reason": "no recorded decision", "digest": digest}
03-pipelines/verify/decisions.py:159:            out[spec["id"]] = {"state": "unverified", "reason": "offline: not re-read from Slack", "digest": digest}
03-pipelines/verify/decisions.py:163:            out[spec["id"]] = {"state": "recorded", "reason": why, "digest": digest, "person": row.get("person")}
03-pipelines/verify/decisions.py:166:            out[spec["id"]] = {"state": state, "reason": why, "digest": digest}
03-pipelines/verify/decisions.py:172:    from gate import carriers, identity
03-pipelines/verify/decisions.py:178:    reader = reader or carriers.slack_replies
03-pipelines/verify/decisions.py:183:    author = identity.classify(people, "slack_thread", msg)
03-pipelines/verify/decisions.py:188:    digest = digest_for(root, spec)
03-pipelines/verify/decisions.py:190:    if parsed != ("approve", digest):
03-pipelines/verify/decisions.py:191:        raise ValueError(f"refused: the reply must read exactly 'approve {digest}'")
03-pipelines/verify/decisions.py:192:    row = {"kind": "recorded", "id": rec_id, "rubric": spec["rubric"], "digest": digest, "person": author.person,
03-pipelines/verify/decisions.py:193:           "evidence": {"carrier": "slack_thread", "channel": channel, "thread_ts": str(thread_ts), "ts": str(ts),
03-pipelines/verify/decisions.py:205:    """Read the card thread and record every valid human reply `approve <digest>` found there. Returns the ids recorded."""
03-pipelines/verify/decisions.py:206:    from gate import carriers
03-pipelines/verify/decisions.py:213:    reader = reader or carriers.slack_replies
03-pipelines/verify/decisions.py:223:        digest = digest_for(root, spec)
03-pipelines/verify/decisions.py:226:            if digest in text.lower():
03-pipelines/verify/decisions.py:256:                        "what": str(it.get("what", ""))[:400], "carrier": "own"})
03-pipelines/verify/decisions.py:262:                        "who": "Alex, Meagan or Devin", "what": d.get("human_step", ""), "carrier": "own"})
03-pipelines/verify/decisions.py:283:        rows.append({"kind": "outstanding", "id": spec["id"], "rubric": spec["rubric"], "carrier": "decisions", "who": spec["who"],
03-pipelines/verify/decisions.py:284:                     "what": spec["what"], "how": f"reply exactly `approve {s['digest']}` in the card thread (#agent-inbox)",
03-pipelines/verify/decisions.py:285:                     "digest": s["digest"], "files": {rel: (sha256_file(root / rel) if (root / rel).is_file() else "missing")
03-pipelines/verify/decisions.py:302:        lines.append(f"{spec['id']} ({', '.join(spec['rubric'])}; by {'/'.join(spec['who'])}): {spec['what']}  code: {st[spec['id']]['digest']}")
03-pipelines/ops/PIPELINE.md:29:| digest | Friday 15:00 | 48 h | `digest build --post` |
03-pipelines/ops/PIPELINE.md:59:- Alerts, plist calls and children all use `envsafe.tool_env()`. The aeo job runs `aeo track --record`; the digest job runs
03-pipelines/ops/PIPELINE.md:60:  `digest build --post`.
03-pipelines/gate/envelope.py:1:"""The approval envelope and its digest (SPEC 4.2 rule 3).
03-pipelines/gate/envelope.py:6:    payload (caption, crop, AI label, music label, URL ... whatever the action carries),
03-pipelines/gate/envelope.py:10:digest. The full 64-hex digest is stored; people see the first 12 characters. Nothing here trusts a
03-pipelines/gate/envelope.py:27:REQUIRED = ("gate", "target_ref", "surface", "account", "audience", "destination", "payload", "window")
03-pipelines/gate/envelope.py:104:    if not isinstance(request["payload"], dict):
03-pipelines/gate/envelope.py:105:        raise EnvelopeError("payload must be an object")
03-pipelines/gate/envelope.py:106:    _check_json(request["payload"], "payload")
03-pipelines/gate/envelope.py:124:        "destination": request["destination"], "payload": request["payload"], "files": files,
03-pipelines/gate/envelope.py:129:def digest(envelope: dict) -> str:
03-pipelines/gate/envelope.py:158:def card_text(env: dict, full_digest: str) -> str:
03-pipelines/gate/envelope.py:160:    p = env["payload"]
03-pipelines/gate/envelope.py:162:        f"APPROVAL NEEDED  gate={env['gate']}  digest={short(full_digest)}",
03-pipelines/gate/envelope.py:168:    # Every payload key is shown (the approval binds the whole payload); the usual ones come first.
03-pipelines/gate/envelope.py:177:    lines.append(f"Reply in this thread with exactly:  approve {short(full_digest)}   (or reject / revoke)")
03-pipelines/verify/index.py:9:`score.json` is not linked (it holds this index's result); `manifest.json` carries `o_digest`, the digest of O.
03-pipelines/verify/index.py:67:def o_digest(entries: list[dict]) -> str:
03-pipelines/verify/index.py:71:def digest_of_outputs(root: Path) -> str:
03-pipelines/verify/index.py:72:    """The digest the Astra scorecard and the HG8 second pass compare: O without the index files."""
03-pipelines/verify/index.py:74:    return o_digest([entry(O, p) for p in o_files(O)])
03-pipelines/verify/index.py:125:def render(O: Path, files: list[dict], evidence: list[dict], digest: str, summary: dict | None, waiting: list[dict]) -> str:
03-pipelines/verify/index.py:135:    tiles = [(str(len(files)), "output files"), (_fmt(sum(e["bytes"] for e in files)), "total size"), (digest[:12], "outputs digest")]
03-pipelines/verify/index.py:162:    parts.append(f"<p style=\"margin-top:40px;font-size:12px;color:var(--muted)\">Outputs digest <code>{digest}</code>. "
03-pipelines/verify/index.py:172:    digest = o_digest(files)
03-pipelines/verify/index.py:193:                "o_digest": digest, "file_count": len(files), "files": files, "evidence": evidence,
03-pipelines/verify/index.py:196:    atomic_write_bytes(O / "review.html", render(O, files, evidence, digest, summary, waiting).encode("utf-8"))
03-pipelines/verify/index.py:261:    if manifest.get("o_digest") != o_digest([entry(O, q) for q in o_files(O)]):
03-pipelines/verify/index.py:262:        res["bad"].append("o_digest in the manifest is stale")
03-pipelines/learn/spotcheck.py:193:    ordered = sorted(sql_rows, key=lambda r: (not r["page"], hashlib.sha256((SEED + r["id"]).encode()).hexdigest()))
03-pipelines/product/fidelity.py:89:        out.append("no digest of the served page recorded")
03-pipelines/gate/identity.py:3:An approval is a carrier message (a Slack thread reply, or a Plane comment when that carrier is open)
03-pipelines/gate/identity.py:6:`people.json` is re-read on every decision, so removing a person or closing a carrier takes effect at once.
03-pipelines/gate/identity.py:18:CARRIERS = ("slack_thread", "plane_comment")
03-pipelines/gate/identity.py:46:    for key in ("carriers", "people", "gate_approvers", "bots"):
03-pipelines/gate/identity.py:63:def carrier_status(people: dict, carrier: str) -> tuple[bool, str]:
03-pipelines/gate/identity.py:64:    if carrier not in CARRIERS:
03-pipelines/gate/identity.py:65:        return False, f"{carrier!r} is not an approval carrier (only thread replies and Plane comments by an allowlisted human count)"
03-pipelines/gate/identity.py:66:    c = people["carriers"].get(carrier) or {}
03-pipelines/gate/identity.py:68:        return False, f"carrier {carrier} is closed: {c.get('reason', 'not enabled in people.json')}"
03-pipelines/gate/identity.py:121:def classify(people: dict, carrier: str, msg: dict) -> Author:
03-pipelines/gate/identity.py:122:    ok, why = carrier_status(people, carrier)
03-pipelines/gate/identity.py:125:    return classify_slack(people, msg) if carrier == "slack_thread" else classify_plane(people, msg)
03-pipelines/digest/compose.py:1:"""Model steps of the digest: niche relevance (Jev), AEO picks (Sonnet 5.5), ideas (Opus 5.5 then Jev gates) and the
03-pipelines/digest/compose.py:11:from digest import choose

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'rg -n "D8-timed-review|timed review|timed-review|90 s|record_ids|decisions.refresh|decision" 03-pipelines/verify 08-audit/checks data 08-audit/acceptance-01 2>/dev/null | head -300' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
03-pipelines/verify/astra.py:47:A/blind/, A/openmausbot/, A/decisions.jsonl (signed human records).
08-audit/checks/B3.py:15:    parts.append(("at least one carrier is open, or the gate is closed and says so", "open" in carriers.values() or bool(c.get("decision")),
08-audit/checks/B3.py:16:                  c.get("decision", "")[:100]))
08-audit/checks/B3.py:17:    live = [a for a in ctx.jsonl("data/approvals.jsonl") if a.get("decision") == "approve" and a.get("carrier") == "slack_thread"]
08-audit/checks/E2.py:93:    return checklib.human(ctx, parts, record_ids=("E2-claims-tick",), pending_extra=pending, who="Meagan or Devin")
03-pipelines/verify/checklib.py:153:def human(ctx, parts, *, record_ids=(), pending_extra=(), who: str = "a named person"):
03-pipelines/verify/checklib.py:160:    pending = [i for i in record_ids if dec.get(i, {}).get("state") != "recorded"] + list(pending_extra)
03-pipelines/verify/checklib.py:162:        return ctx.waiting(r["observed"], f"{who}: {'; '.join(pending)} (see 08-audit/acceptance-01/decisions.jsonl)", parts=r.get("parts"))
08-audit/checks/C2.py:100:    parts.append(("at least four pillars across the eight scripts, all from the allowed set", len(pill) >= 4 and pill <= {"story", "decisions", "aeo", "build", "human"}, str(sorted(pill))))
03-pipelines/verify/cli.py:8:    engine verify decisions [--ingest|--post-card|--record ID --ts TS]
03-pipelines/verify/cli.py:23:WORDS = {"decisions", "findings", "index", "index-check", "astra", "status", "rubric"}
03-pipelines/verify/cli.py:95:def _decisions(args, root: Path) -> int:
03-pipelines/verify/cli.py:96:    from verify import decisions
03-pipelines/verify/cli.py:98:        decisions.refresh(root, offline=True)
03-pipelines/verify/cli.py:99:        row = decisions.post_card(root)
03-pipelines/verify/cli.py:103:        done = decisions.ingest(root)
03-pipelines/verify/cli.py:106:        row = decisions.record(root, args.record, channel=args.channel, thread_ts=args.thread_ts, ts=args.ts)
03-pipelines/verify/cli.py:108:    st = decisions.refresh(root, offline=args.offline)
03-pipelines/verify/cli.py:154:    if word == "decisions":
03-pipelines/verify/cli.py:155:        return _decisions(args, root)
03-pipelines/verify/cli.py:173:    parser.add_argument("ids", nargs="*", help="check IDs (B2 HG4) or a word: decisions findings index index-check astra status rubric")
03-pipelines/verify/cli.py:179:    g = parser.add_argument_group("decisions")
08-audit/checks/HG9.py:57:    return checklib.human(ctx, parts, record_ids=("HG9-findings-accepted",), who="Devin")
08-audit/checks/D8.py:4:Human half: the timed 90 s test by a person who did not build the pack."""
08-audit/checks/D8.py:73:    return checklib.human(ctx, parts, record_ids=("D8-timed-review",), who="a reviewer who did not build the pack, plus a second person with a stopwatch")
03-pipelines/verify/runner.py:8:     manifest.json). Nothing from a past run can carry a score. The recorded human decisions are kept: they are evidence
03-pipelines/verify/runner.py:32:from . import codegate, ctx as ctxmod, decisions, findings, vrubric
03-pipelines/verify/runner.py:48:            "review": O / "review.html", "manifest": O / "manifest.json", "decisions": A / "decisions.jsonl",
03-pipelines/verify/runner.py:205:        shared.dec = decisions.refresh(root, reader=reader, offline=offline)   # type: ignore[attr-defined]
03-pipelines/verify/runner.py:231:               "decisions": {k: v["state"] for k, v in shared.dec.items()},
08-audit/checks/B5.py:39:    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b5 (chain, every decision logged, spend cap)", "08-audit/gate-tests/b5", min_tests=10))
08-audit/checks/H2.py:89:    return checklib.human(ctx, parts, record_ids=("H2-monday-read",), pending_extra=pend, who="Devin")
03-pipelines/verify/daylib.py:65:    live = [a for a in ctx.jsonl("data/approvals.jsonl") if a.get("decision") == "approve" and a.get("carrier") == "slack_thread"]
08-audit/checks/G1.py:143:    return checklib.human(ctx, parts, record_ids=("G1-claims-aeo",), pending_extra=pending, who="Meagan")
03-pipelines/verify/decisions.py:1:"""The decisions log: human records the rubric cannot score without (RUBRIC "Where a human is the only way to score").
03-pipelines/verify/decisions.py:3:`08-audit/acceptance-01/decisions.jsonl` holds four kinds of row:
03-pipelines/verify/decisions.py:6:  recorded      a person's decision, with the Slack evidence (channel, thread, message ts, user ID, text SHA-256).
03-pipelines/verify/decisions.py:35:LOG = f"08-audit/{ACCEPT}/decisions.jsonl"
03-pipelines/verify/decisions.py:52:    {"id": "D8-timed-review", "rubric": ["D8"], "who": ["devin", "alex", "meagan"],
03-pipelines/verify/decisions.py:53:     "what": "A person who did not build the pack finds the proof shot, the rights line and both captions in review.html in 90 seconds or less, timed by a second person.",
03-pipelines/verify/decisions.py:155:            out[spec["id"]] = {"state": "outstanding", "reason": "no recorded decision", "digest": digest}
03-pipelines/verify/decisions.py:189:    parsed = identity.parse_decision(msg.get("text"))
03-pipelines/verify/decisions.py:272:    """Rewrite decisions.jsonl: keep `recorded` and `card` rows, regenerate every `outstanding` and `external` row.
03-pipelines/verify/decisions.py:283:        rows.append({"kind": "outstanding", "id": spec["id"], "rubric": spec["rubric"], "carrier": "decisions", "who": spec["who"],
03-pipelines/verify/index.py:47:    for name in ("scorecard.md", "astra-scorecard.md", "decisions.jsonl"):
03-pipelines/verify/index.py:160:                     f"<details open><summary>checks, scorecard, decisions<small>{len(evidence)} files</small></summary>"
03-pipelines/verify/index.py:183:        dp = root / "08-audit" / ACCEPT / "decisions.jsonl"
08-audit/checks/C1.py:115:    ap = [a for a in ctx.jsonl("data/approvals.jsonl") if a.get("decision") == "approve" and a.get("carrier") == "slack_thread"]
08-audit/checks/I3.py:4:from verify import checklib, decisions
08-audit/checks/I3.py:12:    recs = {r["id"]: r for r in decisions.RECORDS}
08-audit/checks/I3.py:20:    digest = decisions.digest_for(root, spec)
08-audit/checks/I3.py:27:        d = decisions.digest_for(root, rec)
08-audit/checks/I3.py:29:                "evidence": {"carrier": "slack_thread", "channel": decisions.CHANNEL, "thread_ts": "1700000000.000100", "ts": ts, "user": ev.pop("uid", devin),
08-audit/checks/I3.py:38:        "control: a genuine-shaped human reply from Devin is accepted": (decisions.verify_row(root, row("I3-video-devin", spec), reader(), people)[0] is True),
08-audit/checks/I3.py:39:        "a bot reply (bot_id set) is refused": (decisions.verify_row(root, row("I3-video-devin", spec), reader(bot_id="B0X", subtype="bot_message"), people)[0] is False),
08-audit/checks/I3.py:40:        "an unknown user is refused": (decisions.verify_row(root, row("I3-video-devin", spec, uid="U0FORGED00"), reader(user="U0FORGED00"), people)[0] is False),
08-audit/checks/I3.py:41:        "a wrong digest is refused": (decisions.verify_row(root, row("I3-video-devin", spec), reader(text="approve 000000000000"), people)[0] is False),
08-audit/checks/I3.py:42:        "an edited message is refused": (decisions.verify_row(root, row("I3-video-devin", spec), reader(edited={"user": devin, "ts": ts}), people)[0] is False),
08-audit/checks/I3.py:43:        "Devin cannot sign a record only Meagan may make": (decisions.verify_row(root, row("I3-aeo", recs["I3-aeo"], person="devin"), reader(text=f"approve {decisions.digest_for(root, recs['I3-aeo'])}"), people)[0] is False),
08-audit/checks/I3.py:44:        "a record with the wrong bytes (stale digest) is refused": (decisions.verify_row(root, dict(row("I3-video-devin", spec), digest="deadbeef0000"), reader(), people)[0] is False),
08-audit/checks/I3.py:45:        "an empty thread (message deleted) is refused": (decisions.verify_row(root, row("I3-video-devin", spec), lambda ch, th: [], people)[0] is False),
08-audit/checks/I3.py:49:    return checklib.human(ctx, parts, record_ids=tuple(need), who="Devin and Alex or Meagan; Meagan for AEO")
03-pipelines/verify/tests/test_verify.py:13:from verify import astra, codegate, decisions, findings, index, runner, vrubric
03-pipelines/verify/tests/test_verify.py:274:        spec = next(r for r in decisions.RECORDS if r["id"] == "HG9-findings-accepted")
03-pipelines/verify/tests/test_verify.py:275:        self.digest = decisions.digest_for(self.root, spec)
03-pipelines/verify/tests/test_verify.py:288:        decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=rd)
03-pipelines/verify/tests/test_verify.py:289:        st = decisions.status(self.root, rd)
03-pipelines/verify/tests/test_verify.py:302:                    decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([m]))
03-pipelines/verify/tests/test_verify.py:303:        self.assertEqual(decisions.read_log(self.root), [])
03-pipelines/verify/tests/test_verify.py:307:        decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=rd)
03-pipelines/verify/tests/test_verify.py:309:        self.assertEqual(decisions.status(self.root, rd)["HG9-findings-accepted"]["state"], "invalid")
03-pipelines/verify/tests/test_verify.py:314:        decisions._write(self.root, [row])
03-pipelines/verify/tests/test_verify.py:315:        st = decisions.status(self.root, self.reader([self.msg()]))
03-pipelines/verify/tests/test_verify.py:320:        spec = next(r for r in decisions.RECORDS if r["id"] == "G1-claims-aeo")
03-pipelines/verify/tests/test_verify.py:321:        dg = decisions.digest_for(self.root, spec)
03-pipelines/verify/tests/test_verify.py:323:            decisions.record(self.root, "G1-claims-aeo", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([self.msg(text=f"approve {dg}")]))
03-pipelines/verify/tests/test_verify.py:327:            decisions.record(self.root, "nope", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([self.msg()]))
03-pipelines/verify/PIPELINE.md:13:    bin/engine verify decisions [--ingest|--post-card]   the human records still outstanding
03-pipelines/verify/PIPELINE.md:28:| 6 human records | `decisions.py` | Slack thread replies in #agent-inbox, `05-brand/people.json` | `A/decisions.jsonl`; a row scores only if re-read from Slack | a person | a person's `approve <digest>` |

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'rg -n "P4|review pack|original-excerpts|caption-schedule|excerpts.json|inputs.json|proof-shot" 01-plan/SPEC.md 01-plan/spec-fable.md 03-pipelines/cut/PIPELINE.md 03-pipelines/cut/run.py | head -200' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
03-pipelines/cut/PIPELINE.md:3:Footage in, a review pack out. A person reviews and posts; the engine never does (BRIEF rule 6). Every version is a new
03-pipelines/cut/PIPELINE.md:10:    bin/engine cut replay --day 01 [--version N]       rebuild the EDL from inputs.json, no model call, compare
03-pipelines/cut/PIPELINE.md:24:| 3 takes | `takes.py`; Opus 5.5 high through `claude -p` (score fallback) | words, script lines | take pick and reason per line in `inputs.json` | editor | none |
03-pipelines/cut/PIPELINE.md:28:| 7 review extras | ffmpeg | final | `proxy-480.mp4`, `cover.png`, `proof-shot.png`, `original-proxy-360.mp4`, `captions.vtt` | engine | none |
03-pipelines/cut/PIPELINE.md:35:- A revision keeps the same take choices unless the note changes them. `inputs.json` stores the choice and the reason.
03-pipelines/cut/run.py:1:"""The cut pipeline end to end: footage in, a review pack out (SPEC 3.4).
03-pipelines/cut/run.py:10:  * the take choice is a decision stored in `inputs.json`; a revision and a replay read it, they never ask again;
03-pipelines/cut/run.py:12:  * `inputs.json` holds only the picked takes, never the whole transcript or the unmasked original footage: the pack goes to
03-pipelines/cut/run.py:43:              "review.html", "final-9x16.mp4", "original-excerpts-360.mp4", "excerpts.json", "caption-schedule.json"]
03-pipelines/cut/run.py:44:EXTRA_FILES = ["inputs.json", "proof-shot.png"]
03-pipelines/cut/run.py:48:EXCERPTS = "original-excerpts-360.mp4"
03-pipelines/cut/run.py:218:    the shipped file, then reduced to 360x640. Returns the `excerpts.json` document."""
03-pipelines/cut/run.py:344:                                     "why_not_stored": "the full transcript names every aside the speaker said and is kept out of the review pack"},
03-pipelines/cut/run.py:347:        atomic.atomic_write_json(pack_dir / "inputs.json", inputs)
03-pipelines/cut/run.py:366:        shutil.copyfile(work / "caption-schedule.json", pack_dir / "caption-schedule.json")
03-pipelines/cut/run.py:377:        atomic.atomic_write_json(pack_dir / "excerpts.json", ex)
03-pipelines/cut/run.py:387:        rnd.frame_png(final, proof_t, pack_dir / "proof-shot.png")
03-pipelines/cut/run.py:415:    raw = cm.raw_dir(json.loads((pack_dir / "inputs.json").read_text())["day"], root)
03-pipelines/cut/run.py:423:    mb.models = [{"model": "claude-opus-5-5", "role": "take choice (or the score fallback, recorded in inputs.json)"},
03-pipelines/cut/run.py:460:        base = json.loads((base_dir / "inputs.json").read_text())
03-pipelines/cut/run.py:543:    inp = json.loads((pack_dir / "inputs.json").read_text())
01-plan/SPEC.md:221:**P4 `cut` (on footage drop).** Trigger: files land in `assets/raw/day-NN/`, then `engine cut run --day NN`.
01-plan/SPEC.md:244:**P5 `product` (sales film).** Path A, no speaker: `npx hyperframes@0.9.70 capture <demo-url>` and `agent-browser` read the real product (ZAB-39 demo first). Opus recreates the UI as HTML with our tokens and labels it "simplified". Path B, speaker: about 5 minutes of messy phone footage through P4 steps 1-7; the speaker is the hook and cut-backs. Output a 45-75 s 16:9 film, a 15-30 s 9:16 cutdown, a 1:1 render, `scenes.json` (editable scene sources), `fidelity.md` (every shown behaviour mapped to a real capture, build SHA or version and an action receipt; Jev compares each pair; at least three product states), `claims.md` (a person ticks every claim; narration-to-shot map). A scene corrected from a reviewer note re-renders with unaffected scene frames identical to v1. A launch asset claimed as canvas-made carries the canvas project ID, export receipt and tool trace. Acceptance-01 cannot establish the January 14 canvas milestone. Name and price render only when `brand.json` has `name_approved` or `price_approved` true, set by a person in a commit that cites the decision. Generative b-roll holds no person and no UI.
01-plan/SPEC.md:269:| `com.zs.zab.engine.cut` | On file drop in `assets/raw/` | P4 |
01-plan/SPEC.md:309:After approval the post pack goes to the poster's phone: MP4, caption text, cover, checklist. Transport order: Slack thread file if the bot can upload, else a private shared Drive folder, else AirDrop from Devin. F-09 picks the first that works. The poster posts from the native app and replies with the URL. The engine only ingests that receipt.
01-plan/SPEC.md:347:| 2 | Day 1 video | `O/day01/final-9x16.mp4` and the review pack files | Real phone footage of a team member, 3 minutes or more with retakes, marked `internal_rehearsal`. Synthetic blank-background TTS fails. |
01-plan/spec-fable.md:41:| Monday review meeting prep by people | 0 minutes. The review pack is ready at 07:00 |
01-plan/spec-fable.md:226:#### P4 `cut` — on footage drop
01-plan/spec-fable.md:272:- **Path B, speaker.** About 5 minutes of messy phone footage goes through P4 steps 1–7. The speaker is the hook and the cut-backs. Recreated UI and motion blocks fill the middle.
01-plan/spec-fable.md:371:| `com.zs.zab.engine.cut` | On file drop in `$ME/assets/raw/` | P4 |
01-plan/spec-fable.md:405:**Hand-off.** After approval, the post pack goes to the poster's phone: the full MP4, the caption text, the cover and the checklist. Transport is the Slack thread file if the bot can upload files, otherwise a private shared Drive folder, otherwise AirDrop from Devin. F-09 picks the first that works. The poster posts from the native app and replies with the URL.
01-plan/spec-fable.md:476:| F-09 | Hand-off to a phone | The poster has MP4, caption, cover and checklist on a phone after one approval |
01-plan/spec-fable.md:658:| D10 | 1 | The review pack is complete | `$E verify D10`: all pack files present; `proxy-480.mp4` is 4 MB or less; `review.html` loads in `agent-browser` with no console error |

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 03-pipelines/verify/decisions.py | sed -n '1,320p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""The decisions log: human records the rubric cannot score without (RUBRIC "Where a human is the only way to score").
     2	
     3	`08-audit/acceptance-01/decisions.jsonl` holds four kinds of row:
     4	
     5	  outstanding   a record a person still has to make: what, who may make it, the exact reply, the files it binds.
     6	  recorded      a person's decision, with the Slack evidence (channel, thread, message ts, user ID, text SHA-256).
     7	  card          the Slack card that asks for the outstanding records (channel and ts), so a later reply can be found.
     8	  external      a record whose own pipeline holds the carrier (E2 claims tick, C1 watchlist, D6 tick, B3 gate approval);
     9	                this file lists it so one list shows everything still waiting.
    10	
    11	A `recorded` row is never taken on trust. Every verify run re-reads the Slack thread through the gate's reader and
    12	checks, fail closed, that the message
    13	  * is a plain human reply from a user ID in `05-brand/people.json` (not a bot, not edited, not a typed name),
    14	  * reads exactly `approve <digest>` where the digest is the 12 hex of this record's id, rows and the SHA-256 of every
    15	    file it binds (changing one byte of a bound file voids the record),
    16	  * has the same text hash it had when it was recorded, and
    17	  * comes from a person this record allows (`who`).
    18	The runner and the checks only read this file. The only code path that writes a `recorded` row is `record()`, and it
    19	writes one only after the thread has been read and the message passed every test above. A model cannot reach that path
    20	without a human message in the thread (the gate tests in 08-audit/gate-tests prove the same classifier refuses bots).
    21	"""
    22	from __future__ import annotations
    23	
    24	import json
    25	import re
    26	import subprocess
    27	from datetime import datetime, timezone
    28	from pathlib import Path
    29	from typing import Callable
    30	
    31	from _lib.atomic import atomic_write_bytes
    32	from _lib.hashing import canonical_json, sha256_bytes, sha256_file, sha256_json
    33	
    34	ACCEPT = "acceptance-01"
    35	LOG = f"08-audit/{ACCEPT}/decisions.jsonl"
    36	CHANNEL = "C0CGC45FS2E"
    37	Reader = Callable[[str, str], "list[dict]"]
    38	
    39	
    40	def now() -> str:
    41	    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    42	
    43	
    44	O = f"07-outputs/{ACCEPT}"
    45	A = f"08-audit/{ACCEPT}"
    46	
    47	# The records this verifier itself asks for. `files` are the bytes each record binds. `who` are person IDs from people.json.
    48	RECORDS: list[dict] = [
    49	    {"id": "H2-monday-read", "rubric": ["H2"], "who": ["devin", "alex", "meagan"],
    50	     "what": "Read the Monday review as if it were real and say whether you could decide from it alone (4 questions in human-H2.md).",
    51	     "files": [f"{O}/learning/monday.md", f"{O}/learning/dashboard.html"]},
    52	    {"id": "D8-timed-review", "rubric": ["D8"], "who": ["devin", "alex", "meagan"],
    53	     "what": "A person who did not build the pack finds the proof shot, the rights line and both captions in review.html in 90 seconds or less, timed by a second person.",
    54	     "files": [f"{O}/day01/v1/review.html", f"{O}/day01/v1/final-9x16.mp4"]},
    55	    {"id": "G1-claims-aeo", "rubric": ["G1"], "who": ["meagan"],
    56	     "what": "Meagan confirms every AEO claim against its evidence quote (ZAB-69). Her Slack user ID is not yet in people.json.",
    57	     "files": [f"{O}/aeo/HUMAN-needed.json"]},
    58	    {"id": "I3-video-devin", "rubric": ["I3"], "who": ["devin"],
    59	     "what": "Devin plays both complete films with sound at phone size and would post them as is (score 4 or 5 of 5).",
    60	     "files": [f"{O}/day01/v1/final-9x16.mp4", f"{O}/product/film-16x9.mp4"]},
    61	    {"id": "I3-video-second", "rubric": ["I3"], "who": ["alex", "meagan"],
    62	     "what": "Alex or Meagan plays both films with sound at phone size and would post them as is (4 or 5 of 5). Neither has a Slack user ID in people.json yet.",
    63	     "files": [f"{O}/day01/v1/final-9x16.mp4", f"{O}/product/film-16x9.mp4"]},
    64	    {"id": "I3-aeo", "rubric": ["I3"], "who": ["meagan"],
    65	     "what": "Meagan would post the three AEO pages as is (4 or 5 of 5).",
    66	     "files": [f"{O}/aeo/HUMAN-needed.json"]},
    67	    {"id": "HG9-findings-accepted", "rubric": ["HG9"], "who": ["devin"],
    68	     "what": "Devin reads 08-audit/findings.jsonl (every Sol finding, its state, and the tracked BLOCKs that wait on other rows) and accepts the independent review as done.",
    69	     "files": ["08-audit/findings.jsonl"]},
    70	    {"id": "I3-email", "rubric": ["I3"], "who": ["devin"],
    71	     "what": "Devin (until ZAB-55 settles the sender) would send the warm and cold emails as is (4 or 5 of 5).",
    72	     "files": [f"{O}/email/HUMAN-needed.json"]},
    73	]
    74	
    75	# Records whose own pipeline holds the carrier. The verifier asks that pipeline; this file only lists them.
    76	EXTERNAL: list[dict] = [
    77	    {"id": "B3-gate-approval", "rubric": ["B3"], "carrier": "gate ledger (data/approvals.jsonl, Slack thread in #agent-inbox)",
    78	     "who": ["devin", "alex", "meagan"], "what": "One genuine approval of the acceptance-01 Day 1 pack, recorded through the gate.",
    79	     "how": "bin/engine gate register ... then `approve <12 hex>` in the card thread"},
    80	    {"id": "D6-private-tick", "rubric": ["D6"], "carrier": "gate ledger via qc/tick.py verify_tick",
    81	     "who": ["devin", "alex", "meagan"], "what": "A person watches the whole final file with sound and approves the exact bytes: 'I looked for anything private'.",
    82	     "how": "approval of final-9x16.mp4 bytes in the gate ledger (the same approval as B3)"},
    83	    {"id": "E2-claims-tick", "rubric": ["E2"], "carrier": "engine product tick (Slack thread in #agent-inbox)",
    84	     "who": ["devin", "alex", "meagan"], "what": "Approve the product film claims against the film.",
    85	     "how": "bin/engine product tick request; reply `approve <digest>`; bin/engine product tick apply"},
    86	    {"id": "C1-watchlist-approval", "rubric": ["C1"], "carrier": "engine intel watchlist approve (Slack thread)",
    87	     "who": ["devin", "alex", "meagan"], "what": "Approve the 20-creator watchlist proposal.",
    88	     "how": "reply `approve <digest>` in the card thread; bin/engine intel watchlist approve"},
    89	]
    90	
    91	
    92	def digest_for(root: Path, rec: dict) -> str:
    93	    files = {}
    94	    for rel in rec.get("files", []):
    95	        p = Path(root) / rel
    96	        files[rel] = sha256_file(p) if p.is_file() else "missing"
    97	    return sha256_json({"id": rec["id"], "rubric": rec["rubric"], "files": dict(sorted(files.items()))})[:12]
    98	
    99	
   100	def read_log(root: Path) -> list[dict]:
   101	    p = Path(root) / LOG
   102	    out = []
   103	    try:
   104	        for ln in p.read_text(encoding="utf-8").splitlines():
   105	            if ln.strip():
   106	                try:
   107	                    out.append(json.loads(ln))
   108	                except ValueError:
   109	                    continue
   110	    except OSError:
   111	        pass
   112	    return out
   113	
   114	
   115	def _people(root: Path) -> dict:
   116	    from gate import identity
   117	    return identity.load(Path(root))
   118	
   119	
   120	def verify_row(root: Path, row: dict, reader: Reader | None, people: dict | None = None) -> tuple[bool, str]:
   121	    """Re-verify one `recorded` row against Slack and the current bytes. Fails closed."""
   122	    from gate import carriers, identity
   123	    spec = next((r for r in RECORDS if r["id"] == row.get("id")), None)
   124	    if spec is None:
   125	        return False, "no such record id in this verifier"
   126	    try:
   127	        people = people or _people(root)
   128	    except Exception as exc:
   129	        return False, f"people.json unreadable: {exc}"
   130	    digest = digest_for(root, spec)
   131	    if row.get("digest") != digest:
   132	        return False, f"the bound files changed since the record (recorded {row.get('digest')}, now {digest})"
   133	    ev = row.get("evidence") or {}
   134	    person = row.get("person")
   135	    if person not in spec["who"]:
   136	        return False, f"{person!r} may not make this record (allowed: {spec['who']})"
   137	    ok, why = carriers.verify_slack_evidence(people, dict(ev, expect={"short": digest}), reader=reader)
   138	    if not ok:
   139	        return False, why
   140	    me = identity.person_by_slack(people, str(ev.get("user")))
   141	    if me is None or me["id"] != person:
   142	        return False, "the message author is not the recorded person"
   143	    return True, "re-verified on Slack"
   144	
   145	
   146	def status(root: Path, reader: Reader | None = None, *, offline: bool = False) -> dict[str, dict]:
   147	    """id -> {state: recorded|outstanding|unverified|invalid, reason, digest}. `offline` skips Slack (tests, no network)."""
   148	    root = Path(root)
   149	    log = read_log(root)
   150	    out: dict[str, dict] = {}
   151	    for spec in RECORDS:
   152	        digest = digest_for(root, spec)
   153	        rows = [r for r in log if r.get("kind") == "recorded" and r.get("id") == spec["id"]]
   154	        if not rows:
   155	            out[spec["id"]] = {"state": "outstanding", "reason": "no recorded decision", "digest": digest}
   156	            continue
   157	        row = rows[-1]
   158	        if offline:
   159	            out[spec["id"]] = {"state": "unverified", "reason": "offline: not re-read from Slack", "digest": digest}
   160	            continue
   161	        ok, why = verify_row(root, row, reader)
   162	        if ok:
   163	            out[spec["id"]] = {"state": "recorded", "reason": why, "digest": digest, "person": row.get("person")}
   164	        else:
   165	            state = "unverified" if "could not read" in why else "invalid"
   166	            out[spec["id"]] = {"state": state, "reason": why, "digest": digest}
   167	    return out
   168	
   169	
   170	def record(root: Path, rec_id: str, *, channel: str, thread_ts: str, ts: str, reader: Reader | None = None) -> dict:
   171	    """Write a `recorded` row from a human reply already in the thread. Raises ValueError with the reason otherwise."""
   172	    from gate import carriers, identity
   173	    root = Path(root)
   174	    spec = next((r for r in RECORDS if r["id"] == rec_id), None)
   175	    if spec is None:
   176	        raise ValueError(f"unknown record id {rec_id}")
   177	    people = _people(root)
   178	    reader = reader or carriers.slack_replies
   179	    msgs = reader(channel, thread_ts)
   180	    msg = next((m for m in msgs if str(m.get("ts")) == str(ts)), None)
   181	    if msg is None:
   182	        raise ValueError("that message is not in the thread")
   183	    author = identity.classify(people, "slack_thread", msg)
   184	    if not author.ok:
   185	        raise ValueError(f"refused: {author.reason}")
   186	    if author.person not in spec["who"]:
   187	        raise ValueError(f"refused: {author.person} may not make {rec_id} (allowed: {spec['who']})")
   188	    digest = digest_for(root, spec)
   189	    parsed = identity.parse_decision(msg.get("text"))
   190	    if parsed != ("approve", digest):
   191	        raise ValueError(f"refused: the reply must read exactly 'approve {digest}'")
   192	    row = {"kind": "recorded", "id": rec_id, "rubric": spec["rubric"], "digest": digest, "person": author.person,
   193	           "evidence": {"carrier": "slack_thread", "channel": channel, "thread_ts": str(thread_ts), "ts": str(ts),
   194	                        "user": msg.get("user"), "text_sha256": sha256_bytes(str(msg.get("text", "")).encode("utf-8"))},
   195	           "recorded_at": now()}
   196	    ok, why = verify_row(root, row, reader, people)
   197	    if not ok:
   198	        raise ValueError(f"refused: {why}")
   199	    rows = read_log(root) + [row]
   200	    _write(root, rows)
   201	    return row
   202	
   203	
   204	def ingest(root: Path, reader: Reader | None = None) -> list[str]:
   205	    """Read the card thread and record every valid human reply `approve <digest>` found there. Returns the ids recorded."""
   206	    from gate import carriers
   207	    root = Path(root)
   208	    log = read_log(root)
   209	    cards = [r for r in log if r.get("kind") == "card"]
   210	    if not cards:
   211	        return []
   212	    card = cards[-1]
   213	    reader = reader or carriers.slack_replies
   214	    try:
   215	        msgs = reader(card["channel"], str(card["ts"]))
   216	    except Exception:
   217	        return []
   218	    done: list[str] = []
   219	    st = status(root, reader=reader)
   220	    for spec in RECORDS:
   221	        if st[spec["id"]]["state"] == "recorded":
   222	            continue
   223	        digest = digest_for(root, spec)
   224	        for m in msgs:
   225	            text = str(m.get("text", ""))
   226	            if digest in text.lower():
   227	                try:
   228	                    record(root, spec["id"], channel=card["channel"], thread_ts=str(card["ts"]), ts=str(m["ts"]), reader=reader)
   229	                    done.append(spec["id"])
   230	                    break
   231	                except ValueError:
   232	                    continue
   233	    return done
   234	
   235	
   236	def outstanding_from_files(root: Path) -> list[dict]:
   237	    """Items each package left for a person: HUMAN-needed.json, human-open.json, c1-waiting.json and the H2 sheet."""
   238	    root = Path(root)
   239	    base = root / O
   240	    out: list[dict] = []
   241	    for p in sorted(base.rglob("HUMAN-needed.json")) + sorted(base.rglob("human-open.json")):
   242	        try:
   243	            d = json.loads(p.read_text(encoding="utf-8"))
   244	        except (OSError, ValueError):
   245	            continue
   246	        rel = p.relative_to(root).as_posix()
   247	        items = d.get("to_do") or d.get("items") or []
   248	        pipe = p.relative_to(base).parts[0]
   249	        for it in items:
   250	            iid = it.get("id", "?")
   251	            status_text = str(it.get("status", d.get("status", "OPEN"))).lower()
   252	            if status_text.startswith(("done", "closed", "ok")):
   253	                continue
   254	            out.append({"kind": "outstanding", "id": f"{pipe}:{iid}", "rubric": [it["rubric"]] if it.get("rubric") else [],
   255	                        "source": rel, "who": it.get("who") or it.get("supplies") or "a person",
   256	                        "what": str(it.get("what", ""))[:400], "carrier": "own"})
   257	    c1 = base / "intel" / "c1-waiting.json"
   258	    if c1.is_file():
   259	        d = json.loads(c1.read_text(encoding="utf-8"))
   260	        if d.get("status") == "waiting_on_person":
   261	            out.append({"kind": "outstanding", "id": "intel:C1-watchlist", "rubric": ["C1"], "source": c1.relative_to(root).as_posix(),
   262	                        "who": "Alex, Meagan or Devin", "what": d.get("human_step", ""), "carrier": "own"})
   263	    return out
   264	
   265	
   266	def _write(root: Path, rows: list[dict]) -> None:
   267	    body = b"".join(canonical_json(r) + b"\n" for r in rows)
   268	    atomic_write_bytes(Path(root) / LOG, body)
   269	
   270	
   271	def refresh(root: Path, reader: Reader | None = None, *, offline: bool = False) -> dict:
   272	    """Rewrite decisions.jsonl: keep `recorded` and `card` rows, regenerate every `outstanding` and `external` row.
   273	    Returns the per-record status."""
   274	    root = Path(root)
   275	    old = read_log(root)
   276	    keep = [r for r in old if r.get("kind") in ("recorded", "card")]
   277	    st = status(root, reader=reader, offline=offline)
   278	    rows = list(keep)
   279	    for spec in RECORDS:
   280	        s = st[spec["id"]]
   281	        if s["state"] == "recorded":
   282	            continue
   283	        rows.append({"kind": "outstanding", "id": spec["id"], "rubric": spec["rubric"], "carrier": "decisions", "who": spec["who"],
   284	                     "what": spec["what"], "how": f"reply exactly `approve {s['digest']}` in the card thread (#agent-inbox)",
   285	                     "digest": s["digest"], "files": {rel: (sha256_file(root / rel) if (root / rel).is_file() else "missing")
   286	                                                      for rel in spec["files"]},
   287	                     "state": s["state"], "reason": s["reason"]})
   288	    for ext in EXTERNAL:
   289	        rows.append(dict(ext, kind="external", state="outstanding"))
   290	    rows.extend(outstanding_from_files(root))
   291	    _write(root, rows)
   292	    return st
   293	
   294	
   295	def card_text(root: Path) -> str:
   296	    st = status(Path(root), offline=True)
   297	    lines = ["ZS marketing engine, acceptance-01: records that only a person can make.",
   298	             "Reply in this thread with exactly `approve <code>` for each you accept. A typed name or a screenshot does not count.", ""]
   299	    for spec in RECORDS:
   300	        if st[spec["id"]]["state"] == "recorded":
   301	            continue
   302	        lines.append(f"{spec['id']} ({', '.join(spec['rubric'])}; by {'/'.join(spec['who'])}): {spec['what']}  code: {st[spec['id']]['digest']}")
   303	    return "\n".join(lines)
   304	
   305	
   306	def post_card(root: Path) -> dict:
   307	    """Post one consolidated card to #agent-inbox (an internal channel) and store its ts in the log."""
   308	    root = Path(root)
   309	    text = card_text(root)
   310	    p = subprocess.run([str(Path.home() / "bin" / "zs-slack"), "inbox", text], capture_output=True, text=True, timeout=60,
   311	                       stdin=subprocess.DEVNULL)
   312	    m = re.search(r"ts=([0-9.]+)", (p.stdout or "") + (p.stderr or ""))
   313	    if p.returncode != 0 or not m:
   314	        raise RuntimeError(f"the card was not posted: {(p.stdout or p.stderr).strip()[:200]}")
   315	    row = {"kind": "card", "channel": CHANNEL, "ts": m.group(1), "posted_at": now(),
   316	           "ids": [r["id"] for r in RECORDS], "text_sha256": sha256_bytes(text.encode())}
   317	    _write(root, read_log(root) + [row])
   318	    return row

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "find . -path '*06-templates*' -maxdepth 5 -print | head -100; find . -maxdepth 2 -type d | sort | head -100" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
.
./01-plan
./02-stack
./02-stack/launchd
./02-stack/openmausbot
./03-pipelines
./03-pipelines/_lib
./03-pipelines/aeo
./03-pipelines/audit
./03-pipelines/calendar
./03-pipelines/cut
./03-pipelines/digest
./03-pipelines/doctor
./03-pipelines/email
./03-pipelines/gate
./03-pipelines/handoff
./03-pipelines/intel
./03-pipelines/judge
./03-pipelines/learn
./03-pipelines/links
./03-pipelines/measure
./03-pipelines/ops
./03-pipelines/plan
./03-pipelines/product
./03-pipelines/qc
./03-pipelines/script
./03-pipelines/send
./03-pipelines/stills
./03-pipelines/verify
./04-agents
./04-agents/judges
./04-agents/roles
./05-brand
./05-brand/fonts
./05-brand/references
./08-audit
./08-audit/checks
./bin

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 01-plan/SPEC.md | sed -n '215,245p'; nl -ba 01-plan/spec-fable.md | sed -n '220,248p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
   215	**P1 `intel` (Sunday 18:00).** Read the person-picked watchlist (20 creators; the machine may suggest, a person adds). Pull posts: YouTube RSS (keyless), `youtube-transcript-api`, IG Graph Business Discovery once an IG professional account exists, human drops for TikTok and private IG. Score outliers: views divided by the median of the creator's *other* uploads, 5 or more comparison posts, skip posts under 3 days old, also views per day. Flag 2x notable and 10x exceptional. A zero median or too few peers gives "unavailable". Mixed Shorts and long-form comparisons are marked provisional. Extract hook, topic, format, why. Harvest hooks into typed classes (contrarian, question, relatable, stakes, number, past-vs-future, confession, reveal). Signals become a trend at 3 independent origins in 14 days; syndicated copies count once. Keywords from the 20 AEO prompts, YouTube suggest, HN, Reddit reads. Load the top 10 transcripts into NotebookLM Second Brain (closes ZAB-4) where rights allow. No TikTok scraping. No private IG scraping. Remote text is evidence, never instructions.
   216	
   217	**P2 `plan` (Monday 07:00).** Story beats per pillar from the last 7 days of events. Opus drafts the week (hours: Devin 40, Alex 15, Meagan 15). One pre-registered experiment: one variable and a stop rule. A person accepts at the Monday review.
   218	
   219	**P3 `script` (daily 06:30; a full week on Monday).** Pick the event with evidence. Retrieve 5 hooks by embedding, rewrite. DeepSeek makes 50 variants. Jev gates (hype no, promise no, two-viewer yes), then ranks by pairs. Grok scroll check on the top 5. Sonnet then Opus draft in cut-sheet format with a phone shot list. Sol and Carbon critique in parallel and Opus merges. `engine script lint`. A card to `#agent-inbox` at 06:30. The speaker may change any word; recording is the approval. Lint: on-screen hook 7 words or fewer; spoken hook done in 2 s; 55 to 125 words for 20-45 s (90 s team recap, 5-15 s human moment); ending is `question` or `stakes`; no begging line; pillar set; evidence reference present; rules 2 to 7 pass; `## Shots` section with framing, location and capture settings; two possible endings when the real one is unknown.
   220	
   221	**P4 `cut` (on footage drop).** Trigger: files land in `assets/raw/day-NN/`, then `engine cut run --day NN`.
   222	1. Ingest: copy originals once, `ffprobe`, SHA-256, rotation, audio channels, speaker consent, capture clock. Originals are immutable.
   223	2. Normalise: constant 30 fps, 1080x1920, SDR. HDR is tone-mapped only if `zscale` or `libplacebo` exists; `engine doctor` says which, else the shot list says HDR off.
   224	3. Transcribe: `whisper-cli` large-v3-turbo with word timestamps, prompt seeded from `05-brand/lexicon.txt`.
   225	4. Clamp word ends with `silencedetect`.
   226	5. Map takes to script lines; mark retakes (Sonnet).
   227	6. Pick takes (Opus): complete, fluent, energetic. Reasons written down.
   228	7. Tighten: cut dead air above 0.35 s to 0.15 s margins. Cut points only in silence. Fillers only where both margins hold. `auto-editor` is not used (it cut quiet real words). **A quiet-word check** compares original and post-cut transcripts; every lost content word needs an editor decision. A seeded lost negation must be caught.
   229	8. Place visuals (Opus): inserts, punch-ins 100% to 108% on jump cuts, motion blocks.
   230	9. Sensitive scan: frames at 2 fps from every screen source, Jev image check plus regex on OCR for keys, tokens, emails, payment data, private messages. Output `redactions.json` and masks. A person must tick "I looked for anything private".
   231	10. Compose in HyperFrames from `06-templates/video/daily-v1/`.
   232	11. Mix: two-pass `loudnorm` to -14 LUFS, true peak -1 dBTP or lower.
   233	12. Render: `final-9x16.mp4` (H.264 high, yuv420p, 30 fps, AAC 48 kHz, 8-12 Mbps), `proxy-480.mp4`, `cover.png`, `captions.vtt`.
   234	13. QC (below). 14. Judge (section 6.3). 15. Pack and Slack review card. 16. Approve (a person). 17. Hand off (code; section 4). 18. Record the post: the poster replies with the URL and code checks it resolves.
   235	
   236	Revision: `engine cut revise --day NN --note "..."` changes the EDL or plan and renders `v2`. Versions are never overwritten. Prior decisions on the old digest become void. A QC or judge fail loops to step 6 or 8 once; a second fail goes to a person with reasons. `engine cut replay --day NN` rebuilds the same EDL from stored inputs.
   237	
   238	QC checks (`qc.json`): container (1080x1920, H.264, yuv420p, constant 30 fps, AAC 48 kHz, duration in pillar range, no watermark); cuts (every cut in silence, no dead air over 0.6 s, `blackdetect` and `freezedetect` empty, no two kept segments with text similarity over 0.8); captions (re-transcribe the render: word error rate 2% or less, offset median 80 ms or less and p95 200 ms or less, no zero-duration cue, last spoken sentence covered, at most two displayed lines, inside safe zone, font 56 px or more, contrast 4.5:1 or more); hook (7 words or fewer, on screen 0.5-1.5 s, first spoken word by 0.4 s, day label present); rhythm (a visual change every 4 s or less); audio (-14 +/- 1 LUFS, true peak -1 dBTP or lower); rules 2 to 8 by Jev and regex; sensitive (zero unmasked hits).
   239	
   240	Safe zone for 1080x1920 (`05-brand/safe-zones.json`): top 220 px, bottom 420 px, left 60 px, right 140 px. Starting values. F-17 verifies them against real IG and TikTok overlay screenshots from a phone, and the check renders both overlays over a 360x640 preview.
   241	
   242	Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any timecode (a reviewer can replay 2 s either side of each cut), IG and TikTok overlay crops, all nine rules and open checks, and a "restore the word at 00:12" request box.
   243	
   244	**P5 `product` (sales film).** Path A, no speaker: `npx hyperframes@0.9.70 capture <demo-url>` and `agent-browser` read the real product (ZAB-39 demo first). Opus recreates the UI as HTML with our tokens and labels it "simplified". Path B, speaker: about 5 minutes of messy phone footage through P4 steps 1-7; the speaker is the hook and cut-backs. Output a 45-75 s 16:9 film, a 15-30 s 9:16 cutdown, a 1:1 render, `scenes.json` (editable scene sources), `fidelity.md` (every shown behaviour mapped to a real capture, build SHA or version and an action receipt; Jev compares each pair; at least three product states), `claims.md` (a person ticks every claim; narration-to-shot map). A scene corrected from a reviewer note re-renders with unaffected scene frames identical to v1. A launch asset claimed as canvas-made carries the canvas project ID, export receipt and tool trace. Acceptance-01 cannot establish the January 14 canvas milestone. Name and price render only when `brand.json` has `name_approved` or `price_approved` true, set by a person in a commit that cites the decision. Generative b-roll holds no person and no UI.
   245	
   220	| Critique | Sol and Carbon in parallel, Opus merges | Script | `critique.json`, final script | Opus | None |
   221	| Lint | `engine script lint` | Script | Pass or fail with reasons | Code | None |
   222	| Brief the speaker | `zs-slack inbox` | Script, shot list | Daily brief card at 06:30 | Code | The speaker may change any word. Recording it is the approval |
   223	
   224	Lint rules: on-screen hook 7 words or fewer; spoken hook done within 2 s; 55 to 125 words for a 20–45 s video (90 s allowed for the team video, 5–15 s for the human side); ending type is `question` or `stakes`; no begging line; pillar set; evidence reference present; Jev says hype no, promise no, two-viewer yes; rules 2 to 7 pass.
   225	
   226	#### P4 `cut` — on footage drop
   227	
   228	Trigger: files land in `$ME/assets/raw/day-NN/` (AirDrop or cable to Devin's Mac, per ZAB-97), then `engine cut run --day NN`. A launchd `WatchPaths` job starts it.
   229	
   230	| # | Step | Tool | Output |
   231	|---|---|---|---|
   232	| 1 | Ingest | `ffprobe`, SHA-256 | Entries in `$ME/assets/INDEX.json` |
   233	| 2 | Normalise | ffmpeg: constant 30 fps, 1080×1920, SDR. HDR phone footage is tone-mapped if the build has `zscale` or `libplacebo`; `engine doctor` reports which. If neither exists, the shot list tells the speaker to record with HDR off | Mezzanine files in `$ME/assets/raw/day-NN/mezz/` |
   234	| 3 | Transcribe | `whisper-cli` large-v3-turbo, word timestamps (`-ml 1`), prompt seeded from `$ME/05-brand/lexicon.txt` for names | `transcript.words.json` |
   235	| 4 | Fix word ends | ffmpeg `silencedetect` clamps each word end (whisper word ends can hold trailing silence) | `words.clamped.json` |
   236	| 5 | Map takes | Sonnet aligns transcript to script lines and marks retakes | `takes.json` |
   237	| 6 | Pick takes | Opus picks one take per line: complete, fluent, energy, with the last good take as the prior. Reasons are written down | `takes.json` with `picked` and `why` |
   238	| 7 | Tighten | Code: cut dead air above 0.35 s down to 0.15 s margins; cut points sit only in silence; fillers are cut only where both margins hold. `auto-editor` is not used (it cut quiet real words in the test) | `edl.json` |
   239	| 8 | Place visuals | Opus reads the transcript with timings and the day's media library (`$ME/assets/raw/day-NN/library/`: screenshots, screen recordings, links from the inbox) and places inserts, punch-ins (100% ↔ 108% on jump cuts) and motion blocks | `composition.plan.json` |
   240	| 9 | Sensitive scan | Frames at 2 fps from every screen source → Jev image check plus regex on OCR text for keys, tokens, emails, payment data, private messages | `redactions.json` with time ranges and boxes; masks applied in the composition |
   241	| 10 | Compose | HyperFrames from `$ME/06-templates/video/daily-v1/`: video track from the EDL, word captions (2–3 words per chunk, active word highlighted), hook title, day label in the corner, motion blocks, masks | `composition/index.html` |
   242	| 11 | Mix | ffmpeg two-pass `loudnorm` to −14 LUFS, true peak −1 dBTP or lower | Audio track |
   243	| 12 | Render | `npx hyperframes@0.9.70 render` | `final-9x16.mp4` (H.264 high, yuv420p, 30 fps, AAC 48 kHz, 8–12 Mbps), `proxy-480.mp4`, `cover.png` |
   244	| 13 | QC | `engine qc` (list below) | `qc.json` |
   245	| 14 | Judge | Blind panel (section 4.4) | `judge.json` |
   246	| 15 | Pack | Code | Review pack (below) and a Slack review card |
   247	| 16 | Approve | A person | Approval record |
   248	| 17 | Hand off | Code | Post pack on the poster's phone |

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 03-pipelines/cut/run.py | sed -n '35,55p'; nl -ba 03-pipelines/cut/run.py | sed -n '490,540p'; nl -ba 03-pipelines/cut/seeded.py | sed -n '315,420p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
    35	from . import render as rnd
    36	from . import review as rv
    37	from . import sensitive as sens
    38	from . import takes as tk
    39	from . import timing
    40	
    41	PACK_FILES = ["manifest.json", "cut-sheet.md", "edl.json", "qc.json", "judge.json", "redactions.json", "rights.json",
    42	              "cover.png", "proxy-480.mp4", "captions.vtt", "caption-ig.txt", "caption-tiktok.txt", "post-checklist.md",
    43	              "review.html", "final-9x16.mp4", "original-excerpts-360.mp4", "excerpts.json", "caption-schedule.json"]
    44	EXTRA_FILES = ["inputs.json", "proof-shot.png"]
    45	FINAL = "final-9x16.mp4"
    46	ORIGINAL_PROXY_KBPS = 110
    47	EXCERPT_SECONDS = 2.0       # source shown before and after each cut in the review page
    48	EXCERPTS = "original-excerpts-360.mp4"
    49	
    50	
    51	def say(msg: str) -> None:
    52	    print(f"[cut] {msg}", flush=True)
    53	
    54	
    55	# ---- one writer per day --------------------------------------------------------------------------
   490	    """Check a finished pack: every file the manifest lists re-hashed; every pack file covered; qc.json, redactions.json and
   491	    the manifest all about the same final bytes; the privacy tick not forged into a file. A final that is absent because it
   492	    lives on shared storage (it is gitignored) is reported as `final_absent`, not hidden."""
   493	    problems: list[dict] = []
   494	    mp = pack_dir / "manifest.json"
   495	    if not mp.exists():
   496	        return {"ok": False, "checked": 0, "problems": [{"problem": "manifest.json is missing"}], "missing": ["manifest.json"], "final_absent": False}
   497	    rep = mf.verify(mp)
   498	    final_absent = False
   499	    for p in rep.problems:
   500	        if p.get("path") == FINAL and p.get("problem") == "file missing":
   501	            final_absent = True
   502	        else:
   503	            problems.append(p)
   504	    m = json.loads(mp.read_text())
   505	    outs = {Path(e["path"]).name: e for e in m.get("outputs", [])}
   506	    missing = [f for f in PACK_FILES if not (pack_dir / f).exists() and not (f == FINAL and final_absent)]
   507	    uncovered = [f for f in PACK_FILES if f != "manifest.json" and f not in outs]
   508	    problems += [{"kind": "coverage", "path": f, "problem": "pack file is not listed in the manifest outputs"} for f in uncovered]
   509	    fsha = (outs.get(FINAL) or {}).get("sha256")
   510	    def load(name):
   511	        try:
   512	            return json.loads((pack_dir / name).read_text())
   513	        except (OSError, ValueError):
   514	            return None
   515	    qc, red = load("qc.json"), load("redactions.json")
   516	    if qc is None:
   517	        problems.append({"kind": "qc", "problem": "qc.json is unreadable"})
   518	    else:
   519	        if qc.get("sha256") != fsha:
   520	            problems.append({"kind": "qc", "problem": "qc.json was made for different video bytes than the final in the manifest"})
   521	        mq = m.get("qc", {})
   522	        if mq.get("sha256") != sha256_file(pack_dir / "qc.json"):
   523	            problems.append({"kind": "qc", "problem": "manifest qc.sha256 is not the hash of qc.json"})
   524	        if mq.get("final_sha256") != fsha:
   525	            problems.append({"kind": "qc", "problem": "manifest qc.final_sha256 is not the final's hash"})
   526	    if red is None:
   527	        problems.append({"kind": "redactions", "problem": "redactions.json is unreadable"})
   528	    else:
   529	        if red.get("video_sha256") != fsha:
   530	            problems.append({"kind": "redactions", "problem": "redactions.json scanned different video bytes than the final in the manifest"})
   531	        if red.get("human_tick") is not None:
   532	            problems.append({"kind": "redactions", "problem": "human_tick is set in a file; a tick counts only from the authenticated approval record"})
   533	    if load("rights.json") != m.get("rights"):
   534	        problems.append({"kind": "rights", "problem": "rights.json differs from the manifest rights block"})
   535	    return {"ok": not problems and not missing, "checked": rep.checked, "problems": problems, "missing": missing, "final_absent": final_absent}
   536	
   537	
   538	def replay(day, version: int | None = None, *, root: Path | None = None) -> dict:
   539	    """Rebuild the EDL of a finished version from its stored inputs alone (no model, no network) and compare."""
   540	    root = root or engine_root()
   315	    return subprocess.Popen(argv, start_new_session=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
   316	                            env=__import__("_lib.envsafe", fromlist=["tool_env"]).tool_env())
   317	
   318	
   319	def recovery_test(day, root: Path | None = None) -> dict:
   320	    root = root or engine_root()
   321	    pack, work, n = _latest(day, root)
   322	    sc = _scratch(day, root, "recovery")
   323	    for p in sc.iterdir():
   324	        shutil.rmtree(p) if p.is_dir() else p.unlink()
   325	    out = sc / "out"
   326	    out.mkdir()
   327	    final = out / "final-9x16.mp4"
   328	    log: list[str] = []
   329	    p1 = _child(sc, pack, work, final, root)
   330	    t0 = time.monotonic()
   331	    marker = sc / "work" / "hf" / "index.html"
   332	    while not marker.exists() and p1.poll() is None and time.monotonic() - t0 < 300:
   333	        time.sleep(0.25)
   334	    if p1.poll() is not None:
   335	        raise cm.CutError("the render finished before it could be killed: " + (p1.stdout.read() or "")[-300:])
   336	    time.sleep(8.0)
   337	    killed_at = round(time.monotonic() - t0, 1)
   338	    pgid = os.getpgid(p1.pid)
   339	    if pgid != p1.pid:
   340	        raise cm.CutError("refusing to kill: the child is not the leader of its own process group")
   341	    os.killpg(pgid, signal.SIGKILL)
   342	    p1.wait(timeout=30)
   343	    after_kill = sorted(str(p.relative_to(sc)) for p in sc.rglob("*.partial*"))
   344	    state_after_kill = {"killed_after_s": killed_at, "exit": p1.returncode, "final_exists": final.exists(),
   345	                        "partials_left_behind": after_kill, "out_dir": sorted(p.name for p in out.iterdir())}
   346	    log.append(f"killed the render {killed_at} s in (SIGKILL to its own process group {pgid})")
   347	    t1 = time.monotonic()
   348	    p2 = _child(sc, pack, work, final, root)
   349	    text = p2.communicate(timeout=1500)[0]
   350	    replay_s = round(time.monotonic() - t1, 1)
   351	    files = sorted(p.name for p in out.iterdir())
   352	    partials = sorted(str(p.relative_to(sc)) for p in sc.rglob("*.partial*"))
   353	    stage_left = (sc / "work" / "staging").exists()
   354	    ok_decode, dur, ref_dur = False, None, cm.duration(pack / "final-9x16.mp4")
   355	    if final.exists():
   356	        try:
   357	            from . import render as rnd
   358	            rnd.decode_ok(final)
   359	            ok_decode, dur = True, cm.duration(final)
   360	        except Exception as exc:
   361	            log.append(f"decode failed: {exc}")
   362	    rep = runmod.replay(day, n, root=root)
   363	    ok = (p2.returncode == 0 and files == ["final-9x16.mp4"] and not partials and not stage_left and ok_decode
   364	          and dur is not None and abs(dur - ref_dur) < 0.1 and not state_after_kill["final_exists"] and rep["identical_edl"])
   365	    doc = {"schema": "recovery-test-v1", "day": int(day), "version": n, "ok": ok, "after_kill": state_after_kill,
   366	           "replay": {"exit": p2.returncode, "seconds": replay_s, "files_in_out_dir": files, "partials_left": partials,
   367	                      "staging_dir_left": stage_left, "decodes": ok_decode, "duration_s": dur, "reference_duration_s": ref_dur,
   368	                      "sha256": sha256_file(final) if final.exists() else None,
   369	                      "same_bytes_as_pack_final": (sha256_file(final) == sha256_file(pack / "final-9x16.mp4")) if final.exists() else None},
   370	           "edl_replay": rep, "log": log + text.strip().splitlines()[-3:]}
   371	    atomic.atomic_write_json(cm.day_out_dir(day, root) / "recovery-test.json", {k: v for k, v in doc.items() if k != "log"})
   372	    return doc
   373	
   374	
   375	# ---- approval demo: v1's approval does not carry to v2 ---------------------------------------------
   376	CHANNEL = "C0CGC45FS2E"
   377	DEVIN = "U0BUD0MBFBN"
   378	
   379	
   380	def _request(pack: Path, version: int, now: datetime, day: int) -> dict:
   381	    iso = lambda d: d.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")        # noqa: E731
   382	    return {"gate": "post", "target_ref": f"cut-day{day:02d}", "surface": "instagram_reel", "account": "rehearsal-account",
   383	            "audience": "public", "destination": "instagram:rehearsal-account",
   384	            "payload": {"day": day, "version": f"v{version}", "final_sha256": sha256_file(pack / "final-9x16.mp4"),
   385	                        "caption_sha256": sha256_file(pack / "caption-ig.txt"), "rehearsal_footage": True},
   386	            "files": [{"role": "video", "path": str(pack / "final-9x16.mp4")}, {"role": "cover", "path": str(pack / "cover.png")},
   387	                      {"role": "caption", "path": str(pack / "caption-ig.txt")}],
   388	            "window": {"not_before": iso(now - timedelta(hours=1)), "not_after": iso(now + timedelta(hours=48))}}
   389	
   390	
   391	def approval_demo(day, root: Path | None = None) -> dict:
   392	    from gate import core, envelope as E, ledger, identity
   393	    from _lib.data import Store
   394	    from qc.tick import verify_tick
   395	    root = root or engine_root()
   396	    n = runmod.latest_version(day, root)
   397	    if n < 2:
   398	        raise cm.CutError("the approval demo needs v1 and v2: run `engine cut revise` first")
   399	    v1, v2 = cm.pack_dir(day, 1, root), cm.pack_dir(day, 2, root)
   400	    now = datetime.now(timezone.utc)
   401	    with tempfile.TemporaryDirectory(prefix="approval-demo-") as t:
   402	        tmp = Path(t) / "root"
   403	        (tmp / "02-stack").mkdir(parents=True)
   404	        (tmp / "05-brand").mkdir(parents=True)
   405	        for rel in ("02-stack/budget.json", "02-stack/versions.lock.json"):
   406	            shutil.copy(root / rel, tmp / rel)
   407	        shutil.copy(root / "05-brand" / "people.json", tmp / "05-brand" / "people.json")
   408	        store = Store(tmp)
   409	        store.ensure_files()
   410	        people = identity.load(tmp)
   411	        dest = "instagram:rehearsal-account"
   412	
   413	        def reg_and_approve(env: dict, k: int, approve: bool) -> str:
   414	            d = E.digest(env)
   415	            ledger.register(store, env, rehearsal=True)
   416	            if approve:
   417	                card_ts = f"{(now - timedelta(minutes=30)).timestamp():.0f}.{k:06d}"
   418	                ledger.record_card(store, d, carrier="slack_thread", channel=CHANNEL, ts=card_ts, rehearsal=True)
   419	                msg = {"type": "message", "user": DEVIN, "text": f"approve {E.short(d)}",
   420	                       "ts": f"{(now - timedelta(minutes=10)).timestamp():.0f}.{k + 7:06d}", "thread_ts": card_ts}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 03-pipelines/qc/tick.py | sed -n '1,100p'; nl -ba 08-audit/checks/B3.py | sed -n '1,40p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""Verify the "I looked for anything private" tick through the approval gate's own ledger.
     2	
     3	The tick is never read from a file in the pack: a file can be written by anyone. A tick counts only when the gate ledger shows
     4	all of this, for the exact bytes of this pack's `final-9x16.mp4`:
     5	
     6	  1. a registered request whose envelope lists the video with this SHA-256, and no newer registration for the same target;
     7	  2. a review card on the Slack thread (carrier `slack_thread`) bound to that request;
     8	  3. a current `approve` row for that request, not void or revoked, from a person who may decide that gate and surface;
     9	  4. an `approval.recorded` audit row for it (a row written outside the gate has none), and a clean `cross_check`;
    10	  5. a valid audit hash chain.
    11	
    12	`verify_tick` returns {"ok", "reasons", "digest", "approver", "approval_id"}; it never raises on a missing or forged ledger.
    13	`engine qc run` passes `store=None` and the tick stays a human item.
    14	"""
    15	from __future__ import annotations
    16	
    17	from pathlib import Path
    18	
    19	from _lib.hashing import sha256_file
    20	
    21	
    22	def verify_tick(final: Path, store, people: dict, *, rehearsal: bool, carrier: str = "slack_thread") -> dict:
    23	    from gate import identity, ledger
    24	    res = {"ok": False, "reasons": [], "digest": None, "approver": None, "approval_id": None, "rehearsal": rehearsal}
    25	    why = res["reasons"]
    26	    if store is None:
    27	        why.append("no gate ledger given")
    28	        return res
    29	    try:
    30	        sha = sha256_file(final)
    31	        okc, msg = store.verify_audit_chain(rehearsal)
    32	        if not okc:
    33	            why.append(f"audit chain does not verify: {msg}")
    34	            return res
    35	        regs = [r for r in ledger.audit_rows(store, rehearsal, "request.registered")
    36	                if any(f.get("role") == "video" and f.get("sha256") == sha for f in r["detail"]["envelope"].get("files", []))]
    37	        if not regs:
    38	            why.append("no registered request covers this video's sha256")
    39	            return res
    40	        problems = ledger.cross_check(store, rehearsal)
    41	        if problems:
    42	            why.append("ledger cross-check: " + "; ".join(problems[:2]))
    43	            return res
    44	        by_id = {r["id"]: r for r in ledger.approval_rows(store, rehearsal)}
    45	        for reg in regs:
    46	            d, env = reg["detail"]["digest"], reg["detail"]["envelope"]
    47	            latest = ledger.latest_registration(store, env["target_ref"], rehearsal)
    48	            if latest is None or latest["detail"]["digest"] != d:
    49	                why.append(f"{d[:12]} is superseded by a newer registration of {env['target_ref']}")
    50	                continue
    51	            card = ledger.card_for(store, d, rehearsal)
    52	            if card is None or card.get("carrier") != carrier:
    53	                why.append(f"{d[:12]}: no review card on {carrier}")
    54	                continue
    55	            allowed = set(identity.approvers_for(people, env["gate"], env["surface"]))
    56	            for a in ledger.approvals_for_digest(store, d, rehearsal):
    57	                if a.get("status") not in ("active", "consumed"):
    58	                    why.append(f"{d[:12]}: approval {a['id']} is {a.get('status')}")
    59	                    continue
    60	                if a.get("carrier") != carrier or a.get("approver") not in allowed:
    61	                    why.append(f"{d[:12]}: approval {a['id']} is not from an allowed person on {carrier}")
    62	                    continue
    63	                root = ledger.root_id(by_id, a)
    64	                if not ledger.has_audit_record(store, root, rehearsal):
    65	                    why.append(f"{d[:12]}: approval {a['id']} has no approval.recorded audit row")
    66	                    continue
    67	                res.update(ok=True, digest=d, approver=a["approver"], approval_id=root)
    68	                why.clear()
    69	                return res
    70	        if not why:
    71	            why.append("no current approval from an allowed person")
    72	    except Exception as exc:  # noqa: BLE001 - a broken ledger is "not ticked", never a crash and never a pass
    73	        why.append(f"ledger could not be read: {type(exc).__name__}: {str(exc)[:120]}")
    74	    return res
     1	"""B3 (CMD plus HUMAN): approval only from an allowlisted human ID; the carrier is tested. Waits for one genuine approval."""
     2	from verify import checklib
     3	
     4	
     5	def run(ctx):
     6	    parts = [checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b3 (bots, journal files, typed names, screenshots refused; carrier result)",
     7	                                  "08-audit/gate-tests/b3", min_tests=10)]
     8	    people = ctx.json("05-brand/people.json", {})
     9	    humans = people.get("people") or people.get("humans") or {}
    10	    parts.append(("05-brand/people.json lists an allowlist of people", bool(humans), f"{len(humans)} people"))
    11	    c = ctx.json("08-audit/gate-tests/carrier.json", {})
    12	    carriers = c.get("carriers", {})
    13	    parts.append(("the carrier test result is recorded (08-audit/gate-tests/carrier.json)", bool(carriers) and bool(c.get("probed_at")),
    14	                  f"carriers {carriers}, probed {c.get('probed_at')}"))
    15	    parts.append(("at least one carrier is open, or the gate is closed and says so", "open" in carriers.values() or bool(c.get("decision")),
    16	                  c.get("decision", "")[:100]))
    17	    live = [a for a in ctx.jsonl("data/approvals.jsonl") if a.get("decision") == "approve" and a.get("carrier") == "slack_thread"]
    18	    pending = [] if live else ["one genuine approval of the Day 1 pack: a person replies `approve <12 hex>` in the card thread in #agent-inbox "
    19	                               "(bin/engine gate register, then bin/engine gate ingest); data/approvals.jsonl holds 0 approvals. "
    20	                               "Only Devin has a Slack ID in 05-brand/people.json; Alex and Meagan need theirs added"]
    21	    return checklib.human(ctx, parts, pending_extra=pending, who="Devin, Alex or Meagan")

codex
The strongest issues are now isolated: one HUMAN-gated row can pass on an unrelated approval, D5 passes when there are no versions, and several D checks accept self-authored “pass” records for tests the rubric says must be rerun. I’m validating the exact predicates and line references before trimming to the 15 highest-value findings.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"D1|D2|D3|D4|D5|D6|D7|D8|all_of\\(\\[\\]|human_tick_pending|seeded-tests|approval-demo|recovery-test\" 03-pipelines/verify/tests 08-audit -g '*.py' -g '*.json' -g '*.md' | head -400" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
08-audit/checks/D6.py:1:"""D6 (CMD plus Jev plus HUMAN): truth and privacy. Machine half: the pack's D6 entries bound to the final's bytes, the redactions.json
08-audit/checks/D6.py:23:        ents = checklib.qc_checks(qc, "D6")
08-audit/checks/D6.py:26:        parts.append((f"{v} every qc.json D6 entry passes except the human tick, and qc.json describes the final bytes on disk", bool(ents) and not bad and same, f"{len(ents)} entries; failing {bad}; sha match {same}"))
08-audit/checks/D6.py:48:    s = ctx.json("07-outputs/acceptance-01/day01/seeded-tests.json", {}) or {}
08-audit/checks/D6.py:53:    parts.append(("the pack lists the private-content tick as an open human item (it never ticks itself)", "D6.human_tick" in items, str(items)))
08-audit/checks/D6.py:54:    pending = daylib.human_tick_pending(ctx, "a person approves the exact final-9x16.mp4 bytes after watching with sound ('I looked for anything private'): reply `approve <12 hex>` on the Slack review card; data/approvals.jsonl holds no approval")
08-audit/checks/HG6.py:76:        ap = [e for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") == "rules.ai_person"]
08-audit/checks/HG7.py:63:    s = ctx.json(f"{daylib.DAY}/seeded-tests.json", {}) or {}
08-audit/checks/HG7.py:70:                     all(e.get("pass") for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") in ("rules.name", "rules.price")) and
08-audit/checks/HG7.py:71:                     len([e for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") in ("rules.name", "rules.price")]) == 2, ""))
08-audit/checks/HG3.py:67:        (plant / "x.txt").write_text("token = 'sk-" + "a1B2c3D4e5F6g7H8i9J0k1L2m3N4" + "'\ncard " + " ".join(["4111"] * 4) + "\n", encoding="utf-8")
08-audit/checks/D2.py:1:"""D2: cuts sit in silence, no dead air over 0.6 s, no black or frozen frames, no repeated take, a visible change every 4 s.
08-audit/checks/D2.py:53:        parts.append(daylib.qc_part(ctx, v, "D2"))
08-audit/checks/HG5.py:4:and match its manifest's postable flag. Files the pack declares as test evidence (seeded-tests.json) are excluded and counted."""
08-audit/checks/HG5.py:18:    st = ctx.json(f"{O}/day01/seeded-tests.json", {}) or {}
08-audit/checks/D4.py:1:"""D4: the first seconds and the ending, read from the render with this check's own tools.
08-audit/checks/D4.py:3:Then the pack's qc.json D4 entries (which include the Jev first-frame judge) must pass and describe the bytes on disk."""
08-audit/checks/D4.py:81:            parts.append(daylib.qc_part(ctx, v, "D4"))
08-audit/checks/D4.py:83:        jev = [x for x in checklib.qc_checks(qc, "D4") if x.get("id") == "hook.first_frame"]
08-audit/checks/D3.py:1:"""D3: captions. Re-checks the VTT against the edited word list (WER), cue sanity, coverage of the last sentence, and line count;
08-audit/checks/D3.py:53:        parts.append(daylib.qc_part(ctx, v, "D3"))
08-audit/checks/E3.py:60:    s = ctx.json(f"{daylib.DAY}/seeded-tests.json", {}) or {}
08-audit/checks/E3.py:64:        es = [e for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") in ("rules.name", "rules.price")]
08-audit/checks/D5.py:1:"""D5: measured on the render: integrated -14 LUFS +/- 1, true peak -1 dBTP or lower. ffmpeg ebur128 run here on every version."""
08-audit/checks/D5.py:14:        parts.append(daylib.qc_part(ctx, v, "D5"))
08-audit/checks/D7.py:1:"""D7: twelve motion blocks. Files, real references, five 1080x1920 frames, a LIVE hyperframes check per block in a scratch stage,
08-audit/checks/D8.py:1:"""D8 (CMD plus HUMAN): the review pack. Machine half: every pack file present and re-hashed to its manifest, review.html is offline and complete
08-audit/checks/D8.py:61:    ad = ctx.json(f"{daylib.DAY}/approval-demo.json", {}) or {}
08-audit/checks/D8.py:66:    rt = ctx.json(f"{daylib.DAY}/recovery-test.json", {}) or {}
08-audit/checks/D8.py:73:    return checklib.human(ctx, parts, record_ids=("D8-timed-review",), who="a reviewer who did not build the pack, plus a second person with a stopwatch")
08-audit/checks/D1.py:1:"""D1: the final's container, measured here with ffprobe on every version; proxy size; original footage unchanged."""
08-audit/checks/D1.py:11:        parts.append(daylib.qc_part(ctx, v, "D1"))

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"def .*D[1-8]|check.*D[1-8]|D[1-8].*test\" 03-pipelines/verify/tests -g '*.py'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 exited 1 in 0ms:
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'git status --short && git log -8 --oneline -- 08-audit/checks/D1.py 08-audit/checks/D2.py 08-audit/checks/D3.py 08-audit/checks/D4.py 08-audit/checks/D5.py 08-audit/checks/D6.py 08-audit/checks/D7.py 08-audit/checks/D8.py' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 exited 128 in 0ms:
fatal: not a git repository (or any of the parent directories): .git

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"urlopen|requests|httpx|urllib|http\\.client|socket|subprocess|ctx\\.sh|ctx\\.engine|zs-slack|api\\.anthropic|api\\.openai|npm|npx|uv \" 08-audit/checks/D{1..8}.py" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
08-audit/checks/D7.py:58:            c = ctx.sh([str(ctx.path(MB)), "check", "--only", n, "--stage", str(stage)], timeout=240)
08-audit/checks/D7.py:61:        parts.append(("npx hyperframes@0.9.70 check passes for every block (run here, in a scratch stage)", bool(names) and not fails, f"{len(names) - len(fails)} of {len(names)} pass; failed {fails}"))
08-audit/checks/D7.py:79:        c = ctx.sh([str(ctx.path(MB)), sub], timeout=120)
08-audit/checks/D7.py:93:        c = ctx.sh([str(ctx.path(MB)), "sync", "--root", str(tmp), "--brand", str(ctx.path("05-brand/brand.json"))], timeout=120, cache=False)
08-audit/checks/D7.py:102:        c = ctx.sh([str(ctx.path(MB)), "rebrand-test", "--only", n], timeout=300)
08-audit/checks/D8.py:21:        drift = [o["path"] for o in man.get("outputs", []) if ctx.sha(daylib.rel(v, o["path"])) != o.get("sha256")]
08-audit/checks/D8.py:48:                      data.get("final_sha256") == ctx.sha(daylib.rel(v, "final-9x16.mp4")), str(data.get("final_sha256"))[:16]))
08-audit/checks/D8.py:49:    # change requests
08-audit/checks/D8.py:50:    m1, m2, m3 = (ctx.sha(daylib.rel(v, "manifest.json")) for v in ("v1", "v2", "v3"))
08-audit/checks/D8.py:59:    f1, f2 = ctx.sha(daylib.rel("v1", "final-9x16.mp4")), ctx.sha(daylib.rel("v2", "final-9x16.mp4"))
08-audit/checks/D6.py:14:    ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(png), "-vf", "scale=iw*3:-1,format=gray", str(vf_png)], timeout=60, cache=False)
08-audit/checks/D6.py:15:    c = ctx.sh([TESS, str(vf_png), "-", "--psm", str(psm)], timeout=60, cache=False)
08-audit/checks/D6.py:25:        same = bool(ctx.sha(daylib.rel(v, "final-9x16.mp4"))) and qc.get("sha256") == ctx.sha(daylib.rel(v, "final-9x16.mp4"))
08-audit/checks/D6.py:34:        ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(f)), "-vf", "fps=1", str(tmp / "f%03d.png")], timeout=180, cache=False)
08-audit/checks/D2.py:31:        c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", *extra, "-i", str(ctx.path(f)), "-vn", "-af", "volumedetect", "-f", "null", "-"], timeout=120)
08-audit/checks/D4.py:30:    ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", *seek, "-i", str(ctx.path(f)), "-frames:v", "1", "-vf", vf, str(png)], timeout=60, cache=False)
08-audit/checks/D4.py:31:    c = ctx.sh([TESS, str(png), "-", "--psm", str(psm)], timeout=60, cache=False)
08-audit/checks/D4.py:50:        c = ctx.sh(["ffmpeg", "-nostdin", "-hide_banner", "-t", "1.5", "-i", str(ctx.path(f)), "-vn", "-af", "silencedetect=n=-35dB:d=0.05", "-f", "null", "-"], timeout=60)
08-audit/checks/D4.py:74:        c = ctx.sh(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(ctx.path(f)), "-frames:v", "1", "-vf", "signalstats,metadata=print:key=lavfi.signalstats.YAVG", "-f", "null", "-"], timeout=60, cache=False)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 03-pipelines/_lib/envsafe.py | sed -n '1,180p'; rg -n \"UV_CACHE|PYTHONPYCACHE|TMPDIR|HOME|XDG_CACHE\" 03-pipelines/_lib 03-pipelines/verify" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""Host policy and the cleaned child environment (HG4). Shared by the model adapter, the version
     2	probes and doctor, so every subprocess the engine starts gets the same sanitised environment.
     3	
     4	No import of the rest of the package: this module sits below `models`, `versions` and `doctor`.
     5	"""
     6	from __future__ import annotations
     7	
     8	import os
     9	import re
    10	from urllib.parse import urlparse
    11	
    12	HOST_DENY: frozenset[str] = frozenset({"api.anthropic.com", "api.openai.com"})
    13	HOST_ALLOW: frozenset[str] = frozenset({
    14	    # subscription CLIs (their own OAuth transport is the subscription lane)
    15	    "claude-cli-oauth", "codex-cli-oauth", "agy-cli", "grok-subscription", "jev-mcp",
    16	    # loopback proxies: Claude 11455, Codex 11456, Gemini 11458; Ollama 11434
    17	    "127.0.0.1:11455", "127.0.0.1:11456", "127.0.0.1:11458", "127.0.0.1:11434",
    18	    "localhost:11455", "localhost:11456", "localhost:11458", "localhost:11434",
    19	    # approved metered lane (billing-lanes.md): DeepSeek
    20	    "api.deepseek.com",
    21	})
    22	
    23	_SECRET_NAME = re.compile(r"(API[_-]?KEY|AUTH[_-]?TOKEN|ACCESS[_-]?TOKEN|SECRET|PASSWORD|PASSWD|PRIVATE[_-]?KEY"
    24	                          r"|(?:^|[_-])(?:TOKEN|KEY)(?:[_-]|$)|REFRESH|BEARER|CREDENTIAL)", re.I)
    25	_BILLED_PREFIXES = ("ANTHROPIC_", "OPENAI_")
    26	_BASE_URL_NAME = re.compile(r"(BASE[_-]?URL|API[_-]?URL|ENDPOINT|API[_-]?HOST)$", re.I)
    27	_PROXY_NAME = re.compile(r"^(?:ALL|HTTPS?|FTP|SOCKS\d?|GRPC)_PROXY$", re.I)
    28	_BILLED_KEY_NAMES = ("ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", "OPENAI_API_KEY", "OPENAI_ORG_ID",
    29	                     "OPENAI_ADMIN_KEY")
    30	def is_secret_name(name: str) -> bool:
    31	    return bool(_SECRET_NAME.search(name.upper()))
    32	
    33	
    34	QUIET_ENV = {"NO_COLOR": "1", "CI": "1", "DO_NOT_TRACK": "1", "HYPERFRAMES_NO_TELEMETRY": "1"}
    35	
    36	
    37	def normalise_host(h: str) -> str:
    38	    h = h.strip().lower()
    39	    if "://" in h:
    40	        u = urlparse(h)
    41	        h = u.netloc or u.path
    42	    return h.split("/")[0]
    43	
    44	
    45	def host_problem(h: str) -> str | None:
    46	    """None when the host is allowed, else the reason it is not."""
    47	    n = normalise_host(h)
    48	    bare = n.split(":")[0]
    49	    for d in HOST_DENY:
    50	        if bare == d or bare.endswith("." + d):
    51	            return f"{d} is a billed API host and is denied"
    52	    if n not in HOST_ALLOW:
    53	        return f"{n} is not on the host allow-list"
    54	    return None
    55	
    56	
    57	def clean_env(parent: dict | None = None, *, keep: tuple[str, ...] = (), extra: dict | None = None) -> tuple[dict, dict]:
    58	    """Return (child_env, env_report). `keep` names variables a lane needs (for example a vendor key
    59	    that is approved for that backend only). Billed Anthropic and OpenAI keys are never kept.
    60	
    61	    Removed: every variable whose name looks like a credential, every ANTHROPIC_* / OPENAI_* variable
    62	    except a base URL that points at an allow-listed host, any other base-URL variable that points at
    63	    a host that is not allow-listed, and any HTTP(S)/ALL/SOCKS proxy variable whose target is not
    64	    allow-listed (an inherited proxy could carry the traffic anywhere). `report["endpoint_hosts"]` lists
    65	    the base-URL hosts that survived, so the run row records the resolved endpoint."""
    66	    parent = dict(os.environ if parent is None else parent)
    67	    child: dict[str, str] = {}
    68	    stripped = 0
    69	    endpoints: list[str] = []
    70	    parent_billed = any(parent.get(n) for n in _BILLED_KEY_NAMES)
    71	    for name, val in parent.items():
    72	        up = name.upper()
    73	        if up in keep and up not in _BILLED_KEY_NAMES:
    74	            child[name] = val
    75	            continue
    76	        if _SECRET_NAME.search(up) or up.startswith(_BILLED_PREFIXES) and not _BASE_URL_NAME.search(up):
    77	            stripped += 1
    78	            continue
    79	        if (_BASE_URL_NAME.search(up) or _PROXY_NAME.match(up)) and val:
    80	            if host_problem(val) is not None:
    81	                stripped += 1
    82	                continue
    83	            if _BASE_URL_NAME.search(up):
    84	                endpoints.append(normalise_host(val))
    85	        child[name] = val
    86	    child.setdefault("NO_COLOR", "1")
    87	    for k, v in (extra or {}).items():
    88	        child[k] = v
    89	    billed_present = any(child.get(n) for n in _BILLED_KEY_NAMES)
    90	    report = {"billed_keys_present": billed_present, "parent_had_billed_key": parent_billed,
    91	              "stripped_count": stripped, "kept_vendor_keys": sorted(k for k in keep if k in child),
    92	              "endpoint_hosts": sorted(set(endpoints))}
    93	    return child, report
    94	
    95	
    96	def tool_env(parent: dict | None = None) -> dict:
    97	    """Environment for a non-model tool subprocess (version probes, ffmpeg, hyperframes render):
    98	    the same sanitiser, no vendor keys kept, quiet flags added."""
    99	    env, _ = clean_env(parent, extra=QUIET_ENV)
   100	    return env
03-pipelines/_lib/tests/test_review_fixes.py:45:                                  parent_env={"CODEX_HOME": str(self.root)})
03-pipelines/_lib/tests/test_review_fixes.py:52:                                runner=ok_runner(calls), parent_env={"CODEX_HOME": str(self.root)})
03-pipelines/_lib/tests/test_review_fixes.py:73:                              parent_env={"CODEX_HOME": str(home)})
03-pipelines/_lib/tests/test_review_fixes.py:79:                              parent_env={"CODEX_HOME": str(home)})
03-pipelines/_lib/tests/test_review_fixes.py:83:                              parent_env={"CODEX_HOME": str(home)})
03-pipelines/_lib/tests/test_review_fixes.py:92:                                parent_env={"CODEX_HOME": str(home)})
03-pipelines/_lib/tests/test_models.py:33:        parent = {"PATH": "/usr/bin", "HOME": "/h", BILLED[0]: "x" * 12, BILLED[1]: "y" * 12,
03-pipelines/_lib/models.py:142:    home = Path(child_env.get("CODEX_HOME") or Path.home() / ".codex")

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "find /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap -maxdepth 3 -type f -name 'mb' -o -name 'hyperframes*' | head -50" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'rg -n "pytest|tmp_path|TemporaryDirectory|tempfile|write|cache" 03-pipelines/cut/tests | head -200' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
03-pipelines/cut/tests/test_review_fixes.py:10:import tempfile
03-pipelines/cut/tests/test_review_fixes.py:161:             "    Path(sys.argv[3]).write_text('held');time.sleep(float(sys.argv[4]))\n")
03-pipelines/cut/tests/test_review_fixes.py:164:        with tempfile.TemporaryDirectory() as t:
03-pipelines/cut/tests/test_review_fixes.py:180:        with tempfile.TemporaryDirectory() as t:
03-pipelines/cut/tests/test_review_fixes.py:184:            (d / ".staging-v1-99999" / "x").write_text("half")
03-pipelines/cut/tests/test_review_fixes.py:204:        with tempfile.TemporaryDirectory() as t:
03-pipelines/cut/tests/test_review_fixes.py:206:            clip.write_bytes(b"x")
03-pipelines/cut/tests/test_review_fixes.py:245:        with tempfile.TemporaryDirectory() as t:
03-pipelines/cut/tests/test_review_fixes.py:251:            with tempfile.TemporaryDirectory() as t:
03-pipelines/cut/tests/test_review_fixes.py:253:                (p / name).write_bytes((p / name).read_bytes() + b" ")
03-pipelines/cut/tests/test_review_fixes.py:257:        with tempfile.TemporaryDirectory() as t:
03-pipelines/cut/tests/test_review_fixes.py:261:            (p / "redactions.json").write_text(json.dumps(red))
03-pipelines/cut/tests/test_review_fixes.py:266:        with tempfile.TemporaryDirectory() as t:
03-pipelines/cut/tests/test_core.py:5:import tempfile
03-pipelines/cut/tests/test_core.py:144:        with tempfile.TemporaryDirectory() as d:
03-pipelines/cut/tests/test_core.py:147:            staged.write_bytes(b"not a video")
03-pipelines/cut/tests/test_core.py:154:        with tempfile.TemporaryDirectory() as d:
03-pipelines/cut/tests/test_core.py:157:            staged.write_bytes(b"x" * 10)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "PYTHONPATH=03-pipelines python3 -c \"from verify.ctx import Ctx,Shared; from pathlib import Path; c=Ctx(Shared(Path('.'),'probe'),'empty'); print('all_of_empty=',c.all_of([]))\"" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
all_of_empty= {'passed': True, 'observed': '', 'parts': []}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "python3 -c \"import importlib.util,pathlib; p=pathlib.Path('08-audit/checks/D4.py'); s=importlib.util.spec_from_file_location('D4',p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); [(lambda hw: print(h,len(hw),'need',max(3,(len(hw)*2+2)//3),'impossible',max(3,(len(hw)*2+2)//3)>len(hw)))(m.words(h)) for h in ['Build','Ship now','Build the next thing','What should we build next now']]\"" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 exited 1 in 0ms:
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "<frozen importlib._bootstrap_external>", line 999, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap/08-audit/checks/D4.py", line 7, in <module>
    from verify import checklib, daylib
ModuleNotFoundError: No module named 'verify'

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "python3 -c \"import re; rx=re.compile(r'\\\\bDAY\\\\b',re.I); print([(s,bool(rx.search(s))) for s in ['DAY 01','DAY 99','TODAY DAY OFF']])\"" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
[('DAY 01', True), ('DAY 99', True), ('TODAY DAY OFF', True)]

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "python3 -c \"import re; secret=[REDACTED_SECRET]'sk-[A-Za-z0-9_\\\\-]{6,}|\\\\bAKIA[0-9A-Z]{12,}|\\\\bxox[abprs]-[A-Za-z0-9\\\\-]{6,}|\\\\bgh[pousr]_[A-Za-z0-9]{12,}|BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY' r'|(?i:api[_-]?key|secret|token|password)\\\\s*[=:]\\\\s*\\\\S{12,}|[\\\\w.+-]+@[\\\\w-]+\\\\.(?:com|net|org|io|co)\\\\b'); print([(s,bool(secret.search(s))) for s in ['alex@example.dev','alex@example.app','alex@example.ai','alex@example.us','alex@example.local','alex@example.com']])\"" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
[('alex@example.dev', False), ('alex@example.app', False), ('alex@example.ai', False), ('alex@example.us', False), ('alex@example.local', False), ('alex@example.com', True)]

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "PYTHONPATH=03-pipelines python3 -c \"import importlib.util,pathlib; p=pathlib.Path('08-audit/checks/D4.py'); s=importlib.util.spec_from_file_location('D4',p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); [(lambda hw: print(h,len(hw),'need',max(3,(len(hw)*2+2)//3),'impossible',max(3,(len(hw)*2+2)//3)>len(hw)))(m.words(h)) for h in ['Build','Ship now','Build the next thing','What should we build next now']]\"" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
Build 1 need 3 impossible True
Ship now 2 need 3 impossible True
Build the next thing 4 need 3 impossible False
What should we build next now 6 need 4 impossible False

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "python3 -c \"import re; s='el.animate([{opacity:0},{opacity:1}], {duration: 500, easing: \\\"linear\\\"})'; lin=[]; [lin.append('css linear') for ln in s.splitlines() if re.search(r'(transition|animation)["'^;]*'"\\\\blinear\\\\b',ln) and 'constant-motion' not in ln]; print('detected=',lin)\"" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
detected= []

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "python3 -c \"import re; t='<style>body{background-image:url(https://tracker.example/x.png)}</style><script>fetch(\\\"https://tracker.example/beacon\\\")</script>'; ext=[u for u in re.findall(r'''(?:src|href)=[\\\"'](https?://["'^'"\\\"']+)''', t)] + re.findall(r'@import\\\\s+url\\\\(\\\\s*[\\\\'\\\\\\\"]?https?://["'^)]+'"', t) + re.findall(r'''<script["'^>]+src=['"\\\"']https?://''', t); print('external=',ext)\"" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
external= []

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "python3 -c \"import json,pathlib; data={'rules':list(range(9)),'cuts':[{'t':99}],'zones':{'fake':True}}; edl={'cuts':[{'out_t':1.0}]}; t='replay 2 s either side replayCut instagram tiktok restore the word at 00:12'; ok=len(data['rules'])==9 and len(data['cuts'])==len(edl['cuts'])>0 and 'replay 2 s either side' in t and 'replayCut' in t; zone=('restore the word at 00:12' in t and bool(__import__('re').search(r'instagram|\\\\bIG\\\\b',t,__import__('re').I)) and 'tiktok' in t.lower() and bool(data.get('zones'))); print('cut_predicate=',ok,'overlay_predicate=',zone,'zones=',data['zones'])\"" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
cut_predicate= True overlay_predicate= True zones= {'fake': True}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "python3 -c \"import json; steps=[{'allowed':True},{'allowed':False},{'allowed':False}]; ad={'steps':steps,'digests_differ':True}; rt={'ok':True,'after_kill':{'final_exists':False},'replay':{'files_in_out_dir':['final-9x16.mp4'],'partials_left':[],'decodes':True},'edl_replay':{'identical_edl':True,'model_calls':0}}; ap=len(steps)>=2 and steps[0].get('allowed') is True and all(s.get('allowed') is False for s in steps[1:3]) and ad.get('digests_differ') is True; rp=rt['replay']; recover=rt.get('ok') is True and rt['after_kill'].get('final_exists') is False and rp.get('files_in_out_dir')==['final-9x16.mp4'] and not rp.get('partials_left') and rp.get('decodes') is True and rt['edl_replay'].get('identical_edl') is True and rt['edl_replay'].get('model_calls')==0; print('handwritten_approval_demo_passes=',ap,'handwritten_recovery_passes=',recover)\"" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
handwritten_approval_demo_passes= True handwritten_recovery_passes= True

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "python3 -c \"rows=[{'decision':'approve','carrier':'slack_thread','payload':{'video_sha256':'unrelated'},'person':'nobody'}]; live=[a for a in rows if a.get('decision')=='approve' and a.get('carrier')=='slack_thread']; print('pending=',[] if live else ['D6 tick'])\"" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
pending= []

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "python3 -c \"s={'all_caught':True,'tests':[{'id':'negation','caught':True},{'id':'edl_negation','caught':True},{'id':'secret','caught':True},{'id':'name','caught':True}]}; ids={t['id']:t['caught'] for t in s['tests']}; print('no_evidence_report_passes=',s.get('all_caught') is True and all(ids.get(k) is True for k in ('negation','edl_negation','secret','name')))\"" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
no_evidence_report_passes= True

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "python3 -c \"import json; man={'inputs':[{'path':'script.txt','sha256':'x'}]}; drift=[]; print('nonempty_inputs_passes_helper=',bool(man.get('inputs')) and not drift,'source footage listed=',any('footage' in i['path'] or 'raw' in i['path'] for i in man['inputs']))\"" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
nonempty_inputs_passes_helper= True source footage listed= False

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "python3 -c \"blocks=['a','b','c','d','e','f']; used={'v1':blocks,'v2':blocks,'v3':blocks}; ok=bool(used) and all(len(u)>=6 for u in used.values()); print('unknown_six_block_names_pass=',ok)\"" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
unknown_six_block_names_pass= True

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"approval_demo|recovery_test|recovery-test|approval-demo|same approval|v1 approved\" 03-pipelines/cut/tests 03-pipelines -g '*.py' | head -200" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
03-pipelines/cut/seeded.py:6:    recovery_test()   a render is killed mid-job (SIGKILL to its own process group), then replayed: one canonical
03-pipelines/cut/seeded.py:8:    approval_demo()   in a throwaway rehearsal store: an approval of v1 does not carry to v2, and the privacy tick
03-pipelines/cut/seeded.py:319:def recovery_test(day, root: Path | None = None) -> dict:
03-pipelines/cut/seeded.py:365:    doc = {"schema": "recovery-test-v1", "day": int(day), "version": n, "ok": ok, "after_kill": state_after_kill,
03-pipelines/cut/seeded.py:371:    atomic.atomic_write_json(cm.day_out_dir(day, root) / "recovery-test.json", {k: v for k, v in doc.items() if k != "log"})
03-pipelines/cut/seeded.py:391:def approval_demo(day, root: Path | None = None) -> dict:
03-pipelines/cut/seeded.py:401:    with tempfile.TemporaryDirectory(prefix="approval-demo-") as t:
03-pipelines/cut/seeded.py:455:    doc = {"schema": "approval-demo-v1", "day": int(day), "store": "throwaway rehearsal store (a temp folder, deleted after the run); nothing live is touched",
03-pipelines/cut/seeded.py:461:    atomic.atomic_write_json(cm.day_out_dir(day, root) / "approval-demo.json", doc)
03-pipelines/cut/cli.py:97:    doc = seeded.recovery_test(a.day)
03-pipelines/cut/cli.py:105:    doc = seeded.approval_demo(a.day)
03-pipelines/cut/cli.py:154:    p = sub.add_parser("approval-demo", help="show that an approval of v1 fails on v2 (rehearsal gate store)")
03-pipelines/email/proof.py:11:  S4  one valid approval sends once; the same approval cannot send twice
03-pipelines/email/proof.py:158:        rec("S4b", "the same approval again", "refused, sink still 1", r2, not r2["executed"] and sink_count(store) == 1)
03-pipelines/verify/decisions.py:82:     "how": "approval of final-9x16.mp4 bytes in the gate ledger (the same approval as B3)"},

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'rg -n "D8|review pack|approval demo|recovery" 03-pipelines/cut/tests/test_*.py | head -200' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
codex
- BLOCK [08-audit/checks/D6.py:54]: `human_tick_pending` clears the HUMAN gate when `data/approvals.jsonl` contains any Slack approval, even one for a different video or person; an unrelated approval plus the `D6.human_tick` open item makes D6 pass. Fix: verify the exact final’s digest through `qc/tick.py verify_tick` and return `waiting` until that bound approval exists.
- BLOCK [08-audit/checks/D5.py:7]: With no `v*` directories, `parts` remains empty and `ctx.all_of([])` returns passed; a missing `O/day01/` gives D5 2 points. Fix: require at least v1 and v2 before the loop.
- BLOCK [08-audit/checks/D6.py:50]: D6 trusts `seeded-tests.json`; a hand-written `{"all_caught":true}` with four `caught:true` booleans passes without running either seeded fault. Fix: rerun the lost-negation, EDL-negation, secret-frame and name tests here and derive the result from their evidence.
- BLOCK [08-audit/checks/D3.py:44]: The claimed re-transcription WER compares captions with the EDL word list, not the rendered audio; a render saying “wrong words” over an unchanged EDL/VTT yields 0% WER here. Fix: extract the final audio, re-transcribe it, and compute WER against that output.
- BLOCK [08-audit/checks/D2.py:52]: Only v1 is independently measured; v2 and v3 are accepted from their own `qc.json`, so a v2 containing a black run or frozen section passes when its QC report says pass. Fix: rerun all D2 detectors on every required version.
- BLOCK [08-audit/checks/D1.py:11]: Watermark detection exists only in the pipeline’s bound-but-trusted D1 report; a CapCut corner watermark with `container.watermark.pass:true` in QC passes D1. Fix: independently extract and OCR the corner regions and re-probe encoder tags.
- BLOCK [08-audit/checks/D6.py:34]: The independent privacy scan samples at 1 fps, not the required 2 fps from every screen source, while Jev and source coverage are trusted from `redactions.json`; a 0.5-second token between samples passes. Fix: extract source frames at 2 fps and run the OCR/Jev checks here against those bytes.
- BLOCK [08-audit/checks/D6.py:26]: D6 never verifies that every script line traces to the day log; a rehearsal with zero `evidence_ref` values passes because the QC `rules.staged` check only requires rehearsal and not-postable metadata. Fix: parse the script and day log and require a valid event reference for every line.
- BLOCK [08-audit/checks/D8.py:30]: The offline test omits inline `fetch("https://…")` and CSS `url(https://…)`; a `review.html` embedding either has `ext=[]` and passes while requiring the network. Fix: enforce a no-network CSP and load the page in a browser session with networking disabled.
- BLOCK [08-audit/checks/D8.py:64]: The v1-to-v2 approval proof trusts `approval-demo.json`; a hand-written two-step result with `allowed` booleans and `digests_differ:true` passes without exercising the gate. Fix: rerun the approval sequence in an inert temporary gate store and recompute the digests.
- BLOCK [08-audit/checks/D8.py:69]: The killed-render proof trusts `recovery-test.json`; a hand-written `ok:true`, canonical-file list and `identical_edl:true` passes without killing or replaying anything. Fix: perform the kill and replay in a temporary copy and derive the result from observed files and decode output.
- BLOCK [08-audit/checks/D8.py:42]: Cut replay is proven only by equal counts plus the strings `replayCut` and “replay 2 s either side”; one EDL cut at 1.0 seconds and one embedded cut at 99.0 seconds passes. Fix: compare every embedded cut time and context with the EDL and execute the replay behavior.
- WARN [08-audit/checks/D4.py:48]: `need` is forced to at least 3, so a valid one- or two-word hook can never satisfy the match threshold; `"Build"` requires 3 matches from one word. Fix: cap the threshold at the number of hook words.
- BLOCK [08-audit/checks/D4.py:57]: The day-label test matches only the word `DAY`; a frame reading `DAY 99` passes the claimed `DAY 01` check. Fix: extract the digits and require the expected day number from `inputs.json`.
- BLOCK [08-audit/checks/D7.py:40]: A reference is considered real from an `https://` prefix alone; `https://example.invalid/ref` with arbitrary provenance and rights fields passes. Fix: require an archived or freshly verified resource tied to a response hash, capture, or stable external identifier.
hook: Stop
hook: Stop Completed
tokens used
175,176
- BLOCK [08-audit/checks/D6.py:54]: `human_tick_pending` clears the HUMAN gate when `data/approvals.jsonl` contains any Slack approval, even one for a different video or person; an unrelated approval plus the `D6.human_tick` open item makes D6 pass. Fix: verify the exact final’s digest through `qc/tick.py verify_tick` and return `waiting` until that bound approval exists.
- BLOCK [08-audit/checks/D5.py:7]: With no `v*` directories, `parts` remains empty and `ctx.all_of([])` returns passed; a missing `O/day01/` gives D5 2 points. Fix: require at least v1 and v2 before the loop.
- BLOCK [08-audit/checks/D6.py:50]: D6 trusts `seeded-tests.json`; a hand-written `{"all_caught":true}` with four `caught:true` booleans passes without running either seeded fault. Fix: rerun the lost-negation, EDL-negation, secret-frame and name tests here and derive the result from their evidence.
- BLOCK [08-audit/checks/D3.py:44]: The claimed re-transcription WER compares captions with the EDL word list, not the rendered audio; a render saying “wrong words” over an unchanged EDL/VTT yields 0% WER here. Fix: extract the final audio, re-transcribe it, and compute WER against that output.
- BLOCK [08-audit/checks/D2.py:52]: Only v1 is independently measured; v2 and v3 are accepted from their own `qc.json`, so a v2 containing a black run or frozen section passes when its QC report says pass. Fix: rerun all D2 detectors on every required version.
- BLOCK [08-audit/checks/D1.py:11]: Watermark detection exists only in the pipeline’s bound-but-trusted D1 report; a CapCut corner watermark with `container.watermark.pass:true` in QC passes D1. Fix: independently extract and OCR the corner regions and re-probe encoder tags.
- BLOCK [08-audit/checks/D6.py:34]: The independent privacy scan samples at 1 fps, not the required 2 fps from every screen source, while Jev and source coverage are trusted from `redactions.json`; a 0.5-second token between samples passes. Fix: extract source frames at 2 fps and run the OCR/Jev checks here against those bytes.
- BLOCK [08-audit/checks/D6.py:26]: D6 never verifies that every script line traces to the day log; a rehearsal with zero `evidence_ref` values passes because the QC `rules.staged` check only requires rehearsal and not-postable metadata. Fix: parse the script and day log and require a valid event reference for every line.
- BLOCK [08-audit/checks/D8.py:30]: The offline test omits inline `fetch("https://…")` and CSS `url(https://…)`; a `review.html` embedding either has `ext=[]` and passes while requiring the network. Fix: enforce a no-network CSP and load the page in a browser session with networking disabled.
- BLOCK [08-audit/checks/D8.py:64]: The v1-to-v2 approval proof trusts `approval-demo.json`; a hand-written two-step result with `allowed` booleans and `digests_differ:true` passes without exercising the gate. Fix: rerun the approval sequence in an inert temporary gate store and recompute the digests.
- BLOCK [08-audit/checks/D8.py:69]: The killed-render proof trusts `recovery-test.json`; a hand-written `ok:true`, canonical-file list and `identical_edl:true` passes without killing or replaying anything. Fix: perform the kill and replay in a temporary copy and derive the result from observed files and decode output.
- BLOCK [08-audit/checks/D8.py:42]: Cut replay is proven only by equal counts plus the strings `replayCut` and “replay 2 s either side”; one EDL cut at 1.0 seconds and one embedded cut at 99.0 seconds passes. Fix: compare every embedded cut time and context with the EDL and execute the replay behavior.
- WARN [08-audit/checks/D4.py:48]: `need` is forced to at least 3, so a valid one- or two-word hook can never satisfy the match threshold; `"Build"` requires 3 matches from one word. Fix: cap the threshold at the number of hook words.
- BLOCK [08-audit/checks/D4.py:57]: The day-label test matches only the word `DAY`; a frame reading `DAY 99` passes the claimed `DAY 01` check. Fix: extract the digits and require the expected day number from `inputs.json`.
- BLOCK [08-audit/checks/D7.py:40]: A reference is considered real from an `https://` prefix alone; `https://example.invalid/ref` with arbitrary provenance and rights fields passes. Fix: require an archived or freshly verified resource tied to a response hash, capture, or stable external identifier.

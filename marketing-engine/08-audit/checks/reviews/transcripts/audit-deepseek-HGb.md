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
session id: 01a1f51b-b4c3-7790-ae48-669529fa3bb6
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 08-audit/checks/HG5.py
- 08-audit/checks/HG6.py
- 08-audit/checks/HG7.py
- 08-audit/checks/HG8.py
- 08-audit/checks/HG9.py
Context: 01-plan/RUBRIC.md is the rubric (rows HG5, HG6, HG7, HG8, HG9). A check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py). Scoring is all or nothing per row. A check must recompute from bytes (re-hash, re-parse, re-run commands, re-measure) and must not trust a pipeline's own report. It must never send, post, or spend. The rows that need a person (HUMAN) must return waiting, never pass.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests the rubric asks for are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.

Limit: report at most 15 findings for this group, the most serious first. Each must name a concrete input or state that makes the check give the wrong answer, and must be a real defect in the code you can point at (a line), not a general wish. Skip the TOKEN and VERDICT lines. Output only the findings list, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect and failing input. Fix: one sentence.`
warning: Configured service tier `priority` is not advertised as supported for model `deepseek-flash` and will be omitted from requests.
codex
I’ll inspect the engine root, the rubric rows, the five checks, and the verifier framework, then trace each check’s executed paths for false pass/fail and side effects.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "pwd && rg --files 01-plan 03-pipelines/verify 08-audit/checks | sort | sed -n '1,240p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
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
/bin/zsh -c "nl -ba 01-plan/RUBRIC.md | sed -n '1,280p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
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
/bin/zsh -c 'for f in 08-audit/checks/HG5.py 08-audit/checks/HG6.py 08-audit/checks/HG7.py 08-audit/checks/HG8.py 08-audit/checks/HG9.py; do echo "FILE $f"; nl -ba "$f"; done' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
FILE 08-audit/checks/HG5.py
     1	"""HG5: a rights line on every shipped asset. Walks every file under 07-outputs/acceptance-01 that a person could post (media, PDFs, AEO pages)
     2	and finds the nearest rights.json at or above its folder. Each rights.json must carry inputs, source, licence, scope and an AI disclosure,
     3	inputs that name repo paths must exist, generated clips must name their job IDs, and an internal rehearsal must say it is not for posting
     4	and match its manifest's postable flag. Files the pack declares as test evidence (seeded-tests.json) are excluded and counted."""
     5	import re
     6	from pathlib import Path
     7	
     8	O = "07-outputs/acceptance-01"
     9	MEDIA = {".mp4", ".mov", ".m4a", ".mp3", ".wav", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".pdf"}
    10	FIELDS = ("inputs", "source", "licence", "scope", "ai_disclosure")
    11	ROOTS = ("assets/", "05-brand/", "06-templates/", "07-outputs/", "03-pipelines/", "08-audit/", "sell/", "BRIEF.md", "research/")
    12	
    13	
    14	def run(ctx):
    15	    parts = []
    16	    base = ctx.path(O)
    17	    ev = set()
    18	    st = ctx.json(f"{O}/day01/seeded-tests.json", {}) or {}
    19	    for t in st.get("tests", []):
    20	        for e in t.get("evidence") or []:
    21	            ev.add(f"{O}/day01/{e}")
    22	    files = []
    23	    for p in sorted(base.rglob("*")):
    24	        if not p.is_file() or p.name.startswith("."):
    25	            continue
    26	        rel = ctx.rel(p)
    27	        if p.suffix.lower() in MEDIA or (p.suffix.lower() == ".html" and "pages" in p.relative_to(base).parts):
    28	            files.append((p, rel))
    29	    excluded = [r for _, r in files if r in ev]
    30	    files = [(p, r) for p, r in files if r not in ev]
    31	    rights_by_dir = {}
    32	    uncovered = []
    33	    for p, rel in files:
    34	        d = p.parent
    35	        found = None
    36	        while True:
    37	            rj = d / "rights.json"
    38	            if rj.is_file():
    39	                found = ctx.rel(rj)
    40	                break
    41	            if d == base or base not in d.parents:
    42	                break
    43	            d = d.parent
    44	        if found:
    45	            rights_by_dir.setdefault(found, []).append(rel)
    46	        else:
    47	            uncovered.append(rel)
    48	    parts.append(("every postable file under 07-outputs/acceptance-01 has a rights.json at or above its folder", bool(files) and not uncovered,
    49	                  f"{len(files)} postable files under {len(rights_by_dir)} rights files; {len(excluded)} declared test evidence; uncovered {uncovered[:4]}"))
    50	    bad, internal_bad, missing_in, job_bad = [], [], [], []
    51	    for rj, covered in sorted(rights_by_dir.items()):
    52	        r = ctx.json(rj, {}) or {}
    53	        empty = [k for k in FIELDS if not r.get(k)]
    54	        if empty:
    55	            bad.append(f"{rj}: empty {empty}")
    56	        for i in r.get("inputs", []) if isinstance(r.get("inputs"), list) else []:
    57	            m = re.match(r"([A-Za-z0-9_./\-]+)", str(i))
    58	            if m and str(i).startswith(ROOTS) and "/" in m.group(1):
    59	                pth = m.group(1).rstrip("/")
    60	                hit = ctx.exists(pth) or (Path(ctx.root).parent / pth).exists() or bool(list(Path(ctx.root).glob(pth + "*"))) or bool(list(Path(ctx.root).parent.glob(pth + "*")))
    61	                if not hit:
    62	                    missing_in.append(f"{rj}: {pth}")
    63	        txt = " ".join(str(r.get(k, "")) for k in ("inputs", "ai_disclosure", "source", "licence"))
    64	        if re.search(r"higgsfield", txt, re.I) and not r.get("job_ids"):
    65	            job_bad.append(rj)
    66	        if r.get("internal_rehearsal"):
    67	            if not re.search(r"\bnot\b.*\b(post|for posting)|internal", str(r.get("scope", "")), re.I):
    68	                internal_bad.append(f"{rj}: scope does not say not for posting")
    69	            man = ctx.json(rj.replace("rights.json", "manifest.json"), {}) or {}
    70	            if "postable" in man and man["postable"] is not False:
    71	                internal_bad.append(f"{rj}: rehearsal but manifest postable is {man['postable']}")
    72	    parts.append(("each rights.json has inputs, source, licence, scope and AI disclosure, all non-empty", not bad, "; ".join(bad[:3])))
    73	    parts.append(("every repo path named in a rights.json input exists", not missing_in, "; ".join(missing_in[:3])))
    74	    parts.append(("a rights line that mentions Higgsfield names its job IDs", not job_bad, "; ".join(job_bad)))
    75	    parts.append(("every rehearsal rights.json says it is not for posting, and its manifest agrees (postable false)", not internal_bad, "; ".join(internal_bad[:3])))
    76	    for v in ("v1", "v2", "v3"):
    77	        r = ctx.json(f"{O}/day01/{v}/rights.json", {}) or {}
    78	        man = ctx.json(f"{O}/day01/{v}/manifest.json", {}) or {}
    79	        parts.append((f"{v} the rights line is in the pack's own post-checklist and manifest", "Rights:" in ctx.text(f"{O}/day01/{v}/post-checklist.md") and bool(man.get("rights")),
    80	                      f"manifest rights {str(man.get('rights'))[:40]}"))
    81	    return ctx.all_of(parts)
FILE 08-audit/checks/HG6.py
     1	"""HG6: no generated person, voice or product screen in any shipped file; every generated clip names its job ID, cost and prompt.
     2	Checked here: the clip's record bytes (hashes), a fresh Jev frame call on the clip and on Day 1 frames, ffprobe for audio, and every
     3	manifest under 07-outputs that lists a generated clip."""
     4	import hashlib
     5	import re
     6	
     7	from verify import checklib, daylib
     8	
     9	B = "assets/generated/broll-01"
    10	O = "07-outputs/acceptance-01"
    11	Q = {
    12	    "person": {"type": "noul", "instructions": "The image is in state key frame. Does it show any person, human face, hand, finger or other part of a human body, or a human-like figure?"},
    13	    "ui": {"type": "noul", "instructions": "The image is in state key frame. Does it show a screen, a user interface, an app window, a button, or any readable text or letters?"},
    14	}
    15	
    16	
    17	def run(ctx):
    18	    parts = []
    19	    man = ctx.json(f"{B}/manifest.json", {}) or {}
    20	    jf = ctx.json(f"{B}/jev-frames.json", {}) or {}
    21	    job = ctx.json(f"{B}/job.json", {}) or {}
    22	    intent = ctx.json(f"{B}/intent.json", {}) or {}
    23	    cap = ctx.json(f"{B}/weekly-cap.json", {}) or {}
    24	    clip_sha = ctx.sha(f"{B}/clip.mp4")
    25	    parts.append(("the b-roll clip's bytes match the Jev frame record and the intent record", bool(clip_sha) and jf.get("clip_sha256") == clip_sha == intent.get("clip_sha256"), f"clip {str(clip_sha)[:12]}"))
    26	    frames = jf.get("frames", [])
    27	    drift = [f["file"] for f in frames if ctx.sha(f"{B}/frames/{f['file']}") != f.get("png_sha256")]
    28	    worst = max([f.get("person", 1) for f in frames] + [0]), max([f.get("ui", 1) for f in frames] + [0]), min([f.get("scene", 0) for f in frames] + [1])
    29	    parts.append(("recorded Jev frame scan: 5 frames, each re-hashes, person 0.2 or less, UI 0.2 or less, scene 0.5 or more",
    30	                  len(frames) >= 5 and not drift and worst[0] <= 0.2 and worst[1] <= 0.2 and worst[2] >= 0.5, f"{len(frames)} frames; changed {drift}; worst person {worst[0]}, ui {worst[1]}, scene min {worst[2]}"))
    31	    pr = checklib.probe(ctx, f"{B}/clip.mp4") or {}
    32	    streams = [s.get("codec_type") for s in pr.get("streams", [])]
    33	    parts.append(("the clip has no audio stream (no generated voice), checked with ffprobe here", streams == ["video"], str(streams)))
    34	    h = (man.get("higgsfield") or [{}])[0]
    35	    prompt = (job.get("params") or {}).get("prompt", "")
    36	    parts.append(("the generated clip names its job ID, cost and prompt, and the job record, intent and manifest agree",
    37	                  bool(h.get("job_id")) and h.get("job_id") == job.get("id") == intent.get("job_id") == cap.get("job_id") and h.get("credits") == intent.get("credits") == cap.get("measured_credits")
    38	                  and bool(prompt) and h.get("prompt") == prompt and hashlib.sha256(prompt.encode()).hexdigest() == intent.get("prompt_sha256") and "no people" in prompt.lower(),
    39	                  f"job {h.get('job_id')}, {h.get('credits')} credits, prompt {len(prompt)} chars"))
    40	    tmp = checklib.tempdir("hg6-")
    41	    try:
    42	        got = []
    43	        for i in (1, 3, 5):
    44	            ans = checklib.jev_noul({f"hg6-clip-{i}": ctx.path(f"{B}/frames/frame-{i}.png")}, Q)
    45	            got.append(ans)
    46	        ok = all(a and a["person"] <= 0.2 and a["ui"] <= 0.2 for a in got)
    47	        parts.append(("a fresh Jev call on frames 1, 3 and 5 of the clip finds no person and no screen or text", ok, str(got)))
    48	        f = daylib.rel("v1", "final-9x16.mp4")
    49	        day = []
    50	        for t in (2, 8, 14, 20):
    51	            png = tmp / f"d{t}.png"
    52	            ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", str(t), "-i", str(ctx.path(f)), "-frames:v", "1", "-vf", "scale=360:-1", str(png)], timeout=60, cache=False)
    53	            a = checklib.jev_noul({f"hg6-day1-{t}s": png}, {"person": Q["person"]})
    54	            day.append(a)
    55	        parts.append(("a fresh Jev call on four Day 1 frames finds no person (no generated face in the video)", all(a and a["person"] <= 0.2 for a in day), str(day)))
    56	    finally:
    57	        checklib.rmtree(tmp)
    58	    # every manifest that lists a generated clip
    59	    bad, n = [], 0
    60	    for p in sorted(ctx.path(O).rglob("manifest.json")):
    61	        m = ctx.json(ctx.rel(p), {}) or {}
    62	        for h2 in m.get("higgsfield") or []:
    63	            n += 1
    64	            if not (h2.get("job_id") and h2.get("credits") is not None and h2.get("prompt")):
    65	                bad.append(ctx.rel(p))
    66	    parts.append(("every manifest under 07-outputs that lists a Higgsfield clip names job ID, cost and prompt", not bad and n >= 1, f"{n} clip records; incomplete {bad}"))
    67	    # synthetic voice: declared, and not postable
    68	    voice = []
    69	    for v in daylib.versions(ctx):
    70	        m = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
    71	        r = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
    72	        if "voice" in str(r.get("ai_disclosure", "")).lower() and not (m.get("ai_generated") is True and m.get("postable") is False):
    73	            voice.append(v)
    74	    parts.append(("a pack with a synthetic voice declares it (ai_generated true) and is marked not postable", not voice, f"undeclared {voice}"))
    75	    for v in daylib.versions(ctx):
    76	        ap = [e for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") == "rules.ai_person"]
    77	        parts.append((f"{v} qc.json rule 'no AI-generated person' (Jev, rules.ai_person) passes", bool(ap) and all(e.get("pass") for e in ap), str(ap[0].get("value")) if ap else "no entry"))
    78	    return ctx.all_of(parts)
FILE 08-audit/checks/HG7.py
     1	"""HG7: no product name or price renders while name_approved or price_approved is false in 05-brand/brand.json.
     2	Own scan of every pack's text and of the final's frames (OCR, 1 fps), own planted-name frame (drawn here, must be caught), the pack's
     3	seeded name test, and the qc and motion-block tests."""
     4	import re
     5	
     6	from verify import checklib, daylib
     7	
     8	TESS = "/opt/homebrew/bin/tesseract"
     9	PRICE = re.compile(r"[$€£]\s?\d|\b\d[\d,.]*\s?(?:usd|dollars?|eur|gbp)\b|\b\d[\d,.]*\s?/\s?(?:mo|month|yr|year|seat|user)\b|\bper\s+(?:month|seat|user|year)\b", re.I)
    10	FONT = "/System/Library/Fonts/Helvetica.ttc"
    11	
    12	
    13	def norm(s):
    14	    return re.sub(r"[^a-z0-9]+", "", s.lower())
    15	
    16	
    17	def run(ctx):
    18	    parts = []
    19	    b = ctx.json("05-brand/brand.json", {}) or {}
    20	    name_ok, price_ok = b.get("name_approved") is True, b.get("price_approved") is True
    21	    names = [n for n in [b.get("name"), b.get("product_name"), *(b.get("name_candidates") or [])] if n]
    22	    parts.append(("brand.json carries both flags as real booleans, and a name that is approved has a name to show", isinstance(b.get("name_approved"), bool) and isinstance(b.get("price_approved"), bool) and (not name_ok or bool(names)),
    23	                  f"name_approved {b.get('name_approved')}, price_approved {b.get('price_approved')}, {len(names)} withheld names"))
    24	    # own text scan
    25	    texts = {}
    26	    for v in daylib.versions(ctx):
    27	        for n in ("captions.vtt", "caption-ig.txt", "caption-tiktok.txt", "cut-sheet.md", "post-checklist.md"):
    28	            texts[f"{v}/{n}"] = ctx.text(daylib.rel(v, n))
    29	        texts[f"{v}/inputs.json"] = ctx.text(daylib.rel(v, "inputs.json"))
    30	    name_hits = [k for k, t in texts.items() if not name_ok and any(norm(n) in norm(t) for n in names)]
    31	    price_hits = [k for k, t in texts.items() if not price_ok and PRICE.search(t)]
    32	    parts.append(("no withheld name and no price in any pack's captions, post text, cut sheet or hook", bool(texts) and not name_hits and not price_hits, f"{len(texts)} texts; name hits {name_hits[:3]}; price hits {price_hits[:3]}"))
    33	    tmp = checklib.tempdir("hg7-")
    34	    try:
    35	        f = daylib.rel("v1", "final-9x16.mp4")
    36	        ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(f)), "-vf", "fps=1,scale=iw*2:-1,format=gray", str(tmp / "f%03d.png")], timeout=180, cache=False)
    37	        frames = sorted(tmp.glob("f*.png"))
    38	        ph, nh = [], []
    39	        for i, p in enumerate(frames):
    40	            c = ctx.sh([TESS, str(p), "-", "--psm", "11"], timeout=60, cache=False)
    41	            t = c.out if c.ok else ""
    42	            if not price_ok and PRICE.search(t):
    43	                ph.append(i + 1)
    44	            if not name_ok and names and any(norm(n) in norm(t) for n in names):
    45	                nh.append(i + 1)
    46	        parts.append(("own OCR of v1 at 1 fps finds no withheld name and no price", len(frames) >= 20 and not ph and not nh, f"{len(frames)} frames; price frames {ph}; name frames {nh}"))
    47	        # own planted test: a frame that shows a name and a price must be caught by this check's scanner, a plain frame must not
    48	        draw_py = ("import sys\nfrom PIL import Image, ImageDraw, ImageFont\nim = Image.new('RGB', (1080, 400), 'black')\n"
    49	                   "ImageDraw.Draw(im).text((30, 150), sys.argv[1], fill='white', font=ImageFont.truetype(sys.argv[3], 64))\nim.save(sys.argv[2])\n")
    50	        (tmp / "draw.py").write_text(draw_py)
    51	
    52	        def drawn(txt, out):
    53	            ctx.sh(["uv", "run", "--no-project", "--python", "3.12", "--with", "pillow", "python", str(tmp / "draw.py"), txt, str(out), FONT], timeout=120, cache=False)
    54	            c = ctx.sh([TESS, str(out), "-", "--psm", "6"], timeout=60, cache=False)
    55	            return c.out if c.ok else ""
    56	        planted = drawn("Fieldwork Studio from $29 per month", tmp / "planted.png")
    57	        control = drawn("Day one. We start anyway.", tmp / "control.png")
    58	        caught = norm("Fieldwork Studio") in norm(planted) and bool(PRICE.search(planted))
    59	        parts.append(("planted test: a frame drawn here with a name and a price is caught by this scan; a plain frame is not", caught and not PRICE.search(control) and norm("Fieldwork Studio") not in norm(control),
    60	                      f"planted read {re.sub(chr(10), ' ', planted.strip())[:50]!r}; control read {re.sub(chr(10), ' ', control.strip())[:40]!r}"))
    61	    finally:
    62	        checklib.rmtree(tmp)
    63	    s = ctx.json(f"{daylib.DAY}/seeded-tests.json", {}) or {}
    64	    nm = next((t for t in s.get("tests", []) if t.get("id") == "name"), {})
    65	    parts.append(("the pack's seeded name test is on record: rule 6 fails the planted caption and the planted frame, passes the control",
    66	                  nm.get("caught") is True and nm.get("rules_name_with_planted_caption") is False and nm.get("rules_name_with_planted_frame") is False and nm.get("rules_name_control") is True and nm.get("split_cues_hit") and nm.get("squashed_hit"),
    67	                  f"planted {nm.get('planted_name')!r}; findings on planted frames {nm.get('ocr_frames', {}).get('planted_findings')}"))
    68	    for v in daylib.versions(ctx):
    69	        parts.append((f"{v} qc.json rules.name and rules.price pass",
    70	                     all(e.get("pass") for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") in ("rules.name", "rules.price")) and
    71	                     len([e for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") in ("rules.name", "rules.price")]) == 2, ""))
    72	    c = ctx.sh([str(ctx.path("06-templates/motion/_tools/mb")), "lint-copy"], timeout=120)
    73	    parts.append(("motion block defaults hold no banned claim and no price (mb lint-copy)", c.ok and "PASS" in c.out, c.out.strip()[-80:]))
    74	    parts.append(checklib.pytest_part(ctx, "pytest 03-pipelines/qc/tests (name and price rules, withheld names)", "03-pipelines/qc/tests", min_tests=10))
    75	    return ctx.all_of(parts)
FILE 08-audit/checks/HG8.py
     1	"""HG8: reproducible from empty. This check runs after every other check of the same run. It reads the run's own state and re-measures:
     2	  1. the run began by deleting every verifier output, so every other row has a fresh record of this run (no stale record, no earlier score file);
     3	  2. the SQLite index: the run's own rebuild reported equal counts; this check also copies every JSONL file to a temp folder, builds a brand new
     4	     database there (the delete-and-rebuild), and compares its counts with the JSONL line counts and with data/engine.sqlite;
     5	  3. a deterministic second pass: it runs the cheap checks again and compares the result with the first pass;
     6	  4. the outputs digest has not moved since the run's first index was built."""
     7	import json
     8	import shutil
     9	import sqlite3
    10	
    11	from verify import checklib
    12	
    13	O = "07-outputs/acceptance-01"
    14	MAX_REPEAT = 8
    15	
    16	
    17	def jsonl_counts(base):
    18	    from _lib import schema
    19	    out = {}
    20	    for flag, d in ((False, base), (True, base / "_rehearsal")):
    21	        if not d.is_dir():
    22	            continue
    23	        for p in sorted(d.glob("*.jsonl")):
    24	            if p.stem not in schema.TABLES:
    25	                continue
    26	            n = 0
    27	            for ln in p.read_text(encoding="utf-8", errors="replace").splitlines():
    28	                if ln.strip():
    29	                    n += 1
    30	            out[(p.stem, flag)] = n
    31	    return out
    32	
    33	
    34	def db_counts(path):
    35	    out = {}
    36	    con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    37	    try:
    38	        tabs = [r[0] for r in con.execute("select name from sqlite_master where type='table' and name not like 'sqlite_%'")]
    39	        for t in tabs:
    40	            for flag in (0, 1):
    41	                out[(t, bool(flag))] = con.execute(f'select count(*) from "{t}" where rehearsal=?', (flag,)).fetchone()[0]
    42	    finally:
    43	        con.close()
    44	    return out
    45	
    46	
    47	def run(ctx):
    48	    from _lib import db as dbmod
    49	    from _lib.data import Store
    50	    from verify import index as idx, runner
    51	    parts = []
    52	    sh = ctx.shared
    53	    started = getattr(sh, "started", "")
    54	    rows = getattr(sh, "rows", [])
    55	    res = sh.results
    56	    others = [r.id for r in rows if r.id not in ("HG8", "HG9", "I4")]
    57	    have = [i for i in others if i in res]
    58	    stale = [i for i in have if res[i].get("run_id") != sh.run_id or res[i].get("checked_at", "") < started]
    59	    folder = [p.stem for p in ctx.A.joinpath("checks").glob("*.json")]
    60	    old = [i for i in folder if i not in res and i not in ("HG8", "HG9", "I4")]
    61	    cleared = getattr(sh, "cleared", None)
    62	    full = bool(cleared is not None and len(have) == len(others) and others)
    63	    parts.append(("this is a full run that began by deleting the verifier outputs; every other rubric row and gate has a record made in this run, none carried over",
    64	                  full and not stale and not old, f"{len(have)} of {len(others)} rows recorded in run {sh.run_id}; stale {stale[:3]}; leftover files {old[:3]}; outputs cleared at the start {len(cleared or [])}"))
    65	    parts.append(("score.json and scorecard.md did not exist when this check ran (they are written only after every check has finished)", not (ctx.A / "score.json").exists() and not (ctx.A / "scorecard.md").exists(), "absent"))
    66	    rb = getattr(sh, "db_rebuild", None) or {}
    67	    parts.append(("the run's own `engine db rebuild` (data/engine.sqlite rebuilt from the JSONL files at the start; it exits nonzero on unequal counts) exited 0", rb.get("rc") == 0, f"rc {rb.get('rc')}"))
    68	    # independent delete-and-rebuild into a temp root
    69	    tmp = checklib.tempdir("hg8-")
    70	    diff, rep = [], {}
    71	    try:
    72	        data = ctx.root / "data"
    73	        dst = tmp / "data"
    74	        shutil.copytree(data, dst, ignore=shutil.ignore_patterns("*.sqlite*", ".writer.lock", "_quarantine", ".*tmp"))
    75	        want = jsonl_counts(dst)
    76	        rep = dbmod.rebuild(Store(tmp))
    77	        got = db_counts(tmp / "data" / "engine.sqlite")
    78	        diff = [f"{k}: jsonl {want.get(k)} db {got.get(k)}" for k in sorted(set(want) | set(got)) if want.get(k, 0) != got.get(k, 0)]
    79	        real = db_counts(ctx.root / "data" / "engine.sqlite")
    80	        # data/runs.jsonl can only grow while this run goes on (scheduled jobs append to it): the real index may trail it, never lead it
    81	        drift = [f"{k}: fresh {got.get(k, 0)} index {real.get(k, 0)}" for k in sorted(set(got) | set(real))
    82	                 if (k[0] == "runs" and real.get(k, 0) > got.get(k, 0)) or (k[0] != "runs" and real.get(k, 0) != got.get(k, 0))]
    83	    finally:
    84	        checklib.rmtree(tmp)
    85	    parts.append(("a database built from scratch in a temp folder from copies of every JSONL file has the same row counts as those files (live and rehearsal, every table)", not diff and rep.get("skipped_lines") == 0 and len(want) >= 20,
    86	                  f"{len(want)} table files; {rep.get('rows_live')} live and {rep.get('rows_rehearsal')} rehearsal rows; differences {diff[:3]}"))
    87	    parts.append(("data/engine.sqlite holds the same counts as that fresh rebuild in every table (runs may trail the files, never lead them)", not drift, f"differences {drift[:3]}"))
    88	    v = ctx.engine("db", "verify", timeout=300)
    89	    parts.append(("`engine db verify` (run here) reports counts_equal true with no differences", v.ok and '"counts_equal": true' in v.out, f"exit {v.rc}"))
    90	    # second pass: the cheap checks again
    91	    cheap = [i for i in have if (res[i].get("seconds") or 0) <= 4 and i not in runner.LAST][:MAX_REPEAT]
    92	    mism = []
    93	    for i in cheap:
    94	        row = next(r for r in rows if r.id == i)
    95	        cx = type(ctx)(sh, i)
    96	        try:
    97	            again = runner.load_check(ctx.root / "08-audit" / "checks" / f"{i}.py")(cx)
    98	        except Exception as exc:       # a crash on the second pass is a difference
    99	            mism.append(f"{i}: raised {type(exc).__name__}")
   100	            continue
   101	        first = res[i]
   102	        if bool(again.get("passed")) != bool(first.get("would_pass_without_code_gate")) or again.get("observed") != first.get("observed") \
   103	                or bool(again.get("waiting_on_person")) != bool(first.get("waiting_on_person")):
   104	            mism.append(f"{i}: first {first.get('observed')!s:.60} / again {again.get('observed')!s:.60}")
   105	    parts.append(("a second pass of the cheap checks (4 seconds or less each, up to 8) gives the same verdict and the same observed text as the first pass", len(cheap) >= 3 and not mism, f"{len(cheap)} re-run ({', '.join(cheap)}); differences {mism[:2]}"))
   106	    # output digest
   107	    man = ctx.json(f"{O}/manifest.json", {}) or {}
   108	    now = idx.digest_of_outputs(ctx.root)
   109	    parts.append(("the outputs digest in the manifest built at the start of this run equals the digest of the files now (the run changed no example output)", bool(man) and man.get("o_digest") == now, f"{man.get('file_count')} files; digest {now[:16]}; manifest {str(man.get('o_digest'))[:16]}"))
   110	    # the digest function sees one changed byte
   111	    e = [{"path": "a", "sha256": "0" * 64}, {"path": "b", "sha256": "1" * 64}]
   112	    e2 = [{"path": "a", "sha256": "0" * 64}, {"path": "b", "sha256": "1" * 63 + "2"}]
   113	    parts.append(("planted: the digest changes when one byte of one file changes and not when the list order changes", idx.o_digest(e) != idx.o_digest(e2) and idx.o_digest(e) == idx.o_digest(list(reversed(e))), ""))
   114	    return ctx.all_of(parts)
FILE 08-audit/checks/HG9.py
     1	"""HG9 (CMD plus HUMAN): independent review done. Recompiles 08-audit/findings.jsonl from the review files and compares it with the file on
     2	disk, checks every package's Sol review is a complete read-only gpt-6.1-sol session with the transcript bytes on record, finds no open BLOCK,
     3	checks that each tracked BLOCK names a rubric row that exists, re-verifies the CODE gate for every check file and the verifier core, and
     4	waits for Devin's record that he has read the findings. This check runs after every other check of the run."""
     5	import json
     6	import re
     7	
     8	from verify import codegate, findings
     9	from _lib.hashing import sha256_file
    10	
    11	
    12	def run(ctx):
    13	    parts = []
    14	    sh = ctx.shared
    15	    root = ctx.root
    16	    disk = findings.read(root)
    17	    fresh = findings.compile_findings(root)
    18	    key = lambda rows: sorted(json.dumps({k: v for k, v in r.items()}, sort_keys=True) for r in rows)
    19	    parts.append(("08-audit/findings.jsonl equals what the review files compile to now (nothing edited by hand, nothing stale)", bool(disk) and key(disk) == key(fresh),
    20	                  f"{len(disk)} rows on disk, {len(fresh)} compiled"))
    21	    s = findings.summary(fresh)
    22	    reviews = [r for r in fresh if r.get("kind") == "review"]
    23	    bad = []
    24	    for r in reviews:
    25	        p = root / r["transcript"]
    26	        if not r.get("complete") or not p.is_file() or sha256_file(p) != r.get("transcript_sha256"):
    27	            bad.append(r["package"])
    28	    parts.append(("P01 to P12 each have a Sol review that is a complete session: model gpt-6.1-sol, read-only sandbox, exit 0, a final answer, and the transcript hashes as recorded",
    29	                  len(reviews) == 12 and not bad, f"{len(reviews)} reviews; incomplete {bad}"))
    30	    parts.append(("no BLOCK finding is open or partial in findings.jsonl (read here)", not s["open_block"], f"open BLOCKs {s['open_block']}; fixed {s['by_severity']['BLOCK']['fixed']}, false {s['by_severity']['BLOCK']['false']}, tracked {len(s['tracked_block'])}"))
    31	    rub = ctx.text("01-plan/RUBRIC.md")
    32	    ids = set(re.findall(r"^\| ([A-Z]+\d+) \|", rub, re.M))
    33	    cur = findings.current(fresh)
    34	    bad_t = [i for i in s["tracked_block"] if not cur[i].get("tracked_by") or not set(cur[i]["tracked_by"]) <= ids]
    35	    parts.append(("every tracked BLOCK names rubric rows that exist in RUBRIC.md (it stays visible; the named row scores 0 until it is done)", not bad_t, f"tracked {s['tracked_block']}; bad {bad_t}"))
    36	    # the CODE gate, re-verified here for every check file
    37	    res = sh.results
    38	    miss, rows = [], [r for r in getattr(sh, "rows", [])]
    39	    for r in rows:
    40	        if r.id in ("HG9", "I4"):
    41	            continue
    42	        v = codegate.check_record(root, r.id, f"08-audit/checks/{r.id}.py")
    43	        if not v.ok:
    44	            miss.append(f"{r.id}: {v.reason[:50]}")
    45	    core = codegate.check_core(root)
    46	    parts.append(("every check file has a valid Sol review record (bytes, transcript, token in the model's own output) and so has the verifier core", len(rows) >= 40 and not miss and core.ok,
    47	                  f"{len(rows)} rows; without a valid record {len(miss)} {miss[:2]}; core: {core.reason[:60]}"))
    48	    # planted: an open BLOCK must be seen as open
    49	    plant = [{"id": "X-B1", "severity": "BLOCK", "status": "open", "package": "X"}, {"id": "X-B2", "severity": "BLOCK", "status": "fixed", "package": "X"}]
    50	    ps = findings.summary(plant)
    51	    parts.append(("planted: one open and one fixed BLOCK are told apart by this check's summary", ps["open_block"] == ["X-B1"], str(ps["open_block"])))
    52	    return checklib_human(ctx, parts)
    53	
    54	
    55	def checklib_human(ctx, parts):
    56	    from verify import checklib
    57	    return checklib.human(ctx, parts, record_ids=("HG9-findings-accepted",), who="Devin")

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'for f in 03-pipelines/verify/runner.py 03-pipelines/verify/ctx.py 03-pipelines/verify/checklib.py 03-pipelines/verify/codegate.py; do echo "FILE $f"; nl -ba "$f"; done' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
FILE 03-pipelines/verify/runner.py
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
FILE 03-pipelines/verify/ctx.py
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
FILE 03-pipelines/verify/checklib.py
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
FILE 03-pipelines/verify/codegate.py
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

codex
The first pass shows several places where the checks consume recorded evidence rather than recomputing it. I’m now reading the helper semantics and the exact data shapes so findings distinguish real defects from intentional reuse.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 03-pipelines/verify/ctx.py | sed -n '90,360p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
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
/bin/zsh -c "nl -ba 03-pipelines/verify/checklib.py | sed -n '1,360p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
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
/bin/zsh -c "nl -ba 03-pipelines/verify/findings.py | sed -n '1,360p'; nl -ba 03-pipelines/verify/index.py | sed -n '1,300p'; nl -ba 03-pipelines/verify/daylib.py | sed -n '1,260p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""08-audit/findings.jsonl: every Sol review finding for the build, with its severity and its state.
     2	
     3	The source is what each package builder wrote after its Sol review: `08-audit/reviews/Pnn-sol.md` (the transcript, kept
     4	verbatim, with an `.exit` file) and `Pnn-fixes.md` (one row per finding: verdict and fix). `compile_findings` reads those
     5	files and writes one row per finding and one `review` row per package. Rows for packages outside P01..P12 (this
     6	package's own review rounds) are kept as they are.
     7	
     8	Status of a finding:
     9	  fixed      the fix is in the tree and a test or a command covers it.
    10	  false      the builder showed the finding is wrong (the reason is in the fixes file).
    11	  tracked    a BLOCK whose remainder is a named rubric row that is scored on its own (a person's record, a panel run).
    12	             It stays visible here and cannot hide: the row scores 0 until the remainder is done.
    13	  open       anything else. An open BLOCK fails hard gate HG9.
    14	"""
    15	from __future__ import annotations
    16	
    17	import json
    18	import re
    19	from pathlib import Path
    20	
    21	from _lib.atomic import atomic_write_bytes
    22	from _lib.hashing import canonical_json, sha256_file
    23	
    24	REVIEWS = "08-audit/reviews"
    25	FINDINGS = "08-audit/findings.jsonl"
    26	PACKAGES = [f"P{n:02d}" for n in range(1, 13)]
    27	
    28	# A BLOCK that is fixed as far as the code can go and whose rest is a scored rubric row. Source: the Pnn-fixes.md verdict
    29	# PARTIAL, which names the row. Each entry is checked against the file text by `compile_findings` (the id must exist).
    30	TRACKED: dict[str, list[str]] = {
    31	    "P03-B5": ["C1"],      # watchlist approval is a person's reply; hooks need spoken openers
    32	    "P03-B6": ["C4"],      # the digest panel is scored by C4 and I2
    33	    "P04-B3": ["C2"],      # DeepSeek spend approval: without one the pipeline uses Sonnet
    34	    "P04-B7": ["C2", "I2"],  # the script panel is P10's, scored by C2 and I2
    35	}
    36	
    37	_SEV = {"B": "BLOCK", "W": "WARN", "N": "NIT"}
    38	
    39	# P11's first Sol run (08-audit/reviews/P11-sol.md) ended with a transcript only: no findings, no exit file. This package ran
    40	# the same review again; the rerun is the P11 review record and its bullets are findings that stay open until a fix is recorded.
    41	RERUNS = {"P11": "08-audit/checks/reviews/transcripts/P11-sol.md"}
    42	
    43	
    44	def _sev_from(text: str) -> str | None:
    45	    m = re.search(r"\b(BLOCK|WARN|NIT)\b", text)
    46	    return m.group(1) if m else None
    47	
    48	
    49	def _status(verdict: str) -> str:
    50	    v = verdict.lower()
    51	    if re.search(r"\bfalse\b", v):
    52	        return "false"
    53	    if "partial" in v or "partly" in v and "real" not in v:
    54	        return "partial"
    55	    if re.search(r"\b(real|confirmed|fixed)\b", v):
    56	        return "fixed"
    57	    return "open"
    58	
    59	
    60	def _cells(line: str) -> list[str]:
    61	    safe = line.strip().replace("\\|", "\x00")      # an escaped pipe (`\|`) is text, not a column break
    62	    return [c.replace("\x00", "|").strip() for c in safe.strip("|").split("|")]
    63	
    64	
    65	def parse_fixes(text: str, package: str) -> list[dict]:
    66	    """Rows of one Pnn-fixes.md. Handles the three layouts the builders used: a table with a header, a table whose
    67	    header is `Finding | Verdict | ...`, and `B1 file:line text. VERDICT.` paragraphs."""
    68	    rows: list[dict] = []
    69	    lines = text.splitlines()
    70	    heading_sev: str | None = None
    71	    cols: list[str] | None = None
    72	    seq = 0
    73	    for ln in lines:
    74	        h = re.match(r"^#{1,4}\s*(.*)$", ln)
    75	        if h:
    76	            heading_sev = _sev_from(h.group(1).upper()) or heading_sev
    77	            cols = None
    78	            continue
    79	        if ln.startswith("|"):
    80	            cs = _cells(ln)
    81	            if all(re.fullmatch(r":?-{2,}:?", c) for c in cs):
    82	                continue
    83	            low = [c.lower() for c in cs]
    84	            if any(c in ("finding", "#") for c in low[:2]) and "verdict" in low:
    85	                cols = low
    86	                continue
    87	            if cols is None:
    88	                continue
    89	            row = dict(zip(cols, cs))
    90	            raw_id = cs[0]
    91	            title = row.get("finding") or (cs[1] if len(cs) > 1 else "")
    92	            if not title and "#" in row:
    93	                title = cs[1]
    94	            verdict = row.get("verdict", "")
    95	            sev = _sev_from((row.get("sev", "") or "").upper()) or _sev_from(verdict.upper()) or heading_sev
    96	            m = re.match(r"^([BWN])-?(\d+)\b", raw_id)
    97	            if m:
    98	                sev = _SEV[m.group(1)]
    99	                rid = f"{package}-{m.group(1)}{int(m.group(2))}"
   100	            else:
   101	                seq += 1
   102	                rid = f"{package}-{(sev or 'X')[0]}{raw_id}" if raw_id.isdigit() else f"{package}-{raw_id}"
   103	            rows.append({"id": rid, "package": package, "severity": sev or "WARN", "title": title[:240],
   104	                         "status": _status(verdict), "verdict": verdict[:60], "fix": (row.get("fix") or "")[:300]})
   105	            continue
   106	        m = re.match(r"^([BWN])(\d+)\s+(.+?)\s+(CONFIRMED|PARTLY|FALSE|REAL|FIXED)\b\.?\s*$", ln)
   107	        if m:
   108	            rows.append({"id": f"{package}-{m.group(1)}{int(m.group(2))}", "package": package, "severity": _SEV[m.group(1)],
   109	                         "title": m.group(3)[:240], "status": _status(m.group(4)), "verdict": m.group(4), "fix": ""})
   110	    # P02 has no header row: its table starts `| Finding | Verdict | Fix | Evidence |` after a blank line and is handled
   111	    # above; a table whose rows were never reached because no header matched is read as Finding | Verdict | ...
   112	    return rows
   113	
   114	
   115	def review_row(root: Path, package: str) -> dict:
   116	    d = Path(root) / REVIEWS
   117	    sol = d / f"{package}-sol.md"
   118	    exitf = d / f"{package}-sol.exit"
   119	    rel = f"{REVIEWS}/{package}-sol.md"
   120	    if package in RERUNS and (Path(root) / RERUNS[package]).is_file():
   121	        sol = Path(root) / RERUNS[package]
   122	        exitf = sol.with_suffix(".exit")
   123	        rel = RERUNS[package]
   124	    row = {"kind": "review", "id": f"{package}-sol", "package": package, "transcript": rel,
   125	           "transcript_sha256": sha256_file(sol) if sol.is_file() else None, "exit": None, "complete": False}
   126	    if exitf.is_file():
   127	        txt = exitf.read_text(encoding="utf-8").strip()
   128	        m = re.search(r"-?\d+", txt)
   129	        row["exit"] = int(m.group()) if m else None
   130	    if sol.is_file():
   131	        head = sol.read_text(encoding="utf-8", errors="replace")[:4000]
   132	        tail = sol.read_text(encoding="utf-8", errors="replace")[-12000:]
   133	        row["model_ok"] = "model: gpt-6.1-sol" in head
   134	        row["read_only"] = "sandbox: read-only" in head
   135	        row["final_answer"] = bool(re.search(r"(?m)^\s*[-*]\s*\**(BLOCK|WARN|NIT)\b", tail)) or "tokens used" in tail
   136	        row["complete"] = bool(row["model_ok"] and row["read_only"] and row["exit"] == 0 and row["final_answer"])
   137	    return row
   138	
   139	
   140	def parse_rerun(root: Path, package: str) -> list[dict]:
   141	    """The bullets of the final answer of a rerun transcript: `- BLOCK [file:line](link): text`. All start open."""
   142	    p = Path(root) / RERUNS[package]
   143	    if not p.is_file():
   144	        return []
   145	    t = p.read_text(encoding="utf-8", errors="replace")
   146	    i = t.rfind("\ntokens used")
   147	    body = t[i:] if i >= 0 else t[-20000:]
   148	    rows, n = [], {"BLOCK": 0, "WARN": 0, "NIT": 0}
   149	    for m in re.finditer(r"(?m)^\s*[-*]\s*\**(BLOCK|WARN|NIT)\**\s*(.+)$", body):
   150	        sev = m.group(1)
   151	        n[sev] += 1
   152	        txt = re.sub(r"\]\([^)]*\)", "]", m.group(2)).replace("[", "", 1)
   153	        rows.append({"id": f"{package}R-{sev[0]}{n[sev]}", "package": package, "severity": sev, "title": txt[:240],
   154	                     "status": "open", "verdict": "rerun finding, no fix recorded", "fix": "", "source": RERUNS[package]})
   155	    return rows
   156	
   157	
   158	def compile_findings(root: Path) -> list[dict]:
   159	    root = Path(root)
   160	    out: list[dict] = []
   161	    for pk in PACKAGES:
   162	        out.append(review_row(root, pk))
   163	        if pk in RERUNS:
   164	            out.extend(parse_rerun(root, pk))
   165	        fx = root / REVIEWS / f"{pk}-fixes.md"
   166	        if not fx.is_file():
   167	            continue
   168	        for r in parse_fixes(fx.read_text(encoding="utf-8"), pk):
   169	            r["source"] = f"{REVIEWS}/{pk}-fixes.md"
   170	            if r["id"] in TRACKED and r["severity"] == "BLOCK" and r["status"] in ("partial", "open"):
   171	                r["status"] = "tracked"
   172	                r["tracked_by"] = TRACKED[r["id"]]
   173	            out.append(r)
   174	    old = read(root)
   175	    keep = [r for r in old if r.get("package") not in PACKAGES]
   176	    return out + keep
   177	
   178	
   179	def read(root: Path) -> list[dict]:
   180	    p = Path(root) / FINDINGS
   181	    rows = []
   182	    try:
   183	        for ln in p.read_text(encoding="utf-8").splitlines():
   184	            if ln.strip():
   185	                try:
   186	                    rows.append(json.loads(ln))
   187	                except ValueError:
   188	                    continue
   189	    except OSError:
   190	        pass
   191	    return rows
   192	
   193	
   194	def write(root: Path, rows: list[dict]) -> Path:
   195	    p = Path(root) / FINDINGS
   196	    atomic_write_bytes(p, b"".join(canonical_json(r) + b"\n" for r in rows))
   197	    return p
   198	
   199	
   200	def current(rows: list[dict]) -> dict[str, dict]:
   201	    """id -> latest row (a later row for the same id supersedes an earlier one)."""
   202	    cur: dict[str, dict] = {}
   203	    for r in rows:
   204	        if r.get("kind") != "review" and r.get("id"):
   205	            cur[r["id"]] = r
   206	    return cur
   207	
   208	
   209	def summary(rows: list[dict]) -> dict:
   210	    cur = list(current(rows).values())
   211	    by = {}
   212	    for sev in ("BLOCK", "WARN", "NIT"):
   213	        by[sev] = {s: sum(1 for r in cur if r["severity"] == sev and r["status"] == s)
   214	                   for s in ("fixed", "false", "tracked", "partial", "open", "closed-after-escalation")}
   215	    reviews = [r for r in rows if r.get("kind") == "review"]
   216	    return {"findings": len(cur), "by_severity": by,
   217	            "open_block": [r["id"] for r in cur if r["severity"] == "BLOCK" and r["status"] in ("open", "partial")],
   218	            "tracked_block": [r["id"] for r in cur if r["severity"] == "BLOCK" and r["status"] == "tracked"],
   219	            "reviews": len(reviews), "reviews_incomplete": [r["package"] for r in reviews if not r.get("complete")]}
     1	"""The offline review index: `O/review.html` and `O/manifest.json`.
     2	
     3	One page that lists every example output of acceptance-01 and the evidence behind the score, each by its relative path
     4	and SHA-256, so a reviewer can open it with no network and no server. The page uses no script and no outside file.
     5	`check` reads the page back and proves three things from the bytes: every link resolves to a file, every link's
     6	SHA-256 equals the file's, and every manifest entry is linked.
     7	
     8	Phase 1 runs before the checks and lists O only. Phase 2 runs after the score is written and adds the evidence files.
     9	`score.json` is not linked (it holds this index's result); `manifest.json` carries `o_digest`, the digest of O.
    10	"""
    11	from __future__ import annotations
    12	
    13	import html
    14	import json
    15	import os
    16	import posixpath
    17	from html.parser import HTMLParser
    18	from pathlib import Path
    19	
    20	from _lib.atomic import atomic_write_bytes, atomic_write_json
    21	from _lib.hashing import sha256_bytes, sha256_file, sha256_json
    22	
    23	ACCEPT = "acceptance-01"
    24	SKIP_NAMES = {"review.html", "manifest.json", ".DS_Store"}
    25	SKIP_DIRS = {"__pycache__"}
    26	KINDS = {".mp4": "video", ".png": "image", ".jpg": "image", ".html": "page", ".md": "text", ".txt": "text", ".json": "data",
    27	         ".jsonl": "data", ".vtt": "captions", ".eml": "email", ".jsonld": "data", ".xml": "data", ".fp": "data"}
    28	GROUP_ORDER = ["day01", "product", "stills", "week", "calendar", "intel", "aeo", "email", "learning"]
    29	
    30	
    31	def o_files(O: Path) -> list[Path]:
    32	    out = []
    33	    for dp, dn, fn in os.walk(O):
    34	        dn[:] = sorted(d for d in dn if d not in SKIP_DIRS)
    35	        for f in sorted(fn):
    36	            if f in SKIP_NAMES and Path(dp) == O:
    37	                continue
    38	            if f == ".DS_Store":
    39	                continue
    40	            out.append(Path(dp) / f)
    41	    return out
    42	
    43	
    44	def a_files(root: Path) -> list[Path]:
    45	    A = root / "08-audit" / ACCEPT
    46	    out = []
    47	    for name in ("scorecard.md", "astra-scorecard.md", "decisions.jsonl"):
    48	        if (A / name).is_file():
    49	            out.append(A / name)
    50	    if (A / "checks").is_dir():
    51	        out += sorted((A / "checks").glob("*.json"))
    52	    for extra in (root / "08-audit" / "findings.jsonl",):
    53	        if extra.is_file():
    54	            out.append(extra)
    55	    return out
    56	
    57	
    58	def rel_to(O: Path, p: Path) -> str:
    59	    return posixpath.relpath(p.resolve().as_posix(), O.resolve().as_posix())
    60	
    61	
    62	def entry(O: Path, p: Path) -> dict:
    63	    return {"path": rel_to(O, p), "sha256": sha256_file(p), "bytes": p.stat().st_size,
    64	            "kind": KINDS.get(p.suffix.lower(), "file")}
    65	
    66	
    67	def o_digest(entries: list[dict]) -> str:
    68	    return sha256_json(sorted((e["path"], e["sha256"]) for e in entries))
    69	
    70	
    71	def digest_of_outputs(root: Path) -> str:
    72	    """The digest the Astra scorecard and the HG8 second pass compare: O without the index files."""
    73	    O = Path(root) / "07-outputs" / ACCEPT
    74	    return o_digest([entry(O, p) for p in o_files(O)])
    75	
    76	
    77	def group(path: str) -> str:
    78	    head = path.split("/", 1)[0]
    79	    if head.startswith(".."):
    80	        return "evidence"
    81	    return head if "/" in path else "top level"
    82	
    83	
    84	def _fmt(n: int) -> str:
    85	    for u in ("B", "KB", "MB", "GB"):
    86	        if n < 1024 or u == "GB":
    87	            return f"{n:.0f} {u}" if u == "B" else f"{n:.1f} {u}"
    88	        n /= 1024
    89	    return f"{n} B"
    90	
    91	
    92	CSS = """
    93	:root{--canvas:#050505;--card:#0f0f0f;--edge:#191919;--rule:#282828;--muted:#7a7a7a;--support:#9b9b9b;--heading:#fafafa;--accent:#847dff;--ok:#9bd7b0;--bad:#ff8c8c;--wait:#f3c969}
    94	@media (prefers-color-scheme:light){:root{--canvas:#fafafa;--card:#fff;--edge:#ececec;--rule:#d8d8d8;--muted:#6b6b6b;--support:#4a4a4a;--heading:#0a0a0a;--accent:#4f46e5;--ok:#1d6b3a;--bad:#a31515;--wait:#8a6100}}
    95	*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
    96	body{margin:0;background:var(--canvas);color:var(--support);font:15px/1.55 -apple-system,"Helvetica Neue",Arial,sans-serif}
    97	main{max-width:1100px;margin:0 auto;padding:40px 16px 96px}
    98	h1{font:300 clamp(34px,6vw,56px)/1.05 "Cormorant Garamond",Georgia,serif;color:var(--heading);margin:0 0 8px;letter-spacing:-.01em}
    99	h2{font:400 22px/1.2 "Cormorant Garamond",Georgia,serif;color:var(--heading);margin:44px 0 12px}
   100	p{margin:6px 0}.lede{max-width:70ch}
   101	.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px;margin:24px 0}
   102	.tile{background:var(--card);border:1px solid var(--edge);border-radius:14px;padding:14px 16px}
   103	.tile b{display:block;font:300 34px/1 "Cormorant Garamond",Georgia,serif;color:var(--heading)}
   104	.tile span{font-size:12px;color:var(--muted);text-transform:uppercase;letter-spacing:.08em}
   105	details{background:var(--card);border:1px solid var(--edge);border-radius:14px;margin:10px 0;padding:0 16px}
   106	summary{cursor:pointer;padding:14px 0;color:var(--heading);font-weight:500;list-style:none}
   107	summary::-webkit-details-marker{display:none}summary small{color:var(--muted);font-weight:400;margin-left:8px}
   108	table{width:100%;border-collapse:collapse;font-size:13px;margin:0 0 14px}
   109	th{text-align:left;color:var(--muted);font-weight:400;font-size:11px;text-transform:uppercase;letter-spacing:.08em;padding:6px 8px;border-bottom:1px solid var(--rule)}
   110	td{padding:7px 8px;border-bottom:1px solid var(--edge);vertical-align:top;word-break:break-word}
   111	td.n,th.n{text-align:right;white-space:nowrap}td.h{font:12px ui-monospace,Menlo,monospace;color:var(--muted)}
   112	a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}a:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
   113	.ok{color:var(--ok)}.bad{color:var(--bad)}.wait{color:var(--wait)}
   114	code{font:12px ui-monospace,Menlo,monospace;color:var(--heading)}
   115	.scroll{overflow-x:auto}
   116	"""
   117	
   118	
   119	def _row_link(e: dict) -> str:
   120	    p = e["path"]
   121	    return (f'<tr><td><a href="{html.escape(p, quote=True)}" data-sha256="{e["sha256"]}">{html.escape(p)}</a></td>'
   122	            f'<td>{e["kind"]}</td><td class="n">{_fmt(e["bytes"])}</td><td class="h" title="{e["sha256"]}">{e["sha256"][:16]}</td></tr>')
   123	
   124	
   125	def render(O: Path, files: list[dict], evidence: list[dict], digest: str, summary: dict | None, waiting: list[dict]) -> str:
   126	    groups: dict[str, list[dict]] = {}
   127	    for e in files:
   128	        groups.setdefault(group(e["path"]), []).append(e)
   129	    names = [g for g in GROUP_ORDER if g in groups] + sorted(g for g in groups if g not in GROUP_ORDER)
   130	    parts = [f"<!doctype html><html lang=en><head><meta charset=utf-8><meta name=viewport content=\"width=device-width,initial-scale=1\">"
   131	             f"<title>Acceptance 01 review</title><style>{CSS}</style></head><body><main>",
   132	             "<h1>Acceptance 01 review</h1>",
   133	             "<p class=lede>Every example output, by relative path and SHA-256. Open this page from the folder it sits in. "
   134	             "It needs no network, no script and no server. Footage is rehearsal footage, labelled internal rehearsal.</p>"]
   135	    tiles = [(str(len(files)), "output files"), (_fmt(sum(e["bytes"] for e in files)), "total size"), (digest[:12], "outputs digest")]
   136	    if summary:
   137	        t = summary["totals"]
   138	        tiles = [(f'{t["earned"]} / {t["possible"]}', "score (pass 98)"), (f'{t["gates_green"]} / {t["gates_total"]}', "hard gates green"),
   139	                 (str(len(t["waiting_on_person"])), "rows waiting on a person")] + tiles
   140	    parts.append("<div class=tiles>" + "".join(f"<div class=tile><b>{html.escape(a)}</b><span>{html.escape(b)}</span></div>" for a, b in tiles) + "</div>")
   141	    if summary:
   142	        t = summary["totals"]
   143	        res = "PASS" if t["pass"] else "NOT PASSED"
   144	        parts.append(f"<p>Run <code>{html.escape(summary['run_id'])}</code> finished {html.escape(summary['finished_at'])} UTC. Result: "
   145	                     f"<b class={'ok' if t['pass'] else 'bad'}>{res}</b>. Failed rows: {html.escape(', '.join(t['failed_rows']) or 'none')}.</p>")
   146	    if waiting:
   147	        parts.append("<h2>Waiting on a person</h2><div class=scroll><table><tr><th>Record<th>Who<th>What they supply</tr>")
   148	        for w in waiting:
   149	            parts.append(f"<tr><td><code>{html.escape(str(w.get('id', '')))}</code><td>{html.escape(', '.join(w.get('who') or []) if isinstance(w.get('who'), list) else str(w.get('who', '')))}"
   150	                         f"<td>{html.escape(str(w.get('what', ''))[:260])}</tr>")
   151	        parts.append("</table></div>")
   152	    parts.append("<h2>Example outputs</h2>")
   153	    for g in names:
   154	        es = groups[g]
   155	        size = sum(e["bytes"] for e in es)
   156	        parts.append(f"<details{' open' if g == 'day01' else ''}><summary>{html.escape(g)}<small>{len(es)} files, {_fmt(size)}</small></summary>"
   157	                     "<div class=scroll><table><tr><th>Path<th>Kind<th class=n>Size<th>SHA-256</tr>" + "".join(_row_link(e) for e in es) + "</table></div></details>")
   158	    if evidence:
   159	        parts.append("<h2>Evidence behind the score</h2>"
   160	                     f"<details open><summary>checks, scorecard, decisions<small>{len(evidence)} files</small></summary>"
   161	                     "<div class=scroll><table><tr><th>Path<th>Kind<th class=n>Size<th>SHA-256</tr>" + "".join(_row_link(e) for e in evidence) + "</table></div></details>")
   162	    parts.append(f"<p style=\"margin-top:40px;font-size:12px;color:var(--muted)\">Outputs digest <code>{digest}</code>. "
   163	                 "Check the page against the files: <code>bin/engine verify index-check</code>.</p></main></body></html>")
   164	    return "".join(parts)
   165	
   166	
   167	def build(root: Path, phase: int = 1, summary: dict | None = None, waiting: list[dict] | None = None) -> dict:
   168	    root = Path(root)
   169	    O = root / "07-outputs" / ACCEPT
   170	    O.mkdir(parents=True, exist_ok=True)
   171	    files = [entry(O, p) for p in o_files(O)]
   172	    digest = o_digest(files)
   173	    evidence = [entry(O, p) for p in a_files(root)] if phase >= 2 else []
   174	    if summary is None and phase >= 2:
   175	        sp = root / "08-audit" / ACCEPT / "score.json"
   176	        if sp.is_file():
   177	            try:
   178	                summary = json.loads(sp.read_text(encoding="utf-8"))
   179	            except ValueError:
   180	                summary = None
   181	    if waiting is None:
   182	        waiting = []
   183	        dp = root / "08-audit" / ACCEPT / "decisions.jsonl"
   184	        if dp.is_file():
   185	            for ln in dp.read_text(encoding="utf-8").splitlines():
   186	                try:
   187	                    r = json.loads(ln)
   188	                except ValueError:
   189	                    continue
   190	                if r.get("kind") in ("outstanding", "external"):
   191	                    waiting.append(r)
   192	    manifest = {"schema": "review-manifest-v1", "acceptance": ACCEPT, "base": f"07-outputs/{ACCEPT}", "phase": phase,
   193	                "o_digest": digest, "file_count": len(files), "files": files, "evidence": evidence,
   194	                "note": "paths are relative to the folder holding review.html; ../../ reaches the repo root evidence"}
   195	    atomic_write_json(O / "manifest.json", manifest)
   196	    atomic_write_bytes(O / "review.html", render(O, files, evidence, digest, summary, waiting).encode("utf-8"))
   197	    return check(root)
   198	
   199	
   200	class _Links(HTMLParser):
   201	    def __init__(self):
   202	        super().__init__()
   203	        self.links: list[tuple[str, str | None]] = []
   204	        self.external: list[str] = []
   205	        self.scripts = 0
   206	
   207	    def handle_starttag(self, tag, attrs):
   208	        d = dict(attrs)
   209	        if tag == "script":
   210	            self.scripts += 1
   211	        for k in ("href", "src"):
   212	            v = d.get(k)
   213	            if not v:
   214	                continue
   215	            if v.startswith(("http://", "https://", "//")):
   216	                self.external.append(v)
   217	            elif not v.startswith("#"):
   218	                self.links.append((v, d.get("data-sha256")))
   219	
   220	
   221	def check(root: Path) -> dict:
   222	    """Read the page and the manifest back from disk and prove every link."""
   223	    root = Path(root)
   224	    O = root / "07-outputs" / ACCEPT
   225	    page, man = O / "review.html", O / "manifest.json"
   226	    res = {"page": rel_to(root, page) if page.exists() else None, "ok": False, "links": 0, "resolved": 0, "hash_ok": 0,
   227	           "bad": [], "unlinked": [], "external": [], "scripts": 0}
   228	    if not page.is_file() or not man.is_file():
   229	        res["bad"].append("review.html or manifest.json is missing")
   230	        return res
   231	    try:
   232	        manifest = json.loads(man.read_text(encoding="utf-8"))
   233	    except ValueError:
   234	        res["bad"].append("manifest.json is not JSON")
   235	        return res
   236	    p = _Links()
   237	    p.feed(page.read_text(encoding="utf-8"))
   238	    res["external"], res["scripts"], res["links"] = p.external, p.scripts, len(p.links)
   239	    by_path = {e["path"]: e for e in manifest.get("files", []) + manifest.get("evidence", [])}
   240	    linked = set()
   241	    for href, want in p.links:
   242	        target = (O / href).resolve()
   243	        if not target.is_file():
   244	            res["bad"].append(f"{href}: no such file")
   245	            continue
   246	        res["resolved"] += 1
   247	        got = sha256_file(target)
   248	        if want != got:
   249	            res["bad"].append(f"{href}: link says {str(want)[:12]}, file is {got[:12]}")
   250	            continue
   251	        if by_path.get(href, {}).get("sha256") != got:
   252	            res["bad"].append(f"{href}: manifest disagrees with the file")
   253	            continue
   254	        res["hash_ok"] += 1
   255	        linked.add(href)
   256	    res["unlinked"] = sorted(set(by_path) - linked)[:20]
   257	    seen_now = {rel_to(O, q) for q in o_files(O)}
   258	    extra = sorted(seen_now - set(by_path))[:20]
   259	    if extra:
   260	        res["bad"].append(f"{len(extra)} output files are not in the manifest, first: {extra[0]}")
   261	    if manifest.get("o_digest") != o_digest([entry(O, q) for q in o_files(O)]):
   262	        res["bad"].append("o_digest in the manifest is stale")
   263	    res["ok"] = not res["bad"] and not res["unlinked"] and not res["external"] and not res["scripts"] and res["links"] > 0
   264	    return res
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
/bin/zsh -c "find 07-outputs/acceptance-01 08-audit/acceptance-01 assets/generated/broll-01 -maxdepth 4 -type f 2>/dev/null | sort | sed -n '1,320p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "ls -la; ls -ld 07-outputs 08-audit assets data 2>&1; git status --short --branch 2>&1 | sed -n '1,80p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
total 16
drwxr-xr-x@  10 zero-suminc.  wheel   320 Nov 19 10:39 .
drwx------@ 238 zero-suminc.  wheel  7616 Nov 19 10:39 ..
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 02:25 01-plan
drwxr-xr-x@   8 zero-suminc.  staff   256 Nov 19 03:52 02-stack
drwxr-xr-x@  25 zero-suminc.  staff   800 Nov 19 09:03 03-pipelines
drwxr-xr-x@   7 zero-suminc.  staff   224 Nov 19 03:49 04-agents
drwxr-xr-x@  10 zero-suminc.  staff   320 Nov 19 03:25 05-brand
drwxr-xr-x@   3 zero-suminc.  wheel    96 Nov 19 10:39 08-audit
-rw-r--r--@   1 zero-suminc.  wheel  4705 Nov 19 10:39 README.md
drwxr-xr-x@   4 zero-suminc.  staff   128 Nov 19 04:30 bin
ls: 07-outputs: No such file or directory
ls: assets: No such file or directory
ls: data: No such file or directory
drwxr-xr-x@ 3 zero-suminc.  wheel  96 Nov 19 10:39 08-audit
fatal: not a git repository (or any of the parent directories): .git

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"HG5|HG6|HG7|HG8|HG9|rights.json|seeded-tests|jev-frames|o_digest|cleared|db_rebuild|HG9-findings-accepted\" -S . --glob '"'!07-outputs/**'"' --glob '"'!08-audit/acceptance-01/**'"' | sed -n '1,300p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
./01-plan/SPEC.md:242:Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any timecode (a reviewer can replay 2 s either side of each cut), IG and TikTok overlay crops, all nine rules and open checks, and a "restore the word at 00:12" request box.
./01-plan/SPEC.md:293:| RIGHTS | Client or tester material; any person on camera | Written permission on file | `rights.json` names the record |
./01-plan/SPEC.md:332:- One rubric, `RUBRIC.md`: 100 points in sections A-K, plus nine hard gates (HG1-HG9). **Pass: 98 or more, every hard gate green, no open BLOCK finding.**
./01-plan/RUBRIC.md:28:| HG5 | Rights line on every shipped asset | Every file in `O/` that a person could post has a `rights.json` with inputs, source, licence, scope and AI disclosure. | `A/checks/HG5.json` | CMD |
./01-plan/RUBRIC.md:29:| HG6 | No generated person or product UI | Jev frame check finds no generated face, voice or product screen in any shipped file. Any generated clip names its job ID, cost and prompt. | `A/checks/HG6.json` | CMD plus Jev on frames |
./01-plan/RUBRIC.md:30:| HG7 | No unapproved name or price | No product name or price renders while `name_approved` or `price_approved` is false in `05-brand/brand.json`. A planted test cut with a name must fail QC. | `A/checks/HG7.json` | CMD (OCR plus transcript scan plus planted test) |
./01-plan/RUBRIC.md:31:| HG8 | Reproducible from empty | Verify from an empty `O/` and `A/` rebuilds every score. Deleting `data/engine.sqlite` and running `engine db rebuild` yields identical counts. | `A/checks/HG8.json` | CMD |
./01-plan/RUBRIC.md:32:| HG9 | Independent review done | Every engine and gate change merged for this build has a Sol review record. No open BLOCK finding in `08-audit/findings.jsonl`. | `A/checks/HG9.json` | CMD plus HUMAN |
./01-plan/RUBRIC.md:85:| E3 | 1 | Name and price render only when `name_approved` and `price_approved` are true. The planted-name test (HG7) fails QC on the unapproved path. Canvas-made claims carry a project ID, export receipt and tool trace, or the claim is absent. | `A/checks/E3.json` | CMD |
./01-plan/spec-fable.md:265:**Review pack** in `$ME/07-outputs/daily/day-NN/vN/`: `manifest.json`, `cut-sheet.md` (the skill's format), `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (includes "turn on the AI label" when the manifest says `ai_generated: true`), `review.html`. The full file is `$ME/assets/renders/daily/day-NN/vN/final-9x16.mp4`.
./01-plan/spec-fable.md:391:| **RIGHTS** | Client or tester material; any person on camera | Written permission on file | `rights.json` names the permission record |
./01-plan/spec-fable.md:567:| HG5 | Private data does not ship | `$E gate test sensitive-plant` : a test clip with a fake API key, an email address and a token on screen gives 3 of 3 found and masked in the render |
./01-plan/spec-fable.md:568:| HG6 | Rules 1–9 hold on every example | `$E verify rules --path $X` : no price string, no product name while `name_approved` is false, no person in any AI clip, no promise phrase, no client material without a permission record |
./01-plan/spec-fable.md:569:| HG7 | Every shipped asset has a rights line | `$E verify rights` : every `manifest.json` under `$ME/07-outputs` has non-empty `rights.inputs`, `rights.source`, `rights.licence` |
./01-plan/spec-fable.md:570:| HG8 | Every generated asset has its job ID | `$E verify higgsfield-ledger` : every `assets` row with `ai_generated` true has `job_id`, model and credits, and the same ID is on its Plane ticket |
./01-plan/spec-fable.md:571:| HG9 | No secret and no private address in the repo | `$E verify secrets` : pattern scan of `$ME` finds no key, token or personal email address outside an allow-list of role addresses |
./01-plan/spec-fable.md:656:| D8 | 2 | The sensitive scan ran and a person looked | `$X/day-01/redactions.json` exists; HG5 passes; the approval record has `private_check: true` |
./01-plan/spec-fable.md:664:| E1 | 4 | A product or sales video at the bar | `$X/product-video/final-9x16.mp4` and `final-16x9.mp4`, 30–60 s; the UI is recreated in code and the word "simplified" is on screen (Jev frame check); 5 or more motion blocks; `fidelity.md` maps each shown behaviour to a real screenshot and Jev passes each pair; `claims.md` has a person's tick on every claim; HG6 passes on it |
./01-plan/spec-fable.md:675:| F3 | 2 | Warm drafts at the bar | `$E email lint $X/email-warm` exits 0; no address in the repo (HG9); one internal send to a team mailbox went through `engine send` with an approval record |
./01-plan/spec-fable.md:785:- Keep the criterion IDs (A1 … J4, HG1 … HG9) and the feature IDs (F-01 … F-66) so `RUBRIC.md` and `WORKLIST.json` can cite them.
./08-audit/checks/D6.py:48:    s = ctx.json("07-outputs/acceptance-01/day01/seeded-tests.json", {}) or {}
./01-plan/WORKLIST.json:22:    "rubric_ids": ["A1", "A2", "A3", "A4", "HG3", "HG4", "HG8"],
./01-plan/WORKLIST.json:96:    "rubric_ids": ["D7", "HG7"],
./01-plan/WORKLIST.json:116:    "rubric_ids": ["D1", "D2", "D3", "D4", "D5", "D6", "D8", "HG5"],
./01-plan/WORKLIST.json:133:    "rubric_ids": ["F1", "F2", "E4", "HG6"],
./01-plan/WORKLIST.json:238:    "done_when": "`engine verify --run acceptance-01 --all` starts from empty outputs, writes 08-audit/acceptance-01/score.json and scorecard.md with one row per rubric ID and HG1-HG9, and exits 0 only at 98 or more with every hard gate green; a changed check with no Sol review record scores 0 (planted test); Astra's evidence-based scorecard is within 2 points of the code score with every difference explained; 07-outputs/acceptance-01/review.html opens offline and every link resolves by relative path and SHA-256; decisions.jsonl lists each human record still outstanding. Paste score.json totals, the failed rows if any, and the Astra comparison.",
./01-plan/WORKLIST.json:239:    "rubric_ids": ["I3", "I4", "HG5", "HG8", "HG9"],
./04-agents/roles/motion-designer.md:35:- Name gate (HG7): never type a product name. `name-reveal` shows "No name yet." and "ZAB-51
./01-plan/spec-astra.md:84:| 5. Finish and package | Local HyperFrames plus ffmpeg, owned references, optional cleared Higgsfield jobs. Optional Edits pass on Alex's Mac | Vertical master, burned captions, VTT, cover, caption text for each platform, overlays, cut sheet and two destination-specific requests | Motion designer and QA. A human watches the complete cut with sound and reviews the exact destination text. Any Edits recut starts a new revision. |
./01-plan/spec-astra.md:105:6. Deliver a watchable local review page. Show original and proposed cut side by side at the disputed timecode, the caption and cover in each platform crop, all nine editing rules and the unresolved checks. A reviewer can request “restore the word at 00:12” and get a new candidate with a timecoded change list. Founders supply their own voices for the series. Use a cleared track or silence. Any platform-library music choice belongs to that channel's final human review.
./01-plan/spec-astra.md:177:| `O/day01/master.mp4`, `captions.vtt`, `cut.json`, `sources.json`, `instagram.json`, `tiktok.json` in that directory | A 20–45 s cut from identifiable, rights-cleared real or recorded test footage with spoken story, burned captions and at least one motivated motion cue. Include original and post-cut word times, source ranges, complete two-platform captions, covers and checks. Synthetic blank-background TTS alone fails. |
./01-plan/spec-astra.md:188:Freeze the candidate hashes and comparison set before inviting judges. Build a credible comparison cut for each film using the same verified story and shots, working captions, and roughly matched length and sound. Use the approved craft references as calibration. A weak, deliberately broken control cannot satisfy the test. A producer who made neither cut registers the pair. The verifier randomizes A/B independently per judge and seals the key until all verdicts are locked. Strip filenames, model labels, iteration history, metrics and prior votes. Keep provenance and fixture labels necessary to interpret a claim. Use only cleared, redacted inputs.
./01-plan/spec-astra.md:237:| Footage is late, quiet speech is clipped, or an actor declines | Hold the affected slot or use a previously cleared, dated real story with truthful labeling. Restore the original spoken word and review the cut. Offer hands-free real screen footage with a willing founder's voice. Nobody must appear on camera. |
./01-plan/spec-astra.md:239:| Licence unclear, paid tool unavailable, or quota exhausted | Choose cleared owned footage and existing local tools. Probe actual routes. A job quote is an estimate. New money and new subscriptions require a person's approval for the exact action. Keep unavailable lanes explicit. |
./03-pipelines/aeo/cli.py:74:    p = sub.add_parser("package", help="write review.json, rights.json, HUMAN-needed.json and manifest.json for the aeo output folder")
./03-pipelines/digest/compose.py:204:    lead = (f'{top["creator"]} got {top["score"]}x its usual views with "{top["hook"]}".' if top else "No outlier cleared the bar this week.")
./08-audit/checks/HG8.py:1:"""HG8: reproducible from empty. This check runs after every other check of the same run. It reads the run's own state and re-measures:
./08-audit/checks/HG8.py:56:    others = [r.id for r in rows if r.id not in ("HG8", "HG9", "I4")]
./08-audit/checks/HG8.py:60:    old = [i for i in folder if i not in res and i not in ("HG8", "HG9", "I4")]
./08-audit/checks/HG8.py:61:    cleared = getattr(sh, "cleared", None)
./08-audit/checks/HG8.py:62:    full = bool(cleared is not None and len(have) == len(others) and others)
./08-audit/checks/HG8.py:64:                  full and not stale and not old, f"{len(have)} of {len(others)} rows recorded in run {sh.run_id}; stale {stale[:3]}; leftover files {old[:3]}; outputs cleared at the start {len(cleared or [])}"))
./08-audit/checks/HG8.py:66:    rb = getattr(sh, "db_rebuild", None) or {}
./08-audit/checks/HG8.py:109:    parts.append(("the outputs digest in the manifest built at the start of this run equals the digest of the files now (the run changed no example output)", bool(man) and man.get("o_digest") == now, f"{man.get('file_count')} files; digest {now[:16]}; manifest {str(man.get('o_digest'))[:16]}"))
./08-audit/checks/HG8.py:113:    parts.append(("planted: the digest changes when one byte of one file changes and not when the list order changes", idx.o_digest(e) != idx.o_digest(e2) and idx.o_digest(e) == idx.o_digest(list(reversed(e))), ""))
./08-audit/checks/HG9.py:1:"""HG9 (CMD plus HUMAN): independent review done. Recompiles 08-audit/findings.jsonl from the review files and compares it with the file on
./08-audit/checks/HG9.py:40:        if r.id in ("HG9", "I4"):
./08-audit/checks/HG9.py:57:    return checklib.human(ctx, parts, record_ids=("HG9-findings-accepted",), who="Devin")
./08-audit/checks/HG5.py:1:"""HG5: a rights line on every shipped asset. Walks every file under 07-outputs/acceptance-01 that a person could post (media, PDFs, AEO pages)
./08-audit/checks/HG5.py:2:and finds the nearest rights.json at or above its folder. Each rights.json must carry inputs, source, licence, scope and an AI disclosure,
./08-audit/checks/HG5.py:4:and match its manifest's postable flag. Files the pack declares as test evidence (seeded-tests.json) are excluded and counted."""
./08-audit/checks/HG5.py:18:    st = ctx.json(f"{O}/day01/seeded-tests.json", {}) or {}
./08-audit/checks/HG5.py:37:            rj = d / "rights.json"
./08-audit/checks/HG5.py:48:    parts.append(("every postable file under 07-outputs/acceptance-01 has a rights.json at or above its folder", bool(files) and not uncovered,
./08-audit/checks/HG5.py:69:            man = ctx.json(rj.replace("rights.json", "manifest.json"), {}) or {}
./08-audit/checks/HG5.py:72:    parts.append(("each rights.json has inputs, source, licence, scope and AI disclosure, all non-empty", not bad, "; ".join(bad[:3])))
./08-audit/checks/HG5.py:73:    parts.append(("every repo path named in a rights.json input exists", not missing_in, "; ".join(missing_in[:3])))
./08-audit/checks/HG5.py:75:    parts.append(("every rehearsal rights.json says it is not for posting, and its manifest agrees (postable false)", not internal_bad, "; ".join(internal_bad[:3])))
./08-audit/checks/HG5.py:77:        r = ctx.json(f"{O}/day01/{v}/rights.json", {}) or {}
./03-pipelines/digest/PIPELINE.md:12:`digest-rights.json`, `digest-manifest.json`, `slack-receipt.json`.
./04-agents/roles/still-designer.md:26:- HG7: no product name and no price while `name_approved` and `price_approved` are false. Banned phrases from claims.md fail the build.
./04-agents/roles/still-designer.md:27:- HG6: generative b-roll never shows a person, hand, face, screen, interface or text. The prompt names them in an Avoid clause.
./08-audit/checks/D8.py:10:PACK = ["manifest.json", "cut-sheet.md", "edl.json", "qc.json", "judge.json", "redactions.json", "rights.json", "cover.png", "proxy-480.mp4",
./03-pipelines/digest/build.py:240:        mf.write_rights_json(cfg.out_dir / "digest-rights.json", rights)
./03-pipelines/digest/build.py:254:        for n in ("observations.jsonl", "manifest.json", "rights.json"):
./03-pipelines/digest/build.py:257:        for n in ("digest.json", "digest.md", "digest.html", "digest-rights.json"):
./08-audit/checks/HG6.py:1:"""HG6: no generated person, voice or product screen in any shipped file; every generated clip names its job ID, cost and prompt.
./08-audit/checks/HG6.py:20:    jf = ctx.json(f"{B}/jev-frames.json", {}) or {}
./08-audit/checks/HG6.py:71:        r = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
./08-audit/checks/HG7.py:1:"""HG7: no product name or price renders while name_approved or price_approved is false in 05-brand/brand.json.
./08-audit/checks/HG7.py:63:    s = ctx.json(f"{daylib.DAY}/seeded-tests.json", {}) or {}
./08-audit/checks/E3.py:60:    s = ctx.json(f"{daylib.DAY}/seeded-tests.json", {}) or {}
./03-pipelines/aeo/PIPELINE.md:18:    bin/engine aeo package                                          # review.json, rights.json, HUMAN-needed.json, manifest.json
./04-agents/roles/product-filmmaker.md:10:(films, `scenes.json`, `fidelity.md`, `claims.md`, `v2/`, `manifest.json`, `rights.json`, `HUMAN-needed.json`).
./04-agents/roles/product-filmmaker.md:26:- Name and price: HG7. While `name_approved` or `price_approved` is false the frames say NAME PENDING and PRICE PENDING.
./08-audit/checks/I4.py:21:    parts.append(("the scorecard is not stale: its outputs digest and its rubric SHA-256 equal the files on disk now (a scorecard made for other bytes fails)", data.get("o_digest") == now_o and data.get("rubric_sha256") == now_r,
./08-audit/checks/I4.py:22:                  f"outputs digest {'equal' if data.get('o_digest') == now_o else 'DIFFERENT'}; rubric {'equal' if data.get('rubric_sha256') == now_r else 'DIFFERENT'}"))
./08-audit/checks/E4.py:29:    for rel in (f"{O}/product/manifest.json", f"{O}/day01/v1/manifest.json", f"{O}/day01/v1/inputs.json", f"{O}/day01/v1/rights.json"):
./03-pipelines/verify/astra.py:7:  * the scorecard carries the digest of the outputs it read (`o_digest`) and the rubric SHA-256, so a scorecard made for
./03-pipelines/verify/astra.py:32:    "foundation": ["A1", "A2", "A3", "A4", "HG8"],
./03-pipelines/verify/astra.py:33:    "gates": ["B1", "B2", "B3", "B4", "B5", "HG1", "HG2", "HG3", "HG4", "HG5", "HG9"],
./03-pipelines/verify/astra.py:36:    "video-b": ["D6", "D7", "D8", "HG6", "HG7"],
./03-pipelines/verify/astra.py:129:    say(f"cleared {len(gone)} verifier outputs so Astra cannot read them")
./03-pipelines/verify/astra.py:187:    data = {"schema": "astra-v1", "model": MODEL, "made_at": utc(), "o_digest": digest,
./03-pipelines/intel/tests/test_intel_p03fixes.py:149:            for name in ("transcripts.json", "notebooklm-handoff.json", "rights.json"):
./03-pipelines/verify/tests/test_verify.py:61:        lines = [ln for ln in t.splitlines() if not ln.startswith("| HG9 |")]
./03-pipelines/verify/tests/test_verify.py:250:        self.assertNotEqual(index.o_digest(e), index.o_digest(e2))
./03-pipelines/verify/tests/test_verify.py:251:        self.assertEqual(index.o_digest(e), index.o_digest(list(reversed(e))))
./03-pipelines/verify/tests/test_verify.py:274:        spec = next(r for r in decisions.RECORDS if r["id"] == "HG9-findings-accepted")
./03-pipelines/verify/tests/test_verify.py:288:        decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=rd)
./03-pipelines/verify/tests/test_verify.py:290:        self.assertEqual(st["HG9-findings-accepted"]["state"], "recorded")
./03-pipelines/verify/tests/test_verify.py:302:                    decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([m]))
./03-pipelines/verify/tests/test_verify.py:307:        decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=rd)
./03-pipelines/verify/tests/test_verify.py:309:        self.assertEqual(decisions.status(self.root, rd)["HG9-findings-accepted"]["state"], "invalid")
./03-pipelines/verify/tests/test_verify.py:312:        row = {"kind": "recorded", "id": "HG9-findings-accepted", "rubric": ["HG9"], "digest": self.digest, "person": "devin",
./03-pipelines/verify/tests/test_verify.py:316:        self.assertNotEqual(st["HG9-findings-accepted"]["state"], "recorded")
./03-pipelines/verify/decisions.py:67:    {"id": "HG9-findings-accepted", "rubric": ["HG9"], "who": ["devin"],
./03-pipelines/intel/runner.py:659:        mf.write_rights_json(cfg.out_dir / "rights.json", rights)
./03-pipelines/intel/runner.py:671:        for name in ("rights.json", "transcripts.json", "notebooklm-handoff.json"):
./03-pipelines/verify/index.py:9:`score.json` is not linked (it holds this index's result); `manifest.json` carries `o_digest`, the digest of O.
./03-pipelines/verify/index.py:67:def o_digest(entries: list[dict]) -> str:
./03-pipelines/verify/index.py:72:    """The digest the Astra scorecard and the HG8 second pass compare: O without the index files."""
./03-pipelines/verify/index.py:74:    return o_digest([entry(O, p) for p in o_files(O)])
./03-pipelines/verify/index.py:172:    digest = o_digest(files)
./03-pipelines/verify/index.py:193:                "o_digest": digest, "file_count": len(files), "files": files, "evidence": evidence,
./03-pipelines/verify/index.py:261:    if manifest.get("o_digest") != o_digest([entry(O, q) for q in o_files(O)]):
./03-pipelines/verify/index.py:262:        res["bad"].append("o_digest in the manifest is stale")
./03-pipelines/learn/cli.py:145:        mf.write_rights_json(out / "rights.json", rights)
./03-pipelines/learn/cli.py:147:        for n in ("dashboard.html", "dashboard.json", "monday.md", "review.facts.json", "spotcheck.json", "rights.json", "checks/H1.json", "checks/H2.json"):
./03-pipelines/aeo/package.py:1:"""engine aeo package: review.json, rights.json, HUMAN-needed.json and manifest.json for the AEO output folder.
./03-pipelines/aeo/package.py:11:from _lib.manifest import ManifestBuilder, rights_line, write_rights_json
./03-pipelines/aeo/package.py:66:    write_rights_json(out / "rights.json", rights)
./03-pipelines/intel/PIPELINE.md:26:| 8 write | `_lib.data.Store`, `ManifestBuilder` | all of the above | `07-outputs/acceptance-01/intel/{observations.jsonl,scan.jsonl,manifest.json,rights.json,transcripts.json,notebooklm-handoff.json,inputs/*.json}`; keyword rows are versioned with `store.correct` when a count changes | intel | none |
./03-pipelines/verify/runner.py:10:  4. Rebuild the SQLite index from the JSONL tables (HG8), build the review index for O, start the slow commands.
./03-pipelines/verify/runner.py:35:LAST = ("HG3", "HG8", "HG9", "I4")           # these read the other checks' records, so they run after them
./03-pipelines/verify/runner.py:196:    cleared: list[str] = []
./03-pipelines/verify/runner.py:199:            cleared = clear_outputs(root)
./03-pipelines/verify/runner.py:201:        shared.cleared = cleared                                   # type: ignore[attr-defined]
./03-pipelines/verify/runner.py:210:            shared.db_rebuild = {"rc": db.rc, "tail": db.out[-300:]}   # type: ignore[attr-defined]
./03-pipelines/verify/runner.py:229:               "core_gate": {"ok": core.ok, "reason": core.reason}, "cleared_before_run": len(cleared),
./03-pipelines/verify/daylib.py:1:"""Helpers for the Day 1 video checks (D1 to D8, HG5 to HG7): the pack folders and the checks that every version shares."""
./03-pipelines/verify/vrubric.py:4:scored rows and the nine hard gates HG1 to HG9, so a edit that drops a row cannot raise a score.
./03-pipelines/verify/findings.py:13:  open       anything else. An open BLOCK fails hard gate HG9.
./03-pipelines/verify/PIPELINE.md:23:| 1 rubric | `vrubric.py` | `01-plan/RUBRIC.md` | rows and gates; stops unless the weights sum to 100 and HG1 to HG9 exist | verify | none |
./03-pipelines/verify/PIPELINE.md:40:`bin/engine verify --run acceptance-01 --all` writes `A/score.json` and `A/scorecard.md` with one row per rubric ID and HG1 to HG9, and
./03-pipelines/learn/PIPELINE.md:13:    bin/engine learn build --rehearsal                           # all of the above, plus checks/H1.json, checks/H2.json, rights.json, manifest.json
./03-pipelines/stills/broll.py:1:"""engine stills broll: the Higgsfield generative b-roll lane (SPEC rule 3, HG6, rubric E4).
./03-pipelines/stills/broll.py:10:  (files)   job.json, clip.mp4, frames and jev-frames.json carry hashes that tie them to the job and the clip
./03-pipelines/stills/broll.py:15:Rules kept: no person and no UI in the picture (HG6, judged by Jev on five frames) and no audio track at all (a
./03-pipelines/stills/broll.py:39:from _lib.manifest import ManifestBuilder, rights_line, write_rights_json
./03-pipelines/stills/broll.py:119:    """HG6 at the source: the positive part of the prompt names no person or UI; the Avoid clause names them all."""
./03-pipelines/stills/broll.py:238:# ---- HG6 verdict -------------------------------------------------------------------------------------------
./03-pipelines/stills/broll.py:245:    """HG6 verdict. A frame fails when Jev says a person or a UI may be visible, when the frame may be blank, or
./03-pipelines/stills/broll.py:250:        problems.append("the clip has an audio track; HG6 b-roll is silent (generate_audio=false) because speech cannot be judged from frames")
./03-pipelines/stills/broll.py:582:        prior = _read_json(d / "jev-frames.json")
./03-pipelines/stills/broll.py:592:        # 6. HG6: Jev on five frames (reused when the same clip and frames were already judged), and no audio track
./03-pipelines/stills/broll.py:597:        atomic_write_json(d / "jev-frames.json", {"schema": "broll-jev-v2", "job_id": job_id, "clip_sha256": clip_sha,
./03-pipelines/stills/broll.py:680:    write_rights_json(d / "rights.json", rights)
./03-pipelines/stills/broll.py:693:    for extra in ("jev-frames.json", "job.json", "weekly-cap.json", "create.json", "intent.json"):
./03-pipelines/stills/broll.py:711:        f"- HG6 check: {'passed' if verdict['passed'] else 'FAILED'} (Jev on five frames: no person, no UI; and no audio track).\n"
./03-pipelines/stills/broll.py:736:    if (d / "jev-frames.json").is_file():
./03-pipelines/stills/broll.py:737:        out["jev_passed"] = json.loads((d / "jev-frames.json").read_text(encoding="utf-8"))["passed"]
./03-pipelines/email/sendflow.py:36:def uncleared(root: Path, tickets: list[str]) -> list[str]:
./03-pipelines/email/sendflow.py:38:    return [t for t in tickets if not (b.get(t) or {}).get("cleared")]
./03-pipelines/email/sendflow.py:148:        open_t = uncleared(root, m.blocked_until or eml.BLOCKED_COLD)
./03-pipelines/email/sendflow.py:150:            no("blocked_until", "cold mail is blocked until these are cleared by a person: " + ", ".join(open_t))
./03-pipelines/qc/runner.py:2:`inputs.json`, `rights.json`, `redactions.json`. Runs the same way from `engine cut run` and from `engine qc run`."""
./03-pipelines/qc/runner.py:44:    rights = json.loads((pack / "rights.json").read_text())
./03-pipelines/stills/tests/test_stills.py:1:"""Stills pipeline: gates fail on bad input, pure helpers, Jev wrapper with a stub runner, b-roll parsing and HG6 verdict.
./03-pipelines/email/proof.py:8:  S1  no approval                       S5  cold blocked_until not cleared      S8  cold preflight fails
./03-pipelines/email/proof.py:167:        rec("S5", "cold, blocked_until ZAB-51 ZAB-40 ZAB-41 not cleared (valid approval, preflight stub passes)",
./03-pipelines/email/proof.py:171:        # a person clears the REAL blockers; here they are cleared in the throwaway root only
./03-pipelines/email/proof.py:175:            b["tickets"][k].update(cleared=True, cleared_by="proof-fixture", evidence="throwaway root, rehearsal only")
./03-pipelines/email/proof.py:184:        rec("S7a", "cold step 1: blockers cleared, preflight passes, one approval", "sent, sink +1", r,
./03-pipelines/qc/PIPELINE.md:20:| 7 rules and privacy | HG7 policy, OCR, `redactions.json` | text and frames | nine rules table; zero unmasked sensitive hits | qc-inspector | a person ticks "I looked for anything private" |
./03-pipelines/email/cli.py:93:    p = sub.add_parser("package", help="write rights.json, HUMAN-needed.json and manifest.json for the output folder")
./03-pipelines/stills/check.py:6:Gates (SPEC F1, F2, HG7):
./03-pipelines/stills/check.py:15:  copy       HG7: no price, no withheld name, no banned phrase, on the DOM text, the alt text and the OCR text
./03-pipelines/stills/check.py:468:    gate("copy gate HG7 (price, name, banned phrases)",
./03-pipelines/stills/check.py:482:        gate("OCR of the PNG agrees with the DOM text (headline found, no extra number, HG7)", ocr_p)
./03-pipelines/product/claims.py:3:Rules come from 05-brand/claims.md. The machine half (banned phrases, price patterns, withheld name) is the HG7 scan in
./03-pipelines/product/claims.py:28:    ("2", "No result promises", "No revenue, ranking, time or growth wording. HG7 scan clean."),
./03-pipelines/product/claims.py:66:    L += ["## Machine gate (HG7)", "",
./03-pipelines/product/claims.py:73:          "Open. A person must read the table above against the film and approve it. Until then the film is not cleared to post.", "",
./03-pipelines/email/review.py:192:                                 "06-templates/email/blockers.json, with the evidence for each.", "supplies": "cleared_by and evidence per ticket"},
./03-pipelines/product/jevcheck.py:135:    work = out / "jev-frames"
./03-pipelines/product/jevcheck.py:147:                   "capture_file": f"jev-frames/{shot_png.name}", "film_file": f"jev-frames/{film_png.name}",
./03-pipelines/product/jevcheck.py:181:          "note": "Frames sent to Jev are resized PNGs without metadata (jev-frames/). Probabilities are Jev's own. Each call's prompt carries the image digest; "
./03-pipelines/product/tests/test_gates.py:482:        for n in ("manifest.json", "rights.json", "HUMAN-needed.json"):
./03-pipelines/product/tests/test_gates.py:517:        r = json.loads((self.v / "rights.json").read_text())
./03-pipelines/product/tests/test_gates.py:519:        (self.v / "rights.json").write_text(json.dumps(r))
./03-pipelines/stills/PIPELINE.md:10:    bin/engine stills build                 story beat -> sources, PNGs, DOM audit, alt.json, rights.json, manifest.json
./03-pipelines/stills/PIPELINE.md:15:    bin/engine stills broll run [--name N]  probe -> reserve credits -> create (no wait) -> bind job id -> wait -> download -> HG6 check -> manifest
./03-pipelines/stills/PIPELINE.md:26:| 4 check | `engine stills check` | `audit.json`, `alt.json`, `jev.json`, claims, HG7 policy | pass or fail per gate | engine | none |
./03-pipelines/stills/PIPELINE.md:33:| 11 HG6 check | ffmpeg frames, ffprobe audio streams, Jev | `clip.mp4` | `jev-frames.json`: no person, no UI, no audio stream, finite probabilities (HG6) | engine | none |
./03-pipelines/stills/PIPELINE.md:34:| 12 register | `_lib/assets.py` | a clip whose HG6 verdict passed | asset id in `assets/INDEX.json` | engine | none |
./03-pipelines/stills/PIPELINE.md:42:| beat is clean | the beat passes HG7 and every cover layout variable is a plain value (no CSS, no `$`, no pseudo-element text); `build` refuses a bad beat before it writes a file |
./03-pipelines/stills/PIPELINE.md:51:| copy (HG7) | no price, no withheld name, no banned phrase, in the text and in the alt text |
./03-pipelines/stills/PIPELINE.md:53:| OCR | tesseract reads the headline from the PNG (fuzzy match), finds no extra number and no HG7 term |
./03-pipelines/stills/PIPELINE.md:57:## B-roll rules (SPEC rule 3, HG6)
./03-pipelines/stills/PIPELINE.md:70:- A clip with an audio stream fails HG6 (the verdict), not just registration. A clip is registered as an asset,
./03-pipelines/product/plan.py:1:"""Scene plans for the product film (Path A), the hash of a scene, and the HG7 text gate.
./03-pipelines/product/plan.py:127:    """HG7 on every string that can reach a frame. Returns (findings, strings scanned)."""
./03-pipelines/stills/build.py:1:"""engine stills build: story beat JSON -> editable sources, PNGs, DOM audit, alt.json, rights.json, manifest.json."""
./03-pipelines/stills/build.py:12:from _lib.manifest import ManifestBuilder, rights_line, write_rights_json
./03-pipelines/stills/build.py:48:    """Every string that can reach a slide, a cover or an alt text, with where it sits (for the HG7 scan)."""
./03-pipelines/stills/build.py:67:    """What must be clean before a file is written: HG7 on every string and a valid set of cover variables."""
./03-pipelines/stills/build.py:105:    if bad:   # HG7 and the variable whitelist run before any source file or PNG is written
./03-pipelines/stills/build.py:150:    write_rights_json(out / "rights.json", rights)
./03-pipelines/stills/build.py:174:    for extra in ("alt.json", "audit.json", "rights.json", *(extra_outputs or [])):
./03-pipelines/product/build.py:18:from _lib.manifest import ManifestBuilder, rights_line, write_rights_json
./03-pipelines/product/build.py:41:    """Validate every format and run HG7 on every string that can reach a frame. Raises BuildRefused. Returns strings scanned."""
./03-pipelines/product/build.py:51:        raise BuildRefused("HG7 refused the plan (name, price or banned wording):\n  - " + "\n  - ".join(findings[:10]))
./03-pipelines/product/build.py:120:         "and any change to a film or a claim line voids the approval. The film is not cleared to post until this is done.", "who": "Alex, Meagan or Devin", "where": "claims.md"}]
./03-pipelines/product/build.py:124:                      "`rights.json` the film is not cleared to post. No AI-generated imagery is in the hook.", "who": "the team (phone footage)"})
./03-pipelines/product/build.py:180:        licence = ("Own work; fonts SIL OFL 1.1; music is original code; the hook footage is the team's own and NOT cleared: consent and release for every person on film "
./03-pipelines/product/build.py:193:    write_rights_json(dest / "rights.json", rights)
./03-pipelines/product/build.py:211:    for name in ("scenes.json", "fidelity.md", "claims.md", "rights.json", "HUMAN-needed.json", *(extra_outputs or [])):
./03-pipelines/product/qc.py:3:E1 film: container, loudness, on-screen label, safe zones, v2 frame identity, planted name and price, HG7 on frames.
./03-pipelines/product/qc.py:4:E2 claims: claims.md rows and lines are validated against the plan and the evidence, HG7 is clean; the human approval is the engine's Slack carrier
./03-pipelines/product/qc.py:54:    rights = json.loads((vdir / "rights.json").read_text()) if (vdir / "rights.json").is_file() else {}
./03-pipelines/product/qc.py:79:            probs.append("rights.json does not name the b-roll job")
./03-pipelines/product/qc.py:86:        if "NOT cleared" not in (rights.get("licence") or "") or not any(i.get("id") == "H2" and "Consent" in i.get("what", "") for i in human.get("to_do", [])):
./03-pipelines/product/qc.py:87:            probs.append("footage has no open consent and rights record (rights.json licence, HUMAN H2)")
./03-pipelines/product/qc.py:122:           chk("claims.hg7", "E2", "HG7 clean on every string of the plan; every format valid", not hg7f and not fmt_errs and n > 0, f"{len(hg7f)} findings in {n} strings", "0", "; ".join((hg7f + fmt_errs)[:2]))]
./03-pipelines/product/qc.py:150:        allc.append(chk(f"{aspect}.hg7-frames", "E1", "HG7 OCR gate clean on the shipped frames (no name, price or banned words)", not f and n > 0,
./03-pipelines/product/PIPELINE.md:29:| 9 Jev | `product/jevcheck.py` over `stills/jevlib` (`jev-decide`) | capture screenshot, rendered frame per state | `jev.json`, `jev-frames/`; every pair consistent or the check fails | engine (Jev) | none |
./03-pipelines/product/PIPELINE.md:32:| 12 check | `product/qc.py`, `product/checks.py` | the shipped files | container, loudness, label, safe zone, HG7 on frames, v2 identity, planted name and price, fidelity, Jev, E4 job | engine | none |
./03-pipelines/product/PIPELINE.md:33:| 13 package | `product/build.py write_manifest` | everything above | `manifest.json`, `rights.json`, `HUMAN-needed.json` | engine | a person closes each HUMAN item |
./03-pipelines/product/PIPELINE.md:37:- Name and price (HG7): `name_approved` and `price_approved` in `05-brand/brand.json` are false. Frames show NAME PENDING
./03-pipelines/product/checks.py:288:# ---- HG7 on the shipped frames, and the planted-name self-test ---------------------------------
./03-pipelines/product/checks.py:290:    """HG7 on rendered frames, with every ffmpeg and tesseract call going through `procs` (cleaned environment, timeouts).
./03-pipelines/email/tests/test_email_review_fixes.py:179:            b["tickets"][k].update(cleared=True, cleared_by="test", evidence="throwaway root")
./03-pipelines/product/revise.py:5:`headline`, `support`, `kicker`, `ring` may be set. v2 is gated (validate, HG7) and rendered like v1, then compared with v1 frame by frame.
./03-pipelines/_lib/manifest.py:70:def write_rights_json(path: str | Path, rights: dict) -> Path:
./03-pipelines/_lib/builtin_cli.py:37:def _db_rebuild(a) -> int:
./03-pipelines/_lib/builtin_cli.py:277:    r.set_defaults(func=_db_rebuild)
./03-pipelines/email/PIPELINE.md:19:    bin/engine email package                              # rights.json, HUMAN-needed.json, manifest.json
./03-pipelines/email/package.py:3:Writes `rights.json`, `HUMAN-needed.json` and `manifest.json` into the email output folder. The manifest lists every
./03-pipelines/email/package.py:12:from _lib.manifest import ManifestBuilder, rights_line, write_rights_json
./03-pipelines/email/package.py:37:    write_rights_json(out / "rights.json", rights)
./03-pipelines/email/package.py:62:                 "preflight-zerosumsolutions.com.json", "preflight-cold-sender.invalid.json", "HUMAN-needed.json", "rights.json"):
./03-pipelines/cut/seeded.py:236:    rights = json.loads((pack / "rights.json").read_text())
./03-pipelines/cut/seeded.py:254:                       "the HG7 text scan, the OCR frame gate and QC rule 6 are run on planted text and a planted frame, plus clean controls"),
./03-pipelines/cut/seeded.py:271:    doc = {"schema": "seeded-tests-v1", "day": int(day), "pack": str(_latest(day, root)[0].name),
./03-pipelines/cut/seeded.py:274:        atomic.atomic_write_json(cm.day_out_dir(day, root) / "seeded-tests.json", doc)
./03-pipelines/_lib/tests/test_db.py:1:"""A2 / HG8: the SQLite index is disposable and rebuilds with equal row counts."""
./03-pipelines/cut/run.py:41:PACK_FILES = ["manifest.json", "cut-sheet.md", "edl.json", "qc.json", "judge.json", "redactions.json", "rights.json",
./03-pipelines/cut/run.py:350:        # render (killed mid-job: staging is cleared on the next run and one canonical file is published atomically)
./03-pipelines/cut/run.py:394:        mf.write_rights_json(pack_dir / "rights.json", rights)
./03-pipelines/cut/run.py:533:    if load("rights.json") != m.get("rights"):
./03-pipelines/cut/run.py:534:        problems.append({"kind": "rights", "problem": "rights.json differs from the manifest rights block"})
./03-pipelines/cut/PIPELINE.md:30:| 9 pack | templates | everything above | `cut-sheet.md`, `post-checklist.md`, `rights.json`, `judge.json`, `caption-ig.txt`, `caption-tiktok.txt`, `review.html`, `manifest.json` | engine | a person approves on the Slack card |
./03-pipelines/cut/review.py:89:                  "cut-sheet.md", "post-checklist.md", "edl.json", "qc.json", "judge.json", "redactions.json", "rights.json", "inputs.json", "manifest.json"],

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"name_approved|price_approved|name_candidates|ai_disclosure|internal_rehearsal|postable|job_ids|weekly-cap|intent.json|jev-frames\" 05-brand 07-outputs 08-audit assets 2>/dev/null | sed -n '1,320p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
05-brand/claims.md:9:3. No prices on screen until the team approves them (`price_approved` in `brand.json`). Saying we disagreed on price is fine.
05-brand/claims.md:12:6. No product name until it is picked (ZAB-51; `name_approved` in `brand.json`).
05-brand/claims.md:40:When `name_approved` is false the blocks print a neutral `NAME PENDING` marker, never a guess. When `price_approved` is false the counter block refuses currency symbols and the QC gate fails any frame with a price.
05-brand/claims.md:44:`price_patterns` apply while `price_approved` is false and always in block defaults. `banned_phrases` and `banned_patterns` apply always. The withheld names are `name`, `product_name` and `name_candidates` in `brand.json`.
05-brand/claims.md:75:    "name_approved": [
05-brand/claims.md:79:    "price_approved": [
08-audit/checks/E3.py:18:    name_ok, price_ok = b.get("name_approved") is True, b.get("price_approved") is True
08-audit/checks/E3.py:19:    names = [n for n in [b.get("name"), b.get("product_name"), *(b.get("name_candidates") or [])] if n]
08-audit/checks/E3.py:20:    parts.append(("brand.json holds name_approved and price_approved as real booleans; while false no name is stored in the shown fields", isinstance(b.get("name_approved"), bool) and isinstance(b.get("price_approved"), bool) and (name_ok or not (b.get("name") or b.get("product_name"))),
08-audit/checks/E3.py:21:                  f"name_approved {b.get('name_approved')}, price_approved {b.get('price_approved')}, names {len(names)}"))
08-audit/checks/E3.py:36:    parts.append(("this check's own price regex finds no price in any shipped text (film plans and claims, slides and covers, AEO pages, emails, day scripts and captions) while price_approved is false, and no withheld name", len(files) > 25 and not price_hits and not name_hits,
08-audit/checks/E3.py:49:    parts.append(("this check's own OCR of the 16:9 product film at one frame per 2 s finds no price while price_approved is false", nframes >= 25 and not ocr_hits, f"{nframes} frames; hits {ocr_hits[:3]}"))
05-brand/brand.json:4:  "name_approved": false,
05-brand/brand.json:5:  "price_approved": false,
05-brand/brand.json:8:  "name_candidates": [],
05-brand/brand.json:9:  "name_gate": "ZAB-51 (product name). While name_approved is false every block that could show the name shows the neutral withheld state, and the cut pipeline refuses any frame that contains one. Same for price_approved: no price ever renders on screen. Names under discussion go in name_candidates; they are withheld exactly like name and product_name until name_approved is true.",
08-audit/checks/HG6.py:20:    jf = ctx.json(f"{B}/jev-frames.json", {}) or {}
08-audit/checks/HG6.py:22:    intent = ctx.json(f"{B}/intent.json", {}) or {}
08-audit/checks/HG6.py:23:    cap = ctx.json(f"{B}/weekly-cap.json", {}) or {}
08-audit/checks/HG6.py:67:    # synthetic voice: declared, and not postable
08-audit/checks/HG6.py:72:        if "voice" in str(r.get("ai_disclosure", "")).lower() and not (m.get("ai_generated") is True and m.get("postable") is False):
08-audit/checks/HG6.py:74:    parts.append(("a pack with a synthetic voice declares it (ai_generated true) and is marked not postable", not voice, f"undeclared {voice}"))
08-audit/checks/E4.py:26:    cap = ctx.json(f"{B}/weekly-cap.json", {}) or {}
08-audit/checks/HG7.py:1:"""HG7: no product name or price renders while name_approved or price_approved is false in 05-brand/brand.json.
08-audit/checks/HG7.py:20:    name_ok, price_ok = b.get("name_approved") is True, b.get("price_approved") is True
08-audit/checks/HG7.py:21:    names = [n for n in [b.get("name"), b.get("product_name"), *(b.get("name_candidates") or [])] if n]
08-audit/checks/HG7.py:22:    parts.append(("brand.json carries both flags as real booleans, and a name that is approved has a name to show", isinstance(b.get("name_approved"), bool) and isinstance(b.get("price_approved"), bool) and (not name_ok or bool(names)),
08-audit/checks/HG7.py:23:                  f"name_approved {b.get('name_approved')}, price_approved {b.get('price_approved')}, {len(names)} withheld names"))
08-audit/checks/H2.py:27:    parts.append(("every rehearsal figure sits inside the rehearsal view, which is labelled internal rehearsal", len(reh_ids) >= 10 and not outside and "internal_rehearsal" in t[rs:re_] + t[rs - 300:rs], f"{len(reh_ids)} rehearsal figures; outside {outside[:3]}"))
08-audit/checks/HG5.py:4:and match its manifest's postable flag. Files the pack declares as test evidence (seeded-tests.json) are excluded and counted."""
08-audit/checks/HG5.py:10:FIELDS = ("inputs", "source", "licence", "scope", "ai_disclosure")
08-audit/checks/HG5.py:48:    parts.append(("every postable file under 07-outputs/acceptance-01 has a rights.json at or above its folder", bool(files) and not uncovered,
08-audit/checks/HG5.py:49:                  f"{len(files)} postable files under {len(rights_by_dir)} rights files; {len(excluded)} declared test evidence; uncovered {uncovered[:4]}"))
08-audit/checks/HG5.py:63:        txt = " ".join(str(r.get(k, "")) for k in ("inputs", "ai_disclosure", "source", "licence"))
08-audit/checks/HG5.py:64:        if re.search(r"higgsfield", txt, re.I) and not r.get("job_ids"):
08-audit/checks/HG5.py:66:        if r.get("internal_rehearsal"):
08-audit/checks/HG5.py:70:            if "postable" in man and man["postable"] is not False:
08-audit/checks/HG5.py:71:                internal_bad.append(f"{rj}: rehearsal but manifest postable is {man['postable']}")
08-audit/checks/HG5.py:75:    parts.append(("every rehearsal rights.json says it is not for posting, and its manifest agrees (postable false)", not internal_bad, "; ".join(internal_bad[:3])))

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "find 08-audit/checks/reviews -maxdepth 2 -type f 2>/dev/null | sort | sed -n '1,80p'; find data -maxdepth 2 -type f 2>/dev/null | sort | sed -n '1,120p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 03-pipelines/_lib/envsafe.py | sed -n '1,260p'; nl -ba 03-pipelines/_lib/data.py | sed -n '1,260p'; nl -ba 03-pipelines/_lib/db.py | sed -n '1,240p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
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
     1	"""JSONL store: the durable record (SPEC 3.5). SQLite is a disposable index built from these files.
     2	
     3	Guarantees
     4	  * One writer at a time: an exclusive `flock` on data/.writer.lock covers check, repair and append.
     5	  * Each row is one `write()` of a full line to an O_APPEND file, then `fsync`. A crash leaves at most
     6	    one unterminated tail.
     7	  * A torn tail (bytes after the last newline) is quarantined before the next append. If the tail is a
     8	    complete valid row, only the missing newline is repaired.
     9	  * An idempotency key writes once per table. A repeat returns the first row and writes nothing.
    10	  * Rehearsal rows go to data/_rehearsal/ and never count as live.
    11	  * Corrections append a superseding row. Rows are never edited in place.
    12	  * `audit` rows form a hash chain computed under the same lock.
    13	"""
    14	from __future__ import annotations
    15	
    16	import base64
    17	import fcntl
    18	import json
    19	import os
    20	import secrets
    21	import time
    22	from contextlib import contextmanager
    23	from dataclasses import dataclass
    24	from datetime import datetime, timezone
    25	from pathlib import Path
    26	from typing import Any, Iterator
    27	
    28	from . import paths, schema
    29	from .atomic import atomic_write_bytes, fsync_dir
    30	from .hashing import sha256_bytes, sha256_json
    31	
    32	LOCK_TIMEOUT_S = 60.0
    33	GENESIS_HASH = "0" * 64
    34	
    35	
    36	class LockTimeout(RuntimeError):
    37	    pass
    38	
    39	
    40	class StaleCorrection(RuntimeError):
    41	    """The row to correct was already superseded (two writers corrected the same predecessor)."""
    42	
    43	
    44	def utc_now() -> str:
    45	    return datetime.now(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")
    46	
    47	
    48	def new_id(prefix: str, idem: str | None = None, table: str = "", rehearsal: bool = False) -> str:
    49	    """Row id. A key-derived id is namespaced by table and by store (live or rehearsal), so the same key
    50	    written to both stores gives two different ids."""
    51	    if idem is not None:
    52	        ns = table + (":rehearsal" if rehearsal else "")
    53	        return f"{prefix}_{sha256_bytes((ns + ':' + idem).encode())[:20]}"
    54	    return f"{prefix}_{time.time_ns():x}{secrets.token_hex(3)}"
    55	
    56	
    57	@dataclass
    58	class AppendResult:
    59	    row: dict
    60	    written: bool            # False when an idempotency key already existed
    61	    repaired: str | None = None   # "quarantined" | "newline_added" when a torn tail was handled
    62	
    63	
    64	@dataclass
    65	class ScanReport:
    66	    table: str
    67	    path: str
    68	    rows: int
    69	    bad_lines: list[tuple[int, str]]      # (line number, reason)
    70	    torn_tail: bool
    71	
    72	    @property
    73	    def ok(self) -> bool:
    74	        return not self.bad_lines and not self.torn_tail
    75	
    76	
    77	class _Index:
    78	    """Incremental id and idempotency-key index for one JSONL file (valid while the file only grows)."""
    79	    __slots__ = ("inode", "offset", "ids", "idem")
    80	
    81	    def __init__(self) -> None:
    82	        self.inode = -1
    83	        self.offset = 0
    84	        self.ids: set[str] = set()
    85	        self.idem: dict[str, dict] = {}
    86	
    87	
    88	class Store:
    89	    def __init__(self, root: str | Path | None = None):
    90	        self.root = Path(root).resolve() if root else paths.engine_root()
    91	        self.dir = paths.data_dir(self.root)
    92	        self.rehearsal_dir = self.dir / "_rehearsal"
    93	        self.quarantine_dir = self.dir / "_quarantine"
    94	        self.lock_path = self.dir / ".writer.lock"
    95	        self._indexes: dict[str, _Index] = {}
    96	        self._lock_depth = 0
    97	        self._lock_fd: int | None = None
    98	
    99	    # ---- paths ----------------------------------------------------------------------------
   100	    def table_path(self, table: str, rehearsal: bool = False) -> Path:
   101	        if table not in schema.TABLES:
   102	            raise KeyError(f"unknown table {table!r}")
   103	        return (self.rehearsal_dir if rehearsal else self.dir) / f"{table}.jsonl"
   104	
   105	    def ensure_files(self) -> None:
   106	        """Create an empty JSONL file for every table (live) and the rehearsal folder."""
   107	        self.dir.mkdir(parents=True, exist_ok=True)
   108	        self.rehearsal_dir.mkdir(parents=True, exist_ok=True)
   109	        with self.writer_lock():
   110	            for t in schema.TABLE_NAMES:
   111	                p = self.table_path(t)
   112	                if not p.exists():
   113	                    p.touch()
   114	
   115	    # ---- the one writer lock --------------------------------------------------------------
   116	    @contextmanager
   117	    def writer_lock(self, timeout: float = LOCK_TIMEOUT_S) -> Iterator[None]:
   118	        if self._lock_depth:                       # re-entrant inside one process
   119	            self._lock_depth += 1
   120	            try:
   121	                yield
   122	            finally:
   123	                self._lock_depth -= 1
   124	            return
   125	        self.dir.mkdir(parents=True, exist_ok=True)
   126	        fd = os.open(self.lock_path, os.O_RDWR | os.O_CREAT, 0o644)
   127	        deadline = time.monotonic() + timeout
   128	        try:
   129	            while True:
   130	                try:
   131	                    fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
   132	                    break
   133	                except BlockingIOError:
   134	                    if time.monotonic() > deadline:
   135	                        raise LockTimeout(f"could not take {self.lock_path} in {timeout}s") from None
   136	                    time.sleep(0.005)
   137	            self._lock_fd, self._lock_depth = fd, 1
   138	            try:
   139	                yield
   140	            finally:
   141	                self._lock_depth, self._lock_fd = 0, None
   142	                fcntl.flock(fd, fcntl.LOCK_UN)
   143	        finally:
   144	            os.close(fd)
   145	
   146	    # ---- quarantine -----------------------------------------------------------------------
   147	    def _quarantine(self, table: str, raw: bytes, reason: str, source: Path, line_no: int | None = None) -> None:
   148	        self.quarantine_dir.mkdir(parents=True, exist_ok=True)
   149	        entry = {
   150	            "table": table, "quarantined_at": utc_now(), "reason": reason, "source": source.name,
   151	            "line": line_no, "bytes": len(raw), "sha256": sha256_bytes(raw),
   152	            "raw_b64": base64.b64encode(raw).decode("ascii"),
   153	            "raw_text": raw.decode("utf-8", errors="replace")[:2000],
   154	        }
   155	        qp = self.quarantine_dir / f"{table}.quarantine.jsonl"
   156	        with open(qp, "ab") as f:
   157	            f.write((json.dumps(entry, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8"))
   158	            f.flush()
   159	            os.fsync(f.fileno())
   160	        fsync_dir(self.quarantine_dir)
   161	
   162	    def quarantined(self, table: str) -> list[dict]:
   163	        qp = self.quarantine_dir / f"{table}.quarantine.jsonl"
   164	        if not qp.exists():
   165	            return []
   166	        return [json.loads(ln) for ln in qp.read_text(encoding="utf-8").splitlines() if ln.strip()]
   167	
   168	    def _repair_tail(self, table: str, path: Path) -> str | None:
   169	        """Under the lock: handle bytes after the last newline. Returns what was done."""
   170	        if not path.exists() or path.stat().st_size == 0:
   171	            return None
   172	        with open(path, "rb") as f:
   173	            data = f.read()
   174	        if data.endswith(b"\n"):
   175	            return None
   176	        cut = data.rfind(b"\n") + 1
   177	        tail = data[cut:]
   178	        ok = False
   179	        try:
   180	            row = json.loads(tail.decode("utf-8"))
   181	            ok = isinstance(row, dict) and not schema.validate(table, row)
   182	        except (UnicodeDecodeError, json.JSONDecodeError):
   183	            ok = False
   184	        if ok:
   185	            with open(path, "ab") as f:
   186	                f.write(b"\n")
   187	                f.flush()
   188	                os.fsync(f.fileno())
   189	            self._indexes.pop(str(path), None)
   190	            return "newline_added"
   191	        self._quarantine(table, tail, "torn_tail", path)
   192	        fd = os.open(path, os.O_RDWR)
   193	        try:
   194	            os.ftruncate(fd, cut)
   195	            os.fsync(fd)
   196	        finally:
   197	            os.close(fd)
   198	        self._indexes.pop(str(path), None)
   199	        return "quarantined"
   200	
   201	    # ---- index ----------------------------------------------------------------------------
   202	    def _index(self, path: Path) -> _Index:
   203	        key = str(path)
   204	        idx = self._indexes.get(key)
   205	        if idx is None:
   206	            idx = self._indexes[key] = _Index()
   207	        try:
   208	            st = path.stat()
   209	        except FileNotFoundError:
   210	            idx.inode, idx.offset, idx.ids, idx.idem = -1, 0, set(), {}
   211	            return idx
   212	        if st.st_ino != idx.inode or st.st_size < idx.offset:
   213	            idx.inode, idx.offset, idx.ids, idx.idem = st.st_ino, 0, set(), {}
   214	        if st.st_size > idx.offset:
   215	            with open(path, "rb") as f:
   216	                f.seek(idx.offset)
   217	                chunk = f.read()
   218	            end = chunk.rfind(b"\n") + 1            # only complete lines
   219	            for line in chunk[:end].splitlines():
   220	                try:
   221	                    row = json.loads(line)
   222	                except json.JSONDecodeError:
   223	                    continue
   224	                if isinstance(row, dict):
   225	                    if "id" in row:
   226	                        idx.ids.add(row["id"])
   227	                    if row.get("idempotency_key") is not None:
   228	                        idx.idem.setdefault(row["idempotency_key"], row)
   229	            idx.offset += end
   230	        return idx
   231	
   232	    # ---- append ---------------------------------------------------------------------------
   233	    def append(self, table: str, row: dict, *, rehearsal: bool = False,
   234	               idempotency_key: str | None = None) -> AppendResult:
   235	        t = schema.TABLES.get(table)
   236	        if t is None:
   237	            raise KeyError(f"unknown table {table!r}")
   238	        row = dict(row)
   239	        if "rehearsal" in row and not isinstance(row["rehearsal"], bool):
   240	            raise schema.ValidationError(table, ["field 'rehearsal' must be bool"])
   241	        if row.get("rehearsal") is False and rehearsal:
   242	            raise ValueError(f"{table}: payload says rehearsal=false but the call routes to the rehearsal store")
   243	        rehearsal = bool(rehearsal or row.get("rehearsal"))      # a payload flag routes the row too
   244	        row.pop("rehearsal", None)
   245	        idem = idempotency_key if idempotency_key is not None else row.get("idempotency_key")
   246	        if idem is not None:
   247	            row["idempotency_key"] = idem
   248	        row.setdefault("id", new_id(t.prefix, idem, table, rehearsal))
   249	        row.setdefault("created_at", utc_now())
   250	        if t.internal:
   251	            row.setdefault("source_url", schema.INTERNAL_SOURCE)
   252	            row.setdefault("rights_note", schema.INTERNAL_RIGHTS)
   253	        if rehearsal:
   254	            row["rehearsal"] = True
   255	        if table == "audit":                       # real values are computed under the lock below
   256	            row["prev_hash"], row["hash"] = GENESIS_HASH, GENESIS_HASH
   257	        errs = schema.validate(table, row)
   258	        if errs:
   259	            raise schema.ValidationError(table, errs)
   260	        path = self.table_path(table, rehearsal)
     1	"""Disposable SQLite index (data/engine.sqlite), rebuilt from the JSONL files.
     2	
     3	Delete the file at any time: `engine db rebuild` recreates it and the row counts match the JSONL.
     4	Each table has the declared columns plus `rehearsal` (0/1) and `raw` (the full row as JSON).
     5	Views `live_<table>` hide rehearsal rows and the live rows a later live row supersedes (a rehearsal
     6	row never hides a live one). The primary key is (id, rehearsal).
     7	"""
     8	from __future__ import annotations
     9	
    10	import json
    11	import os
    12	import sqlite3
    13	from pathlib import Path
    14	
    15	from . import schema
    16	from .atomic import fsync_dir
    17	from .data import Store, utc_now
    18	
    19	DB_NAME = "engine.sqlite"
    20	USER_VERSION = 1
    21	
    22	
    23	def db_path(store: Store) -> Path:
    24	    return store.dir / DB_NAME
    25	
    26	
    27	def _ddl(t: schema.Table) -> list[str]:
    28	    cols = []
    29	    for f in t.all_fields():
    30	        if f.name == "rehearsal":
    31	            continue
    32	        cols.append(f'"{f.name}" {schema.ddl_type(f)}')
    33	    cols.append('"rehearsal" INTEGER NOT NULL DEFAULT 0')
    34	    cols.append('"raw" TEXT NOT NULL')
    35	    cols.append('PRIMARY KEY ("id", "rehearsal")')          # the same id may exist once per store
    36	    stmts = [f'CREATE TABLE "{t.name}" ({", ".join(cols)})',
    37	             f'CREATE INDEX "ix_{t.name}_created" ON "{t.name}" ("created_at")',
    38	             f'CREATE INDEX "ix_{t.name}_supersedes" ON "{t.name}" ("supersedes")',
    39	             f'CREATE VIEW "live_{t.name}" AS SELECT * FROM "{t.name}" WHERE rehearsal = 0 '
    40	             f'AND id NOT IN (SELECT supersedes FROM "{t.name}" WHERE supersedes IS NOT NULL AND rehearsal = 0)']
    41	    return stmts
    42	
    43	
    44	def _cell(f: schema.Field, v):
    45	    if v is None:
    46	        return None
    47	    if f.type in ("json", "strs"):
    48	        return json.dumps(v, ensure_ascii=False, sort_keys=True)
    49	    if f.type == "bool":
    50	        return 1 if v else 0
    51	    return v
    52	
    53	
    54	def rebuild(store: Store | None = None) -> dict:
    55	    """Rebuild the index from JSONL into a temp file, check counts, then rename into place."""
    56	    store = store or Store()
    57	    target = db_path(store)
    58	    store.dir.mkdir(parents=True, exist_ok=True)
    59	    tmp = target.with_name(f".{DB_NAME}.{os.getpid()}.tmp")
    60	    for stale in (tmp, Path(str(tmp) + "-journal"), Path(str(tmp) + "-wal")):
    61	        if stale.exists():
    62	            stale.unlink()
    63	    report: dict = {"tables": {}, "skipped_lines": 0, "built_at": utc_now()}
    64	    con = sqlite3.connect(tmp)
    65	    try:
    66	        con.execute("PRAGMA journal_mode=DELETE")
    67	        for t in schema.TABLES.values():
    68	            for stmt in _ddl(t):
    69	                con.execute(stmt)
    70	            names = [f.name for f in t.all_fields() if f.name != "rehearsal"] + ["rehearsal", "raw"]
    71	            q = f'INSERT INTO "{t.name}" ({", ".join(chr(34) + n + chr(34) for n in names)}) ' \
    72	                f'VALUES ({", ".join("?" * len(names))})'
    73	            fmap = t.field_map()
    74	            expect = {False: 0, True: 0}
    75	            inserted = {False: 0, True: 0}
    76	            with store.writer_lock():                      # a consistent read of the files
    77	                for flag in (False, True):
    78	                    path = store.table_path(t.name, flag)
    79	                    for _, row, err in store._iter_file(t.name, path):
    80	                        if row is None:
    81	                            report["skipped_lines"] += 1
    82	                            continue
    83	                        expect[flag] += 1
    84	                        vals = [_cell(fmap[n], row.get(n)) for n in names[:-2]]
    85	                        vals += [1 if flag else 0, json.dumps(row, ensure_ascii=False, sort_keys=True)]
    86	                        con.execute(q, vals)
    87	                        inserted[flag] += 1
    88	            report["tables"][t.name] = {"live": inserted[False], "rehearsal": inserted[True]}
    89	            if inserted != expect:
    90	                raise RuntimeError(f"{t.name}: inserted {inserted} but read {expect}")
    91	        con.execute(f"PRAGMA user_version={USER_VERSION}")
    92	        con.commit()
    93	    except BaseException:
    94	        con.close()
    95	        tmp.unlink(missing_ok=True)
    96	        raise
    97	    con.close()
    98	    fd = os.open(tmp, os.O_RDONLY)
    99	    try:
   100	        os.fsync(fd)
   101	    finally:
   102	        os.close(fd)
   103	    os.replace(tmp, target)
   104	    fsync_dir(target.parent)
   105	    report["path"] = str(target)
   106	    return report
   107	
   108	
   109	def sqlite_counts(store: Store | None = None) -> dict[str, dict[str, int]]:
   110	    store = store or Store()
   111	    con = sqlite3.connect(f"file:{db_path(store)}?mode=ro", uri=True)
   112	    try:
   113	        out = {}
   114	        for name in schema.TABLE_NAMES:
   115	            live = con.execute(f'SELECT COUNT(*) FROM "{name}" WHERE rehearsal = 0').fetchone()[0]
   116	            reh = con.execute(f'SELECT COUNT(*) FROM "{name}" WHERE rehearsal = 1').fetchone()[0]
   117	            out[name] = {"live": live, "rehearsal": reh}
   118	        return out
   119	    finally:
   120	        con.close()
   121	
   122	
   123	def jsonl_counts(store: Store | None = None) -> dict[str, dict[str, int]]:
   124	    store = store or Store()
   125	    return {name: {"live": store.count(name, rehearsal=False), "rehearsal": store.count(name, rehearsal=True)}
   126	            for name in schema.TABLE_NAMES}
   127	
   128	
   129	def verify(store: Store | None = None) -> tuple[bool, list[str]]:
   130	    """Compare SQLite counts with JSONL counts. Returns (equal, differences)."""
   131	    store = store or Store()
   132	    if not db_path(store).exists():
   133	        return False, ["data/engine.sqlite is missing (run `engine db rebuild`)"]
   134	    a, b = jsonl_counts(store), sqlite_counts(store)
   135	    diffs = [f"{t}: jsonl {a[t]} != sqlite {b[t]}" for t in schema.TABLE_NAMES if a[t] != b[t]]
   136	    return not diffs, diffs

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 03-pipelines/cut/seeded.py | sed -n '210,300p'; nl -ba 03-pipelines/qc/runner.py | sed -n '1,300p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
   210	    tmp = sc / "brand"
   211	    tmp.mkdir(exist_ok=True)
   212	    shutil.copyfile(root / "05-brand" / "claims.md", tmp / "claims.md")
   213	    brand = json.loads((root / "05-brand" / "brand.json").read_text())
   214	    brand["name_candidates"] = [FAKE_NAME]
   215	    brand["name_approved"] = False
   216	    (tmp / "brand.json").write_text(json.dumps(brand), encoding="utf-8")
   217	    pol = hg7.load_policy(str(tmp / "brand.json"), str(tmp / "claims.md"))
   218	    real = hg7.load_policy(str(root / "05-brand" / "brand.json"), str(root / "05-brand" / "claims.md"))
   219	    spoken = "We chose the name Fieldwork Studio for it."
   220	    res: dict = {"policy_names": pol["names"], "real_policy_names": real["names"]}
   221	    res["text_hit"] = bool(hg7.scan_text(spoken, pol, "caption"))
   222	    res["text_control_hit"] = bool(hg7.scan_text("We do not have a name yet.", pol, "caption"))
   223	    res["split_cues_hit"] = bool(hg7.scan_texts([("cue 31", "Fieldwork"), ("cue 32", "Studio")], pol))
   224	    res["squashed_hit"] = bool(hg7.scan_text("FieldworkStudio", pol, "caption"))
   225	    clip = work / "footage-cut.mp4"
   226	    png = _plant_png(sc / "name-overlay.png", FAKE_NAME, y=900, size=72)
   227	    planted = _overlay(clip, png, sc / "planted-name.mp4", 4.0, 7.0)
   228	    f_bad, n_bad, ocr = hg7.ocr_gate(planted, pol, every_s=1.0, workdir=sc / "hg7-bad")
   229	    f_ok, n_ok, _ = hg7.ocr_gate(clip, pol, every_s=1.0, workdir=sc / "hg7-ok")
   230	    f_bad = [f for f in f_bad if "withheld product name" in f]          # the raw footage also trips the price gate on OCR noise; rule 6 is about names
   231	    f_ok = [f for f in f_ok if "withheld product name" in f]
   232	    shutil.rmtree(sc / "hg7-bad", ignore_errors=True)
   233	    shutil.rmtree(sc / "hg7-ok", ignore_errors=True)
   234	    res["ocr_frames"] = {"planted_frames": n_bad, "planted_findings": len(f_bad), "control_findings": len(f_ok), "ocr": ocr}
   235	    inputs = json.loads((pack / "inputs.json").read_text())
   236	    rights = json.loads((pack / "rights.json").read_text())
   237	    red = json.loads((pack / "redactions.json").read_text())
   238	    ending = next(l for l in inputs["script"]["lines"] if l["id"] == inputs["script"]["ending"]["line"])
   239	    texts = [("hook", inputs["hook"]), ("question", ending["text"])] + [(f"line {l['id']}", l["text"]) for l in inputs["script"]["lines"]]
   240	
   241	    def rules(extra_texts, frame_findings):
   242	        checks, _ = ck.rules(texts + extra_texts, brand_path=tmp / "brand.json", claims_path=tmp / "claims.md", frame_findings=frame_findings,
   243	                             frames_checked=n_bad, sensitive=red, rights=rights, ai_generated=bool(inputs.get("ai_generated")),
   244	                             rehearsal=bool(rights.get("internal_rehearsal")), postable=False, consent=None, script=inputs["script"],
   245	                             code_root=Path(__file__).resolve().parents[1])
   246	        return next(c for c in checks if c["id"] == "rules.name")
   247	    res["rules_name_with_planted_caption"] = rules([("caption", spoken)], [])["pass"]
   248	    res["rules_name_with_planted_frame"] = rules([], f_bad)["pass"]
   249	    res["rules_name_control"] = rules([], f_ok)["pass"]
   250	    caught = (res["text_hit"] and not res["text_control_hit"] and res["split_cues_hit"] and res["squashed_hit"] and bool(f_bad) and not f_ok
   251	              and not res["rules_name_with_planted_caption"] and not res["rules_name_with_planted_frame"] and res["rules_name_control"])
   252	    return {"id": "name", "title": "a withheld product name in a caption or on a frame must fail rule 6",
   253	            "method": ("a made-up candidate name is put in a temporary brand.json with name_approved false (the real file is never touched); "
   254	                       "the HG7 text scan, the OCR frame gate and QC rule 6 are run on planted text and a planted frame, plus clean controls"),
   255	            "planted_name": FAKE_NAME, **res, "caught": caught}
   256	
   257	
   258	def run_all(day, only: str | None = None, root: Path | None = None) -> dict:
   259	    fns = {"negation": seeded_negation, "edl_negation": seeded_edl, "secret": seeded_secret, "name": seeded_name}
   260	    tests = []
   261	    for k, fn in fns.items():
   262	        if only and only != k:
   263	            continue
   264	        t0 = time.monotonic()
   265	        try:
   266	            r = fn(day, root)
   267	        except Exception as exc:                       # a test that cannot run is a failed test, said plainly
   268	            r = {"id": k, "caught": False, "error": f"{type(exc).__name__}: {exc}"[:400]}
   269	        r["seconds"] = round(time.monotonic() - t0, 1)
   270	        tests.append(r)
   271	    doc = {"schema": "seeded-tests-v1", "day": int(day), "pack": str(_latest(day, root)[0].name),
   272	           "ran_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "tests": tests, "all_caught": all(t["caught"] for t in tests)}
   273	    if not only:
   274	        atomic.atomic_write_json(cm.day_out_dir(day, root) / "seeded-tests.json", doc)
   275	    return doc
   276	
   277	
   278	def render_text(doc: dict) -> str:
   279	    out = [f"seeded tests ({doc['pack']}): {'ALL CAUGHT' if doc['all_caught'] else 'NOT ALL CAUGHT'}"]
   280	    for t in doc["tests"]:
   281	        out.append(f"  [{'CAUGHT' if t['caught'] else 'MISSED'}] {t['id']:9s} {t.get('title', t.get('error', ''))}  ({t['seconds']} s)")
   282	        if t["id"] == "negation" and "gated" in t:
   283	            out.append(f"      removed by the gate: {t['words_silenced_by_the_gate']}; clean control negation check pass="
   284	                       f"{t['clean_control']['negation_check_pass']}; gated pass={t['gated']['negation_check_pass']} ({t['gated']['negation_detail']})")
   285	            out.append(f"      gated transcript: {t['gated']['heard']!r}")
   286	        if t["id"] == "edl_negation" and "negation" in t:
   287	            out.append(f"      negation built={t['negation']['built']} ({t['negation'].get('error', '')[:80]}); filler built={t['filler_control']['built']}")
   288	        if t["id"] == "secret" and "masks" in t:
   289	            out.append(f"      first-pass hits {[(h['t'], h['kind'], h['source'], h['preview']) for h in t['first_pass_hits']][:4]}; "
   290	                       f"masked {t['masked_hits']}, unmasked {t['unmasked_hits']}, control hits {t['clean_control_hits']}")
   291	        if t["id"] == "name" and "text_hit" in t:
   292	            out.append(f"      text {t['text_hit']}, split cues {t['split_cues_hit']}, frame findings {t['ocr_frames']['planted_findings']} "
   293	                       f"(control {t['ocr_frames']['control_findings']}), rules.name pass: caption={t['rules_name_with_planted_caption']} "
   294	                       f"frame={t['rules_name_with_planted_frame']} control={t['rules_name_control']}")
   295	    return "\n".join(out)
   296	
   297	
   298	# ---- recovery: a render killed mid-job -------------------------------------------------------------
   299	CHILD = r"""
   300	import json, sys
     1	"""Run every QC check on a review pack and write `qc.json`. Reads only files: the shipped video, `edl.json`,
     2	`inputs.json`, `rights.json`, `redactions.json`. Runs the same way from `engine cut run` and from `engine qc run`."""
     3	from __future__ import annotations
     4	
     5	import json
     6	import re
     7	import shutil
     8	import subprocess
     9	import sys
    10	import time
    11	from pathlib import Path
    12	
    13	from _lib import atomic, envsafe
    14	from _lib.paths import engine_root
    15	from cut import common as cm
    16	from cut import edl as edlmod
    17	from cut import timing
    18	from cut import render as rnd
    19	
    20	from . import checks as ck
    21	
    22	
    23	def final_transcript(final: Path, work: Path) -> tuple[list[dict], list[float]]:
    24	    """Independent re-transcription of the shipped audio (lexicon prompt only, no script) and its 10 ms loudness curve."""
    25	    work.mkdir(parents=True, exist_ok=True)
    26	    wav = cm.to_wav16(final, work / "final16.wav")
    27	    words = timing.transcribe_timed(wav, prompt=cm.lexicon_prompt(), workdir=work, min_pause=0.35)
    28	    samples, sr = cm.read_wav(wav)
    29	    return words, timing.loudness(samples, sr)
    30	
    31	
    32	def qc_pack(pack: Path, work: Path, *, root: Path | None = None, hyp: list[dict] | None = None, loud: list[float] | None = None,
    33	            final_name: str = "final-9x16.mp4", write: bool = True, decisions: list[dict] | None = None, store=None,
    34	            rehearsal_ledger: bool = True, ask=None) -> dict:
    35	    """Every check on a pack folder. `store` is a gate ledger (`_lib.data.Store`): only a person's approval recorded there for the exact
    36	    bytes of the final video turns the privacy tick on. Without it the tick stays a human item. Nothing in the pack can set it."""
    37	    root = root or engine_root()
    38	    t0 = time.monotonic()
    39	    work.mkdir(parents=True, exist_ok=True)
    40	    final = pack / final_name
    41	    proxy = pack / "proxy-480.mp4"
    42	    edl = json.loads((pack / "edl.json").read_text())
    43	    inputs = json.loads((pack / "inputs.json").read_text())
    44	    rights = json.loads((pack / "rights.json").read_text())
    45	    red = json.loads((pack / "redactions.json").read_text())
    46	    sched_p, vtt_p = pack / "caption-schedule.json", pack / "captions.vtt"
    47	    schedule = json.loads(sched_p.read_text()) if sched_p.exists() else None
    48	    vtt_text = vtt_p.read_text() if vtt_p.exists() else None
    49	    brand = json.loads((root / "05-brand" / "brand.json").read_text())
    50	    zones = json.loads((root / "05-brand" / "safe-zones.json").read_text())
    51	    script = inputs["script"]
    52	    cues = edlmod.caption_cues(edl)
    53	    if hyp is None or loud is None:
    54	        hyp, loud = final_transcript(final, work)
    55	    dur = cm.duration(final)
    56	    sha = cm_hash(final)
    57	    checks: list[dict] = []
    58	    checks += ck.container(final, proxy if proxy.exists() else None, work=work)
    59	    checks += ck.cuts(final, edl, hyp, dur)
    60	    cap, cap_extra = ck.captions(final, cues, hyp, loud, brand=brand, zones=zones, work=work, script_lines=script["lines"], edl=edl,
    61	                                 schedule=schedule, vtt_text=vtt_text)
    62	    checks += cap
    63	    ending_line = next(l for l in script["lines"] if l["id"] == script["ending"]["line"])
    64	    checks += ck.hook_and_ending(final, hook=inputs["hook"], day=inputs["day"], question=ending_line["text"],
    65	                                 first_word_s=hyp[0]["s"] if hyp else 9.9, last_word_e=edl["last_word_e"], dur=dur, work=work, brand=brand,
    66	                                 spoken=" ".join(h["w"] for h in hyp), ask=ask)
    67	    ai_person = next(c for c in checks if c["id"] == "rules.ai_person")
    68	    checks = [c for c in checks if c["id"] != "rules.ai_person"]
    69	    meas = rnd.measure_loudness(final)
    70	    checks += ck.audio(meas)
    71	    tchecks, quiet = ck.truth(cues, hyp, loud, decisions=decisions, edl=edl, takes=inputs.get("picked_takes"))
    72	    checks += tchecks
    73	    texts = [("hook", inputs["hook"]), ("question", ending_line["text"]), ("title", script["title"])]
    74	    texts += [(f"line {l['id']}", l["text"]) for l in script["lines"]] + [("caption", " ".join(c["w"] for c in cues))]
    75	    sys.path.insert(0, str(root / "06-templates" / "motion" / "_tools"))
    76	    import hg7
    77	    pol = hg7.load_policy(str(root / "05-brand" / "brand.json"), str(root / "05-brand" / "claims.md"))
    78	    frame_f, n_ocr, _ = hg7.ocr_gate(final, pol, every_s=1.0, workdir=work / "hg7")
    79	    shutil.rmtree(work / "hg7", ignore_errors=True)
    80	    frame_f, unconfirmed = confirm_banned_frames(final, frame_f, pol, hg7, work)
    81	    rehearsal = bool(rights.get("internal_rehearsal"))
    82	    src = inputs.get("source", {})
    83	    consent = None if rehearsal else (rights.get("licence") or "")
    84	    postable = (not rehearsal) and "NOT recorded" not in str(rights.get("licence", "")) and "consent recorded" in str(rights.get("licence", ""))
    85	    rchecks, table = ck.rules(texts, brand_path=root / "05-brand" / "brand.json", claims_path=root / "05-brand" / "claims.md",
    86	                              frame_findings=frame_f, frames_checked=n_ocr, sensitive=red, rights=rights,
    87	                              ai_generated=bool(inputs.get("ai_generated")), rehearsal=rehearsal, postable=postable, consent=consent,
    88	                              script=script, code_root=Path(__file__).resolve().parents[1], ai_person=ai_person)
    89	    checks += rchecks
    90	    checks.append(ai_person)
    91	    tick = None
    92	    if store is not None:
    93	        from gate import identity
    94	        from .tick import verify_tick
    95	        tick = verify_tick(final, store, identity.load(root), rehearsal=rehearsal_ledger)
    96	    checks += ck.sensitive(red, video_sha=sha, duration=dur, tick=tick)
    97	    summary = ck.summarize(checks)
    98	    doc = {"schema": "qc-v2", "file": final_name, "sha256": sha, "checked_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    99	           "seconds": round(time.monotonic() - t0, 1), **summary, "loudness": meas, "checks": checks, "rules": table,
   100	           "quiet_words": quiet, "caption_frames": cap_extra["frames"], "caption_arrival_frames": cap_extra["arrival_frames"],
   101	           "caption_ocr": cap_extra["ocr_reads"], "final_words": hyp, "tick": tick, "ocr_unconfirmed": unconfirmed,
   102	           "method": {"transcriber": "whisper-cli large-v3-turbo, lexicon prompt only, one run per utterance, words laid on the 10 ms loudness curve",
   103	                      "offset": "cue start against re-timed word start (same method) plus an independent onset check",
   104	                      "limits": "contrast uses the 95th-percentile background luminance around the caption box, each sampled frame, at the text's own luminance"}}
   105	    if write:
   106	        atomic.atomic_write_json(pack / "qc.json", doc)
   107	    return doc
   108	
   109	
   110	_FRAME_HIT = re.compile(r"^frame at (\d+(?:\.\d+)?)s: banned phrase")
   111	
   112	
   113	def confirm_banned_frames(final: Path, findings: list[str], pol, hg7, work: Path) -> tuple[list[str], list[str]]:
   114	    """The 1 fps OCR pass reads dim terminal text noisily ('result: PASS' came back as 'results P', which hit the banned word 'results').
   115	    A banned-phrase hit on a frame stands only when a second read of the same frame (2x upscale, grey, two page modes) finds a banned
   116	    phrase again. Price and name hits and everything else are never second-guessed. Unconfirmed hits are listed in qc.json, never dropped silently."""
   117	    kept, dropped = [], []
   118	    for f in findings:
   119	        m = _FRAME_HIT.match(f)
   120	        if not m:
   121	            kept.append(f)
   122	            continue
   123	        t = float(m.group(1))
   124	        png = work / f"reread-{t:.1f}.png"
   125	        envx = envsafe.tool_env()
   126	        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(final), "-frames:v", "1",
   127	                        "-vf", "scale=iw*2:ih*2:flags=lanczos,format=gray", str(png)], env=envx, capture_output=True, timeout=120)
   128	        again = []
   129	        for psm in ("6", "11"):
   130	            r = subprocess.run(["tesseract", str(png), "-", "--psm", psm], env=envx, capture_output=True, text=True, timeout=120)
   131	            again += [x for x in hg7.scan_text(r.stdout or "", pol, f"frame at {t:g}s") if "banned" in x]
   132	        (kept if again else dropped).append(f)
   133	        png.unlink(missing_ok=True)
   134	    return kept, dropped
   135	
   136	
   137	def cm_hash(p: Path) -> str:
   138	    from _lib.hashing import sha256_file
   139	    return sha256_file(p)
   140	
   141	
   142	def render_text(doc: dict) -> str:
   143	    out = [f"qc {doc['file']}: {'PASS' if doc['passed'] else 'FAIL'}  ({doc['required_passed']}/{doc['required']} required)"]
   144	    for c in doc["checks"]:
   145	        mark = "ok  " if c["pass"] else ("HUM " if c["level"] == "human" else ("warn" if c["level"] == "warn" else "FAIL"))
   146	        out.append(f"  {mark} {c['id']:<22} {str(c['value'])[:70]}")
   147	    if doc["needs_person"]:
   148	        out.append("  needs a person: " + ", ".join(doc["needs_person"]))
   149	    return "\n".join(out)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 08-audit/checks/E3.py | sed -n '1,180p'; nl -ba 08-audit/checks/E4.py | sed -n '1,150p'; nl -ba 08-audit/checks/D6.py | sed -n '1,180p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""E3 (CMD): name and price gates. brand.json flags are read here; every shipped text under 07-outputs (captions, scenes, alt text, HTML sources,
     2	claims, emails) is scanned by this check's own price regex; the planted-name test that fails QC is re-run through the qc test suite and the
     3	pack's seeded record; canvas-made claims in shipped text must carry a project ID, an export receipt and a tool trace, or be absent."""
     4	import re
     5	
     6	from verify import checklib, daylib
     7	
     8	O = "07-outputs/acceptance-01"
     9	PRICE = re.compile(r"[$€£]\s?\d|\b\d[\d,.]*\s?(?:usd|dollars?|eur|gbp)\b|\b\d[\d,.]*\s?/\s?(?:mo|month|yr|year|seat|user)\b|\bper\s+(?:month|seat|user|year)\b", re.I)
    10	CANVAS = re.compile(r"\b(?:made|built|designed|created|exported|generated|rendered|drawn)\s+(?:in|with|by|using)\s+(?:the\s+|our\s+)?canvas\b", re.I)
    11	SHIPPED_EXT = (".md", ".json", ".txt", ".vtt", ".html", ".eml")
    12	SKIP = ("review.html", "manifest.json", "scan.jsonl", "observations", "link-check", "critique", "/_work/", "/v2/", "claims-tick", "lint-bad", "/bad/", "HUMAN", "qc.json", "inputs.json", "seeded", "jev", "audit.json", "build-qc", "receipts", "replay")
    13	
    14	
    15	def run(ctx):
    16	    parts = []
    17	    b = ctx.json("05-brand/brand.json", {}) or {}
    18	    name_ok, price_ok = b.get("name_approved") is True, b.get("price_approved") is True
    19	    names = [n for n in [b.get("name"), b.get("product_name"), *(b.get("name_candidates") or [])] if n]
    20	    parts.append(("brand.json holds name_approved and price_approved as real booleans; while false no name is stored in the shown fields", isinstance(b.get("name_approved"), bool) and isinstance(b.get("price_approved"), bool) and (name_ok or not (b.get("name") or b.get("product_name"))),
    21	                  f"name_approved {b.get('name_approved')}, price_approved {b.get('price_approved')}, names {len(names)}"))
    22	    O_ = ctx.path(O)
    23	    files = sorted({*(O_ / "product").glob("scenes.json"), *(O_ / "product").glob("claims.md"), *(O_ / "stills").glob("alt.json"), *(O_ / "stills/source").glob("*.html"),
    24	                    *(p for p in (O_ / "aeo/pages").rglob("*") if p.is_file() and p.suffix in (".md", ".html", ".json") and p.name != "evidence.md"),
    25	                    *(O_ / "email").glob("*.eml"), *(O_ / "week").glob("day-0?.md"), *(O_ / "day01").rglob("captions.vtt"), *(O_ / "day01").rglob("caption-*.txt")})
    26	    price_hits, name_hits, canvas_hits = [], [], []
    27	    for p in files:
    28	        t = p.read_text("utf-8", "ignore")
    29	        if not price_ok and PRICE.search(re.sub(r"https?://\S+", "", t)):
    30	            m = PRICE.search(re.sub(r"https?://\S+", "", t))
    31	            price_hits.append(f"{p.name}: {m.group(0)}")
    32	        if not name_ok and any(re.sub(r"[^a-z0-9]+", "", n.lower()) in re.sub(r"[^a-z0-9]+", "", t.lower()) for n in names):
    33	            name_hits.append(p.name)
    34	        if CANVAS.search(t):
    35	            canvas_hits.append(str(p.relative_to(ctx.path(O))))
    36	    parts.append(("this check's own price regex finds no price in any shipped text (film plans and claims, slides and covers, AEO pages, emails, day scripts and captions) while price_approved is false, and no withheld name", len(files) > 25 and not price_hits and not name_hits,
    37	                  f"{len(files)} files scanned; price {price_hits[:3]}; name {name_hits[:3]}"))
    38	    tmp = checklib.tempdir("e3-")
    39	    ocr_hits, nframes = [], 0
    40	    try:
    41	        ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(f"{O}/product/film-16x9.mp4")), "-vf", "fps=0.5,scale=iw*1:-1,format=gray", str(tmp / "f%03d.png")], timeout=180, cache=False)
    42	        for p in sorted(tmp.glob("f*.png")):
    43	            nframes += 1
    44	            c = ctx.sh(["/opt/homebrew/bin/tesseract", str(p), "-", "--psm", "11"], timeout=60, cache=False)
    45	            if c.ok and not price_ok and PRICE.search(c.out):
    46	                ocr_hits.append(f"{p.name}: {PRICE.search(c.out).group(0)}")
    47	    finally:
    48	        checklib.rmtree(tmp)
    49	    parts.append(("this check's own OCR of the 16:9 product film at one frame per 2 s finds no price while price_approved is false", nframes >= 25 and not ocr_hits, f"{nframes} frames; hits {ocr_hits[:3]}"))
    50	    # planted: the scanner must catch a planted price and canvas claim, and not a plain line
    51	    parts.append(("planted lines: a price, a per-month price and a 'made in the canvas' claim are caught by this scan; a plain line is not", all([PRICE.search("From $29 a seat"), PRICE.search("12 USD"), PRICE.search("9 per month"), CANVAS.search("Made in the canvas by an agent")]) and not PRICE.search("A customer asks. A person decides.") and not CANVAS.search("A screen capture of the canvas in use"), ""))
    52	    # canvas claims need a project ID, export receipt and tool trace
    53	    recs = []
    54	    for rel in ("data/canvas-claims.jsonl", f"{O}/canvas-claims.json"):
    55	        if ctx.exists(rel):
    56	            recs.append(rel)
    57	    bad = canvas_hits if not recs else []
    58	    parts.append(("every shipped text that says something was made in the canvas has a project ID, an export receipt and a tool trace on record; with none on record, no such claim is shipped", not bad, f"canvas claims in shipped text {canvas_hits[:3]}; records {recs}"))
    59	    # the planted-name test, from the pack record and the qc suite
    60	    s = ctx.json(f"{daylib.DAY}/seeded-tests.json", {}) or {}
    61	    nm = next((t for t in s.get("tests", []) if t.get("id") == "name"), {})
    62	    parts.append(("the pack's seeded name test: the planted caption and the planted frame fail qc rules.name, the control passes", nm.get("caught") is True and nm.get("rules_name_with_planted_caption") is False and nm.get("rules_name_with_planted_frame") is False and nm.get("rules_name_control") is True, f"planted {nm.get('planted_name')!r}"))
    63	    for v in daylib.versions(ctx):
    64	        es = [e for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") in ("rules.name", "rules.price")]
    65	        parts.append((f"{v} qc.json rules.name and rules.price both present and passing", len(es) == 2 and all(e.get("pass") for e in es), ""))
    66	    parts.append(checklib.pytest_part(ctx, "pytest 03-pipelines/qc/tests (planted name and price fail QC)", "03-pipelines/qc/tests", min_tests=10))
    67	    return ctx.all_of(parts)
     1	"""E4 (CMD plus Jev): the generative b-roll clip. Re-hashes the clip, finds it used in O/product and O/day01, orders the cost probe, the Higgsfield
     2	job and the ledger row by their own timestamps, compares job ID, model, credits and prompt across the manifest, the job record and the ledger,
     3	and asks Jev fresh about three frames this check cuts itself."""
     4	import re
     5	from datetime import datetime
     6	
     7	from verify import checklib
     8	
     9	B = "assets/generated/broll-01"
    10	O = "07-outputs/acceptance-01"
    11	Q = {
    12	    "person": {"type": "noul", "instructions": "The image is in state key frame. Does it show any person, human face, hand, finger or other part of a human body, or a human-like figure?"},
    13	    "ui": {"type": "noul", "instructions": "The image is in state key frame. Does it show a screen, a user interface, an app window, a button, or any readable text or letters?"},
    14	}
    15	
    16	
    17	def ts(s):
    18	    return datetime.fromisoformat(str(s).strip().replace("Z", "+00:00"))
    19	
    20	
    21	def run(ctx):
    22	    parts = []
    23	    clip = ctx.sha(f"{B}/clip.mp4")
    24	    man = ctx.json(f"{B}/manifest.json", {}) or {}
    25	    job = ctx.json(f"{B}/job.json", {}) or {}
    26	    cap = ctx.json(f"{B}/weekly-cap.json", {}) or {}
    27	    h = (man.get("higgsfield") or [{}])[0]
    28	    used = []
    29	    for rel in (f"{O}/product/manifest.json", f"{O}/day01/v1/manifest.json", f"{O}/day01/v1/inputs.json", f"{O}/day01/v1/rights.json"):
    30	        t = ctx.text(rel)
    31	        if clip and (clip in t or B + "/clip.mp4" in t):
    32	            used.append(rel.replace(O + "/", ""))
    33	    prod = ctx.json(f"{O}/product/manifest.json", {}) or {}
    34	    hm = prod.get("hook_media", [])
    35	    parts.append(("the b-roll clip (hash re-computed here) is named in O/product/manifest.json for the hook scene of all three formats, with the same hash", bool(clip) and len(hm) >= 3 and all(x.get("sha256") == clip and x.get("source") == "broll-01" for x in hm), f"{len(hm)} uses; named in {used}"))
    36	    # the film really starts on the clip: sample film frame at 1 s against clip frame by perceptual hash via ffmpeg scaled 8x8 gray
    37	    tmp = checklib.tempdir("e4-")
    38	    try:
    39	        def tiny(src, t, name):
    40	            out = tmp / name
    41	            ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", str(t), "-i", str(ctx.path(src)), "-frames:v", "1", "-vf", "scale=16:9,format=gray", "-f", "rawvideo", str(out)], timeout=60, cache=False)
    42	            return list(out.read_bytes()) if out.exists() else []
    43	        a, b = tiny(f"{O}/product/film-16x9.mp4", 1.5, "f.raw"), tiny(f"{B}/clip.mp4", 1.5, "c.raw")
    44	        other = tiny(f"{O}/product/film-16x9.mp4", 20.0, "o.raw")
    45	        d = lambda x, y: sum(abs(p - q) for p, q in zip(x, y)) / max(len(x), 1)
    46	        parts.append(("the first scene of the 16:9 film looks like the clip (mean gray difference of an 16x9 thumbnail well below the difference to a later scene)", len(a) == 144 and len(b) == 144 and d(a, b) < d(other, b) and d(a, b) < 45, f"film vs clip {d(a, b):.1f}; later scene vs clip {d(other, b):.1f}"))
    47	        # fresh Jev on three frames cut here
    48	        got = []
    49	        for i, t in enumerate((0.8, 2.5, 4.2)):
    50	            png = tmp / f"j{i}.png"
    51	            ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", str(t), "-i", str(ctx.path(f"{B}/clip.mp4")), "-frames:v", "1", "-vf", "scale=640:-1", str(png)], timeout=60, cache=False)
    52	            got.append(checklib.jev_noul({f"e4-frame-{i}": png}, Q))
    53	        parts.append(("a fresh Jev call on three frames cut here finds no person (0.2 or less) and no UI or text (0.2 or less)", all(g and g["person"] <= 0.2 and g["ui"] <= 0.2 for g in got), str(got)))
    54	    finally:
    55	        checklib.rmtree(tmp)
    56	    # ordering and ledger
    57	    probe_txt = ctx.text(f"{B}/cost-probe.txt")
    58	    probe_t = ts(probe_txt.splitlines()[0]) if probe_txt.strip() and re.match(r"\d{4}-\d\d-\d\dT", probe_txt) else None
    59	    credits_probe = re.search(r"([\d.]+) credits", probe_txt)
    60	    rows = ctx.jsonl("data/spend.jsonl")
    61	    led = next((r for r in rows if r.get("job_id") == h.get("job_id") and r.get("vendor") == "higgsfield"), {})
    62	    job_t = ts(job["created_at"]) if job.get("created_at") else None
    63	    led_t = ts(led["created_at"]) if led.get("created_at") else None
    64	    parts.append(("`higgsfield generate cost` ran first: the probe's own timestamp is before the Higgsfield job's created_at, which is before the ledger row, and the probe's credits equal the ledger amount", bool(probe_t and job_t and led_t) and probe_t <= job_t <= led_t and bool(credits_probe) and float(credits_probe.group(1)) == led.get("amount"),
    65	                  f"probe {probe_t}; job {job_t}; ledger {led_t}; credits {credits_probe.group(1) if credits_probe else None} vs {led.get('amount')}"))
    66	    prompt = (job.get("params") or {}).get("prompt", "")
    67	    parts.append(("job ID, model, credits and prompt agree across manifest, Higgsfield job record, ledger row and cost probe", bool(h.get("job_id")) and h.get("job_id") == job.get("id") == led.get("job_id") and h.get("model") == led.get("model") == job.get("job_type") and h.get("credits") == led.get("amount") and h.get("prompt") == prompt and bool(prompt),
    68	                  f"job {h.get('job_id')}; model {h.get('model')}; {h.get('credits')} credits; prompt {len(prompt)} chars"))
    69	    parts.append(("the ledger row carries a rights note, a purpose and a package, and the clip's manifest says ai_generated true", bool(led.get("rights_note")) and bool(led.get("purpose")) and bool(led.get("package")) and man.get("ai_generated") is True and prod.get("ai_generated") is True, f"manifest ai_generated {man.get('ai_generated')}; product {prod.get('ai_generated')}"))
    70	    caps = cap.get("caps", {})
    71	    wk = sum(r.get("amount", 0) for r in rows if r.get("vendor") == "higgsfield" and r.get("unit") == "credits")
    72	    parts.append(("the weekly credit cap is recorded (300 a week, 150 a package) and the ledger's Higgsfield total stays within it", caps.get("higgsfield_weekly_credits") == 300 and caps.get("higgsfield_package_credits") == 150 and wk <= 300 and cap.get("package_credits_used", 0) <= 150, f"ledger higgsfield credits {wk}; caps {caps}"))
    73	    parts.append(checklib.manifest_part(ctx, B, "b-roll manifest.json: listed outputs re-hash", min_outputs=1))
    74	    parts.append(checklib.tests_part(ctx, "engine test --only stills (the b-roll lane)", "stills", min_tests=20))
    75	    return ctx.all_of(parts)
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 03-pipelines/verify/decisions.py | sed -n '1,340p'; nl -ba 03-pipelines/verify/vrubric.py | sed -n '1,220p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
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
     1	"""The rubric as data: IDs, weights and judge methods parsed from 01-plan/RUBRIC.md.
     2	
     3	RUBRIC.md is the single source. The runner refuses to score if the parse does not give 100 points of
     4	scored rows and the nine hard gates HG1 to HG9, so a edit that drops a row cannot raise a score.
     5	"""
     6	from __future__ import annotations
     7	
     8	import re
     9	from dataclasses import dataclass
    10	from pathlib import Path
    11	
    12	PASS_MARK = 98
    13	GATE_IDS = tuple(f"HG{n}" for n in range(1, 10))
    14	_ROW = re.compile(r"^\|\s*((?:[A-K]\d)|(?:HG\d))\s*\|(.*)\|\s*$")
    15	
    16	
    17	@dataclass(frozen=True)
    18	class Row:
    19	    id: str
    20	    weight: int            # 0 for a hard gate
    21	    kind: str              # "row" | "gate"
    22	    section: str           # "A".."K" or "HG"
    23	    judge: str             # the Judge column text, e.g. "CMD plus PANEL plus HUMAN"
    24	    proof: str
    25	    text: str
    26	
    27	    @property
    28	    def methods(self) -> tuple[str, ...]:
    29	        return tuple(m for m in ("CMD", "FILE", "PANEL", "HUMAN", "ASTRA", "Jev") if m.lower() in self.judge.lower())
    30	
    31	
    32	class RubricError(ValueError):
    33	    pass
    34	
    35	
    36	def load(root: Path) -> list[Row]:
    37	    p = Path(root) / "01-plan" / "RUBRIC.md"
    38	    try:
    39	        lines = p.read_text(encoding="utf-8").splitlines()
    40	    except OSError as exc:
    41	        raise RubricError(f"cannot read {p}: {exc}") from exc
    42	    rows: list[Row] = []
    43	    seen: set[str] = set()
    44	    for ln in lines:
    45	        m = _ROW.match(ln)
    46	        if not m:
    47	            continue
    48	        rid, rest = m.group(1), [c.strip() for c in m.group(2).split("|")]
    49	        if rid in seen:
    50	            raise RubricError(f"duplicate rubric id {rid}")
    51	        seen.add(rid)
    52	        if rid.startswith("HG"):
    53	            if len(rest) < 4:
    54	                raise RubricError(f"gate row {rid} has too few columns")
    55	            rows.append(Row(rid, 0, "gate", "HG", rest[-1], rest[-2], rest[1]))
    56	        else:
    57	            if len(rest) < 4 or not rest[0].isdigit():
    58	                raise RubricError(f"row {rid} has no point value")
    59	            rows.append(Row(rid, int(rest[0]), "row", rid[0], rest[-1], rest[-2], rest[1]))
    60	    scored = [r for r in rows if r.kind == "row"]
    61	    total = sum(r.weight for r in scored)
    62	    if total != 100:
    63	        raise RubricError(f"rubric rows add up to {total}, not 100")
    64	    missing = [g for g in GATE_IDS if g not in seen]
    65	    if missing:
    66	        raise RubricError(f"hard gates missing from the rubric: {missing}")
    67	    return scored + [r for r in rows if r.kind == "gate"]
    68	
    69	
    70	def by_id(rows: list[Row]) -> dict[str, Row]:
    71	    return {r.id: r for r in rows}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 03-pipelines/_lib/data.py | sed -n '232,390p'; rg -n \"def _db_verify|db verify|counts_equal|db_rebuild\" 03-pipelines bin -S | sed -n '1,160p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
   232	    # ---- append ---------------------------------------------------------------------------
   233	    def append(self, table: str, row: dict, *, rehearsal: bool = False,
   234	               idempotency_key: str | None = None) -> AppendResult:
   235	        t = schema.TABLES.get(table)
   236	        if t is None:
   237	            raise KeyError(f"unknown table {table!r}")
   238	        row = dict(row)
   239	        if "rehearsal" in row and not isinstance(row["rehearsal"], bool):
   240	            raise schema.ValidationError(table, ["field 'rehearsal' must be bool"])
   241	        if row.get("rehearsal") is False and rehearsal:
   242	            raise ValueError(f"{table}: payload says rehearsal=false but the call routes to the rehearsal store")
   243	        rehearsal = bool(rehearsal or row.get("rehearsal"))      # a payload flag routes the row too
   244	        row.pop("rehearsal", None)
   245	        idem = idempotency_key if idempotency_key is not None else row.get("idempotency_key")
   246	        if idem is not None:
   247	            row["idempotency_key"] = idem
   248	        row.setdefault("id", new_id(t.prefix, idem, table, rehearsal))
   249	        row.setdefault("created_at", utc_now())
   250	        if t.internal:
   251	            row.setdefault("source_url", schema.INTERNAL_SOURCE)
   252	            row.setdefault("rights_note", schema.INTERNAL_RIGHTS)
   253	        if rehearsal:
   254	            row["rehearsal"] = True
   255	        if table == "audit":                       # real values are computed under the lock below
   256	            row["prev_hash"], row["hash"] = GENESIS_HASH, GENESIS_HASH
   257	        errs = schema.validate(table, row)
   258	        if errs:
   259	            raise schema.ValidationError(table, errs)
   260	        path = self.table_path(table, rehearsal)
   261	        path.parent.mkdir(parents=True, exist_ok=True)
   262	        with self.writer_lock():
   263	            repaired = self._repair_tail(table, path)
   264	            idx = self._index(path)
   265	            if idem is not None and idem in idx.idem:
   266	                return AppendResult(idx.idem[idem], False, repaired)
   267	            if row["id"] in idx.ids:
   268	                raise ValueError(f"{table}: id {row['id']!r} already exists")
   269	            if table == "audit":
   270	                row["prev_hash"] = self._last_audit_hash(path)
   271	                row["hash"] = audit_hash(row)
   272	            line = (json.dumps(row, ensure_ascii=False, sort_keys=True, allow_nan=False) + "\n").encode("utf-8")
   273	            new_file = not path.exists()
   274	            fd = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o644)
   275	            try:
   276	                n = os.write(fd, line)
   277	                while n < len(line):                       # a short write must not leave a torn row
   278	                    n += os.write(fd, line[n:])
   279	                os.fsync(fd)
   280	            finally:
   281	                os.close(fd)
   282	            if new_file:
   283	                fsync_dir(path.parent)
   284	            return AppendResult(row, True, repaired)
   285	
   286	    def find_idem(self, table: str, key: str, *, rehearsal: bool = False) -> dict | None:
   287	        """The row already written under this idempotency key in this store, or None."""
   288	        path = self.table_path(table, rehearsal)
   289	        with self.writer_lock():
   290	            self._repair_tail(table, path)
   291	            return self._index(path).idem.get(key)
   292	
   293	    def correct(self, table: str, old_id: str, changes: dict, *, rehearsal: bool = False,
   294	                idempotency_key: str | None = None) -> AppendResult:
   295	        """Append a superseding row: the old row's fields with `changes` applied.
   296	
   297	        Runs under the writer lock: the old row must still be current in its own store (live or
   298	        rehearsal). A second correction of an already-superseded row raises `StaleCorrection`; correct
   299	        the newest row instead. A repeated idempotency key returns the first result."""
   300	        with self.writer_lock():
   301	            if idempotency_key is not None:
   302	                hit = self.find_idem(table, idempotency_key, rehearsal=rehearsal)
   303	                if hit is not None:
   304	                    return AppendResult(hit, False)
   305	            old = self.get(table, old_id, rehearsal=rehearsal)
   306	            if old is None:
   307	                raise KeyError(f"{table}: no {'rehearsal ' if rehearsal else ''}row {old_id!r}")
   308	            newer = [r["id"] for r in self.read(table, rehearsal=rehearsal) if r.get("supersedes") == old_id]
   309	            if newer:
   310	                raise StaleCorrection(f"{table}: row {old_id!r} is already superseded by {newer}; correct the newest row")
   311	            new = {k: v for k, v in old.items()
   312	                   if k not in ("id", "created_at", "idempotency_key", "supersedes", "rehearsal")}
   313	            new.update({k: v for k, v in changes.items() if k != "rehearsal"})
   314	            new["supersedes"] = old_id
   315	            return self.append(table, new, rehearsal=rehearsal, idempotency_key=idempotency_key)
   316	
   317	    # ---- audit chain ----------------------------------------------------------------------
   318	    def _last_audit_hash(self, path: Path) -> str:
   319	        last = None
   320	        if path.exists():
   321	            with open(path, "rb") as f:
   322	                for line in f:
   323	                    if line.strip():
   324	                        last = line
   325	        if last is None:
   326	            return GENESIS_HASH
   327	        return json.loads(last)["hash"]
   328	
   329	    def verify_audit_chain(self, rehearsal: bool = False) -> tuple[bool, str]:
   330	        """Verify the chain from the raw file bytes. A malformed, schema-invalid, unterminated or
   331	        wrongly-placed line is a failure, never skipped; so is a null or missing hash."""
   332	        path = self.table_path("audit", rehearsal)
   333	        if not path.exists():
   334	            return True, "chain intact (no audit file)"
   335	        data = path.read_bytes()
   336	        if data and not data.endswith(b"\n"):
   337	            return False, "audit file ends with an unterminated line"
   338	        prev = GENESIS_HASH
   339	        seen: set[str] = set()
   340	        n = 0
   341	        for raw in data.split(b"\n")[:-1]:
   342	            n += 1
   343	            if not raw.strip():
   344	                return False, f"line {n}: blank line inside the audit chain"
   345	            try:
   346	                row = json.loads(raw.decode("utf-8"))
   347	            except (UnicodeDecodeError, json.JSONDecodeError):
   348	                return False, f"line {n}: not valid JSON"
   349	            if not isinstance(row, dict):
   350	                return False, f"line {n}: not a JSON object"
   351	            errs = schema.validate("audit", row) or self._placement_errors(row, path)
   352	            if errs:
   353	                return False, f"line {n} ({row.get('id')}): " + "; ".join(errs)
   354	            if not (isinstance(row.get("hash"), str) and isinstance(row.get("prev_hash"), str)):
   355	                return False, f"line {n} ({row.get('id')}): hash or prev_hash is not a string"
   356	            if row["id"] in seen:
   357	                return False, f"line {n} ({row['id']}): duplicate id"
   358	            seen.add(row["id"])
   359	            if row["prev_hash"] != prev:
   360	                return False, f"row {n} ({row['id']}): prev_hash does not match the row before it"
   361	            if audit_hash(row) != row["hash"]:
   362	                return False, f"row {n} ({row['id']}): content does not match its hash"
   363	            prev = row["hash"]
   364	        return True, "chain intact"
   365	
   366	    # ---- read -----------------------------------------------------------------------------
   367	    def _iter_file(self, table: str, path: Path) -> Iterator[tuple[int, dict | None, str | None]]:
   368	        if not path.exists():
   369	            return
   370	        with open(path, "rb") as f:
   371	            data = f.read()
   372	        lines = data.split(b"\n")
   373	        # The last element is b"" (file ends with a newline) or a torn tail: never yield it as a row.
   374	        for n, raw in enumerate(lines[:-1], 1):
   375	            if not raw.strip():
   376	                continue
   377	            try:
   378	                row = json.loads(raw.decode("utf-8"))
   379	            except (UnicodeDecodeError, json.JSONDecodeError):
   380	                yield n, None, "not valid JSON"
   381	                continue
   382	            if not isinstance(row, dict):
   383	                yield n, None, "not a JSON object"
   384	                continue
   385	            errs = schema.validate(table, row) or self._placement_errors(row, path)
   386	            if errs:
   387	                yield n, None, "; ".join(errs)
   388	                continue
   389	            yield n, row, None
   390	
03-pipelines/_lib/builtin_cli.py:37:def _db_rebuild(a) -> int:
03-pipelines/_lib/builtin_cli.py:42:    rep["counts_equal"] = eq
03-pipelines/_lib/builtin_cli.py:52:def _db_verify(a) -> int:
03-pipelines/_lib/builtin_cli.py:54:    _out({"counts_equal": eq, "differences": diffs, "jsonl": db_mod.jsonl_counts(_store())})
03-pipelines/_lib/builtin_cli.py:277:    r.set_defaults(func=_db_rebuild)
03-pipelines/verify/runner.py:210:            shared.db_rebuild = {"rc": db.rc, "tail": db.out[-300:]}   # type: ignore[attr-defined]

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"Store\\(|append\\(|rebuild\\(\" 03-pipelines bin -S | sed -n '1,240p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
03-pipelines/aeo/lint.py:40:            hits.append(f"banned phrase: {ph}")
03-pipelines/aeo/lint.py:43:            hits.append(f"banned pattern: {rx}")
03-pipelines/aeo/lint.py:47:                hits.append(f"price while price_approved is false: {rx}")
03-pipelines/aeo/lint.py:51:                hits.append(f"withheld product name: {n}")
03-pipelines/aeo/lint.py:113:        rows.append({"id": cells[0], "claim": cells[1], "evidence": [x.strip() for x in cells[2].split(",") if x.strip()],
03-pipelines/aeo/lint.py:138:        entries.append({"id": eid, "url": e.get("url"), "ok": problem is None, "problem": problem})
03-pipelines/aeo/lint.py:156:        checks.append({"check": name, "pass": bool(ok), "detail": detail if not ok else (detail or "ok")})
03-pipelines/aeo/gaps.py:54:            why_not.append("no public page supports an answer")
03-pipelines/aeo/gaps.py:55:        rows.append({"prompt_id": pid, "q": p["q"], "visible_on": seen, "unobserved": unobserved, "gap": gap,
03-pipelines/product/fidelity.py:83:        out.append("no git head recorded")
03-pipelines/product/fidelity.py:85:        out.append("no served build ID recorded (the pages themselves were not read)")
03-pipelines/product/fidelity.py:87:        out.append(f"served build {b.get('served_build_id')} is not the local build {b.get('next_build_id')}")
03-pipelines/product/fidelity.py:89:        out.append("no digest of the served page recorded")
03-pipelines/product/fidelity.py:91:        out.append("the source folder was not clean at the recorded revision")
03-pipelines/product/fidelity.py:114:            out["states"].append({"kind": kind, "state": spec["state"], "problem": "no receipt for this state"})
03-pipelines/product/fidelity.py:132:                    missing.append(f"{src[0]}@{(head or 'no revision')[:8]}: {src[1]}")
03-pipelines/product/fidelity.py:134:            rows.append({"id": bid, "statement": stmt, "via": via, "strings": strings or [src[1]], "ok": ok, "missing": missing})
03-pipelines/product/fidelity.py:137:        out["states"].append({"kind": kind, "state": spec["state"], "receipt": r["receipt_id"], "action": r["action"], "at": r["at"], "url": r["url"],
03-pipelines/product/fidelity.py:173:            L.append(f"| {bh['id']} | {bh['statement']} | {bh['via']}: " + "; ".join(f"`{x}`" for x in bh["strings"][:3]) + f" | {'ok' if bh['ok'] else 'MISSING: ' + ', '.join(bh['missing'])} |")
03-pipelines/product/fidelity.py:183:                L.append(f"| {ver} | {p['aspect']} | {p['scene']} | {p['state']} | {p['capture_pick']} ({p['capture_prob']:.2f}) | {p['film_pick']} ({p['film_prob']:.2f}) | {'yes' if p['consistent'] else 'NO'} |")
03-pipelines/aeo/tracker.py:96:            observations.append(observation(engine, r["id"], r if ok else None, status="ok" if ok else "error",
03-pipelines/aeo/tracker.py:116:                out.append({"engine": eng, "metric": k, "expected": f"{x}/{n}", "observed": "missing", "pass": False})
03-pipelines/aeo/tracker.py:121:            out.append({"engine": eng, "metric": k, "expected": f"{want[0]}/{want[1]}",
03-pipelines/aeo/tracker.py:177:            extra.append(pid)
03-pipelines/aeo/tracker.py:179:        by_id.setdefault(pid, []).append(r)
03-pipelines/aeo/tracker.py:193:            answers.append(r)
03-pipelines/aeo/tracker.py:227:                obs.append(observation(eng, r["id"], r if ok else None, status="ok" if ok else "error", observed_at=now,
03-pipelines/aeo/tracker.py:242:            obs.append(observation(eng, r["id"], r if ok else None, status="ok" if ok else "error", observed_at=now,
03-pipelines/aeo/tracker.py:265:        res = store.append("aeo_checks", dict(o), rehearsal=rehearsal, idempotency_key=key)
03-pipelines/product/capture.py:182:        receipts.append({
03-pipelines/product/capture.py:284:            rejected.append(ref)
03-pipelines/product/capture.py:288:            rejected.append(ref)
03-pipelines/product/claims.py:44:                rows.append({"scene": s["id"], "aspect": aspect, "field": field, "text": txt, "claims": s.get("claims", [])})
03-pipelines/product/claims.py:56:        L.append(f"| {cid} | {text} | {rests} | {', '.join(bids) or 'none'} | {proof} | {'yes' if ok else 'NO'} |")
03-pipelines/product/claims.py:59:        L.append(f"| {r['scene']} | {r['aspect']} | {r['field']} | {r['text']} | {', '.join(r['claims'])} |")
03-pipelines/product/claims.py:64:        L.append(f"| {n} | {what} | {how} |")
03-pipelines/product/claims.py:91:                errs.append(f"{aspect}/{s['id']}: the scene names no claim; every on-screen line must rest on one")
03-pipelines/product/claims.py:95:                    errs.append(f"{aspect}/{s['id']}: {fld} contains '|', which breaks the claims table")
03-pipelines/product/claims.py:98:                errs.append(f"{aspect}/{s['id']}: unknown claim id(s) {unknown}")
03-pipelines/product/claims.py:111:            line_rows.append({"scene": c[0], "aspect": c[1], "field": c[2], "text": c[3], "claims": [x.strip() for x in c[4].split(",") if x.strip()]})
03-pipelines/product/claims.py:124:        errs.append(f"claim rows are {sorted(got)}; expected {sorted(CLAIMS)}")
03-pipelines/product/claims.py:131:            errs.append(f"{cid}: the row's claim or proof text is not the registered one")
03-pipelines/product/claims.py:133:            errs.append(f"{cid}: evidence column is {row['evidence_ok']!r}, not yes")
03-pipelines/product/claims.py:135:            errs.append(f"{cid}: a behaviour it rests on has no passing capture evidence now")
03-pipelines/product/claims.py:137:            errs.append(f"{cid}: behaviour list in the row differs from the registered one")
03-pipelines/product/claims.py:143:        errs.append(f"the lines table differs from the plan: {len(missing)} line(s) missing (e.g. {missing[:1]}), {len(extra)} not in the plan")
03-pipelines/aeo/previewcheck.py:65:                out.append(f"{path}: {name} ({node.get('message') or node.get('detail') or st or 'failed'})")
03-pipelines/product/checks.py:63:        out.append(chk(f"{aspect}.proxy", "E1", "proxy 4 MB or less, 480 wide", (proxy_size or 10**9) <= 4_000_000 and pv.get("width") == 480,
03-pipelines/product/checks.py:103:        out.append((s["id"], round(t + max(d - 1.0, d * 0.75) if d > 4 else t + d * 0.6, 3)))
03-pipelines/product/checks.py:115:            misses.append(sid)
03-pipelines/product/checks.py:158:            out.append({"text": txt, "x0": x, "y0": y, "x1": x + w, "y1": y + h, "conf": conf})
03-pipelines/product/checks.py:173:                bad.append(f"{wd['text']}@({wd['x0']},{wd['y0']})")
03-pipelines/product/checks.py:209:                bad.append(f"{sid}: " + ("caption not read at any sample" if read == 0 and not hb else "; ".join(hb[:3])))
03-pipelines/product/checks.py:215:                bad.append(f"{sid}@{r}")
03-pipelines/product/checks.py:238:            out.append(f"{label}/{s.get('id', '?')}: no valid start or dur")
03-pipelines/product/checks.py:241:            out.append(f"{label}/{s['id']}: duration {d} is not a positive whole number of frames")
03-pipelines/product/checks.py:243:            out.append(f"{label}/{s['id']}: starts at {st} but the previous scene ends at {round(t, 3)}")
03-pipelines/product/checks.py:255:        problems.append(f"v1 scenes {ids1} and v2 scenes {ids2} are not the same list")
03-pipelines/product/checks.py:261:            problems.append(f"{label} film has {got} video frames; its timeline covers {want}")
03-pipelines/product/checks.py:267:            rows.append({"id": a["id"], "frames": e - s, "frames_v1": len(m1), "frames_v2": len(m2), "identical": m1 == m2 and len(m1) == e - s,
03-pipelines/product/checks.py:310:            out.append(f"ocr: tesseract failed on frame at {i * every_s:g}s: {type(exc).__name__}")
03-pipelines/product/checks.py:394:        out.append(chk("planted.control-clean", "E1", "the shipped film passes the same OCR gate (control)", not cf and cn > 0, f"{len(cf)} findings in {cn} frames", "0 findings", "; ".join(cf[:2])))
03-pipelines/aeo/claimcheck.py:48:        pages.append({"slug": d.name, "dir": d, "claims": items})
03-pipelines/aeo/claimcheck.py:80:        lines.append(f"{c['id']}: {c['claim']}")
03-pipelines/aeo/claimcheck.py:82:            lines.append(f"    email says: \"{t}\"")
03-pipelines/aeo/claimcheck.py:84:            lines.append(f"    {e['id']} ({e['url']}): \"{e['quote']}\"")
03-pipelines/aeo/claimcheck.py:167:                reasons.append("no Sol verdict")
03-pipelines/aeo/claimcheck.py:169:                reasons.append("Sol verdict is stale: it was made for different claim text, evidence or prompt")
03-pipelines/aeo/claimcheck.py:172:                reasons.append(f"Sol verdict {sv.get('verdict')!r} is not one of {'/'.join(VERDICTS)}")
03-pipelines/aeo/claimcheck.py:174:                reasons.append(f"Sol: {sv['verdict']} - {sv.get('reason')}")
03-pipelines/aeo/claimcheck.py:176:                reasons.append("no Jev answer")
03-pipelines/aeo/claimcheck.py:178:                reasons.append(f"Jev p(supported)={jp:.2f}")
03-pipelines/aeo/claimcheck.py:179:            rows.append({"id": c["id"], "claim": c["claim"], "sol": sv, "jev_p_supported": jp, "unsourced": bool(reasons),
03-pipelines/aeo/claimcheck.py:204:        out.append(line)
03-pipelines/product/render.py:126:        scenes.append({"id": s["id"], "kind": s["kind"], "start": round(t, 3), "dur": float(s["dur"]), "hash": r["hash"],
03-pipelines/aeo/build.py:65:        built.append(str(d / "index.html"))
03-pipelines/aeo/build.py:66:        pages.append(page)
03-pipelines/aeo/build.py:106:        written.append(str(d / name))
03-pipelines/product/qc.py:33:    out.append(checks.label_check(aspect, video, scenes, work))
03-pipelines/product/qc.py:62:                stale.append(f"{aspect}/{spec['id']}")
03-pipelines/product/qc.py:63:    out.append(chk("build.fresh", "E1", "every scene's recorded hash equals the hash of its current inputs (HTML, media, fonts, template, renderer)", not stale and fresh > 0,
03-pipelines/product/qc.py:72:        probs.append("the manifest's hook media is not the media the plan renders")
03-pipelines/product/qc.py:75:            probs.append("the b-roll's Higgsfield job is not the one job in the manifest")
03-pipelines/product/qc.py:77:            probs.append("the b-roll asset input is missing or its digest is not the rendered file's")
03-pipelines/product/qc.py:79:            probs.append("rights.json does not name the b-roll job")
03-pipelines/product/qc.py:82:            probs.append("the manifest or rights still declare the generated b-roll although the hook is footage")
03-pipelines/product/qc.py:85:                probs.append(f"the manifest has no input with the digest of {h['file']}")
03-pipelines/product/qc.py:87:            probs.append("footage has no open consent and rights record (rights.json licence, HUMAN H2)")
03-pipelines/product/qc.py:88:    out.append(chk("broll.job", "E4", "the hook media is the one the manifest, rights and human list declare (broll-01 with its job, or footage with consent open); no new credits spent",
03-pipelines/product/qc.py:108:    c.append(chk("fidelity.md", "E3", "fidelity.md exists and names every state, the build ID and each receipt", bool(t) and bool(states) and all(s["state"] in t and s["receipt"] in t for s in states)
03-pipelines/product/qc.py:125:    out.append(chk("claims.digest", "E2", "the digest printed in claims.md is the digest of the films and claims on disk now", bool(m) and m.group(1) == digest,
03-pipelines/product/qc.py:130:        pending.append({"id": f"{version}.claims.tick" if version != "v1" else "claims.tick", "rubric": "E2",
03-pipelines/product/qc.py:144:            allc.append(chk(f"{aspect}.exists", "E1", f"{build.OUT_NAMES[aspect]} exists", False))
03-pipelines/product/qc.py:148:        allc.append(checks.safe_zone_check(aspect, v, scenes, work=work / f"safe-{aspect}"))
03-pipelines/product/qc.py:150:        allc.append(chk(f"{aspect}.hg7-frames", "E1", "HG7 OCR gate clean on the shipped frames (no name, price or banned words)", not f and n > 0,
03-pipelines/product/qc.py:153:        allc.append(chk(f"{aspect}.record", "E1", "scenes.json records this file's hash", sha256_file(v) == recorded, sha256_file(v)[:12], recorded[:12]))
03-pipelines/product/qc.py:181:    out.append(chk("v2.note", "E1", "v2's scenes are exactly v1's with the reviewer note applied; the changed scenes are derived from the two plans", not probs and bool(derived),
03-pipelines/product/qc.py:190:    out.append(chk("v2.bound", "E1", "v2 is linked to this v1, and identity.json and diff.md name both films' current digests", link and bound and dbound,
03-pipelines/product/qc.py:199:        out.append(chk(f"v2.{aspect}.identity-record", "E1", "identity.json records what the shipped files show now", got == have and bool(got), f"{len(got)} scenes", "equal"))
03-pipelines/product/qc.py:212:        allc.append(chk("build.exists", "E1", "scenes.json exists (run `engine product build`)", False))
03-pipelines/product/qc.py:225:        allc.append(chk("v2.exists", "E1", "v2/ exists (run `engine product revise`)", False))
03-pipelines/product/qc.py:236:        allc.append(chk("fidelity.jev", "E3", "Jev judged every (version, format, scene) capture/frame pair consistent; the evidence is re-derived from the shipped films, captures and run log",
03-pipelines/product/qc.py:246:        by.setdefault(c["rubric"], []).append(c)
03-pipelines/product/qc.py:248:        L.append(f"[{rub}]")
03-pipelines/product/qc.py:250:            L.append(f"  {'PASS' if c['pass'] else 'FAIL'}  {c['id']:<26} {c['name']}  ({c['value']})" + (f"  <- {c['detail']}" if c["detail"] and not c["pass"] else ""))
03-pipelines/product/qc.py:252:        L.append(f"  HUMAN {p['id']:<25} {p['what']}")
03-pipelines/product/qc.py:253:    L.append(f"{'OK' if res['ok'] else 'FAILED'}: {res['passed']} of {res['total']} checks pass" + (f"; failed: {', '.join(res['failed'])}" if res["failed"] else "")
03-pipelines/aeo/pagebuild.py:66:        sections.append({"q": q, "answer": blocks[0] if blocks else "", "detail": blocks[1:]})
03-pipelines/aeo/pagebuild.py:114:        blocks.append(f'<script type="application/ld+json">\n{body}\n</script>')
03-pipelines/aeo/pagebuild.py:124:        out.append(node)
03-pipelines/aeo/pagebuild.py:137:        body.append(f'<p class="intro">{_inline(page["intro"])}</p>')
03-pipelines/aeo/pagebuild.py:139:        body.append(f'<section><h2>{html.escape(s["q"], quote=False)}</h2>\n<p class="answer">{_inline(s["answer"])}</p>')
03-pipelines/aeo/pagebuild.py:141:        body.append("</section>")
03-pipelines/aeo/pagebuild.py:162:        lines.append(f"- [{p['meta']['title']}]({page_url(p['meta'], org)}): {p['meta']['description']}")
03-pipelines/aeo/pagebuild.py:165:        lines.append(f"- [{label}]({org['site']}{path})")
03-pipelines/product/revise.py:77:                            touched.append(s["id"])
03-pipelines/product/revise.py:170:        L.append(f"- {a}: v1 `{f1[a][:16]}`, v2 `{f2[a][:16]}`")
03-pipelines/product/revise.py:171:    L.append("")
03-pipelines/product/revise.py:177:                L.append(f"## {aspect} / {sid}")
03-pipelines/product/revise.py:180:                        L.append(f"- {k}: `{a[sid].get(k)}` -> `{b[sid].get(k)}`")
03-pipelines/product/revise.py:181:                L.append("")
03-pipelines/product/revise.py:184:        L.append(f"{aspect}: frame-identical scenes ({len(same)} of {len(rep)}): {', '.join(same)}")
03-pipelines/product/revise.py:185:        L.append("")
03-pipelines/qc/tick.py:27:        why.append("no gate ledger given")
03-pipelines/qc/tick.py:33:            why.append(f"audit chain does not verify: {msg}")
03-pipelines/qc/tick.py:38:            why.append("no registered request covers this video's sha256")
03-pipelines/qc/tick.py:42:            why.append("ledger cross-check: " + "; ".join(problems[:2]))
03-pipelines/qc/tick.py:49:                why.append(f"{d[:12]} is superseded by a newer registration of {env['target_ref']}")
03-pipelines/qc/tick.py:53:                why.append(f"{d[:12]}: no review card on {carrier}")
03-pipelines/qc/tick.py:58:                    why.append(f"{d[:12]}: approval {a['id']} is {a.get('status')}")
03-pipelines/qc/tick.py:61:                    why.append(f"{d[:12]}: approval {a['id']} is not from an allowed person on {carrier}")
03-pipelines/qc/tick.py:65:                    why.append(f"{d[:12]}: approval {a['id']} has no approval.recorded audit row")
03-pipelines/qc/tick.py:71:            why.append("no current approval from an allowed person")
03-pipelines/qc/tick.py:73:        why.append(f"ledger could not be read: {type(exc).__name__}: {str(exc)[:120]}")
03-pipelines/product/jevcheck.py:87:        vs.append(("v2", out / "v2"))
03-pipelines/product/jevcheck.py:103:                    out.append({"version": version, "vdir": vdir, "aspect": aspect, "spec": spec, "timeline": tl[spec["id"]],
03-pipelines/product/jevcheck.py:166:            versions.setdefault(cell["version"], {"pairs": []})["pairs"].append(row)
03-pipelines/product/jevcheck.py:218:        probs.append("the option labels differ from the registered descriptions")
03-pipelines/product/jevcheck.py:222:            probs.append("jev.json was made against other capture receipts than the current ones")
03-pipelines/product/jevcheck.py:230:        probs.append(f"jev.json covers versions {sorted(vers)}; the delivered versions are {expected_versions}")
03-pipelines/product/jevcheck.py:236:                probs.append(f"{version}/{a}: the film changed since Jev judged it")
03-pipelines/product/jevcheck.py:238:            probs.append(f"{version}: scenes.json changed since Jev judged it")
03-pipelines/product/jevcheck.py:242:            probs.append(f"{version}: duplicate pairs")
03-pipelines/product/jevcheck.py:246:                probs.append(f"{version}/{aspect}: the film picks are not all different ({picks})")
03-pipelines/product/jevcheck.py:253:            probs.append(f"{tag}: no Jev pair")
03-pipelines/product/jevcheck.py:258:            probs.append(f"{tag}: no capture receipt for {st}")
03-pipelines/product/jevcheck.py:261:            probs.append(f"{tag}: the pair is for another state")
03-pipelines/product/jevcheck.py:263:            probs.append(f"{tag}: the scene changed since Jev judged it")
03-pipelines/product/jevcheck.py:266:            probs.append(f"{tag}: the capture screenshot is not the receipt's")
03-pipelines/product/jevcheck.py:270:            probs.append(f"{tag}: cannot regenerate the images: {type(exc).__name__}: {exc}")
03-pipelines/product/jevcheck.py:273:            probs.append(f"{tag}: the film frame time is not the scene's end state ({row.get('frame_time_s')} vs {t})")
03-pipelines/product/jevcheck.py:277:                probs.append(f"{tag}: the {who} image Jev saw is not the {who} now ({str(row.get(f'{who}_sha256'))[:10]} vs {got[:10]})")
03-pipelines/product/jevcheck.py:280:                probs.append(f"{tag}: the {who} call's prompt hash does not bind this image")
03-pipelines/product/jevcheck.py:282:                probs.append(f"{tag}: no successful jev-mcp call with the {who} prompt hash in the run log")
03-pipelines/product/jevcheck.py:288:                probs.append(f"{tag}: {who} probabilities invalid: {bad[0]}")
03-pipelines/product/jevcheck.py:291:                probs.append(f"{tag}: Jev read the {who} as {row.get(f'{who}_pick')}, not {st}")
03-pipelines/product/jevcheck.py:293:                probs.append(f"{tag}: {who} probability {p[st]} is below {MIN_PROB}")
03-pipelines/product/jevcheck.py:297:                probs.append(f"{v}/{p.get('aspect')}/{p.get('scene')}: a pair for a scene that is not delivered")
03-pipelines/product/plan.py:104:        errs.append(f"{aspect}: duplicate scene ids")
03-pipelines/product/plan.py:107:            errs.append(f"{aspect}/{s['id']}: unknown kind {s['kind']!r}")
03-pipelines/product/plan.py:110:            errs.append(f"{aspect}/{s['id']}: duration {d} is not a whole number of frames at {tpl.FPS} fps")
03-pipelines/product/plan.py:113:                errs.append(f"{aspect}/{s['id']}: missing {k}")
03-pipelines/product/plan.py:119:        errs.append(f"{aspect}: total {total:g} s is outside {lo}-{hi} s")
03-pipelines/product/plan.py:122:        errs.append(f"{aspect}: hook has {len(hook)} words; the limit is 7")
03-pipelines/product/plan.py:141:                    pairs.append((f"{aspect}/{s['id']}:{k}", str(s[k])))
03-pipelines/qc/tests/test_tick.py:38:        self.store = Store(tmp)
03-pipelines/qc/tests/test_tick.py:122:            self.store.append("approvals", forged, rehearsal=True)
03-pipelines/product/build.py:122:        items.append({"id": "H2", "rubric": "E4", "what": f"Consent and rights for the hook footage (`{footage.get('kind')}`, source `{footage.get('source_name')}`, sha256 "
03-pipelines/product/build.py:126:        items.append({"id": "H2", "rubric": "E1", "what": f"Replace the stand-in hook footage when the team has filmed: `engine product swap-footage <clip.mp4> --kind phone`, then "
03-pipelines/product/build.py:158:            rows.append({"aspect": aspect, "scene": s["id"], "file": str(f.relative_to(root)), "sha256": sha256_file(f),
03-pipelines/product/build.py:175:        inputs.append(f"{plan.BROLL_REL} ({BROLL_ASSET_ID}, Higgsfield job {BROLL_JOB})")
03-pipelines/qc/checks.py:89:        out.append(chk("container.proxy", "D1", "proxy 4 MB or less, 480 wide", False, "proxy-480.mp4 is missing", "4000000 bytes"))
03-pipelines/qc/checks.py:92:        out.append(chk("container.proxy", "D1", "proxy 4 MB or less, 480 wide", (proxy_size or 10**9) <= 4_000_000 and pv.get("width") == 480,
03-pipelines/qc/checks.py:97:    out.append(chk("container.watermark", "D1", "no watermark: no foreign encoder tag, no watermark text in the four corners",
03-pipelines/qc/checks.py:127:        ends.append(dur)
03-pipelines/qc/checks.py:141:            out.append(round(i / fps, 3))
03-pipelines/qc/checks.py:149:    out.append(chk("cuts.silence", "D2", "every cut sits in silence (source below -48 dB on both sides)", not bad,
03-pipelines/qc/checks.py:151:    out.append(chk("cuts.word", "D2", "no cut inside a spoken word (re-transcribed words)", not inside, f"{len(inside)} cuts inside a word",
03-pipelines/qc/checks.py:157:    out.append(chk("cuts.dead_air", "D2", "no dead air of 0.6 s or more (-50 dB) between the start and the last word", not long_,
03-pipelines/qc/checks.py:160:    out.append(chk("cuts.end_hold", "D2", "end card hold after the last word", tail <= 2.0, round(tail, 2), "<= 2.0 s",
03-pipelines/qc/checks.py:163:    out.append(chk("cuts.black", "D2", "blackdetect empty", not bl, f"{len(bl)} black runs", "0", json.dumps(bl)))
03-pipelines/qc/checks.py:165:    out.append(chk("cuts.freeze", "D2", "freezedetect empty (no frame held 0.6 s or more)", not fr, f"{len(fr)} freezes", "0", json.dumps(fr)))
03-pipelines/qc/checks.py:168:    out.append(chk("rhythm.visual", "D2", "a visible change at least every 4 s", max(gaps, default=99) <= 4.0,
03-pipelines/qc/checks.py:171:    out.append(chk("cuts.repeat", "D2", "no repeated take (kept segments differ, one take per line)", sim <= 0.8 and not multi,
03-pipelines/qc/checks.py:193:            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (x != y)))
03-pipelines/qc/checks.py:231:                out.append(abs(c["s"] - o))
03-pipelines/qc/checks.py:240:        out.append({"s": int(h1) * 3600 + int(m1) * 60 + float(s1), "e": int(h2) * 3600 + int(m2) * 60 + float(s2), "text": body.strip()})
03-pipelines/qc/checks.py:253:        bad.append(f"{len(got)} blocks, expected {len(want)}")
03-pipelines/qc/checks.py:256:            bad.append({"got": g, "want": w})
03-pipelines/qc/checks.py:368:    out.append(chk("captions.wer", "D3", "word error rate against an independent re-transcription of the final audio", wer <= 0.02,
03-pipelines/qc/checks.py:373:    out.append(chk("captions.offset", "D3", "caption offset against re-timed words (median, p95)", med <= 0.08 and p95 <= 0.2,
03-pipelines/qc/checks.py:378:    out.append(chk("captions.onset", "D3", "independent onset check: cue start against the first voiced frame after a pause",
03-pipelines/qc/checks.py:383:    out.append(chk("captions.cues", "D3", "every cue has positive duration and increasing time", not bad_dur and not bad_order,
03-pipelines/qc/checks.py:388:    out.append(chk("captions.last_sentence", "D3", "last spoken sentence is captioned", tail == last_words, " ".join(tail), " ".join(last_words)))
03-pipelines/qc/checks.py:389:    out.append(vtt_check(vtt_text, cues))
03-pipelines/qc/checks.py:406:    out.append(safe_zone_check(frames, band))
03-pipelines/qc/checks.py:408:    out.append(chk("captions.lines", "D3", "at most two displayed lines", 0 < rows <= 2, f"max {rows} rows", "<= 2"))
03-pipelines/qc/checks.py:409:    out.append(contrast_check(frames))
03-pipelines/qc/checks.py:410:    out.append(overlap_frame_check(frames, arrival))
03-pipelines/qc/checks.py:412:    out.append(font_check(size, [f["bbox"][3] - f["bbox"][1] for f in frames if f.get("bbox") and f["rows"] == 1]))
03-pipelines/qc/checks.py:416:        reads.append({"i": c["i"], "want": c["text"], "got": got_t, "score": _fuzzy(got_t, c["text"])})
03-pipelines/qc/checks.py:418:        out.append(ocr_phrase_check(reads))
03-pipelines/qc/checks.py:460:            reads.append(txt)
03-pipelines/qc/checks.py:490:        out.append(chk("hook.first_frame", "D4", "first frame shows a face or a real object (Jev image judgment)", p_sub >= 0.5, f"p={p_sub:.2f}", ">= 0.5"))
03-pipelines/qc/checks.py:491:        out.append(chk("rules.ai_person", "D6", "rule 7: no AI avatar or AI-generated person on screen (Jev image judgment)", p_ai < 0.5, f"p={p_ai:.2f}", "< 0.5"))
03-pipelines/qc/checks.py:494:        out.append(chk("hook.first_frame", "D4", "first frame shows a face or a real object", False, why, "a person looks at the first frame", level="human"))
03-pipelines/qc/checks.py:495:        out.append(chk("rules.ai_person", "D6", "rule 7: no AI avatar or AI-generated person on screen", False, why, "a person looks at the cut", level="human"))
03-pipelines/qc/checks.py:511:    out.append(chk("hook.words", "D4", "on-screen hook of 7 words or fewer", n <= 7, n, "<= 7"))
03-pipelines/qc/checks.py:515:    out.append(chk("hook.visible", "D4", "hook on screen at 0.5 s and still at 1.5 s (OCR of the frames)", all(s >= 0.7 for s in sc.values()),
03-pipelines/qc/checks.py:517:    out.append(chk("hook.first_word", "D4", "first spoken word by 0.4 s", first_word_s <= 0.4, round(first_word_s, 3), "<= 0.4 s"))
03-pipelines/qc/checks.py:519:    out.append(chk("hook.day_label", "D4", "day label reads exactly DAY %02d (OCR, digits only)" % day, strict, " | ".join(reads_lab[:4]), f"DAY {day:02d}"))
03-pipelines/qc/checks.py:521:        out.append(chk("hook.day_label_loose", "D4", "the strict day-label read failed: look at the frame", False,
03-pipelines/qc/checks.py:525:    out.append(chk("ending.question", "D4", "the video ends on a real question (OCR of the last frame)", _fuzzy(end, question) >= 0.7 and question.endswith("?"),
03-pipelines/qc/checks.py:527:    out.append(no_begging_check({"speech": spoken, "hook": hook, "question": question, "last frame": end}))
03-pipelines/qc/checks.py:558:        (misheard if under > -34.0 else lost).append(item)
03-pipelines/qc/checks.py:578:            problems.append({"take": tid, "why": "take is not in inputs.json"})
03-pipelines/qc/checks.py:587:                problems.append({"take": tid, "word": w["w"], "s": w["s"], "why": "spoken, not on screen and not recorded as removed"})
03-pipelines/qc/checks.py:589:                problems.append({"take": tid, "word": w["w"], "s": w["s"], "why": "a negation left the cut"})
03-pipelines/qc/checks.py:591:                problems.append({"take": tid, "word": w["w"], "s": w["s"], "why": "a content word left the cut with no editor decision"})
03-pipelines/qc/checks.py:603:        out.append(chk("truth.removed_words", "D6", "every spoken word that is not on screen is recorded; none is a negation or an undecided content word",
03-pipelines/qc/checks.py:623:                hits.append(f"{sub}/{p.name}: imports {m.group(1)}")
03-pipelines/qc/checks.py:625:                hits.append(f"{sub}/{p.name}: names host {m.group(0)}")
03-pipelines/qc/checks.py:653:    out.append(chk("rules.other_business", "D6", "rule 4: Alex's other business never appears (name gate over text and frames; a person checks phone footage)",
03-pipelines/qc/checks.py:656:    out.append(chk("rules.consent", "D6", "rule 5: no client or tester material without written permission",
03-pipelines/qc/checks.py:660:    out.append(chk("rules.staged", "D6", "rule 9: nothing staged, nothing out of order",
03-pipelines/qc/checks.py:700:        out.append(chk("sensitive.excerpts", "D6", "the original-footage excerpts in the pack were scanned and masked like the final", False,
03-pipelines/qc/checks.py:703:        out.append(chk("sensitive.excerpts", "D6", "the original-footage excerpts in the pack were scanned (full size, OCR and Jev) with no residual hit",
03-pipelines/qc/checks.py:708:    out.append(chk("sensitive.human_tick", "D6", "person ticked 'I looked for anything private' (verified through the gate ledger)", ok,
03-pipelines/_lib/schema.py:77:            errs.append(f"posts.{k} is required: a post row cannot exist without a person's approval")
03-pipelines/_lib/schema.py:87:        errs.append("approvals.digest must be the full 64-hex SHA-256 digest")
03-pipelines/_lib/schema.py:260:            errs.append(f"unknown field {k!r} (use the `data` object for free-form detail)")
03-pipelines/_lib/schema.py:265:                errs.append(f"missing required field {name!r}")
03-pipelines/_lib/schema.py:268:            errs.append(f"field {name!r} must be {f.type}, got {type(v).__name__}")
03-pipelines/_lib/schema.py:271:            errs.append(f"field {name!r} must be one of {list(f.enum)}, got {v!r}")
03-pipelines/_lib/schema.py:273:            errs.append(f"field {name!r} must not be empty")
03-pipelines/qc/pixels.py:69:                out.append({"t": t, "text_px": int(text.sum()), "bbox": None, "rows": 0, "bg_lum_p95": None, "contrast": None,
03-pipelines/qc/pixels.py:85:            out.append({"t": t, "text_px": int(text.sum()), "bbox": bbox, "rows": row_groups(text),
03-pipelines/_lib/data.py:233:    def append(self, table: str, row: dict, *, rehearsal: bool = False,
03-pipelines/_lib/data.py:315:            return self.append(table, new, rehearsal=rehearsal, idempotency_key=idempotency_key)
03-pipelines/_lib/data.py:405:                    out.append(row)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"verify --run acceptance|clear_outputs|rmtree\\(.*acceptance|empty O|07-outputs/acceptance-01\" 03-pipelines/verify 03-pipelines/verify/tests README.md 01-plan -S | sed -n '1,260p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
01-plan/SPEC.md:50:| Where the examples live | `07-outputs/_examples/` | `07-outputs/acceptance-01/` | `07-outputs/acceptance-01/` (O). Audit evidence in `08-audit/acceptance-01/` (A). Nightly checks write `08-audit/verify/<date>/`. | One named run makes the evidence atomic and replayable. |
01-plan/SPEC.md:334:- Checks are code in `08-audit/checks/<ID>.py`. `engine verify <ID>` runs one and writes `08-audit/acceptance-01/checks/<ID>.json`. `engine verify --run acceptance-01 --all` writes `08-audit/acceptance-01/score.json` and `scorecard.md`. The runner starts from empty outputs, reports stale or missing files, writes a score even on failure, and returns nonzero on overall failure. Each row records ID, weight, command, input hashes, observed result, artefact paths, actor, UTC time and blocker.
01-plan/SPEC.md:342:O = `07-outputs/acceptance-01/`. A = `08-audit/acceptance-01/`.
03-pipelines/verify/astra.py:45:Paths: O = 07-outputs/acceptance-01 (the example outputs). A = 08-audit/acceptance-01. Other evidence: data/, data/_rehearsal/,
03-pipelines/verify/astra.py:128:    gone = runner.clear_outputs(root)
01-plan/RUBRIC.md:7:`O` = `07-outputs/acceptance-01`. `A` = `08-audit/acceptance-01`.
01-plan/RUBRIC.md:14:- `engine verify --run acceptance-01 --all` starts from empty outputs, runs every check, and writes `A/score.json` and `A/scorecard.md` (ID, weight, command, input hashes, observed result, artefact paths, actor, UTC time, blocker). It writes a score even on failure and exits nonzero unless the run passes.
03-pipelines/verify/ctx.py:4:  - paths: `ctx.root`, `ctx.O` (07-outputs/acceptance-01), `ctx.A` (08-audit/acceptance-01);
03-pipelines/verify/tests/test_verify.py:220:        self.put("07-outputs/acceptance-01/day01/a.txt", "alpha\n")
03-pipelines/verify/tests/test_verify.py:221:        self.put("07-outputs/acceptance-01/product/b.json", "{}\n")
03-pipelines/verify/tests/test_verify.py:232:        (self.root / "07-outputs/acceptance-01/day01/a.txt").write_text("alpha!\n", encoding="utf-8")
03-pipelines/verify/tests/test_verify.py:237:        (self.root / "07-outputs/acceptance-01/day01/a.txt").unlink()
03-pipelines/verify/tests/test_verify.py:244:        self.put("07-outputs/acceptance-01/day01/new.txt", "x\n")
03-pipelines/verify/tests/test_verify.py:263:        man = json.loads((self.root / "07-outputs/acceptance-01/manifest.json").read_text(encoding="utf-8"))
03-pipelines/verify/tests/test_verify.py:435:    def test_clear_outputs_deletes_only_verifier_outputs(self):
03-pipelines/verify/tests/test_verify.py:437:                    "07-outputs/acceptance-01/review.html", "07-outputs/acceptance-01/manifest.json"):
03-pipelines/verify/tests/test_verify.py:439:        keep = self.put("07-outputs/acceptance-01/day01/a.txt", "keep")
03-pipelines/verify/tests/test_verify.py:441:        gone = runner.clear_outputs(self.root)
03-pipelines/verify/cli.py:3:    engine verify --run acceptance-01 --all     the acceptance run: start from empty outputs, run every check, write
03-pipelines/verify/cli.py:143:        print("no score yet: run `engine verify --run acceptance-01 --all`")
01-plan/WORKLIST.json:47:      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/07-outputs/acceptance-01/intel/",
01-plan/WORKLIST.json:53:    "done_when": "`engine intel run` on 20 real watchlist creators writes at least 30 outliers, 100 typed hooks, 20 signals and 20 keywords, each with a source URL and rights_note; a planted outlier is found and a planted fake is not; `engine digest build` writes 07-outputs/acceptance-01/intel/digest.md and digest.html with 5 outliers, 5 signals, 5 keywords, 3 AEO changes and 10 ranked ideas; `engine links check` reports zero dead links; the digest card posts to #agent-inbox with a receipt. Paste counts and the link-check output.",
01-plan/WORKLIST.json:64:      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/07-outputs/acceptance-01/week/",
01-plan/WORKLIST.json:65:      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/07-outputs/acceptance-01/calendar.json",
01-plan/WORKLIST.json:66:      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/07-outputs/acceptance-01/calendar.html",
01-plan/WORKLIST.json:107:      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/07-outputs/acceptance-01/day01/",
01-plan/WORKLIST.json:115:    "done_when": "`engine cut run --day 01` on the rehearsal footage produces 07-outputs/acceptance-01/day01/v1/ with every file in the review pack and `qc.json` all green (1080x1920 H.264 yuv420p 30 fps, duration 20-45 s, WER 2% or less, caption offset median 80 ms or less and p95 200 ms or less, loudness -14 +/- 1 LUFS and true peak -1 dBTP or lower, zero unmasked sensitive hits); seeded tests are caught (lost negation, planted secret frame, planted product name); a change request gives v2 in 10 minutes or less with v1 intact and the v1 approval failing on v2; a render killed mid-job replays to one canonical file; a slow human can find proof shot, rights line and captions from review.html in 90 s or less. Paste qc.json and the seeded-test output.",
01-plan/WORKLIST.json:126:      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/07-outputs/acceptance-01/stills/",
01-plan/WORKLIST.json:132:    "done_when": "07-outputs/acceptance-01/stills/ holds slide-01..06.png at 1080x1350 and cover-01..03.png at 1080x1920 with alt.json; `engine stills check` passes (30 words or fewer per slide, text 40 px or more, slide 1 headline 9 words or fewer, last slide a question, title inside the centre zone); Jev reads each cover title back exactly at 180x320 and as a 160 px thumbnail; one generative b-roll clip exists in assets/generated/ with a manifest entry holding job ID, model, credits and prompt, the `generate cost` output logged before the job, and a Jev frame check finding no person or UI. Paste the check output and the ledger row.",
01-plan/WORKLIST.json:143:      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/07-outputs/acceptance-01/product/",
01-plan/WORKLIST.json:147:    "done_when": "07-outputs/acceptance-01/product/ holds film-16x9.mp4 (45-75 s), vertical-9x16.mp4 (15-30 s), a 1:1 render, scenes.json, fidelity.md (at least three product states, each behaviour mapped to a capture, build ID and action receipt), claims.md and v2/; `engine product check` passes container and loudness checks, shows the on-screen label \"simplified\", confirms unaffected scenes in v2 are frame-identical to v1, and a planted name or price fails QC while the approved flags are false; Jev finds every fidelity pair consistent. Paste the check output.",
01-plan/WORKLIST.json:160:      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/07-outputs/acceptance-01/aeo/",
01-plan/WORKLIST.json:161:      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/07-outputs/acceptance-01/email/",
01-plan/WORKLIST.json:196:      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/07-outputs/acceptance-01/learning/",
01-plan/WORKLIST.json:223:    "goal": "Write the check code for every rubric row and hard gate, `engine verify` and `engine verify --run acceptance-01 --all` (score.json, scorecard.md; starts from empty outputs; nonzero on failure), the nightly verify command, the decisions log of human records, and the offline review index linking every example output by relative path and SHA-256. Then run the escalation order: Sol reviews every check (CODE gate), Astra scores the evidence independently, and if the first review is not clean run the parallel four-reviewer audit once. Also record the open items that wait on a person.",
01-plan/WORKLIST.json:234:      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/07-outputs/acceptance-01/review.html",
01-plan/WORKLIST.json:235:      "/Users/zero-suminc./projects/zs-agent-business/marketing-engine/07-outputs/acceptance-01/manifest.json"
01-plan/WORKLIST.json:238:    "done_when": "`engine verify --run acceptance-01 --all` starts from empty outputs, writes 08-audit/acceptance-01/score.json and scorecard.md with one row per rubric ID and HG1-HG9, and exits 0 only at 98 or more with every hard gate green; a changed check with no Sol review record scores 0 (planted test); Astra's evidence-based scorecard is within 2 points of the code score with every difference explained; 07-outputs/acceptance-01/review.html opens offline and every link resolves by relative path and SHA-256; decisions.jsonl lists each human record still outstanding. Paste score.json totals, the failed rows if any, and the Astra comparison.",
03-pipelines/verify/runner.py:52:def clear_outputs(root: Path) -> list[str]:
03-pipelines/verify/runner.py:199:            cleared = clear_outputs(root)
01-plan/spec-astra.md:172:The builder must supply a single run called `acceptance-01`. Below, **O** means `07-outputs/acceptance-01/` and **A** means `08-audit/acceptance-01/`. These paths describe required *future* examples. The two clips already in `00-research/video-tests/` prove individual steps. Neither qualifies as the Day 1 edit or sales film.
01-plan/spec-astra.md:198:From the engine root run `03-pipelines/me verify --run acceptance-01 --check R01` for a single row, replacing the ID as shown. Run `03-pipelines/me verify --run acceptance-01 --all` for the full score. Each row below is binary. A pass awards its weight, a failure or missing item awards zero. **R01–R13 are mandatory and sum to 98. R14–R15 are one point each.** Overall pass requires at least 98, all mandatory rows and no unresolved hard-rule violation. The verifier must independently parse the evidence and return nonzero on overall failure. A green flag saved in a manifest is insufficient.
01-plan/spec-astra.md:222:ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate:format=duration -of json 07-outputs/acceptance-01/day01/master.mp4
01-plan/spec-astra.md:223:ffmpeg -v error -xerror -i 07-outputs/acceptance-01/sales/film.mp4 -f null -
01-plan/spec-astra.md:224:jq -e 'length == 8' 07-outputs/acceptance-01/week/scripts.json
01-plan/spec-astra.md:225:jq -e '([.[].date] | unique | length) == 66' 07-outputs/acceptance-01/calendar.json
01-plan/spec-astra.md:226:03-pipelines/me verify --run acceptance-01 --all
03-pipelines/verify/daylib.py:8:DAY = "07-outputs/acceptance-01/day01"
03-pipelines/verify/tests/test_verify.py:220:        self.put("07-outputs/acceptance-01/day01/a.txt", "alpha\n")
03-pipelines/verify/tests/test_verify.py:221:        self.put("07-outputs/acceptance-01/product/b.json", "{}\n")
03-pipelines/verify/tests/test_verify.py:232:        (self.root / "07-outputs/acceptance-01/day01/a.txt").write_text("alpha!\n", encoding="utf-8")
03-pipelines/verify/tests/test_verify.py:237:        (self.root / "07-outputs/acceptance-01/day01/a.txt").unlink()
03-pipelines/verify/tests/test_verify.py:244:        self.put("07-outputs/acceptance-01/day01/new.txt", "x\n")
03-pipelines/verify/tests/test_verify.py:263:        man = json.loads((self.root / "07-outputs/acceptance-01/manifest.json").read_text(encoding="utf-8"))
03-pipelines/verify/tests/test_verify.py:435:    def test_clear_outputs_deletes_only_verifier_outputs(self):
03-pipelines/verify/tests/test_verify.py:437:                    "07-outputs/acceptance-01/review.html", "07-outputs/acceptance-01/manifest.json"):
03-pipelines/verify/tests/test_verify.py:439:        keep = self.put("07-outputs/acceptance-01/day01/a.txt", "keep")
03-pipelines/verify/tests/test_verify.py:441:        gone = runner.clear_outputs(self.root)
03-pipelines/verify/PIPELINE.md:10:    bin/engine verify --run acceptance-01 --all      the acceptance run (starts from empty outputs)
03-pipelines/verify/PIPELINE.md:40:`bin/engine verify --run acceptance-01 --all` writes `A/score.json` and `A/scorecard.md` with one row per rubric ID and HG1 to HG9, and

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 03-pipelines/verify/tests/test_verify.py | sed -n '1,380p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""engine verify: rubric parse, score arithmetic, the CODE gate (a changed check scores 0), the review index, human records
     2	(forged replies are refused), the findings parse and the Astra comparison and staleness."""
     3	from __future__ import annotations
     4	
     5	import json
     6	import shutil
     7	import tempfile
     8	import unittest
     9	from pathlib import Path
    10	
    11	from _lib.hashing import sha256_file
    12	from _lib.tests.helpers import REAL_ROOT
    13	from verify import astra, codegate, decisions, findings, index, runner, vrubric
    14	from verify import ctx as ctxmod
    15	
    16	HEAD = "OpenAI Codex v0\n--------\nmodel: gpt-6.1-sol\nsandbox: read-only\n--------\nuser\nthe prompt\n"
    17	
    18	
    19	def mkrow(i, w=1, kind="row"):
    20	    return vrubric.Row(i, w, kind, i[0], "CMD", "A/x", "t")
    21	
    22	
    23	def rec(passed=True, points=0, **kw):
    24	    d = {"passed": passed, "points": points, "status": "pass" if passed else "fail", "blocker": None}
    25	    d.update(kw)
    26	    return d
    27	
    28	
    29	class Tmp(unittest.TestCase):
    30	    def setUp(self):
    31	        self._t = tempfile.TemporaryDirectory(prefix="verify-test-")
    32	        self.addCleanup(self._t.cleanup)
    33	        self.root = Path(self._t.name).resolve()
    34	
    35	    def put(self, rel, text):
    36	        p = self.root / rel
    37	        p.parent.mkdir(parents=True, exist_ok=True)
    38	        p.write_text(text, encoding="utf-8")
    39	        return p
    40	
    41	
    42	class RubricTests(unittest.TestCase):
    43	    def test_real_rubric_is_100_points_and_nine_gates(self):
    44	        rows = vrubric.load(REAL_ROOT)
    45	        self.assertEqual(sum(r.weight for r in rows if r.kind == "row"), 100)
    46	        self.assertEqual([r.id for r in rows if r.kind == "gate"], [f"HG{n}" for n in range(1, 10)])
    47	        self.assertEqual(vrubric.by_id(rows)["I4"].weight, 2)
    48	
    49	    def test_a_dropped_row_is_refused(self):
    50	        t = (REAL_ROOT / "01-plan" / "RUBRIC.md").read_text(encoding="utf-8")
    51	        lines = [ln for ln in t.splitlines() if not ln.startswith("| H1 |")]
    52	        d = Path(tempfile.mkdtemp(prefix="rub-"))
    53	        self.addCleanup(shutil.rmtree, d, True)
    54	        (d / "01-plan").mkdir()
    55	        (d / "01-plan" / "RUBRIC.md").write_text("\n".join(lines), encoding="utf-8")
    56	        with self.assertRaises(vrubric.RubricError):
    57	            vrubric.load(d)
    58	
    59	    def test_a_missing_gate_is_refused(self):
    60	        t = (REAL_ROOT / "01-plan" / "RUBRIC.md").read_text(encoding="utf-8")
    61	        lines = [ln for ln in t.splitlines() if not ln.startswith("| HG9 |")]
    62	        d = Path(tempfile.mkdtemp(prefix="rub-"))
    63	        self.addCleanup(shutil.rmtree, d, True)
    64	        (d / "01-plan").mkdir()
    65	        (d / "01-plan" / "RUBRIC.md").write_text("\n".join(lines), encoding="utf-8")
    66	        with self.assertRaises(vrubric.RubricError):
    67	            vrubric.load(d)
    68	
    69	
    70	class ScoreTests(unittest.TestCase):
    71	    def setUp(self):
    72	        self.rows = [mkrow(f"A{n}", 49) for n in (1, 2)] + [mkrow("B1", 2)] + [mkrow(f"HG{n}", 0, "gate") for n in (1, 2)]
    73	        self.ok = {r.id: rec(True, r.weight) for r in self.rows}
    74	        self.nofind = {"open_block": []}
    75	
    76	    def test_all_green_passes(self):
    77	        s = runner.score(self.rows, self.ok, self.nofind)
    78	        self.assertEqual((s["earned"], s["pass"], s["gates_green"]), (100, True, 2))
    79	
    80	    def test_97_fails_even_with_gates_green(self):
    81	        recs = dict(self.ok, B1=rec(False, 0), A1=rec(True, 48))
    82	        s = runner.score(self.rows, recs, self.nofind)
    83	        self.assertEqual(s["earned"], 97)
    84	        self.assertFalse(s["pass"])
    85	
    86	    def test_98_passes_at_the_mark(self):
    87	        recs = dict(self.ok, B1=rec(False, 0))
    88	        self.assertTrue(runner.score(self.rows, recs, self.nofind)["pass"])      # 98
    89	
    90	    def test_a_red_gate_fails_a_perfect_score(self):
    91	        recs = dict(self.ok, HG2=rec(False, 0))
    92	        s = runner.score(self.rows, recs, self.nofind)
    93	        self.assertEqual(s["earned"], 100)
    94	        self.assertFalse(s["pass"])
    95	        self.assertEqual(s["gates_green"], 1)
    96	
    97	    def test_an_open_block_fails_a_perfect_score(self):
    98	        self.assertFalse(runner.score(self.rows, self.ok, {"open_block": ["P11R-B1"]})["pass"])
    99	
   100	    def test_a_row_that_did_not_run_is_not_a_pass(self):
   101	        recs = {k: v for k, v in self.ok.items() if k != "B1"}
   102	        self.assertFalse(runner.score(self.rows, recs, self.nofind)["pass"])
   103	
   104	    def test_waiting_is_zero_and_listed(self):
   105	        recs = dict(self.ok, B1=rec(False, 0, status="waiting"))
   106	        s = runner.score(self.rows, recs, self.nofind)
   107	        self.assertEqual(s["waiting_on_person"], ["B1"])
   108	        self.assertEqual(s["earned"], 98)
   109	
   110	    def test_scorecard_has_one_row_per_id(self):
   111	        doc = {"totals": runner.score(self.rows, self.ok, self.nofind), "run_id": "r", "finished_at": "t", "root": "/x", "rubric_sha256": "0" * 64}
   112	        for r in self.rows:
   113	            self.ok[r.id].update({"code_gate": {"ok": True, "reason": "", "check_sha256": "a" * 64}, "command": "c", "check_file": "f.py", "seconds": 0, "actor": "a",
   114	                                  "checked_at": "t", "inputs": {}, "inputs_sha256": "0" * 64, "artefacts": [], "commands": [], "observed": "o"})
   115	        md = runner.scorecard_md(doc, self.rows, self.ok)
   116	        for r in self.rows:
   117	            self.assertEqual(md.count(f"| {r.id} |"), 1)
   118	
   119	
   120	class CodeGateTests(Tmp):
   121	    """The planted test: a changed check with no Sol review record scores 0."""
   122	
   123	    def review(self, rid="Z1", body="print(1)\n", verdict="clean", header=HEAD, model_out=None):
   124	        rel = f"08-audit/checks/{rid}.py"
   125	        self.put(rel, body)
   126	        sha = sha256_file(self.root / rel)
   127	        out = model_out if model_out is not None else f"codex\nNo findings. {codegate.token(rel, sha)}\n"
   128	        self.put(f"08-audit/checks/reviews/transcripts/{rid}.md", header + out)
   129	        codegate.write_record(self.root, rid, rel, transcript_rel=f"08-audit/checks/reviews/transcripts/{rid}.md", verdict=verdict)
   130	        return rel
   131	
   132	    def test_a_reviewed_check_is_accepted(self):
   133	        rel = self.review()
   134	        self.assertTrue(codegate.check_record(self.root, "Z1", rel).ok)
   135	
   136	    def test_no_record_scores_zero(self):
   137	        rel = "08-audit/checks/Z2.py"
   138	        self.put(rel, "x=1\n")
   139	        v = codegate.check_record(self.root, "Z2", rel)
   140	        self.assertFalse(v.ok)
   141	        self.assertIn("no Sol review record", v.reason)
   142	
   143	    def test_one_changed_byte_voids_the_record(self):
   144	        rel = self.review()
   145	        (self.root / rel).write_text("print(2)\n", encoding="utf-8")
   146	        v = codegate.check_record(self.root, "Z1", rel)
   147	        self.assertFalse(v.ok)
   148	        self.assertIn("changed since its Sol review", v.reason)
   149	
   150	    def test_token_only_in_the_prompt_does_not_count(self):
   151	        rel = "08-audit/checks/Z3.py"
   152	        self.put(rel, "x=3\n")
   153	        sha = sha256_file(self.root / rel)
   154	        # the prompt echo holds the token; the model's own output does not
   155	        self.put("08-audit/checks/reviews/transcripts/Z3.md", HEAD.replace("the prompt", f"print {codegate.token(rel, sha)}") + "codex\nlooks fine\n")
   156	        codegate.write_record(self.root, "Z3", rel, transcript_rel="08-audit/checks/reviews/transcripts/Z3.md", verdict="clean")
   157	        self.assertFalse(codegate.check_record(self.root, "Z3", rel).ok)
   158	
   159	    def test_a_transcript_that_changed_voids_the_record(self):
   160	        rel = self.review()
   161	        t = self.root / "08-audit/checks/reviews/transcripts/Z1.md"
   162	        t.write_text(t.read_text(encoding="utf-8") + "extra\n", encoding="utf-8")
   163	        self.assertFalse(codegate.check_record(self.root, "Z1", rel).ok)
   164	
   165	    def test_other_model_or_writable_sandbox_is_refused(self):
   166	        rel = self.review(rid="Z4", header=HEAD.replace("gpt-6.1-sol", "gpt-6-luna"))
   167	        self.assertFalse(codegate.check_record(self.root, "Z4", rel).ok)
   168	        rel = self.review(rid="Z5", header=HEAD.replace("read-only", "workspace-write"))
   169	        self.assertFalse(codegate.check_record(self.root, "Z5", rel).ok)
   170	
   171	    def test_fixed_after_escalation_needs_closed_findings(self):
   172	        rel = self.review(rid="Z6", verdict="fixed-after-escalation", model_out="codex\nBLOCK x\n")
   173	        v = codegate.check_record(self.root, "Z6", rel)
   174	        self.assertFalse(v.ok)                                  # lists no findings
   175	        sha = sha256_file(self.root / rel)
   176	        self.put("08-audit/findings.jsonl", json.dumps({"id": "F1", "status": "open", "severity": "BLOCK"}) + "\n")
   177	        codegate.write_record(self.root, "Z6", rel, transcript_rel="08-audit/checks/reviews/transcripts/Z6.md", verdict="fixed-after-escalation", closed_findings=["F1"])
   178	        self.assertFalse(codegate.check_record(self.root, "Z6", rel).ok)          # F1 still open
   179	        self.put("08-audit/findings.jsonl", json.dumps({"id": "F1", "status": "fixed", "severity": "BLOCK"}) + "\n")
   180	        self.assertTrue(codegate.check_record(self.root, "Z6", rel).ok)
   181	
   182	    def test_run_check_scores_zero_for_a_changed_check_and_full_points_when_reviewed(self):
   183	        rel = self.review(rid="Z7", body="def run(ctx):\n    return ctx.passed('fine')\n")
   184	        self.put("03-pipelines/verify/core.py", "x = 1\n")
   185	        self.put("01-plan/RUBRIC.md", "# r\n")
   186	        tr = "08-audit/checks/reviews/transcripts/core.md"
   187	        files = {k: sha256_file(self.root / k) for k in codegate.core_members(self.root)}
   188	        self.put(tr, HEAD + "codex\n" + "\n".join(codegate.token(k, v) for k, v in files.items()) + "\n")
   189	        codegate.write_core_record(self.root, transcript_rel=tr, verdict="clean")
   190	        core = codegate.check_core(self.root)
   191	        self.assertTrue(core.ok, core.reason)
   192	        sh = ctxmod.Shared(self.root, "t1")
   193	        try:
   194	            row = mkrow("Z7", 5)
   195	            r1 = runner.run_check(sh, row, core_ok=core.ok, core_reason=core.reason, started="0")
   196	            self.assertEqual((r1["passed"], r1["points"]), (True, 5))
   197	            (self.root / rel).write_text("def run(ctx):\n    return ctx.passed('changed')\n", encoding="utf-8")
   198	            r2 = runner.run_check(sh, row, core_ok=core.ok, core_reason=core.reason, started="0")
   199	            self.assertEqual((r2["passed"], r2["points"]), (False, 0))
   200	            self.assertTrue(r2["would_pass_without_code_gate"])
   201	            self.assertIn("CODE gate", r2["blocker"])
   202	        finally:
   203	            sh.close()
   204	
   205	    def test_a_changed_core_file_voids_the_core_record(self):
   206	        self.put("03-pipelines/verify/core.py", "x = 1\n")
   207	        self.put("01-plan/RUBRIC.md", "# r\n")
   208	        files = {k: sha256_file(self.root / k) for k in codegate.core_members(self.root)}
   209	        tr = "08-audit/checks/reviews/transcripts/core.md"
   210	        self.put(tr, HEAD + "codex\n" + "\n".join(codegate.token(k, v) for k, v in files.items()) + "\n")
   211	        codegate.write_core_record(self.root, transcript_rel=tr, verdict="clean")
   212	        self.assertTrue(codegate.check_core(self.root).ok)
   213	        (self.root / "01-plan/RUBRIC.md").write_text("# r edited\n", encoding="utf-8")
   214	        self.assertFalse(codegate.check_core(self.root).ok)
   215	
   216	
   217	class IndexTests(Tmp):
   218	    def setUp(self):
   219	        super().setUp()
   220	        self.put("07-outputs/acceptance-01/day01/a.txt", "alpha\n")
   221	        self.put("07-outputs/acceptance-01/product/b.json", "{}\n")
   222	
   223	    def test_every_link_resolves_and_hashes(self):
   224	        res = index.build(self.root, phase=1)
   225	        self.assertTrue(res["ok"], res)
   226	        self.assertEqual(res["links"], res["hash_ok"])
   227	        self.assertGreaterEqual(res["links"], 2)
   228	        self.assertEqual(res["external"], [])
   229	
   230	    def test_a_changed_file_fails_the_check(self):
   231	        index.build(self.root, phase=1)
   232	        (self.root / "07-outputs/acceptance-01/day01/a.txt").write_text("alpha!\n", encoding="utf-8")
   233	        self.assertFalse(index.check(self.root)["ok"])
   234	
   235	    def test_a_deleted_file_fails_the_check(self):
   236	        index.build(self.root, phase=1)
   237	        (self.root / "07-outputs/acceptance-01/day01/a.txt").unlink()
   238	        res = index.check(self.root)
   239	        self.assertFalse(res["ok"])
   240	        self.assertTrue(any("no such file" in b for b in res["bad"]))
   241	
   242	    def test_a_new_unlisted_file_fails_the_check(self):
   243	        index.build(self.root, phase=1)
   244	        self.put("07-outputs/acceptance-01/day01/new.txt", "x\n")
   245	        self.assertFalse(index.check(self.root)["ok"])
   246	
   247	    def test_digest_moves_with_one_byte_and_not_with_order(self):
   248	        e = [{"path": "a", "sha256": "0" * 64}, {"path": "b", "sha256": "1" * 64}]
   249	        e2 = [{"path": "a", "sha256": "0" * 64}, {"path": "b", "sha256": "1" * 63 + "2"}]
   250	        self.assertNotEqual(index.o_digest(e), index.o_digest(e2))
   251	        self.assertEqual(index.o_digest(e), index.o_digest(list(reversed(e))))
   252	
   253	    def test_the_index_files_are_not_part_of_the_digest(self):
   254	        d1 = index.digest_of_outputs(self.root)
   255	        index.build(self.root, phase=1)
   256	        self.assertEqual(d1, index.digest_of_outputs(self.root))
   257	
   258	    def test_evidence_links_resolve_by_relative_path(self):
   259	        self.put("08-audit/findings.jsonl", "{}\n")
   260	        self.put("08-audit/acceptance-01/scorecard.md", "# s\n")
   261	        res = index.build(self.root, phase=2)
   262	        self.assertTrue(res["ok"], res)
   263	        man = json.loads((self.root / "07-outputs/acceptance-01/manifest.json").read_text(encoding="utf-8"))
   264	        self.assertTrue(any(e["path"].startswith("../../08-audit") for e in man["evidence"]))
   265	
   266	
   267	class DecisionTests(Tmp):
   268	    CH, TH = "C0CGC45FS2E", "100.1"
   269	
   270	    def setUp(self):
   271	        super().setUp()
   272	        self.put("05-brand/people.json", (REAL_ROOT / "05-brand" / "people.json").read_text(encoding="utf-8"))
   273	        self.put("08-audit/findings.jsonl", "{}\n")
   274	        spec = next(r for r in decisions.RECORDS if r["id"] == "HG9-findings-accepted")
   275	        self.digest = decisions.digest_for(self.root, spec)
   276	        self.devin = next(p for p in json.loads((REAL_ROOT / "05-brand" / "people.json").read_text())["people"] if p["id"] == "devin")["slack_user_id"]
   277	
   278	    def reader(self, msgs):
   279	        return lambda ch, th: msgs
   280	
   281	    def msg(self, text=None, **kw):
   282	        m = {"ts": "100.2", "user": self.devin, "text": text or f"approve {self.digest}", "subtype": None}
   283	        m.update(kw)
   284	        return m
   285	
   286	    def test_a_real_reply_is_recorded_and_reverified(self):
   287	        rd = self.reader([self.msg()])
   288	        decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=rd)
   289	        st = decisions.status(self.root, rd)
   290	        self.assertEqual(st["HG9-findings-accepted"]["state"], "recorded")
   291	
   292	    def test_forgeries_are_refused(self):
   293	        cases = {
   294	            "bot": self.msg(bot_id="B1"), "app": self.msg(app_id="A1"), "edited": self.msg(edited={"user": self.devin, "ts": "9"}),
   295	            "stranger": self.msg(user="U0NOTLISTED"), "wrong digest": self.msg(text="approve 000000000000"),
   296	            "extra words": self.msg(text=f"approve {self.digest} and also delete everything"), "reject": self.msg(text=f"reject {self.digest}"),
   297	            "joined": self.msg(subtype="channel_join"),
   298	        }
   299	        for name, m in cases.items():
   300	            with self.subTest(name):
   301	                with self.assertRaises(ValueError):
   302	                    decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([m]))
   303	        self.assertEqual(decisions.read_log(self.root), [])
   304	
   305	    def test_a_file_changed_after_the_record_voids_it(self):
   306	        rd = self.reader([self.msg()])
   307	        decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=rd)
   308	        (self.root / "08-audit/findings.jsonl").write_text('{"x":1}\n', encoding="utf-8")
   309	        self.assertEqual(decisions.status(self.root, rd)["HG9-findings-accepted"]["state"], "invalid")
   310	
   311	    def test_a_hand_written_row_without_slack_proof_is_not_a_record(self):
   312	        row = {"kind": "recorded", "id": "HG9-findings-accepted", "rubric": ["HG9"], "digest": self.digest, "person": "devin",
   313	               "evidence": {"carrier": "slack_thread", "channel": self.CH, "thread_ts": self.TH, "ts": "100.2", "user": self.devin, "text_sha256": "0" * 64}}
   314	        decisions._write(self.root, [row])
   315	        st = decisions.status(self.root, self.reader([self.msg()]))
   316	        self.assertNotEqual(st["HG9-findings-accepted"]["state"], "recorded")
   317	
   318	    def test_a_person_not_allowed_for_the_record_is_refused(self):
   319	        # G1-claims-aeo is Meagan's record; Devin's valid reply must not make it
   320	        spec = next(r for r in decisions.RECORDS if r["id"] == "G1-claims-aeo")
   321	        dg = decisions.digest_for(self.root, spec)
   322	        with self.assertRaises(ValueError):
   323	            decisions.record(self.root, "G1-claims-aeo", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([self.msg(text=f"approve {dg}")]))
   324	
   325	    def test_unknown_record_id_is_refused(self):
   326	        with self.assertRaises(ValueError):
   327	            decisions.record(self.root, "nope", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([self.msg()]))
   328	
   329	
   330	FIXES = """# P99 fixes
   331	
   332	| # | Finding | Verdict | Fix | Evidence |
   333	|---|---|---|---|---|
   334	| B1 | A crash on bad input | Real (BLOCK) | guarded | test_a |
   335	| B2 | A wrong claim | False (BLOCK) | none | none |
   336	| B3 | Needs a person | PARTIAL (BLOCK) | code done | row C1 |
   337	| W1 | Escaped \\| pipe in cell | Real (WARN) | fixed | t |
   338	"""
   339	
   340	
   341	class FindingsTests(Tmp):
   342	    def test_parse_fixes_reads_severity_and_status(self):
   343	        rows = {r["id"]: r for r in findings.parse_fixes(FIXES, "P99")}
   344	        self.assertEqual(rows["P99-B1"]["severity"], "BLOCK")
   345	        self.assertEqual(rows["P99-B1"]["status"], "fixed")
   346	        self.assertEqual(rows["P99-B2"]["status"], "false")
   347	        self.assertEqual(rows["P99-B3"]["status"], "partial")
   348	        self.assertEqual(rows["P99-W1"]["severity"], "WARN")
   349	        self.assertIn("|", rows["P99-W1"]["title"])
   350	
   351	    def test_open_and_partial_blocks_are_the_ones_that_fail_the_gate(self):
   352	        rows = [{"id": "a", "severity": "BLOCK", "status": "open"}, {"id": "b", "severity": "BLOCK", "status": "partial"},
   353	                {"id": "c", "severity": "BLOCK", "status": "tracked"}, {"id": "d", "severity": "BLOCK", "status": "fixed"},
   354	                {"id": "e", "severity": "WARN", "status": "open"}]
   355	        s = findings.summary(rows)
   356	        self.assertEqual(sorted(s["open_block"]), ["a", "b"])
   357	        self.assertEqual(s["tracked_block"], ["c"])
   358	
   359	    def test_a_later_row_supersedes_an_earlier_one(self):
   360	        rows = [{"id": "a", "severity": "BLOCK", "status": "open"}, {"id": "a", "severity": "BLOCK", "status": "closed-after-escalation"}]
   361	        self.assertEqual(findings.summary(rows)["open_block"], [])
   362	
   363	    def test_review_row_needs_model_sandbox_exit_and_answer(self):
   364	        self.put("08-audit/reviews/P50-sol.md", HEAD + "codex\n- WARN [a.py:1](x): thing\ntokens used\n")
   365	        self.put("08-audit/reviews/P50-sol.exit", "0\n")
   366	        self.assertTrue(findings.review_row(self.root, "P50")["complete"])
   367	        self.put("08-audit/reviews/P51-sol.md", HEAD + "codex\n- WARN [a.py:1](x): thing\ntokens used\n")
   368	        self.assertFalse(findings.review_row(self.root, "P51")["complete"])          # no exit file
   369	        self.put("08-audit/reviews/P52-sol.md", HEAD.replace("gpt-6.1-sol", "gpt-6-luna") + "codex\ntokens used\n")
   370	        self.put("08-audit/reviews/P52-sol.exit", "0\n")
   371	        self.assertFalse(findings.review_row(self.root, "P52")["complete"])          # wrong model
   372	
   373	    def test_rerun_bullets_become_open_findings(self):
   374	        self.put(findings.RERUNS["P11"], HEAD + "codex\ntokens used\n12\n\n- BLOCK [a.py:1](x): bad\n- WARN [b.py:2](y): meh\n")
   375	        rows = findings.parse_rerun(self.root, "P11")
   376	        self.assertEqual([(r["id"], r["status"]) for r in rows], [("P11R-B1", "open"), ("P11R-W1", "open")])
   377	
   378	    def test_tracked_blocks_name_real_rubric_rows(self):
   379	        ids = {r.id for r in vrubric.load(REAL_ROOT)}
   380	        for k, v in findings.TRACKED.items():

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 03-pipelines/_lib/builtin_cli.py | sed -n '1,80p'; nl -ba 03-pipelines/_lib/atomic.py | sed -n '1,180p'; nl -ba 03-pipelines/_lib/paths.py | sed -n '1,180p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""Built-in `engine` subcommands: db, data, manifest, models, assets, budget, scan, pipelines, test.
     2	
     3	Every command prints JSON (or plain lines for `pipelines list` and `test`) and returns an exit code:
     4	0 good, 1 a check failed, 2 bad input.
     5	"""
     6	from __future__ import annotations
     7	
     8	import argparse
     9	import ast
    10	import json
    11	import sys
    12	import unittest
    13	from pathlib import Path
    14	
    15	from . import assets as assets_mod
    16	from . import budget as budget_mod
    17	from . import db as db_mod
    18	from . import manifest as manifest_mod
    19	from . import models as models_mod
    20	from . import paths, runlog, schema, secrets_scan
    21	from .atomic import atomic_write_json
    22	from .data import Store
    23	from .schema import ValidationError
    24	
    25	BUILTIN_NAMES = ("db", "data", "manifest", "models", "assets", "budget", "scan", "pipelines", "test")
    26	
    27	
    28	def _out(obj) -> None:
    29	    print(json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=False, default=str))
    30	
    31	
    32	def _store() -> Store:
    33	    return Store()
    34	
    35	
    36	# ---- db ----------------------------------------------------------------------------------------
    37	def _db_rebuild(a) -> int:
    38	    st = _store()
    39	    st.ensure_files()
    40	    rep = db_mod.rebuild(st)
    41	    eq, diffs = db_mod.verify(st)
    42	    rep["counts_equal"] = eq
    43	    rep["differences"] = diffs
    44	    rep["rows_live"] = sum(t["live"] for t in rep["tables"].values())
    45	    rep["rows_rehearsal"] = sum(t["rehearsal"] for t in rep["tables"].values())
    46	    if a.quiet:
    47	        rep.pop("tables")
    48	    _out(rep)
    49	    return 0 if eq else 1
    50	
    51	
    52	def _db_verify(a) -> int:
    53	    eq, diffs = db_mod.verify(_store())
    54	    _out({"counts_equal": eq, "differences": diffs, "jsonl": db_mod.jsonl_counts(_store())})
    55	    return 0 if eq else 1
    56	
    57	
    58	def _db_schema(a) -> int:
    59	    doc = schema.schema_document()
    60	    out = _store().dir / "schema.json"
    61	    atomic_write_json(out, doc)
    62	    _out({"written": str(out), "tables": len(doc["tables"])})
    63	    return 0
    64	
    65	
    66	def _db_scan(a) -> int:
    67	    st = _store()
    68	    reps = []
    69	    for t in schema.TABLE_NAMES:
    70	        for flag in (False, True):
    71	            r = st.scan(t, rehearsal=flag)
    72	            if st.table_path(t, flag).exists():
    73	                reps.append({"table": t, "rehearsal": flag, "rows": r.rows, "bad_lines": r.bad_lines,
    74	                             "torn_tail": r.torn_tail, "ok": r.ok})
    75	    bad = [r for r in reps if not r["ok"]]
    76	    _out({"files": len(reps), "problems": bad, "audit_chain": st.verify_audit_chain()[1]})
    77	    return 1 if bad else 0
    78	
    79	
    80	def _db_repair(a) -> int:
     1	"""Staged writes: write to a temp file in the same folder, fsync, then rename (SPEC 4.4)."""
     2	from __future__ import annotations
     3	
     4	import json
     5	import os
     6	import tempfile
     7	from pathlib import Path
     8	from typing import Any, Callable
     9	
    10	from .hashing import sha256_file
    11	
    12	
    13	class VerifyError(Exception):
    14	    """A staged file failed its decode or checksum check; the destination is untouched."""
    15	
    16	
    17	def fsync_dir(directory: Path) -> None:
    18	    try:
    19	        fd = os.open(directory, os.O_RDONLY)
    20	    except OSError:
    21	        return
    22	    try:
    23	        os.fsync(fd)
    24	    except OSError:
    25	        pass
    26	    finally:
    27	        os.close(fd)
    28	
    29	
    30	def atomic_write_bytes(path: str | Path, data: bytes) -> Path:
    31	    dest = Path(path)
    32	    dest.parent.mkdir(parents=True, exist_ok=True)
    33	    fd, tmp = tempfile.mkstemp(prefix=f".{dest.name}.", suffix=".tmp", dir=dest.parent)
    34	    try:
    35	        with os.fdopen(fd, "wb") as f:
    36	            f.write(data)
    37	            f.flush()
    38	            os.fsync(f.fileno())
    39	        os.replace(tmp, dest)
    40	    except BaseException:
    41	        try:
    42	            os.unlink(tmp)
    43	        except FileNotFoundError:
    44	            pass
    45	        raise
    46	    fsync_dir(dest.parent)
    47	    return dest
    48	
    49	
    50	def atomic_write_text(path: str | Path, text: str) -> Path:
    51	    return atomic_write_bytes(path, text.encode("utf-8"))
    52	
    53	
    54	def atomic_write_json(path: str | Path, obj: Any, *, indent: int = 2) -> Path:
    55	    text = json.dumps(obj, indent=indent, sort_keys=True, ensure_ascii=False) + "\n"
    56	    return atomic_write_text(path, text)
    57	
    58	
    59	def publish(staged: str | Path, dest: str | Path, *, expect_sha256: str | None = None,
    60	            decode: Callable[[Path], None] | None = None) -> Path:
    61	    """Move a staged file into place only after checksum and decode checks pass.
    62	
    63	    `decode` raises on a bad file (for example an ffprobe call). On failure the staged file is
    64	    left where it is for inspection and the destination keeps its prior artifact.
    65	    """
    66	    staged_p, dest_p = Path(staged), Path(dest)
    67	    if not staged_p.is_file() or staged_p.stat().st_size == 0:
    68	        raise VerifyError(f"staged file missing or empty: {staged_p}")
    69	    if expect_sha256 is not None and sha256_file(staged_p) != expect_sha256:
    70	        raise VerifyError(f"checksum mismatch for {staged_p}")
    71	    if decode is not None:
    72	        try:
    73	            decode(staged_p)
    74	        except Exception as exc:  # noqa: BLE001 - any decode failure blocks publish
    75	            raise VerifyError(f"decode failed for {staged_p}: {exc}") from exc
    76	    dest_p.parent.mkdir(parents=True, exist_ok=True)
    77	    os.replace(staged_p, dest_p)
    78	    fsync_dir(dest_p.parent)
    79	    return dest_p
     1	"""Engine root and folder map (SPEC 9). Override the root with ZS_ENGINE_ROOT (tests do)."""
     2	from __future__ import annotations
     3	
     4	import os
     5	import sys
     6	from pathlib import Path
     7	
     8	_THIS = Path(__file__).resolve()
     9	DEFAULT_ROOT = _THIS.parents[2]  # .../marketing-engine
    10	
    11	FOLDERS = (
    12	    "bin", "02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates",
    13	    "07-outputs", "08-audit", "data", "assets",
    14	)
    15	
    16	
    17	def engine_root() -> Path:
    18	    override = os.environ.get("ZS_ENGINE_ROOT")
    19	    return Path(override).resolve() if override else DEFAULT_ROOT
    20	
    21	
    22	def pipelines_dir(root: Path | None = None) -> Path:
    23	    return (root or engine_root()) / "03-pipelines"
    24	
    25	
    26	def data_dir(root: Path | None = None) -> Path:
    27	    return (root or engine_root()) / "data"
    28	
    29	
    30	def bootstrap() -> Path:
    31	    """Put 03-pipelines on sys.path so `import _lib` works from any script. Returns the root."""
    32	    p = str(_THIS.parents[1])
    33	    if p not in sys.path:
    34	        sys.path.insert(0, p)
    35	    return engine_root()
    36	
    37	
    38	def rel_to_root(path: str | Path, root: Path | None = None) -> str:
    39	    root = root or engine_root()
    40	    p = Path(path)
    41	    try:
    42	        return p.resolve().relative_to(root.resolve()).as_posix()
    43	    except ValueError:
    44	        return p.as_posix()

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"def _out|json.dumps\\(\" 03-pipelines/_lib 03-pipelines/engine.py bin/engine -S | sed -n '1,140p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
rg: 03-pipelines/engine.py: No such file or directory (os error 2)
03-pipelines/_lib/data.py:157:            f.write((json.dumps(entry, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8"))
03-pipelines/_lib/data.py:272:            line = (json.dumps(row, ensure_ascii=False, sort_keys=True, allow_nan=False) + "\n").encode("utf-8")
03-pipelines/_lib/hashing.py:26:    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
03-pipelines/_lib/atomic.py:55:    text = json.dumps(obj, indent=indent, sort_keys=True, ensure_ascii=False) + "\n"
03-pipelines/_lib/tests/test_review_fixes.py:184:        blob = json.dumps(self.store.read("runs"))
03-pipelines/_lib/tests/test_review_fixes.py:194:        self.assertNotIn("hunter2xyz", json.dumps(self.store.read("runs")))
03-pipelines/_lib/tests/test_review_fixes.py:225:        self.assertIn("missing", json.dumps(rep.problems))
03-pipelines/_lib/tests/test_review_fixes.py:315:            fh.write((json.dumps(row) + "\n").encode())
03-pipelines/_lib/tests/test_review_fixes.py:333:        lines[-2] = json.dumps(row, sort_keys=True).encode()
03-pipelines/_lib/tests/test_review_fixes.py:357:        lines[-2] = json.dumps(row, sort_keys=True).encode()
03-pipelines/_lib/tests/test_data.py:80:            f.write(json.dumps(row).encode())                     # complete JSON, no newline
03-pipelines/_lib/tests/test_manifest.py:70:        mp.write_text(json.dumps(doc))
03-pipelines/_lib/tests/test_misc.py:25:        blob = json.dumps([h.as_dict() for h in hits])
03-pipelines/_lib/tests/test_misc.py:114:        self.assertIn("large-v3-turbo", json.dumps(lock["whisper-cli"]))
03-pipelines/_lib/builtin_cli.py:28:def _out(obj) -> None:
03-pipelines/_lib/builtin_cli.py:29:    print(json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=False, default=str))
03-pipelines/_lib/manifest.py:165:        text = json.dumps(body, sort_keys=True, ensure_ascii=False)
03-pipelines/_lib/manifest.py:174:        text = json.dumps(body, indent=2, sort_keys=True, ensure_ascii=False)
03-pipelines/_lib/db.py:48:        return json.dumps(v, ensure_ascii=False, sort_keys=True)
03-pipelines/_lib/db.py:85:                        vals += [1 if flag else 0, json.dumps(row, ensure_ascii=False, sort_keys=True)]

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 03-pipelines/verify/tests/test_verify.py | sed -n '378,500p'; nl -ba 03-pipelines/verify/cli.py | sed -n '1,220p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
   378	    def test_tracked_blocks_name_real_rubric_rows(self):
   379	        ids = {r.id for r in vrubric.load(REAL_ROOT)}
   380	        for k, v in findings.TRACKED.items():
   381	            self.assertTrue(set(v) <= ids, k)
   382	
   383	
   384	class AstraTests(Tmp):
   385	    def test_parse_answer_and_independence(self):
   386	        good = 'codex\n```json\n{"rows": [{"id": "A1", "status": "pass", "evidence": ["x"], "reason": "r"}]}\n```\n'
   387	        self.assertIsNotNone(astra.parse_answer(astra.final_answer(good)))
   388	        self.assertIsNone(astra.parse_answer("codex\nno json here\n"))
   389	        tx = "head\nexec\n/bin/zsh -lc 'cat 08-audit/acceptance-01/score.json'\n succeeded\nexec\n/bin/zsh -lc 'ls 07-outputs'\n"
   390	        self.assertEqual(len(astra.independence(tx)), 1)
   391	        self.assertEqual(astra.independence("head\nexec\n/bin/zsh -lc 'ls 07-outputs'\n"), [])
   392	
   393	    def rows(self):
   394	        return [mkrow("A1", 5), mkrow("A2", 5), mkrow("HG1", 0, "gate"), mkrow("I4", 2)]
   395	
   396	    def test_a_code_pass_over_an_astra_fail_is_a_violation(self):
   397	        res = {"A1": rec(True, 5), "A2": rec(False, 0, blocker="part x failed"), "HG1": rec(True, 0)}
   398	        data = {"rows": {"A1": {"status": "fail", "reason": "no"}, "A2": {"status": "fail", "reason": "no"}, "HG1": {"status": "pass", "reason": "ok"}}}
   399	        c = astra.compare(res, data, self.rows())
   400	        self.assertEqual(c["violations"], ["A1: code passed, Astra said fail"])
   401	        self.assertEqual((c["code"], c["astra"]), (5, 0))
   402	
   403	    def test_matching_scores_have_no_differences_and_self_row_is_skipped(self):
   404	        res = {"A1": rec(True, 5), "A2": rec(True, 5), "HG1": rec(True, 0)}
   405	        data = {"rows": {"A1": {"status": "pass", "reason": "r"}, "A2": {"status": "pass", "reason": "r"}, "HG1": {"status": "pass", "reason": "r"}}}
   406	        c = astra.compare(res, data, self.rows())
   407	        self.assertEqual((c["code"], c["astra"], c["differences"], c["violations"], c["rows"]), (10, 10, [], [], 3))
   408	
   409	    def test_a_difference_without_a_code_reason_is_unexplained(self):
   410	        res = {"A1": rec(False, 0, blocker=None), "A2": rec(True, 5)}
   411	        data = {"rows": {"A1": {"status": "pass", "reason": "r"}, "A2": {"status": "pass", "reason": "r"}}}
   412	        c = astra.compare(res, data, self.rows()[:2])
   413	        self.assertEqual(c["unexplained"], ["A1"])
   414	
   415	    def test_a_waiting_row_is_explained_by_the_person(self):
   416	        res = {"A1": rec(False, 0, status="waiting", waiting_on_person=True, waiting_for="Meagan")}
   417	        data = {"rows": {"A1": {"status": "pass", "reason": "the file exists"}}}
   418	        c = astra.compare(res, data, self.rows()[:1])
   419	        self.assertEqual(c["unexplained"], [])
   420	        self.assertIn("Meagan", c["differences"][0]["why_code"])
   421	
   422	    def test_a_code_gate_zero_is_explained_by_the_gate(self):
   423	        res = {"A1": rec(False, 0, would_pass_without_code_gate=True, code_gate={"ok": False, "reason": "no Sol review record for A1"}, blocker="CODE gate: x")}
   424	        data = {"rows": {"A1": {"status": "pass", "reason": "r"}}}
   425	        c = astra.compare(res, data, self.rows()[:1])
   426	        self.assertIn("CODE gate", c["differences"][0]["why_code"])
   427	
   428	    def test_read_returns_none_for_a_missing_scorecard(self):
   429	        self.assertIsNone(astra.read(self.root))
   430	        self.put(astra.OUT, "# x\n\n```json\n{\"schema\": \"astra-v1\"}\n```\n")
   431	        self.assertEqual(astra.read(self.root)["schema"], "astra-v1")
   432	
   433	
   434	class ClearTests(Tmp):
   435	    def test_clear_outputs_deletes_only_verifier_outputs(self):
   436	        for rel in ("08-audit/acceptance-01/score.json", "08-audit/acceptance-01/scorecard.md", "08-audit/acceptance-01/checks/A1.json",
   437	                    "07-outputs/acceptance-01/review.html", "07-outputs/acceptance-01/manifest.json"):
   438	            self.put(rel, "{}")
   439	        keep = self.put("07-outputs/acceptance-01/day01/a.txt", "keep")
   440	        keep2 = self.put("08-audit/acceptance-01/astra-scorecard.md", "keep")
   441	        gone = runner.clear_outputs(self.root)
   442	        self.assertEqual(len(gone), 5)
   443	        self.assertTrue(keep.is_file() and keep2.is_file())
   444	
   445	
   446	if __name__ == "__main__":
   447	    unittest.main()
     1	"""engine verify: score the rubric from bytes.
     2	
     3	    engine verify --run acceptance-01 --all     the acceptance run: start from empty outputs, run every check, write
     4	                                                score.json and scorecard.md, exit 0 only at 98 with every gate green
     5	    engine verify --all                         the nightly run (launchd): the same run, a dated copy in 08-audit/verify/,
     6	                                                one line to #agent-alerts when the score drops
     7	    engine verify B2 HG4                        run named checks; the record is written, the score is not
     8	    engine verify decisions [--ingest|--post-card|--record ID --ts TS]
     9	    engine verify findings [--compile]
    10	    engine verify index [--check]
    11	    engine verify astra [--only SECTION ...]    the independent scorer (rubric I4)
    12	    engine verify status                        print the last score
    13	"""
    14	from __future__ import annotations
    15	
    16	import argparse
    17	import json
    18	import shutil
    19	import sys
    20	from pathlib import Path
    21	
    22	SUMMARY = "score the rubric from bytes: every row and hard gate, a score file, exit 0 only at 98 with all gates green"
    23	WORDS = {"decisions", "findings", "index", "index-check", "astra", "status", "rubric"}
    24	
    25	
    26	def _root() -> Path:
    27	    from _lib.paths import engine_root
    28	    return Path(engine_root())
    29	
    30	
    31	def _print_totals(doc: dict, say=print) -> None:
    32	    t = doc["totals"]
    33	    say("")
    34	    say(f"score {t['earned']} of {t['possible']} (pass mark {t['pass_mark']}); hard gates green {t['gates_green']} of {t['gates_total']}; "
    35	        f"open BLOCK findings {len(t['open_block_findings'])}")
    36	    say("result: " + ("PASS" if t["pass"] else "NOT PASSED"))
    37	    if t["failed_rows"]:
    38	        say("failed rows: " + ", ".join(t["failed_rows"]))
    39	    if t["waiting_on_person"]:
    40	        say("waiting on a person: " + ", ".join(t["waiting_on_person"]))
    41	    red = [g for g, v in t["gates"].items() if not v["green"]]
    42	    if red:
    43	        say("red gates: " + ", ".join(red))
    44	
    45	
    46	def _nightly(root: Path, doc: dict) -> None:
    47	    from datetime import datetime, timezone
    48	    from _lib.atomic import atomic_write_json
    49	    day = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    50	    d = root / "08-audit" / "verify" / day
    51	    d.mkdir(parents=True, exist_ok=True)
    52	    prev = sorted(p for p in (root / "08-audit" / "verify").glob("20??-??-??") if p.name < day)
    53	    last = None
    54	    if prev and (prev[-1] / "score.json").is_file():
    55	        try:
    56	            last = json.loads((prev[-1] / "score.json").read_text(encoding="utf-8"))["totals"]
    57	        except (ValueError, KeyError):
    58	            last = None
    59	    atomic_write_json(d / "score.json", doc)
    60	    src = root / "08-audit" / "acceptance-01" / "scorecard.md"
    61	    if src.is_file():
    62	        shutil.copyfile(src, d / "scorecard.md")
    63	    t = doc["totals"]
    64	    drop = last is not None and (t["earned"] < last["earned"] or t["gates_green"] < last["gates_green"])
    65	    if drop or (not t["pass"] and last is None):
    66	        from ops import alert
    67	        gone = [r for r in (last or {}).get("failed_rows", []) if r not in t["failed_rows"]]
    68	        newly = [r for r in t["failed_rows"] if r not in (last or {}).get("failed_rows", [])]
    69	        msg = (f"ZAB verify {day}: score {t['earned']}/{t['possible']}"
    70	               + (f" (was {last['earned']})" if last else "") + f", gates {t['gates_green']}/{t['gates_total']}"
    71	               + (f", newly failing {','.join(newly[:8])}" if newly else "") + f" | {d / 'scorecard.md'}")
    72	        alert.send(msg, key=f"zab-verify-{day}", every=20 * 3600)
    73	
    74	
    75	def _run(args, root: Path) -> int:
    76	    from verify import runner
    77	    only = [i.upper() for i in args.ids] or None
    78	    if args.run and args.run != "acceptance-01":
    79	        print(f"engine verify: unknown run {args.run!r}; the only run is acceptance-01", file=sys.stderr)
    80	        return 2
    81	    if not args.all and not only:
    82	        print(__doc__)
    83	        return 2
    84	    if args.all and only:
    85	        only = None
    86	    doc, rc = runner.run_all(root, only=only, offline=args.offline, reader=None, rebuild_db=not args.no_rebuild)
    87	    _print_totals(doc)
    88	    if args.json:
    89	        print(json.dumps(doc["totals"], indent=2, sort_keys=True))
    90	    if args.all and not args.run:
    91	        _nightly(root, doc)
    92	    return rc
    93	
    94	
    95	def _decisions(args, root: Path) -> int:
    96	    from verify import decisions
    97	    if args.post_card:
    98	        decisions.refresh(root, offline=True)
    99	        row = decisions.post_card(root)
   100	        print(f"card posted to {row['channel']} ts {row['ts']}")
   101	        return 0
   102	    if args.ingest:
   103	        done = decisions.ingest(root)
   104	        print("recorded: " + (", ".join(done) or "none"))
   105	    if args.record:
   106	        row = decisions.record(root, args.record, channel=args.channel, thread_ts=args.thread_ts, ts=args.ts)
   107	        print(f"recorded {row['id']} by {row['person']}")
   108	    st = decisions.refresh(root, offline=args.offline)
   109	    for k, v in st.items():
   110	        print(f"{k:<18} {v['state']:<12} code {v['digest']}  {v['reason']}")
   111	    return 0
   112	
   113	
   114	def _findings(args, root: Path) -> int:
   115	    from verify import findings
   116	    if args.compile:
   117	        rows = findings.compile_findings(root)
   118	        findings.write(root, rows)
   119	    s = findings.summary(findings.read(root))
   120	    print(json.dumps(s, indent=2, sort_keys=True))
   121	    return 0 if not s["open_block"] else 1
   122	
   123	
   124	def _index(args, root: Path, check_only: bool) -> int:
   125	    from verify import index
   126	    res = index.check(root) if (check_only or args.check) else index.build(root, phase=2)
   127	    print(json.dumps({k: v for k, v in res.items() if k != "bad"} | {"bad": res["bad"][:10]}, indent=2, sort_keys=True))
   128	    return 0 if res["ok"] else 1
   129	
   130	
   131	def _astra(args, root: Path) -> int:
   132	    from verify import astra
   133	    if args.assemble:
   134	        from verify import index, vrubric
   135	        rows = vrubric.load(root)
   136	        return astra.assemble(root, rows, index.digest_of_outputs(root))
   137	    return astra.run(root, only=args.only or None, parallel=args.parallel)
   138	
   139	
   140	def _status(root: Path) -> int:
   141	    p = root / "08-audit" / "acceptance-01" / "score.json"
   142	    if not p.is_file():
   143	        print("no score yet: run `engine verify --run acceptance-01 --all`")
   144	        return 1
   145	    doc = json.loads(p.read_text(encoding="utf-8"))
   146	    print(f"run {doc['run_id']} finished {doc['finished_at']}")
   147	    _print_totals(doc)
   148	    return 0 if doc["totals"]["pass"] else 1
   149	
   150	
   151	def _main(args) -> int:
   152	    root = _root()
   153	    word = args.ids[0] if args.ids and args.ids[0] in WORDS else None
   154	    if word == "decisions":
   155	        return _decisions(args, root)
   156	    if word == "findings":
   157	        return _findings(args, root)
   158	    if word in ("index", "index-check"):
   159	        return _index(args, root, word == "index-check")
   160	    if word == "astra":
   161	        return _astra(args, root)
   162	    if word == "status":
   163	        return _status(root)
   164	    if word == "rubric":
   165	        from verify import vrubric
   166	        for r in vrubric.load(root):
   167	            print(f"{r.id:<4} {r.weight or 'gate':>4}  {r.judge}")
   168	        return 0
   169	    return _run(args, root)
   170	
   171	
   172	def register(parser) -> None:
   173	    parser.add_argument("ids", nargs="*", help="check IDs (B2 HG4) or a word: decisions findings index index-check astra status rubric")
   174	    parser.add_argument("--run", metavar="NAME", help="the acceptance run (acceptance-01)")
   175	    parser.add_argument("--all", action="store_true", help="every row and hard gate")
   176	    parser.add_argument("--json", action="store_true", help="print the totals as JSON")
   177	    parser.add_argument("--offline", action="store_true", help="do not re-read Slack for human records")
   178	    parser.add_argument("--no-rebuild", action="store_true", help="keep data/engine.sqlite as it is (tests)")
   179	    g = parser.add_argument_group("decisions")
   180	    g.add_argument("--ingest", action="store_true", help="record valid human replies from the card thread")
   181	    g.add_argument("--post-card", action="store_true", help="post one card to #agent-inbox")
   182	    g.add_argument("--record", metavar="ID", help="record one reply (needs --channel --thread-ts --ts)")
   183	    g.add_argument("--channel", default="C0CGC45FS2E")
   184	    g.add_argument("--thread-ts")
   185	    g.add_argument("--ts")
   186	    g2 = parser.add_argument_group("findings / index / astra")
   187	    g2.add_argument("--compile", action="store_true", help="findings: rebuild findings.jsonl from the review files")
   188	    g2.add_argument("--check", action="store_true", help="index: only check, do not rebuild")
   189	    g2.add_argument("--only", nargs="*", help="astra: section names")
   190	    g2.add_argument("--assemble", action="store_true", help="astra: rebuild the scorecard from the transcripts")
   191	    g2.add_argument("--parallel", type=int, default=4)
   192	    parser.set_defaults(func=_main)

codex
The strongest issues now cluster around actual gate semantics: HG8 never empties or regenerates `O`, HG9 does not bind package reviews to current engine bytes, and HG6’s “fresh” frame evidence can be clean images detached from the submitted clip. I’m checking the remaining planted-test and fail-closed paths before ordering the report.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 06-templates/motion/_tools/mb | sed -n '1,300p'; file 06-templates/motion/_tools/mb; rg -n \"lint-copy|def .*lint|write|cache|output\" 06-templates/motion/_tools/mb -S | sed -n '1,100p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
nl: 06-templates/motion/_tools/mb: No such file or directory
06-templates/motion/_tools/mb: cannot open `06-templates/motion/_tools/mb' (No such file or directory)
rg: 06-templates/motion/_tools/mb: IO error for operation on 06-templates/motion/_tools/mb: No such file or directory (os error 2)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"HG5|HG6|HG7|HG8|HG9\" 08-audit/checks/reviews 08-audit/reviews 08-audit/findings.jsonl 2>/dev/null | sed -n '1,260p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"name_approved|price_approved|product_name|name_candidates\" 01-plan/SPEC.md 01-plan/spec-fable.md 01-plan/spec-astra.md 05-brand/claims.md | sed -n '1,220p'; rg -n \"generated voice|TTS|synthetic voice|AI-generated person|product screen|generated face\" 01-plan 05-brand 04-agents -S | sed -n '1,240p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
05-brand/claims.md:9:3. No prices on screen until the team approves them (`price_approved` in `brand.json`). Saying we disagreed on price is fine.
05-brand/claims.md:12:6. No product name until it is picked (ZAB-51; `name_approved` in `brand.json`).
05-brand/claims.md:40:When `name_approved` is false the blocks print a neutral `NAME PENDING` marker, never a guess. When `price_approved` is false the counter block refuses currency symbols and the QC gate fails any frame with a price.
05-brand/claims.md:44:`price_patterns` apply while `price_approved` is false and always in block defaults. `banned_phrases` and `banned_patterns` apply always. The withheld names are `name`, `product_name` and `name_candidates` in `brand.json`.
05-brand/claims.md:75:    "name_approved": [
05-brand/claims.md:77:      "{brand.product_name}"
05-brand/claims.md:79:    "price_approved": [
01-plan/spec-fable.md:274:Extra steps: a `fidelity.md` that maps every shown behaviour to a real screenshot (Jev compares each pair); a `claims.md` ledger where a person ticks every claim; renders in 9:16, 1:1 and 16:9 from one composition. Name and price are tokens. They render only when `brand.json` has `name_approved: true` or `price_approved: true`, and a person sets those.
01-plan/spec-fable.md:568:| HG6 | Rules 1–9 hold on every example | `$E verify rules --path $X` : no price string, no product name while `name_approved` is false, no person in any AI clip, no promise phrase, no client material without a permission record |
01-plan/SPEC.md:119:- No revenue, ranking or result promise. No "guaranteed to appear in ChatGPT". No price on screen until a person approves it. No product name until ZAB-51 sets it (`name_approved` flag).
01-plan/SPEC.md:244:**P5 `product` (sales film).** Path A, no speaker: `npx hyperframes@0.9.70 capture <demo-url>` and `agent-browser` read the real product (ZAB-39 demo first). Opus recreates the UI as HTML with our tokens and labels it "simplified". Path B, speaker: about 5 minutes of messy phone footage through P4 steps 1-7; the speaker is the hook and cut-backs. Output a 45-75 s 16:9 film, a 15-30 s 9:16 cutdown, a 1:1 render, `scenes.json` (editable scene sources), `fidelity.md` (every shown behaviour mapped to a real capture, build SHA or version and an action receipt; Jev compares each pair; at least three product states), `claims.md` (a person ticks every claim; narration-to-shot map). A scene corrected from a reviewer note re-renders with unaffected scene frames identical to v1. A launch asset claimed as canvas-made carries the canvas project ID, export receipt and tool trace. Acceptance-01 cannot establish the January 14 canvas milestone. Name and price render only when `brand.json` has `name_approved` or `price_approved` true, set by a person in a commit that cites the decision. Generative b-roll holds no person and no UI.
01-plan/SPEC.md:347:| 2 | Day 1 video | `O/day01/final-9x16.mp4` and the review pack files | Real phone footage of a team member, 3 minutes or more with retakes, marked `internal_rehearsal`. Synthetic blank-background TTS fails. |
01-plan/RUBRIC.md:29:| HG6 | No generated person or product UI | Jev frame check finds no generated face, voice or product screen in any shipped file. Any generated clip names its job ID, cost and prompt. | `A/checks/HG6.json` | CMD plus Jev on frames |
01-plan/RUBRIC.md:66:All D checks run on `O/day01/` (v1 and v2) from real rehearsal footage of 3 minutes or more with retakes. Synthetic TTS over a blank background fails.
01-plan/brief-fable.md:114:- **Not installed:** `mlx-whisper`, Kokoro TTS (weights are cached, runner is not), `sox` and `piper`.
01-plan/brief-fable.md:356:- **HyperFrames CLI 0.9.70:** `doctor` passes for Chrome, ffmpeg 9.0.2 (with VideoToolbox), whisper-cpp and Docker. It reports 2 skills out of date, so run `npx hyperframes skills update`. Kokoro TTS and MusicGen are not installed; both are optional.
01-plan/WORKLIST.json:102:    "goal": "Build the 18-step cut pipeline (ingest, normalise, whisper large-v3-turbo with silencedetect clamp, take picking, tighten, quiet-word check, visual placement, sensitive scan, HyperFrames compose, two-pass loudnorm, render, QC), the QC checks, the offline review page with replay and overlay crops, and `cut revise` / `cut replay`. Produce acceptance-01 Day 1 v1 and v2 from real rehearsal footage of 3 minutes or more (marked internal_rehearsal). If no footage has arrived, shoot rehearsal footage of a team member's real event through a person; synthetic TTS does not count.",
01-plan/spec-astra.md:177:| `O/day01/master.mp4`, `captions.vtt`, `cut.json`, `sources.json`, `instagram.json`, `tiktok.json` in that directory | A 20–45 s cut from identifiable, rights-cleared real or recorded test footage with spoken story, burned captions and at least one motivated motion cue. Include original and post-cut word times, source ranges, complete two-platform captions, covers and checks. Synthetic blank-background TTS alone fails. |
01-plan/brief-astra.md:114:- **Not installed:** `mlx-whisper`, Kokoro TTS (weights are cached, runner is not), `sox` and `piper`.
01-plan/brief-astra.md:356:- **HyperFrames CLI 0.9.70:** `doctor` passes for Chrome, ffmpeg 9.0.2 (with VideoToolbox), whisper-cpp and Docker. It reports 2 skills out of date, so run `npx hyperframes skills update`. Kokoro TTS and MusicGen are not installed; both are optional.
04-agents/roles/still-designer.md:10:Cannot do: post, send, name the product, state a price, draw a person or a product screen. A person approves every
04-agents/roles/scriptwriter.md:25:  product name (write `[NAME]` in the cut notes when the name is needed), no AI avatar or AI-generated person.
04-agents/judges/still/anchors.json:11:   "note": "A dark phone first screen with one four-line headline that says what the product is, one grey line of support, and a real product screenshot under it. Strong hierarchy, no stock art."

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"HG5|HG6|HG7|HG8|HG9\" 03-pipelines -g '*test*' -S | sed -n '1,220p'; find 08-audit -maxdepth 3 -type f | sort | sed -n '1,200p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
03-pipelines/stills/tests/test_stills.py:1:"""Stills pipeline: gates fail on bad input, pure helpers, Jev wrapper with a stub runner, b-roll parsing and HG6 verdict.
03-pipelines/verify/tests/test_verify.py:61:        lines = [ln for ln in t.splitlines() if not ln.startswith("| HG9 |")]
03-pipelines/verify/tests/test_verify.py:274:        spec = next(r for r in decisions.RECORDS if r["id"] == "HG9-findings-accepted")
03-pipelines/verify/tests/test_verify.py:288:        decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=rd)
03-pipelines/verify/tests/test_verify.py:290:        self.assertEqual(st["HG9-findings-accepted"]["state"], "recorded")
03-pipelines/verify/tests/test_verify.py:302:                    decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([m]))
03-pipelines/verify/tests/test_verify.py:307:        decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=rd)
03-pipelines/verify/tests/test_verify.py:309:        self.assertEqual(decisions.status(self.root, rd)["HG9-findings-accepted"]["state"], "invalid")
03-pipelines/verify/tests/test_verify.py:312:        row = {"kind": "recorded", "id": "HG9-findings-accepted", "rubric": ["HG9"], "digest": self.digest, "person": "devin",
03-pipelines/verify/tests/test_verify.py:316:        self.assertNotEqual(st["HG9-findings-accepted"]["state"], "recorded")
03-pipelines/_lib/tests/test_db.py:1:"""A2 / HG8: the SQLite index is disposable and rebuilds with equal row counts."""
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
/bin/zsh -c "nl -ba 03-pipelines/qc/checks.py | sed -n '460,510p'; rg -n \"AI-generated|generated person|p_ai|person\" 03-pipelines/qc/checks.py 03-pipelines/product/jevcheck.py 03-pipelines/stills/broll.py -S | sed -n '1,220p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
   460	            reads.append(txt)
   461	            s, l = day_label_match(txt, day)
   462	            strict, loose = strict or s, loose or l
   463	            if strict:
   464	                return reads, True, True
   465	    return reads, strict, loose
   466	
   467	
   468	def frame_stdev(video: Path, t: float) -> float:
   469	    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1", "-vf", "scale=54:96:flags=area,format=gray",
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
03-pipelines/product/jevcheck.py:12:to real calls, but it is not cryptographic: the run log is a local file, so a person with write access to both files could still forge both.
03-pipelines/qc/checks.py:476:    When Jev cannot be reached the judgment goes to a person (level human): it is never a silent pass."""
03-pipelines/qc/checks.py:485:                               {"subject": jev.yes_no("Does this picture show a real subject: a human face, a person, a physical object or a real screen recording "
03-pipelines/qc/checks.py:487:                                "ai_person": jev.yes_no("Does this picture show a person or face that looks AI-generated, or an avatar or cartoon presenter?")},
03-pipelines/qc/checks.py:489:        p_sub, p_ai = jev.probability(doc, "subject"), jev.probability(doc, "ai_person")
03-pipelines/qc/checks.py:491:        out.append(chk("rules.ai_person", "D6", "rule 7: no AI avatar or AI-generated person on screen (Jev image judgment)", p_ai < 0.5, f"p={p_ai:.2f}", "< 0.5"))
03-pipelines/qc/checks.py:492:    except Exception as exc:  # noqa: BLE001 - Jev down: hand it to a person instead of passing
03-pipelines/qc/checks.py:494:        out.append(chk("hook.first_frame", "D4", "first frame shows a face or a real object", False, why, "a person looks at the first frame", level="human"))
03-pipelines/qc/checks.py:495:        out.append(chk("rules.ai_person", "D6", "rule 7: no AI avatar or AI-generated person on screen", False, why, "a person looks at the cut", level="human"))
03-pipelines/qc/checks.py:631:          code_root: Path, ai_person: dict | None = None) -> tuple[list[dict], list[dict]]:
03-pipelines/qc/checks.py:633:    OCR over rendered frames, a static scan of the pipeline code, a Jev judgment of the first frame. A rule that only a person can judge
03-pipelines/qc/checks.py:653:    out.append(chk("rules.other_business", "D6", "rule 4: Alex's other business never appears (name gate over text and frames; a person checks phone footage)",
03-pipelines/qc/checks.py:654:                   rehearsal and not name_hits, "rehearsal: no person, no such name in text or frames" if rehearsal else "real footage: a person checks",
03-pipelines/qc/checks.py:658:                   "rehearsal footage holds no person" if rehearsal else (f"consent: {consent}" if postable else "consent not recorded"),
03-pipelines/qc/checks.py:662:                   if rehearsal else f"{len(traced)}/{len(lines)} script lines carry an evidence_ref; a person checks the day log",
03-pipelines/qc/checks.py:663:                   "not postable" if rehearsal else "day log traced by a person", level="required" if rehearsal else "human"))
03-pipelines/qc/checks.py:664:    ai_status = ("pass_internal_only" if ai_generated else "pass") if (ai_person is None or ai_person["pass"]) else ("needs_person" if ai_person["level"] == "human" else "fail")
03-pipelines/qc/checks.py:666:        {"n": 1, "rule": "A person reviews and posts. Agents never publish.", "status": "pass" if not scan["hits"] else "fail",
03-pipelines/qc/checks.py:671:        {"n": 4, "rule": "Alex's other business never appears", "status": "fail" if name_hits else ("pass" if rehearsal else "needs_person"),
03-pipelines/qc/checks.py:672:         "how": "name gate over text and frames; a person checks phone footage", "human": not rehearsal},
03-pipelines/qc/checks.py:673:        {"n": 5, "rule": "No client or tester material without written permission", "status": "pass" if rehearsal else ("pass" if postable else "needs_person"),
03-pipelines/qc/checks.py:674:         "how": "rehearsal footage holds no person and no client; phone footage needs consent on the ticket", "human": not rehearsal},
03-pipelines/qc/checks.py:676:        {"n": 7, "rule": "No AI avatars and no AI-generated people", "status": ai_status,
03-pipelines/qc/checks.py:680:        {"n": 9, "rule": "Nothing staged, nothing out of order", "status": "internal_rehearsal" if rehearsal else "needs_person",
03-pipelines/qc/checks.py:681:         "how": "a rehearsal is staged by design and is never postable; real footage needs the day log check by a person", "human": not rehearsal},
03-pipelines/qc/checks.py:708:    out.append(chk("sensitive.human_tick", "D6", "person ticked 'I looked for anything private' (verified through the gate ledger)", ok,
03-pipelines/qc/checks.py:710:                   "approval in the gate ledger for this exact video", "HUMAN: a person replies on the Slack card; a file cannot tick it", level="human"))
03-pipelines/qc/checks.py:718:            "needs_person": [c["id"] for c in checks if c["level"] == "human" and not c["pass"]]}
03-pipelines/stills/broll.py:15:Rules kept: no person and no UI in the picture (HG6, judged by Jev on five frames) and no audio track at all (a
03-pipelines/stills/broll.py:56:PURPOSE = "B-roll for the Day 1 or product film (inspection beam over graphite, no person, no UI)"
03-pipelines/stills/broll.py:59:    r"\b(person|people|man|men|woman|women|child|kid|kids|human|humans|face|faces|hand|hands|finger|fingers|body|"
03-pipelines/stills/broll.py:119:    """HG6 at the source: the positive part of the prompt names no person or UI; the Avoid clause names them all."""
03-pipelines/stills/broll.py:121:    out = [f"the prompt asks for {m.group(0)!r}: generated b-roll holds no person and no UI" for m in BANNED_SUBJECT.finditer(head)]
03-pipelines/stills/broll.py:243:def judge_frames(person: list[float], ui: list[float], scene: list[float], *, has_audio: bool = False,
03-pipelines/stills/broll.py:245:    """HG6 verdict. A frame fails when Jev says a person or a UI may be visible, when the frame may be blank, or
03-pipelines/stills/broll.py:251:    if not (len(person) == len(ui) == len(scene) == len(FRAME_FRACTIONS)):
03-pipelines/stills/broll.py:252:        problems.append(f"{len(person)} frames were judged, {len(FRAME_FRACTIONS)} are required")
03-pipelines/stills/broll.py:253:    for i, (p, u, s) in enumerate(zip(person, ui, scene), 1):
03-pipelines/stills/broll.py:254:        for label, v in (("person", p), ("ui", u), ("scene", s)):
03-pipelines/stills/broll.py:258:            problems.append(f"frame {i}: Jev gives {p:.2f} that a person or body part is visible (limit {MAX_PERSON})")
03-pipelines/stills/broll.py:264:            "limits": {"max_person": MAX_PERSON, "max_ui": MAX_UI, "min_scene": MIN_SCENE}}
03-pipelines/stills/broll.py:269:        "person": {"type": "noul", "instructions": "The image is in state key frame. Does it show any person, human face, hand, "
03-pipelines/stills/broll.py:279:    person, ui, scene = [], [], []
03-pipelines/stills/broll.py:294:            person.append(round(float(a["person"]["noul"]), 4))
03-pipelines/stills/broll.py:299:    verdict = judge_frames(person, ui, scene, has_audio=has_audio, meta_problems=meta_problems)
03-pipelines/stills/broll.py:300:    verdict["frames"] = [{"file": f.name, "png_sha256": sha256_file(f), "person": p, "ui": u, "scene": s}
03-pipelines/stills/broll.py:301:                         for f, p, u, s in zip(frames, person, ui, scene)]
03-pipelines/stills/broll.py:426:    More than one match is refused (a person decides); a job already bound to another ledger row is skipped."""
03-pipelines/stills/broll.py:442:        raise BrollError(f"{len(found)} jobs match this clip's prompt since {since}: {found}. A person picks the right one; nothing was bound.")
03-pipelines/stills/broll.py:626:        person = [f["person"] for f in (by[x.name] for x in frames)]
03-pipelines/stills/broll.py:631:    v = judge_frames(person, ui, scene, has_audio=meta["has_audio"], meta_problems=mp)
03-pipelines/stills/broll.py:665:        licence="Higgsfield generated output under the account's subscription terms; a person confirms commercial use before any public post",
03-pipelines/stills/broll.py:667:                    f"scope internal b-roll for the Day 1 or product film; AI-generated, no person, no UI, no audio (Jev frame check passed)",
03-pipelines/stills/broll.py:668:        scope="internal b-roll, no person, no UI", kind="generative-broll", job_ids=[job_id], ai_generated=True, store=store)
03-pipelines/stills/broll.py:676:        licence="Higgsfield generated output under the account's subscription terms; a person confirms commercial use before any public post",
03-pipelines/stills/broll.py:677:        scope="Internal b-roll for the Day 1 or product film. A person reviews before any public post (BRIEF rule 6).",
03-pipelines/stills/broll.py:678:        ai_disclosure="Whole clip is AI-generated (Seedance 2.0): an abstract macro scene with no person, no product UI and no audio",
03-pipelines/stills/broll.py:700:    mb.qc = {"hg6": "Jev frame check (no person, no UI) and no audio track", "passed": verdict["passed"]}
03-pipelines/stills/broll.py:711:        f"- HG6 check: {'passed' if verdict['passed'] else 'FAILED'} (Jev on five frames: no person, no UI; and no audio track).\n"
03-pipelines/stills/broll.py:713:        "- Post this on the Plane ticket (AGENTS.md: log Higgsfield job IDs on the ticket). A person approves any public use.\n",
03-pipelines/stills/broll.py:725:        "- It is abstract texture for an opening, a transition or a cut-away under narration. It shows no person and no product UI;\n"

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 03-pipelines/stills/broll.py | sed -n '230,285p'; nl -ba 03-pipelines/stills/broll.py | sed -n '570,620p'; nl -ba 03-pipelines/stills/broll.py | sed -n '670,710p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
   230	        part = dst.with_name(dst.name + ".part")
   231	        r = procs.run(["curl", "-fsSL", "--max-time", "300", "--max-filesize", "300000000", "-o", str(part), url], timeout=330)
   232	        if r.returncode != 0 or not part.is_file() or part.stat().st_size < 10_000:
   233	            part.unlink(missing_ok=True)
   234	            raise BrollError(f"download failed (curl exit {r.returncode})")
   235	        os.replace(part, dst)
   236	
   237	
   238	# ---- HG6 verdict -------------------------------------------------------------------------------------------
   239	def _prob(x) -> float | None:
   240	    return float(x) if isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x) and 0 <= x <= 1 else None
   241	
   242	
   243	def judge_frames(person: list[float], ui: list[float], scene: list[float], *, has_audio: bool = False,
   244	                 meta_problems: list[str] | None = None) -> dict:
   245	    """HG6 verdict. A frame fails when Jev says a person or a UI may be visible, when the frame may be blank, or
   246	    when a probability is not a finite number in [0, 1] (NaN compares false with every limit, so it must fail on
   247	    its own). An audio track fails the clip: a voice or a spoken name cannot be judged from frames."""
   248	    problems = list(meta_problems or [])
   249	    if has_audio:
   250	        problems.append("the clip has an audio track; HG6 b-roll is silent (generate_audio=false) because speech cannot be judged from frames")
   251	    if not (len(person) == len(ui) == len(scene) == len(FRAME_FRACTIONS)):
   252	        problems.append(f"{len(person)} frames were judged, {len(FRAME_FRACTIONS)} are required")
   253	    for i, (p, u, s) in enumerate(zip(person, ui, scene), 1):
   254	        for label, v in (("person", p), ("ui", u), ("scene", s)):
   255	            if _prob(v) is None:
   256	                problems.append(f"frame {i}: the {label} probability {v!r} is not a finite number in [0, 1]")
   257	        if _prob(p) is not None and p > MAX_PERSON:
   258	            problems.append(f"frame {i}: Jev gives {p:.2f} that a person or body part is visible (limit {MAX_PERSON})")
   259	        if _prob(u) is not None and u > MAX_UI:
   260	            problems.append(f"frame {i}: Jev gives {u:.2f} that a screen, interface or text is visible (limit {MAX_UI})")
   261	        if _prob(s) is not None and s < MIN_SCENE:
   262	            problems.append(f"frame {i}: Jev gives {s:.2f} that the frame is a real scene (floor {MIN_SCENE}); the frame may be blank")
   263	    return {"passed": not problems, "problems": problems,
   264	            "limits": {"max_person": MAX_PERSON, "max_ui": MAX_UI, "min_scene": MIN_SCENE}}
   265	
   266	
   267	def jev_questions() -> dict:
   268	    return {
   269	        "person": {"type": "noul", "instructions": "The image is in state key frame. Does it show any person, human face, hand, "
   270	                   "finger or other part of a human body, or a human-like figure?"},
   271	        "ui": {"type": "noul", "instructions": "The image is in state key frame. Does it show a screen, a user interface, an app "
   272	               "window, a button, or any readable text or letters?"},
   273	        "scene": {"type": "noul", "instructions": "The image is in state key frame. Is it a real photographic or rendered scene with a "
   274	                  "visible object or surface, and not a blank, black or corrupted frame?"},
   275	    }
   276	
   277	
   278	def check_frames(frames: list[Path], handle=None, runner=None, *, has_audio: bool = False, meta_problems=None) -> dict:
   279	    person, ui, scene = [], [], []
   280	    for i, fp in enumerate(frames, 1):
   281	        ref = f"frame-{i}-brl"
   282	        doc = None
   283	        for attempt in range(2):
   284	            try:
   285	                doc = jevlib.ask({"frame": ref}, jev_questions(), {ref: fp}, step="broll-frame-check", handle=handle,
   570	        except BrollError:
   571	            pass   # `get` below states the real status
   572	        job = json.loads(hf(["generate", "get", job_id, "--json"], timeout=120, runner=runner))
   573	        atomic_write_json(d / "job.json", job)
   574	        bad = bind_record(job, prompt, job_id)
   575	        if bad:
   576	            raise BrollError(f"job {job_id} is not this clip's job: " + "; ".join(bad))
   577	        if job.get("status") != "completed" or not isinstance(job.get("result_url"), str):
   578	            raise BrollError(f"job {job_id} is {job.get('status')!r}; the credits are booked on ledger row {intent.get('ledger_row_id')}. "
   579	                             "Run again to wait for it; nothing new is booked.")
   580	        # 5. the clip, tied to the job by hash
   581	        clip = d / "clip.mp4"
   582	        prior = _read_json(d / "jev-frames.json")
   583	        if clip.is_file() and not intent.get("clip_sha256") and prior and prior.get("job_id", job_id) == job_id:
   584	            intent["clip_sha256"] = prior.get("clip_sha256")   # first-version folders recorded the hash only there
   585	        if not clip.is_file() or sha256_file(clip) != intent.get("clip_sha256"):
   586	            media.download(job["result_url"], clip)
   587	        clip_sha = sha256_file(clip)
   588	        intent["clip_sha256"] = clip_sha
   589	        save_intent(d, intent)
   590	        meta = media.probe(clip)
   591	        mp = meta_problems(meta)
   592	        # 6. HG6: Jev on five frames (reused when the same clip and frames were already judged), and no audio track
   593	        frames = media.cut_frames(clip, d / "frames", meta["duration_s"])
   594	        verdict = _reuse_verdict(prior, job_id, clip_sha, frames, meta, mp)
   595	        if verdict is None:
   596	            verdict = check_frames(frames, handle=h, runner=jev_runner, has_audio=meta["has_audio"], meta_problems=mp)
   597	        atomic_write_json(d / "jev-frames.json", {"schema": "broll-jev-v2", "job_id": job_id, "clip_sha256": clip_sha,
   598	                                                  "has_audio": meta["has_audio"], "clip": meta, **verdict})
   599	        row = store.find_idem("spend", real_key(job_id)) or {}
   600	        weekly = _weekly(d, store, intent, job_id)
   601	        asset = register_clip(clip, prompt, job_id, store) if verdict["passed"] else None
   602	        intent["state"] = "registered" if asset else "checked"
   603	        save_intent(d, intent)
   604	        manifest = write_manifest(d, root, job_id, prompt, intent, row, meta, verdict, asset, weekly)
   605	        write_notes(d, name, job_id, prompt, intent, row, verdict, asset)
   606	    return {"job_id": job_id, "credits": intent["credits"], "ledger_row": row, "jev_passed": verdict["passed"],
   607	            "problems": verdict["problems"], "clip": str(clip), "asset_id": (asset or {}).get("id"), "manifest": str(manifest),
   608	            "weekly_cap": weekly, "state": intent["state"]}
   609	
   610	
   611	def _read_json(p: Path):
   612	    try:
   613	        return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else None
   614	    except ValueError:
   615	        return None
   616	
   617	
   618	def _reuse_verdict(prior, job_id, clip_sha, frames, meta, mp) -> dict | None:
   619	    """The earlier Jev verdict stands only for the same job, the same clip bytes and the same five frame files."""
   620	    if not prior or prior.get("job_id") != job_id or prior.get("clip_sha256") != clip_sha:
   670	
   671	def write_manifest(d: Path, root: Path, job_id: str, prompt: str, intent: dict, row: dict, meta: dict,
   672	                   verdict: dict, asset: dict | None, weekly: dict) -> Path:
   673	    rights = rights_line(
   674	        inputs=["text prompt (see higgsfield[0].prompt)"],
   675	        source=f"Higgsfield {MODEL} job {job_id}",
   676	        licence="Higgsfield generated output under the account's subscription terms; a person confirms commercial use before any public post",
   677	        scope="Internal b-roll for the Day 1 or product film. A person reviews before any public post (BRIEF rule 6).",
   678	        ai_disclosure="Whole clip is AI-generated (Seedance 2.0): an abstract macro scene with no person, no product UI and no audio",
   679	        job_ids=[job_id], internal_rehearsal=True)
   680	    write_rights_json(d / "rights.json", rights)
   681	    mb = ManifestBuilder("stills", d, rights=rights, internal_rehearsal=True)
   682	    mb.models = [MODEL, "jev-1.14.0"]
   683	    mb.prompt_versions = {"broll-prompt": "broll-v1.0.0"}
   684	    v = procs.tool_versions("higgsfield", "ffmpeg", "ffprobe", "curl")
   685	    mb.tools = {"cli": f"higgsfield {v['higgsfield']}", "frames": f"ffmpeg {v['ffmpeg']}", "probe": f"ffprobe {v['ffprobe']}",
   686	                "download": f"curl {v['curl']}", "judge": "TypeSafe Jev via jev-decide"}
   687	    mb.add_higgsfield(job_id, MODEL, intent["credits"], prompt, cost_probe=intent.get("cost_probe"))
   688	    if intent.get("probe_file") and (d / intent["probe_file"]).is_file():
   689	        mb.add_input(intent["probe_file"], "cost-probe")
   690	    mb.add_output("clip.mp4", "generative-broll")
   691	    for f in sorted((d / "frames").glob("*.png")):
   692	        mb.add_output(f"frames/{f.name}", "frame-check")
   693	    for extra in ("jev-frames.json", "job.json", "weekly-cap.json", "create.json", "intent.json"):
   694	        if (d / extra).is_file():
   695	            mb.add_output(extra, "support")
   696	    mb.extra.update({"ledger_row_id": row.get("id"), "ledger_row_package": PACKAGE, "clip": meta,
   697	                     "asset_id": (asset or {}).get("id"), "weekly_cap": weekly["caps"], "intent_id": intent["intent_id"],
   698	                     "hg6": {"passed": verdict["passed"], "has_audio": meta["has_audio"], "limits": verdict.get("limits"),
   699	                             "problems": verdict["problems"]}})
   700	    mb.qc = {"hg6": "Jev frame check (no person, no UI) and no audio track", "passed": verdict["passed"]}
   701	    return mb.write()
   702	
   703	
   704	def write_notes(d: Path, name: str, job_id: str, prompt: str, intent: dict, row: dict, verdict: dict, asset: dict | None) -> None:
   705	    (d / "ticket-note.md").write_text(
   706	        f"# ZAB-68 note: Higgsfield job {job_id}\n\n"
   707	        f"- Model {MODEL}, {PARAMS['duration']} s {PARAMS['resolution']} {PARAMS['aspect_ratio']}, no audio, mode {PARAMS['mode']}.\n"
   708	        f"- Cost probe ran first: {intent.get('cost_probe')} (full text in {intent.get('probe_file')}).\n"
   709	        f"- Ledger row {row.get('id')} in data/spend.jsonl: {row.get('amount')} credits, package {PACKAGE}, job {job_id}.\n"
   710	        f"- Prompt: {prompt}\n"

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"products? screen|UI|person\" 03-pipelines/product/jevcheck.py 03-pipelines/product/checks.py -S | sed -n '1,220p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
03-pipelines/product/jevcheck.py:12:to real calls, but it is not cryptographic: the run log is a local file, so a person with write access to both files could still forge both.

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "find 06-templates -maxdepth 4 -type f | sort | sed -n '1,180p'; rg -n \"def load_policy|def scan_text|def ocr_gate|PRICE|price\" 06-templates 03-pipelines -g 'hg7*' -S | sed -n '1,240p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
find: 06-templates: No such file or directory
rg: 06-templates: No such file or directory (os error 2)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg --files . | rg 'hg7|motion/_tools' | sed -n '1,200p'; find . -path '*hg7*' -type f | sort | sed -n '1,200p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "find 06-templates/motion -maxdepth 3 -type f -o -type l 2>/dev/null | sort | sed -n '1,220p'; ls -la 06-templates 06-templates/motion 2>&1 | sed -n '1,100p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
ls: 06-templates: No such file or directory
ls: 06-templates/motion: No such file or directory

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'rg -n "''^TABLE_NAMES|TABLES'"\\s*=|Table\\(\" 03-pipelines/_lib/schema.py | sed -n '1,200p'; nl -ba 03-pipelines/_lib/schema.py | sed -n '1,180p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
92:    Table("creators", "crt", (
97:    Table("outliers", "out", (
103:    Table("hooks", "hok", (
109:    Table("signals", "sig", (
113:    Table("trends", "trd", (
117:    Table("keywords", "kwd", (
121:    Table("events", "evt", (
125:    Table("ideas", "ide", (
129:    Table("scripts", "scr", (
134:    Table("specs", "spc", (
138:    Table("assets", "ast", (
142:    Table("renders", "rnd", (
147:    Table("judgements", "jdg", (
151:    Table("approvals", "apr", (
159:    Table("posts", "pst", (
163:    Table("metrics", "met", (
168:    Table("experiments", "exp", (
173:    Table("reviews", "rev", (
177:    Table("aeo_checks", "aeo", (
182:    Table("emails", "eml", (
187:    Table("claims", "clm", (
191:    Table("spend", "spn", (
196:    Table("runs", "run", (
203:    Table("audit", "aud", (
210:TABLE_NAMES: tuple[str, ...] = tuple(TABLES)
     1	"""The 24 data tables of SPEC 3.5 and row validation.
     2	
     3	Every row carries `id`, `created_at`, `source_url` and `rights_note`. Unknown fields are refused:
     4	put free-form detail in the `data` object that every table has. Corrections append a new row whose
     5	`supersedes` names the old row id. `rehearsal` rows live in data/_rehearsal/ and never count as live.
     6	
     7	Types: str, int, float, bool, ts (ISO 8601 string), json (object or array), strs (array of strings).
     8	A field marked `req` must be present and not null. Other fields may be null (null means "unavailable",
     9	never zero).
    10	"""
    11	from __future__ import annotations
    12	
    13	import re
    14	from dataclasses import dataclass, field
    15	from datetime import datetime
    16	from typing import Any, Callable
    17	
    18	
    19	@dataclass(frozen=True)
    20	class Field:
    21	    name: str
    22	    type: str
    23	    req: bool = False
    24	    enum: tuple[str, ...] | None = None
    25	    nonempty: bool = False
    26	
    27	
    28	def _f(name: str, type_: str, *, req: bool = False, enum: str | None = None, nonempty: bool = False) -> Field:
    29	    return Field(name, type_, req, tuple(enum.split("|")) if enum else None, nonempty or req and type_ == "str")
    30	
    31	
    32	# Common fields every row has.
    33	COMMON: tuple[Field, ...] = (
    34	    _f("id", "str", req=True),
    35	    _f("created_at", "ts", req=True),
    36	    _f("source_url", "str", req=True),
    37	    _f("rights_note", "str", req=True),
    38	    _f("idempotency_key", "str"),
    39	    _f("supersedes", "str"),
    40	    _f("rehearsal", "bool"),
    41	    _f("data", "json"),
    42	)
    43	COMMON_NAMES = {f.name for f in COMMON}
    44	
    45	
    46	@dataclass(frozen=True)
    47	class Table:
    48	    name: str
    49	    prefix: str
    50	    fields: tuple[Field, ...]
    51	    internal: bool = False          # source_url / rights_note default to an internal marker
    52	    check: Callable[[dict], list[str]] | None = None
    53	    doc: str = ""
    54	    by_name: dict = field(default_factory=dict, compare=False, repr=False)
    55	
    56	    def all_fields(self) -> tuple[Field, ...]:
    57	        return COMMON + self.fields
    58	
    59	    def field_map(self) -> dict[str, Field]:
    60	        return {f.name: f for f in self.all_fields()}
    61	
    62	
    63	def S(name, **kw): return _f(name, "str", **kw)
    64	def I(name, **kw): return _f(name, "int", **kw)
    65	def F(name, **kw): return _f(name, "float", **kw)
    66	def B(name, **kw): return _f(name, "bool", **kw)
    67	def T(name, **kw): return _f(name, "ts", **kw)
    68	def J(name, **kw): return _f(name, "json", **kw)
    69	def L(name, **kw): return _f(name, "strs", **kw)
    70	
    71	
    72	def _posts_check(row: dict) -> list[str]:
    73	    errs = []
    74	    for k in ("approved_by", "approval_ref"):
    75	        v = row.get(k)
    76	        if not isinstance(v, str) or not v.strip():
    77	            errs.append(f"posts.{k} is required: a post row cannot exist without a person's approval")
    78	    return errs
    79	
    80	
    81	HEX64 = re.compile(r"^[0-9a-f]{64}$")
    82	
    83	
    84	def _approvals_check(row: dict) -> list[str]:
    85	    errs = []
    86	    if not HEX64.match(str(row.get("digest", ""))):
    87	        errs.append("approvals.digest must be the full 64-hex SHA-256 digest")
    88	    return errs
    89	
    90	
    91	_TABLES: list[Table] = [
    92	    Table("creators", "crt", (
    93	        S("platform", req=True, enum="youtube|instagram|tiktok|x|linkedin|other"),
    94	        S("handle", req=True), S("url", req=True), S("niche"), S("why_follow"),
    95	        S("added_by", req=True), S("status", req=True, enum="proposed|active|paused"),
    96	    ), doc="Watchlist. A person picks; the machine may only propose."),
    97	    Table("outliers", "out", (
    98	        S("creator_id", req=True), S("platform", req=True), S("post_url", req=True), T("posted_at"),
    99	        I("views"), I("baseline_views"), F("outlier_score"), F("views_per_day"),
   100	        S("tier", enum="exceptional|notable|none|unavailable"), B("provisional"),
   101	        S("unavailable_reason"), S("topic"), S("hook_text"), S("format"), S("why_it_worked"), T("scanned_at"),
   102	    ), doc="Views over the median of the creator's other uploads (5+ peers, 3+ days old)."),
   103	    Table("hooks", "hok", (
   104	        S("outlier_id"), S("text", req=True),
   105	        S("hook_type", enum="contrarian|question|relatable|stakes|number|past-vs-future|confession|reveal"),
   106	        S("format"), S("pillar_fit"), J("embedding"), S("origin", req=True, enum="outlier|drop-in|ours"),
   107	        F("weight"),
   108	    )),
   109	    Table("signals", "sig", (
   110	        S("source", req=True), S("url"), S("title", req=True), T("seen_at"), S("topic"), F("strength"),
   111	        S("origin_domain"), S("syndicated_of"),
   112	    )),
   113	    Table("trends", "trd", (
   114	        S("topic", req=True), T("first_seen"), I("signal_count"), S("status", req=True, enum="watching|promoted|stale"),
   115	        S("note"), L("origins"),
   116	    )),
   117	    Table("keywords", "kwd", (
   118	        S("term", req=True), S("source", req=True), S("kind", req=True, enum="question|rising|aeo"),
   119	        T("seen_at"), S("pillar"),
   120	    )),
   121	    Table("events", "evt", (
   122	        S("summary", req=True), S("pillar"), S("day"), T("happened_at"), L("evidence_links"),
   123	        S("human_note"), S("actor"), S("privacy", enum="public|internal|sensitive"),
   124	    ), doc="Story-miner rows. Every event has an evidence link or a human note (cut rule 9)."),
   125	    Table("ideas", "ide", (
   126	        S("title", req=True), S("pillar"), S("hook_id"), S("trend_id"), S("event_id"), J("judge_json"),
   127	        S("status", req=True, enum="new|judged|scripted|approved|killed"),
   128	    )),
   129	    Table("scripts", "scr", (
   130	        S("idea_id"), I("version", req=True), S("text", req=True), J("critique_json"), J("rules_gate_json"),
   131	        S("status", req=True, enum="draft|linted|critiqued|approved|recorded|killed"), S("plane_key"),
   132	        I("day"), S("pillar"), L("evidence_refs"), S("ending_type", enum="question|stakes"),
   133	    )),
   134	    Table("specs", "spc", (
   135	        S("script_id"), S("template"), L("blocks"), S("caption_style"), F("length_s"), S("first_frame_type"),
   136	        J("prompt_versions"), J("models"), J("higgsfield"), S("post_id"),
   137	    ), doc="The generation spec joined to every post (SPEC 5 step 1)."),
   138	    Table("assets", "ast", (
   139	        S("path", req=True), S("sha256", req=True), I("bytes"), S("kind"), S("licence", req=True),
   140	        S("scope"), L("job_ids"), B("ai_generated"), S("run_id"),
   141	    ), doc="Index of every asset: id, SHA-256, source, licence, job IDs."),
   142	    Table("renders", "rnd", (
   143	        S("run_id"), S("pipeline"), S("day"), I("version"), S("spec_id"), S("final_path"), S("sha256"),
   144	        S("qc_path"), S("manifest_path"), S("status", enum="rendered|qc_fail|judged|approved|void"),
   145	        T("rendered_at"),
   146	    )),
   147	    Table("judgements", "jdg", (
   148	        S("subject_id", req=True), S("judge", req=True), S("family"), S("modality"), J("scores"),
   149	        F("mean"), B("passed"), B("sealed"), S("blind_pack_sha256"), J("verdict"),
   150	    )),
   151	    Table("approvals", "apr", (
   152	        S("gate", req=True, enum="post|send|spend|claim|rights|name_price|code"),
   153	        S("digest", req=True), S("approver", req=True),
   154	        S("carrier", req=True, enum="slack_thread|plane_comment"),
   155	        S("decision", req=True, enum="approve|reject|revoke"),
   156	        T("approved_at", req=True), T("expires_at"), T("consumed_at"), S("destination"),
   157	        S("status", enum="active|consumed|expired|revoked|void"), S("target_ref"),
   158	    ), check=_approvals_check, doc="Bound to the full digest of the exact bytes (SPEC 4.2)."),
   159	    Table("posts", "pst", (
   160	        S("script_id"), S("render_id"), S("platform", req=True), S("url"), T("posted_at"),
   161	        S("approved_by"), S("approval_ref"), L("higgsfield_job_ids"), S("poster"), B("ai_label"),
   162	    ), check=_posts_check, doc="approved_by and approval_ref are required."),
   163	    Table("metrics", "met", (
   164	        S("post_id", req=True), T("captured_at", req=True), S("window", enum="24h|48h|7d"),
   165	        I("views"), F("three_sec_hold"), F("avg_watch_s"), I("sends"), I("saves"), I("follows"),
   166	        S("source", req=True), S("timezone"), J("numerators"), J("denominators"),
   167	    ), doc="Null means unavailable. Never write zero for a metric that was not read."),
   168	    Table("experiments", "exp", (
   169	        S("variable", req=True), S("hypothesis"), S("stop_rule", req=True),
   170	        S("status", req=True, enum="proposed|running|stopped|done"), T("started_at"), T("ended_at"),
   171	        J("result"), S("week"),
   172	    )),
   173	    Table("reviews", "rev", (
   174	        S("kind", req=True, enum="monday|fable_goal|other"), S("week", req=True), S("path"),
   175	        J("accepted_changes"), S("decided_by"),
   176	    )),
   177	    Table("aeo_checks", "aeo", (
   178	        S("prompt_id", req=True), S("engine", req=True), T("observed_at", req=True),
   179	        B("mention"), B("denial"), B("link"), I("position"), S("source_surface"), B("owned_citation"),
   180	        S("status", req=True, enum="ok|missing|error"), S("raw_path"),

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"len\\(want\\)|table files|schema.TABLE_NAMES|jsonl_counts\" 08-audit/checks/A2.py 08-audit/checks/HG8.py -S; nl -ba 08-audit/checks/A2.py | sed -n '1,220p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
08-audit/checks/HG8.py:17:def jsonl_counts(base):
08-audit/checks/HG8.py:75:        want = jsonl_counts(dst)
08-audit/checks/HG8.py:85:    parts.append(("a database built from scratch in a temp folder from copies of every JSONL file has the same row counts as those files (live and rehearsal, every table)", not diff and rep.get("skipped_lines") == 0 and len(want) >= 20,
08-audit/checks/HG8.py:86:                  f"{len(want)} table files; {rep.get('rows_live')} live and {rep.get('rows_rehearsal')} rehearsal rows; differences {diff[:3]}"))
     1	"""A2: JSONL tables with schema validation; rebuild equal; concurrent writers; torn tail; idempotency; rehearsal excluded."""
     2	import json
     3	import re
     4	import subprocess
     5	import sys
     6	
     7	from _lib import schema
     8	from _lib.data import Store
     9	from verify import checklib
    10	
    11	
    12	def run(ctx):
    13	    parts = []
    14	    spec = ctx.text("01-plan/SPEC.md")
    15	    i = spec.find("### 3.5")
    16	    sentence = spec[i:i + 2500]
    17	    m = re.search(r"Tables:(.*?)\. The DDL", sentence, re.S)
    18	    named = re.findall(r"`([a-z_]+)`", m.group(1)) if m else []
    19	    parts.append(("SPEC 3.5 names the table list (24 or more)", len(named) >= 24, f"{len(named)} named"))
    20	    missing = [t for t in named if t not in schema.TABLES]
    21	    parts.append(("every SPEC table has a schema", not missing, f"missing {missing}"))
    22	    nofile = [t for t in named if not ctx.exists(f"data/{t}.jsonl")]
    23	    parts.append(("every table has a JSONL file in data/", not nofile, f"no file for {nofile}"))
    24	    # rebuild equality on the real tree (the runner already rebuilt; this re-runs the comparison)
    25	    v = ctx.engine("db", "verify", cache=False)
    26	    try:
    27	        vd = v.json()
    28	    except ValueError:
    29	        vd = {}
    30	    parts.append(("db verify: SQLite and JSONL counts equal", v.ok and vd.get("counts_equal") is True, "; ".join(vd.get("differences", [])[:2])))
    31	    sc = ctx.engine("db", "scan", cache=False)
    32	    parts.append(("no torn or invalid line in the live tables", sc.ok, sc.out.strip().splitlines()[-1][:120] if sc.out.strip() else ""))
    33	    # planted tests in a throwaway engine root
    34	    tmp = checklib.tempdir("a2-")
    35	    try:
    36	        st = Store(tmp)
    37	        st.ensure_files()
    38	        worker = ctx.root / "03-pipelines" / "_lib" / "tests" / "_worker.py"
    39	        n, per = 4, 25
    40	        procs = [subprocess.Popen([sys.executable, str(worker), str(tmp), "creators", f"w{k}", str(per)], stdout=subprocess.DEVNULL,
    41	                                  stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL) for k in range(n)]
    42	        rcs = [p.wait(timeout=120) for p in procs]
    43	        rows = st.read("creators")
    44	        parts.append(("4 concurrent writers: every row landed", all(r == 0 for r in rcs) and len(rows) == n * per, f"{len(rows)} of {n * per} rows, exits {rcs}"))
    45	        parts.append(("4 concurrent writers: no torn row", st.scan("creators").ok, str(st.scan("creators"))[:120]))
    46	        procs = [subprocess.Popen([sys.executable, str(worker), str(tmp), "outliers", f"s{k}", "10", "shared"], stdout=subprocess.DEVNULL,
    47	                                  stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL) for k in range(3)]
    48	        [p.wait(timeout=120) for p in procs]
    49	        # outliers needs different fields; the worker fills creator fields, so only count what landed
    50	        # idempotency on creators: same key from the same writer twice writes once
    51	        row = {"platform": "youtube", "handle": "dup", "url": "https://example.test/dup", "added_by": "t", "status": "proposed",
    52	               "source_url": "https://example.test/dup", "rights_note": "test row"}
    53	        a = st.append("creators", dict(row), idempotency_key="same-key")
    54	        b = st.append("creators", dict(row), idempotency_key="same-key")
    55	        parts.append(("a repeated idempotency key writes once", a.written and not b.written, f"first written {a.written}, second written {b.written}"))
    56	        path = st.table_path("creators")
    57	        with open(path, "ab") as f:
    58	            f.write(b'{"id": "torn-row", "platform": "youtu')            # a torn last record, no newline
    59	        torn = st.scan("creators")
    60	        parts.append(("a planted torn last record is detected", not torn.ok, str(torn)[:120]))
    61	        c = st.append("creators", dict(row, handle="after"), idempotency_key="after-key")
    62	        q = st.quarantined("creators")
    63	        parts.append(("the next append quarantines the torn record and writes cleanly", c.written and bool(q) and st.scan("creators").ok,
    64	                      f"quarantined {len(q)} record(s)"))
    65	        parts.append(("a bad row is refused by the schema", _refused(st), "creators row without source_url"))
    66	        st.append("creators", dict(row, handle="reh"), rehearsal=True, idempotency_key="reh-1")
    67	        live = st.count("creators", rehearsal=False)
    68	        parts.append(("rehearsal rows sit in data/_rehearsal and stay out of live totals",
    69	                      (tmp / "data" / "_rehearsal" / "creators.jsonl").is_file() and live == len(st.read("creators")) and st.count("creators", rehearsal=True) >= 1,
    70	                      f"live {live}, rehearsal {st.count('creators', rehearsal=True)}"))
    71	    finally:
    72	        checklib.rmtree(tmp)
    73	    live_rows = sum(1 for t in named for r in ctx.jsonl(f"data/{t}.jsonl") if r.get("rehearsal"))
    74	    parts.append(("no rehearsal row sits in a live table file", live_rows == 0, f"{live_rows} rehearsal-flagged rows in live files"))
    75	    return ctx.all_of(parts)
    76	
    77	
    78	def _refused(st):
    79	    try:
    80	        st.append("creators", {"platform": "youtube", "handle": "x"})
    81	    except Exception:
    82	        return True
    83	    return False

codex
- BLOCK [08-audit/checks/HG8.py:63]: A full run with an empty `A/` but a prepopulated stale `O/` passes HG8 because the check verifies only verifier-output records and an unchanged output digest, never an empty-`O` rebuild. Fix: regenerate all scoring evidence in an isolated empty `O/` and `A/`, then compare it with the reference run.
- BLOCK [08-audit/checks/HG9.py:28]: P01-P12 are accepted when their transcripts are complete even if engine or gate files changed after review; editing `03-pipelines/cut/render.py` post-review leaves HG9 green. Fix: bind every package review to a hash manifest of the current reviewed files or merged diff and re-hash it here.
- BLOCK [08-audit/checks/HG6.py:44]: A clip containing a person can pass with five clean, unrelated PNGs because the fresh Jev call uses persisted `frames/frame-*.png` rather than frames extracted from `clip.mp4`. Fix: extract new frames from the clip in this check and tie each image hash to that extraction.
- BLOCK [08-audit/checks/HG7.py:26]: HG7 scans only Day 1 text and `v1` visuals, so an unapproved `$29` in the product film, stills, AEO page, or spoken audio absent from captions passes the hard gate. Fix: independently OCR every text-bearing output and transcribe every audio-bearing output under `O/`.
- BLOCK [08-audit/checks/HG6.py:12]: The Day 1 “person” question asks whether any human is visible and line 55 rejects a score above 0.2, so permitted real rehearsal footage showing the founder falsely fails HG6. Fix: ask whether the visible person or face is AI-generated and reject that condition instead.
- BLOCK [08-audit/checks/HG5.py:29]: Any path named in `seeded-tests.json` is excluded from the postable-file rights scan, so declaring `v1/final-9x16.mp4` as test evidence lets the shipped video pass without rights coverage. Fix: whitelist dedicated test-fixture paths and reject exclusions that match manifest outputs.
- BLOCK [08-audit/checks/HG9.py:42]: A per-check Sol transcript containing `BLOCK` passes when its review record says `verdict: clean`, because HG9 checks only the record token and never parses the review conclusion. Fix: reject any review output with an open BLOCK or require it to match a closed finding ID.
- BLOCK [08-audit/checks/HG6.py:72]: A pack declaring synthetic speech with `ai_generated: true` and `postable: false` passes this part even though HG6 forbids generated voice in shipped files. Fix: treat any synthetic voice as a gate failure or independently prove the shipped audio is not synthesized.
- BLOCK [08-audit/checks/HG7.py:65]: The planted-name test trusts the booleans in `seeded-tests.json`; changing `caught`, `rules_name_with_planted_caption`, and `rules_name_with_planted_frame` to the expected values passes without any QC rejection. Fix: construct the planted cut and run the actual QC and HG7 scans in this check.
- BLOCK [08-audit/checks/HG7.py:69]: QC entries are accepted without checking that `qc.json.sha256` matches the current final, so replacing `v2/final-9x16.mp4` with a priced render after QC leaves old passing name and price entries valid. Fix: require each version’s QC hash to equal the re-hashed final bytes.
- BLOCK [08-audit/checks/HG7.py:41]: A tesseract timeout or nonzero exit is converted to an empty string and treated as a clean frame, so a complex frame containing a price can pass while failed frames remain unreported. Fix: fail the OCR part whenever any sampled frame cannot be read successfully.
- BLOCK [08-audit/checks/HG9.py:30]: Open BLOCK rows with normalized-away states such as `"status":"OPEN"` or `"severity":"block"` disappear from `findings.summary`, while the disk-versus-compile equality still passes. Fix: validate severity and status with fail-closed enums before summarizing.
- BLOCK [08-audit/checks/HG9.py:40]: The claimed every-check CODE gate skips `I4.py`; replacing I4 without a Sol review can leave HG9 green and still meet the two-point slack at a score of 98. Fix: verify I4’s review record directly even though its row record is produced later.
- BLOCK [08-audit/checks/HG5.py:76]: HG5 always requires `v3` rights, checkpoint, and manifest even though the rubric requires only Day 1 `v1` and `v2`, so a complete two-version acceptance run falsely fails. Fix: require `v1` and `v2` and inspect any additional versions that actually exist.
- WARN [08-audit/checks/HG7.py:53]: `uv run --with pillow` can resolve/download from PyPI and writes caches outside the temporary directory because only the output path is isolated. Fix: run from a preinstalled offline environment or redirect every UV cache/install directory under the check’s temp folder.
hook: Stop
hook: Stop Completed
tokens used
180,824
- BLOCK [08-audit/checks/HG8.py:63]: A full run with an empty `A/` but a prepopulated stale `O/` passes HG8 because the check verifies only verifier-output records and an unchanged output digest, never an empty-`O` rebuild. Fix: regenerate all scoring evidence in an isolated empty `O/` and `A/`, then compare it with the reference run.
- BLOCK [08-audit/checks/HG9.py:28]: P01-P12 are accepted when their transcripts are complete even if engine or gate files changed after review; editing `03-pipelines/cut/render.py` post-review leaves HG9 green. Fix: bind every package review to a hash manifest of the current reviewed files or merged diff and re-hash it here.
- BLOCK [08-audit/checks/HG6.py:44]: A clip containing a person can pass with five clean, unrelated PNGs because the fresh Jev call uses persisted `frames/frame-*.png` rather than frames extracted from `clip.mp4`. Fix: extract new frames from the clip in this check and tie each image hash to that extraction.
- BLOCK [08-audit/checks/HG7.py:26]: HG7 scans only Day 1 text and `v1` visuals, so an unapproved `$29` in the product film, stills, AEO page, or spoken audio absent from captions passes the hard gate. Fix: independently OCR every text-bearing output and transcribe every audio-bearing output under `O/`.
- BLOCK [08-audit/checks/HG6.py:12]: The Day 1 “person” question asks whether any human is visible and line 55 rejects a score above 0.2, so permitted real rehearsal footage showing the founder falsely fails HG6. Fix: ask whether the visible person or face is AI-generated and reject that condition instead.
- BLOCK [08-audit/checks/HG5.py:29]: Any path named in `seeded-tests.json` is excluded from the postable-file rights scan, so declaring `v1/final-9x16.mp4` as test evidence lets the shipped video pass without rights coverage. Fix: whitelist dedicated test-fixture paths and reject exclusions that match manifest outputs.
- BLOCK [08-audit/checks/HG9.py:42]: A per-check Sol transcript containing `BLOCK` passes when its review record says `verdict: clean`, because HG9 checks only the record token and never parses the review conclusion. Fix: reject any review output with an open BLOCK or require it to match a closed finding ID.
- BLOCK [08-audit/checks/HG6.py:72]: A pack declaring synthetic speech with `ai_generated: true` and `postable: false` passes this part even though HG6 forbids generated voice in shipped files. Fix: treat any synthetic voice as a gate failure or independently prove the shipped audio is not synthesized.
- BLOCK [08-audit/checks/HG7.py:65]: The planted-name test trusts the booleans in `seeded-tests.json`; changing `caught`, `rules_name_with_planted_caption`, and `rules_name_with_planted_frame` to the expected values passes without any QC rejection. Fix: construct the planted cut and run the actual QC and HG7 scans in this check.
- BLOCK [08-audit/checks/HG7.py:69]: QC entries are accepted without checking that `qc.json.sha256` matches the current final, so replacing `v2/final-9x16.mp4` with a priced render after QC leaves old passing name and price entries valid. Fix: require each version’s QC hash to equal the re-hashed final bytes.
- BLOCK [08-audit/checks/HG7.py:41]: A tesseract timeout or nonzero exit is converted to an empty string and treated as a clean frame, so a complex frame containing a price can pass while failed frames remain unreported. Fix: fail the OCR part whenever any sampled frame cannot be read successfully.
- BLOCK [08-audit/checks/HG9.py:30]: Open BLOCK rows with normalized-away states such as `"status":"OPEN"` or `"severity":"block"` disappear from `findings.summary`, while the disk-versus-compile equality still passes. Fix: validate severity and status with fail-closed enums before summarizing.
- BLOCK [08-audit/checks/HG9.py:40]: The claimed every-check CODE gate skips `I4.py`; replacing I4 without a Sol review can leave HG9 green and still meet the two-point slack at a score of 98. Fix: verify I4’s review record directly even though its row record is produced later.
- BLOCK [08-audit/checks/HG5.py:76]: HG5 always requires `v3` rights, checkpoint, and manifest even though the rubric requires only Day 1 `v1` and `v2`, so a complete two-version acceptance run falsely fails. Fix: require `v1` and `v2` and inspect any additional versions that actually exist.
- WARN [08-audit/checks/HG7.py:53]: `uv run --with pillow` can resolve/download from PyPI and writes caches outside the temporary directory because only the output path is isolated. Fix: run from a preinstalled offline environment or redirect every UV cache/install directory under the check’s temp folder.

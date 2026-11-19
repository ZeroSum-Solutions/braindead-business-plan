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
session id: 01a1f51b-b4c6-7380-a837-b2ba3784227a
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 08-audit/checks/A1.py
- 08-audit/checks/A2.py
- 08-audit/checks/A3.py
- 08-audit/checks/A4.py
Context: 01-plan/RUBRIC.md is the rubric (rows A1, A2, A3, A4). A check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py). Scoring is all or nothing per row. A check must recompute from bytes (re-hash, re-parse, re-run commands, re-measure) and must not trust a pipeline's own report. It must never send, post, or spend. The rows that need a person (HUMAN) must return waiting, never pass.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests the rubric asks for are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.

Limit: report at most 15 findings for this group, the most serious first. Each must name a concrete input or state that makes the check give the wrong answer, and must be a real defect in the code you can point at (a line), not a general wish. Skip the TOKEN and VERDICT lines. Output only the findings list, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect and failing input. Fix: one sentence.`
warning: Configured service tier `priority` is not advertised as supported for model `deepseek-flash` and will be omitted from requests.
codex
I’m tracing each check against the rubric and verifier primitives, then I’ll validate suspected false-pass and crash paths against the actual code.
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
/bin/zsh -c 'nl -ba 08-audit/checks/A1.py' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""A1: engine doctor exits 0, versions match the pin file, tone-map answered, golden render diff run."""
     2	import re
     3	
     4	REQUIRED = {"hyperframes": "0.9.70", "ffmpeg": "9.0.2", "ffprobe": "9.0.2", "whisper-cli": "1.9.5_2", "higgsfield": "1.2.2"}
     5	
     6	
     7	def run(ctx):
     8	    lock = ctx.json("02-stack/versions.lock.json", {})
     9	    tools = lock.get("tools", {})
    10	    d = ctx.engine("doctor", "--json", timeout=600)
    11	    try:
    12	        doc = d.json()
    13	    except ValueError:
    14	        return ctx.failed("engine doctor printed no JSON", blocker=f"exit {d.rc}: {d.out[-200:]}")
    15	    ver = doc.get("versions", {})
    16	    parts = [("doctor exit 0", d.ok, f"exit {d.rc}"), ("doctor ok flag", bool(doc.get("ok")), f"failed: {doc.get('failed')}")]
    17	    for t, want in REQUIRED.items():
    18	        pin = tools.get(t, {}).get("version")
    19	        parts.append((f"{t} pin is {want}", pin == want, f"lock says {pin}"))
    20	        got = ver.get(t, {})
    21	        parts.append((f"{t} installed matches pin", got.get("installed") == pin and got.get("ok") is True, f"installed {got.get('installed')}"))
    22	    for t in ("claude", "codex", "agy"):
    23	        got = ver.get(t, {})
    24	        parts.append((f"{t} meets its pin", got.get("ok") is True and tools.get(t, {}).get("version") is not None, f"installed {got.get('installed')} pin {got.get('pin')}"))
    25	    # independent: read the versions ourselves, not from doctor
    26	    ff = ctx.sh(["ffmpeg", "-version"])
    27	    m = re.search(r"ffmpeg version (\d+\.\d+(?:\.\d+)?)", ff.out)
    28	    parts.append(("ffmpeg -version run here", bool(m) and m.group(1) == tools.get("ffmpeg", {}).get("version"), m.group(1) if m else "no version"))
    29	    hf = ctx.sh(["higgsfield", "--version"])
    30	    m = re.search(r"higgsfield (\d+\.\d+\.\d+)", hf.out)
    31	    parts.append(("higgsfield --version run here", bool(m) and m.group(1) == tools.get("higgsfield", {}).get("version"), m.group(1) if m else "no version"))
    32	    wm = tools.get("whisper-cli", {}).get("files", [{}])[0].get("name", "")
    33	    parts.append(("whisper large-v3-turbo model named and hash-checked", "large_v3_turbo" in wm, wm))
    34	    parts.append(("tone-map answered yes or no", doc.get("tone_map_supported") in ("yes", "no"), str(doc.get("tone_map_supported"))))
    35	    g = next((c for c in doc.get("checks", []) if c.get("name") == "hyperframes-golden-diff"), {})
    36	    parts.append(("hyperframes diff against the golden render", g.get("status") == "ok" and (g.get("ssim") or {}).get("frames", 0) > 0, str(g.get("detail"))[:120]))
    37	    ctx.art("02-stack/versions.lock.json")
    38	    return ctx.all_of(parts)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'nl -ba 08-audit/checks/A2.py' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'nl -ba 08-audit/checks/A3.py' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""A3: every run folder has a manifest; re-hashing matches; an edited file fails; O/manifest.json and the index agree."""
     2	import shutil
     3	
     4	from _lib.hashing import sha256_file
     5	from verify import checklib, index as idx
     6	
     7	
     8	def run(ctx):
     9	    parts = []
    10	    mans = sorted(ctx.O.rglob("manifest.json"))
    11	    pack_mans = [m for m in mans if m.parent != ctx.O]
    12	    parts.append(("run manifests found", len(pack_mans) >= 8, f"{len(pack_mans)} manifests under O"))
    13	    needed = ("run_id", "pipeline", "inputs", "outputs", "models", "prompt_versions", "tools", "higgsfield", "ai_generated", "rights")
    14	    bad_keys, bad_hash, checked = [], [], 0
    15	    for m in pack_mans:
    16	        d = ctx.json(m, {})
    17	        miss = [k for k in needed if k not in d]
    18	        if miss:
    19	            bad_keys.append(f"{ctx.rel(m)} lacks {miss}")
    20	        base = m.parent
    21	        for side in ("inputs", "outputs"):
    22	            for e in d.get(side, []) or []:
    23	                p = e.get("path", "") if isinstance(e, dict) else ""
    24	                cand = [base / p, ctx.root / p, ctx.O / p]
    25	                f = next((c for c in cand if c.is_file()), None)
    26	                if f is None:
    27	                    if side == "outputs":
    28	                        bad_hash.append(f"{ctx.rel(m)}: {p} missing")
    29	                    continue
    30	                checked += 1
    31	                if sha256_file(f) != e.get("sha256"):
    32	                    bad_hash.append(f"{ctx.rel(m)}: {p} hash differs")
    33	    parts.append(("every manifest has the required fields", not bad_keys, "; ".join(bad_keys[:3])))
    34	    parts.append((f"re-hashing {checked} listed files matches", not bad_hash and checked > 100, "; ".join(bad_hash[:3]) or f"{checked} files re-hashed"))
    35	    for m in pack_mans[:40]:
    36	        r = ctx.engine("manifest", "verify", str(m))
    37	        if not r.ok:
    38	            parts.append((f"engine manifest verify {ctx.rel(m)}", False, r.out.strip().splitlines()[-1][:160] if r.out.strip() else f"exit {r.rc}"))
    39	            break
    40	    else:
    41	        parts.append((f"engine manifest verify on {min(len(pack_mans), 40)} manifests", True, "all exit 0"))
    42	    # planted edit: copy one pack to a temp folder, change one byte of an output, the verify must fail and name the file
    43	    tmp = checklib.tempdir("a3-")
    44	    try:
    45	        src = next((m for m in pack_mans if m.parent.name == "v1"), pack_mans[0])
    46	        dst = tmp / "pack"
    47	        shutil.copytree(src.parent, dst, ignore=shutil.ignore_patterns("*.mp4"))
    48	        d = ctx.json(src, {})
    49	        victim = next((e["path"] for e in d.get("outputs", []) if isinstance(e, dict) and (dst / e["path"]).is_file() and not e["path"].endswith(".mp4")), None)
    50	        if victim is None:
    51	            parts.append(("planted edit", False, "no small output to edit"))
    52	        else:
    53	            ok0 = ctx.engine("manifest", "verify", str(src), cache=False).ok
    54	            m2 = dst / "manifest.json"
    55	            data = (dst / victim).read_bytes()
    56	            (dst / victim).write_bytes(data + b" ")
    57	            v = ctx.sh([str(ctx.root / "bin" / "engine"), "--root", str(ctx.root), "manifest", "verify", str(m2)], cache=False)
    58	            parts.append(("a file edited after the run fails the manifest and is named", ok0 and not v.ok and victim in v.out,
    59	                          f"original exit0={ok0}; edited exit {v.rc}, names file {victim in v.out}"))
    60	    finally:
    61	        checklib.rmtree(tmp)
    62	    # O/manifest.json and review.html: relative path and SHA-256 resolve
    63	    chk = idx.check(ctx.root)
    64	    parts.append(("O/manifest.json and review.html: every link resolves by relative path and SHA-256", chk["ok"],
    65	                  f"{chk['hash_ok']} of {chk['links']} links, bad {chk['bad'][:2]}"))
    66	    ctx.art("07-outputs/acceptance-01/manifest.json", "07-outputs/acceptance-01/review.html")
    67	    return ctx.all_of(parts)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'nl -ba 08-audit/checks/A4.py' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""A4: the folder map, indexes, .gitignore and the stack and routing documents."""
     2	import json
     3	import re
     4	
     5	from _lib.hashing import sha256_file
     6	
     7	
     8	def run(ctx):
     9	    parts = []
    10	    spec = ctx.text("01-plan/SPEC.md")
    11	    i = spec.find("## 9. Folder map")
    12	    block = spec[i:i + 2500]
    13	    folders = ["02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates", "07-outputs", "08-audit", "data", "assets", "bin"]
    14	    miss = [f for f in folders if not ctx.exists(f)]
    15	    parts.append(("the SPEC 9 folders exist", not miss, f"missing {miss}"))
    16	    sub = ["02-stack/launchd", "02-stack/STACK.md", "02-stack/versions.lock.json", "02-stack/budget.json", "04-agents/routing.json", "04-agents/ROUTING.md",
    17	           "04-agents/judges", "05-brand/brand.json", "05-brand/people.json", "05-brand/safe-zones.json", "05-brand/voice.md", "05-brand/claims.md",
    18	           "05-brand/lexicon.txt", "08-audit/gate-tests", "08-audit/judge-runs", "data/_rehearsal", "assets/INDEX.json", "README.md"]
    19	    miss = [s for s in sub if not ctx.exists(s)]
    20	    parts.append(("the files and folders SPEC 9 lists exist", not miss, f"missing {miss}"))
    21	    idxd = ctx.json("assets/INDEX.json", {})
    22	    items = idxd.get("assets") if isinstance(idxd, dict) else idxd
    23	    items = items if isinstance(items, list) else list((idxd or {}).values()) if isinstance(idxd, dict) else []
    24	    ids_ok = bool(items) and all(isinstance(a, dict) and a.get("id") and a.get("sha256") for a in items)
    25	    parts.append(("assets/INDEX.json indexes every asset by ID and SHA-256", ids_ok, f"{len(items)} entries"))
    26	    av = ctx.engine("assets", "verify")
    27	    try:
    28	        avd = av.json()
    29	    except ValueError:
    30	        avd = {}
    31	    parts.append(("engine assets verify: every indexed file hashes right", av.ok and avd.get("ok") is True and avd.get("verified", 0) > 0,
    32	                  f"verified {avd.get('verified')}, missing {avd.get('missing')}"))
    33	    readme = ctx.text("README.md")
    34	    parts.append(("README.md names the folders and the verify command", all(f in readme for f in ("07-outputs", "08-audit")) and "verify" in readme, f"{len(readme)} chars"))
    35	    gi = ctx.text(".gitignore")
    36	    for pat in ("data/engine.sqlite", "assets/raw/", "assets/renders/", "04-agents/judges/*/anchors-private/"):
    37	        parts.append((f".gitignore excludes {pat}", pat in gi, ""))
    38	    # the ignore rules must actually work, asked of git itself
    39	    for path in ("data/engine.sqlite", "04-agents/judges/script/anchors-private/x.json"):
    40	        r = ctx.sh(["git", "check-ignore", "-q", path], cache=True)
    41	        parts.append((f"git ignores {path}", r.rc == 0, f"git check-ignore exit {r.rc}"))
    42	    stack = ctx.text("02-stack/STACK.md")
    43	    routing = ctx.text("04-agents/ROUTING.md")
    44	    rj = ctx.json("04-agents/routing.json", {})
    45	    tools = sorted(ctx.json("02-stack/versions.lock.json", {}).get("tools", {}))
    46	    missing_tools = [t for t in tools if t.lower() not in stack.lower() and t.replace("-cli", "") not in stack.lower()]
    47	    parts.append(("STACK.md names every pinned tool", not missing_tools, f"not named: {missing_tools}"))
    48	    models = sorted({str(m) for r in (rj.get("roles", rj) if isinstance(rj, dict) else []) for m in ([rj["roles"][r].get("model")] if isinstance(rj.get("roles"), dict) and isinstance(rj["roles"].get(r), dict) else [])})
    49	    parts.append(("ROUTING.md names a fallback for every model", "fallback" in routing.lower(), f"{len(routing)} chars"))
    50	    parts.append(("STACK.md names a fallback for the tools", "fallback" in stack.lower(), ""))
    51	    return ctx.all_of(parts)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'for f in 03-pipelines/verify/runner.py 03-pipelines/verify/ctx.py 03-pipelines/verify/checklib.py 03-pipelines/verify/codegate.py; do echo "### $f"; nl -ba "$f"; done' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
### 03-pipelines/verify/runner.py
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
### 03-pipelines/verify/ctx.py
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
### 03-pipelines/verify/checklib.py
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
### 03-pipelines/verify/codegate.py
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
The first pass found several places where the checks infer coverage from counts or substrings. I’m validating those against the engine commands and data-store behavior so each report names a state that actually slips through.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'rg -n "def (doctor|cmd_doctor|db_verify|db_scan|manifest_verify|assets_verify|assets_verify|verify_manifest|verify_assets)|counts_equal|tone_map_supported|hyperframes-golden-diff" 03-pipelines bin tests 2>/dev/null' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 exited 2 in 0ms:
03-pipelines/_lib/builtin_cli.py:42:    rep["counts_equal"] = eq
03-pipelines/_lib/builtin_cli.py:54:    _out({"counts_equal": eq, "differences": diffs, "jsonl": db_mod.jsonl_counts(_store())})
03-pipelines/doctor/cli.py:37:        "tone_map_supported": next((r["answer"] for r in results if r["name"] == "tone-map"), "no"),
03-pipelines/doctor/cli.py:38:        "golden_diff": next((r for r in results if r["name"] == "hyperframes-golden-diff"), None),
03-pipelines/doctor/cli.py:56:    print(f"tone-map support: {doc['tone_map_supported']}")
03-pipelines/doctor/checks.py:88:    name = "hyperframes-golden-diff"
03-pipelines/doctor/checks.py:191:        results.append(_res("hyperframes-golden-diff", "warn", "skipped (--skip-golden)", required=False))
03-pipelines/doctor/PIPELINE.md:18:| 2 tone-map probe | ffmpeg `zscale+tonemap` or `libplacebo` on a synthetic HDR clip | ffmpeg 9.0.2 | `tone_map_supported` yes or no | engine | none |
03-pipelines/doctor/PIPELINE.md:20:| 4 golden diff | `hyperframes diff` (ssim mean 0.92, p05 0.85, cell 0.75) | temp mp4, `golden/golden.mp4` | `hyperframes-golden-diff` row | engine | none |
03-pipelines/doctor/PIPELINE.md:30:| `tone-map` | no (the answer is reported, yes or no) | a real ffmpeg run tries `zscale+tonemap`, then `libplacebo`; `supported` only if a chain actually ran. Result goes in the output as `tone_map_supported` |
03-pipelines/doctor/PIPELINE.md:31:| `hyperframes-golden-diff` | yes | renders `golden/` (1080x1920, 2 s, 30 fps) with `hyperframes@0.9.70`, then runs `hyperframes diff` against `golden/golden.mp4`; thresholds ssim mean 0.92, p05 0.85, cell 0.75 |
03-pipelines/doctor/PIPELINE.md:40:policy, ok per tool), `tone_map_supported`, `golden_diff`, `checks`, `failed`.

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'rg -n "class Store|def (append|read|scan|count|quarantined|ensure_files)|rehearsal" 03-pipelines/_lib | head -300' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
03-pipelines/_lib/schema.py:5:`supersedes` names the old row id. `rehearsal` rows live in data/_rehearsal/ and never count as live.
03-pipelines/_lib/schema.py:40:    _f("rehearsal", "bool"),
03-pipelines/_lib/data.py:10:  * Rehearsal rows go to data/_rehearsal/ and never count as live.
03-pipelines/_lib/data.py:48:def new_id(prefix: str, idem: str | None = None, table: str = "", rehearsal: bool = False) -> str:
03-pipelines/_lib/data.py:49:    """Row id. A key-derived id is namespaced by table and by store (live or rehearsal), so the same key
03-pipelines/_lib/data.py:52:        ns = table + (":rehearsal" if rehearsal else "")
03-pipelines/_lib/data.py:88:class Store:
03-pipelines/_lib/data.py:92:        self.rehearsal_dir = self.dir / "_rehearsal"
03-pipelines/_lib/data.py:100:    def table_path(self, table: str, rehearsal: bool = False) -> Path:
03-pipelines/_lib/data.py:103:        return (self.rehearsal_dir if rehearsal else self.dir) / f"{table}.jsonl"
03-pipelines/_lib/data.py:105:    def ensure_files(self) -> None:
03-pipelines/_lib/data.py:106:        """Create an empty JSONL file for every table (live) and the rehearsal folder."""
03-pipelines/_lib/data.py:108:        self.rehearsal_dir.mkdir(parents=True, exist_ok=True)
03-pipelines/_lib/data.py:162:    def quarantined(self, table: str) -> list[dict]:
03-pipelines/_lib/data.py:233:    def append(self, table: str, row: dict, *, rehearsal: bool = False,
03-pipelines/_lib/data.py:239:        if "rehearsal" in row and not isinstance(row["rehearsal"], bool):
03-pipelines/_lib/data.py:240:            raise schema.ValidationError(table, ["field 'rehearsal' must be bool"])
03-pipelines/_lib/data.py:241:        if row.get("rehearsal") is False and rehearsal:
03-pipelines/_lib/data.py:242:            raise ValueError(f"{table}: payload says rehearsal=false but the call routes to the rehearsal store")
03-pipelines/_lib/data.py:243:        rehearsal = bool(rehearsal or row.get("rehearsal"))      # a payload flag routes the row too
03-pipelines/_lib/data.py:244:        row.pop("rehearsal", None)
03-pipelines/_lib/data.py:248:        row.setdefault("id", new_id(t.prefix, idem, table, rehearsal))
03-pipelines/_lib/data.py:253:        if rehearsal:
03-pipelines/_lib/data.py:254:            row["rehearsal"] = True
03-pipelines/_lib/data.py:260:        path = self.table_path(table, rehearsal)
03-pipelines/_lib/data.py:286:    def find_idem(self, table: str, key: str, *, rehearsal: bool = False) -> dict | None:
03-pipelines/_lib/data.py:288:        path = self.table_path(table, rehearsal)
03-pipelines/_lib/data.py:293:    def correct(self, table: str, old_id: str, changes: dict, *, rehearsal: bool = False,
03-pipelines/_lib/data.py:298:        rehearsal). A second correction of an already-superseded row raises `StaleCorrection`; correct
03-pipelines/_lib/data.py:302:                hit = self.find_idem(table, idempotency_key, rehearsal=rehearsal)
03-pipelines/_lib/data.py:305:            old = self.get(table, old_id, rehearsal=rehearsal)
03-pipelines/_lib/data.py:307:                raise KeyError(f"{table}: no {'rehearsal ' if rehearsal else ''}row {old_id!r}")
03-pipelines/_lib/data.py:308:            newer = [r["id"] for r in self.read(table, rehearsal=rehearsal) if r.get("supersedes") == old_id]
03-pipelines/_lib/data.py:312:                   if k not in ("id", "created_at", "idempotency_key", "supersedes", "rehearsal")}
03-pipelines/_lib/data.py:313:            new.update({k: v for k, v in changes.items() if k != "rehearsal"})
03-pipelines/_lib/data.py:315:            return self.append(table, new, rehearsal=rehearsal, idempotency_key=idempotency_key)
03-pipelines/_lib/data.py:329:    def verify_audit_chain(self, rehearsal: bool = False) -> tuple[bool, str]:
03-pipelines/_lib/data.py:332:        path = self.table_path("audit", rehearsal)
03-pipelines/_lib/data.py:392:        """A row's rehearsal flag must match the store it sits in (live rows never carry the flag)."""
03-pipelines/_lib/data.py:393:        in_rehearsal = path.parent == self.rehearsal_dir
03-pipelines/_lib/data.py:394:        if bool(row.get("rehearsal")) == in_rehearsal:
03-pipelines/_lib/data.py:396:        return ["rehearsal row in the live file" if not in_rehearsal
03-pipelines/_lib/data.py:397:                else "row in the rehearsal folder is not flagged rehearsal"]
03-pipelines/_lib/data.py:399:    def read(self, table: str, *, rehearsal: bool | None = False) -> list[dict]:
03-pipelines/_lib/data.py:400:        """Valid rows. rehearsal False = live only, True = rehearsal only, None = both."""
03-pipelines/_lib/data.py:402:        for flag in ((False,) if rehearsal is False else (True,) if rehearsal is True else (False, True)):
03-pipelines/_lib/data.py:408:    def current(self, table: str, *, rehearsal: bool | None = False) -> list[dict]:
03-pipelines/_lib/data.py:410:        rows = self.read(table, rehearsal=rehearsal)
03-pipelines/_lib/data.py:414:    def get(self, table: str, row_id: str, *, rehearsal: bool | None = None) -> dict | None:
03-pipelines/_lib/data.py:415:        for r in self.read(table, rehearsal=rehearsal):
03-pipelines/_lib/data.py:420:    def count(self, table: str, *, rehearsal: bool | None = False) -> int:
03-pipelines/_lib/data.py:421:        return len(self.read(table, rehearsal=rehearsal))
03-pipelines/_lib/data.py:423:    def counts(self, *, rehearsal: bool | None = False) -> dict[str, int]:
03-pipelines/_lib/data.py:424:        return {t: self.count(t, rehearsal=rehearsal) for t in schema.TABLE_NAMES}
03-pipelines/_lib/data.py:427:    def scan(self, table: str, *, rehearsal: bool = False) -> ScanReport:
03-pipelines/_lib/data.py:428:        path = self.table_path(table, rehearsal)
03-pipelines/_lib/data.py:439:    def repair(self, table: str, *, rehearsal: bool = False) -> dict:
03-pipelines/_lib/data.py:441:        path = self.table_path(table, rehearsal)
03-pipelines/_lib/data.py:486:def append(table: str, row: dict, **kw: Any) -> AppendResult:
03-pipelines/_lib/data.py:490:def read(table: str, **kw: Any) -> list[dict]:
03-pipelines/_lib/runlog.py:31:    rehearsal: bool = False
03-pipelines/_lib/runlog.py:46:        self.store.append("runs", self._row("start", "started"), rehearsal=self.rehearsal,
03-pipelines/_lib/runlog.py:59:        return self.store.append("runs", row, rehearsal=self.rehearsal, idempotency_key=key).row
03-pipelines/_lib/runlog.py:67:        return self.store.append("runs", row, rehearsal=self.rehearsal,
03-pipelines/_lib/runlog.py:72:          rehearsal: bool = False, slot_date: str | None = None) -> RunHandle:
03-pipelines/_lib/runlog.py:73:    h = RunHandle(run_id or new_run_id(pipeline), pipeline, step, store or default_store(), rehearsal, slot_date)
03-pipelines/_lib/runlog.py:94:    """Audit every model_call row (live and rehearsal). `ok` is true only when nothing is wrong."""
03-pipelines/_lib/runlog.py:100:    for row in store.read("runs", rehearsal=None):
03-pipelines/_lib/assets.py:44:              run_id: str | None = None, rehearsal: bool = False, store: Store | None = None) -> dict:
03-pipelines/_lib/assets.py:60:    res = store.append("assets", row, rehearsal=rehearsal, idempotency_key=f"sha256:{digest}")
03-pipelines/_lib/assets.py:61:    if not rehearsal:
03-pipelines/_lib/tests/test_review_fixes.py:263:    def test_same_idempotency_key_in_live_and_rehearsal_rebuilds(self):
03-pipelines/_lib/tests/test_review_fixes.py:265:        b = self.store.append("creators", creator("a"), idempotency_key="same-key", rehearsal=True)
03-pipelines/_lib/tests/test_review_fixes.py:268:        self.assertEqual(rep["tables"]["creators"], {"live": 1, "rehearsal": 1})
03-pipelines/_lib/tests/test_review_fixes.py:276:        self.store.append("creators", dict(row), rehearsal=True)
03-pipelines/_lib/tests/test_review_fixes.py:281:    def test_rehearsal_correction_never_hides_the_live_predecessor(self):
03-pipelines/_lib/tests/test_review_fixes.py:285:        self.store.append("creators", reh, rehearsal=True)
03-pipelines/_lib/tests/test_review_fixes.py:295:    def test_payload_rehearsal_flag_routes_to_the_rehearsal_store(self):
03-pipelines/_lib/tests/test_review_fixes.py:297:        row["rehearsal"] = True
03-pipelines/_lib/tests/test_review_fixes.py:299:        self.assertTrue(res.row["rehearsal"])
03-pipelines/_lib/tests/test_review_fixes.py:301:        self.assertEqual(self.store.count("creators", rehearsal=True), 1)
03-pipelines/_lib/tests/test_review_fixes.py:303:    def test_payload_says_live_but_call_says_rehearsal_is_rejected(self):
03-pipelines/_lib/tests/test_review_fixes.py:305:        row["rehearsal"] = False
03-pipelines/_lib/tests/test_review_fixes.py:307:            self.store.append("creators", row, rehearsal=True)
03-pipelines/_lib/tests/test_review_fixes.py:313:        row.update(id="crt_x", created_at="2026-11-19T00:00:00.000Z", rehearsal=True)
03-pipelines/_lib/tests/test_review_fixes.py:317:        self.assertIn("rehearsal row in the live file", self.store.scan("creators").bad_lines[0][1])
03-pipelines/_lib/tests/test_review_fixes.py:447:    def test_rehearsal_spend_still_counts_against_the_caps(self):
03-pipelines/_lib/tests/test_review_fixes.py:449:                      rehearsal=True, store=self.store)
03-pipelines/_lib/tests/test_data.py:1:"""A2: JSONL tables, concurrent writers, torn-tail quarantine, idempotency, rehearsal, audit chain."""
03-pipelines/_lib/tests/test_data.py:118:    def test_rehearsal_rows_are_separate_and_not_live(self):
03-pipelines/_lib/tests/test_data.py:120:        self.store.append("creators", creator("rehearsal-1"), rehearsal=True)
03-pipelines/_lib/tests/test_data.py:121:        self.store.append("creators", creator("rehearsal-2"), rehearsal=True)
03-pipelines/_lib/tests/test_data.py:123:        self.assertEqual(self.store.count("creators", rehearsal=True), 2)
03-pipelines/_lib/tests/test_data.py:124:        self.assertEqual(self.store.count("creators", rehearsal=None), 3)
03-pipelines/_lib/tests/test_data.py:125:        self.assertTrue((self.store.rehearsal_dir / "creators.jsonl").is_file())
03-pipelines/_lib/tests/test_data.py:126:        self.assertNotIn(b"rehearsal-1", self.store.table_path("creators").read_bytes())
03-pipelines/_lib/tests/test_db.py:16:            self.store.append("creators", creator(f"r{i}"), rehearsal=True)
03-pipelines/_lib/tests/test_db.py:30:        self.assertEqual(before["creators"], {"live": 9, "rehearsal": 3})
03-pipelines/_lib/tests/test_db.py:39:    def test_live_view_hides_rehearsal_and_superseded_rows(self):
03-pipelines/_lib/tests/test_db.py:47:        self.assertEqual(n, 8, "7 plain + the corrected row; the superseded and 3 rehearsal rows are hidden")
03-pipelines/_lib/builtin_cli.py:45:    rep["rows_rehearsal"] = sum(t["rehearsal"] for t in rep["tables"].values())
03-pipelines/_lib/builtin_cli.py:71:            r = st.scan(t, rehearsal=flag)
03-pipelines/_lib/builtin_cli.py:73:                reps.append({"table": t, "rehearsal": flag, "rows": r.rows, "bad_lines": r.bad_lines,
03-pipelines/_lib/builtin_cli.py:83:    res = [st.repair(t, rehearsal=r) for t in tables for r in (False, True) if st.table_path(t, r).exists()]
03-pipelines/_lib/builtin_cli.py:100:        res = _store().append(a.table, row, rehearsal=a.rehearsal, idempotency_key=a.key)
03-pipelines/_lib/builtin_cli.py:109:    rows = _store().read(a.table, rehearsal={"live": False, "rehearsal": True, "both": None}[a.which])
03-pipelines/_lib/builtin_cli.py:116:    _out({"live": st.counts(rehearsal=False), "rehearsal": st.counts(rehearsal=True)})
03-pipelines/_lib/builtin_cli.py:142:                                    timeout=a.timeout, rehearsal=a.rehearsal)
03-pipelines/_lib/builtin_cli.py:156:                              rehearsal=a.rehearsal)
03-pipelines/_lib/builtin_cli.py:292:    ap.add_argument("--rehearsal", action="store_true")
03-pipelines/_lib/builtin_cli.py:296:    rd.add_argument("--which", choices=("live", "rehearsal", "both"), default="live")
03-pipelines/_lib/builtin_cli.py:299:    s.add_parser("counts", help="row counts per table, live and rehearsal").set_defaults(func=_data_counts)
03-pipelines/_lib/builtin_cli.py:316:    c.add_argument("--rehearsal", action="store_true")
03-pipelines/_lib/builtin_cli.py:330:    g.add_argument("--rehearsal", action="store_true")
03-pipelines/_lib/secrets_scan.py:63:def scan_text(text: str) -> list[Hit]:
03-pipelines/_lib/secrets_scan.py:104:def scan_file(path) -> list[Hit]:
03-pipelines/_lib/secrets_scan.py:119:def scan_tree(root, *, skip_dirs=SKIP_DIRS) -> list[tuple[str, Hit]]:
03-pipelines/_lib/budget.py:52:    Rehearsal rows count too: a rehearsal render still spends real money, so no spend row hides in the
03-pipelines/_lib/budget.py:53:    rehearsal store."""
03-pipelines/_lib/budget.py:59:    for r in store.current("spend", rehearsal=None):
03-pipelines/_lib/budget.py:74:    return round(sum(r["amount"] for r in store.current("spend", rehearsal=None)
03-pipelines/_lib/budget.py:125:           package: str | None = None, rehearsal: bool = False, store: Store | None = None,
03-pipelines/_lib/budget.py:141:            hit = store.find_idem("spend", key, rehearsal=rehearsal)
03-pipelines/_lib/budget.py:148:        return store.append("spend", row, rehearsal=rehearsal, idempotency_key=key).row
03-pipelines/_lib/manifest.py:38:                internal_rehearsal: bool = False, job_ids: list[str] | None = None) -> dict:
03-pipelines/_lib/manifest.py:46:    if internal_rehearsal:
03-pipelines/_lib/manifest.py:47:        r["internal_rehearsal"] = True
03-pipelines/_lib/manifest.py:103:    internal_rehearsal: bool = False
03-pipelines/_lib/manifest.py:146:            "internal_rehearsal": self.internal_rehearsal or bool(self.rights.get("internal_rehearsal")),
03-pipelines/_lib/models.py:243:                   model: str, approved_ref: str | None, rehearsal: bool, store: Store) -> None:
03-pipelines/_lib/models.py:251:                      run_id=run_id, approved_ref=approved_ref, rehearsal=rehearsal, store=store,
03-pipelines/_lib/models.py:258:               step: str = "call", timeout: float = 300.0, rehearsal: bool = False,
03-pipelines/_lib/models.py:289:                       approved_ref=approved_ref, rehearsal=rehearsal, store=store)
03-pipelines/_lib/models.py:291:    h = handle or runlog.begin(pipeline, step, run_id=run_id, store=store, rehearsal=rehearsal)
03-pipelines/_lib/models.py:320:                         ok: bool = True, error: str | None = None, rehearsal: bool = False,
03-pipelines/_lib/models.py:333:                       approved_ref=approved_ref, rehearsal=rehearsal, store=store)
03-pipelines/_lib/models.py:335:    h = handle or runlog.begin(pipeline, step, run_id=run_id, store=store, rehearsal=rehearsal)
03-pipelines/_lib/db.py:4:Each table has the declared columns plus `rehearsal` (0/1) and `raw` (the full row as JSON).
03-pipelines/_lib/db.py:5:Views `live_<table>` hide rehearsal rows and the live rows a later live row supersedes (a rehearsal
03-pipelines/_lib/db.py:6:row never hides a live one). The primary key is (id, rehearsal).
03-pipelines/_lib/db.py:30:        if f.name == "rehearsal":
03-pipelines/_lib/db.py:33:    cols.append('"rehearsal" INTEGER NOT NULL DEFAULT 0')
03-pipelines/_lib/db.py:35:    cols.append('PRIMARY KEY ("id", "rehearsal")')          # the same id may exist once per store
03-pipelines/_lib/db.py:39:             f'CREATE VIEW "live_{t.name}" AS SELECT * FROM "{t.name}" WHERE rehearsal = 0 '
03-pipelines/_lib/db.py:40:             f'AND id NOT IN (SELECT supersedes FROM "{t.name}" WHERE supersedes IS NOT NULL AND rehearsal = 0)']
03-pipelines/_lib/db.py:70:            names = [f.name for f in t.all_fields() if f.name != "rehearsal"] + ["rehearsal", "raw"]
03-pipelines/_lib/db.py:88:            report["tables"][t.name] = {"live": inserted[False], "rehearsal": inserted[True]}
03-pipelines/_lib/db.py:115:            live = con.execute(f'SELECT COUNT(*) FROM "{name}" WHERE rehearsal = 0').fetchone()[0]
03-pipelines/_lib/db.py:116:            reh = con.execute(f'SELECT COUNT(*) FROM "{name}" WHERE rehearsal = 1').fetchone()[0]
03-pipelines/_lib/db.py:117:            out[name] = {"live": live, "rehearsal": reh}
03-pipelines/_lib/db.py:125:    return {name: {"live": store.count(name, rehearsal=False), "rehearsal": store.count(name, rehearsal=True)}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 02-stack/versions.lock.json; printf '\\n'; find 07-outputs/acceptance-01 -maxdepth 4 -type f -name manifest.json -print | sort; printf '\\n'; find 07-outputs/acceptance-01 -maxdepth 3 -type d -print | sort; printf '\\n'; find assets -maxdepth 3 -type f -print | sort | head -200" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	{
     2	  "schema_version": 1,
     3	  "pinned_on": "2026-11-19",
     4	  "note": "engine doctor compares each installed tool with this file. Policies: exact, prefix, min. A person changes a pin; agents do not.",
     5	  "tools": {
     6	    "hyperframes": {
     7	      "version": "0.9.70", "policy": "exact",
     8	      "probe": {"kind": "cmd", "argv": ["npx", "--yes", "hyperframes@0.9.70", "--version"], "regex": "^(\\d+\\.\\d+\\.\\d+)", "timeout": 120},
     9	      "role": "HTML to video render and `hyperframes diff`; always call it as hyperframes@0.9.70"
    10	    },
    11	    "ffmpeg": {
    12	      "version": "9.0.2", "policy": "exact",
    13	      "probe": {"kind": "cmd", "argv": ["ffmpeg", "-version"], "regex": "ffmpeg version (\\d+\\.\\d+(?:\\.\\d+)?)"},
    14	      "role": "encode, mux, loudness, frame QC"
    15	    },
    16	    "ffprobe": {
    17	      "version": "9.0.2", "policy": "exact",
    18	      "probe": {"kind": "cmd", "argv": ["ffprobe", "-version"], "regex": "ffprobe version (\\d+\\.\\d+(?:\\.\\d+)?)"},
    19	      "role": "decode check before any file is published"
    20	    },
    21	    "whisper-cli": {
    22	      "version": "1.9.5_2", "policy": "exact",
    23	      "probe": {"kind": "realpath", "exe": "whisper-cli", "regex": "whisper\\.cpp/([^/]+)/"},
    24	      "files": [
    25	        {"name": "model_large_v3_turbo", "glob": "~/.cache/high-frequency/weights/ggerganov/whisper.cpp/*/ggml-large-v3-turbo.bin",
    26	         "bytes": 1624555275, "sha256": "1fc70f774d38eb169993ac391eea357ef47c88757ef72ee5943879b7e8e2bc69"}
    27	      ],
    28	      "role": "word-level captions; model large-v3-turbo"
    29	    },
    30	    "higgsfield": {
    31	      "version": "1.2.2", "policy": "exact",
    32	      "probe": {"kind": "cmd", "argv": ["higgsfield", "--version"], "regex": "higgsfield (\\d+\\.\\d+\\.\\d+)"},
    33	      "role": "image and video generation on subscription credits; `generate cost` before every job"
    34	    },
    35	    "claude": {
    36	      "version": "2.1.328", "policy": "min",
    37	      "probe": {"kind": "cmd", "argv": ["claude", "--version"], "regex": "^(\\d+\\.\\d+\\.\\d+)"},
    38	      "role": "Claude models on the Max subscription (`claude -p`)"
    39	    },
    40	    "codex": {
    41	      "version": "0.170.0", "policy": "min",
    42	      "probe": {"kind": "cmd", "argv": ["codex", "--version"], "regex": "codex-cli (\\d+\\.\\d+\\.\\d+)"},
    43	      "role": "GPT-6.1 Sol review and scoring (`codex exec ... < /dev/null`)"
    44	    },
    45	    "agy": {
    46	      "version": "1.5.12", "policy": "min",
    47	      "probe": {"kind": "cmd", "argv": ["agy", "--version"], "regex": "^(\\d+\\.\\d+\\.\\d+)"},
    48	      "role": "Gemini 4 Carbon second opinion (`agy -p`)"
    49	    },
    50	    "python": {
    51	      "version": "3.12", "policy": "prefix",
    52	      "probe": {"kind": "python", "regex": "(.*)"},
    53	      "role": "engine runtime, started by uv"
    54	    },
    55	    "uv": {
    56	      "version": "0.13.7", "policy": "min",
    57	      "probe": {"kind": "cmd", "argv": ["uv", "--version"], "regex": "uv (\\d+\\.\\d+\\.\\d+)"},
    58	      "role": "runs bin/engine with Python 3.12"
    59	    },
    60	    "node": {
    61	      "version": "24.22.1", "policy": "min",
    62	      "probe": {"kind": "cmd", "argv": ["node", "--version"], "regex": "v(\\d+\\.\\d+\\.\\d+)"},
    63	      "role": "runs HyperFrames"
    64	    }
    65	  }
    66	}

find: 07-outputs/acceptance-01: No such file or directory

find: 07-outputs/acceptance-01: No such file or directory

find: assets: No such file or directory

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"def (check|build)|manifest.json|assets/INDEX|unindexed|missing\" 03-pipelines/verify/index.py 03-pipelines -g '*.py' | head -400" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
03-pipelines/verify/index.py:1:"""The offline review index: `O/review.html` and `O/manifest.json`.
03-pipelines/verify/index.py:9:`score.json` is not linked (it holds this index's result); `manifest.json` carries `o_digest`, the digest of O.
03-pipelines/verify/index.py:24:SKIP_NAMES = {"review.html", "manifest.json", ".DS_Store"}
03-pipelines/verify/index.py:167:def build(root: Path, phase: int = 1, summary: dict | None = None, waiting: list[dict] | None = None) -> dict:
03-pipelines/verify/index.py:195:    atomic_write_json(O / "manifest.json", manifest)
03-pipelines/verify/index.py:221:def check(root: Path) -> dict:
03-pipelines/verify/index.py:225:    page, man = O / "review.html", O / "manifest.json"
03-pipelines/verify/index.py:229:        res["bad"].append("review.html or manifest.json is missing")
03-pipelines/verify/index.py:234:        res["bad"].append("manifest.json is not JSON")
03-pipelines/aeo/lint.py:118:def check_evidence(page_dir: Path, out_root: Path) -> dict:
03-pipelines/aeo/lint.py:126:            problem = f"snapshot file missing: {e.get('snapshot')}"
03-pipelines/aeo/lint.py:137:            problem = problem or "fetched date missing"
03-pipelines/aeo/lint.py:185:        "index.html missing or stale; run engine aeo build")
03-pipelines/aeo/lint.py:191:    add("schema.jsonld matches page.md", have_ld == graph, "schema.jsonld missing or stale")
03-pipelines/aeo/lint.py:196:    add("JSON-LD blocks inside index.html (one per node)", in_html == graph["@graph"], "script blocks missing or different")
03-pipelines/aeo/lint.py:205:        f"@id={o.get('@id')} name={o.get('name')} logo={'ok' if logo_ok else 'missing'} sameAs={o.get('sameAs')}")
03-pipelines/aeo/lint.py:231:    add("evidence.md and claims.md exist", ev_md.is_file() and cl_md.is_file() and bool(ev) and bool(claims), "missing or empty")
03-pipelines/aeo/tracker.py:5:  * A missing engine stays missing: its rows carry status "missing" and null fields, and its summary
03-pipelines/aeo/tracker.py:74:def missing_rows(engine: str, prompts: dict[int, dict], observed_at: datetime, reason: str, kind: str) -> list[dict]:
03-pipelines/aeo/tracker.py:75:    return [observation(engine, pid, None, status="missing", observed_at=observed_at, raw_path=None, kind=kind,
03-pipelines/aeo/tracker.py:108:def check_expected(summary: dict) -> list[dict]:
03-pipelines/aeo/tracker.py:110:    summary fails (it is missing, not zero)."""
03-pipelines/aeo/tracker.py:116:                out.append({"engine": eng, "metric": k, "expected": f"{x}/{n}", "observed": "missing", "pass": False})
03-pipelines/aeo/tracker.py:126:# ---- summaries that keep missing missing -------------------------------------------------------
03-pipelines/aeo/tracker.py:132:        st = {s: sum(1 for o in rows if o["status"] == s) for s in ("ok", "missing", "error")}
03-pipelines/aeo/tracker.py:136:            d.update(state="missing" if st["missing"] or not rows else "error", observed=0, visible=None,
03-pipelines/aeo/tracker.py:146:                     not_observed=st["missing"] + st["error"])
03-pipelines/aeo/tracker.py:164:    or an omitted prompt is never scored as an observed 0 or 1: it becomes a missing row, with the
03-pipelines/aeo/tracker.py:181:    missing: dict[int, str] = {}
03-pipelines/aeo/tracker.py:185:            missing[pid] = f"capture {path.name} has no answer for prompt {pid}"
03-pipelines/aeo/tracker.py:187:            missing[pid] = f"capture {path.name} has {len(rows)} answers for prompt {pid}; not scored"
03-pipelines/aeo/tracker.py:189:            missing[pid] = f"capture {path.name} has a blank answer for prompt {pid}; not scored"
03-pipelines/aeo/tracker.py:194:    return {"answers": answers, "missing": missing, "ignored_ids": sorted(set(extra))}
03-pipelines/aeo/tracker.py:201:    recorded as missing for every prompt. Returns observation rows."""
03-pipelines/aeo/tracker.py:213:                log(f"{eng}: no capture file given; recording missing for {len(prompts)} prompts")
03-pipelines/aeo/tracker.py:214:                obs += missing_rows(eng, prompts, now, f"{eng} needs a browser capture (--ui {eng}=FILE); none supplied",
03-pipelines/aeo/tracker.py:219:            for pid in capture["missing"]:
03-pipelines/aeo/tracker.py:220:                obs += missing_rows(eng, {pid: prompts[pid]}, now, capture["missing"][pid], "track")
03-pipelines/aeo/tracker.py:232:            obs += missing_rows(eng, prompts, now, f"unknown engine {eng}", "track")
03-pipelines/aeo/cli.py:19:                   help="replay without this engine (shows that a missing engine stays missing)")
03-pipelines/aeo/cli.py:23:                   help="browser capture (raw JSON like the baseline) for a UI engine; without one the engine is recorded missing")
03-pipelines/aeo/cli.py:47:    p.add_argument("--require-tick", action="store_true", help="also fail while a person's tick is missing")
03-pipelines/aeo/cli.py:74:    p = sub.add_parser("package", help="write review.json, rights.json, HUMAN-needed.json and manifest.json for the aeo output folder")
03-pipelines/aeo/cli.py:116:    demo_engines = list(tracker.EXPECTED) + ["chatgpt"]          # chatgpt was not part of the UI replay: stays missing
03-pipelines/aeo/tests/test_aeo_tracker.py:1:"""Baseline replay denominators, missing stays missing, and gap ranking."""
03-pipelines/aeo/tests/test_aeo_tracker.py:22:    def test_missing_engine_fails_the_check_and_is_not_zero(self):
03-pipelines/aeo/tests/test_aeo_tracker.py:27:        self.assertTrue(all(c["observed"] == "missing" and not c["pass"] for c in miss))
03-pipelines/aeo/tests/test_aeo_tracker.py:35:    def test_summary_keeps_missing_missing(self):
03-pipelines/aeo/tests/test_aeo_tracker.py:38:        self.assertEqual(out["perplexity"]["state"], "missing")
03-pipelines/aeo/tests/test_aeo_tracker.py:46:        rows = tracker.missing_rows("google_ai_mode", {1: {}, 2: {}}, datetime(2026, 11, 19, tzinfo=timezone.utc), "no capture", "missing")
03-pipelines/aeo/tests/test_aeo_tracker.py:48:        self.assertEqual(out["google_ai_mode"]["state"], "missing")
03-pipelines/aeo/tests/test_aeo_review_fixes.py:94:        self.assertEqual(got["missing"], {})
03-pipelines/aeo/tests/test_aeo_review_fixes.py:96:    def test_blank_duplicate_and_absent_prompts_are_missing_not_scored(self):
03-pipelines/aeo/tests/test_aeo_review_fixes.py:103:        self.assertEqual(sorted(got["missing"]), [2, 3, 4])
03-pipelines/aeo/tests/test_aeo_review_fixes.py:104:        self.assertIn("blank", got["missing"][2])
03-pipelines/aeo/tests/test_aeo_review_fixes.py:105:        self.assertIn("2 answers", got["missing"][3])
03-pipelines/aeo/tests/test_aeo_review_fixes.py:106:        self.assertIn("no answer", got["missing"][4])
03-pipelines/aeo/tests/test_aeo_review_fixes.py:109:    def test_run_live_turns_a_bad_capture_into_missing_rows(self):
03-pipelines/aeo/tests/test_aeo_review_fixes.py:115:        self.assertTrue(all(o["status"] == "missing" for o in obs), [(o["prompt_id"], o["status"]) for o in obs])
03-pipelines/aeo/tests/test_aeo_review_fixes.py:117:        self.assertEqual(out["google_ai_mode"]["state"], "missing")
03-pipelines/aeo/claimcheck.py:27:wording says a little more or less than the quote), or unsupported (a fact is missing from the quotes, or contradicts them).
03-pipelines/aeo/claimcheck.py:149:    "partial", an unrecognised verdict, a missing verdict and a stale verdict all leave the claim unsourced."""
03-pipelines/aeo/build.py:56:def build_all(out: Path, *, preview_origin: str) -> dict:
03-pipelines/aeo/pagebuild.py:54:            raise PageError(f"front matter is missing {k!r}")
03-pipelines/aeo/package.py:1:"""engine aeo package: review.json, rights.json, HUMAN-needed.json and manifest.json for the AEO output folder.
03-pipelines/aeo/package.py:77:    skip = {"manifest.json"}
03-pipelines/qc/tick.py:12:`verify_tick` returns {"ok", "reasons", "digest", "approver", "approval_id"}; it never raises on a missing or forged ledger.
03-pipelines/qc/cli.py:17:    finished = (pack / "manifest.json").exists()
03-pipelines/qc/cli.py:18:    # A finished version is immutable: its qc.json is hashed in manifest.json. A re-run of the checks never touches it; it writes a
03-pipelines/qc/tests/test_checks.py:148:    def test_missing_proxy_fails_and_oversize_proxy_fails(self):
03-pipelines/qc/tests/test_checks.py:188:    def test_contrast_uses_each_frame_and_fails_on_a_missing_read(self):
03-pipelines/qc/tests/test_checks.py:316:    def test_missing_take_is_a_problem(self):
03-pipelines/qc/tests/test_checks.py:364:    def test_excerpt_residual_or_missing_record_fails(self):
03-pipelines/qc/checks.py:64:            png.unlink(missing_ok=True)
03-pipelines/qc/checks.py:89:        out.append(chk("container.proxy", "D1", "proxy 4 MB or less, 480 wide", False, "proxy-480.mp4 is missing", "4000000 bytes"))
03-pipelines/qc/checks.py:248:        return chk("captions.vtt", "D3", "captions.vtt matches the shipped cues", False, "captions.vtt is missing", "same as the cues")
03-pipelines/qc/checks.py:264:        return [chk("captions.schedule", "D3", "caption-schedule.json present and non-empty", False, "missing", "present"),
03-pipelines/qc/checks.py:354:    png.unlink(missing_ok=True)
03-pipelines/qc/checks.py:568:    simply missing from the record are all problems."""
03-pipelines/qc/checks.py:644:    ocr_missing = any(f.startswith("ocr") for f in frame_findings)
03-pipelines/qc/checks.py:650:           chk("rules.promise", "D6", "rule 2: no promise or banned phrase", not promise and not ocr_missing, f"{len(promise)} hits", "0", json.dumps(promise)[:300]),
03-pipelines/qc/checks.py:651:           chk("rules.price", "D6", "rule 3: no price shown", not price_hits and not ocr_missing, f"{len(price_hits)} hits", "0", json.dumps(price_hits)[:300]),
03-pipelines/qc/checks.py:652:           chk("rules.name", "D6", "rule 6: no withheld product name", not name_hits and not ocr_missing, f"{len(name_hits)} hits", "0", json.dumps(name_hits)[:300])]
03-pipelines/qc/runner.py:133:        png.unlink(missing_ok=True)
03-pipelines/email/preflight.py:122:        st_, d = "fail", "no restrictive 'all' (neutral or missing)"
03-pipelines/email/preflight.py:238:            return _chk("Unsubscribe headers", "fail", "cold mail needs List-Unsubscribe (https and mailto) and List-Unsubscribe-Post: missing " + ", ".join(miss))
03-pipelines/gate/envelope.py:90:def build(request: dict, *, action: str, base: Path | None = None) -> dict:
03-pipelines/gate/envelope.py:91:    """The envelope for a request. Raises EnvelopeError when anything needed is missing or malformed."""
03-pipelines/gate/envelope.py:98:            raise EnvelopeError(f"request is missing {k!r}")
03-pipelines/product/tick.py:45:    return {a: (sha256_file(dest / n) if (dest / n).is_file() else "missing") for a, n in build.OUT_NAMES.items()}
03-pipelines/judge/runs.py:38:        raise core.JudgeError(f"{p} is missing")
03-pipelines/judge/runs.py:48:        raise core.JudgeError(f"{p} is missing")
03-pipelines/judge/runs.py:70:            raise core.JudgeError(f"{type_}: slop control {s['id']} missing at {src}")
03-pipelines/judge/runs.py:296:    missing = sorted(set(expected) - returned)
03-pipelines/judge/runs.py:297:    core.narrow_pack(pdir, missing)
03-pipelines/judge/runs.py:428:        return False, ["the pack behind this verdict is missing"]
03-pipelines/judge/runs.py:466:        missing = [e for e in need if e not in latest]
03-pipelines/judge/runs.py:468:        all_pass = bool(latest) and not failing and not missing and bool(need)
03-pipelines/judge/runs.py:472:                    "required": need, "missing_required": missing, "failing_examples": failing,
03-pipelines/email/suppress.py:33:def check(store: Store, root, ref: str, *, env: dict | None = None) -> dict | None:
03-pipelines/email/evidence.py:29:def check(out_dir: Path, emls: list[Path]) -> dict:
03-pipelines/email/evidence.py:45:                row["problems"].append(f"snapshot missing: {page['file']}")
03-pipelines/email/evidence.py:59:def build_index(out_dir: Path, pages: list[dict]) -> dict:
03-pipelines/email/eml.py:116:def build(src: dict, footers: dict) -> bytes:
03-pipelines/measure/verify.py:23:def check_joins(store: Store, rehearsal: bool) -> dict:
03-pipelines/measure/verify.py:49:def check_coverage(store: Store, rehearsal: bool, min_posts: int = MIN_POSTS, *, demo: bool | None = None) -> dict:
03-pipelines/measure/verify.py:69:def check_metric_fields(store: Store, rehearsal: bool, *, demo: bool | None = None) -> dict:
03-pipelines/measure/verify.py:115:def check_unavailable(store: Store, rehearsal: bool, *, demo: bool | None = None) -> dict:
03-pipelines/measure/verify.py:116:    """A missing metric is null and says so; never zero. Counts how many show 'unavailable'.
03-pipelines/measure/verify.py:130:    return _c("a missing metric is 'unavailable', never zero", (n_un > 0 or not demo) and not zeros,
03-pipelines/measure/verify.py:131:              f"{n_un} unavailable cells in read rows; zeros standing in for a missing read: {len(zeros)}", unavailable=n_un, zeros=zeros)
03-pipelines/measure/verify.py:134:def check_windows(store: Store, rehearsal: bool, now: datetime | None = None, *, demo: bool | None = None) -> dict:
03-pipelines/measure/verify.py:172:def check_dedupe_and_conflicts(store: Store, rehearsal: bool, *, demo: bool | None = None) -> dict:
03-pipelines/measure/verify.py:199:def check_hold_provenance(store: Store, rehearsal: bool) -> dict:
03-pipelines/email/badcases.py:30:    assert old in s, f"badcase patch target missing: {old!r}"
03-pipelines/product/plan.py:113:                errs.append(f"{aspect}/{s['id']}: missing {k}")
03-pipelines/email/cli.py:93:    p = sub.add_parser("package", help="write rights.json, HUMAN-needed.json and manifest.json for the output folder")
03-pipelines/product/fidelity.py:79:def build_problems(b: dict) -> list[str]:
03-pipelines/product/fidelity.py:98:    happen to exist: a missing receipt fails every behaviour of its state and stays in the denominator."""
03-pipelines/product/fidelity.py:127:            missing = [x for x in strings if _norm(x) not in nd]
03-pipelines/product/fidelity.py:132:                    missing.append(f"{src[0]}@{(head or 'no revision')[:8]}: {src[1]}")
03-pipelines/product/fidelity.py:133:            ok = not missing and dom_ok and shot_ok and bool(r.get("observed_ok"))
03-pipelines/product/fidelity.py:134:            rows.append({"id": bid, "statement": stmt, "via": via, "strings": strings or [src[1]], "ok": ok, "missing": missing})
03-pipelines/product/fidelity.py:173:            L.append(f"| {bh['id']} | {bh['statement']} | {bh['via']}: " + "; ".join(f"`{x}`" for x in bh["strings"][:3]) + f" | {'ok' if bh['ok'] else 'MISSING: ' + ', '.join(bh['missing'])} |")
03-pipelines/judge/panel.py:172:        raise core.JudgeError(f"no rubric for type {type_!r}: {p} is missing")
03-pipelines/judge/panel.py:176:def build_prompt(*, type_: str, modality: str, brief: str, judge_dir: Path, inline: bool) -> str:
03-pipelines/email/tests/test_email_send.py:33:    def test_directory_ref_missing(self):
03-pipelines/email/tests/test_email_send.py:87:    def test_changed_snapshot_and_missing_quote_fail(self):
03-pipelines/email/review.py:21:claim says a little more or less than the quotes), or unsupported (a fact is missing from the quotes, or contradicts them).
03-pipelines/verify/astra.py:56:- For each row cite at least two evidence paths (relative to the repo root) and give a reason of one or two plain sentences that names the specific number, file or missing item that decided it. A reason like "looks fine" is not accepted.
03-pipelines/verify/astra.py:172:    missing = [i for ids in SECTIONS.values() for i in ids if i not in got]
03-pipelines/verify/astra.py:181:            lines.append(f"| {r.id} | {r.weight or 'gate'} | missing | no answer from Astra | |")
03-pipelines/verify/astra.py:188:            "rubric_sha256": sha256_file(root / "01-plan" / "RUBRIC.md"), "rows": got, "transcripts": tx, "missing": missing,
03-pipelines/verify/astra.py:198:    return 0 if not missing and not problems else 1
03-pipelines/email/rules.py:80:    segments: dict | None = None      # 06-templates/email/segments.json "segments"; None when the file is missing
03-pipelines/email/rules.py:362:        out.append(Finding("E14", "fail", "X-ZS-Recipient-Ref missing or not a ref: reference"))
03-pipelines/email/rules.py:364:        out.append(Finding("E14", "fail", "X-ZS-Fixture: true is missing (rehearsal drafts are marked)"))
03-pipelines/email/rules.py:392:        out.append(Finding("E16", "fail", "X-ZS-Relationship-Ref (rel:...) is missing: a warm message rests on a relationship record"))
03-pipelines/email/rules.py:394:        out.append(Finding("E16", "fail", "X-ZS-Relationship-Text is missing (the connection, in the person's own words)"))
03-pipelines/email/rules.py:407:        out.append(Finding("E17", "fail", "X-ZS-Step is missing (the step is explicit, never a default)"))
03-pipelines/email/rules.py:414:        out.append(Finding("E17", "fail", "X-ZS-Segment is missing"))
03-pipelines/email/rules.py:416:        out.append(Finding("E17", "fail", "06-templates/email/segments.json is missing, so the segment cannot be checked"))
03-pipelines/email/tests/test_email_review_fixes.py:32:def build(key="warm", **over) -> bytes:
03-pipelines/email/tests/test_email_review_fixes.py:244:    def test_e17_fails_when_segments_json_is_missing(self):
03-pipelines/email/tests/test_email_review_fixes.py:331:    def test_stale_covers_and_missing_entries_fail(self):
03-pipelines/measure/replay/generate.py:64:def build() -> dict:
03-pipelines/stills/broll.py:125:    out += [f"the Avoid clause is missing {r!r}" for r in REQUIRED_AVOID if r not in low]
03-pipelines/stills/broll.py:233:            part.unlink(missing_ok=True)
03-pipelines/stills/broll.py:278:def check_frames(frames: list[Path], handle=None, runner=None, *, has_audio: bool = False, meta_problems=None) -> dict:
03-pipelines/stills/broll.py:732:    out = {"folder": str(d), "clip": (d / "clip.mp4").is_file(), "manifest": (d / "manifest.json").is_file()}
03-pipelines/product/capture.py:95:def check_destination(url: str) -> str:
03-pipelines/product/capture.py:143:def build_id(repo: Path = DASH_REPO, served: dict | None = None) -> dict:
03-pipelines/judge/routing.py:66:            out.append(f"required model missing: {m}")
03-pipelines/judge/routing.py:69:            out.append(f"required role missing: {r}")
03-pipelines/judge/routing.py:140:def check(path: Path | None = None, *, md: Path | None = None) -> dict:
03-pipelines/judge/routing.py:143:        return {"ok": False, "roles": 0, "models": 0, "problems": [f"{p} is missing"]}
03-pipelines/judge/routing.py:149:            problems.append(f"{mp.name} is missing: run `engine judge routing --write`")
03-pipelines/verify/checklib.py:155:    record is missing the row is `waiting on a person` (earns 0, says exactly what is missing)."""
03-pipelines/verify/checklib.py:180:def manifest_part(ctx, reldir: str, name: str = "", *, min_outputs: int = 1, fname: str = "manifest.json") -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:181:    """Re-hash every output (and every input that resolves to a file) listed in `<reldir>/manifest.json` from the bytes."""
03-pipelines/verify/checklib.py:192:                    bad.append(f"{p} missing")
03-pipelines/stills/cli.py:99:    p = sub.add_parser("manifest", help="rewrite manifest.json so it lists jev.json and the readback variants")
03-pipelines/email/commit.py:42:            raise DirectoryError(f"{ENV_DIR} points at a missing file")
03-pipelines/email/tests/test_email_lint.py:55:    def build(self, key="warm", **over):
03-pipelines/product/music.py:147:def build_bed(dest: Path, duration_s: float, work: Path) -> dict:
03-pipelines/product/music.py:153:    wav.unlink(missing_ok=True)
03-pipelines/judge/cli.py:201:        except core.JudgeError as exc:                      # missing or stale calibration fails closed
03-pipelines/judge/cli.py:207:    if pd is None:                                          # missing evidence fails closed
03-pipelines/judge/cli.py:342:            if v["missing_required"]:
03-pipelines/judge/cli.py:343:                extra += "  missing " + ",".join(v["missing_required"])
03-pipelines/plan/tests/test_plan_calendar.py:100:    def test_missing_status(self):
03-pipelines/measure/business.py:78:        base["problems"].append("as_of is missing or not a timezone-aware ISO time: the file cannot be dated, every figure is unavailable")
03-pipelines/stills/tokens.py:39:            raise FileNotFoundError(f"font file missing: {target}")
03-pipelines/product/build.py:232:    m = json.loads((engine_root() / "assets/generated/broll-01/manifest.json").read_text())
03-pipelines/product/build.py:254:def build(*, force: bool = False, dest: Path | None = None) -> dict:
03-pipelines/email/package.py:3:Writes `rights.json`, `HUMAN-needed.json` and `manifest.json` into the email output folder. The manifest lists every
03-pipelines/product/claims.py:141:        missing = [x for x in want if x not in have]
03-pipelines/product/claims.py:143:        errs.append(f"the lines table differs from the plan: {len(missing)} line(s) missing (e.g. {missing[:1]}), {len(extra)} not in the plan")
03-pipelines/verify/tests/test_verify.py:59:    def test_a_missing_gate_is_refused(self):
03-pipelines/verify/tests/test_verify.py:263:        man = json.loads((self.root / "07-outputs/acceptance-01/manifest.json").read_text(encoding="utf-8"))
03-pipelines/verify/tests/test_verify.py:428:    def test_read_returns_none_for_a_missing_scorecard(self):
03-pipelines/verify/tests/test_verify.py:437:                    "07-outputs/acceptance-01/review.html", "07-outputs/acceptance-01/manifest.json"):
03-pipelines/measure/parsers.py:26:        raise ParseError(f"{what} is missing")
03-pipelines/gate/identity.py:48:            raise PeopleError(f"people.json is missing {key!r}")
03-pipelines/gate/identity.py:53:            raise PeopleError(f"people.json: duplicate or missing person id {pid!r}")
03-pipelines/_lib/schema.py:180:        S("status", req=True, enum="ok|missing|error"), S("raw_path"),
03-pipelines/_lib/schema.py:181:    ), doc="Mention, denial, link, position and surface are separate fields. A missing engine stays missing."),
03-pipelines/_lib/schema.py:265:                errs.append(f"missing required field {name!r}")
03-pipelines/stills/tests/test_stills.py:170:    def test_jev_gate_refuses_missing_or_unverifiable_evidence(self):
03-pipelines/stills/tests/test_stills.py:213:    def test_fill_missing_value_is_an_error(self):
03-pipelines/verify/decisions.py:96:        files[rel] = sha256_file(p) if p.is_file() else "missing"
03-pipelines/verify/decisions.py:285:                     "digest": s["digest"], "files": {rel: (sha256_file(root / rel) if (root / rel).is_file() else "missing")
03-pipelines/product/tests/test_gates.py:24:HAVE_SHIPPED = (OUT / "scenes.json").is_file() and (OUT / "manifest.json").is_file()
03-pipelines/product/tests/test_gates.py:143:    """BLOCK 8: a missing receipt fails its behaviours and stays in the denominator."""
03-pipelines/product/tests/test_gates.py:422:    def test_a_missing_or_wrong_schema_fails(self):
03-pipelines/product/tests/test_gates.py:465:            self.assertEqual(jevcheck.logged_prompt_hashes(Path(t) / "missing.jsonl"), set())
03-pipelines/product/tests/test_gates.py:482:        for n in ("manifest.json", "rights.json", "HUMAN-needed.json"):
03-pipelines/product/tests/test_gates.py:511:        m = json.loads((self.v / "manifest.json").read_text())
03-pipelines/product/tests/test_gates.py:513:        (self.v / "manifest.json").write_text(json.dumps(m))
03-pipelines/stills/jevcheck.py:188:    """manifest.json must list jev.json and the readback variants, so it is rewritten after they exist."""
03-pipelines/_lib/data.py:8:    complete valid row, only the missing newline is repaired.
03-pipelines/_lib/data.py:331:        wrongly-placed line is a failure, never skipped; so is a null or missing hash."""
03-pipelines/verify/index.py:1:"""The offline review index: `O/review.html` and `O/manifest.json`.
03-pipelines/verify/index.py:9:`score.json` is not linked (it holds this index's result); `manifest.json` carries `o_digest`, the digest of O.
03-pipelines/verify/index.py:24:SKIP_NAMES = {"review.html", "manifest.json", ".DS_Store"}
03-pipelines/verify/index.py:167:def build(root: Path, phase: int = 1, summary: dict | None = None, waiting: list[dict] | None = None) -> dict:
03-pipelines/verify/index.py:195:    atomic_write_json(O / "manifest.json", manifest)
03-pipelines/verify/index.py:221:def check(root: Path) -> dict:
03-pipelines/verify/index.py:225:    page, man = O / "review.html", O / "manifest.json"
03-pipelines/verify/index.py:229:        res["bad"].append("review.html or manifest.json is missing")
03-pipelines/verify/index.py:234:        res["bad"].append("manifest.json is not JSON")
03-pipelines/measure/tests/test_measure.py:58:    def test_missing_metric_is_unavailable_not_zero(self):
03-pipelines/measure/tests/test_measure.py:171:    def test_missing_file_is_all_unavailable(self):
03-pipelines/stills/render.py:114:def checked_vars(v: object) -> dict:
03-pipelines/product/tests/test_product.py:109:    def test_hook_over_seven_words_and_unknown_kind_and_missing_field(self):
03-pipelines/product/tests/test_product.py:117:        self.assertIn("missing support", errs)
03-pipelines/product/tests/test_product.py:302:    def test_a_missing_string_is_caught(self):
03-pipelines/product/tests/test_product.py:347:    def test_swap_refuses_short_clips_bad_kind_and_missing_files(self):
03-pipelines/product/tests/test_product.py:358:                footage.swap(root / "missing.mp4", rebuild=False, root=root)
03-pipelines/verify/codegate.py:41:        files[rel] = sha256_file(p) if p.is_file() else "missing"
03-pipelines/verify/codegate.py:98:def check_record(root: Path, rid: str, rel_file: str) -> Verdict:
03-pipelines/verify/codegate.py:128:def check_core(root: Path) -> Verdict:
03-pipelines/verify/codegate.py:145:            missing = [t for t in toks if t not in text]
03-pipelines/verify/codegate.py:146:            if missing:
03-pipelines/verify/codegate.py:147:                ok, why = False, f"the transcript does not name these exact bytes: {missing[:3]}"
03-pipelines/_lib/atomic.py:68:        raise VerifyError(f"staged file missing or empty: {staged_p}")
03-pipelines/stills/check.py:52:def check_sizes(name: str, f: dict) -> list[str]:
03-pipelines/stills/check.py:58:def check_words(name: str, audit: dict) -> list[str]:
03-pipelines/stills/check.py:63:def check_text_size(name: str, audit: dict) -> list[str]:
03-pipelines/stills/check.py:73:def check_hook(name: str, audit: dict) -> list[str]:
03-pipelines/stills/check.py:81:def check_question(name: str, audit: dict) -> list[str]:
03-pipelines/stills/check.py:89:def check_title_zone(name: str, audit: dict) -> list[str]:
03-pipelines/stills/check.py:118:def check_bounds(name: str, audit: dict, size: tuple[int, int]) -> list[str]:
03-pipelines/stills/check.py:141:def check_contrast(name: str, audit: dict, canvas: str) -> list[str]:
03-pipelines/stills/check.py:158:def check_pixel_contrast(name: str, audit: dict, buf: bytes, size: tuple[int, int]) -> list[str]:
03-pipelines/stills/check.py:176:def check_fonts(name: str, audit: dict) -> list[str]:
03-pipelines/stills/check.py:188:def check_copy(name: str, audit: dict, policy: dict, alt: str = "") -> list[str]:
03-pipelines/stills/check.py:197:def check_numbers(name: str, spec: dict, audit: dict, computed: dict, alt: str = "") -> list[str]:
03-pipelines/stills/check.py:206:def check_ocr(name: str, audit: dict, ocr: str, policy: dict) -> list[str]:
03-pipelines/stills/check.py:238:def check_alt(files: dict, alt: dict, beat: dict | None = None) -> list[str]:
03-pipelines/stills/check.py:247:            out.append(f"{name}: alt text is missing or too short")
03-pipelines/stills/check.py:275:def check_jev(files: dict, jev: dict | None, beat: dict | None = None, alt: dict | None = None,
03-pipelines/stills/check.py:296:            out.append(f"{what}: the image sent to Jev is missing from the output folder")
03-pipelines/stills/check.py:374:        out.append("the Jev negative control is missing (needs cover-01 and cover-02)")
03-pipelines/stills/check.py:392:            out.append(f"{name}: the picture Jev judged for the alt text is missing")
03-pipelines/stills/check.py:434:            p.append(f"{name}: missing from audit.json")
03-pipelines/stills/check.py:438:            p.append(f"{name}: file is missing")
03-pipelines/stills/check.py:452:    gate(f"slide 1 headline (<= {MAX_HOOK_WORDS} words)", check_hook(SLIDES[0], files[SLIDES[0]]["audit"]) if SLIDES[0] in files else ["slide 1 missing"])
03-pipelines/stills/check.py:453:    gate("last slide is a question", check_question(SLIDES[-1], files[SLIDES[-1]]["audit"]) if SLIDES[-1] in files else ["slide 6 missing"])
03-pipelines/stills/pixels.py:90:    """Words tesseract reads from the PNG (sparse-text mode). Raises PixelError when tesseract is missing."""
03-pipelines/ops/tests/test_ops.py:304:    def test_send_never_raises_when_the_tool_is_missing(self):
03-pipelines/ops/tests/test_ops.py:345:    def test_a_slot_with_a_missing_step_stays_open_and_resumes_only_what_is_left(self):
03-pipelines/ops/tests/test_ops.py:380:        # older watermark (not missing): reconcile still lifts it from the durable rows
03-pipelines/verify/runner.py:8:     manifest.json). Nothing from a past run can carry a score. The recorded human decisions are kept: they are evidence
03-pipelines/verify/runner.py:48:            "review": O / "review.html", "manifest": O / "manifest.json", "decisions": A / "decisions.jsonl",
03-pipelines/verify/runner.py:151:    out += ["", "Every row is all or nothing. `waiting` means everything the machine can check holds and a signed human record is missing.", "",
03-pipelines/verify/runner.py:173:                f"- Check file: `{x['check_file']}` sha256 `{(cg['check_sha256'] or 'missing')[:16]}`; Sol review record: "
03-pipelines/stills/facts.py:119:def check_bindings(name: str, blocks: list[dict], claims: list[dict], computed: dict, alt: str = "") -> list[str]:
03-pipelines/_lib/versions.py:101:def check_tool(name: str, spec: dict) -> ToolCheck:
03-pipelines/_lib/versions.py:125:def check_all(root: Path | None = None, only: list[str] | None = None) -> list[ToolCheck]:
03-pipelines/verify/daylib.py:40:        return [(f"{v} ffprobe reads {f}", False, "ffprobe failed or file missing")]
03-pipelines/verify/daylib.py:53:    out.append((f"{v} proxy-480.mp4 is 4 MB or less", px.is_file() and px.stat().st_size <= 4_000_000, f"{px.stat().st_size if px.is_file() else 'missing'} bytes"))
03-pipelines/verify/daylib.py:54:    man = ctx.json(rel(v, "manifest.json"), {}) or {}
03-pipelines/judge/tests/test_pack_gates.py:21:        text = "Made by Claude Opus 5.5 and gpt-6.1-sol with a prompt_version tag and manifest.json."
03-pipelines/judge/tests/test_pack_gates.py:39:        self.sources["slop-1"].write_text("A note written by Claude with Opus 5.5 and a manifest.json.", "utf-8")
03-pipelines/judge/tests/test_pack_gates.py:234:    def test_missing_score_is_not_lockable(self):
03-pipelines/judge/tests/test_pack_gates.py:249:    def test_cite_missing_is_refused(self):
03-pipelines/gate/core.py:255:def build_envelope(request: dict, *, action: str, base: Path | None = None) -> dict:
03-pipelines/verify/vrubric.py:64:    missing = [g for g in GATE_IDS if g not in seen]
03-pipelines/verify/vrubric.py:65:    if missing:
03-pipelines/verify/vrubric.py:66:        raise RubricError(f"hard gates missing from the rubric: {missing}")
03-pipelines/judge/tests/test_review_fixes.py:62:    def test_missing_escrow_secret_fails_closed(self):
03-pipelines/learn/verify.py:37:    missing = [n for n, p in files.items() if not p.exists()]
03-pipelines/learn/verify.py:38:    checks.append(_check("files written", not missing, "dashboard.html, dashboard.json, monday.md and review.facts.json exist" if not missing else "missing: " + ", ".join(missing)))
03-pipelines/learn/verify.py:39:    if missing:
03-pipelines/_lib/assets.py:5:  assets/INDEX.json    the browsable index. `assets/` is a link to shared storage that git ignores, so
03-pipelines/_lib/assets.py:95:    """Regenerate assets/INDEX.json from data/assets.jsonl (live rows), merging with what is there."""
03-pipelines/_lib/assets.py:118:    ok = missing = bad = 0
03-pipelines/_lib/assets.py:123:            missing += 1
03-pipelines/_lib/assets.py:124:            problems.append({"id": a["id"], "path": a["path"], "problem": "file missing here"})
03-pipelines/_lib/assets.py:130:    return {"ok": bad == 0, "indexed": len(doc["assets"]), "verified": ok, "missing": missing,
03-pipelines/judge/core.py:58:                     "and every slop control; a tie or a missing score fails",
03-pipelines/judge/core.py:375:        raise JudgeError(f"escrow secret for {pack_id} is missing; the key cannot be opened here")
03-pipelines/judge/core.py:551:    """A cited position is missing, untyped or not in the item."""
03-pipelines/judge/core.py:614:        raise PositionError("missing or untyped position")
03-pipelines/judge/core.py:710:def build_pack(*, pack_dir: Path, type_: str, modality: str, brief: str, items: list[ItemSpec],
03-pipelines/judge/core.py:848:        return ["items is missing"]
03-pipelines/judge/core.py:856:            errs.append(f"{label}: missing")
03-pipelines/judge/core.py:1028:    missing = [j for j in roster if j not in locks and j not in skip]
03-pipelines/judge/core.py:1029:    if missing:
03-pipelines/judge/core.py:1030:        raise KeySealed(f"the key stays sealed: no locked ballot from {', '.join(missing)}")
03-pipelines/judge/core.py:1068:def check_pack(pack: Path, *, candidate_path: Path | None = None, active: dict[str, list[str]] | None = None,
03-pipelines/judge/core.py:1072:    (here or in the pack), a tie, a missing score or fewer than three families all fail.
03-pipelines/judge/core.py:1137:            jf.append("no ballot (missing data fails)")
03-pipelines/plan/build.py:135:def build(root: Path | None = None, *, themes: dict[int, str] | None = None, week_dir: Path | None = None) -> dict:
03-pipelines/plan/build.py:201:    cannot split a week or hide hours). Negative, missing or non-finite hours raise `ValueError`."""
03-pipelines/plan/build.py:221:def check(doc: dict, keys: dict[str, dict] | None = None) -> tuple[list[str], list[str]]:
03-pipelines/plan/build.py:260:                prob.append(f"Day {n}: missing {k}")
03-pipelines/plan/build.py:269:    if not any(p.startswith(("Day ", "missing")) for p in prob):
03-pipelines/ops/runner.py:263:    missing = [k for k in rebuilt.get("seen", {}) if k not in seen]
03-pipelines/ops/runner.py:264:    if missing:
03-pipelines/ops/runner.py:265:        seen.update({k: True for k in missing})
03-pipelines/ops/runner.py:345:        # nothing changed since the last trigger: the missing pipelines are still missing. No rows, no alert.
03-pipelines/stills/build.py:1:"""engine stills build: story beat JSON -> editable sources, PNGs, DOM audit, alt.json, rights.json, manifest.json."""
03-pipelines/stills/build.py:98:def build(root: Path | None = None, *, rights_only: bool = False) -> dict:
03-pipelines/product/checks.py:117:               f"{reads - len(misses)} of {reads} scene frames read it", "all", "missing in " + ", ".join(misses) if misses else "")
03-pipelines/product/checks.py:279:    missing = [c for c in changed if c not in {r["id"] for r in rows}]
03-pipelines/product/checks.py:280:    return [chk(f"{aspect}.v2-timeline", "E1", "v2: both timelines are complete and cover the same scenes", not probs and not missing and bool(rows),
03-pipelines/product/checks.py:281:                f"{len(rows)} scenes compared", "all scenes", "; ".join(probs[:3] + [f"changed scene {m} not in the timeline" for m in missing])),
03-pipelines/judge/tests/judge_helpers.py:39:    def build(self, judges=None, brief="Judge each item as a short script."):
03-pipelines/plan/themes.py:4:emoji, an exclamation mark or a greeting. A failed or missing theme falls back to the milestone title (build.py).
03-pipelines/learn/dashboard.py:309:def checks_section(F: Figs) -> str:
03-pipelines/learn/dashboard.py:323:def build(store: Store, root: Path, out_dir: Path, *, now: datetime) -> dict:
03-pipelines/learn/review.py:139:def build_facts(store: Store, *, rehearsal: bool, now: datetime, window: str = "7d") -> dict:
03-pipelines/product/render.py:112:    lst.unlink(missing_ok=True)
03-pipelines/product/render.py:113:    vid.unlink(missing_ok=True)
03-pipelines/judge/tests/test_p10_review.py:395:    def test_a_missing_required_example_fails(self):
03-pipelines/judge/tests/test_p10_review.py:399:        self.assertEqual(s["missing_required"], ["beta"])
03-pipelines/digest/compose.py:41:            "(a missing file, a missing markup type), name the one check or change we could make this week; use only the site "
03-pipelines/digest/build.py:181:def build(cfg: BuildConfig, store: Store | None = None, log=print) -> dict:
03-pipelines/digest/build.py:254:        for n in ("observations.jsonl", "manifest.json", "rights.json"):
03-pipelines/digest/build.py:259:        mb.write("digest-manifest.json")
03-pipelines/product/qc.py:46:    return json.loads((vdir / "manifest.json").read_text()) if (vdir / "manifest.json").is_file() else {}
03-pipelines/product/qc.py:77:            probs.append("the b-roll asset input is missing or its digest is not the rendered file's")
03-pipelines/product/qc.py:116:    probs = claims.validate_md(text, doc, ev) if text else ["claims.md is missing"]
03-pipelines/product/qc.py:234:        probs = jevcheck.validate(j, root, runs_path=runs_path, work=work / "jev") if j else ["jev.json is missing: run `engine product jev`"]
03-pipelines/_lib/builtin_cli.py:303:    v = s.add_parser("verify", help="exit 1 when any hash differs, a file is missing or the manifest was edited")
03-pipelines/_lib/builtin_cli.py:319:    p = add("assets", "asset index: register, rebuild assets/INDEX.json, verify, find")
03-pipelines/_lib/builtin_cli.py:332:    s.add_parser("rebuild", help="regenerate assets/INDEX.json from data/assets.jsonl").set_defaults(func=_assets_rebuild)
03-pipelines/_lib/models.py:102:def check_extra_args(be: Backend, extra: list[str]) -> list[str]:
03-pipelines/_lib/manifest.py:1:"""manifest.json per run (SPEC 3.5) and the rights line (SPEC 2.3).
03-pipelines/_lib/manifest.py:7:assets/INDEX.json. Nothing absolute and no secret is ever written (the writer refuses).
03-pipelines/_lib/manifest.py:25:MANIFEST_NAME = "manifest.json"
03-pipelines/_lib/manifest.py:53:    missing = [k for k in RIGHTS_KEYS if k not in r]
03-pipelines/_lib/manifest.py:54:    if missing:
03-pipelines/_lib/manifest.py:55:        raise ManifestError(f"rights line is missing {missing}")
03-pipelines/_lib/manifest.py:136:    def build(self) -> dict:
03-pipelines/_lib/manifest.py:193:    """Re-hash every file a manifest lists. Fails on a changed byte, a missing file or an edited manifest."""
03-pipelines/_lib/manifest.py:200:        problems.append({"kind": "manifest", "problem": "content_digest missing"})
03-pipelines/_lib/manifest.py:206:            problems.append({"kind": "manifest", "problem": f"missing key {key!r}"})
03-pipelines/_lib/manifest.py:230:                                     "problem": "asset file missing or unresolved; cannot re-hash"})
03-pipelines/_lib/manifest.py:236:                problems.append({"kind": section, "path": e["path"], "problem": "file missing"})
03-pipelines/_lib/budget.py:78:def check(vendor: str, unit: str, amount: float, *, approved_ref: str | None = None,
03-pipelines/digest/tests/test_digest_build.py:86:    store.append("aeo_checks", {"prompt_id": "file:/llms.txt", "engine": "site-check", "observed_at": "2026-11-19T00:00:00Z", "status": "missing",
03-pipelines/digest/tests/test_digest_build.py:144:            self.assertTrue((cfg.out_dir / "digest-manifest.json").exists())
03-pipelines/digest/tests/test_digest_build.py:335:            man = json.loads((cfg.out_dir / "digest-manifest.json").read_text())
03-pipelines/_lib/db.py:95:        tmp.unlink(missing_ok=True)
03-pipelines/_lib/db.py:133:        return False, ["data/engine.sqlite is missing (run `engine db rebuild`)"]
03-pipelines/digest/tests/test_digest_choose.py:100:        facts = choose.site_facts([{"prompt_id": "file:/llms.txt", "status": "missing", "source_url": "https://x/llms.txt", "observed_at": "2026-11-19T00:00:00Z"},
03-pipelines/product/jevcheck.py:211:        return [f"jev.json is missing or not schema {SCHEMA}"]
03-pipelines/product/jevcheck.py:286:            bad = jevlib.distribution_problems(raw, labels, pick_label) if raw is not None and None not in raw else ["the probabilities are missing or name unknown states"]
03-pipelines/_lib/tests/test_review_fixes.py:212:    def test_asset_input_with_a_missing_file_fails_verify(self):
03-pipelines/_lib/tests/test_review_fixes.py:225:        self.assertIn("missing", json.dumps(rep.problems))
03-pipelines/_lib/tests/test_db.py:59:    def test_missing_index_is_reported_not_crashed(self):
03-pipelines/_lib/tests/test_db.py:62:        self.assertIn("missing", diffs[0])
03-pipelines/_lib/tests/test_misc.py:132:            self.assertRegex(r.stdout, rf"(?m)^\s+{name}\s", f"{name} missing from --help")
03-pipelines/_lib/tests/test_models.py:117:    def test_audit_flags_denied_host_missing_host_billed_key_and_banned_model(self):
03-pipelines/links/check.py:57:def check_url(url: str, fetch: Fetch = http_status, timeout: float = 20.0) -> dict:
03-pipelines/_lib/tests/test_data.py:75:    def test_valid_row_missing_only_its_newline_is_kept(self):
03-pipelines/script/lint.py:215:def check_claims(text: str, claims: dict, brand: dict, rules: dict) -> list[Finding]:
03-pipelines/script/lint.py:280:            F.append(Finding("S01", f"front matter is missing `{k}`"))
03-pipelines/script/lint.py:283:            F.append(Finding("S01", f"missing section `## {sec_name.title()}`"))
03-pipelines/script/lint.py:462:def check_critique(doc: dict, script_text: str, rules: dict | None = None) -> list[Finding]:
03-pipelines/script/lint.py:514:    missing = sorted((n, i) for n, s in ids.items() for i in s if (n, i) not in seen)
03-pipelines/script/lint.py:515:    if missing:
03-pipelines/script/lint.py:516:        F.append(Finding("S14", f"{len(missing)} reviewer finding(s) have no decision (accepted or rejected with a reason): {missing[:4]}"))
03-pipelines/script/lint.py:581:        week_f.append(Finding("W01", f"the week needs exactly {want[0]} to {want[-1]} once each; missing {miss}, unexpected {extra}"))
03-pipelines/cut/sensitive.py:68:        boosted.unlink(missing_ok=True)
03-pipelines/cut/sensitive.py:80:    boosted.unlink(missing_ok=True)
03-pipelines/cut/sensitive.py:137:            small.unlink(missing_ok=True)
03-pipelines/_lib/tests/test_manifest.py:56:    def test_changed_input_and_missing_file_fail(self):
03-pipelines/_lib/tests/test_manifest.py:63:        self.assertEqual({p["problem"] for p in rep.problems}, {"sha256 mismatch", "file missing"})
03-pipelines/_lib/tests/test_manifest.py:85:    def test_listing_a_missing_file_is_refused(self):
03-pipelines/script/corpus.py:181:def build(root: Path | None = None) -> list[dict]:
03-pipelines/script/corpus.py:209:def check_citations(fact_ids: list[str], facts: list[dict]) -> list[str]:
03-pipelines/script/hooks.py:198:    """None when the variant passes; otherwise why it is held out. A missing answer holds it out."""
03-pipelines/script/hooks.py:224:def check_hook(text: str, *, facts_text: str, allowed_numbers: set[str], lanes_: "Lanes", handle, rules: dict, claims: dict,
03-pipelines/gate/carriers.py:77:    digest sits in the thread. Fails closed: any error, missing message or difference returns (False, reason).
03-pipelines/gate/carriers.py:84:        return False, f"evidence is missing {exc}"
03-pipelines/_lib/__init__.py:13:  manifest     manifest.json writer and verifier, rights line
03-pipelines/_lib/__init__.py:14:  assets       asset index (assets/INDEX.json and the assets table)
03-pipelines/script/pipeline.py:304:                p.append(f"day {d}: missing {k}")
03-pipelines/script/pipeline.py:780:    mb.write("manifest.json")
03-pipelines/script/tests/test_script_lint.py:102:    def test_missing_section(self):
03-pipelines/script/tests/test_script_lint.py:197:    def test_missing_reviewer(self):
03-pipelines/script/tests/test_script_lint.py:277:            self.assertIn("missing", msgs)                                              # Days 5 to 8
03-pipelines/cut/ingest.py:57:        raise cm.CutError(f"source footage {src} is missing")
03-pipelines/script/tests/test_script_pipeline.py:245:        mf = json.loads((week / "manifest.json").read_text())
03-pipelines/script/tests/test_script_pipeline.py:361:        mf = json.loads((self.week / "manifest.json").read_text())
03-pipelines/cut/edl.py:152:def build_edl(takes_by_id: dict, picks: dict[str, str], line_order: list[str], lv: list[float], source_dur: float,
03-pipelines/cut/run.py:7:  * a version folder is never overwritten: a finished one (it has manifest.json) is refused;
03-pipelines/cut/run.py:41:PACK_FILES = ["manifest.json", "cut-sheet.md", "edl.json", "qc.json", "judge.json", "redactions.json", "rights.json",
03-pipelines/cut/run.py:241:    return (pack_dir / "manifest.json").exists()
03-pipelines/cut/run.py:249:def check_override_picks(ov_picks: dict, tks: list[dict], cand: dict) -> None:
03-pipelines/cut/run.py:421:        if name != "manifest.json" and (pack_dir / name).exists():
03-pipelines/cut/run.py:440:    vs = [int(p.name[1:]) for p in d.glob("v[0-9]*") if (p / "manifest.json").exists()]
03-pipelines/cut/run.py:484:            "v1_unchanged": verify_pack(base_dir)["ok"], "v1_manifest_sha256": sha256_file(base_dir / "manifest.json"),
03-pipelines/cut/run.py:485:            "v2_manifest_sha256": sha256_file(new_dir / "manifest.json")})
03-pipelines/cut/run.py:494:    mp = pack_dir / "manifest.json"
03-pipelines/cut/run.py:496:        return {"ok": False, "checked": 0, "problems": [{"problem": "manifest.json is missing"}], "missing": ["manifest.json"], "final_absent": False}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"A1|A2|A3|A4\" 08-audit 03-pipelines -g '*test*' -g '*.py' -g '*.json' | head -400" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
08-audit/checks/A3.py:1:"""A3: every run folder has a manifest; re-hashing matches; an edited file fails; O/manifest.json and the index agree."""
08-audit/checks/A2.py:1:"""A2: JSONL tables with schema validation; rebuild equal; concurrent writers; torn tail; idempotency; rehearsal excluded."""
08-audit/checks/A1.py:1:"""A1: engine doctor exits 0, versions match the pin file, tone-map answered, golden render diff run."""
08-audit/checks/A4.py:1:"""A4: the folder map, indexes, .gitignore and the stack and routing documents."""
03-pipelines/email/commit.py:6:    commitment = HMAC-SHA256(key, canonical{recipient_ref, address (lowercase), eml_sha256})
03-pipelines/email/tests/test_email_send.py:39:    KEY = "MIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQDFzO1BFm/BJv/NhmLRtx6WnWNlCySULEcAROLCdX2Y02C0L5hs5PdNO4MOnKob7/zgWV54V8gz3d17MVXOaSoO+8khJ2G3EnLSmewzETYlYx6/HgZ6dM4PK7WWdN6wiKQURpHqyAfjUquMEmBKGOIW53Ojo2h/bFhS/xWt/8eVxQIDAQAB"
03-pipelines/email/tests/test_email_review_fixes.py:252:    KEY = "MIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQDFzO1BFm/BJv/NhmLRtx6WnWNlCySULEcAROLCdX2Y02C0L5hs5PdNO4MOnKob7/zgWV54V8gz3d17MVXOaSoO+8khJ2G3EnLSmewzETYlYx6/HgZ6dM4PK7WWdN6wiKQURpHqyAfjUquMEmBKGOIW53Ojo2h/bFhS/xWt/8eVxQIDAQAB"
03-pipelines/cut/seeded.py:39:FAKE_KEY = "sk" + "-" + "planted" + "-" + "A1b2C3d4E5f6G7h8I9"          # built at run time; not a real credential
03-pipelines/verify/astra.py:32:    "foundation": ["A1", "A2", "A3", "A4", "HG8"],
03-pipelines/verify/astra.py:62:{{"rows":[{{"id":"A1","status":"pass|fail|waiting","evidence":["path","path"],"reason":"..."}}, ...]}}
03-pipelines/judge/core.py:351:    """Encrypt the key with a fresh secret kept in escrow (HMAC-SHA256 counter stream plus a MAC).
03-pipelines/verify/tests/test_verify.py:81:        recs = dict(self.ok, B1=rec(False, 0), A1=rec(True, 48))
03-pipelines/verify/tests/test_verify.py:294:            "bot": self.msg(bot_id="B1"), "app": self.msg(app_id="A1"), "edited": self.msg(edited={"user": self.devin, "ts": "9"}),
03-pipelines/verify/tests/test_verify.py:386:        good = 'codex\n```json\n{"rows": [{"id": "A1", "status": "pass", "evidence": ["x"], "reason": "r"}]}\n```\n'
03-pipelines/verify/tests/test_verify.py:394:        return [mkrow("A1", 5), mkrow("A2", 5), mkrow("HG1", 0, "gate"), mkrow("I4", 2)]
03-pipelines/verify/tests/test_verify.py:397:        res = {"A1": rec(True, 5), "A2": rec(False, 0, blocker="part x failed"), "HG1": rec(True, 0)}
03-pipelines/verify/tests/test_verify.py:398:        data = {"rows": {"A1": {"status": "fail", "reason": "no"}, "A2": {"status": "fail", "reason": "no"}, "HG1": {"status": "pass", "reason": "ok"}}}
03-pipelines/verify/tests/test_verify.py:400:        self.assertEqual(c["violations"], ["A1: code passed, Astra said fail"])
03-pipelines/verify/tests/test_verify.py:404:        res = {"A1": rec(True, 5), "A2": rec(True, 5), "HG1": rec(True, 0)}
03-pipelines/verify/tests/test_verify.py:405:        data = {"rows": {"A1": {"status": "pass", "reason": "r"}, "A2": {"status": "pass", "reason": "r"}, "HG1": {"status": "pass", "reason": "r"}}}
03-pipelines/verify/tests/test_verify.py:410:        res = {"A1": rec(False, 0, blocker=None), "A2": rec(True, 5)}
03-pipelines/verify/tests/test_verify.py:411:        data = {"rows": {"A1": {"status": "pass", "reason": "r"}, "A2": {"status": "pass", "reason": "r"}}}
03-pipelines/verify/tests/test_verify.py:413:        self.assertEqual(c["unexplained"], ["A1"])
03-pipelines/verify/tests/test_verify.py:416:        res = {"A1": rec(False, 0, status="waiting", waiting_on_person=True, waiting_for="Meagan")}
03-pipelines/verify/tests/test_verify.py:417:        data = {"rows": {"A1": {"status": "pass", "reason": "the file exists"}}}
03-pipelines/verify/tests/test_verify.py:423:        res = {"A1": rec(False, 0, would_pass_without_code_gate=True, code_gate={"ok": False, "reason": "no Sol review record for A1"}, blocker="CODE gate: x")}
03-pipelines/verify/tests/test_verify.py:424:        data = {"rows": {"A1": {"status": "pass", "reason": "r"}}}
03-pipelines/verify/tests/test_verify.py:436:        for rel in ("08-audit/acceptance-01/score.json", "08-audit/acceptance-01/scorecard.md", "08-audit/acceptance-01/checks/A1.json",
03-pipelines/cut/tests/test_core.py:179:        self.assertTrue({k for k, _ in sensitive.line_hits("OPENAI_API_KEY=s k-p Lanted-A1b2C3d4E5f6G7h8")} & {"secret_assign"})
03-pipelines/cut/tests/test_core.py:183:        dashed = fake("sk", "\u2014", "planted", "\u2014", "A1b2C3d4E5f6G7h8I9")
03-pipelines/doctor/cli.py:13:    parser.add_argument("--out", help="also write the JSON result to this path (for example A/checks/A1.json)")
03-pipelines/_lib/assets.py:1:"""Asset index (A4): every asset by id and SHA-256, with source, licence and Higgsfield job ids.
03-pipelines/_lib/tests/test_manifest.py:1:"""A3: manifests re-hash clean; one changed byte fails; an edited manifest fails; rights are required."""
03-pipelines/_lib/tests/test_manifest.py:99:        fake = "sk-ant-" + "A1b2" * 8                      # built at run time so this file stays clean
03-pipelines/product/tests/test_gates.py:357:            "an app": self.human(app_id="A1"),
03-pipelines/_lib/tests/test_db.py:1:"""A2 / HG8: the SQLite index is disposable and rebuilds with equal row counts."""
03-pipelines/_lib/tests/test_data.py:1:"""A2: JSONL tables, concurrent writers, torn-tail quarantine, idempotency, rehearsal, audit chain."""
03-pipelines/digest/compose.py:45:            'Reply as JSON: {"picks":[{"key":"A1","changed":"...","for_us":"...","site_check":"file:/llms.txt"}]}\n\n'
03-pipelines/digest/tests/test_digest_build.py:36:            {"key": "A1", "changed": "Google now shows citations in AI Mode.", "for_us": "We have no llms.txt.", "site_check": "file:/llms.txt"},
03-pipelines/digest/tests/test_digest_build.py:37:            {"key": "A2", "changed": "A study measured a 12 percent traffic drop.", "for_us": "No action for us yet.", "site_check": None},
03-pipelines/digest/tests/test_digest_build.py:39:            {"key": "A3", "changed": "Perplexity changed how it cites sources.", "for_us": "No action for us yet.", "site_check": None}]}), ""
03-pipelines/digest/tests/test_digest_build.py:232:            return 0, json.dumps({"picks": [{"key": "A1", "changed": "Google now shows citations in AI Mode.",
03-pipelines/digest/tests/test_digest_build.py:240:        self.assertEqual([p["key"] for p in picks], ["A1"])

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "sed -n '99,260p' 03-pipelines/verify/ctx.py | nl -ba -v99; printf '\\n--- checklib top ---\\n'; sed -n '1,220p' 03-pipelines/verify/checklib.py | nl -ba" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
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

--- checklib top ---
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 03-pipelines/doctor/cli.py; printf '\\n--- checks ---\\n'; nl -ba 03-pipelines/doctor/checks.py | sed -n '1,230p'; printf '\\n--- versions ---\\n'; nl -ba 03-pipelines/_lib/versions.py | sed -n '1,190p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""engine doctor: tool versions against the lock, tone-map support, golden render diff, data health."""
     2	from __future__ import annotations
     3	
     4	import json
     5	import sys
     6	from pathlib import Path
     7	
     8	SUMMARY = "check tool versions against 02-stack/versions.lock.json, tone-map support, a golden render diff and data health"
     9	
    10	
    11	def register(parser) -> None:
    12	    parser.add_argument("--json", action="store_true", help="print one JSON document instead of the table")
    13	    parser.add_argument("--out", help="also write the JSON result to this path (for example A/checks/A1.json)")
    14	    parser.add_argument("--skip-golden", action="store_true", help="skip the render and diff (about 10 seconds)")
    15	    parser.set_defaults(func=run)
    16	
    17	
    18	def run(args) -> int:
    19	    from _lib import paths
    20	    from _lib.atomic import atomic_write_json
    21	    from _lib.hashing import sha256_file
    22	    import importlib.util
    23	    spec = importlib.util.spec_from_file_location("doctor_checks", Path(__file__).with_name("checks.py"))
    24	    checks = importlib.util.module_from_spec(spec)
    25	    spec.loader.exec_module(checks)
    26	
    27	    root = paths.engine_root()
    28	    results = checks.run_all(root, skip_golden=args.skip_golden)
    29	    failed = [r for r in results if r["required"] and r["status"] == "fail"]
    30	    lock = root / "02-stack" / "versions.lock.json"
    31	    doc = {
    32	        "ok": not failed,
    33	        "versions_lock_sha256": sha256_file(lock),
    34	        "versions": {r["name"].split(":", 1)[1]: {"installed": r.get("installed"), "pin": r.get("pin"),
    35	                                                   "policy": r.get("policy"), "ok": r["status"] == "ok"}
    36	                     for r in results if r["name"].startswith("version:")},
    37	        "tone_map_supported": next((r["answer"] for r in results if r["name"] == "tone-map"), "no"),
    38	        "golden_diff": next((r for r in results if r["name"] == "hyperframes-golden-diff"), None),
    39	        "checks": results,
    40	        "failed": [r["name"] for r in failed],
    41	    }
    42	    if args.out:
    43	        atomic_write_json(args.out, doc)
    44	    if args.json:
    45	        print(json.dumps(doc, indent=2, sort_keys=True, default=str))
    46	        return 0 if doc["ok"] else 1
    47	    sym = {"ok": "ok  ", "warn": "warn", "fail": "FAIL"}
    48	    print(f"engine doctor  (root {root})")
    49	    print("-" * 78)
    50	    for r in results:
    51	        line = r["detail"]
    52	        if r["name"].startswith("version:"):
    53	            line = f"installed {r['installed']}  pin {r['pin']} ({r['policy']})" + (f"  {r['detail']}" if r["detail"] else "")
    54	        print(f"[{sym[r['status']]}] {r['name']:<26} {line}")
    55	    print("-" * 78)
    56	    print(f"tone-map support: {doc['tone_map_supported']}")
    57	    print(f"result: {'PASS' if doc['ok'] else 'FAIL: ' + ', '.join(doc['failed'])}")
    58	    return 0 if doc["ok"] else 1

--- checks ---
     1	"""Doctor checks. Each returns a dict: {name, status ok|warn|fail, required, detail, ...}.
     2	
     3	`fail` on a required check makes `engine doctor` exit 1. `warn` never does.
     4	"""
     5	from __future__ import annotations
     6	
     7	import json
     8	import os
     9	import shutil
    10	import subprocess
    11	import sys
    12	import tempfile
    13	import time
    14	from pathlib import Path
    15	
    16	from _lib import assets, budget, db, envsafe, models, paths, runlog, schema, secrets_scan, versions
    17	from _lib.data import Store
    18	from _lib.hashing import sha256_file
    19	
    20	HERE = Path(__file__).resolve().parent
    21	GOLDEN = HERE / "golden"
    22	GOLDEN_MP4 = GOLDEN / "golden.mp4"
    23	HF_VERSION = "0.9.70"
    24	
    25	
    26	def _res(name: str, status: str, detail: str = "", *, required: bool = True, **extra) -> dict:
    27	    return {"name": name, "status": status, "required": required, "detail": detail, **extra}
    28	
    29	
    30	def _child_env() -> dict:
    31	    return envsafe.tool_env()
    32	
    33	
    34	# ---- versions --------------------------------------------------------------------------------
    35	def check_versions(root: Path) -> list[dict]:
    36	    out = []
    37	    for tc in versions.check_all(root):
    38	        d = tc.as_dict()
    39	        out.append(_res(f"version:{tc.name}", "ok" if tc.ok else "fail", tc.detail,
    40	                        pin=tc.pin, policy=tc.policy, installed=tc.installed,
    41	                        **{k: v for k, v in d.items() if k not in ("name", "pin", "policy", "installed", "ok", "detail")}))
    42	    return out
    43	
    44	
    45	# ---- tone-map --------------------------------------------------------------------------------
    46	def probe_tonemap() -> dict:
    47	    """Can this ffmpeg turn 10-bit HDR (BT.2020 PQ) into SDR BT.709? It needs `tonemap` plus either
    48	    `zscale` (the zimg route) or `libplacebo`. The answer comes from a real filter run, not from a list."""
    49	    ff = shutil.which("ffmpeg")
    50	    if not ff:
    51	        return {"supported": False, "method": None, "reason": "ffmpeg not found", "filters": {}}
    52	    listing = subprocess.run([ff, "-hide_banner", "-filters"], capture_output=True, text=True, check=False,
    53	                             env=_child_env()).stdout
    54	    names = {ln.split()[1] for ln in listing.splitlines() if len(ln.split()) > 2 and ln.startswith(" ")}
    55	    filters = {n: n in names for n in ("tonemap", "zscale", "libplacebo")}
    56	    chains = {
    57	        "zscale+tonemap": "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,"
    58	                          "zscale=t=bt709:m=bt709:r=tv,format=yuv420p",
    59	        "libplacebo": "libplacebo=tonemapping=bt.2390:colorspace=bt709:color_primaries=bt709:color_trc=bt709:"
    60	                      "format=yuv420p",
    61	    }
    62	    ok_method = None
    63	    errors = {}
    64	    for method, vf in chains.items():
    65	        p = subprocess.run(
    66	            [ff, "-hide_banner", "-v", "error", "-f", "lavfi", "-i", "color=c=gray:s=64x64:d=0.2,format=yuv420p10le",
    67	             "-vf", vf, "-frames:v", "1", "-f", "null", "-"], capture_output=True, text=True, check=False,
    68	            env=_child_env())
    69	        if p.returncode == 0:
    70	            ok_method = method
    71	            break
    72	        errors[method] = (p.stderr.strip().splitlines() or ["failed"])[-1][:160]
    73	    reason = "" if ok_method else ("no working HDR to SDR chain: " + "; ".join(f"{m}: {e}" for m, e in errors.items()))
    74	    return {"supported": ok_method is not None, "method": ok_method, "reason": reason, "filters": filters,
    75	            "note": "HDR phone footage (HLG or PQ) must be handled before it enters a render when this is no"}
    76	
    77	
    78	def check_tonemap() -> dict:
    79	    t = probe_tonemap()
    80	    answer = "yes" if t["supported"] else "no"
    81	    detail = f"tone-map support: {answer}" + (f" (via {t['method']})" if t["method"] else f" ({t['reason']})")
    82	    return _res("tone-map", "ok", detail, required=False, supported=t["supported"], answer=answer,
    83	                method=t["method"], filters=t["filters"], reason=t["reason"])
    84	
    85	
    86	# ---- golden render diff ----------------------------------------------------------------------
    87	def check_golden(*, timeout: float = 300.0) -> dict:
    88	    name = "hyperframes-golden-diff"
    89	    if not GOLDEN_MP4.is_file():
    90	        return _res(name, "fail", f"golden render is missing: {GOLDEN_MP4}")
    91	    if shutil.which("npx") is None:
    92	        return _res(name, "fail", "npx not found")
    93	    t0 = time.monotonic()
    94	    with tempfile.TemporaryDirectory(prefix="engine-doctor-") as tmp:
    95	        proj = Path(tmp) / "golden"
    96	        shutil.copytree(GOLDEN, proj, ignore=shutil.ignore_patterns(".hyperframes", "*.mp4", "renders"))
    97	        fresh = Path(tmp) / "fresh.mp4"
    98	        r = subprocess.run(["npx", "--yes", f"hyperframes@{HF_VERSION}", "render", "--quality", "draft", "--fps", "30",
    99	                            "--workers", "1", "--quiet", "-o", str(fresh), str(proj)],
   100	                           capture_output=True, text=True, env=_child_env(), timeout=timeout, check=False)
   101	        if r.returncode != 0 or not fresh.is_file():
   102	            return _res(name, "fail", "render failed: " + (r.stderr or r.stdout).strip()[-300:])
   103	        d = subprocess.run(["npx", "--yes", f"hyperframes@{HF_VERSION}", "diff", str(GOLDEN_MP4), str(fresh),
   104	                            "--json", "--out", str(Path(tmp) / "diff")],
   105	                           capture_output=True, text=True, env=_child_env(), timeout=timeout, check=False)
   106	        try:
   107	            rep = json.loads(d.stdout)
   108	        except json.JSONDecodeError:
   109	            return _res(name, "fail", "diff printed no JSON: " + (d.stderr or d.stdout).strip()[-300:])
   110	    ss = rep.get("ssim", {})
   111	    ok = bool(rep.get("pass")) and bool(rep.get("ok", True))
   112	    detail = (f"{'pass' if ok else 'FAIL'}: ssim mean {ss.get('mean')}, p05 {ss.get('p05')}, "
   113	              f"min {ss.get('min')} over {ss.get('frames')} frames; golden sha256 {sha256_file(GOLDEN_MP4)[:12]}")
   114	    return _res(name, "ok" if ok else "fail", detail, ssim=ss, thresholds=rep.get("thresholds"),
   115	                duration=rep.get("duration"), seconds=round(time.monotonic() - t0, 1),
   116	                golden_sha256=sha256_file(GOLDEN_MP4))
   117	
   118	
   119	# ---- data and repo ---------------------------------------------------------------------------
   120	def check_data(root: Path) -> list[dict]:
   121	    out = []
   122	    st = Store(root)
   123	    missing = [t for t in schema.TABLE_NAMES if not st.table_path(t).exists()]
   124	    out.append(_res("data:tables", "fail" if missing else "ok",
   125	                    f"{len(schema.TABLE_NAMES) - len(missing)}/{len(schema.TABLE_NAMES)} JSONL tables exist"
   126	                    + (f"; missing {missing}" if missing else "")))
   127	    bad = []
   128	    quarantined = 0
   129	    for t in schema.TABLE_NAMES:
   130	        for flag in (False, True):
   131	            if st.table_path(t, flag).exists():
   132	                r = st.scan(t, rehearsal=flag)
   133	                if not r.ok:
   134	                    bad.append(f"{t}{' (rehearsal)' if flag else ''}")
   135	        quarantined += len(st.quarantined(t))
   136	    out.append(_res("data:valid", "fail" if bad else "ok",
   137	                    "every row validates, no torn tail" if not bad else f"invalid rows or torn tail in {bad}; run `engine db repair`"))
   138	    out.append(_res("data:quarantine", "warn" if quarantined else "ok",
   139	                    f"{quarantined} quarantined record(s) in data/_quarantine/", required=False))
   140	    ok, why = st.verify_audit_chain()
   141	    out.append(_res("data:audit-chain", "ok" if ok else "fail", why))
   142	    if db.db_path(st).exists():
   143	        eq, diffs = db.verify(st)
   144	        out.append(_res("data:sqlite-counts", "ok" if eq else "warn",
   145	                        "SQLite row counts equal JSONL" if eq else
   146	                        "index is stale (it is disposable; run `engine db rebuild`): " + "; ".join(diffs),
   147	                        required=False))
   148	    else:
   149	        out.append(_res("data:sqlite-counts", "warn", "data/engine.sqlite is absent (disposable): run `engine db rebuild`",
   150	                        required=False))
   151	    return out
   152	
   153	
   154	def check_policy(root: Path) -> list[dict]:
   155	    out = []
   156	    try:
   157	        b = budget.load(root)
   158	        out.append(_res("budget", "ok", f"caps: ${b['caps']['monthly_metered_usd']}/month metered, "
   159	                        f"{b['caps']['higgsfield_weekly_credits']} Higgsfield credits/week, "
   160	                        f"new recurring ${b['caps']['new_recurring_usd']}"))
   161	    except (OSError, KeyError, json.JSONDecodeError) as exc:
   162	        out.append(_res("budget", "fail", f"02-stack/budget.json unreadable: {exc}"))
   163	    audit = runlog.host_audit(Store(root))
   164	    out.append(_res("hosts", "ok" if audit["ok"] else "fail",
   165	                    f"{audit['model_calls']} logged model call(s); hosts {sorted(audit['hosts']) or 'none yet'}; "
   166	                    + ("no denied host, no billed key" if audit["ok"] else f"{len(audit['violations'])} violation(s)"),
   167	                    violations=audit["violations"]))
   168	    _, rep = models.clean_env()
   169	    out.append(_res("child-env", "ok", "model children get a cleaned environment"
   170	                    + ("; the parent shell holds a billed key, which the adapter strips" if rep["parent_had_billed_key"] else ""),
   171	                    required=False, parent_had_billed_key=rep["parent_had_billed_key"]))
   172	    hits = secrets_scan.scan_tree(root)
   173	    out.append(_res("secrets-scan", "warn" if hits else "ok",
   174	                    "no secret or card pattern in tracked text" if not hits else
   175	                    f"{len(hits)} hit(s): " + ", ".join(sorted({f'{f}:{h.kind}' for f, h in hits})[:5]),
   176	                    required=False))
   177	    ia = assets.verify_index(root)
   178	    out.append(_res("assets-index", "ok" if ia["ok"] else "fail",
   179	                    f"{ia['indexed']} indexed, {ia['verified']} re-hashed clean, {ia['missing']} not on this machine",
   180	                    required=True))
   181	    return out
   182	
   183	
   184	def run_all(root: Path, *, skip_golden: bool = False) -> list[dict]:
   185	    results: list[dict] = []
   186	    results += check_versions(root)
   187	    results.append(check_tonemap())
   188	    results += check_data(root)
   189	    results += check_policy(root)
   190	    if skip_golden:
   191	        results.append(_res("hyperframes-golden-diff", "warn", "skipped (--skip-golden)", required=False))
   192	    else:
   193	        results.append(check_golden())
   194	    return results

--- versions ---
     1	"""Tool version pins (02-stack/versions.lock.json) and the probes that read the installed versions.
     2	
     3	Policies
     4	  exact   installed version must equal the pin.
     5	  prefix  installed version must start with the pin (python 3.12 matches 3.12.x).
     6	  min     installed version must be the pin or newer (CLIs that update themselves).
     7	
     8	Probe kinds
     9	  cmd       run `argv`, take group 1 of `regex` from stdout+stderr.
    10	  python    the version of the interpreter that runs the engine.
    11	  realpath  resolve the executable's symlink and take group 1 of `regex` from the real path.
    12	"""
    13	from __future__ import annotations
    14	
    15	import glob
    16	import json
    17	import os
    18	import re
    19	import shutil
    20	import subprocess
    21	from dataclasses import dataclass, field
    22	from pathlib import Path
    23	
    24	from . import envsafe, paths
    25	from .hashing import sha256_file
    26	
    27	
    28	def lock_path(root: Path | None = None) -> Path:
    29	    return (root or paths.engine_root()) / "02-stack" / "versions.lock.json"
    30	
    31	
    32	def load_lock(root: Path | None = None) -> dict:
    33	    return json.loads(lock_path(root).read_text(encoding="utf-8"))
    34	
    35	
    36	def _tuple(v: str) -> tuple:
    37	    out = []
    38	    for part in re.split(r"[.\-_+]", v):
    39	        out.append((0, int(part)) if part.isdigit() else (1, part))
    40	    return tuple(out)
    41	
    42	
    43	def satisfies(installed: str, pin: str, policy: str) -> bool:
    44	    if policy == "exact":
    45	        return installed == pin
    46	    if policy == "prefix":
    47	        return installed == pin or installed.startswith(pin + ".")
    48	    if policy == "min":
    49	        return _tuple(installed) >= _tuple(pin)
    50	    raise ValueError(f"unknown policy {policy!r}")
    51	
    52	
    53	@dataclass
    54	class ToolCheck:
    55	    name: str
    56	    pin: str
    57	    policy: str
    58	    installed: str | None
    59	    ok: bool
    60	    detail: str = ""
    61	    extra: dict = field(default_factory=dict)
    62	
    63	    def as_dict(self) -> dict:
    64	        d = {"name": self.name, "pin": self.pin, "policy": self.policy, "installed": self.installed,
    65	             "ok": self.ok, "detail": self.detail}
    66	        d.update(self.extra)
    67	        return d
    68	
    69	
    70	def _run(argv: list[str], timeout: float = 60.0) -> str:
    71	    p = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, check=False,
    72	                       env=envsafe.tool_env())
    73	    return (p.stdout or "") + "\n" + (p.stderr or "")
    74	
    75	
    76	def probe(spec: dict) -> str | None:
    77	    kind = spec.get("kind", "cmd")
    78	    if kind == "python":
    79	        import platform
    80	        return platform.python_version()
    81	    rx = re.compile(spec["regex"])
    82	    try:
    83	        if kind == "cmd":
    84	            exe = spec["argv"][0]
    85	            if shutil.which(exe) is None:
    86	                return None
    87	            text = _run(spec["argv"], spec.get("timeout", 60.0))
    88	        elif kind == "realpath":
    89	            exe = shutil.which(spec["exe"])
    90	            if exe is None:
    91	                return None
    92	            text = os.path.realpath(exe)
    93	        else:
    94	            raise ValueError(f"unknown probe kind {kind!r}")
    95	    except (subprocess.TimeoutExpired, OSError):
    96	        return None
    97	    m = rx.search(text)
    98	    return m.group(1) if m else None
    99	
   100	
   101	def check_tool(name: str, spec: dict) -> ToolCheck:
   102	    installed = probe(spec["probe"])
   103	    if installed is None:
   104	        return ToolCheck(name, spec["version"], spec["policy"], None, False, "not found or version not readable")
   105	    ok = satisfies(installed, spec["version"], spec["policy"])
   106	    detail = "" if ok else f"installed {installed} does not satisfy {spec['policy']} {spec['version']}"
   107	    extra: dict = {}
   108	    for f in spec.get("files", []):                                  # pinned data files (whisper model)
   109	        matches = sorted(glob.glob(os.path.expanduser(f["glob"])))
   110	        if not matches:
   111	            ok, detail = False, f"{f['name']}: file not found ({f['glob']})"
   112	            extra[f["name"]] = {"found": False}
   113	            continue
   114	        p = Path(matches[0])
   115	        size = p.stat().st_size
   116	        entry = {"found": True, "bytes": size, "bytes_ok": size == f["bytes"]}
   117	        if f.get("sha256"):
   118	            entry["sha256_ok"] = sha256_file(p) == f["sha256"]
   119	        extra[f["name"]] = entry
   120	        if not entry["bytes_ok"] or entry.get("sha256_ok") is False:
   121	            ok, detail = False, f"{f['name']}: size or SHA-256 differs from the pin"
   122	    return ToolCheck(name, spec["version"], spec["policy"], installed, ok, detail, extra)
   123	
   124	
   125	def check_all(root: Path | None = None, only: list[str] | None = None) -> list[ToolCheck]:
   126	    lock = load_lock(root)
   127	    out = []
   128	    for name, spec in lock["tools"].items():
   129	        if only and name not in only:
   130	            continue
   131	        out.append(check_tool(name, spec))
   132	    return out

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 03-pipelines/_lib/builtin_cli.py | sed -n '1,125p'; printf '\\n--- manifest verifier ---\\n'; nl -ba 03-pipelines/_lib/manifest.py | sed -n '180,270p'; printf '\\n--- assets ---\\n'; nl -ba 03-pipelines/_lib/assets.py | sed -n '80,150p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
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
    81	    st = _store()
    82	    tables = [a.table] if a.table else list(schema.TABLE_NAMES)
    83	    res = [st.repair(t, rehearsal=r) for t in tables for r in (False, True) if st.table_path(t, r).exists()]
    84	    _out({"repaired": [r for r in res if r["tail"] or r["moved"]], "checked": len(res)})
    85	    return 0
    86	
    87	
    88	# ---- data --------------------------------------------------------------------------------------
    89	def _data_init(a) -> int:
    90	    st = _store()
    91	    st.ensure_files()
    92	    atomic_write_json(st.dir / "schema.json", schema.schema_document())
    93	    _out({"tables": len(schema.TABLE_NAMES), "data_dir": str(st.dir)})
    94	    return 0
    95	
    96	
    97	def _data_append(a) -> int:
    98	    try:
    99	        row = json.loads(a.json)
   100	        res = _store().append(a.table, row, rehearsal=a.rehearsal, idempotency_key=a.key)
   101	    except (json.JSONDecodeError, ValidationError, KeyError, ValueError) as exc:
   102	        print(f"refused: {exc}", file=sys.stderr)
   103	        return 2
   104	    _out({"id": res.row["id"], "written": res.written, "repaired": res.repaired})
   105	    return 0
   106	
   107	
   108	def _data_read(a) -> int:
   109	    rows = _store().read(a.table, rehearsal={"live": False, "rehearsal": True, "both": None}[a.which])
   110	    _out(rows[-a.last:] if a.last else rows)
   111	    return 0
   112	
   113	
   114	def _data_counts(a) -> int:
   115	    st = _store()
   116	    _out({"live": st.counts(rehearsal=False), "rehearsal": st.counts(rehearsal=True)})
   117	    return 0
   118	
   119	
   120	# ---- manifest ----------------------------------------------------------------------------------
   121	def _manifest_verify(a) -> int:
   122	    rep = manifest_mod.verify(a.path)
   123	    _out(rep.as_dict())
   124	    return 0 if rep.ok else 1
   125	

--- manifest verifier ---
   180	
   181	
   182	@dataclass
   183	class VerifyReport:
   184	    ok: bool
   185	    checked: int
   186	    problems: list[dict]
   187	
   188	    def as_dict(self) -> dict:
   189	        return {"ok": self.ok, "checked": self.checked, "problems": self.problems}
   190	
   191	
   192	def verify(manifest_path: str | Path, *, asset_index: dict | None = None) -> VerifyReport:
   193	    """Re-hash every file a manifest lists. Fails on a changed byte, a missing file or an edited manifest."""
   194	    mp = Path(manifest_path)
   195	    base = mp.parent
   196	    m = json.loads(mp.read_text(encoding="utf-8"))
   197	    problems: list[dict] = []
   198	    digest = m.get("content_digest")
   199	    if digest is None:
   200	        problems.append({"kind": "manifest", "problem": "content_digest missing"})
   201	    elif sha256_json({k: v for k, v in m.items() if k != "content_digest"}) != digest:
   202	        problems.append({"kind": "manifest", "problem": "manifest was edited after it was written"})
   203	    for key in ("run_id", "pipeline", "inputs", "outputs", "models", "prompt_versions", "tools",
   204	                "higgsfield", "ai_generated", "rights"):
   205	        if key not in m:
   206	            problems.append({"kind": "manifest", "problem": f"missing key {key!r}"})
   207	    try:
   208	        validate_rights(m.get("rights") or {})
   209	    except ManifestError as e:
   210	        problems.append({"kind": "rights", "problem": str(e)})
   211	    checked = 0
   212	    for section in ("inputs", "outputs"):
   213	        for e in m.get(section, []):
   214	            checked += 1
   215	            expected = e.get("sha256")
   216	            if "asset_id" in e:
   217	                if asset_index is None:
   218	                    from . import assets
   219	                    asset_index = assets.load_index()
   220	                rec = {a["id"]: a for a in asset_index.get("assets", [])}.get(e["asset_id"])
   221	                if rec is None:
   222	                    problems.append({"kind": section, "asset_id": e["asset_id"], "problem": "asset id not in index"})
   223	                    continue
   224	                if rec.get("sha256") != expected:
   225	                    problems.append({"kind": section, "asset_id": e["asset_id"], "problem": "index sha256 differs"})
   226	                # Index metadata never stands in for the bytes: the file must be readable here.
   227	                target = Path(rec["resolved_path"]) if rec.get("resolved_path") else None
   228	                if target is None or not target.is_file():
   229	                    problems.append({"kind": section, "asset_id": e["asset_id"],
   230	                                     "problem": "asset file missing or unresolved; cannot re-hash"})
   231	                elif sha256_file(target) != expected:
   232	                    problems.append({"kind": section, "asset_id": e["asset_id"], "problem": "file sha256 differs"})
   233	                continue
   234	            p = (base / e["path"]).resolve()
   235	            if not p.is_file():
   236	                problems.append({"kind": section, "path": e["path"], "problem": "file missing"})
   237	            elif sha256_file(p) != expected:
   238	                problems.append({"kind": section, "path": e["path"], "problem": "sha256 mismatch",
   239	                                 "expected": expected, "actual": sha256_file(p)})
   240	    return VerifyReport(not problems, checked, problems)

--- assets ---
    80	    ip.parent.mkdir(parents=True, exist_ok=True)
    81	    with store.writer_lock():
    82	        doc = _read_index_file(store.root)
    83	        by_id = {a["id"]: a for a in doc["assets"]}
    84	        for e in entries:
    85	            by_id[e["id"]] = e
    86	        doc["assets"] = sorted(by_id.values(), key=lambda a: a["id"])
    87	        doc["schema_version"] = SCHEMA_VERSION
    88	        doc["updated_at"] = utc_now()
    89	        doc["count"] = len(doc["assets"])
    90	        atomic_write_json(ip, doc)
    91	    return ip
    92	
    93	
    94	def rebuild_index(store: Store | None = None) -> dict:
    95	    """Regenerate assets/INDEX.json from data/assets.jsonl (live rows), merging with what is there."""
    96	    store = store or default_store()
    97	    entries = [_entry(r) for r in store.current("assets")]
    98	    ip = _merge_into_index(store, entries)
    99	    doc = json.loads(ip.read_text(encoding="utf-8"))
   100	    return {"path": str(ip), "count": doc["count"], "from_table": len(entries)}
   101	
   102	
   103	def load_index(root: Path | None = None) -> dict:
   104	    """The index with `resolved_path` added in memory (never written)."""
   105	    root = root or paths.engine_root()
   106	    doc = _read_index_file(root)
   107	    out = {**doc, "assets": []}
   108	    for a in doc["assets"]:
   109	        out["assets"].append({**a, "resolved_path": str((root / a["path"]).resolve())})
   110	    return out
   111	
   112	
   113	def verify_index(root: Path | None = None) -> dict:
   114	    """Re-hash every indexed file that is present. Missing files are listed (shared storage may live on
   115	    another machine); a present file with a different hash is a failure."""
   116	    root = root or paths.engine_root()
   117	    doc = load_index(root)
   118	    ok = missing = bad = 0
   119	    problems: list[dict] = []
   120	    for a in doc["assets"]:
   121	        p = Path(a["resolved_path"])
   122	        if not p.is_file():
   123	            missing += 1
   124	            problems.append({"id": a["id"], "path": a["path"], "problem": "file missing here"})
   125	        elif sha256_file(p) != a["sha256"]:
   126	            bad += 1
   127	            problems.append({"id": a["id"], "path": a["path"], "problem": "sha256 differs"})
   128	        else:
   129	            ok += 1
   130	    return {"ok": bad == 0, "indexed": len(doc["assets"]), "verified": ok, "missing": missing,
   131	            "mismatched": bad, "problems": problems}
   132	
   133	
   134	def find(asset_id: str | None = None, sha256: str | None = None, root: Path | None = None) -> dict | None:
   135	    for a in load_index(root)["assets"]:
   136	        if (asset_id and a["id"] == asset_id) or (sha256 and a["sha256"] == sha256):
   137	            return a
   138	    return None

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 03-pipelines/verify/index.py | sed -n '1,285p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 03-pipelines/_lib/data.py | sed -n '88,180p'; printf '\\n--- append/scan ---\\n'; nl -ba 03-pipelines/_lib/data.py | sed -n '220,470p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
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

--- append/scan ---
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
   391	    def _placement_errors(self, row: dict, path: Path) -> list[str]:
   392	        """A row's rehearsal flag must match the store it sits in (live rows never carry the flag)."""
   393	        in_rehearsal = path.parent == self.rehearsal_dir
   394	        if bool(row.get("rehearsal")) == in_rehearsal:
   395	            return []
   396	        return ["rehearsal row in the live file" if not in_rehearsal
   397	                else "row in the rehearsal folder is not flagged rehearsal"]
   398	
   399	    def read(self, table: str, *, rehearsal: bool | None = False) -> list[dict]:
   400	        """Valid rows. rehearsal False = live only, True = rehearsal only, None = both."""
   401	        out: list[dict] = []
   402	        for flag in ((False,) if rehearsal is False else (True,) if rehearsal is True else (False, True)):
   403	            for _, row, _err in self._iter_file(table, self.table_path(table, flag)):
   404	                if row is not None:
   405	                    out.append(row)
   406	        return out
   407	
   408	    def current(self, table: str, *, rehearsal: bool | None = False) -> list[dict]:
   409	        """Rows that no later row supersedes."""
   410	        rows = self.read(table, rehearsal=rehearsal)
   411	        gone = {r["supersedes"] for r in rows if r.get("supersedes")}
   412	        return [r for r in rows if r["id"] not in gone]
   413	
   414	    def get(self, table: str, row_id: str, *, rehearsal: bool | None = None) -> dict | None:
   415	        for r in self.read(table, rehearsal=rehearsal):
   416	            if r["id"] == row_id:
   417	                return r
   418	        return None
   419	
   420	    def count(self, table: str, *, rehearsal: bool | None = False) -> int:
   421	        return len(self.read(table, rehearsal=rehearsal))
   422	
   423	    def counts(self, *, rehearsal: bool | None = False) -> dict[str, int]:
   424	        return {t: self.count(t, rehearsal=rehearsal) for t in schema.TABLE_NAMES}
   425	
   426	    # ---- scan / repair --------------------------------------------------------------------
   427	    def scan(self, table: str, *, rehearsal: bool = False) -> ScanReport:
   428	        path = self.table_path(table, rehearsal)
   429	        bad: list[tuple[int, str]] = []
   430	        rows = 0
   431	        for n, row, err in self._iter_file(table, path):
   432	            if row is None:
   433	                bad.append((n, err or "invalid"))
   434	            else:
   435	                rows += 1
   436	        torn = path.exists() and path.stat().st_size > 0 and not path.read_bytes().endswith(b"\n")
   437	        return ScanReport(table, str(path), rows, bad, torn)
   438	
   439	    def repair(self, table: str, *, rehearsal: bool = False) -> dict:
   440	        """Quarantine a torn tail and any invalid lines; rewrite the file atomically. Under the lock."""
   441	        path = self.table_path(table, rehearsal)
   442	        with self.writer_lock():
   443	            tail = self._repair_tail(table, path)
   444	            if not path.exists():
   445	                return {"table": table, "tail": tail, "moved": 0}
   446	            keep: list[bytes] = []
   447	            moved = 0
   448	            for n, raw in enumerate(path.read_bytes().split(b"\n")[:-1], 1):
   449	                if not raw.strip():
   450	                    continue
   451	                bad = None
   452	                try:
   453	                    obj = json.loads(raw.decode("utf-8"))
   454	                    errs = ((schema.validate(table, obj) or self._placement_errors(obj, path))
   455	                            if isinstance(obj, dict) else ["not a JSON object"])
   456	                    bad = "; ".join(errs) if errs else None
   457	                except (UnicodeDecodeError, json.JSONDecodeError):
   458	                    bad = "not valid JSON"
   459	                if bad:
   460	                    self._quarantine(table, raw, f"invalid_line: {bad}", path, n)
   461	                    moved += 1
   462	                else:
   463	                    keep.append(raw)
   464	            if moved:
   465	                atomic_write_bytes(path, b"".join(k + b"\n" for k in keep))
   466	                self._indexes.pop(str(path), None)
   467	            return {"table": table, "tail": tail, "moved": moved}
   468	
   469	
   470	def audit_hash(row: dict) -> str:

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "find . -maxdepth 3 -type d -print | sort | sed -n '1,240p'; printf '\\n--- spec 3.5 ---\\n'; rg -n -A50 -B3 '"'^### 3'"\\.5' 01-plan/SPEC.md; printf '\\n--- spec 9 ---\\n'; rg -n -A100 -B3 '"'^## 9'"\\. Folder map' 01-plan/SPEC.md" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
.
./01-plan
./02-stack
./02-stack/launchd
./02-stack/openmausbot
./02-stack/openmausbot/tests
./03-pipelines
./03-pipelines/_lib
./03-pipelines/_lib/tests
./03-pipelines/aeo
./03-pipelines/aeo/tests
./03-pipelines/audit
./03-pipelines/calendar
./03-pipelines/cut
./03-pipelines/cut/tests
./03-pipelines/digest
./03-pipelines/digest/tests
./03-pipelines/doctor
./03-pipelines/doctor/golden
./03-pipelines/email
./03-pipelines/email/tests
./03-pipelines/gate
./03-pipelines/handoff
./03-pipelines/intel
./03-pipelines/intel/tests
./03-pipelines/judge
./03-pipelines/judge/tests
./03-pipelines/learn
./03-pipelines/learn/tests
./03-pipelines/links
./03-pipelines/links/tests
./03-pipelines/measure
./03-pipelines/measure/replay
./03-pipelines/measure/tests
./03-pipelines/ops
./03-pipelines/ops/tests
./03-pipelines/plan
./03-pipelines/plan/tests
./03-pipelines/product
./03-pipelines/product/tests
./03-pipelines/qc
./03-pipelines/qc/tests
./03-pipelines/script
./03-pipelines/script/tests
./03-pipelines/send
./03-pipelines/stills
./03-pipelines/stills/tests
./03-pipelines/verify
./03-pipelines/verify/tests
./04-agents
./04-agents/judges
./04-agents/judges/aeo
./04-agents/judges/digest
./04-agents/judges/email
./04-agents/judges/script
./04-agents/judges/still
./04-agents/judges/video
./04-agents/roles
./05-brand
./05-brand/fonts
./05-brand/references
./08-audit
./08-audit/checks
./bin

--- spec 3.5 ---
255-
256-**P11 `learn` (Monday 07:00).** Section 5.
257-
258:### 3.5 Data model
259-
260-JSONL in `data/` (append-only, in git) is the source of truth. `data/engine.sqlite` (git-ignored) is rebuilt by `engine db rebuild`. Every row has `id`, `created_at`, `source_url`, `rights_note`. Tables: `creators`, `outliers`, `hooks`, `signals`, `trends`, `keywords`, `events`, `ideas`, `scripts`, `specs` (the generation spec: template, blocks, caption style, length, first-frame type, prompt versions, models, Higgsfield job IDs and credits), `assets`, `renders`, `judgements`, `approvals`, `posts`, `metrics`, `experiments`, `reviews`, `aeo_checks`, `emails`, `claims`, `spend`, `runs`, `audit` (hash chain). The DDL base is `00-research/intel.md` section 4. Corrections append a superseding row. One writer serialises appends with a lock, fsync and an idempotency key; a torn last record is quarantined. Rehearsal rows live in `data/_rehearsal/`. Client records, brand kits and addresses stay in zs-business; this repo holds references.
261-
262-`manifest.json` per run: `run_id`, `pipeline`, `inputs[{path, sha256}]`, `models`, `prompt_versions`, `tools` (versions), `higgsfield[{job_id, model, credits, prompt}]`, `ai_generated`, `outputs[{path, sha256}]`, `rights{inputs, source, licence, scope}`, `qc`, `judge`, `approval_ref`.
263-
264-### 3.6 Schedules (Devin's Mac, local time)
265-
266-| Label | When | Does |
267-|---|---|---|
268-| `com.zs.zab.engine.brief` | Daily 06:30 | P3 for today, daily brief card |
269-| `com.zs.zab.engine.cut` | On file drop in `assets/raw/` | P4 |
270-| `com.zs.zab.engine.inbox` | Every 30 min, 07:00-22:00 | Route drops, read approvals |
271-| `com.zs.zab.engine.measure` | Daily 21:00 | P10 |
272-| `com.zs.zab.engine.intel` | Sunday 18:00 | P1 |
273-| `com.zs.zab.engine.week` | Monday 07:00 | P11 then P2 and a week of scripts |
274-| `com.zs.zab.engine.aeo` | Wednesday 07:00 | P7 check |
275-| `com.zs.zab.engine.digest` | Friday 15:00 | P9 |
276-| `com.zs.zab.engine.verify` | Daily 23:00 | `engine verify --all`; a score drop posts to `#agent-alerts` |
277-| Fable goal check | Every second Monday, attended | Score against rubric and `BRIEF.md` section 8 |
278-
279-Every job writes a `runs` row, is idempotent (finds output there and exits 0), and persists the logical slot date and a last-success watermark so reopening the laptop catches up once. A failed job posts one line to `#agent-alerts` with the log path. A quiet scan makes no model call. Daily cut gets first call on quota; intel is weekly.
280-
281----
282-
283-## 4. Approvals, isolation and recovery
284-
285-### 4.1 Gates
286-
287-| Gate | Covers | Approver | Proof |
288-|---|---|---|---|
289-| POST | Every public post (video, carousel, AEO page, any LinkedIn or X post) | Devin, Alex or Meagan (roles settle in ZAB-101); AEO: Meagan | `approvals` row bound to the digest |
290-| SEND | Every email to a real person | ZAB-55 approver; Devin until it settles | Row listing each message commitment |
291-| SPEND | Any paid plan; vendor not on the OK list; metered spend over the monthly cap in `02-stack/budget.json` (start $10); Higgsfield over the weekly cap (start 300 credits) | Devin only | `approvals` row, gate `spend` |
292-| CLAIM | Every claim in a sales video, AEO page, email, carousel | A person | `claims` rows with `checked_by` |
293-| RIGHTS | Client or tester material; any person on camera | Written permission on file | `rights.json` names the record |
294-| NAME / PRICE | Product name and prices on screen | People via ZAB-51 and a price decision | Flags in `brand.json`, changed only in a commit citing the decision |
295-| CODE | Any change to gate code, QC checks or rubric checks | Sol review, then merge | Review record. A changed check with no record scores 0. |
296-
297-### 4.2 How the gates hold (defence in depth)
298-
299-1. **No credential, no path.** No posting token. Analytics tokens are read-only (no `instagram_content_publish`, `video.publish`, upload scope). No publish call in engine code. There is no `engine post` and no `engine approve write`; that absence is checked.
300-2. **Human identity.** An approval is a thread reply or Plane comment written by a person whose ID is in `05-brand/people.json`. Bot-authored messages are refused. F-08 first proves the bot can read thread replies; if not, a Plane comment from a bot user that is not Devin, Alex or Meagan is the carrier, or the gate stays closed (that blocks DONE by design). Journal files, a typed name and a screenshot of an approval are invalid.
301-3. **Digest binding.** The approval stores the full digest of canonical UTF-8 JSON: action, payload, sorted file SHA-256s, surface, account, audience and validity window. Humans see the first 12 hex characters. Any change to media, caption, crop, account, AI or music label, URL, recipient or window mints a new digest and expires outstanding decisions.
302-4. **One door.** `engine handoff` and `engine send` are the only exits and call one gate function. Both default to dry run.
303-5. **Single use, expiry, revocation, destination scope.** An approval is consumed by its first valid use, expires (default 72 h), can be revoked up to the external action, and names one destination.
304-6. **Audit chain.** Every gate decision appends to `audit` with the hash of the previous row.
305-7. **Instrumented sinks.** Tests run against inert sinks that count writes (post, send, client write, spend). Concurrent handoff attempts yield at most one valid receipt.
306-
307-### 4.3 Hand-off
308-

--- spec 9 ---
477-
478----
479-
480:## 9. Folder map
481-
482-```
483-$ME/bin/engine
484-$ME/02-stack/      STACK.md, versions.lock.json, budget.json, platform-apps.md, launchd/
485-$ME/03-pipelines/  _lib/, intel/, plan/, script/, cut/, qc/, product/, stills/, aeo/, email/, digest/, measure/, learn/, judge/, gate/, ops/
486-$ME/04-agents/     routing.json, ROUTING.md, niche.md, roles/, judges/ (rubrics, anchors index, slop controls)
487-$ME/05-brand/      brand.json, voice.md, claims.md, lexicon.txt, people.json, safe-zones.json, references/
488-$ME/06-templates/  video/daily-v1/, video/product-v1/, motion/<block>/, stills/carousel-v1/, stills/cover-v1/, email/, aeo/, review/, dashboard/
489-$ME/07-outputs/    acceptance-01/, daily/day-NN/vN/, scripts/2026-Www/, digest/, calendar/, dashboard/, learning/
490-$ME/08-audit/      checks/, verify/YYYY-MM-DD/, gate-tests/, judge-runs/, acceptance-01/
491-$ME/data/          *.jsonl, _rehearsal/, engine.sqlite (ignored), inbox.txt
492-$ME/assets/        raw/, generated/, renders/, stills/, audio/, INDEX.json
493-```
494-
495-`05-brand/references/` holds URLs and our notes, never third-party media. `.gitignore` adds `data/engine.sqlite`, `assets/raw/`, `assets/renders/` and the private anchors folder.
496-
497-Twelve motion blocks live in `06-templates/motion/`, each with `block.html`, `params.schema.json`, `reference.json` and five-frame PNGs.

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 03-pipelines/_lib/db.py | sed -n '1,155p'; printf '\\n--- worker ---\\n'; nl -ba 03-pipelines/_lib/tests/_worker.py; printf '\\n--- schema list ---\\n'; sed -n '1,130p' 03-pipelines/_lib/schema.py | nl -ba" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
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

--- worker ---
     1	"""Subprocess worker for the concurrent-writer test: appends N rows to one table, then exits.
     2	
     3	Usage: python _worker.py <engine-root> <table> <worker-name> <count> [shared-key-prefix]
     4	With a shared-key-prefix every worker uses the same idempotency keys, so each key must land once.
     5	"""
     6	import sys
     7	from pathlib import Path
     8	
     9	sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    10	
    11	from _lib.data import Store  # noqa: E402
    12	
    13	
    14	def main() -> int:
    15	    root, table, name, count = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
    16	    shared = sys.argv[5] if len(sys.argv) > 5 else None
    17	    st = Store(root)
    18	    for i in range(count):
    19	        row = {
    20	            "platform": "youtube", "handle": f"{name}-{i}", "url": f"https://example.test/{name}/{i}",
    21	            "added_by": name, "status": "proposed", "source_url": f"https://example.test/{name}/{i}",
    22	            "rights_note": "test row; no third-party material",
    23	            "data": {"pad": "x" * 3000, "worker": name, "i": i},      # long rows make a torn write likely
    24	        }
    25	        st.append(table, row, idempotency_key=f"{shared}-{i}" if shared else None)
    26	    return 0
    27	
    28	
    29	if __name__ == "__main__":
    30	    sys.exit(main())

--- schema list ---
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"higgsfield.*version|version.*higgsfield|--version\" 03-pipelines bin -g '*.py' | head -80; printf '\\n--- A1 doctor tests? ---\\n'; rg -n \"doctor|tone.map|golden.diff|versions.lock\" 03-pipelines/doctor 03-pipelines/_lib/tests 03-pipelines/verify/tests -g '*.py'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
03-pipelines/product/cli.py:121:    p.add_argument("--version", choices=["v1", "v2"], default="v1")
03-pipelines/aeo/previewcheck.py:100:    ver = subprocess.run(["npx", "--yes", "aeo.js@latest", "--version"], capture_output=True, text=True, timeout=120,
03-pipelines/product/build.py:224:    for name, argv in (("ffmpeg", ["ffmpeg", "-version"]), ("tesseract", ["tesseract", "--version"])):
03-pipelines/_lib/schema.py:136:        J("prompt_versions"), J("models"), J("higgsfield"), S("post_id"),
03-pipelines/stills/procs.py:51:        "agent-browser": (["agent-browser", "--version"], r"(\d+\.\d+\.\d+\S*)"),
03-pipelines/stills/procs.py:52:        "tesseract": (["tesseract", "--version"], r"tesseract (\S+)"),
03-pipelines/stills/procs.py:53:        "higgsfield": (["higgsfield", "--version"], r"higgsfield (\S+)"),
03-pipelines/stills/procs.py:54:        "curl": (["curl", "--version"], r"curl (\S+)"),
03-pipelines/stills/broll.py:684:    v = procs.tool_versions("higgsfield", "ffmpeg", "ffprobe", "curl")
03-pipelines/_lib/tests/test_misc.py:113:        self.assertEqual(lock["higgsfield"]["version"], "1.2.2")
03-pipelines/cut/common.py:82:                           ("tesseract", ["tesseract", "--version"], r"tesseract (\S+)")):
03-pipelines/cut/cli.py:127:    p.add_argument("--version", type=int)

--- A1 doctor tests? ---
03-pipelines/doctor/cli.py:1:"""engine doctor: tool versions against the lock, tone-map support, golden render diff, data health."""
03-pipelines/doctor/cli.py:8:SUMMARY = "check tool versions against 02-stack/versions.lock.json, tone-map support, a golden render diff and data health"
03-pipelines/doctor/cli.py:23:    spec = importlib.util.spec_from_file_location("doctor_checks", Path(__file__).with_name("checks.py"))
03-pipelines/doctor/cli.py:30:    lock = root / "02-stack" / "versions.lock.json"
03-pipelines/doctor/cli.py:33:        "versions_lock_sha256": sha256_file(lock),
03-pipelines/doctor/cli.py:37:        "tone_map_supported": next((r["answer"] for r in results if r["name"] == "tone-map"), "no"),
03-pipelines/doctor/cli.py:38:        "golden_diff": next((r for r in results if r["name"] == "hyperframes-golden-diff"), None),
03-pipelines/doctor/cli.py:48:    print(f"engine doctor  (root {root})")
03-pipelines/doctor/cli.py:56:    print(f"tone-map support: {doc['tone_map_supported']}")
03-pipelines/_lib/tests/test_review_fixes.py:162:    def test_doctor_subprocess_calls_all_pass_an_environment(self):
03-pipelines/_lib/tests/test_review_fixes.py:163:        """Every subprocess.run in doctor/checks.py names env= (none inherits the parent's)."""
03-pipelines/_lib/tests/test_review_fixes.py:164:        src = (Path(__file__).resolve().parents[2] / "doctor" / "checks.py").read_text()
03-pipelines/_lib/tests/helpers.py:31:        for name in ("budget.json", "versions.lock.json"):
03-pipelines/_lib/tests/test_misc.py:130:        self.assertIn("doctor", folders)
03-pipelines/doctor/checks.py:3:`fail` on a required check makes `engine doctor` exit 1. `warn` never does.
03-pipelines/doctor/checks.py:45:# ---- tone-map --------------------------------------------------------------------------------
03-pipelines/doctor/checks.py:81:    detail = f"tone-map support: {answer}" + (f" (via {t['method']})" if t["method"] else f" ({t['reason']})")
03-pipelines/doctor/checks.py:82:    return _res("tone-map", "ok", detail, required=False, supported=t["supported"], answer=answer,
03-pipelines/doctor/checks.py:88:    name = "hyperframes-golden-diff"
03-pipelines/doctor/checks.py:94:    with tempfile.TemporaryDirectory(prefix="engine-doctor-") as tmp:
03-pipelines/doctor/checks.py:191:        results.append(_res("hyperframes-golden-diff", "warn", "skipped (--skip-golden)", required=False))

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 04-agents/routing.json; printf '\\n--- ROUTING.md ---\\n'; nl -ba 04-agents/ROUTING.md; printf '\\n--- STACK.md ---\\n'; nl -ba 02-stack/STACK.md; printf '\\n--- README ---\\n'; nl -ba README.md | sed -n '1,220p'; printf '\\n--- gitignore ---\\n'; nl -ba .gitignore" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 exited 1 in 0ms:
     1	{
     2	  "version": "routing-v1.0.0",
     3	  "updated": "2026-11-19",
     4	  "spec": "01-plan/SPEC.md section 3.2 and 3.3, 02-stack/STACK.md",
     5	  "human_copy": "04-agents/ROUTING.md (generated from this file by `engine judge routing --write`; the check fails when it is stale)",
     6	  "billing": {
     7	    "rule": "Subscription lanes only, plus the one approved metered lane. Never a billed Anthropic or OpenAI host.",
     8	    "denied_hosts": ["api.anthropic.com", "api.openai.com"],
     9	    "banned_model_ids": ["fable-5-1", "deepseek-v4-pro", "gpt-6-terra"],
    10	    "metered": {"api.deepseek.com": "DeepSeek V4.1 Flash only, cap in 02-stack/budget.json, spend row first"}
    11	  },
    12	  "step_down": {
    13	    "chain": ["fable-5.2", "opus-5.5", "sonnet-5.5"],
    14	    "trivial_only": "haiku-5.5 takes status, labels, log triage and formatting; it is never a step-down for judgement",
    15	    "rule": "retry once on the same model, then step down one tier; log the step-down in the run row"
    16	  },
    17	  "models": {
    18	    "fable-5.2": {
    19	      "name": "Claude Fable 5.2", "model_id": "claude-fable-5-2", "effort": "high", "backend": "claude",
    20	      "host": "claude-cli-oauth", "status": "active", "billing": "Max OAuth subscription",
    21	      "jobs": ["Planning (this spec's origin)", "Launch-film treatment", "Goal check every second Monday: score the machine against the rubric and BRIEF.md section 8 and name one change", "Rescue after Opus fails twice"],
    22	      "limits": "One run per two weeks plus the gates. Burns quota.",
    23	      "fallback": ["opus-5.5"]
    24	    },
    25	    "astra-6.2": {
    26	      "name": "GPT-6.2 Astra", "model_id": "gpt-6-astra", "effort": "xhigh", "backend": "codex",
    27	      "host": "codex-cli-oauth", "status": "on_request", "billing": "ChatGPT/Codex OAuth subscription",
    28	      "jobs": ["Co-planner", "Independent audit of evidence files at the gates and at acceptance-01 (criterion I4)", "Launch-narrative review"],
    29	      "limits": "On request only. `< /dev/null` always.",
    30	      "fallback": ["sol-6.1"]
    31	    },
    32	    "opus-5.5": {
    33	      "name": "Claude Opus 5.5", "model_id": "claude-opus-5-5", "effort": "medium", "effort_high_for": ["product film", "weekly learning"],
    34	      "backend": "claude", "host": "claude-cli-oauth", "status": "active", "billing": "Max OAuth subscription",
    35	      "jobs": ["Creative director and editor-in-chief: final script pass, take selection, EDL decisions, b-roll placement", "All motion and still design, review page and dashboard design", "Merge of critiques, weekly synthesis", "Fresh-context Opus is a blind judge"],
    36	      "limits": "Design work always runs on Opus.",
    37	      "fallback": ["sonnet-5.5"]
    38	    },
    39	    "sonnet-5.5": {
    40	      "name": "Claude Sonnet 5.5", "model_id": "claude-sonnet-5-5", "effort": "default", "backend": "claude",
    41	      "host": "claude-cli-oauth", "status": "active", "billing": "Max OAuth subscription",
    42	      "jobs": ["Story miner", "Script first drafts", "Transcript-to-script alignment", "Cut sheets", "Intel extraction", "AEO and email drafts", "Digest assembly", "QC orchestration", "Engine code builders", "Claude-side reviewers"],
    43	      "limits": "Default for subagents.",
    44	      "fallback": ["haiku-5.5"]
    45	    },
    46	    "haiku-5.5": {
    47	      "name": "Claude Haiku 5.5", "model_id": "claude-haiku-5-5", "effort": "default", "backend": "claude",
    48	      "host": "claude-cli-oauth", "status": "active", "billing": "Max OAuth subscription",
    49	      "jobs": ["Status lines", "Labels", "Log triage", "CSV parsing", "Caption formatting", "Slack summaries", "Link checks"],
    50	      "limits": "No judgement.",
    51	      "fallback": []
    52	    },
    53	    "sol-6.1": {
    54	      "name": "GPT-6.1 Sol", "model_id": "gpt-6.1-sol", "effort": "xhigh", "service_tier": "priority", "backend": "codex",
    55	      "host": "codex-cli-oauth", "status": "active", "billing": "ChatGPT/Codex OAuth subscription",
    56	      "jobs": ["Cross-family review of every engine change (gate CODE)", "Claim checker: find the promise, find the unsourced fact", "Blind judge (family openai)", "Mentor critique A"],
    57	      "limits": "`< /dev/null` always.",
    58	      "fallback": ["opus-5.5"],
    59	      "fallback_note": "a fresh-context Claude Opus is the second family when Sol is down"
    60	    },
    61	    "carbon-4": {
    62	      "name": "Gemini 4 Carbon", "model_id": "gemini-4-carbon-high", "effort": "high", "backend": "agy",
    63	      "host": "agy-cli", "status": "active", "billing": "Google Ultra subscription via agy",
    64	      "jobs": ["Blind judge 2 (family google): text, and frames through agy where the probe proves it", "Mentor critique B", "Whole-corpus reads of outlier transcripts", "Creative reviewer"],
    65	      "limits": "Text-only through the :11458 proxy (scheduled jobs). Frames and video only through agy, and only where `engine judge probe` shows them accepted.",
    66	      "fallback": ["sol-6.1", "sonnet-5.5"]
    67	    },
    68	    "flash-3.8": {
    69	      "name": "Gemini 3.8 Flash", "model_id": "gemini-3.8-flash", "effort": "default", "backend": "agy",
    70	      "host": "agy-cli", "status": "active", "billing": "Google Ultra subscription via agy",
    71	      "jobs": ["Discovery: trend search, source finding, rising keywords, AEO result reads"],
    72	      "limits": "Search lane only.",
    73	      "fallback": ["websearch"]
    74	    },
    75	    "grok": {
    76	      "name": "Grok", "model_id": "grok-4.7", "effort": "default", "backend": "grok",
    77	      "host": "grok-subscription", "status": "active", "billing": "SuperGrok subscription",
    78	      "jobs": ["Live X and culture signals", "Would this stop a scroll hook check", "Counterexample reader", "Blind judge 3 (family xai)", "Fourth reviewer in an escalation audit"],
    79	      "limits": "Headless runs need `--prompt-file` and an explicit `--allow Read`; reads images only through its Read tool.",
    80	      "fallback": ["sol-6.1"]
    81	    },
    82	    "grok-bot": {
    83	      "name": "Grok Bot", "model_id": "grok.com bot", "effort": "n/a", "backend": "external",
    84	      "host": "grok-subscription", "status": "active", "billing": "SuperGrok subscription",
    85	      "jobs": ["Phone capture hub: save this creator or link posts to #agent-inbox"],
    86	      "limits": "Never merges, sends or spends.",
    87	      "fallback": []
    88	    },
    89	    "deepseek-flash": {
    90	      "name": "DeepSeek V4.1 Flash", "model_id": "deepseek-flash", "effort": "high", "backend": "deepseek",
    91	      "host": "api.deepseek.com", "status": "active", "billing": "metered, approved lane; spend row before each call",
    92	      "jobs": ["50 hook variants per idea", "Caption and alt-text variants", "Keyword expansion", "JSONL transforms", "Parallel mechanical code edits with tests behind them"],
    93	      "limits": "Metered. Never deepseek-v4-pro. Never architecture. Fails twice, then diagnose, then Sol.",
    94	      "fallback": ["sonnet-5.5"]
    95	    },
    96	    "kimi-k3": {
    97	      "name": "Kimi K3", "model_id": "kimi-k3", "effort": "default", "backend": "external",
    98	      "host": "n/a", "status": "inactive", "billing": "balance suspended",
    99	      "jobs": ["Reserved bulk long-context summaries"],
   100	      "limits": "Inactive.",
   101	      "fallback": ["deepseek-flash"]
   102	    },
   103	    "jev": {
   104	      "name": "TypeSafe Jev", "model_id": "jev-latest", "effort": "n/a", "backend": "jev-mcp",
   105	      "host": "jev-mcp", "status": "active", "billing": "TypeSafe account, one request per evaluation",
   106	      "jobs": ["Every yes/no or ranking: idea gates, hype and promise checks, rules 1-9, hook pairs, inbox routing", "Frame checks: caption in safe zone, secrets on screen, person in an AI clip, cover title legible", "Approval-evidence check", "Typed checks next to the panel (promise no, hype no, both viewers follow yes)"],
   107	      "limits": "Never generation, maths or dates. Gate on yes/no. Rank by pairs. Not a scoring family: it never counts toward the three families.",
   108	      "fallback": ["sonnet-5.5"],
   109	      "fallback_note": "a Sonnet yes/no prompt, logged as a fallback"
   110	    },
   111	    "whisper-local": {
   112	      "name": "whisper-cli (local)", "model_id": "large-v3-turbo", "effort": "n/a", "backend": "local",
   113	      "host": "local", "status": "active", "billing": "none",
   114	      "jobs": ["Transcripts"],
   115	      "limits": "base.en for a draft only; never for a shipped caption.",
   116	      "fallback": []
   117	    },
   118	    "embeddinggemma": {
   119	      "name": "embeddinggemma (Ollama, local)", "model_id": "embeddinggemma", "effort": "n/a", "backend": "local",
   120	      "host": "127.0.0.1:11434", "status": "active", "billing": "none",
   121	      "jobs": ["Topic retrieval, not style"],
   122	      "limits": "Retrieval only.",
   123	      "fallback": ["keyword-retrieval"]
   124	    },
   125	    "higgsfield": {
   126	      "name": "Higgsfield", "model_id": "seedance-2.0, kling-3.0-turbo, gpt_image_2_6, nano_banana_2_1, seed_audio", "effort": "n/a",
   127	      "backend": "external", "host": "higgsfield", "status": "active", "billing": "subscription credits; weekly cap, then Devin",
   128	      "jobs": ["Seedance 2.0 draft b-roll", "Kling 3.0 Turbo drafts", "gpt_image_2_6 textures", "nano_banana_2_1 reference edits", "seed_audio effects only after a person reads the licence"],
   129	      "limits": "Log job IDs in the manifest. Run `higgsfield generate cost` first.",
   130	      "fallback": []
   131	    },
   132	    "code": {
   133	      "name": "Deterministic code", "model_id": "n/a", "effort": "n/a", "backend": "local",
   134	      "host": "local", "status": "active", "billing": "none",
   135	      "jobs": ["Gatekeeper, QC checks, linters, hashing, the pass rule"],
   136	      "limits": "No judgement outside the written rules.",
   137	      "fallback": []
   138	    }
   139	  },
   140	  "fallback_tools": {
   141	    "websearch": "WebSearch tool",
   142	    "keyword-retrieval": "keyword search over the same corpus"
   143	  },
   144	  "roles": {
   145	    "inbox-router": {"models": ["jev", "haiku-5.5"], "output": "Typed rows from Slack drops", "check": "Jev class with confidence; low confidence goes to a person"},
   146	    "intel-scout": {"models": ["sonnet-5.5", "flash-3.8", "grok"], "output": "outliers, hooks, signals, trends, keywords", "check": "Outlier rule, trend rule, link check"},
   147	    "story-miner": {"models": ["sonnet-5.5"], "output": "events rows with evidence links", "check": "Every event has a link or a human note"},
   148	    "planner": {"models": ["opus-5.5"], "output": "Week plan and calendar rows", "check": "Team accepts on Monday"},
   149	    "idea-judge": {"models": ["jev", "deepseek-flash"], "output": "Gate results and pair ranks", "check": "Rerun agreement 85% or more"},
   150	    "scriptwriter": {"models": ["sonnet-5.5", "opus-5.5"], "output": "Script in cut-sheet format", "check": "engine script lint"},
   151	    "mentor": {"models": ["sol-6.1", "carbon-4", "opus-5.5"], "output": "critique.json", "check": "One accepted change or a stated reason", "note": "Sol and Carbon critique, merged by Opus"},
   152	    "editor": {"models": ["opus-5.5", "code"], "output": "takes.json, edl.json, composition", "check": "engine qc", "note": "Opus decides, code executes"},
   153	    "motion-designer": {"models": ["opus-5.5"], "output": "Blocks", "check": "hyperframes check, five-frame check, Jev frame checks"},
   154	    "still-designer": {"models": ["opus-5.5"], "output": "Slides, covers", "check": "hyperframes check, five-frame check, Jev frame checks"},
   155	    "product-filmmaker": {"models": ["opus-5.5"], "effort": "high", "output": "Film, fidelity.md", "check": "Fidelity pairs, claims ledger"},
   156	    "aeo-writer": {"models": ["sonnet-5.5", "deepseek-flash"], "output": "Page, JSON-LD", "check": "engine aeo lint, Sol claim check", "note": "SPEC 3.3 says Sonnet, Flash; Flash here is DeepSeek V4.1 Flash for variants, Gemini Flash stays on the search lane"},
   157	    "email-writer": {"models": ["sonnet-5.5", "deepseek-flash"], "output": "Drafts", "check": "engine email lint, Sol claim check"},
   158	    "qc-inspector": {"models": ["code", "jev"], "output": "qc.json", "check": "All checks pass"},
   159	    "judge-panel": {"models": ["sol-6.1", "carbon-4", "grok", "opus-5.5", "jev"], "output": "judge.json", "check": "SPEC section 6.3", "note": "Opus runs as a fresh-context judge in an empty folder with no session; Jev is the typed lane and never counts as a family"},
   160	    "gatekeeper": {"models": ["code"], "output": "Allow or refuse", "check": "Negative tests"},
   161	    "analyst": {"models": ["sonnet-5.5", "haiku-5.5", "opus-5.5"], "output": "Snapshots, dashboard, review", "check": "Figures match SQL"},
   162	    "auditor": {"models": ["astra-6.2", "fable-5.2"], "output": "Independent scorecard", "check": "Within 2 points of the code score"}
   163	  },
   164	  "judge_panel": {
   165	    "scoring_judges": {
   166	      "sol": {"model": "sol-6.1", "family": "openai"},
   167	      "opus": {"model": "opus-5.5", "family": "anthropic"},
   168	      "carbon": {"model": "carbon-4", "family": "google"},
   169	      "grok": {"model": "grok", "family": "xai"}
   170	    },
   171	    "typed_lane": {"model": "jev", "counts_as_family": false},
   172	    "min_families": 3,
   173	    "modality_source": "04-agents/judges/modality.json (written by `engine judge probe`; a judge is used for a modality only where it shows accepted)",
   174	    "calibration_source": "04-agents/judges/<type>/calibration.json (a judge is active for a type only if it ranks all 3 anchors above all 3 slop controls)"
   175	  }
   176	}

--- ROUTING.md ---
     1	# Model routing
     2	
     3	Generated from `04-agents/routing.json` (routing-v1.0.0, 2026-11-19). Do not edit by hand: change the JSON and run `engine judge routing --write`. `engine judge routing` fails when this copy is stale.
     4	
     5	## Billing rules
     6	
     7	- Subscription lanes only, plus the one approved metered lane. Never a billed Anthropic or OpenAI host.
     8	- Banned hosts: `api.anthropic.com`, `api.openai.com`.
     9	- Banned model ids: `fable-5-1`, `deepseek-v4-pro`, `gpt-6-terra`.
    10	- Metered, approved: `api.deepseek.com`: DeepSeek V4.1 Flash only, cap in 02-stack/budget.json, spend row first.
    11	
    12	## Step-down
    13	
    14	fable-5.2 -> opus-5.5 -> sonnet-5.5. haiku-5.5 takes status, labels, log triage and formatting; it is never a step-down for judgement.
    15	Rule: retry once on the same model, then step down one tier; log the step-down in the run row.
    16	
    17	## Models
    18	
    19	| Key | Model | Id | Effort | Backend | Status | Fallback |
    20	|---|---|---|---|---|---|---|
    21	| fable-5.2 | Claude Fable 5.2 | `claude-fable-5-2` | high | claude | active | opus-5.5 |
    22	| astra-6.2 | GPT-6.2 Astra | `gpt-6-astra` | xhigh | codex | on_request | sol-6.1 |
    23	| opus-5.5 | Claude Opus 5.5 | `claude-opus-5-5` | medium | claude | active | sonnet-5.5 |
    24	| sonnet-5.5 | Claude Sonnet 5.5 | `claude-sonnet-5-5` | default | claude | active | haiku-5.5 |
    25	| haiku-5.5 | Claude Haiku 5.5 | `claude-haiku-5-5` | default | claude | active | none |
    26	| sol-6.1 | GPT-6.1 Sol | `gpt-6.1-sol` | xhigh | codex | active | opus-5.5 |
    27	| carbon-4 | Gemini 4 Carbon | `gemini-4-carbon-high` | high | agy | active | sol-6.1, sonnet-5.5 |
    28	| flash-3.8 | Gemini 3.8 Flash | `gemini-3.8-flash` | default | agy | active | websearch |
    29	| grok | Grok | `grok-4.7` | default | grok | active | sol-6.1 |
    30	| grok-bot | Grok Bot | `grok.com bot` | n/a | external | active | none |
    31	| deepseek-flash | DeepSeek V4.1 Flash | `deepseek-flash` | high | deepseek | active | sonnet-5.5 |
    32	| kimi-k3 | Kimi K3 | `kimi-k3` | default | external | inactive | deepseek-flash |
    33	| jev | TypeSafe Jev | `jev-latest` | n/a | jev-mcp | active | sonnet-5.5 |
    34	| whisper-local | whisper-cli (local) | `large-v3-turbo` | n/a | local | active | none |
    35	| embeddinggemma | embeddinggemma (Ollama, local) | `embeddinggemma` | n/a | local | active | keyword-retrieval |
    36	| higgsfield | Higgsfield | `seedance-2.0, kling-3.0-turbo, gpt_image_2_6, nano_banana_2_1, seed_audio` | n/a | external | active | none |
    37	| code | Deterministic code | `n/a` | n/a | local | active | none |
    38	
    39	### Claude Fable 5.2 (`fable-5.2`)
    40	
    41	- Host: `claude-cli-oauth`. Billing: Max OAuth subscription.
    42	- Jobs: Planning (this spec's origin); Launch-film treatment; Goal check every second Monday: score the machine against the rubric and BRIEF.md section 8 and name one change; Rescue after Opus fails twice.
    43	- Limits: One run per two weeks plus the gates. Burns quota.
    44	
    45	### GPT-6.2 Astra (`astra-6.2`)
    46	
    47	- Host: `codex-cli-oauth`. Billing: ChatGPT/Codex OAuth subscription.
    48	- Jobs: Co-planner; Independent audit of evidence files at the gates and at acceptance-01 (criterion I4); Launch-narrative review.
    49	- Limits: On request only. `< /dev/null` always.
    50	
    51	### Claude Opus 5.5 (`opus-5.5`)
    52	
    53	- Host: `claude-cli-oauth`. Billing: Max OAuth subscription.
    54	- Jobs: Creative director and editor-in-chief: final script pass, take selection, EDL decisions, b-roll placement; All motion and still design, review page and dashboard design; Merge of critiques, weekly synthesis; Fresh-context Opus is a blind judge.
    55	- Limits: Design work always runs on Opus.
    56	
    57	### Claude Sonnet 5.5 (`sonnet-5.5`)
    58	
    59	- Host: `claude-cli-oauth`. Billing: Max OAuth subscription.
    60	- Jobs: Story miner; Script first drafts; Transcript-to-script alignment; Cut sheets; Intel extraction; AEO and email drafts; Digest assembly; QC orchestration; Engine code builders; Claude-side reviewers.
    61	- Limits: Default for subagents.
    62	
    63	### Claude Haiku 5.5 (`haiku-5.5`)
    64	
    65	- Host: `claude-cli-oauth`. Billing: Max OAuth subscription.
    66	- Jobs: Status lines; Labels; Log triage; CSV parsing; Caption formatting; Slack summaries; Link checks.
    67	- Limits: No judgement.
    68	
    69	### GPT-6.1 Sol (`sol-6.1`)
    70	
    71	- Host: `codex-cli-oauth`. Billing: ChatGPT/Codex OAuth subscription.
    72	- Jobs: Cross-family review of every engine change (gate CODE); Claim checker: find the promise, find the unsourced fact; Blind judge (family openai); Mentor critique A.
    73	- Limits: `< /dev/null` always.
    74	- Fallback note: a fresh-context Claude Opus is the second family when Sol is down.
    75	
    76	### Gemini 4 Carbon (`carbon-4`)
    77	
    78	- Host: `agy-cli`. Billing: Google Ultra subscription via agy.
    79	- Jobs: Blind judge 2 (family google): text, and frames through agy where the probe proves it; Mentor critique B; Whole-corpus reads of outlier transcripts; Creative reviewer.
    80	- Limits: Text-only through the :11458 proxy (scheduled jobs). Frames and video only through agy, and only where `engine judge probe` shows them accepted.
    81	
    82	### Gemini 3.8 Flash (`flash-3.8`)
    83	
    84	- Host: `agy-cli`. Billing: Google Ultra subscription via agy.
    85	- Jobs: Discovery: trend search, source finding, rising keywords, AEO result reads.
    86	- Limits: Search lane only.
    87	
    88	### Grok (`grok`)
    89	
    90	- Host: `grok-subscription`. Billing: SuperGrok subscription.
    91	- Jobs: Live X and culture signals; Would this stop a scroll hook check; Counterexample reader; Blind judge 3 (family xai); Fourth reviewer in an escalation audit.
    92	- Limits: Headless runs need `--prompt-file` and an explicit `--allow Read`; reads images only through its Read tool.
    93	
    94	### Grok Bot (`grok-bot`)
    95	
    96	- Host: `grok-subscription`. Billing: SuperGrok subscription.
    97	- Jobs: Phone capture hub: save this creator or link posts to #agent-inbox.
    98	- Limits: Never merges, sends or spends.
    99	
   100	### DeepSeek V4.1 Flash (`deepseek-flash`)
   101	
   102	- Host: `api.deepseek.com`. Billing: metered, approved lane; spend row before each call.
   103	- Jobs: 50 hook variants per idea; Caption and alt-text variants; Keyword expansion; JSONL transforms; Parallel mechanical code edits with tests behind them.
   104	- Limits: Metered. Never deepseek-v4-pro. Never architecture. Fails twice, then diagnose, then Sol.
   105	
   106	### Kimi K3 (`kimi-k3`)
   107	
   108	- Host: `n/a`. Billing: balance suspended.
   109	- Jobs: Reserved bulk long-context summaries.
   110	- Limits: Inactive.
   111	
   112	### TypeSafe Jev (`jev`)
   113	
   114	- Host: `jev-mcp`. Billing: TypeSafe account, one request per evaluation.
   115	- Jobs: Every yes/no or ranking: idea gates, hype and promise checks, rules 1-9, hook pairs, inbox routing; Frame checks: caption in safe zone, secrets on screen, person in an AI clip, cover title legible; Approval-evidence check; Typed checks next to the panel (promise no, hype no, both viewers follow yes).
   116	- Limits: Never generation, maths or dates. Gate on yes/no. Rank by pairs. Not a scoring family: it never counts toward the three families.
   117	- Fallback note: a Sonnet yes/no prompt, logged as a fallback.
   118	
   119	### whisper-cli (local) (`whisper-local`)
   120	
   121	- Host: `local`. Billing: none.
   122	- Jobs: Transcripts.
   123	- Limits: base.en for a draft only; never for a shipped caption.
   124	
   125	### embeddinggemma (Ollama, local) (`embeddinggemma`)
   126	
   127	- Host: `127.0.0.1:11434`. Billing: none.
   128	- Jobs: Topic retrieval, not style.
   129	- Limits: Retrieval only.
   130	
   131	### Higgsfield (`higgsfield`)
   132	
   133	- Host: `higgsfield`. Billing: subscription credits; weekly cap, then Devin.
   134	- Jobs: Seedance 2.0 draft b-roll; Kling 3.0 Turbo drafts; gpt_image_2_6 textures; nano_banana_2_1 reference edits; seed_audio effects only after a person reads the licence.
   135	- Limits: Log job IDs in the manifest. Run `higgsfield generate cost` first.
   136	
   137	### Deterministic code (`code`)
   138	
   139	- Host: `local`. Billing: none.
   140	- Jobs: Gatekeeper, QC checks, linters, hashing, the pass rule.
   141	- Limits: No judgement outside the written rules.
   142	
   143	## Roles
   144	
   145	| Role | Models | Output | Check |
   146	|---|---|---|---|
   147	| inbox-router | jev, haiku-5.5 | Typed rows from Slack drops | Jev class with confidence; low confidence goes to a person |
   148	| intel-scout | sonnet-5.5, flash-3.8, grok | outliers, hooks, signals, trends, keywords | Outlier rule, trend rule, link check |
   149	| story-miner | sonnet-5.5 | events rows with evidence links | Every event has a link or a human note |
   150	| planner | opus-5.5 | Week plan and calendar rows | Team accepts on Monday |
   151	| idea-judge | jev, deepseek-flash | Gate results and pair ranks | Rerun agreement 85% or more |
   152	| scriptwriter | sonnet-5.5, opus-5.5 | Script in cut-sheet format | engine script lint |
   153	| mentor | sol-6.1, carbon-4, opus-5.5 | critique.json | One accepted change or a stated reason |
   154	| editor | opus-5.5, code | takes.json, edl.json, composition | engine qc |
   155	| motion-designer | opus-5.5 | Blocks | hyperframes check, five-frame check, Jev frame checks |
   156	| still-designer | opus-5.5 | Slides, covers | hyperframes check, five-frame check, Jev frame checks |
   157	| product-filmmaker | opus-5.5 | Film, fidelity.md | Fidelity pairs, claims ledger |
   158	| aeo-writer | sonnet-5.5, deepseek-flash | Page, JSON-LD | engine aeo lint, Sol claim check |
   159	| email-writer | sonnet-5.5, deepseek-flash | Drafts | engine email lint, Sol claim check |
   160	| qc-inspector | code, jev | qc.json | All checks pass |
   161	| judge-panel | sol-6.1, carbon-4, grok, opus-5.5, jev | judge.json | SPEC section 6.3 |
   162	| gatekeeper | code | Allow or refuse | Negative tests |
   163	| analyst | sonnet-5.5, haiku-5.5, opus-5.5 | Snapshots, dashboard, review | Figures match SQL |
   164	| auditor | astra-6.2, fable-5.2 | Independent scorecard | Within 2 points of the code score |
   165	
   166	## Judge panel
   167	
   168	| Judge | Model | Family |
   169	|---|---|---|
   170	| sol | sol-6.1 | openai |
   171	| opus | opus-5.5 | anthropic |
   172	| carbon | carbon-4 | google |
   173	| grok | grok | xai |
   174	
   175	Typed lane: `jev` (never counts as a family). At least 3 families must pass. Modality: 04-agents/judges/modality.json (written by `engine judge probe`; a judge is used for a modality only where it shows accepted). Calibration: 04-agents/judges/<type>/calibration.json (a judge is active for a type only if it ranks all 3 anchors above all 3 slop controls).

--- STACK.md ---
     1	# Stack: every tool and model, with its fallback
     2	
     3	Pins live in `versions.lock.json` (checked by `bin/engine doctor`). Spend caps live in `budget.json`.
     4	Model routing per step is in `04-agents/ROUTING.md` (package P10). A person changes a pin or a cap.
     5	Agents do not.
     6	
     7	Rule for every row: the first lane is a subscription or a local tool. A metered lane is a fallback
     8	and needs `budget.json` to list it. `api.anthropic.com` and `api.openai.com` are never used; the
     9	adapter `03-pipelines/_lib/models.py` refuses both hosts and strips billed keys from the child
    10	environment.
    11	
    12	## Runtime
    13	
    14	| Piece | Choice | Pin | Fallback |
    15	|---|---|---|---|
    16	| Language | Python via `uv` | 3.12 (prefix) | none; `bin/engine` stops with a clear message |
    17	| Shell and scripts | zsh, `bin/engine` sh wrapper | n/a | `uv run bin/engine.py` directly |
    18	| Node (HyperFrames) | node | 24.22.1 (min) | `npx` fetches `hyperframes@0.9.70` on demand |
    19	| Data | JSONL files in `data/`, one writer lock | schema_version 1 | SQLite index is disposable: `engine db rebuild` |
    20	| Index | SQLite `data/engine.sqlite` (git-ignored) | stdlib | delete and rebuild |
    21	| Schedules | launchd `com.zs.zab.engine.*` (plists in `02-stack/launchd/`, package P12) | n/a | run the subcommand by hand |
    22	| Queue | Plane project ZAB via `zs-plane` | n/a | files under `data/` stay the record |
    23	| Human channel | `zs-slack inbox` | n/a | Plane comment |
    24	| Secrets | ZS Vault, `zsvault run --env NAME=<id> -- <cmd>` | n/a | none; stop and report |
    25	
    26	## Video and audio
    27	
    28	| Piece | Choice | Pin | Fallback |
    29	|---|---|---|---|
    30	| Captions and motion graphics | HyperFrames | 0.9.70 (exact) | none. ffmpeg here has no `ass`, `subtitles` or `drawtext` filter |
    31	| Encode, mux, loudness, QC | ffmpeg | 9.0.2 (exact; `libx264`, `h264_videotoolbox`) | none |
    32	| Decode check before publish | ffprobe | 9.0.2 (exact) | none |
    33	| Transcripts | `whisper-cli` with `large-v3-turbo` (size and sha pinned) | 1.9.5_2 (exact) | `base.en` model for a draft only; never for a shipped caption |
    34	| HDR to SDR | ffmpeg `zscale+tonemap` or `libplacebo` | probed by doctor | this ffmpeg has neither: `engine doctor` reports `tone-map: no`. HDR phone clips are converted on the phone (Most Compatible) or by a person before ingest |
    35	| Free voice (not shipped) | Kokoro-82M | not installed | none; no generated voice ships (rule 3) |
    36	| Generated b-roll and stills | Higgsfield CLI, `generate cost` before every job | 1.2.2 (exact) | Kie.ai then FAL, only from the OK list and only with a person's yes. Never product UI |
    37	| Generated audio | Higgsfield `seed_audio` | n/a | `assets/audio/LICENCES.md`: nothing ships until a person reads the licence; use no audio |
    38	
    39	## Models (all by subscription CLI or loopback proxy)
    40	
    41	| Model | Lane | Pin | Fallback |
    42	|---|---|---|---|
    43	| Claude Fable 5.2 | `claude -p --model claude-fable-5-2`, Max OAuth | claude 2.1.328 (min) | Opus 5.5. Fable 5.1 is banned |
    44	| Claude Opus 5.5 | `claude -p`, proxy :11455 | same | Sonnet 5.5 |
    45	| Claude Sonnet 5.5 | `claude -p` | same | Haiku 5.5 for trivial work only |
    46	| Claude Haiku 5.5 | `claude -p` | same | none |
    47	| GPT-6.1 Sol | `codex exec ... < /dev/null`, priority tier | codex 0.170.0 (min) | Claude fresh-context Opus as the second family |
    48	| GPT-6.2 Astra | `codex exec`, on request only | same | Sol |
    49	| Gemini 4 Carbon | `agy -p --model gemini-4-carbon-high`; scheduled jobs via :11458 (text only) | agy 1.5.12 (min) | Sol or a Claude subagent |
    50	| Gemini 3.8 Flash | `agy`, search and discovery | same | `WebSearch` |
    51	| Grok | `grok-subscription -p` | n/a | Sol |
    52	| DeepSeek V4.1 Flash | `codex-deepseek exec`, metered, cap in `budget.json` | n/a | Sonnet 5.5. Never `deepseek-v4-pro`; after two failures, diagnose, then Sol |
    53	| Kimi K3 | inactive (balance suspended) | n/a | DeepSeek Flash |
    54	| TypeSafe Jev | `jev_evaluate` MCP tool | n/a | Sonnet 5.5 yes/no prompt, logged as a fallback |
    55	| Embeddings | `embeddinggemma` on Ollama :11434 | n/a | keyword retrieval |
    56	
    57	Banned ids (refused by the adapter and by the manifest writer): `fable-5-1`, `deepseek-v4-pro`,
    58	`gpt-6-terra`. Step-down on failure: Fable 5.2, Opus 5.5, Sonnet 5.5; retry once.
    59	
    60	## Design and browser
    61	
    62	| Piece | Choice | Fallback |
    63	|---|---|---|
    64	| References | zs-design MCP | HTML study pages under `05-brand/references/` |
    65	| Our own design | Paper MCP (needs Paper.app open; not in the canvas product) | zs-design plus HTML |
    66	| Anonymous capture and QA | `agent-browser` | `ego-browser` where a login is needed |
    67	| Logged-in pages | `ego-browser` (EGO Lite) | a person does it |
    68	
    69	The machine never signs in to a social account to post. A person posts from the native app and
    70	sends back the URL.
    71	
    72	## Not in the stack
    73	
    74	Zernio, Buffer paid, Tella, Descript, Remotion, ElevenLabs direct, Postiz Cloud, ScrapeCreators,
    75	Apify, X API, warm-up tools, paid ads, AI avatars, scraping of TikTok or private Instagram. Any of
    76	them needs a person's yes to that exact spend (SPEC section 10).

--- README ---
     1	# ZS Agent Business: marketing engine
     2	
     3	The marketing and video-production system for ZAB (anchor ticket ZAB-68). It takes ideas and footage
     4	and turns them into approved posts, videos, AEO pages and emails. A person approves every public
     5	post, every send to a real person and every new spend (BRIEF.md §6).
     6	
     7	Started 2026-11-19. Spec: `01-plan/SPEC.md`. Done check: `01-plan/RUBRIC.md` (pass mark 98/100).
     8	
     9	| Folder | What |
    10	|---|---|
    11	| `00-research/` | Video briefs (`video-briefs/`) and tool research: Mousebot, video stack, distribution, intel, local inventory |
    12	| `01-plan/` | Planner briefs and specs (Fable 5.2, GPT-6.2 Astra), merged `SPEC.md`, `RUBRIC.md`, `WORKLIST.json` |
    13	| `02-stack/` | Tool decisions, model routing per step, install and config notes |
    14	| `03-pipelines/` | Runnable pipelines (scripts and CLIs): research, script, cut, render, package, approve, publish, learn |
    15	| `04-agents/` | Agent roles, prompts, skills and schedules |
    16	| `05-brand/` | Voice, visual system, motion tokens, caption styles |
    17	| `06-templates/` | HyperFrames compositions, cover and carousel templates, email and AEO page templates |
    18	| `07-outputs/` | Real example outputs, one folder per run, each with `manifest.json` (inputs, models, job IDs, rights line) |
    19	| `08-audit/` | Multi-model audits, rubric scores, fixes |
    20	| `assets/` | Large media (git-ignored): `raw/`, `generated/`, `renders/`, `stills/`, `audio/`. Index: `assets/INDEX.json` |
    21	
    22	Large media stays out of git (ZAB-97 decision: raw footage lives on Devin's drive). Every asset in
    23	`07-outputs/` and `assets/` has an entry in an index with its source, licence and job IDs.
    24	
    25	## Index of assets
    26	
    27	`assets/INDEX.json` lists every asset by ID and SHA-256, with source, licence and rights note. The
    28	tracked copy is `data/assets.jsonl` (the index file lives in git-ignored shared storage and is
    29	rebuilt from it). `bin/engine assets register|rebuild|verify|find`. Anything in `07-outputs/` is
    30	also listed in its run's `manifest.json`.
    31	
    32	## Command line
    33	
    34	    bin/engine --help            every built-in and every folder under 03-pipelines
    35	    bin/engine doctor            versions vs 02-stack/versions.lock.json, tone-map, golden diff, data health
    36	    bin/engine test              unit tests of _lib and every pipeline
    37	    bin/engine pipelines lint    each pipeline has cli.py (SUMMARY, register) and PIPELINE.md
    38	
    39	Built-ins (from `03-pipelines/_lib/builtin_cli.py`): `db` (rebuild, verify, schema, scan, repair),
    40	`data` (init, append, read, counts), `manifest verify`, `models` (list, audit, call), `assets`,
    41	`budget` (show, check), `scan secrets`, `pipelines`, `test`.
    42	
    43	### Pipeline contract
    44	
    45	A pipeline is a folder `03-pipelines/<name>/` with:
    46	
    47	- `cli.py`: a module-level `SUMMARY = "one line"` and `register(parser)`. `register` adds
    48	  arguments and calls `parser.set_defaults(func=fn)` where `fn(args) -> int` is the exit code.
    49	  `bin/engine` imports it only when that subcommand runs.
    50	- `PIPELINE.md`: one table with columns step, tool, inputs, output, owner, approval.
    51	- `tests/` (optional): `unittest` modules, picked up by `bin/engine test`.
    52	
    53	Shared code is `03-pipelines/_lib/`: `data` (Store), `db`, `manifest`, `models`, `runlog`, `budget`,
    54	`assets`, `atomic`, `hashing`, `secrets_scan`, `versions`, `schema`, `paths`. A pipeline imports
    55	it with `from _lib import ...`.
    56	
    57	## Data rules
    58	
    59	- JSONL files in `data/` are the record, one file per table (24 tables, `data/schema.json`).
    60	  `data/engine.sqlite` is a disposable index: delete it and run `bin/engine db rebuild`.
    61	- One writer at a time (`data/.writer.lock`). Each row is one append plus fsync. A torn last
    62	  record moves to `data/_quarantine/`. A repeated idempotency key writes once.
    63	- Rehearsal rows go in `data/_rehearsal/` and never count in live totals.
    64	- A correction is a new row with `supersedes`. Nothing is edited in place.
    65	- Every run writes `manifest.json` (inputs and outputs with SHA-256, models, prompt versions, tool
    66	  versions, Higgsfield jobs, `ai_generated`, rights block). `bin/engine manifest verify <path>`
    67	  re-hashes everything and fails on one changed byte.
    68	- Models are called only through `_lib/models.py`: subscription CLIs or loopback proxies. The
    69	  billed hosts `api.anthropic.com` and `api.openai.com` are refused. `bin/engine models audit`
    70	  checks every logged call.
    71	- Secrets come from ZS Vault and never appear in files, argv, logs or manifests.
    72	  `bin/engine scan secrets <path>` checks for them.
    73	- Spend: `02-stack/budget.json` holds the caps. A person edits it. `bin/engine budget check`
    74	  says whether a spend is allowed; a new vendor or a passed cap is refused.
    75	
    76	Stack and fallbacks: `02-stack/STACK.md`. Platform status: `02-stack/platform-apps.md`.

--- gitignore ---
nl: .gitignore: No such file or directory

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'git status --short; git log -5 --oneline -- 08-audit/checks/A1.py 08-audit/checks/A2.py 08-audit/checks/A3.py 08-audit/checks/A4.py' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 exited 128 in 0ms:
fatal: not a git repository (or any of the parent directories): .git
fatal: not a git repository (or any of the parent directories): .git

codex
- BLOCK [08-audit/checks/A3.py:10]: A run folder with outputs but no `manifest.json` is never enumerated, so adding a ninth run folder without a manifest still passes while eight existing manifests satisfy the count. Fix: discover every run folder from the output tree and require a verified manifest in each.
- BLOCK [08-audit/checks/A2.py:25]: The check only runs `db verify`; it never removes or rebuilds SQLite from JSONL, so a stale SQLite index with coincidentally equal counts passes a standalone `engine verify A2`. Fix: copy the data to a temp root, delete its SQLite file, run `db rebuild`, and compare the rebuilt counts.
- BLOCK [08-audit/checks/A4.py:12]: The SPEC 9 block is assigned to `block` but never parsed, while folders and files are hard-coded, so adding a required `09-evidence/` folder to SPEC 9 still passes. Fix: derive the required folder map from the extracted SPEC block and test those entries.
- BLOCK [08-audit/checks/A4.py:34]: `README.md` is accepted when it contains only `07-outputs`, `08-audit`, and the word `verify`; it can contain no asset IDs or SHA-256 values and still pass. Fix: require the README asset index to agree with every ID and SHA-256 in `assets/INDEX.json`.
- BLOCK [08-audit/checks/A4.py:31]: `engine assets verify` examines only entries already in `assets/INDEX.json`, so adding `assets/generated/new.png` while leaving the index unchanged still passes. Fix: enumerate actual asset files and require each one to have a matching index entry and hash.
- BLOCK [08-audit/checks/A4.py:49]: A document containing the word `fallback` anywhere passes even if it names no model or tool and assigns no fallback; the computed `models` set is unused. Fix: parse the routing and stack mappings and require a concrete fallback association for every model and pinned tool.
- BLOCK [08-audit/checks/A3.py:35]: Only the first 40 manifests receive `engine manifest verify`, while the manual loop silently skips missing inputs; with 41 valid entries, the 41st manifest can reference a nonexistent input and pass. Fix: verify every manifest and treat every missing listed input as a failure.
- BLOCK [08-audit/checks/A3.py:34]: A manifest with all required keys, a valid digest and rights block, but `inputs: []` and `outputs: []`, is accepted, and `checked > 100` can be satisfied by other manifests. Fix: require at least one output for every manifest and count rehashed files per manifest.
- BLOCK [08-audit/checks/A1.py:21]: HyperFrames, whisper, Claude, Codex, and agy are accepted solely from the doctor document, and the golden diff is accepted from its embedded record, so a doctor implementation reporting pinned versions and a successful diff while direct probes disagree still passes. Fix: independently execute every pinned probe and the golden diff in the check.
- BLOCK [08-audit/checks/A4.py:36]: Literal ignore strings can be present in comments, and `git check-ignore` is run only for SQLite and the anchors folder, so `assets/raw/` and `assets/renders/` can be unignored while A4 passes. Fix: run `git check-ignore` against representative paths for all four required rules.
- BLOCK [08-audit/checks/A1.py:34]: A doctor document with `ok: true`, valid version entries, and no `tone-map` result is converted to `tone_map_supported: "no"` and accepted as an answered probe. Fix: require a named tone-map check with an explicit `"yes"` or `"no"` answer.
- WARN [08-audit/checks/A1.py:28]: The direct ffmpeg and Higgsfield probes test only regex output and ignore `rc`, so wrappers that print the pinned version and exit 1 still pass. Fix: require `ff.ok` and `hf.ok` as well as the version match.
- WARN [08-audit/checks/A2.py:81]: The planted schema test treats any exception as a schema refusal, so an `OSError`, internal `TypeError`, or unrelated implementation failure passes the test without demonstrating validation. Fix: catch only `schema.ValidationError` and fail on every other exception.
- WARN [08-audit/checks/A2.py:73]: The live-tree assertion passes when every rehearsal JSONL is empty and no rehearsal rows exist; the temporary store proves mechanics but not that acceptance data is actually partitioned. Fix: require rehearsal rows in the real `data/_rehearsal/` tree and compare their counts against live totals.
- WARN [08-audit/checks/A3.py:49]: A valid manifest whose only output is an MP4 finds no victim after `*.mp4` files are excluded and reports a false failure. Fix: copy the selected video into the temp directory solely for the one-byte mutation test instead of excluding all videos.
hook: Stop
hook: Stop Completed
tokens used
124,973
- BLOCK [08-audit/checks/A3.py:10]: A run folder with outputs but no `manifest.json` is never enumerated, so adding a ninth run folder without a manifest still passes while eight existing manifests satisfy the count. Fix: discover every run folder from the output tree and require a verified manifest in each.
- BLOCK [08-audit/checks/A2.py:25]: The check only runs `db verify`; it never removes or rebuilds SQLite from JSONL, so a stale SQLite index with coincidentally equal counts passes a standalone `engine verify A2`. Fix: copy the data to a temp root, delete its SQLite file, run `db rebuild`, and compare the rebuilt counts.
- BLOCK [08-audit/checks/A4.py:12]: The SPEC 9 block is assigned to `block` but never parsed, while folders and files are hard-coded, so adding a required `09-evidence/` folder to SPEC 9 still passes. Fix: derive the required folder map from the extracted SPEC block and test those entries.
- BLOCK [08-audit/checks/A4.py:34]: `README.md` is accepted when it contains only `07-outputs`, `08-audit`, and the word `verify`; it can contain no asset IDs or SHA-256 values and still pass. Fix: require the README asset index to agree with every ID and SHA-256 in `assets/INDEX.json`.
- BLOCK [08-audit/checks/A4.py:31]: `engine assets verify` examines only entries already in `assets/INDEX.json`, so adding `assets/generated/new.png` while leaving the index unchanged still passes. Fix: enumerate actual asset files and require each one to have a matching index entry and hash.
- BLOCK [08-audit/checks/A4.py:49]: A document containing the word `fallback` anywhere passes even if it names no model or tool and assigns no fallback; the computed `models` set is unused. Fix: parse the routing and stack mappings and require a concrete fallback association for every model and pinned tool.
- BLOCK [08-audit/checks/A3.py:35]: Only the first 40 manifests receive `engine manifest verify`, while the manual loop silently skips missing inputs; with 41 valid entries, the 41st manifest can reference a nonexistent input and pass. Fix: verify every manifest and treat every missing listed input as a failure.
- BLOCK [08-audit/checks/A3.py:34]: A manifest with all required keys, a valid digest and rights block, but `inputs: []` and `outputs: []`, is accepted, and `checked > 100` can be satisfied by other manifests. Fix: require at least one output for every manifest and count rehashed files per manifest.
- BLOCK [08-audit/checks/A1.py:21]: HyperFrames, whisper, Claude, Codex, and agy are accepted solely from the doctor document, and the golden diff is accepted from its embedded record, so a doctor implementation reporting pinned versions and a successful diff while direct probes disagree still passes. Fix: independently execute every pinned probe and the golden diff in the check.
- BLOCK [08-audit/checks/A4.py:36]: Literal ignore strings can be present in comments, and `git check-ignore` is run only for SQLite and the anchors folder, so `assets/raw/` and `assets/renders/` can be unignored while A4 passes. Fix: run `git check-ignore` against representative paths for all four required rules.
- BLOCK [08-audit/checks/A1.py:34]: A doctor document with `ok: true`, valid version entries, and no `tone-map` result is converted to `tone_map_supported: "no"` and accepted as an answered probe. Fix: require a named tone-map check with an explicit `"yes"` or `"no"` answer.
- WARN [08-audit/checks/A1.py:28]: The direct ffmpeg and Higgsfield probes test only regex output and ignore `rc`, so wrappers that print the pinned version and exit 1 still pass. Fix: require `ff.ok` and `hf.ok` as well as the version match.
- WARN [08-audit/checks/A2.py:81]: The planted schema test treats any exception as a schema refusal, so an `OSError`, internal `TypeError`, or unrelated implementation failure passes the test without demonstrating validation. Fix: catch only `schema.ValidationError` and fail on every other exception.
- WARN [08-audit/checks/A2.py:73]: The live-tree assertion passes when every rehearsal JSONL is empty and no rehearsal rows exist; the temporary store proves mechanics but not that acceptance data is actually partitioned. Fix: require rehearsal rows in the real `data/_rehearsal/` tree and compare their counts against live totals.
- WARN [08-audit/checks/A3.py:49]: A valid manifest whose only output is an MP4 finds no victim after `*.mp4` files are excluded and reports a false failure. Fix: copy the selected video into the temp directory solely for the one-byte mutation test instead of excluding all videos.

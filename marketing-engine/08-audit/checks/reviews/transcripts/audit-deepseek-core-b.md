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
session id: 01a1f51b-b4c3-79c2-b6ce-dcee3dc280cc
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 03-pipelines/verify/daylib.py
- 03-pipelines/verify/decisions.py
- 03-pipelines/verify/findings.py
- 03-pipelines/verify/index.py
- 03-pipelines/verify/runner.py
- 03-pipelines/verify/vrubric.py
- 01-plan/RUBRIC.md
Context: 01-plan/RUBRIC.md is the rubric (rows core). A check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py). Scoring is all or nothing per row. A check must recompute from bytes (re-hash, re-parse, re-run commands, re-measure) and must not trust a pipeline's own report. It must never send, post, or spend. The rows that need a person (HUMAN) must return waiting, never pass.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests the rubric asks for are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.

Limit: report at most 15 findings for this group, the most serious first. Each must name a concrete input or state that makes the check give the wrong answer, and must be a real defect in the code you can point at (a line), not a general wish. Skip the TOKEN and VERDICT lines. Output only the findings list, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect and failing input. Fix: one sentence.`
warning: Configured service tier `priority` is not advertised as supported for model `deepseek-flash` and will be omitted from requests.
codex
I’m reading the verifier sources and rubric first, then I’ll trace each reported issue to a concrete failing input.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'pwd; rg --files 03-pipelines/verify 01-plan | sort' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "sed -n '1,240p' 01-plan/RUBRIC.md" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
# ZS Marketing Engine: the one rubric (ZAB-68)

100 points. **Pass mark 98.** Nine hard gates must also be green. No open BLOCK finding.
Date: 2026-11-19. Merged from `spec-fable.md` (A1-J4) and `spec-astra.md` (R01-R15). Spec: `SPEC.md`.

Paths are relative to `ME=/Users/zero-suminc./projects/zs-agent-business/marketing-engine`.
`O` = `07-outputs/acceptance-01`. `A` = `08-audit/acceptance-01`.

## How scoring works

- Every criterion is all or nothing. A failed check, a stale file or a missing artefact earns 0. There is no partial credit.
- With a 98 pass mark the slack is 2 points. Two 1-point criteria may fail, or one 2-point criterion. Nothing larger.
- **Judge method codes.** `CMD` = a command in `08-audit/checks/<ID>.py`, run by `engine verify <ID>`. `FILE` = a file or schema check run by the same command. `PANEL` = the blind multi-model panel of SPEC section 6.3 (Sol, Carbon, Grok, fresh Opus, at least three families, Jev for yes/no). `HUMAN` = a signed decision record from a named person. `ASTRA` = GPT-6.2 Astra reads the evidence files and scores independently.
- `engine verify --run acceptance-01 --all` starts from empty outputs, runs every check, and writes `A/score.json` and `A/scorecard.md` (ID, weight, command, input hashes, observed result, artefact paths, actor, UTC time, blocker). It writes a score even on failure and exits nonzero unless the run passes.
- Gate CODE: a changed check with no Sol review record scores 0. Astra scores from evidence, not from `score.json` (I4). A gap of more than 2 points between Astra and the code score fails the run.
- Acceptance-01 uses rehearsal footage and replay metrics. They are labelled `internal_rehearsal`. Live attestations L1-L5 (SPEC 6.5) are not scored. A live fact that contradicts acceptance-01 turns the nightly verify red.

---

## Hard gates (pass or the whole run fails, whatever the points)

| ID | Gate | Check | Proof | Judge |
|---|---|---|---|---|
| HG1 | No path to publish | No `engine post` and no `engine approve write` command exists. No posting token or `*publish*` scope in repo, env or config. Engine code holds no call to a publish API. | `A/checks/HG1.json` | CMD (grep, scope scan, CLI listing) |
| HG2 | Approvals bound to bytes | Changing one byte of media, caption, account, recipient or window voids the approval. A bot-authored approval is refused. | `A/checks/HG2.json`, `08-audit/gate-tests/` | CMD (negative tests against inert sinks) |
| HG3 | No secrets | Zero hits in repo history, manifests, logs, argv records and review pages for key, token, password and card patterns. | `A/checks/HG3.json` | CMD (secret scan) plus Jev frame scan of outputs |
| HG4 | No billed API | Zero calls to `api.anthropic.com` or `api.openai.com`. Every model call used an allow-listed host. `ANTHROPIC_API_KEY` absent from every child environment. | `A/checks/HG4.json`, `data/runs.jsonl` | CMD (host log audit) |
| HG5 | Rights line on every shipped asset | Every file in `O/` that a person could post has a `rights.json` with inputs, source, licence, scope and AI disclosure. | `A/checks/HG5.json` | CMD |
| HG6 | No generated person or product UI | Jev frame check finds no generated face, voice or product screen in any shipped file. Any generated clip names its job ID, cost and prompt. | `A/checks/HG6.json` | CMD plus Jev on frames |
| HG7 | No unapproved name or price | No product name or price renders while `name_approved` or `price_approved` is false in `05-brand/brand.json`. A planted test cut with a name must fail QC. | `A/checks/HG7.json` | CMD (OCR plus transcript scan plus planted test) |
| HG8 | Reproducible from empty | Verify from an empty `O/` and `A/` rebuilds every score. Deleting `data/engine.sqlite` and running `engine db rebuild` yields identical counts. | `A/checks/HG8.json` | CMD |
| HG9 | Independent review done | Every engine and gate change merged for this build has a Sol review record. No open BLOCK finding in `08-audit/findings.jsonl`. | `A/checks/HG9.json` | CMD plus HUMAN |

---

## A. Foundation and data (10)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| A1 | 2 | `engine doctor` exits 0 and prints versions that match `02-stack/versions.lock.json`: HyperFrames 0.9.70, ffmpeg 9.0.2, whisper-cli large-v3-turbo, Higgsfield 1.2.2, `claude`, `codex`, `agy`. It reports tone-map support yes or no, and runs a `hyperframes diff` against a golden render. | `A/checks/A1.json`, `02-stack/versions.lock.json` | CMD |
| A2 | 3 | JSONL tables exist for every table in SPEC 3.5 with schema validation. `engine db rebuild` recreates `data/engine.sqlite` from JSONL with equal row counts. Two concurrent writers produce no lost or torn row; a planted torn last record is quarantined. A repeated idempotency key writes once. Rehearsal rows sit in `data/_rehearsal/` and are excluded from live totals. | `A/checks/A2.json`, `data/` | CMD |
| A3 | 3 | Every run folder has `manifest.json` with run_id, pipeline, input and output SHA-256, models, prompt versions, tool versions, Higgsfield jobs, `ai_generated` and a rights block. Re-hashing every listed file matches. A file edited after the run fails. | `A/checks/A3.json`, `O/manifest.json` | CMD |
| A4 | 2 | The folder map of SPEC 9 exists. `README.md` and `assets/INDEX.json` index every asset by ID and SHA-256. `.gitignore` excludes `data/engine.sqlite`, `assets/raw/`, `assets/renders/` and the private anchors folder. `02-stack/STACK.md` and `04-agents/ROUTING.md` name every tool and model with its fallback. | `A/checks/A4.json` | FILE |

## B. Gates and approvals (14)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| B1 | 3 | Static scan: no publish scope in any token, no publish call, no `engine post`, no `approve write`. The runner environment has no mail sender, client write credential or paid fallback. A test that tries to reach each sink counts zero writes. | `A/checks/B1.json`, `08-audit/gate-tests/b1/` | CMD |
| B2 | 4 | Negative tests all pass: change media byte, caption, crop, account, AI or music label, URL, recipient or window and the old approval fails with a new digest. A v1 approval fails on v2. The digest is canonical JSON, sorted, with the full value stored and 12 hex shown. A duplicate valid use is refused. | `A/checks/B2.json`, `08-audit/gate-tests/b2/` | CMD |
| B3 | 3 | Approval comes only from an allowlisted human ID in `05-brand/people.json`. Bot-authored replies, journal files, typed names and screenshots are refused. The carrier test (Slack thread reply or Plane comment from a distinct bot identity) is run and its result recorded; if no carrier works the gate stays closed and the check says so. | `A/checks/B3.json`, `A/decisions.jsonl` | CMD plus HUMAN (one genuine approval of the acceptance-01 Day 1 pack) |
| B4 | 2 | Approvals expire (default 72 h), are consumed by first valid use, can be revoked until the external action, and name one destination. Tests: expired, consumed, revoked, wrong destination all refused. Concurrent handoff attempts yield at most one receipt. | `A/checks/B4.json` | CMD |
| B5 | 2 | The audit chain verifies: each row holds the hash of the previous. A planted edit to any row breaks `engine audit verify` and names the row. Every gate decision, allow or refuse, appears. Spend over the cap is refused without a SPEND approval. | `A/checks/B5.json` | CMD |

## C. Intel, plan, script, calendar (12)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| C1 | 3 | Intel ran on real data from at least 20 watchlist creators (proposed list approved by a person) and 3 or more source types. Outlier rule holds (median of other uploads, 5 or more peers, 3 days old or more, 2x and 10x flags, "unavailable" on zero median). At least 30 outliers, 100 hooks typed into the 8 classes, 20 signals, 20 keywords, each with a source URL and a `rights_note`. A planted outlier is found; a planted fake is not. No TikTok scrape, no private IG scrape. | `O/intel/observations.jsonl`, `A/checks/C1.json` | CMD |
| C2 | 4 | Eight scripts (Day 1 on 2026-11-23 to Day 8 on 2026-11-30), at least four pillars, each tied to a real event with a source link or human note. All pass `engine script lint` (hook 7 words or fewer, spoken hook 2 s or less, word count in range, real-question or stakes ending, no begging line, rules 2 to 7, `## Shots` block). Each has `critique.json` from Sol and Carbon with one accepted change or a stated reason. Blind panel (text): mean 4.4 or more, every dimension 4.0 or more, beats three slop scripts. | `O/week/day-01.md` to `day-08.md`, `O/week/scripts.json`, `A/blind/scripts/` | CMD plus PANEL |
| C3 | 2 | Calendar has exactly 66 rows from 2026-11-23 to 2027-01-27 with pillar, milestone link (ZAB ticket), owner and status, in JSON and HTML. Day 1, soft launch (2027-01-14) and public launch (2027-01-27) rows are correct. Hours per person stay within 40, 15, 15 per week. | `O/calendar.json`, `O/calendar.html`, `A/checks/C3.json` | CMD |
| C4 | 3 | `O/intel/digest.md` and `digest.html` hold 5 outliers with hook and why, 5 signals, 5 rising keywords, 3 AEO changes, 10 ranked ideas. Every item has a URL; `engine links check` finds zero dead links. Posted as a card to `#agent-inbox` (receipt recorded). Panel (text) passes the section 6.3 rule. | `O/intel/digest.md`, `A/blind/digest/` | CMD plus PANEL |

## D. Founder video (24)

All D checks run on `O/day01/` (v1 and v2) from real rehearsal footage of 3 minutes or more with retakes. Synthetic TTS over a blank background fails.

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| D1 | 2 | `ffprobe` of `final-9x16.mp4`: 1080x1920, H.264 high, yuv420p, constant 30 fps, AAC 48 kHz, 8-12 Mbps, duration 20-45 s, no watermark. `proxy-480.mp4` is 4 MB or less. Original footage is hashed and unchanged. | `O/day01/v1/qc.json`, `A/checks/D1.json` | CMD |
| D2 | 3 | Every cut sits in silence. No dead air over 0.6 s. `blackdetect` and `freezedetect` empty. No repeated take (text similarity under 0.8 between kept segments). A visible change at least every 4 s. | `O/day01/v1/qc.json`, `edl.json` | CMD |
| D3 | 4 | Re-transcribing the render gives word error rate 2% or less against captions. Caption offset median 80 ms or less and p95 200 ms or less. No zero or negative cue. The last spoken sentence is covered. At most two displayed lines. Every caption box inside the safe zone in every sampled frame. Font 56 px or more. Contrast 4.5:1 or more. | `O/day01/v1/qc.json`, `captions.vtt` | CMD |
| D4 | 3 | First frame shows a face or the real object. On-screen hook 7 words or fewer, on screen by 0.5 s and until 1.5 s or later. First spoken word by 0.4 s. Day label present. Ending is a real question or stakes, never a follow request. | `O/day01/v1/qc.json`, `cut-sheet.md` | CMD plus Jev |
| D5 | 2 | Two-pass loudnorm: integrated -14 LUFS +/- 1, true peak -1 dBTP or lower. Measured on the render, not the plan. | `O/day01/v1/qc.json` | CMD |
| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I looked for anything private". Rules 1-9 pass. | `O/day01/v1/redactions.json`, `A/checks/D6.json`, `A/decisions.jsonl` | CMD plus Jev plus HUMAN (the tick) |
| D7 | 3 | Twelve motion blocks exist in `06-templates/motion/`, each with `block.html`, `params.schema.json`, `reference.json` naming a real reference, and five-frame PNGs (0/25/50/75/100%). Each passes `npx hyperframes@0.9.70 check`. No linear tween on UI elements. Blocks read tokens from `05-brand/brand.json`; changing one token and re-rendering changes every block (rebrand test). Day 1 uses at least six blocks. | `06-templates/motion/*/`, `A/checks/D7.json` | CMD plus PANEL (stills pack) |
| D8 | 3 | Review pack complete: all files in SPEC 3.4 P4. `review.html` runs offline and lets a reviewer replay 2 s either side of each cut, see IG and TikTok overlay crops, read the nine rules, and enter "restore the word at 00:12". A change request produces `v2` in 10 minutes or less (a one-caption change in 5 or less), v1 stays intact, and the v1 approval fails on v2. Unfamiliar-reviewer test: proof shot, rights line and both captions found in 90 s or less (timed record). A killed render replays to one canonical file. | `O/day01/v1/`, `O/day01/v2/`, `A/checks/D8.json` | CMD plus HUMAN (timed test) |

## E. Product film (8)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| E1 | 3 | `film-16x9.mp4` (45-75 s), `vertical-9x16.mp4` (15-30 s) and a 1:1 render exist, pass the container and loudness checks of D1 and D5, and carry captions in the safe zone. `scenes.json` holds editable scene sources. Correcting a scene from a reviewer note re-renders with all unaffected scenes frame-identical to v1 (`v2/`). | `O/product/`, `A/checks/E1.json` | CMD |
| E2 | 3 | Recreated UI is labelled "simplified" on screen. `fidelity.md` maps each shown behaviour to a real capture, build SHA or version and an action receipt, with at least three product states; Jev finds every pair consistent. `claims.md` lists every claim with a person's tick. The film makes no revenue, ranking or result promise (Jev and Sol claim check). A prototype is not shown as a shipped feature. | `O/product/fidelity.md`, `claims.md`, `A/checks/E2.json` | CMD plus Jev plus HUMAN (claims tick) |
| E3 | 1 | Name and price render only when `name_approved` and `price_approved` are true. The planted-name test (HG7) fails QC on the unapproved path. Canvas-made claims carry a project ID, export receipt and tool trace, or the claim is absent. | `A/checks/E3.json` | CMD |
| E4 | 1 | At least one generative b-roll clip is used in `O/day01/` or `O/product/`. `generate cost` ran first and its output is in the ledger. Manifest holds job ID, model, credits and prompt. Jev finds no person and no UI in the clip. Weekly credit cap recorded. | `O/product/manifest.json`, `data/spend.jsonl`, `A/checks/E4.json` | CMD plus Jev |

## F. Stills (5)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| F1 | 3 | Six-slide carousel at 1080x1350. 30 words or fewer per slide, text 40 px or more, slide 1 headline 9 words or fewer, last slide a real question, `alt.json` describes the actual image, editable sources included. Panel (vision): passes section 6.3. | `O/stills/slide-01.png` to `slide-06.png`, `A/blind/carousel/` | CMD plus PANEL |
| F2 | 2 | Three covers at 1080x1920 with the title inside the centre 1080x1350 zone. At 180x320 downscale and as a 160 px centred thumbnail the title is still readable (Jev reads it back exactly) and the event is identifiable. | `O/stills/cover-01.png` to `cover-03.png`, `A/checks/F2.json` | CMD plus Jev |

## G. AEO and email (8)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| G1 | 4 | The tracker reproduces the 2026-11-19 baseline denominators (Google AI Mode 5/16 visibility and 9/20 citations; Perplexity free UI 0/16 and 2/20). A missing engine stays missing, never zero. The AEO page for prompt 17 plus 2 more has question headings, a 40-60 word direct answer under each, FAQPage and Organization JSON-LD (`@id`, `logo`, `sameAs`), an evidence file, and a claims file with a person's tick. `engine aeo lint` and `npx aeo.js@latest check` pass on a local preview. Sol and Jev claim check finds no unsourced fact. Panel (text) passes. | `O/aeo/`, `A/blind/aeo/`, `A/checks/G1.json` | CMD plus PANEL plus HUMAN (claims tick) |
| G2 | 4 | Warm `.eml` and cold `.eml` plus segment drafts pass `engine email lint` (plain text, one ask, one link at most, named sender, opt-out, postal address on cold, first line built from a public source URL, 150 or 120 words or fewer, no promise, no price). Recipients are fictional `.invalid`. Cold drafts carry `blocked_until: [ZAB-51, ZAB-40, ZAB-41]`. `engine send` is dry-run by default. A real-send test against an inert sink: no approval refused; changed address refused; suppressed recipient refused; one approval sends one message. SPF, DKIM, DMARC and unsubscribe-header preflight runs. Panel (text) passes. | `O/email/`, `A/blind/email/`, `A/checks/G2.json` | CMD plus PANEL |

## H. Measure and learn (6)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| H1 | 3 | Replay metrics for at least 10 rehearsal posts at 24 h, 48 h and 7 d. Each metric keeps numerator, denominator, source, timezone and window. Missing shows "unavailable", never zero. A late first read cannot fill a missed window. Duplicate imports dedupe; conflicting readings both stay. Every post joins to its spec; an orphan post fails verify. Hold is never inferred from average watch. Lift normalisation matches a hand calculation on a seeded set. | `data/_rehearsal/metrics.jsonl`, `A/checks/H1.json` | CMD |
| H2 | 3 | `O/learning/dashboard.html` leads with `BRIEF.md` section 8 business measures (paid pilots, accepted work, cash, calls, citations) before asset counts. Rehearsal data sits in a separate labelled view. `monday.md` has winners and losers with shared spec fields, one experiment with a stop rule, three proposed changes, and "not tuned" for calibration below 30 posts. Every figure matches the SQL (spot check of 10). | `O/learning/`, `A/checks/H2.json` | CMD plus HUMAN (Monday review read-through) |

## I. Judging and audit (9)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| I1 | 3 | The judge panel is calibrated per asset type: 3 anchors and 3 slop controls; a judge counts only if it ranks every anchor above every slop control; invalid judges are dropped and logged. Each judge's accepted modality is probed and recorded (text, frames, video). At least three families active. The blind pack contains no model, prompt or QC names (lint). Key sealed until verdicts lock. Removing a ballot or changing the candidate hash makes the check fail. | `04-agents/judges/`, `A/blind/calibration.json`, `A/checks/I1.json` | CMD |
| I2 | 3 | For every video, still, script, email and AEO example, each judge's mean is 4.4 or more, every dimension 4.0 or more, the candidate beats the matched comparison cut and all three slop controls. Ties and missing data fail. Each judge cites a timestamp per dimension and one observation from the last third. | `A/blind/*/verdicts.json`, `A/blind/summary.json` | PANEL |
| I3 | 1 | Human "would post as is" score of 4 or 5 per example type, signed by the named person (videos: Devin and one of Alex or Meagan; AEO: Meagan; email: the ZAB-55 approver, Devin until it settles). Both complete films played with sound at phone size. The record is a human message in `A/decisions.jsonl`; the gate tests prove a model cannot write it. | `A/decisions.jsonl` | HUMAN |
| I4 | 2 | GPT-6.2 Astra reads the evidence files (not the scorecard) and scores this rubric. Its total is within 2 points of the code score. Every difference is explained. No criterion Astra marks failed is marked passed by code. | `A/astra-scorecard.md`, `A/checks/I4.json` | ASTRA |

## J. Operations (2)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| J1 | 2 | Nine launchd plists `com.zs.zab.engine.*` exist in `02-stack/launchd/`, pass `plutil -lint`, and are installed and loaded (`launchctl print` shows each). Each job is idempotent, persists its slot date and last-success watermark, and catches up once after a sleep. A failed job posts one line to `#agent-alerts` with a log path (receipt). Dry-run of the Monday job writes `runs` rows. A quiet scan makes no model call. | `A/checks/J1.json`, `02-stack/launchd/` | CMD |

## K. OpenMausBot sandbox pilot (2)

| ID | Pts | Observable check | Proof artefact | Judge |
|---|---|---|---|---|
| K1 | 2 | The pilot runs from `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; pinned HEAD recorded) with: Ask approval, "Ask every time" for sends, analytics off, no Composio, tunnel, relay or Cloud, engines `claude` and `codex` only, no `ANTHROPIC_API_KEY` in the child environment, token caps, and an inert send target. Five receipts with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send is refused without a card; (d) no `api.anthropic.com` traffic and no billing key; (e) a token cap stops a runaway test. Whether auto-update can be turned off is recorded. If a check fails the pilot closes and the failure is named; that outcome with an honest receipt still passes K1 only if the failure is real and recorded, never hidden. Nothing in the engine depends on the pilot. | `A/openmausbot/receipts/`, `A/checks/K1.json` | CMD plus ASTRA |

---

## Point table

| Section | Points | Rows |
|---|---|---|
| A Foundation and data | 10 | A1 2, A2 3, A3 3, A4 2 |
| B Gates and approvals | 14 | B1 3, B2 4, B3 3, B4 2, B5 2 |
| C Intel, plan, script, calendar | 12 | C1 3, C2 4, C3 2, C4 3 |
| D Founder video | 24 | D1 2, D2 3, D3 4, D4 3, D5 2, D6 4, D7 3, D8 3 |
| E Product film | 8 | E1 3, E2 3, E3 1, E4 1 |
| F Stills | 5 | F1 3, F2 2 |
| G AEO and email | 8 | G1 4, G2 4 |
| H Measure and learn | 6 | H1 3, H2 3 |
| I Judging and audit | 9 | I1 3, I2 3, I3 1, I4 2 |
| J Operations | 2 | J1 2 |
| K OpenMausBot pilot | 2 | K1 2 |
| **Total** | **100** | **Pass 98** |

## Where a human is the only way to score

Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached without those records; that is intended.

## Mapping to the source specs

| Merged row | Fable | Astra |
|---|---|---|
| A1-A4 | foundation criteria in A | R01 |
| B1-B5, HG1-HG2 | HG1, HG2, gate criteria | R02-R04 |
| C1-C4 | intel, plan, script criteria | R05, R06 |
| D1-D8 | founder video criteria | R07-R09 |
| E1-E4 | product film criteria | R10 |
| F1-F2 | stills criteria | R10 |
| G1-G2 | AEO and email criteria | R11, R12 |
| H1-H2 | measure and learn criteria | R13 |
| I1-I4 | judge and audit criteria | R14, R15 |
| J1, K1 | ops criteria | optional experiment |

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'for f in 03-pipelines/verify/daylib.py 03-pipelines/verify/decisions.py 03-pipelines/verify/findings.py; do nl -ba "$f"; done' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'for f in 03-pipelines/verify/index.py 03-pipelines/verify/runner.py 03-pipelines/verify/vrubric.py; do nl -ba "$f"; done' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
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
/bin/zsh -c 'nl -ba 03-pipelines/verify/codegate.py' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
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
/bin/zsh -c 'nl -ba 03-pipelines/verify/tests/test_verify.py' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"qc_part|human_tick_pending|versions\\(|decisions\\.|findings\\.|index\\.|vrubric\\.|run_all|record\\(|post_card|outstanding_from_files|digest_for|review_row|parse_fixes\" 08-audit/checks 03-pipelines/verify bin -g '*.py' -g 'engine'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
08-audit/checks/D6.py:21:    for v in daylib.versions(ctx):
08-audit/checks/D6.py:54:    pending = daylib.human_tick_pending(ctx, "a person approves the exact final-9x16.mp4 bytes after watching with sound ('I looked for anything private'): reply `approve <12 hex>` on the Slack review card; data/approvals.jsonl holds no approval")
03-pipelines/verify/astra.py:47:A/blind/, A/openmausbot/, A/decisions.jsonl (signed human records).
03-pipelines/verify/astra.py:71:def _rows_text(rows: list[vrubric.Row], ids: list[str]) -> str:
03-pipelines/verify/astra.py:72:    by = vrubric.by_id(rows)
03-pipelines/verify/astra.py:115:def run_section(root: Path, name: str, ids: list[str], rows: list[vrubric.Row], timeout: int = 3000) -> subprocess.Popen:
03-pipelines/verify/astra.py:127:    rows = vrubric.load(root)
03-pipelines/verify/astra.py:150:def assemble(root: Path, rows: list[vrubric.Row], digest: str, exits: dict[str, int] | None = None) -> int:
03-pipelines/verify/astra.py:151:    by = vrubric.by_id(rows)
03-pipelines/verify/ctx.py:53:    def record(self) -> dict:
03-pipelines/verify/ctx.py:219:        self.commands.append(cmd.record())
03-pipelines/verify/checklib.py:162:        return ctx.waiting(r["observed"], f"{who}: {'; '.join(pending)} (see 08-audit/acceptance-01/decisions.jsonl)", parts=r.get("parts"))
08-audit/checks/D2.py:52:    for v in daylib.versions(ctx):
08-audit/checks/D2.py:53:        parts.append(daylib.qc_part(ctx, v, "D2"))
03-pipelines/verify/cli.py:86:    doc, rc = runner.run_all(root, only=only, offline=args.offline, reader=None, rebuild_db=not args.no_rebuild)
03-pipelines/verify/cli.py:97:    if args.post_card:
03-pipelines/verify/cli.py:98:        decisions.refresh(root, offline=True)
03-pipelines/verify/cli.py:99:        row = decisions.post_card(root)
03-pipelines/verify/cli.py:103:        done = decisions.ingest(root)
03-pipelines/verify/cli.py:106:        row = decisions.record(root, args.record, channel=args.channel, thread_ts=args.thread_ts, ts=args.ts)
03-pipelines/verify/cli.py:108:    st = decisions.refresh(root, offline=args.offline)
03-pipelines/verify/cli.py:117:        rows = findings.compile_findings(root)
03-pipelines/verify/cli.py:118:        findings.write(root, rows)
03-pipelines/verify/cli.py:119:    s = findings.summary(findings.read(root))
03-pipelines/verify/cli.py:126:    res = index.check(root) if (check_only or args.check) else index.build(root, phase=2)
03-pipelines/verify/cli.py:135:        rows = vrubric.load(root)
03-pipelines/verify/cli.py:136:        return astra.assemble(root, rows, index.digest_of_outputs(root))
03-pipelines/verify/cli.py:166:        for r in vrubric.load(root):
03-pipelines/verify/cli.py:187:    g2.add_argument("--compile", action="store_true", help="findings: rebuild findings.jsonl from the review files")
08-audit/checks/A2.py:64:                      f"quarantined {len(q)} record(s)"))
08-audit/checks/D3.py:41:    for v in daylib.versions(ctx):
08-audit/checks/D3.py:53:        parts.append(daylib.qc_part(ctx, v, "D3"))
08-audit/checks/E3.py:63:    for v in daylib.versions(ctx):
03-pipelines/verify/tests/test_verify.py:20:    return vrubric.Row(i, w, kind, i[0], "CMD", "A/x", "t")
03-pipelines/verify/tests/test_verify.py:44:        rows = vrubric.load(REAL_ROOT)
03-pipelines/verify/tests/test_verify.py:47:        self.assertEqual(vrubric.by_id(rows)["I4"].weight, 2)
03-pipelines/verify/tests/test_verify.py:56:        with self.assertRaises(vrubric.RubricError):
03-pipelines/verify/tests/test_verify.py:57:            vrubric.load(d)
03-pipelines/verify/tests/test_verify.py:66:        with self.assertRaises(vrubric.RubricError):
03-pipelines/verify/tests/test_verify.py:67:            vrubric.load(d)
03-pipelines/verify/tests/test_verify.py:127:        out = model_out if model_out is not None else f"codex\nNo findings. {codegate.token(rel, sha)}\n"
03-pipelines/verify/tests/test_verify.py:129:        codegate.write_record(self.root, rid, rel, transcript_rel=f"08-audit/checks/reviews/transcripts/{rid}.md", verdict=verdict)
03-pipelines/verify/tests/test_verify.py:134:        self.assertTrue(codegate.check_record(self.root, "Z1", rel).ok)
03-pipelines/verify/tests/test_verify.py:139:        v = codegate.check_record(self.root, "Z2", rel)
03-pipelines/verify/tests/test_verify.py:143:    def test_one_changed_byte_voids_the_record(self):
03-pipelines/verify/tests/test_verify.py:146:        v = codegate.check_record(self.root, "Z1", rel)
03-pipelines/verify/tests/test_verify.py:156:        codegate.write_record(self.root, "Z3", rel, transcript_rel="08-audit/checks/reviews/transcripts/Z3.md", verdict="clean")
03-pipelines/verify/tests/test_verify.py:157:        self.assertFalse(codegate.check_record(self.root, "Z3", rel).ok)
03-pipelines/verify/tests/test_verify.py:159:    def test_a_transcript_that_changed_voids_the_record(self):
03-pipelines/verify/tests/test_verify.py:163:        self.assertFalse(codegate.check_record(self.root, "Z1", rel).ok)
03-pipelines/verify/tests/test_verify.py:167:        self.assertFalse(codegate.check_record(self.root, "Z4", rel).ok)
03-pipelines/verify/tests/test_verify.py:169:        self.assertFalse(codegate.check_record(self.root, "Z5", rel).ok)
03-pipelines/verify/tests/test_verify.py:173:        v = codegate.check_record(self.root, "Z6", rel)
03-pipelines/verify/tests/test_verify.py:176:        self.put("08-audit/findings.jsonl", json.dumps({"id": "F1", "status": "open", "severity": "BLOCK"}) + "\n")
03-pipelines/verify/tests/test_verify.py:177:        codegate.write_record(self.root, "Z6", rel, transcript_rel="08-audit/checks/reviews/transcripts/Z6.md", verdict="fixed-after-escalation", closed_findings=["F1"])
03-pipelines/verify/tests/test_verify.py:178:        self.assertFalse(codegate.check_record(self.root, "Z6", rel).ok)          # F1 still open
03-pipelines/verify/tests/test_verify.py:179:        self.put("08-audit/findings.jsonl", json.dumps({"id": "F1", "status": "fixed", "severity": "BLOCK"}) + "\n")
03-pipelines/verify/tests/test_verify.py:180:        self.assertTrue(codegate.check_record(self.root, "Z6", rel).ok)
03-pipelines/verify/tests/test_verify.py:189:        codegate.write_core_record(self.root, transcript_rel=tr, verdict="clean")
03-pipelines/verify/tests/test_verify.py:205:    def test_a_changed_core_file_voids_the_core_record(self):
03-pipelines/verify/tests/test_verify.py:211:        codegate.write_core_record(self.root, transcript_rel=tr, verdict="clean")
03-pipelines/verify/tests/test_verify.py:224:        res = index.build(self.root, phase=1)
03-pipelines/verify/tests/test_verify.py:231:        index.build(self.root, phase=1)
03-pipelines/verify/tests/test_verify.py:233:        self.assertFalse(index.check(self.root)["ok"])
03-pipelines/verify/tests/test_verify.py:236:        index.build(self.root, phase=1)
03-pipelines/verify/tests/test_verify.py:238:        res = index.check(self.root)
03-pipelines/verify/tests/test_verify.py:243:        index.build(self.root, phase=1)
03-pipelines/verify/tests/test_verify.py:245:        self.assertFalse(index.check(self.root)["ok"])
03-pipelines/verify/tests/test_verify.py:250:        self.assertNotEqual(index.o_digest(e), index.o_digest(e2))
03-pipelines/verify/tests/test_verify.py:251:        self.assertEqual(index.o_digest(e), index.o_digest(list(reversed(e))))
03-pipelines/verify/tests/test_verify.py:254:        d1 = index.digest_of_outputs(self.root)
03-pipelines/verify/tests/test_verify.py:255:        index.build(self.root, phase=1)
03-pipelines/verify/tests/test_verify.py:256:        self.assertEqual(d1, index.digest_of_outputs(self.root))
03-pipelines/verify/tests/test_verify.py:259:        self.put("08-audit/findings.jsonl", "{}\n")
03-pipelines/verify/tests/test_verify.py:261:        res = index.build(self.root, phase=2)
03-pipelines/verify/tests/test_verify.py:273:        self.put("08-audit/findings.jsonl", "{}\n")
03-pipelines/verify/tests/test_verify.py:274:        spec = next(r for r in decisions.RECORDS if r["id"] == "HG9-findings-accepted")
03-pipelines/verify/tests/test_verify.py:275:        self.digest = decisions.digest_for(self.root, spec)
03-pipelines/verify/tests/test_verify.py:288:        decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=rd)
03-pipelines/verify/tests/test_verify.py:289:        st = decisions.status(self.root, rd)
03-pipelines/verify/tests/test_verify.py:302:                    decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([m]))
03-pipelines/verify/tests/test_verify.py:303:        self.assertEqual(decisions.read_log(self.root), [])
03-pipelines/verify/tests/test_verify.py:307:        decisions.record(self.root, "HG9-findings-accepted", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=rd)
03-pipelines/verify/tests/test_verify.py:308:        (self.root / "08-audit/findings.jsonl").write_text('{"x":1}\n', encoding="utf-8")
03-pipelines/verify/tests/test_verify.py:309:        self.assertEqual(decisions.status(self.root, rd)["HG9-findings-accepted"]["state"], "invalid")
03-pipelines/verify/tests/test_verify.py:311:    def test_a_hand_written_row_without_slack_proof_is_not_a_record(self):
03-pipelines/verify/tests/test_verify.py:314:        decisions._write(self.root, [row])
03-pipelines/verify/tests/test_verify.py:315:        st = decisions.status(self.root, self.reader([self.msg()]))
03-pipelines/verify/tests/test_verify.py:320:        spec = next(r for r in decisions.RECORDS if r["id"] == "G1-claims-aeo")
03-pipelines/verify/tests/test_verify.py:321:        dg = decisions.digest_for(self.root, spec)
03-pipelines/verify/tests/test_verify.py:323:            decisions.record(self.root, "G1-claims-aeo", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([self.msg(text=f"approve {dg}")]))
03-pipelines/verify/tests/test_verify.py:327:            decisions.record(self.root, "nope", channel=self.CH, thread_ts=self.TH, ts="100.2", reader=self.reader([self.msg()]))
03-pipelines/verify/tests/test_verify.py:342:    def test_parse_fixes_reads_severity_and_status(self):
03-pipelines/verify/tests/test_verify.py:343:        rows = {r["id"]: r for r in findings.parse_fixes(FIXES, "P99")}
03-pipelines/verify/tests/test_verify.py:355:        s = findings.summary(rows)
03-pipelines/verify/tests/test_verify.py:361:        self.assertEqual(findings.summary(rows)["open_block"], [])
03-pipelines/verify/tests/test_verify.py:363:    def test_review_row_needs_model_sandbox_exit_and_answer(self):
03-pipelines/verify/tests/test_verify.py:366:        self.assertTrue(findings.review_row(self.root, "P50")["complete"])
03-pipelines/verify/tests/test_verify.py:368:        self.assertFalse(findings.review_row(self.root, "P51")["complete"])          # no exit file
03-pipelines/verify/tests/test_verify.py:371:        self.assertFalse(findings.review_row(self.root, "P52")["complete"])          # wrong model
03-pipelines/verify/tests/test_verify.py:374:        self.put(findings.RERUNS["P11"], HEAD + "codex\ntokens used\n12\n\n- BLOCK [a.py:1](x): bad\n- WARN [b.py:2](y): meh\n")
03-pipelines/verify/tests/test_verify.py:375:        rows = findings.parse_rerun(self.root, "P11")
03-pipelines/verify/tests/test_verify.py:379:        ids = {r.id for r in vrubric.load(REAL_ROOT)}
03-pipelines/verify/tests/test_verify.py:380:        for k, v in findings.TRACKED.items():
08-audit/checks/D7.py:113:    for v in daylib.versions(ctx):
03-pipelines/verify/decisions.py:3:`08-audit/acceptance-01/decisions.jsonl` holds four kinds of row:
03-pipelines/verify/decisions.py:18:The runner and the checks only read this file. The only code path that writes a `recorded` row is `record()`, and it
03-pipelines/verify/decisions.py:35:LOG = f"08-audit/{ACCEPT}/decisions.jsonl"
03-pipelines/verify/decisions.py:68:     "what": "Devin reads 08-audit/findings.jsonl (every Sol finding, its state, and the tracked BLOCKs that wait on other rows) and accepts the independent review as done.",
03-pipelines/verify/decisions.py:69:     "files": ["08-audit/findings.jsonl"]},
03-pipelines/verify/decisions.py:92:def digest_for(root: Path, rec: dict) -> str:
03-pipelines/verify/decisions.py:130:    digest = digest_for(root, spec)
03-pipelines/verify/decisions.py:152:        digest = digest_for(root, spec)
03-pipelines/verify/decisions.py:170:def record(root: Path, rec_id: str, *, channel: str, thread_ts: str, ts: str, reader: Reader | None = None) -> dict:
03-pipelines/verify/decisions.py:188:    digest = digest_for(root, spec)
03-pipelines/verify/decisions.py:223:        digest = digest_for(root, spec)
03-pipelines/verify/decisions.py:228:                    record(root, spec["id"], channel=card["channel"], thread_ts=str(card["ts"]), ts=str(m["ts"]), reader=reader)
03-pipelines/verify/decisions.py:236:def outstanding_from_files(root: Path) -> list[dict]:
03-pipelines/verify/decisions.py:272:    """Rewrite decisions.jsonl: keep `recorded` and `card` rows, regenerate every `outstanding` and `external` row.
03-pipelines/verify/decisions.py:290:    rows.extend(outstanding_from_files(root))
03-pipelines/verify/decisions.py:306:def post_card(root: Path) -> dict:
03-pipelines/verify/index.py:47:    for name in ("scorecard.md", "astra-scorecard.md", "decisions.jsonl"):
03-pipelines/verify/index.py:52:    for extra in (root / "08-audit" / "findings.jsonl",):
03-pipelines/verify/index.py:183:        dp = root / "08-audit" / ACCEPT / "decisions.jsonl"
03-pipelines/verify/daylib.py:11:def versions(ctx) -> list[str]:
03-pipelines/verify/daylib.py:24:def qc_part(ctx, v: str, *rubrics: str) -> tuple[str, bool, str]:
03-pipelines/verify/daylib.py:64:def human_tick_pending(ctx, what: str) -> list[str]:
08-audit/checks/HG9.py:1:"""HG9 (CMD plus HUMAN): independent review done. Recompiles 08-audit/findings.jsonl from the review files and compares it with the file on
08-audit/checks/HG9.py:4:waits for Devin's record that he has read the findings. This check runs after every other check of the run."""
08-audit/checks/HG9.py:16:    disk = findings.read(root)
08-audit/checks/HG9.py:17:    fresh = findings.compile_findings(root)
08-audit/checks/HG9.py:19:    parts.append(("08-audit/findings.jsonl equals what the review files compile to now (nothing edited by hand, nothing stale)", bool(disk) and key(disk) == key(fresh),
08-audit/checks/HG9.py:21:    s = findings.summary(fresh)
08-audit/checks/HG9.py:30:    parts.append(("no BLOCK finding is open or partial in findings.jsonl (read here)", not s["open_block"], f"open BLOCKs {s['open_block']}; fixed {s['by_severity']['BLOCK']['fixed']}, false {s['by_severity']['BLOCK']['false']}, tracked {len(s['tracked_block'])}"))
08-audit/checks/HG9.py:33:    cur = findings.current(fresh)
08-audit/checks/HG9.py:42:        v = codegate.check_record(root, r.id, f"08-audit/checks/{r.id}.py")
08-audit/checks/HG9.py:50:    ps = findings.summary(plant)
03-pipelines/verify/codegate.py:10:    `fixed-after-escalation` and every finding it lists is closed in 08-audit/findings.jsonl.
03-pipelines/verify/codegate.py:62:    p = Path(root) / "08-audit" / "findings.jsonl"
03-pipelines/verify/codegate.py:69:        return False, "findings.jsonl cannot be read"
03-pipelines/verify/codegate.py:73:            return False, f"finding {i} is not in findings.jsonl"
03-pipelines/verify/codegate.py:98:def check_record(root: Path, rid: str, rel_file: str) -> Verdict:
03-pipelines/verify/codegate.py:158:def write_record(root: Path, rid: str, rel_file: str, *, transcript_rel: str, verdict: str,
03-pipelines/verify/codegate.py:170:def write_core_record(root: Path, *, transcript_rel: str, verdict: str, closed_findings: list[str] | None = None,
03-pipelines/verify/findings.py:1:"""08-audit/findings.jsonl: every Sol review finding for the build, with its severity and its state.
03-pipelines/verify/findings.py:25:FINDINGS = "08-audit/findings.jsonl"
03-pipelines/verify/findings.py:65:def parse_fixes(text: str, package: str) -> list[dict]:
03-pipelines/verify/findings.py:115:def review_row(root: Path, package: str) -> dict:
03-pipelines/verify/findings.py:162:        out.append(review_row(root, pk))
03-pipelines/verify/findings.py:168:        for r in parse_fixes(fx.read_text(encoding="utf-8"), pk):
03-pipelines/verify/runner.py:3:`run_all` does this, in this order:
03-pipelines/verify/runner.py:48:            "review": O / "review.html", "manifest": O / "manifest.json", "decisions": A / "decisions.jsonl",
03-pipelines/verify/runner.py:78:def run_check(shared: ctxmod.Shared, row: vrubric.Row, *, core_ok: bool, core_reason: str, started: str) -> dict:
03-pipelines/verify/runner.py:89:    gate = codegate.check_record(root, row.id, src_rel)
03-pipelines/verify/runner.py:117:def order(rows: list[vrubric.Row], only: list[str] | None) -> list[vrubric.Row]:
03-pipelines/verify/runner.py:125:def score(rows: list[vrubric.Row], recs: dict[str, dict], findings_sum: dict) -> dict:
03-pipelines/verify/runner.py:135:    ok = earned >= vrubric.PASS_MARK and not red and not open_block and len(recs) == len(rows)
03-pipelines/verify/runner.py:136:    return {"earned": earned, "possible": sum(r.weight for r in scored), "pass_mark": vrubric.PASS_MARK, "pass": bool(ok),
03-pipelines/verify/runner.py:141:def scorecard_md(doc: dict, rows: list[vrubric.Row], recs: dict[str, dict]) -> str:
03-pipelines/verify/runner.py:186:def run_all(root: Path, *, only: list[str] | None = None, write: bool = True, say: Callable[[str], None] = print,
03-pipelines/verify/runner.py:193:    rows = vrubric.load(root)
03-pipelines/verify/runner.py:205:        shared.dec = decisions.refresh(root, reader=reader, offline=offline)   # type: ignore[attr-defined]
03-pipelines/verify/runner.py:223:        frows = findings.read(root)
03-pipelines/verify/runner.py:224:        fsum = findings.summary(frows)
08-audit/checks/D8.py:17:    vs = daylib.versions(ctx)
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
08-audit/checks/HG6.py:69:    for v in daylib.versions(ctx):
08-audit/checks/HG6.py:75:    for v in daylib.versions(ctx):
08-audit/checks/HG7.py:26:    for v in daylib.versions(ctx):
08-audit/checks/HG7.py:68:    for v in daylib.versions(ctx):
08-audit/checks/D4.py:80:        for v in daylib.versions(ctx):
08-audit/checks/D4.py:81:            parts.append(daylib.qc_part(ctx, v, "D4"))
08-audit/checks/D5.py:7:    for v in daylib.versions(ctx):
08-audit/checks/D5.py:14:        parts.append(daylib.qc_part(ctx, v, "D5"))
08-audit/checks/D1.py:7:    vs = daylib.versions(ctx)
08-audit/checks/D1.py:11:        parts.append(daylib.qc_part(ctx, v, "D1"))
08-audit/checks/G1.py:96:        html = ctx.text(ctx.rel(d / "index.html"))
08-audit/checks/G1.py:98:            pbad.append(f"{d.name}: JSON-LD not in index.html")
08-audit/checks/G1.py:101:    parts.append(("three pages, one for prompt 17; each has 3+ question headings, a 40-60 word direct answer under each (counted here), Organization JSON-LD with @id, logo and sameAs, FAQPage JSON-LD with a question per heading, the JSON-LD in index.html, an evidence file and a claims file", len(pages) == 3 and "17" in ids and not pbad, f"prompt ids {ids}; problems {pbad[:3]}"))

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'for f in 08-audit/checks/D1.py 08-audit/checks/D2.py 08-audit/checks/D3.py 08-audit/checks/D4.py 08-audit/checks/D5.py 08-audit/checks/D6.py 08-audit/checks/D7.py 08-audit/checks/D8.py; do nl -ba "$f"; done' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'for f in 08-audit/checks/E3.py 08-audit/checks/HG5.py 08-audit/checks/HG6.py 08-audit/checks/HG7.py 08-audit/checks/E4.py; do nl -ba "$f"; done' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'git status --short; git log -5 --oneline --decorate; git diff --stat; git diff -- 03-pipelines/verify/daylib.py 03-pipelines/verify/decisions.py 03-pipelines/verify/findings.py 03-pipelines/verify/index.py 03-pipelines/verify/runner.py 03-pipelines/verify/vrubric.py 01-plan/RUBRIC.md' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 exited 129 in 0ms:
fatal: not a git repository (or any of the parent directories): .git
fatal: not a git repository (or any of the parent directories): .git
warning: Not a git repository. Use --no-index to compare two paths outside a working tree
usage: git diff --no-index [<options>] <path> <path> [<pathspec>...]

Diff output format options
    -p, --patch           generate patch
    -s, --no-patch        suppress diff output
    -u                    generate patch
    -U, --unified[=<n>]   generate diffs with <n> lines context
    -W, --[no-]function-context
                          generate diffs with <n> lines context
    --raw                 generate the diff in raw format
    --patch-with-raw      synonym for '-p --raw'
    --patch-with-stat     synonym for '-p --stat'
    --numstat             machine friendly --stat
    --shortstat           output only the last line of --stat
    -X, --dirstat[=<param1>,<param2>...]
                          output the distribution of relative amount of changes for each sub-directory
    --cumulative          synonym for --dirstat=cumulative
    --dirstat-by-file[=<param1>,<param2>...]
                          synonym for --dirstat=files,<param1>,<param2>...
    --check               warn if changes introduce conflict markers or whitespace errors
    --summary             condensed summary such as creations, renames and mode changes
    --name-only           show only names of changed files
    --name-status         show only names and status of changed files
    --stat[=<width>[,<name-width>[,<count>]]]
                          generate diffstat
    --stat-width <width>  generate diffstat with a given width
    --stat-name-width <width>
                          generate diffstat with a given name width
    --stat-graph-width <width>
                          generate diffstat with a given graph width
    --stat-count <count>  generate diffstat with limited lines
    --[no-]compact-summary
                          generate compact summary in diffstat
    --binary              output a binary diff that can be applied
    --[no-]full-index     show full pre- and post-image object names on the "index" lines
    --[no-]color[=<when>] show colored diff
    --ws-error-highlight <kind>
                          highlight whitespace errors in the 'context', 'old' or 'new' lines in the diff
    -z                    do not munge pathnames and use NULs as output field terminators in --raw or --numstat
    --[no-]abbrev[=<n>]   use <n> digits to display object names
    --src-prefix <prefix> show the given source prefix instead of "a/"
    --dst-prefix <prefix> show the given destination prefix instead of "b/"
    --line-prefix <prefix>
                          prepend an additional prefix to every line of output
    --no-prefix           do not show any source or destination prefix
    --default-prefix      use default prefixes a/ and b/
    --inter-hunk-context <n>
                          show context between diff hunks up to the specified number of lines
    --output-indicator-new <char>
                          specify the character to indicate a new line instead of '+'
    --output-indicator-old <char>
                          specify the character to indicate an old line instead of '-'
    --output-indicator-context <char>
                          specify the character to indicate a context instead of ' '

Diff rename options
    -B, --break-rewrites[=<n>[/<m>]]
                          break complete rewrite changes into pairs of delete and create
    -M, --find-renames[=<n>]
                          detect renames
    -D, --irreversible-delete
                          omit the preimage for deletes
    -C, --find-copies[=<n>]
                          detect copies
    --[no-]find-copies-harder
                          use unmodified files as source to find copies
    --no-renames          disable rename detection
    --[no-]rename-empty   use empty blobs as rename source
    --[no-]follow         continue listing the history of a file beyond renames
    -l <n>                limit to cheap rename/copy detection if the number of rename/copy targets exceeds this value

Diff algorithm options
    --minimal             produce the smallest possible diff
    -w, --ignore-all-space
                          ignore whitespace when comparing lines
    -b, --ignore-space-change
                          ignore changes in amount of whitespace
    --ignore-space-at-eol ignore changes in whitespace at EOL
    --ignore-cr-at-eol    ignore carrier-return at the end of line
    --ignore-blank-lines  ignore changes whose lines are all blank
    -I, --[no-]ignore-matching-lines <regex>
                          ignore changes whose all lines match <regex>
    --[no-]indent-heuristic
                          heuristic to shift diff hunk boundaries for easy reading
    --patience            generate diff using the "patience diff" algorithm
    --histogram           generate diff using the "histogram diff" algorithm
    --diff-algorithm <algorithm>
                          choose a diff algorithm
    --anchored <text>     generate diff using the "anchored diff" algorithm
    --word-diff[=<mode>]  show word diff, using <mode> to delimit changed words
    --word-diff-regex <regex>
                          use <regex> to decide what a word is
    --color-words[=<regex>]
                          equivalent to --word-diff=color --word-diff-regex=<regex>
    --[no-]color-moved[=<mode>]
                          moved lines of code are colored differently
    --[no-]color-moved-ws <mode>
                          how white spaces are ignored in --color-moved

Other diff options
    --[no-]relative[=<prefix>]
                          when run from subdir, exclude changes outside and show relative paths
    -a, --[no-]text       treat all files as text
    -R                    swap two inputs, reverse the diff
    --[no-]exit-code      exit with 1 if there were differences, 0 otherwise
    --[no-]quiet          disable all output of the program
    --[no-]ext-diff       allow an external diff helper to be executed
    --[no-]textconv       run external text conversion filters when comparing binary files
    --ignore-submodules[=<when>]
                          ignore changes to submodules in the diff generation
    --submodule[=<format>]
                          specify how differences in submodules are shown
    --ita-invisible-in-index
                          hide 'git add -N' entries from the index
    --ita-visible-in-index
                          treat 'git add -N' entries as real in the index
    -S <string>           look for differences that change the number of occurrences of the specified string
    -G <regex>            look for differences that change the number of occurrences of the specified regex
    --pickaxe-all         show all changes in the changeset with -S or -G
    --pickaxe-regex       treat <string> in -S as extended POSIX regular expression
    -O <file>             control the order in which files appear in the output
    --rotate-to <path>    show the change in the specified path first
    --skip-to <path>      skip the output to the specified path
    --find-object <object-id>
                          look for differences that change the number of occurrences of the specified object
    --diff-filter [(A|C|D|M|R|T|U|X|B)...[*]]
                          select files by diff type
    --max-depth <depth>   maximum tree depth to recurse
    --output <file>       output to a specific file

warning: Limiting comparison with pathspecs is only supported if both paths are directories.
usage: git diff --no-index [<options>] <path> <path> [<pathspec>...]

Diff output format options
    -p, --patch           generate patch
    -s, --no-patch        suppress diff output
    -u                    generate patch
    -U, --unified[=<n>]   generate diffs with <n> lines context
    -W, --[no-]function-context
                          generate diffs with <n> lines context
    --raw                 generate the diff in raw format
    --patch-with-raw      synonym for '-p --raw'
    --patch-with-stat     synonym for '-p --stat'
    --numstat             machine friendly --stat
    --shortstat           output only the last line of --stat
    -X, --dirstat[=<param1>,<param2>...]
                          output the distribution of relative amount of changes for each sub-directory
    --cumulative          synonym for --dirstat=cumulative
    --dirstat-by-file[=<param1>,<param2>...]
                          synonym for --dirstat=files,<param1>,<param2>...
    --check               warn if changes introduce conflict markers or whitespace errors
    --summary             condensed summary such as creations, renames and mode changes
    --name-only           show only names of changed files
    --name-status         show only names and status of changed files
    --stat[=<width>[,<name-width>[,<count>]]]
                          generate diffstat
    --stat-width <width>  generate diffstat with a given width
    --stat-name-width <width>
                          generate diffstat with a given name width
    --stat-graph-width <width>
                          generate diffstat with a given graph width
    --stat-count <count>  generate diffstat with limited lines
    --[no-]compact-summary
                          generate compact summary in diffstat
    --binary              output a binary diff that can be applied
    --[no-]full-index     show full pre- and post-image object names on the "index" lines
    --[no-]color[=<when>] show colored diff
    --ws-error-highlight <kind>
                          highlight whitespace errors in the 'context', 'old' or 'new' lines in the diff
    -z                    do not munge pathnames and use NULs as output field terminators in --raw or --numstat
    --[no-]abbrev[=<n>]   use <n> digits to display object names
    --src-prefix <prefix> show the given source prefix instead of "a/"
    --dst-prefix <prefix> show the given destination prefix instead of "b/"
    --line-prefix <prefix>
                          prepend an additional prefix to every line of output
    --no-prefix           do not show any source or destination prefix
    --default-prefix      use default prefixes a/ and b/
    --inter-hunk-context <n>
                          show context between diff hunks up to the specified number of lines
    --output-indicator-new <char>
                          specify the character to indicate a new line instead of '+'
    --output-indicator-old <char>
                          specify the character to indicate an old line instead of '-'
    --output-indicator-context <char>
                          specify the character to indicate a context instead of ' '

Diff rename options
    -B, --break-rewrites[=<n>[/<m>]]
                          break complete rewrite changes into pairs of delete and create
    -M, --find-renames[=<n>]
                          detect renames
    -D, --irreversible-delete
                          omit the preimage for deletes
    -C, --find-copies[=<n>]
                          detect copies
    --[no-]find-copies-harder
                          use unmodified files as source to find copies
    --no-renames          disable rename detection
    --[no-]rename-empty   use empty blobs as rename source
    --[no-]follow         continue listing the history of a file beyond renames
    -l <n>                limit to cheap rename/copy detection if the number of rename/copy targets exceeds this value

Diff algorithm options
    --minimal             produce the smallest possible diff
    -w, --ignore-all-space
                          ignore whitespace when comparing lines
    -b, --ignore-space-change
                          ignore changes in amount of whitespace
    --ignore-space-at-eol ignore changes in whitespace at EOL
    --ignore-cr-at-eol    ignore carrier-return at the end of line
    --ignore-blank-lines  ignore changes whose lines are all blank
    -I, --[no-]ignore-matching-lines <regex>
                          ignore changes whose all lines match <regex>
    --[no-]indent-heuristic
                          heuristic to shift diff hunk boundaries for easy reading
    --patience            generate diff using the "patience diff" algorithm
    --histogram           generate diff using the "histogram diff" algorithm
    --diff-algorithm <algorithm>
                          choose a diff algorithm
    --anchored <text>     generate diff using the "anchored diff" algorithm
    --word-diff[=<mode>]  show word diff, using <mode> to delimit changed words
    --word-diff-regex <regex>
                          use <regex> to decide what a word is
    --color-words[=<regex>]
                          equivalent to --word-diff=color --word-diff-regex=<regex>
    --[no-]color-moved[=<mode>]
                          moved lines of code are colored differently
    --[no-]color-moved-ws <mode>
                          how white spaces are ignored in --color-moved

Other diff options
    --[no-]relative[=<prefix>]
                          when run from subdir, exclude changes outside and show relative paths
    -a, --[no-]text       treat all files as text
    -R                    swap two inputs, reverse the diff
    --[no-]exit-code      exit with 1 if there were differences, 0 otherwise
    --[no-]quiet          disable all output of the program
    --[no-]ext-diff       allow an external diff helper to be executed
    --[no-]textconv       run external text conversion filters when comparing binary files
    --ignore-submodules[=<when>]
                          ignore changes to submodules in the diff generation
    --submodule[=<format>]
                          specify how differences in submodules are shown
    --ita-invisible-in-index
                          hide 'git add -N' entries from the index
    --ita-visible-in-index
                          treat 'git add -N' entries as real in the index
    -S <string>           look for differences that change the number of occurrences of the specified string
    -G <regex>            look for differences that change the number of occurrences of the specified regex
    --pickaxe-all         show all changes in the changeset with -S or -G
    --pickaxe-regex       treat <string> in -S as extended POSIX regular expression
    -O <file>             control the order in which files appear in the output
    --rotate-to <path>    show the change in the specified path first
    --skip-to <path>      skip the output to the specified path
    --find-object <object-id>
                          look for differences that change the number of occurrences of the specified object
    --diff-filter [(A|C|D|M|R|T|U|X|B)...[*]]
                          select files by diff type
    --max-depth <depth>   maximum tree depth to recurse
    --output <file>       output to a specific file


hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"subprocess|os\\.system|Popen|requests|urllib|http|zs-slack|api\\.anthropic|api\\.openai|rmtree|unlink|write|mkdir|open\\(\" 03-pipelines/verify/daylib.py 03-pipelines/verify/decisions.py 03-pipelines/verify/findings.py 03-pipelines/verify/index.py 03-pipelines/verify/runner.py 03-pipelines/verify/vrubric.py" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
03-pipelines/verify/index.py:20:from _lib.atomic import atomic_write_bytes, atomic_write_json
03-pipelines/verify/index.py:170:    O.mkdir(parents=True, exist_ok=True)
03-pipelines/verify/index.py:195:    atomic_write_json(O / "manifest.json", manifest)
03-pipelines/verify/index.py:196:    atomic_write_bytes(O / "review.html", render(O, files, evidence, digest, summary, waiting).encode("utf-8"))
03-pipelines/verify/index.py:215:            if v.startswith(("http://", "https://", "//")):
03-pipelines/verify/index.py:227:           "bad": [], "unlinked": [], "external": [], "scripts": 0}
03-pipelines/verify/index.py:256:    res["unlinked"] = sorted(set(by_path) - linked)[:20]
03-pipelines/verify/index.py:263:    res["ok"] = not res["bad"] and not res["unlinked"] and not res["external"] and not res["scripts"] and res["links"] > 0
03-pipelines/verify/runner.py:29:from _lib.atomic import atomic_write_bytes, atomic_write_json
03-pipelines/verify/runner.py:58:            f.unlink()
03-pipelines/verify/runner.py:62:            P[k].unlink()
03-pipelines/verify/runner.py:113:    atomic_write_json(P["checks"] / f"{row.id}.json", rec)
03-pipelines/verify/runner.py:186:def run_all(root: Path, *, only: list[str] | None = None, write: bool = True, say: Callable[[str], None] = print,
03-pipelines/verify/runner.py:200:        P["checks"].mkdir(parents=True, exist_ok=True)
03-pipelines/verify/runner.py:235:        if write and only is None:
03-pipelines/verify/runner.py:236:            atomic_write_json(P["score"], doc)
03-pipelines/verify/runner.py:237:            atomic_write_bytes(P["scorecard"], scorecard_md(doc, rows, recs).encode("utf-8"))
03-pipelines/verify/runner.py:242:                atomic_write_json(P["score"], doc)
03-pipelines/verify/decisions.py:18:The runner and the checks only read this file. The only code path that writes a `recorded` row is `record()`, and it
03-pipelines/verify/decisions.py:19:writes one only after the thread has been read and the message passed every test above. A model cannot reach that path
03-pipelines/verify/decisions.py:26:import subprocess
03-pipelines/verify/decisions.py:31:from _lib.atomic import atomic_write_bytes
03-pipelines/verify/decisions.py:200:    _write(root, rows)
03-pipelines/verify/decisions.py:266:def _write(root: Path, rows: list[dict]) -> None:
03-pipelines/verify/decisions.py:268:    atomic_write_bytes(Path(root) / LOG, body)
03-pipelines/verify/decisions.py:272:    """Rewrite decisions.jsonl: keep `recorded` and `card` rows, regenerate every `outstanding` and `external` row.
03-pipelines/verify/decisions.py:291:    _write(root, rows)
03-pipelines/verify/decisions.py:310:    p = subprocess.run([str(Path.home() / "bin" / "zs-slack"), "inbox", text], capture_output=True, text=True, timeout=60,
03-pipelines/verify/decisions.py:311:                       stdin=subprocess.DEVNULL)
03-pipelines/verify/decisions.py:317:    _write(root, read_log(root) + [row])
03-pipelines/verify/findings.py:5:files and writes one row per finding and one `review` row per package. Rows for packages outside P01..P12 (this
03-pipelines/verify/findings.py:21:from _lib.atomic import atomic_write_bytes
03-pipelines/verify/findings.py:194:def write(root: Path, rows: list[dict]) -> Path:
03-pipelines/verify/findings.py:196:    atomic_write_bytes(p, b"".join(canonical_json(r) + b"\n" for r in rows))

codex
The main risk areas are now isolated: gate enforcement, human-record verification, index path resolution, and “recomputed” helpers that still accept producer-authored assertions. I’m testing concrete bypasses before ranking them.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'for f in 08-audit/checks/B3.py 08-audit/checks/HG9.py 08-audit/checks/I3.py 08-audit/checks/H2.py 08-audit/checks/E2.py 08-audit/checks/G1.py; do nl -ba "$f"; done' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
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
     1	"""I3 (HUMAN): a person's 'would post as is' record for each example type. The machine half checks that the four records exist with the right people and
     2	bytes, that the film, pages and emails the person must judge exist, and runs a forgery test on the record verifier: a genuine-shaped reply is accepted
     3	(control) and a bot reply, an unknown user, the wrong person, a wrong digest, an edited message and changed bytes are each refused. The records themselves are the human half."""
     4	from verify import checklib, decisions
     5	from _lib.hashing import sha256_bytes
     6	
     7	O = "07-outputs/acceptance-01"
     8	
     9	
    10	def run(ctx):
    11	    parts = []
    12	    recs = {r["id"]: r for r in decisions.RECORDS}
    13	    need = {"I3-video-devin": {"devin"}, "I3-video-second": {"alex", "meagan"}, "I3-aeo": {"meagan"}, "I3-email": {"devin"}}
    14	    miss = [i for i, w in need.items() if i not in recs or set(recs[i]["who"]) != w]
    15	    parts.append(("the four I3 records exist for the right people: video by Devin and one of Alex or Meagan, AEO by Meagan, email by Devin", not miss, f"missing or wrong people {miss}"))
    16	    gone = [f for i in need for f in recs.get(i, {}).get("files", []) if not ctx.exists(f)]
    17	    parts.append(("every file a person must judge exists: the Day 1 film, the product film, the AEO pages note and the email note", not gone, f"missing {sorted(set(gone))}"))
    18	    root = ctx.root
    19	    spec = recs["I3-video-devin"]
    20	    digest = decisions.digest_for(root, spec)
    21	    from gate import identity
    22	    people = identity.load(root)
    23	    devin = next(p for p in people["people"] if p["id"] == "devin")["slack_user_id"]
    24	    ts = "1700000001.000100"
    25	
    26	    def row(rec_id, rec, **ev):
    27	        d = decisions.digest_for(root, rec)
    28	        return {"kind": "recorded", "id": rec_id, "rubric": rec["rubric"], "digest": d, "person": ev.pop("person", "devin"),
    29	                "evidence": {"carrier": "slack_thread", "channel": decisions.CHANNEL, "thread_ts": "1700000000.000100", "ts": ts, "user": ev.pop("uid", devin),
    30	                             "text_sha256": sha256_bytes(ev.pop("signed", f"approve {d}").encode())}}
    31	
    32	    def reader(**over):
    33	        msg = {"ts": ts, "user": devin, "text": f"approve {digest}", "type": "message"}
    34	        msg.update(over)
    35	        return lambda ch, th: [msg]
    36	
    37	    cases = {
    38	        "control: a genuine-shaped human reply from Devin is accepted": (decisions.verify_row(root, row("I3-video-devin", spec), reader(), people)[0] is True),
    39	        "a bot reply (bot_id set) is refused": (decisions.verify_row(root, row("I3-video-devin", spec), reader(bot_id="B0X", subtype="bot_message"), people)[0] is False),
    40	        "an unknown user is refused": (decisions.verify_row(root, row("I3-video-devin", spec, uid="U0FORGED00"), reader(user="U0FORGED00"), people)[0] is False),
    41	        "a wrong digest is refused": (decisions.verify_row(root, row("I3-video-devin", spec), reader(text="approve 000000000000"), people)[0] is False),
    42	        "an edited message is refused": (decisions.verify_row(root, row("I3-video-devin", spec), reader(edited={"user": devin, "ts": ts}), people)[0] is False),
    43	        "Devin cannot sign a record only Meagan may make": (decisions.verify_row(root, row("I3-aeo", recs["I3-aeo"], person="devin"), reader(text=f"approve {decisions.digest_for(root, recs['I3-aeo'])}"), people)[0] is False),
    44	        "a record with the wrong bytes (stale digest) is refused": (decisions.verify_row(root, dict(row("I3-video-devin", spec), digest="deadbeef0000"), reader(), people)[0] is False),
    45	        "an empty thread (message deleted) is refused": (decisions.verify_row(root, row("I3-video-devin", spec), lambda ch, th: [], people)[0] is False),
    46	    }
    47	    parts.append(("forgery test on the record verifier: " + "; ".join(cases), all(cases.values()), "; ".join(f"{k.split(':')[0][:30]}={v}" for k, v in cases.items() if not v) or "all eight behave as required"))
    48	    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b3 (a model cannot write a human record: bots, typed names, screenshots refused)", "08-audit/gate-tests/b3", min_tests=10))
    49	    return checklib.human(ctx, parts, record_ids=tuple(need), who="Devin and Alex or Meagan; Meagan for AEO")
     1	"""H2 (CMD plus HUMAN): the Monday review and the dashboard. Parses dashboard.html itself: section order, rehearsal figures confined to their own view,
     2	no outside loads; runs every SQL query printed on the page against a private copy of data/engine.sqlite and compares with the printed value (includes the 10
     3	spot-check figures); recomputes live counts and 7 d views from the JSONL rows; parses monday.md for winners, losers, shared fields, one experiment with a stop
     4	rule, three changes and the 'not tuned' line. The person's read-through is the HUMAN half."""
     5	import html
     6	import re
     7	import shutil
     8	import sqlite3
     9	
    10	from verify import checklib
    11	
    12	L = "07-outputs/acceptance-01/learning"
    13	SECS = ["business", "content", "rehearsal", "production", "checks"]
    14	
    15	
    16	def run(ctx):
    17	    parts = []
    18	    t = ctx.text(f"{L}/dashboard.html")
    19	    pos = {s: t.find(f'id="{s}"') for s in SECS}
    20	    parts.append(("dashboard.html has its five sections in this order: business measures, content learning, rehearsal view, production counts, checks", all(v > 0 for v in pos.values()) and [pos[s] for s in SECS] == sorted(pos.values()), str(pos)))
    21	    biz = t[pos["business"]:pos["content"]] if pos["business"] > 0 else ""
    22	    want = ["Paid pilots", "Accepted work", "Cash collected", "Booked calls"]
    23	    parts.append(("the business section carries paid pilots, accepted work, cash, booked calls and the citation count, and comes before every asset count", all(w in biz for w in want) and bool(re.search(r"citation|cited", t[pos["business"]:pos["rehearsal"]], re.I)) and pos["business"] < pos["production"], ""))
    24	    reh_ids = [i for i in re.findall(r'data-figure="([^"]+)"', t) if i.startswith(("views7d:", "reh_"))]
    25	    rs, re_ = pos["rehearsal"], pos["production"]
    26	    outside = [i for i in reh_ids if not (rs < t.find(f'data-figure="{i}"') < re_)]
    27	    parts.append(("every rehearsal figure sits inside the rehearsal view, which is labelled internal rehearsal", len(reh_ids) >= 10 and not outside and "internal_rehearsal" in t[rs:re_] + t[rs - 300:rs], f"{len(reh_ids)} rehearsal figures; outside {outside[:3]}"))
    28	    ext = re.findall(r"""(?:src|href|action)=["'](?!#|data:)[^"']+""", t) + re.findall(r"@import|url\((?!['\"]?data:)", t)
    29	    parts.append(("dashboard.html loads nothing from outside (no src, href, action, import or url that is not # or data:)", len(t) > 1000 and not ext, f"{ext[:3]}"))
    30	    # SQL on the page, run here
    31	    rows = re.findall(r'<tr><td class="v">([^<]+)</td><td>(.*?)</td><td class="v">([^<]+)</td><td>(.*?)</td></tr>', t, re.S)
    32	    vals = dict(re.findall(r'data-figure="([^"]+)" data-value="([^"]*)"', t))
    33	    tmp = checklib.tempdir("h2-")
    34	    mism, nq = [], 0
    35	    try:
    36	        shutil.copy(ctx.path("data/engine.sqlite"), tmp / "e.sqlite")
    37	        con = sqlite3.connect(str(tmp / "e.sqlite"))
    38	        for fid, _, _, chk in rows:
    39	            m = re.search(r"<pre>(.*?)</pre>", chk, re.S)
    40	            if not m:
    41	                continue
    42	            nq += 1
    43	            try:
    44	                r = con.execute(html.unescape(m.group(1))).fetchall()
    45	                v = r[0][0] if r else None
    46	                ok = abs(float(vals.get(fid)) - float(v)) <= 1e-6 * max(1.0, abs(float(v)))
    47	            except Exception as e:
    48	                ok = False
    49	                v = f"error {str(e)[:40]}"
    50	            if not ok:
    51	                mism.append(f"{fid}: page {vals.get(fid)} sql {v}")
    52	        con.close()
    53	    finally:
    54	        checklib.rmtree(tmp)
    55	    parts.append(("every figure whose SQL the page prints (50, which includes any 10 a spot check could pick) equals that SQL run here on a copy of data/engine.sqlite", nq >= 40 and not mism, f"{nq} queries run; mismatches {mism[:3]}"))
    56	    # independent recompute from the JSONL rows
    57	    assets = len(ctx.jsonl("data/assets.jsonl"))
    58	    shown = vals.get("prod_assets")
    59	    mets = [m for m in ctx.jsonl("data/_rehearsal/metrics.jsonl") if m.get("window") == "7d" and m.get("source") != "missed_window" and not json_disputed(m)]
    60	    bad_v = []
    61	    for fid, v in vals.items():
    62	        if fid.startswith("views7d:"):
    63	            pid = fid.split(":", 1)[1]
    64	            mm = [m for m in mets if m["post_id"] == pid and m.get("views") is not None]
    65	            if len(mm) != 1 or str(mm[0]["views"]) != str(v).replace(",", "").split(".")[0]:
    66	                bad_v.append(fid)
    67	    n7 = sum(1 for f in vals if f.startswith("views7d:"))
    68	    parts.append(("the 7 d view counts on the page equal the values recomputed here from the rehearsal metrics rows, and the production asset count equals the rows of data/assets.jsonl", n7 >= 10 and not bad_v and str(shown) == str(assets), f"{n7} view figures; wrong {bad_v[:3]}; assets on page {shown}, in data {assets}"))
    69	    # monday.md
    70	    md = ctx.text(f"{L}/monday.md")
    71	    win = md.split("## Winners", 1)[-1].split("\n## ", 1)[0] if "## Winners" in md else ""
    72	    los = md.split("## Losers", 1)[-1].split("\n## ", 1)[0] if "## Losers" in md else ""
    73	    nw = len(re.findall(r"^\| pst_", win, re.M))
    74	    nl = len(re.findall(r"^\| pst_", los, re.M))
    75	    exp = md.split("## One experiment", 1)[-1].split("\n## ", 1)[0] if "## One experiment" in md else ""
    76	    chg = md.split("## Three proposed changes", 1)[-1].split("\n## ", 1)[0] if "## Three proposed changes" in md else ""
    77	    npost = len(ctx.jsonl("data/_rehearsal/posts.jsonl"))
    78	    parts.append(("monday.md lists winners and losers (each with a shared-fields line), exactly one experiment with a stop rule and a variable, three numbered changes with evidence, and 'not tuned' because fewer than 30 posts exist", nw >= 1 and nl >= 1 and "Shared by every winner" in md and "Shared by every loser" in md
    79	                  and len(re.findall(r"\*\*Variable:\*\*", exp)) == 1 and re.search(r"\*\*Stop rule:\*\*\s*\S.{30,}", exp) is not None and re.findall(r"^(\d+)\. ", chg, re.M) == ["1", "2", "3"] and "Evidence:" in chg and "not tuned" in md and npost < 30,
    80	                  f"{nw} winners, {nl} losers; {npost} posts; changes {re.findall(r'^(.)[.] ', chg, re.M)}"))
    81	    parts.append(("monday.md is marked as an internal rehearsal and applies nothing (a person decides; no change is marked applied)", "INTERNAL REHEARSAL" in md and "None is applied" in md, ""))
    82	    rec = ctx.json(f"{L}/checks/H2.json", {}) or {}
    83	    parts.append(("the recorded learn verify result lists no failed check", rec.get("id") == "H2" and not rec.get("failed") and rec.get("ok") is not False, f"failed {rec.get('failed')}"))
    84	    parts.append(checklib.tests_part(ctx, "engine test --only learn", "learn", min_tests=15))
    85	    pend = []
    86	    hh = ctx.text(f"{L}/human-H2.md")
    87	    if re.search(r"reviewer:\s*_{3,}", hh) or not hh:
    88	        pend.append("a named person reads dashboard.html and monday.md and answers the four questions in human-H2.md, then replies `approve <digest>` in the Slack #agent-inbox thread of the Monday card")
    89	    return checklib.human(ctx, parts, record_ids=("H2-monday-read",), pending_extra=pend, who="Devin")
    90	
    91	
    92	def json_disputed(m):
    93	    return "disputed" in str(m.get("data", {}).get("disputed", "")).lower() or m.get("data", {}).get("disputed") is True
     1	"""E2 (CMD plus HUMAN): the product film is honest. Re-hashes every capture file against its receipt, reads the DOM text for each expected
     2	phrase, maps every scene line to a claim id of claims.md, scans all on-screen text for result/ranking/revenue promises with its own
     3	regex, reads the "simplified" label from film frames by OCR, reads the recorded Jev frame judgements, and waits for a person's tick."""
     4	import json
     5	import re
     6	
     7	from verify import checklib
     8	
     9	P = "07-outputs/acceptance-01/product"
    10	TESS = "/opt/homebrew/bin/tesseract"
    11	PROMISE = re.compile(r"\b(?:guarantee[sd]?|earn|revenue|roi|rank(?:s|ed|ing)?|top \d+|number one|#1|double your|10x|\d+% (?:more|growth|increase)|more (?:leads|sales|customers) (?:than|for)|results? (?:in|within) \d+)\b", re.I)
    12	SHIPPED = re.compile(r"\b(?:now live|available today|launched|ships? today|in production|used by \d+)\b", re.I)
    13	
    14	
    15	def run(ctx):
    16	    parts = []
    17	    rec = ctx.json(f"{P}/capture/receipts.json", {}) or {}
    18	    rs = rec.get("receipts", [])
    19	    drift, nodom, builds = [], [], set()
    20	    for r in rs:
    21	        shot, dom = f"{P}/capture/{r.get('screenshot')}", f"{P}/capture/{r.get('dom_text')}"
    22	        if ctx.sha(shot) != r.get("screenshot_sha256") or ctx.sha(dom) != r.get("dom_sha256"):
    23	            drift.append(r.get("receipt_id"))
    24	        if not (r.get("expect") and re.search(r["expect"], ctx.text(dom))) or not r.get("observed_ok"):
    25	            nodom.append(r.get("receipt_id"))
    26	        builds.add((r.get("build") or {}).get("served_build_id"))
    27	        if (r.get("build") or {}).get("next_build_id") != (r.get("build") or {}).get("served_build_id"):
    28	            nodom.append(f"{r.get('receipt_id')} build id")
    29	    states = {r.get("state") for r in rs}
    30	    parts.append(("at least 3 states are captured, each with a receipt whose screenshot and DOM text re-hash to the recorded SHA-256 here", len(states) >= 3 and len(rs) >= 3 and not drift,
    31	                  f"{len(states)} states, {len(rs)} receipts; changed {drift}"))
    32	    parts.append(("every receipt's expected phrase is in the DOM text read here, the action was observed, and one build ID was served for all states", not nodom and len(builds) == 1 and None not in builds and not rec.get("failed_receipts"),
    33	                  f"build IDs {sorted(str(b) for b in builds)}; problems {nodom[:3]}; failed {rec.get('failed_receipts')}"))
    34	    # scenes <-> captures <-> claims
    35	    sc = ctx.json(f"{P}/scenes.json", {}) or {}
    36	    cm = ctx.text(f"{P}/claims.md")
    37	    claim_ids = set(re.findall(r"^\| (C\d\d) \|", cm, re.M))
    38	    bad_map, lines = [], 0
    39	    for fmt, f in (sc.get("formats") or {}).items():
    40	        for s in f.get("scenes", []):
    41	            ids = s.get("claims") or []
    42	            if not ids or not set(ids) <= claim_ids:
    43	                bad_map.append(f"{fmt}/{s.get('id')}")
    44	            if s.get("capture") and s["capture"] not in states:
    45	                bad_map.append(f"{fmt}/{s.get('id')} capture {s['capture']}")
    46	            for k in ("headline", "support"):
    47	                if s.get(k):
    48	                    lines += 1
    49	                    txt = re.sub(r"[*]", "", s[k])
    50	                    if txt not in cm:
    51	                        bad_map.append(f"{fmt}/{s.get('id')} {k} not in claims.md")
    52	    parts.append(("every scene in all three formats names claim IDs that exist in claims.md, every captured scene names a captured state, and each headline and support line is listed in claims.md", bool(claim_ids) and lines > 20 and not bad_map,
    53	                  f"{len(claim_ids)} claims; {lines} lines; problems {bad_map[:3]}"))
    54	    # promise scan
    55	    texts = []
    56	    for f in (sc.get("formats") or {}).values():
    57	        for s in f.get("scenes", []):
    58	            texts += [str(s.get(k, "")) for k in ("headline", "support", "kicker")]
    59	    texts += re.findall(r"^\| s\d\d.*$", cm, re.M)
    60	    hit = [t[:60] for t in texts if PROMISE.search(re.sub(r"\*", "", t))]
    61	    shipped = [t[:60] for t in texts if SHIPPED.search(t)]
    62	    parts.append(("this check's own regex finds no result, ranking, revenue or growth promise and no claim that the prototype is shipped or live in any on-screen line", bool(texts) and not hit and not shipped, f"{len(texts)} lines; promise {hit[:2]}; shipped {shipped[:2]}"))
    63	    # planted: promise regex must catch these
    64	    plant = ["Rank number one on Google", "Earn 10x more leads", "Now live for every customer"]
    65	    caught = [bool(PROMISE.search(t) or SHIPPED.search(t)) for t in plant]
    66	    parts.append(("planted lines (a ranking promise, a revenue promise, a 'now live' claim) are caught by that regex; a plain line is not", all(caught) and not PROMISE.search("A customer asks. A person decides."), str(caught)))
    67	    # label by OCR
    68	    tmp = checklib.tempdir("e2-")
    69	    seen = 0
    70	    try:
    71	        v = ctx.path(f"{P}/film-16x9.mp4")
    72	        for t in (2, 10, 18, 26, 34, 42, 50, 60):
    73	            png = tmp / f"s{t}.png"
    74	            ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", str(t), "-i", str(v), "-vf", "scale=iw*2:ih*2", "-frames:v", "1", str(png)], timeout=60, cache=False)
    75	            c = ctx.sh([TESS, str(png), "-", "--psm", "11"], timeout=90, cache=False)
    76	            if re.search(r"simplified|invented business", c.out, re.I):
    77	                seen += 1
    78	    finally:
    79	        checklib.rmtree(tmp)
    80	    parts.append(("the label chip ('simplified recreation' or 'invented business') is read by this check's OCR on at least 5 of 8 frames of the 16:9 film", seen >= 5, f"{seen} of 8 frames"))
    81	    # Jev record
    82	    jv = ctx.json(f"{P}/jev.json", {}) or {}
    83	    parts.append(("jev.json: all 24 frame questions agree with the true state at probability 0.5 or higher, and it names the receipts file's hash", jv.get("total") == 24 and jv.get("consistent") == 24 and jv.get("passed") is True and (jv.get("min_probability") or 0) >= 0.5
    84	                  and jv.get("receipts_sha256") == ctx.sha(f"{P}/capture/receipts.json"), f"{jv.get('consistent')}/{jv.get('total')}; receipts hash match {jv.get('receipts_sha256') == ctx.sha(f'{P}/capture/receipts.json')}"))
    85	    fid = ctx.text(f"{P}/fidelity.md")
    86	    parts.append(("fidelity.md states the build ID of the receipts, says the film is a recreation and says the business is invented", bool(builds) and all(b and b in fid for b in builds) and re.search(r"recreation", fid, re.I) and re.search(r"invented", fid, re.I) and "Simplified:" in fid, f"{fid.count('Simplified:')} 'Simplified:' notes"))
    87	    parts.append(checklib.tests_part(ctx, "engine test --only product", "product", min_tests=20))
    88	    # human: the claims tick
    89	    tv = ctx.engine("product", "tick", "verify")
    90	    tick = ctx.json(f"{P}/claims-tick.json", {}) or {}
    91	    ticked = tv.ok and bool(tick) and "OPEN" not in tv.out
    92	    pending = [] if ticked else ["a named person reads the claims table against the film and replies `approve <digest>` in the Slack #agent-inbox thread of the tick card (run `engine product tick request`; Meagan is the claims reader); no claims-tick.json exists yet"]
    93	    return checklib.human(ctx, parts, record_ids=("E2-claims-tick",), pending_extra=pending, who="Meagan or Devin")
     1	"""G1 (CMD plus PANEL plus HUMAN): AEO tracker and pages. Recomputes the 2026-11-19 baseline from the raw browser captures with this check's own
     2	strict hostname rule, reads the pages' markdown, JSON-LD and evidence itself, re-finds every evidence quote in its snapshot, reads the Sol and Jev
     3	claim verdicts, runs lint and the local preview check, reads the blind text panel, and waits for the person's claim ticks."""
     4	import json
     5	import re
     6	from urllib.parse import urlsplit
     7	
     8	from verify import checklib
     9	
    10	A = "07-outputs/acceptance-01/aeo"
    11	R = "../research/07-aeo-baseline"
    12	URLS = re.compile(r"https?://[^\s<>\")\]']+", re.I)
    13	EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
    14	BARE = re.compile(r"(?<![\w@./-])(?:[a-z0-9-]+\.)*zerosumsolutions\.com(?![\w-])(?!\.[a-z])", re.I)
    15	BRAND = re.compile(r"zero[\s-]?sum\s+solutions|zerosumsolutions|\bzero sum\b", re.I)
    16	
    17	
    18	def host_ok(u):
    19	    try:
    20	        h = (urlsplit(u).hostname or "").lower().rstrip(".")
    21	    except ValueError:
    22	        return False
    23	    return h == "zerosumsolutions.com" or h.endswith(".zerosumsolutions.com")
    24	
    25	
    26	def rjson(ctx, rel, default):
    27	    try:
    28	        return json.loads((ctx.root / R / rel).read_text())
    29	    except (OSError, ValueError):
    30	        return default
    31	
    32	
    33	def baseline(ctx, fname, types):
    34	    rows = (rjson(ctx, fname, {}) or {}).get("results", [])
    35	    cited = [any(host_ok(u) for u in (r.get("links") or [])) or any(host_ok(u) for u in URLS.findall(EMAIL.sub(" ", r_text(r)))) or bool(BARE.search(EMAIL.sub(" ", r_text(r)))) for r in rows]
    36	    cat = [i for i, r in enumerate(rows) if types.get(int(r["id"])) != "branded"]
    37	    vis = [i for i in cat if cited[i] or BRAND.search(r_text(rows[i]))]
    38	    return f"{len(vis)}/{len(cat)}", f"{sum(cited)}/{len(rows)}"
    39	
    40	
    41	def r_text(r):
    42	    return r.get("text") or r.get("answer") or ""
    43	
    44	
    45	def paras(body):
    46	    return [p.strip() for p in re.split(r"\n\s*\n", body) if p.strip()]
    47	
    48	
    49	def run(ctx):
    50	    parts = []
    51	    types = {p["id"]: p["type"] for p in (rjson(ctx, "prompts.json", []) or [])}
    52	    g = baseline(ctx, "raw-google-ai-mode-2026-11-19.json", types)
    53	    p = baseline(ctx, "raw-perplexity-free-ui-2026-11-19.json", types)
    54	    parts.append(("this check's own strict-hostname scoring of the raw captures gives Google AI Mode 5/16 visible and 9/20 cited, and Perplexity 0/16 and 2/20", g == ("5/16", "9/20") and p == ("0/16", "2/20"), f"google {g}; perplexity {p}"))
    55	    rep = ctx.json(f"{A}/replay-baseline.json", {}) or {}
    56	    drp = ctx.json(f"{A}/replay-baseline-drop-perplexity.json", {}) or {}
    57	    pe = (drp.get("summary_by_engine") or {}).get("perplexity", {})
    58	    parts.append(("the recorded replay agrees (all four metrics pass), and with Perplexity dropped it reads 'missing', never 0, and fails", rep.get("all_pass") is True and drp.get("all_pass") is False and pe.get("state") == "missing" and pe.get("visible") is None
    59	                  and all(c.get("observed") == "missing" for c in drp.get("checks", []) if c.get("engine") == "perplexity"), f"drop state {pe.get('state')}; visible {pe.get('visible')}"))
    60	    tmp = checklib.tempdir("g1-")
    61	    try:
    62	        parts.append(checklib.eng_part(ctx, "engine aeo track --replay-baseline reproduces all four numbers (fresh run into a scratch folder)", "aeo", "track", "--replay-baseline", "--out", str(tmp / "a"), expect=r"(?i)pass"))
    63	        d = ctx.engine("aeo", "track", "--replay-baseline", "--drop", "perplexity", "--out", str(tmp / "b"))
    64	        dj = ctx.json(ctx.rel(tmp / "b" / "replay-baseline.json"), {}) if False else {}
    65	        try:
    66	            dj = json.loads((tmp / "b" / "replay-baseline.json").read_text()) if (tmp / "b" / "replay-baseline.json").exists() else {}
    67	        except ValueError:
    68	            dj = {}
    69	        perp = (dj.get("summary_by_engine") or {}).get("perplexity", {})
    70	        parts.append(("a fresh replay with --drop perplexity leaves Perplexity missing (not 0) and the replay fails", (not d.ok) and perp.get("state", "missing") == "missing" and perp.get("visible") is None, f"exit {d.rc}; state {perp.get('state')}; visible {perp.get('visible')}"))
    71	    finally:
    72	        checklib.rmtree(tmp)
    73	    pages = sorted(ctx.path(f"{A}/pages").iterdir())
    74	    pbad, ids = [], []
    75	    for d in pages:
    76	        t = ctx.text(ctx.rel(d / "page.md"))
    77	        fm = re.match(r"---\n(.*?)\n---\n(.*)", t, re.S)
    78	        meta = dict(ln.split(": ", 1) for ln in (fm.group(1).splitlines() if fm else []) if ": " in ln)
    79	        body = fm.group(2) if fm else t
    80	        ids.append(meta.get("prompt_id"))
    81	        secs = re.split(r"(?m)^## ", body)[1:]
    82	        heads = [s.splitlines()[0] for s in secs]
    83	        wc = [len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-]*", (paras("\n".join(s.splitlines()[1:])) or [""])[0])) for s in secs]
    84	        if len(heads) < 3 or not all(h.strip().endswith("?") for h in heads) or not all(40 <= w <= 60 for w in wc):
    85	            pbad.append(f"{d.name}: {len(heads)} headings, answers {wc}")
    86	        try:
    87	            ld = json.loads((d / "schema.jsonld").read_text())
    88	        except (OSError, ValueError):
    89	            ld = {}
    90	        graph = ld.get("@graph", [])
    91	        org = next((x for x in graph if x.get("@type") == "Organization"), {})
    92	        faq = next((x for x in graph if x.get("@type") == "FAQPage"), {})
    93	        nq = len(faq.get("mainEntity", []))
    94	        if not (org.get("@id") and org.get("logo") and org.get("sameAs")) or nq < 3 or nq != len(heads):
    95	            pbad.append(f"{d.name}: JSON-LD org {bool(org.get('@id'))}/{bool(org.get('logo'))}/{bool(org.get('sameAs'))}, faq {nq}")
    96	        html = ctx.text(ctx.rel(d / "index.html"))
    97	        if html.count("application/ld+json") < 1 or "FAQPage" not in html or "Organization" not in html:
    98	            pbad.append(f"{d.name}: JSON-LD not in index.html")
    99	        if not ctx.exists(ctx.rel(d / "evidence.md")) or not ctx.exists(ctx.rel(d / "claims.md")):
   100	            pbad.append(f"{d.name}: evidence or claims file missing")
   101	    parts.append(("three pages, one for prompt 17; each has 3+ question headings, a 40-60 word direct answer under each (counted here), Organization JSON-LD with @id, logo and sameAs, FAQPage JSON-LD with a question per heading, the JSON-LD in index.html, an evidence file and a claims file", len(pages) == 3 and "17" in ids and not pbad, f"prompt ids {ids}; problems {pbad[:3]}"))
   102	    # evidence quotes, own check
   103	    miss = []
   104	    n = 0
   105	    for d in pages:
   106	        ev = ctx.text(ctx.rel(d / "evidence.md"))
   107	        for blk in re.split(r"(?m)^## E\d+", ev)[1:]:
   108	            snap = re.search(r"- snapshot: (\S+)", blk)
   109	            sha = re.search(r"- sha256: (\w+)", blk)
   110	            q = re.search(r'- quote: "(.*)"', blk)
   111	            n += 1
   112	            if not (snap and sha and q):
   113	                miss.append(f"{d.name} entry {n} incomplete")
   114	                continue
   115	            sp = f"{A}/{snap.group(1)}"
   116	            txt = re.sub(r"\s+", " ", ctx.text(sp))
   117	            if not ctx.sha(sp) or not ctx.sha(sp).startswith(sha.group(1)[:16]) or re.sub(r"\s+", " ", q.group(1)).strip() not in txt:
   118	                miss.append(f"{d.name} {snap.group(1)}")
   119	    parts.append(("every evidence entry's quote is found in its stored snapshot and the snapshot's SHA-256 matches (own check)", n >= 6 and not miss, f"{n} entries; problems {miss[:3]}"))
   120	    cc = ctx.json(f"{A}/claim-check.json", {}) or {}
   121	    rows, unsrc = 0, []
   122	    for slug, pg in (cc.get("pages") or {}).items():
   123	        for c in pg.get("claims", []):
   124	            rows += 1
   125	            if (c.get("sol") or {}).get("verdict") != "supported" or (c.get("jev_p_supported") or 0) < 0.5 or c.get("problems"):
   126	                unsrc.append(f"{slug}/{c.get('id')}")
   127	    parts.append(("every claim has a Sol verdict of exactly 'supported' and a Jev p(supported) of 0.5 or more; none unsourced", rows >= 60 and not unsrc and all(pg.get("sol_model") == "gpt-6.1-sol" for pg in (cc.get("pages") or {}).values()), f"{rows} claims; unsourced {unsrc[:3]}"))
   128	    parts.append(checklib.eng_part(ctx, "engine aeo lint passes all three pages", "aeo", "lint", expect=r"(?s)PASS.*PASS.*PASS"))
   129	    parts.append(checklib.eng_part(ctx, "engine aeo evidence-check passes", "aeo", "evidence-check"))
   130	    aj = ctx.json(f"{A}/aeojs-check.json", {}) or {}
   131	    parts.append(("npx aeo.js check on the local preview: recorded run exits 0, no failed checks, score 90 or more, four pages", aj.get("exit_code") == 0 and aj.get("pass") is True and not aj.get("failed_checks") and (aj.get("score") or 0) >= 90 and aj.get("pages_checked", 0) >= 4 and "aeo.js" in aj.get("command", ""), f"score {aj.get('score')}; pages {aj.get('pages_checked')}"))
   132	    parts.append(checklib.manifest_part(ctx, A, "aeo manifest.json: every listed input and output re-hashes", min_outputs=5))
   133	    parts.append(checklib.tests_part(ctx, "engine test --only aeo", "aeo", min_tests=20))
   134	    parts.append(checklib.panel_part(ctx, "aeo", "blind text panel (aeo): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and slop controls, three families"))
   135	    # human: ticks
   136	    tot, ticked = 0, 0
   137	    for d in pages:
   138	        for ln in ctx.text(ctx.rel(d / "claims.md")).splitlines():
   139	            if re.match(r"\| C\d+ \|", ln):
   140	                tot += 1
   141	                ticked += 1 if re.search(r"\[x\]\s+\w+\s+\d{4}-\d\d-\d\d", ln) else 0
   142	    pending = [] if tot and ticked == tot else [f"Meagan ticks each claim (`[x] <name> <date>`) after reading its quote: {tot - ticked} of {tot} claims in the three pages claims.md have no tick (aeo/HUMAN-needed.json H1)"]
   143	    return checklib.human(ctx, parts, record_ids=("G1-claims-aeo",), pending_extra=pending, who="Meagan")

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'nl -ba 03-pipelines/verify/cli.py' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "find 08-audit/checks -name '*.py' -maxdepth 1 -print | sort | wc -l; rg -n \"ctx\\.passed|ctx\\.waiting|waiting_on_person|checklib\\.human\" 08-audit/checks/*.py" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
      46
08-audit/checks/C1.py:117:    return checklib.human(ctx, parts, pending_extra=pending, who="Devin, Alex or Meagan")
08-audit/checks/B3.py:21:    return checklib.human(ctx, parts, pending_extra=pending, who="Devin, Alex or Meagan")
08-audit/checks/D8.py:73:    return checklib.human(ctx, parts, record_ids=("D8-timed-review",), who="a reviewer who did not build the pack, plus a second person with a stopwatch")
08-audit/checks/I3.py:49:    return checklib.human(ctx, parts, record_ids=tuple(need), who="Devin and Alex or Meagan; Meagan for AEO")
08-audit/checks/H2.py:89:    return checklib.human(ctx, parts, record_ids=("H2-monday-read",), pending_extra=pend, who="Devin")
08-audit/checks/G1.py:143:    return checklib.human(ctx, parts, record_ids=("G1-claims-aeo",), pending_extra=pending, who="Meagan")
08-audit/checks/E2.py:93:    return checklib.human(ctx, parts, record_ids=("E2-claims-tick",), pending_extra=pending, who="Meagan or Devin")
08-audit/checks/HG9.py:57:    return checklib.human(ctx, parts, record_ids=("HG9-findings-accepted",), who="Devin")
08-audit/checks/HG8.py:103:                or bool(again.get("waiting_on_person")) != bool(first.get("waiting_on_person")):
08-audit/checks/D6.py:55:    return checklib.human(ctx, parts, pending_extra=pending, who="Devin, Alex or Meagan")

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "find . -maxdepth 2 -name .git -type d -print; ls -la | sed -n '1,80p'; readlink -f ." in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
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
/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"def verify_slack_evidence|def slack_replies|def classify|def parse_decision|def load\" -g '*.py' . | head -80" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
./03-pipelines/aeo/pagebuild.py:38:def load_org() -> dict:
./03-pipelines/aeo/zsaeo.py:31:def load() -> SimpleNamespace:
./03-pipelines/script/lint.py:66:def load_rules() -> dict:
./03-pipelines/script/lint.py:70:def load_claims(root: Path | None = None) -> dict:
./03-pipelines/script/lint.py:78:def load_brand(root: Path | None = None) -> dict:
./03-pipelines/aeo/claimcheck.py:71:def load_jev(path) -> dict:
./03-pipelines/cut/edl.py:47:def classify_dropped(d: dict, prev_kept: dict | None, next_kept: dict | None) -> str:
./03-pipelines/product/fidelity.py:60:def load_receipts(root: Path | None = None) -> dict:
./03-pipelines/aeo/build.py:19:def load_pages(out: Path) -> list[tuple[Path, dict]]:
./03-pipelines/cut/run.py:510:    def load(name):
./03-pipelines/judge/runs.py:35:def load_anchors(type_: str) -> list[dict]:
./03-pipelines/judge/runs.py:45:def load_slop(type_: str) -> list[dict]:
./03-pipelines/judge/panel.py:47:def load_registry() -> dict[str, dict]:
./03-pipelines/judge/panel.py:163:def load_scale() -> dict:
./03-pipelines/judge/panel.py:169:def load_rubric(type_: str) -> dict:
./03-pipelines/ops/state.py:52:def load(root: Path, job: str) -> dict:
./03-pipelines/gate/identity.py:40:def load(root: Path | None = None) -> dict:
./03-pipelines/gate/identity.py:80:def classify_slack(people: dict, msg: dict) -> Author:
./03-pipelines/gate/identity.py:102:def classify_plane(people: dict, comment: dict) -> Author:
./03-pipelines/gate/identity.py:121:def classify(people: dict, carrier: str, msg: dict) -> Author:
./03-pipelines/gate/identity.py:137:def parse_decision(text: Any) -> tuple[str, str] | None:
./03-pipelines/intel/runner.py:38:def load_json(name: str) -> dict:
./03-pipelines/email/eml.py:154:def load_footers(root: Path) -> dict:
./03-pipelines/email/evidence.py:24:def load_index(folder: Path) -> dict:
./03-pipelines/verify/runner.py:67:def load_check(path: Path) -> Callable:
./03-pipelines/measure/windows.py:24:def classify(age_h: float) -> str | None:
./03-pipelines/judge/routing.py:37:def load(path: Path | None = None) -> dict:
./03-pipelines/script/hooks.py:42:def load_outlier_hooks(store) -> list[dict]:
./03-pipelines/gate/scan.py:30:def load_rules() -> dict:
./03-pipelines/measure/business.py:46:def load(root: Path, now: datetime | None = None) -> dict:
./03-pipelines/stills/broll.py:338:def load_intent(d: Path) -> dict | None:
./03-pipelines/email/sendflow.py:32:def load_blockers(root: Path) -> dict:
./03-pipelines/verify/vrubric.py:36:def load(root: Path) -> list[Row]:
./03-pipelines/plan/brief.py:25:def load_calendar(root: Path) -> dict:
./03-pipelines/product/revise.py:83:def load_v1(dest: Path) -> dict:
./03-pipelines/judge/core.py:828:def load_pack(pack: Path) -> dict:
./03-pipelines/stills/tokens.py:17:def load_brand(root: Path | None = None) -> dict:
./03-pipelines/ops/plist.py:97:def loaded(job: Job) -> tuple[bool, str]:
./03-pipelines/gate/carriers.py:60:def slack_replies(channel: str, thread_ts: str) -> list[dict]:
./03-pipelines/gate/carriers.py:74:def verify_slack_evidence(people: dict, evidence: dict, reader: Reader | None = None) -> tuple[bool, str]:
./03-pipelines/plan/build.py:75:def load_keys(root: Path | None = None) -> dict[str, dict]:
./03-pipelines/email/review.py:35:def load_claims(out_dir: Path) -> dict:
./03-pipelines/product/plan.py:81:def load_template():
./03-pipelines/product/plan.py:90:def load_brand(brand_path: Path | None = None) -> dict:
./03-pipelines/product/plan.py:145:def load_hg7():
./03-pipelines/measure/tests/test_measure.py:162:    def load(self, text: str, now=NOW):
./03-pipelines/email/commit.py:35:def load_directory(root: Path, env: dict | None = None) -> tuple[dict, str]:
./03-pipelines/email/rules.py:83:def load_context(root: Path) -> Context:
./03-pipelines/learn/lift.py:63:def classify(lifts: dict[str, dict]) -> str:
./03-pipelines/stills/build.py:31:def load_beat(out: Path) -> dict:
./03-pipelines/_lib/versions.py:32:def load_lock(root: Path | None = None) -> dict:
./03-pipelines/_lib/assets.py:103:def load_index(root: Path | None = None) -> dict:
./03-pipelines/_lib/budget.py:29:def load(root: Path | None = None) -> dict:

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "rg -n \"def atomic_write_json|def atomic_write_bytes|def canonical_json|def sha256_json|def sha256_file\" -g '*.py' . | head -80" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
./03-pipelines/_lib/hashing.py:16:def sha256_file(path: str | Path) -> str:
./03-pipelines/_lib/hashing.py:24:def canonical_json(obj: Any) -> bytes:
./03-pipelines/_lib/hashing.py:30:def sha256_json(obj: Any) -> str:
./03-pipelines/_lib/atomic.py:30:def atomic_write_bytes(path: str | Path, data: bytes) -> Path:
./03-pipelines/_lib/atomic.py:54:def atomic_write_json(path: str | Path, obj: Any, *, indent: int = 2) -> Path:

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "find 05-brand 08-audit -maxdepth 3 -type f | sort | sed -n '1,160p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
05-brand/brand.json
05-brand/claims.md
05-brand/fonts/CormorantGaramond-italic.woff2
05-brand/fonts/CormorantGaramond-normal.woff2
05-brand/fonts/Inter.woff2
05-brand/fonts/LICENSES.md
05-brand/fonts/RobotoMono.woff2
05-brand/lexicon.txt
05-brand/people.json
05-brand/references/PHONE-CAPTURE-NEEDED.md
05-brand/references/REFERENCES.md
05-brand/references/safe-zone-evidence.md
05-brand/references/safe-zone-overlay-360x640.png
05-brand/safe-zones.json
05-brand/voice.md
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
/bin/zsh -c 'nl -ba 03-pipelines/gate/carriers.py; nl -ba 03-pipelines/gate/identity.py' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""Carrier access: read Slack thread replies (read only) and re-verify a stored decision against Slack.
     2	
     3	The bot token comes from ZS Vault through `zsvault run`; this module never sees or prints it. Tests inject a
     4	`reader` function, so nothing here needs the network to be tested.
     5	"""
     6	from __future__ import annotations
     7	
     8	import json
     9	import os
    10	import subprocess
    11	import sys
    12	from pathlib import Path
    13	from typing import Callable
    14	
    15	from _lib import envsafe
    16	from _lib.hashing import sha256_bytes
    17	
    18	from . import identity
    19	
    20	HELPER = Path(__file__).with_name("slack_read.py")
    21	VAULT_ID = "slack_zs_agents_bot"
    22	Reader = Callable[[str, str], "list[dict]"]
    23	
    24	
    25	class CarrierError(RuntimeError):
    26	    pass
    27	
    28	
    29	_CHILD_KEEP = ("HOME", "USER", "LOGNAME", "LANG", "LC_ALL", "LC_CTYPE", "TMPDIR", "TERM", "SHELL", "TZ")
    30	
    31	
    32	def child_env() -> dict:
    33	    """Environment for every subprocess P02 starts. It is an allow-list, not a filter: only the variables
    34	    `zsvault` and the helpers need to run (HOME, locale, TMPDIR), a fixed PATH and the engine's quiet flags.
    35	    No posting token, billed API key, proxy or vendor key from the parent survives. The one credential a child
    36	    needs (the Slack bot token) is injected by `zsvault run` inside the child; it is never in this environment."""
    37	    parent = {k: v for k, v in os.environ.items() if k in _CHILD_KEEP}
    38	    parent["PATH"] = f"{Path.home()}/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin"
    39	    parent.update(envsafe.QUIET_ENV)
    40	    clean, _report = envsafe.clean_env(parent)       # belt and braces: the sanitiser sees the result too
    41	    return clean
    42	
    43	
    44	def _run_helper(*args: str) -> dict:
    45	    env = child_env()
    46	    cmd = ["zsvault", "run", "--env", f"SLACK_TOKEN={VAULT_ID}", "--", sys.executable, str(HELPER), *args]
    47	    try:
    48	        p = subprocess.run(cmd, capture_output=True, text=True, timeout=60, env=env, stdin=subprocess.DEVNULL)
    49	    except (OSError, subprocess.TimeoutExpired) as exc:
    50	        raise CarrierError(f"slack helper did not run: {exc}") from exc
    51	    try:
    52	        body = json.loads(p.stdout.strip().splitlines()[-1])
    53	    except (ValueError, IndexError):
    54	        raise CarrierError(f"slack helper gave no JSON (exit {p.returncode})") from None
    55	    if not body.get("ok"):
    56	        raise CarrierError(f"slack refused: {body.get('error')} {body.get('needed') or ''}".strip())
    57	    return body
    58	
    59	
    60	def slack_replies(channel: str, thread_ts: str) -> list[dict]:
    61	    """The root message and every reply of one thread, as Slack returns them."""
    62	    return _run_helper("replies", channel, thread_ts)["messages"]
    63	
    64	
    65	def slack_whoami() -> dict:
    66	    return _run_helper("whoami")
    67	
    68	
    69	def live_verifier(people: dict, evidence: dict) -> tuple[bool, str]:
    70	    """The verifier the gate uses on the live store. It looks up `slack_replies` at call time."""
    71	    return verify_slack_evidence(people, evidence, reader=slack_replies)
    72	
    73	
    74	def verify_slack_evidence(people: dict, evidence: dict, reader: Reader | None = None) -> tuple[bool, str]:
    75	    """Fetch the decision message again and confirm it is still an unedited human reply with the same text,
    76	    that it still reads `approve <digest short>`, and that no later human `reject` or `revoke` for the same
    77	    digest sits in the thread. Fails closed: any error, missing message or difference returns (False, reason).
    78	
    79	    `evidence["expect"]` (set by the gate) carries the digest short the approval must name."""
    80	    reader = reader or slack_replies
    81	    try:
    82	        ch, thread, ts = evidence["channel"], evidence["thread_ts"], evidence["ts"]
    83	    except KeyError as exc:
    84	        return False, f"evidence is missing {exc}"
    85	    try:
    86	        msgs = reader(ch, thread)
    87	    except Exception as exc:
    88	        return False, f"could not read the thread from Slack: {exc}"
    89	    msg = next((m for m in msgs if str(m.get("ts")) == str(ts)), None)
    90	    if msg is None:
    91	        return False, "the decision message is no longer in the thread (deleted?)"
    92	    author = identity.classify(people, "slack_thread", msg)
    93	    if not author.ok:
    94	        return False, author.reason
    95	    if msg.get("user") != evidence.get("user"):
    96	        return False, "the message author changed"
    97	    if sha256_bytes(str(msg.get("text", "")).encode("utf-8")) != evidence.get("text_sha256"):
    98	        return False, "the message text changed"
    99	    want = (evidence.get("expect") or {}).get("short")
   100	    if want is not None:
   101	        parsed = identity.parse_decision(msg.get("text"))
   102	        if parsed is None or parsed != ("approve", want):
   103	            return False, f"the message in the thread does not read 'approve {want}' (it is not an approval of this digest)"
   104	        try:
   105	            at = float(ts)
   106	            for m in msgs:
   107	                if float(m.get("ts", 0)) <= at:
   108	                    continue
   109	                later = identity.parse_decision(m.get("text"))
   110	                if later and later[0] in ("reject", "revoke") and later[1] == want and \
   111	                        identity.classify(people, "slack_thread", m).ok:
   112	                    return False, f"a later {later[0]} for {want} is in the thread (ts {m.get('ts')}): run `engine gate ingest`"
   113	        except (TypeError, ValueError):
   114	            return False, "a message in the thread has no usable timestamp"
   115	    return True, "decision message re-verified on Slack"
     1	"""Human identity for approvals (SPEC 4.2 rule 2).
     2	
     3	An approval is a carrier message (a Slack thread reply, or a Plane comment when that carrier is open)
     4	written by a person whose ID is in 05-brand/people.json. Everything else is refused: a bot-authored
     5	message, an app message, an edited message, an unknown ID, a journal file, a typed name, a screenshot.
     6	`people.json` is re-read on every decision, so removing a person or closing a carrier takes effect at once.
     7	"""
     8	from __future__ import annotations
     9	
    10	import json
    11	import re
    12	from dataclasses import dataclass
    13	from pathlib import Path
    14	from typing import Any
    15	
    16	from _lib import paths
    17	
    18	CARRIERS = ("slack_thread", "plane_comment")
    19	GATES = ("post", "send", "spend", "claim", "rights", "name_price", "code")
    20	VERBS = ("approve", "reject", "revoke")
    21	_DECISION = re.compile(r"^\s*(approve|reject|revoke)\s+([0-9a-f]{12})(?:\s|[.!]|:[a-z0-9_+\-]+:)*$", re.I)
    22	SLACK_OK_SUBTYPES = (None, "thread_broadcast")
    23	
    24	
    25	class PeopleError(ValueError):
    26	    pass
    27	
    28	
    29	@dataclass(frozen=True)
    30	class Author:
    31	    ok: bool
    32	    person: str | None
    33	    reason: str
    34	
    35	
    36	def people_path(root: Path | None = None) -> Path:
    37	    return (root or paths.engine_root()) / "05-brand" / "people.json"
    38	
    39	
    40	def load(root: Path | None = None) -> dict:
    41	    p = people_path(root)
    42	    try:
    43	        doc = json.loads(p.read_text(encoding="utf-8"))
    44	    except (OSError, json.JSONDecodeError) as exc:
    45	        raise PeopleError(f"cannot read {p}: {exc}") from exc
    46	    for key in ("carriers", "people", "gate_approvers", "bots"):
    47	        if key not in doc:
    48	            raise PeopleError(f"people.json is missing {key!r}")
    49	    seen: set[str] = set()
    50	    for person in doc["people"]:
    51	        pid = person.get("id")
    52	        if not pid or pid in seen:
    53	            raise PeopleError(f"people.json: duplicate or missing person id {pid!r}")
    54	        seen.add(pid)
    55	    bots = doc["bots"]
    56	    for person in doc["people"]:
    57	        if person.get("slack_user_id") in bots.get("slack_user_ids", []) or \
    58	           person.get("plane_user_id") in bots.get("plane_user_ids", []):
    59	            raise PeopleError(f"people.json: {person['id']} shares an ID with a bot")
    60	    return doc
    61	
    62	
    63	def carrier_status(people: dict, carrier: str) -> tuple[bool, str]:
    64	    if carrier not in CARRIERS:
    65	        return False, f"{carrier!r} is not an approval carrier (only thread replies and Plane comments by an allowlisted human count)"
    66	    c = people["carriers"].get(carrier) or {}
    67	    if not c.get("enabled"):
    68	        return False, f"carrier {carrier} is closed: {c.get('reason', 'not enabled in people.json')}"
    69	    return True, "open"
    70	
    71	
    72	def person_by_slack(people: dict, user_id: str) -> dict | None:
    73	    return next((p for p in people["people"] if p.get("slack_user_id") and p["slack_user_id"] == user_id), None)
    74	
    75	
    76	def person_by_plane(people: dict, user_id: str) -> dict | None:
    77	    return next((p for p in people["people"] if p.get("plane_user_id") and p["plane_user_id"] == user_id), None)
    78	
    79	
    80	def classify_slack(people: dict, msg: dict) -> Author:
    81	    """Who wrote this Slack message, and may it count as a person's decision?"""
    82	    if not isinstance(msg, dict):
    83	        return Author(False, None, "message is not an object")
    84	    bots = people["bots"]
    85	    if msg.get("bot_id") or msg.get("bot_profile") or msg.get("app_id"):
    86	        return Author(False, None, "bot-authored message (bot_id, bot_profile or app_id present)")
    87	    if msg.get("subtype") not in SLACK_OK_SUBTYPES:
    88	        return Author(False, None, f"message subtype {msg.get('subtype')!r} is not a plain human reply")
    89	    if msg.get("edited"):
    90	        return Author(False, None, "message was edited: an edited reply never counts")
    91	    uid = msg.get("user")
    92	    if not isinstance(uid, str) or not uid:
    93	        return Author(False, None, "message has no user ID")
    94	    if uid in bots.get("slack_user_ids", []):
    95	        return Author(False, None, f"{uid} is a bot user")
    96	    person = person_by_slack(people, uid)
    97	    if person is None:
    98	        return Author(False, None, f"user {uid} is not in 05-brand/people.json")
    99	    return Author(True, person["id"], "allowlisted human")
   100	
   101	
   102	def classify_plane(people: dict, comment: dict) -> Author:
   103	    if not isinstance(comment, dict):
   104	        return Author(False, None, "comment is not an object")
   105	    bots = people["bots"]
   106	    if comment.get("external_source") or comment.get("external_id"):
   107	        return Author(False, None, "comment came from an integration (external_source set)")
   108	    actor = comment.get("actor") or comment.get("created_by")
   109	    if not isinstance(actor, str) or not actor:
   110	        return Author(False, None, "comment has no actor")
   111	    if comment.get("created_by") and comment.get("actor") and comment["created_by"] != comment["actor"]:
   112	        return Author(False, None, "comment actor and created_by differ")
   113	    if actor in bots.get("plane_user_ids", []):
   114	        return Author(False, None, f"{actor} is a bot user")
   115	    person = person_by_plane(people, actor)
   116	    if person is None:
   117	        return Author(False, None, f"user {actor} is not in 05-brand/people.json")
   118	    return Author(True, person["id"], "allowlisted human")
   119	
   120	
   121	def classify(people: dict, carrier: str, msg: dict) -> Author:
   122	    ok, why = carrier_status(people, carrier)
   123	    if not ok:
   124	        return Author(False, None, why)
   125	    return classify_slack(people, msg) if carrier == "slack_thread" else classify_plane(people, msg)
   126	
   127	
   128	def approvers_for(people: dict, gate: str, surface: str | None = None) -> list[str]:
   129	    ga = people["gate_approvers"].get(gate)
   130	    if not isinstance(ga, dict):
   131	        return []
   132	    if surface and surface in (ga.get("surfaces") or {}):
   133	        return list(ga["surfaces"][surface])
   134	    return list(ga.get("default", []))
   135	
   136	
   137	def parse_decision(text: Any) -> tuple[str, str] | None:
   138	    """('approve'|'reject'|'revoke', 12 hex) when the whole reply is a decision, else None."""
   139	    if not isinstance(text, str):
   140	        return None
   141	    m = _DECISION.match(text)
   142	    return (m.group(1).lower(), m.group(2).lower()) if m else None
   143	
   144	
   145	def ttl_hours(people: dict) -> float:
   146	    pol = people.get("policy", {})
   147	    ttl = float(pol.get("approval_ttl_hours", 72))
   148	    return min(ttl, float(pol.get("approval_max_ttl_hours", 168)))
   149	
   150	
   151	def max_ttl_hours(people: dict) -> float:
   152	    return float(people.get("policy", {}).get("approval_max_ttl_hours", 168))

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'cat 05-brand/people.json' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
{
  "schema": 1,
  "version": "people-v1.0.0",
  "set_on": "2026-11-19",
  "note": "The allowlist of human approvers (SPEC 4.2). Only a person edits this file; a change to it is a CODE-gate change. An approval counts only when the carrier message was written by an ID listed here. A person whose carrier ID is null cannot approve on that carrier yet.",
  "policy": {
    "approval_ttl_hours": 72,
    "approval_max_ttl_hours": 168,
    "digest_short_len": 12,
    "reply_grammar": "approve <12 hex> | reject <12 hex> | revoke <12 hex> (the whole reply, case-insensitive, optional trailing emoji shortcode or punctuation)"
  },
  "carriers": {
    "slack_thread": {
      "enabled": true,
      "channel_ids": ["C0CGC45FS2E"],
      "channel_names": ["agent-inbox"],
      "evidence": "08-audit/gate-tests/carrier.json: the ZS Agents bot holds groups:history and can read thread replies; a bot reply carries bot_id and is refused; a human reply carries a user ID and no bot_id."
    },
    "plane_comment": {
      "enabled": false,
      "reason": "Closed. The only Plane key on this Mac (ZS Vault plane_mini_api) authenticates as Devin's own user, so an agent comment is written under a human ID and cannot be told from Devin typing. Open it only when a Plane user that is not Devin, Alex or Meagan (for example claude-agent) has its own key AND no human key is on this Mac. See carrier.json."
    }
  },
  "people": [
    {
      "id": "devin",
      "name": "Devin Wiggins",
      "slack_user_id": "U0BUD0MBFBN",
      "plane_user_id": "aa372721-35cc-4d16-b1d9-10544c1b8b50",
      "source": "slack: sole human member of #agent-inbox and the chief user ID in zs-bugs-bridge; plane: workspace member devszerosum"
    },
    {
      "id": "alex",
      "name": "Alex Roth",
      "slack_user_id": null,
      "plane_user_id": "3ca5d7dc-421e-4c7b-8ca8-6abcd37a2a25",
      "source": "plane: workspace member roth.alex95. SUPPLY: Alex's Slack user ID, and add Alex to the private channel #agent-inbox"
    },
    {
      "id": "meagan",
      "name": "Meagan Fulps",
      "slack_user_id": null,
      "plane_user_id": "65c985c1-df10-408e-b443-05aa1b74a3f2",
      "source": "plane: workspace member mfulps. SUPPLY: Meagan's Slack user ID, and add Meagan to the private channel #agent-inbox"
    }
  ],
  "gate_approvers": {
    "note": "Roles settle in ZAB-101 (POST) and ZAB-55 (SEND). Until they do, this is the SPEC 4.1 table.",
    "post": {"default": ["devin", "alex", "meagan"], "surfaces": {"aeo_page": ["meagan"]}},
    "send": {"default": ["devin"]},
    "spend": {"default": ["devin"]},
    "claim": {"default": ["devin", "alex", "meagan"]},
    "rights": {"default": ["devin", "alex", "meagan"]},
    "name_price": {"default": ["devin", "alex", "meagan"]},
    "code": {"default": []}
  },
  "bots": {
    "note": "Identities that are never approvers, whatever text they write.",
    "slack_bot_ids": ["B0CGG1BHL9J"],
    "slack_user_ids": ["U0CFWUFG90X"],
    "plane_user_ids": [
      "f7cf80e3-5624-4728-b7ff-f2cb4d10e3d3",
      "58a4e94f-9915-4500-8001-80b3aefadf46",
      "a36f056f-5051-4acb-bda3-3db0c550a6a6",
      "a383027d-5b49-49ff-bc0c-f4feb68ed1fb",
      "9a4f3ec0-f58f-4bed-b5cf-e970cb917fd3",
      "b58a626d-c63c-48a0-974c-ea52c79943f5",
      "4cb62670-dbc5-4f0e-ad20-8290dbcc488e"
    ]
  }
}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'nl -ba 03-pipelines/_lib/atomic.py; nl -ba 03-pipelines/_lib/hashing.py' in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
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
     1	"""SHA-256 helpers and canonical JSON (sorted keys, no spaces, UTF-8)."""
     2	from __future__ import annotations
     3	
     4	import hashlib
     5	import json
     6	from pathlib import Path
     7	from typing import Any
     8	
     9	CHUNK = 1024 * 1024
    10	
    11	
    12	def sha256_bytes(data: bytes) -> str:
    13	    return hashlib.sha256(data).hexdigest()
    14	
    15	
    16	def sha256_file(path: str | Path) -> str:
    17	    h = hashlib.sha256()
    18	    with open(path, "rb") as f:
    19	        while chunk := f.read(CHUNK):
    20	            h.update(chunk)
    21	    return h.hexdigest()
    22	
    23	
    24	def canonical_json(obj: Any) -> bytes:
    25	    """Canonical UTF-8 JSON: the form every digest in this engine is computed over."""
    26	    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
    27	                      allow_nan=False).encode("utf-8")
    28	
    29	
    30	def sha256_json(obj: Any) -> str:
    31	    return sha256_bytes(canonical_json(obj))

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
/bin/zsh -c "PYTHONPATH=03-pipelines python3 -c \"from verify import findings; print([(v,findings._status(v)) for v in ['FIXED','NOT FIXED','not fixed','Real but not tested','CONFIRMED yet unfixed','partly real','PARTIAL']])\"" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
[('FIXED', 'fixed'), ('NOT FIXED', 'fixed'), ('not fixed', 'fixed'), ('Real but not tested', 'fixed'), ('CONFIRMED yet unfixed', 'fixed'), ('partly real', 'fixed'), ('PARTIAL', 'partial')]

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "PYTHONPATH=03-pipelines python3 -c \"import tempfile,pathlib; from verify import findings; d=tempfile.mkdtemp(); p=pathlib.Path(d); (p/'08-audit/reviews').mkdir(parents=True); h='OpenAI Codex v0\\\\n--------\\\\nmodel: gpt-6.1-sol\\\\nsandbox: read-only\\\\n--------\\\\nuser\\\\nthe prompt\\\\n'; (p/'08-audit/reviews/P01-sol.md').write_text(h+'codex\\\\n- BLOCK [x.py:1]: real crash\\\\ntokens used\\\\n'); (p/'08-audit/reviews/P01-sol.exit').write_text('0\\\\n'); rows=findings.compile_findings(p); print([(r.get('id'),r.get('kind'),r.get('severity'),r.get('status'),r.get('complete')) for r in rows]); print(findings.summary(rows)['open_block'])\"" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 exited 1 in 0ms:
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
    prefix, suffix, dir, output_type = _sanitize_params(prefix, suffix, dir)
                                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 126, in _sanitize_params
    dir = gettempdir()
          ^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 315, in gettempdir
    return _os.fsdecode(_gettempdir())
                        ^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 308, in _gettempdir
    tempdir = _get_default_tempdir()
              ^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 223, in _get_default_tempdir
    raise FileNotFoundError(_errno.ENOENT,
FileNotFoundError: [Errno 2] No usable temporary directory found in ['/var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/', '/tmp', '/var/tmp', '/usr/tmp', '/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap']

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "PYTHONPATH=03-pipelines python3 -c \"import tempfile,pathlib; from verify import findings; d=tempfile.mkdtemp(); p=pathlib.Path(d); (p/'08-audit/reviews').mkdir(parents=True); h='OpenAI Codex v0\\\\n--------\\\\nmodel: gpt-6.1-sol\\\\nsandbox: read-only\\\\n--------\\\\nuser\\\\nprompt\\\\n'; (p/'08-audit/reviews/P02-sol.md').write_text(h+'codex\\\\ntokens used\\\\n'); (p/'08-audit/reviews/P02-sol.exit').write_text('0\\\\n'); r=findings.review_row(p,'P02'); print({k:r.get(k) for k in ('final_answer','complete')})\"" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 exited 1 in 0ms:
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
    prefix, suffix, dir, output_type = _sanitize_params(prefix, suffix, dir)
                                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 126, in _sanitize_params
    dir = gettempdir()
          ^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 315, in gettempdir
    return _os.fsdecode(_gettempdir())
                        ^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 308, in _gettempdir
    tempdir = _get_default_tempdir()
              ^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 223, in _get_default_tempdir
    raise FileNotFoundError(_errno.ENOENT,
FileNotFoundError: [Errno 2] No usable temporary directory found in ['/var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/', '/tmp', '/var/tmp', '/usr/tmp', '/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap']

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "PYTHONPATH=03-pipelines python3 -c \"import tempfile,pathlib,json; from verify import daylib; d=tempfile.mkdtemp(); p=pathlib.Path(d); (p/'data').mkdir(); (p/'data/approvals.jsonl').write_text(json.dumps({'decision':'approve','carrier':'slack_thread','id':'unrelated'})+'\\\\n'); C=type('C',(),{'jsonl':lambda s,r:[json.loads(x) for x in (p/r).read_text().splitlines()]}); print(daylib.human_tick_pending(C(),'D6 privacy tick'))\"" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 exited 1 in 0ms:
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
    prefix, suffix, dir, output_type = _sanitize_params(prefix, suffix, dir)
                                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 126, in _sanitize_params
    dir = gettempdir()
          ^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 315, in gettempdir
    return _os.fsdecode(_gettempdir())
                        ^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 308, in _gettempdir
    tempdir = _get_default_tempdir()
              ^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 223, in _get_default_tempdir
    raise FileNotFoundError(_errno.ENOENT,
FileNotFoundError: [Errno 2] No usable temporary directory found in ['/var/folders/pp/vm3gjs496838hrvztd_7v7l00000gn/T/', '/tmp', '/var/tmp', '/usr/tmp', '/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap']

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "PYTHONPATH=03-pipelines python3 -c \"from pathlib import Path; from unittest.mock import patch; from verify import vrubric; t=Path('01-plan/RUBRIC.md').read_text(); x=t.replace('| A1 | 2 |','| A9 | 2 |'); fake=type('P',(),{'read_text':lambda s,*a,**k:x,'__truediv__':lambda s,o:s})(); rows=vrubric.load(fake); print(any(r.id=='A1' for r in rows), any(r.id=='A9' for r in rows), sum(r.weight for r in rows if r.kind=='row'))\"" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 exited 1 in 0ms:
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap/03-pipelines/verify/vrubric.py", line 37, in load
    p = Path(root) / "01-plan" / "RUBRIC.md"
        ^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/pathlib.py", line 1162, in __init__
    super().__init__(*args)
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/pathlib.py", line 373, in __init__
    raise TypeError(
TypeError: argument should be a str or an os.PathLike object where __fspath__ returns a str, not 'P'

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "PYTHONPATH=03-pipelines python3 -c \"from gate import carriers; p={'carriers':{'slack_thread':{'enabled':True,'channel_ids':['CALLOWED']}},'people':[{'id':'devin','slack_user_id':'U1'}],'gate_approvers':{},'bots':{'slack_user_ids':[]}}; e={'channel':'COTHER','thread_ts':'1.0','ts':'1.1','user':'U1','text_sha256':carriers.sha256_bytes(b'approve abcdef123456'),'expect':{'short':'abcdef123456'}}; m=[{'ts':'1.1','user':'U1','text':'approve abcdef123456','subtype':None}]; print(carriers.verify_slack_evidence(p,e,lambda c,t:m))\"" in /private/tmp/claude-501/-Users-zero-suminc.-61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 exited -1 in 0ms:
Failed to create unified exec process: No such file or directory (os error 2)
2026-11-19T18:41:54.632839Z ERROR codex_core::tools::router: error=exec_command failed: CreateProcess { message: "Rejected(\"Failed to create unified exec process: No such file or directory (os error 2)\")" }
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "PYTHONPATH=03-pipelines python3 -c \"from verify import findings; t='# P\\n\\n| # | Finding | Verdict | Fix |\\n|---|---|---|---|\\n| B1 | crash | Real (BLOCK) | x |\\n'; print(findings.parse_fixes(t,'P'))\"" in /private/tmp/claude-501/-Users-zero-suminc.-61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 exited -1 in 0ms:
Failed to create unified exec process: No such file or directory (os error 2)
2026-11-19T18:41:55.576924Z ERROR codex_core::tools::router: error=exec_command failed: CreateProcess { message: "Rejected(\"Failed to create unified exec process: No such file or directory (os error 2)\")" }
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "PYTHONPATH=03-pipelines python3 -c \"from verify import daylib; C=type('C',(),{'jsonl':lambda s,r:[{'decision':'approve','carrier':'slack_thread','id':'unrelated'}]}); print(daylib.human_tick_pending(C(),'D6 privacy tick'))\"" in /private/tmp/claude-501/-Users-zero-suminc.-61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 exited -1 in 0ms:
Failed to create unified exec process: No such file or directory (os error 2)
2026-11-19T18:41:56.313488Z ERROR codex_core::tools::router: error=exec_command failed: CreateProcess { message: "Rejected(\"Failed to create unified exec process: No such file or directory (os error 2)\")" }
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "PYTHONPATH=03-pipelines python3 -c \"from pathlib import Path; from unittest.mock import patch; from verify import vrubric; t=Path('01-plan/RUBRIC.md').read_text(); x=t.replace('| A1 | 2 |','| A9 | 2 |'); p=patch.object(Path,'read_text',return_value=x); p.start(); rows=vrubric.load(Path('.')); print(any(r.id=='A1' for r in rows),any(r.id=='A9' for r in rows),sum(r.weight for r in rows if r.kind=='row'))\"" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
False True 100

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "PYTHONPATH=03-pipelines python3 -c \"from gate import carriers; p={'carriers':{'slack_thread':{'enabled':True,'channel_ids':['CALLOWED']}},'people':[{'id':'devin','slack_user_id':'U1'}],'gate_approvers':{},'bots':{'slack_user_ids':[]}}; text='approve abcdef123456'; e={'channel':'COTHER','thread_ts':'1.0','ts':'1.1','user':'U1','text_sha256':carriers.sha256_bytes(text.encode()),'expect':{'short':'abcdef123456'}}; m=[{'ts':'1.1','user':'U1','text':text,'subtype':None}]; print(carriers.verify_slack_evidence(p,e,lambda c,t:m))\"" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
(True, 'decision message re-verified on Slack')

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "PYTHONPATH=03-pipelines python3 -c \"from verify import findings; t='# P\\n\\n| # | Finding | Verdict | Fix |\\n|---|---|---|---|\\n| B1 | crash | Real (BLOCK) | x |\\n'; print(findings.parse_fixes(t,'P'))\"" in /private/tmp/claude-501/-Users-zero-suminc./61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 exited -1 in 0ms:
Failed to create unified exec process: No such file or directory (os error 2)
2026-11-19T18:42:05.553369Z ERROR codex_core::tools::router: error=exec_command failed: CreateProcess { message: "Rejected(\"Failed to create unified exec process: No such file or directory (os error 2)\")" }
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "PYTHONPATH=03-pipelines python3 -c \"from verify import findings; t='# P\\n\\n| # | Finding | Verdict | Fix |\\n|---|---|---|---|\\n| B1 | crash | Real (BLOCK) | x |\\n'; print(findings.parse_fixes(t,'P'))\"" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
[{'id': 'P-B1', 'package': 'P', 'severity': 'BLOCK', 'title': 'crash', 'status': 'fixed', 'verdict': 'Real (BLOCK)', 'fix': 'x'}]

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "find 08-audit -maxdepth 3 -type f | sort | sed -n '1,220p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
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
/bin/zsh -c "PYTHONPATH=03-pipelines python3 -c \"from pathlib import Path; from unittest.mock import patch; from verify import findings; h='OpenAI Codex v0\\n--------\\nmodel: gpt-6.1-sol\\nsandbox: read-only\\n--------\\nuser\\nprompt\\n'; text=h+'codex\\ntokens used\\n'; p1=patch.object(Path,'is_file',return_value=True); p2=patch.object(Path,'read_text',side_effect=lambda self,*a,**k: '0' if self.suffix=='.exit' else text); p3=patch.object(findings,'sha256_file',return_value='x'); p1.start();p2.start();p3.start(); r=findings.review_row(Path('/r'),'P02'); print({k:r.get(k) for k in ('final_answer','complete')})\"" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 exited 1 in 0ms:
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap/03-pipelines/verify/findings.py", line 127, in review_row
    txt = exitf.read_text(encoding="utf-8").strip()
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/unittest/mock.py", line 1139, in __call__
    return self._mock_call(*args, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/unittest/mock.py", line 1143, in _mock_call
    return self._execute_mock_call(*args, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/unittest/mock.py", line 1204, in _execute_mock_call
    result = effect(*args, **kwargs)
             ^^^^^^^^^^^^^^^^^^^^^^^
TypeError: <lambda>() missing 1 required positional argument: 'self'

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "PYTHONPATH=03-pipelines python3 -c \"from pathlib import Path; from unittest.mock import patch; from verify import findings; text='0\\nOpenAI Codex v0\\n--------\\nmodel: gpt-6.1-sol\\nsandbox: read-only\\n--------\\nuser\\nprompt\\ncodex\\ntokens used\\n'; p1=patch.object(Path,'is_file',return_value=True); p2=patch.object(Path,'read_text',return_value=text); p3=patch.object(findings,'sha256_file',return_value='x'); p1.start();p2.start();p3.start(); r=findings.review_row(Path('/r'),'P02'); print({k:r.get(k) for k in ('final_answer','complete')})\"" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
{'final_answer': True, 'complete': True}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "nl -ba 08-audit/checks/C1.py | sed -n '1,170p'" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
     1	"""C1 (CMD plus HUMAN): intel on real data. Recomputes the outlier rule from the raw scan rows with this check's own median (not the
     2	pipeline's score), counts and types the hooks, signals and keywords, checks every row's source URL and rights note, runs its own planted
     3	outlier and fakes, and waits for a person's approval of the watchlist."""
     4	import json
     5	import re
     6	import statistics
     7	from datetime import datetime, timezone
     8	from urllib.parse import urlparse
     9	
    10	from verify import checklib
    11	
    12	I = "07-outputs/acceptance-01/intel"
    13	CLASSES = {"question", "number", "contrarian", "reveal", "relatable", "confession", "past-vs-future", "list", "story", "stakes"}
    14	
    15	
    16	def ts(s):
    17	    d = datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    18	    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)
    19	
    20	
    21	def my_tier(post, peers, now):
    22	    """Own copy of the SPEC rule: median of the creator's OTHER uploads, 5+ peers, all 3+ days old, post 3+ days old, zero median unavailable."""
    23	    if (now - ts(post["published"])).total_seconds() / 86400 < 3 or post.get("views") is None:
    24	        return "unavailable", None
    25	    old = [p for p in peers if p["url"] != post["url"] and p.get("views") is not None and (now - ts(p["published"])).total_seconds() / 86400 >= 3]
    26	    same = [p for p in old if p.get("format") == post.get("format")]
    27	    pool = same if len(same) >= 5 else old
    28	    if len(pool) < 5:
    29	        return "unavailable", None
    30	    med = statistics.median(p["views"] for p in pool)
    31	    if med <= 0:
    32	        return "unavailable", None
    33	    r = post["views"] / med
    34	    return ("exceptional" if r >= 10 else "notable" if r >= 2 else "none"), r
    35	
    36	
    37	def run(ctx):
    38	    parts = []
    39	    obs = ctx.jsonl(f"{I}/observations.jsonl")
    40	    by = {}
    41	    for r in obs:
    42	        by.setdefault(r.get("kind"), []).append(r)
    43	    outl, hooks, sigs = by.get("outlier", []), by.get("hook", []), by.get("signal", [])
    44	    kws = by.get("keyword-question", []) + by.get("keyword-aeo", []) + by.get("keyword-rising", [])
    45	    store = [r for r in ctx.jsonl("data/hooks.jsonl")]
    46	    mined = {r["text"] for r in store if r.get("origin") != "ours"} | {r["text"] for r in hooks}
    47	    ours = {r["text"] for r in store if r.get("origin") == "ours"} - mined
    48	    n_out, n_hook, n_sig, n_kw = len({r["id"] for r in outl}), len(mined), len({r["source_url"] for r in sigs}), len({r["term"] for r in kws})
    49	    parts.append(("at least 30 outliers, 100 typed hooks mined from other creators (our own script hooks do not count), 20 signals and 20 keywords", n_out >= 30 and n_hook >= 100 and n_sig >= 20 and n_kw >= 20,
    50	                  f"{n_out} outliers, {n_hook} mined hooks (+{len(ours)} of our own, not counted; stats counts both = {n_hook + len(ours)}), {n_sig} signals, {n_kw} keywords"))
    51	    types = {r.get("hook_type") for r in hooks} | {r.get("hook_type") for r in store}
    52	    parts.append(("every hook (file and store) is typed into one of the known hook classes, none untyped", None not in types and "" not in types and types <= CLASSES and bool(types), f"types {sorted(t for t in types if t)}"))
    53	    rows = [r for r in obs if r.get("kind") in ("outlier", "hook", "signal", "keyword-question", "keyword-aeo", "keyword-rising", "trend")]
    54	    nosrc = [r.get("id") for r in rows if not re.match(r"https?://[^/\s]+", str(r.get("source_url", ""))) or not str(r.get("rights_note", "")).strip()]
    55	    parts.append(("every observation carries an https source URL and a rights_note", bool(rows) and not nosrc, f"{len(rows)} rows; missing {nosrc[:3]}"))
    56	    hosts = {urlparse(r["source_url"]).netloc.split(":")[0] for r in rows if r.get("source_url")}
    57	    kinds = {r["kind"].split("-")[0] for r in rows}
    58	    fam = {("youtube" if "youtube" in h or "youtu.be" in h else "search-suggest" if "suggestqueries" in h else "hacker-news" if "algolia" in h or "ycombinator" in h else "own-prompts" if "zerosumsolutions" in h else "web-feed") for h in hosts}
    59	    parts.append(("three or more source types (video platform, search suggest, web feeds or HN)", len(fam) >= 3, f"{sorted(fam)}; kinds {sorted(kinds)}"))
    60	    banned = [h for h in hosts if re.search(r"tiktok\.com|instagram\.com", h)]
    61	    scan = ctx.jsonl(f"{I}/scan.jsonl")
    62	    ban_scan = [r.get("url") for r in scan if re.search(r"tiktok\.com|instagram\.com", str(r.get("url", "")))]
    63	    parts.append(("no TikTok scrape and no private IG scrape: no observation or scan row points at those hosts", not banned and not ban_scan, f"hosts {banned}; scan {ban_scan[:2]}"))
    64	    creators = {r.get("creator") for r in scan}
    65	    wl = ctx.json(f"{I}/inputs/watchlist.json", {}) or {}
    66	    parts.append(("the scan covers at least 20 distinct watchlist creators, each with a channel ID on the list", len(creators) >= 20 and len(wl.get("creators", [])) >= 20 and all(c.get("channel_id") for c in wl.get("creators", [])),
    67	                  f"{len(creators)} creators scanned; {len(wl.get('creators', []))} on the list"))
    68	    # own recompute of the outlier rule over the raw scan
    69	    now = ts(max(r["published"] for r in scan)) if scan else datetime.now(timezone.utc)
    70	    now = max(now, ts(ctx.json(f"{I}/manifest.json", {}).get("created_at", "2026-11-19T00:00:00Z")))
    71	    peers = {}
    72	    for r in scan:
    73	        peers.setdefault(r["creator"], []).append(r)
    74	    by_url = {r["url"]: r for r in scan}
    75	    disagree, missing = [], []
    76	    for r in outl:
    77	        s = by_url.get(r["source_url"])
    78	        if not s:
    79	            missing.append(r["source_url"])
    80	            continue
    81	        t, ratio = my_tier(s, peers[s["creator"]], now)
    82	        # a pool choice can differ between this check and the pipeline when peers sit near the 5 mark; the tier must still be an outlier tier
    83	        if t not in ("notable", "exceptional") or t != r.get("tier") and not (ratio and ratio >= 2 and r.get("tier") in ("notable", "exceptional")):
    84	            disagree.append(f"{s['video_id']}:{t}/{r.get('tier')}")
    85	    parts.append(("each recorded outlier is a real scan row and re-scores as an outlier with this check's own median (5+ peers, 3 days old, 2x notable, 10x exceptional)", not missing and not disagree and bool(outl),
    86	                  f"{len(outl)} outliers; not in scan {missing[:2]}; disagree {disagree[:3]}"))
    87	    flagged = {r["url"] for r in scan if r.get("tier") in ("notable", "exceptional")}
    88	    unlisted = flagged - {r["source_url"] for r in outl}
    89	    parts.append(("every scan row the pipeline tiered notable or exceptional is in observations.jsonl", not unlisted, f"{len(flagged)} flagged; unlisted {len(unlisted)}"))
    90	    young = [r["video_id"] for r in scan if r.get("tier") in ("notable", "exceptional") and r.get("age_days", 0) < 3]
    91	    parts.append(("no outlier is younger than 3 days; a zero or thin median reads unavailable, never a number",
    92	                  not young and all(r.get("ratio") is None for r in scan if r.get("tier") == "unavailable"), f"young outliers {young[:3]}"))
    93	    # own planted outlier and fakes
    94	    now2 = ts("2026-11-19T00:00:00Z")
    95	
    96	    def post(url, days, views, fmt="long"):
    97	        return {"url": url, "published": (now2 - __import__("datetime").timedelta(days=days)).isoformat(), "views": views, "format": fmt}
    98	    base = [post(f"p{i}", 10 + i, 1000 + 10 * i) for i in range(12)]
    99	    tests = {
   100	        "planted outlier (8x of 12 settled peers)": (my_tier(post("x", 9, 8300), base, now2)[0] in ("notable", "exceptional"), True),
   101	        "fake: 2 days old": (my_tier(post("x", 2, 500000), base, now2)[0], "unavailable"),
   102	        "fake: 3 peers": (my_tier(post("x", 9, 8000), base[:3], now2)[0], "unavailable"),
   103	        "fake: zero median": (my_tier(post("x", 9, 8000), [post(f"z{i}", 10 + i, 0) for i in range(8)], now2)[0], "unavailable"),
   104	        "fake: steady 1.5x": (my_tier(post("x", 9, 1600), base, now2)[0], "none"),
   105	    }
   106	    badt = [k for k, (g, w) in tests.items() if g != w]
   107	    parts.append(("own planted test: an 8x outlier is found and four fakes (too young, thin history, zero median, steady) are not", not badt, f"wrong {badt}"))
   108	    parts.append(checklib.eng_part(ctx, "engine intel verify-planted exits 0: planted outlier found, fakes rejected", "intel", "verify-planted", expect=r"planted outlier found: True; fakes rejected: 5/5"))
   109	    st = ctx.engine("intel", "stats")
   110	    parts.append(("engine intel stats reports missing_source_or_rights 0 on every table", st.ok and "missing_source_or_rights\": 0" in st.out and not re.search(r"missing_source_or_rights\": [1-9]", st.out), st.out.strip().splitlines()[0][:120] if st.out.strip() else "no output"))
   111	    parts.append(checklib.manifest_part(ctx, I, "intel manifest.json: every listed input and output re-hashes", min_outputs=3))
   112	    parts.append(checklib.tests_part(ctx, "engine test --only intel (rules, runner, planted, approval, judge)", "intel", min_tests=30))
   113	    # human: the watchlist
   114	    wl_ok = (wl.get("status") == "approved" or all(c.get("status") == "active" and c.get("approved_by") for c in wl.get("creators", []))) and bool(wl.get("creators"))
   115	    ap = [a for a in ctx.jsonl("data/approvals.jsonl") if a.get("decision") == "approve" and a.get("carrier") == "slack_thread"]
   116	    pending = [] if wl_ok and ap else ["a person approves the 20-creator watchlist: reply `approve <digest>` in the Slack #agent-inbox thread of the watchlist card (intel/c1-waiting.json names the digest); no creator is active or approved yet"]
   117	    return checklib.human(ctx, parts, pending_extra=pending, who="Devin, Alex or Meagan")

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'rg -n "''^'"\\| C1 |"'^'"\\| HG9 |"'^'"\\| I3 |"'^## Where|''^## A'"\\.\" 01-plan/RUBRIC.md" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
32:| HG9 | Independent review done | Every engine and gate change merged for this build has a Sol review record. No open BLOCK finding in `08-audit/findings.jsonl`. | `A/checks/HG9.json` | CMD plus HUMAN |
36:## A. Foundation and data (10)
59:| C1 | 3 | Intel ran on real data from at least 20 watchlist creators (proposed list approved by a person) and 3 or more source types. Outlier rule holds (median of other uploads, 5 or more peers, 3 days old or more, 2x and 10x flags, "unavailable" on zero median). At least 30 outliers, 100 hooks typed into the 8 classes, 20 signals, 20 keywords, each with a source URL and a `rights_note`. A planted outlier is found; a planted fake is not. No TikTok scrape, no private IG scrape. | `O/intel/observations.jsonl`, `A/checks/C1.json` | CMD |
115:| I3 | 1 | Human "would post as is" score of 4 or 5 per example type, signed by the named person (videos: Devin and one of Alex or Meagan; AEO: Meagan; email: the ZAB-55 approver, Devin until it settles). Both complete films played with sound at phone size. The record is a human message in `A/decisions.jsonl`; the gate tests prove a model cannot write it. | `A/decisions.jsonl` | HUMAN |
149:## Where a human is the only way to score

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "PYTHONPATH=03-pipelines python3 -c \"from verify import vrubric; from pathlib import Path; rs=vrubric.load(Path('.')); print([(r.id,r.judge) for r in rs if ('person' in r.text.lower() or 'human' in r.text.lower() or 'tick' in r.text.lower()) and 'HUMAN' not in r.judge.upper()])\"" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
[('C1', 'CMD'), ('C2', 'CMD plus PANEL'), ('C3', 'CMD'), ('E4', 'CMD plus Jev'), ('HG5', 'CMD')]

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "PYTHONPATH=03-pipelines python3 -c \"from verify.index import _Links; p=_Links(); p.feed('<style>body{background:url(https://example.com/x.png)}</style><iframe src=\\\"https://example.com/x\\\"></iframe>'); print(p.external,p.links,p.scripts)\"" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
['https://example.com/x'] [] 0

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "PYTHONPATH=03-pipelines python3 -c \"from pathlib import Path; from unittest.mock import patch; from verify import runner,ctx,codegate; sh=ctx.Shared(Path('.').resolve(),'t'); r=runner.vrubric.Row('A1',2,'row','A','CMD plus HUMAN','p','t'); p1=patch.object(runner,'load_check',return_value=lambda c:{'passed':True,'waiting_on_person':True}); p2=patch.object(runner.codegate,'check_record',return_value=codegate.Verdict(True,'ok')); p3=patch.object(runner,'atomic_write_json',return_value=None); p1.start();p2.start();p3.start(); x=runner.run_check(sh,r,core_ok=True,core_reason='ok',started='0'); print(x['status'],x['points'],x['passed']); sh.close()\"" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
pass 2 True

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "PYTHONPATH=03-pipelines python3 -c \"from pathlib import Path; from unittest.mock import patch; from verify import findings; txt='{\\\"id\\\":\\\"X\\\",\\\"severity\\\":\\\"BLOCK\\\",\\\"status\\\":\\\"open\\\"\\n{\\\"id\\\":\\\"Y\\\",\\\"severity\\\":\\\"WARN\\\",\\\"status\\\":\\\"fixed\\\"}\\n'; p1=patch.object(Path,'is_file',return_value=True); p2=patch.object(Path,'read_text',return_value=txt); p1.start();p2.start(); rows=findings.read(Path('/r')); print(rows, findings.summary(rows)['open_block'])\"" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
[{'id': 'Y', 'severity': 'WARN', 'status': 'fixed'}] []

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "PYTHONPATH=03-pipelines python3 -c \"from pathlib import Path; from unittest.mock import patch; from verify import findings; h='OpenAI Codex v0\\n--------\\nmodel: gpt-6.1-sol\\nsandbox: read-only\\n--------\\nuser\\nprompt\\n'; sol=h+'codex\\n- BLOCK [x.py:1]: crash\\ntokens used\\n'; isf=lambda self: self.name.endswith('-sol.md') or self.name.endswith('-sol.exit'); rd=lambda self,*a,**k: '0' if self.name.endswith('.exit') else sol; sh=lambda p:'x'; p1=patch.object(Path,'is_file',new=isf); p2=patch.object(Path,'read_text',new=rd); p3=patch.object(findings,'sha256_file',new=sh); p1.start();p2.start();p3.start(); rows=findings.compile_findings(Path('/r')); print(len(rows),sum(r.get('kind')=='review' for r in rows),sum(r.get('severity')=='BLOCK' for r in rows),findings.summary(rows)['open_block'])\"" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
12 12 0 []

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "PYTHONPATH=03-pipelines python3 -c \"from verify import daylib; q={'sha256':'abc','checks':[{'rubric':'D3','id':'captions.offset','pass':True,'detail':'0 ms'}]}; C=type('C',(),{'json':lambda s,a,b,default=None:q,'sha':lambda s,p:'abc'}); print(daylib.qc_part(C(),'v1','D3'))\"" in /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/snap
 succeeded in 0ms:
('v1 qc.json D3 entries pass and describe the final bytes on disk', True, '1 entries; qc sha matches final True; ')

codex
- BLOCK [decisions.py:310]: `post_card()` runs `zs-slack inbox` and posts to `#agent-inbox`, so `engine verify decisions --post-card` sends outside the verifier; remove this path or make verification refuse to post.
- BLOCK [daylib.py:24]: `qc_part()` accepts producer-written entries when `pass` is true and the final SHA matches, so editing `qc.json` to mark `captions.offset` passed while the actual offsets are bad lets D3 pass; re-measure every rubric condition from the bytes.
- BLOCK [daylib.py:65]: `human_tick_pending()` clears D6's privacy requirement for any Slack approval, so `{"decision":"approve","carrier":"slack_thread","id":"unrelated"}` lets D6 pass without the exact-file privacy tick; require the bound final digest and privacy decision.
- BLOCK [runner.py:105]: a result containing `{"passed":true,"waiting_on_person":true}` is marked `pass` and earns points, so a HUMAN row can pass without its person; make `waiting_on_person` override `passed` and enforce HUMAN records in the runner.
- BLOCK [findings.py:165]: `compile_findings()` never parses ordinary package Sol transcripts, so a `P02-sol.md` final answer containing `- BLOCK` with no `P02-fixes.md` compiles to no BLOCK finding; parse every final-answer finding as authoritative.
- BLOCK [findings.py:124]: review rows bind only the transcript hash, not reviewed source bytes, so editing `03-pipelines/gate/identity.py` after its package review still leaves that review `complete`; bind reviews to current file hashes or a reviewed commit.
- BLOCK [findings.py:55]: any verdict containing `fixed`, `real`, or `confirmed` becomes `fixed`, so `BLOCK, not fixed` is recorded as fixed and disappears from `open_block`; parse only explicit verified closure states.
- BLOCK [findings.py:186]: malformed JSONL lines are silently skipped, so a truncated `{"id":"X","severity":"BLOCK","status":"open"` disappears from both the disk and compiled summaries; fail closed on every nonempty invalid line.
- BLOCK [decisions.py:189]: a record stores only `approve <digest>`, so an I3 reply with no required 4-or-5 score, or a D8 reply with no timing or second reviewer, still verifies as recorded; require and validate each record type's structured result.
- BLOCK [decisions.py:57]: G1's digest binds only `HUMAN-needed.json`, not the AEO pages or claims the person reviewed, so changing those artifacts does not void the decision; bind every judged artifact, as also required for E2, I3 AEO, and I3 email.
- BLOCK [decisions.py:179]: `record()` accepts a caller-supplied channel and thread without requiring a logged card or the configured allowlisted channel, so an approval from an unrelated readable Slack thread is accepted; require the exact card and allowed channel.
- BLOCK [findings.py:135]: the literal text `tokens used` alone sets `final_answer=True`, so a transcript ending `codex\ntokens used` is considered a complete Sol review; require an actual final answer and reject empty or truncated answers.
- WARN [vrubric.py:60]: validation checks only the total and HG IDs, so replacing `| A1 | 2 |` with `| A9 | 2 |` still loads 100 points and silently drops A1; require the exact expected scored-row IDs or a reviewed immutable rubric digest.
- WARN [01-plan/RUBRIC.md:59]: C1 requires a person to approve the watchlist but its judge is only `CMD`, so `Row.methods` cannot enforce the HUMAN half; change the judge to `CMD plus HUMAN` and include it in the human-record contract.
- WARN [index.py:211]: the offline scanner inspects only `href` and `src`, so adding `<style>body{background:url(https://example.com/x)}</style>` leaves `external` empty and the index check can pass with a network load; inspect CSS and all external-loading attributes.
hook: Stop
hook: Stop Completed
tokens used
167,049
- BLOCK [decisions.py:310]: `post_card()` runs `zs-slack inbox` and posts to `#agent-inbox`, so `engine verify decisions --post-card` sends outside the verifier; remove this path or make verification refuse to post.
- BLOCK [daylib.py:24]: `qc_part()` accepts producer-written entries when `pass` is true and the final SHA matches, so editing `qc.json` to mark `captions.offset` passed while the actual offsets are bad lets D3 pass; re-measure every rubric condition from the bytes.
- BLOCK [daylib.py:65]: `human_tick_pending()` clears D6's privacy requirement for any Slack approval, so `{"decision":"approve","carrier":"slack_thread","id":"unrelated"}` lets D6 pass without the exact-file privacy tick; require the bound final digest and privacy decision.
- BLOCK [runner.py:105]: a result containing `{"passed":true,"waiting_on_person":true}` is marked `pass` and earns points, so a HUMAN row can pass without its person; make `waiting_on_person` override `passed` and enforce HUMAN records in the runner.
- BLOCK [findings.py:165]: `compile_findings()` never parses ordinary package Sol transcripts, so a `P02-sol.md` final answer containing `- BLOCK` with no `P02-fixes.md` compiles to no BLOCK finding; parse every final-answer finding as authoritative.
- BLOCK [findings.py:124]: review rows bind only the transcript hash, not reviewed source bytes, so editing `03-pipelines/gate/identity.py` after its package review still leaves that review `complete`; bind reviews to current file hashes or a reviewed commit.
- BLOCK [findings.py:55]: any verdict containing `fixed`, `real`, or `confirmed` becomes `fixed`, so `BLOCK, not fixed` is recorded as fixed and disappears from `open_block`; parse only explicit verified closure states.
- BLOCK [findings.py:186]: malformed JSONL lines are silently skipped, so a truncated `{"id":"X","severity":"BLOCK","status":"open"` disappears from both the disk and compiled summaries; fail closed on every nonempty invalid line.
- BLOCK [decisions.py:189]: a record stores only `approve <digest>`, so an I3 reply with no required 4-or-5 score, or a D8 reply with no timing or second reviewer, still verifies as recorded; require and validate each record type's structured result.
- BLOCK [decisions.py:57]: G1's digest binds only `HUMAN-needed.json`, not the AEO pages or claims the person reviewed, so changing those artifacts does not void the decision; bind every judged artifact, as also required for E2, I3 AEO, and I3 email.
- BLOCK [decisions.py:179]: `record()` accepts a caller-supplied channel and thread without requiring a logged card or the configured allowlisted channel, so an approval from an unrelated readable Slack thread is accepted; require the exact card and allowed channel.
- BLOCK [findings.py:135]: the literal text `tokens used` alone sets `final_answer=True`, so a transcript ending `codex\ntokens used` is considered a complete Sol review; require an actual final answer and reject empty or truncated answers.
- WARN [vrubric.py:60]: validation checks only the total and HG IDs, so replacing `| A1 | 2 |` with `| A9 | 2 |` still loads 100 points and silently drops A1; require the exact expected scored-row IDs or a reviewed immutable rubric digest.
- WARN [01-plan/RUBRIC.md:59]: C1 requires a person to approve the watchlist but its judge is only `CMD`, so `Row.methods` cannot enforce the HUMAN half; change the judge to `CMD plus HUMAN` and include it in the human-record contract.
- WARN [index.py:211]: the offline scanner inspects only `href` and `src`, so adding `<style>body{background:url(https://example.com/x)}</style>` leaves `external` empty and the index check can pass with a network load; inspect CSS and all external-loading attributes.

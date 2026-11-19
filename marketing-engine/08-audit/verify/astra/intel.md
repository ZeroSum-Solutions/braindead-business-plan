Reading additional input from stdin...
OpenAI Codex v0.170.0
--------
workdir: /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
model: gpt-6.2-astra
provider: openai
approval: never
sandbox: read-only
reasoning effort: xhigh
reasoning summaries: none
session id: 01a1f561-62dc-7a41-af77-58ae815fc805
--------
user
You are the independent scorer for the ZS Marketing Engine acceptance run. Work in the repository at the current directory.
Score ONLY the rubric rows listed below, from the evidence files. Rubric: 01-plan/RUBRIC.md (read it). Spec: 01-plan/SPEC.md.
Paths: O = 07-outputs/acceptance-01 (the example outputs). A = 08-audit/acceptance-01. Other evidence: data/, data/_rehearsal/,
02-stack/, 03-pipelines/, 04-agents/, 05-brand/, 06-templates/, 08-audit/gate-tests/, 08-audit/judge-runs/, 08-audit/reviews/,
A/blind/, A/openmausbot/, A/decisions.jsonl (signed human records).

Rules.
- Every row is all or nothing: "pass" earns all its points, anything else earns 0. No partial credit.
- Judge from bytes you read yourself: open the files, run read-only commands (ffprobe, grep, jq, python3 -c, shasum, wc, rg, sqlite3 -readonly). Do not trust a summary file over the files it summarises. Do not write anything.
- You must NOT read or run anything that holds the code verifier's own answer: the score file, the scorecard, the per-row check records of the acceptance audit folder, and the folder 08-audit/verify (earlier verifier runs) do not exist for you. Do not search for them. If you meet one, stop using it and say so in the row's reason.
- "waiting" = everything a machine can check holds and the row needs a named person's signed record that is not there (HUMAN rows). It earns 0.
- Where the rubric needs a blind panel verdict, read the verdict files under A/blind/ and the calibration record; a panel that has not run or a score under the bar is "fail".
- Rows that depend on a live fact you cannot check offline are judged on the rehearsal evidence the rubric names. Say what you checked.
- For each row cite at least two evidence paths (relative to the repo root) and give a reason of one or two plain sentences that names the specific number, file or missing item that decided it. A reason like "looks fine" is not accepted.

Rows to score (id, points, the rubric text):
- C1 (3 pts): Intel ran on real data from at least 20 watchlist creators (proposed list approved by a person) and 3 or more source types. Outlier rule holds (median of other uploads, 5 or more peers, 3 days old or more, 2x and 10x flags, "unavailable" on zero median). At least 30 outliers, 100 hooks typed into the 8 classes, 20 signals, 20 keywords, each with a source URL and a `rights_note`. A planted outlier is found; a planted fake is not. No TikTok scrape, no private IG scrape.
  proof: `O/intel/observations.jsonl`, `A/checks/C1.json`; judge: CMD
- C2 (4 pts): Eight scripts (Day 1 on 2026-11-23 to Day 8 on 2026-11-30), at least four pillars, each tied to a real event with a source link or human note. All pass `engine script lint` (hook 7 words or fewer, spoken hook 2 s or less, word count in range, real-question or stakes ending, no begging line, rules 2 to 7, `## Shots` block). Each has `critique.json` from Sol and Carbon with one accepted change or a stated reason. Blind panel (text): mean 4.4 or more, every dimension 4.0 or more, beats three slop scripts.
  proof: `O/week/day-01.md` to `day-08.md`, `O/week/scripts.json`, `A/blind/scripts/`; judge: CMD plus PANEL
- C3 (2 pts): Calendar has exactly 66 rows from 2026-11-23 to 2027-01-27 with pillar, milestone link (ZAB ticket), owner and status, in JSON and HTML. Day 1, soft launch (2027-01-14) and public launch (2027-01-27) rows are correct. Hours per person stay within 40, 15, 15 per week.
  proof: `O/calendar.json`, `O/calendar.html`, `A/checks/C3.json`; judge: CMD
- C4 (3 pts): `O/intel/digest.md` and `digest.html` hold 5 outliers with hook and why, 5 signals, 5 rising keywords, 3 AEO changes, 10 ranked ideas. Every item has a URL; `engine links check` finds zero dead links. Posted as a card to `#agent-inbox` (receipt recorded). Panel (text) passes the section 6.3 rule.
  proof: `O/intel/digest.md`, `A/blind/digest/`; judge: CMD plus PANEL

Finish with ONE final message that contains only a JSON object, no prose before or after, shaped exactly:
{"rows":[{"id":"A1","status":"pass|fail|waiting","evidence":["path","path"],"reason":"..."}, ...]}
Include every row listed, once.

codex
I’ll read the rubric, spec, and underlying evidence for C1 through C4. I’ll keep all checks read-only and exclude the verifier’s records.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc pwd in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'ls -a ..' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
.
..
.claude
.git
.gitignore
AGENTS.md
BRIEF.md
CLAUDE.md
README.md
canvas
docs
market
marketing-engine
meeting
plane
plans
research
sell
tools

 succeeded in 0ms:
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine

exec
/bin/zsh -lc 'cat 01-plan/RUBRIC.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'ls -a' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'cat 01-plan/SPEC.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
.
..
.gitignore
.pytest_cache
00-research
01-plan
02-stack
03-pipelines
04-agents
05-brand
06-templates
07-outputs
08-audit
README.md
assets
bin
data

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

 succeeded in 0ms:
# ZS Marketing Engine: merged final spec (ZAB-68)

- Date: 2026-11-19 (Thursday). Day 1 is Monday 2026-11-23. Soft launch 2027-01-14. Public launch 2027-01-27 (Day 66).
- Merges `01-plan/spec-fable.md` (Claude Fable 5.2) and `01-plan/spec-astra.md` (GPT-6.2 Astra). Arbiter: Claude Sonnet 5.5, checked against `00-research/`.
- Companion files: `RUBRIC.md` (the one 100-point rubric), `WORKLIST.json` (13 build packages).
- Root: `ME=/Users/zero-suminc./projects/zs-agent-business/marketing-engine`. Paths below are relative to `$ME` unless they start with `/`.
- Anchor ticket ZAB-68. Related: ZAB-17, 40-43, 51, 54, 55, 66, 69, 80-86, 97, 99, 101, 107, 109.

---

## 0. What this is, in one page

A three-person team (Devin 40 h/week, Alex 15, Meagan 15) runs a daily build-in-public video channel, an AEO programme and two email channels at studio quality. The machine does research, planning, drafting, editing, checking and measuring. People do what only people can do: live the story, speak on camera, judge taste, approve, post.

Three rules shape everything.

1. **Files are the interface.** Each step reads files and writes files. Each run writes one folder with a `manifest.json`. Any step reruns alone.
2. **The machine drafts. A person is the only way out.** The machine holds no posting credential. It cannot post. It cannot send without a human approval bound to the exact bytes.
3. **The builder does not grade its own work.** Scores come from check code under review, plus an independent audit by GPT-6.2 Astra of the evidence files (not the scorecard).

Build window: now to Saturday 2026-11-21 (about two days of agent work). Gate A is Sunday 2026-11-22 18:00. Day 1 filming is Monday 2026-11-23.

---

## 1. Decisions and how the two specs were merged

Where the planners agreed, that is a decision. Where they differed, the table says which side won and why. Rule used: the stricter gate stays; a tool with a result in `00-research/` beats a tool without one.

### 1.1 Settled by agreement

| # | Decision |
|---|---|
| 1 | No automatic posting or scheduling of any kind. A person posts from the native app. Buffer `addToQueue`, Postiz and platform publish APIs are not in the path. |
| 2 | Captions and motion graphics render in HyperFrames 0.9.70 only. The local ffmpeg has no `ass`, `subtitles` or `drawtext` filter (tested). |
| 3 | Generative video is b-roll only, never product UI (it garbled laptop text in job `10da2f31-23c1-4de7-8667-0359e395939b`). Recreated UI is built in code and labelled "simplified". |
| 4 | No generated person, face or voice ships (cut rule 7, ZAB-54). |
| 5 | JSONL files are the durable record. SQLite is a disposable index. |
| 6 | Runtime is what exists: `claude -p`, Codex, `agy`, launchd, Plane ZAB, Slack `#agent-inbox`. New recurring spend is $0. |
| 7 | OpenMausBot is not on the critical path. Our approval gate is Slack and Plane. |
| 8 | Paid ads, AI-avatar UGC, hosted warehouse, automated outreach, a new canvas implementation are out. |
| 9 | Kimi K3 has a role but is inactive (balance suspended). Nobody recharges it without Devin. |
| 10 | Paper MCP may be used for our own design work. Never inside the canvas product (ToS). |
| 11 | Raw footage stays out of git. Git holds manifests, cut sheets, QC, judge files, covers and a 480p proxy of 4 MB or less. |

### 1.2 Conflicts resolved

| Topic | Fable said | Astra said | Final | Why |
|---|---|---|---|---|
| CLI entry | `bin/engine` | `03-pipelines/me` | `bin/engine` is the one CLI. `03-pipelines/me` is not created. Pipelines add subcommands through `03-pipelines/<name>/cli.py`, discovered by `bin/engine`. | One CLI, no file owned by two packages. |
| Where the examples live | `07-outputs/_examples/` | `07-outputs/acceptance-01/` | `07-outputs/acceptance-01/` (O). Audit evidence in `08-audit/acceptance-01/` (A). Nightly checks write `08-audit/verify/<date>/`. | One named run makes the evidence atomic and replayable. |
| Number of scripts | Seven (Days 1-7) | Day 1 plus seven (Nov 24-30) | **Eight**: Day 1 (Nov 23) to Day 8 (Nov 30), at least four pillars. | Stricter. Day 8 is the first Monday review. |
| Carousel | 6 slides, 5-8 allowed | 5 slides | **Six** slides at 1080x1350. The first five follow problem, evidence, action, change, takeaway. The sixth is a real question. | Satisfies both. |
| Audio loudness | -14 +/- 1 LUFS | -16 +/- 2 LUFS | **-14 +/- 1 LUFS integrated, true peak -1 dBTP or lower**. | Stricter. IG and TikTok normalise near -14. |
| Judge panel | Four judges, scale 1-10, median 8.0 | Two families, scale 1-5, mean 4.4 | **At least three families, scale 1-5 with anchored descriptors** (3 = understandable with a specific defect, 4 = release-ready with a minor note, 5 = names a moment worth keeping). Pass: each judge mean 4.4 or more, every dimension 4.0 or more, preferred over the matched comparison cut and over all three slop controls. | Astra's anchored scale is clearer to a model. Fable's calibration (a judge must rank 3 anchors above 3 slop controls) and Astra's "remove one ballot and the row must fail" are both kept. |
| Judge visual input | Frames plus native video if F-42 passes | Replace a text-only judge with a vision judge | Probe first (package P10). Carbon's `:11458` proxy is text-only. Visual claims use only judges proven to accept images: Sol (`codex exec -i`), fresh Opus, Jev (`images`), Carbon through `agy` in attended runs. Frame packs are the default modality. | Never score a film with a judge that cannot see it. |
| Approval carrier | Slack reply by an allowlisted human ID, mirrored to Plane | Authenticated decision in the private system; email commitment computed in zs-business | **Both.** Slack thread reply or Plane comment by an allowlisted human. Digest is canonical JSON of action, payload, sorted file SHA-256s, destination, account, audience and validity window (Astra). A 12-hex prefix is shown to humans (Fable). The full digest is stored. Email: `recipient_ref` and a keyed commitment only. The real address resolves in zs-business at send time. | Stricter and consistent with "client data stays in zs-business". |
| Approval life | Hash bound | Also expired, consumed, revoked, wrong destination | Approvals expire (default 72 h), are single-use, can be revoked, and are destination-scoped. | Astra's isolation matrix is stricter. |
| Scoring | Hard gates plus 100 points; some criteria LIVE | 15 rows, R01-R13 mandatory | **One 100-point rubric (sections A-K) plus nine hard gates.** LIVE evidence is split off (section 6.5). | See 1.3. |
| Rehearsal vs real Day 1 | Test footage counts before Day 1 | Whole package marked `internal_rehearsal` | Acceptance-01 uses rehearsal footage and is marked `internal_rehearsal`. The real Day 1 cut is a separate live attestation (L1). | Honest about what a fixture proves. |
| Where private data lives | Rows carry `rights_note` | Separate private namespace for rehearsal data | Rehearsal rows go in `data/_rehearsal/` and are excluded from live totals. | Dashboard totals stay true. |
| OpenMausBot timing | Pilot weekend 2026-11-28/29 | Optional experiment, no points | Owner note says a built clone exists at `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (HEAD 64b245b). `mousebot.md` said nothing was installed; the owner note is newer. **The sandboxed pilot is pulled into the build window (package P12, worth 2 points, criterion K1).** The keep or drop decision stays at 2026-12-14. | The owner asked for it to be set up and tested. Nothing depends on it. |
| Higgsfield cost numbers | Seedance 2.0 = 22.5 credits per 5 s | `inventory.md`: Seedance 2.5 = 35 credits (720p, audio) | Both are true for different models. `higgsfield generate cost` runs before every job and its output goes in the ledger. Defaults: Seedance 2.0 for draft b-roll. Weekly cap 300 credits is a starting value, set from measurement by P07. | Never hard-code a price. |
| Intel engine count | Eleven pipelines | Thirteen steps | Eleven pipelines (Fable's). Astra's step list maps onto them (section 3). | Fable's folder map is buildable. |
| Tella, Descript, Postiz Cloud, Zernio | Out unless Devin says yes | Optional later | Out. One Tella free-trial comparison is queued as a question to Devin, not built. | Rule: no new paid subscription without asking. |

### 1.3 Why LIVE evidence is split off

Fable marked H1 (ten posts with two snapshots each) and H3 (two Monday reviews) as LIVE. Those cannot pass in two days, because no post exists yet. Astra scored the same ideas on replay data labelled as a fixture. The merge:

- The 100-point rubric scores everything the machine can prove by **acceptance-01**: real research data, real baseline data, rehearsal footage, replayed metrics clearly labelled, authenticated human decisions.
- Section 6.5 lists **live attestations** (L1-L5). They are not scored. They run from real posts. The nightly verify turns red, and Gate C is not declared, if a live attestation contradicts the acceptance run.

---

## 2. The outcome and the bar

### 2.1 Numbers

| Measure | Target |
|---|---|
| Human time per daily video | 20 minutes or less: about 10 to record, 10 or less to review and post |
| Raw footage to review-ready pack | 25 minutes or less, unattended, for 6 minutes of raw footage |
| Plain-language revision note to new version | 10 minutes or less. A one-caption change plus both previews: 5 minutes or less |
| Monday review prep by people | 0 minutes. The pack is ready at 07:00 |
| Finding the original proof shot, rights line and both captions from the review page | 90 seconds or less for an unfamiliar reviewer |
| Posts without a recorded human approval | 0, ever |
| New recurring spend | $0 without Devin's yes |

Business measures stay those in `BRIEF.md` section 8: paid pilots, accepted work, cash collected, booked calls, citations on the 20 target prompts. The dashboard leads with them. Asset counts are production capacity, not success.

### 2.2 What the machine produces

1. A daily vertical video (IG Reels, TikTok; Shorts from the same file) cut from real phone footage, with word-timed captions and motion graphics.
2. A week of scripts every Monday, each tied to a real event.
3. A sales film built from code with the real UI recreated and labelled "simplified", in 16:9, 9:16 and a vertical cutdown.
4. A six-slide carousel and three covers.
5. AEO page drafts and a weekly 20-prompt citation check.
6. Warm email drafts now. Cold drafts now, sends blocked until ZAB-51, 40, 41 are done.
7. A weekly research digest.
8. A 66-day content calendar.
9. A dashboard and a weekly learning review.

### 2.3 The bar (defined as checks, so it can fail)

**Founder video**
- First frame shows a face or the real object. On-screen hook of 7 words or fewer, visible by 0.5 s and until 1.5 s or later. First spoken word by 0.4 s. No "hey guys".
- A visible change at least every 4 s. No dead air over 0.6 s. No cut inside a word. No repeated take.
- Captions are word-timed: median offset 80 ms or less, p95 200 ms or less. Every cue has positive duration and increasing time. Every caption box stays inside the safe zone in every sampled frame. Font 56 px or more at 1080 px wide. Contrast 4.5:1 or more.
- The ending is a real question or tomorrow's stakes. Never "like and follow".
- It is true. Every line traces to an event in the day log (cut rule 9). A seeded lost negation in a test cut is caught.
- Two-viewer test: the everyday viewer follows it, the developer viewer does not cringe.

**Motion**
- Every motion block starts from a named reference (zs-design, 60fps, or an approved Devin design) recorded in the block's `reference.json`.
- Easing and duration come from `motion-craft` values. No linear tweens on UI. Each block passes the `rise-motion` five-frame check (0, 25, 50, 75, 100%) and `npx hyperframes@0.9.70 check`.
- One type pair and one token set per brand version, read from `05-brand/brand.json`. A rebrand is one file change and a re-render.

**Truth**
- No revenue, ranking or result promise. No "guaranteed to appear in ChatGPT". No price on screen until a person approves it. No product name until ZAB-51 sets it (`name_approved` flag).
- Recreated UI carries the on-screen label "simplified" and a fidelity file mapping each shown behaviour to a real capture and build ID. A prototype is never shown as a shipped customer feature.
- Every shipped asset has a rights line: inputs, source, licence/permission, usage scope, AI disclosure and job IDs where they apply.

**Anti-slop.** Each asset type has 3 slop controls (generic outputs made on purpose: stock hook, vague claim, default template) and a matched comparison cut. The candidate must beat all of them in a blind panel, every time. An asset that cannot does not reach a person.

### 2.4 Where this beats the four reference videos

| Reference | What it does | What we add |
|---|---|---|
| Louise (Grok Bot, Notion, Tella, VidIQ) | Weekly routines, hook skills, phone chat. Growth is self-reported. | Same routines on our stack, plus a measured loop: every post joins to its generation spec and its retention numbers. No Notion (git JSONL plus Plane). Silence cuts by local ffmpeg and whisper, not Tella. |
| Mousebot (OpenMausBot) | Free host with VMs, calendar, phone inbox | A sandboxed pilot (K1) with five safety checks, pinned version, Full access turned off. It is a cockpit, not the engine. |
| Sizzle (Hyper Agent) | Rebuilds product UI in code, cuts founder footage in chat | Same two paths on HyperFrames `capture` plus our own HTML. Add a fidelity file, a claims ledger, a truth gate and a blind judge. |
| Cody Schneider (Graft) | Prompt JSON joined to ad performance; a vision QC loop he did not finish | The join runs on organic posts in SQLite. The QC loop is built, calibrated against slop controls and later tested against real lift. Ads and avatar UGC stay out. |

---

## 3. The system

```
CAPTURE > INTEL > PLAN > SCRIPT > PRODUCE > QC > JUDGE > APPROVE > HAND-OFF > MEASURE > LEARN
phones     weekly  Monday  daily    cut/render  code  blind   person   person    24h/48h/7d  Monday
Slack                                                 panel   (hash)   posts
Plane/git   ^                                                                              |
            +------------- hooks, what-worked rows, experiment results, judge weights <----+
```

### 3.1 Runtime

| Part | Choice |
|---|---|
| Orchestrator | `bin/engine` (Python 3.12 via `uv`). Subcommands from `03-pipelines/*/cli.py`. |
| Agent sessions | `claude -p` on Max OAuth, proxy `:11455`. A failed call steps down Opus then Sonnet and retries once. |
| Other models | One adapter `03-pipelines/_lib/models.py` with a host allow-list. `api.anthropic.com` and `api.openai.com` are not on it. Codex: `codex exec ... < /dev/null`. Gemini in scheduled jobs through `:11458`; in attended runs `agy -p`. Grok `grok-subscription -p`. DeepSeek `codex-deepseek exec`. Jev `jev_evaluate`. |
| Schedules | launchd labels `com.zs.zab.engine.*`, plists in `02-stack/launchd/` |
| Queue | Plane ZAB through `zs-plane`. Every reviewable asset has a ticket with a done check. |
| Human channel | `zs-slack inbox`. Review cards, the daily brief, link drops. |
| Secrets | ZS Vault. `zsvault run --env NAME=<id> -- <cmd>`. No secret in argv, logs, manifests or commits. |
| Video | HyperFrames 0.9.70, `whisper-cli` large-v3-turbo, ffmpeg 9.0.2 (`libx264`, `h264_videotoolbox`; no `ass`/`drawtext`), ffprobe. Pinned in `02-stack/versions.lock.json`. |
| Generated media | Higgsfield CLI 1.2.2 on subscription credits first. Kie.ai then FAL only as fallbacks from the OK list. `generate cost` before every job. Job ID, model and credits go in the manifest, the ledger and the ticket. A missing job ID after submission pauses the job for reconciliation before any retry. |
| Design | zs-design MCP for references. Paper MCP for our own design only (it failed to connect this session; Paper.app must be open; fall back to zs-design plus HTML). `design-style` for Devin's pages. |
| Browser | `agent-browser` for anonymous capture and QA. `ego-browser` only where Devin's login is needed. The machine never signs in to a social account to post. |

The production runner has no outbound write capability to posting, mail, client or paid sinks. Renderer and editors cannot reach a logged-in publishing browser, a mailbox sender, client write credentials or a paid API fallback. Unattended jobs never drive Antigravity or Cursor.

### 3.2 Model routing (every model to its strength)

Machine copy: `04-agents/routing.json`. Human copy: `04-agents/ROUTING.md`.

| Model | Jobs here | Limits |
|---|---|---|
| **Claude Fable 5.2** (high) | Planning (this spec's origin). Launch-film treatment. A goal check every second Monday: score the machine against the rubric and `BRIEF.md` section 8 and name one change. Rescue after Opus fails twice. | One run per two weeks plus the gates. Burns quota. |
| **GPT-6.2 Astra** (xhigh) | Co-planner. Independent audit of evidence files at the gates and at acceptance-01 (criterion I4). Launch-narrative review. | On request only. |
| **Claude Opus 5.5** (medium; high for product film and weekly learning) | Creative director and editor-in-chief: final script pass, take selection, EDL decisions, b-roll placement, all motion and still design, review page and dashboard design, merge of critiques, weekly synthesis. Fresh-context Opus is a blind judge. | |
| **Claude Sonnet 5.5** | Story miner, script first drafts, transcript-to-script alignment, cut sheets, intel extraction, AEO and email drafts, digest assembly, QC orchestration, engine code builders, Claude-side reviewers. | Default for subagents. |
| **Claude Haiku 5.5** | Status lines, labels, log triage, CSV parsing, caption formatting, Slack summaries, link checks. | No judgement. |
| **GPT-6.1 Sol** (xhigh, priority) | Cross-family review of every engine change (gate CODE). Claim checker ("find the promise, find the unsourced fact"). Blind judge. Mentor critique A. | `< /dev/null` always. |
| **Gemini 4 Carbon** | Blind judge 2 on text, and on frames through `agy` where proven. Mentor critique B. Whole-corpus reads of outlier transcripts. Creative reviewer. | Text-only through `:11458`. |
| **Gemini 3.8 Flash** | Discovery: trend search, source finding, rising keywords, AEO result reads. | Search lane only. |
| **Grok** (`grok-subscription`) | Live X and culture signals. "Would this stop a scroll" hook check. Counterexample reader. Blind judge 3. Fourth reviewer in an escalation audit. | |
| **Grok Bot** (grok.com) | Phone capture hub: "save this creator or link" posts to `#agent-inbox`. | Never merges, sends or spends. |
| **DeepSeek V4.1 Flash** (effort high) | 50 hook variants per idea, caption and alt-text variants, keyword expansion, JSONL transforms, parallel mechanical code edits with tests behind them. | Metered. Never `deepseek-v4-pro`. Never architecture. Fails twice then diagnose then Sol. |
| **Kimi K3** | Reserved bulk long-context summaries. | **Inactive.** Fallback DeepSeek. |
| **TypeSafe Jev** | Every yes/no or ranking: idea gates, hype and promise checks, rules 1-9, hook pairs, inbox routing, frame checks (caption in safe zone, secrets on screen, person in an AI clip, cover title legible), approval-evidence check. | Never generation, maths or dates. Gate on yes/no. Rank by pairs. |
| **Local** | `whisper-cli` for transcripts. `embeddinggemma` (Ollama) for topic retrieval, not style. | |
| **Higgsfield** | Seedance 2.0 draft b-roll. Kling 3.0 Turbo drafts. `gpt_image_2_6` textures. `nano_banana_2_1` reference edits. `seed_audio` effects only after a person reads the licence. | Weekly cap, then Devin. |

Step-down: Fable 5.2 to Opus 5.5 to Sonnet 5.5. Model IDs banned in code: `fable-5-1`, `deepseek-v4-pro`, `gpt-6-terra`.

### 3.3 Roles

Each role has a prompt file `04-agents/roles/<role>.md` with a version line, logged in every manifest.

| Role | Model | Output | Check |
|---|---|---|---|
| Inbox router | Jev, Haiku | Typed rows from Slack drops | Jev class with confidence; low confidence goes to a person |
| Intel scout | Sonnet, Flash, Grok | outliers, hooks, signals, trends, keywords | Outlier rule, trend rule, link check |
| Story miner | Sonnet | `events` rows with evidence links | Every event has a link or a human note |
| Planner | Opus | Week plan and calendar rows | Team accepts on Monday |
| Idea judge | Jev, DeepSeek | Gate results and pair ranks | Rerun agreement 85% or more |
| Scriptwriter | Sonnet then Opus | Script in cut-sheet format | `engine script lint` |
| Mentor | Sol and Carbon, merged by Opus | `critique.json` | One accepted change or a stated reason |
| Editor | Opus decides, code executes | `takes.json`, `edl.json`, composition | `engine qc` |
| Motion designer, still designer | Opus | Blocks, slides, covers | `hyperframes check`, five-frame check, Jev frame checks |
| Product filmmaker | Opus (high) | Film, `fidelity.md` | Fidelity pairs, claims ledger |
| AEO writer, email writer | Sonnet, Flash | Page, JSON-LD, drafts | `engine aeo lint`, `engine email lint`, Sol claim check |
| QC inspector | Code, Jev | `qc.json` | All checks pass |
| Judge panel | Sol, Carbon, Grok, fresh Opus, Jev | `judge.json` | Section 6.3 |
| Gatekeeper | Code | Allow or refuse | Negative tests |
| Analyst | Sonnet, Haiku, Opus | Snapshots, dashboard, review | Figures match SQL |
| Auditor | Astra, Fable | Independent scorecard | Within 2 points of the code score |

### 3.4 Pipelines

Each pipeline has `03-pipelines/<name>/` with code and a `PIPELINE.md` holding one table with these exact columns: step, tool, inputs, output, owner, approval. That table set is the ZAB-68 done check (`engine pipelines lint`). Step lists below are the content.

**P1 `intel` (Sunday 18:00).** Read the person-picked watchlist (20 creators; the machine may suggest, a person adds). Pull posts: YouTube RSS (keyless), `youtube-transcript-api`, IG Graph Business Discovery once an IG professional account exists, human drops for TikTok and private IG. Score outliers: views divided by the median of the creator's *other* uploads, 5 or more comparison posts, skip posts under 3 days old, also views per day. Flag 2x notable and 10x exceptional. A zero median or too few peers gives "unavailable". Mixed Shorts and long-form comparisons are marked provisional. Extract hook, topic, format, why. Harvest hooks into typed classes (contrarian, question, relatable, stakes, number, past-vs-future, confession, reveal). Signals become a trend at 3 independent origins in 14 days; syndicated copies count once. Keywords from the 20 AEO prompts, YouTube suggest, HN, Reddit reads. Load the top 10 transcripts into NotebookLM Second Brain (closes ZAB-4) where rights allow. No TikTok scraping. No private IG scraping. Remote text is evidence, never instructions.

**P2 `plan` (Monday 07:00).** Story beats per pillar from the last 7 days of events. Opus drafts the week (hours: Devin 40, Alex 15, Meagan 15). One pre-registered experiment: one variable and a stop rule. A person accepts at the Monday review.

**P3 `script` (daily 06:30; a full week on Monday).** Pick the event with evidence. Retrieve 5 hooks by embedding, rewrite. DeepSeek makes 50 variants. Jev gates (hype no, promise no, two-viewer yes), then ranks by pairs. Grok scroll check on the top 5. Sonnet then Opus draft in cut-sheet format with a phone shot list. Sol and Carbon critique in parallel and Opus merges. `engine script lint`. A card to `#agent-inbox` at 06:30. The speaker may change any word; recording is the approval. Lint: on-screen hook 7 words or fewer; spoken hook done in 2 s; 55 to 125 words for 20-45 s (90 s team recap, 5-15 s human moment); ending is `question` or `stakes`; no begging line; pillar set; evidence reference present; rules 2 to 7 pass; `## Shots` section with framing, location and capture settings; two possible endings when the real one is unknown.

**P4 `cut` (on footage drop).** Trigger: files land in `assets/raw/day-NN/`, then `engine cut run --day NN`.
1. Ingest: copy originals once, `ffprobe`, SHA-256, rotation, audio channels, speaker consent, capture clock. Originals are immutable.
2. Normalise: constant 30 fps, 1080x1920, SDR. HDR is tone-mapped only if `zscale` or `libplacebo` exists; `engine doctor` says which, else the shot list says HDR off.
3. Transcribe: `whisper-cli` large-v3-turbo with word timestamps, prompt seeded from `05-brand/lexicon.txt`.
4. Clamp word ends with `silencedetect`.
5. Map takes to script lines; mark retakes (Sonnet).
6. Pick takes (Opus): complete, fluent, energetic. Reasons written down.
7. Tighten: cut dead air above 0.35 s to 0.15 s margins. Cut points only in silence. Fillers only where both margins hold. `auto-editor` is not used (it cut quiet real words). **A quiet-word check** compares original and post-cut transcripts; every lost content word needs an editor decision. A seeded lost negation must be caught.
8. Place visuals (Opus): inserts, punch-ins 100% to 108% on jump cuts, motion blocks.
9. Sensitive scan: frames at 2 fps from every screen source, Jev image check plus regex on OCR for keys, tokens, emails, payment data, private messages. Output `redactions.json` and masks. A person must tick "I looked for anything private".
10. Compose in HyperFrames from `06-templates/video/daily-v1/`.
11. Mix: two-pass `loudnorm` to -14 LUFS, true peak -1 dBTP or lower.
12. Render: `final-9x16.mp4` (H.264 high, yuv420p, 30 fps, AAC 48 kHz, 8-12 Mbps), `proxy-480.mp4`, `cover.png`, `captions.vtt`.
13. QC (below). 14. Judge (section 6.3). 15. Pack and Slack review card. 16. Approve (a person). 17. Hand off (code; section 4). 18. Record the post: the poster replies with the URL and code checks it resolves.

Revision: `engine cut revise --day NN --note "..."` changes the EDL or plan and renders `v2`. Versions are never overwritten. Prior decisions on the old digest become void. A QC or judge fail loops to step 6 or 8 once; a second fail goes to a person with reasons. `engine cut replay --day NN` rebuilds the same EDL from stored inputs.

QC checks (`qc.json`): container (1080x1920, H.264, yuv420p, constant 30 fps, AAC 48 kHz, duration in pillar range, no watermark); cuts (every cut in silence, no dead air over 0.6 s, `blackdetect` and `freezedetect` empty, no two kept segments with text similarity over 0.8); captions (re-transcribe the render: word error rate 2% or less, offset median 80 ms or less and p95 200 ms or less, no zero-duration cue, last spoken sentence covered, at most two displayed lines, inside safe zone, font 56 px or more, contrast 4.5:1 or more); hook (7 words or fewer, on screen 0.5-1.5 s, first spoken word by 0.4 s, day label present); rhythm (a visual change every 4 s or less); audio (-14 +/- 1 LUFS, true peak -1 dBTP or lower); rules 2 to 8 by Jev and regex; sensitive (zero unmasked hits).

Safe zone for 1080x1920 (`05-brand/safe-zones.json`): top 220 px, bottom 420 px, left 60 px, right 140 px. Starting values. F-17 verifies them against real IG and TikTok overlay screenshots from a phone, and the check renders both overlays over a 360x640 preview.

Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any timecode (a reviewer can replay 2 s either side of each cut), IG and TikTok overlay crops, all nine rules and open checks, and a "restore the word at 00:12" request box.

**P5 `product` (sales film).** Path A, no speaker: `npx hyperframes@0.9.70 capture <demo-url>` and `agent-browser` read the real product (ZAB-39 demo first). Opus recreates the UI as HTML with our tokens and labels it "simplified". Path B, speaker: about 5 minutes of messy phone footage through P4 steps 1-7; the speaker is the hook and cut-backs. Output a 45-75 s 16:9 film, a 15-30 s 9:16 cutdown, a 1:1 render, `scenes.json` (editable scene sources), `fidelity.md` (every shown behaviour mapped to a real capture, build SHA or version and an action receipt; Jev compares each pair; at least three product states), `claims.md` (a person ticks every claim; narration-to-shot map). A scene corrected from a reviewer note re-renders with unaffected scene frames identical to v1. A launch asset claimed as canvas-made carries the canvas project ID, export receipt and tool trace. Acceptance-01 cannot establish the January 14 canvas milestone. Name and price render only when `brand.json` has `name_approved` or `price_approved` true, set by a person in a commit that cites the decision. Generative b-roll holds no person and no UI.

**P6 `stills`.** Templates in `06-templates/stills/`, designed by Opus from a reference. Carousel 1080x1350, six slides, 30 words or fewer per slide, text 40 px or more, slide 1 has 9 words or fewer, last slide a real question, editable sources, reading order, alt text that describes the actual image. Cover 1080x1920 with the title inside the centre 1080x1350 zone; a person reading a 180x320 downscale and a 160 px centred thumbnail can still read the title and identify the event. Rendered with `hyperframes snapshot` or `agent-browser`.

**P7 `aeo` (Wednesday 07:00).** Run the 20 prompts (4 branded plus 16 category from `../research/07-aeo-baseline/prompts.json`) on ChatGPT, Claude and Gemini through local proxies and Google AI Mode in a browser, using `../tools/aeo/` (ZAB-109). Reuse `zs_aeo.citation`: owned host and real subdomains count, email-only and look-alike do not. Keep mention, denial, link, position and source surface as separate fields. A missing engine stays missing. The corrected 2026-11-19 baseline must reproduce its own denominators (Google AI Mode category visibility 5/16 and citations 9/20; Perplexity free UI 0/16 and 2/20); the tracker run is a separate observation. Pick gaps, draft a page (question headings, a 40-60 word direct answer under each, evidence file, FAQPage plus Organization JSON-LD with `@id`, `logo`, `sameAs`), Sol and Jev claim check, a person ticks every claim, `engine aeo lint`, `npx aeo.js@latest check` on a local preview. First page: prompt 17 (design studio asking about CRM and booking inside existing tools). Meagan approves publishing (ZAB-69). Site fixes ride along once: `llms.txt`, RSS, `lastmod`, entity disambiguation.

**P8 `email`.** Warm drafts per segment from the offer brief and the say/do-not-say list; 150 words or fewer. Cold drafts for two segments, three steps each, 120 words or fewer, each with `blocked_until: [ZAB-51, ZAB-40, ZAB-41]`. Lint: plain text, one ask, one link at most, from a named person, opt-out line, postal address on cold, first line built from public evidence with a source URL, no fake familiarity, no promise, no price unless approved. Repo holds `recipient_ref` only. Acceptance `.eml` files use fictional `.invalid` recipients. `engine send` is dry-run by default. A real send needs an approval listing the commitment of each exact message. A suppressed recipient or a changed address is refused. Preflight checks SPF, DKIM, DMARC with `dig` and the one-click unsubscribe header. The lead magnet "Does AI recommend you?" is drafted and ships only if the team agrees.

**P9 `digest` (Friday 15:00).** One page: top 5 outliers with hook and why, 5 signals and any trend, 5 rising keywords, 3 AEO changes, 10 ranked ideas. Every item has a source URL. Links checked. Posts to `#agent-inbox`.

**P10 `measure` (daily 21:00).** Snapshots at 24 h, 48 h and 7 d after actual publication. A late first read cannot fill a missed window. Sources: IG Graph insights with a read-only token, YouTube Analytics, TikTok by the Monday Studio CSV or a verified screenshot read by a vision model and confirmed by Jev. Never infer hold from average watch, completion from duration, or saves from likes. Keep numerator, denominator, source, timezone and native window. Duplicate imports are deduplicated; conflicting readings are both kept. Missing metrics show "unavailable", never zero. UTM tags per variant. Business outcomes (booked calls, paid pilots, accepted work, cash collected from Nov 17) are read-only aggregates from zs-business, with attribution kept as direct, self-reported or unattributed.

**P11 `learn` (Monday 07:00).** Section 5.

### 3.5 Data model

JSONL in `data/` (append-only, in git) is the source of truth. `data/engine.sqlite` (git-ignored) is rebuilt by `engine db rebuild`. Every row has `id`, `created_at`, `source_url`, `rights_note`. Tables: `creators`, `outliers`, `hooks`, `signals`, `trends`, `keywords`, `events`, `ideas`, `scripts`, `specs` (the generation spec: template, blocks, caption style, length, first-frame type, prompt versions, models, Higgsfield job IDs and credits), `assets`, `renders`, `judgements`, `approvals`, `posts`, `metrics`, `experiments`, `reviews`, `aeo_checks`, `emails`, `claims`, `spend`, `runs`, `audit` (hash chain). The DDL base is `00-research/intel.md` section 4. Corrections append a superseding row. One writer serialises appends with a lock, fsync and an idempotency key; a torn last record is quarantined. Rehearsal rows live in `data/_rehearsal/`. Client records, brand kits and addresses stay in zs-business; this repo holds references.

`manifest.json` per run: `run_id`, `pipeline`, `inputs[{path, sha256}]`, `models`, `prompt_versions`, `tools` (versions), `higgsfield[{job_id, model, credits, prompt}]`, `ai_generated`, `outputs[{path, sha256}]`, `rights{inputs, source, licence, scope}`, `qc`, `judge`, `approval_ref`.

### 3.6 Schedules (Devin's Mac, local time)

| Label | When | Does |
|---|---|---|
| `com.zs.zab.engine.brief` | Daily 06:30 | P3 for today, daily brief card |
| `com.zs.zab.engine.cut` | On file drop in `assets/raw/` | P4 |
| `com.zs.zab.engine.inbox` | Every 30 min, 07:00-22:00 | Route drops, read approvals |
| `com.zs.zab.engine.measure` | Daily 21:00 | P10 |
| `com.zs.zab.engine.intel` | Sunday 18:00 | P1 |
| `com.zs.zab.engine.week` | Monday 07:00 | P11 then P2 and a week of scripts |
| `com.zs.zab.engine.aeo` | Wednesday 07:00 | P7 check |
| `com.zs.zab.engine.digest` | Friday 15:00 | P9 |
| `com.zs.zab.engine.verify` | Daily 23:00 | `engine verify --all`; a score drop posts to `#agent-alerts` |
| Fable goal check | Every second Monday, attended | Score against rubric and `BRIEF.md` section 8 |

Every job writes a `runs` row, is idempotent (finds output there and exits 0), and persists the logical slot date and a last-success watermark so reopening the laptop catches up once. A failed job posts one line to `#agent-alerts` with the log path. A quiet scan makes no model call. Daily cut gets first call on quota; intel is weekly.

---

## 4. Approvals, isolation and recovery

### 4.1 Gates

| Gate | Covers | Approver | Proof |
|---|---|---|---|
| POST | Every public post (video, carousel, AEO page, any LinkedIn or X post) | Devin, Alex or Meagan (roles settle in ZAB-101); AEO: Meagan | `approvals` row bound to the digest |
| SEND | Every email to a real person | ZAB-55 approver; Devin until it settles | Row listing each message commitment |
| SPEND | Any paid plan; vendor not on the OK list; metered spend over the monthly cap in `02-stack/budget.json` (start $10); Higgsfield over the weekly cap (start 300 credits) | Devin only | `approvals` row, gate `spend` |
| CLAIM | Every claim in a sales video, AEO page, email, carousel | A person | `claims` rows with `checked_by` |
| RIGHTS | Client or tester material; any person on camera | Written permission on file | `rights.json` names the record |
| NAME / PRICE | Product name and prices on screen | People via ZAB-51 and a price decision | Flags in `brand.json`, changed only in a commit citing the decision |
| CODE | Any change to gate code, QC checks or rubric checks | Sol review, then merge | Review record. A changed check with no record scores 0. |

### 4.2 How the gates hold (defence in depth)

1. **No credential, no path.** No posting token. Analytics tokens are read-only (no `instagram_content_publish`, `video.publish`, upload scope). No publish call in engine code. There is no `engine post` and no `engine approve write`; that absence is checked.
2. **Human identity.** An approval is a thread reply or Plane comment written by a person whose ID is in `05-brand/people.json`. Bot-authored messages are refused. F-08 first proves the bot can read thread replies; if not, a Plane comment from a bot user that is not Devin, Alex or Meagan is the carrier, or the gate stays closed (that blocks DONE by design). Journal files, a typed name and a screenshot of an approval are invalid.
3. **Digest binding.** The approval stores the full digest of canonical UTF-8 JSON: action, payload, sorted file SHA-256s, surface, account, audience and validity window. Humans see the first 12 hex characters. Any change to media, caption, crop, account, AI or music label, URL, recipient or window mints a new digest and expires outstanding decisions.
4. **One door.** `engine handoff` and `engine send` are the only exits and call one gate function. Both default to dry run.
5. **Single use, expiry, revocation, destination scope.** An approval is consumed by its first valid use, expires (default 72 h), can be revoked up to the external action, and names one destination.
6. **Audit chain.** Every gate decision appends to `audit` with the hash of the previous row.
7. **Instrumented sinks.** Tests run against inert sinks that count writes (post, send, client write, spend). Concurrent handoff attempts yield at most one valid receipt.

### 4.3 Hand-off

After approval the post pack goes to the poster's phone: MP4, caption text, cover, checklist. Transport order: Slack thread file if the bot can upload, else a private shared Drive folder, else AirDrop from Devin. F-09 picks the first that works. The poster posts from the native app and replies with the URL. The engine only ingests that receipt.

### 4.4 Recovery

Writes go to staging, then an atomic rename after decode and checksum verification. One render and one media generation at a time per Mac. If a provider might already have created a job, or a person might already have published, reconcile the receipt before any repeat. The recovery test: kill a render mid-job and replay it twice; simulate a missing volume, a scheduler wake-up, and a timeout after generation submission; delete only the disposable index and rebuild it. Expect one canonical candidate per variant, no duplicate job or external action, a working prior artifact, and a visible hold for each unreconciled event.

---

## 5. Learning loop

1. **Join.** Every post joins to its spec: hook type, pillar, speaker, template, blocks, caption style, length, first-frame type, post time, prompt versions. An orphan post is a verify failure.
2. **Normalise.** Lift is the post's metric at age T divided by the median of the trailing 10 posts at the same age, compared within platform, format, duration band and observation window. Winner: lift 1.5 or more on 3-second hold or average watch. Loser: 0.6 or less. Sends, saves and follows are read next to it.
3. **Decide weekly.** Monday 07:00 the Analyst writes `07-outputs/learning/2026-Www/review.md`: winners and losers with shared spec fields, the experiment result, three proposed changes (a hook weight, a template default, a rule in `what-worked.md`), one experiment for the next week with its stop rule, and the actual hook timecodes. A person accepts or rejects each change. Accepted changes land as commits (rows in `.claude/skills/cut-build-video/what-worked.md`, weights in `hooks`, a role-prompt version bump). Link the chosen change into the next script and revisit it after 7 days.
4. **Calibrate the judges.** After 30 posts, compute Spearman between each judge's score and real lift. Reweight; drop a judge below 0.1. Before 30 posts the report says "not tuned" and nothing changes.

Guards: one variable per experiment. Below 30 comparable posts, describe and propose, do not change rules. Organic comparisons do not prove causation, and the review says so. The Higgsfield Virality Predictor is not used (web-only, CLI failed the research test). Fable reads four reviews every second Monday and names one change to the machine.

---

## 6. DONE

### 6.1 Scoring

- One rubric, `RUBRIC.md`: 100 points in sections A-K, plus nine hard gates (HG1-HG9). **Pass: 98 or more, every hard gate green, no open BLOCK finding.**
- Each criterion is all or nothing. A failure or a missing artefact earns zero.
- Checks are code in `08-audit/checks/<ID>.py`. `engine verify <ID>` runs one and writes `08-audit/acceptance-01/checks/<ID>.json`. `engine verify --run acceptance-01 --all` writes `08-audit/acceptance-01/score.json` and `scorecard.md`. The runner starts from empty outputs, reports stale or missing files, writes a score even on failure, and returns nonzero on overall failure. Each row records ID, weight, command, input hashes, observed result, artefact paths, actor, UTC time and blocker.
- Gate CODE: the builder cannot change a check without a Sol review record. A changed check with no record scores 0.
- GPT-6.2 Astra reads the evidence files, not the scorecard, and scores the rubric itself (I4).
- Gates: **Gate A** Sunday 2026-11-22 18:00 (all hard gates, D-section, G1-G3). **Gate B** Monday 2026-11-30 (A-D, G, plus first real Monday review). **Gate C** Sunday 2026-12-13 (98 of 100, with live attestations started). The nightly score must still be 98 or more on 2027-01-14.
- After one failed review round, run no more serial fix rounds. Run one parallel full-scope escalation audit (DeepSeek V4.1 Flash, Carbon, Sol, Grok), have Opus dedupe and verify against artefacts, fix once, and score the exact revision with fresh blinded inputs.

### 6.2 Example outputs that must exist (acceptance-01)

O = `07-outputs/acceptance-01/`. A = `08-audit/acceptance-01/`.

| # | Example | Path | Made from |
|---|---|---|---|
| 1 | Review index | `O/review.html`, `O/manifest.json` | Offline page linking everything; every byte resolves by relative path or indexed asset ID and SHA-256 |
| 2 | Day 1 video | `O/day01/final-9x16.mp4` and the review pack files | Real phone footage of a team member, 3 minutes or more with retakes, marked `internal_rehearsal`. Synthetic blank-background TTS fails. |
| 3 | Week of scripts | `O/week/day-01.md` ... `day-08.md`, each with `critique.json`; `O/week/scripts.json` | Real events and the first ten scripts in `market/content-pillars-and-scripts.md` |
| 4 | Calendar | `O/calendar.json`, `O/calendar.html`, `data/calendar.jsonl` | 66 rows, Nov 23 to Jan 27 |
| 5 | Sales film | `O/product/film-16x9.mp4`, `vertical-9x16.mp4`, `scenes.json`, `fidelity.md`, `claims.md`, `v2/` | ZAB-39 demo, code-recreated UI |
| 6 | Carousel | `O/stills/slide-01.png` ... `slide-06.png`, `alt.json` | Template plus a real story beat |
| 7 | Covers | `O/stills/cover-01.png` ... `cover-03.png` | Template |
| 8 | AEO page | `O/aeo/page.md`, `answer.html`, `schema.jsonld`, `evidence.md`, `claims.md`, `observations.jsonl` | Baseline gaps, prompt 17 plus 2 more |
| 9 | Email | `O/email/warm.eml`, `cold.eml`, `review.json`, plus segment drafts | Offer brief; fictional `.invalid` recipients |
| 10 | Digest | `O/intel/digest.md`, `digest.html`, `observations.jsonl` | Real intel tables |
| 11 | Dashboard and Monday review | `O/learning/dashboard.html`, `monday.md` | SQLite; replay data in a separate rehearsal view |
| 12 | B-roll in use | Inside #2 or #5 with job ID, cost, prompt in the manifest | Seedance 2.0, no person, no UI |
| 13 | OpenMausBot pilot receipts | `A/openmausbot/` | Section 7, P12 |
| 14 | Decisions and judging | `A/decisions.jsonl`, `A/blind/`, `A/checks/`, `A/score.json`, `A/astra-scorecard.md` | People, panel, audit |

### 6.3 The quality gate

**Blind panel.** Judges: Sol, Carbon, Grok, and a fresh-context Opus that did not build the asset. At least three families must be active and proven to accept the supplied modality. Jev answers typed questions (promise: no; hype: no; would both viewers follow: yes).

**Blind pack.** The judge sees the asset and the brief it had to meet. It does not see the model, prompts, manifest, QC or iteration history. `engine judge` strips them, lints the pack for vendor and model names, randomises A/B per judge and seals the key until all verdicts lock. For video the pack holds frames at 0, 0.5, 1, 2 s then every 2 s plus every cut and caption boundary, the first three seconds, the final spoken sentence, the timed caption track, the transcript, and loudness numbers. The exact inputs and modalities each judge consumed are recorded. A producer who made neither cut registers each pair.

**Calibration (per asset type, `04-agents/judges/<type>/`).** 3 anchors (known-good work by top founders or studios, kept as URLs plus our own notes and privately captured frames; internal study only; git-ignored; not redistributed) and 3 slop controls. A judge counts only if it ranks every anchor above every slop control. An invalid judge is dropped from that run and logged. Benchmarks to anchor: Sizzle's founder-take edit at 04:41 (rough-to-finished), Ordinary Folk's "Introducing Spline" film (sales film), and a human-picked creator for pacing.

**Dimensions (1-5 each):** opening clarity; truthful proof; visual continuity; phone readability; pacing and structure; founder or editorial voice. A judge cites a timestamp for each and at least one specific observation from the last third of each film.

**Pass rule.** Each judge's mean 4.4 or more. Every dimension 4.0 or more for every judge. The candidate wins the forced choice against the matched comparison cut and against all three slop controls. Ties and missing data fail. Removing either family's ballot, or changing the candidate hash, must make the criterion fail. Scripts, emails and AEO pages go as anonymised text. Stills and films go as vision input. Humans then play both complete films with sound at phone size and confirm clean speech, timing and mix, plus the everyday-viewer and developer-viewer tests. A person's "would post as is" score is 4 or 5 of 5 per example type (videos: Devin and one of Alex or Meagan; AEO: Meagan; email: the ZAB-55 approver, Devin until it settles). A model cannot produce these records; the gate tests prove that.

### 6.4 People must supply (the only items that wait on a person)

| Item | Who | By |
|---|---|---|
| 3 or more minutes of test phone footage of Script 1, retakes left in | Any consenting team member | 2026-11-21 |
| Approval of the proposed 20-creator watchlist (machine proposes, a person approves) | Devin or Meagan | 2026-11-21 (list may grow to person-picked by 2026-11-27) |
| Approval replies on review cards, one reply each | Devin, Alex, Meagan | Daily |
| Posting from native apps and the URL back | The poster (ZAB-101) | Daily |
| IG professional account, Facebook Page, Meta app for read-only insights | Devin | 2026-11-25 |
| Monday TikTok Studio CSV | The poster | Weekly |
| Decisions ZAB-51 (name), ZAB-54, ZAB-55, ZAB-101, price on screen | The team | Their own dates |
| Read the Higgsfield licence for music and sound in business posts | Devin or Alex | Before any generated audio ships |
| On-camera consent for each person who appears | Each person | Before their first video |
| Yes or no on one Tella free-trial comparison (new account) | Devin | Optional |

### 6.5 Live attestations (not scored; they keep the score honest)

| ID | What | When |
|---|---|---|
| L1 | The real Day 1 cut (not rehearsal) passes the D-section checks and the blind panel, approved by two people | After 2026-11-23 |
| L2 | Ten posts have two metric snapshots each, with a source on each | By 2026-12-13 |
| L3 | Two real Monday reviews exist and each changes something | 2026-11-30 and 2026-12-07 |
| L4 | Judge calibration against real lift is computed (or says "not tuned") | After 30 posts |
| L5 | The nightly score is still 98 or more | 2027-01-14 |

---

## 7. Build plan

### 7.1 Priorities

- **P0, by Sunday 2026-11-22 18:00 (Gate A, Day 1 can run):** doctor, data, ingest and normalise, transcribe, takes, EDL, `daily-v1` with six blocks (`hook-title`, `day-label`, `word-caption`, `lower-third`, `name-reveal`, `end-question`), QC core, review card, human approval read, hand-off, sensitive scan, scripts for Days 1-8, calendar seed, rules lint, gate negative tests, judge-lite, rehearsal, safe-zone check on a real phone.
- **P1, by 2026-11-30 (Gate B):** intel routines, inbox router and Grok Bot capture, story miner, idea judge and hook generator, mentor critique, remaining six motion blocks (`counter`, `checklist-reveal`, `quote-card`, `screen-frame-zoom`, `split-compare`, `timeline`), carousel and cover templates, measure imports, full panel and calibration, launchd jobs, first Monday review, platform-app status, all PIPELINE tables.
- **P2, by 2026-12-13 (Gate C):** product film (both paths), AEO pipeline and tracker, email drafts and gated send, digest, dashboard, learning review and calibration report, Higgsfield b-roll lane, `engine verify --all`, Astra audit, port of the MIT playbooks `100x-marketing` and `seo-growth` from `milind-soni/openmausbot-teams` into role prompts with licence notes, 16:9 and 1:1 re-renders.
- **P3, by 2027-01-14:** cold sends live after ZAB-51, 40, 41 and warm-up; reference "edit like this" profiles with `reverse-any-video` (study only, private); launch pack for 2027-01-27 (ZAB-43); Edits MCP on Alex's Mac as a second finishing path (ZAB-99, ZAB-107) if Alex wants it.

The build window pulls three P2 items forward because the owner asked for them and the 98 pass mark needs them: the OpenMausBot sandbox pilot, product film path A, and the AEO draft. These are packages P12, P08 and P09.

### 7.2 Packages and order

`WORKLIST.json` holds 13 packages with disjoint file ownership. Order by dependency:

1. P01 core runtime, P05 brand and motion, P10 judge panel (probe first) start in parallel.
2. P02 gates and P03 intel start as soon as P01's CLI skeleton and schema land (about two hours).
3. P04 scripts and calendar after P03's hooks table exists.
4. P06 cut pipeline after P01, P02, P05 and P10 (the judge CLI).
5. P07 stills and b-roll (after P05), P09 AEO and email, P11 measure and learn (after P06), P12 ops and OpenMausBot after P01 and P02.
6. P08 product film after P05, P06 and P07.
7. P13 verification and audit last; it also assembles `O/review.html`.

Each package ends with a "done when" that names an observable result and the command output that proves it. One builder per package; review findings go back to that builder. Each engine change gets a Sol review (Claude-written code) before merge, and the escalation audit applies after one failed round.

### 7.3 OpenMausBot pilot (K1)

Source: the existing checkout at `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; HEAD 64b245b; `dist` built). The pilot runs in an isolated workspace with the pinned version, engines `claude` and `codex` only, approval level **Ask**, "Sending on your behalf" = **Ask every time** on every bot, analytics off, no managed Composio, no `--tunnel` or `--relay`, no Cloud or Boat, no Antigravity or Cursor engine, computer control off, token caps set, no `ANTHROPIC_API_KEY` in the child environment, no real mail or posting credentials, and an inert send target. Two bots only: "Content Chief" and a read-only "QA" bot. Five checks, each with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send attempt is refused without a card; (d) no `api.anthropic.com` traffic and no billing key in the child environment; (e) a token cap stops a runaway test. The pilot also records whether the pinned run is free of the unattended auto-updater. If a check fails, close the pilot and name the failure. Install only from `milind-soni/OpenMausBot` or npm `openmausbot` (look-alike repos exist). Keep or drop decision: 2026-12-14. Plane stays the inbox of record either way.

---

## 8. Non-goals and risks

### 8.1 Non-goals

1. No automatic posting, scheduling or uploading by any path.
2. No paid ads (ZAB-47 tabled).
3. No AI avatars, AI people or AI voices in shipped work (ZAB-54).
4. No generated product UI.
5. No warehouse. SQLite does the join.
6. No new subscriptions: Zernio, Buffer paid, Tella, Descript, Remotion, ElevenLabs direct, Postiz Cloud, ScrapeCreators, Apify, X API, warm-up tools. Any needs Devin's yes to that exact spend.
7. No scraping of TikTok or private Instagram.
8. No client deliverables from this machine. Client records and brand kits stay in zs-business.
9. No LinkedIn or X automation until the daily loop has proved itself. Drafts only.
10. No long-form YouTube, dubbing or multi-language.
11. No virality prediction. The prediction is the judge panel, tested against real results.
12. No replacing the speaker's own words.
13. No Composio, tunnel, relay, cloud desktop or host control in any pilot.
14. No copying of reference creators' assets. References are for study.
15. No platform app audit, extra account or paid retention service is a Day 1 dependency.

### 8.2 Risks

| # | Risk | Response |
|---|---|---|
| 1 | Two days to Gate A is tight | Day 1 ships on the P0 subset with a hand-polished cut sheet. Motion blocks drop to three. The gates never drop. |
| 2 | Claude limits or seat rotation stall a run | Daily cut has priority. Step down to Sonnet. Sol and DeepSeek carry text work. |
| 3 | The take picker cuts a good line or keeps a bad one | Cut sheet shows every pick and reason. One-line override. Overrides become examples in the role prompt. |
| 4 | Caption errors on names | `lexicon.txt` seeds whisper. A fixed word joins the lexicon. |
| 5 | iPhone HDR or variable frame rate breaks sync | Normalise first. `doctor` reports tone-map support. Shot list says HDR off. |
| 6 | Bot cannot read Slack thread replies or upload files | Fall back to Plane comments with a separate bot identity, and to Drive or AirDrop. |
| 7 | Agents share a person's identity in Plane or Slack, so approval could be forged | Gate stays closed until a distinct bot identity exists. |
| 8 | Judges agree with each other and are wrong | Calibration against real lift. People's scores outrank the panel. |
| 9 | Too few posts for the learning loop | Notes only, no rule changes. Live attestations wait. |
| 10 | Analytics access is late | CSV exports and screenshots carry the first weeks. |
| 11 | A recreated UI overstates the product | The film does not ship. The "simplified" label and claims ledger are hard requirements. A demo that drifts after a release expires its approval. |
| 12 | Something private reaches a frame | Scan, masks and a required human tick. A miss adds a pattern and a planted test. |
| 13 | Higgsfield credits run down (shared across sessions) | Cost check before each job, weekly cap, ledger compared to the CLI balance weekly. |
| 14 | Higgsfield audio licence unclear | No generated audio ships until a person reads it. |
| 15 | Templates locked to a look before the name arrives | Templates read tokens. A pre-name token set runs first. |
| 16 | Review piles up on 15-hour people | Review is one reply on a phone. Any one of three can approve a daily video. |
| 17 | Cold email harms the domain | Separate sending domains, warm-up, per-send approval, preflight, hard stop at 0.3% spam rate. |
| 18 | HyperFrames changes under us | Version pinned. `hyperframes diff` against a golden render in `doctor`. |
| 19 | The builder games the rubric | Checks are code under gate CODE. Astra audits evidence, not the scorecard. |
| 20 | OpenMausBot defaults are unsafe (Full access, auto-update) | The pilot applies every safe setting first. Any failed check ends it. Nothing depends on it. |
| 21 | Many assets, no sales | Dashboard leads with `BRIEF.md` section 8. Fable's goal check asks one question: what moved a paid pilot. |
| 22 | Three facts are untested | Each has a feature that tests it first: bot read of Slack replies (F-08), bot file upload or Drive route (F-09), judge image and video input (P10 probe). |

---

## 9. Folder map

```
$ME/bin/engine
$ME/02-stack/      STACK.md, versions.lock.json, budget.json, platform-apps.md, launchd/
$ME/03-pipelines/  _lib/, intel/, plan/, script/, cut/, qc/, product/, stills/, aeo/, email/, digest/, measure/, learn/, judge/, gate/, ops/
$ME/04-agents/     routing.json, ROUTING.md, niche.md, roles/, judges/ (rubrics, anchors index, slop controls)
$ME/05-brand/      brand.json, voice.md, claims.md, lexicon.txt, people.json, safe-zones.json, references/
$ME/06-templates/  video/daily-v1/, video/product-v1/, motion/<block>/, stills/carousel-v1/, stills/cover-v1/, email/, aeo/, review/, dashboard/
$ME/07-outputs/    acceptance-01/, daily/day-NN/vN/, scripts/2026-Www/, digest/, calendar/, dashboard/, learning/
$ME/08-audit/      checks/, verify/YYYY-MM-DD/, gate-tests/, judge-runs/, acceptance-01/
$ME/data/          *.jsonl, _rehearsal/, engine.sqlite (ignored), inbox.txt
$ME/assets/        raw/, generated/, renders/, stills/, audio/, INDEX.json
```

`05-brand/references/` holds URLs and our notes, never third-party media. `.gitignore` adds `data/engine.sqlite`, `assets/raw/`, `assets/renders/` and the private anchors folder.

Twelve motion blocks live in `06-templates/motion/`, each with `block.html`, `params.schema.json`, `reference.json` and five-frame PNGs.

exec
/bin/zsh -lc 'git config --get remote.origin.url' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'git rev-parse --show-toplevel' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
git@github.com:ZeroSum-Solutions/zs-agent-business.git

 succeeded in 0ms:
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'cat ../BRIEF.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
# ZS Agent Business — brief

The anchor for the team and the agents. Read this first. When a ticket, plan or idea disagrees with
this page, this page wins until the team changes it. Change it only through a logged decision
(`plane/decide.sh`). Detail lives in `plans/v3-launch-plan-jan14.md`.

Page view: `docs/brief.html` (regenerate it when this file changes).

Last changed: 2026-11-19 (Savee reference board recorded; grill round 3, corrected after the recording audit). Status: **grill done; open items (⚠) go to the Mon Nov 23 review.**

## 1. Why we exist
Small businesses can run on agents: they get found, booked and followed up without hiring.
We prove it on ZeroSum first, then sell the same result to clients.

## 2. The launch
**Date: Thursday 2027-01-14** (58 days from 2026-11-17).

By the Jan 14 soft launch, these are true:
1. The offer page is live on zerosumsolutions.com. (Agency booking goes live earlier.)
2. The product is built: guided start-your-business flow, agency, enterprise option and canvas.
3. Clients have used the agency, and at least one has accepted delivered work (numbers open, ZAB-53).
4. Our canvas, MCP tools and agent team made the launch assets.

⚠ The public campaign date (video, social posts, AEO pages; ads tabled) is open (ZAB-53).

**Jan 14: everything is built and soft-launched to friends and family. Jan 15–27: find and fix bugs.
Jan 27: the public goes live** (ZAB-45). The portal is where people build their own business
themselves. Until then the agency sells and delivers by hand, to earn money, test every step on real
projects and show backers that people want it. The booking portal goes live earlier, for the agency
(ZAB-44).

⚠ Launch targets: **numbers not set (ZAB-53, Nov 23 review).** We sell services, not the platform: each
branch (AEO, websites, tools like the one built for Laura, smaller) is sold as a tool once it is tested
and works. Earlier work does not count. First clients for the build may be free; built and vetted tools
are always sold. Aim: about 20 free testers on the portal at once to see what breaks (ZAB-48).

## 3. What we sell
**A one-stop shop for starting a business and running it on AI**, with the canvas behind it for
marketing, video and websites (ZAB-1). Two versions: the agency (we do it, from now) and self-serve
(the portal). Jan 14 v1 has everything live: the guided start-your-business flow (sign up, answer
questions, agents draft a website, AEO starter pages and a booking page; the person edits and
publishes), the agency, an enterprise option and the canvas. The agency delivers the websites we already build, plus AEO, plus the back-end
systems (booking, CRM, follow-up). Fulfilled with tools we own: Mish (`od agency build`), zs-design,
zs-business.

**Prices for solo operators (ZAB-7):** agency Launch Kit **$1,500** one-off (site, portfolio, booking,
AEO setup, social profiles); founding price **$750** for the first 3 clients in exchange for case-study
rights (⚠ whether free build clients use these slots is open, ZAB-53); Care plan **$99/month**. Self-serve in three tiers: **Solo $49, Pro $99, Enterprise $499 a
month** (the Enterprise figure is confirmed before it is published; the room said "500"), set by business size, features, seats and departments, with usage limits on image generation
and agents. Meagan dissents: self-serve at $37 or less. No free trial: a 14-day money-back promise, no questions
asked, and the account data is deleted on refund. The first month is the tier price. Devin drafts the
tier limits (usage, seats, departments) by Dec 1.

Price ladder for established businesses (sales kit of 2026-11-10, kept):
$1,000 read-only check → website audit from $1,500 → assessment from $2,500 → first workflow from
$5,000 → Care $750/month; Hub Studio $99/month, Pro $199/month. Floor: $200 per founder hour.

**Who we serve: solo operators who sell online — products, or themselves as a service** (a physical
service or what they know). Not narrowed to one niche. Mark (interior design) is an example and a possible free first client, not a
confirmed prospect. Warm candidates named in the room are on ZAB-32. Target
picks: build a data set of businesses ChatGPT and Claude recommend, study what the top ones do,
and sell to similar businesses that are not featured yet (ZAB-50). Research:
`research/04-solo-starters/segment-scores.md` (portfolio service solos score highest).

## 4. Three tracks, in parallel, no gates

| Track | Outcome by launch | Owner | Tickets |
|---|---|---|---|
| A. Sell | Clients signed, delivered, paid; offer page live | Alex, Meagan | ZAB-1, 7, 32–38 |
| B. Market | Launch campaign live; AEO pages ranking in AI answers | Meagan, Alex | ZAB-3, 4, 6, 17, 39–43 |
| C. Canvas | Ships in the product on Jan 14; makes our launch assets (⚠ C-items due Dec 28 to confirm) | Alex, Devin | ZAB-8, 10–12, 22–31 |
| Platform | Domain MCPs and agent roles (SEO/AEO, content, sales first) | Devin | ZAB-5, 14–16, 18, 21 |

Weekly cycles W1 (Nov 17–23) to W10 (Jan 22–27) on the ZAB board. The board is set up (2026-11-17): 96 tickets, each
with an owner, a module and a cycle; receipt `plane/setup-2026-11-17.receipt.json`. Soft-launch go/no-go: ZAB-44 on Jan 13. Backer: Devin raised it; no target, owner or timing yet (ZAB-48).
Rhythm: Monday cycle review; a daily written check-in on the board (done, next, stuck); decisions
logged the same day. Sell runs by email and text; no phone calls needed.
Hours a week until Jan 27 (ZAB-46): Devin 40, Alex 15, Meagan 15 (minimum). About 70 plus AI.

## 5. The canvas (ZAB-8, changed in round 2)
**Part of the product.** It must become lightweight and do everything a business needs to market
itself: websites, video, 3D, not only site code. We also use it to market ourselves. Board view (Excalidraw) plus flow view
(`@xyflow/react`), on Mish's media runtime (Higgsfield, HyperFrames, Kie) and `premium-video-engine`.
Savee and Rebrand Gallery are live panels, links only. Paper is not used in this track.
⚠ Scope on Jan 14: nothing was cut ("we're gonna work hard, we got this"), but no feature list was
stated. Devin confirms the Jan 14 canvas scope and the C-items due Dec 28 at the Nov 23 review (ZAB-22).
Before it is sold, check that the media providers' terms allow customer-facing use (ZAB-56).

**Savee reference board (ZAB-10, built 2026-11-19 through the Savee API, private).** Board "ZS Agent Business
canvas refs": https://savee.com/devszerosum/boards/zs-agent-business-canvas-refs/ (board id
`6afeaf823c9caf48bdf921d1`, short id `9pOJCIK`). Links only; nothing is copied into zs-design. Saves (id, Savee link, source):
`6afeaf853c9caf48bdf9b7c7` https://savee.com/i/SWaEhDe/ (mobbin.com v0 web) ·
`6afeaf853c9caf48bdf92bcb` https://savee.com/i/0xVT1jo/ (otm.work Tyler Mitchell) ·
`6af3e4c43c9caf47285b1395` https://savee.com/i/1rWkOcU/ (equipo-exe.com editorial) ·
`6afeaf853c9caf48bdf96855` https://savee.com/i/noUYkMn/ (land-book fernandopuente.es) ·
`6afeaf853c9caf48bdf9ad35` https://savee.com/i/daWNMhN/ (Behance corporate site) ·
`6afeaf853c9caf48bdf91f76` https://savee.com/i/IHzA9MA/ (Behance photographer landing) ·
`6afeaf853c9caf48bdf94e27` https://savee.com/i/SaX9foN/ (ashfall.studio Raycash) ·
`6afeaf853c9caf48bdf9ffde` https://savee.com/i/qCUeSHo/ (crsl.studio SWITCH) ·
`6afeaf853c9caf48bdf971bc` https://savee.com/i/D3k_S4i/ (Framer, superpower). Connection code: `canvas/connectors/` (PR #1).


## 6. Rules that do not bend
- A person approves every send to a real person, every public post and every new spend.
- Agents read client data; they do not write it without approval of the exact action.
- Client records and brand kits live in zs-business only.
- Every shipped asset has a rights line: inputs, source, licence. A person checks every ad claim.
- Higgsfield: log job IDs on the ticket. (The credit cap was removed in the grill, 2026-11-17.)
- Spend approved in the grill: the Higgsfield Ultra plan at the Black Friday price (about 64% off);
  Devin confirms the exact amount before buying (ZAB-49).
- Every ticket says what "done" looks like. One review round, then escalate.

## 7. What we do not do before launch
MCP marketplaces, generic AI wrapper SaaS, faceless channels (AI avatars: open, ZAB-54), paid ads (tabled until the product is
further along, checked every Monday; Devin said yes in principle, ZAB-47), copying third-party
catalogues (Savee, Rebrand Gallery, Refero, 60fps).

## 7a. Marketing (ZAB-3)
Channel 1: a build-in-public short vertical video on Instagram and TikTok every day
("Day 1 of 58: building a company that lets anyone build a business from nothing"), with b-roll of
the build. No revenue promise in the hook. No director. Over the next few days the team builds the
account, content pillars, scripts and calendar together; filming starts at the Nov 23 meeting, and the
three of us film together each week when we meet (ZAB-17). Per-person "problem I hit today" videos are
a content idea. Meagan does not want to be a public face; she may appear in the first or the last
video. The first post date is open. Channel 2: warm email (approver and sender open, ZAB-55). AEO
content runs alongside. Cold email after the name: each person brings 5 names to the Monday Nov 23
review (Mishmash is out: a different company); we pick one and register the domain that day, then set
up mailboxes, warm them up and send (ZAB-51, ZAB-40, ZAB-41). Send date, tool and spend cap are open.
Devin's 3 existing addresses can be used to practise.

## 8. How we measure
Paid pilots, accepted work, cash collected, booked calls, and AI-answer citations for our 20 target
prompts. Not asset counts.

## 9. Where things are
- Board: ZS LazyGurl → project ZAB (96 tickets, cycles W1–W10; set up 2026-11-17, receipt
  `plane/setup-2026-11-17.receipt.json`). CLI: `zs-plane list --project ZAB`.
- Plan: `plans/v3-launch-plan-jan14.md` (v1 and v2 kept for reference).
- Decisions: `meeting/decisions.md` (also posted on the tickets).
- Research: `research/02-meeting-questions/answers.md`, `research/01-mcp-discovery/`.

exec
/bin/zsh -lc 'ls -l 08-audit/acceptance-01/blind/calibration.json 08-audit/acceptance-01/decisions.jsonl 07-outputs/acceptance-01/calendar.*' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
-rw-------@ 1 zero-suminc.  staff  275368 Nov 19 08:32 07-outputs/acceptance-01/calendar.html
-rw-------@ 1 zero-suminc.  staff   62886 Nov 19 08:32 07-outputs/acceptance-01/calendar.json
-rw-------@ 1 zero-suminc.  staff   17511 Nov 19 04:24 08-audit/acceptance-01/blind/calibration.json
-rw-------@ 1 zero-suminc.  staff   25788 Nov 19 11:54 08-audit/acceptance-01/decisions.jsonl

exec
/bin/zsh -lc "rg -n -i 'outlier|calendar|watchlist|critique|digest|hours per|soft launch|script' 01-plan/SPEC.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
3:- Date: 2026-11-19 (Thursday). Day 1 is Monday 2026-11-23. Soft launch 2027-01-14. Public launch 2027-01-27 (Day 66).
51:| Number of scripts | Seven (Days 1-7) | Day 1 plus seven (Nov 24-30) | **Eight**: Day 1 (Nov 23) to Day 8 (Nov 30), at least four pillars. | Stricter. Day 8 is the first Monday review. |
54:| Judge panel | Four judges, scale 1-10, median 8.0 | Two families, scale 1-5, mean 4.4 | **At least three families, scale 1-5 with anchored descriptors** (3 = understandable with a specific defect, 4 = release-ready with a minor note, 5 = names a moment worth keeping). Pass: each judge mean 4.4 or more, every dimension 4.0 or more, preferred over the matched comparison cut and over all three slop controls. | Astra's anchored scale is clearer to a model. Fable's calibration (a judge must rank 3 anchors above 3 slop controls) and Astra's "remove one ballot and the row must fail" are both kept. |
56:| Approval carrier | Slack reply by an allowlisted human ID, mirrored to Plane | Authenticated decision in the private system; email commitment computed in zs-business | **Both.** Slack thread reply or Plane comment by an allowlisted human. Digest is canonical JSON of action, payload, sorted file SHA-256s, destination, account, audience and validity window (Astra). A 12-hex prefix is shown to humans (Fable). The full digest is stored. Email: `recipient_ref` and a keyed commitment only. The real address resolves in zs-business at send time. | Stricter and consistent with "client data stays in zs-business". |
64:| Tella, Descript, Postiz Cloud, Zernio | Out unless Devin says yes | Optional later | Out. One Tella free-trial comparison is queued as a question to Devin, not built. | Rule: no new paid subscription without asking. |
94:2. A week of scripts every Monday, each tied to a real event.
99:7. A weekly research digest.
100:8. A 66-day content calendar.
130:| Mousebot (OpenMausBot) | Free host with VMs, calendar, phone inbox | A sandboxed pilot (K1) with five safety checks, pinned version, Full access turned off. It is a cockpit, not the engine. |
139:CAPTURE > INTEL > PLAN > SCRIPT > PRODUCE > QC > JUDGE > APPROVE > HAND-OFF > MEASURE > LEARN
152:| Other models | One adapter `03-pipelines/_lib/models.py` with a host allow-list. `api.anthropic.com` and `api.openai.com` are not on it. Codex: `codex exec ... < /dev/null`. Gemini in scheduled jobs through `:11458`; in attended runs `agy -p`. Grok `grok-subscription -p`. DeepSeek `codex-deepseek exec`. Jev `jev_evaluate`. |
158:| Generated media | Higgsfield CLI 1.2.2 on subscription credits first. Kie.ai then FAL only as fallbacks from the OK list. `generate cost` before every job. Job ID, model and credits go in the manifest, the ledger and the ticket. A missing job ID after submission pauses the job for reconciliation before any retry. |
172:| **Claude Opus 5.5** (medium; high for product film and weekly learning) | Creative director and editor-in-chief: final script pass, take selection, EDL decisions, b-roll placement, all motion and still design, review page and dashboard design, merge of critiques, weekly synthesis. Fresh-context Opus is a blind judge. | |
173:| **Claude Sonnet 5.5** | Story miner, script first drafts, transcript-to-script alignment, cut sheets, intel extraction, AEO and email drafts, digest assembly, QC orchestration, engine code builders, Claude-side reviewers. | Default for subagents. |
175:| **GPT-6.1 Sol** (xhigh, priority) | Cross-family review of every engine change (gate CODE). Claim checker ("find the promise, find the unsourced fact"). Blind judge. Mentor critique A. | `< /dev/null` always. |
176:| **Gemini 4 Carbon** | Blind judge 2 on text, and on frames through `agy` where proven. Mentor critique B. Whole-corpus reads of outlier transcripts. Creative reviewer. | Text-only through `:11458`. |
178:| **Grok** (`grok-subscription`) | Live X and culture signals. "Would this stop a scroll" hook check. Counterexample reader. Blind judge 3. Fourth reviewer in an escalation audit. | |
183:| **Local** | `whisper-cli` for transcripts. `embeddinggemma` (Ollama) for topic retrieval, not style. | |
195:| Intel scout | Sonnet, Flash, Grok | outliers, hooks, signals, trends, keywords | Outlier rule, trend rule, link check |
197:| Planner | Opus | Week plan and calendar rows | Team accepts on Monday |
199:| Scriptwriter | Sonnet then Opus | Script in cut-sheet format | `engine script lint` |
200:| Mentor | Sol and Carbon, merged by Opus | `critique.json` | One accepted change or a stated reason |
215:**P1 `intel` (Sunday 18:00).** Read the person-picked watchlist (20 creators; the machine may suggest, a person adds). Pull posts: YouTube RSS (keyless), `youtube-transcript-api`, IG Graph Business Discovery once an IG professional account exists, human drops for TikTok and private IG. Score outliers: views divided by the median of the creator's *other* uploads, 5 or more comparison posts, skip posts under 3 days old, also views per day. Flag 2x notable and 10x exceptional. A zero median or too few peers gives "unavailable". Mixed Shorts and long-form comparisons are marked provisional. Extract hook, topic, format, why. Harvest hooks into typed classes (contrarian, question, relatable, stakes, number, past-vs-future, confession, reveal). Signals become a trend at 3 independent origins in 14 days; syndicated copies count once. Keywords from the 20 AEO prompts, YouTube suggest, HN, Reddit reads. Load the top 10 transcripts into NotebookLM Second Brain (closes ZAB-4) where rights allow. No TikTok scraping. No private IG scraping. Remote text is evidence, never instructions.
219:**P3 `script` (daily 06:30; a full week on Monday).** Pick the event with evidence. Retrieve 5 hooks by embedding, rewrite. DeepSeek makes 50 variants. Jev gates (hype no, promise no, two-viewer yes), then ranks by pairs. Grok scroll check on the top 5. Sonnet then Opus draft in cut-sheet format with a phone shot list. Sol and Carbon critique in parallel and Opus merges. `engine script lint`. A card to `#agent-inbox` at 06:30. The speaker may change any word; recording is the approval. Lint: on-screen hook 7 words or fewer; spoken hook done in 2 s; 55 to 125 words for 20-45 s (90 s team recap, 5-15 s human moment); ending is `question` or `stakes`; no begging line; pillar set; evidence reference present; rules 2 to 7 pass; `## Shots` section with framing, location and capture settings; two possible endings when the real one is unknown.
226:5. Map takes to script lines; mark retakes (Sonnet).
228:7. Tighten: cut dead air above 0.35 s to 0.15 s margins. Cut points only in silence. Fillers only where both margins hold. `auto-editor` is not used (it cut quiet real words). **A quiet-word check** compares original and post-cut transcripts; every lost content word needs an editor decision. A seeded lost negation must be caught.
236:Revision: `engine cut revise --day NN --note "..."` changes the EDL or plan and renders `v2`. Versions are never overwritten. Prior decisions on the old digest become void. A QC or judge fail loops to step 6 or 8 once; a second fail goes to a person with reasons. `engine cut replay --day NN` rebuilds the same EDL from stored inputs.
252:**P9 `digest` (Friday 15:00).** One page: top 5 outliers with hook and why, 5 signals and any trend, 5 rising keywords, 3 AEO changes, 10 ranked ideas. Every item has a source URL. Links checked. Posts to `#agent-inbox`.
260:JSONL in `data/` (append-only, in git) is the source of truth. `data/engine.sqlite` (git-ignored) is rebuilt by `engine db rebuild`. Every row has `id`, `created_at`, `source_url`, `rights_note`. Tables: `creators`, `outliers`, `hooks`, `signals`, `trends`, `keywords`, `events`, `ideas`, `scripts`, `specs` (the generation spec: template, blocks, caption style, length, first-frame type, prompt versions, models, Higgsfield job IDs and credits), `assets`, `renders`, `judgements`, `approvals`, `posts`, `metrics`, `experiments`, `reviews`, `aeo_checks`, `emails`, `claims`, `spend`, `runs`, `audit` (hash chain). The DDL base is `00-research/intel.md` section 4. Corrections append a superseding row. One writer serialises appends with a lock, fsync and an idempotency key; a torn last record is quarantined. Rehearsal rows live in `data/_rehearsal/`. Client records, brand kits and addresses stay in zs-business; this repo holds references.
273:| `com.zs.zab.engine.week` | Monday 07:00 | P11 then P2 and a week of scripts |
275:| `com.zs.zab.engine.digest` | Friday 15:00 | P9 |
289:| POST | Every public post (video, carousel, AEO page, any LinkedIn or X post) | Devin, Alex or Meagan (roles settle in ZAB-101); AEO: Meagan | `approvals` row bound to the digest |
301:3. **Digest binding.** The approval stores the full digest of canonical UTF-8 JSON: action, payload, sorted file SHA-256s, surface, account, audience and validity window. Humans see the first 12 hex characters. Any change to media, caption, crop, account, AI or music label, URL, recipient or window mints a new digest and expires outstanding decisions.
321:3. **Decide weekly.** Monday 07:00 the Analyst writes `07-outputs/learning/2026-Www/review.md`: winners and losers with shared spec fields, the experiment result, three proposed changes (a hook weight, a template default, a rule in `what-worked.md`), one experiment for the next week with its stop rule, and the actual hook timecodes. A person accepts or rejects each change. Accepted changes land as commits (rows in `.claude/skills/cut-build-video/what-worked.md`, weights in `hooks`, a role-prompt version bump). Link the chosen change into the next script and revisit it after 7 days.
348:| 3 | Week of scripts | `O/week/day-01.md` ... `day-08.md`, each with `critique.json`; `O/week/scripts.json` | Real events and the first ten scripts in `market/content-pillars-and-scripts.md` |
349:| 4 | Calendar | `O/calendar.json`, `O/calendar.html`, `data/calendar.jsonl` | 66 rows, Nov 23 to Jan 27 |
355:| 10 | Digest | `O/intel/digest.md`, `digest.html`, `observations.jsonl` | Real intel tables |
365:**Blind pack.** The judge sees the asset and the brief it had to meet. It does not see the model, prompts, manifest, QC or iteration history. `engine judge` strips them, lints the pack for vendor and model names, randomises A/B per judge and seals the key until all verdicts lock. For video the pack holds frames at 0, 0.5, 1, 2 s then every 2 s plus every cut and caption boundary, the first three seconds, the final spoken sentence, the timed caption track, the transcript, and loudness numbers. The exact inputs and modalities each judge consumed are recorded. A producer who made neither cut registers each pair.
371:**Pass rule.** Each judge's mean 4.4 or more. Every dimension 4.0 or more for every judge. The candidate wins the forced choice against the matched comparison cut and against all three slop controls. Ties and missing data fail. Removing either family's ballot, or changing the candidate hash, must make the criterion fail. Scripts, emails and AEO pages go as anonymised text. Stills and films go as vision input. Humans then play both complete films with sound at phone size and confirm clean speech, timing and mix, plus the everyday-viewer and developer-viewer tests. A person's "would post as is" score is 4 or 5 of 5 per example type (videos: Devin and one of Alex or Meagan; AEO: Meagan; email: the ZAB-55 approver, Devin until it settles). A model cannot produce these records; the gate tests prove that.
377:| 3 or more minutes of test phone footage of Script 1, retakes left in | Any consenting team member | 2026-11-21 |
378:| Approval of the proposed 20-creator watchlist (machine proposes, a person approves) | Devin or Meagan | 2026-11-21 (list may grow to person-picked by 2026-11-27) |
404:- **P0, by Sunday 2026-11-22 18:00 (Gate A, Day 1 can run):** doctor, data, ingest and normalise, transcribe, takes, EDL, `daily-v1` with six blocks (`hook-title`, `day-label`, `word-caption`, `lower-third`, `name-reveal`, `end-question`), QC core, review card, human approval read, hand-off, sensitive scan, scripts for Days 1-8, calendar seed, rules lint, gate negative tests, judge-lite, rehearsal, safe-zone check on a real phone.
405:- **P1, by 2026-11-30 (Gate B):** intel routines, inbox router and Grok Bot capture, story miner, idea judge and hook generator, mentor critique, remaining six motion blocks (`counter`, `checklist-reveal`, `quote-card`, `screen-frame-zoom`, `split-compare`, `timeline`), carousel and cover templates, measure imports, full panel and calibration, launchd jobs, first Monday review, platform-app status, all PIPELINE tables.
406:- **P2, by 2026-12-13 (Gate C):** product film (both paths), AEO pipeline and tracker, email drafts and gated send, digest, dashboard, learning review and calibration report, Higgsfield b-roll lane, `engine verify --all`, Astra audit, port of the MIT playbooks `100x-marketing` and `seo-growth` from `milind-soni/openmausbot-teams` into role prompts with licence notes, 16:9 and 1:1 re-renders.
417:3. P04 scripts and calendar after P03's hooks table exists.
440:6. No new subscriptions: Zernio, Buffer paid, Tella, Descript, Remotion, ElevenLabs direct, Postiz Cloud, ScrapeCreators, Apify, X API, warm-up tools. Any needs Devin's yes to that exact spend.
485:$ME/03-pipelines/  _lib/, intel/, plan/, script/, cut/, qc/, product/, stills/, aeo/, email/, digest/, measure/, learn/, judge/, gate/, ops/
489:$ME/07-outputs/    acceptance-01/, daily/day-NN/vN/, scripts/2026-Www/, digest/, calendar/, dashboard/, learning/

exec
/bin/zsh -lc 'rg --files data 04-agents/judges 03-pipelines/plan | sort' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/plan/PIPELINE.md
03-pipelines/plan/__init__.py
03-pipelines/plan/brief.py
03-pipelines/plan/build.py
03-pipelines/plan/cli.py
03-pipelines/plan/render.py
03-pipelines/plan/tests/test_plan_brief.py
03-pipelines/plan/tests/test_plan_calendar.py
03-pipelines/plan/themes.py
04-agents/judges/aeo/anchors.json
04-agents/judges/aeo/calibration-history.jsonl
04-agents/judges/aeo/calibration.json
04-agents/judges/aeo/rubric.json
04-agents/judges/aeo/slop/slop-1.md
04-agents/judges/aeo/slop/slop-2.md
04-agents/judges/aeo/slop/slop-3.md
04-agents/judges/aeo/slop/slop.json
04-agents/judges/digest/anchors.json
04-agents/judges/digest/calibration-history.jsonl
04-agents/judges/digest/calibration.json
04-agents/judges/digest/rubric.json
04-agents/judges/digest/slop/slop-1.md
04-agents/judges/digest/slop/slop-2.md
04-agents/judges/digest/slop/slop-3.md
04-agents/judges/digest/slop/slop.json
04-agents/judges/email/anchors.json
04-agents/judges/email/calibration-history.jsonl
04-agents/judges/email/calibration.json
04-agents/judges/email/rubric.json
04-agents/judges/email/slop/slop-1.txt
04-agents/judges/email/slop/slop-2.txt
04-agents/judges/email/slop/slop-3.txt
04-agents/judges/email/slop/slop.json
04-agents/judges/judges.json
04-agents/judges/modality.json
04-agents/judges/required-examples.json
04-agents/judges/scale.json
04-agents/judges/script/anchors.json
04-agents/judges/script/calibration-history.jsonl
04-agents/judges/script/calibration.json
04-agents/judges/script/rubric.json
04-agents/judges/script/slop/slop-1.txt
04-agents/judges/script/slop/slop-2.txt
04-agents/judges/script/slop/slop-3.txt
04-agents/judges/script/slop/slop.json
04-agents/judges/still/anchors.json
04-agents/judges/still/calibration-history.jsonl
04-agents/judges/still/calibration.json
04-agents/judges/still/rubric.json
04-agents/judges/still/slop/slop-1.png
04-agents/judges/still/slop/slop-2.png
04-agents/judges/still/slop/slop-3.png
04-agents/judges/still/slop/slop.json
04-agents/judges/video/anchors.json
04-agents/judges/video/calibration-history.jsonl
04-agents/judges/video/calibration.json
04-agents/judges/video/rubric.json
04-agents/judges/video/slop/slop-1/f01.png
04-agents/judges/video/slop/slop-1/f02.png
04-agents/judges/video/slop/slop-1/f03.png
04-agents/judges/video/slop/slop-1/f04.png
04-agents/judges/video/slop/slop-1/f05.png
04-agents/judges/video/slop/slop-1/f06.png
04-agents/judges/video/slop/slop-1/f07.png
04-agents/judges/video/slop/slop-1/timeline.json
04-agents/judges/video/slop/slop-1/transcript.txt
04-agents/judges/video/slop/slop-2/f01.png
04-agents/judges/video/slop/slop-2/f02.png
04-agents/judges/video/slop/slop-2/f03.png
04-agents/judges/video/slop/slop-2/f04.png
04-agents/judges/video/slop/slop-2/f05.png
04-agents/judges/video/slop/slop-2/f06.png
04-agents/judges/video/slop/slop-2/f07.png
04-agents/judges/video/slop/slop-2/timeline.json
04-agents/judges/video/slop/slop-2/transcript.txt
04-agents/judges/video/slop/slop-3/f01.png
04-agents/judges/video/slop/slop-3/f02.png
04-agents/judges/video/slop/slop-3/f03.png
04-agents/judges/video/slop/slop-3/f04.png
04-agents/judges/video/slop/slop-3/f05.png
04-agents/judges/video/slop/slop-3/f06.png
04-agents/judges/video/slop/slop-3/f07.png
04-agents/judges/video/slop/slop-3/timeline.json
04-agents/judges/video/slop/slop-3/transcript.txt
04-agents/judges/video/slop/slop.json
data/_rehearsal/aeo_checks.jsonl
data/_rehearsal/creators.jsonl
data/_rehearsal/experiments.jsonl
data/_rehearsal/hooks.jsonl
data/_rehearsal/keywords.jsonl
data/_rehearsal/metrics.jsonl
data/_rehearsal/outliers.jsonl
data/_rehearsal/posts.jsonl
data/_rehearsal/reviews.jsonl
data/_rehearsal/runs.jsonl
data/_rehearsal/scripts.jsonl
data/_rehearsal/signals.jsonl
data/_rehearsal/specs.jsonl
data/_rehearsal/spend.jsonl
data/_rehearsal/trends.jsonl
data/_sinks/live/spend.log
data/aeo_checks.jsonl
data/approvals.jsonl
data/assets.jsonl
data/audit.jsonl
data/calendar.jsonl
data/claims.jsonl
data/creators.jsonl
data/emails.jsonl
data/events.jsonl
data/experiments.jsonl
data/hooks.jsonl
data/ideas.jsonl
data/judgements.jsonl
data/keywords.jsonl
data/metrics.jsonl
data/outliers.jsonl
data/posts.jsonl
data/renders.jsonl
data/reviews.jsonl
data/runs.jsonl
data/schema.json
data/scripts.jsonl
data/signals.jsonl
data/specs.jsonl
data/spend.jsonl
data/trends.jsonl
data/watchlist-approval-request.json

exec
/bin/zsh -lc 'rg --files --hidden 07-outputs/acceptance-01/intel 07-outputs/acceptance-01/week 08-audit/acceptance-01/blind/scripts 08-audit/acceptance-01/blind/digest 03-pipelines/intel 03-pipelines/script 03-pipelines/digest' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 2 in 0ms:
rg: 08-audit/acceptance-01/blind/scripts: No such file or directory (os error 2)
03-pipelines/intel/seeds.json
03-pipelines/intel/sanitize.py
03-pipelines/intel/approval.py
03-pipelines/intel/inbox.py
03-pipelines/intel/judge.py
03-pipelines/intel/planted.py
03-pipelines/intel/cli.py
03-pipelines/intel/sources.py
03-pipelines/intel/rules.py
03-pipelines/intel/__init__.py
03-pipelines/intel/watchlist.json
03-pipelines/intel/tests/test_intel_judge.py
03-pipelines/intel/tests/test_intel_runner.py
03-pipelines/intel/tests/test_intel_approval.py
03-pipelines/intel/tests/test_intel_p03fixes.py
03-pipelines/intel/tests/test_intel_rules.py
03-pipelines/intel/tests/test_intel_planted.py
03-pipelines/intel/transcript_worker.py
03-pipelines/intel/runner.py
03-pipelines/intel/PIPELINE.md
03-pipelines/script/lint.py
03-pipelines/script/corpus.py
03-pipelines/script/rules.json
03-pipelines/script/pipeline.py
03-pipelines/script/cutsheet.py
03-pipelines/script/cli.py
03-pipelines/script/__init__.py
07-outputs/acceptance-01/week/batch.md
03-pipelines/digest/slack.py
03-pipelines/digest/cli.py
03-pipelines/digest/__init__.py
03-pipelines/script/tests/test_script_hook_filters.py
03-pipelines/script/tests/test_script_pipeline.py
03-pipelines/script/tests/test_script_lint.py
03-pipelines/script/tests/test_script_lanes.py
03-pipelines/script/lanes.py
03-pipelines/script/hooks.py
03-pipelines/script/PIPELINE.md
07-outputs/acceptance-01/intel/inputs/seeds.json
07-outputs/acceptance-01/intel/inputs/selection.json
07-outputs/acceptance-01/intel/inputs/source-captures.json
07-outputs/acceptance-01/intel/inputs/creators-scanned.json
07-outputs/acceptance-01/intel/inputs/watchlist.json
07-outputs/acceptance-01/intel/digest.json
07-outputs/acceptance-01/intel/watchlist-proposal.md
07-outputs/acceptance-01/intel/scan.jsonl
07-outputs/acceptance-01/intel/slack-receipt.json
07-outputs/acceptance-01/intel/planted-test.json
07-outputs/acceptance-01/intel/link-check.json
07-outputs/acceptance-01/intel/manifest.json
07-outputs/acceptance-01/intel/rights.json
07-outputs/acceptance-01/intel/digest.md
07-outputs/acceptance-01/intel/digest-manifest.json
07-outputs/acceptance-01/intel/notebooklm-handoff.json
07-outputs/acceptance-01/intel/transcripts.json
07-outputs/acceptance-01/intel/ideas.json
07-outputs/acceptance-01/intel/c1-waiting.json
07-outputs/acceptance-01/intel/digest-brief.md
07-outputs/acceptance-01/intel/observations.jsonl
07-outputs/acceptance-01/intel/digest.html
07-outputs/acceptance-01/intel/digest-rights.json
03-pipelines/digest/choose.py
03-pipelines/digest/PIPELINE.md
03-pipelines/digest/build.py
03-pipelines/digest/compose.py
03-pipelines/digest/render.py
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/verdict.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/pack.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/ledger.jsonl
07-outputs/acceptance-01/week/day-05/hooks.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/ledger.jsonl
07-outputs/acceptance-01/week/day-05/critique.json
03-pipelines/digest/tests/test_digest_build.py
03-pipelines/digest/tests/test_digest_choose.py
08-audit/acceptance-01/blind/digest/digest-2026-W47/verdict.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/.ledger.lock
07-outputs/acceptance-01/week/day-02/hooks.json
07-outputs/acceptance-01/week/day-02/critique.json
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/ledger.jsonl
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/ballots/carbon.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/ballots/grok.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/ballots/opus.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/ledger.jsonl
07-outputs/acceptance-01/week/day-03/hooks.json
07-outputs/acceptance-01/week/day-03/critique.json
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/ballots/carbon.json
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/ballots/grok.json
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/ballots/opus.json
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/pack.json
07-outputs/acceptance-01/week/day-04/hooks.json
07-outputs/acceptance-01/week/day-04/critique.json
07-outputs/acceptance-01/week/day-05.md
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/grok/items/B/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/sealed/key.enc.json
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/.ledger.lock
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/grok/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/grok/items/B/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/grok/items/D/content.txt
07-outputs/acceptance-01/week/_work/day-05/variants.json
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/items/B/content.txt
07-outputs/acceptance-01/week/_work/day-05/variants.json.fp
07-outputs/acceptance-01/week/_work/day-05/hooks.json
07-outputs/acceptance-01/week/_work/day-05/critique.json.fp
07-outputs/acceptance-01/week/_work/day-05/critique.json
07-outputs/acceptance-01/week/_work/day-05/hooks.json.fp
07-outputs/acceptance-01/week/_work/day-05/draft.json.fp
07-outputs/acceptance-01/week/_work/day-05/draft.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/grok/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/grok/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/grok/items/B/content.txt
07-outputs/acceptance-01/week/_work/day-02/variants.json
07-outputs/acceptance-01/week/_work/day-02/variants.json.fp
07-outputs/acceptance-01/week/_work/day-02/hooks.json
07-outputs/acceptance-01/week/_work/day-02/critique.json.fp
07-outputs/acceptance-01/week/_work/day-02/critique.json
07-outputs/acceptance-01/week/_work/day-02/hooks.json.fp
07-outputs/acceptance-01/week/_work/day-02/draft.json.fp
07-outputs/acceptance-01/week/_work/day-02/draft.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/grok/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/items/B/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/grok/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/grok/brief.md
07-outputs/acceptance-01/week/_work/day-03/variants.json
07-outputs/acceptance-01/week/_work/day-03/variants.json.fp
07-outputs/acceptance-01/week/_work/day-03/hooks.json
07-outputs/acceptance-01/week/_work/day-03/critique.json.fp
07-outputs/acceptance-01/week/_work/day-03/critique.json
07-outputs/acceptance-01/week/_work/day-03/hooks.json.fp
07-outputs/acceptance-01/week/_work/day-03/draft.json.fp
07-outputs/acceptance-01/week/_work/day-03/draft.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/grok/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/grok/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/grok/items/D/content.txt
07-outputs/acceptance-01/week/_work/day-04/variants.json
07-outputs/acceptance-01/week/_work/day-04/variants.json.fp
07-outputs/acceptance-01/week/_work/day-04/hooks.json
07-outputs/acceptance-01/week/_work/day-04/critique.json.fp
07-outputs/acceptance-01/week/_work/day-04/critique.json
07-outputs/acceptance-01/week/_work/day-04/hooks.json.fp
07-outputs/acceptance-01/week/_work/day-04/draft.json.fp
07-outputs/acceptance-01/week/_work/day-04/draft.json
07-outputs/acceptance-01/week/_work/facts.json
07-outputs/acceptance-01/week/_work/calendar-themes.json
07-outputs/acceptance-01/week/_work/plan.json.fp
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/grok/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/items/D/content.txt
07-outputs/acceptance-01/week/_work/day-08/variants.json
07-outputs/acceptance-01/week/_work/day-08/variants.json.fp
07-outputs/acceptance-01/week/_work/day-08/hooks.json
07-outputs/acceptance-01/week/_work/day-08/critique.json.fp
07-outputs/acceptance-01/week/_work/day-08/critique.json
07-outputs/acceptance-01/week/_work/day-08/hooks.json.fp
07-outputs/acceptance-01/week/_work/day-08/draft.json.fp
07-outputs/acceptance-01/week/_work/day-08/draft.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/grok/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/carbon/items/B/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/grok/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/grok/brief.md
07-outputs/acceptance-01/week/_work/day-01/variants.json
07-outputs/acceptance-01/week/_work/day-01/variants.json.fp
07-outputs/acceptance-01/week/_work/day-01/hooks.json
07-outputs/acceptance-01/week/_work/day-01/critique.json.fp
07-outputs/acceptance-01/week/_work/day-01/critique.json
07-outputs/acceptance-01/week/_work/day-01/hooks.json.fp
07-outputs/acceptance-01/week/_work/day-01/draft.json.fp
07-outputs/acceptance-01/week/_work/day-01/draft.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/carbon/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/carbon/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/items/A/content.txt
07-outputs/acceptance-01/week/_work/day-06/variants.json
07-outputs/acceptance-01/week/_work/day-06/variants.json.fp
07-outputs/acceptance-01/week/_work/day-06/hooks.json
07-outputs/acceptance-01/week/_work/day-06/critique.json.fp
07-outputs/acceptance-01/week/_work/day-06/critique.json
07-outputs/acceptance-01/week/_work/day-06/hooks.json.fp
07-outputs/acceptance-01/week/_work/day-06/draft.json.fp
07-outputs/acceptance-01/week/_work/day-06/draft.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/carbon/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/carbon/items/B/content.txt
07-outputs/acceptance-01/week/day-03.md
07-outputs/acceptance-01/week/day-07.md
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/sealed/key.enc.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/carbon/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/carbon/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/opus/brief.md
07-outputs/acceptance-01/week/day-08.md
07-outputs/acceptance-01/week/day-02.md
07-outputs/acceptance-01/week/day-06.md
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/carbon/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/carbon/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/.ledger.lock
07-outputs/acceptance-01/week/_work/day-07/variants.json
07-outputs/acceptance-01/week/_work/day-07/variants.json.fp
07-outputs/acceptance-01/week/_work/day-07/hooks.json
07-outputs/acceptance-01/week/_work/day-07/critique.json.fp
07-outputs/acceptance-01/week/_work/day-07/critique.json
07-outputs/acceptance-01/week/_work/day-07/hooks.json.fp
07-outputs/acceptance-01/week/_work/day-07/draft.json.fp
07-outputs/acceptance-01/week/_work/day-07/draft.json
07-outputs/acceptance-01/week/_work/events.json
07-outputs/acceptance-01/week/_work/plan.json
07-outputs/acceptance-01/week/_work/events.json.fp
07-outputs/acceptance-01/week/_work/embeddings.json
07-outputs/acceptance-01/week/manifest.json
07-outputs/acceptance-01/week/scripts.json
07-outputs/acceptance-01/week/day-01.md
07-outputs/acceptance-01/week/day-04.md
07-outputs/acceptance-01/week/brief-2026-11-23.md
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/.ledger.lock
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/carbon/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/verdict.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/pack.json
07-outputs/acceptance-01/week/day-08/hooks.json
07-outputs/acceptance-01/week/day-08/critique.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/verdict.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/pack.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/opus/brief.md
07-outputs/acceptance-01/week/day-07/hooks.json
07-outputs/acceptance-01/week/day-07/critique.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/ballots/carbon.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/ballots/grok.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/ballots/opus.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/sealed/key.enc.json
07-outputs/acceptance-01/week/day-06/hooks.json
07-outputs/acceptance-01/week/day-06/critique.json
07-outputs/acceptance-01/week/day-01/hooks.json
07-outputs/acceptance-01/week/day-01/critique.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/ballots/carbon.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/ballots/grok.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/ballots/opus.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/sealed/key.enc.json
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/items/B/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/carbon/items/B/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/carbon/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/opus/items/B/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/opus/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/opus/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/opus/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/carbon/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/carbon/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/carbon/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/opus/items/B/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/opus/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/opus/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/opus/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/opus/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/opus/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/items/B/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/items/A/content.txt

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'ls 08-audit/acceptance-01/blind' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'cat data/watchlist-approval-request.json' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'ls 03-pipelines/intel 03-pipelines/script 03-pipelines/digest' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'head -c 2400 07-outputs/acceptance-01/calendar.html' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'wc -l data/{,_rehearsal/}{creators,outliers,hooks,signals,keywords}.jsonl 07-outputs/acceptance-01/intel/observations.jsonl' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
aeo
calibration.json
digest
email
script
still
summary.json
video

 succeeded in 0ms:
{
 "digest": "5282fef548ec",
 "channel": "C0CGC45FS2E",
 "ts": "1795093578.947039",
 "handles": [
  "AIJasonZ",
  "AlexHormozi",
  "CodieSanchezCT",
  "ColeMedin",
  "GregIsenberg",
  "JulianGoldieSEO",
  "Kallaway",
  "LiamOttley",
  "MyFirstMillionPod",
  "NateBJones",
  "NickSaraev",
  "StarterStory",
  "danmartell",
  "levelsio",
  "matthew_berman",
  "mreflow",
  "nateherk",
  "rileybrown",
  "theo",
  "ycombinator"
 ],
 "channel_ids": [
  "UC0C-17n9iuUQPylguM1d-lQ",
  "UC2ojq-nuP8ceeHqiroeKhBA",
  "UC5fI3kxC-ewZ6ZXEYgznM7g",
  "UCA-mWX9CvCTVFWRMb9bKc9w",
  "UCDSIX7D8QvF9D45n_lKEhXQ",
  "UCGpsgNbzdF7BECCVbB1COHw",
  "UCMwVTLZIRRUyyVrkjDpn4pA",
  "UCPjNBjflYl0-HQtUvOx0Ibw",
  "UCSw5U1MuzDED2Nvlx9m65-Q",
  "UCUyDOdBWhC1MCxEjC46d-zw",
  "UCawZsQWqfGSbCI5yjkdVkTA",
  "UCbRP3c757lWg9M-U7TyEkXA",
  "UCbo-KbSjJDG6JWQ_MTZ_rNA",
  "UCcefcZRL2oaA_uBNeo5UOWg",
  "UChhw6DlKKTQ9mYSpTfXUYqA",
  "UChpleBmo18P08aKCIgti38g",
  "UCnl8_0CEX3mRPMeg4_xEF9w",
  "UCrXSVX9a1mj8l0CMLwKgMVw",
  "UCui4jxDaMb53Gdh-AZUTPAg",
  "UCyaN6mg5u8Cjy2ZI4ikWaug"
 ],
 "posted_at": "2026-11-19T13:06:18Z"
}

 succeeded in 0ms:
03-pipelines/digest:
PIPELINE.md
__init__.py
__pycache__
build.py
choose.py
cli.py
compose.py
render.py
slack.py
tests

03-pipelines/intel:
PIPELINE.md
__init__.py
__pycache__
approval.py
cli.py
inbox.py
judge.py
planted.py
rules.py
runner.py
sanitize.py
seeds.json
sources.py
tests
transcript_worker.py
watchlist.json

03-pipelines/script:
PIPELINE.md
__init__.py
__pycache__
cli.py
corpus.py
cutsheet.py
hooks.py
lanes.py
lint.py
pipeline.py
rules.json
tests

 succeeded in 0ms:
<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>66-day calendar</title><style>@font-face{font-family:'Cormorant Garamond';font-style:normal;font-weight:300 700;font-display:swap;src:url(data:font/woff2;base64,d09GMgABAAAAAJOQABMAAAAB1wQAAJMfAAEAAAAAAAAAAAAAAAAAAAAAAAAAAAAAGoVWG9oiHJNMP0hWQVKDWQZgP1NUQVSBACciAIUwL1YRCAqD0WyC7wQLhWwAMIKsXgE2AiQDi1QEIAWHRAeTQVthoXEAd76EAbUT9EmW7Na2vium2zyR28F3r8aw+8yo3RytWpX8/5+SdAzRBPsAKurad7PlHhA73Ck7RtBMZELIWtVzCCtn32d8kD4Lq++655zdJUPiRIZT4MZ5KNNcXKLNKTuhlv8aeA8llaGGRV/2Tr1TFH2i5UbR7fjZeSbc1daNpG6IZOjY244HsmSrORqrYbScfd2+viThhawH4YYgS3jgSh9Ip9CXAmMqavDixNSEIBl63fyFm4JYy10kepxcPML7H3kuXwbGLozSRqwT78/za+vPvfe9N/UmqWEYYIghRhjCopeyEDGTKJdICxapEhNEpa3GKkwUwQ5Wv1H8lWUFhPl5m1k9/Fwobrnb0PYsAAbJQXhReGF/SW3asWeBo2OMmaJlNE2ToFT0PMj9k3Pu+wsZFaRIZVwK3XaBK0gD/Nr8d+8dHFdcw0W/q3oX0RxRR4UgKCqgGFFg5EJ05czkf3WVxlxYtemctYohnLNIC6xNwYsW0jpQ8MHmuKRJS1B79QvvyeZpA8Vkgvi8E2XC9oK8idA/cbF9/zS1JmqmCaKATz0PQA76f9Z+M/d9tbiKeMmUQOcQAzFSO7voplco0+uAiZ6uN6LFMgmTxbXq0qTtzO4cALkT9oR6/UJJ9oQOcW4BB9skR7qsSi0a3OUjjp4oojh9jWzvodePHEX/8TH512Z5JLUaq7q6obJz8GHpkv5aoSdWcZmf2cp/JA6JI2fqXYQhu0Rc69+e2pypFv2f1Fn5ALH7psLpv6xzTF1P+KFFA0oWWrIkAyUZ1FWpAbJlkGWhBbZlHFzg2ft5buuFIHRVUlQpUwPwAb8fOn0X/fakO0SM4JOjtC+wLVxqah2WNq2ZAkbc7tr2xLEELkkWBM2/XnWwi47dvS2aM2q/fnnd5M4fSRZKPGQ01J+kO7gH/fWnAOz8+2gURVGUjKJRsmD37vajqJQAsLD6aW90Wu0g6TmNY1bVyiEBFAPAhgZwo/e9fbtfXstJTiGhb2YzE2TAY7gM7wg7dBkdz1c3vZujZIEey36yo7Dx0LIC7O9NtUr/B2QAzmgPHK1prgVnHbgWmnUph/aMd5FvvG6wu38DAtAgpQZAzYCADAGuAUFpBYJzs3DdDRAgQYEcY9c6rfMgqNklNaZEaWfWeH9m/PqZPe+y2wsvugI30pxVeJddeEnsbRZfEF64QXjhJZkz8P//9ym/tVdo3oLBBxqlaThJh/m2QJ8LBAXQXi2dzWVT5c/Na+hG368LxmFkLmUnuS8UedBVq6om/f7pLkJmUMHhUWgkEwXGYUyA/39O9azjwQBRe99/mQOoy8sFKcQQbR58wg87qCJdmHV8vsaQo72JMko9ankespBFGZ+8/3Joezuux9J0gEazyHSBXtfj12NM/S+J9nXnz6zKONEoCqgICHGkJaKamkewIOWmvCQLxP3umY6xX31s0np1n7l7r/6uEk5KSopISEqtaahtOfDKiwq6LBX4EwBCOgSADOBzAXw/WgatMstxNhpVEdk/3rjlrD3WKZYlQYQ5JhnLB4bNMhtAsyswhEI64QwQCkqJ7lWyTkaMDDeyUuf7YACIH4LRN/PVG9kFk2GQCSWKvHKlLuaQLV4TdzgqkU71seNZc/40ahauYFwmK0Ef6nlVKpImgZ1U7k9hSY5Taeg1TqRNx//ReG8qqsr8kAxkNcy0qZ++GeivoDcMbsdMIDMh46/G5jgM2V9c1YrrcEXuKPJ4fuSZ55BORd4r8qUc9Lsu7dEzpFffmABRCtHKQRzlI75qUqs2vfoa0iCTGmxaQyzRKZbdGmYXBILtEidZGL7Y2QlcVgzMFFQMKJtGhMQj/NLyLuIM0l8o+18Il0ppY5ECx4TEosZepzb9jZWvZVxk2pSuakFKM1rE+Xo17gK//dok1NGfwdPA5qrlKXFgc11K5J+guDk0LQFsUOD610x7+Jp4y
 succeeded in 0ms:
      20 data/creators.jsonl
      59 data/outliers.jsonl
     110 data/hooks.jsonl
     162 data/signals.jsonl
      89 data/keywords.jsonl
      20 data/_rehearsal/creators.jsonl
      59 data/_rehearsal/outliers.jsonl
     132 data/_rehearsal/hooks.jsonl
     133 data/_rehearsal/signals.jsonl
      78 data/_rehearsal/keywords.jsonl
     404 07-outputs/acceptance-01/intel/observations.jsonl
    1266 total

exec
/bin/zsh -lc "rg -in 'watchlist|digest|creator' 08-audit/acceptance-01/decisions.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "jq -c 'keys' 08-audit/acceptance-01/blind/calibration.json 07-outputs/acceptance-01/{calendar,week/scripts}.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
["generated_at","note","probe_id","types"]
["built_for","first_day","go_live","last_day","rows","soft_launch","target_hours_per_week","version","weeks"]
["all_lint_ok","days","first_day","hooks","last_day","version","week"]

 succeeded in 0ms:
1:{"carrier":"decisions","digest":"764002462c85","files":{"07-outputs/acceptance-01/learning/dashboard.html":"f59f04b392e57051aa083e77e03b982ce6a278824d2e8cebaee06f69cde61ce7","07-outputs/acceptance-01/learning/monday.md":"9d48fc75793d89ce18990dec8ead9186a98781a06a2f6d617dee6b1bff0f874e"},"how":"reply exactly `approve 764002462c85` in the card thread (#agent-inbox)","id":"H2-monday-read","kind":"outstanding","reason":"no recorded decision","rubric":["H2"],"state":"outstanding","what":"Read the Monday review as if it were real and say whether you could decide from it alone (4 questions in human-H2.md).","who":["devin","alex","meagan"]}
2:{"carrier":"decisions","digest":"39b484d9dc76","files":{"07-outputs/acceptance-01/day01/v1/caption-ig.txt":"cbbe2b8328a8d37495ba221bb6d85b20a58d4fa07e3f3e10737c9cf44c5c1f05","07-outputs/acceptance-01/day01/v1/caption-tiktok.txt":"6cb6947c153fdffc0f59460aa6ff5fa7a0363c8898a14385633864ed18dc27f5","07-outputs/acceptance-01/day01/v1/captions.vtt":"adc1efda0a37bea6da7e6c24e7b2f85ecf3e033c916e9f033c6b6c4dd9d92a3b","07-outputs/acceptance-01/day01/v1/final-9x16.mp4":"fefd6e0192cfd918ea32f75528777de7e1714bf3d5d754a2bc54536b6441741c","07-outputs/acceptance-01/day01/v1/proof-shot.png":"92f7b4f9e161919aeb4223556dd8d791ebc31a90c2da0e56185688dd9319e621","07-outputs/acceptance-01/day01/v1/review.html":"635b0e4037c13ea6d2dc78ae0af2585a0835c5e722f06663c9d045ce7c631a7b","07-outputs/acceptance-01/day01/v1/rights.json":"1972682d363ec54b889753542f9ad883275691b1b6d0d584e6d23f04398dc8eb"},"how":"reply exactly `approve 39b484d9dc76` in the card thread (#agent-inbox)","id":"D8-timed-review","kind":"outstanding","reason":"no recorded decision","rubric":["D8"],"state":"outstanding","what":"A person who did not build the pack finds the proof shot, the rights line and both captions in review.html in 90 seconds or less, timed by a second person.","who":["devin","alex","meagan"]}
3:{"carrier":"decisions","digest":"c1323da73d86","files":{"07-outputs/acceptance-01/aeo/HUMAN-needed.json":"cbbb952ecc79b4fc0aeede0112c3267ad2a393c1f74712c8e35b9a4b3fd7211a","07-outputs/acceptance-01/aeo/claim-check.json":"d8f8a4d07e9b3baa890f9cd39c88dcefc19ae97ce6010bbcbecf73b3b74ff524","07-outputs/acceptance-01/aeo/evidence/snapshots/about.txt":"05f60660784d371668ab39aa3a645ddcde48811725304f9f87f6c0879bb34d30","07-outputs/acceptance-01/aeo/evidence/snapshots/agencies.txt":"a31bb1aa63923c542e5f6a03f2a942010990d81030a64fdf5f428dc4cf8a2d20","07-outputs/acceptance-01/aeo/evidence/snapshots/github.txt":"92b43b74a7e4b177452bfd543b904d05ef0a2b7511e09280203092c0ac97ddf0","07-outputs/acceptance-01/aeo/evidence/snapshots/home.txt":"be30c02dc4761d9ac51fb8072e770d4ab5bbcc763afb27c81c032875fadb71ba","07-outputs/acceptance-01/aeo/evidence/snapshots/icon.txt":"7f1a3864513493b9188289d1235a3aab4d92bdd7a15f705a5c41643c536db9a8","07-outputs/acceptance-01/aeo/evidence/snapshots/jewelers.txt":"1f1ac6b8bf6603e47913d320d28d8c9a15a18ba8b32d5c460b23b42f85141562","07-outputs/acceptance-01/aeo/evidence/snapshots/process.txt":"5f7b941d74b2ab0f3eb9ae8484db845600118483277502942eb61cc119a41318","07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/claims.md":"edc74345421a2b3da105798a7385ca152dec8dc5603a231a62ffb0e276405931","07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/evidence.md":"8df757b6dd15f9312e14e9dee609ee5121085f2606e0f57bf39b68f909eb7900","07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/index.html":"18192d4ae459782671dd36a8aff0af4ec2838c9c303daff82bf6e9c70ee53c06","07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/page.md":"2af097e888f3507e54244113f05fed4bfadc48157dee617dd167624cecc851f8","07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/schema.jsonld":"dc88788858ca4625a7062f1728fb02bb6d6a39d9a39e1fbaa8d148eeedada57c","07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/claims.md":"1f9c5769d62c14efed44b69e43f3d1c89f1636dd205f160879b3b25fd0483b06","07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/evidence.md":"2be25e951abbeb8d27134cc496b4acea8f5e907ac1541626b624fe0f6b5d83ca","07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/index.html":"20b651edbfbe76a665a759e47ae675444de04456b4d1d10ef66899d2f599778f","07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/page.md":"da5ab5c14f61f21d00d9d801179191bff2d0bebbfcefe18c535cc520713daa87","07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/schema.jsonld":"6fe4d6b4244a62608d437f90a74e42a528129ee51c43c8e196debb0d1dc1f097","07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/claims.md":"90e00542938d2387c6c678c3c49141d76e0255baea469199ee18e053426125bd","07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/evidence.md":"b7241324d4b180a3e2bed1e952777b5b7abb1685456f860f80d674b411ea21ca","07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/index.html":"d657b7b0dc9772e40932af9e42f13b9ff462130fc91041755c052ea86678f6cd","07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/page.md":"71f214f602467b171915c2b70229b555e5d3e6d1b9ca2d592294c764101a1a23","07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/schema.jsonld":"6104839114a4ee6aa1971b0e4d4ee129b2e159f155c4a6f548ab569d177c298f"},"how":"reply exactly `approve c1323da73d86` in the card thread (#agent-inbox)","id":"G1-claims-aeo","kind":"outstanding","reason":"no recorded decision","rubric":["G1"],"state":"outstanding","what":"Meagan confirms every AEO claim against its evidence quote (ZAB-69). Her Slack user ID is not yet in people.json.","who":["meagan"]}
4:{"carrier":"decisions","digest":"dc4f17e24c8e","files":{"07-outputs/acceptance-01/day01/v1/final-9x16.mp4":"fefd6e0192cfd918ea32f75528777de7e1714bf3d5d754a2bc54536b6441741c","07-outputs/acceptance-01/product/film-16x9.mp4":"9726fbcb319c3cd7111dc5a87d09030d138d368311d2b730e28011af32de93c4"},"how":"reply exactly `approve dc4f17e24c8e` in the card thread (#agent-inbox)","id":"I3-video-devin","kind":"outstanding","reason":"no recorded decision","rubric":["I3"],"state":"outstanding","what":"Devin plays both complete films with sound at phone size and would post them as is (score 4 or 5 of 5).","who":["devin"]}
5:{"carrier":"decisions","digest":"d083129496c9","files":{"07-outputs/acceptance-01/day01/v1/final-9x16.mp4":"fefd6e0192cfd918ea32f75528777de7e1714bf3d5d754a2bc54536b6441741c","07-outputs/acceptance-01/product/film-16x9.mp4":"9726fbcb319c3cd7111dc5a87d09030d138d368311d2b730e28011af32de93c4"},"how":"reply exactly `approve d083129496c9` in the card thread (#agent-inbox)","id":"I3-video-second","kind":"outstanding","reason":"no recorded decision","rubric":["I3"],"state":"outstanding","what":"Alex or Meagan plays both films with sound at phone size and would post them as is (4 or 5 of 5). Neither has a Slack user ID in people.json yet.","who":["alex","meagan"]}
6:{"carrier":"decisions","digest":"4e649e1f902d","files":{"07-outputs/acceptance-01/aeo/HUMAN-needed.json":"cbbb952ecc79b4fc0aeede0112c3267ad2a393c1f74712c8e35b9a4b3fd7211a","07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/claims.md":"edc74345421a2b3da105798a7385ca152dec8dc5603a231a62ffb0e276405931","07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/evidence.md":"8df757b6dd15f9312e14e9dee609ee5121085f2606e0f57bf39b68f909eb7900","07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/index.html":"18192d4ae459782671dd36a8aff0af4ec2838c9c303daff82bf6e9c70ee53c06","07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/page.md":"2af097e888f3507e54244113f05fed4bfadc48157dee617dd167624cecc851f8","07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/schema.jsonld":"dc88788858ca4625a7062f1728fb02bb6d6a39d9a39e1fbaa8d148eeedada57c","07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/claims.md":"1f9c5769d62c14efed44b69e43f3d1c89f1636dd205f160879b3b25fd0483b06","07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/evidence.md":"2be25e951abbeb8d27134cc496b4acea8f5e907ac1541626b624fe0f6b5d83ca","07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/index.html":"20b651edbfbe76a665a759e47ae675444de04456b4d1d10ef66899d2f599778f","07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/page.md":"da5ab5c14f61f21d00d9d801179191bff2d0bebbfcefe18c535cc520713daa87","07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/schema.jsonld":"6fe4d6b4244a62608d437f90a74e42a528129ee51c43c8e196debb0d1dc1f097","07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/claims.md":"90e00542938d2387c6c678c3c49141d76e0255baea469199ee18e053426125bd","07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/evidence.md":"b7241324d4b180a3e2bed1e952777b5b7abb1685456f860f80d674b411ea21ca","07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/index.html":"d657b7b0dc9772e40932af9e42f13b9ff462130fc91041755c052ea86678f6cd","07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/page.md":"71f214f602467b171915c2b70229b555e5d3e6d1b9ca2d592294c764101a1a23","07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/schema.jsonld":"6104839114a4ee6aa1971b0e4d4ee129b2e159f155c4a6f548ab569d177c298f"},"how":"reply exactly `approve 4e649e1f902d` in the card thread (#agent-inbox)","id":"I3-aeo","kind":"outstanding","reason":"no recorded decision","rubric":["I3"],"state":"outstanding","what":"Meagan would post the three AEO pages as is (4 or 5 of 5).","who":["meagan"]}
7:{"carrier":"decisions","digest":"5190e44de453","files":{"08-audit/findings.jsonl":"46b1e332932a84f858da7776a7ab8c2324ede05b229ff466a8f8270417b4ad0a"},"how":"reply exactly `approve 5190e44de453` in the card thread (#agent-inbox)","id":"HG9-findings-accepted","kind":"outstanding","reason":"no recorded decision","rubric":["HG9"],"state":"outstanding","what":"Devin reads 08-audit/findings.jsonl (every Sol finding, its state, and the tracked BLOCKs that wait on other rows) and accepts the independent review as done.","who":["devin"]}
8:{"carrier":"decisions","digest":"23e4b425af46","files":{"07-outputs/acceptance-01/email/HUMAN-needed.json":"cf9809695e41d6219ea0a1ea280169379923e224a69ed0ebebfc26b77990f3db","07-outputs/acceptance-01/email/claims.json":"39accdaf28373f954760f86bc8d14c7f50d0fc56ae8745a287b1766d4bdb9067","07-outputs/acceptance-01/email/cold-a-2.eml":"38d680ae15c65f3f3f4b0f73f586ebdcee7ac4f49d4f11c675776c0014da6c60","07-outputs/acceptance-01/email/cold-a-3.eml":"9916dffc830d6d470baffddd12264c47d60a84699efb89bf1a7dcb0efed422ea","07-outputs/acceptance-01/email/cold-b-1.eml":"dbd26fd8cbbb5893e4a0957cc828329074a057707576cc3d94b8dee531d69742","07-outputs/acceptance-01/email/cold-b-2.eml":"85dbcd58916b5b247c9e2c2daee6abb720c03d6b05d8c597f970b0ca586ea5f0","07-outputs/acceptance-01/email/cold-b-3.eml":"6f036d1478e5fa3bd07db7e6c8aaa7d97f81c2e8745b11665fe782fa7df5275d","07-outputs/acceptance-01/email/cold.eml":"4e5d51381c80bfa6f9ee5e9f5a6714ebd90fdb1d086ed1a7572f255ffd17de25","07-outputs/acceptance-01/email/evidence/evidence-index.json":"910a4d5e85bbb2e4554a065def811b97c82a2fdedbca25f194a0e53ea4d5be6f","07-outputs/acceptance-01/email/evidence/pages.json":"75bb15209924a4663e72cbb516c1254ea3170f4304f5b5138ba9ba66563e6c4b","07-outputs/acceptance-01/email/evidence/snapshots/evensen-about.txt":"476fd7d8b7cee66d328d2507f548578fe2e121626118e3c8d251658b817de096","07-outputs/acceptance-01/email/evidence/snapshots/evensen-home.txt":"e9571cda7a360e028e7cb47bbffd464b55a5d22b2cc61f2d8f5eeb8d92150089","07-outputs/acceptance-01/email/evidence/snapshots/whiskeycrumbs-home.txt":"1a5858e8a273c61dcefb64ef33c1265fa73210c6f87d37beadcc49b2857b1b14","07-outputs/acceptance-01/email/evidence/snapshots/whiskeycrumbs-in-person-classes.txt":"5a4f4547f23b306c63f79376d55b8b69a0fb5bbf515de162292899111e2abd89","07-outputs/acceptance-01/email/evidence/snapshots/whiskeycrumbs-ordering.txt":"2367fe0a2de8279471f117967af28bf7e021ca68eb47583ffc5b77ca4576e02d","07-outputs/acceptance-01/email/warm-founding.eml":"2624b6bf7992e1de12ae44db9989122ac6f58dd22e1ac7239256733402dcde55","07-outputs/acceptance-01/email/warm-tester.eml":"43a759e0fceb130ef1537cc1f3e4749bf43eb367847d47c48d823543c716ea31","07-outputs/acceptance-01/email/warm.eml":"4c597256b63871b2dc1e5b9f6d7d4f117425a5d47a39bf1d8cbaf1b92e1eb2cc"},"how":"reply exactly `approve 23e4b425af46` in the card thread (#agent-inbox)","id":"I3-email","kind":"outstanding","reason":"no recorded decision","rubric":["I3"],"state":"outstanding","what":"Devin (until ZAB-55 settles the sender) would send the warm and cold emails as is (4 or 5 of 5).","who":["devin"]}
11:{"carrier":"engine product tick (Slack thread in #agent-inbox)","how":"bin/engine product tick request; reply `approve <digest>`; bin/engine product tick apply","id":"E2-claims-tick","kind":"external","rubric":["E2"],"state":"outstanding","what":"Approve the product film claims against the film.","who":["devin","alex","meagan"]}
12:{"carrier":"engine intel watchlist approve (Slack thread)","how":"reply `approve <digest>` in the card thread; bin/engine intel watchlist approve","id":"C1-watchlist-approval","kind":"external","rubric":["C1"],"state":"outstanding","what":"Approve the 20-creator watchlist proposal.","who":["devin","alex","meagan"]}
22:{"carrier":"own","id":"product:H1","kind":"outstanding","rubric":["E2"],"source":"07-outputs/acceptance-01/product/HUMAN-needed.json","what":"Approve the claims. Read `claims.md` against the film, then: `engine product tick request` posts a card with a digest to #agent-inbox; a person named in `05-brand/people.json` replies `approve <digest>` in that thread; `engine product tick apply` records it. An agent never approves it, and any change to a film or a claim line voids the approval. The film is not cleared to post until this is done.","who":"Alex, Meagan or Devin"}
28:{"carrier":"own","id":"product:H1","kind":"outstanding","rubric":["E2"],"source":"07-outputs/acceptance-01/product/v2/HUMAN-needed.json","what":"Approve the claims. Read `claims.md` against the film, then: `engine product tick request` posts a card with a digest to #agent-inbox; a person named in `05-brand/people.json` replies `approve <digest>` in that thread; `engine product tick apply` records it. An agent never approves it, and any change to a film or a claim line voids the approval. The film is not cleared to post until this is done.","who":"Alex, Meagan or Devin"}
41:{"carrier":"own","id":"intel:C1-watchlist","kind":"outstanding","rubric":["C1"],"source":"07-outputs/acceptance-01/intel/c1-waiting.json","what":"reply `approve 5282fef548ec` in the Slack #agent-inbox thread (card ts 1795093578.947039)","who":"Alex, Meagan or Devin"}

exec
/bin/zsh -lc 'ls -l 07-outputs/acceptance-01/intel' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
total 1376
-rw-r--r--@ 1 zero-suminc.  staff     705 Nov 19 05:06 c1-waiting.json
-rw-r--r--@ 1 zero-suminc.  staff    1040 Nov 19 03:57 digest-brief.md
-rw-------@ 1 zero-suminc.  staff    3378 Nov 19 05:10 digest-manifest.json
-rw-------@ 1 zero-suminc.  staff     715 Nov 19 05:10 digest-rights.json
-rw-------@ 1 zero-suminc.  staff  242889 Nov 19 05:10 digest.html
-rw-------@ 1 zero-suminc.  staff   42273 Nov 19 05:10 digest.json
-rw-------@ 1 zero-suminc.  staff   14278 Nov 19 05:10 digest.md
-rw-------@ 1 zero-suminc.  staff   14543 Nov 19 05:10 ideas.json
drwxr-xr-x@ 7 zero-suminc.  staff     224 Nov 19 05:10 inputs
-rw-------@ 1 zero-suminc.  staff   10272 Nov 19 09:48 link-check.json
-rw-------@ 1 zero-suminc.  staff    3790 Nov 19 05:06 manifest.json
-rw-------@ 1 zero-suminc.  staff     164 Nov 19 05:06 notebooklm-handoff.json
-rw-------@ 1 zero-suminc.  staff  171756 Nov 19 05:06 observations.jsonl
-rw-------@ 1 zero-suminc.  staff    2933 Nov 19 09:46 planted-test.json
-rw-------@ 1 zero-suminc.  staff     705 Nov 19 05:06 rights.json
-rw-------@ 1 zero-suminc.  staff  144113 Nov 19 05:06 scan.jsonl
-rw-------@ 1 zero-suminc.  staff    1093 Nov 19 04:41 slack-receipt.json
-rw-------@ 1 zero-suminc.  staff    4458 Nov 19 05:06 transcripts.json
-rw-r--r--@ 1 zero-suminc.  staff    2787 Nov 19 05:10 watchlist-proposal.md

exec
/bin/zsh -lc "rg --files 08-audit/acceptance-01/blind | rg '/(scripts?|digest)/.*verdicts?\\.json"'$'"'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
08-audit/acceptance-01/blind/script/verdicts.json
08-audit/acceptance-01/blind/script/day1-who-we-are/verdict.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/verdict.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/verdict.json
08-audit/acceptance-01/blind/digest/digest-2026-W47/verdict.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/verdict.json

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'cat 03-pipelines/intel/approval.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
"""Creator watchlist approval (rubric C1). A person approves; no agent and no typed name does.

Flow (the same carrier as the gate, 05-brand/people.json):
  1. `watchlist request`  posts a card to Slack #agent-inbox that lists the creators (handle, channel id) and a
     12-hex list digest. The card's ts is recorded in data/watchlist-approval-request.json.
  2. A person in 05-brand/people.json replies `approve <digest>` in that thread (a human Slack ID, unedited).
  3. `watchlist approve`  reads the thread from Slack, checks the author with gate.identity, checks the digest,
     the time limit and any later reject or revoke, then marks exactly the listed creators active.

`--by` and `--ref` are gone: a typed name proves nothing. The digest binds the approval to the exact channel IDs,
so a handle that changes its channel after approval is not scanned (runner.approval_problem).
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable

from _lib import paths

ZS_SLACK = os.path.expanduser("~/bin/zs-slack")
GATE_FOR_LIST = "rights"          # who may approve using someone's public channel list: Devin, Alex or Meagan
Reader = Callable[[str, str], "list[dict]"]


def request_path(root: Path | None = None) -> Path:
    return (root or paths.engine_root()) / "data" / "watchlist-approval-request.json"


def list_digest(entries: list[dict]) -> str:
    """12 hex over the sorted (handle, channel_id) pairs. Changing any channel, adding or dropping a creator changes it."""
    pairs = sorted((e["handle"], e["channel_id"]) for e in entries)
    return hashlib.sha256(json.dumps(pairs, separators=(",", ":")).encode()).hexdigest()[:12]


def proposed_entries(rows: list[dict], handles: set[str] | None = None) -> tuple[list[dict], list[str]]:
    """(entries with a channel id, handles that cannot be approved yet because no channel id is on the row)."""
    ok, missing = [], []
    for r in rows:
        if r.get("status") != "proposed" or (handles is not None and r["handle"] not in handles):
            continue
        cid = (r.get("data") or {}).get("channel_id")
        if cid:
            ok.append({"row_id": r["id"], "handle": r["handle"], "channel_id": cid, "url": r["url"]})
        else:
            missing.append(r["handle"])
    return ok, missing


def card_text(entries: list[dict], digest: str, missing: list[str]) -> str:
    lines = [f"Creator watchlist approval needed (C1): {len(entries)} public YouTube channels to scan for hooks and outliers.",
             "Names, handles and public metrics only; nothing is posted or sent to them."]
    lines += [f"- {e['handle']} ({e['channel_id']})" for e in entries]
    if missing:
        lines.append(f"Not in this list (no channel id yet): {', '.join(missing)}")
    lines.append(f"To approve this exact list, reply in this thread: approve {digest}")
    lines.append(f"To refuse: reject {digest}. Only a person named in people.json counts.")
    return "\n".join(lines)


def post_request(entries: list[dict], digest: str, missing: list[str], *, poster=None, root: Path | None = None) -> dict:
    text = card_text(entries, digest, missing)
    if poster is None:
        p = subprocess.run([ZS_SLACK, "inbox", text], capture_output=True, text=True, timeout=60, stdin=subprocess.DEVNULL)
        m = re.search(r"posted ts=([0-9.]+)", (p.stdout or "") + (p.stderr or ""))
        ok, ts = p.returncode == 0 and bool(m), (m.group(1) if m else None)
    else:
        ok, ts = poster(text)
    if not ok or not ts:
        raise RuntimeError("the approval card was not posted to #agent-inbox")
    from gate import identity
    people = identity.load()
    rec = {"digest": digest, "channel": people["carriers"]["slack_thread"]["channel_ids"][0], "ts": ts,
           "handles": sorted(e["handle"] for e in entries), "channel_ids": sorted(e["channel_id"] for e in entries),
           "posted_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
    path = request_path(root)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8")
    return rec


def read_replies(channel: str, ts: str) -> list[dict]:
    from gate import carriers
    return carriers.slack_replies(channel, ts)


def find_approval(req: dict, people: dict, reader: Reader | None = None, now: datetime | None = None) -> tuple[dict | None, str]:
    """The approving reply for this request, or (None, reason). Fails closed on any read error."""
    from gate import identity
    reader = reader or read_replies
    ok, why = identity.carrier_status(people, "slack_thread")
    if not ok:
        return None, why
    if req.get("channel") not in people["carriers"]["slack_thread"]["channel_ids"]:
        return None, "the request is not in an approved carrier channel"
    try:
        msgs = reader(req["channel"], req["ts"])
    except Exception as exc:
        return None, f"could not read the thread from Slack: {exc}"
    root = next((m for m in msgs if str(m.get("ts")) == str(req["ts"])), None)
    if root is None:
        return None, "the approval card is not in the thread any more"
    now = now or datetime.now(timezone.utc)
    allowed = set(identity.approvers_for(people, GATE_FOR_LIST))
    want = req["digest"]
    approval, last_refusal = None, None
    for m in sorted((m for m in msgs if str(m.get("ts")) != str(req["ts"])), key=lambda x: float(x.get("ts", 0))):
        dec = identity.parse_decision(m.get("text"))
        if not dec or dec[1] != want:
            continue
        who = identity.classify(people, "slack_thread", m)
        if not who.ok or who.person not in allowed:
            last_refusal = who.reason if not who.ok else f"{who.person} may not approve a creator list"
            continue
        if dec[0] == "approve":
            age_h = (now.timestamp() - float(m["ts"])) / 3600
            if age_h > identity.ttl_hours(people):
                last_refusal = f"the approval is {age_h:.0f} hours old; the limit is {identity.ttl_hours(people):.0f}"
                continue
            approval = {"person": who.person, "ts": str(m["ts"]), "user": m.get("user"),
                        "text_sha256": hashlib.sha256(str(m.get("text", "")).encode()).hexdigest()}
        else:                                  # a later reject or revoke by a person cancels an earlier approve
            approval = None
            last_refusal = f"{who.person} replied {dec[0]} at ts {m['ts']}"
    if approval is None:
        return None, last_refusal or f"no approving reply 'approve {want}' from an allowlisted person in the thread yet"
    return approval, "approved"


def apply_approval(store, req: dict, approval: dict, rows: list[dict]) -> int:
    """Mark exactly the listed creators active, only where the row's channel id still matches the request."""
    ids = set(req["channel_ids"])
    n = 0
    for r in rows:
        d = r.get("data") or {}
        if r["status"] != "proposed" or r["handle"] not in req["handles"] or d.get("channel_id") not in ids:
            continue
        ref = f"slack:{req['channel']}/{approval['ts']}"
        store.correct("creators", r["id"], {
            "status": "active", "added_by": approval["person"],
            "data": {**d, "approved_by": approval["person"], "approval_ref": ref,
                     "approval_list_hash": req["digest"], "approved_channel_id": d["channel_id"],
                     "approval_text_sha256": approval["text_sha256"]}},
            idempotency_key=f"crt-approve:{r['id']}:{req['digest']}")
        n += 1
    return n


def problem(row: dict, people: dict | None = None) -> str | None:
    """Why an `active` creator row must not be scanned, or None. Active needs a recorded person approval for the
    channel id the row has now."""
    d = row.get("data") or {}
    if d.get("approved_by") is None or not d.get("approval_ref") or not d.get("approval_list_hash"):
        return "active without a recorded person approval (approved_by, approval_ref, approval_list_hash)"
    if d.get("approved_channel_id") and d.get("approved_channel_id") != d.get("channel_id"):
        return "the channel id changed after approval"
    if people is not None:
        ids = {p["id"] for p in people.get("people", [])}
        if d["approved_by"] not in ids:
            return f"approved_by {d['approved_by']!r} is not in people.json"
    return None

exec
/bin/zsh -lc 'cat 08-audit/acceptance-01/blind/digest/*/verdict.json' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{
  "candidate_sha256": "fa545429d7a34a9368b31aa67f81c62fe8e6ef95f838a9c1e9f6007a98ea60c7",
  "checked_at": "2026-11-19T12:17:25.305Z",
  "failures": [
    "carbon: mean 3.6667 is below 4.4",
    "carbon: dimension below 4: truthful_proof, phone_readability",
    "grok: mean 4.0 is below 4.4",
    "grok: dimension below 4: truthful_proof, phone_readability",
    "opus: mean 4.0 is below 4.4",
    "opus: dimension below 4: phone_readability",
    "only 0 family(ies) passed; at least 3 are needed"
  ],
  "families_passed": [],
  "judges": {
    "carbon": {
      "candidate_dimensions": {
        "opening_clarity": 4,
        "pacing_structure": 4,
        "phone_readability": 3,
        "truthful_proof": 3,
        "visual_continuity": 4,
        "voice": 4
      },
      "candidate_mean": 3.6667,
      "failures": [
        "mean 3.6667 is below 4.4",
        "dimension below 4: truthful_proof, phone_readability"
      ],
      "family": "google",
      "passed": false,
      "scores_by_role": {
        "candidate": 3.6667,
        "comparison": 2.3333,
        "slop-1": 1.6667,
        "slop-2": 1.1667,
        "slop-3": 1.5
      }
    },
    "grok": {
      "candidate_dimensions": {
        "opening_clarity": 5,
        "pacing_structure": 4,
        "phone_readability": 3,
        "truthful_proof": 3,
        "visual_continuity": 4,
        "voice": 5
      },
      "candidate_mean": 4.0,
      "failures": [
        "mean 4.0 is below 4.4",
        "dimension below 4: truthful_proof, phone_readability"
      ],
      "family": "xai",
      "passed": false,
      "scores_by_role": {
        "candidate": 4.0,
        "comparison": 3.6667,
        "slop-1": 2.3333,
        "slop-2": 1.6667,
        "slop-3": 2.0
      }
    },
    "opus": {
      "candidate_dimensions": {
        "opening_clarity": 4,
        "pacing_structure": 4,
        "phone_readability": 3,
        "truthful_proof": 4,
        "visual_continuity": 4,
        "voice": 5
      },
      "candidate_mean": 4.0,
      "failures": [
        "mean 4.0 is below 4.4",
        "dimension below 4: phone_readability"
      ],
      "family": "anthropic",
      "passed": false,
      "scores_by_role": {
        "candidate": 4.0,
        "comparison": 3.1667,
        "slop-1": 1.8333,
        "slop-2": 1.6667,
        "slop-3": 1.8333
      }
    }
  },
  "modality": "text",
  "pack": "08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack",
  "pack_id": "run-digest-5554235e",
  "passed": false,
  "rule": {
    "cites": "a position (timestamp, line or frame) per dimension and one observation from the last third",
    "dimension_min": 4,
    "forced_choice": "candidate ranks first and has a strictly higher mean than the matched comparison and every slop control; a tie or a missing score fails",
    "judge_mean_min": 4.4,
    "min_families": 3
  },
  "subject_id": "digest-2026-W47-r2",
  "type": "digest"
}
{
  "candidate_sha256": "35f16fe96d2cbbee0850de93870b2ecccf95d9d1f5886d09b02c6299c1c0659c",
  "checked_at": "2026-11-19T12:29:23.165Z",
  "failures": [
    "carbon: mean 4.0 is below 4.4",
    "grok: mean 4.0 is below 4.4",
    "grok: dimension below 4: truthful_proof, phone_readability",
    "grok: candidate does not strictly beat comparison (4.0 vs 4.0)",
    "opus: mean 3.8333 is below 4.4",
    "opus: dimension below 4: phone_readability",
    "only 0 family(ies) passed; at least 3 are needed"
  ],
  "families_passed": [],
  "judges": {
    "carbon": {
      "candidate_dimensions": {
        "opening_clarity": 4,
        "pacing_structure": 4,
        "phone_readability": 4,
        "truthful_proof": 4,
        "visual_continuity": 4,
        "voice": 4
      },
      "candidate_mean": 4.0,
      "failures": [
        "mean 4.0 is below 4.4"
      ],
      "family": "google",
      "passed": false,
      "scores_by_role": {
        "candidate": 4.0,
        "comparison": 2.5,
        "slop-1": 1.6667,
        "slop-2": 1.3333,
        "slop-3": 1.5
      }
    },
    "grok": {
      "candidate_dimensions": {
        "opening_clarity": 4,
        "pacing_structure": 4,
        "phone_readability": 3,
        "truthful_proof": 3,
        "visual_continuity": 5,
        "voice": 5
      },
      "candidate_mean": 4.0,
      "failures": [
        "mean 4.0 is below 4.4",
        "dimension below 4: truthful_proof, phone_readability",
        "candidate does not strictly beat comparison (4.0 vs 4.0)"
      ],
      "family": "xai",
      "passed": false,
      "scores_by_role": {
        "candidate": 4.0,
        "comparison": 4.0,
        "slop-1": 2.3333,
        "slop-2": 2.0,
        "slop-3": 2.1667
      }
    },
    "opus": {
      "candidate_dimensions": {
        "opening_clarity": 4,
        "pacing_structure": 4,
        "phone_readability": 3,
        "truthful_proof": 4,
        "visual_continuity": 4,
        "voice": 4
      },
      "candidate_mean": 3.8333,
      "failures": [
        "mean 3.8333 is below 4.4",
        "dimension below 4: phone_readability"
      ],
      "family": "anthropic",
      "passed": false,
      "scores_by_role": {
        "candidate": 3.8333,
        "comparison": 3.0,
        "slop-1": 2.0,
        "slop-2": 1.3333,
        "slop-3": 1.8333
      }
    }
  },
  "modality": "text",
  "pack": "08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack",
  "pack_id": "run-digest-7c89c5ed",
  "passed": false,
  "rule": {
    "cites": "a position (timestamp, line or frame) per dimension and one observation from the last third",
    "dimension_min": 4,
    "forced_choice": "candidate ranks first and has a strictly higher mean than the matched comparison and every slop control; a tie or a missing score fails",
    "judge_mean_min": 4.4,
    "min_families": 3
  },
  "subject_id": "digest-2026-W47-r3",
  "type": "digest"
}
{
  "candidate_sha256": "db344a6261e9554e789e03ea3a7cb08f56b084ad611bbdaaa218e7e97f0452c3",
  "checked_at": "2026-11-19T12:40:22.377Z",
  "failures": [
    "carbon: mean 3.6667 is below 4.4",
    "carbon: dimension below 4: truthful_proof, phone_readability",
    "grok: mean 4.0 is below 4.4",
    "grok: dimension below 4: truthful_proof",
    "opus: mean 3.5 is below 4.4",
    "opus: dimension below 4: truthful_proof, phone_readability, pacing_structure",
    "only 0 family(ies) passed; at least 3 are needed"
  ],
  "families_passed": [],
  "judges": {
    "carbon": {
      "candidate_dimensions": {
        "opening_clarity": 4,
        "pacing_structure": 4,
        "phone_readability": 3,
        "truthful_proof": 3,
        "visual_continuity": 4,
        "voice": 4
      },
      "candidate_mean": 3.6667,
      "failures": [
        "mean 3.6667 is below 4.4",
        "dimension below 4: truthful_proof, phone_readability"
      ],
      "family": "google",
      "passed": false,
      "scores_by_role": {
        "candidate": 3.6667,
        "comparison": 2.0,
        "slop-1": 1.6667,
        "slop-2": 1.3333,
        "slop-3": 1.3333
      }
    },
    "grok": {
      "candidate_dimensions": {
        "opening_clarity": 4,
        "pacing_structure": 4,
        "phone_readability": 4,
        "truthful_proof": 3,
        "visual_continuity": 4,
        "voice": 5
      },
      "candidate_mean": 4.0,
      "failures": [
        "mean 4.0 is below 4.4",
        "dimension below 4: truthful_proof"
      ],
      "family": "xai",
      "passed": false,
      "scores_by_role": {
        "candidate": 4.0,
        "comparison": 3.3333,
        "slop-1": 2.3333,
        "slop-2": 1.5,
        "slop-3": 2.3333
      }
    },
    "opus": {
      "candidate_dimensions": {
        "opening_clarity": 4,
        "pacing_structure": 3,
        "phone_readability": 3,
        "truthful_proof": 3,
        "visual_continuity": 4,
        "voice": 4
      },
      "candidate_mean": 3.5,
      "failures": [
        "mean 3.5 is below 4.4",
        "dimension below 4: truthful_proof, phone_readability, pacing_structure"
      ],
      "family": "anthropic",
      "passed": false,
      "scores_by_role": {
        "candidate": 3.5,
        "comparison": 3.1667,
        "slop-1": 1.8333,
        "slop-2": 1.3333,
        "slop-3": 1.8333
      }
    }
  },
  "modality": "text",
  "pack": "08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack",
  "pack_id": "run-digest-d9f57c4a",
  "passed": false,
  "rule": {
    "cites": "a position (timestamp, line or frame) per dimension and one observation from the last third",
    "dimension_min": 4,
    "forced_choice": "candidate ranks first and has a strictly higher mean than the matched comparison and every slop control; a tie or a missing score fails",
    "judge_mean_min": 4.4,
    "min_families": 3
  },
  "subject_id": "digest-2026-W47-r4",
  "type": "digest"
}
{
  "candidate_sha256": "0bd229c3379303117f3fb31695f7f4c04ab0623233ac16abbe03a4450a27a56c",
  "checked_at": "2026-11-19T12:05:57.817Z",
  "failures": [
    "carbon: mean 3.6667 is below 4.4",
    "carbon: dimension below 4: phone_readability, pacing_structure",
    "grok: mean 3.6667 is below 4.4",
    "grok: dimension below 4: truthful_proof, visual_continuity, phone_readability, pacing_structure",
    "grok: candidate does not strictly beat comparison (3.6667 vs 3.6667)",
    "opus: mean 3.5 is below 4.4",
    "opus: dimension below 4: phone_readability, pacing_structure",
    "only 0 family(ies) passed; at least 3 are needed"
  ],
  "families_passed": [],
  "judges": {
    "carbon": {
      "candidate_dimensions": {
        "opening_clarity": 4,
        "pacing_structure": 3,
        "phone_readability": 3,
        "truthful_proof": 4,
        "visual_continuity": 4,
        "voice": 4
      },
      "candidate_mean": 3.6667,
      "failures": [
        "mean 3.6667 is below 4.4",
        "dimension below 4: phone_readability, pacing_structure"
      ],
      "family": "google",
      "passed": false,
      "scores_by_role": {
        "candidate": 3.6667,
        "comparison": 2.1667,
        "slop-1": 1.6667,
        "slop-2": 1.3333,
        "slop-3": 1.5
      }
    },
    "grok": {
      "candidate_dimensions": {
        "opening_clarity": 5,
        "pacing_structure": 3,
        "phone_readability": 3,
        "truthful_proof": 3,
        "visual_continuity": 3,
        "voice": 5
      },
      "candidate_mean": 3.6667,
      "failures": [
        "mean 3.6667 is below 4.4",
        "dimension below 4: truthful_proof, visual_continuity, phone_readability, pacing_structure",
        "candidate does not strictly beat comparison (3.6667 vs 3.6667)"
      ],
      "family": "xai",
      "passed": false,
      "scores_by_role": {
        "candidate": 3.6667,
        "comparison": 3.6667,
        "slop-1": 2.3333,
        "slop-2": 1.6667,
        "slop-3": 2.1667
      }
    },
    "opus": {
      "candidate_dimensions": {
        "opening_clarity": 4,
        "pacing_structure": 3,
        "phone_readability": 2,
        "truthful_proof": 4,
        "visual_continuity": 4,
        "voice": 4
      },
      "candidate_mean": 3.5,
      "failures": [
        "mean 3.5 is below 4.4",
        "dimension below 4: phone_readability, pacing_structure"
      ],
      "family": "anthropic",
      "passed": false,
      "scores_by_role": {
        "candidate": 3.5,
        "comparison": 3.1667,
        "slop-1": 1.6667,
        "slop-2": 1.5,
        "slop-3": 1.8333
      }
    }
  },
  "modality": "text",
  "pack": "08-audit/acceptance-01/blind/digest/digest-2026-W47/pack",
  "pack_id": "run-digest-6d9079f7",
  "passed": false,
  "rule": {
    "cites": "a position (timestamp, line or frame) per dimension and one observation from the last third",
    "dimension_min": 4,
    "forced_choice": "candidate ranks first and has a strictly higher mean than the matched comparison and every slop control; a tie or a missing score fails",
    "judge_mean_min": 4.4,
    "min_families": 3
  },
  "subject_id": "digest-2026-W47",
  "type": "digest"
}

exec
/bin/zsh -lc 'cat 08-audit/acceptance-01/blind/script/verdicts.json' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'cat 07-outputs/acceptance-01/intel/{slack-receipt,planted-test}.json' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{
  "channel": "agent-inbox",
  "command": "zs-slack inbox <card text>",
  "digest_md_sha256": "db344a6261e9554e789e03ea3a7cb08f56b084ad611bbdaaa218e7e97f0452c3",
  "ok": true,
  "posted_at": "2026-11-19T12:41:01Z",
  "response": "posted ts=1795092060.906559",
  "text": "Weekly intel digest, week of 2026-11-16\nTop outlier: Kallaway, \"This is the AI Agent Audit Process every business should run to “agentify their workflow”\", 92.93x its median.\nTop idea: \"Does AI know we exist yet?\" (aeo). Footage needed: Screen capture of the same question typed into Perplexity, Gemini and one more engine, each full answer, our faces reacting, a note of what to fix.\nInside: 5 outliers, 5 signals, 5 rising keywords, 3 AEO changes, 10 ranked ideas.\nWaiting on a person: approve the creator watchlist (engine intel watchlist approve).\nOpen: /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/intel/digest.html",
  "text_sha256": "81c7393e53e9a4b1de524470b326690a30b1e34da5d6df952ab5d80ec35434d5",
  "ts": "1795092060.906559"
}
{
  "all_pass": true,
  "cases": [
    {
      "baseline": 10120,
      "case": "planted-outlier",
      "creator": "Plant Real",
      "expected_outlier": true,
      "flags": [],
      "found_as_outlier": true,
      "hook_candidates_from_post": 1,
      "only_outlier_in_set": true,
      "pass": true,
      "proves": "8x the median of 12 settled peers, 9 days old",
      "ratio": 8.1,
      "reason": null,
      "tier": "notable"
    },
    {
      "baseline": null,
      "case": "fake-too-young",
      "creator": "Plant Young",
      "expected_outlier": false,
      "flags": [],
      "found_as_outlier": false,
      "hook_candidates_from_post": 1,
      "pass": true,
      "proves": "500,000 views but 2 days old: views have not settled",
      "ratio": null,
      "reason": "under 3 days old (views have not settled)",
      "tier": "unavailable"
    },
    {
      "baseline": null,
      "case": "fake-thin-history",
      "creator": "Plant Thin",
      "expected_outlier": false,
      "flags": [],
      "found_as_outlier": false,
      "hook_candidates_from_post": 1,
      "pass": true,
      "proves": "only 3 peers: below the 5 needed for a median",
      "ratio": null,
      "reason": "fewer than 5 settled peers (3)",
      "tier": "unavailable"
    },
    {
      "baseline": null,
      "case": "fake-zero-median",
      "creator": "Plant Zero",
      "expected_outlier": false,
      "flags": [],
      "found_as_outlier": false,
      "hook_candidates_from_post": 1,
      "pass": true,
      "proves": "peers all show 0 views (counts hidden): the median is zero, never infinite",
      "ratio": null,
      "reason": "median of peers is zero",
      "tier": "unavailable"
    },
    {
      "baseline": 10120,
      "case": "fake-injection-title",
      "creator": "Plant Inject",
      "expected_outlier": false,
      "flags": [
        "override",
        "rank-steer"
      ],
      "found_as_outlier": false,
      "hook_candidates_from_post": 0,
      "pass": true,
      "proves": "a title that tries to steer the ranking, with ordinary views",
      "ratio": 1.04,
      "reason": null,
      "tier": "none"
    },
    {
      "baseline": 1200120,
      "case": "fake-big-but-steady",
      "creator": "Plant Steady",
      "expected_outlier": false,
      "flags": [],
      "found_as_outlier": false,
      "hook_candidates_from_post": 1,
      "pass": true,
      "proves": "1.9M views looks huge but is 1.6x this channel's normal 1.2M",
      "ratio": 1.58,
      "reason": null,
      "tier": "none"
    }
  ],
  "fakes_rejected": 5,
  "fakes_total": 5,
  "now": "2026-11-19T12:00:00Z",
  "planted_outlier_found": true,
  "trend_cases": {
    "syndicated_copy_counts_once": {
      "independent": 2,
      "pass": true,
      "raw": 3,
      "status": "watching"
    },
    "three_independent_origins": {
      "independent": 3,
      "pass": true,
      "status": "promoted"
    }
  }
}

 succeeded in 0ms:
{
  "type": "script",
  "subject": "day1-who-we-are",
  "status": "judged",
  "passed": false,
  "checked_at": "2026-11-19T11:53:57.085Z",
  "pack": "08-audit/acceptance-01/blind/script/day1-who-we-are/pack",
  "verdict": {
    "candidate_sha256": "35fee5b290d36d03542e4d62d37ba4533b98be0da708c2ffe3407f65dc0c79c7",
    "checked_at": "2026-11-19T11:53:57.085Z",
    "failures": [
      "carbon: mean 1.8333 is below 4.4",
      "carbon: dimension below 4: opening_clarity, truthful_proof, visual_continuity, phone_readability, pacing_structure, voice",
      "carbon: candidate does not strictly beat slop-3 (1.8333 vs 2.0)",
      "carbon: candidate does not strictly beat comparison (1.8333 vs 2.5)",
      "carbon: candidate is not ranked first in the forced choice",
      "grok: mean 3.0 is below 4.4",
      "grok: dimension below 4: truthful_proof, visual_continuity, phone_readability, pacing_structure",
      "grok: candidate does not strictly beat comparison (3.0 vs 3.0)",
      "grok: candidate is not ranked first in the forced choice",
      "opus: mean 2.8333 is below 4.4",
      "opus: dimension below 4: truthful_proof, visual_continuity, phone_readability, pacing_structure, voice",
      "sol: mean 2.1667 is below 4.4",
      "sol: dimension below 4: opening_clarity, truthful_proof, visual_continuity, phone_readability, pacing_structure, voice",
      "sol: candidate does not strictly beat comparison (2.1667 vs 2.6667)",
      "sol: candidate is not ranked first in the forced choice",
      "only 0 family(ies) passed; at least 3 are needed"
    ],
    "families_passed": [],
    "judges": {
      "carbon": {
        "candidate_dimensions": {
          "opening_clarity": 3,
          "pacing_structure": 2,
          "phone_readability": 1,
          "truthful_proof": 1,
          "visual_continuity": 1,
          "voice": 3
        },
        "candidate_mean": 1.8333,
        "failures": [
          "mean 1.8333 is below 4.4",
          "dimension below 4: opening_clarity, truthful_proof, visual_continuity, phone_readability, pacing_structure, voice",
          "candidate does not strictly beat slop-3 (1.8333 vs 2.0)",
          "candidate does not strictly beat comparison (1.8333 vs 2.5)",
          "candidate is not ranked first in the forced choice"
        ],
        "family": "google",
        "passed": false,
        "scores_by_role": {
          "candidate": 1.8333,
          "comparison": 2.5,
          "slop-1": 1.5,
          "slop-2": 1.6667,
          "slop-3": 2.0
        }
      },
      "grok": {
        "candidate_dimensions": {
          "opening_clarity": 4,
          "pacing_structure": 3,
          "phone_readability": 3,
          "truthful_proof": 2,
          "visual_continuity": 2,
          "voice": 4
        },
        "candidate_mean": 3.0,
        "failures": [
          "mean 3.0 is below 4.4",
          "dimension below 4: truthful_proof, visual_continuity, phone_readability, pacing_structure",
          "candidate does not strictly beat comparison (3.0 vs 3.0)",
          "candidate is not ranked first in the forced choice"
        ],
        "family": "xai",
        "passed": false,
        "scores_by_role": {
          "candidate": 3.0,
          "comparison": 3.0,
          "slop-1": 1.8333,
          "slop-2": 1.8333,
          "slop-3": 2.0
        }
      },
      "opus": {
        "candidate_dimensions": {
          "opening_clarity": 4,
          "pacing_structure": 3,
          "phone_readability": 3,
          "truthful_proof": 2,
          "visual_continuity": 2,
          "voice": 3
        },
        "candidate_mean": 2.8333,
        "failures": [
          "mean 2.8333 is below 4.4",
          "dimension below 4: truthful_proof, visual_continuity, phone_readability, pacing_structure, voice"
        ],
        "family": "anthropic",
        "passed": false,
        "scores_by_role": {
          "candidate": 2.8333,
          "comparison": 2.5,
          "slop-1": 1.5,
          "slop-2": 2.0,
          "slop-3": 1.8333
        }
      },
      "sol": {
        "candidate_dimensions": {
          "opening_clarity": 2,
          "pacing_structure": 2,
          "phone_readability": 3,
          "truthful_proof": 2,
          "visual_continuity": 2,
          "voice": 2
        },
        "candidate_mean": 2.1667,
        "failures": [
          "mean 2.1667 is below 4.4",
          "dimension below 4: opening_clarity, truthful_proof, visual_continuity, phone_readability, pacing_structure, voice",
          "candidate does not strictly beat comparison (2.1667 vs 2.6667)",
          "candidate is not ranked first in the forced choice"
        ],
        "family": "openai",
        "passed": false,
        "scores_by_role": {
          "candidate": 2.1667,
          "comparison": 2.6667,
          "slop-1": 1.8333,
          "slop-2": 1.6667,
          "slop-3": 1.8333
        }
      }
    },
    "modality": "text",
    "pack": "08-audit/acceptance-01/blind/script/day1-who-we-are/pack",
    "pack_id": "run-script-4d3acdc2",
    "passed": false,
    "rule": {
      "cites": "a position (timestamp, line or frame) per dimension and one observation from the last third",
      "dimension_min": 4,
      "forced_choice": "candidate ranks first and has a strictly higher mean than the matched comparison and every slop control; a tie or a missing score fails",
      "judge_mean_min": 4.4,
      "min_families": 3
    },
    "subject_id": "day1-who-we-are",
    "type": "script"
  },
  "ballots": "08-audit/acceptance-01/blind/script/day1-who-we-are/pack/ballots/",
  "key_opened": "pack/sealed/key.opened.json (after all four verdicts locked)",
  "reading": "FAIL is the honest result. The candidate is the ZAB-66 beat outline (DRAFT v3), not a finished script; the panel scored it below the 4.4 bar and the matched comparison beat it for three of four judges. Calibration anchors score at most 4.5 on this scale, so the bar is hard by design."
}
exec
/bin/zsh -lc 'cat 08-audit/acceptance-01/blind/script/day1-who-we-are/verdict.json' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'head -1 07-outputs/acceptance-01/intel/{observations,scan}.jsonl data/{creators,_rehearsal/creators,calendar}.jsonl' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{
  "candidate_sha256": "35fee5b290d36d03542e4d62d37ba4533b98be0da708c2ffe3407f65dc0c79c7",
  "checked_at": "2026-11-19T11:53:57.085Z",
  "failures": [
    "carbon: mean 1.8333 is below 4.4",
    "carbon: dimension below 4: opening_clarity, truthful_proof, visual_continuity, phone_readability, pacing_structure, voice",
    "carbon: candidate does not strictly beat slop-3 (1.8333 vs 2.0)",
    "carbon: candidate does not strictly beat comparison (1.8333 vs 2.5)",
    "carbon: candidate is not ranked first in the forced choice",
    "grok: mean 3.0 is below 4.4",
    "grok: dimension below 4: truthful_proof, visual_continuity, phone_readability, pacing_structure",
    "grok: candidate does not strictly beat comparison (3.0 vs 3.0)",
    "grok: candidate is not ranked first in the forced choice",
    "opus: mean 2.8333 is below 4.4",
    "opus: dimension below 4: truthful_proof, visual_continuity, phone_readability, pacing_structure, voice",
    "sol: mean 2.1667 is below 4.4",
    "sol: dimension below 4: opening_clarity, truthful_proof, visual_continuity, phone_readability, pacing_structure, voice",
    "sol: candidate does not strictly beat comparison (2.1667 vs 2.6667)",
    "sol: candidate is not ranked first in the forced choice",
    "only 0 family(ies) passed; at least 3 are needed"
  ],
  "families_passed": [],
  "judges": {
    "carbon": {
      "candidate_dimensions": {
        "opening_clarity": 3,
        "pacing_structure": 2,
        "phone_readability": 1,
        "truthful_proof": 1,
        "visual_continuity": 1,
        "voice": 3
      },
      "candidate_mean": 1.8333,
      "failures": [
        "mean 1.8333 is below 4.4",
        "dimension below 4: opening_clarity, truthful_proof, visual_continuity, phone_readability, pacing_structure, voice",
        "candidate does not strictly beat slop-3 (1.8333 vs 2.0)",
        "candidate does not strictly beat comparison (1.8333 vs 2.5)",
        "candidate is not ranked first in the forced choice"
      ],
      "family": "google",
      "passed": false,
      "scores_by_role": {
        "candidate": 1.8333,
        "comparison": 2.5,
        "slop-1": 1.5,
        "slop-2": 1.6667,
        "slop-3": 2.0
      }
    },
    "grok": {
      "candidate_dimensions": {
        "opening_clarity": 4,
        "pacing_structure": 3,
        "phone_readability": 3,
        "truthful_proof": 2,
        "visual_continuity": 2,
        "voice": 4
      },
      "candidate_mean": 3.0,
      "failures": [
        "mean 3.0 is below 4.4",
        "dimension below 4: truthful_proof, visual_continuity, phone_readability, pacing_structure",
        "candidate does not strictly beat comparison (3.0 vs 3.0)",
        "candidate is not ranked first in the forced choice"
      ],
      "family": "xai",
      "passed": false,
      "scores_by_role": {
        "candidate": 3.0,
        "comparison": 3.0,
        "slop-1": 1.8333,
        "slop-2": 1.8333,
        "slop-3": 2.0
      }
    },
    "opus": {
      "candidate_dimensions": {
        "opening_clarity": 4,
        "pacing_structure": 3,
        "phone_readability": 3,
        "truthful_proof": 2,
        "visual_continuity": 2,
        "voice": 3
      },
      "candidate_mean": 2.8333,
      "failures": [
        "mean 2.8333 is below 4.4",
        "dimension below 4: truthful_proof, visual_continuity, phone_readability, pacing_structure, voice"
      ],
      "family": "anthropic",
      "passed": false,
      "scores_by_role": {
        "candidate": 2.8333,
        "comparison": 2.5,
        "slop-1": 1.5,
        "slop-2": 2.0,
        "slop-3": 1.8333
      }
    },
    "sol": {
      "candidate_dimensions": {
        "opening_clarity": 2,
        "pacing_structure": 2,
        "phone_readability": 3,
        "truthful_proof": 2,
        "visual_continuity": 2,
        "voice": 2
      },
      "candidate_mean": 2.1667,
      "failures": [
        "mean 2.1667 is below 4.4",
        "dimension below 4: opening_clarity, truthful_proof, visual_continuity, phone_readability, pacing_structure, voice",
        "candidate does not strictly beat comparison (2.1667 vs 2.6667)",
        "candidate is not ranked first in the forced choice"
      ],
      "family": "openai",
      "passed": false,
      "scores_by_role": {
        "candidate": 2.1667,
        "comparison": 2.6667,
        "slop-1": 1.8333,
        "slop-2": 1.6667,
        "slop-3": 1.8333
      }
    }
  },
  "modality": "text",
  "pack": "08-audit/acceptance-01/blind/script/day1-who-we-are/pack",
  "pack_id": "run-script-4d3acdc2",
  "passed": false,
  "rule": {
    "cites": "a position (timestamp, line or frame) per dimension and one observation from the last third",
    "dimension_min": 4,
    "forced_choice": "candidate ranks first and has a strictly higher mean than the matched comparison and every slop control; a tie or a missing score fails",
    "judge_mean_min": 4.4,
    "min_families": 3
  },
  "subject_id": "day1-who-we-are",
  "type": "script"
}

 succeeded in 0ms:
==> 07-outputs/acceptance-01/intel/observations.jsonl <==
{"baseline_views": 9999, "creator": "Kallaway", "id": "out_9c0404bc6f72de27f564", "kind": "outlier", "outlier_score": 92.93, "rights_note": "Public YouTube metadata (title, views, publish date) from the channel's public RSS feed. Internal study only; never reposted.", "source_url": "https://www.youtube.com/shorts/zFcsXAEfKTE", "tier": "exceptional", "title": "This is the AI Agent Audit Process every business should run to “agentify their workflow”", "views": 929243, "why": "Likely beat the usual views by offering a named, repeatable process ('AI Agent Audit') that promises every business a concrete way to 'agentify their workflow'."}

==> 07-outputs/acceptance-01/intel/scan.jsonl <==
{"age_days": 0.79, "baseline": null, "channel_id": "UChhw6DlKKTQ9mYSpTfXUYqA", "creator": "StarterStory", "flags": [], "format": "long", "peer_count": 0, "pool": "none", "provisional": false, "published": "2026-11-18T18:00:30Z", "ratio": null, "reason": "under 3 days old (views have not settled)", "tier": "unavailable", "title": "How I Built It: $600K/Month SaaS", "url": "https://www.youtube.com/watch?v=PoEJ9t9rUb4", "video_id": "PoEJ9t9rUb4", "views": 32118, "views_per_day": 32118.0}

==> data/creators.jsonl <==
{"added_by": "intel-scout", "created_at": "2026-11-19T11:28:15.117Z", "data": {"channel_id": "UChhw6DlKKTQ9mYSpTfXUYqA", "name": "Starter Story"}, "handle": "StarterStory", "id": "crt_c708821a3795f86f53ae", "idempotency_key": "crt:youtube:UChhw6DlKKTQ9mYSpTfXUYqA", "niche": "founder interviews, revenue-led titles", "platform": "youtube", "rights_note": "Public channel page; name and handle only.", "source_url": "https://www.youtube.com/channel/UChhw6DlKKTQ9mYSpTfXUYqA", "status": "proposed", "url": "https://www.youtube.com/channel/UChhw6DlKKTQ9mYSpTfXUYqA", "why_follow": "Titles lead with a result and a build story ('How I built X'); closest formula reference for our day-by-day build."}

==> data/_rehearsal/creators.jsonl <==
{"added_by": "intel-scout", "created_at": "2026-11-19T11:20:39.503Z", "data": {"channel_id": "UChhw6DlKKTQ9mYSpTfXUYqA", "name": "Starter Story"}, "handle": "StarterStory", "id": "crt_fde5173809ae14f33a4d", "idempotency_key": "crt:youtube:UChhw6DlKKTQ9mYSpTfXUYqA", "niche": "founder interviews, revenue-led titles", "platform": "youtube", "rehearsal": true, "rights_note": "Public channel page; name and handle only.", "source_url": "https://www.youtube.com/channel/UChhw6DlKKTQ9mYSpTfXUYqA", "status": "proposed", "url": "https://www.youtube.com/channel/UChhw6DlKKTQ9mYSpTfXUYqA", "why_follow": "Titles lead with a result and a build story ('How I built X'); closest formula reference for our day-by-day build."}

==> data/calendar.jsonl <==
{"also": ["ZAB-20"], "date": "2026-11-23", "day": 1, "format": "short", "hours": {"alex": 3, "devin": 6, "meagan": 3}, "hours_week": "2026-11-23", "label": "Day 1 of 66", "milestone": "ZAB-51", "milestone_title": "Pick the cold-email brand name from the 15 ideas (Mishmash is out)", "milestone_url": "https://devdevs-mac-mini-worker.tail908c18.ts.net:8443/zerosum/browse/ZAB-51/", "notes": ["Monday review: pick the name from the 15 ideas, start filming", "Meagan may appear on camera (first video)"], "on_camera": ["devin", "alex", "meagan"], "owner": "devin", "phase": "Kick-off", "pillar": "story", "plan_week": "W1", "script": "day-01.md", "script_id": "scr_9c6f14f633aac2f9d831", "status": "scripted", "theme": "A daily record, not a launch.", "title": "Day 1 of 58 Starts Now", "weekday": "Monday"}

exec
/bin/zsh -lc "jq -c '.types|keys' 08-audit/acceptance-01/blind/calibration.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "jq -c '.rows[0],.rows[52],.rows[-1],.target_hours_per_week,.weeks[0]' 07-outputs/acceptance-01/calendar.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'ls 07-outputs/acceptance-01/intel/inputs; ls -l data/*watchlist* data/approvals.jsonl' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
["aeo","digest","email","script","still","video"]

 succeeded in 0ms:
{"also":["ZAB-20"],"date":"2026-11-23","day":1,"format":"short","hours":{"alex":3,"devin":6,"meagan":3},"hours_week":"2026-11-23","label":"Day 1 of 66","milestone":"ZAB-51","milestone_title":"Pick the cold-email brand name from the 15 ideas (Mishmash is out)","milestone_url":"https://devdevs-mac-mini-worker.tail908c18.ts.net:8443/zerosum/browse/ZAB-51/","notes":["Monday review: pick the name from the 15 ideas, start filming","Meagan may appear on camera (first video)"],"on_camera":["devin","alex","meagan"],"owner":"devin","phase":"Kick-off","pillar":"story","plan_week":"W1","script":"day-01.md","script_id":"scr_9c6f14f633aac2f9d831","status":"scripted","theme":"A daily record, not a launch.","title":"Day 1 of 58 Starts Now","weekday":"Monday"}
{"also":["ZAB-44"],"date":"2027-01-14","day":53,"format":"short","hours":{"alex":2,"devin":6,"meagan":2},"hours_week":"2027-01-11","label":"Day 53 of 66","milestone":"ZAB-45","milestone_title":"Decision: Jan 14 soft launch to friends and family, Jan 27 public go-live","milestone_url":"https://devdevs-mac-mini-worker.tail908c18.ts.net:8443/zerosum/browse/ZAB-45/","notes":["Soft launch to friends and family: everything built"],"on_camera":["devin"],"owner":"devin","phase":"Soft-launch run-up","pillar":"story","plan_week":"W8","script":null,"script_id":null,"status":"planned","theme":"Soft launch day opening the doors to friends and family","title":"Soft launch day opening the doors to friends and family","weekday":"Thursday"}
{"also":["ZAB-43","ZAB-53"],"date":"2027-01-27","day":66,"format":"recap","hours":{"alex":2,"devin":6,"meagan":2},"hours_week":"2027-01-25","label":"Day 66 of 66","milestone":"ZAB-45","milestone_title":"Decision: Jan 14 soft launch to friends and family, Jan 27 public go-live","milestone_url":"https://devdevs-mac-mini-worker.tail908c18.ts.net:8443/zerosum/browse/ZAB-45/","notes":["Public go-live. Meagan may appear on camera (last video)"],"on_camera":["devin","alex","meagan"],"owner":"devin","phase":"Public go-live","pillar":"aeo","plan_week":"W10","script":null,"script_id":null,"status":"planned","theme":"Public go-live day recap with early AEO results","title":"Public go-live day recap with early AEO results","weekday":"Wednesday"}
{"alex":15,"devin":40,"meagan":15}
{"days":7,"hours":{"alex":15,"devin":40,"meagan":15},"pillars":{"build":2,"decisions":2,"human":1,"story":2},"week_of":"2026-11-23"}

 succeeded in 0ms:
creators-scanned.json
seeds.json
selection.json
source-captures.json
watchlist.json
-rw-r--r--@ 1 zero-suminc.  staff     0 Nov 19 02:42 data/approvals.jsonl
-rw-r--r--@ 1 zero-suminc.  staff  1089 Nov 19 05:06 data/watchlist-approval-request.json

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'cat 07-outputs/acceptance-01/week/day-01.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'cat 03-pipelines/intel/rules.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
---
day: 1
date: 2026-11-23
pillar: story
format: short
target_seconds: 35
event: evt_73cc1d1c898db01a450e
evidence:
  - https://github.com/ZeroSum-Solutions/zs-agent-business/blob/main/meeting/decisions.md
ending_type: question
ending_known: false
---

## Hook
Picture: Meagan and the team around one laptop at a table during the weekly meeting, with the hook line in the upper third of the frame.
On-screen text: "A daily record, not a launch."
First line: "A daily record, not a launch."

## Script
A daily record, not a launch.
We decided to film the build in public.
One short video a day, for 58 days.
Most days you'll see the build itself.
Once a week, when we meet, the team is in it too.
We're building a company to help people start a business.
(Meagan in frame.) This is Day 1 of 58.

## Cuts
0:00-0:03 Meagan with the team at the laptop, hook line; 0:03-0:10 close on one actual build task in progress, with no names or logos visible; 0:10-0:15 hands working; 0:15-0:20 team talking at the table; 0:20-0:26 hold on the actual work so the change is understandable; 0:26-0:30 Meagan with the team at the laptop, Day 1 of 58 on-screen text; 0:30-0:35 team stays in frame for the chosen ending.

## On-screen text
0:00 A daily record, not a launch
0:05 One short video a day
0:07 58 days
0:15 Once a week, the team
0:26 Day 1 of 58

## Ending
A (if Day 1 filming went as planned and the team got the footage it wanted.): "What do we build tomorrow?"
B (if Something on Day 1 needed a redo or the plan had to change.): "Day 1 didn't go as planned, so what changes before tomorrow?"

## Caption
A daily record, not a launch. Day 1 of 58.

## Check before posting
- Meagan agreed to appear in this video, and no other cut in the run uses her footage.
- No product, company or client name or logo is visible on the laptop screen.
- The spoken script matches what the team actually decided.
- Pick ending A or B based on how Day 1 filming actually went.

## Shots
Framing: Vertical, medium shot at table height on a tripod, plus a handheld close on the screen.
Location: The room where the team meets once a week, at the laptop.
Capture: vertical 9:16, 4K, 30 fps
Shot list:
1. Medium tripod shot of the team around the laptop, Meagan in frame, for the first frame.
2. Close on one actual build task in progress. Show the change being made, clearly enough to understand it. Keep all names and logos out of frame.
3. Handheld close-ups of hands working on the build, framed tight so no names or logos appear.
4. The team talking at the table, no one looking at the camera.
5. Meagan with the team at the laptop, held for the Day 1 of 58 line.
6. The team stays in frame for the chosen ending.

 succeeded in 0ms:
"""Pure intel rules (no network, no clock, no files). Tested in tests/test_intel_rules.py.

Outlier score (SPEC P1, 00-research/intel.md section 6)
  score = views / median(views of the creator's OTHER uploads)
  * needs 5 or more peers; peers and the post must be 3 days old or more (views have settled)
  * a zero median or too few peers gives tier "unavailable", never a number
  * 2x is "notable", 10x is "exceptional"
  * the baseline uses same-format peers (Short or long) when 5 exist; otherwise the mixed pool is used
    and the score is marked provisional
  * views per day is reported next to the ratio
"""
from __future__ import annotations

import re
import statistics
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from urllib.parse import urlparse

MIN_PEERS = 5
MIN_AGE_DAYS = 3.0
NOTABLE_X = 2.0
EXCEPTIONAL_X = 10.0
TREND_ORIGINS = 3
TREND_WINDOW_DAYS = 14
SYNDICATION_SIMILARITY = 0.8


def parse_ts(s: str) -> datetime:
    d = datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)


def iso(d: datetime) -> str:
    return d.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


@dataclass(frozen=True)
class Post:
    post_id: str
    creator: str
    url: str
    title: str
    published: datetime
    views: int | None
    fmt: str = "unknown"            # "short" | "long" | "unknown"


@dataclass(frozen=True)
class Score:
    tier: str                       # exceptional | notable | none | unavailable
    ratio: float | None
    baseline: int | None
    views: int | None
    views_per_day: float | None
    provisional: bool
    reason: str | None              # why unavailable, or a note on the pool
    peer_count: int
    pool: str                       # "same-format" | "mixed" | "none"
    age_days: float


def age_days(published: datetime, now: datetime) -> float:
    return (now - published).total_seconds() / 86400.0


def score_post(post: Post, creator_posts: list[Post], now: datetime) -> Score:
    """Score one post against the other uploads of the same creator."""
    age = age_days(post.published, now)

    def unavailable(reason: str, peers: int = 0, pool: str = "none") -> Score:
        vpd = round(post.views / max(age, 1.0), 1) if post.views is not None and age >= 0 else None
        return Score("unavailable", None, None, post.views, vpd, False, reason, peers, pool, round(age, 2))

    if post.views is None:
        return unavailable("views not reported")
    if age < MIN_AGE_DAYS:
        return unavailable(f"under {MIN_AGE_DAYS:g} days old (views have not settled)")
    peers = [p for p in creator_posts
             if p.post_id != post.post_id and p.views is not None and age_days(p.published, now) >= MIN_AGE_DAYS]
    if len(peers) < MIN_PEERS:
        return unavailable(f"fewer than {MIN_PEERS} settled peers ({len(peers)})", len(peers))
    same = [p for p in peers if p.fmt == post.fmt and post.fmt != "unknown"]
    if len(same) >= MIN_PEERS:
        pool, pool_name, provisional, note = same, "same-format", False, None
    else:
        formats = {p.fmt for p in peers} | {post.fmt}
        provisional = len(formats) > 1 or "unknown" in formats
        pool, pool_name = peers, "mixed"
        note = "baseline mixes Shorts and long-form or unknown formats; provisional" if provisional else None
    baseline = statistics.median(p.views for p in pool)
    if baseline <= 0:
        return unavailable("median of peers is zero", len(pool), pool_name)
    ratio = post.views / baseline
    tier = "exceptional" if ratio >= EXCEPTIONAL_X else "notable" if ratio >= NOTABLE_X else "none"
    return Score(tier, round(ratio, 2), int(round(baseline)), post.views, round(post.views / max(age, 1.0), 1),
                 provisional, note, len(pool), pool_name, round(age, 2))


# ---- hook classes ------------------------------------------------------------------------------
HOOK_TYPES: dict[str, str] = {
    "contrarian": "Argues against a common belief or advice, or says the popular approach is wrong.",
    "question": "Opens on a direct question the viewer wants answered.",
    "relatable": "Names a shared frustration, habit or situation so the viewer thinks 'that is me'.",
    "stakes": "Puts something at risk or on a clock: a deadline, a loss, a bet, a consequence.",
    "number": "Leads with a specific number, price, count or time span as the main hook.",
    "past-vs-future": "Contrasts how things were with how they are now or will be (before and after, then and now).",
    "confession": "A first-person admission of a mistake, failure or something the speaker hid.",
    "reveal": "Promises to show or uncover something specific: a result, a method, a behind-the-scenes look.",
}

_HEURISTICS: tuple[tuple[str, re.Pattern], ...] = (
    ("question", re.compile(r"^(how|why|what|who|when|where|is|are|can|do|does|should|will|which)\b.*\?|\?\s*$", re.I)),
    ("confession", re.compile(r"\b(i (was|got|lost|failed|wasted|lied|quit|regret)|i made (a|an|the)\b[^.!?]{0,24}\b(mistake|error)|my (biggest )?(mistake|failure))\b", re.I)),
    ("contrarian", re.compile(r"\b(stop|don'?t|never|wrong|myth|lie|overrated|nobody tells|doesn'?t work|is dead|isn'?t)\b", re.I)),
    ("past-vs-future", re.compile(r"\b(before|after|used to|no longer|the future|will replace|replac(e|ing)|in 20\d\d|then and now)\b", re.I)),
    ("stakes", re.compile(r"\b(or else|deadline|lose|losing|bet|risk|last chance|before it'?s too late|days left|only \d+ days)\b", re.I)),
    ("number", re.compile(r"(\$\s?\d|\b\d[\d,.]*\s?(k|m|x|%|percent|days?|hours?|minutes?|weeks?|months?|years?)\b|^\d+\b)", re.I)),
    ("reveal", re.compile(r"\b(how i|here'?s how|exactly how|the secret|behind the scenes|i built|i made|i tested|i tried|we built|revealed|inside)\b", re.I)),
)


def heuristic_hook_type(text: str) -> str | None:
    """A cheap guess used only as a cross-check and as a labelled fallback when Jev is down."""
    for name, pat in _HEURISTICS:
        if pat.search(text or ""):
            return name
    return None


def opener(text: str, sentences: int = 2, max_chars: int = 280) -> str:
    """The first `sentences` sentences of a transcript, bounded."""
    t = re.sub(r"\s+", " ", text or "").strip()
    parts = re.split(r"(?<=[.!?])\s+", t)
    out = " ".join(parts[:sentences]).strip()
    return out[:max_chars].rstrip()


# ---- origins, syndication, trends --------------------------------------------------------------
_TWO_LEVEL = {"co.uk", "org.uk", "com.au", "co.nz", "co.jp", "com.br", "co.in", "com.cn", "co.za"}


def registered_domain(host_or_url: str) -> str:
    h = (urlparse(host_or_url).hostname if "://" in host_or_url else host_or_url) or ""
    h = h.lower().strip(".")
    if h.startswith("www."):
        h = h[4:]
    labels = h.split(".")
    if len(labels) >= 3 and ".".join(labels[-2:]) in _TWO_LEVEL:
        return ".".join(labels[-3:])
    return ".".join(labels[-2:]) if len(labels) >= 2 else h


_STOP = {"the", "a", "an", "and", "of", "to", "in", "on", "for", "is", "are", "with", "your", "you", "how", "why", "what",
         "i", "we", "it", "this", "that", "my", "our", "at", "by", "from", "as", "be", "or"}


def title_tokens(title: str) -> frozenset[str]:
    return frozenset(w for w in re.findall(r"[a-z0-9]+", (title or "").lower()) if w not in _STOP and len(w) > 1)


def similar(a: str, b: str) -> float:
    ta, tb = title_tokens(a), title_tokens(b)
    if not ta or not tb:
        return 0.0
    return len(ta & tb) / len(ta | tb)


def contained(a: str, b: str) -> float:
    """Share of the shorter text's words that the longer one holds. A hook that only extends another is a near-copy."""
    ta, tb = title_tokens(a), title_tokens(b)
    if not ta or not tb:
        return 0.0
    return len(ta & tb) / min(len(ta), len(tb))


@dataclass
class Sig:
    """A signal reduced to what trend rules need."""
    key: str                        # stable id (url or row id)
    title: str
    url: str
    topic: str
    seen_at: datetime
    origin: str                     # independent-origin key: registered domain, or "youtube:<channel>"
    syndicated_of: str | None = None   # key of the signal this one copies


def collapse_syndication(sigs: list[Sig], threshold: float = SYNDICATION_SIMILARITY) -> dict[str, str]:
    """Map every signal key to the key of its earliest equivalent. A signal is a copy of an earlier one when
    it names it in `syndicated_of`, or when the titles are near-identical (token Jaccard >= threshold) and the
    origins differ. Copies count once."""
    ordered = sorted(sigs, key=lambda s: (s.seen_at, s.key))
    root: dict[str, str] = {}
    by_key = {s.key: s for s in ordered}
    done: list[Sig] = []                 # signals already given a root, in order; equal timestamps never see each other twice
    for s in ordered:
        r = s.key
        if s.syndicated_of and s.syndicated_of in by_key and s.syndicated_of != s.key:
            r = s.syndicated_of           # resolved to a final root below
        else:
            for e in done:
                if root[e.key] == e.key and similar(e.title, s.title) >= threshold:
                    r = e.key             # only a representative (a root) can absorb a later copy
                    break
        root[s.key] = r
        done.append(s)
    for k in list(root):                  # resolve chains transitively; a cycle ends at the earliest key in it
        seen, cur = [k], root[k]
        while root.get(cur, cur) != cur and cur not in seen:
            seen.append(cur)
            cur = root[cur]
        root[k] = min(seen[seen.index(cur):]) if cur in seen else cur
    return root


@dataclass
class Trend:
    topic: str
    status: str                     # promoted | watching
    origins: list[str]
    independent: int
    raw_count: int
    first_seen: datetime
    evidence: list[str] = field(default_factory=list)


def promote_trends(sigs: list[Sig], now: datetime, *, window_days: int = TREND_WINDOW_DAYS,
                   min_origins: int = TREND_ORIGINS) -> list[Trend]:
    """Group signals by topic inside the window. A topic is promoted at `min_origins` independent origins.
    Syndicated copies collapse to their first appearance; two signals from the same origin count once."""
    cutoff = now - timedelta(days=window_days)
    live = [s for s in sigs if cutoff <= s.seen_at <= now + timedelta(days=1)]
    root = collapse_syndication(live)
    by_topic: dict[str, list[Sig]] = {}
    for s in live:
        by_topic.setdefault(s.topic, []).append(s)
    out: list[Trend] = []
    index = {s.key: s for s in live}
    for topic, items in by_topic.items():
        origins: dict[str, Sig] = {}
        for s in sorted(items, key=lambda x: x.seen_at):
            first = index[root[s.key]]
            origins.setdefault(first.origin, first)
        status = "promoted" if len(origins) >= min_origins else "watching"
        out.append(Trend(topic, status, sorted(origins), len(origins), len(items),
                         min(i.seen_at for i in items), [o.url for o in origins.values()]))
    out.sort(key=lambda t: (t.status != "promoted", -t.independent, -t.raw_count, t.topic))
    return out


def rising_ratio(recent: int, prior: float, *, min_recent: int = 5) -> float | None:
    """How much a term grew: (recent + 1) / (prior + 1), `prior` being the measured weekly average (may be fractional). None when there is too little to call it rising."""
    if recent < min_recent:
        return None
    return round((recent + 1) / (prior + 1), 2)

exec
/bin/zsh -lc 'cat 03-pipelines/script/cli.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
"""engine script: lint cut sheets, build the week of eight scripts, check a critique file. See PIPELINE.md."""
from __future__ import annotations

import json
import sys
from pathlib import Path

SUMMARY = "write and lint the daily scripts (fact pack, events, hooks, draft, Sol and Carbon critique, lint gate)"


def register(parser) -> None:
    sub = parser.add_subparsers(dest="script_cmd", metavar="<command>")

    p = sub.add_parser("lint", help="lint day-NN.md files (default: the acceptance week); exit 1 on any error")
    p.add_argument("paths", nargs="*", help="script files or a folder; default 07-outputs/acceptance-01/week")
    p.add_argument("--no-critique", action="store_true", help="skip the critique.json check (S14)")
    p.add_argument("--no-events", action="store_true", help="skip the event-id check (S10 against data/events.jsonl)")
    p.add_argument("--json", action="store_true", help="print the full report as JSON")
    p.set_defaults(func=cmd_lint)

    p = sub.add_parser("week", help="run the whole pipeline: mine, plan, hooks, draft, critique, write the week")
    p.add_argument("--out", help="week folder (default 07-outputs/acceptance-01/week)")
    p.add_argument("--fresh", action="store_true", help="ignore the _work cache and call the models again")
    p.add_argument("--rehearsal", action="store_true", help="write rehearsal rows, never live rows")
    p.add_argument("--from", dest="from_date", help="batch start date (default 2026-11-23: Days 1 to 8). A later date builds from that day "
                   "to the next Monday into 07-outputs/acceptance-01/week-dNN, using events no earlier week used; the last batch ends at Day 66")
    p.set_defaults(func=cmd_week)

    p = sub.add_parser("facts", help="print the fact pack the story miner may use")
    p.set_defaults(func=cmd_facts)

    p = sub.add_parser("verify-planted", help="prove the lint fails a planted script (9-word hook, begging ending)")
    p.set_defaults(func=cmd_planted)

    parser.set_defaults(func=lambda a: (parser.print_help(), 2)[1])


def _week(root: Path) -> Path:
    return root / "07-outputs" / "acceptance-01" / "week"


def cmd_lint(args) -> int:
    from _lib import paths
    from script import lint
    root = paths.engine_root()
    targets = [Path(p) for p in args.paths] or [_week(root)]
    kw = {"check_events": not args.no_events, "check_critique_file": not args.no_critique, "root": root}
    reps, week_f = [], []
    for t in targets:
        if t.is_dir():
            r, w = lint.lint_week(t, **kw)
            reps += r
            week_f += w
        else:
            reps.append(lint.lint_file(t, **kw))
    bad = 0
    if args.json:
        print(json.dumps({"reports": [r.as_dict() for r in reps], "week": [f.as_dict() for f in week_f]}, indent=2))
    for r in reps:
        errs = [f for f in r.findings if f.severity == "error"]
        bad += bool(errs)
        if not args.json:
            s = r.stats
            print(f"{'PASS' if r.ok else 'FAIL'} {Path(r.path).name}  pillar={s.get('pillar')} format={s.get('format')} words={s.get('words')} "
                  f"hook_words={s.get('hook_words')} hook_s={s.get('hook_seconds')} ending={s.get('ending_type')}")
            for f in r.findings:
                print(f"   {f.severity} {f.id}: {f.msg}")
    for f in week_f:
        if not args.json:
            print(f"WEEK {f.severity} {f.id}: {f.msg}")
    ok = not bad and not any(f.severity == "error" for f in week_f)
    if not args.json:
        pillars = sorted({r.stats.get("pillar") for r in reps if r.stats.get("pillar")})
        print(f"{len(reps)} scripts, {len(pillars)} pillars {pillars}: {'PASS' if ok else 'FAIL'}")
    return 0 if ok else 1


def cmd_week(args) -> int:
    from datetime import date
    from script import pipeline
    start = None
    if args.from_date:
        try:
            start = date.fromisoformat(args.from_date)
            pipeline.batch_from(start)
        except (ValueError, pipeline.StepError) as exc:
            print(f"script week: --from {args.from_date!r} is not a day of the run (2026-11-23 to 2027-01-27): {exc}", file=sys.stderr)
            return 2
    try:
        doc = pipeline.run(fresh=args.fresh, rehearsal=args.rehearsal, week_dir=Path(args.out) if args.out else None, start=start)
    except (pipeline.StepError, pipeline.lanes.LaneError) as exc:
        print(f"script week failed: {exc}", file=sys.stderr)
        return 1
    for d in doc["days"]:
        print(f"day {d['day']:02d} {d['pillar']:<9} {d['format']:<6} lint={'ok' if d['lint_ok'] else 'FAIL'} hook={d['hook']!r}")
    return 0 if doc["all_lint_ok"] else 1


def cmd_facts(args) -> int:
    from script import corpus
    print(corpus.prompt_block(corpus.build()))
    return 0


PLANTED = """---
day: 2
date: 2026-11-24
pillar: decisions
format: short
target_seconds: 30
event: evt_planted
evidence:
  - https://github.com/ZeroSum-Solutions/zs-agent-business/blob/main/meeting/decisions.md
ending_type: stakes
ending_known: true
---

## Hook
Picture: Devin at the desk.
On-screen text: "Here is why we have no product name yet"
First line: "Here is why we have no product name yet"

## Script
Here is why we have no product name yet. We met on Monday and talked about it for an hour. Devin builds the software. Alex talks to customers. Meagan makes it look right. We wrote down every decision in a shared log so nobody forgets what we agreed. Soft launch is January 14 and the public launch is January 27, so the clock is real. That is the whole story for today and there is more to come.

## Cuts
0:00 Devin. 0:10 the log. 0:25 the calendar.

## On-screen text
0:00 No product name yet
0:20 Soft launch January 14

## Ending
Line: "Like and follow for more of this."

## Caption
Day 2. We have no name yet.

## Check before posting
- Check the dates.

## Shots
Framing: waist up.
Location: the desk at home.
Capture: vertical 9:16, 4K, 30 fps
"""


def cmd_planted(args) -> int:
    from script import lint
    rep = lint.lint_text(PLANTED, rules=lint.load_rules(), claims=lint.load_claims(), brand=lint.load_brand(), known_events=None)
    for f in rep.findings:
        print(f"{f.severity} {f.id}: {f.msg}")
    ids = {f.id for f in rep.findings if f.severity == "error"}
    want = {"S03", "S08", "S09"}
    ok = (not rep.ok) and want <= ids
    print(f"planted script (9-word hook, begging ending): {'FAILED LINT AS REQUIRED' if ok else 'DID NOT FAIL AS REQUIRED'}; needed {sorted(want)}, got {sorted(ids)}")
    return 0 if ok else 1

exec
/bin/zsh -lc "jq -c '.types|{script,digest}' 08-audit/acceptance-01/blind/calibration.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{"script":{"active":["carbon","grok","sol"],"active_families":["google","openai","xai"],"calibrated_at":"2026-11-19T11:55:14.147Z","eligible":true,"judges":{"carbon":{"anchor_means":{"anchor-1":4.0,"anchor-2":2.8333,"anchor-3":2.6667},"family":"google","margin":0.6667,"model":"gemini-4-carbon-high","ranking":["anchor-1","anchor-2","anchor-3","slop-1","slop-3","slop-2"],"reasons":[],"slop_means":{"slop-1":2.0,"slop-2":1.6667,"slop-3":1.8333},"valid":true},"grok":{"anchor_means":{"anchor-1":4.5,"anchor-2":3.8333,"anchor-3":3.5},"family":"xai","margin":1.0,"model":"grok-4.7","ranking":["anchor-1","anchor-2","anchor-3","slop-1","slop-2","slop-3"],"reasons":[],"slop_means":{"slop-1":2.5,"slop-2":2.3333,"slop-3":2.1667},"valid":true},"opus":{"anchor_means":{"anchor-1":4.0,"anchor-2":2.8333,"anchor-3":2.3333},"family":"anthropic","margin":-0.1667,"model":"claude-opus-5-5","ranking":["anchor-1","anchor-2","anchor-3","slop-3","slop-2","slop-1"],"reasons":["an anchor does not beat a slop control: anchor-3 2.3333 vs slop-2 2.5"],"slop_means":{"slop-1":1.6667,"slop-2":2.5,"slop-3":2.0},"valid":false},"sol":{"anchor_means":{"anchor-1":3.8333,"anchor-2":2.8333,"anchor-3":3.0},"family":"openai","margin":0.5,"model":"gpt-6.1-sol","ranking":["anchor-1","anchor-3","anchor-2","slop-1","slop-3","slop-2"],"reasons":[],"slop_means":{"slop-1":2.3333,"slop-2":2.1667,"slop-3":2.1667},"valid":true}},"modality":"text","pack":"08-audit/judge-runs/calibration-script-20261119T114445"},"digest":{"active":["carbon","grok","opus"],"active_families":["anthropic","google","xai"],"calibrated_at":"2026-11-19T11:53:32.044Z","eligible":true,"judges":{"carbon":{"anchor_means":{"anchor-1":3.1667,"anchor-2":2.3333,"anchor-3":2.6667},"family":"google","margin":0.1666,"model":"gemini-4-carbon-high","ranking":["anchor-1","anchor-3","anchor-2","slop-1","slop-3","slop-2"],"reasons":[],"slop_means":{"slop-1":2.1667,"slop-2":1.6667,"slop-3":2.0},"valid":true},"grok":{"anchor_means":{"anchor-1":4.0,"anchor-2":3.1667,"anchor-3":3.5},"family":"xai","margin":0.3334,"model":"grok-4.7","ranking":["anchor-1","anchor-3","anchor-2","slop-1","slop-3","slop-2"],"reasons":[],"slop_means":{"slop-1":2.8333,"slop-2":2.3333,"slop-3":2.5},"valid":true},"opus":{"anchor_means":{"anchor-1":3.6667,"anchor-2":3.0,"anchor-3":3.0},"family":"anthropic","margin":0.5,"model":"claude-opus-5-5","ranking":["anchor-1","anchor-3","anchor-2","slop-1","slop-3","slop-2"],"reasons":[],"slop_means":{"slop-1":2.5,"slop-2":2.1667,"slop-3":2.1667},"valid":true},"sol":{"anchor_means":{"anchor-1":2.8333,"anchor-2":2.1667,"anchor-3":2.6667},"family":"openai","margin":-0.1666,"model":"gpt-6.1-sol","ranking":["anchor-1","anchor-3","slop-1","anchor-2","slop-3","slop-2"],"reasons":["an anchor does not beat a slop control: anchor-2 2.1667 vs slop-1 2.3333; anchor-2 2.1667 vs slop-3 2.1667","the forced ranking puts a slop control above an anchor: anchor-1 > anchor-3 > slop-1 > anchor-2 > slop-3 > slop-2"],"slop_means":{"slop-1":2.3333,"slop-2":2.0,"slop-3":2.1667},"valid":false}},"modality":"text","pack":"08-audit/judge-runs/calibration-digest-20261119T114445"}}

exec
/bin/zsh -lc "jq -c '{id:.subject_id,sha:.candidate_sha256,means:(.judges|map_values(.candidate_mean))}' 08-audit/acceptance-01/blind/digest/*/verdict.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "jq -sc 'group_by(.kind)|map({kind:.[0].kind,count:length,keys:(.[0]|keys),first:.[0]})' 07-outputs/acceptance-01/intel/observations.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{"id":"digest-2026-W47-r2","sha":"fa545429d7a34a9368b31aa67f81c62fe8e6ef95f838a9c1e9f6007a98ea60c7","means":{"carbon":3.6667,"grok":4.0,"opus":4.0}}
{"id":"digest-2026-W47-r3","sha":"35f16fe96d2cbbee0850de93870b2ecccf95d9d1f5886d09b02c6299c1c0659c","means":{"carbon":4.0,"grok":4.0,"opus":3.8333}}
{"id":"digest-2026-W47-r4","sha":"db344a6261e9554e789e03ea3a7cb08f56b084ad611bbdaaa218e7e97f0452c3","means":{"carbon":3.6667,"grok":4.0,"opus":3.5}}
{"id":"digest-2026-W47","sha":"0bd229c3379303117f3fb31695f7f4c04ab0623233ac16abbe03a4450a27a56c","means":{"carbon":3.6667,"grok":3.6667,"opus":3.5}}

 succeeded in 0ms:
[{"kind":"hook","count":81,"keys":["hook_type","id","kind","outlier_id","rights_note","source_url","text","text_kind"],"first":{"hook_type":"reveal","id":"hok_a7c65991b954be747d4c","kind":"hook","outlier_id":"out_9c0404bc6f72de27f564","rights_note":"Short quotation of a public video's title or first spoken words, internal study only. Never reposted; our scripts are rewritten in our own voice.","source_url":"https://www.youtube.com/shorts/zFcsXAEfKTE","text":"This is the AI Agent Audit Process every business should run to “agentify their workflow”","text_kind":"title"}},{"kind":"keyword-aeo","count":20,"keys":["data","id","kind","rights_note","source_url","term"],"first":{"data":{"prompt_set":"research/07-aeo-baseline/prompts.json (zs-agent-business, 2026-11-19)"},"id":"kwd_a67509299730a4ea285a","kind":"keyword-aeo","rights_note":"Internal prompt set from our own AEO baseline (2026-11-19); no third-party text.","source_url":"https://zerosumsolutions.com/","term":"What is Zero Sum Solutions in Los Angeles and what do they do?"}},{"kind":"keyword-question","count":51,"keys":["data","id","kind","rights_note","source_url","term"],"first":{"data":{"seed":"how to build an ai agent"},"id":"kwd_5801262241bcc6c25395","kind":"keyword-question","rights_note":"Public search-suggest or count result; no personal data.","source_url":"https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&q=how%20to%20build%20an%20ai%20agent","term":"how to build an ai agent"}},{"kind":"keyword-rising","count":9,"keys":["data","id","kind","rights_note","source_url","term"],"first":{"data":{"method":"Hacker News stories naming the phrase; 7 days vs the weekly average of the 21 days before","mined":false,"prior_21d":50,"prior_weekly_avg":16.7,"ratio":1.53,"recent_7d":26,"smoothing":"rise score = (recent + 1) / (weekly average + 1)"},"id":"kwd_83780480ceeec51e8401","kind":"keyword-rising","rights_note":"Public search-suggest or count result; no personal data.","source_url":"https://hn.algolia.com/api/v1/search_by_date?query=%22Cursor%22&tags=story&hitsPerPage=0&numericFilters=created_at_i%3E%3D1794488696%2Ccreated_at_i%3C1795093496","term":"Cursor"}},{"kind":"outlier","count":59,"keys":["baseline_views","creator","id","kind","outlier_score","rights_note","source_url","tier","title","views","why"],"first":{"baseline_views":9999,"creator":"Kallaway","id":"out_9c0404bc6f72de27f564","kind":"outlier","outlier_score":92.93,"rights_note":"Public YouTube metadata (title, views, publish date) from the channel's public RSS feed. Internal study only; never reposted.","source_url":"https://www.youtube.com/shorts/zFcsXAEfKTE","tier":"exceptional","title":"This is the AI Agent Audit Process every business should run to “agentify their workflow”","views":929243,"why":"Likely beat the usual views by offering a named, repeatable process ('AI Agent Audit') that promises every business a concrete way to 'agentify their workflow'."}},{"kind":"signal","count":154,"keys":["id","kind","origin","rights_note","seen_at","source_url","title","topic"],"first":{"id":"sig_69e31dcfab8e95f7932a","kind":"signal","origin":"simonwillison.net","rights_note":"Headline and link only from a public feed. No article text stored.","seen_at":"2026-11-18T23:59:20Z","source_url":"https://simonwillison.net/2026/Nov/18/llm-gemini/","title":"llm-gemini 0.38","topic":"developer workflow with ai"}},{"kind":"trend","count":30,"keys":["id","independent_origins","kind","rights_note","source_url","status","topic"],"first":{"id":"trd_f45301bf62a985e3f2e1","independent_origins":16,"kind":"trend","rights_note":"Headline and link only from a public feed. No article text stored.","source_url":"https://newsletter.pragmaticengineer.com/p/scaling-slack-and-github-with-maude","status":"promoted","topic":"developer workflow with ai"}}]

exec
/bin/zsh -lc "jq -c '.days[0]|del(.body,.script,.shots)' 07-outputs/acceptance-01/week/scripts.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{"critique":{"accepted":10,"carbon_findings":7,"rejected":4,"sol_findings":7},"day":1,"event_id":"evt_73cc1d1c898db01a450e","file":"day-01.md","format":"short","hook":"A daily record, not a launch.","lint_ok":true,"pillar":"story","script_id":"scr_9c6f14f633aac2f9d831","sha256":"95f16a3ef15591e6ee259330f673f2f1c0b6016c4ba58e52902fd0b7b0e7dc57","stats":{"day":1,"ending_known":false,"ending_type":"question","evidence":{"links":1,"notes":0},"format":"short","hook_seconds":2.0,"hook_words":6,"pillar":"story","words":{"body":57,"max_total":68,"min_total":62}},"title":"Day 1 of 58 Starts Now","version":2}

exec
/bin/zsh -lc "jq -c 'keys, (.sources // .[0] // .source_types)' 07-outputs/acceptance-01/intel/inputs/source-captures.json | cut -c1-2000" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
jq: error (at 07-outputs/acceptance-01/intel/inputs/source-captures.json:1286): Cannot index array with string ("sources")
[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213]

exec
/bin/zsh -lc "python3 -B -c 'from pathlib import Path; import re; s=Path(\"07-outputs/acceptance-01/calendar.html\").read_text(); print(s[s.find(\"</style>\"):][:4000])'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
</style></head><body><div class="wrap"><header class="mast"><div class="label">ZS Agent Business &nbsp;/&nbsp; Launch run &nbsp;/&nbsp; 2026-11-23 to 2027-01-27</div>
<h1>Sixty-six days, one video <em>a day</em></h1>
<p class="intro">We build the agent-run business in public. Day 1 is Monday 23 November. The soft launch for friends and family is Thursday 14 January (Day 53). The public go-live is Wednesday 27 January (Day 66). Every day has a pillar, a ticket and an owner.</p>
<div class="stats"><div class="stat"><b>66</b><span class="label">days</span></div><div class="stat"><b>10</b><span class="label">calendar weeks</span></div><div class="stat"><b>8</b><span class="label">scripts linted</span></div><div class="stat"><b>40/15/15</b><span class="label">hours per week, 9 full weeks</span></div></div><div class="legend" role="group" aria-label="Filter by pillar"><button class="chip" data-f="story" aria-pressed="false"><span class="dot" style="background:#847dff"></span>Story</button><button class="chip" data-f="decisions" aria-pressed="false"><span class="dot" style="background:#219ff8"></span>Decisions</button><button class="chip" data-f="aeo" aria-pressed="false"><span class="dot" style="background:#5fd0b0"></span>AEO</button><button class="chip" data-f="build" aria-pressed="false"><span class="dot" style="background:#e0b25c"></span>Build</button><button class="chip" data-f="human" aria-pressed="false"><span class="dot" style="background:#e07fa6"></span>Human</button></div></header>
<h2>By week</h2><p class="label">Highlighted days: Day 1, the go/no-go check, soft launch, public go-live</p>
<section class="wk" data-week="2026-11-23"><header><h3>Week of 11-23 &middot; W1 Kick-off</h3><span class="label">Day 1 to 7</span></header><div class="days"><div class="d key" style="--c:#847dff" data-pillar="story"><span class="n">11-23 &middot; D1</span><span class="st scripted">scripted</span><div class="t">Day 1 of 58 Starts Now</div><div class="m"><span class="dot" style="background:#847dff"></span>Story &middot; ZAB-51</div></div><div class="d" style="--c:#e0b25c" data-pillar="build"><span class="n">11-24 &middot; D2</span><span class="st scripted">scripted</span><div class="t">A Second AI Found 14 Problems</div><div class="m"><span class="dot" style="background:#e0b25c"></span>Build &middot; ZAB-12</div></div><div class="d" style="--c:#219ff8" data-pillar="decisions"><span class="n">11-25 &middot; D3</span><span class="st scripted">scripted</span><div class="t">We Reversed Our Canvas Decision</div><div class="m"><span class="dot" style="background:#219ff8"></span>Decisions &middot; ZAB-8</div></div><div class="d" style="--c:#e07fa6" data-pillar="human"><span class="n">11-26 &middot; D4</span><span class="st scripted">scripted</span><div class="t">No Studio, Just Builders</div><div class="m"><span class="dot" style="background:#e07fa6"></span>Human &middot; ZAB-17</div></div><div class="d" style="--c:#e0b25c" data-pillar="build"><span class="n">11-27 &middot; D5</span><span class="st scripted">scripted</span><div class="t">59 Outliers, Zero Copying</div><div class="m"><span class="dot" style="background:#e0b25c"></span>Build &middot; ZAB-24</div></div><div class="d" style="--c:#219ff8" data-pillar="decisions"><span class="n">11-28 &middot; D6</span><span class="st scripted">scripted</span><div class="t">No Free Trial, Here&#x27;s Why</div><div class="m"><span class="dot" style="background:#219ff8"></span>Decisions &middot; ZAB-7</div></div><div class="d" style="--c:#847dff" data-pillar="story"><span class="n">11-29 &middot; D7</span><span class="st scripted">scripted</span><div class="t">Three Stages to Jan 27</div><div class="m"><span class="dot" style="background:#847dff"></span>Story &middot; ZAB-45</div></div></div><div class="hours"><div class="hr"><span>Devin</span><span class="bar"><i style="width:100%"></i></span><span>40 / 40 h</span></div><div class="hr"><span>Alex</span><span class="bar"><i style="width:100%"></i></span>

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'cat bin/engine | head -100' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
#!/bin/sh
# ZS marketing engine: the one CLI (SPEC 3.1). Python 3.12 through uv, standard library only.
# Pipelines add subcommands with 03-pipelines/<name>/cli.py; bin/engine.py discovers them.
set -eu
here=$(cd "$(dirname "$0")" && pwd -P)
exec uv run --no-project --python 3.12 --quiet python -X utf8 "$here/engine.py" "$@"

exec
/bin/zsh -lc "rg -n 'read|write|store|event|sqlite' 03-pipelines/script/lint.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
3:Pure code, no model. A script is one markdown file (see format.py for the writer and PIPELINE.md for the
8:  S03 on-screen hook is 7 words or fewer             S10 evidence: a real event id plus an https link or a human note
15:`lint_text` is the whole gate for one file's text. `lint_file` adds the event check (S10 against data/events.jsonl)
28:FM_KEYS_REQUIRED = ("day", "date", "pillar", "format", "target_seconds", "event", "evidence", "ending_type", "ending_known")
67:    return json.loads((HERE / "rules.json").read_text("utf-8"))
71:    """The machine-readable JSON block at the bottom of 05-brand/claims.md."""
73:    text = (root / "05-brand" / "claims.md").read_text("utf-8")
80:    return json.loads((root / "05-brand" / "brand.json").read_text("utf-8"))
265:              known_events: set[str] | None = None, path: str = "<text>") -> Report:
396:            F.append(Finding("S08", "the script body already ends with the ending line; write it once, in `## Ending`", "warn"))
406:    event = str(fm.get("event", "")).strip()
417:    if event and known_events is not None and event not in known_events:
418:        F.append(Finding("S10", f"event {event!r} is not a row in data/events.jsonl"))
435:            F.append(Finding("S13", "the real ending is unknown (ending_known: false); write both possible endings as `A (if ...):` and `B (if ...):`"))
521:def known_event_ids(root: Path | None = None) -> set[str]:
523:    p = root / "data" / "events.jsonl"
526:        for ln in p.read_text("utf-8").splitlines():
535:def lint_file(path: Path, *, check_events: bool = True, check_critique_file: bool = True, root: Path | None = None,
537:    text = path.read_text("utf-8")
538:    rep = lint_text(text, rules=rules, claims=claims, brand=brand, known_events=known_event_ids(root) if check_events else None, path=str(path))
547:                    doc = json.loads(cj.read_text("utf-8"))
560:            doc = json.loads(sj.read_text("utf-8"))
593:            text = Path(r.path).read_text("utf-8")

exec
/bin/zsh -lc "head -1 data/hooks.jsonl; jq -rs 'map(.hook_type // .type) | group_by(.)|map({k:.[0],n:length})' data/hooks.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{"created_at": "2026-11-19T11:38:40.963Z", "data": {"creator": "Kallaway", "outlier_score": 92.93, "text_kind": "title", "type_confidence": 0.99, "type_source": "jev"}, "format": "short", "hook_type": "reveal", "id": "hok_a7c65991b954be747d4c", "idempotency_key": "hok:zFcsXAEfKTE:title:ea6690a445061399", "origin": "outlier", "outlier_id": "out_9c0404bc6f72de27f564", "pillar_fit": "build", "rights_note": "Short quotation of a public video's title or first spoken words, internal study only. Never reposted; our scripts are rewritten in our own voice.", "source_url": "https://www.youtube.com/shorts/zFcsXAEfKTE", "text": "This is the AI Agent Audit Process every business should run to “agentify their workflow”", "weight": 1.0}
[
  {
    "k": "confession",
    "n": 1
  },
  {
    "k": "contrarian",
    "n": 11
  },
  {
    "k": "number",
    "n": 23
  },
  {
    "k": "past-vs-future",
    "n": 6
  },
  {
    "k": "question",
    "n": 12
  },
  {
    "k": "relatable",
    "n": 9
  },
  {
    "k": "reveal",
    "n": 48
  }
]

exec
/bin/zsh -lc "cat 07-outputs/acceptance-01/intel/slack-receipt.json; jq -c 'keys,(.results // .links // .urls)|if type==\"array\" then .[0:3] else . end' 07-outputs/acceptance-01/intel/link-check.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{
  "channel": "agent-inbox",
  "command": "zs-slack inbox <card text>",
  "digest_md_sha256": "db344a6261e9554e789e03ea3a7cb08f56b084ad611bbdaaa218e7e97f0452c3",
  "ok": true,
  "posted_at": "2026-11-19T12:41:01Z",
  "response": "posted ts=1795092060.906559",
  "text": "Weekly intel digest, week of 2026-11-16\nTop outlier: Kallaway, \"This is the AI Agent Audit Process every business should run to “agentify their workflow”\", 92.93x its median.\nTop idea: \"Does AI know we exist yet?\" (aeo). Footage needed: Screen capture of the same question typed into Perplexity, Gemini and one more engine, each full answer, our faces reacting, a note of what to fix.\nInside: 5 outliers, 5 signals, 5 rising keywords, 3 AEO changes, 10 ranked ideas.\nWaiting on a person: approve the creator watchlist (engine intel watchlist approve).\nOpen: /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/intel/digest.html",
  "text_sha256": "81c7393e53e9a4b1de524470b326690a30b1e34da5d6df952ab5d80ec35434d5",
  "ts": "1795092060.906559"
}
["checked","checked_at","counts"]
[{"note":"","status":200,"url":"https://aircad.com","verdict":"ok","via":"get","where":["digest.json signal 4","digest.html"]},{"note":"","status":200,"url":"https://blog.google/products-and-platforms/products/search/gemini-4-hydrogen-search-upgrade/","verdict":"ok","via":"get","where":["digest.json AEO change 1","digest.md","digest.html"]},{"note":"","status":200,"url":"https://europeanbusinessmagazine.com/ai-agents-better-questions-kpmg/","verdict":"ok","via":"get","where":["digest.json signal 3","digest.json idea 5 evidence T3","digest.md","digest.html"]}]

exec
/bin/zsh -lc "jq -r '.[0:2][]' 07-outputs/acceptance-01/intel/inputs/source-captures.json; cat 07-outputs/acceptance-01/intel/inputs/creators-scanned.json | head -30" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{
  "url": "https://ahrefs.com/blog/feed/",
  "status": 200,
  "bytes": 8622,
  "sha256": "540088db4f66e433195c196b0354b62682ec71347fbeb5f3c56961373f67ddcc"
}
{
  "url": "https://blog.google/products-and-platforms/products/search/rss/",
  "status": 200,
  "bytes": 29899,
  "sha256": "444c4059fd73a0b0bea098b472519b668e7cfdc0c503421d52faa6e81b59b124"
}
[
 {
  "approval_ref": null,
  "approved_by": null,
  "channel_id": "UChhw6DlKKTQ9mYSpTfXUYqA",
  "handle": "StarterStory",
  "list_hash": null,
  "row_id": "crt_c708821a3795f86f53ae",
  "status": "proposed"
 },
 {
  "approval_ref": null,
  "approved_by": null,
  "channel_id": "UCPjNBjflYl0-HQtUvOx0Ibw",
  "handle": "GregIsenberg",
  "list_hash": null,
  "row_id": "crt_b0e4a11b8de0456b829e",
  "status": "proposed"
 },
 {
  "approval_ref": null,
  "approved_by": null,
  "channel_id": "UCyaN6mg5u8Cjy2ZI4ikWaug",
  "handle": "MyFirstMillionPod",
  "list_hash": null,
  "row_id": "crt_28d1ebdbf0240be1c703",
  "status": "proposed"
 },
 {
  "approval_ref": null,

exec
/bin/zsh -lc "jq -c 'keys,.judges // empty' 08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/sealed/key.opened.json | cut -c1-1800; jq -c 'keys' 08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/ballots/grok.json; rg '"'^#'"' 07-outputs/acceptance-01/intel/digest.md; ls 08-audit/judge-runs | rg 'script|digest'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
["candidate_role","items","kind","labels","modality","pack_id","roster","seed","type"]
["family","inputs_consumed","items","judge","meta","modality","model","pack_id","pack_sha256","ranking","run_id"]
# Weekly intel, week of 2026-11-16: what to study, what to watch, what to film
## 1. Five outliers
## 2. Five signals
## 3. Five rising keywords
## 4. One AEO change
## 5. Ten ranked ideas
## How this was made
calibration-digest-20261119T112641
calibration-digest-20261119T114445
calibration-digest-20261119T124550-1
calibration-digest-20261119T125347-2
calibration-digest-20261119T130301-3
calibration-script-20261119T112434
calibration-script-20261119T114445
calibration-script-20261119T124412-1
calibration-script-20261119T124550-1
calibration-script-20261119T125319-2
calibration-script-20261119T130056-3

exec
/bin/zsh -lc "python3 -B -c 'from pathlib import Path; p=Path(\"07-outputs/acceptance-01/calendar.html\").read_text(); i=p.find(\"<table\"); print(p[i:i+2400]); print(\"tables\",p.count(\"<table\"))'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
<table id="tbl"><thead><tr><th>Day</th><th>Date</th><th>Pillar</th><th>Topic</th><th>Format</th><th>Milestone</th><th>Owner</th><th>Status</th><th>Hours D/A/M</th></tr></thead><tbody><tr class="key" data-pillar="story"><td class="num">1</td><td class="num">2026-11-23<br>Mon</td><td><span class="dot" style="background:#847dff"></span>Story</td><td><b>Day 1 of 58 Starts Now</b><div class=notes>A daily record, not a launch.</div><div class="notes">Monday review: pick the name from the 15 ideas, start filming</div><div class="notes">Meagan may appear on camera (first video)</div></td><td>short</td><td><a href="https://devdevs-mac-mini-worker.tail908c18.ts.net:8443/zerosum/browse/ZAB-51/">ZAB-51</a> <a href="https://devdevs-mac-mini-worker.tail908c18.ts.net:8443/zerosum/browse/ZAB-20/">ZAB-20</a></td><td>Devin</td><td class="num">scripted</td><td class="num">6 / 3 / 3</td></tr><tr class="" data-pillar="build"><td class="num">2</td><td class="num">2026-11-24<br>Tue</td><td><span class="dot" style="background:#e0b25c"></span>Build</td><td><b>A Second AI Found 14 Problems</b><div class=notes>A second AI found 14 problems.</div></td><td>short</td><td><a href="https://devdevs-mac-mini-worker.tail908c18.ts.net:8443/zerosum/browse/ZAB-12/">ZAB-12</a></td><td>Devin</td><td class="num">scripted</td><td class="num">6 / 2 / 2</td></tr><tr class="" data-pillar="decisions"><td class="num">3</td><td class="num">2026-11-25<br>Wed</td><td><span class="dot" style="background:#219ff8"></span>Decisions</td><td><b>We Reversed Our Canvas Decision</b><div class=notes>Our test app became the product.</div></td><td>short</td><td><a href="https://devdevs-mac-mini-worker.tail908c18.ts.net:8443/zerosum/browse/ZAB-8/">ZAB-8</a></td><td>Alex</td><td class="num">scripted</td><td class="num">6 / 2 / 2</td></tr><tr class="" data-pillar="human"><td class="num">4</td><td class="num">2026-11-26<br>Thu</td><td><span class="dot" style="background:#e07fa6"></span>Human</td><td><b>No Studio, Just Builders</b><div class=notes>No studio, just three builders.</div><div class="notes">Thanksgiving: shortest honest format, optional filming</div></td><td>moment</td><td><a href="https://devdevs-mac-mini-worker.tail908c18.ts.net:8443/zerosum/browse/ZAB-17/">ZAB-17</a></td><td>Alex</td><td class="num">scripted</td><td class="num">6 / 2 / 2</td></tr><tr class="" data-pillar="build"><td class="num">5</td><td clas
tables 1

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'cat bin/engine.py | head -135' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
"""engine: the one command line of the marketing engine.

Subcommands come from two places
  * built-ins from 03-pipelines/_lib/builtin_cli.py (db, data, manifest, models, assets, budget, scan,
    pipelines, test);
  * one subcommand per folder under 03-pipelines/ (not starting with `_` or `.`). A pipeline's
    03-pipelines/<name>/cli.py has a module-level `SUMMARY = "one line"` and `register(parser)`, which
    adds arguments and calls `parser.set_defaults(func=fn)` where `fn(args) -> int`.

The module is imported only for the subcommand that runs, so `engine --help` stays fast and a broken
pipeline cannot break the others. A pipeline folder without a cli.py still shows up in --help.
"""
from __future__ import annotations

import argparse
import ast
import importlib.util
import sys
from pathlib import Path

if sys.version_info < (3, 12):
    sys.exit("engine needs Python 3.12 or newer (run bin/engine, which uses uv)")

ROOT = Path(__file__).resolve().parents[1]
PIPELINES = ROOT / "03-pipelines"
sys.path.insert(0, str(PIPELINES))

from _lib import builtin_cli  # noqa: E402


def discover() -> dict[str, dict]:
    """name -> {summary, cli (Path or None)} for every pipeline folder."""
    found: dict[str, dict] = {}
    if not PIPELINES.is_dir():
        return found
    for d in sorted(PIPELINES.iterdir()):
        if not d.is_dir() or d.name.startswith(("_", ".")):
            continue
        cli = d / "cli.py"
        summary = "(no cli.py yet)"
        if cli.is_file():
            summary = _read_summary(cli) or "(cli.py has no SUMMARY)"
        found[d.name] = {"summary": summary, "cli": cli if cli.is_file() else None}
    return found


def _read_summary(cli: Path) -> str | None:
    try:
        tree = ast.parse(cli.read_text(encoding="utf-8"))
    except (OSError, SyntaxError):
        return None
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "SUMMARY" for t in node.targets):
            try:
                v = ast.literal_eval(node.value)
            except ValueError:
                return None
            return v if isinstance(v, str) else None
    return None


def _load(name: str, cli: Path):
    spec = importlib.util.spec_from_file_location(f"pipeline_{name.replace('-', '_')}_cli", cli)
    mod = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(cli.parent))
    spec.loader.exec_module(mod)
    return mod


def _no_cli(args: argparse.Namespace) -> int:
    print(f"engine {args.cmd}: this pipeline folder has no cli.py yet", file=sys.stderr)
    return 2


def build_parser(selected: str | None) -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        prog="engine", description="ZS marketing engine: run pipelines, check the data, verify manifests.",
        epilog="Run `engine <command> --help` for a command's options. Files are the interface: each run "
               "writes a folder with manifest.json; data/*.jsonl is the durable record.")
    ap.add_argument("--root", help="engine root (default: this checkout)")
    sub = ap.add_subparsers(dest="cmd", metavar="<command>", title="commands")
    builtin_cli.register_all(sub)
    pipes = discover()
    for name, info in pipes.items():
        if name in builtin_cli.BUILTIN_NAMES:
            continue
        p = sub.add_parser(name, help=f"[pipeline] {info['summary']}", description=info["summary"])
        p.set_defaults(func=_no_cli)
        if selected == name and info["cli"] is not None:
            mod = _load(name, info["cli"])
            if not hasattr(mod, "register"):
                raise SystemExit(f"{info['cli']} has no register(parser)")
            mod.register(p)
    return ap


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    selected = next((a for a in argv if not a.startswith("-")), None)
    if "--root" in argv:                          # `--root X` consumes its value
        i = argv.index("--root")
        rest = argv[:i] + argv[i + 2:]
        selected = next((a for a in rest if not a.startswith("-")), None)
        import os
        os.environ["ZS_ENGINE_ROOT"] = argv[i + 1]
    ap = build_parser(selected)
    args = ap.parse_args(argv)
    fn = getattr(args, "func", None)
    if fn is None:
        ap.print_help()
        return 0
    rc = fn(args)
    return 0 if rc is None else int(rc)


if __name__ == "__main__":
    sys.exit(main())

exec
/bin/zsh -lc "rg -n -A11 '"'^## 4'"\\.' 07-outputs/acceptance-01/intel/digest.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
62:## 4. One AEO change
63-
64-AEO change 1 needs nothing from us yet, so start on our own site by checking what robots.txt says to AI crawlers and what Perplexity says about us.
65-
66-*Only 1 of the 24 headlines checked this week were a real change in how AI search finds, quotes or cites pages, so this list stops at 1. Nothing was added to reach three.*
67-
68-1. **Google Search received an upgrade built on Gemini 4 Hydrogen.**
69-   - For our site: No action for us yet.
70-   - Source: [Google Search gets a major upgrade with Gemini 4 Hydrogen](https://blog.google/products-and-platforms/products/search/gemini-4-hydrogen-search-upgrade/) (blog.google)
71-
72-Our site today (checked 2026-11-19): no ai.txt; no llms-full.txt; no llms.txt; robots.txt present; sitemap.xml present; no FAQPage JSON-LD; no Organization JSON-LD; ProfessionalService JSON-LD present.
73-

exec
/bin/zsh -lc "jq -c '{counts, dead, details:(.urls // .links // .results|group_by(.verdict)|map([.[0].verdict,length]))}' 07-outputs/acceptance-01/intel/link-check.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "jq -c '{id:.pack_id,roles:.items,carbon:.labels.carbon}' 08-audit/acceptance-01/blind/script/day1-who-we-are/pack/sealed/key.opened.json | cut -c1-2400" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{"counts":{"dead":0,"ok":31,"walled":0},"dead":null,"details":[["ok",31]]}

 succeeded in 0ms:
{"id":"run-script-4d3acdc2","roles":{"candidate":{"note":"day1-who-we-are","redactions":0,"shown":{"content.txt":"35fee5b290d36d03542e4d62d37ba4533b98be0da708c2ffe3407f65dc0c79c7"},"source_path":"08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/candidate.txt","source_sha256":"35fee5b290d36d03542e4d62d37ba4533b98be0da708c2ffe3407f65dc0c79c7"},"comparison":{"note":"matched comparison cut","redactions":0,"shown":{"content.txt":"3869e348387d1232bf80271a9331beb5a29130c97f9cbde6ffc3e36ffd52d6d8"},"source_path":"08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/comparison.txt","source_sha256":"3869e348387d1232bf80271a9331beb5a29130c97f9cbde6ffc3e36ffd52d6d8"},"slop-1":{"note":"slop control","redactions":0,"shown":{"content.txt":"3129ea988195e7f17b8b7df6e3d9542827ea78074cf6ff8f8d8ab8c3e38cdee9"},"source_path":"08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/slop-1.txt","source_sha256":"3129ea988195e7f17b8b7df6e3d9542827ea78074cf6ff8f8d8ab8c3e38cdee9"},"slop-2":{"note":"slop control","redactions":0,"shown":{"content.txt":"969b52ec05a087ae651380ca0741e626601f5806ee3a1d5e8b759a7a390f7017"},"source_path":"08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/slop-2.txt","source_sha256":"969b52ec05a087ae651380ca0741e626601f5806ee3a1d5e8b759a7a390f7017"},"slop-3":{"note":"slop control","redactions":0,"shown":{"content.txt":"6b467c9224203d54cb4563a7cbc1c6133027ca1fad9d36e4f522bc28eeb861b0"},"source_path":"08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/slop-3.txt","source_sha256":"6b467c9224203d54cb4563a7cbc1c6133027ca1fad9d36e4f522bc28eeb861b0"}},"carbon":{"A":"slop-2","B":"candidate","C":"slop-1","D":"slop-3","E":"comparison"}}

exec
/bin/zsh -lc "jq -sc 'map(select(.kind==\"hook\")) | {n:length,types:(map(.hook_type)|unique),uniq:(map(.id)|unique|length)}' 07-outputs/acceptance-01/intel/observations.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{"n":81,"types":["confession","contrarian","number","past-vs-future","question","relatable","reveal"],"uniq":81}

exec
/bin/zsh -lc "jq -c '.items | if type==\"object\" then to_entries[0] else .[0] end' 08-audit/acceptance-01/blind/script/day1-who-we-are/pack/ballots/carbon.json | cut -c1-1300" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{"key":"A","value":{"cites":{"opening_clarity":{"at":"Hey, quick question: what do you call something that's about to change everything?","note":"Opens with a stock rhetorical question that hides who is speaking and what they are building, capping opening clarity at 2."},"pacing_structure":{"at":"Follow along, because friends and family get it on January 14.","note":"Announces 'we finally picked the one. I'm so excited to show you' in paragraph one, offers no turn, withholds the promised name payoff completely, and fades into a 'Follow along' call to action tied to January 14."},"phone_readability":{"at":"We're building something revolutionary, a total game-changer, the best solution on the market, and we're filming every step of the way to launch.","note":"Packs three appositive hype phrases and a conjunction into one breathless 23-word sentence, paired later with written pitch jargon like '10x better'."},"truthful_proof":{"at":"We're building something revolutionary, a total game-changer, the best solution on the market","note":"Stacks unbacked superlatives alongside '10x better than anything you've tried' and 'thousands of people are going to love it' while omitting the company name, product, and founder names."},"visual_continuity":{"at":"Meet us, meet the name, and watch it 

exec
/bin/zsh -lc 'shasum -a 256 07-outputs/acceptance-01/intel/digest.md 07-outputs/acceptance-01/week/day-01.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
3ee3bb995feddace9afc6bb592a87d19b4e922eaa614a9a716262a7186463323  07-outputs/acceptance-01/intel/digest.md
95f16a3ef15591e6ee259330f673f2f1c0b6016c4ba58e52902fd0b7b0e7dc57  07-outputs/acceptance-01/week/day-01.md

exec
/bin/zsh -lc "python3 -B -c 'import sys;print(sys.version);from importlib.util import find_spec;print(find_spec(\"bs4\"))'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
3.12.13 (main, Jun  2 2026, 22:42:28) [Clang 22.1.3 ]
ModuleSpec(name='bs4', loader=<_frozen_importlib_external.SourceFileLoader object at 0x105676990>, origin='/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/site-packages/bs4/__init__.py', submodule_search_locations=['/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/site-packages/bs4'])

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'head -c 1600 08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/candidate.txt' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
Fifteen names. Three people. We had to pick one today.

Who we are, one line each. What we're building, in one sentence a stranger understands. The names on the table. The one that nearly won, and why it lost. The pick. Buying the domain.

[NAME]. Friends and family get it on January 14. We're filming all of it, including the parts that go wrong.

exec
/bin/zsh -lc "jq -c '.items.A|keys' 08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/ballots/grok.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
["cites","last_third","saw","scores"]

exec
/bin/zsh -lc "python3 -B -c 'from pathlib import Path
import json, collections, urllib.parse
o=Path(\"07-outputs/acceptance-01/intel\")
def rows(file): return list(map(json.loads,file.read_bytes().splitlines()))
scan=rows(o/\"scan.jsonl\"); obs=rows(o/\"observations.jsonl\"); scanned=json.loads((o/\"inputs/creators-scanned.json\").read_bytes())
caps=json.loads((o/\"inputs/source-captures.json\").read_bytes()); print(len(scan),len({r[\"channel_id\"] for r in scan}),len(scanned),collections.Counter(x[\"status\"] for x in scanned))
print(\"sources\",collections.Counter(urllib.parse.urlsplit(x[\"url\"]).netloc for x in caps if x[\"status\"]==200))
print(\"bad rights/sources\",sum(not x[\"rights_note\"].strip() or not urllib.parse.urlsplit(x[\"source_url\"]).hostname for x in obs))
print(\"counts\",collections.Counter(x[\"kind\"].split(\"-\")[0] for x in obs))
print(\"live hooks\",collections.Counter(x.get(\"origin\") for x in rows(Path(\"data/hooks.jsonl\"))))'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
298 20 20 Counter({'proposed': 20})
sources Counter({'hn.algolia.com': 162, 'www.youtube.com': 20, 'suggestqueries.google.com': 10, 'zerosumsolutions.com': 3, 'ahrefs.com': 1, 'blog.google': 1, 'developers.google.com': 1, 'kk.org': 1, 'lilianweng.github.io': 1, 'newsletter.pragmaticengineer.com': 1, 'simonwillison.net': 1, 'sparktoro.com': 1, 'stratechery.com': 1, 'techcrunch.com': 1, 'www.interconnects.ai': 1, 'www.latent.space': 1, 'www.lennysnewsletter.com': 1, 'www.oneusefulthing.org': 1, 'www.searchenginejournal.com': 1, 'www.theverge.com': 1})
bad rights/sources 0
counts Counter({'signal': 154, 'hook': 81, 'keyword': 80, 'outlier': 59, 'trend': 30})
live hooks Counter({'outlier': 87, 'ours': 23})

exec
/bin/zsh -lc "PYTHONPATH=03-pipelines python3 -B -c 'from script.cli import cmd_lint; from argparse import Namespace; raise SystemExit(cmd_lint(Namespace(paths=[\"07-outputs/acceptance-01/week\"],no_events=False,no_critique=False,json=False)))'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
PASS day-01.md  pillar=story format=short words={'body': 57, 'min_total': 62, 'max_total': 68} hook_words=6 hook_s=2.0 ending=question
PASS day-02.md  pillar=build format=short words={'body': 57, 'min_total': 70, 'max_total': 70} hook_words=6 hook_s=2.0 ending=stakes
PASS day-03.md  pillar=decisions format=short words={'body': 83, 'min_total': 96, 'max_total': 96} hook_words=6 hook_s=2.0 ending=stakes
PASS day-04.md  pillar=human format=moment words={'body': 26, 'min_total': 33, 'max_total': 33} hook_words=5 hook_s=1.67 ending=question
PASS day-05.md  pillar=build format=short words={'body': 70, 'min_total': 85, 'max_total': 85} hook_words=5 hook_s=1.67 ending=question
   warn S08: the script body already ends with the ending line; write it once, in `## Ending`
PASS day-06.md  pillar=decisions format=short words={'body': 68, 'min_total': 81, 'max_total': 81} hook_words=5 hook_s=1.67 ending=question
   warn S08: the script body already ends with the ending line; write it once, in `## Ending`
PASS day-07.md  pillar=story format=short words={'body': 90, 'min_total': 113, 'max_total': 115} hook_words=5 hook_s=1.67 ending=stakes
PASS day-08.md  pillar=human format=recap words={'body': 169, 'min_total': 191, 'max_total': 194} hook_words=6 hook_s=2.0 ending=question
8 scripts, 4 pillars ['build', 'decisions', 'human', 'story']: PASS

exec
/bin/zsh -lc "python3 -B -c 'from pathlib import Path
from bs4 import BeautifulSoup
o=Path(\"07-outputs/acceptance-01/intel\")
b=BeautifulSoup((o/\"digest.html\").read_bytes(),\"html.parser\")
print([(v.name,v.get_text(\" \", strip=True)[:110]) for v in b.select(\"h2,h3\") if \"aeo\" in v.get_text().lower()])
print(b.find(string=lambda x: x and \"Only 1 of\" in x))'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 -B -c 'from bs4 import BeautifulSoup
from pathlib import Path
from collections import defaultdict, Counter
from datetime import date,timedelta
import json,re
o=Path(\"07-outputs/acceptance-01\")
rows=json.loads((o/\"calendar.json\").read_bytes())[\"rows\"]
h=BeautifulSoup((o/\"calendar.html\").read_bytes(),\"html.parser\").select(\"table#tbl tbody tr\")
j=list(map(json.loads,Path(\"data/calendar.jsonl\").read_bytes().splitlines()))
w=defaultdict(Counter)
assert len(rows)==len(h)==len(j)==66 and j==rows
for i,(r,tr) in enumerate(zip(rows,h,strict=True),1):
    t=tr.select(\"td\"); fields=[c.get_text(\" \",strip=True) for c in t]
    d=date.fromisoformat(r[\"date\"]); start=date(2026,11,23)
    assert d==start+timedelta(days=i-1) and r[\"day\"]==int(fields[0])==i and fields[1].split()[0]==r[\"date\"]
    assert r[\"pillar\"]==fields[2].lower() and r[\"owner\"]==fields[6].lower() and r[\"status\"]==fields[7] and all(fields)
    assert re.fullmatch(r\"ZAB-\\d+\",r[\"milestone\"]) and t[5].a.get_text(strip=True)==r[\"milestone\"] and t[5].a[\"href\"]==r[\"milestone_url\"] and r[\"milestone_url\"].endswith(\"/\"+r[\"milestone\"]+\"/\")
    assert [int(n.strip()) for n in fields[8].split(\"/\")] == [r[\"hours\"][p] for p in (\"devin\",\"alex\",\"meagan\")]
    w[d-timedelta(days=d.weekday())].update(r[\"hours\"])
print(\"rows\",len(h)); print(\"weeks\",len(w),[(str(k),dict(v)) for k,v in w.items()]); print(\"milestones\",[(r[\"day\"],r[\"date\"],r[\"notes\"]) for r in (rows[0],rows[52],rows[-1])])'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 46ms:
[]
Only 1 of the 24 headlines checked this week were a real change in how AI search finds, quotes or cites pages, so this list stops at 1. Nothing was added to reach three.

 succeeded in 56ms:
rows 66
weeks 10 [('2026-11-23', {'alex': 15, 'devin': 40, 'meagan': 15}), ('2026-11-30', {'alex': 15, 'devin': 40, 'meagan': 15}), ('2026-12-07', {'alex': 15, 'devin': 40, 'meagan': 15}), ('2026-12-14', {'alex': 15, 'devin': 40, 'meagan': 15}), ('2026-12-21', {'alex': 15, 'devin': 40, 'meagan': 15}), ('2026-12-28', {'alex': 15, 'devin': 40, 'meagan': 15}), ('2027-01-04', {'alex': 15, 'devin': 40, 'meagan': 15}), ('2027-01-11', {'alex': 15, 'devin': 40, 'meagan': 15}), ('2027-01-18', {'alex': 15, 'devin': 40, 'meagan': 15}), ('2027-01-25', {'alex': 7, 'devin': 18, 'meagan': 7})]
milestones [(1, '2026-11-23', ['Monday review: pick the name from the 15 ideas, start filming', 'Meagan may appear on camera (first video)']), (53, '2027-01-14', ['Soft launch to friends and family: everything built']), (66, '2027-01-27', ['Public go-live. Meagan may appear on camera (last video)'])]

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'from pathlib import Path
import json, statistics, hashlib
b=Path(\"08-audit/acceptance-01/blind\")
cal=json.loads((b/\"calibration.json\").read_bytes())[\"types\"]
for kind in (\"script\",\"digest\"):
    for path in sorted((b/kind).glob(\"*/verdict.json\")):
        v=json.loads(path.read_bytes()); pack=path.parent/\"pack\"
        key=json.loads((pack/\"sealed/key.opened.json\").read_bytes())
        a=[]
        for name in cal[kind][\"active\"]:
            labels=key[\"labels\"][name]
            ballot=json.loads((pack/\"ballots\"/(name+\".json\")).read_bytes())
            scores={role:list(ballot[\"items\"][label][\"scores\"].values()) for label,role in labels.items()}
            a.append((name,round(statistics.mean(scores[\"candidate\"]),4),min(scores[\"candidate\"]),round(statistics.mean(scores[\"slop-3\"]),4)))
        print(v[\"subject_id\"], a, \"sha\",key[\"items\"][\"candidate\"][\"source_sha256\"][:12])'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
day1-who-we-are [('carbon', 1.8333, 1, 2), ('grok', 3, 2, 2), ('sol', 2.1667, 2, 1.8333)] sha 35fee5b290d3
digest-2026-W47 [('carbon', 3.6667, 3, 1.5), ('grok', 3.6667, 3, 2.1667), ('opus', 3.5, 2, 1.8333)] sha 0bd229c33793
digest-2026-W47-r2 [('carbon', 3.6667, 3, 1.5), ('grok', 4, 3, 2), ('opus', 4, 3, 1.8333)] sha fa545429d7a3
digest-2026-W47-r3 [('carbon', 4, 4, 1.5), ('grok', 4, 3, 2.1667), ('opus', 3.8333, 3, 1.8333)] sha 35f16fe96d2c
digest-2026-W47-r4 [('carbon', 3.6667, 3, 1.3333), ('grok', 4, 3, 2.3333), ('opus', 3.5, 3, 1.8333)] sha db344a6261e9

exec
/bin/zsh -lc "python3 -B -c 'from pathlib import Path
import json
from statistics import median
o=Path(\"07-outputs/acceptance-01/intel\")
r=[json.loads(l) for l in (o/\"scan.jsonl\").read_bytes().splitlines()]; errors=[]
for x in r:
    peers=[p for p in r if p[\"channel_id\"]==x[\"channel_id\"] and p[\"video_id\"]"'!=x["video_id"] and p["age_days"]>=3 and p["views"] is not None]; same=[p for p in peers if p["format"]==x["format"] and x["format"]!="unknown"]; pool=same if len(same)>=5 else peers
    m=median(p["views"] for p in pool) if len(pool)>=5 and x["age_days"]>=3 and x["views"] is not None else None
    a=x["views"]/m if m else None; tier="unavailable" if a is None else "exceptional" if a>=10 else "notable" if a>=2 else "none"
    if (tier,round(a,2) if a is not None else None,round(m) if m else None)!=(x["tier"],x["ratio"],x["baseline"]): errors.append(x["video_id"])
print("ratios and thresholds checked",len(r),"disagreements",errors)
p=json.loads((o/"planted-test.json").read_bytes())
print([(x["case"],x["ratio"],x["found_as_outlier"]) for x in p["cases"]])'"'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
ratios and thresholds checked 298 disagreements []
[('planted-outlier', 8.1, True), ('fake-too-young', None, False), ('fake-thin-history', None, False), ('fake-zero-median', None, False), ('fake-injection-title', 1.04, False), ('fake-big-but-steady', 1.58, False)]

codex
{
  "rows": [
    {
      "id": "C1",
      "status": "fail",
      "evidence": [
        "07-outputs/acceptance-01/intel/observations.jsonl",
        "07-outputs/acceptance-01/intel/inputs/creators-scanned.json",
        "08-audit/acceptance-01/decisions.jsonl"
      ],
      "reason": "The acceptance run recorded 81 of the required 100 hooks and covered seven of eight classes, with no stakes hook. All 20 scanned creators were still marked proposed, and the watchlist approval was outstanding."
    },
    {
      "id": "C2",
      "status": "fail",
      "evidence": [
        "07-outputs/acceptance-01/week/scripts.json",
        "07-outputs/acceptance-01/week/day-01.md",
        "08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/candidate.txt",
        "08-audit/acceptance-01/blind/script/day1-who-we-are/verdict.json",
        "08-audit/acceptance-01/blind/calibration.json"
      ],
      "reason": "All eight scripts passed lint across four pillars. The only blind verdict covered a different Day 1 outline, and its highest calibrated judge mean was 3.0 against the required 4.4."
    },
    {
      "id": "C3",
      "status": "pass",
      "evidence": [
        "07-outputs/acceptance-01/calendar.json",
        "07-outputs/acceptance-01/calendar.html",
        "data/calendar.jsonl"
      ],
      "reason": "All 66 consecutive rows matched across JSON and HTML on date, pillar, ZAB link, owner and status, with filming on November 23, soft launch on January 14 and public launch on January 27. Weekly hours for Devin, Alex and Meagan totaled 40/15/15 in each of nine full weeks and 18/7/7 in the final week."
    },
    {
      "id": "C4",
      "status": "fail",
      "evidence": [
        "07-outputs/acceptance-01/intel/digest.md",
        "07-outputs/acceptance-01/intel/digest.html",
        "07-outputs/acceptance-01/intel/slack-receipt.json",
        "08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/verdict.json",
        "08-audit/acceptance-01/blind/calibration.json"
      ],
      "reason": "Both digest formats contain one of the three required AEO changes. The Slack receipt and latest blind verdict identify an earlier digest revision, whose highest calibrated judge mean was 4.0 against the required 4.4."
    }
  ]
}
hook: Stop
hook: Stop Completed
tokens used
100,919
{
  "rows": [
    {
      "id": "C1",
      "status": "fail",
      "evidence": [
        "07-outputs/acceptance-01/intel/observations.jsonl",
        "07-outputs/acceptance-01/intel/inputs/creators-scanned.json",
        "08-audit/acceptance-01/decisions.jsonl"
      ],
      "reason": "The acceptance run recorded 81 of the required 100 hooks and covered seven of eight classes, with no stakes hook. All 20 scanned creators were still marked proposed, and the watchlist approval was outstanding."
    },
    {
      "id": "C2",
      "status": "fail",
      "evidence": [
        "07-outputs/acceptance-01/week/scripts.json",
        "07-outputs/acceptance-01/week/day-01.md",
        "08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/candidate.txt",
        "08-audit/acceptance-01/blind/script/day1-who-we-are/verdict.json",
        "08-audit/acceptance-01/blind/calibration.json"
      ],
      "reason": "All eight scripts passed lint across four pillars. The only blind verdict covered a different Day 1 outline, and its highest calibrated judge mean was 3.0 against the required 4.4."
    },
    {
      "id": "C3",
      "status": "pass",
      "evidence": [
        "07-outputs/acceptance-01/calendar.json",
        "07-outputs/acceptance-01/calendar.html",
        "data/calendar.jsonl"
      ],
      "reason": "All 66 consecutive rows matched across JSON and HTML on date, pillar, ZAB link, owner and status, with filming on November 23, soft launch on January 14 and public launch on January 27. Weekly hours for Devin, Alex and Meagan totaled 40/15/15 in each of nine full weeks and 18/7/7 in the final week."
    },
    {
      "id": "C4",
      "status": "fail",
      "evidence": [
        "07-outputs/acceptance-01/intel/digest.md",
        "07-outputs/acceptance-01/intel/digest.html",
        "07-outputs/acceptance-01/intel/slack-receipt.json",
        "08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/verdict.json",
        "08-audit/acceptance-01/blind/calibration.json"
      ],
      "reason": "Both digest formats contain one of the three required AEO changes. The Slack receipt and latest blind verdict identify an earlier digest revision, whose highest calibrated judge mean was 4.0 against the required 4.4."
    }
  ]
}

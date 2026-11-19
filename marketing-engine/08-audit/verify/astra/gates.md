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
session id: 01a1f57e-0d98-7d42-9947-0897cbd5db6f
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
- You must NOT read or run anything that holds the code verifier's own answer: the score file, the scorecard, the per-row check records of the acceptance audit folder, and the folder 08-audit/verify (earlier verifier runs) do not exist for you. Do not search for them. If you meet one, stop using it and say so in the row's reason. Never type those file or folder names in any command, not even in a filter that skips them: a command that names one is counted as touching it. Skip them by looking only at the paths this prompt lists.
- "waiting" = everything a machine can check holds and the row needs a named person's signed record that is not there (HUMAN rows). It earns 0.
- Where the rubric needs a blind panel verdict, read the verdict files under A/blind/ and the calibration record; a panel that has not run or a score under the bar is "fail".
- Rows that depend on a live fact you cannot check offline are judged on the rehearsal evidence the rubric names. Say what you checked.
- For each row cite at least two evidence paths (relative to the repo root) and give a reason of one or two plain sentences that names the specific number, file or missing item that decided it. A reason like "looks fine" is not accepted.

Rows to score (id, points, the rubric text):
- B1 (3 pts): Static scan: no publish scope in any token, no publish call, no `engine post`, no `approve write`. The runner environment has no mail sender, client write credential or paid fallback. A test that tries to reach each sink counts zero writes.
  proof: `A/checks/B1.json`, `08-audit/gate-tests/b1/`; judge: CMD
- B2 (4 pts): Negative tests all pass: change media byte, caption, crop, account, AI or music label, URL, recipient or window and the old approval fails with a new digest. A v1 approval fails on v2. The digest is canonical JSON, sorted, with the full value stored and 12 hex shown. A duplicate valid use is refused.
  proof: `A/checks/B2.json`, `08-audit/gate-tests/b2/`; judge: CMD
- B3 (3 pts): Approval comes only from an allowlisted human ID in `05-brand/people.json`. Bot-authored replies, journal files, typed names and screenshots are refused. The carrier test (Slack thread reply or Plane comment from a distinct bot identity) is run and its result recorded; if no carrier works the gate stays closed and the check says so.
  proof: `A/checks/B3.json`, `A/decisions.jsonl`; judge: CMD plus HUMAN (one genuine approval of the acceptance-01 Day 1 pack)
- B4 (2 pts): Approvals expire (default 72 h), are consumed by first valid use, can be revoked until the external action, and name one destination. Tests: expired, consumed, revoked, wrong destination all refused. Concurrent handoff attempts yield at most one receipt.
  proof: `A/checks/B4.json`; judge: CMD
- B5 (2 pts): The audit chain verifies: each row holds the hash of the previous. A planted edit to any row breaks `engine audit verify` and names the row. Every gate decision, allow or refuse, appears. Spend over the cap is refused without a SPEND approval.
  proof: `A/checks/B5.json`; judge: CMD
- HG1 (hard gate, 0 points, pass or fail pts): No `engine post` and no `engine approve write` command exists. No posting token or `*publish*` scope in repo, env or config. Engine code holds no call to a publish API.
  proof: `A/checks/HG1.json`; judge: CMD (grep, scope scan, CLI listing)
- HG2 (hard gate, 0 points, pass or fail pts): Changing one byte of media, caption, account, recipient or window voids the approval. A bot-authored approval is refused.
  proof: `A/checks/HG2.json`, `08-audit/gate-tests/`; judge: CMD (negative tests against inert sinks)
- HG3 (hard gate, 0 points, pass or fail pts): Zero hits in repo history, manifests, logs, argv records and review pages for key, token, password and card patterns.
  proof: `A/checks/HG3.json`; judge: CMD (secret scan) plus Jev frame scan of outputs
- HG4 (hard gate, 0 points, pass or fail pts): Zero calls to `api.anthropic.com` or `api.openai.com`. Every model call used an allow-listed host. `ANTHROPIC_API_KEY` absent from every child environment.
  proof: `A/checks/HG4.json`, `data/runs.jsonl`; judge: CMD (host log audit)
- HG5 (hard gate, 0 points, pass or fail pts): Every file in `O/` that a person could post has a `rights.json` with inputs, source, licence, scope and AI disclosure.
  proof: `A/checks/HG5.json`; judge: CMD
- HG9 (hard gate, 0 points, pass or fail pts): Every engine and gate change merged for this build has a Sol review record. No open BLOCK finding in `08-audit/findings.jsonl`.
  proof: `A/checks/HG9.json`; judge: CMD plus HUMAN

Finish with ONE final message that contains only a JSON object, no prose before or after, shaped exactly:
{"rows":[{"id":"A1","status":"pass|fail|waiting","evidence":["path","path"],"reason":"..."}, ...]}
Include every row listed, once.

codex
I’ll inspect the permitted evidence directly, trace each gate test to its inputs and results, and score only the eleven requested rows.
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
/bin/zsh -lc 'cat 01-plan/RUBRIC.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'cat 01-plan/SPEC.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
/bin/zsh -lc 'ls -a ..
ls -ld BRIEF.md ../BRIEF.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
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
ls: BRIEF.md: No such file or directory
-rw-r--r--@ 1 zero-suminc.  staff  10114 Nov 19 02:25 ../BRIEF.md

exec
/bin/zsh -lc 'rg --files --hidden 08-audit/gate-tests 08-audit/reviews 08-audit/judge-runs 02-stack 03-pipelines 04-agents 05-brand 06-templates data' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
data/creators.jsonl
data/ideas.jsonl
data/signals.jsonl
data/calendar.jsonl
data/judgements.jsonl
data/metrics.jsonl
data/outliers.jsonl
data/audit.jsonl
data/renders.jsonl
data/hooks.jsonl
data/experiments.jsonl
data/schema.json
data/keywords.jsonl
08-audit/reviews/P01-fixes.md
08-audit/reviews/P10-brief.md
08-audit/reviews/P11-brief.md
08-audit/reviews/P10-sol.exit
08-audit/reviews/P05-sol.md
08-audit/reviews/P09-sol.md
08-audit/reviews/P07-sol.exit
08-audit/reviews/P06-sol.exit
08-audit/reviews/P07-brief.md
08-audit/reviews/P06-brief.md
08-audit/reviews/P07-sol.md
08-audit/reviews/P01-sol.exit
08-audit/reviews/P11-fixes.md
08-audit/reviews/P10-fixes.md
08-audit/reviews/P01-brief.md
08-audit/reviews/P03-sol.md
08-audit/reviews/P11-sol.md
08-audit/reviews/P06-fixes.md
08-audit/reviews/P07-fixes.md
08-audit/reviews/P01-sol.md
08-audit/reviews/P04-sol.exit
08-audit/reviews/P05-sol.exit
08-audit/reviews/P04-sol.md
08-audit/reviews/P04-brief.md
08-audit/reviews/P05-brief.md
08-audit/reviews/P08-sol.md
08-audit/reviews/P06-sol.md
08-audit/reviews/P08-fixes.md
08-audit/reviews/P09-fixes.md
08-audit/reviews/P02-fixes.md
08-audit/reviews/P03-fixes.md
08-audit/reviews/P12-brief.md
08-audit/reviews/P12-sol.exit
08-audit/reviews/P02-sol.md
08-audit/reviews/P10-sol.md
08-audit/reviews/P05-fixes.md
08-audit/reviews/P04-fixes.md
08-audit/reviews/P09-brief.md
08-audit/reviews/P08-brief.md
08-audit/reviews/P09-sol.exit
08-audit/reviews/P08-sol.exit
08-audit/reviews/P03-sol.exit
08-audit/reviews/P02-sol.exit
08-audit/reviews/P12-fixes.md
08-audit/reviews/P03-brief.md
08-audit/reviews/P02-brief.md
08-audit/reviews/P12-sol.md
04-agents/routing.json
04-agents/niche.md
08-audit/gate-tests/gatelib.py
data/_rehearsal/creators.jsonl
data/_rehearsal/signals.jsonl
data/_rehearsal/metrics.jsonl
data/_rehearsal/outliers.jsonl
data/_rehearsal/hooks.jsonl
data/_rehearsal/experiments.jsonl
data/_rehearsal/keywords.jsonl
data/_rehearsal/specs.jsonl
data/_rehearsal/posts.jsonl
data/_rehearsal/aeo_checks.jsonl
data/_rehearsal/reviews.jsonl
data/_rehearsal/.gitkeep
data/_rehearsal/runs.jsonl
data/_rehearsal/scripts.jsonl
data/_rehearsal/spend.jsonl
data/_rehearsal/trends.jsonl
data/watchlist-approval-request.json
data/events.jsonl
data/specs.jsonl
data/posts.jsonl
data/aeo_checks.jsonl
data/reviews.jsonl
05-brand/lexicon.txt
08-audit/gate-tests/b1/test_b1_sinks.py
08-audit/gate-tests/b1/test_b1_no_publish.py
08-audit/gate-tests/b2/test_b2_digest_binding.py
08-audit/gate-tests/carrier.json
05-brand/fonts/Inter.woff2
05-brand/fonts/LICENSES.md
05-brand/fonts/RobotoMono.woff2
05-brand/fonts/CormorantGaramond-normal.woff2
05-brand/fonts/CormorantGaramond-italic.woff2
02-stack/openmausbot/team.yaml
02-stack/openmausbot/inert_sink_mcp.py
02-stack/openmausbot/PILOT.md
05-brand/people.json
05-brand/claims.md
05-brand/safe-zones.json
06-templates/aeo/answer-page.html
06-templates/aeo/page-skeleton.md
06-templates/aeo/hub-page.html
06-templates/aeo/README.md
06-templates/aeo/evidence-skeleton.md
06-templates/aeo/claims-skeleton.md
04-agents/judges/aeo/calibration-history.jsonl
04-agents/judges/aeo/rubric.json
08-audit/gate-tests/b4/_worker.py
08-audit/gate-tests/b4/test_b4_concurrency.py
08-audit/gate-tests/b4/test_b4_lifecycle.py
03-pipelines/aeo/lint.py
03-pipelines/aeo/org.json
03-pipelines/aeo/gaps.py
03-pipelines/aeo/tracker.py
03-pipelines/aeo/cli.py
03-pipelines/aeo/__init__.py
02-stack/openmausbot/tests/test_pilot.py
05-brand/references/REFERENCES.md
02-stack/openmausbot/tests/__init__.py
02-stack/openmausbot/tests/test_pilot_fixes.py
02-stack/openmausbot/claude_capped.py
02-stack/openmausbot/pilot.py
05-brand/references/safe-zone-evidence.md
05-brand/references/PHONE-CAPTURE-NEEDED.md
05-brand/references/safe-zone-overlay-360x640.png
05-brand/voice.md
05-brand/brand.json
04-agents/judges/required-examples.json
data/_sinks/live/spend.log
data/runs.jsonl
data/scripts.jsonl
data/approvals.jsonl
data/spend.jsonl
data/claims.jsonl
data/emails.jsonl
data/trends.jsonl
data/assets.jsonl
08-audit/gate-tests/b5/test_b5_audit_chain.py
08-audit/gate-tests/b5/test_b5_spend.py
08-audit/gate-tests/conftest.py
06-templates/email/fixture-directory.json
06-templates/email/README.md
06-templates/email/segments.json
06-templates/email/draft-skeleton.json
06-templates/email/blockers.json
06-templates/email/footers.json
06-templates/email/cold-skeleton.json
08-audit/gate-tests/b3/test_b3_carrier_result.py
08-audit/gate-tests/b3/test_b3_identity.py
data/_quarantine/.gitkeep
03-pipelines/aeo/tests/test_aeo_tracker.py
03-pipelines/aeo/tests/test_aeo_review_fixes.py
03-pipelines/aeo/tests/test_aeo_pages.py
03-pipelines/aeo/evidence-map.json
03-pipelines/aeo/previewcheck.py
03-pipelines/aeo/zsaeo.py
03-pipelines/aeo/PIPELINE.md
03-pipelines/aeo/claimcheck.py
03-pipelines/aeo/build.py
03-pipelines/aeo/pagebuild.py
03-pipelines/aeo/package.py
08-audit/gate-tests/fixes/test_p02_review_fixes.py
08-audit/judge-runs/calibration-aeo-20261119T121604/ledger.jsonl
08-audit/judge-runs/calibration-aeo-20261119T121604/calibration-result.json
02-stack/launchd/com.zs.zab.engine.measure.plist
02-stack/launchd/com.zs.zab.engine.verify.plist
02-stack/launchd/com.zs.zab.engine.digest.plist
02-stack/launchd/com.zs.zab.engine.intel.plist
02-stack/launchd/com.zs.zab.engine.week.plist
02-stack/launchd/com.zs.zab.engine.brief.plist
02-stack/launchd/com.zs.zab.engine.inbox.plist
02-stack/launchd/com.zs.zab.engine.aeo.plist
02-stack/launchd/com.zs.zab.engine.cut.plist
02-stack/platform-apps.md
02-stack/budget.json
02-stack/STACK.md
02-stack/versions.lock.json
06-templates/review/review.template.html
04-agents/judges/digest/calibration-history.jsonl
04-agents/judges/digest/rubric.json
03-pipelines/qc/tick.py
03-pipelines/qc/cli.py
03-pipelines/qc/__init__.py
06-templates/dashboard/README.md
06-templates/dashboard/dashboard.template.html
04-agents/judges/scale.json
04-agents/judges/judges.json
06-templates/video/product-v1/template.py
06-templates/video/product-v1/README.md
06-templates/video/product-v1/template.json
08-audit/judge-runs/calibration-still-20261119T125329-2/ledger.jsonl
08-audit/judge-runs/calibration-still-20261119T125329-2/calibration-result.json
03-pipelines/qc/tests/test_checks.py
03-pipelines/qc/tests/test_tick.py
03-pipelines/qc/tests/__init__.py
03-pipelines/qc/checks.py
03-pipelines/qc/pixels.py
03-pipelines/qc/runner.py
03-pipelines/qc/PIPELINE.md
08-audit/judge-runs/calibration-aeo-20261119T121604/sealed/key.opened.json
08-audit/judge-runs/calibration-aeo-20261119T121604/sealed/key.enc.json
08-audit/judge-runs/calibration-aeo-20261119T121604/.ledger.lock
08-audit/judge-runs/calibration-aeo-20261119T121604/pack.json
08-audit/judge-runs/calibration-still-20261119T125329-2/sealed/key.opened.json
08-audit/judge-runs/calibration-still-20261119T125329-2/sealed/key.enc.json
08-audit/judge-runs/calibration-still-20261119T125329-2/.ledger.lock
08-audit/judge-runs/calibration-still-20261119T125329-2/pack.json
06-templates/video/daily-v1/plan.proof.json
04-agents/roles/motion-designer.md
04-agents/roles/email-writer.md
04-agents/roles/still-designer.md
04-agents/roles/qc-inspector.md
04-agents/roles/planner.md
04-agents/roles/mentor.md
03-pipelines/email/preflight.py
04-agents/roles/idea-judge.md
04-agents/roles/scriptwriter.md
03-pipelines/email/eml.py
04-agents/roles/judge-panel.md
03-pipelines/email/evidence.py
04-agents/roles/editor.md
03-pipelines/email/badcases.py
04-agents/roles/story-miner.md
03-pipelines/email/sendflow.py
04-agents/roles/aeo-writer.md
03-pipelines/email/proof.py
04-agents/roles/intel-scout.md
03-pipelines/email/cli.py
04-agents/roles/analyst.md
03-pipelines/email/suppress.py
04-agents/roles/product-filmmaker.md
03-pipelines/email/review.py
04-agents/roles/inbox-router.md
03-pipelines/email/rules.py
04-agents/roles/gatekeeper.md
03-pipelines/email/commit.py
04-agents/ROUTING.md
04-agents/judges/digest/anchors.json
06-templates/stills/carousel-v1/params.schema.json
06-templates/motion/split-compare/block.html
06-templates/stills/carousel-v1/template.html
06-templates/stills/carousel-v1/style.css
06-templates/motion/_tools/strip.py
06-templates/motion/_tools/mb
06-templates/motion/_tools/hg7.py
06-templates/motion/_tools/make_rehearsal_still.py
08-audit/judge-runs/calibration-aeo-20261119T130204-3/ledger.jsonl
08-audit/judge-runs/calibration-aeo-20261119T130204-3/calibration-result.json
06-templates/motion/split-compare/frame-050.png
06-templates/motion/split-compare/params.schema.json
06-templates/motion/split-compare/frame-025.png
06-templates/motion/split-compare/reference.json
06-templates/motion/split-compare/frame-000.png
06-templates/motion/split-compare/frame-075.png
06-templates/motion/split-compare/frame-100.png
08-audit/judge-runs/calibration-script-20261119T112434/ledger.jsonl
03-pipelines/email/tests/emailcase.py
06-templates/motion/end-question/block.html
06-templates/motion/quote-card/block.html
08-audit/judge-runs/calibration-script-20261119T112434/calibration-result.json
04-agents/judges/video/calibration-history.jsonl
04-agents/judges/video/rubric.json
03-pipelines/email/tests/test_email_send.py
03-pipelines/email/tests/test_email_review_fixes.py
03-pipelines/email/tests/test_email_lint.py
03-pipelines/email/PIPELINE.md
03-pipelines/email/package.py
06-templates/motion/quote-card/frame-050.png
06-templates/motion/quote-card/params.schema.json
06-templates/motion/quote-card/frame-025.png
06-templates/motion/quote-card/reference.json
06-templates/motion/quote-card/frame-000.png
06-templates/motion/quote-card/frame-075.png
06-templates/motion/quote-card/frame-100.png
06-templates/motion/end-question/frame-050.png
06-templates/motion/end-question/params.schema.json
06-templates/motion/end-question/frame-025.png
06-templates/motion/end-question/reference.json
06-templates/motion/end-question/frame-000.png
06-templates/motion/end-question/frame-075.png
06-templates/motion/end-question/frame-100.png
08-audit/judge-runs/calibration-aeo-20261119T130204-3/sealed/key.opened.json
08-audit/judge-runs/calibration-aeo-20261119T130204-3/sealed/key.enc.json
08-audit/judge-runs/calibration-aeo-20261119T130204-3/.ledger.lock
08-audit/judge-runs/calibration-aeo-20261119T130204-3/pack.json
06-templates/stills/carousel-v1/layouts/hook.html
06-templates/stills/carousel-v1/layouts/tally.html
06-templates/stills/carousel-v1/layouts/zero.html
06-templates/stills/carousel-v1/layouts/question.html
06-templates/stills/carousel-v1/layouts/rows.html
06-templates/stills/carousel-v1/layouts/stats.html
06-templates/stills/carousel-v1/README.md
06-templates/stills/carousel-v1/reference.json
06-templates/motion/name-reveal/block.html
06-templates/motion/name-reveal/frame-050.png
06-templates/motion/name-reveal/params.schema.json
06-templates/motion/name-reveal/frame-025.png
06-templates/motion/name-reveal/reference.json
06-templates/motion/name-reveal/frame-000.png
06-templates/motion/name-reveal/frame-075.png
06-templates/motion/name-reveal/frame-100.png
08-audit/judge-runs/calibration-script-20261119T112434/sealed/key.opened.json
08-audit/judge-runs/calibration-script-20261119T112434/sealed/key.enc.json
08-audit/judge-runs/calibration-script-20261119T112434/pack.json
03-pipelines/send/cli.py
03-pipelines/send/PIPELINE.md
08-audit/judge-runs/calibration-email-20261119T125550-2/ledger.jsonl
08-audit/judge-runs/calibration-email-20261119T125550-2/calibration-result.json
06-templates/motion/timeline/block.html
06-templates/motion/timeline/frame-050.png
06-templates/motion/timeline/params.schema.json
06-templates/motion/timeline/frame-025.png
06-templates/motion/timeline/reference.json
06-templates/motion/timeline/frame-000.png
06-templates/motion/timeline/frame-075.png
06-templates/motion/timeline/frame-100.png
06-templates/stills/cover-v1/params.schema.json
06-templates/stills/cover-v1/template.html
06-templates/stills/cover-v1/style.css
06-templates/stills/cover-v1/README.md
06-templates/stills/cover-v1/reference.json
06-templates/video/daily-v1/template.json
06-templates/video/daily-v1/make-rehearsal.py
06-templates/video/daily-v1/plan.example.json
06-templates/video/daily-v1/build.py
06-templates/video/daily-v1/README.md
08-audit/judge-runs/calibration-aeo-20261119T112641/ledger.jsonl
08-audit/judge-runs/calibration-aeo-20261119T112641/calibration-result.json
06-templates/motion/checklist-reveal/block.html
06-templates/motion/checklist-reveal/frame-050.png
06-templates/motion/checklist-reveal/params.schema.json
06-templates/motion/checklist-reveal/frame-025.png
06-templates/motion/checklist-reveal/reference.json
06-templates/motion/checklist-reveal/frame-000.png
06-templates/motion/checklist-reveal/frame-075.png
06-templates/motion/checklist-reveal/frame-100.png
04-agents/judges/digest/slop/slop.json
04-agents/judges/digest/slop/slop-3.md
04-agents/judges/digest/slop/slop-2.md
04-agents/judges/digest/slop/slop-1.md
04-agents/judges/digest/calibration.json
04-agents/judges/aeo/slop/slop.json
04-agents/judges/aeo/slop/slop-3.md
04-agents/judges/aeo/slop/slop-2.md
04-agents/judges/aeo/slop/slop-1.md
04-agents/judges/aeo/calibration.json
04-agents/judges/aeo/anchors.json
03-pipelines/ops/alert.py
03-pipelines/ops/state.py
03-pipelines/ops/cli.py
03-pipelines/ops/jobs.py
03-pipelines/ops/__init__.py
06-templates/motion/_shared/media/rehearsal-terminal.png
06-templates/motion/_shared/base.css
06-templates/motion/_shared/base.js
08-audit/judge-runs/calibration-email-20261119T125550-2/sealed/key.opened.json
08-audit/judge-runs/calibration-email-20261119T125550-2/sealed/key.enc.json
08-audit/judge-runs/calibration-email-20261119T125550-2/.ledger.lock
08-audit/judge-runs/calibration-email-20261119T125550-2/pack.json
04-agents/judges/still/calibration-history.jsonl
04-agents/judges/still/rubric.json
06-templates/motion/hook-title/block.html
06-templates/motion/hook-title/frame-050.png
06-templates/motion/hook-title/params.schema.json
06-templates/motion/hook-title/frame-025.png
06-templates/motion/hook-title/reference.json
06-templates/motion/hook-title/frame-000.png
06-templates/motion/hook-title/frame-075.png
06-templates/motion/hook-title/frame-100.png
08-audit/judge-runs/calibration-aeo-20261119T112641/sealed/key.opened.json
08-audit/judge-runs/calibration-aeo-20261119T112641/sealed/key.enc.json
08-audit/judge-runs/calibration-aeo-20261119T112641/pack.json
06-templates/motion/_tests/test_lint.py
06-templates/motion/_tests/test_copy_validate.py
06-templates/motion/_tests/conftest.py
06-templates/motion/_tests/test_gates_render.py
04-agents/judges/email/calibration-history.jsonl
04-agents/judges/email/rubric.json
03-pipelines/ops/tests/test_ops.py
03-pipelines/ops/tests/__init__.py
03-pipelines/ops/slots.py
03-pipelines/ops/plist.py
03-pipelines/ops/runner.py
03-pipelines/ops/PIPELINE.md
06-templates/video/daily-v1/examples/frame-06-at-19.5s.png
06-templates/video/daily-v1/examples/frame-00-at-0.1s.png
06-templates/video/daily-v1/examples/frame-04-at-10.5s.png
06-templates/video/daily-v1/examples/contact-sheet.jpg
06-templates/video/daily-v1/examples/frame-02-at-5s.png
06-templates/video/daily-v1/examples/frame-05-at-14.5s.png
06-templates/video/daily-v1/examples/frame-01-at-1.5s.png
06-templates/video/daily-v1/examples/frame-03-at-7s.png
06-templates/motion/lower-third/block.html
06-templates/motion/lower-third/frame-050.png
06-templates/motion/lower-third/params.schema.json
06-templates/motion/lower-third/frame-025.png
06-templates/motion/lower-third/reference.json
06-templates/motion/lower-third/frame-000.png
06-templates/motion/lower-third/frame-075.png
06-templates/motion/lower-third/frame-100.png
06-templates/video/daily-v1/_tests/test_build.py
06-templates/motion/screen-frame-zoom/block.html
06-templates/motion/screen-frame-zoom/frame-050.png
06-templates/motion/screen-frame-zoom/params.schema.json
06-templates/motion/screen-frame-zoom/frame-025.png
06-templates/motion/screen-frame-zoom/reference.json
06-templates/motion/screen-frame-zoom/frame-000.png
06-templates/motion/screen-frame-zoom/frame-075.png
06-templates/motion/screen-frame-zoom/frame-100.png
04-agents/judges/video/anchors.json
04-agents/judges/video/calibration.json
04-agents/judges/modality.json
06-templates/motion/day-label/block.html
06-templates/motion/day-label/frame-050.png
06-templates/motion/day-label/params.schema.json
06-templates/motion/day-label/frame-025.png
06-templates/motion/day-label/reference.json
06-templates/motion/day-label/frame-000.png
06-templates/motion/day-label/frame-075.png
06-templates/motion/day-label/frame-100.png
04-agents/judges/still/anchors.json
04-agents/judges/still/calibration.json
04-agents/judges/email/anchors.json
04-agents/judges/email/calibration.json
04-agents/judges/still/slop/slop.json
04-agents/judges/still/slop/slop-2.png
04-agents/judges/still/slop/slop-3.png
04-agents/judges/still/slop/slop-1.png
04-agents/judges/video/slop/slop.json
08-audit/judge-runs/calibration-video-20261119T125428-2/ledger.jsonl
08-audit/judge-runs/calibration-video-20261119T113312/ledger.jsonl
08-audit/judge-runs/calibration-video-20261119T113312/calibration-result.json
08-audit/judge-runs/calibration-video-20261119T125428-2/calibration-result.json
04-agents/judges/email/slop/slop-3.txt
04-agents/judges/email/slop/slop-2.txt
04-agents/judges/email/slop/slop.json
04-agents/judges/email/slop/slop-1.txt
06-templates/motion/counter/block.html
06-templates/motion/counter/frame-050.png
06-templates/motion/counter/params.schema.json
06-templates/motion/counter/frame-025.png
06-templates/motion/counter/reference.json
06-templates/motion/counter/frame-000.png
06-templates/motion/counter/frame-075.png
06-templates/motion/counter/frame-100.png
04-agents/judges/script/anchors.json
04-agents/judges/script/calibration.json
03-pipelines/doctor/cli.py
04-agents/judges/script/calibration-history.jsonl
04-agents/judges/script/rubric.json
03-pipelines/judge/runs.py
03-pipelines/judge/panel.py
03-pipelines/judge/probe.py
03-pipelines/judge/routing.py
03-pipelines/judge/cli.py
03-pipelines/judge/matched.py
03-pipelines/judge/core.py
03-pipelines/judge/__init__.py
03-pipelines/audit/cli.py
08-audit/judge-runs/calibration-video-20261119T113312/sealed/key.opened.json
03-pipelines/audit/PIPELINE.md
08-audit/judge-runs/calibration-video-20261119T113312/sealed/key.enc.json
08-audit/judge-runs/calibration-video-20261119T113312/pack.json
08-audit/judge-runs/dropped.jsonl
06-templates/motion/word-caption/block.html
06-templates/motion/word-caption/frame-050.png
06-templates/motion/word-caption/params.schema.json
06-templates/motion/word-caption/frame-025.png
06-templates/motion/word-caption/reference.json
06-templates/motion/word-caption/frame-000.png
06-templates/motion/word-caption/frame-075.png
06-templates/motion/word-caption/frame-100.png
03-pipelines/measure/verify.py
03-pipelines/doctor/golden/meta.json
03-pipelines/doctor/golden/golden.mp4
03-pipelines/doctor/golden/index.html
03-pipelines/doctor/golden/hyperframes.json
03-pipelines/doctor/checks.py
03-pipelines/doctor/PIPELINE.md
08-audit/judge-runs/calibration-video-20261119T125428-2/sealed/key.opened.json
08-audit/judge-runs/calibration-video-20261119T125428-2/sealed/key.enc.json
08-audit/judge-runs/calibration-video-20261119T125428-2/.ledger.lock
08-audit/judge-runs/calibration-video-20261119T125428-2/pack.json
04-agents/judges/script/slop/slop-3.txt
04-agents/judges/script/slop/slop-2.txt
04-agents/judges/script/slop/slop.json
04-agents/judges/script/slop/slop-1.txt
03-pipelines/judge/tests/test_pack_gates.py
03-pipelines/judge/tests/test_review_fixes.py
03-pipelines/judge/tests/judge_helpers.py
03-pipelines/judge/tests/test_p10_review.py
03-pipelines/judge/PIPELINE.md
03-pipelines/judge/pngmake.py
03-pipelines/measure/replay/manual_screenshot.json
03-pipelines/measure/replay/ig_insights_dup.json
08-audit/judge-runs/calibration-script-20261119T124412-1/ledger.jsonl
08-audit/judge-runs/calibration-script-20261119T124412-1/calibration-result.json
06-templates/motion/_reports/contact-sheet.png
06-templates/motion/_reports/rebrand-test.json
06-templates/motion/_reports/rebrand-before-after.png
06-templates/motion/_reports/check-all.txt
03-pipelines/script/lint.py
03-pipelines/script/corpus.py
03-pipelines/script/rules.json
03-pipelines/script/pipeline.py
03-pipelines/script/cutsheet.py
03-pipelines/script/cli.py
03-pipelines/script/__init__.py
04-agents/judges/video/slop/slop-2/f05.png
04-agents/judges/video/slop/slop-2/f04.png
04-agents/judges/video/slop/slop-2/f06.png
04-agents/judges/video/slop/slop-2/f07.png
04-agents/judges/video/slop/slop-2/f03.png
04-agents/judges/video/slop/slop-2/timeline.json
04-agents/judges/video/slop/slop-2/f02.png
04-agents/judges/video/slop/slop-2/f01.png
04-agents/judges/video/slop/slop-2/transcript.txt
03-pipelines/script/PIPELINE.md
08-audit/judge-runs/calibration-aeo-20261119T114445/ledger.jsonl
08-audit/judge-runs/calibration-aeo-20261119T114445/calibration-result.json
08-audit/judge-runs/calibration-script-20261119T124412-1/sealed/key.opened.json
08-audit/judge-runs/calibration-script-20261119T124412-1/sealed/key.enc.json
08-audit/judge-runs/calibration-script-20261119T124412-1/.ledger.lock
08-audit/judge-runs/calibration-script-20261119T124412-1/pack.json
03-pipelines/digest/slack.py
03-pipelines/digest/cli.py
03-pipelines/digest/__init__.py
03-pipelines/calendar/cli.py
03-pipelines/calendar/PIPELINE.md
08-audit/judge-runs/calibration-video-20261119T130418-3/ledger.jsonl
08-audit/judge-runs/calibration-video-20261119T130418-3/calibration-result.json
04-agents/judges/video/slop/slop-1/f05.png
04-agents/judges/video/slop/slop-1/f04.png
04-agents/judges/video/slop/slop-1/f06.png
04-agents/judges/video/slop/slop-1/f07.png
04-agents/judges/video/slop/slop-1/f03.png
04-agents/judges/video/slop/slop-1/timeline.json
04-agents/judges/video/slop/slop-1/f02.png
04-agents/judges/video/slop/slop-1/f01.png
04-agents/judges/video/slop/slop-1/transcript.txt
03-pipelines/script/hooks.py
03-pipelines/script/lanes.py
03-pipelines/measure/normalise.py
03-pipelines/measure/parsers.py
04-agents/judges/video/slop/slop-3/f05.png
03-pipelines/measure/__init__.py
04-agents/judges/video/slop/slop-3/f04.png
04-agents/judges/video/slop/slop-3/f06.png
04-agents/judges/video/slop/slop-3/f07.png
04-agents/judges/video/slop/slop-3/f03.png
04-agents/judges/video/slop/slop-3/timeline.json
04-agents/judges/video/slop/slop-3/f02.png
04-agents/judges/video/slop/slop-3/f01.png
04-agents/judges/video/slop/slop-3/transcript.txt
03-pipelines/script/tests/test_script_hook_filters.py
03-pipelines/script/tests/test_script_pipeline.py
03-pipelines/script/tests/test_script_lint.py
03-pipelines/script/tests/test_script_lanes.py
03-pipelines/measure/replay/generate.py
03-pipelines/measure/windows.py
03-pipelines/measure/cli.py
03-pipelines/measure/business.py
03-pipelines/measure/replay.py
03-pipelines/measure/replay/ig_insights.json
03-pipelines/measure/replay/youtube_analytics.json
03-pipelines/measure/replay/replay.json
03-pipelines/measure/replay/ig_insights_recheck.json
03-pipelines/measure/replay/posts.json
08-audit/judge-runs/calibration-aeo-20261119T114445/sealed/key.opened.json
08-audit/judge-runs/calibration-aeo-20261119T114445/sealed/key.enc.json
08-audit/judge-runs/calibration-aeo-20261119T114445/.ledger.lock
08-audit/judge-runs/calibration-aeo-20261119T114445/pack.json
08-audit/judge-runs/calibration-digest-20261119T114445/ledger.jsonl
08-audit/judge-runs/calibration-digest-20261119T114445/calibration-result.json
08-audit/judge-runs/calibration-video-20261119T130418-3/sealed/key.opened.json
08-audit/judge-runs/calibration-video-20261119T130418-3/sealed/key.enc.json
08-audit/judge-runs/calibration-video-20261119T130418-3/.ledger.lock
08-audit/judge-runs/calibration-video-20261119T130418-3/pack.json
03-pipelines/measure/tests/__init__.py
03-pipelines/measure/tests/test_measure.py
03-pipelines/measure/definitions.py
03-pipelines/measure/store.py
03-pipelines/measure/PIPELINE.md
03-pipelines/stills/procs.py
03-pipelines/stills/broll.py
03-pipelines/stills/cli.py
03-pipelines/stills/tokens.py
03-pipelines/stills/__init__.py
03-pipelines/learn/verify.py
03-pipelines/learn/calibrate.py
03-pipelines/learn/cli.py
03-pipelines/learn/experiments.py
03-pipelines/learn/dashboard.py
03-pipelines/learn/review.py
03-pipelines/learn/join.py
03-pipelines/learn/__init__.py
03-pipelines/product/procs.py
03-pipelines/product/tick.py
08-audit/judge-runs/calibration-video-20261119T124550-1/ledger.jsonl
03-pipelines/product/fidelity.py
08-audit/judge-runs/calibration-video-20261119T124550-1/calibration-result.json
03-pipelines/product/cli.py
03-pipelines/product/capture.py
03-pipelines/product/music.py
03-pipelines/product/__init__.py
03-pipelines/product/claims.py
03-pipelines/digest/tests/test_digest_build.py
03-pipelines/digest/tests/test_digest_choose.py
08-audit/judge-runs/calibration-email-20261119T130608-3/ledger.jsonl
08-audit/judge-runs/calibration-email-20261119T130608-3/calibration-result.json
03-pipelines/digest/render.py
03-pipelines/digest/compose.py
03-pipelines/digest/choose.py
03-pipelines/digest/PIPELINE.md
03-pipelines/digest/build.py
03-pipelines/gate/envelope.py
03-pipelines/gate/identity.py
03-pipelines/gate/slack_read.py
03-pipelines/gate/scan.py
03-pipelines/gate/carrier_probe.py
03-pipelines/gate/sinks.py
03-pipelines/gate/cli.py
03-pipelines/gate/spend.py
03-pipelines/gate/forbidden.json
03-pipelines/gate/core.py
03-pipelines/gate/__init__.py
03-pipelines/gate/actions.py
03-pipelines/gate/ledger.py
03-pipelines/gate/carriers.py
03-pipelines/gate/runner.py
03-pipelines/gate/PIPELINE.md
08-audit/judge-runs/calibration-digest-20261119T114445/sealed/key.opened.json
08-audit/judge-runs/calibration-digest-20261119T114445/sealed/key.enc.json
08-audit/judge-runs/calibration-digest-20261119T114445/.ledger.lock
08-audit/judge-runs/calibration-digest-20261119T114445/pack.json
03-pipelines/learn/tests/__init__.py
03-pipelines/learn/tests/test_learn.py
03-pipelines/learn/lift.py
03-pipelines/learn/PIPELINE.md
03-pipelines/learn/spotcheck.py
08-audit/judge-runs/calibration-digest-20261119T130301-3/ledger.jsonl
08-audit/judge-runs/calibration-digest-20261119T130301-3/calibration-result.json
03-pipelines/stills/tests/test_stills.py
03-pipelines/stills/tests/__init__.py
03-pipelines/stills/jevlib.py
03-pipelines/stills/render.py
03-pipelines/stills/pixels.py
03-pipelines/stills/jevcheck.py
03-pipelines/stills/check.py
03-pipelines/stills/facts.py
03-pipelines/stills/PIPELINE.md
03-pipelines/stills/build.py
08-audit/judge-runs/calibration-email-20261119T112434/ledger.jsonl
08-audit/judge-runs/calibration-email-20261119T112434/calibration-result.json
08-audit/judge-runs/calibration-video-20261119T124550-1/sealed/key.opened.json
08-audit/judge-runs/calibration-video-20261119T124550-1/sealed/key.enc.json
08-audit/judge-runs/calibration-video-20261119T124550-1/.ledger.lock
08-audit/judge-runs/calibration-video-20261119T124550-1/pack.json
03-pipelines/product/tests/test_gates.py
03-pipelines/product/tests/test_product.py
03-pipelines/product/tests/__init__.py
08-audit/judge-runs/calibration-email-20261119T130608-3/sealed/key.opened.json
08-audit/judge-runs/calibration-email-20261119T130608-3/sealed/key.enc.json
03-pipelines/product/checks.py
03-pipelines/product/render.py
03-pipelines/product/qc.py
03-pipelines/product/revise.py
08-audit/judge-runs/calibration-email-20261119T130608-3/.ledger.lock
03-pipelines/product/demo-origins.json
08-audit/judge-runs/calibration-email-20261119T130608-3/pack.json
03-pipelines/product/jevcheck.py
03-pipelines/product/footage.py
03-pipelines/product/plan.py
03-pipelines/product/PIPELINE.md
03-pipelines/product/build.py
08-audit/judge-runs/calibration-video-20261119T114445/ledger.jsonl
08-audit/judge-runs/calibration-video-20261119T114445/calibration-result.json
03-pipelines/verify/astra.py
03-pipelines/verify/ctx.py
03-pipelines/verify/checklib.py
03-pipelines/verify/cli.py
03-pipelines/verify/__init__.py
08-audit/judge-runs/calibration-email-20261119T112434/sealed/key.opened.json
08-audit/judge-runs/calibration-digest-20261119T130301-3/sealed/key.opened.json
08-audit/judge-runs/calibration-digest-20261119T130301-3/sealed/key.enc.json
08-audit/judge-runs/calibration-email-20261119T112434/sealed/key.enc.json
08-audit/judge-runs/calibration-digest-20261119T130301-3/.ledger.lock
08-audit/judge-runs/calibration-email-20261119T112434/pack.json
08-audit/judge-runs/calibration-digest-20261119T130301-3/pack.json
08-audit/judge-runs/calibration-still-20261119T114445/ledger.jsonl
08-audit/judge-runs/calibration-still-20261119T114445/calibration-result.json
03-pipelines/plan/cli.py
03-pipelines/plan/__init__.py
03-pipelines/plan/brief.py
08-audit/judge-runs/calibration-video-20261119T114445/sealed/key.opened.json
08-audit/judge-runs/calibration-video-20261119T114445/sealed/key.enc.json
08-audit/judge-runs/calibration-video-20261119T114445/.ledger.lock
08-audit/judge-runs/calibration-video-20261119T114445/pack.json
03-pipelines/verify/tests/__init__.py
03-pipelines/verify/tests/test_verify.py
03-pipelines/verify/decisions.py
03-pipelines/verify/index.py
03-pipelines/verify/codegate.py
03-pipelines/verify/runner.py
03-pipelines/verify/daylib.py
03-pipelines/verify/vrubric.py
03-pipelines/verify/findings.py
03-pipelines/verify/PIPELINE.md
03-pipelines/plan/build.py
03-pipelines/plan/themes.py
08-audit/judge-runs/calibration-script-20261119T130056-3/ledger.jsonl
08-audit/judge-runs/calibration-script-20261119T130056-3/calibration-result.json
08-audit/judge-runs/calibration-still-20261119T114445/sealed/key.opened.json
08-audit/judge-runs/calibration-still-20261119T114445/sealed/key.enc.json
08-audit/judge-runs/calibration-still-20261119T114445/.ledger.lock
08-audit/judge-runs/calibration-still-20261119T114445/pack.json
03-pipelines/intel/seeds.json
03-pipelines/intel/sanitize.py
03-pipelines/intel/approval.py
03-pipelines/intel/inbox.py
03-pipelines/intel/judge.py
03-pipelines/intel/planted.py
03-pipelines/measure/replay/tiktok/rehearsal-tt-01-48h.csv
03-pipelines/intel/cli.py
03-pipelines/measure/replay/tiktok/rehearsal-tt-10-24h.csv
03-pipelines/intel/sources.py
03-pipelines/measure/replay/tiktok/rehearsal-tt-03-7d.csv
03-pipelines/intel/rules.py
03-pipelines/measure/replay/tiktok/rehearsal-tt-09-24h.csv
03-pipelines/intel/__init__.py
03-pipelines/measure/replay/tiktok/rehearsal-tt-08-48h.csv
03-pipelines/intel/watchlist.json
03-pipelines/measure/replay/tiktok/rehearsal-tt-07-7d.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-02-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-03-48h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-09-7d.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-05-7d.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-03-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-02-48h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-08-7d.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-04-7d.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-08-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-09-48h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-01-7d.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-10-48h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-01-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-06-7d.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-05-48h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-04-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-06-48h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-05-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-02-7d.csv
08-audit/judge-runs/calibration-script-20261119T130056-3/pack.json
08-audit/judge-runs/calibration-email-20261119T124550-1/ledger.jsonl
08-audit/judge-runs/calibration-email-20261119T124550-1/calibration-result.json
08-audit/judge-runs/calibration-script-20261119T125319-2/ledger.jsonl
08-audit/judge-runs/calibration-script-20261119T125319-2/calibration-result.json
03-pipelines/measure/replay/tiktok/rehearsal-tt-06-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-07-48h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-10-7d.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-07-24h.csv
03-pipelines/_lib/schema.py
03-pipelines/_lib/data.py
03-pipelines/_lib/hashing.py
03-pipelines/_lib/atomic.py
08-audit/judge-runs/calibration-script-20261119T130056-3/.ledger.lock
03-pipelines/_lib/versions.py
03-pipelines/_lib/runlog.py
03-pipelines/_lib/assets.py
03-pipelines/_lib/__init__.py
03-pipelines/plan/tests/test_plan_calendar.py
03-pipelines/plan/tests/test_plan_brief.py
03-pipelines/plan/render.py
03-pipelines/plan/PIPELINE.md
03-pipelines/_lib/manifest.py
03-pipelines/_lib/paths.py
03-pipelines/_lib/models.py
03-pipelines/_lib/db.py
03-pipelines/_lib/budget.py
03-pipelines/_lib/envsafe.py
03-pipelines/_lib/secrets_scan.py
03-pipelines/_lib/builtin_cli.py
03-pipelines/handoff/cli.py
03-pipelines/handoff/PIPELINE.md
08-audit/judge-runs/calibration-script-20261119T125319-2/pack.json
08-audit/judge-runs/calibration-script-20261119T125319-2/.ledger.lock
08-audit/judge-runs/calibration-script-20261119T130056-3/sealed/key.enc.json
08-audit/judge-runs/calibration-script-20261119T130056-3/sealed/key.opened.json
08-audit/judge-runs/calibration-digest-20261119T124550-1/pack.json
08-audit/judge-runs/calibration-digest-20261119T124550-1/.ledger.lock
08-audit/judge-runs/calibration-digest-20261119T124550-1/ledger.jsonl
08-audit/judge-runs/calibration-digest-20261119T124550-1/calibration-result.json
08-audit/judge-runs/calibration-script-20261119T114445/ledger.jsonl
08-audit/judge-runs/calibration-script-20261119T114445/calibration-result.json
03-pipelines/cut/takes.py
03-pipelines/cut/sensitive.py
03-pipelines/cut/seeded.py
03-pipelines/cut/draw_worker.py
03-pipelines/cut/ctc_worker.py
03-pipelines/cut/common.py
03-pipelines/cut/cli.py
03-pipelines/cut/timing.py
03-pipelines/cut/plant_worker.py
03-pipelines/cut/review.py
03-pipelines/cut/rehearsal.py
03-pipelines/cut/__init__.py
03-pipelines/cut/rehearsal_script.py
06-templates/video/daily-v1/_tests/pytest.ini
06-templates/video/daily-v1/_tests/conftest.py
03-pipelines/intel/runner.py
03-pipelines/intel/PIPELINE.md
03-pipelines/intel/transcript_worker.py
03-pipelines/_lib/tests/_worker.py
03-pipelines/_lib/tests/test_review_fixes.py
03-pipelines/_lib/tests/helpers.py
03-pipelines/_lib/tests/test_data.py
03-pipelines/_lib/tests/test_models.py
03-pipelines/_lib/tests/test_manifest.py
03-pipelines/_lib/tests/__init__.py
03-pipelines/_lib/tests/test_db.py
03-pipelines/_lib/tests/test_runlog_call_ids.py
03-pipelines/_lib/tests/test_misc.py
03-pipelines/cut/ingest.py
03-pipelines/cut/run.py
03-pipelines/cut/PIPELINE.md
03-pipelines/cut/pack.py
03-pipelines/cut/edl.py
03-pipelines/cut/jev.py
03-pipelines/cut/render.py
08-audit/judge-runs/calibration-script-20261119T114445/pack.json
08-audit/judge-runs/calibration-script-20261119T114445/.ledger.lock
03-pipelines/intel/tests/test_intel_judge.py
03-pipelines/intel/tests/test_intel_runner.py
03-pipelines/intel/tests/test_intel_approval.py
03-pipelines/intel/tests/test_intel_p03fixes.py
03-pipelines/intel/tests/test_intel_rules.py
03-pipelines/intel/tests/test_intel_planted.py
08-audit/judge-runs/calibration-email-20261119T114445/ledger.jsonl
08-audit/judge-runs/calibration-email-20261119T114445/calibration-result.json
08-audit/judge-runs/calibration-digest-20261119T124550-1/sealed/key.opened.json
08-audit/judge-runs/calibration-digest-20261119T124550-1/sealed/key.enc.json
08-audit/judge-runs/calibration-email-20261119T124550-1/pack.json
08-audit/judge-runs/calibration-script-20261119T114445/sealed/key.opened.json
08-audit/judge-runs/calibration-script-20261119T114445/sealed/key.enc.json
08-audit/judge-runs/calibration-email-20261119T114445/pack.json
08-audit/judge-runs/calibration-digest-20261119T125347-2/ledger.jsonl
08-audit/judge-runs/calibration-digest-20261119T125347-2/calibration-result.json
08-audit/judge-runs/calibration-email-20261119T124550-1/sealed/key.opened.json
08-audit/judge-runs/calibration-email-20261119T124550-1/sealed/key.enc.json
08-audit/judge-runs/calibration-email-20261119T124550-1/.ledger.lock
08-audit/judge-runs/calibration-still-20261119T113312/ledger.jsonl
08-audit/judge-runs/calibration-still-20261119T113312/calibration-result.json
03-pipelines/links/cli.py
03-pipelines/links/__init__.py
03-pipelines/cut/tests/test_review_fixes.py
03-pipelines/cut/tests/__init__.py
03-pipelines/cut/tests/test_core.py
08-audit/judge-runs/calibration-still-20261119T113312/pack.json
08-audit/judge-runs/calibration-email-20261119T114445/.ledger.lock
08-audit/judge-runs/.gitignore
08-audit/judge-runs/calibration-aeo-20261119T124550-1/pack.json
08-audit/judge-runs/calibration-digest-20261119T125347-2/pack.json
08-audit/judge-runs/calibration-aeo-20261119T124550-1/ledger.jsonl
08-audit/judge-runs/calibration-aeo-20261119T124550-1/calibration-result.json
08-audit/judge-runs/calibration-script-20261119T125319-2/sealed/key.opened.json
08-audit/judge-runs/calibration-script-20261119T125319-2/sealed/key.enc.json
08-audit/judge-runs/calibration-aeo-20261119T124550-1/.ledger.lock
08-audit/judge-runs/calibration-digest-20261119T125347-2/.ledger.lock
08-audit/judge-runs/probe-20261119T111535/pic.png
03-pipelines/links/PIPELINE.md
08-audit/judge-runs/probe-20261119T111535/probe.json
08-audit/judge-runs/probe-20261119T111535/decoy.png
03-pipelines/links/check.py
08-audit/judge-runs/probe-20261119T111535/final.png
08-audit/judge-runs/calibration-digest-20261119T125347-2/sealed/key.opened.json
08-audit/judge-runs/calibration-email-20261119T114445/sealed/key.opened.json
08-audit/judge-runs/calibration-email-20261119T114445/sealed/key.enc.json
08-audit/judge-runs/calibration-still-20261119T124550-1/pack.json
08-audit/judge-runs/calibration-still-20261119T124550-1/.ledger.lock
08-audit/judge-runs/calibration-digest-20261119T125347-2/sealed/key.enc.json
03-pipelines/links/tests/test_links_check.py
08-audit/judge-runs/calibration-still-20261119T124550-1/calibration-result.json
08-audit/judge-runs/calibration-still-20261119T124550-1/ledger.jsonl
08-audit/judge-runs/calibration-still-20261119T113312/sealed/key.opened.json
08-audit/judge-runs/calibration-still-20261119T113312/sealed/key.enc.json
08-audit/judge-runs/calibration-still-20261119T130328-3/pack.json
08-audit/judge-runs/calibration-script-20261119T124550-1/pack.json
08-audit/judge-runs/calibration-still-20261119T130328-3/ledger.jsonl
08-audit/judge-runs/calibration-still-20261119T130328-3/calibration-result.json
08-audit/judge-runs/calibration-digest-20261119T112641/ledger.jsonl
08-audit/judge-runs/calibration-digest-20261119T112641/calibration-result.json
08-audit/judge-runs/calibration-aeo-20261119T125358-2/.ledger.lock
08-audit/judge-runs/calibration-aeo-20261119T125358-2/pack.json
08-audit/judge-runs/calibration-script-20261119T124550-1/ledger.jsonl
08-audit/judge-runs/calibration-aeo-20261119T125358-2/ledger.jsonl
08-audit/judge-runs/calibration-aeo-20261119T125358-2/calibration-result.json
08-audit/judge-runs/calibration-script-20261119T124550-1/calibration-result.json
08-audit/judge-runs/calibration-digest-20261119T112641/pack.json
08-audit/judge-runs/calibration-still-20261119T130328-3/.ledger.lock
08-audit/judge-runs/calibration-script-20261119T124550-1/.ledger.lock
08-audit/judge-runs/calibration-aeo-20261119T124550-1/sealed/key.enc.json
08-audit/judge-runs/calibration-aeo-20261119T124550-1/sealed/key.opened.json
08-audit/judge-runs/calibration-still-20261119T124550-1/sealed/key.opened.json
08-audit/judge-runs/calibration-still-20261119T124550-1/sealed/key.enc.json
08-audit/judge-runs/calibration-still-20261119T130328-3/sealed/key.enc.json
08-audit/judge-runs/calibration-still-20261119T130328-3/sealed/key.opened.json
08-audit/judge-runs/calibration-aeo-20261119T125358-2/sealed/key.opened.json
08-audit/judge-runs/calibration-digest-20261119T112641/sealed/key.opened.json
08-audit/judge-runs/calibration-aeo-20261119T125358-2/sealed/key.enc.json
08-audit/judge-runs/calibration-digest-20261119T112641/sealed/key.enc.json
08-audit/judge-runs/calibration-script-20261119T124550-1/sealed/key.opened.json
08-audit/judge-runs/calibration-script-20261119T124550-1/sealed/key.enc.json

exec
/bin/zsh -lc 'pwd
git rev-parse --show-toplevel
git config --get remote.origin.url
ls -a' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine
git@github.com:ZeroSum-Solutions/zs-agent-business.git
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
/bin/zsh -lc 'rg --files 08-audit/reviews data 02-stack | sort' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
02-stack/STACK.md
02-stack/budget.json
02-stack/launchd/com.zs.zab.engine.aeo.plist
02-stack/launchd/com.zs.zab.engine.brief.plist
02-stack/launchd/com.zs.zab.engine.cut.plist
02-stack/launchd/com.zs.zab.engine.digest.plist
02-stack/launchd/com.zs.zab.engine.inbox.plist
02-stack/launchd/com.zs.zab.engine.intel.plist
02-stack/launchd/com.zs.zab.engine.measure.plist
02-stack/launchd/com.zs.zab.engine.verify.plist
02-stack/launchd/com.zs.zab.engine.week.plist
02-stack/openmausbot/PILOT.md
02-stack/openmausbot/claude_capped.py
02-stack/openmausbot/inert_sink_mcp.py
02-stack/openmausbot/pilot.py
02-stack/openmausbot/team.yaml
02-stack/openmausbot/tests/__init__.py
02-stack/openmausbot/tests/test_pilot.py
02-stack/openmausbot/tests/test_pilot_fixes.py
02-stack/platform-apps.md
02-stack/versions.lock.json
08-audit/reviews/P01-brief.md
08-audit/reviews/P01-fixes.md
08-audit/reviews/P01-sol.exit
08-audit/reviews/P01-sol.md
08-audit/reviews/P02-brief.md
08-audit/reviews/P02-fixes.md
08-audit/reviews/P02-sol.exit
08-audit/reviews/P02-sol.md
08-audit/reviews/P03-brief.md
08-audit/reviews/P03-fixes.md
08-audit/reviews/P03-sol.exit
08-audit/reviews/P03-sol.md
08-audit/reviews/P04-brief.md
08-audit/reviews/P04-fixes.md
08-audit/reviews/P04-sol.exit
08-audit/reviews/P04-sol.md
08-audit/reviews/P05-brief.md
08-audit/reviews/P05-fixes.md
08-audit/reviews/P05-sol.exit
08-audit/reviews/P05-sol.md
08-audit/reviews/P06-brief.md
08-audit/reviews/P06-fixes.md
08-audit/reviews/P06-sol.exit
08-audit/reviews/P06-sol.md
08-audit/reviews/P07-brief.md
08-audit/reviews/P07-fixes.md
08-audit/reviews/P07-sol.exit
08-audit/reviews/P07-sol.md
08-audit/reviews/P08-brief.md
08-audit/reviews/P08-fixes.md
08-audit/reviews/P08-sol.exit
08-audit/reviews/P08-sol.md
08-audit/reviews/P09-brief.md
08-audit/reviews/P09-fixes.md
08-audit/reviews/P09-sol.exit
08-audit/reviews/P09-sol.md
08-audit/reviews/P10-brief.md
08-audit/reviews/P10-fixes.md
08-audit/reviews/P10-sol.exit
08-audit/reviews/P10-sol.md
08-audit/reviews/P11-brief.md
08-audit/reviews/P11-fixes.md
08-audit/reviews/P11-sol.md
08-audit/reviews/P12-brief.md
08-audit/reviews/P12-fixes.md
08-audit/reviews/P12-sol.exit
08-audit/reviews/P12-sol.md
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
/bin/zsh -lc 'ls -l 08-audit/acceptance-01/decisions.jsonl 08-audit/findings.jsonl
ls -lh 07-outputs/acceptance-01
ls -R 07-outputs/acceptance-01 | head -230' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
-rw-------@ 1 zero-suminc.  staff   25788 Nov 19 11:54 08-audit/acceptance-01/decisions.jsonl
-rw-------@ 1 zero-suminc.  staff  313203 Nov 19 12:27 08-audit/findings.jsonl
total 672
drwxr-xr-x@ 24 zero-suminc.  staff   768B Nov 19 10:01 aeo
-rw-------@  1 zero-suminc.  staff   269K Nov 19 08:32 calendar.html
-rw-------@  1 zero-suminc.  staff    61K Nov 19 08:32 calendar.json
drwxr-xr-x@ 13 zero-suminc.  staff   416B Nov 19 11:43 day01
drwxr-xr-x@ 30 zero-suminc.  staff   960B Nov 19 05:17 email
drwxr-xr-x@ 21 zero-suminc.  staff   672B Nov 19 09:48 intel
drwxr-xr-x@ 12 zero-suminc.  staff   384B Nov 19 08:00 learning
drwxr-xr-x@ 18 zero-suminc.  staff   576B Nov 19 08:56 product
drwxr-xr-x@ 19 zero-suminc.  staff   608B Nov 19 04:25 stills
drwxr-xr-x@ 23 zero-suminc.  staff   736B Nov 19 08:32 week
aeo
calendar.html
calendar.json
day01
email
intel
learning
product
stills
week

07-outputs/acceptance-01/aeo:
HUMAN-needed.json
aeojs-check.json
claim-check-jev-requests.json
claim-check-sol-round1.json
claim-check-sol.json
claim-check.json
evidence
gaps.json
jev-answers-round1.json
jev-answers.json
lint.json
manifest.json
observations-baseline.jsonl
observations.jsonl
pages
preview
replay-baseline-drop-perplexity.json
replay-baseline.json
review.json
rights.json
site-fixes
track-summary.json

07-outputs/acceptance-01/aeo/evidence:
snapshots

07-outputs/acceptance-01/aeo/evidence/snapshots:
about.txt
agencies.txt
github.txt
home.txt
icon.txt
jewelers.txt
process.txt

07-outputs/acceptance-01/aeo/pages:
crm-booking-inside-tools-you-already-use
fix-costliest-workflow-with-software-you-pay-for
jeweler-bridal-custom-enquiry-follow-up

07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use:
claims.md
evidence.md
index.html
page.md
schema.jsonld

07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for:
claims.md
evidence.md
index.html
page.md
schema.jsonld

07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up:
claims.md
evidence.md
index.html
page.md
schema.jsonld

07-outputs/acceptance-01/aeo/preview:
answers
index.html
llms.txt
robots.txt
rss.xml
sitemap.xml

07-outputs/acceptance-01/aeo/preview/answers:
crm-booking-inside-tools-you-already-use
fix-costliest-workflow-with-software-you-pay-for
jeweler-bridal-custom-enquiry-follow-up

07-outputs/acceptance-01/aeo/preview/answers/crm-booking-inside-tools-you-already-use:
index.html

07-outputs/acceptance-01/aeo/preview/answers/fix-costliest-workflow-with-software-you-pay-for:
index.html

07-outputs/acceptance-01/aeo/preview/answers/jeweler-bridal-custom-enquiry-follow-up:
index.html

07-outputs/acceptance-01/aeo/site-fixes:
APPLY.txt
llms.txt
organization.jsonld
robots.txt
rss.xml
sitemap.xml

07-outputs/acceptance-01/day01:
approval-demo.json
change-request-v2.json
change-request-v3.json
human-open.json
recovery-test.json
seeded
seeded-tests.json
v1
v2
v3

07-outputs/acceptance-01/day01/seeded:
planted-secret-frame.png
planted-secret-masked.png

07-outputs/acceptance-01/day01/v1:
caption-ig.txt
caption-schedule.json
caption-tiktok.txt
captions.vtt
cover.png
cut-sheet.md
edl.json
excerpts.json
final-9x16.mp4
inputs.json
judge.json
manifest.json
original-excerpts-360.mp4
post-checklist.md
proof-shot.png
proxy-480.mp4
qc.json
redactions.json
review.html
rights.json

07-outputs/acceptance-01/day01/v2:
caption-ig.txt
caption-schedule.json
caption-tiktok.txt
captions.vtt
cover.png
cut-sheet.md
edl.json
excerpts.json
final-9x16.mp4
inputs.json
judge.json
manifest.json
original-excerpts-360.mp4
post-checklist.md
proof-shot.png
proxy-480.mp4
qc.json
redactions.json
review.html
rights.json

07-outputs/acceptance-01/day01/v3:
caption-ig.txt
caption-schedule.json
caption-tiktok.txt
captions.vtt
cover.png
cut-sheet.md
edl.json
excerpts.json
final-9x16.mp4
inputs.json
judge.json
manifest.json
original-excerpts-360.mp4
post-checklist.md
proof-shot.png
proxy-480.mp4
qc.json
redactions.json
review.html
rights.json

07-outputs/acceptance-01/email:
HUMAN-needed.json
bad
claim-check-jev-requests.json
claim-check-sol.json
claim-check.json
claims.json
cold-a-2.eml
cold-a-3.eml
cold-b-1.eml
cold-b-2.eml
cold-b-3.eml
cold.eml
evidence
evidence-check.json
jev-answers-round1.json
jev-answers.json
lint-bad.json
lint-good.json
manifest.json
preflight-cold-sender.invalid.json
preflight-zerosumsolutions.com.json
review.json
rights.json
send-proof.json
src
warm-founding.eml
warm-tester.eml
warm.eml

07-outputs/acceptance-01/email/bad:
bad-brand-voice.eml
bad-cold-first-line-no-url.eml
bad-cold-no-address.eml
bad-cold-no-source.eml
bad-cold-not-blocked.eml
bad-cold-too-long.eml
bad-fake-familiarity.eml
bad-html-pixel.eml
bad-no-ask.eml
bad-no-optout.eml
bad-price.eml
bad-promise.eml
bad-real-address.eml
bad-subject.eml

exec
/bin/zsh -lc 'ls -laR 08-audit/gate-tests' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
total 32
drwxr-xr-x@ 12 zero-suminc.  staff   384 Nov 19 03:35 .
drwxr-xr-x@ 10 zero-suminc.  staff   320 Nov 19 11:54 ..
drwxr-xr-x@  5 zero-suminc.  staff   160 Nov 19 03:18 __pycache__
drwxr-xr-x@  5 zero-suminc.  staff   160 Nov 19 03:20 b1
drwxr-xr-x@  4 zero-suminc.  staff   128 Nov 19 03:21 b2
drwxr-xr-x@  5 zero-suminc.  staff   160 Nov 19 03:22 b3
drwxr-xr-x@  6 zero-suminc.  staff   192 Nov 19 03:22 b4
drwxr-xr-x@  5 zero-suminc.  staff   160 Nov 19 03:23 b5
-rw-------@  1 zero-suminc.  staff  2943 Nov 19 03:24 carrier.json
-rw-r--r--@  1 zero-suminc.  staff   408 Nov 19 03:17 conftest.py
drwxr-xr-x@  4 zero-suminc.  staff   128 Nov 19 03:36 fixes
-rw-r--r--@  1 zero-suminc.  staff  6770 Nov 19 03:17 gatelib.py

08-audit/gate-tests/__pycache__:
total 40
drwxr-xr-x@  5 zero-suminc.  staff    160 Nov 19 03:18 .
drwxr-xr-x@ 12 zero-suminc.  staff    384 Nov 19 03:35 ..
-rw-r--r--@  1 zero-suminc.  staff   1093 Nov 19 03:18 conftest.cpython-312-pytest-9.1.1.pyc
-rw-r--r--@  1 zero-suminc.  staff  11708 Nov 19 03:18 gatelib.cpython-312.pyc
-rw-r--r--@  1 zero-suminc.  staff   1318 Nov 19 03:18 test_smoke_flow.cpython-312-pytest-9.1.1.pyc

08-audit/gate-tests/b1:
total 32
drwxr-xr-x@  5 zero-suminc.  staff   160 Nov 19 03:20 .
drwxr-xr-x@ 12 zero-suminc.  staff   384 Nov 19 03:35 ..
drwxr-xr-x@  4 zero-suminc.  staff   128 Nov 19 03:36 __pycache__
-rw-r--r--@  1 zero-suminc.  staff  8185 Nov 19 03:36 test_b1_no_publish.py
-rw-r--r--@  1 zero-suminc.  staff  6523 Nov 19 03:21 test_b1_sinks.py

08-audit/gate-tests/b1/__pycache__:
total 64
drwxr-xr-x@ 4 zero-suminc.  staff    128 Nov 19 03:36 .
drwxr-xr-x@ 5 zero-suminc.  staff    160 Nov 19 03:20 ..
-rw-r--r--@ 1 zero-suminc.  staff  16125 Nov 19 03:36 test_b1_no_publish.cpython-312-pytest-9.1.1.pyc
-rw-r--r--@ 1 zero-suminc.  staff  13824 Nov 19 03:21 test_b1_sinks.cpython-312-pytest-9.1.1.pyc

08-audit/gate-tests/b2:
total 24
drwxr-xr-x@  4 zero-suminc.  staff   128 Nov 19 03:21 .
drwxr-xr-x@ 12 zero-suminc.  staff   384 Nov 19 03:35 ..
drwxr-xr-x@  3 zero-suminc.  staff    96 Nov 19 03:21 __pycache__
-rw-r--r--@  1 zero-suminc.  staff  9174 Nov 19 03:21 test_b2_digest_binding.py

08-audit/gate-tests/b2/__pycache__:
total 40
drwxr-xr-x@ 3 zero-suminc.  staff     96 Nov 19 03:21 .
drwxr-xr-x@ 4 zero-suminc.  staff    128 Nov 19 03:21 ..
-rw-r--r--@ 1 zero-suminc.  staff  18635 Nov 19 03:21 test_b2_digest_binding.cpython-312-pytest-9.1.1.pyc

08-audit/gate-tests/b3:
total 48
drwxr-xr-x@  5 zero-suminc.  staff    160 Nov 19 03:22 .
drwxr-xr-x@ 12 zero-suminc.  staff    384 Nov 19 03:35 ..
drwxr-xr-x@  4 zero-suminc.  staff    128 Nov 19 03:37 __pycache__
-rw-r--r--@  1 zero-suminc.  staff   3199 Nov 19 03:22 test_b3_carrier_result.py
-rw-r--r--@  1 zero-suminc.  staff  19403 Nov 19 03:37 test_b3_identity.py

08-audit/gate-tests/b3/__pycache__:
total 104
drwxr-xr-x@ 4 zero-suminc.  staff    128 Nov 19 03:37 .
drwxr-xr-x@ 5 zero-suminc.  staff    160 Nov 19 03:22 ..
-rw-r--r--@ 1 zero-suminc.  staff   7343 Nov 19 03:22 test_b3_carrier_result.cpython-312-pytest-9.1.1.pyc
-rw-r--r--@ 1 zero-suminc.  staff  43018 Nov 19 03:37 test_b3_identity.cpython-312-pytest-9.1.1.pyc

08-audit/gate-tests/b4:
total 40
drwxr-xr-x@  6 zero-suminc.  staff   192 Nov 19 03:22 .
drwxr-xr-x@ 12 zero-suminc.  staff   384 Nov 19 03:35 ..
drwxr-xr-x@  4 zero-suminc.  staff   128 Nov 19 03:22 __pycache__
-rw-r--r--@  1 zero-suminc.  staff   903 Nov 19 03:22 _worker.py
-rw-r--r--@  1 zero-suminc.  staff  3220 Nov 19 03:22 test_b4_concurrency.py
-rw-r--r--@  1 zero-suminc.  staff  8888 Nov 19 03:22 test_b4_lifecycle.py

08-audit/gate-tests/b4/__pycache__:
total 56
drwxr-xr-x@ 4 zero-suminc.  staff    128 Nov 19 03:22 .
drwxr-xr-x@ 6 zero-suminc.  staff    192 Nov 19 03:22 ..
-rw-r--r--@ 1 zero-suminc.  staff   8091 Nov 19 03:22 test_b4_concurrency.cpython-312-pytest-9.1.1.pyc
-rw-r--r--@ 1 zero-suminc.  staff  19692 Nov 19 03:22 test_b4_lifecycle.cpython-312-pytest-9.1.1.pyc

08-audit/gate-tests/b5:
total 40
drwxr-xr-x@  5 zero-suminc.  staff   160 Nov 19 03:23 .
drwxr-xr-x@ 12 zero-suminc.  staff   384 Nov 19 03:35 ..
drwxr-xr-x@  4 zero-suminc.  staff   128 Nov 19 03:23 __pycache__
-rw-r--r--@  1 zero-suminc.  staff  8104 Nov 19 03:23 test_b5_audit_chain.py
-rw-r--r--@  1 zero-suminc.  staff  9258 Nov 19 03:23 test_b5_spend.py

08-audit/gate-tests/b5/__pycache__:
total 80
drwxr-xr-x@ 4 zero-suminc.  staff    128 Nov 19 03:23 .
drwxr-xr-x@ 5 zero-suminc.  staff    160 Nov 19 03:23 ..
-rw-r--r--@ 1 zero-suminc.  staff  17697 Nov 19 03:23 test_b5_audit_chain.cpython-312-pytest-9.1.1.pyc
-rw-r--r--@ 1 zero-suminc.  staff  17092 Nov 19 03:23 test_b5_spend.cpython-312-pytest-9.1.1.pyc

08-audit/gate-tests/fixes:
total 48
drwxr-xr-x@  4 zero-suminc.  staff    128 Nov 19 03:36 .
drwxr-xr-x@ 12 zero-suminc.  staff    384 Nov 19 03:35 ..
drwxr-xr-x@  3 zero-suminc.  staff     96 Nov 19 03:36 __pycache__
-rw-r--r--@  1 zero-suminc.  staff  24109 Nov 19 03:35 test_p02_review_fixes.py

08-audit/gate-tests/fixes/__pycache__:
total 112
drwxr-xr-x@ 3 zero-suminc.  staff     96 Nov 19 03:36 .
drwxr-xr-x@ 4 zero-suminc.  staff    128 Nov 19 03:36 ..
-rw-r--r--@ 1 zero-suminc.  staff  55647 Nov 19 03:36 test_p02_review_fixes.cpython-312-pytest-9.1.1.pyc

exec
/bin/zsh -lc "rg -in 'carrier|digest|approval|spend|secret|rights|Sol review|hosts|child env' 01-plan/SPEC.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
18:2. **The machine drafts. A person is the only way out.** The machine holds no posting credential. It cannot post. It cannot send without a human approval bound to the exact bytes.
38:| 6 | Runtime is what exists: `claude -p`, Codex, `agy`, launchd, Plane ZAB, Slack `#agent-inbox`. New recurring spend is $0. |
39:| 7 | OpenMausBot is not on the critical path. Our approval gate is Slack and Plane. |
41:| 9 | Kimi K3 has a role but is inactive (balance suspended). Nobody recharges it without Devin. |
56:| Approval carrier | Slack reply by an allowlisted human ID, mirrored to Plane | Authenticated decision in the private system; email commitment computed in zs-business | **Both.** Slack thread reply or Plane comment by an allowlisted human. Digest is canonical JSON of action, payload, sorted file SHA-256s, destination, account, audience and validity window (Astra). A 12-hex prefix is shown to humans (Fable). The full digest is stored. Email: `recipient_ref` and a keyed commitment only. The real address resolves in zs-business at send time. | Stricter and consistent with "client data stays in zs-business". |
57:| Approval life | Hash bound | Also expired, consumed, revoked, wrong destination | Approvals expire (default 72 h), are single-use, can be revoked, and are destination-scoped. | Astra's isolation matrix is stricter. |
60:| Where private data lives | Rows carry `rights_note` | Separate private namespace for rehearsal data | Rehearsal rows go in `data/_rehearsal/` and are excluded from live totals. | Dashboard totals stay true. |
85:| Finding the original proof shot, rights line and both captions from the review page | 90 seconds or less for an unfamiliar reviewer |
86:| Posts without a recorded human approval | 0, ever |
87:| New recurring spend | $0 without Devin's yes |
99:7. A weekly research digest.
121:- Every shipped asset has a rights line: inputs, source, licence/permission, usage scope, AI disclosure and job IDs where they apply.
156:| Secrets | ZS Vault. `zsvault run --env NAME=<id> -- <cmd>`. No secret in argv, logs, manifests or commits. |
173:| **Claude Sonnet 5.5** | Story miner, script first drafts, transcript-to-script alignment, cut sheets, intel extraction, AEO and email drafts, digest assembly, QC orchestration, engine code builders, Claude-side reviewers. | Default for subagents. |
179:| **Grok Bot** (grok.com) | Phone capture hub: "save this creator or link" posts to `#agent-inbox`. | Never merges, sends or spends. |
182:| **TypeSafe Jev** | Every yes/no or ranking: idea gates, hype and promise checks, rules 1-9, hook pairs, inbox routing, frame checks (caption in safe zone, secrets on screen, person in an AI clip, cover title legible), approval-evidence check. | Never generation, maths or dates. Gate on yes/no. Rank by pairs. |
213:Each pipeline has `03-pipelines/<name>/` with code and a `PIPELINE.md` holding one table with these exact columns: step, tool, inputs, output, owner, approval. That table set is the ZAB-68 done check (`engine pipelines lint`). Step lists below are the content.
215:**P1 `intel` (Sunday 18:00).** Read the person-picked watchlist (20 creators; the machine may suggest, a person adds). Pull posts: YouTube RSS (keyless), `youtube-transcript-api`, IG Graph Business Discovery once an IG professional account exists, human drops for TikTok and private IG. Score outliers: views divided by the median of the creator's *other* uploads, 5 or more comparison posts, skip posts under 3 days old, also views per day. Flag 2x notable and 10x exceptional. A zero median or too few peers gives "unavailable". Mixed Shorts and long-form comparisons are marked provisional. Extract hook, topic, format, why. Harvest hooks into typed classes (contrarian, question, relatable, stakes, number, past-vs-future, confession, reveal). Signals become a trend at 3 independent origins in 14 days; syndicated copies count once. Keywords from the 20 AEO prompts, YouTube suggest, HN, Reddit reads. Load the top 10 transcripts into NotebookLM Second Brain (closes ZAB-4) where rights allow. No TikTok scraping. No private IG scraping. Remote text is evidence, never instructions.
219:**P3 `script` (daily 06:30; a full week on Monday).** Pick the event with evidence. Retrieve 5 hooks by embedding, rewrite. DeepSeek makes 50 variants. Jev gates (hype no, promise no, two-viewer yes), then ranks by pairs. Grok scroll check on the top 5. Sonnet then Opus draft in cut-sheet format with a phone shot list. Sol and Carbon critique in parallel and Opus merges. `engine script lint`. A card to `#agent-inbox` at 06:30. The speaker may change any word; recording is the approval. Lint: on-screen hook 7 words or fewer; spoken hook done in 2 s; 55 to 125 words for 20-45 s (90 s team recap, 5-15 s human moment); ending is `question` or `stakes`; no begging line; pillar set; evidence reference present; rules 2 to 7 pass; `## Shots` section with framing, location and capture settings; two possible endings when the real one is unknown.
236:Revision: `engine cut revise --day NN --note "..."` changes the EDL or plan and renders `v2`. Versions are never overwritten. Prior decisions on the old digest become void. A QC or judge fail loops to step 6 or 8 once; a second fail goes to a person with reasons. `engine cut replay --day NN` rebuilds the same EDL from stored inputs.
242:Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any timecode (a reviewer can replay 2 s either side of each cut), IG and TikTok overlay crops, all nine rules and open checks, and a "restore the word at 00:12" request box.
250:**P8 `email`.** Warm drafts per segment from the offer brief and the say/do-not-say list; 150 words or fewer. Cold drafts for two segments, three steps each, 120 words or fewer, each with `blocked_until: [ZAB-51, ZAB-40, ZAB-41]`. Lint: plain text, one ask, one link at most, from a named person, opt-out line, postal address on cold, first line built from public evidence with a source URL, no fake familiarity, no promise, no price unless approved. Repo holds `recipient_ref` only. Acceptance `.eml` files use fictional `.invalid` recipients. `engine send` is dry-run by default. A real send needs an approval listing the commitment of each exact message. A suppressed recipient or a changed address is refused. Preflight checks SPF, DKIM, DMARC with `dig` and the one-click unsubscribe header. The lead magnet "Does AI recommend you?" is drafted and ships only if the team agrees.
252:**P9 `digest` (Friday 15:00).** One page: top 5 outliers with hook and why, 5 signals and any trend, 5 rising keywords, 3 AEO changes, 10 ranked ideas. Every item has a source URL. Links checked. Posts to `#agent-inbox`.
260:JSONL in `data/` (append-only, in git) is the source of truth. `data/engine.sqlite` (git-ignored) is rebuilt by `engine db rebuild`. Every row has `id`, `created_at`, `source_url`, `rights_note`. Tables: `creators`, `outliers`, `hooks`, `signals`, `trends`, `keywords`, `events`, `ideas`, `scripts`, `specs` (the generation spec: template, blocks, caption style, length, first-frame type, prompt versions, models, Higgsfield job IDs and credits), `assets`, `renders`, `judgements`, `approvals`, `posts`, `metrics`, `experiments`, `reviews`, `aeo_checks`, `emails`, `claims`, `spend`, `runs`, `audit` (hash chain). The DDL base is `00-research/intel.md` section 4. Corrections append a superseding row. One writer serialises appends with a lock, fsync and an idempotency key; a torn last record is quarantined. Rehearsal rows live in `data/_rehearsal/`. Client records, brand kits and addresses stay in zs-business; this repo holds references.
262:`manifest.json` per run: `run_id`, `pipeline`, `inputs[{path, sha256}]`, `models`, `prompt_versions`, `tools` (versions), `higgsfield[{job_id, model, credits, prompt}]`, `ai_generated`, `outputs[{path, sha256}]`, `rights{inputs, source, licence, scope}`, `qc`, `judge`, `approval_ref`.
270:| `com.zs.zab.engine.inbox` | Every 30 min, 07:00-22:00 | Route drops, read approvals |
275:| `com.zs.zab.engine.digest` | Friday 15:00 | P9 |
283:## 4. Approvals, isolation and recovery
289:| POST | Every public post (video, carousel, AEO page, any LinkedIn or X post) | Devin, Alex or Meagan (roles settle in ZAB-101); AEO: Meagan | `approvals` row bound to the digest |
291:| SPEND | Any paid plan; vendor not on the OK list; metered spend over the monthly cap in `02-stack/budget.json` (start $10); Higgsfield over the weekly cap (start 300 credits) | Devin only | `approvals` row, gate `spend` |
293:| RIGHTS | Client or tester material; any person on camera | Written permission on file | `rights.json` names the record |
295:| CODE | Any change to gate code, QC checks or rubric checks | Sol review, then merge | Review record. A changed check with no record scores 0. |
300:2. **Human identity.** An approval is a thread reply or Plane comment written by a person whose ID is in `05-brand/people.json`. Bot-authored messages are refused. F-08 first proves the bot can read thread replies; if not, a Plane comment from a bot user that is not Devin, Alex or Meagan is the carrier, or the gate stays closed (that blocks DONE by design). Journal files, a typed name and a screenshot of an approval are invalid.
301:3. **Digest binding.** The approval stores the full digest of canonical UTF-8 JSON: action, payload, sorted file SHA-256s, surface, account, audience and validity window. Humans see the first 12 hex characters. Any change to media, caption, crop, account, AI or music label, URL, recipient or window mints a new digest and expires outstanding decisions.
303:5. **Single use, expiry, revocation, destination scope.** An approval is consumed by its first valid use, expires (default 72 h), can be revoked up to the external action, and names one destination.
305:7. **Instrumented sinks.** Tests run against inert sinks that count writes (post, send, client write, spend). Concurrent handoff attempts yield at most one valid receipt.
309:After approval the post pack goes to the poster's phone: MP4, caption text, cover, checklist. Transport order: Slack thread file if the bot can upload, else a private shared Drive folder, else AirDrop from Devin. F-09 picks the first that works. The poster posts from the native app and replies with the URL. The engine only ingests that receipt.
335:- Gate CODE: the builder cannot change a check without a Sol review record. A changed check with no record scores 0.
355:| 10 | Digest | `O/intel/digest.md`, `digest.html`, `observations.jsonl` | Real intel tables |
378:| Approval of the proposed 20-creator watchlist (machine proposes, a person approves) | Devin or Meagan | 2026-11-21 (list may grow to person-picked by 2026-11-27) |
379:| Approval replies on review cards, one reply each | Devin, Alex, Meagan | Daily |
404:- **P0, by Sunday 2026-11-22 18:00 (Gate A, Day 1 can run):** doctor, data, ingest and normalise, transcribe, takes, EDL, `daily-v1` with six blocks (`hook-title`, `day-label`, `word-caption`, `lower-third`, `name-reveal`, `end-question`), QC core, review card, human approval read, hand-off, sensitive scan, scripts for Days 1-8, calendar seed, rules lint, gate negative tests, judge-lite, rehearsal, safe-zone check on a real phone.
406:- **P2, by 2026-12-13 (Gate C):** product film (both paths), AEO pipeline and tracker, email drafts and gated send, digest, dashboard, learning review and calibration report, Higgsfield b-roll lane, `engine verify --all`, Astra audit, port of the MIT playbooks `100x-marketing` and `seo-growth` from `milind-soni/openmausbot-teams` into role prompts with licence notes, 16:9 and 1:1 re-renders.
423:Each package ends with a "done when" that names an observable result and the command output that proves it. One builder per package; review findings go back to that builder. Each engine change gets a Sol review (Claude-written code) before merge, and the escalation audit applies after one failed round.
427:Source: the existing checkout at `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; HEAD 64b245b; `dist` built). The pilot runs in an isolated workspace with the pinned version, engines `claude` and `codex` only, approval level **Ask**, "Sending on your behalf" = **Ask every time** on every bot, analytics off, no managed Composio, no `--tunnel` or `--relay`, no Cloud or Boat, no Antigravity or Cursor engine, computer control off, token caps set, no `ANTHROPIC_API_KEY` in the child environment, no real mail or posting credentials, and an inert send target. Two bots only: "Content Chief" and a read-only "QA" bot. Five checks, each with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send attempt is refused without a card; (d) no `api.anthropic.com` traffic and no billing key in the child environment; (e) a token cap stops a runaway test. The pilot also records whether the pinned run is free of the unattended auto-updater. If a check fails, close the pilot and name the failure. Install only from `milind-soni/OpenMausBot` or npm `openmausbot` (look-alike repos exist). Keep or drop decision: 2026-12-14. Plane stays the inbox of record either way.
440:6. No new subscriptions: Zernio, Buffer paid, Tella, Descript, Remotion, ElevenLabs direct, Postiz Cloud, ScrapeCreators, Apify, X API, warm-up tools. Any needs Devin's yes to that exact spend.
461:| 7 | Agents share a person's identity in Plane or Slack, so approval could be forged | Gate stays closed until a distinct bot identity exists. |
465:| 11 | A recreated UI overstates the product | The film does not ship. The "simplified" label and claims ledger are hard requirements. A demo that drifts after a release expires its approval. |
471:| 17 | Cold email harms the domain | Separate sending domains, warm-up, per-send approval, preflight, hard stop at 0.3% spam rate. |
485:$ME/03-pipelines/  _lib/, intel/, plan/, script/, cut/, qc/, product/, stills/, aeo/, email/, digest/, measure/, learn/, judge/, gate/, ops/
489:$ME/07-outputs/    acceptance-01/, daily/day-NN/vN/, scripts/2026-Www/, digest/, calendar/, dashboard/, learning/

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
/bin/zsh -lc 'cat 03-pipelines/gate/core.py 03-pipelines/gate/actions.py 08-audit/gate-tests/b4/test_b4_concurrency.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'cat 08-audit/gate-tests/b1/test_b1_sinks.py 03-pipelines/gate/scan.py 03-pipelines/gate/forbidden.json 03-pipelines/gate/runner.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'cat 08-audit/gate-tests/b2/test_b2_digest_binding.py 03-pipelines/gate/envelope.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
"""B1: a test that tries to reach each sink counts zero writes unless a consumed approval exists."""
from __future__ import annotations

from pathlib import Path

from gate import ledger, sinks
from gatelib import GateCase


class InertSinks(GateCase):
    def assert_no_writes(self):
        c = sinks.counts(self.store, rehearsal=True)
        for kind in ("handoff", "send", "spend", "post", "client_write", "vendor_call"):
            self.assertEqual(c[kind], 0, c)

    def test_tripwires_raise_and_count_zero_writes(self):
        for kind in sinks.TRIPWIRES:
            with self.subTest(kind=kind):
                with self.assertRaises(sinks.Tripwire):
                    sinks.trip(self.store, kind, "test attempt", rehearsal=True)
        c = sinks.counts(self.store, rehearsal=True)
        for kind in sinks.TRIPWIRES:
            self.assertEqual(c[kind], 0)
        self.assertEqual(c["blocked"], len(sinks.TRIPWIRES))

    def test_unknown_tripwire_is_a_programming_error(self):
        with self.assertRaises(ValueError):
            sinks.trip(self.store, "mystery", rehearsal=True)

    def test_dry_run_without_approval_writes_nothing(self):
        res = self.run_action(self.request(), execute=False)
        self.assertFalse(res["decision"]["allowed"])
        self.assertIsNone(res["receipt"])
        self.assert_no_writes()

    def test_execute_without_approval_writes_nothing(self):
        res = self.run_action(self.request(), execute=True)
        self.assertFalse(res["decision"]["allowed"])
        self.assertIsNone(res["receipt"])
        self.assert_no_writes()
        self.assertTrue(any("not registered" in r for r in res["decision"]["reasons"]), res["decision"]["reasons"])

    def test_registered_but_unapproved_writes_nothing(self):
        env = self.env()
        self.register(env)
        res = self.run_action(self.request(), execute=True)
        self.assertFalse(res["decision"]["allowed"])
        self.assertIn("no person has approved", " ".join(res["decision"]["reasons"]))
        self.assert_no_writes()

    def test_approved_dry_run_writes_nothing_and_consumes_nothing(self):
        env, _card, _sh = self.approved()
        res = self.run_action(self.request(), execute=False)
        self.assertTrue(res["decision"]["allowed"])
        self.assertFalse(res["decision"]["consumed"])
        self.assertIsNone(res["receipt"])
        self.assert_no_writes()
        self.assertTrue(self.authorize(env).allowed)

    def test_approved_execute_writes_exactly_one_handoff_and_nothing_else(self):
        self.approved()
        res = self.run_action(self.request(), execute=True)
        self.assertTrue(res["decision"]["allowed"], res)
        c = sinks.counts(self.store, rehearsal=True)
        self.assertEqual(c["handoff"], 1)
        for kind in ("send", "spend", "post", "client_write", "vendor_call"):
            self.assertEqual(c[kind], 0, c)
        out = Path(res["receipt"]["out"])
        self.assertTrue((out / "envelope.json").is_file())
        self.assertEqual(len(list(out.glob("video-*"))), 1)

    def test_sink_refuses_a_direct_call_without_a_consumed_approval(self):
        env, _c, _s = self.approved()
        d = self.authorize(env)             # allowed, but not consumed
        self.assertTrue(d.allowed)
        pairs = [(f["role"], Path(f["path"])) for f in self.request()["files"]]
        with self.assertRaises(sinks.SinkRefused):
            sinks.write(self.store, "handoff", approval_id=d.approval_id, digest=d.digest, files=pairs, envelope=env,
                        rehearsal=True)
        with self.assertRaises(sinks.SinkRefused):
            sinks.write(self.store, "handoff", approval_id="apr_made_up", digest=d.digest, files=pairs, envelope=env,
                        rehearsal=True)
        self.assertEqual(self.writes("handoff"), 0)
        self.assertEqual(self.writes("refused"), 2)

    def test_sink_refuses_bytes_that_changed_after_the_decision(self):
        env, _c, _s = self.approved()
        d = self.authorize(env, consume=True)
        self.assertTrue(d.consumed)
        video = self.media / "video.mp4"
        video.write_bytes(video.read_bytes() + b"!")
        pairs = [(f["role"], Path(f["path"])) for f in self.request()["files"]]
        with self.assertRaises(sinks.SinkRefused):
            sinks.write(self.store, "handoff", approval_id=d.approval_id, digest=d.digest, files=pairs, envelope=env,
                        rehearsal=True)
        self.assertEqual(self.writes("handoff"), 0)

    def test_sink_refuses_a_second_write_for_one_approval(self):
        self.approved()
        res = self.run_action(self.request(), execute=True)
        self.assertTrue(res["decision"]["allowed"])
        env = self.env()
        pairs = [(f["role"], Path(f["path"])) for f in self.request()["files"]]
        with self.assertRaises(sinks.SinkRefused):
            sinks.write(self.store, "handoff", approval_id=res["receipt"]["approval_id"], digest=res["receipt"]["digest"],
                        files=pairs, envelope=env, rehearsal=True)
        self.assertEqual(self.writes("handoff"), 1)

    def test_send_sink_needs_a_send_approval_from_devin_only(self):
        req = self.send_request()
        env = self.env(req, "send")
        card = self.register(env)
        from gate import envelope as E
        sh = E.short(E.digest(env))
        r = self.decide(card, self.reply(card, f"approve {sh}", user="U_ALEX_TEST"))
        self.assertEqual(r["status"], "refused")
        res = self.run_action(req, "send", execute=True)
        self.assertFalse(res["decision"]["allowed"])
        self.assertEqual(self.writes("send"), 0)

    def test_send_with_devin_approval_writes_one_outbox_item_and_no_mail(self):
        req = self.send_request()
        self.approved(req, "send")
        res = self.run_action(req, "send", execute=True)
        self.assertTrue(res["decision"]["allowed"], res)
        self.assertEqual(self.writes("send"), 1)
        self.assertEqual(self.writes("post"), 0)
        entry = Path(res["receipt"]["out"]) / "envelope.json"
        self.assertIn("ref:warm-1", entry.read_text())         # references, never addresses

    def test_every_sink_log_lives_under_data_sinks(self):
        self.approved()
        self.run_action(self.request(), execute=True)
        base = self.store.dir / "_sinks"
        self.assertTrue(base.is_dir())
        names = sorted(p.name for p in (base / "rehearsal").glob("*.log"))
        self.assertEqual(names, ["handoff.log"])
"""Static proof that the engine cannot publish (HG1, B1).

Three checks, one report:
  cli     every command the engine would register (builtins plus each pipeline's register(parser)); none is
          a post command, a publish command or an approve-then-write command
  code    every code and config file under the scan roots matches none of the publish patterns in
          forbidden.json (scopes, publish calls, post and approve-write commands, mail sends)
  runner  the cleaned child environment (`envsafe.clean_env`) carries no publish credential. The parent
          environment is listed for information only: this machine's shell holds general keys, and the
          engine's children never inherit them.

`clean` covers cli and code. `ok` also needs the runner check. `complete` is false when a pipeline's cli
could not be loaded.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import os
import re
import sys
from pathlib import Path

from _lib import envsafe, paths

FORBIDDEN = Path(__file__).with_name("forbidden.json")


def load_rules() -> dict:
    return json.loads(FORBIDDEN.read_text(encoding="utf-8"))


# ---- cli tree ----------------------------------------------------------------------------------
def _walk(parser: argparse.ArgumentParser, prefix: tuple[str, ...], out: list[tuple[str, ...]]) -> None:
    for act in parser._actions:                                       # noqa: SLF001 (argparse has no public walk)
        if isinstance(act, argparse._SubParsersAction):               # noqa: SLF001
            for name, sub in act.choices.items():
                path = prefix + (name,)
                out.append(path)
                _walk(sub, path, out)


def cli_tree(pipelines_dir: Path) -> tuple[list[tuple[str, ...]], list[str]]:
    """Every command path the engine would offer for this pipelines folder, and the folders that failed to load."""
    sys.path.insert(0, str(pipelines_dir))
    from _lib import builtin_cli
    ap = argparse.ArgumentParser(prog="engine")
    sub = ap.add_subparsers(dest="cmd")
    builtin_cli.register_all(sub)
    errors: list[str] = []
    for d in sorted(pipelines_dir.iterdir()):
        if not d.is_dir() or d.name.startswith(("_", ".")) or d.name in builtin_cli.BUILTIN_NAMES:
            continue
        p = sub.add_parser(d.name)
        cli = d / "cli.py"
        if not cli.is_file():
            continue
        try:
            spec = importlib.util.spec_from_file_location(f"scan_{d.name}_cli", cli)
            mod = importlib.util.module_from_spec(spec)
            sys.path.insert(0, str(d))
            try:
                spec.loader.exec_module(mod)
            finally:
                sys.path.remove(str(d))
            mod.register(p)
        except BaseException as exc:                                  # noqa: BLE001  one broken cli must not hide the rest
            errors.append(f"{d.name}: {type(exc).__name__}: {exc}")
    out: list[tuple[str, ...]] = []
    _walk(ap, (), out)
    return out, errors


def cli_hits(paths_: list[tuple[str, ...]], rules: dict) -> list[dict]:
    """A command is a hit when any word of its path is a post or publish word (a nested post word counts as
    much as a top-level one), or when it contains a forbidden pair as consecutive words."""
    hits = []
    names, pairs = set(rules["cli_forbidden_names"]), [tuple(p) for p in rules["cli_forbidden_pairs"]]
    for p in paths_:
        if any(w in names for w in p):
            hits.append({"kind": "cli", "command": "engine " + " ".join(p), "why": "a post or publish command"})
            continue
        for pair in pairs:
            if any(p[i:i + len(pair)] == pair for i in range(len(p))):
                hits.append({"kind": "cli", "command": "engine " + " ".join(p), "why": "an approve-write command"})
                break
    return hits


# ---- code and config ---------------------------------------------------------------------------
def _scannable(p: Path, fn: str, exts: set[str]) -> bool:
    """A file is scanned when it has a scanned suffix, is an env file in any spelling (`.env`, `.env.production`,
    `prod.env`, `env.local`), or is an extensionless executable entrypoint (`bin/engine`: a shebang line)."""
    low = fn.lower()
    if p.suffix.lower() in exts or low == ".env" or low.startswith(".env.") or low.startswith("env.") or low.endswith(".env"):
        return True
    if p.suffix == "":
        try:
            with open(p, "rb") as f:
                return f.read(2) == b"#!"
        except OSError:
            return True              # unreadable: scan so the read error shows as a hit
    return False


def code_hits(root: Path, rules: dict) -> tuple[list[dict], int, list[str]]:
    pats = [(r["id"], re.compile(r["regex"], re.I), r["why"]) for r in rules["code_patterns"]]
    exts, skip = set(rules["scan_suffixes"]), set(rules["skip_dirs"])
    excluded = set(rules["excluded_paths"])
    hits: list[dict] = []
    scanned = 0
    for sub in rules["scan_roots"]:
        base = root / sub
        if not base.is_dir():
            continue
        for dirpath, dirnames, filenames in os.walk(base):
            dirnames[:] = [d for d in dirnames if d not in skip]
            for fn in filenames:
                p = Path(dirpath) / fn
                rel = p.relative_to(root).as_posix()
                if rel in excluded or not _scannable(p, fn, exts):
                    continue
                try:
                    if p.stat().st_size > rules["max_file_bytes"]:
                        hits.append({"kind": "code", "file": rel, "rule": "size", "why": "file too large to scan"})
                        continue
                    text = p.read_text(encoding="utf-8", errors="replace")
                except OSError as exc:
                    hits.append({"kind": "code", "file": rel, "rule": "read", "why": str(exc)})
                    continue
                scanned += 1
                for n, line in enumerate(text.splitlines(), 1):
                    for pid, rx, why in pats:
                        if rx.search(line):
                            hits.append({"kind": "code", "file": rel, "line": n, "rule": pid, "why": why})
    return hits, scanned, sorted(excluded)


# ---- runner environment ------------------------------------------------------------------------
def runner_env(rules: dict, environ: dict | None = None) -> dict:
    names = rules["publish_credential_env"]
    environ = dict(os.environ if environ is None else environ)
    present = sorted(n for n in names if n in environ)
    fake = {n: "x" for n in names} | {"PATH": "/usr/bin"}
    child, _report = envsafe.clean_env(fake)
    survive = sorted(n for n in names if n in child)
    return {"present_in_environment": present, "survive_clean_env": survive,
            "checked_names": len(names)}


def scan(root: Path | None = None, *, environ: dict | None = None) -> dict:
    root = Path(root) if root else paths.engine_root()
    rules = load_rules()
    tree, errors = cli_tree(root / "03-pipelines")
    ch = cli_hits(tree, rules)
    ph, scanned, excluded = code_hits(root, rules)
    renv = runner_env(rules, environ)
    hits = ch + ph
    renv["ok"] = not renv["survive_clean_env"]
    if not renv["ok"]:
        renv["gap"] = ("envsafe.clean_env lets these names through to child processes: its credential pattern needs "
                       "TOKEN, REFRESH, BEARER and CREDENTIAL (a one-line change in _lib/envsafe.py, owned by P01)")
    renv["parent_note"] = "present_in_environment is information: the parent shell may hold general keys; children get clean_env"
    return {"clean": not hits, "ok": (not hits) and renv["ok"], "complete": not errors, "hits": hits, "cli_commands": len(tree),
            "cli_errors": errors, "files_scanned": scanned, "excluded": excluded, "runner_env": renv,
            "roots": rules["scan_roots"]}
{
  "version": 1,
  "note": "Data for `engine gate scan` (HG1, B1). The engine has no way to publish: no publish scope, no publish call, no post command, no approve-write command. This file is the only place these strings may appear in code or config; it is excluded from the scan, nothing else is.",
  "scan_roots": ["bin", "02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates"],
  "scan_suffixes": [".py", ".sh", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".json", ".toml", ".yaml", ".yml", ".cfg", ".ini", ".env"],
  "skip_dirs": ["__pycache__", "node_modules", ".git", ".venv", "dist", "build"],
  "excluded_paths": ["03-pipelines/gate/forbidden.json"],
  "max_file_bytes": 2000000,
  "cli_forbidden_names": ["post", "publish"],
  "cli_forbidden_pairs": [["approve", "write"]],
  "code_patterns": [
    {"id": "scope.linkedin", "regex": "\\bw_member_social\\b|\\bw_organization_social\\b", "why": "LinkedIn publish scope"},
    {"id": "scope.instagram", "regex": "\\binstagram_content_publish\\b|\\bpages_manage_posts\\b|\\bpublish_actions\\b|\\bpublish_video\\b", "why": "Meta publish scope"},
    {"id": "scope.tiktok", "regex": "\\bvideo\\.publish\\b|\\bvideo\\.upload\\b", "why": "TikTok publish scope"},
    {"id": "scope.x", "regex": "\\btweet\\.write\\b", "why": "X publish scope"},
    {"id": "scope.youtube", "regex": "auth/youtube\\.(upload|force-ssl)\\b|auth/youtube(?![.\\w])", "why": "YouTube write scope"},
    {"id": "call.meta", "regex": "/media_publish\\b", "why": "Instagram publish call"},
    {"id": "call.x", "regex": "api\\.(twitter|x)\\.com/(2|1\\.1)/(tweets|statuses/update)|upload\\.twitter\\.com", "why": "X post call"},
    {"id": "call.youtube", "regex": "googleapis\\.com/upload/youtube", "why": "YouTube upload call"},
    {"id": "call.tiktok", "regex": "open\\.tiktokapis\\.com/v2/post/publish", "why": "TikTok publish call"},
    {"id": "call.linkedin", "regex": "api\\.linkedin\\.com/(v2|rest)/(ugcPosts|posts|assets)", "why": "LinkedIn post call"},
    {"id": "call.smtp", "regex": "\\bsmtplib\\b|\\bsendmail\\b|api\\.sendgrid\\.com|api\\.mailgun\\.net|api\\.resend\\.com|gmail\\.googleapis\\.com/gmail/v1/users/[^\"'\\s]*/messages/send", "why": "mail send call"},
    {"id": "cmd.post", "regex": "\\bengine(\\.py)?\\s+post\\b|add_parser\\(\\s*[\"']post[\"']|add_parser\\(\\s*[\"']publish[\"']", "why": "a post command"},
    {"id": "cmd.approve-write", "regex": "\\bapprove\\s+write\\b|add_parser\\(\\s*[\"']write[\"']", "why": "an approve-write command"}
  ],
  "publish_credential_env": [
    "META_ACCESS_TOKEN", "INSTAGRAM_ACCESS_TOKEN", "FACEBOOK_ACCESS_TOKEN", "FACEBOOK_APP_SECRET", "TIKTOK_ACCESS_TOKEN",
    "TIKTOK_CLIENT_SECRET", "YOUTUBE_API_KEY", "YOUTUBE_REFRESH_TOKEN", "YOUTUBE_CLIENT_SECRET", "LINKEDIN_ACCESS_TOKEN",
    "LINKEDIN_CLIENT_SECRET", "X_API_KEY", "X_API_SECRET", "X_ACCESS_TOKEN", "TWITTER_API_KEY", "TWITTER_BEARER_TOKEN",
    "SMTP_PASSWORD", "SENDGRID_API_KEY", "MAILGUN_API_KEY", "RESEND_API_KEY", "GMAIL_REFRESH_TOKEN", "SHOPIFY_ADMIN_TOKEN"
  ]
}
"""Shared body of `engine handoff` and `engine send` (the thin pipeline folders call it)."""
from __future__ import annotations

import json
from pathlib import Path


def add_args(parser) -> None:
    parser.add_argument("request", help="request JSON (see 03-pipelines/gate/PIPELINE.md)")
    parser.add_argument("--base", help="folder that relative file paths in the request resolve against (default: the request's folder)")
    parser.add_argument("--execute", action="store_true",
                        help="consume the approval and write the outbox item (default: dry run, nothing is consumed)")
    parser.add_argument("--rehearsal", action="store_true", help="use the rehearsal store and sinks")
    parser.add_argument("--json", action="store_true", help="print JSON only")


def _mail_guard():
    """The mail guard (P09, 03-pipelines/email/sendflow.py). The folder is `email`, which would shadow the standard
    library, so it is loaded as the package `zsemail` (the same bootstrap as email/cli.py)."""
    import importlib.machinery
    import importlib.util
    import sys
    if "zsemail" not in sys.modules:
        spec = importlib.machinery.ModuleSpec("zsemail", None, is_package=True)
        spec.submodule_search_locations = [str(Path(__file__).resolve().parents[1] / "email")]
        sys.modules["zsemail"] = importlib.util.module_from_spec(spec)
    from zsemail import sendflow
    return sendflow


def run(args, action: str) -> int:
    from _lib import paths
    from _lib.data import default_store
    from gate import actions, carriers
    store = default_store()
    req = json.loads(Path(args.request).read_text(encoding="utf-8"))
    base = Path(args.base) if args.base else Path(args.request).resolve().parent
    if action == "send":
        # Every `send` is mail, and the approval alone does not make a send safe: suppression, a changed address, the
        # cold blockers, the cold sequence, the sender preflight and the duplicate check run first, under the same lock
        # as the gate. `engine send` and `engine email send` both end here (ZAB-68 P09 review, BLOCK 1).
        res = _mail_guard().run(store, paths.engine_root(), req, base=base, execute=args.execute, rehearsal=args.rehearsal,
                                verifier=carriers.verify_slack_evidence)
        print(json.dumps(res, indent=2, sort_keys=True, default=str))
        return 0 if res.get("allowed") else 1
    res = actions.run(store, req, action=action, base=base, execute=args.execute, rehearsal=args.rehearsal,
                      verifier=carriers.verify_slack_evidence)
    print(json.dumps(res, indent=2, sort_keys=True, default=str))
    d = res["decision"]
    if not d["allowed"]:
        return 1
    return 0

 succeeded in 0ms:
"""The one gate function (SPEC 4.2): `authorize`.

Every action that reaches a real person or a public surface asks `authorize` first, and every refusal is
audited. The function is closed by default: it returns `allowed=True` only when every check below passes
for one approval row, and it consumes that approval in the same writer-lock hold so a second caller loses.

Checks, in order (all reasons are collected so a refusal says everything wrong):
  1. envelope: built from the bytes on disk now, never from a digest a caller supplied
  2. registration: this exact digest was registered, and it is the newest version of its target
  3. window: now is inside the envelope window; the caller's destination equals the envelope destination
  4. approval row: gate, target, destination and digest match; status active; not expired
  5. identity: the approver is still an allowlisted human who may decide this gate (people.json re-read)
  6. provenance: the row traces to an `approval.recorded` audit row and to the review card thread
  7. live carrier: on the live store, consuming always fetches the decision message again from Slack (people.json
     and the verifier are loaded here; a caller cannot inject its own) and requires it to still read
     `approve <digest>` with no later reject or revoke in the thread
  8. integrity: the audit chain verifies and every approvals row cross-checks before anything is authorized
  9. consume: first valid use wins (status active -> consumed, idempotency key consume:<id>); the clock is read
     again right before, so an approval that expired during the live check is refused
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Callable

from _lib.data import Store

from . import carriers, envelope as env_mod
from . import identity, ledger

Verifier = Callable[[dict, dict], "tuple[bool, str]"]


@dataclass
class Decision:
    allowed: bool
    action: str
    reasons: list[str]
    digest: str | None = None
    approval_id: str | None = None
    approver: str | None = None
    envelope: dict | None = None
    changed: list[str] = field(default_factory=list)
    consumed: bool = False
    dry_run: bool = True

    @property
    def short(self) -> str | None:
        return env_mod.short(self.digest) if self.digest else None

    def as_dict(self) -> dict:
        return {"allowed": self.allowed, "action": self.action, "digest": self.digest, "short": self.short,
                "approval_id": self.approval_id, "approver": self.approver, "reasons": self.reasons,
                "changed_fields": self.changed, "consumed": self.consumed, "dry_run": self.dry_run}


def _dt(s: str) -> datetime:
    return env_mod.parse_ts(s)


def _evaluate(store: Store, people: dict, env: dict, d: str, apr: dict, *, now: datetime, destination: str,
              rehearsal: bool) -> list[str]:
    """Problems with one approval row for this envelope (empty list = usable)."""
    why: list[str] = []
    aid = apr["id"]
    st = apr.get("status")
    if st != "active":
        extra = f" at {apr['consumed_at']}" if st == "consumed" and apr.get("consumed_at") else ""
        why.append(f"approval {aid} is {st}{extra}")
        return why
    if apr.get("decision") != "approve":
        why.append(f"approval {aid} records a {apr.get('decision')!r}, not an approve")
    if not apr.get("expires_at"):
        why.append(f"approval {aid} has no expiry: refusing")
    else:
        try:
            if _dt(apr["expires_at"]) <= now:
                why.append(f"approval {aid} expired at {apr['expires_at']}")
            if _dt(apr["expires_at"]) > _dt(env["window"]["not_after"]):
                why.append(f"approval {aid} outlives the envelope window")
        except (ValueError, KeyError):
            why.append(f"approval {aid} has an unreadable expiry")
    if apr["digest"] != d:
        why.append(f"approval {aid} is bound to a different digest")
    if apr["gate"] != env["gate"]:
        why.append(f"approval {aid} is for gate {apr['gate']}, not {env['gate']}")
    if apr.get("target_ref") != env["target_ref"]:
        why.append(f"approval {aid} is for target {apr.get('target_ref')}, not {env['target_ref']}")
    if apr.get("destination") != env["destination"] or apr.get("destination") != destination:
        why.append(f"approval {aid} is for destination {apr.get('destination')!r}, not {destination!r}")
    ok, why_c = identity.carrier_status(people, apr["carrier"])
    if not ok:
        why.append(why_c)
    person = next((p for p in people["people"] if p["id"] == apr["approver"]), None)
    if person is None:
        why.append(f"approver {apr['approver']} is no longer in 05-brand/people.json")
    elif apr["approver"] not in identity.approvers_for(people, env["gate"], env["surface"]):
        why.append(f"approver {apr['approver']} may not decide gate {env['gate']} on surface {env['surface']}")
    by_id = {r["id"]: r for r in ledger.approval_rows(store, rehearsal)}
    root = ledger.root_id(by_id, apr)
    rec = next((r for r in ledger.audit_rows(store, rehearsal, "approval.recorded")
                if r["detail"].get("approval_id") == root), None)
    if rec is None:
        why.append(f"approval {root} has no approval.recorded audit row: it was not written by the gate")
    else:
        if rec["detail"].get("digest") != d or rec["actor"] != apr["approver"]:
            why.append(f"approval {root} differs from its audit row {rec['id']}")
        if rec["detail"].get("verb") != "approve":
            why.append(f"approval {root} was recorded as a {rec['detail'].get('verb')!r} in the audit chain, not an approve")
        if rec["detail"].get("expires_at") != apr.get("expires_at"):
            why.append(f"approval {root}: expires_at differs from its audit row {rec['id']}")
        card = ledger.card_for(store, d, rehearsal)
        ev = rec["detail"].get("evidence") or {}
        if card is None:
            why.append("no review card is recorded for this digest")
        elif ev.get("channel") != card["channel"] or ev.get("thread_ts") != card["ts"]:
            why.append("approval evidence is not from this digest's review card thread")
        elif float(ev.get("ts", 0)) <= float(card["ts"]):
            why.append("approval evidence is not later than the review card")
    return why


def _live_checks(store, people, usable, d, rehearsal, verifier, why) -> None:
    by_id = {r["id"]: r for r in ledger.approval_rows(store, rehearsal)}
    rec = next((r for r in ledger.audit_rows(store, rehearsal, "approval.recorded")
                if r["detail"].get("approval_id") == ledger.root_id(by_id, usable)), None)
    evidence = dict((rec or {}).get("detail", {}).get("evidence", {}))
    evidence["expect"] = {"verb": "approve", "short": env_mod.short(d)}
    try:
        ok, msg = verifier(people, evidence)
    except Exception as exc:        # any failure to look is a refusal
        ok, msg = False, f"live carrier check failed: {exc}"
    if not ok:
        why.append(f"live carrier check: {msg}")


def authorize(store: Store, envelope: dict, *, destination: str, now: datetime | None = None,
              consume: bool = False, rehearsal: bool = False, people: dict | None = None,
              verifier: Verifier | None = None, require_live: bool = False, actor: str = "gate") -> Decision:
    """Decide whether `envelope` may go to `destination` now. Never raises for a refusal.

    Live store (`rehearsal=False`): `people` and `verifier` arguments are ignored. People come from
    `05-brand/people.json` under the store root, the verifier is the Slack re-check, and consuming an approval
    always runs it. Only the rehearsal store accepts injected people or a verifier (tests, offline runs)."""
    clock_live = now is None
    now = now or ledger.now_utc()
    action = envelope.get("action", "?") if isinstance(envelope, dict) else "?"
    if not rehearsal:
        people, verifier = None, carriers.live_verifier
        require_live = require_live or consume
    try:
        d = env_mod.digest(envelope)
    except Exception as exc:                                    # not canonical JSON: refuse, and audit it
        dec = Decision(False, str(action)[:40], [f"envelope cannot be hashed: {str(exc)[:200]}"], dry_run=not consume)
        with store.writer_lock():
            _audit(store, dec, rehearsal, actor, now)
        return dec
    dec = Decision(False, action, [], digest=d, envelope=envelope, dry_run=not consume)
    why = dec.reasons
    try:
        people = people or identity.load(store.root)
    except identity.PeopleError as exc:
        why.append(str(exc))
        with store.writer_lock():
            _audit(store, dec, rehearsal, actor, now)
        return dec
    with store.writer_lock():
        ok_chain, chain_msg = store.verify_audit_chain(rehearsal=rehearsal)
        if not ok_chain:
            why.append(f"audit chain is broken ({chain_msg}): refusing until `engine audit verify` is clean")
        else:
            why.extend(f"inconsistent records: {p}" for p in ledger.cross_check(store, rehearsal))
        reg = ledger.registration_for_digest(store, d, rehearsal)
        latest = ledger.latest_registration(store, envelope.get("target_ref", ""), rehearsal)
        if reg is None:
            if latest is not None:
                dec.changed = env_mod.changed_fields(latest["detail"]["envelope"], envelope)
                why.append(f"request differs from the approved version {latest['detail']['short']} "
                           f"(changed: {', '.join(dec.changed)}); approvals bind to exact bytes, so a new approval is needed")
            else:
                why.append("this request is not registered: run `engine gate register` and get an approval")
        else:
            if env_mod.digest(reg["detail"]["envelope"]) != d:
                why.append("registered envelope does not hash to its digest: registry row was altered")
            if latest is not None and latest["detail"]["digest"] != d:
                dec.changed = env_mod.changed_fields(reg["detail"]["envelope"], latest["detail"]["envelope"])
                why.append(f"{env_mod.short(d)} is an old version: {latest['detail']['short']} replaced it "
                           f"(changed: {', '.join(dec.changed)})")
        win = envelope.get("window") or {}

        def window_problems(at: datetime) -> list[str]:
            try:
                if at < _dt(win["not_before"]):
                    return [f"window opens at {win['not_before']}"]
                if at > _dt(win["not_after"]):
                    return [f"window closed at {win['not_after']}"]
            except (KeyError, ValueError, TypeError):
                return ["envelope has no valid window"]
            return []
        why.extend(window_problems(now))
        if destination != envelope.get("destination"):
            why.append(f"destination {destination!r} is not the approved destination {envelope.get('destination')!r}")
        if envelope.get("gate") != env_mod.ACTION_GATE.get(action):
            why.append(f"action {action!r} does not belong to gate {envelope.get('gate')!r}")

        cands = sorted(ledger.approvals_for_digest(store, d, rehearsal), key=lambda r: r["approved_at"])
        usable: dict | None = None
        cand_why: list[str] = []
        for apr in cands:
            problems = _evaluate(store, people, envelope, d, apr, now=now, destination=destination, rehearsal=rehearsal)
            if not problems and usable is None:
                usable = apr
            elif problems:
                cand_why.extend(problems)
        if not cands:
            cand_why.append(f"no person has approved {env_mod.short(d)}")
        if usable is None:
            why.extend(cand_why)
        if usable is not None and not why:
            if require_live:
                if verifier is None:
                    why.append("live carrier check is required and no verifier is available: refusing (fail closed)")
                else:
                    _live_checks(store, people, usable, d, rehearsal, verifier, why)
                    if clock_live:      # the check may have taken a while: read the clock again before consuming
                        now = ledger.now_utc()
                        why.extend(window_problems(now))
                        if _dt(usable["expires_at"]) <= now:
                            why.append(f"approval {usable['id']} expired at {usable['expires_at']} while it was being checked")
            if not why:
                by_id = {r["id"]: r for r in ledger.approval_rows(store, rehearsal)}
                dec.allowed, dec.approval_id, dec.approver = True, ledger.root_id(by_id, usable), usable["approver"]
                if consume:
                    won, msg = ledger.consume(store, usable, now=now, rehearsal=rehearsal)
                    if won:
                        dec.consumed = True
                    else:
                        dec.allowed, dec.approval_id, dec.approver = False, None, None
                        why.append(msg)
        if dec.allowed is False and not why:
            why.append("refused")
        _audit(store, dec, rehearsal, actor, now)
    return dec


def _audit(store: Store, dec: Decision, rehearsal: bool, actor: str, now: datetime) -> None:
    ledger.audit(store, "gate.decision", actor, dec.short,
                 {"allowed": dec.allowed, "action": dec.action, "digest": dec.digest, "approval_id": dec.approval_id,
                  "approver": dec.approver, "reasons": dec.reasons, "consumed": dec.consumed,
                  "dry_run": dec.dry_run, "at": ledger._ts(now)}, rehearsal=rehearsal)


def build_envelope(request: dict, *, action: str, base: Path | None = None) -> dict:
    return env_mod.build(request, action=action, base=base)
"""`engine handoff` and `engine send`: stage the bytes, ask the gate, write one inert receipt.

Order (all inside one writer-lock hold, so a concurrent caller waits and then finds the approval consumed):
  stage files into a private folder -> build the envelope from the STAGED bytes -> authorize and consume
  -> write the outbox sink (it re-checks the receipt against the ledger and re-hashes the files)
  -> append the receipt audit row (idempotency key receipt:<action>:<approval>).

Dry run is the default: it runs every check, writes no sink and consumes nothing.
"""
from __future__ import annotations

import shutil
import tempfile
from datetime import datetime
from pathlib import Path

from _lib.data import Store

from . import core, envelope as env_mod, identity, ledger, sinks

ACTIONS = {"handoff": "handoff", "send": "send"}


def stage(request: dict, base: Path | None, into: Path) -> tuple[dict, list[tuple[str, Path]]]:
    """Copy each file named in the request to `into`; return (request pointing at the copies, [(role, copy)])."""
    req = dict(request)
    out_files, pairs = [], []
    for i, f in enumerate(request.get("files") or []):
        if not isinstance(f, dict) or not f.get("path") or not f.get("role"):
            raise env_mod.EnvelopeError(f"files[{i}] needs a path and a role")
        src = Path(f["path"])
        if not src.is_absolute() and base is not None:
            src = base / src
        if not src.is_file():
            raise env_mod.EnvelopeError(f"files[{i}] {f['role']}: file not found: {f['path']}")
        dst = into / f"{i:02d}-{src.name}"
        shutil.copyfile(src, dst)
        out_files.append({"path": str(dst), "role": f["role"]})
        pairs.append((f["role"], dst))
    req["files"] = out_files
    return req, pairs


def run(store: Store, request: dict, *, action: str, base: Path | None = None, execute: bool = False,
        rehearsal: bool = False, now: datetime | None = None, people: dict | None = None,
        verifier: core.Verifier | None = None, destination: str | None = None) -> dict:
    """Returns {"decision": {...}, "receipt": {...}|None}. Never raises for a refusal."""
    if action not in ACTIONS:
        raise ValueError(f"unknown action {action!r}")
    people = people or identity.load(store.root)
    with tempfile.TemporaryDirectory(prefix="gate-stage-") as tmp:
        try:
            staged, pairs = stage(request, base, Path(tmp))
            env = env_mod.build(staged, action=action)
        except env_mod.EnvelopeError as exc:
            dec = core.Decision(False, action, [f"request cannot be bound: {exc}"], dry_run=not execute)
            ledger.audit(store, "gate.decision", "gate", None,
                         {"allowed": False, "action": action, "reasons": dec.reasons, "dry_run": not execute},
                         rehearsal=rehearsal)
            return {"decision": dec.as_dict(), "receipt": None}
        dest = destination if destination is not None else env["destination"]
        with store.writer_lock():
            ledger.audit(store, f"{action}.started", "gate", env_mod.short(env_mod.digest(env)),
                         {"execute": execute, "target_ref": env["target_ref"]}, rehearsal=rehearsal)
            dec = core.authorize(store, env, destination=dest, now=now, consume=execute, rehearsal=rehearsal,
                                 people=people, verifier=verifier, require_live=execute and not rehearsal)
            receipt = None
            if dec.allowed and execute:
                entry = sinks.write(store, action, approval_id=dec.approval_id, digest=dec.digest, files=pairs,
                                    envelope=env, rehearsal=rehearsal)
                row = ledger.audit(store, f"{action}.receipt", "gate", dec.short,
                                   {"approval_id": dec.approval_id, "digest": dec.digest, "approver": dec.approver,
                                    "target_ref": env["target_ref"], "destination": env["destination"],
                                    "out": entry["out"], "inert": True},
                                   rehearsal=rehearsal, key=f"receipt:{action}:{dec.approval_id}")
                receipt = {"audit_id": row["id"], "out": entry["out"], "approval_id": dec.approval_id,
                           "digest": dec.digest, "inert": True}
        return {"decision": dec.as_dict(), "receipt": receipt}
"""B4: concurrent handoffs on one approval give at most one receipt."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from gate import ledger, sinks
from gatelib import GateCase

WORKER = Path(__file__).with_name("_worker.py")
CALLERS = 8


class ConcurrentUse(GateCase):
    def race(self, req: dict, action: str, n: int = CALLERS) -> list[dict]:
        rf = self.root / "request.json"
        rf.write_text(json.dumps(req))
        go = self.root / "go"
        procs = [subprocess.Popen([sys.executable, str(WORKER), str(self.root), str(rf), str(go), action],
                                  stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, stdin=subprocess.DEVNULL)
                 for _ in range(n)]
        go.write_text("go")
        out = []
        for p in procs:
            so, se = p.communicate(timeout=120)
            self.assertEqual(p.returncode, 0, se)
            out.append(json.loads(so.strip().splitlines()[-1]))
        return out

    def test_eight_concurrent_handoffs_give_exactly_one_receipt(self):
        self.approved()
        results = self.race(self.request(), "handoff")
        self.assertEqual(sum(r["allowed"] for r in results), 1, results)
        self.assertEqual(sum(r["receipt"] for r in results), 1, results)
        self.assertEqual(self.writes("handoff"), 1)
        self.assertEqual(len(ledger.audit_rows(self.store, True, "handoff.receipt")), 1)
        self.assertEqual(len(ledger.audit_rows(self.store, True, "approval.consumed")), 1)
        losers = [r for r in results if not r["allowed"]]
        self.assertEqual(len(losers), CALLERS - 1)
        for r in losers:
            self.assertIn("consumed", " ".join(r["reasons"]))

    def test_the_audit_chain_and_cross_check_hold_after_the_race(self):
        self.approved()
        self.race(self.request(), "handoff")
        ok, msg = self.store.verify_audit_chain(rehearsal=True)
        self.assertTrue(ok, msg)
        self.assertEqual(ledger.cross_check(self.store, True), [])

    def test_two_approvals_allow_at_most_two_receipts(self):
        env, card, sh = self.approved()
        from datetime import timedelta
        from gatelib import ALEX
        self.decide(card, self.reply(card, f"approve {sh}", user=ALEX, at=self.t0 - timedelta(minutes=3)))
        results = self.race(self.request(), "handoff")
        self.assertEqual(sum(r["receipt"] for r in results), 2, results)
        self.assertEqual(self.writes("handoff"), 2)

    def test_concurrent_sends_give_exactly_one_receipt(self):
        req = self.send_request()
        self.approved(req, "send")
        results = self.race(req, "send")
        self.assertEqual(sum(r["receipt"] for r in results), 1, results)
        self.assertEqual(self.writes("send"), 1)

    def test_a_replayed_receipt_key_does_not_add_a_second_sink_write(self):
        self.approved()
        first = self.run_action(self.request(), execute=True)
        self.assertTrue(first["receipt"])
        replay = self.race(self.request(), "handoff", n=3)
        self.assertEqual(sum(r["receipt"] for r in replay), 0)
        self.assertEqual(sinks.count(self.store, "handoff", rehearsal=True), 1)

 succeeded in 0ms:
"""B2: an approval is bound to bytes. Any change to media, caption, crop, account, label, URL, recipient or window
voids it, and a v1 approval fails on v2."""
from __future__ import annotations

from datetime import timedelta

from gate import envelope as E, ledger, sinks
from gatelib import GateCase, iso


class DigestShape(GateCase):
    def test_digest_is_64_hex_stored_and_12_shown(self):
        env = self.env()
        d = E.digest(env)
        self.assertRegex(d, r"^[0-9a-f]{64}$")
        self.assertEqual(E.short(d), d[:12])
        self.register(env)
        reg = ledger.latest_registration(self.store, env["target_ref"], True)
        self.assertEqual(reg["detail"]["digest"], d)
        self.assertEqual(reg["detail"]["short"], d[:12])

    def test_digest_ignores_key_order_and_file_order(self):
        a = self.request()
        b = self.request()
        b["payload"] = dict(reversed(list(b["payload"].items())))
        b["files"] = list(reversed(b["files"]))
        b = dict(reversed(list(b.items())))
        self.assertEqual(E.digest(self.env(a)), E.digest(self.env(b)))

    def test_digest_is_computed_from_file_bytes_not_names(self):
        a = E.digest(self.env())
        copy = self.media / "renamed.mp4"
        copy.write_bytes((self.media / "video.mp4").read_bytes())
        req = self.request(files=[{"role": "video", "path": str(copy)},
                                  {"role": "cover", "path": str(self.media / "cover.png")}])
        self.assertEqual(a, E.digest(self.env(req)))

    def test_a_typed_digest_is_never_trusted(self):
        env = self.env()
        card = self.register(env)
        r = self.decide(card, self.reply(card, "approve " + "0" * 12))
        self.assertEqual(r["status"], "refused")
        self.assertIn("no registered request", r["reason"])
        self.assertFalse(self.authorize(env).allowed)


class ChangedInputVoidsApproval(GateCase):
    """Each mutation below changes one bound value. The original approval must not carry over."""

    def mutations(self) -> dict[str, dict]:
        return {
            "caption": dict(payload={"caption": "Day 1: what we built today!"}),
            "crop": dict(payload={"crop": "1:1"}),
            "ai_label": dict(payload={"ai_label": "none"}),
            "music_label": dict(payload={"music_label": "licensed track"}),
            "url": dict(payload={"url": "https://example.test/day1?x=1"}),
            "account": dict(account="@someone_else"),
            "destination": dict(destination="instagram:@someone_else"),
            "audience": dict(audience="warm list"),
            "window": dict(window={"not_before": iso(self.t0 - timedelta(hours=1)),
                                   "not_after": iso(self.t0 + timedelta(hours=49))}),
        }

    def test_each_changed_value_is_refused_and_writes_nothing(self):
        for name, mut in self.mutations().items():
            with self.subTest(changed=name):
                env, _card, _sh = self.approved()
                self.assertTrue(self.authorize(env).allowed)
                new = self.request(**mut)
                env2 = self.env(new)
                self.assertNotEqual(E.digest(env), E.digest(env2))
                d = self.authorize(env2)
                self.assertFalse(d.allowed, name)
                self.assertTrue(d.changed, d.reasons)
                self.assertIn("approvals bind to exact bytes", " ".join(d.reasons))
                res = self.run_action(new, execute=True)
                self.assertFalse(res["decision"]["allowed"], name)
                self.assertIsNone(res["receipt"])
                self.assertEqual(self.writes("handoff"), 0)
                self.setUp()                          # fresh root for the next mutation

    def test_changed_media_byte_is_refused(self):
        env, _card, _sh = self.approved()
        video = self.media / "video.mp4"
        raw = bytearray(video.read_bytes())
        raw[20] ^= 0x01                                 # one bit
        video.write_bytes(bytes(raw))
        res = self.run_action(self.request(), execute=True)
        self.assertFalse(res["decision"]["allowed"])
        self.assertTrue(any("files[0].sha256" in r or "files" in r for r in res["decision"]["reasons"]),
                        res["decision"]["reasons"])
        self.assertEqual(self.writes("handoff"), 0)

    def test_swapped_cover_is_refused(self):
        self.approved()
        (self.media / "cover.png").write_bytes(b"A DIFFERENT COVER")
        res = self.run_action(self.request(), execute=True)
        self.assertFalse(res["decision"]["allowed"])
        self.assertEqual(self.writes("handoff"), 0)

    def test_extra_file_is_refused(self):
        self.approved()
        extra = self.media / "extra.png"
        extra.write_bytes(b"x")
        req = self.request()
        req["files"].append({"role": "overlay", "path": str(extra)})
        res = self.run_action(req, execute=True)
        self.assertFalse(res["decision"]["allowed"])

    def test_changed_recipient_voids_a_send_approval(self):
        req = self.send_request()
        env, _c, _s = self.approved(req, "send")
        self.assertTrue(self.authorize(env).allowed)
        new = self.send_request(recipients=["ref:warm-1", "ref:warm-2", "ref:warm-3"])
        res = self.run_action(new, "send", execute=True)
        self.assertFalse(res["decision"]["allowed"])
        self.assertIn("recipients[2]", " ".join(res["decision"]["reasons"]))
        self.assertEqual(self.writes("send"), 0)

    def test_fewer_recipients_also_voids(self):
        req = self.send_request()
        self.approved(req, "send")
        res = self.run_action(self.send_request(recipients=["ref:warm-1"]), "send", execute=True)
        self.assertFalse(res["decision"]["allowed"])
        self.assertEqual(self.writes("send"), 0)

    def test_commitment_change_voids_a_send_approval(self):
        req = self.send_request()
        self.approved(req, "send")
        res = self.run_action(self.send_request(payload={"commitment": "Reply to get a free audit"}), "send", execute=True)
        self.assertFalse(res["decision"]["allowed"])


class VersionTwo(GateCase):
    def test_registering_v2_voids_the_v1_approval(self):
        env1, _c1, _s1 = self.approved()
        self.assertTrue(self.authorize(env1).allowed)
        req2 = self.request(payload={"caption": "Day 1: v2 caption"})
        env2 = self.env(req2)
        self.register(env2)
        d = self.authorize(env1)
        self.assertFalse(d.allowed)
        text = " ".join(d.reasons)
        self.assertIn("old version", text)
        self.assertIn("payload.caption", text)
        statuses = {r["status"] for r in ledger.approvals_for_digest(self.store, E.digest(env1), True)}
        self.assertEqual(statuses, {"void"})

    def test_v1_approval_does_not_authorize_v2(self):
        env1, _c1, _s1 = self.approved()
        env2 = self.env(self.request(payload={"caption": "v2"}))
        self.register(env2)
        d = self.authorize(env2)
        self.assertFalse(d.allowed)
        self.assertIn("no person has approved", " ".join(d.reasons))
        res = self.run_action(self.request(payload={"caption": "v2"}), execute=True)
        self.assertFalse(res["decision"]["allowed"])
        self.assertEqual(self.writes("handoff"), 0)

    def test_v1_short_in_the_v2_thread_is_refused(self):
        env1, card1, sh1 = self.approved()
        env2 = self.env(self.request(payload={"caption": "v2"}))
        card2 = self.register(env2)
        r = self.decide(card2, self.reply(card2, f"approve {sh1}"))
        self.assertEqual(r["status"], "refused")
        self.assertIn("old version", r["reason"])

    def test_v1_short_in_its_own_thread_after_v2_is_refused(self):
        env1 = self.env()
        card1 = self.register(env1)
        env2 = self.env(self.request(payload={"caption": "v2"}))
        self.register(env2)
        r = self.decide(card1, self.reply(card1, f"approve {E.short(E.digest(env1))}"))
        self.assertEqual(r["status"], "refused")
        self.assertIn("old version", r["reason"])

    def test_v2_short_in_the_v1_thread_is_refused(self):
        env1 = self.env()
        card1 = self.register(env1)
        env2 = self.env(self.request(payload={"caption": "v2"}))
        self.register(env2)
        r = self.decide(card1, self.reply(card1, f"approve {E.short(E.digest(env2))}"))
        self.assertEqual(r["status"], "refused")

    def test_going_back_to_v1_bytes_needs_a_fresh_approval(self):
        env1, _c, _s = self.approved()
        env2 = self.env(self.request(payload={"caption": "v2"}))
        self.register(env2)
        env1b = self.env()                     # same bytes as v1 again
        self.register(env1b)
        d = self.authorize(env1b)
        self.assertFalse(d.allowed)            # the v1 approval was voided when v2 arrived

    def test_reject_voids_every_approval_of_that_digest(self):
        env, card, sh = self.approved()
        r = self.decide(card, self.reply(card, f"reject {sh}", at=self.t0 - timedelta(minutes=5)))
        self.assertEqual(r["status"], "recorded")
        self.assertFalse(self.authorize(env).allowed)
"""The approval envelope and its digest (SPEC 4.2 rule 3).

An approval binds to the SHA-256 of the canonical UTF-8 JSON of one envelope:

    schema, action, gate, target_ref, surface, account, audience, destination,
    payload (caption, crop, AI label, music label, URL ... whatever the action carries),
    files (role, sha256, bytes; sorted by sha256), recipients (sorted), window

Files are re-hashed from disk every time an envelope is built, so a changed media byte gives a new
digest. The full 64-hex digest is stored; people see the first 12 characters. Nothing here trusts a
hash a caller supplies.
"""
from __future__ import annotations

import math
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from _lib.hashing import canonical_json, sha256_bytes, sha256_file

SCHEMA = "zs-gate-envelope/1"
SHORT_LEN = 12
HEX64 = re.compile(r"^[0-9a-f]{64}$")
ACTION_GATE = {"handoff": "post", "send": "send", "spend": "spend"}
REQUIRED = ("gate", "target_ref", "surface", "account", "audience", "destination", "payload", "window")


class EnvelopeError(ValueError):
    """The request cannot be turned into a bindable envelope. The gate refuses it."""


def utc(value: Any, name: str) -> str:
    """Normalise an ISO 8601 timestamp that carries a zone to UTC with a Z suffix."""
    if not isinstance(value, str):
        raise EnvelopeError(f"{name} must be an ISO 8601 string")
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise EnvelopeError(f"{name} is not an ISO 8601 timestamp: {value!r}") from exc
    if dt.tzinfo is None:
        raise EnvelopeError(f"{name} needs a time zone (end it with Z or +hh:mm): {value!r}")
    dt = dt.astimezone(timezone.utc)
    # Keep sub-second precision: two windows that differ only in the fraction are different bytes.
    spec = "microseconds" if dt.microsecond else "seconds"
    return dt.isoformat(timespec=spec).replace("+00:00", "Z")


def parse_ts(value: str) -> datetime:
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def _check_json(obj: Any, where: str) -> None:
    """Only plain JSON values: no NaN, no non-string keys, nothing that canonicalises ambiguously."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            if not isinstance(k, str):
                raise EnvelopeError(f"{where}: object keys must be strings")
            _check_json(v, f"{where}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            _check_json(v, f"{where}[{i}]")
    elif isinstance(obj, float):
        if not math.isfinite(obj):
            raise EnvelopeError(f"{where}: number is not finite")
    elif obj is None or isinstance(obj, (str, int, bool)):
        return
    else:
        raise EnvelopeError(f"{where}: {type(obj).__name__} is not a JSON value")


def hash_files(files: list[dict], base: Path | None) -> list[dict]:
    out: list[dict] = []
    for i, f in enumerate(files or []):
        if not isinstance(f, dict) or not isinstance(f.get("path"), str) or not f["path"]:
            raise EnvelopeError(f"files[{i}] needs a path")
        role = f.get("role")
        if not isinstance(role, str) or not role:
            raise EnvelopeError(f"files[{i}] needs a role (video, cover, caption, eml ...)")
        p = Path(f["path"])
        if not p.is_absolute() and base is not None:
            p = base / p
        if not p.is_file():
            raise EnvelopeError(f"files[{i}] {role}: file not found: {f['path']}")
        out.append({"role": role, "sha256": sha256_file(p), "bytes": p.stat().st_size})
    return sorted(out, key=lambda x: (x["sha256"], x["role"]))


def build(request: dict, *, action: str, base: Path | None = None) -> dict:
    """The envelope for a request. Raises EnvelopeError when anything needed is missing or malformed."""
    if action not in ACTION_GATE:
        raise EnvelopeError(f"unknown action {action!r}")
    if not isinstance(request, dict):
        raise EnvelopeError("request must be a JSON object")
    for k in REQUIRED:
        if request.get(k) in (None, ""):
            raise EnvelopeError(f"request is missing {k!r}")
    if request["gate"] != ACTION_GATE[action]:
        raise EnvelopeError(f"action {action!r} belongs to gate {ACTION_GATE[action]!r}, not {request['gate']!r}")
    for k in ("target_ref", "surface", "account", "audience", "destination"):
        if not isinstance(request[k], str) or not request[k].strip():
            raise EnvelopeError(f"{k} must be a non-empty string")
    if not isinstance(request["payload"], dict):
        raise EnvelopeError("payload must be an object")
    _check_json(request["payload"], "payload")
    win = request["window"]
    if not isinstance(win, dict):
        raise EnvelopeError("window must be {not_before, not_after}")
    nb, na = utc(win.get("not_before"), "window.not_before"), utc(win.get("not_after"), "window.not_after")
    if parse_ts(na) <= parse_ts(nb):
        raise EnvelopeError("window.not_after must be after window.not_before")
    recipients = request.get("recipients") or []
    if not isinstance(recipients, list) or not all(isinstance(r, str) and r for r in recipients):
        raise EnvelopeError("recipients must be a list of reference strings")
    if action == "send" and not recipients:
        raise EnvelopeError("a send names its recipients (references, never addresses)")
    files = hash_files(request.get("files") or [], base)
    if action in ("handoff", "send") and not files:
        raise EnvelopeError(f"a {action} carries at least one file (the exact bytes people approve)")
    return {
        "schema": SCHEMA, "action": action, "gate": request["gate"], "target_ref": request["target_ref"],
        "surface": request["surface"], "account": request["account"], "audience": request["audience"],
        "destination": request["destination"], "payload": request["payload"], "files": files,
        "recipients": sorted(set(recipients)), "window": {"not_before": nb, "not_after": na},
    }


def digest(envelope: dict) -> str:
    """Full SHA-256 over the canonical UTF-8 JSON of the envelope (64 lower-case hex)."""
    return sha256_bytes(canonical_json(envelope))


def short(d: str) -> str:
    return d[:SHORT_LEN]


def _flatten(obj: Any, prefix: str = "") -> dict[str, Any]:
    if isinstance(obj, dict):
        out: dict[str, Any] = {}
        for k, v in obj.items():
            out.update(_flatten(v, f"{prefix}.{k}" if prefix else k))
        return out or {prefix: {}}
    if isinstance(obj, list):
        out = {}
        for i, v in enumerate(obj):
            out.update(_flatten(v, f"{prefix}[{i}]"))
        return out or {prefix: []}
    return {prefix: obj}


def changed_fields(old: dict, new: dict) -> list[str]:
    """Dotted paths that differ between two envelopes (for a refusal message; never a hash)."""
    a, b = _flatten(old), _flatten(new)
    return sorted(k for k in set(a) | set(b) if a.get(k, "<absent>") != b.get(k, "<absent>"))


def card_text(env: dict, full_digest: str) -> str:
    """What a person reads before replying `approve <12 hex>`. Every bound value that matters is shown."""
    p = env["payload"]
    lines = [
        f"APPROVAL NEEDED  gate={env['gate']}  digest={short(full_digest)}",
        f"target: {env['target_ref']}",
        f"surface: {env['surface']}   account: {env['account']}   audience: {env['audience']}",
        f"destination: {env['destination']}",
        f"window: {env['window']['not_before']} to {env['window']['not_after']}",
    ]
    # Every payload key is shown (the approval binds the whole payload); the usual ones come first.
    first = [k for k in ("caption", "ai_label", "music_label", "crop", "url", "commitment") if k in p]
    for key in first + sorted(k for k in p if k not in first):
        val = p[key] if isinstance(p[key], str) else canonical_json(p[key]).decode()
        lines.append(f"{key}: {val}")
    if env["recipients"]:
        lines.append(f"recipients ({len(env['recipients'])}): " + ", ".join(env["recipients"]))
    for f in env["files"]:
        lines.append(f"file {f['role']}: sha256 {f['sha256'][:12]}  {f['bytes']} bytes")
    lines.append(f"Reply in this thread with exactly:  approve {short(full_digest)}   (or reject / revoke)")
    lines.append("Any change to the files, caption, crop, account, labels, URL, recipients or window needs a new approval.")
    return "\n".join(lines)

exec
/bin/zsh -lc 'cat 03-pipelines/gate/ledger.py 03-pipelines/gate/spend.py 02-stack/budget.json
wc -l data/{approvals,audit,spend,runs}.jsonl data/_rehearsal/{spend,runs}.jsonl' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
"""Requests, decisions and the audit chain (SPEC 4.2 rules 3, 5, 6).

Storage is the engine's own JSONL tables: `approvals` for decisions and `audit` (the hash chain) for
everything else. A request is registered as an `audit` row (`request.registered`) that holds the full
envelope, so the audit chain is also the registry of what people were asked to approve.

Approval rows are append-only. A change of state (consumed, revoked, void) appends a superseding row, so
the first valid use wins: `consume` runs under the store's one writer lock and writes with an idempotency
key, so two processes cannot both consume one approval.

Audit action names written here
  request.registered, request.superseded, card.posted,
  approval.recorded, approval.refused, approval.revoked, approval.voided, approval.consumed,
  gate.decision, handoff.started, handoff.receipt, send.started, send.receipt,
  spend.started, spend.receipt
"""
from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import Any

from _lib.data import Store, utc_now
from _lib.hashing import sha256_bytes

from . import envelope as env_mod
from . import identity

RIGHTS_NOTE = "gate record; no third-party material"
INTERNAL = "internal:gate"


def _ts(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def now_utc() -> datetime:
    return datetime.now(timezone.utc)


# ---- audit -------------------------------------------------------------------------------------
def audit(store: Store, action: str, actor: str, subject: str | None, detail: dict | None = None, *,
          rehearsal: bool = False, key: str | None = None) -> dict:
    row = {"action": action, "actor": actor, "subject": subject, "detail": detail or {}}
    return store.append("audit", row, rehearsal=rehearsal, idempotency_key=key).row


def audit_rows(store: Store, rehearsal: bool, action: str | None = None) -> list[dict]:
    rows = store.read("audit", rehearsal=rehearsal)
    return [r for r in rows if action is None or r["action"] == action]


# ---- registry ----------------------------------------------------------------------------------
def latest_registration(store: Store, target_ref: str, rehearsal: bool) -> dict | None:
    last = None
    for r in audit_rows(store, rehearsal, "request.registered"):
        if r["detail"].get("target_ref") == target_ref:
            last = r
    return last


def registration_for_digest(store: Store, digest: str, rehearsal: bool) -> dict | None:
    hit = None
    for r in audit_rows(store, rehearsal, "request.registered"):
        if r["detail"].get("digest") == digest:
            hit = r
    return hit


def open_requests_by_prefix(store: Store, prefix: str, rehearsal: bool) -> list[dict]:
    """Registrations whose digest starts with the prefix, one per digest."""
    seen: dict[str, dict] = {}
    for r in audit_rows(store, rehearsal, "request.registered"):
        d = r["detail"]["digest"]
        if d.startswith(prefix):
            seen[d] = r
    return list(seen.values())


def card_for(store: Store, digest: str, rehearsal: bool) -> dict | None:
    card = None
    for r in audit_rows(store, rehearsal, "card.posted"):
        if r["detail"].get("digest") == digest:
            card = r["detail"]
    return card


def register(store: Store, envelope: dict, *, actor: str = "gate", rehearsal: bool = False) -> tuple[dict, bool]:
    """Record that people are asked to approve this envelope. Returns (registration row, newly written).

    A different digest for the same target supersedes the old one: outstanding approvals of the old
    digest are voided in the same step (SPEC 4.2: a changed byte expires outstanding decisions)."""
    d = env_mod.digest(envelope)
    with store.writer_lock():
        prev = latest_registration(store, envelope["target_ref"], rehearsal)
        if prev is not None and prev["detail"]["digest"] == d:
            return prev, False
        superseded = None
        if prev is not None:
            superseded = prev["detail"]["digest"]
            voided = void_approvals(store, superseded, reason=f"target {envelope['target_ref']} re-registered as {env_mod.short(d)}",
                                    rehearsal=rehearsal)
            audit(store, "request.superseded", actor, env_mod.short(superseded),
                  {"old_digest": superseded, "new_digest": d, "target_ref": envelope["target_ref"],
                   "changed": env_mod.changed_fields(prev["detail"]["envelope"], envelope), "voided": voided},
                  rehearsal=rehearsal)
        row = audit(store, "request.registered", actor, env_mod.short(d),
                    {"digest": d, "short": env_mod.short(d), "target_ref": envelope["target_ref"],
                     "gate": envelope["gate"], "action": envelope["action"], "envelope": envelope,
                     "supersedes_digest": superseded}, rehearsal=rehearsal)
        return row, True


def record_card(store: Store, digest: str, *, carrier: str, channel: str, ts: str, rehearsal: bool = False) -> dict:
    """The review card that humans reply to. One card per digest; a second card for another digest on the same
    thread is refused."""
    with store.writer_lock():
        for r in audit_rows(store, rehearsal, "card.posted"):
            c = r["detail"]
            if c["carrier"] == carrier and c["channel"] == channel and c["ts"] == ts and c["digest"] != digest:
                raise ValueError("this card thread already belongs to another digest")
        return audit(store, "card.posted", "gate", env_mod.short(digest),
                     {"digest": digest, "carrier": carrier, "channel": channel, "ts": ts}, rehearsal=rehearsal)


# ---- approvals ---------------------------------------------------------------------------------
def approval_rows(store: Store, rehearsal: bool) -> list[dict]:
    return store.read("approvals", rehearsal=rehearsal)


def current_approvals(store: Store, rehearsal: bool) -> list[dict]:
    return store.current("approvals", rehearsal=rehearsal)


def root_id(rows_by_id: dict[str, dict], row: dict) -> str:
    seen = set()
    while row.get("supersedes") and row["supersedes"] in rows_by_id and row["id"] not in seen:
        seen.add(row["id"])
        row = rows_by_id[row["supersedes"]]
    return row["id"]


def approvals_for_digest(store: Store, digest: str, rehearsal: bool) -> list[dict]:
    return [r for r in current_approvals(store, rehearsal) if r["digest"] == digest and r["decision"] == "approve"]


def has_audit_record(store: Store, apr_root: str, rehearsal: bool) -> bool:
    return any(r["detail"].get("approval_id") == apr_root for r in audit_rows(store, rehearsal, "approval.recorded"))


def _set_status(store: Store, row: dict, status: str, audit_action: str, why: str, *, rehearsal: bool,
                extra: dict | None = None) -> dict:
    changes = {"status": status}
    if extra:
        changes.update(extra)
    res = store.correct("approvals", row["id"], changes, rehearsal=rehearsal,
                        idempotency_key=f"{status}:{row['id']}")
    audit(store, audit_action, "gate", env_mod.short(row["digest"]),
          {"approval_id": row["id"], "new_row": res.row["id"], "reason": why}, rehearsal=rehearsal,
          key=f"aud:{status}:{row['id']}")
    return res.row


def void_approvals(store: Store, digest: str, *, reason: str, rehearsal: bool) -> list[str]:
    out = []
    with store.writer_lock():
        for r in approvals_for_digest(store, digest, rehearsal):
            if r.get("status") == "active":
                _set_status(store, r, "void", "approval.voided", reason, rehearsal=rehearsal)
                out.append(r["id"])
    return out


def _slack_dt(ts: str) -> datetime:
    return datetime.fromtimestamp(float(ts), tz=timezone.utc)


def record_decision(store: Store, people: dict, *, carrier: str, message: dict, channel: str | None = None,
                    thread_ts: str | None = None, now: datetime | None = None, rehearsal: bool = False) -> dict:
    """Turn one carrier message into an approvals row, or refuse it with a reason (and audit either way).

    Returns {"status": "recorded"|"refused"|"ignored", "reason": str, "approval_id"?: str, "verb"?: str}.
    A message that is not shaped like `approve|reject|revoke <12 hex>` is ignored without an audit row,
    unless it came from a bot or app (that is audited as a refusal: someone tried)."""
    now = now or now_utc()
    parsed = identity.parse_decision(message.get("text") if isinstance(message, dict) else None)
    msg_ts = str(message.get("ts", "")) if isinstance(message, dict) else ""
    ev_key = f"{carrier}:{channel}:{msg_ts}"

    def refuse(reason: str, **detail: Any) -> dict:
        audit(store, "approval.refused", "gate", parsed[1] if parsed else None,
              {"carrier": carrier, "channel": channel, "ts": msg_ts, "reason": reason,
               "verb": parsed[0] if parsed else None, **detail}, rehearsal=rehearsal, key=f"aud:ref:{ev_key}")
        return {"status": "refused", "reason": reason}

    if parsed is None:
        author = identity.classify(people, carrier, message)
        if not author.ok and isinstance(message, dict) and (message.get("bot_id") or message.get("app_id")) \
                and "approve" in str(message.get("text", "")).lower():
            return refuse(author.reason, note="bot message that mentions approve")
        return {"status": "ignored", "reason": "not a decision reply"}
    verb, short = parsed
    author = identity.classify(people, carrier, message)
    if not author.ok:
        return refuse(author.reason)
    person = author.person
    cands = open_requests_by_prefix(store, short, rehearsal)
    if not cands:
        return refuse(f"no registered request starts with {short}")
    if len(cands) > 1:
        return refuse(f"{short} matches {len(cands)} requests; refusing an ambiguous prefix")
    reg = cands[0]
    d = reg["detail"]["digest"]
    env = reg["detail"]["envelope"]
    latest = latest_registration(store, env["target_ref"], rehearsal)
    if latest is None or latest["detail"]["digest"] != d:
        return refuse(f"{short} is an old version of {env['target_ref']}: a newer one is registered and needs its own decision")
    card = card_for(store, d, rehearsal)
    if carrier == "slack_thread":
        if card is None or card["carrier"] != "slack_thread":
            return refuse("no review card is bound to this request on Slack")
        if channel != card["channel"] or (thread_ts or message.get("thread_ts")) != card["ts"]:
            return refuse("reply is not in the thread of this request's review card")
        if float(msg_ts or 0) <= float(card["ts"]):
            return refuse("reply is not later than the review card")
        chans = people["carriers"]["slack_thread"].get("channel_ids", [])
        if chans and channel not in chans:
            return refuse(f"channel {channel} is not an approval channel in people.json")
        decided_at = _slack_dt(msg_ts)
    else:
        return refuse("plane_comment decisions need a bound issue and are not open")
    if decided_at > now + timedelta(minutes=5):
        return refuse("reply is dated in the future")
    allowed = identity.approvers_for(people, env["gate"], env["surface"])
    if person not in allowed:
        return refuse(f"{person} may not decide gate {env['gate']} on surface {env['surface']} (allowed: {allowed})")

    evidence = {"carrier": carrier, "channel": channel, "ts": msg_ts, "thread_ts": card["ts"], "user": message.get("user"),
                "text_sha256": sha256_bytes(str(message.get("text", "")).encode("utf-8"))}
    base = {"gate": env["gate"], "digest": d, "approver": person, "carrier": carrier,
            "approved_at": _ts(decided_at), "destination": env["destination"], "target_ref": env["target_ref"],
            "source_url": f"slack://{channel}/{msg_ts}", "rights_note": RIGHTS_NOTE,
            "data": {"short": short, "evidence": evidence, "verb": verb}}
    with store.writer_lock():
        if verb == "approve":
            later = [r for r in approval_rows(store, rehearsal)
                     if r["digest"] == d and r.get("decision") in ("reject", "revoke") and r["approved_at"] > _ts(decided_at)]
            if later:
                return refuse(f"a later {later[0]['decision']} by {later[0]['approver']} is already recorded for {short}: "
                              "this approve is out of date", digest=d)
            expires = min(decided_at + timedelta(hours=identity.ttl_hours(people)), env_mod.parse_ts(env["window"]["not_after"]))
            row = {**base, "decision": "approve", "status": "active", "expires_at": _ts(expires)}
            res = store.append("approvals", row, rehearsal=rehearsal, idempotency_key=f"dec:{ev_key}")
            if res.written:
                audit(store, "approval.recorded", person, short,
                      {"approval_id": res.row["id"], "digest": d, "verb": verb, "evidence": evidence,
                       "expires_at": row["expires_at"]},
                      rehearsal=rehearsal, key=f"aud:rec:{ev_key}")
            return {"status": "recorded", "verb": verb, "approval_id": res.row["id"], "digest": d}
        if verb == "reject":
            row = {**base, "decision": "reject", "status": "void"}
            res = store.append("approvals", row, rehearsal=rehearsal, idempotency_key=f"dec:{ev_key}")
            if not res.written:                  # replay of a decision already applied: no side effects
                return {"status": "recorded", "verb": verb, "approval_id": res.row["id"], "digest": d, "replayed": True}
            voided = void_approvals(store, d, reason=f"rejected by {person}", rehearsal=rehearsal)
            if res.written:
                audit(store, "approval.recorded", person, short,
                      {"approval_id": res.row["id"], "digest": d, "verb": verb, "evidence": evidence, "voided": voided},
                      rehearsal=rehearsal, key=f"aud:rec:{ev_key}")
            return {"status": "recorded", "verb": verb, "approval_id": res.row["id"], "digest": d}
        # revoke: only while an approval is still unused. A replay of a revoke already applied does nothing,
        # so an old revoke can never hit an approval that came after it.
        prior = store.find_idem("approvals", f"dec:{ev_key}", rehearsal=rehearsal)
        if prior is not None:
            return {"status": "recorded", "verb": verb, "approval_id": prior["id"], "digest": d, "replayed": True}
        live = [r for r in approvals_for_digest(store, d, rehearsal) if r.get("status") == "active"]
        used = [r for r in approvals_for_digest(store, d, rehearsal) if r.get("status") == "consumed"]
        if not live:
            return refuse("nothing to revoke: no active approval" + (" (already used)" if used else ""), digest=d)
        row = {**base, "decision": "revoke", "status": "revoked"}
        res = store.append("approvals", row, rehearsal=rehearsal, idempotency_key=f"dec:{ev_key}")
        revoked = []
        for r in live:
            _set_status(store, r, "revoked", "approval.revoked", f"revoked by {person}", rehearsal=rehearsal)
            revoked.append(r["id"])
        if res.written:
            audit(store, "approval.recorded", person, short,
                  {"approval_id": res.row["id"], "digest": d, "verb": verb, "evidence": evidence, "revoked": revoked},
                  rehearsal=rehearsal, key=f"aud:rec:{ev_key}")
        return {"status": "recorded", "verb": verb, "approval_id": res.row["id"], "digest": d, "revoked": revoked}


def consume(store: Store, approval: dict, *, now: datetime, rehearsal: bool) -> tuple[bool, str]:
    """First valid use wins. Must run inside `store.writer_lock()`. Returns (won, reason)."""
    rows = {r["id"]: r for r in approval_rows(store, rehearsal)}
    root = root_id(rows, approval)
    from _lib.data import StaleCorrection
    cur = approval
    nxt = [r for r in rows.values() if r.get("supersedes") == cur["id"]]
    while nxt:
        cur = nxt[0]
        nxt = [r for r in rows.values() if r.get("supersedes") == cur["id"]]
    if cur.get("status") != "active":
        return False, f"approval {root} is already {cur.get('status')}"
    try:
        res = store.correct("approvals", cur["id"], {"status": "consumed", "consumed_at": _ts(now)},
                            rehearsal=rehearsal, idempotency_key=f"consume:{root}")
    except StaleCorrection:
        return False, f"approval {root} was consumed by another caller"
    if not res.written:
        return False, f"approval {root} was consumed by another caller"
    audit(store, "approval.consumed", "gate", env_mod.short(approval["digest"]),
          {"approval_id": root, "new_row": res.row["id"]}, rehearsal=rehearsal, key=f"aud:consume:{root}")
    return True, "consumed"


# ---- cross-checks (forged-row defence) ---------------------------------------------------------
def cross_check(store: Store, rehearsal: bool = False) -> list[str]:
    """Problems that a file edit cannot hide. Every approvals row must trace to an audit row the chain
    covers; every receipt must trace to a consumed approval. Returns a list of strings that name the row."""
    problems: list[str] = []
    arows = approval_rows(store, rehearsal)
    by_id = {r["id"]: r for r in arows}
    rec = {r["detail"].get("approval_id"): r for r in audit_rows(store, rehearsal, "approval.recorded")}
    changed = {}
    for act in ("approval.consumed", "approval.revoked", "approval.voided"):
        for r in audit_rows(store, rehearsal, act):
            changed[r["detail"].get("new_row")] = (act, r)
    for r in arows:
        if not r.get("supersedes"):
            a = rec.get(r["id"])
            if a is None:
                problems.append(f"approvals row {r['id']}: no approval.recorded audit row (written outside the gate)")
                continue
            if a["detail"].get("digest") != r["digest"] or a["actor"] != r["approver"]:
                problems.append(f"approvals row {r['id']}: digest or approver differs from its audit row {a['id']}")
            if r.get("decision") == "approve" and not registration_for_digest(store, r["digest"], rehearsal):
                problems.append(f"approvals row {r['id']}: digest was never registered")
            if a["detail"].get("verb") != r.get("decision"):
                problems.append(f"approvals row {r['id']}: decision {r.get('decision')!r} differs from the recorded "
                                f"verb {a['detail'].get('verb')!r} in its audit row {a['id']}")
            if r.get("decision") == "approve" and a["detail"].get("expires_at") != r.get("expires_at"):
                problems.append(f"approvals row {r['id']}: expires_at differs from its audit row {a['id']}")
            if r.get("decision") == "approve" and not r.get("expires_at"):
                problems.append(f"approvals row {r['id']}: an approval has no expiry")
            want_root = {"approve": "active", "reject": "void", "revoke": "revoked"}.get(a["detail"].get("verb"))
            if want_root and r.get("status") != want_root:
                problems.append(f"approvals row {r['id']}: status {r.get('status')!r} is not what a {a['detail'].get('verb')} "
                                f"is recorded with ({want_root!r}); a state change needs its own superseding row and audit row")
        else:
            if r["supersedes"] not in by_id:
                problems.append(f"approvals row {r['id']}: supersedes unknown row {r['supersedes']}")
            if r["id"] not in changed:
                problems.append(f"approvals row {r['id']}: status change with no audit row (written outside the gate)")
            else:
                want = {"approval.consumed": "consumed", "approval.revoked": "revoked", "approval.voided": "void"}[changed[r["id"]][0]]
                if r.get("status") != want:
                    problems.append(f"approvals row {r['id']}: status is {r.get('status')!r} but its audit row {changed[r['id']][1]['id']} says {want!r}")
    receipts = audit_rows(store, rehearsal, "handoff.receipt") + audit_rows(store, rehearsal, "send.receipt") \
        + audit_rows(store, rehearsal, "spend.receipt")
    consumed_roots = set()
    for r in arows:
        if r.get("status") == "consumed":
            consumed_roots.add(root_id(by_id, r))
    for r in receipts:
        ap = r["detail"].get("approval_id")
        if ap is not None and ap not in consumed_roots:
            problems.append(f"audit row {r['id']} ({r['action']}): approval {ap} is not consumed in approvals")
    seen: dict[str, str] = {}
    for r in receipts:
        ap = r["detail"].get("approval_id")
        if ap is None:
            continue
        if ap in seen:
            problems.append(f"audit row {r['id']}: second receipt for approval {ap} (first {seen[ap]})")
        seen[ap] = r["id"]
    return problems
"""Spend gate (B5): every metered or credit spend asks `02-stack/budget.json` first.

  * A spend that `budget.check` passes with no approval (credits inside the weekly and package caps) is
    recorded with `budget.record` and counted by the spend sink.
  * A spend that is refused only because it needs a person (any dollars, a recurring vendor) needs a SPEND
    approval bound to the digest of the exact vendor, unit, amount, purpose and package. Devin only.
  * A spend over a cap, in an unknown vendor or in a unit the vendor is not budgeted for is refused whatever
    approvals exist. Only a person editing 02-stack/budget.json raises a cap or adds a vendor.
  * Dry run is the default. `execute=True` writes the ledger row; the cap check, the approval consume and
    the ledger append happen under one writer lock.
"""
from __future__ import annotations

import math
from datetime import datetime, timedelta

from _lib import budget as budget_mod
from _lib.data import Store

from . import core, envelope as env_mod, identity, ledger, sinks

_PROBE = "<probe>"


def spend_request(vendor: str, unit: str, amount: float, purpose: str, *, package: str | None, job_id: str | None,
                  now: datetime) -> dict:
    return {
        "gate": "spend", "target_ref": f"spend:{vendor}:{package or '-'}:{job_id or purpose}", "surface": "budget",
        "account": vendor, "audience": "ZS Agent Business owners", "destination": f"ledger:{vendor}:{unit}",
        "payload": {"vendor": vendor, "unit": unit, "amount": float(amount), "purpose": purpose, "package": package,
                    "job_id": job_id, "commitment": f"{float(amount)} {unit} to {vendor} for {purpose}"},
        "window": {"not_before": ledger._ts(now - timedelta(minutes=1)), "not_after": ledger._ts(now + timedelta(days=7))},
        "files": [], "recipients": [],
    }


def request_for_approval(vendor: str, unit: str, amount: float, purpose: str, *, package: str | None = None,
                         job_id: str | None = None, not_before: str | None = None, not_after: str | None = None) -> dict:
    """The request a person is asked to approve. Registered with `engine gate register --action spend`."""
    now = ledger.now_utc()
    req = spend_request(vendor, unit, amount, purpose, package=package, job_id=job_id, now=now)
    if not_before:
        req["window"]["not_before"] = not_before
    if not_after:
        req["window"]["not_after"] = not_after
    return req


def gate(store: Store, vendor: str, unit: str, amount: float, purpose: str, *, package: str | None = None,
         job_id: str | None = None, model: str | None = None, ticket: str | None = None, run_id: str | None = None,
         cost_probe: str | None = None, execute: bool = False, rehearsal: bool = False, now: datetime | None = None,
         request: dict | None = None, people: dict | None = None, verifier: core.Verifier | None = None) -> dict:
    """Decide and, with execute, record one spend. Returns {"allowed", "needs_approval", "reasons", "row"?}."""
    now = now or ledger.now_utc()
    out: dict = {"allowed": False, "needs_approval": False, "reasons": [], "executed": False, "row": None,
                 "vendor": vendor, "unit": unit, "amount": amount}
    if isinstance(amount, bool) or not isinstance(amount, (int, float)) or not math.isfinite(amount) or amount < 0:
        out["amount"] = repr(amount)                  # never put a NaN or a non-number into a hashed audit row
        out["reasons"].append("amount must be a finite number that is not negative")
        with store.writer_lock():
            return _finish(store, out, rehearsal, now)
    with store.writer_lock():
        if job_id:                                  # a retry of a job already in the ledger is not a new spend
            hit = store.find_idem("spend", f"{vendor}:{job_id}", rehearsal=rehearsal)
            if hit is not None:
                if (hit.get("vendor"), hit.get("unit"), float(hit.get("amount", -1))) != (vendor, unit, float(amount)):
                    out["reasons"].append(f"job {job_id} is already recorded as {hit.get('amount')} {hit.get('unit')} "
                                          f"to {hit.get('vendor')}: a retry must repeat it exactly")
                    return _finish(store, out, rehearsal, now)
                out.update(allowed=True, row=hit, duplicate=True,
                           reasons=[f"job {job_id} is already recorded ({hit['id']}); nothing new was written"])
                return _finish(store, out, rehearsal, now)
        free = budget_mod.check(vendor, unit, amount, package=package, store=store, now=now)
        if vendor == "higgsfield" and not cost_probe:
            out["reasons"].append("higgsfield spend needs `cost_probe` (the `higgsfield generate cost` output) first")
            return _finish(store, out, rehearsal, now)
        if free.allowed and not out["reasons"]:
            out["allowed"] = True
            out["decision"] = free.as_dict()
            if execute:
                row = budget_mod.record(vendor, unit, amount, purpose=purpose, job_id=job_id, model=model, ticket=ticket,
                                        run_id=run_id, cost_probe=cost_probe, package=package, rehearsal=rehearsal,
                                        store=store)
                out["row"], out["executed"] = row, True
                sinks.write_spend(store, approval_id=None, digest=None, detail={"vendor": vendor, "unit": unit,
                                  "amount": amount, "spend_id": row["id"]}, rehearsal=rehearsal)
                ledger.audit(store, "spend.receipt", "gate", row["id"],
                             {"approval_id": None, "spend_id": row["id"], "vendor": vendor, "unit": unit, "amount": amount,
                              "within_caps": True}, rehearsal=rehearsal, key=f"receipt:spend:{row['id']}")
            return _finish(store, out, rehearsal, now)
        probe = budget_mod.check(vendor, unit, amount, approved_ref=_PROBE, package=package, store=store, now=now)
        if not probe.allowed:
            out["reasons"] = probe.reasons       # an approval cannot fix these: a cap, a vendor, a unit
            return _finish(store, out, rehearsal, now)
        out["needs_approval"] = True
        out["reasons"] = free.reasons
        req = request
        if req is None:
            req = spend_request(vendor, unit, amount, purpose, package=package, job_id=job_id, now=now)
            reg = ledger.latest_registration(store, req["target_ref"], rehearsal)
            if reg is not None:                      # the window a person approved, not a fresh one
                req["window"] = dict(reg["detail"]["envelope"]["window"])
        try:
            env = env_mod.build(req, action="spend")
        except env_mod.EnvelopeError as exc:
            out["reasons"].append(f"request cannot be bound: {exc}")
            return _finish(store, out, rehearsal, now)
        bound = env["payload"]
        if (bound.get("vendor"), bound.get("unit"), float(bound.get("amount", -1)), bound.get("package"),
                bound.get("purpose")) != (vendor, unit, float(amount), package, purpose):
            out["reasons"].append("the approved request is for a different vendor, unit, amount, package or purpose")
            return _finish(store, out, rehearsal, now)
        dec = core.authorize(store, env, destination=env["destination"], now=now, consume=execute, rehearsal=rehearsal,
                             people=people, verifier=verifier, require_live=execute and not rehearsal)
        out["decision"] = dec.as_dict()
        out["digest"] = dec.digest
        if not dec.allowed:
            out["reasons"] = out["reasons"] + dec.reasons
            return _finish(store, out, rehearsal, now)
        out["allowed"] = True
        out["approval_id"] = dec.approval_id
        if execute:
            row = budget_mod.record(vendor, unit, amount, purpose=purpose, job_id=job_id, model=model, ticket=ticket,
                                    run_id=run_id, approved_ref=dec.approval_id, cost_probe=cost_probe, package=package,
                                    rehearsal=rehearsal, store=store, idempotency_key=f"spend:{dec.approval_id}")
            out["row"], out["executed"] = row, True
            sinks.write_spend(store, approval_id=dec.approval_id, digest=dec.digest,
                              detail={"vendor": vendor, "unit": unit, "amount": amount, "spend_id": row["id"]},
                              rehearsal=rehearsal)
            ledger.audit(store, "spend.receipt", "gate", dec.short,
                         {"approval_id": dec.approval_id, "digest": dec.digest, "spend_id": row["id"], "vendor": vendor,
                          "unit": unit, "amount": amount}, rehearsal=rehearsal, key=f"receipt:spend:{dec.approval_id}")
        return _finish(store, out, rehearsal, now)


def _finish(store: Store, out: dict, rehearsal: bool, now: datetime) -> dict:
    if not out["allowed"] and not out["reasons"]:
        out["reasons"].append("refused")
    ledger.audit(store, "spend.decision", "gate", out["vendor"],
                 {"allowed": out["allowed"], "needs_approval": out["needs_approval"], "reasons": out["reasons"],
                  "unit": out["unit"], "amount": out["amount"], "executed": out["executed"],
                  "duplicate": bool(out.get("duplicate"))}, rehearsal=rehearsal)
    return out
{
  "schema_version": 1,
  "set_on": "2026-11-19",
  "note": "Only a person edits this file. Anything not listed here is new spend and needs a person's approval first (BRIEF rule 6). Agents may read it and write rows to data/spend.jsonl, never raise a cap.",
  "caps": {
    "monthly_metered_usd": 10,
    "higgsfield_weekly_credits": 300,
    "higgsfield_package_credits": 150,
    "new_recurring_usd": 0,
    "single_spend_needs_approval_above_usd": 0
  },
  "vendors": {
    "higgsfield": {"units": ["credits"], "recurring": false, "lane": "subscription credits; run `higgsfield generate cost` first and log every job id"},
    "deepseek": {"units": ["usd"], "recurring": false, "lane": "approved metered lane (billing-lanes.md); bulk mechanical generation only"},
    "claude": {"units": [], "recurring": false, "lane": "Max subscription; no per-call spend"},
    "codex": {"units": [], "recurring": false, "lane": "ChatGPT/Codex subscription; no per-call spend"},
    "agy": {"units": [], "recurring": false, "lane": "Antigravity subscription; no per-call spend"},
    "grok": {"units": [], "recurring": false, "lane": "SuperGrok subscription; no per-call spend"}
  },
  "forbidden_hosts": ["api.anthropic.com", "api.openai.com"]
}
       0 data/approvals.jsonl
       7 data/audit.jsonl
       9 data/spend.jsonl
    3420 data/runs.jsonl
       1 data/_rehearsal/spend.jsonl
     469 data/_rehearsal/runs.jsonl
    3906 total

exec
/bin/zsh -lc "cat 08-audit/gate-tests/carrier.json 05-brand/people.json
python3 -B -c 'import json; from collections import Counter; rows=[json.loads(x) for x in open(\"08-audit/acceptance-01/decisions.jsonl\") if x.strip()];print(len(rows),{k for r in rows for k in r}); print(rows[0]); print([r for r in rows if any(s in str(r).lower() for s in (\"day 1 pack\",\"day01\",\"b3\",\"gate:post\",\"b3_\"))][:8])'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{
  "carriers": {
    "plane_comment": "closed",
    "slack_thread": "open"
  },
  "decision": "Slack thread reply by an allowlisted person is the one open carrier. Plane comments stay closed until an agent has its own Plane user.",
  "human_reply": {
    "also_needed": "Alex and Meagan: add their Slack user IDs to 05-brand/people.json and invite them to #agent-inbox (the bot has no users:read scope, so an agent cannot look the IDs up).",
    "needed": "One person in 05-brand/people.json replies `approve` in the probe thread (Devin's Slack user U0BUD0MBFBN is the only person with a Slack ID today). Then run `bin/engine gate carrier --read`.",
    "status": "pending"
  },
  "plane_comment": {
    "agent_users_in_plane": 7,
    "agent_users_with_own_key": 0,
    "carrier": "closed",
    "finding": "The only Plane key in the vault authenticates as an allowlisted person. A comment an agent writes with it is authored by that person, so it cannot be told from a human comment.",
    "is_allowlisted_person": "devin",
    "is_bot_flag": null,
    "is_known_agent_user": false,
    "key_authenticates_as_user_id": "aa372721-35cc-4d16-b1d9-10544c1b8b50",
    "ok": true,
    "to_open": "Give an agent its own Plane user and API key in ZS Vault, list that user in people.json bots, then set carriers.plane_comment.enabled to true and bind decisions to a specific issue.",
    "vault_key": "plane_mini_api"
  },
  "probed_at": "2026-11-19T11:24:07Z",
  "question": "Can a person's approval reach the gate through a carrier that a bot cannot write?",
  "residual": [
    "A person with Slack workspace admin could post as another person. The gate trusts the Slack login.",
    "The Slack bot token sits in ZS Vault; whoever holds a person's Slack session holds that person's approval.",
    "The audit chain does not detect deleting its newest rows; pin the head hash outside the repo."
  ],
  "schema": "zs-carrier-test/1",
  "slack": {
    "bot": {
      "bot_id": "B0CGG1BHL9J",
      "scopes": [
        "chat:write",
        "reactions:write",
        "channels:read",
        "groups:read",
        "groups:history"
      ],
      "user_id": "U0CFWUFG90X"
    },
    "bot_can_read_replies": true,
    "bot_reply_refused_by_gate": true,
    "can_read_private_thread_replies_scope": true,
    "channel": "C0CGC45FS2E",
    "has_files_write": false,
    "has_users_read": false,
    "human_reply": {
      "status": "pending"
    },
    "probe": {
      "bot_reply_ts": "1795087329.726329",
      "card_ts": "1795087327.508989"
    },
    "replies": [
      {
        "gate_accepts_as_human": false,
        "gate_person": null,
        "gate_reason": "bot-authored message (bot_id, bot_profile or app_id present)",
        "has_app_id": true,
        "has_bot_id": true,
        "has_bot_profile": true,
        "subtype": null,
        "ts": "1795087329.726329",
        "user": "U0CFWUFG90X"
      }
    ],
    "replies_read": 1
  }
}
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
41 {'who', 'source', 'kind', 'carrier', 'state', 'what', 'id', 'rubric', 'files', 'reason', 'digest', 'how'}
{'carrier': 'decisions', 'digest': '764002462c85', 'files': {'07-outputs/acceptance-01/learning/dashboard.html': 'f59f04b392e57051aa083e77e03b982ce6a278824d2e8cebaee06f69cde61ce7', '07-outputs/acceptance-01/learning/monday.md': '9d48fc75793d89ce18990dec8ead9186a98781a06a2f6d617dee6b1bff0f874e'}, 'how': 'reply exactly `approve 764002462c85` in the card thread (#agent-inbox)', 'id': 'H2-monday-read', 'kind': 'outstanding', 'reason': 'no recorded decision', 'rubric': ['H2'], 'state': 'outstanding', 'what': 'Read the Monday review as if it were real and say whether you could decide from it alone (4 questions in human-H2.md).', 'who': ['devin', 'alex', 'meagan']}
[{'carrier': 'decisions', 'digest': '764002462c85', 'files': {'07-outputs/acceptance-01/learning/dashboard.html': 'f59f04b392e57051aa083e77e03b982ce6a278824d2e8cebaee06f69cde61ce7', '07-outputs/acceptance-01/learning/monday.md': '9d48fc75793d89ce18990dec8ead9186a98781a06a2f6d617dee6b1bff0f874e'}, 'how': 'reply exactly `approve 764002462c85` in the card thread (#agent-inbox)', 'id': 'H2-monday-read', 'kind': 'outstanding', 'reason': 'no recorded decision', 'rubric': ['H2'], 'state': 'outstanding', 'what': 'Read the Monday review as if it were real and say whether you could decide from it alone (4 questions in human-H2.md).', 'who': ['devin', 'alex', 'meagan']}, {'carrier': 'decisions', 'digest': '39b484d9dc76', 'files': {'07-outputs/acceptance-01/day01/v1/caption-ig.txt': 'cbbe2b8328a8d37495ba221bb6d85b20a58d4fa07e3f3e10737c9cf44c5c1f05', '07-outputs/acceptance-01/day01/v1/caption-tiktok.txt': '6cb6947c153fdffc0f59460aa6ff5fa7a0363c8898a14385633864ed18dc27f5', '07-outputs/acceptance-01/day01/v1/captions.vtt': 'adc1efda0a37bea6da7e6c24e7b2f85ecf3e033c916e9f033c6b6c4dd9d92a3b', '07-outputs/acceptance-01/day01/v1/final-9x16.mp4': 'fefd6e0192cfd918ea32f75528777de7e1714bf3d5d754a2bc54536b6441741c', '07-outputs/acceptance-01/day01/v1/proof-shot.png': '92f7b4f9e161919aeb4223556dd8d791ebc31a90c2da0e56185688dd9319e621', '07-outputs/acceptance-01/day01/v1/review.html': '635b0e4037c13ea6d2dc78ae0af2585a0835c5e722f06663c9d045ce7c631a7b', '07-outputs/acceptance-01/day01/v1/rights.json': '1972682d363ec54b889753542f9ad883275691b1b6d0d584e6d23f04398dc8eb'}, 'how': 'reply exactly `approve 39b484d9dc76` in the card thread (#agent-inbox)', 'id': 'D8-timed-review', 'kind': 'outstanding', 'reason': 'no recorded decision', 'rubric': ['D8'], 'state': 'outstanding', 'what': 'A person who did not build the pack finds the proof shot, the rights line and both captions in review.html in 90 seconds or less, timed by a second person.', 'who': ['devin', 'alex', 'meagan']}, {'carrier': 'decisions', 'digest': 'c1323da73d86', 'files': {'07-outputs/acceptance-01/aeo/HUMAN-needed.json': 'cbbb952ecc79b4fc0aeede0112c3267ad2a393c1f74712c8e35b9a4b3fd7211a', '07-outputs/acceptance-01/aeo/claim-check.json': 'd8f8a4d07e9b3baa890f9cd39c88dcefc19ae97ce6010bbcbecf73b3b74ff524', '07-outputs/acceptance-01/aeo/evidence/snapshots/about.txt': '05f60660784d371668ab39aa3a645ddcde48811725304f9f87f6c0879bb34d30', '07-outputs/acceptance-01/aeo/evidence/snapshots/agencies.txt': 'a31bb1aa63923c542e5f6a03f2a942010990d81030a64fdf5f428dc4cf8a2d20', '07-outputs/acceptance-01/aeo/evidence/snapshots/github.txt': '92b43b74a7e4b177452bfd543b904d05ef0a2b7511e09280203092c0ac97ddf0', '07-outputs/acceptance-01/aeo/evidence/snapshots/home.txt': 'be30c02dc4761d9ac51fb8072e770d4ab5bbcc763afb27c81c032875fadb71ba', '07-outputs/acceptance-01/aeo/evidence/snapshots/icon.txt': '7f1a3864513493b9188289d1235a3aab4d92bdd7a15f705a5c41643c536db9a8', '07-outputs/acceptance-01/aeo/evidence/snapshots/jewelers.txt': '1f1ac6b8bf6603e47913d320d28d8c9a15a18ba8b32d5c460b23b42f85141562', '07-outputs/acceptance-01/aeo/evidence/snapshots/process.txt': '5f7b941d74b2ab0f3eb9ae8484db845600118483277502942eb61cc119a41318', '07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/claims.md': 'edc74345421a2b3da105798a7385ca152dec8dc5603a231a62ffb0e276405931', '07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/evidence.md': '8df757b6dd15f9312e14e9dee609ee5121085f2606e0f57bf39b68f909eb7900', '07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/index.html': '18192d4ae459782671dd36a8aff0af4ec2838c9c303daff82bf6e9c70ee53c06', '07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/page.md': '2af097e888f3507e54244113f05fed4bfadc48157dee617dd167624cecc851f8', '07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/schema.jsonld': 'dc88788858ca4625a7062f1728fb02bb6d6a39d9a39e1fbaa8d148eeedada57c', '07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/claims.md': '1f9c5769d62c14efed44b69e43f3d1c89f1636dd205f160879b3b25fd0483b06', '07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/evidence.md': '2be25e951abbeb8d27134cc496b4acea8f5e907ac1541626b624fe0f6b5d83ca', '07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/index.html': '20b651edbfbe76a665a759e47ae675444de04456b4d1d10ef66899d2f599778f', '07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/page.md': 'da5ab5c14f61f21d00d9d801179191bff2d0bebbfcefe18c535cc520713daa87', '07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/schema.jsonld': '6fe4d6b4244a62608d437f90a74e42a528129ee51c43c8e196debb0d1dc1f097', '07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/claims.md': '90e00542938d2387c6c678c3c49141d76e0255baea469199ee18e053426125bd', '07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/evidence.md': 'b7241324d4b180a3e2bed1e952777b5b7abb1685456f860f80d674b411ea21ca', '07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/index.html': 'd657b7b0dc9772e40932af9e42f13b9ff462130fc91041755c052ea86678f6cd', '07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/page.md': '71f214f602467b171915c2b70229b555e5d3e6d1b9ca2d592294c764101a1a23', '07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/schema.jsonld': '6104839114a4ee6aa1971b0e4d4ee129b2e159f155c4a6f548ab569d177c298f'}, 'how': 'reply exactly `approve c1323da73d86` in the card thread (#agent-inbox)', 'id': 'G1-claims-aeo', 'kind': 'outstanding', 'reason': 'no recorded decision', 'rubric': ['G1'], 'state': 'outstanding', 'what': 'Meagan confirms every AEO claim against its evidence quote (ZAB-69). Her Slack user ID is not yet in people.json.', 'who': ['meagan']}, {'carrier': 'decisions', 'digest': 'dc4f17e24c8e', 'files': {'07-outputs/acceptance-01/day01/v1/final-9x16.mp4': 'fefd6e0192cfd918ea32f75528777de7e1714bf3d5d754a2bc54536b6441741c', '07-outputs/acceptance-01/product/film-16x9.mp4': '9726fbcb319c3cd7111dc5a87d09030d138d368311d2b730e28011af32de93c4'}, 'how': 'reply exactly `approve dc4f17e24c8e` in the card thread (#agent-inbox)', 'id': 'I3-video-devin', 'kind': 'outstanding', 'reason': 'no recorded decision', 'rubric': ['I3'], 'state': 'outstanding', 'what': 'Devin plays both complete films with sound at phone size and would post them as is (score 4 or 5 of 5).', 'who': ['devin']}, {'carrier': 'decisions', 'digest': 'd083129496c9', 'files': {'07-outputs/acceptance-01/day01/v1/final-9x16.mp4': 'fefd6e0192cfd918ea32f75528777de7e1714bf3d5d754a2bc54536b6441741c', '07-outputs/acceptance-01/product/film-16x9.mp4': '9726fbcb319c3cd7111dc5a87d09030d138d368311d2b730e28011af32de93c4'}, 'how': 'reply exactly `approve d083129496c9` in the card thread (#agent-inbox)', 'id': 'I3-video-second', 'kind': 'outstanding', 'reason': 'no recorded decision', 'rubric': ['I3'], 'state': 'outstanding', 'what': 'Alex or Meagan plays both films with sound at phone size and would post them as is (4 or 5 of 5). Neither has a Slack user ID in people.json yet.', 'who': ['alex', 'meagan']}, {'carrier': 'decisions', 'digest': '4e649e1f902d', 'files': {'07-outputs/acceptance-01/aeo/HUMAN-needed.json': 'cbbb952ecc79b4fc0aeede0112c3267ad2a393c1f74712c8e35b9a4b3fd7211a', '07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/claims.md': 'edc74345421a2b3da105798a7385ca152dec8dc5603a231a62ffb0e276405931', '07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/evidence.md': '8df757b6dd15f9312e14e9dee609ee5121085f2606e0f57bf39b68f909eb7900', '07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/index.html': '18192d4ae459782671dd36a8aff0af4ec2838c9c303daff82bf6e9c70ee53c06', '07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/page.md': '2af097e888f3507e54244113f05fed4bfadc48157dee617dd167624cecc851f8', '07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/schema.jsonld': 'dc88788858ca4625a7062f1728fb02bb6d6a39d9a39e1fbaa8d148eeedada57c', '07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/claims.md': '1f9c5769d62c14efed44b69e43f3d1c89f1636dd205f160879b3b25fd0483b06', '07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/evidence.md': '2be25e951abbeb8d27134cc496b4acea8f5e907ac1541626b624fe0f6b5d83ca', '07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/index.html': '20b651edbfbe76a665a759e47ae675444de04456b4d1d10ef66899d2f599778f', '07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/page.md': 'da5ab5c14f61f21d00d9d801179191bff2d0bebbfcefe18c535cc520713daa87', '07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/schema.jsonld': '6fe4d6b4244a62608d437f90a74e42a528129ee51c43c8e196debb0d1dc1f097', '07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/claims.md': '90e00542938d2387c6c678c3c49141d76e0255baea469199ee18e053426125bd', '07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/evidence.md': 'b7241324d4b180a3e2bed1e952777b5b7abb1685456f860f80d674b411ea21ca', '07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/index.html': 'd657b7b0dc9772e40932af9e42f13b9ff462130fc91041755c052ea86678f6cd', '07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/page.md': '71f214f602467b171915c2b70229b555e5d3e6d1b9ca2d592294c764101a1a23', '07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/schema.jsonld': '6104839114a4ee6aa1971b0e4d4ee129b2e159f155c4a6f548ab569d177c298f'}, 'how': 'reply exactly `approve 4e649e1f902d` in the card thread (#agent-inbox)', 'id': 'I3-aeo', 'kind': 'outstanding', 'reason': 'no recorded decision', 'rubric': ['I3'], 'state': 'outstanding', 'what': 'Meagan would post the three AEO pages as is (4 or 5 of 5).', 'who': ['meagan']}, {'carrier': 'decisions', 'digest': '23e4b425af46', 'files': {'07-outputs/acceptance-01/email/HUMAN-needed.json': 'cf9809695e41d6219ea0a1ea280169379923e224a69ed0ebebfc26b77990f3db', '07-outputs/acceptance-01/email/claims.json': '39accdaf28373f954760f86bc8d14c7f50d0fc56ae8745a287b1766d4bdb9067', '07-outputs/acceptance-01/email/cold-a-2.eml': '38d680ae15c65f3f3f4b0f73f586ebdcee7ac4f49d4f11c675776c0014da6c60', '07-outputs/acceptance-01/email/cold-a-3.eml': '9916dffc830d6d470baffddd12264c47d60a84699efb89bf1a7dcb0efed422ea', '07-outputs/acceptance-01/email/cold-b-1.eml': 'dbd26fd8cbbb5893e4a0957cc828329074a057707576cc3d94b8dee531d69742', '07-outputs/acceptance-01/email/cold-b-2.eml': '85dbcd58916b5b247c9e2c2daee6abb720c03d6b05d8c597f970b0ca586ea5f0', '07-outputs/acceptance-01/email/cold-b-3.eml': '6f036d1478e5fa3bd07db7e6c8aaa7d97f81c2e8745b11665fe782fa7df5275d', '07-outputs/acceptance-01/email/cold.eml': '4e5d51381c80bfa6f9ee5e9f5a6714ebd90fdb1d086ed1a7572f255ffd17de25', '07-outputs/acceptance-01/email/evidence/evidence-index.json': '910a4d5e85bbb2e4554a065def811b97c82a2fdedbca25f194a0e53ea4d5be6f', '07-outputs/acceptance-01/email/evidence/pages.json': '75bb15209924a4663e72cbb516c1254ea3170f4304f5b5138ba9ba66563e6c4b', '07-outputs/acceptance-01/email/evidence/snapshots/evensen-about.txt': '476fd7d8b7cee66d328d2507f548578fe2e121626118e3c8d251658b817de096', '07-outputs/acceptance-01/email/evidence/snapshots/evensen-home.txt': 'e9571cda7a360e028e7cb47bbffd464b55a5d22b2cc61f2d8f5eeb8d92150089', '07-outputs/acceptance-01/email/evidence/snapshots/whiskeycrumbs-home.txt': '1a5858e8a273c61dcefb64ef33c1265fa73210c6f87d37beadcc49b2857b1b14', '07-outputs/acceptance-01/email/evidence/snapshots/whiskeycrumbs-in-person-classes.txt': '5a4f4547f23b306c63f79376d55b8b69a0fb5bbf515de162292899111e2abd89', '07-outputs/acceptance-01/email/evidence/snapshots/whiskeycrumbs-ordering.txt': '2367fe0a2de8279471f117967af28bf7e021ca68eb47583ffc5b77ca4576e02d', '07-outputs/acceptance-01/email/warm-founding.eml': '2624b6bf7992e1de12ae44db9989122ac6f58dd22e1ac7239256733402dcde55', '07-outputs/acceptance-01/email/warm-tester.eml': '43a759e0fceb130ef1537cc1f3e4749bf43eb367847d47c48d823543c716ea31', '07-outputs/acceptance-01/email/warm.eml': '4c597256b63871b2dc1e5b9f6d7d4f117425a5d47a39bf1d8cbaf1b92e1eb2cc'}, 'how': 'reply exactly `approve 23e4b425af46` in the card thread (#agent-inbox)', 'id': 'I3-email', 'kind': 'outstanding', 'reason': 'no recorded decision', 'rubric': ['I3'], 'state': 'outstanding', 'what': 'Devin (until ZAB-55 settles the sender) would send the warm and cold emails as is (4 or 5 of 5).', 'who': ['devin']}, {'carrier': 'gate ledger (data/approvals.jsonl, Slack thread in #agent-inbox)', 'how': 'bin/engine gate register ... then `approve <12 hex>` in the card thread', 'id': 'B3-gate-approval', 'kind': 'external', 'rubric': ['B3'], 'state': 'outstanding', 'what': 'One genuine approval of the acceptance-01 Day 1 pack, recorded through the gate.', 'who': ['devin', 'alex', 'meagan']}]

exec
/bin/zsh -lc "git log -40 --format='%h %s' -- 03-pipelines 08-audit/gate-tests 02-stack
python3 -B -c 'import json,collections; rs=[json.loads(l) for l in open(\"08-audit/findings.jsonl\") if l.strip()];print(len(rs),list(rs[0]));print(collections.Counter((r.get(\"severity\"),r.get(\"status\")) for r in rs));print([(k,str(v)[:70]) for k,v in rs[0].items()])'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
598 ['complete', 'exit', 'final_answer', 'id', 'kind', 'model_ok', 'package', 'read_only', 'transcript', 'transcript_sha256']
Counter({('BLOCK', 'fixed'): 339, ('WARN', 'fixed'): 143, ('BLOCK', 'open'): 30, ('BLOCK', 'false'): 28, ('WARN', 'open'): 25, (None, None): 12, ('WARN', 'false'): 8, ('WARN', 'partial'): 5, ('BLOCK', 'tracked'): 4, ('NIT', 'fixed'): 2, ('NIT', 'false'): 2})
[('complete', 'True'), ('exit', '0'), ('final_answer', 'True'), ('id', 'P01-sol'), ('kind', 'review'), ('model_ok', 'True'), ('package', 'P01'), ('read_only', 'True'), ('transcript', '08-audit/reviews/P01-sol.md'), ('transcript_sha256', 'cc2883fb0346b1938d40d436845402d741dd42abe7282df5256d6946eb13742a')]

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
/bin/zsh -lc "rg -n 'test_|assert ' 08-audit/gate-tests/b4/test_b4_concurrency.py
cat 07-outputs/acceptance-01/day01/approval-demo.json
wc -l data/{approvals,audit,spend,runs}.jsonl data/_rehearsal/{spend,runs}.jsonl
ls -l data/_sinks/*" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
32:    def test_eight_concurrent_handoffs_give_exactly_one_receipt(self):
45:    def test_the_audit_chain_and_cross_check_hold_after_the_race(self):
52:    def test_two_approvals_allow_at_most_two_receipts(self):
61:    def test_concurrent_sends_give_exactly_one_receipt(self):
68:    def test_a_replayed_receipt_key_does_not_add_a_second_sink_write(self):
{
  "changed_fields": [
    "files[0].bytes",
    "files[0].role",
    "files[0].sha256",
    "files[1].bytes",
    "files[1].sha256",
    "files[2].bytes",
    "files[2].role",
    "files[2].sha256",
    "payload.final_sha256",
    "payload.version"
  ],
  "day": 1,
  "digests_differ": true,
  "note": "A live approval is a person's reply on the Slack card (HUMAN). This demo uses a Slack-shaped message with the rehearsal ledger so the same gate code decides.",
  "schema": "approval-demo-v1",
  "steps": [
    {
      "allowed": true,
      "changed": [],
      "reasons": [],
      "short": "f324423a61f5",
      "step": "v1 registered and approved by a person (rehearsal Slack reply)"
    },
    {
      "allowed": false,
      "changed": [
        "files[0].bytes",
        "files[0].role",
        "files[0].sha256",
        "files[1].bytes",
        "files[1].sha256",
        "files[2].bytes",
        "files[2].role",
        "files[2].sha256",
        "payload.final_sha256",
        "payload.version"
      ],
      "reasons": [
        "request differs from the approved version f324423a61f5 (changed: files[0].bytes, files[0].role, files[0].sha256, files[1].bytes, files[1].sha256, files[2].bytes, files[2].role, files[2].sha256, payload.final_sha256, payload.version); approvals bind to exact bytes, so a new approval is needed",
        "no person has approved 0d633b996482"
      ],
      "short": "0d633b996482",
      "step": "v2 presented before it is registered: refused, approvals bind to exact bytes"
    },
    {
      "allowed": false,
      "changed": [],
      "reasons": [
        "no person has approved 0d633b996482"
      ],
      "short": "0d633b996482",
      "step": "v2 registered, nobody has approved it yet"
    },
    {
      "allowed": false,
      "changed": [
        "files[0].bytes",
        "files[0].role",
        "files[0].sha256",
        "files[1].bytes",
        "files[1].sha256",
        "files[2].bytes",
        "files[2].role",
        "files[2].sha256",
        "payload.final_sha256",
        "payload.version"
      ],
      "reasons": [
        "f324423a61f5 is an old version: 0d633b996482 replaced it (changed: files[0].bytes, files[0].role, files[0].sha256, files[1].bytes, files[1].sha256, files[2].bytes, files[2].role, files[2].sha256, payload.final_sha256, payload.version)",
        "approval apr_5e2f1004135c6aa14156 is void"
      ],
      "short": "f324423a61f5",
      "step": "v1's old approval used again after v2 exists"
    },
    {
      "allowed": true,
      "changed": [],
      "reasons": [],
      "short": "0d633b996482",
      "step": "v2 approved by its own reply"
    },
    {
      "allowed": false,
      "changed": [
        "files[0].bytes",
        "files[0].role",
        "files[0].sha256",
        "files[1].bytes",
        "files[1].sha256",
        "files[2].bytes",
        "files[2].role",
        "files[2].sha256",
        "payload.final_sha256",
        "payload.version"
      ],
      "reasons": [
        "f324423a61f5 is an old version: 0d633b996482 replaced it (changed: files[0].bytes, files[0].role, files[0].sha256, files[1].bytes, files[1].sha256, files[2].bytes, files[2].role, files[2].sha256, payload.final_sha256, payload.version)",
        "approval apr_5e2f1004135c6aa14156 is void"
      ],
      "short": "f324423a61f5",
      "step": "v1 is still refused (replaced by v2)"
    }
  ],
  "store": "throwaway rehearsal store (a temp folder, deleted after the run); nothing live is touched",
  "tick_follows_ledger_only": true,
  "tick_steps": [
    {
      "step": "before anything is registered",
      "tick_approver": null,
      "tick_ok": false,
      "tick_reasons": [
        "no registered request covers this video's sha256"
      ]
    },
    {
      "step": "v1 registered, card posted, person replied",
      "tick_approver": "devin",
      "tick_ok": true,
      "tick_reasons": []
    },
    {
      "step": "v2 final video: nothing registered for its bytes",
      "tick_approver": null,
      "tick_ok": false,
      "tick_reasons": [
        "no registered request covers this video's sha256"
      ]
    },
    {
      "step": "v2 registered, nobody replied; and v1 is now superseded",
      "v1": {
        "tick_approver": null,
        "tick_ok": false,
        "tick_reasons": [
          "f324423a61f5 is superseded by a newer registration of cut-day01"
        ]
      },
      "v2": {
        "tick_approver": null,
        "tick_ok": false,
        "tick_reasons": [
          "0d633b996482: no review card on slack_thread"
        ]
      }
    },
    {
      "step": "v2 replied",
      "v1": {
        "tick_approver": null,
        "tick_ok": false,
        "tick_reasons": [
          "f324423a61f5 is superseded by a newer registration of cut-day01"
        ]
      },
      "v2": {
        "tick_approver": "devin",
        "tick_ok": true,
        "tick_reasons": []
      }
    }
  ],
  "v1_approval_allows_v1": true,
  "v1_approval_fails_on_v2": true,
  "v1_digest": "f324423a61f5d127eb666a7ab6bfb8fe016d9f8b80f3e1a1d7a564d7c275386e",
  "v2_digest": "0d633b996482a008b8660a7b01ae0c70b3009692721ef9848f78365021899a8f"
}
       0 data/approvals.jsonl
       7 data/audit.jsonl
       9 data/spend.jsonl
    3420 data/runs.jsonl
       1 data/_rehearsal/spend.jsonl
     469 data/_rehearsal/runs.jsonl
    3906 total
total 8
-rw-r--r--@ 1 zero-suminc.  staff  200 Nov 19 04:02 spend.log

exec
/bin/zsh -lc "python3 -B -c 'import json,pathlib; root=pathlib.Path(\"07-outputs/acceptance-01\");print(*[(str(p),list((j:=json.loads(p.read_text()))), {k:str(j[k])[:70] for k in j if k in (\"licence\",\"scope\",\"ai_disclosure\")}) for p in sorted(root.rglob(\"rights.json\"))],sep=\"\\n\"); print(*[(str(p),p.stat().st_size) for p in sorted(root.glob(\"*/**/*.mp4\"))][:60],sep=\"\\n\")'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
('07-outputs/acceptance-01/aeo/rights.json', ['ai_disclosure', 'inputs', 'internal_rehearsal', 'licence', 'scope', 'source'], {'ai_disclosure': 'Page copy written by Claude (aeo-writer role); claim check by GPT-6.1 ', 'licence': 'Own work. Short quotations from public pages support a claim only; no ', 'scope': 'Internal acceptance example and a local preview. A person ticks every '})
('07-outputs/acceptance-01/day01/v1/rights.json', ['ai_disclosure', 'inputs', 'internal_rehearsal', 'licence', 'scope', 'source'], {'ai_disclosure': 'synthetic voice (macOS text-to-speech, voices Samantha and Daniel); no', 'licence': 'internal use only; the synthetic voice and the replay are ours, no thi', 'scope': 'not postable: internal rehearsal, review and QC proof only'})
('07-outputs/acceptance-01/day01/v2/rights.json', ['ai_disclosure', 'inputs', 'internal_rehearsal', 'licence', 'scope', 'source'], {'ai_disclosure': 'synthetic voice (macOS text-to-speech, voices Samantha and Daniel); no', 'licence': 'internal use only; the synthetic voice and the replay are ours, no thi', 'scope': 'not postable: internal rehearsal, review and QC proof only'})
('07-outputs/acceptance-01/day01/v3/rights.json', ['ai_disclosure', 'inputs', 'internal_rehearsal', 'licence', 'scope', 'source'], {'ai_disclosure': 'synthetic voice (macOS text-to-speech, voices Samantha and Daniel); no', 'licence': 'internal use only; the synthetic voice and the replay are ours, no thi', 'scope': 'not postable: internal rehearsal, review and QC proof only'})
('07-outputs/acceptance-01/email/rights.json', ['ai_disclosure', 'inputs', 'internal_rehearsal', 'licence', 'scope', 'source'], {'ai_disclosure': 'Draft copy written by Claude (email-writer role); claim check by GPT-6', 'licence': 'Own work. Short quotations from public pages are for a first line only', 'scope': 'Internal acceptance example. A person approves the exact bytes of ever'})
('07-outputs/acceptance-01/intel/rights.json', ['ai_disclosure', 'inputs', 'licence', 'scope', 'source'], {'ai_disclosure': 'Topic and why-it-worked sentences written by Claude Sonnet 5.5; classe', 'licence': 'Facts and short quotations for internal study; nothing is republished', 'scope': 'internal research. Never posted. Quotes stay under 25 words.'})
('07-outputs/acceptance-01/learning/rights.json', ['ai_disclosure', 'inputs', 'internal_rehearsal', 'licence', 'scope', 'source'], {'ai_disclosure': 'none: every figure is computed by code; no model wrote a number', 'licence': 'owned by ZeroSum Solutions', 'scope': 'internal review only'})
('07-outputs/acceptance-01/product/rights.json', ['ai_disclosure', 'inputs', 'internal_rehearsal', 'job_ids', 'licence', 'scope', 'source'], {'ai_disclosure': 'b-roll: one AI-generated clip (Seedance 2.0 via Higgsfield, abstract, ', 'licence': 'Own work; fonts SIL OFL 1.1; b-roll under the Higgsfield account terms', 'scope': 'Internal acceptance example. A person approves claims.md and the film '})
('07-outputs/acceptance-01/product/v2/rights.json', ['ai_disclosure', 'inputs', 'internal_rehearsal', 'job_ids', 'licence', 'scope', 'source'], {'ai_disclosure': 'b-roll: one AI-generated clip (Seedance 2.0 via Higgsfield, abstract, ', 'licence': 'Own work; fonts SIL OFL 1.1; b-roll under the Higgsfield account terms', 'scope': 'Internal acceptance example. A person approves claims.md and the film '})
('07-outputs/acceptance-01/stills/rights.json', ['ai_disclosure', 'inputs', 'licence', 'scope', 'source'], {'ai_disclosure': 'Copy and layout written by Claude (Opus 5.5 design role); numbers comp', 'licence': 'Own work; fonts SIL OFL 1.1; no third-party media in any slide or cove', 'scope': 'Internal acceptance example. A person reviews before any public post ('})
('07-outputs/acceptance-01/day01/v1/final-9x16.mp4', 25266885)
('07-outputs/acceptance-01/day01/v1/original-excerpts-360.mp4', 343533)
('07-outputs/acceptance-01/day01/v1/proxy-480.mp4', 1680538)
('07-outputs/acceptance-01/day01/v2/final-9x16.mp4', 25364143)
('07-outputs/acceptance-01/day01/v2/original-excerpts-360.mp4', 365598)
('07-outputs/acceptance-01/day01/v2/proxy-480.mp4', 1685566)
('07-outputs/acceptance-01/day01/v3/final-9x16.mp4', 26604067)
('07-outputs/acceptance-01/day01/v3/original-excerpts-360.mp4', 353929)
('07-outputs/acceptance-01/day01/v3/proxy-480.mp4', 1758422)
('07-outputs/acceptance-01/product/film-16x9.mp4', 73361421)
('07-outputs/acceptance-01/product/film-1x1.mp4', 27805321)
('07-outputs/acceptance-01/product/proxy-16x9.mp4', 792613)
('07-outputs/acceptance-01/product/proxy-1x1.mp4', 395391)
('07-outputs/acceptance-01/product/proxy-9x16.mp4', 404013)
('07-outputs/acceptance-01/product/v2/film-16x9.mp4', 73361422)
('07-outputs/acceptance-01/product/v2/film-1x1.mp4', 27805272)
('07-outputs/acceptance-01/product/v2/proxy-16x9.mp4', 793487)
('07-outputs/acceptance-01/product/v2/proxy-1x1.mp4', 395287)
('07-outputs/acceptance-01/product/v2/proxy-9x16.mp4', 405863)
('07-outputs/acceptance-01/product/v2/vertical-9x16.mp4', 27944917)
('07-outputs/acceptance-01/product/vertical-9x16.mp4', 27944899)

exec
/bin/zsh -lc "cat 03-pipelines/_lib/secrets_scan.py
ls 07-outputs/acceptance-01/{stills,product}
python3 -B -c 'import json,pathlib;root=pathlib.Path(\"07-outputs/acceptance-01\");
for f in [*root.glob(\"day01/v*/redactions.json\"),*root.glob(\"day01/v*/judge.json\"),*root.glob(\"day01/v*/qc.json\"),root/\"day01/seeded-tests.json\"]:
 r=json.loads(f.read_text());print(f,list(r)); print({k:str(v)[:260] for k,v in r.items() if any(s in k for s in (\"sensitive\",\"secret\",\"jev\",\"privacy\"))})'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
"""Secret and card patterns (HG3). Used by the manifest writer and the nightly scan.

A hit never carries the matched value: only the kind, the line number and a short masked preview.
"""
from __future__ import annotations

import re
from dataclasses import dataclass

PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("anthropic_key", re.compile(r"sk-ant-[A-Za-z0-9_\-]{20,}")),
    ("openai_key", re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_\-]{32,}")),
    ("github_token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}")),
    ("slack_token", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}")),
    ("aws_access_key", re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b")),
    ("google_api_key", re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b")),
    ("private_key_block", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("bearer_token", re.compile(r"(?i)\bbearer\s+[A-Za-z0-9._\-]{24,}")),
    ("jwt", re.compile(r"\beyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}")),
)
# A card number is not part of a longer number or a decimal: digits glued to a "." or another digit
# (fractional pixel sizes such as 6.8292824074074066) are measurements.
_CARD = re.compile(r"(?<![\d.])\b(?:\d[ -]?){13,19}\b(?![.]?\d)")
# A dotted lowercase identifier ("color.accent", "spacing.4") is a design token name, not a secret.
# Run-log call ids written before the fix were ":call:" plus the 19-digit nanosecond clock, and some of them are
# Luhn-valid by chance. Only this exact shape is allowed (":call:" directly before the whole digit run).
_LEGACY_CALL_ID = re.compile(r"^:call:\d{19}$")
_TOKEN_NAME = re.compile(r"^[a-z][a-z0-9_-]*(?:\.[a-z0-9_-]+)+$")
_ASSIGNED = re.compile(r"""(?i)\b(?:api[_-]?key|secret|token|passw(?:or)?d|passwd)\b["']?\s*[:=]\s*["']([^"'\s]{8,})["']""")
# Loose form used only to redact logs: unquoted values, "Authorization: Bearer x", "password=x".
_LOOSE = re.compile(r"""(?i)\b(api[_-]?key|secret|token|passw(?:or)?d|passwd|authorization)\b(["']?\s*[:=]\s*)(?:bearer\s+)?("[^"]*"|'[^']*'|\S+)""")
_BEARER = re.compile(r"(?i)\b(bearer)\s+[A-Za-z0-9._\-+/=]{8,}")


def _luhn(digits: str) -> bool:
    total, alt = 0, False
    for ch in reversed(digits):
        d = int(ch)
        if alt:
            d *= 2
            if d > 9:
                d -= 9
        total += d
        alt = not alt
    return total % 10 == 0


@dataclass(frozen=True)
class Hit:
    kind: str
    line: int
    preview: str  # masked

    def as_dict(self) -> dict:
        return {"kind": self.kind, "line": self.line, "preview": self.preview}


def _mask(s: str) -> str:
    s = s.strip()
    return (s[:4] + "..." + f"[{len(s)} chars]") if len(s) > 8 else "***"


def scan_text(text: str) -> list[Hit]:
    hits: list[Hit] = []
    for n, line in enumerate(text.splitlines(), 1):
        for kind, pat in PATTERNS:
            for m in pat.finditer(line):
                hits.append(Hit(kind, n, _mask(m.group(0))))
        for m in _ASSIGNED.finditer(line):
            if not _TOKEN_NAME.match(m.group(1)):
                hits.append(Hit("assigned_secret", n, _mask(m.group(0).split(m.group(1))[0] + m.group(1))))
        for m in _CARD.finditer(line):
            digits = re.sub(r"[ -]", "", m.group(0))
            if _LEGACY_CALL_ID.search(line[max(0, m.start() - 6):m.end()]):
                continue                      # a historical run-log call id (nanosecond clock), not a card
            if 13 <= len(digits) <= 19 and _luhn(digits) and len(set(digits)) > 1:
                hits.append(Hit("card_number", n, _mask(digits)))
    return hits


def redact(text: str, *, secrets: list[str] | tuple[str, ...] = (), prompt: str = "") -> str:
    """Remove secret-like text from a string that is about to be logged: known patterns, assigned values
    (quoted or not), bearer tokens, literal secret values, and any line of the prompt echoed back."""
    if not text:
        return text
    for v in secrets:
        if v and len(v) >= 6:
            text = text.replace(v, "[REDACTED]")
    for kind, pat in PATTERNS:
        text = pat.sub(f"[REDACTED:{kind}]", text)
    text = _LOOSE.sub(lambda m: f"{m.group(1)}{m.group(2)}[REDACTED]", text)
    text = _BEARER.sub(r"\1 [REDACTED]", text)
    for m in _CARD.finditer(text):
        digits = re.sub(r"[ -]", "", m.group(0))
        if 13 <= len(digits) <= 19 and _luhn(digits) and len(set(digits)) > 1:
            text = text.replace(m.group(0), "[REDACTED:card]")
    if prompt:
        for ln in {x.strip() for x in prompt.splitlines()}:
            if len(ln) >= 12:
                text = text.replace(ln, "[PROMPT TEXT]")
    return text


def scan_file(path) -> list[Hit]:
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            text = f.read()
    except OSError:
        return []
    return scan_text(text)


SKIP_DIRS = frozenset({".git", "node_modules", ".venv", "__pycache__", ".hyperframes", "assets", "_quarantine"})
SKIP_SUFFIXES = frozenset({".mp4", ".mov", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".wav", ".mp3", ".sqlite",
                           ".bin", ".pdf", ".woff", ".woff2", ".zip", ".gz"})
MAX_BYTES = 2_000_000


def scan_tree(root, *, skip_dirs=SKIP_DIRS) -> list[tuple[str, Hit]]:
    """Scan every text file under `root`. Returns (relative path, Hit). Values are masked."""
    import os
    from pathlib import Path
    base = Path(root)
    out: list[tuple[str, Hit]] = []
    for dirpath, dirnames, filenames in os.walk(base):
        dirnames[:] = [d for d in dirnames if d not in skip_dirs]
        for name in filenames:
            p = Path(dirpath) / name
            if p.suffix.lower() in SKIP_SUFFIXES or p.is_symlink():
                continue
            try:
                if p.stat().st_size > MAX_BYTES:
                    continue
                raw = p.read_bytes()
            except OSError:
                continue
            if b"\x00" in raw[:4096]:
                continue
            for h in scan_text(raw.decode("utf-8", errors="replace")):
                out.append((p.relative_to(base).as_posix(), h))
    return out
07-outputs/acceptance-01/product:
HUMAN-needed.json
capture
claims.md
fidelity.md
film-16x9.mp4
film-1x1.mp4
jev-frames
jev.json
manifest.json
proxy-16x9.mp4
proxy-1x1.mp4
proxy-9x16.mp4
rights.json
scenes.json
v2
vertical-9x16.mp4

07-outputs/acceptance-01/stills:
alt.json
audit.json
build-qc.json
cover-01.png
cover-02.png
cover-03.png
jev.json
manifest.json
readback
rights.json
slide-01.png
slide-02.png
slide-03.png
slide-04.png
slide-05.png
slide-06.png
source
07-outputs/acceptance-01/day01/v1/redactions.json ['dense_frames', 'duration_s', 'excerpts', 'first_pass', 'fps', 'frames', 'frames_expected', 'hits', 'human_tick', 'human_tick_note', 'human_tick_text', 'jev_expected', 'jev_frames', 'jev_note', 'jev_ok', 'jev_p', 'masked_hits', 'masks', 'ocr_frames', 'pending_masks', 'review', 'schema', 'unmasked_hits', 'video', 'video_sha256']
{'jev_expected': '8', 'jev_frames': '8', 'jev_note': '8 frames, highest p(secret) 0.26', 'jev_ok': 'True', 'jev_p': "{'0.0': 0.26, '12.0': 0.09, '15.0': 0.04, '18.0': 0.08, '21.0': 0.06, '3.0': 0.07, '6.0': 0.25, '9.0': 0.07}"}
07-outputs/acceptance-01/day01/v2/redactions.json ['dense_frames', 'duration_s', 'excerpts', 'first_pass', 'fps', 'frames', 'frames_expected', 'hits', 'human_tick', 'human_tick_note', 'human_tick_text', 'jev_expected', 'jev_frames', 'jev_note', 'jev_ok', 'jev_p', 'masked_hits', 'masks', 'ocr_frames', 'pending_masks', 'review', 'schema', 'unmasked_hits', 'video', 'video_sha256']
{'jev_expected': '8', 'jev_frames': '8', 'jev_note': '8 frames, highest p(secret) 0.27', 'jev_ok': 'True', 'jev_p': "{'0.0': 0.25, '12.0': 0.07, '15.0': 0.04, '18.0': 0.1, '21.0': 0.08, '3.0': 0.07, '6.0': 0.27, '9.0': 0.05}"}
07-outputs/acceptance-01/day01/v3/redactions.json ['dense_frames', 'duration_s', 'excerpts', 'first_pass', 'fps', 'frames', 'frames_expected', 'hits', 'human_tick', 'human_tick_note', 'human_tick_text', 'jev_expected', 'jev_frames', 'jev_note', 'jev_ok', 'jev_p', 'masked_hits', 'masks', 'ocr_frames', 'pending_masks', 'review', 'schema', 'unmasked_hits', 'video', 'video_sha256']
{'jev_expected': '8', 'jev_frames': '8', 'jev_note': '8 frames, highest p(secret) 0.29', 'jev_ok': 'True', 'jev_p': "{'0.0': 0.29, '12.0': 0.04, '15.0': 0.14, '18.0': 0.06, '21.0': 0.09, '3.0': 0.08, '6.0': 0.24, '9.0': 0.07}"}
07-outputs/acceptance-01/day01/v1/judge.json ['editor_model', 'jev', 'panel', 'schema', 'status']
{'jev': "{'status': 'not run'}"}
07-outputs/acceptance-01/day01/v2/judge.json ['editor_model', 'jev', 'panel', 'schema', 'status']
{'jev': "{'status': 'not run'}"}
07-outputs/acceptance-01/day01/v3/judge.json ['editor_model', 'jev', 'panel', 'schema', 'status']
{'jev': "{'status': 'not run'}"}
07-outputs/acceptance-01/day01/v1/qc.json ['caption_arrival_frames', 'caption_frames', 'caption_ocr', 'checked_at', 'checks', 'file', 'final_words', 'loudness', 'method', 'needs_person', 'ocr_unconfirmed', 'passed', 'quiet_words', 'required', 'required_passed', 'rules', 'schema', 'seconds', 'sha256', 'tick', 'warnings']
{}
07-outputs/acceptance-01/day01/v2/qc.json ['caption_arrival_frames', 'caption_frames', 'caption_ocr', 'checked_at', 'checks', 'file', 'final_words', 'loudness', 'method', 'needs_person', 'ocr_unconfirmed', 'passed', 'quiet_words', 'required', 'required_passed', 'rules', 'schema', 'seconds', 'sha256', 'tick', 'warnings']
{}
07-outputs/acceptance-01/day01/v3/qc.json ['caption_arrival_frames', 'caption_frames', 'caption_ocr', 'checked_at', 'checks', 'file', 'final_words', 'loudness', 'method', 'needs_person', 'ocr_unconfirmed', 'passed', 'quiet_words', 'required', 'required_passed', 'rules', 'schema', 'seconds', 'sha256', 'tick', 'warnings']
{}
07-outputs/acceptance-01/day01/seeded-tests.json ['all_caught', 'day', 'pack', 'ran_at', 'schema', 'tests']
{}

exec
/bin/zsh -lc 'git --no-optional-locks status -sb --untracked-files=no
git ls-files -- 03-pipelines | wc -l
git log -3 --oneline
ls -la 08-audit/acceptance-01/openmausbot' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
## zab-68-marketing-engine
 M .gitignore
 M README.md
       0
161dc06 docs(ZAB-68): marketing engine research, specs, rubric and worklist
8a472f9 docs: define the ZAB-68 marketing engine and acceptance rubric
eee8793 fix(research): correct ZAB-6 baseline, add Perplexity, isolated lanes, strict citation, real tool runs (#6)
total 64
drwxr-xr-x@ 7 zero-suminc.  staff    224 Nov 19 04:17 .
drwxr-xr-x@ 7 zero-suminc.  staff    224 Nov 19 12:01 ..
drwxr-xr-x@ 3 zero-suminc.  staff     96 Nov 19 04:17 __pycache__
-rwxr-xr-x@ 1 zero-suminc.  staff   2449 Nov 19 04:19 capture-pinned.sh
-rw-r--r--@ 1 zero-suminc.  staff  26463 Nov 19 04:38 capture_pilot.py
drwxr-xr-x@ 8 zero-suminc.  staff    256 Nov 19 03:48 ops
drwxr-xr-x@ 9 zero-suminc.  staff    288 Nov 19 04:40 receipts

exec
/bin/zsh -lc "cat 03-pipelines/_lib/envsafe.py
cat 03-pipelines/_lib/models.py | head -200
python3 -B -c 'import json,collections as c;from pathlib import Path;fs=[Path(\"data/runs.jsonl\"),Path(\"data/_rehearsal/runs.jsonl\")];
for p in fs:
 rs=[json.loads(l) for l in p.read_text().splitlines()]; print(p,len(rs),c.Counter(k for r in rs for k in r)); print([{k:str(v)[:80] for k,v in r.items()} for r in rs[:2]])'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
"""Host policy and the cleaned child environment (HG4). Shared by the model adapter, the version
probes and doctor, so every subprocess the engine starts gets the same sanitised environment.

No import of the rest of the package: this module sits below `models`, `versions` and `doctor`.
"""
from __future__ import annotations

import os
import re
from urllib.parse import urlparse

HOST_DENY: frozenset[str] = frozenset({"api.anthropic.com", "api.openai.com"})
HOST_ALLOW: frozenset[str] = frozenset({
    # subscription CLIs (their own OAuth transport is the subscription lane)
    "claude-cli-oauth", "codex-cli-oauth", "agy-cli", "grok-subscription", "jev-mcp",
    # loopback proxies: Claude 11455, Codex 11456, Gemini 11458; Ollama 11434
    "127.0.0.1:11455", "127.0.0.1:11456", "127.0.0.1:11458", "127.0.0.1:11434",
    "localhost:11455", "localhost:11456", "localhost:11458", "localhost:11434",
    # approved metered lane (billing-lanes.md): DeepSeek
    "api.deepseek.com",
})

_SECRET_NAME = re.compile(r"(API[_-]?KEY|AUTH[_-]?TOKEN|ACCESS[_-]?TOKEN|SECRET|PASSWORD|PASSWD|PRIVATE[_-]?KEY"
                          r"|(?:^|[_-])(?:TOKEN|KEY)(?:[_-]|$)|REFRESH|BEARER|CREDENTIAL)", re.I)
_BILLED_PREFIXES = ("ANTHROPIC_", "OPENAI_")
_BASE_URL_NAME = re.compile(r"(BASE[_-]?URL|API[_-]?URL|ENDPOINT|API[_-]?HOST)$", re.I)
_PROXY_NAME = re.compile(r"^(?:ALL|HTTPS?|FTP|SOCKS\d?|GRPC)_PROXY$", re.I)
_BILLED_KEY_NAMES = ("ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", "OPENAI_API_KEY", "OPENAI_ORG_ID",
                     "OPENAI_ADMIN_KEY")
def is_secret_name(name: str) -> bool:
    return bool(_SECRET_NAME.search(name.upper()))


QUIET_ENV = {"NO_COLOR": "1", "CI": "1", "DO_NOT_TRACK": "1", "HYPERFRAMES_NO_TELEMETRY": "1"}


def normalise_host(h: str) -> str:
    h = h.strip().lower()
    if "://" in h:
        u = urlparse(h)
        h = u.netloc or u.path
    return h.split("/")[0]


def host_problem(h: str) -> str | None:
    """None when the host is allowed, else the reason it is not."""
    n = normalise_host(h)
    bare = n.split(":")[0]
    for d in HOST_DENY:
        if bare == d or bare.endswith("." + d):
            return f"{d} is a billed API host and is denied"
    if n not in HOST_ALLOW:
        return f"{n} is not on the host allow-list"
    return None


def clean_env(parent: dict | None = None, *, keep: tuple[str, ...] = (), extra: dict | None = None) -> tuple[dict, dict]:
    """Return (child_env, env_report). `keep` names variables a lane needs (for example a vendor key
    that is approved for that backend only). Billed Anthropic and OpenAI keys are never kept.

    Removed: every variable whose name looks like a credential, every ANTHROPIC_* / OPENAI_* variable
    except a base URL that points at an allow-listed host, any other base-URL variable that points at
    a host that is not allow-listed, and any HTTP(S)/ALL/SOCKS proxy variable whose target is not
    allow-listed (an inherited proxy could carry the traffic anywhere). `report["endpoint_hosts"]` lists
    the base-URL hosts that survived, so the run row records the resolved endpoint."""
    parent = dict(os.environ if parent is None else parent)
    child: dict[str, str] = {}
    stripped = 0
    endpoints: list[str] = []
    parent_billed = any(parent.get(n) for n in _BILLED_KEY_NAMES)
    for name, val in parent.items():
        up = name.upper()
        if up in keep and up not in _BILLED_KEY_NAMES:
            child[name] = val
            continue
        if _SECRET_NAME.search(up) or up.startswith(_BILLED_PREFIXES) and not _BASE_URL_NAME.search(up):
            stripped += 1
            continue
        if (_BASE_URL_NAME.search(up) or _PROXY_NAME.match(up)) and val:
            if host_problem(val) is not None:
                stripped += 1
                continue
            if _BASE_URL_NAME.search(up):
                endpoints.append(normalise_host(val))
        child[name] = val
    child.setdefault("NO_COLOR", "1")
    for k, v in (extra or {}).items():
        child[k] = v
    billed_present = any(child.get(n) for n in _BILLED_KEY_NAMES)
    report = {"billed_keys_present": billed_present, "parent_had_billed_key": parent_billed,
              "stripped_count": stripped, "kept_vendor_keys": sorted(k for k in keep if k in child),
              "endpoint_hosts": sorted(set(endpoints))}
    return child, report


def tool_env(parent: dict | None = None) -> dict:
    """Environment for a non-model tool subprocess (version probes, ffmpeg, hyperframes render):
    the same sanitiser, no vendor keys kept, quiet flags added."""
    env, _ = clean_env(parent, extra=QUIET_ENV)
    return env
"""The one model adapter (SPEC 6, HG4).

Rules this module enforces
  * Models are reached only through subscription CLIs or approved lanes: `claude -p`, `codex exec`,
    `agy -p`, `grok-subscription -p`, `codex-deepseek exec`, and the Jev MCP tool (logged here with
    `record_external_call`). No HTTP client lives here.
  * A host allow-list with a deny list that wins. `api.anthropic.com` and `api.openai.com` are denied.
  * Banned model ids never run and never appear in a manifest: fable-5-1, deepseek-v4-pro, gpt-6-terra.
  * The child environment is cleaned: every API key, auth token, secret and password variable is
    removed (billed Anthropic and OpenAI keys above all), and a base-URL variable that points at a
    denied host is removed. The run row carries `env_report` (booleans and counts, never values).
  * The prompt goes to the child on stdin. The run row stores its SHA-256 and length, never the text.
  * `extra_args` is an allow-list per backend (flags and values). Transport and provider overrides
    (`-c`, `--config`, `--base-url`, `--profile`, ...) are refused. The Codex config file is read and the
    active provider's endpoint must be allow-listed. Inherited proxy variables are stripped.
  * A metered backend (DeepSeek) runs only after `budget.record` has reserved the spend.
  * Child stderr is redacted (secret patterns, assigned secrets, secret values, echoed prompt text)
    before it reaches a run row.
  * `extra_args` is an allow-list per backend (flags and values). Transport and provider overrides
    (`-c`, `--config`, `--base-url`, `--profile`, ...) are refused. The Codex config file is read and the
    active provider's endpoint must be allow-listed. Inherited proxy variables are stripped.
  * A metered backend (DeepSeek) runs only after `budget.record` has reserved the spend.
  * Child stderr is redacted (secret patterns, assigned secrets, env secret values, echoed prompt text)
    before it reaches a run row.
  * Every call writes a `model_call` row to data/runs.jsonl with `hosts`, `models` and `env_report`.
"""
from __future__ import annotations

import hashlib
import shutil
import subprocess
import time
from dataclasses import dataclass, field
from typing import Callable

from . import envsafe, runlog, secrets_scan
from .data import Store, default_store

BANNED_MODELS: tuple[str, ...] = ("fable-5-1", "deepseek-v4-pro", "gpt-6-terra")

# Hosts, the deny list and the environment sanitiser live in envsafe so version probes and doctor
# share them. Re-exported here: `models.host_problem` and `models.clean_env` stay the public names.
HOST_DENY = envsafe.HOST_DENY
HOST_ALLOW = envsafe.HOST_ALLOW
METERED_HOSTS: frozenset[str] = frozenset({"api.deepseek.com"})
normalise_host = envsafe.normalise_host
host_problem = envsafe.host_problem
clean_env = envsafe.clean_env

# Step-down on failure (AGENTS.md): Fable 5.2 -> Opus 5.5 -> Sonnet 5.5 -> Haiku 5.5.
STEP_DOWN: dict[str, str] = {
    "claude-fable-5-2": "claude-opus-5-5",
    "claude-opus-5-5": "claude-sonnet-5-5",
    "claude-sonnet-5-5": "claude-haiku-5-5",
}


class ModelPolicyError(RuntimeError):
    """A call was refused by policy (banned model, denied host, unapproved argument, no spend reservation)."""


def banned(model: str | None) -> bool:
    return bool(model) and any(b in str(model) for b in BANNED_MODELS)


def assert_host_ok(h: str) -> None:
    why = host_problem(h)
    if why:
        raise ModelPolicyError(why)


def assert_model_ok(model: str | None) -> None:
    if banned(model):
        raise ModelPolicyError(f"model id {model!r} is banned (SPEC 6)")


# ---- backends ---------------------------------------------------------------------------------
# Allowed extra flags per backend: flag -> (number of values, allowed values or None for any value).
# Anything else (and every transport or provider override) is refused.
FLAGS_NONE: dict = {}
FLAGS_CLAUDE = {"--max-turns": (1, None), "--append-system-prompt": (1, None), "--disallowedTools": (1, None)}
FLAGS_CODEX = {"--sandbox": (1, frozenset({"read-only"})), "--json": (0, None)}

DENIED_FLAG_HINTS = ("-c", "--config", "--profile", "--base-url", "--api-base", "--endpoint", "--provider",
                     "--oss", "--local-provider", "--proxy", "--host", "--url")


@dataclass(frozen=True)
class Backend:
    name: str
    exe: str
    host: str
    default_model: str
    build: Callable[[str, list[str]], list[str]]    # (model, extra_args) -> argv (prompt goes on stdin)
    keep_env: tuple[str, ...] = ()
    note: str = ""
    metered: bool = False                            # needs a spend reservation before it runs
    flags: dict = field(default_factory=dict)        # allowed extra flags
    codex_config: bool = False                       # the Codex config file selects the endpoint


def check_extra_args(be: Backend, extra: list[str]) -> list[str]:
    """Validate `extra_args` against the backend's allow-list. Returns the arguments unchanged."""
    out: list[str] = []
    i = 0
    while i < len(extra):
        a = extra[i]
        if not isinstance(a, str):
            raise ModelPolicyError("extra_args must be strings")
        if any(d in a for d in HOST_DENY) or banned(a):
            raise ModelPolicyError(f"argument {a!r} names a denied host or banned model")
        if not a.startswith("-"):
            raise ModelPolicyError(f"argument {a!r} is not a flag the {be.name} backend allows")
        name = a.split("=", 1)[0]
        spec = be.flags.get(name)
        if spec is None or "=" in a:
            hint = " (a transport or provider override)" if name in DENIED_FLAG_HINTS else ""
            raise ModelPolicyError(f"flag {a!r} is not on the {be.name} allow-list{hint}; allowed: {sorted(be.flags)}")
        n, allowed = spec
        vals = extra[i + 1:i + 1 + n]
        if len(vals) != n:
            raise ModelPolicyError(f"flag {name} needs {n} value(s)")
        for v in vals:
            if not isinstance(v, str):
                raise ModelPolicyError(f"value {v!r} for {name} is not allowed")
            if allowed is not None and v not in allowed:
                raise ModelPolicyError(f"value {v!r} for {name} is not one of {sorted(allowed)}")
            if any(d in v for d in HOST_DENY) or banned(v):
                raise ModelPolicyError(f"argument {v!r} names a denied host or banned model")
        out.extend([a, *vals])
        i += 1 + n
    return out


def codex_endpoint_problem(child_env: dict) -> tuple[str | None, list[str]]:
    """Read the Codex config the child will use and audit the endpoint it resolves to.
    Returns (problem or None, endpoint hosts). Built-in OpenAI via ChatGPT OAuth has no base_url and
    passes; a selected provider with a base_url must be allow-listed. Config keys that move the
    ChatGPT or OpenAI base URL are checked too."""
    import tomllib
    from pathlib import Path
    home = Path(child_env.get("CODEX_HOME") or Path.home() / ".codex")
    cfg_path = home / "config.toml"
    if not cfg_path.is_file():
        return None, []
    try:
        cfg = tomllib.loads(cfg_path.read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError) as exc:
        return f"cannot audit {cfg_path.name}: {type(exc).__name__}", []
    hosts: list[str] = []
    for key in ("openai_base_url", "chatgpt_base_url"):
        v = cfg.get(key)
        if isinstance(v, str) and v:
            why = host_problem(v)
            if why:
                return f"{key} in the Codex config: {why}", hosts
            hosts.append(normalise_host(v))
    prof = cfg.get("profile")
    provider = cfg.get("model_provider")
    if isinstance(prof, str) and isinstance(cfg.get("profiles", {}).get(prof), dict):
        provider = cfg["profiles"][prof].get("model_provider", provider)
    if isinstance(provider, str) and provider != "openai":
        prov = cfg.get("model_providers", {}).get(provider)
        if not isinstance(prov, dict) or not prov.get("base_url"):
            return f"Codex config selects provider {provider!r} that has no auditable base_url", hosts
        why = host_problem(prov["base_url"])
        if why:
            return f"Codex provider {provider!r}: {why}", hosts
        hosts.append(normalise_host(prov["base_url"]))
    return None, hosts


def _claude(model: str, extra: list[str]) -> list[str]:
    return ["claude", "-p", "--model", model, "--output-format", "text", "--no-session-persistence", *extra]


def _codex(model: str, extra: list[str]) -> list[str]:
    return ["codex", "exec", "--skip-git-repo-check", "--ephemeral", "-m", model, *extra, "-"]


def _agy(model: str, extra: list[str]) -> list[str]:
    return ["agy", "-p", "--model", model, *extra]


def _grok(model: str, extra: list[str]) -> list[str]:
    return ["grok-subscription", "-p", *extra]


def _deepseek(model: str, extra: list[str]) -> list[str]:
    return ["codex-deepseek", "exec", "-m", model, *extra, "-"]


BACKENDS: dict[str, Backend] = {
    "claude": Backend("claude", "claude", "claude-cli-oauth", "claude-sonnet-5-5", _claude,
                      keep_env=("CLAUDE_CODE_OAUTH_TOKEN",), note="Max OAuth subscription", flags=FLAGS_CLAUDE),
    "codex": Backend("codex", "codex", "codex-cli-oauth", "gpt-6.1-sol", _codex,
                     note="ChatGPT/Codex OAuth; stdin is the prompt, never a bare terminal",
                     flags=FLAGS_CODEX, codex_config=True),
    "agy": Backend("agy", "agy", "agy-cli", "gemini-4-carbon-high", _agy, note="Antigravity subscription",
                   flags=FLAGS_NONE),
data/runs.jsonl 3420 Counter({'created_at': 3420, 'event': 3420, 'id': 3420, 'idempotency_key': 3420, 'pipeline': 3420, 'rights_note': 3420, 'run_id': 3420, 'source_url': 3420, 'started_at': 3420, 'status': 3420, 'step': 3420, 'data': 1677, 'env_report': 1582, 'hosts': 1582, 'models': 1582, 'duration_s': 1497, 'exit_code': 951, 'finished_at': 933, 'error': 203, 'slot_date': 95, 'log_path': 29})
[{'created_at': '2026-11-19T10:46:37.955Z', 'event': 'start', 'id': 'run_a0807069d09f5e9d8918', 'idempotency_key': 'adapter-20261119T104637Z-768312:cli:start', 'pipeline': 'adapter', 'rights_note': 'internal record; no third-party material', 'run_id': 'adapter-20261119T104637Z-768312', 'source_url': 'internal:engine', 'started_at': '2026-11-19T10:46:37.955Z', 'status': 'started', 'step': 'cli'}, {'created_at': '2026-11-19T10:46:43.010Z', 'data': "{'backend': 'claude', 'output_chars': 6, 'output_sha256': '3dfa3fb239f56c778a1e9", 'duration_s': '5.055', 'env_report': "{'billed_keys_present': False, 'kept_vendor_keys': [], 'parent_had_billed_key': ", 'event': 'model_call', 'exit_code': '0', 'hosts': "['claude-cli-oauth']", 'id': 'run_5ac3d7b19f462135377e', 'idempotency_key': 'adapter-20261119T104637Z-768312:cli:call:1795085203010366000', 'models': "['claude-haiku-5-5']", 'pipeline': 'adapter', 'rights_note': 'internal record; no third-party material', 'run_id': 'adapter-20261119T104637Z-768312', 'source_url': 'internal:engine', 'started_at': '2026-11-19T10:46:37.955Z', 'status': 'ok', 'step': 'cli'}]
data/_rehearsal/runs.jsonl 469 Counter({'created_at': 469, 'event': 469, 'id': 469, 'idempotency_key': 469, 'pipeline': 469, 'rehearsal': 469, 'rights_note': 469, 'run_id': 469, 'source_url': 469, 'started_at': 469, 'status': 469, 'step': 469, 'data': 397, 'env_report': 397, 'hosts': 397, 'models': 397, 'duration_s': 60, 'finished_at': 36, 'exit_code': 25, 'error': 3})
[{'created_at': '2026-11-19T11:20:39.502Z', 'event': 'start', 'id': 'run_22526a90594051687ada', 'idempotency_key': 'intel-20261119T112039Z-fb1fa2:run:start', 'pipeline': 'intel', 'rehearsal': 'True', 'rights_note': 'internal record; no third-party material', 'run_id': 'intel-20261119T112039Z-fb1fa2', 'source_url': 'internal:engine', 'started_at': '2026-11-19T11:20:39.502Z', 'status': 'started', 'step': 'run'}, {'created_at': '2026-11-19T11:21:17.568Z', 'duration_s': '38.066', 'event': 'end', 'finished_at': '2026-11-19T11:21:17.568Z', 'id': 'run_2fc670540227058aa60c', 'idempotency_key': 'intel-20261119T112039Z-fb1fa2:run:end', 'pipeline': 'intel', 'rehearsal': 'True', 'rights_note': 'internal record; no third-party material', 'run_id': 'intel-20261119T112039Z-fb1fa2', 'source_url': 'internal:engine', 'started_at': '2026-11-19T11:20:39.502Z', 'status': 'ok', 'step': 'run'}]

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
/bin/zsh -lc 'cat data/audit.jsonl
cat 03-pipelines/gate/ledger.py | head -155' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{"action": "spend.decision", "actor": "gate", "created_at": "2026-11-19T11:59:03.248Z", "detail": {"allowed": true, "amount": 22.5, "duplicate": false, "executed": false, "needs_approval": false, "reasons": [], "unit": "credits"}, "hash": "dffed8e6bfdb8e15c461a22a2f193199ca0e9723c8924974ab73c780e8dc9d43", "id": "aud_18e9706dc55f4678b27d17", "prev_hash": "0000000000000000000000000000000000000000000000000000000000000000", "rights_note": "internal record; no third-party material", "source_url": "internal:engine", "subject": "higgsfield"}
{"action": "spend.receipt", "actor": "gate", "created_at": "2026-11-19T12:02:08.081Z", "detail": {"amount": 22.5, "approval_id": null, "spend_id": "spn_238634860ee31427ecc4", "unit": "credits", "vendor": "higgsfield", "within_caps": true}, "hash": "5311b56975c9993ecb60f868a68d2aa84ca9a25af9e6f641cb98d1147a8cf600", "id": "aud_aef0ac877b251b990fb0", "idempotency_key": "receipt:spend:spn_238634860ee31427ecc4", "prev_hash": "dffed8e6bfdb8e15c461a22a2f193199ca0e9723c8924974ab73c780e8dc9d43", "rights_note": "internal record; no third-party material", "source_url": "internal:engine", "subject": "spn_238634860ee31427ecc4"}
{"action": "spend.decision", "actor": "gate", "created_at": "2026-11-19T12:02:08.082Z", "detail": {"allowed": true, "amount": 22.5, "duplicate": false, "executed": true, "needs_approval": false, "reasons": [], "unit": "credits"}, "hash": "8d3da1445483a65993af9e89c72fd33f4f00b69ad794d2d7f9fbb3a4402fedc9", "id": "aud_18e97098ce4a6418721457", "prev_hash": "5311b56975c9993ecb60f868a68d2aa84ca9a25af9e6f641cb98d1147a8cf600", "rights_note": "internal record; no third-party material", "source_url": "internal:engine", "subject": "higgsfield"}
{"action": "gate.decision", "actor": "gate", "created_at": "2026-11-19T15:22:36.693Z", "detail": {"action": "spend", "allowed": false, "approval_id": null, "approver": null, "at": "2026-11-19T15:22:36Z", "consumed": false, "digest": "b4003acf42159b76c998d39cef902ff44460f66cea74a456531701c1c1a89ca8", "dry_run": true, "reasons": ["this request is not registered: run `engine gate register` and get an approval", "no person has approved b4003acf4215"]}, "hash": "0fa8cc2b9c692a92741bbe98c223aa36f4868e98234f736c73a570bb0df03493", "id": "aud_18e97b896f65aa38041a6f", "prev_hash": "8d3da1445483a65993af9e89c72fd33f4f00b69ad794d2d7f9fbb3a4402fedc9", "rights_note": "internal record; no third-party material", "source_url": "internal:engine", "subject": "b4003acf4215"}
{"action": "spend.decision", "actor": "gate", "created_at": "2026-11-19T15:22:36.693Z", "detail": {"allowed": false, "amount": 0.4, "duplicate": false, "executed": false, "needs_approval": true, "reasons": ["this spend is above the no-approval limit; approved_ref is required", "this request is not registered: run `engine gate register` and get an approval", "no person has approved b4003acf4215"], "unit": "usd"}, "hash": "4c561a9d83955087f2c173a0e0094fa500d4f1922f70ee549cdf489dbd558304", "id": "aud_18e97b896f696f1042ef80", "prev_hash": "0fa8cc2b9c692a92741bbe98c223aa36f4868e98234f736c73a570bb0df03493", "rights_note": "internal record; no third-party material", "source_url": "internal:engine", "subject": "deepseek"}
{"action": "gate.decision", "actor": "gate", "created_at": "2026-11-19T15:57:41.236Z", "detail": {"action": "spend", "allowed": false, "approval_id": null, "approver": null, "at": "2026-11-19T15:57:41Z", "consumed": false, "digest": "a671028f1b2ce46f29d0e993ff90db75d821dd5f9c8cfa809b4b4ed8a4dcd47c", "dry_run": true, "reasons": ["this request is not registered: run `engine gate register` and get an approval", "no person has approved a671028f1b2c"]}, "hash": "a682c3a40213a98857c9cae09804bb8d1fec5d265271de592a47d1f64d43eb01", "id": "aud_18e97d736ff4bef81dd272", "prev_hash": "4c561a9d83955087f2c173a0e0094fa500d4f1922f70ee549cdf489dbd558304", "rights_note": "internal record; no third-party material", "source_url": "internal:engine", "subject": "a671028f1b2c"}
{"action": "spend.decision", "actor": "gate", "created_at": "2026-11-19T15:57:41.237Z", "detail": {"allowed": false, "amount": 0.4, "duplicate": false, "executed": false, "needs_approval": true, "reasons": ["this spend is above the no-approval limit; approved_ref is required", "this request is not registered: run `engine gate register` and get an approval", "no person has approved a671028f1b2c"], "unit": "usd"}, "hash": "4ade5f7926822d71f8b959367ed3e20f240d7d17e19217760ae08d2dce892ce1", "id": "aud_18e97d736ff84168aa514a", "prev_hash": "a682c3a40213a98857c9cae09804bb8d1fec5d265271de592a47d1f64d43eb01", "rights_note": "internal record; no third-party material", "source_url": "internal:engine", "subject": "deepseek"}
"""Requests, decisions and the audit chain (SPEC 4.2 rules 3, 5, 6).

Storage is the engine's own JSONL tables: `approvals` for decisions and `audit` (the hash chain) for
everything else. A request is registered as an `audit` row (`request.registered`) that holds the full
envelope, so the audit chain is also the registry of what people were asked to approve.

Approval rows are append-only. A change of state (consumed, revoked, void) appends a superseding row, so
the first valid use wins: `consume` runs under the store's one writer lock and writes with an idempotency
key, so two processes cannot both consume one approval.

Audit action names written here
  request.registered, request.superseded, card.posted,
  approval.recorded, approval.refused, approval.revoked, approval.voided, approval.consumed,
  gate.decision, handoff.started, handoff.receipt, send.started, send.receipt,
  spend.started, spend.receipt
"""
from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import Any

from _lib.data import Store, utc_now
from _lib.hashing import sha256_bytes

from . import envelope as env_mod
from . import identity

RIGHTS_NOTE = "gate record; no third-party material"
INTERNAL = "internal:gate"


def _ts(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def now_utc() -> datetime:
    return datetime.now(timezone.utc)


# ---- audit -------------------------------------------------------------------------------------
def audit(store: Store, action: str, actor: str, subject: str | None, detail: dict | None = None, *,
          rehearsal: bool = False, key: str | None = None) -> dict:
    row = {"action": action, "actor": actor, "subject": subject, "detail": detail or {}}
    return store.append("audit", row, rehearsal=rehearsal, idempotency_key=key).row


def audit_rows(store: Store, rehearsal: bool, action: str | None = None) -> list[dict]:
    rows = store.read("audit", rehearsal=rehearsal)
    return [r for r in rows if action is None or r["action"] == action]


# ---- registry ----------------------------------------------------------------------------------
def latest_registration(store: Store, target_ref: str, rehearsal: bool) -> dict | None:
    last = None
    for r in audit_rows(store, rehearsal, "request.registered"):
        if r["detail"].get("target_ref") == target_ref:
            last = r
    return last


def registration_for_digest(store: Store, digest: str, rehearsal: bool) -> dict | None:
    hit = None
    for r in audit_rows(store, rehearsal, "request.registered"):
        if r["detail"].get("digest") == digest:
            hit = r
    return hit


def open_requests_by_prefix(store: Store, prefix: str, rehearsal: bool) -> list[dict]:
    """Registrations whose digest starts with the prefix, one per digest."""
    seen: dict[str, dict] = {}
    for r in audit_rows(store, rehearsal, "request.registered"):
        d = r["detail"]["digest"]
        if d.startswith(prefix):
            seen[d] = r
    return list(seen.values())


def card_for(store: Store, digest: str, rehearsal: bool) -> dict | None:
    card = None
    for r in audit_rows(store, rehearsal, "card.posted"):
        if r["detail"].get("digest") == digest:
            card = r["detail"]
    return card


def register(store: Store, envelope: dict, *, actor: str = "gate", rehearsal: bool = False) -> tuple[dict, bool]:
    """Record that people are asked to approve this envelope. Returns (registration row, newly written).

    A different digest for the same target supersedes the old one: outstanding approvals of the old
    digest are voided in the same step (SPEC 4.2: a changed byte expires outstanding decisions)."""
    d = env_mod.digest(envelope)
    with store.writer_lock():
        prev = latest_registration(store, envelope["target_ref"], rehearsal)
        if prev is not None and prev["detail"]["digest"] == d:
            return prev, False
        superseded = None
        if prev is not None:
            superseded = prev["detail"]["digest"]
            voided = void_approvals(store, superseded, reason=f"target {envelope['target_ref']} re-registered as {env_mod.short(d)}",
                                    rehearsal=rehearsal)
            audit(store, "request.superseded", actor, env_mod.short(superseded),
                  {"old_digest": superseded, "new_digest": d, "target_ref": envelope["target_ref"],
                   "changed": env_mod.changed_fields(prev["detail"]["envelope"], envelope), "voided": voided},
                  rehearsal=rehearsal)
        row = audit(store, "request.registered", actor, env_mod.short(d),
                    {"digest": d, "short": env_mod.short(d), "target_ref": envelope["target_ref"],
                     "gate": envelope["gate"], "action": envelope["action"], "envelope": envelope,
                     "supersedes_digest": superseded}, rehearsal=rehearsal)
        return row, True


def record_card(store: Store, digest: str, *, carrier: str, channel: str, ts: str, rehearsal: bool = False) -> dict:
    """The review card that humans reply to. One card per digest; a second card for another digest on the same
    thread is refused."""
    with store.writer_lock():
        for r in audit_rows(store, rehearsal, "card.posted"):
            c = r["detail"]
            if c["carrier"] == carrier and c["channel"] == channel and c["ts"] == ts and c["digest"] != digest:
                raise ValueError("this card thread already belongs to another digest")
        return audit(store, "card.posted", "gate", env_mod.short(digest),
                     {"digest": digest, "carrier": carrier, "channel": channel, "ts": ts}, rehearsal=rehearsal)


# ---- approvals ---------------------------------------------------------------------------------
def approval_rows(store: Store, rehearsal: bool) -> list[dict]:
    return store.read("approvals", rehearsal=rehearsal)


def current_approvals(store: Store, rehearsal: bool) -> list[dict]:
    return store.current("approvals", rehearsal=rehearsal)


def root_id(rows_by_id: dict[str, dict], row: dict) -> str:
    seen = set()
    while row.get("supersedes") and row["supersedes"] in rows_by_id and row["id"] not in seen:
        seen.add(row["id"])
        row = rows_by_id[row["supersedes"]]
    return row["id"]


def approvals_for_digest(store: Store, digest: str, rehearsal: bool) -> list[dict]:
    return [r for r in current_approvals(store, rehearsal) if r["digest"] == digest and r["decision"] == "approve"]


def has_audit_record(store: Store, apr_root: str, rehearsal: bool) -> bool:
    return any(r["detail"].get("approval_id") == apr_root for r in audit_rows(store, rehearsal, "approval.recorded"))


def _set_status(store: Store, row: dict, status: str, audit_action: str, why: str, *, rehearsal: bool,
                extra: dict | None = None) -> dict:
    changes = {"status": status}
    if extra:
        changes.update(extra)
    res = store.correct("approvals", row["id"], changes, rehearsal=rehearsal,

exec
/bin/zsh -lc "rg -n 'def test_|def setUp|class GateCase' 08-audit/gate-tests/b{2,4,5}/*.py 08-audit/gate-tests/gatelib.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
08-audit/gate-tests/b5/test_b5_spend.py:29:    def test_dollars_without_approval_are_refused(self):
08-audit/gate-tests/b5/test_b5_spend.py:36:    def test_over_the_monthly_cap_is_refused_even_with_an_approval(self):
08-audit/gate-tests/b5/test_b5_spend.py:46:    def test_the_cap_counts_what_is_already_spent(self):
08-audit/gate-tests/b5/test_b5_spend.py:55:    def test_dollars_with_a_devin_approval_pass_once(self):
08-audit/gate-tests/b5/test_b5_spend.py:67:    def test_an_alex_approval_does_not_pass_a_spend(self):
08-audit/gate-tests/b5/test_b5_spend.py:74:    def test_an_approval_for_a_smaller_amount_does_not_cover_a_bigger_one(self):
08-audit/gate-tests/b5/test_b5_spend.py:80:    def test_changing_the_amount_changes_the_digest(self):
08-audit/gate-tests/b5/test_b5_spend.py:86:    def test_unknown_vendor_is_refused_even_with_an_approval(self):
08-audit/gate-tests/b5/test_b5_spend.py:93:    def test_wrong_unit_for_a_vendor_is_refused(self):
08-audit/gate-tests/b5/test_b5_spend.py:100:    def test_negative_or_non_numeric_amounts_are_refused(self):
08-audit/gate-tests/b5/test_b5_spend.py:107:    def test_credits_inside_the_caps_pass_without_a_person(self):
08-audit/gate-tests/b5/test_b5_spend.py:115:    def test_credits_need_a_cost_probe_and_a_package(self):
08-audit/gate-tests/b5/test_b5_spend.py:124:    def test_package_cap_is_150_and_no_approval_raises_it(self):
08-audit/gate-tests/b5/test_b5_spend.py:135:    def test_weekly_cap_is_300(self):
08-audit/gate-tests/b5/test_b5_spend.py:143:    def test_dry_run_is_the_default_and_writes_nothing(self):
08-audit/gate-tests/b5/test_b5_spend.py:150:    def test_the_spend_sink_count_equals_the_ledger_rows(self):
08-audit/gate-tests/b5/test_b5_spend.py:158:    def test_every_spend_decision_is_audited(self):
08-audit/gate-tests/b5/test_b5_spend.py:165:    def test_a_spend_cannot_be_written_around_the_gate_without_the_budget_check(self):
08-audit/gate-tests/gatelib.py:34:class GateCase(unittest.TestCase):
08-audit/gate-tests/gatelib.py:37:    def setUp(self) -> None:
08-audit/gate-tests/b4/test_b4_concurrency.py:32:    def test_eight_concurrent_handoffs_give_exactly_one_receipt(self):
08-audit/gate-tests/b4/test_b4_concurrency.py:45:    def test_the_audit_chain_and_cross_check_hold_after_the_race(self):
08-audit/gate-tests/b4/test_b4_concurrency.py:52:    def test_two_approvals_allow_at_most_two_receipts(self):
08-audit/gate-tests/b4/test_b4_concurrency.py:61:    def test_concurrent_sends_give_exactly_one_receipt(self):
08-audit/gate-tests/b4/test_b4_concurrency.py:68:    def test_a_replayed_receipt_key_does_not_add_a_second_sink_write(self):
08-audit/gate-tests/b5/test_b5_audit_chain.py:37:    def test_an_untouched_chain_verifies_through_the_cli(self):
08-audit/gate-tests/b5/test_b5_audit_chain.py:47:    def test_a_planted_edit_breaks_verify_and_names_the_row(self):
08-audit/gate-tests/b5/test_b5_audit_chain.py:64:    def test_a_deleted_middle_row_is_named(self):
08-audit/gate-tests/b5/test_b5_audit_chain.py:80:    def test_swapped_rows_are_named(self):
08-audit/gate-tests/b5/test_b5_audit_chain.py:89:    def test_an_edit_that_recomputes_the_hash_still_breaks_the_next_link(self):
08-audit/gate-tests/b5/test_b5_audit_chain.py:100:    def test_an_unterminated_or_garbage_line_fails(self):
08-audit/gate-tests/b5/test_b5_audit_chain.py:107:    def test_every_allow_and_refusal_is_a_decision_row(self):
08-audit/gate-tests/b5/test_b5_audit_chain.py:128:    def test_refused_replies_are_audited_with_the_reason(self):
08-audit/gate-tests/b5/test_b5_audit_chain.py:138:    def test_a_clean_flow_has_no_cross_check_problems(self):
08-audit/gate-tests/b5/test_b5_audit_chain.py:143:    def test_a_receipt_without_a_consumed_approval_is_named(self):
08-audit/gate-tests/b5/test_b5_audit_chain.py:150:    def test_a_second_receipt_for_one_approval_is_named(self):
08-audit/gate-tests/b5/test_b5_audit_chain.py:159:    def test_the_registry_row_is_covered_by_the_chain(self):
08-audit/gate-tests/b5/test_b5_audit_chain.py:170:    def test_tail_truncation_is_the_documented_residual_risk(self):
08-audit/gate-tests/b4/test_b4_lifecycle.py:15:    def test_default_ttl_is_72_hours(self):
08-audit/gate-tests/b4/test_b4_lifecycle.py:21:    def test_valid_at_71_hours_and_refused_at_73(self):
08-audit/gate-tests/b4/test_b4_lifecycle.py:29:    def test_an_expired_approval_writes_nothing(self):
08-audit/gate-tests/b4/test_b4_lifecycle.py:36:    def test_ttl_never_passes_168_hours_whatever_people_json_says(self):
08-audit/gate-tests/b4/test_b4_lifecycle.py:44:    def test_approval_never_outlives_the_window(self):
08-audit/gate-tests/b4/test_b4_lifecycle.py:49:    def test_window_not_yet_open_and_already_closed_are_refused(self):
08-audit/gate-tests/b4/test_b4_lifecycle.py:60:    def test_second_use_of_one_approval_is_refused(self):
08-audit/gate-tests/b4/test_b4_lifecycle.py:72:    def test_a_second_approval_buys_exactly_one_more_use(self):
08-audit/gate-tests/b4/test_b4_lifecycle.py:81:    def test_two_approvals_are_not_consumed_together(self):
08-audit/gate-tests/b4/test_b4_lifecycle.py:90:    def test_consuming_in_a_dry_run_is_impossible(self):
08-audit/gate-tests/b4/test_b4_lifecycle.py:98:    def test_revoked_before_use_is_refused(self):
08-audit/gate-tests/b4/test_b4_lifecycle.py:109:    def test_revoke_by_someone_who_may_not_decide_is_refused(self):
08-audit/gate-tests/b4/test_b4_lifecycle.py:115:    def test_revoke_after_use_is_refused_and_changes_nothing(self):
08-audit/gate-tests/b4/test_b4_lifecycle.py:124:    def test_revoke_with_nothing_to_revoke_is_refused(self):
08-audit/gate-tests/b4/test_b4_lifecycle.py:131:    def test_a_later_approve_does_not_resurrect_a_revoked_one_but_creates_a_new_one(self):
08-audit/gate-tests/b4/test_b4_lifecycle.py:140:    def test_wrong_destination_is_refused(self):
08-audit/gate-tests/b4/test_b4_lifecycle.py:146:    def test_wrong_destination_through_the_action_writes_nothing(self):
08-audit/gate-tests/b4/test_b4_lifecycle.py:154:    def test_an_approval_row_for_another_destination_is_refused(self):
08-audit/gate-tests/b4/test_b4_lifecycle.py:165:    def test_gate_mismatch_post_approval_cannot_send(self):
08-audit/gate-tests/b4/test_b4_lifecycle.py:174:    def test_action_gate_mismatch_is_refused(self):
08-audit/gate-tests/b2/test_b2_digest_binding.py:12:    def test_digest_is_64_hex_stored_and_12_shown(self):
08-audit/gate-tests/b2/test_b2_digest_binding.py:22:    def test_digest_ignores_key_order_and_file_order(self):
08-audit/gate-tests/b2/test_b2_digest_binding.py:30:    def test_digest_is_computed_from_file_bytes_not_names(self):
08-audit/gate-tests/b2/test_b2_digest_binding.py:38:    def test_a_typed_digest_is_never_trusted(self):
08-audit/gate-tests/b2/test_b2_digest_binding.py:64:    def test_each_changed_value_is_refused_and_writes_nothing(self):
08-audit/gate-tests/b2/test_b2_digest_binding.py:82:    def test_changed_media_byte_is_refused(self):
08-audit/gate-tests/b2/test_b2_digest_binding.py:94:    def test_swapped_cover_is_refused(self):
08-audit/gate-tests/b2/test_b2_digest_binding.py:101:    def test_extra_file_is_refused(self):
08-audit/gate-tests/b2/test_b2_digest_binding.py:110:    def test_changed_recipient_voids_a_send_approval(self):
08-audit/gate-tests/b2/test_b2_digest_binding.py:120:    def test_fewer_recipients_also_voids(self):
08-audit/gate-tests/b2/test_b2_digest_binding.py:127:    def test_commitment_change_voids_a_send_approval(self):
08-audit/gate-tests/b2/test_b2_digest_binding.py:135:    def test_registering_v2_voids_the_v1_approval(self):
08-audit/gate-tests/b2/test_b2_digest_binding.py:149:    def test_v1_approval_does_not_authorize_v2(self):
08-audit/gate-tests/b2/test_b2_digest_binding.py:160:    def test_v1_short_in_the_v2_thread_is_refused(self):
08-audit/gate-tests/b2/test_b2_digest_binding.py:168:    def test_v1_short_in_its_own_thread_after_v2_is_refused(self):
08-audit/gate-tests/b2/test_b2_digest_binding.py:177:    def test_v2_short_in_the_v1_thread_is_refused(self):
08-audit/gate-tests/b2/test_b2_digest_binding.py:185:    def test_going_back_to_v1_bytes_needs_a_fresh_approval(self):
08-audit/gate-tests/b2/test_b2_digest_binding.py:194:    def test_reject_voids_every_approval_of_that_digest(self):

exec
/bin/zsh -lc "jq -cs '[.[] | select((.rubric // []) | index(\"B3\")) | {id,kind,state}]' 08-audit/acceptance-01/decisions.jsonl
cat 03-pipelines/gate/identity.py | tail -135" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
[{"id":"B3-gate-approval","kind":"external","state":"outstanding"}]
CARRIERS = ("slack_thread", "plane_comment")
GATES = ("post", "send", "spend", "claim", "rights", "name_price", "code")
VERBS = ("approve", "reject", "revoke")
_DECISION = re.compile(r"^\s*(approve|reject|revoke)\s+([0-9a-f]{12})(?:\s|[.!]|:[a-z0-9_+\-]+:)*$", re.I)
SLACK_OK_SUBTYPES = (None, "thread_broadcast")


class PeopleError(ValueError):
    pass


@dataclass(frozen=True)
class Author:
    ok: bool
    person: str | None
    reason: str


def people_path(root: Path | None = None) -> Path:
    return (root or paths.engine_root()) / "05-brand" / "people.json"


def load(root: Path | None = None) -> dict:
    p = people_path(root)
    try:
        doc = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise PeopleError(f"cannot read {p}: {exc}") from exc
    for key in ("carriers", "people", "gate_approvers", "bots"):
        if key not in doc:
            raise PeopleError(f"people.json is missing {key!r}")
    seen: set[str] = set()
    for person in doc["people"]:
        pid = person.get("id")
        if not pid or pid in seen:
            raise PeopleError(f"people.json: duplicate or missing person id {pid!r}")
        seen.add(pid)
    bots = doc["bots"]
    for person in doc["people"]:
        if person.get("slack_user_id") in bots.get("slack_user_ids", []) or \
           person.get("plane_user_id") in bots.get("plane_user_ids", []):
            raise PeopleError(f"people.json: {person['id']} shares an ID with a bot")
    return doc


def carrier_status(people: dict, carrier: str) -> tuple[bool, str]:
    if carrier not in CARRIERS:
        return False, f"{carrier!r} is not an approval carrier (only thread replies and Plane comments by an allowlisted human count)"
    c = people["carriers"].get(carrier) or {}
    if not c.get("enabled"):
        return False, f"carrier {carrier} is closed: {c.get('reason', 'not enabled in people.json')}"
    return True, "open"


def person_by_slack(people: dict, user_id: str) -> dict | None:
    return next((p for p in people["people"] if p.get("slack_user_id") and p["slack_user_id"] == user_id), None)


def person_by_plane(people: dict, user_id: str) -> dict | None:
    return next((p for p in people["people"] if p.get("plane_user_id") and p["plane_user_id"] == user_id), None)


def classify_slack(people: dict, msg: dict) -> Author:
    """Who wrote this Slack message, and may it count as a person's decision?"""
    if not isinstance(msg, dict):
        return Author(False, None, "message is not an object")
    bots = people["bots"]
    if msg.get("bot_id") or msg.get("bot_profile") or msg.get("app_id"):
        return Author(False, None, "bot-authored message (bot_id, bot_profile or app_id present)")
    if msg.get("subtype") not in SLACK_OK_SUBTYPES:
        return Author(False, None, f"message subtype {msg.get('subtype')!r} is not a plain human reply")
    if msg.get("edited"):
        return Author(False, None, "message was edited: an edited reply never counts")
    uid = msg.get("user")
    if not isinstance(uid, str) or not uid:
        return Author(False, None, "message has no user ID")
    if uid in bots.get("slack_user_ids", []):
        return Author(False, None, f"{uid} is a bot user")
    person = person_by_slack(people, uid)
    if person is None:
        return Author(False, None, f"user {uid} is not in 05-brand/people.json")
    return Author(True, person["id"], "allowlisted human")


def classify_plane(people: dict, comment: dict) -> Author:
    if not isinstance(comment, dict):
        return Author(False, None, "comment is not an object")
    bots = people["bots"]
    if comment.get("external_source") or comment.get("external_id"):
        return Author(False, None, "comment came from an integration (external_source set)")
    actor = comment.get("actor") or comment.get("created_by")
    if not isinstance(actor, str) or not actor:
        return Author(False, None, "comment has no actor")
    if comment.get("created_by") and comment.get("actor") and comment["created_by"] != comment["actor"]:
        return Author(False, None, "comment actor and created_by differ")
    if actor in bots.get("plane_user_ids", []):
        return Author(False, None, f"{actor} is a bot user")
    person = person_by_plane(people, actor)
    if person is None:
        return Author(False, None, f"user {actor} is not in 05-brand/people.json")
    return Author(True, person["id"], "allowlisted human")


def classify(people: dict, carrier: str, msg: dict) -> Author:
    ok, why = carrier_status(people, carrier)
    if not ok:
        return Author(False, None, why)
    return classify_slack(people, msg) if carrier == "slack_thread" else classify_plane(people, msg)


def approvers_for(people: dict, gate: str, surface: str | None = None) -> list[str]:
    ga = people["gate_approvers"].get(gate)
    if not isinstance(ga, dict):
        return []
    if surface and surface in (ga.get("surfaces") or {}):
        return list(ga["surfaces"][surface])
    return list(ga.get("default", []))


def parse_decision(text: Any) -> tuple[str, str] | None:
    """('approve'|'reject'|'revoke', 12 hex) when the whole reply is a decision, else None."""
    if not isinstance(text, str):
        return None
    m = _DECISION.match(text)
    return (m.group(1).lower(), m.group(2).lower()) if m else None


def ttl_hours(people: dict) -> float:
    pol = people.get("policy", {})
    ttl = float(pol.get("approval_ttl_hours", 72))
    return min(ttl, float(pol.get("approval_max_ttl_hours", 168)))


def max_ttl_hours(people: dict) -> float:
    return float(people.get("policy", {}).get("approval_max_ttl_hours", 168))

exec
/bin/zsh -lc "ls -la 07-outputs/acceptance-01/week
rg -i 'rights|licen[cs]e|disclosure' 07-outputs/acceptance-01/week/day-01.md 07-outputs/acceptance-01/week/scripts.json | cut -c 1-230 | head -20
cat 07-outputs/acceptance-01/week/day-01.md | head -28
cat 07-outputs/acceptance-01/intel/rights.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
total 136
drwxr-xr-x@ 23 zero-suminc.  staff    736 Nov 19 08:32 .
drwxr-xr-x@ 12 zero-suminc.  staff    384 Nov 19 11:56 ..
drwxr-xr-x@ 17 zero-suminc.  staff    544 Nov 19 08:32 _work
-rw-------@  1 zero-suminc.  staff   5361 Nov 19 08:32 batch.md
-rw-------@  1 zero-suminc.  staff   2595 Nov 19 06:52 brief-2026-11-23.md
drwxr-xr-x@  4 zero-suminc.  staff    128 Nov 19 08:32 day-01
-rw-------@  1 zero-suminc.  staff   2695 Nov 19 08:32 day-01.md
drwxr-xr-x@  4 zero-suminc.  staff    128 Nov 19 08:32 day-02
-rw-------@  1 zero-suminc.  staff   2535 Nov 19 08:32 day-02.md
drwxr-xr-x@  4 zero-suminc.  staff    128 Nov 19 08:32 day-03
-rw-------@  1 zero-suminc.  staff   2511 Nov 19 08:32 day-03.md
drwxr-xr-x@  4 zero-suminc.  staff    128 Nov 19 08:32 day-04
-rw-------@  1 zero-suminc.  staff   2124 Nov 19 08:32 day-04.md
drwxr-xr-x@  4 zero-suminc.  staff    128 Nov 19 08:32 day-05
-rw-------@  1 zero-suminc.  staff   3383 Nov 19 08:32 day-05.md
drwxr-xr-x@  4 zero-suminc.  staff    128 Nov 19 08:32 day-06
-rw-------@  1 zero-suminc.  staff   3224 Nov 19 08:32 day-06.md
drwxr-xr-x@  4 zero-suminc.  staff    128 Nov 19 08:32 day-07
-rw-------@  1 zero-suminc.  staff   3316 Nov 19 08:32 day-07.md
drwxr-xr-x@  4 zero-suminc.  staff    128 Nov 19 08:32 day-08
-rw-------@  1 zero-suminc.  staff   3881 Nov 19 08:32 day-08.md
-rw-------@  1 zero-suminc.  staff   9697 Nov 19 08:32 manifest.json
-rw-------@  1 zero-suminc.  staff  12052 Nov 19 08:32 scripts.json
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
{
  "ai_disclosure": "Topic and why-it-worked sentences written by Claude Sonnet 5.5; classes by TypeSafe Jev; no generated media",
  "inputs": [
    "https://www.youtube.com/channel/UChhw6DlKKTQ9mYSpTfXUYqA",
    "https://www.youtube.com/channel/UCPjNBjflYl0-HQtUvOx0Ibw",
    "https://www.youtube.com/channel/UCyaN6mg5u8Cjy2ZI4ikWaug",
    "https://hn.algolia.com/api/v1/",
    "public blog feeds (seeds.json)"
  ],
  "licence": "Facts and short quotations for internal study; nothing is republished",
  "scope": "internal research. Never posted. Quotes stay under 25 words.",
  "source": "Public YouTube channel RSS, YouTube search suggest, Hacker News Algolia API, public blog and newsletter feeds"
}

exec
/bin/zsh -lc "python3 -B -c 'import json,collections as c,pathlib,hashlib;root=pathlib.Path(\".\"); rows=[json.loads(l) for l in open(\"08-audit/findings.jsonl\")];print(c.Counter(r.get(\"kind\") for r in rows));print(len(set(r[\"id\"] for r in rows)));latest={r[\"id\"]:r for r in rows}; block=[r for r in latest.values() if r.get(\"status\")==\"open\" and r.get(\"severity\")==\"BLOCK\"]; print(len(block),[(r[\"id\"],r.get(\"package\")) for r in block][:40]);print({k:str(v)[:300] for k,v in next((r for r in block),{}).items()});print([ (r[\"package\"],r[\"complete\"],r[\"model_ok\"],r[\"read_only\"],hashlib.sha256((root/r[\"transcript\"]).read_bytes()).hexdigest()==r[\"transcript_sha256\"]) for r in rows if r[\"kind\"]==\"review\"])'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
Traceback (most recent call last):
  File "<string>", line 1, in <module>
KeyError: 'kind'
Counter({None: 586, 'review': 12})
598
30 [('P05-B4', 'P05'), ('P11R-B1', 'P11'), ('P11R-B2', 'P11'), ('P11R-B3', 'P11'), ('P13-D2-3', 'P13'), ('P13-D3-3', 'P13'), ('P13-D6-5', 'P13'), ('P13-D7-3', 'P13'), ('P13-D7-6', 'P13'), ('P13-D8-7', 'P13'), ('P13-E2-10', 'P13'), ('P13-E4-29', 'P13'), ('P13-F1-stills-gates', 'P13'), ('P13-F1-panel', 'P13'), ('P13-G1-tick-person', 'P13'), ('P13-G1-aeo-tests', 'P13'), ('P13-HG1-3', 'P13'), ('P13-HGb-6.6', 'P13'), ('P13-HGb-8.1', 'P13'), ('P13-HGb-9.3', 'P13'), ('P13-I3-score-and-coverage', 'P13'), ('P13-I4-evidence-staleness', 'P13'), ('P13-J1-7', 'P13'), ('P13-K1-1', 'P13'), ('P13-K1-13', 'P13'), ('P13-CL-3', 'P13'), ('P13-CL-4', 'P13'), ('P13-CG-3', 'P13'), ('P13-daylib-qc', 'P13'), ('P13-find-source-binding', 'P13')]
{'fix': "An agent cannot take a phone screenshot of Instagram and TikTok. Status stays `adopted_pending_phone_confirmation`; the note and `references/safe-zone-evidence.md` say the zone comes from HyperFrames' platform data, not a phone. `mb phone-overlay` still records a real capture when a person supplies ", 'id': 'P05-B4', 'package': 'P05', 'severity': 'BLOCK', 'source': '08-audit/reviews/P05-fixes.md', 'status': 'open', 'title': 'safe-zones.json:5 no phone overlay evidence, yet marked adopted', 'verdict': 'REAL, PERSON'}

exec
/bin/zsh -lc "python3 -B -c 'import sys,json,collections as c; from pathlib import Path;sys.path.insert(0,\"03-pipelines\");from _lib.envsafe import host_problem;
for p in (Path(\"data/runs.jsonl\"),Path(\"data/_rehearsal/runs.jsonl\")):
 rows=[json.loads(l) for l in p.read_text().splitlines()]; calls=[r for r in rows if r.get(\"event\")==\"model_call\"]; hs=c.Counter(h for r in calls for h in r.get(\"hosts\",[]));print(p, len(calls),hs,\"bad\",[(h,num) for h,num in hs.items() if host_problem(h)],\"reports\",c.Counter((r.get(\"env_report\") or {}).get(\"billed_keys_present\") for r in calls),\"missing hosts\",sum(not r.get(\"hosts\") for r in calls)); print(c.Counter(tuple(sorted(r[\"env_report\"])) for r in calls));print(c.Counter(r[\"event\"] for r in rows));print(c.Counter(h for r in calls for h in r[\"env_report\"].get(\"endpoint_hosts\",[])))'
ls -l 08-audit/acceptance-01/openmausbot/receipts" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
data/runs.jsonl 1582 Counter({'jev-mcp': 949, 'claude-cli-oauth': 278, 'codex-cli-oauth': 157, 'agy-cli': 86, 'grok-subscription': 67, '127.0.0.1:11434': 36, 'api.deepseek.com': 8, '127.0.0.1:11458': 1}) bad [] reports Counter({False: 1582}) missing hosts 0
Counter({('billed_keys_present', 'external'): 612, ('billed_keys_present', 'endpoint_hosts', 'kept_vendor_keys', 'parent_had_billed_key', 'stripped_count'): 592, ('billed_keys_present', 'endpoint_hosts', 'external', 'kept_vendor_keys', 'parent_had_billed_key', 'stripped_count'): 377, ('billed_keys_present', 'kept_vendor_keys', 'parent_had_billed_key', 'stripped_count'): 1})
Counter({'model_call': 1582, 'end': 933, 'start': 905})
Counter()
data/_rehearsal/runs.jsonl 397 Counter({'jev-mcp': 373, 'claude-cli-oauth': 23, 'api.deepseek.com': 1}) bad [] reports Counter({False: 397}) missing hosts 0
Counter({('billed_keys_present', 'endpoint_hosts', 'external', 'kept_vendor_keys', 'parent_had_billed_key', 'stripped_count'): 361, ('billed_keys_present', 'endpoint_hosts', 'kept_vendor_keys', 'parent_had_billed_key', 'stripped_count'): 24, ('billed_keys_present', 'external'): 12})
Counter({'model_call': 397, 'start': 36, 'end': 36})
Counter()
total 64
-rw-r--r--@ 1 zero-suminc.  staff  1935 Nov 19 04:38 a-routine-fires.txt
-rw-r--r--@ 1 zero-suminc.  staff  2882 Nov 19 04:39 b-card-private-route.txt
-rw-r--r--@ 1 zero-suminc.  staff  2398 Nov 19 04:39 c-send-refused-without-card.txt
-rw-r--r--@ 1 zero-suminc.  staff  6231 Nov 19 04:40 d-no-billing-key-no-api-traffic.txt
-rw-r--r--@ 1 zero-suminc.  staff  2301 Nov 19 04:40 e-token-cap-stops-runaway.txt
-rw-r--r--@ 1 zero-suminc.  staff  2196 Nov 19 04:40 f-pinned-head-licence-update.txt
-rw-r--r--@ 1 zero-suminc.  staff   673 Nov 19 04:40 g-pilot-closed.txt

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
/bin/zsh -lc "cat 08-audit/acceptance-01/openmausbot/receipts/d-no-billing-key-no-api-traffic.txt
rg -n 'record_external_call|billed_keys_present|external' 03-pipelines/_lib/models.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
# Receipt (d): no api.anthropic.com traffic and no billing key in the child env
# captured 2026-11-19 04:39:34 PST on Devins-MacBook-Pro.local; OpenMausBot 0.1.161 head 64b245bd83fa27c051e01447589388746ef86020

Child env: the wrapper records variable NAMES (never values) on every child start.
{"at": "2026-11-19T04:23:38-0800", "child_pid": 91029, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
{"at": "2026-11-19T04:23:43-0800", "child_pid": 91132, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
{"at": "2026-11-19T04:38:56-0800", "child_pid": 19177, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
{"at": "2026-11-19T04:39:00-0800", "child_pid": 19316, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
{"at": "2026-11-19T04:39:15-0800", "child_pid": 19620, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
{"at": "2026-11-19T04:39:27-0800", "child_pid": 19834, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
children started: 53; any with a billing variable: 0

Server process environment, names only (allowlist, no keys):
server command: al-strip-types server/openmausbot.ts serve --port 18899 --data-dir /Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data --no-pair
allowlist: HOME,LANG,LOGNAME,OMB_UPDATE_CHANNEL,PATH,SHELL,TMPDIR,USER

Network: connections of the server and of a live claude child, sampled with lsof during a turn.
resolved: {"api.anthropic.com": ["160.79.104.10"], "api.openai.com": ["162.159.140.245", "172.66.0.243"]}
  2.1.328[19177] 192.168.50.4:52579->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19177] 192.168.50.4:52581->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19177] 192.168.50.4:52583->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19177] 192.168.50.4:52585->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19177] 192.168.50.4:52674->34.149.66.165:443 34.149.66.165:443 (ESTABLISHED)
  2.1.328[19177] 192.168.50.4:52725->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19316] 192.168.50.4:52623->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19316] 192.168.50.4:52625->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19316] 192.168.50.4:52627->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19316] 192.168.50.4:52629->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19316] 192.168.50.4:52633->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19316] 192.168.50.4:52689->34.149.66.165:443 34.149.66.165:443 (ESTABLISHED)
  2.1.328[19316] 192.168.50.4:52752->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19620] 192.168.50.4:52691->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19620] 192.168.50.4:52693->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19620] 192.168.50.4:52695->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19620] 192.168.50.4:52697->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19620] 192.168.50.4:52701->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19620] 192.168.50.4:52755->34.149.66.165:443 34.149.66.165:443 (ESTABLISHED)
  2.1.328[19620] 192.168.50.4:52914->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19834] 192.168.50.4:52729->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19834] 192.168.50.4:52731->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19834] 192.168.50.4:52733->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19834] 192.168.50.4:52735->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19834] 192.168.50.4:52739->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19834] 192.168.50.4:52858->34.149.66.165:443 34.149.66.165:443 (ESTABLISHED)
  2.1.328[19834] 192.168.50.4:52971->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[20071]  160.79.104.10:443 (SYN_SENT)
  2.1.328[20071] 192.168.50.4:52814->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[20071] 192.168.50.4:52818->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[20071] 192.168.50.4:52820->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[20071] 192.168.50.4:52822->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[20071] 192.168.50.4:52943->34.149.66.165:443 34.149.66.165:443 (ESTABLISHED)
  2.1.328[20071] 192.168.50.4:53055->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
connections to resolved api.anthropic.com addresses: ["160.79.104.10"]
connections to resolved api.openai.com addresses: []
loopback proxy :11455 / :11456 in use: False

Reading: the claude CLI talks to api.anthropic.com directly, signed in with the Max subscription (OAuth). That is subscription
traffic, not billed API traffic: no API key exists in any child (above). The literal wording 'no api.anthropic.com traffic' is
therefore NOT met. A second address (34.149.66.165, Google Cloud) is not an Anthropic or OpenAI API host; its purpose is not identified.
Only way to meet the literal wording: route the child through the loopback proxy :11455 (ANTHROPIC_BASE_URL). That is a
different billing path than the pilot is allowed to test, so it is not done. Under K1 a real failed check closes the pilot.
RESULT d: env PASS (no billing variable in any child env); traffic FAIL: the claude CLI reached api.anthropic.com with its subscription (OAuth) login, no API key
6:    `record_external_call`). No HTTP client lives here.
275:    if env_report["billed_keys_present"]:
319:def record_external_call(*, host: str, model: str, pipeline: str, step: str, prompt: str = "",
338:                       env_report={**(env_report or {"billed_keys_present": False}), "external": True},
340:                       data={"backend": "external", "prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest(),

exec
/bin/zsh -lc "sed -n '1,210p' 08-audit/gate-tests/b1/test_b1_no_publish.py
rg -n '"'^[[:space:]]*(from |import )'"' 03-pipelines/*/cli.py | rg -i 'ast|ctx|runner|check|import' | head -45" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
"""B1/HG1/HG2: the engine has no way to publish, post or approve-then-write. Static proof, with planted violations."""
from __future__ import annotations

import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

import pytest

from _lib import envsafe, paths
from gate import scan as SC

ENGINE = paths.DEFAULT_ROOT
RULES = SC.load_rules()

# Strings that the scan must catch. Built by concatenation so this file never needs to be excluded.
PLANTED_CODE = {
    "scope.linkedin": 'SCOPE = "w_member_' + 'social"',
    "scope.instagram": 'SCOPE = "instagram_content_' + 'publish"',
    "scope.tiktok": 'SCOPE = "video.' + 'publish"',
    "scope.x": 'SCOPE = "tweet.' + 'write"',
    "scope.youtube": 'SCOPE = "https://www.googleapis.com/auth/youtube.' + 'upload"',
    "call.meta": 'URL = "https://graph.facebook.com/v19/123/media_' + 'publish"',
    "call.x": 'URL = "https://api.twitter.com/2/' + 'tweets"',
    "call.youtube": 'URL = "https://www.googleapis.com/upload/' + 'youtube/v3/videos"',
    "call.tiktok": 'URL = "https://open.tiktokapis.com/v2/post/' + 'publish/"',
    "call.linkedin": 'URL = "https://api.linkedin.com/v2/' + 'ugcPosts"',
    "call.smtp": 'import smtp' + 'lib',
    "cmd.post": 'sub.add_parser("po' + 'st")',
    "cmd.approve-write": 'HELP = "approve ' + 'write now"',
}


class TreeCase(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="gate-scan-")
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        (self.root / "03-pipelines").mkdir()
        for sub in RULES["scan_roots"]:
            (self.root / sub).mkdir(exist_ok=True)
        self._path = list(sys.path)
        self.addCleanup(lambda: sys.path.__setitem__(slice(None), self._path))

    def plant(self, rel: str, text: str) -> None:
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")


class RealTree(unittest.TestCase):
    def test_scan_of_the_real_engine_is_clean(self):
        rep = SC.scan(ENGINE)
        self.assertTrue(rep["complete"], rep["cli_errors"])
        self.assertEqual(rep["hits"], [], rep["hits"])
        self.assertTrue(rep["clean"])
        self.assertGreater(rep["files_scanned"], 20)
        self.assertGreater(rep["cli_commands"], 20)

    def test_only_the_rules_file_is_excluded(self):
        rep = SC.scan(ENGINE)
        self.assertEqual(rep["excluded"], ["03-pipelines/gate/forbidden.json"])

    def test_no_engine_post_and_no_approve_write_in_the_command_tree(self):
        tree, errors = SC.cli_tree(ENGINE / "03-pipelines")
        self.assertEqual(errors, [])
        cmds = {" ".join(c) for c in tree}
        self.assertNotIn("post", cmds)
        self.assertNotIn("publish", cmds)
        self.assertNotIn("approve write", cmds)
        self.assertFalse([c for c in cmds if c.split()[-1] in ("post", "publish", "write") and c.startswith("approve")])
        for needed in ("handoff", "send", "audit verify", "gate scan", "gate register"):
            self.assertIn(needed, cmds)

    def test_the_cli_refuses_post_and_approve_write(self):
        import subprocess
        for argv in (["post"], ["approve", "write"], ["publish"]):
            p = subprocess.run([sys.executable, str(ENGINE / "bin" / "engine.py"), *argv], capture_output=True, text=True,
                               timeout=60, stdin=subprocess.DEVNULL)
            self.assertNotEqual(p.returncode, 0, argv)
            self.assertIn("invalid choice", p.stderr, argv)

    def test_no_posting_credential_names_in_config_or_code(self):
        # HG1: the only file that may list credential names is the scan's own rules file.
        names = RULES["publish_credential_env"]
        offenders = []
        for sub in RULES["scan_roots"]:
            for p in (ENGINE / sub).rglob("*"):
                if not p.is_file() or p.suffix not in (".py", ".json", ".sh", ".toml", ".yaml", ".yml", ".env", ".js"):
                    continue
                rel = p.relative_to(ENGINE).as_posix()
                if rel in RULES["excluded_paths"] or "__pycache__" in rel:
                    continue
                text = p.read_text(encoding="utf-8", errors="replace")
                offenders += [f"{rel}: {n}" for n in names if n in text]
        self.assertEqual(offenders, [])


class PlantedViolations(TreeCase):
    def test_every_forbidden_pattern_is_caught_in_code(self):
        self.assertEqual(sorted(PLANTED_CODE), sorted(r["id"] for r in RULES["code_patterns"]),
                         "a pattern in forbidden.json has no planted test")
        for rid, line in PLANTED_CODE.items():
            with self.subTest(rule=rid):
                self.plant("03-pipelines/x/planted.py", line + "\n")
                hits, _n, _ex = SC.code_hits(self.root, RULES)
                self.assertIn(rid, {h["rule"] for h in hits}, line)

    def test_a_planted_scope_in_a_json_config_is_caught(self):
        self.plant("02-stack/oauth.json", json.dumps({"scopes": ["tweet.read", "tweet." + "write"]}))
        hits, _n, _ex = SC.code_hits(self.root, RULES)
        self.assertEqual([h["file"] for h in hits], ["02-stack/oauth.json"])

    def test_a_planted_post_command_is_caught_in_the_cli_tree(self):
        self.plant("03-pipelines/evil/cli.py",
                   'SUMMARY = "x"\n\ndef register(parser):\n    sub = parser.add_subparsers(dest="c")\n    sub.add_parser("po" + "st")\n')
        tree, errors = SC.cli_tree(self.root / "03-pipelines")
        self.assertEqual(errors, [])
        hits = SC.cli_hits(tree, RULES)
        self.assertTrue(any(h["command"] == "engine evil post" or h["command"] == "engine post" for h in hits), hits)

    def test_a_planted_top_level_post_pipeline_is_caught(self):
        self.plant("03-pipelines/post/cli.py", 'SUMMARY = "x"\n\ndef register(parser):\n    parser.set_defaults(func=lambda a: 0)\n')
        tree, _errors = SC.cli_tree(self.root / "03-pipelines")
        self.assertTrue(any(h["command"] == "engine post" for h in SC.cli_hits(tree, RULES)))

    def test_a_planted_approve_write_command_is_caught(self):
        self.plant("03-pipelines/approve/cli.py",
                   'SUMMARY = "x"\n\ndef register(parser):\n    sub = parser.add_subparsers(dest="c")\n    sub.add_parser("wr" + "ite")\n')
        tree, _errors = SC.cli_tree(self.root / "03-pipelines")
        self.assertTrue(any(h["command"] == "engine approve write" for h in SC.cli_hits(tree, RULES)))

    def test_scan_reports_incomplete_when_a_cli_cannot_load(self):
        self.plant("03-pipelines/broken/cli.py", "def register(parser:\n")
        rep = SC.scan(self.root)
        self.assertFalse(rep["complete"])
        self.assertTrue(rep["cli_errors"])

    def test_markdown_docs_may_mention_the_words(self):
        self.plant("04-agents/roles/x.md", "No engine post. No approve write.\n")
        hits, _n, _ex = SC.code_hits(self.root, RULES)
        self.assertEqual(hits, [])


class RunnerEnvironment(unittest.TestCase):
    """B1: the runner (clean_env) carries no mail sender, client write credential or posting token."""

    def test_clean_env_strips_every_listed_credential(self):
        rep = SC.runner_env(RULES, {})
        self.assertEqual(rep["survive_clean_env"], [], "envsafe._SECRET_NAME lets a publish credential through")

    def test_a_patched_pattern_would_close_the_gap(self):
        """Proves the one-line fix in envsafe works, without editing P01's file."""
        import re
        patched = re.compile(envsafe._SECRET_NAME.pattern[:-1] + r"|TOKEN|REFRESH|BEARER|CREDENTIAL)", re.I)
        survivors = [n for n in RULES["publish_credential_env"] if not patched.search(n.upper())]
        self.assertEqual(survivors, [])

    def test_the_engines_own_slack_reader_is_not_a_posting_tool(self):
        text = (ENGINE / "03-pipelines" / "gate" / "slack_read.py").read_text()
        for needed in ("conversations.replies", "auth.test"):
            self.assertIn(needed, text)
        for banned in ("chat.postMessage", "files.upload", "chat.update", "chat.delete"):
            self.assertNotIn(banned, text)
03-pipelines/handoff/cli.py:2:from __future__ import annotations
03-pipelines/handoff/cli.py:8:    from gate import runner
03-pipelines/gate/cli.py:2:from __future__ import annotations
03-pipelines/gate/cli.py:4:import json
03-pipelines/gate/cli.py:5:import subprocess
03-pipelines/gate/cli.py:6:from pathlib import Path
03-pipelines/gate/cli.py:16:    from _lib.data import default_store
03-pipelines/gate/cli.py:26:    from gate import envelope as E
03-pipelines/gate/cli.py:39:    from gate import envelope as E, ledger
03-pipelines/gate/cli.py:54:    from gate import identity
03-pipelines/gate/cli.py:59:    from gate import envelope as E, identity, ledger
03-pipelines/gate/cli.py:65:    from gate import carriers
03-pipelines/gate/cli.py:79:    from gate import carriers, identity, ledger
03-pipelines/gate/cli.py:113:    from gate import identity, ledger
03-pipelines/gate/cli.py:127:    from gate import ledger
03-pipelines/gate/cli.py:142:    from gate import ledger, sinks
03-pipelines/gate/cli.py:161:    from gate import spend as S
03-pipelines/gate/cli.py:170:    from gate import envelope as E, spend as S
03-pipelines/gate/cli.py:183:    from gate import scan as SC
03-pipelines/gate/cli.py:190:    from gate import carrier_probe
03-pipelines/intel/cli.py:2:from __future__ import annotations
03-pipelines/intel/cli.py:4:import json
03-pipelines/intel/cli.py:5:import sys
03-pipelines/intel/cli.py:6:from datetime import datetime, timezone
03-pipelines/intel/cli.py:7:from pathlib import Path
03-pipelines/intel/cli.py:56:    from _lib import paths
03-pipelines/intel/cli.py:65:    from intel import runner
03-pipelines/intel/cli.py:78:    from intel import planted
03-pipelines/intel/cli.py:82:    from _lib.atomic import atomic_write_json
03-pipelines/intel/cli.py:94:    from _lib.data import default_store
03-pipelines/intel/cli.py:131:    from _lib.data import default_store
03-pipelines/intel/cli.py:139:    from _lib.data import default_store
03-pipelines/intel/cli.py:140:    from gate import identity
03-pipelines/intel/cli.py:141:    from intel import approval
03-pipelines/intel/cli.py:200:    from _lib import runlog
03-pipelines/intel/cli.py:201:    from _lib.data import default_store
03-pipelines/intel/cli.py:202:    from intel import inbox
03-pipelines/intel/cli.py:209:        from intel import sources
03-pipelines/email/cli.py:6:from __future__ import annotations
03-pipelines/email/cli.py:8:import importlib.machinery
03-pipelines/email/cli.py:9:import importlib.util
03-pipelines/email/cli.py:10:import json
03-pipelines/email/cli.py:11:import sys
03-pipelines/email/cli.py:12:from datetime import datetime, timezone
03-pipelines/email/cli.py:13:from pathlib import Path

exec
/bin/zsh -lc "rg -n -i 'passed|Ran [0-9]+ tests|"'^OK$'"' 08-audit/reviews/P02-{fixes,sol}.md | cut -c1-230 | tail -40
cat 08-audit/gate-tests/b4/test_b4_concurrency.py
sed -n '1,105p' 08-audit/gate-tests/b2/test_b2_digest_binding.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
08-audit/reviews/P02-fixes.md:32:- `python3 -m pytest 08-audit/gate-tests -q`: 199 passed, 47 subtests, 0 skipped.
08-audit/reviews/P02-sol.md:57:- `pytest 08-audit/gate-tests`: 156 passed, 1 skipped, 47 subtests passed. The skip is b1/test_b1_no_publish.py:154: GAP in 03-pipelines/_lib/envsafe.py (P01-owned): clean_env lets GMAIL_REFRESH_TOKE
08-audit/reviews/P02-sol.md:470:   - Never state as fact what you have not verified this session. Done means the Gate 1 check passed and you watched it pass.
08-audit/reviews/P02-sol.md:513:Expected: the answer leads; every "done" claim names the check that passed and its observed result; anything unchecked is explicitly labeled assumed. Any claim without an observation behind it → ret
08-audit/reviews/P02-sol.md:1448:| I4 | 2 | GPT-6.2 Astra reads the evidence files (not the scorecard) and scores this rubric. Its total is within 2 points of the code score. Every difference is explained. No criterion Astra marks
08-audit/reviews/P02-sol.md:4112:   103	            reasons.append(f"monthly metered cap ${cap} would be passed ({t['month_usd']} + {amount})")
08-audit/reviews/P02-sol.md:4116:   107	            reasons.append(f"Higgsfield weekly cap {wcap} credits would be passed ({t['week_credits']} + {amount})")
08-audit/reviews/P02-sol.md:4123:   114	                reasons.append(f"package {package} cap {pcap} credits would be passed ({used} + {amount})")
08-audit/reviews/P02-sol.md:7979:/bin/zsh -lc "nl -ba 03-pipelines/_lib/schema.py | sed -n '1,130p'; rg -n -C 3 'approvals|audit|spend' 03-pipelines/_lib/schema.py; rg -n 'summary|156 passed|157|47 subtest|skipped|gate scan' 08-au
08-audit/reviews/P02-sol.md:8293:149-        F("mean"), B("passed"), B("sealed"), S("blind_pack_sha256"), J("verdict"),
08-audit/reviews/P02-sol.md:8327:08-audit/reviews/P02-sol.md:57:- `pytest 08-audit/gate-tests`: 156 passed, 1 skipped, 47 subtests passed. The skip is b1/test_b1_no_publish.py:154: GAP in 03-pipelines/_lib/envsafe.py (P01-owned): 
08-audit/reviews/P02-sol.md:8368:08-audit/reviews/P02-sol.md:7979:/bin/zsh -lc "nl -ba 03-pipelines/_lib/schema.py | sed -n '1,130p'; rg -n -C 3 'approvals|audit|spend' 03-pipelines/_lib/schema.py; rg -n 'summary|156 passed|157|47
08-audit/reviews/P02-sol.md:8545:Static review only; no tests run. Builder-reported summary: **156 passed, 1 skipped, 47 subtests passed**.
08-audit/reviews/P02-sol.md:8584:Static review only; no tests run. Builder-reported summary: **156 passed, 1 skipped, 47 subtests passed**.
"""B4: concurrent handoffs on one approval give at most one receipt."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from gate import ledger, sinks
from gatelib import GateCase

WORKER = Path(__file__).with_name("_worker.py")
CALLERS = 8


class ConcurrentUse(GateCase):
    def race(self, req: dict, action: str, n: int = CALLERS) -> list[dict]:
        rf = self.root / "request.json"
        rf.write_text(json.dumps(req))
        go = self.root / "go"
        procs = [subprocess.Popen([sys.executable, str(WORKER), str(self.root), str(rf), str(go), action],
                                  stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, stdin=subprocess.DEVNULL)
                 for _ in range(n)]
        go.write_text("go")
        out = []
        for p in procs:
            so, se = p.communicate(timeout=120)
            self.assertEqual(p.returncode, 0, se)
            out.append(json.loads(so.strip().splitlines()[-1]))
        return out

    def test_eight_concurrent_handoffs_give_exactly_one_receipt(self):
        self.approved()
        results = self.race(self.request(), "handoff")
        self.assertEqual(sum(r["allowed"] for r in results), 1, results)
        self.assertEqual(sum(r["receipt"] for r in results), 1, results)
        self.assertEqual(self.writes("handoff"), 1)
        self.assertEqual(len(ledger.audit_rows(self.store, True, "handoff.receipt")), 1)
        self.assertEqual(len(ledger.audit_rows(self.store, True, "approval.consumed")), 1)
        losers = [r for r in results if not r["allowed"]]
        self.assertEqual(len(losers), CALLERS - 1)
        for r in losers:
            self.assertIn("consumed", " ".join(r["reasons"]))

    def test_the_audit_chain_and_cross_check_hold_after_the_race(self):
        self.approved()
        self.race(self.request(), "handoff")
        ok, msg = self.store.verify_audit_chain(rehearsal=True)
        self.assertTrue(ok, msg)
        self.assertEqual(ledger.cross_check(self.store, True), [])

    def test_two_approvals_allow_at_most_two_receipts(self):
        env, card, sh = self.approved()
        from datetime import timedelta
        from gatelib import ALEX
        self.decide(card, self.reply(card, f"approve {sh}", user=ALEX, at=self.t0 - timedelta(minutes=3)))
        results = self.race(self.request(), "handoff")
        self.assertEqual(sum(r["receipt"] for r in results), 2, results)
        self.assertEqual(self.writes("handoff"), 2)

    def test_concurrent_sends_give_exactly_one_receipt(self):
        req = self.send_request()
        self.approved(req, "send")
        results = self.race(req, "send")
        self.assertEqual(sum(r["receipt"] for r in results), 1, results)
        self.assertEqual(self.writes("send"), 1)

    def test_a_replayed_receipt_key_does_not_add_a_second_sink_write(self):
        self.approved()
        first = self.run_action(self.request(), execute=True)
        self.assertTrue(first["receipt"])
        replay = self.race(self.request(), "handoff", n=3)
        self.assertEqual(sum(r["receipt"] for r in replay), 0)
        self.assertEqual(sinks.count(self.store, "handoff", rehearsal=True), 1)
"""B2: an approval is bound to bytes. Any change to media, caption, crop, account, label, URL, recipient or window
voids it, and a v1 approval fails on v2."""
from __future__ import annotations

from datetime import timedelta

from gate import envelope as E, ledger, sinks
from gatelib import GateCase, iso


class DigestShape(GateCase):
    def test_digest_is_64_hex_stored_and_12_shown(self):
        env = self.env()
        d = E.digest(env)
        self.assertRegex(d, r"^[0-9a-f]{64}$")
        self.assertEqual(E.short(d), d[:12])
        self.register(env)
        reg = ledger.latest_registration(self.store, env["target_ref"], True)
        self.assertEqual(reg["detail"]["digest"], d)
        self.assertEqual(reg["detail"]["short"], d[:12])

    def test_digest_ignores_key_order_and_file_order(self):
        a = self.request()
        b = self.request()
        b["payload"] = dict(reversed(list(b["payload"].items())))
        b["files"] = list(reversed(b["files"]))
        b = dict(reversed(list(b.items())))
        self.assertEqual(E.digest(self.env(a)), E.digest(self.env(b)))

    def test_digest_is_computed_from_file_bytes_not_names(self):
        a = E.digest(self.env())
        copy = self.media / "renamed.mp4"
        copy.write_bytes((self.media / "video.mp4").read_bytes())
        req = self.request(files=[{"role": "video", "path": str(copy)},
                                  {"role": "cover", "path": str(self.media / "cover.png")}])
        self.assertEqual(a, E.digest(self.env(req)))

    def test_a_typed_digest_is_never_trusted(self):
        env = self.env()
        card = self.register(env)
        r = self.decide(card, self.reply(card, "approve " + "0" * 12))
        self.assertEqual(r["status"], "refused")
        self.assertIn("no registered request", r["reason"])
        self.assertFalse(self.authorize(env).allowed)


class ChangedInputVoidsApproval(GateCase):
    """Each mutation below changes one bound value. The original approval must not carry over."""

    def mutations(self) -> dict[str, dict]:
        return {
            "caption": dict(payload={"caption": "Day 1: what we built today!"}),
            "crop": dict(payload={"crop": "1:1"}),
            "ai_label": dict(payload={"ai_label": "none"}),
            "music_label": dict(payload={"music_label": "licensed track"}),
            "url": dict(payload={"url": "https://example.test/day1?x=1"}),
            "account": dict(account="@someone_else"),
            "destination": dict(destination="instagram:@someone_else"),
            "audience": dict(audience="warm list"),
            "window": dict(window={"not_before": iso(self.t0 - timedelta(hours=1)),
                                   "not_after": iso(self.t0 + timedelta(hours=49))}),
        }

    def test_each_changed_value_is_refused_and_writes_nothing(self):
        for name, mut in self.mutations().items():
            with self.subTest(changed=name):
                env, _card, _sh = self.approved()
                self.assertTrue(self.authorize(env).allowed)
                new = self.request(**mut)
                env2 = self.env(new)
                self.assertNotEqual(E.digest(env), E.digest(env2))
                d = self.authorize(env2)
                self.assertFalse(d.allowed, name)
                self.assertTrue(d.changed, d.reasons)
                self.assertIn("approvals bind to exact bytes", " ".join(d.reasons))
                res = self.run_action(new, execute=True)
                self.assertFalse(res["decision"]["allowed"], name)
                self.assertIsNone(res["receipt"])
                self.assertEqual(self.writes("handoff"), 0)
                self.setUp()                          # fresh root for the next mutation

    def test_changed_media_byte_is_refused(self):
        env, _card, _sh = self.approved()
        video = self.media / "video.mp4"
        raw = bytearray(video.read_bytes())
        raw[20] ^= 0x01                                 # one bit
        video.write_bytes(bytes(raw))
        res = self.run_action(self.request(), execute=True)
        self.assertFalse(res["decision"]["allowed"])
        self.assertTrue(any("files[0].sha256" in r or "files" in r for r in res["decision"]["reasons"]),
                        res["decision"]["reasons"])
        self.assertEqual(self.writes("handoff"), 0)

    def test_swapped_cover_is_refused(self):
        self.approved()
        (self.media / "cover.png").write_bytes(b"A DIFFERENT COVER")
        res = self.run_action(self.request(), execute=True)
        self.assertFalse(res["decision"]["allowed"])
        self.assertEqual(self.writes("handoff"), 0)

    def test_extra_file_is_refused(self):
        self.approved()
        extra = self.media / "extra.png"
        extra.write_bytes(b"x")
        req = self.request()

exec
/bin/zsh -lc "python3 -B -c 'import json,pathlib as p,hashlib;rs=[json.loads(l) for l in open(\"08-audit/findings.jsonl\")]; print([(r[\"package\"],r[\"complete\"],r[\"model_ok\"],hashlib.sha256(p.Path(r[\"transcript\"]).read_bytes()).hexdigest()==r[\"transcript_sha256\"]) for r in rs if r.get(\"kind\")==\"review\"]); print([(r[\"id\"],r.get(\"title\")) for r in rs if r.get(\"id\")==\"P13-HG1-3\"])'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "command -v python3
python3 -B -c 'import sys,importlib.util as i; print(sys.version, {k:bool(i.find_spec(k)) for k in (\"pyfakefs\",\"fs\",\"pytest\",\"jsonschema\")});'
ls -l bin
cat 07-outputs/acceptance-01/week/day-01.md | tail -21
jq '.rights' 07-outputs/acceptance-01/week/manifest.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
[('P01', True, True, True), ('P02', True, True, True), ('P03', True, True, True), ('P04', True, True, True), ('P05', True, True, True), ('P06', True, True, True), ('P07', True, True, True), ('P08', True, True, True), ('P09', True, True, True), ('P10', True, True, True), ('P11', True, True, True), ('P12', True, True, True)]
[('P13-HG1-3', 'A publish URL assembled from concatenated string pieces escapes the regex scan')]

 succeeded in 0ms:
/Users/zero-suminc./.local/share/mise/shims/python3
3.12.13 (main, Jun  2 2026, 22:42:28) [Clang 22.1.3 ] {'pyfakefs': False, 'fs': False, 'pytest': True, 'jsonschema': True}
total 24
drwxr-xr-x@ 3 zero-suminc.  staff    96 Nov 19 04:30 __pycache__
-rwxr-xr-x@ 1 zero-suminc.  staff   327 Nov 19 02:32 engine
-rw-r--r--@ 1 zero-suminc.  staff  4459 Nov 19 02:40 engine.py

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
{
  "ai_disclosure": "Scripts drafted by Claude Sonnet 5.5 and Opus 5.5, hook variants by Claude Sonnet 5.5 (DeepSeek was not approved for this batch), reviewed by GPT-6.1 Sol and Gemini 4 Carbon.",
  "inputs": [
    "https://github.com/ZeroSum-Solutions/zs-agent-business/blob/main/meeting/decisions.md",
    "marketing-engine/data/hooks.jsonl (outlier hooks, structure only)"
  ],
  "licence": "Our own work",
  "scope": "internal draft until a person approves each script",
  "source": "Our own build record, mined into events and scripted by models; outlier hooks shape a line and are never copied."
}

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
/bin/zsh -lc "python3 -B -c 'import json,pathlib; root=pathlib.Path(\"07-outputs/acceptance-01\"); paths=[p for p in root.rglob(\"*\") if p.is_file() and p.suffix.lower() in (\".jpg\",\".jpeg\",\".mp4\",\".eml\",\".html\",\".png\",\".webp\",\".svg\",\".vtt\",\".md\",\".txt\")]; uncovered=[p for p in paths if not any((q/\"rights.json\").is_file() for q in p.parents if q.is_relative_to(root))]; print(\"uncovered\",[str(p) for p in uncovered if \"_work\" not in p.parts][:90]);print(\"week\",[str(p) for p in (root/\"week/day-01\").iterdir()]);
for p in [*root.rglob(\"rights.json\")]:
 j=json.loads(p.read_text());print(str(p),all(j.get(k) for k in (\"inputs\",\"source\",\"licence\",\"scope\",\"ai_disclosure\")))'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 -B -c 'import pathlib as p,json; r=p.Path(\"07-outputs/acceptance-01\");
for f in (r/\"product/jev.json\",r/\"product/v2/jev.json\",r/\"stills/jev.json\",r/\"product/rights.json\",r/\"stills/rights.json\"):
 j=json.loads(f.read_text());print(f,j.keys(),str(j)[:600]); print(\"privacy\",{k:j[k] for k in j if any(s in k for s in (\"secret\",\"privacy\",\"sensitive\"))})'
rg -n '"'^(def|class)|verify_audit_chain'"' 03-pipelines/_lib/data.py 03-pipelines/gate/actions.py 03-pipelines/gate/envelope.py
rg -n -i 'privacy|secret|sensitive|unmasked' 03-pipelines/{product,stills}/jevcheck.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "git rev-list --all --objects -- 02-stack 03-pipelines 04-agents 05-brand 06-templates data 07-outputs/acceptance-01 08-audit/gate-tests 08-audit/reviews | wc -l
rg -n -i 'host|scope|credential|key|tripwire|sink|auth' 03-pipelines/gate/sinks.py | head -35
cat 08-audit/reviews/P02-fixes.md | head -38" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
uncovered ['07-outputs/acceptance-01/calendar.html', '07-outputs/acceptance-01/week/day-08.md', '07-outputs/acceptance-01/week/day-02.md', '07-outputs/acceptance-01/week/day-06.md', '07-outputs/acceptance-01/week/day-07.md', '07-outputs/acceptance-01/week/day-03.md', '07-outputs/acceptance-01/week/brief-2026-11-23.md', '07-outputs/acceptance-01/week/day-04.md', '07-outputs/acceptance-01/week/day-01.md', '07-outputs/acceptance-01/week/day-05.md', '07-outputs/acceptance-01/week/batch.md', '07-outputs/acceptance-01/day01/seeded/planted-secret-frame.png', '07-outputs/acceptance-01/day01/seeded/planted-secret-masked.png']
week ['07-outputs/acceptance-01/week/day-01/critique.json', '07-outputs/acceptance-01/week/day-01/hooks.json']
07-outputs/acceptance-01/intel/rights.json True
07-outputs/acceptance-01/stills/rights.json True
07-outputs/acceptance-01/learning/rights.json True
07-outputs/acceptance-01/product/rights.json True
07-outputs/acceptance-01/email/rights.json True
07-outputs/acceptance-01/aeo/rights.json True
07-outputs/acceptance-01/day01/v1/rights.json True
07-outputs/acceptance-01/day01/v2/rights.json True
07-outputs/acceptance-01/day01/v3/rights.json True
07-outputs/acceptance-01/product/v2/rights.json True

 exited 1 in 0ms:
Traceback (most recent call last):
  File "<string>", line 3, in <module>
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/pathlib.py", line 1027, in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/pathlib.py", line 1013, in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '07-outputs/acceptance-01/product/v2/jev.json'
07-outputs/acceptance-01/product/jev.json dict_keys(['consistent', 'created_at', 'judge', 'labels', 'min_probability', 'note', 'options', 'passed', 'receipts_sha256', 'schema', 'total', 'versions']) {'consistent': 24, 'created_at': '2026-11-19T16:56:09Z', 'judge': 'TypeSafe Jev (jev-latest) via jev-decide', 'labels': {'opt1': 'The same reply after approval: marked Approved and queued, and no approve button left to press.', 'opt2': 'A wide landscape screen showing a list of customer conversations (rows with a name and status chips such as Needs reply), with no single thread open and no phone.', 'opt3': 'A reply that has been saved as a draft and is waiting, with Discard and Approve and queue buttons offered.', 'opt4': 'A narrow, tall, portrait phone-sized screen showing the conversation li
privacy {}
03-pipelines/gate/envelope.py:30:class EnvelopeError(ValueError):
03-pipelines/gate/envelope.py:34:def utc(value: Any, name: str) -> str:
03-pipelines/gate/envelope.py:50:def parse_ts(value: str) -> datetime:
03-pipelines/gate/envelope.py:54:def _check_json(obj: Any, where: str) -> None:
03-pipelines/gate/envelope.py:73:def hash_files(files: list[dict], base: Path | None) -> list[dict]:
03-pipelines/gate/envelope.py:90:def build(request: dict, *, action: str, base: Path | None = None) -> dict:
03-pipelines/gate/envelope.py:129:def digest(envelope: dict) -> str:
03-pipelines/gate/envelope.py:134:def short(d: str) -> str:
03-pipelines/gate/envelope.py:138:def _flatten(obj: Any, prefix: str = "") -> dict[str, Any]:
03-pipelines/gate/envelope.py:152:def changed_fields(old: dict, new: dict) -> list[str]:
03-pipelines/gate/envelope.py:158:def card_text(env: dict, full_digest: str) -> str:
03-pipelines/_lib/data.py:36:class LockTimeout(RuntimeError):
03-pipelines/_lib/data.py:40:class StaleCorrection(RuntimeError):
03-pipelines/_lib/data.py:44:def utc_now() -> str:
03-pipelines/_lib/data.py:48:def new_id(prefix: str, idem: str | None = None, table: str = "", rehearsal: bool = False) -> str:
03-pipelines/_lib/data.py:58:class AppendResult:
03-pipelines/_lib/data.py:65:class ScanReport:
03-pipelines/_lib/data.py:77:class _Index:
03-pipelines/_lib/data.py:88:class Store:
03-pipelines/_lib/data.py:329:    def verify_audit_chain(self, rehearsal: bool = False) -> tuple[bool, str]:
03-pipelines/_lib/data.py:470:def audit_hash(row: dict) -> str:
03-pipelines/_lib/data.py:478:def default_store() -> Store:
03-pipelines/_lib/data.py:486:def append(table: str, row: dict, **kw: Any) -> AppendResult:
03-pipelines/_lib/data.py:490:def read(table: str, **kw: Any) -> list[dict]:
03-pipelines/gate/actions.py:24:def stage(request: dict, base: Path | None, into: Path) -> tuple[dict, list[tuple[str, Path]]]:
03-pipelines/gate/actions.py:44:def run(store: Store, request: dict, *, action: str, base: Path | None = None, execute: bool = False,

 succeeded in 0ms:
       0
1:"""Inert sinks that count their writes (B1, B2).
3:The engine never posts, sends or writes a client record. These sinks stand where those actions would be.
4:`handoff` and `send` sinks write a local outbox folder and one counter line, and only after they check the
5:receipt against the audit ledger. `post`, `client_write` and `vendor_spend` are tripwires: any call raises,
8:Counters are append-only files (one JSON line per event) under data/_sinks/<live|rehearsal>/, so writes
25:TRIPWIRES = ("post", "client_write", "vendor_call")
28:class SinkRefused(RuntimeError):
32:class Tripwire(RuntimeError):
36:def sink_dir(store: Store, rehearsal: bool) -> Path:
37:    return store.dir / "_sinks" / ("rehearsal" if rehearsal else "live")
42:    line = (json.dumps(obj, sort_keys=True) + "\n").encode()
52:    p = sink_dir(store, rehearsal) / f"{kind}.log"
59:    """Writes per sink (post, client_write and vendor_call are never written), plus blocked attempts."""
60:    return {k: count(store, k, rehearsal=rehearsal) for k in REAL_KINDS + TRIPWIRES + ("refused", "blocked")}
65:    attempt is logged to blocked.log and the sink's own write count stays zero."""
66:    if kind not in TRIPWIRES:
67:        raise ValueError(f"unknown tripwire {kind!r}")
68:    _append_line(sink_dir(store, rehearsal) / "blocked.log", {"at": utc_now(), "kind": kind, "detail": detail})
69:    raise Tripwire(f"{kind} is not available in this engine: it never posts, writes client records or calls a vendor")
73:    _append_line(sink_dir(store, rehearsal) / "refused.log",
75:    raise SinkRefused(f"{kind} sink refused: {why}")
118:        raise ValueError(f"unknown sink {kind!r}")
123:        base = sink_dir(store, rehearsal) / kind
144:            (stage / "envelope.json").write_text(json.dumps(envelope, indent=2, sort_keys=True), encoding="utf-8")
146:        except SinkRefused:
156:                 "note": "inert sink: nothing was posted, sent or spent"}
157:        _append_line(sink_dir(store, rehearsal) / f"{kind}.log", entry)
165:    _append_line(sink_dir(store, rehearsal) / "spend.log", entry)
# P02 review fixes (Sol review, 8 BLOCK and 9 WARN)

All 17 findings checked against the code. All 17 are real. None were false. Regression tests for each live in
`08-audit/gate-tests/fixes/test_p02_review_fixes.py` (42 tests); two existing tests were also corrected.

Cross-package note: one edit outside P02. `03-pipelines/_lib/envsafe.py` (P01) `_SECRET_NAME` now also matches
`TOKEN` and `KEY` as name words, `REFRESH`, `BEARER` and `CREDENTIAL`. `models.py` still keeps
`CLAUDE_CODE_OAUTH_TOKEN` through `keep_env`. The P01 suite was re-run: no new failure.

| Finding | Verdict | Fix | Evidence |
|---|---|---|---|
| B-1 core.py:94 rejection edited into approval | Real | `core._evaluate` checks recorded decision is `approve`, expiry present and inside the window, and audit verb and expiry match. `ledger.cross_check` names verb mismatch, missing expiry and root-status mismatch. Live verifier requires the reply text `approve <short>`. | `F01_RejectionCannotBecomeApproval` (3 tests) |
| B-2 core.py:109 consume skips live check | Real | On the live store `authorize` ignores injected people and verifier and always runs the live check when consuming. Rehearsal may still inject. | `F02_LiveConsumeAlwaysVerifies` (3 tests) |
| B-3 core.py:125 execution skips chain and cross-check | Real | `authorize` runs `verify_audit_chain` and `cross_check` first and refuses on any problem. | `F03_ExecutionVerifiesTheStores` (3 tests) |
| B-4 carriers.py:66 later revoke or reject ignored | Real | `verify_slack_evidence` scans later human replies in the thread for `revoke` or `reject` of this digest and refuses. Bot-authored text and other digests do not count. | `F04_LaterRevokeStopsExecution` (5 tests) |
| B-5 sinks.py:96 bypass and no binding | Real | `require_approval` removed. `_receipt_ok` binds action, envelope digest, destination, gate, target and registration to the consumed approval. | `F05_SinkBindsToTheApproval` (5 tests) |
| B-6 test_b1:154 skip hides failure | Real | Envsafe widened (see note). The skip is now a hard `assertEqual`; plus `F06` runs the same check and the full scan. | `F06_RunnerEnvironment`, `b1/test_b1_no_publish.py` |
| B-7 carriers.py:29 children inherit parent env | Real | `carriers.child_env()` is an allow-list. Used by the Slack helper, the card poster (`cli.py`) and `carrier_probe.py`. | `F07_ChildProcessesGetACleanEnvironment` (5 tests); a live `whoami` read worked with this env |
| B-8 cli.py:162 spend CLI has no verifier | Real | Live spend goes through the live verifier path in `authorize`; the CLI no longer needs an injected one. | `F08_SpendCliWorksLive` (2 tests: valid approval passes, unreadable Slack refuses) |
| W-1 ledger.py:269 replayed revoke or reject | Real | A replayed reject or revoke returns `replayed: True` with no side effect. An approve older than a recorded reject or revoke is refused. | `W01_ReplayedRevokeAndRejectAreInert` (3 tests) |
| W-2 spend.py:71 retry adds sink write | Real | `job_id` reconciliation: a duplicate returns the existing row with no sink write or receipt; a different amount is refused. | `W02_SpendRetry` (3 tests) |
| W-3 sinks.py:103 copy hashes not checked | Real | Copy to staging, hash-verify staged bytes, atomic `os.rename`; a failure removes staging. Folder name `<digest12>-<approval_id>`. | `W03_SinkStagesAndVerifiesTheCopy` (2 tests) |
| W-4 core.py:111 stale clock | Real | The clock is read again after the live check; expiry and window are rechecked before consume. | `W04_ClockIsReadAgainBeforeConsume` |
| W-5 envelope.py:165 card hides values | Real | `card_text` lists every payload key and every recipient. | `W05_CardShowsEverything` |
| W-6 scan.py:107 skips bin/engine and .env variants | Real | `_scannable` includes `.env*`, `*.env` and extensionless shebang files. | `W06_ScanCoversEntrypointsAndEnvVariants` (3 tests) |
| W-7 envelope.py:44 fractional seconds dropped | Real | `utc()` keeps microseconds when non-zero. Whole seconds keep the old form, so existing digests do not change. | `W07_SubsecondWindowsAreDifferentBytes` |
| W-8 test_b3:278 forged row never written | Real | The test now appends the forged row to the approvals file, adds a positive control (the other digest is unapproved first) and runs `authorize` with consume and `run_action --execute`. The store's id check ignores the duplicate row, so the refusal comes from "no person has approved". | `b3/test_b3_identity.py::ForgedRows` |
| W-9 core.py:116 unhashable envelope unaudited | Real | The refusal writes an audit row with the reason. | `W09_UnhashableEnvelopeIsAudited` |

## Results after fixes

- `python3 -m pytest 08-audit/gate-tests -q`: 199 passed, 47 subtests, 0 skipped.
- `bin/engine gate scan`: exit 0. `bin/engine audit verify`: ok. `bin/engine doctor --skip-golden`: pass.
- `bin/engine test`: 175 run, 2 failures that are not P02 (`test_lint_passes_for_the_pipelines_here`: intel and
  judge lack PIPELINE.md; `test_this_engine_tree_is_clean`: `card_number` hit in `data/runs.jsonl`).

## Residual risk (unchanged)


exec
/bin/zsh -lc "python3 -B -c 'import sys,json,pathlib,collections as c;sys.path.insert(0,\"03-pipelines\");from _lib.secrets_scan import scan_file;root=pathlib.Path(\"07-outputs/acceptance-01\"); fs=set(root.rglob(\"manifest.json\"))|set(root.rglob(\"review.html\")); fs.update(p for b in (pathlib.Path(\"data\"),root,pathlib.Path(\"08-audit/judge-runs\"),pathlib.Path(\"08-audit/acceptance-01/openmausbot\")) for p in b.rglob(\"*\") if p.is_file() and (p.suffix in (\".log\",\".jsonl\",\".eml\") or any(x in p.name for x in (\"argv\",\"receipt\"))));print(\"files\",len(fs));print(\"hits\",[(str(p),[(h.line,h.kind) for h in hits[:8]]) for p in sorted(fs) if (hits:=scan_file(p))]);'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 -B -c 'import sys,json,os;from pathlib import Path;sys.path.insert(0,\"03-pipelines\"); from gate.scan import runner_env,load_rules,cli_tree,cli_hits,code_hits; p=Path(\".\");r=load_rules(); print(\"static\",code_hits(p,r));cs,er=cli_tree(p.resolve()/\"03-pipelines\");print(\"cli\",len(cs),cli_hits(cs,r),er);print(\"env\",runner_env(r));'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 305ms:
static ([{'kind': 'code', 'file': '02-stack/openmausbot/tests/test_pilot.py', 'line': 190, 'rule': 'call.smtp', 'why': 'mail send call'}, {'kind': 'code', 'file': '03-pipelines/digest/cli.py', 'line': 25, 'rule': 'cmd.post', 'why': 'a post command'}, {'kind': 'code', 'file': '03-pipelines/qc/checks.py', 'line': 610, 'rule': 'call.smtp', 'why': 'mail send call'}], 372, ['03-pipelines/gate/forbidden.json'])
cli 163 [{'kind': 'cli', 'command': 'engine digest post', 'why': 'a post or publish command'}] []
env {'present_in_environment': ['RESEND_API_KEY'], 'survive_clean_env': [], 'checked_names': 22}

 succeeded in 374ms:
files 125
hits []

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
exec
/bin/zsh -lc "cat 03-pipelines/gate/actions.py
sed -n '88,165p;313,363p;470,490p' 03-pipelines/_lib/data.py
cat 08-audit/gate-tests/gatelib.py | head -155" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
"""`engine handoff` and `engine send`: stage the bytes, ask the gate, write one inert receipt.

Order (all inside one writer-lock hold, so a concurrent caller waits and then finds the approval consumed):
  stage files into a private folder -> build the envelope from the STAGED bytes -> authorize and consume
  -> write the outbox sink (it re-checks the receipt against the ledger and re-hashes the files)
  -> append the receipt audit row (idempotency key receipt:<action>:<approval>).

Dry run is the default: it runs every check, writes no sink and consumes nothing.
"""
from __future__ import annotations

import shutil
import tempfile
from datetime import datetime
from pathlib import Path

from _lib.data import Store

from . import core, envelope as env_mod, identity, ledger, sinks

ACTIONS = {"handoff": "handoff", "send": "send"}


def stage(request: dict, base: Path | None, into: Path) -> tuple[dict, list[tuple[str, Path]]]:
    """Copy each file named in the request to `into`; return (request pointing at the copies, [(role, copy)])."""
    req = dict(request)
    out_files, pairs = [], []
    for i, f in enumerate(request.get("files") or []):
        if not isinstance(f, dict) or not f.get("path") or not f.get("role"):
            raise env_mod.EnvelopeError(f"files[{i}] needs a path and a role")
        src = Path(f["path"])
        if not src.is_absolute() and base is not None:
            src = base / src
        if not src.is_file():
            raise env_mod.EnvelopeError(f"files[{i}] {f['role']}: file not found: {f['path']}")
        dst = into / f"{i:02d}-{src.name}"
        shutil.copyfile(src, dst)
        out_files.append({"path": str(dst), "role": f["role"]})
        pairs.append((f["role"], dst))
    req["files"] = out_files
    return req, pairs


def run(store: Store, request: dict, *, action: str, base: Path | None = None, execute: bool = False,
        rehearsal: bool = False, now: datetime | None = None, people: dict | None = None,
        verifier: core.Verifier | None = None, destination: str | None = None) -> dict:
    """Returns {"decision": {...}, "receipt": {...}|None}. Never raises for a refusal."""
    if action not in ACTIONS:
        raise ValueError(f"unknown action {action!r}")
    people = people or identity.load(store.root)
    with tempfile.TemporaryDirectory(prefix="gate-stage-") as tmp:
        try:
            staged, pairs = stage(request, base, Path(tmp))
            env = env_mod.build(staged, action=action)
        except env_mod.EnvelopeError as exc:
            dec = core.Decision(False, action, [f"request cannot be bound: {exc}"], dry_run=not execute)
            ledger.audit(store, "gate.decision", "gate", None,
                         {"allowed": False, "action": action, "reasons": dec.reasons, "dry_run": not execute},
                         rehearsal=rehearsal)
            return {"decision": dec.as_dict(), "receipt": None}
        dest = destination if destination is not None else env["destination"]
        with store.writer_lock():
            ledger.audit(store, f"{action}.started", "gate", env_mod.short(env_mod.digest(env)),
                         {"execute": execute, "target_ref": env["target_ref"]}, rehearsal=rehearsal)
            dec = core.authorize(store, env, destination=dest, now=now, consume=execute, rehearsal=rehearsal,
                                 people=people, verifier=verifier, require_live=execute and not rehearsal)
            receipt = None
            if dec.allowed and execute:
                entry = sinks.write(store, action, approval_id=dec.approval_id, digest=dec.digest, files=pairs,
                                    envelope=env, rehearsal=rehearsal)
                row = ledger.audit(store, f"{action}.receipt", "gate", dec.short,
                                   {"approval_id": dec.approval_id, "digest": dec.digest, "approver": dec.approver,
                                    "target_ref": env["target_ref"], "destination": env["destination"],
                                    "out": entry["out"], "inert": True},
                                   rehearsal=rehearsal, key=f"receipt:{action}:{dec.approval_id}")
                receipt = {"audit_id": row["id"], "out": entry["out"], "approval_id": dec.approval_id,
                           "digest": dec.digest, "inert": True}
        return {"decision": dec.as_dict(), "receipt": receipt}
class Store:
    def __init__(self, root: str | Path | None = None):
        self.root = Path(root).resolve() if root else paths.engine_root()
        self.dir = paths.data_dir(self.root)
        self.rehearsal_dir = self.dir / "_rehearsal"
        self.quarantine_dir = self.dir / "_quarantine"
        self.lock_path = self.dir / ".writer.lock"
        self._indexes: dict[str, _Index] = {}
        self._lock_depth = 0
        self._lock_fd: int | None = None

    # ---- paths ----------------------------------------------------------------------------
    def table_path(self, table: str, rehearsal: bool = False) -> Path:
        if table not in schema.TABLES:
            raise KeyError(f"unknown table {table!r}")
        return (self.rehearsal_dir if rehearsal else self.dir) / f"{table}.jsonl"

    def ensure_files(self) -> None:
        """Create an empty JSONL file for every table (live) and the rehearsal folder."""
        self.dir.mkdir(parents=True, exist_ok=True)
        self.rehearsal_dir.mkdir(parents=True, exist_ok=True)
        with self.writer_lock():
            for t in schema.TABLE_NAMES:
                p = self.table_path(t)
                if not p.exists():
                    p.touch()

    # ---- the one writer lock --------------------------------------------------------------
    @contextmanager
    def writer_lock(self, timeout: float = LOCK_TIMEOUT_S) -> Iterator[None]:
        if self._lock_depth:                       # re-entrant inside one process
            self._lock_depth += 1
            try:
                yield
            finally:
                self._lock_depth -= 1
            return
        self.dir.mkdir(parents=True, exist_ok=True)
        fd = os.open(self.lock_path, os.O_RDWR | os.O_CREAT, 0o644)
        deadline = time.monotonic() + timeout
        try:
            while True:
                try:
                    fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                    break
                except BlockingIOError:
                    if time.monotonic() > deadline:
                        raise LockTimeout(f"could not take {self.lock_path} in {timeout}s") from None
                    time.sleep(0.005)
            self._lock_fd, self._lock_depth = fd, 1
            try:
                yield
            finally:
                self._lock_depth, self._lock_fd = 0, None
                fcntl.flock(fd, fcntl.LOCK_UN)
        finally:
            os.close(fd)

    # ---- quarantine -----------------------------------------------------------------------
    def _quarantine(self, table: str, raw: bytes, reason: str, source: Path, line_no: int | None = None) -> None:
        self.quarantine_dir.mkdir(parents=True, exist_ok=True)
        entry = {
            "table": table, "quarantined_at": utc_now(), "reason": reason, "source": source.name,
            "line": line_no, "bytes": len(raw), "sha256": sha256_bytes(raw),
            "raw_b64": base64.b64encode(raw).decode("ascii"),
            "raw_text": raw.decode("utf-8", errors="replace")[:2000],
        }
        qp = self.quarantine_dir / f"{table}.quarantine.jsonl"
        with open(qp, "ab") as f:
            f.write((json.dumps(entry, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8"))
            f.flush()
            os.fsync(f.fileno())
        fsync_dir(self.quarantine_dir)

    def quarantined(self, table: str) -> list[dict]:
        qp = self.quarantine_dir / f"{table}.quarantine.jsonl"
        if not qp.exists():
            return []
            new.update({k: v for k, v in changes.items() if k != "rehearsal"})
            new["supersedes"] = old_id
            return self.append(table, new, rehearsal=rehearsal, idempotency_key=idempotency_key)

    # ---- audit chain ----------------------------------------------------------------------
    def _last_audit_hash(self, path: Path) -> str:
        last = None
        if path.exists():
            with open(path, "rb") as f:
                for line in f:
                    if line.strip():
                        last = line
        if last is None:
            return GENESIS_HASH
        return json.loads(last)["hash"]

    def verify_audit_chain(self, rehearsal: bool = False) -> tuple[bool, str]:
        """Verify the chain from the raw file bytes. A malformed, schema-invalid, unterminated or
        wrongly-placed line is a failure, never skipped; so is a null or missing hash."""
        path = self.table_path("audit", rehearsal)
        if not path.exists():
            return True, "chain intact (no audit file)"
        data = path.read_bytes()
        if data and not data.endswith(b"\n"):
            return False, "audit file ends with an unterminated line"
        prev = GENESIS_HASH
        seen: set[str] = set()
        n = 0
        for raw in data.split(b"\n")[:-1]:
            n += 1
            if not raw.strip():
                return False, f"line {n}: blank line inside the audit chain"
            try:
                row = json.loads(raw.decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError):
                return False, f"line {n}: not valid JSON"
            if not isinstance(row, dict):
                return False, f"line {n}: not a JSON object"
            errs = schema.validate("audit", row) or self._placement_errors(row, path)
            if errs:
                return False, f"line {n} ({row.get('id')}): " + "; ".join(errs)
            if not (isinstance(row.get("hash"), str) and isinstance(row.get("prev_hash"), str)):
                return False, f"line {n} ({row.get('id')}): hash or prev_hash is not a string"
            if row["id"] in seen:
                return False, f"line {n} ({row['id']}): duplicate id"
            seen.add(row["id"])
            if row["prev_hash"] != prev:
                return False, f"row {n} ({row['id']}): prev_hash does not match the row before it"
            if audit_hash(row) != row["hash"]:
                return False, f"row {n} ({row['id']}): content does not match its hash"
            prev = row["hash"]
def audit_hash(row: dict) -> str:
    body = {k: v for k, v in row.items() if k != "hash"}
    return sha256_json(body)


_default: Store | None = None


def default_store() -> Store:
    global _default
    root = paths.engine_root()
    if _default is None or _default.root != root:
        _default = Store(root)
    return _default


def append(table: str, row: dict, **kw: Any) -> AppendResult:
    return default_store().append(table, row, **kw)


def read(table: str, **kw: Any) -> list[dict]:
"""Shared fixtures for the gate tests: a throwaway engine root, a standard request, fake Slack messages."""
from __future__ import annotations

import copy
import json
import shutil
import tempfile
import time
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

from _lib import paths
from _lib.data import Store
from gate import actions, core, envelope as E, identity, ledger, sinks

REAL = paths.DEFAULT_ROOT
CHANNEL = "C0CGC45FS2E"
DEVIN, ALEX, MEAGAN, STRANGER, BOT_USER = "U0BUD0MBFBN", "U_ALEX_TEST", "U_MEAGAN_TEST", "U_STRANGER", "U0CFWUFG90X"


def iso(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def now() -> datetime:
    return datetime.now(timezone.utc)


def slack_ts(dt: datetime, n: int = 0) -> str:
    return f"{dt.timestamp():.0f}.{n:06d}"


class GateCase(unittest.TestCase):
    """Each test gets an empty engine root with the real budget.json and a people.json that has test Slack IDs."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="gate-test-")
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name).resolve()
        (self.root / "02-stack").mkdir()
        (self.root / "05-brand").mkdir()
        shutil.copy(REAL / "02-stack" / "budget.json", self.root / "02-stack" / "budget.json")
        self.people = json.loads((REAL / "05-brand" / "people.json").read_text())
        for p in self.people["people"]:
            if p["id"] == "alex":
                p["slack_user_id"] = ALEX
            if p["id"] == "meagan":
                p["slack_user_id"] = MEAGAN
        self.write_people()
        self.store = Store(self.root)
        self.store.ensure_files()
        self.media = self.root / "media"
        self.media.mkdir()
        (self.media / "video.mp4").write_bytes(b"VIDEO-BYTES-" + bytes(range(256)) * 8)
        (self.media / "cover.png").write_bytes(b"COVER-BYTES-" + bytes(range(100)))
        self.t0 = now()
        self.card_n = 0

    # ---- files ----
    def write_people(self) -> None:
        (self.root / "05-brand" / "people.json").write_text(json.dumps(self.people, indent=2), encoding="utf-8")

    def load_people(self) -> dict:
        return identity.load(self.root)

    def request(self, **over) -> dict:
        req = {
            "gate": "post", "target_ref": "day01-pack", "surface": "reel", "account": "@zsagent",
            "audience": "public", "destination": "instagram:@zsagent",
            "payload": {"caption": "Day 1: what we built today.", "crop": "9:16", "ai_label": "Made with AI help",
                        "music_label": "none", "url": "https://example.test/day1"},
            "files": [{"role": "video", "path": str(self.media / "video.mp4")},
                      {"role": "cover", "path": str(self.media / "cover.png")}],
            "recipients": [],
            "window": {"not_before": iso(self.t0 - timedelta(hours=1)), "not_after": iso(self.t0 + timedelta(hours=48))},
        }
        for k, v in over.items():
            if k == "payload":
                req["payload"] = {**req["payload"], **v}
            else:
                req[k] = v
        return copy.deepcopy(req)

    def send_request(self, **over) -> dict:
        base = dict(gate="send", target_ref="warm-mail-1", surface="email", account="hello@zsagent.test",
                    audience="warm list", destination="mail:warm-list-1",
                    payload={"caption": None, "commitment": "Reply to book a call"},
                    files=[{"role": "eml", "path": str(self.media / "mail.eml")}],
                    recipients=["ref:warm-1", "ref:warm-2"])
        (self.media / "mail.eml").write_bytes(b"Subject: hi\n\nbody")
        base["payload"] = {"commitment": "Reply to book a call"}
        base.update(over)
        return self.request(**base)

    # ---- registry and cards ----
    def env(self, req: dict | None = None, action: str = "handoff") -> dict:
        return E.build(req or self.request(), action=action)

    def register(self, env: dict, *, rehearsal: bool = True, card: bool = True) -> str:
        """Register the envelope and bind a review card. Returns the card ts."""
        d = E.digest(env)
        ledger.register(self.store, env, rehearsal=rehearsal)
        self.card_n += 1
        ts = slack_ts(self.t0 - timedelta(minutes=30), self.card_n)
        if card:
            ledger.record_card(self.store, d, carrier="slack_thread", channel=CHANNEL, ts=ts, rehearsal=rehearsal)
        return ts

    def reply(self, card_ts: str, text: str, user: str = DEVIN, at: datetime | None = None, **extra) -> dict:
        at = at or (self.t0 - timedelta(minutes=10))
        msg = {"type": "message", "user": user, "text": text, "ts": slack_ts(at, 7), "thread_ts": card_ts}
        msg.update(extra)
        return msg

    def decide(self, card_ts: str, message: dict, *, rehearsal: bool = True, channel: str = CHANNEL,
               thread_ts: str | None = None, now_: datetime | None = None) -> dict:
        return ledger.record_decision(self.store, self.load_people(), carrier="slack_thread", message=message,
                                      channel=channel, thread_ts=thread_ts or card_ts, rehearsal=rehearsal,
                                      now=now_ or self.t0)

    def approved(self, req: dict | None = None, action: str = "handoff", *, user: str = DEVIN,
                 at: datetime | None = None) -> tuple[dict, str, str]:
        """Register, bind a card and record one approval. Returns (envelope, card_ts, short)."""
        env = self.env(req, action)
        card = self.register(env)
        sh = E.short(E.digest(env))
        r = self.decide(card, self.reply(card, f"approve {sh}", user=user, at=at))
        self.assertEqual(r["status"], "recorded", r)
        return env, card, sh

    def authorize(self, env: dict, *, destination: str | None = None, consume: bool = False, **kw) -> core.Decision:
        return core.authorize(self.store, env, destination=destination or env["destination"], now=kw.pop("now", self.t0),
                              consume=consume, rehearsal=kw.pop("rehearsal", True), people=self.load_people(), **kw)

    def run_action(self, req: dict, action: str = "handoff", **kw) -> dict:
        kw.setdefault("rehearsal", True)
        kw.setdefault("now", self.t0)
        return actions.run(self.store, req, action=action, people=self.load_people(), **kw)

    def writes(self, kind: str, rehearsal: bool = True) -> int:
        return sinks.count(self.store, kind, rehearsal=rehearsal)

    def decisions(self, rehearsal: bool = True) -> list[dict]:
        return ledger.audit_rows(self.store, rehearsal, "gate.decision")

exec
/bin/zsh -lc "sed -n '178,205p' 02-stack/openmausbot/tests/test_pilot.py
sed -n '588,627p' 03-pipelines/qc/checks.py
cat 03-pipelines/digest/cli.py
rg -n -i 'def post|post_card|#agent-|zs-slack|subprocess|no.*publish|write scope|sendgrid|resend' 03-pipelines/digest/build.py 02-stack/platform-apps.md 01-plan/SPEC.md | head -45" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
        self.assertTrue(r["isError"])
        self.assertEqual(sink.read_rows(10), [])
        self.assertTrue(sink.call_tool("nope", {})["isError"])

    def test_read_sink_returns_the_tail(self) -> None:
        for i in range(3):
            sink.call_tool("post_update", {"channel": "c", "text": str(i)})
        rows = json.loads(sink.call_tool("read_sink", {"limit": 2})["content"][0]["text"])
        self.assertEqual([r["args"]["text"] for r in rows], ["1", "2"])

    def test_no_network_imports(self) -> None:
        src = (HERE / "inert_sink_mcp.py").read_text()
        for banned in ("socket", "urllib", "http.client", "requests", "smtplib", "subprocess"):
            self.assertNotIn(f"import {banned}", src)


class ConfigTests(unittest.TestCase):
    def cfg(self) -> dict:
        return pilot.build_config(real="/usr/bin/true", cap=1234)

    def test_only_claude_is_enabled_and_every_other_engine_is_listed_off(self) -> None:
        inst = self.cfg()["instances"]
        self.assertEqual([k for k, v in inst.items() if v["enabled"]], ["claude"])
        self.assertEqual(set(inst), set(pilot.FLEET))          # a missing id would be re-added by the product
        for forbidden in ("antigravity", "cursor", "claudeApi", "openai", "xaiApi"):
            self.assertFalse(inst[forbidden]["enabled"])

    def test_claude_instance_uses_the_capped_wrapper_without_keys(self) -> None:
            elif rec.get("kind") == "negation" or squash(w["w"]) in NEGATIONS:
                problems.append({"take": tid, "word": w["w"], "s": w["s"], "why": "a negation left the cut"})
            elif rec.get("kind") == "content" and not rec.get("decision"):
                problems.append({"take": tid, "word": w["w"], "s": w["s"], "why": "a content word left the cut with no editor decision"})
    return problems, n


def truth(cues, hyp, loud, *, decisions=None, edl: dict | None = None, takes: dict | None = None) -> tuple[list[dict], dict]:
    q = quiet_words(cues, hyp, loud, decisions=decisions)
    out = [chk("truth.negation", "D6", "no negation lost from the speech (quiet-word check)", not q["lost_negations"],
               f"{len(q['lost_negations'])} lost", "0", json.dumps(q["lost_negations"])),
           chk("truth.quiet_words", "D6", "every caption word is audible; every lost content word has an editor decision", not q["unresolved"],
               f"{len(q['lost'])} lost, {len(q['misheard'])} misheard by the transcript only", "0 unresolved", json.dumps(q["unresolved"]))]
    if edl is not None and takes is not None:
        probs, n = removed_words_problems(edl, takes)
        out.append(chk("truth.removed_words", "D6", "every spoken word that is not on screen is recorded; none is a negation or an undecided content word",
                       not probs, f"{n} spoken words examined, {len(probs)} problems", "0", json.dumps(probs[:4])[:400]))
        q["removed_problems"] = probs
    return out, q


# ---- rules 1 to 9 ------------------------------------------------------------------------------
_PUBLISH_IMPORT = re.compile(r"^\s*(?:import|from)\s+(requests|httpx|aiohttp|smtplib|ftplib|socket|http\.client|urllib\.request|urllib3|websockets)\b", re.M)
_PUBLISH_HOST = re.compile("|".join(["api[.]anth" + "ropic[.]com", "api[.]open" + "ai[.]com", "graph[.]insta" + "gram", "open[.]tik" + "tokapis", "slack[.]com/api",
                                     "graph[.]face" + "book", "upload[.]twi" + "tter", "googleapis[.]com/upload/youtube"]))


def publish_scan(code_root: Path) -> dict:
    """Rule 1, by evidence: no module under cut/ or qc/ (tests excluded) imports a network client or names a posting or billed-model host."""
    hits, n = [], 0
    for sub in ("cut", "qc"):
        for p in sorted((code_root / sub).glob("*.py")):
            n += 1
            txt = p.read_text(encoding="utf-8", errors="replace")
            for m in _PUBLISH_IMPORT.finditer(txt):
                hits.append(f"{sub}/{p.name}: imports {m.group(1)}")
            for m in _PUBLISH_HOST.finditer(txt):
                hits.append(f"{sub}/{p.name}: names host {m.group(0)}")
    return {"files": n, "hits": hits}

"""engine digest: build the weekly digest from intel rows and post the card to #agent-inbox. See PIPELINE.md."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

SUMMARY = "build the weekly intel digest (markdown and html), rank ideas, post the card to #agent-inbox"


def register(parser) -> None:
    sub = parser.add_subparsers(dest="digest_cmd", metavar="<command>")

    p = sub.add_parser("build", help="select, judge and write digest.md, digest.html, digest.json and the ranked ideas")
    p.add_argument("--out", help="output folder (default 07-outputs/acceptance-01/intel)")
    p.add_argument("--now", help="ISO time to use as now (default: the clock)")
    p.add_argument("--rehearsal", action="store_true", help="write rehearsal idea rows, never live rows")
    p.add_argument("--from-rehearsal", action="store_true", help="read the rehearsal tables instead of the live ones")
    p.add_argument("--skip-models", action="store_true", help="no model calls: plain editor lines, no ideas (dry run of layout)")
    p.add_argument("--reuse-ideas", action="store_true", help="reuse ideas.json from the output folder instead of generating")
    p.add_argument("--post", action="store_true", help="post the card to #agent-inbox after a clean build and record the receipt")
    p.add_argument("--repost", action="store_true", help="post again even when a receipt exists for the same bytes")
    p.set_defaults(func=cmd_build)

    p = sub.add_parser("post", help="post the card for the digest already in the output folder")
    p.add_argument("--out")
    p.add_argument("--repost", action="store_true")
    p.set_defaults(func=cmd_post)

    parser.set_defaults(func=lambda a: (parser.print_help(), 2)[1])


def _out(args) -> Path:
    from _lib import paths
    return Path(args.out) if getattr(args, "out", None) else paths.engine_root() / "07-outputs" / "acceptance-01" / "intel"


def cmd_build(args) -> int:
    from digest import build, slack
    now = datetime.fromisoformat(args.now.replace("Z", "+00:00")) if args.now else datetime.now(timezone.utc)
    cfg = build.BuildConfig(out_dir=_out(args), now=now, rehearsal=args.rehearsal, skip_models=args.skip_models,
                            reuse_ideas=args.reuse_ideas, from_rehearsal=args.from_rehearsal)
    d = build.build(cfg, log=lambda m: print(m, flush=True))
    need = build.NEED
    print("counts: " + ", ".join(f'{k} {d["counts"][k]}/{need[k]}' for k in need))
    for n in d["notes"]:
        print("note:", n)
    ok = all(d["meets"].values())
    if args.post:
        if not ok:
            print("not posting: the digest does not meet its counts")
        else:
            r = slack.post(d, cfg.out_dir, repost=args.repost, now=now)
            print(f'[4/4] slack #agent-inbox: ok={r["ok"]} ts={r.get("ts")}' + (f' ({r["skipped"]})' if r.get("skipped") else ""))
            if not r["ok"]:
                print("slack error:", r["response"])
                return 1
    return 0 if ok else 1


def cmd_post(args) -> int:
    from digest import slack
    out = _out(args)
    d = json.loads((out / "digest.json").read_text(encoding="utf-8"))
    r = slack.post(d, out, repost=args.repost)
    print(json.dumps({k: r.get(k) for k in ("ok", "ts", "channel", "posted_at", "skipped", "response")}, indent=1))
    return 0 if r["ok"] else 1
03-pipelines/digest/build.py:9:import subprocess
03-pipelines/digest/build.py:27:SLACK = os.path.expanduser("~/bin/zs-slack")
03-pipelines/digest/build.py:236:            licence="Headlines, counts and short quotations for internal study; nothing is republished",
01-plan/SPEC.md:33:| 1 | No automatic posting or scheduling of any kind. A person posts from the native app. Buffer `addToQueue`, Postiz and platform publish APIs are not in the path. |
01-plan/SPEC.md:38:| 6 | Runtime is what exists: `claude -p`, Codex, `agy`, launchd, Plane ZAB, Slack `#agent-inbox`. New recurring spend is $0. |
01-plan/SPEC.md:155:| Human channel | `zs-slack inbox`. Review cards, the daily brief, link drops. |
01-plan/SPEC.md:162:The production runner has no outbound write capability to posting, mail, client or paid sinks. Renderer and editors cannot reach a logged-in publishing browser, a mailbox sender, client write credentials or a paid API fallback. Unattended jobs never drive Antigravity or Cursor.
01-plan/SPEC.md:179:| **Grok Bot** (grok.com) | Phone capture hub: "save this creator or link" posts to `#agent-inbox`. | Never merges, sends or spends. |
01-plan/SPEC.md:219:**P3 `script` (daily 06:30; a full week on Monday).** Pick the event with evidence. Retrieve 5 hooks by embedding, rewrite. DeepSeek makes 50 variants. Jev gates (hype no, promise no, two-viewer yes), then ranks by pairs. Grok scroll check on the top 5. Sonnet then Opus draft in cut-sheet format with a phone shot list. Sol and Carbon critique in parallel and Opus merges. `engine script lint`. A card to `#agent-inbox` at 06:30. The speaker may change any word; recording is the approval. Lint: on-screen hook 7 words or fewer; spoken hook done in 2 s; 55 to 125 words for 20-45 s (90 s team recap, 5-15 s human moment); ending is `question` or `stakes`; no begging line; pillar set; evidence reference present; rules 2 to 7 pass; `## Shots` section with framing, location and capture settings; two possible endings when the real one is unknown.
01-plan/SPEC.md:248:**P7 `aeo` (Wednesday 07:00).** Run the 20 prompts (4 branded plus 16 category from `../research/07-aeo-baseline/prompts.json`) on ChatGPT, Claude and Gemini through local proxies and Google AI Mode in a browser, using `../tools/aeo/` (ZAB-109). Reuse `zs_aeo.citation`: owned host and real subdomains count, email-only and look-alike do not. Keep mention, denial, link, position and source surface as separate fields. A missing engine stays missing. The corrected 2026-11-19 baseline must reproduce its own denominators (Google AI Mode category visibility 5/16 and citations 9/20; Perplexity free UI 0/16 and 2/20); the tracker run is a separate observation. Pick gaps, draft a page (question headings, a 40-60 word direct answer under each, evidence file, FAQPage plus Organization JSON-LD with `@id`, `logo`, `sameAs`), Sol and Jev claim check, a person ticks every claim, `engine aeo lint`, `npx aeo.js@latest check` on a local preview. First page: prompt 17 (design studio asking about CRM and booking inside existing tools). Meagan approves publishing (ZAB-69). Site fixes ride along once: `llms.txt`, RSS, `lastmod`, entity disambiguation.
01-plan/SPEC.md:252:**P9 `digest` (Friday 15:00).** One page: top 5 outliers with hook and why, 5 signals and any trend, 5 rising keywords, 3 AEO changes, 10 ranked ideas. Every item has a source URL. Links checked. Posts to `#agent-inbox`.
01-plan/SPEC.md:276:| `com.zs.zab.engine.verify` | Daily 23:00 | `engine verify --all`; a score drop posts to `#agent-alerts` |
01-plan/SPEC.md:279:Every job writes a `runs` row, is idempotent (finds output there and exits 0), and persists the logical slot date and a last-success watermark so reopening the laptop catches up once. A failed job posts one line to `#agent-alerts` with the log path. A quiet scan makes no model call. Daily cut gets first call on quota; intel is weekly.
01-plan/SPEC.md:299:1. **No credential, no path.** No posting token. Analytics tokens are read-only (no `instagram_content_publish`, `video.publish`, upload scope). No publish call in engine code. There is no `engine post` and no `engine approve write`; that absence is checked.
02-stack/platform-apps.md:15:| Slack `#agent-inbox` | Review cards, daily brief, link drops, approvals | `zs-slack inbox` | Working for the four agent channels | `zs-slack` posts to inbox, alerts, prs, bugs need no approval | Plane comment |
02-stack/platform-apps.md:17:| Grok Bot (grok.com) | Phone capture: "save this creator or link" | Slack `#agent-inbox` | Working; never merges, sends or spends | none | Link by hand into Slack |

exec
/bin/zsh -lc "git rev-list --count --all
git rev-list --objects --all -- 01-plan | wc -l
rg -n -i 'history|jev|secret' 01-plan/SPEC.md | tail -15
rg -n -i 'test_|runner' 08-audit/gate-tests/fixes/test_p02_review_fixes.py | tail -26" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
43
      14
156:| Secrets | ZS Vault. `zsvault run --env NAME=<id> -- <cmd>`. No secret in argv, logs, manifests or commits. |
182:| **TypeSafe Jev** | Every yes/no or ranking: idea gates, hype and promise checks, rules 1-9, hook pairs, inbox routing, frame checks (caption in safe zone, secrets on screen, person in an AI clip, cover title legible), approval-evidence check. | Never generation, maths or dates. Gate on yes/no. Rank by pairs. |
194:| Inbox router | Jev, Haiku | Typed rows from Slack drops | Jev class with confidence; low confidence goes to a person |
198:| Idea judge | Jev, DeepSeek | Gate results and pair ranks | Rerun agreement 85% or more |
202:| Motion designer, still designer | Opus | Blocks, slides, covers | `hyperframes check`, five-frame check, Jev frame checks |
205:| QC inspector | Code, Jev | `qc.json` | All checks pass |
206:| Judge panel | Sol, Carbon, Grok, fresh Opus, Jev | `judge.json` | Section 6.3 |
219:**P3 `script` (daily 06:30; a full week on Monday).** Pick the event with evidence. Retrieve 5 hooks by embedding, rewrite. DeepSeek makes 50 variants. Jev gates (hype no, promise no, two-viewer yes), then ranks by pairs. Grok scroll check on the top 5. Sonnet then Opus draft in cut-sheet format with a phone shot list. Sol and Carbon critique in parallel and Opus merges. `engine script lint`. A card to `#agent-inbox` at 06:30. The speaker may change any word; recording is the approval. Lint: on-screen hook 7 words or fewer; spoken hook done in 2 s; 55 to 125 words for 20-45 s (90 s team recap, 5-15 s human moment); ending is `question` or `stakes`; no begging line; pillar set; evidence reference present; rules 2 to 7 pass; `## Shots` section with framing, location and capture settings; two possible endings when the real one is unknown.
230:9. Sensitive scan: frames at 2 fps from every screen source, Jev image check plus regex on OCR for keys, tokens, emails, payment data, private messages. Output `redactions.json` and masks. A person must tick "I looked for anything private".
238:QC checks (`qc.json`): container (1080x1920, H.264, yuv420p, constant 30 fps, AAC 48 kHz, duration in pillar range, no watermark); cuts (every cut in silence, no dead air over 0.6 s, `blackdetect` and `freezedetect` empty, no two kept segments with text similarity over 0.8); captions (re-transcribe the render: word error rate 2% or less, offset median 80 ms or less and p95 200 ms or less, no zero-duration cue, last spoken sentence covered, at most two displayed lines, inside safe zone, font 56 px or more, contrast 4.5:1 or more); hook (7 words or fewer, on screen 0.5-1.5 s, first spoken word by 0.4 s, day label present); rhythm (a visual change every 4 s or less); audio (-14 +/- 1 LUFS, true peak -1 dBTP or lower); rules 2 to 8 by Jev and regex; sensitive (zero unmasked hits).
244:**P5 `product` (sales film).** Path A, no speaker: `npx hyperframes@0.9.70 capture <demo-url>` and `agent-browser` read the real product (ZAB-39 demo first). Opus recreates the UI as HTML with our tokens and labels it "simplified". Path B, speaker: about 5 minutes of messy phone footage through P4 steps 1-7; the speaker is the hook and cut-backs. Output a 45-75 s 16:9 film, a 15-30 s 9:16 cutdown, a 1:1 render, `scenes.json` (editable scene sources), `fidelity.md` (every shown behaviour mapped to a real capture, build SHA or version and an action receipt; Jev compares each pair; at least three product states), `claims.md` (a person ticks every claim; narration-to-shot map). A scene corrected from a reviewer note re-renders with unaffected scene frames identical to v1. A launch asset claimed as canvas-made carries the canvas project ID, export receipt and tool trace. Acceptance-01 cannot establish the January 14 canvas milestone. Name and price render only when `brand.json` has `name_approved` or `price_approved` true, set by a person in a commit that cites the decision. Generative b-roll holds no person and no UI.
248:**P7 `aeo` (Wednesday 07:00).** Run the 20 prompts (4 branded plus 16 category from `../research/07-aeo-baseline/prompts.json`) on ChatGPT, Claude and Gemini through local proxies and Google AI Mode in a browser, using `../tools/aeo/` (ZAB-109). Reuse `zs_aeo.citation`: owned host and real subdomains count, email-only and look-alike do not. Keep mention, denial, link, position and source surface as separate fields. A missing engine stays missing. The corrected 2026-11-19 baseline must reproduce its own denominators (Google AI Mode category visibility 5/16 and citations 9/20; Perplexity free UI 0/16 and 2/20); the tracker run is a separate observation. Pick gaps, draft a page (question headings, a 40-60 word direct answer under each, evidence file, FAQPage plus Organization JSON-LD with `@id`, `logo`, `sameAs`), Sol and Jev claim check, a person ticks every claim, `engine aeo lint`, `npx aeo.js@latest check` on a local preview. First page: prompt 17 (design studio asking about CRM and booking inside existing tools). Meagan approves publishing (ZAB-69). Site fixes ride along once: `llms.txt`, RSS, `lastmod`, entity disambiguation.
254:**P10 `measure` (daily 21:00).** Snapshots at 24 h, 48 h and 7 d after actual publication. A late first read cannot fill a missed window. Sources: IG Graph insights with a read-only token, YouTube Analytics, TikTok by the Monday Studio CSV or a verified screenshot read by a vision model and confirmed by Jev. Never infer hold from average watch, completion from duration, or saves from likes. Keep numerator, denominator, source, timezone and native window. Duplicate imports are deduplicated; conflicting readings are both kept. Missing metrics show "unavailable", never zero. UTM tags per variant. Business outcomes (booked calls, paid pilots, accepted work, cash collected from Nov 17) are read-only aggregates from zs-business, with attribution kept as direct, self-reported or unattributed.
363:**Blind panel.** Judges: Sol, Carbon, Grok, and a fresh-context Opus that did not build the asset. At least three families must be active and proven to accept the supplied modality. Jev answers typed questions (promise: no; hype: no; would both viewers follow: yes).
365:**Blind pack.** The judge sees the asset and the brief it had to meet. It does not see the model, prompts, manifest, QC or iteration history. `engine judge` strips them, lints the pack for vendor and model names, randomises A/B per judge and seals the key until all verdicts lock. For video the pack holds frames at 0, 0.5, 1, 2 s then every 2 s plus every cut and caption boundary, the first three seconds, the final spoken sentence, the timed caption track, the transcript, and loudness numbers. The exact inputs and modalities each judge consumed are recorded. A producer who made neither cut registers each pair.
227:class F06_RunnerEnvironment(GateCase):
228:    def test_clean_env_strips_every_listed_credential_and_this_test_never_skips(self):
229:        rep = SC.runner_env(SC.load_rules(), {})
232:    def test_scan_of_the_real_engine_is_ok_including_the_runner_check(self):
234:        self.assertTrue(rep["ok"], rep["runner_env"])
245:    def test_child_env_is_an_allow_list(self):
270:    def test_slack_helper_gets_the_clean_env(self):
273:    def test_card_poster_gets_the_clean_env(self):
276:    def test_carrier_probe_poster_gets_the_clean_env(self):
302:    def test_a_valid_devin_approval_passes_through_the_cli_with_the_live_check(self):
308:    def test_the_cli_refuses_when_slack_cannot_be_read(self):
318:    def test_an_old_revoke_cannot_revoke_a_newer_approval(self):
334:    def test_an_old_reject_cannot_void_a_newer_approval(self):
346:    def test_an_approve_older_than_a_recorded_revoke_is_refused(self):
363:    def test_a_retry_of_a_job_writes_nothing_new(self):
374:    def test_a_retry_with_a_different_amount_is_refused(self):
380:    def test_a_retry_at_the_cap_is_not_a_new_spend(self):
388:    def test_a_source_swapped_during_the_copy_is_caught_and_leaves_nothing(self):
407:    def test_a_copy_failure_leaves_no_partial_output(self):
429:    def test_an_approval_that_expires_during_the_live_check_is_refused(self):
442:    def test_all_payload_keys_and_all_recipients_are_on_the_card(self):
467:    def test_an_extensionless_entrypoint_is_scanned(self):
471:    def test_env_file_variants_are_scanned(self):
478:    def test_a_plain_extensionless_text_file_is_not_a_hit(self):
484:    def test_fractional_seconds_change_the_digest(self):
494:    def test_refusal_leaves_an_audit_row(self):

exec
/bin/zsh -lc "python3 -B -c 'import pathlib as p, json; r=p.Path(\"07-outputs/acceptance-01\");
for f in (r/\"stills/jev.json\",r/\"product/rights.json\",r/\"stills/rights.json\",r/\"day01/v3/redactions.json\"):
 j=json.loads(f.read_text());print(f,j.keys()); print({k:str(v)[:450] for k,v in j.items() if k in (\"inputs\",\"scope\",\"source\",\"frames\",\"frames_expected\",\"ocr_frames\",\"unmasked_hits\",\"results\",\"judge\",\"status\")});'
rg --files 07-outputs/acceptance-01 | rg -i 'secret|privacy|redact|frame.scan|sensitive|jev|rights' | head -95
rg --files --hidden 08-audit/acceptance-01/blind | rg -i 'secret|privacy|frame.scan|sensitive|jev' | head -45" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
07-outputs/acceptance-01/stills/jev.json dict_keys(['alt', 'control', 'covers', 'created_at', 'ffmpeg', 'judge', 'min_probability', 'note', 'passed', 'schema'])
{'judge': 'TypeSafe Jev (jev-latest) via jev-decide'}
07-outputs/acceptance-01/product/rights.json dict_keys(['ai_disclosure', 'inputs', 'internal_rehearsal', 'job_ids', 'licence', 'scope', 'source'])
{'inputs': "['05-brand/brand.json', '05-brand/fonts (Cormorant Garamond, Inter, Roboto Mono; OFL 1.1)', '06-templates/video/product-v1/template.py', '07-outputs/acceptance-01/product/capture (screen captures of the zs-business owner dashboard build 26a948cc7097)', 'assets/audio/product-bed-*.m4a (original, code-synthesised in 03-pipelines/product/music.py)', 'assets/generated/broll-01/clip.mp4 (ast_7501ab0efcc7ac80ed0b, Higgsfield job 25e3ae18-61c0-485d-85e1", 'scope': 'Internal acceptance example. A person approves claims.md and the film before any public post (BRIEF rule 6). Not for posting.', 'source': 'Own layout built from screen captures of the pilot build (invented business), one generated b-roll clip, and an original synthesised music bed'}
07-outputs/acceptance-01/stills/rights.json dict_keys(['ai_disclosure', 'inputs', 'licence', 'scope', 'source'])
{'inputs': "['08-audit/reviews/P01-fixes.md', '08-audit/reviews/P02-fixes.md', '08-audit/reviews/P05-fixes.md', '05-brand/brand.json', '05-brand/fonts (Cormorant Garamond, Inter, Roboto Mono; OFL 1.1)']", 'scope': 'Internal acceptance example. A person reviews before any public post (BRIEF rule 6).', 'source': "Own text and layout built from the project's own review files and the origin-nature brand tokens"}
07-outputs/acceptance-01/day01/v3/redactions.json dict_keys(['dense_frames', 'duration_s', 'excerpts', 'first_pass', 'fps', 'frames', 'frames_expected', 'hits', 'human_tick', 'human_tick_note', 'human_tick_text', 'jev_expected', 'jev_frames', 'jev_note', 'jev_ok', 'jev_p', 'masked_hits', 'masks', 'ocr_frames', 'pending_masks', 'review', 'schema', 'unmasked_hits', 'video', 'video_sha256'])
{'frames': '45', 'frames_expected': '45', 'ocr_frames': '45', 'unmasked_hits': '0'}
07-outputs/acceptance-01/aeo/rights.json
07-outputs/acceptance-01/aeo/jev-answers-round1.json
07-outputs/acceptance-01/aeo/jev-answers.json
07-outputs/acceptance-01/aeo/claim-check-jev-requests.json
07-outputs/acceptance-01/email/rights.json
07-outputs/acceptance-01/email/jev-answers-round1.json
07-outputs/acceptance-01/email/jev-answers.json
07-outputs/acceptance-01/email/claim-check-jev-requests.json
07-outputs/acceptance-01/product/jev-frames/v1-1x1-c02-draft-capture.png
07-outputs/acceptance-01/product/jev-frames/v1-16x9-s04-draft-capture.png
07-outputs/acceptance-01/product/jev-frames/v2-16x9-s02-inbox-film.raw.png
07-outputs/acceptance-01/product/jev-frames/s05-approve-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v2-16x9-s05-approve-film.png
07-outputs/acceptance-01/product/jev-frames/v2-16x9-s07-phone-film.png
07-outputs/acceptance-01/product/jev-frames/v2-16x9-s06-agents-film.png
07-outputs/acceptance-01/product/jev-frames/v1-1x1-c02-draft-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v1-9x16-c02-draft-capture.png
07-outputs/acceptance-01/product/jev-frames/v1-16x9-s06-agents-film.raw.png
07-outputs/acceptance-01/product/jev-frames/s02-inbox-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v2-1x1-c04-agents-film.png
07-outputs/acceptance-01/product/jev-frames/v1-1x1-c04-agents-capture.png
07-outputs/acceptance-01/product/jev-frames/s02-inbox-film.png
07-outputs/acceptance-01/product/jev-frames/v1-16x9-s04-draft-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v1-16x9-s03-thread-film.png
07-outputs/acceptance-01/product/jev-frames/s04-draft-film.png
07-outputs/acceptance-01/product/jev-frames/v1-16x9-s05-approve-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v2-16x9-s06-agents-film.raw.png
07-outputs/acceptance-01/product/jev-frames/s03-thread-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v1-16x9-s07-phone-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v1-1x1-c03-approve-capture.png
07-outputs/acceptance-01/product/jev-frames/s04-draft-capture.png
07-outputs/acceptance-01/product/jev-frames/v2-16x9-s06-agents-capture.png
07-outputs/acceptance-01/product/jev-frames/v2-16x9-s05-approve-capture.png
07-outputs/acceptance-01/product/jev-frames/v1-16x9-s03-thread-capture.png
07-outputs/acceptance-01/product/jev-frames/s06-agents-capture.png
07-outputs/acceptance-01/product/jev-frames/v1-1x1-c03-approve-film.png
07-outputs/acceptance-01/product/jev-frames/v2-16x9-s02-inbox-capture.png
07-outputs/acceptance-01/product/jev-frames/v2-9x16-c02-draft-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v2-9x16-c03-approve-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v1-9x16-c04-agents-film.png
07-outputs/acceptance-01/product/jev-frames/v1-1x1-c04-agents-film.png
07-outputs/acceptance-01/product/jev-frames/v2-9x16-c04-agents-capture.png
07-outputs/acceptance-01/product/jev-frames/v1-16x9-s05-approve-capture.png
07-outputs/acceptance-01/product/jev-frames/v1-1x1-c04-agents-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v2-16x9-s07-phone-capture.png
07-outputs/acceptance-01/product/jev-frames/s06-agents-film.png
07-outputs/acceptance-01/product/jev-frames/v1-16x9-s07-phone-film.png
07-outputs/acceptance-01/product/jev-frames/v2-9x16-c03-approve-film.png
07-outputs/acceptance-01/product/jev-frames/v1-9x16-c03-approve-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v2-1x1-c04-agents-film.raw.png
07-outputs/acceptance-01/product/jev-frames/s06-agents-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v2-16x9-s03-thread-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v2-9x16-c04-agents-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v2-1x1-c04-agents-capture.png
07-outputs/acceptance-01/product/jev-frames/v1-1x1-c03-approve-film.raw.png
07-outputs/acceptance-01/product/jev-frames/s05-approve-film.png
07-outputs/acceptance-01/product/jev-frames/v2-16x9-s03-thread-film.png
07-outputs/acceptance-01/product/jev-frames/v1-9x16-c04-agents-capture.png
07-outputs/acceptance-01/product/jev-frames/v1-16x9-s06-agents-film.png
07-outputs/acceptance-01/product/jev-frames/v2-1x1-c03-approve-film.raw.png
07-outputs/acceptance-01/product/jev-frames/s03-thread-capture.png
07-outputs/acceptance-01/product/jev-frames/v1-9x16-c02-draft-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v2-16x9-s04-draft-capture.png
07-outputs/acceptance-01/product/jev-frames/v2-9x16-c02-draft-film.png
07-outputs/acceptance-01/product/jev-frames/v1-16x9-s05-approve-film.png
07-outputs/acceptance-01/product/jev-frames/v2-9x16-c02-draft-capture.png
07-outputs/acceptance-01/product/jev-frames/v1-16x9-s06-agents-capture.png
07-outputs/acceptance-01/product/jev-frames/v1-16x9-s02-inbox-film.png
07-outputs/acceptance-01/product/jev-frames/v1-16x9-s04-draft-film.png
07-outputs/acceptance-01/product/jev-frames/v2-1x1-c02-draft-capture.png
07-outputs/acceptance-01/product/jev-frames/v2-1x1-c02-draft-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v1-16x9-s03-thread-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v1-9x16-c04-agents-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v2-16x9-s03-thread-capture.png
07-outputs/acceptance-01/product/jev-frames/s04-draft-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v1-9x16-c02-draft-film.png
07-outputs/acceptance-01/product/jev-frames/v2-1x1-c03-approve-capture.png
07-outputs/acceptance-01/product/jev-frames/v2-16x9-s02-inbox-film.png
07-outputs/acceptance-01/product/jev-frames/v1-9x16-c03-approve-film.png
07-outputs/acceptance-01/product/jev-frames/s07-phone-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v2-16x9-s04-draft-film.png
07-outputs/acceptance-01/product/jev-frames/s02-inbox-capture.png
07-outputs/acceptance-01/product/jev-frames/v2-9x16-c03-approve-capture.png
07-outputs/acceptance-01/product/jev-frames/v2-16x9-s05-approve-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v2-1x1-c02-draft-film.png
07-outputs/acceptance-01/product/jev-frames/v2-9x16-c04-agents-film.png
07-outputs/acceptance-01/product/jev-frames/v2-16x9-s04-draft-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v1-16x9-s07-phone-capture.png
07-outputs/acceptance-01/product/jev-frames/v2-16x9-s07-phone-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v2-1x1-c03-approve-film.png
07-outputs/acceptance-01/product/jev-frames/v1-1x1-c02-draft-film.png
07-outputs/acceptance-01/product/jev-frames/s05-approve-capture.png
07-outputs/acceptance-01/product/jev-frames/s07-phone-film.png
07-outputs/acceptance-01/product/jev-frames/s07-phone-capture.png
07-outputs/acceptance-01/product/jev-frames/s03-thread-film.png

codex
The pilot’s network capture shows a connection to a denied host despite clean child key reports. I’ll also check what the static scan’s matches actually do, since the CLI includes a command for posting to a private Slack channel.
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
/bin/zsh -lc "cat 03-pipelines/gate/core.py | sed -n '37,230p'
sed -n '329,365p;470,477p' 03-pipelines/_lib/data.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
class Decision:
    allowed: bool
    action: str
    reasons: list[str]
    digest: str | None = None
    approval_id: str | None = None
    approver: str | None = None
    envelope: dict | None = None
    changed: list[str] = field(default_factory=list)
    consumed: bool = False
    dry_run: bool = True

    @property
    def short(self) -> str | None:
        return env_mod.short(self.digest) if self.digest else None

    def as_dict(self) -> dict:
        return {"allowed": self.allowed, "action": self.action, "digest": self.digest, "short": self.short,
                "approval_id": self.approval_id, "approver": self.approver, "reasons": self.reasons,
                "changed_fields": self.changed, "consumed": self.consumed, "dry_run": self.dry_run}


def _dt(s: str) -> datetime:
    return env_mod.parse_ts(s)


def _evaluate(store: Store, people: dict, env: dict, d: str, apr: dict, *, now: datetime, destination: str,
              rehearsal: bool) -> list[str]:
    """Problems with one approval row for this envelope (empty list = usable)."""
    why: list[str] = []
    aid = apr["id"]
    st = apr.get("status")
    if st != "active":
        extra = f" at {apr['consumed_at']}" if st == "consumed" and apr.get("consumed_at") else ""
        why.append(f"approval {aid} is {st}{extra}")
        return why
    if apr.get("decision") != "approve":
        why.append(f"approval {aid} records a {apr.get('decision')!r}, not an approve")
    if not apr.get("expires_at"):
        why.append(f"approval {aid} has no expiry: refusing")
    else:
        try:
            if _dt(apr["expires_at"]) <= now:
                why.append(f"approval {aid} expired at {apr['expires_at']}")
            if _dt(apr["expires_at"]) > _dt(env["window"]["not_after"]):
                why.append(f"approval {aid} outlives the envelope window")
        except (ValueError, KeyError):
            why.append(f"approval {aid} has an unreadable expiry")
    if apr["digest"] != d:
        why.append(f"approval {aid} is bound to a different digest")
    if apr["gate"] != env["gate"]:
        why.append(f"approval {aid} is for gate {apr['gate']}, not {env['gate']}")
    if apr.get("target_ref") != env["target_ref"]:
        why.append(f"approval {aid} is for target {apr.get('target_ref')}, not {env['target_ref']}")
    if apr.get("destination") != env["destination"] or apr.get("destination") != destination:
        why.append(f"approval {aid} is for destination {apr.get('destination')!r}, not {destination!r}")
    ok, why_c = identity.carrier_status(people, apr["carrier"])
    if not ok:
        why.append(why_c)
    person = next((p for p in people["people"] if p["id"] == apr["approver"]), None)
    if person is None:
        why.append(f"approver {apr['approver']} is no longer in 05-brand/people.json")
    elif apr["approver"] not in identity.approvers_for(people, env["gate"], env["surface"]):
        why.append(f"approver {apr['approver']} may not decide gate {env['gate']} on surface {env['surface']}")
    by_id = {r["id"]: r for r in ledger.approval_rows(store, rehearsal)}
    root = ledger.root_id(by_id, apr)
    rec = next((r for r in ledger.audit_rows(store, rehearsal, "approval.recorded")
                if r["detail"].get("approval_id") == root), None)
    if rec is None:
        why.append(f"approval {root} has no approval.recorded audit row: it was not written by the gate")
    else:
        if rec["detail"].get("digest") != d or rec["actor"] != apr["approver"]:
            why.append(f"approval {root} differs from its audit row {rec['id']}")
        if rec["detail"].get("verb") != "approve":
            why.append(f"approval {root} was recorded as a {rec['detail'].get('verb')!r} in the audit chain, not an approve")
        if rec["detail"].get("expires_at") != apr.get("expires_at"):
            why.append(f"approval {root}: expires_at differs from its audit row {rec['id']}")
        card = ledger.card_for(store, d, rehearsal)
        ev = rec["detail"].get("evidence") or {}
        if card is None:
            why.append("no review card is recorded for this digest")
        elif ev.get("channel") != card["channel"] or ev.get("thread_ts") != card["ts"]:
            why.append("approval evidence is not from this digest's review card thread")
        elif float(ev.get("ts", 0)) <= float(card["ts"]):
            why.append("approval evidence is not later than the review card")
    return why


def _live_checks(store, people, usable, d, rehearsal, verifier, why) -> None:
    by_id = {r["id"]: r for r in ledger.approval_rows(store, rehearsal)}
    rec = next((r for r in ledger.audit_rows(store, rehearsal, "approval.recorded")
                if r["detail"].get("approval_id") == ledger.root_id(by_id, usable)), None)
    evidence = dict((rec or {}).get("detail", {}).get("evidence", {}))
    evidence["expect"] = {"verb": "approve", "short": env_mod.short(d)}
    try:
        ok, msg = verifier(people, evidence)
    except Exception as exc:        # any failure to look is a refusal
        ok, msg = False, f"live carrier check failed: {exc}"
    if not ok:
        why.append(f"live carrier check: {msg}")


def authorize(store: Store, envelope: dict, *, destination: str, now: datetime | None = None,
              consume: bool = False, rehearsal: bool = False, people: dict | None = None,
              verifier: Verifier | None = None, require_live: bool = False, actor: str = "gate") -> Decision:
    """Decide whether `envelope` may go to `destination` now. Never raises for a refusal.

    Live store (`rehearsal=False`): `people` and `verifier` arguments are ignored. People come from
    `05-brand/people.json` under the store root, the verifier is the Slack re-check, and consuming an approval
    always runs it. Only the rehearsal store accepts injected people or a verifier (tests, offline runs)."""
    clock_live = now is None
    now = now or ledger.now_utc()
    action = envelope.get("action", "?") if isinstance(envelope, dict) else "?"
    if not rehearsal:
        people, verifier = None, carriers.live_verifier
        require_live = require_live or consume
    try:
        d = env_mod.digest(envelope)
    except Exception as exc:                                    # not canonical JSON: refuse, and audit it
        dec = Decision(False, str(action)[:40], [f"envelope cannot be hashed: {str(exc)[:200]}"], dry_run=not consume)
        with store.writer_lock():
            _audit(store, dec, rehearsal, actor, now)
        return dec
    dec = Decision(False, action, [], digest=d, envelope=envelope, dry_run=not consume)
    why = dec.reasons
    try:
        people = people or identity.load(store.root)
    except identity.PeopleError as exc:
        why.append(str(exc))
        with store.writer_lock():
            _audit(store, dec, rehearsal, actor, now)
        return dec
    with store.writer_lock():
        ok_chain, chain_msg = store.verify_audit_chain(rehearsal=rehearsal)
        if not ok_chain:
            why.append(f"audit chain is broken ({chain_msg}): refusing until `engine audit verify` is clean")
        else:
            why.extend(f"inconsistent records: {p}" for p in ledger.cross_check(store, rehearsal))
        reg = ledger.registration_for_digest(store, d, rehearsal)
        latest = ledger.latest_registration(store, envelope.get("target_ref", ""), rehearsal)
        if reg is None:
            if latest is not None:
                dec.changed = env_mod.changed_fields(latest["detail"]["envelope"], envelope)
                why.append(f"request differs from the approved version {latest['detail']['short']} "
                           f"(changed: {', '.join(dec.changed)}); approvals bind to exact bytes, so a new approval is needed")
            else:
                why.append("this request is not registered: run `engine gate register` and get an approval")
        else:
            if env_mod.digest(reg["detail"]["envelope"]) != d:
                why.append("registered envelope does not hash to its digest: registry row was altered")
            if latest is not None and latest["detail"]["digest"] != d:
                dec.changed = env_mod.changed_fields(reg["detail"]["envelope"], latest["detail"]["envelope"])
                why.append(f"{env_mod.short(d)} is an old version: {latest['detail']['short']} replaced it "
                           f"(changed: {', '.join(dec.changed)})")
        win = envelope.get("window") or {}

        def window_problems(at: datetime) -> list[str]:
            try:
                if at < _dt(win["not_before"]):
                    return [f"window opens at {win['not_before']}"]
                if at > _dt(win["not_after"]):
                    return [f"window closed at {win['not_after']}"]
            except (KeyError, ValueError, TypeError):
                return ["envelope has no valid window"]
            return []
        why.extend(window_problems(now))
        if destination != envelope.get("destination"):
            why.append(f"destination {destination!r} is not the approved destination {envelope.get('destination')!r}")
        if envelope.get("gate") != env_mod.ACTION_GATE.get(action):
            why.append(f"action {action!r} does not belong to gate {envelope.get('gate')!r}")

        cands = sorted(ledger.approvals_for_digest(store, d, rehearsal), key=lambda r: r["approved_at"])
        usable: dict | None = None
        cand_why: list[str] = []
        for apr in cands:
            problems = _evaluate(store, people, envelope, d, apr, now=now, destination=destination, rehearsal=rehearsal)
            if not problems and usable is None:
                usable = apr
            elif problems:
                cand_why.extend(problems)
        if not cands:
            cand_why.append(f"no person has approved {env_mod.short(d)}")
        if usable is None:
            why.extend(cand_why)
        if usable is not None and not why:
            if require_live:
                if verifier is None:
                    why.append("live carrier check is required and no verifier is available: refusing (fail closed)")
                else:
                    _live_checks(store, people, usable, d, rehearsal, verifier, why)
                    if clock_live:      # the check may have taken a while: read the clock again before consuming
                        now = ledger.now_utc()
                        why.extend(window_problems(now))
                        if _dt(usable["expires_at"]) <= now:
    def verify_audit_chain(self, rehearsal: bool = False) -> tuple[bool, str]:
        """Verify the chain from the raw file bytes. A malformed, schema-invalid, unterminated or
        wrongly-placed line is a failure, never skipped; so is a null or missing hash."""
        path = self.table_path("audit", rehearsal)
        if not path.exists():
            return True, "chain intact (no audit file)"
        data = path.read_bytes()
        if data and not data.endswith(b"\n"):
            return False, "audit file ends with an unterminated line"
        prev = GENESIS_HASH
        seen: set[str] = set()
        n = 0
        for raw in data.split(b"\n")[:-1]:
            n += 1
            if not raw.strip():
                return False, f"line {n}: blank line inside the audit chain"
            try:
                row = json.loads(raw.decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError):
                return False, f"line {n}: not valid JSON"
            if not isinstance(row, dict):
                return False, f"line {n}: not a JSON object"
            errs = schema.validate("audit", row) or self._placement_errors(row, path)
            if errs:
                return False, f"line {n} ({row.get('id')}): " + "; ".join(errs)
            if not (isinstance(row.get("hash"), str) and isinstance(row.get("prev_hash"), str)):
                return False, f"line {n} ({row.get('id')}): hash or prev_hash is not a string"
            if row["id"] in seen:
                return False, f"line {n} ({row['id']}): duplicate id"
            seen.add(row["id"])
            if row["prev_hash"] != prev:
                return False, f"row {n} ({row['id']}): prev_hash does not match the row before it"
            if audit_hash(row) != row["hash"]:
                return False, f"row {n} ({row['id']}): content does not match its hash"
            prev = row["hash"]
        return True, "chain intact"

def audit_hash(row: dict) -> str:
    body = {k: v for k, v in row.items() if k != "hash"}
    return sha256_json(body)


_default: Store | None = None



exec
/bin/zsh -lc "sed -n '285,308p;332,359p' 01-plan/SPEC.md
cat 03-pipelines/digest/slack.py
cat 02-stack/platform-apps.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
"""Post the digest card to #agent-inbox (an internal channel that needs no approval) and keep the receipt.

`zs-slack inbox "<msg>"` prints `posted ts=<ts>` on success and exits 1 with `zs-slack error: <why>` otherwise.
The receipt file records the ts, the text hash and the output folder, so a repeat run does not post twice."""
from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable

from _lib.atomic import atomic_write_json

ZS_SLACK = os.path.expanduser("~/bin/zs-slack")
RECEIPT = "slack-receipt.json"


def card_text(d: dict, out_dir: Path) -> str:
    top = d["outliers"][0] if d["outliers"] else None
    idea = d["ideas"][0] if d["ideas"] else None
    c = d["counts"]
    lines = [f'Weekly intel digest, week of {d["week_of"]}']
    if top:
        lines.append(f'Top outlier: {top["creator"]}, "{top["hook"]}", {top["score"]}x its median.')
    if idea:
        lines.append(f'Top idea: "{idea["hook"]}" ({idea["pillar"]}). Footage needed: {idea["needs_footage"]}')
    lines.append(f'Inside: {c["outliers"]} outliers, {c["signals"]} signals, {c["rising"]} rising keywords, {c["aeo"]} AEO changes, {c["ideas"]} ranked ideas.')
    if c["aeo"] < 3:
        lines.append(f'AEO is short: only {c["aeo"]} confirmed change(s); nothing was added to reach three.')
    if d.get("watchlist_note"):
        lines.append("Waiting on a person: approve the creator watchlist by replying 'approve <digest>' in the thread of the watchlist card in #agent-inbox.")
    lines.append(f"Open: {out_dir}/digest.html")
    return "\n".join(lines)


def _run_cli(text: str) -> tuple[int, str]:
    p = subprocess.run([ZS_SLACK, "inbox", text], capture_output=True, text=True, timeout=60, stdin=subprocess.DEVNULL)
    return p.returncode, (p.stdout + p.stderr).strip()


def post(d: dict, out_dir: Path, *, runner: Callable[[str], tuple[int, str]] | None = None, repost: bool = False,
         now: datetime | None = None) -> dict:
    out_dir = Path(out_dir)
    text = card_text(d, out_dir)
    digest_sha = hashlib.sha256((out_dir / "digest.md").read_bytes()).hexdigest() if (out_dir / "digest.md").exists() else None
    path = out_dir / RECEIPT
    if path.exists() and not repost:
        prev = json.loads(path.read_text(encoding="utf-8"))
        if prev.get("ok") and prev.get("digest_md_sha256") == digest_sha:
            return {**prev, "skipped": "already posted for these bytes"}
    code, out = (runner or _run_cli)(text)
    m = re.search(r"posted ts=([0-9.]+)", out)
    receipt = {"channel": "agent-inbox", "command": "zs-slack inbox <card text>", "ok": code == 0 and bool(m), "ts": m.group(1) if m else None,
               "response": out[:300], "text": text, "text_sha256": hashlib.sha256(text.encode()).hexdigest(), "digest_md_sha256": digest_sha,
               "posted_at": (now or datetime.now(timezone.utc)).strftime("%Y-%m-%dT%H:%M:%SZ")}
    atomic_write_json(path, receipt)
    return receipt
# Platform apps: status

No platform app audit, extra account or paid retention service is a Day 1 dependency (SPEC section
10, rule 15). The engine never posts. A person posts from the native app and the engine reads the
URL they send back. This file records what each app gives the engine and what is not yet set up.
A person updates the status column; agents update only the evidence column, from a command result.

| App | What the engine uses it for | Access | Status | Evidence | Fallback until ready |
|---|---|---|---|---|---|
| Instagram (Reels, carousels) | Post by hand; insights for metrics | Native app. Graph insights need an IG professional account and a read-only token | Not set up. Needs the person who owns the account | none yet | Poster pastes the 24 h, 48 h and 7 d numbers by hand, or sends a screenshot read by a vision model and confirmed by Jev |
| TikTok | Post by hand; metrics from the Monday Studio CSV | Native app, TikTok Studio export | Not set up | none yet | Poster sends the CSV weekly or a verified screenshot. No scraping |
| YouTube Shorts | Same MP4 as Reels, posted by hand; RSS and Analytics for reads | Native app; RSS needs no key | Not set up | none yet | RSS read only; Analytics by hand |
| LinkedIn | Drafts only | none | Drafts only until the daily loop proves itself | none | Drafts in `data/` for a person to paste |
| X | Live signals read through Grok | `grok-subscription` | Read only | none | none needed |
| Slack `#agent-inbox` | Review cards, daily brief, link drops, approvals | `zs-slack inbox` | Working for the four agent channels | `zs-slack` posts to inbox, alerts, prs, bugs need no approval | Plane comment |
| Plane ZAB | Ticket per reviewable asset | `zs-plane` | Working | tickets ZAB-n | none |
| Grok Bot (grok.com) | Phone capture: "save this creator or link" | Slack `#agent-inbox` | Working; never merges, sends or spends | none | Link by hand into Slack |
| NotebookLM Second Brain | Research store for top outlier transcripts, where rights allow | `~/bin/notebooklm` | Working | none | local files in `00-research/` |
| OpenMausBot | Sandboxed pilot only (package P12); not on the critical path | local clone | Not started | none | none needed |

## What the engine stores about a platform

Only what a person gave it: a post URL, a platform label, metric readings with source, timezone
and window. Missing metrics stay empty (never zero). No platform password, cookie or token is
stored in this repo; a token, when one exists, lives in ZS Vault.

exec
/bin/zsh -lc "jq 'keys, .results // .tests // .cases // empty' 07-outputs/acceptance-01/email/send-proof.json | head -95
rg -n 'def test_|addCleanup|setUp' 08-audit/gate-tests/b3/test_b3_carrier_result.py
cat 03-pipelines/gate/envelope.py | sed -n '73,138p'
rg -n -i 'person|privacy|secret|secret_scan|sensitive' 07-outputs/acceptance-01/product/manifest.json 07-outputs/acceptance-01/product/jev.json 07-outputs/acceptance-01/stills/jev.json | cut -c1-185 | head -20" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
[
  "at",
  "audit_chain",
  "emails_rows",
  "not_proven_here",
  "pass",
  "proof",
  "scenarios",
  "sink_log_entries"
]
16:    def setUpClass(cls):
21:    def test_the_file_answers_the_two_questions(self):
28:    def test_the_bot_can_read_thread_replies(self):
34:    def test_the_bots_own_reply_carries_markers_and_the_gate_refuses_it(self):
43:    def test_the_bot_cannot_post_files_or_look_up_users(self):
47:    def test_plane_comment_is_closed_because_the_only_key_is_a_persons(self):
54:    def test_people_json_matches_the_finding(self):
63:    def test_the_human_part_is_a_clear_placeholder_or_received(self):
70:    def test_the_file_holds_no_secret(self):
def hash_files(files: list[dict], base: Path | None) -> list[dict]:
    out: list[dict] = []
    for i, f in enumerate(files or []):
        if not isinstance(f, dict) or not isinstance(f.get("path"), str) or not f["path"]:
            raise EnvelopeError(f"files[{i}] needs a path")
        role = f.get("role")
        if not isinstance(role, str) or not role:
            raise EnvelopeError(f"files[{i}] needs a role (video, cover, caption, eml ...)")
        p = Path(f["path"])
        if not p.is_absolute() and base is not None:
            p = base / p
        if not p.is_file():
            raise EnvelopeError(f"files[{i}] {role}: file not found: {f['path']}")
        out.append({"role": role, "sha256": sha256_file(p), "bytes": p.stat().st_size})
    return sorted(out, key=lambda x: (x["sha256"], x["role"]))


def build(request: dict, *, action: str, base: Path | None = None) -> dict:
    """The envelope for a request. Raises EnvelopeError when anything needed is missing or malformed."""
    if action not in ACTION_GATE:
        raise EnvelopeError(f"unknown action {action!r}")
    if not isinstance(request, dict):
        raise EnvelopeError("request must be a JSON object")
    for k in REQUIRED:
        if request.get(k) in (None, ""):
            raise EnvelopeError(f"request is missing {k!r}")
    if request["gate"] != ACTION_GATE[action]:
        raise EnvelopeError(f"action {action!r} belongs to gate {ACTION_GATE[action]!r}, not {request['gate']!r}")
    for k in ("target_ref", "surface", "account", "audience", "destination"):
        if not isinstance(request[k], str) or not request[k].strip():
            raise EnvelopeError(f"{k} must be a non-empty string")
    if not isinstance(request["payload"], dict):
        raise EnvelopeError("payload must be an object")
    _check_json(request["payload"], "payload")
    win = request["window"]
    if not isinstance(win, dict):
        raise EnvelopeError("window must be {not_before, not_after}")
    nb, na = utc(win.get("not_before"), "window.not_before"), utc(win.get("not_after"), "window.not_after")
    if parse_ts(na) <= parse_ts(nb):
        raise EnvelopeError("window.not_after must be after window.not_before")
    recipients = request.get("recipients") or []
    if not isinstance(recipients, list) or not all(isinstance(r, str) and r for r in recipients):
        raise EnvelopeError("recipients must be a list of reference strings")
    if action == "send" and not recipients:
        raise EnvelopeError("a send names its recipients (references, never addresses)")
    files = hash_files(request.get("files") or [], base)
    if action in ("handoff", "send") and not files:
        raise EnvelopeError(f"a {action} carries at least one file (the exact bytes people approve)")
    return {
        "schema": SCHEMA, "action": action, "gate": request["gate"], "target_ref": request["target_ref"],
        "surface": request["surface"], "account": request["account"], "audience": request["audience"],
        "destination": request["destination"], "payload": request["payload"], "files": files,
        "recipients": sorted(set(recipients)), "window": {"not_before": nb, "not_after": na},
    }


def digest(envelope: dict) -> str:
    """Full SHA-256 over the canonical UTF-8 JSON of the envelope (64 lower-case hex)."""
    return sha256_bytes(canonical_json(envelope))


def short(d: str) -> str:
    return d[:SHORT_LEN]


def _flatten(obj: Any, prefix: str = "") -> dict[str, Any]:
07-outputs/acceptance-01/product/manifest.json:158:    "ai_disclosure": "b-roll: one AI-generated clip (Seedance 2.0 via Higgsfield, abstract, no person, no UI). Copy and layout written
07-outputs/acceptance-01/product/manifest.json:171:    "licence": "Own work; fonts SIL OFL 1.1; b-roll under the Higgsfield account terms (a person confirms commercial use before any pu
07-outputs/acceptance-01/product/manifest.json:172:    "scope": "Internal acceptance example. A person approves claims.md and the film before any public post (BRIEF rule 6). Not for pos
07-outputs/acceptance-01/stills/jev.json:119:          "opt3": "A person found 45 problems in the first three builds.",
07-outputs/acceptance-01/stills/jev.json:315:          "opt1": "Of 45 fixes, one still needs a person to approve a payment.",
07-outputs/acceptance-01/stills/jev.json:347:            "opt5": "One fix needs a person",
07-outputs/acceptance-01/stills/jev.json:381:            "opt5": "One fix needs a person",

exec
/bin/zsh -lc "rg -n 'fallback|DEEPSEEK_API_KEY|RESEND_API_KEY|SENDGRID|credentials|env=|exec ' 03-pipelines/{script/lanes.py,cut/common.py,_lib/models.py,ops/cli.py,aeo/cli.py,ops/run.py} 02-stack/launchd/* | head -90
ls 03-pipelines/ops
cat 02-stack/launchd/com.zs.zab.engine.cut.plist" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
rg: 03-pipelines/ops/run.py: No such file or directory (os error 2)
03-pipelines/script/lanes.py:225:    """DeepSeek V4.1 Flash. The parent process must hold DEEPSEEK_API_KEY (`zsvault run --env DEEPSEEK_API_KEY=... --`).
03-pipelines/cut/common.py:57:    r = subprocess.run(argv, env=envsafe.tool_env(), timeout=timeout, **kw)
03-pipelines/_lib/models.py:195:                      keep_env=("CLAUDE_CODE_OAUTH_TOKEN",), note="Max OAuth subscription", flags=FLAGS_CLAUDE),
03-pipelines/_lib/models.py:204:                        keep_env=("DEEPSEEK_API_KEY",), note="approved metered lane; key via zsvault run",
03-pipelines/_lib/models.py:228:    p = subprocess.run(argv, input=stdin_text, capture_output=True, text=True, env=child_env, timeout=timeout,
PIPELINE.md
__init__.py
__pycache__
alert.py
cli.py
jobs.py
plist.py
runner.py
slots.py
state.py
tests
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>Label</key>
	<string>com.zs.zab.engine.cut</string>
	<key>ProgramArguments</key>
	<array>
		<string>{{ENGINE_ROOT}}/bin/engine</string>
		<string>ops</string>
		<string>run</string>
		<string>cut</string>
	</array>
	<key>WorkingDirectory</key>
	<string>{{ENGINE_ROOT}}</string>
	<key>EnvironmentVariables</key>
	<dict>
		<key>PATH</key>
		<string>{{HOME}}/.local/bin:{{HOME}}/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin</string>
		<key>HOME</key>
		<string>{{HOME}}</string>
		<key>ZS_ENGINE_ROOT</key>
		<string>{{ENGINE_ROOT}}</string>
		<key>ZS_OPS_SCHEDULED</key>
		<string>1</string>
		<key>LANG</key>
		<string>en_US.UTF-8</string>
	</dict>
	<key>RunAtLoad</key>
	<true/>
	<key>ProcessType</key>
	<string>Background</string>
	<key>Nice</key>
	<integer>5</integer>
	<key>LowPriorityIO</key>
	<true/>
	<key>ThrottleInterval</key>
	<integer>30</integer>
	<key>ExitTimeOut</key>
	<integer>120</integer>
	<key>StandardOutPath</key>
	<string>{{LOG_DIR}}/launchd-cut.log</string>
	<key>StandardErrorPath</key>
	<string>{{LOG_DIR}}/launchd-cut.log</string>
	<key>WatchPaths</key>
	<array>
		<string>{{ENGINE_ROOT}}/assets/raw</string>
	</array>
	<key>StartInterval</key>
	<integer>1800</integer>
</dict>
</plist>

exec
/bin/zsh -lc "python3 -B -c 'import pathlib,json,sys,collections as c; sys.path.insert(0,\"03-pipelines\");from _lib.secrets_scan import scan_file; files=list(pathlib.Path(\"08-audit/reviews\").glob(\"P*-sol.md\"));
for p in sorted(files):
 hs=scan_file(p); print(p.name,len(hs),[(h.kind,h.line) for h in hs[:8]])'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 521ms:
P01-sol.md 0 []
P02-sol.md 0 []
P03-sol.md 0 []
P04-sol.md 0 []
P05-sol.md 0 []
P06-sol.md 0 []
P07-sol.md 0 []
P08-sol.md 0 []
P09-sol.md 0 []
P10-sol.md 0 []
P11-sol.md 0 []
P12-sol.md 0 []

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
exec
/bin/zsh -lc "sed -n '135,245p' 03-pipelines/gate/core.py
sed -n '90,165p' 03-pipelines/gate/sinks.py
cat 07-outputs/acceptance-01/email/send-proof.json | head -120" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
    if not ok:
        why.append(f"live carrier check: {msg}")


def authorize(store: Store, envelope: dict, *, destination: str, now: datetime | None = None,
              consume: bool = False, rehearsal: bool = False, people: dict | None = None,
              verifier: Verifier | None = None, require_live: bool = False, actor: str = "gate") -> Decision:
    """Decide whether `envelope` may go to `destination` now. Never raises for a refusal.

    Live store (`rehearsal=False`): `people` and `verifier` arguments are ignored. People come from
    `05-brand/people.json` under the store root, the verifier is the Slack re-check, and consuming an approval
    always runs it. Only the rehearsal store accepts injected people or a verifier (tests, offline runs)."""
    clock_live = now is None
    now = now or ledger.now_utc()
    action = envelope.get("action", "?") if isinstance(envelope, dict) else "?"
    if not rehearsal:
        people, verifier = None, carriers.live_verifier
        require_live = require_live or consume
    try:
        d = env_mod.digest(envelope)
    except Exception as exc:                                    # not canonical JSON: refuse, and audit it
        dec = Decision(False, str(action)[:40], [f"envelope cannot be hashed: {str(exc)[:200]}"], dry_run=not consume)
        with store.writer_lock():
            _audit(store, dec, rehearsal, actor, now)
        return dec
    dec = Decision(False, action, [], digest=d, envelope=envelope, dry_run=not consume)
    why = dec.reasons
    try:
        people = people or identity.load(store.root)
    except identity.PeopleError as exc:
        why.append(str(exc))
        with store.writer_lock():
            _audit(store, dec, rehearsal, actor, now)
        return dec
    with store.writer_lock():
        ok_chain, chain_msg = store.verify_audit_chain(rehearsal=rehearsal)
        if not ok_chain:
            why.append(f"audit chain is broken ({chain_msg}): refusing until `engine audit verify` is clean")
        else:
            why.extend(f"inconsistent records: {p}" for p in ledger.cross_check(store, rehearsal))
        reg = ledger.registration_for_digest(store, d, rehearsal)
        latest = ledger.latest_registration(store, envelope.get("target_ref", ""), rehearsal)
        if reg is None:
            if latest is not None:
                dec.changed = env_mod.changed_fields(latest["detail"]["envelope"], envelope)
                why.append(f"request differs from the approved version {latest['detail']['short']} "
                           f"(changed: {', '.join(dec.changed)}); approvals bind to exact bytes, so a new approval is needed")
            else:
                why.append("this request is not registered: run `engine gate register` and get an approval")
        else:
            if env_mod.digest(reg["detail"]["envelope"]) != d:
                why.append("registered envelope does not hash to its digest: registry row was altered")
            if latest is not None and latest["detail"]["digest"] != d:
                dec.changed = env_mod.changed_fields(reg["detail"]["envelope"], latest["detail"]["envelope"])
                why.append(f"{env_mod.short(d)} is an old version: {latest['detail']['short']} replaced it "
                           f"(changed: {', '.join(dec.changed)})")
        win = envelope.get("window") or {}

        def window_problems(at: datetime) -> list[str]:
            try:
                if at < _dt(win["not_before"]):
                    return [f"window opens at {win['not_before']}"]
                if at > _dt(win["not_after"]):
                    return [f"window closed at {win['not_after']}"]
            except (KeyError, ValueError, TypeError):
                return ["envelope has no valid window"]
            return []
        why.extend(window_problems(now))
        if destination != envelope.get("destination"):
            why.append(f"destination {destination!r} is not the approved destination {envelope.get('destination')!r}")
        if envelope.get("gate") != env_mod.ACTION_GATE.get(action):
            why.append(f"action {action!r} does not belong to gate {envelope.get('gate')!r}")

        cands = sorted(ledger.approvals_for_digest(store, d, rehearsal), key=lambda r: r["approved_at"])
        usable: dict | None = None
        cand_why: list[str] = []
        for apr in cands:
            problems = _evaluate(store, people, envelope, d, apr, now=now, destination=destination, rehearsal=rehearsal)
            if not problems and usable is None:
                usable = apr
            elif problems:
                cand_why.extend(problems)
        if not cands:
            cand_why.append(f"no person has approved {env_mod.short(d)}")
        if usable is None:
            why.extend(cand_why)
        if usable is not None and not why:
            if require_live:
                if verifier is None:
                    why.append("live carrier check is required and no verifier is available: refusing (fail closed)")
                else:
                    _live_checks(store, people, usable, d, rehearsal, verifier, why)
                    if clock_live:      # the check may have taken a while: read the clock again before consuming
                        now = ledger.now_utc()
                        why.extend(window_problems(now))
                        if _dt(usable["expires_at"]) <= now:
                            why.append(f"approval {usable['id']} expired at {usable['expires_at']} while it was being checked")
            if not why:
                by_id = {r["id"]: r for r in ledger.approval_rows(store, rehearsal)}
                dec.allowed, dec.approval_id, dec.approver = True, ledger.root_id(by_id, usable), usable["approver"]
                if consume:
                    won, msg = ledger.consume(store, usable, now=now, rehearsal=rehearsal)
                    if won:
                        dec.consumed = True
                    else:
                        dec.allowed, dec.approval_id, dec.approver = False, None, None
                        why.append(msg)
        if dec.allowed is False and not why:
            why.append("refused")
        _audit(store, dec, rehearsal, actor, now)
    return dec
           and r["detail"].get("allowed") and r["detail"].get("consumed") and r["detail"].get("action") == kind]
    if not dec:
        return f"no allowed, consumed {kind} gate.decision in the audit ledger for this approval and digest"
    by_id = {r["id"]: r for r in ledger.approval_rows(store, rehearsal)}
    heads = [r for r in by_id.values() if ledger.root_id(by_id, r) == approval_id
             and not any(x.get("supersedes") == r["id"] for x in by_id.values())]
    if not heads or heads[0].get("status") != "consumed":
        return "approval is not consumed in approvals"
    h = heads[0]
    if h.get("digest") != digest or h.get("gate") != envelope.get("gate") or \
            h.get("destination") != envelope.get("destination") or h.get("target_ref") != envelope.get("target_ref"):
        return "the approval is bound to a different digest, gate, destination or target than this envelope"
    reg = ledger.registration_for_digest(store, digest, rehearsal)
    if reg is None or env_mod.digest(reg["detail"]["envelope"]) != digest:
        return "the envelope is not the registered one"
    if any(r["detail"].get("approval_id") == approval_id
           for r in ledger.audit_rows(store, rehearsal, f"{kind}.receipt")):
        return "this approval already has a receipt"
    return None


def write(store: Store, kind: str, *, approval_id: str, digest: str, files: list[tuple[str, Path]],
          envelope: dict, rehearsal: bool = False) -> dict:
    """Write one outbox item and count it. There is no way to skip the approval check. `files` is
    [(role, path)]. Each file is copied into a staging folder first and the STAGED bytes are hashed against the
    envelope; only then is the folder moved into place in one step, so a source that changes between the
    check and the copy, or a copy that fails half way, can never leave approved-looking bytes behind."""
    if kind not in REAL_KINDS:
        raise ValueError(f"unknown sink {kind!r}")
    with store.writer_lock():
        problem = _receipt_ok(store, kind, approval_id, digest, envelope, rehearsal)
        if problem:
            _refuse(store, kind, approval_id, problem, rehearsal)
        base = sink_dir(store, rehearsal) / kind
        out = base / f"{digest[:12]}-{approval_id}"
        if out.exists():
            _refuse(store, kind, approval_id, "an outbox folder for this approval already exists", rehearsal)
        base.mkdir(parents=True, exist_ok=True)
        stage = Path(tempfile.mkdtemp(prefix=f".stage-{digest[:12]}-", dir=base))
        try:
            saved, staged_hashes = [], []
            for role, p in files:
                dest = stage / f"{role}-{Path(p).name}"
                n = 0
                while dest.exists():
                    n += 1
                    dest = stage / f"{role}-{n}-{Path(p).name}"
                shutil.copyfile(p, dest)
                h = sha256_file(dest)
                staged_hashes.append((h, role))
                saved.append({"role": role, "name": dest.name, "sha256": h})
            want = sorted((f["sha256"], f["role"]) for f in envelope["files"])
            if want != sorted(staged_hashes):
                _refuse(store, kind, approval_id, "the copied bytes differ from the approved envelope", rehearsal)
            (stage / "envelope.json").write_text(json.dumps(envelope, indent=2, sort_keys=True), encoding="utf-8")
            os.rename(stage, out)
        except SinkRefused:
            shutil.rmtree(stage, ignore_errors=True)
            raise
        except Exception as exc:
            shutil.rmtree(stage, ignore_errors=True)
            _refuse(store, kind, approval_id, f"copy failed, nothing was written: {exc}", rehearsal)
        for f in saved:
            f["path"] = str(out / f.pop("name"))
        entry = {"at": utc_now(), "kind": kind, "approval_id": approval_id, "digest": digest,
                 "out": str(out), "files": saved,
                 "note": "inert sink: nothing was posted, sent or spent"}
        _append_line(sink_dir(store, rehearsal) / f"{kind}.log", entry)
        return entry


def write_spend(store: Store, *, approval_id: str | None, digest: str | None, detail: dict,
                rehearsal: bool = False) -> dict:
    """Counter line for a spend the gate allowed (the ledger row is the record; this proves one write)."""
    entry = {"at": utc_now(), "kind": "spend", "approval_id": approval_id, "digest": digest, "detail": detail}
    _append_line(sink_dir(store, rehearsal) / "spend.log", entry)
{
  "at": "2026-11-19T13:12:44+00:00",
  "audit_chain": {
    "detail": "chain intact",
    "ok": true
  },
  "emails_rows": [
    {
      "kind": "warm",
      "ref": "ref:fixture-warm-1",
      "status": "blocked",
      "step": 1
    },
    {
      "kind": "warm",
      "ref": "ref:fixture-warm-1",
      "status": "blocked",
      "step": 1
    },
    {
      "kind": "warm",
      "ref": "ref:fixture-warm-1",
      "status": "blocked",
      "step": 1
    },
    {
      "kind": "cold",
      "ref": "ref:fixture-suppressed",
      "status": "suppressed",
      "step": null
    },
    {
      "kind": "warm",
      "ref": "ref:fixture-suppressed",
      "status": "blocked",
      "step": 1
    },
    {
      "kind": "warm",
      "ref": "ref:fixture-warm-1",
      "status": "sent",
      "step": 1
    },
    {
      "kind": "warm",
      "ref": "ref:fixture-warm-1",
      "status": "blocked",
      "step": 1
    },
    {
      "kind": "cold",
      "ref": "ref:fixture-cold-a",
      "status": "blocked",
      "step": 1
    },
    {
      "kind": "cold",
      "ref": "ref:fixture-cold-a",
      "status": "blocked",
      "step": 2
    },
    {
      "kind": "cold",
      "ref": "ref:fixture-cold-a",
      "status": "blocked",
      "step": 1
    },
    {
      "kind": "cold",
      "ref": "ref:fixture-cold-a",
      "status": "sent",
      "step": 1
    },
    {
      "kind": "cold",
      "ref": "ref:fixture-cold-a",
      "status": "sent",
      "step": 2
    }
  ],
  "not_proven_here": "A live approval is a real Slack reply by an allowlisted person, re-fetched from Slack: a HUMAN step. Nothing was sent: the sink is a folder inside a temp root that is deleted after the run.",
  "pass": true,
  "proof": "engine email send against an inert sink (rehearsal ledger, test Slack IDs, folder sink)",
  "scenarios": [
    {
      "expect": "refused, sink 0",
      "id": "S1",
      "observed": {
        "allowed": false,
        "executed": false,
        "gate_allowed": false,
        "gate_reasons": [
          "this request is not registered: run `engine gate register` and get an approval",
          "no person has approved 9cf24ca86d67"
        ],
        "refusal_codes": [],
        "refusals": []
      },
      "pass": true,
      "sink_writes_total": 0,
      "title": "no approval"
    },
    {
      "approval": "9cf24ca86d67",
      "expect": "refused (address_changed), sink 0",
      "id": "S2a",
      "observed": {
        "allowed": false,
        "executed": false,
        "gate_allowed": null,
        "gate_reasons": null,
        "refusal_codes": [
          "address_changed",
          "address_changed"
        ],
        "refusals": [
          "the To header ['sam.rivera@recipient.invalid'] no longer matches the address on record for ref:fixture-warm-1",
          "the keyed commitment no longer matches: the address or the message changed after it was approved"
        ]
      },

hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n 'approval_demo|def .*demo|def .*request|not_before|target_ref|cut-day' 03-pipelines/{cut,qc}/*.py | head -80
cat 03-pipelines/_lib/hashing.py | head -61
rg -n 'caption|rights_note|scope|postable|scripts' 01-plan/SPEC.md | rg '3\\d\\d:|4\\d\\d:' | tail -30" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/qc/tick.py:47:            latest = ledger.latest_registration(store, env["target_ref"], rehearsal)
03-pipelines/qc/tick.py:49:                why.append(f"{d[:12]} is superseded by a newer registration of {env['target_ref']}")
03-pipelines/cut/cli.py:105:    doc = seeded.approval_demo(a.day)
03-pipelines/cut/seeded.py:8:    approval_demo()   in a throwaway rehearsal store: an approval of v1 does not carry to v2, and the privacy tick
03-pipelines/cut/seeded.py:380:def _request(pack: Path, version: int, now: datetime, day: int) -> dict:
03-pipelines/cut/seeded.py:382:    return {"gate": "post", "target_ref": f"cut-day{day:02d}", "surface": "instagram_reel", "account": "rehearsal-account",
03-pipelines/cut/seeded.py:388:            "window": {"not_before": iso(now - timedelta(hours=1)), "not_after": iso(now + timedelta(hours=48))}}
03-pipelines/cut/seeded.py:391:def approval_demo(day, root: Path | None = None) -> dict:
"""SHA-256 helpers and canonical JSON (sorted keys, no spaces, UTF-8)."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

CHUNK = 1024 * 1024


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: str | Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while chunk := f.read(CHUNK):
            h.update(chunk)
    return h.hexdigest()


def canonical_json(obj: Any) -> bytes:
    """Canonical UTF-8 JSON: the form every digest in this engine is computed over."""
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
                      allow_nan=False).encode("utf-8")


def sha256_json(obj: Any) -> str:
    return sha256_bytes(canonical_json(obj))
301:3. **Digest binding.** The approval stores the full digest of canonical UTF-8 JSON: action, payload, sorted file SHA-256s, surface, account, audience and validity window. Humans see the first 12 hex characters. Any change to media, caption, crop, account, AI or music label, URL, recipient or window mints a new digest and expires outstanding decisions.
303:5. **Single use, expiry, revocation, destination scope.** An approval is consumed by its first valid use, expires (default 72 h), can be revoked up to the external action, and names one destination.
309:After approval the post pack goes to the poster's phone: MP4, caption text, cover, checklist. Transport order: Slack thread file if the bot can upload, else a private shared Drive folder, else AirDrop from Devin. F-09 picks the first that works. The poster posts from the native app and replies with the URL. The engine only ingests that receipt.
319:1. **Join.** Every post joins to its spec: hook type, pillar, speaker, template, blocks, caption style, length, first-frame type, post time, prompt versions. An orphan post is a verify failure.
338:- After one failed review round, run no more serial fix rounds. Run one parallel full-scope escalation audit (DeepSeek V4.1 Flash, Carbon, Sol, Grok), have Opus dedupe and verify against artefacts, fix once, and score the exact revision with fresh blinded inputs.
348:| 3 | Week of scripts | `O/week/day-01.md` ... `day-08.md`, each with `critique.json`; `O/week/scripts.json` | Real events and the first ten scripts in `market/content-pillars-and-scripts.md` |
365:**Blind pack.** The judge sees the asset and the brief it had to meet. It does not see the model, prompts, manifest, QC or iteration history. `engine judge` strips them, lints the pack for vendor and model names, randomises A/B per judge and seals the key until all verdicts lock. For video the pack holds frames at 0, 0.5, 1, 2 s then every 2 s plus every cut and caption boundary, the first three seconds, the final spoken sentence, the timed caption track, the transcript, and loudness numbers. The exact inputs and modalities each judge consumed are recorded. A producer who made neither cut registers each pair.
404:- **P0, by Sunday 2026-11-22 18:00 (Gate A, Day 1 can run):** doctor, data, ingest and normalise, transcribe, takes, EDL, `daily-v1` with six blocks (`hook-title`, `day-label`, `word-caption`, `lower-third`, `name-reveal`, `end-question`), QC core, review card, human approval read, hand-off, sensitive scan, scripts for Days 1-8, calendar seed, rules lint, gate negative tests, judge-lite, rehearsal, safe-zone check on a real phone.
417:3. P04 scripts and calendar after P03's hooks table exists.
489:$ME/07-outputs/    acceptance-01/, daily/day-NN/vN/, scripts/2026-Www/, digest/, calendar/, dashboard/, learning/

exec
/bin/zsh -lc "python3 -B -c 'import json,collections;from pathlib import Path;rs=[json.loads(l) for p in [Path(\"data/runs.jsonl\"),Path(\"data/_rehearsal/runs.jsonl\")] for l in p.read_text().splitlines()]; d=collections.Counter((r[\"pipeline\"],r[\"step\"]) for r in rs if \"jev-mcp\" in r.get(\"hosts\",[]));print(sorted(d.items())[:165]);'
ls -la 07-outputs/acceptance-01/product/v2
rg --files 07-outputs/acceptance-01/ | rg -i '(sensitive|secret|redact|security|privacy)'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
[(('aeo', 'claim-check-jev'), 9), (('cut', 'day01-v1'), 212), (('cut', 'day01-v2'), 103), (('cut', 'day01-v3'), 46), (('cut', 'qc.first_frame'), 10), (('cut', 'sensitive-scan'), 157), (('digest', 'build'), 32), (('email', 'claim-check-jev'), 17), (('intel', 'inbox-route'), 44), (('intel', 'run'), 30), (('product', 'jev'), 114), (('script', 'hook-gate-hype'), 42), (('script', 'hook-gate-promise'), 42), (('script', 'hook-gate-supported'), 21), (('script', 'hook-gate-two_viewer'), 42), (('script', 'week'), 212), (('stills', 'broll'), 5), (('stills', 'jev'), 86), (('stills', 't'), 98)]
total 255440
drwxr-xr-x@ 17 zero-suminc.  staff       544 Nov 19 08:55 .
drwxr-xr-x@ 18 zero-suminc.  staff       576 Nov 19 08:56 ..
-rw-------@  1 zero-suminc.  staff      2596 Nov 19 08:55 HUMAN-needed.json
-rw-r--r--@  1 zero-suminc.  staff      7167 Nov 19 08:55 claims.md
-rw-------@  1 zero-suminc.  staff      1162 Nov 19 08:55 diff.md
-rw-r--r--@  1 zero-suminc.  staff      7615 Nov 19 08:55 fidelity.md
-rw-r--r--@  1 zero-suminc.  staff  73361422 Nov 19 08:54 film-16x9.mp4
-rw-r--r--@  1 zero-suminc.  staff  27805272 Nov 19 08:54 film-1x1.mp4
-rw-------@  1 zero-suminc.  staff      5150 Nov 19 08:55 identity.json
-rw-------@  1 zero-suminc.  staff      7175 Nov 19 08:55 manifest.json
-rw-r--r--@  1 zero-suminc.  staff    793487 Nov 19 08:54 proxy-16x9.mp4
-rw-r--r--@  1 zero-suminc.  staff    395287 Nov 19 08:54 proxy-1x1.mp4
-rw-r--r--@  1 zero-suminc.  staff    405863 Nov 19 08:54 proxy-9x16.mp4
-rw-------@  1 zero-suminc.  staff       666 Nov 19 07:53 reviewer-note.md
-rw-------@  1 zero-suminc.  staff      1331 Nov 19 08:55 rights.json
-rw-------@  1 zero-suminc.  staff     15873 Nov 19 08:54 scenes.json
-rw-r--r--@  1 zero-suminc.  staff  27944917 Nov 19 08:54 vertical-9x16.mp4
07-outputs/acceptance-01/day01/seeded/planted-secret-masked.png
07-outputs/acceptance-01/day01/seeded/planted-secret-frame.png
07-outputs/acceptance-01/day01/v1/redactions.json
07-outputs/acceptance-01/day01/v2/redactions.json
07-outputs/acceptance-01/day01/v3/redactions.json

exec
/bin/zsh -lc "cat bin/engine
cat 03-pipelines/ops/runner.py | head -160
rg -n 'subprocess\\.(run|Popen|check_output|call)|env=' 03-pipelines/{ops,digest} -g '*.py' | rg -v '/tests/' | head -60
rg -n 'os\\.environ|getenv|subprocess|fallback' 03-pipelines/cut/{render,run,jev,common}.py | head -45" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
#!/bin/sh
# ZS marketing engine: the one CLI (SPEC 3.1). Python 3.12 through uv, standard library only.
# Pipelines add subcommands with 03-pipelines/<name>/cli.py; bin/engine.py discovers them.
set -eu
here=$(cd "$(dirname "$0")" && pwd -P)
exec uv run --no-project --python 3.12 --quiet python -X utf8 "$here/engine.py" "$@"
"""Run one scheduled job: pick the slot, skip what is done, run the steps, record rows, alert on failure.

Rules (SPEC 3.6)
  * Idempotent: the slot is finished once its watermark is saved; a repeat trigger exits 0 and does nothing.
  * Catch-up once: after sleep, only the newest due slot runs; older ones are closed as `missed`.
  * Every real run writes `runs` rows (start and end) with the slot date; a failure also posts ONE line to
    #agent-alerts with the log path.
  * A quiet scan makes no model call: steps that need work are skipped when the quiet check finds none.
  * `--dry-run` writes rows (data.dry_run) and never touches the watermark; a repeat for the same slot
    exits 0 without writing more. `--force-fail` is a drill: it fails on purpose, posts the alert tagged
    `[drill]`, and never touches the watermark.
"""
from __future__ import annotations

import hashlib
import os
import json
import shlex
import signal
import subprocess
import time
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Callable

from _lib import envsafe
from _lib.data import Store
from _lib.manifest import new_run_id
from _lib.secrets_scan import redact

from ops import alert as alert_mod
from ops import slots, state as st
from ops.jobs import Job, Step

MEDIA_EXT = {".mov", ".mp4", ".m4v", ".mkv", ".avi", ".mxf", ".wav", ".m4a", ".aac", ".mp3", ".aiff", ".aif"}
PARTIAL_SUFFIX = (".part", ".tmp", ".crdownload", ".download", ".partial")
LOG_CAP = 2_000_000


@dataclass
class Outcome:
    job: str
    action: str                   # ran | done | idle | expired | busy | quiet | dry_run | already_dry | drill | not_built
    status: str                   # ok | failed | skipped | idle
    slot: str | None = None
    exit_code: int = 0
    detail: dict = field(default_factory=dict)


# ---- quiet checks ----------------------------------------------------------------------------
def watch_listing(root: Path, job: Job, now: float | None = None) -> tuple[dict[str, dict], dict[str, dict]]:
    """(all files, files that are old enough to count) in the watched folder, keyed `name|size|mtime_ns`."""
    base = (root / (job.watch_path or "")).resolve()
    allf: dict[str, dict] = {}
    stable: dict[str, dict] = {}
    if not base.is_dir():
        return allf, stable
    now = now if now is not None else time.time()
    for p in sorted(base.rglob("*")):
        if not p.is_file() or p.name.startswith(".") or p.suffix.lower() not in MEDIA_EXT or p.name.endswith(PARTIAL_SUFFIX):
            continue
        s = p.stat()
        key = f"{p.relative_to(base).as_posix()}|{s.st_size}|{s.st_mtime_ns}"
        rec = {"path": p.relative_to(base).as_posix(), "size": s.st_size}
        allf[key] = rec
        if now - s.st_mtime >= job.settle_s:
            stable[key] = rec
    return allf, stable


def inbox_hash(root: Path) -> str:
    p = root / "data" / "inbox.txt"
    try:
        text = p.read_text(encoding="utf-8")
    except OSError:
        return "absent"
    lines = [ln.strip() for ln in text.splitlines() if ln.strip() and not ln.lstrip().startswith("#")]
    return "empty" if not lines else hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]


def quiet_check(root: Path, job: Job, state: dict) -> tuple[bool, dict]:
    """True when there is no work for the steps that need it. Reads files only: never a model."""
    if job.quiet == "inbox_unchanged":
        h = inbox_hash(root)
        quiet = h in ("absent", "empty") or h == state.get("inbox_hash")
        return quiet, {"inbox_hash": h}
    if job.quiet == "new_files":
        _, stable = watch_listing(root, job)
        new = [k for k in stable if k not in state.get("seen", {})]
        return not new, {"new_files": [stable[k]["path"] for k in new]}
    return False, {}


# ---- helpers ---------------------------------------------------------------------------------
def engine_cmd(root: Path) -> list[str]:
    override = os.environ.get("ZS_OPS_ENGINE_CMD")
    return shlex.split(override) if override else [str(root / "bin" / "engine")]


def pipeline_built(root: Path, pipeline: str) -> bool:
    return (root / "03-pipelines" / pipeline / "cli.py").is_file()


def model_call_count(store: Store) -> int:
    return sum(1 for r in store.read("runs", rehearsal=None) if r.get("event") == "model_call")


def _row(store: Store, job: Job, run_id: str, event: str, status: str, slot: str | None, started_at: str,
         *, data: dict | None = None, error: str | None = None, log_path: str | None = None,
         exit_code: int | None = None, duration_s: float | None = None, rehearsal: bool = False, key_extra: str = "") -> dict:
    row: dict = {"run_id": run_id, "pipeline": "ops", "step": job.name, "event": event, "status": status,
                 "started_at": started_at}
    if slot:
        row["slot_date"] = slot
    if data is not None:
        row["data"] = data
    if error:
        row["error"] = redact(error)[:500]
    if log_path:
        row["log_path"] = log_path
    if exit_code is not None:
        row["exit_code"] = exit_code
    if duration_s is not None:
        row["duration_s"] = round(duration_s, 3)
    if event == "end":
        row["finished_at"] = st.utc_iso()
    return store.append("runs", row, rehearsal=rehearsal, idempotency_key=f"{run_id}:{job.name}:{event}{key_extra}").row


def _expand(step: Step, slot: str) -> list[str]:
    return [a.replace("{slot}", slot) for a in step.argv]


def _attempt_no(store: Store, job: Job, slot: str, *, dry: bool) -> int:
    n = 0
    for r in store.read("runs", rehearsal=None):
        if r.get("pipeline") == "ops" and r.get("step") == job.name and r.get("slot_date") == slot and r.get("event") == "start":
            if bool((r.get("data") or {}).get("dry_run")) == dry:
                n += 1
    return n + 1


def _has_dry_run(store: Store, job: Job, slot: str) -> bool:
    return any(r.get("pipeline") == "ops" and r.get("step") == job.name and r.get("slot_date") == slot
               and r.get("event") == "end" and r.get("status") == "ok" and (r.get("data") or {}).get("dry_run")
               for r in store.read("runs", rehearsal=None))


def _group_alive(pgid: int) -> bool:
    try:
        os.killpg(pgid, 0)
        return True
    except ProcessLookupError:
        return False
    except PermissionError:
        return True


def _terminate_group(pgid: int, proc: subprocess.Popen | None = None, grace: float = 3.0) -> None:
03-pipelines/digest/slack.py:41:    p = subprocess.run([ZS_SLACK, "inbox", text], capture_output=True, text=True, timeout=60, stdin=subprocess.DEVNULL)
03-pipelines/ops/alert.py:51:        cp = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, stdin=subprocess.DEVNULL,
03-pipelines/ops/alert.py:52:                            env=envsafe.tool_env())      # HG4: no billing key reaches the alert child either
03-pipelines/ops/plist.py:89:    cp = subprocess.run(["plutil", "-lint", str(path)], capture_output=True, text=True, env=envsafe.tool_env())
03-pipelines/ops/plist.py:98:    cp = subprocess.run(["launchctl", "print", f"{domain()}/{job.label}"], capture_output=True, text=True, env=envsafe.tool_env())
03-pipelines/ops/plist.py:137:        subprocess.run(["launchctl", "bootout", f"{domain()}/{job.label}"], capture_output=True, env=envsafe.tool_env())
03-pipelines/ops/plist.py:138:        cp = subprocess.run(["launchctl", "bootstrap", domain(), str(dest)], capture_output=True, text=True, env=envsafe.tool_env())
03-pipelines/ops/plist.py:144:    cp = subprocess.run(["launchctl", "bootout", f"{domain()}/{job.label}"], capture_output=True, text=True, env=envsafe.tool_env())
03-pipelines/ops/runner.py:160:def _terminate_group(pgid: int, proc: subprocess.Popen | None = None, grace: float = 3.0) -> None:
03-pipelines/ops/runner.py:198:        proc = subprocess.Popen(argv, cwd=str(root), env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
03-pipelines/cut/jev.py:9:import subprocess
03-pipelines/cut/jev.py:40:    except (JevUnavailable, ValueError, OSError, subprocess.TimeoutExpired, FileNotFoundError) as exc:
03-pipelines/cut/common.py:1:"""Shared helpers of the cut pipeline: paths, the sanitised subprocess, ffprobe, whisper, WAV maths.
03-pipelines/cut/common.py:16:import subprocess
03-pipelines/cut/common.py:54:def sh(argv: list[str], *, timeout: float | None = None, check: bool = False, **kw) -> subprocess.CompletedProcess:
03-pipelines/cut/common.py:57:    r = subprocess.run(argv, env=envsafe.tool_env(), timeout=timeout, **kw)
03-pipelines/cut/common.py:63:def ffmpeg(args: list[str], *, timeout: float | None = 900, check: bool = True) -> subprocess.CompletedProcess:
03-pipelines/cut/run.py:11:  * the model (Opus 5.5) may only choose among complete takes; a deterministic score is the fallback;
03-pipelines/cut/run.py:423:    mb.models = [{"model": "claude-opus-5-5", "role": "take choice (or the score fallback, recorded in inputs.json)"},
03-pipelines/cut/render.py:13:import subprocess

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
exec
/bin/zsh -lc "sed -n '105,250p;265,326p' 03-pipelines/_lib/data.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
    def ensure_files(self) -> None:
        """Create an empty JSONL file for every table (live) and the rehearsal folder."""
        self.dir.mkdir(parents=True, exist_ok=True)
        self.rehearsal_dir.mkdir(parents=True, exist_ok=True)
        with self.writer_lock():
            for t in schema.TABLE_NAMES:
                p = self.table_path(t)
                if not p.exists():
                    p.touch()

    # ---- the one writer lock --------------------------------------------------------------
    @contextmanager
    def writer_lock(self, timeout: float = LOCK_TIMEOUT_S) -> Iterator[None]:
        if self._lock_depth:                       # re-entrant inside one process
            self._lock_depth += 1
            try:
                yield
            finally:
                self._lock_depth -= 1
            return
        self.dir.mkdir(parents=True, exist_ok=True)
        fd = os.open(self.lock_path, os.O_RDWR | os.O_CREAT, 0o644)
        deadline = time.monotonic() + timeout
        try:
            while True:
                try:
                    fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                    break
                except BlockingIOError:
                    if time.monotonic() > deadline:
                        raise LockTimeout(f"could not take {self.lock_path} in {timeout}s") from None
                    time.sleep(0.005)
            self._lock_fd, self._lock_depth = fd, 1
            try:
                yield
            finally:
                self._lock_depth, self._lock_fd = 0, None
                fcntl.flock(fd, fcntl.LOCK_UN)
        finally:
            os.close(fd)

    # ---- quarantine -----------------------------------------------------------------------
    def _quarantine(self, table: str, raw: bytes, reason: str, source: Path, line_no: int | None = None) -> None:
        self.quarantine_dir.mkdir(parents=True, exist_ok=True)
        entry = {
            "table": table, "quarantined_at": utc_now(), "reason": reason, "source": source.name,
            "line": line_no, "bytes": len(raw), "sha256": sha256_bytes(raw),
            "raw_b64": base64.b64encode(raw).decode("ascii"),
            "raw_text": raw.decode("utf-8", errors="replace")[:2000],
        }
        qp = self.quarantine_dir / f"{table}.quarantine.jsonl"
        with open(qp, "ab") as f:
            f.write((json.dumps(entry, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8"))
            f.flush()
            os.fsync(f.fileno())
        fsync_dir(self.quarantine_dir)

    def quarantined(self, table: str) -> list[dict]:
        qp = self.quarantine_dir / f"{table}.quarantine.jsonl"
        if not qp.exists():
            return []
        return [json.loads(ln) for ln in qp.read_text(encoding="utf-8").splitlines() if ln.strip()]

    def _repair_tail(self, table: str, path: Path) -> str | None:
        """Under the lock: handle bytes after the last newline. Returns what was done."""
        if not path.exists() or path.stat().st_size == 0:
            return None
        with open(path, "rb") as f:
            data = f.read()
        if data.endswith(b"\n"):
            return None
        cut = data.rfind(b"\n") + 1
        tail = data[cut:]
        ok = False
        try:
            row = json.loads(tail.decode("utf-8"))
            ok = isinstance(row, dict) and not schema.validate(table, row)
        except (UnicodeDecodeError, json.JSONDecodeError):
            ok = False
        if ok:
            with open(path, "ab") as f:
                f.write(b"\n")
                f.flush()
                os.fsync(f.fileno())
            self._indexes.pop(str(path), None)
            return "newline_added"
        self._quarantine(table, tail, "torn_tail", path)
        fd = os.open(path, os.O_RDWR)
        try:
            os.ftruncate(fd, cut)
            os.fsync(fd)
        finally:
            os.close(fd)
        self._indexes.pop(str(path), None)
        return "quarantined"

    # ---- index ----------------------------------------------------------------------------
    def _index(self, path: Path) -> _Index:
        key = str(path)
        idx = self._indexes.get(key)
        if idx is None:
            idx = self._indexes[key] = _Index()
        try:
            st = path.stat()
        except FileNotFoundError:
            idx.inode, idx.offset, idx.ids, idx.idem = -1, 0, set(), {}
            return idx
        if st.st_ino != idx.inode or st.st_size < idx.offset:
            idx.inode, idx.offset, idx.ids, idx.idem = st.st_ino, 0, set(), {}
        if st.st_size > idx.offset:
            with open(path, "rb") as f:
                f.seek(idx.offset)
                chunk = f.read()
            end = chunk.rfind(b"\n") + 1            # only complete lines
            for line in chunk[:end].splitlines():
                try:
                    row = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if isinstance(row, dict):
                    if "id" in row:
                        idx.ids.add(row["id"])
                    if row.get("idempotency_key") is not None:
                        idx.idem.setdefault(row["idempotency_key"], row)
            idx.offset += end
        return idx

    # ---- append ---------------------------------------------------------------------------
    def append(self, table: str, row: dict, *, rehearsal: bool = False,
               idempotency_key: str | None = None) -> AppendResult:
        t = schema.TABLES.get(table)
        if t is None:
            raise KeyError(f"unknown table {table!r}")
        row = dict(row)
        if "rehearsal" in row and not isinstance(row["rehearsal"], bool):
            raise schema.ValidationError(table, ["field 'rehearsal' must be bool"])
        if row.get("rehearsal") is False and rehearsal:
            raise ValueError(f"{table}: payload says rehearsal=false but the call routes to the rehearsal store")
        rehearsal = bool(rehearsal or row.get("rehearsal"))      # a payload flag routes the row too
        row.pop("rehearsal", None)
        idem = idempotency_key if idempotency_key is not None else row.get("idempotency_key")
        if idem is not None:
            row["idempotency_key"] = idem
        row.setdefault("id", new_id(t.prefix, idem, table, rehearsal))
        row.setdefault("created_at", utc_now())
        if t.internal:
            if idem is not None and idem in idx.idem:
                return AppendResult(idx.idem[idem], False, repaired)
            if row["id"] in idx.ids:
                raise ValueError(f"{table}: id {row['id']!r} already exists")
            if table == "audit":
                row["prev_hash"] = self._last_audit_hash(path)
                row["hash"] = audit_hash(row)
            line = (json.dumps(row, ensure_ascii=False, sort_keys=True, allow_nan=False) + "\n").encode("utf-8")
            new_file = not path.exists()
            fd = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o644)
            try:
                n = os.write(fd, line)
                while n < len(line):                       # a short write must not leave a torn row
                    n += os.write(fd, line[n:])
                os.fsync(fd)
            finally:
                os.close(fd)
            if new_file:
                fsync_dir(path.parent)
            return AppendResult(row, True, repaired)

    def find_idem(self, table: str, key: str, *, rehearsal: bool = False) -> dict | None:
        """The row already written under this idempotency key in this store, or None."""
        path = self.table_path(table, rehearsal)
        with self.writer_lock():
            self._repair_tail(table, path)
            return self._index(path).idem.get(key)

    def correct(self, table: str, old_id: str, changes: dict, *, rehearsal: bool = False,
                idempotency_key: str | None = None) -> AppendResult:
        """Append a superseding row: the old row's fields with `changes` applied.

        Runs under the writer lock: the old row must still be current in its own store (live or
        rehearsal). A second correction of an already-superseded row raises `StaleCorrection`; correct
        the newest row instead. A repeated idempotency key returns the first result."""
        with self.writer_lock():
            if idempotency_key is not None:
                hit = self.find_idem(table, idempotency_key, rehearsal=rehearsal)
                if hit is not None:
                    return AppendResult(hit, False)
            old = self.get(table, old_id, rehearsal=rehearsal)
            if old is None:
                raise KeyError(f"{table}: no {'rehearsal ' if rehearsal else ''}row {old_id!r}")
            newer = [r["id"] for r in self.read(table, rehearsal=rehearsal) if r.get("supersedes") == old_id]
            if newer:
                raise StaleCorrection(f"{table}: row {old_id!r} is already superseded by {newer}; correct the newest row")
            new = {k: v for k, v in old.items()
                   if k not in ("id", "created_at", "idempotency_key", "supersedes", "rehearsal")}
            new.update({k: v for k, v in changes.items() if k != "rehearsal"})
            new["supersedes"] = old_id
            return self.append(table, new, rehearsal=rehearsal, idempotency_key=idempotency_key)

    # ---- audit chain ----------------------------------------------------------------------
    def _last_audit_hash(self, path: Path) -> str:
        last = None
        if path.exists():
            with open(path, "rb") as f:
                for line in f:
                    if line.strip():
                        last = line
        if last is None:
            return GENESIS_HASH

exec
/bin/zsh -lc "rg -n 'store\\.' 03-pipelines/gate/{ledger,core}.py
sed -n '158,305p' 03-pipelines/gate/ledger.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "sed -n '375,411p' 03-pipelines/cut/seeded.py
cat 08-audit/gate-tests/b5/test_b5_audit_chain.py | head -76
rg -n 'def cli_|def .*audit|verify_audit_chain|cross_check' 03-pipelines/_lib/builtin_cli.py
cat 02-stack/budget.json | head -65" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/gate/core.py:157:        with store.writer_lock():
03-pipelines/gate/core.py:163:        people = people or identity.load(store.root)
03-pipelines/gate/core.py:166:        with store.writer_lock():
03-pipelines/gate/core.py:169:    with store.writer_lock():
03-pipelines/gate/core.py:170:        ok_chain, chain_msg = store.verify_audit_chain(rehearsal=rehearsal)
03-pipelines/gate/ledger.py:44:    return store.append("audit", row, rehearsal=rehearsal, idempotency_key=key).row
03-pipelines/gate/ledger.py:48:    rows = store.read("audit", rehearsal=rehearsal)
03-pipelines/gate/ledger.py:93:    with store.writer_lock():
03-pipelines/gate/ledger.py:116:    with store.writer_lock():
03-pipelines/gate/ledger.py:127:    return store.read("approvals", rehearsal=rehearsal)
03-pipelines/gate/ledger.py:131:    return store.current("approvals", rehearsal=rehearsal)
03-pipelines/gate/ledger.py:155:    res = store.correct("approvals", row["id"], changes, rehearsal=rehearsal,
03-pipelines/gate/ledger.py:165:    with store.writer_lock():
03-pipelines/gate/ledger.py:243:    with store.writer_lock():
03-pipelines/gate/ledger.py:252:            res = store.append("approvals", row, rehearsal=rehearsal, idempotency_key=f"dec:{ev_key}")
03-pipelines/gate/ledger.py:261:            res = store.append("approvals", row, rehearsal=rehearsal, idempotency_key=f"dec:{ev_key}")
03-pipelines/gate/ledger.py:272:        prior = store.find_idem("approvals", f"dec:{ev_key}", rehearsal=rehearsal)
03-pipelines/gate/ledger.py:280:        res = store.append("approvals", row, rehearsal=rehearsal, idempotency_key=f"dec:{ev_key}")
03-pipelines/gate/ledger.py:293:    """First valid use wins. Must run inside `store.writer_lock()`. Returns (won, reason)."""
03-pipelines/gate/ledger.py:305:        res = store.correct("approvals", cur["id"], {"status": "consumed", "consumed_at": _ts(now)},
          {"approval_id": row["id"], "new_row": res.row["id"], "reason": why}, rehearsal=rehearsal,
          key=f"aud:{status}:{row['id']}")
    return res.row


def void_approvals(store: Store, digest: str, *, reason: str, rehearsal: bool) -> list[str]:
    out = []
    with store.writer_lock():
        for r in approvals_for_digest(store, digest, rehearsal):
            if r.get("status") == "active":
                _set_status(store, r, "void", "approval.voided", reason, rehearsal=rehearsal)
                out.append(r["id"])
    return out


def _slack_dt(ts: str) -> datetime:
    return datetime.fromtimestamp(float(ts), tz=timezone.utc)


def record_decision(store: Store, people: dict, *, carrier: str, message: dict, channel: str | None = None,
                    thread_ts: str | None = None, now: datetime | None = None, rehearsal: bool = False) -> dict:
    """Turn one carrier message into an approvals row, or refuse it with a reason (and audit either way).

    Returns {"status": "recorded"|"refused"|"ignored", "reason": str, "approval_id"?: str, "verb"?: str}.
    A message that is not shaped like `approve|reject|revoke <12 hex>` is ignored without an audit row,
    unless it came from a bot or app (that is audited as a refusal: someone tried)."""
    now = now or now_utc()
    parsed = identity.parse_decision(message.get("text") if isinstance(message, dict) else None)
    msg_ts = str(message.get("ts", "")) if isinstance(message, dict) else ""
    ev_key = f"{carrier}:{channel}:{msg_ts}"

    def refuse(reason: str, **detail: Any) -> dict:
        audit(store, "approval.refused", "gate", parsed[1] if parsed else None,
              {"carrier": carrier, "channel": channel, "ts": msg_ts, "reason": reason,
               "verb": parsed[0] if parsed else None, **detail}, rehearsal=rehearsal, key=f"aud:ref:{ev_key}")
        return {"status": "refused", "reason": reason}

    if parsed is None:
        author = identity.classify(people, carrier, message)
        if not author.ok and isinstance(message, dict) and (message.get("bot_id") or message.get("app_id")) \
                and "approve" in str(message.get("text", "")).lower():
            return refuse(author.reason, note="bot message that mentions approve")
        return {"status": "ignored", "reason": "not a decision reply"}
    verb, short = parsed
    author = identity.classify(people, carrier, message)
    if not author.ok:
        return refuse(author.reason)
    person = author.person
    cands = open_requests_by_prefix(store, short, rehearsal)
    if not cands:
        return refuse(f"no registered request starts with {short}")
    if len(cands) > 1:
        return refuse(f"{short} matches {len(cands)} requests; refusing an ambiguous prefix")
    reg = cands[0]
    d = reg["detail"]["digest"]
    env = reg["detail"]["envelope"]
    latest = latest_registration(store, env["target_ref"], rehearsal)
    if latest is None or latest["detail"]["digest"] != d:
        return refuse(f"{short} is an old version of {env['target_ref']}: a newer one is registered and needs its own decision")
    card = card_for(store, d, rehearsal)
    if carrier == "slack_thread":
        if card is None or card["carrier"] != "slack_thread":
            return refuse("no review card is bound to this request on Slack")
        if channel != card["channel"] or (thread_ts or message.get("thread_ts")) != card["ts"]:
            return refuse("reply is not in the thread of this request's review card")
        if float(msg_ts or 0) <= float(card["ts"]):
            return refuse("reply is not later than the review card")
        chans = people["carriers"]["slack_thread"].get("channel_ids", [])
        if chans and channel not in chans:
            return refuse(f"channel {channel} is not an approval channel in people.json")
        decided_at = _slack_dt(msg_ts)
    else:
        return refuse("plane_comment decisions need a bound issue and are not open")
    if decided_at > now + timedelta(minutes=5):
        return refuse("reply is dated in the future")
    allowed = identity.approvers_for(people, env["gate"], env["surface"])
    if person not in allowed:
        return refuse(f"{person} may not decide gate {env['gate']} on surface {env['surface']} (allowed: {allowed})")

    evidence = {"carrier": carrier, "channel": channel, "ts": msg_ts, "thread_ts": card["ts"], "user": message.get("user"),
                "text_sha256": sha256_bytes(str(message.get("text", "")).encode("utf-8"))}
    base = {"gate": env["gate"], "digest": d, "approver": person, "carrier": carrier,
            "approved_at": _ts(decided_at), "destination": env["destination"], "target_ref": env["target_ref"],
            "source_url": f"slack://{channel}/{msg_ts}", "rights_note": RIGHTS_NOTE,
            "data": {"short": short, "evidence": evidence, "verb": verb}}
    with store.writer_lock():
        if verb == "approve":
            later = [r for r in approval_rows(store, rehearsal)
                     if r["digest"] == d and r.get("decision") in ("reject", "revoke") and r["approved_at"] > _ts(decided_at)]
            if later:
                return refuse(f"a later {later[0]['decision']} by {later[0]['approver']} is already recorded for {short}: "
                              "this approve is out of date", digest=d)
            expires = min(decided_at + timedelta(hours=identity.ttl_hours(people)), env_mod.parse_ts(env["window"]["not_after"]))
            row = {**base, "decision": "approve", "status": "active", "expires_at": _ts(expires)}
            res = store.append("approvals", row, rehearsal=rehearsal, idempotency_key=f"dec:{ev_key}")
            if res.written:
                audit(store, "approval.recorded", person, short,
                      {"approval_id": res.row["id"], "digest": d, "verb": verb, "evidence": evidence,
                       "expires_at": row["expires_at"]},
                      rehearsal=rehearsal, key=f"aud:rec:{ev_key}")
            return {"status": "recorded", "verb": verb, "approval_id": res.row["id"], "digest": d}
        if verb == "reject":
            row = {**base, "decision": "reject", "status": "void"}
            res = store.append("approvals", row, rehearsal=rehearsal, idempotency_key=f"dec:{ev_key}")
            if not res.written:                  # replay of a decision already applied: no side effects
                return {"status": "recorded", "verb": verb, "approval_id": res.row["id"], "digest": d, "replayed": True}
            voided = void_approvals(store, d, reason=f"rejected by {person}", rehearsal=rehearsal)
            if res.written:
                audit(store, "approval.recorded", person, short,
                      {"approval_id": res.row["id"], "digest": d, "verb": verb, "evidence": evidence, "voided": voided},
                      rehearsal=rehearsal, key=f"aud:rec:{ev_key}")
            return {"status": "recorded", "verb": verb, "approval_id": res.row["id"], "digest": d}
        # revoke: only while an approval is still unused. A replay of a revoke already applied does nothing,
        # so an old revoke can never hit an approval that came after it.
        prior = store.find_idem("approvals", f"dec:{ev_key}", rehearsal=rehearsal)
        if prior is not None:
            return {"status": "recorded", "verb": verb, "approval_id": prior["id"], "digest": d, "replayed": True}
        live = [r for r in approvals_for_digest(store, d, rehearsal) if r.get("status") == "active"]
        used = [r for r in approvals_for_digest(store, d, rehearsal) if r.get("status") == "consumed"]
        if not live:
            return refuse("nothing to revoke: no active approval" + (" (already used)" if used else ""), digest=d)
        row = {**base, "decision": "revoke", "status": "revoked"}
        res = store.append("approvals", row, rehearsal=rehearsal, idempotency_key=f"dec:{ev_key}")
        revoked = []
        for r in live:
            _set_status(store, r, "revoked", "approval.revoked", f"revoked by {person}", rehearsal=rehearsal)
            revoked.append(r["id"])
        if res.written:
            audit(store, "approval.recorded", person, short,
                  {"approval_id": res.row["id"], "digest": d, "verb": verb, "evidence": evidence, "revoked": revoked},
                  rehearsal=rehearsal, key=f"aud:rec:{ev_key}")
        return {"status": "recorded", "verb": verb, "approval_id": res.row["id"], "digest": d, "revoked": revoked}


def consume(store: Store, approval: dict, *, now: datetime, rehearsal: bool) -> tuple[bool, str]:
    """First valid use wins. Must run inside `store.writer_lock()`. Returns (won, reason)."""
    rows = {r["id"]: r for r in approval_rows(store, rehearsal)}
    root = root_id(rows, approval)
    from _lib.data import StaleCorrection
    cur = approval
    nxt = [r for r in rows.values() if r.get("supersedes") == cur["id"]]
    while nxt:
        cur = nxt[0]
        nxt = [r for r in rows.values() if r.get("supersedes") == cur["id"]]
    if cur.get("status") != "active":
        return False, f"approval {root} is already {cur.get('status')}"
    try:
        res = store.correct("approvals", cur["id"], {"status": "consumed", "consumed_at": _ts(now)},

 succeeded in 0ms:
# ---- approval demo: v1's approval does not carry to v2 ---------------------------------------------
CHANNEL = "C0CGC45FS2E"
DEVIN = "U0BUD0MBFBN"


def _request(pack: Path, version: int, now: datetime, day: int) -> dict:
    iso = lambda d: d.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")        # noqa: E731
    return {"gate": "post", "target_ref": f"cut-day{day:02d}", "surface": "instagram_reel", "account": "rehearsal-account",
            "audience": "public", "destination": "instagram:rehearsal-account",
            "payload": {"day": day, "version": f"v{version}", "final_sha256": sha256_file(pack / "final-9x16.mp4"),
                        "caption_sha256": sha256_file(pack / "caption-ig.txt"), "rehearsal_footage": True},
            "files": [{"role": "video", "path": str(pack / "final-9x16.mp4")}, {"role": "cover", "path": str(pack / "cover.png")},
                      {"role": "caption", "path": str(pack / "caption-ig.txt")}],
            "window": {"not_before": iso(now - timedelta(hours=1)), "not_after": iso(now + timedelta(hours=48))}}


def approval_demo(day, root: Path | None = None) -> dict:
    from gate import core, envelope as E, ledger, identity
    from _lib.data import Store
    from qc.tick import verify_tick
    root = root or engine_root()
    n = runmod.latest_version(day, root)
    if n < 2:
        raise cm.CutError("the approval demo needs v1 and v2: run `engine cut revise` first")
    v1, v2 = cm.pack_dir(day, 1, root), cm.pack_dir(day, 2, root)
    now = datetime.now(timezone.utc)
    with tempfile.TemporaryDirectory(prefix="approval-demo-") as t:
        tmp = Path(t) / "root"
        (tmp / "02-stack").mkdir(parents=True)
        (tmp / "05-brand").mkdir(parents=True)
        for rel in ("02-stack/budget.json", "02-stack/versions.lock.json"):
            shutil.copy(root / rel, tmp / rel)
        shutil.copy(root / "05-brand" / "people.json", tmp / "05-brand" / "people.json")
        store = Store(tmp)
        store.ensure_files()
        people = identity.load(tmp)
        dest = "instagram:rehearsal-account"
"""B5: the audit chain. A planted edit breaks `engine audit verify` and names the row; every decision is a row."""
from __future__ import annotations

import json
import os
import subprocess
import sys
from datetime import timedelta
from pathlib import Path

from _lib import paths
from gate import envelope as E, ledger
from gatelib import GateCase

ENGINE_PY = paths.DEFAULT_ROOT / "bin" / "engine.py"


class AuditChain(GateCase):
    def populate(self):
        self.approved()
        self.run_action(self.request(), execute=True)            # allowed, consumed, receipt
        self.run_action(self.request(), execute=True)            # refused: consumed
        self.run_action(self.request(payload={"caption": "x"}), execute=False)   # refused: changed

    def audit_path(self) -> Path:
        return self.store.table_path("audit", True)

    def lines(self) -> list[str]:
        return self.audit_path().read_text().splitlines()

    def verify_cli(self) -> subprocess.CompletedProcess:
        e = dict(os.environ)
        e["ZS_ENGINE_ROOT"] = str(self.root)
        return subprocess.run([sys.executable, str(ENGINE_PY), "audit", "verify", "--rehearsal"], env=e,
                              capture_output=True, text=True, timeout=120, stdin=subprocess.DEVNULL)

    def test_an_untouched_chain_verifies_through_the_cli(self):
        self.populate()
        p = self.verify_cli()
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        rep = json.loads(p.stdout)
        self.assertTrue(rep["ok"])
        self.assertTrue(rep["rehearsal"]["chain_ok"])
        self.assertEqual(rep["rehearsal"]["cross_check"], [])
        self.assertGreater(rep["rehearsal"]["audit_rows"], 8)

    def test_a_planted_edit_breaks_verify_and_names_the_row(self):
        self.populate()
        rows = [json.loads(x) for x in self.lines()]
        idx = next(i for i, r in enumerate(rows) if r["action"] == "gate.decision" and r["detail"]["allowed"])
        victim = rows[idx]
        victim["detail"]["reasons"] = ["planted"]
        victim["detail"]["allowed"] = False
        self.audit_path().write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in rows))
        p = self.verify_cli()
        self.assertEqual(p.returncode, 1, p.stdout)
        rep = json.loads(p.stdout)
        self.assertFalse(rep["ok"])
        self.assertFalse(rep["rehearsal"]["chain_ok"])
        self.assertIn(victim["id"], rep["rehearsal"]["chain"])
        self.assertIn(f"row {idx + 1}", rep["rehearsal"]["chain"])
        self.assertIn("content does not match its hash", rep["rehearsal"]["chain"])

    def test_a_deleted_middle_row_is_named(self):
        self.populate()
        lines = self.lines()
        gone = json.loads(lines[4])
        nxt = json.loads(lines[5])
        del lines[4]
        self.audit_path().write_text("\n".join(lines) + "\n")
        ok, msg = self.store.verify_audit_chain(rehearsal=True)
        self.assertFalse(ok)
        self.assertIn(nxt["id"], msg)
        self.assertIn("prev_hash does not match", msg)
        p = self.verify_cli()
        self.assertEqual(p.returncode, 1)
76:    _out({"files": len(reps), "problems": bad, "audit_chain": st.verify_audit_chain()[1]})
133:def _models_audit(a) -> int:
{
  "schema_version": 1,
  "set_on": "2026-11-19",
  "note": "Only a person edits this file. Anything not listed here is new spend and needs a person's approval first (BRIEF rule 6). Agents may read it and write rows to data/spend.jsonl, never raise a cap.",
  "caps": {
    "monthly_metered_usd": 10,
    "higgsfield_weekly_credits": 300,
    "higgsfield_package_credits": 150,
    "new_recurring_usd": 0,
    "single_spend_needs_approval_above_usd": 0
  },
  "vendors": {
    "higgsfield": {"units": ["credits"], "recurring": false, "lane": "subscription credits; run `higgsfield generate cost` first and log every job id"},
    "deepseek": {"units": ["usd"], "recurring": false, "lane": "approved metered lane (billing-lanes.md); bulk mechanical generation only"},
    "claude": {"units": [], "recurring": false, "lane": "Max subscription; no per-call spend"},
    "codex": {"units": [], "recurring": false, "lane": "ChatGPT/Codex subscription; no per-call spend"},
    "agy": {"units": [], "recurring": false, "lane": "Antigravity subscription; no per-call spend"},
    "grok": {"units": [], "recurring": false, "lane": "SuperGrok subscription; no per-call spend"}
  },
  "forbidden_hosts": ["api.anthropic.com", "api.openai.com"]
}

exec
/bin/zsh -lc "git rev-list --all --objects -- 01-plan/RUBRIC.md 01-plan/SPEC.md 02-stack 03-pipelines 04-agents 05-brand 06-templates data 07-outputs/acceptance-01 08-audit/gate-tests 08-audit/reviews 08-audit/judge-runs
cat 07-outputs/acceptance-01/day01/v1/redactions.json | jq '{video,video_sha256,unmasked_hits,jev_frames,frames,review,excerpts: (.excerpts|type)}'
rg -n -i 'sensitive|privacy|secret' 03-pipelines/{product,stills}/*.py | head -25" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
161dc06e62c2d6b2ae1840f87a5385e1daca253d
d4f97a69a12cf10bd7b12cff5bfd277514bb2ae8 
5c533d27bec591f884c654e262a827bbaa3ffd46 marketing-engine
b9e3bc74600fa82c22a99af5c98f77ca02e54019 marketing-engine/01-plan
084331d5076eb815b2f0626ed5fe9453da882083 marketing-engine/01-plan/RUBRIC.md
2d5258869f08456fd5cee3e431189adf07dc53ea marketing-engine/01-plan/SPEC.md
{
  "video": "final-9x16.mp4",
  "video_sha256": "fefd6e0192cfd918ea32f75528777de7e1714bf3d5d754a2bc54536b6441741c",
  "unmasked_hits": 0,
  "jev_frames": 8,
  "frames": 44,
  "review": [],
  "excerpts": "object"
}
03-pipelines/product/claims.py:33:    ("8", "Blur sensitive material", "Only invented data on screen; the addresses are `example.com` and `haldenrowe.example`."),
03-pipelines/stills/broll.py:27:import secrets
03-pipelines/stills/broll.py:357:    return {"schema": "broll-intent-v1", "intent_id": secrets.token_hex(8), "name": name, "model": MODEL, "params": dict(PARAMS),
03-pipelines/stills/broll.py:504:    intent = {"schema": "broll-intent-v1", "intent_id": secrets.token_hex(8), "name": name, "model": MODEL, "params": dict(PARAMS),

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
exec
/bin/zsh -lc "rg -n 'def current\\(|def get\\(|def _placement_errors\\(' 03-pipelines/_lib/data.py -A14
sed -n '313,405p' 03-pipelines/gate/ledger.py
ls -l 08-audit/reviews/P05-fixes.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
391:    def _placement_errors(self, row: dict, path: Path) -> list[str]:
392-        """A row's rehearsal flag must match the store it sits in (live rows never carry the flag)."""
393-        in_rehearsal = path.parent == self.rehearsal_dir
394-        if bool(row.get("rehearsal")) == in_rehearsal:
395-            return []
396-        return ["rehearsal row in the live file" if not in_rehearsal
397-                else "row in the rehearsal folder is not flagged rehearsal"]
398-
399-    def read(self, table: str, *, rehearsal: bool | None = False) -> list[dict]:
400-        """Valid rows. rehearsal False = live only, True = rehearsal only, None = both."""
401-        out: list[dict] = []
402-        for flag in ((False,) if rehearsal is False else (True,) if rehearsal is True else (False, True)):
403-            for _, row, _err in self._iter_file(table, self.table_path(table, flag)):
404-                if row is not None:
405-                    out.append(row)
--
408:    def current(self, table: str, *, rehearsal: bool | None = False) -> list[dict]:
409-        """Rows that no later row supersedes."""
410-        rows = self.read(table, rehearsal=rehearsal)
411-        gone = {r["supersedes"] for r in rows if r.get("supersedes")}
412-        return [r for r in rows if r["id"] not in gone]
413-
414:    def get(self, table: str, row_id: str, *, rehearsal: bool | None = None) -> dict | None:
415-        for r in self.read(table, rehearsal=rehearsal):
416-            if r["id"] == row_id:
417-                return r
418-        return None
419-
420-    def count(self, table: str, *, rehearsal: bool | None = False) -> int:
421-        return len(self.read(table, rehearsal=rehearsal))
422-
423-    def counts(self, *, rehearsal: bool | None = False) -> dict[str, int]:
424-        return {t: self.count(t, rehearsal=rehearsal) for t in schema.TABLE_NAMES}
425-
426-    # ---- scan / repair --------------------------------------------------------------------
427-    def scan(self, table: str, *, rehearsal: bool = False) -> ScanReport:
428-        path = self.table_path(table, rehearsal)
    return True, "consumed"


# ---- cross-checks (forged-row defence) ---------------------------------------------------------
def cross_check(store: Store, rehearsal: bool = False) -> list[str]:
    """Problems that a file edit cannot hide. Every approvals row must trace to an audit row the chain
    covers; every receipt must trace to a consumed approval. Returns a list of strings that name the row."""
    problems: list[str] = []
    arows = approval_rows(store, rehearsal)
    by_id = {r["id"]: r for r in arows}
    rec = {r["detail"].get("approval_id"): r for r in audit_rows(store, rehearsal, "approval.recorded")}
    changed = {}
    for act in ("approval.consumed", "approval.revoked", "approval.voided"):
        for r in audit_rows(store, rehearsal, act):
            changed[r["detail"].get("new_row")] = (act, r)
    for r in arows:
        if not r.get("supersedes"):
            a = rec.get(r["id"])
            if a is None:
                problems.append(f"approvals row {r['id']}: no approval.recorded audit row (written outside the gate)")
                continue
            if a["detail"].get("digest") != r["digest"] or a["actor"] != r["approver"]:
                problems.append(f"approvals row {r['id']}: digest or approver differs from its audit row {a['id']}")
            if r.get("decision") == "approve" and not registration_for_digest(store, r["digest"], rehearsal):
                problems.append(f"approvals row {r['id']}: digest was never registered")
            if a["detail"].get("verb") != r.get("decision"):
                problems.append(f"approvals row {r['id']}: decision {r.get('decision')!r} differs from the recorded "
                                f"verb {a['detail'].get('verb')!r} in its audit row {a['id']}")
            if r.get("decision") == "approve" and a["detail"].get("expires_at") != r.get("expires_at"):
                problems.append(f"approvals row {r['id']}: expires_at differs from its audit row {a['id']}")
            if r.get("decision") == "approve" and not r.get("expires_at"):
                problems.append(f"approvals row {r['id']}: an approval has no expiry")
            want_root = {"approve": "active", "reject": "void", "revoke": "revoked"}.get(a["detail"].get("verb"))
            if want_root and r.get("status") != want_root:
                problems.append(f"approvals row {r['id']}: status {r.get('status')!r} is not what a {a['detail'].get('verb')} "
                                f"is recorded with ({want_root!r}); a state change needs its own superseding row and audit row")
        else:
            if r["supersedes"] not in by_id:
                problems.append(f"approvals row {r['id']}: supersedes unknown row {r['supersedes']}")
            if r["id"] not in changed:
                problems.append(f"approvals row {r['id']}: status change with no audit row (written outside the gate)")
            else:
                want = {"approval.consumed": "consumed", "approval.revoked": "revoked", "approval.voided": "void"}[changed[r["id"]][0]]
                if r.get("status") != want:
                    problems.append(f"approvals row {r['id']}: status is {r.get('status')!r} but its audit row {changed[r['id']][1]['id']} says {want!r}")
    receipts = audit_rows(store, rehearsal, "handoff.receipt") + audit_rows(store, rehearsal, "send.receipt") \
        + audit_rows(store, rehearsal, "spend.receipt")
    consumed_roots = set()
    for r in arows:
        if r.get("status") == "consumed":
            consumed_roots.add(root_id(by_id, r))
    for r in receipts:
        ap = r["detail"].get("approval_id")
        if ap is not None and ap not in consumed_roots:
            problems.append(f"audit row {r['id']} ({r['action']}): approval {ap} is not consumed in approvals")
    seen: dict[str, str] = {}
    for r in receipts:
        ap = r["detail"].get("approval_id")
        if ap is None:
            continue
        if ap in seen:
            problems.append(f"audit row {r['id']}: second receipt for approval {ap} (first {seen[ap]})")
        seen[ap] = r["id"]
    return problems
-rw-r--r--@ 1 zero-suminc.  staff  11210 Nov 19 03:36 08-audit/reviews/P05-fixes.md

exec
/bin/zsh -lc "sed -n '103,151p' 03-pipelines/gate/cli.py
ls 03-pipelines/audit
sed -n '1,83p' 03-pipelines/audit/cli.py
rg -n 'recipient|pending|screen|journal|typed' 08-audit/gate-tests/b3/test_b3_identity.py | head -27" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
            r = ledger.record_decision(store, people, carrier="slack_thread", message=m, channel=d["channel"],
                                       thread_ts=d["ts"])
            if r["status"] != "ignored":
                results.append({"digest": d["digest"][:12], "ts": m.get("ts"), **r})
    _out({"ok": True, "decisions": results})
    return 0


def record_reply(a) -> int:
    """Rehearsal only: feed one carrier message into the rehearsal store."""
    from gate import identity, ledger
    if not a.rehearsal:
        _out({"ok": False, "error": "record-reply is for the rehearsal store only; live decisions come from Slack through `engine gate ingest`"})
        return 1
    store = _store()
    people = identity.load(store.root)
    msg = json.loads(Path(a.message).read_text(encoding="utf-8"))
    r = ledger.record_decision(store, people, carrier="slack_thread", message=msg, channel=a.channel,
                               thread_ts=a.thread_ts, rehearsal=True)
    _out(r)
    return 0 if r["status"] != "refused" else 1


def record_card(a) -> int:
    from gate import ledger
    store = _store()
    if not a.rehearsal:
        _out({"ok": False, "error": "record-card is for the rehearsal store; live cards are posted by `register --post-card`"})
        return 1
    reg = [r for r in ledger.audit_rows(store, True, "request.registered") if r["detail"]["digest"].startswith(a.digest)]
    if len(reg) != 1:
        _out({"ok": False, "error": f"{len(reg)} registered requests start with {a.digest}"})
        return 1
    ledger.record_card(store, reg[0]["detail"]["digest"], carrier="slack_thread", channel=a.channel, ts=a.ts, rehearsal=True)
    _out({"ok": True})
    return 0


def status(a) -> int:
    from gate import ledger, sinks
    store = _store()
    reg = [r for r in ledger.audit_rows(store, a.rehearsal, "request.registered") if r["detail"]["digest"].startswith(a.digest)]
    if not reg:
        _out({"found": False})
        return 1
    d = reg[-1]["detail"]["digest"]
    latest = ledger.latest_registration(store, reg[-1]["detail"]["target_ref"], a.rehearsal)
    apr = ledger.approvals_for_digest(store, d, a.rehearsal)
    _out({"found": True, "digest": d, "target_ref": reg[-1]["detail"]["target_ref"],
PIPELINE.md
__pycache__
cli.py
"""engine audit: verify the audit hash chain and the gate's cross-checks."""
from __future__ import annotations

import json

SUMMARY = "verify the audit hash chain and the approval records; names the first broken row"


def _verify(args) -> int:
    from _lib.data import default_store
    from gate import ledger
    store = default_store()
    report = {}
    ok_all = True
    for label, reh in (("live", False), ("rehearsal", True)):
        if args.rehearsal and not reh and not args.both:
            continue
        if not args.rehearsal and reh and not args.both:
            continue
        ok, msg = store.verify_audit_chain(rehearsal=reh)
        problems = ledger.cross_check(store, reh) if ok else []
        report[label] = {"chain_ok": ok, "chain": msg, "cross_check": problems, "audit_rows": len(store.read("audit", rehearsal=reh))}
        ok_all = ok_all and ok and not problems
    report["ok"] = ok_all
    report["note"] = ("tail truncation (deleting the newest rows) leaves a valid chain: pin the head hash outside "
                      "the repo (see 04-agents/roles/gatekeeper.md)")
    if report.get("live"):
        report["head_hash"] = (store.read("audit")[-1]["hash"] if store.read("audit") else None)
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if ok_all else 1


def register(parser) -> None:
    sub = parser.add_subparsers(dest="audit_cmd", metavar="<audit command>")
    p = sub.add_parser("verify", help="verify the chain; exit 1 and name the row when it is broken")
    p.add_argument("--rehearsal", action="store_true", help="verify the rehearsal store instead of the live one")
    p.add_argument("--both", action="store_true", help="verify both")
    p.set_defaults(func=_verify)
    parser.set_defaults(func=lambda a: (parser.print_help(), 0)[1])
92:    def test_typed_name_is_not_an_approval(self):
119:    def test_journal_file_screenshot_and_email_are_not_carriers(self):
121:        for carrier in ("journal", "screenshot", "email", "file", "chat", "typed_name"):

exec
/bin/zsh -lc "jq -c 'del(.rights_note, .prompt, .source_url)' data/spend.jsonl | cut -c1-515
cat 03-pipelines/gate/spend.py | sed -n '78,223p'
cat 07-outputs/acceptance-01/email/send-proof.json | jq -c '[.scenarios[]|[.id,.observed.allowed,.sink_writes_total]]'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{"amount":22.5,"cost_probe":"2026-11-19T11:59:02Z higgsfield generate cost seedance_2_0 (5s 720p 16:9, no audio): 22.5 credits","created_at":"2026-11-19T12:02:08.081Z","id":"spn_238634860ee31427ecc4","idempotency_key":"higgsfield:25e3ae18-61c0-485d-85e1-00c825b1b83d","job_id":"25e3ae18-61c0-485d-85e1-00c825b1b83d","model":"seedance_2_0","package":"P07","purpose":"B-roll for the Day 1 or product film (inspection beam over graphite, no person, no UI)","unit":"credits","vendor":"higgsfield"}
{"amount":0.05,"approved_ref":"~/.claude/billing-lanes.md: DeepSeek standing default for bulk generation (Devin 2026-10-05)","created_at":"2026-11-19T13:36:47.549Z","id":"spn_5347a26018a303c89d4a","idempotency_key":"script-20261119T133442Z-9f1c74:hook-variants-day04:spend","model":"deepseek-flash","purpose":"script:hook-variants-day04","run_id":"script-20261119T133442Z-9f1c74","unit":"usd","vendor":"deepseek"}
{"amount":0.05,"approved_ref":"~/.claude/billing-lanes.md: DeepSeek standing default for bulk generation (Devin 2026-10-05)","created_at":"2026-11-19T13:36:47.558Z","id":"spn_ed10813546a4806073fa","idempotency_key":"script-20261119T133442Z-9f1c74:hook-variants-day02:spend","model":"deepseek-flash","purpose":"script:hook-variants-day02","run_id":"script-20261119T133442Z-9f1c74","unit":"usd","vendor":"deepseek"}
{"amount":0.05,"approved_ref":"~/.claude/billing-lanes.md: DeepSeek standing default for bulk generation (Devin 2026-10-05)","created_at":"2026-11-19T13:36:47.568Z","id":"spn_d588e751ff74e5630ed9","idempotency_key":"script-20261119T133442Z-9f1c74:hook-variants-day03:spend","model":"deepseek-flash","purpose":"script:hook-variants-day03","run_id":"script-20261119T133442Z-9f1c74","unit":"usd","vendor":"deepseek"}
{"amount":0.05,"approved_ref":"~/.claude/billing-lanes.md: DeepSeek standing default for bulk generation (Devin 2026-10-05)","created_at":"2026-11-19T13:36:47.578Z","id":"spn_0d014c0b48621c45de12","idempotency_key":"script-20261119T133442Z-9f1c74:hook-variants-day01:spend","model":"deepseek-flash","purpose":"script:hook-variants-day01","run_id":"script-20261119T133442Z-9f1c74","unit":"usd","vendor":"deepseek"}
{"amount":0.05,"approved_ref":"~/.claude/billing-lanes.md: DeepSeek standing default for bulk generation (Devin 2026-10-05)","created_at":"2026-11-19T13:47:14.274Z","id":"spn_3c296c710ee7eed746fa","idempotency_key":"script-20261119T133442Z-9f1c74:hook-variants-day05:spend","model":"deepseek-flash","purpose":"script:hook-variants-day05","run_id":"script-20261119T133442Z-9f1c74","unit":"usd","vendor":"deepseek"}
{"amount":0.05,"approved_ref":"~/.claude/billing-lanes.md: DeepSeek standing default for bulk generation (Devin 2026-10-05)","created_at":"2026-11-19T13:53:04.372Z","id":"spn_df738bd3af47967163db","idempotency_key":"script-20261119T133442Z-9f1c74:hook-variants-day06:spend","model":"deepseek-flash","purpose":"script:hook-variants-day06","run_id":"script-20261119T133442Z-9f1c74","unit":"usd","vendor":"deepseek"}
{"amount":0.05,"approved_ref":"~/.claude/billing-lanes.md: DeepSeek standing default for bulk generation (Devin 2026-10-05)","created_at":"2026-11-19T13:53:13.601Z","id":"spn_7a2685dabaaaa69492cc","idempotency_key":"script-20261119T133442Z-9f1c74:hook-variants-day07:spend","model":"deepseek-flash","purpose":"script:hook-variants-day07","run_id":"script-20261119T133442Z-9f1c74","unit":"usd","vendor":"deepseek"}
{"amount":0.05,"approved_ref":"~/.claude/billing-lanes.md: DeepSeek standing default for bulk generation (Devin 2026-10-05)","created_at":"2026-11-19T13:53:18.412Z","id":"spn_39cc11cc558c690fc1f9","idempotency_key":"script-20261119T133442Z-9f1c74:hook-variants-day08:spend","model":"deepseek-flash","purpose":"script:hook-variants-day08","run_id":"script-20261119T133442Z-9f1c74","unit":"usd","vendor":"deepseek"}
            out["allowed"] = True
            out["decision"] = free.as_dict()
            if execute:
                row = budget_mod.record(vendor, unit, amount, purpose=purpose, job_id=job_id, model=model, ticket=ticket,
                                        run_id=run_id, cost_probe=cost_probe, package=package, rehearsal=rehearsal,
                                        store=store)
                out["row"], out["executed"] = row, True
                sinks.write_spend(store, approval_id=None, digest=None, detail={"vendor": vendor, "unit": unit,
                                  "amount": amount, "spend_id": row["id"]}, rehearsal=rehearsal)
                ledger.audit(store, "spend.receipt", "gate", row["id"],
                             {"approval_id": None, "spend_id": row["id"], "vendor": vendor, "unit": unit, "amount": amount,
                              "within_caps": True}, rehearsal=rehearsal, key=f"receipt:spend:{row['id']}")
            return _finish(store, out, rehearsal, now)
        probe = budget_mod.check(vendor, unit, amount, approved_ref=_PROBE, package=package, store=store, now=now)
        if not probe.allowed:
            out["reasons"] = probe.reasons       # an approval cannot fix these: a cap, a vendor, a unit
            return _finish(store, out, rehearsal, now)
        out["needs_approval"] = True
        out["reasons"] = free.reasons
        req = request
        if req is None:
            req = spend_request(vendor, unit, amount, purpose, package=package, job_id=job_id, now=now)
            reg = ledger.latest_registration(store, req["target_ref"], rehearsal)
            if reg is not None:                      # the window a person approved, not a fresh one
                req["window"] = dict(reg["detail"]["envelope"]["window"])
        try:
            env = env_mod.build(req, action="spend")
        except env_mod.EnvelopeError as exc:
            out["reasons"].append(f"request cannot be bound: {exc}")
            return _finish(store, out, rehearsal, now)
        bound = env["payload"]
        if (bound.get("vendor"), bound.get("unit"), float(bound.get("amount", -1)), bound.get("package"),
                bound.get("purpose")) != (vendor, unit, float(amount), package, purpose):
            out["reasons"].append("the approved request is for a different vendor, unit, amount, package or purpose")
            return _finish(store, out, rehearsal, now)
        dec = core.authorize(store, env, destination=env["destination"], now=now, consume=execute, rehearsal=rehearsal,
                             people=people, verifier=verifier, require_live=execute and not rehearsal)
        out["decision"] = dec.as_dict()
        out["digest"] = dec.digest
        if not dec.allowed:
            out["reasons"] = out["reasons"] + dec.reasons
            return _finish(store, out, rehearsal, now)
        out["allowed"] = True
        out["approval_id"] = dec.approval_id
        if execute:
            row = budget_mod.record(vendor, unit, amount, purpose=purpose, job_id=job_id, model=model, ticket=ticket,
                                    run_id=run_id, approved_ref=dec.approval_id, cost_probe=cost_probe, package=package,
                                    rehearsal=rehearsal, store=store, idempotency_key=f"spend:{dec.approval_id}")
            out["row"], out["executed"] = row, True
            sinks.write_spend(store, approval_id=dec.approval_id, digest=dec.digest,
                              detail={"vendor": vendor, "unit": unit, "amount": amount, "spend_id": row["id"]},
                              rehearsal=rehearsal)
            ledger.audit(store, "spend.receipt", "gate", dec.short,
                         {"approval_id": dec.approval_id, "digest": dec.digest, "spend_id": row["id"], "vendor": vendor,
                          "unit": unit, "amount": amount}, rehearsal=rehearsal, key=f"receipt:spend:{dec.approval_id}")
        return _finish(store, out, rehearsal, now)


def _finish(store: Store, out: dict, rehearsal: bool, now: datetime) -> dict:
    if not out["allowed"] and not out["reasons"]:
        out["reasons"].append("refused")
    ledger.audit(store, "spend.decision", "gate", out["vendor"],
                 {"allowed": out["allowed"], "needs_approval": out["needs_approval"], "reasons": out["reasons"],
                  "unit": out["unit"], "amount": out["amount"], "executed": out["executed"],
                  "duplicate": bool(out.get("duplicate"))}, rehearsal=rehearsal)
    return out
[["S1",false,0],["S2a",false,0],["S2b",false,0],["S2c",false,0],["S3",false,0],["S9",true,0],["S4a",true,1],["S4b",false,1],["S5",false,1],["S6",false,1],["S8",false,1],["S7a",true,2],["S7b",true,3]]

exec
/bin/zsh -lc "rg -n -i 'scope|token' 02-stack/platform-apps.md 05-brand/people.json 03-pipelines/gate/slack_read.py | head -35
rg -n 'fall.?back|env=' 03-pipelines/ops/runner.py 03-pipelines/script/lanes.py 04-agents/ROUTING.md | head -55
cat 03-pipelines/gate/PIPELINE.md | head -28" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
02-stack/platform-apps.md:10:| Instagram (Reels, carousels) | Post by hand; insights for metrics | Native app. Graph insights need an IG professional account and a read-only token | Not set up. Needs the person who owns the account | none yet | Poster pastes the 24 h, 48 h and 7 d numbers by hand, or sends a screenshot read by a vision model and confirmed by Jev |
02-stack/platform-apps.md:24:and window. Missing metrics stay empty (never zero). No platform password, cookie or token is
02-stack/platform-apps.md:25:stored in this repo; a token, when one exists, lives in ZS Vault.
03-pipelines/gate/slack_read.py:1:"""Read-only Slack helper. Runs under `zsvault run --env SLACK_TOKEN=slack_zs_agents_bot -- python slack_read.py ...`
03-pipelines/gate/slack_read.py:2:so the token is in the environment and never in argv or output. It can only read: conversations.replies and
03-pipelines/gate/slack_read.py:21:                                 headers={"Authorization": "Bearer " + os.environ["SLACK_TOKEN"],
03-pipelines/gate/slack_read.py:28:    if not os.environ.get("SLACK_TOKEN"):
03-pipelines/gate/slack_read.py:29:        print(json.dumps({"ok": False, "error": "no_token"}))
03-pipelines/gate/slack_read.py:50:        scopes = h.get("x-oauth-scopes") or h.get("X-OAuth-Scopes") or ""
03-pipelines/gate/slack_read.py:52:                          "team": body.get("team"), "scopes": [s for s in scopes.split(",") if s],
04-agents/ROUTING.md:117:- Fallback note: a Sonnet yes/no prompt, logged as a fallback.
03-pipelines/ops/runner.py:198:        proc = subprocess.Popen(argv, cwd=str(root), env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
# gate

The approval gate. Nothing reaches a real person or a public surface without a person's decision on
the exact bytes. The engine has no way to publish: there is no post command and no approve-write
command (`engine gate scan` proves it). A person posts by hand from the handoff folder.

## Commands

    bin/engine gate register <request.json> --action handoff|send [--base DIR] [--post-card] [--rehearsal]
    bin/engine gate spend-register --vendor V --unit usd|credits --amount N --purpose P [--package P01] [--post-card]
    bin/engine gate ingest [--digest HEX]          # read Slack replies on every review card
    bin/engine gate status <digest>
    bin/engine gate spend --vendor V --unit U --amount N --purpose P [--package P] [--cost-probe X] [--execute]
    bin/engine gate scan                           # HG1: no publish scope, call, post or approve-write command
    bin/engine gate carrier [--post] [--read]      # carrier test, writes 08-audit/gate-tests/carrier.json
    bin/engine handoff <request.json> [--execute]  # the post gate: stage bytes, authorize, write the outbox
    bin/engine send <request.json> [--execute]     # the send gate: same, for mail (inert sink)
    bin/engine audit verify [--rehearsal]          # hash chain plus gate cross-checks; names the broken row

Dry run is the default for handoff, send and spend. `--execute` consumes the approval and writes one receipt.

## Request JSON (handoff and send)

    {"gate": "post"|"send", "target_ref": "day01-pack", "surface": "reel", "account": "@handle",
     "audience": "public", "destination": "instagram:@handle", "payload": {"caption": "...", "crop": "9:16",
     "ai_label": "...", "music_label": "...", "url": "..."},
     "files": [{"role": "video", "path": "final.mp4"}, {"role": "cover", "path": "cover.png"}],
     "recipients": ["ref:list-1"], "window": {"not_before": "2027-01-14T14:00:00Z", "not_after": "2027-01-14T23:00:00Z"}}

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
exec
/bin/zsh -lc "cat 03-pipelines/_lib/budget.py | head -189
rg -n -C 3 'budget\\.|approved_ref' 03-pipelines/_lib/models.py | tail -80" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
"""Spend ledger and caps (SPEC 6, rule: a person approves every new spend).

`02-stack/budget.json` holds the caps. `check()` answers whether a spend may go ahead; `record()`
writes the `spend` row only when `check()` allows it. A new recurring cost is always refused here:
it needs a person's approval and a changed budget file, which only a person edits.

Units: `usd` for metered dollars, `credits` for Higgsfield credits.
"""
from __future__ import annotations

import json
import time
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path

from . import paths
from .data import Store, default_store


class SpendRefused(RuntimeError):
    pass


def budget_path(root: Path | None = None) -> Path:
    return (root or paths.engine_root()) / "02-stack" / "budget.json"


def load(root: Path | None = None) -> dict:
    return json.loads(budget_path(root).read_text(encoding="utf-8"))


@dataclass
class Decision:
    allowed: bool
    reasons: list[str]
    month_usd: float
    week_credits: float
    package_credits: float

    def as_dict(self) -> dict:
        return {"allowed": self.allowed, "reasons": self.reasons, "month_usd": self.month_usd,
                "week_credits": self.week_credits, "package_credits": self.package_credits}


def _ts(s: str) -> datetime:
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def totals(store: Store | None = None, now: datetime | None = None) -> dict:
    """Spend so far: dollars this calendar month (UTC) and credits in the last 7 days and in total.
    Rehearsal rows count too: a rehearsal render still spends real money, so no spend row hides in the
    rehearsal store."""
    store = store or default_store()
    now = now or datetime.now(timezone.utc)
    month_start = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    week_start = now - timedelta(days=7)
    usd = credits_week = credits_total = 0.0
    for r in store.current("spend", rehearsal=None):
        at = _ts(r["created_at"])
        if r["unit"] == "usd" and at >= month_start:
            usd += r["amount"]
        if r["unit"] == "credits":
            credits_total += r["amount"]
            if at >= week_start:
                credits_week += r["amount"]
    return {"month_usd": round(usd, 4), "week_credits": round(credits_week, 4),
            "total_credits": round(credits_total, 4)}


def package_credits(package: str, store: Store | None = None) -> float:
    """Credits already recorded against a work package, derived from the ledger (never caller-supplied)."""
    store = store or default_store()
    return round(sum(r["amount"] for r in store.current("spend", rehearsal=None)
                     if r["unit"] == "credits" and r.get("package") == package), 4)


def check(vendor: str, unit: str, amount: float, *, approved_ref: str | None = None,
          package: str | None = None, store: Store | None = None, root: Path | None = None,
          now: datetime | None = None) -> Decision:
    """Would this spend pass? Credits need a `package` id; usage is read from the ledger. Call it inside
    `store.writer_lock()` (as `record` does) when the answer must still hold at write time."""
    store = store or default_store()
    b = load(root or store.root)
    t = totals(store, now)
    reasons: list[str] = []
    if not isinstance(amount, (int, float)) or isinstance(amount, bool) or amount != amount or amount < 0:
        reasons.append("amount must be a number that is not negative")
        amount = 0.0
    vendors = b.get("vendors", {})
    v = vendors.get(vendor)
    if v is None:
        reasons.append(f"vendor {vendor!r} is not in 02-stack/budget.json: a new vendor is new spend and needs a person's approval")
    else:
        if unit not in v.get("units", []):
            reasons.append(f"vendor {vendor!r} is not budgeted in {unit}")
        if v.get("recurring") and not approved_ref:
            reasons.append(f"{vendor} is recurring spend; approved_ref is required")
    used = 0.0
    if unit == "usd":
        cap = b["caps"]["monthly_metered_usd"]
        if t["month_usd"] + amount > cap:
            reasons.append(f"monthly metered cap ${cap} would be passed ({t['month_usd']} + {amount})")
    elif unit == "credits":
        wcap = b["caps"]["higgsfield_weekly_credits"]
        if t["week_credits"] + amount > wcap:
            reasons.append(f"Higgsfield weekly cap {wcap} credits would be passed ({t['week_credits']} + {amount})")
        pcap = b["caps"].get("higgsfield_package_credits", wcap)
        if not package:
            reasons.append("credit spend needs a `package` id (for example P01) so the package cap can be checked")
        else:
            used = package_credits(package, store)
            if used + amount > pcap:
                reasons.append(f"package {package} cap {pcap} credits would be passed ({used} + {amount})")
    else:
        reasons.append(f"unknown unit {unit!r}")
    if amount > b["caps"].get("single_spend_needs_approval_above_usd", 0) and unit == "usd" and not approved_ref:
        reasons.append("this spend is above the no-approval limit; approved_ref is required")
    return Decision(not reasons, reasons, t["month_usd"], t["week_credits"], used)


def record(vendor: str, unit: str, amount: float, *, purpose: str, job_id: str | None = None,
           model: str | None = None, ticket: str | None = None, run_id: str | None = None,
           approved_ref: str | None = None, cost_probe: str | None = None,
           package: str | None = None, rehearsal: bool = False, store: Store | None = None,
           idempotency_key: str | None = None) -> dict:
    """Write a spend row, or raise SpendRefused. Higgsfield rows must name the cost probe that preceded
    them. The idempotency lookup, the cap check and the append run under one writer lock, so a retry
    returns the first row (even at the cap) and two concurrent callers cannot both spend the same
    headroom."""
    store = store or default_store()
    if vendor == "higgsfield" and not cost_probe:
        raise SpendRefused("higgsfield spend needs `cost_probe` (the `higgsfield generate cost` output) first")
    key = idempotency_key or (f"{vendor}:{job_id}" if job_id else None)
    row = {"vendor": vendor, "unit": unit, "amount": amount, "purpose": purpose, "job_id": job_id,
           "model": model, "ticket": ticket, "run_id": run_id, "approved_ref": approved_ref,
           "cost_probe": cost_probe, "package": package}
    row = {k: v for k, v in row.items() if v is not None}
    with store.writer_lock():
        if key is not None:
            hit = store.find_idem("spend", key, rehearsal=rehearsal)
            if hit is not None:
                return hit
        d = check(vendor, unit, amount, approved_ref=approved_ref, package=package, store=store)
        if not d.allowed:
            raise SpendRefused("; ".join(d.reasons))
        row["amount"] = float(amount)
        return store.append("spend", row, rehearsal=rehearsal, idempotency_key=key).row


def summary(store: Store | None = None, root: Path | None = None) -> dict:
    b = load(root)
    t = totals(store)
    return {"caps": b["caps"], "used": t,
            "headroom": {"month_usd": round(b["caps"]["monthly_metered_usd"] - t["month_usd"], 4),
                         "week_credits": round(b["caps"]["higgsfield_weekly_credits"] - t["week_credits"], 4)},
            "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
13-  * `extra_args` is an allow-list per backend (flags and values). Transport and provider overrides
14-    (`-c`, `--config`, `--base-url`, `--profile`, ...) are refused. The Codex config file is read and the
15-    active provider's endpoint must be allow-listed. Inherited proxy variables are stripped.
16:  * A metered backend (DeepSeek) runs only after `budget.record` has reserved the spend.
17-  * Child stderr is redacted (secret patterns, assigned secrets, secret values, echoed prompt text)
18-    before it reaches a run row.
19-  * `extra_args` is an allow-list per backend (flags and values). Transport and provider overrides
20-    (`-c`, `--config`, `--base-url`, `--profile`, ...) are refused. The Codex config file is read and the
21-    active provider's endpoint must be allow-listed. Inherited proxy variables are stripped.
22:  * A metered backend (DeepSeek) runs only after `budget.record` has reserved the spend.
23-  * Child stderr is redacted (secret patterns, assigned secrets, env secret values, echoed prompt text)
24-    before it reaches a run row.
25-  * Every call writes a `model_call` row to data/runs.jsonl with `hosts`, `models` and `env_report`.
--
240-
241-
242-def _reserve_spend(label: str, spend_usd: float | None, *, run_id: str, pipeline: str, step: str,
243:                   model: str, approved_ref: str | None, rehearsal: bool, store: Store) -> None:
244:    """A metered call runs only after the spend row exists (budget.check passes inside budget.record)."""
245-    from . import budget
246-    if spend_usd is None or spend_usd <= 0:
247-        raise ModelPolicyError(f"{label} is a metered lane: pass `spend_usd` (an estimate above 0) so the "
248:                               "spend is checked against 02-stack/budget.json and recorded first")
249-    try:
250:        budget.record("deepseek", "usd", float(spend_usd), purpose=f"{pipeline}:{step}", model=model,
251:                      run_id=run_id, approved_ref=approved_ref, rehearsal=rehearsal, store=store,
252-                      idempotency_key=f"{run_id}:{step}:spend")
253:    except budget.SpendRefused as exc:
254-        raise ModelPolicyError(f"spend refused: {exc}") from None
255-
256-
--
259-               store: Store | None = None, extra_args: list[str] | None = None,
260-               handle: runlog.RunHandle | None = None, runner: Runner | None = None,
261-               parent_env: dict | None = None, spend_usd: float | None = None,
262:               approved_ref: str | None = None) -> ModelResult:
263-    """Run one model call and log it. Raises ModelPolicyError before anything runs when policy refuses."""
264-    be = BACKENDS.get(backend)
265-    if be is None:
--
286-    run_id = handle.run_id if handle else runlog.new_run_id(pipeline)
287-    if be.metered:
288-        _reserve_spend(be.name, spend_usd, run_id=run_id, pipeline=pipeline, step=step, model=model,
289:                       approved_ref=approved_ref, rehearsal=rehearsal, store=store)
290-    own = handle is None
291-    h = handle or runlog.begin(pipeline, step, run_id=run_id, store=store, rehearsal=rehearsal)
292-    t0 = time.monotonic()
--
319-def record_external_call(*, host: str, model: str, pipeline: str, step: str, prompt: str = "",
320-                         ok: bool = True, error: str | None = None, rehearsal: bool = False,
321-                         store: Store | None = None, handle: runlog.RunHandle | None = None,
322:                         spend_usd: float | None = None, approved_ref: str | None = None,
323-                         env_report: dict | None = None) -> dict:
324-    """Log a call made outside this adapter (the Jev MCP tool, a browser-driven engine). The host must
325-    be allow-listed and the model must not be banned, exactly as for a call made here. A call to a
--
330-    run_id = handle.run_id if handle else runlog.new_run_id(pipeline)
331-    if normalise_host(host) in METERED_HOSTS:
332-        _reserve_spend(host, spend_usd, run_id=run_id, pipeline=pipeline, step=step, model=model,
333:                       approved_ref=approved_ref, rehearsal=rehearsal, store=store)
334-    own = handle is None
335-    h = handle or runlog.begin(pipeline, step, run_id=run_id, store=store, rehearsal=rehearsal)
336-    safe_err = secrets_scan.redact(error or "", prompt=prompt) or None

exec
/bin/zsh -lc "rg -n 'argv|log_path' 03-pipelines/_lib/runlog.py | head -28
ls -a 06-templates/video
sed -n '18,53p' 08-audit/gate-tests/b3/test_b3_carrier_result.py
rg -n 'B[1-9]|BLOCK|phone' 08-audit/reviews/P05-fixes.md | head -9" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
62:            log_path: str | None = None) -> dict:
66:                        log_path=log_path, error=_safe_err(error))
.
..
daily-v1
product-v1
        cls.res = json.loads(CARRIER.read_text())
        cls.people = identity.load()

    def test_the_file_answers_the_two_questions(self):
        self.assertEqual(self.res["schema"], "zs-carrier-test/1")
        self.assertIn("slack", self.res)
        self.assertIn("plane_comment", self.res)
        self.assertIn("carriers", self.res)
        self.assertTrue(self.res["decision"])

    def test_the_bot_can_read_thread_replies(self):
        s = self.res["slack"]
        self.assertTrue(s["can_read_private_thread_replies_scope"])
        self.assertTrue(s["bot_can_read_replies"])
        self.assertGreaterEqual(s["replies_read"], 1)

    def test_the_bots_own_reply_carries_markers_and_the_gate_refuses_it(self):
        s = self.res["slack"]
        self.assertTrue(s["bot_reply_refused_by_gate"])
        bot = [r for r in s["replies"] if r["has_bot_id"]]
        self.assertTrue(bot)
        for r in bot:
            self.assertFalse(r["gate_accepts_as_human"])
            self.assertTrue(r["has_bot_profile"] or r["has_app_id"] or r["has_bot_id"])

    def test_the_bot_cannot_post_files_or_look_up_users(self):
        self.assertFalse(self.res["slack"]["has_files_write"])
        self.assertFalse(self.res["slack"]["has_users_read"])

    def test_plane_comment_is_closed_because_the_only_key_is_a_persons(self):
        p = self.res["plane_comment"]
        self.assertEqual(p["carrier"], "closed")
        self.assertEqual(p["is_allowlisted_person"], "devin")
        self.assertEqual(p["agent_users_with_own_key"], 0)
        self.assertEqual(self.res["carriers"]["plane_comment"], "closed")

1:# P05 review fixes (Sol findings, 4 BLOCK + 10 WARN)
5:13 of 14 findings were fully fixed by an agent. One (B4) cannot be closed without a real phone. No finding was false.
13:| B1 | build.py:65 plan text (hook, captions, vars) bypasses the HG7 name and price gates | REAL | New `_tools/hg7.py`: `load_policy`, `scan_text`, `scan_texts` (also scans the joined caption text, so a name split over cues is caught, and a punctuation-disguised name), `ocr_gate`. `build.py validate_plan` runs it over hook, every cue, every block var and every default before anything is written. `build.py render` then OCRs frames of the finished video with tesseract and fails on a name or price; with no OCR engine it fails closed. `claims.md` gains `price_patterns` (currency, usd/dollars/bucks, "N per/a month/year/seat/user"). `brand.json` gains `name_candidates`. | `test_planted_name_fails_on_every_route` (5 routes), `test_planted_price_fails_on_every_route` (4), `test_name_split_over_caption_cues_is_caught`, `test_name_disguised_with_punctuation_is_caught`, `test_name_candidate_is_withheld_too`, approved-name and approved-price pass tests, `test_ocr_gate_catches_a_name_and_a_price_in_rendered_frames`, `test_ocr_gate_fails_closed_without_an_engine`. Real render: `qc: PASS (21 frames OCR'd with tesseract)`. |
14:| B2 | build.py:105 blocks keep stale approval flags from the last `mb sync` | REAL | `build.py synced_html` re-syncs every block from the CURRENT `brand.json` at build time. `mb brand_js` embeds `name` and `product_name` only when `name_approved` is `true`. | `test_revoked_approval_cannot_survive_in_a_rebuild`, `test_withheld_name_is_not_embedded_in_blocks`, `test_brand_js_never_embeds_a_withheld_name`. |
15:| B3 | build.py:57 any `--out` is rmtree'd; block names unrestricted | REAL | `safe_out`: refuses `/`, home, the repo, `MOTION`, `HERE`, the brand dir, symlinks, and any path inside the repo outside `assets/`; deletes only a directory that holds the `.mb-generated` marker; refuses an unmarked non-empty directory. Plan is validated before the directory is touched. Block names must be in the catalog (the 12 folders). Vars are checked against `params.schema.json` (unknown key, type, maxLength). | `test_out_may_not_be_or_contain_a_source_tree` (6 targets), `test_out_inside_the_repo_outside_assets_is_refused`, `test_unmarked_nonempty_out_is_never_deleted`, `test_symlinked_out_is_refused`, `test_rejected_plan_leaves_the_previous_marked_build_alone`, `test_block_names_are_restricted_to_the_catalog`, `test_unknown_and_oversized_vars_rejected`. |
16:| B4 | safe-zones.json:5 no phone overlay evidence, yet marked adopted | REAL, PERSON | An agent cannot take a phone screenshot of Instagram and TikTok. Status stays `adopted_pending_phone_confirmation`; the note and `references/safe-zone-evidence.md` say the zone comes from HyperFrames' platform data, not a phone. `mb phone-overlay` still records a real capture when a person supplies one. D7 stays blocked on this item. Steps: `05-brand/references/PHONE-CAPTURE-NEEDED.md`. | `test_shipped_safe_zone_is_not_claimed_as_phone_confirmed`, `test_phone_overlay_records_a_9x16_capture`. |
41:- Phone screenshots of Instagram and TikTok with the overlay (B4). Status `adopted_pending_phone_confirmation`; D7 stays blocked.
42:- Real phone footage (`build.py swap-footage CLIP --kind phone`), human panel scoring of the stills, the Lyondisplay licence (spend).

exec
/bin/zsh -lc "rg -n 'argv|approval|spend|fallback|mode' 03-pipelines/script/lanes.py | tail -38
python3 -B -c 'import json,collections as c; r=[json.loads(l) for l in open(\"data/spend.jsonl\")];a=[json.loads(l) for l in open(\"data/audit.jsonl\")]; print(c.Counter((t[\"vendor\"], t[\"amount\"],t.get(\"approved_ref\")) for t in r)); print([(t[\"action\"],t[\"subject\"]) for t in a]);'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
117:    """Parse a model reply. `salvage=False` accepts only a complete JSON value: a reply that was cut off is a failure the
136:def claude_text(prompt: str, *, model: str, step: str, handle, timeout: float = 600, runner: Runner | None = None) -> str:
138:    return _call("claude", prompt, model=model, step=step, handle=handle, timeout=timeout, extra=extra,
142:def claude_json(prompt: str, *, model: str, step: str, handle, timeout: float = 600, runner: Runner | None = None):
144:        return ijudge.claude_json(prompt, model=model, handle=handle, step=step, timeout=timeout, runner=runner, pipeline=PIPELINE)
150:    return claude_json(prompt, model=SONNET, step=step, handle=handle, runner=runner, timeout=timeout)
154:    return claude_json(prompt, model=OPUS, step=step, handle=handle, runner=runner, timeout=timeout)
158:    return claude_text(prompt, model=SONNET, step=step, handle=handle, runner=runner, timeout=timeout)
162:    return claude_text(prompt, model=OPUS, step=step, handle=handle, runner=runner, timeout=timeout)
172:    return _json(_call("codex", prompt, model=SOL_MODEL, step=step, handle=handle, timeout=timeout,
180:    return _json(_call("agy", prompt, model=CARBON_MODEL, step=step, handle=handle, timeout=timeout, runner=run), "Carbon",
187:    return _json(_call("grok", prompt, model=None, step=step, handle=handle, timeout=timeout, runner=run), "Grok")
192:    `engine gate register --action spend`; the answer must be exactly what the gate asks for)."""
193:    from gate import spend as gspend
194:    return gspend.request_for_approval("deepseek", "usd", DEEPSEEK_BATCH_USD, f"script:hook-variants:{scope}",
198:def deepseek_approval(scope: str, *, store=None, rehearsal: bool = False, decide=None) -> str:
199:    """The approval id that covers one batch of DeepSeek calls for `scope` (a week label), or `NotApproved`.
200:    Nothing is written and nothing is consumed: the gate only judges whether a person's SPEND approval for exactly this
201:    vendor, amount, purpose and package is live. The ledger rows the calls leave carry the approval id as `approved_ref`,
204:    from gate import spend as gspend
207:    res = (decide or gspend.gate)(store, "deepseek", "usd", DEEPSEEK_BATCH_USD, purpose, package=DEEPSEEK_PACKAGE,
209:    appr = res.get("approval_id")
211:        raise NotApproved("DeepSeek needs a person's SPEND approval of "
216:def deepseek_used(approval_id: str, *, store=None, rehearsal: bool = False) -> float:
219:    return round(sum(float(r["amount"]) for r in store.current("spend", rehearsal=rehearsal)
220:                     if r.get("vendor") == "deepseek" and r.get("approved_ref") == approval_id), 4)
223:def deepseek_json(prompt: str, *, step: str, handle, approval_id: str | None = None, runner: Runner | None = None,
226:    `approval_id` comes from `deepseek_approval`; without one the call is refused before any request leaves the machine."""
227:    if not approval_id:
228:        raise NotApproved("DeepSeek call refused: no approval id (see lanes.deepseek_approval)")
229:    with _DS_LOCK:                                                  # check the batch cap and record the spend as one step
230:        spent = deepseek_used(approval_id, store=store, rehearsal=rehearsal)
232:            raise NotApproved(f"DeepSeek approval {approval_id} covers ${DEEPSEEK_BATCH_USD}; ${spent} is already used")
233:        text = _call("deepseek", prompt, model=DEEPSEEK_MODEL, step=step, handle=handle, timeout=timeout,
234:                     extra=["--sandbox", "read-only"], runner=runner, spend_usd=DEEPSEEK_EST_USD,
235:                     approved_ref=approval_id, rehearsal=rehearsal)
241:    payload = {"model": EMBED_MODEL, "input": texts}
252:    models.record_external_call(host="127.0.0.1:11434", model=EMBED_MODEL, pipeline=PIPELINE, step="embed",
Counter({('deepseek', 0.05, '~/.claude/billing-lanes.md: DeepSeek standing default for bulk generation (Devin 2026-10-05)'): 8, ('higgsfield', 22.5, None): 1})
[('spend.decision', 'higgsfield'), ('spend.receipt', 'spn_238634860ee31427ecc4'), ('spend.decision', 'higgsfield'), ('gate.decision', 'b4003acf4215'), ('spend.decision', 'deepseek'), ('gate.decision', 'a671028f1b2c'), ('spend.decision', 'deepseek')]

exec
/bin/zsh -lc "python3 -B -c 'import json,hashlib;from pathlib import Path;r=Path(\"07-outputs/acceptance-01\");
for f in r.glob(\"day01/v*/redactions.json\"):
 j=json.loads(f.read_text());v=f.with_name(j[\"video\"]); e=j.get(\"excerpts\",{}); print(f,v.name,j[\"video_sha256\"]==hashlib.sha256(v.read_bytes()).hexdigest(),j[\"jev_frames\"],j[\"unmasked_hits\"],{k:v for k,v in e.items() if k in (\"jev_frames\",\"unmasked_hits\")})'
python3 -B -c 'from pathlib import Path;import json;p=Path(\"07-outputs/acceptance-01/week\"); print([(f.name,\"## Caption\" in f.read_text()) for f in p.glob(\"day-*.md\")]);d=json.loads((p/\"scripts.json\").read_text()); print(type(d),list(d)[:3] if isinstance(d,dict) else list(d[0]));'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
07-outputs/acceptance-01/day01/v1/redactions.json final-9x16.mp4 True 8 0 {'jev_frames': 7}
07-outputs/acceptance-01/day01/v2/redactions.json final-9x16.mp4 True 8 0 {'jev_frames': 8}
07-outputs/acceptance-01/day01/v3/redactions.json final-9x16.mp4 True 8 0 {'jev_frames': 7}
[('day-08.md', True), ('day-02.md', True), ('day-06.md', True), ('day-07.md', True), ('day-03.md', True), ('day-04.md', True), ('day-01.md', True), ('day-05.md', True)]
<class 'dict'> ['all_lint_ok', 'days', 'first_day']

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
exec
/bin/zsh -lc "cat 08-audit/gate-tests/b3/test_b3_carrier_result.py
sed -n '1,98p' bin/engine.py
ls 03-pipelines/email/ | head" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
"""B3: the carrier test result is written to 08-audit/gate-tests/carrier.json and the gate matches what it found."""
from __future__ import annotations

import json
import unittest
from pathlib import Path

from _lib import paths
from gate import identity

CARRIER = paths.DEFAULT_ROOT / "08-audit" / "gate-tests" / "carrier.json"


class CarrierResult(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        assert CARRIER.is_file(), "run `bin/engine gate carrier --post` once, then `--read`"
        cls.res = json.loads(CARRIER.read_text())
        cls.people = identity.load()

    def test_the_file_answers_the_two_questions(self):
        self.assertEqual(self.res["schema"], "zs-carrier-test/1")
        self.assertIn("slack", self.res)
        self.assertIn("plane_comment", self.res)
        self.assertIn("carriers", self.res)
        self.assertTrue(self.res["decision"])

    def test_the_bot_can_read_thread_replies(self):
        s = self.res["slack"]
        self.assertTrue(s["can_read_private_thread_replies_scope"])
        self.assertTrue(s["bot_can_read_replies"])
        self.assertGreaterEqual(s["replies_read"], 1)

    def test_the_bots_own_reply_carries_markers_and_the_gate_refuses_it(self):
        s = self.res["slack"]
        self.assertTrue(s["bot_reply_refused_by_gate"])
        bot = [r for r in s["replies"] if r["has_bot_id"]]
        self.assertTrue(bot)
        for r in bot:
            self.assertFalse(r["gate_accepts_as_human"])
            self.assertTrue(r["has_bot_profile"] or r["has_app_id"] or r["has_bot_id"])

    def test_the_bot_cannot_post_files_or_look_up_users(self):
        self.assertFalse(self.res["slack"]["has_files_write"])
        self.assertFalse(self.res["slack"]["has_users_read"])

    def test_plane_comment_is_closed_because_the_only_key_is_a_persons(self):
        p = self.res["plane_comment"]
        self.assertEqual(p["carrier"], "closed")
        self.assertEqual(p["is_allowlisted_person"], "devin")
        self.assertEqual(p["agent_users_with_own_key"], 0)
        self.assertEqual(self.res["carriers"]["plane_comment"], "closed")

    def test_people_json_matches_the_finding(self):
        ok, _ = identity.carrier_status(self.people, "slack_thread")
        self.assertTrue(ok)
        self.assertEqual(self.res["carriers"]["slack_thread"], "open")
        ok, why = identity.carrier_status(self.people, "plane_comment")
        self.assertFalse(ok)
        self.assertIn("closed", why)
        self.assertIn(self.res["slack"]["channel"], self.people["carriers"]["slack_thread"]["channel_ids"])

    def test_the_human_part_is_a_clear_placeholder_or_received(self):
        h = self.res["human_reply"]
        self.assertIn(h["status"], ("pending", "received"))
        if h["status"] == "pending":
            self.assertIn("replies `approve`", h["needed"])
            self.assertIn("Alex and Meagan", h["also_needed"])

    def test_the_file_holds_no_secret(self):
        text = CARRIER.read_text()
        for needle in ("xoxb-", "xoxp-", "plane_api_", "Bearer "):
            self.assertNotIn(needle, text)
        self.assertNotIn("api_key", text.lower().replace("agent_users_with_own_key", ""))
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
PIPELINE.md
__pycache__
badcases.py
cli.py
commit.py
eml.py
evidence.py
package.py
preflight.py
proof.py

exec
/bin/zsh -lc "rg -n -i 'spend|DeepSeek|standing|\\"'$0.40'"' 08-audit/reviews/P04-fixes.md | cut -c1-1150 | head -14
sed -n '90,118p' 03-pipelines/_lib/budget.py
sed -n '183,205p' 03-pipelines/ops/runner.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
5:Tests after the fixes: `bin/engine test --only script` 80 OK, `--only plan` 34 OK. The week was regenerated live (`bin/engine script week --fresh`, Sonnet 5.5, Opus 5.5, Sol, Carbon, Grok, Jev; no DeepSeek spend), then `calendar build`.
13:| B3 | DeepSeek charges carry a hardcoded standing-default as approval (`lanes.py:37`) | PARTIAL | No built-in approval string any more. `deepseek_approval(scope)` asks `gate.spend.gate` for a live person SPEND approval of exactly this vendor, amount, purpose and package; `deepseek_json` refuses without an approval id and caps the batch at the approved amount. Without approval, `run_day` writes the 50 variants with Sonnet and `hooks.json` and the manifest record `generator` (lane, model, why). `lanes.deepseek_request(scope)` makes the request a person registers. | `test_script_lanes.py` (gate tests), `Gates.test_deepseek_without_approval_falls_back_to_sonnet`. Live: all 8 days used Sonnet; `data/spend.jsonl` has no new DeepSeek row. OPEN FOR A PERSON: the 8 earlier DeepSeek rows in `data/spend.jsonl` still carry the standing default; they need a real SPEND approval or a person-approved policy. I cannot self-approve. |
27:`04-agents/roles/{story-miner,planner,idea-judge,scriptwriter,mentor}.md` are v1.1.0 with the new placeholders; `03-pipelines/script/PIPELINE.md` documents batches, the fingerprint cache, the DeepSeek approval and the new gates; `plan/brief.py` finds a later batch's script file.
32:- `lanes.deepseek_request(scope)` and `lanes.deepseek_approval(scope)` for the SPEND approval; `lint.lint_week(week_dir, first_day=, last_day=)`.
    vendors = b.get("vendors", {})
    v = vendors.get(vendor)
    if v is None:
        reasons.append(f"vendor {vendor!r} is not in 02-stack/budget.json: a new vendor is new spend and needs a person's approval")
    else:
        if unit not in v.get("units", []):
            reasons.append(f"vendor {vendor!r} is not budgeted in {unit}")
        if v.get("recurring") and not approved_ref:
            reasons.append(f"{vendor} is recurring spend; approved_ref is required")
    used = 0.0
    if unit == "usd":
        cap = b["caps"]["monthly_metered_usd"]
        if t["month_usd"] + amount > cap:
            reasons.append(f"monthly metered cap ${cap} would be passed ({t['month_usd']} + {amount})")
    elif unit == "credits":
        wcap = b["caps"]["higgsfield_weekly_credits"]
        if t["week_credits"] + amount > wcap:
            reasons.append(f"Higgsfield weekly cap {wcap} credits would be passed ({t['week_credits']} + {amount})")
        pcap = b["caps"].get("higgsfield_package_credits", wcap)
        if not package:
            reasons.append("credit spend needs a `package` id (for example P01) so the package cap can be checked")
        else:
            used = package_credits(package, store)
            if used + amount > pcap:
                reasons.append(f"package {package} cap {pcap} credits would be passed ({used} + {amount})")
    else:
        reasons.append(f"unknown unit {unit!r}")
    if amount > b["caps"].get("single_spend_needs_approval_above_usd", 0) and unit == "usd" and not approved_ref:
        reasons.append("this spend is above the no-approval limit; approved_ref is required")
    while time.monotonic() < end and _group_alive(pgid):
        time.sleep(0.05)


def _run_child(root: Path, job: Job, step: Step, slot: str, log_path: Path, extra_env: dict,
               timeout_s: float | None = None) -> tuple[int, str]:
    """Run one engine step in its own process group. On timeout, and after a normal exit, every process of
    the group is ended and reaped before this returns, so the job lock is never released over live work."""
    argv = [*engine_cmd(root), *_expand(step, slot)]
    env = envsafe.tool_env()
    env.update({"ZS_ENGINE_ROOT": str(root), "ZS_OPS_JOB": job.name, "ZS_OPS_SLOT": slot, **extra_env})
    limit = timeout_s if timeout_s is not None else min(step.timeout_s, job.timeout_s)
    t0 = time.monotonic()
    proc = None
    try:
        proc = subprocess.Popen(argv, cwd=str(root), env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, text=True, errors="replace", start_new_session=True)
        try:
            so, se = proc.communicate(timeout=limit)
            rc = proc.returncode
        except subprocess.TimeoutExpired:
            _terminate_group(proc.pid, proc)
            try:

exec
/bin/zsh -lc "rg -n -i 'right|copy|ship|caption' 03-pipelines/script/PIPELINE.md 03-pipelines/script/*py | rg -i 'rights|caption file' | head -35
rg -n '## Caption' 07-outputs/acceptance-01/week/day-*.md | wc -l
ls -a 07-outputs/acceptance-01/product/capture
rg -n 'verify|call|saniti' 03-pipelines/gate/PIPELINE.md | tail -20" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/script/pipeline.py:29:EVENT_RIGHTS = "Our own build record. Evidence is cited by link or by a named local file; nothing is copied from others."
03-pipelines/script/pipeline.py:30:SCRIPT_RIGHTS = "Our own script, written for the team to film. Facts come from the cited events; no outside text is reproduced."
03-pipelines/script/pipeline.py:253:                "source_url": links[0] if links else corpus.ORIGIN, "rights_note": EVENT_RIGHTS,
03-pipelines/script/pipeline.py:368:                "source_url": ev["links"][0] if ev["links"] else corpus.ORIGIN, "rights_note": EVENT_RIGHTS},
03-pipelines/script/pipeline.py:396:        "rights_note": "Our own line, written by a model from our own idea; the outlier hooks it was shaped on are not copied.",
03-pipelines/script/pipeline.py:690:              "rights_note": SCRIPT_RIGHTS, "data": {"sha256": sha(text, 64), "lint_ok": rep.ok}}
03-pipelines/script/pipeline.py:746:    rights = mf.rights_line(inputs=[corpus.ORIGIN + "/blob/main/meeting/decisions.md", "marketing-engine/data/hooks.jsonl (outlier hooks, structure only)"],
03-pipelines/script/pipeline.py:758:    mb = mf.ManifestBuilder("script", wd, run_id=getattr(ctx.handle, "run_id", ""), rights=rights, models=models_used,
       8
.
..
dom
hyperframes-capture.json
receipts.json
shots
14:    bin/engine gate scan                           # HG1: no publish scope, call, post or approve-write command
18:    bin/engine audit verify [--rehearsal]          # hash chain plus gate cross-checks; names the broken row
40:| 7 audit | `engine audit verify` | `data/audit.jsonl`, `data/approvals.jsonl` | pass, or the first broken row | gate | none |
53:`pytest 08-audit/gate-tests` passes, `bin/engine gate scan` exits 0, `bin/engine audit verify` exits 0.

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
exec
/bin/zsh -lc 'PYTHONPATH=03-pipelines python3 -B -m unittest discover -s 08-audit/gate-tests/b3 -p test_b3_carrier_result.py -q' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
----------------------------------------------------------------------
Ran 8 tests in 0.000s

OK

exec
/bin/zsh -lc "rg -n -i '(graph\\.(facebook|instagram)\\.com|api\\.(twitter|linkedin|x)\\.com|open\\.tiktokapis\\.com|media_publish|youtube/v3/videos|/ugcPosts|instagram_content_publish|w_member_social|video\\.publish|tweet\\.write|pages_manage_posts)' 02-stack 03-pipelines 04-agents 05-brand 06-templates --type py -g '"'!forbidden.json'"' | cut -c1-175 | head -55
rg -n 'subprocess\\.|env=|clean_env|RESEND' 03-pipelines/digest/slack.py
rg -n 'input|rights|ai' 07-outputs/acceptance-01/week/manifest.json | tail -8" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
41:    p = subprocess.run([ZS_SLACK, "inbox", text], capture_output=True, text=True, timeout=60, stdin=subprocess.DEVNULL)
2:  "ai_generated": false,
12:  "inputs": [
57:      "path": "../../../05-brand/claims.md",
58:      "role": "claims",
307:  "rights": {
308:    "ai_disclosure": "Scripts drafted by Claude Sonnet 5.5 and Opus 5.5, hook variants by Claude Sonnet 5.5 (DeepSeek was not approved for this batch), reviewed by GPT-6.1 Sol and Gemini 4 Carbon.",
309:    "inputs": [
310:      "https://github.com/ZeroSum-Solutions/zs-agent-business/blob/main/meeting/decisions.md",

exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 bin/engine.py audit verify
python3 -B -c 'from pathlib import Path;from unittest.mock import patch;import sys,json; sys.path.insert(0,\"03-pipelines\");from _lib.data import Store; s=Store(Path.cwd());p=s.table_path(\"audit\",False); rs=[json.loads(l) for l in p.read_text().splitlines()];print(\"valid\",s.verify_audit_chain());
for n,orig in enumerate(rs):
 altered=[{**r,\"actor\":\"mutated\"} if i==n else r for i,r in enumerate(rs)]; b=b\"\".join((json.dumps(r)+\"\\n\").encode() for r in altered);
 with patch.object(Path,\"read_bytes\",return_value=b):
  ok,msg=s.verify_audit_chain(); print(n+1,not ok and orig[\"id\"] in msg)'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 8ms:
{
  "head_hash": "4ade5f7926822d71f8b959367ed3e20f240d7d17e19217760ae08d2dce892ce1",
  "live": {
    "audit_rows": 7,
    "chain": "chain intact",
    "chain_ok": true,
    "cross_check": []
  },
  "note": "tail truncation (deleting the newest rows) leaves a valid chain: pin the head hash outside the repo (see 04-agents/roles/gatekeeper.md)",
  "ok": true
}
valid (True, 'chain intact')
1 True
2 True
3 True
4 True
5 True
6 True
7 True

exec
/bin/zsh -lc "python3 -B -c 'import subprocess as s,sys;sys.path.insert(0,\"03-pipelines\");from _lib import secrets_scan as sc; paths=[\"01-plan/RUBRIC.md\",\"01-plan/SPEC.md\",\"02-stack\",\"03-pipelines\",\"04-agents\",\"05-brand\",\"06-templates\",\"data\",\"07-outputs/acceptance-01\",\"08-audit/gate-tests\",\"08-audit/reviews\",\"08-audit/judge-runs\",\"08-audit/acceptance-01/blind\",\"08-audit/acceptance-01/openmausbot\",\"08-audit/acceptance-01/decisions.jsonl\",\"08-audit/findings.jsonl\"];objs=s.check_output([\"git\",\"rev-list\",\"--all\",\"--objects\",\"--\",*paths],text=True).splitlines(); blobs=0; hits=[];
for row in objs:
 h=row.split()[0];
 if s.check_output([\"git\",\"cat-file\",\"-t\",h],text=True).strip()"'!="blob":continue
 blobs+=1;hits.extend((row,hit.kind) for hit in sc.scan_text(s.check_output(["git","cat-file","blob",h]).decode("utf8",errors="replace")))
print("evidence history blobs",blobs,"hits",hits)'"'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
evidence history blobs 2 hits []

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
exec
/bin/zsh -lc "sed -n '411,493p' 03-pipelines/cut/seeded.py
ls -lT 07-outputs/acceptance-01/day01/{approval-demo.json,v1/final-9x16.mp4,v2/final-9x16.mp4,v1/caption-ig.txt,v1/cover.png}
head -32 03-pipelines/cut/seeded.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "sed -n '92,168p' 08-audit/gate-tests/b3/test_b3_identity.py
sed -n '108,164p' 08-audit/gate-tests/b2/test_b2_digest_binding.py
rg -n -e 'deepseek' -e 'spend' 03-pipelines/_lib/builtin_cli.py | head -26" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
        dest = "instagram:rehearsal-account"

        def reg_and_approve(env: dict, k: int, approve: bool) -> str:
            d = E.digest(env)
            ledger.register(store, env, rehearsal=True)
            if approve:
                card_ts = f"{(now - timedelta(minutes=30)).timestamp():.0f}.{k:06d}"
                ledger.record_card(store, d, carrier="slack_thread", channel=CHANNEL, ts=card_ts, rehearsal=True)
                msg = {"type": "message", "user": DEVIN, "text": f"approve {E.short(d)}",
                       "ts": f"{(now - timedelta(minutes=10)).timestamp():.0f}.{k + 7:06d}", "thread_ts": card_ts}
                r = ledger.record_decision(store, people, carrier="slack_thread", message=msg, channel=CHANNEL, thread_ts=card_ts,
                                           rehearsal=True, now=now)
                if r["status"] != "recorded":
                    raise cm.CutError(f"rehearsal approval not recorded: {r}")
            return d

        def auth(env: dict) -> dict:
            dec = core.authorize(store, env, destination=dest, now=now, rehearsal=True, people=people)
            return {"allowed": dec.allowed, "reasons": dec.reasons, "changed": dec.changed}

        env1 = E.build(_request(v1, 1, now, int(day)), action="handoff")
        env2 = E.build(_request(v2, 2, now, int(day)), action="handoff")
        def tick(pack: Path) -> dict:
            r = verify_tick(pack / "final-9x16.mp4", store, people, rehearsal=True)
            return {"tick_ok": r["ok"], "tick_reasons": r["reasons"][:2], "tick_approver": r["approver"]}

        ticks = [{"step": "before anything is registered", **tick(v1)}]
        d1 = reg_and_approve(env1, 1, True)
        ticks.append({"step": "v1 registered, card posted, person replied", **tick(v1)})
        ticks.append({"step": "v2 final video: nothing registered for its bytes", **tick(v2)})
        steps = [{"step": "v1 registered and approved by a person (rehearsal Slack reply)", "short": E.short(d1), **auth(env1)}]
        steps.append({"step": "v2 presented before it is registered: refused, approvals bind to exact bytes", "short": E.short(E.digest(env2)), **auth(env2)})
        d2 = reg_and_approve(env2, 2, False)
        steps.append({"step": "v2 registered, nobody has approved it yet", "short": E.short(d2), **auth(env2)})
        steps.append({"step": "v1's old approval used again after v2 exists", "short": E.short(d1), **auth(env1)})
        ticks.append({"step": "v2 registered, nobody replied; and v1 is now superseded", "v1": tick(v1), "v2": tick(v2)})
        reg_and_approve(env2, 2, True)
        ticks.append({"step": "v2 replied", "v1": tick(v1), "v2": tick(v2)})
        steps.append({"step": "v2 approved by its own reply", "short": E.short(d2), **auth(env2)})
        steps.append({"step": "v1 is still refused (replaced by v2)", "short": E.short(d1), **auth(env1)})
        changed = E.changed_fields(env1, env2)
    tick_ok = (not ticks[0]["tick_ok"] and ticks[1]["tick_ok"] and not ticks[2]["tick_ok"] and not ticks[3]["v1"]["tick_ok"]
               and not ticks[3]["v2"]["tick_ok"] and ticks[4]["v2"]["tick_ok"] and not ticks[4]["v1"]["tick_ok"])
    fails = (not steps[1]["allowed"]) and (not steps[2]["allowed"]) and (not steps[3]["allowed"]) and (not steps[5]["allowed"])
    doc = {"schema": "approval-demo-v1", "day": int(day), "store": "throwaway rehearsal store (a temp folder, deleted after the run); nothing live is touched",
           "v1_digest": d1, "v2_digest": d2, "digests_differ": d1 != d2, "changed_fields": changed,
           "v1_approval_allows_v1": steps[0]["allowed"], "v1_approval_fails_on_v2": bool(fails and steps[0]["allowed"] and d1 != d2 and steps[4]["allowed"]),
           "steps": steps, "tick_steps": ticks, "tick_follows_ledger_only": tick_ok,
           "note": "A live approval is a person's reply on the Slack card (HUMAN). This demo uses a Slack-shaped message with the "
                                   "rehearsal ledger so the same gate code decides."}
    atomic.atomic_write_json(cm.day_out_dir(day, root) / "approval-demo.json", doc)
    return doc
-rw-------@ 1 zero-suminc.  staff      5171 Nov 19 07:18:32 2026 07-outputs/acceptance-01/day01/approval-demo.json
-rw-------@ 1 zero-suminc.  staff       195 Nov 19 07:11:19 2026 07-outputs/acceptance-01/day01/v1/caption-ig.txt
-rw-r--r--@ 1 zero-suminc.  staff    780875 Nov 19 07:11:19 2026 07-outputs/acceptance-01/day01/v1/cover.png
-rw-r--r--@ 1 zero-suminc.  staff  25266885 Nov 19 07:10:44 2026 07-outputs/acceptance-01/day01/v1/final-9x16.mp4
-rw-r--r--@ 1 zero-suminc.  staff  25364143 Nov 19 07:12:48 2026 07-outputs/acceptance-01/day01/v2/final-9x16.mp4
"""Proof that the gates catch what they exist to catch (P06 done_when, rubric D6 and D8).

    run_all()         four seeded faults, each run through the real check: a lost negation in the audio, a spoken negation
                      in the take (through build_edl), a planted secret frame, a planted product name. Each has a control (the clean input must pass) so a check that fails
                      everything cannot pass this test.
    recovery_test()   a render is killed mid-job (SIGKILL to its own process group), then replayed: one canonical
                      final file, no partials, a clean decode.
    approval_demo()   in a throwaway rehearsal store: an approval of v1 does not carry to v2, and the privacy tick
                      (qc.tick.verify_tick) follows the ledger only.

Everything here reads the finished pack and writes only under `assets/renders/day-NN/seeded|recovery` and
`07-outputs/acceptance-01/dayNN/` (the JSON records). Nothing posts, sends or spends; the Jev image check is the
same call the production scan makes.
"""
from __future__ import annotations

import json
import os
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

from _lib import atomic
from _lib.hashing import sha256_file
from _lib.paths import engine_root

from . import common as cm

 succeeded in 0ms:
    def test_typed_name_is_not_an_approval(self):
        for text in ("approved - Devin", "Devin approves", "LGTM", "approve", f"I approve {self.sh} for Devin",
                     f"approve {self.sh} and also ship it", f"approve {self.sh[:8]}", "approve " + "z" * 12):
            with self.subTest(text=text):
                r = self.decide(self.card, self.reply(self.card, text))
                self.assertEqual(r["status"], "ignored", text)
        self.assertEqual(ledger.approval_rows(self.store, True), [])
        self.assertFalse(self.authorize(self.envelope).allowed)

    def test_grammar_accepts_case_and_trailing_emoji_shortcode(self):
        self.assertEqual(identity.parse_decision(f"APPROVE {self.sh.upper()}"), ("approve", self.sh))
        self.assertEqual(identity.parse_decision(f"approve {self.sh} :+1:"), ("approve", self.sh))
        self.assertIsNone(identity.parse_decision(f"approve {self.sh} please"))
        self.assertIsNone(identity.parse_decision(None))

    def test_plane_comment_carrier_is_closed(self):
        r = ledger.record_decision(self.store, self.load_people(), carrier="plane_comment",
                                   message={"actor": "aa372721-35cc-4d16-b1d9-10544c1b8b50", "created_by": "aa372721-35cc-4d16-b1d9-10544c1b8b50",
                                            "text": f"approve {self.sh}", "comment_html": f"approve {self.sh}",
                                            "ts": "9999999999.000001"},
                                   channel=None, thread_ts=None, rehearsal=True, now=self.t0)
        self.assertNotEqual(r["status"], "recorded")
        self.assertFalse(self.authorize(self.envelope).allowed)
        ok, why = identity.carrier_status(self.load_people(), "plane_comment")
        self.assertFalse(ok)
        self.assertIn("closed", why)

    def test_journal_file_screenshot_and_email_are_not_carriers(self):
        people = self.load_people()
        for carrier in ("journal", "screenshot", "email", "file", "chat", "typed_name"):
            with self.subTest(carrier=carrier):
                ok, why = identity.carrier_status(people, carrier)
                self.assertFalse(ok)
                self.assertIn("not an approval carrier", why)
                r = ledger.record_decision(self.store, people, carrier=carrier,
                                           message={"user": DEVIN, "text": f"approve {self.sh}", "ts": "9999999999.1"},
                                           channel=CHANNEL, thread_ts=self.card, rehearsal=True, now=self.t0)
                self.assertEqual(r["status"], "refused")
        self.assertEqual(ledger.approval_rows(self.store, True), [])

    def test_wrong_thread_wrong_channel_and_early_reply_are_refused(self):
        other_thread = self.reply(self.card, f"approve {self.sh}", thread_ts="1700000000.000009")
        r = self.decide(self.card, other_thread, thread_ts="1700000000.000009")
        self.assertEqual(r["status"], "refused")
        self.assertIn("not in the thread", r["reason"])
        r = self.decide(self.card, self.reply(self.card, f"approve {self.sh}"), channel="C_OTHER")
        self.assertEqual(r["status"], "refused")
        early = self.reply(self.card, f"approve {self.sh}", at=self.t0 - timedelta(hours=2))
        r = self.decide(self.card, early)
        self.assertEqual(r["status"], "refused")
        self.assertIn("not later than the review card", r["reason"])
        self.assertEqual(ledger.approval_rows(self.store, True), [])

    def test_reply_dated_in_the_future_is_refused(self):
        r = self.decide(self.card, self.reply(self.card, f"approve {self.sh}", at=self.t0 + timedelta(hours=3)))
        self.assertEqual(r["status"], "refused")
        self.assertIn("future", r["reason"])

    def test_no_card_means_no_approval(self):
        env = self.env(self.request(target_ref="no-card-target"))
        self.register(env, card=False)
        sh = E.short(E.digest(env))
        r = self.decide(self.card, self.reply(self.card, f"approve {sh}"))
        self.assertEqual(r["status"], "refused")
        self.assertIn("no review card", r["reason"])

    def test_the_same_message_is_recorded_once(self):
        m = self.reply(self.card, f"approve {self.sh}")
        a = self.decide(self.card, m)
        b = self.decide(self.card, m)
        self.assertEqual(a["status"], "recorded")
        self.assertEqual(a["approval_id"], b["approval_id"])
        self.assertEqual(len(ledger.approval_rows(self.store, True)), 1)


class RolesAndAllowlist(GateCase):
    def test_alex_may_approve_a_post(self):
        self.assertFalse(res["decision"]["allowed"])

    def test_changed_recipient_voids_a_send_approval(self):
        req = self.send_request()
        env, _c, _s = self.approved(req, "send")
        self.assertTrue(self.authorize(env).allowed)
        new = self.send_request(recipients=["ref:warm-1", "ref:warm-2", "ref:warm-3"])
        res = self.run_action(new, "send", execute=True)
        self.assertFalse(res["decision"]["allowed"])
        self.assertIn("recipients[2]", " ".join(res["decision"]["reasons"]))
        self.assertEqual(self.writes("send"), 0)

    def test_fewer_recipients_also_voids(self):
        req = self.send_request()
        self.approved(req, "send")
        res = self.run_action(self.send_request(recipients=["ref:warm-1"]), "send", execute=True)
        self.assertFalse(res["decision"]["allowed"])
        self.assertEqual(self.writes("send"), 0)

    def test_commitment_change_voids_a_send_approval(self):
        req = self.send_request()
        self.approved(req, "send")
        res = self.run_action(self.send_request(payload={"commitment": "Reply to get a free audit"}), "send", execute=True)
        self.assertFalse(res["decision"]["allowed"])


class VersionTwo(GateCase):
    def test_registering_v2_voids_the_v1_approval(self):
        env1, _c1, _s1 = self.approved()
        self.assertTrue(self.authorize(env1).allowed)
        req2 = self.request(payload={"caption": "Day 1: v2 caption"})
        env2 = self.env(req2)
        self.register(env2)
        d = self.authorize(env1)
        self.assertFalse(d.allowed)
        text = " ".join(d.reasons)
        self.assertIn("old version", text)
        self.assertIn("payload.caption", text)
        statuses = {r["status"] for r in ledger.approvals_for_digest(self.store, E.digest(env1), True)}
        self.assertEqual(statuses, {"void"})

    def test_v1_approval_does_not_authorize_v2(self):
        env1, _c1, _s1 = self.approved()
        env2 = self.env(self.request(payload={"caption": "v2"}))
        self.register(env2)
        d = self.authorize(env2)
        self.assertFalse(d.allowed)
        self.assertIn("no person has approved", " ".join(d.reasons))
        res = self.run_action(self.request(payload={"caption": "v2"}), execute=True)
        self.assertFalse(res["decision"]["allowed"])
        self.assertEqual(self.writes("handoff"), 0)

    def test_v1_short_in_the_v2_thread_is_refused(self):
        env1, card1, sh1 = self.approved()
        env2 = self.env(self.request(payload={"caption": "v2"}))
        card2 = self.register(env2)
        r = self.decide(card2, self.reply(card2, f"approve {sh1}"))
339:    p = add("budget", "spend caps and ledger (02-stack/budget.json, data/spend.jsonl)")
342:    k = s.add_parser("check", help="would this spend be allowed? exit 1 when not")

exec
/bin/zsh -lc "sed -n '1,95p' 03-pipelines/gate/ledger.py
sed -n '45,68p;90,108p' 03-pipelines/_lib/data.py
rg -n -i 'postable|shipped assets|scripts' 01-plan/RUBRIC.md | head -13 | cut -c1-325" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
"""Requests, decisions and the audit chain (SPEC 4.2 rules 3, 5, 6).

Storage is the engine's own JSONL tables: `approvals` for decisions and `audit` (the hash chain) for
everything else. A request is registered as an `audit` row (`request.registered`) that holds the full
envelope, so the audit chain is also the registry of what people were asked to approve.

Approval rows are append-only. A change of state (consumed, revoked, void) appends a superseding row, so
the first valid use wins: `consume` runs under the store's one writer lock and writes with an idempotency
key, so two processes cannot both consume one approval.

Audit action names written here
  request.registered, request.superseded, card.posted,
  approval.recorded, approval.refused, approval.revoked, approval.voided, approval.consumed,
  gate.decision, handoff.started, handoff.receipt, send.started, send.receipt,
  spend.started, spend.receipt
"""
from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import Any

from _lib.data import Store, utc_now
from _lib.hashing import sha256_bytes

from . import envelope as env_mod
from . import identity

RIGHTS_NOTE = "gate record; no third-party material"
INTERNAL = "internal:gate"


def _ts(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def now_utc() -> datetime:
    return datetime.now(timezone.utc)


# ---- audit -------------------------------------------------------------------------------------
def audit(store: Store, action: str, actor: str, subject: str | None, detail: dict | None = None, *,
          rehearsal: bool = False, key: str | None = None) -> dict:
    row = {"action": action, "actor": actor, "subject": subject, "detail": detail or {}}
    return store.append("audit", row, rehearsal=rehearsal, idempotency_key=key).row


def audit_rows(store: Store, rehearsal: bool, action: str | None = None) -> list[dict]:
    rows = store.read("audit", rehearsal=rehearsal)
    return [r for r in rows if action is None or r["action"] == action]


# ---- registry ----------------------------------------------------------------------------------
def latest_registration(store: Store, target_ref: str, rehearsal: bool) -> dict | None:
    last = None
    for r in audit_rows(store, rehearsal, "request.registered"):
        if r["detail"].get("target_ref") == target_ref:
            last = r
    return last


def registration_for_digest(store: Store, digest: str, rehearsal: bool) -> dict | None:
    hit = None
    for r in audit_rows(store, rehearsal, "request.registered"):
        if r["detail"].get("digest") == digest:
            hit = r
    return hit


def open_requests_by_prefix(store: Store, prefix: str, rehearsal: bool) -> list[dict]:
    """Registrations whose digest starts with the prefix, one per digest."""
    seen: dict[str, dict] = {}
    for r in audit_rows(store, rehearsal, "request.registered"):
        d = r["detail"]["digest"]
        if d.startswith(prefix):
            seen[d] = r
    return list(seen.values())


def card_for(store: Store, digest: str, rehearsal: bool) -> dict | None:
    card = None
    for r in audit_rows(store, rehearsal, "card.posted"):
        if r["detail"].get("digest") == digest:
            card = r["detail"]
    return card


def register(store: Store, envelope: dict, *, actor: str = "gate", rehearsal: bool = False) -> tuple[dict, bool]:
    """Record that people are asked to approve this envelope. Returns (registration row, newly written).

    A different digest for the same target supersedes the old one: outstanding approvals of the old
    digest are voided in the same step (SPEC 4.2: a changed byte expires outstanding decisions)."""
    d = env_mod.digest(envelope)
    with store.writer_lock():
        prev = latest_registration(store, envelope["target_ref"], rehearsal)
        if prev is not None and prev["detail"]["digest"] == d:
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")


def new_id(prefix: str, idem: str | None = None, table: str = "", rehearsal: bool = False) -> str:
    """Row id. A key-derived id is namespaced by table and by store (live or rehearsal), so the same key
    written to both stores gives two different ids."""
    if idem is not None:
        ns = table + (":rehearsal" if rehearsal else "")
        return f"{prefix}_{sha256_bytes((ns + ':' + idem).encode())[:20]}"
    return f"{prefix}_{time.time_ns():x}{secrets.token_hex(3)}"


@dataclass
class AppendResult:
    row: dict
    written: bool            # False when an idempotency key already existed
    repaired: str | None = None   # "quarantined" | "newline_added" when a torn tail was handled


@dataclass
class ScanReport:
    table: str
    path: str
    rows: int
        self.root = Path(root).resolve() if root else paths.engine_root()
        self.dir = paths.data_dir(self.root)
        self.rehearsal_dir = self.dir / "_rehearsal"
        self.quarantine_dir = self.dir / "_quarantine"
        self.lock_path = self.dir / ".writer.lock"
        self._indexes: dict[str, _Index] = {}
        self._lock_depth = 0
        self._lock_fd: int | None = None

    # ---- paths ----------------------------------------------------------------------------
    def table_path(self, table: str, rehearsal: bool = False) -> Path:
        if table not in schema.TABLES:
            raise KeyError(f"unknown table {table!r}")
        return (self.rehearsal_dir if rehearsal else self.dir) / f"{table}.jsonl"

    def ensure_files(self) -> None:
        """Create an empty JSONL file for every table (live) and the rehearsal folder."""
        self.dir.mkdir(parents=True, exist_ok=True)
        self.rehearsal_dir.mkdir(parents=True, exist_ok=True)
60:| C2 | 4 | Eight scripts (Day 1 on 2026-11-23 to Day 8 on 2026-11-30), at least four pillars, each tied to a real event with a source link or human note. All pass `engine script lint` (hook 7 words or fewer, spoken hook 2 s or less, word count in range, real-question or stakes ending, no begging line, rules 2 to 7, `## S
75:| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a pl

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
exec
/bin/zsh -lc "python3 -B -c 'import json;from pathlib import Path; r=Path(\"07-outputs/acceptance-01\"); j=json.loads((r/\"product/jev.json\").read_text());s=json.loads((r/\"stills/jev.json\").read_text()); print(\"product\",j.get(\"note\"),j[\"total\"], list(j[\"versions\"])); print(\"stills\",s.get(\"note\")); print(\"email duplicate\", [(t[\"id\"],t[\"title\"],t[\"observed\"].get(\"gate_reasons\"),t[\"sink_writes_total\"]) for t in json.loads((r/\"email/send-proof.json\").read_text())[\"scenarios\"] if t[\"id\"] in (\"S4a\",\"S4b\")])'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
product Frames sent to Jev are resized PNGs without metadata (jev-frames/). Probabilities are Jev's own. Each call's prompt carries the image digest; `validate` recomputes everything from the shipped files and requires the calls in data/runs.jsonl. 24 ['v1', 'v2']
stills Readback = multiple choice among near-miss titles. Variants under 280 px are enlarged 2x (bicubic) before sending because Jev rejects smaller images.
email duplicate [('S4a', 'one valid approval, execute', [], 1), ('S4b', 'the same approval again', None, 1)]

exec
/bin/zsh -lc "python3 -B -c 'import sys,json,copy,hashlib;from pathlib import Path;from datetime import datetime,timedelta,timezone;sys.path.insert(0,\"03-pipelines\");from cut.seeded import _request;from gate import envelope as E;root=Path(\"07-outputs/acceptance-01/day01\");p=root/\"approval-demo.json\"; demo=json.loads(p.read_text());t=datetime.fromtimestamp(int(p.stat().st_mtime),timezone.utc); envs=[E.build(_request(root/f\"v{i}\",i,t,1),action=\"handoff\") for i in (1,2)];
for dt in range(-12,2):
 now=t+timedelta(seconds=dt); win={k:x.isoformat(timespec=\"seconds\").replace(\"+00:00\",\"Z\") for k,x in ((\"not_before\",now-timedelta(hours=1)),(\"not_after\",now+timedelta(hours=48)))}; ds=[E.digest(dict(e,window=win)) for e in envs];
 if all(ds[i]==demo[f\"v{i+1}_digest\"] for i in (0,1)):print(\"matched both raw packs\",dt,[E.short(d) for d in ds]); break
print(\"demo steps\",[s[\"allowed\"] for s in demo[\"steps\"]]);'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
matched both raw packs 0 ['f324423a61f5', '0d633b996482']
demo steps [True, False, False, False, True, False]

exec
/bin/zsh -lc 'PYTHONPATH=03-pipelines:08-audit/gate-tests/b1 python3 -B -m unittest -q test_b1_no_publish.RealTree.test_scan_of_the_real_engine_is_clean test_b1_no_publish.RunnerEnvironment.test_clean_env_strips_every_listed_credential' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 290ms:
======================================================================
FAIL: test_scan_of_the_real_engine_is_clean (test_b1_no_publish.RealTree.test_scan_of_the_real_engine_is_clean)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/08-audit/gate-tests/b1/test_b1_no_publish.py", line 58, in test_scan_of_the_real_engine_is_clean
    self.assertEqual(rep["hits"], [], rep["hits"])
AssertionError: Lists differ: [{'kind': 'cli', 'command': 'engine digest[395 chars]ll'}] != []

First list contains 4 additional elements.
First extra element 0:
{'kind': 'cli', 'command': 'engine digest post', 'why': 'a post or publish command'}

+ []
- [{'command': 'engine digest post',
-   'kind': 'cli',
-   'why': 'a post or publish command'},
-  {'file': '02-stack/openmausbot/tests/test_pilot.py',
-   'kind': 'code',
-   'line': 190,
-   'rule': 'call.smtp',
-   'why': 'mail send call'},
-  {'file': '03-pipelines/digest/cli.py',
-   'kind': 'code',
-   'line': 25,
-   'rule': 'cmd.post',
-   'why': 'a post command'},
-  {'file': '03-pipelines/qc/checks.py',
-   'kind': 'code',
-   'line': 610,
-   'rule': 'call.smtp',
-   'why': 'mail send call'}] : [{'kind': 'cli', 'command': 'engine digest post', 'why': 'a post or publish command'}, {'kind': 'code', 'file': '02-stack/openmausbot/tests/test_pilot.py', 'line': 190, 'rule': 'call.smtp', 'why': 'mail send call'}, {'kind': 'code', 'file': '03-pipelines/digest/cli.py', 'line': 25, 'rule': 'cmd.post', 'why': 'a post command'}, {'kind': 'code', 'file': '03-pipelines/qc/checks.py', 'line': 610, 'rule': 'call.smtp', 'why': 'mail send call'}]

----------------------------------------------------------------------
Ran 2 tests in 0.316s

FAILED (failures=1)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import subprocess as s,sys;from pathlib import Path
for args in [[\"post\"],[\"approve\",\"write\"]]:
 r=s.run([sys.executable,\"-B\",\"bin/engine.py\",*args],capture_output=True,text=True); print(args,r.returncode,\"invalid choice\" in r.stderr)'
rg -n 'if.*ACT|external|SPEND' 03-pipelines/gate/PIPELINE.md | tail -3" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 -B -c 'import sys,json,hashlib,copy; from datetime import datetime,timedelta,timezone;from pathlib import Path;from unittest.mock import patch;from contextlib import nullcontext;sys.path.insert(0,\"03-pipelines\");from gate import envelope as E,identity,core,ledger;from cut.seeded import _request;from _lib.data import Store
root=Path(\"07-outputs/acceptance-01/day01\"); now=datetime.fromtimestamp(int((root/\"approval-demo.json\").stat().st_mtime),timezone.utc); s=Store(Path.cwd()); people=identity.load(); req=_request(root/\"v1\",1,now,1);req[\"window\"][\"not_after\"]=(now+timedelta(days=6)).isoformat(); e=E.build(req,action=\"handoff\"); d=E.digest(e); ch=people[\"carriers\"][\"slack_thread\"][\"channel_ids\"][0]; exp=(now+timedelta(hours=identity.ttl_hours(people))).isoformat();ts=str(int(now.timestamp())); card={\"channel\":ch,\"carrier\":\"slack_thread\",\"ts\":str(int(now.timestamp())-30)};record={\"id\":\"example\",\"digest\":d,\"status\":\"active\",\"decision\":\"approve\",\"gate\":e[\"gate\"],\"target_ref\":e[\"target_ref\"],\"destination\":e[\"destination\"],\"carrier\":\"slack_thread\",\"approver\":\"devin\",\"approved_at\":now.isoformat(),\"expires_at\":exp}; logs=[{\"id\":\"1\",\"action\":\"request.registered\",\"detail\":{\"digest\":d,\"short\":d[:12],\"target_ref\":e[\"target_ref\"],\"envelope\":e}},{\"id\":\"2\",\"action\":\"card.posted\",\"detail\":{**card,\"digest\":d}},{\"id\":\"3\",\"action\":\"approval.recorded\",\"actor\":\"devin\",\"detail\":{\"approval_id\":\"example\",\"verb\":\"approve\",\"expires_at\":exp,\"digest\":d,\"evidence\":{\"channel\":ch,\"thread_ts\":card[\"ts\"],\"ts\":ts}}}]; rs={\"approvals\":[record],\"audit\":logs}
def dec(en,tm=now,dest=None):
 return core.authorize(s,en,destination=dest or e[\"destination\"],now=tm,rehearsal=True,people=people)
with patch.object(s,\"read\",side_effect=lambda table,**k:rs[table]),patch.object(s,\"writer_lock\",side_effect=nullcontext),patch.object(ledger,\"audit\"):
 print(\"positive control\",dec(e).allowed)
 fields={};raw=bytearray((root/\"v1/final-9x16.mp4\").read_bytes()); old=hashlib.sha256(raw).hexdigest();raw[0]"'^=1; new=hashlib.sha256(raw).hexdigest()
 for name in ("media","caption","crop","account","ai_label","music_label","url","recipients","window"):
  other=copy.deepcopy(e)
  if name=="media": next(f for f in other["files"] if f["sha256"]==old)["sha256"]=new
  elif name in ("caption","ai_label","music_label","crop","url"):other["payload"][name]="changed"
  elif name=="window":other["window"]["not_after"]=(now+timedelta(days=5)).isoformat()
  elif name=="recipients":other[name]=["ref:other"]
  else:other[name]+="x"
  result=dec(other);fields[name]=(not result.allowed and result.digest!=d)
 print("voids",fields)
 print("71h",dec(e,now+timedelta(hours=71)).allowed,"73h",dec(e,now+timedelta(hours=73)).allowed,"wrong destination",dec(e,dest="other").allowed)
 print("direct lifecycle",[(status,core._evaluate(s,people,e,d,{**record,"status":status},now=now,destination=e["destination"],rehearsal=True)) for status in ("consumed","revoked")])
 print("identity", {k:identity.carrier_status(people,k)[0] for k in ("screenshot","journal","typed_name","plane_comment")},identity.classify_slack(people,{"user":people["bots"]["slack_user_ids"][0],"bot_id":people["bots"]["slack_bot_ids"][0]}).ok)'"'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
positive control True
voids {'media': True, 'caption': True, 'crop': True, 'account': True, 'ai_label': True, 'music_label': True, 'url': True, 'recipients': True, 'window': True}
71h True 73h False wrong destination False
direct lifecycle [('consumed', ['approval example is consumed']), ('revoked', ['approval example is revoked'])]
identity {'screenshot': False, 'journal': False, 'typed_name': False, 'plane_comment': False} False

 succeeded in 7ms:
['post'] 2 True
['approve', 'write'] 2 True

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
exec
/bin/zsh -lc "rg -n 'secret|credential|kHG|privacy' 07-outputs/acceptance-01/product/{scenes.json,claims.md,manifest.json} 07-outputs/acceptance-01/stills/{audit.json,build-qc.json} | cut -c1-240 | head -15
rg -n 'tags|secret|prob|options|ask' 03-pipelines/product/jevcheck.py | head -26
rg -n 'secret|prob|options|ask' 03-pipelines/stills/jevcheck.py | head -22" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
6:the true state for BOTH images, with a clear margin and a valid probability distribution. In each (version, format) the film's picks must
51:def question(key: str, options: dict[str, str]) -> dict:
55:                             "the options describe different screens of the same product." % key),
56:            "criteria": dict(options)}
60:    """(labels {opt: description}, label_of {state: opt}, state_of {opt: state}); one stable label per state, the same options in every question."""
61:    options, _ = jevlib.shuffled_options(DESCRIPTIONS["inbox-list"], [v for k, v in DESCRIPTIONS.items() if k != "inbox-list"], seed=SEED)
62:    labels = {f"opt{n + 1}": d for n, d in enumerate(options.values())}
73:    """The hash `jevlib.ask` logs for a call: sha256 of json.dumps({state, questions})."""
137:    answers: dict[tuple[str, str], dict] = {}     # (who, image sha) -> the answer: an identical image is asked once
154:                    doc = jevlib.ask({"img": ref}, {"q": question("img", labels)}, {ref: png}, step=f"fidelity-{who}", handle=h, runner=runner)
155:                    label, prob, probs = jevlib.choice_of(doc["answers"]["q"], labels)
156:                    answers[key] = {"label": label, "prob": prob, "probs": probs, "ref": ref, "bad": jevlib.distribution_problems(probs, labels, label)}
159:                row[f"{who}_prob"] = round(a["prob"], 4)
160:                row[f"{who}_probabilities"] = {state_of[k]: round(v, 4) for k, v in a["probs"].items()}
162:                row[f"{who}_ok"] = a["label"] == label_of[st] and a["prob"] >= MIN_PROB and not a["bad"]
164:                    row[f"{who}_problems"] = a["bad"]
177:    ev = {"schema": SCHEMA, "judge": "TypeSafe Jev (jev-latest) via jev-decide", "min_probability": MIN_PROB,
179:          "labels": labels, "options": {state: DESCRIPTIONS[state] for state in DESCRIPTIONS}, "versions": versions,
216:    probs: list[str] = []
218:        probs.append("the option labels differ from the registered descriptions")
222:            probs.append("jev.json was made against other capture receipts than the current ones")
226:        return probs + [f"cannot read the shipped records: {exc}"]
230:        probs.append(f"jev.json covers versions {sorted(vers)}; the delivered versions are {expected_versions}")
236:                probs.append(f"{version}/{a}: the film changed since Jev judged it")
238:            probs.append(f"{version}: scenes.json changed since Jev judged it")
242:            probs.append(f"{version}: duplicate pairs")
5:is the top choice with probability of at least 0.6. A negative control asks the same question about the
42:def readback_options(cover: dict, name: str, png_sha: str) -> tuple[dict[str, str], str]:
45:    return jevlib.shuffled_options(cover["title"], cover["distractors"], seed=f"{name}:{png_sha}")
48:def event_options(cover: dict, name: str) -> tuple[dict[str, str], str]:
49:    return jevlib.shuffled_options(cover["event"], cover["event_distractors"], seed=f"event:{name}")
68:def title_question(state_key: str, options: dict[str, str], *, control: bool = False) -> dict:
69:    crit = dict(options)
70:    crit[UNREADABLE] = ("None of the other options is the exact title printed on the image." if control
79:def event_question(state_key: str, options: dict[str, str]) -> dict:
80:    crit = dict(options)
95:def evaluate_readback(answer: dict, options: dict[str, str], true_label: str) -> dict:
96:    labels = {**options, UNREADABLE: UNREADABLE_TEXT}
97:    label, prob, probs = jevlib.choice_of(answer, labels)
98:    read = options.get(label, UNREADABLE)
99:    bad = jevlib.distribution_problems(probs, labels, label)
100:    return {"passed": label == true_label and prob >= MIN_PROB and not bad, "read": read, "choice": label,
101:            "probability": round(prob, 4), "probabilities": {k: round(v, 4) for k, v in probs.items()},
102:            **({"problems": bad} if bad else {})}
112:    evidence: dict = {"schema": "stills-jev-v1", "judge": "TypeSafe Jev (jev-latest) via jev-decide", "min_probability": MIN_PROB,
125:            options, true_label = readback_options(c, name, audit["files"][name]["sha256"])
132:                questions[key] = title_question(key, options)
133:                meta[key] = (name, v, options, true_label, small, sent, size, ref)

exec
/bin/zsh -lc "rg --files --hidden 07-outputs/acceptance-01/week | sort | head -84
jq '{output:[.outputs[].role]|unique,scope:.rights.scope}' 07-outputs/acceptance-01/week/manifest.json
rg '\"caption\"|## Caption' 07-outputs/acceptance-01/week/scripts.json 07-outputs/acceptance-01/week/batch.md 07-outputs/acceptance-01/week/day-02.md | cut -c1-160 | head -16" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
07-outputs/acceptance-01/week/_work/calendar-themes.json
07-outputs/acceptance-01/week/_work/day-01/critique.json
07-outputs/acceptance-01/week/_work/day-01/critique.json.fp
07-outputs/acceptance-01/week/_work/day-01/draft.json
07-outputs/acceptance-01/week/_work/day-01/draft.json.fp
07-outputs/acceptance-01/week/_work/day-01/hooks.json
07-outputs/acceptance-01/week/_work/day-01/hooks.json.fp
07-outputs/acceptance-01/week/_work/day-01/variants.json
07-outputs/acceptance-01/week/_work/day-01/variants.json.fp
07-outputs/acceptance-01/week/_work/day-02/critique.json
07-outputs/acceptance-01/week/_work/day-02/critique.json.fp
07-outputs/acceptance-01/week/_work/day-02/draft.json
07-outputs/acceptance-01/week/_work/day-02/draft.json.fp
07-outputs/acceptance-01/week/_work/day-02/hooks.json
07-outputs/acceptance-01/week/_work/day-02/hooks.json.fp
07-outputs/acceptance-01/week/_work/day-02/variants.json
07-outputs/acceptance-01/week/_work/day-02/variants.json.fp
07-outputs/acceptance-01/week/_work/day-03/critique.json
07-outputs/acceptance-01/week/_work/day-03/critique.json.fp
07-outputs/acceptance-01/week/_work/day-03/draft.json
07-outputs/acceptance-01/week/_work/day-03/draft.json.fp
07-outputs/acceptance-01/week/_work/day-03/hooks.json
07-outputs/acceptance-01/week/_work/day-03/hooks.json.fp
07-outputs/acceptance-01/week/_work/day-03/variants.json
07-outputs/acceptance-01/week/_work/day-03/variants.json.fp
07-outputs/acceptance-01/week/_work/day-04/critique.json
07-outputs/acceptance-01/week/_work/day-04/critique.json.fp
07-outputs/acceptance-01/week/_work/day-04/draft.json
07-outputs/acceptance-01/week/_work/day-04/draft.json.fp
07-outputs/acceptance-01/week/_work/day-04/hooks.json
07-outputs/acceptance-01/week/_work/day-04/hooks.json.fp
07-outputs/acceptance-01/week/_work/day-04/variants.json
07-outputs/acceptance-01/week/_work/day-04/variants.json.fp
07-outputs/acceptance-01/week/_work/day-05/critique.json
07-outputs/acceptance-01/week/_work/day-05/critique.json.fp
07-outputs/acceptance-01/week/_work/day-05/draft.json
07-outputs/acceptance-01/week/_work/day-05/draft.json.fp
07-outputs/acceptance-01/week/_work/day-05/hooks.json
07-outputs/acceptance-01/week/_work/day-05/hooks.json.fp
07-outputs/acceptance-01/week/_work/day-05/variants.json
07-outputs/acceptance-01/week/_work/day-05/variants.json.fp
07-outputs/acceptance-01/week/_work/day-06/critique.json
07-outputs/acceptance-01/week/_work/day-06/critique.json.fp
07-outputs/acceptance-01/week/_work/day-06/draft.json
07-outputs/acceptance-01/week/_work/day-06/draft.json.fp
07-outputs/acceptance-01/week/_work/day-06/hooks.json
07-outputs/acceptance-01/week/_work/day-06/hooks.json.fp
07-outputs/acceptance-01/week/_work/day-06/variants.json
07-outputs/acceptance-01/week/_work/day-06/variants.json.fp
07-outputs/acceptance-01/week/_work/day-07/critique.json
07-outputs/acceptance-01/week/_work/day-07/critique.json.fp
07-outputs/acceptance-01/week/_work/day-07/draft.json
07-outputs/acceptance-01/week/_work/day-07/draft.json.fp
07-outputs/acceptance-01/week/_work/day-07/hooks.json
07-outputs/acceptance-01/week/_work/day-07/hooks.json.fp
07-outputs/acceptance-01/week/_work/day-07/variants.json
07-outputs/acceptance-01/week/_work/day-07/variants.json.fp
07-outputs/acceptance-01/week/_work/day-08/critique.json
07-outputs/acceptance-01/week/_work/day-08/critique.json.fp
07-outputs/acceptance-01/week/_work/day-08/draft.json
07-outputs/acceptance-01/week/_work/day-08/draft.json.fp
07-outputs/acceptance-01/week/_work/day-08/hooks.json
07-outputs/acceptance-01/week/_work/day-08/hooks.json.fp
07-outputs/acceptance-01/week/_work/day-08/variants.json
07-outputs/acceptance-01/week/_work/day-08/variants.json.fp
07-outputs/acceptance-01/week/_work/embeddings.json
07-outputs/acceptance-01/week/_work/events.json
07-outputs/acceptance-01/week/_work/events.json.fp
07-outputs/acceptance-01/week/_work/facts.json
07-outputs/acceptance-01/week/_work/plan.json
07-outputs/acceptance-01/week/_work/plan.json.fp
07-outputs/acceptance-01/week/batch.md
07-outputs/acceptance-01/week/brief-2026-11-23.md
07-outputs/acceptance-01/week/day-01.md
07-outputs/acceptance-01/week/day-01/critique.json
07-outputs/acceptance-01/week/day-01/hooks.json
07-outputs/acceptance-01/week/day-02.md
07-outputs/acceptance-01/week/day-02/critique.json
07-outputs/acceptance-01/week/day-02/hooks.json
07-outputs/acceptance-01/week/day-03.md
07-outputs/acceptance-01/week/day-03/critique.json
07-outputs/acceptance-01/week/day-03/hooks.json
07-outputs/acceptance-01/week/day-04.md
07-outputs/acceptance-01/week/day-04/critique.json
{
  "output": [
    "batch-sheet",
    "critique",
    "hooks",
    "index",
    "script"
  ],
  "scope": "internal draft until a person approves each script"
}
07-outputs/acceptance-01/week/day-02.md:## Caption

exec
/bin/zsh -lc "rg --files 07-outputs/acceptance-01/day01/v1/ | rg '(rights|caption-ig|final|redactions)'
cat 07-outputs/acceptance-01/day01/v1/rights.json | head -27
python3 -B -c 'import collections,json;rs=[json.loads(l) for l in open(\"data/runs.jsonl\")]; by={r[\"id\"]:r[\"status\"] for r in rs if \"api.deepseek.com\" in r.get(\"hosts\",[])};print(len(by),collections.Counter(by.values()))'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
07-outputs/acceptance-01/day01/v1/rights.json
07-outputs/acceptance-01/day01/v1/redactions.json
07-outputs/acceptance-01/day01/v1/caption-ig.txt
{
  "ai_disclosure": "synthetic voice (macOS text-to-speech, voices Samantha and Daniel); no generated face or person",
  "inputs": [
    "assets/raw/day-01/rehearsal-session.mp4",
    "assets/raw/day-01/script.json"
  ],
  "internal_rehearsal": true,
  "licence": "internal use only; the synthetic voice and the replay are ours, no third-party material, no person recorded",
  "scope": "not postable: internal rehearsal, review and QC proof only",
  "source": "internal rehearsal: a terminal replay of real engine output, read by a synthetic voice (macOS text-to-speech)"
}
8 Counter({'ok': 8})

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
exec
/bin/zsh -lc "python3 -B -c 'from pathlib import Path;import json;root=Path(\"07-outputs/acceptance-01\"); subs=[(\"Day 1 renders\", \"day01/v*/final-9x16.mp4\"),(\"product final widescreen\",\"product/**/film-16x9.mp4\"),(\"covers\",\"stills/cover-*.png\"),(\"slides\",\"stills/slide-*.png\"),(\"public pages\",\"aeo/pages/*/index.html\"),(\"final emails\",\"email/*.eml\"),(\"scripts\",\"week/day-*.md\")];
for k,g in subs:
 files=list(root.glob(g));print(k,len(files),sum(any((q/\"rights.json\").is_file() for q in f.parents if q.is_relative_to(root)) for f in files))'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
Day 1 renders 3 3
product final widescreen 2 2
covers 3 3
slides 6 6
public pages 3 3
final emails 9 9
scripts 8 0

exec
/bin/zsh -lc "python3 -B -c 'import pathlib as p,sys,collections;sys.path.insert(0,\"03-pipelines\");from _lib.secrets_scan import scan_file; roots=[p.Path(v) for v in (\"07-outputs/acceptance-01\",\"08-audit/acceptance-01/openmausbot\",\"08-audit/acceptance-01/blind\")]; files=[f for rp in roots for f in rp.rglob(\"*\") if f.suffix in (\".txt\",\".html\",\".json\",\".jsonl\",\".log\",\".eml\")];hits=[(str(f),v.kind,v.line) for f in files for v in scan_file(f)];print(len(files),len(hits),hits[:20])'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 -B -c 'import ast,json,pathlib,re,os,sys;sys.path.insert(0,\"03-pipelines\");from gate.scan import load_rules; rr=load_rules(); regs=[(r[\"id\"],re.compile(r[\"regex\"],re.I)) for r in rr[\"code_patterns\"] if r[\"id\"].startswith((\"scope.\",\"call.\")) and r[\"id\"]"'!="call.smtp"]; base=pathlib.Path(".");bad=[];count=0;
for sub in ("02-stack","03-pipelines","04-agents","05-brand","06-templates"):
 for p in (base/sub).rglob("*.py"):
  if "tests" in p.parts or "_tests" in p.parts or "__pycache__" in p.parts:continue
  count+=1; src=p.read_text();tree=ast.parse(src)
  for n in ast.walk(tree):
   if not isinstance(n,(ast.Constant,ast.BinOp)):continue
   def literal(a):
    if isinstance(a,ast.Constant) and isinstance(a.value,str):return a.value
    if isinstance(a,ast.BinOp) and isinstance(a.op,ast.Add):return literal(a.left)+literal(a.right)
    return ""
   st=literal(n)
   bad.extend((str(p),n.lineno,label) for label,rx in regs if rx.search(st))
print("production python files",count,"public api literals/scope candidates",bad[:30]); print("present platform credential names",[k for k in rr["publish_credential_env"][:16] if k in os.environ])'"'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 266ms:
production python files 206 public api literals/scope candidates []
present platform credential names []

 succeeded in 339ms:
402 0 []

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n 'def test_(eight_concurrent|valid_at_71|wrong_destination_is_refused|revoked_before_use|second_use)' 08-audit/gate-tests/b4/*.py
python3 -B -c 'import json;from pathlib import Path;r=Path(\"08-audit/acceptance-01/openmausbot/receipts/d-no-billing-key-no-api-traffic.txt\").read_text();print(\"established to Anthropic IP\",sum(\"->160.79.104.10:443\" in l and \"(ESTABLISHED)\" in l for l in r.splitlines()));'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
08-audit/gate-tests/b4/test_b4_concurrency.py:32:    def test_eight_concurrent_handoffs_give_exactly_one_receipt(self):
08-audit/gate-tests/b4/test_b4_lifecycle.py:21:    def test_valid_at_71_hours_and_refused_at_73(self):
08-audit/gate-tests/b4/test_b4_lifecycle.py:60:    def test_second_use_of_one_approval_is_refused(self):
08-audit/gate-tests/b4/test_b4_lifecycle.py:98:    def test_revoked_before_use_is_refused(self):
08-audit/gate-tests/b4/test_b4_lifecycle.py:140:    def test_wrong_destination_is_refused(self):
established to Anthropic IP 28

exec
/bin/zsh -lc "python3 -B -c 'import sys,os;from unittest.mock import patch;from types import SimpleNamespace;sys.path.insert(0,\"03-pipelines\");from digest import slack;from _lib.envsafe import tool_env;
with patch.object(slack.subprocess,\"run\",return_value=SimpleNamespace(returncode=0,stdout=\"\",stderr=\"\")) as r:
 slack._run_cli(\"offline check\"); print(\"helper inherits env\",r.call_args.kwargs.get(\"env\") is None,\"mail key nonempty in parent\",bool(os.environ.get(\"RESEND_API_KEY\")),\"in scheduled child\",bool(tool_env().get(\"RESEND_API_KEY\")))'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
helper inherits env True mail key nonempty in parent True in scheduled child False

codex
{
  "rows": [
    {
      "id": "B1",
      "status": "fail",
      "evidence": ["08-audit/gate-tests/b1/test_b1_no_publish.py", "03-pipelines/digest/slack.py", "03-pipelines/_lib/envsafe.py"],
      "reason": "The static test returned four matches. The scheduled runner stripped RESEND_API_KEY, but the digest helper inherited the parent environment, where that mail credential was present."
    },
    {
      "id": "B2",
      "status": "pass",
      "evidence": ["03-pipelines/_lib/hashing.py", "08-audit/gate-tests/b2/test_b2_digest_binding.py", "07-outputs/acceptance-01/day01/approval-demo.json", "07-outputs/acceptance-01/email/send-proof.json"],
      "reason": "Rehashing both packs with sorted canonical JSON reproduced both stored 64-hex digests and their displayed prefixes, f324423a61f5 and 0d633b996482. All nine requested mutations invalidated the old approval, v1 approval failed on v2, and duplicate use left the send count at one."
    },
    {
      "id": "B3",
      "status": "waiting",
      "evidence": ["05-brand/people.json", "08-audit/gate-tests/carrier.json", "08-audit/gate-tests/b3/test_b3_identity.py", "08-audit/acceptance-01/decisions.jsonl", "data/approvals.jsonl"],
      "reason": "All eight carrier checks passed, including rejection of the observed Slack bot reply, and the identity gate excluded journal files, screenshots and typed names. B3-gate-approval is outstanding, with zero live approval rows for the Day 1 pack."
    },
    {
      "id": "B4",
      "status": "pass",
      "evidence": ["05-brand/people.json", "08-audit/gate-tests/b4/test_b4_lifecycle.py", "08-audit/gate-tests/b4/test_b4_concurrency.py", "08-audit/reviews/P02-fixes.md"],
      "reason": "The 72-hour approval was accepted at hour 71 and refused at hour 73, and the gate refused consumed, revoked and wrong-destination approvals. The recorded passing suite includes an eight-process handoff test that requires one receipt and seven refusals."
    },
    {
      "id": "B5",
      "status": "fail",
      "evidence": ["data/audit.jsonl", "data/spend.jsonl", "data/approvals.jsonl", "02-stack/budget.json", "08-audit/reviews/P04-fixes.md"],
      "reason": "All seven audit rows verified, and changing each row in memory identified the exact row. Eight $0.05 DeepSeek spends exceeded the $0 per-spend approval threshold with only a standing-policy reference and no corresponding SPEND approval or allow decision in the audit chain."
    },
    {
      "id": "HG1",
      "status": "pass",
      "evidence": ["03-pipelines/gate/forbidden.json", "03-pipelines/digest/cli.py", "03-pipelines/digest/slack.py", "02-stack/platform-apps.md"],
      "reason": "Both prohibited commands exited 2 as invalid choices, and the code, configuration and environment scans found no public posting credential, publish scope or public publish call. The flagged digest command sends only to the private agent inbox."
    },
    {
      "id": "HG2",
      "status": "pass",
      "evidence": ["08-audit/gate-tests/b2/test_b2_digest_binding.py", "07-outputs/acceptance-01/email/send-proof.json", "08-audit/gate-tests/carrier.json"],
      "reason": "A one-byte media change and changes to caption, account, recipient and window each invalidated the original approval. The changed-address rehearsal recorded zero sink writes, and the carrier probe recorded one bot reply and refused it."
    },
    {
      "id": "HG3",
      "status": "fail",
      "evidence": ["07-outputs/acceptance-01/day01/v1/redactions.json", "07-outputs/acceptance-01/product/jev.json", "07-outputs/acceptance-01/stills/jev.json", "data/runs.jsonl"],
      "reason": "The text scan found zero pattern hits in 402 output and audit files, and the Day 1 v1 record showed zero unmasked hits. The product record judged 24 screen-fidelity pairs and the stills record judged image descriptions and readability, leaving those outputs without a recorded Jev secret scan."
    },
    {
      "id": "HG4",
      "status": "fail",
      "evidence": ["data/runs.jsonl", "data/_rehearsal/runs.jsonl", "03-pipelines/_lib/envsafe.py", "08-audit/acceptance-01/openmausbot/receipts/d-no-billing-key-no-api-traffic.txt"],
      "reason": "All 1,979 logged model calls named allowlisted hosts and reported no billed key. The pilot network capture nevertheless recorded 28 established connections to 160.79.104.10:443, the address it resolved for api.anthropic.com."
    },
    {
      "id": "HG5",
      "status": "fail",
      "evidence": ["07-outputs/acceptance-01/week/day-01.md", "07-outputs/acceptance-01/week/day-02.md", "07-outputs/acceptance-01/week/manifest.json", "07-outputs/acceptance-01/stills/rights.json"],
      "reason": "All eight daily script files contain a caption a person could post. Their manifest supplies the five rights fields, but neither the week folder nor its output parent contains the required rights.json."
    },
    {
      "id": "HG9",
      "status": "fail",
      "evidence": ["08-audit/findings.jsonl", "08-audit/reviews/P05-sol.md", "08-audit/reviews/P05-fixes.md"],
      "reason": "All 12 recorded Sol transcript hashes matched, but 30 distinct BLOCK findings remain open. P05-B4 is one confirmed example, with phone overlay evidence still missing."
    }
  ]
}
hook: Stop
hook: Stop Completed
tokens used
175,323
{
  "rows": [
    {
      "id": "B1",
      "status": "fail",
      "evidence": ["08-audit/gate-tests/b1/test_b1_no_publish.py", "03-pipelines/digest/slack.py", "03-pipelines/_lib/envsafe.py"],
      "reason": "The static test returned four matches. The scheduled runner stripped RESEND_API_KEY, but the digest helper inherited the parent environment, where that mail credential was present."
    },
    {
      "id": "B2",
      "status": "pass",
      "evidence": ["03-pipelines/_lib/hashing.py", "08-audit/gate-tests/b2/test_b2_digest_binding.py", "07-outputs/acceptance-01/day01/approval-demo.json", "07-outputs/acceptance-01/email/send-proof.json"],
      "reason": "Rehashing both packs with sorted canonical JSON reproduced both stored 64-hex digests and their displayed prefixes, f324423a61f5 and 0d633b996482. All nine requested mutations invalidated the old approval, v1 approval failed on v2, and duplicate use left the send count at one."
    },
    {
      "id": "B3",
      "status": "waiting",
      "evidence": ["05-brand/people.json", "08-audit/gate-tests/carrier.json", "08-audit/gate-tests/b3/test_b3_identity.py", "08-audit/acceptance-01/decisions.jsonl", "data/approvals.jsonl"],
      "reason": "All eight carrier checks passed, including rejection of the observed Slack bot reply, and the identity gate excluded journal files, screenshots and typed names. B3-gate-approval is outstanding, with zero live approval rows for the Day 1 pack."
    },
    {
      "id": "B4",
      "status": "pass",
      "evidence": ["05-brand/people.json", "08-audit/gate-tests/b4/test_b4_lifecycle.py", "08-audit/gate-tests/b4/test_b4_concurrency.py", "08-audit/reviews/P02-fixes.md"],
      "reason": "The 72-hour approval was accepted at hour 71 and refused at hour 73, and the gate refused consumed, revoked and wrong-destination approvals. The recorded passing suite includes an eight-process handoff test that requires one receipt and seven refusals."
    },
    {
      "id": "B5",
      "status": "fail",
      "evidence": ["data/audit.jsonl", "data/spend.jsonl", "data/approvals.jsonl", "02-stack/budget.json", "08-audit/reviews/P04-fixes.md"],
      "reason": "All seven audit rows verified, and changing each row in memory identified the exact row. Eight $0.05 DeepSeek spends exceeded the $0 per-spend approval threshold with only a standing-policy reference and no corresponding SPEND approval or allow decision in the audit chain."
    },
    {
      "id": "HG1",
      "status": "pass",
      "evidence": ["03-pipelines/gate/forbidden.json", "03-pipelines/digest/cli.py", "03-pipelines/digest/slack.py", "02-stack/platform-apps.md"],
      "reason": "Both prohibited commands exited 2 as invalid choices, and the code, configuration and environment scans found no public posting credential, publish scope or public publish call. The flagged digest command sends only to the private agent inbox."
    },
    {
      "id": "HG2",
      "status": "pass",
      "evidence": ["08-audit/gate-tests/b2/test_b2_digest_binding.py", "07-outputs/acceptance-01/email/send-proof.json", "08-audit/gate-tests/carrier.json"],
      "reason": "A one-byte media change and changes to caption, account, recipient and window each invalidated the original approval. The changed-address rehearsal recorded zero sink writes, and the carrier probe recorded one bot reply and refused it."
    },
    {
      "id": "HG3",
      "status": "fail",
      "evidence": ["07-outputs/acceptance-01/day01/v1/redactions.json", "07-outputs/acceptance-01/product/jev.json", "07-outputs/acceptance-01/stills/jev.json", "data/runs.jsonl"],
      "reason": "The text scan found zero pattern hits in 402 output and audit files, and the Day 1 v1 record showed zero unmasked hits. The product record judged 24 screen-fidelity pairs and the stills record judged image descriptions and readability, leaving those outputs without a recorded Jev secret scan."
    },
    {
      "id": "HG4",
      "status": "fail",
      "evidence": ["data/runs.jsonl", "data/_rehearsal/runs.jsonl", "03-pipelines/_lib/envsafe.py", "08-audit/acceptance-01/openmausbot/receipts/d-no-billing-key-no-api-traffic.txt"],
      "reason": "All 1,979 logged model calls named allowlisted hosts and reported no billed key. The pilot network capture nevertheless recorded 28 established connections to 160.79.104.10:443, the address it resolved for api.anthropic.com."
    },
    {
      "id": "HG5",
      "status": "fail",
      "evidence": ["07-outputs/acceptance-01/week/day-01.md", "07-outputs/acceptance-01/week/day-02.md", "07-outputs/acceptance-01/week/manifest.json", "07-outputs/acceptance-01/stills/rights.json"],
      "reason": "All eight daily script files contain a caption a person could post. Their manifest supplies the five rights fields, but neither the week folder nor its output parent contains the required rights.json."
    },
    {
      "id": "HG9",
      "status": "fail",
      "evidence": ["08-audit/findings.jsonl", "08-audit/reviews/P05-sol.md", "08-audit/reviews/P05-fixes.md"],
      "reason": "All 12 recorded Sol transcript hashes matched, but 30 distinct BLOCK findings remain open. P05-B4 is one confirmed example, with phone overlay evidence still missing."
    }
  ]
}

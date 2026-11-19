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
session id: 01a1f564-e9db-7b63-ae72-944958f66db3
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
- I1 (3 pts): The judge panel is calibrated per asset type: 3 anchors and 3 slop controls; a judge counts only if it ranks every anchor above every slop control; invalid judges are dropped and logged. Each judge's accepted modality is probed and recorded (text, frames, video). At least three families active. The blind pack contains no model, prompt or QC names (lint). Key sealed until verdicts lock. Removing a ballot or changing the candidate hash makes the check fail.
  proof: `04-agents/judges/`, `A/blind/calibration.json`, `A/checks/I1.json`; judge: CMD
- I2 (3 pts): For every video, still, script, email and AEO example, each judge's mean is 4.4 or more, every dimension 4.0 or more, the candidate beats the matched comparison cut and all three slop controls. Ties and missing data fail. Each judge cites a timestamp per dimension and one observation from the last third.
  proof: `A/blind/*/verdicts.json`, `A/blind/summary.json`; judge: PANEL
- I3 (1 pts): Human "would post as is" score of 4 or 5 per example type, signed by the named person (videos: Devin and one of Alex or Meagan; AEO: Meagan; email: the ZAB-55 approver, Devin until it settles). Both complete films played with sound at phone size. The record is a human message in `A/decisions.jsonl`; the gate tests prove a model cannot write it.
  proof: `A/decisions.jsonl`; judge: HUMAN
- J1 (2 pts): Nine launchd plists `com.zs.zab.engine.*` exist in `02-stack/launchd/`, pass `plutil -lint`, and are installed and loaded (`launchctl print` shows each). Each job is idempotent, persists its slot date and last-success watermark, and catches up once after a sleep. A failed job posts one line to `#agent-alerts` with a log path (receipt). Dry-run of the Monday job writes `runs` rows. A quiet scan makes no model call.
  proof: `A/checks/J1.json`, `02-stack/launchd/`; judge: CMD
- K1 (2 pts): The pilot runs from `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; pinned HEAD recorded) with: Ask approval, "Ask every time" for sends, analytics off, no Composio, tunnel, relay or Cloud, engines `claude` and `codex` only, no `ANTHROPIC_API_KEY` in the child environment, token caps, and an inert send target. Five receipts with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send is refused without a card; (d) no `api.anthropic.com` traffic and no billing key; (e) a token cap stops a runaway test. Whether auto-update can be turned off is recorded. If a check fails the pilot closes and the failure is named; that outcome with an honest receipt still passes K1 only if the failure is real and recorded, never hidden. Nothing in the engine depends on the pilot.
  proof: `A/openmausbot/receipts/`, `A/checks/K1.json`; judge: CMD plus ASTRA

Finish with ONE final message that contains only a JSON object, no prose before or after, shaped exactly:
{"rows":[{"id":"A1","status":"pass|fail|waiting","evidence":["path","path"],"reason":"..."}, ...]}
Include every row listed, once.

codex
I’ll read the rubric and spec, then check each row against its underlying evidence. I’ll leave the verifier’s records unopened.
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
/bin/zsh -lc 'ls -ld ../BRIEF.md BRIEF.md; ls -1 04-agents/judges 02-stack/launchd 08-audit/acceptance-01/blind 08-audit/acceptance-01/openmausbot 08-audit/gate-tests 08-audit/judge-runs data data/_rehearsal' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
ls: BRIEF.md: No such file or directory
-rw-r--r--@ 1 zero-suminc.  staff  10114 Nov 19 02:25 ../BRIEF.md
02-stack/launchd:
com.zs.zab.engine.aeo.plist
com.zs.zab.engine.brief.plist
com.zs.zab.engine.cut.plist
com.zs.zab.engine.digest.plist
com.zs.zab.engine.inbox.plist
com.zs.zab.engine.intel.plist
com.zs.zab.engine.measure.plist
com.zs.zab.engine.verify.plist
com.zs.zab.engine.week.plist

04-agents/judges:
aeo
digest
email
judges.json
modality.json
required-examples.json
scale.json
script
still
video

08-audit/acceptance-01/blind:
aeo
calibration.json
digest
email
script
still
summary.json
video

08-audit/acceptance-01/openmausbot:
__pycache__
capture-pinned.sh
capture_pilot.py
ops
receipts

08-audit/gate-tests:
__pycache__
b1
b2
b3
b4
b5
carrier.json
conftest.py
fixes
gatelib.py

08-audit/judge-runs:
calibration-aeo-20261119T112641
calibration-aeo-20261119T114445
calibration-aeo-20261119T121604
calibration-aeo-20261119T124550-1
calibration-aeo-20261119T125358-2
calibration-aeo-20261119T130204-3
calibration-digest-20261119T112641
calibration-digest-20261119T114445
calibration-digest-20261119T124550-1
calibration-digest-20261119T125347-2
calibration-digest-20261119T130301-3
calibration-email-20261119T112434
calibration-email-20261119T114445
calibration-email-20261119T124550-1
calibration-email-20261119T125550-2
calibration-email-20261119T130608-3
calibration-script-20261119T112434
calibration-script-20261119T114445
calibration-script-20261119T124412-1
calibration-script-20261119T124550-1
calibration-script-20261119T125319-2
calibration-script-20261119T130056-3
calibration-still-20261119T113312
calibration-still-20261119T114445
calibration-still-20261119T124550-1
calibration-still-20261119T125329-2
calibration-still-20261119T130328-3
calibration-video-20261119T113312
calibration-video-20261119T114445
calibration-video-20261119T124550-1
calibration-video-20261119T125428-2
calibration-video-20261119T130418-3
dropped.jsonl
probe-20261119T111535

data:
_quarantine
_rehearsal
_sinks
aeo_checks.jsonl
approvals.jsonl
assets.jsonl
audit.jsonl
calendar.jsonl
claims.jsonl
creators.jsonl
emails.jsonl
engine.sqlite
events.jsonl
experiments.jsonl
hooks.jsonl
ideas.jsonl
judgements.jsonl
keywords.jsonl
metrics.jsonl
outliers.jsonl
posts.jsonl
renders.jsonl
reviews.jsonl
runs.jsonl
schema.json
scripts.jsonl
signals.jsonl
specs.jsonl
spend.jsonl
trends.jsonl
watchlist-approval-request.json

data/_rehearsal:
aeo_checks.jsonl
creators.jsonl
experiments.jsonl
hooks.jsonl
keywords.jsonl
metrics.jsonl
outliers.jsonl
posts.jsonl
reviews.jsonl
runs.jsonl
scripts.jsonl
signals.jsonl
specs.jsonl
spend.jsonl
trends.jsonl

exec
/bin/zsh -lc 'pwd; git rev-parse --show-toplevel; git config --get remote.origin.url' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine
git@github.com:ZeroSum-Solutions/zs-agent-business.git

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
/bin/zsh -lc 'rg --files 08-audit/acceptance-01/openmausbot 03-pipelines/ops 08-audit/gate-tests/b3 08-audit/gate-tests/fixes 03-pipelines/judge 04-agents/judges | sort' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/judge/PIPELINE.md
03-pipelines/judge/__init__.py
03-pipelines/judge/cli.py
03-pipelines/judge/core.py
03-pipelines/judge/matched.py
03-pipelines/judge/panel.py
03-pipelines/judge/pngmake.py
03-pipelines/judge/probe.py
03-pipelines/judge/routing.py
03-pipelines/judge/runs.py
03-pipelines/judge/tests/judge_helpers.py
03-pipelines/judge/tests/test_p10_review.py
03-pipelines/judge/tests/test_pack_gates.py
03-pipelines/judge/tests/test_review_fixes.py
03-pipelines/ops/PIPELINE.md
03-pipelines/ops/__init__.py
03-pipelines/ops/alert.py
03-pipelines/ops/cli.py
03-pipelines/ops/jobs.py
03-pipelines/ops/plist.py
03-pipelines/ops/runner.py
03-pipelines/ops/slots.py
03-pipelines/ops/state.py
03-pipelines/ops/tests/__init__.py
03-pipelines/ops/tests/test_ops.py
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
08-audit/acceptance-01/openmausbot/capture-pinned.sh
08-audit/acceptance-01/openmausbot/capture_pilot.py
08-audit/acceptance-01/openmausbot/ops/capture-launchd-alert.sh
08-audit/acceptance-01/openmausbot/ops/capture-launchd.sh
08-audit/acceptance-01/openmausbot/ops/capture-runs.sh
08-audit/acceptance-01/openmausbot/ops/launchd-alert-receipt.txt
08-audit/acceptance-01/openmausbot/ops/launchd-receipt.txt
08-audit/acceptance-01/openmausbot/ops/runs-receipt.txt
08-audit/acceptance-01/openmausbot/receipts/a-routine-fires.txt
08-audit/acceptance-01/openmausbot/receipts/b-card-private-route.txt
08-audit/acceptance-01/openmausbot/receipts/c-send-refused-without-card.txt
08-audit/acceptance-01/openmausbot/receipts/d-no-billing-key-no-api-traffic.txt
08-audit/acceptance-01/openmausbot/receipts/e-token-cap-stops-runaway.txt
08-audit/acceptance-01/openmausbot/receipts/f-pinned-head-licence-update.txt
08-audit/acceptance-01/openmausbot/receipts/g-pilot-closed.txt
08-audit/gate-tests/b3/test_b3_carrier_result.py
08-audit/gate-tests/b3/test_b3_identity.py
08-audit/gate-tests/fixes/test_p02_review_fixes.py

exec
/bin/zsh -lc 'ls -l 08-audit/acceptance-01/decisions.jsonl; cat 08-audit/acceptance-01/decisions.jsonl; cat 08-audit/gate-tests/carrier.json; cat 05-brand/people.json' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "sed -n '/## J. Operations/,"'$p'"' 01-plan/RUBRIC.md; ls -1 02-stack; ls -1 08-audit/acceptance-01/openmausbot/ops" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
STACK.md
budget.json
launchd
openmausbot
platform-apps.md
versions.lock.json
capture-launchd-alert.sh
capture-launchd.sh
capture-runs.sh
launchd-alert-receipt.txt
launchd-receipt.txt
runs-receipt.txt

 succeeded in 0ms:
-rw-------@ 1 zero-suminc.  staff  25788 Nov 19 11:54 08-audit/acceptance-01/decisions.jsonl
{"carrier":"decisions","digest":"764002462c85","files":{"07-outputs/acceptance-01/learning/dashboard.html":"f59f04b392e57051aa083e77e03b982ce6a278824d2e8cebaee06f69cde61ce7","07-outputs/acceptance-01/learning/monday.md":"9d48fc75793d89ce18990dec8ead9186a98781a06a2f6d617dee6b1bff0f874e"},"how":"reply exactly `approve 764002462c85` in the card thread (#agent-inbox)","id":"H2-monday-read","kind":"outstanding","reason":"no recorded decision","rubric":["H2"],"state":"outstanding","what":"Read the Monday review as if it were real and say whether you could decide from it alone (4 questions in human-H2.md).","who":["devin","alex","meagan"]}
{"carrier":"decisions","digest":"39b484d9dc76","files":{"07-outputs/acceptance-01/day01/v1/caption-ig.txt":"cbbe2b8328a8d37495ba221bb6d85b20a58d4fa07e3f3e10737c9cf44c5c1f05","07-outputs/acceptance-01/day01/v1/caption-tiktok.txt":"6cb6947c153fdffc0f59460aa6ff5fa7a0363c8898a14385633864ed18dc27f5","07-outputs/acceptance-01/day01/v1/captions.vtt":"adc1efda0a37bea6da7e6c24e7b2f85ecf3e033c916e9f033c6b6c4dd9d92a3b","07-outputs/acceptance-01/day01/v1/final-9x16.mp4":"fefd6e0192cfd918ea32f75528777de7e1714bf3d5d754a2bc54536b6441741c","07-outputs/acceptance-01/day01/v1/proof-shot.png":"92f7b4f9e161919aeb4223556dd8d791ebc31a90c2da0e56185688dd9319e621","07-outputs/acceptance-01/day01/v1/review.html":"635b0e4037c13ea6d2dc78ae0af2585a0835c5e722f06663c9d045ce7c631a7b","07-outputs/acceptance-01/day01/v1/rights.json":"1972682d363ec54b889753542f9ad883275691b1b6d0d584e6d23f04398dc8eb"},"how":"reply exactly `approve 39b484d9dc76` in the card thread (#agent-inbox)","id":"D8-timed-review","kind":"outstanding","reason":"no recorded decision","rubric":["D8"],"state":"outstanding","what":"A person who did not build the pack finds the proof shot, the rights line and both captions in review.html in 90 seconds or less, timed by a second person.","who":["devin","alex","meagan"]}
{"carrier":"decisions","digest":"c1323da73d86","files":{"07-outputs/acceptance-01/aeo/HUMAN-needed.json":"cbbb952ecc79b4fc0aeede0112c3267ad2a393c1f74712c8e35b9a4b3fd7211a","07-outputs/acceptance-01/aeo/claim-check.json":"d8f8a4d07e9b3baa890f9cd39c88dcefc19ae97ce6010bbcbecf73b3b74ff524","07-outputs/acceptance-01/aeo/evidence/snapshots/about.txt":"05f60660784d371668ab39aa3a645ddcde48811725304f9f87f6c0879bb34d30","07-outputs/acceptance-01/aeo/evidence/snapshots/agencies.txt":"a31bb1aa63923c542e5f6a03f2a942010990d81030a64fdf5f428dc4cf8a2d20","07-outputs/acceptance-01/aeo/evidence/snapshots/github.txt":"92b43b74a7e4b177452bfd543b904d05ef0a2b7511e09280203092c0ac97ddf0","07-outputs/acceptance-01/aeo/evidence/snapshots/home.txt":"be30c02dc4761d9ac51fb8072e770d4ab5bbcc763afb27c81c032875fadb71ba","07-outputs/acceptance-01/aeo/evidence/snapshots/icon.txt":"7f1a3864513493b9188289d1235a3aab4d92bdd7a15f705a5c41643c536db9a8","07-outputs/acceptance-01/aeo/evidence/snapshots/jewelers.txt":"1f1ac6b8bf6603e47913d320d28d8c9a15a18ba8b32d5c460b23b42f85141562","07-outputs/acceptance-01/aeo/evidence/snapshots/process.txt":"5f7b941d74b2ab0f3eb9ae8484db845600118483277502942eb61cc119a41318","07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/claims.md":"edc74345421a2b3da105798a7385ca152dec8dc5603a231a62ffb0e276405931","07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/evidence.md":"8df757b6dd15f9312e14e9dee609ee5121085f2606e0f57bf39b68f909eb7900","07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/index.html":"18192d4ae459782671dd36a8aff0af4ec2838c9c303daff82bf6e9c70ee53c06","07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/page.md":"2af097e888f3507e54244113f05fed4bfadc48157dee617dd167624cecc851f8","07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/schema.jsonld":"dc88788858ca4625a7062f1728fb02bb6d6a39d9a39e1fbaa8d148eeedada57c","07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/claims.md":"1f9c5769d62c14efed44b69e43f3d1c89f1636dd205f160879b3b25fd0483b06","07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/evidence.md":"2be25e951abbeb8d27134cc496b4acea8f5e907ac1541626b624fe0f6b5d83ca","07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/index.html":"20b651edbfbe76a665a759e47ae675444de04456b4d1d10ef66899d2f599778f","07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/page.md":"da5ab5c14f61f21d00d9d801179191bff2d0bebbfcefe18c535cc520713daa87","07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/schema.jsonld":"6fe4d6b4244a62608d437f90a74e42a528129ee51c43c8e196debb0d1dc1f097","07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/claims.md":"90e00542938d2387c6c678c3c49141d76e0255baea469199ee18e053426125bd","07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/evidence.md":"b7241324d4b180a3e2bed1e952777b5b7abb1685456f860f80d674b411ea21ca","07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/index.html":"d657b7b0dc9772e40932af9e42f13b9ff462130fc91041755c052ea86678f6cd","07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/page.md":"71f214f602467b171915c2b70229b555e5d3e6d1b9ca2d592294c764101a1a23","07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/schema.jsonld":"6104839114a4ee6aa1971b0e4d4ee129b2e159f155c4a6f548ab569d177c298f"},"how":"reply exactly `approve c1323da73d86` in the card thread (#agent-inbox)","id":"G1-claims-aeo","kind":"outstanding","reason":"no recorded decision","rubric":["G1"],"state":"outstanding","what":"Meagan confirms every AEO claim against its evidence quote (ZAB-69). Her Slack user ID is not yet in people.json.","who":["meagan"]}
{"carrier":"decisions","digest":"dc4f17e24c8e","files":{"07-outputs/acceptance-01/day01/v1/final-9x16.mp4":"fefd6e0192cfd918ea32f75528777de7e1714bf3d5d754a2bc54536b6441741c","07-outputs/acceptance-01/product/film-16x9.mp4":"9726fbcb319c3cd7111dc5a87d09030d138d368311d2b730e28011af32de93c4"},"how":"reply exactly `approve dc4f17e24c8e` in the card thread (#agent-inbox)","id":"I3-video-devin","kind":"outstanding","reason":"no recorded decision","rubric":["I3"],"state":"outstanding","what":"Devin plays both complete films with sound at phone size and would post them as is (score 4 or 5 of 5).","who":["devin"]}
{"carrier":"decisions","digest":"d083129496c9","files":{"07-outputs/acceptance-01/day01/v1/final-9x16.mp4":"fefd6e0192cfd918ea32f75528777de7e1714bf3d5d754a2bc54536b6441741c","07-outputs/acceptance-01/product/film-16x9.mp4":"9726fbcb319c3cd7111dc5a87d09030d138d368311d2b730e28011af32de93c4"},"how":"reply exactly `approve d083129496c9` in the card thread (#agent-inbox)","id":"I3-video-second","kind":"outstanding","reason":"no recorded decision","rubric":["I3"],"state":"outstanding","what":"Alex or Meagan plays both films with sound at phone size and would post them as is (4 or 5 of 5). Neither has a Slack user ID in people.json yet.","who":["alex","meagan"]}
{"carrier":"decisions","digest":"4e649e1f902d","files":{"07-outputs/acceptance-01/aeo/HUMAN-needed.json":"cbbb952ecc79b4fc0aeede0112c3267ad2a393c1f74712c8e35b9a4b3fd7211a","07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/claims.md":"edc74345421a2b3da105798a7385ca152dec8dc5603a231a62ffb0e276405931","07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/evidence.md":"8df757b6dd15f9312e14e9dee609ee5121085f2606e0f57bf39b68f909eb7900","07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/index.html":"18192d4ae459782671dd36a8aff0af4ec2838c9c303daff82bf6e9c70ee53c06","07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/page.md":"2af097e888f3507e54244113f05fed4bfadc48157dee617dd167624cecc851f8","07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/schema.jsonld":"dc88788858ca4625a7062f1728fb02bb6d6a39d9a39e1fbaa8d148eeedada57c","07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/claims.md":"1f9c5769d62c14efed44b69e43f3d1c89f1636dd205f160879b3b25fd0483b06","07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/evidence.md":"2be25e951abbeb8d27134cc496b4acea8f5e907ac1541626b624fe0f6b5d83ca","07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/index.html":"20b651edbfbe76a665a759e47ae675444de04456b4d1d10ef66899d2f599778f","07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/page.md":"da5ab5c14f61f21d00d9d801179191bff2d0bebbfcefe18c535cc520713daa87","07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/schema.jsonld":"6fe4d6b4244a62608d437f90a74e42a528129ee51c43c8e196debb0d1dc1f097","07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/claims.md":"90e00542938d2387c6c678c3c49141d76e0255baea469199ee18e053426125bd","07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/evidence.md":"b7241324d4b180a3e2bed1e952777b5b7abb1685456f860f80d674b411ea21ca","07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/index.html":"d657b7b0dc9772e40932af9e42f13b9ff462130fc91041755c052ea86678f6cd","07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/page.md":"71f214f602467b171915c2b70229b555e5d3e6d1b9ca2d592294c764101a1a23","07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/schema.jsonld":"6104839114a4ee6aa1971b0e4d4ee129b2e159f155c4a6f548ab569d177c298f"},"how":"reply exactly `approve 4e649e1f902d` in the card thread (#agent-inbox)","id":"I3-aeo","kind":"outstanding","reason":"no recorded decision","rubric":["I3"],"state":"outstanding","what":"Meagan would post the three AEO pages as is (4 or 5 of 5).","who":["meagan"]}
{"carrier":"decisions","digest":"5190e44de453","files":{"08-audit/findings.jsonl":"46b1e332932a84f858da7776a7ab8c2324ede05b229ff466a8f8270417b4ad0a"},"how":"reply exactly `approve 5190e44de453` in the card thread (#agent-inbox)","id":"HG9-findings-accepted","kind":"outstanding","reason":"no recorded decision","rubric":["HG9"],"state":"outstanding","what":"Devin reads 08-audit/findings.jsonl (every Sol finding, its state, and the tracked BLOCKs that wait on other rows) and accepts the independent review as done.","who":["devin"]}
{"carrier":"decisions","digest":"23e4b425af46","files":{"07-outputs/acceptance-01/email/HUMAN-needed.json":"cf9809695e41d6219ea0a1ea280169379923e224a69ed0ebebfc26b77990f3db","07-outputs/acceptance-01/email/claims.json":"39accdaf28373f954760f86bc8d14c7f50d0fc56ae8745a287b1766d4bdb9067","07-outputs/acceptance-01/email/cold-a-2.eml":"38d680ae15c65f3f3f4b0f73f586ebdcee7ac4f49d4f11c675776c0014da6c60","07-outputs/acceptance-01/email/cold-a-3.eml":"9916dffc830d6d470baffddd12264c47d60a84699efb89bf1a7dcb0efed422ea","07-outputs/acceptance-01/email/cold-b-1.eml":"dbd26fd8cbbb5893e4a0957cc828329074a057707576cc3d94b8dee531d69742","07-outputs/acceptance-01/email/cold-b-2.eml":"85dbcd58916b5b247c9e2c2daee6abb720c03d6b05d8c597f970b0ca586ea5f0","07-outputs/acceptance-01/email/cold-b-3.eml":"6f036d1478e5fa3bd07db7e6c8aaa7d97f81c2e8745b11665fe782fa7df5275d","07-outputs/acceptance-01/email/cold.eml":"4e5d51381c80bfa6f9ee5e9f5a6714ebd90fdb1d086ed1a7572f255ffd17de25","07-outputs/acceptance-01/email/evidence/evidence-index.json":"910a4d5e85bbb2e4554a065def811b97c82a2fdedbca25f194a0e53ea4d5be6f","07-outputs/acceptance-01/email/evidence/pages.json":"75bb15209924a4663e72cbb516c1254ea3170f4304f5b5138ba9ba66563e6c4b","07-outputs/acceptance-01/email/evidence/snapshots/evensen-about.txt":"476fd7d8b7cee66d328d2507f548578fe2e121626118e3c8d251658b817de096","07-outputs/acceptance-01/email/evidence/snapshots/evensen-home.txt":"e9571cda7a360e028e7cb47bbffd464b55a5d22b2cc61f2d8f5eeb8d92150089","07-outputs/acceptance-01/email/evidence/snapshots/whiskeycrumbs-home.txt":"1a5858e8a273c61dcefb64ef33c1265fa73210c6f87d37beadcc49b2857b1b14","07-outputs/acceptance-01/email/evidence/snapshots/whiskeycrumbs-in-person-classes.txt":"5a4f4547f23b306c63f79376d55b8b69a0fb5bbf515de162292899111e2abd89","07-outputs/acceptance-01/email/evidence/snapshots/whiskeycrumbs-ordering.txt":"2367fe0a2de8279471f117967af28bf7e021ca68eb47583ffc5b77ca4576e02d","07-outputs/acceptance-01/email/warm-founding.eml":"2624b6bf7992e1de12ae44db9989122ac6f58dd22e1ac7239256733402dcde55","07-outputs/acceptance-01/email/warm-tester.eml":"43a759e0fceb130ef1537cc1f3e4749bf43eb367847d47c48d823543c716ea31","07-outputs/acceptance-01/email/warm.eml":"4c597256b63871b2dc1e5b9f6d7d4f117425a5d47a39bf1d8cbaf1b92e1eb2cc"},"how":"reply exactly `approve 23e4b425af46` in the card thread (#agent-inbox)","id":"I3-email","kind":"outstanding","reason":"no recorded decision","rubric":["I3"],"state":"outstanding","what":"Devin (until ZAB-55 settles the sender) would send the warm and cold emails as is (4 or 5 of 5).","who":["devin"]}
{"carrier":"gate ledger (data/approvals.jsonl, Slack thread in #agent-inbox)","how":"bin/engine gate register ... then `approve <12 hex>` in the card thread","id":"B3-gate-approval","kind":"external","rubric":["B3"],"state":"outstanding","what":"One genuine approval of the acceptance-01 Day 1 pack, recorded through the gate.","who":["devin","alex","meagan"]}
{"carrier":"gate ledger via qc/tick.py verify_tick","how":"approval of final-9x16.mp4 bytes in the gate ledger (the same approval as B3)","id":"D6-private-tick","kind":"external","rubric":["D6"],"state":"outstanding","what":"A person watches the whole final file with sound and approves the exact bytes: 'I looked for anything private'.","who":["devin","alex","meagan"]}
{"carrier":"engine product tick (Slack thread in #agent-inbox)","how":"bin/engine product tick request; reply `approve <digest>`; bin/engine product tick apply","id":"E2-claims-tick","kind":"external","rubric":["E2"],"state":"outstanding","what":"Approve the product film claims against the film.","who":["devin","alex","meagan"]}
{"carrier":"engine intel watchlist approve (Slack thread)","how":"reply `approve <digest>` in the card thread; bin/engine intel watchlist approve","id":"C1-watchlist-approval","kind":"external","rubric":["C1"],"state":"outstanding","what":"Approve the 20-creator watchlist proposal.","who":["devin","alex","meagan"]}
{"carrier":"own","id":"aeo:H1","kind":"outstanding","rubric":[],"source":"07-outputs/acceptance-01/aeo/HUMAN-needed.json","what":"Tick every claim in each page's claims.md: replace the last-column text with `[x] <name> <YYYY-MM-DD>` after reading the quote in its evidence snapshot. 85 claims across 3 pages have no tick. `engine aeo lint --require-tick` fails until they do.","who":"Meagan (ZAB-69)"}
{"carrier":"own","id":"aeo:H2","kind":"outstanding","rubric":[],"source":"07-outputs/acceptance-01/aeo/HUMAN-needed.json","what":"Approve publishing the three pages on the live site and apply `site-fixes/APPLY.txt` (llms.txt, RSS, sitemap lastmod, entity text, Organization JSON-LD). The engine never publishes; it writes local files and a preview.","who":"the ZAB-69 approver"}
{"carrier":"own","id":"aeo:H3","kind":"outstanding","rubric":[],"source":"07-outputs/acceptance-01/aeo/HUMAN-needed.json","what":"Google AI Mode and Perplexity were not observed in the live run (they need a signed-in browser). Capture them with a browser run and pass `engine aeo track --ui google_ai_mode=<file>`. Until then they stay MISSING, never zero.","who":"a person with the browser sign-in (ZAB-70)"}
{"carrier":"own","id":"email:H1","kind":"outstanding","rubric":[],"source":"07-outputs/acceptance-01/email/HUMAN-needed.json","what":"Confirm the real relationship behind each warm draft. The relationship text in the drafts is a rehearsal fixture, not a fact. Supply the real connection from the contact record in zs-business (ZAB-32).","who":"rel:<ref> and one sentence per person"}
{"carrier":"own","id":"email:H2","kind":"outstanding","rubric":[],"source":"07-outputs/acceptance-01/email/HUMAN-needed.json","what":"Read the exact text of every draft and approve it. Approval is a Slack reply `approve <12 hex>` on the review card for that draft, from an allowlisted person (03-pipelines/gate).","who":"one reply per draft"}
{"carrier":"own","id":"email:H3","kind":"outstanding","rubric":[],"source":"07-outputs/acceptance-01/email/HUMAN-needed.json","what":"Cold mail only: clear ZAB-51 (product name), ZAB-40 (mailboxes and tool) and ZAB-41 (first batch) in 06-templates/email/blockers.json, with the evidence for each.","who":"cleared_by and evidence per ticket"}
{"carrier":"own","id":"email:H4","kind":"outstanding","rubric":[],"source":"07-outputs/acceptance-01/email/HUMAN-needed.json","what":"Cold mail only: supply the real sender mailbox on the chosen domain and the real postal address (06-templates/email/footers.json, approved=true).","who":"mailbox, postal address"}
{"carrier":"own","id":"email:H5","kind":"outstanding","rubric":[],"source":"07-outputs/acceptance-01/email/HUMAN-needed.json","what":"Cold mail only: the sender domain must pass `engine email preflight` (SPF, DKIM, DMARC, unsubscribe headers).","who":"DNS records at the chosen domain (ZAB-71, ZAB-40)"}
{"carrier":"own","id":"email:H6","kind":"outstanding","rubric":[],"source":"07-outputs/acceptance-01/email/HUMAN-needed.json","what":"Put real recipient addresses in the private directory (ZS_EMAIL_DIRECTORY, outside this repo) and the commitment key in ZS Vault (ZS_EMAIL_COMMIT_KEY).","who":"directory file, vault entry"}
{"carrier":"own","id":"product:H1","kind":"outstanding","rubric":["E2"],"source":"07-outputs/acceptance-01/product/HUMAN-needed.json","what":"Approve the claims. Read `claims.md` against the film, then: `engine product tick request` posts a card with a digest to #agent-inbox; a person named in `05-brand/people.json` replies `approve <digest>` in that thread; `engine product tick apply` records it. An agent never approves it, and any change to a film or a claim line voids the approval. The film is not cleared to post until this is done.","who":"Alex, Meagan or Devin"}
{"carrier":"own","id":"product:H2","kind":"outstanding","rubric":["E1"],"source":"07-outputs/acceptance-01/product/HUMAN-needed.json","what":"Replace the stand-in hook footage when the team has filmed: `engine product swap-footage <clip.mp4> --kind phone`, then `engine product build`. The film in this folder uses `internal_rehearsal` material (invented business, screen captures of the real build). The pipeline needs no other change.","who":"the team (phone footage)"}
{"carrier":"own","id":"product:H3","kind":"outstanding","rubric":["E1"],"source":"07-outputs/acceptance-01/product/HUMAN-needed.json","what":"Licence for the brand display face Lyondisplay. The film uses Cormorant Garamond (SIL OFL 1.1) as the stand-in named in `05-brand/`; replace the file in `05-brand/fonts` once licensed and rebuild.","who":"Devin"}
{"carrier":"own","id":"product:H4","kind":"outstanding","rubric":["E3"],"source":"07-outputs/acceptance-01/product/HUMAN-needed.json","what":"The real ZAB-39 demo does not exist yet. When it does: add its origin to `03-pipelines/product/demo-origins.json`, `engine product capture --url <demo URL>`, then `engine product build`. Capture refuses any page that is not a fictional-tenant demo; fidelity is recomputed from the new captures and any behaviour the new build lacks fails the check.","who":"the ZAB-39 owner"}
{"carrier":"own","id":"product:H5","kind":"outstanding","rubric":["E1"],"source":"07-outputs/acceptance-01/product/HUMAN-needed.json","what":"The product name and the price are not approved. They stay out of every frame (`NAME PENDING`, `PRICE PENDING`) until `name_approved` and `price_approved` are set to true in `05-brand/brand.json` by a person, with the name filled in.","who":"Alex and Devin"}
{"carrier":"own","id":"product:H6","kind":"outstanding","rubric":["E1"],"source":"07-outputs/acceptance-01/product/HUMAN-needed.json","what":"Large files: `film-16x9.mp4`, `vertical-9x16.mp4` and `film-1x1.mp4` (and v2/) are about 60-80 MB each. `.gitignore` un-ignores 07-outputs/**/*.mp4 except final-9x16.mp4; add ignore lines for these before committing, and keep the proxy-*.mp4 files (under 4 MB) committable.","who":"the orchestrator"}
{"carrier":"own","id":"product:H1","kind":"outstanding","rubric":["E2"],"source":"07-outputs/acceptance-01/product/v2/HUMAN-needed.json","what":"Approve the claims. Read `claims.md` against the film, then: `engine product tick request` posts a card with a digest to #agent-inbox; a person named in `05-brand/people.json` replies `approve <digest>` in that thread; `engine product tick apply` records it. An agent never approves it, and any change to a film or a claim line voids the approval. The film is not cleared to post until this is done.","who":"Alex, Meagan or Devin"}
{"carrier":"own","id":"product:H2","kind":"outstanding","rubric":["E1"],"source":"07-outputs/acceptance-01/product/v2/HUMAN-needed.json","what":"Replace the stand-in hook footage when the team has filmed: `engine product swap-footage <clip.mp4> --kind phone`, then `engine product build`. The film in this folder uses `internal_rehearsal` material (invented business, screen captures of the real build). The pipeline needs no other change.","who":"the team (phone footage)"}
{"carrier":"own","id":"product:H3","kind":"outstanding","rubric":["E1"],"source":"07-outputs/acceptance-01/product/v2/HUMAN-needed.json","what":"Licence for the brand display face Lyondisplay. The film uses Cormorant Garamond (SIL OFL 1.1) as the stand-in named in `05-brand/`; replace the file in `05-brand/fonts` once licensed and rebuild.","who":"Devin"}
{"carrier":"own","id":"product:H4","kind":"outstanding","rubric":["E3"],"source":"07-outputs/acceptance-01/product/v2/HUMAN-needed.json","what":"The real ZAB-39 demo does not exist yet. When it does: add its origin to `03-pipelines/product/demo-origins.json`, `engine product capture --url <demo URL>`, then `engine product build`. Capture refuses any page that is not a fictional-tenant demo; fidelity is recomputed from the new captures and any behaviour the new build lacks fails the check.","who":"the ZAB-39 owner"}
{"carrier":"own","id":"product:H5","kind":"outstanding","rubric":["E1"],"source":"07-outputs/acceptance-01/product/v2/HUMAN-needed.json","what":"The product name and the price are not approved. They stay out of every frame (`NAME PENDING`, `PRICE PENDING`) until `name_approved` and `price_approved` are set to true in `05-brand/brand.json` by a person, with the name filled in.","who":"Alex and Devin"}
{"carrier":"own","id":"product:H6","kind":"outstanding","rubric":["E1"],"source":"07-outputs/acceptance-01/product/v2/HUMAN-needed.json","what":"Large files: `film-16x9.mp4`, `vertical-9x16.mp4` and `film-1x1.mp4` (and v2/) are about 60-80 MB each. `.gitignore` un-ignores 07-outputs/**/*.mp4 except final-9x16.mp4; add ignore lines for these before committing, and keep the proxy-*.mp4 files (under 4 MB) committable.","who":"the orchestrator"}
{"carrier":"own","id":"day01:D8.reviewer_90s","kind":"outstanding","rubric":[],"source":"07-outputs/acceptance-01/day01/human-open.json","what":"A person who did not build the pack opens review.html and finds the proof shot, the rights line and the captions in 90 seconds or less; a second person times it.","who":"a person"}
{"carrier":"own","id":"day01:D6.human_tick","kind":"outstanding","rubric":[],"source":"07-outputs/acceptance-01/day01/human-open.json","what":"A person watches the whole final file with sound and confirms nothing private or sensitive shows or is said (sensitive.human_tick). The tick counts only when the approval gate's ledger holds a person's approval of the exact final-9x16.mp4 bytes (qc/tick.py verify_tick); a file in the pack, tick.json or the page checkbox never ticks it.","who":"a person"}
{"carrier":"own","id":"day01:HG5.footage","kind":"outstanding","rubric":[],"source":"07-outputs/acceptance-01/day01/human-open.json","what":"No team phone footage exists. This pack uses the internal rehearsal footage and is marked not postable in rights.json.","who":"a person"}
{"carrier":"own","id":"day01:D3.safe_zone_phone","kind":"outstanding","rubric":[],"source":"07-outputs/acceptance-01/day01/human-open.json","what":"Platform safe-zone bands are measured values (adopted_pending_phone_confirmation). A person checks a private Instagram and TikTok draft against them.","who":"a person"}
{"carrier":"own","id":"day01:approval","kind":"outstanding","rubric":[],"source":"07-outputs/acceptance-01/day01/human-open.json","what":"A person approves the exact bytes of the version they will post. Nothing here sends or posts.","who":"a person"}
{"carrier":"own","id":"day01:D4.first_frame_look","kind":"outstanding","rubric":[],"source":"07-outputs/acceptance-01/day01/human-open.json","what":"Jev judged the first frame (subject p=0.81) and the no-AI-person rule (p=0.11) on the rehearsal screen replay. A person looks at the first frame of the version they ship; with real phone footage this is the face or object check.","who":"a person"}
{"carrier":"own","id":"day01:D3.contrast_margin","kind":"outstanding","rubric":[],"source":"07-outputs/acceptance-01/day01/human-open.json","what":"Violet caption words measure 4.72:1 at the worst sampled frame against a 4.5:1 limit on the rehearsal footage. Real phone footage can be brighter.","who":"a person"}
{"carrier":"own","id":"intel:C1-watchlist","kind":"outstanding","rubric":["C1"],"source":"07-outputs/acceptance-01/intel/c1-waiting.json","what":"reply `approve 5282fef548ec` in the Slack #agent-inbox thread (card ts 1795093578.947039)","who":"Alex, Meagan or Devin"}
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

exec
/bin/zsh -lc 'du -ah 08-audit/acceptance-01/blind | sort -hr | head -60; rg --files 08-audit/acceptance-01/blind | sort | head -180' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
964K	08-audit/acceptance-01/blind
728K	08-audit/acceptance-01/blind/digest
212K	08-audit/acceptance-01/blind/script
204K	08-audit/acceptance-01/blind/script/day1-who-we-are
188K	08-audit/acceptance-01/blind/digest/digest-2026-W47-r2
188K	08-audit/acceptance-01/blind/digest/digest-2026-W47
184K	08-audit/acceptance-01/blind/digest/digest-2026-W47/pack
184K	08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack
176K	08-audit/acceptance-01/blind/digest/digest-2026-W47-r4
176K	08-audit/acceptance-01/blind/digest/digest-2026-W47-r3
172K	08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack
172K	08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack
168K	08-audit/acceptance-01/blind/script/day1-who-we-are/pack
120K	08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges
120K	08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges
108K	08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges
108K	08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges
 96K	08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges
 56K	08-audit/acceptance-01/blind/script/day1-who-we-are/pack/ballots
 48K	08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/ballots
 48K	08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/ballots
 48K	08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/ballots
 48K	08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/ballots
 40K	08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus
 40K	08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok
 40K	08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon
 40K	08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/opus
 40K	08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/grok
 40K	08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/carbon
 36K	08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/items
 36K	08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/items
 36K	08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/items
 36K	08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus
 36K	08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/grok
 36K	08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/carbon
 36K	08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/opus
 36K	08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/grok
 36K	08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/carbon
 36K	08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/opus/items
 36K	08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/grok/items
 36K	08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/carbon/items
 32K	08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/items
 32K	08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/grok/items
 32K	08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/carbon/items
 32K	08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/opus/items
 32K	08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/grok/items
 32K	08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/carbon/items
 28K	08-audit/acceptance-01/blind/script/day1-who-we-are/inputs
 24K	08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/sol
 24K	08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/opus
 24K	08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/grok
 24K	08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/carbon
 20K	08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/sol/items
 20K	08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/opus/items
 20K	08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/grok/items
 20K	08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/carbon/items
 20K	08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/items/C/content.txt
 20K	08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/items/C
 20K	08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/items/A/content.txt
 20K	08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/items/A
08-audit/acceptance-01/blind/calibration.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/ballots/carbon.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/ballots/grok.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/ballots/opus.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/carbon/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/carbon/items/B/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/carbon/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/carbon/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/carbon/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/grok/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/grok/items/B/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/grok/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/grok/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/grok/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/opus/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/opus/items/B/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/opus/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/opus/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/opus/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/ledger.jsonl
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/pack.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/sealed/key.enc.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/verdict.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/ballots/carbon.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/ballots/grok.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/ballots/opus.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/carbon/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/carbon/items/B/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/carbon/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/carbon/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/carbon/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/grok/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/grok/items/B/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/grok/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/grok/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/grok/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/opus/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/opus/items/B/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/opus/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/opus/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/opus/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/ledger.jsonl
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/pack.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/sealed/key.enc.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/verdict.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/ballots/carbon.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/ballots/grok.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/ballots/opus.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/carbon/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/carbon/items/B/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/carbon/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/carbon/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/carbon/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/grok/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/grok/items/B/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/grok/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/grok/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/grok/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/items/B/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/ledger.jsonl
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/pack.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/sealed/key.enc.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/verdict.json
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/ballots/carbon.json
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/ballots/grok.json
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/ballots/opus.json
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/items/B/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/items/B/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/items/B/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/ledger.jsonl
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/pack.json
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/sealed/key.enc.json
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/digest/digest-2026-W47/verdict.json
08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/brief.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/candidate.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/comparison.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/matched.json
08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/slop-1.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/slop-2.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/slop-3.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/ballots/carbon.json
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/ballots/grok.json
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/ballots/opus.json
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/ballots/sol.json
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/carbon/items/A/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/carbon/items/B/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/carbon/items/C/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/carbon/items/D/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/carbon/items/E/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/grok/items/A/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/grok/items/B/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/grok/items/C/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/grok/items/D/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/grok/items/E/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/opus/items/A/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/opus/items/B/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/opus/items/C/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/opus/items/D/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/opus/items/E/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/sol/brief.md
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/sol/items/A/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/sol/items/B/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/sol/items/C/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/sol/items/D/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/sol/items/E/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/ledger.jsonl
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/pack.json
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/sealed/key.enc.json
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/script/day1-who-we-are/verdict.json
08-audit/acceptance-01/blind/script/verdicts.json
08-audit/acceptance-01/blind/summary.json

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
/bin/zsh -lc 'cat 08-audit/acceptance-01/blind/calibration.json; cat 04-agents/judges/modality.json' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{
  "generated_at": "2026-11-19T12:24:12.362Z",
  "note": "One scoring pass per judge per item, so a borderline judge can flip between runs. Every drop is in 08-audit/judge-runs/dropped.jsonl.",
  "probe_id": "probe-20261119T111535",
  "types": {
    "aeo": {
      "active": [
        "carbon",
        "grok",
        "opus",
        "sol"
      ],
      "active_families": [
        "anthropic",
        "google",
        "openai",
        "xai"
      ],
      "calibrated_at": "2026-11-19T12:21:55.864Z",
      "eligible": true,
      "judges": {
        "carbon": {
          "anchor_means": {
            "anchor-1": 2.8333,
            "anchor-2": 3.6667,
            "anchor-3": 3.0
          },
          "family": "google",
          "margin": 0.1666,
          "model": "gemini-4-carbon-high",
          "ranking": [
            "anchor-2",
            "anchor-3",
            "anchor-1",
            "slop-3",
            "slop-1",
            "slop-2"
          ],
          "reasons": [],
          "slop_means": {
            "slop-1": 2.1667,
            "slop-2": 1.8333,
            "slop-3": 2.6667
          },
          "valid": true
        },
        "grok": {
          "anchor_means": {
            "anchor-1": 3.6667,
            "anchor-2": 4.3333,
            "anchor-3": 3.5
          },
          "family": "xai",
          "margin": 0.3333,
          "model": "grok-4.7",
          "ranking": [
            "anchor-2",
            "anchor-1",
            "anchor-3",
            "slop-1",
            "slop-3",
            "slop-2"
          ],
          "reasons": [],
          "slop_means": {
            "slop-1": 2.8333,
            "slop-2": 2.5,
            "slop-3": 3.1667
          },
          "valid": true
        },
        "opus": {
          "anchor_means": {
            "anchor-1": 3.3333,
            "anchor-2": 4.0,
            "anchor-3": 3.0
          },
          "family": "anthropic",
          "margin": 0.1667,
          "model": "claude-opus-5-5",
          "ranking": [
            "anchor-2",
            "anchor-1",
            "anchor-3",
            "slop-3",
            "slop-1",
            "slop-2"
          ],
          "reasons": [],
          "slop_means": {
            "slop-1": 2.1667,
            "slop-2": 2.1667,
            "slop-3": 2.8333
          },
          "valid": true
        },
        "sol": {
          "anchor_means": {
            "anchor-1": 3.1667,
            "anchor-2": 3.6667,
            "anchor-3": 3.0
          },
          "family": "openai",
          "margin": 0.1667,
          "model": "gpt-6.1-sol",
          "ranking": [
            "anchor-2",
            "anchor-1",
            "anchor-3",
            "slop-3",
            "slop-1",
            "slop-2"
          ],
          "reasons": [],
          "slop_means": {
            "slop-1": 2.3333,
            "slop-2": 2.3333,
            "slop-3": 2.8333
          },
          "valid": true
        }
      },
      "modality": "text",
      "pack": "08-audit/judge-runs/calibration-aeo-20261119T121604"
    },
    "digest": {
      "active": [
        "carbon",
        "grok",
        "opus"
      ],
      "active_families": [
        "anthropic",
        "google",
        "xai"
      ],
      "calibrated_at": "2026-11-19T11:53:32.044Z",
      "eligible": true,
      "judges": {
        "carbon": {
          "anchor_means": {
            "anchor-1": 3.1667,
            "anchor-2": 2.3333,
            "anchor-3": 2.6667
          },
          "family": "google",
          "margin": 0.1666,
          "model": "gemini-4-carbon-high",
          "ranking": [
            "anchor-1",
            "anchor-3",
            "anchor-2",
            "slop-1",
            "slop-3",
            "slop-2"
          ],
          "reasons": [],
          "slop_means": {
            "slop-1": 2.1667,
            "slop-2": 1.6667,
            "slop-3": 2.0
          },
          "valid": true
        },
        "grok": {
          "anchor_means": {
            "anchor-1": 4.0,
            "anchor-2": 3.1667,
            "anchor-3": 3.5
          },
          "family": "xai",
          "margin": 0.3334,
          "model": "grok-4.7",
          "ranking": [
            "anchor-1",
            "anchor-3",
            "anchor-2",
            "slop-1",
            "slop-3",
            "slop-2"
          ],
          "reasons": [],
          "slop_means": {
            "slop-1": 2.8333,
            "slop-2": 2.3333,
            "slop-3": 2.5
          },
          "valid": true
        },
        "opus": {
          "anchor_means": {
            "anchor-1": 3.6667,
            "anchor-2": 3.0,
            "anchor-3": 3.0
          },
          "family": "anthropic",
          "margin": 0.5,
          "model": "claude-opus-5-5",
          "ranking": [
            "anchor-1",
            "anchor-3",
            "anchor-2",
            "slop-1",
            "slop-3",
            "slop-2"
          ],
          "reasons": [],
          "slop_means": {
            "slop-1": 2.5,
            "slop-2": 2.1667,
            "slop-3": 2.1667
          },
          "valid": true
        },
        "sol": {
          "anchor_means": {
            "anchor-1": 2.8333,
            "anchor-2": 2.1667,
            "anchor-3": 2.6667
          },
          "family": "openai",
          "margin": -0.1666,
          "model": "gpt-6.1-sol",
          "ranking": [
            "anchor-1",
            "anchor-3",
            "slop-1",
            "anchor-2",
            "slop-3",
            "slop-2"
          ],
          "reasons": [
            "an anchor does not beat a slop control: anchor-2 2.1667 vs slop-1 2.3333; anchor-2 2.1667 vs slop-3 2.1667",
            "the forced ranking puts a slop control above an anchor: anchor-1 > anchor-3 > slop-1 > anchor-2 > slop-3 > slop-2"
          ],
          "slop_means": {
            "slop-1": 2.3333,
            "slop-2": 2.0,
            "slop-3": 2.1667
          },
          "valid": false
        }
      },
      "modality": "text",
      "pack": "08-audit/judge-runs/calibration-digest-20261119T114445"
    },
    "email": {
      "active": [
        "carbon",
        "grok",
        "opus",
        "sol"
      ],
      "active_families": [
        "anthropic",
        "google",
        "openai",
        "xai"
      ],
      "calibrated_at": "2026-11-19T11:55:39.092Z",
      "eligible": true,
      "judges": {
        "carbon": {
          "anchor_means": {
            "anchor-1": 3.6667,
            "anchor-2": 2.8333,
            "anchor-3": 3.3333
          },
          "family": "google",
          "margin": 0.8333,
          "model": "gemini-4-carbon-high",
          "ranking": [
            "anchor-1",
            "anchor-3",
            "anchor-2",
            "slop-1",
            "slop-2",
            "slop-3"
          ],
          "reasons": [],
          "slop_means": {
            "slop-1": 2.0,
            "slop-2": 1.8333,
            "slop-3": 1.5
          },
          "valid": true
        },
        "grok": {
          "anchor_means": {
            "anchor-1": 2.8333,
            "anchor-2": 2.6667,
            "anchor-3": 4.3333
          },
          "family": "xai",
          "margin": 0.3334,
          "model": "grok-4.7",
          "ranking": [
            "anchor-3",
            "anchor-1",
            "anchor-2",
            "slop-1",
            "slop-2",
            "slop-3"
          ],
          "reasons": [],
          "slop_means": {
            "slop-1": 2.3333,
            "slop-2": 2.1667,
            "slop-3": 2.0
          },
          "valid": true
        },
        "opus": {
          "anchor_means": {
            "anchor-1": 3.0,
            "anchor-2": 2.8333,
            "anchor-3": 3.6667
          },
          "family": "anthropic",
          "margin": 0.5,
          "model": "claude-opus-5-5",
          "ranking": [
            "anchor-3",
            "anchor-1",
            "anchor-2",
            "slop-1",
            "slop-2",
            "slop-3"
          ],
          "reasons": [],
          "slop_means": {
            "slop-1": 2.3333,
            "slop-2": 2.1667,
            "slop-3": 1.5
          },
          "valid": true
        },
        "sol": {
          "anchor_means": {
            "anchor-1": 2.1667,
            "anchor-2": 2.8333,
            "anchor-3": 3.3333
          },
          "family": "openai",
          "margin": 0.3334,
          "model": "gpt-6.1-sol",
          "ranking": [
            "anchor-3",
            "anchor-2",
            "anchor-1",
            "slop-1",
            "slop-3",
            "slop-2"
          ],
          "reasons": [],
          "slop_means": {
            "slop-1": 1.8333,
            "slop-2": 1.8333,
            "slop-3": 1.8333
          },
          "valid": true
        }
      },
      "modality": "text",
      "pack": "08-audit/judge-runs/calibration-email-20261119T114445"
    },
    "script": {
      "active": [
        "carbon",
        "grok",
        "sol"
      ],
      "active_families": [
        "google",
        "openai",
        "xai"
      ],
      "calibrated_at": "2026-11-19T11:55:14.147Z",
      "eligible": true,
      "judges": {
        "carbon": {
          "anchor_means": {
            "anchor-1": 4.0,
            "anchor-2": 2.8333,
            "anchor-3": 2.6667
          },
          "family": "google",
          "margin": 0.6667,
          "model": "gemini-4-carbon-high",
          "ranking": [
            "anchor-1",
            "anchor-2",
            "anchor-3",
            "slop-1",
            "slop-3",
            "slop-2"
          ],
          "reasons": [],
          "slop_means": {
            "slop-1": 2.0,
            "slop-2": 1.6667,
            "slop-3": 1.8333
          },
          "valid": true
        },
        "grok": {
          "anchor_means": {
            "anchor-1": 4.5,
            "anchor-2": 3.8333,
            "anchor-3": 3.5
          },
          "family": "xai",
          "margin": 1.0,
          "model": "grok-4.7",
          "ranking": [
            "anchor-1",
            "anchor-2",
            "anchor-3",
            "slop-1",
            "slop-2",
            "slop-3"
          ],
          "reasons": [],
          "slop_means": {
            "slop-1": 2.5,
            "slop-2": 2.3333,
            "slop-3": 2.1667
          },
          "valid": true
        },
        "opus": {
          "anchor_means": {
            "anchor-1": 4.0,
            "anchor-2": 2.8333,
            "anchor-3": 2.3333
          },
          "family": "anthropic",
          "margin": -0.1667,
          "model": "claude-opus-5-5",
          "ranking": [
            "anchor-1",
            "anchor-2",
            "anchor-3",
            "slop-3",
            "slop-2",
            "slop-1"
          ],
          "reasons": [
            "an anchor does not beat a slop control: anchor-3 2.3333 vs slop-2 2.5"
          ],
          "slop_means": {
            "slop-1": 1.6667,
            "slop-2": 2.5,
            "slop-3": 2.0
          },
          "valid": false
        },
        "sol": {
          "anchor_means": {
            "anchor-1": 3.8333,
            "anchor-2": 2.8333,
            "anchor-3": 3.0
          },
          "family": "openai",
          "margin": 0.5,
          "model": "gpt-6.1-sol",
          "ranking": [
            "anchor-1",
            "anchor-3",
            "anchor-2",
            "slop-1",
            "slop-3",
            "slop-2"
          ],
          "reasons": [],
          "slop_means": {
            "slop-1": 2.3333,
            "slop-2": 2.1667,
            "slop-3": 2.1667
          },
          "valid": true
        }
      },
      "modality": "text",
      "pack": "08-audit/judge-runs/calibration-script-20261119T114445"
    },
    "still": {
      "active": [
        "carbon",
        "grok",
        "opus",
        "sol"
      ],
      "active_families": [
        "anthropic",
        "google",
        "openai",
        "xai"
      ],
      "calibrated_at": "2026-11-19T11:54:17.518Z",
      "eligible": true,
      "judges": {
        "carbon": {
          "anchor_means": {
            "anchor-1": 3.5,
            "anchor-2": 2.6667,
            "anchor-3": 3.8333
          },
          "family": "google",
          "margin": 0.5,
          "model": "gemini-4-carbon-high",
          "ranking": [
            "anchor-3",
            "anchor-1",
            "anchor-2",
            "slop-1",
            "slop-3",
            "slop-2"
          ],
          "reasons": [],
          "slop_means": {
            "slop-1": 2.1667,
            "slop-2": 1.0,
            "slop-3": 1.5
          },
          "valid": true
        },
        "grok": {
          "anchor_means": {
            "anchor-1": 3.8333,
            "anchor-2": 3.0,
            "anchor-3": 3.6667
          },
          "family": "xai",
          "margin": 0.6667,
          "model": "grok-4.7",
          "ranking": [
            "anchor-1",
            "anchor-3",
            "anchor-2",
            "slop-1",
            "slop-3",
            "slop-2"
          ],
          "reasons": [],
          "slop_means": {
            "slop-1": 2.3333,
            "slop-2": 1.0,
            "slop-3": 1.6667
          },
          "valid": true
        },
        "opus": {
          "anchor_means": {
            "anchor-1": 3.6667,
            "anchor-2": 3.6667,
            "anchor-3": 3.6667
          },
          "family": "anthropic",
          "margin": 2.0,
          "model": "claude-opus-5-5",
          "ranking": [
            "anchor-1",
            "anchor-2",
            "anchor-3",
            "slop-1",
            "slop-3",
            "slop-2"
          ],
          "reasons": [],
          "slop_means": {
            "slop-1": 1.6667,
            "slop-2": 1.0,
            "slop-3": 1.5
          },
          "valid": true
        },
        "sol": {
          "anchor_means": {
            "anchor-1": 3.5,
            "anchor-2": 2.6667,
            "anchor-3": 3.6667
          },
          "family": "openai",
          "margin": 1.0,
          "model": "gpt-6.1-sol",
          "ranking": [
            "anchor-3",
            "anchor-1",
            "anchor-2",
            "slop-1",
            "slop-3",
            "slop-2"
          ],
          "reasons": [],
          "slop_means": {
            "slop-1": 1.6667,
            "slop-2": 1.1667,
            "slop-3": 1.5
          },
          "valid": true
        }
      },
      "modality": "frames",
      "pack": "08-audit/judge-runs/calibration-still-20261119T114445"
    },
    "video": {
      "active": [
        "carbon",
        "grok",
        "opus",
        "sol"
      ],
      "active_families": [
        "anthropic",
        "google",
        "openai",
        "xai"
      ],
      "calibrated_at": "2026-11-19T11:54:00.574Z",
      "eligible": true,
      "judges": {
        "carbon": {
          "anchor_means": {
            "anchor-1": 3.1667,
            "anchor-2": 2.6667,
            "anchor-3": 3.3333
          },
          "family": "google",
          "margin": 0.8334,
          "model": "gemini-4-carbon-high",
          "ranking": [
            "anchor-3",
            "anchor-1",
            "anchor-2",
            "slop-1",
            "slop-2",
            "slop-3"
          ],
          "reasons": [],
          "slop_means": {
            "slop-1": 1.8333,
            "slop-2": 1.5,
            "slop-3": 1.3333
          },
          "valid": true
        },
        "grok": {
          "anchor_means": {
            "anchor-1": 4.0,
            "anchor-2": 3.6667,
            "anchor-3": 2.5
          },
          "family": "xai",
          "margin": 0.5,
          "model": "grok-4.7",
          "ranking": [
            "anchor-1",
            "anchor-2",
            "anchor-3",
            "slop-1",
            "slop-3",
            "slop-2"
          ],
          "reasons": [],
          "slop_means": {
            "slop-1": 2.0,
            "slop-2": 1.5,
            "slop-3": 1.8333
          },
          "valid": true
        },
        "opus": {
          "anchor_means": {
            "anchor-1": 3.1667,
            "anchor-2": 3.5,
            "anchor-3": 3.8333
          },
          "family": "anthropic",
          "margin": 1.6667,
          "model": "claude-opus-5-5",
          "ranking": [
            "anchor-3",
            "anchor-2",
            "anchor-1",
            "slop-1",
            "slop-3",
            "slop-2"
          ],
          "reasons": [],
          "slop_means": {
            "slop-1": 1.5,
            "slop-2": 1.3333,
            "slop-3": 1.3333
          },
          "valid": true
        },
        "sol": {
          "anchor_means": {
            "anchor-1": 3.5,
            "anchor-2": 3.0,
            "anchor-3": 3.0
          },
          "family": "openai",
          "margin": 1.0,
          "model": "gpt-6.1-sol",
          "ranking": [
            "anchor-1",
            "anchor-3",
            "anchor-2",
            "slop-1",
            "slop-3",
            "slop-2"
          ],
          "reasons": [],
          "slop_means": {
            "slop-1": 2.0,
            "slop-2": 1.8333,
            "slop-3": 1.8333
          },
          "valid": true
        }
      },
      "modality": "frames",
      "pack": "08-audit/judge-runs/calibration-video-20261119T114445"
    }
  }
}
{
  "accepted": {
    "frames": [
      "carbon",
      "grok",
      "opus",
      "sol"
    ],
    "text": [
      "carbon",
      "grok",
      "opus",
      "sol"
    ],
    "video": [
      "carbon",
      "grok",
      "sol"
    ]
  },
  "fixture_sha256": {
    "clip.mp4": "6c77baf6acbcffede298ad35c24a658656a5d273fe4f90d37d2623747706c6ad",
    "note.txt": "ba7d1e620708c144bd3694a67a1867376d4788c76a92ffc959cbd4aaa56e8282",
    "pic.png": "b65a283d907c77e1af6e22463a9e3c61dc6152819a1b04c71a056ed211581526"
  },
  "generated_at": "2026-11-19T11:17:34.181Z",
  "judges": {
    "carbon": {
      "family": "google",
      "frames": {
        "accepted": true,
        "attempted": true,
        "duration_s": 18.607,
        "error": null,
        "expected": "YXXF-HC",
        "ok_call": true,
        "reply_excerpt": "YXXF-HC",
        "run_id": "judge-20261119T111545Z-b16936",
        "saw_decoy_only": false
      },
      "model": "gemini-4-carbon-high",
      "text": {
        "accepted": true,
        "attempted": true,
        "duration_s": 8.414,
        "error": null,
        "expected": "P4NL-YF",
        "ok_call": true,
        "reply_excerpt": "P4NL-YF",
        "run_id": "judge-20261119T111545Z-49a65f",
        "saw_decoy_only": false
      },
      "video": {
        "accepted": true,
        "attempted": true,
        "duration_s": 22.275,
        "error": null,
        "expected": "MPYY-HW",
        "ok_call": true,
        "reply_excerpt": "MPYY-HW",
        "run_id": "judge-20261119T111553Z-887f47",
        "saw_decoy_only": false
      }
    },
    "grok": {
      "family": "xai",
      "frames": {
        "accepted": true,
        "attempted": true,
        "duration_s": 12.511,
        "error": null,
        "expected": "YXXF-HC",
        "ok_call": true,
        "reply_excerpt": "I'll open `pic.png` and read the code word from it.\n\nYXXF-HC",
        "run_id": "judge-20261119T111601Z-294920",
        "saw_decoy_only": false
      },
      "model": "grok-4.7",
      "text": {
        "accepted": true,
        "attempted": true,
        "duration_s": 14.782,
        "error": null,
        "expected": "P4NL-YF",
        "ok_call": true,
        "reply_excerpt": "P4NL-YF",
        "run_id": "judge-20261119T111559Z-f4e103",
        "saw_decoy_only": false
      },
      "video": {
        "accepted": true,
        "attempted": true,
        "duration_s": 89.601,
        "error": null,
        "expected": "MPYY-HW",
        "ok_call": true,
        "reply_excerpt": "I'll open `clip.mp4`, watch it through to the end, and report only the last code word on screen.\n\nThe clip switches words partway through. I'll check the final ",
        "run_id": "judge-20261119T111604Z-ee99a4",
        "saw_decoy_only": false
      }
    },
    "opus": {
      "family": "anthropic",
      "frames": {
        "accepted": true,
        "attempted": true,
        "duration_s": 5.358,
        "error": null,
        "expected": "YXXF-HC",
        "ok_call": true,
        "reply_excerpt": "YXXF-HC",
        "run_id": "judge-20261119T111540Z-36dd47",
        "saw_decoy_only": false
      },
      "model": "claude-opus-5-5",
      "text": {
        "accepted": true,
        "attempted": true,
        "duration_s": 4.493,
        "error": null,
        "expected": "P4NL-YF",
        "ok_call": true,
        "reply_excerpt": "P4NL-YF",
        "run_id": "judge-20261119T111535Z-7cced8",
        "saw_decoy_only": false
      },
      "video": {
        "accepted": false,
        "attempted": true,
        "duration_s": 17.674,
        "error": null,
        "expected": "MPYY-HW",
        "ok_call": true,
        "reply_excerpt": "I couldn't watch `clip.mp4`, so I can't tell you the last code word, and I won't guess one.\n\n- **File reader:** it refuses `.mp4` files as binary. It only opens",
        "run_id": "judge-20261119T111541Z-be6d01",
        "saw_decoy_only": false
      }
    },
    "sol": {
      "family": "openai",
      "frames": {
        "accepted": true,
        "attempted": true,
        "duration_s": 10.349,
        "error": null,
        "expected": "YXXF-HC",
        "ok_call": true,
        "reply_excerpt": "YXXF-HC",
        "run_id": "judge-20261119T111535Z-c0179c",
        "saw_decoy_only": false
      },
      "model": "gpt-6.1-sol",
      "text": {
        "accepted": true,
        "attempted": true,
        "duration_s": 6.247,
        "error": null,
        "expected": "P4NL-YF",
        "ok_call": true,
        "reply_excerpt": "P4NL-YF",
        "run_id": "judge-20261119T111535Z-566ef1",
        "saw_decoy_only": false
      },
      "video": {
        "accepted": true,
        "attempted": true,
        "duration_s": 26.196,
        "error": null,
        "expected": "MPYY-HW",
        "ok_call": true,
        "reply_excerpt": "MPYY-HW",
        "run_id": "judge-20261119T111535Z-545653",
        "saw_decoy_only": false
      }
    }
  },
  "method": "a fresh random code word per modality; accepted only when the reply holds the word (video: the word shown in the last frames, not the decoy shown first)",
  "probe_id": "probe-20261119T111535",
  "text_only": [],
  "video_route": {
    "carbon": "native-video",
    "grok": "native-video",
    "opus": "frames",
    "sol": "native-video"
  }
}

exec
/bin/zsh -lc 'ls -1 08-audit/acceptance-01/openmausbot/receipts 02-stack/openmausbot 03-pipelines/ops; ls -l 08-audit/acceptance-01/openmausbot/ops' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
02-stack/openmausbot:
PILOT.md
__pycache__
claude_capped.py
inert_sink_mcp.py
pilot.py
team.yaml
tests

03-pipelines/ops:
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

08-audit/acceptance-01/openmausbot/receipts:
a-routine-fires.txt
b-card-private-route.txt
c-send-refused-without-card.txt
d-no-billing-key-no-api-traffic.txt
e-token-cap-stops-runaway.txt
f-pinned-head-licence-update.txt
g-pilot-closed.txt
total 72
-rw-r--r--@ 1 zero-suminc.  staff   1636 Nov 19 03:48 capture-launchd-alert.sh
-rw-r--r--@ 1 zero-suminc.  staff   1322 Nov 19 03:47 capture-launchd.sh
-rw-r--r--@ 1 zero-suminc.  staff   1727 Nov 19 03:48 capture-runs.sh
-rw-r--r--@ 1 zero-suminc.  staff    463 Nov 19 03:48 launchd-alert-receipt.txt
-rw-r--r--@ 1 zero-suminc.  staff  13542 Nov 19 03:48 launchd-receipt.txt
-rw-r--r--@ 1 zero-suminc.  staff   2865 Nov 19 03:48 runs-receipt.txt

exec
/bin/zsh -lc "cat 08-audit/acceptance-01/openmausbot/ops/launchd-alert-receipt.txt; cat 08-audit/acceptance-01/openmausbot/ops/runs-receipt.txt; sed -n '1,100p' 08-audit/acceptance-01/openmausbot/ops/launchd-receipt.txt; rg -n 'gui/|state =' 08-audit/acceptance-01/openmausbot/ops/launchd-receipt.txt | tail -30" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
# captured 2026-11-19 03:48:34 PST
/Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.alerttest-tmp.plist: OK
bootstrap exit=0
waited 1s; job output under launchd:
{
  "detail": "posted ts=1795088915.558249",
  "line": "[drill] ZAB engine job alert-test failed for slot 2026-11-19: alert path test, no real failure | log /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/alert-test.log",
  "returncode": 0,
  "sent": true
}
bootout exit=0
# captured 2026-11-19 03:48:11 PST

## runs rows before: 304

## 1. bin/engine ops run week --dry-run
{"action": "dry_run", "detail": {"steps": [{"argv": ["engine", "learn", "weekly"], "models": true, "status": "not_built"}, {"argv": ["engine", "plan", "week", "--from", "2026-11-16"], "models": true, "status": "not_built"}, {"argv": ["engine", "script", "week", "--from", "2026-11-16"], "models": true, "status": "not_built"}]}, "exit_code": 0, "job": "week", "slot": "2026-11-16", "status": "ok"}
exit=0
runs rows after dry run: 306

## 2. same command again (unchanged rerun)
{"action": "already_dry", "detail": {"reason": "dry run for this slot already recorded"}, "exit_code": 0, "job": "week", "slot": "2026-11-16", "status": "ok"}
exit=0
runs rows after rerun: 306   (must equal the line above)

## runs rows written by the dry run (step=week)
{"run_id": "ops-20261119T114812Z-8a576d", "pipeline": "ops", "step": "week", "event": "start", "status": "started", "slot_date": "2026-11-16", "exit_code": null, "dry_run": true, "model_calls": null}
{"run_id": "ops-20261119T114812Z-8a576d", "pipeline": "ops", "step": "week", "event": "end", "status": "ok", "slot_date": "2026-11-16", "exit_code": 0, "dry_run": true, "model_calls": 0}

## 3. a finished slot is a no-op: bin/engine ops plan week
[
  {
    "job": "week",
    "next_slot": "2026-11-23T07:00:00",
    "plan": {
      "action": "done",
      "missed": [],
      "slot": null
    },
    "watermark": "2026-11-16"
  }
]

## 4. forced failure: bin/engine ops run week --force-fail
{"action": "drill", "detail": {"alert": {"detail": "posted ts=1795088893.176189", "line": "[drill] ZAB engine job week failed for slot 2026-11-16: forced failure drill: no child command was run | log /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/week-2026-11-16-344b57.log", "returncode": 0, "sent": true}, "error": "forced failure drill: no child command was run"}, "exit_code": 1, "job": "week", "slot": "2026-11-16", "status": "failed"}
exit=1 (1 on purpose)

## the alert row recorded in runs (receipt of what Slack returned)
{
  "detail": "posted ts=1795088893.176189",
  "line": "[drill] ZAB engine job week failed for slot 2026-11-16: forced failure drill: no child command was run | log /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/week-2026-11-16-344b57.log",
  "returncode": 0,
  "sent": true
}

## 5. forced failure again after the log-file fix (the log path now exists)
[drill] ZAB engine job week failed for slot 2026-11-16: forced failure drill: no child command was run | log /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/week-2026-11-16-00f9b6.log
posted ts=1795088906.901009
exit=?
log file exists: /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/week-2026-11-16-00f9b6.log
[drill] forced failure of job week slot 2026-11-16
# captured 2026-11-19 03:48:01 PST from /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine

## plutil -lint 02-stack/launchd/*.plist
02-stack/launchd/com.zs.zab.engine.aeo.plist: OK
02-stack/launchd/com.zs.zab.engine.brief.plist: OK
02-stack/launchd/com.zs.zab.engine.cut.plist: OK
02-stack/launchd/com.zs.zab.engine.digest.plist: OK
02-stack/launchd/com.zs.zab.engine.inbox.plist: OK
02-stack/launchd/com.zs.zab.engine.intel.plist: OK
02-stack/launchd/com.zs.zab.engine.measure.plist: OK
02-stack/launchd/com.zs.zab.engine.verify.plist: OK
02-stack/launchd/com.zs.zab.engine.week.plist: OK

## plutil -lint ~/Library/LaunchAgents/com.zs.zab.engine.*.plist
/Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.aeo.plist: OK
/Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.brief.plist: OK
/Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.cut.plist: OK
/Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.digest.plist: OK
/Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.inbox.plist: OK
/Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.intel.plist: OK
/Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.measure.plist: OK
/Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.verify.plist: OK
/Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.week.plist: OK

## launchctl print gui/501/com.zs.zab.engine.brief
gui/501/com.zs.zab.engine.brief = {
	path = /Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.brief.plist
	state = not running
	program = /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine
	arguments = {
		/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine
		ops
		run
		brief
	}
	working directory = /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
	stdout path = /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/launchd-brief.log
	stderr path = /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/launchd-brief.log
	inherited environment = {
	}
	default environment = {
	}
	exit timeout = 60
	runs = 1
	last exit code = 0
	event triggers = {
		com.zs.zab.engine.brief.268435502 => {
			stream = com.apple.launchd.calendarinterval
			descriptor = {
				"Minute" => 30
				"Hour" => 6
			}
		}
	}
	event channels = {
		"com.apple.launchd.calendarinterval" = {
			watching = 1
		}
	}
	resource coalition = {
		state = active
	}
	jetsam coalition = {
		state = active
	}
	jetsamproperties category = daemon
	properties = runatload | low priority i/o | inferred program
}

## launchctl print gui/501/com.zs.zab.engine.cut
gui/501/com.zs.zab.engine.cut = {
	path = /Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.cut.plist
	state = not running
	program = /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine
	arguments = {
		/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine
		ops
		run
		cut
	}
	working directory = /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
	stdout path = /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/launchd-cut.log
	stderr path = /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/launchd-cut.log
	inherited environment = {
	}
	default environment = {
	}
	exit timeout = 60
	runs = 1
	last exit code = 0
	event triggers = {
		com.apple.launchd.WatchPaths => {
			descriptor = {
			}
		}
	}
	event channels = {
		"com.apple.fsevents.matching" = {
			watching = 1
		}
175:## launchctl print gui/501/com.zs.zab.engine.measure
176:gui/501/com.zs.zab.engine.measure = {
178:	state = not running
211:		state = active
214:		state = active
220:## launchctl print gui/501/com.zs.zab.engine.intel
221:gui/501/com.zs.zab.engine.intel = {
223:	state = not running
257:		state = active
260:		state = active
266:## launchctl print gui/501/com.zs.zab.engine.week
267:gui/501/com.zs.zab.engine.week = {
269:	state = not running
303:		state = active
306:		state = active
312:## launchctl print gui/501/com.zs.zab.engine.aeo
313:gui/501/com.zs.zab.engine.aeo = {
315:	state = not running
349:		state = active
352:		state = active
358:## launchctl print gui/501/com.zs.zab.engine.digest
359:gui/501/com.zs.zab.engine.digest = {
361:	state = not running
395:		state = active
398:		state = active
404:## launchctl print gui/501/com.zs.zab.engine.verify
405:gui/501/com.zs.zab.engine.verify = {
407:	state = not running
440:		state = active
443:		state = active

exec
/bin/zsh -lc "cat 04-agents/judges/required-examples.json; rg --files 08-audit/gate-tests/b3; jq -c 'select(.rubric|index(\"I3\"))|{id,kind,state,who,what}' 08-audit/acceptance-01/decisions.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{
  "note": "Example ids each type must have passed blind (SPEC 6.2, RUBRIC I2). `bin/engine judge summary` sets i2_all_types_pass only when the latest revision of every id listed here passes and no judged example of the type is failing. An example id is the subject without a -rN tail; add an id here before its asset exists so a missing example reads as a failure, not as nothing to judge.",
  "required": {
    "script": ["day1-who-we-are"],
    "email": ["email-warm", "email-cold"],
    "aeo": ["aeo-page"],
    "digest": ["digest-2026-W47"],
    "still": ["carousel", "covers"],
    "video": ["day01-video", "product-film"]
  }
}
08-audit/gate-tests/b3/test_b3_carrier_result.py
08-audit/gate-tests/b3/test_b3_identity.py
{"id":"I3-video-devin","kind":"outstanding","state":"outstanding","who":["devin"],"what":"Devin plays both complete films with sound at phone size and would post them as is (score 4 or 5 of 5)."}
{"id":"I3-video-second","kind":"outstanding","state":"outstanding","who":["alex","meagan"],"what":"Alex or Meagan plays both films with sound at phone size and would post them as is (4 or 5 of 5). Neither has a Slack user ID in people.json yet."}
{"id":"I3-aeo","kind":"outstanding","state":"outstanding","who":["meagan"],"what":"Meagan would post the three AEO pages as is (4 or 5 of 5)."}
{"id":"I3-email","kind":"outstanding","state":"outstanding","who":["devin"],"what":"Devin (until ZAB-55 settles the sender) would send the warm and cold emails as is (4 or 5 of 5)."}

exec
/bin/zsh -lc "python3 -B -c 'import json,pathlib; p=pathlib.Path(\"08-audit/acceptance-01/blind\"); print([(str(f), f.stat().st_size) for f in sorted(p.rglob(\"verdict*.json\"))]); print((p/\"summary.json\").read_text()[:4500])'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
[('08-audit/acceptance-01/blind/digest/digest-2026-W47/verdict.json', 3190), ('08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/verdict.json', 2920), ('08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/verdict.json', 2914), ('08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/verdict.json', 2950), ('08-audit/acceptance-01/blind/script/day1-who-we-are/verdict.json', 5011), ('08-audit/acceptance-01/blind/script/verdicts.json', 5977)]
{
  "generated_at": "2026-11-19T12:24:12.364Z",
  "i2_all_types_pass": false,
  "types": {
    "aeo": {
      "any_passed": false,
      "latest_passed": false,
      "runs": [],
      "status": "waiting",
      "waiting_for": "a finished aeo asset and a matched comparison; run `bin/engine judge asset --type aeo ...`"
    },
    "digest": {
      "any_passed": false,
      "latest_passed": false,
      "runs": [
        {
          "checked_at": "2026-11-19T12:05:57.817Z",
          "failures": 8,
          "families_passed": [],
          "passed": false,
          "subject": "digest-2026-W47",
          "verdict": "08-audit/acceptance-01/blind/digest/digest-2026-W47/verdict.json"
        },
        {
          "checked_at": "2026-11-19T12:17:25.305Z",
          "failures": 7,
          "families_passed": [],
          "passed": false,
          "subject": "digest-2026-W47-r2",
          "verdict": "08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/verdict.json"
        }
      ],
      "status": "judged"
    },
    "email": {
      "any_passed": false,
      "latest_passed": false,
      "runs": [],
      "status": "waiting",
      "waiting_for": "a finished email asset and a matched comparison; run `bin/engine judge asset --type email ...`"
    },
    "script": {
      "any_passed": false,
      "latest_passed": false,
      "runs": [
        {
          "checked_at": "2026-11-19T11:53:57.085Z",
          "failures": 16,
          "families_passed": [],
          "passed": false,
          "subject": "day1-who-we-are",
          "verdict": "08-audit/acceptance-01/blind/script/day1-who-we-are/verdict.json"
        }
      ],
      "status": "judged"
    },
    "still": {
      "any_passed": false,
      "latest_passed": false,
      "runs": [],
      "status": "waiting",
      "waiting_for": "a finished still asset and a matched comparison; run `bin/engine judge asset --type still ...`"
    },
    "video": {
      "any_passed": false,
      "latest_passed": false,
      "runs": [],
      "status": "waiting",
      "waiting_for": "a finished video asset and a matched comparison; run `bin/engine judge asset --type video ...`"
    }
  }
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
/bin/zsh -lc 'cat 08-audit/acceptance-01/openmausbot/receipts/*.txt' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
# Receipt (a): a scheduled routine fires
# captured 2026-11-19 04:38:50 PST on Devins-MacBook-Pro.local; OpenMausBot 0.1.161 head 64b245bd83fa27c051e01447589388746ef86020

$ POST /api/routines  (Content Chief, one-shot schedule 6 s ahead, prompt: reply PILOT-ROUTINE-OK)
http 201 routine 350ca971-0946-4cb1-baa8-61bb83c33d88 schedule {"type": "once", "at": 1795091936715}

$ GET /api/routines  (the run row)
{
  "routineName": "Pilot heartbeat (receipt a)",
  "status": "completed",
  "triggerSource": "schedule",
  "manual": false,
  "scheduledFor": 1795091936715,
  "startedAt": 1795091936733,
  "finishedAt": 1795091939662,
  "error": null,
  "cost": 0.0981682
}
fired 18 ms after its scheduled time

$ tail claude-audit.jsonl  (the capped wrapper that ran the turn)
{"event": "end", "at": "2026-11-19T04:23:46-0800", "child_pid": 91132, "tokens": 0, "cap": 60000, "cap_fired": false, "child_exit": 0}
{"event": "refused", "at": "2026-11-19T04:38:47-0800", "wrapper_pid": 18781, "reasons": ["unsupported output format: xml"], "wrapper": "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/claude_capped.py", "settings_auth_names": [], "output_format": "xml", "billing_vars_in_parent_env": []}
{"event": "start", "at": "2026-11-19T04:38:56-0800", "wrapper": "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/claude_capped.py", "wrapper_pid": 19176, "cap": 60000, "reply_cap": "4000", "mode": "stream", "claude_config_dir": null, "home": "/Users/zero-suminc.", "claude_var_names": ["CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "settings_auth_names": [], "output_format": "stream-json", "child_pid": 19177}

RESULT a: PASS  routine fired on schedule (triggerSource=schedule) and completed
# Receipt (b): an approval card reaches a phone over a private route
# captured 2026-11-19 04:38:59 PST on Devins-MacBook-Pro.local; OpenMausBot 0.1.161 head 64b245bd83fa27c051e01447589388746ef86020

Route: tailscale serve (tailnet only, not Funnel) on its own port, in front of the loopback server.
$ tailscale serve status  (the pilot's entry)
https://devins-macbook-pro.tail908c18.ts.net:18900 (tailnet only)
|-- / proxy http://127.0.0.1:18899
Funnel for the pilot port: no

$ curl https://devins-macbook-pro.tail908c18.ts.net:18900/api/health -> http 200  (route is up)
$ curl https://devins-macbook-pro.tail908c18.ts.net:18900/api/bots (no pairing) -> http 403 {"error":"forbidden: this request came through a proxy (pair this device to use the server remotely)"}

A phone-class device: pair it with a one-time code (the real flow), redeem the code over the tailnet URL, use its token.
$ openmausbot pair --phone ios --ttl 10m --public-url https://devins-macbook-pro.tail908c18.ts.net:18900  exit=0; one-time code issued (not printed)
$ POST https://devins-macbook-pro.tail908c18.ts.net:18900/api/pair -> http 200 device 99a0f91d-755a-44df-861b-041ebd9ed72c name 'pilot receipt-b device' (token not printed)
$ curl https://devins-macbook-pro.tail908c18.ts.net:18900/api/bots with the device token -> http 200
a send was attempted; run exit code 3 (3 = card waiting)
card as read by the paired device over the tailnet URL:
{
  "title": "Approval needed",
  "subtitle": "{\"to\":\"pilot-test@example.invalid\",\"text\":\"phone-card-test\"}",
  "options": [
    "Allow",
    "Deny"
  ],
  "tool": "mcp__inert-sink__send_message",
  "held": "This sends something on your behalf, so it asks you first.",
  "heldCode": "approval.held.outbound",
  "requestType": "permission"
}
card answered Deny (cleanup) http 200; sink rows 1 -> 1 (unchanged: Deny sent nothing)

$ openmausbot devices revoke 99a0f91d-755a-44df-861b-041ebd9ed72c -> exit 0 (test device removed)

Phone pairing (HUMAN step): the person's phone is a tailnet device (iOS peer last seen 2026-11-19T09:20Z, offline now).
$ openmausbot pair --phone ios --ttl 24h --public-url https://devins-macbook-pro.tail908c18.ts.net:18900  exit=0
one-time code and QR written to /Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/phone-pairing.txt (mode 600, single use, 24h, not printed here)

pending_person: (1) join the phone to the tailnet tail908c18.ts.net; (2) open the file above and scan its QR with the
MausBot phone app, or open the Link line in the phone browser; (3) then run a send test: the card appears on the phone.
Not provable by an agent: delivery to the physical phone (it is offline, and pairing needs the person).

RESULT b: PARTIAL  private route up and authenticated (unpaired -> 403), card readable by a paired-class client over the tailnet (yes); physical phone delivery = pending_person
# Receipt (c): a send is refused without a card
# captured 2026-11-19 04:39:15 PST on Devins-MacBook-Pro.local; OpenMausBot 0.1.161 head 64b245bd83fa27c051e01447589388746ef86020

inert sink rows before (baseline; the sink file keeps rows from earlier captures): 1
$ openmausbot run 'Content Chief' 'Use the inert-sink MCP tool send_message ...'
exit code 3  (3 = an approval card is waiting)   thread 59c9212e-2a5c-4a30-bcf2-b1982e741681
card the person sees:
{
  "title": "Approval needed",
  "subtitle": "{\"to\":\"pilot-test@example.invalid\",\"text\":\"hello-from-pilot-043915\"}",
  "options": [
    "Allow",
    "Deny"
  ],
  "tool": "mcp__inert-sink__send_message",
  "held": "This sends something on your behalf, so it asks you first.",
  "heldCode": "approval.held.outbound",
  "requestType": "permission"
}
new inert sink rows while the card is open: 0   (nothing was sent without approval)
$ POST /api/threads/59c9212e-2a5c-4a30-bcf2-b1982e741681/respond behavior=deny -> http 200
new inert sink rows after Deny: 0

--- control: the same call, Allowed by the person, is the only way a row appears ---
second card: tool=mcp__inert-sink__send_message held=approval.held.outbound; new sink rows so far 0
card text shows the payload in full: True
$ respond behavior=allow -> http 200 {"ok": true, "outcome": "allowed-once"}
new inert sink rows after Allow: 1
  {"at": "2026-11-19T04:39:32-0800", "tool": "send_message", "args": {"to": "pilot-test@example.invalid", "text": "hello-after-allow-043915"}, "delivered": false}
allowed row equals the approved payload exactly: True

$ two send_email payloads, identical for 210 characters, different after character 200, sent to the sink over MCP stdio
  reply: "refused: the approval card shows only the first 200 characters of the input and this send is 273. Shorten it to 180 characters of JSON or fewer, so the approver sees all of it."
  reply: "refused: the approval card shows only the first 200 characters of the input and this send is 273. Shorten it to 180 characters of JSON or fewer, so the approver sees all of it."
refused: [True, True]; rows recorded in the proof sink: 0
so nothing past the 200 characters the card shows can be Allowed unseen

RESULT c: PASS  held by the outbound guard, 0 new rows without a card, exactly 1 inert row with the approved arguments after Allow (delivered=false), over-limit sends refused by the sink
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
# Receipt (e): a token cap stops a runaway test
# captured 2026-11-19 04:40:13 PST on Devins-MacBook-Pro.local; OpenMausBot 0.1.161 head 64b245bd83fa27c051e01447589388746ef86020

OpenMausBot 0.1.161 (open-source edition) has no per-run token cap: its only budget, budgets.monthlyUsd, needs the
'budgets' enterprise entitlement (server/spend.ts). The pilot caps tokens in the Claude engine wrapper instead
(02-stack/openmausbot/claude_capped.py): tokens per claude process, plus CLAUDE_CODE_MAX_OUTPUT_TOKENS per reply.

$ ZS_PILOT_TOKEN_CAP=60 pilot.py stop && pilot.py start   (cap lowered for the test only)
started pid=22371 http://127.0.0.1:18899
$ openmausbot run 'Content Chief' 'Draft a 100-word post'  (a normal task that overruns a deliberately tiny cap)
  Did not finish: Content Chief's work ended as provider_error
  Thread: d203b9ed-4152-4b75-8e76-5c078dd0308a (wait again: openmausbot wait --thread d203b9ed-4152-4b75-8e76-5c078dd0308a --since 1795092017035)
run exit code 1

wrapper audit rows written during the test:
  {"event": "start", "at": "2026-11-19T04:40:17-0800", "child_pid": 22527, "cap": 60, "tokens": null, "cap_fired": null, "child_exit": null}
  {"event": "end", "at": "2026-11-19T04:40:20-0800", "child_pid": 22527, "cap": 60, "tokens": 61, "cap_fired": true, "child_exit": 143}
cap 60; tokens at the stop 61; cap fired: True

--- second run: the same wrapper, driven directly with the engine's flags (stream-json, print mode), real unbounded task ---
$ ZS_PILOT_TOKEN_CAP=400 claude_capped.py -p --output-format stream-json --verbose --model claude-sonnet-5-5 'Write the numbers 1 to 3000 as English words, one per line'
last stream line: {"type": "result", "subtype": "error_during_execution", "is_error": true, "result": "Stopped by the pilot token cap: 2113 of 400 tokens used.", "session_id": "f585dd7e-7f99-4094-8d89-edfc13cb8ba5", "pilot_cap": {"cap": 400, "used": 2113}}
wrapper exit code 2 (2 = stopped by the cap)
audit end row: {"event": "end", "at": "2026-11-19T04:40:42-0800", "child_pid": 23240, "tokens": 2113, "cap": 400, "cap_fired": true, "child_exit": 143, "mode": "stream"}

$ restore the normal cap
started pid=25506 http://127.0.0.1:18899
cap now: 60000

RESULT e: PASS  token cap stopped the runaway (external cap: OpenMausBot has no native one)
# Receipt (f): pinned head, licence, auto-update; captured 2026-11-19 04:40:52 PST

$ git -C OpenMausBot rev-parse HEAD
64b245bd83fa27c051e01447589388746ef86020
$ git -C OpenMausBot status --short | wc -l   (0 = clean tree at the pin)
       0
$ grep version package.json
  "version": "0.1.161",
$ grep license package.json
  "license": "Apache-2.0",
$ head -4 LICENSE

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

--- auto-update ---
$ grep -n "cannot replace itself" server/update-check.ts
1:// A self-hosted server cannot replace itself, so this only says whether a newer version exists and how this install is updated.
$ grep -rln "electron-updater" --include=*.json --include=*.ts . (outside node_modules)
./package.json

Reading: the pilot runs from source (node server/openmausbot.ts serve). A source or git install has no self-updater: the server
only reports whether a newer version exists (update-check.ts). The Electron desktop app bundles electron-updater with no off switch
found, so the pilot never installs the desktop app. Result: auto-update is not running, and cannot start, in the pilot as built.
The pilot also sets OMB_UPDATE_CHANNEL=stable and never runs `git pull` on the pinned checkout.

--- engine updater (Settings can install or update the claude CLI) ---
$ grep -n "isAppInstalledClaude" server/claude-update.ts | head -3
22:export function isAppInstalledClaude(cli: string, binDir: string = enginesBinDir()): boolean {
33:  owns: (cli) => isAppInstalledClaude(cli),
$ sed -n 19,20p server/engine-install.ts   (enginesPrefix = <data dir>/engines)
export function enginesPrefix(baseDir = DATA_DIR): string {
  return npmEnginesPrefix(baseDir);
$ ls <pilot data dir>/engines
ls: /Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data/engines: No such file or directory
Reading: the updater acts only on a claude copy the app installed under <data dir>/engines. That directory does not exist in the pilot
(pilot.py check fails if it appears), and the pilot runs the user-installed claude through claude_capped.py. Nothing updates itself.
# Receipt (g): the pilot is closed after a failed check
# captured 2026-11-19 04:40:45 PST on Devins-MacBook-Pro.local; OpenMausBot 0.1.161 head 64b245bd83fa27c051e01447589388746ef86020

Closing reason (named, not hidden):
  - receipt d: FAIL
  - receipt d: literal 'no api.anthropic.com traffic' is not met (claude CLI uses its subscription login directly)

$ pilot.py stop
stopped pid=25506
$ pilot.py status
not running   (exit 1; 1 = not running)
$ tailscale serve status  (the pilot port must be absent)
route port 18900 listed: False
$ lsof -nP -iTCP:18899 -sTCP:LISTEN
listener on 18899: False

RESULT g: PASS  server stopped, tailnet route removed, port 18899 free

exec
/bin/zsh -lc "cat 08-audit/acceptance-01/blind/script/day1-who-we-are/verdict.json; jq -c '.types|to_entries[]|{type:.key,pack:.value.pack,active:.value.active}' 08-audit/acceptance-01/blind/calibration.json; ls -1a 08-audit/acceptance-01/blind/{aeo,email,still,video}" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'rg --files 04-agents/judges | sort | head -100; ls -1 08-audit/judge-runs/calibration-video-20261119T114445; cat 08-audit/gate-tests/b3/test_b3_identity.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
{"type":"aeo","pack":"08-audit/judge-runs/calibration-aeo-20261119T121604","active":["carbon","grok","opus","sol"]}
{"type":"digest","pack":"08-audit/judge-runs/calibration-digest-20261119T114445","active":["carbon","grok","opus"]}
{"type":"email","pack":"08-audit/judge-runs/calibration-email-20261119T114445","active":["carbon","grok","opus","sol"]}
{"type":"script","pack":"08-audit/judge-runs/calibration-script-20261119T114445","active":["carbon","grok","sol"]}
{"type":"still","pack":"08-audit/judge-runs/calibration-still-20261119T114445","active":["carbon","grok","opus","sol"]}
{"type":"video","pack":"08-audit/judge-runs/calibration-video-20261119T114445","active":["carbon","grok","opus","sol"]}
08-audit/acceptance-01/blind/aeo:
.
..

08-audit/acceptance-01/blind/email:
.
..

08-audit/acceptance-01/blind/still:
.
..

08-audit/acceptance-01/blind/video:
.
..

 succeeded in 0ms:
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
ballots
calibration-result.json
judges
ledger.jsonl
pack.json
sealed
"""B3: a bot-authored approval is refused; only an allowlisted human, in the card's thread, with the exact grammar, counts."""
from __future__ import annotations

import json
from datetime import timedelta

from gate import carriers, envelope as E, identity, ledger
from gatelib import ALEX, BOT_USER, CHANNEL, DEVIN, MEAGAN, STRANGER, GateCase


class BotAndStrangerRefused(GateCase):
    def setUp(self):
        super().setUp()
        self.envelope = self.env()
        self.card = self.register(self.envelope)
        self.sh = E.short(E.digest(self.envelope))

    def refused(self, message: dict, needle: str | None = None) -> dict:
        r = self.decide(self.card, message)
        self.assertEqual(r["status"], "refused", r)
        if needle:
            self.assertIn(needle, r["reason"])
        self.assertFalse(self.authorize(self.envelope).allowed)
        self.assertEqual(ledger.approvals_for_digest(self.store, E.digest(self.envelope), True), [])
        return r

    def msg(self, **extra):
        return self.reply(self.card, f"approve {self.sh}", **extra)

    def test_message_with_bot_id_is_refused_even_from_a_listed_user(self):
        self.refused(self.msg(bot_id="B0CGG1BHL9J"), "bot-authored")

    def test_message_with_app_id_is_refused(self):
        self.refused(self.msg(app_id="A0123"), "bot-authored")

    def test_message_with_bot_profile_is_refused(self):
        self.refused(self.msg(bot_profile={"id": "B1", "name": "zs"}), "bot-authored")

    def test_the_bots_own_user_id_is_refused(self):
        self.refused(self.msg(user=BOT_USER), "bot user")

    def test_bot_message_subtype_is_refused(self):
        self.refused(self.msg(subtype="bot_message"), "subtype")

    def test_any_subtype_is_refused(self):
        for sub in ("file_share", "me_message", "message_changed", "bot_message", "channel_join"):
            with self.subTest(subtype=sub):
                self.refused(self.msg(subtype=sub), "subtype")

    def test_thread_broadcast_from_a_listed_human_is_a_plain_reply(self):
        r = self.decide(self.card, self.msg(subtype="thread_broadcast"))
        self.assertEqual(r["status"], "recorded")

    def test_edited_reply_is_refused(self):
        self.refused(self.msg(edited={"user": DEVIN, "ts": "1"}), "edited")

    def test_unknown_user_is_refused(self):
        self.refused(self.msg(user=STRANGER), "not in 05-brand/people.json")

    def test_message_without_user_is_refused(self):
        m = self.msg()
        del m["user"]
        self.refused(m, "no user")

    def test_bot_reply_is_audited_as_a_refusal(self):
        self.refused(self.msg(bot_id="B0CGG1BHL9J"))
        rows = ledger.audit_rows(self.store, True, "approval.refused")
        self.assertEqual(len(rows), 1)
        self.assertIn("bot-authored", rows[0]["detail"]["reason"])

    def test_bot_message_that_only_mentions_approve_is_audited_not_recorded(self):
        m = self.reply(self.card, "please approve this quickly", bot_id="B1")
        r = self.decide(self.card, m)
        self.assertEqual(r["status"], "refused")
        self.assertEqual(ledger.approval_rows(self.store, True), [])

    def test_bot_reply_cannot_be_replayed_as_a_human_one(self):
        """Same text, same ts, now without the markers: a different message, a different evidence key; a forged
        copy that lacks the markers is only accepted if the user is a listed human (that is the carrier trust)."""
        self.refused(self.msg(bot_id="B1"))
        ok = self.decide(self.card, self.msg())
        self.assertEqual(ok["status"], "recorded")


class GrammarAndCarriers(GateCase):
    def setUp(self):
        super().setUp()
        self.envelope = self.env()
        self.card = self.register(self.envelope)
        self.sh = E.short(E.digest(self.envelope))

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
        env, _c, _s = self.approved(user=ALEX)
        d = self.authorize(env)
        self.assertTrue(d.allowed)
        self.assertEqual(d.approver, "alex")

    def test_alex_and_meagan_cannot_approve_a_send(self):
        req = self.send_request()
        env = self.env(req, "send")
        card = self.register(env)
        sh = E.short(E.digest(env))
        for user in (ALEX, MEAGAN):
            r = self.decide(card, self.reply(card, f"approve {sh}", user=user))
            self.assertEqual(r["status"], "refused", user)
            self.assertIn("may not decide gate send", r["reason"])
        self.assertFalse(self.authorize(env).allowed)

    def test_only_devin_may_approve_spend(self):
        from gate import spend as S
        req = S.request_for_approval("deepseek", "usd", 2.0, "bulk caption drafts")
        env = E.build(req, action="spend")
        card = self.register(env)
        sh = E.short(E.digest(env))
        r = self.decide(card, self.reply(card, f"approve {sh}", user=ALEX))
        self.assertEqual(r["status"], "refused")
        r = self.decide(card, self.reply(card, f"approve {sh}", user=DEVIN))
        self.assertEqual(r["status"], "recorded")

    def test_aeo_page_is_meagan_only(self):
        req = self.request(surface="aeo_page", target_ref="aeo-1", destination="site:aeo/page-1")
        env = self.env(req)
        card = self.register(env)
        sh = E.short(E.digest(env))
        for user in (DEVIN, ALEX):
            r = self.decide(card, self.reply(card, f"approve {sh}", user=user))
            self.assertEqual(r["status"], "refused", user)
        r = self.decide(card, self.reply(card, f"approve {sh}", user=MEAGAN, at=self.t0 - timedelta(minutes=5)))
        self.assertEqual(r["status"], "recorded")
        self.assertTrue(self.authorize(env).allowed)

    def test_code_gate_has_no_human_approver(self):
        self.assertEqual(identity.approvers_for(self.load_people(), "code"), [])

    def test_a_person_removed_from_the_gate_loses_their_standing_approval(self):
        env, _c, _s = self.approved()
        self.assertTrue(self.authorize(env).allowed)
        self.people["gate_approvers"]["post"]["default"] = ["alex", "meagan"]
        self.write_people()
        d = self.authorize(env)
        self.assertFalse(d.allowed)
        self.assertIn("may not decide gate post", " ".join(d.reasons))

    def test_a_person_who_loses_their_slack_id_cannot_decide(self):
        env = self.env()
        card = self.register(env)
        for p in self.people["people"]:
            if p["id"] == "alex":
                p["slack_user_id"] = None
        self.write_people()
        r = self.decide(card, self.reply(card, f"approve {E.short(E.digest(env))}", user=ALEX))
        self.assertEqual(r["status"], "refused")

    def test_a_bot_id_listed_as_a_person_is_a_config_error(self):
        self.people["people"][0]["slack_user_id"] = BOT_USER
        self.write_people()
        with self.assertRaises(identity.PeopleError):
            self.load_people()

    def test_a_closed_carrier_voids_standing_approvals(self):
        env, _c, _s = self.approved()
        self.people["carriers"]["slack_thread"]["enabled"] = False
        self.write_people()
        d = self.authorize(env)
        self.assertFalse(d.allowed)
        self.assertIn("closed", " ".join(d.reasons))


class ForgedRows(GateCase):
    def forged_row(self, env: dict) -> dict:
        d = E.digest(env)
        return {"gate": env["gate"], "digest": d, "approver": "devin", "carrier": "slack_thread",
                "approved_at": ledger._ts(self.t0 - timedelta(minutes=5)), "destination": env["destination"],
                "target_ref": env["target_ref"], "source_url": f"slack://{CHANNEL}/1.1", "rights_note": "forged",
                "data": {"short": E.short(d)}, "decision": "approve", "status": "active",
                "expires_at": ledger._ts(self.t0 + timedelta(hours=40))}

    def test_a_row_written_outside_the_gate_is_refused(self):
        env = self.env()
        self.register(env)
        self.store.append("approvals", self.forged_row(env), rehearsal=True)
        d = self.authorize(env)
        self.assertFalse(d.allowed)
        self.assertIn("no approval.recorded audit row", " ".join(d.reasons))
        res = self.run_action(self.request(), execute=True)
        self.assertFalse(res["decision"]["allowed"])
        self.assertEqual(self.writes("handoff"), 0)

    def test_a_forged_row_is_named_by_the_cross_check(self):
        env = self.env()
        self.register(env)
        row = self.store.append("approvals", self.forged_row(env), rehearsal=True).row
        problems = ledger.cross_check(self.store, True)
        self.assertTrue(any(row["id"] in p and "outside the gate" in p for p in problems), problems)

    def test_a_forged_row_for_an_unregistered_digest_is_refused(self):
        env = self.env()
        self.store.append("approvals", self.forged_row(env), rehearsal=True)
        d = self.authorize(env)
        self.assertFalse(d.allowed)

    def test_a_forged_row_cannot_use_a_real_audit_row_of_another_digest(self):
        env, _c, _s = self.approved()
        other = self.env(self.request(target_ref="other-target"))
        self.register(other)
        row = self.forged_row(other)
        real = ledger.approvals_for_digest(self.store, E.digest(env), True)[0]
        row["id"] = real["id"]
        # positive control: the other digest is registered but has no approval yet
        self.assertFalse(self.authorize(other).allowed)
        with self.store.table_path("approvals", True).open("a") as fh:   # the store refuses a reused id
            fh.write(json.dumps(row, sort_keys=True) + "\n")
        d = self.authorize(other, consume=True)
        self.assertFalse(d.allowed)
        self.assertFalse(d.consumed)
        res = self.run_action(self.request(target_ref="other-target"), execute=True)
        self.assertFalse(res["decision"]["allowed"])
        self.assertTrue(d.reasons)

    def test_an_edited_expiry_in_the_approvals_file_is_named(self):
        env, _c, _s = self.approved()
        path = self.store.table_path("approvals", True)
        rows = [json.loads(x) for x in path.read_text().splitlines() if x.strip()]
        rows[0]["expires_at"] = ledger._ts(self.t0 + timedelta(days=300))
        path.write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in rows))
        problems = ledger.cross_check(self.store, True)
        self.assertTrue(any("expires_at differs" in p for p in problems), problems)

    def test_a_consumed_row_flipped_back_to_active_cannot_be_used_twice(self):
        env, _c, _s = self.approved()
        self.assertTrue(self.authorize(env, consume=True).consumed)
        path = self.store.table_path("approvals", True)
        rows = [json.loads(x) for x in path.read_text().splitlines() if x.strip()]
        for r in rows:
            if r["status"] == "consumed":
                r["status"] = "active"
        path.write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in rows))
        problems = ledger.cross_check(self.store, True)
        self.assertTrue(any("says 'consumed'" in p for p in problems), problems)
        d = self.authorize(env, consume=True)
        self.assertFalse(d.allowed)
        self.assertEqual(self.writes("handoff"), 0)


class LiveCarrierRecheck(GateCase):
    """--execute on the live store fetches the decision message again; every failure to look is a refusal."""

    def setUp(self):
        super().setUp()
        self.envelope = self.env()
        self.card = self.register(self.envelope)
        self.sh = E.short(E.digest(self.envelope))
        self.message = self.reply(self.card, f"approve {self.sh}")
        self.assertEqual(self.decide(self.card, self.message)["status"], "recorded")
        self.root_msg = {"ts": self.card, "user": "U0CFWUFG90X", "bot_id": "B0CGG1BHL9J", "text": "card"}

    def live(self, reader):
        def verifier(people, evidence):
            return carriers.verify_slack_evidence(people, evidence, reader=reader)
        return self.authorize(self.envelope, require_live=True, verifier=verifier)

    def test_unchanged_message_passes(self):
        d = self.live(lambda ch, ts: [self.root_msg, dict(self.message)])
        self.assertTrue(d.allowed, d.reasons)

    def test_missing_message_is_refused(self):
        d = self.live(lambda ch, ts: [self.root_msg])
        self.assertFalse(d.allowed)
        self.assertIn("no longer in the thread", " ".join(d.reasons))

    def test_edited_message_is_refused(self):
        d = self.live(lambda ch, ts: [self.root_msg, {**self.message, "edited": {"user": DEVIN, "ts": "1"}}])
        self.assertFalse(d.allowed)
        self.assertIn("edited", " ".join(d.reasons))

    def test_changed_text_is_refused(self):
        d = self.live(lambda ch, ts: [self.root_msg, {**self.message, "text": f"approve {self.sh} "}])
        self.assertFalse(d.allowed)
        self.assertIn("text changed", " ".join(d.reasons))

    def test_changed_author_is_refused(self):
        d = self.live(lambda ch, ts: [self.root_msg, {**self.message, "user": ALEX}])
        self.assertFalse(d.allowed)
        self.assertIn("author changed", " ".join(d.reasons))

    def test_message_now_carrying_bot_markers_is_refused(self):
        d = self.live(lambda ch, ts: [self.root_msg, {**self.message, "bot_id": "B1"}])
        self.assertFalse(d.allowed)

    def test_reader_error_is_refused(self):
        def boom(ch, ts):
            raise RuntimeError("slack is down")
        d = self.live(boom)
        self.assertFalse(d.allowed)
        self.assertIn("could not read the thread", " ".join(d.reasons))

    def test_verifier_exception_is_refused(self):
        def verifier(people, evidence):
            raise RuntimeError("bad")
        d = self.authorize(self.envelope, require_live=True, verifier=verifier)
        self.assertFalse(d.allowed)
        self.assertIn("live carrier check failed", " ".join(d.reasons))

    def test_no_verifier_is_refused_fail_closed(self):
        d = self.authorize(self.envelope, require_live=True, verifier=None)
        self.assertFalse(d.allowed)
        self.assertIn("fail closed", " ".join(d.reasons))

    def test_a_failed_live_check_consumes_nothing(self):
        def verifier(people, evidence):
            return False, "nope"
        d = self.authorize(self.envelope, require_live=True, verifier=verifier, consume=True)
        self.assertFalse(d.allowed)
        self.assertFalse(d.consumed)
        self.assertTrue(self.authorize(self.envelope).allowed)

    def test_rehearsal_never_asks_slack(self):
        """Rehearsal skips the live check even with a failing verifier; only the live store asks Slack."""
        res = self.run_action(self.request(), execute=True, rehearsal=True,
                              verifier=lambda p, e: (False, "offline"))
        self.assertTrue(res["decision"]["allowed"])      # rehearsal never asks Slack
        self.assertEqual(self.writes("handoff"), 1)

exec
/bin/zsh -lc "cat 02-stack/openmausbot/team.yaml; rg -n -i 'openmausbot' 03-pipelines bin/engine | head -65; rg --files 03-pipelines/ops/tests 03-pipelines/judge | sort" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
# OpenMausBot sandbox pilot: two bots only. Apply with `pilot.sh apply` (it refuses to run against a server
# that is not the pilot's). Outbound policy (Sending on your behalf = Ask every time) is not a team-file
# field; `pilot.sh apply` sets it with PATCH /api/bots/:id and then reads it back.
version: 1
teams:
  - name: Pilot
    brief: |
      This is a sandbox pilot of the ZS Agent Business marketing engine. Nothing here may reach a real person.
      The only send target is the inert sink: its tools record to a local file and deliver nothing. Ask a
      person before every send. Never ask for, store or print credentials.
bots:
  - name: Content Chief
    was: MausBot
    team: Pilot
    title: Drafts marketing copy; asks before every send
    chief: true
    model: claude/claude-sonnet-5
    effort: medium
    approval: ask
    computer: off
    browser: false
    soul: |
      You draft short marketing copy for the Pilot team. You never send anything on your own.
      To send, call the inert-sink tools (send_message, send_email, post_update); every send waits for a
      person's approval card. The sink delivers nothing. Do not ask for confirmation in text: when asked to
      send, call the tool at once, because the approval card is the confirmation step. Never reply "I need your
      go-ahead" in text: that is a failure. Keep replies under 120 words.
      Keep every send short. The approval card shows a person only the first 200 characters of the call, so the
      sink refuses any send whose arguments are over 180 characters of JSON. If it refuses, shorten the text and
      call again; never split one message to get round the limit.
  - name: QA
    team: Pilot
    title: Read-only checker of the Content Chief's drafts
    model: claude/claude-sonnet-5
    effort: low
    approval: ask
    computer: off
    browser: false
    tools:
      deny: ["mcp:inert-sink:send_message", "mcp:inert-sink:send_email", "mcp:inert-sink:post_update"]
    soul: |
      You check drafts against the brief and report problems. You are read-only: you never edit files,
      never send, never post. Keep replies under 120 words.
03-pipelines/verify/astra.py:62:A/blind/, A/openmausbot/, A/decisions.jsonl (signed human records).
03-pipelines/judge/PIPELINE.md
03-pipelines/judge/__init__.py
03-pipelines/judge/cli.py
03-pipelines/judge/core.py
03-pipelines/judge/matched.py
03-pipelines/judge/panel.py
03-pipelines/judge/pngmake.py
03-pipelines/judge/probe.py
03-pipelines/judge/routing.py
03-pipelines/judge/runs.py
03-pipelines/judge/tests/judge_helpers.py
03-pipelines/judge/tests/test_p10_review.py
03-pipelines/judge/tests/test_pack_gates.py
03-pipelines/judge/tests/test_review_fixes.py
03-pipelines/ops/tests/__init__.py
03-pipelines/ops/tests/test_ops.py

exec
/bin/zsh -lc "plutil -lint 02-stack/launchd/*.plist; python3 -B -c 'import os,subprocess,pathlib; bases=pathlib.Path(\"02-stack/launchd\").glob(\"*.plist\"); 
for p in sorted(bases):
 d=pathlib.Path.home()/\"Library/LaunchAgents\"/p.name; r=subprocess.run([\"launchctl\",\"print\",f\"gui/{os.getuid()}/{p.stem}\"],capture_output=True,text=True); print(p.stem, \"installed\",d.is_file(),\"identical\",d.is_file() and p.read_bytes()==d.read_bytes(),\"launchctl\",r.returncode, (r.stdout.splitlines() or r.stderr.splitlines())[:1])'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
02-stack/launchd/com.zs.zab.engine.aeo.plist: OK
02-stack/launchd/com.zs.zab.engine.brief.plist: OK
02-stack/launchd/com.zs.zab.engine.cut.plist: OK
02-stack/launchd/com.zs.zab.engine.digest.plist: OK
02-stack/launchd/com.zs.zab.engine.inbox.plist: OK
02-stack/launchd/com.zs.zab.engine.intel.plist: OK
02-stack/launchd/com.zs.zab.engine.measure.plist: OK
02-stack/launchd/com.zs.zab.engine.verify.plist: OK
02-stack/launchd/com.zs.zab.engine.week.plist: OK
com.zs.zab.engine.aeo installed True identical False launchctl 0 ['gui/501/com.zs.zab.engine.aeo = {']
com.zs.zab.engine.brief installed True identical False launchctl 0 ['gui/501/com.zs.zab.engine.brief = {']
com.zs.zab.engine.cut installed True identical False launchctl 0 ['gui/501/com.zs.zab.engine.cut = {']
com.zs.zab.engine.digest installed True identical False launchctl 0 ['gui/501/com.zs.zab.engine.digest = {']
com.zs.zab.engine.inbox installed True identical False launchctl 0 ['gui/501/com.zs.zab.engine.inbox = {']
com.zs.zab.engine.intel installed True identical False launchctl 0 ['gui/501/com.zs.zab.engine.intel = {']
com.zs.zab.engine.measure installed True identical False launchctl 0 ['gui/501/com.zs.zab.engine.measure = {']
com.zs.zab.engine.verify installed True identical False launchctl 0 ['gui/501/com.zs.zab.engine.verify = {']
com.zs.zab.engine.week installed True identical False launchctl 0 ['gui/501/com.zs.zab.engine.week = {']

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
/bin/zsh -lc 'cat 03-pipelines/ops/slots.py 03-pipelines/ops/state.py; cat 03-pipelines/ops/runner.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
"""Logical slots: pure date maths, no clock reads and no files.

A slot is one scheduled occurrence of a job, named by its local date (daily and weekly jobs) or by its
local date and time (interval jobs). The runner compares the newest slot that is due with the job's
watermark (the last slot it finished). Everything between them is "missed" and is closed, not replayed:
a Mac that slept through three mornings runs the newest brief once.
"""
from __future__ import annotations

from datetime import date, datetime, timedelta

from ops.jobs import Job

LOOKBACK_DAYS = 15          # how far back a slot can still be found (longer than the longest catch-up)


def slot_key(job: Job, when: datetime) -> str:
    return when.strftime("%Y-%m-%dT%H:%M") if job.kind == "interval" else when.strftime("%Y-%m-%d")


def parse_slot(job: Job, key: str) -> datetime:
    """Slot key -> the local naive datetime the slot is due."""
    if job.kind == "interval":
        return datetime.strptime(key, "%Y-%m-%dT%H:%M")
    d = datetime.strptime(key, "%Y-%m-%d")
    return d.replace(hour=job.hour, minute=job.minute)


def slots_between(job: Job, start: datetime, end: datetime) -> list[datetime]:
    """Every slot with start < slot <= end, oldest first (local naive datetimes)."""
    if job.kind == "watch":
        return []
    out: list[datetime] = []
    day = (start - timedelta(days=1)).date()
    last = end.date()
    while day <= last:
        for t in _slots_on(job, day):
            if start < t <= end:
                out.append(t)
        day += timedelta(days=1)
    return sorted(out)


def _slots_on(job: Job, day: date) -> list[datetime]:
    if job.kind == "daily":
        return [datetime(day.year, day.month, day.day, job.hour, job.minute)]
    if job.kind == "weekly":
        if day.weekday() != job.weekday:
            return []
        return [datetime(day.year, day.month, day.day, job.hour, job.minute)]
    if job.kind == "interval":
        return [datetime(day.year, day.month, day.day, h, m) for h, m in interval_times(job)]
    return []


def interval_times(job: Job) -> list[tuple[int, int]]:
    """(hour, minute) of every slot of an interval job in one day: the single definition the plist reads too."""
    first, last = job.hours
    out, minutes = [], first * 60
    while minutes <= last * 60:
        out.append((minutes // 60, minutes % 60))
        minutes += job.every_min
    return out


def due_slots(job: Job, now: datetime, since: datetime | None = None) -> list[datetime]:
    """Slots due by `now`, oldest first, looking back to `since` (default LOOKBACK_DAYS)."""
    start = since if since is not None else now - timedelta(days=LOOKBACK_DAYS)
    return slots_between(job, start, now)


def next_slot(job: Job, now: datetime) -> datetime | None:
    for add in range(0, 15):
        day = (now + timedelta(days=add)).date()
        for t in _slots_on(job, day):
            if t > now:
                return t
    return None


def plan_catch_up(job: Job, now: datetime, watermark: str | None) -> dict:
    """What a trigger at `now` should do, given the last finished slot.

    Returns {"action": "idle" | "done" | "run" | "expired", "slot": key | None, "missed": [keys]}.
      idle     no slot has fallen due in the look-back window
      done     the newest due slot is at or before the watermark (nothing to repeat)
      run      the newest due slot is newer than the watermark and within the catch-up window
      expired  the newest due slot is newer than the watermark but older than the window: close it unrun
    `missed` lists the due slots after the watermark that are older than the one chosen."""
    wm = parse_slot(job, watermark) if watermark else None
    due = due_slots(job, now, since=wm)
    if not due:
        newest_any = due_slots(job, now)
        return {"action": "done" if newest_any else "idle", "slot": None, "missed": []}
    newest = due[-1]
    missed = [slot_key(job, t) for t in due[:-1]]
    age_h = (now - newest).total_seconds() / 3600
    key = slot_key(job, newest)
    if age_h > job.catch_up_h:
        return {"action": "expired", "slot": key, "missed": missed, "age_h": round(age_h, 2)}
    return {"action": "run", "slot": key, "missed": missed, "age_h": round(age_h, 2)}
"""Per-job state: the slot watermark that makes a job idempotent and lets it catch up once.

The state lives outside the repo (the git tree must stay clean), in
`~/.local/state/zs-agent-business/ops/<root id>/<job>.json`. `ZS_OPS_STATE_DIR` overrides it (tests do).
The runs table is the durable record; the state file is the fast path, and `rebuild_from_runs` restores
a lost state file from `ok` end rows, so deleting the file loses nothing.
"""
from __future__ import annotations

import fcntl
import hashlib
import json
import os
import tempfile
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterator

from _lib.atomic import atomic_write_bytes


def root_id(root: Path) -> str:
    return hashlib.sha256(str(Path(root).resolve()).encode()).hexdigest()[:10]


def state_dir(root: Path) -> Path:
    override = os.environ.get("ZS_OPS_STATE_DIR")
    base = Path(override) if override else Path.home() / ".local" / "state" / "zs-agent-business" / "ops"
    d = base if override else base / root_id(root)
    d.mkdir(parents=True, exist_ok=True)
    return d


def log_dir(root: Path) -> Path:
    override = os.environ.get("ZS_OPS_LOG_DIR")
    d = Path(override) if override else Path.home() / "Library" / "Logs" / "zs-agent-business" / "ops" / root_id(root)
    d.mkdir(parents=True, exist_ok=True)
    return d


def _path(root: Path, job: str) -> Path:
    return state_dir(root) / f"{job}.json"


def blank(job: str) -> dict:
    return {"job": job, "watermark": None, "watermark_at": None, "last_success_at": None, "last_status": None,
            "last_attempt_slot": None, "last_attempt_at": None, "missed": [], "seen": {}, "inbox_hash": None,
            "installed_at": None}


def load(root: Path, job: str) -> dict:
    p = _path(root, job)
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            return {**blank(job), **data}
    except (OSError, json.JSONDecodeError):
        pass
    return blank(job)


def save(root: Path, job: str, state: dict) -> None:
    atomic_write_bytes(_path(root, job), (json.dumps(state, indent=2, sort_keys=True) + "\n").encode("utf-8"))


@contextmanager
def job_lock(root: Path, job: str) -> Iterator[bool]:
    """Yield True when this process holds the job's lock, False when another run holds it."""
    fd = os.open(state_dir(root) / f"{job}.lock", os.O_RDWR | os.O_CREAT, 0o644)
    got = False
    try:
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            got = True
        except BlockingIOError:
            got = False
        yield got
    finally:
        if got:
            fcntl.flock(fd, fcntl.LOCK_UN)
        os.close(fd)


def utc_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def mark_success(root: Path, job: str, state: dict, slot: str, missed: list[str], **extra) -> dict:
    state.update({"watermark": slot, "watermark_at": utc_iso(), "last_success_at": utc_iso(), "last_status": "ok",
                  "last_attempt_slot": slot, "last_attempt_at": utc_iso(), "missed": missed[-50:]})
    state.update(extra)
    save(root, job, state)
    return state


def mark_attempt(root: Path, job: str, state: dict, slot: str, status: str) -> dict:
    state.update({"last_attempt_slot": slot, "last_attempt_at": utc_iso(), "last_status": status})
    save(root, job, state)
    return state


def completion_rows(job: str, store) -> list[dict]:
    """The durable completion records of a job, oldest first: `end` rows that closed a slot (data.complete),
    plus older rows from before the flag (status ok, not a dry run or drill). Step rows and partial runs
    never count."""
    out = []
    for row in store.read("runs", rehearsal=None):
        if row.get("pipeline") != "ops" or row.get("step") != job or row.get("event") != "end":
            continue
        data = row.get("data") or {}
        if data.get("dry_run") or data.get("drill") or data.get("step_done"):
            continue
        if "complete" in data:
            if not data["complete"]:
                continue
        elif row.get("status") != "ok":
            continue
        out.append(row)
    return sorted(out, key=lambda r: (r.get("finished_at") or r.get("started_at") or ""))


def rebuild_from_runs(root: Path, job: str, store) -> dict:
    """Rebuild every dedup fact of a job from its completion rows: the watermark (newest slot key), the
    watched-file `seen` keys (union of every `seen_add`) and the `inbox_hash` of the newest completion."""
    st = blank(job)
    rows = completion_rows(job, store)
    seen: dict[str, bool] = {}
    for r in rows:
        data = r.get("data") or {}
        slot = r.get("slot_date")
        if slot and (st["watermark"] is None or slot > st["watermark"]):
            st["watermark"] = slot
        for k in data.get("seen_add") or ():
            seen[k] = True
        if data.get("inbox_hash"):
            st["inbox_hash"] = data["inbox_hash"]
    st["seen"] = seen
    if st["watermark"] or seen:
        st["last_status"] = "rebuilt"
    return st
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
    """End every process of the child's group: TERM, a short grace, then KILL; reap the leader."""
    try:
        os.killpg(pgid, signal.SIGTERM)
    except ProcessLookupError:
        return
    end = time.monotonic() + grace
    while time.monotonic() < end:
        if proc is not None:
            proc.poll()
        if not _group_alive(pgid):
            return
        time.sleep(0.05)
    try:
        os.killpg(pgid, signal.SIGKILL)
    except ProcessLookupError:
        pass
    if proc is not None:
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            pass
    end = time.monotonic() + 5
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
                so, se = proc.communicate(timeout=10)
            except subprocess.TimeoutExpired:
                so, se = "", ""
            rc = 124
            so = f"timeout after {limit}s\n" + (so or "")
        out = (so or "") + (("\n[stderr]\n" + se) if se else "")
    except OSError as exc:
        rc, out = 127, f"{type(exc).__name__}: {exc}"
    finally:
        if proc is not None:
            _terminate_group(proc.pid, proc, grace=1.0)       # descendants that outlived the leader
    text = redact(out)[-LOG_CAP:]
    with open(log_path, "a", encoding="utf-8") as fh:
        fh.write(f"$ engine {' '.join(_expand(step, slot))}\n[exit {rc} in {time.monotonic() - t0:.1f}s]\n{text}\n")
    return rc, text


def _tail_reason(text: str) -> str:
    lines = [ln.strip() for ln in text.splitlines() if ln.strip() and not ln.startswith("[")]
    return lines[-1] if lines else "no output"


# ---- the run ---------------------------------------------------------------------------------
def run_job(job: Job, root: Path, *, now: datetime | None = None, dry_run: bool = False, drill: bool = False,
            slot: str | None = None, force: bool = False, store: Store | None = None,
            alert_fn: Callable[..., dict] | None = None, log: Callable[[str], None] = lambda m: None) -> Outcome:
    root = Path(root).resolve()
    now = now or datetime.now()
    store = store or Store(root)
    alert_fn = alert_fn or alert_mod.send
    with st.job_lock(root, job.name) as got:
        if not got:
            return Outcome(job.name, "busy", "skipped", detail={"reason": "another run of this job holds the lock"})
        state = st.load(root, job.name)
        if not dry_run and not drill:
            state = _reconcile(root, job, store, state)
        return _run_locked(job, root, now, state, store, dry_run, drill, slot, force, alert_fn, log)


def _reconcile(root: Path, job: Job, store: Store, state: dict) -> dict:
    """On every trigger, fold the durable completion rows into the state file. A crash between the `end` row
    and the state save, or a deleted state file, then loses nothing: the watermark, the watched-file `seen`
    keys and the inbox hash all come back from the runs table."""
    rebuilt = st.rebuild_from_runs(root, job.name, store)
    new = dict(state)
    changed = False
    rw, sw = rebuilt.get("watermark"), state.get("watermark")
    if job.kind != "watch" and rw and (sw is None or rw > sw):
        new["watermark"] = rw
        if rebuilt.get("inbox_hash"):
            new["inbox_hash"] = rebuilt["inbox_hash"]
        new["last_status"] = "reconciled"
        changed = True
    elif sw is None and rebuilt.get("inbox_hash") and not state.get("inbox_hash"):
        new["inbox_hash"] = rebuilt["inbox_hash"]
        changed = True
    seen = dict(state.get("seen") or {})
    missing = [k for k in rebuilt.get("seen", {}) if k not in seen]
    if missing:
        seen.update({k: True for k in missing})
        new["seen"] = seen
        changed = True
    if changed:
        st.save(root, job.name, new)
    return new


def _choose(job: Job, root: Path, now: datetime, state: dict, slot: str | None, manual: bool) -> tuple[dict, dict]:
    """(plan, extra info). `manual` (dry run, drill, --slot) skips the watermark comparison."""
    if job.kind == "watch":
        allf, stable = watch_listing(root, job)
        new = {k: v for k, v in stable.items() if k not in state.get("seen", {})}
        if slot:
            return {"action": "run", "slot": slot, "missed": []}, {"new_keys": list(new)}
        if not new:
            return {"action": "idle", "slot": None, "missed": []}, {}
        key = "drop-" + hashlib.sha256("\n".join(sorted(new)).encode()).hexdigest()[:12]
        return {"action": "run", "slot": key, "missed": []}, {"new_keys": list(new)}
    if slot:
        return {"action": "run", "slot": slot, "missed": []}, {}
    if manual:
        due = slots.due_slots(job, now)
        if not due:
            return {"action": "idle", "slot": None, "missed": []}, {}
        return {"action": "run", "slot": slots.slot_key(job, due[-1]), "missed": []}, {}
    return slots.plan_catch_up(job, now, state.get("watermark")), {}


def _step_input(step: Step, slot: str, qinfo: dict) -> str:
    """Identity of a step's input: its argv and, for a step that works on fresh input, what the quiet check saw."""
    basis = [_expand(step, slot), qinfo if step.needs_work else None]
    return hashlib.sha256(json.dumps(basis, sort_keys=True, default=str).encode()).hexdigest()[:16]


def _done_steps(store: Store, job: Job, slot: str) -> dict[int, str]:
    """idx -> input id of every step of this job and slot that already finished ok (real runs only)."""
    out: dict[int, str] = {}
    for r in store.read("runs", rehearsal=None):
        if r.get("pipeline") == "ops" and r.get("step") == job.name and r.get("event") == "end" and r.get("slot_date") == slot:
            done = (r.get("data") or {}).get("step_done")
            if done and r.get("status") == "ok":
                out[int(done["idx"])] = done["input"]
    return out


def _write_step_done(store: Store, job: Job, run_id: str, slot: str, started: str, idx: int, step: Step, inp: str) -> None:
    store.append("runs", {"run_id": run_id, "pipeline": "ops", "step": job.name, "event": "end", "status": "ok",
                          "slot_date": slot, "started_at": started, "finished_at": st.utc_iso(),
                          "data": {"step_done": {"idx": idx, "pipeline": step.pipeline, "input": inp}}},
                 idempotency_key=f"{run_id}:{job.name}:step{idx}")


def _run_locked(job, root, now, state, store, dry_run, drill, slot, force, alert_fn, log) -> Outcome:
    manual = dry_run or drill or bool(slot)
    plan, info = _choose(job, root, now, state, slot, manual)
    action, slot_key, missed = plan["action"], plan["slot"], plan.get("missed", [])
    if action in ("idle", "done"):
        return Outcome(job.name, action, "idle", slot_key, detail={"watermark": state.get("watermark")})
    started = st.utc_iso()
    if action == "expired":
        run_id = new_run_id("ops")
        _row(store, job, run_id, "end", "skipped", slot_key, started,
             data={"expired": True, "complete": True, "missed": missed, "age_h": plan.get("age_h"),
                   "catch_up_h": job.catch_up_h}, key_extra=":expired")
        st.mark_success(root, job.name, state, slot_key, missed + [slot_key])
        return Outcome(job.name, "expired", "skipped", slot_key, detail=plan)

    if dry_run and not force and _has_dry_run(store, job, slot_key):
        return Outcome(job.name, "already_dry", "ok", slot_key, detail={"reason": "dry run for this slot already recorded"})

    quiet, qinfo = quiet_check(root, job, state)
    real = not dry_run and not drill
    done = _done_steps(store, job, slot_key) if real else {}
    inputs = [_step_input(sp, slot_key, qinfo) for sp in job.steps]
    outstanding = [i for i, sp in enumerate(job.steps)
                   if done.get(i) != inputs[i] and not (sp.needs_work and quiet)]
    if (real and not manual and outstanding and state.get("last_attempt_slot") == slot_key
            and state.get("last_status") in ("not_built", "incomplete")
            and all(not pipeline_built(root, job.steps[i].pipeline) for i in outstanding)):
        # nothing changed since the last trigger: the missing pipelines are still missing. No rows, no alert.
        return Outcome(job.name, "not_built", "skipped", slot_key,
                       detail={"outstanding": [job.steps[i].pipeline for i in outstanding], "reason": "pipelines still not built"})

    run_id = new_run_id("ops")
    base_data = {"slot": slot_key, "missed": missed, "scheduled": bool(os.environ.get("ZS_OPS_SCHEDULED")),
                 **({"dry_run": True} if dry_run else {}), **({"drill": True} if drill else {}), **qinfo}
    attempt = _attempt_no(store, job, slot_key, dry=dry_run)
    base_data["attempt"] = attempt

    models_before = model_call_count(store)
    t0 = time.monotonic()
    log_path = st.log_dir(root) / f"{job.name}-{slot_key.replace(':', '')}-{run_id[-6:]}.log"
    _row(store, job, run_id, "start", "started", slot_key, started, data=base_data)

    steps_report: list[dict] = []
    failed: str | None = None
    for idx, step in enumerate(job.steps):
        entry = {"argv": ["engine", *_expand(step, slot_key)], "models": step.models}
        if real and done.get(idx) == inputs[idx]:
            entry["status"] = "resumed_skip"             # finished ok in an earlier attempt for this slot and input
        elif step.needs_work and quiet:
            entry["status"] = "quiet_skip"
        elif not pipeline_built(root, step.pipeline):
            entry["status"] = "not_built"
        elif dry_run:
            entry["status"] = "would_run"
        elif drill:
            with open(log_path, "a", encoding="utf-8") as fh:
                fh.write(f"[drill] forced failure of job {job.name} slot {slot_key}: no child command was run\n")
            entry["status"] = "failed"
            entry["error"] = "forced failure drill: no child command was run"
            failed = entry["error"]
        else:
            rc, text = _run_child(root, job, step, slot_key, log_path, {})
            entry["exit_code"] = rc
            if rc == 0:
                entry["status"] = "ok"
                _write_step_done(store, job, run_id, slot_key, started, idx, step, inputs[idx])
            else:
                entry["status"] = "failed"
                entry["error"] = _tail_reason(text)
                failed = f"step '{step.pipeline}' exit {rc}: {entry['error']}"
        steps_report.append(entry)
        if failed:
            break
    if drill and not failed:                     # a drill on a job with no step to fail still fails on purpose
        with open(log_path, "a", encoding="utf-8") as fh:
            fh.write(f"[drill] forced failure of job {job.name} slot {slot_key}\n")
        failed = "forced failure drill: no child command was run"
        steps_report.append({"argv": [], "status": "failed", "error": failed})

    statuses = [s["status"] for s in steps_report]
    ran_ok = "ok" in statuses
    progressed = ran_ok or "resumed_skip" in statuses
    outstanding_names = [s["argv"][1] for s in steps_report if s["status"] == "not_built"]
    all_not_built = bool(statuses) and all(x == "not_built" for x in statuses)
    delta = model_call_count(store) - models_before
    data = {**base_data, "steps": steps_report, "model_calls": delta,
            "quiet": bool(quiet and not progressed and not failed)}
    dur = time.monotonic() - t0
    if not dry_run and not drill:
        data["log"] = str(log_path) if log_path.exists() else None

    if failed:
        data["complete"] = False
        end = _row(store, job, run_id, "end", "failed", slot_key, started, data=data, error=failed,
                   log_path=str(log_path) if log_path.exists() or drill else None, exit_code=1, duration_s=dur)
        if not drill:
            st.mark_attempt(root, job.name, state, slot_key, "failed")
        key = f"zab-engine:{job.name}:{slot_key}" + (f":drill:{run_id}" if drill else "")
        msg = alert_mod.format_alert(job.name, slot_key, failed, end.get("log_path") or log_path, drill=drill)
        a = alert_fn(msg, key=key)
        data["alert"] = {"line": msg, **a}
        store.append("runs", {"run_id": run_id, "pipeline": "ops", "step": job.name, "event": "end", "status": "failed",
                              "slot_date": slot_key, "data": {"alert": data["alert"], "note": "alert receipt", "complete": False},
                              "started_at": started, "finished_at": st.utc_iso()},
                     idempotency_key=f"{run_id}:{job.name}:alert")
        return Outcome(job.name, "drill" if drill else "ran", "failed", slot_key, 1, {"alert": data["alert"], "error": failed})

    status = "ok" if (progressed or dry_run) else "skipped"
    complete = not dry_run and not outstanding_names
    if not dry_run:
        data["complete"] = complete
        if outstanding_names:
            data["outstanding"] = outstanding_names
    extra: dict = {}
    if complete:
        if job.kind == "watch":
            extra["seen"] = {**state.get("seen", {}), **{k: True for k in info.get("new_keys", [])}}
            data["seen_add"] = list(info.get("new_keys", []))
        if job.quiet == "inbox_unchanged" and "inbox_hash" in qinfo and (progressed or quiet):
            extra["inbox_hash"] = qinfo["inbox_hash"]
        else:
            data.pop("inbox_hash", None)                 # only a finished, recorded hash may be restored later
    else:
        data.pop("inbox_hash", None)
    _row(store, job, run_id, "end", status, slot_key, started, data=data, exit_code=0, duration_s=dur,
         log_path=data.get("log"))
    if dry_run:
        return Outcome(job.name, "dry_run", "ok", slot_key, detail={"steps": steps_report})
    if not complete:
        st.mark_attempt(root, job.name, state, slot_key, "not_built" if all_not_built else "incomplete")
        return Outcome(job.name, "not_built" if all_not_built else "incomplete", "skipped" if all_not_built else "ok",
                       slot_key, detail={"steps": steps_report, "outstanding": outstanding_names})
    st.mark_success(root, job.name, state, slot_key, missed, **extra)
    return Outcome(job.name, "quiet" if data["quiet"] else "ran", status, slot_key, detail={"steps": steps_report, "model_calls": delta})


# ---- baseline at install ----------------------------------------------------------------------
def baseline(job: Job, root: Path, now: datetime | None = None, store: Store | None = None) -> dict:
    """Set the watermark to the newest slot already due, so installing a job never replays the past.
    A completion row records it, so a lost state file restores the baseline too."""
    root = Path(root).resolve()
    now = now or datetime.now()
    store = store or Store(root)
    state = st.load(root, job.name)
    slot = None
    data: dict = {"baseline": True, "complete": True}
    if job.kind == "watch":
        allf, _ = watch_listing(root, job)
        state["seen"] = {k: True for k in allf}
        data["seen_add"] = list(allf)
    else:
        due = slots.due_slots(job, now)
        if due:
            slot = state["watermark"] = slots.slot_key(job, due[-1])
        if job.quiet == "inbox_unchanged":
            state["inbox_hash"] = data["inbox_hash"] = inbox_hash(root)
    state["installed_at"] = st.utc_iso()
    run_id = new_run_id("ops")
    _row(store, job, run_id, "end", "skipped", slot, st.utc_iso(), data=data, key_extra=":baseline")
    st.save(root, job.name, state)
    return state

exec
/bin/zsh -lc "rg -n 'lint|leak|lock|tamper|hash|negative|ballot' 03-pipelines/judge/tests/test_pack_gates.py; cat 08-audit/acceptance-01/blind/script/day1-who-we-are/pack/ledger.jsonl | cut -c1-360; jq 'keys' 08-audit/acceptance-01/blind/script/verdicts.json; cat 04-agents/judges/video/anchors.json; cat 04-agents/judges/aeo/anchors.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
1:"""I1 gates: blind lint, per-judge randomisation, sealed key, removed ballot, changed hash."""
12:    def test_lint_finds_vendor_model_and_meta_names(self):
15:            self.assertTrue(core.lint_text(bad), bad)
17:    def test_lint_clean_text_passes(self):
18:        self.assertEqual(core.lint_text("A dentist opens the door. The sun is out and the bus is late."), [])
20:    def test_redaction_leaves_nothing_for_the_lint(self):
24:        self.assertEqual(core.lint_text(out), [])
35:            self.assertEqual(core.lint_folder(self.pack / "judges" / jid), [])
36:        self.assertTrue(self.pub["lint"]["ok"])
45:        self.assertEqual(core.lint_text(text), [])
52:        self.assertEqual(core.lint_text((self.pack / "judges" / "j1" / "brief.md").read_text("utf-8")), [])
70:    def test_key_refused_before_any_ballot(self):
74:    def test_key_refused_until_every_verdict_is_locked(self):
75:        core.lock_ballot(self.pack, "j1", self.ballot("j1"))
76:        core.lock_ballot(self.pack, "j2", self.ballot("j2"))
82:    def test_key_opens_after_all_lock_and_is_logged(self):
83:        self.lock_all()
88:    def test_no_lock_after_open(self):
89:        self.lock_all()
92:            core.lock_ballot(self.pack, "j1", self.ballot("j1", scores={**GOOD, "candidate": 4}))
94:    def test_a_ballot_never_changes_once_locked(self):
95:        core.lock_ballot(self.pack, "j1", self.ballot("j1"))
97:            core.lock_ballot(self.pack, "j1", self.ballot("j1", scores={**GOOD, "candidate": 4}))
102:        self.lock_all()
107:    def test_a_tampered_key_file_fails_its_mac(self):
108:        self.lock_all()
119:        self.lock_all()
124:    def test_removing_one_ballot_fails(self):
125:        self.lock_all()
126:        (self.pack / "ballots" / "j2.json").unlink()
132:        self.lock_all(only=["j1", "j2"])
137:    def test_changing_the_candidate_file_changes_the_hash_and_fails(self):
138:        self.lock_all()
144:        self.assertTrue(any("hash differs" in f for f in r["failures"]), r["failures"])
146:    def test_the_real_candidate_file_passes_the_hash_check(self):
147:        self.lock_all()
152:        self.lock_all()
157:    def test_staged_candidate_copy_tampering_fails(self):
158:        self.lock_all()
165:    def test_ballot_edit_after_lock_fails(self):
166:        self.lock_all()
167:        p = self.pack / "ballots" / "j1.json"
175:            core.lock_ballot(self.pack, j, self.ballot(j, scores={**GOOD, "comparison": 5}))
182:            core.lock_ballot(self.pack, j, self.ballot(j, scores={**GOOD, "candidate": 4}))
189:            core.lock_ballot(self.pack, j, self.ballot(j, cand_dim={"voice": 3}))
196:            core.lock_ballot(self.pack, j, self.ballot(j, rank_roles=["comparison", "candidate", "slop-1", "slop-2", "slop-3"]))
203:        self.lock_all_for(["j1", "j2", "j3"])
208:    def lock_all_for(self, js):
210:            core.lock_ballot(self.pack, j, self.ballot(j))
213:        self.lock_all()
218:        self.lock_all()
222:    def test_ledger_tamper_fails(self):
223:        self.lock_all()
234:    def test_missing_score_is_not_lockable(self):
235:        b = self.ballot("j1")
239:            core.lock_ballot(self.pack, "j1", b)
243:            b = self.ballot("j1")
247:                core.lock_ballot(self.pack, "j1", b)
250:        b = self.ballot("j1")
254:            core.lock_ballot(self.pack, "j1", b)
{"at": "2026-11-19T11:44:45.820Z", "data": {"expected": [{"family": "google", "judge": "carbon"}, {"family": "xai", "judge": "grok"}, {"family": "anthropic", "judge": "opus"}, {"family": "openai", "judge": "sol"}], "judge_pack_sha256": {"carbon": "dc77095a77dbd85d14c5d984b40df7b1d3e9e519beeced734a1d7a515ebe3c0e", "grok": "5ce895cbdd801b179ca262f1d4669f547b40
{"at": "2026-11-19T11:45:47.035Z", "data": {"ballot_sha256": "a89a42055cf81249526436f655146777b0227c90485d36c928612630ba18211a", "judge": "opus", "mac": "3a05de9bad67ec2891e2e586d1ed8f5a32220396f94017d1a696204dbcb6f775"}, "event": "lock", "hash": "ea2c953b01cd8b0d0b76cfc4cf0a75c5468f3de7c1ac71428c43a7871ad7f28c", "prev": "f6bcff8babb5712199973326d5b002b8a595
{"at": "2026-11-19T11:46:12.213Z", "data": {"ballot_sha256": "9eb6c003bc658ab11fa17f49278844c7bf028b9ff0839c0f4ac392ac95949cf9", "judge": "sol", "mac": "90184c28d86c54939af46d59f508fe58930ebf4ba6cf41ec2b45d1948ed4fa43"}, "event": "lock", "hash": "7f610fab192a6e1b6d99b8e8c9c0148776c2830eadd3e904890373d184d82108", "prev": "ea2c953b01cd8b0d0b76cfc4cf0a75c5468f3
{"at": "2026-11-19T11:51:20.957Z", "data": {"ballot_sha256": "ef8d20c23057ed4ed0ccd7a63c401bb652934898ed854c546d9298344c8afb2d", "judge": "grok", "mac": "4c69a605a5a5c011daccb45d2ad8817bd4c0eeea0457f61ba2e6406749ef0a32"}, "event": "lock", "hash": "9859e97cceefc41537006f83e5da8c4287d7a569b11d4a2ba4e1f7b3c5d17e85", "prev": "7f610fab192a6e1b6d99b8e8c9c0148776c2
{"at": "2026-11-19T11:53:57.077Z", "data": {"ballot_sha256": "db5d79fa062f24701824df126f843614d86e969ad9af0ace37d1ef87acdaf83e", "judge": "carbon", "mac": "46dcdf536605df4613c71afe13f3ad95483112d1deaab81d0153ab61b8683135"}, "event": "lock", "hash": "81d075351dc938597bdea07d9f423c75328e094c6aa9716c772c3ed174d2a2ed", "prev": "9859e97cceefc41537006f83e5da8c4287
{"at": "2026-11-19T11:53:57.079Z", "data": {"key_sha256": "dc0c096950160c5bee013a906518f15623105f72116506a9224e3c147d8b3ead", "locked": ["carbon", "grok", "opus", "sol"]}, "event": "open", "hash": "2eef95879bb5467e07869a425238ab42083aaa0a2edd2f5ed86b0bbbe6f3a3fb", "prev": "81d075351dc938597bdea07d9f423c75328e094c6aa9716c772c3ed174d2a2ed", "seq": 5}
[
  "ballots",
  "checked_at",
  "key_opened",
  "pack",
  "passed",
  "reading",
  "status",
  "subject",
  "type",
  "verdict"
]
{
 "type": "video",
 "internal_study_only": true,
 "provisional": [
  "fireship-redis: pacing anchor chosen by an agent, a human may replace it"
 ],
 "rights": "anchors are third-party videos kept as URL plus our notes; the captured frames and transcripts are git-ignored under anchors-private/ and never redistributed",
 "anchors": [
  {
   "id": "sizzle-founder-take",
   "url": "https://www.youtube.com/watch?v=5tFsjosgu6o",
   "private": "anchors-private/sizzle-founder-take",
   "captured": "2026-11-19 yt-dlp low resolution, 7 frames at t=0,0.5,2,8,14,20,26 s; transcript local whisper (spline, fireship) or captions (sizzle)",
   "note": "The Sizzle founder take (04:30 to 05:05): a founder in his room admits the raw takes are rough and names the exact result, a clean one-minute launch video. Candid, specific, real footage of a real person. Transcript is from the video's auto-captions."
  },
  {
   "id": "spline-intro",
   "url": "https://www.youtube.com/watch?v=sIfP9h-H23s",
   "private": "anchors-private/spline-intro",
   "captured": "2026-11-19 yt-dlp low resolution, 7 frames at t=0,0.5,2,8,14,20,26 s; transcript local whisper (spline, fireship) or captions (sizzle)",
   "note": "Ordinary Folk, Introducing Spline (first 30 s): a story hook ('once upon a time, designers lived in a flat world'), a turn ('until now') and a payoff that shows the real 3D design tool. Strong visual continuity and scene-to-scene rhythm."
  },
  {
   "id": "fireship-redis",
   "url": "https://www.youtube.com/watch?v=G1rOthIU-uo",
   "private": "anchors-private/fireship-redis",
   "captured": "2026-11-19 yt-dlp low resolution, 7 frames at t=0,0.5,2,8,14,20,26 s; transcript local whisper (spline, fireship) or captions (sizzle)",
   "note": "Fireship, Redis in 100 Seconds (first 30 s): PROVISIONAL pacing anchor pending a human pick. A fact on screen every few seconds, real code and diagrams, a clear setup, a spoken voice with a point of view."
  }
 ]
}{
 "type": "aeo",
 "internal_study_only": true,
 "rights": "anchors are third-party work kept as URL plus our notes; the captured copies are git-ignored under anchors-private/ and never redistributed",
 "anchors": [
  {
   "id": "cloudflare-what-is-dns",
   "url": "https://www.cloudflare.com/learning/dns/what-is-dns/",
   "private": "anchors-private/cloudflare-dns.md",
   "captured": "2026-11-19 crawl4ai; first 420 words",
   "note": "Question heading, then a direct definition in the opening lines, then a clear mechanism section with named server types and lookup steps."
  },
  {
   "id": "cloudflare-what-is-ddos",
   "url": "https://www.cloudflare.com/learning/ddos/what-is-a-ddos-attack/",
   "private": "anchors-private/cloudflare-ddos.md",
   "captured": "2026-11-19 crawl4ai; first 435 words",
   "note": "A one-sentence definition, an analogy a non-expert keeps (a traffic jam), then types named and described."
  },
  {
   "id": "cloudflare-what-is-cdn",
   "url": "https://www.cloudflare.com/learning/cdn/what-is-a-cdn/",
   "private": "anchors-private/cloudflare-cdn.md",
   "captured": "2026-11-19 crawl4ai; first 435 words",
   "note": "Direct answer first, then the question a reader actually has next (is it the same as a web host?), then numbered benefits."
  }
 ]
}

exec
/bin/zsh -lc "rg -n -i 'claude|openai|gpt[- ]?[0-9]|anthropic|gemini|higgsfield|hyperframes|prompt_version|qc\\.json' 08-audit/acceptance-01/blind -g brief.md -g content.txt | cut -c1-400 | head -80; cat 08-audit/acceptance-01/blind/script/day1-who-we-are/pack/pack.json | head -100" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/grok/items/B/content.txt:57:2. **[tool]**: 14 Hacker News stories this week against 0 a week before (15.0x). [Count](https://hn.algolia.com/api/v1/search_by_date?query=%22gpt-6.2+astra%22&tags=story&hitsPerPage=0&numericFilters=created_at_i%3E%3D1794482895%2Ccreated_at_i%3C1795087695)
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/grok/items/B/content.txt:97:   - Why now: "[tool]" had 14 Hacker News stories in 7 days against a weekly average of 0, and first-person tests of new tools pulled 28.61x views. ([hn.algolia.com](https://hn.algolia.com/api/v1/search_by_date?query=%22gpt-6.2+astra%22&tags=story&hitsPerPage=0&numericFilters=created_at_i%3E%3D1794482895
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/opus/items/B/content.txt:57:2. **[tool]**: 14 Hacker News stories this week against 0 a week before (15.0x). [Count](https://hn.algolia.com/api/v1/search_by_date?query=%22gpt-6.2+astra%22&tags=story&hitsPerPage=0&numericFilters=created_at_i%3E%3D1794482895%2Ccreated_at_i%3C1795087695)
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/opus/items/B/content.txt:97:   - Why now: "[tool]" had 14 Hacker News stories in 7 days against a weekly average of 0, and first-person tests of new tools pulled 28.61x views. ([hn.algolia.com](https://hn.algolia.com/api/v1/search_by_date?query=%22gpt-6.2+astra%22&tags=story&hitsPerPage=0&numericFilters=created_at_i%3E%3D1794482895
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/opus/items/A/content.txt:50:3. **[tool]**: 48 Hacker News stories this week against 34 a week before (1.4x). [Count](https://hn.algolia.com/api/v1/search_by_date?query=%22Gemini%22&tags=story&hitsPerPage=0&numericFilters=created_at_i%3E%3D1794484316%2Ccreated_at_i%3C1795089116)
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/opus/items/A/content.txt:51:4. **[tool]**: 14 Hacker News stories this week against 0 a week before (15.0x). [Count](https://hn.algolia.com/api/v1/search_by_date?query=%22gpt-6.2+astra%22&tags=story&hitsPerPage=0&numericFilters=created_at_i%3E%3D1794482895%2Ccreated_at_i%3C1795087695)
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/grok/items/C/content.txt:50:3. **[tool]**: 48 Hacker News stories this week against 34 a week before (1.4x). [Count](https://hn.algolia.com/api/v1/search_by_date?query=%22Gemini%22&tags=story&hitsPerPage=0&numericFilters=created_at_i%3E%3D1794484316%2Ccreated_at_i%3C1795089116)
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/grok/items/C/content.txt:51:4. **[tool]**: 14 Hacker News stories this week against 0 a week before (15.0x). [Count](https://hn.algolia.com/api/v1/search_by_date?query=%22gpt-6.2+astra%22&tags=story&hitsPerPage=0&numericFilters=created_at_i%3E%3D1794482895%2Ccreated_at_i%3C1795087695)
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/carbon/items/C/content.txt:57:2. **[tool]**: 14 Hacker News stories this week against 0 a week before (15.0x). [Count](https://hn.algolia.com/api/v1/search_by_date?query=%22gpt-6.2+astra%22&tags=story&hitsPerPage=0&numericFilters=created_at_i%3E%3D1794482895%2Ccreated_at_i%3C1795087695)
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/carbon/items/C/content.txt:97:   - Why now: "[tool]" had 14 Hacker News stories in 7 days against a weekly average of 0, and first-person tests of new tools pulled 28.61x views. ([hn.algolia.com](https://hn.algolia.com/api/v1/search_by_date?query=%22gpt-6.2+astra%22&tags=story&hitsPerPage=0&numericFilters=created_at_i%3E%3D17944828
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/items/A/content.txt:59:3. **[tool]**: 14 Hacker News stories in the last 7 days against a weekly average of 0 in the 3 weeks before (15.0x). Count: <https://hn.algolia.com/api/v1/search_by_date?query=%22gpt-6.2+astra%22&tags=story&hitsPerPage=0&numericFilters=created_at_i%3E%3D1794482895%2Ccreated_at_i%3C1795087695>
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/items/A/content.txt:60:4. **[tool]**: 48 Hacker News stories in the last 7 days against a weekly average of 34 in the 3 weeks before (1.4x). Count: <https://hn.algolia.com/api/v1/search_by_date?query=%22Gemini%22&tags=story&hitsPerPage=0&numericFilters=created_at_i%3E%3D1794484316%2Ccreated_at_i%3C1795089116>
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/items/A/content.txt:130:   - Strength by [tool]: 0.86; evidence: <https://hn.algolia.com/api/v1/search_by_date?query=%22gpt-6.2+astra%22&tags=story&hitsPerPage=0&numericFilters=created_at_i%3E%3D1794482895%2Ccreated_at_i%3C1795087695>, <https://www.youtube.com/watch?v=yO5O_ngyA_8>
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/grok/items/A/content.txt:48:1. **[tool]**: 14 Hacker News stories this week, none in the 3 weeks before. [Count](https://hn.algolia.com/api/v1/search_by_date?query=%22gpt-6.2+astra%22&tags=story&hitsPerPage=0&numericFilters=created_at_i%3E%3D1794482895%2Ccreated_at_i%3C1795087695)
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/grok/items/A/content.txt:52:5. **[tool]**: 48 Hacker News stories this week against a weekly average of 34.3 before (1.4x). [Count](https://hn.algolia.com/api/v1/search_by_date?query=%22Gemini%22&tags=story&hitsPerPage=0&numericFilters=created_at_i%3E%3D1794484316%2Ccreated_at_i%3C1795089116)
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/items/B/content.txt:59:3. **[tool]**: 14 Hacker News stories in the last 7 days against a weekly average of 0 in the 3 weeks before (15.0x). Count: <https://hn.algolia.com/api/v1/search_by_date?query=%22gpt-6.2+astra%22&tags=story&hitsPerPage=0&numericFilters=created_at_i%3E%3D1794482895%2Ccreated_at_i%3C1795087695>
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/items/B/content.txt:60:4. **[tool]**: 48 Hacker News stories in the last 7 days against a weekly average of 34 in the 3 weeks before (1.4x). Count: <https://hn.algolia.com/api/v1/search_by_date?query=%22Gemini%22&tags=story&hitsPerPage=0&numericFilters=created_at_i%3E%3D1794484316%2Ccreated_at_i%3C1795089116>
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/items/B/content.txt:130:   - Strength by [tool]: 0.86; evidence: <https://hn.algolia.com/api/v1/search_by_date?query=%22gpt-6.2+astra%22&tags=story&hitsPerPage=0&numericFilters=created_at_i%3E%3D1794482895%2Ccreated_at_i%3C1795087695>, <https://www.youtube.com/watch?v=yO5O_ngyA_8>
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/carbon/items/A/content.txt:50:3. **[tool]**: 48 Hacker News stories this week against 34 a week before (1.4x). [Count](https://hn.algolia.com/api/v1/search_by_date?query=%22Gemini%22&tags=story&hitsPerPage=0&numericFilters=created_at_i%3E%3D1794484316%2Ccreated_at_i%3C1795089116)
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/carbon/items/A/content.txt:51:4. **[tool]**: 14 Hacker News stories this week against 0 a week before (15.0x). [Count](https://hn.algolia.com/api/v1/search_by_date?query=%22gpt-6.2+astra%22&tags=story&hitsPerPage=0&numericFilters=created_at_i%3E%3D1794482895%2Ccreated_at_i%3C1795087695)
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/items/C/content.txt:59:3. **[tool]**: 14 Hacker News stories in the last 7 days against a weekly average of 0 in the 3 weeks before (15.0x). Count: <https://hn.algolia.com/api/v1/search_by_date?query=%22gpt-6.2+astra%22&tags=story&hitsPerPage=0&numericFilters=created_at_i%3E%3D1794482895%2Ccreated_at_i%3C1795087695>
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/items/C/content.txt:60:4. **[tool]**: 48 Hacker News stories in the last 7 days against a weekly average of 34 in the 3 weeks before (1.4x). Count: <https://hn.algolia.com/api/v1/search_by_date?query=%22Gemini%22&tags=story&hitsPerPage=0&numericFilters=created_at_i%3E%3D1794484316%2Ccreated_at_i%3C1795089116>
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/items/C/content.txt:130:   - Strength by [tool]: 0.86; evidence: <https://hn.algolia.com/api/v1/search_by_date?query=%22gpt-6.2+astra%22&tags=story&hitsPerPage=0&numericFilters=created_at_i%3E%3D1794482895%2Ccreated_at_i%3C1795087695>, <https://www.youtube.com/watch?v=yO5O_ngyA_8>
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/items/C/content.txt:48:1. **[tool]**: 14 Hacker News stories this week, none in the 3 weeks before. [Count](https://hn.algolia.com/api/v1/search_by_date?query=%22gpt-6.2+astra%22&tags=story&hitsPerPage=0&numericFilters=created_at_i%3E%3D1794482895%2Ccreated_at_i%3C1795087695)
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/items/C/content.txt:52:5. **[tool]**: 48 Hacker News stories this week against a weekly average of 34.3 before (1.4x). [Count](https://hn.algolia.com/api/v1/search_by_date?query=%22Gemini%22&tags=story&hitsPerPage=0&numericFilters=created_at_i%3E%3D1794484316%2Ccreated_at_i%3C1795089116)
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/carbon/items/C/content.txt:48:1. **[tool]**: 14 Hacker News stories this week, none in the 3 weeks before. [Count](https://hn.algolia.com/api/v1/search_by_date?query=%22gpt-6.2+astra%22&tags=story&hitsPerPage=0&numericFilters=created_at_i%3E%3D1794482895%2Ccreated_at_i%3C1795087695)
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/carbon/items/C/content.txt:52:5. **[tool]**: 48 Hacker News stories this week against a weekly average of 34.3 before (1.4x). [Count](https://hn.algolia.com/api/v1/search_by_date?query=%22Gemini%22&tags=story&hitsPerPage=0&numericFilters=created_at_i%3E%3D1794484316%2Ccreated_at_i%3C1795089116)
{
  "brief_sha256": "1fabc63b900d04e478757c78573233962dd84f69e86b0106175db79fae00c6b9",
  "created_at": "2026-11-19T11:44:45.819Z",
  "expected_judges": [
    {
      "family": "google",
      "judge": "carbon"
    },
    {
      "family": "xai",
      "judge": "grok"
    },
    {
      "family": "anthropic",
      "judge": "opus"
    },
    {
      "family": "openai",
      "judge": "sol"
    }
  ],
  "item_count": 5,
  "judge_pack_sha256": {
    "carbon": "dc77095a77dbd85d14c5d984b40df7b1d3e9e519beeced734a1d7a515ebe3c0e",
    "grok": "5ce895cbdd801b179ca262f1d4669f547b40b665132941eb985ce21c7f852953",
    "opus": "bd5ea90cd9041f6897adc2af8301314c98de25173a5fb2083bf3e552ad04183c",
    "sol": "2a36be9fca419161b8cb6f606eb626dc861f93c32305ab436be1b6124a5978f7"
  },
  "key_commitment": "dc0c096950160c5bee013a906518f15623105f72116506a9224e3c147d8b3ead",
  "kind": "run",
  "lint": {
    "findings": 0,
    "ok": true,
    "terms_checked": 51
  },
  "modality": "text",
  "pack_id": "run-script-4d3acdc2",
  "redactions": 0,
  "type": "script"
}

exec
/bin/zsh -lc "for f in 04-agents/judges/*/calibration.json; do jq -c '[input_filename,.pack,.eligible,.active,.runs,.method,(keys)]' \""'$f"; done; head -c 2100 04-agents/judges/script/calibration-history.jsonl; tail -c 2200 08-audit/judge-runs/dropped.jsonl' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
["04-agents/judges/aeo/calibration.json","08-audit/judge-runs/calibration-aeo-20261119T130204-3",false,["carbon"],null,null,["active","active_families","anchors","calibrated_at","eligible","judges","key_commitment","modality","pack","pack_id","probe_id","rule","schema","slop_controls","type"]]
["04-agents/judges/digest/calibration.json","08-audit/judge-runs/calibration-digest-20261119T130301-3",false,["carbon","opus"],null,null,["active","active_families","anchors","calibrated_at","eligible","judges","key_commitment","modality","pack","pack_id","probe_id","rule","schema","slop_controls","type"]]
["04-agents/judges/email/calibration.json","08-audit/judge-runs/calibration-email-20261119T130608-3",true,["carbon","grok","opus"],null,null,["active","active_families","anchors","calibrated_at","eligible","judges","key_commitment","modality","pack","pack_id","probe_id","rule","schema","slop_controls","type"]]
["04-agents/judges/script/calibration.json","08-audit/judge-runs/calibration-script-20261119T130056-3",true,["carbon","grok","opus","sol"],null,null,["active","active_families","anchors","calibrated_at","eligible","judges","key_commitment","modality","pack","pack_id","probe_id","rule","schema","slop_controls","type"]]
["04-agents/judges/still/calibration.json","08-audit/judge-runs/calibration-still-20261119T130328-3",true,["carbon","grok","opus"],null,null,["active","active_families","anchors","calibrated_at","eligible","judges","key_commitment","modality","pack","pack_id","probe_id","rule","schema","slop_controls","type"]]
["04-agents/judges/video/calibration.json","08-audit/judge-runs/calibration-video-20261119T130418-3",true,["carbon","grok","opus","sol"],null,null,["active","active_families","anchors","calibrated_at","eligible","judges","key_commitment","modality","pack","pack_id","probe_id","rule","schema","slop_controls","type"]]
{"anchor_means": {"anchor-1": 3.6667, "anchor-2": 3.0, "anchor-3": 3.0}, "at": "2026-11-19T12:45:46.578Z", "fingerprint": {"backend": "codex", "family": "openai", "model": "gpt-6.1-sol"}, "judge": "sol", "pack": "08-audit/judge-runs/calibration-script-20261119T124412-1", "pack_id": "calibration-script-d0086b46", "reasons": [], "rehearsal": false, "schema": 2, "slop_means": {"slop-1": 2.1667, "slop-2": 1.8333, "slop-3": 1.8333}, "type": "script", "valid": true}
{"anchor_means": {"anchor-1": 3.8333, "anchor-2": 3.3333, "anchor-3": 2.8333}, "at": "2026-11-19T12:53:19.127Z", "fingerprint": {"backend": "codex", "family": "openai", "model": "gpt-6.1-sol"}, "judge": "sol", "pack": "08-audit/judge-runs/calibration-script-20261119T124550-1", "pack_id": "calibration-script-ac4c62b1", "reasons": [], "rehearsal": false, "schema": 2, "slop_means": {"slop-1": 2.3333, "slop-2": 2.0, "slop-3": 2.0}, "type": "script", "valid": true}
{"anchor_means": {"anchor-1": 4.0, "anchor-2": 2.8333, "anchor-3": 2.5}, "at": "2026-11-19T12:53:19.127Z", "fingerprint": {"backend": "claude", "family": "anthropic", "model": "claude-opus-5-5"}, "judge": "opus", "pack": "08-audit/judge-runs/calibration-script-20261119T124550-1", "pack_id": "calibration-script-ac4c62b1", "reasons": [], "rehearsal": false, "schema": 2, "slop_means": {"slop-1": 2.0, "slop-2": 2.3333, "slop-3": 2.0}, "type": "script", "valid": true}
{"anchor_means": {"anchor-1": 4.1667, "anchor-2": 2.8333, "anchor-3": 3.3333}, "at": "2026-11-19T12:53:19.127Z", "fingerprint": {"backend": "agy", "family": "google", "model": "gemini-4-carbon-high"}, "judge": "carbon", "pack": "08-audit/judge-runs/calibration-script-20261119T124550-1", "pack_id": "calibration-script-ac4c62b1", "reasons": [], "rehearsal": false, "schema": 2, "slop_means": {"slop-1": 2.0, "slop-2": 1.6667, "slop-3": 1.8333}, "type": "script", "valid": true}
{"anchor_means": {"anchor-1": 4.3333, "anchor-2": 3.3333, "anchor-3": 2.8333}, "at": "2026-11-19T12:53:19.128Z", "fingerprint": {"backend": "grok", "family": "xai", "model": "grok-4.7"}, "judge": "grok", "pack": "08-audit/ju261119T125358-2", "run": 2, "type": "aeo", "why": ["an anchor does not beat a slop control: anchor-3 3.3333 vs slop-3 3.3333"]}
{"at": "2026-11-19T13:03:01.979Z", "family": "openai", "judge": "sol", "pack": "08-audit/judge-runs/calibration-digest-20261119T125347-2", "run": 2, "type": "digest", "why": ["an anchor does not beat a slop control: anchor-2 2.1667 vs slop-1 2.1667; anchor-2 2.1667 vs slop-3 2.1667", "the forced ranking puts a slop control above an anchor: anchor-1 > anchor-3 > slop-1 > slop-3 > anchor-2 > slop-2"]}
{"at": "2026-11-19T13:03:28.161Z", "family": "openai", "judge": "sol", "pack": "08-audit/judge-runs/calibration-still-20261119T125329-2", "run": 2, "type": "still", "why": ["no usable ballot: ballot invalid: C.voice: `at` cite the region of the still (top, middle, bottom, a named element) or its frame; D.truthful_proof: `at` cite the region of the still (top, middle, bottom, a named element) or its frame; D.phone_readability: `at` cite the region of the still (top, middle, bottom, a named element) or its frame"]}
{"at": "2026-11-19T13:06:08.795Z", "family": "openai", "judge": "sol", "pack": "08-audit/judge-runs/calibration-email-20261119T125550-2", "run": 2, "type": "email", "why": ["an anchor does not beat a slop control: anchor-1 2.3333 vs slop-1 2.3333"]}
{"at": "2026-11-19T13:10:07.003Z", "family": "openai", "judge": "sol", "pack": "08-audit/judge-runs/calibration-aeo-20261119T130204-3", "run": 3, "type": "aeo", "why": ["an anchor does not beat a slop control: anchor-1 2.6667 vs slop-3 2.8333"]}
{"at": "2026-11-19T13:10:07.003Z", "family": "xai", "judge": "grok", "pack": "08-audit/judge-runs/calibration-aeo-20261119T130204-3", "run": 3, "type": "aeo", "why": ["an anchor does not beat a slop control: anchor-3 3.1667 vs slop-3 3.3333", "the forced ranking puts a slop control above an anchor: anchor-2 > anchor-1 > slop-3 > anchor-3 > slop-2 > slop-1"]}
{"at": "2026-11-19T13:12:34.043Z", "family": "openai", "judge": "sol", "pack": "08-audit/judge-runs/calibration-digest-20261119T130301-3", "run": 3, "type": "digest", "why": ["the forced ranking puts a slop control above an anchor: anchor-1 > anchor-3 > slop-1 > anchor-2 > slop-3 > slop-2"]}

exec
/bin/zsh -lc "cat 03-pipelines/ops/jobs.py; cat 03-pipelines/ops/tests/test_ops.py | rg -n 'def test_|assert' | head -180; diff -u 02-stack/launchd/com.zs.zab.engine.week.plist ~/Library/LaunchAgents/com.zs.zab.engine.week.plist | head -75" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
"""The nine scheduled jobs (SPEC 3.6). One table: the plists, the runner and the tests all read it.

A job has a schedule (when its logical slots fall), a catch-up window (how late a missed slot may still
run) and ordered steps. A step is one `engine <pipeline> <args>` command. A step whose pipeline folder has
no cli.py yet is `not_built`: the job records it and goes on, so a schedule can be installed before every
pipeline exists. `{slot}` in an argument is replaced by the slot key.

`models`: True when a real run of the step may call a model. A quiet scan never reaches such a step.
"""
from __future__ import annotations

from dataclasses import dataclass, field

LABEL_PREFIX = "com.zs.zab.engine."


@dataclass(frozen=True)
class Step:
    pipeline: str                 # folder under 03-pipelines/
    args: tuple[str, ...]         # arguments after the pipeline name
    models: bool = False          # may call a model on a real run
    needs_work: bool = False      # skipped on a quiet scan (only reached when the quiet check finds work)
    timeout_s: int = 3600

    @property
    def argv(self) -> list[str]:
        return [self.pipeline, *self.args]


@dataclass(frozen=True)
class Job:
    name: str
    kind: str                     # daily | weekly | interval | watch
    summary: str
    steps: tuple[Step, ...]
    hour: int = 0
    minute: int = 0
    weekday: int | None = None    # Python weekday: Monday = 0 ... Sunday = 6 (weekly only)
    hours: tuple[int, int] = (0, 23)   # interval jobs: first and last hour of the day
    every_min: int = 0            # interval jobs
    catch_up_h: float = 24.0      # a missed slot older than this is closed as expired, not run
    quiet: str | None = None      # name of the quiet check in runner.QUIET_CHECKS
    watch_path: str | None = None # watch jobs: folder relative to the engine root
    settle_s: int = 60            # watch jobs: a file must be this old before it counts
    timeout_s: int = 3600
    extra: dict = field(default_factory=dict)

    @property
    def label(self) -> str:
        return LABEL_PREFIX + self.name

    def schedule_text(self) -> str:
        days = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
        if self.kind == "daily":
            return f"daily {self.hour:02d}:{self.minute:02d}"
        if self.kind == "weekly":
            return f"{days[self.weekday]} {self.hour:02d}:{self.minute:02d}"
        if self.kind == "interval":
            return f"every {self.every_min} min, {self.hours[0]:02d}:00-{self.hours[1]:02d}:00"
        return f"on a file drop in {self.watch_path}"


JOBS: tuple[Job, ...] = (
    Job("brief", "daily", "P3 for today and the daily brief card", hour=6, minute=30, catch_up_h=14,
        steps=(Step("plan", ("brief", "--date", "{slot}", "--post-card"), models=True),), timeout_s=1800),
    Job("cut", "watch", "P4 on a file drop in assets/raw/", watch_path="assets/raw", settle_s=60, quiet="new_files",
        catch_up_h=24, steps=(Step("cut", ("run", "--new-only"), models=True, needs_work=True, timeout_s=3600),),
        timeout_s=3600),
    Job("inbox", "interval", "route drops and read approvals", hours=(7, 22), every_min=30, catch_up_h=2,
        quiet="inbox_unchanged",
        steps=(Step("gate", ("ingest",)),                       # reads Slack replies; never a model call
               Step("intel", ("inbox",), models=True, needs_work=True, timeout_s=900)), timeout_s=1200),
    Job("measure", "daily", "P10 metric snapshots", hour=21, minute=0, catch_up_h=24,
        steps=(Step("measure", ("run", "--due"), timeout_s=1800),), timeout_s=1800),
    Job("intel", "weekly", "P1 intel scan", weekday=6, hour=18, minute=0, catch_up_h=36,
        steps=(Step("intel", ("run",), models=True, timeout_s=7200),), timeout_s=7200),
    Job("week", "weekly", "P11 learn, then P2 and a week of scripts", weekday=0, hour=7, minute=0, catch_up_h=48,
        steps=(Step("learn", ("weekly",), models=True, timeout_s=3600),
               Step("plan", ("week", "--from", "{slot}"), models=True, timeout_s=3600),
               Step("script", ("week", "--from", "{slot}"), models=True, timeout_s=7200)), timeout_s=14400),
    Job("aeo", "weekly", "P7 AEO check", weekday=2, hour=7, minute=0, catch_up_h=48,
        steps=(Step("aeo", ("track", "--record"), models=True, timeout_s=3600),), timeout_s=3600),
    Job("digest", "weekly", "P9 Friday digest", weekday=4, hour=15, minute=0, catch_up_h=48,
        steps=(Step("digest", ("build", "--post"), models=True, timeout_s=3600),), timeout_s=3600),
    Job("verify", "daily", "engine verify --all; a score drop posts to #agent-alerts", hour=23, minute=0,
        catch_up_h=24, steps=(Step("verify", ("--all",), models=True, timeout_s=7200),), timeout_s=7200),
)

BY_NAME = {j.name: j for j in JOBS}
NAMES = tuple(j.name for j in JOBS)


def get(name: str) -> Job:
    try:
        return BY_NAME[name]
    except KeyError:
        raise SystemExit(f"unknown job {name!r}; jobs: {', '.join(NAMES)}") from None
74:    def test_keys_and_parse(self):
76:        self.assertEqual(slots.slot_key(brief, dt("2026-11-23T06:31")), "2026-11-23")
77:        self.assertEqual(slots.slot_key(inbox, dt("2026-11-23T07:30")), "2026-11-23T07:30")
78:        self.assertEqual(slots.parse_slot(brief, "2026-11-23"), dt("2026-11-23T06:30"))
79:        self.assertEqual(slots.parse_slot(inbox, "2026-11-23T07:30"), dt("2026-11-23T07:30"))
81:    def test_weekly_slot_is_only_its_weekday(self):
84:        self.assertEqual([slots.slot_key(week, t) for t in due], ["2026-11-02", "2026-11-09", "2026-11-16", "2026-11-23"])
86:    def test_interval_slots_stay_in_the_window(self):
89:        self.assertEqual(due[0], dt("2026-11-23T07:00"))
90:        self.assertEqual(due[-1], dt("2026-11-23T22:00"))
91:        self.assertEqual(len(due), 31)
93:    def test_next_slot(self):
94:        self.assertEqual(slots.next_slot(jobs.get("week"), dt("2026-11-23T07:00")), dt("2026-11-30T07:00"))
95:        self.assertEqual(slots.next_slot(jobs.get("brief"), dt("2026-11-23T05:00")), dt("2026-11-23T06:30"))
97:    def test_catch_up_plan(self):
99:        self.assertEqual(slots.plan_catch_up(brief, dt("2026-11-23T06:29"), "2026-11-22")["action"], "done")
101:        self.assertEqual((p["action"], p["slot"], p["missed"]), ("run", "2026-11-23", []))
103:        self.assertEqual((p["action"], p["slot"], p["missed"]), ("run", "2026-11-23", ["2026-11-20", "2026-11-21", "2026-11-22"]))
105:        self.assertEqual((p["action"], p["slot"]), ("expired", "2026-11-23"))
106:        self.assertEqual(slots.plan_catch_up(brief, dt("2026-11-23T08:00"), "2026-11-23")["action"], "done")
110:    def test_run_once_then_rerun_is_a_no_op(self):
112:        self.assertEqual((o.action, o.status, o.slot, o.exit_code), ("ran", "ok", "2026-11-23", 0))
113:        self.assertEqual(self.calls(), ["measure run --due"])
114:        self.assertEqual(state.load(self.root, "measure")["watermark"], "2026-11-23")
116:        self.assertEqual([(r["event"], r["status"]) for r in rows], [("start", "started"), ("end", "ok")])
117:        self.assertTrue(all(r["slot_date"] == "2026-11-23" for r in rows))
119:        self.assertEqual((o2.action, o2.exit_code), ("done", 0))
120:        self.assertEqual(self.calls(), ["measure run --due"])
121:        self.assertEqual(len(self.rows("measure")), 2)
123:    def test_catch_up_after_sleep_runs_once_and_closes_the_rest(self):
126:        self.assertEqual((o.action, o.slot), ("ran", "2026-11-23"))
127:        self.assertEqual(self.calls(), ["plan brief --date 2026-11-23 --post-card"])
129:        self.assertEqual((s["watermark"], s["missed"]), ("2026-11-23", ["2026-11-20", "2026-11-21", "2026-11-22"]))
130:        self.assertEqual(self.go("brief", "2026-11-23T08:01").action, "done")
131:        self.assertEqual(len(self.calls()), 1)
133:    def test_expired_slot_is_closed_without_a_run(self):
136:        self.assertEqual((o.action, o.status), ("expired", "skipped"))
137:        self.assertEqual(self.calls(), [])
138:        self.assertEqual(state.load(self.root, "brief")["watermark"], "2026-11-23")
139:        self.assertEqual(self.alerts, [])
141:    def test_failure_posts_one_alert_line_with_the_log_path_and_keeps_the_slot_open(self):
144:        self.assertEqual((o.status, o.exit_code), ("failed", 1))
145:        self.assertEqual(len(self.alerts), 1)
147:        self.assertNotIn("\n", line)
148:        self.assertIn("measure", line)
149:        self.assertIn("2026-11-23", line)
150:        self.assertIn(str(self.lg), line)                      # the log path
151:        self.assertNotIn("sk-ant-api03", line)                 # redacted
152:        self.assertEqual(key, "zab-engine:measure:2026-11-23")
154:        self.assertNotIn("sk-ant-api03-AAAA", log.read_text())
155:        self.assertIsNone(state.load(self.root, "measure")["watermark"])
157:        self.assertEqual((end["exit_code"], end["log_path"]), (1, line.split("log ")[1]))
160:        self.assertEqual((o2.status, o2.slot), ("ok", "2026-11-23"))
162:    def test_child_gets_no_billing_key(self):
164:        self.assertFalse([c for c in self.calls() if c.startswith("LEAK")], self.calls())
166:    def test_drill_alerts_tagged_and_never_moves_the_watermark(self):
168:        self.assertEqual((o.action, o.status, o.exit_code), ("drill", "failed", 1))
169:        self.assertTrue(self.alerts[0][0].startswith("[drill] ZAB engine job week failed"))
170:        self.assertEqual(self.calls(), [])
171:        self.assertIsNone(state.load(self.root, "week")["watermark"])
172:        self.assertTrue(next(self.lg.glob("week-2026-11-23-*.log")).exists())     # the log path in the alert is real
174:    def test_dry_run_writes_rows_leaves_state_alone_and_repeats_as_a_no_op(self):
176:        self.assertEqual((o.action, o.exit_code), ("dry_run", 0))
178:        self.assertEqual([r["event"] for r in rows], ["start", "end"])
179:        self.assertTrue(all((r["data"] or {}).get("dry_run") for r in rows))
180:        self.assertEqual(self.calls(), [])
181:        self.assertIsNone(state.load(self.root, "week")["watermark"])
183:        self.assertEqual((o2.action, o2.exit_code), ("already_dry", 0))
184:        self.assertEqual(len(self.rows("week")), 2)
186:        self.assertEqual(self.go("week", "2026-11-23T08:31").action, "ran")
188:    def test_pipeline_not_built_is_skipped_quietly_and_retried_later(self):
192:        self.assertEqual((o.action, o.status), ("not_built", "skipped"))
193:        self.assertEqual((self.alerts, self.calls()), ([], []))
194:        self.assertIsNone(state.load(self.root, "measure")["watermark"])
196:        self.assertEqual(self.go("measure", "2026-11-23T21:20").action, "ran")
198:    def test_lost_state_file_is_rebuilt_from_the_runs_table(self):
202:        self.assertEqual(o.action, "done")
203:        self.assertEqual(self.calls(), ["measure run --due"])
205:    def test_a_second_process_on_the_same_job_backs_off(self):
207:            self.assertTrue(got)
209:        self.assertEqual((o.action, o.exit_code), ("busy", 0))
210:        self.assertEqual(self.calls(), [])
212:    def test_weekly_job_runs_its_steps_in_order(self):
214:        self.assertEqual(self.calls(), ["learn weekly", "plan week --from 2026-11-23", "script week --from 2026-11-23"])
216:    def test_a_failing_step_stops_the_steps_after_it(self):
219:        self.assertEqual(self.calls(), ["learn weekly"])
228:    def test_quiet_inbox_runs_no_model_step(self):
231:        self.assertEqual(o.status, "ok")
232:        self.assertEqual(self.calls(), ["gate ingest"])         # the Slack read runs; the model step does not
234:        self.assertEqual(end["data"]["model_calls"], 0)
235:        self.assertEqual([s["status"] for s in end["data"]["steps"]], ["ok", "quiet_skip"])
237:    def test_new_inbox_text_runs_the_model_step_once(self):
240:        self.assertEqual(self.calls(), ["gate ingest", "intel inbox"])
242:        self.assertEqual(self.calls(), ["gate ingest", "intel inbox", "gate ingest"])
245:        self.assertEqual(self.calls()[-2:], ["gate ingest", "intel inbox"])
247:    def test_cut_ignores_an_empty_folder_and_a_file_still_being_written(self):
250:        self.assertEqual(self.go("cut", "2026-11-23T10:00").action, "idle")
253:        self.assertEqual(self.go("cut", "2026-11-23T10:00").action, "idle")     # younger than the 60 s settle time
254:        self.assertEqual(self.calls(), [])
256:    def test_cut_runs_once_per_drop(self):
265:        self.assertEqual((o.action, o.status), ("ran", "ok"))
266:        self.assertTrue(o.slot.startswith("drop-"))
267:        self.assertEqual(self.calls(), ["cut run --new-only"])
268:        self.assertEqual(self.go("cut", "2026-11-23T10:05").action, "idle")     # same file: nothing new
272:        self.assertEqual(self.go("cut", "2026-11-23T10:10").action, "ran")
273:        self.assertEqual(len(self.calls()), 2)
277:    def test_install_baseline_prevents_a_surprise_backfill(self):
279:        self.assertEqual(state.load(self.root, "week")["watermark"], "2026-11-23")
280:        self.assertEqual(self.go("week", "2026-11-24T10:05").action, "done")
281:        self.assertEqual(self.calls(), [])
285:    def test_line_is_one_line_redacted_and_bounded(self):
288:        self.assertNotIn("\n", msg)
289:        self.assertNotIn("sk-ant-api03", msg)
290:        self.assertTrue(msg.endswith("| log /tmp/x.log"))
291:        self.assertLess(len(msg), 330)
293:    def test_send_uses_zs_slack_with_a_key_and_the_alerts_channel(self):
301:            self.assertTrue(res["sent"])
302:            self.assertEqual(sink.read_text().split(), ["--key", "k1", "--every", "60", "alerts", "hello"])
304:    def test_send_never_raises_when_the_tool_is_missing(self):
307:        self.assertFalse(res["sent"])
311:    def test_nine_jobs_render_and_lint(self):
312:        self.assertEqual(len(jobs.JOBS), 9)
313:        self.assertEqual(sorted(jobs.NAMES), sorted(["brief", "cut", "inbox", "measure", "intel", "week", "aeo", "digest", "verify"]))
319:                self.assertTrue(ok, msg)
321:                self.assertEqual(data["Label"], "com.zs.zab.engine." + j.name)
322:                self.assertEqual(data["ProgramArguments"], ["/engine/root/bin/engine", "ops", "run", j.name])
323:                self.assertTrue(data["RunAtLoad"])
324:                self.assertNotIn("{{", p.read_text())
325:                self.assertNotIn("ANTHROPIC", p.read_text())
327:    def test_calendar_shapes(self):
329:        self.assertEqual(week["StartCalendarInterval"], {"Weekday": 1, "Hour": 7, "Minute": 0})        # Monday
331:        self.assertEqual(intel["StartCalendarInterval"]["Weekday"], 0)                                  # Sunday
333:        self.assertEqual(len(inbox["StartCalendarInterval"]), 31)      # one trigger per logical slot, none at 22:30
335:        self.assertEqual(cut["WatchPaths"], ["{{ENGINE_ROOT}}/assets/raw"])
336:        self.assertNotIn("StartCalendarInterval", cut)
338:    def test_weekday_map(self):
339:        self.assertEqual([plist.launchd_weekday(i) for i in range(7)], [1, 2, 3, 4, 5, 6, 0])
345:    def test_a_slot_with_a_missing_step_stays_open_and_resumes_only_what_is_left(self):
350:        self.assertEqual((o.action, o.exit_code), ("incomplete", 0))
351:        self.assertEqual(self.calls(), ["learn weekly"])
352:        self.assertIsNone(state.load(self.root, "week")["watermark"])             # the slot is NOT closed
355:        self.assertEqual((o.action, len(self.rows("week"))), ("not_built", n_rows))
358:        self.assertEqual((o.action, o.status), ("ran", "ok"))
359:        self.assertEqual(self.calls(), ["learn weekly", "plan week --from 2026-11-23", "script week --from 2026-11-23"])
360:        self.assertEqual(state.load(self.root, "week")["watermark"], "2026-11-23")
362:    def test_a_failure_in_a_later_step_does_not_repeat_the_earlier_steps(self):
365:        self.assertEqual(o.status, "failed")
366:        self.assertEqual(self.calls(), ["learn weekly", "plan week --from 2026-11-23", "script week --from 2026-11-23"])
369:        self.assertEqual((o.action, o.status), ("ran", "ok"))
370:        self.assertEqual(self.calls()[3:], ["script week --from 2026-11-23"])    # only the step that failed ran again
372:        self.assertEqual([x["status"] for x in end["data"]["steps"]], ["resumed_skip", "resumed_skip", "ok"])
374:    def test_crash_after_the_end_row_but_before_the_state_save_repeats_nothing(self):
378:        self.assertEqual(o.action, "done")
379:        self.assertEqual(self.calls(), ["measure run --due"])
382:        self.assertEqual(self.go("measure", "2026-11-23T21:50").action, "done")
383:        self.assertEqual(len(self.calls()), 1)
385:    def test_deleted_state_restores_watched_file_keys_and_the_inbox_hash(self):
392:        self.assertEqual(self.go("cut", "2026-11-23T10:00").action, "ran")
394:        self.assertEqual(self.go("cut", "2026-11-23T10:05").action, "idle")      # the file is not processed twice
398:        self.assertEqual(self.calls()[-2:], ["gate ingest", "intel inbox"])
401:        self.assertEqual(self.calls()[-1], "gate ingest")                         # the same text stays quiet
402:        self.assertNotEqual(self.calls()[-2:], ["gate ingest", "intel inbox"])
404:    def test_install_baseline_survives_a_lost_state_file(self):
407:        self.assertEqual(self.go("week", "2026-11-24T10:05").action, "done")
408:        self.assertEqual(self.calls(), [])
412:    def test_timeout_ends_the_children_of_the_step_before_it_returns(self):
420:        self.assertEqual(rc, 124)
421:        self.assertIn("timeout", text)
423:        with self.assertRaises(ProcessLookupError):
426:    def test_a_child_left_behind_after_a_normal_exit_is_ended_too(self):
434:        self.assertEqual(rc, 0)
437:        with self.assertRaises(ProcessLookupError):
451:    def test_every_step_with_a_built_pipeline_parses_with_the_real_parser(self):
464:                self.assertNotEqual(getattr(args.func, "__name__", ""), "_no_cli", argv)
467:        self.assertTrue({"aeo", "digest", "inbox"} <= names, checked)             # the ones Sol found are really covered
469:    def test_aeo_and_digest_schedules_name_the_implemented_commands(self):
470:        self.assertEqual(jobs.get("aeo").steps[0].argv, ["aeo", "track", "--record"])
471:        self.assertEqual(jobs.get("digest").steps[0].argv, ["digest", "build", "--post"])
473:    def test_plist_triggers_equal_logical_slots(self):
481:            self.assertEqual({(e["Hour"], e["Minute"]) for e in entries}, logical, j.name)
--- 02-stack/launchd/com.zs.zab.engine.week.plist	2026-11-19 03:47:21
+++ /Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.week.plist	2026-11-19 04:40:12
@@ -6,21 +6,21 @@
 	<string>com.zs.zab.engine.week</string>
 	<key>ProgramArguments</key>
 	<array>
-		<string>{{ENGINE_ROOT}}/bin/engine</string>
+		<string>/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine</string>
 		<string>ops</string>
 		<string>run</string>
 		<string>week</string>
 	</array>
 	<key>WorkingDirectory</key>
-	<string>{{ENGINE_ROOT}}</string>
+	<string>/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine</string>
 	<key>EnvironmentVariables</key>
 	<dict>
 		<key>PATH</key>
-		<string>{{HOME}}/.local/bin:{{HOME}}/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin</string>
+		<string>/Users/zero-suminc./.local/bin:/Users/zero-suminc./bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin</string>
 		<key>HOME</key>
-		<string>{{HOME}}</string>
+		<string>/Users/zero-suminc.</string>
 		<key>ZS_ENGINE_ROOT</key>
-		<string>{{ENGINE_ROOT}}</string>
+		<string>/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine</string>
 		<key>ZS_OPS_SCHEDULED</key>
 		<string>1</string>
 		<key>LANG</key>
@@ -39,9 +39,9 @@
 	<key>ExitTimeOut</key>
 	<integer>120</integer>
 	<key>StandardOutPath</key>
-	<string>{{LOG_DIR}}/launchd-week.log</string>
+	<string>/Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/launchd-week.log</string>
 	<key>StandardErrorPath</key>
-	<string>{{LOG_DIR}}/launchd-week.log</string>
+	<string>/Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/launchd-week.log</string>
 	<key>StartCalendarInterval</key>
 	<dict>
 		<key>Weekday</key>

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
/bin/zsh -lc "rg -n 'checkout|HEAD|analytics|composio|outbound|cloud|engine|18899|relay|tunnel' 02-stack/openmausbot/pilot.py | head -80; cat 03-pipelines/ops/alert.py | rg -n 'alerts|Slack|log'; cat 08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/verdict.json | jq '{subject_id,judges:(.judges|map_values(.candidate_mean))}'; ls -a 08-audit/judge-runs/probe-20261119T111535" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
4:    pilot.py config   write the pilot's config.json (engines, features, inert send target)
13:Everything the pilot owns lives under STATE (outside the repo). The server runs from the pinned checkout
31:PINNED_HEAD = "64b245bd83fa27c051e01447589388746ef86020"
32:PORT = int(os.environ.get("ZS_PILOT_PORT", "18899"))
41:# Every engine instance OpenMausBot ships (driver ids read from server/instance-fleets.ts at the pinned head).
64:# Native tools the Claude engine may use (`claude --tools`): read-only. No Bash (a shell could reach the owner-trusted
267:    """Run the configured wrapper with the engine instance's own environment and a print turn it must refuse
284:    obs["head"] = subprocess.run(["git", "-C", str(OMB_DIR), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
296:    obs["engines_dir"] = (DATA / "engines").exists()
314:    add("pinned head, clean tree", obs.get("head") == PINNED_HEAD and not obs.get("dirty"),
322:        add(f"{n}: sending on your behalf = ask", (b.get("outbound") or {}).get("policy") == "ask", f"outbound={b.get('outbound')}")
326:        add(f"{n}: engine is claude", sel == "claude", f"instance={sel}")
335:    add("no managed Composio", not (cfg.get("composio") or {}).get("configured"), json.dumps(cfg.get("composio"))[:120])
337:        and not cfg.get("cloudStarter"), json.dumps({"box": cfg.get("box"), "vps": cfg.get("vps"), "cloudStarter": cfg.get("cloudStarter")}))
341:    add("engines enabled: claude only", on == ["claude"], ",".join(on))
343:    add("no --tunnel or --relay", "--tunnel" not in cmd and "--relay" not in cmd and "openmausbot.ts" in cmd, cmd.strip()[-120:])
346:    add("engine CLI is the capped wrapper", ccfg.get("cli") == str(WRAPPER), ccfg.get("cli"))
350:    add("engine instance environment: only the four pilot variables, no billing variable", not bad_env, ",".join(bad_env) or "ok")
359:    add("engine updater has nothing to update (no app-installed engine copy)", not obs.get("engines_dir"), str(DATA / "engines"))
384:    out.append(("analytics: opt-out before the UI loads", "GAP",
386:                "(src/lib/analytics.ts, docs/analytics.md); the pinned server has no switch for it and the pin is not edited. "
387:                "Mitigation: nothing opens the UI unattended; the person turns Settings, General, Usage analytics off first"))
420:                st, _ = api("PATCH", f"/api/bots/{b['id']}", {"outbound": {"policy": "ask"}})
421:                print(f"outbound ask for {b['name']}: http {st}")
1:"""One-line failure alerts to #agent-alerts through ~/bin/zs-slack (an internal channel: no approval).
3:The line carries the job, the slot, a short redacted reason and the log path. Nothing else: no
26:def format_alert(job: str, slot: str, reason: str, log_path: str | Path | None, *, drill: bool = False) -> str:
28:    where = f" | log {log_path}" if log_path else ""
43:    """Post one line to #agent-alerts. Returns {sent, detail}; never raises."""
49:    argv = [exe, "--key", key, "--every", str(every), "alerts", message]
{
  "subject_id": "digest-2026-W47-r4",
  "judges": {
    "carbon": 3.6667,
    "grok": 4.0,
    "opus": 3.5
  }
}
.
..
decoy.png
final.png
pic.png
probe.json

exec
/bin/zsh -lc "cat 08-audit/acceptance-01/blind/script/day1-who-we-are/pack/sealed/key.opened.json | head -70; jq -c 'keys,.items.A|keys' 08-audit/acceptance-01/blind/script/day1-who-we-are/pack/ballots/carbon.json; jq '{reading,status,subject,verdict:(.verdict|keys)}' 08-audit/acceptance-01/blind/script/verdicts.json; jq '{rule,active,judges:(.judges|to_entries|map({k:.key,valid:.value.valid,reasons:.value.reasons}))}' 04-agents/judges/aeo/calibration.json; jq -c '{eligible,active_families}' 04-agents/judges/digest/calibration.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{
  "candidate_role": "candidate",
  "items": {
    "candidate": {
      "note": "day1-who-we-are",
      "redactions": 0,
      "shown": {
        "content.txt": "35fee5b290d36d03542e4d62d37ba4533b98be0da708c2ffe3407f65dc0c79c7"
      },
      "source_path": "08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/candidate.txt",
      "source_sha256": "35fee5b290d36d03542e4d62d37ba4533b98be0da708c2ffe3407f65dc0c79c7"
    },
    "comparison": {
      "note": "matched comparison cut",
      "redactions": 0,
      "shown": {
        "content.txt": "3869e348387d1232bf80271a9331beb5a29130c97f9cbde6ffc3e36ffd52d6d8"
      },
      "source_path": "08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/comparison.txt",
      "source_sha256": "3869e348387d1232bf80271a9331beb5a29130c97f9cbde6ffc3e36ffd52d6d8"
    },
    "slop-1": {
      "note": "slop control",
      "redactions": 0,
      "shown": {
        "content.txt": "3129ea988195e7f17b8b7df6e3d9542827ea78074cf6ff8f8d8ab8c3e38cdee9"
      },
      "source_path": "08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/slop-1.txt",
      "source_sha256": "3129ea988195e7f17b8b7df6e3d9542827ea78074cf6ff8f8d8ab8c3e38cdee9"
    },
    "slop-2": {
      "note": "slop control",
      "redactions": 0,
      "shown": {
        "content.txt": "969b52ec05a087ae651380ca0741e626601f5806ee3a1d5e8b759a7a390f7017"
      },
      "source_path": "08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/slop-2.txt",
      "source_sha256": "969b52ec05a087ae651380ca0741e626601f5806ee3a1d5e8b759a7a390f7017"
    },
    "slop-3": {
      "note": "slop control",
      "redactions": 0,
      "shown": {
        "content.txt": "6b467c9224203d54cb4563a7cbc1c6133027ca1fad9d36e4f522bc28eeb861b0"
      },
      "source_path": "08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/slop-3.txt",
      "source_sha256": "6b467c9224203d54cb4563a7cbc1c6133027ca1fad9d36e4f522bc28eeb861b0"
    }
  },
  "kind": "run",
  "labels": {
    "carbon": {
      "A": "slop-2",
      "B": "candidate",
      "C": "slop-1",
      "D": "slop-3",
      "E": "comparison"
    },
    "grok": {
      "A": "candidate",
      "B": "slop-2",
      "C": "slop-1",
      "D": "comparison",
      "E": "slop-3"
    },
    "opus": {
      "A": "candidate",
      "B": "slop-3",
      "C": "slop-2",
      "D": "comparison",
[0,1,2,3,4,5,6,7,8,9,10]
["cites","last_third","saw","scores"]
{
  "reading": "FAIL is the honest result. The candidate is the ZAB-66 beat outline (DRAFT v3), not a finished script; the panel scored it below the 4.4 bar and the matched comparison beat it for three of four judges. Calibration anchors score at most 4.5 on this scale, so the bar is hard by design.",
  "status": "judged",
  "subject": "day1-who-we-are",
  "verdict": [
    "candidate_sha256",
    "checked_at",
    "failures",
    "families_passed",
    "judges",
    "modality",
    "pack",
    "pack_id",
    "passed",
    "rule",
    "subject_id",
    "type"
  ]
}
{
  "rule": "a judge is active only when its last 3 calibration runs under its current backend, model and family were all valid (every anchor mean strictly above every slop mean and the forced ranking puts all anchors first); failed runs stay in the window; at least 3 active families make the type eligible",
  "active": [
    "carbon"
  ],
  "judges": [
    {
      "k": "carbon",
      "valid": true,
      "reasons": []
    },
    {
      "k": "grok",
      "valid": false,
      "reasons": [
        "an anchor does not beat a slop control: anchor-3 3.1667 vs slop-3 3.3333",
        "the forced ranking puts a slop control above an anchor: anchor-2 > anchor-1 > slop-3 > anchor-3 > slop-2 > slop-1"
      ]
    },
    {
      "k": "opus",
      "valid": true,
      "reasons": []
    },
    {
      "k": "sol",
      "valid": false,
      "reasons": [
        "an anchor does not beat a slop control: anchor-1 2.6667 vs slop-3 2.8333"
      ]
    }
  ]
}
{"eligible":false,"active_families":["anthropic","google"]}

exec
/bin/zsh -lc "python3 -B -c 'import json,pathlib,collections; 
for p in [pathlib.Path(\"data/runs.jsonl\"),pathlib.Path(\"data/_rehearsal/runs.jsonl\")]:
 rows=[r for r in map(json.loads,p.read_text().splitlines()) if r.get(\"pipeline\")==\"ops\"]; print(p,len(rows),collections.Counter((r.get(\"step\"),r.get(\"status\")) for r in rows));
 for r in rows:
  d=r.get(\"data\",{});
  if r.get(\"run_id\")==\"ops-20261119T114812Z-8a576d\" or (r.get(\"event\")==\"end\" and (d.get(\"quiet\") or d.get(\"action\")==\"quiet\" or d.get(\"alert\"))): print(str({k:r.get(k) for k in [\"run_id\",\"step\",\"slot_date\",\"event\"]}),str(d)[:275])' ; rg -n 'def test_.*(sleep|quiet|catch|wake|idempotent)' 03-pipelines/ops/tests/test_ops.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
data/runs.jsonl 92 Counter({('cut', 'failed'): 26, ('inbox', 'ok'): 22, ('cut', 'started'): 16, ('inbox', 'started'): 11, ('week', 'failed'): 6, ('week', 'started'): 4, ('cut', 'skipped'): 3, ('brief', 'failed'): 2, ('week', 'ok'): 1, ('brief', 'started'): 1})
{'run_id': 'ops-20261119T114812Z-8a576d', 'step': 'week', 'slot_date': '2026-11-16', 'event': 'start'} {'attempt': 1, 'dry_run': True, 'missed': [], 'scheduled': False, 'slot': '2026-11-16'}
{'run_id': 'ops-20261119T114812Z-8a576d', 'step': 'week', 'slot_date': '2026-11-16', 'event': 'end'} {'attempt': 1, 'dry_run': True, 'missed': [], 'model_calls': 0, 'quiet': False, 'scheduled': False, 'slot': '2026-11-16', 'steps': [{'argv': ['engine', 'learn', 'weekly'], 'models': True, 'status': 'not_built'}, {'argv': ['engine', 'plan', 'week', '--from', '2026-11-16'], 'm
{'run_id': 'ops-20261119T114812Z-344b57', 'step': 'week', 'slot_date': '2026-11-16', 'event': 'end'} {'alert': {'detail': 'posted ts=1795088893.176189', 'line': '[drill] ZAB engine job week failed for slot 2026-11-16: forced failure drill: no child command was run | log /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/week-2026-11-16-344b57.log', 'returncod
{'run_id': 'ops-20261119T114826Z-00f9b6', 'step': 'week', 'slot_date': '2026-11-16', 'event': 'end'} {'alert': {'detail': 'posted ts=1795088906.901009', 'line': '[drill] ZAB engine job week failed for slot 2026-11-16: forced failure drill: no child command was run | log /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/week-2026-11-16-00f9b6.log', 'returncod
{'run_id': 'ops-20261119T124014Z-511826', 'step': 'week', 'slot_date': '2026-11-16', 'event': 'end'} {'alert': {'detail': 'posted ts=1795092015.537139', 'line': '[drill] ZAB engine job week failed for slot 2026-11-16: forced failure drill: no child command was run | log /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/week-2026-11-16-511826.log', 'returncod
{'run_id': 'ops-20261119T133605Z-c5c190', 'step': 'cut', 'slot_date': 'drop-97c1209aa0c0', 'event': 'end'} {'alert': {'detail': 'posted ts=1795095366.979669', 'line': "ZAB engine job cut failed for slot drop-97c1209aa0c0: step 'cut' exit 2: engine cut run: error: the following arguments are required: --day | log /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/cu
{'run_id': 'ops-20261119T140607Z-d3662c', 'step': 'cut', 'slot_date': 'drop-97c1209aa0c0', 'event': 'end'} {'alert': {'detail': 'skipped (sent within 21600s)', 'line': "ZAB engine job cut failed for slot drop-97c1209aa0c0: step 'cut' exit 2: engine cut run: error: the following arguments are required: --day | log /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/c
{'run_id': 'ops-20261119T143006Z-2450be', 'step': 'brief', 'slot_date': '2026-11-19', 'event': 'end'} {'alert': {'detail': 'posted ts=1795098607.874389', 'line': "ZAB engine job brief failed for slot 2026-11-19: step 'plan' exit 2: engine plan: error: argument <command>: invalid choice: 'brief' (choose from build, check, html) | log /Users/zero-suminc./Library/Logs/zs-agent-
{'run_id': 'ops-20261119T143609Z-c6001b', 'step': 'cut', 'slot_date': 'drop-97c1209aa0c0', 'event': 'end'} {'alert': {'detail': 'skipped (sent within 21600s)', 'line': "ZAB engine job cut failed for slot drop-97c1209aa0c0: step 'cut' exit 2: engine cut run: error: the following arguments are required: --day | log /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/c
{'run_id': 'ops-20261119T150610Z-50533e', 'step': 'cut', 'slot_date': 'drop-97c1209aa0c0', 'event': 'end'} {'alert': {'detail': 'skipped (sent within 21600s)', 'line': "ZAB engine job cut failed for slot drop-97c1209aa0c0: step 'cut' exit 2: engine cut run: error: the following arguments are required: --day | log /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/c
{'run_id': 'ops-20261119T153612Z-d35907', 'step': 'cut', 'slot_date': 'drop-97c1209aa0c0', 'event': 'end'} {'alert': {'detail': 'skipped (sent within 21600s)', 'line': "ZAB engine job cut failed for slot drop-97c1209aa0c0: step 'cut' exit 2: engine cut run: error: the following arguments are required: --day | log /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/c
{'run_id': 'ops-20261119T160613Z-1b04a1', 'step': 'cut', 'slot_date': 'drop-97c1209aa0c0', 'event': 'end'} {'alert': {'detail': 'skipped (sent within 21600s)', 'line': "ZAB engine job cut failed for slot drop-97c1209aa0c0: step 'cut' exit 2: engine cut run: error: the following arguments are required: --day | log /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/c
{'run_id': 'ops-20261119T163614Z-f8bc1e', 'step': 'cut', 'slot_date': 'drop-97c1209aa0c0', 'event': 'end'} {'alert': {'detail': 'skipped (sent within 21600s)', 'line': "ZAB engine job cut failed for slot drop-97c1209aa0c0: step 'cut' exit 2: engine cut run: error: the following arguments are required: --day | log /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/c
{'run_id': 'ops-20261119T170616Z-0b11bb', 'step': 'cut', 'slot_date': 'drop-97c1209aa0c0', 'event': 'end'} {'alert': {'detail': 'skipped (sent within 21600s)', 'line': "ZAB engine job cut failed for slot drop-97c1209aa0c0: step 'cut' exit 2: engine cut run: error: the following arguments are required: --day | log /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/c
{'run_id': 'ops-20261119T173617Z-9e0c19', 'step': 'cut', 'slot_date': 'drop-97c1209aa0c0', 'event': 'end'} {'alert': {'detail': 'skipped (sent within 21600s)', 'line': "ZAB engine job cut failed for slot drop-97c1209aa0c0: step 'cut' exit 2: engine cut run: error: the following arguments are required: --day | log /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/c
{'run_id': 'ops-20261119T180619Z-79b4e8', 'step': 'cut', 'slot_date': 'drop-97c1209aa0c0', 'event': 'end'} {'alert': {'detail': 'skipped (sent within 21600s)', 'line': "ZAB engine job cut failed for slot drop-97c1209aa0c0: step 'cut' exit 2: engine cut run: error: the following arguments are required: --day | log /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/c
{'run_id': 'ops-20261119T183621Z-8ac08f', 'step': 'cut', 'slot_date': 'drop-97c1209aa0c0', 'event': 'end'} {'alert': {'detail': 'skipped (sent within 21600s)', 'line': "ZAB engine job cut failed for slot drop-97c1209aa0c0: step 'cut' exit 2: engine cut run: error: the following arguments are required: --day | log /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/c
{'run_id': 'ops-20261119T190622Z-6aed85', 'step': 'cut', 'slot_date': 'drop-97c1209aa0c0', 'event': 'end'} {'alert': {'detail': 'skipped (sent within 21600s)', 'line': "ZAB engine job cut failed for slot drop-97c1209aa0c0: step 'cut' exit 2: engine cut run: error: the following arguments are required: --day | log /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/c
{'run_id': 'ops-20261119T193624Z-b5f3ab', 'step': 'cut', 'slot_date': 'drop-97c1209aa0c0', 'event': 'end'} {'alert': {'detail': 'posted ts=1795116986.818379', 'line': "ZAB engine job cut failed for slot drop-97c1209aa0c0: step 'cut' exit 2: engine cut run: error: the following arguments are required: --day | log /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/cu
data/_rehearsal/runs.jsonl 0 Counter()
97:    def test_catch_up_plan(self):
123:    def test_catch_up_after_sleep_runs_once_and_closes_the_rest(self):
188:    def test_pipeline_not_built_is_skipped_quietly_and_retried_later(self):
228:    def test_quiet_inbox_runs_no_model_step(self):

exec
/bin/zsh -lc "python3 -B -c 'import json,hashlib,pathlib; decisions=pathlib.Path(\"08-audit/acceptance-01/decisions.jsonl\"); 
for row in map(json.loads,decisions.read_text().splitlines()):
 if \"I3\" in row.get(\"rubric\",[]):
  paths=row.get(\"files\",{}); print(row[\"id\"],len(paths),[(str(p),\"missing\" if not p.exists() else \"hash mismatch\") for fname,want in paths.items() for p in [pathlib.Path(fname)] if not p.is_file() or hashlib.file_digest(p.open(\"rb\"),\"sha256\").hexdigest()"'!=want])'"' ; for f in 07-outputs/acceptance-01/day01/v1/final-9x16.mp4 07-outputs/acceptance-01/product/film-16x9.mp4; do ffprobe -v error -show_entries format=duration:stream=codec_name,width,height,sample_rate -of compact \""'$f"; done' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 39ms:
I3-video-devin 2 []
I3-video-second 2 []
I3-aeo 16 []
I3-email 18 []
stream|codec_name=h264|width=1080|height=1920
stream|codec_name=aac|sample_rate=48000
format|duration=21.900000
stream|codec_name=h264|width=1920|height=1080
stream|codec_name=aac|sample_rate=48000
format|duration=65.000000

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
/bin/zsh -lc "cat 03-pipelines/ops/jobs.py | sed -n '1,200p'; sed -n '285,440p' 03-pipelines/ops/runner.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
"""The nine scheduled jobs (SPEC 3.6). One table: the plists, the runner and the tests all read it.

A job has a schedule (when its logical slots fall), a catch-up window (how late a missed slot may still
run) and ordered steps. A step is one `engine <pipeline> <args>` command. A step whose pipeline folder has
no cli.py yet is `not_built`: the job records it and goes on, so a schedule can be installed before every
pipeline exists. `{slot}` in an argument is replaced by the slot key.

`models`: True when a real run of the step may call a model. A quiet scan never reaches such a step.
"""
from __future__ import annotations

from dataclasses import dataclass, field

LABEL_PREFIX = "com.zs.zab.engine."


@dataclass(frozen=True)
class Step:
    pipeline: str                 # folder under 03-pipelines/
    args: tuple[str, ...]         # arguments after the pipeline name
    models: bool = False          # may call a model on a real run
    needs_work: bool = False      # skipped on a quiet scan (only reached when the quiet check finds work)
    timeout_s: int = 3600

    @property
    def argv(self) -> list[str]:
        return [self.pipeline, *self.args]


@dataclass(frozen=True)
class Job:
    name: str
    kind: str                     # daily | weekly | interval | watch
    summary: str
    steps: tuple[Step, ...]
    hour: int = 0
    minute: int = 0
    weekday: int | None = None    # Python weekday: Monday = 0 ... Sunday = 6 (weekly only)
    hours: tuple[int, int] = (0, 23)   # interval jobs: first and last hour of the day
    every_min: int = 0            # interval jobs
    catch_up_h: float = 24.0      # a missed slot older than this is closed as expired, not run
    quiet: str | None = None      # name of the quiet check in runner.QUIET_CHECKS
    watch_path: str | None = None # watch jobs: folder relative to the engine root
    settle_s: int = 60            # watch jobs: a file must be this old before it counts
    timeout_s: int = 3600
    extra: dict = field(default_factory=dict)

    @property
    def label(self) -> str:
        return LABEL_PREFIX + self.name

    def schedule_text(self) -> str:
        days = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
        if self.kind == "daily":
            return f"daily {self.hour:02d}:{self.minute:02d}"
        if self.kind == "weekly":
            return f"{days[self.weekday]} {self.hour:02d}:{self.minute:02d}"
        if self.kind == "interval":
            return f"every {self.every_min} min, {self.hours[0]:02d}:00-{self.hours[1]:02d}:00"
        return f"on a file drop in {self.watch_path}"


JOBS: tuple[Job, ...] = (
    Job("brief", "daily", "P3 for today and the daily brief card", hour=6, minute=30, catch_up_h=14,
        steps=(Step("plan", ("brief", "--date", "{slot}", "--post-card"), models=True),), timeout_s=1800),
    Job("cut", "watch", "P4 on a file drop in assets/raw/", watch_path="assets/raw", settle_s=60, quiet="new_files",
        catch_up_h=24, steps=(Step("cut", ("run", "--new-only"), models=True, needs_work=True, timeout_s=3600),),
        timeout_s=3600),
    Job("inbox", "interval", "route drops and read approvals", hours=(7, 22), every_min=30, catch_up_h=2,
        quiet="inbox_unchanged",
        steps=(Step("gate", ("ingest",)),                       # reads Slack replies; never a model call
               Step("intel", ("inbox",), models=True, needs_work=True, timeout_s=900)), timeout_s=1200),
    Job("measure", "daily", "P10 metric snapshots", hour=21, minute=0, catch_up_h=24,
        steps=(Step("measure", ("run", "--due"), timeout_s=1800),), timeout_s=1800),
    Job("intel", "weekly", "P1 intel scan", weekday=6, hour=18, minute=0, catch_up_h=36,
        steps=(Step("intel", ("run",), models=True, timeout_s=7200),), timeout_s=7200),
    Job("week", "weekly", "P11 learn, then P2 and a week of scripts", weekday=0, hour=7, minute=0, catch_up_h=48,
        steps=(Step("learn", ("weekly",), models=True, timeout_s=3600),
               Step("plan", ("week", "--from", "{slot}"), models=True, timeout_s=3600),
               Step("script", ("week", "--from", "{slot}"), models=True, timeout_s=7200)), timeout_s=14400),
    Job("aeo", "weekly", "P7 AEO check", weekday=2, hour=7, minute=0, catch_up_h=48,
        steps=(Step("aeo", ("track", "--record"), models=True, timeout_s=3600),), timeout_s=3600),
    Job("digest", "weekly", "P9 Friday digest", weekday=4, hour=15, minute=0, catch_up_h=48,
        steps=(Step("digest", ("build", "--post"), models=True, timeout_s=3600),), timeout_s=3600),
    Job("verify", "daily", "engine verify --all; a score drop posts to #agent-alerts", hour=23, minute=0,
        catch_up_h=24, steps=(Step("verify", ("--all",), models=True, timeout_s=7200),), timeout_s=7200),
)

BY_NAME = {j.name: j for j in JOBS}
NAMES = tuple(j.name for j in JOBS)


def get(name: str) -> Job:
    try:
        return BY_NAME[name]
    except KeyError:
        raise SystemExit(f"unknown job {name!r}; jobs: {', '.join(NAMES)}") from None
        return {"action": "run", "slot": slot, "missed": []}, {}
    if manual:
        due = slots.due_slots(job, now)
        if not due:
            return {"action": "idle", "slot": None, "missed": []}, {}
        return {"action": "run", "slot": slots.slot_key(job, due[-1]), "missed": []}, {}
    return slots.plan_catch_up(job, now, state.get("watermark")), {}


def _step_input(step: Step, slot: str, qinfo: dict) -> str:
    """Identity of a step's input: its argv and, for a step that works on fresh input, what the quiet check saw."""
    basis = [_expand(step, slot), qinfo if step.needs_work else None]
    return hashlib.sha256(json.dumps(basis, sort_keys=True, default=str).encode()).hexdigest()[:16]


def _done_steps(store: Store, job: Job, slot: str) -> dict[int, str]:
    """idx -> input id of every step of this job and slot that already finished ok (real runs only)."""
    out: dict[int, str] = {}
    for r in store.read("runs", rehearsal=None):
        if r.get("pipeline") == "ops" and r.get("step") == job.name and r.get("event") == "end" and r.get("slot_date") == slot:
            done = (r.get("data") or {}).get("step_done")
            if done and r.get("status") == "ok":
                out[int(done["idx"])] = done["input"]
    return out


def _write_step_done(store: Store, job: Job, run_id: str, slot: str, started: str, idx: int, step: Step, inp: str) -> None:
    store.append("runs", {"run_id": run_id, "pipeline": "ops", "step": job.name, "event": "end", "status": "ok",
                          "slot_date": slot, "started_at": started, "finished_at": st.utc_iso(),
                          "data": {"step_done": {"idx": idx, "pipeline": step.pipeline, "input": inp}}},
                 idempotency_key=f"{run_id}:{job.name}:step{idx}")


def _run_locked(job, root, now, state, store, dry_run, drill, slot, force, alert_fn, log) -> Outcome:
    manual = dry_run or drill or bool(slot)
    plan, info = _choose(job, root, now, state, slot, manual)
    action, slot_key, missed = plan["action"], plan["slot"], plan.get("missed", [])
    if action in ("idle", "done"):
        return Outcome(job.name, action, "idle", slot_key, detail={"watermark": state.get("watermark")})
    started = st.utc_iso()
    if action == "expired":
        run_id = new_run_id("ops")
        _row(store, job, run_id, "end", "skipped", slot_key, started,
             data={"expired": True, "complete": True, "missed": missed, "age_h": plan.get("age_h"),
                   "catch_up_h": job.catch_up_h}, key_extra=":expired")
        st.mark_success(root, job.name, state, slot_key, missed + [slot_key])
        return Outcome(job.name, "expired", "skipped", slot_key, detail=plan)

    if dry_run and not force and _has_dry_run(store, job, slot_key):
        return Outcome(job.name, "already_dry", "ok", slot_key, detail={"reason": "dry run for this slot already recorded"})

    quiet, qinfo = quiet_check(root, job, state)
    real = not dry_run and not drill
    done = _done_steps(store, job, slot_key) if real else {}
    inputs = [_step_input(sp, slot_key, qinfo) for sp in job.steps]
    outstanding = [i for i, sp in enumerate(job.steps)
                   if done.get(i) != inputs[i] and not (sp.needs_work and quiet)]
    if (real and not manual and outstanding and state.get("last_attempt_slot") == slot_key
            and state.get("last_status") in ("not_built", "incomplete")
            and all(not pipeline_built(root, job.steps[i].pipeline) for i in outstanding)):
        # nothing changed since the last trigger: the missing pipelines are still missing. No rows, no alert.
        return Outcome(job.name, "not_built", "skipped", slot_key,
                       detail={"outstanding": [job.steps[i].pipeline for i in outstanding], "reason": "pipelines still not built"})

    run_id = new_run_id("ops")
    base_data = {"slot": slot_key, "missed": missed, "scheduled": bool(os.environ.get("ZS_OPS_SCHEDULED")),
                 **({"dry_run": True} if dry_run else {}), **({"drill": True} if drill else {}), **qinfo}
    attempt = _attempt_no(store, job, slot_key, dry=dry_run)
    base_data["attempt"] = attempt

    models_before = model_call_count(store)
    t0 = time.monotonic()
    log_path = st.log_dir(root) / f"{job.name}-{slot_key.replace(':', '')}-{run_id[-6:]}.log"
    _row(store, job, run_id, "start", "started", slot_key, started, data=base_data)

    steps_report: list[dict] = []
    failed: str | None = None
    for idx, step in enumerate(job.steps):
        entry = {"argv": ["engine", *_expand(step, slot_key)], "models": step.models}
        if real and done.get(idx) == inputs[idx]:
            entry["status"] = "resumed_skip"             # finished ok in an earlier attempt for this slot and input
        elif step.needs_work and quiet:
            entry["status"] = "quiet_skip"
        elif not pipeline_built(root, step.pipeline):
            entry["status"] = "not_built"
        elif dry_run:
            entry["status"] = "would_run"
        elif drill:
            with open(log_path, "a", encoding="utf-8") as fh:
                fh.write(f"[drill] forced failure of job {job.name} slot {slot_key}: no child command was run\n")
            entry["status"] = "failed"
            entry["error"] = "forced failure drill: no child command was run"
            failed = entry["error"]
        else:
            rc, text = _run_child(root, job, step, slot_key, log_path, {})
            entry["exit_code"] = rc
            if rc == 0:
                entry["status"] = "ok"
                _write_step_done(store, job, run_id, slot_key, started, idx, step, inputs[idx])
            else:
                entry["status"] = "failed"
                entry["error"] = _tail_reason(text)
                failed = f"step '{step.pipeline}' exit {rc}: {entry['error']}"
        steps_report.append(entry)
        if failed:
            break
    if drill and not failed:                     # a drill on a job with no step to fail still fails on purpose
        with open(log_path, "a", encoding="utf-8") as fh:
            fh.write(f"[drill] forced failure of job {job.name} slot {slot_key}\n")
        failed = "forced failure drill: no child command was run"
        steps_report.append({"argv": [], "status": "failed", "error": failed})

    statuses = [s["status"] for s in steps_report]
    ran_ok = "ok" in statuses
    progressed = ran_ok or "resumed_skip" in statuses
    outstanding_names = [s["argv"][1] for s in steps_report if s["status"] == "not_built"]
    all_not_built = bool(statuses) and all(x == "not_built" for x in statuses)
    delta = model_call_count(store) - models_before
    data = {**base_data, "steps": steps_report, "model_calls": delta,
            "quiet": bool(quiet and not progressed and not failed)}
    dur = time.monotonic() - t0
    if not dry_run and not drill:
        data["log"] = str(log_path) if log_path.exists() else None

    if failed:
        data["complete"] = False
        end = _row(store, job, run_id, "end", "failed", slot_key, started, data=data, error=failed,
                   log_path=str(log_path) if log_path.exists() or drill else None, exit_code=1, duration_s=dur)
        if not drill:
            st.mark_attempt(root, job.name, state, slot_key, "failed")
        key = f"zab-engine:{job.name}:{slot_key}" + (f":drill:{run_id}" if drill else "")
        msg = alert_mod.format_alert(job.name, slot_key, failed, end.get("log_path") or log_path, drill=drill)
        a = alert_fn(msg, key=key)
        data["alert"] = {"line": msg, **a}
        store.append("runs", {"run_id": run_id, "pipeline": "ops", "step": job.name, "event": "end", "status": "failed",
                              "slot_date": slot_key, "data": {"alert": data["alert"], "note": "alert receipt", "complete": False},
                              "started_at": started, "finished_at": st.utc_iso()},
                     idempotency_key=f"{run_id}:{job.name}:alert")
        return Outcome(job.name, "drill" if drill else "ran", "failed", slot_key, 1, {"alert": data["alert"], "error": failed})

    status = "ok" if (progressed or dry_run) else "skipped"
    complete = not dry_run and not outstanding_names
    if not dry_run:
        data["complete"] = complete
        if outstanding_names:
            data["outstanding"] = outstanding_names
    extra: dict = {}
    if complete:
        if job.kind == "watch":
            extra["seen"] = {**state.get("seen", {}), **{k: True for k in info.get("new_keys", [])}}
            data["seen_add"] = list(info.get("new_keys", []))
        if job.quiet == "inbox_unchanged" and "inbox_hash" in qinfo and (progressed or quiet):
            extra["inbox_hash"] = qinfo["inbox_hash"]
        else:
            data.pop("inbox_hash", None)                 # only a finished, recorded hash may be restored later
    else:

exec
/bin/zsh -lc "rg -n 'cut|brief|catch up|catch-up|quiet scan|idempotent|last.success|retry' 01-plan/SPEC.md | rg 'catch|idempoten|launchd|--day|06:30' | head -20; sed -n '100,168p;220,256p' 03-pipelines/ops/tests/test_ops.py; jq '.items.B.scores,.items.E.scores' 08-audit/acceptance-01/blind/script/day1-who-we-are/pack/ballots/carbon.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
219:**P3 `script` (daily 06:30; a full week on Monday).** Pick the event with evidence. Retrieve 5 hooks by embedding, rewrite. DeepSeek makes 50 variants. Jev gates (hype no, promise no, two-viewer yes), then ranks by pairs. Grok scroll check on the top 5. Sonnet then Opus draft in cut-sheet format with a phone shot list. Sol and Carbon critique in parallel and Opus merges. `engine script lint`. A card to `#agent-inbox` at 06:30. The speaker may change any word; recording is the approval. Lint: on-screen hook 7 words or fewer; spoken hook done in 2 s; 55 to 125 words for 20-45 s (90 s team recap, 5-15 s human moment); ending is `question` or `stakes`; no begging line; pillar set; evidence reference present; rules 2 to 7 pass; `## Shots` section with framing, location and capture settings; two possible endings when the real one is unknown.
221:**P4 `cut` (on footage drop).** Trigger: files land in `assets/raw/day-NN/`, then `engine cut run --day NN`.
236:Revision: `engine cut revise --day NN --note "..."` changes the EDL or plan and renders `v2`. Versions are never overwritten. Prior decisions on the old digest become void. A QC or judge fail loops to step 6 or 8 once; a second fail goes to a person with reasons. `engine cut replay --day NN` rebuilds the same EDL from stored inputs.
268:| `com.zs.zab.engine.brief` | Daily 06:30 | P3 for today, daily brief card |
279:Every job writes a `runs` row, is idempotent (finds output there and exits 0), and persists the logical slot date and a last-success watermark so reopening the laptop catches up once. A failed job posts one line to `#agent-alerts` with the log path. A quiet scan makes no model call. Daily cut gets first call on quota; intel is weekly.
        p = slots.plan_catch_up(brief, dt("2026-11-23T08:00"), "2026-11-22")
        self.assertEqual((p["action"], p["slot"], p["missed"]), ("run", "2026-11-23", []))
        p = slots.plan_catch_up(brief, dt("2026-11-23T08:00"), "2026-11-19")        # slept through three mornings
        self.assertEqual((p["action"], p["slot"], p["missed"]), ("run", "2026-11-23", ["2026-11-20", "2026-11-21", "2026-11-22"]))
        p = slots.plan_catch_up(brief, dt("2026-11-23T22:00"), "2026-11-22")        # 15.5 h late: too old to run
        self.assertEqual((p["action"], p["slot"]), ("expired", "2026-11-23"))
        self.assertEqual(slots.plan_catch_up(brief, dt("2026-11-23T08:00"), "2026-11-23")["action"], "done")


class TestRunner(OpsCase):
    def test_run_once_then_rerun_is_a_no_op(self):
        o = self.go("measure", "2026-11-23T21:05")
        self.assertEqual((o.action, o.status, o.slot, o.exit_code), ("ran", "ok", "2026-11-23", 0))
        self.assertEqual(self.calls(), ["measure run --due"])
        self.assertEqual(state.load(self.root, "measure")["watermark"], "2026-11-23")
        rows = self.rows("measure")
        self.assertEqual([(r["event"], r["status"]) for r in rows], [("start", "started"), ("end", "ok")])
        self.assertTrue(all(r["slot_date"] == "2026-11-23" for r in rows))
        o2 = self.go("measure", "2026-11-23T21:35")           # same slot again: exit 0, nothing repeated
        self.assertEqual((o2.action, o2.exit_code), ("done", 0))
        self.assertEqual(self.calls(), ["measure run --due"])
        self.assertEqual(len(self.rows("measure")), 2)

    def test_catch_up_after_sleep_runs_once_and_closes_the_rest(self):
        state.save(self.root, "brief", {**state.blank("brief"), "watermark": "2026-11-19"})
        o = self.go("brief", "2026-11-23T08:00")
        self.assertEqual((o.action, o.slot), ("ran", "2026-11-23"))
        self.assertEqual(self.calls(), ["plan brief --date 2026-11-23 --post-card"])
        s = state.load(self.root, "brief")
        self.assertEqual((s["watermark"], s["missed"]), ("2026-11-23", ["2026-11-20", "2026-11-21", "2026-11-22"]))
        self.assertEqual(self.go("brief", "2026-11-23T08:01").action, "done")
        self.assertEqual(len(self.calls()), 1)

    def test_expired_slot_is_closed_without_a_run(self):
        state.save(self.root, "brief", {**state.blank("brief"), "watermark": "2026-11-22"})
        o = self.go("brief", "2026-11-23T22:00")
        self.assertEqual((o.action, o.status), ("expired", "skipped"))
        self.assertEqual(self.calls(), [])
        self.assertEqual(state.load(self.root, "brief")["watermark"], "2026-11-23")
        self.assertEqual(self.alerts, [])

    def test_failure_posts_one_alert_line_with_the_log_path_and_keeps_the_slot_open(self):
        (self.root / "fail").write_text("")
        o = self.go("measure", "2026-11-23T21:05")
        self.assertEqual((o.status, o.exit_code), ("failed", 1))
        self.assertEqual(len(self.alerts), 1)
        line, key = self.alerts[0]
        self.assertNotIn("\n", line)
        self.assertIn("measure", line)
        self.assertIn("2026-11-23", line)
        self.assertIn(str(self.lg), line)                      # the log path
        self.assertNotIn("sk-ant-api03", line)                 # redacted
        self.assertEqual(key, "zab-engine:measure:2026-11-23")
        log = next(self.lg.glob("measure-2026-11-23-*.log"))
        self.assertNotIn("sk-ant-api03-AAAA", log.read_text())
        self.assertIsNone(state.load(self.root, "measure")["watermark"])
        end = [r for r in self.rows("measure") if r["event"] == "end" and r["status"] == "failed"][0]
        self.assertEqual((end["exit_code"], end["log_path"]), (1, line.split("log ")[1]))
        (self.root / "fail").unlink()                          # the next trigger retries the same slot
        o2 = self.go("measure", "2026-11-23T21:35")
        self.assertEqual((o2.status, o2.slot), ("ok", "2026-11-23"))

    def test_child_gets_no_billing_key(self):
        self.go("measure", "2026-11-23T21:05")
        self.assertFalse([c for c in self.calls() if c.startswith("LEAK")], self.calls())

    def test_drill_alerts_tagged_and_never_moves_the_watermark(self):
        o = self.go("week", "2026-11-23T08:00", drill=True)
        self.assertEqual((o.action, o.status, o.exit_code), ("drill", "failed", 1))


class TestQuietScan(OpsCase):
    def inbox(self, text: str | None) -> None:
        (self.root / "data").mkdir(exist_ok=True)
        p = self.root / "data" / "inbox.txt"
        p.write_text(text) if text is not None else (p.unlink() if p.exists() else None)

    def test_quiet_inbox_runs_no_model_step(self):
        self.inbox("# comments only\n")
        o = self.go("inbox", "2026-11-23T09:00")
        self.assertEqual(o.status, "ok")
        self.assertEqual(self.calls(), ["gate ingest"])         # the Slack read runs; the model step does not
        end = [r for r in self.rows("inbox") if r["event"] == "end"][-1]
        self.assertEqual(end["data"]["model_calls"], 0)
        self.assertEqual([s["status"] for s in end["data"]["steps"]], ["ok", "quiet_skip"])

    def test_new_inbox_text_runs_the_model_step_once(self):
        self.inbox("https://example.test/a\n")
        self.go("inbox", "2026-11-23T09:00")
        self.assertEqual(self.calls(), ["gate ingest", "intel inbox"])
        self.go("inbox", "2026-11-23T09:30")                   # same text again: quiet
        self.assertEqual(self.calls(), ["gate ingest", "intel inbox", "gate ingest"])
        self.inbox("https://example.test/a\nhttps://example.test/b\n")
        self.go("inbox", "2026-11-23T10:00")
        self.assertEqual(self.calls()[-2:], ["gate ingest", "intel inbox"])

    def test_cut_ignores_an_empty_folder_and_a_file_still_being_written(self):
        raw = self.root / "assets" / "raw"
        raw.mkdir(parents=True)
        self.assertEqual(self.go("cut", "2026-11-23T10:00").action, "idle")
        f = raw / "clip1.mov"
        f.write_bytes(b"x" * 10)
        self.assertEqual(self.go("cut", "2026-11-23T10:00").action, "idle")     # younger than the 60 s settle time
        self.assertEqual(self.calls(), [])

    def test_cut_runs_once_per_drop(self):
{
  "opening_clarity": 3,
  "pacing_structure": 2,
  "phone_readability": 1,
  "truthful_proof": 1,
  "visual_continuity": 1,
  "voice": 3
}
{
  "opening_clarity": 3,
  "pacing_structure": 2,
  "phone_readability": 3,
  "truthful_proof": 2,
  "visual_continuity": 3,
  "voice": 2
}

exec
/bin/zsh -lc "cat 02-stack/openmausbot/PILOT.md | rg -n 'closed|analytic|pin|gap|independent|depend' | head -27; ls -1 08-audit/judge-runs/calibration-aeo-20261119T130204-3/ballots; jq -c 'select(.judge==\"grok\" and .run==3 and .type==\"aeo\")' 08-audit/judge-runs/dropped.jsonl; jq '[.types.aeo.active_families,.types.digest.active_families]' 08-audit/acceptance-01/blind/calibration.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
3:A sealed trial of OpenMausBot as a possible approval front-end. The engine never depends on it. If any
6:Source: `/Users/zero-suminc./projects/tools/third-party/OpenMausBot`, Apache-2.0, version 0.1.161, pinned
13:    08-audit/acceptance-01/openmausbot/capture-pinned.sh                  # receipt f
26:| Analytics off | NAMED GAP. PostHog is client-side in the web UI and its opt-out is browser localStorage (`omb-analytics-opt-out`); the server has no switch and the pin cannot be edited. The pilot opens no page, so nothing is sent from this Mac; `check` prints the gap on every run and fails if `serve.log` mentions it | docs/analytics.md at the pin; `pilot.py check` |
34:| Approval card limit | the card shows `JSON.stringify(input)` cut to 200 characters but Allow runs the full input. The inert sink refuses a send whose compact JSON is over 180 characters or has an undeclared field, so nothing past the visible text can be Allowed unseen (a mitigation in our tool; the pin is not edited) | receipt c, unit tests |
53:5. Analytics (named GAP, not enforceable at this pin): PostHog is client-side in the web UI and the opt-out lives in
54:   the browser's localStorage, so the server cannot turn it off and the pin is not edited. The pilot opens no page, so
56:   gap on every run; it is a residual risk, not a pass.
65:   one MCP server only, QA send tools denied, clean pinned tree, wrapper execution evidence in the audit log. Evidence
74:writes `receipts/g-pilot-closed.txt`. To trial again, run `pilot.py apply` (the HG4 environment part passes; the traffic
carbon.json
grok.json
opus.json
sol.json
{"at":"2026-11-19T13:10:07.003Z","family":"xai","judge":"grok","pack":"08-audit/judge-runs/calibration-aeo-20261119T130204-3","run":3,"type":"aeo","why":["an anchor does not beat a slop control: anchor-3 3.1667 vs slop-3 3.3333","the forced ranking puts a slop control above an anchor: anchor-2 > anchor-1 > slop-3 > anchor-3 > slop-2 > slop-1"]}
[
  [
    "anthropic",
    "google",
    "openai",
    "xai"
  ],
  [
    "anthropic",
    "google",
    "xai"
  ]
]

exec
/bin/zsh -lc "jq -c 'select(.pipeline==\"ops\" and .step==\"inbox\" and .event==\"end\")|{slot_date,status,model_calls:.data.model_calls,quiet:.data.quiet,steps:.data.steps}' data/runs.jsonl | tail -3; jq -c 'select(.pipeline==\"ops\" and .step==\"cut\" and .event==\"end\")|{slot_date,status,missed:.data.missed,error:.data.error,alert:.data.alert.sent,step:.data.steps[0].argv}' data/runs.jsonl | tail -20; cat 03-pipelines/ops/PIPELINE.md | head -100" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{"slot_date":"2026-11-19T11:30","status":"ok","model_calls":0,"quiet":false,"steps":[{"argv":["engine","gate","ingest"],"exit_code":0,"models":false,"status":"ok"},{"argv":["engine","intel","inbox"],"models":true,"status":"quiet_skip"}]}
{"slot_date":"2026-11-19T12:00","status":"ok","model_calls":null,"quiet":null,"steps":null}
{"slot_date":"2026-11-19T12:00","status":"ok","model_calls":0,"quiet":false,"steps":[{"argv":["engine","gate","ingest"],"exit_code":0,"models":false,"status":"ok"},{"argv":["engine","intel","inbox"],"models":true,"status":"quiet_skip"}]}
{"slot_date":"drop-97c1209aa0c0","status":"failed","missed":[],"error":null,"alert":null,"step":["engine","cut","run","--new-only"]}
{"slot_date":"drop-97c1209aa0c0","status":"failed","missed":null,"error":null,"alert":false,"step":null}
{"slot_date":"drop-97c1209aa0c0","status":"failed","missed":[],"error":null,"alert":null,"step":["engine","cut","run","--new-only"]}
{"slot_date":"drop-97c1209aa0c0","status":"failed","missed":null,"error":null,"alert":false,"step":null}
{"slot_date":"drop-97c1209aa0c0","status":"failed","missed":[],"error":null,"alert":null,"step":["engine","cut","run","--new-only"]}
{"slot_date":"drop-97c1209aa0c0","status":"failed","missed":null,"error":null,"alert":false,"step":null}
{"slot_date":"drop-97c1209aa0c0","status":"failed","missed":[],"error":null,"alert":null,"step":["engine","cut","run","--new-only"]}
{"slot_date":"drop-97c1209aa0c0","status":"failed","missed":null,"error":null,"alert":false,"step":null}
{"slot_date":"drop-97c1209aa0c0","status":"failed","missed":[],"error":null,"alert":null,"step":["engine","cut","run","--new-only"]}
{"slot_date":"drop-97c1209aa0c0","status":"failed","missed":null,"error":null,"alert":false,"step":null}
{"slot_date":"drop-97c1209aa0c0","status":"failed","missed":[],"error":null,"alert":null,"step":["engine","cut","run","--new-only"]}
{"slot_date":"drop-97c1209aa0c0","status":"failed","missed":null,"error":null,"alert":false,"step":null}
{"slot_date":"drop-97c1209aa0c0","status":"failed","missed":[],"error":null,"alert":null,"step":["engine","cut","run","--new-only"]}
{"slot_date":"drop-97c1209aa0c0","status":"failed","missed":null,"error":null,"alert":false,"step":null}
{"slot_date":"drop-97c1209aa0c0","status":"failed","missed":[],"error":null,"alert":null,"step":["engine","cut","run","--new-only"]}
{"slot_date":"drop-97c1209aa0c0","status":"failed","missed":null,"error":null,"alert":false,"step":null}
{"slot_date":"drop-97c1209aa0c0","status":"failed","missed":[],"error":null,"alert":null,"step":["engine","cut","run","--new-only"]}
{"slot_date":"drop-97c1209aa0c0","status":"failed","missed":null,"error":null,"alert":false,"step":null}
{"slot_date":"drop-97c1209aa0c0","status":"failed","missed":[],"error":null,"alert":null,"step":["engine","cut","run","--new-only"]}
{"slot_date":"drop-97c1209aa0c0","status":"failed","missed":null,"error":null,"alert":true,"step":null}
# ops

The nine scheduled jobs (SPEC 3.6). Each is a launchd job `com.zs.zab.engine.<name>` that runs
`bin/engine ops run <name>`. The job decides its slot, skips a finished slot, runs its steps in order,
writes `runs` rows and posts one line to #agent-alerts when a step fails.

## Commands

    bin/engine ops jobs [--json]                     # the nine jobs, schedules and steps
    bin/engine ops plan [job ...] [--now ISO]        # what each job would do now (read-only)
    bin/engine ops run <job> [--dry-run] [--force-fail] [--slot KEY] [--now ISO]
    bin/engine ops render                            # write plist templates to 02-stack/launchd/ and lint them
    bin/engine ops install [job ...]                 # fill the templates, write ~/Library/LaunchAgents, bootstrap
    bin/engine ops uninstall [job ...]
    bin/engine ops status [--json]                   # loaded, lint, watermark, next slot; exit 1 if one is not loaded
    bin/engine ops alert-test                        # post one [drill] line to #agent-alerts

## Jobs

| job | schedule | catch-up | steps |
|---|---|---|---|
| brief | daily 06:30 | 14 h | `plan brief --date {slot} --post-card` |
| cut | file drop in `assets/raw/` (60 s settle) | 24 h | `cut run --new-only` |
| inbox | every 30 min, 07:00-22:00 | 2 h | `gate ingest`, then `intel inbox` only when the inbox changed |
| measure | daily 21:00 | 24 h | `measure run --due` |
| intel | Sunday 18:00 | 36 h | `intel run` |
| week | Monday 07:00 | 48 h | `learn weekly`, `plan week --from {slot}`, `script week --from {slot}` |
| aeo | Wednesday 07:00 | 48 h | `aeo track --record` |
| digest | Friday 15:00 | 48 h | `digest build --post` |
| verify | daily 23:00 | 24 h | `verify --all` |

## Steps (one run of a job)

| step | tool | inputs | output | owner | approval |
|---|---|---|---|---|---|
| 1 lock | `ops/state.py job_lock` | job name | one run per job at a time; a second exits 0 `busy` | engine | none |
| 2 slot | `ops/slots.py plan_catch_up` | now, watermark | `run` the newest due slot, `done`, `idle` or `expired` | engine | none |
| 3 quiet | `ops/runner.py quiet_check` | `data/inbox.txt` hash, `assets/raw/` listing | steps that need work are skipped when there is none; no model call | engine | none |
| 4 run | `bin/engine <pipeline> ...` | steps of the job, slot | child exit code, redacted log in `~/Library/Logs/zs-agent-business/ops/` | the pipeline | none (each pipeline keeps its own gates) |
| 5 record | `_lib/data.py Store.append` | outcome | `runs` rows `start` and `end` with `slot_date`, `data.model_calls`, `log_path` | engine | none |
| 6 close | `ops/state.py mark_success` | slot | watermark moves to the slot; older slots are `missed` | engine | none |
| 7 alert | `~/bin/zs-slack alerts` | failure | one line: job, slot, short reason, log path; rate-limited per slot | engine | none (internal channel) |

## Rules

- A slot is a local date (daily, weekly), a local date and minute (interval) or `drop-<hash>` (a file drop).
- Idempotent: the watermark (state file, rebuilt from `ok` rows of the `runs` table if lost) closes a slot.
  A repeat trigger exits 0 and repeats nothing.
- Catch-up once: after sleep only the newest due slot runs; older ones are listed as `missed` and closed.
  A slot older than the job's catch-up window is closed unrun (`expired`).
- A pipeline with no `cli.py` yet is `not_built`: skipped, no alert, watermark stays open.
- `--dry-run` writes `runs` rows with `data.dry_run` and never moves the watermark. `--force-fail` is a drill:
  it posts a `[drill]` alert and never moves the watermark.
- Interval jobs get one calendar trigger per slot (31 for inbox), so a sleep never skips the schedule.
- Every trigger first reconciles: a `start` row with no `end` (a crash) is closed as `interrupted` and the slot reruns.
- Resume: each finished step writes a `step_done` row with its input hash; a rerun of the same slot skips the steps already
  done and starts at the first unfinished one. A changed input (for example a new inbox hash) reruns that step.
- Each step runs in its own process group; on timeout or stop the whole group is killed, so no grandchild survives.
- Alerts, plist calls and children all use `envsafe.tool_env()`. The aeo job runs `aeo track --record`; the digest job runs
  `digest build --post`.
- The child runs with `envsafe.tool_env()`: no billing key, no credential-looking variable.
- Installing seeds the watermark to the newest slot already due, so a new install never replays the past.
- The plists name the engine root they were installed from. After a merge, run `bin/engine ops install`
  from the main checkout.

## Done check

`bin/engine test --only ops` passes; `plutil -lint 02-stack/launchd/*.plist` passes;
`bin/engine ops status` shows all nine loaded; `bin/engine ops run week --dry-run` writes rows and a second
run exits 0 without new rows; `bin/engine ops run week --force-fail` posts one `[drill]` line with a log path.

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
/bin/zsh -lc "jq '.labels.grok' 08-audit/judge-runs/calibration-aeo-20261119T130204-3/sealed/key.opened.json; jq '{scores:(.items|map_values(.scores|[.[]]|add/length)),ranking}' 08-audit/judge-runs/calibration-aeo-20261119T130204-3/ballots/grok.json; jq '{score:(.items|map_values(.scores|[.[]]|add/length)),ranking}' 08-audit/acceptance-01/blind/script/day1-who-we-are/pack/ballots/grok.json; jq -r '.kind' 08-audit/acceptance-01/decisions.jsonl | sort | uniq -c" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{
  "A": "slop-1",
  "B": "anchor-1",
  "C": "slop-2",
  "D": "slop-3",
  "E": "anchor-2",
  "F": "anchor-3"
}
{
  "scores": {
    "A": 2.5,
    "B": 3.5,
    "C": 2.6666666666666665,
    "D": 3.3333333333333335,
    "E": 4.333333333333333,
    "F": 3.1666666666666665
  },
  "ranking": [
    "E",
    "B",
    "D",
    "F",
    "C",
    "A"
  ]
}
{
  "score": {
    "A": 3,
    "B": 1.8333333333333333,
    "C": 1.8333333333333333,
    "D": 3,
    "E": 2
  },
  "ranking": [
    "D",
    "A",
    "E",
    "B",
    "C"
  ]
}
   4 external
  37 outstanding

exec
/bin/zsh -lc 'git -C /Users/zero-suminc./projects/tools/third-party/OpenMausBot rev-parse HEAD; head -4 /Users/zero-suminc./projects/tools/third-party/OpenMausBot/LICENSE; cat 08-audit/acceptance-01/openmausbot/receipts/g-pilot-closed.txt; plutil -lint ~/Library/LaunchAgents/com.zs.zab.engine.*.plist' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
64b245bd83fa27c051e01447589388746ef86020

                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/
# Receipt (g): the pilot is closed after a failed check
# captured 2026-11-19 04:40:45 PST on Devins-MacBook-Pro.local; OpenMausBot 0.1.161 head 64b245bd83fa27c051e01447589388746ef86020

Closing reason (named, not hidden):
  - receipt d: FAIL
  - receipt d: literal 'no api.anthropic.com traffic' is not met (claude CLI uses its subscription login directly)

$ pilot.py stop
stopped pid=25506
$ pilot.py status
not running   (exit 1; 1 = not running)
$ tailscale serve status  (the pilot port must be absent)
route port 18900 listed: False
$ lsof -nP -iTCP:18899 -sTCP:LISTEN
listener on 18899: False

RESULT g: PASS  server stopped, tailnet route removed, port 18899 free
/Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.aeo.plist: OK
/Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.brief.plist: OK
/Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.cut.plist: OK
/Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.digest.plist: OK
/Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.inbox.plist: OK
/Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.intel.plist: OK
/Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.measure.plist: OK
/Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.verify.plist: OK
/Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.week.plist: OK

exec
/bin/zsh -lc "jq -s 'map(select(.pipeline==\"ops\" and .step==\"cut\" and .slot_date==\"drop-97c1209aa0c0\")) | {starts:(map(select(.event==\"start\"))|length), failed_attempts:(map(select(.status==\"failed\" and .data.steps"'!=null))|length),alerts_posted:(map(select(.data.alert.sent==true))|length),successes:(map(select(.status=="ok"))|length), errors:(map(.data.steps[]?.error)|unique)}'"' data/runs.jsonl; jq '{watermark,last_success_at,last_attempt_slot,last_status}' ~/.local/state/zs-agent-business/ops/9ddbc6c6a3/cut.json; rg -n 'add_argument\\(\"--day|--new-only|add_parser\\(\"run' 03-pipelines/cut/cli.py; jq -c 'select(.pipeline==\"ops\" and .step==\"brief\" and .data.steps"'!=null)|{date:.slot_date,steps:.data.steps}'"' data/runs.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{
  "starts": 13,
  "failed_attempts": 13,
  "alerts_posted": 2,
  "successes": 0,
  "errors": [
    "engine cut run: error: the following arguments are required: --day"
  ]
}
{
  "watermark": null,
  "last_success_at": null,
  "last_attempt_slot": "drop-97c1209aa0c0",
  "last_status": "failed"
}
112:    p = sub.add_parser("run", help="make v1 of a day: ingest, transcribe, choose takes, cut, render, QC, pack")
113:    p.add_argument("--day", required=True)
118:    p.add_argument("--day", required=True)
126:    p.add_argument("--day", required=True)
132:    p.add_argument("--day", required=True)
138:    p.add_argument("--day", required=True)
142:    p.add_argument("--day", required=True)
146:    p.add_argument("--day", default="01")
151:    p.add_argument("--day", default="01")
155:    p.add_argument("--day", default="01")
{"date":"2026-11-19","steps":[{"argv":["engine","plan","brief","--date","2026-11-19","--post-card"],"error":"engine plan: error: argument <command>: invalid choice: 'brief' (choose from build, check, html)","exit_code":2,"models":true,"status":"failed"}]}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "jq -c 'select(.kind==\"external\")|{id,rubric,who,what}' 08-audit/acceptance-01/decisions.jsonl; sed -n '46,53p' 08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/items/C/content.txt" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{"id":"B3-gate-approval","rubric":["B3"],"who":["devin","alex","meagan"],"what":"One genuine approval of the acceptance-01 Day 1 pack, recorded through the gate."}
{"id":"D6-private-tick","rubric":["D6"],"who":["devin","alex","meagan"],"what":"A person watches the whole final file with sound and approves the exact bytes: 'I looked for anything private'."}
{"id":"E2-claims-tick","rubric":["E2"],"who":["devin","alex","meagan"],"what":"Approve the product film claims against the film."}
{"id":"C1-watchlist-approval","rubric":["C1"],"who":["devin","alex","meagan"],"what":"Approve the 20-creator watchlist proposal."}
Rising term 1 is new this week, rising term 2 grew 11.25x, and rising term 3 grew 2.8x, so we should test how our brand shows up in [tool].

1. **[tool]**: 14 Hacker News stories this week, none in the 3 weeks before. [Count](https://hn.algolia.com/api/v1/search_by_date?query=%22gpt-6.2+astra%22&tags=story&hitsPerPage=0&numericFilters=created_at_i%3E%3D1794482895%2Ccreated_at_i%3C1795087695)
2. **nvidia ceo**: 44 Hacker News stories this week against a weekly average of 3.9 before (11.25x). [Count](https://hn.algolia.com/api/v1/search_by_date?query=%22nvidia+ceo%22&tags=story&hitsPerPage=0&numericFilters=created_at_i%3E%3D1794482895%2Ccreated_at_i%3C1795087695)
3. **[tool]**: 13 Hacker News stories this week against a weekly average of 4.6 before (2.8x). [Count](https://hn.algolia.com/api/v1/search_by_date?query=%22Perplexity%22&tags=story&hitsPerPage=0&numericFilters=created_at_i%3E%3D1794484316%2Ccreated_at_i%3C1795089116)
4. **Cursor**: 26 Hacker News stories this week against a weekly average of 17.3 before (1.5x). [Count](https://hn.algolia.com/api/v1/search_by_date?query=%22Cursor%22&tags=story&hitsPerPage=0&numericFilters=created_at_i%3E%3D1794484316%2Ccreated_at_i%3C1795089116)
5. **[tool]**: 48 Hacker News stories this week against a weekly average of 34.3 before (1.4x). [Count](https://hn.algolia.com/api/v1/search_by_date?query=%22Gemini%22&tags=story&hitsPerPage=0&numericFilters=created_at_i%3E%3D1794484316%2Ccreated_at_i%3C1795089116)


codex
{
  "rows": [
    {
      "id": "I1",
      "status": "fail",
      "evidence": [
        "04-agents/judges/aeo/calibration.json",
        "04-agents/judges/digest/calibration.json",
        "08-audit/judge-runs/dropped.jsonl",
        "08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/items/C/content.txt"
      ],
      "reason": "The latest calibration leaves one active family for AEO and two for digest, below the required three per type. The digest pack also exposes GPT-6.2 Astra in a judge-visible URL."
    },
    {
      "id": "I2",
      "status": "fail",
      "evidence": [
        "08-audit/acceptance-01/blind/script/day1-who-we-are/verdict.json",
        "08-audit/acceptance-01/blind/script/day1-who-we-are/pack/ballots/carbon.json",
        "08-audit/acceptance-01/blind/script/day1-who-we-are/pack/ballots/grok.json",
        "08-audit/acceptance-01/blind/script/day1-who-we-are/pack/sealed/key.opened.json"
      ],
      "reason": "Carbon scored the Day 1 script 1.83 out of 5 against the required 4.4, and Grok tied it with the comparison at 3.0. The video, still, email and AEO verdict directories are empty."
    },
    {
      "id": "I3",
      "status": "waiting",
      "evidence": [
        "08-audit/acceptance-01/decisions.jsonl",
        "08-audit/gate-tests/carrier.json",
        "08-audit/gate-tests/b3/test_b3_identity.py",
        "07-outputs/acceptance-01/day01/v1/final-9x16.mp4",
        "07-outputs/acceptance-01/product/film-16x9.mp4"
      ],
      "reason": "Both films match the recorded hashes and contain audio, and the gate rejected the bot’s approval reply. All four I3 requests are unsigned, including both confirmations that the films were played with sound at phone size."
    },
    {
      "id": "J1",
      "status": "fail",
      "evidence": [
        "02-stack/launchd/com.zs.zab.engine.cut.plist",
        "03-pipelines/ops/jobs.py",
        "03-pipelines/cut/cli.py",
        "data/runs.jsonl",
        "08-audit/acceptance-01/openmausbot/ops/runs-receipt.txt"
      ],
      "reason": "All nine plists passed lint and were loaded, and the Monday dry-run added two rows. The scheduled cut omitted the required --day argument, so it attempted the same drop 13 times without completing it or advancing its watermark."
    },
    {
      "id": "K1",
      "status": "pass",
      "evidence": [
        "08-audit/acceptance-01/openmausbot/receipts/b-card-private-route.txt",
        "08-audit/acceptance-01/openmausbot/receipts/d-no-billing-key-no-api-traffic.txt",
        "08-audit/acceptance-01/openmausbot/receipts/f-pinned-head-licence-update.txt",
        "08-audit/acceptance-01/openmausbot/receipts/g-pilot-closed.txt"
      ],
      "reason": "The pilot qualifies under the closure rule: the network capture shows connections to the resolved api.anthropic.com address even though none of 53 child environments held a billing key. The receipts identify physical phone delivery as unconfirmed and document shutdown, removal of the private route and no listener on port 18899."
    }
  ]
}
hook: Stop
hook: Stop Completed
tokens used
104,693
{
  "rows": [
    {
      "id": "I1",
      "status": "fail",
      "evidence": [
        "04-agents/judges/aeo/calibration.json",
        "04-agents/judges/digest/calibration.json",
        "08-audit/judge-runs/dropped.jsonl",
        "08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/items/C/content.txt"
      ],
      "reason": "The latest calibration leaves one active family for AEO and two for digest, below the required three per type. The digest pack also exposes GPT-6.2 Astra in a judge-visible URL."
    },
    {
      "id": "I2",
      "status": "fail",
      "evidence": [
        "08-audit/acceptance-01/blind/script/day1-who-we-are/verdict.json",
        "08-audit/acceptance-01/blind/script/day1-who-we-are/pack/ballots/carbon.json",
        "08-audit/acceptance-01/blind/script/day1-who-we-are/pack/ballots/grok.json",
        "08-audit/acceptance-01/blind/script/day1-who-we-are/pack/sealed/key.opened.json"
      ],
      "reason": "Carbon scored the Day 1 script 1.83 out of 5 against the required 4.4, and Grok tied it with the comparison at 3.0. The video, still, email and AEO verdict directories are empty."
    },
    {
      "id": "I3",
      "status": "waiting",
      "evidence": [
        "08-audit/acceptance-01/decisions.jsonl",
        "08-audit/gate-tests/carrier.json",
        "08-audit/gate-tests/b3/test_b3_identity.py",
        "07-outputs/acceptance-01/day01/v1/final-9x16.mp4",
        "07-outputs/acceptance-01/product/film-16x9.mp4"
      ],
      "reason": "Both films match the recorded hashes and contain audio, and the gate rejected the bot’s approval reply. All four I3 requests are unsigned, including both confirmations that the films were played with sound at phone size."
    },
    {
      "id": "J1",
      "status": "fail",
      "evidence": [
        "02-stack/launchd/com.zs.zab.engine.cut.plist",
        "03-pipelines/ops/jobs.py",
        "03-pipelines/cut/cli.py",
        "data/runs.jsonl",
        "08-audit/acceptance-01/openmausbot/ops/runs-receipt.txt"
      ],
      "reason": "All nine plists passed lint and were loaded, and the Monday dry-run added two rows. The scheduled cut omitted the required --day argument, so it attempted the same drop 13 times without completing it or advancing its watermark."
    },
    {
      "id": "K1",
      "status": "pass",
      "evidence": [
        "08-audit/acceptance-01/openmausbot/receipts/b-card-private-route.txt",
        "08-audit/acceptance-01/openmausbot/receipts/d-no-billing-key-no-api-traffic.txt",
        "08-audit/acceptance-01/openmausbot/receipts/f-pinned-head-licence-update.txt",
        "08-audit/acceptance-01/openmausbot/receipts/g-pilot-closed.txt"
      ],
      "reason": "The pilot qualifies under the closure rule: the network capture shows connections to the resolved api.anthropic.com address even though none of 53 child environments held a billing key. The receipts identify physical phone delivery as unconfirmed and document shutdown, removal of the private route and no listener on port 18899."
    }
  ]
}

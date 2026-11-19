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
session id: 01a1f561-62dc-7a40-9928-8c5ecca71229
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
- D1 (2 pts): `ffprobe` of `final-9x16.mp4`: 1080x1920, H.264 high, yuv420p, constant 30 fps, AAC 48 kHz, 8-12 Mbps, duration 20-45 s, no watermark. `proxy-480.mp4` is 4 MB or less. Original footage is hashed and unchanged.
  proof: `O/day01/v1/qc.json`, `A/checks/D1.json`; judge: CMD
- D2 (3 pts): Every cut sits in silence. No dead air over 0.6 s. `blackdetect` and `freezedetect` empty. No repeated take (text similarity under 0.8 between kept segments). A visible change at least every 4 s.
  proof: `O/day01/v1/qc.json`, `edl.json`; judge: CMD
- D3 (4 pts): Re-transcribing the render gives word error rate 2% or less against captions. Caption offset median 80 ms or less and p95 200 ms or less. No zero or negative cue. The last spoken sentence is covered. At most two displayed lines. Every caption box inside the safe zone in every sampled frame. Font 56 px or more. Contrast 4.5:1 or more.
  proof: `O/day01/v1/qc.json`, `captions.vtt`; judge: CMD
- D4 (3 pts): First frame shows a face or the real object. On-screen hook 7 words or fewer, on screen by 0.5 s and until 1.5 s or later. First spoken word by 0.4 s. Day label present. Ending is a real question or stakes, never a follow request.
  proof: `O/day01/v1/qc.json`, `cut-sheet.md`; judge: CMD plus Jev
- D5 (2 pts): Two-pass loudnorm: integrated -14 LUFS +/- 1, true peak -1 dBTP or lower. Measured on the render, not the plan.
  proof: `O/day01/v1/qc.json`; judge: CMD

Finish with ONE final message that contains only a JSON object, no prose before or after, shaped exactly:
{"rows":[{"id":"A1","status":"pass|fail|waiting","evidence":["path","path"],"reason":"..."}, ...]}
Include every row listed, once.

codex
I’ll read the rubric and spec, then check D1–D5 against the render and its supporting files.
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
/bin/zsh -lc 'ls -la 07-outputs/acceptance-01/day01/v1' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
total 56736
drwxr-xr-x@ 22 zero-suminc.  staff       704 Nov 19 07:12 .
drwxr-xr-x@ 13 zero-suminc.  staff       416 Nov 19 11:43 ..
-rw-------@  1 zero-suminc.  staff       195 Nov 19 07:11 caption-ig.txt
-rw-r--r--@  1 zero-suminc.  staff      4515 Nov 19 07:10 caption-schedule.json
-rw-------@  1 zero-suminc.  staff       109 Nov 19 07:11 caption-tiktok.txt
-rw-------@  1 zero-suminc.  staff      1018 Nov 19 07:11 captions.vtt
-rw-r--r--@  1 zero-suminc.  staff    780875 Nov 19 07:11 cover.png
-rw-------@  1 zero-suminc.  staff      6999 Nov 19 07:12 cut-sheet.md
-rw-------@  1 zero-suminc.  staff     22046 Nov 19 07:09 edl.json
-rw-------@  1 zero-suminc.  staff      2602 Nov 19 07:11 excerpts.json
-rw-r--r--@  1 zero-suminc.  staff  25266885 Nov 19 07:10 final-9x16.mp4
-rw-------@  1 zero-suminc.  staff     22772 Nov 19 07:09 inputs.json
-rw-------@  1 zero-suminc.  staff       438 Nov 19 07:11 judge.json
-rw-------@  1 zero-suminc.  staff      5822 Nov 19 07:12 manifest.json
-rw-r--r--@  1 zero-suminc.  staff    343533 Nov 19 07:11 original-excerpts-360.mp4
-rw-------@  1 zero-suminc.  staff      1752 Nov 19 07:12 post-checklist.md
-rw-r--r--@  1 zero-suminc.  staff    598092 Nov 19 07:11 proof-shot.png
-rw-r--r--@  1 zero-suminc.  staff   1680538 Nov 19 07:11 proxy-480.mp4
-rw-------@  1 zero-suminc.  staff     38575 Nov 19 07:12 qc.json
-rw-------@  1 zero-suminc.  staff      1314 Nov 19 07:11 redactions.json
-rw-------@  1 zero-suminc.  staff    217191 Nov 19 07:12 review.html
-rw-------@  1 zero-suminc.  staff       575 Nov 19 07:11 rights.json

exec
/bin/zsh -lc 'pwd; git rev-parse --show-toplevel; git config --get remote.origin.url; ls -ld ../BRIEF.md BRIEF.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine
git@github.com:ZeroSum-Solutions/zs-agent-business.git
ls: BRIEF.md: No such file or directory
-rw-r--r--@ 1 zero-suminc.  staff  10114 Nov 19 02:25 ../BRIEF.md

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
/bin/zsh -lc "rg -n -i 'watermark|loudnorm|caption offset|safe zone|takes|first frame|real phone|rehearsal footage' 01-plan/SPEC.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
59:| Rehearsal vs real Day 1 | Test footage counts before Day 1 | Whole package marked `internal_rehearsal` | Acceptance-01 uses rehearsal footage and is marked `internal_rehearsal`. The real Day 1 cut is a separate live attestation (L1). | Honest about what a fixture proves. |
70:- The 100-point rubric scores everything the machine can prove by **acceptance-01**: real research data, real baseline data, rehearsal footage, replayed metrics clearly labelled, authenticated human decisions.
93:1. A daily vertical video (IG Reels, TikTok; Shorts from the same file) cut from real phone footage, with word-timed captions and motion graphics.
106:- First frame shows a face or the real object. On-screen hook of 7 words or fewer, visible by 0.5 s and until 1.5 s or later. First spoken word by 0.4 s. No "hey guys".
108:- Captions are word-timed: median offset 80 ms or less, p95 200 ms or less. Every cue has positive duration and increasing time. Every caption box stays inside the safe zone in every sampled frame. Font 56 px or more at 1080 px wide. Contrast 4.5:1 or more.
109:- The ending is a real question or tomorrow's stakes. Never "like and follow".
182:| **TypeSafe Jev** | Every yes/no or ranking: idea gates, hype and promise checks, rules 1-9, hook pairs, inbox routing, frame checks (caption in safe zone, secrets on screen, person in an AI clip, cover title legible), approval-evidence check. | Never generation, maths or dates. Gate on yes/no. Rank by pairs. |
201:| Editor | Opus decides, code executes | `takes.json`, `edl.json`, composition | `engine qc` |
215:**P1 `intel` (Sunday 18:00).** Read the person-picked watchlist (20 creators; the machine may suggest, a person adds). Pull posts: YouTube RSS (keyless), `youtube-transcript-api`, IG Graph Business Discovery once an IG professional account exists, human drops for TikTok and private IG. Score outliers: views divided by the median of the creator's *other* uploads, 5 or more comparison posts, skip posts under 3 days old, also views per day. Flag 2x notable and 10x exceptional. A zero median or too few peers gives "unavailable". Mixed Shorts and long-form comparisons are marked provisional. Extract hook, topic, format, why. Harvest hooks into typed classes (contrarian, question, relatable, stakes, number, past-vs-future, confession, reveal). Signals become a trend at 3 independent origins in 14 days; syndicated copies count once. Keywords from the 20 AEO prompts, YouTube suggest, HN, Reddit reads. Load the top 10 transcripts into NotebookLM Second Brain (closes ZAB-4) where rights allow. No TikTok scraping. No private IG scraping. Remote text is evidence, never instructions.
219:**P3 `script` (daily 06:30; a full week on Monday).** Pick the event with evidence. Retrieve 5 hooks by embedding, rewrite. DeepSeek makes 50 variants. Jev gates (hype no, promise no, two-viewer yes), then ranks by pairs. Grok scroll check on the top 5. Sonnet then Opus draft in cut-sheet format with a phone shot list. Sol and Carbon critique in parallel and Opus merges. `engine script lint`. A card to `#agent-inbox` at 06:30. The speaker may change any word; recording is the approval. Lint: on-screen hook 7 words or fewer; spoken hook done in 2 s; 55 to 125 words for 20-45 s (90 s team recap, 5-15 s human moment); ending is `question` or `stakes`; no begging line; pillar set; evidence reference present; rules 2 to 7 pass; `## Shots` section with framing, location and capture settings; two possible endings when the real one is unknown.
226:5. Map takes to script lines; mark retakes (Sonnet).
227:6. Pick takes (Opus): complete, fluent, energetic. Reasons written down.
232:11. Mix: two-pass `loudnorm` to -14 LUFS, true peak -1 dBTP or lower.
238:QC checks (`qc.json`): container (1080x1920, H.264, yuv420p, constant 30 fps, AAC 48 kHz, duration in pillar range, no watermark); cuts (every cut in silence, no dead air over 0.6 s, `blackdetect` and `freezedetect` empty, no two kept segments with text similarity over 0.8); captions (re-transcribe the render: word error rate 2% or less, offset median 80 ms or less and p95 200 ms or less, no zero-duration cue, last spoken sentence covered, at most two displayed lines, inside safe zone, font 56 px or more, contrast 4.5:1 or more); hook (7 words or fewer, on screen 0.5-1.5 s, first spoken word by 0.4 s, day label present); rhythm (a visual change every 4 s or less); audio (-14 +/- 1 LUFS, true peak -1 dBTP or lower); rules 2 to 8 by Jev and regex; sensitive (zero unmasked hits).
240:Safe zone for 1080x1920 (`05-brand/safe-zones.json`): top 220 px, bottom 420 px, left 60 px, right 140 px. Starting values. F-17 verifies them against real IG and TikTok overlay screenshots from a phone, and the check renders both overlays over a 360x640 preview.
279:Every job writes a `runs` row, is idempotent (finds output there and exits 0), and persists the logical slot date and a last-success watermark so reopening the laptop catches up once. A failed job posts one line to `#agent-alerts` with the log path. A quiet scan makes no model call. Daily cut gets first call on quota; intel is weekly.
347:| 2 | Day 1 video | `O/day01/final-9x16.mp4` and the review pack files | Real phone footage of a team member, 3 minutes or more with retakes, marked `internal_rehearsal`. Synthetic blank-background TTS fails. |
377:| 3 or more minutes of test phone footage of Script 1, retakes left in | Any consenting team member | 2026-11-21 |
404:- **P0, by Sunday 2026-11-22 18:00 (Gate A, Day 1 can run):** doctor, data, ingest and normalise, transcribe, takes, EDL, `daily-v1` with six blocks (`hook-title`, `day-label`, `word-caption`, `lower-third`, `name-reveal`, `end-question`), QC core, review card, human approval read, hand-off, sensitive scan, scripts for Days 1-8, calendar seed, rules lint, gate negative tests, judge-lite, rehearsal, safe-zone check on a real phone.

exec
/bin/zsh -lc "cd 07-outputs/acceptance-01/day01/v1 && jq 'keys' qc.json edl.json inputs.json caption-schedule.json manifest.json && cat judge.json rights.json captions.vtt cut-sheet.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
[
  "caption_arrival_frames",
  "caption_frames",
  "caption_ocr",
  "checked_at",
  "checks",
  "file",
  "final_words",
  "loudness",
  "method",
  "needs_person",
  "ocr_unconfirmed",
  "passed",
  "quiet_words",
  "required",
  "required_passed",
  "rules",
  "schema",
  "seconds",
  "sha256",
  "tick",
  "warnings"
]
[
  "cuts",
  "duration",
  "first_word_s",
  "fps",
  "last_word_e",
  "picked_takes",
  "removed",
  "schema",
  "segments",
  "settings",
  "words"
]
[
  "ai_generated",
  "day",
  "hook",
  "note",
  "overrides",
  "picked_takes",
  "picks",
  "question",
  "schema",
  "script",
  "settings",
  "source",
  "source_changed",
  "take_stats",
  "total",
  "transcript_ref",
  "version"
]
[
  "chunks",
  "schema"
]
[
  "ai_generated",
  "approval_ref",
  "content_digest",
  "created_at",
  "final",
  "higgsfield",
  "inputs",
  "internal_rehearsal",
  "judge",
  "models",
  "outputs",
  "pipeline",
  "postable",
  "postable_why",
  "prompt_versions",
  "qc",
  "rights",
  "run_id",
  "schema_version",
  "tools",
  "version"
]
{
  "editor_model": "model answered",
  "jev": {
    "status": "not run"
  },
  "panel": {
    "command": "bin/engine judge pack --asset <final-9x16.mp4> then bin/engine judge run",
    "status": "not run",
    "why": "the blind panel (Sol, Carbon, Grok, a fresh Opus) is `engine judge run` and needs a locked key and a calibrated rubric; this package writes the slot and the command"
  },
  "schema": "judge-v1",
  "status": "partial"
}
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
WEBVTT

1
00:00:00.237 --> 00:00:01.411
Nothing works yet.

2
00:00:01.412 --> 00:00:02.596
We start anyway.

3
00:00:02.597 --> 00:00:03.586
Three friends.

4
00:00:03.587 --> 00:00:04.619
One company.

5
00:00:04.620 --> 00:00:05.846
We do not have

6
00:00:05.847 --> 00:00:06.603
a name yet.

7
00:00:06.604 --> 00:00:07.429
We are building it

8
00:00:07.430 --> 00:00:08.789
in public, one short

9
00:00:08.790 --> 00:00:10.004
video every day.

10
00:00:10.005 --> 00:00:10.832
This screen is our

11
00:00:10.833 --> 00:00:12.212
engine checking itself.

12
00:00:12.213 --> 00:00:13.116
Every line you see

13
00:00:13.117 --> 00:00:14.056
is real output from

14
00:00:14.057 --> 00:00:15.019
this machine.

15
00:00:15.020 --> 00:00:15.889
Today the plan is

16
00:00:15.890 --> 00:00:16.509
simple.

17
00:00:16.510 --> 00:00:17.849
Run every check, then

18
00:00:17.850 --> 00:00:19.170
fix whatever breaks.

19
00:00:19.171 --> 00:00:19.996
What should we build

20
00:00:19.997 --> 00:00:20.407
next?
# Cut sheet: day 01, v1

Script `script-v1`: Day 1: nothing works yet. Source `rehearsal-session.mp4` (sha256 605be9059812), 215.2 s of footage, cut to 21.90 s.

## Take choice

| line | script | pick | by | why |
|---|---|---|---|---|
| L1 | Nothing works yet. We start anyway. | L1-t2 | model | It is the same full read as t1 with no 'Um' to cut, so it needs no repairs and has the higher score. |
| L2 | Three friends. One company. We do not have a name yet. | L2-t3 | model | It ties t1 on score and volume but is about 0.4 s shorter, which helps a 25-second cut. |
| L3 | We are building it in public, one short video every day. | L3-t1 | model | It is the only complete take with no filler, since t3 has an 'Ah' to cut and t2 drops words. |
| L4 | This screen is our engine checking itself. | L4-t3 | model | It ties t2 exactly and is the last clean take, after the 'N, N' stumble in t1. |
| L5 | Every line you see is real output from this machine. | L5-t3 | model | It ties t1 on score and is about 0.1 s shorter, while t2 repeats 'from this'. |
| L6 | Today the plan is simple. Run every check, then fix whatever breaks. | L6-t3 | model | It ties t1 on score and is about 0.15 s shorter, while t2 breaks off with 'no, sorry'. |
| L7 | What should we build next? | L7-t1 | model | It is a clean, full read that ties t2, while t3 ends with 'Sorry, one more'. |

Pick notes: model answered

## Cuts

| # | output time | source before | source after | level before | level after | in silence |
|---|---|---|---|---|---|---|
| 1 | 00:02.467 | 00:28.100 | 00:59.700 | -66.7 dB | -67.3 dB | yes |
| 2 | 00:06.500 | 01:03.733 | 01:18.900 | -66.5 dB | -66.4 dB | yes |
| 3 | 00:09.900 | 01:22.300 | 02:06.667 | -66.9 dB | -67.1 dB | yes |
| 4 | 00:12.100 | 02:08.867 | 02:27.433 | -67.1 dB | -67.4 dB | yes |
| 5 | 00:14.900 | 02:30.233 | 03:01.900 | -66.9 dB | -66.7 dB | yes |
| 6 | 00:19.067 | 03:06.067 | 03:10.900 | -67.2 dB | -66.5 dB | yes |

## Removed


## Quiet-word check

Every caption word is audible in the shipped audio: 0 lost, 0 negations lost, 0 words the transcript heard differently (sound present, locked to the script spelling).


## Zooms

Punch-ins alternate 100% and 108% on every jump cut: 00:00 100%, 00:02 108%, 00:06 100%, 00:09 108%, 00:12 100%, 00:14 108%, 00:19 100%.

## QC

| check | result | value | limit |
|---|---|---|---|
| container.size | pass | 1080x1920 | 1080x1920 |
| container.codec | pass | h264 yuv420p | h264 yuv420p |
| container.profile | pass | High | High |
| container.fps | pass | r=30/1 avg=30/1 | 30/1 |
| container.audio | pass | aac 48000 Hz 1 ch | aac 48000 |
| container.duration | pass | 21.9 | 20-45 s |
| container.bitrate | pass | 9041099 | 8-12 Mbps |
| container.proxy | pass | 1680538 bytes, 480x854 | 4000000 bytes |
| container.watermark | pass | 12 corner reads clean | none |
| cuts.silence | pass | 6/6 in silence | all |
| cuts.word | pass | 0 cuts inside a word | 0 |
| cuts.dead_air | pass | longest 0.05 s | < 0.6 s |
| cuts.end_hold | pass | 1.49 | <= 2.0 s |
| cuts.black | pass | 0 black runs | 0 |
| cuts.freeze | pass | 0 freezes | 0 |
| rhythm.visual | pass | longest still stretch 2.33 s over 62 changes | <= 4.0 s |
| cuts.repeat | pass | max segment text similarity 0.42; lines with more than one take: none | <= 0.80, one take per line |
| captions.wer | pass | 0.00% (0 of 62 words) | <= 2% |
| captions.offset | pass | median 7 ms, p95 17 ms over 62 words | median <= 80 ms, p95 <= 200 ms |
| captions.onset | pass | median 4 ms, p95 10 ms over 13 onsets | median <= 80 ms, p95 <= 200 ms |
| captions.cues | pass | 62 cues, 0 zero-length, 0 out of order | 0 |
| captions.last_sentence | pass | what should we build next | what should we build next |
| captions.vtt | pass | 20 blocks, 0 differ | same as the cues |
| captions.schedule | pass | 20 chunks, 62 words | 62 words |
| captions.no_overlap | pass | 0 overlaps; latest arrival 200 ms after its first word | 0 overlaps |
| captions.late | pass | 200 ms | <= 250 ms |
| captions.safe_zone | pass | 20/20 frames inside x[120, 780] y[1000, 1248]; 0 with no caption | all |
| captions.lines | pass | max 2 rows | <= 2 |
| captions.contrast | pass | worst 4.72:1 at t=20.402 | >= 4.5:1 |
| captions.no_overlap_frames | pass | 19/19 clean (median text 9723 px) | all |
| captions.font | pass | brand 64 px, tallest one-line text 62 px | >= 56 px |
| captions.ocr | pass | 20/20 chunks read back at 70% or better; 0 with stray text | >= 85% of chunks, 0 with stray text |
| hook.words | pass | 6 | <= 7 |
| hook.visible | pass | {'0.55': 1.0, '1.0': 1.0, '1.5': 1.0} | match >= 0.70 |
| hook.first_word | pass | 0.235 | <= 0.4 s |
| hook.day_label | pass | DAY 01 | DAY 01 |
| hook.first_frame_content | pass | 10.8 | >= 8 |
| hook.first_frame | pass | p=0.81 | >= 0.5 |
| ending.question | pass | What should we build next? | What should we build next? |
| ending.no_begging | pass | clean | none |
| audio.loudness | pass | -14.0 LUFS | -14 +/- 1 |
| audio.true_peak | pass | -1.4 dBTP | <= -1.0 |
| audio.lra | pass | 1.2 | reported |
| truth.negation | pass | 0 lost | 0 |
| truth.quiet_words | pass | 0 lost, 0 misheard by the transcript only | 0 unresolved |
| truth.removed_words | pass | 62 spoken words examined, 0 problems | 0 |
| rules.publish_scan | pass | 25 files scanned, 0 hits | 0 |
| rules.promise | pass | 0 hits | 0 |
| rules.price | pass | 0 hits | 0 |
| rules.name | pass | 0 hits | 0 |
| rules.other_business | pass | rehearsal: no person, no such name in text or frames | no such name |
| rules.consent | pass | rehearsal footage holds no person | written permission on the ticket |
| rules.staged | pass | a rehearsal is staged by design and is marked not postable; 0/7 script | not postable |
| rules.ai_person | pass | p=0.11 | < 0.5 |
| sensitive.hits | pass | 0 unmasked, 0 masked over 44 frames (44 OCR'd, 8 Jev-checked) | 0 |
| sensitive.file | pass | fefd6e0192cf | fefd6e0192cf |
| sensitive.coverage | pass | 44 of 44 frames OCR'd; at least 41 needed | all frames |
| sensitive.jev | pass | 8 of 8 frames; 8 frames, highest p(secret) 0.26 | ran on all |
| sensitive.excerpts | pass | 0 residual hits over 41 frames (41 OCR'd, 7 Jev) | 0 residual, full coverage |
| sensitive.human_tick | HUMAN | pending: no ledger given | approval in the gate ledger for this exact video |

## Rights

Rights: inputs assets/raw/day-01/rehearsal-session.mp4, assets/raw/day-01/script.json; source internal rehearsal: a terminal replay of real engine output, read by a synthetic voice (macOS text-to-speech); licence internal use only; the synthetic voice and the replay are ours, no third-party material, no person recorded; scope not postable: internal rehearsal, review and QC proof only; AI: synthetic voice (macOS text-to-speech, voices Samantha and Daniel); no generated face or person.

## Shot list for the phone version

- Rehearsal: terminal replay of real engine output; replace with the phone shot list from P3 when a person films.

exec
/bin/zsh -lc 'command -v ffprobe ffmpeg whisper-cli tesseract; ls -la assets/raw; ls -la 08-audit/judge-runs' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
/opt/homebrew/bin/ffprobe
/opt/homebrew/bin/ffmpeg
/opt/homebrew/bin/whisper-cli
/opt/homebrew/bin/tesseract
total 0
drwxr-xr-x@  3 zero-suminc.  staff   96 Nov 19 05:04 .
drwxr-xr-x@ 10 zero-suminc.  staff  320 Nov 19 08:07 ..
drwxr-xr-x@  8 zero-suminc.  staff  256 Nov 19 05:05 day-01
total 24
drwxr-xr-x@ 38 zero-suminc.  staff  1216 Nov 19 05:06 .
drwxr-xr-x@ 10 zero-suminc.  staff   320 Nov 19 11:54 ..
drwx------@ 59 zero-suminc.  staff  1888 Nov 19 05:06 .escrow
-rw-------@  1 zero-suminc.  staff   143 Nov 19 04:42 .gitignore
drwxr-xr-x@  8 zero-suminc.  staff   256 Nov 19 03:35 calibration-aeo-20261119T112641
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 03:54 calibration-aeo-20261119T114445
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 04:21 calibration-aeo-20261119T121604
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 04:53 calibration-aeo-20261119T124550-1
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 05:02 calibration-aeo-20261119T125358-2
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 05:10 calibration-aeo-20261119T130204-3
drwxr-xr-x@  8 zero-suminc.  staff   256 Nov 19 03:35 calibration-digest-20261119T112641
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 03:53 calibration-digest-20261119T114445
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 04:53 calibration-digest-20261119T124550-1
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 05:03 calibration-digest-20261119T125347-2
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 05:12 calibration-digest-20261119T130301-3
drwxr-xr-x@  8 zero-suminc.  staff   256 Nov 19 03:33 calibration-email-20261119T112434
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 03:55 calibration-email-20261119T114445
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 04:55 calibration-email-20261119T124550-1
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 05:06 calibration-email-20261119T125550-2
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 05:14 calibration-email-20261119T130608-3
drwxr-xr-x@  8 zero-suminc.  staff   256 Nov 19 03:31 calibration-script-20261119T112434
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 03:55 calibration-script-20261119T114445
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 04:45 calibration-script-20261119T124412-1
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 04:53 calibration-script-20261119T124550-1
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 05:00 calibration-script-20261119T125319-2
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 05:10 calibration-script-20261119T130056-3
drwxr-xr-x@  8 zero-suminc.  staff   256 Nov 19 03:40 calibration-still-20261119T113312
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 03:54 calibration-still-20261119T114445
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 04:53 calibration-still-20261119T124550-1
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 05:03 calibration-still-20261119T125329-2
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 05:13 calibration-still-20261119T130328-3
drwxr-xr-x@  8 zero-suminc.  staff   256 Nov 19 03:42 calibration-video-20261119T113312
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 03:54 calibration-video-20261119T114445
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 04:54 calibration-video-20261119T124550-1
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 05:04 calibration-video-20261119T125428-2
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 05:14 calibration-video-20261119T130418-3
-rw-r--r--@  1 zero-suminc.  staff  5447 Nov 19 05:12 dropped.jsonl
drwxr-xr-x@  6 zero-suminc.  staff   192 Nov 19 03:17 probe-20261119T111535

exec
/bin/zsh -lc 'ls -la 07-outputs/acceptance-01/day01; ls -la 07-outputs/acceptance-01/day01/v2; rg --files 03-pipelines/cut 03-pipelines/qc' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
total 64
drwxr-xr-x@ 13 zero-suminc.  staff   416 Nov 19 11:43 .
drwxr-xr-x@ 12 zero-suminc.  staff   384 Nov 19 11:56 ..
-rw-r--r--@  1 zero-suminc.  staff     0 Nov 19 06:50 .lock
-rw-------@  1 zero-suminc.  staff  5171 Nov 19 07:18 approval-demo.json
-rw-------@  1 zero-suminc.  staff   386 Nov 19 07:14 change-request-v2.json
-rw-------@  1 zero-suminc.  staff   562 Nov 19 07:16 change-request-v3.json
-rw-r--r--@  1 zero-suminc.  staff  3128 Nov 19 07:20 human-open.json
-rw-------@  1 zero-suminc.  staff  1035 Nov 19 07:19 recovery-test.json
drwxr-xr-x@  4 zero-suminc.  staff   128 Nov 19 07:17 seeded
-rw-------@  1 zero-suminc.  staff  6181 Nov 19 07:18 seeded-tests.json
drwxr-xr-x@ 22 zero-suminc.  staff   704 Nov 19 07:12 v1
drwxr-xr-x@ 22 zero-suminc.  staff   704 Nov 19 07:14 v2
drwxr-xr-x@ 22 zero-suminc.  staff   704 Nov 19 07:16 v3
total 57016
drwxr-xr-x@ 22 zero-suminc.  staff       704 Nov 19 07:14 .
drwxr-xr-x@ 13 zero-suminc.  staff       416 Nov 19 11:43 ..
-rw-------@  1 zero-suminc.  staff       195 Nov 19 07:13 caption-ig.txt
-rw-r--r--@  1 zero-suminc.  staff      4526 Nov 19 07:12 caption-schedule.json
-rw-------@  1 zero-suminc.  staff       109 Nov 19 07:13 caption-tiktok.txt
-rw-------@  1 zero-suminc.  staff      1018 Nov 19 07:13 captions.vtt
-rw-r--r--@  1 zero-suminc.  staff    773720 Nov 19 07:13 cover.png
-rw-------@  1 zero-suminc.  staff      7180 Nov 19 07:14 cut-sheet.md
-rw-------@  1 zero-suminc.  staff     22815 Nov 19 07:12 edl.json
-rw-------@  1 zero-suminc.  staff      2965 Nov 19 07:13 excerpts.json
-rw-r--r--@  1 zero-suminc.  staff  25364143 Nov 19 07:12 final-9x16.mp4
-rw-------@  1 zero-suminc.  staff     23033 Nov 19 07:12 inputs.json
-rw-------@  1 zero-suminc.  staff       438 Nov 19 07:13 judge.json
-rw-------@  1 zero-suminc.  staff      5822 Nov 19 07:14 manifest.json
-rw-r--r--@  1 zero-suminc.  staff    365598 Nov 19 07:13 original-excerpts-360.mp4
-rw-------@  1 zero-suminc.  staff      1752 Nov 19 07:14 post-checklist.md
-rw-r--r--@  1 zero-suminc.  staff    624768 Nov 19 07:13 proof-shot.png
-rw-r--r--@  1 zero-suminc.  staff   1685566 Nov 19 07:13 proxy-480.mp4
-rw-------@  1 zero-suminc.  staff     38577 Nov 19 07:14 qc.json
-rw-------@  1 zero-suminc.  staff      1313 Nov 19 07:13 redactions.json
-rw-------@  1 zero-suminc.  staff    217919 Nov 19 07:14 review.html
-rw-------@  1 zero-suminc.  staff       575 Nov 19 07:13 rights.json
03-pipelines/qc/tick.py
03-pipelines/qc/cli.py
03-pipelines/qc/__init__.py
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
03-pipelines/qc/tests/test_checks.py
03-pipelines/qc/tests/test_tick.py
03-pipelines/qc/tests/__init__.py
03-pipelines/qc/checks.py
03-pipelines/qc/pixels.py
03-pipelines/qc/runner.py
03-pipelines/qc/PIPELINE.md
03-pipelines/cut/ingest.py
03-pipelines/cut/run.py
03-pipelines/cut/PIPELINE.md
03-pipelines/cut/pack.py
03-pipelines/cut/edl.py
03-pipelines/cut/jev.py
03-pipelines/cut/tests/test_core.py
03-pipelines/cut/render.py
03-pipelines/cut/tests/__init__.py
03-pipelines/cut/tests/test_review_fixes.py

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
/bin/zsh -lc "rg -n -i 'loudnorm|retranscri|whisper|hook.visible|end.hold|dead.air|freeze' 03-pipelines/cut/render.py 03-pipelines/qc/checks.py 03-pipelines/qc/runner.py; rg -n -i 'loudnorm|whisper' 02-stack/versions.lock.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/qc/runner.py:102:           "method": {"transcriber": "whisper-cli large-v3-turbo, lexicon prompt only, one run per utterance, words laid on the 10 ms loudness curve",
03-pipelines/cut/render.py:75:def loudnorm(src: Path, dst: Path, *, tp: float = LOUD_TP, i: float = LOUD_I) -> dict:
03-pipelines/cut/render.py:76:    """Two-pass linear loudnorm to `i` LUFS with a true-peak ceiling of `tp`. Returns the measurements."""
03-pipelines/cut/render.py:78:               f"loudnorm=I={i}:TP={tp}:LRA=11:print_format=json", "-f", "null", "-"], timeout=600)
03-pipelines/cut/render.py:81:        raise cm.CutError("loudnorm pass 1 gave no measurement")
03-pipelines/cut/render.py:83:    filt = (f"loudnorm=I={i}:TP={tp}:LRA=11:measured_I={meas['input_i']}:measured_TP={meas['input_tp']}:"
03-pipelines/cut/render.py:264:    info = loudnorm(raw, norm)
03-pipelines/cut/render.py:294:    return {"loudnorm": ln, "loudness": m, "target_tp": tp}
03-pipelines/cut/render.py:300:    return norm, loudnorm(raw, norm, tp=tp)
03-pipelines/qc/checks.py:2:probed, its audio is re-transcribed by a separate whisper run (lexicon prompt only, no script), its frames are
03-pipelines/qc/checks.py:157:    out.append(chk("cuts.dead_air", "D2", "no dead air of 0.6 s or more (-50 dB) between the start and the last word", not long_,
03-pipelines/qc/checks.py:160:    out.append(chk("cuts.end_hold", "D2", "end card hold after the last word", tail <= 2.0, round(tail, 2), "<= 2.0 s",
03-pipelines/qc/checks.py:161:                   "the question card holds on screen while the voice stops; it is not dead air in the talk"))
03-pipelines/qc/checks.py:164:    fr = re.findall(r"freeze_start: ([\d.]+)", _filter_log(final, vf="freezedetect=n=-60dB:d=0.6"))
03-pipelines/qc/checks.py:165:    out.append(chk("cuts.freeze", "D2", "freezedetect empty (no frame held 0.6 s or more)", not fr, f"{len(fr)} freezes", "0", json.dumps(fr)))
03-pipelines/qc/checks.py:512:    ts = [v["hook_visible_by_s"] + 0.05, 1.0, v["hook_visible_until_s"]]
03-pipelines/qc/checks.py:515:    out.append(chk("hook.visible", "D4", "hook on screen at 0.5 s and still at 1.5 s (OCR of the frames)", all(s >= 0.7 for s in sc.values()),
21:    "whisper-cli": {
23:      "probe": {"kind": "realpath", "exe": "whisper-cli", "regex": "whisper\\.cpp/([^/]+)/"},
25:        {"name": "model_large_v3_turbo", "glob": "~/.cache/high-frequency/weights/ggerganov/whisper.cpp/*/ggml-large-v3-turbo.bin",

exec
/bin/zsh -lc "jq '{settings, cuts,segments:(.segments|map(del(.words))),first_word_s,last_word_e,duration}' 07-outputs/acceptance-01/day01/v1/edl.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{
  "settings": {
    "decisions": [],
    "end_tail": 1.5,
    "keep_pad": 0.15,
    "line_pad": 0.12,
    "max_pause": 0.32,
    "pre_roll": 0.25,
    "restore_src": [],
    "silent_db": -48.0,
    "tail_audio": 0.35,
    "zoom": 1.08
  },
  "cuts": [
    {
      "in_silence": true,
      "level_after_db": -67.3,
      "level_before_db": -66.7,
      "out_t": 2.466667,
      "src_after": 59.7,
      "src_before": 28.1
    },
    {
      "in_silence": true,
      "level_after_db": -66.4,
      "level_before_db": -66.5,
      "out_t": 6.5,
      "src_after": 78.9,
      "src_before": 63.733333
    },
    {
      "in_silence": true,
      "level_after_db": -67.1,
      "level_before_db": -66.9,
      "out_t": 9.9,
      "src_after": 126.666667,
      "src_before": 82.3
    },
    {
      "in_silence": true,
      "level_after_db": -67.4,
      "level_before_db": -67.1,
      "out_t": 12.1,
      "src_after": 147.433333,
      "src_before": 128.866667
    },
    {
      "in_silence": true,
      "level_after_db": -66.7,
      "level_before_db": -66.9,
      "out_t": 14.9,
      "src_after": 181.9,
      "src_before": 150.233333
    },
    {
      "in_silence": true,
      "level_after_db": -66.5,
      "level_before_db": -67.2,
      "out_t": 19.066667,
      "src_after": 190.9,
      "src_before": 186.066667
    }
  ],
  "segments": [
    {
      "line": "L1",
      "out_in": 0.0,
      "out_out": 2.466667,
      "src_in": 25.633333,
      "src_out": 28.1,
      "take": "L1-t2",
      "zoom": 1.0
    },
    {
      "line": "L2",
      "out_in": 2.466667,
      "out_out": 6.5,
      "src_in": 59.7,
      "src_out": 63.733333,
      "take": "L2-t3",
      "zoom": 1.08
    },
    {
      "line": "L3",
      "out_in": 6.5,
      "out_out": 9.9,
      "src_in": 78.9,
      "src_out": 82.3,
      "take": "L3-t1",
      "zoom": 1.0
    },
    {
      "line": "L4",
      "out_in": 9.9,
      "out_out": 12.1,
      "src_in": 126.666667,
      "src_out": 128.866667,
      "take": "L4-t3",
      "zoom": 1.08
    },
    {
      "line": "L5",
      "out_in": 12.1,
      "out_out": 14.9,
      "src_in": 147.433333,
      "src_out": 150.233333,
      "take": "L5-t3",
      "zoom": 1.0
    },
    {
      "line": "L6",
      "out_in": 14.9,
      "out_out": 19.066667,
      "src_in": 181.9,
      "src_out": 186.066667,
      "take": "L6-t3",
      "zoom": 1.08
    },
    {
      "audio_until": 192.6,
      "line": "L7",
      "out_in": 19.066667,
      "out_out": 21.9,
      "src_in": 190.9,
      "src_out": 193.733333,
      "take": "L7-t1",
      "zoom": 1.0
    }
  ],
  "first_word_s": 0.237,
  "last_word_e": 20.407,
  "duration": 21.9
}

exec
/bin/zsh -lc "jq '{source,transcript_ref,note,hook,question,source_changed}' 07-outputs/acceptance-01/day01/v1/inputs.json; jq '{method,sha256,loudness,checks:(.checks|map(select((.id//.name//\"\")|test(\"hook|loudness|dead_air|end_hold\"))))}' 07-outputs/acceptance-01/day01/v1/qc.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{
  "source": {
    "duration_s": 215.15,
    "file": "rehearsal-session.mp4",
    "kind": "internal_rehearsal",
    "sha256": "605be905981253f228d36abfad5dc67d6db8f6a6ab5f8e8c38a83f7d78e3dbac"
  },
  "transcript_ref": {
    "cache": "assets/renders/day-01/_cache/transcript-605be905.json",
    "cache_sha256": "178f5e8321a988c0505c9250badee28b96818976fadf2d24aec088f92ba1fe09",
    "source_sha256": "605be905981253f228d36abfad5dc67d6db8f6a6ab5f8e8c38a83f7d78e3dbac",
    "why_not_stored": "the full transcript names every aside the speaker said and is kept out of the review pack",
    "words": 258
  },
  "note": null,
  "hook": "Nothing works *yet*. We start anyway.",
  "question": "What should we build next?",
  "source_changed": null
}
{
  "method": {
    "limits": "contrast uses the 95th-percentile background luminance around the caption box, each sampled frame, at the text's own luminance",
    "offset": "cue start against re-timed word start (same method) plus an independent onset check",
    "transcriber": "whisper-cli large-v3-turbo, lexicon prompt only, one run per utterance, words laid on the 10 ms loudness curve"
  },
  "sha256": "fefd6e0192cfd918ea32f75528777de7e1714bf3d5d754a2bc54536b6441741c",
  "loudness": {
    "integrated_lufs": -14.0,
    "lra_lu": 1.2,
    "true_peak_dbtp": -1.4
  },
  "checks": [
    {
      "detail": "[]",
      "id": "cuts.dead_air",
      "level": "required",
      "limit": "< 0.6 s",
      "name": "no dead air of 0.6 s or more (-50 dB) between the start and the last word",
      "pass": true,
      "rubric": "D2",
      "value": "longest 0.05 s"
    },
    {
      "detail": "the question card holds on screen while the voice stops; it is not dead air in the talk",
      "id": "cuts.end_hold",
      "level": "required",
      "limit": "<= 2.0 s",
      "name": "end card hold after the last word",
      "pass": true,
      "rubric": "D2",
      "value": 1.49
    },
    {
      "detail": "",
      "id": "hook.words",
      "level": "required",
      "limit": "<= 7",
      "name": "on-screen hook of 7 words or fewer",
      "pass": true,
      "rubric": "D4",
      "value": 6
    },
    {
      "detail": "{\"0.55\": \"Nothing works yet. We start anyway.\", \"1.0\": \"Nothing works yet. We start anyway.\", \"1.5\": \"Nothing works yet. We start anyway.\"}",
      "id": "hook.visible",
      "level": "required",
      "limit": "match >= 0.70",
      "name": "hook on screen at 0.5 s and still at 1.5 s (OCR of the frames)",
      "pass": true,
      "rubric": "D4",
      "value": {
        "0.55": 1.0,
        "1.0": 1.0,
        "1.5": 1.0
      }
    },
    {
      "detail": "",
      "id": "hook.first_word",
      "level": "required",
      "limit": "<= 0.4 s",
      "name": "first spoken word by 0.4 s",
      "pass": true,
      "rubric": "D4",
      "value": 0.235
    },
    {
      "detail": "",
      "id": "hook.day_label",
      "level": "required",
      "limit": "DAY 01",
      "name": "day label reads exactly DAY 01 (OCR, digits only)",
      "pass": true,
      "rubric": "D4",
      "value": "DAY 01"
    },
    {
      "detail": "",
      "id": "hook.first_frame_content",
      "level": "required",
      "limit": ">= 8",
      "name": "first frame is not blank (pixel spread)",
      "pass": true,
      "rubric": "D4",
      "value": 10.8
    },
    {
      "detail": "",
      "id": "hook.first_frame",
      "level": "required",
      "limit": ">= 0.5",
      "name": "first frame shows a face or a real object (Jev image judgment)",
      "pass": true,
      "rubric": "D4",
      "value": "p=0.81"
    },
    {
      "detail": "",
      "id": "audio.loudness",
      "level": "required",
      "limit": "-14 +/- 1",
      "name": "integrated loudness -14 LUFS +/- 1",
      "pass": true,
      "rubric": "D5",
      "value": "-14.0 LUFS"
    }
  ]
}

exec
/bin/zsh -lc "ls -la assets/raw/day-01; cat 07-outputs/acceptance-01/day01/v2/rights.json; rg -n -i 'say|samantha|daniel|terminal|ffmpeg|retake' 03-pipelines/cut/rehearsal.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
total 206360
drwxr-xr-x@ 8 zero-suminc.  staff       256 Nov 19 05:05 .
drwxr-xr-x@ 3 zero-suminc.  staff        96 Nov 19 05:04 ..
-rw-r--r--@ 1 zero-suminc.  staff      5548 Nov 19 05:05 ground-truth.json
-rw-r--r--@ 1 zero-suminc.  staff  20654470 Nov 19 05:04 rehearsal-audio.wav
-rw-r--r--@ 1 zero-suminc.  staff  84964612 Nov 19 05:05 rehearsal-session.mp4
-rw-r--r--@ 1 zero-suminc.  staff      1304 Nov 19 05:05 script.json
-rw-r--r--@ 1 zero-suminc.  staff      1142 Nov 19 05:05 source.json
-rw-r--r--@ 1 zero-suminc.  staff     14018 Nov 19 05:05 terminal-capture.json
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
3:Audio  macOS `say` reads the shot list (rehearsal_script.py): retakes, fillers, chatter, long pauses, one quiet
5:Video  A terminal replay of REAL engine output. The commands are run now, their output is captured with real
51:def capture_terminal(root: Path) -> list[dict]:
68:def say_piece(part: dict, out_wav: Path, tmp: Path) -> array.array:
71:    r = subprocess.run(["say", "-v", part["voice"], "-r", str(part["rate"]), "-o", str(aiff), text], capture_output=True, text=True,
74:        raise cm.CutError(f"say failed for {part['text'][:30]!r}: {r.stderr[-200:]}")
76:    cm.ffmpeg(["-i", str(aiff), "-ac", "1", "-ar", str(cm.SR), "-c:a", "pcm_s16le", str(wav16)])
105:            a = say_piece(part, tmp / f"{shot['id']}-{i}.wav", tmp)
118:    spec = tmp / "terminal-spec.json"
125:        raise cm.CutError("terminal drawing failed: " + (r.stderr or r.stdout)[-500:])
126:    cm.ffmpeg(["-f", "concat", "-safe", "0", "-i", str(tmp / "frames.txt"), "-vf", "fps=30,format=yuv420p", "-r", "30", "-an",
137:    if shutil_which("say") is None:
138:        raise cm.CutError("macOS `say` is not available")
143:    captures = capture_terminal(root)
144:    video = tmp / "terminal.mp4"
147:    cm.ffmpeg(["-i", str(video), "-i", str(audio), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-ar", "48000",
150:    (d / "terminal-capture.json").write_text(json.dumps(captures, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
156:        "visual": "terminal replay: real output of 8 engine and git commands, captured with real timing, drawn with Pillow and paced to at most 10 lines per second. Not a screen recording of a window. No person on screen.",
157:        "audio": "synthetic voice (macOS say, voices Samantha and Daniel) reading rehearsal_script.py: retakes, fillers, chatter, pauses and one quiet negation. Not a person. Internal only.",
162:            "Film 3 minutes or more of a team member on a phone (9:16, 30 fps, retakes included) following the P3 shot list, with their consent written on the ticket.",

exec
/bin/zsh -lc 'for f in assets/raw/day-01/rehearsal-session.mp4 07-outputs/acceptance-01/day01/{v1,v2}/{final-9x16,proxy-480}.mp4; do ffprobe -v error -show_entries format=filename,duration,size:stream=index,codec_name,profile,width,height,pix_fmt,r_frame_rate,avg_frame_rate,time_base,sample_rate,bit_rate -of compact "$f"; done; shasum -a 256 assets/raw/day-01/rehearsal-session.mp4' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 150ms:
stream|index=0|codec_name=h264|profile=High|width=1080|height=1920|pix_fmt=yuv420p|r_frame_rate=30/1|avg_frame_rate=30/1|time_base=1/15360|bit_rate=2992578
stream|index=1|codec_name=aac|profile=LC|sample_rate=48000|r_frame_rate=0/0|avg_frame_rate=0/0|time_base=1/48000|bit_rate=158544
format|filename=assets/raw/day-01/rehearsal-session.mp4|duration=215.150271|size=84964612
stream|index=0|codec_name=h264|profile=High|width=1080|height=1920|pix_fmt=yuv420p|r_frame_rate=30/1|avg_frame_rate=30/1|time_base=1/15360|bit_rate=9041099
stream|index=1|codec_name=aac|profile=LC|sample_rate=48000|r_frame_rate=0/0|avg_frame_rate=0/0|time_base=1/48000|bit_rate=181201
format|filename=07-outputs/acceptance-01/day01/v1/final-9x16.mp4|duration=21.900000|size=25266885
stream|index=0|codec_name=h264|profile=High|width=480|height=854|pix_fmt=yuv420p|r_frame_rate=30/1|avg_frame_rate=30/1|time_base=1/15360|bit_rate=558786
stream|index=1|codec_name=aac|profile=LC|sample_rate=48000|r_frame_rate=0/0|avg_frame_rate=0/0|time_base=1/48000|bit_rate=46058
format|filename=07-outputs/acceptance-01/day01/v1/proxy-480.mp4|duration=21.900000|size=1680538
stream|index=0|codec_name=h264|profile=High|width=1080|height=1920|pix_fmt=yuv420p|r_frame_rate=30/1|avg_frame_rate=30/1|time_base=1/15360|bit_rate=9119262
stream|index=1|codec_name=aac|profile=LC|sample_rate=48000|r_frame_rate=0/0|avg_frame_rate=0/0|time_base=1/48000|bit_rate=181067
format|filename=07-outputs/acceptance-01/day01/v2/final-9x16.mp4|duration=21.800000|size=25364143
stream|index=0|codec_name=h264|profile=High|width=480|height=854|pix_fmt=yuv420p|r_frame_rate=30/1|avg_frame_rate=30/1|time_base=1/15360|bit_rate=563421
stream|index=1|codec_name=aac|profile=LC|sample_rate=48000|r_frame_rate=0/0|avg_frame_rate=0/0|time_base=1/48000|bit_rate=46054
format|filename=07-outputs/acceptance-01/day01/v2/proxy-480.mp4|duration=21.800000|size=1685566
605be905981253f228d36abfad5dc67d6db8f6a6ab5f8e8c38a83f7d78e3dbac  assets/raw/day-01/rehearsal-session.mp4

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
/bin/zsh -lc "rg -n -i 'p95|offset|arrival|onset|visible from|highlight' 03-pipelines/qc/checks.py 03-pipelines/qc/pixels.py | head -90" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/qc/pixels.py:69:                out.append({"t": t, "text_px": int(text.sum()), "bbox": None, "rows": 0, "bg_lum_p95": None, "contrast": None,
03-pipelines/qc/pixels.py:79:            p95 = float(np.percentile(lum, 95)) if lum.size else 0.0
03-pipelines/qc/pixels.py:86:                        "bg_lum_p95": round(p95, 4), "fg_lum_p5": round(fg, 4), "contrast": round((fg + 0.05) / (p95 + 0.05), 2),
03-pipelines/qc/pixels.py:87:                        "contrast_white": round(1.05 / (p95 + 0.05), 2), "violet_px": int(accent.sum())})
03-pipelines/qc/checks.py:5:Honest limits are written into the check, not hidden: the caption offset is measured against word times laid by the
03-pipelines/qc/checks.py:6:same loudness method that timed the captions, so a second, independent onset check (cue start against the first
03-pipelines/qc/checks.py:217:def onset_check(cues: list[dict], loud: list[float], hop: float = 0.01, thr: float = -46.0, pause: float = 0.15) -> list[float]:
03-pipelines/qc/checks.py:218:    """Independent of any word timing (it reads only the loudness of the shipped audio): every voice onset that follows a
03-pipelines/qc/checks.py:220:    is the word being said; its start is compared with the onset."""
03-pipelines/qc/checks.py:275:                f"{len(overlaps)} overlaps; latest arrival {late * 1000:.0f} ms after its first word", "0 overlaps", json.dumps(overlaps)[:200]),
03-pipelines/qc/checks.py:372:    med, p95 = (statistics.median(offs) if offs else 9.9), percentile(offs, 0.95)
03-pipelines/qc/checks.py:373:    out.append(chk("captions.offset", "D3", "caption offset against re-timed words (median, p95)", med <= 0.08 and p95 <= 0.2,
03-pipelines/qc/checks.py:374:                   f"median {med * 1000:.0f} ms, p95 {p95 * 1000:.0f} ms over {len(offs)} words", "median <= 80 ms, p95 <= 200 ms",
03-pipelines/qc/checks.py:375:                   "same loudness method as the caption timing: see captions.onset for the independent check"))
03-pipelines/qc/checks.py:376:    on = onset_check(cues, loud)
03-pipelines/qc/checks.py:378:    out.append(chk("captions.onset", "D3", "independent onset check: cue start against the first voiced frame after a pause",
03-pipelines/qc/checks.py:379:                   bool(on) and om <= 0.08 and op <= 0.2, f"median {om * 1000:.0f} ms, p95 {op * 1000:.0f} ms over {len(on)} onsets",
03-pipelines/qc/checks.py:380:                   "median <= 80 ms, p95 <= 200 ms"))
03-pipelines/qc/checks.py:405:    arrival = _pixels_by_zone(final, arr, q_start, work, "arr")
03-pipelines/qc/checks.py:410:    out.append(overlap_frame_check(frames, arrival))
03-pipelines/qc/checks.py:419:    return out, {"frames": frames, "arrival_frames": arrival, "ocr_reads": reads}

exec
/bin/zsh -lc "cat assets/raw/day-01/source.json; jq '{sha256:.source.sha256,kind:.source.kind}' 07-outputs/acceptance-01/day01/v2/inputs.json; jq '{example_word:.final_words[0],example_frame:.caption_frames[0],arrival:.caption_arrival_frames[0],transcript:(.final_words|length)}' 07-outputs/acceptance-01/day01/v1/qc.json; jq '.chunks[:2]' 07-outputs/acceptance-01/day01/v1/caption-schedule.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{
  "schema": "raw-source-v1",
  "day": 1,
  "kind": "internal_rehearsal",
  "file": "rehearsal-session.mp4",
  "sha256": "605be905981253f228d36abfad5dc67d6db8f6a6ab5f8e8c38a83f7d78e3dbac",
  "duration_s": 215.150271,
  "visual": "terminal replay: real output of 8 engine and git commands, captured with real timing, drawn with Pillow and paced to at most 10 lines per second. Not a screen recording of a window. No person on screen.",
  "audio": "synthetic voice (macOS say, voices Samantha and Daniel) reading rehearsal_script.py: retakes, fillers, chatter, pauses and one quiet negation. Not a person. Internal only.",
  "consent": "none needed: no person is recorded",
  "capture_clock": "2026-11-19T13:05:46Z",
  "postable": false,
  "needs_a_person": [
    "Film 3 minutes or more of a team member on a phone (9:16, 30 fps, retakes included) following the P3 shot list, with their consent written on the ticket.",
    "Swap it in with one command: bin/engine cut swap-footage <clip.mp4> --day 01 --script script.json",
    "Tick 'I looked for anything private' on the redactions page, and approve with a reply on the Slack card."
  ]
}
{
  "sha256": "605be905981253f228d36abfad5dc67d6db8f6a6ab5f8e8c38a83f7d78e3dbac",
  "kind": "internal_rehearsal"
}
{
  "example_word": {
    "chunk": 0,
    "e": 0.54,
    "s": 0.235,
    "w": "Nothing"
  },
  "example_frame": {
    "bbox": [
      124,
      1040,
      707,
      1209
    ],
    "bg_lum_p95": 0.0034,
    "contrast": 5.7,
    "contrast_white": 19.66,
    "fg_lum_p5": 0.2546,
    "rows": 2,
    "t": 0.794,
    "text_px": 11313,
    "violet_px": 3373
  },
  "arrival": {
    "bbox": [
      122,
      1040,
      656,
      1209
    ],
    "bg_lum_p95": 0.004,
    "contrast": 4.96,
    "contrast_white": 19.45,
    "fg_lum_p5": 0.2177,
    "rows": 2,
    "t": 1.512,
    "text_px": 9858,
    "violet_px": 1937
  },
  "transcript": 62
}
[
  {
    "first_s": 0.237,
    "i": 0,
    "in_s": 0.177,
    "last_e": 1.212,
    "late_by": 0.0,
    "nominal_in": 0.177,
    "out_e": 1.352,
    "out_s": 1.212,
    "text": "Nothing works yet."
  },
  {
    "first_s": 1.412,
    "i": 1,
    "in_s": 1.352,
    "last_e": 2.397,
    "late_by": 0.0,
    "nominal_in": 1.352,
    "out_e": 2.537,
    "out_s": 2.397,
    "text": "We start anyway."
  }
]

exec
/bin/zsh -lc 'ffmpeg -hide_banner -nostdin -nostats -i 07-outputs/acceptance-01/day01/v1/final-9x16.mp4 -vn -af loudnorm=I=-14:TP=-1:LRA=11:print_format=json -f null - 2>&1 | tail -14' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'ffmpeg -hide_banner -nostdin -nostats -i 07-outputs/acceptance-01/day01/v2/final-9x16.mp4 -vn -af loudnorm=I=-14:TP=-1:LRA=11:print_format=json -f null - 2>&1 | tail -14' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "ffmpeg -hide_banner -nostdin -nostats -i 07-outputs/acceptance-01/day01/v2/final-9x16.mp4 -af silencedetect=n=-50dB:d=0.60 -vf 'blackdetect=d=0.1,freezedetect=n=-60dB:d=0.6' -f null - 2>&1 | rg 'silence_(start|end)|black_start|freeze_(start|end)|"'^'"\\[out#'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "ffmpeg -hide_banner -nostdin -nostats -i 07-outputs/acceptance-01/day01/v1/final-9x16.mp4 -af silencedetect=n=-50dB:d=0.60 -vf 'blackdetect=d=0.1,freezedetect=n=-60dB:d=0.6' -f null - 2>&1 | rg 'silence_(start|end)|black_start|freeze_(start|end)|"'^'"\\[out#'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 165ms:
{
	"input_i" : "-14.03",
	"input_tp" : "-1.43",
	"input_lra" : "3.10",
	"input_thresh" : "-24.30",
	"output_i" : "-14.01",
	"output_tp" : "-1.39",
	"output_lra" : "1.10",
	"output_thresh" : "-24.17",
	"normalization_type" : "dynamic",
	"target_offset" : "0.01"
}
[out#0/null @ 0x837410300] video:0KiB audio:8212KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: unknown
size=N/A time=00:00:21.90 bitrate=N/A speed=82.8x elapsed=0:00:00.26    

 succeeded in 166ms:
{
	"input_i" : "-14.03",
	"input_tp" : "-1.45",
	"input_lra" : "3.40",
	"input_thresh" : "-24.30",
	"output_i" : "-13.99",
	"output_tp" : "-1.33",
	"output_lra" : "1.30",
	"output_thresh" : "-24.15",
	"normalization_type" : "dynamic",
	"target_offset" : "-0.01"
}
[out#0/null @ 0x99f03c300] video:0KiB audio:8175KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: unknown
size=N/A time=00:00:21.80 bitrate=N/A speed=82.1x elapsed=0:00:00.26    

 succeeded in 749ms:
[Parsed_blackdetect_0 @ 0x925046400] black_start:2.6 black_end:3.333333 black_duration:0.733333
[Parsed_blackdetect_0 @ 0x925046400] black_start:6.5 black_end:6.6 black_duration:0.1
[Parsed_blackdetect_0 @ 0x925046400] black_start:6.666667 black_end:7.6 black_duration:0.933333
[Parsed_blackdetect_0 @ 0x925046400] black_start:7.633333 black_end:9.8 black_duration:2.166667
[Parsed_blackdetect_0 @ 0x925046400] black_start:14.8 black_end:14.9 black_duration:0.1
[Parsed_blackdetect_0 @ 0x925046400] black_start:14.933333 black_end:16.1 black_duration:1.166667
[Parsed_silencedetect_0 @ 0x925045bc0] silence_start: 20.661771
[Parsed_silencedetect_0 @ 0x925045bc0] silence_end: 21.8 | silence_duration: 1.138229
[out#0/null @ 0x925044300] video:271KiB audio:2044KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: unknown

 succeeded in 750ms:
[Parsed_blackdetect_0 @ 0xa33022400] black_start:2.6 black_end:3.333333 black_duration:0.733333
[Parsed_blackdetect_0 @ 0xa33022400] black_start:14.9 black_end:15 black_duration:0.1
[Parsed_blackdetect_0 @ 0xa33022400] black_start:15.066667 black_end:16.066667 black_duration:1
[Parsed_silencedetect_0 @ 0xa33021ec0] silence_start: 20.761771
[Parsed_silencedetect_0 @ 0xa33021ec0] silence_end: 21.9 | silence_duration: 1.138229
[out#0/null @ 0xa33020300] video:272KiB audio:2053KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: unknown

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
/bin/zsh -lc "sed -n '136,180p;393,420p' 03-pipelines/qc/checks.py; sed -n '26,95p' 03-pipelines/qc/pixels.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
    frames = [data[i:i + n] for i in range(0, len(data) - n + 1, n)]
    out = [0.0]
    for i in range(1, len(frames)):
        moved = sum(1 for p, q in zip(frames[i - 1], frames[i]) if abs(p - q) > pix_delta)
        if moved / n >= share:
            out.append(round(i / fps, 3))
    return out


def cuts(final: Path, edl: dict, words: list[dict], dur: float) -> list[dict]:
    out = []
    bad = [c for c in edl["cuts"] if not c["in_silence"]]
    inside = [c["out_t"] for c in edl["cuts"] if any(w["s"] + 0.01 < c["out_t"] < w["e"] - 0.01 for w in words)]
    out.append(chk("cuts.silence", "D2", "every cut sits in silence (source below -48 dB on both sides)", not bad,
                   f"{len(edl['cuts']) - len(bad)}/{len(edl['cuts'])} in silence", "all", json.dumps(bad)[:200] if bad else ""))
    out.append(chk("cuts.word", "D2", "no cut inside a spoken word (re-transcribed words)", not inside, f"{len(inside)} cuts inside a word",
                   "0", json.dumps(inside)))
    last = edl["last_word_e"] + 0.4
    sil = [s for s in silences(final, -50.0, 0.3) if s[0] < last]
    long_ = [(round(s, 2), round(min(e, last), 2)) for s, e in sil if min(e, last) - s >= 0.6]
    maxs = max([min(e, last) - s for s, e in sil], default=0.0)
    out.append(chk("cuts.dead_air", "D2", "no dead air of 0.6 s or more (-50 dB) between the start and the last word", not long_,
                   f"longest {maxs:.2f} s", "< 0.6 s", json.dumps(long_)))
    tail = dur - edl["last_word_e"]
    out.append(chk("cuts.end_hold", "D2", "end card hold after the last word", tail <= 2.0, round(tail, 2), "<= 2.0 s",
                   "the question card holds on screen while the voice stops; it is not dead air in the talk"))
    bl = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", _filter_log(final, vf="blackdetect=d=0.1:pic_th=0.998:pix_th=0.04"))
    out.append(chk("cuts.black", "D2", "blackdetect empty", not bl, f"{len(bl)} black runs", "0", json.dumps(bl)))
    fr = re.findall(r"freeze_start: ([\d.]+)", _filter_log(final, vf="freezedetect=n=-60dB:d=0.6"))
    out.append(chk("cuts.freeze", "D2", "freezedetect empty (no frame held 0.6 s or more)", not fr, f"{len(fr)} freezes", "0", json.dumps(fr)))
    ch = frame_changes(final)
    gaps = [round(b - a, 2) for a, b in zip(ch, ch[1:] + [dur])]
    out.append(chk("rhythm.visual", "D2", "a visible change at least every 4 s", max(gaps, default=99) <= 4.0,
                   f"longest still stretch {max(gaps, default=0):.2f} s over {len(ch)} changes", "<= 4.0 s"))
    sim, multi = repeat_stats(edl["segments"])
    out.append(chk("cuts.repeat", "D2", "no repeated take (kept segments differ, one take per line)", sim <= 0.8 and not multi,
                   f"max segment text similarity {sim:.2f}; lines with more than one take: {multi or 'none'}", "<= 0.80, one take per line"))
    return out


def repeat_stats(segments: list[dict]) -> tuple[float, dict]:
    """(highest text similarity between kept segments of different takes, {line: [take ids]} for a line cut from two takes)."""
    segs = [(sg.get("take"), " ".join(w["w"] for w in sg["words"]).lower()) for sg in segments]
    sim = max((difflib.SequenceMatcher(None, a, b).ratio() for i, (ta, a) in enumerate(segs) for tb, b in segs[i + 1:]
               if ta != tb and len(a) > 12 and len(b) > 12), default=0.0)
    last_id = edl["words"][-1]["line"]
    q_start = max(3.0, [w for w in edl["words"] if w["line"] == last_id][0]["s"] - 0.1)
    chunks = (schedule or {}).get("chunks") or []
    if chunks:
        vis = [round((c["in_s"] + 0.2 + max(c["out_s"] if c["out_s"] is not None else c["last_e"] + 0.2, c["in_s"] + 0.25)) / 2, 3) for c in chunks]
        arr = [round(c["in_s"] + 0.16, 3) for c in chunks[1:]]
    else:                                                    # no schedule: the schedule check already fails; sample by cue so the rest still reports
        seen_k, vis = {}, []
        for c in cues:
            seen_k.setdefault(int(c["s"]), c)
        vis, arr = [round((c["s"] + c["e"]) / 2, 3) for c in seen_k.values()], []
    frames = _pixels_by_zone(final, vis, q_start, work, "vis")
    arrival = _pixels_by_zone(final, arr, q_start, work, "arr")
    out.append(safe_zone_check(frames, band))
    rows = max((f["rows"] for f in frames), default=0)
    out.append(chk("captions.lines", "D3", "at most two displayed lines", 0 < rows <= 2, f"max {rows} rows", "<= 2"))
    out.append(contrast_check(frames))
    out.append(overlap_frame_check(frames, arrival))
    size = brand["type"]["caption"].get("size_px") or brand["type"]["caption"].get("size") or 0
    out.append(font_check(size, [f["bbox"][3] - f["bbox"][1] for f in frames if f.get("bbox") and f["rows"] == 1]))
    reads = []
    for c, t in zip(chunks, vis):
        got_t = ocr_chunk(final, t, t < 2.7 or t >= q_start - 0.05, work)
        reads.append({"i": c["i"], "want": c["text"], "got": got_t, "score": _fuzzy(got_t, c["text"])})
    if chunks:
        out.append(ocr_phrase_check(reads))
    return out, {"frames": frames, "arrival_frames": arrival, "ocr_reads": reads}

def lin(c: np.ndarray) -> np.ndarray:
    c = c / 255.0
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def rel_lum(rgb: np.ndarray) -> np.ndarray:
    return 0.2126 * lin(rgb[..., 0]) + 0.7152 * lin(rgb[..., 1]) + 0.0722 * lin(rgb[..., 2])


def grab(video: str, t: float, dst: Path) -> None:
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", video, "-frames:v", "1",
                    "-vf", "setsar=1", str(dst)], check=True, env=dict(os.environ))   # this child was started with the cleaned environment (qc.checks._run); ffmpeg gets exactly that


def dilate(mask: np.ndarray, r: int) -> np.ndarray:
    out = mask.copy()
    for dy in range(-r, r + 1, 2):
        for dx in range(-r, r + 1, 2):
            out |= np.roll(np.roll(mask, dy, 0), dx, 1)
    return out


def row_groups(mask: np.ndarray, gap: int = 8) -> int:
    rows = np.where(mask.any(axis=1))[0]
    if rows.size == 0:
        return 0
    return 1 + int((np.diff(rows) > gap).sum())


def captions(video: str, times: list[float], region: tuple[int, int, int, int]) -> list[dict]:
    x0, y0, x1, y1 = region
    out = []
    with tempfile.TemporaryDirectory() as td:
        for t in times:
            p = Path(td) / "f.png"
            grab(video, t, p)
            im = np.asarray(Image.open(p).convert("RGB")).astype(np.float32)
            crop = im[y0:y1, x0:x1]
            white = (crop >= TEXT_MIN).all(axis=2)
            accent = np.sqrt(((crop - ACCENT) ** 2).sum(axis=2)) < 70.0      # the one emphasised word is brand violet, not white
            # white, brand violet, and the tints between them while a word fades from one to the other
            text = white | accent | (rel_lum(crop) >= 0.22)
            if text.sum() < 40:
                out.append({"t": t, "text_px": int(text.sum()), "bbox": None, "rows": 0, "bg_lum_p95": None, "contrast": None,
                            "fg_lum_p5": None, "contrast_white": None, "violet_px": 0})
                continue
            ys, xs = np.where(text)
            bbox = [int(xs.min()) + x0, int(ys.min()) + y0, int(xs.max()) + x0 + 1, int(ys.max()) + y0 + 1]
            halo = dilate(text, 7)
            near = np.zeros_like(text)
            near[max(0, ys.min() - 20): ys.max() + 20, max(0, xs.min() - 20): xs.max() + 20] = True
            bg = near & ~halo
            lum = rel_lum(crop)[bg]
            p95 = float(np.percentile(lum, 95)) if lum.size else 0.0
            # the foreground is white or brand violet: use the darkest 5% of the solid text pixels, so the violet word counts at
            # its own luminance (0.27) and not as white
            core = white | accent
            core_lum = rel_lum(crop)[core]
            fg = float(np.percentile(core_lum, 5)) if core_lum.size >= 20 else 1.0
            out.append({"t": t, "text_px": int(text.sum()), "bbox": bbox, "rows": row_groups(text),
                        "bg_lum_p95": round(p95, 4), "fg_lum_p5": round(fg, 4), "contrast": round((fg + 0.05) / (p95 + 0.05), 2),
                        "contrast_white": round(1.05 / (p95 + 0.05), 2), "violet_px": int(accent.sum())})
    return out


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "captions":
        reg = tuple(int(v) for v in sys.argv[4].split(","))
        print(json.dumps(captions(sys.argv[2], json.loads(Path(sys.argv[3]).read_text()), reg)))

exec
/bin/zsh -lc "ls -la assets/renders/day-01; jq -r '.outputs[]|select(type==\"object\")|select((.path // \"\")|contains(\"final-9x16\"))' 07-outputs/acceptance-01/day01/v1/manifest.json; sed -n '75,93p;259,301p' 03-pipelines/cut/render.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "for v in v1 v2; do jq '{file,sha256,lowest_arrival:(.caption_arrival_frames|min_by(.contrast)|{t,contrast,bbox}),lowest_mid:(.caption_frames|min_by(.contrast)|{t,contrast,bbox}),contrast_failures:([(.caption_arrival_frames[],.caption_frames[])|select(.contrast<4.5)|{t,contrast}])}' 07-outputs/acceptance-01/day01/"'$v/qc.json; done; cat 05-brand/safe-zones.json' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
total 0
drwxr-xr-x@  8 zero-suminc.  staff  256 Nov 19 07:18 .
drwxr-xr-x@  5 zero-suminc.  staff  160 Nov 19 06:05 ..
drwxr-xr-x@  3 zero-suminc.  staff   96 Nov 19 05:39 _cache
drwxr-xr-x@  4 zero-suminc.  staff  128 Nov 19 07:18 recovery
drwxr-xr-x@ 15 zero-suminc.  staff  480 Nov 19 07:18 seeded
drwxr-xr-x@ 16 zero-suminc.  staff  512 Nov 19 07:12 v1
drwxr-xr-x@ 16 zero-suminc.  staff  512 Nov 19 07:14 v2
drwxr-xr-x@ 17 zero-suminc.  staff  544 Nov 19 07:19 v3
{
  "bytes": 25266885,
  "path": "final-9x16.mp4",
  "role": "pack-file",
  "sha256": "fefd6e0192cfd918ea32f75528777de7e1714bf3d5d754a2bc54536b6441741c"
}
def loudnorm(src: Path, dst: Path, *, tp: float = LOUD_TP, i: float = LOUD_I) -> dict:
    """Two-pass linear loudnorm to `i` LUFS with a true-peak ceiling of `tp`. Returns the measurements."""
    r = cm.sh(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(src), "-af",
               f"loudnorm=I={i}:TP={tp}:LRA=11:print_format=json", "-f", "null", "-"], timeout=600)
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr or "", re.S)
    if not m:
        raise cm.CutError("loudnorm pass 1 gave no measurement")
    meas = json.loads(m.group(0))
    filt = (f"loudnorm=I={i}:TP={tp}:LRA=11:measured_I={meas['input_i']}:measured_TP={meas['input_tp']}:"
            f"measured_LRA={meas['input_lra']}:measured_thresh={meas['input_thresh']}:offset={meas['target_offset']}:"
            f"linear=true,aresample={cm.SR}")
    cm.ffmpeg(["-i", str(src), "-af", filt, "-ac", "1", "-c:a", "pcm_s16le", str(dst)], timeout=600)
    return {"pass1": meas, "target_i": i, "target_tp": tp}


def measure_loudness(path: Path) -> dict:
    """Integrated loudness and true peak of any media file (ebur128 with true-peak, the file as shipped)."""
    r = cm.sh(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(path), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"],
              timeout=600)


def make_audio(edl: dict, src_audio: Path, workdir: Path) -> tuple[Path, dict]:
    raw = assemble_audio(edl, src_audio, workdir / "audio-cut.wav")
    norm = workdir / "audio-norm.wav"
    info = loudnorm(raw, norm)
    return norm, info


def render_final(edl: dict, plan: dict, src_video: Path, src_audio: Path, workdir: Path, final: Path, *, masker=None) -> dict:
    """The whole render, staged. Nothing appears at `final` until the staged file decodes and measures right; a
    killed run leaves only staging files, which the next run deletes first."""
    workdir.mkdir(parents=True, exist_ok=True)
    stage = workdir / "staging"
    if stage.exists():
        shutil.rmtree(stage)          # replay after a kill: stale partial files go
    stage.mkdir(parents=True)
    clip = assemble_video(edl, src_video, workdir / "footage-cut.mp4")
    if masker is not None:
        clip = masker(clip)           # sensitive-scan masks go over the footage before the overlays are composed
    tp = LOUD_TP
    for attempt in range(3):
        norm, ln = make_audio_tp(edl, src_audio, workdir, tp)
        project = build_project(plan, clip, workdir)
        rendered = hf_render(project, stage / "render.partial.mp4")
        staged = mux(rendered, norm, stage / "final.partial.mp4")
        m = measure_loudness(staged)
        if m["true_peak_dbtp"] is not None and m["true_peak_dbtp"] > -1.0 and attempt < 2:
            tp -= 0.8
            shutil.rmtree(stage)
            stage.mkdir()
            continue
        break
    atomic.publish(staged, final, decode=decode_ok)
    shutil.rmtree(stage, ignore_errors=True)
    return {"loudnorm": ln, "loudness": m, "target_tp": tp}


def make_audio_tp(edl, src_audio, workdir, tp):
    raw = assemble_audio(edl, src_audio, workdir / "audio-cut.wav")
    norm = workdir / "audio-norm.wav"
    return norm, loudnorm(raw, norm, tp=tp)


 succeeded in 0ms:
{
  "file": "final-9x16.mp4",
  "sha256": "fefd6e0192cfd918ea32f75528777de7e1714bf3d5d754a2bc54536b6441741c",
  "lowest_arrival": {
    "t": 20.157,
    "contrast": 4.18,
    "bbox": [
      124,
      1150,
      290,
      1196
    ]
  },
  "lowest_mid": {
    "t": 20.402,
    "contrast": 4.72,
    "bbox": [
      124,
      1148,
      291,
      1195
    ]
  },
  "contrast_failures": [
    {
      "t": 14.317,
      "contrast": 4.33
    },
    {
      "t": 20.157,
      "contrast": 4.18
    }
  ]
}
{
  "file": "final-9x16.mp4",
  "sha256": "090d216458c6637f64935d4d651f27b627d7a9cef2ca2c60ecdb8f4e940eabc4",
  "lowest_arrival": {
    "t": 20.057,
    "contrast": 4.18,
    "bbox": [
      124,
      1150,
      290,
      1196
    ]
  },
  "lowest_mid": {
    "t": 20.302,
    "contrast": 4.71,
    "bbox": [
      124,
      1148,
      291,
      1195
    ]
  },
  "contrast_failures": [
    {
      "t": 14.217,
      "contrast": 4.33
    },
    {
      "t": 20.057,
      "contrast": 4.18
    }
  ]
}
{
  "version": "0.1.0",
  "canvas": {
    "width": 1080,
    "height": 1920
  },
  "status": "adopted_pending_phone_confirmation",
  "spec_starting_values_px": {
    "top": 220,
    "bottom": 420,
    "left": 60,
    "right": 140,
    "source": "01-plan/SPEC.md section 3.4 (P4), starting values"
  },
  "platform_clear_bands": {
    "note": "Clear bands the three platforms leave free of UI chrome, scaled to 1080x1920. Source: HyperFrames 0.9.70 `check --safe-zone` data (core/dist/safeAreas.js), which is what `hyperframes check` enforces.",
    "tiktok": {
      "source_canvas": "720x1280",
      "bands_px": [
        {
          "y": [
            240,
            840
          ],
          "x": [
            120,
            960
          ]
        },
        {
          "y": [
            840,
            1260
          ],
          "x": [
            120,
            780
          ]
        }
      ]
    },
    "reels": {
      "source_canvas": "percent",
      "bands_px": [
        {
          "y": [
            269,
            1248
          ],
          "x": [
            65,
            1015
          ]
        }
      ]
    },
    "shorts": {
      "source_canvas": "1080x1920",
      "bands_px": [
        {
          "y": [
            288,
            1248
          ],
          "x": [
            48,
            888
          ]
        }
      ]
    }
  },
  "adopted": {
    "note": "True intersection of the three platform bands, as stepped row bands (`content_bands`). Above y=840 the zone is x 120-888 (Shorts right edge). Below y=840 TikTok's own band narrows it to x 120-780. `content_bbox` is only the bounding box of those bands: do not place anything in it that is outside `content_bands`. Hooks, labels and cards live in `content_bands`; captions live in `caption_band`, which sits wholly in the narrow lower band. `mb validate` recomputes the intersection from `platform_clear_bands` and fails when this block drifts; `hyperframes check` (its default `--safe-zone` covers tiktok, reels and shorts) enforces the platform bands on every block (it, not this file, positions-checks the blocks).",
    "caption_band": {
      "x": [
        120,
        780
      ],
      "y": [
        1000,
        1248
      ]
    },
    "day_label": {
      "x": [
        120,
        560
      ],
      "y": [
        288,
        360
      ]
    },
    "margins_px": {
      "top": 288,
      "bottom": 672,
      "left": 120,
      "right_above_y840": 192,
      "right_below_y840": 300
    },
    "content_bands": [
      {
        "y": [
          288,
          840
        ],
        "x": [
          120,
          888
        ]
      },
      {
        "y": [
          840,
          1248
        ],
        "x": [
          120,
          780
        ]
      }
    ],
    "content_bbox": {
      "x": [
        120,
        888
      ],
      "y": [
        288,
        1248
      ]
    }
  },
  "never_place_here": [
    {
      "name": "right action stack",
      "x": [
        888,
        1080
      ],
      "y": [
        700,
        1500
      ]
    },
    {
      "name": "bottom caption and handle",
      "x": [
        0,
        1080
      ],
      "y": [
        1260,
        1920
      ]
    },
    {
      "name": "top status and search bar",
      "x": [
        0,
        1080
      ],
      "y": [
        0,
        240
      ]
    }
  ],
  "verification": {
    "tooling": "06-templates/motion/_tools/mb overlay -> 05-brand/references/safe-zone-overlay-360x640.png (the adopted zone drawn over a real block frame at 360x640)",
    "automated": "`hyperframes check` with the default `--safe-zone` (tiktok, reels, shorts) reports zero outside_safe_zone findings on all twelve blocks",
    "phone_capture": "NOT YET DONE. Needs a person: see 05-brand/references/PHONE-CAPTURE-NEEDED.md. Until a phone screenshot of a private IG draft and a private TikTok draft is recorded, this file is `adopted_pending_phone_confirmation`.",
    "recorded": "05-brand/references/safe-zone-evidence.md"
  }
}

exec
/bin/zsh -lc 'for t in 0 0.5 1.5; do echo "$t"; ffmpeg -nostdin -v error -ss "$t" -i 07-outputs/acceptance-01/day01/v1/final-9x16.mp4 -frames:v 1 -c:v png -f image2pipe - | tesseract stdin stdout --psm 11 2>/dev/null | head -32; done' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 1476ms:
0
@ REC 00:24.8

internal_rehearsal

]; no denied host, no billed key

[ok

] child—-env

model chi

ldren get a cleaned environment

[ok ] secrets-scan

no secret

ior card pattern. in tracked text

[ok

] assets—index

2 indexed

, 2 re-hashed clean, @ not on this machin

[=

-

0.5
@ REC 00:25.2

internal_rehearsal

]; no denied host

no billed key

[ok

] child-env

model chi

ldren get a cleaned environment

[oK * DAY 81 lets—scan

no secret

a pattern in tracked text

N,

assets—index

2 indexed

ott

d elean

1.5
@ REC 00:26.3

internal_rehearsal

]; no denied host, no billed key

[ok

] child—-env

model chi

ldren get a cleaned environment

fol DAY 61 |

e DAY 81 Jets—scan

no secret

— pattennmuim tracked text

[ok

assets— TEX

2 indexed

Noi ing

works yet.


hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "head -32 03-pipelines/qc/pixels.py; rg -n 'def _pixels_by_zone|_pixels_by_zone|region =|caption_region|pixel_worker|PIXEL' 03-pipelines/qc/checks.py; ls -la assets/renders/day-01/v1; python3 -B -c 'import numpy; print(numpy.__version__)'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
"""Pixel measurements for QC. Runs as a `uv run --with pillow --with numpy` child (the engine itself is stdlib only).

    python pixels.py captions <video> <times.json> <x0,y0,x1,y1>   -> JSON on stdout

For each time it grabs one frame, finds the white caption text (all channels at or above 235) inside the search
region, and reports the text bounding box, the number of text rows, and the WCAG contrast of white text against the
background around it (a conservative 95th percentile of the background's relative luminance, text and its
anti-aliased halo excluded).
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

TEXT_MIN = 235
ACCENT = np.array([132.0, 125.0, 255.0], dtype=np.float32)   # 05-brand accent #847dff


def lin(c: np.ndarray) -> np.ndarray:
    c = c / 255.0
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def rel_lum(rgb: np.ndarray) -> np.ndarray:
    return 0.2126 * lin(rgb[..., 0]) + 0.7152 * lin(rgb[..., 1]) + 0.0722 * lin(rgb[..., 2])
339:def _pixels_by_zone(final: Path, times: list[float], q_start: float, work: Path, tag: str) -> list[dict]:
404:    frames = _pixels_by_zone(final, vis, q_start, work, "vis")
405:    arrival = _pixels_by_zone(final, arr, q_start, work, "arr")
total 102864
drwxr-xr-x@ 16 zero-suminc.  staff       512 Nov 19 07:12 .
drwxr-xr-x@  8 zero-suminc.  staff       256 Nov 19 07:18 ..
-rw-r--r--@  1 zero-suminc.  staff   2102478 Nov 19 07:10 audio-cut.wav
-rw-r--r--@  1 zero-suminc.  staff   2102478 Nov 19 07:10 audio-norm.wav
-rw-------@  1 zero-suminc.  staff      4515 Nov 19 07:10 caption-schedule.json
drwxr-xr-x@  4 zero-suminc.  staff       128 Nov 19 07:11 excerpts
-rw-r--r--@  1 zero-suminc.  staff  20887595 Nov 19 07:10 footage-cut.mp4
drwxr-xr-x@ 11 zero-suminc.  staff       352 Nov 19 07:10 hf
-rw-------@  1 zero-suminc.  staff       627 Nov 19 07:09 ingest.json
-rw-------@  1 zero-suminc.  staff      4794 Nov 19 07:10 plan.json
drwxr-xr-x@ 15 zero-suminc.  staff       480 Nov 19 07:12 qc
drwxr-xr-x@  2 zero-suminc.  staff        64 Nov 19 07:10 scan1
drwxr-xr-x@  2 zero-suminc.  staff        64 Nov 19 07:10 scan2
-rw-r--r--@  1 zero-suminc.  staff   6884886 Nov 19 07:09 src-16k.wav
-rw-r--r--@  1 zero-suminc.  staff  20654504 Nov 19 07:09 src-audio.wav
-rw-------@  1 zero-suminc.  staff        54 Nov 19 07:12 timing.json
2.5.2

exec
/bin/zsh -lc 'for v in v1 v2; do ffmpeg -hide_banner -nostdin -nostats -i 07-outputs/acceptance-01/day01/$v/final-9x16.mp4 -an -vf '"'blackdetect' -f null - 2>&1 | rg 'black_start|"'^Input'"'; done" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 684ms:
Input #0, mov,mp4,m4a,3gp,3g2,mj2, from '07-outputs/acceptance-01/day01/v1/final-9x16.mp4':
Input #0, mov,mp4,m4a,3gp,3g2,mj2, from '07-outputs/acceptance-01/day01/v2/final-9x16.mp4':
[Parsed_blackdetect_0 @ 0xc8f041980] black_start:7.633333 black_end:9.8 black_duration:2.166667

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "sed -n '332,360p' 03-pipelines/qc/checks.py; jq '.caption_arrival_frames[] | select(.contrast==4.18)' 07-outputs/acceptance-01/day01/v1/qc.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
    r = _run(["uv", "run", "--no-project", "--python", "3.12", "--quiet", "--with", "pillow", "--with", "numpy", "python", str(px),
              "captions", str(final), str(tfile), region], timeout=600)
    if r.returncode != 0:
        raise RuntimeError("pixel check failed: " + (r.stderr or "")[-300:])
    return json.loads(r.stdout)


def _pixels_by_zone(final: Path, times: list[float], q_start: float, work: Path, tag: str) -> list[dict]:
    """Caption frames. While the hook title (0 to 2.7 s) or the ending question card is up only the part of the frame below y 1040
    is read, otherwise the title would be measured as caption."""
    titled = [x for x in times if x < 2.7 or x >= q_start - 0.05]
    plain = [x for x in times if x not in titled]
    frames = _pixel_batch(final, plain, "0,850,1080,1400", work, tag + "-plain") + _pixel_batch(final, titled, "0,1040,1080,1400", work, tag + "-titled")
    return sorted(frames, key=lambda f: f["t"])


def ocr_chunk(final: Path, t: float, titled: bool, work: Path) -> str:
    y0 = 1040 if titled else 850
    png = work / f"cap-ocr-{t:.2f}.png"
    _run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(final), "-frames:v", "1", "-vf",
          f"crop=1080:{1400 - y0}:0:{y0},scale=iw*1.5:ih*1.5:flags=lanczos,format=gray,negate", str(png)])
    txt = re.sub(r"\s+", " ", _run(["tesseract", str(png), "-", "--psm", "6"]).stdout or "").strip()
    png.unlink(missing_ok=True)
    return txt


def captions(final: Path, cues: list[dict], hyp: list[dict], loud: list[float], *, brand: dict, zones: dict, work: Path,
             script_lines: list[dict], edl: dict, schedule: dict | None = None, vtt_text: str | None = None) -> tuple[list[dict], dict]:
    out = []
{
  "bbox": [
    124,
    1150,
    290,
    1196
  ],
  "bg_lum_p95": 0.0083,
  "contrast": 4.18,
  "contrast_white": 18.01,
  "fg_lum_p5": 0.1937,
  "rows": 1,
  "t": 20.157,
  "text_px": 2702,
  "violet_px": 2702
}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import subprocess
import numpy as np
from pathlib import Path
for v,t in ((\"v1\",\"20.157\"),(\"v2\",\"20.057\")):
    file=Path(\"07-outputs/acceptance-01/day01\")/v/\"final-9x16.mp4\"
    raw=subprocess.check_output([\"ffmpeg\",\"-nostdin\",\"-v\",\"error\",\"-ss\",t,\"-i\",str(file),\"-frames:v\",\"1\",\"-pix_fmt\",\"rgb24\",\"-f\",\"rawvideo\",\"pipe:1\"])
    crop=np.frombuffer(raw,np.uint8).reshape(1920,1080,3)[1040:1400].astype(float)
    rgb=crop/255
    lum=(np.where(rgb<=0.04045,rgb/12.92,((rgb+0.055)/1.055)**2.4)*[0.2126,0.7152,0.0722]).sum(axis=2)
    core=(crop.min(axis=2)>=235) | (((crop-[132,125,255])**2).sum(axis=2)<70**2)
    glyph=core | (lum>=0.22)
    y,x=np.nonzero(glyph)
    halo=np.logical_or.reduce([np.roll(glyph,(i,j),(0,1)) for i in range(-7,8,2) for j in range(-7,8,2)]) | glyph
    bg=~halo
    roi=np.s_[max(0,y.min()-20):y.max()+20,max(0,x.min()-20):x.max()+20]
    ratio=(np.percentile(lum[core],5)+0.05)/(np.percentile(lum[roi][bg[roi]],95)+0.05)
    print(v,t,round(ratio,3))'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 290ms:
v1 20.157 4.178
v2 20.057 4.184

codex
{
  "rows": [
    {
      "id": "D1",
      "status": "fail",
      "evidence": [
        "01-plan/RUBRIC.md",
        "assets/raw/day-01/source.json",
        "assets/raw/day-01/rehearsal-session.mp4",
        "07-outputs/acceptance-01/day01/v1/inputs.json",
        "07-outputs/acceptance-01/day01/v2/inputs.json"
      ],
      "reason": "Both versions use the same 215.150-second source, and its SHA-256 matches both input records. The source is a drawn terminal replay with synthetic speech, so it fails section D’s requirement for real rehearsal footage."
    },
    {
      "id": "D2",
      "status": "fail",
      "evidence": [
        "07-outputs/acceptance-01/day01/v1/final-9x16.mp4",
        "07-outputs/acceptance-01/day01/v2/final-9x16.mp4",
        "07-outputs/acceptance-01/day01/v1/edl.json"
      ],
      "reason": "FFmpeg’s default blackdetect flagged 7.633–9.800 s in v2, a 2.167-second interval where the rubric requires zero detections. Both renders also ended with 1.138 seconds of silence at the −50 dB threshold."
    },
    {
      "id": "D3",
      "status": "fail",
      "evidence": [
        "07-outputs/acceptance-01/day01/v1/final-9x16.mp4",
        "07-outputs/acceptance-01/day01/v1/qc.json",
        "07-outputs/acceptance-01/day01/v2/final-9x16.mp4",
        "07-outputs/acceptance-01/day01/v2/qc.json"
      ],
      "reason": "The final caption measured 4.18:1 contrast at 20.157 s in v1 and 20.057 s in v2. Both sampled frames fall below the required 4.5:1."
    },
    {
      "id": "D4",
      "status": "fail",
      "evidence": [
        "07-outputs/acceptance-01/day01/v1/final-9x16.mp4",
        "07-outputs/acceptance-01/day01/v1/cut-sheet.md",
        "assets/raw/day-01/source.json",
        "03-pipelines/cut/rehearsal.py"
      ],
      "reason": "The first frame shows terminal text drawn with Pillow from recorded command output. It contains neither a filmed face nor the real object required for the opening shot."
    },
    {
      "id": "D5",
      "status": "fail",
      "evidence": [
        "07-outputs/acceptance-01/day01/v1/final-9x16.mp4",
        "07-outputs/acceptance-01/day01/v2/final-9x16.mp4",
        "assets/raw/day-01/source.json",
        "01-plan/RUBRIC.md"
      ],
      "reason": "Both renders measured −14.03 LUFS, with true peaks of −1.43 dBTP in v1 and −1.45 dBTP in v2. The mix meets the audio limits, but both renders use macOS text-to-speech and lack the real rehearsal recording required for every D row."
    }
  ]
}
hook: Stop
hook: Stop Completed
tokens used
75,693
{
  "rows": [
    {
      "id": "D1",
      "status": "fail",
      "evidence": [
        "01-plan/RUBRIC.md",
        "assets/raw/day-01/source.json",
        "assets/raw/day-01/rehearsal-session.mp4",
        "07-outputs/acceptance-01/day01/v1/inputs.json",
        "07-outputs/acceptance-01/day01/v2/inputs.json"
      ],
      "reason": "Both versions use the same 215.150-second source, and its SHA-256 matches both input records. The source is a drawn terminal replay with synthetic speech, so it fails section D’s requirement for real rehearsal footage."
    },
    {
      "id": "D2",
      "status": "fail",
      "evidence": [
        "07-outputs/acceptance-01/day01/v1/final-9x16.mp4",
        "07-outputs/acceptance-01/day01/v2/final-9x16.mp4",
        "07-outputs/acceptance-01/day01/v1/edl.json"
      ],
      "reason": "FFmpeg’s default blackdetect flagged 7.633–9.800 s in v2, a 2.167-second interval where the rubric requires zero detections. Both renders also ended with 1.138 seconds of silence at the −50 dB threshold."
    },
    {
      "id": "D3",
      "status": "fail",
      "evidence": [
        "07-outputs/acceptance-01/day01/v1/final-9x16.mp4",
        "07-outputs/acceptance-01/day01/v1/qc.json",
        "07-outputs/acceptance-01/day01/v2/final-9x16.mp4",
        "07-outputs/acceptance-01/day01/v2/qc.json"
      ],
      "reason": "The final caption measured 4.18:1 contrast at 20.157 s in v1 and 20.057 s in v2. Both sampled frames fall below the required 4.5:1."
    },
    {
      "id": "D4",
      "status": "fail",
      "evidence": [
        "07-outputs/acceptance-01/day01/v1/final-9x16.mp4",
        "07-outputs/acceptance-01/day01/v1/cut-sheet.md",
        "assets/raw/day-01/source.json",
        "03-pipelines/cut/rehearsal.py"
      ],
      "reason": "The first frame shows terminal text drawn with Pillow from recorded command output. It contains neither a filmed face nor the real object required for the opening shot."
    },
    {
      "id": "D5",
      "status": "fail",
      "evidence": [
        "07-outputs/acceptance-01/day01/v1/final-9x16.mp4",
        "07-outputs/acceptance-01/day01/v2/final-9x16.mp4",
        "assets/raw/day-01/source.json",
        "01-plan/RUBRIC.md"
      ],
      "reason": "Both renders measured −14.03 LUFS, with true peaks of −1.43 dBTP in v1 and −1.45 dBTP in v2. The mix meets the audio limits, but both renders use macOS text-to-speech and lack the real rehearsal recording required for every D row."
    }
  ]
}

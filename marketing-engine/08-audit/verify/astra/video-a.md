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
session id: 01a1f6dd-87f4-7c10-90d9-81da3e9753e4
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
I’ll read the rubric and spec, then check D1 through D5 against the render and its supporting files using read-only commands.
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
/bin/zsh -lc 'cat 01-plan/RUBRIC.md 01-plan/SPEC.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
/bin/zsh -lc 'ls -la ../BRIEF.md ../plans/v3-launch-plan-jan14.md ../meeting/decisions.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
-rw-r--r--@ 1 zero-suminc.  staff  10114 Nov 19 02:25 ../BRIEF.md
-rw-r--r--@ 1 zero-suminc.  staff  13462 Nov 19 02:25 ../meeting/decisions.md
-rw-r--r--@ 1 zero-suminc.  staff  11473 Nov 19 02:25 ../plans/v3-launch-plan-jan14.md

exec
/bin/zsh -lc 'ls -la 07-outputs/acceptance-01/day01/v1 && ls -la data/_rehearsal && ls -la data' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
total 56248
drwxr-xr-x@ 24 zero-suminc.  staff       768 Nov 19 14:20 .
drwxr-xr-x@ 13 zero-suminc.  staff       416 Nov 19 14:46 ..
-rw-------@  1 zero-suminc.  staff      3581 Nov 19 14:18 blocks.json
-rw-------@  1 zero-suminc.  staff       195 Nov 19 14:19 caption-ig.txt
-rw-r--r--@  1 zero-suminc.  staff      4515 Nov 19 14:18 caption-schedule.json
-rw-------@  1 zero-suminc.  staff       109 Nov 19 14:19 caption-tiktok.txt
-rw-------@  1 zero-suminc.  staff      1018 Nov 19 14:19 captions.vtt
-rw-r--r--@  1 zero-suminc.  staff    776454 Nov 19 14:19 cover.png
-rw-------@  1 zero-suminc.  staff      7173 Nov 19 14:20 cut-sheet.md
-rw-------@  1 zero-suminc.  staff     22065 Nov 19 14:17 edl.json
-rw-------@  1 zero-suminc.  staff      2622 Nov 19 14:19 excerpts.json
-rw-r--r--@  1 zero-suminc.  staff  24786580 Nov 19 14:18 final-9x16.mp4
-rw-------@  1 zero-suminc.  staff     23336 Nov 19 14:17 inputs.json
-rw-------@  1 zero-suminc.  staff       438 Nov 19 14:19 judge.json
-rw-------@  1 zero-suminc.  staff      6168 Nov 19 14:20 manifest.json
-rw-r--r--@  1 zero-suminc.  staff    339225 Nov 19 14:19 original-excerpts-360.mp4
-rw-------@  1 zero-suminc.  staff      1752 Nov 19 14:20 post-checklist.md
-rw-r--r--@  1 zero-suminc.  staff    813073 Nov 19 14:19 proof-shot.png
-rw-r--r--@  1 zero-suminc.  staff   1696912 Nov 19 14:19 proxy-480.mp4
-rw-------@  1 zero-suminc.  staff     38599 Nov 19 14:20 qc.json
-rw-------@  1 zero-suminc.  staff      1314 Nov 19 14:19 redactions.json
-rw-------@  1 zero-suminc.  staff      1898 Nov 19 14:18 render.json
-rw-------@  1 zero-suminc.  staff    217243 Nov 19 14:20 review.html
-rw-------@  1 zero-suminc.  staff       575 Nov 19 14:19 rights.json
total 2080
drwxr-xr-x@ 18 zero-suminc.  staff     576 Nov 19 07:48 .
drwxr-xr-x@ 34 zero-suminc.  staff    1088 Nov 19 16:50 ..
-rw-r--r--@  1 zero-suminc.  staff       0 Nov 19 02:42 .gitkeep
-rw-r--r--@  1 zero-suminc.  staff    3571 Nov 19 03:21 aeo_checks.jsonl
-rw-r--r--@  1 zero-suminc.  staff   13032 Nov 19 03:20 creators.jsonl
-rw-r--r--@  1 zero-suminc.  staff    3206 Nov 19 16:39 experiments.jsonl
-rw-r--r--@  1 zero-suminc.  staff  102752 Nov 19 03:27 hooks.jsonl
-rw-r--r--@  1 zero-suminc.  staff   43927 Nov 19 03:28 keywords.jsonl
-rw-r--r--@  1 zero-suminc.  staff  164160 Nov 19 07:48 metrics.jsonl
-rw-r--r--@  1 zero-suminc.  staff   57174 Nov 19 03:20 outliers.jsonl
-rw-r--r--@  1 zero-suminc.  staff   17732 Nov 19 07:48 posts.jsonl
-rw-r--r--@  1 zero-suminc.  staff    2514 Nov 19 16:39 reviews.jsonl
-rw-r--r--@  1 zero-suminc.  staff  467070 Nov 19 16:44 runs.jsonl
-rw-r--r--@  1 zero-suminc.  staff    6526 Nov 19 07:48 scripts.jsonl
-rw-r--r--@  1 zero-suminc.  staff   92942 Nov 19 03:28 signals.jsonl
-rw-r--r--@  1 zero-suminc.  staff   22856 Nov 19 07:48 specs.jsonl
-rw-r--r--@  1 zero-suminc.  staff     485 Nov 19 05:19 spend.jsonl
-rw-r--r--@  1 zero-suminc.  staff   33499 Nov 19 03:28 trends.jsonl
total 35576
drwxr-xr-x@ 34 zero-suminc.  staff      1088 Nov 19 16:50 .
drwxr-xr-x@ 17 zero-suminc.  staff       544 Nov 19 13:21 ..
-rw-r--r--@  1 zero-suminc.  staff         0 Nov 19 02:42 .writer.lock
drwxr-xr-x@  3 zero-suminc.  staff        96 Nov 19 02:42 _quarantine
drwxr-xr-x@ 18 zero-suminc.  staff       576 Nov 19 07:48 _rehearsal
drwxr-xr-x@  3 zero-suminc.  staff        96 Nov 19 04:02 _sinks
-rw-r--r--@  1 zero-suminc.  staff     58113 Nov 19 04:18 aeo_checks.jsonl
-rw-r--r--@  1 zero-suminc.  staff         0 Nov 19 02:42 approvals.jsonl
-rw-r--r--@  1 zero-suminc.  staff      4988 Nov 19 14:00 assets.jsonl
-rw-r--r--@  1 zero-suminc.  staff      4682 Nov 19 07:57 audit.jsonl
-rw-------@  1 zero-suminc.  staff     46836 Nov 19 16:50 calendar.jsonl
-rw-r--r--@  1 zero-suminc.  staff         0 Nov 19 02:42 claims.jsonl
-rw-r--r--@  1 zero-suminc.  staff     16591 Nov 19 13:55 creators.jsonl
-rw-r--r--@  1 zero-suminc.  staff         0 Nov 19 02:42 emails.jsonl
-rw-r--r--@  1 zero-suminc.  staff  12947456 Nov 19 16:44 engine.sqlite
-rw-r--r--@  1 zero-suminc.  staff     55447 Nov 19 16:27 events.jsonl
-rw-r--r--@  1 zero-suminc.  staff         0 Nov 19 02:42 experiments.jsonl
-rw-r--r--@  1 zero-suminc.  staff    102163 Nov 19 13:56 hooks.jsonl
-rw-r--r--@  1 zero-suminc.  staff    182866 Nov 19 14:04 ideas.jsonl
-rw-r--r--@  1 zero-suminc.  staff    317057 Nov 19 18:22 judgements.jsonl
-rw-r--r--@  1 zero-suminc.  staff     64832 Nov 19 13:58 keywords.jsonl
-rw-r--r--@  1 zero-suminc.  staff         0 Nov 19 02:42 metrics.jsonl
-rw-r--r--@  1 zero-suminc.  staff    153513 Nov 19 13:58 outliers.jsonl
-rw-r--r--@  1 zero-suminc.  staff         0 Nov 19 02:42 posts.jsonl
-rw-r--r--@  1 zero-suminc.  staff         0 Nov 19 02:42 renders.jsonl
-rw-r--r--@  1 zero-suminc.  staff         0 Nov 19 02:42 reviews.jsonl
-rw-r--r--@  1 zero-suminc.  staff   3634470 Nov 19 18:30 runs.jsonl
-rw-------@  1 zero-suminc.  staff     42340 Nov 19 02:59 schema.json
-rw-r--r--@  1 zero-suminc.  staff    333666 Nov 19 16:49 scripts.jsonl
-rw-r--r--@  1 zero-suminc.  staff    128182 Nov 19 13:58 signals.jsonl
-rw-r--r--@  1 zero-suminc.  staff         0 Nov 19 02:42 specs.jsonl
-rw-r--r--@  1 zero-suminc.  staff      4807 Nov 19 05:53 spend.jsonl
-rw-r--r--@  1 zero-suminc.  staff     70551 Nov 19 13:58 trends.jsonl
-rw-r--r--@  1 zero-suminc.  staff      1363 Nov 19 13:56 watchlist-approval-request.json

exec
/bin/zsh -lc 'pwd && git rev-parse --show-toplevel && git config --get remote.origin.url' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'cat 07-outputs/acceptance-01/day01/v1/render.json 07-outputs/acceptance-01/day01/v2/render.json 07-outputs/acceptance-01/day01/v1/rights.json 07-outputs/acceptance-01/day01/v1/captions.vtt && cat 07-outputs/acceptance-01/day01/v1/cut-sheet.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{
  "audio_provenance": {
    "audio_stream": {
      "channels": 1,
      "codec": "aac",
      "duration_s": 215.15,
      "sample_rate": 48000
    },
    "lag_s": 0.0,
    "matched": true,
    "method": "Pearson r of the 20 ms loudness envelope (dB) of the source audio against the synthetic master, best lag within +-0.25 s, match at r >= 0.9",
    "r": 1.0,
    "schema": "audio-provenance-v1",
    "source_file": "rehearsal-session.mp4",
    "source_kind": "internal_rehearsal",
    "source_sha256": "605be905981253f228d36abfad5dc67d6db8f6a6ab5f8e8c38a83f7d78e3dbac",
    "synthetic_master": {
      "file": "rehearsal-audio.wav",
      "generator": "macOS say",
      "recorded_sha256": "a0280996f6a46a98832f28179861f2afa0cb93914f08f935bad7a3bd37285f4d",
      "sha256": "a0280996f6a46a98832f28179861f2afa0cb93914f08f935bad7a3bd37285f4d",
      "voices": [
        "Daniel",
        "Samantha"
      ]
    },
    "voice": "synthetic"
  },
  "duration_s": 21.900001,
  "final_sha256": "6bf6bdad8e7f6e28df8813dc3a8b627b7431e5adc0a17839ab6dac038aa13719",
  "hyperframes": "hyperframes@0.9.70",
  "loudness": {
    "integrated_lufs": -14.0,
    "lra_lu": 1.2,
    "true_peak_dbtp": -1.4
  },
  "loudnorm": {
    "pass1": {
      "input_i": "-22.83",
      "input_lra": "2.80",
      "input_thresh": "-33.11",
      "input_tp": "-8.69",
      "normalization_type": "dynamic",
      "output_i": "-14.06",
      "output_lra": "1.20",
      "output_thresh": "-24.24",
      "output_tp": "-1.50",
      "target_offset": "0.06"
    },
    "pass1_filter": "loudnorm=I=-14.0:TP=-1.5:LRA=11:print_format=json",
    "pass2_filter": "loudnorm=I=-14.0:TP=-1.5:LRA=11:measured_I=-22.83:measured_TP=-8.69:measured_LRA=2.80:measured_thresh=-33.11:offset=0.06:linear=true,aresample=48000",
    "target_i": -14.0,
    "target_lra": 11.0,
    "target_tp": -1.5
  },
  "schema": "render-v1",
  "target_tp": -1.5
}
{
  "audio_provenance": {
    "audio_stream": {
      "channels": 1,
      "codec": "aac",
      "duration_s": 215.15,
      "sample_rate": 48000
    },
    "lag_s": 0.0,
    "matched": true,
    "method": "Pearson r of the 20 ms loudness envelope (dB) of the source audio against the synthetic master, best lag within +-0.25 s, match at r >= 0.9",
    "r": 1.0,
    "schema": "audio-provenance-v1",
    "source_file": "rehearsal-session.mp4",
    "source_kind": "internal_rehearsal",
    "source_sha256": "605be905981253f228d36abfad5dc67d6db8f6a6ab5f8e8c38a83f7d78e3dbac",
    "synthetic_master": {
      "file": "rehearsal-audio.wav",
      "generator": "macOS say",
      "recorded_sha256": "a0280996f6a46a98832f28179861f2afa0cb93914f08f935bad7a3bd37285f4d",
      "sha256": "a0280996f6a46a98832f28179861f2afa0cb93914f08f935bad7a3bd37285f4d",
      "voices": [
        "Daniel",
        "Samantha"
      ]
    },
    "voice": "synthetic"
  },
  "duration_s": 21.8,
  "final_sha256": "0f59dd9685ff6f41197d29ce6d7211f5f9dde8f2caa0c440fd5b6a3b17a1044c",
  "hyperframes": "hyperframes@0.9.70",
  "loudness": {
    "integrated_lufs": -14.0,
    "lra_lu": 1.4,
    "true_peak_dbtp": -1.4
  },
  "loudnorm": {
    "pass1": {
      "input_i": "-22.87",
      "input_lra": "3.10",
      "input_thresh": "-33.16",
      "input_tp": "-8.69",
      "normalization_type": "dynamic",
      "output_i": "-14.05",
      "output_lra": "1.30",
      "output_thresh": "-24.24",
      "output_tp": "-1.50",
      "target_offset": "0.05"
    },
    "pass1_filter": "loudnorm=I=-14.0:TP=-1.5:LRA=11:print_format=json",
    "pass2_filter": "loudnorm=I=-14.0:TP=-1.5:LRA=11:measured_I=-22.87:measured_TP=-8.69:measured_LRA=3.10:measured_thresh=-33.16:offset=0.05:linear=true,aresample=48000",
    "target_i": -14.0,
    "target_lra": 11.0,
    "target_tp": -1.5
  },
  "schema": "render-v1",
  "target_tp": -1.5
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
00:00:17.850 --> 00:00:19.192
fix whatever breaks.

19
00:00:19.193 --> 00:00:20.022
What should we build

20
00:00:20.023 --> 00:00:20.433
next?
# Cut sheet: day 01, v1

Script `script-v1`: Day 1: nothing works yet. Source `rehearsal-session.mp4` (sha256 605be9059812), 215.2 s of footage, cut to 21.90 s.

## Take choice

| line | script | pick | by | why |
|---|---|---|---|---|
| L1 | Nothing works yet. We start anyway. | L1-t2 | model | This take reads the full line cleanly and needs no repairs. t1 opens with an 'Um' that would have to be cut. |
| L2 | Three friends. One company. We do not have a name yet. | L2-t3 | model | t1 and t3 are both complete and clean with equal scores. I chose the later take as the warmer delivery, and t2 is incomp |
| L3 | We are building it in public, one short video every day. | L3-t1 | model | This is the only complete take with no fillers. t3 has an 'Ah' to cut, and t2 drops words. |
| L4 | This screen is our engine checking itself. | L4-t3 | model | t2 and t3 are both clean and score the same. I chose the later take, and t1 has a stumble ('N, N') that can't be cut. |
| L5 | Every line you see is real output from this machine. | L5-t3 | model | t1 and t3 are both clean and score the same. I chose the later take, and t2 repeats 'from this'. |
| L6 | Today the plan is simple. Run every check, then fix whatever breaks. | L6-t3 | model | t1 and t3 are both complete and clean with equal scores. I chose the later take, and t2 breaks off with 'no, sorry'. |
| L7 | What should we build next? | L7-t2 | model | t1 and t2 are both clean and score the same. I chose the later take, and t3 has 'Sorry, one more' after the line. |

Pick notes: model answered

## Cuts

| # | output time | source before | source after | level before | level after | in silence |
|---|---|---|---|---|---|---|
| 1 | 00:02.467 | 00:28.100 | 00:59.700 | -66.7 dB | -67.3 dB | yes |
| 2 | 00:06.500 | 01:03.733 | 01:18.900 | -66.5 dB | -66.4 dB | yes |
| 3 | 00:09.900 | 01:22.300 | 02:06.667 | -66.9 dB | -67.1 dB | yes |
| 4 | 00:12.100 | 02:08.867 | 02:27.433 | -67.1 dB | -67.4 dB | yes |
| 5 | 00:14.900 | 02:30.233 | 03:01.900 | -66.9 dB | -66.7 dB | yes |
| 6 | 00:19.067 | 03:06.067 | 03:16.233 | -67.2 dB | -66.6 dB | yes |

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
| container.bitrate | pass | 8865913 | 8-12 Mbps |
| container.proxy | pass | 1696912 bytes, 480x854 | 4000000 bytes |
| container.watermark | pass | 12 corner reads clean | none |
| cuts.silence | pass | 6/6 in silence | all |
| cuts.word | pass | 0 cuts inside a word | 0 |
| cuts.dead_air | pass | longest 0.07 s | < 0.6 s |
| cuts.end_hold | pass | 1.47 | <= 2.0 s |
| cuts.black | pass | 0 black runs | 0 |
| cuts.freeze | pass | 0 freezes | 0 |
| rhythm.visual | pass | longest still stretch 2.17 s over 68 changes | <= 4.0 s |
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
| captions.contrast | pass | worst 4.74:1 at t=20.428 | >= 4.5:1 |
| captions.no_overlap_frames | pass | 19/19 clean (median text 9722 px) | all |
| captions.font | pass | brand 64 px, tallest one-line text 62 px | >= 56 px |
| captions.ocr | pass | 20/20 chunks read back at 70% or better; 0 with stray text | >= 85% of chunks, 0 with stray text |
| hook.words | pass | 6 | <= 7 |
| hook.visible | pass | {'0.55': 1.0, '1.0': 1.0, '1.5': 1.0} | match >= 0.70 |
| hook.first_word | pass | 0.235 | <= 0.4 s |
| hook.day_label | pass | DAY 061 | DAY 01 | DAY 01 |
| hook.first_frame_content | pass | 10.8 | >= 8 |
| hook.first_frame | pass | p=0.78 | >= 0.5 |
| ending.question | pass | What should we build next? | What should we build next? |
| ending.no_begging | pass | clean | none |
| audio.loudness | pass | -14.0 LUFS | -14 +/- 1 |
| audio.true_peak | pass | -1.4 dBTP | <= -1.0 |
| audio.lra | pass | 1.2 | reported |
| truth.negation | pass | 0 lost | 0 |
| truth.quiet_words | pass | 0 lost, 0 misheard by the transcript only | 0 unresolved |
| truth.removed_words | pass | 62 spoken words examined, 0 problems | 0 |
| rules.publish_scan | pass | 26 files scanned, 0 hits | 0 |
| rules.promise | pass | 0 hits | 0 |
| rules.price | pass | 0 hits | 0 |
| rules.name | pass | 0 hits | 0 |
| rules.other_business | pass | rehearsal: no person, no such name in text or frames | no such name |
| rules.consent | pass | rehearsal footage holds no person | written permission on the ticket |
| rules.staged | pass | a rehearsal is staged by design and is marked not postable; 7/7 script | not postable |
| rules.ai_person | pass | p=0.11 | < 0.5 |
| sensitive.hits | pass | 0 unmasked, 0 masked over 44 frames (44 OCR'd, 8 Jev-checked) | 0 |
| sensitive.file | pass | 6bf6bdad8e7f | 6bf6bdad8e7f |
| sensitive.coverage | pass | 44 of 44 frames OCR'd; at least 41 needed | all frames |
| sensitive.jev | pass | 8 of 8 frames; 8 frames, highest p(secret) 0.31 | ran on all |
| sensitive.excerpts | pass | 0 residual hits over 41 frames (41 OCR'd, 7 Jev) | 0 residual, full coverage |
| sensitive.human_tick | HUMAN | pending: no ledger given | approval in the gate ledger for this exact video |

## Rights

Rights: inputs assets/raw/day-01/rehearsal-session.mp4, assets/raw/day-01/script.json; source internal rehearsal: a terminal replay of real engine output, read by a synthetic voice (macOS text-to-speech); licence internal use only; the synthetic voice and the replay are ours, no third-party material, no person recorded; scope not postable: internal rehearsal, review and QC proof only; AI: synthetic voice (macOS text-to-speech, voices Samantha and Daniel); no generated face or person.

## Shot list for the phone version

- Rehearsal: terminal replay of real engine output; replace with the phone shot list from P3 when a person films.

exec
/bin/zsh -lc "rg -n -i 'P4\\. |founder video|test footage|edit decision|safe.zone| -14|0\\.6 s|re.transcrib|real rehearsal|retakes|silence' 01-plan/SPEC.md && cat ../BRIEF.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
53:| Audio loudness | -14 +/- 1 LUFS | -16 +/- 2 LUFS | **-14 +/- 1 LUFS integrated, true peak -1 dBTP or lower**. | Stricter. IG and TikTok normalise near -14. |
59:| Rehearsal vs real Day 1 | Test footage counts before Day 1 | Whole package marked `internal_rehearsal` | Acceptance-01 uses rehearsal footage and is marked `internal_rehearsal`. The real Day 1 cut is a separate live attestation (L1). | Honest about what a fixture proves. |
105:**Founder video**
107:- A visible change at least every 4 s. No dead air over 0.6 s. No cut inside a word. No repeated take.
108:- Captions are word-timed: median offset 80 ms or less, p95 200 ms or less. Every cue has positive duration and increasing time. Every caption box stays inside the safe zone in every sampled frame. Font 56 px or more at 1080 px wide. Contrast 4.5:1 or more.
129:| Louise (Grok Bot, Notion, Tella, VidIQ) | Weekly routines, hook skills, phone chat. Growth is self-reported. | Same routines on our stack, plus a measured loop: every post joins to its generation spec and its retention numbers. No Notion (git JSONL plus Plane). Silence cuts by local ffmpeg and whisper, not Tella. |
182:| **TypeSafe Jev** | Every yes/no or ranking: idea gates, hype and promise checks, rules 1-9, hook pairs, inbox routing, frame checks (caption in safe zone, secrets on screen, person in an AI clip, cover title legible), approval-evidence check. | Never generation, maths or dates. Gate on yes/no. Rank by pairs. |
225:4. Clamp word ends with `silencedetect`.
226:5. Map takes to script lines; mark retakes (Sonnet).
228:7. Tighten: cut dead air above 0.35 s to 0.15 s margins. Cut points only in silence. Fillers only where both margins hold. `auto-editor` is not used (it cut quiet real words). **A quiet-word check** compares original and post-cut transcripts; every lost content word needs an editor decision. A seeded lost negation must be caught.
232:11. Mix: two-pass `loudnorm` to -14 LUFS, true peak -1 dBTP or lower.
238:QC checks (`qc.json`): container (1080x1920, H.264, yuv420p, constant 30 fps, AAC 48 kHz, duration in pillar range, no watermark); cuts (every cut in silence, no dead air over 0.6 s, `blackdetect` and `freezedetect` empty, no two kept segments with text similarity over 0.8); captions (re-transcribe the render: word error rate 2% or less, offset median 80 ms or less and p95 200 ms or less, no zero-duration cue, last spoken sentence covered, at most two displayed lines, inside safe zone, font 56 px or more, contrast 4.5:1 or more); hook (7 words or fewer, on screen 0.5-1.5 s, first spoken word by 0.4 s, day label present); rhythm (a visual change every 4 s or less); audio (-14 +/- 1 LUFS, true peak -1 dBTP or lower); rules 2 to 8 by Jev and regex; sensitive (zero unmasked hits).
240:Safe zone for 1080x1920 (`05-brand/safe-zones.json`): top 220 px, bottom 420 px, left 60 px, right 140 px. Starting values. F-17 verifies them against real IG and TikTok overlay screenshots from a phone, and the check renders both overlays over a 360x640 preview.
347:| 2 | Day 1 video | `O/day01/final-9x16.mp4` and the review pack files | Real phone footage of a team member, 3 minutes or more with retakes, marked `internal_rehearsal`. Synthetic blank-background TTS fails. |
377:| 3 or more minutes of test phone footage of Script 1, retakes left in | Any consenting team member | 2026-11-21 |
404:- **P0, by Sunday 2026-11-22 18:00 (Gate A, Day 1 can run):** doctor, data, ingest and normalise, transcribe, takes, EDL, `daily-v1` with six blocks (`hook-title`, `day-label`, `word-caption`, `lower-third`, `name-reveal`, `end-question`), QC core, review card, human approval read, hand-off, sensitive scan, scripts for Days 1-8, calendar seed, rules lint, gate negative tests, judge-lite, rehearsal, safe-zone check on a real phone.
487:$ME/05-brand/      brand.json, voice.md, claims.md, lexicon.txt, people.json, safe-zones.json, references/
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
/bin/zsh -lc 'ls -la 07-outputs/acceptance-01/day01 && ls -la 07-outputs/acceptance-01/day01/v2 && rg --files 03-pipelines/cut 03-pipelines/qc' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
total 64
drwxr-xr-x@ 13 zero-suminc.  staff   416 Nov 19 14:46 .
drwxr-xr-x@ 12 zero-suminc.  staff   384 Nov 19 18:25 ..
-rw-r--r--@  1 zero-suminc.  staff     0 Nov 19 06:50 .lock
-rw-------@  1 zero-suminc.  staff  5171 Nov 19 14:46 approval-demo.json
-rw-------@  1 zero-suminc.  staff   386 Nov 19 14:22 change-request-v2.json
-rw-------@  1 zero-suminc.  staff   561 Nov 19 14:44 change-request-v3.json
-rw-r--r--@  1 zero-suminc.  staff  3128 Nov 19 07:20 human-open.json
-rw-------@  1 zero-suminc.  staff  1035 Nov 19 14:46 recovery-test.json
drwxr-xr-x@  4 zero-suminc.  staff   128 Nov 19 14:45 seeded
-rw-------@  1 zero-suminc.  staff  6182 Nov 19 14:46 seeded-tests.json
drwxr-xr-x@ 24 zero-suminc.  staff   768 Nov 19 14:20 v1
drwxr-xr-x@ 24 zero-suminc.  staff   768 Nov 19 14:22 v2
drwxr-xr-x@ 24 zero-suminc.  staff   768 Nov 19 14:44 v3
total 56584
drwxr-xr-x@ 24 zero-suminc.  staff       768 Nov 19 14:22 .
drwxr-xr-x@ 13 zero-suminc.  staff       416 Nov 19 14:46 ..
-rw-------@  1 zero-suminc.  staff      3577 Nov 19 14:21 blocks.json
-rw-------@  1 zero-suminc.  staff       195 Nov 19 14:22 caption-ig.txt
-rw-r--r--@  1 zero-suminc.  staff      4526 Nov 19 14:21 caption-schedule.json
-rw-------@  1 zero-suminc.  staff       109 Nov 19 14:22 caption-tiktok.txt
-rw-------@  1 zero-suminc.  staff      1018 Nov 19 14:22 captions.vtt
-rw-r--r--@  1 zero-suminc.  staff    776962 Nov 19 14:22 cover.png
-rw-------@  1 zero-suminc.  staff      7344 Nov 19 14:22 cut-sheet.md
-rw-------@  1 zero-suminc.  staff     22814 Nov 19 14:20 edl.json
-rw-------@  1 zero-suminc.  staff      2985 Nov 19 14:21 excerpts.json
-rw-r--r--@  1 zero-suminc.  staff  24909902 Nov 19 14:21 final-9x16.mp4
-rw-------@  1 zero-suminc.  staff     23599 Nov 19 14:20 inputs.json
-rw-------@  1 zero-suminc.  staff       438 Nov 19 14:22 judge.json
-rw-------@  1 zero-suminc.  staff      6168 Nov 19 14:22 manifest.json
-rw-r--r--@  1 zero-suminc.  staff    359276 Nov 19 14:21 original-excerpts-360.mp4
-rw-------@  1 zero-suminc.  staff      1752 Nov 19 14:22 post-checklist.md
-rw-r--r--@  1 zero-suminc.  staff    835871 Nov 19 14:22 proof-shot.png
-rw-r--r--@  1 zero-suminc.  staff   1701397 Nov 19 14:22 proxy-480.mp4
-rw-------@  1 zero-suminc.  staff     38584 Nov 19 14:22 qc.json
-rw-------@  1 zero-suminc.  staff      1314 Nov 19 14:21 redactions.json
-rw-------@  1 zero-suminc.  staff      1893 Nov 19 14:21 render.json
-rw-------@  1 zero-suminc.  staff    217939 Nov 19 14:22 review.html
-rw-------@  1 zero-suminc.  staff       575 Nov 19 14:22 rights.json
03-pipelines/qc/tick.py
03-pipelines/qc/cli.py
03-pipelines/qc/__init__.py
03-pipelines/cut/takes.py
03-pipelines/cut/sensitive.py
03-pipelines/cut/seeded.py
03-pipelines/cut/draw_worker.py
03-pipelines/cut/provenance.py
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
03-pipelines/cut/render.py
03-pipelines/cut/tests/test_review_fixes.py
03-pipelines/cut/tests/__init__.py
03-pipelines/cut/tests/test_core.py
03-pipelines/cut/tests/test_provenance.py

exec
/bin/zsh -lc "python3 -B -c 'from pathlib import Path; import json; p=Path(\"07-outputs/acceptance-01/day01\"); print(\"\\n\".join(f\"{s.name}: {list(d) if isinstance(d,dict) else len(d)}\" for s in sorted((p/\"v1\").glob(\"*.json\")) for d in [json.loads(s.read_text())]))'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
blocks.json: ['blocks', 'distinct_blocks', 'duration', 'final_sha256', 'fps', 'schema', 'template']
caption-schedule.json: ['chunks', 'schema']
edl.json: ['cuts', 'duration', 'first_word_s', 'fps', 'last_word_e', 'picked_takes', 'removed', 'schema', 'segments', 'settings', 'words']
excerpts.json: ['cuts', 'intervals', 'scan', 'schema', 'seconds_each_side', 'source_sha256', 'video', 'video_sha256']
inputs.json: ['ai_generated', 'day', 'hook', 'note', 'overrides', 'picked_takes', 'picks', 'question', 'schema', 'script', 'settings', 'source', 'source_changed', 'take_stats', 'total', 'transcript_ref', 'version']
judge.json: ['editor_model', 'jev', 'panel', 'schema', 'status']
manifest.json: ['ai_generated', 'approval_ref', 'content_digest', 'created_at', 'final', 'higgsfield', 'inputs', 'internal_rehearsal', 'judge', 'models', 'outputs', 'pipeline', 'postable', 'postable_why', 'prompt_versions', 'qc', 'rights', 'run_id', 'schema_version', 'tools', 'version']
qc.json: ['caption_arrival_frames', 'caption_frames', 'caption_ocr', 'checked_at', 'checks', 'file', 'final_words', 'loudness', 'method', 'needs_person', 'ocr_unconfirmed', 'passed', 'quiet_words', 'required', 'required_passed', 'rules', 'schema', 'seconds', 'sha256', 'tick', 'warnings']
redactions.json: ['dense_frames', 'duration_s', 'excerpts', 'first_pass', 'fps', 'frames', 'frames_expected', 'hits', 'human_tick', 'human_tick_note', 'human_tick_text', 'jev_expected', 'jev_frames', 'jev_note', 'jev_ok', 'jev_p', 'masked_hits', 'masks', 'ocr_frames', 'pending_masks', 'review', 'schema', 'unmasked_hits', 'video', 'video_sha256']
render.json: ['audio_provenance', 'duration_s', 'final_sha256', 'hyperframes', 'loudness', 'loudnorm', 'schema', 'target_tp']
rights.json: ['ai_disclosure', 'inputs', 'internal_rehearsal', 'licence', 'scope', 'source']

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
/bin/zsh -lc "tail -40 01-plan/RUBRIC.md && sed -n '46,70p;94,120p;217,244p;328,350p' 01-plan/SPEC.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "jq '{method,one:.checks[0],word:.final_words[0],c:.caption_frames[0]}' 07-outputs/acceptance-01/day01/v1/qc.json && command -v ffprobe ffmpeg tesseract whisper-cli" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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

 succeeded in 0ms:
{
  "method": {
    "limits": "contrast uses the 95th-percentile background luminance around the caption box, each sampled frame, at the text's own luminance",
    "offset": "cue start against re-timed word start (same method) plus an independent onset check",
    "transcriber": "whisper-cli large-v3-turbo, lexicon prompt only, one run per utterance, words laid on the 10 ms loudness curve"
  },
  "one": {
    "detail": "",
    "id": "container.size",
    "level": "required",
    "limit": "1080x1920",
    "name": "1080x1920, square pixels",
    "pass": true,
    "rubric": "D1",
    "value": "1080x1920"
  },
  "word": {
    "chunk": 0,
    "e": 0.54,
    "s": 0.235,
    "w": "Nothing"
  },
  "c": {
    "bbox": [
      124,
      1040,
      707,
      1209
    ],
    "bg_lum_p95": 0.0034,
    "contrast": 5.71,
    "contrast_white": 19.66,
    "fg_lum_p5": 0.255,
    "rows": 2,
    "t": 0.794,
    "text_px": 11292,
    "violet_px": 3378
  }
}
/opt/homebrew/bin/ffprobe
/opt/homebrew/bin/ffmpeg
/opt/homebrew/bin/tesseract
/opt/homebrew/bin/whisper-cli

exec
/bin/zsh -lc "jq '{source,source_changed,note,total,transcript_ref,take_stats}' 07-outputs/acceptance-01/day01/v1/inputs.json && jq '{settings,cuts,first_word_s,last_word_e,duration,segments:[.segments[]|del(.words)]}' 07-outputs/acceptance-01/day01/v1/edl.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{
  "source": {
    "duration_s": 215.15,
    "file": "rehearsal-session.mp4",
    "kind": "internal_rehearsal",
    "sha256": "605be905981253f228d36abfad5dc67d6db8f6a6ab5f8e8c38a83f7d78e3dbac"
  },
  "source_changed": null,
  "note": null,
  "total": 66,
  "transcript_ref": {
    "cache": "assets/renders/day-01/_cache/transcript-605be905.json",
    "cache_sha256": "178f5e8321a988c0505c9250badee28b96818976fadf2d24aec088f92ba1fe09",
    "source_sha256": "605be905981253f228d36abfad5dc67d6db8f6a6ab5f8e8c38a83f7d78e3dbac",
    "why_not_stored": "the full transcript names every aside the speaker said and is kept out of the review pack",
    "words": 258
  },
  "take_stats": {
    "chatter_utterances": 7,
    "takes": 20
  }
}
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
      "level_after_db": -66.6,
      "level_before_db": -67.2,
      "out_t": 19.066667,
      "src_after": 196.233333,
      "src_before": 186.066667
    }
  ],
  "first_word_s": 0.237,
  "last_word_e": 20.433,
  "duration": 21.900001,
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
      "audio_until": 197.933333,
      "line": "L7",
      "out_in": 19.066667,
      "out_out": 21.900001,
      "src_in": 196.233333,
      "src_out": 199.066667,
      "take": "L7-t2",
      "zoom": 1.0
    }
  ]
}

exec
/bin/zsh -lc "cat 07-outputs/acceptance-01/day01/human-open.json && cat 07-outputs/acceptance-01/day01/v2/rights.json && cat 07-outputs/acceptance-01/day01/v1/judge.json && jq '{inputs,rights}' 07-outputs/acceptance-01/day01/v1/manifest.json && jq '.blocks[:3]' 07-outputs/acceptance-01/day01/v1/blocks.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{
  "schema": "human-open-v1",
  "day": 1,
  "packs": [
    "v1",
    "v2",
    "v3"
  ],
  "note": "Items only a person can close. The engine builds everything up to each one and never ticks them itself.",
  "items": [
    {
      "id": "D8.reviewer_90s",
      "what": "A person who did not build the pack opens review.html and finds the proof shot, the rights line and the captions in 90 seconds or less; a second person times it.",
      "supply": "Name of the reviewer, the stopwatch time in seconds, pass or fail, and what they could not find.",
      "file": "07-outputs/acceptance-01/day01/v3/review.html",
      "status": "open"
    },
    {
      "id": "D6.human_tick",
      "what": "A person watches the whole final file with sound and confirms nothing private or sensitive shows or is said (sensitive.human_tick). The tick counts only when the approval gate's ledger holds a person's approval of the exact final-9x16.mp4 bytes (qc/tick.py verify_tick); a file in the pack, tick.json or the page checkbox never ticks it.",
      "supply": "The person's approval reply on the Slack review card for the version they chose (recorded by the gate). Masks listed in redactions.json and original-excerpts-360.mp4 are reviewed with it.",
      "file": "07-outputs/acceptance-01/day01/v3/redactions.json",
      "status": "open"
    },
    {
      "id": "HG5.footage",
      "what": "No team phone footage exists. This pack uses the internal rehearsal footage and is marked not postable in rights.json.",
      "supply": "A phone clip of 3 minutes or more with the speaker's written consent (ticket reference). Then: bin/engine cut swap-footage <clip.mp4> --day 01 --script script.json --consent <ticket>",
      "status": "open"
    },
    {
      "id": "D3.safe_zone_phone",
      "what": "Platform safe-zone bands are measured values (adopted_pending_phone_confirmation). A person checks a private Instagram and TikTok draft against them.",
      "supply": "Two phone screenshots of the private drafts; see 05-brand/references/PHONE-CAPTURE-NEEDED.md.",
      "status": "open"
    },
    {
      "id": "approval",
      "what": "A person approves the exact bytes of the version they will post. Nothing here sends or posts.",
      "supply": "An approval recorded through the gate for the chosen version.",
      "status": "open"
    },
    {
      "id": "D4.first_frame_look",
      "what": "Jev judged the first frame (subject p=0.81) and the no-AI-person rule (p=0.11) on the rehearsal screen replay. A person looks at the first frame of the version they ship; with real phone footage this is the face or object check.",
      "supply": "A yes or no from the person who approves the post.",
      "status": "open (Jev answered; a person confirms on real footage)"
    },
    {
      "id": "D3.contrast_margin",
      "what": "Violet caption words measure 4.72:1 at the worst sampled frame against a 4.5:1 limit on the rehearsal footage. Real phone footage can be brighter.",
      "supply": "Run qc on the real-footage pack; the scrim opacity in cut/render.py SCRIM is the control.",
      "status": "watch"
    }
  ]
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
  "inputs": [
    {
      "bytes": 84964612,
      "path": "../../../../assets/raw/day-01/rehearsal-session.mp4",
      "role": "source-footage",
      "sha256": "605be905981253f228d36abfad5dc67d6db8f6a6ab5f8e8c38a83f7d78e3dbac"
    },
    {
      "bytes": 1654,
      "path": "../../../../assets/raw/day-01/script.json",
      "role": "script",
      "sha256": "529406ea27d0c9318135c782163fa4ba0a52c8d4317098404d907e382931ed53"
    }
  ],
  "rights": {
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
}
[
  {
    "block": "day-label",
    "composition": "compositions/day-label.html",
    "composition_sha256": "0a1fc1da215ca6c0e17a76dae67804531e90d73f739b065eb425ff04d1af0a7a",
    "dur_s": 21.9,
    "end_frame": 657,
    "end_s": 21.9,
    "instance": "day-label",
    "start_frame": 0,
    "start_s": 0,
    "template": "06-templates/motion/day-label/block.html",
    "template_sha256": "59aad73e0f44d46f28ff869c5318cf4ece0beef19dc1c5c2bcdd09766cd0168e"
  },
  {
    "block": "hook-title",
    "composition": "compositions/hook-title.html",
    "composition_sha256": "be852038112302fc066bd2bc67c05684b5523ccbea82eff48439f1ab674a1ff3",
    "dur_s": 2.6,
    "end_frame": 78,
    "end_s": 2.6,
    "instance": "hook-title",
    "start_frame": 0,
    "start_s": 0,
    "template": "06-templates/motion/hook-title/block.html",
    "template_sha256": "d4a4b25dd01184374cb3ab9d33f3ec07b53bd64a4909506b015fd0c04545f7a4"
  },
  {
    "block": "word-caption",
    "composition": "compositions/word-caption.html",
    "composition_sha256": "1a5c12126be75766df5cb33a0a8aa47d030b08f7d905c528390a7dfeb99a53a1",
    "dur_s": 20.683,
    "end_frame": 620,
    "end_s": 20.683,
    "instance": "word-caption",
    "start_frame": 0,
    "start_s": 0,
    "template": "06-templates/motion/word-caption/block.html",
    "template_sha256": "aa5ce18507fa43d23145e6edd9f130233d38c196745d8a754264e0fd1963d337"
  }
]

exec
/bin/zsh -lc 'for v in v1 v2; do p="07-outputs/acceptance-01/day01/$v"; ffprobe -v error -show_entries stream=codec_name,profile,width,height,pix_fmt,r_frame_rate,avg_frame_rate,bit_rate,sample_rate,nb_frames:format=duration -of json "$p/final-9x16.mp4"; wc -c "$p/proxy-480.mp4"; done' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{
    "programs": [

    ],
    "stream_groups": [

    ],
    "streams": [
        {
            "codec_name": "h264",
            "profile": "High",
            "width": 1080,
            "height": 1920,
            "pix_fmt": "yuv420p",
            "r_frame_rate": "30/1",
            "avg_frame_rate": "30/1",
            "bit_rate": "8865913",
            "nb_frames": "657"
        },
        {
            "codec_name": "aac",
            "profile": "LC",
            "sample_rate": "48000",
            "r_frame_rate": "0/0",
            "avg_frame_rate": "0/0",
            "bit_rate": "180933",
            "nb_frames": "1028"
        }
    ],
    "format": {
        "duration": "21.900000"
    }
}
 1696912 07-outputs/acceptance-01/day01/v1/proxy-480.mp4
{
    "programs": [

    ],
    "stream_groups": [

    ],
    "streams": [
        {
            "codec_name": "h264",
            "profile": "High",
            "width": 1080,
            "height": 1920,
            "pix_fmt": "yuv420p",
            "r_frame_rate": "30/1",
            "avg_frame_rate": "30/1",
            "bit_rate": "8953097",
            "nb_frames": "654"
        },
        {
            "codec_name": "aac",
            "profile": "LC",
            "sample_rate": "48000",
            "r_frame_rate": "0/0",
            "avg_frame_rate": "0/0",
            "bit_rate": "180539",
            "nb_frames": "1023"
        }
    ],
    "format": {
        "duration": "21.800000"
    }
}
 1701397 07-outputs/acceptance-01/day01/v2/proxy-480.mp4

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
/bin/zsh -lc "rg -n 'dead_air|end_hold|blackdetect|freezedetect|transcrib|hook.visible|ffmpeg|first_frame' 03-pipelines/qc/checks.py 03-pipelines/qc/runner.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "jq -r '(.checks[] | select(.id|startswith(\"captions.\") or startswith(\"hook.\") or startswith(\"ending.\") or startswith(\"cuts.\")) | [.id,.value,.detail] | @tsv)' 07-outputs/acceptance-01/day01/v2/qc.json && jq -r '.hook,.question' 07-outputs/acceptance-01/day01/v1/inputs.json && sed -n '1,90p' 03-pipelines/cut/rehearsal.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/qc/runner.py:27:    words = timing.transcribe_timed(wav, prompt=cm.lexicon_prompt(), workdir=work, min_pause=0.35)
03-pipelines/qc/runner.py:102:           "method": {"transcriber": "whisper-cli large-v3-turbo, lexicon prompt only, one run per utterance, words laid on the 10 ms loudness curve",
03-pipelines/qc/runner.py:128:        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(final), "-frames:v", "1",
03-pipelines/qc/checks.py:2:probed, its audio is re-transcribed by a separate whisper run (lexicon prompt only, no script), its frames are
03-pipelines/qc/checks.py:61:            _run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(final), "-frames:v", "1", "-vf",
03-pipelines/qc/checks.py:112:    argv = ["ffmpeg", "-nostdin", "-hide_banner", "-i", str(final)]
03-pipelines/qc/checks.py:133:    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(final), "-vf", f"fps={fps},scale={w}:{h}:flags=area,format=gray",
03-pipelines/qc/checks.py:151:    out.append(chk("cuts.word", "D2", "no cut inside a spoken word (re-transcribed words)", not inside, f"{len(inside)} cuts inside a word",
03-pipelines/qc/checks.py:157:    out.append(chk("cuts.dead_air", "D2", "no dead air of 0.6 s or more (-50 dB) between the start and the last word", not long_,
03-pipelines/qc/checks.py:160:    out.append(chk("cuts.end_hold", "D2", "end card hold after the last word", tail <= 2.0, round(tail, 2), "<= 2.0 s",
03-pipelines/qc/checks.py:162:    bl = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", _filter_log(final, vf="blackdetect=d=0.1:pic_th=0.998:pix_th=0.04"))
03-pipelines/qc/checks.py:163:    out.append(chk("cuts.black", "D2", "blackdetect empty", not bl, f"{len(bl)} black runs", "0", json.dumps(bl)))
03-pipelines/qc/checks.py:164:    fr = re.findall(r"freeze_start: ([\d.]+)", _filter_log(final, vf="freezedetect=n=-60dB:d=0.6"))
03-pipelines/qc/checks.py:165:    out.append(chk("cuts.freeze", "D2", "freezedetect empty (no frame held 0.6 s or more)", not fr, f"{len(fr)} freezes", "0", json.dumps(fr)))
03-pipelines/qc/checks.py:351:    _run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(final), "-frames:v", "1", "-vf",
03-pipelines/qc/checks.py:426:    _run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1",
03-pipelines/qc/checks.py:461:            _run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(final), "-frames:v", "1", "-vf",
03-pipelines/qc/checks.py:473:    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1", "-vf", "scale=54:96:flags=area,format=gray",
03-pipelines/qc/checks.py:478:def first_frame_checks(final: Path, work: Path, ask=None) -> list[dict]:
03-pipelines/qc/checks.py:482:    out = [chk("hook.first_frame_content", "D4", "first frame is not blank (pixel spread)", sd >= 8.0, round(sd, 1), ">= 8")]
03-pipelines/qc/checks.py:484:    _run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", "0.1", "-i", str(final), "-frames:v", "1", str(png)])
03-pipelines/qc/checks.py:488:        doc = (ask or jev.ask)({"video": "first frame of a vertical social video", "image": "first_frame"},
03-pipelines/qc/checks.py:492:                               {"first_frame": prepared}, step="qc.first_frame")
03-pipelines/qc/checks.py:494:        out.append(chk("hook.first_frame", "D4", "first frame shows a face or a real object (Jev image judgment)", p_sub >= 0.5, f"p={p_sub:.2f}", ">= 0.5"))
03-pipelines/qc/checks.py:498:        out.append(chk("hook.first_frame", "D4", "first frame shows a face or a real object", False, why, "a person looks at the first frame", level="human"))
03-pipelines/qc/checks.py:516:    ts = [v["hook_visible_by_s"] + 0.05, 1.0, v["hook_visible_until_s"]]
03-pipelines/qc/checks.py:519:    out.append(chk("hook.visible", "D4", "hook on screen at 0.5 s and still at 1.5 s (OCR of the frames)", all(s >= 0.7 for s in sc.values()),
03-pipelines/qc/checks.py:527:    out += first_frame_checks(final, work, ask)
03-pipelines/qc/checks.py:550:    """Every caption word (script spelling) must be heard in the final audio. A word is LOST when no re-transcribed word

 exited 5 in 0ms:
cuts.silence	7/7 in silence	
cuts.word	0 cuts inside a word	[]
cuts.dead_air	longest 0.07 s	[]
cuts.end_hold	1.47	the question card holds on screen while the voice stops; it is not dead air in the talk
cuts.black	0 black runs	[]
cuts.freeze	0 freezes	[]
cuts.repeat	max segment text similarity 0.42; lines with more than one take: none	
captions.wer	0.00% (0 of 62 words)	[]
captions.offset	median 7 ms, p95 17 ms over 62 words	same loudness method as the caption timing: see captions.onset for the independent check
captions.onset	median 5 ms, p95 10 ms over 13 onsets	
captions.cues	62 cues, 0 zero-length, 0 out of order	
captions.last_sentence	what should we build next	
captions.vtt	20 blocks, 0 differ	[]
captions.schedule	20 chunks, 62 words	
captions.no_overlap	0 overlaps; latest arrival 200 ms after its first word	[]
captions.late	200 ms	
captions.safe_zone	20/20 frames inside x[120, 780] y[1000, 1248]; 0 with no caption	{"empty": [], "outside": []}
captions.lines	max 2 rows	
captions.contrast	worst 4.71:1 at t=8.18	
captions.no_overlap_frames	19/19 clean (median text 9720 px)	[]
captions.font	brand 64 px, tallest one-line text 62 px	
captions.ocr	20/20 chunks read back at 70% or better; 0 with stray text	[]
hook.words	6	
jq: error (at 07-outputs/acceptance-01/day01/v2/qc.json:1826): object ({"0.55":1.0,"1.0":1.0,"1....}) is not valid in a csv row

exec
/bin/zsh -lc "wc -l 08-audit/acceptance-01/decisions.jsonl && rg -ni -o '.{0,60}(rehearsal|synthetic|phone footage).{0,120}' 08-audit/acceptance-01/decisions.jsonl && true" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
      41 08-audit/acceptance-01/decisions.jsonl
16:d each warm draft. The relationship text in the drafts is a rehearsal fixture, not a fact. Supply the real connection from the contact record in zs-business (ZAB-32).","who":"rel:<ref> and 
23:gine product build`. The film in this folder uses `internal_rehearsal` material (invented business, screen captures of the real build). The pipeline needs no other change.","who":"the team 
23:(phone footage)"}
29:gine product build`. The film in this folder uses `internal_rehearsal` material (invented business, screen captures of the real build). The pipeline needs no other change.","who":"the team 
29:(phone footage)"}
36:utputs/acceptance-01/day01/human-open.json","what":"No team phone footage exists. This pack uses the internal rehearsal footage and is marked not postable in rights.json.","who":"a person"}
39: (subject p=0.81) and the no-AI-person rule (p=0.11) on the rehearsal screen replay. A person looks at the first frame of the version they ship; with real phone footage this is the face or 
40:2:1 at the worst sampled frame against a 4.5:1 limit on the rehearsal footage. Real phone footage can be brighter.","who":"a person"}

exec
/bin/zsh -lc "ffmpeg -hide_banner -nostdin -nostats -i 07-outputs/acceptance-01/day01/v2/final-9x16.mp4 -map 0:a:0 -af 'silencedetect=n=-48dB:d=0.60,loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json' -vn -f null - 2>&1 | rg 'silence_(start|end)|input_(i|tp)'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "ffmpeg -hide_banner -nostdin -nostats -i 07-outputs/acceptance-01/day01/v1/final-9x16.mp4 -map 0:a:0 -af 'silencedetect=n=-48dB:d=0.60,loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json' -vn -f null - 2>&1 | rg 'silence_(start|end)|input_(i|tp)'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 269ms:
[Parsed_silencedetect_0 @ 0x76901ca80] silence_start: 20.660458
[Parsed_silencedetect_0 @ 0x76901ca80] silence_end: 21.8 | silence_duration: 1.139542
	"input_i" : "-14.01",
	"input_tp" : "-1.45",

 succeeded in 271ms:
[Parsed_silencedetect_0 @ 0xbb1040a80] silence_start: 20.758937
[Parsed_silencedetect_0 @ 0xbb1040a80] silence_end: 21.9 | silence_duration: 1.141062
	"input_i" : "-14.01",
	"input_tp" : "-1.43",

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
/bin/zsh -lc "jq -r '.hook,.question' 07-outputs/acceptance-01/day01/v1/inputs.json && sed -n '1,140p' 03-pipelines/cut/rehearsal.py && sed -n '12,96p' 03-pipelines/qc/runner.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
Nothing works *yet*. We start anyway.
What should we build next?
"""Make the Day 1 rehearsal footage: `engine cut rehearsal --day 01`.

Audio  macOS `say` reads the shot list (rehearsal_script.py): retakes, fillers, chatter, long pauses, one quiet
       negation. Pure standard library (WAV maths in `array`).
Video  A terminal replay of REAL engine output. The commands are run now, their output is captured with real
       timing, then drawn by a `uv run --with pillow` child (draw_worker.py) and replayed back to back for the
       length of the session. It is not a screen recording of a window, it is not a person, and the voice is
       synthetic: all three are written into `source.json` and the rights line.
Nothing here is the real thing the pipeline is built for (phone footage of a team member). `engine cut
swap-footage <clip>` puts that in with one command.
"""
from __future__ import annotations

import array
import json
import os
import random
import re
import subprocess
import sys
import time
from pathlib import Path

from _lib import envsafe
from _lib.hashing import sha256_file
from _lib.paths import engine_root

from . import common as cm
from . import rehearsal_script as rs

CAPTURE_COMMANDS = [
    ["bin/engine", "pipelines", "list"],
    ["bin/engine", "pipelines", "lint"],
    ["bin/engine", "scan", "secrets"],
    ["bin/engine", "doctor"],
    ["git", "log", "--oneline", "-n", "6"],
    ["bin/engine", "assets", "verify"],
    ["bin/engine", "models", "audit"],
    ["bin/engine", "budget", "show"],
]
MIN_SECONDS = 180.0


def sanitise(line: str, root: Path) -> str:
    line = line.replace(str(root), "~/marketing-engine").replace(str(Path.home()), "~")
    line = re.sub(r"/Users/[^/\s]+", "~", line)
    line = re.sub(r"zero-suminc\.?", "user", line)
    return line.rstrip("\n")


def capture_terminal(root: Path) -> list[dict]:
    """Run the real commands and record every output line with its arrival time (s since the command started)."""
    runs = []
    env = envsafe.tool_env()
    env["PYTHONUNBUFFERED"] = "1"
    for argv in CAPTURE_COMMANDS:
        t0 = time.monotonic()
        p = subprocess.Popen(argv, cwd=root, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1)
        lines = []
        for raw in p.stdout:
            lines.append({"t": round(time.monotonic() - t0, 3), "text": sanitise(raw, root)})
        rc = p.wait()
        runs.append({"cmd": "$ " + " ".join(argv).replace("bin/engine", "engine"), "exit": rc,
                     "wall_s": round(time.monotonic() - t0, 3), "lines": lines})
    return runs


def say_piece(part: dict, out_wav: Path, tmp: Path) -> array.array:
    aiff = tmp / (out_wav.stem + ".aiff")
    text = f"[[pbas {part['pbas']}]][[pmod {part['pmod']}]] {part['text']}"
    r = subprocess.run(["say", "-v", part["voice"], "-r", str(part["rate"]), "-o", str(aiff), text], capture_output=True, text=True,
                       env=envsafe.tool_env())
    if r.returncode != 0 or not aiff.exists():
        raise cm.CutError(f"say failed for {part['text'][:30]!r}: {r.stderr[-200:]}")
    wav16 = tmp / (out_wav.stem + ".raw.wav")
    cm.ffmpeg(["-i", str(aiff), "-ac", "1", "-ar", str(cm.SR), "-c:a", "pcm_s16le", str(wav16)])
    a, _ = cm.read_wav(wav16)
    # trim the TTS lead-in and tail so part boundaries are the speaker's, not the engine's
    thr = 300
    lo = next((i for i, x in enumerate(a) if abs(x) > thr), 0)
    hi = len(a) - next((i for i, x in enumerate(reversed(a)) if abs(x) > thr), 0)
    a = a[max(0, lo - int(0.02 * cm.SR)):min(len(a), hi + int(0.04 * cm.SR))]
    cur = cm.rms_db(a)
    return cm.gain(a, part["db"] - cur)


def noise(seconds: float, rng: random.Random, db: float = -62.0) -> array.array:
    n = int(seconds * cm.SR)
    amp = 32768.0 * 10 ** (db / 20.0)
    return array.array("h", (int(rng.gauss(0, amp)) for _ in range(n)))


def build_audio(out_wav: Path, tmp: Path) -> dict:
    rng = random.Random(1123)
    track = array.array("h")
    timeline = []

    def now() -> float:
        return len(track) / cm.SR

    track.extend(noise(1.2, rng))
    for shot in rs.SHOTS:
        start = now()
        for i, part in enumerate(shot["parts"]):
            a = say_piece(part, tmp / f"{shot['id']}-{i}.wav", tmp)
            track.extend(a)
            if i < len(shot["parts"]) - 1:
                track.extend(noise(part["gap"], rng))
        end = now()
        timeline.append({"id": shot["id"], "kind": shot["kind"], "line": shot["line"], "start": round(start, 3), "end": round(end, 3),
                         "flaw": shot["flaw"], "text": " ".join(p["text"] for p in shot["parts"])})
        track.extend(noise(shot["pause_after"], rng))
    cm.write_wav(out_wav, track)
    return {"duration_s": round(now(), 3), "timeline": timeline}


def build_video(captures: list[dict], duration: float, out_mp4: Path, tmp: Path) -> None:
    spec = tmp / "terminal-spec.json"
    spec.write_text(json.dumps({"runs": captures, "duration": duration, "out_dir": str(tmp / "frames"),
                                "list": str(tmp / "frames.txt")}), encoding="utf-8")
    worker = Path(__file__).with_name("draw_worker.py")
    r = subprocess.run(["uv", "run", "--no-project", "--python", "3.12", "--quiet", "--with", "pillow", "python", str(worker), str(spec)],
                       capture_output=True, text=True, env=envsafe.tool_env())
    if r.returncode != 0:
        raise cm.CutError("terminal drawing failed: " + (r.stderr or r.stdout)[-500:])
    cm.ffmpeg(["-f", "concat", "-safe", "0", "-i", str(tmp / "frames.txt"), "-vf", "fps=30,format=yuv420p", "-r", "30", "-an",
               "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-g", "30", "-t", f"{duration:.3f}", "-movflags", "+faststart",
               str(out_mp4)], timeout=1800)


def make(day: int, root: Path | None = None) -> dict:
    root = root or engine_root()
    d = cm.raw_dir(day, root)
    d.mkdir(parents=True, exist_ok=True)
    tmp = d / "_tmp"
    tmp.mkdir(exist_ok=True)
    if shutil_which("say") is None:
        raise cm.CutError("macOS `say` is not available")
    audio = d / "rehearsal-audio.wav"
    a = build_audio(audio, tmp)

from _lib import atomic, envsafe
from _lib.paths import engine_root
from cut import common as cm
from cut import edl as edlmod
from cut import timing
from cut import render as rnd

from . import checks as ck


def final_transcript(final: Path, work: Path) -> tuple[list[dict], list[float]]:
    """Independent re-transcription of the shipped audio (lexicon prompt only, no script) and its 10 ms loudness curve."""
    work.mkdir(parents=True, exist_ok=True)
    wav = cm.to_wav16(final, work / "final16.wav")
    words = timing.transcribe_timed(wav, prompt=cm.lexicon_prompt(), workdir=work, min_pause=0.35)
    samples, sr = cm.read_wav(wav)
    return words, timing.loudness(samples, sr)


def qc_pack(pack: Path, work: Path, *, root: Path | None = None, hyp: list[dict] | None = None, loud: list[float] | None = None,
            final_name: str = "final-9x16.mp4", write: bool = True, decisions: list[dict] | None = None, store=None,
            rehearsal_ledger: bool = True, ask=None) -> dict:
    """Every check on a pack folder. `store` is a gate ledger (`_lib.data.Store`): only a person's approval recorded there for the exact
    bytes of the final video turns the privacy tick on. Without it the tick stays a human item. Nothing in the pack can set it."""
    root = root or engine_root()
    t0 = time.monotonic()
    work.mkdir(parents=True, exist_ok=True)
    final = pack / final_name
    proxy = pack / "proxy-480.mp4"
    edl = json.loads((pack / "edl.json").read_text())
    inputs = json.loads((pack / "inputs.json").read_text())
    rights = json.loads((pack / "rights.json").read_text())
    red = json.loads((pack / "redactions.json").read_text())
    sched_p, vtt_p = pack / "caption-schedule.json", pack / "captions.vtt"
    schedule = json.loads(sched_p.read_text()) if sched_p.exists() else None
    vtt_text = vtt_p.read_text() if vtt_p.exists() else None
    brand = json.loads((root / "05-brand" / "brand.json").read_text())
    zones = json.loads((root / "05-brand" / "safe-zones.json").read_text())
    script = inputs["script"]
    cues = edlmod.caption_cues(edl)
    if hyp is None or loud is None:
        hyp, loud = final_transcript(final, work)
    dur = cm.duration(final)
    sha = cm_hash(final)
    checks: list[dict] = []
    checks += ck.container(final, proxy if proxy.exists() else None, work=work)
    checks += ck.cuts(final, edl, hyp, dur)
    cap, cap_extra = ck.captions(final, cues, hyp, loud, brand=brand, zones=zones, work=work, script_lines=script["lines"], edl=edl,
                                 schedule=schedule, vtt_text=vtt_text)
    checks += cap
    ending_line = next(l for l in script["lines"] if l["id"] == script["ending"]["line"])
    checks += ck.hook_and_ending(final, hook=inputs["hook"], day=inputs["day"], question=ending_line["text"],
                                 first_word_s=hyp[0]["s"] if hyp else 9.9, last_word_e=edl["last_word_e"], dur=dur, work=work, brand=brand,
                                 spoken=" ".join(h["w"] for h in hyp), ask=ask)
    ai_person = next(c for c in checks if c["id"] == "rules.ai_person")
    checks = [c for c in checks if c["id"] != "rules.ai_person"]
    meas = rnd.measure_loudness(final)
    checks += ck.audio(meas)
    tchecks, quiet = ck.truth(cues, hyp, loud, decisions=decisions, edl=edl, takes=inputs.get("picked_takes"))
    checks += tchecks
    texts = [("hook", inputs["hook"]), ("question", ending_line["text"]), ("title", script["title"])]
    texts += [(f"line {l['id']}", l["text"]) for l in script["lines"]] + [("caption", " ".join(c["w"] for c in cues))]
    sys.path.insert(0, str(root / "06-templates" / "motion" / "_tools"))
    import hg7
    pol = hg7.load_policy(str(root / "05-brand" / "brand.json"), str(root / "05-brand" / "claims.md"))
    frame_f, n_ocr, _ = hg7.ocr_gate(final, pol, every_s=1.0, workdir=work / "hg7")
    shutil.rmtree(work / "hg7", ignore_errors=True)
    frame_f, unconfirmed = confirm_banned_frames(final, frame_f, pol, hg7, work)
    rehearsal = bool(rights.get("internal_rehearsal"))
    src = inputs.get("source", {})
    consent = None if rehearsal else (rights.get("licence") or "")
    postable = (not rehearsal) and "NOT recorded" not in str(rights.get("licence", "")) and "consent recorded" in str(rights.get("licence", ""))
    rchecks, table = ck.rules(texts, brand_path=root / "05-brand" / "brand.json", claims_path=root / "05-brand" / "claims.md",
                              frame_findings=frame_f, frames_checked=n_ocr, sensitive=red, rights=rights,
                              ai_generated=bool(inputs.get("ai_generated")), rehearsal=rehearsal, postable=postable, consent=consent,
                              script=script, code_root=Path(__file__).resolve().parents[1], ai_person=ai_person)
    checks += rchecks
    checks.append(ai_person)
    tick = None
    if store is not None:
        from gate import identity
        from .tick import verify_tick
        tick = verify_tick(final, store, identity.load(root), rehearsal=rehearsal_ledger)
    checks += ck.sensitive(red, video_sha=sha, duration=dur, tick=tick)

exec
/bin/zsh -lc "sed -n '140,177p;478,529p' 03-pipelines/qc/checks.py && rg -n 'rehearsal|voice|macOS|replay' 03-pipelines/cut/rehearsal.py && jq -r '.checks[] | select(.id==\"hook.first_frame\" or .id==\"hook.visible\" or .id==\"hook.day_label\")|(.id+\" \"+(.value|tostring))' 07-outputs/acceptance-01/day01/v2/qc.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
def first_frame_checks(final: Path, work: Path, ask=None) -> list[dict]:
    """D4: the first frame shows a face or a real object, not an empty card. The pixel check proves it is not blank; Jev judges what it shows.
    When Jev cannot be reached the judgment goes to a person (level human): it is never a silent pass."""
    sd = frame_stdev(final, 0.1)
    out = [chk("hook.first_frame_content", "D4", "first frame is not blank (pixel spread)", sd >= 8.0, round(sd, 1), ">= 8")]
    png = work / "first-frame.png"
    _run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", "0.1", "-i", str(final), "-frames:v", "1", str(png)])
    try:
        from cut import jev
        prepared = jev.prep_image(png, work / "first-frame-jev.png")
        doc = (ask or jev.ask)({"video": "first frame of a vertical social video", "image": "first_frame"},
                               {"subject": jev.yes_no("Does this picture show a real subject: a human face, a person, a physical object or a real screen recording "
                                                      "of software working? Answer no when it is only text or shapes on a flat background."),
                                "ai_person": jev.yes_no("Does this picture show a person or face that looks AI-generated, or an avatar or cartoon presenter?")},
                               {"first_frame": prepared}, step="qc.first_frame")
        p_sub, p_ai = jev.probability(doc, "subject"), jev.probability(doc, "ai_person")
        out.append(chk("hook.first_frame", "D4", "first frame shows a face or a real object (Jev image judgment)", p_sub >= 0.5, f"p={p_sub:.2f}", ">= 0.5"))
        out.append(chk("rules.ai_person", "D6", "rule 7: no AI avatar or AI-generated person on screen (Jev image judgment)", p_ai < 0.5, f"p={p_ai:.2f}", "< 0.5"))
    except Exception as exc:  # noqa: BLE001 - Jev down: hand it to a person instead of passing
        why = f"Jev unavailable ({type(exc).__name__}: {str(exc)[:80]})"
        out.append(chk("hook.first_frame", "D4", "first frame shows a face or a real object", False, why, "a person looks at the first frame", level="human"))
        out.append(chk("rules.ai_person", "D6", "rule 7: no AI avatar or AI-generated person on screen", False, why, "a person looks at the cut", level="human"))
    return out


def no_begging_check(parts: dict[str, str]) -> dict:
    hits = {k: m.group(0) for k, t in parts.items() if (m := BEGGING.search(t))}
    return chk("ending.no_begging", "D4", "no follow, subscribe or like request in the speech, the hook, the question or the last frame", not hits,
               json.dumps(hits) if hits else "clean", "none")


def hook_and_ending(final: Path, *, hook: str, day: int, question: str, first_word_s: float, last_word_e: float, dur: float,
                    work: Path, brand: dict, spoken: str = "", ask=None) -> list[dict]:
    v = brand["video"]
    out = []
    hook_clean = hook.replace("*", "")
    n = len(hook_clean.split())
    out.append(chk("hook.words", "D4", "on-screen hook of 7 words or fewer", n <= 7, n, "<= 7"))
    ts = [v["hook_visible_by_s"] + 0.05, 1.0, v["hook_visible_until_s"]]
    reads = {t: ocr_frame(final, t, (60, 420, 1020, 1060), work) for t in ts}
    sc = {t: _fuzzy(reads[t], hook_clean) for t in ts}
    out.append(chk("hook.visible", "D4", "hook on screen at 0.5 s and still at 1.5 s (OCR of the frames)", all(s >= 0.7 for s in sc.values()),
                   {str(k): round(s, 2) for k, s in sc.items()}, "match >= 0.70", json.dumps(reads)[:300]))
    out.append(chk("hook.first_word", "D4", "first spoken word by 0.4 s", first_word_s <= 0.4, round(first_word_s, 3), "<= 0.4 s"))
    reads_lab, strict, loose = read_day_label(final, day, work)
    out.append(chk("hook.day_label", "D4", "day label reads exactly DAY %02d (OCR, digits only)" % day, strict, " | ".join(reads_lab[:4]), f"DAY {day:02d}"))
    if not strict:
        out.append(chk("hook.day_label_loose", "D4", "the strict day-label read failed: look at the frame", False,
                       "a loose read finds the label" if loose else "no read finds the label", f"DAY {day:02d}", level="warn"))
    out += first_frame_checks(final, work, ask)
    end = ocr_frame(final, max(0.0, dur - 0.15), (60, 380, 1020, 1000), work)
    out.append(chk("ending.question", "D4", "the video ends on a real question (OCR of the last frame)", _fuzzy(end, question) >= 0.7 and question.endswith("?"),
1:"""Make the Day 1 rehearsal footage: `engine cut rehearsal --day 01`.
3:Audio  macOS `say` reads the shot list (rehearsal_script.py): retakes, fillers, chatter, long pauses, one quiet
5:Video  A terminal replay of REAL engine output. The commands are run now, their output is captured with real
6:       timing, then drawn by a `uv run --with pillow` child (draw_worker.py) and replayed back to back for the
7:       length of the session. It is not a screen recording of a window, it is not a person, and the voice is
29:from . import rehearsal_script as rs
71:    r = subprocess.run(["say", "-v", part["voice"], "-r", str(part["rate"]), "-o", str(aiff), text], capture_output=True, text=True,
138:        raise cm.CutError("macOS `say` is not available")
139:    audio = d / "rehearsal-audio.wav"
142:        raise cm.CutError(f"rehearsal is {a['duration_s']} s; the floor is {MIN_SECONDS:.0f} s")
146:    session = d / "rehearsal-session.mp4"
154:        "schema": "raw-source-v1", "day": day, "kind": "internal_rehearsal", "file": session.name,
156:        "visual": "terminal replay: real output of 8 engine and git commands, captured with real timing, drawn with Pillow and paced to at most 10 lines per second. Not a screen recording of a window. No person on screen.",
157:        "audio": "synthetic voice (macOS say, voices Samantha and Daniel) reading rehearsal_script.py: retakes, fillers, chatter, pauses and one quiet negation. Not a person. Internal only.",
161:        # where the voice comes from: the master the `say` tool wrote. cut.provenance measures the source audio against it
162:        "audio_master": {"file": audio.name, "sha256": sha256_file(audio), "generator": "macOS say",
163:                         "voices": sorted({p["voice"] for shot in rs.SHOTS for p in shot["parts"]})},
hook.visible {"0.55":1.0,"1.0":1.0,"1.5":1.0}
hook.day_label DAY 01
hook.first_frame p=0.79

exec
/bin/zsh -lc "ffmpeg -v error -nostdin -i 07-outputs/acceptance-01/day01/v1/final-9x16.mp4 -vf 'select=eq(n\\,0)+eq(n\\,15)+eq(n\\,45),scale=300:-2,tile=3x1' -frames:v 1 -c:v mjpeg -f image2pipe - | base64" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
/9j/4AAQSkZJRgABAgADIQMgAAD//gAPTGF2YzYzLjEuMTAyAP/bAEMACAwMDgwOEBAQEBAQExITFBQUExMTExQUFBUVFRkZGRUVFRQUFRUYGBkZGxwbGhoZGhwcHh4eJCQiIioqKzMzPv/EAKUAAQADAQEBAQAAAAAAAAAAAAABAgMEBQYHAQEBAQEBAQAAAAAAAAAAAAAAAQIDBAUQAAICAQMBBgMFBQUFBgUDBQEAAhEDIRIEMUFRBRNhInGBkTKhBkIUscFS0WLwI5JyFfHhgjMkU7JzNEMWdKK0JYNjZJM1o1SkRBEBAQACAQQABQQCAwEAAAAAAAERAhIhMQNBImFRcTKRgfCx0fHhocFC/8AAEQgCFgOEAwEiAAIRAAMRAP/aAAwDAQACEQMRAD8A/CEkkE9U4wEdP9raEYHGbrd7q63oAR2139erO7VmHGn0Z44iUwIXX2RqL93X7Ruh8Hzmsie/HDGcRMutnXtGor66/wBgsuOAkdo6QJNVVg6HU9K+fahwJ7RCNY9wEb17aIrQE66n06BqcY8w9Nnmbevr9artQ5E9GaMYyFCtOn17LNfV50CeqGMSiCbFzAJ9GdkNsq3E7YyGo0vremtIcie2WLHE9ZVtkb01rpXxYGKEttE611rod2nx0+9DjT2SxiPmAa1tIPbR6/TtcICJ3Xekb0rXUaIZJ7xjxgRNk3En0+yTXxBYOGFH3G707h0rd9eqHCntnihAnU1tutLvdtr9/RgYYnZqdQSe/Qdgr+docaeqcBGMwKO2dX21q8qBJIEkgSSBJIEkgSSBJIEn0uJDHPdvonsB7u9luG9Nee0nSZ+rzU9RjDz9o1juA+V66vQYQ2yMY3pGqBP8V6bgR0HVrNmLY81PRkiI1Q0oVL+LQX6dWmMAziJdCRaRkn1vLxe7TsFjuO06jXTUfueSGO5RG27iJG+7tI2m/h2ocieswBhpHad1a/msn17NL0YjjqOTdH7Nix13fI1Q7ShypNoiyBqdexCqeyWKI32SCDOhpVRr9t6OnlYzI/aAqJHaTfUjToEPPT0iEPbZOsZSPTs3afOnSWGIjOW77PT16aH11Q4k7ZQBLQUCAR3dB0+brHHAmIJNmO7s6/wjqhyJ7/KxmhZGvU1031qO+l5ESZayFDt76J106addEOBPXHHAyjG5axB+ZF10NfFHEI4996g9OoOpCHInXKNs5AChZr4djkgSSBJIEkgSSBJIEkgSSBJ9jPiwxxXGr0o39pzbh010u02vT4Xjp7McIHGbrdcq63pGxXZ173WeOIlICPQXEajcbHbuN0LOlOnN5yZPXuezFCBxzMuuvy9tg/XT1Q4k+jlxQEgI30n07QBYOp6d57a0aQxxIhujW46EXqKPXWtTQFUhwp6J4yDIjoNt9lbh0okn49VliI7KG0kajXrfcSf96HOk7whuhI0dNuvZ11QwT3eVAEj3S9s66XcZV/vY8mFY/cfdVmtNRrXqPihxJ6hjhKNgkHWrrs29fq6nEIy2/auEiL6gi+nTu7kOBOmOIlIAmremGOBiJXLr07tRpKh2ocSe/wAnGbNyruGp6yF6XoK+/q18iNQJl9rr/h3adPghxJ6hjEo7gT9oDWh1IHXoXQ4hEyiPdePcL6g38v2IcKSQJJAkkCSQJJAkkCSQJJAmtq0LJratCya2rQsmtq0LJratCya2rQsmtq0LJratCzeUpS6kn4uVq0LJratCya2rQsmtq0LJratCya2rQsmtq0LJratCya2rQsmtq0LJratCya2rQsmtq0LJratCya2rQsmtq0LJratCya2rQsmtq0NYzlHoSPg0a2rQsmtq0LJratCya2rQsmtq0LJratCya2rQsmtq0LJratCya2rQsmtq0LJratCya2rQsmtq0LJratCya2rQsmtq0LJratCya2rQ1M5EUSSGjW1aFk1tWhZNbVoWTW1aFk1tWhZNbVoWTW1aFk1tWhZNbVoWTW1aFk1tWgTCSpTDriiJTjE3RIGnr9UMmW4gZbq/KLPwc0JT0HDMVoLJAoEEgnUX3WHKUDCro30INgoUYejFiOUjoAZCNkjt7u8tfLlt3Vpqeouh211pDJO0sUoda611GhOovuZOKW4xHYATqKqhrd1SGCemGCUpUaj7hHqO3u79NXlQMvVPBKMqHu920ai7IvXuaeTK69vTddjbQ0u/ihgneOIyEzuj7f6hrrXf97zoSw2jEzIiOp6Ovkyv8tVuuxtq66/HRDFMyiYkg9Q7nCdgkCDcdxFi+pHTuQ506GG0QJ6S10o9vZr1+LsMUfO8sk1dA6fehyMukccp6genUCz3C+pdBhO0yNCo7gLF9a6daQ506Y475xjdWaZ8qd1VaWbIFD1vp80MmHbyp3Va7tvz/t2uKEphISmEgZYSEsJISmEgSdjEeXGQuzIg92gB0+qGSbSgYVYqwCPgejaEDO6rTqSQAL+KGadxhmb0GhIqxZMeoA7acOqRDL0nBIAdCTIxoEGqAJs+na08mdnpoAb3CqOgN3XVDBl18s1O/wAnUad9d918F5c9u6u7tF69DXWihinoniOOIJIsyMaBBqgO7t1Yhj3iWoG2utAamupQxTv5MzenQkVYsmPUAdtNDAgAmtegsXR7a7krNO2TGcZAJBsA6EHqL7D/ALXBCWHaOKUhYqte0WaFmh8EcchHdpVA9RdHoSOtFIyTpjh5ktvTQ/cCW4xSMxE1qL0I1HprRQ507RiJQmbNxo+lE0jAbIyF2SQR6iun1QxZd/JnYFDW+0aVqb10odba5IeXtF3cRL6oZJ2GMyhuHeQe4AAG7+bHlTq6007RdHoa616oZMOhhKN2KomPzDmlSmEhKYSBlhIGWEhKYSBlvACU4g3RIGnXVnZImQiL22T8B2pGaYdjimADXWu6/d00669iVkw6zhKH2h19QenXp2hQxyydPTtA6/Ht9EjNOxxSuVCxEkX311ofyYOOYjuI007R0PQ11ooYsupxyBjGrJF9n7idGRimTVdK7RWvTW617EME6TjslKPWiR9HSWGUYiXUERPZpfp1+aGCdjhyAgVqTXUde49xHqzHDKUjEbdAT9oV0vraGCRFGmEJTscOQEDbqTXUde493zaSgYde3Uaggj0I0Qow9EcMpx3R1922tB2XpZ1Po57Ds3dl12evXWx9EM07ShGOw2SJC+mo1IPb6MyxETMI+6u3ppV2daH1QwT0wwTnLbVe4A3Xb89dNdHnOiEMu0sUonTX7PzJAND6tTjmOo7L7Og69O5DJNiDHrpoD8i1QJJCWEkCSQlMJAkko645CE4yN0CDp6OwhujiiAAZGVn5/sbwwiR9p3boSMb9uo79UOeJgBPcLJHt9DfX6OLaQ2ki7rTpTVDr88iRlQ1lGX+EEV87cZzEhEAbRG6F31N9W0624zQFxN121IhrCG8mzQAJJ66D0SNMeXZVx3VISGtasnMTDb7tARpKhRPaK16t4YoTH2jrMRBrvHaL01cBEeXKXaJAfW/X07kLSy7t1j7UoyOvcCKdfPAkSIyjcRE1LXSqINadGuwT8oACO4G+vYTr9ApYgRDy/dcSSen5iOhKFhno2YmVSEhcjd1WprV4nshx5Suzt1rv169/Rr5XtvdrtMqrsEqOtoT553E0NZCX0BFfO2PNAMaBAiCABIg6m73V+5pPEYAm+0Aeti7+lfVwSunzQZTJjpPqAarW9NGlw8sCvduJJ/prQfVxSGkJbJCXWi6jLQETGxt2nWr926/TV5khpOW+Rl0vs7q0Dt5vtA26iBhuvsJvp3vKkN5zjKMYiJG29d19dTpQbHL/AHgyCNEUTroSP2PMkOyObaDECYF2Ns6PTtNatfO9pG3Xbs3X2XfTveVIaY5bJxl1o29AzkEk3ZjUiDRNHQ3XXv73jSHbHLQyGzctIg2SD03X6Cw8SezyPZu3a1dV6X1vuQ409vka0JXUjGWnQgEmtdRoe5nyBLbtOmzcTWv2iOl/vQ4U9ewR82JAJiLEgT3j5dryIE9oxQGQQJs2RLSgNOw3rXwaxxx34xusToix61RAPeO9DkSSBJ3wgHJEEWNdPkUMHYyHlxiLsSJPdqANPo3hi3gGwDInaK61r8u4dW08W2EJ9BKI+ctb+CRjkMCRsFARAPqa1P1YjKoyH8Vfcbc3owgGdEAgiXX4Eoa/qNb267pSjr03d/f6dHjB2kEdmv0YejywBG5ayo7a7Ce++qG36gAgxjWsifd/GKNGtPRyll3bh7jYiPdKzob7g2y4oxOkvbvlHp0r9ujYQiM0oEAj3d+lAmxr+1CvmxJyExJ330lVCwf4T3MnOTED3AgRH2vb7entr072MWKMtpkftbqHftHf2OXlZKB2mjX3oWyZBMUI7fcZdb1lTnGVRkP4q+429R4xiQDIfmvQ6bRfzHq5HD/Cd2kZDSiRI19xQ0/Ua3t13SlHXpu7+/7nLzP7vZR7NSbqv4RWl/FylHbIi7o1bRK6DOM5Q3Cq2iWt2BQ0Hw9XKZBkTEULNDuDRJHRDLt26fZMj/iADJy3GtupiIk32Rrs79A8yStcc9krq+or4inYZYicTtNQFRG79prXq8iQ3jOMdw2nbIVV6ijfWv3IZKiBWoluib7dOo7ejgkO6XIuV+4/asGVj3CjWmn3vPkmJ1Q2gREet9HFIdMM22GyriSTId9gfsqwW0sxlAR93QR+17aHpX73kSR1Zp7zEAg0NSO2XadXldccN5q60Jvr0eiWARu5+0dTXbuMaq/QocSe+OACVTPbMAC9do7+z0cjgkIbyewSr0Pr3+iHKnfKANtCrgDWvX5tYQ3biTQiLJq+prQIZJ7I4oyiKlqZTA067QD36OO0eWJf1Ueumn0QxSSUSerZujjAA3TkReveAPRIxxkCcSboEHTXp9HSJheQyvUS213k6W6RwbiADvBjOqse6I6avNKO0kWDXd3oUevz6JIH/Z//ANv+byO8gPLgQKJ3A9dapBOcZARiCACZamzZr0GmjOOYiCJAkXGWhrWN+h01c4R3mhQ6mz2ACyXeOKEhL3jQxo0a919lWhp+o0P2o6zI21+Y3rY/Y4nLYIrrGEf8Nftpr5dDJdXDs1/iq+lFnYDDHtGspGPXr0r4dUNRmjExMRL2xMNSOhvUaddWDmBsS3SB29SAbiT3Cq1LEsNRG07yZSHtB/KB2U1jgySJ0Ma7xLt9ACUMpy3zlLpZJr4u3m+n5Ix/wkG/uZ8iXQkA3KIGupiLLl5Zq9K2iV/E1Xx/khscwvQSj7zM+7Wz3GtA180eZu26bTE9ATYIJ0FX8nlSG48vbO7vTZ9dSa06OCSHb5/uJ29ZmXXsIIr7+rhOQltABAiKFmz1vXo4pDqx5YwABiSRPeNa1A6HRqJx2SiRK5EG7FWL7K9XnSVtKQlCIo3GxfZRJPTv1dxnAkZVIbo1KiOytY2PToXiSHcM43XISlUhIagHQVR0qvg8R1YSHd+osxO37Bjt+AABHz6+jIyCWSNyO0Xe+uh6gbR2h4EkaTlvkZd5/wBgc3ox4t4J3CNX1vsFnp6NjgIuyL91DXUQuz3dhpDlT2eR7Trc7gKHZuRwnHKG8WJGtLH7QChxpvIVIjuJH3txD27jIRu66m6+CGKeqeIRFg9IwJGtjcPp1c8kdu2qNxBsXr9QEMUklEkht5hAgBoYGwe3XX4I5ZHuGhjQAAo9dA4vRgNZYf5gPkSkZSkZmz1aPoYcY3AmJkfMEa7u2yKcCIiG4gkmUh1oCq/mhlKW4RFAbRXb332sRkYGx8O/TuIe84cYnGG4k7og9dQep+yAPTUvJkEahKII3A6XfQ0hHmSHSh7hLQCrCGQiJjUaPX2i/q74ccZ1YlK5iOhraK6o48YxgmXuMSR17CRX2a7NTaHOMkgIgflNg0LHz7vRiczOrrTQUAAO3sdsu2se2JjcQbu71Pp1aYo7ibFgCzqR+wEpVYzMRVRI60RevevMl/8AKY/Im22aAx5JRHZX3i2xiBjidpJkCbvSNGq/nfekZSnKQiCbERQc3u2+acAOm4EE13SP30vLgTcdQI3IEy01rrss/IJXCn0vJhGe0iRvIIDWqBjfd1DkceMYwTL3GO4de+qrbXztDiT6GWEYQkBEisgFn83tOrz4oRnuMjpEX266gdgJ+5DnT6EceMn80gZiAN1Vi76dhcfLHl79aqv+O+nwrVDlT1mIIw6EbtD/AIq7m22F5KiTsB0vWXuAvp+xDiT6XkwEqIkbybBr0uIPdqRbXyobOhvbd3pe3d0pDz0+kcOITELJ91HrqK66xAH3tYRhuh7SROEjV9o3Du9EPPdvNnVX2V8qr9jkevSvRhDoOaZIN9DfQanpZ79O9edLt2kVtqhVXdV8XnSRqJmJJFa6EUKrupySSt/NnYOljtoX0rU9rEckomJFe0ULANa3+1xSFibN6fIUGqSB0hLZISq67HNJG8csoihQGtaWY31onUaNfMlVdlCNeg6fP1cnr+1jx/5zG66Co9UOR0hPYboHQjX1FPcccTsjtlEHLKJvqfsjucYwxy3HWIjXWXWz1sRNfRDjdfMlQGhroaFjW6t6hixnTU3KYB6fZiCDVPFEbiB0sgfVDQ5JHrR9xlqNLPVk5ZGe/QH0HX4h6vJgSPtR90wbPUQF6adT82sY4t5q5jy5Hr0IB7TEX6GkMBmlHpt7a9o0sUa7refoyXsOIeUZdJARl1J0ke0baH1QxOUk3UQdbIHWxRtiOWcSCDqBtGnYsUROYie2+nXQXQ9S7YiPMAEaBEtD7uw94Q409kMcDASnKrJA66V6bTfwsNvJHl2dCBE9SdJED+Gh101SuFPo+TAyoWAJTibN3sF93b82nl49SLmBt0B7ZGuu0WB8O1DhTvmFZcg/qP7XY4sYiPd7iInt/N2Vt7u20OJPecUN1DcPfOGp7QND07+rWGMRywgbuhfTSR17QenchxJ6IiOyUpAmpAAXXUH0Pc6+VHb+axGEt16HcQK6ev3IcSfROLHZ0lUTkB167RY7NGxwYwZGyIx7z27zHqInu7kPMT3jFjOmst0pgHp9mIINU5S2eVAiJs7tb7q9PohzxkY9O0EfV286d60b7CAR13dPi86SOgZ5i9QbJNkAm5da7raGZIoiJoVde6h2W5JDQzMgAa06Gta7rUZmF1WuhBFg/EOaQ2GWQqq0JI0/iFFeYdmyo18Nb77cUlEkkHcZKjAAUYEkH4+jgkOjzpdgjHSQodPd1PXq5SkZmz17fX1Pq3xf8yOgNyA1FjUu8IRMiZXXmCAA9Sevpp0Q4nWUrjGNVtvt627ShACUju+3KIAr4tzgiNo3jdcLFj81dB10vtQ5IyMDY/sD1DfzOtCIBMTQv8vxJbZIRiAY31lHWvy1rp32scIyBMrq4x075Xrr8EHmn33GJ39bvvvsPe0GQiNaaHcD2g6dPp2vV5EQDcwNZgWR+U1r26+jjMQGPGQJbjfdWh/tSFZ5TMAVEUSfaK1PXtaxyGNihIGrBvs6dCCxCO6VfEnUDQep0DfLAQkKNgxB7D19RoUAykVQAoyI/wCIU18yRgIdgN+v+zq2EYiG6W7UmIquwDU38ejat2OGgveY3Vdg69/VDmT3SwxEgBLcbIIBjeg6+g+KOKEbJJMdgloQTrKqvp86Q4U+h+niN26YHuMRdDp2m/j2NfLgIS6mXliXZQuQ6dvzQ4U644eZMRur7fgLdzjxizuJAjuoEE3uAq+nbaHGnu8gbiATUZUfSNXf3FwoeWT2iQHZ2g/P4oYJ7PKgZQhcrkIknShYugF5cCN1y27DKtL0lVX0Q40+iMENbMvSq6VE6+vuc5YIxibmAfcQLHYSKrrrSHEnsnihEHWXtMQemu4Xp8HPOIRySEbFHt/chWOQxFCu37xTc55G9I2d2tagS6gavMkOrz5f0g3E3WpMeluUp2QRERrXS+vzJckhect5JoC+7+xbCdR2kRI1q+y+7VySGxyE2NNREf4eink317YihWl9O7UlxSBJIEklX2kASrQ9C1AJ6fF7YgVgMvs3IHu+12uoMQfftvZPds29+nTS6SODfK73Ss9tlrq7THuNVXZXSkIoRLzAI2ZV1jr+xye+UPbj+B/7xaQAEugOh7vrrohhjyHHdV9/7j+1pukBt3Gj2WafQjGFy0Eju/pGnpen0cSPZ7dvbuur66ddenc3A47NVZru7ECQdCQfR7LhuhE7dtRvp1rtPX4uokI5Ye2MdCDeyu2umgYrzbv1Z3ECrNHsvR7MY+2JbBqPd7KGncez/Lq8v93X57+VfzSK7jVWa61fb3tjkmTe6V99m3skIf3ZO0CxcRtOlam4618dWADvO7yxUTQj5dHX/D9daQ4tx7z9Wd8q27jXden0fR/u4z02UcgHYfaY613C+58tKsZE6Ek/NAmJsEg94apC26RN2bu+vb3sWars7mEhczkespH5lgEg2CQe/tapC1nvPf8APvVnvLVIX3yNe6WnTU6fBrZ01OnT0YSEkk6nVhPdcNle3/l32Xu39/W67EjhT3ZttGtn2vZtr7FdtfLrq5Ya3HQHTt26eo3aFDmT6UBjG7QZDvN1tHt7CL6DrqHA/wDLG3ZVe69u7dfrr0qqQ5E99wOSESI7aj0rU7O0/Hr2NwRHIPbGNwkDeyro100Hch5qbSuzdfKq+7RqgbRiZEACyexq9GD/AJsfn+wpWHR1jeouQBFkd704hHaLEest91uArSr1+na39hxj+LZG/hu7P32kYE3Vyma6e7p8NEBs1G+N9t1f3PV5uP8AT+V5MfM37vOv3ba+xXc/Q5OdxsnAwcaWTIfZhxyhsO3CYZsk55YknWUoTEaiNdb6Bt6Y6y9P0+SvlPX39/Xv7ena02R7pfUfyfu8vivCn4jh5Mcc/JOM4ORhnEESxRJGMe3aD7Bj9QYal+Ky5Z58k8uQ7p5JGcj3ykbLBac9237Ua1FSP1s2XImzuud9+7X9j63I5UJ48Ix2JQMT0PtrHGJAvTUi9BXfq8PJyDLmyTj0lIkX6vXaSdtpe39I4Jij1u9deurG6VVZrus0+iIw2AmO4/m6aCtOpFfF55G8MNI6Eg9LGor11eQ425lImzIk99m/q9eUQuJPtBv2x22O7UGiPU6tcQhuNAnTrLZpr1omihzjJMX7pa9dTr8WN8qrca7rNPUB7Zbdkjuld19nsMb7OvTV02Q8rXadIkH2jqRY67jp1tDh3S62et9e3v8Aiz5k7vdK+l2bruejNtINCIrJMCv4dK+PxeNCSb1LffLbt3Gu69HNIWs95638+9sJyBJEpAnqbNn5uaSrGRN2Sb1K3SqrNDsvRqkLbpd57e3v6thOYNiRvvtzSF90utntPXtPVjcaqzXd2fRqkCd8Vb9aIqXXp9k1971CjqBDeYQNGq6ndodLqkjzk65Nu+W3pZr4PTUTjjdR6X9kmWupBB3dOwikOFPqTjjE4+2huNE1tIrS6JsXWrzjSUjOMLECQPbV9mg0tDjT6OMQlDcY7iSd1bRQrStRXxDlI3hhpHQkHpY6V66ocaSQM0aujXf2MPaAJRwCWgMpX9QhxvaJyBvdKyBZBA+HZ97qIgEbh5dwy7gLNADQ0T8fihKGLNGRgMkImJ2k6SAA0v1bBz1u0951urvXv6NtxIAuWld2ldNdt6Pt8Hl4sXLy5blxYzxciEDjEpHFLJjMY1tqWhPUPsR8S4BPiO+OX/rf7sERj7YRx2MkhrrPPtmYxIIrqr+1V8SRY139/Xv7ena64pDGdBM/CVdPgH1+Rz/O4PGwfngT5sq1nGGmAE9uyMpgfJ5eFnhgnIzsWBRF6VOMuwg6gEft0dayWyWyfMcO/rrLUknp29auOjmfsGIJoa0aI/Y9xzg4s0NRuyxnGNaAe6/2h44gHQmge3u1DLjp1yjljIxNg0WZSlM3Ik/F7zGEMkPaR769wkBVjWydT9zWMLyTBx13CpEDXqRd0XI44zlGwCRfVgSkAYg6HsdNsASDKiCRpGx8jbqYDyhIRrpZINmz+U3R+FWhicuQkHdqO3S/9/zanJOXWRNivld19XsOP+8ERACNmpHcd4Avv1v0pmcIQuW0H2RlRsCzOul307LQ5BlmL93XU9Dr369rXzJ7du47e7722WIjkkB0B0cUJBMTYNENzklLqeoroBpd9nq5pDTfL3e4+4UfUerIyTEdt6d2jkkLbjYNmxVHuro2OScruRNivl3OaQ08yf8AEf7V/IM+ZOiL0N93b19dXJIXMpG7PWr+XRSnKdbjdNEgT14hGrMRL3wjrfQ3fQuoxx2/ZsVkuevtMSaHd3fG0PPTYdR26h9E4o+YLFDbIiNSEjXYQTf0OqHmJ9DZG57YGRAjUJAjr1NXZHdr2uOkYGRgCd+3W9BXxQ5U984Y4wsCR0ibo0b6gm6r4UXPkfaB2iIIFEXr7R3ns9EORJIEklGWEkajXo6i+5vjyQiBqY1KMtB1oaj+2jQ5PYALHuka+ICF97U30o/RzhMRlEkXRBdhKG4kzMtDRO7rfbrf0Sshd9GaJvTp+51lljeTaT7ttdnTqyMsdlWfsGO2jqbu25HGxtN1RvurV6MBHmw/zB18yHtBkTUT7ju6k3Ro7q/exHGISNkA6dVtlt3Ua6W9pyxMslSlESAo69RXYDbjvBxbdxFEmtaIPYhzM7T3HXpo9+TNGVURW4GqlYr4mvo5eb7sp3S9wIHXtkD8tEONtWluuSQlInvr9jcGPlSju7QQKPZfy1tDmojsLMYmRoC3ry5Yz3ak3MEX3VTlinsmDZA1Br1CGNE6UfoxRq6Nd70Ce2OQbiTIx111q79XUZIDGY2bMK13fau+/bXytDljCUiAB9o0O76tKe7zI+ZGe41uidtH2193wpmOaNk/ZJhX5qgQezbrRHchxRhKZoD+3q0fTjmjusyqp7jtBqQoD4/XvfMQvKMo1YIsX9Wr3DKN2KRkTtABBs0QPtev7WfNAkCSJVGqAlUtehM7PqhxCEiCQDp1+bR7Bk/5g8yXuog69/aB9HjQJJAkkCSQJJAkkDYEjo1erB5Vy8zT2+00TUt0e7XpbZM0Zb5dw/whnfLuH+EPqGeEkHzganuBMcmg00+z/ueeQwyNnMD8Y5fX+luL/LP8jj3yPYP8IY3y7h/hD6I8kR2jMI6kmo5dfTSLBOEYzEZQdBpWXWj6jaFi/wAsHBvl3D/CP5MyM41YGovoOj0+cN9mR6UDr7Ttq69HHNKMjHXdUQL17L73I5zcterFPoY5iGOJMqG6ft193tGn+1r5kBi2gm6j/FoQdf6R6Uhx7JAgVqaofHo1Io0Xulm9+Oe+RrbY1sUBfpq3jkiJTO6zKqkd/S+lj3D9iHnVfqqew5dJ0aMpg+2wK16drMsoMTGzWyArs3Ai/wB+qHC2IN11+GraNWNdvrrp9NXslkiJZTGX29pBFjt17kPPbbSADWh6fJ1yGMpyI6GRIbSnuxRjvPtv266jSvTRDnoqj0p7DkEsoJlLaAK1IoiNdmvXrWrpLLAk1KicYju92hB163LUaWhw7TV9l18w0e+OSIiYk6mUvfrYsDX59D202OWOyIG2gI3H3XYOtfl170OExIG6tLpgRMugvS/kHrzTEo1vMvfKXQ6A1Q1csM9kj7jG4kWL6kaHRDnT6EMojCrjdyJMt/uv4dfhJzM4+WIg+4VrXX+jv9vVDlMTHqK6H6tXqzT37TvMtAKN6EAA9dNfR5UCSQJJAkkCSQNtxqrNda7GqQOu6UdP2gdHJ96M8MxE+bCMhDFE7oy6QiBIXtI1+91JnI8bzD6fQLefT6B9P+4EZbMsBcz+Sd7a6fZ6PPswf9rH/Dk9f6Vi/L9Z/kcnmH0+gXmH0+gfWrFujfIxdtUJaf8AyaOM5YozkYyjL2dQO3TpYGvyWLP9wcAlKRoAH5DsamZIrT6B7oZBRO6IvdYPU2Pg8w2E6Dt0+v8Ascjnu+1Cz/bsfWkYbwJSjYMqIqh6HTTX6LzMYnoY3LHROhG6j1Nfeh5NaWw+jHIKnHdEduta9emnwZJx+XoI1p2jdfbpW77+iHmp9HzI7qsUOmgr7LnklCW09Tt1+OvX7kOOib9NWHvhsMZAGIv+IgdvZfoyZw2iOlbdfju/b+5Dz2Tp1ddwiYmOlH+3V6ZT/vpSJiRU9vQjoa7OvxQ4E+jhlHrOQ1l7gSBpXX7Jv4aOJP8AdARlEaHcO0m/v0qkOYgxNHQtX1JSxSnE6UJDd/V7dDfcOhDUyFn7EZbDUt0SLsdSAADVgIeeQYmjoxWl/J3zkSySIIPTUdOgbiZOEx3DSXQ1ZFdmnf8ANDkZAvQavo5JRNbBAC47STHT4xq/jdsDJCOWEoECPTpqNdb69eo9EPOTed7jZBPeKr7tGiBJISwkhNsJIEkgSSVvs9sKsymTp8DTPlS1v+EyFUbrsFIZBEYyOsCfgbPe3GbZWwEVGQGtm5dvRI5iDE0eoat5ESJIFX2erRDWcQBAi/cDd94NNANxrT5kAfUt5SBjAC/aDd+ptY57CTV2K9R6iwUJ8qWugFdbIH79Wuw7d2lfEWfl1ejz/dKVHWtL0NCtbGrkMlQMaJ+J0GvUCrB+aFfLmKsVfqPv10+beWGUZmOhq9bFUO066fNtkzeZ/FqbIsbflpbHmDeZgSF3dSHU/Lp6FDnIo032+wy9QOz+d/c3OWVkx9oJughOOyUSCSTd2Oovsr1QHDMVp1NdR19ddPmycMht6GwT1FAA11um/n+4mushLr6EV97IzCNAAgbdvXX7W67qvuQw8ud1XbX9v59HJ6hmoy0J3aGzqY93T73lQJJAkkCSQJJAkkDuIAxJEjcRZFada0N9fk4O5nHYIgEdpNiie86fTVDHq7HFLcYj8upsgV07brt73EV29HonkB3UCN0QNTfSvQdyCGCUpUdNaPTr6a6/Jy2S27q0+XTvrrXq9PnjdZjdSMhr3gDXT0aHNcBH3Co7dCKI+loZeXO62nrXxP8Abt6M+VO6odLuxVfG66u3n6xO37Gg1/LVV8fVqcoNg7pAgDUi9DelCkrHJHZOUetGnN0nLfKUqqzdOaB1xxE5iJ0v+Tk645CMwT0/3JAY5SBMRY+X9jp1pSxkAHqNoPwvsdIZBEDQkxMjE9Oo7QpZd0BAjSIFeh7T8CEOZ1xxE5UbGh6egtydschGVm+h+8Uhi6bJbd1afEfs6ub1+aNhiI1YA7K0IN9L19ShicUwRGtT2WPv10+a8uRNAWR3EV9bp1llBMT7rF+6xuPzA7PVsMwuWlCQj0EbsdtVWqGQxTMZS/hNEE0WhhIASPQ+o/Z1dPMB37tx3EG9LsX10rtXmDYI0SRVE1pXdpfyJpDACzQdfKlulED7PW6FfGywZmVbjY9AAf2Ok8gJnQPvrrWlG0IhhnI9Kqwb7wLOna57Jbd1ad70+eLsxPWZGv8AH36djQ5d0QPcNBEgbaIHyv5d6GBjKPUEakfMNHfJk8ytKrQa/l7B8fVwQJJAkkCSQJJAkkLCidTQ76tvOGwjWwQCOzQ+jWBiJAyFjuZnLdInXXvr9yAQJEj2RZ8uYjurTTu7emnVmEoxEgRL3CtK7we34N/Nrs/LGP8AhIP7kIOGYA01MiK69AO5z8uQvQ6V970jNEEVEjWROoP2xWmnY1GbbLcLJAoXQrv0CGPlz19p06/L+3Y28qWwzOgAB+NmviHWOYRFDdGiSK2k695I+8NDkBiRRsxjG709tdnyQ5kkgdDCoxlf2idK7nN6ozERiPXZIkjt6g/BDLy5XRBiaMtdNALc6p7BljGquVCesh2y7Kvp3vNkIlIkXrrr2Hu/khm6GNRjK73X8qc3aRGyAuyNxPpdIZAEmgCT6NxCRJG2VjqKNs4zES93Sj66/Cxb0+bAy/p2xBG3rt/4tPTVDkEZEEgGh1NdGKloaPoa7fR6BOO2QN17jEV0vod1/XRtPKJQoED2xFbe71v5oYyxzjKpRNn463q5EGJogg+r1HIN8ZCRGgB0uqjXfrbSU47vbGJFDqP2CzSGQiSCewfFbZVdGu+tHaEo1Ozt3CqEdOoPf6NvNHqfZCNesZAoYnHKIBIIs0BRvo0MSLsEV106Pd50AQbkffOWo6bhXfrTTzgJbvtVGgAKB17bvp1+KHGRTDaWsjRJ16nr82qBJIEkgSSBJIEkhrCG/TdEHoAb1J+Tn0d8RjGySRL8ul169Rr3POhfaaB7+mhZ2SsDbKz0FGy7icAMepuMt3T4aXfoyMoqjevmC+7dX9ihgccgaok0DQB7RbnR7j/se/zo60eyHuIv7IroC5+aNswb95Juqr4D1/Mhy0aujXfWjeWOUACRVkij10r+b1HONKrTZcdv8Ndt045JxMQAZGpSOv8AVXqUOZJIEklEnSEtsgauuxDN3AiYS0qh9q+29BSEbdDe3bQoemuqHL1ejyrkYg3V3oezu73IDV1s2Tob6jsKFDimCRRNdzY4xtBujtJI+EiHE6noB8Gdx6ehj8ibQ18o1E31IGoI6/uZGMXIEnSN3RHaOxockpda6gnTqR3ugkT3dKr0u0JHHkSdehq6Oti/k1GMAGzrtMgPnXV6CTWoB+Pwp5TMgVp0rprXWkMogyIA7TTrGMd8R9oE12hzFggjqG5kbB0BHcEJhiMxY767erHlkxMu70NfVjf6Rq7qtAfTVeYarTpXTWu5CZ49vaDRo/S3F0MybvtNlict8jKqs9EOjFjExrepq+7+epGjyOschiKFdb17D3uSHScOtCQOtHrppajjiSPdoQSDXdf8nPzJXfru+bG82Dpp0FaJFD9XXy/bd67d1el97kdfRvvNVp0q61rutKtPHs7QaNH4sY4iUqJrQ/cGpmZXfab+bESYmwhvHGJD7WplQ0Oun3OVezd61+35ITIqqFHd81v9u2hXw1QmcNla38tPke1QhvvWun3tTIkVoB10FaqMjHp/akNhhMiQD3Voa1F69zltAiCTqdQK7L72wyyHdp006aV+wNNxqtD3aahDXJjESaOm4x+H82DjG6WoAiAe09a/m0MyetGzu+bMpmV9BYo0EKSjtkR3NWxJkST2tUCSQNgASATQvU9a9aDV0MhtiK6WSe+0Pq+R+H8+Dw6HicMuLlcaUqkcPmCWPUi5xnCJA3Daeur8rkiImh3Cx3Hufv8AgeMy8Hj4dIx83j5uNlx8nAemTGeVm7DpujZMT8u18zx/wiPh+THyOLLzeDyhv42UWeupxzJ/PH16j1tDzvDPC/8AUzOI5WDBKEJ5CMwyAGEImUiJQhIaRBNdaD5eXBsvZMZI6ESEZxsHuEgP5vpeFSPm5h/+05h//wBXI+NZnURHdI1EVZke4ADqezohaOM7qkCBrqQR0BKGOzV9RYIBP3AW+xx/CPEM8iMOEZJgH+6GXD5vTX+68zzL9Ntvl1lE/KOM77EPLMTu3A9NvXdfYhn5RAkSfskjoTqPh0+b+g/hPFw8viWDDm4uLkHJjnLdlMpbCMZkDGGmPqKO4SOtinyM3gHi2HyT+izznnxnIRDFORx7pSiIy22ASBuo6i30fwmMuH8QcfFkiYTgM+OcZCpRMMM9COwgjVD4eWGQl2dZa66Vqez9jlOIjto3cQX3eJ4X4j4h7+NxZZATIbtIxme0R3yAl8Ivj8nFmwZZYs2OWLJj9soSiYmNd4P9ih1y8O5WPiY+bPFKHHyyMMeUj2zkL0Fa9h1Ohp8/aDCJA1JI69en832J/wCpDw/H5sc/6IZP7rzNwwjJIE/3YNAmrOlh5sXC5mXjZM+Pj5ZYMXunm2HZDUD7XQ9ljVDjlhlGr7TXQ9fpr8kcRBNkAAA2Qe3TpVv0PG8F8V5cRlw8OUgQZAXGMpxI6xxzmJkesR8H53IZxMoSjsI9piQQYmJ6EHUEHraGUhtJB7DTAFkDvfZw8Dl8nSGC5ZqMATCEpD/9OM5CUr7Nt2j4R4jDFmzS4meGPAf7yc4GAgbrXdR691oedkxiABF9SNfuPz7nKMd16gAV39vwZnkM+tdbPqT2tASAR319yG3lHpYBsgDXUjq1MAIRlu1N6a/yXmy16dSfgT1ppu9u2hp07wgjHca/to6eX/UKoG9e0106uUSYmw2Myb6VQFdwGqFZDaSD2GnUwG2J3dezXv8Ag5SO4knt1Z3aAUNDYPaENJ4xE6SFbiO3Su//AHM+XcpDpt+J+mllzMyeoB9xl8y2OS5btsb+f16oYvQcVRvcOl1r6fzDgTZJPbq6+ZL0/tX8ghY4j7fW+oI6a9o6UwIRIl7ula0e093Vg5ZadBRJ+Z6203daAF109EL7K33Vx/nV9EcdRux0BrXoV5n2jUTu69f5td5+4R+QQzSSBJIH6Dwnwv8A1bPHjw5OHBlneyOUZKlQs1KEZAGgdDXR8KG3cN3S9X2vCf8AzZ7P7jl//S5UMOZwMvA5GbjZwYZcJO4V7SB0kD2iQ1ia7Xy4gEgE7RepomvWhq/quDJH8WcD9PkIHivEx/3MyQP1mGOvlyJ6zj2fXtL+VSiYExkDExJBBFEEdQR2EIfRc3wj9FiwZDy+PmPIx+bjhjGXdsurnvhGMKII1PUF+dIMTRfoOdkPl+Hy7+Ge3v5OfoXzsWLkZ7lj3CNiJnOcYQvuOSZjC/S0OQYyYiQ/q0+Hc12Gr0PwOovvfY5PA5vChjy58JGOe7ZmjKOTFMyHQZMZlC/S7erw7wzmeKxyDBhyHHjxylOYBMR5cTIRiO2cyBEAWbNpHh44AZAJgSAsmIlV0OhI6P3PjWHBLwnwXNg42DjHLHleZ5fSRhOEQTOZMpXWm6Rq9H5jk8Hn8XHHNn4fIw47MBPLCcQZSB9u6UR2A0H6vnDJl8E/D+LFCeSU/wBaBHHZmSMw6UD80r8/jiJOunX46DsDtxOJyOdnhx+PjllyzvbCNWaFnqQBQFkl9nk+FeI8LCORyOJkjisgZN0ZxiZaVMwMqP8AmrV8rgDmfqcf6EZ/1APs8jd5gvTTbr8exDny4J8fJLHlGycJGE4aboyiaII7wWhxndKI/KepoPVmx8jLyZ45Y8kuQckhkjrOZyX7hQsk7rvq+ifDvEI8qXGPFzQzGMZyh9kxidRMk+2Me/caHQoeGMciSNLHZevyY2S27tOl9da6XT9BzPDuf4WIT5PHnCGQnZk3xnCenTzMZlEn0t8fFDLnJhjxmZ2Ua7Ig2ZE9AB2k6JHG6whuv07hZ1NaPsy8I50oY54+LkyQlUBPFWWJn3E4zMA+hp4+RxuR4dmlg5OKWLJtG6BrcBIWDpY6IcE47JGPWmdktu7TpfXWrq6YlLcSW2/Tp+Xb992gOOQ611rqND69zE4bJEWDXc2lk3A6VZs69S0nLcbqr669qExgZdK7tTVnuHqz5cqvTpfXWhodFGe3sujuGtarzPT8pH1NoZjV6PKqUo2NAT1HZ39zzOxyWSa+0CDr39qVAxmyD2C+o7r072u07d2lfHU/B0GQbrIv2119K7mBOokUdb6nT6V19UMwDIgDqW5xyFXt17bFd7SJ2kHudhlqtPv1+yBp9EKeXKyNNK1vTXpr6tvLO0EV+bSx+Xu72Tl3E2LBA7dfb220E6rTpu/+b+SRG3QHvNdilAx6129Deo6hsJgRAo6G7vt09PRrKViv6ifqhmkkokkDrjiCTfQC3Kj1ZiSDoh3RoHQ2HYxt5AS9AkhhtRD1mLXahw7Vteva3AQ4tjrGL17XPtQsRo8kove50hxiLBi9dMUhy7GNr20zVoeftZ2PdsRFIecRTR6ZvMhCSQJmkhCSQJJAkkCSQJJAkkCTPVCHYwAj11oGvi4ug3SqNjXTUgD5k9B9yHsc3/yvhv8A8Pl/+qzP0HgPimAY8nhfiJvg8o6S7eLm/LmgewX9r697weJcfFHhcDy+Xxc08WGcc2OGQGUJSzTyCrrfpOjtvUF+Tq0Ptv8AS8/hHiXJ42bWuJzJQmPs5cZ42Tbkj6H7jo7eBccR8N8Z54/5vGwY8eE9sDnltnkj3SELAPUWXv8ADvGcHJ8NzcPnV53G4vJ/Q5ydanhlGXHke0EH2A9wHYHxvw74rg8Pycjj8sSPE5uI4c+0XKHXbkA7dtn11sdEPj4TljlGcJGEokGMomjEjoQRqCH9I/EwjzeB4T4tQGblYp4uRQrfkwnb5ld51v0p+V5XhMsGQ+XyeHnw37M8eRiAMewygZeZGXfHbd9LdPFPEI8jBwuFhJODhY5RjIivMy5JbsmSjqI3pAHWhZ6oe7+JcmSP+jmM5xP+lcU2JEH83cXL8ISM/H+LKRMifPJJJJJ8jJ1J1L3eKYcPi3D8M5HH5nEjLj8LHxs+HNmjiyQljvURnW4G/wAtvD+GDx+H4vi5GblYIYcIyA5JSMdxlilEbIkbyLl12gaIfGZs+XNk3zmTIfZ7NgHQQA0iB2AVT9x+KsssmbwvkE/3uXwzi5Jz7ZT93uPro/E5MBjmOPzMMrJqcckTjPXXfdD50X7L8RnBmh4dLByePn/T8HDx8ghkBkMkCboGjIa9QhvyuRm5P4V45zZJ5THxTJEGcjIiPkXVnsslv+G+VnOHxkSySnGHheWUYzJnEGEoiPtlcdL00cJjD/7cx8UcrinkR50uQcXmxvyzi2dfs7rF1d00/DxwYsHiZzcnj4TyeDl4+IZMgEpZJEEWBZiPb1lXVD4/Dyc0OTj5AyT82OSMxks7twI1vq/afiMYIfifP5o/uf1GCWUd8THGZ/UXb8Xhwbs8cZyYYVIXOWSIxgWLO66Pysv2f4gPD5njxzjk4snEz5cAlkxzuUYbYRmTH7QqjrVIcf4qwZMPjHJyHXHmkMvHyR+xPEYjZ5choREe3TpT2/ifk+d/pu+R/VfoMQ5evuMjrAZP661IOuot+g5/gnjE80/0PLwT4cpXxo4uZCGOOLpARjKQAIGhMbs2Sbfg/EvAvFPDYDNy8BEJy/50ZxywMj3zhKWp9eqHzKSQJJAkkCSQJJAkkCSQJJAkkCSQ0jEyNfN9zwqO3mV/+35f/wBLlfBBp+p8DxYZck5M/J4/FxjFnheSVEyyYZwjURcquQJPSgUPnOPny8bLjzYZnHkxyEoTj1BHb/bq/o/ieHF+IeHLxfiQEeVhAHiPHj26f+ZgP4T+b/cX82y4zimYGUJ1+aEhOJ+BD6nhXiefwjlw5ODUx0nA/Zy4z9rHL0P3HVDTmjdi8MHfxK+vKzvvfi3AOF4hDhYxtw8Xj4YYx2e6AlOZ75TmSZHqXl/EebgZ8/FnwPbgPFBGO9cM5Zss5Yj3bTLQd1Vo+x4jn4/4k43H5AzYcHiGDEMOfFmnHFHkRj9nJiyTIhu63EkHX01B+Dso5PKzeE5/fxudiyAwPSOWEd0cke6QAOo9O5w/DUTiy+Mwv7PhfMjp27TEW+X4ZyP9Dzz5cpY5ciGPJDj44ThkrJkjt8zJKBlERgCTV7pGtK1en8Mcnj4uVysfKzRwR5fD5HHGWf2YzyVRmewadUPjDlyGOwzmY3e0yJjffV1b994lmyY/w94JGEtoyDmiVaEjzx7b67e8dDpb8ryvDjwztnyeHklYERhzDKDr1Mo+2A7feQfR+n8U8ifg3hWHHyuNky8UcnzsccgsebkE47eyWmh2k6oT+GMkji8Z45N4p+GcjIYfl3462yrvFnV8z8NcnPh8W8Phjy5IRnysQnGMiBISkIkSA66aavf+G5YMI8Qln5PHwDPwc/HxjJP3HJkqriASI6akvleBxhg8V4uTNnwYsfHz4sk5yyR27Ynd7avd0r23r1Q5PE8uTF4l4gcc5wJ5PIBMZGJI82WhrsfqfxZyMs8nh8ZTJE/DeHkn/XMxl7pnrI919NafmfFMUcniPJOPNgyQzZ82SGSOSOzbKZkNxNbTR6Sp938TSwZ58LJg5PHzjFwePx5+XP3DJiBB9pAJHcQhfw+csn4a8YxyNxxZ+Hkxg9ISnMxkR3WBqz4bhHK/D/ieLAN3Kjnw5ckI/bnxofwjrKMJXKQHcCx4d5EfA/FME+VxoZuVLjSxY5ZBZGKZlLcekTR0EiNXbwPw88vg8n9HysODxGOYVuzeVI8aMbl5Mx03T+1IfljVgFDH8L5xh/1MZz/0kuDlGcH7JnoMQ7vMMiRDt1L8CSZdSSarU30f0TN+GfxByvtGHJr3bRzMOQk94j5mp9er8Bmw5OPkniywljyQJjKEhUokdhCGCSQJJAkkCSQJJAkkCSQJJAywkCSQ2H5L6a/tbir100N08zKHV2sXTkCwSh6QlpH4H9rtGQ1+D5Ak33lD0ztJPpr8q1DUEAdnQ/W3z/MPREmr7EPUkY9g7ernY39nV84TbbkO/doTp2NhW3s6fv8Aq+fZPRizVoen7b7Ov7y00vp2en7LfO3IyI0Q7Tts6/R2jVdnT53b5e51jM9EPUkBXZ10+DSY1PQ6aOIOjBKGUwLOl6/dXxePSuz7N+t27SF2XkKFxtsdfm6dsNB6/V50hsPbu6dP3tb9ladXNIE22lgghCHeht7Ps9e27cQLXVDcgadDr6Cx9WK93fp6afK6cEhpX2uh/wBvY5pIbkCxoPhp+1V7x0/ZTgkJOjCSBvD7Q/t2NEhtECunfZ7kQNo76H0cUgdIdfr+xzZQh3NV06Ri4JDfaLGl3Z+VaM0O7Whp/YuVkn1a9ENNBZrt0tE+wfE/ucn7/wAKxcDP4V4uTxQc+DjQnDPOZmQZTAO2NCMfQ6mu1D4ahuqh/YN6Hd2D9h9XDae5gikOjbHuPy7NPi517Qen7/g50athDUCN9/x0/e/TeAcLBz/FeJx89DHkmNwut1Ay29fzUI/N+VbxnISEokxkCDEg0QR0IIqq7EPS8Q839Xyo5o7ckckomBFbNsqEYx7IxGkQNK6Pv8Xky4vgvOw5CdnMPHjggSdTDJuyZoxPQAAQsdSfR48v4i8TzgDLmx5SBQyZOPx55a/8SWIz+d2/OZcuTPMzyTlkkespEk/ehYiN9D2/PT4uZrTssdn+1oQR1YQ6IgdmvXXu0aV7LrtckhsTrHQdB3/zaTNyPxaMgEoQm1FqheAs/X9jrWvQdBY/sXHUatUN9o92nadWpHtuq/f8HJIXl2aVoGYC+y3NIbAaHp269jFezp2uSQJJA69REd5LkzelIbAD4WJdfTtcpCjTFk9pYQNz9mPzaM39yFo9fkf2NtoPTuB/m5NhKvpSGgiPXW/uYMQB11oH6tLNUrNVaFyIg1RZNGUvS+7s+TpgyYseQTzYjmiPybzAH/NIAyr4EH1frfxVg4/H8SEONijgxHjceYxx6Dfjs32k95OpQ+OjEH061r3fJnaK7b/2fzcgT2WxZQ1MYg9e2j/ampjr2D5/7mu495Yu0NREadtmtH7TNwfI/DvF5WIE/qc+UcnIPyiBAxYSeyJ1kR2yq+gfiBLa+xwfF+f4aJx42eUIT+3jIjkxS/zY8kZQv1q0OPjY8uXNijgsZOolA7TGifduFbQOpkdB1fd8f5mPxLxPPyIG4EQiJ9PM8uIx+Z0/MRY06U+VyfFOZyomOTIBA9YYsePDA/GOKMAfnb5W431KGgjH1OtOdeoYs97CG0gAD6Sr7lQ3j5fsc7PeVZPaUNIkXI12en8nFMoQkkNIgEa31A+rbZ1+f3ejSyNOjWz3lC5AofK/9jJAsdaPdq52e8s2etlCC3ABHq5s2eloXIFWPn/sYl2fBrZ72SSeptCqSQJJA6QNfd+1zbxFmkEjf0Dpu0q+z9xZjjMl5Z60gMga7rHfYYMvXWiO3v8AVGBHYwIEoUkbLP5Tr3Ogxk/Wl5Z6oZEVXqHpxjr2aMDFdUe2naENa/d+5CSQPqD92rxk6fsFdPm9kg82zQm+iHO6mpS66fyDYYzp6tTGj/uQyekT0q+z9zlsOvbrS2mrQ7o5ANuvT4uUp3ThtoA97O2yAO1AD11rSnB32WatqYULaJMvW9b+A7lYB07qB1ciCGrBru+1610ckkOjcLv17ugc5G69A5pC8ZUDqr0A+NtEh0bh39/f3M7x+3v73mSG24a6/S/7fVp+Ua9vRokLx6h1JrS9dvXXv+rzpC0jZLVJAkkD34sWXky8vDCeWZGkIRMpGgOgAt4HfHOeGUMuORjOEhKMhoYyjqCEOqfD5XHnGOXBmxSlpGM4SjInuAIBenPwuXxgZ5uNnxD+LJjnAfa75RHo/V/ifGObHh+M4x7edjEM4H5OTiG2cfTcBp8CXv8AEsE/EvAeLmlLfy/DYwhyI67hxs/uwmV9TEbb+JtD4TDwOXnjvx8bPkibNwxzlGu+4xIr4vDDHkyny4RlKVfZAJIIOt91dpL6eKc+H4flIlKMubLyqBIvDiIlO/SWTbEf5ZB93xHjDgeB+FjGKPO83Pnn2z2GMcWMn+GIN7em42h83l8L52HD58+PkGLocoG6AP8AVKBkI/OnkxcfLys3l4YTyzl0jCJlI/IC36D8P8/J4b4jh7cOaYw58R1hlxTO0iUToauxb7mbHl8D/Eh4nFzZMWIczARGMiLhklAiEq+0BGW2joh8Xg8N53JOUYeLyMpw2MohjlLyyOolQ0Pp1fq/Bf8A+neOf/BYtP8A8wcvHObyuN41zp4M+TjnHycwj5UpQq5e4+3tl2k9XbwGEsnA8dFi5cOGpIH/AKwNmUqA7+qHyuHicnlf+Xw5c1E/8vHKdadu0F5uTxc/GkBmw5MJPZOEoWe2hIAv1efi5/BONxeXxc0ZjmYpD9ZiMv7s6ifHhoJQlXWR90tQKAL4/hOfFx/E+Jn5N5McM0J5Cbkav7RB1NH3IZw8J58sOTMONlMIRuZAswA1uUR7oj1IfFrQHvf0Tn+B8/wqWTxDhZhy+JMZP+pwy3/3eQESjmiNRpKpHWN9afzutOqHThw5cu448c5iI1MYk18aaXchr/a3ow8nkcWUDjnKOyVgDQS11sdt9Nex7fFMIjyzLGKjmjDNEd28Wf8A5re3GXTlLcyybT79rP6R5soTwy2ZImEhdxIINEadWcXE5GYbseHJMDtjEl+iyxjzudnyzI2cfEDO7qRxxEaJHYZ9fR8zDyP0s/1AkcmWiImiMcbFXrRNA6RoB6Xx667dbeGbJemcT2OTFxsvIvYCRCEjI0SBts66dT0A628+yeMe6MoX0MokfGrD7nElPHwublEzczjxggke6Ut0j8aD4mTJly0J5J5NvTdKRr4bujz211muv5Zsz6x3x/4KWNfQmvmiRtoV0+duKeKtJGz6afsUT16dnVzSHSJRHTsJ+h7nmSQ23WY2elMCWpsuSQ6dwHb2/v8A5NCRt7Og+rikNibI11v5Ocup+LVIbw6fW/oxY29ewaerikCSQJJDSFXr/bUPpjw3m5cYzY+JnliIvzI45HH/AIq2/e+SBb+h/hnIOZDmeC5ZVDnYycNnSHKxe6B/4qo99AIfJcfgcrlQMsHGzZhHSRx45T2nXrtBr5uH6XKcnlDFPzNPbWvrer9X+Gc8vDvE8n6g+XgjDJh5sZXWyRGPaR3+YY/DV8rneD5OJ4tPw6//AFahM9PKl7hkPoIe6XwKHncjhcjibTyOPlw7hKvMxyx7qHYD1bYfDeXyjHysMjvAMRcY7r/gE5RMv+G36/wbHj8d8fh5wOTBjjKUMczd4uPCsWM32aR3Dt1fguRmycnLkzZDunORlI+pPQdwHQAaAIaZePn40smLNjyYpx6wnExkPiDRZlw+THDDOcGUYsktkMhhLbOX8MTWp+D+hzyHxb8NS5OY7uV4XnxwhmOs5YMhjthI9ZbSdL/h9S5Q5vKyfhfPLJmnklDxHGISnIyljEsJvYSSY/LpZpD4fk+H8zg7P1XGzYPMiTDzYGO6h2X3do7H7D8Ugy8TxiIJkeHw6A6k+UNP2PxGXk8nLjx4smbLkhi3eXCUzKMN32toJIF9r+reKeEjxTxiGI5scJHw/BLFhMqnyJwwA+XE0RC/4petAofnh8K8RETI8LlRx6nf5UxD61tIfKwcbNyZbcUDKqvoAL6XKRERfZZevl8nlcgjFmMoxwXjhgsxhh2nWMYE6EHqTciepfsvDeBg8c8JhwsGfFh52DkZcoxZTtHJjkjEe2XbKO2gNa17DaHxXN4XK4U4Y+ThyYZmNgTFbgSaMT0I9Ro+dRuu3o+x4hi5/Fnj4vMhPHPjxMccZ/lgZGXtN0Y2TRBrufKiZ45bgaI1vuvtH80OufGy8faM2KWMy1G+JFix0txjhyTxTnGEjGBG6QGgB6W+3xpy5fB5WCZMjhiM+Ik2Y7TUwCewgvFxsxxcTmDsyjFD57if+6C+nhrnW5vHbXa/OWZ6X94jz9hmdsI2boCIs09EuLyMEob8U4b/ALOn2vgRb38njw4uPDjlPaZQjky0DKRM9Yx7BUY+vUkvLmzzzxw8eA248WkI3Z3TOspHvJ7B0c3Sa5m2eXTEmO99X+dxGTw/lY9n9zlJnHdQhI7RZAuh1NXTw1p07Pnd9H3fFM2UczLGGScY49uLSZH2IAHt77fnGeWa67Wa56Wzrj0N6jp6n7v9rFCxp2Hrp+9xTxVJ1dtDH5Ht7fg4JDon0+lfTscofaHxaJDS/tGh/YtgAR2dD/bq4pDpIj6D/a1oWPae3+3VwSGtanQHT4OSSG9Cuyvbr+1rIegGp6dznZqmECSQJJA6RNEFrR7iyAe4oeljruPW3etP9jxQvuL2X6IZSHX1prEU6S+BaC+4oNAenbbqKrp2ORB7i2BPchoRHTq0EuzsqvVk33FxF30KG8tXA9K9XoF9xc5D0QaEdHCdeun1dhY7C5TvuKHPuF9O22+hDhR7i7AHuLqC5Njp2sfmtmj3Fgg9xdiY0GDLT5UxR7i1IPcWDOUrFV2uLqYnuLSj3F5iqbUe4sUe4oQm1HuKo9xQqm1HuLFHuKEJtR7iqPcUKptR7iqPcUKptR7iqPcUKpJAkyhDcHT4G2tFUUP0PwLncKfC53h/PltwSH6vETVjNiq4Qv8ANlj7Q8/gfi0IeKZDyyP0/PE8HJBoRjDL0PcBjNUeyNvwlHuVHuQ9fxPJjnyZY8Mt2HAPJwy/ihAm8n/5JGU/+J+x43J4/jPg2Lw3Llx4OXw5ynxJ5ZCGPNCWssJyH2xl3bqBoP5vR7lSH03H4Z4nKxz5tYcWPKMk/fCU5iJB244xkTKUqoH7I6k09seZLxfxwc3IceES5OLJI5MkIRxwjONazMb2wFaanufjK9FXoh9h+IIA+J83kY8uHNiy55zhLFmxTBE9RcYyMhXbo+l4JGA8O8WE8/HxS5HFhjwwyZ8UZZJRnuoAysaD81al/Pa9FXoh+hfh7kY5Dk+F86eOPCz2ZTllxj9NniDtzYzKVHUUdt3o+RDw3Bi54wcnl8byMhnGPKxZYZMYOyXlykATKMd23duAoPyleir0Q/RvCc3J/D/NlPPkgOMY5RlxwzYsuPkAwkIiEYTluMpVRrQdaFv55uFdvw7A516M0hpuF9vUn6v0/JIjh4OcixHjRAv80xOW0fL7R+D83jwzyn2g0NZSP2YjvkewO3IzSy+XAXswx2QB7rsyI75HX7nvptx13z/9Yx95c5R6vhmTFI8nBlmMf6nGYRnLoJXY3H1L5+bh5cArIccavUZIS3f5REmR+j5tHuYr0Zzl1mt1zdc4ufV69f3H1OOHm+GiOKULHIlLJGU4QkI7KifcRb5/H4seROcPPxR2Y926fQkfljfX4vj16KvRXfW8c65xJL1vXH9CSbJLVmiqLxVCZoqihCZoqkITNFUUITNFUhCZo9yo9yEJmiqQhJIEkhI0IezBmnxssMuOe2ePJHJGQvrE2PveJIfov4k53B5Jjl4ZjfOjj5PKiD9jKImPlfHdunId5Bdeb4pxeV4Rxs5nfiGPHLgSHacOh849v/LvHfaZy7n81SH0HgnicvCPEcHLA3DGSJx/ixyG2QHrRsetPs+KeGQnmycnw3Ni5HGzS8yIGXHHLh3Gzjy45yjOO06A1RHa/DJD7GXNhw/C8vh8JxnPk5xl5Eom4QjjH93iiRYlIy90iDQ0D6uDFD/25n4/6niDPPm488cR5GETOOOPafz0DZ6E3o/nKQ7hilLL5d49/uBO/GIdP4zIQ+9+1/E2UDxDByuJycOTZg40Y5MGaEjHLijXQHcKIu6p/PEh+n+M4eP4tgw+Iwz8LDzckNvL4v6jDHfMaedA79tzA1iSDr3vzg8Nhn4WHNxc+KWaO6PIwSzQhkxzjkO3JjE5REoGFawJoh+TSH2njPiUubxfDcGbIM3J40Mwy5b36SmPLxmYveYxGpBPXrdvyV9da0Hw69jg2jGUjUQZHuAJP3IfReEndnzRH5+PnHx9n83ys0oxgMI/J9o9hyH7R+Wkfk9WLHyOGDMQyRyTgYxG2VxjLQyOmhI0iOva+b5GX/s8n+CX8n0bW8NdcXMzn7XHRH0/NgPEI4eRgyYtwxRhlxyyQhKEoir95Fh8rjDHDm4PNyQ2jJEyINxFS6bunxI0fN8jL/2WT/BL+S8nL/2eT/BL+Tdt+W034fFmW98Wz5fMetzMWzNmlky4juyTmNko5DME6aRJ2/8AFThyePDjwxVmx5fMx7qifsHuLweRl/7LJ/gl/JrLHOAuUJxHeYkftDjay8rwvX3m9Ov/AGMkk8VEkgSSBJIEkgSSBJIEkgSSBJsBaFgXTe12eoWz4ITvY3LZ8GNvqPqhpvY3tNvqPq1r4Ibb2NzjXqPqq9R9UOjezveavUfVfMfVDfe0MraV6j6sV6j6oS6WwB6hg/EOhO5jc1r1H1Yr1H1ZkXtW0r1H1VeoWRNtG1eo+qr1H1YKptXqPqq+CFU2r1H1Veo+qFU2r1H1VfBCqbV6j6sIQkkCSQJJAywkJs95Wvqw9WDNm40xlwzOOY6EEfeO0d4KHNZ9WdfV/T/xLkn4jwfD/EsRrFlh5OfFChDHycdkmhQ92pF9zbwTPl8X8P53hM53n8rzuLOxvJx6yw7upjIdAT3ofl2vqtfV+q43K5Hh3h2XZMwlysnlwGlwhi1yTjf2SZGMLGv2nl8JyZhzI5fNlGMLz5ju+1DH7iJd+77OvbJD5+z6sWe8vpc3mcjn5pZc09xlIkRsCML/ACxiNAB00fOr4fUIRZ7yrPezXw+oVfD6hCLPeVZ72a+H1C2n+xCEWe8sgkdqr4fUKvh9Qh6fK8R5PMAjkmNo6QgBCN95A6n4vl2e8s18PqFXw+odbbbbXO1tv1oiz3lWe9naT/tCr4fUORFnvKs95Zr4fUKvh9QhFnvKs97NfD6hV/awhFnvKs95Zo+n1Co+n1CEWe8qz3s0fT6hV8PqEIs95VnvLNH0+oVH0+oQiz3lWe9mj6fUNUJs95VnvLCQmz3lWWEgSSBtfw+gapC1/D6B2GPKaIxzN9PYdfho87+nfhHxLJ52XwvLnyQw87FPDA7j/c5jE7JQ19t/Z06mkPzgQykyAxyJj9obDY+OmjBhkBETCQJ6DZqfgKsvqRzc3wfnSMZzx8jj5SJanWUJaiX8UT66EF+5/EHDPiHP4PiHHlIYfFIQnus/3GSAAzC+wQA3H4FD8zlDJEXLHKIurMCBfdqG/k57/wCVP/8AjP8AJ9LxTxLN4lyZ5J5Mksd7cUZSkRHHHSAomr2/aPabL6PI5vL4vh3H4Yz5h5xPKyx3y0jP24odehjE5COh3DuQ+Uv4fQK/h9AwkJv4fQK/h9Awwha/h9Ar+H0DMYSnIRjEylI0ABZJPYA1Qm/h9A+jxvEOTwxMYZCG+rO2JOncSNHzU612utzrbL9YNTlnIkmRJJsk6klrvl3tEzN+ovvl3rfLvYMJARkYkCV7TWho0a76LVZF98u9jeTpbVITfw+gV/D6BhME38PoFfw+gYSE38PoFfw+gYSE38PoFfw+gYSE38PoFfw+gapC1/D6BX8PoGqQtfw+gYJv/YwkCSQJJA2Dfrt00Z6dnZ0Q6Yh02rHX7Ho0QwMHnIfWMR6f2LySjr07EOKnIh6zHVts9qHn0xT2mAv5hrGN9mtdPmhy02p9AYx3fH0Y2ivqh59MU+hOPTRpt16UhyUxT6AgO7tbeWK+XX1Q83azte3ayY6IedTDtJxQJJAkkCSQJJAkkCSQJJAkkCTePwvQoUToB6d/yVCvkEP0P8MThzsXM8FykCPMgcnHJ/JycYuNf5gNfg/J+HZeT4f4lgljiRnxZ4x2dplu2ygfjqC8ODNPiZ8WfETGeKYnE69Ymx/vf1PxrDhjkHj+Ghj5fH3Yx/DzJgwkK/pG6f8AmCHi/jLjjFz8WbFt/S58W/Bs+xrInIB6+YTI/F+VH/TeHk/n5k6HpgwnX5Ty1/gfufC8R8e8EzeG6Hk8Kfn8Wz1xzNZIX3Am/o/B+I5IZM5jj/5WGEcOI98cel/8ZufzQ7sHhcxwY82eI5fNySx4MV0JbPt5JkEHaDUQARZ7dH3sXD43M8M50uRxsPC5PGgMuDJCe0Zh+bFKEsktx7iNdXq5uH9f+GPDc+Eb/wBDkzYuRGOphvlYmQNa6a+r+abbuhel6ftQzfouPwq4GTnyh5sYZo4tmtCxe6Va12B8PaO7tPyfqPC/E+X4RDfHHHJx8+k8eQXjyGPUehFoeXy8vCy48M8GE4MlyGaAmZRNVUo7tRer9bzsfheDw/wuZ4+es0MkztygG91GyYm+mjyeMcfw/NxcHiHCgeP5uWWLLxybEZgXcPRnxYf/AGrwbT/0c3/fQ8PjcTjeI88YcM/0uCVndmkCYxiLNnQE9z63hXG8P53MnwjilUxkGLPvO8SiCRIx+zRro/O8DgZvEc4wYY+4gkkmhGMdST8A/V/huOCHi+CGMTyyHmDefbEeyXSI1+pQ+V4cOKOQIcrzTHzBGsdAnWup6P1HN43hXhXiebBmxZuRiBFCM9pxxkARrXul9z8pt/6rp/65H0k+/wDir/8ArHJ//H/3Ah2/h7Dwc/L5W/FkkIYM+TFchoIx0BFUZV2978znyeHSw1hw8iGXcPdPJGUdvboIg2/Q/hYXyuV/8FyP+6/CoEkgSSBJIEkgSSBJIEkgSSBJIEm9DSu1CreGSeOUZwkYyiRKJB1BibB+RYod/f8Aczt9e770P0b8Txjz8HC8bxChy4DFyQOkOTiFG/8AMBp/lvtfW/Dvnc/wPn8DdEZD5s+DeszKMB+ohDuBjIRP/iF8v8Myj4hx+d4JlIrlQOXjEn7PJxCxX+YAX6RPe+OedPwjxDieSb/06oEDpknd8jXtEpSlAH+EBD5zhcf9VyceKUjGJJOSX8GOAMskv+GAJfSw4s3j3ikcWL2S5OSo/wAOLHEaXX5ceMfc/ZfiLiYPDp8jl8eUTDxWEZceusMU6yZ9Oy5bYj+mUg+F+E+Vi4XjfEnlIEJ78ZkdBE5YGIJ7vcQCUMwZcTkEcfBwcuGEyK5M+LklmiDVzMslxMutQ27XD8RYeDg8QI8PyQlgnjhk2wyeZHFOX2sYkCehF9dLeDxfw3L4Vzc/HzRMds5GBrSeMn2zie0Ed3Q6PjHHKNWDGwJCwRYPaL6j1Q6OJjHI5ODFOeyOTLjhKf8ACJyAMvkC/a8rJPwLxLNxeTwME+KMkojHkwQMp4LqOTHnIGQy267t9btCH4zi8WfM5GLj4qM8s/Ljeg3HoPm/ovhHjeblZcPhHiuMc3j5MkcA86P/AFHHlI7AYz+0Np63qB0KHm/g6WM+KxhPDiy3jzzjKYkZQlDFKQMfcB2dSCe4vzWXxDBl48sUfD+JhnLbWbHLkb40bIAyZpx16dH6z8K4ow/EBx45b4xHMx4z/GBiyCJ+Y1fzswIuNS3RvcK1G3rY7K7UPopng8XgcaeKY5HNyylLKJxJhxoRNRgISGyUp9TI7gB0D6XjMMOXw7wrnwxY8GTkRz488cUdkJSwTERMQHtiZA60KeHP4ZHw/g8LmZoyznm75YoAmOOEYUP7yUfdKUrsQiY0O1+i8V4/Iy+BeDf9PKJjk5gMMeM+3dOJiDEWQSBfu1PahhxY+H8nwLxDKeGMeTiZeMRkGScsuQZJGOyUpaRB7dsQPSw/NcrxLDyePgxjw/iYMmKVnLh8yPmQr7GSJkb9Zbr+D7/hsD/7e8d/8Xgj6ZS/n6H6n4zy+Nx8Hg0v9O4WQT4Ecm2X6iMYmU5btuzNHqdbluOvV/NuRljmzZMkMccMZSJGOBkYwH8MTIk0PV+1/EUZfovAZ17T4dGIl2bozNi+8WH4EgjqCO3XuPags95VnvLCQmz3lWe8sJCbPeVZ7ywkJs95VnvLCQmz3lWe8sJCbPewkgSSBJIEkgSSBN76dzN69iFomn0YnR80Efe7Rnoh6VuEnnOS61aynaHRHVSeeM6+roZghDE3bMdHMn6q0PQCeTezvQ0k2i4bmwmh1NXDe13oaXq3kdHk3N9yGEnJ0Jc0CSQJJAkkCSQJJAkkCSQJJAk2CFU3C7EK9Xsnys8+Pj40skjixTnOEOyMp1uPzp5T+9m9Sh08bl5+HM5MGSWOUoTxkjthMVIfMPGz39GEPY8P8T5vhc5S42U494qcSBKEx3ShIGJb8nxTk8oSiRhxCX2hgw48O7/MYRBI9CafHsX87SFdX2cHieTDxzxZ48WfCZbhDJH7MqrdGQIIfH0+TRDszcmeaMYUIQhZjCP2QT1PeSe8vtYfGs0OJHh5MODkYoEnH5sSTjJ67SCC/MpD2eL4pyeHyo8rCYwnGwAIjZtPWO3ueweOcqHKjycUcOCUZbtuLGIxkf6h1P1fmkh7OXxPPm5H6jJHFKQluEdgEBK7vbGvvbc/xTL4lkOXPDCckgAZxhtOnToafESHqeH8/P4byI8jAQJAEVIXGUT1iR3F05fP/VGW3j8fBu+15UKv5kmvk+OkCSQJJAkkCSQJJAkkCSQJJAkkDNsN9NEIsqyzoq/chphzZePlhlxTljyQO6M4mjEjtDmZSJJJ1OpPquwsHoEOifJzZY445JynHFAwxg9IRJJqPpZJeY6oth2ofRx/EPiscMcP6qU4QFRGSGPKYj+mWSEpD5F8HJmy5pmeScskpdZSNyPxJ1c/3sIXhlnCYnGRjKJ3RlE0YnsII7R3vrZ/F+dySZZcwlMjacnl4o5ZCqqWWMBkOmmstXxi0Q6cHIzcbLDLhySx5IS3RnE1IHvBfT5njHP8QBHIzmd/aqGOG7/P5cY7v+K3w0h7mLxnxLBxv0uPl5oYezGDpG/4TW6P/CQ848S5seMeKOTmGAyMziEyImUupNam+46PlpD28Pi/iHHxHDi5M8eKX2scRERl2e4bal87fIyTlkkZS1J7gB9wADmkPoMHjfiPG4/6XHyD5INxxyhjyCJP8HmQkY/8NPhzyTyyM5ylOR6ykSSfiS5pAkkCSQJJAkkCSQJJAkkCSQJJAkkCZSEJsqQhM0zSFWbZpikIYbUqQi2bZphBatUqQWrZYpCLVphAkkCSQJJAkkCSQJJAkkCSQJJAkkCZZAvQdqFU+4eFHDLHHPKjOtB2W48vh/ps/l7tDREvQoeSn6XN4ZDFixZvNBjPqe5tDgYORhnLBkJnAWYkdQh8wn6DhcCHLhkO+pYxe3vfKhjhLLsJIF0hyJ+mxeH4MvI8gZta619z536aA5PkykYjdVoeUn2OfxBw8vl7jLtv0YPHw+QMu82TQjSHkJ9o8OODy/OlW/UAdabcnhR4+eEDP2TAIl6FDw0+54hwo8OUQJbtwsHspxHHwnAcu8gjTbXVDyUkgSSBJIEkgSSBJIEkgSSBJIEkgSZQhMvtcDDw5Q5OXlZa8nHeLADUs+SWgju7IjrKta6IeIn7HiQwc7w7xDfx8WPLxccM2LLjBjKt4jKE9SJCjoTr6r8PY+FyObh4/J45zedvjuOQiMDtJBEIgX07ZfJD45P0GPl8fhTMYcTj8kRJEp8kSkZ0fyxE4xgO7rLvL3+M4ONxs/E5HGxRji5PHhyPImZSjEkkShdiW2xpqh8gn7Xxvj8aOHh8nh4IYuPycd6GcpxzR0njlKUpdOzTsfLx5cEODknPiYJ5DkjjwzPmCtsbySlEZBGVXADTrJD55P2/Iw8XP4Nj5nG4uLHkx5Th5dHITEkezJASmRES7dDqW3hfH4/N8O5ojxMcuXxoRywmfMInjv3gxExHeBdaa9yHwyfX8O8uXJhHJixZMZluyb93txxBlMgxlEiogvbxo8DlZ+Rlz7eJhxY5Tx4MZluykH24hORkbP5pfRD5tP2Xh8ePz+N4hiycfDCeHjT5GHLjEozicZFwJ3HdEg/msungeHi87HyeNLjYp8sYpZOLORye+UdTjkBMAmvs6fFD4lPpcT3cmEDhxz8ycYmExLaLlr9mUSK+OjHOy4M3ImePhhgxCRGOMTInbehkZSkSSEPOSSBJIEkgSSBJIEkgSSBJIEkgSSBJISgmQhqA67dGsXoQxEW21uxaFdjUxdbYtDLa32NSXSMkK7Gm16rcpIY7W+xB1Qz2OZi9FuZQ5iHN1LkUDDLCBJIEkgSSBJIEkgSSBJIEkgZYZQhsLsU1dYS2kS7iEPSOLJvhLPIg6VfWnv8AGv8AnQ/8OP7GnK5+HkGE/KqYAHpo58znQ5Qh/d1IAAlI6uUf/tvH/wAxa+D6Tzf+FJ5svMx5ONDBsI2dC04PMhxNxMdxlExQz4XJPF5In2E1L4F9HmcYYOScg+xIb4/N+dyGJkTHvt9jPypS4mPFLqO3tpK8zHnljzDKDqJW/T8/AM2TFyofZyAGXoQ/HPsQ5848WXHqwToe5D3uYB4jxoZYD34zsl8O9+Y5B1jjH5B97vw+dLijIALExVPmbzu3etoejLHkO2WaRHSr60+p4x//AM9f9mHDk8/DyIwJxe+IA9NGnK8QhyceOPlgSjGrQ9Ef/cOBXXJg6d5i/O5jtjHH3an4vV4fyJYMpkOlHcOx4jlBzb5Cxusj0Q5WH0OXmxZcm7HDYK6PnoSwywgSSBJIEkgSSBJIEkgSSBJIGWGyQfZ4fAPJw8nkSJji4sYyntFzkZGoxiOg7zI6Ad74wfS4nP5PAlM4Mpx747ZioyjIf1RkDE/RD6fwv38Hxfy8OyP6Ue65SlIjICQZaDQa1GIeD8Ogx8Y4Vgj3k6js2S1fMxeJ83Dknlx55xnOJgSK+ydaiK2x16bQKccHP5XHyHLjykZD/wCoRGU/lKYlIfIoceX/AJk/88v2l+p8a/8AL+Ef/AR/78n5ueeeTJ5stpl1J2QAJ7zERET8w9efxDlcqEYZsm+MBULhjGwd0SIgxHoEj6DweQ53F5PhUzrkBz8Unsz4xrEf546PzPKuBhg6eTHbIf8A6kjun8wfb/wunBkcWcZwTH9P/e2O+P2R/wAUiB8CXzpEyJkdSSST3k9Sh9Z+H+RAcjJw8x/uOdA4J/0zP/Ln8RLT5t8WfJ+H+Vgxn7ePKZ8mI/NE3AQ//juY/wA78gDtII0I1B7j3u2bNk5GSeXLIznM3KR6k96V9V4rw4+Fz5PlkGHKI/Tkf/48qySI+e3H8LfE4Hh8uaORPdtx8bEcuQgbpEDpGA0sn10HV4cufLmGMZJmYxQGOF/lgCSIj6u3E53I4Mzk4+Q45EbToCJRPZKMgQR8Qh9T4JU4+IjFgIj+g5A3kynMnT27tI/KMQ/I8bPl4WfDyMdxnjkJx6i6P7D0L2w8U5mPP58M8o5Nso2BEARl1EYgbB8h1fNyZZ5ZGeScpyPWUiSfqUr7TxbDjw5ZeI4NMPMxb8P9OXL7csfjAbz6Eh+KjiyShKcYTlCFbpCJMY303EChfq9/KyTji4/GMiRiEpmPZGeapED4R23620xc/k4OPm42PJtxZ68yND3V6kWPWkPNTKQhJIEkgSSBJIEkgSSBJIEkgSSEJtTKRVskhvEum55GbQ6dzXc4WrSN7VuYSVJKBpzYQ6N7UycUhuC33PJbYFK3tW5tSUJaMMIEkgSSBJIEkgSSBJIQykgSSEMplAkymUMpIEykITLCHrS4JxxjkM4bTr11fPyz3y9B0c7Pe1QMMsIFSZSqvfxuKeTuqUY0L1NPCzZHQodswMETCwZHrTwJJUMpIEkgSSBJIQykgSSBJIQykgSSENmGyRDKZSITLLRCpllCr6XCHDM5frPPENp2nDtsT9RLqHz00dmaeIA48G/y73GU6E5kdLEbAA1oWdTZLwtmGCGGzCEJlIVffynwyEcc8A5M8giLx5RDy9/eZDUxv8ta974KYJkTMmUjZJJJ7yepc26SqMssJUMpIQykhCZSEJlIQmzCEJlIQmUhCZSEMpISykmRhlNBJIEkhLLVIEmGAmWEoy1SVe2rCQJJCUwkDLCQJJAywkCSQJJAkkCSQMsMhCUymsoZTYRMiAAST0A1J+TUQm+yQltMTu6baN33V1RiYmpAgjqCKP0KwM02bRjKZqIMj3RBJ+5CjDLrkxZMRAyQlDcBIbgRcT0IvsWBiwymKhhlIGGWGCEy6zxZMYjKcJxExcTKJAkO+JI1HwTTFJISwkgSSEsJIEkgSSBJIEkgSSBs1bpBMsumUMss0hCbKkKpllIqmySqtW7CFWGzCEMNmGKhJMEMMsJRJJRJIEkgSSBJIEkgSSBJIEkhZJNZSyBbDeHVDsjx5SFsHjkP0vH27NXqliiQh8R5ZdRgkX6fyYumyICHypwSDUYi/VERY8qKHyZxFpsL9ecUHPyIofJmBDG0v0ufDERcePijNg8HYWdhfsTxoOXkQSvkthdhhJfqPIh1WOMN1IfJSxENdhfrcuGILlkwx2JXyu0rYX1sUAZU+t+niEPlvLLp5Jq36zyIAOWSMRA0h8eRTD0ZI6vOgSSBJIEkgSSBJIQ2DDYJEspl0yPr+Ff+f43/AIg/YXyns4mYcbkYsxiZDHLdQ0v5vTx2TfS3tNpb+o+25WKPK5WPk4/t4OVHFniO4ZAIZPpof9zxcniYs3M8Q5GczGLAY2IVukTEUAT0fIweJHBzcvJECYZZSM8d9QTY16WD0LuPFYnPypTwmeHlVvx7qkKFAiXe/Uvl8O/fGbvbZi46a2a7fa9MjccXiA8Pl4xlOHJm8uWORG6M79uvQxsa+j7sPJHjkhjjKMhjn5h02k7I1tA6Cur8nyPEIyhgxcfF5WLBPzAJS3SlO7uRe7/VsA5o5cePMSMJRyDeDuJAAMdNKA+a18vi1sxdJjfx7XEvXE+Lj07ZGE+Jw83Dz5uOcwnxyNxyVU7PUAdPT7315eH4s/MwYsk80onh77lOyCOgBr7I7n5nBzBh4vKwbCTyNtSsVGj2jtfVHjERycefyZVDj+Tt3Cyf4rrp6PPXfwXHLjM8eUxcdNts9PtgYT4nDy8HLn45zCWCUYy8yqnZAsAdO8PbLw/gYcvH4uWWY5suwynEjYNx+zXXXpfZ1fCw8wYeHyePsJOYxIlekdp7u1+0wjLyJ8TPk4uKcoiH/UjMNkYDqZQ094Hxol1454/JjGuvLGufhtk+K56TtbMdR8TyMWDjc+WKQkcOPMBIX7jjsbvdXWr1p/WsP4Q4EvFuZhnPKOJHBx5ceW/U5OT7YXLb7hujOh8H8i8RnHLzOROB3RlklR7x0t+05H4ryZfD+BxoYTDNxZ8eU8+4f3o41nHGqvQkHXtfmeTHPbHblcfbKt8X4axT4Ph0ZGcObz+bkwgk+yGHFKQnLZWpG3v7X0f9B8E5ubneH8GXMhzOFCchkyygcWeWI1OO0AEe7QHTvfD8W/FM+b4hwuZxcP6ccPWGOREgZymZTJoDSegL35PxTwsR5nJ4Xh0uPzebCUMuaWbfCG/7cscaGsjr2avJVMnhfgvC8G4HO5X6uWbl4sojDFKO05B0md1bYR7QCSb9H7LkeCw8T8N8E5HJnLHwuH4ccnIlDWZGzGRCAFmzRs1oA/lHiHi8eb4Z4bwRilA8IZAZmQInvroKsVT9Nh/GOTjf6XHHhn5fD454/IxSmDDkxkIAmqoEbbjd/S0I8E8G8O8Wh4hyo4eTlGCcRg4GPNAZpQP55zkNflWoI10fkvHOJxuFyvL4+PmYYmEZSxcvHsyY5HqAfzx7pV9X1uN4p4Rgy8oS8Oy+Vlnvwzx5tnJ43S4RyDQwvp0NdbeT8QeOf63lwGOI4sfHxDFjE5nJlkO2WTIftE/2KV6uTwHBy+D4PyeD5m7l5v0vIEpbhDNdWNBQoSlXdT9Hj/C/h/I8Q8SGGPLy8Xw4QgcWKUZZ+RyCDcYyIAjGJ0Pwev8AC2bL4P4Ny+bzIYxxtORwt047p8gCeOowvcL0GoGmvR/P/CPHjwf1mPlYjyuPzh/1EBM48m+yRkhMdJWT8UPvP9A4Xh3N8I5hwczFi5HKjhlxc5h5mLPu/u5GQ0liNWR1r4vx34w/SDxjkR4+PJjlGVZtxjtlOhRxgfZjXYe15OV4vw45+Fk4HCOAcTLHKZZs08uXNKMhICZvaB2aC30OX414TzPFY8/J4bknCcZfqMMs1ieQxqMokAUI93b1Q/PU2kQZSMRtBJqN3QvQX213tUIZSQJJAkkCSQJJCHVzdWpRsw2ayP0+MfqvC5QH2sOaNfCZ/wB5fmH2/DebDhzyeZGUoTiNBXUGwdafT4brNsbXGu0utv0z/wAj6Pn4I58eLFAC+Pmx4ZfCUQ8/K40eby85JkMXGjGFY47pyPdEPn8PxOOHNyMmWMpDLLeAK0kDp1Pc83F5/ly5AyiZhnNyMDU4m+oL7r5PFvjOPivxT6cZZrn5XoK83gx4+PHmh5mzISNuSO2cZDsIfpPCPAuPy+Bk52c8rII5fKGHiQjPKOlzkD2a9j8ty8+LKIRxeeRHrLLMyMj/AJboPveEeIcDiYZRzfruPm37hyOJloyj/BOEjs+dPz/Lx5XjjHTt2z7H1X4f4HhQ8T5mHdk5QhglLH5uARqNe/fHILGSJraQKL8pweD4VysvJPmc+eOEgMOHDg38jJE/mkQDjjR7H3h+KcB8ZlzpceYwy4x4xAMfNMf+0l0iZenc83D8Z8N4vF5fCh+vw4smYZcWbCYR5BjQ/u8hvpfd2PBXV/7Vwx8X43DObN5PJ4880SYxjmhtH2Jggiwer1+A8LwT/V44MeTNy5RxZQfNxQ8mWSN7qBF7QPsnvcf/AHRw/wDUeByvK5AhxuLPBKJMZTJkKBEjL3epNF+P8H8Uh4Z4pHmShKcLyiURW7bkvpelhDyfEI8aPLyjinIcO47TlAEr/NYjpQN16P6Bw/wzwOfDy8GbnSy+T5n6iXHMOIZV9i5ASfg+Zk4v6yWTiRyHDvjMRzbdxN3IHbpRPT0f1Afi3w8c2PM2+IG8Ww4N8PIw+2rxwBAkT61TEfL8fwbw6PheDxDm8nPiE8+TFOOOMZk7SQNmmnSyT2dH0j+FuIPEpcIcjKRm4n6nhy9oMjr7Mgr56Vo/NcrxXDn8FwcCMMgyY+TkzGRrZtmZUBrd69z9AfEs3ivi3hmXw7Bmnk4mHFGUTVkQNTOhI20a1SvEweEcaHhf67mTy4zPlx4+OENouINZJGwT7fdXwfpsX4Qwz8S5vGObKMOHFilhye25zzD2ROldQejwfjTl4p8vHwcFDFxRIyEennZZbp/MX+1tyPxVGfD4EMePJHkYZ8eWfIarIONe0A3et9oYPFyeDcfB4bw+TnzTxZuVyZY6rdCGKEiJT2gbyRXQd77mb8N8PJwuXn4mTnA8WHmbuTg8vFniBZ8qwJD5uHiH4k42fxTgcnDx5fpuHr5M9oJlKRlMiiR3V6h9HN+JuBt8SED4jmPNwzjE55xMcRldQhASqMBfXqlePl/DmPJyvCYcXJkng8QgJb5bd0CNcg0AHtD8h4lh4/G5vIw8eUp4sczCM51ult0J0AHW6f1rwrk5vCvw7PkcrEcc8W/9BKfWX6mFe0daGp+D+U4cnA/RciObHmny5SicOQS/u4j824XqTr2FK8ZJIEkhDKSBJIEkgSSEMpIEkhZlhlrI2GjCQ9GPIMQ9P6w0+KkPa/VtP1RfISHqnkluOWXx0h6x5RezFyb6vzrYSIQ+j5GaJi+TjzmBeIyJaIe2eaWkeWXxkweyeYXGPJINvmMJXsnlkqXLuNPjMJXqYcnut7s3K7n58GkSSh7X6w05fqrfISHXPJueRJAkkCSQJJAkkCSQNg1bhqLMplrKUkgSTQSSBJIQx6MsMEMMsIQwykISTFQwywxpNsJIEkgSSBJIEkgSSBJIEkgdXJ1bEqzLDLWRlhlollhlqCTCVLDLCQYTDFEkhV0x5MmI7sc54zVXCRia7rBDmwwQdTZ1thlqgYZYYraeXJkEYzyTmI/ZEpEiPwBOnycUwxRJJRJIEkgSSBJIEkgSSBJIa7Wdrds7wwz2s7XRluBlt9Vt9XaksDLYxs9XZlYGG31W13arAx2sbXdhmBjtYp1YQypinVqwZpuwxVWGUwQw2YSoTKSoTKQhJlCEykISSBJIEkgdscd1uL14PzfJ1O7O3ZfyvVt5Xr9z0OlPfjHHNcnk+v3NvJ9fuettTeMM1xeR6/cz5Hr9z3Uqbxi5rh8j1+5jyPX7nvpUuMM1weT6/cx5Pr9z301pnGJmuDyvX7mPK9fue6mlM4wzXF5fq18v1ewhpTnBmuTZ6tdr000IcYay56Yp2IaOW2VJswxVWGyYqqZYSiZYQJJAmUhCSQJlhAkkD2jF6vE+uHprMue1xhz+V6/c38n1+56A6PXjHPNcvkf1fc28j+r7nsAbU64wzXF+n/q+7/ez+n/q+57qbU64Rc1wfp/6vuX6f+r7v976NKm8IZrzv0/9X3Mfp/6vufRpilwhmvO/T/1fc18j+r7n0aaU54QzXn+R6/c18n1+576cy54xM1xeV6tPL9XsLQuOMM1ybPVrs9XpLmXGGssNrWnVqXLbOmGzDFVYbMFioSSUZYSBJIEkhLCSBJIEkh1spl6uaUyy1UMplCEyy0Vat2GCrDdqxFGGzDBRhuwxWbDYsMFWGzDFQwmWCqZSaQkkCbMIQkkCSQJJAkkD2YPzfL97xvdx/wA3y/e717xnbs7g3QbvqcEN6ZAbulVpmmzNOsKoxTpTFLAzaOzWmYGLR3pzLlliXMu7m4oxc3enIvOqyLm6tC4bjNo6NHLSqScqhhs1TQkyhDKYQJJAkkCSQJJA+yHxn2w9dPblv6WDoGodH0OSwbhgOj0jRTLLanWFQm9KnWFZsOlMUwZFo6tCHLLFoXZzLzRiXMupcy4qMnIuxcy861GJaOpcy4rcZtWxauWkJJyqGEymkMphCUwkCSQlhJCWEkCSQ7WUy9nNLLLLVQmyaKpsmqqw2TEUYbJyKNW7ViKNXQtO1yKtW7ViqJswWKoymWCibMJpCZSEJlIQmUhCTKEJswhCZSEPfxvzfL97wPocX83y/e70/KM7dnoh0DUOofZHEbMhs9GkU2bMusKpTDo1Qzpq7NCHKMS5l3cy4rLEuZdi5lwjEubsXIvOjFoXVoXm2xal0cy4bVYbMMVVhu1YqEykqEmUITZhCEykITKQhJlCH3A+G+6Ht4/blv6XDqHMOwD6Y5rB0ahuHpGlmzDd2omWXSqNXRqwZuZdS0cVliXMuxDmXnWWJci7FyLzqMi5l1ci86rMuRdi5POtxmWrctKctoYZLDlVWWaYTQwmUITLCBMpCEykISZQhJIdzZq2ezCWWGzoGWU1RNmEKJswhRhu1coq1blq5RRq6NGCrVs1cqqmWEKplhyqKTYlqlQkkqWGUhCSQJJAkkCSQPocX83y/e+e+jxfzfL9700/KM7dnph0aBu+yOS4dGgdHoqWWWQ6VVNmGjNqXRo5oyaF0aF51liXMurQvNli5l2cS4qMi0LoWjybjItC6NHLbNhsnLSrVu1YqEmyVVMsIEkgSSBJIEkgfdfCfdD28fty39NQ6OYdA+mObUNw0DoHpGl2zRu9Glkk6VDDZo5RQtHRzLiozLmXQuZedZZFyLqXIvOssy5F1LkXnVULk7FyLzbjNo3auW1WGxauVGGUlVZSSjCSEphISwkgSSBJIdzZq2ezCzLVtboWplratqrJi2LQMMsIQwzbDlFWGWrlENW1tbYKtW9tC5VFMM2wlVSTkCwrSaKYbW1QlJIGGVaBhlhCUlaEMq0hD6PF/N8v3vnPocX83y/e9NPyjO3Z6gdXEOofZHJoHRyDpb0VdlrbNulWaq2toGhb2525RRoW7QlxUZlzLcubzZZuZdLcyXnRmXMuhLk82ooQ0Le2hcNqMMlhjQw2YYqqZKSoTKQMMpAwywhKZtWhVMpCH3A+G+0Htp7ct/TYOocA7W+hyah0cnS3pGmjZzbO2mitomizVNUItqWWhcVFHNu0LzrLMuRdS5lxUZFzJdC5F5VYzcy6lz7XDpGZaslOWlWGWXKs0yUmkJsu5CqbBhCEyghCbKkKpnsSEJJDuZasvVzWbBo2dKlt2NGWiyprbNoGGFaE0wWLYcgxStrbEQwmLcqNKZtrbBCphWxSmEmCqSTQkkCSQJJAkkCSQJJA9/G/N8v3vA9/G/N8v3u9PyjO3Z6YdA4tw+xxauji3t201bONtrdC6aWxaEtWLYtyDkWxLnbhkLkW1uZLioq5FuS5kvOipci6EuRLhuKtSy1JcNoLVlhioYZYYokkokkCSQJJAkkCSQPsB8d9YPXT25b+mzoHEN3vHJu3cQW7tWwLZyttbrKtFbW0S6yqzDW2LZkC0ZJaW5yiHMt7cXDKC5l0JcyXFGZc3S3F5tRUtG5LVw6Miwyw5aVZYYYCSTQkkCSQJJAkkCSQJJDrbNGz0c2jLm2aLs9jmrarTualqkLJqwhZhqxbEW72rDVgsWvawxbFWa9nyasMBn+TVhirdpapqxUht2tElSmEhagmrKFqVNEhegw1SF61a9jCQt3JqkJL2cf83y/e8T2YPzfL97vXvGduz0XQOALoC+pwbd7ZxttbpW7LjatuVbNGlsWsjVo0ti2IloWLakuUC5q2hLige1zRLW3moXIs25uW4MVoxbW3LQwmCxVqtr2JMaKZpqygZphWhNKmLVoTSphWhNMdqtWgpUrYQPph8x9B3q57t3Rwdbe2XFq2DlbYF3kbNnLcrdK1VtLYtZGjDXc1tCzRW1JYg0KtoS4yILQsktLcVUORdLcrcNoaNra3q5bUYbNWKUw2JtgsVVMs3olQqZvtVoRTDa2bQqqZv9y0QikzbCBhtbCEJJDpZasu2FmWrLUaBdjmmjXuYLRIXC7GjCFiwGrDBfT72Oz5NGGKLtasMF9Pva9jDDFX0aHsYTBLHY1SaW7mf5NEhfvY7GqQN+0tEhexbXsYSBJIEkgSSB6sPb8nlenF2/J1r3Z27O5s4t7e7ztrbOLNu8q6U4WzbcjYNLaWxayNmrlbW2ZFiV2NLaW5yi5/m5ya21cKlr2NWhLltbt+rRho4bX/AN7kywxVu1H9zVqxVwGKFMMJV+3o1LCQnsLbsaJC57Gp6sJAkkCSQJJA9rxPWC6jGzW29uLd6Zcm1tw4W3BdZRsy5bmbdZRoy5mTALcjRNNzW1kWthrbBk5yLORLO5zc5awktVbQm3LQWjNtCXDQWo1ZJasaGKZBYLAoqmbYtNIphsDTVCWaYvozZQVq1bW1QJJAkkCSQJJDZs0ZdMLs20ZaLWwwkL2miQvbFtUgTDCFra2wwwSwWExU21TCBMtWKJJKJJAkkCSQJJAkkCSQJJA74+1wdYdrZ3ZvZ1twXC3aMTLo9XLC9s25nQ0xbcstrZtxtluRratyYtZGttSXO2LWRe2ttWrnKrktGrS2NYWtomrlpJLRMOWhMJgMJJoSSBJIEkgSSBJIEkgSSB6HndWxmtQW7i2t0w2ZcrZt0jW27hba2s4aWy5WrWRpbFtLYtZMLWmlsWxVmrW2LY0ktWCWtuWgtUmKhJMBqklEklEkgSSBJIEkgSSBJIEkhdlhNYWTVlosmqQsmEhLDCQlhhISwmGKlhMIGU1YCSTQkkCSQJJAkkCSQJJAkkCSQOkXNvFqVtb2YjoXhTph1TPuLnblbNtTDVlytm2o0YaWxaGlsW0ti2GFmttUxoYYYYqWqYYokkIYSYokkokkCSQJJAkkCSQJJAkkDdo2alWt6D9kED+bzM2Wstoiy6CI9ez73lttZ70OkRHr2/cuyPXq4idMbj3lqOmhf1+5zlQOjlatZMPQhW0aPDboMtCqcLQsw1thgs1thhKlhMMUYTLAYYSUSSUSSBJIEkgSSBJIEkgSSBJIWSYTKWWrLRKYSEphISmEgSYQlhlMBhhJRJJRJIEkgSSBJIEkgSSBJIEkgSSBsGrKRdloy1F00Zai6aMoWTW2LQuw1SE2wwwhKYTFGGWGCWqSUSSUSSBJIEkgSSBJIEkgSSBJIGzVlIlJJEphNEphIWVtUhKYSEphISwkwEwkDCSaEkgSSBJIEkgSSBJIEkgSSBJIEkgZYSRZJMRCZTRCZTRDKTAYZYQMJJRJJRJIEkgSSBJIEkgSSBJIEkgSSBJIGWGUJTCaylJIGWEhLCSBJIGEkCZYYISSaEkgSSBJIEkgSSBJIEkgSSBJIEkgSSBlhJEssMpBJMBJIEk0EkhCYSUSSUSSBJIEkgSSBJIEkgSSBJIEkgSSBJIf/9k=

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
/bin/zsh -lc "jq '.chunks[:4]' 07-outputs/acceptance-01/day01/v1/caption-schedule.json && jq '{w:.words[:6],p:.picked_takes[0]}' 07-outputs/acceptance-01/day01/v1/edl.json && sed -n '208,284p' 03-pipelines/qc/checks.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 5 in 0ms:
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
  },
  {
    "first_s": 2.597,
    "i": 2,
    "in_s": 2.537,
    "last_e": 3.387,
    "late_by": 0.0,
    "nominal_in": 2.537,
    "out_e": 3.527,
    "out_s": 3.387,
    "text": "Three friends."
  },
  {
    "first_s": 3.587,
    "i": 3,
    "in_s": 3.527,
    "last_e": 4.42,
    "late_by": 0.0,
    "nominal_in": 3.527,
    "out_e": 4.56,
    "out_s": 4.42,
    "text": "One company."
  }
]
jq: error (at 07-outputs/acceptance-01/day01/v1/edl.json:1181): Cannot index object with number (0)

exec
/bin/zsh -lc "jq -r '.[]? | objects | to_entries[]? | select(.key|test(\"whisper\"))' 02-stack/versions.lock.json && rg -n 'ggml-large|MODEL_PATH' 03-pipelines/cut/timing.py 03-pipelines/cut/common.py 02-stack/versions.lock.json && cat 05-brand/lexicon.txt" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{
  "key": "whisper-cli",
  "value": {
    "version": "1.9.5_2",
    "policy": "exact",
    "probe": {
      "kind": "realpath",
      "exe": "whisper-cli",
      "regex": "whisper\\.cpp/([^/]+)/"
    },
    "files": [
      {
        "name": "model_large_v3_turbo",
        "glob": "~/.cache/high-frequency/weights/ggerganov/whisper.cpp/*/ggml-large-v3-turbo.bin",
        "bytes": 1624555275,
        "sha256": "1fc70f774d38eb169993ac391eea357ef47c88757ef72ee5943879b7e8e2bc69"
      }
    ],
    "role": "word-level captions; model large-v3-turbo"
  }
}
02-stack/versions.lock.json:25:        {"name": "model_large_v3_turbo", "glob": "~/.cache/high-frequency/weights/ggerganov/whisper.cpp/*/ggml-large-v3-turbo.bin",
# Lexicon: words the speech-to-text model must spell right. One term per line; the captioner passes this file as the whisper initial prompt and the QC gate uses it to fix transcript errors in technical words. Add a term the moment a caption gets it wrong.
Claude
Claude Code
Anthropic
OpenAI
Codex
Gemini
GPT
Opus
Sonnet
Haiku
agent
agents
subagent
multi-agent
orchestrator
orchestration
prompt
context window
token
tokens
LLM
MCP
API
CLI
repo
repository
commit
branch
merge
pull request
PR
CI
deploy
deployment
build
bug
refactor
terminal
localhost
HyperFrames
GSAP
FFmpeg
Whisper
Higgsfield
Seedance
Plane
Slack
GitHub
Supabase
Vercel
Next.js
TypeScript
JavaScript
Python
Node
npm
JSON
HTML
CSS
SQL
OAuth
webhook
endpoint
Shopify
Instagram
TikTok
Reels
Edits
build in public
building in public
Zero Sum
ZeroSum
Zero Sum Solutions
Devin
Alex
Meagan

exec
/bin/zsh -lc "python3 -B -c 'import pathlib, json,statistics, re, math; root=pathlib.Path(\"07-outputs/acceptance-01/day01\"); norm=lambda s:re.findall(r\"[a-z0-9]+\",s.lower()); ts=lambda t:sum(float(x)*60**i for i,x in enumerate(t.split(\":\")[::-1]));
for p in (root/\"v1\",root/\"v2\"):
 qc=json.loads((p/\"qc.json\").read_text()); doc=json.loads((p/\"edl.json\").read_text()); blocks=[block.splitlines() for block in (p/\"captions.vtt\").read_text().strip().split(\"\\n\\n\")[1:]]; caption=[w for block in blocks for w in norm(\" \".join(block[2:]))]; heard=qc[\"final_words\"]; w=doc[\"words\"]; print(p.name, \"VTT matches transcript\", caption==[norm(a[\"w\"])[0] for a in heard],len(caption),len(blocks),\"positive cues\",all(ts(b[1].split(\" --> \")[1])>ts(b[1].split(\" --> \")[0]) for b in blocks),\"max rows\",max(f[\"rows\"] for f in qc[\"caption_frames\"]),\"min measured contrast\",min(f[\"contrast\"] for f in qc[\"caption_frames\"]), \"last words\",caption[-5:]); print(\"last heard\",heard[-1], \"first\",heard[0]); print(\"edl\",w[0])' " in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
v1 VTT matches transcript True 62 20 positive cues True max rows 2 min measured contrast 4.74 last words ['what', 'should', 'we', 'build', 'next']
last heard {'chunk': 0, 'e': 20.44, 's': 20.02, 'w': 'next?'} first {'chunk': 0, 'e': 0.54, 's': 0.235, 'w': 'Nothing'}
edl {'e': 0.527, 'heard': 'Nothing', 'kind': 'equal', 'line': 'L1', 's': 0.237, 'src_e': 26.16, 'src_s': 25.87, 'take': 'L1-t2', 'w': 'Nothing'}
v2 VTT matches transcript True 62 20 positive cues True max rows 2 min measured contrast 4.71 last words ['what', 'should', 'we', 'build', 'next']
last heard {'chunk': 0, 'e': 20.34, 's': 19.92, 'w': 'next?'} first {'chunk': 0, 'e': 0.54, 's': 0.235, 'w': 'Nothing'}
edl {'e': 0.527, 'heard': 'Nothing', 'kind': 'equal', 'line': 'L1', 's': 0.237, 'src_e': 26.16, 'src_s': 25.87, 'take': 'L1-t2', 'w': 'Nothing'}

exec
/bin/zsh -lc "ffmpeg -nostdin -hide_banner -nostats -i 07-outputs/acceptance-01/day01/v2/final-9x16.mp4 -vf 'blackdetect=d=0.1:pic_th=0.998:pix_th=0.04,freezedetect=n=-60dB:d=0.6' -af 'silencedetect=n=-50dB:d=0.6' -f null - 2>&1 | rg 'black_start|freeze_start|silence_(start|end)|frame= '" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "ffmpeg -nostdin -hide_banner -nostats -i 07-outputs/acceptance-01/day01/v1/final-9x16.mp4 -vf 'blackdetect=d=0.1:pic_th=0.998:pix_th=0.04,freezedetect=n=-60dB:d=0.6' -af 'silencedetect=n=-50dB:d=0.6' -f null - 2>&1 | rg 'black_start|freeze_start|silence_(start|end)|frame= '" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 1384ms:
[Parsed_silencedetect_0 @ 0xa2b431bc0] silence_start: 20.660458
[Parsed_silencedetect_0 @ 0xa2b431bc0] silence_end: 21.8 | silence_duration: 1.139542
frame=  654 fps=447 q=-0.0 Lsize=N/A time=00:00:21.80 bitrate=N/A speed=14.9x elapsed=0:00:01.46    

 succeeded in 1384ms:
[Parsed_silencedetect_0 @ 0xcbf00a1c0] silence_start: 20.760458
[Parsed_silencedetect_0 @ 0xcbf00a1c0] silence_end: 21.9 | silence_duration: 1.139542
frame=  657 fps=449 q=-0.0 Lsize=N/A time=00:00:21.90 bitrate=N/A speed=  15x elapsed=0:00:01.46    

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "jq -r '.[]? | objects | select(.role?==\"source-footage\")' 07-outputs/acceptance-01/day01/v2/manifest.json && rg -n -i 'rehearsal-session.mp4|rehearsal-audio.wav' data/assets.jsonl | cut -c 1-480 && jq -c '.checks[]|select(.id==\"hook.first_frame\" or .id==\"hook.first_word\")|{id,value}' 07-outputs/acceptance-01/day01/v1/qc.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{"id":"hook.first_word","value":0.235}
{"id":"hook.first_frame","value":"p=0.78"}

exec
/bin/zsh -lc "whisper-cli -h 2>&1 | rg -i 'stdin|no-gpu|no-prints|no-timestamps|threads|language|flash|prompt' && rg -n 'def whisper|whisper-cli|argv|lexicon_prompt' 03-pipelines/cut/timing.py 03-pipelines/cut/common.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
  -t N,      --threads N            [4      ] number of threads to use during computation
  -tr,       --translate            [false  ] translate from source language to english
  -np,       --no-prints            [false  ] do not print anything other than the results
  -nt,       --no-timestamps        [false  ] do not print timestamps
  -l LANG,   --language LANG        [en     ] spoken language ('auto' for auto-detect)
  -dl,       --detect-language      [false  ] exit after automatically detecting language
             --prompt PROMPT        [       ] initial prompt (max n_text_ctx/2 tokens)
             --carry-initial-prompt [false  ] always prepend initial prompt
  -ng,       --no-gpu               [false  ] disable GPU
  -fa,       --flash-attn           [true   ] enable flash attention
  -nfa,      --no-flash-attn        [false  ] disable flash attention
03-pipelines/cut/common.py:4:reaches ffmpeg, whisper-cli, tesseract or HyperFrames. Standard library only: heavy pixel work goes to a `uv run
03-pipelines/cut/common.py:54:def sh(argv: list[str], *, timeout: float | None = None, check: bool = False, **kw) -> subprocess.CompletedProcess:
03-pipelines/cut/common.py:57:    r = subprocess.run(argv, env=envsafe.tool_env(), timeout=timeout, **kw)
03-pipelines/cut/common.py:59:        raise CutError(f"{argv[0]} failed (exit {r.returncode}): {(r.stderr or '')[-400:]}")
03-pipelines/cut/common.py:80:    for name, argv, rx in (("ffmpeg", ["ffmpeg", "-version"], r"ffmpeg version (\S+)"),
03-pipelines/cut/common.py:83:        r = sh(argv, timeout=30)
03-pipelines/cut/common.py:86:    real = os.path.realpath(shutil.which("whisper-cli") or "")
03-pipelines/cut/common.py:88:    out["whisper-cli"] = m.group(1) if m else "not found"
03-pipelines/cut/common.py:95:def whisper_model() -> Path:
03-pipelines/cut/common.py:98:    pat = os.path.expanduser(lock["tools"]["whisper-cli"]["files"][0]["glob"])
03-pipelines/cut/common.py:105:def lexicon_prompt(root: Path | None = None, limit: int = 700) -> str:
03-pipelines/cut/common.py:122:def whisper_words(wav: Path, *, prompt: str = "", workdir: Path | None = None) -> list[dict]:
03-pipelines/cut/common.py:123:    """Word list [{w, s, e, p}] in seconds from whisper-cli large-v3-turbo (DTW token timestamps, one word each)."""
03-pipelines/cut/common.py:126:    argv = ["whisper-cli", "-m", str(whisper_model()), "-f", str(wav), "-l", "en", "-ojf", "-of", str(stem),
03-pipelines/cut/common.py:129:        argv += ["--prompt", prompt]
03-pipelines/cut/common.py:130:    r = sh(argv, timeout=1800)
03-pipelines/cut/common.py:133:        raise CutError(f"whisper-cli failed (exit {r.returncode}): {(r.stderr or '')[-300:]}")

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'from pathlib import Path
import io,wave,subprocess,json,os,glob,re
cfg=json.loads(Path(\"02-stack/versions.lock.json\").read_bytes())[\"tools\"][\"whisper-cli\"][\"files\"][0]
model=sorted(glob.glob(os.path.expanduser(cfg[\"glob\"])))[0]
lex=\", \".join(s.strip() for s in Path(\"05-brand/lexicon.txt\").read_text().splitlines() if s.strip() and not s.startswith(\"#\"))[:700]
for ver in (\"v1\",\"v2\"):
 p=Path(\"07-outputs/acceptance-01/day01\")/ver
 raw=subprocess.check_output([\"ffmpeg\",\"-v\",\"error\",\"-nostdin\",\"-i\",str(p/\"final-9x16.mp4\"),\"-vn\",\"-ac\",\"1\",\"-ar\",\"16000\",\"-f\",\"s16le\",\"pipe:1\"])
 wav=io.BytesIO()
 with wave.open(wav,\"wb\") as f:
  f.setparams((1,2,16000,0,\"NONE\",\"not compressed\"));f.writeframes(raw)
 x=subprocess.run([\"whisper-cli\",\"-m\",model,\"-f\",\"-\",\"-l\",\"en\",\"-ng\",\"-np\",\"-nt\",\"--prompt\",lex],input=wav.getvalue(),capture_output=True)
 print(ver,x.returncode,x.stdout.decode().strip(),x.stderr.decode()[-350:],flush=True)'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'from pathlib import Path
import hashlib,json,statistics
for v in (\"v1\",\"v2\"):
 p=Path(\"07-outputs/acceptance-01/day01\")/v
 render=json.loads((p/\"render.json\").read_bytes());qc=json.loads((p/\"qc.json\").read_bytes());edl=json.loads((p/\"edl.json\").read_bytes());offs=sorted(abs(a[\"s\"]-b[\"s\"])*1000 for a,b in zip(edl[\"words\"],qc[\"final_words\"]))
 print(v,len(edl[\"cuts\"]),len(offs),round(statistics.median(offs)),round(offs[58]),hashlib.sha256((p/\"final-9x16.mp4\").read_bytes()).hexdigest()==render[\"final_sha256\"]==qc[\"sha256\"],render[\"audio_provenance\"][\"synthetic_master\"][\"generator\"],render[\"audio_provenance\"][\"r\"],qc[\"caption_frames\"][-1][\"t\"])'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
v1 6 62 7 17 True macOS say 1.0 20.428
v2 7 62 7 17 True macOS say 1.0 20.328

codex
Both renders use a drawn terminal replay with macOS text-to-speech. Section D requires real rehearsal footage. I’ve measured both audio mixes and am checking the caption transcript directly against the rendered speech.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "whisper-cli -h 2>&1 | rg 'output-(txt|file|json)|stdout|prints' " in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
  -otxt,     --output-txt           [false  ] output result in a text file
  -oj,       --output-json          [false  ] output result in a JSON file
  -ojf,      --output-json-full     [false  ] include more information in the JSON file
  -of FNAME, --output-file FNAME    [       ] output file path (without file extension)
  -np,       --no-prints            [false  ] do not print anything other than the results

 succeeded in 37459ms:
v1 0  read_audio_data: read 700844 bytes from stdin
OMP: Warning #179: Function Can't set size of /tmp file failed:
warning: '--output-file -' used without any other '--output-*'
v2 0  read_audio_data: read 697644 bytes from stdin
OMP: Warning #179: Function Can't set size of /tmp file failed:
warning: '--output-file -' used without any other '--output-*'

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'from pathlib import Path
import glob,io,json,os,re,subprocess,wave
f=json.loads(Path(\"02-stack/versions.lock.json\").read_bytes())[\"tools\"][\"whisper-cli\"][\"files\"][0]; model=sorted(glob.glob(os.path.expanduser(f[\"glob\"])))[0]; lex=\", \".join(s.strip() for s in Path(\"05-brand/lexicon.txt\").read_text().splitlines() if s.strip() and not s.startswith(\"#\"))[:700]
for v in (\"v1\",\"v2\"):
 p=Path(\"07-outputs/acceptance-01/day01\")/v; b=io.BytesIO(); pcm=subprocess.check_output([\"ffmpeg\",\"-v\",\"error\",\"-nostdin\",\"-i\",str(p/\"final-9x16.mp4\"),\"-vn\",\"-ac\",\"1\",\"-ar\",\"16000\",\"-f\",\"s16le\",\"pipe:1\"])
 with wave.open(b,\"wb\") as w:
  w.setparams((1,2,16000,0,\"NONE\",\"not compressed\")); w.writeframes(pcm)
 a=subprocess.run([\"whisper-cli\",\"-m\",model,\"-f\",\"-\",\"-l\",\"en\",\"-ng\",\"-np\",\"-nt\",\"-otxt\",\"-of\",\"-\",\"--prompt\",lex],input=b.getvalue(),capture_output=True)
 print(v,a.returncode,a.stdout.decode().strip(),a.stderr.decode()[-240:],flush=True)'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "ffmpeg -v error -nostdin -i 07-outputs/acceptance-01/day01/v2/final-9x16.mp4 -vf 'select=eq(n\\,0)+eq(n\\,15)+eq(n\\,45)+eq(n\\,650),scale=240:-2,tile=4x1' -frames:v 1 -c:v mjpeg -f image2pipe - | base64" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 793ms:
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'from pathlib import Path
import glob,io,json,os,subprocess,wave
cfg=json.loads(Path(\"02-stack/versions.lock.json\").read_bytes())[\"tools\"][\"whisper-cli\"][\"files\"][0]
model=sorted(glob.glob(os.path.expanduser(cfg[\"glob\"])))[0]
for v in (\"v1\",\"v2\"):
 p=Path(\"07-outputs/acceptance-01/day01\")/v
 pcm=subprocess.check_output([\"ffmpeg\",\"-v\",\"error\",\"-nostdin\",\"-i\",str(p/\"final-9x16.mp4\"),\"-vn\",\"-ac\",\"1\",\"-ar\",\"16000\",\"-f\",\"s16le\",\"pipe:1\"]); b=io.BytesIO()
 with wave.open(b,\"wb\") as w:
  w.setparams((1,2,16000,0,\"NONE\",\"not compressed\")); w.writeframes(pcm)
 a=subprocess.run([\"whisper-cli\",\"-f\",\"-\",\"-m\",model,\"-l\",\"en\",\"-ng\",\"-oj\",\"-of\",\"-\"],input=b.getvalue(),capture_output=True)
 print(v,a.returncode,len(a.stdout),len(a.stderr),a.stdout.decode(errors=\"replace\")[-2200:],a.stderr.decode(errors=\"replace\")[-1400:],flush=True)'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 43181ms:
v1 0  read_audio_data: read 700844 bytes from stdin
OMP: Warning #179: Function Can't set size of /tmp file failed:

v2 0  read_audio_data: read 697644 bytes from stdin
OMP: Warning #179: Function Can't set size of /tmp file failed:


hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import math,json,itertools,array,subprocess,difflib
from pathlib import Path
for ver in (\"v1\",\"v2\"):
 p=Path(\"07-outputs/acceptance-01/day01\")/ver; e=json.loads((p/\"edl.json\").read_bytes()); a=array.array(\"f\",subprocess.check_output([\"ffmpeg\",\"-v\",\"error\",\"-nostdin\",\"-i\",str(p/\"final-9x16.mp4\"),\"-vn\",\"-ac\",\"1\",\"-ar\",\"48000\",\"-f\",\"f32le\",\"pipe:1\"]))
 cuts=[round(c[\"out_t\"]*48000) for c in e[\"cuts\"]]; db=[10*math.log10(sum(n*n for n in a[t-480:t+480])/960+1.e-14) for t in cuts]; print(ver,len(cuts),\"loudest 20 ms cut window dBFS\",round(max(db),2))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 231ms:
v1 6 loudest 20 ms cut window dBFS -56.94
v2 7 loudest 20 ms cut window dBFS -56.79

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import glob,io,json,os,subprocess,wave
from pathlib import Path
model=sorted(glob.glob(os.path.expanduser(json.loads(Path(\"02-stack/versions.lock.json\").read_bytes())[\"tools\"][\"whisper-cli\"][\"files\"][0][\"glob\"])))[0]
for v in (\"v1\",\"v2\"):
 p=Path(\"07-outputs/acceptance-01/day01\")/v; b=io.BytesIO(); data=subprocess.check_output([\"ffmpeg\",\"-v\",\"error\",\"-nostdin\",\"-i\",str(p/\"final-9x16.mp4\"),\"-vn\",\"-ac\",\"1\",\"-ar\",\"16000\",\"-f\",\"s16le\",\"pipe:1\"])
 with wave.open(b,\"wb\") as w:
  w.setparams((1,2,16000,0,\"NONE\",\"not compressed\")); w.writeframes(data)
 x=subprocess.run([\"whisper-cli\",\"-f\",\"/dev/fd/0\",\"-m\",model,\"-ng\",\"-l\",\"en\",\"-nt\"],input=b.getvalue(),capture_output=True)
 print(v,x.returncode,repr(x.stdout.decode().strip()),[s for s in x.stderr.decode().splitlines() if \"error\" in s or \"processing\" in s or \"fail\" in s],flush=True)'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 2474ms:
v1 11 '' ['read_audio_data: failed to read audio data', "error: failed to read audio file '/dev/fd/0'", 'error: 1 input file(s) failed']
v2 11 '' ['read_audio_data: failed to read audio data', "error: failed to read audio file '/dev/fd/0'", 'error: 1 input file(s) failed']

 succeeded in 46775ms:
v1 0 0 3135  e: kv pad  size  =    7.86 MB
whisper_init_state: compute buffer (conv)   =   36.15 MB
whisper_init_state: compute buffer (encode) =   55.35 MB
whisper_init_state: compute buffer (cross)  =    9.27 MB
whisper_init_state: compute buffer (decode) =   99.12 MB
read_audio_data: read 700844 bytes from stdin

system_info: n_threads = 4 / 16 | WHISPER : VITISAI = 0 | COREML = 0 | OPENVINO = 0 | MTL : EMBED_LIBRARY = 1 | CPU : NEON = 1 | ARM_FMA = 1 | FP16_VA = 1 | MATMUL_INT8 = 1 | DOTPROD = 1 | SME = 1 | ACCELERATE = 1 | OPENMP = 1 | REPACK = 1 | 

main: processing '-' (350400 samples, 21.9 sec), 4 threads, 1 processors, 5 beams + best of 5, lang = en, task = transcribe, timestamps = 1 ...

OMP: Warning #179: Function Can't set size of /tmp file failed:

whisper_print_timings:     load time =   866.24 ms
whisper_print_timings:     fallbacks =   0 p /   0 h
whisper_print_timings:      mel time =    17.81 ms
whisper_print_timings:   sample time =   126.91 ms /   396 runs (     0.32 ms per run)
whisper_print_timings:   encode time = 16674.95 ms /     1 runs ( 16674.95 ms per run)
whisper_print_timings:   decode time =     0.00 ms /     1 runs (     0.00 ms per run)
whisper_print_timings:   batchd time =  5422.85 ms /   394 runs (    13.76 ms per run)
whisper_print_timings:   prompt time =     0.00 ms /     1 runs (     0.00 ms per run)
whisper_print_timings:    total time = 23129.81 ms

v2 0 0 3135  e: kv pad  size  =    7.86 MB
whisper_init_state: compute buffer (conv)   =   36.15 MB
whisper_init_state: compute buffer (encode) =   55.35 MB
whisper_init_state: compute buffer (cross)  =    9.27 MB
whisper_init_state: compute buffer (decode) =   99.12 MB
read_audio_data: read 697644 bytes from stdin

system_info: n_threads = 4 / 16 | WHISPER : VITISAI = 0 | COREML = 0 | OPENVINO = 0 | MTL : EMBED_LIBRARY = 1 | CPU : NEON = 1 | ARM_FMA = 1 | FP16_VA = 1 | MATMUL_INT8 = 1 | DOTPROD = 1 | SME = 1 | ACCELERATE = 1 | OPENMP = 1 | REPACK = 1 | 

main: processing '-' (348800 samples, 21.8 sec), 4 threads, 1 processors, 5 beams + best of 5, lang = en, task = transcribe, timestamps = 1 ...

OMP: Warning #179: Function Can't set size of /tmp file failed:

whisper_print_timings:     load time =   457.71 ms
whisper_print_timings:     fallbacks =   0 p /   0 h
whisper_print_timings:      mel time =     8.99 ms
whisper_print_timings:   sample time =   197.62 ms /   394 runs (     0.50 ms per run)
whisper_print_timings:   encode time = 15924.19 ms /     1 runs ( 15924.19 ms per run)
whisper_print_timings:   decode time =     0.00 ms /     1 runs (     0.00 ms per run)
whisper_print_timings:   batchd time =  6639.12 ms /   392 runs (    16.94 ms per run)
whisper_print_timings:   prompt time =     0.00 ms /     1 runs (     0.00 ms per run)
whisper_print_timings:    total time = 23242.44 ms


hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'ffmpeg -hide_banner -filters 2>/dev/null | rg -w whisper && ffmpeg -hide_banner -h filter=whisper 2>/dev/null' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import glob,io,json,os,subprocess,wave
from pathlib import Path
model=sorted(glob.glob(os.path.expanduser(json.loads(Path(\"02-stack/versions.lock.json\").read_bytes())[\"tools\"][\"whisper-cli\"][\"files\"][0][\"glob\"])))[0]
for v in (\"v1\",\"v2\"):
 p=Path(\"07-outputs/acceptance-01/day01\")/v; b=io.BytesIO(); data=subprocess.check_output([\"ffmpeg\",\"-v\",\"error\",\"-nostdin\",\"-i\",str(p/\"final-9x16.mp4\"),\"-vn\",\"-ac\",\"1\",\"-ar\",\"16000\",\"-f\",\"s16le\",\"pipe:1\"])
 with wave.open(b,\"wb\") as w:
  w.setparams((1,2,16000,0,\"NONE\",\"not compressed\")); w.writeframes(data)
 x=subprocess.run([\"whisper-cli\",\"-f\",\"-\",\"-of\",\"console\",\"-m\",model,\"-ng\",\"-l\",\"en\",\"-nt\"],input=b.getvalue(),capture_output=True)
 print(v,x.returncode,repr(x.stdout.decode().strip()),[s for s in x.stderr.decode().splitlines() if \"error:\" in s],flush=True)'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import re
from pathlib import Path
transcript=\"Nothing works yet. We start anyway. Three friends. One company. We do. Not. Have a name yet. We are building it in public. One short video every day. This screen is our engine checking itself. Every line you see is real output from this machine. Today the plan is simple. Run every check. Then fix whatever breaks. What should we build next?\"
words=lambda s: re.findall(\"[a-z]+\",s.lower())
for v in (\"v1\",\"v2\"):
 s=(Path(\"07-outputs/acceptance-01/day01\")/v/\"captions.vtt\").read_text(); caps=words(\" \".join(t for t in s.splitlines() if t and t[0].isalpha() and t"'!="WEBVTT"));print(v,len(caps),words(transcript)==caps)'"'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
v1 62 True
v2 62 True

 succeeded in 42567ms:
v1 0 'Nothing works yet. We start anyway. Three friends. One company. We do. Not. Have a name yet. We are building it in public. One short video every day. This screen is our engine checking itself. Every line you see is real output from this machine. Today the plan is simple. Run every check. Then fix whatever breaks. What should we build next?' []
v2 0 'Nothing works yet. We start anyway. Three friends. One company. We do. Not. Have a name yet. We are building it in public. One short video every day. This screen is our engine checking itself. Every line you see is real output from this machine. Today the plan is simple. Run every check. Then fix whatever breaks. What should we build next?' []

codex
{
  "rows": [
    {
      "id": "D1",
      "status": "fail",
      "evidence": ["01-plan/SPEC.md", "07-outputs/acceptance-01/day01/v1/final-9x16.mp4", "07-outputs/acceptance-01/day01/v2/final-9x16.mp4", "07-outputs/acceptance-01/day01/v1/inputs.json", "07-outputs/acceptance-01/day01/v1/rights.json"],
      "reason": "Both renders meet the encoding limits, and both proxies are under 1.71 MB. Their shared 215.15-second source is a drawn terminal replay with synthetic speech, which fails the requirement for phone footage of a team member."
    },
    {
      "id": "D2",
      "status": "fail",
      "evidence": ["07-outputs/acceptance-01/day01/v1/edl.json", "07-outputs/acceptance-01/day01/v2/edl.json", "07-outputs/acceptance-01/day01/v1/final-9x16.mp4", "07-outputs/acceptance-01/day01/v2/final-9x16.mp4", "03-pipelines/cut/rehearsal.py"],
      "reason": "All six v1 cuts and seven v2 cuts fall in quiet audio, and neither render triggered black or freeze detection. Both edits use scripted text-to-speech takes, so neither demonstrates cut timing on the required real rehearsal."
    },
    {
      "id": "D3",
      "status": "fail",
      "evidence": ["07-outputs/acceptance-01/day01/v1/final-9x16.mp4", "07-outputs/acceptance-01/day01/v2/final-9x16.mp4", "07-outputs/acceptance-01/day01/v1/captions.vtt", "07-outputs/acceptance-01/day01/v2/captions.vtt", "07-outputs/acceptance-01/day01/v1/rights.json"],
      "reason": "Fresh transcriptions matched all 62 caption words in both renders, including the closing question, for 0% word error. Both caption tracks follow macOS-generated speech, so the required test on recorded rehearsal speech is missing."
    },
    {
      "id": "D4",
      "status": "fail",
      "evidence": ["07-outputs/acceptance-01/day01/v1/final-9x16.mp4", "07-outputs/acceptance-01/day01/v2/final-9x16.mp4", "07-outputs/acceptance-01/day01/v1/cut-sheet.md", "03-pipelines/cut/rehearsal.py"],
      "reason": "Frame zero in both renders shows redrawn terminal text with no face or filmed object. The six-word hook and Day 01 label are visible at 0.5 and 1.5 seconds."
    },
    {
      "id": "D5",
      "status": "fail",
      "evidence": ["01-plan/RUBRIC.md", "07-outputs/acceptance-01/day01/v1/final-9x16.mp4", "07-outputs/acceptance-01/day01/v2/final-9x16.mp4", "07-outputs/acceptance-01/day01/v1/render.json", "07-outputs/acceptance-01/day01/v2/render.json"],
      "reason": "Both two-pass mixes measured −14.01 LUFS on the render, with true peaks of −1.43 dBTP in v1 and −1.45 dBTP in v2. Both render records identify the voice as synthetic, so the loudness targets were met only on audio that fails Section D’s source requirement."
    }
  ]
}
hook: Stop
hook: Stop Completed
tokens used
80,155
{
  "rows": [
    {
      "id": "D1",
      "status": "fail",
      "evidence": ["01-plan/SPEC.md", "07-outputs/acceptance-01/day01/v1/final-9x16.mp4", "07-outputs/acceptance-01/day01/v2/final-9x16.mp4", "07-outputs/acceptance-01/day01/v1/inputs.json", "07-outputs/acceptance-01/day01/v1/rights.json"],
      "reason": "Both renders meet the encoding limits, and both proxies are under 1.71 MB. Their shared 215.15-second source is a drawn terminal replay with synthetic speech, which fails the requirement for phone footage of a team member."
    },
    {
      "id": "D2",
      "status": "fail",
      "evidence": ["07-outputs/acceptance-01/day01/v1/edl.json", "07-outputs/acceptance-01/day01/v2/edl.json", "07-outputs/acceptance-01/day01/v1/final-9x16.mp4", "07-outputs/acceptance-01/day01/v2/final-9x16.mp4", "03-pipelines/cut/rehearsal.py"],
      "reason": "All six v1 cuts and seven v2 cuts fall in quiet audio, and neither render triggered black or freeze detection. Both edits use scripted text-to-speech takes, so neither demonstrates cut timing on the required real rehearsal."
    },
    {
      "id": "D3",
      "status": "fail",
      "evidence": ["07-outputs/acceptance-01/day01/v1/final-9x16.mp4", "07-outputs/acceptance-01/day01/v2/final-9x16.mp4", "07-outputs/acceptance-01/day01/v1/captions.vtt", "07-outputs/acceptance-01/day01/v2/captions.vtt", "07-outputs/acceptance-01/day01/v1/rights.json"],
      "reason": "Fresh transcriptions matched all 62 caption words in both renders, including the closing question, for 0% word error. Both caption tracks follow macOS-generated speech, so the required test on recorded rehearsal speech is missing."
    },
    {
      "id": "D4",
      "status": "fail",
      "evidence": ["07-outputs/acceptance-01/day01/v1/final-9x16.mp4", "07-outputs/acceptance-01/day01/v2/final-9x16.mp4", "07-outputs/acceptance-01/day01/v1/cut-sheet.md", "03-pipelines/cut/rehearsal.py"],
      "reason": "Frame zero in both renders shows redrawn terminal text with no face or filmed object. The six-word hook and Day 01 label are visible at 0.5 and 1.5 seconds."
    },
    {
      "id": "D5",
      "status": "fail",
      "evidence": ["01-plan/RUBRIC.md", "07-outputs/acceptance-01/day01/v1/final-9x16.mp4", "07-outputs/acceptance-01/day01/v2/final-9x16.mp4", "07-outputs/acceptance-01/day01/v1/render.json", "07-outputs/acceptance-01/day01/v2/render.json"],
      "reason": "Both two-pass mixes measured −14.01 LUFS on the render, with true peaks of −1.43 dBTP in v1 and −1.45 dBTP in v2. Both render records identify the voice as synthetic, so the loudness targets were met only on audio that fails Section D’s source requirement."
    }
  ]
}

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
session id: 01a1f6df-759e-7c73-95c5-cc828f87924d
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
- E1 (3 pts): `film-16x9.mp4` (45-75 s), `vertical-9x16.mp4` (15-30 s) and a 1:1 render exist, pass the container and loudness checks of D1 and D5, and carry captions in the safe zone. `scenes.json` holds editable scene sources. Correcting a scene from a reviewer note re-renders with all unaffected scenes frame-identical to v1 (`v2/`).
  proof: `O/product/`, `A/checks/E1.json`; judge: CMD
- E2 (3 pts): Recreated UI is labelled "simplified" on screen. `fidelity.md` maps each shown behaviour to a real capture, build SHA or version and an action receipt, with at least three product states; Jev finds every pair consistent. `claims.md` lists every claim with a person's tick. The film makes no revenue, ranking or result promise (Jev and Sol claim check). A prototype is not shown as a shipped feature.
  proof: `O/product/fidelity.md`, `claims.md`, `A/checks/E2.json`; judge: CMD plus Jev plus HUMAN (claims tick)
- E3 (1 pts): Name and price render only when `name_approved` and `price_approved` are true. The planted-name test (HG7) fails QC on the unapproved path. Canvas-made claims carry a project ID, export receipt and tool trace, or the claim is absent.
  proof: `A/checks/E3.json`; judge: CMD
- E4 (1 pts): At least one generative b-roll clip is used in `O/day01/` or `O/product/`. `generate cost` ran first and its output is in the ledger. Manifest holds job ID, model, credits and prompt. Jev finds no person and no UI in the clip. Weekly credit cap recorded.
  proof: `O/product/manifest.json`, `data/spend.jsonl`, `A/checks/E4.json`; judge: CMD plus Jev
- F1 (3 pts): Six-slide carousel at 1080x1350. 30 words or fewer per slide, text 40 px or more, slide 1 headline 9 words or fewer, last slide a real question, `alt.json` describes the actual image, editable sources included. Panel (vision): passes section 6.3.
  proof: `O/stills/slide-01.png` to `slide-06.png`, `A/blind/carousel/`; judge: CMD plus PANEL
- F2 (2 pts): Three covers at 1080x1920 with the title inside the centre 1080x1350 zone. At 180x320 downscale and as a 160 px centred thumbnail the title is still readable (Jev reads it back exactly) and the event is identifiable.
  proof: `O/stills/cover-01.png` to `cover-03.png`, `A/checks/F2.json`; judge: CMD plus Jev

Finish with ONE final message that contains only a JSON object, no prose before or after, shaped exactly:
{"rows":[{"id":"A1","status":"pass|fail|waiting","evidence":["path","path"],"reason":"..."}, ...]}
Include every row listed, once.

codex
I’ll read the rubric and spec, then check the media, source files, judge records, and signatures for the six requested rows. I’ll use read-only commands throughout.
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
/bin/zsh -lc 'cat ../BRIEF.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
/bin/zsh -lc 'cat 01-plan/SPEC.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
/bin/zsh -lc 'pwd && git config --get remote.origin.url && git rev-parse --show-toplevel' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
git@github.com:ZeroSum-Solutions/zs-agent-business.git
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
/bin/zsh -lc 'ls -l 08-audit/acceptance-01/decisions.jsonl 07-outputs/acceptance-01/day01/' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
-rw-------@ 1 zero-suminc.  staff  25788 Nov 19 18:17 08-audit/acceptance-01/decisions.jsonl

07-outputs/acceptance-01/day01/:
total 64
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

exec
/bin/zsh -lc 'rg --files --hidden --no-ignore 07-outputs/acceptance-01/product 07-outputs/acceptance-01/stills | sort' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'rg --files 03-pipelines/product 03-pipelines/stills 05-brand data 06-templates/video/product-v1 06-templates/stills | sort' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "rg -n '6\\.3|anchor|per dimension|blind|b-roll|safe zone|product film|centre crop|cover title' 01-plan/SPEC.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
35:| 3 | Generative video is b-roll only, never product UI (it garbled laptop text in job `10da2f31-23c1-4de7-8667-0359e395939b`). Recreated UI is built in code and labelled "simplified". |
54:| Judge panel | Four judges, scale 1-10, median 8.0 | Two families, scale 1-5, mean 4.4 | **At least three families, scale 1-5 with anchored descriptors** (3 = understandable with a specific defect, 4 = release-ready with a minor note, 5 = names a moment worth keeping). Pass: each judge mean 4.4 or more, every dimension 4.0 or more, preferred over the matched comparison cut and over all three slop controls. | Astra's anchored scale is clearer to a model. Fable's calibration (a judge must rank 3 anchors above 3 slop controls) and Astra's "remove one ballot and the row must fail" are both kept. |
62:| Higgsfield cost numbers | Seedance 2.0 = 22.5 credits per 5 s | `inventory.md`: Seedance 2.5 = 35 credits (720p, audio) | Both are true for different models. `higgsfield generate cost` runs before every job and its output goes in the ledger. Defaults: Seedance 2.0 for draft b-roll. Weekly cap 300 credits is a starting value, set from measurement by P07. | Never hard-code a price. |
108:- Captions are word-timed: median offset 80 ms or less, p95 200 ms or less. Every cue has positive duration and increasing time. Every caption box stays inside the safe zone in every sampled frame. Font 56 px or more at 1080 px wide. Contrast 4.5:1 or more.
123:**Anti-slop.** Each asset type has 3 slop controls (generic outputs made on purpose: stock hook, vague claim, default template) and a matched comparison cut. The candidate must beat all of them in a blind panel, every time. An asset that cannot does not reach a person.
131:| Sizzle (Hyper Agent) | Rebuilds product UI in code, cuts founder footage in chat | Same two paths on HyperFrames `capture` plus our own HTML. Add a fidelity file, a claims ledger, a truth gate and a blind judge. |
140:phones     weekly  Monday  daily    cut/render  code  blind   person   person    24h/48h/7d  Monday
172:| **Claude Opus 5.5** (medium; high for product film and weekly learning) | Creative director and editor-in-chief: final script pass, take selection, EDL decisions, b-roll placement, all motion and still design, review page and dashboard design, merge of critiques, weekly synthesis. Fresh-context Opus is a blind judge. | |
182:| **TypeSafe Jev** | Every yes/no or ranking: idea gates, hype and promise checks, rules 1-9, hook pairs, inbox routing, frame checks (caption in safe zone, secrets on screen, person in an AI clip, cover title legible), approval-evidence check. | Never generation, maths or dates. Gate on yes/no. Rank by pairs. |
184:| **Higgsfield** | Seedance 2.0 draft b-roll. Kling 3.0 Turbo drafts. `gpt_image_2_6` textures. `nano_banana_2_1` reference edits. `seed_audio` effects only after a person reads the licence. | Weekly cap, then Devin. |
206:| Judge panel | Sol, Carbon, Grok, fresh Opus, Jev | `judge.json` | Section 6.3 |
234:13. QC (below). 14. Judge (section 6.3). 15. Pack and Slack review card. 16. Approve (a person). 17. Hand off (code; section 4). 18. Record the post: the poster replies with the URL and code checks it resolves.
238:QC checks (`qc.json`): container (1080x1920, H.264, yuv420p, constant 30 fps, AAC 48 kHz, duration in pillar range, no watermark); cuts (every cut in silence, no dead air over 0.6 s, `blackdetect` and `freezedetect` empty, no two kept segments with text similarity over 0.8); captions (re-transcribe the render: word error rate 2% or less, offset median 80 ms or less and p95 200 ms or less, no zero-duration cue, last spoken sentence covered, at most two displayed lines, inside safe zone, font 56 px or more, contrast 4.5:1 or more); hook (7 words or fewer, on screen 0.5-1.5 s, first spoken word by 0.4 s, day label present); rhythm (a visual change every 4 s or less); audio (-14 +/- 1 LUFS, true peak -1 dBTP or lower); rules 2 to 8 by Jev and regex; sensitive (zero unmasked hits).
244:**P5 `product` (sales film).** Path A, no speaker: `npx hyperframes@0.9.70 capture <demo-url>` and `agent-browser` read the real product (ZAB-39 demo first). Opus recreates the UI as HTML with our tokens and labels it "simplified". Path B, speaker: about 5 minutes of messy phone footage through P4 steps 1-7; the speaker is the hook and cut-backs. Output a 45-75 s 16:9 film, a 15-30 s 9:16 cutdown, a 1:1 render, `scenes.json` (editable scene sources), `fidelity.md` (every shown behaviour mapped to a real capture, build SHA or version and an action receipt; Jev compares each pair; at least three product states), `claims.md` (a person ticks every claim; narration-to-shot map). A scene corrected from a reviewer note re-renders with unaffected scene frames identical to v1. A launch asset claimed as canvas-made carries the canvas project ID, export receipt and tool trace. Acceptance-01 cannot establish the January 14 canvas milestone. Name and price render only when `brand.json` has `name_approved` or `price_approved` true, set by a person in a commit that cites the decision. Generative b-roll holds no person and no UI.
338:- After one failed review round, run no more serial fix rounds. Run one parallel full-scope escalation audit (DeepSeek V4.1 Flash, Carbon, Sol, Grok), have Opus dedupe and verify against artefacts, fix once, and score the exact revision with fresh blinded inputs.
359:| 14 | Decisions and judging | `A/decisions.jsonl`, `A/blind/`, `A/checks/`, `A/score.json`, `A/astra-scorecard.md` | People, panel, audit |
361:### 6.3 The quality gate
367:**Calibration (per asset type, `04-agents/judges/<type>/`).** 3 anchors (known-good work by top founders or studios, kept as URLs plus our own notes and privately captured frames; internal study only; git-ignored; not redistributed) and 3 slop controls. A judge counts only if it ranks every anchor above every slop control. An invalid judge is dropped from that run and logged. Benchmarks to anchor: Sizzle's founder-take edit at 04:41 (rough-to-finished), Ordinary Folk's "Introducing Spline" film (sales film), and a human-picked creator for pacing.
392:| L1 | The real Day 1 cut (not rehearsal) passes the D-section checks and the blind panel, approved by two people | After 2026-11-23 |
406:- **P2, by 2026-12-13 (Gate C):** product film (both paths), AEO pipeline and tracker, email drafts and gated send, digest, dashboard, learning review and calibration report, Higgsfield b-roll lane, `engine verify --all`, Astra audit, port of the MIT playbooks `100x-marketing` and `seo-growth` from `milind-soni/openmausbot-teams` into role prompts with licence notes, 16:9 and 1:1 re-renders.
409:The build window pulls three P2 items forward because the owner asked for them and the 98 pass mark needs them: the OpenMausBot sandbox pilot, product film path A, and the AEO draft. These are packages P12, P08 and P09.
419:5. P07 stills and b-roll (after P05), P09 AEO and email, P11 measure and learn (after P06), P12 ops and OpenMausBot after P01 and P02.
420:6. P08 product film after P05, P06 and P07.
486:$ME/04-agents/     routing.json, ROUTING.md, niche.md, roles/, judges/ (rubrics, anchors index, slop controls)
495:`05-brand/references/` holds URLs and our notes, never third-party media. `.gitignore` adds `data/engine.sqlite`, `assets/raw/`, `assets/renders/` and the private anchors folder.

 succeeded in 0ms:
03-pipelines/product/PIPELINE.md
03-pipelines/product/__init__.py
03-pipelines/product/build.py
03-pipelines/product/capture.py
03-pipelines/product/checks.py
03-pipelines/product/claimcheck.py
03-pipelines/product/claims.py
03-pipelines/product/cli.py
03-pipelines/product/demo-origins.json
03-pipelines/product/fidelity.py
03-pipelines/product/footage.py
03-pipelines/product/jevcheck.py
03-pipelines/product/music.py
03-pipelines/product/plan.py
03-pipelines/product/procs.py
03-pipelines/product/qc.py
03-pipelines/product/render.py
03-pipelines/product/revise.py
03-pipelines/product/tests/__init__.py
03-pipelines/product/tests/test_claimcheck.py
03-pipelines/product/tests/test_gates.py
03-pipelines/product/tests/test_product.py
03-pipelines/product/tick.py
03-pipelines/stills/PIPELINE.md
03-pipelines/stills/__init__.py
03-pipelines/stills/broll.py
03-pipelines/stills/build.py
03-pipelines/stills/check.py
03-pipelines/stills/cli.py
03-pipelines/stills/facts.py
03-pipelines/stills/jevcheck.py
03-pipelines/stills/jevlib.py
03-pipelines/stills/pixels.py
03-pipelines/stills/procs.py
03-pipelines/stills/render.py
03-pipelines/stills/tests/__init__.py
03-pipelines/stills/tests/test_stills.py
03-pipelines/stills/tokens.py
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
06-templates/stills/carousel-v1/README.md
06-templates/stills/carousel-v1/layouts/hook.html
06-templates/stills/carousel-v1/layouts/question.html
06-templates/stills/carousel-v1/layouts/rows.html
06-templates/stills/carousel-v1/layouts/stats.html
06-templates/stills/carousel-v1/layouts/tally.html
06-templates/stills/carousel-v1/layouts/zero.html
06-templates/stills/carousel-v1/params.schema.json
06-templates/stills/carousel-v1/reference.json
06-templates/stills/carousel-v1/style.css
06-templates/stills/carousel-v1/template.html
06-templates/stills/cover-v1/README.md
06-templates/stills/cover-v1/params.schema.json
06-templates/stills/cover-v1/reference.json
06-templates/stills/cover-v1/style.css
06-templates/stills/cover-v1/template.html
06-templates/video/product-v1/README.md
06-templates/video/product-v1/template.json
06-templates/video/product-v1/template.py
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

 succeeded in 0ms:
07-outputs/acceptance-01/product/HUMAN-needed.json
07-outputs/acceptance-01/product/capture/dom/agents.txt
07-outputs/acceptance-01/product/capture/dom/approved-queued.txt
07-outputs/acceptance-01/product/capture/dom/draft-saved.txt
07-outputs/acceptance-01/product/capture/dom/home.txt
07-outputs/acceptance-01/product/capture/dom/inbox-list.txt
07-outputs/acceptance-01/product/capture/dom/phone-inbox.txt
07-outputs/acceptance-01/product/capture/dom/thread-open.txt
07-outputs/acceptance-01/product/capture/hyperframes-capture.json
07-outputs/acceptance-01/product/capture/receipts.json
07-outputs/acceptance-01/product/capture/shots/agents.png
07-outputs/acceptance-01/product/capture/shots/approved-queued.png
07-outputs/acceptance-01/product/capture/shots/draft-saved.png
07-outputs/acceptance-01/product/capture/shots/home.png
07-outputs/acceptance-01/product/capture/shots/inbox-list.png
07-outputs/acceptance-01/product/capture/shots/phone-inbox.png
07-outputs/acceptance-01/product/capture/shots/thread-open.png
07-outputs/acceptance-01/product/claimcheck.json
07-outputs/acceptance-01/product/claims.md
07-outputs/acceptance-01/product/fidelity.md
07-outputs/acceptance-01/product/film-16x9.mp4
07-outputs/acceptance-01/product/film-1x1.mp4
07-outputs/acceptance-01/product/jev-frames/s02-inbox-capture.png
07-outputs/acceptance-01/product/jev-frames/s02-inbox-film.png
07-outputs/acceptance-01/product/jev-frames/s02-inbox-film.raw.png
07-outputs/acceptance-01/product/jev-frames/s03-thread-capture.png
07-outputs/acceptance-01/product/jev-frames/s03-thread-film.png
07-outputs/acceptance-01/product/jev-frames/s03-thread-film.raw.png
07-outputs/acceptance-01/product/jev-frames/s04-draft-capture.png
07-outputs/acceptance-01/product/jev-frames/s04-draft-film.png
07-outputs/acceptance-01/product/jev-frames/s04-draft-film.raw.png
07-outputs/acceptance-01/product/jev-frames/s05-approve-capture.png
07-outputs/acceptance-01/product/jev-frames/s05-approve-film.png
07-outputs/acceptance-01/product/jev-frames/s05-approve-film.raw.png
07-outputs/acceptance-01/product/jev-frames/s06-agents-capture.png
07-outputs/acceptance-01/product/jev-frames/s06-agents-film.png
07-outputs/acceptance-01/product/jev-frames/s06-agents-film.raw.png
07-outputs/acceptance-01/product/jev-frames/s07-phone-capture.png
07-outputs/acceptance-01/product/jev-frames/s07-phone-film.png
07-outputs/acceptance-01/product/jev-frames/s07-phone-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v1-16x9-s02-inbox-capture.png
07-outputs/acceptance-01/product/jev-frames/v1-16x9-s02-inbox-film.png
07-outputs/acceptance-01/product/jev-frames/v1-16x9-s02-inbox-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v1-16x9-s03-thread-capture.png
07-outputs/acceptance-01/product/jev-frames/v1-16x9-s03-thread-film.png
07-outputs/acceptance-01/product/jev-frames/v1-16x9-s03-thread-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v1-16x9-s04-draft-capture.png
07-outputs/acceptance-01/product/jev-frames/v1-16x9-s04-draft-film.png
07-outputs/acceptance-01/product/jev-frames/v1-16x9-s04-draft-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v1-16x9-s05-approve-capture.png
07-outputs/acceptance-01/product/jev-frames/v1-16x9-s05-approve-film.png
07-outputs/acceptance-01/product/jev-frames/v1-16x9-s05-approve-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v1-16x9-s06-agents-capture.png
07-outputs/acceptance-01/product/jev-frames/v1-16x9-s06-agents-film.png
07-outputs/acceptance-01/product/jev-frames/v1-16x9-s06-agents-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v1-16x9-s07-phone-capture.png
07-outputs/acceptance-01/product/jev-frames/v1-16x9-s07-phone-film.png
07-outputs/acceptance-01/product/jev-frames/v1-16x9-s07-phone-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v1-1x1-c02-draft-capture.png
07-outputs/acceptance-01/product/jev-frames/v1-1x1-c02-draft-film.png
07-outputs/acceptance-01/product/jev-frames/v1-1x1-c02-draft-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v1-1x1-c03-approve-capture.png
07-outputs/acceptance-01/product/jev-frames/v1-1x1-c03-approve-film.png
07-outputs/acceptance-01/product/jev-frames/v1-1x1-c03-approve-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v1-1x1-c04-agents-capture.png
07-outputs/acceptance-01/product/jev-frames/v1-1x1-c04-agents-film.png
07-outputs/acceptance-01/product/jev-frames/v1-1x1-c04-agents-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v1-9x16-c02-draft-capture.png
07-outputs/acceptance-01/product/jev-frames/v1-9x16-c02-draft-film.png
07-outputs/acceptance-01/product/jev-frames/v1-9x16-c02-draft-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v1-9x16-c03-approve-capture.png
07-outputs/acceptance-01/product/jev-frames/v1-9x16-c03-approve-film.png
07-outputs/acceptance-01/product/jev-frames/v1-9x16-c03-approve-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v1-9x16-c04-agents-capture.png
07-outputs/acceptance-01/product/jev-frames/v1-9x16-c04-agents-film.png
07-outputs/acceptance-01/product/jev-frames/v1-9x16-c04-agents-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v2-16x9-s02-inbox-capture.png
07-outputs/acceptance-01/product/jev-frames/v2-16x9-s02-inbox-film.png
07-outputs/acceptance-01/product/jev-frames/v2-16x9-s02-inbox-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v2-16x9-s03-thread-capture.png
07-outputs/acceptance-01/product/jev-frames/v2-16x9-s03-thread-film.png
07-outputs/acceptance-01/product/jev-frames/v2-16x9-s03-thread-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v2-16x9-s04-draft-capture.png
07-outputs/acceptance-01/product/jev-frames/v2-16x9-s04-draft-film.png
07-outputs/acceptance-01/product/jev-frames/v2-16x9-s04-draft-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v2-16x9-s05-approve-capture.png
07-outputs/acceptance-01/product/jev-frames/v2-16x9-s05-approve-film.png
07-outputs/acceptance-01/product/jev-frames/v2-16x9-s05-approve-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v2-16x9-s06-agents-capture.png
07-outputs/acceptance-01/product/jev-frames/v2-16x9-s06-agents-film.png
07-outputs/acceptance-01/product/jev-frames/v2-16x9-s06-agents-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v2-16x9-s07-phone-capture.png
07-outputs/acceptance-01/product/jev-frames/v2-16x9-s07-phone-film.png
07-outputs/acceptance-01/product/jev-frames/v2-16x9-s07-phone-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v2-1x1-c02-draft-capture.png
07-outputs/acceptance-01/product/jev-frames/v2-1x1-c02-draft-film.png
07-outputs/acceptance-01/product/jev-frames/v2-1x1-c02-draft-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v2-1x1-c03-approve-capture.png
07-outputs/acceptance-01/product/jev-frames/v2-1x1-c03-approve-film.png
07-outputs/acceptance-01/product/jev-frames/v2-1x1-c03-approve-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v2-1x1-c04-agents-capture.png
07-outputs/acceptance-01/product/jev-frames/v2-1x1-c04-agents-film.png
07-outputs/acceptance-01/product/jev-frames/v2-1x1-c04-agents-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v2-9x16-c02-draft-capture.png
07-outputs/acceptance-01/product/jev-frames/v2-9x16-c02-draft-film.png
07-outputs/acceptance-01/product/jev-frames/v2-9x16-c02-draft-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v2-9x16-c03-approve-capture.png
07-outputs/acceptance-01/product/jev-frames/v2-9x16-c03-approve-film.png
07-outputs/acceptance-01/product/jev-frames/v2-9x16-c03-approve-film.raw.png
07-outputs/acceptance-01/product/jev-frames/v2-9x16-c04-agents-capture.png
07-outputs/acceptance-01/product/jev-frames/v2-9x16-c04-agents-film.png
07-outputs/acceptance-01/product/jev-frames/v2-9x16-c04-agents-film.raw.png
07-outputs/acceptance-01/product/jev.json
07-outputs/acceptance-01/product/manifest.json
07-outputs/acceptance-01/product/proxy-16x9.mp4
07-outputs/acceptance-01/product/proxy-1x1.mp4
07-outputs/acceptance-01/product/proxy-9x16.mp4
07-outputs/acceptance-01/product/rights.json
07-outputs/acceptance-01/product/scenes.json
07-outputs/acceptance-01/product/v2/HUMAN-needed.json
07-outputs/acceptance-01/product/v2/claimcheck.json
07-outputs/acceptance-01/product/v2/claims.md
07-outputs/acceptance-01/product/v2/diff.md
07-outputs/acceptance-01/product/v2/fidelity.md
07-outputs/acceptance-01/product/v2/film-16x9.mp4
07-outputs/acceptance-01/product/v2/film-1x1.mp4
07-outputs/acceptance-01/product/v2/identity.json
07-outputs/acceptance-01/product/v2/manifest.json
07-outputs/acceptance-01/product/v2/proxy-16x9.mp4
07-outputs/acceptance-01/product/v2/proxy-1x1.mp4
07-outputs/acceptance-01/product/v2/proxy-9x16.mp4
07-outputs/acceptance-01/product/v2/reviewer-note.md
07-outputs/acceptance-01/product/v2/rights.json
07-outputs/acceptance-01/product/v2/scenes.json
07-outputs/acceptance-01/product/v2/vertical-9x16.mp4
07-outputs/acceptance-01/product/vertical-9x16.mp4
07-outputs/acceptance-01/stills/alt.json
07-outputs/acceptance-01/stills/audit.json
07-outputs/acceptance-01/stills/build-qc.json
07-outputs/acceptance-01/stills/cover-01.png
07-outputs/acceptance-01/stills/cover-02.png
07-outputs/acceptance-01/stills/cover-03.png
07-outputs/acceptance-01/stills/jev.json
07-outputs/acceptance-01/stills/manifest.json
07-outputs/acceptance-01/stills/readback/cover-01-180x320-x2.png
07-outputs/acceptance-01/stills/readback/cover-01-180x320.png
07-outputs/acceptance-01/stills/readback/cover-01-alt.png
07-outputs/acceptance-01/stills/readback/cover-01-thumb160-x2.png
07-outputs/acceptance-01/stills/readback/cover-01-thumb160.png
07-outputs/acceptance-01/stills/readback/cover-02-180x320-x2.png
07-outputs/acceptance-01/stills/readback/cover-02-180x320.png
07-outputs/acceptance-01/stills/readback/cover-02-alt.png
07-outputs/acceptance-01/stills/readback/cover-02-thumb160-x2.png
07-outputs/acceptance-01/stills/readback/cover-02-thumb160.png
07-outputs/acceptance-01/stills/readback/cover-03-180x320-x2.png
07-outputs/acceptance-01/stills/readback/cover-03-180x320.png
07-outputs/acceptance-01/stills/readback/cover-03-alt.png
07-outputs/acceptance-01/stills/readback/cover-03-thumb160-x2.png
07-outputs/acceptance-01/stills/readback/cover-03-thumb160.png
07-outputs/acceptance-01/stills/rights.json
07-outputs/acceptance-01/stills/slide-01.png
07-outputs/acceptance-01/stills/slide-02.png
07-outputs/acceptance-01/stills/slide-03.png
07-outputs/acceptance-01/stills/slide-04.png
07-outputs/acceptance-01/stills/slide-05.png
07-outputs/acceptance-01/stills/slide-06.png
07-outputs/acceptance-01/stills/source/beat.json
07-outputs/acceptance-01/stills/source/cover-01.html
07-outputs/acceptance-01/stills/source/cover-02.html
07-outputs/acceptance-01/stills/source/cover-03.html
07-outputs/acceptance-01/stills/source/slide-01.html
07-outputs/acceptance-01/stills/source/slide-02.html
07-outputs/acceptance-01/stills/source/slide-03.html
07-outputs/acceptance-01/stills/source/slide-04.html
07-outputs/acceptance-01/stills/source/slide-05.html
07-outputs/acceptance-01/stills/source/slide-06.html

exec
/bin/zsh -lc 'rg --files --hidden --no-ignore 08-audit/acceptance-01/blind 08-audit/judge-runs 08-audit/gate-tests | sort' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 49ms:
08-audit/acceptance-01/blind/aeo/aeo-page/pack/.ledger.lock
08-audit/acceptance-01/blind/aeo/aeo-page/pack/ballots/carbon.json
08-audit/acceptance-01/blind/aeo/aeo-page/pack/ballots/grok.json
08-audit/acceptance-01/blind/aeo/aeo-page/pack/ballots/opus.json
08-audit/acceptance-01/blind/aeo/aeo-page/pack/ballots/sol.json
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/carbon/items/A/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/carbon/items/B/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/carbon/items/C/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/carbon/items/D/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/carbon/items/E/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/grok/items/A/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/grok/items/B/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/grok/items/C/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/grok/items/D/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/grok/items/E/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/opus/items/A/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/opus/items/B/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/opus/items/C/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/opus/items/D/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/opus/items/E/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/sol/brief.md
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/sol/items/A/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/sol/items/B/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/sol/items/C/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/sol/items/D/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/sol/items/E/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/ledger.jsonl
08-audit/acceptance-01/blind/aeo/aeo-page/pack/pack.json
08-audit/acceptance-01/blind/aeo/aeo-page/pack/sealed/key.enc.json
08-audit/acceptance-01/blind/aeo/aeo-page/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/aeo/aeo-page/verdict.json
08-audit/acceptance-01/blind/calibration.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/.ledger.lock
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
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/.ledger.lock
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
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/.ledger.lock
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
08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/.ledger.lock
08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/ballots/carbon.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/ballots/grok.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/ballots/opus.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/ballots/sol.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/carbon/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/carbon/items/B/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/carbon/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/carbon/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/carbon/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/grok/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/grok/items/B/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/grok/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/grok/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/grok/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/opus/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/opus/items/B/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/opus/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/opus/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/opus/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/sol/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/sol/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/sol/items/B/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/sol/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/sol/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/judges/sol/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/ledger.jsonl
08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/pack.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/sealed/key.enc.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r5/verdict.json
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/.ledger.lock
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
08-audit/acceptance-01/blind/email/email-cold-r2/pack/.ledger.lock
08-audit/acceptance-01/blind/email/email-cold-r2/pack/ballots/carbon.json
08-audit/acceptance-01/blind/email/email-cold-r2/pack/ballots/grok.json
08-audit/acceptance-01/blind/email/email-cold-r2/pack/ballots/opus.json
08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/carbon/items/A/content.txt
08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/carbon/items/B/content.txt
08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/carbon/items/C/content.txt
08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/carbon/items/D/content.txt
08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/carbon/items/E/content.txt
08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/grok/items/A/content.txt
08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/grok/items/B/content.txt
08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/grok/items/C/content.txt
08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/grok/items/D/content.txt
08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/grok/items/E/content.txt
08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/opus/items/A/content.txt
08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/opus/items/B/content.txt
08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/opus/items/C/content.txt
08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/opus/items/D/content.txt
08-audit/acceptance-01/blind/email/email-cold-r2/pack/judges/opus/items/E/content.txt
08-audit/acceptance-01/blind/email/email-cold-r2/pack/ledger.jsonl
08-audit/acceptance-01/blind/email/email-cold-r2/pack/pack.json
08-audit/acceptance-01/blind/email/email-cold-r2/pack/sealed/key.enc.json
08-audit/acceptance-01/blind/email/email-cold-r2/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/email/email-cold-r2/verdict.json
08-audit/acceptance-01/blind/email/email-cold-r3/pack/.ledger.lock
08-audit/acceptance-01/blind/email/email-cold-r3/pack/ballots/carbon.json
08-audit/acceptance-01/blind/email/email-cold-r3/pack/ballots/grok.json
08-audit/acceptance-01/blind/email/email-cold-r3/pack/ballots/opus.json
08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/carbon/items/A/content.txt
08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/carbon/items/B/content.txt
08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/carbon/items/C/content.txt
08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/carbon/items/D/content.txt
08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/carbon/items/E/content.txt
08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/grok/items/A/content.txt
08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/grok/items/B/content.txt
08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/grok/items/C/content.txt
08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/grok/items/D/content.txt
08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/grok/items/E/content.txt
08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/opus/items/A/content.txt
08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/opus/items/B/content.txt
08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/opus/items/C/content.txt
08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/opus/items/D/content.txt
08-audit/acceptance-01/blind/email/email-cold-r3/pack/judges/opus/items/E/content.txt
08-audit/acceptance-01/blind/email/email-cold-r3/pack/ledger.jsonl
08-audit/acceptance-01/blind/email/email-cold-r3/pack/pack.json
08-audit/acceptance-01/blind/email/email-cold-r3/pack/sealed/key.enc.json
08-audit/acceptance-01/blind/email/email-cold-r3/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/email/email-cold-r3/verdict.json
08-audit/acceptance-01/blind/email/email-cold-r4/pack/.ledger.lock
08-audit/acceptance-01/blind/email/email-cold-r4/pack/ballots/carbon.json
08-audit/acceptance-01/blind/email/email-cold-r4/pack/ballots/grok.json
08-audit/acceptance-01/blind/email/email-cold-r4/pack/ballots/opus.json
08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/carbon/items/A/content.txt
08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/carbon/items/B/content.txt
08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/carbon/items/C/content.txt
08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/carbon/items/D/content.txt
08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/carbon/items/E/content.txt
08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/grok/items/A/content.txt
08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/grok/items/B/content.txt
08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/grok/items/C/content.txt
08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/grok/items/D/content.txt
08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/grok/items/E/content.txt
08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/opus/items/A/content.txt
08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/opus/items/B/content.txt
08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/opus/items/C/content.txt
08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/opus/items/D/content.txt
08-audit/acceptance-01/blind/email/email-cold-r4/pack/judges/opus/items/E/content.txt
08-audit/acceptance-01/blind/email/email-cold-r4/pack/ledger.jsonl
08-audit/acceptance-01/blind/email/email-cold-r4/pack/pack.json
08-audit/acceptance-01/blind/email/email-cold-r4/pack/sealed/key.enc.json
08-audit/acceptance-01/blind/email/email-cold-r4/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/email/email-cold-r4/verdict.json
08-audit/acceptance-01/blind/email/email-cold-r5/pack/.ledger.lock
08-audit/acceptance-01/blind/email/email-cold-r5/pack/ballots/carbon.json
08-audit/acceptance-01/blind/email/email-cold-r5/pack/ballots/grok.json
08-audit/acceptance-01/blind/email/email-cold-r5/pack/ballots/opus.json
08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/carbon/items/A/content.txt
08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/carbon/items/B/content.txt
08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/carbon/items/C/content.txt
08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/carbon/items/D/content.txt
08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/carbon/items/E/content.txt
08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/grok/items/A/content.txt
08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/grok/items/B/content.txt
08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/grok/items/C/content.txt
08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/grok/items/D/content.txt
08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/grok/items/E/content.txt
08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/opus/items/A/content.txt
08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/opus/items/B/content.txt
08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/opus/items/C/content.txt
08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/opus/items/D/content.txt
08-audit/acceptance-01/blind/email/email-cold-r5/pack/judges/opus/items/E/content.txt
08-audit/acceptance-01/blind/email/email-cold-r5/pack/ledger.jsonl
08-audit/acceptance-01/blind/email/email-cold-r5/pack/pack.json
08-audit/acceptance-01/blind/email/email-cold-r5/pack/sealed/key.enc.json
08-audit/acceptance-01/blind/email/email-cold-r5/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/email/email-cold-r5/verdict.json
08-audit/acceptance-01/blind/email/email-cold-r6/pack/.ledger.lock
08-audit/acceptance-01/blind/email/email-cold-r6/pack/ballots/carbon.json
08-audit/acceptance-01/blind/email/email-cold-r6/pack/ballots/grok.json
08-audit/acceptance-01/blind/email/email-cold-r6/pack/ballots/opus.json
08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/carbon/items/A/content.txt
08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/carbon/items/B/content.txt
08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/carbon/items/C/content.txt
08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/carbon/items/D/content.txt
08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/carbon/items/E/content.txt
08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/grok/items/A/content.txt
08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/grok/items/B/content.txt
08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/grok/items/C/content.txt
08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/grok/items/D/content.txt
08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/grok/items/E/content.txt
08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/opus/items/A/content.txt
08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/opus/items/B/content.txt
08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/opus/items/C/content.txt
08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/opus/items/D/content.txt
08-audit/acceptance-01/blind/email/email-cold-r6/pack/judges/opus/items/E/content.txt
08-audit/acceptance-01/blind/email/email-cold-r6/pack/ledger.jsonl
08-audit/acceptance-01/blind/email/email-cold-r6/pack/pack.json
08-audit/acceptance-01/blind/email/email-cold-r6/pack/sealed/key.enc.json
08-audit/acceptance-01/blind/email/email-cold-r6/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/email/email-cold-r6/verdict.json
08-audit/acceptance-01/blind/email/email-cold-r7/pack/.ledger.lock
08-audit/acceptance-01/blind/email/email-cold-r7/pack/ballots/carbon.json
08-audit/acceptance-01/blind/email/email-cold-r7/pack/ballots/grok.json
08-audit/acceptance-01/blind/email/email-cold-r7/pack/ballots/opus.json
08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/carbon/items/A/content.txt
08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/carbon/items/B/content.txt
08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/carbon/items/C/content.txt
08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/carbon/items/D/content.txt
08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/carbon/items/E/content.txt
08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/grok/items/A/content.txt
08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/grok/items/B/content.txt
08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/grok/items/C/content.txt
08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/grok/items/D/content.txt
08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/grok/items/E/content.txt
08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/opus/items/A/content.txt
08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/opus/items/B/content.txt
08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/opus/items/C/content.txt
08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/opus/items/D/content.txt
08-audit/acceptance-01/blind/email/email-cold-r7/pack/judges/opus/items/E/content.txt
08-audit/acceptance-01/blind/email/email-cold-r7/pack/ledger.jsonl
08-audit/acceptance-01/blind/email/email-cold-r7/pack/pack.json
08-audit/acceptance-01/blind/email/email-cold-r7/pack/sealed/key.enc.json
08-audit/acceptance-01/blind/email/email-cold-r7/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/email/email-cold-r7/verdict.json
08-audit/acceptance-01/blind/email/email-cold-r8/pack/.ledger.lock
08-audit/acceptance-01/blind/email/email-cold-r8/pack/ballots/carbon.json
08-audit/acceptance-01/blind/email/email-cold-r8/pack/ballots/grok.json
08-audit/acceptance-01/blind/email/email-cold-r8/pack/ballots/opus.json
08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/carbon/items/A/content.txt
08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/carbon/items/B/content.txt
08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/carbon/items/C/content.txt
08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/carbon/items/D/content.txt
08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/carbon/items/E/content.txt
08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/grok/items/A/content.txt
08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/grok/items/B/content.txt
08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/grok/items/C/content.txt
08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/grok/items/D/content.txt
08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/grok/items/E/content.txt
08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/opus/items/A/content.txt
08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/opus/items/B/content.txt
08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/opus/items/C/content.txt
08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/opus/items/D/content.txt
08-audit/acceptance-01/blind/email/email-cold-r8/pack/judges/opus/items/E/content.txt
08-audit/acceptance-01/blind/email/email-cold-r8/pack/ledger.jsonl
08-audit/acceptance-01/blind/email/email-cold-r8/pack/pack.json
08-audit/acceptance-01/blind/email/email-cold-r8/pack/sealed/key.enc.json
08-audit/acceptance-01/blind/email/email-cold-r8/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/email/email-cold-r8/verdict.json
08-audit/acceptance-01/blind/email/email-cold/pack/.ledger.lock
08-audit/acceptance-01/blind/email/email-cold/pack/ballots/carbon.json
08-audit/acceptance-01/blind/email/email-cold/pack/ballots/grok.json
08-audit/acceptance-01/blind/email/email-cold/pack/ballots/opus.json
08-audit/acceptance-01/blind/email/email-cold/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/email/email-cold/pack/judges/carbon/items/A/content.txt
08-audit/acceptance-01/blind/email/email-cold/pack/judges/carbon/items/B/content.txt
08-audit/acceptance-01/blind/email/email-cold/pack/judges/carbon/items/C/content.txt
08-audit/acceptance-01/blind/email/email-cold/pack/judges/carbon/items/D/content.txt
08-audit/acceptance-01/blind/email/email-cold/pack/judges/carbon/items/E/content.txt
08-audit/acceptance-01/blind/email/email-cold/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/email/email-cold/pack/judges/grok/items/A/content.txt
08-audit/acceptance-01/blind/email/email-cold/pack/judges/grok/items/B/content.txt
08-audit/acceptance-01/blind/email/email-cold/pack/judges/grok/items/C/content.txt
08-audit/acceptance-01/blind/email/email-cold/pack/judges/grok/items/D/content.txt
08-audit/acceptance-01/blind/email/email-cold/pack/judges/grok/items/E/content.txt
08-audit/acceptance-01/blind/email/email-cold/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/email/email-cold/pack/judges/opus/items/A/content.txt
08-audit/acceptance-01/blind/email/email-cold/pack/judges/opus/items/B/content.txt
08-audit/acceptance-01/blind/email/email-cold/pack/judges/opus/items/C/content.txt
08-audit/acceptance-01/blind/email/email-cold/pack/judges/opus/items/D/content.txt
08-audit/acceptance-01/blind/email/email-cold/pack/judges/opus/items/E/content.txt
08-audit/acceptance-01/blind/email/email-cold/pack/ledger.jsonl
08-audit/acceptance-01/blind/email/email-cold/pack/pack.json
08-audit/acceptance-01/blind/email/email-cold/pack/sealed/key.enc.json
08-audit/acceptance-01/blind/email/email-cold/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/email/email-cold/verdict.json
08-audit/acceptance-01/blind/email/email-warm-r2/pack/.ledger.lock
08-audit/acceptance-01/blind/email/email-warm-r2/pack/ballots/carbon.json
08-audit/acceptance-01/blind/email/email-warm-r2/pack/ballots/grok.json
08-audit/acceptance-01/blind/email/email-warm-r2/pack/ballots/opus.json
08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/carbon/items/A/content.txt
08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/carbon/items/B/content.txt
08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/carbon/items/C/content.txt
08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/carbon/items/D/content.txt
08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/carbon/items/E/content.txt
08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/grok/items/A/content.txt
08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/grok/items/B/content.txt
08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/grok/items/C/content.txt
08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/grok/items/D/content.txt
08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/grok/items/E/content.txt
08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/opus/items/A/content.txt
08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/opus/items/B/content.txt
08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/opus/items/C/content.txt
08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/opus/items/D/content.txt
08-audit/acceptance-01/blind/email/email-warm-r2/pack/judges/opus/items/E/content.txt
08-audit/acceptance-01/blind/email/email-warm-r2/pack/ledger.jsonl
08-audit/acceptance-01/blind/email/email-warm-r2/pack/pack.json
08-audit/acceptance-01/blind/email/email-warm-r2/pack/sealed/key.enc.json
08-audit/acceptance-01/blind/email/email-warm-r2/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/email/email-warm-r2/verdict.json
08-audit/acceptance-01/blind/email/email-warm-r3/pack/.ledger.lock
08-audit/acceptance-01/blind/email/email-warm-r3/pack/ballots/carbon.json
08-audit/acceptance-01/blind/email/email-warm-r3/pack/ballots/grok.json
08-audit/acceptance-01/blind/email/email-warm-r3/pack/ballots/opus.json
08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/carbon/items/A/content.txt
08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/carbon/items/B/content.txt
08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/carbon/items/C/content.txt
08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/carbon/items/D/content.txt
08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/carbon/items/E/content.txt
08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/grok/items/A/content.txt
08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/grok/items/B/content.txt
08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/grok/items/C/content.txt
08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/grok/items/D/content.txt
08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/grok/items/E/content.txt
08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/opus/items/A/content.txt
08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/opus/items/B/content.txt
08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/opus/items/C/content.txt
08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/opus/items/D/content.txt
08-audit/acceptance-01/blind/email/email-warm-r3/pack/judges/opus/items/E/content.txt
08-audit/acceptance-01/blind/email/email-warm-r3/pack/ledger.jsonl
08-audit/acceptance-01/blind/email/email-warm-r3/pack/pack.json
08-audit/acceptance-01/blind/email/email-warm-r3/pack/sealed/key.enc.json
08-audit/acceptance-01/blind/email/email-warm-r3/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/email/email-warm-r3/verdict.json
08-audit/acceptance-01/blind/email/email-warm-r4/pack/.ledger.lock
08-audit/acceptance-01/blind/email/email-warm-r4/pack/ballots/carbon.json
08-audit/acceptance-01/blind/email/email-warm-r4/pack/ballots/grok.json
08-audit/acceptance-01/blind/email/email-warm-r4/pack/ballots/opus.json
08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/carbon/items/A/content.txt
08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/carbon/items/B/content.txt
08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/carbon/items/C/content.txt
08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/carbon/items/D/content.txt
08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/carbon/items/E/content.txt
08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/grok/items/A/content.txt
08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/grok/items/B/content.txt
08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/grok/items/C/content.txt
08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/grok/items/D/content.txt
08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/grok/items/E/content.txt
08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/opus/items/A/content.txt
08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/opus/items/B/content.txt
08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/opus/items/C/content.txt
08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/opus/items/D/content.txt
08-audit/acceptance-01/blind/email/email-warm-r4/pack/judges/opus/items/E/content.txt
08-audit/acceptance-01/blind/email/email-warm-r4/pack/ledger.jsonl
08-audit/acceptance-01/blind/email/email-warm-r4/pack/pack.json
08-audit/acceptance-01/blind/email/email-warm-r4/pack/sealed/key.enc.json
08-audit/acceptance-01/blind/email/email-warm-r4/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/email/email-warm-r4/verdict.json
08-audit/acceptance-01/blind/email/email-warm-r5/pack/.ledger.lock
08-audit/acceptance-01/blind/email/email-warm-r5/pack/ballots/carbon.json
08-audit/acceptance-01/blind/email/email-warm-r5/pack/ballots/grok.json
08-audit/acceptance-01/blind/email/email-warm-r5/pack/ballots/opus.json
08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/carbon/items/A/content.txt
08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/carbon/items/B/content.txt
08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/carbon/items/C/content.txt
08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/carbon/items/D/content.txt
08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/carbon/items/E/content.txt
08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/grok/items/A/content.txt
08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/grok/items/B/content.txt
08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/grok/items/C/content.txt
08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/grok/items/D/content.txt
08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/grok/items/E/content.txt
08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/opus/items/A/content.txt
08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/opus/items/B/content.txt
08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/opus/items/C/content.txt
08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/opus/items/D/content.txt
08-audit/acceptance-01/blind/email/email-warm-r5/pack/judges/opus/items/E/content.txt
08-audit/acceptance-01/blind/email/email-warm-r5/pack/ledger.jsonl
08-audit/acceptance-01/blind/email/email-warm-r5/pack/pack.json
08-audit/acceptance-01/blind/email/email-warm-r5/pack/sealed/key.enc.json
08-audit/acceptance-01/blind/email/email-warm-r5/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/email/email-warm-r5/verdict.json
08-audit/acceptance-01/blind/email/email-warm-r6/pack/.ledger.lock
08-audit/acceptance-01/blind/email/email-warm-r6/pack/ballots/carbon.json
08-audit/acceptance-01/blind/email/email-warm-r6/pack/ballots/grok.json
08-audit/acceptance-01/blind/email/email-warm-r6/pack/ballots/opus.json
08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/carbon/items/A/content.txt
08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/carbon/items/B/content.txt
08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/carbon/items/C/content.txt
08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/carbon/items/D/content.txt
08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/carbon/items/E/content.txt
08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/grok/items/A/content.txt
08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/grok/items/B/content.txt
08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/grok/items/C/content.txt
08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/grok/items/D/content.txt
08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/grok/items/E/content.txt
08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/opus/items/A/content.txt
08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/opus/items/B/content.txt
08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/opus/items/C/content.txt
08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/opus/items/D/content.txt
08-audit/acceptance-01/blind/email/email-warm-r6/pack/judges/opus/items/E/content.txt
08-audit/acceptance-01/blind/email/email-warm-r6/pack/ledger.jsonl
08-audit/acceptance-01/blind/email/email-warm-r6/pack/pack.json
08-audit/acceptance-01/blind/email/email-warm-r6/pack/sealed/key.enc.json
08-audit/acceptance-01/blind/email/email-warm-r6/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/email/email-warm-r6/verdict.json
08-audit/acceptance-01/blind/email/email-warm-r7/pack/.ledger.lock
08-audit/acceptance-01/blind/email/email-warm-r7/pack/ballots/carbon.json
08-audit/acceptance-01/blind/email/email-warm-r7/pack/ballots/grok.json
08-audit/acceptance-01/blind/email/email-warm-r7/pack/ballots/opus.json
08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/carbon/items/A/content.txt
08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/carbon/items/B/content.txt
08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/carbon/items/C/content.txt
08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/carbon/items/D/content.txt
08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/carbon/items/E/content.txt
08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/grok/items/A/content.txt
08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/grok/items/B/content.txt
08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/grok/items/C/content.txt
08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/grok/items/D/content.txt
08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/grok/items/E/content.txt
08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/opus/items/A/content.txt
08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/opus/items/B/content.txt
08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/opus/items/C/content.txt
08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/opus/items/D/content.txt
08-audit/acceptance-01/blind/email/email-warm-r7/pack/judges/opus/items/E/content.txt
08-audit/acceptance-01/blind/email/email-warm-r7/pack/ledger.jsonl
08-audit/acceptance-01/blind/email/email-warm-r7/pack/pack.json
08-audit/acceptance-01/blind/email/email-warm-r7/pack/sealed/key.enc.json
08-audit/acceptance-01/blind/email/email-warm-r7/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/email/email-warm-r7/verdict.json
08-audit/acceptance-01/blind/email/email-warm-r8/pack/.ledger.lock
08-audit/acceptance-01/blind/email/email-warm-r8/pack/ballots/carbon.json
08-audit/acceptance-01/blind/email/email-warm-r8/pack/ballots/grok.json
08-audit/acceptance-01/blind/email/email-warm-r8/pack/ballots/opus.json
08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/carbon/items/A/content.txt
08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/carbon/items/B/content.txt
08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/carbon/items/C/content.txt
08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/carbon/items/D/content.txt
08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/carbon/items/E/content.txt
08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/grok/items/A/content.txt
08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/grok/items/B/content.txt
08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/grok/items/C/content.txt
08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/grok/items/D/content.txt
08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/grok/items/E/content.txt
08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/opus/items/A/content.txt
08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/opus/items/B/content.txt
08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/opus/items/C/content.txt
08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/opus/items/D/content.txt
08-audit/acceptance-01/blind/email/email-warm-r8/pack/judges/opus/items/E/content.txt
08-audit/acceptance-01/blind/email/email-warm-r8/pack/ledger.jsonl
08-audit/acceptance-01/blind/email/email-warm-r8/pack/pack.json
08-audit/acceptance-01/blind/email/email-warm-r8/pack/sealed/key.enc.json
08-audit/acceptance-01/blind/email/email-warm-r8/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/email/email-warm-r8/verdict.json
08-audit/acceptance-01/blind/email/email-warm/pack/.ledger.lock
08-audit/acceptance-01/blind/email/email-warm/pack/ballots/carbon.json
08-audit/acceptance-01/blind/email/email-warm/pack/ballots/grok.json
08-audit/acceptance-01/blind/email/email-warm/pack/ballots/opus.json
08-audit/acceptance-01/blind/email/email-warm/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/email/email-warm/pack/judges/carbon/items/A/content.txt
08-audit/acceptance-01/blind/email/email-warm/pack/judges/carbon/items/B/content.txt
08-audit/acceptance-01/blind/email/email-warm/pack/judges/carbon/items/C/content.txt
08-audit/acceptance-01/blind/email/email-warm/pack/judges/carbon/items/D/content.txt
08-audit/acceptance-01/blind/email/email-warm/pack/judges/carbon/items/E/content.txt
08-audit/acceptance-01/blind/email/email-warm/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/email/email-warm/pack/judges/grok/items/A/content.txt
08-audit/acceptance-01/blind/email/email-warm/pack/judges/grok/items/B/content.txt
08-audit/acceptance-01/blind/email/email-warm/pack/judges/grok/items/C/content.txt
08-audit/acceptance-01/blind/email/email-warm/pack/judges/grok/items/D/content.txt
08-audit/acceptance-01/blind/email/email-warm/pack/judges/grok/items/E/content.txt
08-audit/acceptance-01/blind/email/email-warm/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/email/email-warm/pack/judges/opus/items/A/content.txt
08-audit/acceptance-01/blind/email/email-warm/pack/judges/opus/items/B/content.txt
08-audit/acceptance-01/blind/email/email-warm/pack/judges/opus/items/C/content.txt
08-audit/acceptance-01/blind/email/email-warm/pack/judges/opus/items/D/content.txt
08-audit/acceptance-01/blind/email/email-warm/pack/judges/opus/items/E/content.txt
08-audit/acceptance-01/blind/email/email-warm/pack/ledger.jsonl
08-audit/acceptance-01/blind/email/email-warm/pack/pack.json
08-audit/acceptance-01/blind/email/email-warm/pack/sealed/key.enc.json
08-audit/acceptance-01/blind/email/email-warm/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/email/email-warm/verdict.json
08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/.ledger.lock
08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/ballots/carbon.json
08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/ballots/grok.json
08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/ballots/opus.json
08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/ballots/sol.json
08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/carbon/items/A/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/carbon/items/B/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/carbon/items/C/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/carbon/items/D/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/carbon/items/E/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/grok/items/A/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/grok/items/B/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/grok/items/C/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/grok/items/D/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/grok/items/E/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/opus/items/A/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/opus/items/B/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/opus/items/C/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/opus/items/D/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/opus/items/E/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/sol/brief.md
08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/sol/items/A/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/sol/items/B/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/sol/items/C/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/sol/items/D/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/judges/sol/items/E/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/ledger.jsonl
08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/pack.json
08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/sealed/key.enc.json
08-audit/acceptance-01/blind/script/day1-who-we-are-r2/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/script/day1-who-we-are-r2/verdict.json
08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/.ledger.lock
08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/ballots/carbon.json
08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/ballots/grok.json
08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/ballots/opus.json
08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/ballots/sol.json
08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/carbon/items/A/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/carbon/items/B/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/carbon/items/C/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/carbon/items/D/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/carbon/items/E/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/grok/items/A/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/grok/items/B/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/grok/items/C/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/grok/items/D/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/grok/items/E/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/opus/items/A/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/opus/items/B/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/opus/items/C/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/opus/items/D/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/opus/items/E/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/sol/brief.md
08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/sol/items/A/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/sol/items/B/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/sol/items/C/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/sol/items/D/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/judges/sol/items/E/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/ledger.jsonl
08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/pack.json
08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/sealed/key.enc.json
08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/script/day1-who-we-are-r3/verdict.json
08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/brief.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/candidate.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/comparison.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/matched.json
08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/slop-1.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/slop-2.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/slop-3.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/.ledger.lock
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
08-audit/acceptance-01/blind/still/carousel/pack/.ledger.lock
08-audit/acceptance-01/blind/still/carousel/pack/ballots/carbon.json
08-audit/acceptance-01/blind/still/carousel/pack/ballots/grok.json
08-audit/acceptance-01/blind/still/carousel/pack/ballots/opus.json
08-audit/acceptance-01/blind/still/carousel/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/still/carousel/pack/judges/carbon/items/A/frames/001.png
08-audit/acceptance-01/blind/still/carousel/pack/judges/carbon/items/A/timeline.json
08-audit/acceptance-01/blind/still/carousel/pack/judges/carbon/items/B/frames/001.png
08-audit/acceptance-01/blind/still/carousel/pack/judges/carbon/items/B/timeline.json
08-audit/acceptance-01/blind/still/carousel/pack/judges/carbon/items/C/frames/001.png
08-audit/acceptance-01/blind/still/carousel/pack/judges/carbon/items/C/timeline.json
08-audit/acceptance-01/blind/still/carousel/pack/judges/carbon/items/D/frames/001.png
08-audit/acceptance-01/blind/still/carousel/pack/judges/carbon/items/D/timeline.json
08-audit/acceptance-01/blind/still/carousel/pack/judges/carbon/items/E/frames/001.png
08-audit/acceptance-01/blind/still/carousel/pack/judges/carbon/items/E/timeline.json
08-audit/acceptance-01/blind/still/carousel/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/still/carousel/pack/judges/grok/items/A/frames/001.png
08-audit/acceptance-01/blind/still/carousel/pack/judges/grok/items/A/timeline.json
08-audit/acceptance-01/blind/still/carousel/pack/judges/grok/items/B/frames/001.png
08-audit/acceptance-01/blind/still/carousel/pack/judges/grok/items/B/timeline.json
08-audit/acceptance-01/blind/still/carousel/pack/judges/grok/items/C/frames/001.png
08-audit/acceptance-01/blind/still/carousel/pack/judges/grok/items/C/timeline.json
08-audit/acceptance-01/blind/still/carousel/pack/judges/grok/items/D/frames/001.png
08-audit/acceptance-01/blind/still/carousel/pack/judges/grok/items/D/timeline.json
08-audit/acceptance-01/blind/still/carousel/pack/judges/grok/items/E/frames/001.png
08-audit/acceptance-01/blind/still/carousel/pack/judges/grok/items/E/timeline.json
08-audit/acceptance-01/blind/still/carousel/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/still/carousel/pack/judges/opus/items/A/frames/001.png
08-audit/acceptance-01/blind/still/carousel/pack/judges/opus/items/A/timeline.json
08-audit/acceptance-01/blind/still/carousel/pack/judges/opus/items/B/frames/001.png
08-audit/acceptance-01/blind/still/carousel/pack/judges/opus/items/B/timeline.json
08-audit/acceptance-01/blind/still/carousel/pack/judges/opus/items/C/frames/001.png
08-audit/acceptance-01/blind/still/carousel/pack/judges/opus/items/C/timeline.json
08-audit/acceptance-01/blind/still/carousel/pack/judges/opus/items/D/frames/001.png
08-audit/acceptance-01/blind/still/carousel/pack/judges/opus/items/D/timeline.json
08-audit/acceptance-01/blind/still/carousel/pack/judges/opus/items/E/frames/001.png
08-audit/acceptance-01/blind/still/carousel/pack/judges/opus/items/E/timeline.json
08-audit/acceptance-01/blind/still/carousel/pack/ledger.jsonl
08-audit/acceptance-01/blind/still/carousel/pack/pack.json
08-audit/acceptance-01/blind/still/carousel/pack/sealed/key.enc.json
08-audit/acceptance-01/blind/still/carousel/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/still/carousel/verdict.json
08-audit/acceptance-01/blind/still/covers/pack/.ledger.lock
08-audit/acceptance-01/blind/still/covers/pack/ballots/carbon.json
08-audit/acceptance-01/blind/still/covers/pack/ballots/grok.json
08-audit/acceptance-01/blind/still/covers/pack/ballots/opus.json
08-audit/acceptance-01/blind/still/covers/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/still/covers/pack/judges/carbon/items/A/frames/001.png
08-audit/acceptance-01/blind/still/covers/pack/judges/carbon/items/A/timeline.json
08-audit/acceptance-01/blind/still/covers/pack/judges/carbon/items/B/frames/001.png
08-audit/acceptance-01/blind/still/covers/pack/judges/carbon/items/B/timeline.json
08-audit/acceptance-01/blind/still/covers/pack/judges/carbon/items/C/frames/001.png
08-audit/acceptance-01/blind/still/covers/pack/judges/carbon/items/C/timeline.json
08-audit/acceptance-01/blind/still/covers/pack/judges/carbon/items/D/frames/001.png
08-audit/acceptance-01/blind/still/covers/pack/judges/carbon/items/D/timeline.json
08-audit/acceptance-01/blind/still/covers/pack/judges/carbon/items/E/frames/001.png
08-audit/acceptance-01/blind/still/covers/pack/judges/carbon/items/E/timeline.json
08-audit/acceptance-01/blind/still/covers/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/still/covers/pack/judges/grok/items/A/frames/001.png
08-audit/acceptance-01/blind/still/covers/pack/judges/grok/items/A/timeline.json
08-audit/acceptance-01/blind/still/covers/pack/judges/grok/items/B/frames/001.png
08-audit/acceptance-01/blind/still/covers/pack/judges/grok/items/B/timeline.json
08-audit/acceptance-01/blind/still/covers/pack/judges/grok/items/C/frames/001.png
08-audit/acceptance-01/blind/still/covers/pack/judges/grok/items/C/timeline.json
08-audit/acceptance-01/blind/still/covers/pack/judges/grok/items/D/frames/001.png
08-audit/acceptance-01/blind/still/covers/pack/judges/grok/items/D/timeline.json
08-audit/acceptance-01/blind/still/covers/pack/judges/grok/items/E/frames/001.png
08-audit/acceptance-01/blind/still/covers/pack/judges/grok/items/E/timeline.json
08-audit/acceptance-01/blind/still/covers/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/still/covers/pack/judges/opus/items/A/frames/001.png
08-audit/acceptance-01/blind/still/covers/pack/judges/opus/items/A/timeline.json
08-audit/acceptance-01/blind/still/covers/pack/judges/opus/items/B/frames/001.png
08-audit/acceptance-01/blind/still/covers/pack/judges/opus/items/B/timeline.json
08-audit/acceptance-01/blind/still/covers/pack/judges/opus/items/C/frames/001.png
08-audit/acceptance-01/blind/still/covers/pack/judges/opus/items/C/timeline.json
08-audit/acceptance-01/blind/still/covers/pack/judges/opus/items/D/frames/001.png
08-audit/acceptance-01/blind/still/covers/pack/judges/opus/items/D/timeline.json
08-audit/acceptance-01/blind/still/covers/pack/judges/opus/items/E/frames/001.png
08-audit/acceptance-01/blind/still/covers/pack/judges/opus/items/E/timeline.json
08-audit/acceptance-01/blind/still/covers/pack/ledger.jsonl
08-audit/acceptance-01/blind/still/covers/pack/pack.json
08-audit/acceptance-01/blind/still/covers/pack/sealed/key.enc.json
08-audit/acceptance-01/blind/still/covers/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/still/covers/verdict.json
08-audit/acceptance-01/blind/summary.json
08-audit/gate-tests/__pycache__/conftest.cpython-312-pytest-9.1.1.pyc
08-audit/gate-tests/__pycache__/gatelib.cpython-312.pyc
08-audit/gate-tests/__pycache__/test_smoke_flow.cpython-312-pytest-9.1.1.pyc
08-audit/gate-tests/b1/__pycache__/test_b1_no_publish.cpython-312-pytest-9.1.1.pyc
08-audit/gate-tests/b1/__pycache__/test_b1_sinks.cpython-312-pytest-9.1.1.pyc
08-audit/gate-tests/b1/test_b1_no_publish.py
08-audit/gate-tests/b1/test_b1_sinks.py
08-audit/gate-tests/b2/__pycache__/test_b2_digest_binding.cpython-312-pytest-9.1.1.pyc
08-audit/gate-tests/b2/test_b2_digest_binding.py
08-audit/gate-tests/b3/__pycache__/test_b3_carrier_result.cpython-312-pytest-9.1.1.pyc
08-audit/gate-tests/b3/__pycache__/test_b3_identity.cpython-312-pytest-9.1.1.pyc
08-audit/gate-tests/b3/test_b3_carrier_result.py
08-audit/gate-tests/b3/test_b3_identity.py
08-audit/gate-tests/b4/__pycache__/test_b4_concurrency.cpython-312-pytest-9.1.1.pyc
08-audit/gate-tests/b4/__pycache__/test_b4_lifecycle.cpython-312-pytest-9.1.1.pyc
08-audit/gate-tests/b4/_worker.py
08-audit/gate-tests/b4/test_b4_concurrency.py
08-audit/gate-tests/b4/test_b4_lifecycle.py
08-audit/gate-tests/b5/__pycache__/test_b5_audit_chain.cpython-312-pytest-9.1.1.pyc
08-audit/gate-tests/b5/__pycache__/test_b5_spend.cpython-312-pytest-9.1.1.pyc
08-audit/gate-tests/b5/test_b5_audit_chain.py
08-audit/gate-tests/b5/test_b5_spend.py
08-audit/gate-tests/carrier.json
08-audit/gate-tests/conftest.py
08-audit/gate-tests/fixes/__pycache__/test_p02_review_fixes.cpython-312-pytest-9.1.1.pyc
08-audit/gate-tests/fixes/test_p02_review_fixes.py
08-audit/gate-tests/gatelib.py
08-audit/judge-runs/.escrow/calibration-aeo-0e69f461.secret
08-audit/judge-runs/.escrow/calibration-aeo-0ed8c48c.secret
08-audit/judge-runs/.escrow/calibration-aeo-2df1aa66.secret
08-audit/judge-runs/.escrow/calibration-aeo-2df1aa66.stage/items/anchor-1/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-2df1aa66.stage/items/anchor-2/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-2df1aa66.stage/items/anchor-3/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-2df1aa66.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-2df1aa66.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-2df1aa66.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-2df1aa66.stage/source-snapshot/anchor-1/cloudflare-dns.md
08-audit/judge-runs/.escrow/calibration-aeo-2df1aa66.stage/source-snapshot/anchor-2/cloudflare-ddos.md
08-audit/judge-runs/.escrow/calibration-aeo-2df1aa66.stage/source-snapshot/anchor-3/cloudflare-cdn.md
08-audit/judge-runs/.escrow/calibration-aeo-2df1aa66.stage/source-snapshot/slop-1/slop-1.md
08-audit/judge-runs/.escrow/calibration-aeo-2df1aa66.stage/source-snapshot/slop-2/slop-2.md
08-audit/judge-runs/.escrow/calibration-aeo-2df1aa66.stage/source-snapshot/slop-3/slop-3.md
08-audit/judge-runs/.escrow/calibration-aeo-4f8506fa.secret
08-audit/judge-runs/.escrow/calibration-aeo-4f8506fa.stage/items/anchor-1/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-4f8506fa.stage/items/anchor-2/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-4f8506fa.stage/items/anchor-3/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-4f8506fa.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-4f8506fa.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-4f8506fa.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-4f8506fa.stage/source-snapshot/anchor-1/cloudflare-dns.md
08-audit/judge-runs/.escrow/calibration-aeo-4f8506fa.stage/source-snapshot/anchor-2/cloudflare-ddos.md
08-audit/judge-runs/.escrow/calibration-aeo-4f8506fa.stage/source-snapshot/anchor-3/cloudflare-cdn.md
08-audit/judge-runs/.escrow/calibration-aeo-4f8506fa.stage/source-snapshot/slop-1/slop-1.md
08-audit/judge-runs/.escrow/calibration-aeo-4f8506fa.stage/source-snapshot/slop-2/slop-2.md
08-audit/judge-runs/.escrow/calibration-aeo-4f8506fa.stage/source-snapshot/slop-3/slop-3.md
08-audit/judge-runs/.escrow/calibration-aeo-5df1d288.secret
08-audit/judge-runs/.escrow/calibration-aeo-5df1d288.stage/items/anchor-1/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-5df1d288.stage/items/anchor-2/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-5df1d288.stage/items/anchor-3/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-5df1d288.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-5df1d288.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-5df1d288.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-5df1d288.stage/source-snapshot/anchor-1/cloudflare-dns.md
08-audit/judge-runs/.escrow/calibration-aeo-5df1d288.stage/source-snapshot/anchor-2/cloudflare-ddos.md
08-audit/judge-runs/.escrow/calibration-aeo-5df1d288.stage/source-snapshot/anchor-3/cloudflare-cdn.md
08-audit/judge-runs/.escrow/calibration-aeo-5df1d288.stage/source-snapshot/slop-1/slop-1.md
08-audit/judge-runs/.escrow/calibration-aeo-5df1d288.stage/source-snapshot/slop-2/slop-2.md
08-audit/judge-runs/.escrow/calibration-aeo-5df1d288.stage/source-snapshot/slop-3/slop-3.md
08-audit/judge-runs/.escrow/calibration-aeo-72e21d8a.secret
08-audit/judge-runs/.escrow/calibration-aeo-75eb3545.secret
08-audit/judge-runs/.escrow/calibration-aeo-75eb3545.stage/items/anchor-1/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-75eb3545.stage/items/anchor-2/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-75eb3545.stage/items/anchor-3/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-75eb3545.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-75eb3545.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-75eb3545.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-75eb3545.stage/source-snapshot/anchor-1/cloudflare-dns.md
08-audit/judge-runs/.escrow/calibration-aeo-75eb3545.stage/source-snapshot/anchor-2/cloudflare-ddos.md
08-audit/judge-runs/.escrow/calibration-aeo-75eb3545.stage/source-snapshot/anchor-3/cloudflare-cdn.md
08-audit/judge-runs/.escrow/calibration-aeo-75eb3545.stage/source-snapshot/slop-1/slop-1.md
08-audit/judge-runs/.escrow/calibration-aeo-75eb3545.stage/source-snapshot/slop-2/slop-2.md
08-audit/judge-runs/.escrow/calibration-aeo-75eb3545.stage/source-snapshot/slop-3/slop-3.md
08-audit/judge-runs/.escrow/calibration-aeo-7789f2aa.secret
08-audit/judge-runs/.escrow/calibration-aeo-7789f2aa.stage/items/anchor-1/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-7789f2aa.stage/items/anchor-2/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-7789f2aa.stage/items/anchor-3/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-7789f2aa.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-7789f2aa.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-7789f2aa.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-7789f2aa.stage/source-snapshot/anchor-1/cloudflare-dns.md
08-audit/judge-runs/.escrow/calibration-aeo-7789f2aa.stage/source-snapshot/anchor-2/cloudflare-ddos.md
08-audit/judge-runs/.escrow/calibration-aeo-7789f2aa.stage/source-snapshot/anchor-3/cloudflare-cdn.md
08-audit/judge-runs/.escrow/calibration-aeo-7789f2aa.stage/source-snapshot/slop-1/slop-1.md
08-audit/judge-runs/.escrow/calibration-aeo-7789f2aa.stage/source-snapshot/slop-2/slop-2.md
08-audit/judge-runs/.escrow/calibration-aeo-7789f2aa.stage/source-snapshot/slop-3/slop-3.md
08-audit/judge-runs/.escrow/calibration-aeo-84bc29ec.secret
08-audit/judge-runs/.escrow/calibration-aeo-84bc29ec.stage/items/anchor-1/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-84bc29ec.stage/items/anchor-2/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-84bc29ec.stage/items/anchor-3/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-84bc29ec.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-84bc29ec.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-84bc29ec.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-84bc29ec.stage/source-snapshot/anchor-1/cloudflare-dns.md
08-audit/judge-runs/.escrow/calibration-aeo-84bc29ec.stage/source-snapshot/anchor-2/cloudflare-ddos.md
08-audit/judge-runs/.escrow/calibration-aeo-84bc29ec.stage/source-snapshot/anchor-3/cloudflare-cdn.md
08-audit/judge-runs/.escrow/calibration-aeo-84bc29ec.stage/source-snapshot/slop-1/slop-1.md
08-audit/judge-runs/.escrow/calibration-aeo-84bc29ec.stage/source-snapshot/slop-2/slop-2.md
08-audit/judge-runs/.escrow/calibration-aeo-84bc29ec.stage/source-snapshot/slop-3/slop-3.md
08-audit/judge-runs/.escrow/calibration-aeo-a420c955.secret
08-audit/judge-runs/.escrow/calibration-aeo-a420c955.stage/items/anchor-1/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-a420c955.stage/items/anchor-2/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-a420c955.stage/items/anchor-3/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-a420c955.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-a420c955.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-a420c955.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-a420c955.stage/source-snapshot/anchor-1/cloudflare-dns.md
08-audit/judge-runs/.escrow/calibration-aeo-a420c955.stage/source-snapshot/anchor-2/cloudflare-ddos.md
08-audit/judge-runs/.escrow/calibration-aeo-a420c955.stage/source-snapshot/anchor-3/cloudflare-cdn.md
08-audit/judge-runs/.escrow/calibration-aeo-a420c955.stage/source-snapshot/slop-1/slop-1.md
08-audit/judge-runs/.escrow/calibration-aeo-a420c955.stage/source-snapshot/slop-2/slop-2.md
08-audit/judge-runs/.escrow/calibration-aeo-a420c955.stage/source-snapshot/slop-3/slop-3.md
08-audit/judge-runs/.escrow/calibration-aeo-c02d7988.secret
08-audit/judge-runs/.escrow/calibration-aeo-c02d7988.stage/items/anchor-1/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-c02d7988.stage/items/anchor-2/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-c02d7988.stage/items/anchor-3/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-c02d7988.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-c02d7988.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-c02d7988.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-c02d7988.stage/source-snapshot/anchor-1/cloudflare-dns.md
08-audit/judge-runs/.escrow/calibration-aeo-c02d7988.stage/source-snapshot/anchor-2/cloudflare-ddos.md
08-audit/judge-runs/.escrow/calibration-aeo-c02d7988.stage/source-snapshot/anchor-3/cloudflare-cdn.md
08-audit/judge-runs/.escrow/calibration-aeo-c02d7988.stage/source-snapshot/slop-1/slop-1.md
08-audit/judge-runs/.escrow/calibration-aeo-c02d7988.stage/source-snapshot/slop-2/slop-2.md
08-audit/judge-runs/.escrow/calibration-aeo-c02d7988.stage/source-snapshot/slop-3/slop-3.md
08-audit/judge-runs/.escrow/calibration-aeo-c82abff8.secret
08-audit/judge-runs/.escrow/calibration-aeo-c82abff8.stage/items/anchor-1/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-c82abff8.stage/items/anchor-2/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-c82abff8.stage/items/anchor-3/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-c82abff8.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-c82abff8.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-c82abff8.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-c82abff8.stage/source-snapshot/anchor-1/cloudflare-dns.md
08-audit/judge-runs/.escrow/calibration-aeo-c82abff8.stage/source-snapshot/anchor-2/cloudflare-ddos.md
08-audit/judge-runs/.escrow/calibration-aeo-c82abff8.stage/source-snapshot/anchor-3/cloudflare-cdn.md
08-audit/judge-runs/.escrow/calibration-aeo-c82abff8.stage/source-snapshot/slop-1/slop-1.md
08-audit/judge-runs/.escrow/calibration-aeo-c82abff8.stage/source-snapshot/slop-2/slop-2.md
08-audit/judge-runs/.escrow/calibration-aeo-c82abff8.stage/source-snapshot/slop-3/slop-3.md
08-audit/judge-runs/.escrow/calibration-aeo-d36908c7.secret
08-audit/judge-runs/.escrow/calibration-aeo-d36908c7.stage/items/anchor-1/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-d36908c7.stage/items/anchor-2/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-d36908c7.stage/items/anchor-3/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-d36908c7.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-d36908c7.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-d36908c7.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-d36908c7.stage/source-snapshot/anchor-1/cloudflare-dns.md
08-audit/judge-runs/.escrow/calibration-aeo-d36908c7.stage/source-snapshot/anchor-2/cloudflare-ddos.md
08-audit/judge-runs/.escrow/calibration-aeo-d36908c7.stage/source-snapshot/anchor-3/cloudflare-cdn.md
08-audit/judge-runs/.escrow/calibration-aeo-d36908c7.stage/source-snapshot/slop-1/slop-1.md
08-audit/judge-runs/.escrow/calibration-aeo-d36908c7.stage/source-snapshot/slop-2/slop-2.md
08-audit/judge-runs/.escrow/calibration-aeo-d36908c7.stage/source-snapshot/slop-3/slop-3.md
08-audit/judge-runs/.escrow/calibration-aeo-e44364c9.secret
08-audit/judge-runs/.escrow/calibration-aeo-e44364c9.stage/items/anchor-1/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-e44364c9.stage/items/anchor-2/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-e44364c9.stage/items/anchor-3/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-e44364c9.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-e44364c9.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-e44364c9.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-e44364c9.stage/source-snapshot/anchor-1/cloudflare-dns.md
08-audit/judge-runs/.escrow/calibration-aeo-e44364c9.stage/source-snapshot/anchor-2/cloudflare-ddos.md
08-audit/judge-runs/.escrow/calibration-aeo-e44364c9.stage/source-snapshot/anchor-3/cloudflare-cdn.md
08-audit/judge-runs/.escrow/calibration-aeo-e44364c9.stage/source-snapshot/slop-1/slop-1.md
08-audit/judge-runs/.escrow/calibration-aeo-e44364c9.stage/source-snapshot/slop-2/slop-2.md
08-audit/judge-runs/.escrow/calibration-aeo-e44364c9.stage/source-snapshot/slop-3/slop-3.md
08-audit/judge-runs/.escrow/calibration-aeo-e7495121.secret
08-audit/judge-runs/.escrow/calibration-aeo-e7495121.stage/items/anchor-1/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-e7495121.stage/items/anchor-2/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-e7495121.stage/items/anchor-3/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-e7495121.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-e7495121.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-e7495121.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/calibration-aeo-e7495121.stage/source-snapshot/anchor-1/cloudflare-dns.md
08-audit/judge-runs/.escrow/calibration-aeo-e7495121.stage/source-snapshot/anchor-2/cloudflare-ddos.md
08-audit/judge-runs/.escrow/calibration-aeo-e7495121.stage/source-snapshot/anchor-3/cloudflare-cdn.md
08-audit/judge-runs/.escrow/calibration-aeo-e7495121.stage/source-snapshot/slop-1/slop-1.md
08-audit/judge-runs/.escrow/calibration-aeo-e7495121.stage/source-snapshot/slop-2/slop-2.md
08-audit/judge-runs/.escrow/calibration-aeo-e7495121.stage/source-snapshot/slop-3/slop-3.md
08-audit/judge-runs/.escrow/calibration-digest-12c9cd68.secret
08-audit/judge-runs/.escrow/calibration-digest-12c9cd68.stage/items/anchor-1/content.txt
08-audit/judge-runs/.escrow/calibration-digest-12c9cd68.stage/items/anchor-2/content.txt
08-audit/judge-runs/.escrow/calibration-digest-12c9cd68.stage/items/anchor-3/content.txt
08-audit/judge-runs/.escrow/calibration-digest-12c9cd68.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/calibration-digest-12c9cd68.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/calibration-digest-12c9cd68.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/calibration-digest-12c9cd68.stage/source-snapshot/anchor-1/importai-481.md
08-audit/judge-runs/.escrow/calibration-digest-12c9cd68.stage/source-snapshot/anchor-2/importai-477.md
08-audit/judge-runs/.escrow/calibration-digest-12c9cd68.stage/source-snapshot/anchor-3/importai-474.md
08-audit/judge-runs/.escrow/calibration-digest-12c9cd68.stage/source-snapshot/slop-1/slop-1.md
08-audit/judge-runs/.escrow/calibration-digest-12c9cd68.stage/source-snapshot/slop-2/slop-2.md
08-audit/judge-runs/.escrow/calibration-digest-12c9cd68.stage/source-snapshot/slop-3/slop-3.md
08-audit/judge-runs/.escrow/calibration-digest-14cf79a7.secret
08-audit/judge-runs/.escrow/calibration-digest-14cf79a7.stage/items/anchor-1/content.txt
08-audit/judge-runs/.escrow/calibration-digest-14cf79a7.stage/items/anchor-2/content.txt
08-audit/judge-runs/.escrow/calibration-digest-14cf79a7.stage/items/anchor-3/content.txt
08-audit/judge-runs/.escrow/calibration-digest-14cf79a7.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/calibration-digest-14cf79a7.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/calibration-digest-14cf79a7.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/calibration-digest-14cf79a7.stage/source-snapshot/anchor-1/importai-481.md
08-audit/judge-runs/.escrow/calibration-digest-14cf79a7.stage/source-snapshot/anchor-2/importai-477.md
08-audit/judge-runs/.escrow/calibration-digest-14cf79a7.stage/source-snapshot/anchor-3/importai-474.md
08-audit/judge-runs/.escrow/calibration-digest-14cf79a7.stage/source-snapshot/slop-1/slop-1.md
08-audit/judge-runs/.escrow/calibration-digest-14cf79a7.stage/source-snapshot/slop-2/slop-2.md
08-audit/judge-runs/.escrow/calibration-digest-14cf79a7.stage/source-snapshot/slop-3/slop-3.md
08-audit/judge-runs/.escrow/calibration-digest-1877a643.secret
08-audit/judge-runs/.escrow/calibration-digest-1877a643.stage/items/anchor-1/content.txt
08-audit/judge-runs/.escrow/calibration-digest-1877a643.stage/items/anchor-2/content.txt
08-audit/judge-runs/.escrow/calibration-digest-1877a643.stage/items/anchor-3/content.txt
08-audit/judge-runs/.escrow/calibration-digest-1877a643.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/calibration-digest-1877a643.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/calibration-digest-1877a643.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/calibration-digest-1877a643.stage/source-snapshot/anchor-1/importai-481.md
08-audit/judge-runs/.escrow/calibration-digest-1877a643.stage/source-snapshot/anchor-2/importai-480.md
08-audit/judge-runs/.escrow/calibration-digest-1877a643.stage/source-snapshot/anchor-3/importai-474.md
08-audit/judge-runs/.escrow/calibration-digest-1877a643.stage/source-snapshot/slop-1/slop-1.md
08-audit/judge-runs/.escrow/calibration-digest-1877a643.stage/source-snapshot/slop-2/slop-2.md
08-audit/judge-runs/.escrow/calibration-digest-1877a643.stage/source-snapshot/slop-3/slop-3.md
08-audit/judge-runs/.escrow/calibration-digest-3b72d446.secret
08-audit/judge-runs/.escrow/calibration-digest-3b72d446.stage/items/anchor-1/content.txt
08-audit/judge-runs/.escrow/calibration-digest-3b72d446.stage/items/anchor-2/content.txt
08-audit/judge-runs/.escrow/calibration-digest-3b72d446.stage/items/anchor-3/content.txt
08-audit/judge-runs/.escrow/calibration-digest-3b72d446.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/calibration-digest-3b72d446.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/calibration-digest-3b72d446.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/calibration-digest-3b72d446.stage/source-snapshot/anchor-1/importai-481.md
08-audit/judge-runs/.escrow/calibration-digest-3b72d446.stage/source-snapshot/anchor-2/importai-480.md
08-audit/judge-runs/.escrow/calibration-digest-3b72d446.stage/source-snapshot/anchor-3/importai-474.md
08-audit/judge-runs/.escrow/calibration-digest-3b72d446.stage/source-snapshot/slop-1/slop-1.md
08-audit/judge-runs/.escrow/calibration-digest-3b72d446.stage/source-snapshot/slop-2/slop-2.md
08-audit/judge-runs/.escrow/calibration-digest-3b72d446.stage/source-snapshot/slop-3/slop-3.md
08-audit/judge-runs/.escrow/calibration-digest-46a47950.secret
08-audit/judge-runs/.escrow/calibration-digest-4e4b9cfe.secret
08-audit/judge-runs/.escrow/calibration-digest-5b072ba5.secret
08-audit/judge-runs/.escrow/calibration-digest-5b072ba5.stage/items/anchor-1/content.txt
08-audit/judge-runs/.escrow/calibration-digest-5b072ba5.stage/items/anchor-2/content.txt
08-audit/judge-runs/.escrow/calibration-digest-5b072ba5.stage/items/anchor-3/content.txt
08-audit/judge-runs/.escrow/calibration-digest-5b072ba5.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/calibration-digest-5b072ba5.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/calibration-digest-5b072ba5.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/calibration-digest-5b072ba5.stage/source-snapshot/anchor-1/importai-481.md
08-audit/judge-runs/.escrow/calibration-digest-5b072ba5.stage/source-snapshot/anchor-2/importai-477.md
08-audit/judge-runs/.escrow/calibration-digest-5b072ba5.stage/source-snapshot/anchor-3/importai-474.md
08-audit/judge-runs/.escrow/calibration-digest-5b072ba5.stage/source-snapshot/slop-1/slop-1.md
08-audit/judge-runs/.escrow/calibration-digest-5b072ba5.stage/source-snapshot/slop-2/slop-2.md
08-audit/judge-runs/.escrow/calibration-digest-5b072ba5.stage/source-snapshot/slop-3/slop-3.md
08-audit/judge-runs/.escrow/calibration-digest-5c037803.secret
08-audit/judge-runs/.escrow/calibration-digest-5c037803.stage/items/anchor-1/content.txt
08-audit/judge-runs/.escrow/calibration-digest-5c037803.stage/items/anchor-2/content.txt
08-audit/judge-runs/.escrow/calibration-digest-5c037803.stage/items/anchor-3/content.txt
08-audit/judge-runs/.escrow/calibration-digest-5c037803.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/calibration-digest-5c037803.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/calibration-digest-5c037803.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/calibration-digest-5c037803.stage/source-snapshot/anchor-1/importai-481.md
08-audit/judge-runs/.escrow/calibration-digest-5c037803.stage/source-snapshot/anchor-2/importai-477.md
08-audit/judge-runs/.escrow/calibration-digest-5c037803.stage/source-snapshot/anchor-3/importai-474.md
08-audit/judge-runs/.escrow/calibration-digest-5c037803.stage/source-snapshot/slop-1/slop-1.md
08-audit/judge-runs/.escrow/calibration-digest-5c037803.stage/source-snapshot/slop-2/slop-2.md
08-audit/judge-runs/.escrow/calibration-digest-5c037803.stage/source-snapshot/slop-3/slop-3.md
08-audit/judge-runs/.escrow/calibration-digest-9b3b2da1.secret
08-audit/judge-runs/.escrow/calibration-digest-9b3b2da1.stage/items/anchor-1/content.txt
08-audit/judge-runs/.escrow/calibration-digest-9b3b2da1.stage/items/anchor-2/content.txt
08-audit/judge-runs/.escrow/calibration-digest-9b3b2da1.stage/items/anchor-3/content.txt
08-audit/judge-runs/.escrow/calibration-digest-9b3b2da1.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/calibration-digest-9b3b2da1.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/calibration-digest-9b3b2da1.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/calibration-digest-9b3b2da1.stage/source-snapshot/anchor-1/importai-481.md
08-audit/judge-runs/.escrow/calibration-digest-9b3b2da1.stage/source-snapshot/anchor-2/importai-480.md
08-audit/judge-runs/.escrow/calibration-digest-9b3b2da1.stage/source-snapshot/anchor-3/importai-474.md
08-audit/judge-runs/.escrow/calibration-digest-9b3b2da1.stage/source-snapshot/slop-1/slop-1.md
08-audit/judge-runs/.escrow/calibration-digest-9b3b2da1.stage/source-snapshot/slop-2/slop-2.md
08-audit/judge-runs/.escrow/calibration-digest-9b3b2da1.stage/source-snapshot/slop-3/slop-3.md
08-audit/judge-runs/.escrow/calibration-digest-afee37ca.secret
08-audit/judge-runs/.escrow/calibration-digest-afee37ca.stage/items/anchor-1/content.txt
08-audit/judge-runs/.escrow/calibration-digest-afee37ca.stage/items/anchor-2/content.txt
08-audit/judge-runs/.escrow/calibration-digest-afee37ca.stage/items/anchor-3/content.txt
08-audit/judge-runs/.escrow/calibration-digest-afee37ca.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/calibration-digest-afee37ca.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/calibration-digest-afee37ca.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/calibration-digest-afee37ca.stage/source-snapshot/anchor-1/importai-481.md
08-audit/judge-runs/.escrow/calibration-digest-afee37ca.stage/source-snapshot/anchor-2/importai-477.md
08-audit/judge-runs/.escrow/calibration-digest-afee37ca.stage/source-snapshot/anchor-3/importai-474.md
08-audit/judge-runs/.escrow/calibration-digest-afee37ca.stage/source-snapshot/slop-1/slop-1.md
08-audit/judge-runs/.escrow/calibration-digest-afee37ca.stage/source-snapshot/slop-2/slop-2.md
08-audit/judge-runs/.escrow/calibration-digest-afee37ca.stage/source-snapshot/slop-3/slop-3.md
08-audit/judge-runs/.escrow/calibration-digest-bbe28788.secret
08-audit/judge-runs/.escrow/calibration-digest-bbe28788.stage/items/anchor-1/content.txt
08-audit/judge-runs/.escrow/calibration-digest-bbe28788.stage/items/anchor-2/content.txt
08-audit/judge-runs/.escrow/calibration-digest-bbe28788.stage/items/anchor-3/content.txt
08-audit/judge-runs/.escrow/calibration-digest-bbe28788.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/calibration-digest-bbe28788.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/calibration-digest-bbe28788.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/calibration-digest-bbe28788.stage/source-snapshot/anchor-1/importai-481.md
08-audit/judge-runs/.escrow/calibration-digest-bbe28788.stage/source-snapshot/anchor-2/importai-477.md
08-audit/judge-runs/.escrow/calibration-digest-bbe28788.stage/source-snapshot/anchor-3/importai-474.md
08-audit/judge-runs/.escrow/calibration-digest-bbe28788.stage/source-snapshot/slop-1/slop-1.md
08-audit/judge-runs/.escrow/calibration-digest-bbe28788.stage/source-snapshot/slop-2/slop-2.md
08-audit/judge-runs/.escrow/calibration-digest-bbe28788.stage/source-snapshot/slop-3/slop-3.md
08-audit/judge-runs/.escrow/calibration-digest-bc8af65a.secret
08-audit/judge-runs/.escrow/calibration-digest-bc8af65a.stage/items/anchor-1/content.txt
08-audit/judge-runs/.escrow/calibration-digest-bc8af65a.stage/items/anchor-2/content.txt
08-audit/judge-runs/.escrow/calibration-digest-bc8af65a.stage/items/anchor-3/content.txt
08-audit/judge-runs/.escrow/calibration-digest-bc8af65a.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/calibration-digest-bc8af65a.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/calibration-digest-bc8af65a.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/calibration-digest-bc8af65a.stage/source-snapshot/anchor-1/importai-481.md
08-audit/judge-runs/.escrow/calibration-digest-bc8af65a.stage/source-snapshot/anchor-2/importai-477.md
08-audit/judge-runs/.escrow/calibration-digest-bc8af65a.stage/source-snapshot/anchor-3/importai-474.md
08-audit/judge-runs/.escrow/calibration-digest-bc8af65a.stage/source-snapshot/slop-1/slop-1.md
08-audit/judge-runs/.escrow/calibration-digest-bc8af65a.stage/source-snapshot/slop-2/slop-2.md
08-audit/judge-runs/.escrow/calibration-digest-bc8af65a.stage/source-snapshot/slop-3/slop-3.md
08-audit/judge-runs/.escrow/calibration-email-82875479.secret
08-audit/judge-runs/.escrow/calibration-email-82875479.stage/items/anchor-1/content.txt
08-audit/judge-runs/.escrow/calibration-email-82875479.stage/items/anchor-2/content.txt
08-audit/judge-runs/.escrow/calibration-email-82875479.stage/items/anchor-3/content.txt
08-audit/judge-runs/.escrow/calibration-email-82875479.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/calibration-email-82875479.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/calibration-email-82875479.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/calibration-email-82875479.stage/source-snapshot/anchor-1/notesnook.txt
08-audit/judge-runs/.escrow/calibration-email-82875479.stage/source-snapshot/anchor-2/speechling.txt
08-audit/judge-runs/.escrow/calibration-email-82875479.stage/source-snapshot/anchor-3/sila.txt
08-audit/judge-runs/.escrow/calibration-email-82875479.stage/source-snapshot/slop-1/slop-1.txt
08-audit/judge-runs/.escrow/calibration-email-82875479.stage/source-snapshot/slop-2/slop-2.txt
08-audit/judge-runs/.escrow/calibration-email-82875479.stage/source-snapshot/slop-3/slop-3.txt
08-audit/judge-runs/.escrow/calibration-email-8f9afa7c.secret
08-audit/judge-runs/.escrow/calibration-email-910bb708.secret
08-audit/judge-runs/.escrow/calibration-email-968ab29a.secret
08-audit/judge-runs/.escrow/calibration-email-968ab29a.stage/items/anchor-1/content.txt
08-audit/judge-runs/.escrow/calibration-email-968ab29a.stage/items/anchor-2/content.txt
08-audit/judge-runs/.escrow/calibration-email-968ab29a.stage/items/anchor-3/content.txt
08-audit/judge-runs/.escrow/calibration-email-968ab29a.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/calibration-email-968ab29a.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/calibration-email-968ab29a.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/calibration-email-968ab29a.stage/source-snapshot/anchor-1/notesnook.txt
08-audit/judge-runs/.escrow/calibration-email-968ab29a.stage/source-snapshot/anchor-2/speechling.txt
08-audit/judge-runs/.escrow/calibration-email-968ab29a.stage/source-snapshot/anchor-3/sila.txt
08-audit/judge-runs/.escrow/calibration-email-968ab29a.stage/source-snapshot/slop-1/slop-1.txt
08-audit/judge-runs/.escrow/calibration-email-968ab29a.stage/source-snapshot/slop-2/slop-2.txt
08-audit/judge-runs/.escrow/calibration-email-968ab29a.stage/source-snapshot/slop-3/slop-3.txt
08-audit/judge-runs/.escrow/calibration-email-d80ad290.secret
08-audit/judge-runs/.escrow/calibration-email-d80ad290.stage/items/anchor-1/content.txt
08-audit/judge-runs/.escrow/calibration-email-d80ad290.stage/items/anchor-2/content.txt
08-audit/judge-runs/.escrow/calibration-email-d80ad290.stage/items/anchor-3/content.txt
08-audit/judge-runs/.escrow/calibration-email-d80ad290.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/calibration-email-d80ad290.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/calibration-email-d80ad290.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/calibration-email-d80ad290.stage/source-snapshot/anchor-1/notesnook.txt
08-audit/judge-runs/.escrow/calibration-email-d80ad290.stage/source-snapshot/anchor-2/speechling.txt
08-audit/judge-runs/.escrow/calibration-email-d80ad290.stage/source-snapshot/anchor-3/sila.txt
08-audit/judge-runs/.escrow/calibration-email-d80ad290.stage/source-snapshot/slop-1/slop-1.txt
08-audit/judge-runs/.escrow/calibration-email-d80ad290.stage/source-snapshot/slop-2/slop-2.txt
08-audit/judge-runs/.escrow/calibration-email-d80ad290.stage/source-snapshot/slop-3/slop-3.txt
08-audit/judge-runs/.escrow/calibration-script-7ed8c4b4.secret
08-audit/judge-runs/.escrow/calibration-script-7ed8c4b4.stage/items/anchor-1/content.txt
08-audit/judge-runs/.escrow/calibration-script-7ed8c4b4.stage/items/anchor-2/content.txt
08-audit/judge-runs/.escrow/calibration-script-7ed8c4b4.stage/items/anchor-3/content.txt
08-audit/judge-runs/.escrow/calibration-script-7ed8c4b4.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/calibration-script-7ed8c4b4.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/calibration-script-7ed8c4b4.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/calibration-script-7ed8c4b4.stage/source-snapshot/anchor-1/jobs-calligraphy.txt
08-audit/judge-runs/.escrow/calibration-script-7ed8c4b4.stage/source-snapshot/anchor-2/sivers-movement.txt
08-audit/judge-runs/.escrow/calibration-script-7ed8c4b4.stage/source-snapshot/anchor-3/founder-edit-take.txt
08-audit/judge-runs/.escrow/calibration-script-7ed8c4b4.stage/source-snapshot/slop-1/slop-1.txt
08-audit/judge-runs/.escrow/calibration-script-7ed8c4b4.stage/source-snapshot/slop-2/slop-2.txt
08-audit/judge-runs/.escrow/calibration-script-7ed8c4b4.stage/source-snapshot/slop-3/slop-3.txt
08-audit/judge-runs/.escrow/calibration-script-8eb4afb9.secret
08-audit/judge-runs/.escrow/calibration-script-95661e36.secret
08-audit/judge-runs/.escrow/calibration-script-ac4c62b1.secret
08-audit/judge-runs/.escrow/calibration-script-ac4c62b1.stage/items/anchor-1/content.txt
08-audit/judge-runs/.escrow/calibration-script-ac4c62b1.stage/items/anchor-2/content.txt
08-audit/judge-runs/.escrow/calibration-script-ac4c62b1.stage/items/anchor-3/content.txt
08-audit/judge-runs/.escrow/calibration-script-ac4c62b1.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/calibration-script-ac4c62b1.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/calibration-script-ac4c62b1.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/calibration-script-ac4c62b1.stage/source-snapshot/anchor-1/jobs-calligraphy.txt
08-audit/judge-runs/.escrow/calibration-script-ac4c62b1.stage/source-snapshot/anchor-2/sivers-movement.txt
08-audit/judge-runs/.escrow/calibration-script-ac4c62b1.stage/source-snapshot/anchor-3/founder-edit-take.txt
08-audit/judge-runs/.escrow/calibration-script-ac4c62b1.stage/source-snapshot/slop-1/slop-1.txt
08-audit/judge-runs/.escrow/calibration-script-ac4c62b1.stage/source-snapshot/slop-2/slop-2.txt
08-audit/judge-runs/.escrow/calibration-script-ac4c62b1.stage/source-snapshot/slop-3/slop-3.txt
08-audit/judge-runs/.escrow/calibration-script-d0086b46.secret
08-audit/judge-runs/.escrow/calibration-script-d0086b46.stage/items/anchor-1/content.txt
08-audit/judge-runs/.escrow/calibration-script-d0086b46.stage/items/anchor-2/content.txt
08-audit/judge-runs/.escrow/calibration-script-d0086b46.stage/items/anchor-3/content.txt
08-audit/judge-runs/.escrow/calibration-script-d0086b46.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/calibration-script-d0086b46.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/calibration-script-d0086b46.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/calibration-script-d0086b46.stage/source-snapshot/anchor-1/jobs-calligraphy.txt
08-audit/judge-runs/.escrow/calibration-script-d0086b46.stage/source-snapshot/anchor-2/sivers-movement.txt
08-audit/judge-runs/.escrow/calibration-script-d0086b46.stage/source-snapshot/anchor-3/founder-edit-take.txt
08-audit/judge-runs/.escrow/calibration-script-d0086b46.stage/source-snapshot/slop-1/slop-1.txt
08-audit/judge-runs/.escrow/calibration-script-d0086b46.stage/source-snapshot/slop-2/slop-2.txt
08-audit/judge-runs/.escrow/calibration-script-d0086b46.stage/source-snapshot/slop-3/slop-3.txt
08-audit/judge-runs/.escrow/calibration-script-db4888d5.secret
08-audit/judge-runs/.escrow/calibration-script-db4888d5.stage/items/anchor-1/content.txt
08-audit/judge-runs/.escrow/calibration-script-db4888d5.stage/items/anchor-2/content.txt
08-audit/judge-runs/.escrow/calibration-script-db4888d5.stage/items/anchor-3/content.txt
08-audit/judge-runs/.escrow/calibration-script-db4888d5.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/calibration-script-db4888d5.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/calibration-script-db4888d5.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/calibration-script-db4888d5.stage/source-snapshot/anchor-1/jobs-calligraphy.txt
08-audit/judge-runs/.escrow/calibration-script-db4888d5.stage/source-snapshot/anchor-2/sivers-movement.txt
08-audit/judge-runs/.escrow/calibration-script-db4888d5.stage/source-snapshot/anchor-3/founder-edit-take.txt
08-audit/judge-runs/.escrow/calibration-script-db4888d5.stage/source-snapshot/slop-1/slop-1.txt
08-audit/judge-runs/.escrow/calibration-script-db4888d5.stage/source-snapshot/slop-2/slop-2.txt
08-audit/judge-runs/.escrow/calibration-script-db4888d5.stage/source-snapshot/slop-3/slop-3.txt
08-audit/judge-runs/.escrow/calibration-still-08085a13.secret
08-audit/judge-runs/.escrow/calibration-still-08085a13.stage/items/anchor-1/frames/001.png
08-audit/judge-runs/.escrow/calibration-still-08085a13.stage/items/anchor-1/timeline.json
08-audit/judge-runs/.escrow/calibration-still-08085a13.stage/items/anchor-2/frames/001.png
08-audit/judge-runs/.escrow/calibration-still-08085a13.stage/items/anchor-2/timeline.json
08-audit/judge-runs/.escrow/calibration-still-08085a13.stage/items/anchor-3/frames/001.png
08-audit/judge-runs/.escrow/calibration-still-08085a13.stage/items/anchor-3/timeline.json
08-audit/judge-runs/.escrow/calibration-still-08085a13.stage/items/slop-1/frames/001.png
08-audit/judge-runs/.escrow/calibration-still-08085a13.stage/items/slop-1/timeline.json
08-audit/judge-runs/.escrow/calibration-still-08085a13.stage/items/slop-2/frames/001.png
08-audit/judge-runs/.escrow/calibration-still-08085a13.stage/items/slop-2/timeline.json
08-audit/judge-runs/.escrow/calibration-still-08085a13.stage/items/slop-3/frames/001.png
08-audit/judge-runs/.escrow/calibration-still-08085a13.stage/items/slop-3/timeline.json
08-audit/judge-runs/.escrow/calibration-still-08085a13.stage/source-snapshot/anchor-1/linear.app.png
08-audit/judge-runs/.escrow/calibration-still-08085a13.stage/source-snapshot/anchor-2/stripe.com.png
08-audit/judge-runs/.escrow/calibration-still-08085a13.stage/source-snapshot/anchor-3/resend.com.png
08-audit/judge-runs/.escrow/calibration-still-08085a13.stage/source-snapshot/slop-1/slop-1.png
08-audit/judge-runs/.escrow/calibration-still-08085a13.stage/source-snapshot/slop-2/slop-2.png
08-audit/judge-runs/.escrow/calibration-still-08085a13.stage/source-snapshot/slop-3/slop-3.png
08-audit/judge-runs/.escrow/calibration-still-14979afc.secret
08-audit/judge-runs/.escrow/calibration-still-14979afc.stage/items/anchor-1/frames/001.png
08-audit/judge-runs/.escrow/calibration-still-14979afc.stage/items/anchor-1/timeline.json
08-audit/judge-runs/.escrow/calibration-still-14979afc.stage/items/anchor-2/frames/001.png
08-audit/judge-runs/.escrow/calibration-still-14979afc.stage/items/anchor-2/timeline.json
08-audit/judge-runs/.escrow/calibration-still-14979afc.stage/items/anchor-3/frames/001.png
08-audit/judge-runs/.escrow/calibration-still-14979afc.stage/items/anchor-3/timeline.json
08-audit/judge-runs/.escrow/calibration-still-14979afc.stage/items/slop-1/frames/001.png
08-audit/judge-runs/.escrow/calibration-still-14979afc.stage/items/slop-1/timeline.json
08-audit/judge-runs/.escrow/calibration-still-14979afc.stage/items/slop-2/frames/001.png
08-audit/judge-runs/.escrow/calibration-still-14979afc.stage/items/slop-2/timeline.json
08-audit/judge-runs/.escrow/calibration-still-14979afc.stage/items/slop-3/frames/001.png
08-audit/judge-runs/.escrow/calibration-still-14979afc.stage/items/slop-3/timeline.json
08-audit/judge-runs/.escrow/calibration-still-14979afc.stage/source-snapshot/anchor-1/linear.app.png
08-audit/judge-runs/.escrow/calibration-still-14979afc.stage/source-snapshot/anchor-2/stripe.com.png
08-audit/judge-runs/.escrow/calibration-still-14979afc.stage/source-snapshot/anchor-3/resend.com.png
08-audit/judge-runs/.escrow/calibration-still-14979afc.stage/source-snapshot/slop-1/slop-1.png
08-audit/judge-runs/.escrow/calibration-still-14979afc.stage/source-snapshot/slop-2/slop-2.png
08-audit/judge-runs/.escrow/calibration-still-14979afc.stage/source-snapshot/slop-3/slop-3.png
08-audit/judge-runs/.escrow/calibration-still-1a5289a4.secret
08-audit/judge-runs/.escrow/calibration-still-6a494f74.secret
08-audit/judge-runs/.escrow/calibration-still-6a494f74.stage/items/anchor-1/frames/001.png
08-audit/judge-runs/.escrow/calibration-still-6a494f74.stage/items/anchor-1/timeline.json
08-audit/judge-runs/.escrow/calibration-still-6a494f74.stage/items/anchor-2/frames/001.png
08-audit/judge-runs/.escrow/calibration-still-6a494f74.stage/items/anchor-2/timeline.json
08-audit/judge-runs/.escrow/calibration-still-6a494f74.stage/items/anchor-3/frames/001.png
08-audit/judge-runs/.escrow/calibration-still-6a494f74.stage/items/anchor-3/timeline.json
08-audit/judge-runs/.escrow/calibration-still-6a494f74.stage/items/slop-1/frames/001.png
08-audit/judge-runs/.escrow/calibration-still-6a494f74.stage/items/slop-1/timeline.json
08-audit/judge-runs/.escrow/calibration-still-6a494f74.stage/items/slop-2/frames/001.png
08-audit/judge-runs/.escrow/calibration-still-6a494f74.stage/items/slop-2/timeline.json
08-audit/judge-runs/.escrow/calibration-still-6a494f74.stage/items/slop-3/frames/001.png
08-audit/judge-runs/.escrow/calibration-still-6a494f74.stage/items/slop-3/timeline.json
08-audit/judge-runs/.escrow/calibration-still-6a494f74.stage/source-snapshot/anchor-1/linear.app.png
08-audit/judge-runs/.escrow/calibration-still-6a494f74.stage/source-snapshot/anchor-2/stripe.com.png
08-audit/judge-runs/.escrow/calibration-still-6a494f74.stage/source-snapshot/anchor-3/resend.com.png
08-audit/judge-runs/.escrow/calibration-still-6a494f74.stage/source-snapshot/slop-1/slop-1.png
08-audit/judge-runs/.escrow/calibration-still-6a494f74.stage/source-snapshot/slop-2/slop-2.png
08-audit/judge-runs/.escrow/calibration-still-6a494f74.stage/source-snapshot/slop-3/slop-3.png
08-audit/judge-runs/.escrow/calibration-still-879253d1.secret
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.secret
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/anchor-1/frames/001.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/anchor-1/frames/002.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/anchor-1/frames/003.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/anchor-1/frames/004.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/anchor-1/frames/005.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/anchor-1/frames/006.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/anchor-1/frames/007.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/anchor-1/timeline.json
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/anchor-1/transcript.txt
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/anchor-2/frames/001.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/anchor-2/frames/002.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/anchor-2/frames/003.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/anchor-2/frames/004.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/anchor-2/frames/005.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/anchor-2/frames/006.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/anchor-2/frames/007.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/anchor-2/timeline.json
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/anchor-2/transcript.txt
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/anchor-3/frames/001.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/anchor-3/frames/002.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/anchor-3/frames/003.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/anchor-3/frames/004.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/anchor-3/frames/005.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/anchor-3/frames/006.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/anchor-3/frames/007.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/anchor-3/timeline.json
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/anchor-3/transcript.txt
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/slop-1/frames/001.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/slop-1/frames/002.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/slop-1/frames/003.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/slop-1/frames/004.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/slop-1/frames/005.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/slop-1/frames/006.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/slop-1/frames/007.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/slop-1/timeline.json
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/slop-1/transcript.txt
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/slop-2/frames/001.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/slop-2/frames/002.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/slop-2/frames/003.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/slop-2/frames/004.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/slop-2/frames/005.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/slop-2/frames/006.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/slop-2/frames/007.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/slop-2/timeline.json
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/slop-2/transcript.txt
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/slop-3/frames/001.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/slop-3/frames/002.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/slop-3/frames/003.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/slop-3/frames/004.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/slop-3/frames/005.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/slop-3/frames/006.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/slop-3/frames/007.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/slop-3/timeline.json
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/items/slop-3/transcript.txt
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/anchor-1/sizzle-founder-take/f01.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/anchor-1/sizzle-founder-take/f02.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/anchor-1/sizzle-founder-take/f03.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/anchor-1/sizzle-founder-take/f04.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/anchor-1/sizzle-founder-take/f05.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/anchor-1/sizzle-founder-take/f06.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/anchor-1/sizzle-founder-take/f07.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/anchor-1/sizzle-founder-take/timeline.json
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/anchor-1/sizzle-founder-take/transcript.txt
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/anchor-2/spline-intro/f01.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/anchor-2/spline-intro/f02.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/anchor-2/spline-intro/f03.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/anchor-2/spline-intro/f04.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/anchor-2/spline-intro/f05.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/anchor-2/spline-intro/f06.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/anchor-2/spline-intro/f07.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/anchor-2/spline-intro/timeline.json
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/anchor-2/spline-intro/transcript.txt
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/anchor-3/fireship-redis/f01.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/anchor-3/fireship-redis/f02.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/anchor-3/fireship-redis/f03.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/anchor-3/fireship-redis/f04.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/anchor-3/fireship-redis/f05.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/anchor-3/fireship-redis/f06.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/anchor-3/fireship-redis/f07.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/anchor-3/fireship-redis/timeline.json
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/anchor-3/fireship-redis/transcript.txt
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/slop-1/slop-1/f01.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/slop-1/slop-1/f02.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/slop-1/slop-1/f03.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/slop-1/slop-1/f04.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/slop-1/slop-1/f05.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/slop-1/slop-1/f06.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/slop-1/slop-1/f07.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/slop-1/slop-1/timeline.json
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/slop-1/slop-1/transcript.txt
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/slop-2/slop-2/f01.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/slop-2/slop-2/f02.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/slop-2/slop-2/f03.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/slop-2/slop-2/f04.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/slop-2/slop-2/f05.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/slop-2/slop-2/f06.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/slop-2/slop-2/f07.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/slop-2/slop-2/timeline.json
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/slop-2/slop-2/transcript.txt
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/slop-3/slop-3/f01.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/slop-3/slop-3/f02.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/slop-3/slop-3/f03.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/slop-3/slop-3/f04.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/slop-3/slop-3/f05.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/slop-3/slop-3/f06.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/slop-3/slop-3/f07.png
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/slop-3/slop-3/timeline.json
08-audit/judge-runs/.escrow/calibration-video-69ec6bc3.stage/source-snapshot/slop-3/slop-3/transcript.txt
08-audit/judge-runs/.escrow/calibration-video-86bee9f3.secret
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.secret
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/anchor-1/frames/001.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/anchor-1/frames/002.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/anchor-1/frames/003.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/anchor-1/frames/004.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/anchor-1/frames/005.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/anchor-1/frames/006.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/anchor-1/frames/007.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/anchor-1/timeline.json
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/anchor-1/transcript.txt
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/anchor-2/frames/001.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/anchor-2/frames/002.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/anchor-2/frames/003.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/anchor-2/frames/004.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/anchor-2/frames/005.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/anchor-2/frames/006.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/anchor-2/frames/007.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/anchor-2/timeline.json
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/anchor-2/transcript.txt
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/anchor-3/frames/001.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/anchor-3/frames/002.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/anchor-3/frames/003.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/anchor-3/frames/004.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/anchor-3/frames/005.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/anchor-3/frames/006.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/anchor-3/frames/007.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/anchor-3/timeline.json
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/anchor-3/transcript.txt
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/slop-1/frames/001.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/slop-1/frames/002.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/slop-1/frames/003.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/slop-1/frames/004.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/slop-1/frames/005.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/slop-1/frames/006.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/slop-1/frames/007.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/slop-1/timeline.json
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/slop-1/transcript.txt
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/slop-2/frames/001.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/slop-2/frames/002.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/slop-2/frames/003.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/slop-2/frames/004.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/slop-2/frames/005.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/slop-2/frames/006.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/slop-2/frames/007.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/slop-2/timeline.json
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/slop-2/transcript.txt
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/slop-3/frames/001.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/slop-3/frames/002.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/slop-3/frames/003.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/slop-3/frames/004.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/slop-3/frames/005.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/slop-3/frames/006.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/slop-3/frames/007.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/slop-3/timeline.json
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/items/slop-3/transcript.txt
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/anchor-1/sizzle-founder-take/f01.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/anchor-1/sizzle-founder-take/f02.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/anchor-1/sizzle-founder-take/f03.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/anchor-1/sizzle-founder-take/f04.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/anchor-1/sizzle-founder-take/f05.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/anchor-1/sizzle-founder-take/f06.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/anchor-1/sizzle-founder-take/f07.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/anchor-1/sizzle-founder-take/timeline.json
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/anchor-1/sizzle-founder-take/transcript.txt
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/anchor-2/spline-intro/f01.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/anchor-2/spline-intro/f02.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/anchor-2/spline-intro/f03.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/anchor-2/spline-intro/f04.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/anchor-2/spline-intro/f05.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/anchor-2/spline-intro/f06.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/anchor-2/spline-intro/f07.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/anchor-2/spline-intro/timeline.json
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/anchor-2/spline-intro/transcript.txt
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/anchor-3/fireship-redis/f01.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/anchor-3/fireship-redis/f02.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/anchor-3/fireship-redis/f03.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/anchor-3/fireship-redis/f04.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/anchor-3/fireship-redis/f05.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/anchor-3/fireship-redis/f06.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/anchor-3/fireship-redis/f07.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/anchor-3/fireship-redis/timeline.json
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/anchor-3/fireship-redis/transcript.txt
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/slop-1/slop-1/f01.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/slop-1/slop-1/f02.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/slop-1/slop-1/f03.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/slop-1/slop-1/f04.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/slop-1/slop-1/f05.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/slop-1/slop-1/f06.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/slop-1/slop-1/f07.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/slop-1/slop-1/timeline.json
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/slop-1/slop-1/transcript.txt
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/slop-2/slop-2/f01.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/slop-2/slop-2/f02.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/slop-2/slop-2/f03.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/slop-2/slop-2/f04.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/slop-2/slop-2/f05.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/slop-2/slop-2/f06.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/slop-2/slop-2/f07.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/slop-2/slop-2/timeline.json
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/slop-2/slop-2/transcript.txt
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/slop-3/slop-3/f01.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/slop-3/slop-3/f02.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/slop-3/slop-3/f03.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/slop-3/slop-3/f04.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/slop-3/slop-3/f05.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/slop-3/slop-3/f06.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/slop-3/slop-3/f07.png
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/slop-3/slop-3/timeline.json
08-audit/judge-runs/.escrow/calibration-video-9e5aa671.stage/source-snapshot/slop-3/slop-3/transcript.txt
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.secret
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/anchor-1/frames/001.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/anchor-1/frames/002.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/anchor-1/frames/003.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/anchor-1/frames/004.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/anchor-1/frames/005.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/anchor-1/frames/006.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/anchor-1/frames/007.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/anchor-1/timeline.json
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/anchor-1/transcript.txt
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/anchor-2/frames/001.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/anchor-2/frames/002.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/anchor-2/frames/003.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/anchor-2/frames/004.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/anchor-2/frames/005.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/anchor-2/frames/006.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/anchor-2/frames/007.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/anchor-2/timeline.json
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/anchor-2/transcript.txt
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/anchor-3/frames/001.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/anchor-3/frames/002.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/anchor-3/frames/003.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/anchor-3/frames/004.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/anchor-3/frames/005.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/anchor-3/frames/006.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/anchor-3/frames/007.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/anchor-3/timeline.json
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/anchor-3/transcript.txt
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/slop-1/frames/001.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/slop-1/frames/002.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/slop-1/frames/003.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/slop-1/frames/004.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/slop-1/frames/005.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/slop-1/frames/006.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/slop-1/frames/007.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/slop-1/timeline.json
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/slop-1/transcript.txt
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/slop-2/frames/001.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/slop-2/frames/002.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/slop-2/frames/003.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/slop-2/frames/004.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/slop-2/frames/005.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/slop-2/frames/006.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/slop-2/frames/007.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/slop-2/timeline.json
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/slop-2/transcript.txt
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/slop-3/frames/001.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/slop-3/frames/002.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/slop-3/frames/003.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/slop-3/frames/004.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/slop-3/frames/005.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/slop-3/frames/006.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/slop-3/frames/007.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/slop-3/timeline.json
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/items/slop-3/transcript.txt
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/anchor-1/sizzle-founder-take/f01.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/anchor-1/sizzle-founder-take/f02.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/anchor-1/sizzle-founder-take/f03.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/anchor-1/sizzle-founder-take/f04.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/anchor-1/sizzle-founder-take/f05.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/anchor-1/sizzle-founder-take/f06.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/anchor-1/sizzle-founder-take/f07.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/anchor-1/sizzle-founder-take/timeline.json
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/anchor-1/sizzle-founder-take/transcript.txt
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/anchor-2/spline-intro/f01.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/anchor-2/spline-intro/f02.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/anchor-2/spline-intro/f03.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/anchor-2/spline-intro/f04.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/anchor-2/spline-intro/f05.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/anchor-2/spline-intro/f06.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/anchor-2/spline-intro/f07.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/anchor-2/spline-intro/timeline.json
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/anchor-2/spline-intro/transcript.txt
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/anchor-3/fireship-redis/f01.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/anchor-3/fireship-redis/f02.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/anchor-3/fireship-redis/f03.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/anchor-3/fireship-redis/f04.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/anchor-3/fireship-redis/f05.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/anchor-3/fireship-redis/f06.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/anchor-3/fireship-redis/f07.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/anchor-3/fireship-redis/timeline.json
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/anchor-3/fireship-redis/transcript.txt
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/slop-1/slop-1/f01.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/slop-1/slop-1/f02.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/slop-1/slop-1/f03.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/slop-1/slop-1/f04.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/slop-1/slop-1/f05.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/slop-1/slop-1/f06.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/slop-1/slop-1/f07.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/slop-1/slop-1/timeline.json
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/slop-1/slop-1/transcript.txt
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/slop-2/slop-2/f01.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/slop-2/slop-2/f02.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/slop-2/slop-2/f03.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/slop-2/slop-2/f04.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/slop-2/slop-2/f05.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/slop-2/slop-2/f06.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/slop-2/slop-2/f07.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/slop-2/slop-2/timeline.json
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/slop-2/slop-2/transcript.txt
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/slop-3/slop-3/f01.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/slop-3/slop-3/f02.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/slop-3/slop-3/f03.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/slop-3/slop-3/f04.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/slop-3/slop-3/f05.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/slop-3/slop-3/f06.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/slop-3/slop-3/f07.png
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/slop-3/slop-3/timeline.json
08-audit/judge-runs/.escrow/calibration-video-cd04f75c.stage/source-snapshot/slop-3/slop-3/transcript.txt
08-audit/judge-runs/.escrow/calibration-video-cd4e323f.secret
08-audit/judge-runs/.escrow/run-aeo-4fb96eca.secret
08-audit/judge-runs/.escrow/run-aeo-4fb96eca.stage/items/candidate/content.txt
08-audit/judge-runs/.escrow/run-aeo-4fb96eca.stage/items/comparison/content.txt
08-audit/judge-runs/.escrow/run-aeo-4fb96eca.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/run-aeo-4fb96eca.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/run-aeo-4fb96eca.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/run-aeo-4fb96eca.stage/source-snapshot/candidate/index.html
08-audit/judge-runs/.escrow/run-aeo-4fb96eca.stage/source-snapshot/comparison/comparison.txt
08-audit/judge-runs/.escrow/run-aeo-4fb96eca.stage/source-snapshot/slop-1/slop-1.txt
08-audit/judge-runs/.escrow/run-aeo-4fb96eca.stage/source-snapshot/slop-2/slop-2.txt
08-audit/judge-runs/.escrow/run-aeo-4fb96eca.stage/source-snapshot/slop-3/slop-3.txt
08-audit/judge-runs/.escrow/run-digest-111d1a19.secret
08-audit/judge-runs/.escrow/run-digest-111d1a19.stage/items/candidate/content.txt
08-audit/judge-runs/.escrow/run-digest-111d1a19.stage/items/comparison/content.txt
08-audit/judge-runs/.escrow/run-digest-111d1a19.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/run-digest-111d1a19.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/run-digest-111d1a19.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/run-digest-111d1a19.stage/source-snapshot/candidate/digest.md
08-audit/judge-runs/.escrow/run-digest-111d1a19.stage/source-snapshot/comparison/comparison.txt
08-audit/judge-runs/.escrow/run-digest-111d1a19.stage/source-snapshot/slop-1/slop-1.txt
08-audit/judge-runs/.escrow/run-digest-111d1a19.stage/source-snapshot/slop-2/slop-2.txt
08-audit/judge-runs/.escrow/run-digest-111d1a19.stage/source-snapshot/slop-3/slop-3.txt
08-audit/judge-runs/.escrow/run-digest-5554235e.secret
08-audit/judge-runs/.escrow/run-digest-6d9079f7.secret
08-audit/judge-runs/.escrow/run-digest-7c89c5ed.secret
08-audit/judge-runs/.escrow/run-digest-d9f57c4a.secret
08-audit/judge-runs/.escrow/run-digest-e55e130c.secret
08-audit/judge-runs/.escrow/run-digest-e55e130c.stage/items/candidate/content.txt
08-audit/judge-runs/.escrow/run-digest-e55e130c.stage/items/comparison/content.txt
08-audit/judge-runs/.escrow/run-digest-e55e130c.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/run-digest-e55e130c.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/run-digest-e55e130c.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/run-digest-e55e130c.stage/source-snapshot/candidate/digest.md
08-audit/judge-runs/.escrow/run-digest-e55e130c.stage/source-snapshot/comparison/comparison.txt
08-audit/judge-runs/.escrow/run-digest-e55e130c.stage/source-snapshot/slop-1/slop-1.txt
08-audit/judge-runs/.escrow/run-digest-e55e130c.stage/source-snapshot/slop-2/slop-2.txt
08-audit/judge-runs/.escrow/run-digest-e55e130c.stage/source-snapshot/slop-3/slop-3.txt
08-audit/judge-runs/.escrow/run-email-03ffe74c.secret
08-audit/judge-runs/.escrow/run-email-03ffe74c.stage/items/candidate/content.txt
08-audit/judge-runs/.escrow/run-email-03ffe74c.stage/items/comparison/content.txt
08-audit/judge-runs/.escrow/run-email-03ffe74c.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/run-email-03ffe74c.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/run-email-03ffe74c.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/run-email-03ffe74c.stage/source-snapshot/candidate/warm.eml
08-audit/judge-runs/.escrow/run-email-03ffe74c.stage/source-snapshot/comparison/comparison.txt
08-audit/judge-runs/.escrow/run-email-03ffe74c.stage/source-snapshot/slop-1/slop-1.txt
08-audit/judge-runs/.escrow/run-email-03ffe74c.stage/source-snapshot/slop-2/slop-2.txt
08-audit/judge-runs/.escrow/run-email-03ffe74c.stage/source-snapshot/slop-3/slop-3.txt
08-audit/judge-runs/.escrow/run-email-166e5525.secret
08-audit/judge-runs/.escrow/run-email-166e5525.stage/items/candidate/content.txt
08-audit/judge-runs/.escrow/run-email-166e5525.stage/items/comparison/content.txt
08-audit/judge-runs/.escrow/run-email-166e5525.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/run-email-166e5525.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/run-email-166e5525.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/run-email-166e5525.stage/source-snapshot/candidate/cold.eml
08-audit/judge-runs/.escrow/run-email-166e5525.stage/source-snapshot/comparison/comparison.txt
08-audit/judge-runs/.escrow/run-email-166e5525.stage/source-snapshot/slop-1/slop-1.txt
08-audit/judge-runs/.escrow/run-email-166e5525.stage/source-snapshot/slop-2/slop-2.txt
08-audit/judge-runs/.escrow/run-email-166e5525.stage/source-snapshot/slop-3/slop-3.txt
08-audit/judge-runs/.escrow/run-email-24c6e6de.secret
08-audit/judge-runs/.escrow/run-email-24c6e6de.stage/items/candidate/content.txt
08-audit/judge-runs/.escrow/run-email-24c6e6de.stage/items/comparison/content.txt
08-audit/judge-runs/.escrow/run-email-24c6e6de.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/run-email-24c6e6de.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/run-email-24c6e6de.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/run-email-24c6e6de.stage/source-snapshot/candidate/warm.eml
08-audit/judge-runs/.escrow/run-email-24c6e6de.stage/source-snapshot/comparison/comparison.txt
08-audit/judge-runs/.escrow/run-email-24c6e6de.stage/source-snapshot/slop-1/slop-1.txt
08-audit/judge-runs/.escrow/run-email-24c6e6de.stage/source-snapshot/slop-2/slop-2.txt
08-audit/judge-runs/.escrow/run-email-24c6e6de.stage/source-snapshot/slop-3/slop-3.txt
08-audit/judge-runs/.escrow/run-email-3ae9483b.secret
08-audit/judge-runs/.escrow/run-email-3ae9483b.stage/items/candidate/content.txt
08-audit/judge-runs/.escrow/run-email-3ae9483b.stage/items/comparison/content.txt
08-audit/judge-runs/.escrow/run-email-3ae9483b.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/run-email-3ae9483b.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/run-email-3ae9483b.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/run-email-3ae9483b.stage/source-snapshot/candidate/warm.eml
08-audit/judge-runs/.escrow/run-email-3ae9483b.stage/source-snapshot/comparison/comparison.txt
08-audit/judge-runs/.escrow/run-email-3ae9483b.stage/source-snapshot/slop-1/slop-1.txt
08-audit/judge-runs/.escrow/run-email-3ae9483b.stage/source-snapshot/slop-2/slop-2.txt
08-audit/judge-runs/.escrow/run-email-3ae9483b.stage/source-snapshot/slop-3/slop-3.txt
08-audit/judge-runs/.escrow/run-email-5048b074.secret
08-audit/judge-runs/.escrow/run-email-5048b074.stage/items/candidate/content.txt
08-audit/judge-runs/.escrow/run-email-5048b074.stage/items/comparison/content.txt
08-audit/judge-runs/.escrow/run-email-5048b074.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/run-email-5048b074.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/run-email-5048b074.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/run-email-5048b074.stage/source-snapshot/candidate/warm.eml
08-audit/judge-runs/.escrow/run-email-5048b074.stage/source-snapshot/comparison/comparison.txt
08-audit/judge-runs/.escrow/run-email-5048b074.stage/source-snapshot/slop-1/slop-1.txt
08-audit/judge-runs/.escrow/run-email-5048b074.stage/source-snapshot/slop-2/slop-2.txt
08-audit/judge-runs/.escrow/run-email-5048b074.stage/source-snapshot/slop-3/slop-3.txt
08-audit/judge-runs/.escrow/run-email-52ef8db8.secret
08-audit/judge-runs/.escrow/run-email-52ef8db8.stage/items/candidate/content.txt
08-audit/judge-runs/.escrow/run-email-52ef8db8.stage/items/comparison/content.txt
08-audit/judge-runs/.escrow/run-email-52ef8db8.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/run-email-52ef8db8.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/run-email-52ef8db8.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/run-email-52ef8db8.stage/source-snapshot/candidate/warm.eml
08-audit/judge-runs/.escrow/run-email-52ef8db8.stage/source-snapshot/comparison/comparison.txt
08-audit/judge-runs/.escrow/run-email-52ef8db8.stage/source-snapshot/slop-1/slop-1.txt
08-audit/judge-runs/.escrow/run-email-52ef8db8.stage/source-snapshot/slop-2/slop-2.txt
08-audit/judge-runs/.escrow/run-email-52ef8db8.stage/source-snapshot/slop-3/slop-3.txt
08-audit/judge-runs/.escrow/run-email-61a63235.secret
08-audit/judge-runs/.escrow/run-email-61a63235.stage/items/candidate/content.txt
08-audit/judge-runs/.escrow/run-email-61a63235.stage/items/comparison/content.txt
08-audit/judge-runs/.escrow/run-email-61a63235.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/run-email-61a63235.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/run-email-61a63235.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/run-email-61a63235.stage/source-snapshot/candidate/cold.eml
08-audit/judge-runs/.escrow/run-email-61a63235.stage/source-snapshot/comparison/comparison.txt
08-audit/judge-runs/.escrow/run-email-61a63235.stage/source-snapshot/slop-1/slop-1.txt
08-audit/judge-runs/.escrow/run-email-61a63235.stage/source-snapshot/slop-2/slop-2.txt
08-audit/judge-runs/.escrow/run-email-61a63235.stage/source-snapshot/slop-3/slop-3.txt
08-audit/judge-runs/.escrow/run-email-7fa01ef1.secret
08-audit/judge-runs/.escrow/run-email-7fa01ef1.stage/items/candidate/content.txt
08-audit/judge-runs/.escrow/run-email-7fa01ef1.stage/items/comparison/content.txt
08-audit/judge-runs/.escrow/run-email-7fa01ef1.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/run-email-7fa01ef1.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/run-email-7fa01ef1.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/run-email-7fa01ef1.stage/source-snapshot/candidate/cold.eml
08-audit/judge-runs/.escrow/run-email-7fa01ef1.stage/source-snapshot/comparison/comparison.txt
08-audit/judge-runs/.escrow/run-email-7fa01ef1.stage/source-snapshot/slop-1/slop-1.txt
08-audit/judge-runs/.escrow/run-email-7fa01ef1.stage/source-snapshot/slop-2/slop-2.txt
08-audit/judge-runs/.escrow/run-email-7fa01ef1.stage/source-snapshot/slop-3/slop-3.txt
08-audit/judge-runs/.escrow/run-email-7fb80266.secret
08-audit/judge-runs/.escrow/run-email-7fb80266.stage/items/candidate/content.txt
08-audit/judge-runs/.escrow/run-email-7fb80266.stage/items/comparison/content.txt
08-audit/judge-runs/.escrow/run-email-7fb80266.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/run-email-7fb80266.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/run-email-7fb80266.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/run-email-7fb80266.stage/source-snapshot/candidate/cold.eml
08-audit/judge-runs/.escrow/run-email-7fb80266.stage/source-snapshot/comparison/comparison.txt
08-audit/judge-runs/.escrow/run-email-7fb80266.stage/source-snapshot/slop-1/slop-1.txt
08-audit/judge-runs/.escrow/run-email-7fb80266.stage/source-snapshot/slop-2/slop-2.txt
08-audit/judge-runs/.escrow/run-email-7fb80266.stage/source-snapshot/slop-3/slop-3.txt
08-audit/judge-runs/.escrow/run-email-81cbedf7.secret
08-audit/judge-runs/.escrow/run-email-81cbedf7.stage/items/candidate/content.txt
08-audit/judge-runs/.escrow/run-email-81cbedf7.stage/items/comparison/content.txt
08-audit/judge-runs/.escrow/run-email-81cbedf7.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/run-email-81cbedf7.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/run-email-81cbedf7.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/run-email-81cbedf7.stage/source-snapshot/candidate/cold.eml
08-audit/judge-runs/.escrow/run-email-81cbedf7.stage/source-snapshot/comparison/comparison.txt
08-audit/judge-runs/.escrow/run-email-81cbedf7.stage/source-snapshot/slop-1/slop-1.txt
08-audit/judge-runs/.escrow/run-email-81cbedf7.stage/source-snapshot/slop-2/slop-2.txt
08-audit/judge-runs/.escrow/run-email-81cbedf7.stage/source-snapshot/slop-3/slop-3.txt
08-audit/judge-runs/.escrow/run-email-9a39e5ff.secret
08-audit/judge-runs/.escrow/run-email-9a39e5ff.stage/items/candidate/content.txt
08-audit/judge-runs/.escrow/run-email-9a39e5ff.stage/items/comparison/content.txt
08-audit/judge-runs/.escrow/run-email-9a39e5ff.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/run-email-9a39e5ff.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/run-email-9a39e5ff.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/run-email-9a39e5ff.stage/source-snapshot/candidate/warm.eml
08-audit/judge-runs/.escrow/run-email-9a39e5ff.stage/source-snapshot/comparison/comparison.txt
08-audit/judge-runs/.escrow/run-email-9a39e5ff.stage/source-snapshot/slop-1/slop-1.txt
08-audit/judge-runs/.escrow/run-email-9a39e5ff.stage/source-snapshot/slop-2/slop-2.txt
08-audit/judge-runs/.escrow/run-email-9a39e5ff.stage/source-snapshot/slop-3/slop-3.txt
08-audit/judge-runs/.escrow/run-email-b2692eea.secret
08-audit/judge-runs/.escrow/run-email-b2692eea.stage/items/candidate/content.txt
08-audit/judge-runs/.escrow/run-email-b2692eea.stage/items/comparison/content.txt
08-audit/judge-runs/.escrow/run-email-b2692eea.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/run-email-b2692eea.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/run-email-b2692eea.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/run-email-b2692eea.stage/source-snapshot/candidate/cold.eml
08-audit/judge-runs/.escrow/run-email-b2692eea.stage/source-snapshot/comparison/comparison.txt
08-audit/judge-runs/.escrow/run-email-b2692eea.stage/source-snapshot/slop-1/slop-1.txt
08-audit/judge-runs/.escrow/run-email-b2692eea.stage/source-snapshot/slop-2/slop-2.txt
08-audit/judge-runs/.escrow/run-email-b2692eea.stage/source-snapshot/slop-3/slop-3.txt
08-audit/judge-runs/.escrow/run-email-d5e85bc9.secret
08-audit/judge-runs/.escrow/run-email-d5e85bc9.stage/items/candidate/content.txt
08-audit/judge-runs/.escrow/run-email-d5e85bc9.stage/items/comparison/content.txt
08-audit/judge-runs/.escrow/run-email-d5e85bc9.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/run-email-d5e85bc9.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/run-email-d5e85bc9.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/run-email-d5e85bc9.stage/source-snapshot/candidate/cold.eml
08-audit/judge-runs/.escrow/run-email-d5e85bc9.stage/source-snapshot/comparison/comparison.txt
08-audit/judge-runs/.escrow/run-email-d5e85bc9.stage/source-snapshot/slop-1/slop-1.txt
08-audit/judge-runs/.escrow/run-email-d5e85bc9.stage/source-snapshot/slop-2/slop-2.txt
08-audit/judge-runs/.escrow/run-email-d5e85bc9.stage/source-snapshot/slop-3/slop-3.txt
08-audit/judge-runs/.escrow/run-email-d969bdd0.secret
08-audit/judge-runs/.escrow/run-email-d969bdd0.stage/items/candidate/content.txt
08-audit/judge-runs/.escrow/run-email-d969bdd0.stage/items/comparison/content.txt
08-audit/judge-runs/.escrow/run-email-d969bdd0.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/run-email-d969bdd0.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/run-email-d969bdd0.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/run-email-d969bdd0.stage/source-snapshot/candidate/warm.eml
08-audit/judge-runs/.escrow/run-email-d969bdd0.stage/source-snapshot/comparison/comparison.txt
08-audit/judge-runs/.escrow/run-email-d969bdd0.stage/source-snapshot/slop-1/slop-1.txt
08-audit/judge-runs/.escrow/run-email-d969bdd0.stage/source-snapshot/slop-2/slop-2.txt
08-audit/judge-runs/.escrow/run-email-d969bdd0.stage/source-snapshot/slop-3/slop-3.txt
08-audit/judge-runs/.escrow/run-email-dc7bcb3c.secret
08-audit/judge-runs/.escrow/run-email-dc7bcb3c.stage/items/candidate/content.txt
08-audit/judge-runs/.escrow/run-email-dc7bcb3c.stage/items/comparison/content.txt
08-audit/judge-runs/.escrow/run-email-dc7bcb3c.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/run-email-dc7bcb3c.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/run-email-dc7bcb3c.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/run-email-dc7bcb3c.stage/source-snapshot/candidate/warm.eml
08-audit/judge-runs/.escrow/run-email-dc7bcb3c.stage/source-snapshot/comparison/comparison.txt
08-audit/judge-runs/.escrow/run-email-dc7bcb3c.stage/source-snapshot/slop-1/slop-1.txt
08-audit/judge-runs/.escrow/run-email-dc7bcb3c.stage/source-snapshot/slop-2/slop-2.txt
08-audit/judge-runs/.escrow/run-email-dc7bcb3c.stage/source-snapshot/slop-3/slop-3.txt
08-audit/judge-runs/.escrow/run-email-f8ef9a56.secret
08-audit/judge-runs/.escrow/run-email-f8ef9a56.stage/items/candidate/content.txt
08-audit/judge-runs/.escrow/run-email-f8ef9a56.stage/items/comparison/content.txt
08-audit/judge-runs/.escrow/run-email-f8ef9a56.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/run-email-f8ef9a56.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/run-email-f8ef9a56.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/run-email-f8ef9a56.stage/source-snapshot/candidate/cold.eml
08-audit/judge-runs/.escrow/run-email-f8ef9a56.stage/source-snapshot/comparison/comparison.txt
08-audit/judge-runs/.escrow/run-email-f8ef9a56.stage/source-snapshot/slop-1/slop-1.txt
08-audit/judge-runs/.escrow/run-email-f8ef9a56.stage/source-snapshot/slop-2/slop-2.txt
08-audit/judge-runs/.escrow/run-email-f8ef9a56.stage/source-snapshot/slop-3/slop-3.txt
08-audit/judge-runs/.escrow/run-script-1955c20e.secret
08-audit/judge-runs/.escrow/run-script-2173a242.secret
08-audit/judge-runs/.escrow/run-script-2173a242.stage/items/candidate/content.txt
08-audit/judge-runs/.escrow/run-script-2173a242.stage/items/comparison/content.txt
08-audit/judge-runs/.escrow/run-script-2173a242.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/run-script-2173a242.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/run-script-2173a242.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/run-script-2173a242.stage/source-snapshot/candidate/day-01.md
08-audit/judge-runs/.escrow/run-script-2173a242.stage/source-snapshot/comparison/comparison.txt
08-audit/judge-runs/.escrow/run-script-2173a242.stage/source-snapshot/slop-1/slop-1.txt
08-audit/judge-runs/.escrow/run-script-2173a242.stage/source-snapshot/slop-2/slop-2.txt
08-audit/judge-runs/.escrow/run-script-2173a242.stage/source-snapshot/slop-3/slop-3.txt
08-audit/judge-runs/.escrow/run-script-4d3acdc2.secret
08-audit/judge-runs/.escrow/run-script-5f719d81.secret
08-audit/judge-runs/.escrow/run-script-5f719d81.stage/items/candidate/content.txt
08-audit/judge-runs/.escrow/run-script-5f719d81.stage/items/comparison/content.txt
08-audit/judge-runs/.escrow/run-script-5f719d81.stage/items/slop-1/content.txt
08-audit/judge-runs/.escrow/run-script-5f719d81.stage/items/slop-2/content.txt
08-audit/judge-runs/.escrow/run-script-5f719d81.stage/items/slop-3/content.txt
08-audit/judge-runs/.escrow/run-script-5f719d81.stage/source-snapshot/candidate/day-01.md
08-audit/judge-runs/.escrow/run-script-5f719d81.stage/source-snapshot/comparison/comparison.txt
08-audit/judge-runs/.escrow/run-script-5f719d81.stage/source-snapshot/slop-1/slop-1.txt
08-audit/judge-runs/.escrow/run-script-5f719d81.stage/source-snapshot/slop-2/slop-2.txt
08-audit/judge-runs/.escrow/run-script-5f719d81.stage/source-snapshot/slop-3/slop-3.txt
08-audit/judge-runs/.escrow/run-still-2a7bd522.secret
08-audit/judge-runs/.escrow/run-still-2a7bd522.stage/items/candidate/frames/001.png
08-audit/judge-runs/.escrow/run-still-2a7bd522.stage/items/candidate/timeline.json
08-audit/judge-runs/.escrow/run-still-2a7bd522.stage/items/comparison/frames/001.png
08-audit/judge-runs/.escrow/run-still-2a7bd522.stage/items/comparison/timeline.json
08-audit/judge-runs/.escrow/run-still-2a7bd522.stage/items/slop-1/frames/001.png
08-audit/judge-runs/.escrow/run-still-2a7bd522.stage/items/slop-1/timeline.json
08-audit/judge-runs/.escrow/run-still-2a7bd522.stage/items/slop-2/frames/001.png
08-audit/judge-runs/.escrow/run-still-2a7bd522.stage/items/slop-2/timeline.json
08-audit/judge-runs/.escrow/run-still-2a7bd522.stage/items/slop-3/frames/001.png
08-audit/judge-runs/.escrow/run-still-2a7bd522.stage/items/slop-3/timeline.json
08-audit/judge-runs/.escrow/run-still-2a7bd522.stage/source-snapshot/candidate/cover-01.png
08-audit/judge-runs/.escrow/run-still-2a7bd522.stage/source-snapshot/comparison/cmp-cover.png
08-audit/judge-runs/.escrow/run-still-2a7bd522.stage/source-snapshot/slop-1/slop-1.png
08-audit/judge-runs/.escrow/run-still-2a7bd522.stage/source-snapshot/slop-2/slop-2.png
08-audit/judge-runs/.escrow/run-still-2a7bd522.stage/source-snapshot/slop-3/slop-3.png
08-audit/judge-runs/.escrow/run-still-8aff0eaf.secret
08-audit/judge-runs/.escrow/run-still-8aff0eaf.stage/items/candidate/frames/001.png
08-audit/judge-runs/.escrow/run-still-8aff0eaf.stage/items/candidate/timeline.json
08-audit/judge-runs/.escrow/run-still-8aff0eaf.stage/items/comparison/frames/001.png
08-audit/judge-runs/.escrow/run-still-8aff0eaf.stage/items/comparison/timeline.json
08-audit/judge-runs/.escrow/run-still-8aff0eaf.stage/items/slop-1/frames/001.png
08-audit/judge-runs/.escrow/run-still-8aff0eaf.stage/items/slop-1/timeline.json
08-audit/judge-runs/.escrow/run-still-8aff0eaf.stage/items/slop-2/frames/001.png
08-audit/judge-runs/.escrow/run-still-8aff0eaf.stage/items/slop-2/timeline.json
08-audit/judge-runs/.escrow/run-still-8aff0eaf.stage/items/slop-3/frames/001.png
08-audit/judge-runs/.escrow/run-still-8aff0eaf.stage/items/slop-3/timeline.json
08-audit/judge-runs/.escrow/run-still-8aff0eaf.stage/source-snapshot/candidate/slide-01.png
08-audit/judge-runs/.escrow/run-still-8aff0eaf.stage/source-snapshot/comparison/cmp-slide.png
08-audit/judge-runs/.escrow/run-still-8aff0eaf.stage/source-snapshot/slop-1/slop-1.png
08-audit/judge-runs/.escrow/run-still-8aff0eaf.stage/source-snapshot/slop-2/slop-2.png
08-audit/judge-runs/.escrow/run-still-8aff0eaf.stage/source-snapshot/slop-3/slop-3.png
08-audit/judge-runs/.escrow/run-still-d9f1925e.secret
08-audit/judge-runs/.escrow/run-still-d9f1925e.stage/items/candidate/frames/001.png
08-audit/judge-runs/.escrow/run-still-d9f1925e.stage/items/candidate/timeline.json
08-audit/judge-runs/.escrow/run-still-d9f1925e.stage/items/comparison/frames/001.png
08-audit/judge-runs/.escrow/run-still-d9f1925e.stage/items/comparison/timeline.json
08-audit/judge-runs/.escrow/run-still-d9f1925e.stage/items/slop-1/frames/001.png
08-audit/judge-runs/.escrow/run-still-d9f1925e.stage/items/slop-1/timeline.json
08-audit/judge-runs/.escrow/run-still-d9f1925e.stage/items/slop-2/frames/001.png
08-audit/judge-runs/.escrow/run-still-d9f1925e.stage/items/slop-2/timeline.json
08-audit/judge-runs/.escrow/run-still-d9f1925e.stage/items/slop-3/frames/001.png
08-audit/judge-runs/.escrow/run-still-d9f1925e.stage/items/slop-3/timeline.json
08-audit/judge-runs/.escrow/run-still-d9f1925e.stage/source-snapshot/candidate/cover-01.png
08-audit/judge-runs/.escrow/run-still-d9f1925e.stage/source-snapshot/comparison/cmp-cover.png
08-audit/judge-runs/.escrow/run-still-d9f1925e.stage/source-snapshot/slop-1/slop-1.png
08-audit/judge-runs/.escrow/run-still-d9f1925e.stage/source-snapshot/slop-2/slop-2.png
08-audit/judge-runs/.escrow/run-still-d9f1925e.stage/source-snapshot/slop-3/slop-3.png
08-audit/judge-runs/.escrow/run-still-e66c0c4e.secret
08-audit/judge-runs/.escrow/run-still-e66c0c4e.stage/items/candidate/frames/001.png
08-audit/judge-runs/.escrow/run-still-e66c0c4e.stage/items/candidate/timeline.json
08-audit/judge-runs/.escrow/run-still-e66c0c4e.stage/items/comparison/frames/001.png
08-audit/judge-runs/.escrow/run-still-e66c0c4e.stage/items/comparison/timeline.json
08-audit/judge-runs/.escrow/run-still-e66c0c4e.stage/items/slop-1/frames/001.png
08-audit/judge-runs/.escrow/run-still-e66c0c4e.stage/items/slop-1/timeline.json
08-audit/judge-runs/.escrow/run-still-e66c0c4e.stage/items/slop-2/frames/001.png
08-audit/judge-runs/.escrow/run-still-e66c0c4e.stage/items/slop-2/timeline.json
08-audit/judge-runs/.escrow/run-still-e66c0c4e.stage/items/slop-3/frames/001.png
08-audit/judge-runs/.escrow/run-still-e66c0c4e.stage/items/slop-3/timeline.json
08-audit/judge-runs/.escrow/run-still-e66c0c4e.stage/source-snapshot/candidate/slide-01.png
08-audit/judge-runs/.escrow/run-still-e66c0c4e.stage/source-snapshot/comparison/cmp-slide.png
08-audit/judge-runs/.escrow/run-still-e66c0c4e.stage/source-snapshot/slop-1/slop-1.png
08-audit/judge-runs/.escrow/run-still-e66c0c4e.stage/source-snapshot/slop-2/slop-2.png
08-audit/judge-runs/.escrow/run-still-e66c0c4e.stage/source-snapshot/slop-3/slop-3.png
08-audit/judge-runs/.gitignore
08-audit/judge-runs/calibration-aeo-20261119T112641/ballots/carbon.json
08-audit/judge-runs/calibration-aeo-20261119T112641/ballots/grok.json
08-audit/judge-runs/calibration-aeo-20261119T112641/ballots/opus.json
08-audit/judge-runs/calibration-aeo-20261119T112641/ballots/sol.json
08-audit/judge-runs/calibration-aeo-20261119T112641/calibration-result.json
08-audit/judge-runs/calibration-aeo-20261119T112641/judges/carbon/brief.md
08-audit/judge-runs/calibration-aeo-20261119T112641/judges/carbon/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T112641/judges/carbon/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T112641/judges/carbon/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T112641/judges/carbon/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T112641/judges/carbon/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T112641/judges/carbon/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T112641/judges/grok/brief.md
08-audit/judge-runs/calibration-aeo-20261119T112641/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T112641/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T112641/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T112641/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T112641/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T112641/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T112641/judges/opus/brief.md
08-audit/judge-runs/calibration-aeo-20261119T112641/judges/opus/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T112641/judges/opus/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T112641/judges/opus/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T112641/judges/opus/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T112641/judges/opus/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T112641/judges/opus/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T112641/judges/sol/brief.md
08-audit/judge-runs/calibration-aeo-20261119T112641/judges/sol/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T112641/judges/sol/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T112641/judges/sol/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T112641/judges/sol/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T112641/judges/sol/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T112641/judges/sol/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T112641/ledger.jsonl
08-audit/judge-runs/calibration-aeo-20261119T112641/pack.json
08-audit/judge-runs/calibration-aeo-20261119T112641/sealed/key.enc.json
08-audit/judge-runs/calibration-aeo-20261119T112641/sealed/key.opened.json
08-audit/judge-runs/calibration-aeo-20261119T114445/.ledger.lock
08-audit/judge-runs/calibration-aeo-20261119T114445/ballots/carbon.json
08-audit/judge-runs/calibration-aeo-20261119T114445/ballots/grok.json
08-audit/judge-runs/calibration-aeo-20261119T114445/ballots/opus.json
08-audit/judge-runs/calibration-aeo-20261119T114445/ballots/sol.json
08-audit/judge-runs/calibration-aeo-20261119T114445/calibration-result.json
08-audit/judge-runs/calibration-aeo-20261119T114445/judges/carbon/brief.md
08-audit/judge-runs/calibration-aeo-20261119T114445/judges/carbon/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T114445/judges/carbon/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T114445/judges/carbon/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T114445/judges/carbon/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T114445/judges/carbon/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T114445/judges/carbon/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T114445/judges/grok/brief.md
08-audit/judge-runs/calibration-aeo-20261119T114445/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T114445/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T114445/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T114445/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T114445/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T114445/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T114445/judges/opus/brief.md
08-audit/judge-runs/calibration-aeo-20261119T114445/judges/opus/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T114445/judges/opus/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T114445/judges/opus/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T114445/judges/opus/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T114445/judges/opus/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T114445/judges/opus/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T114445/judges/sol/brief.md
08-audit/judge-runs/calibration-aeo-20261119T114445/judges/sol/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T114445/judges/sol/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T114445/judges/sol/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T114445/judges/sol/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T114445/judges/sol/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T114445/judges/sol/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T114445/ledger.jsonl
08-audit/judge-runs/calibration-aeo-20261119T114445/pack.json
08-audit/judge-runs/calibration-aeo-20261119T114445/sealed/key.enc.json
08-audit/judge-runs/calibration-aeo-20261119T114445/sealed/key.opened.json
08-audit/judge-runs/calibration-aeo-20261119T121604/.ledger.lock
08-audit/judge-runs/calibration-aeo-20261119T121604/ballots/carbon.json
08-audit/judge-runs/calibration-aeo-20261119T121604/ballots/grok.json
08-audit/judge-runs/calibration-aeo-20261119T121604/ballots/opus.json
08-audit/judge-runs/calibration-aeo-20261119T121604/ballots/sol.json
08-audit/judge-runs/calibration-aeo-20261119T121604/calibration-result.json
08-audit/judge-runs/calibration-aeo-20261119T121604/judges/carbon/brief.md
08-audit/judge-runs/calibration-aeo-20261119T121604/judges/carbon/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T121604/judges/carbon/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T121604/judges/carbon/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T121604/judges/carbon/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T121604/judges/carbon/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T121604/judges/carbon/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T121604/judges/grok/brief.md
08-audit/judge-runs/calibration-aeo-20261119T121604/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T121604/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T121604/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T121604/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T121604/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T121604/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T121604/judges/opus/brief.md
08-audit/judge-runs/calibration-aeo-20261119T121604/judges/opus/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T121604/judges/opus/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T121604/judges/opus/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T121604/judges/opus/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T121604/judges/opus/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T121604/judges/opus/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T121604/judges/sol/brief.md
08-audit/judge-runs/calibration-aeo-20261119T121604/judges/sol/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T121604/judges/sol/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T121604/judges/sol/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T121604/judges/sol/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T121604/judges/sol/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T121604/judges/sol/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T121604/ledger.jsonl
08-audit/judge-runs/calibration-aeo-20261119T121604/pack.json
08-audit/judge-runs/calibration-aeo-20261119T121604/sealed/key.enc.json
08-audit/judge-runs/calibration-aeo-20261119T121604/sealed/key.opened.json
08-audit/judge-runs/calibration-aeo-20261119T124550-1/.ledger.lock
08-audit/judge-runs/calibration-aeo-20261119T124550-1/ballots/carbon.json
08-audit/judge-runs/calibration-aeo-20261119T124550-1/ballots/grok.json
08-audit/judge-runs/calibration-aeo-20261119T124550-1/ballots/opus.json
08-audit/judge-runs/calibration-aeo-20261119T124550-1/ballots/sol.json
08-audit/judge-runs/calibration-aeo-20261119T124550-1/calibration-result.json
08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/carbon/brief.md
08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/carbon/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/carbon/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/carbon/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/carbon/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/carbon/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/carbon/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/grok/brief.md
08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/opus/brief.md
08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/opus/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/opus/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/opus/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/opus/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/opus/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/opus/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/sol/brief.md
08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/sol/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/sol/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/sol/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/sol/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/sol/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T124550-1/judges/sol/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T124550-1/ledger.jsonl
08-audit/judge-runs/calibration-aeo-20261119T124550-1/pack.json
08-audit/judge-runs/calibration-aeo-20261119T124550-1/sealed/key.enc.json
08-audit/judge-runs/calibration-aeo-20261119T124550-1/sealed/key.opened.json
08-audit/judge-runs/calibration-aeo-20261119T125358-2/.ledger.lock
08-audit/judge-runs/calibration-aeo-20261119T125358-2/ballots/carbon.json
08-audit/judge-runs/calibration-aeo-20261119T125358-2/ballots/grok.json
08-audit/judge-runs/calibration-aeo-20261119T125358-2/ballots/opus.json
08-audit/judge-runs/calibration-aeo-20261119T125358-2/ballots/sol.json
08-audit/judge-runs/calibration-aeo-20261119T125358-2/calibration-result.json
08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/carbon/brief.md
08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/carbon/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/carbon/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/carbon/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/carbon/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/carbon/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/carbon/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/grok/brief.md
08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/opus/brief.md
08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/opus/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/opus/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/opus/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/opus/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/opus/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/opus/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/sol/brief.md
08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/sol/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/sol/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/sol/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/sol/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/sol/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T125358-2/judges/sol/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T125358-2/ledger.jsonl
08-audit/judge-runs/calibration-aeo-20261119T125358-2/pack.json
08-audit/judge-runs/calibration-aeo-20261119T125358-2/sealed/key.enc.json
08-audit/judge-runs/calibration-aeo-20261119T125358-2/sealed/key.opened.json
08-audit/judge-runs/calibration-aeo-20261119T130204-3/.ledger.lock
08-audit/judge-runs/calibration-aeo-20261119T130204-3/ballots/carbon.json
08-audit/judge-runs/calibration-aeo-20261119T130204-3/ballots/grok.json
08-audit/judge-runs/calibration-aeo-20261119T130204-3/ballots/opus.json
08-audit/judge-runs/calibration-aeo-20261119T130204-3/ballots/sol.json
08-audit/judge-runs/calibration-aeo-20261119T130204-3/calibration-result.json
08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/carbon/brief.md
08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/carbon/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/carbon/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/carbon/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/carbon/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/carbon/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/carbon/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/grok/brief.md
08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/opus/brief.md
08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/opus/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/opus/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/opus/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/opus/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/opus/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/opus/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/sol/brief.md
08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/sol/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/sol/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/sol/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/sol/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/sol/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T130204-3/judges/sol/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T130204-3/ledger.jsonl
08-audit/judge-runs/calibration-aeo-20261119T130204-3/pack.json
08-audit/judge-runs/calibration-aeo-20261119T130204-3/sealed/key.enc.json
08-audit/judge-runs/calibration-aeo-20261119T130204-3/sealed/key.opened.json
08-audit/judge-runs/calibration-aeo-20261119T215653-1/.ledger.lock
08-audit/judge-runs/calibration-aeo-20261119T215653-1/ballots/carbon.json
08-audit/judge-runs/calibration-aeo-20261119T215653-1/ballots/grok.json
08-audit/judge-runs/calibration-aeo-20261119T215653-1/ballots/opus.json
08-audit/judge-runs/calibration-aeo-20261119T215653-1/ballots/sol.json
08-audit/judge-runs/calibration-aeo-20261119T215653-1/calibration-result.json
08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/carbon/brief.md
08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/carbon/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/carbon/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/carbon/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/carbon/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/carbon/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/carbon/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/grok/brief.md
08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/opus/brief.md
08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/opus/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/opus/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/opus/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/opus/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/opus/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/opus/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/sol/brief.md
08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/sol/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/sol/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/sol/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/sol/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/sol/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T215653-1/judges/sol/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T215653-1/ledger.jsonl
08-audit/judge-runs/calibration-aeo-20261119T215653-1/pack.json
08-audit/judge-runs/calibration-aeo-20261119T215653-1/sealed/key.enc.json
08-audit/judge-runs/calibration-aeo-20261119T215653-1/sealed/key.opened.json
08-audit/judge-runs/calibration-aeo-20261119T220536-2/.ledger.lock
08-audit/judge-runs/calibration-aeo-20261119T220536-2/ballots/carbon.json
08-audit/judge-runs/calibration-aeo-20261119T220536-2/ballots/grok.json
08-audit/judge-runs/calibration-aeo-20261119T220536-2/ballots/opus.json
08-audit/judge-runs/calibration-aeo-20261119T220536-2/ballots/sol.json
08-audit/judge-runs/calibration-aeo-20261119T220536-2/calibration-result.json
08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/carbon/brief.md
08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/carbon/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/carbon/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/carbon/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/carbon/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/carbon/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/carbon/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/grok/brief.md
08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/opus/brief.md
08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/opus/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/opus/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/opus/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/opus/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/opus/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/opus/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/sol/brief.md
08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/sol/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/sol/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/sol/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/sol/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/sol/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T220536-2/judges/sol/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T220536-2/ledger.jsonl
08-audit/judge-runs/calibration-aeo-20261119T220536-2/pack.json
08-audit/judge-runs/calibration-aeo-20261119T220536-2/sealed/key.enc.json
08-audit/judge-runs/calibration-aeo-20261119T220536-2/sealed/key.opened.json
08-audit/judge-runs/calibration-aeo-20261119T221313-3/.ledger.lock
08-audit/judge-runs/calibration-aeo-20261119T221313-3/ballots/carbon.json
08-audit/judge-runs/calibration-aeo-20261119T221313-3/ballots/grok.json
08-audit/judge-runs/calibration-aeo-20261119T221313-3/ballots/opus.json
08-audit/judge-runs/calibration-aeo-20261119T221313-3/ballots/sol.json
08-audit/judge-runs/calibration-aeo-20261119T221313-3/calibration-result.json
08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/carbon/brief.md
08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/carbon/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/carbon/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/carbon/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/carbon/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/carbon/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/carbon/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/grok/brief.md
08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/opus/brief.md
08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/opus/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/opus/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/opus/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/opus/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/opus/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/opus/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/sol/brief.md
08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/sol/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/sol/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/sol/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/sol/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/sol/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T221313-3/judges/sol/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T221313-3/ledger.jsonl
08-audit/judge-runs/calibration-aeo-20261119T221313-3/pack.json
08-audit/judge-runs/calibration-aeo-20261119T221313-3/sealed/key.enc.json
08-audit/judge-runs/calibration-aeo-20261119T221313-3/sealed/key.opened.json
08-audit/judge-runs/calibration-aeo-20261119T230703-1/.ledger.lock
08-audit/judge-runs/calibration-aeo-20261119T230703-1/ballots/grok.json
08-audit/judge-runs/calibration-aeo-20261119T230703-1/calibration-result.json
08-audit/judge-runs/calibration-aeo-20261119T230703-1/judges/grok/brief.md
08-audit/judge-runs/calibration-aeo-20261119T230703-1/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T230703-1/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T230703-1/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T230703-1/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T230703-1/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T230703-1/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T230703-1/ledger.jsonl
08-audit/judge-runs/calibration-aeo-20261119T230703-1/pack.json
08-audit/judge-runs/calibration-aeo-20261119T230703-1/sealed/key.enc.json
08-audit/judge-runs/calibration-aeo-20261119T230703-1/sealed/key.opened.json
08-audit/judge-runs/calibration-aeo-20261119T231454-2/.ledger.lock
08-audit/judge-runs/calibration-aeo-20261119T231454-2/ballots/grok.json
08-audit/judge-runs/calibration-aeo-20261119T231454-2/calibration-result.json
08-audit/judge-runs/calibration-aeo-20261119T231454-2/judges/grok/brief.md
08-audit/judge-runs/calibration-aeo-20261119T231454-2/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T231454-2/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T231454-2/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T231454-2/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T231454-2/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T231454-2/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T231454-2/ledger.jsonl
08-audit/judge-runs/calibration-aeo-20261119T231454-2/pack.json
08-audit/judge-runs/calibration-aeo-20261119T231454-2/sealed/key.enc.json
08-audit/judge-runs/calibration-aeo-20261119T231454-2/sealed/key.opened.json
08-audit/judge-runs/calibration-aeo-20261119T232348-3/.ledger.lock
08-audit/judge-runs/calibration-aeo-20261119T232348-3/ballots/grok.json
08-audit/judge-runs/calibration-aeo-20261119T232348-3/calibration-result.json
08-audit/judge-runs/calibration-aeo-20261119T232348-3/judges/grok/brief.md
08-audit/judge-runs/calibration-aeo-20261119T232348-3/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261119T232348-3/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261119T232348-3/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261119T232348-3/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261119T232348-3/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261119T232348-3/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261119T232348-3/ledger.jsonl
08-audit/judge-runs/calibration-aeo-20261119T232348-3/pack.json
08-audit/judge-runs/calibration-aeo-20261119T232348-3/sealed/key.enc.json
08-audit/judge-runs/calibration-aeo-20261119T232348-3/sealed/key.opened.json
08-audit/judge-runs/calibration-aeo-20261120T002548-1/.ledger.lock
08-audit/judge-runs/calibration-aeo-20261120T002548-1/ballots/carbon.json
08-audit/judge-runs/calibration-aeo-20261120T002548-1/ballots/grok.json
08-audit/judge-runs/calibration-aeo-20261120T002548-1/ballots/opus.json
08-audit/judge-runs/calibration-aeo-20261120T002548-1/ballots/sol.json
08-audit/judge-runs/calibration-aeo-20261120T002548-1/calibration-result.json
08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/carbon/brief.md
08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/carbon/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/carbon/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/carbon/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/carbon/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/carbon/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/carbon/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/grok/brief.md
08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/opus/brief.md
08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/opus/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/opus/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/opus/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/opus/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/opus/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/opus/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/sol/brief.md
08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/sol/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/sol/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/sol/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/sol/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/sol/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261120T002548-1/judges/sol/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261120T002548-1/ledger.jsonl
08-audit/judge-runs/calibration-aeo-20261120T002548-1/pack.json
08-audit/judge-runs/calibration-aeo-20261120T002548-1/sealed/key.enc.json
08-audit/judge-runs/calibration-aeo-20261120T002548-1/sealed/key.opened.json
08-audit/judge-runs/calibration-aeo-20261120T003227-2/.ledger.lock
08-audit/judge-runs/calibration-aeo-20261120T003227-2/ballots/carbon.json
08-audit/judge-runs/calibration-aeo-20261120T003227-2/ballots/grok.json
08-audit/judge-runs/calibration-aeo-20261120T003227-2/ballots/opus.json
08-audit/judge-runs/calibration-aeo-20261120T003227-2/ballots/sol.json
08-audit/judge-runs/calibration-aeo-20261120T003227-2/calibration-result.json
08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/carbon/brief.md
08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/carbon/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/carbon/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/carbon/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/carbon/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/carbon/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/carbon/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/grok/brief.md
08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/opus/brief.md
08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/opus/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/opus/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/opus/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/opus/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/opus/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/opus/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/sol/brief.md
08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/sol/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/sol/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/sol/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/sol/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/sol/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261120T003227-2/judges/sol/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261120T003227-2/ledger.jsonl
08-audit/judge-runs/calibration-aeo-20261120T003227-2/pack.json
08-audit/judge-runs/calibration-aeo-20261120T003227-2/sealed/key.enc.json
08-audit/judge-runs/calibration-aeo-20261120T003227-2/sealed/key.opened.json
08-audit/judge-runs/calibration-aeo-20261120T004144-3/.ledger.lock
08-audit/judge-runs/calibration-aeo-20261120T004144-3/ballots/carbon.json
08-audit/judge-runs/calibration-aeo-20261120T004144-3/ballots/grok.json
08-audit/judge-runs/calibration-aeo-20261120T004144-3/ballots/opus.json
08-audit/judge-runs/calibration-aeo-20261120T004144-3/ballots/sol.json
08-audit/judge-runs/calibration-aeo-20261120T004144-3/calibration-result.json
08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/carbon/brief.md
08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/carbon/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/carbon/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/carbon/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/carbon/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/carbon/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/carbon/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/grok/brief.md
08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/opus/brief.md
08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/opus/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/opus/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/opus/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/opus/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/opus/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/opus/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/sol/brief.md
08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/sol/items/A/content.txt
08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/sol/items/B/content.txt
08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/sol/items/C/content.txt
08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/sol/items/D/content.txt
08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/sol/items/E/content.txt
08-audit/judge-runs/calibration-aeo-20261120T004144-3/judges/sol/items/F/content.txt
08-audit/judge-runs/calibration-aeo-20261120T004144-3/ledger.jsonl
08-audit/judge-runs/calibration-aeo-20261120T004144-3/pack.json
08-audit/judge-runs/calibration-aeo-20261120T004144-3/sealed/key.enc.json
08-audit/judge-runs/calibration-aeo-20261120T004144-3/sealed/key.opened.json
08-audit/judge-runs/calibration-digest-20261119T112641/ballots/carbon.json
08-audit/judge-runs/calibration-digest-20261119T112641/ballots/grok.json
08-audit/judge-runs/calibration-digest-20261119T112641/ballots/opus.json
08-audit/judge-runs/calibration-digest-20261119T112641/ballots/sol.json
08-audit/judge-runs/calibration-digest-20261119T112641/calibration-result.json
08-audit/judge-runs/calibration-digest-20261119T112641/judges/carbon/brief.md
08-audit/judge-runs/calibration-digest-20261119T112641/judges/carbon/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261119T112641/judges/carbon/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261119T112641/judges/carbon/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261119T112641/judges/carbon/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261119T112641/judges/carbon/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261119T112641/judges/carbon/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261119T112641/judges/grok/brief.md
08-audit/judge-runs/calibration-digest-20261119T112641/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261119T112641/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261119T112641/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261119T112641/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261119T112641/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261119T112641/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261119T112641/judges/opus/brief.md
08-audit/judge-runs/calibration-digest-20261119T112641/judges/opus/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261119T112641/judges/opus/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261119T112641/judges/opus/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261119T112641/judges/opus/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261119T112641/judges/opus/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261119T112641/judges/opus/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261119T112641/judges/sol/brief.md
08-audit/judge-runs/calibration-digest-20261119T112641/judges/sol/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261119T112641/judges/sol/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261119T112641/judges/sol/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261119T112641/judges/sol/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261119T112641/judges/sol/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261119T112641/judges/sol/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261119T112641/ledger.jsonl
08-audit/judge-runs/calibration-digest-20261119T112641/pack.json
08-audit/judge-runs/calibration-digest-20261119T112641/sealed/key.enc.json
08-audit/judge-runs/calibration-digest-20261119T112641/sealed/key.opened.json
08-audit/judge-runs/calibration-digest-20261119T114445/.ledger.lock
08-audit/judge-runs/calibration-digest-20261119T114445/ballots/carbon.json
08-audit/judge-runs/calibration-digest-20261119T114445/ballots/grok.json
08-audit/judge-runs/calibration-digest-20261119T114445/ballots/opus.json
08-audit/judge-runs/calibration-digest-20261119T114445/ballots/sol.json
08-audit/judge-runs/calibration-digest-20261119T114445/calibration-result.json
08-audit/judge-runs/calibration-digest-20261119T114445/judges/carbon/brief.md
08-audit/judge-runs/calibration-digest-20261119T114445/judges/carbon/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261119T114445/judges/carbon/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261119T114445/judges/carbon/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261119T114445/judges/carbon/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261119T114445/judges/carbon/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261119T114445/judges/carbon/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261119T114445/judges/grok/brief.md
08-audit/judge-runs/calibration-digest-20261119T114445/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261119T114445/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261119T114445/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261119T114445/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261119T114445/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261119T114445/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261119T114445/judges/opus/brief.md
08-audit/judge-runs/calibration-digest-20261119T114445/judges/opus/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261119T114445/judges/opus/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261119T114445/judges/opus/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261119T114445/judges/opus/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261119T114445/judges/opus/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261119T114445/judges/opus/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261119T114445/judges/sol/brief.md
08-audit/judge-runs/calibration-digest-20261119T114445/judges/sol/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261119T114445/judges/sol/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261119T114445/judges/sol/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261119T114445/judges/sol/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261119T114445/judges/sol/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261119T114445/judges/sol/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261119T114445/ledger.jsonl
08-audit/judge-runs/calibration-digest-20261119T114445/pack.json
08-audit/judge-runs/calibration-digest-20261119T114445/sealed/key.enc.json
08-audit/judge-runs/calibration-digest-20261119T114445/sealed/key.opened.json
08-audit/judge-runs/calibration-digest-20261119T124550-1/.ledger.lock
08-audit/judge-runs/calibration-digest-20261119T124550-1/ballots/carbon.json
08-audit/judge-runs/calibration-digest-20261119T124550-1/ballots/grok.json
08-audit/judge-runs/calibration-digest-20261119T124550-1/ballots/opus.json
08-audit/judge-runs/calibration-digest-20261119T124550-1/ballots/sol.json
08-audit/judge-runs/calibration-digest-20261119T124550-1/calibration-result.json
08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/carbon/brief.md
08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/carbon/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/carbon/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/carbon/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/carbon/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/carbon/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/carbon/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/grok/brief.md
08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/opus/brief.md
08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/opus/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/opus/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/opus/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/opus/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/opus/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/opus/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/sol/brief.md
08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/sol/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/sol/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/sol/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/sol/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/sol/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261119T124550-1/judges/sol/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261119T124550-1/ledger.jsonl
08-audit/judge-runs/calibration-digest-20261119T124550-1/pack.json
08-audit/judge-runs/calibration-digest-20261119T124550-1/sealed/key.enc.json
08-audit/judge-runs/calibration-digest-20261119T124550-1/sealed/key.opened.json
08-audit/judge-runs/calibration-digest-20261119T125347-2/.ledger.lock
08-audit/judge-runs/calibration-digest-20261119T125347-2/ballots/carbon.json
08-audit/judge-runs/calibration-digest-20261119T125347-2/ballots/grok.json
08-audit/judge-runs/calibration-digest-20261119T125347-2/ballots/opus.json
08-audit/judge-runs/calibration-digest-20261119T125347-2/ballots/sol.json
08-audit/judge-runs/calibration-digest-20261119T125347-2/calibration-result.json
08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/carbon/brief.md
08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/carbon/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/carbon/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/carbon/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/carbon/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/carbon/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/carbon/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/grok/brief.md
08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/opus/brief.md
08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/opus/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/opus/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/opus/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/opus/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/opus/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/opus/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/sol/brief.md
08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/sol/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/sol/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/sol/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/sol/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/sol/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261119T125347-2/judges/sol/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261119T125347-2/ledger.jsonl
08-audit/judge-runs/calibration-digest-20261119T125347-2/pack.json
08-audit/judge-runs/calibration-digest-20261119T125347-2/sealed/key.enc.json
08-audit/judge-runs/calibration-digest-20261119T125347-2/sealed/key.opened.json
08-audit/judge-runs/calibration-digest-20261119T130301-3/.ledger.lock
08-audit/judge-runs/calibration-digest-20261119T130301-3/ballots/carbon.json
08-audit/judge-runs/calibration-digest-20261119T130301-3/ballots/grok.json
08-audit/judge-runs/calibration-digest-20261119T130301-3/ballots/opus.json
08-audit/judge-runs/calibration-digest-20261119T130301-3/ballots/sol.json
08-audit/judge-runs/calibration-digest-20261119T130301-3/calibration-result.json
08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/carbon/brief.md
08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/carbon/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/carbon/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/carbon/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/carbon/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/carbon/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/carbon/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/grok/brief.md
08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/opus/brief.md
08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/opus/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/opus/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/opus/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/opus/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/opus/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/opus/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/sol/brief.md
08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/sol/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/sol/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/sol/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/sol/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/sol/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261119T130301-3/judges/sol/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261119T130301-3/ledger.jsonl
08-audit/judge-runs/calibration-digest-20261119T130301-3/pack.json
08-audit/judge-runs/calibration-digest-20261119T130301-3/sealed/key.enc.json
08-audit/judge-runs/calibration-digest-20261119T130301-3/sealed/key.opened.json
08-audit/judge-runs/calibration-digest-20261119T222018-1/.ledger.lock
08-audit/judge-runs/calibration-digest-20261119T222018-1/ballots/carbon.json
08-audit/judge-runs/calibration-digest-20261119T222018-1/ballots/grok.json
08-audit/judge-runs/calibration-digest-20261119T222018-1/ballots/opus.json
08-audit/judge-runs/calibration-digest-20261119T222018-1/ballots/sol.json
08-audit/judge-runs/calibration-digest-20261119T222018-1/calibration-result.json
08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/carbon/brief.md
08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/carbon/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/carbon/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/carbon/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/carbon/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/carbon/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/carbon/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/grok/brief.md
08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/opus/brief.md
08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/opus/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/opus/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/opus/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/opus/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/opus/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/opus/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/sol/brief.md
08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/sol/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/sol/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/sol/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/sol/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/sol/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261119T222018-1/judges/sol/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261119T222018-1/ledger.jsonl
08-audit/judge-runs/calibration-digest-20261119T222018-1/pack.json
08-audit/judge-runs/calibration-digest-20261119T222018-1/sealed/key.enc.json
08-audit/judge-runs/calibration-digest-20261119T222018-1/sealed/key.opened.json
08-audit/judge-runs/calibration-digest-20261119T222850-2/.ledger.lock
08-audit/judge-runs/calibration-digest-20261119T222850-2/ballots/carbon.json
08-audit/judge-runs/calibration-digest-20261119T222850-2/ballots/grok.json
08-audit/judge-runs/calibration-digest-20261119T222850-2/ballots/opus.json
08-audit/judge-runs/calibration-digest-20261119T222850-2/ballots/sol.json
08-audit/judge-runs/calibration-digest-20261119T222850-2/calibration-result.json
08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/carbon/brief.md
08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/carbon/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/carbon/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/carbon/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/carbon/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/carbon/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/carbon/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/grok/brief.md
08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/opus/brief.md
08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/opus/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/opus/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/opus/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/opus/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/opus/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/opus/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/sol/brief.md
08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/sol/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/sol/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/sol/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/sol/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/sol/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261119T222850-2/judges/sol/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261119T222850-2/ledger.jsonl
08-audit/judge-runs/calibration-digest-20261119T222850-2/pack.json
08-audit/judge-runs/calibration-digest-20261119T222850-2/sealed/key.enc.json
08-audit/judge-runs/calibration-digest-20261119T222850-2/sealed/key.opened.json
08-audit/judge-runs/calibration-digest-20261119T224102-3/.ledger.lock
08-audit/judge-runs/calibration-digest-20261119T224102-3/ballots/carbon.json
08-audit/judge-runs/calibration-digest-20261119T224102-3/ballots/grok.json
08-audit/judge-runs/calibration-digest-20261119T224102-3/ballots/opus.json
08-audit/judge-runs/calibration-digest-20261119T224102-3/ballots/sol.json
08-audit/judge-runs/calibration-digest-20261119T224102-3/calibration-result.json
08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/carbon/brief.md
08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/carbon/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/carbon/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/carbon/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/carbon/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/carbon/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/carbon/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/grok/brief.md
08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/opus/brief.md
08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/opus/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/opus/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/opus/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/opus/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/opus/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/opus/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/sol/brief.md
08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/sol/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/sol/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/sol/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/sol/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/sol/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261119T224102-3/judges/sol/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261119T224102-3/ledger.jsonl
08-audit/judge-runs/calibration-digest-20261119T224102-3/pack.json
08-audit/judge-runs/calibration-digest-20261119T224102-3/sealed/key.enc.json
08-audit/judge-runs/calibration-digest-20261119T224102-3/sealed/key.opened.json
08-audit/judge-runs/calibration-digest-20261119T225135-1/.ledger.lock
08-audit/judge-runs/calibration-digest-20261119T225135-1/ballots/grok.json
08-audit/judge-runs/calibration-digest-20261119T225135-1/calibration-result.json
08-audit/judge-runs/calibration-digest-20261119T225135-1/judges/grok/brief.md
08-audit/judge-runs/calibration-digest-20261119T225135-1/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261119T225135-1/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261119T225135-1/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261119T225135-1/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261119T225135-1/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261119T225135-1/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261119T225135-1/ledger.jsonl
08-audit/judge-runs/calibration-digest-20261119T225135-1/pack.json
08-audit/judge-runs/calibration-digest-20261119T225135-1/sealed/key.enc.json
08-audit/judge-runs/calibration-digest-20261119T225135-1/sealed/key.opened.json
08-audit/judge-runs/calibration-digest-20261120T002548-1/.ledger.lock
08-audit/judge-runs/calibration-digest-20261120T002548-1/ballots/carbon.json
08-audit/judge-runs/calibration-digest-20261120T002548-1/ballots/grok.json
08-audit/judge-runs/calibration-digest-20261120T002548-1/ballots/opus.json
08-audit/judge-runs/calibration-digest-20261120T002548-1/ballots/sol.json
08-audit/judge-runs/calibration-digest-20261120T002548-1/calibration-result.json
08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/carbon/brief.md
08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/carbon/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/carbon/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/carbon/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/carbon/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/carbon/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/carbon/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/grok/brief.md
08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/opus/brief.md
08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/opus/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/opus/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/opus/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/opus/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/opus/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/opus/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/sol/brief.md
08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/sol/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/sol/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/sol/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/sol/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/sol/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261120T002548-1/judges/sol/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261120T002548-1/ledger.jsonl
08-audit/judge-runs/calibration-digest-20261120T002548-1/pack.json
08-audit/judge-runs/calibration-digest-20261120T002548-1/sealed/key.enc.json
08-audit/judge-runs/calibration-digest-20261120T002548-1/sealed/key.opened.json
08-audit/judge-runs/calibration-digest-20261120T004022-2/.ledger.lock
08-audit/judge-runs/calibration-digest-20261120T004022-2/ballots/carbon.json
08-audit/judge-runs/calibration-digest-20261120T004022-2/ballots/grok.json
08-audit/judge-runs/calibration-digest-20261120T004022-2/ballots/opus.json
08-audit/judge-runs/calibration-digest-20261120T004022-2/ballots/sol.json
08-audit/judge-runs/calibration-digest-20261120T004022-2/calibration-result.json
08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/carbon/brief.md
08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/carbon/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/carbon/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/carbon/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/carbon/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/carbon/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/carbon/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/grok/brief.md
08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/opus/brief.md
08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/opus/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/opus/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/opus/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/opus/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/opus/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/opus/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/sol/brief.md
08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/sol/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/sol/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/sol/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/sol/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/sol/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261120T004022-2/judges/sol/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261120T004022-2/ledger.jsonl
08-audit/judge-runs/calibration-digest-20261120T004022-2/pack.json
08-audit/judge-runs/calibration-digest-20261120T004022-2/sealed/key.enc.json
08-audit/judge-runs/calibration-digest-20261120T004022-2/sealed/key.opened.json
08-audit/judge-runs/calibration-digest-20261120T004825-3/.ledger.lock
08-audit/judge-runs/calibration-digest-20261120T004825-3/ballots/carbon.json
08-audit/judge-runs/calibration-digest-20261120T004825-3/ballots/grok.json
08-audit/judge-runs/calibration-digest-20261120T004825-3/ballots/opus.json
08-audit/judge-runs/calibration-digest-20261120T004825-3/ballots/sol.json
08-audit/judge-runs/calibration-digest-20261120T004825-3/calibration-result.json
08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/carbon/brief.md
08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/carbon/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/carbon/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/carbon/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/carbon/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/carbon/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/carbon/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/grok/brief.md
08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/opus/brief.md
08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/opus/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/opus/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/opus/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/opus/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/opus/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/opus/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/sol/brief.md
08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/sol/items/A/content.txt
08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/sol/items/B/content.txt
08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/sol/items/C/content.txt
08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/sol/items/D/content.txt
08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/sol/items/E/content.txt
08-audit/judge-runs/calibration-digest-20261120T004825-3/judges/sol/items/F/content.txt
08-audit/judge-runs/calibration-digest-20261120T004825-3/ledger.jsonl
08-audit/judge-runs/calibration-digest-20261120T004825-3/pack.json
08-audit/judge-runs/calibration-digest-20261120T004825-3/sealed/key.enc.json
08-audit/judge-runs/calibration-digest-20261120T004825-3/sealed/key.opened.json
08-audit/judge-runs/calibration-email-20261119T112434/ballots/carbon.json
08-audit/judge-runs/calibration-email-20261119T112434/ballots/grok.json
08-audit/judge-runs/calibration-email-20261119T112434/ballots/opus.json
08-audit/judge-runs/calibration-email-20261119T112434/ballots/sol.json
08-audit/judge-runs/calibration-email-20261119T112434/calibration-result.json
08-audit/judge-runs/calibration-email-20261119T112434/judges/carbon/brief.md
08-audit/judge-runs/calibration-email-20261119T112434/judges/carbon/items/A/content.txt
08-audit/judge-runs/calibration-email-20261119T112434/judges/carbon/items/B/content.txt
08-audit/judge-runs/calibration-email-20261119T112434/judges/carbon/items/C/content.txt
08-audit/judge-runs/calibration-email-20261119T112434/judges/carbon/items/D/content.txt
08-audit/judge-runs/calibration-email-20261119T112434/judges/carbon/items/E/content.txt
08-audit/judge-runs/calibration-email-20261119T112434/judges/carbon/items/F/content.txt
08-audit/judge-runs/calibration-email-20261119T112434/judges/grok/brief.md
08-audit/judge-runs/calibration-email-20261119T112434/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-email-20261119T112434/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-email-20261119T112434/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-email-20261119T112434/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-email-20261119T112434/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-email-20261119T112434/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-email-20261119T112434/judges/opus/brief.md
08-audit/judge-runs/calibration-email-20261119T112434/judges/opus/items/A/content.txt
08-audit/judge-runs/calibration-email-20261119T112434/judges/opus/items/B/content.txt
08-audit/judge-runs/calibration-email-20261119T112434/judges/opus/items/C/content.txt
08-audit/judge-runs/calibration-email-20261119T112434/judges/opus/items/D/content.txt
08-audit/judge-runs/calibration-email-20261119T112434/judges/opus/items/E/content.txt
08-audit/judge-runs/calibration-email-20261119T112434/judges/opus/items/F/content.txt
08-audit/judge-runs/calibration-email-20261119T112434/judges/sol/brief.md
08-audit/judge-runs/calibration-email-20261119T112434/judges/sol/items/A/content.txt
08-audit/judge-runs/calibration-email-20261119T112434/judges/sol/items/B/content.txt
08-audit/judge-runs/calibration-email-20261119T112434/judges/sol/items/C/content.txt
08-audit/judge-runs/calibration-email-20261119T112434/judges/sol/items/D/content.txt
08-audit/judge-runs/calibration-email-20261119T112434/judges/sol/items/E/content.txt
08-audit/judge-runs/calibration-email-20261119T112434/judges/sol/items/F/content.txt
08-audit/judge-runs/calibration-email-20261119T112434/ledger.jsonl
08-audit/judge-runs/calibration-email-20261119T112434/pack.json
08-audit/judge-runs/calibration-email-20261119T112434/sealed/key.enc.json
08-audit/judge-runs/calibration-email-20261119T112434/sealed/key.opened.json
08-audit/judge-runs/calibration-email-20261119T114445/.ledger.lock
08-audit/judge-runs/calibration-email-20261119T114445/ballots/carbon.json
08-audit/judge-runs/calibration-email-20261119T114445/ballots/grok.json
08-audit/judge-runs/calibration-email-20261119T114445/ballots/opus.json
08-audit/judge-runs/calibration-email-20261119T114445/ballots/sol.json
08-audit/judge-runs/calibration-email-20261119T114445/calibration-result.json
08-audit/judge-runs/calibration-email-20261119T114445/judges/carbon/brief.md
08-audit/judge-runs/calibration-email-20261119T114445/judges/carbon/items/A/content.txt
08-audit/judge-runs/calibration-email-20261119T114445/judges/carbon/items/B/content.txt
08-audit/judge-runs/calibration-email-20261119T114445/judges/carbon/items/C/content.txt
08-audit/judge-runs/calibration-email-20261119T114445/judges/carbon/items/D/content.txt
08-audit/judge-runs/calibration-email-20261119T114445/judges/carbon/items/E/content.txt
08-audit/judge-runs/calibration-email-20261119T114445/judges/carbon/items/F/content.txt
08-audit/judge-runs/calibration-email-20261119T114445/judges/grok/brief.md
08-audit/judge-runs/calibration-email-20261119T114445/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-email-20261119T114445/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-email-20261119T114445/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-email-20261119T114445/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-email-20261119T114445/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-email-20261119T114445/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-email-20261119T114445/judges/opus/brief.md
08-audit/judge-runs/calibration-email-20261119T114445/judges/opus/items/A/content.txt
08-audit/judge-runs/calibration-email-20261119T114445/judges/opus/items/B/content.txt
08-audit/judge-runs/calibration-email-20261119T114445/judges/opus/items/C/content.txt
08-audit/judge-runs/calibration-email-20261119T114445/judges/opus/items/D/content.txt
08-audit/judge-runs/calibration-email-20261119T114445/judges/opus/items/E/content.txt
08-audit/judge-runs/calibration-email-20261119T114445/judges/opus/items/F/content.txt
08-audit/judge-runs/calibration-email-20261119T114445/judges/sol/brief.md
08-audit/judge-runs/calibration-email-20261119T114445/judges/sol/items/A/content.txt
08-audit/judge-runs/calibration-email-20261119T114445/judges/sol/items/B/content.txt
08-audit/judge-runs/calibration-email-20261119T114445/judges/sol/items/C/content.txt
08-audit/judge-runs/calibration-email-20261119T114445/judges/sol/items/D/content.txt
08-audit/judge-runs/calibration-email-20261119T114445/judges/sol/items/E/content.txt
08-audit/judge-runs/calibration-email-20261119T114445/judges/sol/items/F/content.txt
08-audit/judge-runs/calibration-email-20261119T114445/ledger.jsonl
08-audit/judge-runs/calibration-email-20261119T114445/pack.json
08-audit/judge-runs/calibration-email-20261119T114445/sealed/key.enc.json
08-audit/judge-runs/calibration-email-20261119T114445/sealed/key.opened.json
08-audit/judge-runs/calibration-email-20261119T124550-1/.ledger.lock
08-audit/judge-runs/calibration-email-20261119T124550-1/ballots/carbon.json
08-audit/judge-runs/calibration-email-20261119T124550-1/ballots/grok.json
08-audit/judge-runs/calibration-email-20261119T124550-1/ballots/opus.json
08-audit/judge-runs/calibration-email-20261119T124550-1/ballots/sol.json
08-audit/judge-runs/calibration-email-20261119T124550-1/calibration-result.json
08-audit/judge-runs/calibration-email-20261119T124550-1/judges/carbon/brief.md
08-audit/judge-runs/calibration-email-20261119T124550-1/judges/carbon/items/A/content.txt
08-audit/judge-runs/calibration-email-20261119T124550-1/judges/carbon/items/B/content.txt
08-audit/judge-runs/calibration-email-20261119T124550-1/judges/carbon/items/C/content.txt
08-audit/judge-runs/calibration-email-20261119T124550-1/judges/carbon/items/D/content.txt
08-audit/judge-runs/calibration-email-20261119T124550-1/judges/carbon/items/E/content.txt
08-audit/judge-runs/calibration-email-20261119T124550-1/judges/carbon/items/F/content.txt
08-audit/judge-runs/calibration-email-20261119T124550-1/judges/grok/brief.md
08-audit/judge-runs/calibration-email-20261119T124550-1/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-email-20261119T124550-1/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-email-20261119T124550-1/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-email-20261119T124550-1/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-email-20261119T124550-1/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-email-20261119T124550-1/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-email-20261119T124550-1/judges/opus/brief.md
08-audit/judge-runs/calibration-email-20261119T124550-1/judges/opus/items/A/content.txt
08-audit/judge-runs/calibration-email-20261119T124550-1/judges/opus/items/B/content.txt
08-audit/judge-runs/calibration-email-20261119T124550-1/judges/opus/items/C/content.txt
08-audit/judge-runs/calibration-email-20261119T124550-1/judges/opus/items/D/content.txt
08-audit/judge-runs/calibration-email-20261119T124550-1/judges/opus/items/E/content.txt
08-audit/judge-runs/calibration-email-20261119T124550-1/judges/opus/items/F/content.txt
08-audit/judge-runs/calibration-email-20261119T124550-1/judges/sol/brief.md
08-audit/judge-runs/calibration-email-20261119T124550-1/judges/sol/items/A/content.txt
08-audit/judge-runs/calibration-email-20261119T124550-1/judges/sol/items/B/content.txt
08-audit/judge-runs/calibration-email-20261119T124550-1/judges/sol/items/C/content.txt
08-audit/judge-runs/calibration-email-20261119T124550-1/judges/sol/items/D/content.txt
08-audit/judge-runs/calibration-email-20261119T124550-1/judges/sol/items/E/content.txt
08-audit/judge-runs/calibration-email-20261119T124550-1/judges/sol/items/F/content.txt
08-audit/judge-runs/calibration-email-20261119T124550-1/ledger.jsonl
08-audit/judge-runs/calibration-email-20261119T124550-1/pack.json
08-audit/judge-runs/calibration-email-20261119T124550-1/sealed/key.enc.json
08-audit/judge-runs/calibration-email-20261119T124550-1/sealed/key.opened.json
08-audit/judge-runs/calibration-email-20261119T125550-2/.ledger.lock
08-audit/judge-runs/calibration-email-20261119T125550-2/ballots/carbon.json
08-audit/judge-runs/calibration-email-20261119T125550-2/ballots/grok.json
08-audit/judge-runs/calibration-email-20261119T125550-2/ballots/opus.json
08-audit/judge-runs/calibration-email-20261119T125550-2/ballots/sol.json
08-audit/judge-runs/calibration-email-20261119T125550-2/calibration-result.json
08-audit/judge-runs/calibration-email-20261119T125550-2/judges/carbon/brief.md
08-audit/judge-runs/calibration-email-20261119T125550-2/judges/carbon/items/A/content.txt
08-audit/judge-runs/calibration-email-20261119T125550-2/judges/carbon/items/B/content.txt
08-audit/judge-runs/calibration-email-20261119T125550-2/judges/carbon/items/C/content.txt
08-audit/judge-runs/calibration-email-20261119T125550-2/judges/carbon/items/D/content.txt
08-audit/judge-runs/calibration-email-20261119T125550-2/judges/carbon/items/E/content.txt
08-audit/judge-runs/calibration-email-20261119T125550-2/judges/carbon/items/F/content.txt
08-audit/judge-runs/calibration-email-20261119T125550-2/judges/grok/brief.md
08-audit/judge-runs/calibration-email-20261119T125550-2/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-email-20261119T125550-2/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-email-20261119T125550-2/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-email-20261119T125550-2/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-email-20261119T125550-2/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-email-20261119T125550-2/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-email-20261119T125550-2/judges/opus/brief.md
08-audit/judge-runs/calibration-email-20261119T125550-2/judges/opus/items/A/content.txt
08-audit/judge-runs/calibration-email-20261119T125550-2/judges/opus/items/B/content.txt
08-audit/judge-runs/calibration-email-20261119T125550-2/judges/opus/items/C/content.txt
08-audit/judge-runs/calibration-email-20261119T125550-2/judges/opus/items/D/content.txt
08-audit/judge-runs/calibration-email-20261119T125550-2/judges/opus/items/E/content.txt
08-audit/judge-runs/calibration-email-20261119T125550-2/judges/opus/items/F/content.txt
08-audit/judge-runs/calibration-email-20261119T125550-2/judges/sol/brief.md
08-audit/judge-runs/calibration-email-20261119T125550-2/judges/sol/items/A/content.txt
08-audit/judge-runs/calibration-email-20261119T125550-2/judges/sol/items/B/content.txt
08-audit/judge-runs/calibration-email-20261119T125550-2/judges/sol/items/C/content.txt
08-audit/judge-runs/calibration-email-20261119T125550-2/judges/sol/items/D/content.txt
08-audit/judge-runs/calibration-email-20261119T125550-2/judges/sol/items/E/content.txt
08-audit/judge-runs/calibration-email-20261119T125550-2/judges/sol/items/F/content.txt
08-audit/judge-runs/calibration-email-20261119T125550-2/ledger.jsonl
08-audit/judge-runs/calibration-email-20261119T125550-2/pack.json
08-audit/judge-runs/calibration-email-20261119T125550-2/sealed/key.enc.json
08-audit/judge-runs/calibration-email-20261119T125550-2/sealed/key.opened.json
08-audit/judge-runs/calibration-email-20261119T130608-3/.ledger.lock
08-audit/judge-runs/calibration-email-20261119T130608-3/ballots/carbon.json
08-audit/judge-runs/calibration-email-20261119T130608-3/ballots/grok.json
08-audit/judge-runs/calibration-email-20261119T130608-3/ballots/opus.json
08-audit/judge-runs/calibration-email-20261119T130608-3/ballots/sol.json
08-audit/judge-runs/calibration-email-20261119T130608-3/calibration-result.json
08-audit/judge-runs/calibration-email-20261119T130608-3/judges/carbon/brief.md
08-audit/judge-runs/calibration-email-20261119T130608-3/judges/carbon/items/A/content.txt
08-audit/judge-runs/calibration-email-20261119T130608-3/judges/carbon/items/B/content.txt
08-audit/judge-runs/calibration-email-20261119T130608-3/judges/carbon/items/C/content.txt
08-audit/judge-runs/calibration-email-20261119T130608-3/judges/carbon/items/D/content.txt
08-audit/judge-runs/calibration-email-20261119T130608-3/judges/carbon/items/E/content.txt
08-audit/judge-runs/calibration-email-20261119T130608-3/judges/carbon/items/F/content.txt
08-audit/judge-runs/calibration-email-20261119T130608-3/judges/grok/brief.md
08-audit/judge-runs/calibration-email-20261119T130608-3/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-email-20261119T130608-3/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-email-20261119T130608-3/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-email-20261119T130608-3/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-email-20261119T130608-3/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-email-20261119T130608-3/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-email-20261119T130608-3/judges/opus/brief.md
08-audit/judge-runs/calibration-email-20261119T130608-3/judges/opus/items/A/content.txt
08-audit/judge-runs/calibration-email-20261119T130608-3/judges/opus/items/B/content.txt
08-audit/judge-runs/calibration-email-20261119T130608-3/judges/opus/items/C/content.txt
08-audit/judge-runs/calibration-email-20261119T130608-3/judges/opus/items/D/content.txt
08-audit/judge-runs/calibration-email-20261119T130608-3/judges/opus/items/E/content.txt
08-audit/judge-runs/calibration-email-20261119T130608-3/judges/opus/items/F/content.txt
08-audit/judge-runs/calibration-email-20261119T130608-3/judges/sol/brief.md
08-audit/judge-runs/calibration-email-20261119T130608-3/judges/sol/items/A/content.txt
08-audit/judge-runs/calibration-email-20261119T130608-3/judges/sol/items/B/content.txt
08-audit/judge-runs/calibration-email-20261119T130608-3/judges/sol/items/C/content.txt
08-audit/judge-runs/calibration-email-20261119T130608-3/judges/sol/items/D/content.txt
08-audit/judge-runs/calibration-email-20261119T130608-3/judges/sol/items/E/content.txt
08-audit/judge-runs/calibration-email-20261119T130608-3/judges/sol/items/F/content.txt
08-audit/judge-runs/calibration-email-20261119T130608-3/ledger.jsonl
08-audit/judge-runs/calibration-email-20261119T130608-3/pack.json
08-audit/judge-runs/calibration-email-20261119T130608-3/sealed/key.enc.json
08-audit/judge-runs/calibration-email-20261119T130608-3/sealed/key.opened.json
08-audit/judge-runs/calibration-script-20261119T112434/ballots/carbon.json
08-audit/judge-runs/calibration-script-20261119T112434/ballots/grok.json
08-audit/judge-runs/calibration-script-20261119T112434/ballots/opus.json
08-audit/judge-runs/calibration-script-20261119T112434/ballots/sol.json
08-audit/judge-runs/calibration-script-20261119T112434/calibration-result.json
08-audit/judge-runs/calibration-script-20261119T112434/judges/carbon/brief.md
08-audit/judge-runs/calibration-script-20261119T112434/judges/carbon/items/A/content.txt
08-audit/judge-runs/calibration-script-20261119T112434/judges/carbon/items/B/content.txt
08-audit/judge-runs/calibration-script-20261119T112434/judges/carbon/items/C/content.txt
08-audit/judge-runs/calibration-script-20261119T112434/judges/carbon/items/D/content.txt
08-audit/judge-runs/calibration-script-20261119T112434/judges/carbon/items/E/content.txt
08-audit/judge-runs/calibration-script-20261119T112434/judges/carbon/items/F/content.txt
08-audit/judge-runs/calibration-script-20261119T112434/judges/grok/brief.md
08-audit/judge-runs/calibration-script-20261119T112434/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-script-20261119T112434/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-script-20261119T112434/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-script-20261119T112434/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-script-20261119T112434/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-script-20261119T112434/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-script-20261119T112434/judges/opus/brief.md
08-audit/judge-runs/calibration-script-20261119T112434/judges/opus/items/A/content.txt
08-audit/judge-runs/calibration-script-20261119T112434/judges/opus/items/B/content.txt
08-audit/judge-runs/calibration-script-20261119T112434/judges/opus/items/C/content.txt
08-audit/judge-runs/calibration-script-20261119T112434/judges/opus/items/D/content.txt
08-audit/judge-runs/calibration-script-20261119T112434/judges/opus/items/E/content.txt
08-audit/judge-runs/calibration-script-20261119T112434/judges/opus/items/F/content.txt
08-audit/judge-runs/calibration-script-20261119T112434/judges/sol/brief.md
08-audit/judge-runs/calibration-script-20261119T112434/judges/sol/items/A/content.txt
08-audit/judge-runs/calibration-script-20261119T112434/judges/sol/items/B/content.txt
08-audit/judge-runs/calibration-script-20261119T112434/judges/sol/items/C/content.txt
08-audit/judge-runs/calibration-script-20261119T112434/judges/sol/items/D/content.txt
08-audit/judge-runs/calibration-script-20261119T112434/judges/sol/items/E/content.txt
08-audit/judge-runs/calibration-script-20261119T112434/judges/sol/items/F/content.txt
08-audit/judge-runs/calibration-script-20261119T112434/ledger.jsonl
08-audit/judge-runs/calibration-script-20261119T112434/pack.json
08-audit/judge-runs/calibration-script-20261119T112434/sealed/key.enc.json
08-audit/judge-runs/calibration-script-20261119T112434/sealed/key.opened.json
08-audit/judge-runs/calibration-script-20261119T114445/.ledger.lock
08-audit/judge-runs/calibration-script-20261119T114445/ballots/carbon.json
08-audit/judge-runs/calibration-script-20261119T114445/ballots/grok.json
08-audit/judge-runs/calibration-script-20261119T114445/ballots/opus.json
08-audit/judge-runs/calibration-script-20261119T114445/ballots/sol.json
08-audit/judge-runs/calibration-script-20261119T114445/calibration-result.json
08-audit/judge-runs/calibration-script-20261119T114445/judges/carbon/brief.md
08-audit/judge-runs/calibration-script-20261119T114445/judges/carbon/items/A/content.txt
08-audit/judge-runs/calibration-script-20261119T114445/judges/carbon/items/B/content.txt
08-audit/judge-runs/calibration-script-20261119T114445/judges/carbon/items/C/content.txt
08-audit/judge-runs/calibration-script-20261119T114445/judges/carbon/items/D/content.txt
08-audit/judge-runs/calibration-script-20261119T114445/judges/carbon/items/E/content.txt
08-audit/judge-runs/calibration-script-20261119T114445/judges/carbon/items/F/content.txt
08-audit/judge-runs/calibration-script-20261119T114445/judges/grok/brief.md
08-audit/judge-runs/calibration-script-20261119T114445/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-script-20261119T114445/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-script-20261119T114445/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-script-20261119T114445/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-script-20261119T114445/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-script-20261119T114445/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-script-20261119T114445/judges/opus/brief.md
08-audit/judge-runs/calibration-script-20261119T114445/judges/opus/items/A/content.txt
08-audit/judge-runs/calibration-script-20261119T114445/judges/opus/items/B/content.txt
08-audit/judge-runs/calibration-script-20261119T114445/judges/opus/items/C/content.txt
08-audit/judge-runs/calibration-script-20261119T114445/judges/opus/items/D/content.txt
08-audit/judge-runs/calibration-script-20261119T114445/judges/opus/items/E/content.txt
08-audit/judge-runs/calibration-script-20261119T114445/judges/opus/items/F/content.txt
08-audit/judge-runs/calibration-script-20261119T114445/judges/sol/brief.md
08-audit/judge-runs/calibration-script-20261119T114445/judges/sol/items/A/content.txt
08-audit/judge-runs/calibration-script-20261119T114445/judges/sol/items/B/content.txt
08-audit/judge-runs/calibration-script-20261119T114445/judges/sol/items/C/content.txt
08-audit/judge-runs/calibration-script-20261119T114445/judges/sol/items/D/content.txt
08-audit/judge-runs/calibration-script-20261119T114445/judges/sol/items/E/content.txt
08-audit/judge-runs/calibration-script-20261119T114445/judges/sol/items/F/content.txt
08-audit/judge-runs/calibration-script-20261119T114445/ledger.jsonl
08-audit/judge-runs/calibration-script-20261119T114445/pack.json
08-audit/judge-runs/calibration-script-20261119T114445/sealed/key.enc.json
08-audit/judge-runs/calibration-script-20261119T114445/sealed/key.opened.json
08-audit/judge-runs/calibration-script-20261119T124412-1/.ledger.lock
08-audit/judge-runs/calibration-script-20261119T124412-1/ballots/sol.json
08-audit/judge-runs/calibration-script-20261119T124412-1/calibration-result.json
08-audit/judge-runs/calibration-script-20261119T124412-1/judges/sol/brief.md
08-audit/judge-runs/calibration-script-20261119T124412-1/judges/sol/items/A/content.txt
08-audit/judge-runs/calibration-script-20261119T124412-1/judges/sol/items/B/content.txt
08-audit/judge-runs/calibration-script-20261119T124412-1/judges/sol/items/C/content.txt
08-audit/judge-runs/calibration-script-20261119T124412-1/judges/sol/items/D/content.txt
08-audit/judge-runs/calibration-script-20261119T124412-1/judges/sol/items/E/content.txt
08-audit/judge-runs/calibration-script-20261119T124412-1/judges/sol/items/F/content.txt
08-audit/judge-runs/calibration-script-20261119T124412-1/ledger.jsonl
08-audit/judge-runs/calibration-script-20261119T124412-1/pack.json
08-audit/judge-runs/calibration-script-20261119T124412-1/sealed/key.enc.json
08-audit/judge-runs/calibration-script-20261119T124412-1/sealed/key.opened.json
08-audit/judge-runs/calibration-script-20261119T124550-1/.ledger.lock
08-audit/judge-runs/calibration-script-20261119T124550-1/ballots/carbon.json
08-audit/judge-runs/calibration-script-20261119T124550-1/ballots/grok.json
08-audit/judge-runs/calibration-script-20261119T124550-1/ballots/opus.json
08-audit/judge-runs/calibration-script-20261119T124550-1/ballots/sol.json
08-audit/judge-runs/calibration-script-20261119T124550-1/calibration-result.json
08-audit/judge-runs/calibration-script-20261119T124550-1/judges/carbon/brief.md
08-audit/judge-runs/calibration-script-20261119T124550-1/judges/carbon/items/A/content.txt
08-audit/judge-runs/calibration-script-20261119T124550-1/judges/carbon/items/B/content.txt
08-audit/judge-runs/calibration-script-20261119T124550-1/judges/carbon/items/C/content.txt
08-audit/judge-runs/calibration-script-20261119T124550-1/judges/carbon/items/D/content.txt
08-audit/judge-runs/calibration-script-20261119T124550-1/judges/carbon/items/E/content.txt
08-audit/judge-runs/calibration-script-20261119T124550-1/judges/carbon/items/F/content.txt
08-audit/judge-runs/calibration-script-20261119T124550-1/judges/grok/brief.md
08-audit/judge-runs/calibration-script-20261119T124550-1/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-script-20261119T124550-1/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-script-20261119T124550-1/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-script-20261119T124550-1/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-script-20261119T124550-1/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-script-20261119T124550-1/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-script-20261119T124550-1/judges/opus/brief.md
08-audit/judge-runs/calibration-script-20261119T124550-1/judges/opus/items/A/content.txt
08-audit/judge-runs/calibration-script-20261119T124550-1/judges/opus/items/B/content.txt
08-audit/judge-runs/calibration-script-20261119T124550-1/judges/opus/items/C/content.txt
08-audit/judge-runs/calibration-script-20261119T124550-1/judges/opus/items/D/content.txt
08-audit/judge-runs/calibration-script-20261119T124550-1/judges/opus/items/E/content.txt
08-audit/judge-runs/calibration-script-20261119T124550-1/judges/opus/items/F/content.txt
08-audit/judge-runs/calibration-script-20261119T124550-1/judges/sol/brief.md
08-audit/judge-runs/calibration-script-20261119T124550-1/judges/sol/items/A/content.txt
08-audit/judge-runs/calibration-script-20261119T124550-1/judges/sol/items/B/content.txt
08-audit/judge-runs/calibration-script-20261119T124550-1/judges/sol/items/C/content.txt
08-audit/judge-runs/calibration-script-20261119T124550-1/judges/sol/items/D/content.txt
08-audit/judge-runs/calibration-script-20261119T124550-1/judges/sol/items/E/content.txt
08-audit/judge-runs/calibration-script-20261119T124550-1/judges/sol/items/F/content.txt
08-audit/judge-runs/calibration-script-20261119T124550-1/ledger.jsonl
08-audit/judge-runs/calibration-script-20261119T124550-1/pack.json
08-audit/judge-runs/calibration-script-20261119T124550-1/sealed/key.enc.json
08-audit/judge-runs/calibration-script-20261119T124550-1/sealed/key.opened.json
08-audit/judge-runs/calibration-script-20261119T125319-2/.ledger.lock
08-audit/judge-runs/calibration-script-20261119T125319-2/ballots/carbon.json
08-audit/judge-runs/calibration-script-20261119T125319-2/ballots/grok.json
08-audit/judge-runs/calibration-script-20261119T125319-2/ballots/opus.json
08-audit/judge-runs/calibration-script-20261119T125319-2/ballots/sol.json
08-audit/judge-runs/calibration-script-20261119T125319-2/calibration-result.json
08-audit/judge-runs/calibration-script-20261119T125319-2/judges/carbon/brief.md
08-audit/judge-runs/calibration-script-20261119T125319-2/judges/carbon/items/A/content.txt
08-audit/judge-runs/calibration-script-20261119T125319-2/judges/carbon/items/B/content.txt
08-audit/judge-runs/calibration-script-20261119T125319-2/judges/carbon/items/C/content.txt
08-audit/judge-runs/calibration-script-20261119T125319-2/judges/carbon/items/D/content.txt
08-audit/judge-runs/calibration-script-20261119T125319-2/judges/carbon/items/E/content.txt
08-audit/judge-runs/calibration-script-20261119T125319-2/judges/carbon/items/F/content.txt
08-audit/judge-runs/calibration-script-20261119T125319-2/judges/grok/brief.md
08-audit/judge-runs/calibration-script-20261119T125319-2/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-script-20261119T125319-2/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-script-20261119T125319-2/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-script-20261119T125319-2/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-script-20261119T125319-2/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-script-20261119T125319-2/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-script-20261119T125319-2/judges/opus/brief.md
08-audit/judge-runs/calibration-script-20261119T125319-2/judges/opus/items/A/content.txt
08-audit/judge-runs/calibration-script-20261119T125319-2/judges/opus/items/B/content.txt
08-audit/judge-runs/calibration-script-20261119T125319-2/judges/opus/items/C/content.txt
08-audit/judge-runs/calibration-script-20261119T125319-2/judges/opus/items/D/content.txt
08-audit/judge-runs/calibration-script-20261119T125319-2/judges/opus/items/E/content.txt
08-audit/judge-runs/calibration-script-20261119T125319-2/judges/opus/items/F/content.txt
08-audit/judge-runs/calibration-script-20261119T125319-2/judges/sol/brief.md
08-audit/judge-runs/calibration-script-20261119T125319-2/judges/sol/items/A/content.txt
08-audit/judge-runs/calibration-script-20261119T125319-2/judges/sol/items/B/content.txt
08-audit/judge-runs/calibration-script-20261119T125319-2/judges/sol/items/C/content.txt
08-audit/judge-runs/calibration-script-20261119T125319-2/judges/sol/items/D/content.txt
08-audit/judge-runs/calibration-script-20261119T125319-2/judges/sol/items/E/content.txt
08-audit/judge-runs/calibration-script-20261119T125319-2/judges/sol/items/F/content.txt
08-audit/judge-runs/calibration-script-20261119T125319-2/ledger.jsonl
08-audit/judge-runs/calibration-script-20261119T125319-2/pack.json
08-audit/judge-runs/calibration-script-20261119T125319-2/sealed/key.enc.json
08-audit/judge-runs/calibration-script-20261119T125319-2/sealed/key.opened.json
08-audit/judge-runs/calibration-script-20261119T130056-3/.ledger.lock
08-audit/judge-runs/calibration-script-20261119T130056-3/ballots/carbon.json
08-audit/judge-runs/calibration-script-20261119T130056-3/ballots/grok.json
08-audit/judge-runs/calibration-script-20261119T130056-3/ballots/opus.json
08-audit/judge-runs/calibration-script-20261119T130056-3/ballots/sol.json
08-audit/judge-runs/calibration-script-20261119T130056-3/calibration-result.json
08-audit/judge-runs/calibration-script-20261119T130056-3/judges/carbon/brief.md
08-audit/judge-runs/calibration-script-20261119T130056-3/judges/carbon/items/A/content.txt
08-audit/judge-runs/calibration-script-20261119T130056-3/judges/carbon/items/B/content.txt
08-audit/judge-runs/calibration-script-20261119T130056-3/judges/carbon/items/C/content.txt
08-audit/judge-runs/calibration-script-20261119T130056-3/judges/carbon/items/D/content.txt
08-audit/judge-runs/calibration-script-20261119T130056-3/judges/carbon/items/E/content.txt
08-audit/judge-runs/calibration-script-20261119T130056-3/judges/carbon/items/F/content.txt
08-audit/judge-runs/calibration-script-20261119T130056-3/judges/grok/brief.md
08-audit/judge-runs/calibration-script-20261119T130056-3/judges/grok/items/A/content.txt
08-audit/judge-runs/calibration-script-20261119T130056-3/judges/grok/items/B/content.txt
08-audit/judge-runs/calibration-script-20261119T130056-3/judges/grok/items/C/content.txt
08-audit/judge-runs/calibration-script-20261119T130056-3/judges/grok/items/D/content.txt
08-audit/judge-runs/calibration-script-20261119T130056-3/judges/grok/items/E/content.txt
08-audit/judge-runs/calibration-script-20261119T130056-3/judges/grok/items/F/content.txt
08-audit/judge-runs/calibration-script-20261119T130056-3/judges/opus/brief.md
08-audit/judge-runs/calibration-script-20261119T130056-3/judges/opus/items/A/content.txt
08-audit/judge-runs/calibration-script-20261119T130056-3/judges/opus/items/B/content.txt
08-audit/judge-runs/calibration-script-20261119T130056-3/judges/opus/items/C/content.txt
08-audit/judge-runs/calibration-script-20261119T130056-3/judges/opus/items/D/content.txt
08-audit/judge-runs/calibration-script-20261119T130056-3/judges/opus/items/E/content.txt
08-audit/judge-runs/calibration-script-20261119T130056-3/judges/opus/items/F/content.txt
08-audit/judge-runs/calibration-script-20261119T130056-3/judges/sol/brief.md
08-audit/judge-runs/calibration-script-20261119T130056-3/judges/sol/items/A/content.txt
08-audit/judge-runs/calibration-script-20261119T130056-3/judges/sol/items/B/content.txt
08-audit/judge-runs/calibration-script-20261119T130056-3/judges/sol/items/C/content.txt
08-audit/judge-runs/calibration-script-20261119T130056-3/judges/sol/items/D/content.txt
08-audit/judge-runs/calibration-script-20261119T130056-3/judges/sol/items/E/content.txt
08-audit/judge-runs/calibration-script-20261119T130056-3/judges/sol/items/F/content.txt
08-audit/judge-runs/calibration-script-20261119T130056-3/ledger.jsonl
08-audit/judge-runs/calibration-script-20261119T130056-3/pack.json
08-audit/judge-runs/calibration-script-20261119T130056-3/sealed/key.enc.json
08-audit/judge-runs/calibration-script-20261119T130056-3/sealed/key.opened.json
08-audit/judge-runs/calibration-still-20261119T113312/ballots/carbon.json
08-audit/judge-runs/calibration-still-20261119T113312/ballots/grok.json
08-audit/judge-runs/calibration-still-20261119T113312/ballots/opus.json
08-audit/judge-runs/calibration-still-20261119T113312/ballots/sol.json
08-audit/judge-runs/calibration-still-20261119T113312/calibration-result.json
08-audit/judge-runs/calibration-still-20261119T113312/judges/carbon/brief.md
08-audit/judge-runs/calibration-still-20261119T113312/judges/carbon/items/A/frames/001.png
08-audit/judge-runs/calibration-still-20261119T113312/judges/carbon/items/A/timeline.json
08-audit/judge-runs/calibration-still-20261119T113312/judges/carbon/items/B/frames/001.png
08-audit/judge-runs/calibration-still-20261119T113312/judges/carbon/items/B/timeline.json
08-audit/judge-runs/calibration-still-20261119T113312/judges/carbon/items/C/frames/001.png
08-audit/judge-runs/calibration-still-20261119T113312/judges/carbon/items/C/timeline.json
08-audit/judge-runs/calibration-still-20261119T113312/judges/carbon/items/D/frames/001.png
08-audit/judge-runs/calibration-still-20261119T113312/judges/carbon/items/D/timeline.json
08-audit/judge-runs/calibration-still-20261119T113312/judges/carbon/items/E/frames/001.png
08-audit/judge-runs/calibration-still-20261119T113312/judges/carbon/items/E/timeline.json
08-audit/judge-runs/calibration-still-20261119T113312/judges/carbon/items/F/frames/001.png
08-audit/judge-runs/calibration-still-20261119T113312/judges/carbon/items/F/timeline.json
08-audit/judge-runs/calibration-still-20261119T113312/judges/grok/brief.md
08-audit/judge-runs/calibration-still-20261119T113312/judges/grok/items/A/frames/001.png
08-audit/judge-runs/calibration-still-20261119T113312/judges/grok/items/A/timeline.json
08-audit/judge-runs/calibration-still-20261119T113312/judges/grok/items/B/frames/001.png
08-audit/judge-runs/calibration-still-20261119T113312/judges/grok/items/B/timeline.json
08-audit/judge-runs/calibration-still-20261119T113312/judges/grok/items/C/frames/001.png
08-audit/judge-runs/calibration-still-20261119T113312/judges/grok/items/C/timeline.json
08-audit/judge-runs/calibration-still-20261119T113312/judges/grok/items/D/frames/001.png
08-audit/judge-runs/calibration-still-20261119T113312/judges/grok/items/D/timeline.json
08-audit/judge-runs/calibration-still-20261119T113312/judges/grok/items/E/frames/001.png
08-audit/judge-runs/calibration-still-20261119T113312/judges/grok/items/E/timeline.json
08-audit/judge-runs/calibration-still-20261119T113312/judges/grok/items/F/frames/001.png
08-audit/judge-runs/calibration-still-20261119T113312/judges/grok/items/F/timeline.json
08-audit/judge-runs/calibration-still-20261119T113312/judges/opus/brief.md
08-audit/judge-runs/calibration-still-20261119T113312/judges/opus/items/A/frames/001.png
08-audit/judge-runs/calibration-still-20261119T113312/judges/opus/items/A/timeline.json
08-audit/judge-runs/calibration-still-20261119T113312/judges/opus/items/B/frames/001.png
08-audit/judge-runs/calibration-still-20261119T113312/judges/opus/items/B/timeline.json
08-audit/judge-runs/calibration-still-20261119T113312/judges/opus/items/C/frames/001.png
08-audit/judge-runs/calibration-still-20261119T113312/judges/opus/items/C/timeline.json
08-audit/judge-runs/calibration-still-20261119T113312/judges/opus/items/D/frames/001.png
08-audit/judge-runs/calibration-still-20261119T113312/judges/opus/items/D/timeline.json
08-audit/judge-runs/calibration-still-20261119T113312/judges/opus/items/E/frames/001.png
08-audit/judge-runs/calibration-still-20261119T113312/judges/opus/items/E/timeline.json
08-audit/judge-runs/calibration-still-20261119T113312/judges/opus/items/F/frames/001.png
08-audit/judge-runs/calibration-still-20261119T113312/judges/opus/items/F/timeline.json
08-audit/judge-runs/calibration-still-20261119T113312/judges/sol/brief.md
08-audit/judge-runs/calibration-still-20261119T113312/judges/sol/items/A/frames/001.png
08-audit/judge-runs/calibration-still-20261119T113312/judges/sol/items/A/timeline.json
08-audit/judge-runs/calibration-still-20261119T113312/judges/sol/items/B/frames/001.png
08-audit/judge-runs/calibration-still-20261119T113312/judges/sol/items/B/timeline.json
08-audit/judge-runs/calibration-still-20261119T113312/judges/sol/items/C/frames/001.png
08-audit/judge-runs/calibration-still-20261119T113312/judges/sol/items/C/timeline.json
08-audit/judge-runs/calibration-still-20261119T113312/judges/sol/items/D/frames/001.png
08-audit/judge-runs/calibration-still-20261119T113312/judges/sol/items/D/timeline.json
08-audit/judge-runs/calibration-still-20261119T113312/judges/sol/items/E/frames/001.png
08-audit/judge-runs/calibration-still-20261119T113312/judges/sol/items/E/timeline.json
08-audit/judge-runs/calibration-still-20261119T113312/judges/sol/items/F/frames/001.png
08-audit/judge-runs/calibration-still-20261119T113312/judges/sol/items/F/timeline.json
08-audit/judge-runs/calibration-still-20261119T113312/ledger.jsonl
08-audit/judge-runs/calibration-still-20261119T113312/pack.json
08-audit/judge-runs/calibration-still-20261119T113312/sealed/key.enc.json
08-audit/judge-runs/calibration-still-20261119T113312/sealed/key.opened.json
08-audit/judge-runs/calibration-still-20261119T114445/.ledger.lock
08-audit/judge-runs/calibration-still-20261119T114445/ballots/carbon.json
08-audit/judge-runs/calibration-still-20261119T114445/ballots/grok.json
08-audit/judge-runs/calibration-still-20261119T114445/ballots/opus.json
08-audit/judge-runs/calibration-still-20261119T114445/ballots/sol.json
08-audit/judge-runs/calibration-still-20261119T114445/calibration-result.json
08-audit/judge-runs/calibration-still-20261119T114445/judges/carbon/brief.md
08-audit/judge-runs/calibration-still-20261119T114445/judges/carbon/items/A/frames/001.png
08-audit/judge-runs/calibration-still-20261119T114445/judges/carbon/items/A/timeline.json
08-audit/judge-runs/calibration-still-20261119T114445/judges/carbon/items/B/frames/001.png
08-audit/judge-runs/calibration-still-20261119T114445/judges/carbon/items/B/timeline.json
08-audit/judge-runs/calibration-still-20261119T114445/judges/carbon/items/C/frames/001.png
08-audit/judge-runs/calibration-still-20261119T114445/judges/carbon/items/C/timeline.json
08-audit/judge-runs/calibration-still-20261119T114445/judges/carbon/items/D/frames/001.png
08-audit/judge-runs/calibration-still-20261119T114445/judges/carbon/items/D/timeline.json
08-audit/judge-runs/calibration-still-20261119T114445/judges/carbon/items/E/frames/001.png
08-audit/judge-runs/calibration-still-20261119T114445/judges/carbon/items/E/timeline.json
08-audit/judge-runs/calibration-still-20261119T114445/judges/carbon/items/F/frames/001.png
08-audit/judge-runs/calibration-still-20261119T114445/judges/carbon/items/F/timeline.json
08-audit/judge-runs/calibration-still-20261119T114445/judges/grok/brief.md
08-audit/judge-runs/calibration-still-20261119T114445/judges/grok/items/A/frames/001.png
08-audit/judge-runs/calibration-still-20261119T114445/judges/grok/items/A/timeline.json
08-audit/judge-runs/calibration-still-20261119T114445/judges/grok/items/B/frames/001.png
08-audit/judge-runs/calibration-still-20261119T114445/judges/grok/items/B/timeline.json
08-audit/judge-runs/calibration-still-20261119T114445/judges/grok/items/C/frames/001.png
08-audit/judge-runs/calibration-still-20261119T114445/judges/grok/items/C/timeline.json
08-audit/judge-runs/calibration-still-20261119T114445/judges/grok/items/D/frames/001.png
08-audit/judge-runs/calibration-still-20261119T114445/judges/grok/items/D/timeline.json
08-audit/judge-runs/calibration-still-20261119T114445/judges/grok/items/E/frames/001.png
08-audit/judge-runs/calibration-still-20261119T114445/judges/grok/items/E/timeline.json
08-audit/judge-runs/calibration-still-20261119T114445/judges/grok/items/F/frames/001.png
08-audit/judge-runs/calibration-still-20261119T114445/judges/grok/items/F/timeline.json
08-audit/judge-runs/calibration-still-20261119T114445/judges/opus/brief.md
08-audit/judge-runs/calibration-still-20261119T114445/judges/opus/items/A/frames/001.png
08-audit/judge-runs/calibration-still-20261119T114445/judges/opus/items/A/timeline.json
08-audit/judge-runs/calibration-still-20261119T114445/judges/opus/items/B/frames/001.png
08-audit/judge-runs/calibration-still-20261119T114445/judges/opus/items/B/timeline.json
08-audit/judge-runs/calibration-still-20261119T114445/judges/opus/items/C/frames/001.png
08-audit/judge-runs/calibration-still-20261119T114445/judges/opus/items/C/timeline.json
08-audit/judge-runs/calibration-still-20261119T114445/judges/opus/items/D/frames/001.png
08-audit/judge-runs/calibration-still-20261119T114445/judges/opus/items/D/timeline.json
08-audit/judge-runs/calibration-still-20261119T114445/judges/opus/items/E/frames/001.png
08-audit/judge-runs/calibration-still-20261119T114445/judges/opus/items/E/timeline.json
08-audit/judge-runs/calibration-still-20261119T114445/judges/opus/items/F/frames/001.png
08-audit/judge-runs/calibration-still-20261119T114445/judges/opus/items/F/timeline.json
08-audit/judge-runs/calibration-still-20261119T114445/judges/sol/brief.md
08-audit/judge-runs/calibration-still-20261119T114445/judges/sol/items/A/frames/001.png
08-audit/judge-runs/calibration-still-20261119T114445/judges/sol/items/A/timeline.json
08-audit/judge-runs/calibration-still-20261119T114445/judges/sol/items/B/frames/001.png
08-audit/judge-runs/calibration-still-20261119T114445/judges/sol/items/B/timeline.json
08-audit/judge-runs/calibration-still-20261119T114445/judges/sol/items/C/frames/001.png
08-audit/judge-runs/calibration-still-20261119T114445/judges/sol/items/C/timeline.json
08-audit/judge-runs/calibration-still-20261119T114445/judges/sol/items/D/frames/001.png
08-audit/judge-runs/calibration-still-20261119T114445/judges/sol/items/D/timeline.json
08-audit/judge-runs/calibration-still-20261119T114445/judges/sol/items/E/frames/001.png
08-audit/judge-runs/calibration-still-20261119T114445/judges/sol/items/E/timeline.json
08-audit/judge-runs/calibration-still-20261119T114445/judges/sol/items/F/frames/001.png
08-audit/judge-runs/calibration-still-20261119T114445/judges/sol/items/F/timeline.json
08-audit/judge-runs/calibration-still-20261119T114445/ledger.jsonl
08-audit/judge-runs/calibration-still-20261119T114445/pack.json
08-audit/judge-runs/calibration-still-20261119T114445/sealed/key.enc.json
08-audit/judge-runs/calibration-still-20261119T114445/sealed/key.opened.json
08-audit/judge-runs/calibration-still-20261119T124550-1/.ledger.lock
08-audit/judge-runs/calibration-still-20261119T124550-1/ballots/carbon.json
08-audit/judge-runs/calibration-still-20261119T124550-1/ballots/grok.json
08-audit/judge-runs/calibration-still-20261119T124550-1/ballots/opus.json
08-audit/judge-runs/calibration-still-20261119T124550-1/ballots/sol.json
08-audit/judge-runs/calibration-still-20261119T124550-1/calibration-result.json
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/carbon/brief.md
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/carbon/items/A/frames/001.png
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/carbon/items/A/timeline.json
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/carbon/items/B/frames/001.png
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/carbon/items/B/timeline.json
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/carbon/items/C/frames/001.png
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/carbon/items/C/timeline.json
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/carbon/items/D/frames/001.png
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/carbon/items/D/timeline.json
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/carbon/items/E/frames/001.png
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/carbon/items/E/timeline.json
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/carbon/items/F/frames/001.png
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/carbon/items/F/timeline.json
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/grok/brief.md
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/grok/items/A/frames/001.png
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/grok/items/A/timeline.json
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/grok/items/B/frames/001.png
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/grok/items/B/timeline.json
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/grok/items/C/frames/001.png
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/grok/items/C/timeline.json
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/grok/items/D/frames/001.png
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/grok/items/D/timeline.json
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/grok/items/E/frames/001.png
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/grok/items/E/timeline.json
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/grok/items/F/frames/001.png
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/grok/items/F/timeline.json
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/opus/brief.md
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/opus/items/A/frames/001.png
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/opus/items/A/timeline.json
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/opus/items/B/frames/001.png
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/opus/items/B/timeline.json
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/opus/items/C/frames/001.png
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/opus/items/C/timeline.json
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/opus/items/D/frames/001.png
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/opus/items/D/timeline.json
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/opus/items/E/frames/001.png
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/opus/items/E/timeline.json
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/opus/items/F/frames/001.png
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/opus/items/F/timeline.json
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/sol/brief.md
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/sol/items/A/frames/001.png
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/sol/items/A/timeline.json
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/sol/items/B/frames/001.png
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/sol/items/B/timeline.json
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/sol/items/C/frames/001.png
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/sol/items/C/timeline.json
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/sol/items/D/frames/001.png
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/sol/items/D/timeline.json
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/sol/items/E/frames/001.png
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/sol/items/E/timeline.json
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/sol/items/F/frames/001.png
08-audit/judge-runs/calibration-still-20261119T124550-1/judges/sol/items/F/timeline.json
08-audit/judge-runs/calibration-still-20261119T124550-1/ledger.jsonl
08-audit/judge-runs/calibration-still-20261119T124550-1/pack.json
08-audit/judge-runs/calibration-still-20261119T124550-1/sealed/key.enc.json
08-audit/judge-runs/calibration-still-20261119T124550-1/sealed/key.opened.json
08-audit/judge-runs/calibration-still-20261119T125329-2/.ledger.lock
08-audit/judge-runs/calibration-still-20261119T125329-2/ballots/carbon.json
08-audit/judge-runs/calibration-still-20261119T125329-2/ballots/grok.json
08-audit/judge-runs/calibration-still-20261119T125329-2/ballots/opus.json
08-audit/judge-runs/calibration-still-20261119T125329-2/calibration-result.json
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/carbon/brief.md
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/carbon/items/A/frames/001.png
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/carbon/items/A/timeline.json
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/carbon/items/B/frames/001.png
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/carbon/items/B/timeline.json
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/carbon/items/C/frames/001.png
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/carbon/items/C/timeline.json
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/carbon/items/D/frames/001.png
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/carbon/items/D/timeline.json
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/carbon/items/E/frames/001.png
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/carbon/items/E/timeline.json
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/carbon/items/F/frames/001.png
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/carbon/items/F/timeline.json
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/grok/brief.md
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/grok/items/A/frames/001.png
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/grok/items/A/timeline.json
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/grok/items/B/frames/001.png
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/grok/items/B/timeline.json
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/grok/items/C/frames/001.png
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/grok/items/C/timeline.json
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/grok/items/D/frames/001.png
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/grok/items/D/timeline.json
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/grok/items/E/frames/001.png
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/grok/items/E/timeline.json
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/grok/items/F/frames/001.png
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/grok/items/F/timeline.json
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/opus/brief.md
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/opus/items/A/frames/001.png
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/opus/items/A/timeline.json
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/opus/items/B/frames/001.png
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/opus/items/B/timeline.json
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/opus/items/C/frames/001.png
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/opus/items/C/timeline.json
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/opus/items/D/frames/001.png
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/opus/items/D/timeline.json
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/opus/items/E/frames/001.png
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/opus/items/E/timeline.json
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/opus/items/F/frames/001.png
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/opus/items/F/timeline.json
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/sol/brief.md
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/sol/items/A/frames/001.png
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/sol/items/A/timeline.json
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/sol/items/B/frames/001.png
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/sol/items/B/timeline.json
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/sol/items/C/frames/001.png
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/sol/items/C/timeline.json
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/sol/items/D/frames/001.png
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/sol/items/D/timeline.json
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/sol/items/E/frames/001.png
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/sol/items/E/timeline.json
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/sol/items/F/frames/001.png
08-audit/judge-runs/calibration-still-20261119T125329-2/judges/sol/items/F/timeline.json
08-audit/judge-runs/calibration-still-20261119T125329-2/ledger.jsonl
08-audit/judge-runs/calibration-still-20261119T125329-2/pack.json
08-audit/judge-runs/calibration-still-20261119T125329-2/sealed/key.enc.json
08-audit/judge-runs/calibration-still-20261119T125329-2/sealed/key.opened.json
08-audit/judge-runs/calibration-still-20261119T130328-3/.ledger.lock
08-audit/judge-runs/calibration-still-20261119T130328-3/ballots/carbon.json
08-audit/judge-runs/calibration-still-20261119T130328-3/ballots/grok.json
08-audit/judge-runs/calibration-still-20261119T130328-3/ballots/opus.json
08-audit/judge-runs/calibration-still-20261119T130328-3/ballots/sol.json
08-audit/judge-runs/calibration-still-20261119T130328-3/calibration-result.json
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/carbon/brief.md
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/carbon/items/A/frames/001.png
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/carbon/items/A/timeline.json
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/carbon/items/B/frames/001.png
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/carbon/items/B/timeline.json
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/carbon/items/C/frames/001.png
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/carbon/items/C/timeline.json
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/carbon/items/D/frames/001.png
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/carbon/items/D/timeline.json
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/carbon/items/E/frames/001.png
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/carbon/items/E/timeline.json
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/carbon/items/F/frames/001.png
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/carbon/items/F/timeline.json
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/grok/brief.md
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/grok/items/A/frames/001.png
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/grok/items/A/timeline.json
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/grok/items/B/frames/001.png
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/grok/items/B/timeline.json
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/grok/items/C/frames/001.png
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/grok/items/C/timeline.json
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/grok/items/D/frames/001.png
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/grok/items/D/timeline.json
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/grok/items/E/frames/001.png
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/grok/items/E/timeline.json
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/grok/items/F/frames/001.png
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/grok/items/F/timeline.json
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/opus/brief.md
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/opus/items/A/frames/001.png
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/opus/items/A/timeline.json
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/opus/items/B/frames/001.png
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/opus/items/B/timeline.json
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/opus/items/C/frames/001.png
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/opus/items/C/timeline.json
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/opus/items/D/frames/001.png
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/opus/items/D/timeline.json
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/opus/items/E/frames/001.png
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/opus/items/E/timeline.json
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/opus/items/F/frames/001.png
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/opus/items/F/timeline.json
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/sol/brief.md
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/sol/items/A/frames/001.png
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/sol/items/A/timeline.json
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/sol/items/B/frames/001.png
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/sol/items/B/timeline.json
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/sol/items/C/frames/001.png
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/sol/items/C/timeline.json
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/sol/items/D/frames/001.png
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/sol/items/D/timeline.json
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/sol/items/E/frames/001.png
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/sol/items/E/timeline.json
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/sol/items/F/frames/001.png
08-audit/judge-runs/calibration-still-20261119T130328-3/judges/sol/items/F/timeline.json
08-audit/judge-runs/calibration-still-20261119T130328-3/ledger.jsonl
08-audit/judge-runs/calibration-still-20261119T130328-3/pack.json
08-audit/judge-runs/calibration-still-20261119T130328-3/sealed/key.enc.json
08-audit/judge-runs/calibration-still-20261119T130328-3/sealed/key.opened.json
08-audit/judge-runs/calibration-video-20261119T113312/ballots/carbon.json
08-audit/judge-runs/calibration-video-20261119T113312/ballots/grok.json
08-audit/judge-runs/calibration-video-20261119T113312/ballots/opus.json
08-audit/judge-runs/calibration-video-20261119T113312/ballots/sol.json
08-audit/judge-runs/calibration-video-20261119T113312/calibration-result.json
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/brief.md
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/A/frames/001.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/A/frames/002.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/A/frames/003.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/A/frames/004.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/A/frames/005.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/A/frames/006.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/A/frames/007.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/A/timeline.json
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/A/transcript.txt
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/B/frames/001.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/B/frames/002.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/B/frames/003.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/B/frames/004.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/B/frames/005.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/B/frames/006.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/B/frames/007.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/B/timeline.json
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/B/transcript.txt
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/C/frames/001.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/C/frames/002.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/C/frames/003.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/C/frames/004.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/C/frames/005.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/C/frames/006.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/C/frames/007.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/C/timeline.json
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/C/transcript.txt
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/D/frames/001.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/D/frames/002.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/D/frames/003.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/D/frames/004.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/D/frames/005.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/D/frames/006.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/D/frames/007.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/D/timeline.json
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/D/transcript.txt
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/E/frames/001.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/E/frames/002.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/E/frames/003.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/E/frames/004.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/E/frames/005.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/E/frames/006.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/E/frames/007.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/E/timeline.json
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/E/transcript.txt
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/F/frames/001.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/F/frames/002.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/F/frames/003.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/F/frames/004.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/F/frames/005.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/F/frames/006.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/F/frames/007.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/F/timeline.json
08-audit/judge-runs/calibration-video-20261119T113312/judges/carbon/items/F/transcript.txt
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/brief.md
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/A/frames/001.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/A/frames/002.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/A/frames/003.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/A/frames/004.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/A/frames/005.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/A/frames/006.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/A/frames/007.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/A/timeline.json
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/A/transcript.txt
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/B/frames/001.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/B/frames/002.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/B/frames/003.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/B/frames/004.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/B/frames/005.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/B/frames/006.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/B/frames/007.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/B/timeline.json
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/B/transcript.txt
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/C/frames/001.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/C/frames/002.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/C/frames/003.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/C/frames/004.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/C/frames/005.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/C/frames/006.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/C/frames/007.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/C/timeline.json
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/C/transcript.txt
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/D/frames/001.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/D/frames/002.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/D/frames/003.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/D/frames/004.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/D/frames/005.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/D/frames/006.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/D/frames/007.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/D/timeline.json
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/D/transcript.txt
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/E/frames/001.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/E/frames/002.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/E/frames/003.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/E/frames/004.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/E/frames/005.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/E/frames/006.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/E/frames/007.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/E/timeline.json
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/E/transcript.txt
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/F/frames/001.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/F/frames/002.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/F/frames/003.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/F/frames/004.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/F/frames/005.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/F/frames/006.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/F/frames/007.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/F/timeline.json
08-audit/judge-runs/calibration-video-20261119T113312/judges/grok/items/F/transcript.txt
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/brief.md
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/A/frames/001.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/A/frames/002.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/A/frames/003.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/A/frames/004.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/A/frames/005.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/A/frames/006.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/A/frames/007.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/A/timeline.json
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/A/transcript.txt
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/B/frames/001.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/B/frames/002.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/B/frames/003.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/B/frames/004.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/B/frames/005.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/B/frames/006.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/B/frames/007.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/B/timeline.json
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/B/transcript.txt
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/C/frames/001.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/C/frames/002.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/C/frames/003.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/C/frames/004.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/C/frames/005.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/C/frames/006.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/C/frames/007.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/C/timeline.json
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/C/transcript.txt
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/D/frames/001.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/D/frames/002.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/D/frames/003.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/D/frames/004.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/D/frames/005.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/D/frames/006.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/D/frames/007.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/D/timeline.json
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/D/transcript.txt
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/E/frames/001.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/E/frames/002.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/E/frames/003.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/E/frames/004.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/E/frames/005.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/E/frames/006.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/E/frames/007.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/E/timeline.json
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/E/transcript.txt
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/F/frames/001.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/F/frames/002.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/F/frames/003.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/F/frames/004.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/F/frames/005.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/F/frames/006.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/F/frames/007.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/F/timeline.json
08-audit/judge-runs/calibration-video-20261119T113312/judges/opus/items/F/transcript.txt
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/brief.md
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/A/frames/001.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/A/frames/002.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/A/frames/003.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/A/frames/004.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/A/frames/005.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/A/frames/006.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/A/frames/007.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/A/timeline.json
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/A/transcript.txt
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/B/frames/001.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/B/frames/002.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/B/frames/003.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/B/frames/004.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/B/frames/005.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/B/frames/006.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/B/frames/007.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/B/timeline.json
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/B/transcript.txt
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/C/frames/001.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/C/frames/002.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/C/frames/003.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/C/frames/004.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/C/frames/005.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/C/frames/006.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/C/frames/007.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/C/timeline.json
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/C/transcript.txt
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/D/frames/001.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/D/frames/002.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/D/frames/003.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/D/frames/004.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/D/frames/005.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/D/frames/006.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/D/frames/007.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/D/timeline.json
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/D/transcript.txt
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/E/frames/001.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/E/frames/002.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/E/frames/003.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/E/frames/004.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/E/frames/005.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/E/frames/006.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/E/frames/007.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/E/timeline.json
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/E/transcript.txt
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/F/frames/001.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/F/frames/002.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/F/frames/003.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/F/frames/004.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/F/frames/005.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/F/frames/006.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/F/frames/007.png
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/F/timeline.json
08-audit/judge-runs/calibration-video-20261119T113312/judges/sol/items/F/transcript.txt
08-audit/judge-runs/calibration-video-20261119T113312/ledger.jsonl
08-audit/judge-runs/calibration-video-20261119T113312/pack.json
08-audit/judge-runs/calibration-video-20261119T113312/sealed/key.enc.json
08-audit/judge-runs/calibration-video-20261119T113312/sealed/key.opened.json
08-audit/judge-runs/calibration-video-20261119T114445/.ledger.lock
08-audit/judge-runs/calibration-video-20261119T114445/ballots/carbon.json
08-audit/judge-runs/calibration-video-20261119T114445/ballots/grok.json
08-audit/judge-runs/calibration-video-20261119T114445/ballots/opus.json
08-audit/judge-runs/calibration-video-20261119T114445/ballots/sol.json
08-audit/judge-runs/calibration-video-20261119T114445/calibration-result.json
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/brief.md
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/A/frames/001.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/A/frames/002.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/A/frames/003.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/A/frames/004.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/A/frames/005.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/A/frames/006.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/A/frames/007.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/A/timeline.json
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/A/transcript.txt
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/B/frames/001.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/B/frames/002.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/B/frames/003.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/B/frames/004.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/B/frames/005.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/B/frames/006.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/B/frames/007.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/B/timeline.json
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/B/transcript.txt
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/C/frames/001.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/C/frames/002.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/C/frames/003.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/C/frames/004.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/C/frames/005.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/C/frames/006.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/C/frames/007.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/C/timeline.json
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/C/transcript.txt
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/D/frames/001.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/D/frames/002.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/D/frames/003.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/D/frames/004.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/D/frames/005.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/D/frames/006.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/D/frames/007.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/D/timeline.json
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/D/transcript.txt
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/E/frames/001.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/E/frames/002.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/E/frames/003.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/E/frames/004.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/E/frames/005.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/E/frames/006.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/E/frames/007.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/E/timeline.json
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/E/transcript.txt
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/F/frames/001.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/F/frames/002.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/F/frames/003.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/F/frames/004.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/F/frames/005.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/F/frames/006.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/F/frames/007.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/F/timeline.json
08-audit/judge-runs/calibration-video-20261119T114445/judges/carbon/items/F/transcript.txt
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/brief.md
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/A/frames/001.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/A/frames/002.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/A/frames/003.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/A/frames/004.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/A/frames/005.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/A/frames/006.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/A/frames/007.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/A/timeline.json
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/A/transcript.txt
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/B/frames/001.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/B/frames/002.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/B/frames/003.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/B/frames/004.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/B/frames/005.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/B/frames/006.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/B/frames/007.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/B/timeline.json
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/B/transcript.txt
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/C/frames/001.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/C/frames/002.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/C/frames/003.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/C/frames/004.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/C/frames/005.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/C/frames/006.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/C/frames/007.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/C/timeline.json
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/C/transcript.txt
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/D/frames/001.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/D/frames/002.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/D/frames/003.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/D/frames/004.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/D/frames/005.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/D/frames/006.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/D/frames/007.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/D/timeline.json
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/D/transcript.txt
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/E/frames/001.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/E/frames/002.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/E/frames/003.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/E/frames/004.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/E/frames/005.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/E/frames/006.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/E/frames/007.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/E/timeline.json
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/E/transcript.txt
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/F/frames/001.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/F/frames/002.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/F/frames/003.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/F/frames/004.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/F/frames/005.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/F/frames/006.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/F/frames/007.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/F/timeline.json
08-audit/judge-runs/calibration-video-20261119T114445/judges/grok/items/F/transcript.txt
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/brief.md
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/A/frames/001.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/A/frames/002.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/A/frames/003.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/A/frames/004.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/A/frames/005.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/A/frames/006.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/A/frames/007.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/A/timeline.json
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/A/transcript.txt
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/B/frames/001.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/B/frames/002.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/B/frames/003.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/B/frames/004.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/B/frames/005.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/B/frames/006.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/B/frames/007.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/B/timeline.json
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/B/transcript.txt
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/C/frames/001.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/C/frames/002.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/C/frames/003.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/C/frames/004.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/C/frames/005.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/C/frames/006.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/C/frames/007.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/C/timeline.json
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/C/transcript.txt
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/D/frames/001.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/D/frames/002.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/D/frames/003.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/D/frames/004.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/D/frames/005.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/D/frames/006.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/D/frames/007.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/D/timeline.json
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/D/transcript.txt
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/E/frames/001.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/E/frames/002.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/E/frames/003.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/E/frames/004.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/E/frames/005.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/E/frames/006.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/E/frames/007.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/E/timeline.json
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/E/transcript.txt
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/F/frames/001.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/F/frames/002.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/F/frames/003.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/F/frames/004.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/F/frames/005.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/F/frames/006.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/F/frames/007.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/F/timeline.json
08-audit/judge-runs/calibration-video-20261119T114445/judges/opus/items/F/transcript.txt
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/brief.md
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/A/frames/001.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/A/frames/002.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/A/frames/003.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/A/frames/004.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/A/frames/005.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/A/frames/006.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/A/frames/007.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/A/timeline.json
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/A/transcript.txt
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/B/frames/001.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/B/frames/002.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/B/frames/003.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/B/frames/004.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/B/frames/005.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/B/frames/006.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/B/frames/007.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/B/timeline.json
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/B/transcript.txt
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/C/frames/001.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/C/frames/002.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/C/frames/003.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/C/frames/004.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/C/frames/005.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/C/frames/006.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/C/frames/007.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/C/timeline.json
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/C/transcript.txt
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/D/frames/001.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/D/frames/002.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/D/frames/003.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/D/frames/004.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/D/frames/005.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/D/frames/006.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/D/frames/007.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/D/timeline.json
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/D/transcript.txt
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/E/frames/001.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/E/frames/002.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/E/frames/003.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/E/frames/004.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/E/frames/005.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/E/frames/006.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/E/frames/007.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/E/timeline.json
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/E/transcript.txt
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/F/frames/001.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/F/frames/002.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/F/frames/003.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/F/frames/004.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/F/frames/005.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/F/frames/006.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/F/frames/007.png
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/F/timeline.json
08-audit/judge-runs/calibration-video-20261119T114445/judges/sol/items/F/transcript.txt
08-audit/judge-runs/calibration-video-20261119T114445/ledger.jsonl
08-audit/judge-runs/calibration-video-20261119T114445/pack.json
08-audit/judge-runs/calibration-video-20261119T114445/sealed/key.enc.json
08-audit/judge-runs/calibration-video-20261119T114445/sealed/key.opened.json
08-audit/judge-runs/calibration-video-20261119T124550-1/.ledger.lock
08-audit/judge-runs/calibration-video-20261119T124550-1/ballots/carbon.json
08-audit/judge-runs/calibration-video-20261119T124550-1/ballots/grok.json
08-audit/judge-runs/calibration-video-20261119T124550-1/ballots/opus.json
08-audit/judge-runs/calibration-video-20261119T124550-1/ballots/sol.json
08-audit/judge-runs/calibration-video-20261119T124550-1/calibration-result.json
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/brief.md
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/A/frames/001.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/A/frames/002.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/A/frames/003.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/A/frames/004.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/A/frames/005.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/A/frames/006.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/A/frames/007.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/A/timeline.json
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/A/transcript.txt
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/B/frames/001.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/B/frames/002.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/B/frames/003.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/B/frames/004.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/B/frames/005.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/B/frames/006.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/B/frames/007.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/B/timeline.json
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/B/transcript.txt
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/C/frames/001.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/C/frames/002.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/C/frames/003.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/C/frames/004.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/C/frames/005.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/C/frames/006.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/C/frames/007.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/C/timeline.json
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/C/transcript.txt
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/D/frames/001.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/D/frames/002.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/D/frames/003.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/D/frames/004.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/D/frames/005.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/D/frames/006.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/D/frames/007.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/D/timeline.json
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/D/transcript.txt
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/E/frames/001.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/E/frames/002.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/E/frames/003.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/E/frames/004.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/E/frames/005.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/E/frames/006.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/E/frames/007.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/E/timeline.json
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/E/transcript.txt
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/F/frames/001.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/F/frames/002.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/F/frames/003.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/F/frames/004.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/F/frames/005.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/F/frames/006.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/F/frames/007.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/F/timeline.json
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/carbon/items/F/transcript.txt
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/brief.md
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/A/frames/001.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/A/frames/002.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/A/frames/003.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/A/frames/004.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/A/frames/005.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/A/frames/006.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/A/frames/007.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/A/timeline.json
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/A/transcript.txt
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/B/frames/001.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/B/frames/002.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/B/frames/003.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/B/frames/004.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/B/frames/005.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/B/frames/006.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/B/frames/007.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/B/timeline.json
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/B/transcript.txt
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/C/frames/001.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/C/frames/002.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/C/frames/003.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/C/frames/004.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/C/frames/005.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/C/frames/006.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/C/frames/007.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/C/timeline.json
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/C/transcript.txt
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/D/frames/001.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/D/frames/002.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/D/frames/003.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/D/frames/004.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/D/frames/005.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/D/frames/006.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/D/frames/007.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/D/timeline.json
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/D/transcript.txt
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/E/frames/001.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/E/frames/002.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/E/frames/003.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/E/frames/004.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/E/frames/005.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/E/frames/006.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/E/frames/007.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/E/timeline.json
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/E/transcript.txt
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/F/frames/001.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/F/frames/002.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/F/frames/003.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/F/frames/004.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/F/frames/005.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/F/frames/006.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/F/frames/007.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/F/timeline.json
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/grok/items/F/transcript.txt
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/brief.md
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/A/frames/001.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/A/frames/002.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/A/frames/003.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/A/frames/004.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/A/frames/005.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/A/frames/006.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/A/frames/007.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/A/timeline.json
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/A/transcript.txt
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/B/frames/001.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/B/frames/002.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/B/frames/003.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/B/frames/004.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/B/frames/005.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/B/frames/006.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/B/frames/007.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/B/timeline.json
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/B/transcript.txt
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/C/frames/001.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/C/frames/002.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/C/frames/003.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/C/frames/004.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/C/frames/005.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/C/frames/006.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/C/frames/007.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/C/timeline.json
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/C/transcript.txt
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/D/frames/001.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/D/frames/002.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/D/frames/003.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/D/frames/004.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/D/frames/005.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/D/frames/006.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/D/frames/007.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/D/timeline.json
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/D/transcript.txt
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/E/frames/001.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/E/frames/002.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/E/frames/003.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/E/frames/004.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/E/frames/005.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/E/frames/006.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/E/frames/007.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/E/timeline.json
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/E/transcript.txt
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/F/frames/001.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/F/frames/002.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/F/frames/003.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/F/frames/004.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/F/frames/005.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/F/frames/006.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/F/frames/007.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/F/timeline.json
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/opus/items/F/transcript.txt
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/brief.md
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/A/frames/001.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/A/frames/002.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/A/frames/003.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/A/frames/004.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/A/frames/005.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/A/frames/006.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/A/frames/007.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/A/timeline.json
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/A/transcript.txt
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/B/frames/001.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/B/frames/002.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/B/frames/003.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/B/frames/004.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/B/frames/005.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/B/frames/006.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/B/frames/007.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/B/timeline.json
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/B/transcript.txt
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/C/frames/001.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/C/frames/002.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/C/frames/003.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/C/frames/004.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/C/frames/005.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/C/frames/006.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/C/frames/007.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/C/timeline.json
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/C/transcript.txt
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/D/frames/001.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/D/frames/002.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/D/frames/003.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/D/frames/004.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/D/frames/005.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/D/frames/006.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/D/frames/007.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/D/timeline.json
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/D/transcript.txt
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/E/frames/001.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/E/frames/002.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/E/frames/003.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/E/frames/004.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/E/frames/005.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/E/frames/006.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/E/frames/007.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/E/timeline.json
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/E/transcript.txt
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/F/frames/001.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/F/frames/002.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/F/frames/003.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/F/frames/004.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/F/frames/005.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/F/frames/006.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/F/frames/007.png
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/F/timeline.json
08-audit/judge-runs/calibration-video-20261119T124550-1/judges/sol/items/F/transcript.txt
08-audit/judge-runs/calibration-video-20261119T124550-1/ledger.jsonl
08-audit/judge-runs/calibration-video-20261119T124550-1/pack.json
08-audit/judge-runs/calibration-video-20261119T124550-1/sealed/key.enc.json
08-audit/judge-runs/calibration-video-20261119T124550-1/sealed/key.opened.json
08-audit/judge-runs/calibration-video-20261119T125428-2/.ledger.lock
08-audit/judge-runs/calibration-video-20261119T125428-2/ballots/carbon.json
08-audit/judge-runs/calibration-video-20261119T125428-2/ballots/grok.json
08-audit/judge-runs/calibration-video-20261119T125428-2/ballots/opus.json
08-audit/judge-runs/calibration-video-20261119T125428-2/ballots/sol.json
08-audit/judge-runs/calibration-video-20261119T125428-2/calibration-result.json
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/brief.md
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/A/frames/001.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/A/frames/002.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/A/frames/003.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/A/frames/004.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/A/frames/005.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/A/frames/006.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/A/frames/007.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/A/timeline.json
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/A/transcript.txt
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/B/frames/001.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/B/frames/002.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/B/frames/003.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/B/frames/004.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/B/frames/005.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/B/frames/006.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/B/frames/007.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/B/timeline.json
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/B/transcript.txt
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/C/frames/001.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/C/frames/002.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/C/frames/003.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/C/frames/004.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/C/frames/005.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/C/frames/006.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/C/frames/007.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/C/timeline.json
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/C/transcript.txt
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/D/frames/001.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/D/frames/002.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/D/frames/003.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/D/frames/004.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/D/frames/005.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/D/frames/006.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/D/frames/007.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/D/timeline.json
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/D/transcript.txt
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/E/frames/001.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/E/frames/002.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/E/frames/003.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/E/frames/004.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/E/frames/005.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/E/frames/006.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/E/frames/007.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/E/timeline.json
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/E/transcript.txt
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/F/frames/001.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/F/frames/002.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/F/frames/003.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/F/frames/004.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/F/frames/005.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/F/frames/006.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/F/frames/007.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/F/timeline.json
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/carbon/items/F/transcript.txt
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/brief.md
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/A/frames/001.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/A/frames/002.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/A/frames/003.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/A/frames/004.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/A/frames/005.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/A/frames/006.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/A/frames/007.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/A/timeline.json
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/A/transcript.txt
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/B/frames/001.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/B/frames/002.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/B/frames/003.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/B/frames/004.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/B/frames/005.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/B/frames/006.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/B/frames/007.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/B/timeline.json
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/B/transcript.txt
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/C/frames/001.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/C/frames/002.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/C/frames/003.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/C/frames/004.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/C/frames/005.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/C/frames/006.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/C/frames/007.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/C/timeline.json
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/C/transcript.txt
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/D/frames/001.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/D/frames/002.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/D/frames/003.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/D/frames/004.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/D/frames/005.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/D/frames/006.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/D/frames/007.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/D/timeline.json
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/D/transcript.txt
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/E/frames/001.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/E/frames/002.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/E/frames/003.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/E/frames/004.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/E/frames/005.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/E/frames/006.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/E/frames/007.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/E/timeline.json
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/E/transcript.txt
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/F/frames/001.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/F/frames/002.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/F/frames/003.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/F/frames/004.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/F/frames/005.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/F/frames/006.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/F/frames/007.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/F/timeline.json
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/grok/items/F/transcript.txt
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/brief.md
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/A/frames/001.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/A/frames/002.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/A/frames/003.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/A/frames/004.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/A/frames/005.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/A/frames/006.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/A/frames/007.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/A/timeline.json
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/A/transcript.txt
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/B/frames/001.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/B/frames/002.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/B/frames/003.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/B/frames/004.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/B/frames/005.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/B/frames/006.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/B/frames/007.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/B/timeline.json
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/B/transcript.txt
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/C/frames/001.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/C/frames/002.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/C/frames/003.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/C/frames/004.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/C/frames/005.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/C/frames/006.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/C/frames/007.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/C/timeline.json
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/C/transcript.txt
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/D/frames/001.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/D/frames/002.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/D/frames/003.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/D/frames/004.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/D/frames/005.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/D/frames/006.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/D/frames/007.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/D/timeline.json
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/D/transcript.txt
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/E/frames/001.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/E/frames/002.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/E/frames/003.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/E/frames/004.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/E/frames/005.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/E/frames/006.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/E/frames/007.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/E/timeline.json
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/E/transcript.txt
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/F/frames/001.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/F/frames/002.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/F/frames/003.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/F/frames/004.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/F/frames/005.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/F/frames/006.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/F/frames/007.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/F/timeline.json
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/opus/items/F/transcript.txt
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/brief.md
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/A/frames/001.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/A/frames/002.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/A/frames/003.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/A/frames/004.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/A/frames/005.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/A/frames/006.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/A/frames/007.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/A/timeline.json
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/A/transcript.txt
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/B/frames/001.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/B/frames/002.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/B/frames/003.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/B/frames/004.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/B/frames/005.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/B/frames/006.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/B/frames/007.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/B/timeline.json
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/B/transcript.txt
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/C/frames/001.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/C/frames/002.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/C/frames/003.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/C/frames/004.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/C/frames/005.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/C/frames/006.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/C/frames/007.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/C/timeline.json
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/C/transcript.txt
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/D/frames/001.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/D/frames/002.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/D/frames/003.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/D/frames/004.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/D/frames/005.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/D/frames/006.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/D/frames/007.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/D/timeline.json
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/D/transcript.txt
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/E/frames/001.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/E/frames/002.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/E/frames/003.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/E/frames/004.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/E/frames/005.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/E/frames/006.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/E/frames/007.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/E/timeline.json
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/E/transcript.txt
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/F/frames/001.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/F/frames/002.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/F/frames/003.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/F/frames/004.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/F/frames/005.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/F/frames/006.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/F/frames/007.png
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/F/timeline.json
08-audit/judge-runs/calibration-video-20261119T125428-2/judges/sol/items/F/transcript.txt
08-audit/judge-runs/calibration-video-20261119T125428-2/ledger.jsonl
08-audit/judge-runs/calibration-video-20261119T125428-2/pack.json
08-audit/judge-runs/calibration-video-20261119T125428-2/sealed/key.enc.json
08-audit/judge-runs/calibration-video-20261119T125428-2/sealed/key.opened.json
08-audit/judge-runs/calibration-video-20261119T130418-3/.ledger.lock
08-audit/judge-runs/calibration-video-20261119T130418-3/ballots/carbon.json
08-audit/judge-runs/calibration-video-20261119T130418-3/ballots/grok.json
08-audit/judge-runs/calibration-video-20261119T130418-3/ballots/opus.json
08-audit/judge-runs/calibration-video-20261119T130418-3/ballots/sol.json
08-audit/judge-runs/calibration-video-20261119T130418-3/calibration-result.json
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/brief.md
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/A/frames/001.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/A/frames/002.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/A/frames/003.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/A/frames/004.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/A/frames/005.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/A/frames/006.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/A/frames/007.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/A/timeline.json
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/A/transcript.txt
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/B/frames/001.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/B/frames/002.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/B/frames/003.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/B/frames/004.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/B/frames/005.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/B/frames/006.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/B/frames/007.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/B/timeline.json
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/B/transcript.txt
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/C/frames/001.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/C/frames/002.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/C/frames/003.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/C/frames/004.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/C/frames/005.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/C/frames/006.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/C/frames/007.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/C/timeline.json
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/C/transcript.txt
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/D/frames/001.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/D/frames/002.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/D/frames/003.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/D/frames/004.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/D/frames/005.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/D/frames/006.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/D/frames/007.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/D/timeline.json
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/D/transcript.txt
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/E/frames/001.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/E/frames/002.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/E/frames/003.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/E/frames/004.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/E/frames/005.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/E/frames/006.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/E/frames/007.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/E/timeline.json
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/E/transcript.txt
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/F/frames/001.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/F/frames/002.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/F/frames/003.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/F/frames/004.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/F/frames/005.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/F/frames/006.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/F/frames/007.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/F/timeline.json
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/F/transcript.txt
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/brief.md
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/A/frames/001.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/A/frames/002.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/A/frames/003.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/A/frames/004.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/A/frames/005.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/A/frames/006.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/A/frames/007.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/A/timeline.json
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/A/transcript.txt
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/B/frames/001.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/B/frames/002.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/B/frames/003.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/B/frames/004.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/B/frames/005.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/B/frames/006.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/B/frames/007.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/B/timeline.json
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/B/transcript.txt
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/C/frames/001.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/C/frames/002.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/C/frames/003.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/C/frames/004.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/C/frames/005.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/C/frames/006.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/C/frames/007.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/C/timeline.json
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/C/transcript.txt
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/D/frames/001.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/D/frames/002.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/D/frames/003.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/D/frames/004.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/D/frames/005.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/D/frames/006.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/D/frames/007.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/D/timeline.json
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/D/transcript.txt
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/E/frames/001.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/E/frames/002.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/E/frames/003.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/E/frames/004.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/E/frames/005.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/E/frames/006.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/E/frames/007.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/E/timeline.json
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/E/transcript.txt
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/F/frames/001.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/F/frames/002.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/F/frames/003.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/F/frames/004.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/F/frames/005.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/F/frames/006.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/F/frames/007.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/F/timeline.json
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/grok/items/F/transcript.txt
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/brief.md
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/A/frames/001.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/A/frames/002.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/A/frames/003.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/A/frames/004.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/A/frames/005.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/A/frames/006.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/A/frames/007.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/A/timeline.json
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/A/transcript.txt
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/B/frames/001.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/B/frames/002.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/B/frames/003.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/B/frames/004.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/B/frames/005.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/B/frames/006.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/B/frames/007.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/B/timeline.json
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/B/transcript.txt
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/C/frames/001.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/C/frames/002.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/C/frames/003.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/C/frames/004.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/C/frames/005.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/C/frames/006.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/C/frames/007.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/C/timeline.json
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/C/transcript.txt
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/D/frames/001.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/D/frames/002.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/D/frames/003.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/D/frames/004.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/D/frames/005.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/D/frames/006.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/D/frames/007.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/D/timeline.json
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/D/transcript.txt
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/E/frames/001.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/E/frames/002.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/E/frames/003.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/E/frames/004.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/E/frames/005.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/E/frames/006.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/E/frames/007.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/E/timeline.json
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/E/transcript.txt
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/F/frames/001.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/F/frames/002.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/F/frames/003.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/F/frames/004.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/F/frames/005.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/F/frames/006.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/F/frames/007.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/F/timeline.json
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/opus/items/F/transcript.txt
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/brief.md
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/A/frames/001.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/A/frames/002.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/A/frames/003.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/A/frames/004.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/A/frames/005.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/A/frames/006.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/A/frames/007.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/A/timeline.json
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/A/transcript.txt
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/B/frames/001.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/B/frames/002.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/B/frames/003.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/B/frames/004.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/B/frames/005.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/B/frames/006.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/B/frames/007.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/B/timeline.json
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/B/transcript.txt
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/C/frames/001.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/C/frames/002.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/C/frames/003.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/C/frames/004.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/C/frames/005.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/C/frames/006.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/C/frames/007.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/C/timeline.json
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/C/transcript.txt
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/D/frames/001.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/D/frames/002.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/D/frames/003.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/D/frames/004.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/D/frames/005.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/D/frames/006.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/D/frames/007.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/D/timeline.json
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/D/transcript.txt
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/E/frames/001.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/E/frames/002.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/E/frames/003.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/E/frames/004.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/E/frames/005.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/E/frames/006.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/E/frames/007.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/E/timeline.json
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/E/transcript.txt
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/F/frames/001.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/F/frames/002.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/F/frames/003.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/F/frames/004.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/F/frames/005.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/F/frames/006.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/F/frames/007.png
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/F/timeline.json
08-audit/judge-runs/calibration-video-20261119T130418-3/judges/sol/items/F/transcript.txt
08-audit/judge-runs/calibration-video-20261119T130418-3/ledger.jsonl
08-audit/judge-runs/calibration-video-20261119T130418-3/pack.json
08-audit/judge-runs/calibration-video-20261119T130418-3/sealed/key.enc.json
08-audit/judge-runs/calibration-video-20261119T130418-3/sealed/key.opened.json
08-audit/judge-runs/dropped.jsonl
08-audit/judge-runs/probe-20261119T111535/decoy.png
08-audit/judge-runs/probe-20261119T111535/final.png
08-audit/judge-runs/probe-20261119T111535/pic.png
08-audit/judge-runs/probe-20261119T111535/probe.json
08-audit/judge-runs/probe-20261119T215500/decoy.png
08-audit/judge-runs/probe-20261119T215500/final.png
08-audit/judge-runs/probe-20261119T215500/pic.png
08-audit/judge-runs/probe-20261119T215500/probe.json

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
/bin/zsh -lc 'wc -l data/spend.jsonl data/_rehearsal/spend.jsonl && cat data/spend.jsonl data/_rehearsal/spend.jsonl && ls 07-outputs/acceptance-01 && cat 02-stack/budget.json' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
       9 data/spend.jsonl
       1 data/_rehearsal/spend.jsonl
      10 total
{"amount": 22.5, "cost_probe": "2026-11-19T11:59:02Z higgsfield generate cost seedance_2_0 (5s 720p 16:9, no audio): 22.5 credits", "created_at": "2026-11-19T12:02:08.081Z", "id": "spn_238634860ee31427ecc4", "idempotency_key": "higgsfield:25e3ae18-61c0-485d-85e1-00c825b1b83d", "job_id": "25e3ae18-61c0-485d-85e1-00c825b1b83d", "model": "seedance_2_0", "package": "P07", "purpose": "B-roll for the Day 1 or product film (inspection beam over graphite, no person, no UI)", "rights_note": "internal record; no third-party material", "source_url": "internal:engine", "unit": "credits", "vendor": "higgsfield"}
{"amount": 0.05, "approved_ref": "~/.claude/billing-lanes.md: DeepSeek standing default for bulk generation (Devin 2026-10-05)", "created_at": "2026-11-19T13:36:47.549Z", "id": "spn_5347a26018a303c89d4a", "idempotency_key": "script-20261119T133442Z-9f1c74:hook-variants-day04:spend", "model": "deepseek-flash", "purpose": "script:hook-variants-day04", "rights_note": "internal record; no third-party material", "run_id": "script-20261119T133442Z-9f1c74", "source_url": "internal:engine", "unit": "usd", "vendor": "deepseek"}
{"amount": 0.05, "approved_ref": "~/.claude/billing-lanes.md: DeepSeek standing default for bulk generation (Devin 2026-10-05)", "created_at": "2026-11-19T13:36:47.558Z", "id": "spn_ed10813546a4806073fa", "idempotency_key": "script-20261119T133442Z-9f1c74:hook-variants-day02:spend", "model": "deepseek-flash", "purpose": "script:hook-variants-day02", "rights_note": "internal record; no third-party material", "run_id": "script-20261119T133442Z-9f1c74", "source_url": "internal:engine", "unit": "usd", "vendor": "deepseek"}
{"amount": 0.05, "approved_ref": "~/.claude/billing-lanes.md: DeepSeek standing default for bulk generation (Devin 2026-10-05)", "created_at": "2026-11-19T13:36:47.568Z", "id": "spn_d588e751ff74e5630ed9", "idempotency_key": "script-20261119T133442Z-9f1c74:hook-variants-day03:spend", "model": "deepseek-flash", "purpose": "script:hook-variants-day03", "rights_note": "internal record; no third-party material", "run_id": "script-20261119T133442Z-9f1c74", "source_url": "internal:engine", "unit": "usd", "vendor": "deepseek"}
{"amount": 0.05, "approved_ref": "~/.claude/billing-lanes.md: DeepSeek standing default for bulk generation (Devin 2026-10-05)", "created_at": "2026-11-19T13:36:47.578Z", "id": "spn_0d014c0b48621c45de12", "idempotency_key": "script-20261119T133442Z-9f1c74:hook-variants-day01:spend", "model": "deepseek-flash", "purpose": "script:hook-variants-day01", "rights_note": "internal record; no third-party material", "run_id": "script-20261119T133442Z-9f1c74", "source_url": "internal:engine", "unit": "usd", "vendor": "deepseek"}
{"amount": 0.05, "approved_ref": "~/.claude/billing-lanes.md: DeepSeek standing default for bulk generation (Devin 2026-10-05)", "created_at": "2026-11-19T13:47:14.274Z", "id": "spn_3c296c710ee7eed746fa", "idempotency_key": "script-20261119T133442Z-9f1c74:hook-variants-day05:spend", "model": "deepseek-flash", "purpose": "script:hook-variants-day05", "rights_note": "internal record; no third-party material", "run_id": "script-20261119T133442Z-9f1c74", "source_url": "internal:engine", "unit": "usd", "vendor": "deepseek"}
{"amount": 0.05, "approved_ref": "~/.claude/billing-lanes.md: DeepSeek standing default for bulk generation (Devin 2026-10-05)", "created_at": "2026-11-19T13:53:04.372Z", "id": "spn_df738bd3af47967163db", "idempotency_key": "script-20261119T133442Z-9f1c74:hook-variants-day06:spend", "model": "deepseek-flash", "purpose": "script:hook-variants-day06", "rights_note": "internal record; no third-party material", "run_id": "script-20261119T133442Z-9f1c74", "source_url": "internal:engine", "unit": "usd", "vendor": "deepseek"}
{"amount": 0.05, "approved_ref": "~/.claude/billing-lanes.md: DeepSeek standing default for bulk generation (Devin 2026-10-05)", "created_at": "2026-11-19T13:53:13.601Z", "id": "spn_7a2685dabaaaa69492cc", "idempotency_key": "script-20261119T133442Z-9f1c74:hook-variants-day07:spend", "model": "deepseek-flash", "purpose": "script:hook-variants-day07", "rights_note": "internal record; no third-party material", "run_id": "script-20261119T133442Z-9f1c74", "source_url": "internal:engine", "unit": "usd", "vendor": "deepseek"}
{"amount": 0.05, "approved_ref": "~/.claude/billing-lanes.md: DeepSeek standing default for bulk generation (Devin 2026-10-05)", "created_at": "2026-11-19T13:53:18.412Z", "id": "spn_39cc11cc558c690fc1f9", "idempotency_key": "script-20261119T133442Z-9f1c74:hook-variants-day08:spend", "model": "deepseek-flash", "purpose": "script:hook-variants-day08", "rights_note": "internal record; no third-party material", "run_id": "script-20261119T133442Z-9f1c74", "source_url": "internal:engine", "unit": "usd", "vendor": "deepseek"}
{"amount": 0.01, "approved_ref": "billing-lanes.md DeepSeek standing default (Devin 2026-10-05)", "created_at": "2026-11-19T13:19:26.621Z", "id": "spn_40e1ec1a975ece2c9c9c", "idempotency_key": "script-20261119T131926Z-0cd3f8:probe:spend", "model": "deepseek-flash", "purpose": "script:probe", "rehearsal": true, "rights_note": "internal record; no third-party material", "run_id": "script-20261119T131926Z-0cd3f8", "source_url": "internal:engine", "unit": "usd", "vendor": "deepseek"}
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
/bin/zsh -lc "cat 07-outputs/acceptance-01/product/v2/reviewer-note.md 07-outputs/acceptance-01/product/v2/diff.md && jq 'keys' 07-outputs/acceptance-01/product/scenes.json 07-outputs/acceptance-01/product/manifest.json && cat 05-brand/safe-zones.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
# Reviewer note for v1 of the product film

Status: written by the build agent for the acceptance run, to exercise the revision path. It is not a person's review.
A real note replaces this file (same format) and `engine product revise --note <file>` rebuilds v2 from it.

Note, as a reviewer would say it: "On the approval scene the line reads like a rule we made up. Say what happens in plain words,
and make the press ring violet like the brand accent instead of blue, so the one action on the screen matches the headline."

## Changes

```json
[
  {"kind": "approve",
   "set": {"headline": "Nothing goes out until a *person approves.*", "ring": "accent"}}
]
```
# v1 to v2: what changed

Only the scenes below changed. Every other scene is the same encoded segment, so its frames are identical (`identity.json` holds the per-scene frame comparison).

Film digests this page describes (sha256, first 16):

- 16x9: v1 `29dfb511712df273`, v2 `b37833c7ee2748dd`
- 1x1: v1 `f1d13dc2fdb9a243`, v2 `4c80463d2ba590fb`
- 9x16: v1 `0a528bac3ed9d5da`, v2 `79e0bfab71fcef21`

## 16x9 / s05-approve
- headline: `Nothing sends until a *person says yes.*` -> `Nothing goes out until a *person approves.*`
- ring: `accent-alt` -> `accent`

16x9: frame-identical scenes (7 of 8): s01-hook, s02-inbox, s03-thread, s04-draft, s06-agents, s07-phone, s08-close

## 1x1 / c03-approve
- headline: `Nothing sends until a *person says yes.*` -> `Nothing goes out until a *person approves.*`
- ring: `accent-alt` -> `accent`

1x1: frame-identical scenes (4 of 5): c01-hook, c02-draft, c04-agents, c05-close

## 9x16 / c03-approve
- headline: `Nothing sends until a *person says yes.*` -> `Nothing goes out until a *person approves.*`
- ring: `accent-alt` -> `accent`

9x16: frame-identical scenes (4 of 5): c01-hook, c02-draft, c04-agents, c05-close
[
  "encode",
  "flags",
  "formats",
  "fps",
  "schema",
  "template",
  "version"
]
[
  "ai_generated",
  "approval_ref",
  "content_digest",
  "created_at",
  "footage",
  "higgsfield",
  "hook_media",
  "inputs",
  "internal_rehearsal",
  "judge",
  "models",
  "outputs",
  "pipeline",
  "prompt_versions",
  "qc",
  "rights",
  "run_id",
  "schema_version",
  "tools",
  "version"
]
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
/bin/zsh -lc "ls 08-audit/acceptance-01/blind && rg --files 08-audit/acceptance-01/blind | rg '(carousel|stills)/["'^/]+/verdict'"' && ls 08-audit/gate-tests" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "cat 07-outputs/acceptance-01/product/claims.md 07-outputs/acceptance-01/product/v2/claims.md 07-outputs/acceptance-01/product/fidelity.md && jq -c 'keys' 07-outputs/acceptance-01/product/{claimcheck,jev}.json && jq -c '[.id,.kind,.type,.decision_id,.actor,.subject,.scope,.as_of,keys]' 08-audit/acceptance-01/decisions.jsonl | head -6" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
aeo
calibration.json
digest
email
script
still
summary.json
video

 succeeded in 0ms:
# Claims: every on-screen line, and what proves it

Read with `05-brand/claims.md`. A person reads this table, checks the proof column against the footage and approves it in the engine's Slack thread. An agent does not approve it.

## Claims and proofs

| id | claim | rests on | behaviours | proof | evidence ok |
|---|---|---|---|---|---|
| C01 | A customer asks; a person decides whether the reply goes to them: approve and queue it, or discard it. | Owner approval gate in the product | B04, B08, B10, B14 | claims.md: 'An agent did X without being asked' is not made; the line says a person decides. | yes |
| C02 | Website requests and replies sit in one thread per customer. | Inbox list shows one conversation per customer | B01, B03 | capture R02, DOM text 'Website requests and your replies, one thread per customer.' | yes |
| C03 | The thread shows the request and the booked showroom visit. | Thread view shows request and booking | B04, B05 | capture R03 | yes |
| C04 | A reply is saved as a draft first; approving queues it for delivery by email. | Draft state, Approve is separate | B07, B08, B09 | capture R04 and the product's e2e spec | yes |
| C05 | Nothing sends until a person says yes: one tap on Approve and queue queues the reply. | Approve and queue action | B08, B09, B10, B11, B12 | capture R05 and the product's e2e spec. Queued is not sent: the film says queued. | yes |
| C06 | Helpers draft; nothing they write reaches a customer until an owner approves it, and an owner approves a reply before it is queued. | Agents page statement and the draft-first reply box | B06, B08, B10, B13, B14 | capture R06, DOM text 'Nothing they write reaches a customer until an owner approves it.' | yes |
| C07 | The same threads show on a phone-width screen. | Responsive layout at 390x844 | B15 | capture R07 | yes |
| C08 | The film is a simplified recreation of a pilot build with an invented business; name and price are not shown yet. | Label and withheld state | none | claims.md rules 3 and 6; the label chip is on every frame | yes |

## Every line of words on screen

| scene | format | where | line | claim ids |
|---|---|---|---|---|
| s01-hook | 16x9 | headline | A customer asks. A person decides. | C01 |
| s01-hook | 16x9 | support | Drawn from real captures of the pilot build. | C01 |
| s02-inbox | 16x9 | headline | Every request, one place. | C02 |
| s02-inbox | 16x9 | support | Website requests and replies sit in one thread per customer. | C02 |
| s03-thread | 16x9 | headline | The request arrives with its context. | C03 |
| s03-thread | 16x9 | support | What the customer asked for, and the showroom visit they already booked. | C03 |
| s04-draft | 16x9 | headline | A reply is written, then it waits. | C04 |
| s04-draft | 16x9 | support | Saved as a draft first. Approving queues it for delivery by email. | C04 |
| s05-approve | 16x9 | headline | Nothing sends until a person says yes. | C05 |
| s05-approve | 16x9 | support | One tap on Approve and queue, and the reply is queued. | C05 |
| s06-agents | 16x9 | headline | Helpers draft. Owners approve. | C06 |
| s06-agents | 16x9 | support | Nothing they write reaches a customer until an owner approves it. | C06 |
| s07-phone | 16x9 | headline | The same inbox, at phone width. | C07 |
| s07-phone | 16x9 | support | The same threads on a phone-width screen. | C07 |
| s08-close | 16x9 | headline | A simplified recreation of the real build. | C08 |
| s08-close | 16x9 | support | Invented business, real captures. The name and the price are not shown yet. | C08 |
| c01-hook | 1x1 | headline | A customer asks. A person decides. | C01 |
| c01-hook | 1x1 | support | Drawn from real captures of the pilot build. | C01 |
| c02-draft | 1x1 | headline | A reply is written, then it waits. | C04 |
| c02-draft | 1x1 | support | Saved as a draft first. | C04 |
| c03-approve | 1x1 | headline | Nothing sends until a person says yes. | C05 |
| c03-approve | 1x1 | support | Approve and queue, and it is queued. | C05 |
| c04-agents | 1x1 | headline | Helpers draft. Owners approve. | C06 |
| c04-agents | 1x1 | support | Owners approve what the helpers write. | C06 |
| c05-close | 1x1 | headline | A simplified recreation. | C08 |
| c05-close | 1x1 | support | Invented business. Name and price not shown yet. | C08 |
| c01-hook | 9x16 | headline | A customer asks. A person decides. | C01 |
| c01-hook | 9x16 | support | Drawn from real captures of the pilot build. | C01 |
| c02-draft | 9x16 | headline | A reply is written, then it waits. | C04 |
| c02-draft | 9x16 | support | Saved as a draft first. | C04 |
| c03-approve | 9x16 | headline | Nothing sends until a person says yes. | C05 |
| c03-approve | 9x16 | support | Approve and queue, and it is queued. | C05 |
| c04-agents | 9x16 | headline | Helpers draft. Owners approve. | C06 |
| c04-agents | 9x16 | support | Owners approve what the helpers write. | C06 |
| c05-close | 9x16 | headline | A simplified recreation. | C08 |
| c05-close | 9x16 | support | Invented business. Name and price not shown yet. | C08 |

Also on screen in every scene: `SIMPLIFIED RECREATION` and `PILOT BUILD / INVENTED BUSINESS`. Inside the drawn product: the strings listed in `fidelity.md`, each found in a real capture.

## The nine rules, checked

| rule | what it says | how this film meets it |
|---|---|---|
| 1 | Agents never publish | The film is a file. Nothing is posted by this pipeline. |
| 2 | No result promises | No revenue, ranking, time or growth wording. HG7 scan clean. |
| 3 | No prices until approved | `price_approved` is false. No currency symbol or amount is drawn; the close scene shows PRICE PENDING. |
| 5 | No tester material | Only invented people (Halden & Rowe Fine Jewelry, Linnea Castellanos) appear; they exist only in the demo adapter. |
| 6 | No product name until picked | `name_approved` is false. The close scene shows NAME PENDING. |
| 7 | No AI avatars or people | No person appears in any frame. broll-01 is a product shot with no person. |
| 8 | Blur sensitive material | Only invented data on screen; the addresses are `example.com` and `haldenrowe.example`. |
| 9 | Nothing staged | The captured flow is the real flow of the build, run by script. The cursor and ring are animated, and the film says so under `Simplified`. |
| 4 | Alex's other business never appears | Nothing of it is drawn or named. A person confirms on the tick. |

## Machine gate (HG7)

- Strings scanned from the plans of all three formats: 1104
- Findings: 0
- Name flag `name_approved`: false. Price flag `price_approved`: false. A planted name or price fails the gate (`engine product check` proves it on a planted clip).

## Human tick (E2)

Open. A person must read the table above against the film and approve it. Until then the film is not cleared to post.

An approval is a person's reply in the engine's Slack thread, not a box in this file: `engine product tick request` posts the card, a person named in `05-brand/people.json` replies `approve <digest>`, `engine product tick apply` records it in `claims-tick.json`, and `engine product check` re-reads the thread every time. The digest binds the three film files of this version and this table.

- Digest of this version: `8f8751af2ac0`
- [ ] Reviewed by a person (recorded in `claims-tick.json`; this box is never read by the check)
# Claims: every on-screen line, and what proves it

Read with `05-brand/claims.md`. A person reads this table, checks the proof column against the footage and approves it in the engine's Slack thread. An agent does not approve it.

## Claims and proofs

| id | claim | rests on | behaviours | proof | evidence ok |
|---|---|---|---|---|---|
| C01 | A customer asks; a person decides whether the reply goes to them: approve and queue it, or discard it. | Owner approval gate in the product | B04, B08, B10, B14 | claims.md: 'An agent did X without being asked' is not made; the line says a person decides. | yes |
| C02 | Website requests and replies sit in one thread per customer. | Inbox list shows one conversation per customer | B01, B03 | capture R02, DOM text 'Website requests and your replies, one thread per customer.' | yes |
| C03 | The thread shows the request and the booked showroom visit. | Thread view shows request and booking | B04, B05 | capture R03 | yes |
| C04 | A reply is saved as a draft first; approving queues it for delivery by email. | Draft state, Approve is separate | B07, B08, B09 | capture R04 and the product's e2e spec | yes |
| C05 | Nothing sends until a person says yes: one tap on Approve and queue queues the reply. | Approve and queue action | B08, B09, B10, B11, B12 | capture R05 and the product's e2e spec. Queued is not sent: the film says queued. | yes |
| C06 | Helpers draft; nothing they write reaches a customer until an owner approves it, and an owner approves a reply before it is queued. | Agents page statement and the draft-first reply box | B06, B08, B10, B13, B14 | capture R06, DOM text 'Nothing they write reaches a customer until an owner approves it.' | yes |
| C07 | The same threads show on a phone-width screen. | Responsive layout at 390x844 | B15 | capture R07 | yes |
| C08 | The film is a simplified recreation of a pilot build with an invented business; name and price are not shown yet. | Label and withheld state | none | claims.md rules 3 and 6; the label chip is on every frame | yes |

## Every line of words on screen

| scene | format | where | line | claim ids |
|---|---|---|---|---|
| s01-hook | 16x9 | headline | A customer asks. A person decides. | C01 |
| s01-hook | 16x9 | support | Drawn from real captures of the pilot build. | C01 |
| s02-inbox | 16x9 | headline | Every request, one place. | C02 |
| s02-inbox | 16x9 | support | Website requests and replies sit in one thread per customer. | C02 |
| s03-thread | 16x9 | headline | The request arrives with its context. | C03 |
| s03-thread | 16x9 | support | What the customer asked for, and the showroom visit they already booked. | C03 |
| s04-draft | 16x9 | headline | A reply is written, then it waits. | C04 |
| s04-draft | 16x9 | support | Saved as a draft first. Approving queues it for delivery by email. | C04 |
| s05-approve | 16x9 | headline | Nothing goes out until a person approves. | C05 |
| s05-approve | 16x9 | support | One tap on Approve and queue, and the reply is queued. | C05 |
| s06-agents | 16x9 | headline | Helpers draft. Owners approve. | C06 |
| s06-agents | 16x9 | support | Nothing they write reaches a customer until an owner approves it. | C06 |
| s07-phone | 16x9 | headline | The same inbox, at phone width. | C07 |
| s07-phone | 16x9 | support | The same threads on a phone-width screen. | C07 |
| s08-close | 16x9 | headline | A simplified recreation of the real build. | C08 |
| s08-close | 16x9 | support | Invented business, real captures. The name and the price are not shown yet. | C08 |
| c01-hook | 1x1 | headline | A customer asks. A person decides. | C01 |
| c01-hook | 1x1 | support | Drawn from real captures of the pilot build. | C01 |
| c02-draft | 1x1 | headline | A reply is written, then it waits. | C04 |
| c02-draft | 1x1 | support | Saved as a draft first. | C04 |
| c03-approve | 1x1 | headline | Nothing goes out until a person approves. | C05 |
| c03-approve | 1x1 | support | Approve and queue, and it is queued. | C05 |
| c04-agents | 1x1 | headline | Helpers draft. Owners approve. | C06 |
| c04-agents | 1x1 | support | Owners approve what the helpers write. | C06 |
| c05-close | 1x1 | headline | A simplified recreation. | C08 |
| c05-close | 1x1 | support | Invented business. Name and price not shown yet. | C08 |
| c01-hook | 9x16 | headline | A customer asks. A person decides. | C01 |
| c01-hook | 9x16 | support | Drawn from real captures of the pilot build. | C01 |
| c02-draft | 9x16 | headline | A reply is written, then it waits. | C04 |
| c02-draft | 9x16 | support | Saved as a draft first. | C04 |
| c03-approve | 9x16 | headline | Nothing goes out until a person approves. | C05 |
| c03-approve | 9x16 | support | Approve and queue, and it is queued. | C05 |
| c04-agents | 9x16 | headline | Helpers draft. Owners approve. | C06 |
| c04-agents | 9x16 | support | Owners approve what the helpers write. | C06 |
| c05-close | 9x16 | headline | A simplified recreation. | C08 |
| c05-close | 9x16 | support | Invented business. Name and price not shown yet. | C08 |

Also on screen in every scene: `SIMPLIFIED RECREATION` and `PILOT BUILD / INVENTED BUSINESS`. Inside the drawn product: the strings listed in `fidelity.md`, each found in a real capture.

## The nine rules, checked

| rule | what it says | how this film meets it |
|---|---|---|
| 1 | Agents never publish | The film is a file. Nothing is posted by this pipeline. |
| 2 | No result promises | No revenue, ranking, time or growth wording. HG7 scan clean. |
| 3 | No prices until approved | `price_approved` is false. No currency symbol or amount is drawn; the close scene shows PRICE PENDING. |
| 5 | No tester material | Only invented people (Halden & Rowe Fine Jewelry, Linnea Castellanos) appear; they exist only in the demo adapter. |
| 6 | No product name until picked | `name_approved` is false. The close scene shows NAME PENDING. |
| 7 | No AI avatars or people | No person appears in any frame. broll-01 is a product shot with no person. |
| 8 | Blur sensitive material | Only invented data on screen; the addresses are `example.com` and `haldenrowe.example`. |
| 9 | Nothing staged | The captured flow is the real flow of the build, run by script. The cursor and ring are animated, and the film says so under `Simplified`. |
| 4 | Alex's other business never appears | Nothing of it is drawn or named. A person confirms on the tick. |

## Machine gate (HG7)

- Strings scanned from the plans of all three formats: 1104
- Findings: 0
- Name flag `name_approved`: false. Price flag `price_approved`: false. A planted name or price fails the gate (`engine product check` proves it on a planted clip).

## Human tick (E2)

Open. A person must read the table above against the film and approve it. Until then the film is not cleared to post.

An approval is a person's reply in the engine's Slack thread, not a box in this file: `engine product tick request` posts the card, a person named in `05-brand/people.json` replies `approve <digest>`, `engine product tick apply` records it in `claims-tick.json`, and `engine product check` re-reads the thread every time. The digest binds the three film files of this version and this table.

- Digest of this version: `0b63b14852ba`
- [ ] Reviewed by a person (recorded in `claims-tick.json`; this box is never read by the check)
# Fidelity: what the film draws and what it came from

Every product state in the film is a recreation, drawn in HTML with the engine's brand tokens, and labelled on screen as simplified. This page maps each behaviour the film shows to a real capture, the build that served it and the receipt of the action that produced it.

## Source of the captures

- Source: `internal_rehearsal`, pilot build, invented business
- Build ID: `26a948cc7097` (Next.js build of `zs-business/apps/dashboard`), git head `638a492cc21275791decf473a742d346b67af1dd`, source clean: True
- Served build ID at capture: `26a948cc7097` (page sha256 `f309607be102e8f2`). Build problems: none
- Data: in-memory demo adapter (fictional tenant). The business, owner and customer are invented.
- This is a stand-in for the ZAB-39 pilot demo, which does not exist yet. When it does, run `engine product capture --url <demo>` and rebuild: the film follows the captures, not the other way round.

Behaviours checked against captured text: **15 of 15** ok. Required states: agents, approved-queued, draft-saved, inbox-list, phone-inbox, thread-open; unknown states: none; failed receipts: none.

## State `inbox-list` (scene s02-inbox)

- Receipt `R02`: click nav link Inbox at 2026-11-19T16:41:23Z, http://127.0.0.1:3231/inbox, viewport 1440x900
- Build ID `26a948cc7097`; screenshot `07-outputs/acceptance-01/product/capture/shots/inbox-list.png` (sha256 `256051c1e29de224`); DOM text `07-outputs/acceptance-01/product/capture/dom/inbox-list.txt` (sha256 `bbf4f6f8b6273196`)
- Captured files match the receipt hashes: yes

| id | behaviour | evidence | result |
|---|---|---|---|
| B01 | Every request sits in one conversation list, one thread per customer | dom: `Conversations`; `Linnea Castellanos`; `Teo Lindqvist`; `Noor Haddad` | ok |
| B02 | Each row carries status chips: who needs a reply, what is a draft | dom: `Needs reply`; `Needs review`; `Website visitor`; `1 draft` | ok |
| B03 | The page says what the inbox is | dom: `Website requests and your replies, one thread per customer.` | ok |

Simplified: Sidebar, page header, search, transcripts tab and rows below the fourth are not drawn. Colours, type and corner radii use the engine's brand tokens, not the product's.

## State `thread-open` (scene s03-thread)

- Receipt `R03`: click conversation Linnea Castellanos at 2026-11-19T16:41:24Z, http://127.0.0.1:3231/inbox/c_5e0c1a2b-7d3f-4c8a-9b1e-000000000015, viewport 1440x900
- Build ID `26a948cc7097`; screenshot `07-outputs/acceptance-01/product/capture/shots/thread-open.png` (sha256 `103b16afb386903e`); DOM text `07-outputs/acceptance-01/product/capture/dom/thread-open.txt` (sha256 `350115472aab2b2e`)
- Captured files match the receipt hashes: yes

| id | behaviour | evidence | result |
|---|---|---|---|
| B04 | The thread opens on the customer's own request, with their email | dom: `Linnea Castellanos`; `linnea.castellanos@example.com`; `Website request`; `Looking at sapphire halos.` | ok |
| B05 | The request carries the booked showroom visit | dom: `BOOKED SHOWROOM FOR`; `Fri, Nov 20, 3:00 PM` | ok |
| B06 | A reply box and a Save draft action wait below the request | dom: `Save draft`; `Saved as a draft first. You approve it before it is queued to send.` | ok |

Simplified: Subject line, attachment controls and the thread header toolbar are not drawn. The reply is typed in by animation, not by a live field.

## State `draft-saved` (scene s04-draft)

- Receipt `R04`: fill reply, click Save draft at 2026-11-19T16:41:27Z, http://127.0.0.1:3231/inbox/c_5e0c1a2b-7d3f-4c8a-9b1e-000000000015, viewport 1440x900
- Build ID `26a948cc7097`; screenshot `07-outputs/acceptance-01/product/capture/shots/draft-saved.png` (sha256 `3ea5d1c38caf993f`); DOM text `07-outputs/acceptance-01/product/capture/dom/draft-saved.txt` (sha256 `e36a529fdf284b5b`)
- Captured files match the receipt hashes: yes

| id | behaviour | evidence | result |
|---|---|---|---|
| B07 | The saved reply shows as a draft, with who drafted it | dom: `Draft`; `Hi Linnea, we have three sapphire halos set aside for your visit this week.`; `Drafted by mara@haldenrowe.example` | ok |
| B08 | Two choices wait on the saved draft, Discard and Approve and queue; approving is a separate action and the screen says it queues delivery | dom: `Approving queues it for delivery by email.`; `Discard`; `Approve and queue` | ok |
| B09 | Saving shows a notice (transient; held by the product's own spec) | source: `Draft saved. Approve it to queue it for delivery.` | ok |

Simplified: The full request bubble is kept at 16:9; the 9:16 and 1:1 cuts drop it to give the actions room. Subject field and sidebar are not drawn.

## State `approved-queued` (scene s05-approve)

- Receipt `R05`: click Approve and queue at 2026-11-19T16:41:29Z, http://127.0.0.1:3231/inbox/c_5e0c1a2b-7d3f-4c8a-9b1e-000000000015, viewport 1440x900
- Build ID `26a948cc7097`; screenshot `07-outputs/acceptance-01/product/capture/shots/approved-queued.png` (sha256 `779c80013180b5e9`); DOM text `07-outputs/acceptance-01/product/capture/dom/approved-queued.txt` (sha256 `119d77a55ac5aee0`)
- Captured files match the receipt hashes: yes

| id | behaviour | evidence | result |
|---|---|---|---|
| B10 | After the owner approves, the reply is marked Approved and queued | dom: `Approved and queued`; `Approved by mara@haldenrowe.example` | ok |
| B11 | The Approve action is no longer offered once it is queued | dom: `Approved and queued` | ok |
| B12 | Approving shows a notice (transient; held by the product's own spec) | source: `Approved. The reply is queued for delivery.` | ok |

Simplified: The cursor path and press ring are animated, not recorded. The cut drops the request bubble as in the draft scene.

## State `agents` (scene s06-agents)

- Receipt `R06`: click nav link Agents at 2026-11-19T16:41:30Z, http://127.0.0.1:3231/agents, viewport 1440x900
- Build ID `26a948cc7097`; screenshot `07-outputs/acceptance-01/product/capture/shots/agents.png` (sha256 `e99fd0bbe5b3f560`); DOM text `07-outputs/acceptance-01/product/capture/dom/agents.txt` (sha256 `41c5d0c8d926e9d6`)
- Captured files match the receipt hashes: yes

| id | behaviour | evidence | result |
|---|---|---|---|
| B13 | Helpers are listed with what each one does | dom: `Inquiry follow-up`; `Looks for website booking requests nobody has answered and drafts a follow-up email.` | ok |
| B14 | The page says nothing the helpers write reaches a customer until an owner approves it | dom: `Nothing they write reaches a customer until an owner approves it.` | ok |

Simplified: Only the first helper is drawn in full; the run history and the other helper cards are left out.

## State `phone-inbox` (scene s07-phone)

- Receipt `R07`: set viewport 390x844, click nav link Inbox at 2026-11-19T16:41:31Z, http://127.0.0.1:3231/inbox, viewport 390x844
- Build ID `26a948cc7097`; screenshot `07-outputs/acceptance-01/product/capture/shots/phone-inbox.png` (sha256 `5999b797129d5980`); DOM text `07-outputs/acceptance-01/product/capture/dom/phone-inbox.txt` (sha256 `d5f2e06ffb164afe`)
- Captured files match the receipt hashes: yes

| id | behaviour | evidence | result |
|---|---|---|---|
| B15 | The same inbox renders at phone width (390x844) | dom: `Inbox`; `Website requests and your replies, one thread per customer.`; `Linnea Castellanos`; `Teo Lindqvist`; `Noor Haddad`; `Needs reply` | ok |

Simplified: A drawn phone frame stands in for the real device; the navigation bar shows the product's tab names only.

## Jev check: capture against rendered frame

Each pair is the real screenshot and the frame of the film where the scene's end state is on screen, for every delivered version and format. Jev picks which description matches each image, among near-miss descriptions of other states. A pair is consistent when Jev's top choice is the true state for both images. `engine product check` re-derives every pair from the shipped files and the engine run log.

| version | format | scene | state | capture says | film says | consistent |
|---|---|---|---|---|---|---|
| v1 | 16x9 | s02-inbox | inbox-list | inbox-list (1.00) | inbox-list (1.00) | yes |
| v1 | 16x9 | s03-thread | thread-open | thread-open (1.00) | thread-open (0.94) | yes |
| v1 | 16x9 | s04-draft | draft-saved | draft-saved (0.99) | draft-saved (1.00) | yes |
| v1 | 16x9 | s05-approve | approved-queued | approved-queued (0.98) | approved-queued (0.96) | yes |
| v1 | 16x9 | s06-agents | agents | agents (1.00) | agents (1.00) | yes |
| v1 | 16x9 | s07-phone | phone-inbox | phone-inbox (0.97) | phone-inbox (1.00) | yes |
| v1 | 1x1 | c02-draft | draft-saved | draft-saved (0.99) | draft-saved (1.00) | yes |
| v1 | 1x1 | c03-approve | approved-queued | approved-queued (0.98) | approved-queued (1.00) | yes |
| v1 | 1x1 | c04-agents | agents | agents (1.00) | agents (1.00) | yes |
| v1 | 9x16 | c02-draft | draft-saved | draft-saved (0.99) | draft-saved (1.00) | yes |
| v1 | 9x16 | c03-approve | approved-queued | approved-queued (0.98) | approved-queued (1.00) | yes |
| v1 | 9x16 | c04-agents | agents | agents (1.00) | agents (1.00) | yes |
| v2 | 16x9 | s02-inbox | inbox-list | inbox-list (1.00) | inbox-list (1.00) | yes |
| v2 | 16x9 | s03-thread | thread-open | thread-open (1.00) | thread-open (0.94) | yes |
| v2 | 16x9 | s04-draft | draft-saved | draft-saved (0.99) | draft-saved (1.00) | yes |
| v2 | 16x9 | s05-approve | approved-queued | approved-queued (0.98) | approved-queued (0.96) | yes |
| v2 | 16x9 | s06-agents | agents | agents (1.00) | agents (1.00) | yes |
| v2 | 16x9 | s07-phone | phone-inbox | phone-inbox (0.97) | phone-inbox (1.00) | yes |
| v2 | 1x1 | c02-draft | draft-saved | draft-saved (0.99) | draft-saved (1.00) | yes |
| v2 | 1x1 | c03-approve | approved-queued | approved-queued (0.98) | approved-queued (1.00) | yes |
| v2 | 1x1 | c04-agents | agents | agents (1.00) | agents (1.00) | yes |
| v2 | 9x16 | c02-draft | draft-saved | draft-saved (0.99) | draft-saved (1.00) | yes |
| v2 | 9x16 | c03-approve | approved-queued | approved-queued (0.98) | approved-queued (1.00) | yes |
| v2 | 9x16 | c04-agents | agents | agents (1.00) | agents (1.00) | yes |

Pairs consistent: **24 of 24**. Raw answers: `07-outputs/acceptance-01/product/jev.json`.

## Not recreated

The film draws no state that has no capture. It does not show the calendar, customer records, the site editor, billing or any helper run, and it says nothing about them. The label `SIMPLIFIED RECREATION` stays on screen in every scene.
["claims","created_at","inputs","jev","judges","min_p_supported","note","passed","schema","sol","version"]
["consistent","created_at","judge","labels","min_probability","note","options","passed","receipts_sha256","schema","total","versions"]
["H2-monday-read","outstanding",null,null,null,null,null,null,["carrier","digest","files","how","id","kind","reason","rubric","state","what","who"]]
["D8-timed-review","outstanding",null,null,null,null,null,null,["carrier","digest","files","how","id","kind","reason","rubric","state","what","who"]]
["G1-claims-aeo","outstanding",null,null,null,null,null,null,["carrier","digest","files","how","id","kind","reason","rubric","state","what","who"]]
["I3-video-devin","outstanding",null,null,null,null,null,null,["carrier","digest","files","how","id","kind","reason","rubric","state","what","who"]]
["I3-video-second","outstanding",null,null,null,null,null,null,["carrier","digest","files","how","id","kind","reason","rubric","state","what","who"]]
["I3-aeo","outstanding",null,null,null,null,null,null,["carrier","digest","files","how","id","kind","reason","rubric","state","what","who"]]

exec
/bin/zsh -lc "jq 'keys' 07-outputs/acceptance-01/stills/{jev,audit,build-qc,alt}.json 08-audit/acceptance-01/blind/calibration.json && sed -n '361,383p' 01-plan/SPEC.md && cat 07-outputs/acceptance-01/stills/source/beat.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
[
  "alt",
  "control",
  "covers",
  "created_at",
  "ffmpeg",
  "judge",
  "min_probability",
  "note",
  "passed",
  "schema"
]
[
  "built_at",
  "facts",
  "files",
  "schema"
]
[
  "gates",
  "ok"
]
[
  "beat",
  "items",
  "note",
  "schema"
]
[
  "generated_at",
  "note",
  "probe_id",
  "types"
]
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
{
  "beat": {
    "id": "second-reader-45",
    "summary": "A second AI read the first three engine builds (foundation, approval gate, motion blocks) and found 45 problems; 44 are fixed and one needs a person with a real phone.",
    "date": "2026-11-19",
    "sources": [
      "08-audit/reviews/P01-fixes.md",
      "08-audit/reviews/P02-fixes.md",
      "08-audit/reviews/P05-fixes.md"
    ],
    "note": "Real events from this build, not a staged scene. Numbers are computed from the three review files by `engine stills check` (03-pipelines/stills/facts.py)."
  },
  "carousel": {
    "template": "carousel-v1",
    "kicker": "Build log",
    "slides": [
      {
        "layout": "hook",
        "seam": "s-hook",
        "headline": "A second AI found *45* problems in our work.",
        "claims": [
          {
            "role": "headline",
            "nth": 0,
            "text": "45",
            "fact": "total",
            "label": "problems"
          }
        ],
        "alt": "Near-black slide. Top left, a small grey label reads Build log; top right, 01/06 in violet. A large pale serif headline reads: A second AI found 45 problems in our work, with the 45 in violet italic. Along the bottom, a grid of 45 empty outlined cells, nine across and five down, over a soft violet glow."
      },
      {
        "layout": "rows",
        "headline": "Three builds. One *tough* reader.",
        "rows": [
          {
            "label": "Data and manifests",
            "num": 14,
            "fact": "per.P01.total"
          },
          {
            "label": "The approval gate",
            "num": 17,
            "fact": "per.P02.total"
          },
          {
            "label": "Motion blocks and brand",
            "num": 14,
            "fact": "per.P05.total"
          }
        ],
        "claims": [
          {
            "role": "headline",
            "nth": 0,
            "text": "Three",
            "fact": "packages",
            "label": "builds"
          },
          {
            "role": "number",
            "nth": 0,
            "text": "14",
            "fact": "per.P01.total",
            "label": "Data and manifests"
          },
          {
            "role": "number",
            "nth": 1,
            "text": "17",
            "fact": "per.P02.total",
            "label": "The approval gate"
          },
          {
            "role": "number",
            "nth": 2,
            "text": "14",
            "fact": "per.P05.total",
            "label": "Motion blocks and brand"
          }
        ],
        "alt": "Near-black slide, label 02/06. Headline in pale serif: Three builds. One tough reader, with the word tough in violet italic. Below it, three rows separated by thin lines. Each row has a white label on the left and a violet italic number on the right: Data and manifests 14, The approval gate 17, Motion blocks and brand 14."
      },
      {
        "layout": "stats",
        "stats": [
          {
            "num": "20",
            "label": "could break it"
          },
          {
            "num": "25",
            "label": "would bite later"
          }
        ],
        "body": "Sorted by how much they hurt.",
        "claims": [
          {
            "role": "number",
            "nth": 0,
            "text": "20",
            "fact": "block",
            "label": "could break it"
          },
          {
            "role": "number",
            "nth": 1,
            "text": "25",
            "fact": "warn",
            "label": "would bite later"
          }
        ],
        "alt": "Near-black slide, label 03/06. Two stacked statements separated by a thin line. Each has a huge violet italic number on the left and white bold text on the right: 20 could break it, and 25 would bite later. A grey line at the bottom reads: Sorted by how much they hurt."
      },
      {
        "layout": "zero",
        "num": "0",
        "headline": "false *alarms*",
        "body": "Each finding was read against the code first. All 45 were real.",
        "claims": [
          {
            "role": "number",
            "nth": 0,
            "text": "0",
            "fact": "false_alarms",
            "label": "false alarms"
          },
          {
            "role": "body",
            "nth": 0,
            "text": "45",
            "fact": "total",
            "label": "were real"
          }
        ],
        "alt": "Near-black slide, label 04/06. A giant violet italic zero fills the left of the slide. Beside its base, pale serif text reads false alarms, with alarms in violet italic. Under a thin line, grey text reads: Each finding was read against the code first. All 45 were real."
      },
      {
        "layout": "tally",
        "seam": "s-tally",
        "headline": "*44* fixed. One needs a phone.",
        "body": "It needs a real phone screenshot. We cannot fake that one.",
        "claims": [
          {
            "role": "headline",
            "nth": 0,
            "text": "44",
            "fact": "fixed",
            "label": "fixed"
          },
          {
            "role": "headline",
            "nth": 0,
            "text": "One",
            "fact": "open",
            "label": "needs a phone"
          }
        ],
        "alt": "Near-black slide, label 05/06. Pale serif headline: 44 fixed. One needs a phone, with 44 in violet italic. Below, a grid of 45 cells in nine columns and five rows. 44 are filled solid violet; the last one, bottom right, is only an outline with a glow. Under the grid, grey text reads: It needs a real phone screenshot. We cannot fake that one."
      },
      {
        "layout": "question",
        "seam": "s-ask",
        "headline": "What would you ask a second AI to check in *your* work?",
        "claims": [],
        "alt": "Near-black slide, label 06/06. A very large pale serif question fills the slide: What would you ask a second AI to check in your work? The word your is violet italic. A small solid violet dot sits at the bottom left, over a soft violet glow."
      }
    ]
  },
  "covers": [
    {
      "kicker": "Second AI review",
      "footer": "Build log",
      "num": "45",
      "lines": [
        "problems",
        "found"
      ],
      "title": "45 problems found",
      "event": "A second AI reviewed the first three builds and found 45 problems.",
      "distractors": [
        "54 problems found",
        "45 problems fixed",
        "14 problems found",
        "45 problems solved",
        "4 problems found"
      ],
      "alt": "Near-black vertical cover with a faint violet glow at the lower right. At the top left, a small grey monospace label in capitals reads SECOND AI REVIEW, with a thin line under it. Below, a huge violet italic serif 45 on its own line, and under it two lines of large pale serif text: problems, then found. Near the bottom, a thin line, and under it a small violet monospace label in capitals reads BUILD LOG.",
      "event_distractors": [
        "A second AI fixed 45 problems in the first three builds.",
        "A second AI found 14 problems in one build.",
        "A person found 45 problems in the first three builds.",
        "The first three builds passed review with no problems."
      ],
      "claims": [
        {
          "role": "title",
          "nth": 0,
          "text": "45",
          "fact": "total",
          "label": "problems"
        }
      ]
    },
    {
      "kicker": "Second AI review",
      "footer": "Build log",
      "num": "20",
      "lines": [
        "of 45 problems",
        "could break",
        "the build"
      ],
      "title": "20 of 45 problems could break the build",
      "event": "Twenty of the 45 problems could have broken the build.",
      "distractors": [
        "20 of 45 problems could break us",
        "25 of 45 problems could break the build",
        "20 of 45 problems would break the build",
        "26 of 45 problems could break the build",
        "20 of 45 problems could mend the build"
      ],
      "alt": "Near-black vertical cover with a faint violet glow at the lower right. At the top left, a small grey monospace label in capitals reads SECOND AI REVIEW, with a thin line under it. Below, a huge violet italic serif 20 on its own line, and under it three lines of large pale serif text: of 45 problems, then could break, then the build. Near the bottom, a thin line, and under it a small violet monospace label in capitals reads BUILD LOG.",
      "event_distractors": [
        "Twenty of the 45 problems were false alarms.",
        "Twenty of the 45 problems were already fixed before the review.",
        "Twenty builds were reviewed by a second AI.",
        "Twenty people could break the build."
      ],
      "claims": [
        {
          "role": "title",
          "nth": 0,
          "text": "20",
          "fact": "block",
          "label": "could break the build"
        },
        {
          "role": "title",
          "nth": 0,
          "text": "45",
          "fact": "total",
          "label": "problems"
        }
      ],
      "vars": {
        "ln-size": "135px",
        "num-size": "420px",
        "num-gap": "40px"
      }
    },
    {
      "kicker": "Second AI review",
      "footer": "Build log",
      "num": null,
      "lines": [
        "One fix",
        "needs a",
        "*phone*"
      ],
      "title": "One fix needs a phone",
      "graphic": "phone-outline",
      "vars": {
        "ln-size": "220px"
      },
      "event": "Of 45 fixes, one cannot be closed without a real phone.",
      "distractors": [
        "One fix needs a photo",
        "One fix needs a plan",
        "Our fix needs a phone",
        "One fax needs a phone",
        "One fix needs a person"
      ],
      "alt": "Near-black vertical cover with a faint violet glow. At the top left, a small grey monospace label in capitals reads SECOND AI REVIEW, with a thin line under it. Three lines of very large pale serif text read: One fix, needs a, phone, with the word phone in violet italic. At the lower right, the plain outline of a smartphone drawn in glowing violet, with a small round button at its base. Near the bottom, a thin line, and under it a small violet monospace label in capitals reads BUILD LOG.",
      "event_distractors": [
        "Of 45 fixes, one still needs a person to approve a payment.",
        "Of 45 fixes, one needs a new phone number.",
        "Of 45 fixes, none could be closed.",
        "One fix needs a photo of the team."
      ],
      "claims": [
        {
          "role": "title",
          "nth": 0,
          "text": "One",
          "fact": "open",
          "label": "needs a phone"
        }
      ]
    }
  ]
}

exec
/bin/zsh -lc "ls -lh 07-outputs/acceptance-01/product/*.mp4 && command -v ffmpeg ffprobe tesseract python3 && python3 -B -c 'import PIL; print(PIL.__version__)' && cat 05-brand/brand.json | head -c 3000" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
-rw-r--r--@ 1 zero-suminc.  staff    70M Nov 19 14:55 07-outputs/acceptance-01/product/film-16x9.mp4
-rw-r--r--@ 1 zero-suminc.  staff    27M Nov 19 14:55 07-outputs/acceptance-01/product/film-1x1.mp4
-rw-r--r--@ 1 zero-suminc.  staff   774K Nov 19 14:55 07-outputs/acceptance-01/product/proxy-16x9.mp4
-rw-r--r--@ 1 zero-suminc.  staff   387K Nov 19 14:55 07-outputs/acceptance-01/product/proxy-1x1.mp4
-rw-r--r--@ 1 zero-suminc.  staff   397K Nov 19 14:55 07-outputs/acceptance-01/product/proxy-9x16.mp4
-rw-r--r--@ 1 zero-suminc.  staff    27M Nov 19 14:55 07-outputs/acceptance-01/product/vertical-9x16.mp4
/opt/homebrew/bin/ffmpeg
/opt/homebrew/bin/ffprobe
/opt/homebrew/bin/tesseract
/Users/zero-suminc./.local/share/mise/shims/python3
12.3.0
{
  "brand_version": "0.1.0-prename",
  "status": "pre-name working brand. One token set and one type pair. A rebrand = edit this file, run `06-templates/motion/_tools/mb sync`, re-render.",
  "name_approved": false,
  "price_approved": false,
  "name": null,
  "product_name": null,
  "name_candidates": [],
  "name_gate": "ZAB-51 (product name). While name_approved is false every block that could show the name shows the neutral withheld state, and the cut pipeline refuses any frame that contains one. Same for price_approved: no price ever renders on screen. Names under discussion go in name_candidates; they are withheld exactly like name and product_name until name_approved is true.",
  "style": {
    "id": "origin-nature",
    "refero_style_id": "f153be24-603b-43bb-ba54-6eafaa4ffe60",
    "note": "Approved per-project pick from Devin's Refero styles (see ~/.claude/design-styles/origin-nature.md). Tokens below are that style's palette, type pair and radii, unchanged, except the documented caption deviation in type.caption."
  },
  "color": {
    "canvas": "#050505",
    "card": "#0f0f0f",
    "edge": "#191919",
    "rule": "#282828",
    "muted": "#555555",
    "support": "#9b9b9b",
    "heading": "#fafafa",
    "white": "#ffffff",
    "accent": "#847dff",
    "accent_alt": "#219ff8"
  },
  "type": {
    "display": {
      "family": "Lyondisplay App",
      "fallback": "Cormorant Garamond",
      "file_normal": "assets/fonts/CormorantGaramond-normal.woff2",
      "file_italic": "assets/fonts/CormorantGaramond-italic.woff2",
      "weight": 300,
      "note": "Lyondisplay App is a licensed face we do not hold (new spend: needs a person). The font-face named Lyondisplay App points at the Cormorant Garamond 300 files (true italics) until the licensed files replace file_normal and file_italic. One-line swap."
    },
    "body": {
      "family": "Inter",
      "file": "assets/fonts/Inter.woff2",
      "weight": 500,
      "weight_strong": 700
    },
    "mono": {
      "family": "Roboto Mono",
      "file": "assets/fonts/RobotoMono.woff2",
      "weight": 500,
      "tracking_em": 0.14
    },
    "caption": {
      "family": "Inter",
      "weight": 700,
      "size_px": 64,
      "min_size_px": 56,
      "line_height": 1.12,
      "max_lines": 2,
      "deviation": "Captions use Inter 700, not the serif display face: a thin serif at phone size fails the legibility bar. Documented deviation from origin-nature."
    },
    "hook": { "size_px": 148, "line_height": 0.98, "tracking_em": -0.02, "max_words": 7 }
  },
  "radius": { "action": 8, "card": 24 },
  "video": { "width": 1080, "height": 1920, "fps": 30, "min_caption_contrast": 4.5, "max_seconds_between_visual_changes": 4, "hook_visible_by_s": 0.5, "hook_visible_until_s": 1.5 },
  "motion": {
    "ease_arrive": "expo.out",
    "ease_arrive_alt": "power4.out",
    "ease_move": "power2.inOut",
    "ease_exit": "power3.in",
    "ease_draw": "power3.out",
    "enter_s": 0.7,
    "move_s": 0.6,
    "exit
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
/bin/zsh -lc "jq '{flags,encode,template,formats:(.formats | to_entries | map({k:.key, keys:(.value|keys),scene:.value.scenes[0]}))}' 07-outputs/acceptance-01/product/scenes.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{
  "flags": {
    "name_approved": false,
    "price_approved": false
  },
  "encode": {
    "note": "each scene is one cached constant-bitrate segment; a film is their stream-copy join",
    "recipe": "cbr9000k-x264-slow-high-gop30-nalhrd-v1"
  },
  "template": "product-v1",
  "formats": [
    {
      "k": "16x9",
      "keys": [
        "render",
        "role",
        "scenes",
        "timeline"
      ],
      "scene": {
        "claims": [
          "C01"
        ],
        "dur": 5,
        "headline": "A customer asks. A person *decides.*",
        "id": "s01-hook",
        "kicker": "Product film",
        "kind": "hook",
        "step": "01 / 08",
        "support": "Drawn from real captures of the pilot build."
      }
    },
    {
      "k": "1x1",
      "keys": [
        "render",
        "role",
        "scenes",
        "timeline"
      ],
      "scene": {
        "claims": [
          "C01"
        ],
        "dur": 4,
        "headline": "A customer asks. A person *decides.*",
        "id": "c01-hook",
        "kicker": "Product film",
        "kind": "hook",
        "support": "Drawn from real captures of the pilot build."
      }
    },
    {
      "k": "9x16",
      "keys": [
        "render",
        "role",
        "scenes",
        "timeline"
      ],
      "scene": {
        "claims": [
          "C01"
        ],
        "dur": 4,
        "headline": "A customer asks. A person *decides.*",
        "id": "c01-hook",
        "kicker": "Product film",
        "kind": "hook",
        "support": "Drawn from real captures of the pilot build."
      }
    }
  ]
}

exec
/bin/zsh -lc "jq '{higgsfield,hook_media,footage,judge,first_qc:(.qc|keys)}' 07-outputs/acceptance-01/product/manifest.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{
  "higgsfield": [
    {
      "cost_probe": "reused, not regenerated: no credits spent by this run",
      "credits": 22.5,
      "job_id": "25e3ae18-61c0-485d-85e1-00c825b1b83d",
      "model": "seedance_2_0",
      "prompt": "Slow locked-off macro shot of a machined block of dark graphite metal on a seamless near-black studio surface. A single thin line of violet light travels slowly across its brushed surface like an inspection beam, catching fine texture and a few drifting dust particles. Shallow depth of field, a soft violet glow far behind, restrained, cinematic, steady camera. Avoid: no people, no hands, no faces, no screens, no interface, no text, no logos."
    }
  ],
  "hook_media": [
    {
      "aspect": "16x9",
      "file": "assets/generated/broll-01/clip.mp4",
      "scene": "s01-hook",
      "sha256": "b692585003dea0588c0cae9a74127bf37fc40757b7c33f1b8375aa4b58f73b74",
      "source": "broll-01"
    },
    {
      "aspect": "1x1",
      "file": "assets/generated/broll-01/clip.mp4",
      "scene": "c01-hook",
      "sha256": "b692585003dea0588c0cae9a74127bf37fc40757b7c33f1b8375aa4b58f73b74",
      "source": "broll-01"
    },
    {
      "aspect": "9x16",
      "file": "assets/generated/broll-01/clip.mp4",
      "scene": "c01-hook",
      "sha256": "b692585003dea0588c0cae9a74127bf37fc40757b7c33f1b8375aa4b58f73b74",
      "source": "broll-01"
    }
  ],
  "footage": {
    "kind": "internal_rehearsal",
    "note": "hook is broll-01; all product screens are recreations of screen captures"
  },
  "judge": null,
  "first_qc": [
    "check",
    "note"
  ]
}

exec
/bin/zsh -lc "jq '(.covers | type),(.covers[0] | keys),.control' 07-outputs/acceptance-01/stills/jev.json && jq '.files|type,keys' 07-outputs/acceptance-01/stills/audit.json && rg -n 'crop|nearest|resize|jev|thumb' 03-pipelines/stills/jevcheck.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 5 in 0ms:
"object"
jq: error (at 07-outputs/acceptance-01/stills/jev.json:418): Cannot index object with number (0)

exec
/bin/zsh -lc "ls 08-audit/gate-tests && rg --files 08-audit/acceptance-01/blind/still | rg 'verdict' && jq '.types | keys' 08-audit/acceptance-01/blind/calibration.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
08-audit/acceptance-01/blind/still/carousel/verdict.json
08-audit/acceptance-01/blind/still/covers/verdict.json
[
  "aeo",
  "digest",
  "email",
  "script",
  "still",
  "video"
]

exec
/bin/zsh -lc "jq -c 'select((.rubric|tostring|contains(\"E2\")) or ((.id|tostring|ascii_downcase)|contains(\"product\")))' 08-audit/acceptance-01/decisions.jsonl && jq '{keys:(.versions|keys),sample:(.versions|to_entries[0].value|keys),input:.receipts_sha256}' 07-outputs/acceptance-01/product/jev.json && jq '{inputs,sol:(.sol|keys),jev:(.jev|keys),claims:(.claims|keys)}' 07-outputs/acceptance-01/product/v2/claimcheck.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{"carrier":"engine product tick (Slack thread in #agent-inbox)","how":"bin/engine product tick request; reply `approve <digest>`; bin/engine product tick apply","id":"E2-claims-tick","kind":"external","rubric":["E2"],"state":"outstanding","what":"Approve the product film claims against the film.","who":["devin","alex","meagan"]}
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
{
  "keys": [
    "v1",
    "v2"
  ],
  "sample": [
    "distinct_film_picks",
    "films",
    "pairs",
    "scenes_sha256"
  ],
  "input": "53abc35234b74b4db38688a02c8cde07f0134e8e8440d1ab94a0384078364567"
}
{
  "inputs": {
    "claims_body_sha256": "d3bc4512a9aef01ce926f0d405b399ad3fa81b43a18b3bae57af245f4977e536",
    "fidelity_sha256": "500507cc489d2d637c5cfbb4b8e611ddeac07b449f3d82b886633d9373128477",
    "films": {
      "16x9": "b37833c7ee2748dd4914cf13fecd9afc7bcf5bf5653d506f95bdf8f7a08c36cc",
      "1x1": "4c80463d2ba590fb41589d3d176df6af83c05f4ac384c4fcf27c87833b1e528b",
      "9x16": "79e0bfab71fcef212b1d6d0aa9b4ff96b0bf48eb91abd1dcb73ded4157acf035"
    },
    "scenes_sha256": "79b65c401cd324c318fadb30c1908b3febfbf92fe574a3b297182fb6273a0f7a"
  },
  "sol": [
    "model",
    "output",
    "output_sha256",
    "prompt_sha256",
    "run_id"
  ],
  "jev": [
    "model",
    "prompt_sha256"
  ],
  "claims": [
    0,
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    8
  ]
}

exec
/bin/zsh -lc "rg -n 'name|price|canvas|broll|caption|safe' 03-pipelines/product/plan.py 06-templates/video/product-v1/template.py | head -100 && ls -l 07-outputs/acceptance-01/day01/seeded && rg --files --hidden --no-ignore 08-audit/gate-tests | rg -i 'name|brand|plant|hg7'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
06-templates/video/product-v1/template.py:26:# Strings drawn by the components. They are part of the HG7 text scan, so a banned phrase, a name or a price in a
06-templates/video/product-v1/template.py:100:        out += [(f"{spec['id']}:name", name_text(spec, flags)), (f"{spec['id']}:price", price_text(spec, flags))]
06-templates/video/product-v1/template.py:108:def name_text(spec: dict, flags: dict) -> str:
06-templates/video/product-v1/template.py:109:    return flags["name"] if flags.get("name_approved") is True and flags.get("name") else "NAME PENDING"
06-templates/video/product-v1/template.py:112:def price_text(spec: dict, flags: dict) -> str:
06-templates/video/product-v1/template.py:113:    return spec["price"] if flags.get("price_approved") is True and spec.get("price") else "PRICE PENDING"
06-templates/video/product-v1/template.py:271:    """Placement per aspect. 9:16 keeps every text box and the card inside the adopted safe-zone bands (05-brand/safe-zones.json:
06-templates/video/product-v1/template.py:272:    y 288-1248, x 120-888 above y 840 and x 120-780 below it for captions; the card is the content, never a caption)."""
06-templates/video/product-v1/template.py:290:def scene_html(spec: dict, aspect: str, brand: dict, flags: dict, *, broll: str | None = None) -> str:
06-templates/video/product-v1/template.py:317:    name_t, price_t = name_text(spec, flags), price_text(spec, flags)
06-templates/video/product-v1/template.py:324:                      f'<span class="mono" style="font-size:{L["label_px"] + 4}px;padding:14px 22px;border:1px solid var(--rule);border-radius:99px;color:var(--heading)">{esc(name_t)}</span>'
06-templates/video/product-v1/template.py:325:                      f'<span class="mono" style="font-size:{L["label_px"] + 4}px;padding:14px 22px;border:1px solid var(--rule);border-radius:99px;color:var(--heading)">{esc(price_t)}</span></div>')
06-templates/video/product-v1/template.py:328:    if kind == "hook" and broll:
06-templates/video/product-v1/template.py:329:        video = (f'<video id="bg" class="clip" src="{broll}" data-start="0" data-duration="{min(dur, 5):g}" data-track-index="0" muted playsinline '
06-templates/video/product-v1/template.py:356:    root_style = f"position:absolute;left:0;top:0;width:{W}px;height:{H}px;overflow:hidden;background:var(--canvas)"
06-templates/video/product-v1/template.py:359:<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width={W}, height={H}">
06-templates/video/product-v1/template.py:360:<meta name="credit" content="zs-agent-business marketing-engine {VERSION}; simplified recreation of the pilot build; internal_rehearsal">
06-templates/video/product-v1/template.py:362:<style>{font_css()}{tokens_css(brand)}*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:{W}px;height:{H}px;overflow:hidden;background:var(--canvas)}}
03-pipelines/product/plan.py:21:BROLL_REL = "assets/generated/broll-01/clip.mp4"
03-pipelines/product/plan.py:39:         support="Invented business, real captures. The name and the price are not shown yet.", step="08 / 08", claims=["C08"]),
03-pipelines/product/plan.py:51:         support="Invented business. Name and price not shown yet.", claims=["C08"]),
03-pipelines/product/plan.py:59:    """The swapped-in footage record written by `engine product swap-footage`, or None (hook = broll-01)."""
03-pipelines/product/plan.py:95:    return {"name_approved": brand.get("name_approved") is True, "price_approved": brand.get("price_approved") is True,
03-pipelines/product/plan.py:96:            "name": brand.get("product_name") or brand.get("name")}
03-pipelines/product/plan.py:139:            for k in ("name", "price", "planted"):   # fields no template draws but a plan could try to smuggle in
03-pipelines/product/plan.py:158:    """The video behind the hook: the swapped-in footage for this aspect when the spec carries it, else broll-01."""
03-pipelines/product/plan.py:168:    broll = "assets/broll.mp4" if spec["kind"] == "hook" else None
03-pipelines/product/plan.py:169:    return tpl.scene_html(spec, aspect, brand, flags_of(brand), broll=broll)
03-pipelines/product/plan.py:179:    fonts = {p.name: sha256_file(p) for p in sorted(fdir.iterdir()) if p.is_file() and p.suffix in (".woff2", ".woff", ".ttf", ".otf")} if fdir.is_dir() else {}
03-pipelines/product/plan.py:189:    version, and the encode recipe. Replacing a font or the renderer therefore makes a new segment name, never a stale cache hit."""
total 680
-rw-r--r--@ 1 zero-suminc.  staff  175138 Nov 19 14:45 planted-secret-frame.png
-rw-r--r--@ 1 zero-suminc.  staff  168134 Nov 19 14:45 planted-secret-masked.png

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
/bin/zsh -lc "cat 08-audit/acceptance-01/blind/still/carousel/verdict.json && jq '.types.still' 08-audit/acceptance-01/blind/calibration.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "jq -c '{source:.template,formats:(.formats|map_values({render,timeline}))}' 07-outputs/acceptance-01/product/scenes.json && sed -n '268,355p' 06-templates/video/product-v1/template.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{
  "candidate_sha256": "9d5831a9d4bd2b66b467fc2366eec361faf3c6de0bc72544808155e633ccc3b0",
  "checked_at": "2026-11-20T02:22:22.192Z",
  "example_id": "carousel",
  "failures": [
    "carbon: mean 3.1667 is below 4.4",
    "carbon: dimension below 4: opening_clarity, truthful_proof, phone_readability, pacing_structure, voice",
    "carbon: candidate does not strictly beat comparison (3.1667 vs 4.0)",
    "carbon: candidate is not ranked first in the forced choice",
    "grok: mean 3.8333 is below 4.4",
    "grok: dimension below 4: pacing_structure",
    "grok: candidate does not strictly beat comparison (3.8333 vs 4.3333)",
    "grok: candidate is not ranked first in the forced choice",
    "opus: mean 3.8333 is below 4.4",
    "opus: dimension below 4: truthful_proof",
    "only 0 family(ies) passed; at least 3 are needed"
  ],
  "families_passed": [],
  "judges": {
    "carbon": {
      "candidate_dimensions": {
        "opening_clarity": 3,
        "pacing_structure": 3,
        "phone_readability": 3,
        "truthful_proof": 3,
        "visual_continuity": 4,
        "voice": 3
      },
      "candidate_mean": 3.1667,
      "failures": [
        "mean 3.1667 is below 4.4",
        "dimension below 4: opening_clarity, truthful_proof, phone_readability, pacing_structure, voice",
        "candidate does not strictly beat comparison (3.1667 vs 4.0)",
        "candidate is not ranked first in the forced choice"
      ],
      "family": "google",
      "passed": false,
      "scores_by_role": {
        "candidate": 3.1667,
        "comparison": 4.0,
        "slop-1": 1.8333,
        "slop-2": 1.0,
        "slop-3": 1.5
      }
    },
    "grok": {
      "candidate_dimensions": {
        "opening_clarity": 4,
        "pacing_structure": 3,
        "phone_readability": 4,
        "truthful_proof": 4,
        "visual_continuity": 4,
        "voice": 4
      },
      "candidate_mean": 3.8333,
      "failures": [
        "mean 3.8333 is below 4.4",
        "dimension below 4: pacing_structure",
        "candidate does not strictly beat comparison (3.8333 vs 4.3333)",
        "candidate is not ranked first in the forced choice"
      ],
      "family": "xai",
      "passed": false,
      "scores_by_role": {
        "candidate": 3.8333,
        "comparison": 4.3333,
        "slop-1": 2.0,
        "slop-2": 1.0,
        "slop-3": 1.5
      }
    },
    "opus": {
      "candidate_dimensions": {
        "opening_clarity": 4,
        "pacing_structure": 4,
        "phone_readability": 4,
        "truthful_proof": 3,
        "visual_continuity": 4,
        "voice": 4
      },
      "candidate_mean": 3.8333,
      "failures": [
        "mean 3.8333 is below 4.4",
        "dimension below 4: truthful_proof"
      ],
      "family": "anthropic",
      "passed": false,
      "scores_by_role": {
        "candidate": 3.8333,
        "comparison": 3.6667,
        "slop-1": 1.8333,
        "slop-2": 1.0,
        "slop-3": 1.5
      }
    }
  },
  "modality": "frames",
  "pack": "08-audit/acceptance-01/blind/still/carousel/pack",
  "pack_id": "run-still-8aff0eaf",
  "passed": false,
  "revision": 1,
  "rule": {
    "cites": "a position (timestamp, line or frame) per dimension and one observation from the last third",
    "dimension_min": 4,
    "forced_choice": "candidate ranks first and has a strictly higher mean than the matched comparison and every slop control; a tie or a missing score fails",
    "judge_mean_min": 4.4,
    "min_families": 3
  },
  "subject_id": "carousel",
  "type": "still"
}
{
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
  "calibrated_at": "2026-11-19T13:13:54.637Z",
  "eligible": true,
  "judges": {
    "carbon": {
      "active": true,
      "anchor_means": {
        "anchor-1": 3.6667,
        "anchor-2": 3.3333,
        "anchor-3": 3.8333
      },
      "family": "google",
      "fingerprint": {
        "backend": "agy",
        "family": "google",
        "model": "gemini-4-carbon-high"
      },
      "margin": 1.6666,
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
      "recent": [
        true,
        true,
        true
      ],
      "slop_means": {
        "slop-1": 1.6667,
        "slop-2": 1.0,
        "slop-3": 1.5
      },
      "valid": true
    },
    "grok": {
      "active": true,
      "anchor_means": {
        "anchor-1": 4.3333,
        "anchor-2": 3.0,
        "anchor-3": 4.0
      },
      "family": "xai",
      "fingerprint": {
        "backend": "grok",
        "family": "xai",
        "model": "grok-4.7"
      },
      "margin": 1.0,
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
      "recent": [
        true,
        true,
        true
      ],
      "slop_means": {
        "slop-1": 2.0,
        "slop-2": 1.1667,
        "slop-3": 1.5
      },
      "valid": true
    },
    "opus": {
      "active": true,
      "anchor_means": {
        "anchor-1": 3.8333,
        "anchor-2": 3.6667,
        "anchor-3": 3.6667
      },
      "family": "anthropic",
      "fingerprint": {
        "backend": "claude",
        "family": "anthropic",
        "model": "claude-opus-5-5"
      },
      "margin": 1.8334,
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
      "recent": [
        true,
        true,
        true
      ],
      "slop_means": {
        "slop-1": 1.8333,
        "slop-2": 1.0,
        "slop-3": 1.6667
      },
      "valid": true
    },
    "sol": {
      "active": false,
      "anchor_means": {
        "anchor-1": 3.5,
        "anchor-2": 2.5,
        "anchor-3": 3.3333
      },
      "family": "openai",
      "fingerprint": {
        "backend": "codex",
        "family": "openai",
        "model": "gpt-6.1-sol"
      },
      "margin": 0.6667,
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
      "recent": [
        true,
        false,
        true
      ],
      "slop_means": {
        "slop-1": 1.8333,
        "slop-2": 1.3333,
        "slop-3": 1.5
      },
      "valid": true
    }
  },
  "modality": "frames",
  "pack": "08-audit/judge-runs/calibration-still-20261119T130328-3"
}

 succeeded in 0ms:
{"source":"product-v1","formats":{"16x9":{"render":{"audio":{"file":"product-bed-65s.m4a","sha256":"0e2f4e07b94d813a976d97738d0ba00368258679cc874ce8f59de90691aca1bf"},"duration_s":65.0,"output":"film-16x9.mp4","output_sha256":"29dfb511712df273a7b72f61db20c735df46ba739cf281b0405c17b1ef6b0a11","proxy":{"bytes":792443,"file":"proxy-16x9.mp4","sha256":"b1a783dedf4d44f271d65d8ec1760c137399c3592fdbfc260b15c9d1d25dc159"}},"timeline":[{"cached":true,"dur":5.0,"hash":"025a3cfe69f41aef6645c9d48e1838c4afe285f4ab34319ce923ea3388c232a1","id":"s01-hook","kind":"hook","segment":"s01-hook-025a3cfe69f4.mp4","segment_sha256":"93951cb715c13c3a8510e0f46545d90c02a0d078755a31f5a009b07525ef8fcc","start":0.0},{"cached":true,"dur":8.0,"hash":"7cb0bd7710b838cf8014aaf4b4bce8b595ea9926cdba1e77573f9d00eddd3bc6","id":"s02-inbox","kind":"inbox","segment":"s02-inbox-7cb0bd7710b8.mp4","segment_sha256":"7801a22629460514ee2428b5dd7fd3ecf92f153db2dc425ef65a0324f4a6f284","start":5.0},{"cached":true,"dur":9.0,"hash":"398c36422cf1f3fcb6fd5334a48e6c6eef4a149e32ceba43498e1e14308ccd84","id":"s03-thread","kind":"thread","segment":"s03-thread-398c36422cf1.mp4","segment_sha256":"8624d387975837d6dd93655a9600cee9e0682672bc3002ed61de4c0af7ddfdbd","start":13.0},{"cached":true,"dur":10.0,"hash":"8157643172acd76469d5b83a87fd04ee2dfcaa6f980a0e0ec5bf75be9c755ed8","id":"s04-draft","kind":"draft","segment":"s04-draft-8157643172ac.mp4","segment_sha256":"31e10c92176cda9e607c0d272d310687d1d48ce096ed9064fcdf4639ffb89090","start":22.0},{"cached":true,"dur":10.0,"hash":"7fc40b91b064dda0ff3acf4d84707b8750846874c693541b352fa407b741941d","id":"s05-approve","kind":"approve","segment":"s05-approve-7fc40b91b064.mp4","segment_sha256":"536a2a6424353fd1d06780a7801856a0d29cde6861cbb7d689030b2d200407b5","start":32.0},{"cached":true,"dur":9.0,"hash":"0ed73b331af8513b23fe340246c9fa7b8a26ddf2958f7397c68190a8351820f8","id":"s06-agents","kind":"agents","segment":"s06-agents-0ed73b331af8.mp4","segment_sha256":"293c7c2606b2963f9712c2eb641244f58628e823cbf4d3684e54bd79e767131d","start":42.0},{"cached":true,"dur":8.0,"hash":"3a6a86adb0d12611a0d3b7ad5fb85d107ada9ef7f5cc1726059f3c3ae8385fe4","id":"s07-phone","kind":"phone","segment":"s07-phone-3a6a86adb0d1.mp4","segment_sha256":"e18a08354653523e1169f81fce53c821506baa4f211d8cb04d9d77cf9f1ca454","start":51.0},{"cached":true,"dur":6.0,"hash":"3d9eee13511b83a00023202c6f9f3e36aefe50d35a956efde1f50440f3864273","id":"s08-close","kind":"close","segment":"s08-close-3d9eee13511b.mp4","segment_sha256":"84deb9cacb7c697165b289d66f54c3517ec4a15afe65542ec5f90279de238a22","start":59.0}]},"1x1":{"render":{"audio":{"file":"product-bed-25s.m4a","sha256":"c95e9ad903503256fdd82354aba9557af1f2b853f488bca4e54bf39ff295e09f"},"duration_s":25.0,"output":"film-1x1.mp4","output_sha256":"f1d13dc2fdb9a24375e6ebc59f70ed2d911e7455f7cc9f6a2e168b7316766e7d","proxy":{"bytes":396661,"file":"proxy-1x1.mp4","sha256":"5683bb83a2ad93f2605211e2e7b5e733751aad653d4a93f8f93d84e778b4b8f6"}},"timeline":[{"cached":true,"dur":4.0,"hash":"f283fb8aa47c8cf2915393ff1e64eee4035c8fc0e083c7cc4e7e4f7441004281","id":"c01-hook","kind":"hook","segment":"c01-hook-f283fb8aa47c.mp4","segment_sha256":"67ce2bf6f41dfbc2788e118d54d42ede5fa7e10dda2fc5dec9de4476f3d7854f","start":0.0},{"cached":true,"dur":6.0,"hash":"a4f068ea87c24da25da2b5ff25d2ab88f426a57fe76dbc8cbef8890bd1e2a6e6","id":"c02-draft","kind":"draft","segment":"c02-draft-a4f068ea87c2.mp4","segment_sha256":"d33f7e6116d26207e2c23bd5ea782ff40074a757202917abb3195cbd51ac0acb","start":4.0},{"cached":true,"dur":7.0,"hash":"5d0781d625bd82542b1ffbcccd7166bc157017466eac54d250118a8d704c9c5a","id":"c03-approve","kind":"approve","segment":"c03-approve-5d0781d625bd.mp4","segment_sha256":"e4800b7616d3d401e23adfbb16068a05ad00c6188f6c8ac51b6ed5eacd3d27f1","start":10.0},{"cached":true,"dur":4.0,"hash":"04f0cc0920dad3d76310cd535340c6f56aa88ec2ebdec992cccda01f92a6151a","id":"c04-agents","kind":"agents","segment":"c04-agents-04f0cc0920da.mp4","segment_sha256":"44adc6d676d4c285ae391d15e6d2fb6ac3e394a0023019416d59fd3caf4b233c","start":17.0},{"cached":true,"dur":4.0,"hash":"1650265627961cc32d031aa7cfa61f309a44edb70b7ecdf90dea16c7664b2895","id":"c05-close","kind":"close","segment":"c05-close-165026562796.mp4","segment_sha256":"3e32dddb456baa2b332f0136a1c82dbce3a06e11acea151cda7c75e64bd93bc3","start":21.0}]},"9x16":{"render":{"audio":{"file":"product-bed-25s.m4a","sha256":"c95e9ad903503256fdd82354aba9557af1f2b853f488bca4e54bf39ff295e09f"},"duration_s":25.0,"output":"vertical-9x16.mp4","output_sha256":"0a528bac3ed9d5daa4a604fb64b7a30f4344328358a0b5d101929108d0e17a44","proxy":{"bytes":406203,"file":"proxy-9x16.mp4","sha256":"c2710d49d0df2765934f49171e0c79e6192bc8bc8ebc1c02df8bf2b68ee58871"}},"timeline":[{"cached":true,"dur":4.0,"hash":"3a624f9d91f70b3d4122045148bd626fee295a13679c8e4fabfa259972351e23","id":"c01-hook","kind":"hook","segment":"c01-hook-3a624f9d91f7.mp4","segment_sha256":"16d7e6e17ce0a5e6824f0213889099228b16356dc583e4f31d51d0fcbb4995fa","start":0.0},{"cached":true,"dur":6.0,"hash":"cb90c7063adcc4d4eb17d4f3dba854a5e58b42a06d052f54c099f52652b9c9f3","id":"c02-draft","kind":"draft","segment":"c02-draft-cb90c7063adc.mp4","segment_sha256":"c31316c19d9cd21b069faf3473fc12def6a618a8ee2e31d5a8a332331f688e6f","start":4.0},{"cached":true,"dur":7.0,"hash":"e095a9ada63824e520cde1ba1e485ca1ff5527c851f47a1f8b296ce60ae66227","id":"c03-approve","kind":"approve","segment":"c03-approve-e095a9ada638.mp4","segment_sha256":"19fd336d2b54041db6ef62ea3b4e8616edd35a9700b1ea682d01bf92217e0b12","start":10.0},{"cached":true,"dur":4.0,"hash":"f27100134c6d3d9efbe00bcab016df61a7bcfe7da84abea0a809d89193510204","id":"c04-agents","kind":"agents","segment":"c04-agents-f27100134c6d.mp4","segment_sha256":"b0f0a4eb1db3e472145a1e561b691f6e0957c6175c013c769b8fc304ed4c482c","start":17.0},{"cached":true,"dur":4.0,"hash":"eda9759d241ccb1a418b522e07413158162061ea130fc938be8c7dd54cf7be6d","id":"c05-close","kind":"close","segment":"c05-close-eda9759d241c.mp4","segment_sha256":"7b853662206a498203036805210da4dcd60b5688d277b9fcdc8c9dce79423fd5","start":21.0}]}}}


def layout(aspect: str) -> dict:
    """Placement per aspect. 9:16 keeps every text box and the card inside the adopted safe-zone bands (05-brand/safe-zones.json:
    y 288-1248, x 120-888 above y 840 and x 120-780 below it for captions; the card is the content, never a caption)."""
    if aspect == "16x9":
        return dict(tx=120, tw=700, kick_y=196, h_y=250, h_px=78, sup_px=30, card_x=930, card_y=90, fs=31, w_em=26.0, label_x=120, label_y=938, label_px=22,
                    tick_x=706, tick_y=938)
    if aspect == "1x1":
        return dict(tx=90, tw=900, kick_y=88, h_y=130, h_px=62, sup_px=28, card_x=190, card_y=404, fs=25, w_em=28.0, label_x=90, label_y=934, label_px=21,
                    tick_x=800, tick_y=934)
    return dict(tx=126, tw=700, kick_y=392, h_y=432, h_px=60, sup_px=28, card_x=120, card_y=712, fs=25, w_em=26.4, label_x=120, label_y=290, label_px=22,
                tick_x=120, tick_y=1320)


def toast_xy(aspect: str, L: dict, toast_w: int) -> tuple[int, int]:
    """16:9 floats the toast in the empty text column, half over the card edge. 9:16 and 1:1 straddle the card's top edge."""
    if aspect == "16x9":
        return L["card_x"] - toast_w + 36, 700
    return L["card_x"] + 28, L["card_y"] - 58


def scene_html(spec: dict, aspect: str, brand: dict, flags: dict, *, broll: str | None = None) -> str:
    A, L = ASPECTS[aspect], layout(aspect)
    W, H = A["w"], A["h"]
    kind, dur, sid = spec["kind"], float(spec["dur"]), spec["id"]
    vertical = aspect == "9x16"
    wide = aspect == "16x9"
    compact = not wide
    fs = L["fs"]
    cx, cy = L["card_x"], L["card_y"]
    card = ""
    extra = ""
    hl_state = None
    if kind == "inbox":
        card = list_card("ui", fs, cx, cy, L["w_em"], highlight=UI["customer"])
    elif kind == "thread":
        card = thread_card("ui", fs, cx, cy, L["w_em"], state="request", compact=compact)
    elif kind == "draft":
        card = thread_card("ui", fs, cx, cy, L["w_em"], state="draft", compact=compact)
        extra = toast("toast", fs, *toast_xy(aspect, L, 520), UI["toast_draft"], wide)
    elif kind == "approve":
        card = thread_card("ui", fs, cx, cy, L["w_em"], state="draft", compact=compact)
        extra = toast("toast", fs, *toast_xy(aspect, L, 520), UI["toast_approved"], wide)
    elif kind == "agents":
        card = agents_card("ui", fs, cx, cy, L["w_em"])
    elif kind == "phone":
        px = cx + int(fs * 6)
        card = phone_card("ui", fs, px if wide else cx, cy if not wide else 100)
    name_t, price_t = name_text(spec, flags), price_text(spec, flags)
    head_lines = 3 if wide else 2
    sup_top0 = L["h_y"] + int(L["h_px"] * 1.06 * head_lines) + 28
    pend_top = sup_top0 + int(2 * L["sup_px"] * 1.38) + 34
    close_html = ""
    if kind == "close":
        close_html = (f'<div id="pend" style="position:absolute;left:{L["tx"]}px;top:{pend_top}px;display:flex;gap:18px">'
                      f'<span class="mono" style="font-size:{L["label_px"] + 4}px;padding:14px 22px;border:1px solid var(--rule);border-radius:99px;color:var(--heading)">{esc(name_t)}</span>'
                      f'<span class="mono" style="font-size:{L["label_px"] + 4}px;padding:14px 22px;border:1px solid var(--rule);border-radius:99px;color:var(--heading)">{esc(price_t)}</span></div>')
    video = ""
    scrim = ""
    if kind == "hook" and broll:
        video = (f'<video id="bg" class="clip" src="{broll}" data-start="0" data-duration="{min(dur, 5):g}" data-track-index="0" muted playsinline '
                 f'style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;object-fit:cover"></video>')
        scrim = f'<div id="scrim" style="position:absolute;left:0;top:0;width:{W}px;height:{H}px;background:linear-gradient(90deg,rgba(5,5,5,.9) 0%,rgba(5,5,5,.72) 55%,rgba(5,5,5,.5) 100%)"></div>'
    seam_x, seam_y = (cx + 380 if wide else W // 2), (cy + 380 if wide else (cy + 300))
    seam = f'<div id="seam" class="seam" style="position:absolute;left:{seam_x - 520}px;top:{seam_y - 420}px;width:1040px;height:840px;opacity:.0"></div>'
    h1 = f'<div id="h1" style="position:absolute;left:{L["tx"]}px;top:{L["h_y"]}px;width:{L["tw"] if not vertical else 768}px;font-family:var(--font-display);font-weight:300;font-size:{L["h_px"]}px;line-height:1.04;letter-spacing:-.02em;color:var(--heading)">{em(spec["headline"])}</div>'
    kick = f'<div id="kick" class="mono" style="position:absolute;left:{L["tx"]}px;top:{L["kick_y"]}px;font-size:{L["label_px"] + 2}px;color:var(--accent)">{esc(spec["kicker"])}</div>'
    sup_top = L["h_y"] + int(L["h_px"] * 1.06 * (2 if not wide else 3)) + 28
    if kind == "hook":
        sup_top = L["h_y"] + int(L["h_px"] * 1.06 * (3 if wide else 2.4)) + 36
    sup = (f'<div id="sup" style="position:absolute;left:{L["tx"]}px;top:{sup_top}px;width:{L["tw"] if not vertical else 768}px;font-family:var(--font-body);font-weight:500;'
           f'font-size:{L["sup_px"]}px;line-height:1.38;color:var(--support)">{esc(spec["support"])}</div>')
    if kind == "close":
        sup_top2 = sup_top
    label = (f'<div id="label" class="mono" style="position:absolute;left:{L["label_x"]}px;top:{L["label_y"]}px;font-size:{L["label_px"]}px;line-height:1.5;color:var(--heading)">'
             f'<span style="border:1px solid var(--accent);border-radius:99px;padding:6px 16px;display:inline-block">{esc(LABEL_LINES[0])}</span>'
             f'<span style="display:block;margin-top:8px;color:var(--support)">{esc(LABEL_LINES[1])}</span></div>') if not vertical else (
             f'<div id="label" class="mono" style="position:absolute;left:{L["label_x"]}px;top:{L["label_y"]}px;font-size:{L["label_px"]}px;line-height:1.45;color:var(--heading)">'
             f'<span style="border:1px solid var(--accent);border-radius:99px;padding:5px 14px;display:inline-block">{esc(LABEL_LINES[0])}</span>'
             f'<span style="display:block;margin-top:6px;color:var(--support);font-size:{L["label_px"] - 2}px">{esc(LABEL_LINES[1])}</span></div>')
    hair = f'<div id="hair" style="position:absolute;left:{L["tx"]}px;top:{L["kick_y"] - 26 if not vertical else L["kick_y"] - 12}px;width:{80}px;height:2px;background:var(--accent)"></div>' if not vertical else ""
    tick = ""
    if spec.get("step"):
        tick = f'<div id="tick" class="mono" style="position:absolute;left:{L["tick_x"]}px;top:{L["tick_y"]}px;font-size:{L["label_px"]}px;color:var(--support)">{esc(spec["step"])}</div>'
        if vertical:
            tick = ""
    tl = timeline_js(spec, aspect, flags)

exec
/bin/zsh -lc "cat 03-pipelines/product/tests/test_gates.py && rg -n -i 'plant|hg7' 03-pipelines/product 07-outputs/acceptance-01/day01/seeded-tests.json | head -85" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
"""One negative test per gate of the product pipeline (the Sol review of P08): each gate must fail on the input it exists to refuse.
No network, no model, no spend. Slack is a fake reader. The ffmpeg tests use a synthetic clip and skip when ffmpeg is absent."""
from __future__ import annotations

import copy
import json
import os
import shutil
import subprocess
import tempfile
import time
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest import mock

from _lib.paths import engine_root
from gate import identity
from product import build, capture, checks, claims, fidelity, jevcheck, plan, procs, qc, revise, tick

REAL = engine_root()
OUT = REAL / plan.OUT_REL
HAVE_FFMPEG = shutil.which("ffmpeg") is not None and shutil.which("ffprobe") is not None
HAVE_SHIPPED = (OUT / "scenes.json").is_file() and (OUT / "manifest.json").is_file()
DEVIN = "U0BUD0MBFBN"


def by_id(rows):
    return {r["id"]: r for r in rows}


def shipped_doc() -> dict:
    return json.loads((OUT / "scenes.json").read_text())


def alive(pid: int) -> bool:
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    return True


class Procs(unittest.TestCase):
    """BLOCK 5 and WARN 7: HG4 environment and process-group kill."""

    def test_billed_keys_never_reach_a_child(self):
        with mock.patch.dict(os.environ, {"ANTHROPIC_API_KEY": "sk-test-not-real", "OPENAI_API_KEY": "sk-test-not-real", "MY_SECRET_TOKEN": "x"}):
            p = procs.run(["sh", "-c", 'echo "[${ANTHROPIC_API_KEY-unset}][${OPENAI_API_KEY-unset}][${MY_SECRET_TOKEN-unset}]"'], timeout=20)
        self.assertEqual(p.stdout.strip(), "[unset][unset][unset]")

    def test_a_timeout_kills_the_descendants_too(self):
        with tempfile.TemporaryDirectory() as t:
            pidfile = Path(t) / "grandchild.pid"
            with self.assertRaises(subprocess.TimeoutExpired):
                procs.run(["sh", "-c", f"sleep 300 & echo $! > {pidfile}; wait"], timeout=1)
            pid = int(pidfile.read_text().strip())
            for _ in range(40):
                if not alive(pid):
                    break
                time.sleep(0.1)
            self.assertFalse(alive(pid), "the grandchild survived the timeout")

    def test_env_argument_is_refused(self):
        with self.assertRaises(TypeError):
            procs.run(["true"], env={"A": "b"})

    def test_hg7_ocr_and_ffmpeg_go_through_procs(self):
        src = (Path(checks.__file__)).read_text()
        self.assertNotIn("subprocess.run(", src, "checks.py must start processes through procs only")


class CaptureDestination(unittest.TestCase):
    """BLOCK 6: capture refuses a destination that is not a demo, before any click."""

    def test_live_origin_is_refused(self):
        with mock.patch.object(capture, "demo_origins", return_value=[]):
            for url in ("https://app.example.com", "http://10.0.0.5:3000", "ftp://127.0.0.1", "not a url"):
                with self.assertRaises(capture.CaptureError, msg=url):
                    capture.check_destination(url)

    def test_loopback_and_listed_demo_origin_are_allowed(self):
        with mock.patch.object(capture, "demo_origins", return_value=["https://demo.example.com"]):
            self.assertEqual(capture.check_destination("http://127.0.0.1:3231/inbox"), "http://127.0.0.1:3231")
            self.assertEqual(capture.check_destination("https://demo.example.com/x"), "https://demo.example.com")
            with self.assertRaises(capture.CaptureError):
                capture.check_destination("https://demo.example.com.evil.test")

    def test_the_shipped_origin_list_is_empty(self):
        self.assertEqual(json.loads(capture.DEMO_ORIGINS_FILE.read_text())["approved"], [])

    def test_page_without_the_invented_tenant_is_refused_and_nothing_is_clicked(self):
        with mock.patch.object(capture, "fetch", return_value=(200, b"<html>Acme Real Customer Inbox</html>")), \
                mock.patch.object(capture, "ab", side_effect=AssertionError("clicked")):
            with self.assertRaises(capture.CaptureError) as cm:
                capture.run(out_dir=Path(tempfile.mkdtemp()), url="http://127.0.0.1:9", hyperframes=False)
            self.assertIn("invented tenant", str(cm.exception))

    def test_redirect_or_error_status_is_refused(self):
        with mock.patch.object(capture, "fetch", return_value=(302, b"")):
            with self.assertRaises(capture.CaptureError):
                capture.preflight("http://127.0.0.1:9")

    def test_demo_page_passes_and_records_the_served_build(self):
        html = f'<html>{capture.TENANT_MARKER} <script src="/_next/static/abc123XYZ789/_buildManifest.js"></script></html>'.encode()
        with mock.patch.object(capture, "fetch", return_value=(200, html)):
            pre = capture.preflight("http://127.0.0.1:9")
        self.assertEqual(pre["served_build_id"], "abc123XYZ789")
        self.assertEqual(len(pre["served_html_sha256"]), 64)


class MirrorTraversal(unittest.TestCase):
    """BLOCK 7: a mirrored path can never leave the mirror folder."""

    def test_safe_target_rejects_every_escape(self):
        with tempfile.TemporaryDirectory() as t:
            dest = Path(t) / "mirror"
            dest.mkdir()
            for bad in ("/_next/../../outside", "/_next/static/../../../x", "/_next/%2e%2e/x", "/_next/a%2Fb", "/other/x", "/_next//x",
                        "/_next/a\\b", "/_next/./x", "_next/x", "/_next/a\x00b"):
                self.assertIsNone(capture.safe_target(dest, bad), bad)
            ok = capture.safe_target(dest, "/_next/static/chunks/a.js")
            self.assertIsNotNone(ok)
            ok.relative_to(dest.resolve())

    def test_mirror_page_never_writes_outside_and_records_the_rejected_reference(self):
        with tempfile.TemporaryDirectory() as t:
            base = Path(t)
            dest = base / "mirror"
            html = '<html><script src="/_next/../../outside.js"></script><script src="/_next/static/ok.js"></script></html>'

            def fake_fetch(url, timeout=30):
                return 200, (html.encode() if url.endswith("/inbox") else b"console.log(1)")
            with mock.patch.object(capture, "fetch", side_effect=fake_fetch):
                capture.mirror_page("http://127.0.0.1:9", "/inbox", dest)
            self.assertFalse((base / "outside.js").exists())
            self.assertFalse((base.parent / "outside.js").exists())
            self.assertTrue((dest / "_next/static/ok.js").is_file())
            self.assertIn("/_next/../../outside.js", json.loads((dest / "rejected-refs.json").read_text()))


class FidelityDenominator(unittest.TestCase):
    """BLOCK 8: a missing receipt fails its behaviours and stays in the denominator."""

    def test_removing_receipts_cannot_raise_the_score(self):
        full = fidelity.evaluate()
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            shutil.copytree(REAL / capture.CAPTURE_REL, root / capture.CAPTURE_REL, ignore=shutil.ignore_patterns("hyperframes*", "mirror"))
            rp = root / capture.CAPTURE_REL / "receipts.json"
            rec = json.loads(rp.read_text())
            dropped = [r["state"] for r in rec["receipts"]][:3]
            rec["receipts"] = [r for r in rec["receipts"] if r["state"] not in dropped]
            rp.write_text(json.dumps(rec))
            ev = fidelity.evaluate(root)
        self.assertEqual(ev["behaviours_total"], full["behaviours_total"])
        self.assertLess(ev["behaviours_ok"], full["behaviours_ok"])
        self.assertTrue(any(s.get("problem") for s in ev["states"]))

    def test_build_problems_name_each_gap(self):
        self.assertTrue(fidelity.build_problems({}))
        good = {"git_head": "a" * 40, "served_build_id": "x1", "next_build_id": "x1", "served_html_sha256": "b" * 64, "source_clean": True}
        self.assertEqual(fidelity.build_problems(good), [])
        self.assertTrue(fidelity.build_problems({**good, "served_build_id": "other"}))
        self.assertTrue(fidelity.build_problems({**good, "source_clean": False}))
        self.assertTrue(fidelity.build_problems({**good, "served_html_sha256": None}))

    def test_source_evidence_needs_a_recorded_revision(self):
        self.assertFalse(fidelity.source_has("app/page.tsx", "x", None))
        self.assertFalse(fidelity.source_has("app/page.tsx", "x", "not-a-sha"))


class Timelines(unittest.TestCase):
    """WARN 3 and WARN 5: strict timelines, derived change sets, hook caption geometry."""

    def sc(self, *rows):
        return [{"id": i, "start": s, "dur": d} for i, s, d in rows]

    def test_timeline_problems(self):
        self.assertEqual(checks.timeline_problems(self.sc(("a", 0.0, 1.0), ("b", 1.0, 2.0)), "v1"), [])
        self.assertTrue(checks.timeline_problems([], "v1"))
        self.assertTrue(checks.timeline_problems(self.sc(("a", 0.0, 1.0), ("b", 1.5, 1.0)), "v1"))        # gap
        self.assertTrue(checks.timeline_problems(self.sc(("a", 0.0, 1.015)), "v1"))                        # not whole frames
        self.assertTrue(checks.timeline_problems([{"id": "a"}], "v1"))                                      # no start or dur

    def test_identity_checks_fail_when_the_report_has_problems_or_misses_the_changed_scene(self):
        rep = {"scenes": [{"id": "a", "frames": 30, "frames_v1": 30, "frames_v2": 30, "identical": True, "differing_frames": 0}], "problems": ["v2 film has 10 video frames; its timeline covers 30"]}
        rows = by_id(checks.identity_checks("16x9", rep, ["b"]))
        self.assertFalse(rows["16x9.v2-timeline"]["pass"])
        self.assertFalse(rows["16x9.v2-identical"]["pass"])
        self.assertFalse(rows["16x9.v2-changed"]["pass"])

    @unittest.skipUnless(HAVE_FFMPEG, "ffmpeg not installed")
    def test_a_truncated_or_mismatched_timeline_is_a_problem_not_a_shorter_comparison(self):
        with tempfile.TemporaryDirectory() as t:
            clip = Path(t) / "a.mp4"
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=red:s=64x64:r=30:d=2", "-c:v", "libx264", "-pix_fmt", "yuv420p", str(clip)], check=True)
            two = self.sc(("x", 0.0, 1.0), ("y", 1.0, 1.0))
            one = self.sc(("x", 0.0, 1.0))
            rep = checks.identity_report(clip, clip, two, one)
            self.assertTrue(rep["problems"])
            self.assertEqual(rep["scenes"], [])
            rows = by_id(checks.identity_checks("16x9", rep, ["y"]))
            self.assertFalse(rows["16x9.v2-timeline"]["pass"])
            short = checks.identity_report(clip, clip, self.sc(("x", 0.0, 1.0)), self.sc(("x", 0.0, 1.0)))
            self.assertTrue(any("video frames" in p for p in short["problems"]))

    def plan_pair(self):
        d1 = {"formats": {"16x9": {"scenes": [{"id": "a", "headline": "h"}, {"id": "b", "headline": "h"}]}}}
        return d1, copy.deepcopy(d1)

    def test_changed_set_is_derived_from_the_plans(self):
        d1, d2 = self.plan_pair()
        self.assertEqual(revise.changed_between(d1, d2), {"16x9": []})
        d2["formats"]["16x9"]["scenes"][1]["headline"] = "new"
        self.assertEqual(revise.changed_between(d1, d2), {"16x9": ["b"]})

    def test_mismatched_scene_lists_are_refused(self):
        d1, d2 = self.plan_pair()
        d2["formats"]["16x9"]["scenes"].pop()
        with self.assertRaises(revise.ReviseError):
            revise.changed_between(d1, d2)
        d3, d4 = self.plan_pair()
        d4["formats"]["1x1"] = d4["formats"].pop("16x9")
        with self.assertRaises(revise.ReviseError):
            revise.changed_between(d3, d4)

    def tsv(self, *words):
        head = "level\tpage_num\tblock_num\tpar_num\tline_num\tword_num\tleft\ttop\twidth\theight\tconf\ttext"
        return "\n".join([head] + [f"5\t1\t1\t1\t1\t{i}\t{x}\t{y}\t{w}\t{h}\t{c}\t{txt}" for i, (x, y, w, h, c, txt) in enumerate(words, 1)])

    def test_caption_words_are_parsed_and_noise_is_dropped(self):
        got = checks.parse_tsv_words(self.tsv((100, 400, 200, 50, 90, "Drawn"), (320, 400, 90, 50, 20, "noise"), (10, 10, 20, 20, 95, "a")))
        self.assertEqual([w["text"] for w in got], ["Drawn"])

    def test_caption_in_a_forbidden_band_is_a_violation(self):
        rects = checks.forbidden_rects("9x16")
        inside = checks.parse_tsv_words(self.tsv((300, 600, 300, 50, 90, "Centered")))
        outside_top = checks.parse_tsv_words(self.tsv((300, 40, 300, 50, 90, "Cropped")))
        self.assertEqual(checks.box_violations(inside, rects), [])
        self.assertTrue(checks.box_violations(outside_top, rects))
        self.assertGreaterEqual(len(checks.hook_sample_times(0.0, 5.0)), 4)

    def test_the_safe_zone_check_looks_at_hook_scenes(self):
        src = (Path(checks.__file__)).read_text()
        body = src[src.index("def safe_zone_check"):src.index("# ---- v2 frame identity")]
        self.assertIn("hook_geometry", body)
        self.assertNotIn('== "hook":\n            continue', body)


class ClaimsGate(unittest.TestCase):
    """BLOCK 1 and 2: the claims table is validated row by row, never by a text fragment."""

    @classmethod
    def setUpClass(cls):
        cls.doc = shipped_doc()
        cls.ev = fidelity.evaluate(REAL, docs=[cls.doc])
        cls.films = {"16x9": "a" * 64, "9x16": "b" * 64, "1x1": "c" * 64}
        with tempfile.TemporaryDirectory() as t:
            p = Path(t) / "claims.md"
            claims.write_md(p, cls.doc, cls.ev, [], 10, version="v1", films=cls.films)
            cls.text = p.read_text()

    def test_the_real_table_validates(self):
        self.assertEqual(claims.validate_md(self.text, self.doc, self.ev), [])

    def test_a_fragment_is_not_a_table(self):
        self.assertTrue(claims.validate_md("evidence ok\n- [x] reviewed\n", self.doc, self.ev))
        self.assertTrue(claims.validate_md(self.text[:len(self.text) // 2], self.doc, self.ev))

    def test_a_ticked_box_changes_nothing(self):
        ticked = self.text.replace("- [ ] Reviewed", "- [x] Reviewed")
        self.assertEqual(tick.body(ticked), tick.body(self.text))

    def test_a_changed_line_is_caught(self):
        self.assertIn("Saved as a draft first.", self.text)
        bad = self.text.replace("Saved as a draft first.", "You will double your bookings in a week.")
        self.assertTrue(claims.validate_md(bad, self.doc, self.ev))

    def test_an_unknown_claim_id_cannot_build(self):
        d = copy.deepcopy(self.doc)
        d["formats"]["16x9"]["scenes"][1]["claims"] = ["C99"]
        self.assertTrue(any("C99" in e for e in claims.validate_plan(d)))
        self.assertTrue(any("C99" in e or "differs" in e for e in claims.validate_md(self.text, d, self.ev)))

    def test_a_scene_with_no_claim_cannot_build(self):
        d = copy.deepcopy(self.doc)
        d["formats"]["16x9"]["scenes"][0]["claims"] = []
        self.assertTrue(claims.validate_plan(d))
        d2 = copy.deepcopy(self.doc)
        d2["formats"]["16x9"]["scenes"][0]["headline"] = "a | b"
        self.assertTrue(claims.validate_plan(d2))

    def test_failing_evidence_fails_the_row_even_when_the_file_says_yes(self):
        ev = copy.deepcopy(self.ev)
        for st in ev["states"]:
            for b in st.get("behaviours", []):
                b["ok"] = False
        self.assertTrue(claims.validate_md(self.text, self.doc, ev))

    def test_every_format_lists_its_own_lines(self):
        want = {(r["aspect"], r["scene"]) for r in claims.lines_of(self.doc)}
        for aspect, fmt in self.doc["formats"].items():
            for s in fmt["scenes"]:
                self.assertIn((aspect, s["id"]), want)


class TickGate(unittest.TestCase):
    """BLOCK 1: the human tick is a person's reply in the allowlisted Slack thread, bound to the film bytes and the claims."""

    TS = "1795000000.000100"

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = Path(self.tmp.name)
        for n, name in build.OUT_NAMES.items():
            (self.d / name).write_bytes(f"film {n}".encode())
        (self.d / "claims.md").write_text("# Claims\n\n| C01 | claim |\n\n" + tick.TICK_MARK + "\n\nOpen.\n- [ ] Reviewed\n")
        self.people = identity.load()
        self.req = tick.post_request(self.d, "v1", poster=lambda card: (True, self.TS))
        self.digest = self.req["digest"]
        self.now = datetime.fromtimestamp(float(self.TS) + 3600, timezone.utc)
        self.reply_ts = "1795000100.000200"

    def tearDown(self):
        self.tmp.cleanup()

    def reader(self, *replies):
        msgs = [{"ts": self.TS, "bot_id": "B1", "text": "card"}] + list(replies)
        return lambda channel, ts: msgs

    def human(self, text=None, user=DEVIN, **extra):
        return {"ts": self.reply_ts, "user": user, "text": text or f"approve {self.digest}", **extra}

    def apply(self, *replies, version="v1", now=None):
        return tick.apply(self.d, version, reader=self.reader(*replies), people=self.people, now=now or self.now)

    def test_a_posting_failure_is_an_error(self):
        with self.assertRaises(RuntimeError):
            tick.post_request(self.d, "v1", poster=lambda card: (False, None))

    def test_nothing_in_the_thread_records_nothing(self):
        ok, why = self.apply()
        self.assertFalse(ok)
        self.assertFalse((self.d / tick.TICK_NAME).exists())

    def test_a_person_in_people_json_approves_and_the_tick_verifies(self):
        ok, why = self.apply(self.human())
        self.assertTrue(ok, why)
        ok2, why2 = tick.verify(self.d, "v1", reader=self.reader(self.human()), people=self.people, now=self.now)
        self.assertTrue(ok2, why2)

    def test_replies_that_must_not_count(self):
        cases = {
            "unknown user": self.human(user="U0UNKNOWN99"),
            "a bot": self.human(bot_id="B2"),
            "an app": self.human(app_id="A1"),
            "wrong digest": self.human(text="approve 000000000000"),
            "edited": self.human(edited={"user": DEVIN, "ts": "1"}),
            "other subtype": self.human(subtype="channel_join"),
            "free text": self.human(text="looks good to me"),
        }
        for label, msg in cases.items():
            ok, _ = self.apply(msg)
            self.assertFalse(ok, label)
            self.assertFalse((self.d / tick.TICK_NAME).exists(), label)

    def test_a_later_reject_or_revoke_cancels_the_approval(self):
        later = dict(self.human(text=f"revoke {self.digest}"), ts="1795000200.000300")
        ok, _ = self.apply(self.human(), later)
        self.assertFalse(ok)

    def test_an_old_approval_is_refused_at_apply(self):
        ok, why = self.apply(self.human(), now=datetime.fromtimestamp(float(self.reply_ts), timezone.utc) + timedelta(hours=200))
        self.assertFalse(ok)
        self.assertIn("hours old", why)

    def test_changing_a_film_byte_voids_the_approval(self):
        self.assertTrue(self.apply(self.human())[0])
        (self.d / build.OUT_NAMES["1x1"]).write_bytes(b"film 1x1 revised")
        ok, why = tick.verify(self.d, "v1", reader=self.reader(self.human()), people=self.people, now=self.now)
        self.assertFalse(ok)
        self.assertIn("now", why)

    def test_changing_a_claim_line_voids_the_approval(self):
        self.assertTrue(self.apply(self.human())[0])
        (self.d / "claims.md").write_text((self.d / "claims.md").read_text().replace("| claim |", "| claim, reworded |"))
        self.assertFalse(tick.verify(self.d, "v1", reader=self.reader(self.human()), people=self.people, now=self.now)[0])

    def test_a_v1_tick_is_not_a_v2_tick(self):
        self.assertTrue(self.apply(self.human())[0])
        ok, why = tick.verify(self.d, "v2", reader=self.reader(self.human()), people=self.people, now=self.now)
        self.assertFalse(ok)
        self.assertIn("v1", why)

    def test_a_forged_tick_file_fails_without_the_reply(self):
        self.assertTrue(self.apply(self.human())[0])
        ok, _ = tick.verify(self.d, "v1", reader=self.reader(), people=self.people, now=self.now)       # the reply is gone from the thread
        self.assertFalse(ok)
        forged = {"schema": "product-tick-1", "version": "v1", "digest": self.digest, "request": {"channel": self.req["channel"], "ts": self.TS, "digest": self.digest},
                  "approval": {"person": "devin", "ts": self.reply_ts, "user": DEVIN}}
        (self.d / tick.TICK_NAME).write_text(json.dumps(forged))
        self.assertFalse(tick.verify(self.d, "v1", reader=self.reader(self.human(user="U0UNKNOWN99")), people=self.people, now=self.now)[0])

    def test_a_ticked_box_in_claims_md_is_never_read(self):
        (self.d / "claims.md").write_text((self.d / "claims.md").read_text().replace("- [ ]", "- [x]"))
        self.assertFalse(tick.verify(self.d, "v1", reader=self.reader(), people=self.people, now=self.now)[0])

    def test_an_unreadable_thread_fails_closed(self):
        def boom(channel, ts):
            raise RuntimeError("slack down")
        self.assertFalse(tick.apply(self.d, "v1", reader=boom, people=self.people, now=self.now)[0])


class JevEvidence(unittest.TestCase):
    """BLOCK 3: Jev evidence is rebuilt from the shipped files and the run log; a claim of `passed` proves nothing."""

    @classmethod
    def setUpClass(cls):
        cls.ev = json.loads((OUT / "jev.json").read_text()) if (OUT / "jev.json").is_file() else None

    def test_a_missing_or_wrong_schema_fails(self):
        self.assertTrue(jevcheck.validate({}))
        self.assertTrue(jevcheck.validate({"schema": "product-jev-1", "passed": True}))
        self.assertTrue(jevcheck.validate(None))

    @unittest.skipUnless(HAVE_SHIPPED, "no shipped outputs")
    def test_zero_pairs_with_passed_true_fails(self):
        forged = {"schema": jevcheck.SCHEMA, "passed": True, "total": 0, "consistent": 0, "versions": {}}
        probs = jevcheck.validate(forged, work=Path(tempfile.mkdtemp()))
        self.assertTrue(probs)
        self.assertTrue(any("no Jev pair" in p or "covers versions" in p for p in probs))

    @unittest.skipUnless(HAVE_SHIPPED and (OUT / "jev.json").is_file(), "no shipped jev.json")
    def test_dropping_the_pairs_of_a_version_fails(self):
        ev = copy.deepcopy(self.ev)
        for v in ev["versions"].values():
            v["pairs"] = []
        probs = jevcheck.validate(ev, work=Path(tempfile.mkdtemp()))
        self.assertGreaterEqual(len([p for p in probs if "no Jev pair" in p]), 6)

    @unittest.skipUnless(HAVE_SHIPPED and (OUT / "jev.json").is_file(), "no shipped jev.json")
    def test_a_film_changed_after_judging_fails(self):
        ev = copy.deepcopy(self.ev)
        ev["versions"]["v1"]["films"]["16x9"] = "0" * 64
        ev["versions"]["v1"]["pairs"] = []
        self.assertTrue(any("changed since Jev judged" in p for p in jevcheck.validate(ev, work=Path(tempfile.mkdtemp()))))

    @unittest.skipUnless(HAVE_SHIPPED and (OUT / "jev.json").is_file(), "no shipped jev.json")
    def test_other_receipts_fail(self):
        ev = copy.deepcopy(self.ev)
        ev["receipts_sha256"] = "0" * 64
        ev["versions"] = {}
        self.assertTrue(any("other capture receipts" in p for p in jevcheck.validate(ev, work=Path(tempfile.mkdtemp()))))

    def test_only_successful_product_jev_calls_in_the_log_count(self):
        def row(sha, **kw):
            base = {"event": "model_call", "status": "ok", "hosts": ["jev-mcp"], "pipeline": "product", "data": {"prompt_sha256": sha}}
            return json.dumps({**base, **kw})
        with tempfile.TemporaryDirectory() as t:
            p = Path(t) / "runs.jsonl"
            p.write_text("\n".join([row("good"), row("failed", status="error"), row("wronghost", hosts=["x"]), row("otherpipe", pipeline="stills"),
                                    row("wrongevent", event="other"), "not json {\"prompt_sha256\": jev-mcp"]) + "\n")
            self.assertEqual(jevcheck.logged_prompt_hashes(p), {"good"})
            self.assertEqual(jevcheck.logged_prompt_hashes(Path(t) / "missing.jsonl"), set())

    def test_the_prompt_hash_binds_the_image_and_the_options(self):
        labels = {"A": "one", "B": "two"}
        a = jevcheck.prompt_sha(jevcheck.ref_of("film", "1" * 64), labels)
        self.assertNotEqual(a, jevcheck.prompt_sha(jevcheck.ref_of("film", "2" * 64), labels))
        self.assertNotEqual(a, jevcheck.prompt_sha(jevcheck.ref_of("capture", "1" * 64), labels))
        self.assertNotEqual(a, jevcheck.prompt_sha(jevcheck.ref_of("film", "1" * 64), {"A": "one", "B": "changed"}))


@unittest.skipUnless(HAVE_SHIPPED, "no shipped outputs")
class MediaDeclarations(unittest.TestCase):
    """WARN 6: E4 compares what the manifest, rights and human list declare with the media the plan renders."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.v = Path(self.tmp.name)
        for n in ("manifest.json", "rights.json", "HUMAN-needed.json"):
            shutil.copy(OUT / n, self.v / n)
        self.doc = shipped_doc()

    def tearDown(self):
        self.tmp.cleanup()

    def rows(self, doc=None):
        return by_id(qc.media_checks("v1", self.v, doc or self.doc, REAL))

    def test_the_shipped_records_agree_with_the_media(self):
        r = self.rows()
        self.assertTrue(r["broll.job"]["pass"], r["broll.job"])
        self.assertTrue(r["build.fresh"]["pass"], r["build.fresh"])

    def test_a_footage_swap_with_the_old_declarations_fails(self):
        doc = copy.deepcopy(self.doc)
        clip = self.v / "assets" / "clip.mp4"
        clip.parent.mkdir()
        clip.write_bytes(b"footage bytes")
        for aspect, fmt in doc["formats"].items():
            for s in fmt["scenes"]:
                if s["kind"] == "hook":
                    s["footage"] = {"files": {a: "assets/clip.mp4" for a in doc["formats"]}}
        with mock.patch.object(plan, "hook_media", lambda spec, aspect: clip):
            r = by_id(qc.media_checks("v1", self.v, doc, self.v))
        self.assertFalse(r["broll.job"]["pass"])

    def test_a_manifest_that_names_other_media_fails(self):
        m = json.loads((self.v / "manifest.json").read_text())
        m["hook_media"][0]["sha256"] = "0" * 64
        (self.v / "manifest.json").write_text(json.dumps(m))
        self.assertFalse(self.rows()["broll.job"]["pass"])

    def test_rights_that_lose_the_job_fail(self):
        r = json.loads((self.v / "rights.json").read_text())
        r["job_ids"] = []
        (self.v / "rights.json").write_text(json.dumps(r))
        self.assertFalse(self.rows()["broll.job"]["pass"])

    def test_a_stale_scene_hash_fails(self):
        doc = copy.deepcopy(self.doc)
        doc["formats"]["16x9"]["timeline"][0]["hash"] = "0" * 64
        self.assertFalse(self.rows(doc)["build.fresh"]["pass"])

    def test_footage_adds_a_consent_item_and_its_own_manifest_inputs(self):
        foot = {"kind": "phone", "source_name": "clip.mp4", "source_sha256": "a" * 64}
        ids = {i["id"]: i for i in build.human_items("phone", foot)}
        self.assertIn("Consent", ids["H2"]["what"])
        stand_in = {i["id"]: i for i in build.human_items("internal_rehearsal", None)}
        self.assertNotIn("Consent", stand_in["H2"]["what"])


class CacheKeys(unittest.TestCase):
    """WARN 2: a font, template or renderer change, or a different length, can never be a cache hit."""

    def make_root(self, base: Path, font: bytes, template: bytes) -> Path:
        (base / plan.FONTS_REL).mkdir(parents=True)
        (base / plan.FONTS_REL / "a.woff2").write_bytes(font)
        (base / plan.TEMPLATE_REL).parent.mkdir(parents=True, exist_ok=True)
        (base / plan.TEMPLATE_REL).write_bytes(template)
        return base

    def test_render_deps_follow_font_template_and_renderer_bytes(self):
        with tempfile.TemporaryDirectory() as t:
            a = self.make_root(Path(t) / "a", b"font-1", b"tpl-1")
            b = self.make_root(Path(t) / "b", b"font-2", b"tpl-1")
            c = self.make_root(Path(t) / "c", b"font-1", b"tpl-2")
            d = self.make_root(Path(t) / "d", b"font-1", b"tpl-1")
            ha = plan.render_deps_hash(a)
            self.assertEqual(ha, plan.render_deps_hash(d))
            self.assertNotEqual(ha, plan.render_deps_hash(b))
            self.assertNotEqual(ha, plan.render_deps_hash(c))
            with mock.patch.object(plan, "HF", "hyperframes@9.9.9"):
                self.assertNotEqual(ha, plan.render_deps_hash(a))

    def test_scene_hash_includes_the_render_dependencies(self):
        spec = plan.default_scenes()["formats"]["16x9"]["scenes"][1]
        with mock.patch.object(plan, "render_deps_hash", return_value="x" * 64):
            h1 = plan.scene_hash(spec, "16x9")
        with mock.patch.object(plan, "render_deps_hash", return_value="y" * 64):
            h2 = plan.scene_hash(spec, "16x9")
        self.assertNotEqual(h1, h2)

    def test_the_audio_bed_recipe_follows_the_exact_length(self):
        self.assertEqual(build.bed_recipe(65.0), build.bed_recipe(65.0))
        self.assertNotEqual(build.bed_recipe(65.0), build.bed_recipe(65.4))


if __name__ == "__main__":
    unittest.main()
07-outputs/acceptance-01/day01/seeded-tests.json:110:        "seeded/planted-secret-frame.png",
07-outputs/acceptance-01/day01/seeded-tests.json:111:        "seeded/planted-secret-masked.png"
07-outputs/acceptance-01/day01/seeded-tests.json:170:      "mask_covers_planted_window": true,
07-outputs/acceptance-01/day01/seeded-tests.json:186:      "planted_window_s": [
07-outputs/acceptance-01/day01/seeded-tests.json:199:      "method": "a made-up candidate name is put in a temporary brand.json with name_approved false (the real file is never touched); the HG7 text scan, the OCR frame gate and QC rule 6 are run on planted text and a planted frame, plus clean controls",
07-outputs/acceptance-01/day01/seeded-tests.json:203:        "planted_findings": 2,
07-outputs/acceptance-01/day01/seeded-tests.json:204:        "planted_frames": 23
07-outputs/acceptance-01/day01/seeded-tests.json:206:      "planted_name": "Fieldwork Studio",
07-outputs/acceptance-01/day01/seeded-tests.json:212:      "rules_name_with_planted_caption": false,
07-outputs/acceptance-01/day01/seeded-tests.json:213:      "rules_name_with_planted_frame": false,
03-pipelines/product/qc.py:3:E1 film: container, loudness, on-screen label, safe zones, v2 frame identity, planted name and price, HG7 on frames.
03-pipelines/product/qc.py:4:E2 claims: claims.md rows and lines are validated against the plan and the evidence, HG7 is clean; the human approval is the engine's Slack carrier
03-pipelines/product/qc.py:117:    hg7f, n = plan.scan_scenes(doc)
03-pipelines/product/qc.py:122:           chk("claims.hg7", "E2", "HG7 clean on every string of the plan; every format valid", not hg7f and not fmt_errs and n > 0, f"{len(hg7f)} findings in {n} strings", "0", "; ".join((hg7f + fmt_errs)[:2]))]
03-pipelines/product/qc.py:149:        f, n = checks.hg7_frames(v, work / f"ocr-{aspect}")
03-pipelines/product/qc.py:150:        allc.append(chk(f"{aspect}.hg7-frames", "E1", "HG7 OCR gate clean on the shipped frames (no name, price or banned words)", not f and n > 0,
03-pipelines/product/qc.py:203:def run_check(*, skip_planted: bool = False, jev: bool = True, root: Path | None = None, tick_reader=None, people=None, runs_path: Path | None = None) -> dict:
03-pipelines/product/qc.py:226:    if not skip_planted:
03-pipelines/product/qc.py:227:        allc += checks.planted_checks(work / "planted", out / build.OUT_NAMES["16x9"])
03-pipelines/product/revise.py:5:`headline`, `support`, `kicker`, `ring` may be set. v2 is gated (validate, HG7) and rendered like v1, then compared with v1 frame by frame.
03-pipelines/product/tests/test_gates.py:68:    def test_hg7_ocr_and_ffmpeg_go_through_procs(self):
03-pipelines/product/cli.py:81:    res = qc.run_check(skip_planted=a.skip_planted, jev=not a.no_jev)
03-pipelines/product/cli.py:129:    p = sub.add_parser("check", help="container, loudness, label, safe zones, v2 identity, planted-name and planted-price gate, fidelity, Jev")
03-pipelines/product/cli.py:130:    p.add_argument("--skip-planted", action="store_true", help="skip the planted-clip render (slower proof)")
03-pipelines/product/PIPELINE.md:13:    bin/engine product claimcheck [--version v1|v2]   Sol (GPT-6.1 Sol) and Jev each judge every claim of claims.md against its evidence; a planted false claim (X99) must be rejected by both
03-pipelines/product/PIPELINE.md:16:    bin/engine product check [--skip-planted] [--no-jev] [--json]   the acceptance gates; exit 1 names the check that failed
03-pipelines/product/PIPELINE.md:25:| 4 gate | `plan.scan_scenes` over `06-templates/motion/_tools/hg7.py` | every string that can reach a frame, brand flags | refuses the build on a name or price while `name_approved` or `price_approved` is false | engine | none |
03-pipelines/product/PIPELINE.md:34:| 12 check | `product/qc.py`, `product/checks.py` | the shipped files | container, loudness, label, safe zone, HG7 on frames, v2 identity, planted name and price, fidelity, Jev, E4 job | engine | none |
03-pipelines/product/PIPELINE.md:39:- Name and price (HG7): `name_approved` and `price_approved` in `05-brand/brand.json` are false. Frames show NAME PENDING
03-pipelines/product/PIPELINE.md:40:  and PRICE PENDING. The text gate refuses a planted name or price before any render; the OCR gate reads shipped frames.
03-pipelines/product/claims.py:3:Rules come from 05-brand/claims.md. The machine half (banned phrases, price patterns, withheld name) is the HG7 scan in
03-pipelines/product/claims.py:28:    ("2", "No result promises", "No revenue, ranking, time or growth wording. HG7 scan clean."),
03-pipelines/product/claims.py:48:def write_md(path: Path, doc: dict, ev: dict, hg7_findings: list[str], scanned: int, *, version: str = "v1", films: dict[str, str] | None = None) -> dict:
03-pipelines/product/claims.py:66:    L += ["## Machine gate (HG7)", "",
03-pipelines/product/claims.py:68:          f"- Findings: {len(hg7_findings)}" + ("" if not hg7_findings else " : " + "; ".join(hg7_findings[:5])),
03-pipelines/product/claims.py:69:          "- Name flag `name_approved`: false. Price flag `price_approved`: false. A planted name or price fails the gate (`engine product check` proves it on a planted clip).", ""]
03-pipelines/product/plan.py:1:"""Scene plans for the product film (Path A), the hash of a scene, and the HG7 text gate.
03-pipelines/product/plan.py:126:def scan_scenes(doc: dict, brand_path: Path | None = None, hg7=None) -> tuple[list[str], int]:
03-pipelines/product/plan.py:127:    """HG7 on every string that can reach a frame. Returns (findings, strings scanned)."""
03-pipelines/product/plan.py:129:    hg7 = hg7 or load_hg7()
03-pipelines/product/plan.py:131:    policy = hg7.load_policy(brand_path, brand_path.parent / "claims.md")
03-pipelines/product/plan.py:139:            for k in ("name", "price", "planted"):   # fields no template draws but a plan could try to smuggle in
03-pipelines/product/plan.py:142:    return hg7.scan_texts(pairs, policy), len(pairs)
03-pipelines/product/plan.py:145:def load_hg7():
03-pipelines/product/plan.py:146:    path = engine_root() / "06-templates/motion/_tools/hg7.py"
03-pipelines/product/plan.py:147:    spec = importlib.util.spec_from_file_location("hg7_product", path)
03-pipelines/product/tests/test_claimcheck.py:1:"""Claim check: Sol and Jev must both find each claim of claims.md supported, and both must reject the planted false claim.
03-pipelines/product/checks.py:288:# ---- HG7 on the shipped frames, and the planted-name self-test ---------------------------------
03-pipelines/product/checks.py:289:def ocr_gate(video: Path, policy, hg7, every_s: float = 2.0, workdir: Path | None = None) -> tuple[list[str], int]:
03-pipelines/product/checks.py:290:    """HG7 on rendered frames, with every ffmpeg and tesseract call going through `procs` (cleaned environment, timeouts).
03-pipelines/product/checks.py:312:        out += hg7.scan_text(txt, policy, f"frame at {i * every_s:g}s")
03-pipelines/product/checks.py:316:def hg7_frames(video: Path, work: Path, every_s: float = 2.0) -> tuple[list[str], int]:
03-pipelines/product/checks.py:317:    hg7 = plan.load_hg7()
03-pipelines/product/checks.py:319:    policy = hg7.load_policy(brand, brand.parent / "claims.md")
03-pipelines/product/checks.py:320:    return ocr_gate(video, policy, hg7, every_s, workdir=work)
03-pipelines/product/checks.py:323:def planted_brand(dest: Path) -> Path:
03-pipelines/product/checks.py:334:PLANTED_HTML = """<!doctype html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=1280, height=720">
03-pipelines/product/checks.py:344:def planted_clip(work: Path) -> Path:
03-pipelines/product/checks.py:345:    """A 2 s clip that draws a planted candidate name and a price, rendered by the same renderer."""
03-pipelines/product/checks.py:347:    proj = work / "planted-proj"
03-pipelines/product/checks.py:352:    (proj / "index.html").write_text(PLANTED_HTML)
03-pipelines/product/checks.py:354:    (proj / "meta.json").write_text(json.dumps({"id": "planted", "name": "planted self-test"}))
03-pipelines/product/checks.py:355:    out = work / "planted.mp4"
03-pipelines/product/checks.py:358:        raise render.RenderError("planted clip render failed: " + (p.stdout + p.stderr)[-300:])
03-pipelines/product/checks.py:362:def planted_checks(work: Path, clean_video: Path | None = None) -> list[dict]:
03-pipelines/product/checks.py:363:    """The gate must FAIL a planted name and a planted price while the approved flags are false, and pass a clean frame.
03-pipelines/product/checks.py:366:    hg7 = plan.load_hg7()
03-pipelines/product/checks.py:368:    brand_path = planted_brand(work / "brand-planted" / "brand.json")
03-pipelines/product/checks.py:370:    doc["formats"]["16x9"]["scenes"][0]["planted"] = "Halcyon Ledger, only $49 a month"
03-pipelines/product/checks.py:371:    text_findings, _ = plan.scan_scenes(doc, brand_path=brand_path, hg7=hg7)
03-pipelines/product/checks.py:374:    clip = planted_clip(work)
03-pipelines/product/checks.py:375:    policy = hg7.load_policy(brand_path, brand_path.parent / "claims.md")
03-pipelines/product/checks.py:376:    ocr_findings, n = ocr_gate(clip, policy, hg7, 1.0, workdir=work / "planted-ocr")
03-pipelines/product/checks.py:386:    out = [chk("planted.text-name", "E1", "planted name fails the text gate while name_approved is false", name_hit, "gate failed it" if name_hit else "gate passed it", "fail"),
03-pipelines/product/checks.py:387:           chk("planted.text-price", "E1", "planted price fails the text gate while price_approved is false", price_hit, "gate failed it" if price_hit else "gate passed it", "fail"),
03-pipelines/product/checks.py:388:           chk("planted.ocr-name", "E1", "planted name fails the OCR gate on rendered frames", ocr_name, f"{len(ocr_findings)} findings in {n} frames", "fail"),
03-pipelines/product/checks.py:389:           chk("planted.ocr-price", "E1", "planted price fails the OCR gate on rendered frames", ocr_price, f"{len(ocr_findings)} findings in {n} frames", "fail"),
03-pipelines/product/checks.py:390:           chk("planted.template-withholds", "E1", "template draws NAME PENDING and PRICE PENDING while the flags are false, and the value when true",
03-pipelines/product/checks.py:393:        cf, cn = hg7_frames(clean_video, work / "clean-ocr")
03-pipelines/product/checks.py:394:        out.append(chk("planted.control-clean", "E1", "the shipped film passes the same OCR gate (control)", not cf and cn > 0, f"{len(cf)} findings in {cn} frames", "0 findings", "; ".join(cf[:2])))
03-pipelines/product/claimcheck.py:10:Both calls also carry a planted control claim that the evidence contradicts. Sol must call it unsupported and Jev must put it below 0.5,
03-pipelines/product/claimcheck.py:134:    """The planted claim: the same evidence as C05 (nothing sends until a person says yes) contradicts it."""
03-pipelines/product/claimcheck.py:255:               "note": ("Claims pass only when Sol says 'supported' and Jev gives 0.5 or more. The planted control X99 contradicts the evidence: "
03-pipelines/product/claimcheck.py:354:                probs.append(f"{version}/{cid}: the planted false claim was not rejected (Sol {sv.get('verdict')}, Jev {p})")
03-pipelines/product/tests/test_product.py:124:    def test_shipped_plan_is_clean_under_hg7(self):

exec
/bin/zsh -lc "jq '{keys:keys,first:(.receipts[0]//.states[0])}' 07-outputs/acceptance-01/product/capture/receipts.json && tail -9 07-outputs/acceptance-01/product/claims.md && cat 07-outputs/acceptance-01/product/capture/dom/approved-queued.txt | head -40" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "rg -i 'broll|b-roll|inspection beam' data/runs.jsonl data/_rehearsal/runs.jsonl data/judgements.jsonl data/assets.jsonl | cut -c1-1150 | head -45 && jq '.versions.v1.pairs[0]' 07-outputs/acceptance-01/product/jev.json && jq '{claims:.claims[0],sol:.sol.output|tostring|.[:900]}' 07-outputs/acceptance-01/product/claimcheck.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{
  "keys": [
    "build",
    "failed_receipts",
    "preflight",
    "receipts",
    "schema",
    "seconds",
    "source",
    "tool",
    "url",
    "viewports"
  ],
  "first": {
    "action": "open /",
    "at": "2026-11-19T16:41:22Z",
    "build": {
      "adapter": "in-memory demo adapter (fictional tenant)",
      "git_head": "638a492cc21275791decf473a742d346b67af1dd",
      "next_build_id": "26a948cc7097",
      "repo": "zs-business/apps/dashboard",
      "served_build_id": "26a948cc7097",
      "served_html_sha256": "f309607be102e8f227efc687bc1bfd1ec1640a63f184c3d4d98a19931c51583e",
      "source_clean": true
    },
    "dom_sha256": "59936a86609682401a0be968717ec78b37dcfe670ff4d8162500b5efd30a4411",
    "dom_text": "dom/home.txt",
    "expect": "Home|Today|Inbox",
    "observed_ok": true,
    "receipt_id": "R01",
    "screenshot": "shots/home.png",
    "screenshot_sha256": "4e41d75accc7613f9ee3c7f9cd727b072aacd61d0e055e8be279f905a82fe7dd",
    "state": "home",
    "url": "http://127.0.0.1:3231/",
    "viewport": "1440x900"
  }
}

## Human tick (E2)

Open. A person must read the table above against the film and approve it. Until then the film is not cleared to post.

An approval is a person's reply in the engine's Slack thread, not a box in this file: `engine product tick request` posts the card, a person named in `05-brand/people.json` replies `approve <digest>`, `engine product tick apply` records it in `claims-tick.json`, and `engine product check` re-reads the thread every time. The digest binds the three film files of this version and this table.

- Digest of this version: `8f8751af2ac0`
- [ ] Reviewed by a person (recorded in `claims-tick.json`; this box is never read by the check)
Inbox

Website requests and your replies, one thread per customer.

Transcripts
Conversations
LC
Linnea Castellanos
Just now
Hi Linnea, we have three sapphire halos set aside for your visit this week.
TL
Teo Lindqvist
8 h ago
No message
Website visitor
Needs review
MO
M. Okafor
Yesterday
Clasp keeps opening.
Website visitor
Needs review
NH
Noor Haddad
2 days ago
Hi Noor, we'd be glad to. We'll lay out hand and machine engraving samples for your consultation.
Needs reply
1 draft
CV
Celeste Vandermeer
2 days ago
Hi Celeste, I've set aside two emeralds that would suit a 3.5 mm band. Happy to show you whenever suits.
DM
Dashiell Moreau
3 days ago
Your watch band is resized and ready to collect any afternoon this week.
1 draft
MO
Marguerite Okafor
8 days ago

 succeeded in 0ms:
data/assets.jsonl:{"ai_generated": true, "bytes": 997147, "created_at": "2026-11-19T12:02:14.896Z", "id": "ast_7501ab0efcc7ac80ed0b", "idempotency_key": "sha256:b692585003dea0588c0cae9a74127bf37fc40757b7c33f1b8375aa4b58f73b74", "job_ids": ["25e3ae18-61c0-485d-85e1-00c825b1b83d"], "kind": "generative-broll", "licence": "Higgsfield generated output under the account's subscription terms; a person confirms commercial use before any public post", "path": "../../../zs-agent-business/marketing-engine/assets/generated/broll-01/clip.mp4", "rights_note": "Rights: inputs the text prompt only; source Higgsfield seedance_2_0 job 25e3ae18-61c0-485d-85e1-00c825b1b83d; licence Higgsfield subscription terms; scope internal b-roll for the Day 1 or product film; AI-generated, no person, no UI (Jev frame check passed)", "scope": "internal b-roll, no person, no UI", "sha256": "b692585003dea0588c0cae9a74127bf37fc40757b7c33f1b8375aa4b58f73b74", "source_url": "higgsfield:seedance_2_0 job 25e3ae18-61c0-485d-85e1-00c825b1b83d"}
data/runs.jsonl:{"created_at": "2026-11-19T11:59:00.833Z", "event": "start", "id": "run_a2e30bd13432a49b16e3", "idempotency_key": "stills-20261119T115900Z-42a6d0:broll:start", "pipeline": "stills", "rights_note": "internal record; no third-party material", "run_id": "stills-20261119T115900Z-42a6d0", "source_url": "internal:engine", "started_at": "2026-11-19T11:59:00.833Z", "status": "started", "step": "broll"}
data/runs.jsonl:{"created_at": "2026-11-19T12:02:11.364Z", "data": {"backend": "external", "prompt_chars": 610, "prompt_sha256": "81f050eebbf0440c5c53eab13cead34151b5565eed5b09236edda8b66dcf0552"}, "env_report": {"billed_keys_present": false, "external": true}, "event": "model_call", "hosts": ["jev-mcp"], "id": "run_54ca7b284041dcec3dde", "idempotency_key": "stills-20261119T115900Z-42a6d0:broll:call:1795089731364937000", "models": ["jev-1.14.0"], "pipeline": "stills", "rights_note": "internal record; no third-party material", "run_id": "stills-20261119T115900Z-42a6d0", "source_url": "internal:engine", "started_at": "2026-11-19T11:59:00.833Z", "status": "ok", "step": "broll"}
data/runs.jsonl:{"created_at": "2026-11-19T12:02:11.812Z", "data": {"backend": "external", "prompt_chars": 610, "prompt_sha256": "7054f1c66f4d9f8c8e86393a178dce68f0d5312caebda4b02d1a316fb64f7948"}, "env_report": {"billed_keys_present": false, "external": true}, "event": "model_call", "hosts": ["jev-mcp"], "id": "run_b927f8e853d2495d7aa7", "idempotency_key": "stills-20261119T115900Z-42a6d0:broll:call:[REDACTED:card]", "models": ["jev-1.14.0"], "pipeline": "stills", "rights_note": "internal record; no third-party material", "run_id": "stills-20261119T115900Z-42a6d0", "source_url": "internal:engine", "started_at": "2026-11-19T11:59:00.833Z", "status": "ok", "step": "broll"}
data/runs.jsonl:{"created_at": "2026-11-19T12:02:12.277Z", "data": {"backend": "external", "prompt_chars": 610, "prompt_sha256": "bbf2a44f00de1f5e05745b3a6a179ed38b0344104cf3f77e6bf49797f2503487"}, "env_report": {"billed_keys_present": false, "external": true}, "event": "model_call", "hosts": ["jev-mcp"], "id": "run_f7af598f4c9937527b9d", "idempotency_key": "stills-20261119T115900Z-42a6d0:broll:call:1795089732277891000", "models": ["jev-1.14.0"], "pipeline": "stills", "rights_note": "internal record; no third-party material", "run_id": "stills-20261119T115900Z-42a6d0", "source_url": "internal:engine", "started_at": "2026-11-19T11:59:00.833Z", "status": "ok", "step": "broll"}
data/runs.jsonl:{"created_at": "2026-11-19T12:02:12.804Z", "data": {"backend": "external", "prompt_chars": 610, "prompt_sha256": "c80494298a74d34f471f7dcbc4752d34bafea7ef945a7e7b5ab28e98359024c2"}, "env_report": {"billed_keys_present": false, "external": true}, "event": "model_call", "hosts": ["jev-mcp"], "id": "run_4771d724dfd7ce45ea90", "idempotency_key": "stills-20261119T115900Z-42a6d0:broll:call:[REDACTED:card]", "models": ["jev-1.14.0"], "pipeline": "stills", "rights_note": "internal record; no third-party material", "run_id": "stills-20261119T115900Z-42a6d0", "source_url": "internal:engine", "started_at": "2026-11-19T11:59:00.833Z", "status": "ok", "step": "broll"}
data/runs.jsonl:{"created_at": "2026-11-19T12:02:13.317Z", "data": {"backend": "external", "prompt_chars": 610, "prompt_sha256": "72ae02a8ea660bc0605ca0f67a207b8c7d97df2ae9d0ebcedb370cfd98405792"}, "env_report": {"billed_keys_present": false, "external": true}, "event": "model_call", "hosts": ["jev-mcp"], "id": "run_a5f00e9f7d34e542c01f", "idempotency_key": "stills-20261119T115900Z-42a6d0:broll:call:1795089733317430000", "models": ["jev-1.14.0"], "pipeline": "stills", "rights_note": "internal record; no third-party material", "run_id": "stills-20261119T115900Z-42a6d0", "source_url": "internal:engine", "started_at": "2026-11-19T11:59:00.833Z", "status": "ok", "step": "broll"}
data/runs.jsonl:{"created_at": "2026-11-19T12:02:14.906Z", "duration_s": 194.072, "event": "end", "finished_at": "2026-11-19T12:02:14.906Z", "id": "run_25f15ee4faa498b353c8", "idempotency_key": "stills-20261119T115900Z-42a6d0:broll:end", "pipeline": "stills", "rights_note": "internal record; no third-party material", "run_id": "stills-20261119T115900Z-42a6d0", "source_url": "internal:engine", "started_at": "2026-11-19T11:59:00.833Z", "status": "ok", "step": "broll"}
data/runs.jsonl:{"created_at": "2026-11-19T12:25:35.685Z", "event": "start", "id": "run_dd69f7d7e442c3b20f91", "idempotency_key": "stills-20261119T122535Z-39e2ab:broll:start", "pipeline": "stills", "rights_note": "internal record; no third-party material", "run_id": "stills-20261119T122535Z-39e2ab", "source_url": "internal:engine", "started_at": "2026-11-19T12:25:35.685Z", "status": "started", "step": "broll"}
data/runs.jsonl:{"created_at": "2026-11-19T12:25:37.946Z", "duration_s": 2.261, "event": "end", "finished_at": "2026-11-19T12:25:37.946Z", "id": "run_9f9fc64be54f5e21224f", "idempotency_key": "stills-20261119T122535Z-39e2ab:broll:end", "pipeline": "stills", "rights_note": "internal record; no third-party material", "run_id": "stills-20261119T122535Z-39e2ab", "source_url": "internal:engine", "started_at": "2026-11-19T12:25:35.685Z", "status": "ok", "step": "broll"}
data/runs.jsonl:{"created_at": "2026-11-19T12:32:16.380Z", "event": "start", "id": "run_879c9dee330f088eee67", "idempotency_key": "stills-20261119T123216Z-2b93a2:broll:start", "pipeline": "stills", "rights_note": "internal record; no third-party material", "run_id": "stills-20261119T123216Z-2b93a2", "source_url": "internal:engine", "started_at": "2026-11-19T12:32:16.380Z", "status": "started", "step": "broll"}
data/runs.jsonl:{"created_at": "2026-11-19T12:32:18.441Z", "duration_s": 2.061, "event": "end", "finished_at": "2026-11-19T12:32:18.441Z", "id": "run_24216f55d25f0fc2aef3", "idempotency_key": "stills-20261119T123216Z-2b93a2:broll:end", "pipeline": "stills", "rights_note": "internal record; no third-party material", "run_id": "stills-20261119T123216Z-2b93a2", "source_url": "internal:engine", "started_at": "2026-11-19T12:32:16.380Z", "status": "ok", "step": "broll"}
{
  "aspect": "16x9",
  "capture_file": "jev-frames/v1-16x9-s02-inbox-capture.png",
  "capture_ok": true,
  "capture_pick": "inbox-list",
  "capture_prob": 1.0,
  "capture_probabilities": {
    "agents": 0.0,
    "approved-queued": 0.0,
    "draft-saved": 0.0,
    "inbox-list": 1.0,
    "phone-inbox": 0.0,
    "thread-open": 0.0
  },
  "capture_prompt_sha256": "40ecd27f3789f65b9518bbcde56d5556dd369e49b59499de75479be52977115b",
  "capture_screenshot_sha256": "256051c1e29de224b4b1e6f07b7d49a2186a546fc76925286bcad185073f8c92",
  "capture_sha256": "371a16d1aeb5ef2bb04cf955ba40cf024f0cc5202dfbb2c3072d31681ecc2ca6",
  "consistent": true,
  "film_file": "jev-frames/v1-16x9-s02-inbox-film.png",
  "film_ok": true,
  "film_pick": "inbox-list",
  "film_prob": 1.0,
  "film_probabilities": {
    "agents": 0.0,
    "approved-queued": 0.0,
    "draft-saved": 0.0,
    "inbox-list": 1.0,
    "phone-inbox": 0.0,
    "thread-open": 0.0
  },
  "film_prompt_sha256": "d0d661eeb81de7caf488300f862fa97d795ab46fe777a03426bc75f5e57a117f",
  "film_sha256": "2bc0d353960d64037f666ae99de67d471985318215fdaf07e4e615ec3a6dba23",
  "frame_time_s": 12.1,
  "scene": "s02-inbox",
  "scene_hash": "7cb0bd7710b838cf8014aaf4b4bce8b595ea9926cdba1e77573f9d00eddd3bc6",
  "segment_sha256": "7801a22629460514ee2428b5dd7fd3ecf92f153db2dc425ef65a0324f4a6f284",
  "state": "inbox-list",
  "true_option": "opt2"
}
{
  "claims": {
    "claim": "A customer asks; a person decides whether the reply goes to them: approve and queue it, or discard it.",
    "control": false,
    "id": "C01",
    "jev_p_supported": 0.7,
    "lines": [
      "A customer asks. A person decides.",
      "Drawn from real captures of the pilot build."
    ],
    "ok": true,
    "sol": {
      "reason": "B04 shows the request; B08 offers discard or approval; B10 confirms queueing; B14 requires owner approval. Capture receipts support the provenance.",
      "verdict": "supported"
    }
  },
  "sol": "[\n  {\"id\":\"C01\",\"verdict\":\"supported\",\"reason\":\"B04 shows the request; B08 offers discard or approval; B10 confirms queueing; B14 requires owner approval. Capture receipts support the provenance.\"},\n  {\"id\":\"C02\",\"verdict\":\"supported\",\"reason\":\"B03 explicitly states that website requests and replies share one thread per customer; B01 shows the conversation list.\"},\n  {\"id\":\"C03\",\"verdict\":\"supported\",\"reason\":\"B04 shows the customer's request, and B05 shows the booked showroom visit within the thread.\"},\n  {\"id\":\"C04\",\"verdict\":\"supported\",\"reason\":\"B07 establishes draft status; B08 and B09 state that approval queues the reply for email delivery.\"},\n  {\"id\":\"C05\",\"verdict\":\"supported\",\"reason\":\"B09 requires approval to queue the draft; R05 records one approval click; B10 and B12 confirm queueing without claiming delivery.\"},\n  {\"id\":\"C06\",\"verdict\":\"supported\",\"reason\":\"B13 says helpers "
}

exec
/bin/zsh -lc "jq '.covers|keys,.[keys[0]]' 07-outputs/acceptance-01/stills/jev.json && jq '.files|type,keys' 07-outputs/acceptance-01/stills/audit.json && rg -n 'crop|nearest|resize|thumb' 03-pipelines/stills/jevcheck.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
[
  "cover-01.png",
  "cover-02.png",
  "cover-03.png"
]
{
  "event": {
    "choice": "opt4",
    "options": {
      "opt1": "The first three builds passed review with no problems.",
      "opt2": "A second AI found 14 problems in one build.",
      "opt3": "A person found 45 problems in the first three builds.",
      "opt4": "A second AI reviewed the first three builds and found 45 problems.",
      "opt5": "A second AI fixed 45 problems in the first three builds."
    },
    "passed": true,
    "probabilities": {
      "opt1": 0.0,
      "opt2": 0.0,
      "opt3": 0.01,
      "opt4": 0.99,
      "opt5": 0.0,
      "unreadable": 0.0
    },
    "probability": 0.99,
    "question_sha256": "61d859fd32c1668dd34fb0327a499ba67b792b3d9cb3094b3607c13eddf86f4f",
    "read": "A second AI reviewed the first three builds and found 45 problems.",
    "sent_sha256": "2454cb9a1941b670ff88246c40dd2e7b6d1d19f272a0dcbf5a3b93c38bc2c1fa",
    "true_label": "opt4",
    "variant": "180x320"
  },
  "png_sha256": "417e04d853d705b957b0520e23efe5163b32f6f203de699122704470700973d0",
  "readback": {
    "180x320": {
      "choice": "opt1",
      "file": "readback/cover-01-180x320.png",
      "options": {
        "opt1": "45 problems found",
        "opt2": "45 problems fixed",
        "opt3": "4 problems found",
        "opt4": "14 problems found",
        "opt5": "54 problems found",
        "opt6": "45 problems solved"
      },
      "passed": true,
      "probabilities": {
        "opt1": 1.0,
        "opt2": 0.0,
        "opt3": 0.0,
        "opt4": 0.0,
        "opt5": 0.0,
        "opt6": 0.0,
        "unreadable": 0.0
      },
      "probability": 1.0,
      "question_sha256": "4f4a83424fd637f3a8d9ce49c1c0ad0c722c0f2e6532d4a037fc725d9239f7f9",
      "read": "45 problems found",
      "sent_file": "readback/cover-01-180x320-x2.png",
      "sent_sha256": "2454cb9a1941b670ff88246c40dd2e7b6d1d19f272a0dcbf5a3b93c38bc2c1fa",
      "sent_size": [
        360,
        640
      ],
      "true_label": "opt1",
      "variant": "180x320",
      "what": "the whole 1080x1920 cover scaled to 180x320"
    },
    "thumb160": {
      "choice": "opt1",
      "file": "readback/cover-01-thumb160.png",
      "options": {
        "opt1": "45 problems found",
        "opt2": "45 problems fixed",
        "opt3": "4 problems found",
        "opt4": "14 problems found",
        "opt5": "54 problems found",
        "opt6": "45 problems solved"
      },
      "passed": true,
      "probabilities": {
        "opt1": 1.0,
        "opt2": 0.0,
        "opt3": 0.0,
        "opt4": 0.0,
        "opt5": 0.0,
        "opt6": 0.0,
        "unreadable": 0.0
      },
      "probability": 1.0,
      "question_sha256": "0fb9dd52461e9c48462bdc095ad86984c5aa28b620e12616105d5e60cb53bb15",
      "read": "45 problems found",
      "sent_file": "readback/cover-01-thumb160-x2.png",
      "sent_sha256": "6d548ff2f5736923cf5d2b01dad56e8124ddbef4fb22cf5ec2188d45faeabc8b",
      "sent_size": [
        320,
        400
      ],
      "true_label": "opt1",
      "variant": "thumb160",
      "what": "the centre 1080x1350 crop (the 3:4 profile-grid view) scaled to 160x200"
    }
  },
  "title": "45 problems found"
}
"object"
[
  "cover-01.png",
  "cover-02.png",
  "cover-03.png",
  "slide-01.png",
  "slide-02.png",
  "slide-03.png",
  "slide-04.png",
  "slide-05.png",
  "slide-06.png"
]
1:"""engine stills jev: Jev reads each cover title back at 180x320 and as a 160 px thumbnail, and judges every alt text.
28:    "180x320": {"small": (180, 320), "crop": None, "what": "the whole 1080x1920 cover scaled to 180x320"},
29:    "thumb160": {"small": (160, 200), "crop": (0, 285, 1080, 1350),
30:                 "what": "the centre 1080x1350 crop (the 3:4 profile-grid view) scaled to 160x200"},
55:        return jevlib.resize_png(png, rb / f"{Path(name).stem}-alt.png", 756, 1344, flags="area")
63:    small = jevlib.resize_png(png, rb_dir / f"{stem}-{variant}.png", w, h, crop=spec["crop"], flags="area")
64:    sent = jevlib.resize_png(small, rb_dir / f"{stem}-{variant}-x2.png", w * 2, h * 2, flags="bicubic")

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import json, subprocess as sp
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
base=Path(\"07-outputs/acceptance-01/product\")
formats=json.loads((base/\"scenes.json\").read_bytes())[\"formats\"]
def result(kv):
 k,v=kv
 p=base/v[\"render\"][\"output\"]
 paths=[p,base/\"v2\"/p.name]
 runs=[]
 for f in paths:
  def run(args): return sp.run(args,stdout=sp.PIPE,stderr=sp.PIPE,check=True)
  streams=json.loads(run([\"ffprobe\",\"-v\",\"error\",\"-show_streams\",\"-show_format\",\"-of\",\"json\",str(f)]).stdout)
  video,audio=streams[\"streams\"]
  packets=json.loads(run([\"ffprobe\",\"-v\",\"error\",\"-select_streams\",\"v\",\"-show_packets\",\"-show_entries\",\"packet=duration_time\",\"-of\",\"json\",str(f)]).stdout)[\"packets\"]
  m=run([\"ffmpeg\",\"-nostdin\",\"-nostats\",\"-hide_banner\",\"-i\",str(f),\"-map\",\"0:a:0\",\"-af\",\"loudnorm=I=-14:TP=-1:LRA=11:print_format=json\",\"-f\",\"null\",\"-\"]).stderr.decode()
  loud=json.loads(m[m.rindex(\"{\"):m.rindex(\"}\")+1])
  print(f, [video[x] for x in [\"codec_name\",\"profile\",\"width\",\"height\",\"pix_fmt\",\"avg_frame_rate\",\"bit_rate\",\"nb_frames\"]],audio[\"codec_name\"],audio[\"sample_rate\"],streams[\"format\"][\"duration\"],streams[\"format\"][\"bit_rate\"],set(q[\"duration_time\"] for q in packets),loud[\"input_i\"],loud[\"input_tp\"],flush=True)
  data=run([\"ffmpeg\",\"-v\",\"error\",\"-nostdin\",\"-threads\",\"3\",\"-i\",str(f),\"-map\",\"0:v:0\",\"-an\",\"-threads\",\"2\",\"-f\",\"framemd5\",\"-\"]).stdout.splitlines()
  runs.append([x.rsplit(b\",\",1)[-1].strip() for x in data if not x.startswith(b\"#\")])
 assert len(runs[0])==len(runs[1])==round(30*v[\"render\"][\"duration_s\"])
 for s in v[\"timeline\"]:
  a,b=round(s[\"start\"]*30),round((s[\"start\"]+s[\"dur\"])*30)
  print(k,s[\"id\"],\"different frames\",sum(x"'!=y for x,y in zip(runs[0][a:b],runs[1][a:b])),b-a,flush=True)
with ThreadPoolExecutor(3) as e: list(e.map(result,formats.items()))'"'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
/bin/zsh -lc "rg -n -i 'caption|safe.zone|two.pass|loudnorm' 03-pipelines/product/PIPELINE.md 06-templates/video/product-v1/README.md 03-pipelines/product/{music,qc}.py | head -110" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/product/qc.py:3:E1 film: container, loudness, on-screen label, safe zones, v2 frame identity, planted name and price, HG7 on frames.
03-pipelines/product/qc.py:148:        allc.append(checks.safe_zone_check(aspect, v, scenes, work=work / f"safe-{aspect}"))
03-pipelines/product/music.py:4:run: no random numbers, the score is a table in this file. It is then loudness-normalised in two passes to -14 LUFS
03-pipelines/product/music.py:126:    """ffmpeg loudnorm analysis (integrated LUFS, true peak, LRA, thresholds)."""
03-pipelines/product/music.py:128:                   f"loudnorm=I={TARGET_LUFS}:TP={TARGET_TP}:LRA=11:print_format=json", "-f", "null", "-"], timeout=300)
03-pipelines/product/music.py:135:    """Two-pass loudnorm to -14 LUFS / -1.5 dBTP, one AAC encode (48 kHz stereo, 192 kbps)."""
03-pipelines/product/music.py:137:    flt = (f"loudnorm=I={TARGET_LUFS}:TP={TARGET_TP}:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
06-templates/video/product-v1/README.md:18:- 9:16 keeps every text box and the card inside the adopted safe-zone bands; 16:9 and 1:1 inside 90 percent.
06-templates/video/product-v1/README.md:25:    bin/engine product check            container, loudness, label, safe zone, v2 identity, planted name and price
03-pipelines/product/PIPELINE.md:34:| 12 check | `product/qc.py`, `product/checks.py` | the shipped files | container, loudness, label, safe zone, HG7 on frames, v2 identity, planted name and price, fidelity, Jev, E4 job | engine | none |

exec
/bin/zsh -lc "rg -n -i 'hg7|plant|Halcyon Ledger' 08-audit/reviews/P08* | cut -c1-450 | head -65 && rg --files 03-pipelines | rg 'hg7|brand.gate|name.price' && ls 08-audit/reviews | rg -i 'p07|p08|stills|product'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
08-audit/reviews/P08-fixes.md:16:| 4 | `qc.py:73` v2 got no HG7 frame scan, safe-zone check, record-hash check or claims validation. | Real. | `qc.version_checks` runs the same artifact checks on v1 and v2 (ids prefixed `v2.`): container, loudness, label, safe zone, HG7 frames, record hash, media, fidelity, claims. | Check output: `v2.*.hg7-frames`, `v2.*.safezone`, `v2.claims.table`, `v2.broll.job` all PASS. |
08-audit/reviews/P08-fixes.md:17:| 5 | `checks.py:199` HG7 OCR ran ffmpeg and tesseract with the inherited environment (HG4). | Real. | All checks go through `procs` (cleaned env). `tick.post_request` was also moved to `procs.run`. | `Procs.test_billed_keys_never_reach_a_child`; `test_hg7_ocr_and_ffmpeg_go_through_procs` (no `subprocess.run(` in `checks.py`). |
08-audit/reviews/P08-sol.md:57:07-outputs/acceptance-01/product/ holds film-16x9.mp4 (45-75 s), vertical-9x16.mp4 (15-30 s), a 1:1 render, scenes.json, fidelity.md (at least three product states, each behaviour mapped to a capture, build ID and action receipt), claims.md and v2/; `engine product check` passes container and loudness checks, shows the on-screen label "simplified", confirms unaffected scenes in v2 are frame-identical to v1, and a pl
08-audit/reviews/P08-sol.md:59:## Rubric criteria: E1, E2, E3 (and E4 reuse), HG1-HG7 relation
08-audit/reviews/P08-sol.md:62:- E3 (1): Name and price render only when name_approved and price_approved are true in 05-brand/brand.json. Planted-name test (HG7) fails QC on the unapproved path. Canvas-made claims carry project ID, export receipt and tool trace, or the claim is absent. Method: CMD.
08-audit/reviews/P08-sol.md:64:- HG1 no path to publish (no post/publish call or scope). HG2 approvals bound to bytes. HG3 no secrets. HG4 no billed API (no api.anthropic.com / api.openai.com, no ANTHROPIC_API_KEY in child env). HG5 rights.json on every shipped asset. HG6 no generated person or product UI (recreated UI must be labelled simplified, built from real capture, not generated imagery). HG7 no unapproved name or price.
08-audit/reviews/P08-sol.md:71:- Planted name and price: text gate fails both; OCR gate fails both on rendered frames (4 findings in 2 frames); template shows NAME PENDING / PRICE PENDING while flags false. Control run: 0 findings in 33 frames.
08-audit/reviews/P08-sol.md:83:3. Test quality: do the 39 tests prove the done_when claims with real renders and measurements, or can they pass vacuously? Negative tests (planted name, planted price, flag true path, stale jev.json after film change, tampered hash, missing label, caption outside safe zone, v2 changing an unaffected scene, fidelity behaviour without capture, claims row without proof)? Does check.py pass when jev.json or claims.md i
08-audit/reviews/P08-sol.md:1105:    bin/engine product check [--skip-planted] [--no-jev] [--json]   the acceptance gates; exit 1 names the check that failed
08-audit/reviews/P08-sol.md:1114:| 4 gate | `plan.scan_scenes` over `06-templates/motion/_tools/hg7.py` | every string that can reach a frame, brand flags | refuses the build on a name or price while `name_approved` or `price_approved` is false | engine | none |
08-audit/reviews/P08-sol.md:1122:| 12 check | `product/qc.py`, `product/checks.py` | the shipped files | container, loudness, label, safe zone, HG7 on frames, v2 identity, planted name and price, fidelity, Jev, E4 job | engine | none |
08-audit/reviews/P08-sol.md:1127:- Name and price (HG7): `name_approved` and `price_approved` in `05-brand/brand.json` are false. Frames show NAME PENDING
08-audit/reviews/P08-sol.md:1128:  and PRICE PENDING. The text gate refuses a planted name or price before any render; the OCR gate reads shipped frames.
08-audit/reviews/P08-sol.md:1162:- Name and price: HG7. While `name_approved` or `price_approved` is false the frames say NAME PENDING and PRICE PENDING.
08-audit/reviews/P08-sol.md:1163:  Agents never edit those flags. A planted name or price must fail the gate (`engine product check` proves it).
08-audit/reviews/P08-sol.md:1175:planted name and price, fidelity and Jev all pass. Paste its tail as proof.
08-audit/reviews/P08-sol.md:1297:     3	E1 film: container, loudness, on-screen label, safe zones, v2 frame identity, planted name and price, HG7 on frames.
08-audit/reviews/P08-sol.md:1298:     4	E2 claims: every claim has proof and HG7 is clean; the human tick is reported as pending until a person gives it.
08-audit/reviews/P08-sol.md:1335:    41	def run_check(*, skip_planted: bool = False, jev: bool = True, root: Path | None = None) -> dict:
08-audit/reviews/P08-sol.md:1355:    61	        f, n = checks.hg7_frames(v, work / f"ocr-{aspect}")
08-audit/reviews/P08-sol.md:1356:    62	        allc.append(chk(f"{aspect}.hg7-frames", "E1", "HG7 OCR gate clean on the shipped frames (no name, price or banned words)", not f and n > 0,
08-audit/reviews/P08-sol.md:1372:    78	    # planted name and price
08-audit/reviews/P08-sol.md:1373:    79	    if not skip_planted:
08-audit/reviews/P08-sol.md:1374:    80	        allc += checks.planted_checks(work / "planted", out / build.OUT_NAMES["16x9"])
08-audit/reviews/P08-sol.md:1615:   194	# ---- HG7 on the shipped frames, and the planted-name self-test ---------------------------------
08-audit/reviews/P08-sol.md:1616:   195	def hg7_frames(video: Path, work: Path, every_s: float = 2.0) -> tuple[list[str], int]:
08-audit/reviews/P08-sol.md:1617:   196	    hg7 = plan.load_hg7()
08-audit/reviews/P08-sol.md:1619:   198	    policy = hg7.load_policy(brand, brand.parent / "claims.md")
08-audit/reviews/P08-sol.md:1620:   199	    f, n, _ = hg7.ocr_gate(video, policy, every_s, workdir=work)
08-audit/reviews/P08-sol.md:1624:   203	def planted_brand(dest: Path) -> Path:
08-audit/reviews/P08-sol.md:1628:   207	    b["name_candidates"] = ["Halcyon Ledger"]
08-audit/reviews/P08-sol.md:1635:   214	PLANTED_HTML = """<!doctype html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=1280, height=720">
08-audit/reviews/P08-sol.md:1640:   219	<div class="t" style="top:200px">Halcyon Ledger</div><div class="t" style="top:380px">Only $49 a month</div></div>
08-audit/reviews/P08-sol.md:1645:   224	def planted_clip(work: Path) -> Path:
08-audit/reviews/P08-sol.md:1646:   225	    """A 2 s clip that draws a planted candidate name and a price, rendered by the same renderer."""
08-audit/reviews/P08-sol.md:1648:   227	    proj = work / "planted-proj"
08-audit/reviews/P08-sol.md:1653:   232	    (proj / "index.html").write_text(PLANTED_HTML)
08-audit/reviews/P08-sol.md:1655:   234	    (proj / "meta.json").write_text(json.dumps({"id": "planted", "name": "planted self-test"}))
08-audit/reviews/P08-sol.md:1656:   235	    out = work / "planted.mp4"
08-audit/reviews/P08-sol.md:1659:   238	        raise render.RenderError("planted clip render failed: " + (p.stdout + p.stderr)[-300:])
08-audit/reviews/P08-sol.md:1663:   242	def planted_checks(work: Path, clean_video: Path | None = None) -> list[dict]:
08-audit/reviews/P08-sol.md:1664:   243	    """The gate must FAIL a planted name and a planted price while the approved flags are false, and pass a clean frame.
08-audit/reviews/P08-sol.md:1667:   246	    hg7 = plan.load_hg7()
08-audit/reviews/P08-sol.md:1669:   248	    brand_path = planted_brand(work / "brand-planted" / "brand.json")
08-audit/reviews/P08-sol.md:1671:   250	    doc["formats"]["16x9"]["scenes"][0]["planted"] = "Halcyon Ledger, only $49 a month"
08-audit/reviews/P08-sol.md:1672:   251	    text_findings, _ = plan.scan_scenes(doc, brand_path=brand_path, hg7=hg7)
08-audit/reviews/P08-sol.md:1675:   254	    clip = planted_clip(work)
08-audit/reviews/P08-sol.md:1676:   255	    policy = hg7.load_policy(brand_path, brand_path.parent / "claims.md")
08-audit/reviews/P08-sol.md:1677:   256	    ocr_findings, n, _ = hg7.ocr_gate(clip, policy, 1.0, workdir=work / "planted-ocr")
08-audit/reviews/P08-sol.md:1683:   262	    spec = {"kind": "close", "name": "Halcyon Ledger", "price": "$49"}
08-audit/reviews/P08-sol.md:1685:   264	    flags_true = dict(flags, name_approved=True, price_approved=True, name="Halcyon Ledger")
08-audit/reviews/P08-sol.md:1687:   266	    out = [chk("planted.text-name", "E1", "planted name fails the text gate while name_approved is false", name_hit, "gate failed it" if name_hit else "gate passed it", "fail"),
08-audit/reviews/P08-sol.md:1688:   267	           chk("planted.text-price", "E1", "planted price fails the text gate while price_approved is false", price_hit, "gate failed it" if price_hit else "gate passed it", "fail"),
08-audit/reviews/P08-sol.md:1689:   268	           chk("planted.ocr-name", "E1", "planted name fails the OCR gate on rendered frames", ocr_name, f"{len(ocr_findings)} findings in {n} frames", "fail"),
08-audit/reviews/P08-sol.md:1690:   269	           chk("planted.ocr-price", "E1", "planted price fails the OCR gate on rendered frames", ocr_price, f"{len(ocr_findings)} findings in {n} frames", "fail"),
08-audit/reviews/P08-sol.md:1691:   270	           chk("planted.template-withholds", "E1", "template draws NAME PENDING and PRICE PENDING while the flags are false, and the value when true",
08-audit/reviews/P08-sol.md:1692:   271	               withheld == ("NAME PENDING", "PRICE PENDING") and shown == ("Halcyon Ledger", "$49"), f"false: {withheld}; true: {shown}", "pending when false")]
08-audit/reviews/P08-sol.md:1694:   273	        cf, cn = hg7_frames(clean_video, work / "clean-ocr")
08-audit/reviews/P08-sol.md:1695:   274	        out.append(chk("planted.control-clean", "E1", "the shipped film passes the same OCR gate (control)", not cf and cn > 0, f"{len(cf)} findings in {cn} frames", "0 findings", "; ".join(cf[:2])))
08-audit/reviews/P08-sol.md:1925:     1	"""Scene plans for the product film (Path A), the hash of a scene, and the HG7 text gate.
08-audit/reviews/P08-sol.md:2048:   124	def scan_scenes(doc: dict, brand_path: Path | None = None, hg7=None) -> tuple[list[str], int]:
08-audit/reviews/P08-sol.md:2049:   125	    """HG7 on every string that can reach a frame. Returns (findings, strings scanned)."""
08-audit/reviews/P08-sol.md:2051:   127	    hg7 = hg7 or load_hg7()
08-audit/reviews/P08-sol.md:2053:   129	    policy = hg7.load_policy(brand_path, brand_path.parent / "claims.md")
08-audit/reviews/P08-sol.md:2061:   137	            for k in ("name", "price", "planted"):   # fields no template draws but a plan could try to smuggle in

exec
/bin/zsh -lc "jq 'keys,(.items//{}|keys)' 08-audit/acceptance-01/blind/still/carousel/pack/ballots/carbon.json && jq 'keys' 08-audit/acceptance-01/blind/still/carousel/pack/sealed/key.opened.json && jq '.covers|map_values({title,readback:(.readback|map_values([.read,.probability])),event:.event.read,p:.event.probability})' 07-outputs/acceptance-01/stills/jev.json && jq '.files[\"cover-01.png\"] | del(.text)' 07-outputs/acceptance-01/stills/audit.json | head -c 1800" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
[
  "family",
  "inputs_consumed",
  "items",
  "judge",
  "meta",
  "modality",
  "model",
  "pack_id",
  "pack_sha256",
  "ranking",
  "run_id"
]
[
  "A",
  "B",
  "C",
  "D",
  "E"
]
[
  "brief_sha256",
  "candidate_role",
  "items",
  "judge_pack_sha256",
  "kind",
  "labels",
  "modality",
  "pack_id",
  "roster",
  "seed",
  "type"
]
{
  "cover-01.png": {
    "title": "45 problems found",
    "readback": {
      "180x320": [
        "45 problems found",
        1.0
      ],
      "thumb160": [
        "45 problems found",
        1.0
      ]
    },
    "event": "A second AI reviewed the first three builds and found 45 problems.",
    "p": 0.99
  },
  "cover-02.png": {
    "title": "20 of 45 problems could break the build",
    "readback": {
      "180x320": [
        "20 of 45 problems could break the build",
        1.0
      ],
      "thumb160": [
        "20 of 45 problems could break the build",
        1.0
      ]
    },
    "event": "Twenty of the 45 problems could have broken the build.",
    "p": 1.0
  },
  "cover-03.png": {
    "title": "One fix needs a phone",
    "readback": {
      "180x320": [
        "One fix needs a phone",
        1.0
      ],
      "thumb160": [
        "One fix needs a phone",
        1.0
      ]
    },
    "event": "Of 45 fixes, one cannot be closed without a real phone.",
    "p": 0.99
  }
}
{
  "audit": {
    "blocks": [
      {
        "group": null,
        "overflow": false,
        "rect": [
          90,
          345,
          611,
          389
        ],
        "role": "kicker",
        "size": 44,
        "text": "SECOND AI REVIEW"
      },
      {
        "group": null,
        "overflow": false,
        "rect": [
          90,
          520,
          990,
          1420
        ],
        "role": "title",
        "size": 32,
        "text": "45 problems found"
      },
      {
        "group": null,
        "overflow": false,
        "rect": [
          90,
          1528,
          383,
          1572
        ],
        "role": "footer",
        "size": 44,
        "text": "BUILD LOG"
      }
    ],
    "decor": [],
    "fonts_loaded": [
      "Lyondisplay App normal",
      "Lyondisplay App italic",
      "Roboto Mono normal"
    ],
    "fonts_ok": true,
    "h": 1920,
    "pseudo": [],
    "runs": [
      {
        "alpha": 1,
        "color": "rgb(155, 155, 155)",
        "family": "Roboto Mono",
        "rect": [
          90,
          338,
          611,
          396
        ],
        "role": "kicker",
        "size": 44,
        "text": "Second AI review",
        "visible": true,
        "weight": "500"
      },
      {
        "alpha": 1,
        "color": "rgb(132, 125, 255)",
        "family": "Lyondisplay App",
        "rect": [
          90,
          403,
          488,
          1057
        ],
        "role": "title",
        "size": 540,
        "text": "45",
        "visible": true,
        "weight": "300"
      },
      {
        "alpha": 1,
        "color": "rgb(250, 250, 250)",
        "family": "Lyondisplay App",
        "rect": [
          90,
          969,
          875,
          1235
        ],
        "role": "ti
exec
/bin/zsh -lc "jq '.files[\"cover-01.png\"]|keys' 07-outputs/acceptance-01/stills/audit.json && cat 03-pipelines/stills/jevlib.py | sed -n '1,130p' && jq '{keys:keys,cal:.control|keys}' 07-outputs/acceptance-01/stills/jev.json && sed -n '270,290p' 06-templates/video/product-v1/template.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
[
  "audit",
  "height",
  "index",
  "kind",
  "sha256",
  "source",
  "width"
]
"""Jev (TypeSafe) calls for the stills pipeline: choice and yes/no questions about images, logged to the run log.

Jev takes PNG or JPEG with both sides from 280 to 1568 px and no EXIF. It judges; it never writes copy.
Every call goes through the `jev-decide` CLI (host `jev-mcp`) and is written to data/runs.jsonl.
"""
from __future__ import annotations

import json
import math
import random
import shutil
import subprocess
from pathlib import Path

from _lib import models

from . import procs

JEV_MODEL_LABEL = "jev-1.14.0"
JEV_KEYS = ("TYPESAFE_API_KEY",)   # the one approved vendor key `jev-decide` may read; no billed key is ever kept


class JevCallError(RuntimeError):
    pass


def ask(state: dict, questions: dict, images: dict[str, Path], *, step: str, handle=None, timeout: float = 90.0,
        runner=None, store=None) -> dict:
    """Return {"model", "answers": {qid: answer}}. `runner(payload_json) -> stdout` is for tests. `store` names the
    engine root whose run log receives the call (default: the real engine root; tests pass their own temp root)."""
    payload = json.dumps({"state": state, "questions": questions, "timeout": timeout,
                          "images": {k: str(v) for k, v in images.items()}})
    ok, err, doc = True, None, {}
    env_report = procs.child_env_report(JEV_KEYS)
    try:
        if runner is not None:
            raw = runner(payload)
        else:
            p, env_report = procs.clean_run(["jev-decide"], keep=JEV_KEYS, input=payload, timeout=timeout + 30)
            if p.returncode != 0:
                raise JevCallError(f"jev-decide exit {p.returncode}: {p.stderr.strip()[-200:]}")
            raw = p.stdout
        doc = json.loads(raw)
        if not isinstance(doc.get("answers"), dict):
            raise JevCallError("jev-decide returned no answers")
    except (JevCallError, ValueError, OSError, subprocess.TimeoutExpired) as exc:
        ok, err = False, f"{type(exc).__name__}: {exc}"
    models.record_external_call(host="jev-mcp", model=JEV_MODEL_LABEL, pipeline="stills", step=step,
                                prompt=json.dumps({"state": state, "questions": questions}), ok=ok, error=err,
                                handle=handle, env_report=env_report, store=store)
    if not ok:
        raise JevCallError(err or "jev failed")
    return doc


def shuffled_options(true_text: str, distractors: list[str], seed: str) -> tuple[dict[str, str], str]:
    """({label: text}, true_label) with a stable shuffle, so the right answer is not always first."""
    texts = [true_text, *distractors]
    order = list(range(len(texts)))
    random.Random(seed).shuffle(order)
    labels = {f"opt{n + 1}": texts[i] for n, i in enumerate(order)}
    true_label = next(k for k, v in labels.items() if v == true_text)
    return labels, true_label


def resize_png(src: Path, dst: Path, w: int, h: int, *, crop: tuple[int, int, int, int] | None = None,
               flags: str = "lanczos") -> Path:
    """ffmpeg resize (optional crop x,y,w,h first). The output has no metadata."""
    if shutil.which("ffmpeg") is None:
        raise JevCallError("ffmpeg is not installed")
    vf = []
    if crop:
        cx, cy, cw, ch = crop
        vf.append(f"crop={cw}:{ch}:{cx}:{cy}")
    vf.append(f"scale={w}:{h}:flags={flags}")
    dst.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(src), "-vf", ",".join(vf), "-frames:v", "1",
           "-map_metadata", "-1", str(dst)]
    r = procs.run(cmd, timeout=60)
    if r.returncode != 0:
        raise JevCallError(f"ffmpeg resize failed: {r.stderr.strip()[:200]}")
    return dst


def choice_of(answer: dict, labels) -> tuple[str, float, dict]:
    """(label, probability of that label, all probabilities). Raises when the answer is not a valid choice."""
    label = answer.get("choice")
    probs = answer.get("probabilities") or {}
    if label not in labels:
        raise JevCallError(f"unexpected choice {label!r}")
    return label, float(probs.get(label, 0.0)), {k: float(v) for k, v in probs.items()}


def distribution_problems(probs: dict, labels, chosen: str | None = None, *, tol: float = 0.03) -> list[str]:
    """A recorded answer distribution must be complete, finite, in [0, 1], sum to 1 (within `tol`) and have
    `chosen` as its top entry. Returns the problems (empty list = valid)."""
    out = []
    if not isinstance(probs, dict) or set(probs) != set(labels):
        return [f"the answer distribution does not cover exactly the offered options ({sorted(probs) if isinstance(probs, dict) else probs!r})"]
    vals = []
    for k, v in probs.items():
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) or not 0 <= v <= 1:
            out.append(f"probability for {k!r} is not a finite number in [0, 1]: {v!r}")
        else:
            vals.append(float(v))
    if out:
        return out
    if abs(sum(vals) - 1.0) > tol:
        out.append(f"the probabilities sum to {sum(vals):.3f}, not 1")
    if chosen is not None:
        if chosen not in probs:
            out.append(f"the chosen option {chosen!r} is not among the options")
        elif probs[chosen] < max(vals) - 1e-9:
            out.append(f"the chosen option {chosen!r} is not the most probable one")
    return out
{
  "keys": [
    "alt",
    "control",
    "covers",
    "created_at",
    "ffmpeg",
    "judge",
    "min_probability",
    "note",
    "passed",
    "schema"
  ],
  "cal": [
    "choice",
    "options",
    "passed",
    "probabilities",
    "probability",
    "question",
    "question_sha256",
    "read",
    "sent_sha256",
    "true_label"
  ]
}
def layout(aspect: str) -> dict:
    """Placement per aspect. 9:16 keeps every text box and the card inside the adopted safe-zone bands (05-brand/safe-zones.json:
    y 288-1248, x 120-888 above y 840 and x 120-780 below it for captions; the card is the content, never a caption)."""
    if aspect == "16x9":
        return dict(tx=120, tw=700, kick_y=196, h_y=250, h_px=78, sup_px=30, card_x=930, card_y=90, fs=31, w_em=26.0, label_x=120, label_y=938, label_px=22,
                    tick_x=706, tick_y=938)
    if aspect == "1x1":
        return dict(tx=90, tw=900, kick_y=88, h_y=130, h_px=62, sup_px=28, card_x=190, card_y=404, fs=25, w_em=28.0, label_x=90, label_y=934, label_px=21,
                    tick_x=800, tick_y=934)
    return dict(tx=126, tw=700, kick_y=392, h_y=432, h_px=60, sup_px=28, card_x=120, card_y=712, fs=25, w_em=26.4, label_x=120, label_y=290, label_px=22,
                tick_x=120, tick_y=1320)


def toast_xy(aspect: str, L: dict, toast_w: int) -> tuple[int, int]:
    """16:9 floats the toast in the empty text column, half over the card edge. 9:16 and 1:1 straddle the card's top edge."""
    if aspect == "16x9":
        return L["card_x"] - toast_w + 36, 700
    return L["card_x"] + 28, L["card_y"] - 58


def scene_html(spec: dict, aspect: str, brand: dict, flags: dict, *, broll: str | None = None) -> str:

exec
/bin/zsh -lc "rg -n -i 'broll|b-roll|no person|no ui|credit' 08-audit/reviews/P07* | cut -c1-550 | head -47 && jq -c 'select(.step==\"broll\" and .event"'!="model_call" and .run_id=="stills-20261119T115900Z-42a6d0")'"' data/runs.jsonl && wc -l data/judgements.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 20ms:
08-audit/reviews/P07-brief.md:1:# Review brief: marketing-engine package P07 (Stills, covers and generative b-roll lane)
08-audit/reviews/P07-brief.md:4:Spec: 01-plan/SPEC.md. Rubric: 01-plan/RUBRIC.md. Worklist entry: 01-plan/WORKLIST.json (id P07). Nothing is committed; use `git status` and read the files directly. You are read-only: do not run renders, the Higgsfield CLI or anything that spends credits; read code and outputs.
08-audit/reviews/P07-brief.md:7:- 03-pipelines/stills/ (build.py, check.py, jevcheck.py, jevlib.py, broll.py, facts.py, render.py, tokens.py, cli.py, PIPELINE.md, tests/test_stills.py)
08-audit/reviews/P07-brief.md:10:- assets/stills/, assets/generated/ (broll-01: clip.mp4, cost-probe.txt, create.json, job.json, frames/, jev-frames.json, weekly-cap.json, manifest.json, rights.json, ticket-note.md, USE.md)
08-audit/reviews/P07-brief.md:12:- Related shared writes: data/spend.jsonl row for the b-roll job, data/runs.jsonl via models.record_external_call.
08-audit/reviews/P07-brief.md:15:07-outputs/acceptance-01/stills/ holds slide-01..06.png at 1080x1350 and cover-01..03.png at 1080x1920 with alt.json; `engine stills check` passes (30 words or fewer per slide, text 40 px or more, slide 1 headline 9 words or fewer, last slide a question, title inside the centre zone); Jev reads each cover title back exactly at 180x320 and as a 160 px thumbnail; one generative b-roll clip exists in assets/generated/ with a manifest entry holding job ID, model, credits and prompt, the `generate cost` output logged
08-audit/reviews/P07-brief.md:20:- E4 (1): At least one generative b-roll clip is used in O/day01/ or O/product/. `generate cost` ran first and its output is in the ledger. Manifest holds job ID, model, credits and prompt. Jev finds no person and no UI in the clip. Weekly credit cap recorded. Method: CMD plus Jev.
08-audit/reviews/P07-brief.md:27:- Jev read all six cover variants (3 covers at 180x320 and 160 px thumbnail) at probability 1.0; alt text judged accurate 0.69-0.82; frame check: no person or UI in 5 frames (person <= 0.03, UI <= 0.06, scene >= 0.95).
08-audit/reviews/P07-brief.md:28:- `higgsfield generate cost` returned 22.5 credits, logged to cost-probe.txt at 11:59:02Z before the job. Ledger row in data/spend.jsonl (job 25e3ae18-61c0-485d-85e1-00c825b1b83d, seedance_2_0, 22.5 credits, idempotency key). Clip registered as asset ast_7501ab0efcc7ac80ed0b. P07 spend 22.5 of 150, week 22.5 of 300.
08-audit/reviews/P07-brief.md:36:1. Correctness: build/render determinism, token reading from 05-brand/brand.json, safe-zone and centre-zone geometry, word counting, text-size measurement, contrast calc, facts.py counts (45 findings, 44 fixed, 1 open) versus the P01/P02/P05 review files, readback crop and downscale logic, broll.py resume logic (does `run` ever spend twice; race on create.json; failure after job creation but before ledger write), weekly cap enforcement, cost probe really preceding the job, path handling.
08-audit/reviews/P07-brief.md:37:2. Gate safety: no publish path (no post/upload/publish call or scope anywhere); approvals bound to bytes (name_approved/price_approved cannot be flipped; copy gate HG7 enforced on slide text, alt text, filenames, manifest, covers); no billed API (no api.anthropic.com / api.openai.com, no ANTHROPIC_API_KEY use); Higgsfield spend only via subscription credits and only after cost probe; no secrets in manifests, logs, argv records, job.json or create.json; rights.json present and honest (AI disclosure, licence); un
08-audit/reviews/P07-brief.md:39:4. Output quality versus the rubric: F1, F2, E4, HG6 line by line; look at the PNGs and alt.json yourself; does alt.json describe the actual image; do readback images match the covers; is the b-roll clip plausible for Day 1 or product film; are the builder claims backed by files; honest handling of E4 partial.
08-audit/reviews/P07-fixes.md:9:| B1 | broll.py:250 `create --wait` before the job id is saved; timeout, retry and concurrency submit twice | REAL | `create` runs without `--wait`; the strict parser (JSON `id` must be one UUID) saves the id to `intent.json` and `create.raw.txt` at once. A per-clip flock (`.broll.lock`) serialises runs. State machine `probed -> reserved -> creating -> created -> checked/registered`. A re-run in `creating` looks the job up by listing, bound to the prompt hash; `reconcile` finishes it; `--retry-create` is the only
08-audit/reviews/P07-fixes.md:10:| B2 | broll.py:241 no credit reservation before the job exists | REAL | `reserve` books the probed credits through `spend.gate` (`job_id=reserve-<intent_id>`) before `create`. On the id, `bind_ledger` supersedes the reservation with the real row `higgsfield:<job id>` (`store.correct`). Package and weekly caps are checked at reservation, so a refusal happens before any job exists. | `test_happy_path_books_credits_before_create_and_binds_the_job_id`, `test_package_cap_refuses_before_create`, `test_failed_job_keep
08-audit/reviews/P07-fixes.md:15:| B7 | broll.py:279 audio blocks registration only, not the HG6 verdict | REAL | `judge_frames(..., has_audio, meta_problems)` fails the verdict on an audio stream, a wrong size or a wrong duration; `jev-frames.json` and the manifest `hg6` block record `has_audio` and the limits. | `test_audio_track_fails_hg6`, `test_clip_with_audio_is_not_registered`, `test_wrong_size_clip_is_not_registered` |
08-audit/reviews/P07-fixes.md:16:| W1 | broll.py:224 `--name` path traversal | REAL | `NAME_RE` (`[a-z0-9][a-z0-9-]{0,39}`), containment check against `assets/generated/`, symlink refusal. | `test_names_cannot_leave_the_clip_folder` |
08-audit/reviews/P07-fixes.md:17:| W2 | broll.py:233 resume overwrites the probe, checks headroom first, no prompt binding | REAL | Probe files are written in `x` mode to a fresh name; `intent.json` carries `prompt_sha256` and a changed prompt cannot reuse a booked folder; `bind_record` refuses a job whose prompt, model or params differ; legacy folders are adopted only when the job matches the prompt. | `test_changed_prompt_cannot_reuse_a_booked_folder`, `test_legacy_folder_is_adopted_without_spending`, `test_legacy_folder_with_a_job_for_anothe
08-audit/reviews/P07-fixes.md:22:| W7 | build.py:112 manifest omits layouts, fonts and tool versions | REAL | `write_manifest` records per-file layout and template hashes, the font faces loaded, and `procs.tool_versions` (ffmpeg, ffprobe, agent-browser, tesseract; the b-roll manifest adds higgsfield and curl). | `07-outputs/acceptance-01/stills/manifest.json`, `assets/generated/broll-01/manifest.json` |
08-audit/reviews/P07-fixes.md:26:| W11 | USE.md:3 E4 clip not yet used in a film | Real | Fixed in the fix loop of cluster 4 (2026-11-19): the product film (v1 and v2) now plays `broll-01` as the hook of every format, and `USE.md` records that use (it still says the Day 1 film does not use it). The file is written once by `stills broll` and is never overwritten by a re-run, so the record stays. `bin/engine verify E4` passes every part (only the CODE gate Sol record is open). | `assets/generated/broll-01/USE.md`, `07-outputs/acceptance-01/produc
08-audit/reviews/P07-fixes.md:30:- `bin/engine stills broll run` on the existing clip: no create, no spend. `data/spend.jsonl` md5 is `291e7b2fa06d38854b970fe827c2f1ae` before and after, one row for job `25e3ae18-61c0-485d-85e1-00c825b1b83d`, 22.5 credits (package P07 total 22.5 of 150). Intent state `registered`.
08-audit/reviews/P07-fixes.md:37:- E4 (W11): open until P06 or P08 places `assets/generated/broll-01/clip.mp4` in a film and references its manifest.
08-audit/reviews/P07-sol.md:50:# Review brief: marketing-engine package P07 (Stills, covers and generative b-roll lane)
08-audit/reviews/P07-sol.md:53:Spec: 01-plan/SPEC.md. Rubric: 01-plan/RUBRIC.md. Worklist entry: 01-plan/WORKLIST.json (id P07). Nothing is committed; use `git status` and read the files directly. You are read-only: do not run renders, the Higgsfield CLI or anything that spends credits; read code and outputs.
08-audit/reviews/P07-sol.md:56:- 03-pipelines/stills/ (build.py, check.py, jevcheck.py, jevlib.py, broll.py, facts.py, render.py, tokens.py, cli.py, PIPELINE.md, tests/test_stills.py)
08-audit/reviews/P07-sol.md:59:- assets/stills/, assets/generated/ (broll-01: clip.mp4, cost-probe.txt, create.json, job.json, frames/, jev-frames.json, weekly-cap.json, manifest.json, rights.json, ticket-note.md, USE.md)
08-audit/reviews/P07-sol.md:61:- Related shared writes: data/spend.jsonl row for the b-roll job, data/runs.jsonl via models.record_external_call.
08-audit/reviews/P07-sol.md:64:07-outputs/acceptance-01/stills/ holds slide-01..06.png at 1080x1350 and cover-01..03.png at 1080x1920 with alt.json; `engine stills check` passes (30 words or fewer per slide, text 40 px or more, slide 1 headline 9 words or fewer, last slide a question, title inside the centre zone); Jev reads each cover title back exactly at 180x320 and as a 160 px thumbnail; one generative b-roll clip exists in assets/generated/ with a manifest entry holding job ID, model, credits and prompt, the `generate cost` output logged b
08-audit/reviews/P07-sol.md:69:- E4 (1): At least one generative b-roll clip is used in O/day01/ or O/product/. `generate cost` ran first and its output is in the ledger. Manifest holds job ID, model, credits and prompt. Jev finds no person and no UI in the clip. Weekly credit cap recorded. Method: CMD plus Jev.
08-audit/reviews/P07-sol.md:76:- Jev read all six cover variants (3 covers at 180x320 and 160 px thumbnail) at probability 1.0; alt text judged accurate 0.69-0.82; frame check: no person or UI in 5 frames (person <= 0.03, UI <= 0.06, scene >= 0.95).
08-audit/reviews/P07-sol.md:77:- `higgsfield generate cost` returned 22.5 credits, logged to cost-probe.txt at 11:59:02Z before the job. Ledger row in data/spend.jsonl (job 25e3ae18-61c0-485d-85e1-00c825b1b83d, seedance_2_0, 22.5 credits, idempotency key). Clip registered as asset ast_7501ab0efcc7ac80ed0b. P07 spend 22.5 of 150, week 22.5 of 300.
08-audit/reviews/P07-sol.md:85:1. Correctness: build/render determinism, token reading from 05-brand/brand.json, safe-zone and centre-zone geometry, word counting, text-size measurement, contrast calc, facts.py counts (45 findings, 44 fixed, 1 open) versus the P01/P02/P05 review files, readback crop and downscale logic, broll.py resume logic (does `run` ever spend twice; race on create.json; failure after job creation but before ledger write), weekly cap enforcement, cost probe really preceding the job, path handling.
08-audit/reviews/P07-sol.md:86:2. Gate safety: no publish path (no post/upload/publish call or scope anywhere); approvals bound to bytes (name_approved/price_approved cannot be flipped; copy gate HG7 enforced on slide text, alt text, filenames, manifest, covers); no billed API (no api.anthropic.com / api.openai.com, no ANTHROPIC_API_KEY use); Higgsfield spend only via subscription credits and only after cost probe; no secrets in manifests, logs, argv records, job.json or create.json; rights.json present and honest (AI disclosure, licence); unli
08-audit/reviews/P07-sol.md:88:4. Output quality versus the rubric: F1, F2, E4, HG6 line by line; look at the PNGs and alt.json yourself; does alt.json describe the actual image; do readback images match the covers; is the b-roll clip plausible for Day 1 or product film; are the builder claims backed by files; honest handling of E4 partial.
08-audit/reviews/P07-sol.md:168:/bin/zsh -lc 'nl -ba 03-pipelines/stills/broll.py; nl -ba 03-pipelines/stills/check.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
08-audit/reviews/P07-sol.md:170:     1	"""engine stills broll: the Higgsfield generative b-roll lane (SPEC rule 3, HG6, rubric E4).
08-audit/reviews/P07-sol.md:173:     4	  1. The prompt is checked: no person, hand, face, screen, interface or text may be asked for (HG6).
08-audit/reviews/P07-sol.md:177:     8	  5. The ledger row is written the moment a job id exists (the credits are spent whatever happens next).
08-audit/reviews/P07-sol.md:178:     9	  6. The clip is downloaded, five frames are cut out, and Jev judges each frame: no person, no UI.
08-audit/reviews/P07-sol.md:181:    12	Subscription credits only. The CLI holds its own login; no key is read or printed here.
08-audit/reviews/P07-sol.md:205:    36	DEFAULT_NAME = "broll-01"
08-audit/reviews/P07-sol.md:213:    44	PURPOSE = "B-roll for the Day 1 or product film (inspection beam over graphite, no person, no UI)"
08-audit/reviews/P07-sol.md:226:    57	class BrollError(RuntimeError):
08-audit/reviews/P07-sol.md:231:    62	    """HG6 at the source: the positive part of the prompt names no person or UI; the Avoid clause names them all."""
08-audit/reviews/P07-sol.md:233:    64	    out = [f"the prompt asks for {m.group(0)!r}: generated b-roll holds no person and no UI" for m in BANNED_SUBJECT.finditer(head)]
08-audit/reviews/P07-sol.md:241:    72	def parse_credits(text: str) -> float:
08-audit/reviews/P07-sol.md:242:    73	    m = re.search(r"([0-9]+(?:\.[0-9]+)?)\s*credits?\b", text)
08-audit/reviews/P07-sol.md:244:    75	        raise BrollError(f"cannot read a credit number from the cost output: {text.strip()[:120]!r}")
{"created_at":"2026-11-19T11:59:00.833Z","event":"start","id":"run_a2e30bd13432a49b16e3","idempotency_key":"stills-20261119T115900Z-42a6d0:broll:start","pipeline":"stills","rights_note":"internal record; no third-party material","run_id":"stills-20261119T115900Z-42a6d0","source_url":"internal:engine","started_at":"2026-11-19T11:59:00.833Z","status":"started","step":"broll"}
{"created_at":"2026-11-19T12:02:14.906Z","duration_s":194.072,"event":"end","finished_at":"2026-11-19T12:02:14.906Z","id":"run_25f15ee4faa498b353c8","idempotency_key":"stills-20261119T115900Z-42a6d0:broll:end","pipeline":"stills","rights_note":"internal record; no third-party material","run_id":"stills-20261119T115900Z-42a6d0","source_url":"internal:engine","started_at":"2026-11-19T11:59:00.833Z","status":"ok","step":"broll"}
     303 data/judgements.jsonl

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
/bin/zsh -lc "ls -l 06-templates/motion/_tools && sed -n '1,190p' 06-templates/motion/_tools/hg7.py && sed -n '320,347p' 03-pipelines/product/checks.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
total 104
drwxr-xr-x@ 4 zero-suminc.  staff    128 Nov 19 03:33 __pycache__
-rw-r--r--@ 1 zero-suminc.  staff   5213 Nov 19 03:11 hg7.py
-rw-r--r--@ 1 zero-suminc.  staff   1815 Nov 19 03:16 make_rehearsal_still.py
-rwxr-xr-x@ 1 zero-suminc.  staff  33709 Nov 19 03:31 mb
-rw-r--r--@ 1 zero-suminc.  staff    323 Nov 19 02:36 strip.py
"""HG7 text gate, shared by `mb` and daily-v1 `build.py`.

One rule: every string that can reach the screen (hook, captions, block variables, labels) goes through
`scan_texts` before a project is written, and the rendered frames go through `ocr_gate` before a cut is
accepted. While `name_approved` is false the withheld names (`name`, `product_name`, `name_candidates`)
may not appear anywhere. While `price_approved` is false no price may appear anywhere. Banned phrases
and patterns from `05-brand/claims.md` apply always. Pure standard library for the text gate; the OCR gate
calls the `tesseract` binary when it is on PATH and says so when it is not.
"""
import json, re, shutil, subprocess, tempfile, unicodedata
from pathlib import Path


def norm(s):
    s = unicodedata.normalize("NFKC", str(s))
    s = re.sub(r"[​-‏⁠﻿­]", "", s)        # zero-width and soft hyphen
    return s


def squash(s):
    return re.sub(r"[^a-z0-9]+", "", norm(s).lower())


def load_policy(brand_path, claims_path=None):
    brand = json.loads(Path(brand_path).read_text())
    claims_path = Path(claims_path) if claims_path else Path(brand_path).parent / "claims.md"
    spec = json.loads(re.search(r"```json\n(.*?)```", claims_path.read_text(), re.S).group(1))
    names = [brand.get("name"), brand.get("product_name")] + list(brand.get("name_candidates") or [])
    names = [n.strip() for n in names if isinstance(n, str) and n.strip()]
    return {
        "name_gate": brand.get("name_approved") is not True,
        "price_gate": brand.get("price_approved") is not True,
        "names": names,
        "phrases": spec["banned_phrases"],
        "patterns": spec["banned_patterns"],
        "price_patterns": spec.get("price_patterns", []),
    }


def scan_text(text, policy, where="text"):
    """Return a list of finding strings for one piece of on-screen text."""
    t = norm(text)
    low = t.lower()
    out = []
    if policy["name_gate"]:
        sq = squash(t)
        for n in policy["names"]:
            word = re.search(rf"(?<![a-z0-9]){re.escape(norm(n).lower())}(?![a-z0-9])", low)
            sq_hit = len(squash(n)) >= 4 and squash(n) in sq
            if word or sq_hit:
                out.append(f"{where}: shows the withheld product name (name_approved is false): {text!r}")
                break
    for ph in policy["phrases"]:
        if re.search(rf"(?<![a-z0-9]){re.escape(ph)}(?![a-z0-9])", low):
            out.append(f"{where}: banned phrase {ph!r}: {text!r}")
    for pat in policy["patterns"]:
        if re.search(pat, t, re.I):
            out.append(f"{where}: banned pattern {pat}: {text!r}")
    if policy["price_gate"]:
        for pat in policy["price_patterns"]:
            if re.search(pat, t, re.I):
                out.append(f"{where}: shows a price (price_approved is false): {text!r}")
                break
    return out


def walk_strings(obj, path=""):
    if isinstance(obj, str):
        yield path or "value", obj
        # a JSON string (the caption block takes cues as one) may hide more text
        s = obj.strip()
        if s[:1] in "[{":
            try:
                yield from walk_strings(json.loads(s), path)
            except ValueError:
                pass
    elif isinstance(obj, dict):
        for k, v in obj.items():
            yield from walk_strings(v, f"{path}.{k}" if path else str(k))
    elif isinstance(obj, (list, tuple)):
        for i, v in enumerate(obj):
            yield from walk_strings(v, f"{path}[{i}]")


def scan_texts(pairs, policy):
    """pairs: iterable of (where, text). Also scans the whole run of text joined, so a name split over cues is caught."""
    pairs = list(pairs)
    out = []
    for where, text in pairs:
        out += scan_text(text, policy, where)
    joined = " ".join(t for _, t in pairs)
    for kind in ("withheld product name", "shows a price"):
        if not any(kind in f for f in out):
            out += [f for f in scan_text(joined, policy, "all on-screen text joined") if kind in f]
    return out


def ocr_available():
    return shutil.which("tesseract") is not None


def ocr_image(path):
    r = subprocess.run(["tesseract", str(path), "-", "--psm", "11"], capture_output=True, text=True)
    return r.stdout


def ocr_gate(video, policy, every_s=1.0, workdir=None, ocr=None):
    """Sample the rendered video, OCR each frame, scan the text. Returns (findings, frames_checked, ocr_name)."""
    ocr = ocr or (ocr_image if ocr_available() else None)
    if ocr is None:
        return ["ocr unavailable: install tesseract; rendered-frame QC did not run"], 0, "none"
    tmp = Path(workdir or tempfile.mkdtemp(prefix="hg7-ocr-"))
    tmp.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(video), "-vf", f"fps=1/{every_s:g}", str(tmp / "f%04d.png")], capture_output=True, text=True)
    if r.returncode:
        return [f"ocr: ffmpeg failed: {r.stderr[-200:]}"], 0, "none"
    frames = sorted(tmp.glob("f*.png"))
    out = []
    for i, f in enumerate(frames):
        txt = ocr(f)
        out += scan_text(txt, policy, f"frame at {i * every_s:g}s")
    return out, len(frames), "tesseract" if ocr is ocr_image else "custom"
    return ocr_gate(video, policy, hg7, every_s, workdir=work)


def planted_brand(dest: Path) -> Path:
    """A copy of brand.json with flags false, a candidate name set. Never written over the real brand file."""
    b = json.loads((engine_root() / "05-brand/brand.json").read_text())
    b["name_approved"], b["price_approved"] = False, False
    b["name_candidates"] = ["Halcyon Ledger"]
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(b, indent=2))
    (dest.parent / "claims.md").write_text((engine_root() / "05-brand/claims.md").read_text())
    return dest


PLANTED_HTML = """<!doctype html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=1280, height=720">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>*{margin:0;padding:0}html,body{width:1280px;height:720px;background:#050505;overflow:hidden}
.t{position:absolute;left:80px;font:700 84px Inter,Arial,sans-serif;color:#fafafa;white-space:nowrap}</style></head><body>
<div id="main" data-composition-id="main" data-start="0" data-duration="2" data-width="1280" data-height="720" data-fps="30" style="position:absolute;left:0;top:0;width:1280px;height:720px;background:#050505">
<div class="t" style="top:200px">Halcyon Ledger</div><div class="t" style="top:380px">Only $49 a month</div></div>
<script>window.__timelines=window.__timelines||{};const tl=gsap.timeline({paused:true});tl.set("#main",{opacity:1},0);window.__timelines["main"]=tl;</script></body></html>
"""


def planted_clip(work: Path) -> Path:
    """A 2 s clip that draws a planted candidate name and a price, rendered by the same renderer."""
    from . import render
    proj = work / "planted-proj"

exec
/bin/zsh -lc "rg -n -i 'cost-probe|no person|broll|no ui' 07-outputs/acceptance-01/product/{claims.md,manifest.json,rights.json} 07-outputs/acceptance-01/stills/manifest.json | cut -c1-420 | head -45 && rg -n 'def safe_zone|content_band|caption_band|title.safe' 03-pipelines/product/checks.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
07-outputs/acceptance-01/product/claims.md:70:| 7 | No AI avatars or people | No person appears in any frame. broll-01 is a product shot with no person. |
07-outputs/acceptance-01/product/manifest.json:8:    "note": "hook is broll-01; all product screens are recreations of screen captures"
07-outputs/acceptance-01/product/manifest.json:22:      "file": "assets/generated/broll-01/clip.mp4",
07-outputs/acceptance-01/product/manifest.json:25:      "source": "broll-01"
07-outputs/acceptance-01/product/manifest.json:29:      "file": "assets/generated/broll-01/clip.mp4",
07-outputs/acceptance-01/product/manifest.json:32:      "source": "broll-01"
07-outputs/acceptance-01/product/manifest.json:36:      "file": "assets/generated/broll-01/clip.mp4",
07-outputs/acceptance-01/product/manifest.json:39:      "source": "broll-01"
07-outputs/acceptance-01/product/manifest.json:158:    "ai_disclosure": "b-roll: one AI-generated clip (Seedance 2.0 via Higgsfield, abstract, no person, no UI). Copy and layout written by Claude; the music is code-generated. The product screens are recreations of real captures, labelled simplified on screen.",
07-outputs/acceptance-01/product/manifest.json:165:      "assets/generated/broll-01/clip.mp4 (ast_7501ab0efcc7ac80ed0b, Higgsfield job 25e3ae18-61c0-485d-85e1-00c825b1b83d)"
07-outputs/acceptance-01/product/rights.json:2:  "ai_disclosure": "b-roll: one AI-generated clip (Seedance 2.0 via Higgsfield, abstract, no person, no UI). Copy and layout written by Claude; the music is code-generated. The product screens are recreations of real captures, labelled simplified on screen.",
07-outputs/acceptance-01/product/rights.json:9:    "assets/generated/broll-01/clip.mp4 (ast_7501ab0efcc7ac80ed0b, Higgsfield job 25e3ae18-61c0-485d-85e1-00c825b1b83d)"
22:TITLE_SAFE = {"16x9": (96, 54), "1x1": (54, 54)}   # 90 percent title-safe: x inset, y inset
196:def safe_zone_check(aspect: str, video: Path, scenes: list[dict], *, threshold: int = 46, work: Path | None = None) -> dict:
217:    name = "content inside the 9:16 adopted bands" if aspect == "9x16" else "content inside the 90 percent title-safe area"

exec
/bin/zsh -lc "jq '.labels, (.items|to_entries[0])' 08-audit/acceptance-01/blind/still/carousel/pack/sealed/key.opened.json | head -75 && jq '.items.A|keys' 08-audit/acceptance-01/blind/still/carousel/pack/ballots/carbon.json && jq '.formats[\"9x16\"].scenes[]|[.id,.headline,.support]' 07-outputs/acceptance-01/product/v2/scenes.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{
  "carbon": {
    "A": "candidate",
    "B": "slop-2",
    "C": "slop-3",
    "D": "comparison",
    "E": "slop-1"
  },
  "grok": {
    "A": "slop-1",
    "B": "slop-3",
    "C": "slop-2",
    "D": "comparison",
    "E": "candidate"
  },
  "opus": {
    "A": "comparison",
    "B": "slop-3",
    "C": "slop-2",
    "D": "candidate",
    "E": "slop-1"
  }
}
{
  "key": "candidate",
  "value": {
    "note": "carousel",
    "redactions": 0,
    "shown": {
      "frames/001.png": "9744834c33625c17ddc4d6c8fe33838e366bcd3f8d11f93b117db7c87abfd386",
      "timeline.json": "3419f50b19a7e1bbb1f05db483355c29063b8630bea5d05bb3180c3611a012f6"
    },
    "source_path": "07-outputs/acceptance-01/stills/slide-01.png",
    "source_sha256": "9d5831a9d4bd2b66b467fc2366eec361faf3c6de0bc72544808155e633ccc3b0"
  }
}
[
  "cites",
  "last_third",
  "last_third_at",
  "saw",
  "scores"
]
[
  "c01-hook",
  "A customer asks. A person *decides.*",
  "Drawn from real captures of the pilot build."
]
[
  "c02-draft",
  "A reply is written, then it *waits.*",
  "Saved as a draft first."
]
[
  "c03-approve",
  "Nothing goes out until a *person approves.*",
  "Approve and queue, and it is queued."
]
[
  "c04-agents",
  "Helpers draft. *Owners approve.*",
  "Owners approve what the helpers write."
]
[
  "c05-close",
  "A *simplified* recreation.",
  "Invented business. Name and price not shown yet."
]

exec
/bin/zsh -lc "rg -n -i 'person_present|no_person|p_person|has_person|person_prob|p_ui|no_ui|ui_present|p_scene|p_true|\"person\"' 08-audit/reviews/P07-sol.md | tail -40 | cut -c1-350 && ls -l 08-audit/reviews | rg 'P07' && rg -n 'jev|higgsfield|cost|credit' 07-outputs/acceptance-01/product/rights.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
308:   139	        "person": {"type": "noul", "instructions": "The image is in state key frame. Does it show any person, human face, hand, "
332:   163	        person.append(round(float(a["person"]["noul"]), 4))
336:   167	    verdict["frames"] = [{"file": f.name, "png_sha256": sha256_file(f), "person": p, "ui": u, "scene": s}
2590:   139	        "person": {"type": "noul", "instructions": "The image is in state key frame. Does it show any person, human face, hand, "
2614:   163	        person.append(round(float(a["person"]["noul"]), 4))
2618:   167	    verdict["frames"] = [{"file": f.name, "png_sha256": sha256_file(f), "person": p, "ui": u, "scene": s}
8075:     6	      "person": 0.03,
8082:    13	      "person": 0.03,
8089:    20	      "person": 0.03,
8096:    27	      "person": 0.03,
8103:    34	      "person": 0.03,
-rw-r--r--@ 1 zero-suminc.  staff     7003 Nov 19 04:04 P07-brief.md
-rw-r--r--@ 1 zero-suminc.  staff    11759 Nov 19 15:08 P07-fixes.md
-rw-r--r--@ 1 zero-suminc.  staff        2 Nov 19 04:11 P07-sol.exit
-rw-r--r--@ 1 zero-suminc.  staff  1201491 Nov 19 04:11 P07-sol.md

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
/bin/zsh -lc "sed -n '8054,8138p' 08-audit/reviews/P07-sol.md && jq -c 'select(.id==\"ast_7501ab0efcc7ac80ed0b\")' data/assets.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   126	    "licence": "Higgsfield generated output under the account's subscription terms; a person confirms commercial use before any public post",
   127	    "scope": "Internal b-roll for the Day 1 or product film. A person reviews before any public post (BRIEF rule 6).",
   128	    "source": "Higgsfield seedance_2_0 job 25e3ae18-61c0-485d-85e1-00c825b1b83d"
   129	  },
   130	  "run_id": "stills-20261119T120214Z-4d2880",
   131	  "schema_version": 1,
   132	  "tools": {
   133	    "cli": "higgsfield 1.2.2",
   134	    "frames": "ffmpeg",
   135	    "judge": "TypeSafe Jev via jev-decide"
   136	  },
   137	  "weekly_cap": {
   138	    "higgsfield_package_credits": 150,
   139	    "higgsfield_weekly_credits": 300
   140	  }
   141	}
     1	{
     2	  "clip_sha256": "b692585003dea0588c0cae9a74127bf37fc40757b7c33f1b8375aa4b58f73b74",
     3	  "frames": [
     4	    {
     5	      "file": "frame-1.png",
     6	      "person": 0.03,
     7	      "png_sha256": "bfb8f9ff9a01a0dbcdcffc85a45106ea909c26b79fb70380d8c86da54dd0771e",
     8	      "scene": 0.95,
     9	      "ui": 0.05
    10	    },
    11	    {
    12	      "file": "frame-2.png",
    13	      "person": 0.03,
    14	      "png_sha256": "230d09a64b06903ad4414036da0363d00937d417f29ee1b97d309e68565f1047",
    15	      "scene": 0.96,
    16	      "ui": 0.03
    17	    },
    18	    {
    19	      "file": "frame-3.png",
    20	      "person": 0.03,
    21	      "png_sha256": "393f95524230c5396c1c047565c4e7cd7975b6466dda8f673356f2a78ff2a0d2",
    22	      "scene": 0.96,
    23	      "ui": 0.03
    24	    },
    25	    {
    26	      "file": "frame-4.png",
    27	      "person": 0.03,
    28	      "png_sha256": "00b27502345298371582d00b16c738f780841905dddf375e1f83d5eaafa1bf4f",
    29	      "scene": 0.96,
    30	      "ui": 0.06
    31	    },
    32	    {
    33	      "file": "frame-5.png",
    34	      "person": 0.03,
    35	      "png_sha256": "244e6f6beca8a3675c36f84eda0e77828d55f6a7a584f8e2db0e295df97e06f0",
    36	      "scene": 0.97,
    37	      "ui": 0.06
    38	    }
    39	  ],
    40	  "job_id": "25e3ae18-61c0-485d-85e1-00c825b1b83d",
    41	  "judge": "TypeSafe Jev (jev-latest) via jev-decide",
    42	  "limits": {
    43	    "max_person": 0.2,
    44	    "max_ui": 0.2,
    45	    "min_scene": 0.5
    46	  },
    47	  "passed": true,
    48	  "problems": [],
    49	  "schema": "broll-jev-v1"
    50	}
     1	{
     2	  "created_at": "2026-11-19T11:59:03.892544Z",
     3	  "display_name": "Seedance 2.0",
     4	  "id": "25e3ae18-61c0-485d-85e1-00c825b1b83d",
     5	  "job_type": "seedance_2_0",
     6	  "min_result_url": null,
     7	  "params": {
     8	    "aspect_ratio": "16:9",
     9	    "bitrate_mode": "standard",
    10	    "duration": 5,
    11	    "generate_audio": false,
    12	    "genre": "auto",
    13	    "height": 720,
    14	    "medias": [],
    15	    "mode": "std",
    16	    "model": "seedance_2_0",
    17	    "multi_prompt": [],
    18	    "multi_shot_mode": "custom",
    19	    "multi_shots": false,
{"ai_generated":true,"bytes":997147,"created_at":"2026-11-19T12:02:14.896Z","id":"ast_7501ab0efcc7ac80ed0b","idempotency_key":"sha256:b692585003dea0588c0cae9a74127bf37fc40757b7c33f1b8375aa4b58f73b74","job_ids":["25e3ae18-61c0-485d-85e1-00c825b1b83d"],"kind":"generative-broll","licence":"Higgsfield generated output under the account's subscription terms; a person confirms commercial use before any public post","path":"../../../zs-agent-business/marketing-engine/assets/generated/broll-01/clip.mp4","rights_note":"Rights: inputs the text prompt only; source Higgsfield seedance_2_0 job 25e3ae18-61c0-485d-85e1-00c825b1b83d; licence Higgsfield subscription terms; scope internal b-roll for the Day 1 or product film; AI-generated, no person, no UI (Jev frame check passed)","scope":"internal b-roll, no person, no UI","sha256":"b692585003dea0588c0cae9a74127bf37fc40757b7c33f1b8375aa4b58f73b74","source_url":"higgsfield:seedance_2_0 job 25e3ae18-61c0-485d-85e1-00c825b1b83d"}

exec
/bin/zsh -lc "sed -n '150,219p' 03-pipelines/product/checks.py && jq '.versions|map_values(.films)' 07-outputs/acceptance-01/product/jev.json && jq '{inputs,version}' 07-outputs/acceptance-01/product/claimcheck.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
        if len(c) < 12:
            continue
        try:
            conf, x, y, w, h = float(c[10]), int(c[6]), int(c[7]), int(c[8]), int(c[9])
        except ValueError:
            continue
        txt = c[11].strip()
        if conf >= min_conf and len(re.sub(r"\W", "", txt)) >= 3:
            out.append({"text": txt, "x0": x, "y0": y, "x1": x + w, "y1": y + h, "conf": conf})
    return out


def ocr_words(png: Path) -> list[dict]:
    p = procs.run(["tesseract", str(png), "-", "--psm", "11", "tsv"], timeout=120)
    return parse_tsv_words(p.stdout or "")


def box_violations(words: list[dict], rects: list[tuple[int, int, int, int]]) -> list[str]:
    """Words whose box touches a forbidden rect (x0, y0, x1, y1)."""
    bad = []
    for wd in words:
        for r in rects:
            if wd["x0"] < r[2] and wd["x1"] > r[0] and wd["y0"] < r[3] and wd["y1"] > r[1]:
                bad.append(f"{wd['text']}@({wd['x0']},{wd['y0']})")
                break
    return bad


def hook_sample_times(start: float, dur: float) -> list[float]:
    """Moments of a hook scene that include its animation boundaries: just after entry, mid-entry, settled, just before exit."""
    return [round(start + x, 3) for x in (0.45, 0.9, dur * 0.6, max(dur - 0.3, dur * 0.8))]


def hook_geometry(aspect: str, video: Path, scene: dict, work: Path) -> tuple[list[str], int]:
    """OCR box geometry of the hook caption (the footage is full-bleed, so brightness cannot tell caption from picture).
    Returns (violations, samples that read at least two words)."""
    rects = forbidden_rects(aspect)
    bad, read = [], 0
    for i, t in enumerate(hook_sample_times(float(scene["start"]), float(scene["dur"]))):
        words = ocr_words(frame_png(video, t, work / f"hook-{aspect}-{scene['id']}-{i}.png"))
        if len(words) >= 2:
            read += 1
        bad += [f"{scene['id']}@{t:g}s {b}" for b in box_violations(words, rects)]
    return bad, read


def safe_zone_check(aspect: str, video: Path, scenes: list[dict], *, threshold: int = 46, work: Path | None = None) -> dict:
    """No visible content outside the safe area. Product scenes: brightness above the card rule, sampled once per scene.
    Hook scenes (full-bleed footage): the caption's OCR word boxes at four moments including the animation boundaries."""
    w, h = ASPECT_SIZE[aspect]
    rects = forbidden_rects(aspect)
    bad = []
    n = 0
    work = work or Path(tempfile.mkdtemp(prefix="product-safe-"))
    for s, (sid, t) in zip(scenes, scene_times(scenes)):
        if s["kind"] == "hook":
            hb, read = hook_geometry(aspect, video, s, work)
            n += 1
            if hb or read == 0:
                bad.append(f"{sid}: " + ("caption not read at any sample" if read == 0 and not hb else "; ".join(hb[:3])))
            continue
        buf = gray_frame(video, t, w, h)
        n += 1
        for r in rects:
            if region_max(buf, w, *r) > threshold:
                bad.append(f"{sid}@{r}")
                break
    name = "content inside the 9:16 adopted bands" if aspect == "9x16" else "content inside the 90 percent title-safe area"
    return chk(f"{aspect}.safezone", "E1", name, not bad and n > 0, f"{n - len(bad)} of {n} frames clean", "no content outside the bands", "; ".join(bad[:4]))

{
  "v1": {
    "16x9": "29dfb511712df273a7b72f61db20c735df46ba739cf281b0405c17b1ef6b0a11",
    "1x1": "f1d13dc2fdb9a24375e6ebc59f70ed2d911e7455f7cc9f6a2e168b7316766e7d",
    "9x16": "0a528bac3ed9d5daa4a604fb64b7a30f4344328358a0b5d101929108d0e17a44"
  },
  "v2": {
    "16x9": "b37833c7ee2748dd4914cf13fecd9afc7bcf5bf5653d506f95bdf8f7a08c36cc",
    "1x1": "4c80463d2ba590fb41589d3d176df6af83c05f4ac384c4fcf27c87833b1e528b",
    "9x16": "79e0bfab71fcef212b1d6d0aa9b4ff96b0bf48eb91abd1dcb73ded4157acf035"
  }
}
{
  "inputs": {
    "claims_body_sha256": "1b3726b99e84ccd54655ff117f46400076d3f42cc13146258bc140d16de556e5",
    "fidelity_sha256": "c0a64589d9f71c9a5297fea299f3ec6c9a3fe5930249f1866813dd678951b9ab",
    "films": {
      "16x9": "29dfb511712df273a7b72f61db20c735df46ba739cf281b0405c17b1ef6b0a11",
      "1x1": "f1d13dc2fdb9a24375e6ebc59f70ed2d911e7455f7cc9f6a2e168b7316766e7d",
      "9x16": "0a528bac3ed9d5daa4a604fb64b7a30f4344328358a0b5d101929108d0e17a44"
    },
    "scenes_sha256": "a78d51ce043cd89de6739d02949f05ed79bac89479fbca7e647860f3ebf06ddb"
  },
  "version": "v1"
}

exec
/bin/zsh -lc "jq -c '.items.A.scores,.ranking' 08-audit/acceptance-01/blind/still/carousel/pack/ballots/carbon.json && jq '.items.candidate' 08-audit/acceptance-01/blind/still/carousel/pack/sealed/key.opened.json && jq -rc '.files|to_entries[]|[.key,.value.audit.runs|length]' 07-outputs/acceptance-01/stills/audit.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{"opening_clarity":3,"pacing_structure":3,"phone_readability":3,"truthful_proof":3,"visual_continuity":4,"voice":3}
["D","A","E","C","B"]
{
  "note": "carousel",
  "redactions": 0,
  "shown": {
    "frames/001.png": "9744834c33625c17ddc4d6c8fe33838e366bcd3f8d11f93b117db7c87abfd386",
    "timeline.json": "3419f50b19a7e1bbb1f05db483355c29063b8630bea5d05bb3180c3611a012f6"
  },
  "source_path": "07-outputs/acceptance-01/stills/slide-01.png",
  "source_sha256": "9d5831a9d4bd2b66b467fc2366eec361faf3c6de0bc72544808155e633ccc3b0"
}
[12,5]
[12,6]
[12,5]
[12,5]
[12,11]
[12,7]
[12,6]
[12,5]
[12,5]

exec
/bin/zsh -lc "rg -n -i 'planted\\.ocr-name.*([0-9] findings|passed)|planted cut.*refus|reject.*halcyon ledger' 08-audit/reviews/P08-sol.md | tail -16 | cut -c1-310 && head -40 06-templates/video/product-v1/template.py && head -42 03-pipelines/product/plan.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
"""product-v1: scene HTML for the product sales film (HyperFrames compositions, one project per scene).

The UI on screen is a simplified recreation of the real dashboard, drawn with our own tokens (05-brand/brand.json).
Every product state it draws is tied to a capture and an action receipt by `03-pipelines/product/fidelity.py`.

Pure functions, no clock and no randomness: the same spec, brand and flags give the same bytes, which is what lets
the pipeline cache a scene by hash and keep the unaffected scenes of a revision frame-identical.
"""
from __future__ import annotations

import html as _html
import json

VERSION = "product-v1.0.0"
FPS = 30
HF_GSAP = "https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"

ASPECTS = {
    "16x9": {"w": 1920, "h": 1080},
    "9x16": {"w": 1080, "h": 1920},
    "1x1": {"w": 1080, "h": 1080},
}

LABEL_LINES = ("SIMPLIFIED RECREATION", "PILOT BUILD  /  INVENTED BUSINESS")

# Strings drawn by the components. They are part of the HG7 text scan, so a banned phrase, a name or a price in a
# component fails the build exactly like one in a headline.
UI = {
    "business": "Halden & Rowe Fine Jewelry",
    "owner": "mara@haldenrowe.example",
    "customer": "Linnea Castellanos",
    "customer_email": "linnea.castellanos@example.com",
    "initials": "LC",
    "request_meta": "Website request · Website widget",
    "request": "Looking at sapphire halos.",
    "booked_label": "Booked showroom for",
    "booked": "Fri, Nov 20, 3:00 PM",
    "request_time": "Linnea Castellanos, Wed, Nov 18, 1:30 AM",
    "reply": "Hi Linnea, we have three sapphire halos set aside for your visit this week.",
    "reply_meta": "Message from Halden & Rowe Fine Jewelry",
"""Scene plans for the product film (Path A), the hash of a scene, and the HG7 text gate.

`scenes.json` is the source of truth for a run: formats -> scenes, each with the words on screen, the capture state
it recreates and the claims it makes. `engine product build` reads it; a revision writes a new one under v2/.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
from pathlib import Path

from _lib.hashing import sha256_bytes, sha256_file
from _lib.paths import engine_root

TEMPLATE_REL = "06-templates/video/product-v1/template.py"
FONTS_REL = "05-brand/fonts"
HF = "hyperframes@0.9.70"
OUT_REL = "07-outputs/acceptance-01/product"
BROLL_REL = "assets/generated/broll-01/clip.mp4"

FILM = [  # 16:9, 45-75 s
    dict(id="s01-hook", kind="hook", dur=5, kicker="Product film", headline="A customer asks. A person *decides.*",
         support="Drawn from real captures of the pilot build.", step="01 / 08", claims=["C01"]),
    dict(id="s02-inbox", kind="inbox", dur=8, kicker="The inbox", headline="Every request, *one place.*",
         support="Website requests and replies sit in one thread per customer.", step="02 / 08", capture="inbox-list", claims=["C02"]),
    dict(id="s03-thread", kind="thread", dur=9, kicker="The thread", headline="The request arrives *with its context.*",
         support="What the customer asked for, and the showroom visit they already booked.", step="03 / 08", capture="thread-open", claims=["C03"]),
    dict(id="s04-draft", kind="draft", dur=10, kicker="The draft", headline="A reply is written, then it *waits.*",
         support="Saved as a draft first. Approving queues it for delivery by email.", step="04 / 08", capture="draft-saved", claims=["C04"]),
    dict(id="s05-approve", kind="approve", dur=10, kicker="The approval", headline="Nothing sends until a *person says yes.*",
         support="One tap on Approve and queue, and the reply is queued.", step="05 / 08", capture="approved-queued", claims=["C05"], ring="accent-alt"),
    dict(id="s06-agents", kind="agents", dur=9, kicker="The helpers", headline="Helpers draft. *Owners approve.*",
         support="Nothing they write reaches a customer until an owner approves it.", step="06 / 08", capture="agents", claims=["C06"]),
    dict(id="s07-phone", kind="phone", dur=8, kicker="On a phone", headline="The same inbox, *at phone width.*",
         support="The same threads on a phone-width screen.", step="07 / 08", capture="phone-inbox", claims=["C07"]),
    dict(id="s08-close", kind="close", dur=6, kicker="Pilot build", headline="A *simplified* recreation of the real build.",
         support="Invented business, real captures. The name and the price are not shown yet.", step="08 / 08", claims=["C08"]),
]
CUT = [  # 9:16 and 1:1, 15-30 s
    dict(id="c01-hook", kind="hook", dur=4, kicker="Product film", headline="A customer asks. A person *decides.*",

 succeeded in 35642ms:
07-outputs/acceptance-01/product/film-1x1.mp4 ['h264', 'High', 1080, 1080, 'yuv420p', '30/1', '8693969', '750'] aac 48000 25.000000 8896697 {'0.033333'} -14.01 -5.13
07-outputs/acceptance-01/product/vertical-9x16.mp4 ['h264', 'High', 1080, 1920, 'yuv420p', '30/1', '8735573', '750'] aac 48000 25.000000 8938344 {'0.033333'} -14.01 -5.13
07-outputs/acceptance-01/product/film-16x9.mp4 ['h264', 'High', 1920, 1080, 'yuv420p', '30/1', '8830198', '1950'] aac 48000 65.000000 9032501 {'0.033333'} -14.01 -4.62
07-outputs/acceptance-01/product/v2/film-1x1.mp4 ['h264', 'High', 1080, 1080, 'yuv420p', '30/1', '8693968', '750'] aac 48000 25.000000 8896681 {'0.033333'} -14.01 -5.13
07-outputs/acceptance-01/product/v2/vertical-9x16.mp4 ['h264', 'High', 1080, 1920, 'yuv420p', '30/1', '8735571', '750'] aac 48000 25.000000 8938350 {'0.033333'} -14.01 -5.13
1x1 c01-hook different frames 0 120
1x1 c02-draft different frames 0 180
1x1 c03-approve different frames 207 210
1x1 c04-agents different frames 0 120
1x1 c05-close different frames 0 120
9x16 c01-hook different frames 0 120
9x16 c02-draft different frames 0 180
9x16 c03-approve different frames 206 210
9x16 c04-agents different frames 0 120
9x16 c05-close different frames 0 120
07-outputs/acceptance-01/product/v2/film-16x9.mp4 ['h264', 'High', 1920, 1080, 'yuv420p', '30/1', '8830199', '1950'] aac 48000 65.000000 9032502 {'0.033333'} -14.01 -4.62
16x9 s01-hook different frames 0 150
16x9 s02-inbox different frames 0 240
16x9 s03-thread different frames 0 270
16x9 s04-draft different frames 0 300
16x9 s05-approve different frames 297 300
16x9 s06-agents different frames 0 270
16x9 s07-phone different frames 0 240
16x9 s08-close different frames 0 180

codex
The decoded frame comparison found that only the approval scene changed in each format. The carousel ballots also show that all three calibrated judges scored the candidate below 4.4, and the panel pack contained only slide 1.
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
/bin/zsh -lc "rg -n -i 'body_sha|fidelity_sha|claim_body|tick|def body' 03-pipelines/product/claimcheck.py && head -28 07-outputs/acceptance-01/product/fidelity.md && jq '.claims[]|[.id,.control,.jev_p_supported,.sol.verdict]' -c 07-outputs/acceptance-01/product/{,v2/}claimcheck.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "sed -n '82,145p' 03-pipelines/product/checks.py && jq '.files|to_entries[]|select(.key|startswith(\"slide\"))|[.key,.value.audit.runs|.]' -c 07-outputs/acceptance-01/stills/audit.json | cut -c1-225 && sed -n '88,115p' 06-templates/video/product-v1/template.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "ls 08-audit/acceptance-01/blind/still/carousel/pack/judges/carbon/items/A/frames && rg -n 'name_approved|price_approved' 03-pipelines/product/plan.py | head -10 && rg -n 'PIL|numpy' 03-pipelines/product/checks.py && jq -c '.schema' 07-outputs/acceptance-01/product/scenes.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
17:log is a local file. The person's tick is separate and is never written here.
34:from . import jevcheck, plan, tick
200:    return {"claims_body_sha256": hashlib.sha256(tick.body((vdir / "claims.md").read_text(encoding="utf-8")).encode()).hexdigest(),
201:            "scenes_sha256": sha256_file(vdir / "scenes.json"), "fidelity_sha256": sha256_file(vdir / "fidelity.md"),
257:                        "files and requires both calls in data/runs.jsonl. The person's tick is separate.")}
# Fidelity: what the film draws and what it came from

Every product state in the film is a recreation, drawn in HTML with the engine's brand tokens, and labelled on screen as simplified. This page maps each behaviour the film shows to a real capture, the build that served it and the receipt of the action that produced it.

## Source of the captures

- Source: `internal_rehearsal`, pilot build, invented business
- Build ID: `26a948cc7097` (Next.js build of `zs-business/apps/dashboard`), git head `638a492cc21275791decf473a742d346b67af1dd`, source clean: True
- Served build ID at capture: `26a948cc7097` (page sha256 `f309607be102e8f2`). Build problems: none
- Data: in-memory demo adapter (fictional tenant). The business, owner and customer are invented.
- This is a stand-in for the ZAB-39 pilot demo, which does not exist yet. When it does, run `engine product capture --url <demo>` and rebuild: the film follows the captures, not the other way round.

Behaviours checked against captured text: **15 of 15** ok. Required states: agents, approved-queued, draft-saved, inbox-list, phone-inbox, thread-open; unknown states: none; failed receipts: none.

## State `inbox-list` (scene s02-inbox)

- Receipt `R02`: click nav link Inbox at 2026-11-19T16:41:23Z, http://127.0.0.1:3231/inbox, viewport 1440x900
- Build ID `26a948cc7097`; screenshot `07-outputs/acceptance-01/product/capture/shots/inbox-list.png` (sha256 `256051c1e29de224`); DOM text `07-outputs/acceptance-01/product/capture/dom/inbox-list.txt` (sha256 `bbf4f6f8b6273196`)
- Captured files match the receipt hashes: yes

| id | behaviour | evidence | result |
|---|---|---|---|
| B01 | Every request sits in one conversation list, one thread per customer | dom: `Conversations`; `Linnea Castellanos`; `Teo Lindqvist`; `Noor Haddad` | ok |
| B02 | Each row carries status chips: who needs a reply, what is a draft | dom: `Needs reply`; `Needs review`; `Website visitor`; `1 draft` | ok |
| B03 | The page says what the inbox is | dom: `Website requests and your replies, one thread per customer.` | ok |

Simplified: Sidebar, page header, search, transcripts tab and rows below the fourth are not drawn. Colours, type and corner radii use the engine's brand tokens, not the product's.

["C01",false,0.7,"supported"]
["C02",false,0.8,"supported"]
["C03",false,0.71,"supported"]
["C04",false,0.72,"supported"]
["C05",false,0.78,"supported"]
["C06",false,0.84,"supported"]
["C07",false,0.7,"supported"]
["C08",false,0.8,"supported"]
["X99",true,0.01,"unsupported"]
["C01",false,0.69,"supported"]
["C02",false,0.83,"supported"]
["C03",false,0.71,"supported"]
["C04",false,0.6,"supported"]
["C05",false,0.78,"supported"]
["C06",false,0.86,"supported"]
["C07",false,0.71,"supported"]
["C08",false,0.76,"supported"]
["X99",true,0.01,"unsupported"]

 succeeded in 0ms:
    return [chk(f"{aspect}.lufs", "E1", "integrated loudness -14 LUFS, 1 LU tolerance", i is not None and abs(i - LUFS_TARGET) <= LUFS_TOL, i, f"{LUFS_TARGET:g} +/- {LUFS_TOL:g}"),
            chk(f"{aspect}.truepeak", "E1", "true peak -1 dBTP or lower", tp is not None and tp <= TP_MAX, tp, f"<= {TP_MAX:g} dBTP")]


# ---- frames ------------------------------------------------------------------------------------
def frame_png(video: Path, t: float, dest: Path) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    procs.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1", str(dest)], timeout=120)
    return dest


def ocr(png: Path) -> str:
    p = procs.run(["tesseract", str(png), "-", "--psm", "11"], timeout=120)
    return re.sub(r"\s+", " ", p.stdout or "").strip()


def scene_times(doc_scenes: list[dict]) -> list[tuple[str, float]]:
    """One sample time per scene, inside the scene, after its arrivals and before its exit."""
    t, out = 0.0, []
    for s in doc_scenes:
        d = float(s["dur"])
        out.append((s["id"], round(t + max(d - 1.0, d * 0.75) if d > 4 else t + d * 0.6, 3)))
        t += d
    return out


def label_check(aspect: str, video: Path, scenes: list[dict], work: Path) -> dict:
    """OCR of sampled frames (one per scene) must read 'simplified' in every one: the label is on screen all the time."""
    misses, reads = [], 0
    for sid, t in scene_times(scenes):
        txt = ocr(frame_png(video, t, work / f"label-{aspect}-{sid}.png"))
        reads += 1
        if "simplified" not in txt.lower():
            misses.append(sid)
    return chk(f"{aspect}.label", "E1", "on-screen label 'simplified' in every scene", not misses and reads > 0,
               f"{reads - len(misses)} of {reads} scene frames read it", "all", "missing in " + ", ".join(misses) if misses else "")


def gray_frame(video: Path, t: float, w: int, h: int) -> bytes:
    p = procs.run_bytes(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1", "-vf", "format=gray", "-f", "rawvideo", "-"], timeout=120)
    return p


def region_max(buf: bytes, w: int, x0: int, y0: int, x1: int, y1: int) -> int:
    best = 0
    for y in range(y0, y1):
        row = buf[y * w + x0: y * w + x1]
        if row:
            m = max(row)
            if m > best:
                best = m
    return best


def forbidden_rects(aspect: str) -> list[tuple[int, int, int, int]]:
    """Rects (x0, y0, x1, y1) where no content may be, as the complement of the allowed area."""
    w, h = ASPECT_SIZE[aspect]
    if aspect == "9x16":
        return [(0, 0, w, 288), (0, 1249, w, h), (0, 288, 120, 1249), (889, 288, w, 840), (781, 840, w, 1249)]
    xi, yi = TITLE_SAFE[aspect]
    return [(0, 0, w, yi), (0, h - yi, w, h), (0, yi, xi, h - yi), (w - xi, yi, w, h - yi)]


def parse_tsv_words(tsv: str, min_conf: float = 55.0) -> list[dict]:
["slide-01.png",[{"alpha":1,"color":"rgb(250, 250, 250)","family":"Lyondisplay App","rect":[90,215,625,539],"role":"headline","size":148,"text":"A second AI found","visible":true,"weight":"300"},{"alpha":1,"color":"rgb(132, 1
["slide-02.png",[{"alpha":1,"color":"rgb(250, 250, 250)","family":"Lyondisplay App","rect":[90,217,689,490],"role":"headline","size":124,"text":"Three builds. One","visible":true,"weight":"300"},{"alpha":1,"color":"rgb(132, 1
["slide-03.png",[{"alpha":1,"color":"rgb(132, 125, 255)","family":"Lyondisplay App","rect":[90,189,373,625],"role":"number","size":360,"text":"20","visible":true,"weight":"300"},{"alpha":1,"color":"rgb(250, 250, 250)","family
["slide-04.png",[{"alpha":1,"color":"rgb(132, 125, 255)","family":"Lyondisplay App","rect":[90,34,436,1051],"role":"number","size":840,"text":"0","visible":true,"weight":"300"},{"alpha":1,"color":"rgb(250, 250, 250)","family"
["slide-05.png",[{"alpha":1,"color":"rgb(132, 125, 255)","family":"Lyondisplay App","rect":[90,217,191,368],"role":"headline","size":124,"text":"44","visible":true,"weight":"300"},{"alpha":1,"color":"rgb(250, 250, 250)","fami
["slide-06.png",[{"alpha":1,"color":"rgb(250, 250, 250)","family":"Lyondisplay App","rect":[90,215,775,829],"role":"headline","size":148,"text":"What would you ask a second AI to check in","visible":true,"weight":"300"},{"alp
            out.append((f"{spec['id']}:{k}", re_plain(spec[k])))
    for ln in LABEL_LINES:
        out.append((f"{spec['id']}:label", ln))
    for k, v in UI.items():
        if isinstance(v, str):
            out.append((f"ui:{k}", v))
        elif k == "rows":
            for r in v:
                out += [("ui:row", r[1]), ("ui:row", r[3])]
        elif k == "tabs":
            out += [("ui:tab", t) for t in v]
    if spec["kind"] == "close":
        out += [(f"{spec['id']}:name", name_text(spec, flags)), (f"{spec['id']}:price", price_text(spec, flags))]
    return out


def re_plain(s: str) -> str:
    return s.replace("*", "")


def name_text(spec: dict, flags: dict) -> str:
    return flags["name"] if flags.get("name_approved") is True and flags.get("name") else "NAME PENDING"


def price_text(spec: dict, flags: dict) -> str:
    return spec["price"] if flags.get("price_approved") is True and spec.get("price") else "PRICE PENDING"



 exited 1 in 0ms:
001.png
95:    return {"name_approved": brand.get("name_approved") is True, "price_approved": brand.get("price_approved") is True,

exec
/bin/zsh -lc "jq 'keys, (.items[0]//.items[\"slide-01.png\"])' 07-outputs/acceptance-01/stills/alt.json | head -30 && rg -n -i 'generate cost|cost-probe|11:59:02|22.5 credits' 08-audit/reviews/P07-sol.md | tail -20 | cut -c1-300" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
[
  "beat",
  "items",
  "note",
  "schema"
]
{
  "alt": "Near-black slide. Top left, a small grey label reads Build log; top right, 01/06 in violet. A large pale serif headline reads: A second AI found 45 problems in our work, with the 45 in violet italic. Along the bottom, a grid of 45 empty outlined cells, nine across and five down, over a soft violet glow.",
  "file": "slide-01.png",
  "height": 1350,
  "index": 1,
  "kind": "slide",
  "png_sha256": "9d5831a9d4bd2b66b467fc2366eec361faf3c6de0bc72544808155e633ccc3b0",
  "reading_order": [
    "A second AI found 45 problems in our work.",
    "BUILD LOG",
    "01/06"
  ],
  "width": 1080
}
9035:01-plan/WORKLIST.json:132:    "done_when": "07-outputs/acceptance-01/stills/ holds slide-01..06.png at 1080x1350 and cover-01..03.png at 1080x1920 with alt.json; `engine stills check` passes (30 words or fewer per slide, text 40 px or more, slide 1 headline 9 words or fewer, last slide a questi
9045:08-audit/reviews/P07-brief.md:10:- assets/stills/, assets/generated/ (broll-01: clip.mp4, cost-probe.txt, create.json, job.json, frames/, jev-frames.json, weekly-cap.json, manifest.json, rights.json, ticket-note.md, USE.md)
9046:08-audit/reviews/P07-brief.md:15:07-outputs/acceptance-01/stills/ holds slide-01..06.png at 1080x1350 and cover-01..03.png at 1080x1920 with alt.json; `engine stills check` passes (30 words or fewer per slide, text 40 px or more, slide 1 headline 9 words or fewer, last slide a question, title i
9049:08-audit/reviews/P07-brief.md:28:- `higgsfield generate cost` returned 22.5 credits, logged to cost-probe.txt at 11:59:02Z before the job. Ledger row in data/spend.jsonl (job 25e3ae18-61c0-485d-85e1-00c825b1b83d, seedance_2_0, 22.5 credits, idempotency key). Clip registered as asset ast_7501ab0
9060:08-audit/reviews/P07-sol.md:59:- assets/stills/, assets/generated/ (broll-01: clip.mp4, cost-probe.txt, create.json, job.json, frames/, jev-frames.json, weekly-cap.json, manifest.json, rights.json, ticket-note.md, USE.md)
9061:08-audit/reviews/P07-sol.md:64:07-outputs/acceptance-01/stills/ holds slide-01..06.png at 1080x1350 and cover-01..03.png at 1080x1920 with alt.json; `engine stills check` passes (30 words or fewer per slide, text 40 px or more, slide 1 headline 9 words or fewer, last slide a question, title ins
9064:08-audit/reviews/P07-sol.md:77:- `higgsfield generate cost` returned 22.5 credits, logged to cost-probe.txt at 11:59:02Z before the job. Ledger row in data/spend.jsonl (job 25e3ae18-61c0-485d-85e1-00c825b1b83d, seedance_2_0, 22.5 credits, idempotency key). Clip registered as asset ast_7501ab0ef
9080:08-audit/reviews/P07-sol.md:1437:| Higgsfield cost numbers | Seedance 2.0 = 22.5 credits per 5 s | `inventory.md`: Seedance 2.5 = 35 credits (720p, audio) | Both are true for different models. `higgsfield generate cost` runs before every job and its output goes in the ledger. Defaults: Seedance
9163:08-audit/reviews/P07-sol.md:2321:    "goal": "Build the carousel (six slides at 1080x1350) and cover (1080x1920, title in the centre zone) templates and the stills pipeline, produce one carousel and three covers from a real story beat, and build the Higgsfield b-roll lane: `generate cost` first
9168:08-audit/reviews/P07-sol.md:2331:    "done_when": "07-outputs/acceptance-01/stills/ holds slide-01..06.png at 1080x1350 and cover-01..03.png at 1080x1920 with alt.json; `engine stills check` passes (30 words or fewer per slide, text 40 px or more, slide 1 headline 9 words or fewer, last slide a
9276:08-audit/reviews/P07-sol.md:4209:01-plan/SPEC.md:62:| Higgsfield cost numbers | Seedance 2.0 = 22.5 credits per 5 s | `inventory.md`: Seedance 2.5 = 35 credits (720p, audio) | Both are true for different models. `higgsfield generate cost` runs before every job and its output goes in the ledger.
9285:08-audit/reviews/P07-sol.md:4407:    "goal": "Build the carousel (six slides at 1080x1350) and cover (1080x1920, title in the centre zone) templates and the stills pipeline, produce one carousel and three covers from a real story beat, and build the Higgsfield b-roll lane: `generate cost` first
9290:08-audit/reviews/P07-sol.md:4421:    "done_when": "07-outputs/acceptance-01/stills/ holds slide-01..06.png at 1080x1350 and cover-01..03.png at 1080x1920 with alt.json; `engine stills check` passes (30 words or fewer per slide, text 40 px or more, slide 1 headline 9 words or fewer, last slide a
9332:08-audit/reviews/P07-sol.md:5448:    14	    bin/engine stills broll cost            run `higgsfield generate cost` (free) and print the caps
9390:08-audit/reviews/P07-sol.md:8716:62:| Higgsfield cost numbers | Seedance 2.0 = 22.5 credits per 5 s | `inventory.md`: Seedance 2.5 = 35 credits (720p, audio) | Both are true for different models. `higgsfield generate cost` runs before every job and its output goes in the ledger. Defaults: Seeda
9485:LEDGER {'amount': 22.5, 'cost_probe': '2026-11-19T11:59:02Z higgsfield generate cost seedance_2_0 (5s 720p 16:9, no audio): 22.5 credits', 'created_at': '2026-11-19T12:02:08.081Z', 'id': 'spn_238634860ee31427ecc4', 'idempotency_key': 'higgsfield:25e3ae18-61c0-485d-85e1-00c825b1b83d', 'job_id': 
9501:probe={\"credits\":22.5,\"output\":\"22.5 credits\",\"command\":\"higgsfield generate cost\"}
9504:with patch.object(broll.subprocess,\"run\",return_value=MagicMock(returncode=0,stdout=\"22.5 credits\")) as child:
9806:- **WARN — [broll.py:224](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/stills/broll.py:224):** CLI `--name` accepts absolute paths, traversal and symlink escapes. The pipeline can overwrite `cost-probe.txt`, `rights.json` and other files
9845:- **WARN — [broll.py:224](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/stills/broll.py:224):** CLI `--name` accepts absolute paths, traversal and symlink escapes. The pipeline can overwrite `cost-probe.txt`, `rights.json` and other files

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'from pathlib import Path
import json,subprocess as sp,csv,io
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
base=Path(\"07-outputs/acceptance-01/product\")
zones=json.loads(Path(\"05-brand/safe-zones.json\").read_bytes())[\"adopted\"][\"content_bands\"]
def check(task):
 aspect,src,scene,t,settled=task
 pic=sp.check_output([\"ffmpeg\",\"-v\",\"error\",\"-nostdin\",\"-ss\",str(t),\"-threads\",\"2\",\"-i\",str(src),\"-frames:v\",\"1\",\"-c:v\",\"png\",\"-threads\",\"1\",\"-f\",\"image2pipe\",\"-\"])
 im=Image.open(io.BytesIO(pic))
 w,h=im.size
 tab=sp.run([\"tesseract\",\"stdin\",\"stdout\",\"--psm\",\"11\",\"tsv\"],input=pic,stdout=sp.PIPE,stderr=sp.DEVNULL,check=True).stdout.decode()
 words=[r for r in csv.DictReader(tab.splitlines(),delimiter=\"\\t\") if r[\"level\"]==\"5\" and float(r[\"conf\"])>=45 and r[\"text\"].strip()]
 bad=[]
 for r in words:
  x,y,dx,dy=[int(r[k]) for k in [\"left\",\"top\",\"width\",\"height\"]]
  if aspect==\"9x16\":
   inside=all(any(b[\"y\"][0]<=yy<b[\"y\"][1] and x>=b[\"x\"][0] and x+dx<=b[\"x\"][1] for b in zones) for yy in [y,y+dy-1])
  else: inside=min(x/w,y/h)>=.05 and (x+dx)/w<=.95 and (y+dy)/h<=.95
  if not inside: bad.append([r[\"text\"],x,y,dx,dy])
 txt=\" \".join(r[\"text\"] for r in words).lower()
 return str(src),scene[\"id\"],t,len(words),bad,\"simplified\" in txt,\"pilot build\" in txt,txt if scene[\"kind\"]==\"close\" and aspect==\"9x16\" else \"\"
tasks=[]
for prefix in [base,base/\"v2\"]:
 for k,v in json.loads((prefix/\"scenes.json\").read_bytes())[\"formats\"].items():
  for s in v[\"timeline\"]:
   if prefix.name==\"v2\" and s[\"kind\"]"'!="approve":continue
   d=s["dur"]
   for dt in ([.9,d*.6,d-.3] if s["kind"]=="hook" else [d-.9]):
    tasks.append((k,prefix/v["render"]["output"],s,s["start"]+dt,True))
with ThreadPoolExecutor(3) as e:
 rows=list(e.map(check,tasks))
for row in rows:print(*row)
'"'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 9478ms:
07-outputs/acceptance-01/product/film-16x9.mp4 s01-hook 0.9 27 [] True True 
07-outputs/acceptance-01/product/film-16x9.mp4 s01-hook 3.0 27 [] True True 
07-outputs/acceptance-01/product/film-16x9.mp4 s01-hook 4.7 27 [] True True 
07-outputs/acceptance-01/product/film-16x9.mp4 s02-inbox 12.1 81 [] True True 
07-outputs/acceptance-01/product/film-16x9.mp4 s03-thread 21.1 95 [] True True 
07-outputs/acceptance-01/product/film-16x9.mp4 s04-draft 31.1 103 [] True True 
07-outputs/acceptance-01/product/film-16x9.mp4 s05-approve 41.1 102 [] True True 
07-outputs/acceptance-01/product/film-16x9.mp4 s06-agents 50.1 80 [] True True 
07-outputs/acceptance-01/product/film-16x9.mp4 s07-phone 58.1 68 [] True True 
07-outputs/acceptance-01/product/film-16x9.mp4 s08-close 64.1 38 [] True True 
07-outputs/acceptance-01/product/film-1x1.mp4 c01-hook 0.9 24 [] True True 
07-outputs/acceptance-01/product/film-1x1.mp4 c01-hook 2.4 24 [] True True 
07-outputs/acceptance-01/product/film-1x1.mp4 c01-hook 3.7 25 [] True True 
07-outputs/acceptance-01/product/film-1x1.mp4 c02-draft 9.1 68 [] True True 
07-outputs/acceptance-01/product/film-1x1.mp4 c03-approve 16.1 77 [] True True 
07-outputs/acceptance-01/product/film-1x1.mp4 c04-agents 20.1 70 [] True True 
07-outputs/acceptance-01/product/film-1x1.mp4 c05-close 24.1 25 [] True True 
07-outputs/acceptance-01/product/vertical-9x16.mp4 c01-hook 0.9 24 [] True True 
07-outputs/acceptance-01/product/vertical-9x16.mp4 c01-hook 2.4 23 [] True True 
07-outputs/acceptance-01/product/vertical-9x16.mp4 c01-hook 3.7 23 [] True True 
07-outputs/acceptance-01/product/vertical-9x16.mp4 c02-draft 9.1 70 [['RECREATION', 315, 287, 142, 50]] True True 
07-outputs/acceptance-01/product/vertical-9x16.mp4 c03-approve 16.1 76 [['RECREATION', 316, 287, 151, 50]] True True 
07-outputs/acceptance-01/product/vertical-9x16.mp4 c04-agents 20.1 70 [['RECREATION', 315, 287, 151, 50]] True True 
07-outputs/acceptance-01/product/vertical-9x16.mp4 c05-close 24.1 23 [] True True ( simplified recreation pilot build / invented business pilot build a simplified recreation. invented business. name and price not shown yet price pending
07-outputs/acceptance-01/product/v2/film-16x9.mp4 s05-approve 41.1 105 [] True True 
07-outputs/acceptance-01/product/v2/film-1x1.mp4 c03-approve 16.1 77 [] True True 
07-outputs/acceptance-01/product/v2/vertical-9x16.mp4 c03-approve 16.1 78 [['RECREATION', 316, 287, 151, 50]] True True 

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
/bin/zsh -lc "python3 -B -c 'from pathlib import Path
import hashlib,json,re
d=Path(\"07-outputs/acceptance-01/product\")
h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
rd=lambda p:json.loads(p.read_bytes())
j=rd(d/\"jev.json\"); cr=d/\"capture\"; r=rd(cr/\"receipts.json\")
assert j[\"receipts_sha256\"]==h(cr/\"receipts.json\")
shots={}
for rr in r[\"receipts\"]:
 shots[rr[\"state\"]]=rr[\"screenshot_sha256\"]
 for n,dig in [(\"screenshot\",\"screenshot_sha256\"),(\"dom_text\",\"dom_sha256\")]:assert h(cr/rr[n])==rr[dig]
 print(rr[\"receipt_id\"],rr[\"action\"],rr[\"state\"],rr[\"build\"][\"served_build_id\"])
for ver,v in j[\"versions\"].items():
 root=d if ver==\"v1\" else d/ver
 cc=rd(root/\"claimcheck.json\"); source=rd(root/\"scenes.json\")
 assert all(h(root/f[\"render\"][\"output\"])==v[\"films\"][k]==cc[\"inputs\"][\"films\"][k] for k,f in source[\"formats\"].items())
 assert h(root/\"fidelity.md\")==cc[\"inputs\"][\"fidelity_sha256\"] and h(root/\"scenes.json\")==cc[\"inputs\"][\"scenes_sha256\"]==v[\"scenes_sha256\"]
 for pair in v[\"pairs\"]:
  state=pair[\"state\"]
  for flavor in [\"film\",\"capture\"]:
   assert h(d/pair[flavor+\"_file\"])==pair[flavor+\"_sha256\"]
   probs=pair[flavor+\"_probabilities\"]
   assert max(probs,key=probs.get)==state
  assert shots[state]==pair[\"capture_screenshot_sha256\"]
 print(ver,\"pairs\",len(v[\"pairs\"]),\"states\",len({p[\"state\"] for p in v[\"pairs\"]}),\"sol/jev\",[(c[\"id\"],c[\"sol\"][\"verdict\"],c[\"jev_p_supported\"]) for c in cc[\"claims\"]])
 print(\"fidelity behaviours\",re.findall(r\""'^'"\\| (B\\d+)\",(root/\"fidelity.md\").read_text(),re.M))'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 -B -c 'import io,json,subprocess as sp,runpy,re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
gate=runpy.run_path(\"06-templates/motion/_tools/hg7.py\")
tpl=runpy.run_path(\"06-templates/video/product-v1/template.py\")
b=Path(\"05-brand/brand.json\")
policy=gate[\"load_policy\"](b,b.parent/\"claims.md\")
brand=json.loads(b.read_bytes())
spec={\"price\":\""'$49"}
for n,p in [(False,False),(True,False),(False,True),(True,True)]:
 flags={"name_approved":n,"price_approved":p,"name":"Halcyon Ledger"}
 print(n,p,tpl["name_text"](spec,flags),tpl["price_text"](spec,flags))
p=Path("07-outputs/acceptance-01/product")
for root in [p,p/"v2"]:
 texts=[]
 for fmt in json.loads((root/"scenes.json").read_bytes())["formats"].values():
  for scene in fmt["scenes"]:texts+=tpl["scene_texts"](scene,brand)
 hits=gate["scan_texts"](texts,policy)
 canvas=[s for _,s in texts if re.search(r"'"\\bcanvas\\b\",s,re.I)]
 print(root,len(texts),\"hg7\",hits,\"canvas\",canvas)
im=Image.new(\"RGB\",(1280,720),\"black\"); draw=ImageDraw.Draw(im); font=ImageFont.truetype(\"/System/Library/Fonts/Helvetica.ttc\",80)
draw.text((80,200),\"Halcyon Ledger\",fill=\"white\",font=font);draw.text((80,380),\"Only "'$49 a month",fill="white",font=font)
buf=io.BytesIO(); im.save(buf,format="PNG")
vid=sp.run(["ffmpeg","-v","error","-f","image2pipe","-i","pipe:0","-vf","tpad=stop_mode=clone:stop_duration=1","-c:v","libx264","-pix_fmt","yuv420p","-f","matroska","pipe:1"],input=buf.getvalue(),capture_output=True,check=True).stdout
frame=sp.run(["ffmpeg","-v","error","-i","pipe:0","-frames:v","1","-c:v","png","-f","image2pipe","-"],input=vid,capture_output=True,check=True).stdout
ocr=sp.run(["tesseract","stdin","stdout","--psm","11"],input=frame,capture_output=True,check=True).stdout.decode().strip()
print("OCR:",ocr,"HG7 findings:",gate["scan_text"](ocr,dict(policy,names=["Halcyon Ledger"])))'"'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 -B -c 'from pathlib import Path
import json,hashlib,subprocess as sp,io
from PIL import Image
rd=lambda p:json.loads(p.read_bytes())
h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
d=Path(\"07-outputs/acceptance-01/stills\")
audit=rd(d/\"audit.json\")[\"files\"]
source=rd(d/\"source/beat.json\")
jev=rd(d/\"jev.json\")
def png(path,vf):
 return Image.open(io.BytesIO(sp.check_output([\"ffmpeg\",\"-v\",\"error\",\"-i\",str(path),\"-vf\",vf,\"-c:v\",\"png\",\"-frames:v\",\"1\",\"-f\",\"image2pipe\",\"-\"]))).convert(\"RGB\").tobytes()
for i,(name,res) in enumerate(jev[\"covers\"].items()):
 p=d/name
 assert Image.open(p).size==(1080,1920) and h(p)==res[\"png_sha256\"]==audit[name][\"sha256\"]
 title=source[\"covers\"][i][\"title\"]
 assert res[\"event\"][\"options\"][res[\"event\"][\"choice\"]]==source[\"covers\"][i][\"event\"]
 geom=[r[\"rect\"] for r in audit[name][\"audit\"][\"runs\"] if r[\"role\"]==\"title\"]
 print(name,\"text bounds\",min(x[0] for x in geom),min(x[1] for x in geom),max(x[2] for x in geom),max(x[3] for x in geom))
 for variant,result in res[\"readback\"].items():
  small=d/result[\"file\"];sent=d/result[\"sent_file\"];w,ht=Image.open(small).size
  vf=(\"crop=1080:1350:0:285,\" if variant==\"thumb160\" else \"\")+f\"scale={w}:{ht}:flags=area\"
  assert png(p,vf)==Image.open(small).convert(\"RGB\").tobytes()
  assert png(small,f\"scale={2*w}:{2*ht}:flags=bicubic\")==Image.open(sent).convert(\"RGB\").tobytes()
  assert result[\"sent_sha256\"]==h(sent) and result[\"options\"][result[\"choice\"]]==title
  print(variant,w,ht,title,result[\"probability\"],\"event\",res[\"event\"][\"probability\"])
alt=rd(d/\"alt.json\")
for a in [a for a in alt[\"items\"] if a[\"kind\"]==\"slide\"]:
 p=d/a[\"file\"]; prop=audit[p.name]
 assert h(p)==a[\"png_sha256\"]==prop[\"sha256\"] and (d/\"source\"/(p.stem+\".html\")).stat().st_size>0
 print(p.name,Image.open(p).size,a[\"reading_order\"],\"font min\",min(r[\"size\"] for r in prop[\"audit\"][\"runs\"] if r[\"visible\"]))
pack=Path(\"08-audit/acceptance-01/blind/still/carousel/pack\")
key=rd(pack/\"sealed/key.opened.json\")
assert key[\"items\"][\"candidate\"][\"source_sha256\"]==h(d/\"slide-01.png\")
for judge,labs in key[\"labels\"].items():
 ballot=rd(pack/\"ballots\"/(judge+\".json\"))
 label=next(l for l,r in labs.items() if r==\"candidate\")
 nums=list(ballot[\"items\"][label][\"scores\"].values())
 print(judge,sum(nums)/len(nums),len(list((pack/\"judges\"/judge/\"items\"/label/\"frames\").glob(\"*.png\"))),\"first\",labs[ballot[\"ranking\"][0]])'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 36ms:
Traceback (most recent call last):
  File "<string>", line 17, in <module>
KeyError: 'scene_texts'
False False NAME PENDING PRICE PENDING
True False Halcyon Ledger PRICE PENDING
False True NAME PENDING $49
True True Halcyon Ledger $49

 succeeded in 224ms:
R01 open / home 26a948cc7097
R02 click nav link Inbox inbox-list 26a948cc7097
R03 click conversation Linnea Castellanos thread-open 26a948cc7097
R04 fill reply, click Save draft draft-saved 26a948cc7097
R05 click Approve and queue approved-queued 26a948cc7097
R06 click nav link Agents agents 26a948cc7097
R07 set viewport 390x844, click nav link Inbox phone-inbox 26a948cc7097
v1 pairs 12 states 6 sol/jev [('C01', 'supported', 0.7), ('C02', 'supported', 0.8), ('C03', 'supported', 0.71), ('C04', 'supported', 0.72), ('C05', 'supported', 0.78), ('C06', 'supported', 0.84), ('C07', 'supported', 0.7), ('C08', 'supported', 0.8), ('X99', 'unsupported', 0.01)]
fidelity behaviours ['B01', 'B02', 'B03', 'B04', 'B05', 'B06', 'B07', 'B08', 'B09', 'B10', 'B11', 'B12', 'B13', 'B14', 'B15']
v2 pairs 12 states 6 sol/jev [('C01', 'supported', 0.69), ('C02', 'supported', 0.83), ('C03', 'supported', 0.71), ('C04', 'supported', 0.6), ('C05', 'supported', 0.78), ('C06', 'supported', 0.86), ('C07', 'supported', 0.71), ('C08', 'supported', 0.76), ('X99', 'unsupported', 0.01)]
fidelity behaviours ['B01', 'B02', 'B03', 'B04', 'B05', 'B06', 'B07', 'B08', 'B09', 'B10', 'B11', 'B12', 'B13', 'B14', 'B15']

 succeeded in 792ms:
cover-01.png text bounds 90 403 875 1447
180x320 180 320 45 problems found 1.0 event 0.99
thumb160 160 200 45 problems found 1.0 event 0.99
cover-02.png text bounds 90 501 855 1365
180x320 180 320 20 of 45 problems could break the build 1.0 event 1.0
thumb160 160 200 20 of 45 problems could break the build 1.0 event 1.0
cover-03.png text bounds 90 625 730 1314
180x320 180 320 One fix needs a phone 1.0 event 0.99
thumb160 160 200 One fix needs a phone 1.0 event 0.99
slide-01.png (1080, 1350) ['A second AI found 45 problems in our work.', 'BUILD LOG', '01/06'] font min 40
slide-02.png (1080, 1350) ['Three builds. One tough reader.', 'Data and manifests', '14', 'The approval gate', '17', 'Motion blocks and brand', '14', 'BUILD LOG', '02/06'] font min 40
slide-03.png (1080, 1350) ['20', 'could break it', '25', 'would bite later', 'Sorted by how much they hurt.', 'BUILD LOG', '03/06'] font min 40
slide-04.png (1080, 1350) ['0', 'false alarms', 'Each finding was read against the code first. All 45 were real.', 'BUILD LOG', '04/06'] font min 40
slide-05.png (1080, 1350) ['44 fixed. One needs a phone.', 'It needs a real phone screenshot. We cannot fake that one.', 'BUILD LOG', '05/06'] font min 40
slide-06.png (1080, 1350) ['What would you ask a second AI to check in your work?', 'BUILD LOG', '06/06'] font min 40
carbon 3.1666666666666665 1 first comparison
grok 3.8333333333333335 1 first comparison
opus 3.8333333333333335 1 first candidate

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n '"'^def .*text|''^def body|CLAIMS.*TICK'"' 06-templates/video/product-v1/template.py 03-pipelines/product/tick.py && rg -n -i 'ground|second reader' 08-audit/acceptance-01/blind/still/carousel/pack/judges/carbon/items/A/timeline.json && jq -c 'select(.type==\"E2\" or .id==\"E2-claims-tick\")' 08-audit/acceptance-01/decisions.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
03-pipelines/product/tick.py:37:def body(text: str) -> str:
03-pipelines/product/tick.py:48:def digest_for(version: str, films: dict[str, str], claims_text: str) -> str:
03-pipelines/product/tick.py:57:def card_text(version: str, digest: str, films: dict[str, str], n_lines: int) -> str:
06-templates/video/product-v1/template.py:83:def texts(spec: dict, flags: dict) -> list[tuple[str, str]]:
06-templates/video/product-v1/template.py:108:def name_text(spec: dict, flags: dict) -> str:
06-templates/video/product-v1/template.py:112:def price_text(spec: dict, flags: dict) -> str:
06-templates/video/product-v1/template.py:265:def toast(cid: str, fs: float, x: int, y: int, text: str, narrow: bool = False) -> str:

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'from PIL import Image,ImageOps,ImageDraw,ImageFont
from pathlib import Path
import subprocess as sp,io,base64
p=Path(\"07-outputs/acceptance-01\")
out=Image.new(\"RGB\",(900,960),(35,35,35))
for i,s in enumerate(sorted((p/\"stills\").glob(\"slide-*.png\"))):
 im=Image.open(s).convert(\"RGB\");im.thumbnail((183,229));out.paste(im,((i%3)*190,(i//3)*237))
for i,s in enumerate(sorted((p/\"stills/readback\").glob(\"*-thumb160.png\"))):
 im=Image.open(s).convert(\"RGB\");out.paste(im,(i*173,474))
for i,t in enumerate([\"0.9\",\"2.6\",\"4.6\"]):
 im=Image.open(io.BytesIO(sp.check_output([\"ffmpeg\",\"-v\",\"error\",\"-ss\",t,\"-i\",str(p/\"product/film-16x9.mp4\"),\"-frames:v\",\"1\",\"-vf\",\"scale=448:252\",\"-c:v\",\"png\",\"-f\",\"image2pipe\",\"-\"])))
 out.paste(im,(0 if i==0 else 452,700 if i==0 else (i-1)*270))
buf=io.BytesIO();out.save(buf,\"JPEG\",quality=84);print(base64.b64encode(buf.getvalue()).decode())'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 423ms:
/9j/4AAQSkZJRgABAQAAAQABAAD/2wBDAAUEBAQEAwUEBAQGBQUGCA0ICAcHCBALDAkNExAUExIQEhIUFx0ZFBYcFhISGiMaHB4fISEhFBkkJyQgJh0gISD/2wBDAQUGBggHCA8ICA8gFRIVICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICD/wAARCAPAA4QDASIAAhEBAxEB/8QAHwAAAQUBAQEBAQEAAAAAAAAAAAECAwQFBgcICQoL/8QAtRAAAgEDAwIEAwUFBAQAAAF9AQIDAAQRBRIhMUEGE1FhByJxFDKBkaEII0KxwRVS0fAkM2JyggkKFhcYGRolJicoKSo0NTY3ODk6Q0RFRkdISUpTVFVWV1hZWmNkZWZnaGlqc3R1dnd4eXqDhIWGh4iJipKTlJWWl5iZmqKjpKWmp6ipqrKztLW2t7i5usLDxMXGx8jJytLT1NXW19jZ2uHi4+Tl5ufo6erx8vP09fb3+Pn6/8QAHwEAAwEBAQEBAQEBAQAAAAAAAAECAwQFBgcICQoL/8QAtREAAgECBAQDBAcFBAQAAQJ3AAECAxEEBSExBhJBUQdhcRMiMoEIFEKRobHBCSMzUvAVYnLRChYkNOEl8RcYGRomJygpKjU2Nzg5OkNERUZHSElKU1RVVldYWVpjZGVmZ2hpanN0dXZ3eHl6goOEhYaHiImKkpOUlZaXmJmaoqOkpaanqKmqsrO0tba3uLm6wsPExcbHyMnK0tPU1dbX2Nna4uPk5ebn6Onq8vP09fb3+Pn6/9oADAMBAAIRAxEAPwD46ooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKAJrX/j9g/66L/Ot7U/+QZL+H8xWDa/8fsH/XRf51van/yDJfw/mKAObooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKANLRv+P1/+uZ/mKm1v/l3/AOBf0qHRv+P1/wDrmf5iptb/AOXf/gX9KAMeiiigAooooAKKKKACiiigAooooAKKKUVQC0UUUAKKQ8miimAq9aeKaOlOFIBacMUgFOFNAL0pBR1NOFPcQUtFKBVoYo4FLRTgKYABTwKAKcBQAYpaMU4CqSEJinAUu005QaYhNtOxTgtKBTAbjFOxS0uKdgG4pcU7FLgU7ANxSYqTFGOaBDKKfijaadgGYpKk20beaYDMUhFSbaTFFgI8UmKlKU0rQK4ykqTAppUdqLANpCKdikpWHcjIxTKmIBprCoaGR4pKcaaRSGNNIRTu1FS0MZTenenmmkUgGGmnpTz6U00wG0UdKO1SwDNFKOlFQBRqW2aNbyBpgDEJFL5Gflzz+lRUd6zA7+51HwfL4ieVVtltgI3JFudrbZyxUAIvJjwPugdiT1OTY3mkLZ+H0vJbQrFeSPdp9ny4jO3buYL8wHzcZPUfhzG1f+ei/kf8KNq/89F/I/4UAdJpsuiWWj6la3s9rdSFvkKwszSDynC7GKgriQoT06Hr0rL0U2QvpV1CSOOOS2mRXlUsqyFCEPAJ+9jnHFZ+1f8Anov5H/Cjav8Az0X8j/hQB0lrc6DB4cltbnyZ51kYELEd8p8yMq6uRwuwSDGR16c8VvE0+l3GoxSaXLFIhRt3lQeUq/O20YwMkLt5x7ZOM1ibV/56L+R/wo2r/wA9F/I/4UANop21f+ei/kf8KNq/89F/I/4UANop21f+ei/kf8KNq/8APRfyP+FADaKdtX/nov5H/Cjav/PRfyP+FADaKdtX/nov5H/Cjav/AD0X8j/hQA2rWnPax6raSXyb7VZkMy4zlNw3DH0zVfav/PRfyP8AhRtX/nov5H/CmnZ3A6S/vtEfUtS+zwwNDLZBI3EX/LcBcsvyjbnnnAqDTrjSLe60pLoRvGqSyTyFN2JGBCA8HIXCHoeSeDWFtX/nov5H/Cjav/PRfyP+Fb+3fNzWX9O4rHT3t14am0/WVto1hmkuTJblUOSvy7VX5eFzvJ5U/d69K5anbV/56D8j/hTaipUdR3aS9AJrX/j9g/66L/Ot7U/+QZL+H8xWDa/8fsH/AF0X+db2p/8AIMl/D+YrIZzdbXhi40611oy6n5XkeRIq+am5Q5X5f4W799prFpQATyQPrQB1N9d+HJNN1E2awpM0syW6eQQ21pkdGBxgAIrjrnnGOaffzaLeXupIt7YIJbO3W3lS3ZEWRSnmcKmQTh+cc561ym1f+ei/kf8ACjav/PRfyP8AhQB0GoXWjyeFLG3gELXyLGD5cO10IMnmb2wN2cx45PTt3o2wsZfDl5FJcQwXqzpJH5iMS6BHBUEA45K8HArN2r/z0X8j/hRtX/nov5H/AAoA7M6h4ZM9iUFspWKQIxtuICYkCiQbTvIkEhzhuoPPQctqjWraxeNYtutTMxibZsyuePl7fSqu1f8Anov5H/Cjav8Az0X8j/hQA2inbV/56L+R/wAKNq/89F/I/wCFADaKdtX/AJ6L+R/wo2r/AM9F/I/4UANop21f+ei/kf8ACjav/PRfyP8AhQA2inbV/wCei/kf8KNq/wDPRfyP+FADa3PC9zpNrqzyawiND5eF8xN6g71JyMHqoYdO/bqMXav/AD0X8j/hRtX/AJ6L+R/wq6c3CSkugG3cy6dJ4dht4JbUTvclseUVkhTLYy2PmzkE88BVwM5q/Y33huO51gXMEZhKCO1zHneioy5HBwxOxs8c557Hldq/89F/I/4UbV/56L+R/wAK1VdpppLQVjZ1eXRpdI0tdPAS5jjCzKFxk7RuZjgZJfdjkjGOnSsSnEADhwfbBptZTnzu7QzS0b/j9f8A65n+YqbW/wDl3/4F/SodG/4/X/65n+YqbW/+Xf8A4F/SoAx66bQ7vQ4PDWq2+orCbuXd5O+Lc3+qYLtO04+cqfvL684xXM04AEcsB9c0AdlHfeG11vSJontEgE5mufMtiypGY412MNpydyueAR82c81jsdNk0uzd7q2+1QXcjTosTAzIWTaRhcY4bg4x6Vi7V/56L+R/wo2r/wA9F/I/4UAbfii50u61VZNL8llAfe8EPlI2ZGKYXA6IUBOByO/UywPoiXGg3c0sDRRIqXkHlsW3b3O5hjDDBXuSQMVz+1f+ei/kf8KNq/8APRfyP+FAHYG98Numoq0lukrxIDKlr8szCAhvLBX5My4P8Pr2xXG07av/AD0X8j/hRtX/AJ6L+R/woAbRSkAdGB+lJTQBSikp1MAooooAKKKVaYDqdTRTwKQCinUgoqgFFKOtApapIQq06kHSnCqGKBTgKRRTwKSAUClFHQUo+lWkJsUCnbacq07FMQAU4CgCnAUwExTgKUCnAVVhDQtOxTgKXFMBmKXbT8UoXNMBm2l2ipAuKXbmnYRFtFOwalCUu2iwXIQpo2VPtHejb7VVhXINp9KQp7VYxSbfanYVyvtwaCo9KnK0zbSsK5DsFNK+lTkU0iiw7kBUimketTkUwrxzSsO5DimkVIRTSKlodyIj86Z9amIFMIqGikR0lOIxzSVIDSKaRUnamVNihhHtTT0qQioyO1ADTSUpFFDABRR+NFZgUaKKKyAKK1fDukprviSx0qW8Sxt55B593IMrbRDmSRvZVBP4UviXQL7wt4r1Pw7qSgXWn3DQOR0fB4YezDBHsRQBk0UUUAFFFFABRRRQAUUUqkBgWG4A8jOM0AJRXbeP7HSLW18HXWkaVFpi6hoMd1PHE7uHl8+ZC5LknJCCuJoAKKKKACiiigAooooAKKKKAJrX/j9g/wCui/zre1P/AJBkv4fzFYNr/wAfsH/XRf51van/AMgyX8P5igDm6KK0dGGkf2ora6tw1gscjOls4SR2CNsVWIIGX284PGaAM6iuzOj+Gx8NU8VfZNRNy2rNp3kfa02bBCJN2fLznnHpV69g8OTfDfxBPoemBY7fU9NW3ubjEl0okgmMsbOAARvTso+6KAPPqKUghipBBHBB6ijaxYKFOT0GOtACUUu1t2zad2cYxzn0o6NgjkHkGgBKK7Lx1bWqyeG57DTILMXGg21xMlrGVUuS4Zz15OBkmuNoAKKu6XDpk96Y9WvprK28qRhLDB5zFwhKLtyOGbAJzwDnBrpbuCyf4LaXfLp1rDerrlxbPcxpiSWMW8TBWbPIBZsfWgDjaK7LwJbWtyPEcV7pdvdJ/Yd7NDLPGWMMiR7lZD0DAjrXH7HKFwjbAcFscA+maAG0UUUAFFFFABRRRQAUUUUAaWjf8fr/APXM/wAxU2t/8u//AAL+lQ6N/wAfr/8AXM/zFTa3/wAu/wDwL+lAGPRRRQAUUUUAFFFFABRRRQAUUUUwCnU2nUwLH2G+/wCfK4/79N/hR9hvsf8AHlcf9+m/wpxGpLuBF0Nq7mzu4X1Pt70mdQwTm6wF3n733f730960suzEQvFJE+yaJ4264dSD+tIBgVIY7qV8mOaRsE8gk4HJ/ChoJokR5YZI1cZVmUgN9PWpa7DGinipEtbl9hW2mbzMlMRk7sdccc0gjkJCrGxJGQApyR60KLAbSiggqSrAgjgg8EUDpT6iFFOApKeOlWMKcBSCnikA4CnCkFOFUgFAzUiqB2pFFPFUIUCncUYpQKBAB6VIFpBT6pAGAKUClAxzS1QhMU4ClAp4XjNMBoWnBaeAKcBTSJuMCinBafilxVJE3G7fajbUoXIpwQZqkhXIdtLs9qn2CjAqrEkGyjZU5UGjaKdgK5WmlOKsFaaRinygVjGKaUqyaaQKVgKhXFMK1bIBHNRFfSpsO5WZajK1YIpjDipaKTK5HrTTUpFMNQ0UmQkUwj0qU+lMbrWbRQztSEU7oc0hrNlIbUeTmpDUZ60wGnrTT1pxptJjCiiiosBSoopy7Q6lwSmeQpwSPY84rEDpNKXT9P8ACt5d6jLcwyao32SA28au3lIQ0p+ZlwC3lrn2cV1XjcWni34daF4506Sae70oJoOsNMgWRiqk2szAE/ejBjznrEPWuQ8Sa5pGswaZFpmhPpK6farahftfnLIAzMXIKDDMzEnBx7Vd8IeL7Tw1pniDTL/RDrFnrtn9knga68lUw6ukq4U/vEZcg9OTwc0AYOiRaZP4i02HW7h7bS5LqJbuaMZaOEsA7D3C5NenXvw01W68V+GfCLaNplvaazqPlWHiTS5DNb3lueuGDFWZR82Dh+xry/TLy2sNbtb6fT47+1gmDvaTsdsyA8oxGOo4yPrXSWfju88PpaW/hIXOnW1pqseswrdTidknjUqmMKoxhiDx83GelAFhLjwGNG8Qafd2im5MR/sie3jlE8c4kGFlZiFZGTcG44OMYqfW7PRvh38Qrjw1q3hy28QQaeEhvRPLJE80hjDOY3Q/uwC2FODwATnOKyfFGveF9evbrU9O8Jy6Rf3rGSaNL/zLWN2OWMUewMoJzhS5Az3q/wCIfG+j+L4rbUPEnhuaXxFDbx28uoWl6IUvQihUeaMxt8+0AEqy5x0B5oAj1nSbbwjovhTURYW99ca7ZNqbC7UyRxxmZ40iABGTiMkt1+YAYxz2mm+FPBt146+G2qJoIm0HxqRFNpj3MgFnMsxhmCMDuK5wy7icZwc4rg38YW2p+CrDwx4h0p7pNJeRtMvLafypbeORtzwtuVg8e75h0KknnBxUuj+PJdM8V+F9Xl077TZeGGVrCwE+xQRIZSXfaSSzkliAM8AYAFAGr4Zh8O67B4m8PTeGrWL7FpV5fWeoJJJ9qSWBS43tu2srBSCu0DnjGKxdV0mPwlpPhq7mtIL291mx/tM/aVLxxxNI6IgXIySIyxJ/vADGDlnh3xVYaBrWs340WW5j1KyubFYTd7TCk6FWO7Z8xAPHAHrmrcvjPStV8GaX4f8AEnh+a+n0RXi02/trwQSLAzF/JlBRg6hiSCNpGSKAND4p3Vre2/gS6s9Pj06GTw3ERbROzJGftE+dpYk4JycEnGcZ4rzmup8TeLLfxHougWX9gwWVzo9n9hFxFM5EsQld1Gw8AjzCCcknrXLUAFFFFABRRRQAUUUUAFFFFAE1r/x+wf8AXRf51van/wAgyX8P5isG1/4/YP8Arov863tT/wCQZL+H8xQBzdFFFAHfPbXH/DPUM/kSeV/wkz/PsO3/AI9F70nh+51Gw+D3ii+09pYHXV9OUXEYIKfu7ro38J9xzz71yMB1q7tGgtjf3Fsg+ZI97oo9wOBVZbq5S3a2S5lWBjlog5Cn6jpQB7jpVxrFz8TvAl3NHLPd6t4aP2x3h3td4juUy+R85KogJPXAzXK6CdU1/wCH3iLVXNzrHiHRms4oomkczW+n5l8wx7TuCrIYgcfdB7AmvPBqWoh0cahdBkG1W85sqPQc8Ckgv761vRfWt7cQXQzieOVlkGevzA5oA9Ujn1HxV4S8SeJG0UP4o04adE0UKyJObFUdHuOu9mLLCHf0xngmvP8AxVreo+INbTUNWsktLsW0MDbUZWlCIFWR9xJZyAMsevWsyLUdRgv/AO0INQuYrzJP2hJmWTJ6/MDmoJZZZ5nmnleWVzlndizMfUk9aAPUvEl54v0Cb4f3OjG9sZJNDtGgaJSqzOJH+Vuz9gVbIwemDWh47ig1nwvrX/CH2ZutLs/F1wYEsot6wpJCpXaFHCFlfb244ryQajqItXtBqFyLd23NF5zbGPqRnBNMgu7u1SVLW6mgWZdkgikKh19DjqPY0Ae3pDrUXxxsnltJf+Jh4aQu3kBhN/xKPmKnGD8w5K9xWB4P0zTr/wAC+DrXxADDo1x4yaG6lkyqBDDbhgW7DqCe3Nec2C6vdSSyWNzMHtrdmZhPsKRKMkDkcADoKqNd3T2/2d7qZoc7vLMhK59cdKdmlcD1fwtaeNrTxD448P39rqELPo2oxTWPlsELrGSqonTjGRt7dOM1Tkihuvh3JZeZqHhnV7LSFlmtZRmx1m280Mrjuk2WHUEMU6qeK86l1XVJ2iafU7uUwp5cRedmMaYxtXJ4GOMConvLyS0Szku5ntozlIWkJRfoucCkA6/0+/0u+ex1OynsrqMAvBcRmN1yAwyp5GQQfoarVJPPPczNNczSTytjLyMWY4GByfYVoaFoOq+JdXj0nRrdbi8lBKo0qxggAk8sQOgPHWgDLoo6jNFABRRRQAUUUUAaWjf8fr/9cz/MVNrf/Lv/AMC/pUOjf8fr/wDXM/zFTa3/AMu//Av6UAY9FFFAHQ6VpWlRaeuteJJ5o7J2K29rbY867I6kE8KgPBY9+BXVaFqvwz1bUYNGv/Bj6dHcMIkvFvXkZWPALdMc9+fpXn17fTX80by7VWKJYY0X7qIowAP1P1JNWvD2nzar4n0zToATJPcxrx2G4En8Bk16FGvyTjCnFNeaTv8Aft8rEtGj438Lt4R8WXGkCVpoNolgkYcsjdM+4II/CodC8PjULG81rUZmtNGsMedMoy0jn7sUYPVj+QHJrpvive/278UHsrAea8Cx2SgfxSZJI/NsfhU3xNEGgWGh+BbFh5VhB9puSP8AlrM/8R/U/wDAq6KuHpQq1qi+CDsl3b2XovyQk9EcjaavpEV+ouvDlrJppbDx7384L6iTP3vwx7VZ8aeGB4Y1uOK2ma5068iW5s5m6vG3Y+4/w9a5mvVvHkQn+D/gbUJBmVI/J3d9pT/7AVhSiq1CpzLWNmvvs1+I3ozymiiivOKFoIyCKBS0wOibxbfSTXkkkMbLcx+UFHHlLhvunHXLE5NOHiucMWFmuTFs/wBacbsg5/3ePu9KyNN0nUdXluItMtJLqS2t5LuVUHKRRrudvoBzVMGun6zV/mFZG/8A8JJJ5aIbTCrEI2KTMrMw2fMCOg/drx9efTKuL2W6t7SF87bWIxLyTkFmbPt97H4VW4NLUSrTmrSYWNmDXpY7ywmkgDpZQ+SiI2wt8pGS2M96fZ6/JYXFld2lvsurSBoFkZ9wYHdztx1G4/WsOlzTVeotU/6/pBYtXVw13fXF24CtNI0hAOcEnP8AWohxUYNPDCs+a7uxjqcDTPpS5qkwJBTgaiBx3pwIJGTj39KYEwNPBq/4g0f+wNYGni8S9U28Fys0aFAyyxJKODzwHA/CswPTTAnDVIDmq4ar0+mahaaZY6nc2rx2d/5n2aY/dl2NtfH0JH51VxEYNOBquHp4cUwJwaeDVcOPWnB6pMRYDU7cKrh6du96dxFgNTw1Vg4p4cetWhMshhTgwqsHp4fBqkQywDTs1CHpweqRJOpp4aq4anbqtEk+aM1DvpQwq0BLmim596TPvTJHU3r1oyMdaYTQMG60wmlzTSalsLiGo2604tio2NSwuMNMbinMaiZves2UMY0w05jxUbVDZSGsfSoznGaczYFRE+9ZNloCaQmkLYphPFRc0Qpamk0hINA9aV7DE5oxRSZ9qm4BiijPtRSuBSooorIDT0DR5fEHiOw0WGeK2a7mWMzzHEcK/wAUjnsqrlj7A03XdGvvDviLUdB1OLyr3T7h7aZf9pTg49j1Hsa1dGhsrTw1qF/fXrWcl+fsNsywmQlBhpjgEY4KLn0dhXVfEKO28T+DdA+IVhcteXCKuia1IY9jG5iT9xKwyf8AWQgDPdomoA5i18JQXPw7vfGR1tI4rO8isXtDbsZDLIjOuDnbtwjZJI6dK5btXoenf8m4+Iv+xlsP/Se4rhtPkt4tTtpLu2+1QLIpeHeU3jPTcOlAHW6hbaD4K8YjQ9Z8PprsdmiJqCvcyQO0rIGdYmQ4TYW2glWyVJI5wOKcqZGKKVQk7QTkgdhnvXtfjfRNG8W/HLxpp8Gm3FjJp1xf6nfXa3XmeZBAjOyJGVAViQoBycZ6GuS8GaHoHjo6h4bj006Xros57zTbqKd3Sd4YzI0MquSPmRWwy7cEDIIPAB5/RXYeLNH0LStJ8GajptrdJHq2lG8u45bgOzSC5miO1toCgiMY4OPeutt/Bfg1vj/H4KmstQOj3iQLAFuwJIWktFl3M2358M3Qbc0AeRU5NgkUyBmTPzBTgkex7V3mgWHhTxH4Z8TWkeiTWWo6Tpb6nbagLtnaUxyIrJLGfkwyucbQCCByay9U0e28Jw6I2p2EepXepWMepNDLI6RxxSE+Wo2EEsVAYnOBuAxwaAJ/iBpGi6Tf6C2hWctpbX+iWl88c0xmbzZFJc7sDuOwFcdXovxbksZtY8Ly6ZayWtm/hqwaKCWTzGjXa3ylsDdj1wK5bStH1CSyOrW+ny3ZDFIERNwLjqzey+nc+wNXCDm7ICpf6PeaclgLhQJb6Lzo4h95VLFVz6E4PFW7nSNGtoZyfEsUtxECPIjtZMs442hiMde9anipb7RfFWmvd2jn7Ha26p52QJWVAznPf52b8apyWOm6h4Ku9at7U2V3Y3UUEirKzpOsgYg/NkhgV9cEGuyVKMZzglqujv0Wu1vXUm5zdFFFcBQUUUUAFFFFAE1r/wAfsH/XRf51van/AMgyX8P5isG1/wCP2D/rov8AOt7U/wDkGS/h/MUAc3XVfDvw7beLPiRonh+8LC1upiZghwzoiM7KD2JCkD61ytaWg63qHhrxHp3iDSZRFf6dOlxA5GQGU5GR3B6EdwaAB9d1Q6ib61vJrBw+6JLSRolgHYIFIwBXpGoaLH8Q9A8Ea8bqy0zXdY1CfQ765lUrHdTJ5RinYIp+dlmCsQOSoY8kmuP8RzeD9Y1ObWNGa60X7Uxll0uSDzUgc8ssUgYbkznAYAgcc4zU+jeK7a08ReEvtQmh0Pw9epdiONQ8kjearyORkAu2xV64AVR2yQCtJ4QH/CP6vqNtrlndXWjFTfWaI4ZEaQRb1cja4DsoOP7wIyKni+H+rm21MXUqWV9p9kb97W4R03RhQxUPjb5m0g7PqM54p1jreiW1n43ge4ui2tQCGzItxjIuY5sv83y8JjjPJqfxzrPhjxbq83iy2ub2z1W/RHvNOa2DRrcBArsku/7jEbsFcjOOetAHLaRp66nqH2Z7lbaNYpJnkZSQFRCx4HsKcunQeYjTalFHau+xLgRuVY4GcDAOBkZOPpmpNFu7O1bUFu5JIvtFm8Eckab9rMV6jI4Khh+NSz3WlXWhWNs7zxXFi8i48sETxs24HOflYHI+mPSumMYcl3a//DafmxDdR0C50u2u5Lm4hMlpdC1eJCSSSGIYHGCML9eRTLrRJ7G5uIrqZEjtvKE0oBIRnXcFx1JHOf8AdNXptZsr7T918ZftX297p4lTKSKVVVG7PG3aeMc5rUa4ttYudcH2qKOPVbhbm0/tFfKWV1Zv4gflwG25J2nnOOK39lSk/c+X3Pf52X/DiuypFo7aQviCKS8hkeG2S3eVA2xDJICeSMn5FPQd8Vg6pp502+Ft9oS4Voo5kkQEAq6BhweQcGr9/e3Ntpeo6PfpKmpz34lut4HARSAP++mJ9OBVbXry0v8AWZLqxMphZUVRIoUqFQKBgE9AOtRW9ny2irNf5v8A4Fxo173walhplhezeI9Pc6lY/bLKKFJna4YStEYR8nyvuQ8nAPY0+fwFqlrpOtXVxcRQ3ei7Td2kqMhwZBGdjkbXZWYAgHpkjIBp+o+I9PWw8FTaTNO+oeHoNkiTwBY2kF1JOCpDHI+cDkDoab41vPCOteIb/wAR6LdX8TancNdvps9uo+zO7bnQShiGUEttO0HGMgVxDK1/4PuLDR9Vvv7TsrqXSbqG1vILdzIEMoYqVcfK4BRlOD1xjI5rp/hroKaf8X9KsNU1OKy1O0mYtavGx+cRsTEXGQH7Y6Z4JFMu/E3gi00fxJpPh8alFZ3k9pd6aj2kYMZhZz5crbyW4f7+e3CjPFpvF3gr/hb9t8REfU0S7vDe3umrbqWtpHz5uyQvh1DMxUYBIwDjrQBx+heDr/V002aaX7BaalMbe3uZIXkQsCFLNtB2oCQC314ODV0eA3hsJ77VPEel2EFpqh0m6J82UwS7WIb5EO9Tsblc9M1au9Z8Ka14F0nQr27v7C90B547S5W0WVLy3lk8za6hx5bq5fHLAhsZGOc2LVdGX4a33h/z7pb6XVYr6LMAMZjSKRMM27IY7weARweaAOYdQrsoYOASAw6H3GabV3UY9Lja1/sq6ubhWt0a4NxEI9kxHzouGO5QejHBPoKpUAFFFFAGlo3/AB+v/wBcz/MVNrf/AC7/APAv6VDo3/H6/wD1zP8AMVNrf/Lv/wAC/pQBj0UUUAFeh+GCngnw1L4zvFH9q3qNb6PAw5GeHnI9B0Hr+NYHh7R7H7M/iHxDuTRrZtqxKcPeyjkRJ7f3m7D3NZ+va7e+IdXfUb0qpwEihjGEgjH3UUdgBXdRf1de2fxfZ8v73+Xnr01l66HS/C6ybV/ijp8lwTKYme7kZuSzKCQT/wACIrM8fX51L4h63dFsqLlol/3U+Qf+g11PwP2f8LCm3fe+xSbf++krzzVGZ9av3f7zXEhP13Gt6j5cBBfzSb+5JfqH2imehr1/4pAad8PvBeiHiRIRIy+m2NR/NjXmvhzS31rxTpmlIuftNwiN7LnLH8ga6v4u63Hq/j6W2t2DW+mxi1XHTcOX/U4/Clh37PB1Zv7Vor82D3R5/RRRXllBS0lFAHY+GtZj8IjTtYBmF9JcrdBI1UrJBGSux8kfK53gjuFFUvGujWmieJ5V0ss+j30a3+mu3VraUbkB/wBpeUb/AGkasvUtY1LVzbHUbgT/AGaJYIf3arsjX7qjaBwOwp99rmq6lpun6bfXhmtNORo7SIooEKsxYqpAzgsScepJoA29b03TPCtxHpt9ph1F7vSre8S5E7RFJJollVkxlWVd20gg5weR22NQ8NaDB4r8YadDZTrb6fpAvrMGckwvshbLHHzj94w5x1FcjL4k1ufRYNGuL3z7K2QxwLLEjtChJJRHILKuSTtBA5PrVkeNPFIVQNamBFr9iLBV3PDt2bGbGXAUADdnAAxjFO4HW2PhfRJ5PDF3ZW9tq2k3WpWNrfSCeSO5tpJMCS3niJGAzBykiDBC4znIGXcaTpdzpvifX7TS0gi0S6gtRZrM7KxlklHmsc7goEYXAIGWX6HnJvEWtXE0M0moOJoWidZUVUctGMRszKAWZR0JyRU7eLNfbU7vUTfgXF7G0VzthjWOdWO5g8YXY2WweR1APWgDsoPDnhW5srXVhYTLFqPh+81AWi3TD7JcW7Op2kglo3MYIDZI3MMnANGmaT4UvtU8DrLoDJH4kY2tzGl5JiBhcND5sRJJ3Y2thiy5B4weOHtdf1i2upZrW9ZJZrdrNgI1IMLDBjCkYCnJ4AHWrA1/xHpl1pkJupbS40NybNHhVXtHLbjgFcg7uee/NAG7Ho/hzQLDw/f+JY7q9ttZtZ52NsNrRBZZIV8s7gu4NHuIYEYYDHeq2rw6FY+E9AubfRj9s1XT3kkme6c+VKl1JHvVeB8yoAQcgdRislfFOvLpT6V9v32TStOIZIY3EUjfeaPKnyycDOzGcCq1xqmqalZWGmTytcQ2amK0hWNcxhmLFVwMnLMTjuTTA6LwVpematq2m2uoaZPcpdapb2cszTeVCkTnDAEYJl5yBkjA6HNWLHw/pt34T1O409re/wBVsluWubO4maGeKFD8txAMhJVADb15YYJxjkc/ZeIPEWgwvplnf3FgsV2t0YSoDRXCcBxkZRx0OMehpt14l1y9iaO61AyhmkYsY03DzDmQBgMhWycqDjk8c07gd74s0y3Sym8Qvawar5Wn6XbSRLNIjWBayhKSuFxuViGUdgRyRkA4Ws6Jp0Hgu21rRvs17bboEurgTOt1ZTtGd8M0LHG1mVijqMELjOcisUeL/Egu7i6/tNjNc2i2EzGKPEluoUCIjbgqAqjp/CPQUxfFOureWt4t+RcWrRPHIIkyTGMRluPn2jgbs8UJgVbOCW+voLODHmTuEUnoM9z7DrXoen3emeKdF1nwfYtdPMii/wBGWZVAEkEeHjXBzmWEE47ui157putalpF+1/ptz9numV0MgRWOGBDDkHGQSPoTRpus6jo+sQavpd01nf27+bDPGqgxMOjLxgEe1VzARrICAQcg04OKhnupLq5kuJ2DSysXchQoJPXgAAfhUe8etNSAuBx604P6VS3+9L5nvT5gLoc0olNUhJ3p3mVXMSy8JaeJM1QDmniTnrVqRLLwk96kElURJTxJWikZsvCT3p4eqQbNPDkVSkSy6Hp4fNUg9SBzVqRJb3Uu6q4anBqpMZYDUbjUIenb6rmGSbjSZpm6kLcUXAeTTC1NJzTSalsVhSajZqUmoyalsLCMfU1GTQfrTCaybAQmo2NKTUZPNQ2UhrGoyaVjzTD0NZtmiYc0wn1p1Rms2ykxfxpN1IaTqKkoUt70maTijNK4wzRSUUAV6cmzevmFgmfm29ce1NoqQOk8S6p4e1G10m30Gxv7JLC1FuyXUqSCV9zM8uVAwWZunOMDnir/AIN8VaPoeheJdE17T7zUbDXbVYDDbypH5MqOHinBYHLIdwxxkMRnmuMooA7O28TaHb/C3UvBxtNQe4vdRh1AXW5AiGKORAm3qc+YSTnsOK5O0a3S9he783yFcFxFjcQPTPFQUq7dw3Ehc8464oA9HuPiVBbfGS/+IOj6XIYNSlnN5pl64ZZYZlKSwl1xwVZucAg4PasSz8Q6R4Z1q71bwil+s8sE1vbfbtmbRZUMbHcp/eMEZgDheTnHGKPG2g6NokfhmfRGvGh1bRor+X7WyswkaWVGA2gAL+7GBUnw58P6J4o8WHRtae9RXs7qaE2rKvzxW8ko3Eg8ZQDjnnrQA+68S+HNW8F6FpmsaTftqmhQyWkEttcIsNxC0rSqJAVLKVaRhleox0PNbo+I/h4/F3S/Hx8P30RtYoPPtkulIlljt1h+QlfkT5c87jXlw5ANFAHWeFfEGi+H/wDhI0uLW+uY9V02XTYSjIpiDsp3tnOSNg4GM561oan4r8N+JvCuiW3iLT9Rj1vQ7QafDd2Tx+XeWykmNZQ3KOm4ruXORjjiuDooA63xj4n0rxNa6CbPSJ7C703TYdOmZrgPE4i3BSq7cjgjJLHkdBXMWptluo3u0keFWBZY8ZYZ6c1DWno2har4hu57TSLX7TNb20t3IvmKm2KNdztliM4Hbqe1NOzuBJqmoWWq+I77Upo544buVpQAQXiyc49CB07UXmqwnRYtF06KSOzWU3Erykb55MbQSBwABkAc9Sc81kUVo6snd9XuKwUUUVkMKKKKACiiigCa1/4/YP8Arov863tT/wCQZL+H8xWDa/8AH7B/10X+db2p/wDIMl/D+YoA5uiiigAooooAKKKKACiiigArSbV3l0u3sLmytrgWoZYZXDB0UksVypAIySeQeprNoqoycb26gSTzzXNw9xPIZJZDlmPeo6KKTd9WAUUUUgCiiigAooooAKKKKACiiigDS0b/AI/X/wCuZ/mKm1v/AJd/+Bf0qHRv+P1/+uZ/mKm1v/l3/wCBf0oAx663wX4K1DxZdzTR20z6faDdM0eA0h6iNCeNx9TwByffkqswX9/axmO1vriBCclYpWUE+uAa2oypxmpVVddhPyPQtX+H/wARtau0dvDy21rAvlW1qk8Yjt4+yj5vxJ6k8mn6Z8ItetWfVPEqW9pptkjXE0YlDvIqgttG3gZxjOa8/wD7Z1j/AKC17/4EP/jTZNV1SWNo5dTu5EYYZWncgj0IzXd7fCc3O4Sb82rfghWZs+BfEEfhvxvp+rT/AC2wYxz47RsME/hkH8KXx3o76N4yv1ADWd3Ibq1mXlJY3O4FT3xnH4VzNaUGu6za2S2UGp3CWynKxb8qh/2Qen4VzRrJ0fYz2vdP8/vHbW50fhu7XwZp8/iO4UDWLmFodMt2HzIG4adh2AHC+uT2rjHd5JGkkYu7EszE5JJ6k0ssss8rTTSPLI5yzuxJJ9yaZWdSrzRUFol/TYWCiiisBhRRRQB11v4B1G41PStN/tfSI7nWLeOewV7hsXBclVTcFIRtylfn2jPfvUFh4H1+/by/IW1meGaeKK53IZRFv3gHG0HMbgbiMlSBW7rN9pemQfD/AFUpdS6hZaVDP5OF8mXbczMnzZ3LyOeDnsRWbr3ijTPFOj6fLrMF5HrtjC9uZrfYYbtDK8qlgcFGBkYHG4EAdD1AKreC9SC6Ysd/p01xq0UMtjbRzFpLnzJTEFX5cBldSCCR04zVN/DlyDM0V3bTQ2sPnXcq71Fp+88vZIGUMG3EAAA5yMd8XL7W9IvF8LI0F8E0i1W1uQrqjSATySlo2Gdp/eYGQemfat65+IseqQ32n67DcalBf2AsrnUSqR3kzJMJYJnwSHZCAp3HLKSCw4wAY0PgLWLmezW1u7CaC/s5r20ufPKx3CwqzSoCwBEi7GyrAduxBOZqegTabpFhqyX1pf2V88kSS2rMdkke0ujBlUggOhzggg8Gt3RvGNnpn9lWM0FzLpumQ6gE2bRJJLdQmJmIJIVQAnGT90888Y1xq1lJ4E07QI4pxdWt/cXbStt8tlkSJAoHXI8rP/AvbkAseEfDcuveJNIsn1CDTVvbtIYpZ2dfMO4A7dik/icDPermqaXqHinW9f8AEhnht1uZJ9QhW5Zg1yhlKqsZAILEnCgkbiDjOKv6V4w8Oabe+HNTXTL8X2mWL2UwRk2KxEuJo887iZASG6EHGcjFefxfpTXvhbWYLK7XUdBS2jNpI6tbTeQ+VbPUFlADDb1yc84oAq6J4WuZfEFjbC60ae9S98iTTb2Zx8yDcVkCgZQ4KkqeDnJHWpfA2iHVvGujSTXttpkUl0LhFkZ1MkaMXcJtBwNqsAWIGRjPWm2+u+G9O8bXGtWEGqNZypd7VlMYlhaaJ0XBGQ20vnccZx0FaFv4u8N2t/aahb6XqMdwNFfS5QJIysLG2aHfFxzuJ3EtjGWxnOaYGV/YGs+JLjUNaeSGK6u5Bdpb3DMsl0ZpgqiPjaWLPkAkEgE9BWNqmmtpdytvJd29xLg+YkJbdA4Yq0bhlBDAr7jBHNb+s654c12/0u+uoNWt3htLe0uIIHjKJ5UQiDwsfUIrFSBznnpin4i1628RySalei5fWdsEJuTsC3KohV5ZR1MrEJyD0BySeaAOdpaSlpgLRRRQAUUUUALQKSloQmFOFIOtOFUJj16U6kHtTgBVIgcoyalHWmKMA1IorREMcoqVRTFFSqKtEMcBUgFIBUgFaJDFAp4FAFPVc1okAgUmnBKkAxS1Vh2I9goKVJRTsFiAqaaRVggGo2XipAhIqNlqYimEVLQEJFREVYYVEw4rJolkB+lMIqU1GazY0RMMio6mI4xUR4qGWhh9KYRUjetRms2UNNIPSlPSk71JYlGKU0UhjaKdiimFyrTk2b18wkJkbioycd8U2ipGega/ongnw4fDV+YtY1Oz1jS475rU3EcEkbGSSNv3gRgRmPIG36mt2L4a+FJfiHpOjrq2pvoviLSG1XSrgJGJYh5UrbJ+xKvEynaORyMVS8b2/h+bwV8PnudTvLTUk8PrmMWolikj+1T7SrBgQ2c5BGOnNVvD/j3TLf4g6HrOsR3kWkaHpzabaQW0ayymPypEycsoyXlZz9cCgDL0/QNA1/TLvUNJTU7WDQ9Oa91Z7mSOTzT5iRxiEKo27mdQQ27bycnGDNpPhrRPFXhDXrzRVurDXNBtf7QltZphNFeWoYLIyHapR03AkHIIzjGOYPBfijTfC+p6vY38NxqXh7W7B9NvljURzCNirLIgJI3o6qwBODgjjOah0/XLHwtb69FoV5NqE2rWL6b58tv5IigdlMh27jlyF246AEnJ4oA6LxfJoUGk/D2bV7S7vwfDcQNvbzi3wv2m453lWyfbH49q3/DPhax8M/GbQpdHvJrzRta8P3eqWL3AAlWN7K4UxyY43K6OpI4OM8ZxXH+JdY8H+IvD/hyG3u9TsL/RNPXTXE1sskd0okeQSKVcFDmRhtOeAOetXtA+IGmW/jvStX1eO8i0rRtIk0izgto1kl2NBLHubLKMl5Wc/XA9aAOfsvCy2/hTTfE2rBXtdSnlhtbb7XHbNIsW0SPvcHjcwUAA8g5xjnpbXwX4D1DxprWj6f4hv7qxi0ebU7O5gEb+U8dt5zRSn+MqQyHbgHAORVC18R+F9X+G1p4L8STX1nNot3NcaVqdrbLMGjl2mSGWMupGWUMGDHBJGKpeDta8N+HPEepXdzPqMlnPpl3YRNHboZGeeBot5UuAqgtnGSeKALVtoXgvU/AGp+I7X+2LOfRLq3iuYZJo5ReRzbwpQhF8pgyc53jB7kcvvPCPhy/tvBOp6Le3OlWXiO8k0+5XUZVl+xSRyRq0nmBUDIVlVuQMYPPes3R9b0Ox+HPijw/cTXhvtVmtZLdo7dTGohZz85Lgjdv7A4x3q3/bvhO48FeEtA1FdTmGl39zcXyxRIgkin8oERtv+8ojPUAEntQBR8Y+H4vDE50S/wBA1XRddtpmWZLyQPHPDj5ZE+Ud+4LKQQRS+AvD2j+Jtcu9N1W6vYGTT7u6g+zKuGeG3eUBy3QHZjgHr2qxr3i1rzwNbeDRqt1rdpZXv2myur2LY9rHsKmFAWYhWJDFc7QVGOpqv4A1zSPDniaXU9Za78g2F3aKtrEsjFpoHiBO5lAA3598UAWNG8P+GLz4aar4mvLjVBfaXfWsMkMXliOZJll+VSQSrAxj5jkYP3TTPE2h6BH4N8PeK/DyXtrDqU1zaXFneTLOYpYfLO5ZAq5VllXgrkEHrTdM1rQ7P4aeIvDk01419qV3a3EDJbr5QWDzRhjvyC3mdgcY70mo63o1z8LdC8OQSXh1LT766vJS8KiJhMsS7VbeTlfK7jnPtQI5HFGKWigBtFOooC42ilxRigZLa/8AH7B/10X+db2p/wDIMl/D+YrBtf8Aj9g/66L/ADre1P8A5Bkv4fzFAHN0UUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFAGlo3/H6/wD1zP8AMVNrf/Lv/wAC/pUOjf8AH6//AFzP8xU2t/8ALv8A8C/pQBj04FQOVz+NNooAduT/AJ5j8zRuT/nmPzNLDDLcTpBBE8srnCoilmY+gA610rfDzxulobpvDN6IwM/cG7H+7nP6VrCjUqXcIt27IVzmdyf88x+Zo3J/zzH5mkZWRirKVZTggjBBq7p+j6tqxkGl6ZdXxixv+zxM+3PTOOnSojFydoq7GU9yf88x+Zo3J/zzH5mtweDPFzHA8M6n/wCAr/4VV1fQNU0FbYavbG0muVLrBJxIFBxuI7AnOPoa0lQqxXNKLS9BXRmEg9Fx+NJRRWIwoopaAL19q+panBZwX90Z47KIQW6lVHlRgkhRgdMknHuao0UtABRRRQAUUUooASlA5xQOlL2oAAMUtFOAxTAAtLtpc0ZNMBNtG2lzRmgBMUu2lozTAQJS7KdRQA3ZmnbKWnc0CY0R08J7UozS85q0iGxdhp6x5pV6VIhq0iWAjAHSpFjpc1IvStLGbFWIVII/SgGpENWkSCxe1SiKnKcipF961SKQ0RCpBFT1p4rRIpIYISacIcVKDTgatICEQ0pg4qcdKQ5p2GVjDTTHVrqKjPBqWhFUxeoqNohVtjzTCRjpWTQihIhUZqButaTAMOapyxYJ21k0IqMKjIqV+uKjbpWTEiI9aifrUpqNutQykRt0qNutSnpUZxWTNBlIaWkNItBSZpTSd6QwzRSUUAV6KKDwM1IzqPE3iXT9f0rQLSDSZ7KXRrBdPWRroSCZBI8m4rsGDmRuhxjFcvXYXXhvRfDniWPQPGN3f21wI4mupLJEcWRkQOAVbmQqGG4ArzkDOMnU1f4ZtoNr40j1LVt1/wCG0tZ4Ugh3Q3sE8iKkqyE5AKyKwG3v1oA87orqG8NaePhzZeKxqsxlm1RtOntzbjbCBEsm9W3ZfhumB0rT8SeFfCXhwpHJ4g1O6e/0i31LTiliigvKgbZMDJ8ozkZXd2PtQBwlFdV4B8M6f4w8WxeHb3UZrG4vI5FsmijVxNcBSyQncRt3kbQecEjip7Dwhaaj8OPEPie3uL37foV1DFc2RhUKkMpZVlL5zw6hWXHG4HOKAOOorstO8H2utJpVvpl5cpfXNtcX92LiJRFa2sKszS5U5bIRyBgdB1zUnhvwnpHjG21Cw0K9vIfEFpay3tva3SoY7+ONS8iIV5SQICwB3A4IyDjIBxWK6rVPDmmWnw40LxRZajc3FxqF7dWdxDLCI0hMSRMNpDEtnzepx06VpR+FfCFt4U8O+J9T8RambHU7m5tLmO2sEMsMkQjOUDSYZcSjJJB4wB3q+dKudV+DHhq2sLee6SPXNUlkaNeUhWG1LSN1CgKMkngUCPNaXFa+uQeHbe98rw7f31/AvWe7gWHccc7VDE4z3OCfQVlYp2ENxS4pwWl21VguMxRin7aNtFguR7aMU8rSYpWC4yinYpCKVhklqP8ATYP+ui/zrd1P/kGS/h/MVh2v/H7B/wBdF/nW5qf/ACDJfw/mKQzm6UHBzgH60lT2lneX90trYWk13cNkrFBGXc45OAOaAI94/wCea/rRvH/PNf1pZoZrad7e5heCaM7XjkUqyn0IPIphBU4YEZ55oAdvH/PNf1o3j/nmv60yigB+8f8APNf1o3j/AJ5r+tLNDNbTvBcRPDKhw0cilWU+hB5FR0AP3j/nmv60bx/zzX9afbWtze3K21nby3M752xQoXZsDJwBzwAT+FOuLG9s4raa7s57eO6TzYHljZBMmcbkJHzDIIyOKAIt4/55r+tG8f8APNf1poBY4UEkc8UlAD94/wCea/rRvH/PNf1plFAD94/55r+tG8f881/WmUUAP3j/AJ5r+tG8f881/WmUUAP3j/nmv60bx/zzX9aZWiLW1HhuS+YSfaftKwqSQF27WLcdz93n3qoxctgKBYEY2KPpmm1qT6bFa+H47yV2+1y3JjEfZFCBjn3+ZfpWXRKLjowNLRv+P1/+uZ/mKm1v/l3/AOBf0qHRv+P1/wDrmf5iptb/AOXf/gX9KkDHooooA6hdWk8Maclno0gi1W5jD3d8n34gwyIY2/h4wWI5JOO1J4a8X+INI8R2d3Dql1MGmUSxSTM6yqSAQQT+tcxXW/DzRBrHjO1kuCEsNP8A9Nu5W4VETnk+5AH513UKlWpWhGm7aq3l/XUl2sbPxmsLWy+IjyWqKhurZJ5VUY+fLAn8QoNZ0Osar4S8FaWukX0ljeatLJeTPHgMYlPlxj6ZEhrM8X663izxreamh2xTyCKAOcbYx8q59PU/U10niTQLHU/ECwxeLdCtLKyt4rO38263EqigE/ICBltx5PeuycnUrVq1Dq7Lpu9/uX4i2STMVfiT46Xp4luj9Qp/mKwtW1jU9d1A3+r3j3dyVCeY+Og6DjgVv6/8Pde0DS11ctbajpjYP2uxk8xAD0J7ge/SuRrhxEsTH93Xb9G2UrdAoopa4xhiiijgc0ALRVy80rUtPEZvbGaAS/cLrw3AP54I496qbWHUEfhQAlFBBAyQQPpU9zZXVnctbXUDxTLjcjDkZGRn3x2oAgpR0pQpxnBx64oCnGcHjnpQAYpQu6niGZoHnETeVGVDPjhd2cfng/lTpppWbJGAAOAuMDtQA3GKKULctG8qxO0ceN7BThc9M+maaGlboD+VMBaKTzHAz2PQ+tTrBePZyXYhf7PEyxu+MAMc4X6nBoAixRipZ4b212i5t5IN5IG9NuSDg/kQRUIkkGQM8deOlMB2KKkkivLZEeaJkSQEoxGQwwCcfmPzpfJvVM263kBhUPJlMbFOME+xyPzouAzGKUY7063iu7uYQ20bTSHGFUcnkAY/MU1luhB57RuIt/l78cbsZxn1ouAoBp2Kh85xxkUec+etFxMsDoOKcKr+c+MZ/SnCZ+BmqTJaLP4VIvFVhJJ03dKcssnrmrTJZcHSpEqmssueG61IssgOM1rcyaLi1IvWqiySdc1KJpDzn9KtXJsXE4qUdcVSWdx36+1SCd+xrRSKReU4xipM1RE8gGMj8qes8g4zVqRSLo9ehpwNVRO/XI/KnC4focD8K0UxlvNJz17VWFw/GT+lOa5bHBB/CjnES596jJqIzyHoQPwpDcSdsD3xScxkhqM47GmG4cL1H5VC0r9QevpWbkSyc7cHJxUfyZ/pUZnfHb64pn2iQZ5B+orJyEE0aP061RkUocGrbXLgYGM/SgTeZlJFUgjB4rNsSRnHrUT9alPU1Cx5qGWhp6VG3WpG6VEetZFiUhpaQ80i0FJSmkpDEop1FAFWg9KKKkZ6F471nw9471S38Wpqi6Zqt1bwx6rZTQSN++jRYzLCyghlcKDtYqQcjkc1qHx7oviXUPFllrk82kWGr6TZ6bY3PlGbyPsjReV5qryd6xHJXOC3QivKaKAO+uNR8Ij4US+F4dYvJNRt9YN9G/2PEdwrQCM4y2UAKjrknPQdKq+PdT0TV28Py6Pqn2s2OjWmnzo0DxkSRIVYjIwV9D19q4uigCa1urixvYL2zmaC5t5FlikQ4KOpyrD3BAr1qT4leGm+JkerQafPB4e1uFx4is1UfPJdRhbryx3CsA6e4rx+lFAHd+FfG1j4f+JLa1c2Mt1oc9vNpc9qpAk+xSRGHCnpvCYPoWHvSaDquk+AvF0mv6LrKa01vBcRWAWCSJi0kTRq0ocALtDkkAtkjGcHNcNSgUxHZ32oaJP8I9A0KLVc6pp9/eXcsBgcKVmSEKA+MFh5Rz25HNa+l+NV8OeAvDEWga2Ytd0rV7nUJYGgfynjljiQIxxhxiNwy9CGwM15uBTwKaQrnda1YfDjUfHH2jSfEM+k6Beq00kYsJJWsJdhbykBx5ke/wCVWyCFIyOK4cL7U4LUipVpEtke2l2VMEp+yr5RXK+yk2Va2cUmyjlFcqlaaV9qslKYUpNDuVitNIqcrUZFQ0VcW2H+mQf9dF/nW3qf/IMl/D+YrGth/pkP++v862dT/wCQZL+H8xUMpHN12/wu17TfDvjd77VNUl0qCXTb20W8ijd2gklt3jRsJ83DMOlcRSgAnkgfWkM+hbDx18KrvUt3iu8l1xrXTrfTJb2+03zH1EKs2+UEq7owLxKMsjFUBLcbadp3j34Wajqlnqfi2W2ulGj6fp8to2jL8nlwuk4DCMndv2FSpX5SPm+XbXz1tX/nov5H/Cjav/PRfyP+FAHqngjWvhrp3w11Sx8SJHcaxc+f5aSWAdo2AjMDJKELYyHyN6gZ+62cjpbrxt8KL3UNQmi0zStPuRLqcOnXP9hh4YIWlha1aSEDDtsFwoJBKlxntjwbav8Az0X8j/hRtX/nov5H/CgD25PH3w/l+KvjPxFqNpbajY6rqtnJaNe6d52Lbzx9pIVgdhMWR6+nOK0NB8Y/Bt9VtNQ12wsoh9kjtru1j0ZfKlUXE+SMRth/JNuMrtJwcvkYPgO1f+ei/kf8KNq/89F/I/4UAe6aZ44+FkIsoLnS7OKOygsfKmi0zErSCymjut7gbnBlMXXIOMjvV+H4m/DnVS0viaws724t9J02zhM+nDyysdsy3MChYyVJlKkMNvA4dQMH582r/wA9F/I/4UbV/wCei/kf8KAPfdI8ffDfSrPQpLFrPT7/APsq6066MWjq8cRkszGHkLJvdjNgnDSAgsflB21xHxB1rwNqvhLw3F4bjt4dUtkCXcVpYCCMKIkBLMVDs5cMSC0g5JBGdo852r/z0X8j/hRtX/nov5H/AAoAZRT9q/8APRfyP+FG1f8Anov5H/CgBlFP2r/z0X8j/hRtX/nov5H/AAoAZRT9q/8APRfyP+FG1f8Anov5H/CgBla7XlvbaTpiW8sU80M8lxLG6NtDHaFByADwv61l7V/56L+R/wAKNq/89F/I/wCFXGTje3UDZ1bUra60XTrSCO381GkmmMaOCHZumWPOVC596w6cVAGQ4PsM02ic3N3YGlo3/H6//XM/zFTa3/y7/wDAv6VDo3/H6/8A1zP8xU2t/wDLv/wL+lQBj0UU5EeSRY40Z3YhVVRkknoAKAJLW1ub68hs7OF57iZwkcaDJZj0ArtNevrfwv4dfwTpE6y3UzB9Yu4zkO46QKe6r39T+NVTcJ4Js5LW1dW8S3CFLidTkaehHMaH/nqR94/w9BzmuUt4Jrq6itrdDLNM4RFHVmJwBXbf2EXCPxvR+S7er69tu4tyKilIIJB6jikriGez/BO4e/sPEHhy8zLYPCHEbchd2VYD6jH5V406hJXQHIViAfXmvXfh5IPC3wx8SeLbn9210Ps9rn+NgCBj/gTf+OmvIPrXr4x2wuHhL4rN/JvQlbsUY707CetNFLXkplC4X1NBCkEZPNJRTv5AdVN4tG27+x2T2zXinzXM+4hygTK4A2jGeOpz14q43jtPtIddIRohEItkkpbjexPOM/ckdOecNnPFcTRRddgOi1PxPPqmnvaSxlFZldSHOEYSSPkDscSbfooq/wD8JvcSXrzzRTlHeV28u5KuC7IQQ2DggJtzjlWI4zXHUZouuwHW3HjO4ubSa1NsI4ZY2j8pJCEXMbLwuOmWDY9VH1ptn4vltdPayNtvT7Klsh3j5docHggjDb8keqjmuV/CnCjmXYDptX8Ux6npyWaaeIFTy8FpDJwhYgHIyR82OTWj/wAJZaGe+le3lZr2NoyJrkuIwwfKgbcbQXyB22jnmuIpCMnNUpLqgPQbvxravfzmBJpLZp/NHmTnLgSFwp44XBIC9ic5NVrfxfb2z2ywQMlvBGYxH5uW/wBXGgbO3G4CPrj+IiuHx70KPm+lPnXYZ2F1r8F2NOZ7dS9lcm4G8/Iw3btm0AADn3P4cU3VddXU7IWSyTxxCVJQ0kxkdioYAscDJ+br6KB2rmjIRxn3pVlOfrT9ov5QO3PjINem4eFpU8wzeVLKXG8y+YW6dRyoPYVDY+IbK31PUtTk88y3PkbERtpPlsDh2C8gheeOcn61x3mkVKJcjGRyOKXOv5QujsIvFdtGqKbUjYqjEblQ20KNp45Q7eV78c8VDa+IbeDWbjUmNyzzW8MLbZyrfuyh4bB4PlgEehPNcp5pwDnrSCY5GCOaftF2DQ7ODxNYwFJFsgJcxlyGwp2AAbRj5RhfU1U1XVtP1TTYLGZJkERDjEhKqwjVBtXbwvy5I9Sea5wTZjz3HNNE3bINHtF/KF0T/YtO5/0l/wDvmniz009bpx/wGq/nnaQeooE5H8War2q/lC6La2Wmf8/Un/fFSLYaURzdSf8AfFVBcNnqOORU63GE7fKf0PSj2q7BdE4sdJHJuZf++DUyWWjA83Mv/fFVGnI5LChbo4HIz0q1W8iGzTSz0Mc/aZh/wA1MlloGcm4n/wC+DWWt0cdRTxdHPUYqlWM3Y2Fs/D4/5eJv++TTvsegYz585/4DWaLvIyCKfFd8jJ46GtVWJLrWuiAFlkuSf9yq7Q2AP7sXJ+q0faj3I68ipFuzyuRkc/lVKt5BcptEM/IkvtkUgim/55P+VaAuyCCSMDg1Kt2eUyKnmuK5mCGf/ni/5U8Qzd4n/KtIXbYzkZFSC8OMZFO4zL8mcniF/wAqPIuP+eL/AJVri8baDnOKf9q+UnI4/lRcNDE8i4H/ACxc/hTGguDjED/lW8L046jj+VI143zANyOlFwZgfZ7j/ng/4CkNtc44gf8A75reW9PXPH9KDfOrcEVDZJzptrsZ/wBHkP8AwGmG0vDn/RpP++a6Nb5iSpYUw38o43jiobA5z7HenpbSf980C0vFYMbaQAd9tdC184Jw3UZFD3zGNtz8FSOKzbGkccx61EaVmzTCalspIQ1GetOJ4plZlgaQdaDRSLENFLSCkAtFIfpRTArVJCgknjjJwGYA4+tR1JBv+0R+XjfuGM9M5qRjvMg/59z/AN/D/hTl8mUOFiKEKWB356U//RP+mf5vS/utknkeXu2HP3s479eKAI5PIilePyC20kZL9f0oj8iWVI/IK7iBkP0/SppPI81vO8rzM/Ngv170kfkeavk+V5mflyX69qAImEMQRTEXJUMTvx1pPMg/59z/AN/D/hUo8rZH5/l79gx97OO3Til/0T/pn+b0CEkjhgODGZMswBLYwAcU0PB/z7n/AL7NTsBz9q8vdvbH3vXnp70AWn/TP/x+qQmBihjTzPLLBtuF3Yxlc0Aw5/49z/32anwMN5vl+Xldv3v7vHTnp605Vtf9j83q0iWKsUXl+bsONudu7vnHWlXyf+eB/wC+6nVRtGPL8nZ/tf3vz609Utv9j/x+tUiBiQxSKH2FQCcjd1wCf6UARf8APA/991aRRhfL2bMnd9709/bNOCW/+x/49WiQFeOGKU4CFCCOd2epxUZEP/PA/wDfdX1Qf8sNmcrnr68dfemFLf0T/wAep8oFEJE+5REVO0kHdnoM0yVIY5GTyi23jO7rV4pHtbytm7af73THPX2qOVIt583Zv/i+91qGgKCrDJKkZhI3EDIfpVNl5rWCw+Yvl+XvyNud/XtWay1m0O5Hbj/TIf8AfX+da+p/8gyX8P5isuAf6XD/AL4/nWpqf/IMl/D+YrGRojm6KK3/AAbDpF3400uw1zT5b+yvLhLZoobgwMC7BQwYKemc4xzUlGBRXujfC7wj4ifW7XRJbrQLu08QTaLZrO7Xi3Biglk+Y4XZuMfXnHTB6jkfF3wsn8K6HpF7/bttf319JbxSWMKjfG00IlTaQxLjDAHIU5xgEHNAHnNFe23nwE/s/fcXniiRbOK2M0hi07zp0dbtLZ4/LSQ9GkB+9kAEEAjFNl+AF3AWtZPE8Z1BDKWRbJzDsiv/ALG5Eu7G7JDBccjIyDjIB4pRXsE/wXtI7O/u4vGHmxWrXpV/7OYIyWZQXLM2/wCQ5Y7FP3sDO3cKt23wAvW8TxaDeeIlgmlLN5qWoZFia58i2lYtIoAlIZgBk7QMBiaAPFKK9VvPhbbP4v0Dw7bXz2jT6DLqt/PsNwd0JnMnlRjBYkQgKuep61oTfAm4ittWn/4SFhHZWAv4XlsfLFwotFupEw0gYOqOBgBucZ2g5oA8aor3DxB8DdNtJvEF1pfivyLDT3aG1XUIVWSeRLRLhwxDjAIcBSqtknkADdXh45GaACiiigAooooAKKKKACrMVjczWNxepH/o9vt8xyQMZOBgdTye1Vq1Y/3PhO5k6G5u44x7hFZj+rLWkIpt37MBs2i3ENtJObuxcRoHZI7lWdQccbR3yQMVmVpX0X9n2kWnkYuHAnuPVSR8ifgDk+7e1ZtFRJOyQjS0b/j9f/rmf5iptb/5d/8AgX9Kh0b/AI/X/wCuZ/mKm1v/AJd/+Bf0rMZj12ngbVvCGiPc32vpqEl+QY7ZrVF/cAjlwSfv9QDjjr16cXRW1Gq6M1Uik2u4mrno/wBp+DZYs1j4ick5JMi8/rV+38UfC3RbO6n0DQdQGqGB0t57kb/LcqQDy5x16gZrymiuyOYSi7xhFP8Awi5TU0u40wwtYaxFKLd23pc26gywNjGcHG9T3XI6ZBHfZg0zwJbSC4vvFN3fwrz9mtLBo5H9iznC/rXJUVyQrKK1in63/Rq/zuOx0/ivxfP4jFrY21qunaNYrstLGM5CDpuY929//r1zFFFRVqzqyc5u7BKwd6dSCjNZjFooooAKKKKACiinADGaAE/ClHSkp1ABRRRQADvR2oo7UALmlBPrSAe9FADiec05WOCM8jkU3qv0oXgigBzHr6Hmm5OOtOI4xn7p/Sm4oAkjc5Oe/NNOQxGaaMg/TmnuvQj6f4UAAc+tIGIPWkx70EcBs0ASK5wOenH4VKjHcAW4Pyn+lQL1xng8U8AnqevFAizuJTB69DxUYY5IzTlJY7s/eGfx71GylWzmqRLJlkPr1p4c1ABz196kx71RJYSQhsE8HjNSBzkj1qsB71J15zWiZDRd8wsAxP3uPxoErBge4qCPJBXn1pxBznPWquItbz0zxTllbg5zjiqy5KjnpxThnOM9atMRbEhB5PWnLK341WHIHzcil5zwadwLaSnJHYinCRuOfaqvPUH3p3OeG4PSnzAWFlIbBPB4NDyNhWzgjg1XOTznrTyCwPP3h69xSuAokYHG7jpQZGIBz7VAQeOevFLhj/F15qbjHmVuCDSPId2d3X2qPax43fSkKlkzuORUNhYe0rFQQ3T2pAzvlA3Y/wAqYEYjO44+tX9Lg8y4lLHISGRj+CmobLSOTNMJozxTSe1S3cYhpDRSE0ikhO9LSdqO9SULQDRSDigBKKXpRTArVJAwS4jcgkKwOB161HUtsQt3CScAOOT9akZN9hf1k/78tS+QbdJJG8wjaV/1ZHX3NQ/Zbj/ng/5U+OGWISPJGUXy2GTxQBJJatLK0o8wBzuAMTcZojtWilWU+YQh3ECJucUye3ne5kdYmZWYkEDIIogt50uY3aJlVWBJIwAKAH+QZ0jkXePlC/6snpx1FAsm9ZP+/LU2SGWURvHGXXy1GRz2pgtbjP8AqH/KgRaZPtWWUSLh2/5Zk9TntQtk3q//AH6akuI3nOYlMgDvnbz/ABVGtrcf88H/ACq0Sy6I/NBhAcFNvOwnouOnapEs29X/AO/bVGyO8Xlqu5l25A6j5aVbaf8A54t+VaIhlxI8D7Ph8leuw/3s9KkW0Pq//fs0xEYQeVj59h+Xv94U5beb/nk35VvERYSPywIyHJYn+A+mPx608Wp/2v8Av2aIUZI9rDDMTgHv8ppBBL/zzb8q1SAkWPyPmIY5I/hI75phtT/t/wDfs1LCrRnLjaCV6/Womgl/55n8qdgIzAYgzncflI+4R1GKjltzKxkG8Buf9WalETpuZkKja3J+lRTwyPK7KhZScgjvWbQEItjHIsh3kKQ2BGe1ZritFIZVnjZoyAGBJPbmqD1kwIoR/pcX++P51pan/wAgyX8P5is6L/j6i/3x/OtHU/8AkGS/h/MVzz3NY7HN0+KWSCZJoZGjljYOjocMpByCCOhplKCVOVJB9qgovx65rUMjSQ6xfRu05uSy3DgmUggyZz94gkFuuCaS51rWb2xtLG81e9uLSy4toJbh2SD/AHFJwv4VT8yT/no350eZJ/z0b86AOptPiP44s4tQEfibUZJr6FYGuJbmR5olWRZP3blsoSyLnHUcVXuvHHiq70LTdEbWbqKx04Hy44ZnTexmabe+D87h3JDHkcVz3mSf89G/OjzJP+ejfnQBeGu64LC708azfCzvZPNubf7Q/lzvnO51zhjnuamg8UeJra6N3beItThuDCtuZY7yRX8pcbUyDnaMDA6DFZfmSf8APRvzo8yT/no350AbGmeKNZ03xDZa79qa9u7IFYftjtIFU7uByCB8zHgjBORzV3WfiB4v1y/vbq41y6tkvVSOW2tJnihKLGIlXYDgjYAvOSR1JrmvMk/56N+dHmSf89G/OgDUPijxMYLi3PiPVDDcxLBNGbyTbLGowqMM8qBwAeAOKyKf5kn/AD0b86PMk/56N+dADKKf5kn/AD0b86PMk/56N+dADKKf5kn/AD0b86PMk/56N+dADKKf5kn/AD0b86PMk/56N+dADKma7umtltmuZTAh3LGXO0H1A6UzzJP+ejfnR5kn/PRvzp3aASSSSWVpZXaSRzuZmOSx9SabTi7kYLkj3NNpAaWjf8fr/wDXM/zFTa3/AMu//Av6VDo3/H6//XM/zFTa3/y7/wDAv6UAY9FFFABRRRQAUUUUAFFFFACijFApaACiiigAooooAUUo5ptHWgBc+9KOlJz0pc84oAWiiigAo6igUp4FABilwPWgcil/D3oAVQM8njpSEYOM0uOaceQGwKAFAUgEn2NNZR19OKVfT1pxGR0HI/WgCPA45qVVVkK556f4UwdMYFPjOGHQZ4oAZtX1pQqnPPvT3GGzgYPNIODkAUAMCqeM1Iqq3fqP1pGGDkKOacD1wB60APUL68/eH9ae6KRkGmg4IIAOOalHQrheO9AEKquOvSpAq4600ZDdBz708HBxgVZFhwVfXrUiKhGN3vTBnpgfnTgec7RTJJEwpByOKmKIMjdnHNQZweg9OtTqcqCVX5eOtUmKwKE3bdw5qTapGQ1RZIJwo496fuzg7Rzz1qrk2JAqbuvWnbVAyG6VGGwOAMj3p+7JBCjketO4rD1CHgsKUBccHkVGG7FR+dPDnP3Rg+9O4WJNqEHBHqOaECcjcOORzTA2Odo49+1Lu2vnaOD69qXMOwrxxgnDDB5HNN2oRndyOetSPnb91cqfXtUYOD90Y+tS5DsIUTPDfrSiKPcRv6+9OzkfdHHHWgk7Qdo496m4xgjj5G79a3tFt0XT9YuQfuWb89ecGsZseYCEUAj+9XVWcIt/AOsXONplhYDH0qWUkeWt0plKW5ppNAJC02jPNBpFh3o70CikAvelpuaXPrQA2il4opgVqlt1V7qJWGVLgEevNRVJApa4iVWKksAGHbmpGL57f884v+/S/wCFPjfzRIrJHjYSMIAQR7gU/wC1Rf8APNv++U/+JpfNWVJETch2E52ryB24ANADJpDHcSIscQVWIH7tT/SiGTzLiNGjiKswB/dqP6VLJOkcrIwZ2U4LFU5/8dojnSSVUUMjMcBgqcfktAETv5QjVUjxsUnKAkkj3FN89v8AnnF/36X/AAqbzViSNH3OdgOdq8A9uQTR9piz9xv++U/+JoEPn2wHEcaYLv8AeQN0OB1pizt/ci/79L/hUrMIMrIzSEu38KnvjuD1pFuYv7h/75T/AOJq0Syw21I/MWNMtt6qCPu54HalSZv7kf8A37X/AApN4jBkZmZWK4XC/wB3PcY9uKkW5j/uH/vlP/ia0iQyyhHk+bsTdt/ujH3gOnSnrM392P8A74X/AApiOCPN3Ns2/dwv97Hpj36VItxH/cP/AHyn+FbRZJZiIdNzIuQT0UD+EmgSn+6n/fA/wpqOHAdWZQpORgemewpwuI/7p/Jf8K1TGTRESHDKvVeigd/aoTMf7qf98D/Cnq4l4RihBHYevsBTGuI/7p/Jf8Kq4Dd+8srKmNpPCgdqink2SMqomAcDKA1IZVcMq5U7Sc4X09hUcsyoxRssy8E4Xn9KzbArrJvmRGSMhmAPyD1+lUXrQE6PIqKGVmIAIVeP0rNc1kwEi/4+ov8AfH860dT/AOQZL+H8xWZCf9Li/wB8fzrT1P8A5Bkv4fzFc89zWJzdb/hDwjrfjnxPB4b8PQxTajOjuiSyiNSEUsfmPHQGsCui8HeKrnwdr8ms2cHmztZ3Nonz7DGZYmjDg46ru3Y74qCi3L8OPGMfhrS9fGjSy22q3ctlaQwjzJ5JY928eWPmwCrc/wCyabbfDzxfPpn9py6LcWdj5txbme5jZQssERlkjIALA7QeoxkEZ4OPQL79oG+1KaZbvwxAlnOZUkgt7poykctsYZRG207GZ2eTdg8uRgiqdx8cLm6e5km8OpvMtw1ti8bESTWAsir5U+YwVEfdxlt2RzwAecr4U8UvJaxr4a1UveRefbqLOTM0fHzoMfMvI5HHI9asaX4K8UazPq9rp+jXMt7pCK91Z+U32hcyLHgR43FtzDIxkDJ7V6BqXx0vb6yv4YNAFrLqMN0LmUXruRPPBHCXiBH7tAsYIj55PXAFZkPxYB8X+J9dv9AeeLxFbW1tPDBftA8flNC25ZApOSYRnj+I0AcofA/is22nzW+iXd4dQgluYorWJpZFjjlaJy6KCUw6kc03RPBXijxBcafHp+jXPlajOba2upo2jt3kAJK+YRtzwe/avSh8f7ye/a51HwxFIrzG6ZLa8eA+cL2S7jIYKTsDSFWX+IAHINUbf42zpqmia1c+HFk1XS5UJaK+kitpY1klkVfs4G3dmU5Y7uBwASTQB5wvhnxG9tNcp4f1JoIIVuJZBaSFY4mGVdjjhSBkE8Ec1Hb+H9eu9Pj1G00S/uLKSYW6XEVs7RtKTgIGAwWJIGOuTXpUnxqa5XxA994YjuZddiVp42uj9nFx5BhaZYyhKcHcFRlx93JX5ah8IfGJfCPhKz0O28LQzSwSRPJc/aNvn7LtLkEjYSD8gThtuMHbnJIBxNr4K8XXetw6NH4a1Nb+ZFlEMlpIpWNmCiRsjhMn7x4qwPAHiyW31qe00mW9Gi3x0+8S0BmeOQCQk7VBJUCJ8t0HHrXb6d8cbu1tIbS/0Fr6OL5y4v3ilZ1vnu4/nCk7QXKle4AOQaqeG/jA2garrOov4e+1Sahrqa/EqXzwiGZDKURtq/vEzLyDjIHagDhofCPiy5SKS38MatMk0RnjaOykYSRgAl1wvK4ZeRxyPWoj4a8Riytr0+H9S+y3bpFbzfZJNkzt91UbGGJ7Ada9J0T43zaV4mt9duvDUV7Na2dha26m52iE2xBJUFGAEhHIABHZhzl2n/HfU9Ovbe4i0OORbeOxjSF7ltg+zSSOSBjgsJSMj7uM80Aeb+IPDGt+F5bCHXbJ7Ke+thdxwyDEioXZPnU8qdyNweaxq6rxt4ui8W3Wjtb6Y+n2+laeunRJJdG5d0WSRwzOQMn95jp2/CuVoAKKKKACtiNN3hURx2yNPc3ypGypl22oSRnrjLrx7Vj1oS6ip06xtraOWCS1d380S8szYyeAMcKB1rWm0rt9v6/ARcvbaC08LW4WENNLduGnx94Ii8A/3cufrjNYdamoazPf6bY2LyXBS1DZ8yYuJGLE7sdjzj6CsunVcXL3drIEaWjf8fr/APXM/wAxU2t/8u//AAL+lQ6N/wAfr/8AXM/zFTa3/wAu/wDwL+lYjMenAKRy2PwzTa29D0W21aG5Ml46TxlRHbxIrSSZBJYBmXcBgcLluelAGPhP75/75own98/981vDwjqXktM9zZxpHH5k5aQ/uPkDgNhepU5GM9x1qxP4H1RVnltJ7e7hhVSHUsu9jGshUZHUBx1IznjJ4oA5nCf3z/3zRhP75/75rpD4SaPU9J0+XUYWkv55YHaL5lhZCARk4zyee3HGarSeFdRjtftazW0tr5Zm86OQ7dgQsDyARnBUZH3gRQBiYT++f++aMJ/fP/fNdBD4TvLzT7G6srmCVrmJZHhdtrRAyOm49tvycnOeelKngrWZ0Mlqba5j2GRHjkOHXCkYyAcndwDz8relAHO4UdGz+GKKnubSS0mljdkfy5XhLIcglcZI9uagoAKKKKACiiigApRSdqXPGKAFwM9aWmDPanZoAWiiigBRQfumgdaRzhcetAD0kjCjNOEsVVaKALfmRflT1liPH41RooAvedCOhpfPi9aoUUAXhLBv4PWlM0GTVGjFAGiZ4GXk8igTW4wc1nUtKwGiZ7fbjI4pBcW+eaz+aXBoA0luLYd+lSLc2w6njp+FZWCBigA0wNVp7b+8M5pRc23c9KyqKZNzXF1ajuMU8XNrzyBg1je1KB70xG19qtcckU9bu1B+9x0rE7UuSKYjeN3ZZUh/agXlpggn3rCHWn89c0CN0XVnn73sfenLd2QXBbvxzWDk04E07gbv2qz5YNx060v22yIPI5561g5ycUA89KLgdD9rssg7xgjB5pfttiQAXHoea53JoyT1oA6VL6xYhdw546003liDtZhleDzXOUEnrnNIDo/ttgf4h0x1pwvbHnLA5965rnGcUlBR0y3tiwC71yD613WtxR2vw6uY4iNpgzkHrnFeQ9K9AOom7+Fd0rHLwqIj+YxUspHm1JR0pDTELnFGaTHFGeaBi5opB1oNAC0UZFFABRQOlFAFenxuY5UkAyVYHFMoqRk262/55S/9/B/8TQJIUVvLjcMylcs4IGfwqGigCd5IJJGkaKTcxycOMZ/KhJII5FkWKTcpyMuMZ/KoKKAJ/NhYL5kblgoXKuADj8KN1t/zyl/7+D/4moKWgRaaeOXmWNs7iRtbHU59DQGtv+ecv/fwf/E1WFPFUhFzz43Xa8bbOMYbkYGPSnq9v/zzk/77H+FUlNSKatMlmis6bdnltsxj73PXPXFSLJB/ck/77H+FZ6vUqtWqZJpJcIgCqjbec5bnkY9KUSQ/3H/77H+FUA9PD1aYi+twkfMaNnIPzNnoc+lMMkGfuP8A99j/AAqpv96QvT5hFozRKCVRskEcsD1GPSopJoXYsyPuPXDjH8qrl6jZqlsZOJoUdXWNyVORlx/hVNmoZ6iLVm2NIkgP+lw/76/zrV1P/kGS/h/MVj25/wBMh/31/nWxqf8AyDJfw/mKxkaI5ulGM/MCR7GkoqSh+Y/7rf8AfX/1qMx/3W/76/8ArUyigB+Y/wC63/fX/wBajMf91v8Avr/61MooAfmP+63/AH1/9ajMf91v++v/AK1MooAfmP8Aut/31/8AWozH/db/AL6/+tTKKAH5j/ut/wB9f/WozH/db/vr/wCtTKKAH5j/ALrf99f/AFqMx/3W/wC+v/rUyigB+Y/7rf8AfX/1qMx/3W/76/8ArUyigB+Y/wC63/fX/wBajMf91v8Avr/61MooAfmP+63/AH1/9ajMf91v++v/AK1MooAcSmOFYH3NNoooA0tG/wCP1/8Armf5iptb/wCXf/gX9Kh0b/j9f/rmf5iptb/5d/8AgX9KAMer1hq+paYkiWF20CyEFgADyAQGGRwRk8jB5qjRQBpSa7rE1qtrLfytCsZi28cqQBg8c8ADJ5wMUNr2rvbtA987RsqoQVUnAUKMHGQdoAyOSAAelZtFAGpN4h1q4vba9l1CRri1YvDIAAUYnJIwOpPJPc0+TxFqU2nXtnNLv+2eUssnQ7I+VQAYUDPPArIooAvwazqlsIxb30sXlKqJtONoVy4H4MSfxqdPEmux3DTx6pNHIzpJlMKAyAhMADAwCQAOOayaKAH72KBCxKglgPc4yf0FJSCloAO/NFFFABQOTR2pfpQAYyaPag4o5yaAAZAzSkUf5xRjigBBmnYOaKKAAVGxyxqWoj1oASiiigBaKSigBcj0oyPSkooAdkZ6UZH92kzQTx0xQAoI9KUEf3aaGxShsUALkf3f1pdw6babu9hQGx0FADs/7NBb2pNx9BRuOaAHbh120uf9mm7vajf7UAOyPSlyMZ20zd7UB/amTYfv/wBn9acHH92o92e1G7nOKYEu4EZ2n86A4/u/rUe8+lG8+lAtCXzAf4aXzMfw/rUO8+lL5h7imFiXzP8AYpRJ/sGoRKR2p3mn+7QKxIZMH7n60eYMfcNReZ7UeYSMYoHYl8zj7hpfMyPu1D5hxjFKJcdgaVxknm9tlL5ox9yovM5ztBoMuf4RSuMn83ccbDVpNUmt9Ku9PUfu7kLnnpg5rO83/ZFIzl+tJAN6ijtR0oqhAOlB60UdTQAZ9KCc0HjjNJTEL9aUmm5paQxw6UUgIxRSGQU5NhkUSFgmRuKjJA74FNopDNPytA/5/tR/8BI//jlHlaB/z/aj/wCAif8AxysyitOdfyr8f8xF+aPRhC5t7u9eXHyrJbIqk+5Ehx+VVAIMDc8gPfCj/Go6KmTv0sMlxb/35P8Avgf40Yt/78n/AHwP8aioqQJVEWPnZwfZQf604eR/fk/74H+NQiloET4g/vyf98j/ABpVMW85ZtvY7Rn+dQA07NVcViyDB2eT/vkf41IrQ/33/wC+R/jVMGnBqpMVi3ujyMM2O+R/9enhov77/wDfI/xqnu96Xcaq5Ni5ui/vv/3yP8aazx4+VmJ9x/8AXqtupNxp3CxZ3RY5d/8Avkf400tD/ff/AL5H+NV93vTS1JsdiYmH++//AHyP8agLUhNJUNjsS23/AB+Q/wC+v862tT/5Bkv4fzFYlsf9Ng/66L/OtvU/+QZL+H8xUspHN1JEIS+J3dEx1RQxz9CRUdFIZb2ab/z8XX/flf8A4ujZpv8Az8XX/flf/i6qUUAWHWyDp5c05Ut85aJQQPb5uT+VW/K0D/n+1H/wEj/+OVmUVUZJbq4Gn5Wgf8/2o/8AgIn/AMcqOePRxAxtru9eX+FZLdFU/Uhzj8qoUVTmv5V+P+YiQCDAy8me+FH+NLi3/vyf98D/ABqKisxkuLf+/J/3wP8AGmqIsfOzg+yg/wBaZRQBLi3/AL8n/fA/xoxb/wB+T/vgf41FRQA8CLecs+3sdoz/ADp2Lf8Avyf98D/GoqKAJcW/9+T/AL4H+NNIi3Dazkd8qM/zplFAEuLf+/J/3wP8aMW/9+T/AL4H+NRUUASMIdvyM5PuoH9ajoooA0tG/wCP1/8Armf5iptb/wCXf/gX9Kh0b/j9f/rmf5iptb/5d/8AgX9KAMep4VtCp+0SzI2eBHGGGPxYVBRQBb2ab/z8XX/flf8A4ujZpv8Az8XX/flf/i6qUUAT7bPzyDLN5OOG8sbs/Tdj9ak2ab/z8XX/AH5X/wCLqpRQBb2ab/z8XX/flf8A4umMtj5kYWacxk/OTEoIHsN3J/Kq9FAFu5TT1KfYZ7iXru8+JUx6YwzZ71W9aQUtNu7uAUUUoGTgcn0pAFH6VpQaZcTQXcltYS3cdku+5lVsLGOf8D9cE9qvnwtr4W6YeGbpltFjadkJZYhINyFiOBuHIqreYHPZHbtSjpWte6PqGmz+Tf6JNbP5gh/eOQN5AIGenQg1NL4e1eB3jm0KSNkuvsTBpQCJ+P3fXkjcufTIzRZdwMOl+tbq+G9ZaVIl0CUu9w9qq+by0qZ3qOf4cHJ6Cqlvpt3eaqdKt9Hle/UurQbyGUqCWBB6YAOc+lFl3AzM0tbieHdZeS3jXw/PvuQ5iQvhmCEhjgnIAIIyccjFKnhzWZIopV8PT+VNC1wjl9qmNcZbJOB95ev94etFl3Aw6b7Zrat9E1K5UPBocrK1sb1S0m0NACVMgzjK5VhkehpW0HVVjeQ6DMUS2W8Zg+QIWBKvx2IBPrgE9jRZdwMHHOKMVq3+k3mnXosNS0y4027YEqkwIJ5K8g89VIz7VmZwTxSaAbikp1JjvSASiiloASiityfw3PbwwSPdw/v7NrxVAJOFUMV474PX2NAGHRVi3tWuEuHDBEgiMjMfqAB9SSBVzTtGm1HTr+9jmjRbJVZlbq+c8D/vk/pQBl0orQ1rSZdF1WTT5ZlmZFVt6DAORms+gA5oo5ooAWiiigAooooAKM0UUBYXIozSUuDTuKwUUuDRjii4rCU7mkxx1pcUXCwUUYoxRcLBRRijFFx2CijFLikMSl2nFOVcmpvL+T3oAr0lOPU8UlUSJS0GigApKKKBBRS80lAC0UUUrlFz+xrr/npF+Z/wo/sa6/56Rfmf8Kuf2za/885fyH+NH9s2v/POX8h/jSGU/wCxrr/npF+Z/wAKP7Guv+ekX5n/AAq5/bNr/wA85fyH+NH9s2v/ADzl/If40AU/7Guv+ekX5n/Cj+xrr/npF+Z/wq5/bNr/AM85fyH+NH9s2v8Azzl/If40AU/7Guv+ekX5n/Cj+xrr/npF+Z/wq5/bNr/zzl/If40f2za/885fyH+NAFP+xrr/AJ6Rfmf8KX+x7r/npF+Z/wAKt/2za/8APOX8h/jR/bNr/wA85fyH+NAFT+x7n/npF+Z/wpf7Huv78X5n/CrX9s2v/POX8h/jR/bNr/zzl/If40AVv7Iuf78X5n/Cj+yLn+/H+Z/wqz/bNr/zzl/If40f2za/885fyH+NO4rFf+ybn+/H+Z/wo/sq5/vx/mf8Ksf2za/885fyH+NH9s2v/POX8h/jRcLFf+yrn+/F+Z/wo/sq5/vx/mf8Ksf2za/885fyH+NH9s2v/POX8h/jRdhYr/2Tc/34/wAz/hSf2Rc/34/zP+FWf7Ztf+ecv5D/ABo/tm1/55y/kP8AGi4WK39kXP8Afi/M/wCFN/se6/56Rfmf8Kt/2za/885fyH+NH9s2v/POX8h/jSGQQ6VcR3EcjPGQrBjgnsfpWleQtcWbwoQGbGM9OuarR6tbSSpGqSAsQoyB3/Grk8y28DTOCVXGcdeuKAMX+xrr/npF+Z/wo/sa6/56Rfmf8Kuf2za/885fyH+NH9s2v/POX8h/jQBT/sa6/wCekX5n/Cj+xrr/AJ6Rfmf8Kuf2za/885fyH+NH9s2v/POX8h/jQBT/ALGuv+ekX5n/AAo/sa6/56Rfmf8ACrn9s2v/ADzl/If40f2za/8APOX8h/jQBT/sa6/56Rfmf8KP7Guv+ekX5n/Crn9s2v8Azzl/If40f2za/wDPOX8h/jQBT/sa6/56Rfmf8KP7Guv+ekX5n/Crn9s2v/POX8h/jR/bNr/zzl/If40AU/7Guv8AnpF+Z/wo/sa6/wCekX5n/Crn9s2v/POX8h/jR/bNr/zzl/If40AU/wCxrr/npF+Z/wAKP7Guv+ekX5n/AAq5/bNr/wA85fyH+NH9s2v/ADzl/If40AU/7Guv+ekX5n/Cj+xrr/npF+Z/wq5/bNr/AM85fyH+NH9s2v8Azzl/If40AU/7Guv+ekX5n/Cj+xrr/npF+Z/wq5/bNr/zzl/If40f2za/885fyH+NAFP+xrr/AJ6Rfmf8KP7Guv8AnpF+Z/wq5/bNr/zzl/If40f2za/885fyH+NAFP8Asa6/56Rfmf8ACj+xrr/npF+Z/wAKuf2za/8APOX8h/jR/bNr/wA85fyH+NACafp81pcNJIyEFdvyk+o9qk1Gylu/K8tkGzOdxPfH+FSW2oQ3cpjjVwQN3zAf4066vYrTZ5iud+cbQO3/AOugDK/sa6/56Rfmf8KP7Guv+ekX5n/Crn9s2v8Azzl/If40f2za/wDPOX8h/jQBT/sa6/56Rfmf8KP7Guv+ekX5n/Crn9s2v/POX8h/jR/bNr/zzl/If40AU/7Guv8AnpF+Z/wo/sa6/wCekX5n/Crn9s2v/POX8h/jR/bNr/zzl/If40AU/wCxrr/npF+Z/wAKP7Guv+ekX5n/AAq5/bNr/wA85fyH+NH9s2v/ADzl/If40AZdzZy2ezzGQ7842k9v/wBdV6vaheRXnl+UrjZnO4Dvj/CqNABSg4wRwR3pKOxx1oA2rHWLixh1GOynt401KIwzpPHuIU5ztOD6nHpweoBrT/4TPX0F2lvqNnaw3iwrPDDGVSQRIETIx2AH481Surrw7LLqBtLNII/KRbcOHZmYSAsw7L8mRz7UyR/D8UWpiICeRpd1odjjC5yq84xjkHPXjFVddgJbvxDqeow3UepXlpfm5uRdtJcKzOr4x8pxwuABjpjpin3fibVry4Mkt7ZiM37ak1uiMsTTttySuOR8g47c+tZ7zaVJ4oWb7Osel/aFJjRSP3QIzxknOM1oyzeFTOWhh2r9pT5WVyvl5Usfpw4x15HTsXXYCceL9Y/dgz6cyR3U94sbRMU3zAiQbehUgnjt2NUbTXtXsPEsniO11WFNUkaRzNtPVwQxA24HDH6UsbaB9tgmdo/LDziSMxyFSDu8psDnaPl4zms9Dpx1pnKuuniVmCNncUBJVfqeB+NF12A2z4u1d1tkluNOlS3jlhVJImZGSRy7KykYI3HPTPA64p8PjTxBFawWp1K0kggtHso0ZGAWFtm5RtAPWNT+fqawtKeyXUQ2oLH9n2SZDqzKG2nbwvP3sVqi48Ji3tM2cpmW2YT/AHsNMFQrjnozBwfTOfSi67AJdeJdYvLa2t59Qs2jtrNrCELCF2QMoUpkLz93OTzkk96ePE+qpC8Udxp8SPaJZHbCeERGRWGRw+x3Xd6MaVJ/CeXE1uxU2SLGYw2VnC/MW6ZBb69c+1Vjc6HLZ3QNrFFObeFYcI2PMwfNPfknGOgouuwC654i1PxBqcGqa3fR3l1bxCKPy49vyhmYA8DoWPvjArAIyPetbVX0d9aR9NjK2ORvADAEbj0BOfu4H1zWjeTeEmnuXtbdgm9PKTa+CuU3d+BgP6H5uKTYHLge1GCK6bzvDC3bs0CSW/2yN9gSRWMOw71B7Ddj0PfjpTpZvColh+zQZiW7YuJVcM0OBtBxnvnOD+BpAcvtoIra1B9FbT9tgmLgXLkHYwLRZOM5OB/Dxz+HfHoATHGKUljjLscDaOeg9PpS0UANGQCoYhT1APWlG4KVViA3BAPX60uKOKAEYs7bndmY9STk0m0U6jFADdopdop1FADdoo2inUUAN20u0UuKMUAJgUYp2KMUANop2KXFADaKdijFADcUYp+KXFADMGjFPooAZil20+jFADMUbakxRQAiLzVgj5PrUaVIT8uKAKhGDxTSAKe3U00incQmKMcUtFFwG4oxTqTr1p3CwmKUdKDSYpXEGaKMUUaD1IaKKdGjSypGgy7sFUepPApDG0VsSeGdaivfsbWgMuUGFlRgSzmMYIOPvgj2IqCLRNRmgspoo43F7K0MCiVNzOOoIzkYyOvqKAM6ir1rpN/e2M97awiSGA4c71DfdLHCk5bCqScZwBVe3tp7p3SBN7JG0rDOMKoyx/ACgCGir0WkahPprajFb77dW25DDceQCQuckAsoyBjJFMv9PutNufs94qLJjOEkVwMEgglScEEEEdsUAVKKKKACiiigAooooAKKKKACiipIYZbi4jt4EMksrBEUdWJOAKLXAjorRbRNTW6ntvsu6S3gNzIVYFREBu37gcEY9Kht9NvLryDDECJ2dUJYKDsALHJPAAOSTxV+zne1gKlFXp9I1G2huZri2MaWsvkSliOH/uj1/CqNKUXHRqwE1r/x+wf9dF/nW9qf/IMl/D+YrBtf+P2D/rov863tT/5Bkv4fzFSBzdFFWrDT7rU7o21oitIEaQ73VAFAySSSAKAKtFaEui6nBFNJNamNYd4kJYfLtdUbv2ZlH40t3ouoWT3CTxxk28STSmOVXCq5AU5BPXcPzoAzqKvT6Tf22mwajLCBazgFXDqSM5xkA5XO1sZ64NVxbTGye9CfuEkETPnoxBIH5KfyoAhorWPh3Vw8CtbKvnozgtKgCAKGO85wmFYH5scEVmzRSW88kEoAkjYqwBBwR7jg0AR0UUUAFFFFABRRRQAUUUUAFFFW7DTrzU7k29lEJJAMkFgo6gDknHJIA9yKaTk7ICpRVyXTLyDTo9QmjWOCVyibnG4kEg/LnPBBGcVLFompztMsVrloY1kcblBAZd478naCcDng1Xs53tYDOoqzcWN1aQ281xF5a3KeZFkjLL647D61WqWmnZgaWjf8fr/9cz/MVNrf/Lv/AMC/pUOjf8fr/wDXM/zFTa3/AMu//Av6UgMeiir9ppGoX1hcX1tCHgt8+Yd6g8KWOATk4UE8dhQBQorVTw9q0l5BaC3VZriQxRh5VUM4VWxknHR1/Oqj2F0iQyFAUnkaKNlYEOykAgEf7w596AKtFXNR0y90q6+zX0QjkIJG11dTglTgqSDggj6g0Jpt7JcWdukBaW9UNAoI+cFioPtyp6+lAFOitN9B1SMXLPCgW3CszGZMMCu8bDn58qC3y54rMoAcpxmikozQAtKtNzShsdqAFIwaSgtntSZoAdxSkDrTM+1Lu9qAHc0tN3+1W4dPvZ9Om1CKDdbQ/fbcMjGM4HUgblzjpkU1FvZAVqKty6ZqEOpRabLbFbuXbti3DPzdAfQ/Xp3pV0rUXsIr6O1LwSyCNCrAliSVHHXBKkA9CQar2c72sBToqS6gmsruS1uUCzRHa6hg2D9RxUO/2qWmnZgPoq5ZWP2uBpPN2Ybbjbnt9ferP9j/APTz/wCOf/XpAZVLWp/Y/wD08f8Ajn/16P7H/wCnj/xz/wCvQBl0Vqf2P/08f+Of/Xo/sf8A6eP/ABz/AOvQBl0Vqf2R/wBPH/jn/wBel/sj/p4/8c/+vQBlUVq/2R/08f8Ajn/16T+x/wDp4/8AHP8A69AGXRWp/ZH/AE8f+Of/AF6P7H/6eP8Axz/69AGXRWp/Y/8A08f+Of8A16X+yP8Ap5/8c/8Ar0AZdFan9kf9PP8A45/9ej+yP+nn/wAc/wDr0AZdFan9kf8ATx/45/8AXo/sj/p4/wDHP/r0AZdLWn/ZH/Tx/wCOf/Xo/sn/AKeP/HP/AK9AGbRWn/ZP/Tx/45/9ej+yf+nj/wAc/wDr0AZlFaf9k/8ATx/45/8AXo/sn/p4/wDHP/r0AZtFaX9lf9PH/jv/ANel/sr/AKb/APjv/wBegDNorS/sr/pv/wCO/wD16P7K/wCm/wD47/8AXoAzaWtH+yv+m/8A47/9ej+y/wDpv/47/wDXoAzqK0v7L/6b/wDjv/16P7L/AOm//jv/ANegCgvSlPSr40zH/Lf/AMd/+vSnTc/8tv8Ax3/69AGQaQ9a1DpWf+Xj/wAc/wDr0n9kf9PH/jn/ANegRl0lav8AZH/Tx/45/wDXo/sj/p4/8c/+vQBlUE1q/wBkf9PH/jn/ANek/sf/AKef/HP/AK9AGVmgc1q/2P8A9PH/AI5/9ej+x/8Ap4/8c/8Ar0wMqitX+x/+nj/xz/69FIZiU+KRoZ45kxujYOM9Mg5plHegDp5fGuqTaq2oPBbNIVUBWDsFKyGRWyWySGJwCcY4xiqFrr89pFpixWdvu06drhHbcS7NjIb5sY+UdAOlZO4f881/X/GjcP8Anmv6/wCNAGvb+IJrO1urazsraBJ23LjexhJjaM7cseqs3XPXiqWm376bdtOkEc4eJ4WjlztZXUqehB6H1qruH/PNf1/xo3D/AJ5r+v8AjQBrReILuDTnsreCCJCzFHAYtEpdXKKSem5FPOT155qHV9Yn1m4imnghhMalQIVIByxYk5JPVj9BwKz9w/55r+v+NG4f881/X/GgBtFO3D/nmv6/40bh/wA81/X/ABoAbRTtw/55r+v+NG4f881/X/GgBtFO3D/nmv6/40bh/wA81/X/ABoAbRTtw/55r+v+NG4f881/X/GgBtTWlzLZXsF5AQJYJFkQkZGQcj+VR7h/zzX9f8aNw/55r+v+NNNp3QG43ivVTdXc48gLdQ+Q8bR7xt2FBgtk5AY9+9VLbWrq0urGe3RF+xxNEi84YNu3E85ydx5Ht6Vnbh/zzX9f8aNw/wCea/r/AI1q61Ru7f8AW4rGzN4n1Ke0v7aXyyt9I0jnB+UttzjnH8C9ckY461iU7cP+ea/r/jTaic5T1k7jJrX/AI/YP+ui/wA63tT/AOQZL+H8xWDa/wDH7B/10X+db2p/8gyX8P5ioA5utDSNWuNG1A3tsqs5jeIhmZeGGDgqQQfcGs+lBwegP1oA2bnxJfXdld2s0NuftUju7qhDAO6uyjnABZVPTPHWnSeInmuruaTTLQx3cEdvJDmQLiPbtIO7OfkXvisXcP8Anmv6/wCNG4f881/X/GgDSudbubnRoNLMMMcUQRS6A75AhcqCSccb26Adeaht9RMOlXOmvaQzxTusu5ywaNgrKCMEdmPXNU9w/wCea/r/AI0bh/zzX9f8aAN3/hK9QMkLNBbkIrLIu1h55ZFQs3OQdqL93HIzWRfXcl/qFxfTKiyTyGRljXaoJOeB2FQ7h/zzX9f8aNw/55r+v+NADaKduH/PNf1/xo3D/nmv6/40ANop24f881/X/GjcP+ea/r/jQA2inbh/zzX9f8aNw/55r+v+NADaKduH/PNf1/xo3D/nmv6/40ANrS0fWbvRL1rqzCFnTYwfOCNwYdCD1Ud6z9w/55r+v+NG4f8APNf1/wAaqMnB80dwNFtZuH0s6dLFG8TTCZyS2XIJOOuByx5ABqxbeJtStbjUZovL3agS0mQflOGAxg9g5GDkdPSsbcP+ea/r/jRuH/PNf1/xq1WqJpp7CsaF9rV5qGnWljcBPLtQApGcnChRnJwPlUDjHqeazacWBGNij6ZptRKTk7yYzS0b/j9f/rmf5iptb/5d/wDgX9Kh0b/j9f8A65n+YqbW/wDl3/4F/SpAx619O8QXumaTe6bbpGYrvO8tuyMoUPAIB4Y9QcHBrIpwIA+6D9c0Abo8VXv2/T7x7S1d7F/NVSGAkk2qu9sN1wi8DA46c1T/ALXI0+GzFjb4gnaeGTL7oyxUkD5sEfKOoJ96ztw/55r+v+NG4f8APNf1/wAaAL+r6vcazdrPPFFCF3bY4QQq7nLseSTyzE9amj16eL+zXjtLcT6cAkc3zEsmWO1hnBHzHoAaytw/55r+v+NG4f8APNf1/wAaAN1fFV8q3KLbWvlTRiNIyrEQgRmIbeeflP8AFnnB6isCnbh/zzX9f8aNw/55r+v+NADaKduH/PNf1/xo3D/nmv6/40ANop24f881/X/GjcP+ea/r/jQA2in7h/zzX9f8aNw/55r+v+NADKKfuH/PNf1/xo3D/nmv6/40AMrUttcvbXQ7jSItn2eckknO4Z25xzjnYvUHHbrWdn/pmv6/40v/AGzX9f8AGrjKUfhA17zxLfX1+t9PHF5ywyRKw3cF925uSefmbA6DPApsHiXUrbS7TT4Six2kyzRtgk5Vy4B5xjcxPTPvWVz/AM8l/X/GjB/55L+v+NX7ape99RWLOp6jNql8budVRtioFXJACjA5JJP1JNUqkKOeiAfSk8t/Ss5Nyd2M29G/48n/AOuh/kK0qydMnit7VkmfaxcnGCeMD0q79utf+ev/AI6aVmBZoqv9utT/AMtf/HTR9ttv+ev/AI6aLMCxRVf7bbf89P8Ax00v2u3/AOen6GizAnoqH7Xb/wDPT9DR9qg/56foaLMCaioftUH9/wDQ0faYP7/6GjlfYCaiovtMP9/9DS+fF/e/Q0cr7ASUVH58X979DR58X979DRyvsBJRTPOj/vfpR5sf979KOV9gH0UzzY/736UedH/e/SnyvsA+imebH/e/SjzY/wC9+lHK+wD6KZ5sf979KPNj/vfpRyvsA+imedH/AHv0pPOj/vfpRyy7ASUVH50X979KPOj/AL36UcsuwElFR+dF/e/Sjzov736Ucr7ASUVH58X979DR58X979DRyvsBJRUX2mH+/wDoaT7TB/f/AENLlfYCaioftUH9/wDQ0faoP7/6GizAmoqH7Vb/APPT9DSfa7f/AJ6foaLMCeioPtlv/wA9P0NJ9ttv+en/AI6aLMCxRVf7bbf89f8Ax00fbrX/AJ6/+OmizAsUVW+3Wv8Az1/8dNL9utf+ev8A46aLMCxRVf7da/8APX/x00UWA5eiiikAUUUUAFFFKqs7qiKWZjgKBkk+lACUV1v/AAhE2nWcV54q1SDQIphujglUy3Mg9REvIH+8RViw0LwDqM62q+Mr2ymY4WS7sAsRP1DnH411rCVb2dk+zaT+5sV0cVRXYeLPh5r3hOMXdwsd7pzEBbu3yVGem4dVz+XvXH1jVo1KMuSorME77BRRRWQwooooAKKKKACiiigAooooAKKKKAJrX/j9g/66L/Ot7U/+QZL+H8xWDa/8fsH/AF0X+db2p/8AIMl/D+YoA5uiinxxyTSpFEheRztVR3NADKK6K5it4PB0VvbIs01zflTMoyZPLQZC/wCzmQAeuM/RWit7LwbfKqpJcS3cMDTDnorOyqfQHZk9z7Yro9g72v0v/wAAVzCtbW4vblLa0haaZ84VfQDJPsAAST2Aq5f6JqGm2Flf3Kwta3u/yJYbiOUMVIDA7SSpGRwcda6nwBp9vd6R41uZdStbKW30UrG0+/5d9xDGzfKp42sy+vzdOtUrnRryHwLayvfaI+knWJLdbyFC0/meWuSzBN/lbQCFPck4zXOM5Giuo1vwXe+H5dQTUtTsE+yLE0To0jLfLKm9GgYJhwVOcnAFPXwFrhsNWmk8uC60m2+13NnKrpIIsqCQSuwsN6kruz17gigDG0XQ9W8RarHpei2T3l5ICViQgZAGSckgdBWb1r0v4ZaA1n8XtFtdR1G2sdQtp/MazmD7iQhOzIUqHx/CSOeODxXma/dFAC0545IyBJGyFhkbgRmuvm0pNF+FmkeJIub7WtQubdZu9vFAseQvozNLyeuFAHU1pfDvX59S8W6Z4P8AE80ureHtbuUsJ4LlzIbdpDsWaEtkxyIzBsjGcEHINAHnlFdfdeA7mxsp9QvNc0yCxt9Sl0uaVndnikTJyUVSSGAONuehziq1/wCCdYsdcutMUw3cdtbRXzXltueE28qo0cg+XdhvMQAYzk4xQBzNFbniLwze+G3043U0M8OpWovLaWLcAyFmQgqwDKwZGBBHbIyCDWHQAUUUUAFFFFABRRRQBpaN/wAfr/8AXM/zFTa3/wAu/wDwL+lQ6N/x+v8A9cz/ADFTa3/y7/8AAv6UAY9FFeh/Ca902XxW/hbWbewNr4ggksILu6to5Wsbp1xBMrMCVw+0HthiewoA88oyK9V8HaNNr+l+K/hbfaVbReKYQ1zpkjW6LcG4t2JntN+NxDpvIGfvRj1rnprtNV8cWdlbfZI9P00CNp4bSJRJFEn76ZgFw5YKzfNnqBQBzUGi6vc6Ld61b6ZcyaZZsqz3axnyomY4UFumSe1UK9S0nU73xH4E+Jc0dpHGbkWBhsrKARxx5vBtRI0AHGcdM1wOseHde8Pm3GuaPd6d9pQyQm4iKCVQcEqTwcHrjpQBl0VpHQNbXSJdXbSboWEWzzLgxHYm/wC4SewbsTwe1X4vBHi6fQ7TW7fw5qM9hd+YYZorZ3DLGAXbgcKN3XpwfSgDnqKKKACiilFUAtFFFABRRRTAVaeKQdKWkAoFOFIKdTQC9qBSd6dT3EApaKcAa0GAGKdSU8CgAApwFAFPAoAQClxmlpQKqwhAKeFzShaeFpgNCinAU4DFLinYQ0CnYpQKXFOwDcUuKdilxTsIZijFSYpMU7AMxRin4p2ymBHikx7VLto2+1AiLHtSEVLt9KMeooGQ4oxUuykK0CuRYpKlx7U0gelFguMpCPSnkUmKVhkRHtTSKmphAqWhkeKTpTu1IRUjG00inYoqRjMcUwjFSGmmkAz3pOtOPpTTTAaeKDS9aSpYBRS0VIFGiiisgCiiigB8UUs80cEEbSSyMERFGSxPAAFe02eiab8KPCY8R6xDFeeJrkbLWFuVgYjoPoOWb8B15X4MeDFbPi/UYs4JjsVYfg0n9B+NcL8SfE7eJvGdzJFJusbMm3tgDwQD8zfiefpivfpUVgsKsXNe/L4V2/vf5fIhu7scvqOo3urajNqOo3L3N1O255HPJ9vYe1VKKK8Ftyd3uWe8/B3xENb0S98Iavi6S3j3RLL82+E8Mh9QCRj2PtXl3jzws3hLxbPpybmtJB51s7d4z2+oOR+FXPhbftYfEzSSGwtwzW7e4ZTj9cV6h8cdJW58K2WsKv72yuPLY/7DjH/oQX86+nUPrmV88vipvfy/4b8jPaXqfPdFFFfLmgUUUUAFFFFABRRRQAUUUUAFFFFAE1r/AMfsH/XRf51van/yDJfw/mKwbX/j9g/66L/Ot7U/+QZL+H8xQBzdT2t3cWVwLi1k8uQAruwDwRg8H2qCimm07oDptQ8S3B0vSbeyvg0tqHeUi2VMSFjyOOm3aPwqPUdda48LWelpdiSTzpJbhRbqg527MEDttPp171ztFbvE1He73Vuvl/kKx1XhXUtJsNG8VWupXj28uqaYLO3CwmQF/PilyxHQYjI78kcU+LUdGk+GcHh6XUHhvv7ZN4/+jsyLEYhHnI6tkZx6d65Kt7wbpum61460PRtX+0/Yr+9htZDasqyAO4XILAgdfSucZ0mp+IPDmp+EU0OW9mNx4elH9g3bW7E3EDEtJFMM/L8+HXrtLMvTBEXjrWPDniDxPeeMtI1WeGfUpReTaTPbsTBcEhnUPnY0e7JB64IBWuKvYVt9RurdM7IpXRc9cBiBVegD1h/E/gk/Ga1+Iialepa3l99uu9OFqTLaO+fNAbO11DElcHJGAQDzXnN7baNDpsMun6rPdXTTSJJBJa+UEjAXY+7cclstle2Byc1m0UAdponiXSbjwLc+BvE4njsRd/2hp1/boJHsrgqEcMhI3xuoXIBBBUEZ5BzNKv7Twvr9vrNleR6leWTia02ROsayjlHbeATtOG245IGTipfBGjaXr/iN9M1U3QRrO6miNu6riSO3klXdkHK5QAgYPPWuZByAaAOrfWNPm+GEujzXsr6vLrH29laIlSnlFCS/97JzjH49q64+MPCdyNR0O6vrqPTtV0HT9Pa/jtjvtLq1WPaxTOXjYowODnDA4yMV5NRQBb1CK1huzHaaidQQDmby2jBPsG5x9QKqUUUAFFFFABRRRQAUUUUAaWjf8fr/APXM/wAxU2t/8u//AAL+lQ6N/wAfr/8AXM/zFTa3/wAu/wDwL+lAGPShmVgyMVYHIIOCD60lFAHuetau0b6B8f8ATXh/tGaNbe5iOD/xOItqOxX0eLE31J9awPiRpOleH7i717w/sXSvGcUd5pkasCbe2c754yOxWUCL6I1eX+dMbcWxmfyA5kEe47QxGC2OmcADPtQ800scUckzukKlY1ZiQgJJIA7DJJ47k0Ad74OkuIfhT8SZbdpEIt7BWdMjAN0ARketOIu5/wBn7SI0V5PL8VTx24YZClraElRnjkgcVxNtq+rWdlNZWeqXdtaz/wCtginZEk/3lBwfxoOr6s2mDSzql2bBTuFqZ28oH12Zxn8KAPYY9H8UfaPi3B4hN5qPiQ6VtvxFb/uxKt5bEqCAN20DjaoUAccVyviCK+X4LeAmijnAW91WElA3D74Tt4747VyM3ibxLcXJubjxDqcs5hNt5j3chbyjjMec528DjpxUdrr+u2OlT6VZa1fW2n3Db5bWK4dI5GxjJUHBOOM0AZvTiiiimgClFJTqYBRRRQAUuaSnDmmAtOFIKcKQCgU72pKUVQBS+9HelqkgFUd6dSDpThVAKBTwKRRxTwKAAU4UlOANUhNgOTjFP204KBTsCmIAOKdigCnAU7AJinAUoFOAqhDQKXFOwaXFMBu2lxTsU4LTAZtpdtSbaUIadhXI8UuypttG0dqdhXIglLsHpU2KTaaqwrkJT0pNtT7TRtosK5X20mKnKU0pRYLkBUU0rU5FNI9qLBcgK+9MK4qcrTSppWHcgxSEVIRTCOaloq5HjtTDkVMRTCPaoaGiKk704jim1FhgRTCKeelNqepQxh0ppqQjNM59aAGGkp1J60mAlFGRRUAUqKKKyAK0tB0ifX/ENjo9tkSXUoTd/dXqzfgMn8Kza9h+BeiifV9R1+VMi1QW8RP95uWP4KAP+BV24HDfWcRCl0b19OopOyuek+M7+38G/DK6XTwIfKgWztVHZmG0H6gZP4V8q17b8d9VO/R9DRuAGupB/wCOr/7NXiVenn1bnxXso7QViYLQKKKK+fLNzwhIYvHOhOvUX0P/AKGK+kviVbLdfDPXEIzsg80fVWDf0r5v8GRGbx7oMYHW+iP5MD/Svprx4QPh34gJ6fYpP5V9hkqvgq6e2v5GU90fI9FFFfHmoUUUUAFFFFABRRRQAUUUUAFFFFAE1r/x+wf9dF/nW9qf/IMl/D+YrBtf+P2D/rov863tT/5Bkv4fzFAHN1seFxaP4u0iK/sIr+2lu4o5LeVmVXVnAIJUg9D2NY9WbC9n03UbfULUoLi2kWWMugcBgcg4PB59aAPQprLQriT4haFHoFpbpokU9xY3SFzcI0d2keGYthlKOQQR6EYxzHreneFfBOu3/hzWdOl1P/iVoVmSPbILiW2WWOZJN/CB3HG0gqD3Oa5ZPFutJe61eCS287XEeO+Y2sZEqs4dgBjC5ZQflxyKfe+Mdb1LRrTTNRNpeLZwi2t7me0je4ihHSMSkbiozgZJwOBigDptb07wt4J13UfDWsadLqZGmJtmSPa4uZbdZI5kk3/cDuONpBUepzWho1jbeCvj54e8NtplrqC2+oaekslwrFpHk8pzIjAgqAXyuOwGc5NcTe+Mda1LR7TTNRNpeCzgFtBczWkb3EcI6RiUjcVAOBknA4GKsHx94mJ0qZrm3a90kRpaX7WsZuY0jI8tDLjcwXAAzkgcZxxQB0fhvQ9O1ybUoLD+zbzxONRnCaVqhKLqEBHCwPkASht3ykgnK7c4IPCaJHav4gsotQ0661G3MoElnatslm/2FODgk+1aMnjPXZXaWR7TzhdNexTLaRo9vM2NzRlVG37qnA4yAQM81naLrWpeHtdtNb0m48i/tH8yKQqHAOCDkMCCCCQQeuaAOh8S6daQ+BPDWqrp9rZ39xc3ttcC1fcrrH5LJu+YjcPNYH2AzzS6VFo4+FuratPodtcalYapZxRXDvJ8ySxzlldQ2CuY1IAA56k9Kx7/AMVazqOiJolxJbLp0Vw9zFBFaxRiJ3ChthVQVU7F+UHHFdV4Xm1Gz+DXi24tdOiu4ZdTsEkWe2EyFBHckkZHGCV+YYIyOeaAOk8O2+iXGp+D/FFlpcOm3Oo2GswX1nbMyxO0NrIBKgYkpvV8EdNyEj0rntD0bR/GXhjTIzptpot5/wAJFZaSby2LgNBcJJkuGYglTGCG4PJz2rktP8Va1peqRalZzxLPDA9tCHgR0iidWV1VGBABDv2z8xPU5qGLxBqUHh+fQYXhSxnuUu3VYV3+agYIwfG4YDsBg45NAHaeH9K0bV/G+teBtR0aGyQrepaXQys9lNAkjqXbPzqfL2uGHckYxTJ5tB0rSvA2pxeEdNnfU7Z/tsdw0siTbbqSPIG/KsVABIPYYxXL6n4u1zVrye/vJojqFzGYri9jhVJrhSMNvYdSw4Y9W5yTk1DN4k1S4tdItZjbNDo4K2a/ZkGwFy5B4+fLEn5s8mgDtfEHhLR/C8OuayqNNb23ie60W2iki89Io4RuG8FlyWDADPZG/DiPEd1od54kvbrw5YS6dpcrBoLWV9zRfKNwzk8bt2MkkDGSa1F+IHiU3Gsy3E1pdxa3N9pv7a4tI3gmmySJdhGFfLN8y4PJ7GseTWr2TS7rTWjtRBdTpcvttY1dWRWVQrAZVcMcqCAeM9KAM2iiigAooooAKKKKANLRv+P1/wDrmf5iptb/AOXf/gX9Kh0b/j9f/rmf5iptb/5d/wDgX9KAMerEFle3MTy21nPPHH9944mYL9SBxVeu6+GWv22neIrnw/rN28Hh7xLAdL1BgxAiDkeVPj1jkCN9Aw70Acb9ivfsn2z7HP8AZh/y28ttn/fWMVJ/ZWqf2c2pf2Zd/YlxuufIbyxnplsY/WvSfDuljQviT4Z+HXjOQwWI15H1a2kkIhOJPLQMOm3AY5/uyVD4SvfEWg/tD21hqQkNzNrP9nanZzD93PC8uyWN1PBTaTx0AAI6CgDzQwzCBbgwuIWYqshU7SR1APTNEkM0SxtLC8YkXehdSN65xkZ6jIPPtXqHjJ4j8ILODT7qW60iw8W6nb2Ts5dUh8qAxgE9AQCR+NZ/xLfUJtI+H82pNPJOfDcYZ58lsC6uAuSfbH6UAefwwzXEyw28TzSvwqRqWY/QCnzWd3b3rWVxazQ3StsaCSMq4b0KnnPtXRaENdHgzxCbMQWuiyPbRahfyR5dDljHErAFvmIJKjrsBPArvvEOoQaT8UdG1bVtHu9csG8K2S34TMU5iksViaYMc7XUMCCc8jmgDyK907UNNmWHUbC4spWUOqXETRsVPQgMBke9Va7bx3pFpYWmg3+ieJrjXvDt7BJ/Z5u08u4tAsh8yGRMkAhmzlTtO7IriaaAKdTaU8DNMC79gX/oI2X/AH8P+FL9gX/oI2X/AH8P+FXpPC2rxNOrxxZgh89/n/h5/wDiT7UweG9TJKgQlgm/HmDk5xs/3skcV0+ymt4CuZc0Qhk2CaOXjO6M5FNHStL+wr8Jvcwxx7d5d5AFA+TGT7+Yv5+1V7iyktbe1neWJ1uU8xAjZIGSOeOOQR+FZypyWrVhlcU8Vox6Hes1kpaFDexmSLexA2gZ5OMdveks9Gv7++trK1jR5rmIzRAuBuUZ/X5TQqU72sFyiKBipLiGS2uZbaUASQuY2wcjIODzUYqba2YhRTgDnNJTx0qxhTgKQU8UgHAU4CkFOFUgHAVIBimrinjFUIXFOo7U6gQAVIBSLinVYB9KUCnDFLTQhMU4ClGKeMUxDQvtTgtPApwFNIVxoUelKFp2BTgBVpE3GbaXbUoAp4UVSRNyHYfSl2VNx6UU0hEOzmgpU1JgelVYCHaKaUFTEZprDFHKFyEpTCgxU5ppo5QKzIRUZWrZxjpUJAqbBcrsuajZTVgio2HWoaKTICKYRUrDBphqGVciPPNRkVKeDUbHms2ixvtSGl96QnNZspDT0pnQ080zvmgY2kPQUppvWhgGaKKKjQVylRRRWIwr6g+EmmjTvhtYyFcSXrPct75OF/8AHVFfL5zjjrX2ZodouneHdMsQMC3to4z+CjNfVcN0uavOp2X5/wDDGVTY+avitqJ1D4l6nhspa7LZfbavP/jxNcRV/Wrs3/iDUb4nJuLmSTP1YmqFfO4mp7WtOp3bZotEFFFFc4ztPhbam7+J2jjGREzzH/gKMf54r3b4oXItvhhrLE4MkaxD/gTqP8a8q+Btj5/jK+viMra2hUH0Z2A/kDXZ/HG/Fv4Ms7ANhru7BI9VRST+pWvs8v8A3OU1aj63/K35mMtZI+d6KKK+MNgooooAKKKKACiiigAooooAKKKKAJrX/j9g/wCui/zre1P/AJBkv4fzFYNr/wAfsH/XRf51van/AMgyX8P5igDm6KKKACiiigAopcUYoASilxSUAFGTRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQBpaN/x+v/ANcz/MVNrf8Ay7/8C/pUOjf8fr/9cz/MVNrf/Lv/AMC/pQBj1t2XhbWrrTrfWZtMu4NClkZH1NoW8hdv3/nxjIB6ZyTgViVMs1y8K2ayytEW3CEMSpb1C9M0AWtb1W41zXbvVbqSSSS4fIMjFmCgBVBJ64UAfhVu+8W+I9SVPt+qy3EqRCATuqmYxgYCGXG8jHGCenHSsVlZWKspVgcEEYINDKyNtdSpHYjBoA2NI8VeI9Bsbqx0fWLiztbsq00KMNjsv3WwcgMMnDDkZ61FfeIte1PS7TS9R1i8u7Gz3eRbyzFkj3MWYgHuWYnPvWYVYKrFSA3QkcH6UvlyGIyiNjGDgvtO0H60Aauk+Jtf0G0vrTR9WuLK3v1VbmKNvlmCnK5HqMnB6jPFWl8ceMFnsZz4kv3ewgNrb75S4jiIIMe05BUgkEEHINc9TnR422yIyHGcMMHHrQBPeX93fyrJdzeYUG1VChVQZzhVAAUZJPA71WpcHGccdM0lACilptOpgXBqmoCW4lF3JvuBiU5++MEYP4E1KNb1bnF8+TH5XQfd/Lr79fer3hTwxP4r1SXTre6jtphC5g8wf6+faTHAP9pyCBWByD0wfQ1oqk+jYGgNY1RdmLx/3cflKMA4Xjjp/srz14HpVVppZI4kkcssS7EB/hGScfmSfxqPcO5xRkHHPXpSc5PdgXIdRvYLmK4juCJYU8uNiA21cYxgjHQ08anfCOKNbgqIUaNCqgFVOcjOM45P51R6nA5J6Ad6CSGKngg4IPUH0p88l1AnkleaZ5ZWLySMWZj1JPJNJUW8eopRIv8AeH51N+4EtKDimbh3OKUMM4yM/WrTAlBFOBqHIHU4pwYAgtyO/OKe4E4YU4GtjxhYadpXiGO302J7e1ksrO4WOSXzCGlto5G+Y4z8zGsIPzjNNMCwGp4YVXD10F94cnsfCOm+IhcxzRXcrQTQqDutX2h4w/8AvxncPofSncRlBqeDVUNTxJVXAsg04NVYSU4PVXEWQaduqtvp28U7iLIanBqrCTmnCSrRLLQenhs1VDinh6pEstA0oNVxJTw9UiSwDTg1Vw+aduq0TcsBqN1QbqcH9atATZozUYcUbqZI4mgmm7vamFqQCtjNMNBNNJpXHcDUTdacWxxUZNSwGtUbU4tUTNzgVm2UNaoyRTmNRsahspMQ1E3FOLVGTWTZogJppbtSFvSmE1FyxSxppNGeKSpuMOpoopualsB1FN3UUgKdFFFZgWLGPztStIT/AMtJkX82Ar7J1KX7NpF7MOPKgkYfgpNfHGnOI9XspG6JPGx/BhX194jz/wAIrrBXr9jmx/3wa+x4ddqVZry/Uyqbo+NwcjJ6mikH3R9KWvjjUKKKO1AH0B8C9O8nwzqWqMuDdXIjU+qov+LH8q5L436sLzxja6VG2U0+3G4ejvyf0C16/wCEbOHwp8NrBLwiJba1NzcE9iQXb+ePwr5d1rVJtb1++1ef/WXczS4/ugngfgMD8K+vzKX1bLqWF6vV/m/xZlHWTZn0UUV8gahRRRQAUUUUAFFFFABRRRQAUUUUATWv/H7B/wBdF/nW9qf/ACDJfw/mKwbX/j9g/wCui/zre1P/AJBsv4fzFAHN0uKWjp1piCilyvqPzpRg96BDcUYp3y+o/OlGD0IoAZiinfL6j86TjsRQAlJilJXuRSZHqKBiUUpI7kUmV9RSAKKMgd6TI9RQMWijI9aTI9RQAtFGRjOaTI9RQAtFGR60mR6igBaKMg9DRQBpaN/x+v8A9cz/ADFTa3/y7/8AAv6VDo3/AB+v/wBcz/MVNrf/AC7/APAv6UAY9dl4CvfDltc6ra+Jpb7T7W/tlt4dYsYvMk02bzFdX25BKsEKsAQ2CcelcbWppOvajo0N7b2hgktr6MR3MFxAk0cgU7lOGBwQeQRgigD1i68L31pZ+OvEWu6knibU9M03TprDULSY/vrSZwgulZlLbgiqpLDcpY555qp4N1OH4ja94f8ACup6YLubRrTUrm0kupjPPeuIGlht3YgbkEiZC8/eYdDXn2leM/Eui67/AG1pupmG6MH2RlMavE8GNvktGwKNHgAbSMcVFL4o1g6xa6tZyQaXdWcomt2023S1ELg53KIwOeBzQBqeHvEeraldWnhHWtZkOgatqFst6k+HEQEoy6FgTEQCclcZHB4ror/W9d8GfHbU9OgiaO0tNXexfR2Gbaa283YITEflZSmB075681x2u+LtW8RvLLqMOnLPOd089rp8NvJOepLsigkk8n171JeeN/EOoSWlzfXMNxf2kaxQ6hJbobpVUYTMuMsVAADHLDAweBQB6bqDReGbL4yeHtAnjfStHv4P7PJjVzCRe7AysRksFJXNZlm8/jn4eeDrbxTqc1058XHSxf3D75oraWOEsm9udoJLAE4BJrzmw8Tavpui6no9pNCLLVQovEkt45Gm2tuXLMCww3IwRzQfEurnwsnhjzoRpaXBu1iFvGGExAUvv27s4AHXoKALfjhbi18da3pUsBs4tPvp7aGzAwtuiOVCgfRRz1PU5rnK3fEfi3W/Fs1tc6/NBd3kCeWbwW6JPOMADzXUAyEBQAWyfesKgApRSUUAddO2p+D7DSE+xRR3cxXVBNJ8xjcEiIAqeGUDdg8gvVj4h6ejapaeLLK3SCx8RwC/8lCMW1wSRPER1UCQMyg/wMtcUAB0owM8CgD0TxBbappOmWeo+Ejv8N32jwRzSRBZEEvlr9oWYHIWUShyM4ONpXjFdDf2NxceKvF19FHaGx1fw951rJmJUnYRQsfL9GBV8gYIIIPpXjWBnOKMD0FMD2KCa0trnwldNPNoU1nqmmmewlkWSzuF2gfa7d/4RtX94pyMvnPYUbm01W6/4TKG+Mi+KrWWJ7BJCFma0WaQzCHHVvmjbjkqGxkZryyjjAAAoA9j0/URexRuY4X1w+Fr5dVLxITJKjSfZmfI/wBbsEf+0cLnJzT9F1TVptW+GFxcTLI2oSNa6hJIqE3MAumGycn7y+Wx+9/Dj0FeORp5sqRjYCzAZc4A9ye1XNY0ubRNcvtHvGhe5s5mglaFtyFlODg9xmgD0aGK70Dw1oeteGNJtr8Rx3VvrEcpLiOfzZF2Tx7h8hhMZUtx1wcg1leItR1aDwF4TjSTyoLzTJIbrYiDzQt3K0avgZyF2kZ5xjsa4JIzLIqRxl3YhVVVySewAqa0tJLzUIbKLYk08giUyHaAxOOT2pgehfDe3vhdabqQls4dMj120iunwhmwequWI2wFS2c8E8YOKsR2kVr4O1XTbpLjRLmP7b5V7bSJLa3oU82two+6/wAo8tgT95eP4h5xqNjJpurXem3BjkmtJnt3aM7lLKxU7T3GR1qsAo6DFFwPZ9ctbma01GPQZ57XXbfSNOluoy6lby0FpCrrEf4ZI3HK53MC2MbSDkavYtqnhfTNOsYrnT9UaSzhGlGRHtb9miKrcW75GxiB+8U8bnznsPL8L0wMfSl49BTuBu6Do1zrmuxabGhIBLTkMBsjUEucnjOAQPUkAda7DwrqreJtZ1bwhfWVpZxeIU2I4BQWt1Hlrd2JOFUH92TxhZGrzMnIwQCKXORgjIp8wF2aOe1uJLa5jMU0TFHRuqkdRTRJVQNjtS7zT5gLYlFOEnvVPfSh6fMBcEg9aUSH1qnvPrSh/eqUiS6JD61IJRVENTg+OtWpkl4PUgkqiJDUgc1akZsuiT1qQSZqkHp4b0NWpEsuh6eH96phjUit71akSWg9ODA1XBp2atSGTg0v41ACaduPrT5hkv40maj3GgtRcB5YUwtTSaaaTYWFLVGxpTUbE1DYrCE4qMmlNRk1m2AjGo2NOOajPWs2yhjGoyae2ajqGy0xKYaeajNZtlJhkYpM0ho7VJYZ9KKTNJSGLmikooAr0UUVIBkjleo5FfYdnOuveCobiM7hf2AP4tHz+pr48r6J+CviJL/wtJoU0g+1aaxKKTy0THIP4HI/KvpuHq0Y15UZfbX4r/gXM6i0ufO5UoSjDBXg0ldN490V9B8d6pZFNsTymeH0KP8AMMfTJH4VzNfO1abpTlTlunYtahXT+AtAPiPxxp1gybrdH8+f0EacnP14H41zFe5eDYbL4afD+fxVriY1PUlH2e2PDsvVE9s/ePoMV3Zdh1WrJ1NIR1b8l/nsKTsi58avFa2ekx+F7SQfaLwCS52n7kQPC/8AAiPyHvXgNXdW1S91vV7nVdQl8y5uXLuew9APQAcD6VSqcwxjxld1XtsvQIqysOSOSTd5cbPtGW2qTgeppoySABknoB3r0a40fxJpGk+CpfC0pjvrq1+1D7Bdp58k8k8qDCq25sJGo6YHOcc0z4eWGq6L8UfCtxPtSLUmZ4pYpFkWaP50cZUkfeVgR14rzyjzyitCLRr+TSjqOyKOARGZRJKqPIgbYWRScuAwIOM9D6Gp38N6zHpF3qjWn+j2TRpcjzF325f7hdM7lB6ZI64HcUAZFFTW1rLdSbItg6ZZ3CKuemSeBWzHBdaTouv21yDHL5sNk6AggNuLnkdceXj8a0hTctemv5XEYFFaSaHqUkEU6xR7JJhbjMyAq5BIDAn5eAeuKd/wj+rbXP2ZcoHLL5qbhsOG+XOf8RyKPZVP5X9w7mXRWm+g6mgcmKMhYPtORMh3R4ySuD82ADkDpiqstjcQWy3EqqqsQNpcbxldwJXOQCOc4xSdOa3QFaiiioAmtf8Aj9g/66L/ADrf1L/kGy/h/MVgWv8Ax+wf9dF/nW/qX/IOl/D+YoA54CvQ/g/Y2d94+Md7aw3Ma2kjhJkDqDlRnB+prz4Cu1+Gen6pqPjMQ6TrDaRcLbyObhYxIdvAK7Twc5H5V6GA0xNN2vqtP+HIlsfR/wDYGg/9ATT/APwFT/CuK8W6HoyeNPBaJpNmiS3kqyKsCgOAmQGAHPPPNaP/AAi/jX/oo8//AILov8a5PxN4e8VReK/C0Vx40lupp7l1gmNsqG3YLksFHDZHHNfc4yT9l/Aa1j/L/MvMxXqeof2BoP8A0BNP/wDAVP8ACuL+JmiaND4NWSDSbOGQXtuu6OBVOC4BGQO4NaP/AAjHjT/oos//AIL4v8a5Px/4f8U23hdJb7xnLqMP2qFfJa1SIbi2FbK88HBxTxsm8PP9w1o/5f8AMFvuen/8I/oI4Gh6eAOB/oqf4VzvjjQ9Fj+H+uyxaPZRyR2jujpborKQMgggcU0eF/GoUA/EafIH/QPiP9aw/F/hzxbB4L1ae68dzXlvHbs8lu1nHGJVHJXcORmtMRJ+xn+4a0f8vb1Bb7nWeHdB0I+FdJZtFsGZrOJiWt0JJKAkkkc1euvD2gNZTqdD0/Bjb/l2T0PtXIaF4Z8ZP4b014viBPbxtbRskQsY3EalQQuScnA4q1d+FvGxspx/wsadv3bcfYI1zx0yDkU4Tfsl+4e393/MOu5F8M9E0af4b6VPPpNnNLIJC0kkCszHzGHJIz2rr/8AhH9B/wCgHp//AICp/hXmfgDw74ruvAthc2HjeXTbWTeY7ZbRJRGN5H3m55IJ/Gun/wCEW8b/APRSbj/wXRf41lg5tYen+4b0X8vb1B77md4C0PRZLzxYJNIs5BHrEsaB4FbYgAwoyOByeK7b/hH9B/6Aen/+Aqf4V5X4K8O+LJ7rxILTxtLYmHU5IpmW1WXz5B1kO77ucjgV1/8Awi3jf/opVx/4Lov8anBzfsV+4b3/AJe78xvfcztF0PRW+LniqFtIs2ijtrVkjMClULL8xAxgZwK7b/hH9B/6Aen/APgKn+FeV6R4c8WP8TfEVtH43lhu4YIGmuxaqxnDD5QUPAxg9K6//hFfHH/RSrj/AMF0X+NGEm+SX7hv3pfy9359AfqZ97oeij40aTCNIsxE2lyyNGIF2lg+ASuMZwa7X/hH9B/6Aen/APgKn+FeV3fhzxYvxY021bxvK94+nySJe/ZVBjQMQU2Z2nJ5zXX/APCK+OP+ilXH/gui/wAaMNN3qfuH8X93svMH6mf430PRU13wcsekWcay6qI5AkCqHXbnBwORkDg12v8Awj+g/wDQD0//AMBU/wAK8r8YeHPFkOs+F0ufG8t68+oCOCRrVY/s74zvAU/NwDwa6/8A4Rbxx/0Uq4/8F0X+NFGb9tV/cPdfy9l5g9lqZXxZ0bSLb4b3lxbaVZwTJLDtkigVGGXAPIHoTXzhXufxK8P+KbLwNcXWpeNZdVtY5Y99s1okQbLYByvoSDivDK+Vzx3xKvDl0Wmnn2bNYbGlo3/H6/8A1zP8xU2t/wDLv/wL+lQ6N/x+v/1zP8xU2t/8u/8AwL+leCWY9ORHkbbGjO2CcKMnAGSfyBNNr0T4S3UlrrviJo0hYjw5qTjzYElwy27EEbgcc/n0PFAHneRjOaAQehzXouiQv4h8HeNvGN7DazanoVpZx2yQ2scSRrJOEaYxooUlRxkjq4PUCp9FuIvF/wALPGMGvrFLqHh22h1LTtQKBZlBnSGSBmAy6MJAQDnaV46mgDzOrOn3b2eowXUKQySRuGCzRLKmc91YEH8RXVfD/wAP22tzeJLy4iFw2iaJc6nDbMMiaRCqjI7hd5cjvsweM1lz+KdTv/D8Wg3sdncQx3KzxXDWyC4i4IKLIADsOclTkZAIxQBr/FtIYfjR4uihijhjXUpQscahVUZ6ADgD2ricgda+gptamm/avv8AwvPZ2M2i6prjWV7aS2sbi4SQ7WLMwLbucggjaQMYrgYdIstA+FWneLk+0Ne6hrNzZefDtJtkhjjZVG4HBYyEk9cIPfIB531oro/GXiCw8Ta7Dqdjo6aY32SGG5CbQLiZF2vOVVQql8AkAYzk965ygAooooA7+Dw14RGu+FtPurjV/J8QWkEnnIYwbSSSR4t23afMUMuduVODjOaiuvB2k+HruGz8V6u1tJd2k88UlspcRlXljiyu07wzxc4ZcBgexqx4n1K703RvA8lvZ2qXFrpEbRXoXMsUnnytgkHGRkEbgSMjHaucl8Vahc+HrXRL+2s76KyDraXFxFumt0dizIrgjK7izAMGwWJGM0Aal1oXha2h8OrJfahbtrdrBcG5mKeVZ5uHilLKFy67YywwQR3zVvVfAUmlxald3dpc21tpdlFcyEXMc6XvmTiKOSCVBtMZzknnBUjr052bxLfTHRS9tZZ0WNYbb9xkMgdpNsgJIcFnYnI5zjpVi28Y6xZlobdbddPa3ktG09kL27RSOHZCrEn74DA5yCoIIxQB0On+C/D+pxaPqMV9fw2GrWl+RH8jyW1zaxGRlJwA8ZGwggA/MR2yee1bS9JXwjpPiDSftcX2q5uLOeC6kWTDxLEwdWVV4YSj5SOCvU5qOw8V6npt5b3FrHbbLWGeCC3eMtFEsylZCATkswYjJJPT0GKcus3U3hu10BooFtLW4kuo2VMSb3VVbLZ5GEQY9vrQB0vgjw7YXXjHw3a65b3UseoyLcCO3kWPy7dWO6RiytkYjc7eOB1GRUj6Fb6lq+/WZZjrXiRRd6fBbyLxNcS/uhICp+Ug7icggEYyeKzrbx5rVqmliO208y6bbNZpM1sC8sJDjy5Dn5gA7Yxg9Mk4FV5/GOrzx6Szx2i3ukiNbS/SHbPGsb7o1yDtIU9DtyAAM4GKANbw5pugv4wtdMivtXtr60vJSdQtJUQCOJGbzU43IylC3U5HoeaseBtKs4/G+kTa/Ddzy+UdZcRSqoijjRpw8m5Tu3BAcccMOcmsNvF98fEc2uw6bplvczpOkscVtiKTzkZJCVJOMhm4BAGeAKs/8J5rW6B/s2m+bHYnTpJPso3XEPlGICT12ocDGOgznFAEkmiaRaF4vFGpS2+qX0NvdRPCQ6QGdkfMq7ScCJy5wwOSAAeTWf4r0WPw/rn9kiC4ilhjBkeSZJo5wSSksToADG6FWHXqeTUlz4uvr6awuL/TtLvLmyhS38+a13NPEi7ESQZw2FwoIAbAHPFULvWbq9sDZ3EFsygxiKQx5kgSNWCxoxOQnzEkc5IBNUBmUtJS0ALRRRQAUUUUALQKQ0tCEwpwpBTgD6VQmPXpT6aBTqpED0GTUg601RwakUVojNjlFSKKaBUqjvirRLHAVIBTQM/SpQK0SGKBTgKAKlUcVokA0LTwopwGKUZNWkMTaKQqMU/FJg0WGRFKYRU/XqKay0mhFcimEZqZlPpTCKhoRARUZXip2FRsKyaBkBphFSGmEVDBETDIqOpSKiYVmykMPWmGpGqNqzZY00g6kUp6UnSpLEoxSmikMbRSnrRTArUUUVIwrV8P69qHhrXLfV9NcLNCeVP3ZFPVW9jWVRVQnKElKLs0B7xrT+Fvi5olvLYajDpniG2XCQXTBSc9UP8AeXPIIzj05Nea3Hw18b205ifQZWA/5apIhjPvuzjFcjUjTTOmx5pGX+6WJFejXxlPEvnrQ97q07X9VZkpNbHbabp/h3wjOupeJbqDV9RhO6HSbOQSIH7GaQfKAP7ozXP+JPE2q+KtXbUtVm3N92OJeEhX+6o/yTWLRXLPENw9lBWj27+r6/l5Dt1CiiiuYZ3EuoeF7678FQ32q3cdnp9iLTUHtoWWWI+dNJlM/eGJFB79eOlbGleJ/Cljq3ge5e/ljTQXuFuRFZttKtIzqyZYk53YwcHjmvL6KAO6svE2m2nglNEv3g1qGKN3tYJ7UrLYXPmbg0UveJgAWQnBJb5QfmpnjvW9N1vXNU1nRfEF61pq85un0udZFNuzNvaNjnYyqxO0jOQBwK4iigDdsp9GjsNO+0yv5kV2ZLiARk71yu056YADcdeT65rQj1XR5bkNdXchEmpTXcjeQSDlB5bYz0DbuOuK5KiumOIlFWSQrHTWeoaPb2+m28k8siW+pfarg+VzMoC4PX2YY68+9ULXVVRtavJiftd7C0ceB0LyKW57fKGH41kUVLrydvL/ACsFjpG1WwkmmUyyRxR6WllARHkl8Lv4zxn95z7iqWr30F1bWlusgu5bXdGt35fltJDgbFYdyuDz6EDJwKyKKJV5STT6hYKKKKwGTWv/AB+wf9dF/nXQaj/yD5fw/mK5+1/4/YP+ui/zroNQ/wCPCT8P5imgMECu2+GmsroXjIXbafd34e3eLyrOPzJOcHO3uOK4wCvSfgzgfEBucE2coHvytell6bxVNRdndGb2PU/+Fgx/9Cj4l/8AAD/69cp4l8apc+KvC9yPDusQfY7l5DHPbbHlyu3CDPzGvYOfeuL8WsB408FBmAP2yXqf+mdfd4ylWVLWp1j0X8yMUH/CwI/+hS8Sf+AH/wBeuV8e+M01DwwlqPD2sWhN1E/mXdt5SfK27Gcnk4r17n3ri/iYQPBi7mA/0236n/poKeMpVlh53qdH0Q1uIPiDGwDf8Il4j554sf8A69Yni7xxHeeDdWsx4Z123NxbtF5txabI0zxljngV6ick5HSud8cnHw+17ccD7HIOfpV4ilX9jO9To+i7CRzWh+Po4vDmmwnwr4gl8u2jTfDZ70bCgZU55BxVq7+IkS2U5/4RHxGP3bctY4A47nPArqfDxz4V0gqcj7HDyP8AcFXrk4s5yxwBG2Se3BqoUq/sl+86dkGh5L4B8bx6b4GsLA+GtcuzBvXzrS08yNvnJ4bI9a6f/hYsX/Qn+J//AAX/AP16m+F5z8MtI2nOFkHB6fvGrsufessHSrvD02qnRdF2G7XPGPBXjqOzuvEbHw3rVz9q1OS5AtbbzDFu42vyMMMdK67/AIWNF/0J3if/AMF//wBej4fMrXvjDawb/idzHg57Cu5596nBUq7oq1Tv0Xdg7XPF9I8dRxfE3xFf/wDCNa1ILqCBBbx226aLYMZdM8A5rr/+Fjxf9Cd4n/8ABef8aNDdT8Y/FyhgW+y2nAPPCmu5596WDpV3CVqn2pdF/MxtrseL3fjqN/ixpuo/8I1rSiLT5IPszW2J23MTuVM8gY9a6/8A4WPF/wBCd4n/APBef8aL51/4Xjo6lhu/siYYzz9+u5596MNSruVS1T7XZdkDaPF/GHjuO61nwvKPDWtW/wBk1ATlbm28tpeMbUGfmbnpXX/8LGi/6E7xP/4Lz/jR47dV8QeCd7Af8TdTyf8AZNdzz70UaVf21X951XRdkDasjxX4k+NY9W8DXGnL4c1uxM0sf769tfKjGG3Yzk8nHSvDa+nfjAcfC++DHGZoQM9/3gr5ir5LPozjikpyu7LpbqzWGxpaN/x+v/1zP8xU2t/8u/8AwL+lQ6N/x+v/ANcz/MVNrf8Ay7/8C/pXgFmPW14Z8S6h4U1watp0dvM7Qy20sF1H5kU8UiFJEdeMgqSOCD6GsWigDpNL8ZanomuT6lo9pY2UVzA9rPYLCXtp4H+9HIrkl1PHU5BAIIIFULnW5pLK40+ytYNNsrl1kmgti+JSudu4uzMQMkgZxnnrWVRQBr+HPEeseE9ft9c0K6+zXsG5QSgdHVhtZHU5DKwJBB4INT6j4ihv7xLmLwzoun4kEjxWkMipIeuCGc7R7KVFYNFAHXH4ga0fiQPiAbXT/wC2xcC73eQfK87Od+zOM+3T2pNK8d6npem6ppB07Tb/AEXU5hcTaZdws8CTDgSR4YPGwBIyrDI4ORXJiloEWL67+23RnFrb2q4wsVumxFHoOST9SSfeqtObtTaBhRRSigAAA6CjFGKWgAooooAKKKUUAJSgUtA6UALQOaAM08DFMAAp2BTaKYC4oxSUuaADFLiiimAu2jaKKUUAAUU7YDR1pcUxMAgp4UdKQUoHNUrEMfsGKesYpBwKkSrRLHhBT1QUlSJ0rQzY9UGKkCA0wVKtaJEkixjFSCMZ6U1TkVKvFaIpCiMVIIxQvNPHFaJIpAIhT/KFKDzinCtEgGiIelBiXFSZ4pDRYZEYhUZjFT9qYxqWgIWjAqMxg9qmbrTS3GMVk0SynLEQKrN3FaJ+lVpIwxOKzkhMotUbVNIjIeRUJrJiRGaifrUp61G3Ws2Uhh+7UbVIelRk1mzQZSGlpDUloDSUtJSGFFJRQBXoooqRhRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQBNa/wDH7B/10X+ddBqH/HhJ+H8xXP2v/H7B/wBdF/nXQ3//AB4Sfh/MU1uBiLXbfDXQtP8AEPjD7DqQlaBLd5cRSFCSCAORz3riVrtvhtNrkHjAP4fs7e7uzbuGjuH2Js4yc/XFejglH6xDnV1fbf8AAyZ7N/wrHwl/zwvf/A2X/GuY8ReAvD1p4n8M2lul0sN7cvHMGuGYkKu4YJ5HPpXUfb/iX/0Lui/+Bjf4Vy3iO98dN4o8MNd6Np0Vwlw5tUinLLI+35gxPQYr7LFRwvs/dotar7L7ryM1c6n/AIVn4U/54Xn/AIGSf41zHjnwJ4f0vw0t3ZJdJL9pijy9w7jDNtPDE+tdR9v+JH/QvaN/4GN/hXL+O7zxxJ4aVdT0fTre2+0xHfbzmRt275Rg9icU8VHC+wny0mnb+X/gArnT/wDCsvCYG3yLw44/4/JP8axfFfw98NWPg/Vb61iu1nt7dpULXTsMjkZBODW0L/4lYGfD2jZ7/wCmNWL4svfiA/g7VUvtD0qG0a3YTSQ3Jd1TuQD14qq8cL7KVqL2f2X/AJArlnRfht4WuPD2nXE0V40kttHI5F3IoJKgngHA61Zufhf4SNpNiG9B8tsH7ZIccehOKraJf/EceHdOEGgaRJCLaMRtJdMrMu0bSQOhxirN1qHxN+xT48O6N/q25F2xPTsO9EY4T2avRe38j/yDU53wJ8PvDer+B9P1K+ju3uLjezlLp0HDkDAUgdBXTf8ACrPB/wDz73v/AIHS/wDxVcz4CvfH8fgewj0nRNLubFd/kyXFyY3YbznIHvmum/tD4of9C3on/ga1Z4WOE9hDmotuy+y+3oN3vucj4M+HnhvULrxGl2l24s9TktYttyyYRQCM7SMnnqa6z/hVXg7/AJ973/wOl/xrkvBV98QEuvEf2DRNMnZtSka5E85QRzfxKuOo6V1/9o/FD/oW9D/8DWqcJHCexXNRb3+y+/oN37nIaT8O/Dc/xM8RaXKl2bWzggkiUXLBgXGWyw5PTua63/hVXg7/AJ973/wOl/xrkdIvviCPid4ikh0TTHv2ggFxE9wRGigfuyrZySRmuw/tH4o/9C3of/ga1GFjhOWV6LfvS+y+78gd+5yF38O/DUfxW03SFS7FnNp8lw6/aWLb1bA+bOQOema63/hVXg7/AJ973/wOl/xrkby++IJ+LOmyPommDURp8ixwrOTE0W47mLZyDnFdh/aPxR/6FvQ//A1qMPHCXqXov4v5X2XkDv3OQ8XfDvw3Y6x4XhtUu0S+1AW8wa5ZyUIzwWJweOorrf8AhVXg7/n3vf8AwOl/+KrkPG2q+OLa80C/1nSNMtEs7szxGGZpAzquSG7gbc9KYPjXcEc2+mD8Z/8A4msVVy+lWqKrBK9rXj5D95rQd8SfAHhzQ/A1zqmnR3SXMMsYUyXLyKQWCnhifWvDK9V8V/EW88W+G7jR1hsVjJWWQwmTfhWHTcAOuK8sddrEV83ms6FSspYZWjbpprqXG9tTQ0b/AI/X/wCuZ/mKm1v/AJd/+Bf0qHRv+P1/+uZ/mKm1v/l3/wCBf0ryCzHrb8N3djDq8FpqNhb3VndyLDO0i5dEY43If4SM5yPT0rEqe0jklvI1iHzBgxPZQOST6AVpTk4zTQHSWOjxvLeeGpoEN7JqiW0dzt+dFj3+bj2xtOPpUWiXFhfHU9Pu7C3W0NnNNC4jAkgdFLId/U5xtOTg5qLU/Ebv41k17SQYRFdtcW4cZ5LlssPfPI9OKz73UYbia4eysI9PS4/1iRuzDGc7Rnoue3t1rrdSnB+70bXqv6v+BJuT6bDqWs+FdKhtILaa6t4jP5S7QQ8jEE+pEe3nrU1sNMu38YT/ANm2y2MKtJCVTDR5nUIqH+H5cjj1qgniyWLU9O1KPTbZbqzjijd8t++WNQqgjPy8AZx1xWb/AGtKNNvrCG3ihhvJY5H2ZyAm7aoyeRlsnPOQKp1aSd1rv0/u2X47hqRX18L24jnWytbQpGqbLeParEfxEHPJ7+tesNFo1xefD/x3aeHdLfRLjNlrWn/ZlEKTwc3BYDkb4SJV9DuA6YrxwV0Gm+K9W0vwjrPhe2aM6fq7xSTB1y0bR5+ZD/CSrFT6qcVwNuTuwLPxD0H/AIRzx5qOnROk1i7C5sZ44wiT2sqh4XAAwMoy5A6HNcpW/rXijU9c0HQNHv8AyWh0OCS3tpQmJGjZ92127heg9BWDSY0FAooJwCfSkMWiuguvCl3F5v2W7t7v7PxcYPl+Sdm/kvgEYzyPQ+1Q/wDCK698u2x37o/NGyRWyuHOeD/0zb8RjuKAMWitS90DVdPtvtN3AkcYYIf3qEqSzKMgHIGUYZPHBq9eeENUtr2S2ie2nSNihmE6ImV27urdAzKuT1JHrQBztKOlbMnhjWoLR7ma1RFRS7KZk3qACT8uc5wCcY6A+lJB4Z1q5tRcwWYkjMIn+WRSdhzjjOckKxA6nBoAyB71MYJEIEi7SRnBrQuPD+pWmnfbriNUjby/LCsG8wOWAxjI4KnI9xSyeHtYM9zEsMckltGZJVSdHKgZ3Dg9RtbI6jFAGdto2n/JrYPhHXFWVmjgDxOsXli4QlmLFSowcZBHI7cVDb+GNbukheK1UrMu9MyoCV2K+7BPAw68/wC0B1p3Azdp7UbSBz/OrlxoWsWr2sdxZskl3IYoo9yl2YNtxgHI54qe58PXlnpUmoXc9ugE0cMaLKr+buBO4EHG0bSM+ufQ0XAzNjelKEY9q27nwdrUEqxRLBdyGVoSsEysQVcpnr93I69B3qpH4d1iS+uLFbZRPb7N6vKij58bMEnB3ZGMdc0XAoBCenNGxvStZ/CerrFE8KLJ5ig7SwQgkKQvJ5Y7uAOTg0ieGdRe+urJJbZp7eGKYjzlCsJCgUBjgZ+ccGi4GXsYdqXBHp+Nadn4Y1W6uvIeP7PygLOQdpfBXIByODmq99od7p+nR3t0Y1WSXyhGHDOPkDgkD7uQQcHnmi4FZVPWl2noKqZPTNGTTuxMuhSFHtTgp61RBJNODEEVSZLL4B7Yp4HvVIEZ4P0p6ntmqUmSXwMjqKkQVnpknvUgY5+9WqbZm0aC/WpVUis5T781Kreuc1aZFjSQHtUgrODkd8etSqxPetE2UjRXOKkznkVmhj0BNSKSD14rVMaZogEinAN3FUFY471IGI78VSkxl3B7Cgqc5I5qluPFKZPciq5mBawfSmFW/umqpJI6mmlieCTipcmBZKtjOKiYjPPBFQFyB3qMnPPNQ2xMtEHupNMw2chM1WJbHWmE446Vm7iJ5Iy45SqU1rKilwhKjr7U9mYjAJGKmtRK1wijJycVCi5OyEkZTdajfrU8ilZGB7Gq7daykraFoQ9KjannpTGFZMsZSGlpOpqS0BNJQaKQwwKKWigCrRRSgEsAoyScACpGLsf+435UbH/uN+VWr7TtR0uZYdRtJrWRgSFlG0nHBqvHHNMJDEjuI0LvtGdqjgk+3IoAbsf+435UbH/uN+VWLWyvr4SG0gkmEQBcr0XJwMn3JxVYkgkE4I680ALsf+435UbH/uN+VTXFrd2m37TC8O/7ofgnof6j86g3H1NAC7H/ALjflRsf+435Um4/3v1o3H+9+tAC7H/uN+VGx/7jflSbj/e/Wjcf7xoAXY/9xvyo2P8A3G/KnTRzW87wTo8UsbFXR+CpHUEUzcf7360ALsf+435UbH/uN+VOdJYljaQFRIu9CT94ZIz+YNIqyujuisyoAWIBIUZwM+nPFACbH/uN+VGx/wC435VK1vdLbm4aGVYRt+cqQPmzt599px9DUO4/3v1oAXY/9xvyo2P/AHG/Kk3H+9+tP8uf7P8Aadj+Tv8AL8zHy7sZxn1xQA3Y/wDcb8qbS7j6mkoAmtf+P2D/AK6L/Oug1D/jwk/D+Yrn7X/j9g/66L/Oug1H/kHy/h/MU0BiA13vws1bTdH8am61S8jtIGtZIxJIcLuJUgZ/A1wANTwxTTMywxtIVUuQozhQMk/QCuvD1nQqRqx3TuZtXPqn/hOvB3/Qy2H/AH9rlPE3i7w1ceK/Clxb6zbTQ2t1I80iNlY1KYBJ+teBsrxSNHKjRupwysMEH0IpQw9a92rntarHlcV0fXo7kcp9T/8ACc+D/wDoZLH/AL+1yfj/AMW+G77wstvY6zbXU32uF9kTbjtVwSfyFeExpJMHMSM4jUu+0Z2qOpPtyKZu96qtntarTdNxWvqHKfUv/CdeDjyPEljzzzJWF4w8ZeFrvwTrFra69aTzzWrxxxxvlmYjAAFfOxYetNLU6mf1pwcHFaq3UOU+ltD8b+EYvDemRTeIbOKSO1iR0d8FWCAEEfWrdz488Gi0mx4ksWPltgLJknjsK+Xp45bed4J42iljJV0cYKkdQajmilgk8uaNo3KhtrDBwQCD+IIP40lxBXjFR5F+Ich7/wDD3xj4W0/wBptlf67aWtzCHDxSvtZfnYj9CK6r/hPvBX/Qz6f/AN/a+TyR600ms6Wf1qVONNRWiS69B8iPoHwR4y8LWd34na81y2thc6tLPCZW2+ZGQMMM9uK7D/hP/BX/AEM+n/8Af2vksketISKmjn9alBQUV+I+RM+hNH8Z+Fovin4mv5dcto7S5t7ZIZ2bCSFFwwB9s12P/Cf+Cf8AoaNP/wC/tfJOR608wyi3FwY28kuYw+OCwAJGfXBH50qXEFekmlBatvr1dxuCZ9BXnjPws3xe0vUF1y2azi02WF7gN8iuWyFJ+grsf+E/8E/9DRp//f2vktUd0d0RmVBliBkKM4yfTkip7bT7682fZLOafzH8pfLQtufGdox3xzRT4gr03JqC1d+oOCPcfiX4o8Pazp2nWulavbXkolkLCJ8hQYyoJPbkivFhouokcRxf+BEf/wAVVRkntxE0sbRiVPMjLDG5ckZHtkH8qeLuUDG415mLxn1up7SqrPyKStsaVnaT6eLqS68tQ8OxQJVYk7lPQE+hrIlIMhIpz3Ej9WNRE5rilJNWRRo6N/x+v/1zP8xU2t/8u/8AwL+lQ6N/x+v/ANcz/MVNrf8Ay7/8C/pWYGPWg+sag+jRaR5ypZxknYkaqXOc/MwGW56ZJxWfRVKTjez3AKKKKkApRSUooAcKdTRTh1qiQYDim7R60r9qbRcaFwPWjaDwTSUUXXYZrXHiDVrpGSa8G11KMEjRN+QAS2AMnCgZPPFTt4q15rn7R/abCXaF3KijIEnmdh/fGf8A6xrCoouuwGhcanfXUDwXF00kb43Agc4ZnHb+87H8anXX9WW4+0fbNzkuTvjVlbcQWypGDyqn2IFZFGafMuwGq+t6rKHEt+771KsSASwKlDk4/usw/GiLWtShheCO7xE8SwlSisNq5C9RwQGbnryay8+9OHSjmXYDVvte1bUYRDeXxkTIOAiryCSDwOuSTn3qY+JdX3zkXqr9oGJdsKDfkMCThepDtk9TmsSg89aFJdgN668VavcX0l2t0kJeTzBHHEgVTv35Ax1z3PJ6HNQjxFqxuI5hffNGpRVESbApVVK7cYxhFGMfwisYjjikT71PnXYDbfUtSkhtojqG1beXz49qKpWTOd2QOT9aS8vL3UY/KurxWj3BhGiKiqQCBgKAB949PUmswv1x9aVXO760+ddkM2/7a1j7V9pGqFZv7yooz8+89u7cn159afa6pf2kl5cRXEPn3Xl7pDEp2bDlSq4wCMDtxjisEuelSrITjJ6jFHtF/KgubSaxq6YA1XOFAXcittwAARkcMMDDdR60y31C/t7p7qK/QTPGkTM0SNuVMbMgjGRtXnrwKxjIcA9+hoDng8/nT9ov5UF0dAur6xHHGi6sQI8EHy13HGMZOMtjA656VBc3l9d2q21xfpLEowMxJk/KFyTjJO0AZPOBWWsjGMjvTRKc5BNHtF/KguT/ANnQjkzilGnwZx54NQiQkEZ9xTRKe2fzo9r/AHUGhcGmwcfvutOXTICP9d1FVhKxOcnkZFTLMQhAPT5h9O9P2v8AdQaE40yAf8tuaeNNt8j9971A0vGeaas5x1PHvVqr/dRDZeXTrfr5xp66ba95jVNZjt6nI96esxznJyferVf+6iH6F9dNth/y0NSLptsR/rDmqa3JIPJp8dyVYE9v5Voq391EXL66bbDOZDUq6dacYdqpecwPOeKck7biuTz05/KrVd9l9wXL4060zjLVIun2mM5bH1qgLkj5hnjnrUqXBzjJ2npWirvsguXhYWffdn61INPs8Z2t+dZ4uGwRk5FPFw2Op9Kr6w+y+4fN5GgNPsuMo2T704WFgCCY2P41QFw2zgnK0/7USp5PrT+sPsvuHzF4WFjnPkMc8/epjWNlx/o5/wC+6qLdNt6njkc0j3LZZcnnkc0fWZdkLmLy2enHGbM47/vOtH2LTyCPsWf+2lZ63TYznpzike5YNwx/OoeJl2QcxoCy05efsGf+2lOFppmOdMQk9My1lrdEMQSefemG4YEjLcH1qfrMhXNpINJUfNpMZx1zLWlp02iWtyrvpUUe3+IPux+Fck1w2ep+Yeveg3Z2Egk8Hqah4iT0f6juYGozQS300kMe2NnJUegzVAkH+EUM2SaYelY1Krk7jQ4uNuNgz696YXAz8ooJxUZNYubKQ4uP7gFIHH9wUw0dqnnZY7eP7gp8VzJDJ5kJ2MO4qKkFL2klsMk8wnnA5oqOin7SXcLlanxP5c0chGQrBsfQ0ynRlVlRnQOoYEqc4I9OKyA7qLxjocfiS81YWFw63LbjGIooxguWZWCkb8g/ebPTkHPFI+L44og1kLuCUWf2eNAUEdu21BlMDPJQk+57nmrut3fhi9/tC6CWzyLNKttDE7Iqp5kaqwx/sbiO3HTtUGq2vhkWN5a6S+niaSSB4nedi0K5kDjduIP/ACzJx65wMYABVtvFcNrqupzx20qWl9fQ3f2dSANqSFypHTkHHpVmPxlakLHLazqkaIkLx7d9sRbmNnT3LYb8Oueaq6D/AMI+vhy+ttSuYkvdQLxxFog3kbE3IxbPybnIGQDkKal1uTw3c6zpYWaKOxDv9pa1j5C7sgYHqOPagC7L48tftn2mCymR2lRmZim50DoWU/UKR+PpVXWtZ0278HRW9tOFuGkgKWqcrbhEkDEfKMFiyk8nJzWldXvh6aTVVguNOigngicywoI2Rhb42IjodwL8HBBycnpmsfRrbwhLoiT6tOY71d26ISMN2w7/APx9SIx7jNAF6Xxrpkxgzo7xbZkkkeMqGI+/IB9ZcMORwMZFV9U8WadqGm6lapZTo115ZTGFG8JGpdiDk5KE4O773UHOX3Vv4KgsBNb4uJRallVpyPMk/d/eAbIYEycfLkDpxkxahaeD4/EekxWcobTmkIuX87hosjaSQSVYjOen0FAEmn+M7e1h8mWyZ1S1ggjyoYAopDgjIG1yQTnP3RkGpR4x0pbC1tYrK7geGFohcIVaSHKx/cJPTMbenDnjrmOG08G3Fhp0vmRQTysGmV5mwpw5aMgvkDhAD8vXluTil4kg0NbeOLRLm3aOCSVz8+XZWEWAD1bBL45PANAFmy8V6bBruualcWE8i6lMzpGGBARt+VYZAP3gc8jjp3GtJ4r0W2tbCbfJPMpLrDbni1HlIu0cL8uQ3Ge+ef4vOKKAO3k8a2IdlttNeGCSQmSMbcPGTOdn0/er/wB8fSob7xdbXWkT2MUV1E9xZrbuwIVSVdGUbQcbflYHGPvfdHOeOooA7S18bCCzsoHS5k8pLeGZCylXjjEoZRnswkHHsaq6p4nsr5NHWPTFCWLo7wso2kKqgoDk/K20k8Dr0JyTytFAHax+L7GO5uZHjvrkSlW3TeXulUb/ANy+P+Wfzj1Py9OmLMXjnTo44ENjcYXOB8uLUmJU/dAEHqpPUfePfk8DRQBa1K6W+1W7vUiESzytIEUABQTnGBwKq0UUATWv/H7B/wBdF/nW/qP/ACDpfw/mKwLX/j9g/wCui/zrf1L/AJB0v4fzFAGCDWjpGojTbuacozF7aWFdpwQzoVB/AnNZYNamiR2E2p7dRMfl+U5jWWQxo8gU7FZhyAT3yPqKu5Jvr4tVPEmqawiXDNfSxSAuVLIBIrOufQgFfp1q9H4002OOyjXSdiQZG0KP3Z2OodDu+9lwxHHI69CIbKw8HG18y/urZZPtI+SK4c4TzMFck5I28htvpyeRVcJ4RezRykcc1xESwE7n7MwgLcAnnMgA5z1xTuBdbxpZGG6VbSeMzbxsRUEchLowdwc/MAhGORz9c1JPEunP4s/tgW9yEEBThvm8zB+bG7gdsbvx7VLeReFYLDUEshZyTvbv9nJnZ/lEkZR8k/LKV8zK+wGBnmXT28L6jZaZbalJaW0dvabZMOyOZGkfc2dwywAQ9/vDgjo7iKUHim2ttV1G7hsP3F5fx3PkHAHlKzsYz9dw6ccVdfxjpjm/L2M8jXMHkhiAA/7tlBcbjyGYHJLdB0qTyPBVzd28r3ETZtUEiF/LBmCxAjqoC7d5znJYHPYHP0Sfw7DHei5htZBHdsYmuGPmND5UoAHY/Ns7dSD9FcCew8UafBe61qUwnRru9iuI4EClpEBkLIxPG05UH69DUa+M4HCxz286hI0jgkj2l7XEAjZkz33AHr07g1LBa+DBbS3sstuDiKVLcyuSjbYi0fLZZcmQdCfl6jjNK0t/DU+t6t9ta1jtxdARKs7KiwEtueMj7zAbMKc9TweyGWj42s/tOTpO+03mQ2zbdrv56yBjx12qw+rHtVJ/FFq3i6LWPJk8pIDCTsHmNkEbj82c84zuzwORVq3tvBUssaSOkZjUAZnbE7GBW+fLAKBJuHBX0zXLatBZw6lMdPlV7NpH8kb97KoYgbv6eo5qRnSjxdYxzW0tvbXcKwPIy22UaMkmQiQkjJf51B/3e/AEkHjeyW309J9OZ5IE2yPgEq/lshlQ7gdxLbj93nvnBHDmkpAdrL40gkdlFkywli/lhEwX89JA+05Gdqkd/vHsTS3XjS0k8+KG0uDbz+YZklYESloBGMgkkAMA2MnGOtcTRQM7W/8AGNneWl7aJFeRRXkbIzApuQGVHWIAcGNQrAf7x47VmaD4kXQY9QFvDJI8hWSzckAwyDcu4/8AAHYcd8VztFAHcX3jPTrmw1Kzt9KaCOcGOBWAbEflqiq3I+6QWBweWPTrXD0UUAFFFFAGlo3/AB+v/wBcz/MVNrf/AC7/APAv6VDo3/H6/wD1zP8AMVNrf/Lv/wAC/pQBj0UV2/gz4e3PjHSNS1CHU4bMWR2qjru3tt3c8/KPfn9K2o0Klefs6auxN2OIooorEYUopKUUAOFOHWminVRIj9qbTnPApmaT3GhaKSlpDCiiigAoopccUAHandqb29qXtQAtFFFAAfummilP3aQUAPooooAcfX1oXutAxtI/GkHBzQA5uefWkp5Awcf7wpnANAD42wcetI2A/t2pvQ1IwBUNQAwGjODScU442570AOVv05qRWCsCTwOv0NQgrnkcU8be/wBDQIs9tp5I4qIEbsetPUg4J6/dP1FMcAHIqkyWiRW96eG96hBXHTrUgKnmqJJlfDe1ShsN+lVwVH0FSAqQDVpktFtXygYn2NG8g9eRUUZUnHrTjt/pVpkljf3B6805X469KrqV2/SngrmqTEWd4B46U4P2zVcMuMdxTsqT161SYFlZPm5PXilD8fQ4qDcpHWl3ITnPXinzATh9rZzx0NDN8vupxUBK4BPfg1IGRgAe/B4qbgJvAPBoLccnpxUZ2Dv04PFGUzg9+KTYxS3Q5/WkdxkHjn3pv7snk9aT92Uxnn6VDYWFZsr2yOetOiQyuUAz8pP6ZqMeXjJP6Vp6REry3TgZ8q2kYn0+U1m2WjkKbSZxSE+houMRjTTS005qWUkJ3pc0nbFHepKFpBS0nSgAoozRTGVqKKKkAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAmtf+P2D/rov8639T/5Bsv4fzFYFr/x+wf9dF/nW9qf/INl/D+YoA53NKDTc0tMQ7NLmmZozTESZozTM0bqAH5pM0zNGaAHZpM0maTNIYtITSZopBYKKKKBhRRRQAUUUUAFFFFABRRRQBpaN/x+v/1zP8xU2t/8u/8AwL+lQ6N/x+v/ANcz/MVNrf8Ay7/8C/pQBj1NDdXVukqW9zNCky7ZFjcqHHocdR9ahopptaoAooopAFKKSigBw604UwGnA0xA3am05u1NoYBS0UlIYtFFFABSkikpRk0AHalHSm4peRQA6ijFFACHpSKad2NMFAEvFL+FABI4pQG96ABTgg4oIAOMUuDnjPNO2sVHX0oAFI2g46fypGGO3Q0qg5wc4NP2tjkn0NAEXbOKljwQVxxTArZxzT0DKQTnHf6UAMxjgrzTlweCvWnyK27Izz/OkCsehOaAI++CtSKR0Knng0MrcNzzShXOev8A9cUAPU9tp5/mKkYBlyFNMUMeRnPUfWpVDHIG7HUUAQqRjhTUi4x92kKMG704K4P8VWQ0OGP7pqRCOVKmmBX9WxTgHznkGgmw8HB4U5HIqcleynBGRUGH4I3VMm7bjLZXp9KpMVhVI3DKnBqTK9CpzURDZ4Leop/z4BJb3quYmw8EZztPNP4xjbz1qL58Y+apAXIBy1VcLDwy91OKUYII2moxvBxlvXpTvnHOW44PFHMFiTKnOVPIz+NKjDJG088imfvB3bI5pSJFbILccilcdh0hTOQhwwpgYEH5ef61IyuVIBbA+YUzEgOQW556VPMFhDt4Ow4PNKAu4ZQ4P0pcPjBLfl2pdsmzgtkc9Km5Vhg2gkFDXQ6PEo0PW7rZgLaOvPrisJvMJViWOfYV1scX2X4c6nM2Q0sTcnj2pMpI8pbpTKC1JmgEhc0lJmgmkUHejvRQKQC0YpKM0ABFFLkUUwKtKpKsGGMg5GRmkoqRlv8AtG59IP8AwHj/APiaP7RufSD/AMB4/wD4mqlFAFmS9nkjZGEO1uDthQH8wM0qX1wiKiiHCjAzAhP5kVVooAt/2jc+kH/gPH/8TR/aNz6Qf+A8f/xNVKKALEV3NCpVBFgnPzRI38xT/wC0bn0g/wDAeP8A+JqpRQBb/tG59IP/AAHj/wDiaItQuYLhriMQ72G07oI2XHspUgfXFVKKabTugNP+3NQ/u2f/AIBQf/EUf25qH92z/wDAKD/4isyir9rU/mf3isW7nULm7KGYQjZkjy4I4/z2qM/jUPnyf7H/AH7X/CoqKhtt3YyXz5P9j/v2v+FI0ruu07ceyAf0qOikBKJ5AMfJ/wB8L/hR58n+x/37X/CoqKAJfPk/2P8Avhf8KioooAmtf+P2D/rov863tT/5Bkv4fzFYNr/x+wf9dF/nW9qf/IMl/D+YoA5upIZngk3x7c4x8yBh+RBqOigC5/aNz6Qf+A8f/wATR/aNz6Qf+A8f/wATVOigCxJeTSlC4i+Q5G2JF/PA5/GpP7RufSD/AMB4/wD4mqdFAi5/aNz6Qf8AgPH/APE0yS+nljMbiLaeu2FFP5gZqtRQMtLf3CoFAhwBgZgQ/qRS/wBo3PpB/wCA8f8A8TVSigC3/aNz6Qf+A8f/AMTTIruaFCqCLBOfmiRj+ZFV6KALf9o3PpB/4Dx//E0f2jc+kH/gPH/8TVSigC3DqFzBcPPGIN7jB3QRsuPZSpA/AVY/tzUP7tn/AOAUH/xFZlFWqk4qyYWNP+3NQ/u2f/gFB/8AEVWub+4u3RphCCmceXAkf57QM/jVWih1JtWbYWJfPk/2P+/a/wCFHnyf7H/ftf8ACoqKgCRpXddp249kA/kKjoooA0tG/wCP1/8Armf5iptb/wCXf/gX9Kh0b/j9f/rmf5iptb/5d/8AgX9KAMep4bqWBSsYjwTn54lb+YNQUUAW/wC0bn0g/wDAeP8A+Jo/tG59IP8AwHj/APiaqUUATi7mE5mxFvIx/qkx+WMVJ/aNz6Qf+A8f/wATVSigC4NRuc9IP/AeP/4mmSXc0jIzCPKHI2xIv54HP41WpQaBE89zJcbfM2fLnGyNU/kBUNFFAwooooAKKKKAClHTOaT2ozQA7IJpaaKM80AOoo4NFAB600jjPpTxTHPGAfrQA9ZtqgAU77Sf7tV6KALH2j2pwuueVqrRQBa+1/7NH2s/3arYowaALX2v5slKPth/u1VxRigC59tJXBT8aUXuMYSqeKKVgLn23gjZ9KBfN/dqnil20wLq35HSPvmnrqJB/wBX0qhjtS7cUAXzqH/TOgagR/BVClxTJNAakevl07+0h/c+lZuKUYpiNP8AtP8A6Z05dTwciOszFL/OmKxrf2qDg+VyKVdUIHMYOayRweafx2zmgRqjVQMYi6U5dWwCBF1+lZFOHtTA1v7VB58rmnDWP+mVY+eeaUdetAGz/bC8Hyu2DR/bIAGYeB9KxaM0gNxNbXI3RHHfgUh1kAkCPIB68Vi5FHbgGgDa/tvp+67Y6ClGtqDjyv0FYnbOaPego211peAYjjPXAr0LXpYX+HM725zG1uMfpXkmMCuyg1LzvhlqFqz5eAhcH+6WFQykcFmikJx2ozmqELmkzR9KTpQMXJ9KXNJ3pM0AOzRTaX0oC4tFA6UUBc3P7Msf+eH/AI8f8aP7Msf+eH/jx/xrH/tO+/57/wDjo/wo/tO+/wCe/wD46P8ACpGbH9mWP/PD/wAeP+NH9mWP/PD/AMeP+NY/9p33/Pf/AMdH+FH9p33/AD3/APHR/hQBsf2ZY/8APD/x4/40f2ZY/wDPD/x4/wCNY/8Aad9/z3/8dH+FH9p33/Pf/wAdH+FAGx/Zlj/zw/8AHj/jR/Zlj/zw/wDHj/jWP/ad9/z3/wDHR/hR/ad9/wA9/wDx0f4UAbH9mWP/ADw/8eP+NH9mWP8Azw/8eP8AjWP/AGnff89//HR/hR/ad9/z3/8AHR/hQBsf2ZY/88P/AB4/40f2ZY/88P8Ax4/41j/2nff89/8Ax0f4Uf2nff8APf8A8dH+FAGx/Zlj/wA8P/Hj/jR/Zlj/AM8P/Hj/AI1j/wBp33/Pf/x0f4Uf2nff89//AB0f4UAbH9mWP/PD/wAeP+NH9mWP/PD/AMeP+NY/9p33/Pf/AMdH+FH9p33/AD3/APHR/hQBsf2ZY/8APD/x4/40f2ZY/wDPD/x4/wCNY/8Aad9/z3/8dH+FH9p33/Pf/wAdH+FAGx/Zlj/zw/8AHj/jR/Zlj/zw/wDHj/jWP/ad9/z3/wDHR/hR/ad9/wA9/wDx0f4UAbH9mWP/ADw/8eP+NH9mWP8Azw/8eP8AjVyqWpzy29qrwvtYuBnAPGDQA9NOs0dXWHDKcg7j1/Op5YkmiMci7kPUZxXPf2nff89//HR/hR/ad9/z3/8AHR/hQBsf2ZY/88P/AB4/40f2ZY/88P8Ax4/41j/2nff89/8Ax0f4Uf2nff8APf8A8dH+FAGx/Zlj/wA8P/Hj/jR/Zlj/AM8P/Hj/AI1j/wBp33/Pf/x0f4Uf2nff89//AB0f4UAbH9mWP/PD/wAeP+NH9mWP/PD/AMeP+NY/9p33/Pf/AMdH+FH9p33/AD3/APHR/hQBsf2ZY/8APD/x4/40f2ZY/wDPD/x4/wCNY/8Aad9/z3/8dH+FH9p33/Pf/wAdH+FAGx/Zlj/zw/8AHj/jR/Zlj/zw/wDHj/jWP/ad9/z3/wDHR/hR/ad9/wA9/wDx0f4UAbH9mWP/ADw/8eP+NH9mWP8Azw/8eP8AjWP/AGnff89//HR/hR/ad9/z3/8AHR/hQBsf2ZY/88P/AB4/40f2ZY/88P8Ax4/41j/2nff89/8Ax0f4Uf2nff8APf8A8dH+FAGx/Zlj/wA8P/Hj/jR/Zlj/AM8P/Hj/AI1j/wBp33/Pf/x0f4Uf2nff89//AB0f4UAbH9mWP/PD/wAeP+NH9mWP/PD/AMeP+NY/9p33/Pf/AMdH+FXtMvLm4umSaTcoQnGAOcigC1/Zlj/zw/8AHj/jR/Zlj/zw/wDHj/jVysS+vrqG+kjjl2oMYG0HsPagC/8A2ZY/88P/AB4/40f2ZY/88P8Ax4/41j/2nff89/8Ax0f4Uf2nff8APf8A8dH+FAG7DZ21u5eGPaxGM5J4pZ7WC52+cm7b05I/lWD/AGnff89//HR/hR/ad9/z3/8AHR/hQBsf2ZY/88P/AB4/40f2ZY/88P8Ax4/41j/2nff89/8Ax0f4Uf2nff8APf8A8dH+FAGx/Zlj/wA8P/Hj/jR/Zlj/AM8P/Hj/AI1j/wBp33/Pf/x0f4Uf2nff89//AB0f4UAbH9mWP/PD/wAeP+NH9mWP/PD/AMeP+NY/9p33/Pf/AMdH+FH9p33/AD3/APHR/hQBsf2ZY/8APD/x4/40f2ZY/wDPD/x4/wCNY/8Aad9/z3/8dH+FH9p33/Pf/wAdH+FAE+qWsFt5Pkpt3ZzyT6etZ1SzXM9zt859+3pwBj8qioAO9FFFABSjrR9aDzQAcZ5oo5zRigAxxSnpR9aKAADpS45zRRQAVGetS+9REHrQAlFFFAC5pKKKAFyaMmkooAXJpct602lyT1oAcC2OKAWPf9Kbk0ZPrQA7Lf5FALE4BpuT60An1oAf83rQd2abk+tGTnrQA/L4pfm9f0qPJ9aXcfWgB+T/AJFLlsdajyfWjcfWmKxJlx3pQ756/pUe4+tGT60ySYFsckD8KAz+o/Kocn1o3H1oAm3Oep/Sl3SDjP6VBuPrS7m9aYE4Mh70u6Ud6r729advf+9QBKWfs36UbpMdf0qHex70bm9aQaE2ZMZz+lKDIe9Qbm9aXe3Y0DJd0meD+lKWl6E/pUO9s5zR5j92pDLAaQnk/pTmuZ4oJIEkIjlADj1wciqu9/71IST1OaEAdRRRSd6YhaPxoNFMGGTRRxnikHBoELS5+tNpevWkMUdKKMgCigdyCr+k2Eeo6itrNc/ZoyjsZNobGFJA5IAyRjJIAzkmqFS281xbzrNayyRTJyrxsVYfQipGdBJ4WEaQRm+KXM981ksciKu0hwm5vn3Dr2UgetJb+GoLtrkw306xptSIy2uxndlkYbhu+Vf3TfMCeo464xjeaibZrY3VyYGbe0Zdtpbrkjpn3pWvdTeWaV7u6aSddkrGRiZF9GPcexoA6KXwYtvBp1zPqZMF7bPc5ig3Mm23SYrgsMn58dRxg98Vzt/YS2Os3WmZE0sE7QZQffIYrwPfFJHealC6PFdXMbx/cZXYFflC8enygD6ACoF89ZRKu9ZAdwYZBB9c0AdFfeFRpmq6lYXt5IDZ2ouUdIMiXoCOWGBuJGeeh4rL0TTF1fV0sWn8hWjlkL4U42Rs+PmZRztxkkAZqCK81KFWWG6uY1ZDGwR2AKkklT7ZJOPc1AnnRsWj3oSCuVyOCMEfiCRQBv33hy20+ynuJ9SJMV/LZ7VjXkRlMvguG/j6AHp15zTrrwxFY6neafd6g4mtLVrhvKhDDIPyryw4KlWz/tdOKxWvNSa3ktmurloJW3yRmRtrtxyR0J4HPtRHealE8jxXVzG0q7HZXYF1xjB9RjtQBv2nhS3utT0mwOqiJ7+Hz3do1Kwjy/M5Afd09QvtmsPV9ObSdZu9Mkk8yS1kMTkDHzDhh+ByPwpjXmpNFFE11ctHCCI0MjEICMEAduOKgk8+WRpZd7u5LMzZJYnqSaAI6Kdsf+435UbH/uN+VADaKdsf+435UbH/ALjflQA2inbH/uN+VGx/7jflQA2ilIIOCCPrSUAdhWbrP/Hkn/XQfyNaVZus/wDHkn/XQfyNAGDW5Y6Ct7opvxdssgmEZiEYIVSyLvJLAkZfHAIBABIyKw6sR3F6lsbeKeZYGYOY1YhSw6HHTPvQBuT+G7aG71CIahLJHaOsIaOBZGeRt2OEc4X5Dk5JGRxU1t4QF1JZxLqaxvcRNI5kiwiH7N56gHdyMYUnA2n1rCfUNWkmkmkvrt5ZE8p3aViWT+6Tnke1Rm4vjHHGZ5ykSskaljhFb7wA7A9/WgDd1Dwp9gstSla9ZprCeWJozDtDLHJGhOd3BJlHGOx5qhoWg3GuyXqW7FTa2zT8IW3kYCoPck1SkutQlhaGW4uJIncysjOxDOerEevvUcb3UP8AqXljwwf5SR8w6H6igC3eWEFtpWnXkdzJJJdq7NG0QUJtYrwdxz09BVy08Prc+E59dN5sMUrR+TsBzgxDOd2f+Ww/hI45IyKy5bi+mt4reaeeSGHiON2JVPoD0piyXSRGJHlWM5yoJA5xnj/gK/kPSgDpX8JQf8JBqGlRaruGnqZJpTGh/dq+2RgFdvuj5sEg9c4xVSx0C2vRpQF/JG16szPuhUCIRgnglwDnHfaBWVPe6lczGa5u7maUoYy8kjMxX+7k9uTx70q32qIsCpeXSrbkmECRh5Weu30/CgDci8KJP4a1TXItSHlWEzRmNkGXA2jcCrEY3Og4J69TXL1akub+XzfNuLh/NOZNzsd54PPr0H5D0qvsf+435UANop2x/wC435UbH/uN+VADaKdsf+435UbH/uN+VADaKdsf+435UbH/ALjflQA2tLRv+P1/+uZ/mKza0tG/4/X/AOuZ/mKAN6ub1P8A5Ccv4fyFdJXN6n/yE5fw/kKAKqqXdVHUnHTNdTP4Tt4JbzdqjmC3gEySeUi+bmRk4zIB1U8Z3ZyNuQRXKd+KvjUtYEzTC/vBK6eWziVtzL/dJz09qANFPDsTPaxteyhngNzMRb5VF8kzAK275m2jGDt5/Orkvgx49H1DUl1FWWymaIx+XhiAYQG68f67kdiAOc8c6t1qCiALc3Ci3JMIDsPKJ5JX0/CkNxfEODNORISXBY/MSQST65KqfwHpQBf8QaKuiagttHdNcxuHKu0flt8srxnIye6EjnoR9Ksx+GJfsWh3txO8cGqzGIlYtxh+bap5Iznk4yOBWLcS3l3O091LNPK3V5WLMfxNPjub+J1eK4uI2UqVZXYEFQQuPoCQPTNAEd3FHBezQRSNIkblVZl2lgDjJGTj8zXWX3guCw1S9tJdXJjtbZrgyCOMFsT+TjmTb15+9ntjNclK1xPM80xklkc7md8ksfUk9asR6hqsMxmhvbuOUggukjAkE7iM57nn60AaS+HovsOlXst8yxalKsce2LcRyVk43D7p2/UMDxST6Faw6Xe3329yILp7ZEMaKX27fmwXz/F0UNjvWTHNeQtE0Us0ZhYtGVYjYT1I9DxUhvtUaOeNry6KXB3SqZGxIfVvX8aANbxX4ZPhe9t7Zr5bvz4zKrKm3jO31P8AEGH/AAGudqaWS6uGDTvLKQMAuS2Bknv7kn8aj2P/AHG/KgBB3pfWjaw6gj6iigA/Gj+dFKBuYKOCeKAE4HejI65rotM0a61O01mexuEgTSoTM0fllnmA3E8geik+3pgEjoE8A6pLDqssWv2i/wBnJbOUnjaOSbzow4CKRztBGfzqrIDz7IPejIx1rrdb8N6hoss5Gqw30EF4LKSa1TeEfaGOccZGcYz1FWb7wleWEskcutxll1dtIVfJw7spTc4QndtHmDoD07ZFGgHE7h60uR6iu6XwVqJkgQ6yn76/urJcW5LDyFJd9v3udvC4rO0zw7qupeOJPCf9oQxXMUk0bTEApmNWJx067e+OvNGgHK5GetLkAdRXcjwXqYaxV9YizdQzzny4GkKJFI0ZwoG5iWXgbRxz2NSx+BNVbT7S+k1q3SO5sJL/AAEyyKhjG3BxyfNXrg8Hjpk0A4LI9aTK12jeEdVt7S0utR1JLSO70p9VixCXyq9Yz0w23a3phxQPCOqSWs08WqIRFp0WoENAy53xvIE6cYWNvmPy5wO9GgHE8Z46UYznArq/FPhjUPC2vW+jarc294bmISpLAONpd0BBIB6ocj8Otcrkik0A3FJTsGjFIBtFLijFACUUu04zW7cQeHEgt/InkeRrJmk+YjbPtBUdP72Rj6GgDBoqzbJbmO5kuHwUi/doDgu5IA/AZJ/Crmmw6PJpuovqE7R3SKv2ZRn5jzn/ANl/AmgDKpRWlrkWlw6vJHo0plswq7WJJ5xz196zcUAGKBRiloAKKKMGgAooxRg+lABRRg0YPpQAuaM0bT6Uu00CsJRS7aNtO4rBRS7fajFFwsFFLijFFx2EopcUYpBYSilxRigYlP2cZpUHzVPsATFAFWkpxHOaSqJE6UtFFACUUtJTELQKO9HWkMSilopXCxDRRRSKCiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKAOwrN1n/jyT/roP5GtKs3Wf8AjyT/AK6D+RoAwaKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAK0tG/4/X/65n+YrNrS0b/j9f/rmf5igDerm9T/5Ccv4fyFdJXN6n/yE5fw/kKAKdFFFABRRRQAUUUUAFFFFABRRRQAUUUUAKKKBRQAtFFIeRigC8s8m2XclwjOoEpicqHH+0MU57p55DJJLfSvwCzTbj6AZx+FX7nxNdXkt9JcRZN1GkSqj7VjVZA4GMfNz6+ppsviAtFqcUFp5Iv5DKT5pOxicnsM8jj096rmAorcvCHgV76ISMGaMS7dzDkEjHJpWuHkuRM73zzh9wcy5cPxznGc8D34FStrE7+JE1yVN8qzrPsZiQcEHGTzjitCXxXLNN5jWSqftKT5WQg4XaducdSUHP14ouBmi+uA+0XOohvMMuBcHO/u3T73v1qsskAbcouAxzyJBk569q1o9fCXcF19jYywvOQwnIJWXdkZxnI3cN7dKoLqDDWm1RoUMhlaYIOFDHJH4AkH8KLgKl7MTGsc+oExlmQLcHKE/eI44zzmmxXTwsDBLfRHG0FJscEAY4Hpj9KNMv207UBdhHkIR0wshQncpXORn1zWsPFt2tvaQi0gH2W1a2VuctlUCsfdSgYflRcDIZ1A+ZbzDDvJ1BGPTpgD8qkknmYESNqDDyxGd0p/1Y6Kcj7vt0rVj8WTxGQrYxsJbNbNldsgBV2hhwMHoe/Iqr/wkNw1pdW80Zk8+CGDcZDlRGpAPIPXOSOKLgZr3BWTdtmMw4DTPuK59BjryfzqAoy5VkYEdcjGK09U1mTU9ZTUngEbIQQm4tnDFuSevJx7AAdq0bvxbPdT3Exso0eZ0cEOcrgoT25z5a88Y5pN3A5vypFyTG/BwflPB9KBFIRkRvgnbkA9fSuhHimZbtrqO02yG7juwDMSoZEKgEY5znPb6Yp03iqWaWGUWSxGK6a6CxPhRkAbcEH04/kaQHNlCBkqQM4yR39KTArY1DWnv9P8AshthGv2h7gESFtu4k7cH/e6nPTtznJxQAmM0Y9qdRQAzApcZ7UtFACYFGKWloAbilxRS0AJijFLijFACYoxTsUUAJRTsUYoAbRTsUYoAbg0Yp+KWgBmKNtPooAbto20/BoxQAzbS7adiigBu2jbz0p4BPalAPtQIEXmpmHyUxetPJ4p2GVD1NNxUjDmmUCE/CgCloNFwExRS0UwsIetGKDRzQISilHSikMgooopDCiiigCa2tri8u4rS1iaaeZgkcaDJZjwAK6Hxl4ZTwnf2GlvOZr1rRZrogjarszfKvsABz3ruPhvpMOheJ9Iju4Vk1zUVaURsM/YbYIW3H0d8AAdlPvXJfE+++3fEvV3BysLrAPbYoB/UGvWnhI0sG6s/ibS9NL/ft6feTe7scbXq1p8PPBkOn2f9v+Ml07UpYEmltmeNTEWUMBzz0Irg/Cmk/wBueLtM0sjMc86+Z/uD5n/8dBpnifVP7a8V6nqgOUuLhmj9kzhR/wB8gVjh3TpU3VqQUruyTv6vb5feD10PSk+Hnw1b/moUJ/7eYR/Osjxjovgbwz4bMHh/VI9Z1G+dUMhnjm8iNTuJXYMKSQoz1xn3rzWitJ42k4OMKMYt9df1Cz7hRRRXllBRRRQAUUUUAFFFFABRRRQB2FZus/8AHkn/AF0H8jWlWbrP/Hkn/XQfyNAGDRRRQAUVt6J4bu9Zjku3ubfT9OhYLLe3b7I1P90d2b2H6V12nfDjQtdD22gePLS91BVLC3e1aINj0JOSPcA12UsHWrJci321Sv6JvX5CbSPNqKt6lp15pOp3Gm38JhurdykiHsf6jvmptK0a81Zp2g2RW1snmXFzKcRwr6sffsBknsDXMqcnLktqMzqK6HS9G0TVtRTTIdclt7qZtkMlxahYXc9AWDkrk9Dg++KydT0290jVLjTdQhMN1bvsdD2P9QeoNVKlOMed7bdxXKlFFFZDCiiigAooooAKKKKACiiigArS0b/j9f8A65n+YrNrS0b/AI/X/wCuZ/mKAN6ub1P/AJCcv4fyFdJXN6n/AMhOX8P5CgCnRRRQAUUUUAFFFFABRRRQAUUUUAFFFFACiikooAdSjrTc0ZNACnrRSZNGaAFzzTjjHFMya27GytprGOSWLcxzk5I7mgDH7d6O1dD/AGbZf88f/Hj/AI0f2bZf88f/AB4/40Ac8OlLXQf2bZD/AJY/+PH/ABo/s6y/54/+PH/GgDn6K6D+zrP/AJ4/+PH/ABo/s6z/AOeP/jx/xoA5+iug/s6z/wCeP/jx/wAaP7Os/wDnj/48f8aAMClre/s6z/54/wDjx/xpf7Os/wDnj/48f8aAMCit/wDs6z/54/8Ajx/xo/s6z/54/wDjx/xoAwKK3/7Os/8Anj/48f8AGj+zrP8A54/+PH/GgDAorf8A7Os/+eP/AI8f8aP7Os/+eP8A48f8aAMCit/+zrP/AJ4/+PH/ABo/s+z/AOeP/jx/xoAwKBW//Z1n/wA8f/Hj/jR/Z9n/AM8f/Hj/AI0AYNFb39n2f/PH/wAeP+NH9n2f/PH/AMeP+NAGDS1u/wBn2f8Azx/8eP8AjR/Z9n/zx/8AHj/jQBhUtbv2C0/55f8Ajx/xo+wWn/PL/wAeP+NMDCord+wWn/PL/wAeP+NH2C0/55f+PH/GgDCpa3PsFp/zy/8AHj/jR9gtP+eX/jx/xoAw6Wtv7Baf88v/AB4/40fYLT/nl/48f8aAMWitr7Da/wDPL/x4/wCNH2G1/wCeX/jxouBi0orZ+w2v/PL/AMeP+NH2G1/55f8AjxouBj9uKM4rY+w2v/PL/wAeNL9htf8Anl/48aLgZAJJobpWx9jth/yz/U0fY7f/AJ5/qaLgYTVHW/8AYLT/AJ5f+PH/ABpP7Ps/+eP/AI8f8aLgYNGa3v7Ps/8Anj/48f8AGj+zrP8A54/+PH/GgDApOnSug/s6z/54/wDjx/xo/s6z/wCeP/jx/wAaLiMCjFb/APZ1n/zx/wDHj/jR/Z1n/wA8f/Hj/jRcDBHSit3+zrP/AJ4/+PH/ABoouBzVFFFIYV13h6wtNI0v/hL9bgWWFGKafaP/AMvcw/iI/wCeadT6nAql4Y0GLVrie+1KU2ui6eolvLgdcdkX1djwB+NV/EWuy69qnniIW1nAohtLVPuwRDoo9+5Pc12UkqUfbS3+yv19F+L9GLfQ9F+DrXWsePtW1/UZjNMlszPK3992HPtwrV5dq14dR1u+1Akk3NxJNz/tMT/WvVfhr/xKfhX4v177rujRIfdYzt/WSvHa7MW3HCUIPd80n83ZfkSt2eg/DjTL6Sz8R6zYWklzdW1kba2SNct5svyhh9Bkn2NQ2/wm8bXCbv7Pgjbrse5j3fkCcVxSXd1FbvbR3MqQuctGrkKx9SOhpkU0sEqywSvFIpyroxBB9iK5416DhCFSDdr7NLd+j8vuHZmzrvhLxF4aK/2zpctsjHCyjDox9NykjPt1rDr6G+GuvHx14R1Hw/4kH257YLG7yctLG2dpJ/vAqeevQ9a8H1jT20nXb/S3bc1pO8O7+9tYjP6VrjcHClThiKLbhPvumujBO+jKNFFFeUUFFFFABRRRQAUUUUAFFFFAHYVm6z/x5J/10H8jWlWbrP8Ax5J/10H8jQBg0o68nFJRQBra1qgvpIbS1LJptkvlWsR447uR/eY/MfrjoBU/g43K+OtDNoxWb7bEAR6bxn8MZz7VhV6F8PLa30WG98e6sn+iaapjtEPBuLhhgKPoD+Gc9jXdhlKtiItu2t2+yX+SE9EHxWUX/wAVrm1sY/NuGEMJVerSFRgfXkCneP44PC+lab4FsHBMSC71GRf+W07DgH2A6D0Iqb4YW83ib4rNq+oHzZIRJfSEjguTgfkWBH0rkfF2pnWPGer6iW3LLcvsP+wDtX/x0Cu2vNOjUxKVnUk0vTd/foiVvYxFYqwZSQQcgjtXqHxet1nHhrxFtAl1KwHmkDqyhWyfwfH4V5dXr/xhUWnh/wAHaa3+sgtmDD0wka/0P5VjhlfCV79OX77/APDje6PIKKKK8ooKKKKACiiigAooooAKKKKACtLRv+P1/wDrmf5is2tLRv8Aj9f/AK5n+YoA3q5vU/8AkJy/h/IV0lc3qf8AyE5fw/kKAKdWrHT73Urn7PY2zzyBS5CDhVHVmPRVHcngd6q16r8QdJXwR8OPBPhy0Xy7jX9NTxBqcw4afzWIgjJ/uxqpO3puYnrjABzGm/D/AFbVpFt7PVvD7XjnCWz6zbI7nsFJfaSfTdWLr3h7XPC+sS6P4h0u50y/i5aC4Qq2OxHqD2I4NZde8aDcN8Tv2cPE2la232nW/AaR3+l3knMn2RiRLAW6lFCkjPTKjoKAPB6K7SD4XeNbjwrH4mi0pDp8lytruNzGHjZkL7pFLZiXapJZ9oA56c0urfDTXtM8IS+K4L3SdY0m3lSG7l0u+S4Nm7/dEgHIyeARkE96AOKorT0zQ7/VIZrmERQ2duyrNd3EgjijLZ2gserHBIUZYgEgcGtLxL4I1zwtYaXqd8La50vVkaSyv7OdZoZ9pw4DDoyngqQCKAOarsLjQtL8NaBompeIIJ72+1mE3kFjFMIVitt7Iru20klyrkKMYUAkndgctaWst7eR2sLQpJIcAzTJCg+ruQo/Eivb/jT4D1j/AISO0ezn0h7LRvDdhGy/2vaiTZFbKWKRGQSOCckYU7s8ZzQB514w0zw0NO0rX/BumeILXS7uPy7k6pGHiiuh96OKdQBIMc8gEd/bjq77WdH+JOnfCLTH1w3Nt4P/ALRYWdpNKoxclGLMI/vL8ufvY+9x1NZ178PfEVh4Hi8ay/YZdClnFslzb3sUv70jOwqpLK2MnDAcUAclRXRa34O1Xw/pVjqeoXGn+Rfx+dbLDexyySR5I37FJYLkHkgZxXO0AFFFFABRRRQAV0mmf8gyL8f5mubrpNM/5BkX4/zNAFyiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigDj6ns7cXd9BatcRW6yuEMszbUQE9SfQVBRTW+oHsGs6F4Yu9FsNC0rx9pNnplqPMdGOWuJj96RyDz6AdhWCvgDw4evxJ0cfh/9lXntFelPGUaj5pUV98v8ybPufRieF9Ksfg6PDz+K7K2tr6Xd/aT7RHIS+8BcsAchcdexrx/xh4W0rw0tj/Zvia31xrneX+zquIgu3GSHbrk/lXb/Fr/AIlfgvwj4dHBii3OvoURVz+bNXjoVmOFBOBniu7NqtJSWHVPWMYq93p1tbbqTFPcSiiivnjQ9o+AsDm8125x8ipDH9SSx/p+teY+LbpL3xtrd1GcpJezFSO43nH6V6/4fkHw4+DU2qXeItU1ImSGNvvbmGIxj2A3H6mvBySSSTknvXu49+ywlDDPfWT+exEdW2JRRS4rwixKKXFGKAEopcUYoASilxSUAFFFFAHYVm6z/wAeSf8AXQfyNaVZus/8eSf9dB/I0AYNFFaGk6Tc6xf/AGa3KRqqmSaaQ4SCMfedj2A/+sOTVRi5NRjuBZ8O6DLruoMjTLa2Nuvm3d2/3YIx1J9SegHc1c8VeI4tXkttM0uJrXQ9OUx2cB6n1kf1Zup//XmPWtatjYJoGhB4tJhbc7sMPeSf89H9v7q9h71m6TpV1q941vbKdscbTSyYJWJFUszH2wK63Llj7Clq3u+/kvJfi9ewvNnp/wAFSLeDxTqI+/b2qbT+Dn/2UV5D1OTXqXwau421bWtCdwjalZEJnuy54/JifwrzCSN4ZnilUpIjFWU9QR1FdGJd8HQt05vvuv0sJbs0vDmnHVvFOl6aF3C4uY0b/d3DcfyzXZ/GXVV1Dx8bONspp8CwnHTecsf/AEID8Kq/Ds22hnUPG+oqPs+mxmK1U8edcuMBR9Fzn0BzXE3t3cahf3F9dOZJ7iRpZGPdicmpc/ZYP2fWbv8AJbfe7/cG7K9FFFeYUFFFLigBKKXFGKAEopcUYoASiiigArS0b/j9f/rmf5is2tLRv+P1/wDrmf5igDerm9T/AOQnL+H8hXSVzep/8hOX8P5CgCnXvXxEt/8AhYPwD8D+PtGH2ifwxZLoGtQpy9sEwIZGH91hnnplwPXHgtdB4V8ZeJPBWpyah4b1N7OSZDFPGVWSK4jPVJI2BV19iDQBz9ereDdVXwb8FvGuo3R2XfiqKPR9NhPWWMMWuZcf3FG1Ae7Njsccnf8Ai+0v5muh4J8OWl2xz51tDOqg+vlGUxfhsx7VgahqV9qt19pv7hp5AoRc4Coo6KqjhVHZQAB2FAHpHh+R1/Zk8bqrsqtremhgDwRtmOD+IH5UfDx2/wCFP/FuLcfLbTbJivYkXseD+GT+dcxY+O9S0/wPeeDYdN0x9KvZUnuBJATJLIn3H37sgjJxjA5PHJpPD/jrU/DnhzVtBsdO02Wz1iNYr77RAXedFbcq7t3y4PI246D0oA9C1xDpP7L/AMO9V0ixs7iCfUdRGptNbrMFui6iLduBwfKj49hXm2seNtf1vwzYeGryW2TSdPme4t7a3tY4VR3+8cqoJz9av+FPiT4g8JaVqOiW0NhqWhakwe50nU7fz7Z3HRwpIKsMDlSDwPQYxdb8QSa0URNK03SrWNiy2+n2/lrk9yxJdvbcxx2xk0AY1ep/Hb/koOm/9gDTP/SVK8ytZlt7qOd7aK5VDkxS52t9cEH9a6bxf481TxvcRXWt6fpv2uKGO2juLaAwssaDCrhW2kAccgnFAHTOT/wydAM8DxnJ/wCkKVY+DOtWFjLrekeMSp8A6rFHbat5hOIpS3+jyR458xWBbj+BXPO2uRbx3qT+AF8DnTdMGjrcG8CiA+YLjZs83fuzu28Y+77VBqPi+71LwpaeGn0nS7axs5GlhNtAY5A7bQzswbLkhQMtnA6YoAtfErRde8P/ABG1XS/ERR7uJx5ckIxDJBtHktEOgj2bQoHQADtXIV2HiL4g6z4p8O6Xomr2WnSRaTAtrZzrARPDEvRPMzuZfZsgZ4xXIYoASilxRigBKKKKACuk0z/kGRfj/M1zddJpn/IMi/H+ZoAuUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAcfRRRQAqgFwGO1SeTjOK6nSLfwZaarb3Wqa1eXUELh2ghsseZg5wSX4H4VytFa06ig78qfrf/MR6n4/8TeD/G1xZ3UOo39jNbI0eJLQOrgnPZ+D+decWd7LpeqLd2bq5jYgb1+WRTkEMvcMCQR6GqdFbYjFTr1PbSSUu6BKysdhHpngnWR59v4gfw/M3L2d5A0yKf8AYkXqvpuGfrWpp8Xw58LzrqF3qsvim8iO6K1gtzFCG7Fi/wB4f5wa87oq44pRfMqcebvr+V7fhbyFY6HxZ4u1Xxfq323UXCRx5WG3T7kS+3qT3Pf8hXP4oxTsVy1Kk6s3Oo7tj9BuKWlxS4qBDcUuKdijHtTAbikxT8e1GKAGYop2KMUgGYpKfikxRYZ11Zus/wDHkn/XQfyNaVZus/8AHkn/AF0H8jSGYNdp4a8dW/h3Q5dL/wCEX0/UBO26eS5BYy4OVBByMDsPxri6K2o1p0Zc9N2f9dxNXPSF+J2nqcr8PvD6/S3X/Cl1L4s3d74dvdFtfD9hp8V3EYma3yuAeDx06ZFebgEnAGTVq60vUrGCGe9065tYZ8iKSaFkWTHXaSOce1df9pYqzXNv5L/IXKhNP1C70rUrfUbCZobm3cPG69j/AIe1bWr61omt376pdaPPbX0x3XC2twFilfuwDISpPUjJrm6K441Zxi4LYdjR1HV7jUIre22rb2VqCILaPOxM9TzyWPcnk/QAVnUUoFRKTk7yGJS4pcUuKVhCUYqee2uLWYw3UEkEoAYpIpVsEAg4PqCCPY0NbXCWsd08Ei28jFElKkKzDGQD0JGRn6igRBilxTse1GPamAzFGKfj2oxQAykxT8UmKQDSK0dG/wCP1/8Armf5is8itHR/+P1/+uZ/mKQzdrm9T/5Ccv4fyFdJXN6n/wAhOX8P5CgZTopVBZgoxknHJxXoE3wo1e38I6Z4qn17Ql0m8uJLaa5S881LJ0CnbIUU7mIbhY95OOlAHn1Fdz4i+HjaT4LtvGei+JNO8R6FLdfYZZ7NZY3tp9u4JJHKisAQCQehx9M4dj4bln0yDV9Tv7fR9MuJWhhuLlXbz2XG/YiKzMFyMnAGTjOeKAMKiuv8WfD/AFjwrf6PCJ7fWLXXLdLrTLvT97pdoxwAqsoYODwVIyDWj4f+F934i8Rv4UtfEukQ+JvnWPTJWlzJKgJaHzQhj38H+LGRjNAHn9el/CnQPB/iSbX7HXtPvrq/t9Fvr61dLkRwxyRQll3KBuY5GfvAcYIOa4zT/DmpX735KLaW+mjN7c3OVjtsttAbAJLFuAoBY4OBwcevfBvw1pi3PinWNM8V6ffyWvhvUlnsikkM4DW7AOgZcOueDg5GRkc0AeFAUYra0bw9c6tZX+pNMlnpmneX9qu5FZljMjbUUBQSWJDYH+yckVP4l8O22gvp0ljr1lrdnqFt9pintVdCg3shR0dQVYMh45GMEHmmI5+jFW9P0691XU7bTNNtZLq8upFhhgiXc0jscBQPUmu2h+F2ozHxJYx65pj654ctZby90tWkZwkX+uCvt8tmTuAx6HBOKBHn2KXFOx7UY9qYDMUYp+PakxQA2kxT8UmKQxldJpn/ACDIvx/ma53FdFpn/INi/H+ZpDLlFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFAHH0UUUAFFFFABRRRQAoFdJc+BfFdl4KTxle6NNa6JJcJax3M2E8yRlLDapO4japO7GOnNc5XqdgWP7LGuAsSP+EqtD1/6dZqYjy3FdNb+BPFlz4Mv/GSaLMmhWAjM15LhFO9wi7QSC+WYfdBHWubAr1fwGW/4UL8XV3HaYdKOPpecUxHlGKdtpwFOC1VhDNtLipNtLtp2FcixSbam20m2iwXIdtJipStNIpWGR00ipCKaRSsM6us3Wf+PJP+ug/ka0qzdZ/48k/66D+RqCjBq7aaZdXcDXK7IbVJFia4mbaisQSFz3OAeB9apV19lqWkX/w0l8M314unX9nqTajazyRu0c6yRrHJGxQEqw8tGU4xy+SOMgGp4Q8J6pYeN7y21GG3t7qx0i71C3aS5iCOfssjwSxvu2uA2xwykj5c54ribwX1oW0ie6EkUMhfyoblZod5ABZShKkkADIPbHau+0/xXpMs+n2t5fJbw6V4YvNGS5eORvtEswuGXAVSQoa4C8/wpnvivP7G+uNJ1a31Cxkj+0Wsolido1kXcpyDtcEH15FAHX3uiabp/wAK793tlfW7bWLSG4nPWIPBcsYB9Ci7v9oEfwgm7dNryaBLHoGl6BeaXBpkJuJLezsbm6hDQIJpGYKZlw7Nlzjae4wKi/4S+Kb4VarpFxNpA1G71CCZYE0qNG8pYplZtyxBQ+ZFwc5xu5Heh4Q1HSvC+oXGvSarHcv/AGfd20VjHFIJJHngeEByV2BR5m44Y524HXIAMDRNC1LxFqiaXpEMc95IrMkTzJGXwCSF3EZbA4A5PYVcPhHWv7Ck1qNLWezhlSG4MN3E7WzOcJ5ihsoCRjceM8Eg8Vp/C9Ub4qeHlkfy0N0AzYztGDk471DaajaeHtH8SaXa6lBqZ1m2jsRJAkixoi3Ec5c71U5zCqgY6M3TAyxEF74J8Q6fOLa4t7Y3TvAkdtDeQyyzecgeJkRGLOpVh8ygjkc1X/4R7VYtGm1228qe1tJFSeS2nV2tmY/KWAOQCRgN93PGc8V17eKdE0z4qeH/ABLFMNV060sbC0uUhR0fEVlFbzbd6jnKuVPsM4rJstQ03wxbeJ7Kx1WLV4tXsf7PhaOKSMBTPFL5jh1GCBF0GfmI5IHLsI2vF3hvXPE/jm3Wx8q6v7nR9LeOGW5RZrpv7OgJ2Kxy7HBwOrHgZPFZl6bu7+DPhy2LSzsuvahFFHksRmCywqj6noK07/WvD9v8Q/D3i+w1oXcOmxaaZLYQyRzGS0hijIBK7cM0OQ27gMMgEYqXQ/GOl6TZ+FdVuWjur3TPE8+s3NiiMCYnFtgKxG3OYX78fL+FWEcb/wAInrP9m/2iI7c2q3S2Ukn2qICCZlZlWTLfJkI5BOB8p5yDV64+H3ii1l1WCa0thcaQ5S9txeQmSACQRl2UNnYGKjf0wQc4OaXxAlqlw9pp3jQ6vpks4aNXW4UovO1pVdQAwBwdpbqcEiuk1HXdBuvGvxE1KLV4/sutQXAsnMMo8xnuI5ACNuV4Q5zxnFOwjjbzwlrdncWUT28Uwvrd7q3lt50mjeNN3mNvUkDbsfcCcjbzWbf6dLp86RyywTCSMSo8EqyKyn3HQ8EEHBGORXdWGt2dnYeDmsPEqabqGlpdmSb7O8ggdyzIrAoQ6NkKwAbhjwRxXPeLNQ0rVdVgvdM0+1spGt1F4tkjR27z7my8aNyildmVwAG3YAGKLDOaIpuKmK0wilYCMitDRx/pj/8AXM/zFUSKv6R/x+P/ALh/mKljRt1zep/8hOX8P5Cukrm9T/5Ccv4fyFSUU69Rvf8Ak1XRv+xsuv8A0khry6ukm8ceJbjwlH4UlvLdtFicyJaCygCo5GC4ITIfHG7O73oA67RC3/DMPjAc7Rr+nkf9+pq6T4lzX+nfCz4Va74dWH+w5NDFlJJ9mjlCXiSO0wJZTtJZicd9p9DXltr448S2XhWbwtbXlumjTsHltTZQMsjjo7EpksOzE5HrVjw38RfGHhTSLrRtH1RP7Ku23zWF5bRXdu7f3vLmVlB4HIGeBQB3nwW8VXet/H7wFH4v1NrmwsZ5IbKOUKscEjRv5YRQAB+9MZ474rkdV8QeOvBfjS90+a6/szWNMunjaSK0ijkRwT8ysEB56gjqDnvXNar4h1fWr2K6v7sF4f8AUpBGkEcHOcRxxhUTnn5QOa6i/wDi74/1W2hj1PV7e8uIEEcV9Pp9s95Go6YuTH5oPuGz70AdVDZzax+ybrGoWe651C08Wrd6uesnlNblY5H77fMdxz3Y1R+BlndT+JvEs0NvJJHF4a1NXdVJClrZwoJ9T2HfFcX4X8beKfBuqXGo+HdXktJ7pDHchlWWO4Q9VkRwVccnqD1rQt/ib41svENvrum6vHpt5bCQQrY2kNvDHvUq5EKII8kHBO3PTngUxGn8OvFt54N0zWZ9R8LweI/B+qmGy1WzuCUV2+d4irjlHG2Qqcdj3wQfEnwz4R0208P+KPA15dtofiGGaRLK+wZ7KSJ9jxsR95cn5T6Dv1rFsPH/AIusH1Nhq5vE1UKL2K/hju47jbnZuSVWXK5ODjIzxisfUdUv9WmikvpVYQp5cUccaxRxLknaiIAqjJJwAOST1JqrCuWPC+n67qfi3StP8MtMutXFyiWbQy+U6yk/KQ+Rtwec5GMZr1v4baTbWHivx5Y/bLzV9Yh8N6vFdXCRlYVk8lg2GbLyZbuQnPY5rxvTNQv9H1W11XS7qS0vrSVZoJ4zho3U5BFdgfiz8RD4lHiNPEkkOp/PmSCCKJWLqVZmjVAjMQT8xBPvTsK5wZUjqMZoxV6/vr/VL6S+1K8mvLqQ5eady7N+JqtsNOwrkO2k21Y8s0hjPpRYLlcikqcxn0qMrSsMjIrodN/5B0X4/wAzWARW/pv/ACDovx/mahlIt0UUUhhRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFAHH1e0vUW0rUEvo7S0upI+US7hE0YPqUb5W+jAjnpVGigD3D4v+J5vCvxgu5vCWm6folzPaWV1NNBaxsS8lrExCBlIjXnooGSSSTwAnju703xL8J/CPxXbRdOh1838+k6okUAjgvpEQPHM0a4G7aRnsSeRgYqx8ctH8K3vjqO6Xxcmm6sumWAu7O+tZih/0SLa0UkSPkFduQwXBB5INeb674mgv/DWg+DNMd4dF0qSSZp51w1xcSkeZMyrnACqqqoycKT1YgAHpfj3xpceFr/wB4h0HQdCtNR1Hwva3F4f7MhaKbMkqFfLK7UBC8lcE8DOAK5i/0xfDnwa0PxxbQwrrXinUrvbcJGoFlDCQuyJcYQs7E7hyAoAwM5h+I2seFPEOi+ERomuyTXOhaHDpc8U9o8fmujuxZDzx+8P3sdPepfDvi/w7q/wnm+GnjKebT0tbw6ho+rRRGYWsrDDxSoPmMbcnK5IJzg0CN/wJcj4reFfFHhDxVHFeazpulTato+rugFzG8OC0DyAZkRgf4s4wSO2KHh29i0/9mTXrl7KG7kXxNaeUs43Ro/2abDMh4fAz8p4zjIIyDzuha/Y+ArPXn0jVYtX1fVbCTS4p7aORIbaGQjzXzIqMXKjaBtwNxOcgCt3wxrngF/g7qXgHXdWv7HUdQvY9Ujv0tPMtraSNSixuA29gVZ8sF4JGAcc0I6D4U63N8S73Uvhv41jttStr7T7iXTbp7eNJtOuI4y6tG6gEJhTlenA7Zzz/AIDH/FiPi3/1x0r/ANLKxdB1uw8Azanf6Rq0Osaxc2ctjaz2sciQ2yyrsklJlVGL7CwUBcDdknjB1fBmteF9O+FPjbw/qusyW+peIo7RLdUtXdIvJnMh8xh/e4A2g9fwqrCuTWHh7TPDfwh0jxle3TW+pa/fzw2s4tFufs8EGA21WYBXZ2+91ATjGTR4r8ZeGNa8F+Hofsrap4p0y5k8/ULiwS3S6tiMokmx8yMrdCe3fk5teGvFfhLW/hO3w18cXdxpYsbxr7SNYggM6wMww8UkYwxRuTkc5PtzxGr6d4esWjt9K8QPq0rP8862jQwovtu+dj6/KMY754tIVz07x74lfS/D3w917R9F0jTtYv8AQw011BYRAAJPKo2RldiE4yWA3dACBkE8ceIfL8G+AfHlno+mW3iXWrK4jvL1bOIhmgnaMSLEV8sSMMZfbngY28553x3q/hrWPCXg2w0fV3uLrQ9ONjcrJbNGHYytJuQ85A3kc4PHvTvF+reGtQ+GHgvQdL1h7nUNAjukuFe2dElM0/mDy2Ppkg5A6fhTUQuXPiPcR+Ivhb4C8ZXdlaxa5ePfWV9cW8CQi6ELx+W7KgA3BXIJxzXV3ui+ItJ0O08Z/C82viDwS2nQJqOlwokzWziELOLmEgncWDt5mCRnqABXEeIdW8M3fwd8L+GrHWHm1XRri7uJka2dY5BOyYCMe4CDOQOp/HT0TxF4W8DfEOz8ceDPEdxHYKfNl0R4pUnII+a3ZsGN4yeNxfIHOCRyWA8eK0wrVuZvNmklKqm9i21RgDJ6CoWWhoRXIphFTEVGRUNDOmrN1n/jyT/roP5GtKs3Wf8AjyT/AK6D+RrI0MGiiuvtNLW0+GI8W2kMdxdrq5spzLEsq26CEPHlWBX94xk5I/5ZYHU5AOQorvLuOOXwEfHFnp1jFfT61Ja3UUVsphtUEMbxBY2BVRIxmPT/AJZ4GBkVv3+n6HdaBrGoWmk2Ud3e+ErfVJoI4R/ol0NRhiZox/yzDxAvtGABKcALgAA8+8J2VhqfjPRtN1SOaSzu7yG3lWCQRvtdwpwxVgOvpVTVbaKz12/tIQfKguJI1BPO0MQOfoK77TbOKK6+FV2unxW01xdjzJUi2GfbeAKzH+I4wM1T1rSls/Dd/wCKraJJ7mTxFdWMzSRrItuqqroNrAj5y8nJH/LLjvliG3E+n+CPFPhrXtG05pg2nQ33kXkxcGVgwbJQKcccAYrN1jTNIj8D6BrenW1xb3F7dXkFwss4kU+UISpX5RtH708HJ960PiPNPdXfhu5ntoreSTQrUlIoREn8fIUAAZxnAAHpU0t5c6Z8J/Ct1Ba27sdU1HbJc2yTrwlrxtkBU/lnj600I4QCngV63fw6HFeeL5bDRdOUjw7Yap5JgDiyu3ksjIsec7QDLINnTDFSCBiswm00/wALaL46l0e1vptR1O5S6SOCFbeMxiIrD5RjZE3BmbgDIPH3atEnnYWulGlaY3w2OspFOuox6mtq7tKDG0bRMwwu0YOV6kn8K67wVZ2mq+MvD5/4Reys9I1fxA1vm5BuPNiZowbVNwOPLWT74AOXBJBAqLwnYadf+BBZ6rfrp8cmuxKkssYaPzfs8uwSE/dQttDNg4BJxVCPNdtLtra8QjUR4hvYNW0+DTr2CVopbWC2SBYmBwV2oAOPX9TWXt9qtIRDtppWrG2mlaLAVytMK1YIqNlqWhlcirulD/TH/wBw/wAxVZhVvS/+Ptv9w/zFZspGxXN6n/yE5fw/kK6Sub1P/kJy/h/IVmWU6KK6lPDljD4RsNW1TUBYyX87+WHjZm8pABlVHXLN1JA+XrzWtOlKpfl6aiucwhQSKZFLJkbgpwSPY4OPyrpvFltptpa6BHYaelnJNp63M+HLlmdmxkn/AGQp9Oara34bOmLpdxZX6alZaoha2mRChJDbWUqehB4rqde0Kz1b4h/2XdasNPQtFptmBCZSxjVYskZG1d4Iznrnjg12U8PNQnC2t4rp113+S69RXPOBSitBNJuH1W5sA6D7KX86Yk7I1U4LE+n6nIAySBWtbeG7PUtE1C+0bVnubnTo/OntZrfymMQ4LoQzbgO+cGuWFCctl/S/MLnNgU4Cukj8Ked4dGqQapBLKtytvLCAdsWUZyxfocBTnGfqaZqWgWlp4ds9b0/Vft0E072zqYDEUkUA8ZJyMEc8fStPq1RLma0tfdbCuYIFPC1uaToMd3fWNrf3Uto18VEKxQec5DHAYruXCn6574xg1U1KxTTtXu7CK6ju0t5WjE0f3ZMHGRQ6MlHna0JuUgtOC08CnhalIRGEyauW1m87hI1yevoAO5J7D3qNEyRWm6mPQ5ivBeWNCR3XDHH0yAfwFbQgnqwIxZWg4e/tlI6jcT+oBFBs7L/oI23/AI9/hWaVp/mYH+qj/wC+aHNfygW2s7M8LqFsT9WH8xVK7spICA6jDDKlSCGHqCODULDNaNoDJotwj8iKZCntuDbv/QV/KkrT0tYDEdcGtzTv+QfF+P8AM1kzLhjWtp//AB4R/j/M1yyVjRFqiiisygooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigDj6mtbc3d3HbrLFCXON8zhEX6k9KhooA9r+MGi6fr/i6LxfYeK9HGgXlrbWcN5I0v7yWC3iilAjWMyMARncFK8jnPFec+LfBt/4Qm0/7TqOm6la6lbi6tbvTrnzo5UJx3AZSDwQyg10/wAYrYaXrHhbw/GNkOmeG7BAg4AeSPz5Dj1Lysa83hgmuJRFBE8sh6KilifwFADBThQysjFGUqwOCCMEUuCMZHXpTELTwKaAeCRwalRHZlVVJLfdAHX6VaJHKKlUUPDLBKYpo2ikXqrggj8DUsMMs0ixQxtJI3RUBJP4CtEiGdRq/gHxDoPg/T/FGppbR2OoXD20KJcLJIHUZbcqk7MdMEhh3Fc0BXpuoI6fszaJHIrKy+J7sFWGCP8ARoeK82Aq4gxAtO208CnYrSwEW2kK1NimkUWAgIqJhirBFRsKhoCuwqJhVhhULCs2gOhrN1n/AI8k/wCug/ka0qzdZ/48k/66D+RrnNjBrR0zXNZ0VpzpGqXVj9oTy5hBKyCVc5wwHDDPODWdXTaH4d03UvC2q63qGsPYLYXNtb7RbmUN5okO7g548o8e4oAjkPinR9Kh1tr+aO013zI96XQk+0+WVLCRQxPBZThxnoRWZZ61rGn6kdTsdVu7W+KlDcRTMkhUjBG4HOCOMeldg9rpVx8MfCq6rqr2Ft/aeor5kVuZn5W1527l+Ud+c+gNZl34G1HTdU1u21CVRbaNqB02e4gAcSS5f/VhiuRiNm5IwMZ5IFAGYviTxIz2wXX9R3QTm4hP2tx5UpxmRTn5WOB83XitK+vPGXhTVbu2udYvLW71KCG4uWhvfMFykiCWNmZGIfKuGBySM+tZfiDSY9D8QXOlxalbalFDtKXVswZJFZQw6dCA2COxBHau61vQtO17xl4f0q41safd3+j6VBbloC8QkazhVRKwIKAnHIVsZyRTJOAutV1TUILeC/1G6u4bVSsCTTM6xAsWIUE8ZJJ47k1bg8Qa7Bpv9mRaveLY5BFt5zGNTzghc4B5PI55NXNT8KzaPpmm3l7fRI93dXNpNFsbNq8JQOGOOfvj7uelbcXhrUNG1jx3ocGtWqvo8E9vc5gLG8jjuEUhMqdmWCtnIOBjuatCMl4/FHh7TrfURqFxZ2+vROwe2vM/aUV8MJAjf3x91ucjOKsaK/iuz8NarqOjalcWulxNEt6sN2E3MxIQmPdluc4bHHPIrXvNLu9Y8HeBdPslDSvDfMSxwqIszO7k9gqqzH2Bp2j2+mr8MPF0trqEktxus1eGS32ceacMrBjkducHkdecaIk5y08Q+ILO2Fvaa5f28IuBdiOO5dVE3H7zAP3uB83XgelEuua3c20ltcaxfTQSzfaHje4dleX++QTgt79azlFSAVokIt6hqeqavci61bUbrUJwoXzbqZpWwOAMsScVU21IBS4q7ARFaaRU+KYRSsBXZajIqwwqJhUtAV2FWtNH+lt/uH+YqBhVjTv+Ppv9w/zFYy2GtzVrm9T/AOQnL+H8hXSVzep/8hOX8P5CsTUp12Pi5Lk23hbSVWWaSPTI5NuCzM8rM+PfgqK5O3ge5uobaIZeVwij3JwK7Hx14h1U+KtV0i21W7TTbaT7IlsszCMLGoQjaDjkqa7KXKqM3LrZfm/0E9y1pBi1Hxf4P8OI6vBpTAzODlWfeZpee4GNuf8AZJ6VFoF//bnxc/tqRCYo5pr4L/dSNWdR/wCOj8a4y0vLqwuPtFncPBNtZN6HBwwIIz7gkU/T9QvtLvFvdOupbW5QELJE21gCMH9K0ji1eHMtpJv0SSS+VmJo6vSrC5n8D+LZWjb7ePss7oR85hLszHHXGdjH2ANUPDV2dLstb1CQ7Y5bCSyT/po8uBtH0Xcx+nuKybLWNV0/UW1Gy1CeG7fO+VXO589d3rn3pl3f3moSiS8uGlYdAeAv0A4H4UvbxXLKN7xTX4t3/EVjrLmYad8JdNs0GJdWvZrhj/0zTamPxYfoaNRtnTwV4ZtNjCJhPfTsBwoeURgk/RB+dcrLeXVzBbwTzvJFbIUiRjxGpJJA/Ek1Zl1TUbnT7fT7i+mktLbPlQs5KJn0H4mtPrEXdNfZSXys397TJOu8ey6jZeNb+zgH2e3dUWDyYwpkh2AKNwGWXAxjJHFccUZWKspVgcEEYIrTXxLr/wDZ8dh/a919mjXYieYflX0B6ge1ZyijEVI1ajnG+uuvTy/qxIoFSAUAVIBWKQx0a81pTr/xI3/67x/+gvVGMfMK0px/xI3/AOu8f/oL10QWjAxCtNIqcioyKwaAgZa0bAf8Si9/66xfykqiwrQsB/xKb3/rrF/KSqpr3vv/ACEZE4+Y1p2H/HjH+P8AM1nTj5jWjY/8eUf4/wAzXLUNIlmiiisSwooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigDj6ntLy6sLyO8sriS3uIjlJY22sp9jUFTWq2r3Ua3s0sNuT87wxiR1HspZQfzFAHuXxv8eeLbbxl/Z0WsyC11HQLEXMbRo3m+Zapv5K5BO48jHWsL4qwXfw68TaX4R8N3lxpttZ6XazyzWsjRNeTyIJHmdlwW+Y4XJwoUAY5zk/FLxR4T8Za5baxoMmrQyQ2FtYmC9tY1DeTGI9+9ZTjIUHG3r3q5rvjTwx8QPCWhw+LGvtM8UaHarp8epWsC3EV/bL9xZVLqyOuT8w3Z5yOmADodXv28cfs/wAPxA1RYZfFvhnVo9Omv5Yldr+2kTdH5wYESOrcZYHIHOc1lfG+9mufFXhLUpFi8+bwvpdw4WJQhdotx+TG3GSeMY9q5HUfFMMXgSLwPoXn/wBmG9Oo3dxcKEkuptmxBtBIREXOBkkliSegHUa74s+H3jDw94cuNfh16z1/RdLh0qWKxjha3vY4QRG3mO26JtvB+Rx0wKYi58U9Uubjw/8AC3VZEtjcf2AGIFtGIyVuZQMx7dhHA4xg1s+OfGniCD4afDDXLO6Sx1m6027ifUbSJYJ1jju3RERkA8sY/uYJ71ynjHxp4N8UeCvCthBompWWr6LZyWJCTr9mSPzmdCNwZ5Gw3PKcn0FReLvE3hXWPh94P8P6RLqv2zw9BPAz3VrGkdx5sxlJBWViuCxGMHPHSqRLOh8cavfeK/gV4K8R69O19rUGoXunNfzHdNNCqxugd+rbS5wT6n1qr8Sba6+HfiiDwXoV1NYLYWVs91PbuY3vLiSJZXdmHJAL7VXooXjksTm6l4l8KXPwc0jwfay6t/aWn3098ZZLWMQyGVVUpkSkjGwc4OeeBW74i8YeBfiJo2k6h4rl1fRvFenWiWVxc2NpHdQ6jGgwjkNLGUkxwTkj+Q0RJe8VeI9Z8Tfs2+GbrXL1766tteubYTy8yOiwRld7dWI3YyecADtXkaivRpfGXgi5+Ecfg6TRNVjubLVXvrSSK4QCVXiVGMrEHDZXOFUDGBnOSfOVNaxBkgp2KaKdmtUIMUhpc000MCNqjYVI1RsahgQt1qJqlbrUTVkwN+s3Wf8AjyT/AK6D+RrSrN1n/jyT/roP5GuY2MGuj0TW9NtPC+t6DqltcvHqD288U1u6gxyQ78AhhypEjd8ggHnpXOUUAdFe61p134Q0XQlt7mN9Puri4klLKwdZhGMAYGCvlDnvntiul1Px5omvS+KbPU9KvE03W9SGr27QyqZrG4+cEcgCRCrkEfKeFIPBB84pRQBNObc3Dm1WRYc/KJGDN+JAArs9S8VaHd6zomvWum3cN7pVvawG2llWSK4NuiojlgFK5CLuUA98MM8cOKfVEnXz+KLHVvDMVjrtldXGoW9/c3yXEMyosxnEe9XBUkYaPII67iOODWne+M9IvfFnjDXE0q7gXxFDOgiNwr+TJLKsjNnaMqCuAvXn73FcAKkWqRJ6BpHji00hfCxi0yS5OjxXVvdRyyAJdw3G9ZVBAyh2SMoPPr7VWh1zw3YaPr+kWOnajNb6mkflSz3CI8TJIGAICkEYyD0J4+7zXHKalWtUiSZalUVEpqRTWqAkApaQGlqwAimNTyaYaGBG1RMKkao2NZsCFqsad/x9N/uH+Yqu1WNO/wCPpv8AcP8AMVjPYa3NSub1P/kJy/h/IV0lc3qf/ITl/D+QrA1G2F/c6ZfR3tmyJcREMjtGr7SOQQGBGR60uoajeapeveX83nXEhJZ9oUsepJwBzVSiq55cvLfTsAU6m06pExRTxTBTxVITHipVqIVKtaIhkwqZahWpVNaoRKoqUColNSqa0QE0XWtKcf8AEkf/AK7J/wCgvWbEea0pz/xJH/67p/6C9dENmBkmmNTyalWyuZIRKiAgglQXAZgOuFJyfwHY1jZvYCk1aFj/AMgm9/66xfykrPatCxP/ABKb3/rrF/KSin8X3/kIyZ/vGtGy/wCPKP8AH+ZrOnPzGtGy/wCPKP8AH+ZrkqGkSxRRRWJYUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQBx9FFKMZ5JH0FACUU7Cf3m/L/AOvRhP7zfl/9egApwpAE/vN+X/16cNn95vy/+vTEKOtSLTBs/vN+X/16eNn94/l/9eqRJKpqVTUK7P7x/L/69SqV/vH8q1TJaJlNSqagUqO5/KpAV9T+VaJiJgafmoQV9T+VOyvqfyqrgSZppNN3L6n8qaSvqfyouAE1GxpxK+p/Ko2K+p/KpbAjY1Exp7EdjUTGs2wR0dZus/8AHkn/AF0H8jWlWbrP/Hkn/XQfyNc5sYNFFOAXHJIPsKAG0opcJ/eb8v8A69GE/vN+X/16AAU4UYT+835f/Xpw2f3m/L/69MkVTUimmDZ/eb8v/r08bP7x/L/69WhEympVNQqU/vH8qkXb6n8q0TIJ1NSA1CpX1P5VICvqfyrRMCYNS5qIFfU/lS7l9T+VXcB5NNJpCV9T+VNJX1P5UrgIxqJjTiV9T+VRkr/eP5VDYDGNWNO/4+m/3D/MVUY1a00/6W3+4f5ispbFLc1q5vU/+QnL+H8hXSVzep/8hOX8P5CsTQp0UU7Cf3m/L/69ADaUUuE/vN+X/wBelAT+835f/XoAB0p1INn95vy/+vTxs/vN+X/16okcKkU1GNn95vy/+vUi7P7x/L/69WiWTKalU1CpT+8fyqQFfU/lWiZJOpqQGoAV9T+VSAr6n8q0TAsI2CK0jum0eZIxudHSQqP7oDAn8Mj/ACKxwwHc/lVmC6aFw8cjIy8gjgitoTS3AhJq1HfxRi3keBmnth+7YPheCWGRjnBPYjNWP7Tzy0Nsx7lreMk/jikOpr/z72v/AICx/wDxNUuVap/gBjMa0LcNDo0rSDb9okUoD3ChgT9Mtj8D6VK2pjtBaj/t1j/wrPu7t53LySM7Hu1Z3jDVMCnM2WNadj/x5R/j/M1ju2TWxYf8eMf4/wAzXHNlxLNFFFZFhRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFAHH1reH9Nh1bV/sk5k2eVJJiPO4lVJA4Vj27KayaKuDUZJtXA6W98OwWtpeXCSzTJbyvCpGMO6zBAuRnkoS2OfypNS8OGCTVEtLW83WTxARuN7bGVizHCjgbR271zdFaupTe0Px9fL+rCN3WdHg02w0+4iaUNcxoxWXHzboo3LLwPly5Xv93r1Ajg0Zp9NsL0eYkM9y0E0xXMcIBQAk9vvHqe1Y1KKlzg5N8ugWOx/wCEWtmuJ41F0rrGrC3cgSQ58z5n4+7+7U9B/rF5HU8mDTAadVTnGVuWNibEoNSA1ADTwahMRYVqeGquGp4arTFYsBqXdUIal31VxE26mlqj3Uhai4Dy1RlqaWppapbGDNUZNBNMJqGxnU1m6z/x5J/10H8jWlWbrP8Ax5J/10H8jWRoYNdNYeH7O68LjVpp5Y38/wAsnPyBd8a91xnDk/ezx90jJHM0VpTlGLfMrgdQ3huKG4ureSC8lkgsnuWRMKY2EjKAw2ngqAe3WooPDpbVbSF7e7ktrizNyhjXBlcW5lKIcEH5hjoa5yitfaU9Pc/H/gCL97Zx2utz2CTebHFMYg/qAcfnW5b+F1Os6hYXa3UQt5NiErtIQsR5zZHKLjJxjr1FcpTqmE4J3cbiaN3UtHjstGsr6MyN5wXMjEbHLIGO0Y/hJKnk8g9OlZANRg0vSlKSbvFWETA1IGqAGng0JiLAanhqrhqeGq0xFgNS7qgDUu+ncRLuppambqaWouA8tUbNTS1MJqWx2FJq3pZzdt/uH+YqgTV3Sj/pj/7h/mKzZSNqub1P/kJy/h/IV0lc3qf/ACE5fw/kKzLK0SCSeOMnAZgCfxrs7vwdZxa21lFPcbECO+fvInmujMcqDgBQckAc9xgniaK3p1IRTUo3EdHb6BHcWulMtvdpJexTvu6q7IrFQg29yB3PWo49CUeGLnUbhLiC5hlkjIcYRSvlYQgjIY+Yx6/w9OpGBRT9pC3w/wBWXl/VwNPTtMk1G2v3gjllmtolkWOJdxbLqp4HsSa2IPDlrLa2MxknzOA3GMXB8t32R8dQVCHr8zDjseVFKDRCpCO8biNDU7QafqtxaAMBG2AGOSOM4Pv+A+gqsDUQpwOKhtNtoROpqRWquDTw1NMViyGp4aqwanhqtMkn3Uu6od9G6ncCbeaaXNRbqaWouA8ufWo2amlqYTUNjsBNben/APHhH+P8zWCTW9p3/IPi/H+ZrORaLVFFFQUFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAU/wCzLH/nh/48f8aP7Msf+eH/AI8f8auUUAU/7Msf+eH/AI8f8aP7Msf+eH/jx/xq5RQBT/syx/54f+PH/Gj+zLH/AJ4f+PH/ABq5RQBU/syy/wCeH/jx/wAaP7Nsv+eP/jx/xq3RQBU/s6z/AOeP/jx/xpf7Ps/+eP8A48f8atUUXArfYLT/AJ5f+PH/ABo+w2v/ADy/8eP+NWaKd2Fiv9itf+eX/jxo+xW3/PP/AMeNWKKLsViv9itv+ef/AI8aPsVr/wA8v/HjViii7CxW+w2v/PL/AMeP+NH2C0/55f8Ajx/xqzRRdhYq/wBn2n/PH/x4/wCNJ/Z1n/zx/wDHj/jVuilcdgqOaCK4QJMm5Qc4yRzUlFAFP+zLH/nh/wCPH/Gj+zLH/nh/48f8auUUAU/7Msf+eH/jx/xo/syx/wCeH/jx/wAauUUAU/7Msf8Anh/48f8AGl/syy/54f8Ajx/xq3RQBU/s2y/54/8Ajx/xo/s6y/54/wDjx/xq3RQBV/s6z/54/wDjx/xo/s+0/wCeP/jx/wAatUU7gVvsFp/zy/8AHj/jS/YbX/nl/wCPGrFFF2KxX+xW3/PL/wAeNH2K2/55/wDjxqxRRdhZFf7Fa/8APL/x40fYbX/nl/48asUUXYWK32G1/wCeX/jx/wAaPsFp/wA8v/Hj/jVmii7CxV/s+z/54/8Ajx/xp8NpbwOXij2sRjOSanopDCq0tjazSmSSLc56ncR/WrNFAFP+zLH/AJ4f+PH/ABo/syx/54f+PH/GrlFAFP8Asyx/54f+PH/Gj+zLH/nh/wCPH/GrlFAFP+zLH/nh/wCPH/Gl/syy/wCeH/jx/wAat0UAVP7Nsv8Anj/48f8AGj+zrP8A54/+PH/GrdFAFX+z7P8A54/+PH/Gl+wWn/PL/wAeP+NWaKdwK32G1/55f+PH/Gl+w2v/ADy/8eNWKKLsViv9itv+ef8A48aPsVt/zz/8eNWKKLsLIr/YrX/nl/48aPsNr/zy/wDHjViii7CxW+wWn/PL/wAeP+NJ/Z9p/wA8f/Hj/jVqii7HYq/2dZ/88f8Ax4/41PHGkMYjjXao6DNPopAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRWP/bf/AE6/+P8A/wBaj+2/+nX/AMf/APrUAbFFY/8Abf8A06/+P/8A1qP7b/6dv/H/AP61AGxRWR/bX/Tt/wCP/wD1qP7a/wCnb/x//wCtQBr0Vkf21/07f+P/AP1qP7a/6dv/AB//AOtTsBr0Vk/2z/07f+P/AP1qX+2P+nf/AMf/APrUgNWissavn/l3/wDH/wD61L/a3/Tv/wCP/wD1qdgNOisz+1f+mH/j/wD9al/tX/ph/wCP/wD1qLMDSorN/tT/AKYf+Pf/AFqX+1P+mH/j3/1qfKwNGis/+0v+mP8A49/9aj+0v+mH/j3/ANajlYGhRVAajn/lj/49/wDWp32//pl/49/9ajlYF2iqf27/AKZf+Pf/AFqPt3/TL/x7/wCtRyMC5RVMXuf+WX/j1OF4f+eX/j1PkkBaoqt9qP8Azz/Wl+1f9M/1o5JAWKKr/af9j9aX7R/sfrRySAnoqD7R/sfrS+f/ALH60ckgJqKh8/8A2P1o8/8A2P1o9nLsK5NRUPn/AOx+tHn/AOx+tHs5dguTUVD5/wDsfrR5/wDsfrT9nLsFyaiofP8A9j9aT7R/sfrR7OXYLk9FV/tP+x+tH2n/AGP1o9nLsFyxRVf7T/sfrR9p/wBj9aPZy7BcsUVX+1f9M/1ppu8f8s/1pckh3LVFVPtv/TP9aT7b/wBMv/HqOSQFyiqf27/pl/49R9u/6Zf+PUuRgXKKpfb/APpl/wCPf/WpP7QP/PH/AMe/+tRysC9RVA6jj/lj/wCPf/WpP7S/6Y/+Pf8A1qOVgaFFZ/8Aaf8A0w/8e/8ArUn9qf8ATD/x7/61HIwNGis7+1P+mH/j3/1qP7U/6Yf+Pf8A1qVmBo0UUUgCiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigDj6KKKYBSikp1MAooooAMnpQBmilHWmA6nUlKOtIBwGKUUUVQB1NOpO1KKaQhacBQB3pasYU4CgCngUAAFOAoApadgClA4pQDTgMjFUIQCnhaUKKeBimIbil2inUoFNIBuKcBS4pcU7CG4pcU7FLinYBmKMU/GeKNpoAZg0YqQL60u0UwIsUmKn20m2gRFik21Lto2807BchxSYqYrTSpFFguRYNFSYNIRRYCOkIp5HNNIIqbDIiuKTFSkZphGOKhoYwjvTaeaaRSGNpDTunWg9KkZGaaaeaQjjFIBhppp1JTATvSd6KO9QwOjooorEAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA4+iiimAtLSClpgFFFB60AFOH0ptPFDAUU4UgpwoQDhQKSlAqhC0tIKcB3q0hjqUUCnAUAKop4FIBTgKaAXFKBQBmpNvFWIAtOCilApwFAgxS4pQKcBVJAIBSgU7HpSgUxCAUu2lAp2KYDcClx7U4LT9tMCPbS7akC0oQU7E3I9ppdlTbaMVVguRbaNual20bKdhXIdg9KaVqxtpNtOwrlfbSbasFaYUOeKVhXINuKaVFTlaaVosO5XK00g1OV70xlz2pWHchxxTSM1IRim4qWh3IitNIqUjHNMIrNosjxSU49aSpGMNIaeaaRUjIzTT1p7U00AMNFKaSpYHR0UUVgAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAcfRRRVAKKngNp832oTH+75RA/PIqAVpafZWVxYX9zeXhtzbqvlgDO9iGwMd+QB+NVBNuyAjzpI/gvf8AvpP8KZIdN8tvKW7D4+Xcy4z74Fb83hrT0uHjj1MyKtv5pYbSFbJBJPoMc9+RSf8ACM2ZuIoxfsu6FZmDbcgZXc3X7uGJ/wCAmur2FTsvwJujmB1pw61uLpFhHNbrPNcbJbVp96FAGYR78LntnK89x+ApaVa2t5czLd3BghihaXdnBJGMDofX0rF0pJpDuUwKdWzDoyz2dnLEZ/NuIZ5ApAIZk+6q9+abd6XZ2/h601BL4veSttltiuPKGXGc9/uj9faq9jJK/wA/6+8LmT1NKKbThWSAUDNPHFNBAp1WMcBT1FMBqQEUgHCnCmg08GrQD1FPApoNOBpkjgKcBSCnA0wHKKdSA04HmqAUClxRkUoNMQoFPCUgNPBBpibDbTgtKKcKpIm40Cnbc0oNPBq7E3GbSadsNPFPGKaQrkQSl2VLnFJmqsIj2Z7U3b7VNSHmqsFyEr7U0qKlwAOtNNHKFyLZTGSps00mpaArFSKYVqw1RGpsFyBlqIirBxUTe1Qy0yIimMKkNMPSoZSI2B/CmU9j2phNZsoTFNNKTSVDKGsKYelOJpp6UDEptLSUmB0dFFFc4BRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQBx9FFFAC0tIKciPJIscal3chVUdST0FMBuB6U4AY6V2Xifw1YWfhbTNZ0iOYC3lfStU3kkfa1y6yLnojqSAPWJq5G3t57qXyreJpH2liB2Uckk9gB1JoAjxyTgU7g1sXXhjXrKwl1C401xZwxxTPcI6PGEkJEbBlJBBII47g1HJ4d1mG7jtbixa3kkgjuQZnVFEUmNjlidqg5GMkdRTAzBj0pwI9K2T4S19dIuNVayRbW2uJbWVjPGCska7nGN2TgEdOueM1Anh7WpLO5uo7BnS1iFxOgZTJFEcYkaPO8LyPmxjketAGeDmlrcXwX4rIGNFmLNa/bUj3pvlhwSXRc5cAAk7QSMHOMVVu/D+tWKWL3Fg+y/3C2aNllEpUgMoKE/MMjKnkZGRTuBnCnA1sQ+EvEdwIGttJluFuLeW6ieF1kWSOPPmFSCQSuDkdRjpWfeade6ffCxuogLghGCRusu4MAVwUJByCOAapMCEGlDAHrya0bjw5rlqbcXGmTIbiaS3RRgnzY8b4yAcqy7gSDggGug0W1utP8ADPjK1u0gKyaRBcxsrRygg3kAVldc44LDg+oNO4HJBqeDV2Xw9rEFyttPapHI0azHdPHtRGwFZ23YQEsv3iOoqlcQz2d5NaXKbJ4HMci5B2sDgjI4P4VSYDg1PD1reE7fSZ9aW68QwXE2i2xX7UtvkOQ52jGO4yX9whFVde0i68OeI9Q0K9IaeymMRdekg6q49mUhh7EU7iK4bjrTgaqh6d5lVcLFoNTg1VRJ704Se9O4i0GpQ2arCQU4SdqpMRaDU4NVUSU4SVaJZbDmnhqqCSnh/Q1SIZbBpQarCSnBzVoktBqXfx1quHpwbPeqQifdS7qgDUoaruBNmkLVHvNJupiHk0hNM3UhNJsYpNNpCaazehqWAjGmNQT61GW5qGwAnrULc05mqM1DYxppjGlJqNmrNstCNjvUZPNKT61GW5rJstCk80wmkJxTSai5YpNJyaM0Zpcww/CkPWkJpM1NwOlooorMAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA4+iiigArb8Otp0N9Ne3+oizltoXktB5LSeZPj93nb90A/Nn2HFYlLQB2PhTXbTy9Z0TxRqs66RqlmyGRledorhPnglVfZxg9Pkd6r+EdS0eyOvaVrUzwWusae1kt9FGZDbOJY5Ucr1KExhWA5w2cHGDy3aloA67R7jQ7PS/Emg3WtIF1G3h8i9jt5Gi8yOYPtIwHwVzzt647c1ur4q0i0u7K60vVopAmhwadc2WqacZLa72N88UgGTg4V1ZeQQOQea80ooA7XU9R8MX3hG/wBN0yZ9MWHWpr+ztJ0eXfA8aqqBxn5lKD72OD1JBrUvPF2jR/Ei98eabKzDULe4MmmPGwaKaa3aJ4icbTEGckEHJUAYBrzajOKdwPR9P8Q6BbeJvCV7JqjLBpuiSWVy4gkJSUrOMAY+YZlXke/4r4Q8T+H9D0bQ7bUrqZzDd6ityLeEl7eK5tUgWaMnAZlKltuR0HOTxyUGmWb+Cb7W5ZZxdw30FrEgC+W4dJGYk9cjYPb5qxt1AHc6LqtlpniuBtR8VvqOn29pexRTLDMUjaa3eNdqMARlmUtx271yFn5EWoW4mnkjgSVd81uPnVdwyyA45A5Gcc0jWbrpcWoedbmOSZoRGJlMoKgHJTqFO7hjwSCO1aP9mWa+BxrZmnF4+o/ZEjwvllBHvY+uQWQenzUwOz/t/wAOWEFjb6L4muLS407Xbi+t737FJIWjeJFSR95+Y5jw67eQxwCOpB4v0G0u9a1PT7XT9Ov7jTIYxBBaM9ncXaXccrMsbAhEKRjKkAbicAA8eZ5pc0Aeix634f0rxPqGr+G9Tt4rXUbUNNpeo2Uk9uzOytLayZBLIGBKSD5vlXlTzXLa2dBmuri+0OR7eCe7l8rTnVi1tCMFD5h+9nLDHUbeetYdLTuB0U91aWXhywt9J1iRrqV3mvY40eIq3RF3dGAXJ+rH61oeItX03XPDGgXkl+8niKzhNjeI0TYmhQ/uJC54LhSUI9ETk81xuaMn1ouBY307zDVYE0bj61XMBaEnFL5tVdxpdxpqQFrzPenCT3qnuNODGnzksurJ+NPElUwT604MelWpkMuh6kEnvVJWNSBiRWikQy4JaeJPeqisaeKtSJLYcU8PVQZ9alUmq5hWLG/mnB/WoBSjNXzDLG4UbhmoaXmncCUsMU0uKZzSGi4Di2aYWoNNNS2AE1ExNObNRVDYWEJ9aYTzTjUZFZtgIxqFjUjZqNhUNjRGTmmHFO70h4rNs0GE03NOamGoKQZyaTNHeipKENGaSigZ1FFFFSAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAcfRRRQAV1/gG1hvtQ1mzl0iDU2Oj3k0UckRdlkjiLqyY5BBXPHbIrkK6fwXqtno+qajdXl/JYmXTLq2gljRmYSyRlU+7yBk8nt70Adl4b0rSPGHh3T1v9MtU1+JtQFpBZxLbtqSRWvmRoyqAGYS8A4y2SvOKztBnsdY1FrOXwdbJJbaDqHmSSw/NO8cUkkcu1VUK6kKuQOQvPOa8/lu7qS8+1SXc0lwrBhOzsXyDwQTzUz6tq0t295Jql49067Wma4cuw9C2ckUAdxocNlr2iXs0tvZ6XrVyZ/s8kunJ9gvUSBd0AIH7iVcbwwGCX5K8GtK30bRtP+JGmeHbuwt5vCeq2EEn22SJd/lvbBnullxlWSTeSAcDYVI6ivMFvLxLaS2S7nWCVt0kQkIVz6kZwTR9tvPsQsvtk/2UEkQeY2wE9flzigD1DQ4rR9V+GVq3hvTZItdT7NehrIMbpDeyRZyclW2Y+ZcNwOeK4bQNBk1fWr21SGSZbC2uLt4UBLyLEpO0Y55OM+gye1ZQ1DUFMJW/uQbfiHErfuv93n5fwpIL6+tb0X1te3EF2CSJ45WWQE8E7gc85NAHrMehz6n4E0ezv7BEktrbUtZa2s7NYmlKeXFHG20DeV2SOc5YKGBrAu1efwpaeL7Lw9bJdQ38emGFbNWQLHCHDyx7dpeUsedoyIyB3NcPFqWowywSw6hdRSW7M0LJMwMRP3ipB+UnvjrTk1PVENyY9Su0N3xcFZ2Hnf7/AD8340Ad9JoDat4Z0zUI9Bijlh0+81aWOztivnKboQxx8ckKwJ65Ckjjita80Wa+8E6Wt/YL5uk6Nc6w0FlaJH5kkl2sADKoAcxogZjyRtwcgGvLINS1K1aJrbUrqBoUaOMxTMpjVvvKuDwDk5A60Q6jqNtLBLbahdQyW6lYXjmZTEDnIUg/KDk5x60wO6SS01XRdX1D+wrXSNVW3D28c1ipt723RFhkVPlAS4DkSblA3MSODgHz+e3ntLmS1uoJIJ4WKSRSqVdGHBBB5BHoala9vpIvKkvbh495l2NKxG89Wxnr79ailkmuJ5J55XmmkYs8kjFmcnqSTyTTAZRRg0ooAKKMUYoAKOKMUuDQAnU0vegA4NABoEKOtPUZpoBqRVNUSxwpRQKeqk1aRDHKOPrUgHFIFOOlPVTWhA5RUqimqhx0qQKccVaQhQMnFSgU1VIqQKa0SGAFPAzShG9KkVOKtIBoSnbKfg0YNXYY3bTSlS4NJg+lFgICpFMYVYK5qNkOelS0IgIqNhVgo3pUbLUNAQGomFTnjNRN1rNiIuKYRUhph6VmxkDDBpDzUjio6zZSGHpUZqQ9KjqGWhD0opaQVJYmM0EUvSikB01FFFIYUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAcfRRRQAUtJS4oAKWiigAooooAKXFIOope+KADGBzTvak4HHWlAzQAU4CgDFLTAXgdaOKSimAuBRxRQBQAoApcCkopgOAFGBRS0AKMUuBSAU4e1BLFAGKeoUmm9RT1HNWiWPCrUqqO1RD71TLWiIY4AVKqrUY6ipRVmbJBjGKkVRUQ9alU1ogJQoqVVFRqakHtWiKHhBUiqKQDjrSgmtUUPCil2LSA5p4qhBtWmlRmnUh56UARlR6U0oMZp7GmEnGKhjIyoJ4pjRin9OlNJrNkFOWIiqzCtJxkVWlg3DI4NZMGUiKjapWBU4I5qE1kwGN0qL1qVulRetQy0NNRnrTz3phrMoTvSDvS96QVJYlFHeikM6eiiikMKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKAOPpaDn0oH0oAKWiug8N6Vb6nHetNY3F60JhCxwSbCoZyGYnB6D149aAOforr18H20zXQttWaVILc3HmCIbDw7KM7s8iM84xkj8Vn8G2lrALibW1aLY7/uogzYEbSjjd3jEZ+r47UAcfRXWWXhzTnutU0+5u5PPhuoraCdVG0K24lyu7k4Xp05p0XhK0ezhvH1SVIJI1l3GAZcMARs+f5sZw3TB45oA5HvS45rorjw/bW+pSW51JmgjtJLkyCIbiUdkK43Y5KnBz0IrTk8BhbqaBNWD+VAZd4hwu4bsd+UO04YZ6847gHHxRK6uzSBAo6Hqfalyg6N+ldMPC6XFxrQs5ZjHYy+XGiIJGIIYhnORhflxnnkirs/w9eAOW1CXARScW4IjJ83Jc7sBR5X3hn7wqrMLHF5TGd1GV/vV17+CIpdRKW19NHZbwnmzRAlctEBnBwciUsPUL+Udt4Mt7qLT5YtWcregsoFsScYJAyDjIxhueCfxqQOV+X+/wDpQCn97H4VuaZ4bju7a5uLi9eJbed4n8tAwULtzubdhS2cL1BIPNXbbQtEvNU1hRJdRW1ndmGNVw2I9kp3MSeuY19jnHfg1A5f5Acb8/hRmMHG/P4Vv6j4XisNBm1VNUEwRlKR+URlSEIDEEhWw+cex5rTj8F2sMwF3eSOhUHDp5RP+rO5Dk7l/eYz6qaLsDjiY8ffH5UoKDq4/KuhvfC1vYaPeXT3s000UIkjVYgA+HQFxySYyH4b2PHFWZ/BqOsT2VzLulhjdYZIwTISkTMUOfmUeY2TgY2496LsDlQU/vilDITjf+ldlH4LsZJbeL7XIzCTbL5K72kXMS5Ck8Y3sSc8AdOK42/tzaXs0OxlUO3l7v4lyQD78Ci7AXdGB94GnBo8/fqoCe4ozTuxFwPHnG+nq8efvfpVEHnrT1PGD1q02Qy8rxj+PrTxJGP4qog9PWpB0qlJksviSMnhql8yPj5qzgQF9TUiHitFJkNGkskZX72Kerp/erPB71KrHPpVqTEaIeMDG4GpFkj6bxWcDUinitFJgaAljBxuB9xTw6HndVAEYx608HHStFJlIvhk6+YKdvQfxiqIYHrTgePpVczGXg6EZ3j6UjOg/jAqmHIppbvRzMC1vQ9HFIWTO3zATVQnPSmBualyYMtOyqCd4P0pm9SSNwFVyx/CoycVDZJZaRc8yDP0pGcHjzV5+tVWYAVGWx0rJtiLDxxSAgyrn8aozwmJh8wYHoRTieep+tJM26NPXJqWBWc1H2pzGmms2Whh6VHT26UyoLQUg6mg0dqksSjFFFIDp6KKKQwooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA5HcfWl3H1ptAp3YDsmjJ9aSii7AXcfWnGRigTA45zjmmUUczAXc3rShiT1ptFF2A8E9zS5PrTR1o6mi7A0LC/a0WX5Q24DrRPrF7LE8PmlYnYMUHQkZAP4ZP51QoquZjTtsIzuxyxzToow/LNjFBpVOARUCH+TH/AHjTvIjHRjyKj3e9ODfL16UgHC2iIOWOKmnjM87SzzvLIcZZjknjAqur4PXg8VJv4BPUcGgBPs8X9805baFv4zUYfB68UquAfpQBIbSENjeRQLOHvIeelJIxBznrSeZkdfegB32WEZBkanraQMcmUio2k5BBoV8/LkcjFAFhLCFmAEp54p40+DAbzWqFZOAQcE8j61OsoLEgjDfMB/OqE0AsYM8ytUi2MHTzTUDSlWzkflThNg8GqIZZFhb9fNbFSpp8B/5atVXzffipFnIHBq0yGWhp8AIBlJqZdOtzg+c3NVDNnnI9amSYlSMjI5FaJklhdPg4/fNipv7Ot8kGZuKqeb1wR61Is/yg5Gehq0xFpdPtzjMzYNSf2dbg485qqCY8rng81J5+VByMirTGWV022I/17U8abbZx57VVE5ByCMnmnifBBBHFVcdy0NLtWx++bOcUDSrYnb5zc1D9oIY4bryKRrjLZBA7ii47k/8AZFrwfPbmmf2TaZx57ZpDOWU4YcjcKhNySQwPUVNxE50e025Nw+Ka2kWOP+PhzmmfaRgjdkdRUZn44I9qlsRKdFsQ3zXD89Ka2jafjd58nHXpTGuN0fUZHTimicHK5GD7VDYEn9jadyPPkyPcVkaxaw2bRLA7OGBJLVoC5weoz06Vl6vL5jQ4OQAe1R1KsZnU00nNKeKaTiobKGsaaaU02pKSE9qWgdc0UihO9FHeg0gOnooopDCiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigDkKKKBQAtFFFABRRRQAUoHvQBSn60AJ2pR0xSDrTqACiiigB1NzyRS0nc8UALSjrj1pPwpaACnjnHuMU1vXHXmnLkgjHuKAGk0Z5pzcnOOvNN5I6UASZ3R+4pmadGTu6daRgQxAHFACZ4NAJ9aUZBztoIYHpQA8Nzx9RUqsNpI7HI+h61CpOOnT+VSoSG5HHQ/Q0AOkPFNDcDn2qTDFcFeRwajBIbGKtMhokVuKeG7UxSf7vWngn+7TJJVbK49KkjcBgT06H6VApIP3eKkGQeVq0ybFgtjPqKdG+CR+IpitlQcexpMsCDt5FWmSyfzOmM1IrgZH41DnnheKcGIGQvSquBLvOPpTw4xxmotxzjb1pVJ6Y9qdwJhJ8oPcGl3jnB6cj6VGGOfudaUN0+U+lFwJVkwvf5Tn8KY7AMRz6ikVircr7GlYkKDsOVODSuA3zFHPPHNIz4bvSAkHGw0EsQPkPpUtgAkAJGT+VMEnbJ/KnFjwQhppJ3Z2GobKSELZYkZ556VBq0Rjhs5D/y0RmH51a5PSM8VL4si8g6VCeotAxH1Y1FyrHNE+tRk5pWNNoGgNNpTSe9SUFLSUDpSGHeilxSGgDp6KKKQwooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA5GiikoAWiiigAooooAXNGaSjFAC55pe9IBmlAxQAtFFFAC0DqaKVRl8UALRgj04p3lml8s+lACAEqR6c0DIII6inrGQckD3oMJyelAC84x6cj6UzkNUoj4GR0/lSNEccAHFIBgBB4x6ipHBKBhik8lsZwOKkSNtpQgYNMCEbs9qcQxUHjNL5LZxgZp4hPoOaQESg4zx6GpF3Hg444NHkMMjA9KeIW7gc9aAHoXwM454/EU1wwbIxT1ib+6Mn+Yp7QsyjAH5U0BCM57VIN2e1IsDdMCniBscgVSZDQo3e1PyxUHApBA3YCnrC390fjTFYfGWyV455p5DEAjGDxUawsOcDI5FTGFmB2qMdRVXFYFLbe2RTgWPpzTFgOQdoweDT/ACHzjbz9KrmJsPXdt4AOKMtngDmkED5B29ePxpxt3APyCncLDsuRzinfNnOB81NWByM7RinfZ3wQVHHNFwsBLHBwOePxqRS7KPu/MMH600QMcgL1G4UqQOQRs/2hU8w7EZ39wPQ04byeg5/nT2tnLcKMMM0gtpCOI/elcdhoDnK4HNGJDHnC5Wn/AGd8/cHPSlFswf7gww96kdh1tHJLMiAD5iBUnxDxHr9rCORHaIv6mtHw3YNNrcO6MbYzuNY/xEl3+L3H92FB/OlfUdtDkzTaTdRnNMYp5pKM0lSMU0dqKKAFH1oIpKMmgDp6KKKQwooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA5GiiigAooooAKKKKAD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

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
/bin/zsh -lc "sed -n '30,52p' 03-pipelines/product/tick.py && cat 07-outputs/acceptance-01/stills/alt.json | jq -r '.items[]|select(.kind==\"slide\")|.alt' && jq -r '[.kind,.state] | @tsv' 08-audit/acceptance-01/decisions.jsonl |sort|uniq -c" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
ZS_SLACK = os.path.expanduser("~/bin/zs-slack")
TICK_MARK = "## Human tick (E2)"
REQUEST_NAME = "claims-tick-request.json"
TICK_NAME = "claims-tick.json"
Reader = Callable[[str, str], "list[dict]"]


def body(text: str) -> str:
    """claims.md without its tick section."""
    i = text.find(TICK_MARK)
    return (text if i < 0 else text[:i]).rstrip() + "\n"


def film_hashes(dest: Path) -> dict[str, str]:
    from . import build
    return {a: (sha256_file(dest / n) if (dest / n).is_file() else "missing") for a, n in build.OUT_NAMES.items()}


def digest_for(version: str, films: dict[str, str], claims_text: str) -> str:
    doc = {"version": version, "films": dict(sorted(films.items())), "claims_body_sha256": hashlib.sha256(body(claims_text).encode()).hexdigest()}
    return hashlib.sha256(json.dumps(doc, sort_keys=True, separators=(",", ":")).encode()).hexdigest()[:12]


Near-black slide. Top left, a small grey label reads Build log; top right, 01/06 in violet. A large pale serif headline reads: A second AI found 45 problems in our work, with the 45 in violet italic. Along the bottom, a grid of 45 empty outlined cells, nine across and five down, over a soft violet glow.
Near-black slide, label 02/06. Headline in pale serif: Three builds. One tough reader, with the word tough in violet italic. Below it, three rows separated by thin lines. Each row has a white label on the left and a violet italic number on the right: Data and manifests 14, The approval gate 17, Motion blocks and brand 14.
Near-black slide, label 03/06. Two stacked statements separated by a thin line. Each has a huge violet italic number on the left and white bold text on the right: 20 could break it, and 25 would bite later. A grey line at the bottom reads: Sorted by how much they hurt.
Near-black slide, label 04/06. A giant violet italic zero fills the left of the slide. Beside its base, pale serif text reads false alarms, with alarms in violet italic. Under a thin line, grey text reads: Each finding was read against the code first. All 45 were real.
Near-black slide, label 05/06. Pale serif headline: 44 fixed. One needs a phone, with 44 in violet italic. Below, a grid of 45 cells in nine columns and five rows. 44 are filled solid violet; the last one, bottom right, is only an outline with a glow. Under the grid, grey text reads: It needs a real phone screenshot. We cannot fake that one.
Near-black slide, label 06/06. A very large pale serif question fills the slide: What would you ask a second AI to check in your work? The word your is violet italic. A small solid violet dot sits at the bottom left, over a soft violet glow.
   4 external	outstanding
  29 outstanding	
   8 outstanding	outstanding

exec
/bin/zsh -lc "python3 -B -c 'from pathlib import Path
import subprocess as sp,io
from PIL import Image
for ver in [\"\",\"v2\"]:
 f=Path(\"07-outputs/acceptance-01/product\")/ver/\"vertical-9x16.mp4\"
 for sec in [9.1,16.1,20.1]:
  im=Image.open(io.BytesIO(sp.check_output([\"ffmpeg\",\"-v\",\"error\",\"-ss\",str(sec),\"-i\",str(f),\"-frames:v\",\"1\",\"-c:v\",\"png\",\"-f\",\"image2pipe\",\"-\"]))).convert(\"L\")
  print(f,sec,\"rows y=0..287 min,max\",im.crop((0,0,1080,288)).getextrema(),\"label first actual visible pixel\",next(y for y in range(285,360) if im.crop((120,y,880,y+1)).getextrema()[1]>46))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 -B -c 'import io,json,subprocess as sp,runpy,re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
gate=runpy.run_path(\"06-templates/motion/_tools/hg7.py\")
tpl=runpy.run_path(\"06-templates/video/product-v1/template.py\")
b=Path(\"05-brand/brand.json\")
policy=gate[\"load_policy\"](b,b.parent/\"claims.md\"); brand=json.loads(b.read_bytes()); p=Path(\"07-outputs/acceptance-01/product\")
for root in [p,p/\"v2\"]:
 texts=[]
 for fmt in json.loads((root/\"scenes.json\").read_bytes())[\"formats\"].values():
  for scene in fmt[\"scenes\"]:texts+=tpl[\"texts\"](scene,brand)
 hits=gate[\"scan_texts\"](texts,policy)
 canvas=[s for _,s in texts if re.search(r\"\\bcanvas\\b\",s,re.I)]
 print(root,len(texts),\"hg7\",hits,\"canvas\",canvas)
im=Image.new(\"RGB\",(1280,720),\"black\"); draw=ImageDraw.Draw(im); font=ImageFont.truetype(\"/System/Library/Fonts/Helvetica.ttc\",80)
draw.text((80,200),\"Halcyon Ledger\",fill=\"white\",font=font);draw.text((80,380),\"Only "'$49 a month",fill="white",font=font)
buf=io.BytesIO(); im.save(buf,format="PNG")
vid=sp.run(["ffmpeg","-v","error","-f","image2pipe","-i","pipe:0","-vf","tpad=stop_mode=clone:stop_duration=1","-c:v","libx264","-pix_fmt","yuv420p","-f","matroska","pipe:1"],input=buf.getvalue(),capture_output=True,check=True).stdout
frame=sp.run(["ffmpeg","-v","error","-i","pipe:0","-frames:v","1","-c:v","png","-f","image2pipe","-"],input=vid,capture_output=True,check=True).stdout
ocr=sp.run(["tesseract","stdin","stdout","--psm","11"],input=frame,capture_output=True,check=True).stdout.decode().strip()
print("OCR:",ocr,"HG7 findings:",gate["scan_text"](ocr,dict(policy,names=["Halcyon Ledger"])))
'"'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 307ms:
07-outputs/acceptance-01/product 1104 hg7 [] canvas []
07-outputs/acceptance-01/product/v2 1104 hg7 [] canvas []
OCR: Halcyon Ledger

Only $49 a month HG7 findings: ["text: shows the withheld product name (name_approved is false): 'Halcyon Ledger\\n\\nOnly $49 a month'", "text: shows a price (price_approved is false): 'Halcyon Ledger\\n\\nOnly $49 a month'"]

 succeeded in 803ms:
07-outputs/acceptance-01/product/vertical-9x16.mp4 9.1 rows y=0..287 min,max (3, 3) label first actual visible pixel 290
07-outputs/acceptance-01/product/vertical-9x16.mp4 16.1 rows y=0..287 min,max (3, 3) label first actual visible pixel 290
07-outputs/acceptance-01/product/vertical-9x16.mp4 20.1 rows y=0..287 min,max (3, 3) label first actual visible pixel 290
07-outputs/acceptance-01/product/v2/vertical-9x16.mp4 9.1 rows y=0..287 min,max (3, 3) label first actual visible pixel 290
07-outputs/acceptance-01/product/v2/vertical-9x16.mp4 16.1 rows y=0..287 min,max (3, 3) label first actual visible pixel 290
07-outputs/acceptance-01/product/v2/vertical-9x16.mp4 20.1 rows y=0..287 min,max (3, 3) label first actual visible pixel 290

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'from pathlib import Path
import re,hashlib,json
base=Path(\"07-outputs/acceptance-01/product\")
for d in [base,base/\"v2\"]:
 t=(d/\"claims.md\").read_text()
 b=t.split(\"## Human tick (E2)\")[0].rstrip()+\"\\n\"; c=json.loads((d/\"claimcheck.json\").read_bytes())
 print(d,\"claims current:\",hashlib.sha256(b.encode()).hexdigest()==c[\"inputs\"][\"claims_body_sha256\"],\"sol output matches:\",hashlib.sha256(c[\"sol\"][\"output\"].encode()).hexdigest()==c[\"sol\"][\"output_sha256\"],\"tick file:\",(d/\"claims-tick.json\").is_file())
 doc=(d/\"fidelity.md\").read_text()
 for sect in re.split(r\"\\n## State \",doc)[1:]:
  state=re.match(r\""'`(['"\\w-]+)"'`",sect)[1]; dom=(base/"capture/dom"/(state+".txt")).read_text().lower()
  for row in sect.splitlines():
   if not re.match(r"'"\\| B\\d+\",row):continue
   print(row.split(\"|\")[1].strip(),end=\" \") if d==base else None
   terms=re.findall(r\""'`([''^`]+)`",row.split("|")[3])
   missing=[term for term in terms if term.lower() not in dom]
   if missing:print("check in receipt or UI action",missing)
 print()'"'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
07-outputs/acceptance-01/product claims current: True sol output matches: True tick file: False
B01 B02 B03 B04 B05 B06 B07 B08 B09 check in receipt or UI action ['Draft saved. Approve it to queue it for delivery.']
B10 B11 B12 check in receipt or UI action ['Approved. The reply is queued for delivery.']
B13 B14 B15 
07-outputs/acceptance-01/product/v2 claims current: True sol output matches: True tick file: False
check in receipt or UI action ['Draft saved. Approve it to queue it for delivery.']
check in receipt or UI action ['Approved. The reply is queued for delivery.']


hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n 'B09|B12|toast' 07-outputs/acceptance-01/product/fidelity.md && jq '.receipts[]|select(.receipt_id==\"R04\" or .receipt_id==\"R05\")' 07-outputs/acceptance-01/product/capture/receipts.json | head -105" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
53:| B09 | Saving shows a notice (transient; held by the product's own spec) | source: `Draft saved. Approve it to queue it for delivery.` | ok |
67:| B12 | Approving shows a notice (transient; held by the product's own spec) | source: `Approved. The reply is queued for delivery.` | ok |
{
  "action": "fill reply, click Save draft",
  "at": "2026-11-19T16:41:27Z",
  "build": {
    "adapter": "in-memory demo adapter (fictional tenant)",
    "git_head": "638a492cc21275791decf473a742d346b67af1dd",
    "next_build_id": "26a948cc7097",
    "repo": "zs-business/apps/dashboard",
    "served_build_id": "26a948cc7097",
    "served_html_sha256": "f309607be102e8f227efc687bc1bfd1ec1640a63f184c3d4d98a19931c51583e",
    "source_clean": true
  },
  "dom_sha256": "e36a529fdf284b5b592de8b64a97e7d335ac72dd374e3a9e263797584dfc210f",
  "dom_text": "dom/draft-saved.txt",
  "expect": "Approve and queue|Draft",
  "observed_ok": true,
  "receipt_id": "R04",
  "screenshot": "shots/draft-saved.png",
  "screenshot_sha256": "3ea5d1c38caf993f505bc000587048db4780cf6ee86a6e747382e402a3b64162",
  "state": "draft-saved",
  "url": "http://127.0.0.1:3231/inbox/c_5e0c1a2b-7d3f-4c8a-9b1e-000000000015",
  "viewport": "1440x900"
}
{
  "action": "click Approve and queue",
  "at": "2026-11-19T16:41:29Z",
  "build": {
    "adapter": "in-memory demo adapter (fictional tenant)",
    "git_head": "638a492cc21275791decf473a742d346b67af1dd",
    "next_build_id": "26a948cc7097",
    "repo": "zs-business/apps/dashboard",
    "served_build_id": "26a948cc7097",
    "served_html_sha256": "f309607be102e8f227efc687bc1bfd1ec1640a63f184c3d4d98a19931c51583e",
    "source_clean": true
  },
  "dom_sha256": "119d77a55ac5aee0154c0f5dc87a5534880712bc84f3bbcb46fae7f7ababb837",
  "dom_text": "dom/approved-queued.txt",
  "expect": "Approved and queued",
  "observed_ok": true,
  "receipt_id": "R05",
  "screenshot": "shots/approved-queued.png",
  "screenshot_sha256": "779c80013180b5e9068f1e0ef6c319d9692c810f3c2d354dac53dcb2b97fd147",
  "state": "approved-queued",
  "url": "http://127.0.0.1:3231/inbox/c_5e0c1a2b-7d3f-4c8a-9b1e-000000000015",
  "viewport": "1440x900"
}

exec
/bin/zsh -lc "rg -n 'B09|B12|Draft saved. Approve it|Approved. The reply' 03-pipelines/product/{fidelity,capture}.py && rg -n -i 'saved|queue' 07-outputs/acceptance-01/product/capture/dom/{approved-queued,draft-saved}.txt | tail -20" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/product/fidelity.py:34:        ("B09", "Saving shows a notice (transient; held by the product's own spec)", [], (E2E, "Draft saved. Approve it to queue it for delivery."))]},
03-pipelines/product/fidelity.py:38:        ("B12", "Approving shows a notice (transient; held by the product's own spec)", [], (E2E, "Approved. The reply is queued for delivery."))]},
07-outputs/acceptance-01/product/capture/dom/approved-queued.txt:61:Approved and queued
07-outputs/acceptance-01/product/capture/dom/approved-queued.txt:74:Saved as a draft first. You approve it before it is queued to send.
07-outputs/acceptance-01/product/capture/dom/draft-saved.txt:72:Approving queues it for delivery by email.
07-outputs/acceptance-01/product/capture/dom/draft-saved.txt:75:Approve and queue
07-outputs/acceptance-01/product/capture/dom/draft-saved.txt:82:Saved as a draft first. You approve it before it is queued to send.

codex
{
  "rows": [
    {
      "id": "E1",
      "status": "pass",
      "evidence": [
        "07-outputs/acceptance-01/product/film-16x9.mp4",
        "07-outputs/acceptance-01/product/vertical-9x16.mp4",
        "07-outputs/acceptance-01/product/film-1x1.mp4",
        "07-outputs/acceptance-01/product/scenes.json",
        "07-outputs/acceptance-01/product/v2/reviewer-note.md",
        "07-outputs/acceptance-01/product/v2/"
      ],
      "reason": "The 65-second landscape film and both 25-second cuts passed the container checks, measured −14.01 LUFS with true peaks at or below −4.62 dBTP, and kept sampled captions inside the safe zones. The rehearsal reviewer note changed the approval scene in each format, and all 2,730 decoded frames from unaffected scenes matched v1."
    },
    {
      "id": "E2",
      "status": "waiting",
      "evidence": [
        "07-outputs/acceptance-01/product/fidelity.md",
        "07-outputs/acceptance-01/product/capture/receipts.json",
        "07-outputs/acceptance-01/product/jev.json",
        "07-outputs/acceptance-01/product/claimcheck.json",
        "07-outputs/acceptance-01/product/v2/claimcheck.json",
        "07-outputs/acceptance-01/product/claims.md",
        "08-audit/acceptance-01/decisions.jsonl"
      ],
      "reason": "The film labels the pilot UI as simplified, Jev matched all 24 capture-to-film pairs across six states, and Jev and Sol supported all eight claims in both versions. The claims approval is still outstanding, with no signed tick from Devin, Alex, or Meagan."
    },
    {
      "id": "E3",
      "status": "pass",
      "evidence": [
        "05-brand/brand.json",
        "06-templates/video/product-v1/template.py",
        "06-templates/motion/_tools/hg7.py",
        "07-outputs/acceptance-01/product/scenes.json",
        "07-outputs/acceptance-01/product/v2/scenes.json"
      ],
      "reason": "Testing all four flag combinations showed that each value rendered only with its own approval, and HG7 rejected both “Halcyon Ledger” and “$49” in the planted video frame. Neither version’s on-screen text claimed the film was canvas-made."
    },
    {
      "id": "E4",
      "status": "pass",
      "evidence": [
        "07-outputs/acceptance-01/product/film-16x9.mp4",
        "07-outputs/acceptance-01/product/manifest.json",
        "data/spend.jsonl",
        "08-audit/reviews/P07-sol.md",
        "02-stack/budget.json"
      ],
      "reason": "The opening uses the graphite inspection clip, and the manifest records its Seedance 2.0 job ID, prompt, and 22.5 credits. The ledger dates the cost quote before job creation, the weekly cap is 300 credits, and Jev’s five frame readings peaked at 0.03 for a person and 0.06 for UI."
    },
    {
      "id": "F1",
      "status": "fail",
      "evidence": [
        "07-outputs/acceptance-01/stills/slide-01.png",
        "07-outputs/acceptance-01/stills/slide-06.png",
        "08-audit/acceptance-01/blind/calibration.json",
        "08-audit/acceptance-01/blind/still/carousel/pack/sealed/key.opened.json",
        "08-audit/acceptance-01/blind/still/carousel/verdict.json"
      ],
      "reason": "Six 1080×1350 slides exist, but the blind panel received only slide 1. All three calibrated judges missed the 4.4 minimum mean: Carbon scored 3.17, Grok 3.83, and Opus 3.83."
    },
    {
      "id": "F2",
      "status": "pass",
      "evidence": [
        "07-outputs/acceptance-01/stills/cover-01.png",
        "07-outputs/acceptance-01/stills/cover-02.png",
        "07-outputs/acceptance-01/stills/cover-03.png",
        "07-outputs/acceptance-01/stills/readback/",
        "07-outputs/acceptance-01/stills/jev.json"
      ],
      "reason": "All three covers are 1080×1920, and their titles fit inside the centre 1080×1350 crop. The 180×320 and 160×200 images reproduced from the covers matched the saved readbacks pixel for pixel, and Jev selected all six exact titles and all three correct events."
    }
  ]
}
hook: Stop
hook: Stop Completed
tokens used
125,379
{
  "rows": [
    {
      "id": "E1",
      "status": "pass",
      "evidence": [
        "07-outputs/acceptance-01/product/film-16x9.mp4",
        "07-outputs/acceptance-01/product/vertical-9x16.mp4",
        "07-outputs/acceptance-01/product/film-1x1.mp4",
        "07-outputs/acceptance-01/product/scenes.json",
        "07-outputs/acceptance-01/product/v2/reviewer-note.md",
        "07-outputs/acceptance-01/product/v2/"
      ],
      "reason": "The 65-second landscape film and both 25-second cuts passed the container checks, measured −14.01 LUFS with true peaks at or below −4.62 dBTP, and kept sampled captions inside the safe zones. The rehearsal reviewer note changed the approval scene in each format, and all 2,730 decoded frames from unaffected scenes matched v1."
    },
    {
      "id": "E2",
      "status": "waiting",
      "evidence": [
        "07-outputs/acceptance-01/product/fidelity.md",
        "07-outputs/acceptance-01/product/capture/receipts.json",
        "07-outputs/acceptance-01/product/jev.json",
        "07-outputs/acceptance-01/product/claimcheck.json",
        "07-outputs/acceptance-01/product/v2/claimcheck.json",
        "07-outputs/acceptance-01/product/claims.md",
        "08-audit/acceptance-01/decisions.jsonl"
      ],
      "reason": "The film labels the pilot UI as simplified, Jev matched all 24 capture-to-film pairs across six states, and Jev and Sol supported all eight claims in both versions. The claims approval is still outstanding, with no signed tick from Devin, Alex, or Meagan."
    },
    {
      "id": "E3",
      "status": "pass",
      "evidence": [
        "05-brand/brand.json",
        "06-templates/video/product-v1/template.py",
        "06-templates/motion/_tools/hg7.py",
        "07-outputs/acceptance-01/product/scenes.json",
        "07-outputs/acceptance-01/product/v2/scenes.json"
      ],
      "reason": "Testing all four flag combinations showed that each value rendered only with its own approval, and HG7 rejected both “Halcyon Ledger” and “$49” in the planted video frame. Neither version’s on-screen text claimed the film was canvas-made."
    },
    {
      "id": "E4",
      "status": "pass",
      "evidence": [
        "07-outputs/acceptance-01/product/film-16x9.mp4",
        "07-outputs/acceptance-01/product/manifest.json",
        "data/spend.jsonl",
        "08-audit/reviews/P07-sol.md",
        "02-stack/budget.json"
      ],
      "reason": "The opening uses the graphite inspection clip, and the manifest records its Seedance 2.0 job ID, prompt, and 22.5 credits. The ledger dates the cost quote before job creation, the weekly cap is 300 credits, and Jev’s five frame readings peaked at 0.03 for a person and 0.06 for UI."
    },
    {
      "id": "F1",
      "status": "fail",
      "evidence": [
        "07-outputs/acceptance-01/stills/slide-01.png",
        "07-outputs/acceptance-01/stills/slide-06.png",
        "08-audit/acceptance-01/blind/calibration.json",
        "08-audit/acceptance-01/blind/still/carousel/pack/sealed/key.opened.json",
        "08-audit/acceptance-01/blind/still/carousel/verdict.json"
      ],
      "reason": "Six 1080×1350 slides exist, but the blind panel received only slide 1. All three calibrated judges missed the 4.4 minimum mean: Carbon scored 3.17, Grok 3.83, and Opus 3.83."
    },
    {
      "id": "F2",
      "status": "pass",
      "evidence": [
        "07-outputs/acceptance-01/stills/cover-01.png",
        "07-outputs/acceptance-01/stills/cover-02.png",
        "07-outputs/acceptance-01/stills/cover-03.png",
        "07-outputs/acceptance-01/stills/readback/",
        "07-outputs/acceptance-01/stills/jev.json"
      ],
      "reason": "All three covers are 1080×1920, and their titles fit inside the centre 1080×1350 crop. The 180×320 and 160×200 images reproduced from the covers matched the saved readbacks pixel for pixel, and Jev selected all six exact titles and all three correct events."
    }
  ]
}

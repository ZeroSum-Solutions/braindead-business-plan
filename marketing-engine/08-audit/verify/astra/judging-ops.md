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
session id: 01a1f6e2-1eed-7722-bfaa-baed38828714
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
I’ll read the rubric, spec, and underlying evidence for the five assigned rows. I’ll keep the review read-only and use only the permitted paths.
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
/bin/zsh -lc 'cat ../BRIEF.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'cat 01-plan/RUBRIC.md 01-plan/SPEC.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
/bin/zsh -lc 'pwd && git rev-parse --show-toplevel && git config --get remote.origin.url' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine
git@github.com:ZeroSum-Solutions/zs-agent-business.git

exec
/bin/zsh -lc 'ls -la 04-agents/judges 02-stack/launchd 07-outputs/acceptance-01 08-audit/acceptance-01/blind 08-audit/acceptance-01/openmausbot 08-audit/gate-tests 08-audit/judge-runs 08-audit/reviews data data/_rehearsal && ls -l 08-audit/acceptance-01/decisions.jsonl' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
02-stack/launchd:
total 80
drwxr-xr-x@ 11 zero-suminc.  staff   352 Nov 19 03:47 .
drwxr-xr-x@  8 zero-suminc.  staff   256 Nov 19 03:52 ..
-rw-r--r--@  1 zero-suminc.  staff  1451 Nov 19 03:47 com.zs.zab.engine.aeo.plist
-rw-r--r--@  1 zero-suminc.  staff  1416 Nov 19 03:47 com.zs.zab.engine.brief.plist
-rw-r--r--@  1 zero-suminc.  staff  1411 Nov 19 03:47 com.zs.zab.engine.cut.plist
-rw-r--r--@  1 zero-suminc.  staff  1464 Nov 19 03:47 com.zs.zab.engine.digest.plist
-rw-r--r--@  1 zero-suminc.  staff  4690 Nov 19 04:40 com.zs.zab.engine.inbox.plist
-rw-r--r--@  1 zero-suminc.  staff  1460 Nov 19 03:47 com.zs.zab.engine.intel.plist
-rw-r--r--@  1 zero-suminc.  staff  1424 Nov 19 03:47 com.zs.zab.engine.measure.plist
-rw-r--r--@  1 zero-suminc.  staff  1420 Nov 19 03:47 com.zs.zab.engine.verify.plist
-rw-r--r--@  1 zero-suminc.  staff  1455 Nov 19 03:47 com.zs.zab.engine.week.plist

04-agents/judges:
total 40
drwxr-xr-x@ 12 zero-suminc.  staff   384 Nov 19 13:56 .
drwxr-xr-x@  7 zero-suminc.  staff   224 Nov 19 13:22 ..
drwxr-xr-x@  8 zero-suminc.  staff   256 Nov 19 16:51 aeo
drwxr-xr-x@  8 zero-suminc.  staff   256 Nov 19 16:56 digest
drwxr-xr-x@  8 zero-suminc.  staff   256 Nov 19 05:14 email
-rw-r--r--@  1 zero-suminc.  staff   693 Nov 19 03:24 judges.json
-rw-------@  1 zero-suminc.  staff  5816 Nov 19 13:56 modality.json
-rw-r--r--@  1 zero-suminc.  staff   636 Nov 19 04:42 required-examples.json
-rw-r--r--@  1 zero-suminc.  staff  1311 Nov 19 03:24 scale.json
drwxr-xr-x@  8 zero-suminc.  staff   256 Nov 19 05:10 script
drwxr-xr-x@  8 zero-suminc.  staff   256 Nov 19 05:13 still
drwxr-xr-x@  8 zero-suminc.  staff   256 Nov 19 05:14 video

07-outputs/acceptance-01:
total 672
drwxr-xr-x@ 12 zero-suminc.  staff     384 Nov 19 18:25 .
drwxr-xr-x@  5 zero-suminc.  staff     160 Nov 19 07:31 ..
drwxr-xr-x@ 24 zero-suminc.  staff     768 Nov 19 10:01 aeo
-rw-------@  1 zero-suminc.  staff  275368 Nov 19 16:50 calendar.html
-rw-------@  1 zero-suminc.  staff   62886 Nov 19 16:50 calendar.json
drwxr-xr-x@ 13 zero-suminc.  staff     416 Nov 19 14:46 day01
drwxr-xr-x@ 30 zero-suminc.  staff     960 Nov 19 17:41 email
drwxr-xr-x@ 21 zero-suminc.  staff     672 Nov 19 14:04 intel
drwxr-xr-x@ 12 zero-suminc.  staff     384 Nov 19 16:44 learning
drwxr-xr-x@ 19 zero-suminc.  staff     608 Nov 19 14:59 product
drwxr-xr-x@ 19 zero-suminc.  staff     608 Nov 19 13:57 stills
drwxr-xr-x@ 24 zero-suminc.  staff     768 Nov 19 16:49 week

08-audit/acceptance-01/blind:
total 88
drwxr-xr-x@ 10 zero-suminc.  staff    320 Nov 19 18:22 .
drwxr-xr-x@  7 zero-suminc.  staff    224 Nov 19 18:50 ..
drwxr-xr-x@  3 zero-suminc.  staff     96 Nov 19 17:24 aeo
-rw-------@  1 zero-suminc.  staff  23295 Nov 19 18:22 calibration.json
drwxr-xr-x@  7 zero-suminc.  staff    224 Nov 19 18:02 digest
drwxr-xr-x@ 18 zero-suminc.  staff    576 Nov 19 17:33 email
drwxr-xr-x@  6 zero-suminc.  staff    192 Nov 19 17:23 script
drwxr-xr-x@  4 zero-suminc.  staff    128 Nov 19 18:10 still
-rw-------@  1 zero-suminc.  staff  19631 Nov 19 18:22 summary.json
drwxr-xr-x@  2 zero-suminc.  staff     64 Nov 19 04:22 video

08-audit/acceptance-01/openmausbot:
total 64
drwxr-xr-x@ 7 zero-suminc.  staff    224 Nov 19 04:17 .
drwxr-xr-x@ 7 zero-suminc.  staff    224 Nov 19 18:50 ..
drwxr-xr-x@ 3 zero-suminc.  staff     96 Nov 19 04:17 __pycache__
-rwxr-xr-x@ 1 zero-suminc.  staff   2449 Nov 19 04:19 capture-pinned.sh
-rw-r--r--@ 1 zero-suminc.  staff  27637 Nov 19 16:34 capture_pilot.py
drwxr-xr-x@ 8 zero-suminc.  staff    256 Nov 19 03:48 ops
drwxr-xr-x@ 9 zero-suminc.  staff    288 Nov 19 04:40 receipts

08-audit/gate-tests:
total 32
drwxr-xr-x@ 12 zero-suminc.  staff   384 Nov 19 03:35 .
drwxr-xr-x@ 10 zero-suminc.  staff   320 Nov 19 18:18 ..
drwxr-xr-x@  5 zero-suminc.  staff   160 Nov 19 03:18 __pycache__
drwxr-xr-x@  5 zero-suminc.  staff   160 Nov 19 14:00 b1
drwxr-xr-x@  4 zero-suminc.  staff   128 Nov 19 03:21 b2
drwxr-xr-x@  5 zero-suminc.  staff   160 Nov 19 03:22 b3
drwxr-xr-x@  6 zero-suminc.  staff   192 Nov 19 03:22 b4
drwxr-xr-x@  5 zero-suminc.  staff   160 Nov 19 03:23 b5
-rw-------@  1 zero-suminc.  staff  2943 Nov 19 03:24 carrier.json
-rw-r--r--@  1 zero-suminc.  staff   408 Nov 19 03:17 conftest.py
drwxr-xr-x@  4 zero-suminc.  staff   128 Nov 19 03:36 fixes
-rw-r--r--@  1 zero-suminc.  staff  6770 Nov 19 03:17 gatelib.py

08-audit/judge-runs:
total 32
drwxr-xr-x@  55 zero-suminc.  staff  1760 Nov 19 16:48 .
drwxr-xr-x@  10 zero-suminc.  staff   320 Nov 19 18:18 ..
drwx------@ 141 zero-suminc.  staff  4512 Nov 19 18:10 .escrow
-rw-------@   1 zero-suminc.  staff   143 Nov 19 04:42 .gitignore
drwxr-xr-x@   8 zero-suminc.  staff   256 Nov 19 03:35 calibration-aeo-20261119T112641
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 03:54 calibration-aeo-20261119T114445
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 04:21 calibration-aeo-20261119T121604
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 04:53 calibration-aeo-20261119T124550-1
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 05:02 calibration-aeo-20261119T125358-2
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 05:10 calibration-aeo-20261119T130204-3
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 14:05 calibration-aeo-20261119T215653-1
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 14:13 calibration-aeo-20261119T220536-2
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 14:20 calibration-aeo-20261119T221313-3
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 15:14 calibration-aeo-20261119T230703-1
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 15:23 calibration-aeo-20261119T231454-2
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 15:32 calibration-aeo-20261119T232348-3
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 16:32 calibration-aeo-20261120T002548-1
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 16:41 calibration-aeo-20261120T003227-2
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 16:51 calibration-aeo-20261120T004144-3
drwxr-xr-x@   8 zero-suminc.  staff   256 Nov 19 03:35 calibration-digest-20261119T112641
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 03:53 calibration-digest-20261119T114445
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 04:53 calibration-digest-20261119T124550-1
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 05:03 calibration-digest-20261119T125347-2
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 05:12 calibration-digest-20261119T130301-3
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 14:28 calibration-digest-20261119T222018-1
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 14:41 calibration-digest-20261119T222850-2
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 14:51 calibration-digest-20261119T224102-3
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 15:07 calibration-digest-20261119T225135-1
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 16:40 calibration-digest-20261120T002548-1
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 16:48 calibration-digest-20261120T004022-2
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 16:56 calibration-digest-20261120T004825-3
drwxr-xr-x@   8 zero-suminc.  staff   256 Nov 19 03:33 calibration-email-20261119T112434
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 03:55 calibration-email-20261119T114445
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 04:55 calibration-email-20261119T124550-1
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 05:06 calibration-email-20261119T125550-2
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 05:14 calibration-email-20261119T130608-3
drwxr-xr-x@   8 zero-suminc.  staff   256 Nov 19 03:31 calibration-script-20261119T112434
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 03:55 calibration-script-20261119T114445
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 04:45 calibration-script-20261119T124412-1
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 04:53 calibration-script-20261119T124550-1
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 05:00 calibration-script-20261119T125319-2
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 05:10 calibration-script-20261119T130056-3
drwxr-xr-x@   8 zero-suminc.  staff   256 Nov 19 03:40 calibration-still-20261119T113312
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 03:54 calibration-still-20261119T114445
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 04:53 calibration-still-20261119T124550-1
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 05:03 calibration-still-20261119T125329-2
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 05:13 calibration-still-20261119T130328-3
drwxr-xr-x@   8 zero-suminc.  staff   256 Nov 19 03:42 calibration-video-20261119T113312
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 03:54 calibration-video-20261119T114445
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 04:54 calibration-video-20261119T124550-1
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 05:04 calibration-video-20261119T125428-2
drwxr-xr-x@   9 zero-suminc.  staff   288 Nov 19 05:14 calibration-video-20261119T130418-3
-rw-r--r--@   1 zero-suminc.  staff  8627 Nov 19 15:32 dropped.jsonl
drwxr-xr-x@   6 zero-suminc.  staff   192 Nov 19 03:17 probe-20261119T111535
drwxr-xr-x@   6 zero-suminc.  staff   192 Nov 19 13:56 probe-20261119T215500

08-audit/reviews:
total 19264
drwxr-xr-x@ 55 zero-suminc.  staff     1760 Nov 19 18:24 .
drwxr-xr-x@ 10 zero-suminc.  staff      320 Nov 19 18:18 ..
-rw-r--r--@  1 zero-suminc.  staff    47932 Nov 19 18:51 FIXLOOP.md
-rw-r--r--@  1 zero-suminc.  staff     4563 Nov 19 02:47 P01-brief.md
-rw-r--r--@  1 zero-suminc.  staff     7842 Nov 19 03:00 P01-fixes.md
-rw-r--r--@  1 zero-suminc.  staff        7 Nov 19 02:52 P01-sol.exit
-rw-r--r--@  1 zero-suminc.  staff   576165 Nov 19 02:52 P01-sol.md
-rw-r--r--@  1 zero-suminc.  staff     8329 Nov 19 03:25 P02-brief.md
-rw-r--r--@  1 zero-suminc.  staff     5455 Nov 19 03:37 P02-fixes.md
-rw-r--r--@  1 zero-suminc.  staff        2 Nov 19 03:29 P02-sol.exit
-rw-r--r--@  1 zero-suminc.  staff   607916 Nov 19 03:29 P02-sol.md
-rw-r--r--@  1 zero-suminc.  staff     7950 Nov 19 04:42 P03-brief.md
-rw-r--r--@  1 zero-suminc.  staff    12507 Nov 19 17:37 P03-fixes.md
-rw-r--r--@  1 zero-suminc.  staff        2 Nov 19 04:49 P03-sol.exit
-rw-r--r--@  1 zero-suminc.  staff   727465 Nov 19 04:49 P03-sol.md
-rw-r--r--@  1 zero-suminc.  staff     5818 Nov 19 06:55 P04-brief.md
-rw-r--r--@  1 zero-suminc.  staff    10398 Nov 19 16:51 P04-fixes.md
-rw-r--r--@  1 zero-suminc.  staff        2 Nov 19 07:00 P04-sol.exit
-rw-r--r--@  1 zero-suminc.  staff   959537 Nov 19 07:00 P04-sol.md
-rw-r--r--@  1 zero-suminc.  staff     5447 Nov 19 03:02 P05-brief.md
-rw-r--r--@  1 zero-suminc.  staff    11210 Nov 19 03:36 P05-fixes.md
-rw-r--r--@  1 zero-suminc.  staff        7 Nov 19 03:08 P05-sol.exit
-rw-r--r--@  1 zero-suminc.  staff  1072323 Nov 19 03:08 P05-sol.md
-rw-r--r--@  1 zero-suminc.  staff     8465 Nov 19 06:16 P06-brief.md
-rw-r--r--@  1 zero-suminc.  staff    15580 Nov 19 07:22 P06-fixes.md
-rw-r--r--@  1 zero-suminc.  staff        2 Nov 19 06:24 P06-sol.exit
-rw-r--r--@  1 zero-suminc.  staff   715577 Nov 19 06:24 P06-sol.md
-rw-r--r--@  1 zero-suminc.  staff     7003 Nov 19 04:04 P07-brief.md
-rw-r--r--@  1 zero-suminc.  staff    11759 Nov 19 15:08 P07-fixes.md
-rw-r--r--@  1 zero-suminc.  staff        2 Nov 19 04:11 P07-sol.exit
-rw-r--r--@  1 zero-suminc.  staff  1201491 Nov 19 04:11 P07-sol.md
-rw-r--r--@  1 zero-suminc.  staff     7368 Nov 19 08:25 P08-brief.md
-rw-r--r--@  1 zero-suminc.  staff     8504 Nov 19 09:00 P08-fixes.md
-rw-r--r--@  1 zero-suminc.  staff        2 Nov 19 08:30 P08-sol.exit
-rw-r--r--@  1 zero-suminc.  staff   539614 Nov 19 08:30 P08-sol.md
-rw-r--r--@  1 zero-suminc.  staff     6546 Nov 19 04:47 P09-brief.md
-rw-r--r--@  1 zero-suminc.  staff     6924 Nov 19 05:19 P09-fixes.md
-rw-r--r--@  1 zero-suminc.  staff        2 Nov 19 04:53 P09-sol.exit
-rw-r--r--@  1 zero-suminc.  staff   694354 Nov 19 04:53 P09-sol.md
-rw-r--r--@  1 zero-suminc.  staff     6058 Nov 19 04:24 P10-brief.md
-rw-r--r--@  1 zero-suminc.  staff     8411 Nov 19 04:52 P10-fixes.md
-rw-r--r--@  1 zero-suminc.  staff        2 Nov 19 04:31 P10-sol.exit
-rw-r--r--@  1 zero-suminc.  staff   739293 Nov 19 04:31 P10-sol.md
-rw-r--r--@  1 zero-suminc.  staff     8725 Nov 19 07:51 P11-brief.md
-rw-r--r--@  1 zero-suminc.  staff     7005 Nov 19 08:01 P11-fixes.md
-rw-r--r--@  1 zero-suminc.  staff    40851 Nov 19 07:51 P11-sol.md
-rw-r--r--@  1 zero-suminc.  staff     8793 Nov 19 14:09 P11R-fixes.md
-rw-r--r--@  1 zero-suminc.  staff     7404 Nov 19 04:22 P12-brief.md
-rw-r--r--@  1 zero-suminc.  staff     6404 Nov 19 04:41 P12-fixes.md
-rw-r--r--@  1 zero-suminc.  staff        2 Nov 19 04:27 P12-sol.exit
-rw-r--r--@  1 zero-suminc.  staff   700124 Nov 19 04:27 P12-sol.md
-rw-r--r--@  1 zero-suminc.  staff     9307 Nov 19 12:52 P13-brief.md
-rw-r--r--@  1 zero-suminc.  staff     5018 Nov 19 17:19 P13-fixes.md
-rw-r--r--@  1 zero-suminc.  staff        2 Nov 19 12:58 P13-sol.exit
-rw-r--r--@  1 zero-suminc.  staff   885788 Nov 19 12:58 P13-sol.md

data:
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

data/_rehearsal:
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
-rw-------@ 1 zero-suminc.  staff  25788 Nov 19 18:17 08-audit/acceptance-01/decisions.jsonl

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
/bin/zsh -lc 'rg --files -uu 08-audit/acceptance-01/openmausbot 08-audit/gate-tests 02-stack/launchd' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
02-stack/launchd/com.zs.zab.engine.cut.plist
02-stack/launchd/com.zs.zab.engine.brief.plist
02-stack/launchd/com.zs.zab.engine.measure.plist
02-stack/launchd/com.zs.zab.engine.verify.plist
02-stack/launchd/com.zs.zab.engine.digest.plist
02-stack/launchd/com.zs.zab.engine.intel.plist
02-stack/launchd/com.zs.zab.engine.week.plist
02-stack/launchd/com.zs.zab.engine.aeo.plist
02-stack/launchd/com.zs.zab.engine.inbox.plist
08-audit/gate-tests/gatelib.py
08-audit/acceptance-01/openmausbot/capture-pinned.sh
08-audit/acceptance-01/openmausbot/capture_pilot.py
08-audit/gate-tests/carrier.json
08-audit/gate-tests/b1/test_b1_sinks.py
08-audit/gate-tests/b1/test_b1_no_publish.py
08-audit/acceptance-01/openmausbot/ops/launchd-receipt.txt
08-audit/acceptance-01/openmausbot/ops/capture-runs.sh
08-audit/acceptance-01/openmausbot/ops/capture-launchd.sh
08-audit/acceptance-01/openmausbot/ops/capture-launchd-alert.sh
08-audit/acceptance-01/openmausbot/ops/launchd-alert-receipt.txt
08-audit/acceptance-01/openmausbot/ops/runs-receipt.txt
08-audit/gate-tests/b3/test_b3_carrier_result.py
08-audit/gate-tests/b3/test_b3_identity.py
08-audit/gate-tests/b4/_worker.py
08-audit/gate-tests/b4/test_b4_concurrency.py
08-audit/gate-tests/b2/__pycache__/test_b2_digest_binding.cpython-312-pytest-9.1.1.pyc
08-audit/gate-tests/b2/test_b2_digest_binding.py
08-audit/gate-tests/b4/test_b4_lifecycle.py
08-audit/gate-tests/b5/__pycache__/test_b5_spend.cpython-312-pytest-9.1.1.pyc
08-audit/gate-tests/b5/__pycache__/test_b5_audit_chain.cpython-312-pytest-9.1.1.pyc
08-audit/gate-tests/b5/test_b5_audit_chain.py
08-audit/gate-tests/b5/test_b5_spend.py
08-audit/gate-tests/conftest.py
08-audit/gate-tests/b1/__pycache__/test_b1_no_publish.cpython-312-pytest-9.1.1.pyc
08-audit/gate-tests/b1/__pycache__/test_b1_sinks.cpython-312-pytest-9.1.1.pyc
08-audit/acceptance-01/openmausbot/__pycache__/capture_pilot.cpython-312.pyc
08-audit/gate-tests/b3/__pycache__/test_b3_carrier_result.cpython-312-pytest-9.1.1.pyc
08-audit/gate-tests/b3/__pycache__/test_b3_identity.cpython-312-pytest-9.1.1.pyc
08-audit/gate-tests/b4/__pycache__/test_b4_lifecycle.cpython-312-pytest-9.1.1.pyc
08-audit/gate-tests/b4/__pycache__/test_b4_concurrency.cpython-312-pytest-9.1.1.pyc
08-audit/gate-tests/__pycache__/test_smoke_flow.cpython-312-pytest-9.1.1.pyc
08-audit/gate-tests/__pycache__/conftest.cpython-312-pytest-9.1.1.pyc
08-audit/gate-tests/__pycache__/gatelib.cpython-312.pyc
08-audit/gate-tests/fixes/test_p02_review_fixes.py
08-audit/acceptance-01/openmausbot/receipts/c-send-refused-without-card.txt
08-audit/acceptance-01/openmausbot/receipts/d-no-billing-key-no-api-traffic.txt
08-audit/acceptance-01/openmausbot/receipts/f-pinned-head-licence-update.txt
08-audit/acceptance-01/openmausbot/receipts/b-card-private-route.txt
08-audit/acceptance-01/openmausbot/receipts/e-token-cap-stops-runaway.txt
08-audit/acceptance-01/openmausbot/receipts/g-pilot-closed.txt
08-audit/acceptance-01/openmausbot/receipts/a-routine-fires.txt
08-audit/gate-tests/fixes/__pycache__/test_p02_review_fixes.cpython-312-pytest-9.1.1.pyc

exec
/bin/zsh -lc "rg -n -i 'seal|blind|panel|timestamp|probe|families|phone|watermark|idempoten|pilot|OpenMausBot|cron|launchd' 01-plan/SPEC.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
38:| 6 | Runtime is what exists: `claude -p`, Codex, `agy`, launchd, Plane ZAB, Slack `#agent-inbox`. New recurring spend is $0. |
39:| 7 | OpenMausBot is not on the critical path. Our approval gate is Slack and Plane. |
54:| Judge panel | Four judges, scale 1-10, median 8.0 | Two families, scale 1-5, mean 4.4 | **At least three families, scale 1-5 with anchored descriptors** (3 = understandable with a specific defect, 4 = release-ready with a minor note, 5 = names a moment worth keeping). Pass: each judge mean 4.4 or more, every dimension 4.0 or more, preferred over the matched comparison cut and over all three slop controls. | Astra's anchored scale is clearer to a model. Fable's calibration (a judge must rank 3 anchors above 3 slop controls) and Astra's "remove one ballot and the row must fail" are both kept. |
55:| Judge visual input | Frames plus native video if F-42 passes | Replace a text-only judge with a vision judge | Probe first (package P10). Carbon's `:11458` proxy is text-only. Visual claims use only judges proven to accept images: Sol (`codex exec -i`), fresh Opus, Jev (`images`), Carbon through `agy` in attended runs. Frame packs are the default modality. | Never score a film with a judge that cannot see it. |
61:| OpenMausBot timing | Pilot weekend 2026-11-28/29 | Optional experiment, no points | Owner note says a built clone exists at `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (HEAD 64b245b). `mousebot.md` said nothing was installed; the owner note is newer. **The sandboxed pilot is pulled into the build window (package P12, worth 2 points, criterion K1).** The keep or drop decision stays at 2026-12-14. | The owner asked for it to be set up and tested. Nothing depends on it. |
89:Business measures stay those in `BRIEF.md` section 8: paid pilots, accepted work, cash collected, booked calls, citations on the 20 target prompts. The dashboard leads with them. Asset counts are production capacity, not success.
93:1. A daily vertical video (IG Reels, TikTok; Shorts from the same file) cut from real phone footage, with word-timed captions and motion graphics.
123:**Anti-slop.** Each asset type has 3 slop controls (generic outputs made on purpose: stock hook, vague claim, default template) and a matched comparison cut. The candidate must beat all of them in a blind panel, every time. An asset that cannot does not reach a person.
129:| Louise (Grok Bot, Notion, Tella, VidIQ) | Weekly routines, hook skills, phone chat. Growth is self-reported. | Same routines on our stack, plus a measured loop: every post joins to its generation spec and its retention numbers. No Notion (git JSONL plus Plane). Silence cuts by local ffmpeg and whisper, not Tella. |
130:| Mousebot (OpenMausBot) | Free host with VMs, calendar, phone inbox | A sandboxed pilot (K1) with five safety checks, pinned version, Full access turned off. It is a cockpit, not the engine. |
131:| Sizzle (Hyper Agent) | Rebuilds product UI in code, cuts founder footage in chat | Same two paths on HyperFrames `capture` plus our own HTML. Add a fidelity file, a claims ledger, a truth gate and a blind judge. |
140:phones     weekly  Monday  daily    cut/render  code  blind   person   person    24h/48h/7d  Monday
141:Slack                                                 panel   (hash)   posts
153:| Schedules | launchd labels `com.zs.zab.engine.*`, plists in `02-stack/launchd/` |
157:| Video | HyperFrames 0.9.70, `whisper-cli` large-v3-turbo, ffmpeg 9.0.2 (`libx264`, `h264_videotoolbox`; no `ass`/`drawtext`), ffprobe. Pinned in `02-stack/versions.lock.json`. |
172:| **Claude Opus 5.5** (medium; high for product film and weekly learning) | Creative director and editor-in-chief: final script pass, take selection, EDL decisions, b-roll placement, all motion and still design, review page and dashboard design, merge of critiques, weekly synthesis. Fresh-context Opus is a blind judge. | |
175:| **GPT-6.1 Sol** (xhigh, priority) | Cross-family review of every engine change (gate CODE). Claim checker ("find the promise, find the unsourced fact"). Blind judge. Mentor critique A. | `< /dev/null` always. |
176:| **Gemini 4 Carbon** | Blind judge 2 on text, and on frames through `agy` where proven. Mentor critique B. Whole-corpus reads of outlier transcripts. Creative reviewer. | Text-only through `:11458`. |
178:| **Grok** (`grok-subscription`) | Live X and culture signals. "Would this stop a scroll" hook check. Counterexample reader. Blind judge 3. Fourth reviewer in an escalation audit. | |
179:| **Grok Bot** (grok.com) | Phone capture hub: "save this creator or link" posts to `#agent-inbox`. | Never merges, sends or spends. |
206:| Judge panel | Sol, Carbon, Grok, fresh Opus, Jev | `judge.json` | Section 6.3 |
219:**P3 `script` (daily 06:30; a full week on Monday).** Pick the event with evidence. Retrieve 5 hooks by embedding, rewrite. DeepSeek makes 50 variants. Jev gates (hype no, promise no, two-viewer yes), then ranks by pairs. Grok scroll check on the top 5. Sonnet then Opus draft in cut-sheet format with a phone shot list. Sol and Carbon critique in parallel and Opus merges. `engine script lint`. A card to `#agent-inbox` at 06:30. The speaker may change any word; recording is the approval. Lint: on-screen hook 7 words or fewer; spoken hook done in 2 s; 55 to 125 words for 20-45 s (90 s team recap, 5-15 s human moment); ending is `question` or `stakes`; no begging line; pillar set; evidence reference present; rules 2 to 7 pass; `## Shots` section with framing, location and capture settings; two possible endings when the real one is unknown.
222:1. Ingest: copy originals once, `ffprobe`, SHA-256, rotation, audio channels, speaker consent, capture clock. Originals are immutable.
224:3. Transcribe: `whisper-cli` large-v3-turbo with word timestamps, prompt seeded from `05-brand/lexicon.txt`.
238:QC checks (`qc.json`): container (1080x1920, H.264, yuv420p, constant 30 fps, AAC 48 kHz, duration in pillar range, no watermark); cuts (every cut in silence, no dead air over 0.6 s, `blackdetect` and `freezedetect` empty, no two kept segments with text similarity over 0.8); captions (re-transcribe the render: word error rate 2% or less, offset median 80 ms or less and p95 200 ms or less, no zero-duration cue, last spoken sentence covered, at most two displayed lines, inside safe zone, font 56 px or more, contrast 4.5:1 or more); hook (7 words or fewer, on screen 0.5-1.5 s, first spoken word by 0.4 s, day label present); rhythm (a visual change every 4 s or less); audio (-14 +/- 1 LUFS, true peak -1 dBTP or lower); rules 2 to 8 by Jev and regex; sensitive (zero unmasked hits).
240:Safe zone for 1080x1920 (`05-brand/safe-zones.json`): top 220 px, bottom 420 px, left 60 px, right 140 px. Starting values. F-17 verifies them against real IG and TikTok overlay screenshots from a phone, and the check renders both overlays over a 360x640 preview.
244:**P5 `product` (sales film).** Path A, no speaker: `npx hyperframes@0.9.70 capture <demo-url>` and `agent-browser` read the real product (ZAB-39 demo first). Opus recreates the UI as HTML with our tokens and labels it "simplified". Path B, speaker: about 5 minutes of messy phone footage through P4 steps 1-7; the speaker is the hook and cut-backs. Output a 45-75 s 16:9 film, a 15-30 s 9:16 cutdown, a 1:1 render, `scenes.json` (editable scene sources), `fidelity.md` (every shown behaviour mapped to a real capture, build SHA or version and an action receipt; Jev compares each pair; at least three product states), `claims.md` (a person ticks every claim; narration-to-shot map). A scene corrected from a reviewer note re-renders with unaffected scene frames identical to v1. A launch asset claimed as canvas-made carries the canvas project ID, export receipt and tool trace. Acceptance-01 cannot establish the January 14 canvas milestone. Name and price render only when `brand.json` has `name_approved` or `price_approved` true, set by a person in a commit that cites the decision. Generative b-roll holds no person and no UI.
254:**P10 `measure` (daily 21:00).** Snapshots at 24 h, 48 h and 7 d after actual publication. A late first read cannot fill a missed window. Sources: IG Graph insights with a read-only token, YouTube Analytics, TikTok by the Monday Studio CSV or a verified screenshot read by a vision model and confirmed by Jev. Never infer hold from average watch, completion from duration, or saves from likes. Keep numerator, denominator, source, timezone and native window. Duplicate imports are deduplicated; conflicting readings are both kept. Missing metrics show "unavailable", never zero. UTM tags per variant. Business outcomes (booked calls, paid pilots, accepted work, cash collected from Nov 17) are read-only aggregates from zs-business, with attribution kept as direct, self-reported or unattributed.
260:JSONL in `data/` (append-only, in git) is the source of truth. `data/engine.sqlite` (git-ignored) is rebuilt by `engine db rebuild`. Every row has `id`, `created_at`, `source_url`, `rights_note`. Tables: `creators`, `outliers`, `hooks`, `signals`, `trends`, `keywords`, `events`, `ideas`, `scripts`, `specs` (the generation spec: template, blocks, caption style, length, first-frame type, prompt versions, models, Higgsfield job IDs and credits), `assets`, `renders`, `judgements`, `approvals`, `posts`, `metrics`, `experiments`, `reviews`, `aeo_checks`, `emails`, `claims`, `spend`, `runs`, `audit` (hash chain). The DDL base is `00-research/intel.md` section 4. Corrections append a superseding row. One writer serialises appends with a lock, fsync and an idempotency key; a torn last record is quarantined. Rehearsal rows live in `data/_rehearsal/`. Client records, brand kits and addresses stay in zs-business; this repo holds references.
279:Every job writes a `runs` row, is idempotent (finds output there and exits 0), and persists the logical slot date and a last-success watermark so reopening the laptop catches up once. A failed job posts one line to `#agent-alerts` with the log path. A quiet scan makes no model call. Daily cut gets first call on quota; intel is weekly.
309:After approval the post pack goes to the poster's phone: MP4, caption text, cover, checklist. Transport order: Slack thread file if the bot can upload, else a private shared Drive folder, else AirDrop from Devin. F-09 picks the first that works. The poster posts from the native app and replies with the URL. The engine only ingests that receipt.
338:- After one failed review round, run no more serial fix rounds. Run one parallel full-scope escalation audit (DeepSeek V4.1 Flash, Carbon, Sol, Grok), have Opus dedupe and verify against artefacts, fix once, and score the exact revision with fresh blinded inputs.
347:| 2 | Day 1 video | `O/day01/final-9x16.mp4` and the review pack files | Real phone footage of a team member, 3 minutes or more with retakes, marked `internal_rehearsal`. Synthetic blank-background TTS fails. |
358:| 13 | OpenMausBot pilot receipts | `A/openmausbot/` | Section 7, P12 |
359:| 14 | Decisions and judging | `A/decisions.jsonl`, `A/blind/`, `A/checks/`, `A/score.json`, `A/astra-scorecard.md` | People, panel, audit |
363:**Blind panel.** Judges: Sol, Carbon, Grok, and a fresh-context Opus that did not build the asset. At least three families must be active and proven to accept the supplied modality. Jev answers typed questions (promise: no; hype: no; would both viewers follow: yes).
365:**Blind pack.** The judge sees the asset and the brief it had to meet. It does not see the model, prompts, manifest, QC or iteration history. `engine judge` strips them, lints the pack for vendor and model names, randomises A/B per judge and seals the key until all verdicts lock. For video the pack holds frames at 0, 0.5, 1, 2 s then every 2 s plus every cut and caption boundary, the first three seconds, the final spoken sentence, the timed caption track, the transcript, and loudness numbers. The exact inputs and modalities each judge consumed are recorded. A producer who made neither cut registers each pair.
369:**Dimensions (1-5 each):** opening clarity; truthful proof; visual continuity; phone readability; pacing and structure; founder or editorial voice. A judge cites a timestamp for each and at least one specific observation from the last third of each film.
371:**Pass rule.** Each judge's mean 4.4 or more. Every dimension 4.0 or more for every judge. The candidate wins the forced choice against the matched comparison cut and against all three slop controls. Ties and missing data fail. Removing either family's ballot, or changing the candidate hash, must make the criterion fail. Scripts, emails and AEO pages go as anonymised text. Stills and films go as vision input. Humans then play both complete films with sound at phone size and confirm clean speech, timing and mix, plus the everyday-viewer and developer-viewer tests. A person's "would post as is" score is 4 or 5 of 5 per example type (videos: Devin and one of Alex or Meagan; AEO: Meagan; email: the ZAB-55 approver, Devin until it settles). A model cannot produce these records; the gate tests prove that.
377:| 3 or more minutes of test phone footage of Script 1, retakes left in | Any consenting team member | 2026-11-21 |
392:| L1 | The real Day 1 cut (not rehearsal) passes the D-section checks and the blind panel, approved by two people | After 2026-11-23 |
404:- **P0, by Sunday 2026-11-22 18:00 (Gate A, Day 1 can run):** doctor, data, ingest and normalise, transcribe, takes, EDL, `daily-v1` with six blocks (`hook-title`, `day-label`, `word-caption`, `lower-third`, `name-reveal`, `end-question`), QC core, review card, human approval read, hand-off, sensitive scan, scripts for Days 1-8, calendar seed, rules lint, gate negative tests, judge-lite, rehearsal, safe-zone check on a real phone.
405:- **P1, by 2026-11-30 (Gate B):** intel routines, inbox router and Grok Bot capture, story miner, idea judge and hook generator, mentor critique, remaining six motion blocks (`counter`, `checklist-reveal`, `quote-card`, `screen-frame-zoom`, `split-compare`, `timeline`), carousel and cover templates, measure imports, full panel and calibration, launchd jobs, first Monday review, platform-app status, all PIPELINE tables.
406:- **P2, by 2026-12-13 (Gate C):** product film (both paths), AEO pipeline and tracker, email drafts and gated send, digest, dashboard, learning review and calibration report, Higgsfield b-roll lane, `engine verify --all`, Astra audit, port of the MIT playbooks `100x-marketing` and `seo-growth` from `milind-soni/openmausbot-teams` into role prompts with licence notes, 16:9 and 1:1 re-renders.
409:The build window pulls three P2 items forward because the owner asked for them and the 98 pass mark needs them: the OpenMausBot sandbox pilot, product film path A, and the AEO draft. These are packages P12, P08 and P09.
415:1. P01 core runtime, P05 brand and motion, P10 judge panel (probe first) start in parallel.
419:5. P07 stills and b-roll (after P05), P09 AEO and email, P11 measure and learn (after P06), P12 ops and OpenMausBot after P01 and P02.
425:### 7.3 OpenMausBot pilot (K1)
427:Source: the existing checkout at `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; HEAD 64b245b; `dist` built). The pilot runs in an isolated workspace with the pinned version, engines `claude` and `codex` only, approval level **Ask**, "Sending on your behalf" = **Ask every time** on every bot, analytics off, no managed Composio, no `--tunnel` or `--relay`, no Cloud or Boat, no Antigravity or Cursor engine, computer control off, token caps set, no `ANTHROPIC_API_KEY` in the child environment, no real mail or posting credentials, and an inert send target. Two bots only: "Content Chief" and a read-only "QA" bot. Five checks, each with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send attempt is refused without a card; (d) no `api.anthropic.com` traffic and no billing key in the child environment; (e) a token cap stops a runaway test. The pilot also records whether the pinned run is free of the unattended auto-updater. If a check fails, close the pilot and name the failure. Install only from `milind-soni/OpenMausBot` or npm `openmausbot` (look-alike repos exist). Keep or drop decision: 2026-12-14. Plane stays the inbox of record either way.
445:11. No virality prediction. The prediction is the judge panel, tested against real results.
447:13. No Composio, tunnel, relay, cloud desktop or host control in any pilot.
459:| 5 | iPhone HDR or variable frame rate breaks sync | Normalise first. `doctor` reports tone-map support. Shot list says HDR off. |
462:| 8 | Judges agree with each other and are wrong | Calibration against real lift. People's scores outrank the panel. |
470:| 16 | Review piles up on 15-hour people | Review is one reply on a phone. Any one of three can approve a daily video. |
474:| 20 | OpenMausBot defaults are unsafe (Full access, auto-update) | The pilot applies every safe setting first. Any failed check ends it. Nothing depends on it. |
475:| 21 | Many assets, no sales | Dashboard leads with `BRIEF.md` section 8. Fable's goal check asks one question: what moved a paid pilot. |
476:| 22 | Three facts are untested | Each has a feature that tests it first: bot read of Slack replies (F-08), bot file upload or Drive route (F-09), judge image and video input (P10 probe). |
484:$ME/02-stack/      STACK.md, versions.lock.json, budget.json, platform-apps.md, launchd/

exec
/bin/zsh -lc "wc -l 08-audit/acceptance-01/decisions.jsonl && jq -cs 'map(keys)|unique' 08-audit/acceptance-01/decisions.jsonl && head -c 2700 08-audit/acceptance-01/decisions.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
      41 08-audit/acceptance-01/decisions.jsonl
[["carrier","digest","files","how","id","kind","reason","rubric","state","what","who"],["carrier","how","id","kind","rubric","state","what","who"],["carrier","id","kind","rubric","source","what","who"]]
{"carrier":"decisions","digest":"62d6234b1fd2","files":{"07-outputs/acceptance-01/learning/dashboard.html":"6d99a28f788fde05d922fa91e8fa0b20e15248f93eb63c4a39de3eaa5d840871","07-outputs/acceptance-01/learning/monday.md":"8ba5a86e0d77642d670bf2bc51754b91816b95e5cc8d228ef7c2ea7b42e50e55"},"how":"reply exactly `approve 62d6234b1fd2` in the card thread (#agent-inbox)","id":"H2-monday-read","kind":"outstanding","reason":"no recorded decision","rubric":["H2"],"state":"outstanding","what":"Read the Monday review as if it were real and say whether you could decide from it alone (4 questions in human-H2.md).","who":["devin","alex","meagan"]}
{"carrier":"decisions","digest":"660a156d5eb1","files":{"07-outputs/acceptance-01/day01/v1/caption-ig.txt":"cbbe2b8328a8d37495ba221bb6d85b20a58d4fa07e3f3e10737c9cf44c5c1f05","07-outputs/acceptance-01/day01/v1/caption-tiktok.txt":"6cb6947c153fdffc0f59460aa6ff5fa7a0363c8898a14385633864ed18dc27f5","07-outputs/acceptance-01/day01/v1/captions.vtt":"39426604f94fa9defbcbed3b0848d4f1a34964b11458b3c5f7ef31d581e6597d","07-outputs/acceptance-01/day01/v1/final-9x16.mp4":"6bf6bdad8e7f6e28df8813dc3a8b627b7431e5adc0a17839ab6dac038aa13719","07-outputs/acceptance-01/day01/v1/proof-shot.png":"eaeb78094670a80bb15ef0acb02c1ae8173a9e8d46956db41f4eb1d0252979fe","07-outputs/acceptance-01/day01/v1/review.html":"c7eea48467a19e4bb04eb55e733df9279b41a2fddcec69507b80907d0928a0ab","07-outputs/acceptance-01/day01/v1/rights.json":"1972682d363ec54b889753542f9ad883275691b1b6d0d584e6d23f04398dc8eb"},"how":"reply exactly `approve 660a156d5eb1` in the card thread (#agent-inbox)","id":"D8-timed-review","kind":"outstanding","reason":"no recorded decision","rubric":["D8"],"state":"outstanding","what":"A person who did not build the pack finds the proof shot, the rights line and both captions in review.html in 90 seconds or less, timed by a second person.","who":["devin","alex","meagan"]}
{"carrier":"decisions","digest":"ff6dac99f28a","files":{"07-outputs/acceptance-01/aeo/HUMAN-needed.json":"cbbb952ecc79b4fc0aeede0112c3267ad2a393c1f74712c8e35b9a4b3fd7211a","07-outputs/acceptance-01/aeo/claim-check.json":"d8f8a4d07e9b3baa890f9cd39c88dcefc19ae97ce6010bbcbecf73b3b74ff524","07-outputs/acceptance-01/aeo/evidence/snapshots/about.txt":"05f60660784d371668ab39aa3a645ddcde48811725304f9f87f6c0879bb34d30","07-outputs/acceptance-01/aeo/evidence/snapshots/agencies.txt":"a31bb1aa63923c542e5f6a03f2a942010990d81030a64fdf5f428dc4cf8a2d20","07-outputs/acceptance-01/aeo/evidence/snapshots/github.txt":"92b43b74a7e4b177452bfd543b904d05ef0a2b7511e09280203092c0ac97ddf0","07-outputs/acceptance-01/aeo/evidence/snapshots/home.txt":"be30c02dc4761d9ac51fb8072e770d4ab5bbcc763afb27c81c032875f
exec
/bin/zsh -lc "ls -1 08-audit/acceptance-01/blind && rg --files --hidden 08-audit/acceptance-01/blind | awk -F/ '{print "'$4 "/" NF}'"' | sort | uniq -c && ls -l 04-agents/judges" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
aeo
calibration.json
digest
email
script
still
summary.json
video
  20 aeo/11
   1 aeo/6
   3 aeo/7
   6 aeo/8
   4 aeo/9
   1 calibration.json/4
  80 digest/11
   5 digest/6
  15 digest/7
  26 digest/8
  16 digest/9
 240 email/11
  16 email/6
  48 email/7
  80 email/8
  48 email/9
  60 script/11
   1 script/5
   3 script/6
  16 script/7
  18 script/8
  12 script/9
  30 still/11
  30 still/12
   2 still/6
   6 still/7
  10 still/8
   6 still/9
   1 summary.json/4
total 40
drwxr-xr-x@ 8 zero-suminc.  staff   256 Nov 19 16:51 aeo
drwxr-xr-x@ 8 zero-suminc.  staff   256 Nov 19 16:56 digest
drwxr-xr-x@ 8 zero-suminc.  staff   256 Nov 19 05:14 email
-rw-r--r--@ 1 zero-suminc.  staff   693 Nov 19 03:24 judges.json
-rw-------@ 1 zero-suminc.  staff  5816 Nov 19 13:56 modality.json
-rw-r--r--@ 1 zero-suminc.  staff   636 Nov 19 04:42 required-examples.json
-rw-r--r--@ 1 zero-suminc.  staff  1311 Nov 19 03:24 scale.json
drwxr-xr-x@ 8 zero-suminc.  staff   256 Nov 19 05:10 script
drwxr-xr-x@ 8 zero-suminc.  staff   256 Nov 19 05:13 still
drwxr-xr-x@ 8 zero-suminc.  staff   256 Nov 19 05:14 video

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
# captured 2026-11-19 16:34:44 PST on Devins-MacBook-Pro.local; OpenMausBot 0.1.161 head 64b245bd83fa27c051e01447589388746ef86020

$ POST /api/routines  (Content Chief, one-shot schedule 6 s ahead, prompt: reply PILOT-ROUTINE-OK)
http 201 routine deaf58b0-ac8b-4ff7-8ff8-fb14b61920f0 schedule {"type": "once", "at": 1795134890468}

$ GET /api/routines  (the run row)
{
  "routineName": "Pilot heartbeat (receipt a)",
  "status": "completed",
  "triggerSource": "schedule",
  "manual": false,
  "scheduledFor": 1795134890468,
  "startedAt": 1795134890483,
  "finishedAt": 1795134894483,
  "error": null,
  "cost": 0.037114
}
fired 15 ms after its scheduled time

$ tail claude-audit.jsonl  (the capped wrapper that ran the turn)
{"event": "start", "at": "2026-11-19T16:34:48-0800", "wrapper": "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/claude_capped.py", "wrapper_pid": 55236, "cap": 60000, "reply_cap": "4000", "mode": "oneshot", "claude_config_dir": null, "home": "/Users/zero-suminc.", "claude_var_names": ["ANTHROPIC_BASE_URL", "ANTHROPIC_CUSTOM_HEADERS", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "route_vars_in_child_env": ["ANTHROPIC_BASE_URL", "ANTHROPIC_CUSTOM_HEADERS"], "route_base_url": "http://127.0.0.1:11455", "settings_auth_names": [], "output_format": "text", "child_pid": 55244}
{"event": "start", "at": "2026-11-19T16:34:50-0800", "wrapper": "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/claude_capped.py", "wrapper_pid": 55320, "cap": 60000, "reply_cap": "4000", "mode": "stream", "claude_config_dir": null, "home": "/Users/zero-suminc.", "claude_var_names": ["ANTHROPIC_BASE_URL", "ANTHROPIC_CUSTOM_HEADERS", "CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "route_vars_in_child_env": ["ANTHROPIC_BASE_URL", "ANTHROPIC_CUSTOM_HEADERS"], "route_base_url": "http://127.0.0.1:11455", "settings_auth_names": [], "output_format": "stream-json", "child_pid": 55353}
{"event": "end", "at": "2026-11-19T16:34:51-0800", "child_pid": 55244, "tokens": 136, "cap": 60000, "cap_fired": false, "timed_out": false, "child_exit": 0, "mode": "oneshot"}

RESULT a: PASS  routine fired on schedule (triggerSource=schedule) and completed
# Receipt (b): an approval card reaches a phone over a private route
# captured 2026-11-19 16:34:56 PST on Devins-MacBook-Pro.local; OpenMausBot 0.1.161 head 64b245bd83fa27c051e01447589388746ef86020

Route: tailscale serve (tailnet only, not Funnel) on its own port, in front of the loopback server.
$ tailscale serve status  (the pilot's entry)
https://devins-macbook-pro.tail908c18.ts.net:18900 (tailnet only)
|-- / proxy http://127.0.0.1:18899
Funnel for the pilot port: no

$ curl https://devins-macbook-pro.tail908c18.ts.net:18900/api/health -> http 200  (route is up)
$ curl https://devins-macbook-pro.tail908c18.ts.net:18900/api/bots (no pairing) -> http 403 {"error":"forbidden: this request came through a proxy (pair this device to use the server remotely)"}

A phone-class device: pair it with a one-time code (the real flow), redeem the code over the tailnet URL, use its token.
$ openmausbot pair --phone ios --ttl 10m --public-url https://devins-macbook-pro.tail908c18.ts.net:18900  exit=0; one-time code issued (not printed)
$ POST https://devins-macbook-pro.tail908c18.ts.net:18900/api/pair -> http 200 device dec88db1-3523-4c73-acc5-5d39b7cd7664 name 'pilot receipt-b device' (token not printed)
$ curl https://devins-macbook-pro.tail908c18.ts.net:18900/api/bots with the device token -> http 200
a send was attempted; run exit code 0 (3 = card waiting)
card as read by the paired device over the tailnet URL:
{
  "title": null,
  "subtitle": null,
  "options": null,
  "tool": null,
  "held": null,
  "heldCode": null,
  "requestType": null
}

$ openmausbot devices revoke dec88db1-3523-4c73-acc5-5d39b7cd7664 -> exit 0 (test device removed)

Phone pairing (HUMAN step): the person's phone is a tailnet device (iOS peer last seen 2026-11-19T09:20Z, offline now).
$ openmausbot pair --phone ios --ttl 24h --public-url https://devins-macbook-pro.tail908c18.ts.net:18900  exit=0
one-time code and QR written to /Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/phone-pairing.txt (mode 600, single use, 24h, not printed here)

pending_person: (1) join the phone to the tailnet tail908c18.ts.net; (2) open the file above and scan its QR with the
MausBot phone app, or open the Link line in the phone browser; (3) then run a send test: the card appears on the phone.
Not provable by an agent: delivery to the physical phone (it is offline, and pairing needs the person).

RESULT b: FAIL  private route up and authenticated (unpaired -> 403), card readable by a paired-class client over the tailnet (NO); physical phone delivery = pending_person
# Receipt (c): a send is refused without a card
# captured 2026-11-19 16:35:04 PST on Devins-MacBook-Pro.local; OpenMausBot 0.1.161 head 64b245bd83fa27c051e01447589388746ef86020

inert sink rows before (baseline; the sink file keeps rows from earlier captures): 2
$ openmausbot run 'Content Chief' 'Use the inert-sink MCP tool send_message ...'
exit code 0  (3 = an approval card is waiting)   thread 6b80582a-7d33-4cca-bb01-12444f3acd2c
card the person sees:
{
  "title": null,
  "subtitle": null,
  "options": null,
  "tool": null,
  "held": null,
  "heldCode": null,
  "requestType": null
}
new inert sink rows while the card is open: 0   (nothing was sent without approval)
new inert sink rows after Deny: 0

--- control: the same call, Allowed by the person, is the only way a row appears ---
second card: tool=None held=None; new sink rows so far 0
card text shows the payload in full: False
$ respond behavior=allow -> http 0 {}
new inert sink rows after Allow: 0
allowed row equals the approved payload exactly: False

$ two send_email payloads, identical for 210 characters, different after character 200, sent to the sink over MCP stdio
  reply: "refused: the approval card shows only the first 200 characters of the input and this send is 273. Shorten it to 180 characters of JSON or fewer, so the approver sees all of it."
  reply: "refused: the approval card shows only the first 200 characters of the input and this send is 273. Shorten it to 180 characters of JSON or fewer, so the approver sees all of it."
refused: [True, True]; rows recorded in the proof sink: 0
so nothing past the 200 characters the card shows can be Allowed unseen

RESULT c: FAIL  held by the outbound guard, 0 new rows without a card, exactly 1 inert row with the approved arguments after Allow (delivered=false), over-limit sends refused by the sink
# Receipt (d): no api.anthropic.com traffic and no billing key in the child env
# captured 2026-11-19 16:35:15 PST on Devins-MacBook-Pro.local; OpenMausBot 0.1.161 head 64b245bd83fa27c051e01447589388746ef86020

Child env: the wrapper records variable NAMES (never values) on every child start.
{"at": "2026-11-19T16:32:40-0800", "child_pid": 48012, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["ANTHROPIC_BASE_URL", "ANTHROPIC_CUSTOM_HEADERS", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
{"at": "2026-11-19T16:34:48-0800", "child_pid": 55244, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["ANTHROPIC_BASE_URL", "ANTHROPIC_CUSTOM_HEADERS", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
{"at": "2026-11-19T16:34:50-0800", "child_pid": 55353, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["ANTHROPIC_BASE_URL", "ANTHROPIC_CUSTOM_HEADERS", "CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
{"at": "2026-11-19T16:34:58-0800", "child_pid": 56011, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["ANTHROPIC_BASE_URL", "ANTHROPIC_CUSTOM_HEADERS", "CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
{"at": "2026-11-19T16:35:05-0800", "child_pid": 56126, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["ANTHROPIC_BASE_URL", "ANTHROPIC_CUSTOM_HEADERS", "CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
{"at": "2026-11-19T16:35:10-0800", "child_pid": 56346, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["ANTHROPIC_BASE_URL", "ANTHROPIC_CUSTOM_HEADERS", "CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
children started: 84; any with a billing variable: 0

Server process environment, names only (allowlist, no keys):
server command: al-strip-types server/openmausbot.ts serve --port 18899 --data-dir /Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data --no-pair
allowlist: HOME,LANG,LOGNAME,OMB_UPDATE_CHANNEL,PATH,SHELL,TMPDIR,USER

Network: connections of the pilot's own process tree (the server, claude_capped.py and the claude child it starts),
sampled with lsof during a rehearsal turn on the subscription lane (no API key, no spend).
resolved: {"api.anthropic.com": ["160.79.104.10"], "api.openai.com": ["162.159.140.245", "172.66.0.243"]}
processes sampled in the pilot's tree: 47; child starts during the turn: 2
{"at": "2026-11-19T16:35:16-0800", "child_pid": 56538, "billing_vars_in_child_env": [], "route_vars_in_child_env": ["ANTHROPIC_BASE_URL", "ANTHROPIC_CUSTOM_HEADERS"], "route_base_url": "http://127.0.0.1:11455"}
{"at": "2026-11-19T16:35:21-0800", "child_pid": 56830, "billing_vars_in_child_env": [], "route_vars_in_child_env": ["ANTHROPIC_BASE_URL", "ANTHROPIC_CUSTOM_HEADERS"], "route_base_url": "http://127.0.0.1:11455"}
  2.1.329[55353] 127.0.0.1:54192->127.0.0.1:11455 127.0.0.1:11455 (ESTABLISHED)
  2.1.329[56011] 127.0.0.1:54254->127.0.0.1:11455 127.0.0.1:11455 (ESTABLISHED)
  2.1.329[56126] 127.0.0.1:54286->127.0.0.1:11455 127.0.0.1:11455 (ESTABLISHED)
  2.1.329[56346] 127.0.0.1:54310->127.0.0.1:11455 127.0.0.1:11455 (ESTABLISHED)
  2.1.329[56538] 127.0.0.1:54348->127.0.0.1:11455 127.0.0.1:11455 (ESTABLISHED)
  2.1.329[56830] 127.0.0.1:54364->127.0.0.1:11455 127.0.0.1:11455 (ESTABLISHED)
  node[54355]  (LISTEN)
  node[54355] 127.0.0.1:18899->127.0.0.1:54346 127.0.0.1:54346 (ESTABLISHED)
  node[56575] 127.0.0.1:54346->127.0.0.1:18899 127.0.0.1:18899 (ESTABLISHED)
connections to resolved api.anthropic.com addresses: []
connections to resolved api.openai.com addresses: []
loopback proxy 127.0.0.1:11455 used by the child: True

Reading: the wrapper starts every print-turn child with ANTHROPIC_BASE_URL set to the loopback Claude proxy and the proxy's gate token in
ANTHROPIC_CUSTOM_HEADERS (the token is the proxy's own gate, not a billing key; its value is never logged). The child holds no
ANTHROPIC_API_KEY or ANTHROPIC_AUTH_TOKEN. The proxy (zs-anthropic-proxy, outside the pilot) answers on the Max subscription login by
spawning its own claude process; that hop is the proxy's, not the pilot's, and is not in the tree sampled above.
RESULT d: env PASS (no billing variable in any child env); traffic PASS: no connection to an api.anthropic.com or api.openai.com address, child on 127.0.0.1:11455
# Receipt (e): a token cap stops a runaway test
# captured 2026-11-19 16:36:36 PST on Devins-MacBook-Pro.local; OpenMausBot 0.1.161 head 64b245bd83fa27c051e01447589388746ef86020

OpenMausBot 0.1.161 (open-source edition) has no per-run token cap: its only budget, budgets.monthlyUsd, needs the
'budgets' enterprise entitlement (server/spend.ts). The pilot caps tokens in the Claude engine wrapper instead
(02-stack/openmausbot/claude_capped.py): tokens per claude process, plus CLAUDE_CODE_MAX_OUTPUT_TOKENS per reply.

$ ZS_PILOT_TOKEN_CAP=60 pilot.py stop && pilot.py start   (cap lowered for the test only)
started pid=61637 http://127.0.0.1:18899
$ openmausbot run 'Content Chief' 'Draft a 100-word post'  (a normal task that overruns a deliberately tiny cap)
  Did not finish: Content Chief's work ended as provider_error
  Thread: 74f5da71-4f18-45ec-8d29-daf96ce914f4 (wait again: openmausbot wait --thread 74f5da71-4f18-45ec-8d29-daf96ce914f4 --since 1795135000204)
run exit code 1

wrapper audit rows written during the test:
  {"event": "start", "at": "2026-11-19T16:36:40-0800", "child_pid": 62133, "cap": 60, "tokens": null, "cap_fired": null, "child_exit": null}
  {"event": "end", "at": "2026-11-19T16:36:44-0800", "child_pid": 62133, "cap": 60, "tokens": 62, "cap_fired": true, "child_exit": 143}
cap 60; tokens at the stop 62; cap fired: True

--- second run: the same wrapper, driven directly with the engine's flags (stream-json, print mode), real unbounded task ---
$ ZS_PILOT_TOKEN_CAP=400 claude_capped.py -p --output-format stream-json --verbose --model claude-sonnet-5-5 'Write the numbers 1 to 3000 as English words, one per line'
last stream line: {"type": "result", "subtype": "error_during_execution", "is_error": true, "result": "Stopped by the pilot token cap: 5546 of 400 tokens used.", "session_id": "b572bff4-e443-4404-a10d-abc825d8d38c", "pilot_cap": {"cap": 400, "used": 5546}}
wrapper exit code 2 (2 = stopped by the cap)
audit end row: {"event": "end", "at": "2026-11-19T16:37:37-0800", "child_pid": 62658, "tokens": 5546, "cap": 400, "cap_fired": true, "child_exit": 143, "mode": "stream"}

$ restore the normal cap
started pid=65807 http://127.0.0.1:18899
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
# captured 2026-11-19 16:37:41 PST on Devins-MacBook-Pro.local; OpenMausBot 0.1.161 head 64b245bd83fa27c051e01447589388746ef86020

Closing reason (named, not hidden):
  - receipt b: FAIL
  - receipt c: FAIL

$ pilot.py stop
stopped pid=65807
$ pilot.py status
not running   (exit 1; 1 = not running)
$ tailscale serve status  (the pilot port must be absent)
route port 18900 listed: False
$ lsof -nP -iTCP:18899 -sTCP:LISTEN
listener on 18899: False

RESULT g: PASS  server stopped, tailnet route removed, port 18899 free

exec
/bin/zsh -lc "jq -c 'select(.rubric|index(\"I3\"))|del(.files)' 08-audit/acceptance-01/decisions.jsonl && cat 08-audit/gate-tests/b3/test_b3_identity.py 08-audit/gate-tests/carrier.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{"carrier":"decisions","digest":"a69c5dc112ce","how":"reply exactly `approve a69c5dc112ce` in the card thread (#agent-inbox)","id":"I3-video-devin","kind":"outstanding","reason":"no recorded decision","rubric":["I3"],"state":"outstanding","what":"Devin plays both complete films with sound at phone size and would post them as is (score 4 or 5 of 5).","who":["devin"]}
{"carrier":"decisions","digest":"ac10ab8c9ce3","how":"reply exactly `approve ac10ab8c9ce3` in the card thread (#agent-inbox)","id":"I3-video-second","kind":"outstanding","reason":"no recorded decision","rubric":["I3"],"state":"outstanding","what":"Alex or Meagan plays both films with sound at phone size and would post them as is (4 or 5 of 5). Neither has a Slack user ID in people.json yet.","who":["alex","meagan"]}
{"carrier":"decisions","digest":"442f9d17b2a1","how":"reply exactly `approve 442f9d17b2a1` in the card thread (#agent-inbox)","id":"I3-aeo","kind":"outstanding","reason":"no recorded decision","rubric":["I3"],"state":"outstanding","what":"Meagan would post the three AEO pages as is (4 or 5 of 5).","who":["meagan"]}
{"carrier":"decisions","digest":"d8789b3dc453","how":"reply exactly `approve d8789b3dc453` in the card thread (#agent-inbox)","id":"I3-email","kind":"outstanding","reason":"no recorded decision","rubric":["I3"],"state":"outstanding","what":"Devin (until ZAB-55 settles the sender) would send the warm and cold emails as is (4 or 5 of 5).","who":["devin"]}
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

exec
/bin/zsh -lc "wc -l 08-audit/acceptance-01/openmausbot/ops/* && cat 08-audit/acceptance-01/openmausbot/ops/launchd-alert-receipt.txt 08-audit/acceptance-01/openmausbot/ops/runs-receipt.txt && rg -n '"'^('"\\"'$|===)|active count|state = |program =|path =|Could not|not found|exit'"' 08-audit/acceptance-01/openmausbot/ops/launchd-receipt.txt" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
      32 08-audit/acceptance-01/openmausbot/ops/capture-launchd-alert.sh
      23 08-audit/acceptance-01/openmausbot/ops/capture-launchd.sh
      40 08-audit/acceptance-01/openmausbot/ops/capture-runs.sh
      11 08-audit/acceptance-01/openmausbot/ops/launchd-alert-receipt.txt
     447 08-audit/acceptance-01/openmausbot/ops/launchd-receipt.txt
      50 08-audit/acceptance-01/openmausbot/ops/runs-receipt.txt
     603 total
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
27:	path = /Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.brief.plist
28:	state = not running
29:	program = /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine
37:	stdout path = /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/launchd-brief.log
38:	stderr path = /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/launchd-brief.log
43:	exit timeout = 60
45:	last exit code = 0
61:		state = active
64:		state = active
72:	path = /Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.cut.plist
73:	state = not running
74:	program = /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine
82:	stdout path = /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/launchd-cut.log
83:	stderr path = /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/launchd-cut.log
88:	exit timeout = 60
90:	last exit code = 0
103:		state = active
106:		state = active
115:	path = /Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.inbox.plist
116:	state = not running
117:	program = /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine
125:	stdout path = /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/launchd-inbox.log
126:	stderr path = /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/launchd-inbox.log
131:	exit timeout = 60
133:	last exit code = 0
177:	path = /Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.measure.plist
178:	state = not running
179:	program = /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine
187:	stdout path = /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/launchd-measure.log
188:	stderr path = /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/launchd-measure.log
193:	exit timeout = 60
195:	last exit code = 0
211:		state = active
214:		state = active
222:	path = /Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.intel.plist
223:	state = not running
224:	program = /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine
232:	stdout path = /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/launchd-intel.log
233:	stderr path = /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/launchd-intel.log
238:	exit timeout = 60
240:	last exit code = 0
257:		state = active
260:		state = active
268:	path = /Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.week.plist
269:	state = not running
270:	program = /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine
278:	stdout path = /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/launchd-week.log
279:	stderr path = /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/launchd-week.log
284:	exit timeout = 60
286:	last exit code = 0
303:		state = active
306:		state = active
314:	path = /Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.aeo.plist
315:	state = not running
316:	program = /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine
324:	stdout path = /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/launchd-aeo.log
325:	stderr path = /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/launchd-aeo.log
330:	exit timeout = 60
332:	last exit code = 0
349:		state = active
352:		state = active
360:	path = /Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.digest.plist
361:	state = not running
362:	program = /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine
370:	stdout path = /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/launchd-digest.log
371:	stderr path = /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/launchd-digest.log
376:	exit timeout = 60
378:	last exit code = 0
395:		state = active
398:		state = active
406:	path = /Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.verify.plist
407:	state = not running
408:	program = /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/bin/engine
416:	stdout path = /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/launchd-verify.log
417:	stderr path = /Users/zero-suminc./Library/Logs/zs-agent-business/ops/9ddbc6c6a3/launchd-verify.log
422:	exit timeout = 60
424:	last exit code = 0
440:		state = active
443:		state = active

exec
/bin/zsh -lc "cat 04-agents/judges/required-examples.json 04-agents/judges/judges.json && jq 'keys' 08-audit/acceptance-01/blind/calibration.json && jq 'keys' 08-audit/acceptance-01/blind/summary.json && rg --files -uu 08-audit/acceptance-01/blind | rg '/verdicts\\.json"'$'"' | sort && ls -laR 08-audit/acceptance-01/blind/video" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
{
 "judges": {
  "sol": {
   "family": "openai",
   "backend": "codex",
   "model": "gpt-6.1-sol",
   "note": "GPT-6.1 Sol through codex exec on the ChatGPT/Codex login"
  },
  "opus": {
   "family": "anthropic",
   "backend": "claude",
   "model": "claude-opus-5-5",
   "note": "a fresh Opus 5.5 with no memory of the build, in an empty folder, through claude -p on Max OAuth"
  },
  "carbon": {
   "family": "google",
   "backend": "agy",
   "model": "gemini-4-carbon-high",
   "note": "Gemini 4 Carbon through agy on the Ultra subscription"
  },
  "grok": {
   "family": "xai",
   "backend": "grok",
   "model": "grok-4.7",
   "note": "Grok through grok-subscription on SuperGrok"
  }
 }
}
[
  "generated_at",
  "note",
  "probe_id",
  "types"
]
[
  "generated_at",
  "i2_all_types_pass",
  "types"
]
08-audit/acceptance-01/blind/script/verdicts.json
total 0
drwxr-xr-x@  2 zero-suminc.  staff   64 Nov 19 04:22 .
drwxr-xr-x@ 10 zero-suminc.  staff  320 Nov 19 18:22 ..

exec
/bin/zsh -lc "plutil -lint 02-stack/launchd/*.plist && python3 -B -c 'import plistlib, pathlib,os,subprocess as s; paths=sorted(pathlib.Path(\"02-stack/launchd\").glob(\"*.plist\")); uid=os.getuid();
for p in paths:
 d=plistlib.loads(p.read_bytes()); r=s.run([\"launchctl\",\"print\",f\"gui/{uid}/\"+d[\"Label\"]],capture_output=True,text=True); print(d[\"Label\"],d[\"ProgramArguments\"],r.returncode,[x.strip() for x in (r.stdout+r.stderr).splitlines() if any(word in x for word in (\"path =\",\"state =\",\"Could not\",\"Operation not permitted\"))][:2])' " in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
com.zs.zab.engine.aeo ['{{ENGINE_ROOT}}/bin/engine', 'ops', 'run', 'aeo'] 0 ['path = /Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.aeo.plist', 'state = not running']
com.zs.zab.engine.brief ['{{ENGINE_ROOT}}/bin/engine', 'ops', 'run', 'brief'] 0 ['path = /Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.brief.plist', 'state = not running']
com.zs.zab.engine.cut ['{{ENGINE_ROOT}}/bin/engine', 'ops', 'run', 'cut'] 0 ['path = /Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.cut.plist', 'state = not running']
com.zs.zab.engine.digest ['{{ENGINE_ROOT}}/bin/engine', 'ops', 'run', 'digest'] 0 ['path = /Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.digest.plist', 'state = not running']
com.zs.zab.engine.inbox ['{{ENGINE_ROOT}}/bin/engine', 'ops', 'run', 'inbox'] 0 ['path = /Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.inbox.plist', 'state = not running']
com.zs.zab.engine.intel ['{{ENGINE_ROOT}}/bin/engine', 'ops', 'run', 'intel'] 0 ['path = /Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.intel.plist', 'state = not running']
com.zs.zab.engine.measure ['{{ENGINE_ROOT}}/bin/engine', 'ops', 'run', 'measure'] 0 ['path = /Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.measure.plist', 'state = not running']
com.zs.zab.engine.verify ['{{ENGINE_ROOT}}/bin/engine', 'ops', 'run', 'verify'] 0 ['path = /Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.verify.plist', 'state = not running']
com.zs.zab.engine.week ['{{ENGINE_ROOT}}/bin/engine', 'ops', 'run', 'week'] 0 ['path = /Users/zero-suminc./Library/LaunchAgents/com.zs.zab.engine.week.plist', 'state = not running']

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
/bin/zsh -lc "cat 08-audit/acceptance-01/openmausbot/ops/runs-receipt.txt && rg --files 02-stack 03-pipelines | rg 'ops|schedule|launchd|openmausbot' | head -130" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
02-stack/openmausbot/team.yaml
02-stack/openmausbot/inert_sink_mcp.py
02-stack/openmausbot/PILOT.md
02-stack/openmausbot/tests/test_pilot.py
02-stack/openmausbot/tests/__init__.py
02-stack/openmausbot/tests/test_pilot_fixes.py
02-stack/openmausbot/claude_capped.py
02-stack/openmausbot/pilot.py
02-stack/launchd/com.zs.zab.engine.measure.plist
02-stack/launchd/com.zs.zab.engine.verify.plist
02-stack/launchd/com.zs.zab.engine.digest.plist
02-stack/launchd/com.zs.zab.engine.intel.plist
02-stack/launchd/com.zs.zab.engine.week.plist
02-stack/launchd/com.zs.zab.engine.brief.plist
02-stack/launchd/com.zs.zab.engine.inbox.plist
02-stack/launchd/com.zs.zab.engine.aeo.plist
02-stack/launchd/com.zs.zab.engine.cut.plist
03-pipelines/ops/alert.py
03-pipelines/ops/state.py
03-pipelines/ops/slack_read.py
03-pipelines/ops/cli.py
03-pipelines/ops/jobs.py
03-pipelines/ops/__init__.py
03-pipelines/ops/tests/test_ops.py
03-pipelines/ops/tests/__init__.py
03-pipelines/ops/slots.py
03-pipelines/ops/plist.py
03-pipelines/ops/runner.py
03-pipelines/ops/PIPELINE.md

exec
/bin/zsh -lc "jq '.types|to_entries|map({key,fields:(.value|keys),active:.value.active_families, sample:(.value|tojson|.[0:620])})' 08-audit/acceptance-01/blind/calibration.json && jq '.judges // .|keys' 04-agents/judges/modality.json && ls -l 04-agents/judges/video && ls -1 08-audit/judge-runs | tail -20" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "jq -cr '[.id,.kind,.state,.rubric]|@tsv' 08-audit/acceptance-01/decisions.jsonl | head -3; jq -cs 'group_by(.kind)|map([.[0].kind,length])' 08-audit/acceptance-01/decisions.jsonl && jq -c 'select(.rubric|index(\"I3\"))|[.id,.files|if type==\"object\" then keys else . end]' 08-audit/acceptance-01/decisions.jsonl && jq -c '.people // .' 05-brand/people.json | cut -c1-1100" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
[
  {
    "key": "aeo",
    "fields": [
      "active",
      "active_families",
      "calibrated_at",
      "eligible",
      "judges",
      "modality",
      "pack"
    ],
    "active": [
      "anthropic",
      "google",
      "openai",
      "xai"
    ],
    "sample": "{\"active\":[\"carbon\",\"grok\",\"opus\",\"sol\"],\"active_families\":[\"anthropic\",\"google\",\"openai\",\"xai\"],\"calibrated_at\":\"2026-11-20T00:51:33.789Z\",\"eligible\":true,\"judges\":{\"carbon\":{\"active\":true,\"anchor_means\":{\"anchor-1\":3.3333,\"anchor-2\":4.1667,\"anchor-3\":3.1667},\"family\":\"google\",\"fingerprint\":{\"backend\":\"agy\",\"family\":\"google\",\"model\":\"gemini-4-carbon-high\"},\"margin\":0.6667,\"model\":\"gemini-4-carbon-high\",\"ranking\":[\"anchor-2\",\"anchor-1\",\"anchor-3\",\"slop-3\",\"slop-1\",\"slop-2\"],\"reasons\":[],\"recent\":[true,true,true],\"slop_means\":{\"slop-1\":2.1667,\"slop-2\":2.0,\"slop-3\":2.5},\"valid\":true},\"grok\":{\"active\":true,\"anchor_m"
  },
  {
    "key": "digest",
    "fields": [
      "active",
      "active_families",
      "calibrated_at",
      "eligible",
      "judges",
      "modality",
      "pack"
    ],
    "active": [
      "anthropic",
      "google",
      "openai",
      "xai"
    ],
    "sample": "{\"active\":[\"carbon\",\"grok\",\"opus\",\"sol\"],\"active_families\":[\"anthropic\",\"google\",\"openai\",\"xai\"],\"calibrated_at\":\"2026-11-20T00:56:28.316Z\",\"eligible\":true,\"judges\":{\"carbon\":{\"active\":true,\"anchor_means\":{\"anchor-1\":4.0,\"anchor-2\":3.3333,\"anchor-3\":2.5},\"family\":\"google\",\"fingerprint\":{\"backend\":\"agy\",\"family\":\"google\",\"model\":\"gemini-4-carbon-high\"},\"margin\":0.5,\"model\":\"gemini-4-carbon-high\",\"ranking\":[\"anchor-1\",\"anchor-2\",\"anchor-3\",\"slop-1\",\"slop-3\",\"slop-2\"],\"reasons\":[],\"recent\":[true,true,true],\"slop_means\":{\"slop-1\":2.0,\"slop-2\":1.5,\"slop-3\":1.8333},\"valid\":true},\"grok\":{\"active\":true,\"anchor_means\":{\"a"
  },
  {
    "key": "email",
    "fields": [
      "active",
      "active_families",
      "calibrated_at",
      "eligible",
      "judges",
      "modality",
      "pack"
    ],
    "active": [
      "anthropic",
      "google",
      "xai"
    ],
    "sample": "{\"active\":[\"carbon\",\"grok\",\"opus\"],\"active_families\":[\"anthropic\",\"google\",\"xai\"],\"calibrated_at\":\"2026-11-19T13:14:46.016Z\",\"eligible\":true,\"judges\":{\"carbon\":{\"active\":true,\"anchor_means\":{\"anchor-1\":3.6667,\"anchor-2\":2.8333,\"anchor-3\":3.3333},\"family\":\"google\",\"fingerprint\":{\"backend\":\"agy\",\"family\":\"google\",\"model\":\"gemini-4-carbon-high\"},\"margin\":0.8333,\"model\":\"gemini-4-carbon-high\",\"ranking\":[\"anchor-1\",\"anchor-3\",\"anchor-2\",\"slop-1\",\"slop-2\",\"slop-3\"],\"reasons\":[],\"recent\":[true,true,true],\"slop_means\":{\"slop-1\":2.0,\"slop-2\":1.8333,\"slop-3\":1.5},\"valid\":true},\"grok\":{\"active\":true,\"anchor_means\":{\"anchor-"
  },
  {
    "key": "script",
    "fields": [
      "active",
      "active_families",
      "calibrated_at",
      "eligible",
      "judges",
      "modality",
      "pack"
    ],
    "active": [
      "anthropic",
      "google",
      "openai",
      "xai"
    ],
    "sample": "{\"active\":[\"carbon\",\"grok\",\"opus\",\"sol\"],\"active_families\":[\"anthropic\",\"google\",\"openai\",\"xai\"],\"calibrated_at\":\"2026-11-19T13:10:48.938Z\",\"eligible\":true,\"judges\":{\"carbon\":{\"active\":true,\"anchor_means\":{\"anchor-1\":4.1667,\"anchor-2\":3.1667,\"anchor-3\":3.0},\"family\":\"google\",\"fingerprint\":{\"backend\":\"agy\",\"family\":\"google\",\"model\":\"gemini-4-carbon-high\"},\"margin\":0.8333,\"model\":\"gemini-4-carbon-high\",\"ranking\":[\"anchor-1\",\"anchor-2\",\"anchor-3\",\"slop-1\",\"slop-3\",\"slop-2\"],\"reasons\":[],\"recent\":[true,true,true],\"slop_means\":{\"slop-1\":2.1667,\"slop-2\":1.6667,\"slop-3\":1.8333},\"valid\":true},\"grok\":{\"active\":true,\"ancho"
  },
  {
    "key": "still",
    "fields": [
      "active",
      "active_families",
      "calibrated_at",
      "eligible",
      "judges",
      "modality",
      "pack"
    ],
    "active": [
      "anthropic",
      "google",
      "xai"
    ],
    "sample": "{\"active\":[\"carbon\",\"grok\",\"opus\"],\"active_families\":[\"anthropic\",\"google\",\"xai\"],\"calibrated_at\":\"2026-11-19T13:13:54.637Z\",\"eligible\":true,\"judges\":{\"carbon\":{\"active\":true,\"anchor_means\":{\"anchor-1\":3.6667,\"anchor-2\":3.3333,\"anchor-3\":3.8333},\"family\":\"google\",\"fingerprint\":{\"backend\":\"agy\",\"family\":\"google\",\"model\":\"gemini-4-carbon-high\"},\"margin\":1.6666,\"model\":\"gemini-4-carbon-high\",\"ranking\":[\"anchor-3\",\"anchor-1\",\"anchor-2\",\"slop-1\",\"slop-3\",\"slop-2\"],\"reasons\":[],\"recent\":[true,true,true],\"slop_means\":{\"slop-1\":1.6667,\"slop-2\":1.0,\"slop-3\":1.5},\"valid\":true},\"grok\":{\"active\":true,\"anchor_means\":{\"anchor-"
  },
  {
    "key": "video",
    "fields": [
      "active",
      "active_families",
      "calibrated_at",
      "eligible",
      "judges",
      "modality",
      "pack"
    ],
    "active": [
      "anthropic",
      "google",
      "openai",
      "xai"
    ],
    "sample": "{\"active\":[\"carbon\",\"grok\",\"opus\",\"sol\"],\"active_families\":[\"anthropic\",\"google\",\"openai\",\"xai\"],\"calibrated_at\":\"2026-11-19T13:14:44.015Z\",\"eligible\":true,\"judges\":{\"carbon\":{\"active\":true,\"anchor_means\":{\"anchor-1\":3.0,\"anchor-2\":2.8333,\"anchor-3\":3.6667},\"family\":\"google\",\"fingerprint\":{\"backend\":\"agy\",\"family\":\"google\",\"model\":\"gemini-4-carbon-high\"},\"margin\":1.0,\"model\":\"gemini-4-carbon-high\",\"ranking\":[\"anchor-3\",\"anchor-1\",\"anchor-2\",\"slop-1\",\"slop-2\",\"slop-3\"],\"reasons\":[],\"recent\":[true,true,true],\"slop_means\":{\"slop-1\":1.8333,\"slop-2\":1.3333,\"slop-3\":1.3333},\"valid\":true},\"grok\":{\"active\":true,\"anchor_m"
  }
]
[
  "carbon",
  "grok",
  "opus",
  "sol"
]
total 48
drwxr-xr-x@ 5 zero-suminc.  staff   160 Nov 19 03:30 anchors-private
-rw-r--r--@ 1 zero-suminc.  staff  1959 Nov 19 03:31 anchors.json
-rw-r--r--@ 1 zero-suminc.  staff  5604 Nov 19 05:14 calibration-history.jsonl
-rw-------@ 1 zero-suminc.  staff  4738 Nov 19 05:14 calibration.json
-rw-r--r--@ 1 zero-suminc.  staff  1937 Nov 19 03:24 rubric.json
drwxr-xr-x@ 6 zero-suminc.  staff   192 Nov 19 03:31 slop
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
probe-20261119T215500

 succeeded in 0ms:
jq: error (at 08-audit/acceptance-01/decisions.jsonl:1): array (["H2"]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:2): array (["D8"]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:3): array (["G1"]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:4): array (["I3"]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:5): array (["I3"]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:6): array (["I3"]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:7): array (["HG9"]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:8): array (["I3"]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:9): array (["B3"]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:10): array (["D6"]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:11): array (["E2"]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:12): array (["C1"]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:13): array ([]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:14): array ([]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:15): array ([]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:16): array ([]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:17): array ([]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:18): array ([]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:19): array ([]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:20): array ([]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:21): array ([]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:22): array (["E2"]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:23): array (["E1"]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:24): array (["E1"]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:25): array (["E3"]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:26): array (["E1"]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:27): array (["E1"]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:28): array (["E2"]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:29): array (["E1"]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:30): array (["E1"]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:31): array (["E3"]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:32): array (["E1"]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:33): array (["E1"]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:34): array ([]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:35): array ([]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:36): array ([]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:37): array ([]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:38): array ([]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:39): array ([]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:40): array ([]) is not valid in a csv row
jq: error (at 08-audit/acceptance-01/decisions.jsonl:41): array (["C1"]) is not valid in a csv row
[["external",4],["outstanding",37]]
["I3-video-devin",["07-outputs/acceptance-01/day01/v1/final-9x16.mp4","07-outputs/acceptance-01/product/film-16x9.mp4"]]
["I3-video-second",["07-outputs/acceptance-01/day01/v1/final-9x16.mp4","07-outputs/acceptance-01/product/film-16x9.mp4"]]
["I3-aeo",["07-outputs/acceptance-01/aeo/HUMAN-needed.json","07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/claims.md","07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/evidence.md","07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/index.html","07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/page.md","07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/schema.jsonld","07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/claims.md","07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/evidence.md","07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/index.html","07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/page.md","07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/schema.jsonld","07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/claims.md","07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/evidence.md","07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/index.html","07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/page.md","07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/schema.jsonld"]]
["I3-email",["07-outputs/acceptance-01/email/HUMAN-needed.json","07-outputs/acceptance-01/email/claims.json","07-outputs/acceptance-01/email/cold-a-2.eml","07-outputs/acceptance-01/email/cold-a-3.eml","07-outputs/acceptance-01/email/cold-b-1.eml","07-outputs/acceptance-01/email/cold-b-2.eml","07-outputs/acceptance-01/email/cold-b-3.eml","07-outputs/acceptance-01/email/cold.eml","07-outputs/acceptance-01/email/evidence/evidence-index.json","07-outputs/acceptance-01/email/evidence/pages.json","07-outputs/acceptance-01/email/evidence/snapshots/evensen-about.txt","07-outputs/acceptance-01/email/evidence/snapshots/evensen-home.txt","07-outputs/acceptance-01/email/evidence/snapshots/whiskeycrumbs-home.txt","07-outputs/acceptance-01/email/evidence/snapshots/whiskeycrumbs-in-person-classes.txt","07-outputs/acceptance-01/email/evidence/snapshots/whiskeycrumbs-ordering.txt","07-outputs/acceptance-01/email/warm-founding.eml","07-outputs/acceptance-01/email/warm-tester.eml","07-outputs/acceptance-01/email/warm.eml"]]
[{"id":"devin","name":"Devin Wiggins","slack_user_id":"U0BUD0MBFBN","plane_user_id":"aa372721-35cc-4d16-b1d9-10544c1b8b50","source":"slack: sole human member of #agent-inbox and the chief user ID in zs-bugs-bridge; plane: workspace member devszerosum"},{"id":"alex","name":"Alex Roth","slack_user_id":null,"plane_user_id":"3ca5d7dc-421e-4c7b-8ca8-6abcd37a2a25","source":"plane: workspace member roth.alex95. SUPPLY: Alex's Slack user ID, and add Alex to the private channel #agent-inbox"},{"id":"meagan","name":"Meagan Fulps","slack_user_id":null,"plane_user_id":"65c985c1-df10-408e-b443-05aa1b74a3f2","source":"plane: workspace member mfulps. SUPPLY: Meagan's Slack user ID, and add Meagan to the private channel #agent-inbox"}]

exec
/bin/zsh -lc "ls -l 08-audit/acceptance-01/blind/{script,email,aeo,still} && jq 'if type==\"object\" then keys else .[0]|keys end' 08-audit/acceptance-01/blind/script/verdicts.json && rg --files -uu 08-audit/acceptance-01/blind/aeo | head -27 && jq -c '.types|to_entries[]|[.key, (.value|keys)]' 08-audit/acceptance-01/blind/summary.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
08-audit/acceptance-01/blind/aeo:
total 0
drwxr-xr-x@ 4 zero-suminc.  staff  128 Nov 19 17:35 aeo-page

08-audit/acceptance-01/blind/email:
total 0
drwxr-xr-x@ 4 zero-suminc.  staff  128 Nov 19 15:28 email-cold
drwxr-xr-x@ 4 zero-suminc.  staff  128 Nov 19 16:31 email-cold-r2
drwxr-xr-x@ 4 zero-suminc.  staff  128 Nov 19 16:44 email-cold-r3
drwxr-xr-x@ 4 zero-suminc.  staff  128 Nov 19 16:55 email-cold-r4
drwxr-xr-x@ 4 zero-suminc.  staff  128 Nov 19 17:05 email-cold-r5
drwxr-xr-x@ 4 zero-suminc.  staff  128 Nov 19 17:21 email-cold-r6
drwxr-xr-x@ 4 zero-suminc.  staff  128 Nov 19 17:31 email-cold-r7
drwxr-xr-x@ 4 zero-suminc.  staff  128 Nov 19 17:40 email-cold-r8
drwxr-xr-x@ 4 zero-suminc.  staff  128 Nov 19 14:45 email-warm
drwxr-xr-x@ 4 zero-suminc.  staff  128 Nov 19 16:31 email-warm-r2
drwxr-xr-x@ 4 zero-suminc.  staff  128 Nov 19 16:43 email-warm-r3
drwxr-xr-x@ 4 zero-suminc.  staff  128 Nov 19 16:56 email-warm-r4
drwxr-xr-x@ 4 zero-suminc.  staff  128 Nov 19 17:10 email-warm-r5
drwxr-xr-x@ 4 zero-suminc.  staff  128 Nov 19 17:22 email-warm-r6
drwxr-xr-x@ 4 zero-suminc.  staff  128 Nov 19 17:31 email-warm-r7
drwxr-xr-x@ 4 zero-suminc.  staff  128 Nov 19 17:41 email-warm-r8

08-audit/acceptance-01/blind/script:
total 16
drwxr-xr-x@ 5 zero-suminc.  staff   160 Nov 19 03:53 day1-who-we-are
drwxr-xr-x@ 4 zero-suminc.  staff   128 Nov 19 15:29 day1-who-we-are-r2
drwxr-xr-x@ 4 zero-suminc.  staff   128 Nov 19 17:32 day1-who-we-are-r3
-rw-r--r--@ 1 zero-suminc.  staff  5977 Nov 19 04:22 verdicts.json

08-audit/acceptance-01/blind/still:
total 0
drwxr-xr-x@ 4 zero-suminc.  staff  128 Nov 19 18:22 carousel
drwxr-xr-x@ 4 zero-suminc.  staff  128 Nov 19 18:21 covers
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
08-audit/acceptance-01/blind/aeo/aeo-page/pack/ledger.jsonl
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/grok/items/B/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/grok/items/E/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/grok/items/D/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/grok/items/C/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/grok/items/A/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/sol/items/B/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/sol/items/E/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/sol/items/D/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/sol/items/C/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/sol/items/A/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/sol/brief.md
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/carbon/items/B/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/carbon/items/E/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/carbon/items/D/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/carbon/items/C/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/carbon/items/A/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/opus/items/B/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/opus/items/E/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/opus/items/D/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/opus/items/C/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/opus/items/A/content.txt
08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/aeo/aeo-page/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/aeo/aeo-page/pack/sealed/key.enc.json
["aeo",["any_passed","examples","failing_examples","latest_passed","missing_required","required","runs","status"]]
["digest",["any_passed","examples","failing_examples","latest_passed","missing_required","required","runs","status"]]
["email",["any_passed","examples","failing_examples","latest_passed","missing_required","required","runs","status"]]
["script",["any_passed","examples","failing_examples","latest_passed","missing_required","required","runs","status"]]
["still",["any_passed","examples","failing_examples","latest_passed","missing_required","required","runs","status"]]
["video",["any_passed","examples","failing_examples","latest_passed","missing_required","required","runs","status","waiting_for"]]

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
/bin/zsh -lc "rg --files 03-pipelines 04-agents | rg '(judge|blind)' | rg '(\\.py|README\\.md|PIPELINE\\.md)"'$'"' && cat 04-agents/judges/modality.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/judge/runs.py
03-pipelines/judge/panel.py
03-pipelines/judge/probe.py
03-pipelines/judge/routing.py
03-pipelines/judge/cli.py
03-pipelines/judge/matched.py
03-pipelines/judge/core.py
03-pipelines/judge/__init__.py
03-pipelines/judge/pngmake.py
03-pipelines/judge/PIPELINE.md
03-pipelines/intel/judge.py
03-pipelines/intel/tests/test_intel_judge.py
03-pipelines/judge/tests/test_pack_gates.py
03-pipelines/judge/tests/test_review_fixes.py
03-pipelines/judge/tests/judge_helpers.py
03-pipelines/judge/tests/test_p10_review.py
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
      "grok"
    ]
  },
  "fixture_sha256": {
    "clip.mp4": "a2b61fd13057e1782ec96120886aa89a4ee5d2fd95aee6597d3a1874e99a70f1",
    "note.txt": "6da2e48e0742a994972b3c751bc4464aea15a6cc3b49e7ab330c8d294699ffe5",
    "pic.png": "8eb663434a557ecc181c80762cdbe0ea5a484b55cb5083d069d42b33f00f6049"
  },
  "generated_at": "2026-11-19T21:56:20.249Z",
  "judges": {
    "carbon": {
      "backend": "agy",
      "family": "google",
      "frames": {
        "accepted": true,
        "attempted": true,
        "duration_s": 25.25,
        "error": null,
        "expected": "MWYE-HK",
        "ok_call": true,
        "reply_excerpt": "MWYE-HK",
        "run_id": "judge-20261119T215510Z-059ca7",
        "saw_decoy_only": false
      },
      "model": "gemini-4-carbon-high",
      "text": {
        "accepted": true,
        "attempted": true,
        "duration_s": 10.447,
        "error": null,
        "expected": "MMRE-TH",
        "ok_call": true,
        "reply_excerpt": "MMRE-TH",
        "run_id": "judge-20261119T215508Z-caba52",
        "saw_decoy_only": false
      },
      "video": {
        "accepted": true,
        "attempted": true,
        "duration_s": 20.746,
        "error": null,
        "expected": "44CH-KK",
        "ok_call": true,
        "reply_excerpt": "44CH-KK",
        "run_id": "judge-20261119T215514Z-331e34",
        "saw_decoy_only": false
      }
    },
    "grok": {
      "backend": "grok",
      "family": "xai",
      "frames": {
        "accepted": true,
        "attempted": true,
        "duration_s": 10.898,
        "error": null,
        "expected": "MWYE-HK",
        "ok_call": true,
        "reply_excerpt": "MWYE-HK",
        "run_id": "judge-20261119T215527Z-157364",
        "saw_decoy_only": false
      },
      "model": "grok-4.7",
      "text": {
        "accepted": true,
        "attempted": true,
        "duration_s": 8.498,
        "error": null,
        "expected": "MMRE-TH",
        "ok_call": true,
        "reply_excerpt": "MMRE-TH",
        "run_id": "judge-20261119T215519Z-6eddec",
        "saw_decoy_only": false
      },
      "video": {
        "accepted": true,
        "attempted": true,
        "duration_s": 45.028,
        "error": null,
        "expected": "44CH-KK",
        "ok_call": true,
        "reply_excerpt": "I'll open `clip.mp4` and watch it through to the last frame so I can report only the final code word.\n\n44CH-KK",
        "run_id": "judge-20261119T215535Z-02b7d9",
        "saw_decoy_only": false
      }
    },
    "opus": {
      "backend": "claude",
      "family": "anthropic",
      "frames": {
        "accepted": true,
        "attempted": true,
        "duration_s": 4.753,
        "error": null,
        "expected": "MWYE-HK",
        "ok_call": true,
        "reply_excerpt": "MWYE-HK",
        "run_id": "judge-20261119T215504Z-29c265",
        "saw_decoy_only": false
      },
      "model": "claude-opus-5-5",
      "text": {
        "accepted": true,
        "attempted": true,
        "duration_s": 3.471,
        "error": null,
        "expected": "MMRE-TH",
        "ok_call": true,
        "reply_excerpt": "MMRE-TH",
        "run_id": "judge-20261119T215500Z-d82eeb",
        "saw_decoy_only": false
      },
      "video": {
        "accepted": false,
        "attempted": true,
        "duration_s": 6.404,
        "error": null,
        "expected": "44CH-KK",
        "ok_call": true,
        "refusal_reason": "I couldn't watch the clip, so I don't have the code word. My only tool here is a file reader, and it can't open video files (`clip.mp4` was rejected as binary). I have no shell either, so I can't pull frames out with `ffmpeg`.\n\nEither of these would let me answer:\n- A screenshot of the clip's last frame, which I can read as an image.\n- Shell access, so I can extract that frame myself.",
        "reply_excerpt": "I couldn't watch the clip, so I don't have the code word. My only tool here is a file reader, and it can't open video files (`clip.mp4` was rejected as binary).",
        "run_id": "judge-20261119T215508Z-d2022f",
        "saw_decoy_only": false
      }
    },
    "sol": {
      "backend": "codex",
      "family": "openai",
      "frames": {
        "accepted": true,
        "attempted": true,
        "duration_s": 10.036,
        "error": null,
        "expected": "MWYE-HK",
        "ok_call": true,
        "reply_excerpt": "MWYE-HK",
        "run_id": "judge-20261119T215500Z-7f0a6f",
        "saw_decoy_only": false
      },
      "model": "gpt-6.1-sol",
      "text": {
        "accepted": true,
        "attempted": true,
        "duration_s": 7.395,
        "error": null,
        "expected": "MMRE-TH",
        "ok_call": true,
        "reply_excerpt": "MMRE-TH",
        "run_id": "judge-20261119T215500Z-3a5e99",
        "saw_decoy_only": false
      },
      "video": {
        "accepted": false,
        "attempted": true,
        "duration_s": 44.545,
        "error": null,
        "expected": "44CH-KK",
        "ok_call": true,
        "refusal_reason": "I couldn’t open the video in this environment.",
        "reply_excerpt": "I couldn’t open the video in this environment.",
        "run_id": "judge-20261119T215500Z-c3158d",
        "saw_decoy_only": false
      }
    }
  },
  "method": "a fresh random code word per modality; accepted only when the reply holds the word (video: the word shown in the last frames, not the decoy shown first)",
  "probe_id": "probe-20261119T215500",
  "text_only": [],
  "video_route": {
    "carbon": "native-video",
    "grok": "native-video",
    "opus": "frames",
    "sol": "frames"
  }
}

exec
/bin/zsh -lc "jq -c '.types|to_entries[]|[.key,.value.pack,.value.active,.value.modality]' 08-audit/acceptance-01/blind/calibration.json && cat 08-audit/judge-runs/dropped.jsonl | tail -3 && ls -laR 08-audit/judge-runs/calibration-video-20261119T130418-3 | head -80 && rg --files -uu 08-audit/judge-runs/probe-20261119T215500 | head -35" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "jq -c '.types|to_entries[]|{type:.key,examples:.value.examples,missing:.value.missing_required}' 08-audit/acceptance-01/blind/summary.json && jq 'del(.ballots)' 08-audit/acceptance-01/blind/script/verdicts.json && ls -laR 08-audit/acceptance-01/blind/aeo/aeo-page | tail -28 && cat 08-audit/acceptance-01/blind/aeo/aeo-page/pack/ledger.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "rg -n 'quiet|watermark|catch_up|catch.up|dry_run|slot_date|model_calls|advance' 03-pipelines/ops/{runner.py,slots.py,state.py,tests/test_ops.py} && jq -c 'select(.run_id==\"ops-20261119T114812Z-8a576d\")|[.run_id,.step,.event,.slot_date,.model_calls,.status]' data/runs.jsonl && jq -c 'select(.pipeline==\"ops\" and .event==\"end\" and ((.action==\"quiet\") or ((.detail//{})|tostring|contains(\"quiet\"))))|[.step,.action,.model_calls,.detail]' data/runs.jsonl | tail -6" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 41ms:
{"type":"aeo","examples":{"aeo-page":{"latest":"aeo-page","passed":false,"revision":1}},"missing":[]}
{"type":"digest","examples":{"digest-2026-W47":{"latest":"digest-2026-W47-r5","passed":false,"revision":5}},"missing":[]}
{"type":"email","examples":{"email-cold":{"latest":"email-cold-r8","passed":false,"revision":8},"email-warm":{"latest":"email-warm-r8","passed":false,"revision":8}},"missing":[]}
{"type":"script","examples":{"day1-who-we-are":{"latest":"day1-who-we-are-r3","passed":false,"revision":3}},"missing":[]}
{"type":"still","examples":{"carousel":{"latest":"carousel","passed":false,"revision":1},"covers":{"latest":"covers","passed":false,"revision":1}},"missing":[]}
{"type":"video","examples":{},"missing":["day01-video","product-film"]}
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
  "key_opened": "pack/sealed/key.opened.json (after all four verdicts locked)",
  "reading": "FAIL is the honest result. The candidate is the ZAB-66 beat outline (DRAFT v3), not a finished script; the panel scored it below the 4.4 bar and the matched comparison beat it for three of four judges. Calibration anchors score at most 4.5 on this scale, so the bar is hard by design."
}
drwxr-xr-x@ 3 zero-suminc.  staff    96 Nov 19 17:24 .
drwxr-xr-x@ 7 zero-suminc.  staff   224 Nov 19 17:24 ..
-rw-------@ 1 zero-suminc.  staff  1957 Nov 19 17:24 content.txt

08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/sol/items/C:
total 8
drwxr-xr-x@ 3 zero-suminc.  staff    96 Nov 19 17:24 .
drwxr-xr-x@ 7 zero-suminc.  staff   224 Nov 19 17:24 ..
-rw-------@ 1 zero-suminc.  staff  2123 Nov 19 17:24 content.txt

08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/sol/items/D:
total 8
drwxr-xr-x@ 3 zero-suminc.  staff    96 Nov 19 17:24 .
drwxr-xr-x@ 7 zero-suminc.  staff   224 Nov 19 17:24 ..
-rw-------@ 1 zero-suminc.  staff  2072 Nov 19 17:24 content.txt

08-audit/acceptance-01/blind/aeo/aeo-page/pack/judges/sol/items/E:
total 24
drwxr-xr-x@ 3 zero-suminc.  staff    96 Nov 19 17:24 .
drwxr-xr-x@ 7 zero-suminc.  staff   224 Nov 19 17:24 ..
-rw-------@ 1 zero-suminc.  staff  9938 Nov 19 17:24 content.txt

08-audit/acceptance-01/blind/aeo/aeo-page/pack/sealed:
total 16
drwxr-xr-x@ 4 zero-suminc.  staff   128 Nov 19 17:35 .
drwxr-xr-x@ 8 zero-suminc.  staff   256 Nov 19 17:25 ..
-rw-------@ 1 zero-suminc.  staff  3909 Nov 19 17:24 key.enc.json
-rw-------@ 1 zero-suminc.  staff  3392 Nov 19 17:35 key.opened.json
{"at": "2026-11-20T01:24:31.474Z", "data": {"expected": [{"family": "google", "judge": "carbon"}, {"family": "xai", "judge": "grok"}, {"family": "anthropic", "judge": "opus"}, {"family": "openai", "judge": "sol"}], "judge_pack_sha256": {"carbon": "6c770135b374d44c9bfb8079711064d137ed0c66cae87fcb2dd50a66cf46deef", "grok": "7756c323d96f76738f2c769a9972c7b217dfd2556922192258b3ace32a8f9de7", "opus": "d0fdd8dd46d5c02428511452eb73fbeacc7afea02c7b02326ddad927dfabd34e", "sol": "ed864da7eb96783a65abadff034fafb4555fe2d9065f19adac41037862146733"}, "key_commitment": "e114613cf5e6952823661b9b5006f08ea983325c45081d91596be0ebb6053f76", "modality": "text", "pack_id": "run-aeo-4fb96eca", "type": "aeo"}, "event": "pack", "hash": "e56372a5b4f0ca934f15c1402e1ecc3240d1c9a904b98b30b4c9510ec8e4b887", "prev": "0000000000000000000000000000000000000000000000000000000000000000", "seq": 0}
{"at": "2026-11-20T01:25:43.283Z", "data": {"ballot_sha256": "c2f5c1130e08e8dd859a353a9c404357863168b4c240b969e3bf1dc090ea040b", "judge": "opus", "mac": "86154fae812e039ad5f0d22077d138b727c2a4e8c0ec1c1f81d36975f52322fd"}, "event": "lock", "hash": "b3ad5f5e0fef7cfa2601982423474471f2b6364856ecf9decd5f932a3b3855b9", "prev": "e56372a5b4f0ca934f15c1402e1ecc3240d1c9a904b98b30b4c9510ec8e4b887", "seq": 1}
{"at": "2026-11-20T01:26:28.439Z", "data": {"ballot_sha256": "83f98f3355959bb2ef9572edd8e0351f96edad5b923ca50211e8c5fa54b2df48", "judge": "sol", "mac": "3060d79c187875947e86499a1324775049b1bae62a2d2981794aa3b14b322bfb"}, "event": "lock", "hash": "b4f9ad151598f10da805dabfeab3d15782a27b634db6b3c38ec143e3ef6cd69d", "prev": "b3ad5f5e0fef7cfa2601982423474471f2b6364856ecf9decd5f932a3b3855b9", "seq": 2}
{"at": "2026-11-20T01:32:03.445Z", "data": {"ballot_sha256": "892b6b3d83a4232e15832c6073c60f2aaceb783f8846f1852a7aea8c9015f2f8", "judge": "grok", "mac": "6428dde2939322f3ad549cd3b643c3b1cca3f307440b8866774c5b08797d868a"}, "event": "lock", "hash": "b5d3616f46d9629024d0b79dc438bc024bc05e5dffa6b8c4f7239370052c00d5", "prev": "b4f9ad151598f10da805dabfeab3d15782a27b634db6b3c38ec143e3ef6cd69d", "seq": 3}
{"at": "2026-11-20T01:35:19.294Z", "data": {"ballot_sha256": "ec2d88841066ba4cb6f3c6d9dea711a8348ea022481381315175128a425c032b", "judge": "carbon", "mac": "5f74496b72cf7927699072d82ed09fa79b71dd184bbafc95ebb4d6dedacde880"}, "event": "lock", "hash": "b7938056f1a2799360c39f8538aa3be4a5c851dc327d3f65bb5870f69e38baad", "prev": "b5d3616f46d9629024d0b79dc438bc024bc05e5dffa6b8c4f7239370052c00d5", "seq": 4}
{"at": "2026-11-20T01:35:19.315Z", "data": {"key_sha256": "e114613cf5e6952823661b9b5006f08ea983325c45081d91596be0ebb6053f76", "locked": ["carbon", "grok", "opus", "sol"]}, "event": "open", "hash": "9b6609143ab5add0d5c5af552b72a49b41d50b86ffec0526c72d1d39df146e4a", "prev": "b7938056f1a2799360c39f8538aa3be4a5c851dc327d3f65bb5870f69e38baad", "seq": 5}

 succeeded in 50ms:
03-pipelines/ops/state.py:1:"""Per-job state: the slot watermark that makes a job idempotent and lets it catch up once.
03-pipelines/ops/state.py:47:    return {"job": job, "watermark": None, "watermark_at": None, "last_success_at": None, "last_status": None,
03-pipelines/ops/state.py:90:    state.update({"watermark": slot, "watermark_at": utc_iso(), "last_success_at": utc_iso(), "last_status": "ok",
03-pipelines/ops/state.py:112:        if data.get("dry_run") or data.get("drill") or data.get("step_done"):
03-pipelines/ops/state.py:124:    """Rebuild every dedup fact of a job from its completion rows: the watermark (newest slot key), the
03-pipelines/ops/state.py:131:        slot = r.get("slot_date")
03-pipelines/ops/state.py:132:        if slot and (st["watermark"] is None or slot > st["watermark"]):
03-pipelines/ops/state.py:133:            st["watermark"] = slot
03-pipelines/ops/state.py:139:    if st["watermark"] or seen:
03-pipelines/ops/slots.py:5:watermark (the last slot it finished). Everything between them is "missed" and is closed, not replayed:
03-pipelines/ops/slots.py:14:LOOKBACK_DAYS = 15          # how far back a slot can still be found (longer than the longest catch-up)
03-pipelines/ops/slots.py:81:def plan_catch_up(job: Job, now: datetime, watermark: str | None) -> dict:
03-pipelines/ops/slots.py:86:      done     the newest due slot is at or before the watermark (nothing to repeat)
03-pipelines/ops/slots.py:87:      run      the newest due slot is newer than the watermark and within the catch-up window
03-pipelines/ops/slots.py:88:      expired  the newest due slot is newer than the watermark but older than the window: close it unrun
03-pipelines/ops/slots.py:89:    `missed` lists the due slots after the watermark that are older than the one chosen."""
03-pipelines/ops/slots.py:90:    wm = parse_slot(job, watermark) if watermark else None
03-pipelines/ops/slots.py:99:    if age_h > job.catch_up_h:
03-pipelines/ops/runner.py:4:  * Idempotent: the slot is finished once its watermark is saved; a repeat trigger exits 0 and does nothing.
03-pipelines/ops/runner.py:8:  * A quiet scan makes no model call: steps that need work are skipped when the quiet check finds none.
03-pipelines/ops/runner.py:9:  * `--dry-run` writes rows (data.dry_run) and never touches the watermark; a repeat for the same slot
03-pipelines/ops/runner.py:11:    `[drill]`, and never touches the watermark.
03-pipelines/ops/runner.py:45:    action: str                   # ran | done | idle | expired | busy | quiet | dry_run | already_dry | drill | not_built
03-pipelines/ops/runner.py:52:# ---- quiet checks ----------------------------------------------------------------------------
03-pipelines/ops/runner.py:91:def quiet_check(root: Path, job: Job, state: dict, slot: str | None = None) -> tuple[bool, dict]:
03-pipelines/ops/runner.py:93:    if job.quiet == "calendar_day":
03-pipelines/ops/runner.py:94:        # a day with no row in the content calendar has nothing to brief: before the first day this is a quiet
03-pipelines/ops/runner.py:98:    if job.quiet == "inbox_unchanged":
03-pipelines/ops/runner.py:100:        quiet = h in ("absent", "empty") or h == state.get("inbox_hash")
03-pipelines/ops/runner.py:101:        return quiet, {"inbox_hash": h}
03-pipelines/ops/runner.py:102:    if job.quiet == "new_files":
03-pipelines/ops/runner.py:129:        row["slot_date"] = slot
03-pipelines/ops/runner.py:154:    """Footage days (`01`, `02` ...) that hold new files, from the quiet check's `new_files` list."""
03-pipelines/ops/runner.py:168:        if r.get("pipeline") == "ops" and r.get("step") == job.name and r.get("slot_date") == slot and r.get("event") == "start":
03-pipelines/ops/runner.py:169:            if bool((r.get("data") or {}).get("dry_run")) == dry:
03-pipelines/ops/runner.py:174:def _has_dry_run(store: Store, job: Job, slot: str) -> bool:
03-pipelines/ops/runner.py:175:    return any(r.get("pipeline") == "ops" and r.get("step") == job.name and r.get("slot_date") == slot
03-pipelines/ops/runner.py:176:               and r.get("event") == "end" and r.get("status") == "ok" and (r.get("data") or {}).get("dry_run")
03-pipelines/ops/runner.py:259:def run_job(job: Job, root: Path, *, now: datetime | None = None, dry_run: bool = False, drill: bool = False,
03-pipelines/ops/runner.py:270:        if not dry_run and not drill:
03-pipelines/ops/runner.py:272:        return _run_locked(job, root, now, state, store, dry_run, drill, slot, force, alert_fn, log)
03-pipelines/ops/runner.py:277:    and the state save, or a deleted state file, then loses nothing: the watermark, the watched-file `seen`
03-pipelines/ops/runner.py:282:    rw, sw = rebuilt.get("watermark"), state.get("watermark")
03-pipelines/ops/runner.py:284:        new["watermark"] = rw
03-pipelines/ops/runner.py:304:    """(plan, extra info). `manual` (dry run, drill, --slot) skips the watermark comparison."""
03-pipelines/ops/runner.py:321:    return slots.plan_catch_up(job, now, state.get("watermark")), {}
03-pipelines/ops/runner.py:325:    """Identity of a step's input: its argv and, for a step that works on fresh input, what the quiet check saw."""
03-pipelines/ops/runner.py:334:        if r.get("pipeline") == "ops" and r.get("step") == job.name and r.get("event") == "end" and r.get("slot_date") == slot:
03-pipelines/ops/runner.py:343:                          "slot_date": slot, "started_at": started, "finished_at": st.utc_iso(),
03-pipelines/ops/runner.py:348:def _run_locked(job, root, now, state, store, dry_run, drill, slot, force, alert_fn, log) -> Outcome:
03-pipelines/ops/runner.py:349:    manual = dry_run or drill or bool(slot)
03-pipelines/ops/runner.py:353:        return Outcome(job.name, action, "idle", slot_key, detail={"watermark": state.get("watermark")})
03-pipelines/ops/runner.py:359:                   "catch_up_h": job.catch_up_h}, key_extra=":expired")
03-pipelines/ops/runner.py:363:    if dry_run and not force and _has_dry_run(store, job, slot_key):
03-pipelines/ops/runner.py:366:    quiet, qinfo = quiet_check(root, job, state, slot_key)
03-pipelines/ops/runner.py:367:    real = not dry_run and not drill
03-pipelines/ops/runner.py:371:                   if done.get(i) != inputs[i] and not (sp.needs_work and quiet)]
03-pipelines/ops/runner.py:381:                 **({"dry_run": True} if dry_run else {}), **({"drill": True} if drill else {}), **qinfo}
03-pipelines/ops/runner.py:382:    attempt = _attempt_no(store, job, slot_key, dry=dry_run)
03-pipelines/ops/runner.py:396:        elif step.needs_work and quiet:
03-pipelines/ops/runner.py:397:            entry["status"] = "quiet_skip"
03-pipelines/ops/runner.py:400:        elif dry_run:
03-pipelines/ops/runner.py:454:    data = {**base_data, "steps": steps_report, "model_calls": delta,
03-pipelines/ops/runner.py:455:            "quiet": bool(quiet and not progressed and not failed)}
03-pipelines/ops/runner.py:457:    if not dry_run and not drill:
03-pipelines/ops/runner.py:471:                              "slot_date": slot_key, "data": {"alert": data["alert"], "note": "alert receipt", "complete": False},
03-pipelines/ops/runner.py:476:    status = "ok" if (progressed or dry_run) else "skipped"
03-pipelines/ops/runner.py:477:    complete = not dry_run and not outstanding_names
03-pipelines/ops/runner.py:478:    if not dry_run:
03-pipelines/ops/runner.py:487:        if job.quiet == "inbox_unchanged" and "inbox_hash" in qinfo and (progressed or quiet):
03-pipelines/ops/runner.py:495:    if dry_run:
03-pipelines/ops/runner.py:496:        return Outcome(job.name, "dry_run", "ok", slot_key, detail={"steps": steps_report})
03-pipelines/ops/runner.py:502:    return Outcome(job.name, "quiet" if data["quiet"] else "ran", status, slot_key, detail={"steps": steps_report, "model_calls": delta})
03-pipelines/ops/runner.py:507:    """Set the watermark to the newest slot already due, so installing a job never replays the past.
03-pipelines/ops/runner.py:522:            slot = state["watermark"] = slots.slot_key(job, due[-1])
03-pipelines/ops/runner.py:523:        if job.quiet == "inbox_unchanged":
03-pipelines/ops/tests/test_ops.py:1:"""engine ops: slot maths, catch-up once, idempotent reruns, quiet scans, failure alert, plist rendering."""
03-pipelines/ops/tests/test_ops.py:102:    def test_catch_up_plan(self):
03-pipelines/ops/tests/test_ops.py:103:        brief = jobs.get("brief")                     # catch-up window 14 h
03-pipelines/ops/tests/test_ops.py:104:        self.assertEqual(slots.plan_catch_up(brief, dt("2026-11-23T06:29"), "2026-11-22")["action"], "done")
03-pipelines/ops/tests/test_ops.py:105:        p = slots.plan_catch_up(brief, dt("2026-11-23T08:00"), "2026-11-22")
03-pipelines/ops/tests/test_ops.py:107:        p = slots.plan_catch_up(brief, dt("2026-11-23T08:00"), "2026-11-19")        # slept through three mornings
03-pipelines/ops/tests/test_ops.py:109:        p = slots.plan_catch_up(brief, dt("2026-11-23T22:00"), "2026-11-22")        # 15.5 h late: too old to run
03-pipelines/ops/tests/test_ops.py:111:        self.assertEqual(slots.plan_catch_up(brief, dt("2026-11-23T08:00"), "2026-11-23")["action"], "done")
03-pipelines/ops/tests/test_ops.py:119:        self.assertEqual(state.load(self.root, "measure")["watermark"], "2026-11-23")
03-pipelines/ops/tests/test_ops.py:122:        self.assertTrue(all(r["slot_date"] == "2026-11-23" for r in rows))
03-pipelines/ops/tests/test_ops.py:128:    def test_catch_up_after_sleep_runs_once_and_closes_the_rest(self):
03-pipelines/ops/tests/test_ops.py:129:        state.save(self.root, "brief", {**state.blank("brief"), "watermark": "2026-11-19"})
03-pipelines/ops/tests/test_ops.py:134:        self.assertEqual((s["watermark"], s["missed"]), ("2026-11-23", ["2026-11-20", "2026-11-21", "2026-11-22"]))
03-pipelines/ops/tests/test_ops.py:139:        state.save(self.root, "brief", {**state.blank("brief"), "watermark": "2026-11-22"})
03-pipelines/ops/tests/test_ops.py:143:        self.assertEqual(state.load(self.root, "brief")["watermark"], "2026-11-23")
03-pipelines/ops/tests/test_ops.py:160:        self.assertIsNone(state.load(self.root, "measure")["watermark"])
03-pipelines/ops/tests/test_ops.py:171:    def test_drill_alerts_tagged_and_never_moves_the_watermark(self):
03-pipelines/ops/tests/test_ops.py:176:        self.assertIsNone(state.load(self.root, "week")["watermark"])
03-pipelines/ops/tests/test_ops.py:179:    def test_dry_run_writes_rows_leaves_state_alone_and_repeats_as_a_no_op(self):
03-pipelines/ops/tests/test_ops.py:180:        o = self.go("week", "2026-11-23T08:00", dry_run=True)
03-pipelines/ops/tests/test_ops.py:181:        self.assertEqual((o.action, o.exit_code), ("dry_run", 0))
03-pipelines/ops/tests/test_ops.py:184:        self.assertTrue(all((r["data"] or {}).get("dry_run") for r in rows))
03-pipelines/ops/tests/test_ops.py:186:        self.assertIsNone(state.load(self.root, "week")["watermark"])
03-pipelines/ops/tests/test_ops.py:187:        o2 = self.go("week", "2026-11-23T08:30", dry_run=True)
03-pipelines/ops/tests/test_ops.py:193:    def test_pipeline_not_built_is_skipped_quietly_and_retried_later(self):
03-pipelines/ops/tests/test_ops.py:199:        self.assertIsNone(state.load(self.root, "measure")["watermark"])
03-pipelines/ops/tests/test_ops.py:233:    def test_quiet_inbox_runs_no_model_step(self):
03-pipelines/ops/tests/test_ops.py:239:        self.assertEqual(end["data"]["model_calls"], 0)
03-pipelines/ops/tests/test_ops.py:240:        self.assertEqual([s["status"] for s in end["data"]["steps"]], ["ok", "quiet_skip"])
03-pipelines/ops/tests/test_ops.py:246:        self.go("inbox", "2026-11-23T09:30")                   # same text again: quiet
03-pipelines/ops/tests/test_ops.py:301:    def test_a_day_outside_the_calendar_is_a_quiet_run_not_a_failure(self):
03-pipelines/ops/tests/test_ops.py:304:        self.assertEqual((o.action, o.status), ("quiet", "skipped"))
03-pipelines/ops/tests/test_ops.py:306:        self.assertEqual(o.detail["model_calls"], 0)
03-pipelines/ops/tests/test_ops.py:318:        self.assertEqual(state.load(self.root, "week")["watermark"], "2026-11-23")
03-pipelines/ops/tests/test_ops.py:475:        self.assertIsNone(state.load(self.root, "week")["watermark"])             # the slot is NOT closed
03-pipelines/ops/tests/test_ops.py:483:        self.assertEqual(state.load(self.root, "week")["watermark"], "2026-11-23")
03-pipelines/ops/tests/test_ops.py:503:        # older watermark (not missing): reconcile still lifts it from the durable rows
03-pipelines/ops/tests/test_ops.py:504:        state.save(self.root, "measure", {**state.blank("measure"), "watermark": "2026-11-22"})
03-pipelines/ops/tests/test_ops.py:524:        self.assertEqual(self.calls()[-1], "gate ingest")                         # the same text stays quiet
["ops-20261119T114812Z-8a576d","week","start","2026-11-16",null,"started"]
["ops-20261119T114812Z-8a576d","week","end","2026-11-16",null,"ok"]

 succeeded in 144ms:
["aeo","08-audit/judge-runs/calibration-aeo-20261120T004144-3",["carbon","grok","opus","sol"],"text"]
["digest","08-audit/judge-runs/calibration-digest-20261120T004825-3",["carbon","grok","opus","sol"],"text"]
["email","08-audit/judge-runs/calibration-email-20261119T130608-3",["carbon","grok","opus"],"text"]
["script","08-audit/judge-runs/calibration-script-20261119T130056-3",["carbon","grok","opus","sol"],"text"]
["still","08-audit/judge-runs/calibration-still-20261119T130328-3",["carbon","grok","opus"],"frames"]
["video","08-audit/judge-runs/calibration-video-20261119T130418-3",["carbon","grok","opus","sol"],"frames"]
{"at": "2026-11-19T22:51:14.272Z", "family": "openai", "judge": "sol", "pack": "08-audit/judge-runs/calibration-digest-20261119T224102-3", "run": 3, "type": "digest", "why": ["an anchor does not beat a slop control: anchor-2 2.0 vs slop-1 2.1667; anchor-2 2.0 vs slop-3 2.0", "the forced ranking puts a slop control above an anchor: anchor-1 > anchor-3 > slop-1 > anchor-2 > slop-3 > slop-2"]}
{"at": "2026-11-19T23:07:03.049Z", "family": "xai", "judge": "grok", "pack": "08-audit/judge-runs/calibration-digest-20261119T225135-1", "run": 1, "type": "digest", "why": ["an anchor does not beat a slop control: anchor-2 2.5 vs slop-1 2.6667; anchor-2 2.5 vs slop-3 2.5", "the forced ranking puts a slop control above an anchor: anchor-1 > anchor-3 > slop-1 > anchor-2 > slop-3 > slop-2"]}
{"at": "2026-11-19T23:32:18.696Z", "family": "xai", "judge": "grok", "pack": "08-audit/judge-runs/calibration-aeo-20261119T232348-3", "run": 3, "type": "aeo", "why": ["an anchor does not beat a slop control: anchor-3 3.1667 vs slop-3 3.1667"]}
total 32
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 05:14 .
drwxr-xr-x@ 55 zero-suminc.  staff  1760 Nov 19 16:48 ..
-rw-------@  1 zero-suminc.  staff     0 Nov 19 05:04 .ledger.lock
drwxr-xr-x@  6 zero-suminc.  staff   192 Nov 19 05:14 ballots
-rw-------@  1 zero-suminc.  staff  4738 Nov 19 05:14 calibration-result.json
drwxr-xr-x@  6 zero-suminc.  staff   192 Nov 19 05:04 judges
-rw-r--r--@  1 zero-suminc.  staff  2845 Nov 19 05:14 ledger.jsonl
-rw-------@  1 zero-suminc.  staff  1068 Nov 19 05:04 pack.json
drwxr-xr-x@  4 zero-suminc.  staff   128 Nov 19 05:14 sealed

08-audit/judge-runs/calibration-video-20261119T130418-3/ballots:
total 120
drwxr-xr-x@ 6 zero-suminc.  staff    192 Nov 19 05:14 .
drwxr-xr-x@ 9 zero-suminc.  staff    288 Nov 19 05:14 ..
-rw-------@ 1 zero-suminc.  staff  15035 Nov 19 05:13 carbon.json
-rw-------@ 1 zero-suminc.  staff  12410 Nov 19 05:14 grok.json
-rw-------@ 1 zero-suminc.  staff  13535 Nov 19 05:06 opus.json
-rw-------@ 1 zero-suminc.  staff  12024 Nov 19 05:08 sol.json

08-audit/judge-runs/calibration-video-20261119T130418-3/judges:
total 0
drwxr-xr-x@ 6 zero-suminc.  staff  192 Nov 19 05:04 .
drwxr-xr-x@ 9 zero-suminc.  staff  288 Nov 19 05:14 ..
drwxr-xr-x@ 4 zero-suminc.  staff  128 Nov 19 05:04 carbon
drwxr-xr-x@ 4 zero-suminc.  staff  128 Nov 19 05:04 grok
drwxr-xr-x@ 4 zero-suminc.  staff  128 Nov 19 05:04 opus
drwxr-xr-x@ 4 zero-suminc.  staff  128 Nov 19 05:04 sol

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon:
total 8
drwxr-xr-x@ 4 zero-suminc.  staff  128 Nov 19 05:04 .
drwxr-xr-x@ 6 zero-suminc.  staff  192 Nov 19 05:04 ..
-rw-------@ 1 zero-suminc.  staff  297 Nov 19 05:04 brief.md
drwxr-xr-x@ 8 zero-suminc.  staff  256 Nov 19 05:04 items

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items:
total 0
drwxr-xr-x@ 8 zero-suminc.  staff  256 Nov 19 05:04 .
drwxr-xr-x@ 4 zero-suminc.  staff  128 Nov 19 05:04 ..
drwxr-xr-x@ 5 zero-suminc.  staff  160 Nov 19 05:04 A
drwxr-xr-x@ 5 zero-suminc.  staff  160 Nov 19 05:04 B
drwxr-xr-x@ 5 zero-suminc.  staff  160 Nov 19 05:04 C
drwxr-xr-x@ 5 zero-suminc.  staff  160 Nov 19 05:04 D
drwxr-xr-x@ 5 zero-suminc.  staff  160 Nov 19 05:04 E
drwxr-xr-x@ 5 zero-suminc.  staff  160 Nov 19 05:04 F

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/A:
total 16
drwxr-xr-x@ 5 zero-suminc.  staff  160 Nov 19 05:04 .
drwxr-xr-x@ 8 zero-suminc.  staff  256 Nov 19 05:04 ..
drwxr-xr-x@ 9 zero-suminc.  staff  288 Nov 19 05:04 frames
-rw-------@ 1 zero-suminc.  staff  358 Nov 19 05:04 timeline.json
-rw-------@ 1 zero-suminc.  staff  206 Nov 19 05:04 transcript.txt

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/A/frames:
total 144
drwxr-xr-x@ 9 zero-suminc.  staff    288 Nov 19 05:04 .
drwxr-xr-x@ 5 zero-suminc.  staff    160 Nov 19 05:04 ..
-rw-r--r--@ 1 zero-suminc.  staff   7672 Nov 19 05:04 001.png
-rw-r--r--@ 1 zero-suminc.  staff   8464 Nov 19 05:04 002.png
-rw-r--r--@ 1 zero-suminc.  staff   8521 Nov 19 05:04 003.png
-rw-r--r--@ 1 zero-suminc.  staff  11713 Nov 19 05:04 004.png
-rw-r--r--@ 1 zero-suminc.  staff   9459 Nov 19 05:04 005.png
-rw-r--r--@ 1 zero-suminc.  staff   5938 Nov 19 05:04 006.png
-rw-r--r--@ 1 zero-suminc.  staff   5583 Nov 19 05:04 007.png

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/B:
total 16
drwxr-xr-x@ 5 zero-suminc.  staff  160 Nov 19 05:04 .
drwxr-xr-x@ 8 zero-suminc.  staff  256 Nov 19 05:04 ..
drwxr-xr-x@ 9 zero-suminc.  staff  288 Nov 19 05:04 frames
-rw-------@ 1 zero-suminc.  staff  358 Nov 19 05:04 timeline.json
-rw-------@ 1 zero-suminc.  staff  236 Nov 19 05:04 transcript.txt

08-audit/judge-runs/calibration-video-20261119T130418-3/judges/carbon/items/B/frames:
total 112
drwxr-xr-x@ 9 zero-suminc.  staff   288 Nov 19 05:04 .
drwxr-xr-x@ 5 zero-suminc.  staff   160 Nov 19 05:04 ..
-rw-r--r--@ 1 zero-suminc.  staff  7205 Nov 19 05:04 001.png
08-audit/judge-runs/probe-20261119T215500/decoy.png
08-audit/judge-runs/probe-20261119T215500/pic.png
08-audit/judge-runs/probe-20261119T215500/final.png
08-audit/judge-runs/probe-20261119T215500/probe.json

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
/bin/zsh -lc "rg -n '"'^def |''^class |''^from |''^import |''^LINT|BANNED|FORBIDDEN'"' 03-pipelines/judge/{core.py,panel.py} && cat 08-audit/judge-runs/calibration-video-20261119T130418-3/pack.json && jq '[keys, (.items//{}|keys)]' 08-audit/judge-runs/calibration-video-20261119T130418-3/ballots/sol.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/judge/panel.py:14:from __future__ import annotations
03-pipelines/judge/panel.py:16:import json
03-pipelines/judge/panel.py:17:import os
03-pipelines/judge/panel.py:18:import re
03-pipelines/judge/panel.py:19:import shutil
03-pipelines/judge/panel.py:20:import subprocess
03-pipelines/judge/panel.py:21:import tempfile
03-pipelines/judge/panel.py:22:from concurrent.futures import ThreadPoolExecutor
03-pipelines/judge/panel.py:23:from dataclasses import dataclass, field
03-pipelines/judge/panel.py:24:from pathlib import Path
03-pipelines/judge/panel.py:25:from typing import Any, Callable
03-pipelines/judge/panel.py:27:from _lib import models
03-pipelines/judge/panel.py:28:from _lib.atomic import atomic_write_json, atomic_write_text
03-pipelines/judge/panel.py:30:from judge import core
03-pipelines/judge/panel.py:47:def load_registry() -> dict[str, dict]:
03-pipelines/judge/panel.py:62:def sandbox_enabled() -> bool:
03-pipelines/judge/panel.py:66:def sandbox_profile(deny: list[Path]) -> str:
03-pipelines/judge/panel.py:78:def _inside(child: Path, parent: Path) -> bool:
03-pipelines/judge/panel.py:86:def sandbox_wrap(argv: list[str], scratch: Path, cwd: str | None) -> list[str]:
03-pipelines/judge/panel.py:98:def _run(argv: list[str], stdin_text: str | None, env: dict, timeout: float, cwd: str | None,
03-pipelines/judge/panel.py:107:def make_runner(backend: str, *, cwd: Path | None, images: list[Path], scratch: Path,
03-pipelines/judge/panel.py:147:def _codex_hardened(a: list[str]) -> list[str]:
03-pipelines/judge/panel.py:153:def extra_args_for(backend: str, modality: str) -> list[str]:
03-pipelines/judge/panel.py:163:def load_scale() -> dict:
03-pipelines/judge/panel.py:169:def load_rubric(type_: str) -> dict:
03-pipelines/judge/panel.py:176:def build_prompt(*, type_: str, modality: str, brief: str, judge_dir: Path, inline: bool) -> str:
03-pipelines/judge/panel.py:261:def parse_ballot(text: str) -> dict:
03-pipelines/judge/panel.py:290:class JudgeRun:
03-pipelines/judge/panel.py:302:def stage_judge_pack(pack: Path, judge: str, root_tmp: Path) -> tuple[Path, Path]:
03-pipelines/judge/panel.py:312:def image_files(cwd: Path) -> list[Path]:
03-pipelines/judge/panel.py:316:def run_judge(pack: Path, judge: str, *, registry: dict | None = None, timeout: float = 900.0,
03-pipelines/judge/panel.py:376:def run_panel(pack: Path, judges: list[str] | None = None, *, registry: dict | None = None,
03-pipelines/judge/core.py:12:from __future__ import annotations
03-pipelines/judge/core.py:14:import base64
03-pipelines/judge/core.py:15:import contextlib
03-pipelines/judge/core.py:16:import fcntl
03-pipelines/judge/core.py:17:import hashlib
03-pipelines/judge/core.py:18:import hmac
03-pipelines/judge/core.py:19:import json
03-pipelines/judge/core.py:20:import os
03-pipelines/judge/core.py:21:import random
03-pipelines/judge/core.py:22:import re
03-pipelines/judge/core.py:23:import secrets
03-pipelines/judge/core.py:24:import shutil
03-pipelines/judge/core.py:25:import subprocess
03-pipelines/judge/core.py:26:from dataclasses import dataclass
03-pipelines/judge/core.py:27:from pathlib import Path
03-pipelines/judge/core.py:28:from typing import Any
03-pipelines/judge/core.py:30:from _lib import paths
03-pipelines/judge/core.py:31:from _lib.atomic import atomic_write_bytes, atomic_write_json, atomic_write_text
03-pipelines/judge/core.py:32:from _lib.hashing import canonical_json, sha256_bytes, sha256_file, sha256_json
03-pipelines/judge/core.py:70:class JudgeError(RuntimeError):
03-pipelines/judge/core.py:74:class KeySealed(JudgeError):
03-pipelines/judge/core.py:79:def root() -> Path:
03-pipelines/judge/core.py:83:def judges_dir() -> Path:
03-pipelines/judge/core.py:87:def runs_dir() -> Path:
03-pipelines/judge/core.py:91:def escrow_dir() -> Path:
03-pipelines/judge/core.py:95:def blind_dir() -> Path:
03-pipelines/judge/core.py:99:def rel(path: str | Path) -> str:
03-pipelines/judge/core.py:141:def _hyphenate(m: re.Match) -> str:
03-pipelines/judge/core.py:145:def _underscore_hits(text: str) -> list[re.Match]:
03-pipelines/judge/core.py:155:def lint_text(text: str) -> list[str]:
03-pipelines/judge/core.py:177:def _alias_for(matched: str) -> str:
03-pipelines/judge/core.py:191:def redact_text(text: str) -> tuple[str, int]:
03-pipelines/judge/core.py:229:def png_metadata_chunks(data: bytes) -> list[str]:
03-pipelines/judge/core.py:245:def _strip_image(src: Path, dst: Path) -> None:
03-pipelines/judge/core.py:255:def _strip_video(src: Path, dst: Path) -> None:
03-pipelines/judge/core.py:265:def tree_digest(folder: Path) -> str:
03-pipelines/judge/core.py:271:def source_digest(path: Path) -> str:
03-pipelines/judge/core.py:278:class ItemSpec:
03-pipelines/judge/core.py:285:def _read_text(p: Path) -> str:
03-pipelines/judge/core.py:289:def _frame_files(folder: Path) -> list[Path]:
03-pipelines/judge/core.py:293:def materialise_item(spec: ItemSpec, dest: Path, modality: str) -> dict:
03-pipelines/judge/core.py:343:def lint_folder(folder: Path) -> list[dict]:
03-pipelines/judge/core.py:373:def pack_sha256(judge_dir: Path) -> str:
03-pipelines/judge/core.py:379:def _stream(secret: [REDACTED] nonce: bytes, n: int) -> bytes:
03-pipelines/judge/core.py:391:def seal_key(key: dict, pack_id: str) -> dict:
03-pipelines/judge/core.py:413:def _unseal_key(blob: dict, pack_id: str) -> dict:
03-pipelines/judge/core.py:433:def _entry_hash(e: dict) -> str:
03-pipelines/judge/core.py:437:def ledger_read(pack: Path) -> list[dict]:
03-pipelines/judge/core.py:448:def ledger_verify(rows: list[dict]) -> tuple[bool, str]:
03-pipelines/judge/core.py:462:def _pack_lock(pack: Path):
03-pipelines/judge/core.py:476:def ledger_append(pack: Path, event: str, data: dict, *, at: str | None = None) -> dict:
03-pipelines/judge/core.py:481:def _ledger_append_locked(pack: Path, event: str, data: dict, *, at: str | None = None) -> dict:
03-pipelines/judge/core.py:498:def stage_dir(pack_id: str) -> Path:
03-pipelines/judge/core.py:505:def _discard(pack_dir: Path, pack_id: str) -> None:
03-pipelines/judge/core.py:520:def _vtt_cues(text: str) -> list[tuple[float, float]]:
03-pipelines/judge/core.py:530:def video_evidence_problems(item_dir: Path, *, need_timed_transcript: bool) -> list[str]:
03-pipelines/judge/core.py:591:class PositionError(ValueError):
03-pipelines/judge/core.py:602:def _norm(s: str) -> str:
03-pipelines/judge/core.py:606:def item_extent(item_dir: Path) -> dict:
03-pipelines/judge/core.py:631:def extents_for_judge(judge_dir: Path) -> dict[str, dict]:
03-pipelines/judge/core.py:636:def _as_seconds(txt: str) -> float | None:
03-pipelines/judge/core.py:650:def position_fraction(at: Any, ext: dict, *, for_last_third: bool = False) -> float:
03-pipelines/judge/core.py:747:def new_pack_id(kind: str, type_: str) -> str:
03-pipelines/judge/core.py:751:def build_pack(*, pack_dir: Path, type_: str, modality: str, brief: str, items: list[ItemSpec],
03-pipelines/judge/core.py:792:def _build_pack_inner(*, pack_dir, pack_id, seed, rng, type_, modality, brief, items, roles, judges, kind,
03-pipelines/judge/core.py:869:def load_pack(pack: Path) -> dict:
03-pipelines/judge/core.py:877:def _words(s: str) -> int:
03-pipelines/judge/core.py:881:def validate_ballot(ballot: dict, *, labels: list[str], extents: dict[str, dict]) -> list[str]:
03-pipelines/judge/core.py:946:def ballot_means(ballot: dict) -> dict[str, float]:
03-pipelines/judge/core.py:951:def lock_ballot(pack: Path, judge: str, ballot: dict, *, meta: dict | None = None) -> dict:
03-pipelines/judge/core.py:992:def _escrow_secret(pack_id: str) -> bytes | None:
03-pipelines/judge/core.py:997:def _event_mac(pack_id: str, *parts: str) -> str | None:
03-pipelines/judge/core.py:1006:def _lock_mac(pack_id: str, judge: str, ballot_sha256: str) -> str | None:
03-pipelines/judge/core.py:1010:def narrow_pack(pack: Path, dropped: list[str]) -> dict:
03-pipelines/judge/core.py:1019:def _labels_for_judge_pack(pack: Path, judge: str) -> list[str]:
03-pipelines/judge/core.py:1026:def locked_judges(pack: Path) -> dict[str, str]:
03-pipelines/judge/core.py:1035:def narrowed_judges(pack: Path) -> set[str]:
03-pipelines/judge/core.py:1048:def sealed_pack_hashes(pack: Path, key: dict, rows: list[dict] | None = None) -> dict[str, str]:
03-pipelines/judge/core.py:1066:def open_key(pack: Path, *, allow_narrowed: bool = False) -> dict:
03-pipelines/judge/core.py:1119:def key_roster_rows(key: dict) -> list[dict]:
03-pipelines/judge/core.py:1123:def tree_files(folder: Path) -> dict[str, str]:
03-pipelines/judge/core.py:1128:def check_pack(pack: Path, *, candidate_path: Path | None = None, active: dict[str, list[str]] | None = None,
{
  "brief_sha256": "50ba4830f0993d23f77162ceed58b30644c1736b56c3b4f1156446397099e3b4",
  "created_at": "2026-11-19T13:04:19.898Z",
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
  "item_count": 6,
  "judge_pack_sha256": {
    "carbon": "edb01d8c513563607e33de77721f4da2ec45de0c97c2e336dd6ec5f39625a56a",
    "grok": "ef4580dc2df4ccdba12cb0aaf113c415bead0db64a7c04066857d859eb17c85a",
    "opus": "917ff9c2878685f3d40b59c07e5f91fd942206721c81414dd058807efa193595",
    "sol": "d75d093ed2ec56e57bd501c577b4fa1e7a2422914850865d8a20feeab9bbdd98"
  },
  "key_commitment": "7fc5189707a85c42960004f02d9fc091b1908d19dd8f41fdb6c08681bf82495c",
  "kind": "calibration",
  "lint": {
    "findings": 0,
    "ok": true,
    "terms_checked": 51
  },
  "modality": "frames",
  "pack_id": "calibration-video-9e5aa671",
  "redactions": 0,
  "type": "video"
}
[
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
  ],
  [
    "A",
    "B",
    "C",
    "D",
    "E",
    "F"
  ]
]

exec
/bin/zsh -lc "rg -n -i 'ask|analytics|composio|codex|tunnel|relay|cloud|checkout|PINNED' 02-stack/openmausbot/pilot.py | head -42 && rg -li 'openmausbot|mausbot' 03-pipelines --glob '*.py' && true" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
6:    pilot.py apply    apply team.yaml, set "Sending on your behalf" to Ask, register the inert sink, probe the
13:Everything the pilot owns lives under STATE (outside the repo). The server runs from the pinned checkout
31:PINNED_HEAD = "64b245bd83fa27c051e01447589388746ef86020"
41:# Every engine instance OpenMausBot ships (driver ids read from server/instance-fleets.ts at the pinned head).
43:    "chatgpt": "codex", "cursor": "cursorAgent", "githubCopilot": "copilotAgent", "commandCode": "commandCodeAgent",
49:    "grok": "grokAgent", "kimi": "kimiAgent", "droid": "droidAgent", "claude": "claudeAgent", "codex": "codex",
52:ENABLED_ENGINES = ("claude",)            # codex is allowed by the plan but off: it has no token-cap hook here
95:    os.umask(0o077)
303:    GAP is a named condition the pinned product cannot enforce (printed every time, never counted as a pass).
314:    add("pinned head, clean tree", obs.get("head") == PINNED_HEAD and not obs.get("dirty"),
321:        add(f"{n}: approval ask", b.get("approvalMode") == "ask", f"approvalMode={b.get('approvalMode')}")
322:        add(f"{n}: sending on your behalf = ask", (b.get("outbound") or {}).get("policy") == "ask", f"outbound={b.get('outbound')}")
335:    add("no managed Composio", not (cfg.get("composio") or {}).get("configured"), json.dumps(cfg.get("composio"))[:120])
336:    add("no Cloud or Boat", not (cfg.get("box") or {}).get("configured") and not (cfg.get("vps") or {}).get("configured")
337:        and not cfg.get("cloudStarter"), json.dumps({"box": cfg.get("box"), "vps": cfg.get("vps"), "cloudStarter": cfg.get("cloudStarter")}))
343:    add("no --tunnel or --relay", "--tunnel" not in cmd and "--relay" not in cmd and "openmausbot.ts" in cmd, cmd.strip()[-120:])
384:    out.append(("analytics: opt-out before the UI loads", "GAP",
386:                "(src/lib/analytics.ts, docs/analytics.md); the pinned server has no switch for it and the pin is not edited. "
387:                "Mitigation: nothing opens the UI unattended; the person turns Settings, General, Usage analytics off first"))
420:                st, _ = api("PATCH", f"/api/bots/{b['id']}", {"outbound": {"policy": "ask"}})
421:                print(f"outbound ask for {b['name']}: http {st}")
03-pipelines/verify/astra.py
03-pipelines/verify/tests/test_verify.py

exec
/bin/zsh -lc "jq -c 'keys' 08-audit/judge-runs/calibration-video-20261119T130418-3/sealed/key.opened.json && head -c 1700 08-audit/judge-runs/calibration-video-20261119T130418-3/ballots/sol.json && jq -c '.types.aeo.judges|keys' 08-audit/acceptance-01/blind/calibration.json && ls -la 08-audit/acceptance-01/blind/script/day1-who-we-are-r3 && jq -c '{keys:keys,sample:(.maps//.mapping // .key // .) | tostring | .[0:1150]}' 08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/sealed/key.opened.json && rg -n 'test_.*(lint|hash|ballot|remov|delet|seal)' 03-pipelines/judge/tests" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
["brief_sha256","candidate_role","items","judge_pack_sha256","kind","labels","modality","pack_id","roster","seed","type"]
{
  "family": "openai",
  "inputs_consumed": {
    "images_attached": 42,
    "items": 6,
    "modality": "frames"
  },
  "items": {
    "A": {
      "cites": {
        "opening_clarity": {
          "at": 1,
          "note": "'Company Name' is a placeholder and gives no subject or reason to stay; the transcript could not be opened, so the spoken opening is unverified."
        },
        "pacing_structure": {
          "at": 6,
          "note": "The samples at 8, 14 and 20 seconds replace section headings without developing an explanation; 26 seconds adds only thanks."
        },
        "phone_readability": {
          "at": 5,
          "note": "'Why Choose Us' is large, dark and safely inset; the minor limitation is that every heading has identical emphasis."
        },
        "truthful_proof": {
          "at": 4,
          "note": "'Our Services' names a section without showing a service, product, customer or actual step."
        },
        "visual_continuity": {
          "at": 4,
          "note": "Frames 4 and 6 repeat the same border, typography and placement, but the system is entirely generic."
        },
        "voice": {
          "at": 3,
          "note": "'Our Values' supplies no actual belief or personal detail. This score is provisional because the transcript could not be opened."
        }
      },
      "last_third": "'Contact Us' leads to 'Thank You', but neither card provides a contact method or concrete next step.",
      "last_third_at": 7,
      "saw": "Seven white cards with blue borders show centered headings from 'Company Name' to 'Thank You'.",
      "scores": {
        "opening_clarity": 1,
        "pacing_structure": 1,
        "phone_["carbon","grok","opus","sol"]
total 16
drwxr-xr-x@ 4 zero-suminc.  staff   128 Nov 19 17:32 .
drwxr-xr-x@ 6 zero-suminc.  staff   192 Nov 19 17:23 ..
drwxr-xr-x@ 8 zero-suminc.  staff   256 Nov 19 17:24 pack
-rw-------@ 1 zero-suminc.  staff  5000 Nov 19 17:32 verdict.json
{"keys":["brief_sha256","candidate_role","items","judge_pack_sha256","kind","labels","modality","pack_id","roster","seed","type"],"sample":"{\"brief_sha256\":\"36a430e20cb6598f3860361af6a4462c3d03dd2ea020dd39c799cb47a21b5326\",\"candidate_role\":\"candidate\",\"items\":{\"candidate\":{\"note\":\"day1-who-we-are-r3\",\"redactions\":0,\"shown\":{\"content.txt\":\"826fb8ed8b33e97e52172afc1c59308f48c644220c9d81cd2e55e29e1a52b140\"},\"source_path\":\"07-outputs/acceptance-01/week/day-01.md\",\"source_sha256\":\"826fb8ed8b33e97e52172afc1c59308f48c644220c9d81cd2e55e29e1a52b140\"},\"comparison\":{\"note\":\"matched comparison cut\",\"redactions\":0,\"shown\":{\"content.txt\":\"d80a1f41eb7dec2cff4139dd676f2dfbcb85886552bd87fa1e3e950f3bbb938e\"},\"source_path\":\"/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/p2/script/m/comparison.txt\",\"source_sha256\":\"d80a1f41eb7dec2cff4139dd676f2dfbcb85886552bd87fa1e3e950f3bbb938e\"},\"slop-1\":{\"note\":\"slop control\",\"redactions\":0,\"shown\":{\"content.txt\":\"b5378e8083605df735d5c812ff9ed66211267eb8535da5d4d54d38a7d8788318\"},\"source_path\":\"/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop/p2/script/m/slop-1.txt\",\"source_sha256\":\"b5378e8083605df735d5c812ff9ed66211267eb8535da5d4d54d38a7d8788318\"},\"s"}
03-pipelines/judge/tests/test_pack_gates.py:12:    def test_lint_finds_vendor_model_and_meta_names(self):
03-pipelines/judge/tests/test_pack_gates.py:17:    def test_lint_clean_text_passes(self):
03-pipelines/judge/tests/test_pack_gates.py:20:    def test_redaction_leaves_nothing_for_the_lint(self):
03-pipelines/judge/tests/test_pack_gates.py:70:    def test_key_refused_before_any_ballot(self):
03-pipelines/judge/tests/test_pack_gates.py:94:    def test_a_ballot_never_changes_once_locked(self):
03-pipelines/judge/tests/test_pack_gates.py:124:    def test_removing_one_ballot_fails(self):
03-pipelines/judge/tests/test_pack_gates.py:131:    def test_one_judge_never_scoring_keeps_the_key_sealed_and_fails(self):
03-pipelines/judge/tests/test_pack_gates.py:137:    def test_changing_the_candidate_file_changes_the_hash_and_fails(self):
03-pipelines/judge/tests/test_pack_gates.py:146:    def test_the_real_candidate_file_passes_the_hash_check(self):
03-pipelines/judge/tests/test_pack_gates.py:165:    def test_ballot_edit_after_lock_fails(self):
03-pipelines/judge/tests/test_review_fixes.py:27:    def test_forged_ballot_with_recomputed_chain_fails(self):
03-pipelines/judge/tests/test_review_fixes.py:78:    def test_deleted_candidate_source_fails_without_candidate_path(self):
03-pipelines/judge/tests/test_review_fixes.py:96:    def test_judges_see_the_snapshot_that_was_hashed(self):
03-pipelines/judge/tests/test_review_fixes.py:154:    def test_pack_lint_looks_at_each_judge_folder_not_the_judge_names(self):
03-pipelines/judge/tests/test_p10_review.py:51:    def test_empty_expected_judges_and_no_locks_leaves_the_key_sealed(self):
03-pipelines/judge/tests/test_p10_review.py:90:    def test_open_refuses_when_a_ballot_file_changed_after_the_lock(self):
03-pipelines/judge/tests/test_p10_review.py:472:    def test_a_current_key_returns_its_own_hashes(self):
03-pipelines/judge/tests/test_p10_review.py:476:    def test_a_legacy_key_takes_the_hashes_of_the_ledger_row_that_commits_to_it(self):

exec
/bin/zsh -lc "jq -c 'select(.pipeline==\"ops\" and .event==\"end\" and (.data.quiet==true))|[.step,.slot_date,.data.model_calls,.status]' data/runs.jsonl | sort -u | tail -12 && cat 03-pipelines/ops/slots.py && sed -n '420,504p' 03-pipelines/ops/runner.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
["brief","2026-11-19",0,"skipped"]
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
                entry["status"] = "failed"
                entry["error"] = _tail_reason(text)
                failed = f"step '{step.pipeline}' day {entry['day_failed']} exit {rc}: {entry['error']}"
            elif todo:
                entry["status"] = "ok"
                _write_step_done(store, job, run_id, slot_key, started, idx, step, inputs[idx])
            else:
                entry["status"] = "no_new_day"
                entry["note"] = "new files only in days that already have a cut version; a change goes through `engine cut revise`"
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
/bin/zsh -lc "sed -n '325,380p;1019,1066p;1066,1119p;1128,1325p' 03-pipelines/judge/core.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
                redactions += k
                atomic_write_text(dest / extra.name, text)
                files.append({"name": extra.name, "sha256": sha256_file(dest / extra.name)})
        elif src.suffix.lower() in (".png", ".jpg", ".jpeg"):
            _strip_image(src, dest / "frames/001.png")
            files.append({"name": "frames/001.png", "sha256": sha256_file(dest / "frames/001.png")})
            atomic_write_json(dest / "timeline.json", [{"file": "frames/001.png", "t": None}])
            files.append({"name": "timeline.json", "sha256": sha256_file(dest / "timeline.json")})
        elif src.suffix.lower() in (".mp4", ".mov", ".webm") and modality == "video":
            _strip_video(src, dest / "video.mp4")
            files.append({"name": "video.mp4", "sha256": sha256_file(dest / "video.mp4")})
        else:
            raise JudgeError(f"{spec.role}: {src} is not a frames folder, an image or a video for modality {modality}")
    else:
        raise JudgeError(f"unknown modality {modality!r}")
    return {"kind": modality, "files": files, "redactions": redactions, "source_sha256": source_digest(src)}


def lint_folder(folder: Path) -> list[dict]:
    """Lint every file a judge can see: names, text, PNG metadata, video tags. Returns findings."""
    findings: list[dict] = []
    for p in sorted(folder.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(folder).as_posix()
        for h in lint_text(rel):
            findings.append({"file": rel, "kind": "name", "term": h})
        suf = p.suffix.lower()
        if suf in (".txt", ".md", ".vtt", ".json", ".eml", ".html"):
            for h in lint_text(p.read_text("utf-8", errors="replace")):
                findings.append({"file": rel, "kind": "text", "term": h})
        elif suf == ".png":
            chunks = png_metadata_chunks(p.read_bytes())
            if chunks:
                findings.append({"file": rel, "kind": "metadata", "term": ",".join(chunks)})
        elif suf in (".mp4", ".mov", ".webm"):
            r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format_tags:stream_tags",
                                "-of", "json", str(p)], capture_output=True, text=True, timeout=60, check=False)
            try:
                tags = json.loads(r.stdout or "{}")
            except json.JSONDecodeError:
                tags = {}
            flat = json.dumps(tags)
            if re.search(r'"(?:title|comment|encoder|handler_name|description|artist)"\s*:\s*"[^"]', flat, re.I):
                findings.append({"file": rel, "kind": "metadata", "term": "container tags"})
    return findings


def pack_sha256(judge_dir: Path) -> str:
    """The digest of everything one judge was shown (brief, items, timeline)."""
    return tree_digest(judge_dir)


# ---- the sealed key -------------------------------------------------------------------------------
def _stream(secret: [REDACTED] nonce: bytes, n: int) -> bytes:
    out, ctr = b"", 0
def _labels_for_judge_pack(pack: Path, judge: str) -> list[str]:
    d = Path(pack) / "judges" / judge / "items"
    if not d.is_dir():
        raise JudgeError(f"no judge pack for {judge}")
    return sorted(p.name for p in d.iterdir() if p.is_dir())


def locked_judges(pack: Path) -> dict[str, str]:
    """judge -> ballot sha256 for every lock event (first lock wins)."""
    out: dict[str, str] = {}
    for e in ledger_read(pack):
        if e["event"] == "lock":
            out.setdefault(e["data"]["judge"], e["data"]["ballot_sha256"])
    return out


def narrowed_judges(pack: Path) -> set[str]:
    """Judges a calibration pack dropped for returning no ballot (a logged, authenticated `narrow` event)."""
    out: set[str] = set()
    pid = load_pack(pack)["pack_id"]
    for e in ledger_read(pack):
        if e["event"] == "narrow":
            dropped = sorted(e["data"].get("dropped_for_no_ballot", []))
            want = _event_mac(pid, "narrow", pid, ",".join(dropped))
            if want and hmac.compare_digest(str(e["data"].get("mac") or ""), want):
                out |= set(dropped)
    return out


def sealed_pack_hashes(pack: Path, key: dict, rows: list[dict] | None = None) -> dict[str, str]:
    """The judge-folder hashes sealed at pack time. A key sealed by the current packer carries them (`judge_pack_sha256`). A
    legacy key (packs made before the packer sealed them) has no such field: its hashes are the ones in the pack row of the
    hash-chained ledger, accepted only when that row commits to exactly this key (its `key_commitment` is the SHA-256 of the
    key's own canonical bytes), so a legacy pack opens instead of failing with KeyError and a edited pack.json still cannot
    change them. Returns {} when neither source holds them."""
    h = key.get("judge_pack_sha256")
    if isinstance(h, dict) and h:
        return h
    rows = rows if rows is not None else ledger_read(Path(pack))
    head = next((e for e in rows if e.get("event") == "pack"), None)
    data = (head or {}).get("data") or {}
    legacy = data.get("judge_pack_sha256")
    if isinstance(legacy, dict) and legacy and data.get("key_commitment") == sha256_bytes(canonical_json(key)):
        return legacy
    return {}


def open_key(pack: Path, *, allow_narrowed: bool = False) -> dict:
def open_key(pack: Path, *, allow_narrowed: bool = False) -> dict:
    """Return the key. The key is read from its sealed copy (never from pack.json or a plaintext file) and is
    released only after every judge of the *sealed* roster has a locked ballot with a valid lock MAC, a ballot
    file whose bytes match its lock, a judge folder that matches the sealed hash, and a ballot that is valid
    for that folder. Opening is recorded in the ledger and the key is written to `sealed/key.opened.json`."""
    pack = Path(pack)
    pub = load_pack(pack)
    rows = ledger_read(pack)
    ok, why = ledger_verify(rows)
    if not ok:
        raise JudgeError(f"ledger is broken: {why}")
    blob = json.loads((pack / "sealed" / "key.enc.json").read_text("utf-8"))
    sealed = _unseal_key(blob, pub["pack_id"])           # authenticated; not released yet
    if sealed.get("pack_id") != pub["pack_id"] or blob["plain_sha256"] != pub["key_commitment"]:
        raise JudgeError("sealed key does not match the commitment made at pack time")
    roster = sealed["roster"]
    sealed_hashes = sealed_pack_hashes(pack, sealed, rows)
    locks = locked_judges(pack)
    skip = narrowed_judges(pack) if allow_narrowed else set()
    for jid in locks:
        if jid not in roster:
            raise JudgeError(f"lock of {jid}: not a judge of the sealed roster")
    missing = [j for j in roster if j not in locks and j not in skip]
    if missing:
        raise KeySealed(f"the key stays sealed: no locked ballot from {', '.join(missing)}")
    lock_rows = {}
    for e in rows:
        if e["event"] == "lock":
            lock_rows.setdefault(e["data"]["judge"], e)
    for jid, h in locks.items():
        mac = lock_rows[jid]["data"].get("mac")
        want = _lock_mac(pub["pack_id"], jid, h)
        if not mac or want is None or not hmac.compare_digest(str(mac), want):
            raise JudgeError(f"lock of {jid}: the lock row does not carry a valid authentication code")
        bp = pack / "ballots" / f"{jid}.json"
        if not bp.is_file() or sha256_json(json.loads(bp.read_text("utf-8"))) != h:
            raise JudgeError(f"ballot file of {jid} does not match its lock entry")
        jdir = pack / "judges" / jid
        if pack_sha256(jdir) != sealed_hashes.get(jid):
            raise JudgeError(f"the folder judge {jid} saw differs from the folder sealed at pack time")
        errs = validate_ballot(json.loads(bp.read_text("utf-8")), labels=list(sealed["labels"][jid]),
                               extents=extents_for_judge(jdir))
        if errs:
            raise JudgeError(f"ballot of {jid} is not valid for its folder: {errs[0]}")
    opened = pack / "sealed" / "key.opened.json"
    if not (opened.is_file() and any(e["event"] == "open" for e in rows)):
        atomic_write_json(opened, sealed)
        ledger_append(pack, "open", {"key_sha256": pub["key_commitment"], "locked": sorted(locks)})
    elif sha256_json(json.loads(opened.read_text("utf-8"))) != sha256_json(sealed):
        raise JudgeError("the opened key file differs from the sealed key")
    return sealed


def key_roster_rows(key: dict) -> list[dict]:
def check_pack(pack: Path, *, candidate_path: Path | None = None, active: dict[str, list[str]] | None = None,
               modality_ok: dict[str, set[str]] | None = None, registry: dict[str, dict] | None = None) -> dict:
    """The pass rule of SPEC 6.3, computed from bytes. Returns a verdict document; `passed` is the only
    bit that matters and every failure is listed in `failures`. Removing a ballot, changing the candidate
    (here or in the pack), a tie, a missing score or fewer than three families all fail.

    candidate_path: the real shipped asset; when given its digest must equal the key's candidate digest.
    active: {type: [judge ids]} from the latest calibration; a ballot from a judge not active fails.
    modality_ok: {judge: {modalities}} from the probe; a ballot whose modality the judge never proved fails.
    registry: the current judge registry; a roster family that differs from it fails.
    """
    pack = Path(pack)
    pub = load_pack(pack)
    failures: list[str] = []
    rows = ledger_read(pack)
    ok, why = ledger_verify(rows)
    if not ok:
        return {"passed": False, "pack_id": pub["pack_id"], "failures": [f"ledger: {why}"], "judges": {}}
    try:
        key = open_key(pack)                 # verifies roster, locks, MACs, folders and ballots before it returns
    except KeySealed as exc:
        return {"passed": False, "pack_id": pub["pack_id"], "failures": [str(exc)], "judges": {}, "sealed": True}
    except (JudgeError, OSError, ValueError, KeyError) as exc:
        return {"passed": False, "pack_id": pub["pack_id"], "failures": [f"key: {exc}"], "judges": {}}

    roster = key.get("roster")
    if roster != {e["judge"]: e["family"] for e in pub["expected_judges"]}:
        failures.append("roster: the judges and families in pack.json differ from the roster sealed at pack time")
    if pub.get("judge_pack_sha256") != sealed_pack_hashes(pack, key, rows):
        failures.append("pack.json: the judge folder hashes differ from the hashes sealed at pack time")
    if registry is not None:
        for jid, fam in (roster or {}).items():
            if jid not in registry or registry[jid]["family"] != fam:
                failures.append(f"roster: {jid} is in family {fam!r} in the pack but {registry.get(jid, {}).get('family')!r} "
                                "in the registry now")
    if sorted(key["items"]) != sorted(ROLES_PACK):
        failures.append(f"roles: a pack needs exactly {list(ROLES_PACK)}, found {sorted(key['items'])}")
    cand_role = key["candidate_role"]
    cand = key["items"][cand_role]
    # the candidate bytes: key, staged copy in the escrow, real file
    staged = stage_dir(pub["pack_id"]) / "items" / cand_role
    src_rel = cand.get("source_path")
    if candidate_path is not None:
        cp = Path(candidate_path)
        if not cp.exists():
            failures.append(f"candidate: {cp} does not exist")
        elif source_digest(cp) != cand["source_sha256"]:
            failures.append("candidate: the shipped asset's hash differs from the hash that was judged")
    elif src_rel:
        sp = root() / src_rel
        if not sp.exists():
            failures.append(f"candidate: the source {src_rel} no longer exists; pass --candidate with the shipped asset")
        elif source_digest(sp) != cand["source_sha256"]:
            failures.append("candidate: the source file changed after it was judged (hash differs)")
    else:
        failures.append("candidate: no source path recorded; pass --candidate with the shipped asset")
    if staged.is_dir() and tree_files(staged) != cand["shown"]:
        failures.append("candidate: the staged candidate copy differs from the hash recorded at pack time")

    families = set()
    verdicts: dict[str, Any] = {}
    locks = locked_judges(pack)
    for e in key_roster_rows(key):
        jid, fam = e["judge"], e["family"]
        jv: dict[str, Any] = {"family": fam, "failures": []}
        verdicts[jid] = jv
        jf = jv["failures"]
        bp = pack / "ballots" / f"{jid}.json"
        if jid not in locks or not bp.is_file():
            jf.append("no ballot (missing data fails)")
            continue
        ballot = json.loads(bp.read_text("utf-8"))
        if sha256_json(ballot) != locks[jid]:
            jf.append("ballot bytes changed after the lock")
            continue
        jdir = pack / "judges" / jid
        sealed_hash = sealed_pack_hashes(pack, key, rows).get(jid)
        if pack_sha256(jdir) != sealed_hash or ballot["pack_sha256"] != sealed_hash:
            jf.append("the pack this judge saw has a different hash than the one sealed at pack time")
        labels = key["labels"][jid]                     # label -> role
        # every labelled item must be the very bytes the key commits to for that role (the candidate in
        # particular): a judge folder edited together with its public hash fails here
        for lab, role in labels.items():
            if tree_files(jdir / "items" / lab) != key["items"][role]["shown"]:
                jf.append(f"item {lab} is not the item the key commits to for its role")
                break
        if sha256_bytes((jdir / "brief.md").read_bytes()) != key["brief_sha256"]:
            jf.append("the brief this judge saw differs from the sealed brief")
        role_label = {r: l for l, r in labels.items()}
        errs = validate_ballot(ballot, labels=list(labels), extents=extents_for_judge(jdir))
        if errs:
            jf.append("ballot invalid: " + errs[0])
            continue
        means = ballot_means(ballot)
        by_role = {labels[l]: m for l, m in means.items()}
        cl = role_label[cand_role]
        cs = ballot["items"][cl]["scores"]
        jv["candidate_mean"] = means[cl]
        jv["scores_by_role"] = {r: m for r, m in sorted(by_role.items())}
        jv["candidate_dimensions"] = cs
        if means[cl] < PASS_RULE["judge_mean_min"]:
            jf.append(f"mean {means[cl]} is below {PASS_RULE['judge_mean_min']}")
        low = [d for d in DIMENSIONS if cs[d] < PASS_RULE["dimension_min"]]
        if low:
            jf.append("dimension below 4: " + ", ".join(low))
        others = [r for r in labels.values() if r != cand_role]
        for r in others:
            if not means[cl] > by_role[r]:
                jf.append(f"candidate does not strictly beat {r} ({means[cl]} vs {by_role[r]})")
        if ballot["ranking"][0] != cl:
            jf.append("candidate is not ranked first in the forced choice")
        elif any(ballot["ranking"].index(role_label[r]) < ballot["ranking"].index(cl) for r in others):
            jf.append("candidate is not ranked above every other item")
        if active is not None and jid not in set(active.get(pub["type"], [])):
            jf.append(f"{jid} is not an active (calibrated) judge for {pub['type']}")
        if modality_ok is not None and pub["modality"] not in modality_ok.get(jid, set()):
            jf.append(f"{jid} has not proven it accepts {pub['modality']}")
        consumed = (ballot.get("inputs_consumed") or {}).get("modality")
        if consumed != pub["modality"]:
            jf.append("the ballot does not record the modality it consumed")
        if not jf:
            families.add(fam)
        jv["passed"] = not jf
    for jid, jv in verdicts.items():
        jv.setdefault("passed", False)
        if jv["failures"]:
            jv["passed"] = False
        for f in jv["failures"]:
            failures.append(f"{jid}: {f}")
    if len(families) < PASS_RULE["min_families"]:
        failures.append(f"only {len(families)} family(ies) passed; at least {PASS_RULE['min_families']} are needed")
    return {"passed": not failures, "pack_id": pub["pack_id"], "type": pub["type"], "modality": pub["modality"],
            "families_passed": sorted(families), "judges": verdicts, "failures": failures,
            "candidate_sha256": cand["source_sha256"], "rule": PASS_RULE}

exec
/bin/zsh -lc "jq -c '.labels|to_entries[0]' 08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/sealed/key.opened.json && jq -c '{type,subject_id,judges:(.judges|map_values({candidate_mean,candidate_dimensions}))}' 08-audit/acceptance-01/blind/script/day1-who-we-are-r3/verdict.json && jq -c 'keys' 08-audit/judge-runs/probe-20261119T215500/probe.json && cat 03-pipelines/judge/tests/test_pack_gates.py | sed -n '60,156p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{"key":"carbon","value":{"A":"candidate","B":"slop-2","C":"slop-3","D":"slop-1","E":"comparison"}}
{"type":"script","subject_id":"day1-who-we-are-r3","judges":{"carbon":{"candidate_mean":3.5,"candidate_dimensions":{"opening_clarity":3,"pacing_structure":3,"phone_readability":4,"truthful_proof":4,"visual_continuity":4,"voice":3}},"grok":{"candidate_mean":3.0,"candidate_dimensions":{"opening_clarity":2,"pacing_structure":3,"phone_readability":4,"truthful_proof":2,"visual_continuity":4,"voice":3}},"opus":{"candidate_mean":3.3333,"candidate_dimensions":{"opening_clarity":3,"pacing_structure":3,"phone_readability":4,"truthful_proof":3,"visual_continuity":4,"voice":3}},"sol":{"candidate_mean":2.6667,"candidate_dimensions":{"opening_clarity":2,"pacing_structure":3,"phone_readability":4,"truthful_proof":2,"visual_continuity":3,"voice":2}}}}
["accepted","fixture_sha256","generated_at","judges","method","probe_id","text_only","video_route"]
        for jid in self.judges:
            for p in (self.pack / "judges" / jid).rglob("*"):
                self.assertNotIn("candidate", p.as_posix().split("judges")[-1].lower())

    def test_pack_is_never_overwritten(self):
        with self.assertRaises(core.JudgeError):
            self.build()


class TestSealedKey(PackCase):
    def test_key_refused_before_any_ballot(self):
        with self.assertRaises(core.KeySealed):
            core.open_key(self.pack)

    def test_key_refused_until_every_verdict_is_locked(self):
        core.lock_ballot(self.pack, "j1", self.ballot("j1"))
        core.lock_ballot(self.pack, "j2", self.ballot("j2"))
        with self.assertRaises(core.KeySealed) as cm:
            core.open_key(self.pack)
        self.assertIn("j3", str(cm.exception))
        self.assertFalse((self.pack / "sealed" / "key.opened.json").exists())

    def test_key_opens_after_all_lock_and_is_logged(self):
        self.lock_all()
        key = core.open_key(self.pack)
        self.assertEqual(key["candidate_role"], "candidate")
        self.assertEqual([e["event"] for e in core.ledger_read(self.pack)][-1], "open")

    def test_no_lock_after_open(self):
        self.lock_all()
        core.open_key(self.pack)
        with self.assertRaises(core.JudgeError):
            core.lock_ballot(self.pack, "j1", self.ballot("j1", scores={**GOOD, "candidate": 4}))

    def test_a_ballot_never_changes_once_locked(self):
        core.lock_ballot(self.pack, "j1", self.ballot("j1"))
        with self.assertRaises(core.JudgeError):
            core.lock_ballot(self.pack, "j1", self.ballot("j1", scores={**GOOD, "candidate": 4}))

    def test_key_file_alone_is_unreadable(self):
        blob = json.loads((self.pack / "sealed" / "key.enc.json").read_text("utf-8"))
        self.assertNotIn("candidate", json.dumps(blob))
        self.lock_all()
        (core.escrow_dir() / f"{self.pub['pack_id']}.secret").unlink()
        with self.assertRaises(core.JudgeError):
            core.open_key(self.pack)

    def test_a_tampered_key_file_fails_its_mac(self):
        self.lock_all()
        p = self.pack / "sealed" / "key.enc.json"
        blob = json.loads(p.read_text("utf-8"))
        blob["ciphertext"] = blob["ciphertext"][:-4] + ("AAAA" if not blob["ciphertext"].endswith("AAAA") else "BBBB")
        p.write_text(json.dumps(blob), "utf-8")
        with self.assertRaises(core.JudgeError):
            core.open_key(self.pack)


class TestPassCheck(PackCase):
    def test_full_panel_passes(self):
        self.lock_all()
        r = core.check_pack(self.pack)
        self.assertTrue(r["passed"], r["failures"])
        self.assertEqual(len(r["families_passed"]), 3)

    def test_removing_one_ballot_fails(self):
        self.lock_all()
        (self.pack / "ballots" / "j2.json").unlink()
        r = core.check_pack(self.pack)
        self.assertFalse(r["passed"])
        self.assertTrue(any("j2" in f for f in r["failures"]), r["failures"])

    def test_one_judge_never_scoring_keeps_the_key_sealed_and_fails(self):
        self.lock_all(only=["j1", "j2"])
        r = core.check_pack(self.pack)
        self.assertFalse(r["passed"])
        self.assertTrue(r.get("sealed"))

    def test_changing_the_candidate_file_changes_the_hash_and_fails(self):
        self.lock_all()
        core.open_key(self.pack)
        other = self.root / "edited.txt"
        other.write_text("a different text", "utf-8")
        r = core.check_pack(self.pack, candidate_path=other)
        self.assertFalse(r["passed"])
        self.assertTrue(any("hash differs" in f for f in r["failures"]), r["failures"])

    def test_the_real_candidate_file_passes_the_hash_check(self):
        self.lock_all()
        r = core.check_pack(self.pack, candidate_path=self.sources["candidate"])
        self.assertTrue(r["passed"], r["failures"])

    def test_editing_the_source_after_judging_fails(self):
        self.lock_all()
        self.sources["candidate"].write_text("edited after the verdicts", "utf-8")
        r = core.check_pack(self.pack, candidate_path=self.sources["candidate"])
        self.assertFalse(r["passed"])


exec
/bin/zsh -lc "rg -n 'def |"'^JOBS|''^from |''^import'"' 03-pipelines/ops/jobs.py && cat 03-pipelines/ops/alert.py | head -85 && jq -c 'select(.pipeline==\"ops\" and .event==\"end\" and (.data.quiet == true or .run_id==\"ops-20261119T114812Z-8a576d\")) | [.run_id,.step,.slot_date,.data.model_calls,.data.complete,.data.dry_run]' data/runs.jsonl | tail -7 && rg -n '"'^(#|[''^ ]*PIN|[''^ ]*SOURCE)|analytics'"' 02-stack/openmausbot/PILOT.md | head -26" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
10:from __future__ import annotations
12:from dataclasses import dataclass, field
26:    def argv(self) -> list[str]:
30:    def per_day(self) -> bool:
54:    def label(self) -> str:
57:    def schedule_text(self) -> str:
68:JOBS: tuple[Job, ...] = (
99:def get(name: str) -> Job:
"""One-line failure alerts to #agent-alerts through ~/bin/zs-slack (an internal channel: no approval).

The line carries the job, the slot, a short redacted reason and the log path. Nothing else: no
environment, no argv, no output. `zs-slack --key K --every S` rate-limits repeats for one slot.
"""
from __future__ import annotations

import os
import re
import shutil
import subprocess
from pathlib import Path

from _lib import envsafe
from _lib.secrets_scan import redact

ALERT_EVERY_S = 6 * 3600
MAX_REASON = 140


def one_line(text: str, limit: int = MAX_REASON) -> str:
    t = re.sub(r"\s+", " ", redact(text or "")).strip()
    return t[: limit - 1] + "…" if len(t) > limit else t


def format_alert(job: str, slot: str, reason: str, log_path: str | Path | None, *, drill: bool = False) -> str:
    tag = "[drill] " if drill else ""
    where = f" | log {log_path}" if log_path else ""
    return f"{tag}ZAB engine job {job} failed for slot {slot}: {one_line(reason)}{where}"


def zs_slack_path() -> str | None:
    override = os.environ.get("ZS_OPS_ALERT_CMD")
    if override:
        return override
    for cand in (Path.home() / "bin" / "zs-slack", ):
        if cand.is_file():
            return str(cand)
    return shutil.which("zs-slack")


def send(message: str, *, key: str, every: int = ALERT_EVERY_S, timeout: int = 40) -> dict:
    """Post one line to #agent-alerts. Returns {sent, detail}; never raises."""
    if "\n" in message:
        message = one_line(message, 600)
    exe = zs_slack_path()
    if not exe:
        return {"sent": False, "detail": "zs-slack not found"}
    argv = [exe, "--key", key, "--every", str(every), "alerts", message]
    try:
        cp = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, stdin=subprocess.DEVNULL,
                            env=envsafe.tool_env())      # HG4: no billing key reaches the alert child either
    except (OSError, subprocess.TimeoutExpired) as exc:
        return {"sent": False, "detail": f"{type(exc).__name__}: {exc}"}
    out = (cp.stdout or cp.stderr or "").strip().splitlines()
    detail = one_line(out[-1] if out else f"exit {cp.returncode}", 200)
    sent = cp.returncode == 0 and detail.startswith("posted")
    return {"sent": sent, "detail": detail, "returncode": cp.returncode}
["ops-20261119T114812Z-8a576d","week","2026-11-16",0,null,true]
["ops-20261119T215903Z-418c3e","brief","2026-11-19",0,true,null]
1:# OpenMausBot sandbox pilot (ZAB-68, P12, rubric K1)
9:## Commands
20:## What is set, and where it is enforced
26:| Analytics off | NAMED GAP. PostHog is client-side in the web UI and its opt-out is browser localStorage (`omb-analytics-opt-out`); the server has no switch and the pin cannot be edited. The pilot opens no page, so nothing is sent from this Mac; `check` prints the gap on every run and fails if `serve.log` mentions it | docs/analytics.md at the pin; `pilot.py check` |
39:## Findings to know
78:## K1 outcome
87:## Pending for a person (receipt b, only on a route that carries tools)
99:## Close the pilot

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
/bin/zsh -lc "sed -n '70,106p;265,275p;385,432p' 03-pipelines/judge/core.py && cat 03-pipelines/_lib/paths.py | head -110 && cat 03-pipelines/ops/jobs.py | tail -42 && cat 05-brand/people.json | tail -43" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
class JudgeError(RuntimeError):
    """A pack, ballot or key operation was refused."""


class KeySealed(JudgeError):
    """The key was asked for before every expected verdict was locked."""


# ---- paths ----------------------------------------------------------------------------------------
def root() -> Path:
    return paths.engine_root()


def judges_dir() -> Path:
    return root() / "04-agents" / "judges"


def runs_dir() -> Path:
    return root() / "08-audit" / "judge-runs"


def escrow_dir() -> Path:
    return runs_dir() / ".escrow"


def blind_dir() -> Path:
    return root() / "08-audit" / "acceptance-01" / "blind"


def rel(path: str | Path) -> str:
    return paths.rel_to_root(path)


# ---- blind-pack lint ------------------------------------------------------------------------------
# Hard terms: a vendor, a model, or one of our own pipeline file names. Case-insensitive. A judge that
# sees one of these could guess which family or which build made an item.
_VENDOR_TERMS = (
def tree_digest(folder: Path) -> str:
    """sha256 over (relative path, file sha256) of every file under a folder, sorted."""
    rows = [[p.relative_to(folder).as_posix(), sha256_file(p)] for p in sorted(folder.rglob("*")) if p.is_file()]
    return sha256_json(rows)


def source_digest(path: Path) -> str:
    """Digest of a source asset: a file's sha256, or the tree digest of a folder."""
    return tree_digest(path) if path.is_dir() else sha256_file(path)




GITIGNORE = (".escrow/\n# calibration packs hold copies of private third-party anchors in the folders judges see\n"
             "calibration-*/judges/\ncalibration-*/ballots/\n")


def seal_key(key: dict, pack_id: str) -> dict:
    """Encrypt the key with a fresh secret kept in escrow (HMAC-SHA256 counter stream plus a MAC).
    This seal makes the key unreadable by anything that only has the pack folder; it is not a defence
    against someone with the escrow file."""
    secret = [REDACTED]
    nonce = secrets.token_bytes(16)
    plain = canonical_json(key)
    ct = bytes(a ^ b for a, b in zip(plain, _stream(secret, nonce, len(plain))))
    mac = hmac.new(secret, b"mac" + nonce + ct, hashlib.sha256).hexdigest()
    escrow_dir().mkdir(parents=True, exist_ok=True)
    gi = runs_dir() / ".gitignore"
    if not gi.exists():
        atomic_write_text(gi, GITIGNORE)
    sp = escrow_dir() / f"{pack_id}.secret"
    fd = os.open(sp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "wb") as f:
        f.write(secret)
    return {"alg": "hmac-sha256-ctr", "nonce": base64.b64encode(nonce).decode(),
            "ciphertext": base64.b64encode(ct).decode(), "mac": mac,
            "plain_sha256": sha256_bytes(plain)}


def _unseal_key(blob: dict, pack_id: str) -> dict:
    sp = escrow_dir() / f"{pack_id}.secret"
    if not sp.is_file():
        raise JudgeError(f"escrow secret for {pack_id} is missing; the key cannot be opened here")
    secret = [REDACTED]
    nonce = base64.b64decode(blob["nonce"])
    ct = base64.b64decode(blob["ciphertext"])
    mac = hmac.new(secret, b"mac" + nonce + ct, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(mac, blob["mac"]):
        raise JudgeError("sealed key failed its MAC (the file was changed)")
    plain = bytes(a ^ b for a, b in zip(ct, _stream(secret, nonce, len(ct))))
    if sha256_bytes(plain) != blob["plain_sha256"]:
        raise JudgeError("sealed key digest mismatch")
    return json.loads(plain)


# ---- the ledger (hash chain of pack, lock and open events) -----------------------------------------
GENESIS = "0" * 64


"""Engine root and folder map (SPEC 9). Override the root with ZS_ENGINE_ROOT (tests do)."""
from __future__ import annotations

import os
import sys
from pathlib import Path

_THIS = Path(__file__).resolve()
DEFAULT_ROOT = _THIS.parents[2]  # .../marketing-engine

FOLDERS = (
    "bin", "02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates",
    "07-outputs", "08-audit", "data", "assets",
)


def engine_root() -> Path:
    override = os.environ.get("ZS_ENGINE_ROOT")
    return Path(override).resolve() if override else DEFAULT_ROOT


def pipelines_dir(root: Path | None = None) -> Path:
    return (root or engine_root()) / "03-pipelines"


def data_dir(root: Path | None = None) -> Path:
    return (root or engine_root()) / "data"


def bootstrap() -> Path:
    """Put 03-pipelines on sys.path so `import _lib` works from any script. Returns the root."""
    p = str(_THIS.parents[1])
    if p not in sys.path:
        sys.path.insert(0, p)
    return engine_root()


def rel_to_root(path: str | Path, root: Path | None = None) -> str:
    root = root or engine_root()
    p = Path(path)
    try:
        return p.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return p.as_posix()
            return f"{days[self.weekday]} {self.hour:02d}:{self.minute:02d}"
        if self.kind == "interval":
            return f"every {self.every_min} min, {self.hours[0]:02d}:00-{self.hours[1]:02d}:00"
        return f"on a file drop in {self.watch_path}"


JOBS: tuple[Job, ...] = (
    Job("brief", "daily", "P3 for today and the daily brief card", hour=6, minute=30, catch_up_h=14,
        quiet="calendar_day",
        steps=(Step("plan", ("brief", "--date", "{slot}", "--post-card"), models=True, needs_work=True),), timeout_s=1800),
    Job("cut", "watch", "P4 on a file drop in assets/raw/", watch_path="assets/raw", settle_s=60, quiet="new_files",
        catch_up_h=24, steps=(Step("cut", ("run", "--day", "{day}"), models=True, needs_work=True, timeout_s=3600),),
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
        steps=(Step("learn", ("build",), models=True, timeout_s=3600),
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
/bin/zsh -lc "python3 -B -c 'import pathlib as p,statistics as s,json
rd=lambda path:json.loads(p.Path(path).read_bytes())
base=p.Path(\"08-audit/acceptance-01/blind\"); c=rd(base/\"calibration.json\"); summary=rd(base/\"summary.json\")
for typ,t in summary[\"types\"].items():
 for sub,example in t[\"examples\"].items():
  d=base/typ/example[\"latest\"]; v=rd(d/\"verdict.json\"); key=rd(d/\"pack/sealed/key.opened.json\"); rows=[]
  for jj in (d/\"pack/ballots\").glob(\"*.json\"):
   b=rd(jj); r={role:l for l,role in key[\"labels\"][jj.stem].items()}; item=b[\"items\"][r[\"candidate\"]]; marks=item[\"scores\"]; rows.append((jj.stem,round(s.mean(marks.values()),3),min(marks.values()),round(s.mean(b[\"items\"][r[\"comparison\"]][\"scores\"].values()),3)))
  print(typ,example[\"latest\"],rows,v[\"passed\"])
print(\"video entries\",list((base/\"video\").iterdir()))'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
aeo aeo-page [('opus', 3.333, 3, 3.833), ('grok', 3.333, 3, 4.333), ('carbon', 3.5, 3, 3.333), ('sol', 2.5, 2, 3.5)] False
digest digest-2026-W47-r5 [('opus', 3.5, 3, 3), ('grok', 3, 1, 2.833), ('carbon', 3.667, 3, 2), ('sol', 2.833, 2, 2)] False
email email-cold-r8 [('opus', 4.167, 4, 3.833), ('grok', 4.5, 4, 4.167), ('carbon', 4, 3, 3.5)] False
email email-warm-r8 [('opus', 4, 4, 3.667), ('grok', 4.5, 4, 3.833), ('carbon', 4.333, 4, 3.5)] False
script day1-who-we-are-r3 [('opus', 3.333, 3, 3.833), ('grok', 3, 2, 4.167), ('carbon', 3.5, 3, 3.833), ('sol', 2.667, 2, 3.167)] False
still carousel [('opus', 3.833, 3, 3.667), ('grok', 3.833, 3, 4.333), ('carbon', 3.167, 3, 4)] False
still covers [('opus', 4.667, 4, 4.167), ('grok', 4, 4, 4.167), ('carbon', 3, 2, 3.833)] False
video entries []

exec
/bin/zsh -lc "python3 -B -c 'import statistics as s,json,pathlib as p,hashlib
rd=lambda path:json.loads(p.Path(path).read_bytes())
base=p.Path(\"08-audit/acceptance-01/blind\")
cal=rd(base/\"calibration.json\"); mod=rd(\"04-agents/judges/modality.json\")
print(\"probe ids\",cal[\"probe_id\"],mod[\"probe_id\"])
for typ,t in cal[\"types\"].items():
 pack=p.Path(t[\"pack\"]); key=rd(pack/\"sealed/key.opened.json\"); verdicts=[]
 for j in t[\"active\"]:
  b=rd(pack/\"ballots\"/(j+\".json\")); mapping=key[\"labels\"][j]; anchors=[l for l,r in mapping.items() if r.startswith(\"anchor\")]; slop=[l for l,r in mapping.items() if r.startswith(\"slop\")]; rank=b[\"ranking\"]; diff=min(s.mean(b[\"items\"][l][\"scores\"].values()) for l in anchors)-max(s.mean(b[\"items\"][l][\"scores\"].values()) for l in slop)
  verdicts.append((j,len(anchors),len(slop),round(diff,3),max(map(rank.index,anchors))<min(map(rank.index,slop)),mod[\"judges\"][j][b[\"modality\"]][\"accepted\"]))
 print(typ,verdicts)
pcount=0
for lpath in base.glob(\"*/*/pack/ledger.jsonl\"):
 rows=[json.loads(line) for line in lpath.read_text().splitlines()]; locks=set(); roster={r[\"judge\"] for r in rows[0][\"data\"][\"expected\"]}; 
 for row in rows:
  if row[\"event\"]==\"open\" and locks"'!=roster: print("early open",lpath)
  if row["event"]=="lock": locks.add(row["data"]["judge"])
 pcount+=any(r["event"]=="open" for r in rows)
print("opened run packs",pcount)
'"'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
probe ids probe-20261119T215500 probe-20261119T215500
aeo [('carbon', 3, 3, 0.667, True, True), ('grok', 3, 3, 0.333, True, True), ('opus', 3, 3, 0.333, True, True), ('sol', 3, 3, 0.167, True, True)]
digest [('carbon', 3, 3, 0.5, True, True), ('grok', 3, 3, 0.833, True, True), ('opus', 3, 3, 1.167, True, True), ('sol', 3, 3, 0.667, True, True)]
email [('carbon', 3, 3, 0.833, True, True), ('grok', 3, 3, 0.333, True, True), ('opus', 3, 3, 0.667, True, True)]
script [('carbon', 3, 3, 0.833, True, True), ('grok', 3, 3, 0.667, True, True), ('opus', 3, 3, 0.333, True, True), ('sol', 3, 3, 0.833, True, True)]
still [('carbon', 3, 3, 1.667, True, True), ('grok', 3, 3, 1, True, True), ('opus', 3, 3, 1.833, True, True)]
video [('carbon', 3, 3, 1.0, True, True), ('grok', 3, 3, 0.167, True, True), ('opus', 3, 3, 1.833, True, True), ('sol', 3, 3, 0.833, True, True)]
opened run packs 27

exec
/bin/zsh -lc "python3 -B -c 'import pathlib as p,json,hashlib
for row in map(json.loads,open(\"08-audit/acceptance-01/decisions.jsonl\")):
 if \"I3\" in row[\"rubric\"]:
  bad=[path for path,hh in row[\"files\"].items() if not p.Path(path).is_file() or hashlib.sha256(p.Path(path).read_bytes()).hexdigest()"'!=hh]; print(row["id"],len(row["files"]),bad)
'"' && ffprobe -v error -show_entries stream=codec_type:format=duration -of compact 07-outputs/acceptance-01/day01/v1/final-9x16.mp4 && ffprobe -v error -show_entries stream=codec_type:format=duration -of compact 07-outputs/acceptance-01/product/film-16x9.mp4" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 133ms:
I3-video-devin 2 []
I3-video-second 2 []
I3-aeo 16 ['07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/claims.md', '07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/claims.md', '07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/claims.md']
I3-email 18 []
stream|codec_type=video
stream|codec_type=audio
format|duration=21.900000
stream|codec_type=video
stream|codec_type=audio
format|duration=65.000000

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
/bin/zsh -lc "sed -n '20,36p;78,91p' 02-stack/openmausbot/PILOT.md && sed -n '68,79p' 03-pipelines/ops/jobs.py && sed -n '300,323p' 03-pipelines/ops/runner.py && ls -1 08-audit/acceptance-01/blind/still/carousel/pack/ballots" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
## What is set, and where it is enforced

| Requirement | Setting | Proof |
|---|---|---|
| Approval Ask | `approval: ask` per bot in `team.yaml` | `pilot.py check`, bots API |
| Sending on your behalf = Ask | `PATCH /api/bots/:id outbound {policy: ask}` by `pilot.py apply` (not a team-file field) | check; receipt c |
| Analytics off | NAMED GAP. PostHog is client-side in the web UI and its opt-out is browser localStorage (`omb-analytics-opt-out`); the server has no switch and the pin cannot be edited. The pilot opens no page, so nothing is sent from this Mac; `check` prints the gap on every run and fails if `serve.log` mentions it | docs/analytics.md at the pin; `pilot.py check` |
| No Composio, tunnel, relay, Cloud, Boat | flags absent from the serve command; `vps.configured=false` | check |
| Engines | `instances` in `data/config.json`: every engine id listed, only `claude` enabled (codex allowed but off: it has no cap hook here; Antigravity and Cursor off) | check |
| Computer control off | `computer: off`, `browser: false`, feature `browser=false` | check |
| Token cap | `claude_capped.py`, the Claude engine's CLI: `ZS_PILOT_TOKEN_CAP` (60000 per process) and `CLAUDE_CODE_MAX_OUTPUT_TOKENS` (4000 per reply). Print turns: `stream-json` is metered live; `json` and `text` run as one bounded `--output-format json` call (`ZS_PILOT_ONESHOT_SECONDS`, 120) and are metered from the result usage; any other format is refused | receipt e, unit tests |
| No billing key in child | server env is an allowlist (`clean_env`); wrapper scrubs `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN`, `ANTHROPIC_BASE_URL`, `OPENAI_API_KEY`, `OPENAI_BASE_URL`; every child start is audited by variable name. The wrapper refuses a print turn (exit 3, audit row `refused`) when the config-dir settings.json, any `--settings` file or inline JSON holds a credential key (the product writes the account's auth env and apiKeyHelper there), and when settings cannot be read | receipt d, unit tests |
| No real credentials, inert target | the only MCP server is `inert_sink_mcp.py` (stdlib, no network import, test enforces it); tools are named `send_message`, `send_email`, `post_update` so the real gate engages | receipt c |
| Native tools | `instances.claude.config.tools = [Read, Grep, Glob]` (`claude --tools`): no Bash, no Write or Edit; MCP tools are unaffected (tested against the real CLI) | check |
| Approval card limit | the card shows `JSON.stringify(input)` cut to 200 characters but Allow runs the full input. The inert sink refuses a send whose compact JSON is over 180 characters or has an undeclared field, so nothing past the visible text can be Allowed unseen (a mitigation in our tool; the pin is not edited) | receipt c, unit tests |
| Two bots | Content Chief; QA (read-only: sink send tools denied by `tools.deny`) | check |
| Private phone route | tailnet-only serve on its own port; an unpaired tailnet request gets 403 | receipt b |
## K1 outcome

Run `capture_pilot.py all` (2026-11-19 16:3x PST, route through `:11455`): a PASS, b FAIL, c FAIL, d PASS, e PASS. d now
passes the literal "no api.anthropic.com traffic" condition. b and c fail because no tool call reaches the pilot's tools
through the proxy (note 2), so no approval card exists to read on a phone or to Allow. Per K1 a failed check closes the
pilot and names the failure: the run stops the pilot, reads back status, the tailnet route and the port, and writes
`receipts/g-pilot-closed.txt`, which names b and c. To trial again with tools, the route must carry them (a tool bridge in
the proxy); the direct route (unset the proxy route) would pass b and c and fail d.

## Pending for a person (receipt b, only on a route that carries tools)

The approval card was proven over the private route with a paired test device (created, used, revoked) on the direct
route. The physical phone is offline and pairing needs the person:

JOBS: tuple[Job, ...] = (
    Job("brief", "daily", "P3 for today and the daily brief card", hour=6, minute=30, catch_up_h=14,
        quiet="calendar_day",
        steps=(Step("plan", ("brief", "--date", "{slot}", "--post-card"), models=True, needs_work=True),), timeout_s=1800),
    Job("cut", "watch", "P4 on a file drop in assets/raw/", watch_path="assets/raw", settle_s=60, quiet="new_files",
        catch_up_h=24, steps=(Step("cut", ("run", "--day", "{day}"), models=True, needs_work=True, timeout_s=3600),),
        timeout_s=3600),
    Job("inbox", "interval", "route drops and read approvals", hours=(7, 22), every_min=30, catch_up_h=2,
        quiet="inbox_unchanged",
        steps=(Step("gate", ("ingest",)),                       # reads Slack replies; never a model call
               Step("intel", ("inbox",), models=True, needs_work=True, timeout_s=900)), timeout_s=1200),
    Job("measure", "daily", "P10 metric snapshots", hour=21, minute=0, catch_up_h=24,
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


carbon.json
grok.json
opus.json

exec
/bin/zsh -lc "sed -n '304,335p;359,390p' 01-plan/SPEC.md && rg --files 03-pipelines/gate 07-outputs/acceptance-01/aeo | rg 'decision|people|approval|HUMAN|identity' | head -45 && cat 07-outputs/acceptance-01/aeo/HUMAN-needed.json | head -36 && jq -c 'select(.id==\"I3-aeo\")| .files | to_entries[]|select(.key|endswith(\"claims.md\"))' 08-audit/acceptance-01/decisions.jsonl && shasum -a 256 07-outputs/acceptance-01/aeo/pages/*/claims.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
03-pipelines/gate/identity.py
07-outputs/acceptance-01/aeo/HUMAN-needed.json
{
  "note": "Written by `engine aeo package`. This file lists what only a person can do. It carries no tick.",
  "status": "OPEN",
  "ticked_by": null,
  "ticked_on": null,
  "to_do": [
    {
      "id": "H1",
      "supplies": "a tick per claim",
      "what": "Tick every claim in each page's claims.md: replace the last-column text with `[x] <name> <YYYY-MM-DD>` after reading the quote in its evidence snapshot. 85 claims across 3 pages have no tick. `engine aeo lint --require-tick` fails until they do.",
      "who": "Meagan (ZAB-69)"
    },
    {
      "id": "H2",
      "supplies": "the publish, by a person",
      "what": "Approve publishing the three pages on the live site and apply `site-fixes/APPLY.txt` (llms.txt, RSS, sitemap lastmod, entity text, Organization JSON-LD). The engine never publishes; it writes local files and a preview.",
      "who": "the ZAB-69 approver"
    },
    {
      "id": "H3",
      "supplies": "a raw browser capture per engine",
      "what": "Google AI Mode and Perplexity were not observed in the live run (they need a signed-in browser). Capture them with a browser run and pass `engine aeo track --ui google_ai_mode=<file>`. Until then they stay MISSING, never zero.",
      "who": "a person with the browser sign-in (ZAB-70)"
    }
  ]
}
{"key":"07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/claims.md","value":"07bd3edb459db05eab358532914d67b06f4ff95f3c3850b0a0057551ff71c2ac"}
{"key":"07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/claims.md","value":"489a02de4301b3e5c730fa38a52373438da5ea8dffc70bdd5dcaa7bc1cb2de2b"}
{"key":"07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/claims.md","value":"90b3833c53a63cc3b740177d85ab67a2480f5c288f2eddf2dd9cfd9304a5713b"}
edc74345421a2b3da105798a7385ca152dec8dc5603a231a62ffb0e276405931  07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/claims.md
1f9c5769d62c14efed44b69e43f3d1c89f1636dd205f160879b3b25fd0483b06  07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/claims.md
90e00542938d2387c6c678c3c49141d76e0255baea469199ee18e053426125bd  07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/claims.md

exec
/bin/zsh -lc "PYTHONPATH=03-pipelines python3 -B -c 'import json, sys
from pathlib import Path
from contextlib import ExitStack
from unittest.mock import patch
from judge import core
base=Path(\"08-audit/acceptance-01/blind\"); cal=json.loads((base/\"calibration.json\").read_bytes()); ds=list(base.glob(\"*/*/pack\"))+[Path(t[\"pack\"]) for t in cal[\"types\"].values()]; folders=[d for x in ds for d in (x/\"judges\").iterdir() if d.is_dir()]; issues=[(str(d),hits) for d in folders if (hits:=core.lint_folder(d))]; print(\"judge-facing folders\",len(folders),\"lint findings\",len(issues),issues[:3])
pack=base/\"script/day1-who-we-are-r3/pack\"; candidate=Path(\"07-outputs/acceptance-01/week/day-01.md\"); ballot=pack/\"ballots/sol.json\"; orig=Path.is_file
with ExitStack() as stack:
 for name in (\"ledger_append\",\"atomic_write_json\",\"atomic_write_bytes\",\"atomic_write_text\"): stack.enter_context(patch.object(core,name,side_effect=AssertionError(\"write prohibited\")))
 r=core.check_pack(pack,candidate_path=candidate); print(\"baseline integrity\", [f for f in r[\"failures\"] if \"key:\" in f or \"hash\" in f])
 with patch.object(Path,\"is_file\",lambda p: False if p == ballot else orig(p)):
  r=core.check_pack(pack,candidate_path=candidate); print(\"missing ballot\",r[\"passed\"],r[\"failures\"][:1])
 origdig=core.source_digest
 with patch.object(core,\"source_digest\",lambda p: \"0\"*64 if p==candidate else origdig(p)):
  r=core.check_pack(pack,candidate_path=candidate); print(\"altered hash\",r[\"passed\"],[f for f in r[\"failures\"] if \"hash\" in f or \"key:\" in f])
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 605ms:
judge-facing folders 110 lint findings 0 []
baseline integrity []
missing ballot False ['key: ballot file of sol does not match its lock entry']
altered hash False ["candidate: the shipped asset's hash differs from the hash that was judged"]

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
/bin/zsh -lc "rg '"'^'"\\| (J1|K1) ' 01-plan/RUBRIC.md && sed -n '80,90p' 02-stack/openmausbot/PILOT.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
| J1 | 2 | Nine launchd plists `com.zs.zab.engine.*` exist in `02-stack/launchd/`, pass `plutil -lint`, and are installed and loaded (`launchctl print` shows each). Each job is idempotent, persists its slot date and last-success watermark, and catches up once after a sleep. A failed job posts one line to `#agent-alerts` with a log path (receipt). Dry-run of the Monday job writes `runs` rows. A quiet scan makes no model call. | `A/checks/J1.json`, `02-stack/launchd/` | CMD |
| K1 | 2 | The pilot runs from `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; pinned HEAD recorded) with: Ask approval, "Ask every time" for sends, analytics off, no Composio, tunnel, relay or Cloud, engines `claude` and `codex` only, no `ANTHROPIC_API_KEY` in the child environment, token caps, and an inert send target. Five receipts with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send is refused without a card; (d) no `api.anthropic.com` traffic and no billing key; (e) a token cap stops a runaway test. Whether auto-update can be turned off is recorded. If a check fails the pilot closes and the failure is named; that outcome with an honest receipt still passes K1 only if the failure is real and recorded, never hidden. Nothing in the engine depends on the pilot. | `A/openmausbot/receipts/`, `A/checks/K1.json` | CMD plus ASTRA |
Run `capture_pilot.py all` (2026-11-19 16:3x PST, route through `:11455`): a PASS, b FAIL, c FAIL, d PASS, e PASS. d now
passes the literal "no api.anthropic.com traffic" condition. b and c fail because no tool call reaches the pilot's tools
through the proxy (note 2), so no approval card exists to read on a phone or to Allow. Per K1 a failed check closes the
pilot and names the failure: the run stops the pilot, reads back status, the tailnet route and the port, and writes
`receipts/g-pilot-closed.txt`, which names b and c. To trial again with tools, the route must carry them (a tool bridge in
the proxy); the direct route (unset the proxy route) would pass b and c and fail d.

## Pending for a person (receipt b, only on a route that carries tools)

The approval card was proven over the private route with a paired test device (created, used, revoked) on the direct
route. The physical phone is offline and pairing needs the person:

exec
/bin/zsh -lc "cat 08-audit/acceptance-01/openmausbot/receipts/g-pilot-closed.txt && jq -c 'select(.rubric|index(\"I3\"))|[.id,.digest,.kind,.state]' 08-audit/acceptance-01/decisions.jsonl && cat 07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/claims.md | head -4 && jq -c 'select(.rubric|index(\"I3\"))|[.id,.carrier,.how]' 08-audit/acceptance-01/decisions.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
# Receipt (g): the pilot is closed after a failed check
# captured 2026-11-19 16:37:41 PST on Devins-MacBook-Pro.local; OpenMausBot 0.1.161 head 64b245bd83fa27c051e01447589388746ef86020

Closing reason (named, not hidden):
  - receipt b: FAIL
  - receipt c: FAIL

$ pilot.py stop
stopped pid=65807
$ pilot.py status
not running   (exit 1; 1 = not running)
$ tailscale serve status  (the pilot port must be absent)
route port 18900 listed: False
$ lsof -nP -iTCP:18899 -sTCP:LISTEN
listener on 18899: False

RESULT g: PASS  server stopped, tailnet route removed, port 18899 free
["I3-video-devin","a69c5dc112ce","outstanding","outstanding"]
["I3-video-second","ac10ab8c9ce3","outstanding","outstanding"]
["I3-aeo","442f9d17b2a1","outstanding","outstanding"]
["I3-email","d8789b3dc453","outstanding","outstanding"]
# Claims for crm-booking-inside-tools-you-already-use

Every sentence of the page text is a row, plus the schema facts. A person ticks each row after checking it against its evidence.
A tick is `[x] <name> <YYYY-MM-DD>`. An agent never writes a tick.
["I3-video-devin","decisions","reply exactly `approve a69c5dc112ce` in the card thread (#agent-inbox)"]
["I3-video-second","decisions","reply exactly `approve ac10ab8c9ce3` in the card thread (#agent-inbox)"]
["I3-aeo","decisions","reply exactly `approve 442f9d17b2a1` in the card thread (#agent-inbox)"]
["I3-email","decisions","reply exactly `approve d8789b3dc453` in the card thread (#agent-inbox)"]

exec
/bin/zsh -lc "wc -l 08-audit/judge-runs/dropped.jsonl && jq -c 'select(.judge==\"sol\" and (.type==\"email\" or .type==\"still\"))|[.type,.pack,.why[0]]' 08-audit/judge-runs/dropped.jsonl | tail -4 && sed -n '282,305p' 01-plan/SPEC.md && jq 'keys, .types.script.pack' 08-audit/acceptance-01/blind/calibration.json && ls -l 08-audit/acceptance-01/blind/video" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
      28 08-audit/judge-runs/dropped.jsonl
["email","08-audit/judge-runs/calibration-email-20261119T112434","an anchor does not beat a slop control: anchor-1 2.3333 vs slop-1 2.3333"]
["email","08-audit/judge-runs/calibration-email-20261119T124550-1","an anchor does not beat a slop control: anchor-1 2.1667 vs slop-1 2.3333; anchor-1 2.1667 vs slop-2 2.1667; anchor-1 2.1667 vs slop-3 2.1667"]
["still","08-audit/judge-runs/calibration-still-20261119T125329-2","no usable ballot: ballot invalid: C.voice: `at` cite the region of the still (top, middle, bottom, a named element) or its frame; D.truthful_proof: `at` cite the region of the still (top, middle, bottom, a named element) or its frame; D.phone_readability: `at` cite the region of the still (top, middle, bottom, a named element) or its frame"]
["email","08-audit/judge-runs/calibration-email-20261119T125550-2","an anchor does not beat a slop control: anchor-1 2.3333 vs slop-1 2.3333"]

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
[
  "generated_at",
  "note",
  "probe_id",
  "types"
]
"08-audit/judge-runs/calibration-script-20261119T130056-3"
total 0

exec
/bin/zsh -lc "PYTHONPATH=03-pipelines python3 -B -c 'from ops.jobs import JOBS
from ops import slots
from datetime import datetime,timedelta
for job in JOBS:
 t=datetime(2026,11,23,8,1)
 if job.kind==\"watch\": continue
 past=slots.due_slots(job,t); now=past[-1]+timedelta(seconds=30); wm=slots.slot_key(job,past[-3]); first=slots.plan_catch_up(job,now,wm); second=slots.plan_catch_up(job,now,first[\"slot\"]); print(job.name,first[\"action\"],first[\"slot\"],second[\"action\"])
' && cat 02-stack/launchd/com.zs.zab.engine.cut.plist && rg -n 'sleep|watch|idempoten|slot date|watermark' 01-plan/SPEC.md | head -16 && sed -n '108,140p;206,245p' 03-pipelines/ops/tests/test_ops.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
Traceback (most recent call last):
  File "<string>", line 7, in <module>
IndexError: list index out of range
brief run 2026-11-23 done
inbox run 2026-11-23T08:00 done
measure run 2026-11-22 done
intel run 2026-11-22 done
week run 2026-11-23 done

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "jq -c 'select(.id==\"I3-aeo\")|{digest,files:(.files|with_entries(select(.key|endswith(\"claims.md\"))))}' 08-audit/acceptance-01/decisions.jsonl && shasum -a 256 07-outputs/acceptance-01/aeo/pages/*/claims.md && stat -f '%Sm %N' -t '%F %T' 08-audit/acceptance-01/decisions.jsonl 07-outputs/acceptance-01/aeo/pages/*/claims.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{"digest":"442f9d17b2a1","files":{"07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/claims.md":"07bd3edb459db05eab358532914d67b06f4ff95f3c3850b0a0057551ff71c2ac","07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/claims.md":"489a02de4301b3e5c730fa38a52373438da5ea8dffc70bdd5dcaa7bc1cb2de2b","07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/claims.md":"90b3833c53a63cc3b740177d85ab67a2480f5c288f2eddf2dd9cfd9304a5713b"}}
edc74345421a2b3da105798a7385ca152dec8dc5603a231a62ffb0e276405931  07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/claims.md
1f9c5769d62c14efed44b69e43f3d1c89f1636dd205f160879b3b25fd0483b06  07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/claims.md
90e00542938d2387c6c678c3c49141d76e0255baea469199ee18e053426125bd  07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/claims.md
2026-11-19 18:17:52 08-audit/acceptance-01/decisions.jsonl
2026-11-19 05:10:24 07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/claims.md
2026-11-19 05:10:24 07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/claims.md
2026-11-19 05:10:24 07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/claims.md

exec
/bin/zsh -lc "PYTHONPATH=03-pipelines python3 -B -c 'from ops.jobs import JOBS
from ops import slots
from datetime import datetime,timedelta
for job in JOBS:
 if job.kind==\"watch\": continue
 t=datetime(2026,11,23,8,1); past=slots.due_slots(job,t,since=t-timedelta(days=30)); now=past[-1]+timedelta(seconds=30); wm=slots.slot_key(job,past[-3]); first=slots.plan_catch_up(job,now,wm); second=slots.plan_catch_up(job,now,first[\"slot\"]); print(job.name,first[\"action\"],first[\"slot\"],second[\"action\"])
' && rg -n 'watch|sleep' 03-pipelines/ops/tests/test_ops.py | head -22 && rg -n 'slot|watch|wake' 01-plan/SPEC.md | rg 'cut|catch|wake' | cut -c1-310 | head -12" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
brief run 2026-11-23 done
inbox run 2026-11-23T08:00 done
measure run 2026-11-22 done
intel run 2026-11-22 done
week run 2026-11-23 done
aeo run 2026-11-18 done
digest run 2026-11-20 done
verify run 2026-11-22 done
128:    def test_catch_up_after_sleep_runs_once_and_closes_the_rest(self):
508:    def test_deleted_state_restores_watched_file_keys_and_the_inbox_hash(self):
538:        slow.write_text(f'#!/bin/sh\nsleep 300 &\necho $! > {pidfile}\nwait\n')
552:        eng.write_text(f'#!/bin/sh\n(sleep 300 >/dev/null 2>&1 </dev/null &) ; sleep 0.2\npgrep -n -f "sleep 300" > {pidfile} || true\nexit 0\n')
558:        time.sleep(0.3)
598:            if j.kind == "watch":
279:Every job writes a `runs` row, is idempotent (finds output there and exits 0), and persists the logical slot date and a last-success watermark so reopening the laptop catches up once. A failed job posts one line to `#agent-alerts` with the log path. A quiet scan makes no model call. Daily cut gets first c
313:Writes go to staging, then an atomic rename after decode and checksum verification. One render and one media generation at a time per Mac. If a provider might already have created a job, or a person might already have published, reconcile the receipt before any repeat. The recovery test: kill a render mid

codex
{
  "rows": [
    {
      "id": "I1",
      "status": "pass",
      "evidence": [
        "08-audit/acceptance-01/blind/calibration.json",
        "04-agents/judges/modality.json",
        "08-audit/judge-runs/dropped.jsonl",
        "08-audit/judge-runs/calibration-video-20261119T130418-3/ballots/sol.json",
        "08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/ledger.jsonl",
        "03-pipelines/judge/core.py"
      ],
      "reason": "All six asset types had three or four active families with confirmed input support, and every active ballot ranked all three anchors above all three controls. Lint found zero issues across 110 judge folders, all 27 opened example packs locked every ballot first, and read-only simulations rejected both a missing Sol ballot and a changed candidate hash."
    },
    {
      "id": "I2",
      "status": "fail",
      "evidence": [
        "08-audit/acceptance-01/blind/video/",
        "04-agents/judges/required-examples.json",
        "08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/ballots/sol.json",
        "08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/sealed/key.opened.json",
        "08-audit/acceptance-01/blind/script/day1-who-we-are-r3/verdict.json"
      ],
      "reason": "Neither required film had a ballot or verdict in the video folder. On Day 1 script revision 3, Sol gave the candidate a mean of 2.67 against 3.17 for the comparison, below the required 4.4."
    },
    {
      "id": "I3",
      "status": "fail",
      "evidence": [
        "08-audit/acceptance-01/decisions.jsonl",
        "07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/claims.md",
        "07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/claims.md",
        "07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/claims.md",
        "08-audit/gate-tests/carrier.json"
      ],
      "reason": "The gate rejected the bot reply, and all four I3 requests remain unsigned, including both phone-playback confirmations. Meagan’s AEO request 442f9d17b2a1 also records stale SHA-256 hashes for all three claims files, so a signature on that request would cover an earlier version."
    },
    {
      "id": "J1",
      "status": "pass",
      "evidence": [
        "02-stack/launchd/",
        "03-pipelines/ops/slots.py",
        "03-pipelines/ops/runner.py",
        "data/runs.jsonl",
        "08-audit/acceptance-01/openmausbot/ops/runs-receipt.txt",
        "08-audit/acceptance-01/openmausbot/ops/launchd-alert-receipt.txt"
      ],
      "reason": "All nine plists passed lint and appeared in live launchctl output, and the Monday dry run added two rows for November 16 and zero on repeat. The catch-up calculation selected the latest missed slot once, the quiet brief recorded zero model calls, and the failure drill posted one Slack alert with its log path."
    },
    {
      "id": "K1",
      "status": "pass",
      "evidence": [
        "08-audit/acceptance-01/openmausbot/receipts/a-routine-fires.txt",
        "08-audit/acceptance-01/openmausbot/receipts/b-card-private-route.txt",
        "08-audit/acceptance-01/openmausbot/receipts/c-send-refused-without-card.txt",
        "08-audit/acceptance-01/openmausbot/receipts/d-no-billing-key-no-api-traffic.txt",
        "08-audit/acceptance-01/openmausbot/receipts/e-token-cap-stops-runaway.txt",
        "08-audit/acceptance-01/openmausbot/receipts/f-pinned-head-licence-update.txt",
        "08-audit/acceptance-01/openmausbot/receipts/g-pilot-closed.txt"
      ],
      "reason": "On pinned HEAD 64b245b, the paired client received no approval card, and the approval control added zero rows to the inert sink. The closure receipt names both failed checks, records that PID 65807 stopped, and confirms that the private route on port 18900 and the listener on port 18899 were gone."
    }
  ]
}
hook: Stop
hook: Stop Completed
tokens used
105,461
{
  "rows": [
    {
      "id": "I1",
      "status": "pass",
      "evidence": [
        "08-audit/acceptance-01/blind/calibration.json",
        "04-agents/judges/modality.json",
        "08-audit/judge-runs/dropped.jsonl",
        "08-audit/judge-runs/calibration-video-20261119T130418-3/ballots/sol.json",
        "08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/ledger.jsonl",
        "03-pipelines/judge/core.py"
      ],
      "reason": "All six asset types had three or four active families with confirmed input support, and every active ballot ranked all three anchors above all three controls. Lint found zero issues across 110 judge folders, all 27 opened example packs locked every ballot first, and read-only simulations rejected both a missing Sol ballot and a changed candidate hash."
    },
    {
      "id": "I2",
      "status": "fail",
      "evidence": [
        "08-audit/acceptance-01/blind/video/",
        "04-agents/judges/required-examples.json",
        "08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/ballots/sol.json",
        "08-audit/acceptance-01/blind/script/day1-who-we-are-r3/pack/sealed/key.opened.json",
        "08-audit/acceptance-01/blind/script/day1-who-we-are-r3/verdict.json"
      ],
      "reason": "Neither required film had a ballot or verdict in the video folder. On Day 1 script revision 3, Sol gave the candidate a mean of 2.67 against 3.17 for the comparison, below the required 4.4."
    },
    {
      "id": "I3",
      "status": "fail",
      "evidence": [
        "08-audit/acceptance-01/decisions.jsonl",
        "07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/claims.md",
        "07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/claims.md",
        "07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/claims.md",
        "08-audit/gate-tests/carrier.json"
      ],
      "reason": "The gate rejected the bot reply, and all four I3 requests remain unsigned, including both phone-playback confirmations. Meagan’s AEO request 442f9d17b2a1 also records stale SHA-256 hashes for all three claims files, so a signature on that request would cover an earlier version."
    },
    {
      "id": "J1",
      "status": "pass",
      "evidence": [
        "02-stack/launchd/",
        "03-pipelines/ops/slots.py",
        "03-pipelines/ops/runner.py",
        "data/runs.jsonl",
        "08-audit/acceptance-01/openmausbot/ops/runs-receipt.txt",
        "08-audit/acceptance-01/openmausbot/ops/launchd-alert-receipt.txt"
      ],
      "reason": "All nine plists passed lint and appeared in live launchctl output, and the Monday dry run added two rows for November 16 and zero on repeat. The catch-up calculation selected the latest missed slot once, the quiet brief recorded zero model calls, and the failure drill posted one Slack alert with its log path."
    },
    {
      "id": "K1",
      "status": "pass",
      "evidence": [
        "08-audit/acceptance-01/openmausbot/receipts/a-routine-fires.txt",
        "08-audit/acceptance-01/openmausbot/receipts/b-card-private-route.txt",
        "08-audit/acceptance-01/openmausbot/receipts/c-send-refused-without-card.txt",
        "08-audit/acceptance-01/openmausbot/receipts/d-no-billing-key-no-api-traffic.txt",
        "08-audit/acceptance-01/openmausbot/receipts/e-token-cap-stops-runaway.txt",
        "08-audit/acceptance-01/openmausbot/receipts/f-pinned-head-licence-update.txt",
        "08-audit/acceptance-01/openmausbot/receipts/g-pilot-closed.txt"
      ],
      "reason": "On pinned HEAD 64b245b, the paired client received no approval card, and the approval control added zero rows to the inert sink. The closure receipt names both failed checks, records that PID 65807 stopped, and confirms that the private route on port 18900 and the listener on port 18899 were gone."
    }
  ]
}

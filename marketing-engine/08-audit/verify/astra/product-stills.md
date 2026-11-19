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
session id: 01a1f562-f1cb-7261-b925-39d89ae786a7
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
I’ll check the six rows against the rubric, using the media, source files, judge records and signed decisions directly.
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
/bin/zsh -lc 'pwd; git rev-parse --show-toplevel; git config --get remote.origin.url; ls -1 ..' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine
git@github.com:ZeroSum-Solutions/zs-agent-business.git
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
/bin/zsh -lc "sed -n '58,105p' 01-plan/RUBRIC.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'rg --files 03-pipelines/{product,gate,stills,qc} 02-stack 05-brand 06-templates/{video/product-v1,stills} | sort' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
03-pipelines/gate/PIPELINE.md
03-pipelines/gate/__init__.py
03-pipelines/gate/actions.py
03-pipelines/gate/carrier_probe.py
03-pipelines/gate/carriers.py
03-pipelines/gate/cli.py
03-pipelines/gate/core.py
03-pipelines/gate/envelope.py
03-pipelines/gate/forbidden.json
03-pipelines/gate/identity.py
03-pipelines/gate/ledger.py
03-pipelines/gate/runner.py
03-pipelines/gate/scan.py
03-pipelines/gate/sinks.py
03-pipelines/gate/slack_read.py
03-pipelines/gate/spend.py
03-pipelines/product/PIPELINE.md
03-pipelines/product/__init__.py
03-pipelines/product/build.py
03-pipelines/product/capture.py
03-pipelines/product/checks.py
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
03-pipelines/product/tests/test_gates.py
03-pipelines/product/tests/test_product.py
03-pipelines/product/tick.py
03-pipelines/qc/PIPELINE.md
03-pipelines/qc/__init__.py
03-pipelines/qc/checks.py
03-pipelines/qc/cli.py
03-pipelines/qc/pixels.py
03-pipelines/qc/runner.py
03-pipelines/qc/tests/__init__.py
03-pipelines/qc/tests/test_checks.py
03-pipelines/qc/tests/test_tick.py
03-pipelines/qc/tick.py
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

exec
/bin/zsh -lc 'rg --files --hidden --no-ignore 07-outputs/acceptance-01/product 07-outputs/acceptance-01/stills 07-outputs/acceptance-01/day01 | sort' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
07-outputs/acceptance-01/day01/.lock
07-outputs/acceptance-01/day01/approval-demo.json
07-outputs/acceptance-01/day01/change-request-v2.json
07-outputs/acceptance-01/day01/change-request-v3.json
07-outputs/acceptance-01/day01/human-open.json
07-outputs/acceptance-01/day01/recovery-test.json
07-outputs/acceptance-01/day01/seeded-tests.json
07-outputs/acceptance-01/day01/seeded/planted-secret-frame.png
07-outputs/acceptance-01/day01/seeded/planted-secret-masked.png
07-outputs/acceptance-01/day01/v1/caption-ig.txt
07-outputs/acceptance-01/day01/v1/caption-schedule.json
07-outputs/acceptance-01/day01/v1/caption-tiktok.txt
07-outputs/acceptance-01/day01/v1/captions.vtt
07-outputs/acceptance-01/day01/v1/cover.png
07-outputs/acceptance-01/day01/v1/cut-sheet.md
07-outputs/acceptance-01/day01/v1/edl.json
07-outputs/acceptance-01/day01/v1/excerpts.json
07-outputs/acceptance-01/day01/v1/final-9x16.mp4
07-outputs/acceptance-01/day01/v1/inputs.json
07-outputs/acceptance-01/day01/v1/judge.json
07-outputs/acceptance-01/day01/v1/manifest.json
07-outputs/acceptance-01/day01/v1/original-excerpts-360.mp4
07-outputs/acceptance-01/day01/v1/post-checklist.md
07-outputs/acceptance-01/day01/v1/proof-shot.png
07-outputs/acceptance-01/day01/v1/proxy-480.mp4
07-outputs/acceptance-01/day01/v1/qc.json
07-outputs/acceptance-01/day01/v1/redactions.json
07-outputs/acceptance-01/day01/v1/review.html
07-outputs/acceptance-01/day01/v1/rights.json
07-outputs/acceptance-01/day01/v2/caption-ig.txt
07-outputs/acceptance-01/day01/v2/caption-schedule.json
07-outputs/acceptance-01/day01/v2/caption-tiktok.txt
07-outputs/acceptance-01/day01/v2/captions.vtt
07-outputs/acceptance-01/day01/v2/cover.png
07-outputs/acceptance-01/day01/v2/cut-sheet.md
07-outputs/acceptance-01/day01/v2/edl.json
07-outputs/acceptance-01/day01/v2/excerpts.json
07-outputs/acceptance-01/day01/v2/final-9x16.mp4
07-outputs/acceptance-01/day01/v2/inputs.json
07-outputs/acceptance-01/day01/v2/judge.json
07-outputs/acceptance-01/day01/v2/manifest.json
07-outputs/acceptance-01/day01/v2/original-excerpts-360.mp4
07-outputs/acceptance-01/day01/v2/post-checklist.md
07-outputs/acceptance-01/day01/v2/proof-shot.png
07-outputs/acceptance-01/day01/v2/proxy-480.mp4
07-outputs/acceptance-01/day01/v2/qc.json
07-outputs/acceptance-01/day01/v2/redactions.json
07-outputs/acceptance-01/day01/v2/review.html
07-outputs/acceptance-01/day01/v2/rights.json
07-outputs/acceptance-01/day01/v3/caption-ig.txt
07-outputs/acceptance-01/day01/v3/caption-schedule.json
07-outputs/acceptance-01/day01/v3/caption-tiktok.txt
07-outputs/acceptance-01/day01/v3/captions.vtt
07-outputs/acceptance-01/day01/v3/cover.png
07-outputs/acceptance-01/day01/v3/cut-sheet.md
07-outputs/acceptance-01/day01/v3/edl.json
07-outputs/acceptance-01/day01/v3/excerpts.json
07-outputs/acceptance-01/day01/v3/final-9x16.mp4
07-outputs/acceptance-01/day01/v3/inputs.json
07-outputs/acceptance-01/day01/v3/judge.json
07-outputs/acceptance-01/day01/v3/manifest.json
07-outputs/acceptance-01/day01/v3/original-excerpts-360.mp4
07-outputs/acceptance-01/day01/v3/post-checklist.md
07-outputs/acceptance-01/day01/v3/proof-shot.png
07-outputs/acceptance-01/day01/v3/proxy-480.mp4
07-outputs/acceptance-01/day01/v3/qc.json
07-outputs/acceptance-01/day01/v3/redactions.json
07-outputs/acceptance-01/day01/v3/review.html
07-outputs/acceptance-01/day01/v3/rights.json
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
/bin/zsh -lc 'ls -la 08-audit/acceptance-01/blind 08-audit/acceptance-01/blind/carousel 08-audit/acceptance-01/decisions.jsonl 08-audit/gate-tests 08-audit/judge-runs; ls -la 04-agents/judges; ls -1 data data/_rehearsal' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
ls: 08-audit/acceptance-01/blind/carousel: No such file or directory
-rw-------@ 1 zero-suminc.  staff  25788 Nov 19 11:54 08-audit/acceptance-01/decisions.jsonl

08-audit/acceptance-01/blind:
total 48
drwxr-xr-x@ 10 zero-suminc.  staff    320 Nov 19 04:24 .
drwxr-xr-x@  7 zero-suminc.  staff    224 Nov 19 11:56 ..
drwxr-xr-x@  2 zero-suminc.  staff     64 Nov 19 04:22 aeo
-rw-------@  1 zero-suminc.  staff  17511 Nov 19 04:24 calibration.json
drwxr-xr-x@  6 zero-suminc.  staff    192 Nov 19 04:32 digest
drwxr-xr-x@  2 zero-suminc.  staff     64 Nov 19 04:22 email
drwxr-xr-x@  4 zero-suminc.  staff    128 Nov 19 04:22 script
drwxr-xr-x@  2 zero-suminc.  staff     64 Nov 19 04:22 still
-rw-------@  1 zero-suminc.  staff   2181 Nov 19 04:24 summary.json
drwxr-xr-x@  2 zero-suminc.  staff     64 Nov 19 04:22 video

08-audit/gate-tests:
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

08-audit/judge-runs:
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
total 40
drwxr-xr-x@ 12 zero-suminc.  staff   384 Nov 19 04:42 .
drwxr-xr-x@  7 zero-suminc.  staff   224 Nov 19 03:49 ..
drwxr-xr-x@  8 zero-suminc.  staff   256 Nov 19 05:10 aeo
drwxr-xr-x@  8 zero-suminc.  staff   256 Nov 19 05:12 digest
drwxr-xr-x@  8 zero-suminc.  staff   256 Nov 19 05:14 email
-rw-r--r--@  1 zero-suminc.  staff   693 Nov 19 03:24 judges.json
-rw-------@  1 zero-suminc.  staff  5301 Nov 19 03:17 modality.json
-rw-r--r--@  1 zero-suminc.  staff   636 Nov 19 04:42 required-examples.json
-rw-r--r--@  1 zero-suminc.  staff  1311 Nov 19 03:24 scale.json
drwxr-xr-x@  8 zero-suminc.  staff   256 Nov 19 05:10 script
drwxr-xr-x@  8 zero-suminc.  staff   256 Nov 19 05:13 still
drwxr-xr-x@  8 zero-suminc.  staff   256 Nov 19 05:14 video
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
/bin/zsh -lc 'cat 07-outputs/acceptance-01/product/{fidelity.md,claims.md} 07-outputs/acceptance-01/product/v2/{reviewer-note.md,diff.md,claims.md}' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
| B01 | Every request sits in one conversation list, one thread per customer | dom: `Conversations`; `Linnea Castellanos`; `Teo Lindqvist` | ok |
| B02 | Each row carries status chips: who needs a reply, what is a draft | dom: `Needs reply`; `Needs review`; `Website visitor` | ok |
| B03 | The page says what the inbox is | dom: `Website requests and your replies, one thread per customer.` | ok |

Simplified: Sidebar, page header, search, transcripts tab and rows below the fourth are not drawn. Colours, type and corner radii use the engine's brand tokens, not the product's.

## State `thread-open` (scene s03-thread)

- Receipt `R03`: click conversation Linnea Castellanos at 2026-11-19T16:41:24Z, http://127.0.0.1:3231/inbox/c_5e0c1a2b-7d3f-4c8a-9b1e-000000000015, viewport 1440x900
- Build ID `26a948cc7097`; screenshot `07-outputs/acceptance-01/product/capture/shots/thread-open.png` (sha256 `103b16afb386903e`); DOM text `07-outputs/acceptance-01/product/capture/dom/thread-open.txt` (sha256 `350115472aab2b2e`)
- Captured files match the receipt hashes: yes

| id | behaviour | evidence | result |
|---|---|---|---|
| B04 | The thread opens on the customer's own request, with their email | dom: `Linnea Castellanos`; `linnea.castellanos@example.com`; `Website request` | ok |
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
| B08 | Approving is a separate action and the screen says it queues delivery | dom: `Approving queues it for delivery by email.`; `Discard`; `Approve and queue` | ok |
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
| B15 | The same inbox renders at phone width (390x844) | dom: `Inbox`; `Linnea Castellanos`; `Needs reply` | ok |

Simplified: A drawn phone frame stands in for the real device; the navigation bar shows the product's tab names only.

## Jev check: capture against rendered frame

Each pair is the real screenshot and the frame of the film where the scene's end state is on screen, for every delivered version and format. Jev picks which description matches each image, among near-miss descriptions of other states. A pair is consistent when Jev's top choice is the true state for both images. `engine product check` re-derives every pair from the shipped files and the engine run log.

| version | format | scene | state | capture says | film says | consistent |
|---|---|---|---|---|---|---|
| v1 | 16x9 | s02-inbox | inbox-list | inbox-list (1.00) | inbox-list (1.00) | yes |
| v1 | 16x9 | s03-thread | thread-open | thread-open (1.00) | thread-open (0.95) | yes |
| v1 | 16x9 | s04-draft | draft-saved | draft-saved (1.00) | draft-saved (1.00) | yes |
| v1 | 16x9 | s05-approve | approved-queued | approved-queued (0.98) | approved-queued (0.97) | yes |
| v1 | 16x9 | s06-agents | agents | agents (1.00) | agents (1.00) | yes |
| v1 | 16x9 | s07-phone | phone-inbox | phone-inbox (0.98) | phone-inbox (0.99) | yes |
| v1 | 1x1 | c02-draft | draft-saved | draft-saved (1.00) | draft-saved (1.00) | yes |
| v1 | 1x1 | c03-approve | approved-queued | approved-queued (0.98) | approved-queued (1.00) | yes |
| v1 | 1x1 | c04-agents | agents | agents (1.00) | agents (1.00) | yes |
| v1 | 9x16 | c02-draft | draft-saved | draft-saved (1.00) | draft-saved (1.00) | yes |
| v1 | 9x16 | c03-approve | approved-queued | approved-queued (0.98) | approved-queued (1.00) | yes |
| v1 | 9x16 | c04-agents | agents | agents (1.00) | agents (1.00) | yes |
| v2 | 16x9 | s02-inbox | inbox-list | inbox-list (1.00) | inbox-list (1.00) | yes |
| v2 | 16x9 | s03-thread | thread-open | thread-open (1.00) | thread-open (0.95) | yes |
| v2 | 16x9 | s04-draft | draft-saved | draft-saved (1.00) | draft-saved (1.00) | yes |
| v2 | 16x9 | s05-approve | approved-queued | approved-queued (0.98) | approved-queued (0.96) | yes |
| v2 | 16x9 | s06-agents | agents | agents (1.00) | agents (1.00) | yes |
| v2 | 16x9 | s07-phone | phone-inbox | phone-inbox (0.98) | phone-inbox (0.99) | yes |
| v2 | 1x1 | c02-draft | draft-saved | draft-saved (1.00) | draft-saved (1.00) | yes |
| v2 | 1x1 | c03-approve | approved-queued | approved-queued (0.98) | approved-queued (1.00) | yes |
| v2 | 1x1 | c04-agents | agents | agents (1.00) | agents (1.00) | yes |
| v2 | 9x16 | c02-draft | draft-saved | draft-saved (1.00) | draft-saved (1.00) | yes |
| v2 | 9x16 | c03-approve | approved-queued | approved-queued (0.98) | approved-queued (1.00) | yes |
| v2 | 9x16 | c04-agents | agents | agents (1.00) | agents (1.00) | yes |

Pairs consistent: **24 of 24**. Raw answers: `07-outputs/acceptance-01/product/jev.json`.

## Not recreated

The film draws no state that has no capture. It does not show the calendar, customer records, the site editor, billing or any helper run, and it says nothing about them. The label `SIMPLIFIED RECREATION` stays on screen in every scene.
# Claims: every on-screen line, and what proves it

Read with `05-brand/claims.md`. A person reads this table, checks the proof column against the footage and approves it in the engine's Slack thread. An agent does not approve it.

## Claims and proofs

| id | claim | rests on | behaviours | proof | evidence ok |
|---|---|---|---|---|---|
| C01 | A person decides what goes to a customer. | Owner approval gate in the product | B08, B10, B14 | claims.md: 'An agent did X without being asked' is not made; the line says a person decides. | yes |
| C02 | Website requests and replies sit in one thread per customer. | Inbox list shows one conversation per customer | B01, B03 | capture R02, DOM text 'Website requests and your replies, one thread per customer.' | yes |
| C03 | The thread shows the request and the booked showroom visit. | Thread view shows request and booking | B04, B05 | capture R03 | yes |
| C04 | A reply is saved as a draft first; approving queues it for delivery by email. | Draft state, Approve is separate | B07, B08, B09 | capture R04 and the product's e2e spec | yes |
| C05 | Nothing sends until a person says yes: one tap on Approve and queue queues the reply. | Approve and queue action | B10, B11, B12 | capture R05 and the product's e2e spec. Queued is not sent: the film says queued. | yes |
| C06 | Helpers draft; nothing they write reaches a customer until an owner approves it. | Agents page statement | B13, B14 | capture R06, DOM text 'Nothing they write reaches a customer until an owner approves it.' | yes |
| C07 | The same threads show on a phone-width screen. | Responsive layout at 390x844 | B15 | capture R07 | yes |
| C08 | The film is a simplified recreation of a pilot build with an invented business; name and price are not shown yet. | Label and withheld state | none | claims.md rules 3 and 6; the label chip is on every frame | yes |

## Every line of words on screen

| scene | format | where | line | claim ids |
|---|---|---|---|---|
| s01-hook | 16x9 | headline | A customer asks. A person decides. | C01 |
| s01-hook | 16x9 | support | A look at the owner dashboard we are piloting, drawn from the real build. | C01 |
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
| s07-phone | 16x9 | headline | The same inbox, in a pocket. | C07 |
| s07-phone | 16x9 | support | The same threads on a phone-width screen. | C07 |
| s08-close | 16x9 | headline | A simplified recreation of the real build. | C08 |
| s08-close | 16x9 | support | Invented business, real captures. The name and the price are not shown yet. | C08 |
| c01-hook | 1x1 | headline | A customer asks. A person decides. | C01 |
| c01-hook | 1x1 | support | Drawn from the real pilot build. | C01 |
| c02-draft | 1x1 | headline | A reply is written, then it waits. | C04 |
| c02-draft | 1x1 | support | Saved as a draft first. | C04 |
| c03-approve | 1x1 | headline | Nothing sends until a person says yes. | C05 |
| c03-approve | 1x1 | support | Approve and queue, and it is queued. | C05 |
| c04-agents | 1x1 | headline | Helpers draft. Owners approve. | C06 |
| c04-agents | 1x1 | support | Owners approve every reply. | C06 |
| c05-close | 1x1 | headline | A simplified recreation. | C08 |
| c05-close | 1x1 | support | Invented business. Name and price not shown yet. | C08 |
| c01-hook | 9x16 | headline | A customer asks. A person decides. | C01 |
| c01-hook | 9x16 | support | Drawn from the real pilot build. | C01 |
| c02-draft | 9x16 | headline | A reply is written, then it waits. | C04 |
| c02-draft | 9x16 | support | Saved as a draft first. | C04 |
| c03-approve | 9x16 | headline | Nothing sends until a person says yes. | C05 |
| c03-approve | 9x16 | support | Approve and queue, and it is queued. | C05 |
| c04-agents | 9x16 | headline | Helpers draft. Owners approve. | C06 |
| c04-agents | 9x16 | support | Owners approve every reply. | C06 |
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

- Digest of this version: `6d2d38a8e755`
- [ ] Reviewed by a person (recorded in `claims-tick.json`; this box is never read by the check)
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

- 16x9: v1 `9726fbcb319c3cd7`, v2 `62df367a85245dff`
- 1x1: v1 `f00b6575d99bfd1c`, v2 `5dba421f0d5d9889`
- 9x16: v1 `a834be32e0c06e2e`, v2 `5cb4f078a5b766f7`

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
# Claims: every on-screen line, and what proves it

Read with `05-brand/claims.md`. A person reads this table, checks the proof column against the footage and approves it in the engine's Slack thread. An agent does not approve it.

## Claims and proofs

| id | claim | rests on | behaviours | proof | evidence ok |
|---|---|---|---|---|---|
| C01 | A person decides what goes to a customer. | Owner approval gate in the product | B08, B10, B14 | claims.md: 'An agent did X without being asked' is not made; the line says a person decides. | yes |
| C02 | Website requests and replies sit in one thread per customer. | Inbox list shows one conversation per customer | B01, B03 | capture R02, DOM text 'Website requests and your replies, one thread per customer.' | yes |
| C03 | The thread shows the request and the booked showroom visit. | Thread view shows request and booking | B04, B05 | capture R03 | yes |
| C04 | A reply is saved as a draft first; approving queues it for delivery by email. | Draft state, Approve is separate | B07, B08, B09 | capture R04 and the product's e2e spec | yes |
| C05 | Nothing sends until a person says yes: one tap on Approve and queue queues the reply. | Approve and queue action | B10, B11, B12 | capture R05 and the product's e2e spec. Queued is not sent: the film says queued. | yes |
| C06 | Helpers draft; nothing they write reaches a customer until an owner approves it. | Agents page statement | B13, B14 | capture R06, DOM text 'Nothing they write reaches a customer until an owner approves it.' | yes |
| C07 | The same threads show on a phone-width screen. | Responsive layout at 390x844 | B15 | capture R07 | yes |
| C08 | The film is a simplified recreation of a pilot build with an invented business; name and price are not shown yet. | Label and withheld state | none | claims.md rules 3 and 6; the label chip is on every frame | yes |

## Every line of words on screen

| scene | format | where | line | claim ids |
|---|---|---|---|---|
| s01-hook | 16x9 | headline | A customer asks. A person decides. | C01 |
| s01-hook | 16x9 | support | A look at the owner dashboard we are piloting, drawn from the real build. | C01 |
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
| s07-phone | 16x9 | headline | The same inbox, in a pocket. | C07 |
| s07-phone | 16x9 | support | The same threads on a phone-width screen. | C07 |
| s08-close | 16x9 | headline | A simplified recreation of the real build. | C08 |
| s08-close | 16x9 | support | Invented business, real captures. The name and the price are not shown yet. | C08 |
| c01-hook | 1x1 | headline | A customer asks. A person decides. | C01 |
| c01-hook | 1x1 | support | Drawn from the real pilot build. | C01 |
| c02-draft | 1x1 | headline | A reply is written, then it waits. | C04 |
| c02-draft | 1x1 | support | Saved as a draft first. | C04 |
| c03-approve | 1x1 | headline | Nothing goes out until a person approves. | C05 |
| c03-approve | 1x1 | support | Approve and queue, and it is queued. | C05 |
| c04-agents | 1x1 | headline | Helpers draft. Owners approve. | C06 |
| c04-agents | 1x1 | support | Owners approve every reply. | C06 |
| c05-close | 1x1 | headline | A simplified recreation. | C08 |
| c05-close | 1x1 | support | Invented business. Name and price not shown yet. | C08 |
| c01-hook | 9x16 | headline | A customer asks. A person decides. | C01 |
| c01-hook | 9x16 | support | Drawn from the real pilot build. | C01 |
| c02-draft | 9x16 | headline | A reply is written, then it waits. | C04 |
| c02-draft | 9x16 | support | Saved as a draft first. | C04 |
| c03-approve | 9x16 | headline | Nothing goes out until a person approves. | C05 |
| c03-approve | 9x16 | support | Approve and queue, and it is queued. | C05 |
| c04-agents | 9x16 | headline | Helpers draft. Owners approve. | C06 |
| c04-agents | 9x16 | support | Owners approve every reply. | C06 |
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

- Digest of this version: `d19a29a54147`
- [ ] Reviewed by a person (recorded in `claims-tick.json`; this box is never read by the check)

exec
/bin/zsh -lc "jq -c 'keys' 08-audit/acceptance-01/decisions.jsonl | sort | uniq -c; rg -in 'claims|product' 08-audit/acceptance-01/decisions.jsonl | cut -c1-1500" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   8 ["carrier","digest","files","how","id","kind","reason","rubric","state","what","who"]
   4 ["carrier","how","id","kind","rubric","state","what","who"]
  29 ["carrier","id","kind","rubric","source","what","who"]
3:{"carrier":"decisions","digest":"c1323da73d86","files":{"07-outputs/acceptance-01/aeo/HUMAN-needed.json":"cbbb952ecc79b4fc0aeede0112c3267ad2a393c1f74712c8e35b9a4b3fd7211a","07-outputs/acceptance-01/aeo/claim-check.json":"d8f8a4d07e9b3baa890f9cd39c88dcefc19ae97ce6010bbcbecf73b3b74ff524","07-outputs/acceptance-01/aeo/evidence/snapshots/about.txt":"05f60660784d371668ab39aa3a645ddcde48811725304f9f87f6c0879bb34d30","07-outputs/acceptance-01/aeo/evidence/snapshots/agencies.txt":"a31bb1aa63923c542e5f6a03f2a942010990d81030a64fdf5f428dc4cf8a2d20","07-outputs/acceptance-01/aeo/evidence/snapshots/github.txt":"92b43b74a7e4b177452bfd543b904d05ef0a2b7511e09280203092c0ac97ddf0","07-outputs/acceptance-01/aeo/evidence/snapshots/home.txt":"be30c02dc4761d9ac51fb8072e770d4ab5bbcc763afb27c81c032875fadb71ba","07-outputs/acceptance-01/aeo/evidence/snapshots/icon.txt":"7f1a3864513493b9188289d1235a3aab4d92bdd7a15f705a5c41643c536db9a8","07-outputs/acceptance-01/aeo/evidence/snapshots/jewelers.txt":"1f1ac6b8bf6603e47913d320d28d8c9a15a18ba8b32d5c460b23b42f85141562","07-outputs/acceptance-01/aeo/evidence/snapshots/process.txt":"5f7b941d74b2ab0f3eb9ae8484db845600118483277502942eb61cc119a41318","07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/claims.md":"edc74345421a2b3da105798a7385ca152dec8dc5603a231a62ffb0e276405931","07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/evidence.md":"8df757b6dd15f9312e14e9dee609ee5121085f2606e0f57bf39b68f909eb7900","07
4:{"carrier":"decisions","digest":"dc4f17e24c8e","files":{"07-outputs/acceptance-01/day01/v1/final-9x16.mp4":"fefd6e0192cfd918ea32f75528777de7e1714bf3d5d754a2bc54536b6441741c","07-outputs/acceptance-01/product/film-16x9.mp4":"9726fbcb319c3cd7111dc5a87d09030d138d368311d2b730e28011af32de93c4"},"how":"reply exactly `approve dc4f17e24c8e` in the card thread (#agent-inbox)","id":"I3-video-devin","kind":"outstanding","reason":"no recorded decision","rubric":["I3"],"state":"outstanding","what":"Devin plays both complete films with sound at phone size and would post them as is (score 4 or 5 of 5).","who":["devin"]}
5:{"carrier":"decisions","digest":"d083129496c9","files":{"07-outputs/acceptance-01/day01/v1/final-9x16.mp4":"fefd6e0192cfd918ea32f75528777de7e1714bf3d5d754a2bc54536b6441741c","07-outputs/acceptance-01/product/film-16x9.mp4":"9726fbcb319c3cd7111dc5a87d09030d138d368311d2b730e28011af32de93c4"},"how":"reply exactly `approve d083129496c9` in the card thread (#agent-inbox)","id":"I3-video-second","kind":"outstanding","reason":"no recorded decision","rubric":["I3"],"state":"outstanding","what":"Alex or Meagan plays both films with sound at phone size and would post them as is (4 or 5 of 5). Neither has a Slack user ID in people.json yet.","who":["alex","meagan"]}
6:{"carrier":"decisions","digest":"4e649e1f902d","files":{"07-outputs/acceptance-01/aeo/HUMAN-needed.json":"cbbb952ecc79b4fc0aeede0112c3267ad2a393c1f74712c8e35b9a4b3fd7211a","07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/claims.md":"edc74345421a2b3da105798a7385ca152dec8dc5603a231a62ffb0e276405931","07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/evidence.md":"8df757b6dd15f9312e14e9dee609ee5121085f2606e0f57bf39b68f909eb7900","07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/index.html":"18192d4ae459782671dd36a8aff0af4ec2838c9c303daff82bf6e9c70ee53c06","07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/page.md":"2af097e888f3507e54244113f05fed4bfadc48157dee617dd167624cecc851f8","07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/schema.jsonld":"dc88788858ca4625a7062f1728fb02bb6d6a39d9a39e1fbaa8d148eeedada57c","07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/claims.md":"1f9c5769d62c14efed44b69e43f3d1c89f1636dd205f160879b3b25fd0483b06","07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/evidence.md":"2be25e951abbeb8d27134cc496b4acea8f5e907ac1541626b624fe0f6b5d83ca","07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/index.html":"20b651edbfbe76a665a759e47ae675444de04456b4d1d10ef66899d2f599778f","07-outputs/acceptance-01/aeo/pages/fix-costliest-work
8:{"carrier":"decisions","digest":"23e4b425af46","files":{"07-outputs/acceptance-01/email/HUMAN-needed.json":"cf9809695e41d6219ea0a1ea280169379923e224a69ed0ebebfc26b77990f3db","07-outputs/acceptance-01/email/claims.json":"39accdaf28373f954760f86bc8d14c7f50d0fc56ae8745a287b1766d4bdb9067","07-outputs/acceptance-01/email/cold-a-2.eml":"38d680ae15c65f3f3f4b0f73f586ebdcee7ac4f49d4f11c675776c0014da6c60","07-outputs/acceptance-01/email/cold-a-3.eml":"9916dffc830d6d470baffddd12264c47d60a84699efb89bf1a7dcb0efed422ea","07-outputs/acceptance-01/email/cold-b-1.eml":"dbd26fd8cbbb5893e4a0957cc828329074a057707576cc3d94b8dee531d69742","07-outputs/acceptance-01/email/cold-b-2.eml":"85dbcd58916b5b247c9e2c2daee6abb720c03d6b05d8c597f970b0ca586ea5f0","07-outputs/acceptance-01/email/cold-b-3.eml":"6f036d1478e5fa3bd07db7e6c8aaa7d97f81c2e8745b11665fe782fa7df5275d","07-outputs/acceptance-01/email/cold.eml":"4e5d51381c80bfa6f9ee5e9f5a6714ebd90fdb1d086ed1a7572f255ffd17de25","07-outputs/acceptance-01/email/evidence/evidence-index.json":"910a4d5e85bbb2e4554a065def811b97c82a2fdedbca25f194a0e53ea4d5be6f","07-outputs/acceptance-01/email/evidence/pages.json":"75bb15209924a4663e72cbb516c1254ea3170f4304f5b5138ba9ba66563e6c4b","07-outputs/acceptance-01/email/evidence/snapshots/evensen-about.txt":"476fd7d8b7cee66d328d2507f548578fe2e121626118e3c8d251658b817de096","07-outputs/acceptance-01/email/evidence/snapshots/evensen-home.txt":"e9571cda7a360e028e7cb47bbffd464b55a5d22b2cc61f2d8f5eeb8d92150089","07-outputs/acce
11:{"carrier":"engine product tick (Slack thread in #agent-inbox)","how":"bin/engine product tick request; reply `approve <digest>`; bin/engine product tick apply","id":"E2-claims-tick","kind":"external","rubric":["E2"],"state":"outstanding","what":"Approve the product film claims against the film.","who":["devin","alex","meagan"]}
13:{"carrier":"own","id":"aeo:H1","kind":"outstanding","rubric":[],"source":"07-outputs/acceptance-01/aeo/HUMAN-needed.json","what":"Tick every claim in each page's claims.md: replace the last-column text with `[x] <name> <YYYY-MM-DD>` after reading the quote in its evidence snapshot. 85 claims across 3 pages have no tick. `engine aeo lint --require-tick` fails until they do.","who":"Meagan (ZAB-69)"}
18:{"carrier":"own","id":"email:H3","kind":"outstanding","rubric":[],"source":"07-outputs/acceptance-01/email/HUMAN-needed.json","what":"Cold mail only: clear ZAB-51 (product name), ZAB-40 (mailboxes and tool) and ZAB-41 (first batch) in 06-templates/email/blockers.json, with the evidence for each.","who":"cleared_by and evidence per ticket"}
22:{"carrier":"own","id":"product:H1","kind":"outstanding","rubric":["E2"],"source":"07-outputs/acceptance-01/product/HUMAN-needed.json","what":"Approve the claims. Read `claims.md` against the film, then: `engine product tick request` posts a card with a digest to #agent-inbox; a person named in `05-brand/people.json` replies `approve <digest>` in that thread; `engine product tick apply` records it. An agent never approves it, and any change to a film or a claim line voids the approval. The film is not cleared to post until this is done.","who":"Alex, Meagan or Devin"}
23:{"carrier":"own","id":"product:H2","kind":"outstanding","rubric":["E1"],"source":"07-outputs/acceptance-01/product/HUMAN-needed.json","what":"Replace the stand-in hook footage when the team has filmed: `engine product swap-footage <clip.mp4> --kind phone`, then `engine product build`. The film in this folder uses `internal_rehearsal` material (invented business, screen captures of the real build). The pipeline needs no other change.","who":"the team (phone footage)"}
24:{"carrier":"own","id":"product:H3","kind":"outstanding","rubric":["E1"],"source":"07-outputs/acceptance-01/product/HUMAN-needed.json","what":"Licence for the brand display face Lyondisplay. The film uses Cormorant Garamond (SIL OFL 1.1) as the stand-in named in `05-brand/`; replace the file in `05-brand/fonts` once licensed and rebuild.","who":"Devin"}
25:{"carrier":"own","id":"product:H4","kind":"outstanding","rubric":["E3"],"source":"07-outputs/acceptance-01/product/HUMAN-needed.json","what":"The real ZAB-39 demo does not exist yet. When it does: add its origin to `03-pipelines/product/demo-origins.json`, `engine product capture --url <demo URL>`, then `engine product build`. Capture refuses any page that is not a fictional-tenant demo; fidelity is recomputed from the new captures and any behaviour the new build lacks fails the check.","who":"the ZAB-39 owner"}
26:{"carrier":"own","id":"product:H5","kind":"outstanding","rubric":["E1"],"source":"07-outputs/acceptance-01/product/HUMAN-needed.json","what":"The product name and the price are not approved. They stay out of every frame (`NAME PENDING`, `PRICE PENDING`) until `name_approved` and `price_approved` are set to true in `05-brand/brand.json` by a person, with the name filled in.","who":"Alex and Devin"}
27:{"carrier":"own","id":"product:H6","kind":"outstanding","rubric":["E1"],"source":"07-outputs/acceptance-01/product/HUMAN-needed.json","what":"Large files: `film-16x9.mp4`, `vertical-9x16.mp4` and `film-1x1.mp4` (and v2/) are about 60-80 MB each. `.gitignore` un-ignores 07-outputs/**/*.mp4 except final-9x16.mp4; add ignore lines for these before committing, and keep the proxy-*.mp4 files (under 4 MB) committable.","who":"the orchestrator"}
28:{"carrier":"own","id":"product:H1","kind":"outstanding","rubric":["E2"],"source":"07-outputs/acceptance-01/product/v2/HUMAN-needed.json","what":"Approve the claims. Read `claims.md` against the film, then: `engine product tick request` posts a card with a digest to #agent-inbox; a person named in `05-brand/people.json` replies `approve <digest>` in that thread; `engine product tick apply` records it. An agent never approves it, and any change to a film or a claim line voids the approval. The film is not cleared to post until this is done.","who":"Alex, Meagan or Devin"}
29:{"carrier":"own","id":"product:H2","kind":"outstanding","rubric":["E1"],"source":"07-outputs/acceptance-01/product/v2/HUMAN-needed.json","what":"Replace the stand-in hook footage when the team has filmed: `engine product swap-footage <clip.mp4> --kind phone`, then `engine product build`. The film in this folder uses `internal_rehearsal` material (invented business, screen captures of the real build). The pipeline needs no other change.","who":"the team (phone footage)"}
30:{"carrier":"own","id":"product:H3","kind":"outstanding","rubric":["E1"],"source":"07-outputs/acceptance-01/product/v2/HUMAN-needed.json","what":"Licence for the brand display face Lyondisplay. The film uses Cormorant Garamond (SIL OFL 1.1) as the stand-in named in `05-brand/`; replace the file in `05-brand/fonts` once licensed and rebuild.","who":"Devin"}
31:{"carrier":"own","id":"product:H4","kind":"outstanding","rubric":["E3"],"source":"07-outputs/acceptance-01/product/v2/HUMAN-needed.json","what":"The real ZAB-39 demo does not exist yet. When it does: add its origin to `03-pipelines/product/demo-origins.json`, `engine product capture --url <demo URL>`, then `engine product build`. Capture refuses any page that is not a fictional-tenant demo; fidelity is recomputed from the new captures and any behaviour the new build lacks fails the check.","who":"the ZAB-39 owner"}
32:{"carrier":"own","id":"product:H5","kind":"outstanding","rubric":["E1"],"source":"07-outputs/acceptance-01/product/v2/HUMAN-needed.json","what":"The product name and the price are not approved. They stay out of every frame (`NAME PENDING`, `PRICE PENDING`) until `name_approved` and `price_approved` are set to true in `05-brand/brand.json` by a person, with the name filled in.","who":"Alex and Devin"}
33:{"carrier":"own","id":"product:H6","kind":"outstanding","rubric":["E1"],"source":"07-outputs/acceptance-01/product/v2/HUMAN-needed.json","what":"Large files: `film-16x9.mp4`, `vertical-9x16.mp4` and `film-1x1.mp4` (and v2/) are about 60-80 MB each. `.gitignore` un-ignores 07-outputs/**/*.mp4 except final-9x16.mp4; add ignore lines for these before committing, and keep the proxy-*.mp4 files (under 4 MB) committable.","who":"the orchestrator"}

exec
/bin/zsh -lc "ls -A 08-audit/acceptance-01/blind/still; jq 'keys, (.still // .types.still // .calibrations.still // empty)' 08-audit/acceptance-01/blind/calibration.json; ls -1 04-agents/judges/still; ls -la 08-audit/judge-runs/calibration-still-20261119T130328-3; cat 02-stack/budget.json; wc -c data/{,_rehearsal/}spend.jsonl; cat data/{,_rehearsal/}spend.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
[
  "generated_at",
  "note",
  "probe_id",
  "types"
]
{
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
}
anchors-private
anchors.json
calibration-history.jsonl
calibration.json
rubric.json
slop
total 32
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 05:13 .
drwxr-xr-x@ 38 zero-suminc.  staff  1216 Nov 19 05:06 ..
-rw-------@  1 zero-suminc.  staff     0 Nov 19 05:03 .ledger.lock
drwxr-xr-x@  6 zero-suminc.  staff   192 Nov 19 05:13 ballots
-rw-------@  1 zero-suminc.  staff  4718 Nov 19 05:13 calibration-result.json
drwxr-xr-x@  6 zero-suminc.  staff   192 Nov 19 05:03 judges
-rw-r--r--@  1 zero-suminc.  staff  2845 Nov 19 05:13 ledger.jsonl
-rw-------@  1 zero-suminc.  staff  1068 Nov 19 05:03 pack.json
drwxr-xr-x@  4 zero-suminc.  staff   128 Nov 19 05:13 sealed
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
    4807 data/spend.jsonl
     485 data/_rehearsal/spend.jsonl
    5292 total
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

exec
/bin/zsh -lc "python3 -B -c 'import json,pathlib
O=pathlib.Path(\"07-outputs/acceptance-01\")
for f in (\"product/scenes.json\",\"product/v2/scenes.json\",\"product/jev.json\",\"product/manifest.json\",\"product/v2/identity.json\",\"product/capture/receipts.json\",\"stills/jev.json\",\"stills/source/beat.json\",\"stills/audit.json\",\"stills/alt.json\",\"day01/v1/manifest.json\",\"day01/v1/edl.json\"):
 d=json.loads((O/f).read_bytes());print(f,list(d) if isinstance(d,dict) else str(d)[:400])
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
product/scenes.json ['encode', 'flags', 'formats', 'fps', 'schema', 'template', 'version']
product/v2/scenes.json ['changed_scenes', 'encode', 'flags', 'formats', 'fps', 'note', 'note_sha256', 'parent', 'schema', 'template', 'version']
product/jev.json ['consistent', 'created_at', 'judge', 'labels', 'min_probability', 'note', 'options', 'passed', 'receipts_sha256', 'schema', 'total', 'versions']
product/manifest.json ['ai_generated', 'approval_ref', 'content_digest', 'created_at', 'footage', 'higgsfield', 'hook_media', 'inputs', 'internal_rehearsal', 'judge', 'models', 'outputs', 'pipeline', 'prompt_versions', 'qc', 'rights', 'run_id', 'schema_version', 'tools', 'version']
product/v2/identity.json ['changed_scenes', 'films', 'formats', 'method', 'scenes_sha256', 'schema']
product/capture/receipts.json ['build', 'failed_receipts', 'preflight', 'receipts', 'schema', 'seconds', 'source', 'tool', 'url', 'viewports']
stills/jev.json ['alt', 'control', 'covers', 'created_at', 'ffmpeg', 'judge', 'min_probability', 'note', 'passed', 'schema']
stills/source/beat.json ['beat', 'carousel', 'covers']
stills/audit.json ['built_at', 'facts', 'files', 'schema']
stills/alt.json ['beat', 'items', 'note', 'schema']
day01/v1/manifest.json ['ai_generated', 'approval_ref', 'content_digest', 'created_at', 'final', 'higgsfield', 'inputs', 'internal_rehearsal', 'judge', 'models', 'outputs', 'pipeline', 'postable', 'postable_why', 'prompt_versions', 'qc', 'rights', 'run_id', 'schema_version', 'tools', 'version']
day01/v1/edl.json ['cuts', 'duration', 'first_word_s', 'fps', 'last_word_e', 'picked_takes', 'removed', 'schema', 'segments', 'settings', 'words']

exec
/bin/zsh -lc "for f in 07-outputs/acceptance-01/product/{,v2/}{film-16x9,vertical-9x16,film-1x1}.mp4; do ffprobe -v error -show_entries 'format=filename,duration,bit_rate:stream=codec_name,profile,width,height,pix_fmt,r_frame_rate,avg_frame_rate,nb_frames,bit_rate,sample_rate' -of compact \""'$f"; done; ls -l 07-outputs/acceptance-01/product/{,v2/}proxy*.mp4; command -v ffmpeg; command -v tesseract' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 80ms:
stream|codec_name=h264|profile=High|width=1920|height=1080|pix_fmt=yuv420p|r_frame_rate=30/1|avg_frame_rate=30/1|bit_rate=8826792|nb_frames=1950
stream|codec_name=aac|profile=LC|sample_rate=48000|r_frame_rate=0/0|avg_frame_rate=0/0|bit_rate=193806|nb_frames=3048
format|filename=07-outputs/acceptance-01/product/film-16x9.mp4|duration=65.000000|bit_rate=9029097
stream|codec_name=h264|profile=High|width=1080|height=1920|pix_fmt=yuv420p|r_frame_rate=30/1|avg_frame_rate=30/1|bit_rate=8739601|nb_frames=750
stream|codec_name=aac|profile=LC|sample_rate=48000|r_frame_rate=0/0|avg_frame_rate=0/0|bit_rate=193872|nb_frames=1173
format|filename=07-outputs/acceptance-01/product/vertical-9x16.mp4|duration=25.000000|bit_rate=8942367
stream|codec_name=h264|profile=High|width=1080|height=1080|pix_fmt=yuv420p|r_frame_rate=30/1|avg_frame_rate=30/1|bit_rate=8694971|nb_frames=750
stream|codec_name=aac|profile=LC|sample_rate=48000|r_frame_rate=0/0|avg_frame_rate=0/0|bit_rate=193872|nb_frames=1173
format|filename=07-outputs/acceptance-01/product/film-1x1.mp4|duration=25.000000|bit_rate=8897702
stream|codec_name=h264|profile=High|width=1920|height=1080|pix_fmt=yuv420p|r_frame_rate=30/1|avg_frame_rate=30/1|bit_rate=8826793|nb_frames=1950
stream|codec_name=aac|profile=LC|sample_rate=48000|r_frame_rate=0/0|avg_frame_rate=0/0|bit_rate=193806|nb_frames=3048
format|filename=07-outputs/acceptance-01/product/v2/film-16x9.mp4|duration=65.000000|bit_rate=9029098
stream|codec_name=h264|profile=High|width=1080|height=1920|pix_fmt=yuv420p|r_frame_rate=30/1|avg_frame_rate=30/1|bit_rate=8739599|nb_frames=750
stream|codec_name=aac|profile=LC|sample_rate=48000|r_frame_rate=0/0|avg_frame_rate=0/0|bit_rate=193872|nb_frames=1173
format|filename=07-outputs/acceptance-01/product/v2/vertical-9x16.mp4|duration=25.000000|bit_rate=8942373
stream|codec_name=h264|profile=High|width=1080|height=1080|pix_fmt=yuv420p|r_frame_rate=30/1|avg_frame_rate=30/1|bit_rate=8694971|nb_frames=750
stream|codec_name=aac|profile=LC|sample_rate=48000|r_frame_rate=0/0|avg_frame_rate=0/0|bit_rate=193872|nb_frames=1173
format|filename=07-outputs/acceptance-01/product/v2/film-1x1.mp4|duration=25.000000|bit_rate=8897687
-rw-r--r--@ 1 zero-suminc.  staff  792613 Nov 19 08:56 07-outputs/acceptance-01/product/proxy-16x9.mp4
-rw-r--r--@ 1 zero-suminc.  staff  395391 Nov 19 08:56 07-outputs/acceptance-01/product/proxy-1x1.mp4
-rw-r--r--@ 1 zero-suminc.  staff  404013 Nov 19 08:56 07-outputs/acceptance-01/product/proxy-9x16.mp4
-rw-r--r--@ 1 zero-suminc.  staff  793487 Nov 19 08:54 07-outputs/acceptance-01/product/v2/proxy-16x9.mp4
-rw-r--r--@ 1 zero-suminc.  staff  395287 Nov 19 08:54 07-outputs/acceptance-01/product/v2/proxy-1x1.mp4
-rw-r--r--@ 1 zero-suminc.  staff  405863 Nov 19 08:54 07-outputs/acceptance-01/product/v2/proxy-9x16.mp4
/opt/homebrew/bin/ffmpeg
/opt/homebrew/bin/tesseract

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
/bin/zsh -lc "jq '.flags, (.formats|to_entries[]| [.key,(.value|keys),(.value.scenes[0]//{}|keys)]), .formats[\"9x16\"].scenes[0]' 07-outputs/acceptance-01/product/scenes.json; cat 05-brand/safe-zones.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{
  "name_approved": false,
  "price_approved": false
}
[
  "16x9",
  [
    "render",
    "role",
    "scenes",
    "timeline"
  ],
  [
    "claims",
    "dur",
    "headline",
    "id",
    "kicker",
    "kind",
    "step",
    "support"
  ]
]
[
  "1x1",
  [
    "render",
    "role",
    "scenes",
    "timeline"
  ],
  [
    "claims",
    "dur",
    "headline",
    "id",
    "kicker",
    "kind",
    "support"
  ]
]
[
  "9x16",
  [
    "render",
    "role",
    "scenes",
    "timeline"
  ],
  [
    "claims",
    "dur",
    "headline",
    "id",
    "kicker",
    "kind",
    "support"
  ]
]
{
  "claims": [
    "C01"
  ],
  "dur": 4,
  "headline": "A customer asks. A person *decides.*",
  "id": "c01-hook",
  "kicker": "Product film",
  "kind": "hook",
  "support": "Drawn from the real pilot build."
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
/bin/zsh -lc "jq '.covers|type, (.[0] // .) ' 07-outputs/acceptance-01/stills/jev.json | head -130; cat 07-outputs/acceptance-01/stills/source/beat.json | tail -110; jq '.files|type, (keys|.[0:12])' 07-outputs/acceptance-01/stills/audit.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
jq: error (at 07-outputs/acceptance-01/stills/jev.json:418): Cannot index object with number (0)
"object"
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
        "could",
        "break it"
      ],
      "title": "20 could break it",
      "event": "Twenty of the 45 problems could have broken the build.",
      "distractors": [
        "20 could break us",
        "25 could break it",
        "20 would break it",
        "26 could break it",
        "20 could make it"
      ],
      "alt": "Near-black vertical cover with a faint violet glow at the lower right. At the top left, a small grey monospace label in capitals reads SECOND AI REVIEW, with a thin line under it. Below, a huge violet italic serif 20 on its own line, and under it two lines of large pale serif text: could, then break it. Near the bottom, a thin line, and under it a small violet monospace label in capitals reads BUILD LOG.",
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
          "label": "could break it"
        }
      ]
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

exec
/bin/zsh -lc "jq '.higgsfield,.hook_media,.footage' 07-outputs/acceptance-01/product/manifest.json; rg --files --no-ignore assets | rg -i 'broll|planted.name' | head -100" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
[
  {
    "cost_probe": "reused, not regenerated: no credits spent by this run",
    "credits": 22.5,
    "job_id": "25e3ae18-61c0-485d-85e1-00c825b1b83d",
    "model": "seedance_2_0",
    "prompt": "Slow locked-off macro shot of a machined block of dark graphite metal on a seamless near-black studio surface. A single thin line of violet light travels slowly across its brushed surface like an inspection beam, catching fine texture and a few drifting dust particles. Shallow depth of field, a soft violet glow far behind, restrained, cinematic, steady camera. Avoid: no people, no hands, no faces, no screens, no interface, no text, no logos."
  }
]
[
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
]
{
  "kind": "internal_rehearsal",
  "note": "hook is broll-01; all product screens are recreations of screen captures"
}
assets/renders/day-01/seeded/planted-name.mp4
assets/generated/broll-01/create.raw.txt
assets/generated/broll-01/clip.mp4
assets/generated/broll-01/manifest.json
assets/generated/broll-01/rights.json
assets/generated/broll-01/weekly-cap.json
assets/generated/broll-01/job.json
assets/generated/broll-01/ticket-note.md
assets/generated/broll-01/create.json
assets/generated/broll-01/cost-probe.txt
assets/generated/broll-01/USE.md
assets/generated/broll-01/frames/frame-1.png
assets/generated/broll-01/frames/frame-3.png
assets/generated/broll-01/frames/frame-2.png
assets/generated/broll-01/frames/frame-5.png
assets/generated/broll-01/frames/frame-4.png
assets/generated/broll-01/jev-frames.json
assets/generated/broll-01/intent.json

exec
/bin/zsh -lc "rg -n 'plant|name_approved|price_approved|canvas' 03-pipelines/product/{checks,claims,plan,qc}.py 06-templates/video/product-v1/template.py; rg --files --no-ignore 07-outputs assets 08-audit/gate-tests | rg -i 'planted|hg7' | head -120; cat 05-brand/brand.json | head -55" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/product/qc.py:3:E1 film: container, loudness, on-screen label, safe zones, v2 frame identity, planted name and price, HG7 on frames.
03-pipelines/product/qc.py:203:def run_check(*, skip_planted: bool = False, jev: bool = True, root: Path | None = None, tick_reader=None, people=None, runs_path: Path | None = None) -> dict:
03-pipelines/product/qc.py:226:    if not skip_planted:
03-pipelines/product/qc.py:227:        allc += checks.planted_checks(work / "planted", out / build.OUT_NAMES["16x9"])
03-pipelines/product/checks.py:288:# ---- HG7 on the shipped frames, and the planted-name self-test ---------------------------------
03-pipelines/product/checks.py:323:def planted_brand(dest: Path) -> Path:
03-pipelines/product/checks.py:326:    b["name_approved"], b["price_approved"] = False, False
03-pipelines/product/checks.py:344:def planted_clip(work: Path) -> Path:
03-pipelines/product/checks.py:345:    """A 2 s clip that draws a planted candidate name and a price, rendered by the same renderer."""
03-pipelines/product/checks.py:347:    proj = work / "planted-proj"
03-pipelines/product/checks.py:354:    (proj / "meta.json").write_text(json.dumps({"id": "planted", "name": "planted self-test"}))
03-pipelines/product/checks.py:355:    out = work / "planted.mp4"
03-pipelines/product/checks.py:358:        raise render.RenderError("planted clip render failed: " + (p.stdout + p.stderr)[-300:])
03-pipelines/product/checks.py:362:def planted_checks(work: Path, clean_video: Path | None = None) -> list[dict]:
03-pipelines/product/checks.py:363:    """The gate must FAIL a planted name and a planted price while the approved flags are false, and pass a clean frame.
03-pipelines/product/checks.py:368:    brand_path = planted_brand(work / "brand-planted" / "brand.json")
03-pipelines/product/checks.py:370:    doc["formats"]["16x9"]["scenes"][0]["planted"] = "Halcyon Ledger, only $49 a month"
03-pipelines/product/checks.py:374:    clip = planted_clip(work)
03-pipelines/product/checks.py:376:    ocr_findings, n = ocr_gate(clip, policy, hg7, 1.0, workdir=work / "planted-ocr")
03-pipelines/product/checks.py:384:    flags_true = dict(flags, name_approved=True, price_approved=True, name="Halcyon Ledger")
03-pipelines/product/checks.py:386:    out = [chk("planted.text-name", "E1", "planted name fails the text gate while name_approved is false", name_hit, "gate failed it" if name_hit else "gate passed it", "fail"),
03-pipelines/product/checks.py:387:           chk("planted.text-price", "E1", "planted price fails the text gate while price_approved is false", price_hit, "gate failed it" if price_hit else "gate passed it", "fail"),
03-pipelines/product/checks.py:388:           chk("planted.ocr-name", "E1", "planted name fails the OCR gate on rendered frames", ocr_name, f"{len(ocr_findings)} findings in {n} frames", "fail"),
03-pipelines/product/checks.py:389:           chk("planted.ocr-price", "E1", "planted price fails the OCR gate on rendered frames", ocr_price, f"{len(ocr_findings)} findings in {n} frames", "fail"),
03-pipelines/product/checks.py:390:           chk("planted.template-withholds", "E1", "template draws NAME PENDING and PRICE PENDING while the flags are false, and the value when true",
03-pipelines/product/checks.py:394:        out.append(chk("planted.control-clean", "E1", "the shipped film passes the same OCR gate (control)", not cf and cn > 0, f"{len(cf)} findings in {cn} frames", "0 findings", "; ".join(cf[:2])))
03-pipelines/product/plan.py:95:    return {"name_approved": brand.get("name_approved") is True, "price_approved": brand.get("price_approved") is True,
03-pipelines/product/plan.py:139:            for k in ("name", "price", "planted"):   # fields no template draws but a plan could try to smuggle in
03-pipelines/product/claims.py:29:    ("3", "No prices until approved", "`price_approved` is false. No currency symbol or amount is drawn; the close scene shows PRICE PENDING."),
03-pipelines/product/claims.py:31:    ("6", "No product name until picked", "`name_approved` is false. The close scene shows NAME PENDING."),
03-pipelines/product/claims.py:69:          "- Name flag `name_approved`: false. Price flag `price_approved`: false. A planted name or price fails the gate (`engine product check` proves it on a planted clip).", ""]
06-templates/video/product-v1/template.py:109:    return flags["name"] if flags.get("name_approved") is True and flags.get("name") else "NAME PENDING"
06-templates/video/product-v1/template.py:113:    return spec["price"] if flags.get("price_approved") is True and spec.get("price") else "PRICE PENDING"
06-templates/video/product-v1/template.py:356:    root_style = f"position:absolute;left:0;top:0;width:{W}px;height:{H}px;overflow:hidden;background:var(--canvas)"
06-templates/video/product-v1/template.py:362:<style>{font_css()}{tokens_css(brand)}*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:{W}px;height:{H}px;overflow:hidden;background:var(--canvas)}}
assets/renders/day-01/seeded/planted-secret.mp4
assets/renders/day-01/seeded/planted-secret-masked.mp4
assets/renders/day-01/seeded/planted-name.mp4
assets/product-work/qc/planted/planted-proj/meta.json
assets/product-work/qc/planted/planted.mp4
assets/product-work/qc/planted/brand-planted/claims.md
assets/product-work/qc/planted/brand-planted/brand.json
assets/product-work/qc/planted/planted-proj/index.html
assets/product-work/qc/planted/planted-proj/hyperframes.json
assets/product-work/qc/planted/planted-ocr/f0001.png
assets/product-work/qc/planted/planted-ocr/f0002.png
assets/product-work/qc/planted/clean-ocr/f0033.png
assets/product-work/qc/planted/clean-ocr/f0027.png
assets/product-work/qc/planted/clean-ocr/f0026.png
assets/product-work/qc/planted/clean-ocr/f0032.png
assets/product-work/qc/planted/clean-ocr/f0018.png
assets/product-work/qc/planted/clean-ocr/f0024.png
assets/product-work/qc/planted/clean-ocr/f0030.png
assets/product-work/qc/planted/clean-ocr/f0031.png
assets/product-work/qc/planted/clean-ocr/f0025.png
assets/product-work/qc/planted/clean-ocr/f0019.png
assets/product-work/qc/planted/clean-ocr/f0021.png
assets/product-work/qc/planted/clean-ocr/f0009.png
assets/product-work/qc/planted/clean-ocr/f0008.png
assets/product-work/qc/planted/clean-ocr/f0020.png
assets/product-work/qc/planted/clean-ocr/f0022.png
assets/product-work/qc/planted/clean-ocr/f0023.png
assets/product-work/qc/planted/clean-ocr/f0012.png
assets/product-work/qc/planted/clean-ocr/f0006.png
assets/product-work/qc/planted/clean-ocr/f0007.png
assets/product-work/qc/planted/clean-ocr/f0013.png
assets/product-work/qc/planted/clean-ocr/f0005.png
assets/product-work/qc/planted/clean-ocr/f0011.png
assets/product-work/qc/planted/clean-ocr/f0010.png
assets/product-work/qc/planted/clean-ocr/f0004.png
assets/product-work/qc/planted/clean-ocr/f0014.png
assets/product-work/qc/planted/clean-ocr/f0028.png
assets/product-work/qc/planted/clean-ocr/f0029.png
assets/product-work/qc/planted/clean-ocr/f0015.png
assets/product-work/qc/planted/clean-ocr/f0001.png
assets/product-work/qc/planted/clean-ocr/f0017.png
assets/product-work/qc/planted/clean-ocr/f0003.png
assets/product-work/qc/planted/clean-ocr/f0002.png
assets/product-work/qc/planted/clean-ocr/f0016.png
07-outputs/acceptance-01/intel/planted-test.json
07-outputs/acceptance-01/day01/seeded/planted-secret-frame.png
07-outputs/acceptance-01/day01/seeded/planted-secret-masked.png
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

exec
/bin/zsh -lc "jq '.versions|to_entries[0]|[.key,(.value|keys)]' 07-outputs/acceptance-01/product/jev.json; rg -in 'sol|claim.check' 07-outputs/acceptance-01/product/{fidelity.md,claims.md,manifest.json,jev.json} | cut -c1-400 | head -30; ls -1 08-audit/reviews; jq -c 'select((.rubric | tostring | contains(\"E2\"))) | {kind,state,who,what,id}' 08-audit/acceptance-01/decisions.jsonl; rg -ni 'claim.check|product.claim|claims.product|sol.claim' data/{runs,_rehearsal/runs,judgements,reviews}.jsonl | cut -c1-600 | head -45" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
[
  "v1",
  [
    "distinct_film_picks",
    "films",
    "pairs",
    "scenes_sha256"
  ]
]
P01-brief.md
P01-fixes.md
P01-sol.exit
P01-sol.md
P02-brief.md
P02-fixes.md
P02-sol.exit
P02-sol.md
P03-brief.md
P03-fixes.md
P03-sol.exit
P03-sol.md
P04-brief.md
P04-fixes.md
P04-sol.exit
P04-sol.md
P05-brief.md
P05-fixes.md
P05-sol.exit
P05-sol.md
P06-brief.md
P06-fixes.md
P06-sol.exit
P06-sol.md
P07-brief.md
P07-fixes.md
P07-sol.exit
P07-sol.md
P08-brief.md
P08-fixes.md
P08-sol.exit
P08-sol.md
P09-brief.md
P09-fixes.md
P09-sol.exit
P09-sol.md
P10-brief.md
P10-fixes.md
P10-sol.exit
P10-sol.md
P11-brief.md
P11-fixes.md
P11-sol.md
P12-brief.md
P12-fixes.md
P12-sol.exit
P12-sol.md
{"kind":"external","state":"outstanding","who":["devin","alex","meagan"],"what":"Approve the product film claims against the film.","id":"E2-claims-tick"}
{"kind":"outstanding","state":null,"who":"Alex, Meagan or Devin","what":"Approve the claims. Read `claims.md` against the film, then: `engine product tick request` posts a card with a digest to #agent-inbox; a person named in `05-brand/people.json` replies `approve <digest>` in that thread; `engine product tick apply` records it. An agent never approves it, and any change to a film or a claim line voids the approval. The film is not cleared to post until this is done.","id":"product:H1"}
{"kind":"outstanding","state":null,"who":"Alex, Meagan or Devin","what":"Approve the claims. Read `claims.md` against the film, then: `engine product tick request` posts a card with a digest to #agent-inbox; a person named in `05-brand/people.json` replies `approve <digest>` in that thread; `engine product tick apply` records it. An agent never approves it, and any change to a film or a claim line voids the approval. The film is not cleared to post until this is done.","id":"product:H1"}
data/runs.jsonl:508:{"created_at": "2026-11-19T11:59:20.904Z", "event": "start", "id": "run_2bf0b8d2cdce74d73b80", "idempotency_key": "aeo-20261119T115920Z-d4f66b:claim-check-sol:start", "pipeline": "aeo", "rights_note": "internal record; no third-party material", "run_id": "aeo-20261119T115920Z-d4f66b", "source_url": "internal:engine", "started_at": "2026-11-19T11:59:20.904Z", "status": "started", "step": "claim-check-sol"}
data/runs.jsonl:511:{"created_at": "2026-11-19T12:00:40.948Z", "data": {"backend": "codex", "output_chars": 3573, "output_sha256": "a42fffefeb1caf7033a5d7f230adfa4ef991268f325e09ba21d71ddafd8d7830", "prompt_chars": 7350, "prompt_sha256": "d0cd1834a1f4970d98b4dd695d8c2f8ea0744aa400b5b807c58ca4e04a02d412"}, "duration_s": 80.041, "env_report": {"billed_keys_present": false, "endpoint_hosts": [], "kept_vendor_keys": [], "parent_had_billed_key": false, "stripped_count": 164}, "event": "model_call", "exit_code": 0, "hosts": ["codex-cli-oauth"], "id": "run_9308334dede5cf91f3e4", "idempotency_key": "a
data/runs.jsonl:512:{"created_at": "2026-11-19T12:00:40.949Z", "duration_s": 80.045, "event": "end", "exit_code": 0, "finished_at": "2026-11-19T12:00:40.949Z", "id": "run_b8fc1b0dc6aa070a905a", "idempotency_key": "aeo-20261119T115920Z-d4f66b:claim-check-sol:end", "pipeline": "aeo", "rights_note": "internal record; no third-party material", "run_id": "aeo-20261119T115920Z-d4f66b", "source_url": "internal:engine", "started_at": "2026-11-19T11:59:20.904Z", "status": "ok", "step": "claim-check-sol"}
data/runs.jsonl:513:{"created_at": "2026-11-19T12:00:40.954Z", "event": "start", "id": "run_03e60a5e2f982b091967", "idempotency_key": "aeo-20261119T120040Z-a86b36:claim-check-sol:start", "pipeline": "aeo", "rights_note": "internal record; no third-party material", "run_id": "aeo-20261119T120040Z-a86b36", "source_url": "internal:engine", "started_at": "2026-11-19T12:00:40.954Z", "status": "started", "step": "claim-check-sol"}
data/runs.jsonl:514:{"created_at": "2026-11-19T12:01:33.634Z", "data": {"backend": "codex", "output_chars": 3037, "output_sha256": "2314a6fb5d64b21b7d7c6ab9cfebcaed00e015da515ffd28b48fcd924f40f30d", "prompt_chars": 6623, "prompt_sha256": "00b325091c2bf522471aa4170f95e0b183cf20319ebd9dda0aad55fa51682e07"}, "duration_s": 52.681, "env_report": {"billed_keys_present": false, "endpoint_hosts": [], "kept_vendor_keys": [], "parent_had_billed_key": false, "stripped_count": 164}, "event": "model_call", "exit_code": 0, "hosts": ["codex-cli-oauth"], "id": "run_9f4ca7d655a3fe6cb817", "idempotency_key": "a
data/runs.jsonl:515:{"created_at": "2026-11-19T12:01:33.637Z", "duration_s": 52.683, "event": "end", "exit_code": 0, "finished_at": "2026-11-19T12:01:33.637Z", "id": "run_19398ce7da30fa2b765b", "idempotency_key": "aeo-20261119T120040Z-a86b36:claim-check-sol:end", "pipeline": "aeo", "rights_note": "internal record; no third-party material", "run_id": "aeo-20261119T120040Z-a86b36", "source_url": "internal:engine", "started_at": "2026-11-19T12:00:40.954Z", "status": "ok", "step": "claim-check-sol"}
data/runs.jsonl:516:{"created_at": "2026-11-19T12:01:33.643Z", "event": "start", "id": "run_2404eff9b906a8efa9d0", "idempotency_key": "aeo-20261119T120133Z-0a339e:claim-check-sol:start", "pipeline": "aeo", "rights_note": "internal record; no third-party material", "run_id": "aeo-20261119T120133Z-0a339e", "source_url": "internal:engine", "started_at": "2026-11-19T12:01:33.643Z", "status": "started", "step": "claim-check-sol"}
data/runs.jsonl:523:{"created_at": "2026-11-19T12:02:25.467Z", "data": {"backend": "codex", "output_chars": 2635, "output_sha256": "b103baa5ef84641352d225d677d97def2a6a3bde3f030726269458e3aa6af337", "prompt_chars": 6503, "prompt_sha256": "3df941c5383a41b0bcee303c353b21b00de726eab0b17d6f940ec76aafe44144"}, "duration_s": 51.823, "env_report": {"billed_keys_present": false, "endpoint_hosts": [], "kept_vendor_keys": [], "parent_had_billed_key": false, "stripped_count": 164}, "event": "model_call", "exit_code": 0, "hosts": ["codex-cli-oauth"], "id": "run_c04409180c5b58f1e106", "idempotency_key": "a
data/runs.jsonl:524:{"created_at": "2026-11-19T12:02:25.469Z", "duration_s": 51.826, "event": "end", "exit_code": 0, "finished_at": "2026-11-19T12:02:25.469Z", "id": "run_3f391bb3ef36eb42277a", "idempotency_key": "aeo-20261119T120133Z-0a339e:claim-check-sol:end", "pipeline": "aeo", "rights_note": "internal record; no third-party material", "run_id": "aeo-20261119T120133Z-0a339e", "source_url": "internal:engine", "started_at": "2026-11-19T12:01:33.643Z", "status": "ok", "step": "claim-check-sol"}
data/runs.jsonl:549:{"created_at": "2026-11-19T12:03:25.997Z", "event": "start", "id": "run_f23e61be4029d47cafd7", "idempotency_key": "aeo-20261119T120325Z-970a0e:claim-check-sol:start", "pipeline": "aeo", "rights_note": "internal record; no third-party material", "run_id": "aeo-20261119T120325Z-970a0e", "source_url": "internal:engine", "started_at": "2026-11-19T12:03:25.997Z", "status": "started", "step": "claim-check-sol"}
data/runs.jsonl:550:{"created_at": "2026-11-19T12:04:18.102Z", "data": {"backend": "codex", "output_chars": 3974, "output_sha256": "52570784fd1ef6d574f55186f076bc3b6037b46e3d272f67eda20b36b38e690f", "prompt_chars": 8427, "prompt_sha256": "ae9ac763a1bcbfed77038dc6c94a0c220ac2774da076ee2f1c0bc219eec46675"}, "duration_s": 52.101, "env_report": {"billed_keys_present": false, "endpoint_hosts": [], "kept_vendor_keys": [], "parent_had_billed_key": false, "stripped_count": 164}, "event": "model_call", "exit_code": 0, "hosts": ["codex-cli-oauth"], "id": "run_173b116dccba72d00f11", "idempotency_key": "a
data/runs.jsonl:551:{"created_at": "2026-11-19T12:04:18.103Z", "duration_s": 52.105, "event": "end", "exit_code": 0, "finished_at": "2026-11-19T12:04:18.103Z", "id": "run_58b4684c5288edbac4b8", "idempotency_key": "aeo-20261119T120325Z-970a0e:claim-check-sol:end", "pipeline": "aeo", "rights_note": "internal record; no third-party material", "run_id": "aeo-20261119T120325Z-970a0e", "source_url": "internal:engine", "started_at": "2026-11-19T12:03:25.997Z", "status": "ok", "step": "claim-check-sol"}
data/runs.jsonl:552:{"created_at": "2026-11-19T12:04:18.109Z", "event": "start", "id": "run_45c5b563a83252323354", "idempotency_key": "aeo-20261119T120418Z-b186bc:claim-check-sol:start", "pipeline": "aeo", "rights_note": "internal record; no third-party material", "run_id": "aeo-20261119T120418Z-b186bc", "source_url": "internal:engine", "started_at": "2026-11-19T12:04:18.109Z", "status": "started", "step": "claim-check-sol"}
data/runs.jsonl:555:{"created_at": "2026-11-19T12:05:08.955Z", "data": {"backend": "codex", "output_chars": 3231, "output_sha256": "2675343129c8085bac13213a13e5e1c2b975ecb8cdb5c8ace09fafac9f746ebd", "prompt_chars": 7074, "prompt_sha256": "60ad06a891624e1ffbfbad56038b28965f82c496a5a8bebe7d9e786115d1c563"}, "duration_s": 50.846, "env_report": {"billed_keys_present": false, "endpoint_hosts": [], "kept_vendor_keys": [], "parent_had_billed_key": false, "stripped_count": 164}, "event": "model_call", "exit_code": 0, "hosts": ["codex-cli-oauth"], "id": "run_835327558c3f349feb13", "idempotency_key": "a
data/runs.jsonl:556:{"created_at": "2026-11-19T12:05:08.957Z", "duration_s": 50.848, "event": "end", "exit_code": 0, "finished_at": "2026-11-19T12:05:08.957Z", "id": "run_f64fb61b3f3ec578c5d2", "idempotency_key": "aeo-20261119T120418Z-b186bc:claim-check-sol:end", "pipeline": "aeo", "rights_note": "internal record; no third-party material", "run_id": "aeo-20261119T120418Z-b186bc", "source_url": "internal:engine", "started_at": "2026-11-19T12:04:18.109Z", "status": "ok", "step": "claim-check-sol"}
data/runs.jsonl:557:{"created_at": "2026-11-19T12:05:08.963Z", "event": "start", "id": "run_21ce34e8715afa999cbb", "idempotency_key": "aeo-20261119T120508Z-9a692c:claim-check-sol:start", "pipeline": "aeo", "rights_note": "internal record; no third-party material", "run_id": "aeo-20261119T120508Z-9a692c", "source_url": "internal:engine", "started_at": "2026-11-19T12:05:08.963Z", "status": "started", "step": "claim-check-sol"}
data/runs.jsonl:560:{"created_at": "2026-11-19T12:06:05.904Z", "data": {"backend": "codex", "output_chars": 2975, "output_sha256": "3b09a6acbb7e7f5c1ee8bd4403619c5ce730b7b87c8daa6a4130e78ffe70fc92", "prompt_chars": 6885, "prompt_sha256": "cb9f0824a92c73577752e350db2f1c64e8c901d9b449277c434a0024b8e2974e"}, "duration_s": 56.941, "env_report": {"billed_keys_present": false, "endpoint_hosts": [], "kept_vendor_keys": [], "parent_had_billed_key": false, "stripped_count": 164}, "event": "model_call", "exit_code": 0, "hosts": ["codex-cli-oauth"], "id": "run_4113425f733f488debf8", "idempotency_key": "a
data/runs.jsonl:561:{"created_at": "2026-11-19T12:06:05.905Z", "duration_s": 56.943, "event": "end", "exit_code": 0, "finished_at": "2026-11-19T12:06:05.905Z", "id": "run_2398ebd163341c705cba", "idempotency_key": "aeo-20261119T120508Z-9a692c:claim-check-sol:end", "pipeline": "aeo", "rights_note": "internal record; no third-party material", "run_id": "aeo-20261119T120508Z-9a692c", "source_url": "internal:engine", "started_at": "2026-11-19T12:05:08.963Z", "status": "ok", "step": "claim-check-sol"}
data/runs.jsonl:562:{"created_at": "2026-11-19T12:06:21.635Z", "event": "start", "id": "run_785038f299e650d4fedf", "idempotency_key": "aeo-20261119T120621Z-eea71f:claim-check-sol:start", "pipeline": "aeo", "rights_note": "internal record; no third-party material", "run_id": "aeo-20261119T120621Z-eea71f", "source_url": "internal:engine", "started_at": "2026-11-19T12:06:21.635Z", "status": "started", "step": "claim-check-sol"}
data/runs.jsonl:563:{"created_at": "2026-11-19T12:07:21.434Z", "data": {"backend": "codex", "output_chars": 3997, "output_sha256": "1448d68aa44c846dd02bacb2b12d67c9dba4de2b5f13e0df42c642306aaa2dd1", "prompt_chars": 8767, "prompt_sha256": "69db9a9c0dad68642a70db456e5fda601c5c31f8699c239cb8e8981dc9f90a27"}, "duration_s": 59.796, "env_report": {"billed_keys_present": false, "endpoint_hosts": [], "kept_vendor_keys": [], "parent_had_billed_key": false, "stripped_count": 164}, "event": "model_call", "exit_code": 0, "hosts": ["codex-cli-oauth"], "id": "run_e8902cc3ff21cdb7fbd7", "idempotency_key": "a
data/runs.jsonl:564:{"created_at": "2026-11-19T12:07:21.436Z", "duration_s": 59.8, "event": "end", "exit_code": 0, "finished_at": "2026-11-19T12:07:21.436Z", "id": "run_536d080e685a364b8323", "idempotency_key": "aeo-20261119T120621Z-eea71f:claim-check-sol:end", "pipeline": "aeo", "rights_note": "internal record; no third-party material", "run_id": "aeo-20261119T120621Z-eea71f", "source_url": "internal:engine", "started_at": "2026-11-19T12:06:21.635Z", "status": "ok", "step": "claim-check-sol"}
data/runs.jsonl:565:{"created_at": "2026-11-19T12:07:21.442Z", "event": "start", "id": "run_50d6ecfa77c58a2d08e6", "idempotency_key": "aeo-20261119T120721Z-5ec99a:claim-check-sol:start", "pipeline": "aeo", "rights_note": "internal record; no third-party material", "run_id": "aeo-20261119T120721Z-5ec99a", "source_url": "internal:engine", "started_at": "2026-11-19T12:07:21.442Z", "status": "started", "step": "claim-check-sol"}
data/runs.jsonl:569:{"created_at": "2026-11-19T12:08:14.031Z", "data": {"backend": "codex", "output_chars": 3532, "output_sha256": "abe70667c3f5f003b04c2c3036c1f955539f11d14abaed6d5e24ffbb2622ce35", "prompt_chars": 7555, "prompt_sha256": "7684d6bfefe92f09ac08d2b49ce41114121ac3c8b0c9c472f7be8b67fba1df17"}, "duration_s": 52.588, "env_report": {"billed_keys_present": false, "endpoint_hosts": [], "kept_vendor_keys": [], "parent_had_billed_key": false, "stripped_count": 164}, "event": "model_call", "exit_code": 0, "hosts": ["codex-cli-oauth"], "id": "run_1398100d9a9a17645a34", "idempotency_key": "a
data/runs.jsonl:570:{"created_at": "2026-11-19T12:08:14.032Z", "duration_s": 52.59, "event": "end", "exit_code": 0, "finished_at": "2026-11-19T12:08:14.032Z", "id": "run_f6e5a6afaef790d59564", "idempotency_key": "aeo-20261119T120721Z-5ec99a:claim-check-sol:end", "pipeline": "aeo", "rights_note": "internal record; no third-party material", "run_id": "aeo-20261119T120721Z-5ec99a", "source_url": "internal:engine", "started_at": "2026-11-19T12:07:21.442Z", "status": "ok", "step": "claim-check-sol"}
data/runs.jsonl:571:{"created_at": "2026-11-19T12:08:14.038Z", "event": "start", "id": "run_8e62f13d85a8b2d0eb01", "idempotency_key": "aeo-20261119T120814Z-cbb913:claim-check-sol:start", "pipeline": "aeo", "rights_note": "internal record; no third-party material", "run_id": "aeo-20261119T120814Z-cbb913", "source_url": "internal:engine", "started_at": "2026-11-19T12:08:14.038Z", "status": "started", "step": "claim-check-sol"}
data/runs.jsonl:573:{"created_at": "2026-11-19T12:09:03.731Z", "data": {"backend": "codex", "output_chars": 3103, "output_sha256": "6f800f01055658d0640f046add755861faa3c786968f021e50bac6325a16b80d", "prompt_chars": 7251, "prompt_sha256": "1e411cc2581f6799846cb327a7210b5c3469959c3f9d78ab3b25d4b775863ec0"}, "duration_s": 49.692, "env_report": {"billed_keys_present": false, "endpoint_hosts": [], "kept_vendor_keys": [], "parent_had_billed_key": false, "stripped_count": 164}, "event": "model_call", "exit_code": 0, "hosts": ["codex-cli-oauth"], "id": "run_40590f79b284ab5f8a8c", "idempotency_key": "a
data/runs.jsonl:574:{"created_at": "2026-11-19T12:09:03.732Z", "duration_s": 49.693, "event": "end", "exit_code": 0, "finished_at": "2026-11-19T12:09:03.732Z", "id": "run_6bd87301b24da2641349", "idempotency_key": "aeo-20261119T120814Z-cbb913:claim-check-sol:end", "pipeline": "aeo", "rights_note": "internal record; no third-party material", "run_id": "aeo-20261119T120814Z-cbb913", "source_url": "internal:engine", "started_at": "2026-11-19T12:08:14.038Z", "status": "ok", "step": "claim-check-sol"}
data/runs.jsonl:575:{"created_at": "2026-11-19T12:09:25.709Z", "event": "start", "id": "run_81132e3a7b9309dba641", "idempotency_key": "aeo-20261119T120925Z-a5e41c:claim-check-sol:start", "pipeline": "aeo", "rights_note": "internal record; no third-party material", "run_id": "aeo-20261119T120925Z-a5e41c", "source_url": "internal:engine", "started_at": "2026-11-19T12:09:25.709Z", "status": "started", "step": "claim-check-sol"}
data/runs.jsonl:584:{"created_at": "2026-11-19T12:10:30.439Z", "data": {"backend": "codex", "output_chars": 4025, "output_sha256": "912111ee2917e5386b5375b3915d0ea7cf458c744bbbda7ced46aa8171df983b", "prompt_chars": 8884, "prompt_sha256": "334970d602f725d0b2dcf9cb4eb41aab7f6ad6e284ce29a1d8778f0c8d75321a"}, "duration_s": 64.727, "env_report": {"billed_keys_present": false, "endpoint_hosts": [], "kept_vendor_keys": [], "parent_had_billed_key": false, "stripped_count": 164}, "event": "model_call", "exit_code": 0, "hosts": ["codex-cli-oauth"], "id": "run_780dfee46cddf38c1d79", "idempotency_key": "a
data/runs.jsonl:585:{"created_at": "2026-11-19T12:10:30.441Z", "duration_s": 64.732, "event": "end", "exit_code": 0, "finished_at": "2026-11-19T12:10:30.441Z", "id": "run_06bc4c469150f375f1d7", "idempotency_key": "aeo-20261119T120925Z-a5e41c:claim-check-sol:end", "pipeline": "aeo", "rights_note": "internal record; no third-party material", "run_id": "aeo-20261119T120925Z-a5e41c", "source_url": "internal:engine", "started_at": "2026-11-19T12:09:25.709Z", "status": "ok", "step": "claim-check-sol"}
data/runs.jsonl:586:{"created_at": "2026-11-19T12:10:30.447Z", "event": "start", "id": "run_73f459305696a91fa97e", "idempotency_key": "aeo-20261119T121030Z-d0119e:claim-check-sol:start", "pipeline": "aeo", "rights_note": "internal record; no third-party material", "run_id": "aeo-20261119T121030Z-d0119e", "source_url": "internal:engine", "started_at": "2026-11-19T12:10:30.447Z", "status": "started", "step": "claim-check-sol"}
data/runs.jsonl:589:{"created_at": "2026-11-19T12:11:18.598Z", "data": {"backend": "codex", "output_chars": 3488, "output_sha256": "f45925eeb3273ca9ecb2f5f064f38fe7a1bf8325ba2ec3d6e78ed3a8cc9856c1", "prompt_chars": 7555, "prompt_sha256": "7684d6bfefe92f09ac08d2b49ce41114121ac3c8b0c9c472f7be8b67fba1df17"}, "duration_s": 48.15, "env_report": {"billed_keys_present": false, "endpoint_hosts": [], "kept_vendor_keys": [], "parent_had_billed_key": false, "stripped_count": 164}, "event": "model_call", "exit_code": 0, "hosts": ["codex-cli-oauth"], "id": "run_30b5a6b503aa85e7df08", "idempotency_key": "ae
data/runs.jsonl:590:{"created_at": "2026-11-19T12:11:18.599Z", "duration_s": 48.152, "event": "end", "exit_code": 0, "finished_at": "2026-11-19T12:11:18.599Z", "id": "run_45d5d3ba887b8fa95c83", "idempotency_key": "aeo-20261119T121030Z-d0119e:claim-check-sol:end", "pipeline": "aeo", "rights_note": "internal record; no third-party material", "run_id": "aeo-20261119T121030Z-d0119e", "source_url": "internal:engine", "started_at": "2026-11-19T12:10:30.447Z", "status": "ok", "step": "claim-check-sol"}
data/runs.jsonl:591:{"created_at": "2026-11-19T12:11:18.604Z", "event": "start", "id": "run_46625a7b6722e799b3a1", "idempotency_key": "aeo-20261119T121118Z-63eb52:claim-check-sol:start", "pipeline": "aeo", "rights_note": "internal record; no third-party material", "run_id": "aeo-20261119T121118Z-63eb52", "source_url": "internal:engine", "started_at": "2026-11-19T12:11:18.604Z", "status": "started", "step": "claim-check-sol"}
data/runs.jsonl:604:{"created_at": "2026-11-19T12:12:13.820Z", "data": {"backend": "codex", "output_chars": 3131, "output_sha256": "50441ebf186af72da8dcfbf14f1e1e84d1a438f0955c06398a0b98205e39b154", "prompt_chars": 7251, "prompt_sha256": "1e411cc2581f6799846cb327a7210b5c3469959c3f9d78ab3b25d4b775863ec0"}, "duration_s": 55.216, "env_report": {"billed_keys_present": false, "endpoint_hosts": [], "kept_vendor_keys": [], "parent_had_billed_key": false, "stripped_count": 164}, "event": "model_call", "exit_code": 0, "hosts": ["codex-cli-oauth"], "id": "run_d6ed695f970c560960ff", "idempotency_key": "a
data/runs.jsonl:605:{"created_at": "2026-11-19T12:12:13.822Z", "duration_s": 55.218, "event": "end", "exit_code": 0, "finished_at": "2026-11-19T12:12:13.822Z", "id": "run_566332fdc0311ed31b54", "idempotency_key": "aeo-20261119T121118Z-63eb52:claim-check-sol:end", "pipeline": "aeo", "rights_note": "internal record; no third-party material", "run_id": "aeo-20261119T121118Z-63eb52", "source_url": "internal:engine", "started_at": "2026-11-19T12:11:18.604Z", "status": "ok", "step": "claim-check-sol"}
data/runs.jsonl:754:{"created_at": "2026-11-19T12:31:03.878Z", "event": "start", "id": "run_f20b39276dab517d6bf6", "idempotency_key": "email-20261119T123103Z-2d2e7a:claim-check-sol:start", "pipeline": "email", "rights_note": "internal record; no third-party material", "run_id": "email-20261119T123103Z-2d2e7a", "source_url": "internal:engine", "started_at": "2026-11-19T12:31:03.878Z", "status": "started", "step": "claim-check-sol"}
data/runs.jsonl:755:{"created_at": "2026-11-19T12:31:21.025Z", "data": {"backend": "codex", "output_chars": 280, "output_sha256": "28497f3909a3fd9b867f47fe24b893a601159046a8602170c7d6101888a08554", "prompt_chars": 1286, "prompt_sha256": "9493f0b73a06fc549d56476175d0e816a815db64632d0289928b020dddf9a907"}, "duration_s": 17.143, "env_report": {"billed_keys_present": false, "endpoint_hosts": [], "kept_vendor_keys": [], "parent_had_billed_key": false, "stripped_count": 164}, "event": "model_call", "exit_code": 0, "hosts": ["codex-cli-oauth"], "id": "run_753cf7533ab0cc23ad10", "idempotency_key": "em
data/runs.jsonl:756:{"created_at": "2026-11-19T12:31:21.025Z", "duration_s": 17.147, "event": "end", "exit_code": 0, "finished_at": "2026-11-19T12:31:21.025Z", "id": "run_491dd52cfcf333ad6bf8", "idempotency_key": "email-20261119T123103Z-2d2e7a:claim-check-sol:end", "pipeline": "email", "rights_note": "internal record; no third-party material", "run_id": "email-20261119T123103Z-2d2e7a", "source_url": "internal:engine", "started_at": "2026-11-19T12:31:03.878Z", "status": "ok", "step": "claim-check-sol"}
data/runs.jsonl:757:{"created_at": "2026-11-19T12:31:21.030Z", "event": "start", "id": "run_ad8f16dd5c1e84d53fc1", "idempotency_key": "email-20261119T123121Z-8e93e4:claim-check-sol:start", "pipeline": "email", "rights_note": "internal record; no third-party material", "run_id": "email-20261119T123121Z-8e93e4", "source_url": "internal:engine", "started_at": "2026-11-19T12:31:21.030Z", "status": "started", "step": "claim-check-sol"}
data/runs.jsonl:773:{"created_at": "2026-11-19T12:31:46.368Z", "data": {"backend": "codex", "output_chars": 272, "output_sha256": "9d6b23cbd8b7b2b396d8379590dcb78946899068a6b0a2a85eec4d825cbef6f2", "prompt_chars": 1103, "prompt_sha256": "bf89874f85de90575a8ad7b1f40e851ed1201ef3b490b0e34e98b51511ab79a4"}, "duration_s": 25.337, "env_report": {"billed_keys_present": false, "endpoint_hosts": [], "kept_vendor_keys": [], "parent_had_billed_key": false, "stripped_count": 164}, "event": "model_call", "exit_code": 0, "hosts": ["codex-cli-oauth"], "id": "run_19691d91ec5606143d3a", "idempotency_key": "em
data/runs.jsonl:774:{"created_at": "2026-11-19T12:31:46.369Z", "duration_s": 25.339, "event": "end", "exit_code": 0, "finished_at": "2026-11-19T12:31:46.369Z", "id": "run_ce389672e63ea539426e", "idempotency_key": "email-20261119T123121Z-8e93e4:claim-check-sol:end", "pipeline": "email", "rights_note": "internal record; no third-party material", "run_id": "email-20261119T123121Z-8e93e4", "source_url": "internal:engine", "started_at": "2026-11-19T12:31:21.030Z", "status": "ok", "step": "claim-check-sol"}
data/runs.jsonl:775:{"created_at": "2026-11-19T12:31:46.374Z", "event": "start", "id": "run_00e1c2a22c6444771b7e", "idempotency_key": "email-20261119T123146Z-f45cc0:claim-check-sol:start", "pipeline": "email", "rights_note": "internal record; no third-party material", "run_id": "email-20261119T123146Z-f45cc0", "source_url": "internal:engine", "started_at": "2026-11-19T12:31:46.374Z", "status": "started", "step": "claim-check-sol"}
data/runs.jsonl:787:{"created_at": "2026-11-19T12:32:02.196Z", "data": {"backend": "codex", "output_chars": 177, "output_sha256": "7dd7791ada87e0341b372b9aaaf8d587b8e79b9187a6aa0e77ff4d996cf0a3c3", "prompt_chars": 975, "prompt_sha256": "09c4aa36e5b1b8bc2cbcf3efd46180bc92cfdedc82910e08c54cd0413bdc82fd"}, "duration_s": 15.822, "env_report": {"billed_keys_present": false, "endpoint_hosts": [], "kept_vendor_keys": [], "parent_had_billed_key": false, "stripped_count": 164}, "event": "model_call", "exit_code": 0, "hosts": ["codex-cli-oauth"], "id": "run_63833cf3f628996791fb", "idempotency_key": "ema
data/runs.jsonl:788:{"created_at": "2026-11-19T12:32:02.197Z", "duration_s": 15.823, "event": "end", "exit_code": 0, "finished_at": "2026-11-19T12:32:02.197Z", "id": "run_79bd81568f7f5a5ae22d", "idempotency_key": "email-20261119T123146Z-f45cc0:claim-check-sol:end", "pipeline": "email", "rights_note": "internal record; no third-party material", "run_id": "email-20261119T123146Z-f45cc0", "source_url": "internal:engine", "started_at": "2026-11-19T12:31:46.374Z", "status": "ok", "step": "claim-check-sol"}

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
/bin/zsh -lc "rg -n 'safe|caption|support|loudnorm' 06-templates/video/product-v1/template.py 03-pipelines/product/{checks,qc,music,render}.py | head -125; jq '.formats[\"16x9\"].timeline[0], (.formats[\"9x16\"].timeline|map([.id,.start,.end]))' 07-outputs/acceptance-01/product/scenes.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
06-templates/video/product-v1/template.py:86:    for k in ("kicker", "headline", "support", "end_note"):
06-templates/video/product-v1/template.py:151:.sm{font-size:.7em;color:var(--support)}
06-templates/video/product-v1/template.py:152:.chip{display:inline-block;font-family:var(--font-mono);font-size:.55em;letter-spacing:.1em;text-transform:uppercase;padding:.35em .8em;border-radius:99px;border:1px solid var(--rule);color:var(--support);white-space:nowrap}
06-templates/video/product-v1/template.py:196:            f'<div class="pad"><div class="mono sm" style="font-size:.6em;margin-bottom:.9em;color:var(--support)">{esc(UI["conversations"])}</div>{"".join(items)}</div></div>')
06-templates/video/product-v1/template.py:258:    tabs = "".join(f'<span style="font-size:.5em;color:{"var(--heading)" if t == "Inbox" else "var(--support)"};font-weight:{"700" if t == "Inbox" else "500"}">{esc(t)}</span>' for t in UI["tabs"])
06-templates/video/product-v1/template.py:271:    """Placement per aspect. 9:16 keeps every text box and the card inside the adopted safe-zone bands (05-brand/safe-zones.json:
06-templates/video/product-v1/template.py:272:    y 288-1248, x 120-888 above y 840 and x 120-780 below it for captions; the card is the content, never a caption)."""
06-templates/video/product-v1/template.py:340:           f'font-size:{L["sup_px"]}px;line-height:1.38;color:var(--support)">{esc(spec["support"])}</div>')
06-templates/video/product-v1/template.py:345:             f'<span style="display:block;margin-top:8px;color:var(--support)">{esc(LABEL_LINES[1])}</span></div>') if not vertical else (
06-templates/video/product-v1/template.py:348:             f'<span style="display:block;margin-top:6px;color:var(--support);font-size:{L["label_px"] - 2}px">{esc(LABEL_LINES[1])}</span></div>')
06-templates/video/product-v1/template.py:352:        tick = f'<div id="tick" class="mono" style="position:absolute;left:{L["tick_x"]}px;top:{L["tick_y"]}px;font-size:{L["label_px"]}px;color:var(--support)">{esc(spec["step"])}</div>'
03-pipelines/product/checks.py:20:# 9:16 adopted safe zone (05-brand/safe-zones.json "adopted"): rows of (y0, y1, x0, x1) where content may sit.
03-pipelines/product/checks.py:22:TITLE_SAFE = {"16x9": (96, 54), "1x1": (54, 54)}   # 90 percent title-safe: x inset, y inset
03-pipelines/product/checks.py:184:    """OCR box geometry of the hook caption (the footage is full-bleed, so brightness cannot tell caption from picture).
03-pipelines/product/checks.py:196:def safe_zone_check(aspect: str, video: Path, scenes: list[dict], *, threshold: int = 46, work: Path | None = None) -> dict:
03-pipelines/product/checks.py:197:    """No visible content outside the safe area. Product scenes: brightness above the card rule, sampled once per scene.
03-pipelines/product/checks.py:198:    Hook scenes (full-bleed footage): the caption's OCR word boxes at four moments including the animation boundaries."""
03-pipelines/product/checks.py:203:    work = work or Path(tempfile.mkdtemp(prefix="product-safe-"))
03-pipelines/product/checks.py:209:                bad.append(f"{sid}: " + ("caption not read at any sample" if read == 0 and not hb else "; ".join(hb[:3])))
03-pipelines/product/checks.py:217:    name = "content inside the 9:16 adopted bands" if aspect == "9x16" else "content inside the 90 percent title-safe area"
03-pipelines/product/checks.py:218:    return chk(f"{aspect}.safezone", "E1", name, not bad and n > 0, f"{n - len(bad)} of {n} frames clean", "no content outside the bands", "; ".join(bad[:4]))
03-pipelines/product/render.py:98:    c = procs.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(vid)], timeout=600)
03-pipelines/product/music.py:126:    """ffmpeg loudnorm analysis (integrated LUFS, true peak, LRA, thresholds)."""
03-pipelines/product/music.py:128:                   f"loudnorm=I={TARGET_LUFS}:TP={TARGET_TP}:LRA=11:print_format=json", "-f", "null", "-"], timeout=300)
03-pipelines/product/music.py:135:    """Two-pass loudnorm to -14 LUFS / -1.5 dBTP, one AAC encode (48 kHz stereo, 192 kbps)."""
03-pipelines/product/music.py:137:    flt = (f"loudnorm=I={TARGET_LUFS}:TP={TARGET_TP}:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
03-pipelines/product/qc.py:3:E1 film: container, loudness, on-screen label, safe zones, v2 frame identity, planted name and price, HG7 on frames.
03-pipelines/product/qc.py:148:        allc.append(checks.safe_zone_check(aspect, v, scenes, work=work / f"safe-{aspect}"))
{
  "cached": true,
  "dur": 5.0,
  "hash": "1521f523972ebcada9c14ec85bb94be42b965c861127d22908404af7992de1bb",
  "id": "s01-hook",
  "kind": "hook",
  "segment": "s01-hook-1521f523972e.mp4",
  "segment_sha256": "ebbbc9bf480935368508cdb25ca8c3e237cec23d65226599b8af4e065761dfc2",
  "start": 0.0
}
[
  [
    "c01-hook",
    0.0,
    null
  ],
  [
    "c02-draft",
    4.0,
    null
  ],
  [
    "c03-approve",
    10.0,
    null
  ],
  [
    "c04-agents",
    17.0,
    null
  ],
  [
    "c05-close",
    21.0,
    null
  ]
]

exec
/bin/zsh -lc "jq '.note, .covers[\"cover-01.png\"]' 07-outputs/acceptance-01/stills/jev.json; jq '.files[\"cover-01.png\"]' 07-outputs/acceptance-01/stills/audit.json | head -100; cat 03-pipelines/stills/pixels.py | head -145" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
"Readback = multiple choice among near-miss titles. Variants under 280 px are enlarged 2x (bicubic) before sending because Jev rejects smaller images."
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
      "opt3": 0.02,
      "opt4": 0.98,
      "opt5": 0.0,
      "unreadable": 0.0
    },
    "probability": 0.98,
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
        "role": "title",
        "size": 220,
        "text": "problems",
        "visible": true,
        "weight": "300"
"""Measure the rendered PNG itself: text contrast against whatever sits behind the text (gradients, glows and
graphics included), and the text OCR reads from it.

CSS colours lie (an `rgba(250,250,250,0.01)` run has a fine CSS contrast and is invisible). The pixels do not.
Stdlib only: ffmpeg decodes the PNG to raw RGB, tesseract reads text.
"""
from __future__ import annotations

import math
from functools import lru_cache
from pathlib import Path

from . import procs

PAD = 6               # px of background ring measured around a text run
MAX_SAMPLES = 24000   # pixels looked at inside one run (a stride thins big runs)
PERCENTILE = 0.97     # the text pixel is the one that stands out as much as the 97th percentile of the run


class PixelError(RuntimeError):
    pass


def decode_rgb(png: Path, size: tuple[int, int]) -> bytes:
    w, h = size
    r = procs.run(["ffmpeg", "-v", "error", "-i", str(png), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                  capture_output=True, text=False, timeout=60)
    if r.returncode != 0 or len(r.stdout) != w * h * 3:
        raise PixelError(f"cannot decode {Path(png).name} to {w}x{h} RGB ({(r.stderr or b'')[:120]!r})")
    return r.stdout


@lru_cache(maxsize=None)
def _lin_table() -> tuple[float, ...]:
    out = []
    for v in range(256):
        s = v / 255
        out.append(s / 12.92 if s <= 0.03928 else ((s + 0.055) / 1.055) ** 2.4)
    return tuple(out)


def luminance(rgb: tuple[int, int, int]) -> float:
    t = _lin_table()
    return 0.2126 * t[rgb[0]] + 0.7152 * t[rgb[1]] + 0.0722 * t[rgb[2]]


def ratio(a: float, b: float) -> float:
    hi, lo = max(a, b), min(a, b)
    return (hi + 0.05) / (lo + 0.05)


def _px(buf: bytes, w: int, x: int, y: int) -> tuple[int, int, int]:
    i = (y * w + x) * 3
    return buf[i], buf[i + 1], buf[i + 2]


def run_contrast(buf: bytes, size: tuple[int, int], rect: list[int]) -> dict:
    """Contrast of the text inside `rect` against the pixels just outside it. Returns the ratio and both colours."""
    w, h = size
    x0, y0, x1, y1 = rect
    x0, y0, x1, y1 = max(0, x0), max(0, y0), min(w, x1), min(h, y1)
    if x1 - x0 < 2 or y1 - y0 < 2:
        return {"ratio": None, "problem": "the text run has no area on the image (clipped or off the canvas)"}
    # background: the ring of pixels around the run, median per channel (a glow behind the text counts)
    ring = []
    rx0, ry0, rx1, ry1 = max(0, x0 - PAD), max(0, y0 - PAD), min(w, x1 + PAD), min(h, y1 + PAD)
    step_r = max(1, (rx1 - rx0) // 120)
    for x in range(rx0, rx1, step_r):
        ring.append(_px(buf, w, x, ry0))
        ring.append(_px(buf, w, x, ry1 - 1))
    step_c = max(1, (ry1 - ry0) // 120)
    for y in range(ry0, ry1, step_c):
        ring.append(_px(buf, w, rx0, y))
        ring.append(_px(buf, w, rx1 - 1, y))
    bg = tuple(sorted(c[i] for c in ring)[len(ring) // 2] for i in range(3))
    lbg = luminance(bg)
    area = (x1 - x0) * (y1 - y0)
    stride = max(1, int(math.sqrt(area / MAX_SAMPLES)))
    scored = []
    for y in range(y0, y1, stride):
        for x in range(x0, x1, stride):
            p = _px(buf, w, x, y)
            scored.append((ratio(luminance(p), lbg), p))
    scored.sort(key=lambda t: t[0])
    best = scored[min(len(scored) - 1, int(len(scored) * PERCENTILE))]
    return {"ratio": round(best[0], 3), "background": list(bg), "text_pixel": list(best[1])}


def ocr_text(png: Path) -> str:
    """Words tesseract reads from the PNG (sparse-text mode). Raises PixelError when tesseract is missing."""
    r = procs.run(["tesseract", str(png), "-", "--psm", "11"], timeout=120)
    if r.returncode != 0:
        raise PixelError(f"tesseract failed on {Path(png).name}: {(r.stderr or '')[-120:].strip()}")
    return r.stdout

exec
/bin/zsh -lc "jq '.receipts[0],.build|keys' 07-outputs/acceptance-01/product/capture/receipts.json; jq '.versions.v1.pairs|type,.[0]' 07-outputs/acceptance-01/product/jev.json | head -120; ls -1 assets/product-work/qc; cat 07-outputs/acceptance-01/day01/seeded-tests.json | head -65" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
[
  "action",
  "at",
  "build",
  "dom_sha256",
  "dom_text",
  "expect",
  "observed_ok",
  "receipt_id",
  "screenshot",
  "screenshot_sha256",
  "state",
  "url",
  "viewport"
]
[
  "adapter",
  "git_head",
  "next_build_id",
  "repo",
  "served_build_id",
  "served_html_sha256",
  "source_clean"
]
"array"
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
16x9
1x1
9x16
jev
ocr-16x9
ocr-1x1
ocr-9x16
planted
safe-16x9
safe-1x1
safe-9x16
v2
{
  "all_caught": true,
  "day": 1,
  "pack": "v3",
  "ran_at": "2026-11-19T15:18:31Z",
  "schema": "seeded-tests-v1",
  "tests": [
    {
      "caught": true,
      "clean_control": {
        "heard": "One company. We do not have a name yet. We are building it",
        "lost": [],
        "negation_check_pass": true,
        "negation_cue_max_db": -24.7,
        "negation_detail": "0 lost",
        "quiet_words_pass": true
      },
      "cue": {
        "e": 5.616,
        "s": 5.168,
        "w": "not"
      },
      "gate_removed_spans_s": [
        [
          3.36,
          3.59
        ],
        [
          3.84,
          3.9
        ],
        [
          4.35,
          4.63
        ],
        [
          5.05,
          5.64
        ],
        [
          6.36,
          6.63
        ]
      ],
      "gated": {
        "heard": "One company. We do. Have a name yet? We are building it",
        "lost": [
          "not"
        ],
        "negation_check_pass": false,
        "negation_cue_max_db": -120.0,
        "negation_detail": "1 lost",
        "quiet_words_pass": false
      },
      "id": "negation",
      "method": "the final audio around the cue is run through a crude gate (runs of 60 ms or more more than 14 dB under the loud end of the speech go silent); the segment is re-transcribed without the script and checked against the real caption cues with the production quiet-word check",
      "seconds": 11.5,
      "segment_s": [
        3.37,
        7.42
      ],
      "speech_ref_db": -8.4,
      "title": "a negation lost from the audio ('not' cut by a noise gate) must fail QC",
      "words_silenced_by_the_gate": [
        "not"

exec
/bin/zsh -lc "cat assets/generated/broll-01/{cost-probe.txt,weekly-cap.json}; jq '.created_at, .job_id' assets/generated/broll-01/create.json; jq 'keys,(.frames[0]//.checks[0]//empty)' assets/generated/broll-01/jev-frames.json; shasum -a 256 assets/generated/broll-01/clip.mp4" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
2026-11-19T11:59:02Z
$ higgsfield generate cost seedance_2_0 --prompt <prompt> --duration 5 --resolution 720p --aspect_ratio 16:9 --mode std --generate_audio false
22.5 credits
{
  "caps": {
    "higgsfield_package_credits": 150,
    "higgsfield_weekly_credits": 300
  },
  "cli_balance_after": 4897.43,
  "cli_balance_before": 4919.93,
  "estimate_credits": 22.5,
  "job_id": "25e3ae18-61c0-485d-85e1-00c825b1b83d",
  "ledger_week_credits_after": 22.5,
  "ledger_week_credits_before": 0.0,
  "measured_credits": 22.5,
  "note": "measured_credits is the CLI balance drop. Other sessions share the account, so a drop larger than the estimate does not prove the clip cost more. Per SPEC risk 13 the ledger is compared with the CLI balance weekly.",
  "package_credits_used": 22.5,
  "recorded_at": "2026-11-19T12:02:14Z",
  "schema": "broll-weekly-cap-v1"
}
"2026-11-19T11:59:02Z"
"25e3ae18-61c0-485d-85e1-00c825b1b83d"
[
  "clip",
  "clip_sha256",
  "frames",
  "has_audio",
  "job_id",
  "judge",
  "limits",
  "passed",
  "problems",
  "reused_from_earlier_run",
  "schema"
]
{
  "file": "frame-1.png",
  "person": 0.03,
  "png_sha256": "bfb8f9ff9a01a0dbcdcffc85a45106ea909c26b79fb70380d8c86da54dd0771e",
  "scene": 0.95,
  "ui": 0.05
}
b692585003dea0588c0cae9a74127bf37fc40757b7c33f1b8375aa4b58f73b74  assets/generated/broll-01/clip.mp4

exec
/bin/zsh -lc "jq -r 'select(.pipeline == \"product\")|[.event,.step,.model]|@tsv' data/{runs,_rehearsal/runs}.jsonl | sort | uniq -c | head -130; wc -c data/{judgements,claims,reviews}.jsonl; rg -in 'promise|claim' 08-audit/reviews/P08-{sol,fixes,brief}.md | cut -c1-420 | head -30; rg -il 'claim.check|promise|claim_check' 03-pipelines/product 07-outputs/acceptance-01/product --type py --type json --type md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   8 end	jev	
 114 model_call	jev	
   8 start	jev	
  150659 data/judgements.jsonl
       0 data/claims.jsonl
       0 data/reviews.jsonl
  150659 total
08-audit/reviews/P08-sol.md:50:- 03-pipelines/product/ (cli.py, capture.py, plan.py, render.py, build.py, fidelity.py, claims.py, jevcheck.py, revise.py, footage.py, music.py, checks.py, qc.py, procs.py, PIPELINE.md, tests/test_product.py)
08-audit/reviews/P08-sol.md:52:- 07-outputs/acceptance-01/product/ (film-16x9.mp4, vertical-9x16.mp4, film-1x1.mp4, proxy-*.mp4, scenes.json, fidelity.md, claims.md, jev.json, manifest.json, rights.json, HUMAN-needed.json, capture/, v2/ with reviewer-note.md, identity.json, diff.md)
08-audit/reviews/P08-sol.md:57:07-outputs/acceptance-01/product/ holds film-16x9.mp4 (45-75 s), vertical-9x16.mp4 (15-30 s), a 1:1 render, scenes.json, fidelity.md (at least three product states, each behaviour mapped to a capture, build ID and action receipt), claims.md and v2/; `engine product check` passes container and loudness checks, shows the on-screen label "simplified", confirms unaffected scenes in v2 are f
08-audit/reviews/P08-sol.md:61:- E2 (3): Recreated UI is labelled "simplified" on screen. fidelity.md maps each shown behaviour to a real capture, build SHA or version and an action receipt, at least three product states; Jev finds every pair consistent. claims.md lists every claim with a person's tick. No revenue, ranking or result promise. A prototype is not shown as a shipped feature. Method: CMD plus Jev plus HUM
08-audit/reviews/P08-sol.md:62:- E3 (1): Name and price render only when name_approved and price_approved are true in 05-brand/brand.json. Planted-name test (HG7) fails QC on the unapproved path. Canvas-made claims carry project ID, export receipt and tool trace, or the claim is absent. Method: CMD.
08-audit/reviews/P08-sol.md:66:## Builder claims
08-audit/reviews/P08-sol.md:76:- Human items open: claims.md tick, real phone footage, Lyondisplay licence (Cormorant Garamond stand-in), approval flags false, real ZAB-39 demo in place of stand-in, posting. Films are internal_rehearsal only; reviewer note behind v2 is an agent-written acceptance note, labelled as such.
08-audit/reviews/P08-sol.md:81:1. Correctness: capture on local mirror (is the receipt real, build ID derived from content), plan/scene hashing and cache keys, render determinism, v2 frame-identity method (does it compare decoded frames or just hashes of segments; could it pass vacuously), safe-zone geometry, loudness measurement, OCR readback of "simplified", fidelity mapping 15/15 (can a behaviour map to a fake cap
08-audit/reviews/P08-sol.md:82:2. Gate safety: no publish path; approvals bound to bytes (flags name_approved/price_approved cannot be flipped by the pipeline; name and price gated in text, captions, filenames, manifest, alt, scene sources); no billed API or ANTHROPIC_API_KEY use; no secrets in capture receipts, manifests, argv records or logs; rights.json honest (AI disclosure, licence, stand-in font, stand-in demo)
08-audit/reviews/P08-sol.md:83:3. Test quality: do the 39 tests prove the done_when claims with real renders and measurements, or can they pass vacuously? Negative tests (planted name, planted price, flag true path, stale jev.json after film change, tampered hash, missing label, caption outside safe zone, v2 changing an unaffected scene, fidelity behaviour without capture, claims row without proof)? Does check.py pas
08-audit/reviews/P08-sol.md:84:4. Output quality versus the rubric: E1, E2, E3, E4 line by line. Look at proxy-*.mp4 or extracted frames, scenes.json, fidelity.md, claims.md. Does the film show a prototype as shipped, or make a revenue/ranking/result promise? Is the label "simplified" legible? Are builder claims backed by files? Is the E2 human item honestly left open?
08-audit/reviews/P08-sol.md:469:  controls to make a check pass, publish an export, or claim that a scanner covers a surface
08-audit/reviews/P08-sol.md:523:     default; and client checks, route hiding, or claimed roles are not the only control.
08-audit/reviews/P08-sol.md:622:description: "Use proactively, without being asked, whenever a step needs a typed judgment over text, structured data or images: classify or route items into a known set, triage, score against a rubric, rank candidates, pick one option, check whether evidence supports a claim (PR claims vs CI logs, docs vs code, answers vs sources), or judge screenshots and photos (build vs reference, 
08-audit/reviews/P08-sol.md:649:Use for claim support, passage relevance, explicit copy rubrics, or selection among known workflows. For request examples and application integration docs, read [references/usage.md](references/usage.md).
08-audit/reviews/P08-sol.md:665:1. Supply relevant source excerpts, observed results, and draft claims as named fields in `state`. A URL alone supplies no document content. Mark absent test receipts as unverified before semantic review.
08-audit/reviews/P08-sol.md:666:2. Write one coherent judgment per question. Put its complete meaning in `instructions`; question IDs are lookup keys and do not enter inference. Refer to fields with backticked paths such as `claims[0]` and `sources[0].text`.
08-audit/reviews/P08-sol.md:667:3. Choose `choice` for competing categories, `noul` for probability of yes, or `score` for a single dimension on ordered descriptive levels. Include `insufficient_evidence` or `none` when appropriate. For claim checks, distinguish unsupported evidence from explicit contradiction.
08-audit/reviews/P08-sol.md:673:Measured on Mishh (audit 2026-10-09, ~/Inbox/notes/mishmash/2026-10/2026-10-09-mishh-jev-audit.md): for PR-claim checks, put the diff hunks in state, not just file paths (path-only evidence scored a real claim at 0.72). Review-finding dedup with Jev beats keyword overlap; use it. Do not use Jev for CI failure triage when a deterministic rule covers the failure (every sampled Mishh fail
08-audit/reviews/P08-sol.md:682:- Done-claim Stop hook (`~/.claude/hooks/check-done-claims.py`, Claude and Codex) — blocks a stop once when a "tests pass / merged / pushed" claim has no or contradicting evidence in the transcript. Off: `ZS_DONE_CHECK=0`. Log: `~/.claude/logs/done-check.log`.
08-audit/reviews/P08-sol.md:718:- Queue writes (`claim`, `release`, `handoff`, `block`, `review`, `finish`) take a full key
08-audit/reviews/P08-sol.md:719:  (`ZAB-12`, not `12`) and work only from this repo or a worktree of it. Never claim or move ENG or
08-audit/reviews/P08-sol.md:738:acceptance; claim it with `zs-plane claim ZAB-21 --as <name> --anywhere` from `~/bin`.
08-audit/reviews/P08-sol.md:805:and agents. Meagan dissents: self-serve at $37 or less. No free trial: a 14-day money-back promise, no questions
08-audit/reviews/P08-sol.md:862:- Every shipped asset has a rights line: inputs, source, licence. A person checks every ad claim.
08-audit/reviews/P08-sol.md:876:the build. No revenue promise in the hook. No director. Over the next few days the team builds the
08-audit/reviews/P08-sol.md:929:limits on image generation and agents. No free trial: a 14-day money-back promise, no questions asked;
08-audit/reviews/P08-sol.md:970:  the build. No revenue promise in the hook. No director. The team builds the account, pillars,
08-audit/reviews/P08-sol.md:1019:- Rights line on every shipped asset (inputs, source, licence). A person checks every ad claim.
08-audit/reviews/P08-sol.md:1028:  `claim` → `review` / `finish`. A ticket keeps "Agent ready" unless it needs a person's send, post
07-outputs/acceptance-01/product/claims.md
07-outputs/acceptance-01/product/v2/claims.md
03-pipelines/product/claims.py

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
/bin/zsh -lc "sed -n '270,355p' 06-templates/video/product-v1/template.py; sed -n '323,399p' 03-pipelines/product/checks.py; jq '.versions.v1.films,.note' 07-outputs/acceptance-01/product/jev.json; sed -n '1,110p' assets/generated/broll-01/jev-frames.json; cat assets/generated/broll-01/{create.json,intent.json} | head -75" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
    if proj.exists():
        shutil.rmtree(proj)
    (proj / "assets").mkdir(parents=True)
    (proj / "assets" / "fonts").symlink_to(engine_root() / "05-brand" / "fonts")
    (proj / "index.html").write_text(PLANTED_HTML)
    (proj / "hyperframes.json").write_text(json.dumps({"paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"}}))
    (proj / "meta.json").write_text(json.dumps({"id": "planted", "name": "planted self-test"}))
    out = work / "planted.mp4"
    p = procs.run(["npx", "--yes", render.HF, "render", str(proj), "-o", str(out), "--fps", "30", "--quiet"], timeout=600)
    if p.returncode or not out.is_file():
        raise render.RenderError("planted clip render failed: " + (p.stdout + p.stderr)[-300:])
    return out


def planted_checks(work: Path, clean_video: Path | None = None) -> list[dict]:
    """The gate must FAIL a planted name and a planted price while the approved flags are false, and pass a clean frame.
    Three proofs: the text gate on a plan carrying them, the OCR gate on a rendered clip that draws them, and the
    template itself withholding the real name when the flag is false."""
    hg7 = plan.load_hg7()
    work.mkdir(parents=True, exist_ok=True)
    brand_path = planted_brand(work / "brand-planted" / "brand.json")
    doc = plan.default_scenes()
    doc["formats"]["16x9"]["scenes"][0]["planted"] = "Halcyon Ledger, only $49 a month"
    text_findings, _ = plan.scan_scenes(doc, brand_path=brand_path, hg7=hg7)
    name_hit = any("withheld product name" in f for f in text_findings)
    price_hit = any("shows a price" in f for f in text_findings)
    clip = planted_clip(work)
    policy = hg7.load_policy(brand_path, brand_path.parent / "claims.md")
    ocr_findings, n = ocr_gate(clip, policy, hg7, 1.0, workdir=work / "planted-ocr")
    ocr_name = any("withheld product name" in f for f in ocr_findings)
    ocr_price = any("shows a price" in f for f in ocr_findings)
    tpl = plan.load_template()
    brand = json.loads(brand_path.read_text())
    flags = plan.flags_of(brand)
    spec = {"kind": "close", "name": "Halcyon Ledger", "price": "$49"}
    withheld = (tpl.name_text(spec, flags), tpl.price_text(spec, flags))
    flags_true = dict(flags, name_approved=True, price_approved=True, name="Halcyon Ledger")
    shown = (tpl.name_text(spec, flags_true), tpl.price_text(spec, flags_true))
    out = [chk("planted.text-name", "E1", "planted name fails the text gate while name_approved is false", name_hit, "gate failed it" if name_hit else "gate passed it", "fail"),
           chk("planted.text-price", "E1", "planted price fails the text gate while price_approved is false", price_hit, "gate failed it" if price_hit else "gate passed it", "fail"),
           chk("planted.ocr-name", "E1", "planted name fails the OCR gate on rendered frames", ocr_name, f"{len(ocr_findings)} findings in {n} frames", "fail"),
           chk("planted.ocr-price", "E1", "planted price fails the OCR gate on rendered frames", ocr_price, f"{len(ocr_findings)} findings in {n} frames", "fail"),
           chk("planted.template-withholds", "E1", "template draws NAME PENDING and PRICE PENDING while the flags are false, and the value when true",
               withheld == ("NAME PENDING", "PRICE PENDING") and shown == ("Halcyon Ledger", "$49"), f"false: {withheld}; true: {shown}", "pending when false")]
    if clean_video is not None:
        cf, cn = hg7_frames(clean_video, work / "clean-ocr")
        out.append(chk("planted.control-clean", "E1", "the shipped film passes the same OCR gate (control)", not cf and cn > 0, f"{len(cf)} findings in {cn} frames", "0 findings", "; ".join(cf[:2])))
    return out


def summarize(checks: list[dict]) -> dict:
    fails = [c["id"] for c in checks if not c["pass"]]
{
  "16x9": "9726fbcb319c3cd7111dc5a87d09030d138d368311d2b730e28011af32de93c4",
  "1x1": "f00b6575d99bfd1ca5aefafd78f4073325b22ea1be41b72a6ab7d4650e441688",
  "9x16": "a834be32e0c06e2e12aac975c9351bdfae5e63901df78b8b4890051ef898ce60"
}
"Frames sent to Jev are resized PNGs without metadata (jev-frames/). Probabilities are Jev's own. Each call's prompt carries the image digest; `validate` recomputes everything from the shipped files and requires the calls in data/runs.jsonl."
{
  "clip": {
    "duration_s": 5.042,
    "fps": "24/1",
    "has_audio": false,
    "height": 720,
    "width": 1280
  },
  "clip_sha256": "b692585003dea0588c0cae9a74127bf37fc40757b7c33f1b8375aa4b58f73b74",
  "frames": [
    {
      "file": "frame-1.png",
      "person": 0.03,
      "png_sha256": "bfb8f9ff9a01a0dbcdcffc85a45106ea909c26b79fb70380d8c86da54dd0771e",
      "scene": 0.95,
      "ui": 0.05
    },
    {
      "file": "frame-2.png",
      "person": 0.03,
      "png_sha256": "230d09a64b06903ad4414036da0363d00937d417f29ee1b97d309e68565f1047",
      "scene": 0.96,
      "ui": 0.03
    },
    {
      "file": "frame-3.png",
      "person": 0.03,
      "png_sha256": "393f95524230c5396c1c047565c4e7cd7975b6466dda8f673356f2a78ff2a0d2",
      "scene": 0.96,
      "ui": 0.03
    },
    {
      "file": "frame-4.png",
      "person": 0.03,
      "png_sha256": "00b27502345298371582d00b16c738f780841905dddf375e1f83d5eaafa1bf4f",
      "scene": 0.96,
      "ui": 0.06
    },
    {
      "file": "frame-5.png",
      "person": 0.03,
      "png_sha256": "244e6f6beca8a3675c36f84eda0e77828d55f6a7a584f8e2db0e295df97e06f0",
      "scene": 0.97,
      "ui": 0.06
    }
  ],
  "has_audio": false,
  "job_id": "25e3ae18-61c0-485d-85e1-00c825b1b83d",
  "judge": "TypeSafe Jev (jev-latest) via jev-decide",
  "limits": {
    "max_person": 0.2,
    "max_ui": 0.2,
    "min_scene": 0.5
  },
  "passed": true,
  "problems": [],
  "reused_from_earlier_run": true,
  "schema": "broll-jev-v2"
}
{
  "created_at": "2026-11-19T11:59:02Z",
  "job_id": "25e3ae18-61c0-485d-85e1-00c825b1b83d",
  "model": "seedance_2_0",
  "params": {
    "aspect_ratio": "16:9",
    "duration": "5",
    "generate_audio": "false",
    "mode": "std",
    "resolution": "720p"
  }
}
{
  "adopted_from": "create.json (first version of the lane)",
  "balance_before": null,
  "clip_sha256": "b692585003dea0588c0cae9a74127bf37fc40757b7c33f1b8375aa4b58f73b74",
  "cost_probe": "2026-11-19T11:59:02Z higgsfield generate cost seedance_2_0 (5s 720p 16:9, no audio): 22.5 credits",
  "created_local_at": "2026-11-19T11:59:02Z",
  "credits": 22.5,
  "intent_id": "cd993f7b60f4069e",
  "job_id": "25e3ae18-61c0-485d-85e1-00c825b1b83d",
  "ledger_row_id": "spn_238634860ee31427ecc4",
  "ledger_week_before": null,
  "model": "seedance_2_0",
  "name": "broll-01",
  "params": {
    "aspect_ratio": "16:9",
    "duration": "5",
    "generate_audio": "false",
    "mode": "std",
    "resolution": "720p"
  },
  "probe_file": "cost-probe.txt",
  "prompt_sha256": "d2f8b5fa650be149648a65ac7eb978b39c61739cf8c155f7a90a4a2668ed3501",
  "reservation_row_id": null,
  "schema": "broll-intent-v1",
  "state": "registered",
  "updated_at": "2026-11-19T12:32:18Z"
}

exec
/bin/zsh -lc "jq -c 'select(.pipeline==\"product\" and .event==\"model_call\") | [.model,.step,.run_id, (.data|keys)]' data/{runs,_rehearsal/runs}.jsonl | sort -u | head -22; jq -r 'select((.|tostring)|test(\"product|sales.film\";\"i\"))| [.id, .asset_type, .kind] | @tsv' data/judgements.jsonl | head; cat 03-pipelines/product/jevcheck.py | sed -n '1,125p'; rg -n -i 'no (revenue|result)|no.*ranking|promise.check' 08-audit/reviews/P08-sol.md | tail -12 | cut -c1-440" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
[null,"jev","product-20261119T155219Z-a30f9b",["backend","prompt_chars","prompt_sha256"]]
[null,"jev","product-20261119T155235Z-460c6e",["backend","prompt_chars","prompt_sha256"]]
[null,"jev","product-20261119T160623Z-ba8421",["backend","prompt_chars","prompt_sha256"]]
[null,"jev","product-20261119T160643Z-6995e8",["backend","prompt_chars","prompt_sha256"]]
[null,"jev","product-20261119T161848Z-474158",["backend","prompt_chars","prompt_sha256"]]
[null,"jev","product-20261119T162152Z-0ff2d5",["backend","prompt_chars","prompt_sha256"]]
[null,"jev","product-20261119T165001Z-97268f",["backend","prompt_chars","prompt_sha256"]]
[null,"jev","product-20261119T165553Z-cef3f6",["backend","prompt_chars","prompt_sha256"]]
"""engine product jev: Jev judges whether each rendered scene shows the same product state as its real capture.

The matrix is every delivered version (v1, v2) x every format (16:9, 9:16, 1:1) x every scene that draws a captured state.
For each cell Jev gets the real screenshot and, separately, the frame of that scene where its end state is on screen. Each time it picks
which of six descriptions (one per state, all plausible for this product) matches the image. A cell is consistent when Jev's top choice is
the true state for BOTH images, with a clear margin and a valid probability distribution. In each (version, format) the film's picks must
differ from each other, so the check cannot pass by picking one answer every time. Jev cannot write text; the descriptions are ours.

`validate()` is the gate `engine product check` uses. It trusts nothing in jev.json: it recomputes the expected cells from the shipped
scenes, regenerates every frame from the shipped films and compares digests, recomputes each call's prompt hash (which contains the image
digest) and requires a matching successful `jev-mcp` call in the engine run log. This binds the result to the exact films and captures and
to real calls, but it is not cryptographic: the run log is a local file, so a person with write access to both files could still forge both.
"""
from __future__ import annotations

import hashlib
import json
import time
from pathlib import Path

from _lib import runlog
from _lib.atomic import atomic_write_json
from _lib.hashing import sha256_file
from _lib.paths import engine_root

from stills import jevlib

from . import capture, checks, fidelity, plan

SCHEMA = "product-jev-2"
MIN_PROB = 0.5
JEV_RESIZE = {"16x9": (1440, 810), "9x16": (810, 1440), "1x1": (1080, 1080)}
SHOT_RESIZE = {"default": (1440, 900), "phone-inbox": (720, 1558)}
SEED = "product-jev-v1"

DESCRIPTIONS = {
    "inbox-list": "A wide landscape screen showing a list of customer conversations (rows with a name and status chips such as Needs reply), with no single thread open and no phone.",
    "thread-open": "One customer's conversation open: their request with a booked showroom visit, and an empty reply box with a Save draft button below it.",
    "draft-saved": "A reply that has been saved as a draft and is waiting, with Discard and Approve and queue buttons offered.",
    "approved-queued": "The same reply after approval: marked Approved and queued, and no approve button left to press.",
    "agents": "A page of helpers: a card for a helper that follows up on website requests, with a note that nothing they write is sent until an owner approves it.",
    "phone-inbox": "A narrow, tall, portrait phone-sized screen showing the conversation list in one column, with a row of tabs at the bottom.",
}



class JevCheckError(RuntimeError):
    pass


def question(key: str, options: dict[str, str]) -> dict:
    return {"type": "choice",
            "instructions": ("The image in state key %s shows one screen of a small business's customer inbox product (it may be a real screenshot "
                             "or a drawn recreation of one). Which option describes the screen shown? Pick the one whose every detail matches; "
                             "the options describe different screens of the same product." % key),
            "criteria": dict(options)}


def labels_and_maps() -> tuple[dict[str, str], dict[str, str], dict[str, str]]:
    """(labels {opt: description}, label_of {state: opt}, state_of {opt: state}); one stable label per state, the same options in every question."""
    options, _ = jevlib.shuffled_options(DESCRIPTIONS["inbox-list"], [v for k, v in DESCRIPTIONS.items() if k != "inbox-list"], seed=SEED)
    labels = {f"opt{n + 1}": d for n, d in enumerate(options.values())}
    label_of = {state: next(k for k, v in labels.items() if v == d) for state, d in DESCRIPTIONS.items()}
    return labels, label_of, {v: k for k, v in label_of.items()}


def ref_of(who: str, image_sha: str) -> str:
    """The state key sent with an image. It carries the image's digest, so the logged prompt hash binds the call to the exact image."""
    return f"{who}-{image_sha[:16]}"


def prompt_sha(ref: str, labels: dict[str, str]) -> str:
    """The hash `jevlib.ask` logs for a call: sha256 of json.dumps({state, questions})."""
    prompt = json.dumps({"state": {"img": ref}, "questions": {"q": question("img", labels)}})
    return hashlib.sha256(prompt.encode()).hexdigest()


def frame_for(video: Path, t: float, dest: Path, size: tuple[int, int]) -> Path:
    raw = checks.frame_png(video, t, dest.with_suffix(".raw.png"))
    return jevlib.resize_png(raw, dest, size[0], size[1], flags="area")


def version_dirs(root: Path) -> list[tuple[str, Path]]:
    out = root / plan.OUT_REL
    vs = [("v1", out)]
    if (out / "v2" / "scenes.json").is_file():
        vs.append(("v2", out / "v2"))
    return vs


def cells(root: Path) -> list[dict]:
    """Every cell of the matrix, from the shipped scenes.json of each version."""
    from . import build
    out = []
    for version, vdir in version_dirs(root):
        doc = json.loads((vdir / "scenes.json").read_text())
        for aspect, fmt in doc["formats"].items():
            tl = {t["id"]: t for t in fmt.get("timeline", [])}
            for spec in fmt["scenes"]:
                if spec.get("capture"):
                    if spec["id"] not in tl:
                        raise JevCheckError(f"{version}/{aspect}/{spec['id']} has no timeline entry: build first")
                    out.append({"version": version, "vdir": vdir, "aspect": aspect, "spec": spec, "timeline": tl[spec["id"]],
                                "film": vdir / build.OUT_NAMES[aspect]})
    return out


def shot_size(state: str) -> tuple[int, int]:
    return SHOT_RESIZE.get(state, SHOT_RESIZE["default"])


def cell_images(root: Path, cell: dict, receipt: dict, work: Path) -> tuple[Path, Path, float]:
    """(capture png, film png, time) for one cell, resized for Jev."""
    st = cell["spec"]["capture"]
    t = cell["timeline"]["start"] + fidelity.pair_frame_time(cell["spec"])
    stem = f"{cell['version']}-{cell['aspect']}-{cell['spec']['id']}"
    film_png = frame_for(cell["film"], t, work / f"{stem}-film.png", JEV_RESIZE[cell["aspect"]])
    shot_png = jevlib.resize_png(root / capture.CAPTURE_REL / receipt["screenshot"], work / f"{stem}-capture.png", *shot_size(st), flags="area")
    return shot_png, film_png, round(t, 3)


def run(*, rebuild: bool = True, root: Path | None = None, runner=None) -> dict:
    from . import build
    root = root or engine_root()
    out = root / plan.OUT_REL
61:- E2 (3): Recreated UI is labelled "simplified" on screen. fidelity.md maps each shown behaviour to a real capture, build SHA or version and an action receipt, at least three product states; Jev finds every pair consistent. claims.md lists every claim with a person's tick. No revenue, ranking or result promise. A prototype is not shown as a shipped feature. Method: CMD plus Jev plus HUMAN (claims tick; builder leaves this open on pur
876:the build. No revenue promise in the hook. No director. Over the next few days the team builds the
970:  the build. No revenue promise in the hook. No director. The team builds the account, pillars,
1066:- 2026-11-17 19:43 ZAB-3: Channel 1: build-in-public short vertical videos on Instagram and TikTok, posted every day for 58 days ('Day 1 of 58: building a company that lets anyone build a business from nothing'), with b-roll of the build and a team video once a week when we meet. No revenue promise in the hook. Meagan does not want to be on camera; first and last video only. Channel 2: warm email; AEO content runs alongside. (Q14.)
2761:the build. No revenue promise in the hook. No director. Over the next few days the team builds the
2852:01-plan/RUBRIC.md:84:| E2 | 3 | Recreated UI is labelled "simplified" on screen. `fidelity.md` maps each shown behaviour to a real capture, build SHA or version and an action receipt, with at least three product states; Jev finds every pair consistent. `claims.md` lists every claim with a person's tick. The film makes no revenue, ranking or result promise (Jev and Sol claim check). A prototype is not shown as a shipped feature. | `
2873:01-plan/SPEC.md:182:| **TypeSafe Jev** | Every yes/no or ranking: idea gates, hype and promise checks, rules 1-9, hook pairs, inbox routing, frame checks (caption in safe zone, secrets on screen, person in an AI clip, cover title legible), approval-evidence check. | Never generation, maths or dates. Gate on yes/no. Rank by pairs. |
4180:    26	    ("2", "No result promises", "No revenue, ranking, time or growth wording. HG7 scan clean."),
6506:    52	| 2 | No result promises | No revenue, ranking, time or growth wording. HG7 scan clean. |
7847:2. No revenue, ranking or result promises, in words or on screen.

exec
/bin/zsh -lc "python3 -B -c 'import subprocess,pathlib,json
p=pathlib.Path(\"07-outputs/acceptance-01/product\")
for q in [p,p/\"v2\"]:
 for f in [q/\"film-16x9.mp4\",q/\"vertical-9x16.mp4\",q/\"film-1x1.mp4\"]:
  r=subprocess.run([\"ffmpeg\",\"-nostdin\",\"-hide_banner\",\"-nostats\",\"-i\",str(f),\"-vn\",\"-af\",\"loudnorm=I=-14:TP=-1:LRA=11:print_format=json\",\"-f\",\"null\",\"-\"],capture_output=True,text=True,check=True); j=json.loads(r.stderr[r.stderr.rfind(\"{\"):]); print(f,j[\"input_i\"],j[\"input_tp\"])
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 -B -c 'import pathlib,subprocess,json
p=pathlib.Path(\"07-outputs/acceptance-01/product\")
def frames(f):
 raw=subprocess.check_output([\"ffmpeg\",\"-v\",\"error\",\"-threads\",\"3\",\"-i\",str(f),\"-map\",\"0:v\",\"-f\",\"framemd5\",\"-\"])
 return [line.split(b\",\")[-1].strip() for line in raw.splitlines() if not line.startswith(b\"#\")]
for k,n in [(\"16x9\",\"film-16x9.mp4\"),(\"9x16\",\"vertical-9x16.mp4\"),(\"1x1\",\"film-1x1.mp4\")]:
 a=frames(p/n); b=frames(p/\"v2\"/n); print(k,len(a),len(b))
 for s in json.loads((p/\"scenes.json\").read_text())[\"formats\"][k][\"timeline\"]:
  start=int(s[\"start\"]*30);end=start+int(s[\"dur\"]*30); print(s[\"id\"],sum(x"'!=y for x,y in zip(a[start:end],b[start:end])),end-start)
'"'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 1352ms:
Traceback (most recent call last):
  File "<string>", line 5, in <module>
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/json/__init__.py", line 346, in loads
    return _default_decoder.decode(s)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/json/decoder.py", line 341, in decode
    raise JSONDecodeError("Extra data", s, end)
json.decoder.JSONDecodeError: Extra data: line 13 column 1 (char 264)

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
/bin/zsh -lc "rg -n -i 'product film|sales film|caption band|captions in|safe zone|section 6.3' 01-plan/SPEC.md | head -70" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
95:3. A sales film built from code with the real UI recreated and labelled "simplified", in 16:9, 9:16 and a vertical cutdown.
108:- Captions are word-timed: median offset 80 ms or less, p95 200 ms or less. Every cue has positive duration and increasing time. Every caption box stays inside the safe zone in every sampled frame. Font 56 px or more at 1080 px wide. Contrast 4.5:1 or more.
172:| **Claude Opus 5.5** (medium; high for product film and weekly learning) | Creative director and editor-in-chief: final script pass, take selection, EDL decisions, b-roll placement, all motion and still design, review page and dashboard design, merge of critiques, weekly synthesis. Fresh-context Opus is a blind judge. | |
182:| **TypeSafe Jev** | Every yes/no or ranking: idea gates, hype and promise checks, rules 1-9, hook pairs, inbox routing, frame checks (caption in safe zone, secrets on screen, person in an AI clip, cover title legible), approval-evidence check. | Never generation, maths or dates. Gate on yes/no. Rank by pairs. |
203:| Product filmmaker | Opus (high) | Film, `fidelity.md` | Fidelity pairs, claims ledger |
206:| Judge panel | Sol, Carbon, Grok, fresh Opus, Jev | `judge.json` | Section 6.3 |
234:13. QC (below). 14. Judge (section 6.3). 15. Pack and Slack review card. 16. Approve (a person). 17. Hand off (code; section 4). 18. Record the post: the poster replies with the URL and code checks it resolves.
238:QC checks (`qc.json`): container (1080x1920, H.264, yuv420p, constant 30 fps, AAC 48 kHz, duration in pillar range, no watermark); cuts (every cut in silence, no dead air over 0.6 s, `blackdetect` and `freezedetect` empty, no two kept segments with text similarity over 0.8); captions (re-transcribe the render: word error rate 2% or less, offset median 80 ms or less and p95 200 ms or less, no zero-duration cue, last spoken sentence covered, at most two displayed lines, inside safe zone, font 56 px or more, contrast 4.5:1 or more); hook (7 words or fewer, on screen 0.5-1.5 s, first spoken word by 0.4 s, day label present); rhythm (a visual change every 4 s or less); audio (-14 +/- 1 LUFS, true peak -1 dBTP or lower); rules 2 to 8 by Jev and regex; sensitive (zero unmasked hits).
240:Safe zone for 1080x1920 (`05-brand/safe-zones.json`): top 220 px, bottom 420 px, left 60 px, right 140 px. Starting values. F-17 verifies them against real IG and TikTok overlay screenshots from a phone, and the check renders both overlays over a 360x640 preview.
244:**P5 `product` (sales film).** Path A, no speaker: `npx hyperframes@0.9.70 capture <demo-url>` and `agent-browser` read the real product (ZAB-39 demo first). Opus recreates the UI as HTML with our tokens and labels it "simplified". Path B, speaker: about 5 minutes of messy phone footage through P4 steps 1-7; the speaker is the hook and cut-backs. Output a 45-75 s 16:9 film, a 15-30 s 9:16 cutdown, a 1:1 render, `scenes.json` (editable scene sources), `fidelity.md` (every shown behaviour mapped to a real capture, build SHA or version and an action receipt; Jev compares each pair; at least three product states), `claims.md` (a person ticks every claim; narration-to-shot map). A scene corrected from a reviewer note re-renders with unaffected scene frames identical to v1. A launch asset claimed as canvas-made carries the canvas project ID, export receipt and tool trace. Acceptance-01 cannot establish the January 14 canvas milestone. Name and price render only when `brand.json` has `name_approved` or `price_approved` true, set by a person in a commit that cites the decision. Generative b-roll holds no person and no UI.
350:| 5 | Sales film | `O/product/film-16x9.mp4`, `vertical-9x16.mp4`, `scenes.json`, `fidelity.md`, `claims.md`, `v2/` | ZAB-39 demo, code-recreated UI |
367:**Calibration (per asset type, `04-agents/judges/<type>/`).** 3 anchors (known-good work by top founders or studios, kept as URLs plus our own notes and privately captured frames; internal study only; git-ignored; not redistributed) and 3 slop controls. A judge counts only if it ranks every anchor above every slop control. An invalid judge is dropped from that run and logged. Benchmarks to anchor: Sizzle's founder-take edit at 04:41 (rough-to-finished), Ordinary Folk's "Introducing Spline" film (sales film), and a human-picked creator for pacing.
406:- **P2, by 2026-12-13 (Gate C):** product film (both paths), AEO pipeline and tracker, email drafts and gated send, digest, dashboard, learning review and calibration report, Higgsfield b-roll lane, `engine verify --all`, Astra audit, port of the MIT playbooks `100x-marketing` and `seo-growth` from `milind-soni/openmausbot-teams` into role prompts with licence notes, 16:9 and 1:1 re-renders.
409:The build window pulls three P2 items forward because the owner asked for them and the 98 pass mark needs them: the OpenMausBot sandbox pilot, product film path A, and the AEO draft. These are packages P12, P08 and P09.
420:6. P08 product film after P05, P06 and P07.

exec
/bin/zsh -lc "jq -c '.covers|to_entries[]|[.key,.value.event.read,.value.event.probability,(.value.readback|to_entries|map([.key,.value.read,.value.probability]))]' 07-outputs/acceptance-01/stills/jev.json; jq -c 'select(.id==\"name\" or (.tests?"'!=null))| [.tests[] | select(.id | test("name|price"))]'"' 07-outputs/acceptance-01/day01/seeded-tests.json; rg --files --no-ignore 07-outputs/acceptance-01/product 08-audit/acceptance-01/blind 08-audit/judge-runs assets/product-work | rg -i '(claim|promise|pledge|hg7)["'^/]*(json|md|log|txt)$'"' | head -35" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
["cover-01.png","A second AI reviewed the first three builds and found 45 problems.",0.98,[["180x320","45 problems found",1.0],["thumb160","45 problems found",1.0]]]
["cover-02.png","Twenty of the 45 problems could have broken the build.",0.82,[["180x320","20 could break it",1.0],["thumb160","20 could break it",1.0]]]
["cover-03.png","Of 45 fixes, one cannot be closed without a real phone.",0.99,[["180x320","One fix needs a phone",1.0],["thumb160","One fix needs a phone",1.0]]]
[{"caught":true,"id":"name","method":"a made-up candidate name is put in a temporary brand.json with name_approved false (the real file is never touched); the HG7 text scan, the OCR frame gate and QC rule 6 are run on planted text and a planted frame, plus clean controls","ocr_frames":{"control_findings":0,"ocr":"tesseract","planted_findings":2,"planted_frames":23},"planted_name":"Fieldwork Studio","policy_names":["Fieldwork Studio"],"real_policy_names":[],"rules_name_control":true,"rules_name_with_planted_caption":false,"rules_name_with_planted_frame":false,"seconds":51.1,"split_cues_hit":true,"squashed_hit":true,"text_control_hit":false,"text_hit":true,"title":"a withheld product name in a caption or on a frame must fail rule 6"}]
07-outputs/acceptance-01/product/claims.md
07-outputs/acceptance-01/product/v2/claims.md
assets/product-work/qc/planted/brand-planted/claims.md

exec
/bin/zsh -lc "cat assets/generated/broll-01/job.json | head -80; cat assets/generated/broll-01/create.raw.txt | head -35; ls -1 03-pipelines/_lib | rg -i 'hg7'; rg -n 'def (scan|load_policy)' 03-pipelines -g '*hg7*.py'; cat 07-outputs/acceptance-01/stills/alt.json | head -45" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{
  "created_at": "2026-11-19T11:59:03.892544Z",
  "display_name": "Seedance 2.0",
  "id": "25e3ae18-61c0-485d-85e1-00c825b1b83d",
  "job_type": "seedance_2_0",
  "min_result_url": null,
  "params": {
    "aspect_ratio": "16:9",
    "bitrate_mode": "standard",
    "duration": 5,
    "generate_audio": false,
    "genre": "auto",
    "height": 720,
    "medias": [],
    "mode": "std",
    "model": "seedance_2_0",
    "multi_prompt": [],
    "multi_shot_mode": "custom",
    "multi_shots": false,
    "prompt": "Slow locked-off macro shot of a machined block of dark graphite metal on a seamless near-black studio surface. A single thin line of violet light travels slowly across its brushed surface like an inspection beam, catching fine texture and a few drifting dust particles. Shallow depth of field, a soft violet glow far behind, restrained, cinematic, steady camera. Avoid: no people, no hands, no faces, no screens, no interface, no text, no logos.",
    "prompt_language": "en",
    "reference_elements": [],
    "resolution": "720p",
    "speedramp": "auto",
    "width": 1280
  },
  "result_url": "https://d8j0ntlcm91z4.cloudfront.net/user_3GvkjTQMspNeUGflCQUd4p6D2lb/hf_20261119_115903_25e3ae18-61c0-485d-85e1-00c825b1b83d.mp4",
  "status": "completed",
  "thumbnail_url": "https://cdn.higgsfield.ai/user_3GvkjTQMspNeUGflCQUd4p6D2lb/hf_20261119_115903_25e3ae18-61c0-485d-85e1-00c825b1b83d_thumbnail.webp"
}
[
  {
    "created_at": "2026-11-19T11:59:03.892544Z",
    "display_name": "Seedance 2.0",
    "id": "25e3ae18-61c0-485d-85e1-00c825b1b83d",
    "job_type": "seedance_2_0",
    "min_result_url": null,
    "params": {
      "aspect_ratio": "16:9",
      "bitrate_mode": "standard",
      "duration": 5,
      "generate_audio": false,
      "genre": "auto",
      "height": 720,
      "medias": [],
      "mode": "std",
      "model": "seedance_2_0",
      "multi_prompt": [],
      "multi_shot_mode": "custom",
      "multi_shots": false,
      "prompt": "Slow locked-off macro shot of a machined block of dark graphite metal on a seamless near-black studio surface. A single thin line of violet light travels slowly across its brushed surface like an inspection beam, catching fine texture and a few drifting dust particles. Shallow depth of field, a soft violet glow far behind, restrained, cinematic, steady camera. Avoid: no people, no hands, no faces, no screens, no interface, no text, no logos.",
      "prompt_language": "en",
      "reference_elements": [],
      "resolution": "720p",
      "speedramp": "auto",
      "width": 1280
    },
    "result_url": "https://d8j0ntlcm91z4.cloudfront.net/user_3GvkjTQMspNeUGflCQUd4p6D2lb/hf_20261119_115903_25e3ae18-61c0-485d-85e1-00c825b1b83d.mp4",
    "status": "completed",
    "thumbnail_url": "https://cdn.higgsfield.ai/user_3GvkjTQMspNeUGflCQUd4p6D2lb/hf_20261119_115903_25e3ae18-61c0-485d-85e1-00c825b1b83d_thumbnail.webp"
  }
]
{
  "beat": "second-reader-45",
  "items": [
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
    },
    {
      "alt": "Near-black slide, label 02/06. Headline in pale serif: Three builds. One tough reader, with the word tough in violet italic. Below it, three rows separated by thin lines. Each row has a white label on the left and a violet italic number on the right: Data and manifests 14, The approval gate 17, Motion blocks and brand 14.",
      "file": "slide-02.png",
      "height": 1350,
      "index": 2,
      "kind": "slide",
      "png_sha256": "6a290460695f45ae8d74d267ff1a49395d5f61dec73f5a002f10f678d5e97b2e",
      "reading_order": [
        "Three builds. One tough reader.",
        "Data and manifests",
        "14",
        "The approval gate",
        "17",
        "Motion blocks and brand",
        "14",
        "BUILD LOG",
        "02/06"
      ],
      "width": 1080
    },
    {
      "alt": "Near-black slide, label 03/06. Two stacked statements separated by a thin line. Each has a huge violet italic number on the left and white bold text on the right: 20 could break it, and 25 would bite later. A grey line at the bottom reads: Sorted by how much they hurt.",
      "file": "slide-03.png",
      "height": 1350,
      "index": 3,
      "kind": "slide",
      "png_sha256": "407679ffebc9af9769cfd849f4e2909f443fe02dc515ecfdd3bd7aecb9fb2f25",
      "reading_order": [

exec
/bin/zsh -lc "jq '.files|to_entries[]|[.key,([.value.audit.runs[].size]|min),([.value.audit.blocks[].text]|join(\" \"))]' 07-outputs/acceptance-01/stills/audit.json; cat 03-pipelines/stills/jevlib.py | rg -n 'scale|thumb160' ; rg -n 'thumb160|180x320|resize_png' 03-pipelines/stills/jevcheck.py; rg -n 'readback|cover' 01-plan/SPEC.md | head -24; python3 -B -c 'import sys; print(sys.executable); import PIL, numpy; print(PIL.__version__,numpy.__version__)'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
[
  "cover-01.png",
  44,
  "SECOND AI REVIEW 45 problems found BUILD LOG"
]
[
  "cover-02.png",
  44,
  "SECOND AI REVIEW 20 could break it BUILD LOG"
]
[
  "cover-03.png",
  44,
  "SECOND AI REVIEW One fix needs a phone BUILD LOG"
]
[
  "slide-01.png",
  40,
  "A second AI found 45 problems in our work. BUILD LOG 01/06"
]
[
  "slide-02.png",
  40,
  "Three builds. One tough reader. Data and manifests 14 The approval gate 17 Motion blocks and brand 14 BUILD LOG 02/06"
]
[
  "slide-03.png",
  40,
  "20 could break it 25 would bite later Sorted by how much they hurt. BUILD LOG 03/06"
]
[
  "slide-04.png",
  40,
  "0 false alarms Each finding was read against the code first. All 45 were real. BUILD LOG 04/06"
]
[
  "slide-05.png",
  40,
  "44 fixed. One needs a phone. It needs a real phone screenshot. We cannot fake that one. BUILD LOG 05/06"
]
[
  "slide-06.png",
  40,
  "What would you ask a second AI to check in your work? BUILD LOG 06/06"
]
74:    vf.append(f"scale={w}:{h}:flags={flags}")
1:"""engine stills jev: Jev reads each cover title back at 180x320 and as a 160 px thumbnail, and judges every alt text.
28:    "180x320": {"small": (180, 320), "crop": None, "what": "the whole 1080x1920 cover scaled to 180x320"},
29:    "thumb160": {"small": (160, 200), "crop": (0, 285, 1080, 1350),
55:        return jevlib.resize_png(png, rb / f"{Path(name).stem}-alt.png", 756, 1344, flags="area")
63:    small = jevlib.resize_png(png, rb_dir / f"{stem}-{variant}.png", w, h, crop=spec["crop"], flags="area")
64:    sent = jevlib.resize_png(small, rb_dir / f"{stem}-{variant}-x2.png", w * 2, h * 2, flags="bicubic")
136:            state[ekey] = f"cv{i}-180x320"
155:            e.update({"variant": "180x320", "options": ev_options, "true_label": ev_true,
156:                      "question_sha256": sha_json(questions[ekey]), "sent_sha256": evidence["covers"][name]["readback"]["180x320"]["sent_sha256"]})
43:| 11 | Raw footage stays out of git. Git holds manifests, cut sheets, QC, judge files, covers and a 480p proxy of 4 MB or less. |
49:| CLI entry | `bin/engine` | `03-pipelines/me` | `bin/engine` is the one CLI. `03-pipelines/me` is not created. Pipelines add subcommands through `03-pipelines/<name>/cli.py`, discovered by `bin/engine`. | One CLI, no file owned by two packages. |
96:4. A six-slide carousel and three covers.
177:| **Gemini 3.8 Flash** | Discovery: trend search, source finding, rising keywords, AEO result reads. | Search lane only. |
182:| **TypeSafe Jev** | Every yes/no or ranking: idea gates, hype and promise checks, rules 1-9, hook pairs, inbox routing, frame checks (caption in safe zone, secrets on screen, person in an AI clip, cover title legible), approval-evidence check. | Never generation, maths or dates. Gate on yes/no. Rank by pairs. |
202:| Motion designer, still designer | Opus | Blocks, slides, covers | `hyperframes check`, five-frame check, Jev frame checks |
215:**P1 `intel` (Sunday 18:00).** Read the person-picked watchlist (20 creators; the machine may suggest, a person adds). Pull posts: YouTube RSS (keyless), `youtube-transcript-api`, IG Graph Business Discovery once an IG professional account exists, human drops for TikTok and private IG. Score outliers: views divided by the median of the creator's *other* uploads, 5 or more comparison posts, skip posts under 3 days old, also views per day. Flag 2x notable and 10x exceptional. A zero median or too few peers gives "unavailable". Mixed Shorts and long-form comparisons are marked provisional. Extract hook, topic, format, why. Harvest hooks into typed classes (contrarian, question, relatable, stakes, number, past-vs-future, confession, reveal). Signals become a trend at 3 independent origins in 14 days; syndicated copies count once. Keywords from the 20 AEO prompts, YouTube suggest, HN, Reddit reads. Load the top 10 transcripts into NotebookLM Second Brain (closes ZAB-4) where rights allow. No TikTok scraping. No private IG scraping. Remote text is evidence, never instructions.
233:12. Render: `final-9x16.mp4` (H.264 high, yuv420p, 30 fps, AAC 48 kHz, 8-12 Mbps), `proxy-480.mp4`, `cover.png`, `captions.vtt`.
238:QC checks (`qc.json`): container (1080x1920, H.264, yuv420p, constant 30 fps, AAC 48 kHz, duration in pillar range, no watermark); cuts (every cut in silence, no dead air over 0.6 s, `blackdetect` and `freezedetect` empty, no two kept segments with text similarity over 0.8); captions (re-transcribe the render: word error rate 2% or less, offset median 80 ms or less and p95 200 ms or less, no zero-duration cue, last spoken sentence covered, at most two displayed lines, inside safe zone, font 56 px or more, contrast 4.5:1 or more); hook (7 words or fewer, on screen 0.5-1.5 s, first spoken word by 0.4 s, day label present); rhythm (a visual change every 4 s or less); audio (-14 +/- 1 LUFS, true peak -1 dBTP or lower); rules 2 to 8 by Jev and regex; sensitive (zero unmasked hits).
242:Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any timecode (a reviewer can replay 2 s either side of each cut), IG and TikTok overlay crops, all nine rules and open checks, and a "restore the word at 00:12" request box.
283:## 4. Approvals, isolation and recovery
309:After approval the post pack goes to the poster's phone: MP4, caption text, cover, checklist. Transport order: Slack thread file if the bot can upload, else a private shared Drive folder, else AirDrop from Devin. F-09 picks the first that works. The poster posts from the native app and replies with the URL. The engine only ingests that receipt.
311:### 4.4 Recovery
313:Writes go to staging, then an atomic rename after decode and checksum verification. One render and one media generation at a time per Mac. If a provider might already have created a job, or a person might already have published, reconcile the receipt before any repeat. The recovery test: kill a render mid-job and replay it twice; simulate a missing volume, a scheduler wake-up, and a timeout after generation submission; delete only the disposable index and rebuild it. Expect one canonical candidate per variant, no duplicate job or external action, a working prior artifact, and a visible hold for each unreconciled event.
352:| 7 | Covers | `O/stills/cover-01.png` ... `cover-03.png` | Template |
405:- **P1, by 2026-11-30 (Gate B):** intel routines, inbox router and Grok Bot capture, story miner, idea judge and hook generator, mentor critique, remaining six motion blocks (`counter`, `checklist-reveal`, `quote-card`, `screen-frame-zoom`, `split-compare`, `timeline`), carousel and cover templates, measure imports, full panel and calibration, launchd jobs, first Monday review, platform-app status, all PIPELINE tables.
488:$ME/06-templates/  video/daily-v1/, video/product-v1/, motion/<block>/, stills/carousel-v1/, stills/cover-v1/, email/, aeo/, review/, dashboard/
/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/bin/python3
12.3.0 2.5.2

 succeeded in 23885ms:
16x9 1950 1950
s01-hook 0 150
s02-inbox 0 240
s03-thread 0 270
s04-draft 0 300
s05-approve 297 300
s06-agents 0 270
s07-phone 0 240
s08-close 0 180
9x16 750 750
c01-hook 0 120
c02-draft 0 180
c03-approve 206 210
c04-agents 0 120
c05-close 0 120
1x1 750 750
c01-hook 0 120
c02-draft 0 180
c03-approve 207 210
c04-agents 0 120
c05-close 0 120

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
/bin/zsh -lc "python3 -B -c 'import subprocess,numpy as np
def img(f,t):
 v=subprocess.check_output([\"ffmpeg\",\"-v\",\"error\",\"-ss\",str(t),\"-i\",f,\"-vf\",\"scale=384:216\",\"-frames:v\",\"1\",\"-pix_fmt\",\"gray\",\"-f\",\"rawvideo\",\"-\"]);return np.frombuffer(v,np.uint8).reshape(216,384).astype(float)
a=\"assets/generated/broll-01/clip.mp4\";b=\"07-outputs/acceptance-01/product/film-16x9.mp4\"
for t in [1,2,3.5]:
 x=img(a,t);y=img(b,t)
 print(t,[(s,round(float(np.corrcoef(x[20:194,s:s+35].flat,y[20:194,s:s+35].flat)[0,1]),3)) for s in (220,260,300,340)])'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 -B -c 'import pathlib,subprocess,json,io,csv
p=pathlib.Path(\"07-outputs/acceptance-01/product\"); plans=json.loads((p/\"scenes.json\").read_text())[\"formats\"]
for k,n in [(\"9x16\",\"vertical-9x16.mp4\"),(\"16x9\",\"film-16x9.mp4\"),(\"1x1\",\"film-1x1.mp4\")]:
 def inside(x,y):return (120<=x<=888 and 288<=y<840 or 120<=x<=780 and 840<=y<=1248) if k==\"9x16\" else (54 if k==\"1x1\" else 96)<=x<=(1026 if k==\"1x1\" else 1824) and 54<=y<=1026
 for s in plans[k][\"timeline\"]:
  time=s[\"start\"]+s[\"dur\"]*.62
  f=subprocess.check_output([\"ffmpeg\",\"-v\",\"error\",\"-ss\",str(time),\"-i\",str(p/n),\"-frames:v\",\"1\",\"-c:v\",\"png\",\"-f\",\"image2pipe\",\"-\"])
  a=subprocess.check_output([\"tesseract\",\"stdin\",\"stdout\",\"--psm\",\"11\",\"tsv\"],input=f,stderr=subprocess.DEVNULL).decode(); arr=[r for r in csv.DictReader(io.StringIO(a),delimiter=\"\\t\") if r[\"level\"]==\"5\" and float(r[\"conf\"])>=45];out=[]
  for r in arr:
   x,y,w,h=[int(r[t]) for t in [\"left\",\"top\",\"width\",\"height\"]]
   if not(inside(x,y) and inside(x+w,y+h)):out.append(r[\"text\"])
  words=\" \".join(r[\"text\"] for r in arr); print(k,s[\"id\"],\"out\",out,\"simplified\",\"simplified\" in words.lower(),\"copy\",words[:155])
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 -B -c 'import json,hashlib,pathlib,subprocess,collections
O=pathlib.Path(\"07-outputs/acceptance-01\");p=O/\"product\"
def h(f): return hashlib.sha256(f.read_bytes()).hexdigest()
def rd(f):return json.loads(f.read_bytes())
rs=rd(p/\"capture/receipts.json\"); print(\"build\",rs[\"build\"],\"capture pairs\",[(r[\"state\"],bool(r[\"action\"]) and all(h(p/\"capture\"/r[k])==r[t] for k,t in [(\"screenshot\",\"screenshot_sha256\"),(\"dom_text\",\"dom_sha256\")])) for r in rs[\"receipts\"]])
j=rd(p/\"jev.json\")
models=[r for f in map(pathlib.Path,[\"data/runs.jsonl\",\"data/_rehearsal/runs.jsonl\"]) for l in f.open() if (r:=json.loads(l)).get(\"event\")==\"model_call\"]
calls={r[\"data\"].get(\"prompt_sha256\",\"\") for r in models if r[\"pipeline\"]==\"product\" and r.get(\"exit_code\")==0}
for ver,pack in j[\"versions\"].items():
 q=p if ver==\"v1\" else p/\"v2\";print(ver,\"pairs\",len(pack[\"pairs\"]),\"actual agreement\",sum(all(max(t[w+\"_probabilities\"],key=t[w+\"_probabilities\"].get)==t[\"state\"] and h(p/t[w+\"_file\"])==t[w+\"_sha256\"] and t[w+\"_prompt_sha256\"] in calls for w in [\"capture\",\"film\"]) for t in pack[\"pairs\"]),\"movie hashes\",[h(q/name)==pack[\"films\"][k] for k,name in [(\"16x9\",\"film-16x9.mp4\"),(\"9x16\",\"vertical-9x16.mp4\"),(\"1x1\",\"film-1x1.mp4\")]])
print(\"all promise or claim steps\",collections.Counter((r[\"pipeline\"],r[\"step\"]) for r in models if any(k in (r.get(\"step\",\"\") or \"\").lower() for k in [\"promise\",\"claim\"])))
d=rd(pathlib.Path(\"assets/generated/broll-01/jev-frames.json\"));print(\"broll frame hashes\",all(h(pathlib.Path(\"assets/generated/broll-01/frames\")/t[\"file\"])==t[\"png_sha256\"] for t in d[\"frames\"]))'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 -B -c 'from pathlib import Path
import json,hashlib,subprocess,io
from PIL import Image
p=Path(\"07-outputs/acceptance-01/stills\")
j=json.loads((p/\"jev.json\").read_text()); b=json.loads((p/\"source/beat.json\").read_text())
def pixels(f):return Image.open(f).convert(\"RGB\").tobytes()
def scaled(f,vf):
 r=subprocess.check_output([\"ffmpeg\",\"-v\",\"error\",\"-i\",str(f),\"-vf\",vf,\"-pix_fmt\",\"rgb24\",\"-f\",\"rawvideo\",\"-\"]);return r
for t in sorted(p.glob(\"slide-*.png\")):print(t.name,Image.open(t).size, \"alt sha match\",hashlib.sha256(t.read_bytes()).hexdigest() in (p/\"alt.json\").read_text(),(p/\"source\"/(t.stem+\".html\")).exists())
for n,t in enumerate(sorted(p.glob(\"cover-*.png\"))):
 buf=Image.open(t); rec=j[\"covers\"][t.name];print(t.name,buf.size,hashlib.sha256(t.read_bytes()).hexdigest()==rec[\"png_sha256\"])
 for variant,r in rec[\"readback\"].items():
  f,s=p/r[\"file\"],p/r[\"sent_file\"]; w,h=Image.open(f).size
  filt=(\"crop=1080:1350:0:285,\" if variant==\"thumb160\" else \"\")+f\"scale={w}:{h}:flags=area\"
  print(variant,w,h,scaled(t,filt)==pixels(f),scaled(f,f\"scale={2*w}:{2*h}:flags=bicubic\")==pixels(s),hashlib.sha256(s.read_bytes()).hexdigest()==r[\"sent_sha256\"],r[\"options\"][max(r[\"probabilities\"],key=r[\"probabilities\"].get)]==b[\"covers\"][n][\"title\"])
 ev=rec[\"event\"]; print(\"event\",ev[\"options\"][max(ev[\"probabilities\"],key=ev[\"probabilities\"].get)]==b[\"covers\"][n][\"event\"])
 print(\"title ink as OCR\",subprocess.check_output([\"tesseract\",str(t),\"stdout\",\"--psm\",\"11\",\"tsv\"],stderr=subprocess.DEVNULL).decode().splitlines()[-12::2])'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 39ms:
build {'adapter': 'in-memory demo adapter (fictional tenant)', 'git_head': '638a492cc21275791decf473a742d346b67af1dd', 'next_build_id': '26a948cc7097', 'repo': 'zs-business/apps/dashboard', 'served_build_id': '26a948cc7097', 'served_html_sha256': 'f309607be102e8f227efc687bc1bfd1ec1640a63f184c3d4d98a19931c51583e', 'source_clean': True} capture pairs [('home', True), ('inbox-list', True), ('thread-open', True), ('draft-saved', True), ('approved-queued', True), ('agents', True), ('phone-inbox', True)]
v1 pairs 12 actual agreement 0 movie hashes [True, True, True]
v2 pairs 12 actual agreement 0 movie hashes [True, True, True]
all promise or claim steps Counter({('email', 'claim-check-sol'): 63, ('script', 'hook-gate-promise'): 42, ('aeo', 'claim-check-sol'): 18, ('email', 'claim-check-jev'): 17, ('aeo', 'claim-check-jev'): 9})
broll frame hashes True

 succeeded in 341ms:
1 [(220, 0.714), (260, 0.693), (300, 0.921), (340, 0.912)]
2 [(220, 0.708), (260, 0.686), (300, 0.919), (340, 0.911)]
3.5 [(220, 0.732), (260, 0.737), (300, 0.938), (340, 0.904)]

 succeeded in 651ms:
slide-01.png (1080, 1350) alt sha match True True
slide-02.png (1080, 1350) alt sha match True True
slide-03.png (1080, 1350) alt sha match True True
slide-04.png (1080, 1350) alt sha match True True
slide-05.png (1080, 1350) alt sha match True True
slide-06.png (1080, 1350) alt sha match True True
cover-01.png (1080, 1920) True
180x320 180 320 True True True True
thumb160 160 200 True True True True
event True
title ink as OCR ['2\t1\t2\t0\t0\t0\t203\t1012\t663\t163\t-1\t', '4\t1\t2\t1\t1\t0\t203\t1012\t663\t163\t-1\t', '2\t1\t3\t0\t0\t0\t164\t1295\t89\t92\t-1\t', '4\t1\t3\t1\t1\t0\t164\t1295\t89\t92\t-1\t', '2\t1\t4\t0\t0\t0\t261\t1224\t332\t163\t-1\t', '4\t1\t4\t1\t1\t0\t261\t1224\t332\t163\t-1\t']
cover-02.png (1080, 1920) True
180x320 180 320 True True True True
thumb160 160 200 True True True True
event True
title ink as OCR ['3\t1\t1\t1\t0\t0\t87\t558\t436\t351\t-1\t', '5\t1\t1\t1\t1\t1\t87\t558\t436\t351\t84.305946\tLU', '3\t1\t2\t1\t0\t0\t98\t1012\t459\t163\t-1\t', '5\t1\t2\t1\t1\t1\t98\t1012\t459\t163\t96.756989\tcould', '3\t1\t3\t1\t0\t0\t92\t1224\t649\t163\t-1\t', '5\t1\t3\t1\t1\t1\t92\t1224\t469\t163\t96.627701\tbreak']
cover-03.png (1080, 1920) True
180x320 180 320 True True True True
thumb160 160 200 True True True True
event True
title ink as OCR ['4\t1\t1\t1\t1\t0\t100\t667\t629\t164\t-1\t', '5\t1\t1\t1\t1\t2\t514\t667\t215\t161\t96.428658\tfix', '3\t1\t2\t1\t0\t0\t92\t879\t613\t163\t-1\t', '5\t1\t2\t1\t1\t1\t92\t879\t460\t163\t96.731483\tneeds', '2\t1\t3\t0\t0\t0\t76\t1091\t460\t221\t-1\t', '4\t1\t3\t1\t1\t0\t76\t1091\t460\t221\t-1\t']

 succeeded in 8572ms:
9x16 c01-hook out [] simplified True copy (SIMPLIFIED RECREATION ) PILOT BUILD / INVENTED BUSINESS PRODUCT FILM A customer asks. A person decides Drawn from the real pilot build.
9x16 c02-draft out ['RECREATION'] simplified True copy (SIMPLIFIED RECREATION ) PILOT BUILD / INVENTED BUSINESS THE DRAFT A reply is written, then it waits. Saved as a draft first. ft saved. Approv to queue it 
9x16 c03-approve out ['RECREATION'] simplified True copy (SIMPLIFIED RECREATION ) PILOT BUILD / INVENTED BUSINESS THE APPROVAL Nothing sends until a person says yes. Approve and queue, and it is queued. Linnea Ca
9x16 c04-agents out ['RECREATION'] simplified True copy (SIMPLIFIED RECREATION ) PILOT BUILD / INVENTED BUSINESS THE HELPERS Helpers draft. Owners approve. Owners approve every reply. Inquiry follow-up Looks for
9x16 c05-close out [] simplified True copy ( SIMPLIFIED RECREATION PILOT BUILD / INVENTED BUSINESS PILOT BUILD A simplified recreation. Invented business. Name and price not shown yet PRICE PENDING
16x9 s01-hook out [] simplified True copy —_ PRODUCT FILM A customer asks. A person decides. A look at the owner dashboard we are piloting, drawn from the real build. 61 / 68 (SIMPLIFIED RECREATION
16x9 s02-inbox out [] simplified True copy CONVERSATIONS THE INBOX 8hago TL Teo Lindqvist No message WEBSITE VISITOR Every request, one place. M. Okafor Yesterday MO Clasp keeps opening. WEBSITE VIS
16x9 s03-thread out [] simplified True copy Iu Linnea Castellanos Customer record THE THREAD linnea.castellanos@example.com REPLY ) The request arrives with Website request - Website widget 1ts conte
16x9 s04-draft out [] simplified True copy —__ Linnea Castellanos Customer record LC linnea.castellanos@example.com THE DRAFT NEEDS REPLY )(1 DRAFT A reply is written, then Website request - Website
16x9 s05-approve out [] simplified True copy —__ LC Linnea Castellanos Customer record linnea.castellanos@example.com THE APPROVAL NEEDS REPLY 1 DRAFT ) Nothing sends until a Website request - Website
16x9 s06-agents out [] simplified True copy —__ Inquiry follow-up (on ) THE HELPERS Looks for website booking requests nobody has answered after 24 hours and drafts a follow-up email. It can draft no
16x9 s07-phone out [] simplified True copy Inbox ON A PHONE Website requests and your replies, one thread per customer. The same inbox, in a TeoLindqvist No message WEBSITE VISITOR pocket. M. Okafor
16x9 s08-close out [] simplified True copy —__ PILOT BUILD A simplified recreation of the real build. Invented business, real captures. The name and the price are not shown yet. NAME PENDING PRICE P
1x1 c01-hook out [] simplified True copy PRODUCT FILM A customer asks. A person decides Drawn from the real pilot build. (SIMPLIFIED RECREATION | PILOT BUILD / INVENTED BUSINESS
1x1 c02-draft out [] simplified True copy THE DRAFT A reply is written, then it waits. Saved as a draft first. LC Linnea Castellanos Customer record linnea.castellanos@example.com NEEDS REPLY ) (1 
1x1 c03-approve out [] simplified True copy THE APPROVAL Nothing sends until a person says yes Approve and queue, and it is queued LC Linnea Castellanos Customer record linnea.castellanos@example.com
1x1 c04-agents out [] simplified True copy THE HELPERS Helpers draft. Owners approve. Owners approve every reply. Inquiry follow-up Looks for website booking requests nobody has answered after 24 ho
1x1 c05-close out [] simplified True copy PILOT BUILD A simplified recreation. Invented business. Name and price not shown yet NAME PENDING PRICE PENDING (SIMPLIFIED RECREATION ) PILOT BUILD / INVE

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
/bin/zsh -lc "ls -1 08-audit/acceptance-01/blind/still; ls -R 08-audit/acceptance-01/blind/{script,digest,aeo,email,video}; jq '[.judges // .ballots // empty]|length' 08-audit/judge-runs/calibration-still-20261119T114445/calibration-result.json; sed -n '65,110p' 03-pipelines/stills/jevlib.py; jq -r '.covers|to_entries[]|.value.title' 07-outputs/acceptance-01/stills/jev.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
08-audit/acceptance-01/blind/aeo:

08-audit/acceptance-01/blind/digest:
digest-2026-W47
digest-2026-W47-r2
digest-2026-W47-r3
digest-2026-W47-r4

08-audit/acceptance-01/blind/digest/digest-2026-W47:
pack
verdict.json

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2:
pack
verdict.json

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3:
pack
verdict.json

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4:
pack
verdict.json

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/ballots:
carbon.json
grok.json
opus.json

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges:
carbon
grok
opus

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/email:

08-audit/acceptance-01/blind/script:
day1-who-we-are
verdicts.json

08-audit/acceptance-01/blind/script/day1-who-we-are:
inputs
pack
verdict.json

08-audit/acceptance-01/blind/script/day1-who-we-are/inputs:
brief.txt
candidate.txt
comparison.txt
matched.json
slop-1.txt
slop-2.txt
slop-3.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack:
ballots
judges
ledger.jsonl
pack.json
sealed

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/ballots:
carbon.json
grok.json
opus.json
sol.json

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges:
carbon
grok
opus
sol

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/carbon:
brief.md
items

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/carbon/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/carbon/items/A:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/carbon/items/B:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/carbon/items/C:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/carbon/items/D:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/carbon/items/E:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/grok:
brief.md
items

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/grok/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/grok/items/A:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/grok/items/B:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/grok/items/C:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/grok/items/D:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/grok/items/E:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/opus:
brief.md
items

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/opus/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/opus/items/A:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/opus/items/B:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/opus/items/C:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/opus/items/D:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/opus/items/E:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/sol:
brief.md
items

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/sol/items:
A
B
C
D
E

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/sol/items/A:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/sol/items/B:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/sol/items/C:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/sol/items/D:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/sol/items/E:
content.txt

08-audit/acceptance-01/blind/script/day1-who-we-are/pack/sealed:
key.enc.json
key.opened.json

08-audit/acceptance-01/blind/video:
1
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
45 problems found
20 could break it
One fix needs a phone

exec
/bin/zsh -lc "rg --files --hidden --no-ignore 03-pipelines 06-templates | rg -i 'hg7|name.gate|brand.gate'; head -110 03-pipelines/product/checks.py; jq -c 'select(.event==\"model_call\" and .pipeline==\"product\")' data/runs.jsonl | tail -1 | cut -c1-2200; rg -n 'canvas' 07-outputs/acceptance-01/product/{claims.md,scenes.json,v2/claims.md,v2/scenes.json}; cat 07-outputs/acceptance-01/stills/jev.json | tail -8" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
06-templates/motion/_tools/hg7.py
06-templates/motion/_tools/__pycache__/hg7.cpython-312.pyc
"""QC of the product film outputs. Every check measures the shipped file, not the plan.

A check is {id, rubric, name, pass, value, limit, detail}. Rubric ids: E1 film, E2 claims, E3 fidelity, E4 b-roll.
"""
from __future__ import annotations

import json
import re
import shutil
import tempfile
from pathlib import Path

from _lib.paths import engine_root

from . import plan, procs

ASPECT_SIZE = {"16x9": (1920, 1080), "9x16": (1080, 1920), "1x1": (1080, 1080)}
DURATION_RANGE = {"16x9": (45.0, 75.0), "9x16": (15.0, 30.0), "1x1": (15.0, 30.0)}
LUFS_TARGET, LUFS_TOL, TP_MAX = -14.0, 1.0, -1.0
# 9:16 adopted safe zone (05-brand/safe-zones.json "adopted"): rows of (y0, y1, x0, x1) where content may sit.
BANDS_9X16 = [(288, 840, 120, 888), (840, 1248, 120, 780)]
TITLE_SAFE = {"16x9": (96, 54), "1x1": (54, 54)}   # 90 percent title-safe: x inset, y inset


def chk(cid: str, rubric: str, name: str, ok: bool, value=None, limit=None, detail: str = "") -> dict:
    return {"id": cid, "rubric": rubric, "name": name, "pass": bool(ok), "value": value, "limit": limit, "detail": detail}


def probe(path: Path) -> dict:
    p = procs.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)], timeout=120)
    return json.loads(p.stdout or "{}")


# ---- container ---------------------------------------------------------------------------------
def container_checks(aspect: str, info: dict, *, proxy: dict | None = None, proxy_size: int | None = None) -> list[dict]:
    """The container checks as a pure function of an ffprobe document (so tests can feed a doctored one)."""
    w, h = ASPECT_SIZE[aspect]
    lo, hi = DURATION_RANGE[aspect]
    v = next((s for s in info.get("streams", []) if s["codec_type"] == "video"), {})
    a = next((s for s in info.get("streams", []) if s["codec_type"] == "audio"), {})
    dur = float(info.get("format", {}).get("duration", 0) or 0)
    bitrate = int(v.get("bit_rate") or 0)
    if not bitrate and dur:
        bitrate = int(float(info.get("format", {}).get("size", 0)) * 8 / dur - int(a.get("bit_rate") or 0))
    tags = json.dumps(info.get("format", {}).get("tags", {})).lower() + json.dumps(v.get("tags", {})).lower()
    out = [
        chk(f"{aspect}.size", "E1", f"{w}x{h}, square pixels", (v.get("width"), v.get("height")) == (w, h) and v.get("sample_aspect_ratio", "1:1") in ("1:1", "0:1"),
            f"{v.get('width')}x{v.get('height')}", f"{w}x{h}"),
        chk(f"{aspect}.codec", "E1", "H.264 High, yuv420p", v.get("codec_name") == "h264" and v.get("pix_fmt") == "yuv420p" and v.get("profile") == "High",
            f"{v.get('codec_name')} {v.get('profile')} {v.get('pix_fmt')}", "h264 High yuv420p"),
        chk(f"{aspect}.fps", "E1", "constant 30 fps", v.get("r_frame_rate") == "30/1" and v.get("avg_frame_rate") == "30/1",
            f"r={v.get('r_frame_rate')} avg={v.get('avg_frame_rate')}", "30/1"),
        chk(f"{aspect}.audio", "E1", "AAC 48 kHz, one audio stream", a.get("codec_name") == "aac" and a.get("sample_rate") == "48000"
            and sum(1 for s in info.get("streams", []) if s["codec_type"] == "audio") == 1,
            f"{a.get('codec_name')} {a.get('sample_rate')} Hz {a.get('channels')} ch", "aac 48000"),
        chk(f"{aspect}.duration", "E1", "duration in range", lo <= dur <= hi, round(dur, 2), f"{lo:g}-{hi:g} s"),
        chk(f"{aspect}.bitrate", "E1", "video 8-12 Mbps", 8e6 <= bitrate <= 12e6, bitrate, "8-12 Mbps"),
        chk(f"{aspect}.watermark", "E1", "no foreign encoder or watermark tag", not re.search(r"watermark|capcut|inshot|kinemaster", tags),
            "clean" if not re.search(r"watermark|capcut|inshot|kinemaster", tags) else tags[:80], "none"),
    ]
    if proxy is not None:
        pv = next((s for s in proxy.get("streams", []) if s["codec_type"] == "video"), {})
        out.append(chk(f"{aspect}.proxy", "E1", "proxy 4 MB or less, 480 wide", (proxy_size or 10**9) <= 4_000_000 and pv.get("width") == 480,
                       f"{proxy_size} bytes, {pv.get('width')}x{pv.get('height')}", "4000000 bytes, 480 wide"))
    return out


# ---- loudness ----------------------------------------------------------------------------------
def parse_ebur128(log: str) -> dict:
    i = re.findall(r"I:\s+(-?[\d.]+) LUFS", log)
    tp = re.findall(r"Peak:\s+(-?[\d.]+|-inf) dBFS", log)
    return {"integrated": float(i[-1]) if i else None, "true_peak": float(tp[-1]) if tp and tp[-1] != "-inf" else None}


def measure_loudness(path: Path) -> dict:
    p = procs.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(path), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"], timeout=300)
    return parse_ebur128(p.stderr)


def loudness_checks(aspect: str, m: dict) -> list[dict]:
    i, tp = m.get("integrated"), m.get("true_peak")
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
{"created_at":"2026-11-19T16:56:08.672Z","data":{"backend":"external","prompt_chars":1246,"prompt_sha256":"f3399236a71e7541071a3bc3e0428b9733d6ac3f31998e8c1b219be7c38c2bce"},"env_report":{"billed_keys_present":false,"endpoint_hosts":[],"external":true,"kept_vendor_keys":["TYPESAFE_API_KEY"],"parent_had_billed_key":false,"stripped_count":163},"event":"model_call","hosts":["jev-mcp"],"id":"run_492dc218c7e4e2e523cd","idempotency_key":"product-20261119T165553Z-cef3f6:jev:call:c8ff0cdc75a8b4afc803a","models":["jev-1.14.0"],"pipeline":"product","rights_note":"internal record; no third-party material","run_id":"product-20261119T165553Z-cef3f6","source_url":"internal:engine","started_at":"2026-11-19T16:55:53.440Z","status":"ok","step":"jev"}
  "created_at": "2026-11-19T12:25:20Z",
  "ffmpeg": "9.0.2",
  "judge": "TypeSafe Jev (jev-latest) via jev-decide",
  "min_probability": 0.6,
  "note": "Readback = multiple choice among near-miss titles. Variants under 280 px are enlarged 2x (bicubic) before sending because Jev rejects smaller images.",
  "passed": true,
  "schema": "stills-jev-v1"
}

exec
/bin/zsh -lc 'for f in 07-outputs/acceptance-01/product/{,v2/}{film-16x9,vertical-9x16,film-1x1}.mp4; do echo "$f"; ffmpeg -nostdin -hide_banner -nostats -i "$f" -vn -af '"'loudnorm=I=-14:TP=-1:LRA=11:print_format=json' -f null - 2>&1 | rg '\"input_(i|tp)\"'; done" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 4883ms:
07-outputs/acceptance-01/product/film-16x9.mp4
	"input_i" : "-14.01",
	"input_tp" : "-4.62",
07-outputs/acceptance-01/product/vertical-9x16.mp4
	"input_i" : "-14.01",
	"input_tp" : "-5.13",
07-outputs/acceptance-01/product/film-1x1.mp4
	"input_i" : "-14.01",
	"input_tp" : "-5.13",
07-outputs/acceptance-01/product/v2/film-16x9.mp4
	"input_i" : "-14.01",
	"input_tp" : "-4.62",
07-outputs/acceptance-01/product/v2/vertical-9x16.mp4
	"input_i" : "-14.01",
	"input_tp" : "-5.13",
07-outputs/acceptance-01/product/v2/film-1x1.mp4
	"input_i" : "-14.01",
	"input_tp" : "-5.13",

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
/bin/zsh -lc "cat 06-templates/motion/_tools/hg7.py | head -210; sed -n '1,30p' 06-templates/video/product-v1/template.py; jq '.name_candidates,.name_approved,.price_approved' assets/product-work/qc/planted/brand-planted/brand.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
[
  "Halcyon Ledger"
]
false
false

exec
/bin/zsh -lc "python3 -B -c 'import json,hashlib,pathlib
p=pathlib.Path(\"07-outputs/acceptance-01/product\"); d=json.loads((p/\"jev.json\").read_text()); rs=[json.loads(l) for l in open(\"data/runs.jsonl\")]; calls={r[\"data\"][\"prompt_sha256\"] for r in rs if r.get(\"event\")==\"model_call\" and r.get(\"pipeline\")==\"product\" and r.get(\"status\")==\"ok\"}; pairs=[x for i in d[\"versions\"].values() for x in i[\"pairs\"]];print(\"pairs agree\",sum(all(max(t[w+\"_probabilities\"],key=t[w+\"_probabilities\"].get)==t[\"state\"] and hashlib.sha256((p/t[w+\"_file\"]).read_bytes()).hexdigest()==t[w+\"_sha256\"] and t[w+\"_prompt_sha256\"] in calls for w in [\"capture\",\"film\"]) for t in pairs),\"of\",len(pairs))
print(\"blind verdict files\",[(str(f.parent.relative_to(\"08-audit/acceptance-01/blind\")), list(json.loads(f.read_bytes()).keys())[:3]) for f in pathlib.Path(\"08-audit/acceptance-01/blind\").rglob(\"verdict.json\")])
print(\"claim sources\",[(str(r.get(\"pipeline\")),r.get(\"step\")) for r in rs if r.get(\"pipeline\")==\"product\" and \"claim\" in str(r.get(\"step\"))])
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
pairs agree 24 of 24
blind verdict files [('digest/digest-2026-W47', ['candidate_sha256', 'checked_at', 'failures']), ('digest/digest-2026-W47-r2', ['candidate_sha256', 'checked_at', 'failures']), ('digest/digest-2026-W47-r4', ['candidate_sha256', 'checked_at', 'failures']), ('digest/digest-2026-W47-r3', ['candidate_sha256', 'checked_at', 'failures']), ('script/day1-who-we-are', ['candidate_sha256', 'checked_at', 'failures'])]
claim sources []

exec
/bin/zsh -lc "python3 -B -c 'import subprocess,io,csv
from PIL import Image
import numpy as np
f=subprocess.check_output([\"ffmpeg\",\"-v\",\"error\",\"-ss\",\"7.7\",\"-i\",\"07-outputs/acceptance-01/product/vertical-9x16.mp4\",\"-frames:v\",\"1\",\"-c:v\",\"png\",\"-f\",\"image2pipe\",\"-\"])
txt=subprocess.check_output([\"tesseract\",\"stdin\",\"stdout\",\"--psm\",\"11\",\"tsv\"],stderr=subprocess.DEVNULL,input=f).decode()
print([r for r in csv.DictReader(io.StringIO(txt),delimiter=\"\\t\") if r[\"text\"] in [\"RECREATION\",\"(SIMPLIFIED\",\"SIMPLIFIED\"]]); a=np.asarray(Image.open(io.BytesIO(f)).convert(\"L\"));print(\"pixel max at top border rows\",[(i,a[i,120:600].max().item()) for i in range(281,295)]); print(\"peak around x120\", [(x,a[288:350,x].max().item()) for x in range(113,126)])'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 418ms:
[{'level': '5', 'page_num': '1', 'block_num': '1', 'par_num': '1', 'line_num': '1', 'word_num': '1', 'left': '120', 'top': '291', 'width': '174', 'height': '42', 'conf': '84.449059', 'text': '(SIMPLIFIED'}, {'level': '5', 'page_num': '1', 'block_num': '1', 'par_num': '1', 'line_num': '1', 'word_num': '2', 'left': '316', 'top': '287', 'width': '151', 'height': '50', 'conf': '93.101608', 'text': 'RECREATION'}]
pixel max at top border rows [(281, 3), (282, 3), (283, 3), (284, 3), (285, 3), (286, 3), (287, 3), (288, 4), (289, 4), (290, 140), (291, 142), (292, 115), (293, 109), (294, 140)]
peak around x120 [(113, 3), (114, 4), (115, 4), (116, 4), (117, 3), (118, 4), (119, 3), (120, 139), (121, 141), (122, 153), (123, 153), (124, 152), (125, 153)]

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'from pathlib import Path
import subprocess,runpy,json
g=runpy.run_path(\"06-templates/motion/_tools/hg7.py\")
tpl=runpy.run_path(\"06-templates/video/product-v1/template.py\")
b=Path(\"assets/product-work/qc/planted/brand-planted/brand.json\"); pol=g[\"load_policy\"](b)
for f,t in [(\"assets/product-work/qc/planted/planted.mp4\",1),(\"07-outputs/acceptance-01/product/film-16x9.mp4\",62)]:
 frame=subprocess.check_output([\"ffmpeg\",\"-v\",\"error\",\"-ss\",str(t),\"-i\",f,\"-frames:v\",\"1\",\"-c:v\",\"png\",\"-f\",\"image2pipe\",\"-\"])
 words=subprocess.check_output([\"tesseract\",\"stdin\",\"stdout\",\"--psm\",\"11\"],input=frame,stderr=subprocess.DEVNULL).decode().strip().replace(\"\\n\",\" \")
 print(f,words,g[\"scan_text\"](words,pol))
for a in [False,True]:
 for c in [False,True]:
  flags=dict(name=\"Halcyon Ledger\",name_approved=a,price_approved=c); spec=dict(name=\"Halcyon Ledger\",price=\""'$49");print(a,c,tpl["name_text"](spec,flags),tpl["price_text"](spec,flags))
'"'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 401ms:
assets/product-work/qc/planted/planted.mp4 Halcyon Ledger  Only $49 a month ["text: shows the withheld product name (name_approved is false): 'Halcyon Ledger  Only $49 a month'", "text: shows a price (price_approved is false): 'Halcyon Ledger  Only $49 a month'"]
07-outputs/acceptance-01/product/film-16x9.mp4 —__  PILOT BUILD  A simplified recreation  of the real build.  Invented business, real captures. The name and  the price are not shown yet.  NAME PENDING  PRICE PENDING  68 / 88  (SIMPLIFIED RECREATION )  PILOT BUILD / INVENTED BUSINESS []
False False NAME PENDING PRICE PENDING
False True NAME PENDING $49
True False Halcyon Ledger PRICE PENDING
True True Halcyon Ledger $49

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import json,subprocess,pathlib,csv,io
for k,n,w,h in [(\"16x9\",\"film-16x9.mp4\",1920,1080),(\"9x16\",\"vertical-9x16.mp4\",1080,1920),(\"1x1\",\"film-1x1.mp4\",1080,1080)]:
 p=pathlib.Path(\"07-outputs/acceptance-01/product/v2\");scenes=json.loads((p/\"scenes.json\").read_text())[\"formats\"][k][\"timeline\"];s=next(x for x in scenes if x[\"kind\"]==\"approve\");f=subprocess.check_output([\"ffmpeg\",\"-v\",\"error\",\"-ss\",str(s[\"start\"]+2),\"-i\",str(p/n),\"-frames:v\",\"1\",\"-c:v\",\"png\",\"-f\",\"image2pipe\",\"-\"])
 t=subprocess.check_output([\"tesseract\",\"stdin\",\"stdout\",\"--psm\",\"11\",\"tsv\"],input=f,stderr=subprocess.DEVNULL).decode();a=[(r[\"text\"],int(r[\"left\"]),int(r[\"top\"]),int(r[\"left\"])+int(r[\"width\"]),int(r[\"top\"])+int(r[\"height\"])) for r in csv.DictReader(io.StringIO(t),delimiter=\"\\t\") if r[\"level\"]==\"5\" and r[\"text\"].lower().strip(\".,\") in [\"nothing\",\"goes\",\"out\",\"until\",\"a\",\"person\",\"approves\"]];print(k,a)
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 1269ms:
16x9 [('Nothing', 123, 254, 365, 341), ('goes', 384, 284, 502, 337), ('out', 523, 280, 617, 316), ('until', 634, 254, 772, 325), ('a', 125, 365, 153, 397), ('person', 163, 360, 334, 417), ('Approves.', 351, 356, 580, 421)]
9x16 [('Nothing', 128, 438, 314, 499), ('goes', 329, 458, 420, 499), ('out', 436, 455, 508, 483), ('until', 522, 438, 627, 483), ('a', 644, 458, 666, 483), ('person', 674, 455, 805, 499), ('approves.', 127, 512, 304, 565)]
1x1 [('Nothing', 93, 136, 285, 198), ('goes', 300, 156, 393, 198), ('out', 410, 153, 485, 182), ('until', 499, 136, 608, 182), ('a', 626, 156, 648, 182), ('person', 656, 153, 792, 198), ('approves.', 91, 213, 274, 266)]

codex
{
  "rows": [
    {
      "id": "E1",
      "status": "pass",
      "evidence": ["07-outputs/acceptance-01/product/film-16x9.mp4", "07-outputs/acceptance-01/product/vertical-9x16.mp4", "07-outputs/acceptance-01/product/film-1x1.mp4", "07-outputs/acceptance-01/product/scenes.json", "07-outputs/acceptance-01/product/v2/reviewer-note.md", "07-outputs/acceptance-01/product/v2/"],
      "reason": "The wide, vertical and square films ran 65, 25 and 25 seconds, met the codec and bitrate limits, and measured −14.01 LUFS with true peaks at or below −4.62 dBTP. Sampled captions stayed inside the safe zones, and the reviewer-note edit changed only the approval scene in each format, leaving all 2,730 unaffected frames identical to v1."
    },
    {
      "id": "E2",
      "status": "fail",
      "evidence": ["07-outputs/acceptance-01/product/fidelity.md", "07-outputs/acceptance-01/product/capture/receipts.json", "07-outputs/acceptance-01/product/jev.json", "07-outputs/acceptance-01/product/claims.md", "data/runs.jsonl", "08-audit/acceptance-01/decisions.jsonl"],
      "reason": "Jev matched all 24 rehearsal capture and film pairs across six product states, but its questions tested state identity only. The product run log contains no Jev or Sol verdict on revenue, ranking or result promises, and the human claims approval is still outstanding."
    },
    {
      "id": "E3",
      "status": "pass",
      "evidence": ["05-brand/brand.json", "06-templates/video/product-v1/template.py", "06-templates/motion/_tools/hg7.py", "assets/product-work/qc/planted/planted.mp4", "07-outputs/acceptance-01/product/film-16x9.mp4", "07-outputs/acceptance-01/product/claims.md"],
      "reason": "Testing all four flag combinations showed that each value renders only with its own approval, and the rehearsal film displayed NAME PENDING and PRICE PENDING. HG7 rejected both “Halcyon Ledger” and “$49” from the planted clip, and the film makes no canvas-made claim."
    },
    {
      "id": "E4",
      "status": "pass",
      "evidence": ["07-outputs/acceptance-01/product/film-16x9.mp4", "07-outputs/acceptance-01/product/manifest.json", "assets/generated/broll-01/clip.mp4", "assets/generated/broll-01/cost-probe.txt", "assets/generated/broll-01/job.json", "data/spend.jsonl", "assets/generated/broll-01/jev-frames.json", "02-stack/budget.json"],
      "reason": "The film opens with the graphite clip, and its manifest records the Seedance 2.0 job ID, prompt and 22.5 credits. The ledger’s 11:59:02Z cost quote preceded the 11:59:03.892544Z job, the weekly cap was 300 credits, and Jev’s highest person and UI probabilities across five frames were 0.03 and 0.06."
    },
    {
      "id": "F1",
      "status": "fail",
      "evidence": ["07-outputs/acceptance-01/stills/slide-01.png", "07-outputs/acceptance-01/stills/slide-06.png", "07-outputs/acceptance-01/stills/alt.json", "08-audit/acceptance-01/blind/calibration.json", "08-audit/acceptance-01/blind/still/"],
      "reason": "All six slides measure 1080×1350, and four judge families qualified for still-image review. The blind evidence contains zero carousel ballots or verdicts, so the required panel pass is missing."
    },
    {
      "id": "F2",
      "status": "pass",
      "evidence": ["07-outputs/acceptance-01/stills/cover-01.png", "07-outputs/acceptance-01/stills/cover-02.png", "07-outputs/acceptance-01/stills/cover-03.png", "07-outputs/acceptance-01/stills/readback/", "07-outputs/acceptance-01/stills/jev.json", "07-outputs/acceptance-01/stills/source/beat.json"],
      "reason": "All three 1080×1920 covers keep their titles inside the centred 1080×1350 crop, and I reproduced all six reduced images from the originals. Jev selected the exact title at both 180×320 and 160×200 for every cover and identified all three events, with event probabilities from 0.82 to 0.99."
    }
  ]
}
hook: Stop
hook: Stop Completed
tokens used
108,012
{
  "rows": [
    {
      "id": "E1",
      "status": "pass",
      "evidence": ["07-outputs/acceptance-01/product/film-16x9.mp4", "07-outputs/acceptance-01/product/vertical-9x16.mp4", "07-outputs/acceptance-01/product/film-1x1.mp4", "07-outputs/acceptance-01/product/scenes.json", "07-outputs/acceptance-01/product/v2/reviewer-note.md", "07-outputs/acceptance-01/product/v2/"],
      "reason": "The wide, vertical and square films ran 65, 25 and 25 seconds, met the codec and bitrate limits, and measured −14.01 LUFS with true peaks at or below −4.62 dBTP. Sampled captions stayed inside the safe zones, and the reviewer-note edit changed only the approval scene in each format, leaving all 2,730 unaffected frames identical to v1."
    },
    {
      "id": "E2",
      "status": "fail",
      "evidence": ["07-outputs/acceptance-01/product/fidelity.md", "07-outputs/acceptance-01/product/capture/receipts.json", "07-outputs/acceptance-01/product/jev.json", "07-outputs/acceptance-01/product/claims.md", "data/runs.jsonl", "08-audit/acceptance-01/decisions.jsonl"],
      "reason": "Jev matched all 24 rehearsal capture and film pairs across six product states, but its questions tested state identity only. The product run log contains no Jev or Sol verdict on revenue, ranking or result promises, and the human claims approval is still outstanding."
    },
    {
      "id": "E3",
      "status": "pass",
      "evidence": ["05-brand/brand.json", "06-templates/video/product-v1/template.py", "06-templates/motion/_tools/hg7.py", "assets/product-work/qc/planted/planted.mp4", "07-outputs/acceptance-01/product/film-16x9.mp4", "07-outputs/acceptance-01/product/claims.md"],
      "reason": "Testing all four flag combinations showed that each value renders only with its own approval, and the rehearsal film displayed NAME PENDING and PRICE PENDING. HG7 rejected both “Halcyon Ledger” and “$49” from the planted clip, and the film makes no canvas-made claim."
    },
    {
      "id": "E4",
      "status": "pass",
      "evidence": ["07-outputs/acceptance-01/product/film-16x9.mp4", "07-outputs/acceptance-01/product/manifest.json", "assets/generated/broll-01/clip.mp4", "assets/generated/broll-01/cost-probe.txt", "assets/generated/broll-01/job.json", "data/spend.jsonl", "assets/generated/broll-01/jev-frames.json", "02-stack/budget.json"],
      "reason": "The film opens with the graphite clip, and its manifest records the Seedance 2.0 job ID, prompt and 22.5 credits. The ledger’s 11:59:02Z cost quote preceded the 11:59:03.892544Z job, the weekly cap was 300 credits, and Jev’s highest person and UI probabilities across five frames were 0.03 and 0.06."
    },
    {
      "id": "F1",
      "status": "fail",
      "evidence": ["07-outputs/acceptance-01/stills/slide-01.png", "07-outputs/acceptance-01/stills/slide-06.png", "07-outputs/acceptance-01/stills/alt.json", "08-audit/acceptance-01/blind/calibration.json", "08-audit/acceptance-01/blind/still/"],
      "reason": "All six slides measure 1080×1350, and four judge families qualified for still-image review. The blind evidence contains zero carousel ballots or verdicts, so the required panel pass is missing."
    },
    {
      "id": "F2",
      "status": "pass",
      "evidence": ["07-outputs/acceptance-01/stills/cover-01.png", "07-outputs/acceptance-01/stills/cover-02.png", "07-outputs/acceptance-01/stills/cover-03.png", "07-outputs/acceptance-01/stills/readback/", "07-outputs/acceptance-01/stills/jev.json", "07-outputs/acceptance-01/stills/source/beat.json"],
      "reason": "All three 1080×1920 covers keep their titles inside the centred 1080×1350 crop, and I reproduced all six reduced images from the originals. Jev selected the exact title at both 180×320 and 160×200 for every cover and identified all three events, with event probabilities from 0.82 to 0.99."
    }
  ]
}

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
session id: 01a1f562-9f18-7741-a7b7-37cf6a4c1f80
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
- D6 (4 pts): Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I looked for anything private". Rules 1-9 pass.
  proof: `O/day01/v1/redactions.json`, `A/checks/D6.json`, `A/decisions.jsonl`; judge: CMD plus Jev plus HUMAN (the tick)
- D7 (3 pts): Twelve motion blocks exist in `06-templates/motion/`, each with `block.html`, `params.schema.json`, `reference.json` naming a real reference, and five-frame PNGs (0/25/50/75/100%). Each passes `npx hyperframes@0.9.70 check`. No linear tween on UI elements. Blocks read tokens from `05-brand/brand.json`; changing one token and re-rendering changes every block (rebrand test). Day 1 uses at least six blocks.
  proof: `06-templates/motion/*/`, `A/checks/D7.json`; judge: CMD plus PANEL (stills pack)
- D8 (3 pts): Review pack complete: all files in SPEC 3.4 P4. `review.html` runs offline and lets a reviewer replay 2 s either side of each cut, see IG and TikTok overlay crops, read the nine rules, and enter "restore the word at 00:12". A change request produces `v2` in 10 minutes or less (a one-caption change in 5 or less), v1 stays intact, and the v1 approval fails on v2. Unfamiliar-reviewer test: proof shot, rights line and both captions found in 90 s or less (timed record). A killed render replays to one canonical file.
  proof: `O/day01/v1/`, `O/day01/v2/`, `A/checks/D8.json`; judge: CMD plus HUMAN (timed test)
- HG6 (hard gate, 0 points, pass or fail pts): Jev frame check finds no generated face, voice or product screen in any shipped file. Any generated clip names its job ID, cost and prompt.
  proof: `A/checks/HG6.json`; judge: CMD plus Jev on frames
- HG7 (hard gate, 0 points, pass or fail pts): No product name or price renders while `name_approved` or `price_approved` is false in `05-brand/brand.json`. A planted test cut with a name must fail QC.
  proof: `A/checks/HG7.json`; judge: CMD (OCR plus transcript scan plus planted test)

Finish with ONE final message that contains only a JSON object, no prose before or after, shaped exactly:
{"rows":[{"id":"A1","status":"pass|fail|waiting","evidence":["path","path"],"reason":"..."}, ...]}
Include every row listed, once.

codex
I’ll read the rubric, spec, and underlying evidence for the five rows. I’ll leave the verifier’s files unopened and use read-only commands throughout.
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
/bin/zsh -lc 'cat ../BRIEF.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'cat 01-plan/SPEC.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
/bin/zsh -lc 'ls -a
ls -1 08-audit/acceptance-01/blind 08-audit/acceptance-01/openmausbot 08-audit/gate-tests 08-audit/judge-runs 08-audit/reviews
ls -1 07-outputs/acceptance-01' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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

08-audit/reviews:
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

exec
/bin/zsh -lc 'pwd
git rev-parse --show-toplevel
git config --get remote.origin.url
ls -a ..' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine
git@github.com:ZeroSum-Solutions/zs-agent-business.git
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
/bin/zsh -lc 'rg --files --hidden --no-ignore 07-outputs/acceptance-01/day01 07-outputs/acceptance-01/stills 07-outputs/acceptance-01/product | sort' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "rg -n -i 'rules|quiet.word|redact|sensitive|"'^####? P4|review'"\\.html|unfamiliar|2 fps|name_approved|generated face|motion block' 01-plan/SPEC.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
15:Three rules shape everything.
85:| Finding the original proof shot, rights line and both captions from the review page | 90 seconds or less for an unfamiliar reviewer |
114:- Every motion block starts from a named reference (zs-design, 60fps, or an approved Devin design) recorded in the block's `reference.json`.
119:- No revenue, ranking or result promise. No "guaranteed to appear in ChatGPT". No price on screen until a person approves it. No product name until ZAB-51 sets it (`name_approved` flag).
182:| **TypeSafe Jev** | Every yes/no or ranking: idea gates, hype and promise checks, rules 1-9, hook pairs, inbox routing, frame checks (caption in safe zone, secrets on screen, person in an AI clip, cover title legible), approval-evidence check. | Never generation, maths or dates. Gate on yes/no. Rank by pairs. |
219:**P3 `script` (daily 06:30; a full week on Monday).** Pick the event with evidence. Retrieve 5 hooks by embedding, rewrite. DeepSeek makes 50 variants. Jev gates (hype no, promise no, two-viewer yes), then ranks by pairs. Grok scroll check on the top 5. Sonnet then Opus draft in cut-sheet format with a phone shot list. Sol and Carbon critique in parallel and Opus merges. `engine script lint`. A card to `#agent-inbox` at 06:30. The speaker may change any word; recording is the approval. Lint: on-screen hook 7 words or fewer; spoken hook done in 2 s; 55 to 125 words for 20-45 s (90 s team recap, 5-15 s human moment); ending is `question` or `stakes`; no begging line; pillar set; evidence reference present; rules 2 to 7 pass; `## Shots` section with framing, location and capture settings; two possible endings when the real one is unknown.
228:7. Tighten: cut dead air above 0.35 s to 0.15 s margins. Cut points only in silence. Fillers only where both margins hold. `auto-editor` is not used (it cut quiet real words). **A quiet-word check** compares original and post-cut transcripts; every lost content word needs an editor decision. A seeded lost negation must be caught.
229:8. Place visuals (Opus): inserts, punch-ins 100% to 108% on jump cuts, motion blocks.
230:9. Sensitive scan: frames at 2 fps from every screen source, Jev image check plus regex on OCR for keys, tokens, emails, payment data, private messages. Output `redactions.json` and masks. A person must tick "I looked for anything private".
238:QC checks (`qc.json`): container (1080x1920, H.264, yuv420p, constant 30 fps, AAC 48 kHz, duration in pillar range, no watermark); cuts (every cut in silence, no dead air over 0.6 s, `blackdetect` and `freezedetect` empty, no two kept segments with text similarity over 0.8); captions (re-transcribe the render: word error rate 2% or less, offset median 80 ms or less and p95 200 ms or less, no zero-duration cue, last spoken sentence covered, at most two displayed lines, inside safe zone, font 56 px or more, contrast 4.5:1 or more); hook (7 words or fewer, on screen 0.5-1.5 s, first spoken word by 0.4 s, day label present); rhythm (a visual change every 4 s or less); audio (-14 +/- 1 LUFS, true peak -1 dBTP or lower); rules 2 to 8 by Jev and regex; sensitive (zero unmasked hits).
242:Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any timecode (a reviewer can replay 2 s either side of each cut), IG and TikTok overlay crops, all nine rules and open checks, and a "restore the word at 00:12" request box.
244:**P5 `product` (sales film).** Path A, no speaker: `npx hyperframes@0.9.70 capture <demo-url>` and `agent-browser` read the real product (ZAB-39 demo first). Opus recreates the UI as HTML with our tokens and labels it "simplified". Path B, speaker: about 5 minutes of messy phone footage through P4 steps 1-7; the speaker is the hook and cut-backs. Output a 45-75 s 16:9 film, a 15-30 s 9:16 cutdown, a 1:1 render, `scenes.json` (editable scene sources), `fidelity.md` (every shown behaviour mapped to a real capture, build SHA or version and an action receipt; Jev compares each pair; at least three product states), `claims.md` (a person ticks every claim; narration-to-shot map). A scene corrected from a reviewer note re-renders with unaffected scene frames identical to v1. A launch asset claimed as canvas-made carries the canvas project ID, export receipt and tool trace. Acceptance-01 cannot establish the January 14 canvas milestone. Name and price render only when `brand.json` has `name_approved` or `price_approved` true, set by a person in a commit that cites the decision. Generative b-roll holds no person and no UI.
324:Guards: one variable per experiment. Below 30 comparable posts, describe and propose, do not change rules. Organic comparisons do not prove causation, and the review says so. The Higgsfield Virality Predictor is not used (web-only, CLI failed the research test). Fable reads four reviews every second Monday and names one change to the machine.
346:| 1 | Review index | `O/review.html`, `O/manifest.json` | Offline page linking everything; every byte resolves by relative path or indexed asset ID and SHA-256 |
404:- **P0, by Sunday 2026-11-22 18:00 (Gate A, Day 1 can run):** doctor, data, ingest and normalise, transcribe, takes, EDL, `daily-v1` with six blocks (`hook-title`, `day-label`, `word-caption`, `lower-third`, `name-reveal`, `end-question`), QC core, review card, human approval read, hand-off, sensitive scan, scripts for Days 1-8, calendar seed, rules lint, gate negative tests, judge-lite, rehearsal, safe-zone check on a real phone.
405:- **P1, by 2026-11-30 (Gate B):** intel routines, inbox router and Grok Bot capture, story miner, idea judge and hook generator, mentor critique, remaining six motion blocks (`counter`, `checklist-reveal`, `quote-card`, `screen-frame-zoom`, `split-compare`, `timeline`), carousel and cover templates, measure imports, full panel and calibration, launchd jobs, first Monday review, platform-app status, all PIPELINE tables.
421:7. P13 verification and audit last; it also assembles `O/review.html`.
455:| 1 | Two days to Gate A is tight | Day 1 ships on the P0 subset with a hand-polished cut sheet. Motion blocks drop to three. The gates never drop. |
497:Twelve motion blocks live in `06-templates/motion/`, each with `block.html`, `params.schema.json`, `reference.json` and five-frame PNGs.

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
/bin/zsh -lc "rg --files 03-pipelines/cut 03-pipelines/qc 03-pipelines/stills 06-templates/motion 06-templates/review | rg -v '\\.png"'$'"' | sort" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/cut/PIPELINE.md
03-pipelines/cut/__init__.py
03-pipelines/cut/cli.py
03-pipelines/cut/common.py
03-pipelines/cut/ctc_worker.py
03-pipelines/cut/draw_worker.py
03-pipelines/cut/edl.py
03-pipelines/cut/ingest.py
03-pipelines/cut/jev.py
03-pipelines/cut/pack.py
03-pipelines/cut/plant_worker.py
03-pipelines/cut/rehearsal.py
03-pipelines/cut/rehearsal_script.py
03-pipelines/cut/render.py
03-pipelines/cut/review.py
03-pipelines/cut/run.py
03-pipelines/cut/seeded.py
03-pipelines/cut/sensitive.py
03-pipelines/cut/takes.py
03-pipelines/cut/tests/__init__.py
03-pipelines/cut/tests/test_core.py
03-pipelines/cut/tests/test_review_fixes.py
03-pipelines/cut/timing.py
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
06-templates/motion/_reports/check-all.txt
06-templates/motion/_reports/rebrand-test.json
06-templates/motion/_shared/base.css
06-templates/motion/_shared/base.js
06-templates/motion/_tests/conftest.py
06-templates/motion/_tests/test_copy_validate.py
06-templates/motion/_tests/test_gates_render.py
06-templates/motion/_tests/test_lint.py
06-templates/motion/_tools/hg7.py
06-templates/motion/_tools/make_rehearsal_still.py
06-templates/motion/_tools/mb
06-templates/motion/_tools/strip.py
06-templates/motion/checklist-reveal/block.html
06-templates/motion/checklist-reveal/params.schema.json
06-templates/motion/checklist-reveal/reference.json
06-templates/motion/counter/block.html
06-templates/motion/counter/params.schema.json
06-templates/motion/counter/reference.json
06-templates/motion/day-label/block.html
06-templates/motion/day-label/params.schema.json
06-templates/motion/day-label/reference.json
06-templates/motion/end-question/block.html
06-templates/motion/end-question/params.schema.json
06-templates/motion/end-question/reference.json
06-templates/motion/hook-title/block.html
06-templates/motion/hook-title/params.schema.json
06-templates/motion/hook-title/reference.json
06-templates/motion/lower-third/block.html
06-templates/motion/lower-third/params.schema.json
06-templates/motion/lower-third/reference.json
06-templates/motion/name-reveal/block.html
06-templates/motion/name-reveal/params.schema.json
06-templates/motion/name-reveal/reference.json
06-templates/motion/quote-card/block.html
06-templates/motion/quote-card/params.schema.json
06-templates/motion/quote-card/reference.json
06-templates/motion/screen-frame-zoom/block.html
06-templates/motion/screen-frame-zoom/params.schema.json
06-templates/motion/screen-frame-zoom/reference.json
06-templates/motion/split-compare/block.html
06-templates/motion/split-compare/params.schema.json
06-templates/motion/split-compare/reference.json
06-templates/motion/timeline/block.html
06-templates/motion/timeline/params.schema.json
06-templates/motion/timeline/reference.json
06-templates/motion/word-caption/block.html
06-templates/motion/word-caption/params.schema.json
06-templates/motion/word-caption/reference.json
06-templates/review/review.template.html

exec
/bin/zsh -lc "rg --files --no-ignore 08-audit/acceptance-01/blind/still data assets 08-audit/gate-tests/b2 | rg -v '__pycache__' | sort | head -260
ls -l 08-audit/acceptance-01/decisions.jsonl
cat 05-brand/brand.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
08-audit/gate-tests/b2/test_b2_digest_binding.py
assets/INDEX.json
assets/audio/LICENCES.md
assets/audio/product-bed-25s.m4a
assets/audio/product-bed-65s.m4a
assets/generated/broll-01/USE.md
assets/generated/broll-01/clip.mp4
assets/generated/broll-01/cost-probe.txt
assets/generated/broll-01/create.json
assets/generated/broll-01/create.raw.txt
assets/generated/broll-01/frames/frame-1.png
assets/generated/broll-01/frames/frame-2.png
assets/generated/broll-01/frames/frame-3.png
assets/generated/broll-01/frames/frame-4.png
assets/generated/broll-01/frames/frame-5.png
assets/generated/broll-01/intent.json
assets/generated/broll-01/jev-frames.json
assets/generated/broll-01/job.json
assets/generated/broll-01/manifest.json
assets/generated/broll-01/rights.json
assets/generated/broll-01/ticket-note.md
assets/generated/broll-01/weekly-cap.json
assets/generated/motion-stage/hook-title/compositions/block.html
assets/generated/motion-stage/hook-title/hyperframes.json
assets/generated/motion-stage/hook-title/index.html
assets/generated/motion-stage/hook-title/meta.json
assets/generated/p05-daily-v1/compositions/day-label.html
assets/generated/p05-daily-v1/compositions/end-question.html
assets/generated/p05-daily-v1/compositions/hook-title.html
assets/generated/p05-daily-v1/compositions/lower-third.html
assets/generated/p05-daily-v1/compositions/name-reveal.html
assets/generated/p05-daily-v1/compositions/word-caption.html
assets/generated/p05-daily-v1/footage/clip.mp4
assets/generated/p05-daily-v1/hyperframes.json
assets/generated/p05-daily-v1/index.html
assets/generated/p05-daily-v1/manifest.json
assets/generated/p05-daily-v1/meta.json
assets/generated/p05-motion-stage/checklist-reveal/compositions/block.html
assets/generated/p05-motion-stage/checklist-reveal/hyperframes.json
assets/generated/p05-motion-stage/checklist-reveal/index.html
assets/generated/p05-motion-stage/checklist-reveal/meta.json
assets/generated/p05-motion-stage/counter/compositions/block.html
assets/generated/p05-motion-stage/counter/hyperframes.json
assets/generated/p05-motion-stage/counter/index.html
assets/generated/p05-motion-stage/counter/meta.json
assets/generated/p05-motion-stage/day-label/compositions/block.html
assets/generated/p05-motion-stage/day-label/hyperframes.json
assets/generated/p05-motion-stage/day-label/index.html
assets/generated/p05-motion-stage/day-label/meta.json
assets/generated/p05-motion-stage/end-question/compositions/block.html
assets/generated/p05-motion-stage/end-question/hyperframes.json
assets/generated/p05-motion-stage/end-question/index.html
assets/generated/p05-motion-stage/end-question/meta.json
assets/generated/p05-motion-stage/hook-title/compositions/block.html
assets/generated/p05-motion-stage/hook-title/hyperframes.json
assets/generated/p05-motion-stage/hook-title/index.html
assets/generated/p05-motion-stage/hook-title/meta.json
assets/generated/p05-motion-stage/lower-third/compositions/block.html
assets/generated/p05-motion-stage/lower-third/hyperframes.json
assets/generated/p05-motion-stage/lower-third/index.html
assets/generated/p05-motion-stage/lower-third/meta.json
assets/generated/p05-motion-stage/name-reveal/compositions/block.html
assets/generated/p05-motion-stage/name-reveal/hyperframes.json
assets/generated/p05-motion-stage/name-reveal/index.html
assets/generated/p05-motion-stage/name-reveal/meta.json
assets/generated/p05-motion-stage/quote-card/compositions/block.html
assets/generated/p05-motion-stage/quote-card/hyperframes.json
assets/generated/p05-motion-stage/quote-card/index.html
assets/generated/p05-motion-stage/quote-card/meta.json
assets/generated/p05-motion-stage/screen-frame-zoom/compositions/block.html
assets/generated/p05-motion-stage/screen-frame-zoom/hyperframes.json
assets/generated/p05-motion-stage/screen-frame-zoom/index.html
assets/generated/p05-motion-stage/screen-frame-zoom/meta.json
assets/generated/p05-motion-stage/split-compare/compositions/block.html
assets/generated/p05-motion-stage/split-compare/hyperframes.json
assets/generated/p05-motion-stage/split-compare/index.html
assets/generated/p05-motion-stage/split-compare/meta.json
assets/generated/p05-motion-stage/timeline/compositions/block.html
assets/generated/p05-motion-stage/timeline/hyperframes.json
assets/generated/p05-motion-stage/timeline/index.html
assets/generated/p05-motion-stage/timeline/meta.json
assets/generated/p05-motion-stage/word-caption/compositions/block.html
assets/generated/p05-motion-stage/word-caption/hyperframes.json
assets/generated/p05-motion-stage/word-caption/index.html
assets/generated/p05-motion-stage/word-caption/meta.json
assets/generated/p05-safe-zone-proof.mp4
assets/generated/p05-safe-zone-proof/compositions/day-label.html
assets/generated/p05-safe-zone-proof/compositions/hook-title.html
assets/generated/p05-safe-zone-proof/compositions/word-caption.html
assets/generated/p05-safe-zone-proof/hyperframes.json
assets/generated/p05-safe-zone-proof/index.html
assets/generated/p05-safe-zone-proof/manifest.json
assets/generated/p05-safe-zone-proof/meta.json
assets/generated/p05-tmp-snap/contact-sheet.jpg
assets/generated/p05-tmp-snap/frame-00-at-0.8s.png
assets/generated/p05-tmp-snap/frame-01-at-1.1s.png
assets/generated/p05-tmp-snap/frame-02-at-1.3s.png
assets/generated/p05-tmp-snap/frame-03-at-1.5s.png
assets/product-capture/hyperframes/AGENTS.md
assets/product-capture/hyperframes/CLAUDE.md
assets/product-capture/hyperframes/assets/fonts/fedf4c9280b16369-s.p.woff2
assets/product-capture/hyperframes/assets/svgs/contact-sheet.jpg
assets/product-capture/hyperframes/assets/svgs/logo-203547df.svg
assets/product-capture/hyperframes/assets/svgs/logo-9d8c9a04.svg
assets/product-capture/hyperframes/assets/svgs/svg-09a4747d.svg
assets/product-capture/hyperframes/assets/svgs/svg-158ed321.svg
assets/product-capture/hyperframes/assets/svgs/svg-4d638827.svg
assets/product-capture/hyperframes/assets/svgs/svg-58099d9d.svg
assets/product-capture/hyperframes/assets/svgs/svg-5c1ce856.svg
assets/product-capture/hyperframes/assets/svgs/svg-76d98675.svg
assets/product-capture/hyperframes/assets/svgs/svg-791b3955.svg
assets/product-capture/hyperframes/assets/svgs/svg-82576c6e.svg
assets/product-capture/hyperframes/assets/svgs/svg-91cdd28b.svg
assets/product-capture/hyperframes/assets/svgs/svg-9303aefa.svg
assets/product-capture/hyperframes/assets/svgs/svg-a087ad5d.svg
assets/product-capture/hyperframes/assets/svgs/svg-b15b2e69.svg
assets/product-capture/hyperframes/assets/svgs/svg-cc7bcee7.svg
assets/product-capture/hyperframes/extracted/animations.json
assets/product-capture/hyperframes/extracted/asset-descriptions.md
assets/product-capture/hyperframes/extracted/design-styles.json
assets/product-capture/hyperframes/extracted/fonts-manifest.json
assets/product-capture/hyperframes/extracted/icons-manifest.json
assets/product-capture/hyperframes/extracted/page.html
assets/product-capture/hyperframes/extracted/response.json
assets/product-capture/hyperframes/extracted/tokens.json
assets/product-capture/hyperframes/extracted/visible-text.txt
assets/product-capture/hyperframes/meta.json
assets/product-capture/hyperframes/screenshots/contact-sheet.jpg
assets/product-capture/hyperframes/screenshots/full-page.png
assets/product-capture/hyperframes/screenshots/scroll-000.png
assets/product-capture/hyperframes/screenshots/scroll-100.png
assets/product-capture/mirror/_next/static/chunks/1411-401272bee179a233.js
assets/product-capture/mirror/_next/static/chunks/2920-ebd89f0600b45029.js
assets/product-capture/mirror/_next/static/chunks/3110-64b26f0267eb748c.js
assets/product-capture/mirror/_next/static/chunks/5673-1f623f8d93fee010.js
assets/product-capture/mirror/_next/static/chunks/5913-b9dcfafa800f9aa4.js
assets/product-capture/mirror/_next/static/chunks/7335-fae2eeef61424bbf.js
assets/product-capture/mirror/_next/static/chunks/7805-30210654c45bf5c5.js
assets/product-capture/mirror/_next/static/chunks/8159-1bcb06b33de488a0.js
assets/product-capture/mirror/_next/static/chunks/8250-a8978b615cce90b7.js
assets/product-capture/mirror/_next/static/chunks/8275-79532950479f1b9d.js
assets/product-capture/mirror/_next/static/chunks/8896-c787762f80909881.js
assets/product-capture/mirror/_next/static/chunks/9357-0e6ee0dbb3061860.js
assets/product-capture/mirror/_next/static/chunks/app/inbox/page-e8349766677d99ca.js
assets/product-capture/mirror/_next/static/chunks/app/layout-d4c7f0a847904141.js
assets/product-capture/mirror/_next/static/chunks/app/not-found-5ef384b72dd01407.js
assets/product-capture/mirror/_next/static/chunks/cb9d67de-7419a9969e3372d5.js
assets/product-capture/mirror/_next/static/chunks/main-app-db05d700b905a4e2.js
assets/product-capture/mirror/_next/static/chunks/polyfills-42372ed130431b0a.js
assets/product-capture/mirror/_next/static/chunks/webpack-606cea5e6d7d6615.js
assets/product-capture/mirror/_next/static/css/a91c3fa96335e3f1.css
assets/product-capture/mirror/_next/static/media/fedf4c9280b16369-s.p.woff2
assets/product-capture/mirror/index.html
assets/product-capture/mirror/rejected-refs.json
assets/product-work/audio/bed-25s.recipe
assets/product-work/audio/bed-65s.recipe
assets/product-work/proj/16x9/s04-draft-meas/hyperframes.json
assets/product-work/proj/16x9/s04-draft-meas/index.html
assets/product-work/proj/16x9/s04-draft-meas/meta.json
assets/product-work/proj/16x9/s05-approve-meas/hyperframes.json
assets/product-work/proj/16x9/s05-approve-meas/index.html
assets/product-work/proj/16x9/s05-approve-meas/meta.json
assets/product-work/proj/9x16/c02-draft-meas/hyperframes.json
assets/product-work/proj/9x16/c02-draft-meas/index.html
assets/product-work/proj/9x16/c02-draft-meas/meta.json
assets/product-work/proj/9x16/c04-agents-meas/hyperframes.json
assets/product-work/proj/9x16/c04-agents-meas/index.html
assets/product-work/proj/9x16/c04-agents-meas/meta.json
assets/product-work/qc/16x9/label-16x9-s01-hook.png
assets/product-work/qc/16x9/label-16x9-s02-inbox.png
assets/product-work/qc/16x9/label-16x9-s03-thread.png
assets/product-work/qc/16x9/label-16x9-s04-draft.png
assets/product-work/qc/16x9/label-16x9-s05-approve.png
assets/product-work/qc/16x9/label-16x9-s06-agents.png
assets/product-work/qc/16x9/label-16x9-s07-phone.png
assets/product-work/qc/16x9/label-16x9-s08-close.png
assets/product-work/qc/1x1/label-1x1-c01-hook.png
assets/product-work/qc/1x1/label-1x1-c02-draft.png
assets/product-work/qc/1x1/label-1x1-c03-approve.png
assets/product-work/qc/1x1/label-1x1-c04-agents.png
assets/product-work/qc/1x1/label-1x1-c05-close.png
assets/product-work/qc/9x16/label-9x16-c01-hook.png
assets/product-work/qc/9x16/label-9x16-c02-draft.png
assets/product-work/qc/9x16/label-9x16-c03-approve.png
assets/product-work/qc/9x16/label-9x16-c04-agents.png
assets/product-work/qc/9x16/label-9x16-c05-close.png
assets/product-work/qc/jev/regen/v1-16x9-s02-inbox-capture.png
assets/product-work/qc/jev/regen/v1-16x9-s02-inbox-film.png
assets/product-work/qc/jev/regen/v1-16x9-s02-inbox-film.raw.png
assets/product-work/qc/jev/regen/v1-16x9-s03-thread-capture.png
assets/product-work/qc/jev/regen/v1-16x9-s03-thread-film.png
assets/product-work/qc/jev/regen/v1-16x9-s03-thread-film.raw.png
assets/product-work/qc/jev/regen/v1-16x9-s04-draft-capture.png
assets/product-work/qc/jev/regen/v1-16x9-s04-draft-film.png
assets/product-work/qc/jev/regen/v1-16x9-s04-draft-film.raw.png
assets/product-work/qc/jev/regen/v1-16x9-s05-approve-capture.png
assets/product-work/qc/jev/regen/v1-16x9-s05-approve-film.png
assets/product-work/qc/jev/regen/v1-16x9-s05-approve-film.raw.png
assets/product-work/qc/jev/regen/v1-16x9-s06-agents-capture.png
assets/product-work/qc/jev/regen/v1-16x9-s06-agents-film.png
assets/product-work/qc/jev/regen/v1-16x9-s06-agents-film.raw.png
assets/product-work/qc/jev/regen/v1-16x9-s07-phone-capture.png
assets/product-work/qc/jev/regen/v1-16x9-s07-phone-film.png
assets/product-work/qc/jev/regen/v1-16x9-s07-phone-film.raw.png
assets/product-work/qc/jev/regen/v1-1x1-c02-draft-capture.png
assets/product-work/qc/jev/regen/v1-1x1-c02-draft-film.png
assets/product-work/qc/jev/regen/v1-1x1-c02-draft-film.raw.png
assets/product-work/qc/jev/regen/v1-1x1-c03-approve-capture.png
assets/product-work/qc/jev/regen/v1-1x1-c03-approve-film.png
assets/product-work/qc/jev/regen/v1-1x1-c03-approve-film.raw.png
assets/product-work/qc/jev/regen/v1-1x1-c04-agents-capture.png
assets/product-work/qc/jev/regen/v1-1x1-c04-agents-film.png
assets/product-work/qc/jev/regen/v1-1x1-c04-agents-film.raw.png
assets/product-work/qc/jev/regen/v1-9x16-c02-draft-capture.png
assets/product-work/qc/jev/regen/v1-9x16-c02-draft-film.png
assets/product-work/qc/jev/regen/v1-9x16-c02-draft-film.raw.png
assets/product-work/qc/jev/regen/v1-9x16-c03-approve-capture.png
assets/product-work/qc/jev/regen/v1-9x16-c03-approve-film.png
assets/product-work/qc/jev/regen/v1-9x16-c03-approve-film.raw.png
assets/product-work/qc/jev/regen/v1-9x16-c04-agents-capture.png
assets/product-work/qc/jev/regen/v1-9x16-c04-agents-film.png
assets/product-work/qc/jev/regen/v1-9x16-c04-agents-film.raw.png
assets/product-work/qc/jev/regen/v2-16x9-s02-inbox-capture.png
assets/product-work/qc/jev/regen/v2-16x9-s02-inbox-film.png
assets/product-work/qc/jev/regen/v2-16x9-s02-inbox-film.raw.png
assets/product-work/qc/jev/regen/v2-16x9-s03-thread-capture.png
assets/product-work/qc/jev/regen/v2-16x9-s03-thread-film.png
assets/product-work/qc/jev/regen/v2-16x9-s03-thread-film.raw.png
assets/product-work/qc/jev/regen/v2-16x9-s04-draft-capture.png
assets/product-work/qc/jev/regen/v2-16x9-s04-draft-film.png
assets/product-work/qc/jev/regen/v2-16x9-s04-draft-film.raw.png
assets/product-work/qc/jev/regen/v2-16x9-s05-approve-capture.png
assets/product-work/qc/jev/regen/v2-16x9-s05-approve-film.png
assets/product-work/qc/jev/regen/v2-16x9-s05-approve-film.raw.png
assets/product-work/qc/jev/regen/v2-16x9-s06-agents-capture.png
assets/product-work/qc/jev/regen/v2-16x9-s06-agents-film.png
assets/product-work/qc/jev/regen/v2-16x9-s06-agents-film.raw.png
assets/product-work/qc/jev/regen/v2-16x9-s07-phone-capture.png
assets/product-work/qc/jev/regen/v2-16x9-s07-phone-film.png
assets/product-work/qc/jev/regen/v2-16x9-s07-phone-film.raw.png
assets/product-work/qc/jev/regen/v2-1x1-c02-draft-capture.png
assets/product-work/qc/jev/regen/v2-1x1-c02-draft-film.png
assets/product-work/qc/jev/regen/v2-1x1-c02-draft-film.raw.png
assets/product-work/qc/jev/regen/v2-1x1-c03-approve-capture.png
assets/product-work/qc/jev/regen/v2-1x1-c03-approve-film.png
assets/product-work/qc/jev/regen/v2-1x1-c03-approve-film.raw.png
assets/product-work/qc/jev/regen/v2-1x1-c04-agents-capture.png
assets/product-work/qc/jev/regen/v2-1x1-c04-agents-film.png
assets/product-work/qc/jev/regen/v2-1x1-c04-agents-film.raw.png
assets/product-work/qc/jev/regen/v2-9x16-c02-draft-capture.png
assets/product-work/qc/jev/regen/v2-9x16-c02-draft-film.png
assets/product-work/qc/jev/regen/v2-9x16-c02-draft-film.raw.png
assets/product-work/qc/jev/regen/v2-9x16-c03-approve-capture.png
assets/product-work/qc/jev/regen/v2-9x16-c03-approve-film.png
assets/product-work/qc/jev/regen/v2-9x16-c03-approve-film.raw.png
assets/product-work/qc/jev/regen/v2-9x16-c04-agents-capture.png
assets/product-work/qc/jev/regen/v2-9x16-c04-agents-film.png
assets/product-work/qc/jev/regen/v2-9x16-c04-agents-film.raw.png
assets/product-work/qc/ocr-16x9/f0001.png
assets/product-work/qc/ocr-16x9/f0002.png
-rw-------@ 1 zero-suminc.  staff  25788 Nov 19 11:54 08-audit/acceptance-01/decisions.jsonl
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
    "exit_s": 0.35,
    "stagger_s": 0.08,
    "start_scale": 0.94,
    "enter_distance_px": 36,
    "max_tween_s": 1.4,
    "css_equivalent": { "ease_out": "cubic-bezier(0.23, 1, 0.32, 1)", "ease_in_out": "cubic-bezier(0.77, 0, 0.175, 1)" },
    "banned": ["linear on UI elements", "ease-in on entrances", "scale(0)", "bounce", "repeat:-1 breathing loops"]
  },
  "safe_zone_ref": "safe-zones.json",
  "credit_meta": "zs-agent-business marketing-engine 05-brand"
}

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
/bin/zsh -lc "ls -laR 08-audit/acceptance-01/blind/still
jq 'keys' 08-audit/acceptance-01/blind/calibration.json
rg --files 06-templates/motion/_tools 03-pipelines/qc 03-pipelines/cut | sort" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "cd 07-outputs/acceptance-01/day01
cat human-open.json approval-demo.json change-request-v2.json recovery-test.json seeded-tests.json
jq 'del(.frames) | .[:200]' v1/redactions.json 2>/dev/null || jq 'keys, del(.frames,.per_frame)' v1/redactions.json | head -150
jq 'keys' v1/qc.json v1/edl.json v1/inputs.json v1/judge.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
total 0
drwxr-xr-x@  2 zero-suminc.  staff   64 Nov 19 04:22 .
drwxr-xr-x@ 10 zero-suminc.  staff  320 Nov 19 04:24 ..
[
  "generated_at",
  "note",
  "probe_id",
  "types"
]
03-pipelines/cut/PIPELINE.md
03-pipelines/cut/__init__.py
03-pipelines/cut/cli.py
03-pipelines/cut/common.py
03-pipelines/cut/ctc_worker.py
03-pipelines/cut/draw_worker.py
03-pipelines/cut/edl.py
03-pipelines/cut/ingest.py
03-pipelines/cut/jev.py
03-pipelines/cut/pack.py
03-pipelines/cut/plant_worker.py
03-pipelines/cut/rehearsal.py
03-pipelines/cut/rehearsal_script.py
03-pipelines/cut/render.py
03-pipelines/cut/review.py
03-pipelines/cut/run.py
03-pipelines/cut/seeded.py
03-pipelines/cut/sensitive.py
03-pipelines/cut/takes.py
03-pipelines/cut/tests/__init__.py
03-pipelines/cut/tests/test_core.py
03-pipelines/cut/tests/test_review_fixes.py
03-pipelines/cut/timing.py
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
06-templates/motion/_tools/hg7.py
06-templates/motion/_tools/make_rehearsal_still.py
06-templates/motion/_tools/mb
06-templates/motion/_tools/strip.py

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
{
  "from_version": 1,
  "limit_s": 600,
  "note": "use L3-t3",
  "resolved": [],
  "schema": "change-request-v1",
  "to_version": 2,
  "v1_manifest_sha256": "f17f781739151e4663c58a7a2fd9a39f52d3f647b3bb797455b26baeaba44f11",
  "v1_unchanged": true,
  "v2_manifest_sha256": "96800a01dea291ab41be720f86d67d89657748770e3bb8b5f3b20e80c708329e",
  "wall_s": 124.7,
  "within_limit": true
}
{
  "after_kill": {
    "exit": -9,
    "final_exists": false,
    "killed_after_s": 16.5,
    "out_dir": [],
    "partials_left_behind": [
      "work/staging/.render.partial.hf-transaction-DHofzY"
    ]
  },
  "day": 1,
  "edl_replay": {
    "day": 1,
    "edl_sha256": "27d911e1259158b7eeea380f17af70de4ce998e09044b54e9bd4cd7cd41b7c04",
    "identical_edl": true,
    "model_calls": 0,
    "network": "none used: whisper, ffmpeg and file reads only",
    "schema": "replay-v1",
    "stored_edl_sha256": "27d911e1259158b7eeea380f17af70de4ce998e09044b54e9bd4cd7cd41b7c04",
    "version": 3
  },
  "ok": true,
  "replay": {
    "decodes": true,
    "duration_s": 22.566667,
    "exit": 0,
    "files_in_out_dir": [
      "final-9x16.mp4"
    ],
    "partials_left": [],
    "reference_duration_s": 22.566667,
    "same_bytes_as_pack_final": false,
    "seconds": 30.1,
    "sha256": "61d9cb0c66bec9f70032199d0cf3f8094a3a695c681da4c5d2c42eca63838424",
    "staging_dir_left": false
  },
  "schema": "recovery-test-v1",
  "version": 3
}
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
      ]
    },
    {
      "caught": true,
      "content_with_decision": {
        "built": true,
        "removed_words": [
          {
            "decision": "off-topic aside",
            "e": 1.8,
            "kind": "content",
            "s": 1.5,
            "w": "banana"
          }
        ]
      },
      "content_without_decision": {
        "built": false,
        "error": "L1-t1: the word 'banana' at source 1.50 s would be cut and it is not a filler. Give an editor decision: --decide L1-t1:banana:<why it can go>"
      },
      "filler_control": {
        "built": true,
        "removed_words": [
          {
            "e": 1.8,
            "kind": "filler",
            "s": 1.5,
            "w": "um"
          }
        ]
      },
      "id": "edl_negation",
      "method": "a synthetic take whose extra word sits between two kept words with pauses on both sides is run through the production build_edl",
      "negation": {
        "built": false,
        "error": "L1-t1: the speaker said 'not' at source 1.50 s and it is not in the script. A negation is never cut as a filler: film the line again or change the script."
      },
      "seconds": 0.0,
      "title": "a spoken negation outside the script must stop the cut; a filler must not"
    },
    {
      "caught": true,
      "clean_control_hits": 0,
      "evidence": [
        "seeded/planted-secret-frame.png",
        "seeded/planted-secret-masked.png"
      ],
      "first_pass_hits": [
        {
          "kind": "generic_key",
          "preview": "sk-p...[29 chars]",
          "source": "ocr",
          "t": 5.5
        },
        {
          "kind": "secret_assign",
          "preview": "APT_...[41 chars]",
          "source": "ocr",
          "t": 5.5
        },
        {
          "kind": "generic_key",
          "preview": "sk-p...[22 chars]",
          "source": "ocr",
          "t": 6.5
        },
        {
          "kind": "secret_assign",
          "preview": "OPEN...[46 chars]",
          "source": "ocr",
          "t": 6.5
        },
        {
          "kind": "generic_key",
          "preview": "sk-p...[22 chars]",
          "source": "ocr",
          "t": 7.0
        },
        {
          "kind": "secret_assign",
          "preview": "OPEN...[46 chars]",
          "source": "ocr",
          "t": 7.0
        },
        {
          "kind": "generic_key",
          "preview": "sk-p...[22 chars]",
          "source": "ocr",
          "t": 7.5
        },
        {
          "kind": "secret_assign",
          "preview": "OPEN...[46 chars]",
          "source": "ocr",
          "t": 7.5
        }
      ],
      "id": "secret",
      "jev": {
        "frames": 8,
        "highest_p": 0.98,
        "note": "8 frames, highest p(secret) 0.98",
        "ok": true
      },
      "mask_covers_planted_window": true,
      "masked_hits": 8,
      "masks": [
        {
          "box": [
            15,
            721,
            1080,
            807
          ],
          "kind": "generic_key",
          "t0": 4.96,
          "t1": 8.04
        }
      ],
      "method": "a fake key line (built at run time, not a credential) is drawn over the real footage at 5-8 s; production scan (OCR + patterns + Jev) -> mask plan -> drawbox -> rescan -> finish()",
      "planted_window_s": [
        5.0,
        8.0
      ],
      "rescan_dense_frames": 41,
      "second_pass_hits": 0,
      "seconds": 64.7,
      "title": "a secret on screen for 3 s must be found, masked, and gone on the rescan",
      "unmasked_hits": 0
    },
    {
      "caught": true,
      "id": "name",
      "method": "a made-up candidate name is put in a temporary brand.json with name_approved false (the real file is never touched); the HG7 text scan, the OCR frame gate and QC rule 6 are run on planted text and a planted frame, plus clean controls",
      "ocr_frames": {
        "control_findings": 0,
        "ocr": "tesseract",
        "planted_findings": 2,
        "planted_frames": 23
      },
      "planted_name": "Fieldwork Studio",
      "policy_names": [
        "Fieldwork Studio"
      ],
      "real_policy_names": [],
      "rules_name_control": true,
      "rules_name_with_planted_caption": false,
      "rules_name_with_planted_frame": false,
      "seconds": 51.1,
      "split_cues_hit": true,
      "squashed_hit": true,
      "text_control_hit": false,
      "text_hit": true,
      "title": "a withheld product name in a caption or on a frame must fail rule 6"
    }
  ]
}
[
  "dense_frames",
  "duration_s",
  "excerpts",
  "first_pass",
  "fps",
  "frames",
  "frames_expected",
  "hits",
  "human_tick",
  "human_tick_note",
  "human_tick_text",
  "jev_expected",
  "jev_frames",
  "jev_note",
  "jev_ok",
  "jev_p",
  "masked_hits",
  "masks",
  "ocr_frames",
  "pending_masks",
  "review",
  "schema",
  "unmasked_hits",
  "video",
  "video_sha256"
]
{
  "dense_frames": 0,
  "duration_s": 21.9,
  "excerpts": {
    "frames": 41,
    "hits_first_pass": 0,
    "jev_expected": 7,
    "jev_frames": 7,
    "jev_ok": true,
    "masks": [],
    "ocr_frames": 41,
    "residual_hits": 0,
    "scanned": "full size (1080x1920) before the reduction to 360x640",
    "video": "original-excerpts-360.mp4",
    "video_sha256": "2bd0ab3e5c7c748e9efa546980ba871067ba3be272769d135ebf1eb7c3e7caa9"
  },
  "first_pass": {
    "frames": 44,
    "hits": []
  },
  "fps": 2,
  "frames_expected": 43,
  "hits": [],
  "human_tick": null,
  "human_tick_note": "HUMAN: a person ticks this box on review.html (it exports a tick file) and replies on the Slack card. The scan cannot tick it.",
  "human_tick_text": "I looked for anything private",
  "jev_expected": 8,
  "jev_frames": 8,
  "jev_note": "8 frames, highest p(secret) 0.26",
  "jev_ok": true,
  "jev_p": {
    "0.0": 0.26,
    "12.0": 0.09,
    "15.0": 0.04,
    "18.0": 0.08,
    "21.0": 0.06,
    "3.0": 0.07,
    "6.0": 0.25,
    "9.0": 0.07
  },
  "masked_hits": 0,
  "masks": [],
  "ocr_frames": 44,
  "pending_masks": [],
  "review": [],
  "schema": "redactions-v1",
  "unmasked_hits": 0,
  "video": "final-9x16.mp4",
  "video_sha256": "fefd6e0192cfd918ea32f75528777de7e1714bf3d5d754a2bc54536b6441741c"
}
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
  "editor_model",
  "jev",
  "panel",
  "schema",
  "status"
]

exec
/bin/zsh -lc "rg --files --no-ignore data assets/generated 07-outputs | rg -i 'seed|brandgate|name-gate|planted|frame-scan|sensitive|redact|jev|hg[67]|rebrand' | rg -v '(/jev-frames/|/frames/|shots/|\\.png"'$)'"' | head -150
rg -n -i 'name.gate|unapproved.name|planted.name|planted.*price|seeded.name|generated.face' 03-pipelines/{product,qc,cut,stills} | cut -c1-260 | head -140" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
assets/generated/broll-01/jev-frames.json
07-outputs/acceptance-01/product/jev.json
07-outputs/acceptance-01/aeo/jev-answers.json
07-outputs/acceptance-01/aeo/claim-check-jev-requests.json
07-outputs/acceptance-01/aeo/jev-answers-round1.json
07-outputs/acceptance-01/day01/seeded-tests.json
07-outputs/acceptance-01/intel/planted-test.json
07-outputs/acceptance-01/email/jev-answers-round1.json
07-outputs/acceptance-01/email/jev-answers.json
07-outputs/acceptance-01/intel/inputs/seeds.json
07-outputs/acceptance-01/day01/v3/redactions.json
07-outputs/acceptance-01/email/claim-check-jev-requests.json
07-outputs/acceptance-01/stills/jev.json
07-outputs/acceptance-01/day01/v2/redactions.json
07-outputs/acceptance-01/day01/v1/redactions.json
03-pipelines/cut/seeded.py:203:def seeded_name(day, root: Path | None = None) -> dict:
03-pipelines/cut/seeded.py:227:    planted = _overlay(clip, png, sc / "planted-name.mp4", 4.0, 7.0)
03-pipelines/cut/seeded.py:255:            "planted_name": FAKE_NAME, **res, "caught": caught}
03-pipelines/cut/seeded.py:259:    fns = {"negation": seeded_negation, "edl_negation": seeded_edl, "secret": seeded_secret, "name": seeded_name}
03-pipelines/product/cli.py:114:    p = sub.add_parser("check", help="container, loudness, label, safe zones, v2 identity, planted-name and planted-price gate, fidelity, Jev")
03-pipelines/product/claims.py:69:          "- Name flag `name_approved`: false. Price flag `price_approved`: false. A planted name or price fails the gate (`engine product check` proves it on a planted clip).", ""]
03-pipelines/qc/checks.py:653:    out.append(chk("rules.other_business", "D6", "rule 4: Alex's other business never appears (name gate over text and frames; a person checks phone footage)",
03-pipelines/qc/checks.py:672:         "how": "name gate over text and frames; a person checks phone footage", "human": not rehearsal},
03-pipelines/qc/checks.py:675:        {"n": 6, "rule": "No product name until it is picked", "status": "fail" if name_hits else "pass", "how": "withheld-name gate over text and OCR'd frames", "hits": name_hits},
03-pipelines/product/tests/test_product.py:130:class PlantedNameAndPrice(unittest.TestCase):
03-pipelines/product/tests/test_product.py:131:    """A planted name or price fails the text gate while the approval flags are false."""
03-pipelines/product/tests/test_product.py:143:        self.assertIsNot(planted.get("price_approved"), True)
03-pipelines/product/tests/test_product.py:146:    def test_planted_name_and_price_fail_text_gate(self):
03-pipelines/product/checks.py:288:# ---- HG7 on the shipped frames, and the planted-name self-test ---------------------------------
03-pipelines/product/checks.py:345:    """A 2 s clip that draws a planted candidate name and a price, rendered by the same renderer."""
03-pipelines/product/checks.py:363:    """The gate must FAIL a planted name and a planted price while the approved flags are false, and pass a clean frame.
03-pipelines/product/checks.py:386:    out = [chk("planted.text-name", "E1", "planted name fails the text gate while name_approved is false", name_hit, "gate failed it" if name_hit else "gate passed it", "fail"),
03-pipelines/product/checks.py:387:           chk("planted.text-price", "E1", "planted price fails the text gate while price_approved is false", price_hit, "gate failed it" if price_hit else "gate passed it", "fail"),
03-pipelines/product/checks.py:388:           chk("planted.ocr-name", "E1", "planted name fails the OCR gate on rendered frames", ocr_name, f"{len(ocr_findings)} findings in {n} frames", "fail"),
03-pipelines/product/checks.py:389:           chk("planted.ocr-price", "E1", "planted price fails the OCR gate on rendered frames", ocr_price, f"{len(ocr_findings)} findings in {n} frames", "fail"),
03-pipelines/product/checks.py:390:           chk("planted.template-withholds", "E1", "template draws NAME PENDING and PRICE PENDING while the flags are false, and the value when true",
03-pipelines/cut/pack.py:60:            ai_disclosure="synthetic voice (macOS text-to-speech, voices Samantha and Daniel); no generated face or person",
03-pipelines/product/qc.py:3:E1 film: container, loudness, on-screen label, safe zones, v2 frame identity, planted name and price, HG7 on frames.
03-pipelines/product/PIPELINE.md:32:| 12 check | `product/qc.py`, `product/checks.py` | the shipped files | container, loudness, label, safe zone, HG7 on frames, v2 identity, planted name and price, fidelity, Jev, E4 job | engine | none |
03-pipelines/product/PIPELINE.md:38:  and PRICE PENDING. The text gate refuses a planted name or price before any render; the OCR gate reads shipped frames.

exec
/bin/zsh -lc "python3 -B -c 'import json;from pathlib import Path
p=Path(\"08-audit/acceptance-01/decisions.jsonl\")
for l in p.read_text().splitlines():
 x=json.loads(l);print(str(x)[:390] if any(t in str(x).lower() for t in [\"private\",\"timed\",\"unfamiliar\",\"90 second\",\"d6\",\"d8\"]) else list(x) if not x else str(x)[:170])'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{'carrier': 'decisions', 'digest': '764002462c85', 'files': {'07-outputs/acceptance-01/learning/dashboard.html': 'f59f04b392e57051aa083e77e03b982ce6a278824d2e8cebaee06f69cde61ce7', '07-outputs/acceptance-01/learning/monday.md': '9d48fc75793d89ce18990dec8ead9186a98781a06a2f6d617dee6b1bff0f874e'}, 'how': 'reply exactly `approve 764002462c85` in the card thread (#agent-inbox)', 'id': 'H2-mo
{'carrier': 'decisions', 'digest': '39b484d9dc76', 'files': {'07-outputs/acceptance-01/day01/v1/caption-ig.txt': 'cbbe2b8328a8d37495ba221bb6d85b20a58d4fa07e3f3e10737c9cf44c5c1f05', '07-outputs/acceptance-01/day01/v1/caption-tiktok.txt': '6cb6947c153fdffc0f59460aa6ff5fa7a0363c8898a14385633864ed18dc27f5', '07-outputs/acceptance-01/day01/v1/captions.vtt': 'adc1efda0a37bea6da7e6c24e7b2f85ecf
{'carrier': 'decisions', 'digest': 'c1323da73d86', 'files': {'07-outputs/acceptance-01/aeo/HUMAN-needed.json': 'cbbb952ecc79b4fc0aeede0112c3267ad2a393c1f74712c8e35b9a4b3fd7211a', '07-outputs/acceptance-01/aeo/claim-check.json': 'd8f8a4d07e9b3baa890f9cd39c88dcefc19ae97ce6010bbcbecf73b3b74ff524', '07-outputs/acceptance-01/aeo/evidence/snapshots/about.txt': '05f60660784d371668ab39aa3a645ddc
{'carrier': 'decisions', 'digest': 'dc4f17e24c8e', 'files': {'07-outputs/acceptance-01/day01/v1/final-9x16.mp4': 'fefd6e0192cfd918ea32f75528777de7e1714bf3d5d754a2bc54536b6441741c', '07-outputs/acceptance-01/product/film-16x9.mp4': '9726fbcb319c3cd7111dc5a87d09030d138d368311d2b730e28011af32de93c4'}, 'how': 'reply exactly `approve dc4f17e24c8e` in the card thread (#agent-inbox)', 'id': 'I3
{'carrier': 'decisions', 'digest': 'd083129496c9', 'files': {'07-outputs/acceptance-01/day01/v1/final-9x16.mp4': 'fefd6e0192cfd918ea32f75528777de7e1714bf3d5d754a2bc54536b6441741c', '07-outputs/acceptance-01/product/film-16x9.mp4': '9726fbcb319c3cd7111dc5a87d09030d138d368311d2b730e28011af32de93c4'}, 'how': 'reply exactly `approve d083129496c9` in the card thread (#agent-inbox)', 'id': 'I3
{'carrier': 'decisions', 'digest': '4e649e1f902d', 'files': {'07-outputs/acceptance-01/aeo/HUMAN-needed.json': 'cbbb952ecc79b4fc0aeede0112c3267ad2a393c1f74712c8e35b9a4b3fd7211a', '07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/claims.md': 'edc74345421a2b3da105798a7385ca152dec8dc5603a231a62ffb0e276405931', '07-outputs/acceptance-01/aeo/pages/crm-booking-inside
{'carrier': 'decisions', 'digest': '5190e44de453', 'files': {'08-audit/findings.jsonl': '46b1e332932a84f858da7776a7ab8c2324ede05b229ff466a8f8270417b4ad0a'}, 'how': 'reply
{'carrier': 'decisions', 'digest': '23e4b425af46', 'files': {'07-outputs/acceptance-01/email/HUMAN-needed.json': 'cf9809695e41d6219ea0a1ea280169379923e224a69ed0ebebfc26b77990f3db', '07-outputs/acceptance-01/email/claims.json': '39accdaf28373f954760f86bc8d14c7f50d0fc56ae8745a287b1766d4bdb9067', '07-outputs/acceptance-01/email/cold-a-2.eml': '38d680ae15c65f3f3f4b0f73f586ebdcee7ac4f49d4f11c
{'carrier': 'gate ledger (data/approvals.jsonl, Slack thread in #agent-inbox)', 'how': 'bin/engine gate register ... then `approve <12 hex>` in the card thread', 'id': 'B
{'carrier': 'gate ledger via qc/tick.py verify_tick', 'how': 'approval of final-9x16.mp4 bytes in the gate ledger (the same approval as B3)', 'id': 'D6-private-tick', 'kind': 'external', 'rubric': ['D6'], 'state': 'outstanding', 'what': "A person watches the whole final file with sound and approves the exact bytes: 'I looked for anything private'.", 'who': ['devin', 'alex', 'meagan']}
{'carrier': 'engine product tick (Slack thread in #agent-inbox)', 'how': 'bin/engine product tick request; reply `approve <digest>`; bin/engine product tick apply', 'id':
{'carrier': 'engine intel watchlist approve (Slack thread)', 'how': 'reply `approve <digest>` in the card thread; bin/engine intel watchlist approve', 'id': 'C1-watchlist
{'carrier': 'own', 'id': 'aeo:H1', 'kind': 'outstanding', 'rubric': [], 'source': '07-outputs/acceptance-01/aeo/HUMAN-needed.json', 'what': "Tick every claim in each page
{'carrier': 'own', 'id': 'aeo:H2', 'kind': 'outstanding', 'rubric': [], 'source': '07-outputs/acceptance-01/aeo/HUMAN-needed.json', 'what': 'Approve publishing the three 
{'carrier': 'own', 'id': 'aeo:H3', 'kind': 'outstanding', 'rubric': [], 'source': '07-outputs/acceptance-01/aeo/HUMAN-needed.json', 'what': 'Google AI Mode and Perplexity
{'carrier': 'own', 'id': 'email:H1', 'kind': 'outstanding', 'rubric': [], 'source': '07-outputs/acceptance-01/email/HUMAN-needed.json', 'what': 'Confirm the real relation
{'carrier': 'own', 'id': 'email:H2', 'kind': 'outstanding', 'rubric': [], 'source': '07-outputs/acceptance-01/email/HUMAN-needed.json', 'what': 'Read the exact text of ev
{'carrier': 'own', 'id': 'email:H3', 'kind': 'outstanding', 'rubric': [], 'source': '07-outputs/acceptance-01/email/HUMAN-needed.json', 'what': 'Cold mail only: clear ZAB
{'carrier': 'own', 'id': 'email:H4', 'kind': 'outstanding', 'rubric': [], 'source': '07-outputs/acceptance-01/email/HUMAN-needed.json', 'what': 'Cold mail only: supply th
{'carrier': 'own', 'id': 'email:H5', 'kind': 'outstanding', 'rubric': [], 'source': '07-outputs/acceptance-01/email/HUMAN-needed.json', 'what': 'Cold mail only: the sende
{'carrier': 'own', 'id': 'email:H6', 'kind': 'outstanding', 'rubric': [], 'source': '07-outputs/acceptance-01/email/HUMAN-needed.json', 'what': 'Put real recipient addresses in the private directory (ZS_EMAIL_DIRECTORY, outside this repo) and the commitment key in ZS Vault (ZS_EMAIL_COMMIT_KEY).', 'who': 'directory file, vault entry'}
{'carrier': 'own', 'id': 'product:H1', 'kind': 'outstanding', 'rubric': ['E2'], 'source': '07-outputs/acceptance-01/product/HUMAN-needed.json', 'what': 'Approve the claim
{'carrier': 'own', 'id': 'product:H2', 'kind': 'outstanding', 'rubric': ['E1'], 'source': '07-outputs/acceptance-01/product/HUMAN-needed.json', 'what': 'Replace the stand
{'carrier': 'own', 'id': 'product:H3', 'kind': 'outstanding', 'rubric': ['E1'], 'source': '07-outputs/acceptance-01/product/HUMAN-needed.json', 'what': 'Licence for the b
{'carrier': 'own', 'id': 'product:H4', 'kind': 'outstanding', 'rubric': ['E3'], 'source': '07-outputs/acceptance-01/product/HUMAN-needed.json', 'what': 'The real ZAB-39 d
{'carrier': 'own', 'id': 'product:H5', 'kind': 'outstanding', 'rubric': ['E1'], 'source': '07-outputs/acceptance-01/product/HUMAN-needed.json', 'what': 'The product name 
{'carrier': 'own', 'id': 'product:H6', 'kind': 'outstanding', 'rubric': ['E1'], 'source': '07-outputs/acceptance-01/product/HUMAN-needed.json', 'what': 'Large files: `fil
{'carrier': 'own', 'id': 'product:H1', 'kind': 'outstanding', 'rubric': ['E2'], 'source': '07-outputs/acceptance-01/product/v2/HUMAN-needed.json', 'what': 'Approve the cl
{'carrier': 'own', 'id': 'product:H2', 'kind': 'outstanding', 'rubric': ['E1'], 'source': '07-outputs/acceptance-01/product/v2/HUMAN-needed.json', 'what': 'Replace the st
{'carrier': 'own', 'id': 'product:H3', 'kind': 'outstanding', 'rubric': ['E1'], 'source': '07-outputs/acceptance-01/product/v2/HUMAN-needed.json', 'what': 'Licence for th
{'carrier': 'own', 'id': 'product:H4', 'kind': 'outstanding', 'rubric': ['E3'], 'source': '07-outputs/acceptance-01/product/v2/HUMAN-needed.json', 'what': 'The real ZAB-3
{'carrier': 'own', 'id': 'product:H5', 'kind': 'outstanding', 'rubric': ['E1'], 'source': '07-outputs/acceptance-01/product/v2/HUMAN-needed.json', 'what': 'The product na
{'carrier': 'own', 'id': 'product:H6', 'kind': 'outstanding', 'rubric': ['E1'], 'source': '07-outputs/acceptance-01/product/v2/HUMAN-needed.json', 'what': 'Large files: `
{'carrier': 'own', 'id': 'day01:D8.reviewer_90s', 'kind': 'outstanding', 'rubric': [], 'source': '07-outputs/acceptance-01/day01/human-open.json', 'what': 'A person who did not build the pack opens review.html and finds the proof shot, the rights line and the captions in 90 seconds or less; a second person times it.', 'who': 'a person'}
{'carrier': 'own', 'id': 'day01:D6.human_tick', 'kind': 'outstanding', 'rubric': [], 'source': '07-outputs/acceptance-01/day01/human-open.json', 'what': "A person watches the whole final file with sound and confirms nothing private or sensitive shows or is said (sensitive.human_tick). The tick counts only when the approval gate's ledger holds a person's approval of the exact final-9x16.m
{'carrier': 'own', 'id': 'day01:HG5.footage', 'kind': 'outstanding', 'rubric': [], 'source': '07-outputs/acceptance-01/day01/human-open.json', 'what': 'No team phone foot
{'carrier': 'own', 'id': 'day01:D3.safe_zone_phone', 'kind': 'outstanding', 'rubric': [], 'source': '07-outputs/acceptance-01/day01/human-open.json', 'what': 'Platform safe-zone bands are measured values (adopted_pending_phone_confirmation). A person checks a private Instagram and TikTok draft against them.', 'who': 'a person'}
{'carrier': 'own', 'id': 'day01:approval', 'kind': 'outstanding', 'rubric': [], 'source': '07-outputs/acceptance-01/day01/human-open.json', 'what': 'A person approves the
{'carrier': 'own', 'id': 'day01:D4.first_frame_look', 'kind': 'outstanding', 'rubric': [], 'source': '07-outputs/acceptance-01/day01/human-open.json', 'what': 'Jev judged
{'carrier': 'own', 'id': 'day01:D3.contrast_margin', 'kind': 'outstanding', 'rubric': [], 'source': '07-outputs/acceptance-01/day01/human-open.json', 'what': 'Violet capt
{'carrier': 'own', 'id': 'intel:C1-watchlist', 'kind': 'outstanding', 'rubric': ['C1'], 'source': '07-outputs/acceptance-01/intel/c1-waiting.json', 'what': 'reply `approv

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
/bin/zsh -lc 'cat 07-outputs/acceptance-01/day01/v1/review.html' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
<!doctype html>
<html lang="en" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="design-source" content="05-brand/brand.json tokens (canvas, card, accent #847dff, Inter, Cormorant Garamond, Roboto Mono) as used by 06-templates/video/daily-v1 and 06-templates/stills/cover-v1">
<title>Review pack</title>
<style>
@font-face{font-family:"Inter";font-style:normal;font-weight:100 900;font-display:swap;src:url(data:font/woff2;base64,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) format("woff2")}
@font-face{font-family:"Cormorant Garamond";font-style:normal;font-weight:300 700;font-display:swap;src:url(data:font/woff2;base64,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) format("woff2")}
@font-face{font-family:"Cormorant Garamond";font-style:italic;font-weight:300 700;font-display:swap;src:url(data:font/woff2;base64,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) format("woff2")}
:root{
  --canvas:#050505; --card:#0f0f0f; --edge:#191919; --rule:#282828; --muted:#555555; --support:#9b9b9b;
  --heading:#fafafa; --white:#ffffff; --accent:#847dff; --accent-2:#219ff8;
  --ok:#5fd39a; --bad:#ff6b6b; --warn:#f3c969;
  --sans:"Inter",ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif;
  --display:"Cormorant Garamond",Georgia,serif;
  --mono:ui-monospace,"SF Mono",Menlo,monospace;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:76px}
body{margin:0;background:var(--canvas);color:var(--white);font:500 15px/1.5 var(--sans);-webkit-font-smoothing:antialiased}
a{color:var(--accent)}
.wrap{max-width:1180px;margin:0 auto;padding:0 16px 80px}
header.top{padding:28px 0 8px}
.eyebrow{font:500 12px var(--mono);letter-spacing:.14em;text-transform:uppercase;color:var(--support)}
h1{font:300 clamp(34px,6vw,58px)/1 var(--display);color:var(--heading);margin:6px 0 4px;letter-spacing:-.01em}
h1 em{color:var(--accent);font-style:italic}
h2{font:700 13px var(--mono);letter-spacing:.14em;text-transform:uppercase;color:var(--support);margin:0 0 12px;display:flex;align-items:center;gap:10px}
h2 .n{color:var(--accent)}
.sub{color:var(--support);max-width:70ch}
.banner{margin:14px 0 0;padding:12px 16px;border:1px solid var(--warn);border-radius:10px;color:var(--warn);background:rgba(243,201,105,.06);font-weight:700}
nav.find{position:sticky;top:0;z-index:20;background:rgba(5,5,5,.92);backdrop-filter:blur(8px);border-bottom:1px solid var(--edge);margin:0 -16px;padding:10px 16px;display:flex;gap:8px;flex-wrap:wrap;align-items:center}
nav.find a{padding:8px 14px;border:1px solid var(--rule);border-radius:999px;color:var(--heading);text-decoration:none;font-weight:700;font-size:14px;background:var(--card);min-height:40px;display:inline-flex;align-items:center}
nav.find a:hover,nav.find a:focus-visible{border-color:var(--accent);outline:none;color:var(--white)}
nav.find a.primary{background:var(--accent);border-color:var(--accent);color:#050505}
nav.find .stamp{margin-left:auto;font:500 12px var(--mono);color:var(--support)}
section{margin-top:34px}
.card{background:var(--card);border:1px solid var(--edge);border-radius:14px;padding:18px}
.rights{border-color:var(--accent);background:linear-gradient(180deg,rgba(132,125,255,.10),rgba(132,125,255,.02))}
.rights dl{display:grid;grid-template-columns:max-content 1fr;gap:6px 18px;margin:0}
.rights dt{color:var(--support);font:500 12px var(--mono);letter-spacing:.1em;text-transform:uppercase;padding-top:3px}
.rights dd{margin:0;color:var(--heading)}
.rights .ai{color:var(--warn);font-weight:700}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:16px}
@media(max-width:820px){.grid2{grid-template-columns:1fr}.rights dl{grid-template-columns:1fr}.rights dt{padding-top:8px}}
.proof img{width:100%;max-width:360px;border-radius:12px;border:1px solid var(--rule);display:block;background:#000}
.proof .cap{color:var(--support);margin-top:10px}
.pill{display:inline-block;padding:2px 10px;border-radius:999px;font:700 12px var(--mono);letter-spacing:.06em}
.pill.ok{background:rgba(95,211,154,.14);color:var(--ok)} .pill.bad{background:rgba(255,107,107,.14);color:var(--bad)}
.pill.human{background:rgba(243,201,105,.14);color:var(--warn)} .pill.warn{background:rgba(243,201,105,.14);color:var(--warn)}
.pill.info{background:rgba(155,155,155,.14);color:var(--support)}
table{border-collapse:collapse;width:100%}
th{font:700 11px var(--mono);letter-spacing:.12em;text-transform:uppercase;color:var(--support);text-align:left;padding:8px 10px;border-bottom:1px solid var(--rule)}
td{padding:8px 10px;border-bottom:1px solid var(--edge);vertical-align:top;font-size:14px}
td.v{font-family:var(--mono);font-size:12.5px;color:var(--support);word-break:break-word}
.scroll{overflow-x:auto}
video{width:100%;border-radius:12px;background:#000;border:1px solid var(--rule);display:block}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:14px;align-items:start}
.pair figure{margin:0}.pair figcaption{font:700 12px var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--support);margin-bottom:8px}
.pair .clock{font-family:var(--mono);color:var(--white);margin-top:6px;font-size:13px}
.controls{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:14px 0}
button,.btn{font:700 14px var(--sans);color:var(--heading);background:var(--card);border:1px solid var(--rule);border-radius:10px;padding:9px 14px;cursor:pointer;min-height:40px}
button:hover,button:focus-visible{border-color:var(--accent);outline:none}
button.primary{background:var(--accent);border-color:var(--accent);color:#050505}
input[type=text],textarea{font:500 15px var(--sans);color:var(--white);background:#000;border:1px solid var(--rule);border-radius:10px;padding:9px 12px;width:100%}
input.tc{width:110px;font-family:var(--mono)}
textarea{min-height:76px;resize:vertical}
label{color:var(--support);font-size:13px}
.cuts button{padding:4px 10px;min-height:30px;font-size:13px}
.words{display:flex;flex-wrap:wrap;gap:4px 3px;line-height:1.9}
.words .p{padding:2px 8px;border-radius:8px;cursor:pointer;border:1px solid transparent;color:var(--heading)}
.words .p:hover{border-color:var(--accent)}
.words .p small{font:500 11px var(--mono);color:var(--support);margin-right:6px}
.words .p.on{background:rgba(132,125,255,.18);border-color:var(--accent)}
.phones{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
@media(max-width:820px){.phones{grid-template-columns:1fr 1fr}}
.phone{position:relative}
.phone .screen{position:relative;aspect-ratio:9/16;border-radius:14px;overflow:hidden;border:1px solid var(--rule);background:#000}
.phone video,.phone svg{position:absolute;inset:0;width:100%;height:100%;border:0;border-radius:0}
.phone h3{font:700 12px var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--support);margin:0 0 8px}
.legend{display:flex;gap:16px;flex-wrap:wrap;color:var(--support);font-size:13px;margin-top:10px}
.legend i{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:6px;vertical-align:-1px}
.cmd{font:500 13px var(--mono);background:#000;border:1px solid var(--rule);border-radius:10px;padding:12px;color:var(--heading);word-break:break-all;margin-top:10px}
.files{columns:2;column-gap:24px;font:500 13px var(--mono)} .files a{display:block;padding:2px 0}
@media(max-width:560px){.files{columns:1}}
.tick{display:flex;gap:12px;align-items:flex-start}
.tick input{width:22px;height:22px;margin-top:2px;accent-color:var(--accent)}
.muted{color:var(--support)}
.mono{font-family:var(--mono)}
.pairs-note{color:var(--support);font-size:13px;margin-top:6px}
:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
</style>
</head>
<body>
<div class="wrap">
<header class="top">
  <div class="eyebrow" id="eyebrow"></div>
  <h1 id="title"></h1>
  <p class="sub" id="lede"></p>
  <div class="banner" id="banner" hidden></div>
</header>

<nav class="find" aria-label="Find fast">
  <a class="primary" href="#rights">Rights line</a>
  <a href="#proof">Proof shot</a>
  <a href="#captions">Captions</a>
  <a href="#compare">Compare cuts</a>
  <a href="#overlay">IG and TikTok</a>
  <a href="#rules">Nine rules</a>
  <a href="#qc">QC</a>
  <a href="#request">Ask for a change</a>
  <span class="stamp" id="stamp"></span>
</nav>

<section id="rights">
  <h2><span class="n">1</span> Rights line</h2>
  <div class="card rights"><dl id="rightsDl"></dl></div>
</section>

<section id="proof">
  <h2><span class="n">2</span> Proof shot</h2>
  <div class="card grid2 proof">
    <div><img id="proofImg" src="proof-shot.png" alt="The proof shot: a frame where real engine output is on screen"></div>
    <div>
      <p id="proofText"></p>
      <p class="cap" id="proofWhy"></p>
      <div class="controls"><button id="proofGo">Play this moment</button><a class="btn" href="cover.png">Open cover.png</a></div>
    </div>
  </div>
</section>

<section id="captions">
  <h2><span class="n">3</span> Captions</h2>
  <div class="card">
    <p class="muted" style="margin-top:0">Click a phrase to jump the cut video to it. Words are in the script spelling. The file is <a href="captions.vtt">captions.vtt</a>.</p>
    <div class="words" id="words"></div>
    <div class="controls"><span class="muted" id="capStats"></span></div>
  </div>
</section>

<section id="compare">
  <h2><span class="n">4</span> Original and proposed cut</h2>
  <div class="card">
    <div class="pair">
      <figure><figcaption>Original footage <span class="mono" id="srcLabel"></span></figcaption>
        <video id="vOrig" src="original-excerpts-360.mp4" controls preload="metadata" playsinline muted></video>
        <div class="clock" id="clkOrig">source 00:00.0</div>
        <div class="muted" id="origNote" style="font-size:12px">Only a few seconds each side of every cut are kept, scanned and masked. The rest of the footage is not in this pack.</div></figure>
      <figure><figcaption>Proposed cut <span class="mono" id="cutLabel"></span></figcaption>
        <video id="vCut" src="proxy-480.mp4" controls preload="metadata" playsinline></video>
        <div class="clock" id="clkCut">cut 00:00.0</div></figure>
    </div>
    <div class="controls">
      <label for="tc">Go to cut time</label><input class="tc" id="tc" type="text" value="00:12" inputmode="decimal" aria-label="cut time, minutes:seconds">
      <button id="tcGo" class="primary">Show both</button>
      <button id="playBoth">Play both from here</button>
      <button id="pauseBoth">Pause</button>
    </div>
    <p class="pairs-note" id="mapNote">The original follows the cut: it shows the source second that the cut shows now.</p>
    <h3 class="muted mono" style="font-size:12px;letter-spacing:.1em;text-transform:uppercase;margin:20px 0 8px">Every cut: replay 2 s either side</h3>
    <div class="scroll"><table class="cuts"><thead><tr><th>#</th><th>cut at</th><th>source before to after</th><th>air before / after</th><th>in a pause</th><th></th></tr></thead><tbody id="cutRows"></tbody></table></div>
    <h3 class="muted mono" style="font-size:12px;letter-spacing:.1em;text-transform:uppercase;margin:20px 0 8px">Removed from the footage</h3>
    <div class="scroll"><table><thead><tr><th>source time</th><th>what</th><th>why</th><th></th></tr></thead><tbody id="rmRows"></tbody></table></div>
  </div>
</section>

<section id="overlay">
  <h2><span class="n">5</span> Instagram and TikTok overlay crops</h2>
  <div class="card">
    <p class="muted" style="margin-top:0">The cut video under each app's own chrome. Green is the area all three platforms leave clear; red is where the app draws over the picture. Captions must sit in green. The video follows the player above.</p>
    <div class="phones" id="phones"></div>
    <div class="legend"><span><i style="background:rgba(95,211,154,.5)"></i>clear for text</span><span><i style="background:rgba(255,107,107,.45)"></i>covered by the app</span><span><i style="border:2px solid var(--accent)"></i>caption band</span><span><i style="border:2px dashed var(--white)"></i>caption pixels measured</span></div>
    <p class="muted" id="zoneNote"></p>
  </div>
</section>

<section id="rules">
  <h2><span class="n">6</span> The nine rules</h2>
  <div class="card scroll"><table><thead><tr><th>#</th><th>Rule</th><th>Status</th><th>How it is checked</th></tr></thead><tbody id="ruleRows"></tbody></table></div>
</section>

<section id="privacy">
  <h2><span class="n">7</span> Privacy tick</h2>
  <div class="card">
    <p id="redText" class="muted" style="margin-top:0"></p>
    <label class="tick"><input type="checkbox" id="tickBox"><span><strong style="color:var(--heading)">I looked for anything private</strong><br><span class="muted">A person looks. The scan cannot. This box is only your reminder: the engine does not read it or any file you save here. The tick counts only when you reply on the Slack card and the approval gate records your reply for this exact video.</span></span></label>
    <div class="controls"><input type="text" id="tickName" placeholder="Your name" style="max-width:260px" aria-label="Your name"><button id="tickExport">Save a reminder note</button><span class="muted" id="tickMsg"></span></div>
  </div>
</section>

<section id="qc">
  <h2><span class="n">8</span> QC and open checks</h2>
  <div class="card scroll">
    <p id="qcLead" style="margin-top:0"></p>
    <table><thead><tr><th>Check</th><th>Result</th><th>Value</th><th>Limit</th></tr></thead><tbody id="qcRows"></tbody></table>
  </div>
  <div class="card" style="margin-top:14px"><strong style="color:var(--heading)">Open for a person</strong><ul id="open" style="margin:8px 0 0 18px"></ul></div>
</section>

<section id="request">
  <h2><span class="n">9</span> Ask for a change</h2>
  <div class="card">
    <label for="note">Say what to change, in plain words.</label>
    <textarea id="note">restore the word at 00:12</textarea>
    <div class="controls"><button class="primary" id="mkCmd">Make the command</button><button id="copyCmd">Copy</button><span class="muted" id="copyMsg"></span></div>
    <div class="cmd" id="cmd"></div>
    <p class="muted">The engine builds the next version beside this one. This version stays as it is. An approval of this version does not carry to the next: the approval binds to exact bytes, so the next version needs its own.</p>
  </div>
</section>

<section id="files">
  <h2><span class="n">10</span> Files in this pack</h2>
  <div class="card"><div class="files" id="fileList"></div><p class="mono muted" id="digest" style="margin-bottom:0"></p></div>
</section>
</div>
<script id="data" type="application/json">{"day": 1, "day2": "01", "version": 1, "title": "Day 1: nothing works yet", "lede": "21.9 seconds, cut from 215 seconds of footage. 6 cuts, all on the 30 fps grid. Start with the rights line, then the proof shot, then the captions.", "internal": true, "ai_generated": true, "rights": {"inputs": ["assets/raw/day-01/rehearsal-session.mp4", "assets/raw/day-01/script.json"], "source": "internal rehearsal: a terminal replay of real engine output, read by a synthetic voice (macOS text-to-speech)", "licence": "internal use only; the synthetic voice and the replay are ours, no third-party material, no person recorded", "scope": "not postable: internal rehearsal, review and QC proof only", "ai_disclosure": "synthetic voice (macOS text-to-speech, voices Samantha and Daniel); no generated face or person", "internal_rehearsal": true}, "proof": {"t": 13.11, "src_t": 148.44, "line": "Every line you see is real output from this machine."}, "cues": [{"w": "Nothing", "s": 0.237, "e": 0.586}, {"w": "works", "s": 0.587, "e": 0.866}, {"w": "yet.", "s": 0.867, "e": 1.411}, {"w": "We", "s": 1.412, "e": 1.586}, {"w": "start", "s": 1.587, "e": 1.946}, {"w": "anyway.", "s": 1.947, "e": 2.596}, {"w": "Three", "s": 2.597, "e": 2.886}, {"w": "friends.", "s": 2.887, "e": 3.586}, {"w": "One", "s": 3.587, "e": 3.886}, {"w": "company.", "s": 3.887, "e": 4.619}, {"w": "We", "s": 4.62, "e": 4.786}, {"w": "do", "s": 4.787, "e": 5.167}, {"w": "not", "s": 5.168, "e": 5.616}, {"w": "have", "s": 5.617, "e": 5.846}, {"w": "a", "s": 5.847, "e": 5.926}, {"w": "name", "s": 5.927, "e": 6.146}, {"w": "yet.", "s": 6.147, "e": 6.603}, {"w": "We", "s": 6.604, "e": 6.789}, {"w": "are", "s": 6.79, "e": 6.929}, {"w": "building", "s": 6.93, "e": 7.309}, {"w": "it", "s": 7.31, "e": 7.429}, {"w": "in", "s": 7.43, "e": 7.569}, {"w": "public,", "s": 7.57, "e": 8.231}, {"w": "one", "s": 8.232, "e": 8.529}, {"w": "short", "s": 8.53, "e": 8.789}, {"w": "video", "s": 8.79, "e": 9.229}, {"w": "every", "s": 9.23, "e": 9.469}, {"w": "day.", "s": 9.47, "e": 10.004}, {"w": "This", "s": 10.005, "e": 10.192}, {"w": "screen", "s": 10.193, "e": 10.532}, {"w": "is", "s": 10.533, "e": 10.672}, {"w": "our", "s": 10.673, "e": 10.832}, {"w": "engine", "s": 10.833, "e": 11.132}, {"w": "checking", "s": 11.133, "e": 11.572}, {"w": "itself.", "s": 11.573, "e": 12.212}, {"w": "Every", "s": 12.213, "e": 12.496}, {"w": "line", "s": 12.497, "e": 12.736}, {"w": "you", "s": 12.737, "e": 12.896}, {"w": "see", "s": 12.897, "e": 13.116}, {"w": "is", "s": 13.117, "e": 13.216}, {"w": "real", "s": 13.217, "e": 13.516}, {"w": "output", "s": 13.517, "e": 13.896}, {"w": "from", "s": 13.897, "e": 14.056}, {"w": "this", "s": 14.057, "e": 14.216}, {"w": "machine.", "s": 14.217, "e": 15.019}, {"w": "Today", "s": 15.02, "e": 15.349}, {"w": "the", "s": 15.35, "e": 15.479}, {"w": "plan", "s": 15.48, "e": 15.769}, {"w": "is", "s": 15.77, "e": 15.889}, {"w": "simple.", "s": 15.89, "e": 16.509}, {"w": "Run", "s": 16.51, "e": 16.789}, {"w": "every", "s": 16.79, "e": 17.049}, {"w": "check,", "s": 17.05, "e": 17.602}, {"w": "then", "s": 17.603, "e": 17.849}, {"w": "fix", "s": 17.85, "e": 18.109}, {"w": "whatever", "s": 18.11, "e": 18.489}, {"w": "breaks.", "s": 18.49, "e": 19.17}, {"w": "What", "s": 19.171, "e": 19.396}, {"w": "should", "s": 19.397, "e": 19.596}, {"w": "we", "s": 19.597, "e": 19.736}, {"w": "build", "s": 19.737, "e": 19.996}, {"w": "next?", "s": 19.997, "e": 20.407}], "phrases": [{"s": 0.237, "e": 1.411, "text": "Nothing works yet."}, {"s": 1.412, "e": 2.596, "text": "We start anyway."}, {"s": 2.597, "e": 3.586, "text": "Three friends."}, {"s": 3.587, "e": 4.619, "text": "One company."}, {"s": 4.62, "e": 5.846, "text": "We do not have"}, {"s": 5.847, "e": 6.603, "text": "a name yet."}, {"s": 6.604, "e": 7.429, "text": "We are building it"}, {"s": 7.43, "e": 8.789, "text": "in public, one short"}, {"s": 8.79, "e": 10.004, "text": "video every day."}, {"s": 10.005, "e": 10.832, "text": "This screen is our"}, {"s": 10.833, "e": 12.212, "text": "engine checking itself."}, {"s": 12.213, "e": 13.116, "text": "Every line you see"}, {"s": 13.117, "e": 14.056, "text": "is real output from"}, {"s": 14.057, "e": 15.019, "text": "this machine."}, {"s": 15.02, "e": 15.889, "text": "Today the plan is"}, {"s": 15.89, "e": 16.509, "text": "simple."}, {"s": 16.51, "e": 17.849, "text": "Run every check, then"}, {"s": 17.85, "e": 19.17, "text": "fix whatever breaks."}, {"s": 19.171, "e": 19.996, "text": "What should we build"}, {"s": 19.997, "e": 20.407, "text": "next?"}], "captionFacts": "Word error 0.00% (0 of 62 words); offset median 7 ms, p95 17 ms over 62 words.", "source": {"file": "rehearsal-session.mp4", "sha256": "605be905981253f228d36abfad5dc67d6db8f6a6ab5f8e8c38a83f7d78e3dbac", "duration_s": 215.15, "kind": "internal_rehearsal"}, "duration": 21.9, "segments": [{"src_in": 25.633333, "src_out": 28.1, "out_in": 0.0, "out_out": 2.466667}, {"src_in": 59.7, "src_out": 63.733333, "out_in": 2.466667, "out_out": 6.5}, {"src_in": 78.9, "src_out": 82.3, "out_in": 6.5, "out_out": 9.9}, {"src_in": 126.666667, "src_out": 128.866667, "out_in": 9.9, "out_out": 12.1}, {"src_in": 147.433333, "src_out": 150.233333, "out_in": 12.1, "out_out": 14.9}, {"src_in": 181.9, "src_out": 186.066667, "out_in": 14.9, "out_out": 19.066667}, {"src_in": 190.9, "src_out": 193.733333, "out_in": 19.066667, "out_out": 21.9}], "cuts": [{"out_t": 2.466667, "src_before": 28.1, "src_after": 59.7, "level_before_db": -66.7, "level_after_db": -67.3, "in_silence": true}, {"out_t": 6.5, "src_before": 63.733333, "src_after": 78.9, "level_before_db": -66.5, "level_after_db": -66.4, "in_silence": true}, {"out_t": 9.9, "src_before": 82.3, "src_after": 126.666667, "level_before_db": -66.9, "level_after_db": -67.1, "in_silence": true}, {"out_t": 12.1, "src_before": 128.866667, "src_after": 147.433333, "level_before_db": -67.1, "level_after_db": -67.4, "in_silence": true}, {"out_t": 14.9, "src_before": 150.233333, "src_after": 181.9, "level_before_db": -66.9, "level_after_db": -66.7, "in_silence": true}, {"out_t": 19.066667, "src_before": 186.066667, "src_after": 190.9, "level_before_db": -67.2, "level_after_db": -66.5, "in_silence": true}], "removed": [], "excerpts": {"schema": "excerpts-v1", "video": "original-excerpts-360.mp4", "video_sha256": "2bd0ab3e5c7c748e9efa546980ba871067ba3be272769d135ebf1eb7c3e7caa9", "seconds_each_side": 2.0, "source_sha256": "605be905981253f228d36abfad5dc67d6db8f6a6ab5f8e8c38a83f7d78e3dbac", "intervals": [{"src_s": 26.1, "src_e": 28.1, "x_s": 0.0}, {"src_s": 59.7, "src_e": 61.7, "x_s": 2.0}, {"src_s": 61.733333, "src_e": 63.733333, "x_s": 4.0}, {"src_s": 78.9, "src_e": 82.3, "x_s": 6.0}, {"src_s": 126.666667, "src_e": 128.866667, "x_s": 9.4}, {"src_s": 147.433333, "src_e": 150.233333, "x_s": 11.6}, {"src_s": 181.9, "src_e": 183.9, "x_s": 14.4}, {"src_s": 184.066667, "src_e": 186.066667, "x_s": 16.4}, {"src_s": 190.9, "src_e": 192.9, "x_s": 18.4}], "cuts": [{"n": 0, "before": {"src_s": 26.1, "src_e": 28.1, "x_s": 0.0}, "after": {"src_s": 59.7, "src_e": 61.7, "x_s": 2.0}}, {"n": 1, "before": {"src_s": 61.733333, "src_e": 63.733333, "x_s": 4.0}, "after": {"src_s": 78.9, "src_e": 80.9, "x_s": 6.0}}, {"n": 2, "before": {"src_s": 80.3, "src_e": 82.3, "x_s": 7.4}, "after": {"src_s": 126.666667, "src_e": 128.666667, "x_s": 9.4}}, {"n": 3, "before": {"src_s": 126.866667, "src_e": 128.866667, "x_s": 9.6}, "after": {"src_s": 147.433333, "src_e": 149.433333, "x_s": 11.6}}, {"n": 4, "before": {"src_s": 148.233333, "src_e": 150.233333, "x_s": 12.4}, "after": {"src_s": 181.9, "src_e": 183.9, "x_s": 14.4}}, {"n": 5, "before": {"src_s": 184.066667, "src_e": 186.066667, "x_s": 16.4}, "after": {"src_s": 190.9, "src_e": 192.9, "x_s": 18.4}}], "scan": {"scanned": "full size (1080x1920) before the reduction to 360x640", "frames": 41, "ocr_frames": 41, "hits_first_pass": 0, "masks": [], "residual_hits": 0, "jev_ok": true, "jev_frames": 7, "jev_expected": 7}}, "zones": {"tiktok": [{"y": [240, 840], "x": [120, 960]}, {"y": [840, 1260], "x": [120, 780]}], "reels": [{"y": [269, 1248], "x": [65, 1015]}], "shorts": [{"y": [288, 1248], "x": [48, 888]}], "caption_band": {"x": [120, 780], "y": [1000, 1248]}}, "caption_bbox": [121, 1040, 753, 1209], "zoneNote": "Zones are the measured platform bands (HyperFrames data) and are still adopted_pending_phone_confirmation: a person confirms them against a private IG and TikTok draft (05-brand/references/PHONE-CAPTURE-NEEDED.md).", "rules": [{"n": 1, "rule": "A person reviews and posts. Agents never publish.", "status": "pass", "how": "static scan of 25 pipeline modules for network clients and posting hosts; the pack ends at a handoff request"}, {"n": 2, "rule": "No revenue, ranking or result promises", "status": "pass", "how": "regex over spoken text, hook, question and 22 OCR'd frames", "hits": []}, {"n": 3, "rule": "No prices on screen until approved", "status": "pass", "how": "price patterns over text and OCR'd frames", "hits": []}, {"n": 4, "rule": "Alex's other business never appears", "status": "pass", "how": "name gate over text and frames; a person checks phone footage", "human": false}, {"n": 5, "rule": "No client or tester material without written permission", "status": "pass", "how": "rehearsal footage holds no person and no client; phone footage needs consent on the ticket", "human": false}, {"n": 6, "rule": "No product name until it is picked", "status": "pass", "how": "withheld-name gate over text and OCR'd frames", "hits": []}, {"n": 7, "rule": "No AI avatars and no AI-generated people", "status": "pass_internal_only", "how": "Jev image judgment of the first frame; the rehearsal voice is synthetic, so the pack is internal only and not postable"}, {"n": 8, "rule": "Blur or cut anything sensitive on screen", "status": "pass", "how": "44 frames at 2 fps: OCR plus patterns plus Jev image check; 0 unmasked hits"}, {"n": 9, "rule": "Nothing staged, nothing out of order", "status": "internal_rehearsal", "how": "a rehearsal is staged by design and is never postable; real footage needs the day log check by a person", "human": false}], "redText": "44 of 44 frames at 2 fps were read by OCR and pattern checks (plus 10 fps around every mask); 8 went to a Jev image check. 0 items were masked, 0 remain unmasked. The original excerpts were scanned the same way at full size before the reduction: 41 of 41 frames read, 0 residual hits. A scan can miss; a person must look.", "qc": {"passed": true, "required": 57, "required_passed": 57, "checks": [{"id": "container.size", "rubric": "D1", "name": "1080x1920, square pixels", "pass": true, "value": "1080x1920", "limit": "1080x1920", "level": "required"}, {"id": "container.codec", "rubric": "D1", "name": "H.264, yuv420p", "pass": true, "value": "h264 yuv420p", "limit": "h264 yuv420p", "level": "required"}, {"id": "container.profile", "rubric": "D1", "name": "H.264 High profile", "pass": true, "value": "High", "limit": "High", "level": "required"}, {"id": "container.fps", "rubric": "D1", "name": "constant 30 fps", "pass": true, "value": "r=30/1 avg=30/1", "limit": "30/1", "level": "required"}, {"id": "container.audio", "rubric": "D1", "name": "AAC 48 kHz", "pass": true, "value": "aac 48000 Hz 1 ch", "limit": "aac 48000", "level": "required"}, {"id": "container.duration", "rubric": "D1", "name": "duration in pillar range", "pass": true, "value": 21.9, "limit": "20-45 s", "level": "required"}, {"id": "container.bitrate", "rubric": "D1", "name": "video 8-12 Mbps (SPEC step 12)", "pass": true, "value": 9041099, "limit": "8-12 Mbps", "level": "required"}, {"id": "container.proxy", "rubric": "D1", "name": "proxy 4 MB or less, 480 wide", "pass": true, "value": "1680538 bytes, 480x854", "limit": "4000000 bytes", "level": "required"}, {"id": "container.watermark", "rubric": "D1", "name": "no watermark: no foreign encoder tag, no watermark text in the four corners", "pass": true, "value": "12 corner reads clean", "limit": "none", "level": "required"}, {"id": "cuts.silence", "rubric": "D2", "name": "every cut sits in silence (source below -48 dB on both sides)", "pass": true, "value": "6/6 in silence", "limit": "all", "level": "required"}, {"id": "cuts.word", "rubric": "D2", "name": "no cut inside a spoken word (re-transcribed words)", "pass": true, "value": "0 cuts inside a word", "limit": "0", "level": "required"}, {"id": "cuts.dead_air", "rubric": "D2", "name": "no dead air of 0.6 s or more (-50 dB) between the start and the last word", "pass": true, "value": "longest 0.05 s", "limit": "< 0.6 s", "level": "required"}, {"id": "cuts.end_hold", "rubric": "D2", "name": "end card hold after the last word", "pass": true, "value": 1.49, "limit": "<= 2.0 s", "level": "required"}, {"id": "cuts.black", "rubric": "D2", "name": "blackdetect empty", "pass": true, "value": "0 black runs", "limit": "0", "level": "required"}, {"id": "cuts.freeze", "rubric": "D2", "name": "freezedetect empty (no frame held 0.6 s or more)", "pass": true, "value": "0 freezes", "limit": "0", "level": "required"}, {"id": "rhythm.visual", "rubric": "D2", "name": "a visible change at least every 4 s", "pass": true, "value": "longest still stretch 2.33 s over 62 changes", "limit": "<= 4.0 s", "level": "required"}, {"id": "cuts.repeat", "rubric": "D2", "name": "no repeated take (kept segments differ, one take per line)", "pass": true, "value": "max segment text similarity 0.42; lines with more than one take: none", "limit": "<= 0.80, one take per line", "level": "required"}, {"id": "captions.wer", "rubric": "D3", "name": "word error rate against an independent re-transcription of the final audio", "pass": true, "value": "0.00% (0 of 62 words)", "limit": "<= 2%", "level": "required"}, {"id": "captions.offset", "rubric": "D3", "name": "caption offset against re-timed words (median, p95)", "pass": true, "value": "median 7 ms, p95 17 ms over 62 words", "limit": "median <= 80 ms, p95 <= 200 ms", "level": "required"}, {"id": "captions.onset", "rubric": "D3", "name": "independent onset check: cue start against the first voiced frame after a pause", "pass": true, "value": "median 4 ms, p95 10 ms over 13 onsets", "limit": "median <= 80 ms, p95 <= 200 ms", "level": "required"}, {"id": "captions.cues", "rubric": "D3", "name": "every cue has positive duration and increasing time", "pass": true, "value": "62 cues, 0 zero-length, 0 out of order", "limit": "0", "level": "required"}, {"id": "captions.last_sentence", "rubric": "D3", "name": "last spoken sentence is captioned", "pass": true, "value": "what should we build next", "limit": "what should we build next", "level": "required"}, {"id": "captions.vtt", "rubric": "D3", "name": "captions.vtt matches the shipped cues (text and times)", "pass": true, "value": "20 blocks, 0 differ", "limit": "same as the cues", "level": "required"}, {"id": "captions.schedule", "rubric": "D3", "name": "the render's caption chunks hold exactly the cue words, in order", "pass": true, "value": "20 chunks, 62 words", "limit": "62 words", "level": "required"}, {"id": "captions.no_overlap", "rubric": "D3", "name": "no two caption chunks on screen at once (a chunk arrives after the last one has gone)", "pass": true, "value": "0 overlaps; latest arrival 200 ms after its first word", "limit": "0 overlaps", "level": "required"}, {"id": "captions.late", "rubric": "D3", "name": "a chunk is never later than 0.25 s behind its first word", "pass": true, "value": "200 ms", "limit": "<= 250 ms", "level": "warn"}, {"id": "captions.safe_zone", "rubric": "D3", "name": "a caption box inside the caption band in every sampled frame", "pass": true, "value": "20/20 frames inside x[120, 780] y[1000, 1248]; 0 with no caption", "limit": "all", "level": "required"}, {"id": "captions.lines", "rubric": "D3", "name": "at most two displayed lines", "pass": true, "value": "max 2 rows", "limit": "<= 2", "level": "required"}, {"id": "captions.contrast", "rubric": "D3", "name": "caption text (white and brand violet, each at its own luminance) against the 95th-percentile background", "pass": true, "value": "worst 4.72:1 at t=20.402", "limit": ">= 4.5:1", "level": "required"}, {"id": "captions.no_overlap_frames", "rubric": "D3", "name": "frames taken as each chunk arrives show one chunk (rows and text size)", "pass": true, "value": "19/19 clean (median text 9723 px)", "limit": "all", "level": "required"}, {"id": "captions.font", "rubric": "D3", "name": "caption font 56 px or more at 1080 wide", "pass": true, "value": "brand 64 px, tallest one-line text 62 px", "limit": ">= 56 px", "level": "required"}, {"id": "captions.ocr", "rubric": "D3", "name": "the words on screen mid-chunk are the words of the chunk, and no other chunk's text (OCR of the frames)", "pass": true, "value": "20/20 chunks read back at 70% or better; 0 with stray text", "limit": ">= 85% of chunks, 0 with stray text", "level": "required"}, {"id": "hook.words", "rubric": "D4", "name": "on-screen hook of 7 words or fewer", "pass": true, "value": 6, "limit": "<= 7", "level": "required"}, {"id": "hook.visible", "rubric": "D4", "name": "hook on screen at 0.5 s and still at 1.5 s (OCR of the frames)", "pass": true, "value": {"0.55": 1.0, "1.0": 1.0, "1.5": 1.0}, "limit": "match >= 0.70", "level": "required"}, {"id": "hook.first_word", "rubric": "D4", "name": "first spoken word by 0.4 s", "pass": true, "value": 0.235, "limit": "<= 0.4 s", "level": "required"}, {"id": "hook.day_label", "rubric": "D4", "name": "day label reads exactly DAY 01 (OCR, digits only)", "pass": true, "value": "DAY 01", "limit": "DAY 01", "level": "required"}, {"id": "hook.first_frame_content", "rubric": "D4", "name": "first frame is not blank (pixel spread)", "pass": true, "value": 10.8, "limit": ">= 8", "level": "required"}, {"id": "hook.first_frame", "rubric": "D4", "name": "first frame shows a face or a real object (Jev image judgment)", "pass": true, "value": "p=0.81", "limit": ">= 0.5", "level": "required"}, {"id": "ending.question", "rubric": "D4", "name": "the video ends on a real question (OCR of the last frame)", "pass": true, "value": "What should we build next?", "limit": "What should we build next?", "level": "required"}, {"id": "ending.no_begging", "rubric": "D4", "name": "no follow, subscribe or like request in the speech, the hook, the question or the last frame", "pass": true, "value": "clean", "limit": "none", "level": "required"}, {"id": "audio.loudness", "rubric": "D5", "name": "integrated loudness -14 LUFS +/- 1", "pass": true, "value": "-14.0 LUFS", "limit": "-14 +/- 1", "level": "required"}, {"id": "audio.true_peak", "rubric": "D5", "name": "true peak -1 dBTP or lower", "pass": true, "value": "-1.4 dBTP", "limit": "<= -1.0", "level": "required"}, {"id": "audio.lra", "rubric": "D5", "name": "loudness range reported", "pass": true, "value": 1.2, "limit": "reported", "level": "info"}, {"id": "truth.negation", "rubric": "D6", "name": "no negation lost from the speech (quiet-word check)", "pass": true, "value": "0 lost", "limit": "0", "level": "required"}, {"id": "truth.quiet_words", "rubric": "D6", "name": "every caption word is audible; every lost content word has an editor decision", "pass": true, "value": "0 lost, 0 misheard by the transcript only", "limit": "0 unresolved", "level": "required"}, {"id": "truth.removed_words", "rubric": "D6", "name": "every spoken word that is not on screen is recorded; none is a negation or an undecided content word", "pass": true, "value": "62 spoken words examined, 0 problems", "limit": "0", "level": "required"}, {"id": "rules.publish_scan", "rubric": "D6", "name": "rule 1: no module in cut/ or qc/ imports a network client or names a posting host", "pass": true, "value": "25 files scanned, 0 hits", "limit": "0", "level": "required"}, {"id": "rules.promise", "rubric": "D6", "name": "rule 2: no promise or banned phrase", "pass": true, "value": "0 hits", "limit": "0", "level": "required"}, {"id": "rules.price", "rubric": "D6", "name": "rule 3: no price shown", "pass": true, "value": "0 hits", "limit": "0", "level": "required"}, {"id": "rules.name", "rubric": "D6", "name": "rule 6: no withheld product name", "pass": true, "value": "0 hits", "limit": "0", "level": "required"}, {"id": "rules.other_business", "rubric": "D6", "name": "rule 4: Alex's other business never appears (name gate over text and frames; a person checks phone footage)", "pass": true, "value": "rehearsal: no person, no such name in text or frames", "limit": "no such name", "level": "required"}, {"id": "rules.consent", "rubric": "D6", "name": "rule 5: no client or tester material without written permission", "pass": true, "value": "rehearsal footage holds no person", "limit": "written permission on the ticket", "level": "required"}, {"id": "rules.staged", "rubric": "D6", "name": "rule 9: nothing staged, nothing out of order", "pass": true, "value": "a rehearsal is staged by design and is marked not postable; 0/7 script lines carry an evidence_ref", "limit": "not postable", "level": "required"}, {"id": "rules.ai_person", "rubric": "D6", "name": "rule 7: no AI avatar or AI-generated person on screen (Jev image judgment)", "pass": true, "value": "p=0.11", "limit": "< 0.5", "level": "required"}, {"id": "sensitive.hits", "rubric": "D6", "name": "sensitive scan: zero unmasked hits", "pass": true, "value": "0 unmasked, 0 masked over 44 frames (44 OCR'd, 8 Jev-checked)", "limit": "0", "level": "required"}, {"id": "sensitive.file", "rubric": "D6", "name": "the scan read this exact file (SHA-256)", "pass": true, "value": "fefd6e0192cf", "limit": "fefd6e0192cf", "level": "required"}, {"id": "sensitive.coverage", "rubric": "D6", "name": "every sampled frame was read by OCR (a failed read is a gap, not a pass)", "pass": true, "value": "44 of 44 frames OCR'd; at least 41 needed", "limit": "all frames", "level": "required"}, {"id": "sensitive.jev", "rubric": "D6", "name": "Jev image check ran on every frame it was asked to", "pass": true, "value": "8 of 8 frames; 8 frames, highest p(secret) 0.26", "limit": "ran on all", "level": "required"}, {"id": "sensitive.excerpts", "rubric": "D6", "name": "the original-footage excerpts in the pack were scanned (full size, OCR and Jev) with no residual hit", "pass": true, "value": "0 residual hits over 41 frames (41 OCR'd, 7 Jev)", "limit": "0 residual, full coverage", "level": "required"}, {"id": "sensitive.human_tick", "rubric": "D6", "name": "person ticked 'I looked for anything private' (verified through the gate ledger)", "pass": false, "value": "pending: no ledger given", "limit": "approval in the gate ledger for this exact video", "level": "human"}]}, "open": ["person ticked 'I looked for anything private' (verified through the gate ledger): HUMAN: a person replies on the Slack card; a file cannot tick it", "Footage: a person films 3 minutes or more on a phone, then `bin/engine cut swap-footage <clip.mp4> --day 01 --script script.json` (this pack is a rehearsal and is not postable).", "Reviewer test: a person finds the proof shot, rights line and captions on this page in 90 seconds or less (HUMAN, timed by a person)."], "final_sha256": "fefd6e0192cfd918ea32f75528777de7e1714bf3d5d754a2bc54536b6441741c", "files": ["final-9x16.mp4", "proxy-480.mp4", "original-excerpts-360.mp4", "excerpts.json", "caption-schedule.json", "cover.png", "proof-shot.png", "captions.vtt", "caption-ig.txt", "caption-tiktok.txt", "cut-sheet.md", "post-checklist.md", "edl.json", "qc.json", "judge.json", "redactions.json", "rights.json", "inputs.json", "manifest.json"]}</script>
<script>
(function(){
"use strict";
var D=JSON.parse(document.getElementById("data").textContent);
var $=function(id){return document.getElementById(id)};
function mmss(t,d){t=Math.max(0,t);var m=Math.floor(t/60),s=t-m*60;return (m<10?"0":"")+m+":"+(s<10?"0":"")+s.toFixed(d==null?1:d)}
function parseTc(s){s=String(s).trim();var m=s.match(/^(\d+):(\d+(?:\.\d+)?)$/);if(m)return +m[1]*60+ +m[2];var n=parseFloat(s);return isNaN(n)?0:n}
function el(tag,attrs,html){var e=document.createElement(tag);for(var k in (attrs||{})){e.setAttribute(k,attrs[k])}if(html!=null)e.innerHTML=html;return e}
function esc(s){return String(s==null?"":s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}

// header
$("eyebrow").textContent="Day "+D.day2+" - version "+D.version+" - review pack";
document.title="Review day "+D.day2+" v"+D.version;
$("title").innerHTML=esc(D.title);
$("lede").textContent=D.lede;
if(D.internal){$("banner").hidden=false;$("banner").textContent="Internal rehearsal. Do not post this file. It proves the pipeline; a person films the real day and swaps it in."}
$("stamp").textContent="QC "+(D.qc.passed?"all required green":"NOT green")+" - "+D.qc.required_passed+"/"+D.qc.required;

// 1 rights
(function(){var r=D.rights,dl=$("rightsDl");
 function row(k,v,cls){dl.appendChild(el("dt",{},esc(k)));dl.appendChild(el("dd",cls?{"class":cls}:{},esc(v)))}
 row("Inputs",r.inputs.join(", "));row("Source",r.source);row("Licence",r.licence);row("Scope",r.scope);
 row("AI disclosure",r.ai_disclosure,r.ai_disclosure.toLowerCase()==="none"?"":"ai");
 if(D.ai_generated)row("Post step","Turn on the AI label on the platform.","ai");
})();

// 2 proof
$("proofText").innerHTML="<strong style=\"color:var(--heading)\">"+esc(D.proof.line)+"</strong>";
$("proofWhy").textContent="The frame at "+mmss(D.proof.t)+" shows real engine output on screen while the speaker says it is real. The same moment in the original footage is at source "+mmss(D.proof.src_t)+".";
$("proofGo").onclick=function(){seekBoth(D.proof.t-0.4,true)};

// 3 captions
var phr=D.phrases,wordsEl=$("words");
phr.forEach(function(p,i){var s=el("span",{"class":"p","data-i":i,tabindex:0,role:"button"},"<small>"+mmss(p.s)+"</small>"+esc(p.text));
 s.onclick=function(){seekBoth(p.s-0.05,true)};s.onkeydown=function(e){if(e.key==="Enter"||e.key===" "){e.preventDefault();s.click()}};wordsEl.appendChild(s)});
$("capStats").textContent=D.cues.length+" words in "+phr.length+" phrases. "+D.captionFacts;

// 4 compare
var vO=$("vOrig"),vC=$("vCut"),segs=D.segments;
$("srcLabel").textContent="("+mmss(D.source.duration_s,0)+" long)";
$("cutLabel").textContent="("+mmss(D.duration,1)+" long)";
function outToSrc(t){for(var i=0;i<segs.length;i++){var s=segs[i];if(t>=s.out_in&&t<s.out_out+1e-6)return s.src_in+(t-s.out_in)}var l=segs[segs.length-1];return l.src_in+(t-l.out_in)}
var IV=(D.excerpts&&D.excerpts.intervals)||[];
function srcToX(t){for(var i=0;i<IV.length;i++){var v=IV[i];if(t>=v.src_s-1e-6&&t<=v.src_e+1e-6)return v.x_s+(t-v.src_s)}return null}
function xToSrc(x){for(var i=IV.length-1;i>=0;i--){var v=IV[i];if(x>=v.x_s-1e-6)return v.src_s+(x-v.x_s)}return 0}
function safe(v,t){try{v.currentTime=Math.max(0,t)}catch(e){}}
function seekOrig(srcT){var x=srcToX(srcT);if(x==null){vO.pause();$("origNote").textContent="The original is not in this pack at source "+mmss(srcT,1)+". Only the seconds around each cut are kept.";return false}
 $("origNote").textContent="Only a few seconds each side of every cut are kept, scanned and masked.";safe(vO,x);return true}
function seekBoth(t,play){t=Math.max(0,Math.min(D.duration-0.05,t));safe(vC,t);var ok=seekOrig(outToSrc(t));clocks();if(play){stopAt=null;vC.play();if(ok)vO.play()}}
var stopAt=null,jump=null;
function clocks(){$("clkCut").textContent="cut "+mmss(vC.currentTime)+" / "+mmss(D.duration);$("clkOrig").textContent="source "+mmss(xToSrc(vO.currentTime))+" / "+mmss(D.source.duration_s);
 document.querySelectorAll(".words .p").forEach(function(p,i){var on=vC.currentTime>=phr[i].s-0.02&&vC.currentTime<phr[i].e+0.05;p.classList.toggle("on",on)});
 phones.forEach(function(v){if(Math.abs(v.currentTime-vC.currentTime)>0.08)safe(v,vC.currentTime)})}
vC.addEventListener("timeupdate",function(){clocks();
 if(jump&&vC.currentTime>=jump.at){var j=jump;jump=null;safe(vO,j.x);if(vC.paused===false)vO.play()}
 if(stopAt&&stopAt.c!=null&&vC.currentTime>=stopAt.c){vC.pause();vO.pause()}});
vO.addEventListener("timeupdate",function(){clocks();if(stopAt&&stopAt.o!=null&&vO.currentTime>=stopAt.o){vO.pause()}});
vC.addEventListener("seeked",clocks);vO.addEventListener("seeked",clocks);
vC.addEventListener("play",function(){phones.forEach(function(v){v.play().catch(function(){})})});
vC.addEventListener("pause",function(){phones.forEach(function(v){v.pause()})});
$("tcGo").onclick=function(){seekBoth(parseTc($("tc").value),false)};
$("tc").onkeydown=function(e){if(e.key==="Enter")$("tcGo").click()};
$("playBoth").onclick=function(){seekBoth(parseTc($("tc").value),true)};
$("pauseBoth").onclick=function(){vC.pause();vO.pause()};
// Replay one cut: the cut file runs from 2 s before to 2 s after the join. The original plays the 2 s before the cut,
// then jumps to the 2 s after it at the moment the cut file reaches the join (the two stretches are separate in the excerpts).
function replayCut(c){var ex=D.excerpts&&D.excerpts.cuts&&D.excerpts.cuts[c.n!=null?c.n:0];var a=Math.max(0,c.out_t-2),b=Math.min(D.duration,c.out_t+2);
 safe(vC,a);stopAt={c:b,o:null};jump=null;
 if(ex){safe(vO,ex.before.x_s+Math.max(0,(ex.before.src_e-ex.before.src_s)-(c.out_t-a)));jump={at:c.out_t,x:ex.after.x_s}}
 else{vO.pause()}
 vC.play();if(ex)vO.play();$("compare").scrollIntoView()}
var rows=$("cutRows");
D.cuts.forEach(function(c,i){c.n=i;var tr=el("tr",{},"<td>"+(i+1)+"</td><td class=v>"+mmss(c.out_t,2)+"</td><td class=v>"+mmss(c.src_before,2)+" to "+mmss(c.src_after,2)+"</td><td class=v>"+c.level_before_db+" / "+c.level_after_db+" dB</td><td>"+(c.in_silence?'<span class="pill ok">yes</span>':'<span class="pill bad">no</span>')+"</td><td></td>");
 var b=el("button",{},"Replay -2 s to +2 s");b.onclick=function(){replayCut(c)};tr.lastChild.appendChild(b);rows.appendChild(tr)});
var rr=$("rmRows");
D.removed.forEach(function(r){var tr=el("tr",{},"<td class=v>"+mmss(r.src_s,2)+" to "+mmss(r.src_e,2)+"</td><td>"+esc(r.what)+"</td><td class=muted>"+esc(r.why)+"</td><td></td>");
 var b=el("button",{},"Show original");b.onclick=function(){vC.pause();jump=null;var x=srcToX(r.src_s);if(x==null){$("origNote").textContent="The original is not in this pack at source "+mmss(r.src_s,1)+".";$("compare").scrollIntoView();return}safe(vO,Math.max(0,x-0.5));var xe=srcToX(r.src_e);stopAt={c:null,o:(xe==null?x+2:xe+0.5)};vO.play();$("compare").scrollIntoView()};tr.lastChild.appendChild(b);rr.appendChild(tr)});
if(!D.removed.length)rr.appendChild(el("tr",{},"<td colspan=4 class=muted>Nothing removed.</td>"));

// 5 overlays
var Z=D.zones,phones=[];
function svgEl(t,a){var e=document.createElementNS("http://www.w3.org/2000/svg",t);for(var k in a)e.setAttribute(k,a[k]);return e}
function rect(svg,x0,y0,x1,y1,fill,stroke,dash,sw){svg.appendChild(svgEl("rect",{x:x0,y:y0,width:x1-x0,height:y1-y0,fill:fill||"none",stroke:stroke||"none","stroke-dasharray":dash||"","stroke-width":sw||6}))}
function phone(name,kind){var box=el("div",{"class":"phone"});box.appendChild(el("h3",{},esc(name)));
 var scr=el("div",{"class":"screen"});var v=el("video",{src:"proxy-480.mp4",muted:"",playsinline:"",preload:"auto"});v.muted=true;scr.appendChild(v);phones.push(v);
 var svg=svgEl("svg",{viewBox:"0 0 1080 1920",preserveAspectRatio:"none"});var red="rgba(255,107,107,.42)",grn="rgba(95,211,154,.30)";
 if(kind==="tiktok"){rect(svg,0,0,1080,240,red);rect(svg,888,700,1080,1500,red);rect(svg,0,1260,1080,1920,red);
   Z.tiktok.forEach(function(b){rect(svg,b.x[0],b.y[0],b.x[1],b.y[1],grn)})}
 else if(kind==="reels"){rect(svg,0,0,1080,269,red);rect(svg,0,1248,1080,1920,red);rect(svg,0,269,65,1248,red);rect(svg,1015,269,1080,1248,red);rect(svg,888,700,1015,1248,red);
   Z.reels.forEach(function(b){rect(svg,b.x[0],b.y[0],b.x[1],b.y[1],grn)})}
 else{rect(svg,0,0,1080,288,red);rect(svg,0,1248,1080,1920,red);rect(svg,0,288,48,1248,red);rect(svg,888,288,1080,1248,red);
   Z.shorts.forEach(function(b){rect(svg,b.x[0],b.y[0],b.x[1],b.y[1],grn)})}
 var cb=Z.caption_band;rect(svg,cb.x[0],cb.y[0],cb.x[1],cb.y[1],"none","#847dff","",5);
 if(D.caption_bbox){var b=D.caption_bbox;rect(svg,b[0],b[1],b[2],b[3],"none","#ffffff","14 10",4)}
 scr.appendChild(svg);box.appendChild(scr);return box}
var ph=$("phones");ph.appendChild(phone("TikTok","tiktok"));ph.appendChild(phone("Instagram Reels","reels"));ph.appendChild(phone("YouTube Shorts","shorts"));
$("zoneNote").textContent=D.zoneNote;
phones.forEach(function(v){v.addEventListener("loadedmetadata",function(){safe(v,vC.currentTime||1.0)})});

// 6 rules
var rl=$("ruleRows");
D.rules.forEach(function(r){var cls=r.status==="pass"?"ok":(r.status==="fail"?"bad":"human");var lab=r.status.replace(/_/g," ");
 rl.appendChild(el("tr",{},"<td>"+r.n+"</td><td>"+esc(r.rule)+"</td><td><span class=\"pill "+cls+"\">"+esc(lab)+"</span></td><td class=muted>"+esc(r.how)+"</td>"))});

// 7 privacy
$("redText").textContent=D.redText;
$("tickExport").onclick=function(){if(!$("tickBox").checked){$("tickMsg").textContent="Tick the box first.";return}
 var doc={schema:"tick-reminder-v1",note:"Not an approval. The engine ignores this file.",day:D.day,version:D.version,tick:"I looked for anything private",by:$("tickName").value||"",at:new Date().toISOString(),final_sha256:D.final_sha256};
 var a=document.createElement("a");a.href=URL.createObjectURL(new Blob([JSON.stringify(doc,null,2)],{type:"application/json"}));a.download="tick-reminder-day"+D.day2+"-v"+D.version+".json";document.body.appendChild(a);a.click();a.remove();$("tickMsg").textContent="Saved for your own records. Now reply on the Slack card: that reply is the record."};

// 8 qc
$("qcLead").innerHTML=D.qc.passed?"<span class=\"pill ok\">PASS</span> "+D.qc.required_passed+" of "+D.qc.required+" required checks pass. The engine measured the shipped file, not the plan.":"<span class=\"pill bad\">FAIL</span> "+D.qc.required_passed+" of "+D.qc.required+" required checks pass.";
var qr=$("qcRows");
D.qc.checks.forEach(function(c){var cls=c.pass?"ok":(c.level==="human"?"human":(c.level==="warn"?"warn":"bad"));var lab=c.pass?"pass":(c.level==="human"?"person":(c.level==="warn"?"warn":"FAIL"));
 qr.appendChild(el("tr",{},"<td>"+esc(c.name)+"<br><span class=muted style=\"font-size:12px\">"+esc(c.id)+" - "+esc(c.rubric)+"</span></td><td><span class=\"pill "+cls+"\">"+lab+"</span></td><td class=v>"+esc(String(c.value).slice(0,120))+"</td><td class=v>"+esc(String(c.limit))+"</td>"))});
var op=$("open");D.open.forEach(function(t){op.appendChild(el("li",{},esc(t)))});

// 9 request
function shq(x){return "'"+String(x).replace(/'/g,"'\\''")+"'"}
function mk(){var n=$("note").value.trim();$("cmd").textContent="bin/engine cut revise --day "+D.day2+" --note "+shq(n)}
$("mkCmd").onclick=mk;$("note").oninput=mk;mk();
$("copyCmd").onclick=function(){var t=$("cmd").textContent;(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){$("copyMsg").textContent="Copied."},function(){var r=document.createRange();r.selectNodeContents($("cmd"));var s=getSelection();s.removeAllRanges();s.addRange(r);$("copyMsg").textContent="Selected. Copy it."})};

// 10 files
var fl=$("fileList");D.files.forEach(function(f){fl.appendChild(el("a",{href:f},esc(f)))});
$("digest").textContent="final-9x16.mp4 sha256 "+D.final_sha256;
clocks();
})();
</script>
</body>
</html>

exec
/bin/zsh -lc "cd 07-outputs/acceptance-01/day01
jq '{quiet_words,rules,tick,checks:[.checks[]|select(.id|startswith(\"rules.\"))]}' v1/qc.json
cat v1/rights.json change-request-v2.json recovery-test.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{
  "quiet_words": {
    "lost": [],
    "lost_negations": [],
    "misheard": [],
    "removed_problems": [],
    "speech_ref_db": -8.4,
    "unresolved": []
  },
  "rules": [
    {
      "how": "static scan of 25 pipeline modules for network clients and posting hosts; the pack ends at a handoff request",
      "n": 1,
      "rule": "A person reviews and posts. Agents never publish.",
      "status": "pass"
    },
    {
      "hits": [],
      "how": "regex over spoken text, hook, question and 22 OCR'd frames",
      "n": 2,
      "rule": "No revenue, ranking or result promises",
      "status": "pass"
    },
    {
      "hits": [],
      "how": "price patterns over text and OCR'd frames",
      "n": 3,
      "rule": "No prices on screen until approved",
      "status": "pass"
    },
    {
      "how": "name gate over text and frames; a person checks phone footage",
      "human": false,
      "n": 4,
      "rule": "Alex's other business never appears",
      "status": "pass"
    },
    {
      "how": "rehearsal footage holds no person and no client; phone footage needs consent on the ticket",
      "human": false,
      "n": 5,
      "rule": "No client or tester material without written permission",
      "status": "pass"
    },
    {
      "hits": [],
      "how": "withheld-name gate over text and OCR'd frames",
      "n": 6,
      "rule": "No product name until it is picked",
      "status": "pass"
    },
    {
      "how": "Jev image judgment of the first frame; the rehearsal voice is synthetic, so the pack is internal only and not postable",
      "n": 7,
      "rule": "No AI avatars and no AI-generated people",
      "status": "pass_internal_only"
    },
    {
      "how": "44 frames at 2 fps: OCR plus patterns plus Jev image check; 0 unmasked hits",
      "n": 8,
      "rule": "Blur or cut anything sensitive on screen",
      "status": "pass"
    },
    {
      "how": "a rehearsal is staged by design and is never postable; real footage needs the day log check by a person",
      "human": false,
      "n": 9,
      "rule": "Nothing staged, nothing out of order",
      "status": "internal_rehearsal"
    }
  ],
  "tick": null,
  "checks": [
    {
      "detail": "[]",
      "id": "rules.publish_scan",
      "level": "required",
      "limit": "0",
      "name": "rule 1: no module in cut/ or qc/ imports a network client or names a posting host",
      "pass": true,
      "rubric": "D6",
      "value": "25 files scanned, 0 hits"
    },
    {
      "detail": "[]",
      "id": "rules.promise",
      "level": "required",
      "limit": "0",
      "name": "rule 2: no promise or banned phrase",
      "pass": true,
      "rubric": "D6",
      "value": "0 hits"
    },
    {
      "detail": "[]",
      "id": "rules.price",
      "level": "required",
      "limit": "0",
      "name": "rule 3: no price shown",
      "pass": true,
      "rubric": "D6",
      "value": "0 hits"
    },
    {
      "detail": "[]",
      "id": "rules.name",
      "level": "required",
      "limit": "0",
      "name": "rule 6: no withheld product name",
      "pass": true,
      "rubric": "D6",
      "value": "0 hits"
    },
    {
      "detail": "",
      "id": "rules.other_business",
      "level": "required",
      "limit": "no such name",
      "name": "rule 4: Alex's other business never appears (name gate over text and frames; a person checks phone footage)",
      "pass": true,
      "rubric": "D6",
      "value": "rehearsal: no person, no such name in text or frames"
    },
    {
      "detail": "",
      "id": "rules.consent",
      "level": "required",
      "limit": "written permission on the ticket",
      "name": "rule 5: no client or tester material without written permission",
      "pass": true,
      "rubric": "D6",
      "value": "rehearsal footage holds no person"
    },
    {
      "detail": "",
      "id": "rules.staged",
      "level": "required",
      "limit": "not postable",
      "name": "rule 9: nothing staged, nothing out of order",
      "pass": true,
      "rubric": "D6",
      "value": "a rehearsal is staged by design and is marked not postable; 0/7 script lines carry an evidence_ref"
    },
    {
      "detail": "",
      "id": "rules.ai_person",
      "level": "required",
      "limit": "< 0.5",
      "name": "rule 7: no AI avatar or AI-generated person on screen (Jev image judgment)",
      "pass": true,
      "rubric": "D6",
      "value": "p=0.11"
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
  "from_version": 1,
  "limit_s": 600,
  "note": "use L3-t3",
  "resolved": [],
  "schema": "change-request-v1",
  "to_version": 2,
  "v1_manifest_sha256": "f17f781739151e4663c58a7a2fd9a39f52d3f647b3bb797455b26baeaba44f11",
  "v1_unchanged": true,
  "v2_manifest_sha256": "96800a01dea291ab41be720f86d67d89657748770e3bb8b5f3b20e80c708329e",
  "wall_s": 124.7,
  "within_limit": true
}
{
  "after_kill": {
    "exit": -9,
    "final_exists": false,
    "killed_after_s": 16.5,
    "out_dir": [],
    "partials_left_behind": [
      "work/staging/.render.partial.hf-transaction-DHofzY"
    ]
  },
  "day": 1,
  "edl_replay": {
    "day": 1,
    "edl_sha256": "27d911e1259158b7eeea380f17af70de4ce998e09044b54e9bd4cd7cd41b7c04",
    "identical_edl": true,
    "model_calls": 0,
    "network": "none used: whisper, ffmpeg and file reads only",
    "schema": "replay-v1",
    "stored_edl_sha256": "27d911e1259158b7eeea380f17af70de4ce998e09044b54e9bd4cd7cd41b7c04",
    "version": 3
  },
  "ok": true,
  "replay": {
    "decodes": true,
    "duration_s": 22.566667,
    "exit": 0,
    "files_in_out_dir": [
      "final-9x16.mp4"
    ],
    "partials_left": [],
    "reference_duration_s": 22.566667,
    "same_bytes_as_pack_final": false,
    "seconds": 30.1,
    "sha256": "61d9cb0c66bec9f70032199d0cf3f8094a3a695c681da4c5d2c42eca63838424",
    "staging_dir_left": false
  },
  "schema": "recovery-test-v1",
  "version": 3
}

exec
/bin/zsh -lc "cd 07-outputs/acceptance-01
jq 'keys' product/manifest.json product/jev.json product/scenes.json stills/audit.json stills/build-qc.json stills/jev.json
cat day01/v1/captions.vtt day01/v1/judge.json
jq -c '.[]? | select(type==\"object\")|keys' product/manifest.json
rg --files --no-ignore ../../assets/product-work | rg -i 'qc.*(json|txt|mp4)"'$'"' | tail -45" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
[
  "consistent",
  "created_at",
  "judge",
  "labels",
  "min_probability",
  "note",
  "options",
  "passed",
  "receipts_sha256",
  "schema",
  "total",
  "versions"
]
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
["kind","note"]
["product-filmmaker","scenes","template"]
["check","note"]
["ai_disclosure","inputs","internal_rehearsal","job_ids","licence","scope","source"]
["capture","encode","renderer","versions"]
../../assets/product-work/qc/planted/planted-proj/meta.json
../../assets/product-work/qc/planted/planted-proj/hyperframes.json
../../assets/product-work/qc/planted/planted.mp4
../../assets/product-work/qc/planted/brand-planted/brand.json

exec
/bin/zsh -lc "jq '.types.still' 08-audit/acceptance-01/blind/calibration.json
ls -laR 08-audit/acceptance-01/blind | head -90
jq '{data:(.still // .types.still),keys:keys}' 08-audit/acceptance-01/blind/summary.json
rg --files --hidden --no-ignore 06-templates | rg -i 'rebrand|check|test|receipt|proof' | head -70" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 9ms:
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

08-audit/acceptance-01/blind/aeo:
total 0
drwxr-xr-x@  2 zero-suminc.  staff   64 Nov 19 04:22 .
drwxr-xr-x@ 10 zero-suminc.  staff  320 Nov 19 04:24 ..

08-audit/acceptance-01/blind/digest:
total 0
drwxr-xr-x@  6 zero-suminc.  staff  192 Nov 19 04:32 .
drwxr-xr-x@ 10 zero-suminc.  staff  320 Nov 19 04:24 ..
drwxr-xr-x@  4 zero-suminc.  staff  128 Nov 19 04:05 digest-2026-W47
drwxr-xr-x@  4 zero-suminc.  staff  128 Nov 19 04:17 digest-2026-W47-r2
drwxr-xr-x@  4 zero-suminc.  staff  128 Nov 19 04:29 digest-2026-W47-r3
drwxr-xr-x@  4 zero-suminc.  staff  128 Nov 19 04:40 digest-2026-W47-r4

08-audit/acceptance-01/blind/digest/digest-2026-W47:
total 8
drwxr-xr-x@ 4 zero-suminc.  staff   128 Nov 19 04:05 .
drwxr-xr-x@ 6 zero-suminc.  staff   192 Nov 19 04:32 ..
drwxr-xr-x@ 8 zero-suminc.  staff   256 Nov 19 03:59 pack
-rw-------@ 1 zero-suminc.  staff  3190 Nov 19 04:05 verdict.json

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack:
total 16
drwxr-xr-x@ 8 zero-suminc.  staff   256 Nov 19 03:59 .
drwxr-xr-x@ 4 zero-suminc.  staff   128 Nov 19 04:05 ..
-rw-------@ 1 zero-suminc.  staff     0 Nov 19 03:58 .ledger.lock
drwxr-xr-x@ 5 zero-suminc.  staff   160 Nov 19 04:05 ballots
drwxr-xr-x@ 5 zero-suminc.  staff   160 Nov 19 03:58 judges
-rw-r--r--@ 1 zero-suminc.  staff  2317 Nov 19 04:05 ledger.jsonl
-rw-------@ 1 zero-suminc.  staff   914 Nov 19 03:58 pack.json
drwxr-xr-x@ 4 zero-suminc.  staff   128 Nov 19 04:44 sealed

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/ballots:
total 96
drwxr-xr-x@ 5 zero-suminc.  staff    160 Nov 19 04:05 .
drwxr-xr-x@ 8 zero-suminc.  staff    256 Nov 19 03:59 ..
-rw-------@ 1 zero-suminc.  staff  16447 Nov 19 04:05 carbon.json
-rw-------@ 1 zero-suminc.  staff  12838 Nov 19 04:04 grok.json
-rw-------@ 1 zero-suminc.  staff  11999 Nov 19 03:59 opus.json

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges:
total 0
drwxr-xr-x@ 5 zero-suminc.  staff  160 Nov 19 03:58 .
drwxr-xr-x@ 8 zero-suminc.  staff  256 Nov 19 03:59 ..
drwxr-xr-x@ 4 zero-suminc.  staff  128 Nov 19 03:58 carbon
drwxr-xr-x@ 4 zero-suminc.  staff  128 Nov 19 03:58 grok
drwxr-xr-x@ 4 zero-suminc.  staff  128 Nov 19 03:58 opus

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon:
total 8
drwxr-xr-x@ 4 zero-suminc.  staff   128 Nov 19 03:58 .
drwxr-xr-x@ 5 zero-suminc.  staff   160 Nov 19 03:58 ..
-rw-------@ 1 zero-suminc.  staff  1040 Nov 19 03:58 brief.md
drwxr-xr-x@ 7 zero-suminc.  staff   224 Nov 19 03:58 items

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/items:
total 0
drwxr-xr-x@ 7 zero-suminc.  staff  224 Nov 19 03:58 .
drwxr-xr-x@ 4 zero-suminc.  staff  128 Nov 19 03:58 ..
drwxr-xr-x@ 3 zero-suminc.  staff   96 Nov 19 03:58 A
drwxr-xr-x@ 3 zero-suminc.  staff   96 Nov 19 03:58 B
drwxr-xr-x@ 3 zero-suminc.  staff   96 Nov 19 03:58 C
drwxr-xr-x@ 3 zero-suminc.  staff   96 Nov 19 03:58 D
drwxr-xr-x@ 3 zero-suminc.  staff   96 Nov 19 03:58 E

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/items/A:
total 8
drwxr-xr-x@ 3 zero-suminc.  staff    96 Nov 19 03:58 .
drwxr-xr-x@ 7 zero-suminc.  staff   224 Nov 19 03:58 ..
-rw-------@ 1 zero-suminc.  staff  2421 Nov 19 03:58 content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/items/B:
total 40
drwxr-xr-x@ 3 zero-suminc.  staff     96 Nov 19 03:58 .
drwxr-xr-x@ 7 zero-suminc.  staff    224 Nov 19 03:58 ..
-rw-------@ 1 zero-suminc.  staff  18093 Nov 19 03:58 content.txt

08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/items/C:
{
  "data": {
    "any_passed": false,
    "latest_passed": false,
    "runs": [],
    "status": "waiting",
    "waiting_for": "a finished still asset and a matched comparison; run `bin/engine judge asset --type still ...`"
  },
  "keys": [
    "generated_at",
    "i2_all_types_pass",
    "types"
  ]
}
06-templates/motion/checklist-reveal/block.html
06-templates/motion/checklist-reveal/frame-050.png
06-templates/motion/checklist-reveal/params.schema.json
06-templates/motion/checklist-reveal/frame-025.png
06-templates/motion/checklist-reveal/reference.json
06-templates/motion/checklist-reveal/frame-000.png
06-templates/motion/checklist-reveal/frame-075.png
06-templates/motion/checklist-reveal/frame-100.png
06-templates/motion/_tests/test_lint.py
06-templates/motion/_tests/conftest.py
06-templates/motion/_tests/test_gates_render.py
06-templates/motion/_tests/test_copy_validate.py
06-templates/video/daily-v1/plan.proof.json
06-templates/motion/_reports/rebrand-before-after.png
06-templates/motion/_reports/rebrand-test.json
06-templates/motion/_reports/check-all.txt
06-templates/video/daily-v1/_tests/test_build.py
06-templates/video/daily-v1/_tests/pytest.ini
06-templates/video/daily-v1/_tests/conftest.py
06-templates/motion/_tests/__pycache__/test_lint.cpython-312-pytest-9.1.1.pyc
06-templates/motion/_tests/__pycache__/test_copy_validate.cpython-312-pytest-9.1.1.pyc
06-templates/motion/_tests/__pycache__/test_gates_render.cpython-312-pytest-9.1.1.pyc
06-templates/motion/_tests/__pycache__/conftest.cpython-312-pytest-9.1.1.pyc
06-templates/motion/.pytest_cache/README.md
06-templates/motion/.pytest_cache/CACHEDIR.TAG
06-templates/motion/.pytest_cache/.gitignore
06-templates/motion/.pytest_cache/v/cache/lastfailed
06-templates/motion/.pytest_cache/v/cache/nodeids
06-templates/video/daily-v1/_tests/__pycache__/test_build.cpython-312-pytest-9.1.1.pyc
06-templates/video/daily-v1/_tests/__pycache__/conftest.cpython-312-pytest-9.1.1.pyc
06-templates/video/daily-v1/_tests/.pytest_cache/v/cache/lastfailed
06-templates/video/daily-v1/_tests/.pytest_cache/v/cache/nodeids
06-templates/video/daily-v1/_tests/.pytest_cache/.gitignore
06-templates/video/daily-v1/_tests/.pytest_cache/README.md
06-templates/video/daily-v1/_tests/.pytest_cache/CACHEDIR.TAG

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
/bin/zsh -lc "cat assets/generated/broll-01/job.json
jq '{job_id,cost,prompt,higgsfield,ai_generated,outputs,rights}' assets/generated/broll-01/manifest.json | head -100
jq -c 'keys' assets/generated/broll-01/jev-frames.json
rg -n 'say|Samantha|Daniel|script|evidence_ref' 03-pipelines/cut/rehearsal.py 03-pipelines/cut/rehearsal_script.py | head -36
jq -c '.[]| select(type==\"array\")| .[]|select(.id==\"negation\")' 07-outputs/acceptance-01/day01/seeded-tests.json | cut -c1-1600" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
{
  "job_id": null,
  "cost": null,
  "prompt": null,
  "higgsfield": [
    {
      "cost_probe": "2026-11-19T11:59:02Z higgsfield generate cost seedance_2_0 (5s 720p 16:9, no audio): 22.5 credits",
      "credits": 22.5,
      "job_id": "25e3ae18-61c0-485d-85e1-00c825b1b83d",
      "model": "seedance_2_0",
      "prompt": "Slow locked-off macro shot of a machined block of dark graphite metal on a seamless near-black studio surface. A single thin line of violet light travels slowly across its brushed surface like an inspection beam, catching fine texture and a few drifting dust particles. Shallow depth of field, a soft violet glow far behind, restrained, cinematic, steady camera. Avoid: no people, no hands, no faces, no screens, no interface, no text, no logos."
    }
  ],
  "ai_generated": true,
  "outputs": [
    {
      "bytes": 997147,
      "path": "clip.mp4",
      "role": "generative-broll",
      "sha256": "b692585003dea0588c0cae9a74127bf37fc40757b7c33f1b8375aa4b58f73b74"
    },
    {
      "bytes": 431406,
      "path": "frames/frame-1.png",
      "role": "frame-check",
      "sha256": "bfb8f9ff9a01a0dbcdcffc85a45106ea909c26b79fb70380d8c86da54dd0771e"
    },
    {
      "bytes": 496252,
      "path": "frames/frame-2.png",
      "role": "frame-check",
      "sha256": "230d09a64b06903ad4414036da0363d00937d417f29ee1b97d309e68565f1047"
    },
    {
      "bytes": 514797,
      "path": "frames/frame-3.png",
      "role": "frame-check",
      "sha256": "393f95524230c5396c1c047565c4e7cd7975b6466dda8f673356f2a78ff2a0d2"
    },
    {
      "bytes": 529466,
      "path": "frames/frame-4.png",
      "role": "frame-check",
      "sha256": "00b27502345298371582d00b16c738f780841905dddf375e1f83d5eaafa1bf4f"
    },
    {
      "bytes": 536705,
      "path": "frames/frame-5.png",
      "role": "frame-check",
      "sha256": "244e6f6beca8a3675c36f84eda0e77828d55f6a7a584f8e2db0e295df97e06f0"
    },
    {
      "bytes": 1488,
      "path": "jev-frames.json",
      "role": "support",
      "sha256": "a6f393977eb31f74f8900894879e38895415745d631523beb01efd372c276f77"
    },
    {
      "bytes": 1421,
      "path": "job.json",
      "role": "support",
      "sha256": "346a131991f6d6f78d6be207e3a916f541a9ef4819ff613d6e771af0e32e6d3d"
    },
    {
      "bytes": 679,
      "path": "weekly-cap.json",
      "role": "support",
      "sha256": "79893b932065f32a3bc648f94c1362f47040dcd3dffb3aeabac16c729341af73"
    },
    {
      "bytes": 265,
      "path": "create.json",
      "role": "support",
      "sha256": "3c2bef4caafb8baffa791475d7a9cb0ae3c61e6928a2cb35434337ccfbdbc518"
    },
    {
      "bytes": 960,
      "path": "intent.json",
      "role": "support",
      "sha256": "0e67bead4db75471a2bf85b3964b937214bca09a1a2006a81fc5992632288bba"
    }
  ],
  "rights": {
    "ai_disclosure": "Whole clip is AI-generated (Seedance 2.0): an abstract macro scene with no person, no product UI and no audio",
    "inputs": [
      "text prompt (see higgsfield[0].prompt)"
    ],
    "internal_rehearsal": true,
    "job_ids": [
      "25e3ae18-61c0-485d-85e1-00c825b1b83d"
    ],
    "licence": "Higgsfield generated output under the account's subscription terms; a person confirms commercial use before any public post",
    "scope": "Internal b-roll for the Day 1 or product film. A person reviews before any public post (BRIEF rule 6).",
    "source": "Higgsfield seedance_2_0 job 25e3ae18-61c0-485d-85e1-00c825b1b83d"
  }
}
["clip","clip_sha256","frames","has_audio","job_id","judge","limits","passed","problems","reused_from_earlier_run","schema"]
03-pipelines/cut/rehearsal_script.py:1:"""The Day 1 rehearsal: the script (cut-sheet format) and the shot list the narrator reads.
03-pipelines/cut/rehearsal_script.py:3:The script is what P3 `script` would hand the cutter: lines with ids, a hook, an ending, a pillar. The shot list
03-pipelines/cut/rehearsal_script.py:5:with chatter, long pauses, a filler and one quiet negation. A synthetic voice (macOS `say`) reads it. The
03-pipelines/cut/rehearsal_script.py:11:    "schema": "script-v1",
03-pipelines/cut/rehearsal_script.py:15:    "evidence_ref": "engine pipelines lint and engine doctor output on the build machine (replayed on screen)",
03-pipelines/cut/rehearsal_script.py:30:VOICE = "Samantha"
03-pipelines/cut/rehearsal_script.py:41:def C(cid, text, rate=170, pause=3.0, voice="Daniel"):
03-pipelines/cut/rehearsal_script.py:43:            "flaw": "off-script chatter", "pause_after": pause}
03-pipelines/cut/rehearsal.py:3:Audio  macOS `say` reads the shot list (rehearsal_script.py): retakes, fillers, chatter, long pauses, one quiet
03-pipelines/cut/rehearsal.py:29:from . import rehearsal_script as rs
03-pipelines/cut/rehearsal.py:68:def say_piece(part: dict, out_wav: Path, tmp: Path) -> array.array:
03-pipelines/cut/rehearsal.py:71:    r = subprocess.run(["say", "-v", part["voice"], "-r", str(part["rate"]), "-o", str(aiff), text], capture_output=True, text=True,
03-pipelines/cut/rehearsal.py:74:        raise cm.CutError(f"say failed for {part['text'][:30]!r}: {r.stderr[-200:]}")
03-pipelines/cut/rehearsal.py:105:            a = say_piece(part, tmp / f"{shot['id']}-{i}.wav", tmp)
03-pipelines/cut/rehearsal.py:137:    if shutil_which("say") is None:
03-pipelines/cut/rehearsal.py:138:        raise cm.CutError("macOS `say` is not available")
03-pipelines/cut/rehearsal.py:149:    (d / "script.json").write_text(json.dumps(rs.SCRIPT, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
03-pipelines/cut/rehearsal.py:157:        "audio": "synthetic voice (macOS say, voices Samantha and Daniel) reading rehearsal_script.py: retakes, fillers, chatter, pauses and one quiet negation. Not a person. Internal only.",
03-pipelines/cut/rehearsal.py:163:            "Swap it in with one command: bin/engine cut swap-footage <clip.mp4> --day 01 --script script.json",
{"caught":true,"clean_control":{"heard":"One company. We do not have a name yet. We are building it","lost":[],"negation_check_pass":true,"negation_cue_max_db":-24.7,"negation_detail":"0 lost","quiet_words_pass":true},"cue":{"e":5.616,"s":5.168,"w":"not"},"gate_removed_spans_s":[[3.36,3.59],[3.84,3.9],[4.35,4.63],[5.05,5.64],[6.36,6.63]],"gated":{"heard":"One company. We do. Have a name yet? We are building it","lost":["not"],"negation_check_pass":false,"negation_cue_max_db":-120.0,"negation_detail":"1 lost","quiet_words_pass":false},"id":"negation","method":"the final audio around the cue is run through a crude gate (runs of 60 ms or more more than 14 dB under the loud end of the speech go silent); the segment is re-transcribed without the script and checked against the real caption cues with the production quiet-word check","seconds":11.5,"segment_s":[3.37,7.42],"speech_ref_db":-8.4,"title":"a negation lost from the audio ('not' cut by a noise gate) must fail QC","words_silenced_by_the_gate":["not"]}

exec
/bin/zsh -lc "rg --files --hidden --no-ignore assets/raw/day-01 | rg -i 'name|ocr|script\\.json|day.?log' | head -70
sed -n '288,399p' 03-pipelines/product/checks.py
jq '{flags:.flags,scene1:(.formats|to_entries[0].value|tostring|.[:1700])}' 07-outputs/acceptance-01/product/scenes.json
jq '{qc,hook_media,higgsfield}' 07-outputs/acceptance-01/product/manifest.json
rg --files --hidden --no-ignore 03-pipelines/product assets/product-work | rg '/["'^/]*(qc|check|report)[''^/]*'"\\.(txt|json|md|log)"'$'"' | head -55" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
assets/raw/day-01/script.json
# ---- HG7 on the shipped frames, and the planted-name self-test ---------------------------------
def ocr_gate(video: Path, policy, hg7, every_s: float = 2.0, workdir: Path | None = None) -> tuple[list[str], int]:
    """HG7 on rendered frames, with every ffmpeg and tesseract call going through `procs` (cleaned environment, timeouts).
    A failure to extract or read frames is a finding, never a silent pass."""
    tmp = Path(workdir or tempfile.mkdtemp(prefix="product-ocr-"))
    if tmp.exists():
        shutil.rmtree(tmp)
    tmp.mkdir(parents=True)
    if shutil.which("tesseract") is None:
        return ["ocr unavailable: install tesseract; rendered-frame QC did not run"], 0
    try:
        r = procs.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", str(video), "-vf", f"fps=1/{every_s:g}", str(tmp / "f%04d.png")], timeout=600)
    except Exception as exc:        # timeout or OS error
        return [f"ocr: ffmpeg failed: {type(exc).__name__}: {exc}"], 0
    if r.returncode:
        return [f"ocr: ffmpeg failed: {r.stderr[-200:]}"], 0
    frames = sorted(tmp.glob("f*.png"))
    out: list[str] = []
    for i, f in enumerate(frames):
        try:
            txt = ocr(f)
        except Exception as exc:
            out.append(f"ocr: tesseract failed on frame at {i * every_s:g}s: {type(exc).__name__}")
            continue
        out += hg7.scan_text(txt, policy, f"frame at {i * every_s:g}s")
    return out, len(frames)


def hg7_frames(video: Path, work: Path, every_s: float = 2.0) -> tuple[list[str], int]:
    hg7 = plan.load_hg7()
    brand = engine_root() / "05-brand/brand.json"
    policy = hg7.load_policy(brand, brand.parent / "claims.md")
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
  "flags": {
    "name_approved": false,
    "price_approved": false
  },
  "scene1": "{\"render\":{\"audio\":{\"file\":\"product-bed-65s.m4a\",\"sha256\":\"0e2f4e07b94d813a976d97738d0ba00368258679cc874ce8f59de90691aca1bf\"},\"duration_s\":65.0,\"output\":\"film-16x9.mp4\",\"output_sha256\":\"9726fbcb319c3cd7111dc5a87d09030d138d368311d2b730e28011af32de93c4\",\"proxy\":{\"bytes\":792613,\"file\":\"proxy-16x9.mp4\",\"sha256\":\"e032d980c9ac583db9cb59cc8beadae25b952fbe68d4ef0fba5a85cd38404f66\"}},\"role\":\"film\",\"scenes\":[{\"claims\":[\"C01\"],\"dur\":5,\"headline\":\"A customer asks. A person *decides.*\",\"id\":\"s01-hook\",\"kicker\":\"Product film\",\"kind\":\"hook\",\"step\":\"01 / 08\",\"support\":\"A look at the owner dashboard we are piloting, drawn from the real build.\"},{\"capture\":\"inbox-list\",\"claims\":[\"C02\"],\"dur\":8,\"headline\":\"Every request, *one place.*\",\"id\":\"s02-inbox\",\"kicker\":\"The inbox\",\"kind\":\"inbox\",\"step\":\"02 / 08\",\"support\":\"Website requests and replies sit in one thread per customer.\"},{\"capture\":\"thread-open\",\"claims\":[\"C03\"],\"dur\":9,\"headline\":\"The request arrives *with its context.*\",\"id\":\"s03-thread\",\"kicker\":\"The thread\",\"kind\":\"thread\",\"step\":\"03 / 08\",\"support\":\"What the customer asked for, and the showroom visit they already booked.\"},{\"capture\":\"draft-saved\",\"claims\":[\"C04\"],\"dur\":10,\"headline\":\"A reply is written, then it *waits.*\",\"id\":\"s04-draft\",\"kicker\":\"The draft\",\"kind\":\"draft\",\"step\":\"04 / 08\",\"support\":\"Saved as a draft first. Approving queues it for delivery by email.\"},{\"capture\":\"approved-queued\",\"claims\":[\"C05\"],\"dur\":10,\"headline\":\"Nothing sends until a *person says yes.*\",\"id\":\"s05-approve\",\"kicker\":\"The approval\",\"kind\":\"approve\",\"ring\":\"accent-alt\",\"step\":\"05 / 08\",\"support\":\"One tap on Approve and queue, and the reply is queued.\"},{\"capture\":\"agents\",\"claims\":[\"C06\"],\"dur\":"
}
{
  "qc": {
    "check": "engine product check",
    "note": "run it; it re-measures the shipped files"
  },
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
  "higgsfield": [
    {
      "cost_probe": "reused, not regenerated: no credits spent by this run",
      "credits": 22.5,
      "job_id": "25e3ae18-61c0-485d-85e1-00c825b1b83d",
      "model": "seedance_2_0",
      "prompt": "Slow locked-off macro shot of a machined block of dark graphite metal on a seamless near-black studio surface. A single thin line of violet light travels slowly across its brushed surface like an inspection beam, catching fine texture and a few drifting dust particles. Shallow depth of field, a soft violet glow far behind, restrained, cinematic, steady camera. Avoid: no people, no hands, no faces, no screens, no interface, no text, no logos."
    }
  ]
}

exec
/bin/zsh -lc "cat 06-templates/motion/_reports/check-all.txt | tail -19
jq -c 'keys' 06-templates/motion/_reports/rebrand-test.json
python3 -B -c 'from pathlib import Path;import json
ds=sorted(p for p in Path(\"06-templates/motion\").iterdir() if (p/\"block.html\").is_file())
for p in ds:
 fs=[f\"frame-{n:03}.png\" for n in (0,25,50,75,100)];print(p.name,all((p/f).read_bytes().startswith(bytes.fromhex(\"89504e470d0a1a0a\")) for f in fs),list(json.loads((p/\"reference.json\").read_text())),list(json.loads((p/\"params.schema.json\").read_text()))[:2])'
ls -l 06-templates/motion/_reports
rg -n -i 'motion.block|hook-title|word-caption' 07-outputs/acceptance-01/day01/v1/{manifest.json,edl.json,cut-sheet.md,caption-schedule.json} | head -18
which ffmpeg tesseract ffprobe" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
[hyperframes] check: craft 27/36
[hyperframes] check: craft 28/36
[hyperframes] check: craft 29/36
[hyperframes] check: craft 30/36
[hyperframes] check: craft 31/36
[hyperframes] check: craft 32/36
[hyperframes] check: craft 33/36
[hyperframes] check: craft 34/36
[hyperframes] check: craft 35/36
[hyperframes] check: craft 36/36
[hyperframes] check: overlap 1/4
[hyperframes] check: overlap 2/4
[hyperframes] check: overlap 3/4
[hyperframes] check: overlap 4/4
[hyperframes] check: checking samples
[hyperframes] check: analyze 0/3
[hyperframes] check: analyzing the samples
[hyperframes] check: analyze 1/3
[hyperframes] check: analyze 2/3
["inputs","new","old","rows","saved_frames_stale","token"]
checklist-reveal True ['block', 'purpose', 'duration_s', 'references', 'craft_sources', 'notes'] ['$schema', '$id']
counter True ['block', 'purpose', 'duration_s', 'references', 'craft_sources', 'notes'] ['$schema', '$id']
day-label True ['block', 'purpose', 'duration_s', 'references', 'craft_sources', 'notes'] ['$schema', '$id']
end-question True ['block', 'purpose', 'duration_s', 'references', 'craft_sources', 'notes'] ['$schema', '$id']
hook-title True ['block', 'purpose', 'duration_s', 'references', 'craft_sources', 'notes'] ['$schema', '$id']
lower-third True ['block', 'purpose', 'duration_s', 'references', 'craft_sources', 'notes'] ['$schema', '$id']
name-reveal True ['block', 'purpose', 'duration_s', 'references', 'craft_sources', 'notes'] ['$schema', '$id']
quote-card True ['block', 'purpose', 'duration_s', 'references', 'craft_sources', 'notes'] ['$schema', '$id']
screen-frame-zoom True ['block', 'purpose', 'duration_s', 'references', 'craft_sources', 'notes'] ['$schema', '$id']
split-compare True ['block', 'purpose', 'duration_s', 'references', 'craft_sources', 'notes'] ['$schema', '$id']
timeline True ['block', 'purpose', 'duration_s', 'references', 'craft_sources', 'notes'] ['$schema', '$id']
word-caption True ['block', 'purpose', 'duration_s', 'references', 'craft_sources', 'notes'] ['$schema', '$id']
total 1968
-rw-r--r--@ 1 zero-suminc.  staff   36668 Nov 19 03:28 check-all.txt
-rw-r--r--@ 1 zero-suminc.  staff  560563 Nov 19 03:28 contact-sheet.png
-rw-r--r--@ 1 zero-suminc.  staff  399141 Nov 19 03:33 rebrand-before-after.png
-rw-r--r--@ 1 zero-suminc.  staff    6842 Nov 19 03:33 rebrand-test.json
/opt/homebrew/bin/ffmpeg
/opt/homebrew/bin/tesseract
/opt/homebrew/bin/ffprobe

exec
/bin/zsh -lc "cd 07-outputs/acceptance-01/day01
cat change-request-v3.json
shasum -a 256 v{1,2,3}/manifest.json v{1,2,3}/final-9x16.mp4
jq -c '{keys:keys, outputs:(.outputs[:2])}' v1/manifest.json
jq -c '{source,script,transcript_ref}' v1/inputs.json | cut -c1-5000
cat v1/cut-sheet.md | head -70
ls ../../../..//assets/raw/day-01 | head" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 47ms:
{
  "from_version": 2,
  "limit_s": 600,
  "note": "restore the word at 00:08",
  "resolved": [
    {
      "at": 8,
      "out_t": 8.066666,
      "src_s": 94.333333,
      "what": "Ah.",
      "why": "filler or false start, pause on both sides"
    }
  ],
  "schema": "change-request-v1",
  "to_version": 3,
  "v1_manifest_sha256": "96800a01dea291ab41be720f86d67d89657748770e3bb8b5f3b20e80c708329e",
  "v1_unchanged": true,
  "v2_manifest_sha256": "93082792b4e64af57abb371254be46b095e502f015e3889b24443b753c175e33",
  "wall_s": 126.5,
  "within_limit": true
}
f17f781739151e4663c58a7a2fd9a39f52d3f647b3bb797455b26baeaba44f11  v1/manifest.json
96800a01dea291ab41be720f86d67d89657748770e3bb8b5f3b20e80c708329e  v2/manifest.json
93082792b4e64af57abb371254be46b095e502f015e3889b24443b753c175e33  v3/manifest.json
fefd6e0192cfd918ea32f75528777de7e1714bf3d5d754a2bc54536b6441741c  v1/final-9x16.mp4
090d216458c6637f64935d4d651f27b627d7a9cef2ca2c60ecdb8f4e940eabc4  v2/final-9x16.mp4
0554c7898c64a92e56b80fe3688a3f18638a93b844f68824898e6b490cba5286  v3/final-9x16.mp4
{"keys":["ai_generated","approval_ref","content_digest","created_at","final","higgsfield","inputs","internal_rehearsal","judge","models","outputs","pipeline","postable","postable_why","prompt_versions","qc","rights","run_id","schema_version","tools","version"],"outputs":[{"bytes":6999,"path":"cut-sheet.md","role":"pack-file","sha256":"2e0a3058b2225c50135aec6de6cb23d2e53fc40c967079e39d0a94570fcae62a"},{"bytes":22046,"path":"edl.json","role":"pack-file","sha256":"4678796fdc9d37d4cfd8a768aa7b8696ca8e5585647c16bff9c9f0ca9db523d4"}]}
{"source":{"duration_s":215.15,"file":"rehearsal-session.mp4","kind":"internal_rehearsal","sha256":"605be905981253f228d36abfad5dc67d6db8f6a6ab5f8e8c38a83f7d78e3dbac"},"script":{"day":1,"ending":{"line":"L7","type":"question"},"evidence_ref":"engine pipelines lint and engine doctor output on the build machine (replayed on screen)","hook":"Nothing works *yet*. We start anyway.","lines":[{"id":"L1","role":"hook","text":"Nothing works yet. We start anyway."},{"id":"L2","role":"beat","text":"Three friends. One company. We do not have a name yet."},{"id":"L3","role":"beat","text":"We are building it in public, one short video every day."},{"id":"L4","role":"beat","text":"This screen is our engine checking itself."},{"id":"L5","role":"beat","text":"Every line you see is real output from this machine."},{"id":"L6","role":"beat","text":"Today the plan is simple. Run every check, then fix whatever breaks."},{"id":"L7","role":"ending","text":"What should we build next?"}],"pillar":"story beat","schema":"script-v1","shots":["Rehearsal: terminal replay of real engine output; replace with the phone shot list from P3 when a person films."],"title":"Day 1: nothing works yet"},"transcript_ref":{"cache":"assets/renders/day-01/_cache/transcript-605be905.json","cache_sha256":"178f5e8321a988c0505c9250badee28b96818976fadf2d24aec088f92ba1fe09","source_sha256":"605be905981253f228d36abfad5dc67d6db8f6a6ab5f8e8c38a83f7d78e3dbac","why_not_stored":"the full transcript names every aside the speaker said and is kept out of the review pack","words":258}}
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
ls: ../../../..//assets/raw/day-01: No such file or directory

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
/bin/zsh -lc 'cat 06-templates/motion/_tools/hg7.py
cat 05-brand/claims.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
# Claims

Version 0.1.0-prename. What we may say, what we may not, and what has to be true before a claim ships. The nine cut rules come from `.claude/skills/cut-build-video/SKILL.md`. The QC gate (P4) and the cut pipeline read the machine-readable list at the bottom.

## The nine rules (never bend)

1. A person reviews and posts. Agents never publish, schedule or upload.
2. No revenue, ranking or result promises, in words or on screen.
3. No prices on screen until the team approves them (`price_approved` in `brand.json`). Saying we disagreed on price is fine.
4. Alex's other business never appears: no name, studio, products, or anything in the background.
5. No client or tester material without their written permission on the ticket.
6. No product name until it is picked (ZAB-51; `name_approved` in `brand.json`).
7. No AI avatars and no AI-generated people (ZAB-54 is open).
8. Blur or cut anything sensitive on screen.
9. Nothing staged, and nothing out of order that changes what happened.

## Claims we can make (with the proof each one needs)

| Claim | Proof required before it ships |
|---|---|
| "Three friends building in public, one video a day" | none beyond the calendar |
| "N agents / N checks / N days" (a real number) | the number is visible in the footage, the repo or a log the reviewer can open |
| "It works / it's live / it's green" | the screen shows it working at that moment in the video |
| "It broke / we got stuck" | true, and shown. Stuck is a fine story |
| "We built X in Y hours" | the commit or log timestamps show it |
| "An agent did X without being asked" | the trace is on screen or in the cut sheet |

## Claims we never make

- Anything about income, customers, growth, ranking, "top", "best", "#1", "guaranteed" or "results".
- "Anyone can start a business in N minutes" or any time-to-result promise.
- Comparisons to named competitors, or statements about another company's product.
- Testimonials or tester quotes without written permission on the ticket.
- That a person is replaced, or that an AI is a person.
- Health, legal, tax or financial advice.
- The product name or any price while its flag in `brand.json` is false.

## Withheld state

When `name_approved` is false the blocks print a neutral `NAME PENDING` marker, never a guess. When `price_approved` is false the counter block refuses currency symbols and the QC gate fails any frame with a price.

## Machine-readable (read by `mb lint-copy`, `build.py` and the QC gate)

`price_patterns` apply while `price_approved` is false and always in block defaults. `banned_phrases` and `banned_patterns` apply always. The withheld names are `name`, `product_name` and `name_candidates` in `brand.json`.

```json
{
  "banned_phrases": [
    "guaranteed",
    "make money",
    "get rich",
    "passive income",
    "10x",
    "game-changer",
    "game changer",
    "revolutionize",
    "disrupt",
    "this changes everything",
    "stay tuned",
    "like and follow",
    "number one",
    "#1",
    "best in",
    "top rated",
    "results",
    "earn",
    "income",
    "revenue",
    "profit"
  ],
  "banned_patterns": [
    "\\b\\d+\\s?%\\s?(off|more|growth|roi)\\b"
  ],
  "blocked_while_flag_false": {
    "name_approved": [
      "{brand.name}",
      "{brand.product_name}"
    ],
    "price_approved": [
      "any currency amount"
    ]
  },
  "price_patterns": [
    "[$€£¥]\\s?\\d",
    "\\d\\s?(usd|dollars|bucks)\\b",
    "\\b\\d[\\d,.]*\\s?(per|a|/)\\s?(month|mo|year|yr|seat|user)\\b"
  ]
}
```

exec
/bin/zsh -lc "rg -n -i 'caption.only|one.caption|single.caption|caption.change|caption.edit|5 min|300 s|timed.review' 01-plan/{SPEC,RUBRIC}.md 03-pipelines/cut 03-pipelines/qc 07-outputs/acceptance-01/day01/{change-request*,v1/inputs.json,v2/inputs.json} 08-audit/reviews/P06-{brief,sol,fixes}.md | cut -c1-500
rg -n 'def .*revis|def .*note|caption|restore the word' 03-pipelines/cut/{cli,run,review}.py | head -120
ls -1 assets/renders/day-01
jq -cr 'select((.rubric // [])|index(\"D8\"))|del(.files)' 08-audit/acceptance-01/decisions.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
01-plan/RUBRIC.md:77:| D8 | 3 | Review pack complete: all files in SPEC 3.4 P4. `review.html` runs offline and lets a reviewer replay 2 s either side of each cut, see IG and TikTok overlay crops, read the nine rules, and enter "restore the word at 00:12". A change request produces `v2` in 10 minutes or less (a one-caption change in 5 or less), v1 stays intact, and the v1 approval fails on v2. Unfamiliar-reviewer test: proof shot, rights line and both captions found in 90 s or less (timed record)
01-plan/RUBRIC.md:151:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached without those records; that is inte
01-plan/SPEC.md:82:| Raw footage to review-ready pack | 25 minutes or less, unattended, for 6 minutes of raw footage |
01-plan/SPEC.md:83:| Plain-language revision note to new version | 10 minutes or less. A one-caption change plus both previews: 5 minutes or less |
01-plan/SPEC.md:244:**P5 `product` (sales film).** Path A, no speaker: `npx hyperframes@0.9.70 capture <demo-url>` and `agent-browser` read the real product (ZAB-39 demo first). Opus recreates the UI as HTML with our tokens and labels it "simplified". Path B, speaker: about 5 minutes of messy phone footage through P4 steps 1-7; the speaker is the hook and cut-backs. Output a 45-75 s 16:9 film, a 15-30 s 9:16 cutdown, a 1:1 render, `scenes.json` (editable scene sources), `fidelity.md` (every show
08-audit/reviews/P06-sol.md:1628:    82	| Raw footage to review-ready pack | 25 minutes or less, unattended, for 6 minutes of raw footage |
08-audit/reviews/P06-sol.md:1629:    83	| Plain-language revision note to new version | 10 minutes or less. A one-caption change plus both previews: 5 minutes or less |
08-audit/reviews/P06-sol.md:1790:   244	**P5 `product` (sales film).** Path A, no speaker: `npx hyperframes@0.9.70 capture <demo-url>` and `agent-browser` read the real product (ZAB-39 demo first). Opus recreates the UI as HTML with our tokens and labels it "simplified". Path B, speaker: about 5 minutes of messy phone footage through P4 steps 1-7; the speaker is the hook and cut-backs. Output a 45-75 s 16:9 film, a 15-30 s 9:16 cutdown, a 1:1 render, `scenes.json` (editable scene sources), `fide
08-audit/reviews/P06-sol.md:2120:    77	| D8 | 3 | Review pack complete: all files in SPEC 3.4 P4. `review.html` runs offline and lets a reviewer replay 2 s either side of each cut, see IG and TikTok overlay crops, read the nine rules, and enter "restore the word at 00:12". A change request produces `v2` in 10 minutes or less (a one-caption change in 5 or less), v1 stays intact, and the v1 approval fails on v2. Unfamiliar-reviewer test: proof shot, rights line and both captions found in 90 s or 
08-audit/reviews/P06-sol.md:2194:   151	Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached without those rec
08-audit/reviews/P06-sol.md:3282:01-plan/RUBRIC.md:77:| D8 | 3 | Review pack complete: all files in SPEC 3.4 P4. `review.html` runs offline and lets a reviewer replay 2 s either side of each cut, see IG and TikTok overlay crops, read the nine rules, and enter "restore the word at 00:12". A change request produces `v2` in 10 minutes or less (a one-caption change in 5 or less), v1 stays intact, and the v1 approval fails on v2. Unfamiliar-reviewer test: proof shot, rights line and both captions fou
08-audit/reviews/P06-sol.md:3285:01-plan/RUBRIC.md:151:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached wi
08-audit/reviews/P06-sol.md:3292:01-plan/SPEC.md:244:**P5 `product` (sales film).** Path A, no speaker: `npx hyperframes@0.9.70 capture <demo-url>` and `agent-browser` read the real product (ZAB-39 demo first). Opus recreates the UI as HTML with our tokens and labels it "simplified". Path B, speaker: about 5 minutes of messy phone footage through P4 steps 1-7; the speaker is the hook and cut-backs. Output a 45-75 s 16:9 film, a 15-30 s 9:16 cutdown, a 1:1 render, `scenes.json` (editable scene so
08-audit/reviews/P06-sol.md:3681:**P5 `product` (sales film).** Path A, no speaker: `npx hyperframes@0.9.70 capture <demo-url>` and `agent-browser` read the real product (ZAB-39 demo first). Opus recreates the UI as HTML with our tokens and labels it "simplified". Path B, speaker: about 5 minutes of messy phone footage through P4 steps 1-7; the speaker is the hook and cut-backs. Output a 45-75 s 16:9 film, a 15-30 s 9:16 cutdown, a 1:1 render, `scenes.json` (editable scene sources), `fidelity.md
08-audit/reviews/P06-sol.md:8038:08-audit/reviews/P06-sol.md:2194:   151	Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark ca
08-audit/reviews/P06-sol.md:8050:08-audit/reviews/P06-sol.md:3285:01-plan/RUBRIC.md:151:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine.
08-audit/reviews/P06-sol.md:8093:08-audit/reviews/P05-sol.md:2580:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be
08-audit/reviews/P06-sol.md:8114:08-audit/reviews/P02-sol.md:1483:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be
08-audit/reviews/P06-sol.md:8116:08-audit/reviews/P02-sol.md:2472:01-plan/RUBRIC.md:151:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine.
08-audit/reviews/P06-sol.md:8123:08-audit/reviews/P07-sol.md:2023:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be
08-audit/reviews/P06-sol.md:8132:08-audit/reviews/P12-sol.md:1392:01-plan/RUBRIC.md:151:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine.
08-audit/reviews/P06-sol.md:8139:08-audit/reviews/P10-sol.md:3375:151:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark canno
08-audit/reviews/P06-sol.md:8149:08-audit/reviews/P10-sol.md:6550:01-plan/RUBRIC.md:151:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine.
08-audit/reviews/P06-sol.md:8160:08-audit/reviews/P01-sol.md:1410:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be
08-audit/reviews/P06-sol.md: binary file matches (found "\0" byte around offset 690587)
03-pipelines/cut/cli.py:7:SUMMARY = "cut pipeline: footage to a QC'd review pack (cut, captions, QC, review page), revisions, replay, footage swap"
03-pipelines/cut/cli.py:37:def cmd_revise(a) -> int:
03-pipelines/cut/cli.py:119:    p.add_argument("--note", required=True, help="e.g. 'restore the word at 00:12', 'use L3-t2', 'hook: <text>'")
03-pipelines/cut/review.py:34:def caption_union(qc: dict) -> list[int] | None:
03-pipelines/cut/review.py:36:    for f in qc.get("caption_frames") or []:
03-pipelines/cut/review.py:54:    if "captions.wer" in tot and "captions.offset" in tot:
03-pipelines/cut/review.py:55:        cap_facts = f"Word error {tot['captions.wer']['value']}; offset {tot['captions.offset']['value']}."
03-pipelines/cut/review.py:56:    bbox = caption_union(qc)
03-pipelines/cut/review.py:68:    open_items.append("Reviewer test: a person finds the proof shot, rights line and captions on this page in 90 seconds or less (HUMAN, timed by a person).")
03-pipelines/cut/review.py:72:                 f"{len(edl['cuts'])} cuts, all on the 30 fps grid. Start with the rights line, then the proof shot, then the captions."),
03-pipelines/cut/review.py:75:        "cues": cues, "phrases": pk.phrases(cues), "captionFacts": cap_facts,
03-pipelines/cut/review.py:79:                  "caption_band": zones["adopted"]["caption_band"]},
03-pipelines/cut/review.py:80:        "caption_bbox": bbox,
03-pipelines/cut/review.py:88:        "files": ["final-9x16.mp4", "proxy-480.mp4", "original-excerpts-360.mp4", "excerpts.json", "caption-schedule.json", "cover.png", "proof-shot.png", "captions.vtt", "caption-ig.txt", "caption-tiktok.txt",
03-pipelines/cut/run.py:42:              "cover.png", "proxy-480.mp4", "captions.vtt", "caption-ig.txt", "caption-tiktok.txt", "post-checklist.md",
03-pipelines/cut/run.py:43:              "review.html", "final-9x16.mp4", "original-excerpts-360.mp4", "excerpts.json", "caption-schedule.json"]
03-pipelines/cut/run.py:124:def parse_note(note: str) -> dict:
03-pipelines/cut/run.py:125:    """A plain request to overrides. Understood: 'restore the word at MM:SS' (the removed word or pause nearest that output
03-pipelines/cut/run.py:264:def produce(day, version: int, *, root: Path | None = None, base: dict | None = None, note: str | None = None,
03-pipelines/cut/run.py:289:def _produce(day, version: int, root: Path, pack_dir: Path, base: dict | None, note: str | None, overrides: dict | None, ask: bool) -> dict:
03-pipelines/cut/run.py:366:        shutil.copyfile(work / "caption-schedule.json", pack_dir / "caption-schedule.json")
03-pipelines/cut/run.py:382:        say("proxy, cover, proof shot, captions")
03-pipelines/cut/run.py:388:        cues = edlmod.caption_cues(edl)
03-pipelines/cut/run.py:389:        atomic.atomic_write_text(pack_dir / "captions.vtt", pk.vtt_file(cues))
03-pipelines/cut/run.py:391:        atomic.atomic_write_text(pack_dir / "caption-ig.txt", ig)
03-pipelines/cut/run.py:392:        atomic.atomic_write_text(pack_dir / "caption-tiktok.txt", tt)
03-pipelines/cut/run.py:452:def revise(day, note: str, *, root: Path | None = None, pick: list[str] | None = None, hook: str | None = None,
03-pipelines/cut/run.py:478:            raise cm.CutError("the note changes nothing the engine understands. Try: 'restore the word at 00:12', 'use L3-t2', 'hook: ...'.")
_cache
recovery
seeded
v1
v2
v3
{"carrier":"decisions","digest":"39b484d9dc76","how":"reply exactly `approve 39b484d9dc76` in the card thread (#agent-inbox)","id":"D8-timed-review","kind":"outstanding","reason":"no recorded decision","rubric":["D8"],"state":"outstanding","what":"A person who did not build the pack finds the proof shot, the rights line and both captions in review.html in 90 seconds or less, timed by a second person.","who":["devin","alex","meagan"]}

exec
/bin/zsh -lc "rg --files --hidden --no-ignore data | rg -i 'event|day.?log'
cat assets/raw/day-01/script.json
ls 07-outputs/acceptance-01/day01/v1
jq '{script:(.script.lines|length), picks: .picked_takes}' 07-outputs/acceptance-01/day01/v2/inputs.json
cat assets/generated/broll-01/jev-frames.json
ls -a assets/product-work/qc/planted
python3 -B -c 'from pathlib import Path;from hashlib import sha256;import json
b=Path(\"07-outputs/acceptance-01/day01\")
for d in (b/\"v1\",b/\"v2\"):
 m=json.loads((d/\"manifest.json\").read_text());print(d,sum(1 for a in m[\"outputs\"] if sha256((d/a[\"path\"]).read_bytes()).hexdigest()==a[\"sha256\"]),\"of\",len(m[\"outputs\"]))
for p in sorted((b/\"v1\").glob(\"*.txt\")):print(p.name, p.read_text().strip())'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
data/events.jsonl
{
  "schema": "script-v1",
  "day": 1,
  "title": "Day 1: nothing works yet",
  "pillar": "story beat",
  "evidence_ref": "engine pipelines lint and engine doctor output on the build machine (replayed on screen)",
  "hook": "Nothing works *yet*. We start anyway.",
  "ending": {
    "type": "question",
    "line": "L7"
  },
  "lines": [
    {
      "id": "L1",
      "text": "Nothing works yet. We start anyway.",
      "role": "hook"
    },
    {
      "id": "L2",
      "text": "Three friends. One company. We do not have a name yet.",
      "role": "beat"
    },
    {
      "id": "L3",
      "text": "We are building it in public, one short video every day.",
      "role": "beat"
    },
    {
      "id": "L4",
      "text": "This screen is our engine checking itself.",
      "role": "beat"
    },
    {
      "id": "L5",
      "text": "Every line you see is real output from this machine.",
      "role": "beat"
    },
    {
      "id": "L6",
      "text": "Today the plan is simple. Run every check, then fix whatever breaks.",
      "role": "beat"
    },
    {
      "id": "L7",
      "text": "What should we build next?",
      "role": "ending"
    }
  ],
  "shots": [
    "Rehearsal: terminal replay of real engine output; replace with the phone shot list from P3 when a person films."
  ]
}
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
{
  "script": 7,
  "picks": {
    "L1-t2": {
      "align": {
        "coverage": 1.0,
        "extra": [],
        "fillers": [],
        "items": [
          {
            "h": 0,
            "i": 0,
            "kind": "equal",
            "script": "Nothing"
          },
          {
            "h": 1,
            "i": 1,
            "kind": "equal",
            "script": "works"
          },
          {
            "h": 2,
            "i": 2,
            "kind": "equal",
            "script": "yet."
          },
          {
            "h": 3,
            "i": 3,
            "kind": "equal",
            "script": "We"
          },
          {
            "h": 4,
            "i": 4,
            "kind": "equal",
            "script": "start"
          },
          {
            "h": 5,
            "i": 5,
            "kind": "equal",
            "script": "anyway."
          }
        ],
        "other_extra": [],
        "subs": 0,
        "unheard": 0
      },
      "e": 27.991,
      "id": "L1-t2",
      "line": "L1",
      "mean_p": 0.0,
      "s": 25.87,
      "script": [
        "Nothing",
        "works",
        "yet.",
        "We",
        "start",
        "anyway."
      ],
      "words": [
        {
          "chunk": 3,
          "e": 26.16,
          "s": 25.87,
          "w": "Nothing"
        },
        {
          "chunk": 3,
          "e": 26.44,
          "s": 26.22,
          "w": "works"
        },
        {
          "chunk": 3,
          "e": 26.77,
          "s": 26.5,
          "w": "yet."
        },
        {
          "chunk": 3,
          "e": 27.23,
          "s": 27.045,
          "w": "We"
        },
        {
          "chunk": 3,
          "e": 27.44,
          "s": 27.22,
          "w": "start"
        },
        {
          "chunk": 3,
          "e": 27.991,
          "s": 27.58,
          "w": "anyway."
        }
      ]
    },
    "L2-t3": {
      "align": {
        "coverage": 1.0,
        "extra": [],
        "fillers": [],
        "items": [
          {
            "h": 0,
            "i": 0,
            "kind": "equal",
            "script": "Three"
          },
          {
            "h": 1,
            "i": 1,
            "kind": "equal",
            "script": "friends."
          },
          {
            "h": 2,
            "i": 2,
            "kind": "equal",
            "script": "One"
          },
          {
            "h": 3,
            "i": 3,
            "kind": "equal",
            "script": "company."
          },
          {
            "h": 4,
            "i": 4,
            "kind": "equal",
            "script": "We"
          },
          {
            "h": 5,
            "i": 5,
            "kind": "equal",
            "script": "do"
          },
          {
            "h": 6,
            "i": 6,
            "kind": "equal",
            "script": "not"
          },
          {
            "h": 7,
            "i": 7,
            "kind": "equal",
            "script": "have"
          },
          {
            "h": 8,
            "i": 8,
            "kind": "equal",
            "script": "a"
          },
          {
            "h": 9,
            "i": 9,
            "kind": "equal",
            "script": "name"
          },
          {
            "h": 10,
            "i": 10,
            "kind": "equal",
            "script": "yet."
          }
        ],
        "other_extra": [],
        "subs": 0,
        "unheard": 0
      },
      "e": 63.62,
      "id": "L2-t3",
      "line": "L2",
      "mean_p": 0.0,
      "s": 59.83,
      "script": [
        "Three",
        "friends.",
        "One",
        "company.",
        "We",
        "do",
        "not",
        "have",
        "a",
        "name",
        "yet."
      ],
      "words": [
        {
          "chunk": 7,
          "e": 60.08,
          "s": 59.83,
          "w": "Three"
        },
        {
          "chunk": 7,
          "e": 60.56,
          "s": 60.12,
          "w": "friends."
        },
        {
          "chunk": 7,
          "e": 61.04,
          "s": 60.82,
          "w": "One"
        },
        {
          "chunk": 7,
          "e": 61.61,
          "s": 61.12,
          "w": "company."
        },
        {
          "chunk": 7,
          "e": 61.94,
          "s": 61.853,
          "w": "We"
        },
        {
          "chunk": 7,
          "e": 62.16,
          "s": 62.02,
          "w": "do"
        },
        {
          "chunk": 7,
          "e": 62.68,
          "s": 62.401,
          "w": "not"
        },
        {
          "chunk": 7,
          "e": 63.02,
          "s": 62.85,
          "w": "have"
        },
        {
          "chunk": 7,
          "e": 63.1,
          "s": 63.08,
          "w": "a"
        },
        {
          "chunk": 7,
          "e": 63.32,
          "s": 63.16,
          "w": "name"
        },
        {
          "chunk": 7,
          "e": 63.62,
          "s": 63.38,
          "w": "yet."
        }
      ]
    },
    "L3-t3": {
      "align": {
        "coverage": 1.0,
        "extra": [
          {
            "h": 6,
            "w": "Ah."
          }
        ],
        "fillers": [
          {
            "h": 6,
            "w": "Ah."
          }
        ],
        "items": [
          {
            "h": 0,
            "i": 0,
            "kind": "equal",
            "script": "We"
          },
          {
            "h": 1,
            "i": 1,
            "kind": "equal",
            "script": "are"
          },
          {
            "h": 2,
            "i": 2,
            "kind": "equal",
            "script": "building"
          },
          {
            "h": 3,
            "i": 3,
            "kind": "equal",
            "script": "it"
          },
          {
            "h": 4,
            "i": 4,
            "kind": "equal",
            "script": "in"
          },
          {
            "h": 5,
            "i": 5,
            "kind": "equal",
            "script": "public,"
          },
          {
            "h": 7,
            "i": 6,
            "kind": "equal",
            "script": "one"
          },
          {
            "h": 8,
            "i": 7,
            "kind": "equal",
            "script": "short"
          },
          {
            "h": 9,
            "i": 8,
            "kind": "equal",
            "script": "video"
          },
          {
            "h": 10,
            "i": 9,
            "kind": "equal",
            "script": "every"
          },
          {
            "h": 11,
            "i": 10,
            "kind": "equal",
            "script": "day."
          }
        ],
        "other_extra": [],
        "subs": 0,
        "unheard": 0
      },
      "e": 96.72,
      "id": "L3-t3",
      "line": "L3",
      "mean_p": 0.0,
      "s": 92.892,
      "script": [
        "We",
        "are",
        "building",
        "it",
        "in",
        "public,",
        "one",
        "short",
        "video",
        "every",
        "day."
      ],
      "words": [
        {
          "chunk": 11,
          "e": 92.98,
          "s": 92.892,
          "w": "We"
        },
        {
          "chunk": 11,
          "e": 93.14,
          "s": 93.06,
          "w": "are"
        },
        {
          "chunk": 11,
          "e": 93.5,
          "s": 93.2,
          "w": "building"
        },
        {
          "chunk": 11,
          "e": 93.62,
          "s": 93.56,
          "w": "it"
        },
        {
          "chunk": 11,
          "e": 93.72,
          "s": 93.68,
          "w": "in"
        },
        {
          "chunk": 11,
          "e": 94.17,
          "s": 93.82,
          "w": "public."
        },
        {
          "chunk": 11,
          "e": 94.9,
          "s": 94.78,
          "w": "Ah."
        },
        {
          "chunk": 11,
          "e": 95.44,
          "s": 95.24,
          "w": "One"
        },
        {
          "chunk": 11,
          "e": 95.76,
          "s": 95.52,
          "w": "short"
        },
        {
          "chunk": 11,
          "e": 96.08,
          "s": 95.78,
          "w": "video"
        },
        {
          "chunk": 11,
          "e": 96.36,
          "s": 96.2,
          "w": "every"
        },
        {
          "chunk": 11,
          "e": 96.72,
          "s": 96.42,
          "w": "day."
        }
      ]
    },
    "L4-t3": {
      "align": {
        "coverage": 1.0,
        "extra": [],
        "fillers": [],
        "items": [
          {
            "h": 0,
            "i": 0,
            "kind": "equal",
            "script": "This"
          },
          {
            "h": 1,
            "i": 1,
            "kind": "equal",
            "script": "screen"
          },
          {
            "h": 2,
            "i": 2,
            "kind": "equal",
            "script": "is"
          },
          {
            "h": 3,
            "i": 3,
            "kind": "equal",
            "script": "our"
          },
          {
            "h": 4,
            "i": 4,
            "kind": "equal",
            "script": "engine"
          },
          {
            "h": 5,
            "i": 5,
            "kind": "equal",
            "script": "checking"
          },
          {
            "h": 6,
            "i": 6,
            "kind": "equal",
            "script": "itself."
          }
        ],
        "other_extra": [],
        "subs": 0,
        "unheard": 0
      },
      "e": 128.76,
      "id": "L4-t3",
      "line": "L4",
      "mean_p": 0.0,
      "s": 126.772,
      "script": [
        "This",
        "screen",
        "is",
        "our",
        "engine",
        "checking",
        "itself."
      ],
      "words": [
        {
          "chunk": 15,
          "e": 127.0,
          "s": 126.772,
          "w": "This"
        },
        {
          "chunk": 15,
          "e": 127.22,
          "s": 126.96,
          "w": "screen"
        },
        {
          "chunk": 15,
          "e": 127.36,
          "s": 127.3,
          "w": "is"
        },
        {
          "chunk": 15,
          "e": 127.52,
          "s": 127.44,
          "w": "our"
        },
        {
          "chunk": 15,
          "e": 127.84,
          "s": 127.6,
          "w": "engine"
        },
        {
          "chunk": 15,
          "e": 128.24,
          "s": 127.9,
          "w": "checking"
        },
        {
          "chunk": 15,
          "e": 128.76,
          "s": 128.34,
          "w": "itself."
        }
      ]
    },
    "L5-t3": {
      "align": {
        "coverage": 1.0,
        "extra": [],
        "fillers": [],
        "items": [
          {
            "h": 0,
            "i": 0,
            "kind": "equal",
            "script": "Every"
          },
          {
            "h": 1,
            "i": 1,
            "kind": "equal",
            "script": "line"
          },
          {
            "h": 2,
            "i": 2,
            "kind": "equal",
            "script": "you"
          },
          {
            "h": 3,
            "i": 3,
            "kind": "equal",
            "script": "see"
          },
          {
            "h": 4,
            "i": 4,
            "kind": "equal",
            "script": "is"
          },
          {
            "h": 5,
            "i": 5,
            "kind": "equal",
            "script": "real"
          },
          {
            "h": 6,
            "i": 6,
            "kind": "equal",
            "script": "output"
          },
          {
            "h": 7,
            "i": 7,
            "kind": "equal",
            "script": "from"
          },
          {
            "h": 8,
            "i": 8,
            "kind": "equal",
            "script": "this"
          },
          {
            "h": 9,
            "i": 9,
            "kind": "equal",
            "script": "machine."
          }
        ],
        "other_extra": [],
        "subs": 0,
        "unheard": 0
      },
      "e": 150.107,
      "id": "L5-t3",
      "line": "L5",
      "mean_p": 0.0,
      "s": 147.546,
      "script": [
        "Every",
        "line",
        "you",
        "see",
        "is",
        "real",
        "output",
        "from",
        "this",
        "machine."
      ],
      "words": [
        {
          "chunk": 18,
          "e": 147.77,
          "s": 147.546,
          "w": "Every"
        },
        {
          "chunk": 18,
          "e": 148.01,
          "s": 147.83,
          "w": "line"
        },
        {
          "chunk": 18,
          "e": 148.15,
          "s": 148.07,
          "w": "you"
        },
        {
          "chunk": 18,
          "e": 148.35,
          "s": 148.23,
          "w": "see"
        },
        {
          "chunk": 18,
          "e": 148.51,
          "s": 148.45,
          "w": "is"
        },
        {
          "chunk": 18,
          "e": 148.77,
          "s": 148.55,
          "w": "real"
        },
        {
          "chunk": 18,
          "e": 149.18,
          "s": 148.85,
          "w": "output"
        },
        {
          "chunk": 18,
          "e": 149.33,
          "s": 149.23,
          "w": "from"
        },
        {
          "chunk": 18,
          "e": 149.54,
          "s": 149.39,
          "w": "this"
        },
        {
          "chunk": 18,
          "e": 150.107,
          "s": 149.55,
          "w": "machine."
        }
      ]
    },
    "L6-t3": {
      "align": {
        "coverage": 1.0,
        "extra": [],
        "fillers": [],
        "items": [
          {
            "h": 0,
            "i": 0,
            "kind": "equal",
            "script": "Today"
          },
          {
            "h": 1,
            "i": 1,
            "kind": "equal",
            "script": "the"
          },
          {
            "h": 2,
            "i": 2,
            "kind": "equal",
            "script": "plan"
          },
          {
            "h": 3,
            "i": 3,
            "kind": "equal",
            "script": "is"
          },
          {
            "h": 4,
            "i": 4,
            "kind": "equal",
            "script": "simple."
          },
          {
            "h": 5,
            "i": 5,
            "kind": "equal",
            "script": "Run"
          },
          {
            "h": 6,
            "i": 6,
            "kind": "equal",
            "script": "every"
          },
          {
            "h": 7,
            "i": 7,
            "kind": "equal",
            "script": "check,"
          },
          {
            "h": 8,
            "i": 8,
            "kind": "equal",
            "script": "then"
          },
          {
            "h": 9,
            "i": 9,
            "kind": "equal",
            "script": "fix"
          },
          {
            "h": 10,
            "i": 10,
            "kind": "equal",
            "script": "whatever"
          },
          {
            "h": 11,
            "i": 11,
            "kind": "equal",
            "script": "breaks."
          }
        ],
        "other_extra": [],
        "subs": 0,
        "unheard": 0
      },
      "e": 185.95,
      "id": "L6-t3",
      "line": "L6",
      "mean_p": 0.0,
      "s": 182.02,
      "script": [
        "Today",
        "the",
        "plan",
        "is",
        "simple.",
        "Run",
        "every",
        "check,",
        "then",
        "fix",
        "whatever",
        "breaks."
      ],
      "words": [
        {
          "chunk": 22,
          "e": 182.29,
          "s": 182.02,
          "w": "Today"
        },
        {
          "chunk": 22,
          "e": 182.45,
          "s": 182.35,
          "w": "the"
        },
        {
          "chunk": 22,
          "e": 182.69,
          "s": 182.48,
          "w": "plan"
        },
        {
          "chunk": 22,
          "e": 182.83,
          "s": 182.77,
          "w": "is"
        },
        {
          "chunk": 22,
          "e": 183.28,
          "s": 182.89,
          "w": "simple."
        },
        {
          "chunk": 22,
          "e": 183.65,
          "s": 183.51,
          "w": "Run"
        },
        {
          "chunk": 22,
          "e": 183.95,
          "s": 183.79,
          "w": "every"
        },
        {
          "chunk": 22,
          "e": 184.31,
          "s": 184.05,
          "w": "check."
        },
        {
          "chunk": 22,
          "e": 184.82,
          "s": 184.603,
          "w": "Then"
        },
        {
          "chunk": 22,
          "e": 185.01,
          "s": 184.85,
          "w": "fix"
        },
        {
          "chunk": 22,
          "e": 185.41,
          "s": 185.11,
          "w": "whatever"
        },
        {
          "chunk": 22,
          "e": 185.95,
          "s": 185.49,
          "w": "breaks."
        }
      ]
    },
    "L7-t1": {
      "align": {
        "coverage": 1.0,
        "extra": [],
        "fillers": [],
        "items": [
          {
            "h": 0,
            "i": 0,
            "kind": "equal",
            "script": "What"
          },
          {
            "h": 1,
            "i": 1,
            "kind": "equal",
            "script": "should"
          },
          {
            "h": 2,
            "i": 2,
            "kind": "equal",
            "script": "we"
          },
          {
            "h": 3,
            "i": 3,
            "kind": "equal",
            "script": "build"
          },
          {
            "h": 4,
            "i": 4,
            "kind": "equal",
            "script": "next?"
          }
        ],
        "other_extra": [],
        "subs": 0,
        "unheard": 0
      },
      "e": 192.24,
      "id": "L7-t1",
      "line": "L7",
      "mean_p": 0.0,
      "s": 191.004,
      "script": [
        "What",
        "should",
        "we",
        "build",
        "next?"
      ],
      "words": [
        {
          "chunk": 23,
          "e": 191.15,
          "s": 191.004,
          "w": "What"
        },
        {
          "chunk": 23,
          "e": 191.39,
          "s": 191.23,
          "w": "should"
        },
        {
          "chunk": 23,
          "e": 191.49,
          "s": 191.43,
          "w": "we"
        },
        {
          "chunk": 23,
          "e": 191.75,
          "s": 191.57,
          "w": "build"
        },
        {
          "chunk": 23,
          "e": 192.24,
          "s": 191.83,
          "w": "next?"
        }
      ]
    }
  }
}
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
.
..
brand-planted
clean-ocr
planted-ocr
planted-proj
planted.mp4
07-outputs/acceptance-01/day01/v1 19 of 19
07-outputs/acceptance-01/day01/v2 19 of 19
caption-ig.txt Nothing works yet. We start anyway.

Day 1 of 66. Three friends, one company, one short video every day.

What should we build next?

#buildinpublic #startup #ai

(AI label on: synthetic voice.)
caption-tiktok.txt Nothing works yet. We start anyway. Day 1 of 66. What should we build next? #buildinpublic #ai (AI label on)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "jq '.cuts,.spans' 07-outputs/acceptance-01/day01/v1/excerpts.json | head -100
rg -n '(<script|<video|function safe|function xToSrc|function srcToX|function seekBoth|proof-shot|\\.json\\\")' 07-outputs/acceptance-01/day01/v1/review.html | cut -c1-280 | head -80
sed -n '124,161p;452,520p' 03-pipelines/cut/run.py
ls -1 assets/product-work/qc" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
[
  {
    "after": {
      "src_e": 61.7,
      "src_s": 59.7,
      "x_s": 2.0
    },
    "before": {
      "src_e": 28.1,
      "src_s": 26.1,
      "x_s": 0.0
    },
    "n": 0
  },
  {
    "after": {
      "src_e": 80.9,
      "src_s": 78.9,
      "x_s": 6.0
    },
    "before": {
      "src_e": 63.733333,
      "src_s": 61.733333,
      "x_s": 4.0
    },
    "n": 1
  },
  {
    "after": {
      "src_e": 128.666667,
      "src_s": 126.666667,
      "x_s": 9.4
    },
    "before": {
      "src_e": 82.3,
      "src_s": 80.3,
      "x_s": 7.4
    },
    "n": 2
  },
  {
    "after": {
      "src_e": 149.433333,
      "src_s": 147.433333,
      "x_s": 11.6
    },
    "before": {
      "src_e": 128.866667,
      "src_s": 126.866667,
      "x_s": 9.6
    },
    "n": 3
  },
  {
    "after": {
      "src_e": 183.9,
      "src_s": 181.9,
      "x_s": 14.4
    },
    "before": {
      "src_e": 150.233333,
      "src_s": 148.233333,
      "x_s": 12.4
    },
    "n": 4
  },
  {
    "after": {
      "src_e": 192.9,
      "src_s": 190.9,
      "x_s": 18.4
    },
    "before": {
      "src_e": 186.066667,
      "src_s": 184.066667,
      "x_s": 16.4
    },
    "n": 5
  }
]
null
125:    <div><img id="proofImg" src="proof-shot.png" alt="The proof shot: a frame where real engine output is on screen"></div>
148:        <video id="vOrig" src="original-excerpts-360.mp4" controls preload="metadata" playsinline muted></video>
152:        <video id="vCut" src="proxy-480.mp4" controls preload="metadata" playsinline></video>
218:<script id="data" type="application/json">{"day": 1, "day2": "01", "version": 1, "title": "Day 1: nothing works yet", "lede": "21.9 seconds, cut from 215 seconds of footage. 6 cuts, all on the 30 fps grid. Start with the rights line, then the proof shot, then the captions.", 
219:<script>
262:function srcToX(t){for(var i=0;i<IV.length;i++){var v=IV[i];if(t>=v.src_s-1e-6&&t<=v.src_e+1e-6)return v.x_s+(t-v.src_s)}return null}
263:function xToSrc(x){for(var i=IV.length-1;i>=0;i--){var v=IV[i];if(x>=v.x_s-1e-6)return v.src_s+(x-v.x_s)}return 0}
264:function safe(v,t){try{v.currentTime=Math.max(0,t)}catch(e){}}
267:function seekBoth(t,play){t=Math.max(0,Math.min(D.duration-0.05,t));safe(vC,t);var ok=seekOrig(outToSrc(t));clocks();if(play){stopAt=null;vC.play();if(ok)vO.play()}}
327: var a=document.createElement("a");a.href=URL.createObjectURL(new Blob([JSON.stringify(doc,null,2)],{type:"application/json"}));a.download="tick-reminder-day"+D.day2+"-v"+D.version+".json";document.body.appendChild(a);a.click();a.remove();$("tickMsg").textContent="Saved for y
def parse_note(note: str) -> dict:
    """A plain request to overrides. Understood: 'restore the word at MM:SS' (the removed word or pause nearest that output
    time), 'hook: <text>', 'use L3-t2' (take swap)."""
    o: dict = {"restore_at": [], "picks": {}, "decisions": []}
    for m in re.finditer(r"restore[^0-9]{0,40}(\d{1,2}):(\d{2})", note, re.I):
        o["restore_at"].append(int(m.group(1)) * 60 + int(m.group(2)))
    for m in re.finditer(r"\buse\s+(L\d+)-(t\d+)", note, re.I):
        o["picks"][m.group(1).upper()] = f"{m.group(1).upper()}-{m.group(2).lower()}"
    for m in re.finditer(r"\bdecide\s+(L\d+-t\d+)\s*:\s*(\w[\w'-]*)\s*:\s*([^;\n]+)", note, re.I):
        o["decisions"].append({"take": m.group(1), "word": m.group(2).lower(), "reason": m.group(3).strip()})
    m = re.search(r"hook\s*:\s*(.+)$", note, re.I)
    if m:
        o["hook"] = m.group(1).strip()
    return o


def parse_decide(items: list[str] | None) -> list[dict]:
    """`--decide TAKE:WORD:REASON` to editor decisions. A content word that is not in the script leaves the cut only with one."""
    out = []
    for it in items or []:
        parts = it.split(":", 2)
        if len(parts) != 3 or not parts[2].strip() or not parts[1].strip() or not re.fullmatch(r"L\d+-t\d+", parts[0].strip(), re.I):
            raise cm.CutError(f"--decide wants TAKE:WORD:REASON (for example L3-t2:basically:an unscripted aside), got {it!r}")
        out.append({"take": parts[0].strip().upper().replace("-T", "-t"), "word": tk.squash(parts[1]), "reason": parts[2].strip()})
    return out


def resolve_restore(base_edl: dict, at_s: list[float]) -> list[dict]:
    """Output seconds in the base cut to the removed stretch nearest each: [{at, src_s, what, why}]."""
    out = []
    rm = {round(r["src_s"], 3): r for r in base_edl["removed"]}
    for t in at_s:
        best = None
        for c in base_edl["cuts"]:
            r = rm.get(round(c["src_before"], 3))
            if r is None:
                continue
            weight = 0.0 if "filler" in r["why"] else 1.5       # a word beats a trimmed pause at the same distance
def revise(day, note: str, *, root: Path | None = None, pick: list[str] | None = None, hook: str | None = None,
           decide: list[str] | None = None) -> dict:
    root = root or engine_root()
    with day_lock(day, root):
        n = latest_version(day, root)
        if not n:
            raise cm.CutError("there is no version to revise; run `engine cut run` first")
        base_dir = cm.pack_dir(day, n, root)
        base = json.loads((base_dir / "inputs.json").read_text())
        base_edl = json.loads((base_dir / "edl.json").read_text())
        ov = parse_note(note)
        for p in pick or []:
            ln, tid = p.split("=")
            ov["picks"][ln.upper()] = tid
        ov["decisions"] = list(base.get("overrides", {}).get("decisions", [])) + ov["decisions"] + parse_decide(decide)
        if hook:
            ov["hook"] = hook
        resolved = resolve_restore(base_edl, ov.pop("restore_at"))
        ov["restore_src"] = [r["src_s"] for r in resolved] + list(base.get("overrides", {}).get("restore_src", []))
        ov["restored"] = resolved
        for k in ("hook",):
            if k not in ov and base.get("overrides", {}).get(k):
                ov[k] = base["overrides"][k]
        ov["picks"] = {**base.get("overrides", {}).get("picks", {}), **ov["picks"]}
        changed = resolved or ov["picks"] != base.get("overrides", {}).get("picks", {}) or "hook" in ov or ov["decisions"] != base.get("overrides", {}).get("decisions", [])
        if not changed:
            raise cm.CutError("the note changes nothing the engine understands. Try: 'restore the word at 00:12', 'use L3-t2', 'hook: ...'.")
        out = produce(day, n + 1, root=root, base=base, note=note, overrides=ov)
        new_dir = cm.pack_dir(day, n + 1, root)
        atomic.atomic_write_json(cm.day_out_dir(day, root) / f"change-request-v{n + 1}.json", {
            "schema": "change-request-v1", "from_version": n, "to_version": n + 1, "note": note, "resolved": resolved,
            "wall_s": out["wall_s"], "limit_s": 600, "within_limit": out["wall_s"] <= 600,
            "v1_unchanged": verify_pack(base_dir)["ok"], "v1_manifest_sha256": sha256_file(base_dir / "manifest.json"),
            "v2_manifest_sha256": sha256_file(new_dir / "manifest.json")})
        return out


def verify_pack(pack_dir: Path) -> dict:
    """Check a finished pack: every file the manifest lists re-hashed; every pack file covered; qc.json, redactions.json and
    the manifest all about the same final bytes; the privacy tick not forged into a file. A final that is absent because it
    lives on shared storage (it is gitignored) is reported as `final_absent`, not hidden."""
    problems: list[dict] = []
    mp = pack_dir / "manifest.json"
    if not mp.exists():
        return {"ok": False, "checked": 0, "problems": [{"problem": "manifest.json is missing"}], "missing": ["manifest.json"], "final_absent": False}
    rep = mf.verify(mp)
    final_absent = False
    for p in rep.problems:
        if p.get("path") == FINAL and p.get("problem") == "file missing":
            final_absent = True
        else:
            problems.append(p)
    m = json.loads(mp.read_text())
    outs = {Path(e["path"]).name: e for e in m.get("outputs", [])}
    missing = [f for f in PACK_FILES if not (pack_dir / f).exists() and not (f == FINAL and final_absent)]
    uncovered = [f for f in PACK_FILES if f != "manifest.json" and f not in outs]
    problems += [{"kind": "coverage", "path": f, "problem": "pack file is not listed in the manifest outputs"} for f in uncovered]
    fsha = (outs.get(FINAL) or {}).get("sha256")
    def load(name):
        try:
            return json.loads((pack_dir / name).read_text())
        except (OSError, ValueError):
            return None
    qc, red = load("qc.json"), load("redactions.json")
    if qc is None:
        problems.append({"kind": "qc", "problem": "qc.json is unreadable"})
    else:
        if qc.get("sha256") != fsha:
            problems.append({"kind": "qc", "problem": "qc.json was made for different video bytes than the final in the manifest"})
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

exec
/bin/zsh -lc "wc -l data/events.jsonl
head -3 data/events.jsonl | cut -c1-600
ls -1 assets/raw/day-01
ls -1 assets/renders/day-01/recovery
jq -c '{frames:.frames,ocr:.ocr_frames,unmasked:.unmasked_hits,tick:.human_tick}' 07-outputs/acceptance-01/day01/v{1,2}/redactions.json
ls -1 08-audit/acceptance-01/blind
rg --files --hidden --no-ignore 08-audit/acceptance-01/blind | cut -d/ -f3-5 | sort -u | head -40" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
      36 data/events.jsonl
{"actor": "team", "created_at": "2026-11-19T13:36:01.006Z", "data": {"fact_ids": ["D32", "P04"], "model": "claude-sonnet-5-5", "needs_footage": "Film the team around a laptop scrolling the data set, pointing at columns, and talking through how they pick targets.", "prompt_version": "story-miner-v1.0.0 (2026-11-19). Log this line in every manifest the role writes.", "viewer_learns": "You can find a niche by studying which businesses AI engines already recommend and what those businesses do."}, "day": "2026-11-17", "evidence_links": ["https://github.com/ZeroSum-Solutions/zs-agent-business/blob/m
{"actor": "team", "created_at": "2026-11-19T13:36:01.007Z", "data": {"fact_ids": ["P02", "P06"], "model": "claude-sonnet-5-5", "needs_footage": "Film the pull request list on screen, then a quick talking-head of someone explaining what changed in the fix.", "prompt_version": "story-miner-v1.0.0 (2026-11-19). Log this line in every manifest the role writes.", "viewer_learns": "We found our own first measurement was wrong and fixed it the same day."}, "day": "2026-11-19", "evidence_links": ["https://github.com/ZeroSum-Solutions/zs-agent-business/pull/2", "https://github.com/ZeroSum-Solutions/zs-
{"actor": "team", "created_at": "2026-11-19T13:36:01.007Z", "data": {"fact_ids": ["E01"], "model": "claude-sonnet-5-5", "needs_footage": "Screen-record the review list on a laptop, then film a person ticking off the 14 findings one by one.", "prompt_version": "story-miner-v1.0.0 (2026-11-19). Log this line in every manifest the role writes.", "viewer_learns": "An AI reviewer found 14 problems in our code, and checking each one showed all were real."}, "day": "2026-11-19", "evidence_links": [], "happened_at": "2026-11-19T00:00:00Z", "human_note": "human: build record `marketing-engine/08-audit/
ground-truth.json
rehearsal-audio.wav
rehearsal-session.mp4
script.json
source.json
terminal-capture.json
out
work
{"frames":44,"ocr":44,"unmasked":0,"tick":null}
{"frames":44,"ocr":44,"unmasked":0,"tick":null}
aeo
calibration.json
digest
email
script
still
summary.json
video
blind/calibration.json
blind/digest/digest-2026-W47
blind/digest/digest-2026-W47-r2
blind/digest/digest-2026-W47-r3
blind/digest/digest-2026-W47-r4
blind/script/day1-who-we-are
blind/script/verdicts.json
blind/summary.json

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import runpy,subprocess,os,re,json,struct,zlib,sys
from pathlib import Path as P
from concurrent.futures import ThreadPoolExecutor
g=runpy.run_path(\"06-templates/motion/_tools/hg7.py\")
base=P(\"07-outputs/acceptance-01\"); br=P(\"05-brand/brand.json\"); policy=g[\"load_policy\"](br); planted=P(\"assets/product-work/qc/planted\"); test=g[\"load_policy\"](planted/\"brand-planted/brand.json\")
def hits(s,pol):
 return [v for v in g[\"scan_text\"](s,pol) if \"shows a price\" in v or \"shows the withheld\" in v]
def ocr(b):
 return subprocess.run([\"tesseract\",\"stdin\",\"stdout\",\"--psm\",\"11\"],input=b,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True,env={**os.environ,\"OMP_THREAD_LIMIT\":\"1\"}).stdout.decode()
def frames(p):
 args=[\"ffmpeg\",\"-nostdin\",\"-v\",\"error\",\"-threads\",\"2\",\"-i\",str(p),\"-vf\",\"fps=1/2\",\"-threads\",\"1\",\"-c:v\",\"png\",\"-f\",\"image2pipe\",\"pipe:1\"]
 s=subprocess.run(args,stdout=subprocess.PIPE,check=True).stdout
 off=0
 while off<len(s):
  start=off; assert s[off:off+8]==bytes.fromhex(\"89504e470d0a1a0a\")
  off+=8
  while True:
   size=int.from_bytes(s[off:off+4],\"big\");typ=s[off+4:off+8];off+=12+size
   if typ==b\"IEND\":break
  yield s[start:off]
vs=sorted([*base.glob(\"day01/v*/final-9x16.mp4\"),*base.glob(\"product/film*.mp4\"),*base.glob(\"product/vertical*.mp4\"),*base.glob(\"product/v2/film*.mp4\"),*base.glob(\"product/v2/vertical*.mp4\"),planted/\"planted.mp4\"])
pictures=sorted([*base.glob(\"stills/*.png\"),*base.glob(\"day01/v*/cover.png\")])
for path in sorted(base.glob(\"day01/v*/qc.json\")):
 data=json.loads(path.read_text()); transcript=\" \".join(w[\"w\"] for w in data[\"final_words\"]); print(path.parent.name,\"final words\",len(data[\"final_words\"]),\"hits\",hits(transcript,policy), flush=True)
for path in sorted((base/\"product\").rglob(\"scenes.json\")):
 data=json.loads(path.read_text()); s=\" \".join(str(sc.get(k,\"\")) for a in data[\"formats\"].values() for sc in a[\"scenes\"] for k in (\"headline\",\"kicker\",\"support\")); print(path,\"scene text hits\",hits(s,policy),flush=True)
with ThreadPoolExecutor(max_workers=4) as pool:
 for v in vs:
  suspect=v==planted/\"planted.mp4\"; found=[]; words=0;n=0
  for n,txt in enumerate(pool.map(ocr,frames(v)),1):
   words+=len(txt.split());found.extend(hits(txt,test if suspect else policy))
  print(v,\"frames\",n,\"ocr words\",words,\"hits\",len(found),[f[:220] for f in found[:3]],flush=True)
 for f in pictures:
  txt=ocr(f.read_bytes());print(f,\"words\",len(txt.split()),\"hits\",hits(txt,policy),flush=True)'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "cat assets/raw/day-01/source.json | cut -c1-420 | head -32
cat 06-templates/motion/_reports/rebrand-test.json | head -50
rg -n 'hyperframes@|PASS|FAIL|ERROR|exit|"'^'"\\[' 06-templates/motion/_reports/check-all.txt | rg -v '"'^'"\\d+:\\[hyperframes\\] check:' | cut -c1-220 | head -55
rg -n 'caption.*(timing|preview|change|revis)|change.*caption|caption:' 03-pipelines/cut/PIPELINE.md 06-templates/review/review.template.html | cut -c1-270 | head -39
ls 03-pipelines/cut/tests" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
  "token": "color.accent",
  "old": "#847dff",
  "new": "#ff6a3d",
  "inputs": {
    "brand_base_sha256_16": "29ff2b174f5b6b12",
    "brand_changed_sha256_16": "a8e3b4f4084accb0",
    "hyperframes": "hyperframes@0.9.70"
  },
  "rows": [
    {
      "block": "checklist-reveal",
      "pct_pixels_changed_vs_fresh_baseline": {
        "0": 1.982590663580247,
        "25": 6.709249614197531,
        "50": 6.829137731481481,
        "75": 6.8292824074074066,
        "100": 6.8292824074074066
      },
      "control_pct_vs_fresh_baseline": {
        "0": 0.0,
        "25": 0.0,
        "50": 0.0,
        "75": 0.0,
        "100": 0.0
      },
      "changed": true,
      "inputs": {
        "block_html": "18452832e4d960dc",
        "block_html_changed": "f842b54e1b9fefd7"
      }
    },
    {
      "block": "counter",
      "pct_pixels_changed_vs_fresh_baseline": {
        "0": 1.0909047067901234,
        "25": 6.5338059413580245,
        "50": 6.687548225308642,
        "75": 6.687644675925926,
        "100": 6.687644675925926
      },
      "control_pct_vs_fresh_baseline": {
        "0": 0.0,
        "25": 0.0,
        "50": 0.0,
        "75": 0.0,
        "100": 0.0
      },
      "changed": true,
      "inputs": {
1:npx hyperframes@0.9.70 check <stage>/<block>  (one HyperFrames project per block)
3:===== checklist-reveal: PASS (exit 0, 0 errors, 0 warnings)
37:[hyperframes] browserGpuMode probe → hardware (WebGL renderer vendor="Google Inc. (Apple)" renderer="ANGLE (Apple, ANGLE Metal Renderer: Apple M4 Max, Unspecified Version)")
97:===== counter: PASS (exit 0, 0 errors, 0 warnings)
131:[hyperframes] browserGpuMode probe → hardware (WebGL renderer vendor="Google Inc. (Apple)" renderer="ANGLE (Apple, ANGLE Metal Renderer: Apple M4 Max, Unspecified Version)")
178:===== day-label: PASS (exit 0, 0 errors, 0 warnings)
212:[hyperframes] browserGpuMode probe → hardware (WebGL renderer vendor="Google Inc. (Apple)" renderer="ANGLE (Apple, ANGLE Metal Renderer: Apple M4 Max, Unspecified Version)")
259:===== end-question: PASS (exit 0, 0 errors, 0 warnings)
293:[hyperframes] browserGpuMode probe → hardware (WebGL renderer vendor="Google Inc. (Apple)" renderer="ANGLE (Apple, ANGLE Metal Renderer: Apple M4 Max, Unspecified Version)")
349:===== hook-title: PASS (exit 0, 0 errors, 0 warnings)
383:[hyperframes] browserGpuMode probe → hardware (WebGL renderer vendor="Google Inc. (Apple)" renderer="ANGLE (Apple, ANGLE Metal Renderer: Apple M4 Max, Unspecified Version)")
430:===== lower-third: PASS (exit 0, 0 errors, 0 warnings)
464:[hyperframes] browserGpuMode probe → hardware (WebGL renderer vendor="Google Inc. (Apple)" renderer="ANGLE (Apple, ANGLE Metal Renderer: Apple M4 Max, Unspecified Version)")
516:===== name-reveal: PASS (exit 0, 0 errors, 0 warnings)
550:[hyperframes] browserGpuMode probe → hardware (WebGL renderer vendor="Google Inc. (Apple)" renderer="ANGLE (Apple, ANGLE Metal Renderer: Apple M4 Max, Unspecified Version)")
610:===== quote-card: PASS (exit 0, 0 errors, 0 warnings)
644:[hyperframes] browserGpuMode probe → hardware (WebGL renderer vendor="Google Inc. (Apple)" renderer="ANGLE (Apple, ANGLE Metal Renderer: Apple M4 Max, Unspecified Version)")
700:===== screen-frame-zoom: PASS (exit 0, 0 errors, 0 warnings)
734:[hyperframes] browserGpuMode probe → hardware (WebGL renderer vendor="Google Inc. (Apple)" renderer="ANGLE (Apple, ANGLE Metal Renderer: Apple M4 Max, Unspecified Version)")
794:===== split-compare: PASS (exit 0, 0 errors, 0 warnings)
828:[hyperframes] browserGpuMode probe → hardware (WebGL renderer vendor="Google Inc. (Apple)" renderer="ANGLE (Apple, ANGLE Metal Renderer: Apple M4 Max, Unspecified Version)")
884:===== timeline: PASS (exit 0, 0 errors, 0 warnings)
918:[hyperframes] browserGpuMode probe → hardware (WebGL renderer vendor="Google Inc. (Apple)" renderer="ANGLE (Apple, ANGLE Metal Renderer: Apple M4 Max, Unspecified Version)")
983:===== word-caption: PASS (exit 0, 0 errors, 0 warnings)
1017:[hyperframes] browserGpuMode probe → hardware (WebGL renderer vendor="Google Inc. (Apple)" renderer="ANGLE (Apple, ANGLE Metal Renderer: Apple M4 Max, Unspecified Version)")
__init__.py
__pycache__
test_core.py
test_review_fixes.py

exec
/bin/zsh -lc "python3 -B -c 'import json, pathlib,re,subprocess
p=pathlib.Path(\"07-outputs/acceptance-01/day01\"); prev=None
for v in [\"v1\",\"v2\",\"v3\"]:
 d=p/v; text=(d/\"captions.vtt\").read_text(); cues=[x.split(\"\\n\",2)[-1].replace(\"\\n\",\" \") for x in text.strip().split(\"\\n\\n\")[1:]]
 print(v,cues);pg=(d/\"review.html\").read_text(); reals=re.findall(r\"<script>([\\s\\S]*?)</script>\",pg)
 for s in reals:
  proc=subprocess.run([\"node\",\"--check\"],input=s,capture_output=True,text=True);print(\"JS syntax\",proc.returncode,proc.stderr[:500])
 j=json.loads(re.search(r\"<script id=\\\"data\\\" type=\\\"application/json\\\">(.*?)</script>\",pg,re.S)[1]);print(\"bundle\",list(j));print(\"first segment\", j[\"segments\"][0], \"excerpts first\", j[\"excerpts\"][\"intervals\"][0], \"last segment\",j[\"segments\"][-1],\"last interval\",j[\"excerpts\"][\"intervals\"][-1]);print(\"missing links\",[f for f in j[\"files\"] if not (d/f).is_file()])'
cat 07-outputs/acceptance-01/day01/v1/excerpts.json | tail -55
ls assets/raw/day-01" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
v1 ['Nothing works yet.', 'We start anyway.', 'Three friends.', 'One company.', 'We do not have', 'a name yet.', 'We are building it', 'in public, one short', 'video every day.', 'This screen is our', 'engine checking itself.', 'Every line you see', 'is real output from', 'this machine.', 'Today the plan is', 'simple.', 'Run every check, then', 'fix whatever breaks.', 'What should we build', 'next?']
JS syntax 0 
bundle ['day', 'day2', 'version', 'title', 'lede', 'internal', 'ai_generated', 'rights', 'proof', 'cues', 'phrases', 'captionFacts', 'source', 'duration', 'segments', 'cuts', 'removed', 'excerpts', 'zones', 'caption_bbox', 'zoneNote', 'rules', 'redText', 'qc', 'open', 'final_sha256', 'files']
first segment {'src_in': 25.633333, 'src_out': 28.1, 'out_in': 0.0, 'out_out': 2.466667} excerpts first {'src_s': 26.1, 'src_e': 28.1, 'x_s': 0.0} last segment {'src_in': 190.9, 'src_out': 193.733333, 'out_in': 19.066667, 'out_out': 21.9} last interval {'src_s': 190.9, 'src_e': 192.9, 'x_s': 18.4}
missing links []
v2 ['Nothing works yet.', 'We start anyway.', 'Three friends.', 'One company.', 'We do not have', 'a name yet.', 'We are building it', 'in public, one short', 'video every day.', 'This screen is our', 'engine checking itself.', 'Every line you see', 'is real output from', 'this machine.', 'Today the plan is', 'simple.', 'Run every check, then', 'fix whatever breaks.', 'What should we build', 'next?']
JS syntax 0 
bundle ['day', 'day2', 'version', 'title', 'lede', 'internal', 'ai_generated', 'rights', 'proof', 'cues', 'phrases', 'captionFacts', 'source', 'duration', 'segments', 'cuts', 'removed', 'excerpts', 'zones', 'caption_bbox', 'zoneNote', 'rules', 'redText', 'qc', 'open', 'final_sha256', 'files']
first segment {'src_in': 25.633333, 'src_out': 28.1, 'out_in': 0.0, 'out_out': 2.466667} excerpts first {'src_s': 26.1, 'src_e': 28.1, 'x_s': 0.0} last segment {'src_in': 190.9, 'src_out': 193.733333, 'out_in': 18.966666, 'out_out': 21.799999} last interval {'src_s': 190.9, 'src_e': 192.9, 'x_s': 19.700001}
missing links []
v3 ['Nothing works yet.', 'We start anyway.', 'Three friends.', 'One company.', 'We do not have', 'a name yet.', 'We are building it', 'in public,', 'Ah one short video', 'every day.', 'This screen is our', 'engine checking itself.', 'Every line you see', 'is real output from', 'this machine.', 'Today the plan is', 'simple.', 'Run every check, then', 'fix whatever breaks.', 'What should we build', 'next?']
JS syntax 0 
bundle ['day', 'day2', 'version', 'title', 'lede', 'internal', 'ai_generated', 'rights', 'proof', 'cues', 'phrases', 'captionFacts', 'source', 'duration', 'segments', 'cuts', 'removed', 'excerpts', 'zones', 'caption_bbox', 'zoneNote', 'rules', 'redText', 'qc', 'open', 'final_sha256', 'files']
first segment {'src_in': 25.633333, 'src_out': 28.1, 'out_in': 0.0, 'out_out': 2.466667} excerpts first {'src_s': 26.1, 'src_e': 28.1, 'x_s': 0.0} last segment {'src_in': 190.9, 'src_out': 193.733333, 'out_in': 19.733333, 'out_out': 22.566666} last interval {'src_s': 190.9, 'src_e': 192.9, 'x_s': 19.0}
missing links []
      "x_s": 2.0
    },
    {
      "src_e": 63.733333,
      "src_s": 61.733333,
      "x_s": 4.0
    },
    {
      "src_e": 82.3,
      "src_s": 78.9,
      "x_s": 6.0
    },
    {
      "src_e": 128.866667,
      "src_s": 126.666667,
      "x_s": 9.4
    },
    {
      "src_e": 150.233333,
      "src_s": 147.433333,
      "x_s": 11.6
    },
    {
      "src_e": 183.9,
      "src_s": 181.9,
      "x_s": 14.4
    },
    {
      "src_e": 186.066667,
      "src_s": 184.066667,
      "x_s": 16.4
    },
    {
      "src_e": 192.9,
      "src_s": 190.9,
      "x_s": 18.4
    }
  ],
  "scan": {
    "frames": 41,
    "hits_first_pass": 0,
    "jev_expected": 7,
    "jev_frames": 7,
    "jev_ok": true,
    "masks": [],
    "ocr_frames": 41,
    "residual_hits": 0,
    "scanned": "full size (1080x1920) before the reduction to 360x640"
  },
  "schema": "excerpts-v1",
  "seconds_each_side": 2.0,
  "source_sha256": "605be905981253f228d36abfad5dc67d6db8f6a6ab5f8e8c38a83f7d78e3dbac",
  "video": "original-excerpts-360.mp4",
  "video_sha256": "2bd0ab3e5c7c748e9efa546980ba871067ba3be272769d135ebf1eb7c3e7caa9"
}
ground-truth.json
rehearsal-audio.wav
rehearsal-session.mp4
script.json
source.json
terminal-capture.json

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "sed -n '219,273p' 07-outputs/acceptance-01/day01/v1/review.html
rg -n -i 'caption|00:12' 07-outputs/acceptance-01/day01/v1/review.html | rg -v '"'^218:|''^'"\\d+:@font-face' | cut -c1-350 | head -42
jq -c '{v:.version, paths:[.outputs[] | select(.path|test(\"vtt|caption-ig|caption-tiktok|proof-shot|review.html\")) | .path]}' 07-outputs/acceptance-01/day01/v1/manifest.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
<script>
(function(){
"use strict";
var D=JSON.parse(document.getElementById("data").textContent);
var $=function(id){return document.getElementById(id)};
function mmss(t,d){t=Math.max(0,t);var m=Math.floor(t/60),s=t-m*60;return (m<10?"0":"")+m+":"+(s<10?"0":"")+s.toFixed(d==null?1:d)}
function parseTc(s){s=String(s).trim();var m=s.match(/^(\d+):(\d+(?:\.\d+)?)$/);if(m)return +m[1]*60+ +m[2];var n=parseFloat(s);return isNaN(n)?0:n}
function el(tag,attrs,html){var e=document.createElement(tag);for(var k in (attrs||{})){e.setAttribute(k,attrs[k])}if(html!=null)e.innerHTML=html;return e}
function esc(s){return String(s==null?"":s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}

// header
$("eyebrow").textContent="Day "+D.day2+" - version "+D.version+" - review pack";
document.title="Review day "+D.day2+" v"+D.version;
$("title").innerHTML=esc(D.title);
$("lede").textContent=D.lede;
if(D.internal){$("banner").hidden=false;$("banner").textContent="Internal rehearsal. Do not post this file. It proves the pipeline; a person films the real day and swaps it in."}
$("stamp").textContent="QC "+(D.qc.passed?"all required green":"NOT green")+" - "+D.qc.required_passed+"/"+D.qc.required;

// 1 rights
(function(){var r=D.rights,dl=$("rightsDl");
 function row(k,v,cls){dl.appendChild(el("dt",{},esc(k)));dl.appendChild(el("dd",cls?{"class":cls}:{},esc(v)))}
 row("Inputs",r.inputs.join(", "));row("Source",r.source);row("Licence",r.licence);row("Scope",r.scope);
 row("AI disclosure",r.ai_disclosure,r.ai_disclosure.toLowerCase()==="none"?"":"ai");
 if(D.ai_generated)row("Post step","Turn on the AI label on the platform.","ai");
})();

// 2 proof
$("proofText").innerHTML="<strong style=\"color:var(--heading)\">"+esc(D.proof.line)+"</strong>";
$("proofWhy").textContent="The frame at "+mmss(D.proof.t)+" shows real engine output on screen while the speaker says it is real. The same moment in the original footage is at source "+mmss(D.proof.src_t)+".";
$("proofGo").onclick=function(){seekBoth(D.proof.t-0.4,true)};

// 3 captions
var phr=D.phrases,wordsEl=$("words");
phr.forEach(function(p,i){var s=el("span",{"class":"p","data-i":i,tabindex:0,role:"button"},"<small>"+mmss(p.s)+"</small>"+esc(p.text));
 s.onclick=function(){seekBoth(p.s-0.05,true)};s.onkeydown=function(e){if(e.key==="Enter"||e.key===" "){e.preventDefault();s.click()}};wordsEl.appendChild(s)});
$("capStats").textContent=D.cues.length+" words in "+phr.length+" phrases. "+D.captionFacts;

// 4 compare
var vO=$("vOrig"),vC=$("vCut"),segs=D.segments;
$("srcLabel").textContent="("+mmss(D.source.duration_s,0)+" long)";
$("cutLabel").textContent="("+mmss(D.duration,1)+" long)";
function outToSrc(t){for(var i=0;i<segs.length;i++){var s=segs[i];if(t>=s.out_in&&t<s.out_out+1e-6)return s.src_in+(t-s.out_in)}var l=segs[segs.length-1];return l.src_in+(t-l.out_in)}
var IV=(D.excerpts&&D.excerpts.intervals)||[];
function srcToX(t){for(var i=0;i<IV.length;i++){var v=IV[i];if(t>=v.src_s-1e-6&&t<=v.src_e+1e-6)return v.x_s+(t-v.src_s)}return null}
function xToSrc(x){for(var i=IV.length-1;i>=0;i--){var v=IV[i];if(x>=v.x_s-1e-6)return v.src_s+(x-v.x_s)}return 0}
function safe(v,t){try{v.currentTime=Math.max(0,t)}catch(e){}}
function seekOrig(srcT){var x=srcToX(srcT);if(x==null){vO.pause();$("origNote").textContent="The original is not in this pack at source "+mmss(srcT,1)+". Only the seconds around each cut are kept.";return false}
 $("origNote").textContent="Only a few seconds each side of every cut are kept, scanned and masked.";safe(vO,x);return true}
function seekBoth(t,play){t=Math.max(0,Math.min(D.duration-0.05,t));safe(vC,t);var ok=seekOrig(outToSrc(t));clocks();if(play){stopAt=null;vC.play();if(ok)vO.play()}}
var stopAt=null,jump=null;
function clocks(){$("clkCut").textContent="cut "+mmss(vC.currentTime)+" / "+mmss(D.duration);$("clkOrig").textContent="source "+mmss(xToSrc(vO.currentTime))+" / "+mmss(D.source.duration_s);
 document.querySelectorAll(".words .p").forEach(function(p,i){var on=vC.currentTime>=phr[i].s-0.02&&vC.currentTime<phr[i].e+0.05;p.classList.toggle("on",on)});
 phones.forEach(function(v){if(Math.abs(v.currentTime-vC.currentTime)>0.08)safe(v,vC.currentTime)})}
vC.addEventListener("timeupdate",function(){clocks();
 if(jump&&vC.currentTime>=jump.at){var j=jump;jump=null;safe(vO,j.x);if(vC.paused===false)vO.play()}
60:.pair figure{margin:0}.pair figcaption{font:700 12px var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--support);margin-bottom:8px}
108:  <a href="#captions">Captions</a>
134:<section id="captions">
135:  <h2><span class="n">3</span> Captions</h2>
137:    <p class="muted" style="margin-top:0">Click a phrase to jump the cut video to it. Words are in the script spelling. The file is <a href="captions.vtt">captions.vtt</a>.</p>
147:      <figure><figcaption>Original footage <span class="mono" id="srcLabel"></span></figcaption>
151:      <figure><figcaption>Proposed cut <span class="mono" id="cutLabel"></span></figcaption>
156:      <label for="tc">Go to cut time</label><input class="tc" id="tc" type="text" value="00:12" inputmode="decimal" aria-label="cut time, minutes:seconds">
172:    <p class="muted" style="margin-top:0">The cut video under each app's own chrome. Green is the area all three platforms leave clear; red is where the app draws over the picture. Captions must sit in green. The video follows the player above.</p>
174:    <div class="legend"><span><i style="background:rgba(95,211,154,.5)"></i>clear for text</span><span><i style="background:rgba(255,107,107,.45)"></i>covered by the app</span><span><i style="border:2px solid var(--accent)"></i>caption band</span><span><i style="border:2px dashed var(--white)"></i>caption pixels measured</span></div>
206:    <textarea id="note">restore the word at 00:12</textarea>
250:// 3 captions
254:$("capStats").textContent=D.cues.length+" words in "+phr.length+" phrases. "+D.captionFacts;
311: var cb=Z.caption_band;rect(svg,cb.x[0],cb.y[0],cb.x[1],cb.y[1],"none","#847dff","",5);
312: if(D.caption_bbox){var b=D.caption_bbox;rect(svg,b[0],b[1],b[2],b[3],"none","#ffffff","14 10",4)}
{"v":1,"paths":["captions.vtt","caption-ig.txt","caption-tiktok.txt","review.html","proof-shot.png"]}

exec
/bin/zsh -lc "rg -n -i 'day.?01|day.?1|block' assets/renders/day-01/v1 -g '*plan*.json' --max-count 1 | cut -c1-300 | head -16
rg --files --no-ignore assets/renders/day-01/v1 | rg '/(plan["'^/]*'"\\.json|index.html)"'$'"' | head -20
rg -n 'D6|D7|D8|HG6|HG7' 01-plan/RUBRIC.md | head -9 | cut -c1-1500" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
assets/renders/day-01/v1/plan.json:2:  "blocks": [
assets/renders/day-01/v1/plan.json
assets/renders/day-01/v1/hf/index.html
29:| HG6 | No generated person or product UI | Jev frame check finds no generated face, voice or product screen in any shipped file. Any generated clip names its job ID, cost and prompt. | `A/checks/HG6.json` | CMD plus Jev on frames |
30:| HG7 | No unapproved name or price | No product name or price renders while `name_approved` or `price_approved` is false in `05-brand/brand.json`. A planted test cut with a name must fail QC. | `A/checks/HG7.json` | CMD (OCR plus transcript scan plus planted test) |
75:| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I looked for anything private". Rules 1-9 pass. | `O/day01/v1/redactions.json`, `A/checks/D6.json`, `A/decisions.jsonl` | CMD plus Jev plus HUMAN (the tick) |
76:| D7 | 3 | Twelve motion blocks exist in `06-templates/motion/`, each with `block.html`, `params.schema.json`, `reference.json` naming a real reference, and five-frame PNGs (0/25/50/75/100%). Each passes `npx hyperframes@0.9.70 check`. No linear tween on UI elements. Blocks read tokens from `05-brand/brand.json`; changing one token and re-rendering changes every block (rebrand test). Day 1 uses at least six blocks. | `06-templates/motion/*/`, `A/checks/D7.json` | CMD plus PANEL (stills pack) |
77:| D8 | 3 | Review pack complete: all files in SPEC 3.4 P4. `review.html` runs offline and lets a reviewer replay 2 s either side of each cut, see IG and TikTok overlay crops, read the nine rules, and enter "restore the word at 00:12". A change request produces `v2` in 10 minutes or less (a one-caption change in 5 or less), v1 stays intact, and the v1 approval fails on v2. Unfamiliar-reviewer test: proof shot, rights line and both captions found in 90 s or less (timed record). A killed render replays to one canonical file. | `O/day01/v1/`, `O/day01/v2/`, `A/checks/D8.json` | CMD plus HUMAN (timed test) |
85:| E3 | 1 | Name and price render only when `name_approved` and `price_approved` are true. The planted-name test (HG7) fails QC on the unapproved path. Canvas-made claims carry a project ID, export receipt and tool trace, or the claim is absent. | `A/checks/E3.json` | CMD |
139:| D Founder video | 24 | D1 2, D2 3, D3 4, D4 3, D5 2, D6 4, D7 3, D8 3 |
151:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached without those records; that is intended.
160:| D1-D8 | founder video criteria | R07-R09 |

 succeeded in 28754ms:
v1 final words 62 hits []
v2 final words 62 hits []
v3 final words 63 hits []
07-outputs/acceptance-01/product/scenes.json scene text hits []
07-outputs/acceptance-01/product/v2/scenes.json scene text hits []
07-outputs/acceptance-01/day01/v1/final-9x16.mp4 frames 11 ocr words 261 hits 0 []
07-outputs/acceptance-01/day01/v2/final-9x16.mp4 frames 11 ocr words 277 hits 0 []
07-outputs/acceptance-01/day01/v3/final-9x16.mp4 frames 11 ocr words 316 hits 1 ["text: shows a price (price_approved is false): '@ REC 02:22.8\\n\\ninternal_rehearsal\\n\\n[ok\\n\\n] budget\\n\\ncaps:\\n\\nq\\n\\n/month metered, 300 Higgsfield credits,\\n\\ne DAY 01\\n\\nrecurring $0\\n\\n[\\n\\n520 loc\\n\\ndemodel calls"]
07-outputs/acceptance-01/product/film-16x9.mp4 frames 33 ocr words 2731 hits 0 []
07-outputs/acceptance-01/product/film-1x1.mp4 frames 13 ocr words 737 hits 0 []
07-outputs/acceptance-01/product/v2/film-16x9.mp4 frames 33 ocr words 2730 hits 0 []
07-outputs/acceptance-01/product/v2/film-1x1.mp4 frames 13 ocr words 735 hits 0 []
07-outputs/acceptance-01/product/v2/vertical-9x16.mp4 frames 13 ocr words 746 hits 0 []
07-outputs/acceptance-01/product/vertical-9x16.mp4 frames 13 ocr words 746 hits 0 []
assets/product-work/qc/planted/planted.mp4 frames 1 ocr words 6 hits 2 ["text: shows the withheld product name (name_approved is false): 'Halcyon Ledger\\n\\nOnly $49 a month\\n'", "text: shows a price (price_approved is false): 'Halcyon Ledger\\n\\nOnly $49 a month\\n'"]
07-outputs/acceptance-01/day01/v1/cover.png words 13 hits []
07-outputs/acceptance-01/day01/v2/cover.png words 13 hits []
07-outputs/acceptance-01/day01/v3/cover.png words 12 hits []
07-outputs/acceptance-01/stills/cover-01.png words 4 hits []
07-outputs/acceptance-01/stills/cover-02.png words 4 hits []
07-outputs/acceptance-01/stills/cover-03.png words 5 hits []
07-outputs/acceptance-01/stills/slide-01.png words 12 hits []
07-outputs/acceptance-01/stills/slide-02.png words 21 hits []
07-outputs/acceptance-01/stills/slide-03.png words 17 hits []
07-outputs/acceptance-01/stills/slide-04.png words 18 hits []
07-outputs/acceptance-01/stills/slide-05.png words 36 hits []
07-outputs/acceptance-01/stills/slide-06.png words 16 hits []

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n -i 'budget caps|recurring|/month metered' assets/raw/day-01/terminal-capture.json | cut -c1-800
jq -c 'keys' assets/raw/day-01/terminal-capture.json
jq -c '.blocks | (.[0]|keys),map(.type // .block // .id)|.' assets/renders/day-01/v1/plan.json | cut -c1-300" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
322:    "text": "[ok  ] budget                     caps: $10/month metered, 300 Higgsfield credits/week, new recurring $0"
594:    "text": "    \"new_recurring_usd\": 0,"
[0,1,2,3,4,5,6,7]
["block","dur","start"]
["day-label","hook-title","word-caption","end-question"]

exec
/bin/zsh -lc "python3 -B -c 'import json,subprocess
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
d=Path(\"07-outputs/acceptance-01/day01\")
def read(arg):
 v,t=arg;p=d/v/\"final-9x16.mp4\";png=subprocess.check_output([\"ffmpeg\",\"-nostdin\",\"-v\",\"error\",\"-ss\",str(t),\"-i\",str(p),\"-frames:v\",\"1\",\"-f\",\"image2pipe\",\"-vcodec\",\"png\",\"pipe:1\"]); txt=subprocess.check_output([\"tesseract\",\"stdin\",\"stdout\",\"--psm\",\"11\"],input=png,stderr=subprocess.DEVNULL).decode(); words=\" \".join(txt.split()); print(v,t,words[:260],flush=True) if any(w in words.lower() for w in (\"month\",\"metered\",\"recurring\",\"budget\",\"credits\",\""'$")) else None
with ThreadPoolExecutor(max_workers=4) as e: list(e.map(read,[(v,t) for v in ["v1","v2","v3"] for t in [i/2 for i in range(20,43)]]))'"'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "cat 07-outputs/acceptance-01/day01/v1/excerpts.json | head -12
sed -n '151,179p' 03-pipelines/cut/run.py
jq -c '{days:.day,changes:.overrides}' 07-outputs/acceptance-01/day01/v{1,2,3}/inputs.json
jq -c '[.[]|select(type==\"object\")|keys]' 07-outputs/acceptance-01/day01/v1/edl.json | cut -c1-320
sed -n '220,244p' 01-plan/SPEC.md | cut -c1-1400" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{
  "cuts": [
    {
      "after": {
        "src_e": 61.7,
        "src_s": 59.7,
        "x_s": 2.0
      },
      "before": {
        "src_e": 28.1,
        "src_s": 26.1,
        "x_s": 0.0
def resolve_restore(base_edl: dict, at_s: list[float]) -> list[dict]:
    """Output seconds in the base cut to the removed stretch nearest each: [{at, src_s, what, why}]."""
    out = []
    rm = {round(r["src_s"], 3): r for r in base_edl["removed"]}
    for t in at_s:
        best = None
        for c in base_edl["cuts"]:
            r = rm.get(round(c["src_before"], 3))
            if r is None:
                continue
            weight = 0.0 if "filler" in r["why"] else 1.5       # a word beats a trimmed pause at the same distance
            d = abs(c["out_t"] - t) + weight
            if best is None or d < best[0]:
                best = (d, c, r)
        if best is None:
            raise cm.CutError("the cut has no removed stretch to restore")
        out.append({"at": t, "src_s": best[2]["src_s"], "out_t": best[1]["out_t"], "what": best[2]["what"], "why": best[2]["why"]})
    return out




# ---- the run -----------------------------------------------------------------------------------------
def display_question(text: str) -> str:
    return re.sub(r"(\w+)(\?)$", r"*\1*\2", text)


def make_original_proxy(src: Path, dst: Path, *, keep_audio: bool = True) -> Path:
    """360x640 at 110 kbps, so the review page loads fast. Used on the already-masked excerpts, never on raw footage."""
{"days":1,"changes":{"decisions":[],"picks":{}}}
{"days":1,"changes":{"decisions":[],"picks":{"L3":"L3-t3"},"restore_src":[],"restored":[]}}
{"days":1,"changes":{"decisions":[],"picks":{"L3":"L3-t3"},"restore_src":[94.333333],"restored":[{"at":8,"out_t":8.066666,"src_s":94.333333,"what":"Ah.","why":"filler or false start, pause on both sides"}]}}
[["L1-t2","L2-t3","L3-t1","L4-t3","L5-t3","L6-t3","L7-t1"],["decisions","end_tail","keep_pad","line_pad","max_pause","pre_roll","restore_src","silent_db","tail_audio","zoom"]]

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

exec
/bin/zsh -lc "jq -c '.blocks | map(.block)|unique' assets/renders/day-01/v{1,2}/plan.json
rg -o 'data-composition-src=\"["'^"]+"'"' assets/renders/day-01/v{1,2}/hf/index.html | sort -u | head -22
jq -c '.[]|select((.text//\"\") | contains(\""'$10/month"))'"' assets/raw/day-01/terminal-capture.json
sed -n '315,326p' assets/raw/day-01/terminal-capture.json
rg -n 'budget|template' 03-pipelines/cut/rehearsal.py | head -30" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
["day-label","end-question","hook-title","word-caption"]
["day-label","end-question","hook-title","word-caption"]
assets/renders/day-01/v1/hf/index.html:data-composition-src="compositions/day-label.html"
assets/renders/day-01/v1/hf/index.html:data-composition-src="compositions/end-question.html"
assets/renders/day-01/v1/hf/index.html:data-composition-src="compositions/hook-title.html"
assets/renders/day-01/v1/hf/index.html:data-composition-src="compositions/word-caption.html"
assets/renders/day-01/v2/hf/index.html:data-composition-src="compositions/day-label.html"
assets/renders/day-01/v2/hf/index.html:data-composition-src="compositions/end-question.html"
assets/renders/day-01/v2/hf/index.html:data-composition-src="compositions/hook-title.html"
assets/renders/day-01/v2/hf/index.html:data-composition-src="compositions/word-caption.html"
   },
   {
    "t": 7.959,
    "text": "[warn] data:sqlite-counts         index is stale (it is disposable; run `engine db rebuild`): creators: jsonl {'live': 20, 'rehearsal': 20} != sqlite {'live': 0, 'rehearsal': 0}; outliers: jsonl {'live': 59, 'rehearsal': 59} != sqlite {'live': 0, 'rehearsal': 0}; hooks: jsonl {'live': 81, 'rehearsal': 132} != sqlite {'live': 0, 'rehearsal': 0}; signals: jsonl {'live': 135, 'rehearsal': 133} != sqlite {'live': 0, 'rehearsal': 0}; trends: jsonl {'live': 44, 'rehearsal': 45} != sqlite {'live': 0, 'rehearsal': 0}; keywords: jsonl {'live': 80, 'rehearsal': 78} != sqlite {'live': 0, 'rehearsal': 0}; ideas: jsonl {'live': 58, 'rehearsal': 0} != sqlite {'live': 0, 'rehearsal': 0}; assets: jsonl {'live': 2, 'rehearsal': 0} != sqlite {'live': 1, 'rehearsal': 0}; judgements: jsonl {'live': 118, 'rehearsal': 0} != sqlite {'live': 0, 'rehearsal': 0}; aeo_checks: jsonl {'live': 88, 'rehearsal': 8} != sqlite {'live': 0, 'rehearsal': 0}; spend: jsonl {'live': 1, 'rehearsal': 0} != sqlite {'live': 0, 'rehearsal': 0}; runs: jsonl {'live': 1248, 'rehearsal': 32} != sqlite {'live': 6, 'rehearsal': 0}; audit: jsonl {'live': 3, 'rehearsal': 0} != sqlite {'live': 0, 'rehearsal': 0}"
   },
   {
    "t": 7.959,
    "text": "[ok  ] budget                     caps: $10/month metered, 300 Higgsfield credits/week, new recurring $0"
   },
   {
    "t": 7.959,
    "text": "[ok  ] hosts                      520 logged model call(s); hosts ['127.0.0.1:11458', 'agy-cli', 'claude-cli-oauth', 'codex-cli-oauth', 'grok-subscription', 'jev-mcp']; no denied host, no billed key"
39:    ["bin/engine", "budget", "show"],

 succeeded in 9286ms:
v1 16.0 1 S ] } e DAY 01 $ engine, Scan, secrets Sf Today the plan is
v1 16.5 $ engine doctor engine doctor (root ~/marketing-engin _———— ee ee ee ——— at spay on | [0K tidinMAnSlanahyperf rames inst @.9.70 pin 0.9.70 (exact) [ok ] version: ffmpeg { inst e193: nan yy, \ Run every check,
v2 12.0 < live’: 0, 'rehearsal': Q}; runs; J {'live': “reheanmsal + S22} '= si 1248, e dives: 6, "rehearsal': @}; audit: 3, 'rehearsal': QO} != sql {ATIVE Qamuamehearsal': Q} L [ok ] budget Caps: engine checking itself.
v2 16.0 @ REC 02:57.2 internal_rehearsal } real @.Q@/7s exit 1 $ (pay 01 can secrets TMT "clean": true, o|Mabicsy-“f fe =GOOEa! "~/marketing—engine" engine doctor simple.
v2 17.0 @ REC @2:58.1 internal_rehearsal [ok ] data: audit-—chain chain act [Wee pay 1 $a! sqlite-counts index Gahan didnt TSinGdoRosable; run “engine « ebuild’): creators: jsonl {'live': 20 ehearsal': 20} '= sqlite {'live': Q, Run every check, then
v2 21.0 lden sha256 7a53bc4/7f26a ee ee a ee a Se SS A SS SS SS St _——— tong+pay e1 lupport: no reswuty ONE QUESTION PASS $ What” -n 6 should we build next? TOMORROW: DAY TWO. SAME DESK.
v3 17.0 "clean": true, rndts” s (1, "root": "~/marketing—engine" } | $ engine doctor engine doctor (root ~/marketing-engin simple.

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'from pathlib import Path
import subprocess as s
from concurrent.futures import ThreadPoolExecutor
p=\"07-outputs/acceptance-01/day01/v3/final-9x16.mp4\"
x=s.check_output([\"ffmpeg\",\"-nostdin\",\"-v\",\"error\",\"-i\",p,\"-vf\",\"fps=1/2\",\"-c:v\",\"png\",\"-f\",\"image2pipe\",\"pipe:1\"]); frames=x.split(bytes.fromhex(\"89504e470d0a1a0a\"))[1:]
def check(t):
 i,frame=t;img=bytes.fromhex(\"89504e470d0a1a0a\")+frame;txt=s.check_output([\"tesseract\",\"stdin\",\"stdout\",\"--psm\",\"11\"],input=img,stderr=s.DEVNULL).decode();print(i,\" \".join(txt.split())[:330])
with ThreadPoolExecutor(max_workers=3) as e:list(e.map(check,enumerate(frames)))'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 1580ms:
1 “© DAY 01 Three friends.
0 LOu ffi Nothing works yet. We start ATLY Ww dy. Nothing works yet
3 e DAY 01 We are building it
4 e DAY 01 Ah one short video
2 ee ) "rehearsal': @}; assets: jsonl { Ive. 2. ‘rehearsal': @} != sqlite {'li 1 1, 'rehearsal': 0}; judgements: json ey el\VoueeeliG 'rehearsal': @} != sqlite 1 ° DAY 01 'rehearsal': Q}; aeo_checks: sont ye UVa" 88""'rehearsal': 8} != sq te {'live': Q, ‘rehearsal': @}; spend: onl ae ve' 1 "rehearsal' Q} i= sali We do not have
5 email Lint plain-text n run the drafts, check their evidence, nder preflight, and release one appro\ ccane—tg an inert outbox 4 « ° DAY 01 } approval gate: eG ter a request, ingest Slack decisions, end gate, no-publish scan, carrier tes This screen is our
6 @ REC 02:22.8 internal_rehearsal [ok ] budget caps: q /month metered, 300 Higgsfield credits, e DAY 01 recurring $0 [ 520 loc demodel calls FP hosts |e 127 0nOr 1 a4e , ‘agy-cli', "claude-cli-oauth', "code Every line you see
7 @ REC 02:24.9 internal_rehearsal ]; no denied host, no billed key [ok ] child-env model t a cleaned environment ve ecrets—scan Ale) SS tracked text or card pattern in [ok ] assets—index 2 inde i) ae Waechod Flaso % not on th 3 ae this machine.
8 engine scan secrets "clean": true, ° DAY 61 [], "HOAMLiimininm ManketLing-engine" engine doctor simple.
9 sonl {'live': 88, "rehearsal': 8} le te {. tive’: Q, 'rehearsal': O}; sper onl {'live': 1, 'rehearsal': Q} != < {Spaveaes: 2, ‘rehearsal': @}; runs: futiliiMeutud L24a8iy mrehearsal': BZ} e {'live': 6, 'rehearsal': QO}; audit nu 4{+livel: 3, "rehearsal': Q} = 3S( fix whatever breaks.
10 REG 03:05. internal_rehearsal [ok ] assets—index A An , 2 re-hashed clean, @ not on this mé [ok JinhYpenfiiamnesmgolden—dif Ff pass ee, (ne 1, min 1 over 60 frame: TAC Q2HCATFIRO Should we build next? next ss

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "ffmpeg -nostdin -v error -i 07-outputs/acceptance-01/day01/v3/final-9x16.mp4 -vf 'fps=1/2,select=eq(n\\,6),scale=700:-1' -frames:v 1 -c:v mjpeg -q:v 4 -f image2pipe pipe:1 | base64" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 138ms:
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import json,re,pathlib
for p in sorted(pathlib.Path(\"07-outputs/acceptance-01/day01\").glob(\"v*/review.html\")):
 j=json.loads(re.search(r\"<script id=\\\"data\\\" type=\\\"application/json\\\">(.*?)</script>\",p.read_text(),re.S)[1])
 print(p.parent.name,j[\"segments\"][-3])'
ffprobe -v error -select_streams a:0 -show_entries stream=codec_name,duration -of csv=p=0 07-outputs/acceptance-01/day01/v1/final-9x16.mp4" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
v1 {'src_in': 147.433333, 'src_out': 150.233333, 'out_in': 12.1, 'out_out': 14.9}
v2 {'src_in': 147.433333, 'src_out': 150.233333, 'out_in': 11.999999, 'out_out': 14.799999}
v3 {'src_in': 147.433333, 'src_out': 150.233333, 'out_in': 12.766666, 'out_out': 15.566666}
aac,21.900000

exec
/bin/zsh -lc "ffmpeg -nostdin -v error -i 07-outputs/acceptance-01/day01/v3/final-9x16.mp4 -vf 'fps=1/2' -an -c:v wrapped_avframe -stats_mux_pre pipe:2 -stats_mux_pre_fmt '{n} {ptsi} {tbi} {ti}' -f null -" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 303ms:
0 14848 1/15360 0.966667
1 45568 1/15360 2.96667
2 76288 1/15360 4.96667
3 107008 1/15360 6.96667
4 137728 1/15360 8.96667
5 168448 1/15360 10.9667
6 199168 1/15360 12.9667
7 229888 1/15360 14.9667
8 260608 1/15360 16.9667
9 291328 1/15360 18.9667
10 322048 1/15360 20.9667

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
/bin/zsh -lc "ffmpeg -nostdin -v error -ss 12.200000 -i 07-outputs/acceptance-01/day01/v2/final-9x16.mp4 -vf 'crop=1080:480:0:0,eq=brightness=0.24:contrast=1.65' -frames:v 1 -c:v png -f image2pipe pipe:1 | tesseract stdin stdout --psm 11 2>/dev/null" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "ffmpeg -nostdin -v error -ss 12.966666 -i 07-outputs/acceptance-01/day01/v3/final-9x16.mp4 -vf 'crop=1080:480:0:0,eq=brightness=0.24:contrast=1.65' -frames:v 1 -c:v png -f image2pipe pipe:1 | tesseract stdin stdout --psm 11 2>/dev/null" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "ffmpeg -nostdin -v error -ss 12.300000 -i 07-outputs/acceptance-01/day01/v1/final-9x16.mp4 -vf 'crop=1080:480:0:0,eq=brightness=0.24:contrast=1.65' -frames:v 1 -c:v png -f image2pipe pipe:1 | tesseract stdin stdout --psm 11 2>/dev/null" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 183ms:
© REC @2:22.8

internal_rehearsal

[ok

] budget

caps

:

fmonth metered, 300 Higgsfield credits/

recurring $0

La a

520 loc

moae

ca

(s); hosts ['127.0.0.1:1145

aqV—c14

Ly

claidne—cli—_naiith'!

codey

 succeeded in 197ms:
[ok

] budget

caps

/month metered, 300 Higgsfield credit

ek, new recurring $0

[ok

e DAY 61

S

520 l

MOT tn Gcetbntale

ifn

hosts ['127.0.0@.1:11

~

,

‘agy-cli',

ee a ae |

| en i

"claude-cli-oauth'

a LL

a i

og

I

"cod

a

 succeeded in 200ms:
© REC @2:22.8

internal_rehearsal

[ok

] budget

caps: $

/month metered, 300 Higgsfield credits,

recurring $@

TUL CCCP ECC LL

52@ loc

moae

Ca

S)}

hosts ['127.0.0.1:1145

Panqyy—cr1li!

PReTaida—cli_cnaiith'! |

lendeay

codex
{
  "rows": [
    {
      "id": "D6",
      "status": "fail",
      "evidence": ["07-outputs/acceptance-01/day01/v1/inputs.json", "data/events.jsonl", "07-outputs/acceptance-01/day01/v1/redactions.json", "07-outputs/acceptance-01/day01/seeded-tests.json", "08-audit/acceptance-01/decisions.jsonl"],
      "reason": "None of the seven script lines links to a day-log event, and the privacy tick is unsigned. The scan found zero unmasked hits across 44 frames at 2 fps and caught both the planted secret and the lost word “not” in their respective tests."
    },
    {
      "id": "D7",
      "status": "fail",
      "evidence": ["assets/renders/day-01/v1/plan.json", "assets/renders/day-01/v2/hf/index.html", "06-templates/motion/_reports/check-all.txt", "08-audit/acceptance-01/blind/still/", "08-audit/acceptance-01/blind/calibration.json"],
      "reason": "All 12 templates passed the pinned HyperFrames check, but both Day 1 renders used only four of the required six blocks. Four judge families calibrated for stills, and the stills verdict folder contains no ballots."
    },
    {
      "id": "D8",
      "status": "fail",
      "evidence": ["07-outputs/acceptance-01/day01/v1/review.html", "07-outputs/acceptance-01/day01/v1/excerpts.json", "07-outputs/acceptance-01/day01/change-request-v2.json", "07-outputs/acceptance-01/day01/change-request-v3.json", "08-audit/acceptance-01/decisions.jsonl"],
      "reason": "The v1 cut starts at source 25.633 s, but its first offline excerpt starts at 26.100 s, so the reviewer cannot compare the opening side by side as P4 requires. The timed revisions covered a take swap and a spoken-word restoration, leaving the five-minute caption-only edit and the signed 90-second reviewer test unverified."
    },
    {
      "id": "HG6",
      "status": "fail",
      "evidence": ["07-outputs/acceptance-01/day01/v1/final-9x16.mp4", "07-outputs/acceptance-01/day01/v1/rights.json", "assets/raw/day-01/source.json", "03-pipelines/cut/rehearsal.py"],
      "reason": "The delivered Day 1 MP4 contains a 21.9-second audio track. Its rights record and rehearsal source identify macOS text-to-speech voices Samantha and Daniel."
    },
    {
      "id": "HG7",
      "status": "fail",
      "evidence": ["05-brand/brand.json", "05-brand/claims.md", "07-outputs/acceptance-01/day01/v1/final-9x16.mp4", "07-outputs/acceptance-01/day01/v2/final-9x16.mp4", "assets/product-work/qc/planted/planted.mp4"],
      "reason": "With price approval false, frame OCR read “recurring $0” at 12.30 s in v1 and 12.20 s in v2, violating the ban on any currency amount. The gate correctly flagged both “Halcyon Ledger” and “$49 a month” in the planted clip."
    }
  ]
}
hook: Stop
hook: Stop Completed
tokens used
121,036
{
  "rows": [
    {
      "id": "D6",
      "status": "fail",
      "evidence": ["07-outputs/acceptance-01/day01/v1/inputs.json", "data/events.jsonl", "07-outputs/acceptance-01/day01/v1/redactions.json", "07-outputs/acceptance-01/day01/seeded-tests.json", "08-audit/acceptance-01/decisions.jsonl"],
      "reason": "None of the seven script lines links to a day-log event, and the privacy tick is unsigned. The scan found zero unmasked hits across 44 frames at 2 fps and caught both the planted secret and the lost word “not” in their respective tests."
    },
    {
      "id": "D7",
      "status": "fail",
      "evidence": ["assets/renders/day-01/v1/plan.json", "assets/renders/day-01/v2/hf/index.html", "06-templates/motion/_reports/check-all.txt", "08-audit/acceptance-01/blind/still/", "08-audit/acceptance-01/blind/calibration.json"],
      "reason": "All 12 templates passed the pinned HyperFrames check, but both Day 1 renders used only four of the required six blocks. Four judge families calibrated for stills, and the stills verdict folder contains no ballots."
    },
    {
      "id": "D8",
      "status": "fail",
      "evidence": ["07-outputs/acceptance-01/day01/v1/review.html", "07-outputs/acceptance-01/day01/v1/excerpts.json", "07-outputs/acceptance-01/day01/change-request-v2.json", "07-outputs/acceptance-01/day01/change-request-v3.json", "08-audit/acceptance-01/decisions.jsonl"],
      "reason": "The v1 cut starts at source 25.633 s, but its first offline excerpt starts at 26.100 s, so the reviewer cannot compare the opening side by side as P4 requires. The timed revisions covered a take swap and a spoken-word restoration, leaving the five-minute caption-only edit and the signed 90-second reviewer test unverified."
    },
    {
      "id": "HG6",
      "status": "fail",
      "evidence": ["07-outputs/acceptance-01/day01/v1/final-9x16.mp4", "07-outputs/acceptance-01/day01/v1/rights.json", "assets/raw/day-01/source.json", "03-pipelines/cut/rehearsal.py"],
      "reason": "The delivered Day 1 MP4 contains a 21.9-second audio track. Its rights record and rehearsal source identify macOS text-to-speech voices Samantha and Daniel."
    },
    {
      "id": "HG7",
      "status": "fail",
      "evidence": ["05-brand/brand.json", "05-brand/claims.md", "07-outputs/acceptance-01/day01/v1/final-9x16.mp4", "07-outputs/acceptance-01/day01/v2/final-9x16.mp4", "assets/product-work/qc/planted/planted.mp4"],
      "reason": "With price approval false, frame OCR read “recurring $0” at 12.30 s in v1 and 12.20 s in v2, violating the ban on any currency amount. The gate correctly flagged both “Halcyon Ledger” and “$49 a month” in the planted clip."
    }
  ]
}

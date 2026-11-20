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
session id: 01a1f6df-6965-7c61-8995-8a981c955042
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
I’ll read the rubric and spec, then check each assigned row against the underlying files and signed records. I’ll use read-only commands throughout.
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
/bin/zsh -lc 'cat 01-plan/RUBRIC.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
/bin/zsh -lc 'pwd; git config --get remote.origin.url; git rev-parse --show-toplevel' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
git@github.com:ZeroSum-Solutions/zs-agent-business.git
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine

exec
/bin/zsh -lc 'ls -la; ls -la 08-audit/acceptance-01/blind 08-audit/acceptance-01/openmausbot 08-audit/gate-tests 08-audit/judge-runs 08-audit/reviews 07-outputs/acceptance-01' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
total 24
drwxr-xr-x@ 17 zero-suminc.  staff   544 Nov 19 13:21 .
drwxr-xr-x@ 19 zero-suminc.  staff   608 Nov 19 02:25 ..
-rw-r--r--@  1 zero-suminc.  staff   832 Nov 19 13:21 .gitignore
drwxr-xr-x@  6 zero-suminc.  staff   192 Nov 19 03:18 .pytest_cache
drwxr-xr-x@ 11 zero-suminc.  staff   352 Nov 19 02:25 00-research
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 02:25 01-plan
drwxr-xr-x@  8 zero-suminc.  staff   256 Nov 19 03:52 02-stack
drwxr-xr-x@ 25 zero-suminc.  staff   800 Nov 19 09:03 03-pipelines
drwxr-xr-x@  7 zero-suminc.  staff   224 Nov 19 13:22 04-agents
drwxr-xr-x@ 10 zero-suminc.  staff   320 Nov 19 03:25 05-brand
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 07:31 06-templates
drwxr-xr-x@  5 zero-suminc.  staff   160 Nov 19 07:31 07-outputs
drwxr-xr-x@ 10 zero-suminc.  staff   320 Nov 19 18:18 08-audit
-rw-r--r--@  1 zero-suminc.  staff  5825 Nov 19 14:00 README.md
lrwxr-xr-x@  1 zero-suminc.  staff    70 Nov 19 02:25 assets -> /Users/zero-suminc./projects/zs-agent-business/marketing-engine/assets
drwxr-xr-x@  5 zero-suminc.  staff   160 Nov 19 04:30 bin
drwxr-xr-x@ 34 zero-suminc.  staff  1088 Nov 19 16:50 data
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
/bin/zsh -lc "wc -lc 08-audit/acceptance-01/decisions.jsonl; jq 'keys' 08-audit/acceptance-01/blind/calibration.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "rg -n -i 'quiet.word|2 fps|original footage|v1/|review\\.html|unfamiliar|rebrand|3\\.4 |6\\.3 |name_approved|no generated|nine rules' 01-plan/SPEC.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
      41   25788 08-audit/acceptance-01/decisions.jsonl
[
  "generated_at",
  "note",
  "probe_id",
  "types"
]

 succeeded in 0ms:
36:| 4 | No generated person, face or voice ships (cut rule 7, ZAB-54). |
85:| Finding the original proof shot, rights line and both captions from the review page | 90 seconds or less for an unfamiliar reviewer |
116:- One type pair and one token set per brand version, read from `05-brand/brand.json`. A rebrand is one file change and a re-render.
119:- No revenue, ranking or result promise. No "guaranteed to appear in ChatGPT". No price on screen until a person approves it. No product name until ZAB-51 sets it (`name_approved` flag).
206:| Judge panel | Sol, Carbon, Grok, fresh Opus, Jev | `judge.json` | Section 6.3 |
211:### 3.4 Pipelines
228:7. Tighten: cut dead air above 0.35 s to 0.15 s margins. Cut points only in silence. Fillers only where both margins hold. `auto-editor` is not used (it cut quiet real words). **A quiet-word check** compares original and post-cut transcripts; every lost content word needs an editor decision. A seeded lost negation must be caught.
230:9. Sensitive scan: frames at 2 fps from every screen source, Jev image check plus regex on OCR for keys, tokens, emails, payment data, private messages. Output `redactions.json` and masks. A person must tick "I looked for anything private".
231:10. Compose in HyperFrames from `06-templates/video/daily-v1/`.
242:Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any timecode (a reviewer can replay 2 s either side of each cut), IG and TikTok overlay crops, all nine rules and open checks, and a "restore the word at 00:12" request box.
244:**P5 `product` (sales film).** Path A, no speaker: `npx hyperframes@0.9.70 capture <demo-url>` and `agent-browser` read the real product (ZAB-39 demo first). Opus recreates the UI as HTML with our tokens and labels it "simplified". Path B, speaker: about 5 minutes of messy phone footage through P4 steps 1-7; the speaker is the hook and cut-backs. Output a 45-75 s 16:9 film, a 15-30 s 9:16 cutdown, a 1:1 render, `scenes.json` (editable scene sources), `fidelity.md` (every shown behaviour mapped to a real capture, build SHA or version and an action receipt; Jev compares each pair; at least three product states), `claims.md` (a person ticks every claim; narration-to-shot map). A scene corrected from a reviewer note re-renders with unaffected scene frames identical to v1. A launch asset claimed as canvas-made carries the canvas project ID, export receipt and tool trace. Acceptance-01 cannot establish the January 14 canvas milestone. Name and price render only when `brand.json` has `name_approved` or `price_approved` true, set by a person in a commit that cites the decision. Generative b-roll holds no person and no UI.
346:| 1 | Review index | `O/review.html`, `O/manifest.json` | Offline page linking everything; every byte resolves by relative path or indexed asset ID and SHA-256 |
361:### 6.3 The quality gate
421:7. P13 verification and audit last; it also assembles `O/review.html`.
438:4. No generated product UI.
468:| 14 | Higgsfield audio licence unclear | No generated audio ships until a person reads it. |
488:$ME/06-templates/  video/daily-v1/, video/product-v1/, motion/<block>/, stills/carousel-v1/, stills/cover-v1/, email/, aeo/, review/, dashboard/

exec
/bin/zsh -lc 'ls -la 07-outputs/acceptance-01/day01 07-outputs/acceptance-01/day01/v{1,2} 07-outputs/acceptance-01/product 07-outputs/acceptance-01/stills' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
07-outputs/acceptance-01/day01:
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

07-outputs/acceptance-01/day01/v1:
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

07-outputs/acceptance-01/day01/v2:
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

07-outputs/acceptance-01/product:
total 255552
drwxr-xr-x@ 19 zero-suminc.  staff       608 Nov 19 14:59 .
drwxr-xr-x@ 12 zero-suminc.  staff       384 Nov 19 18:25 ..
-rw-------@  1 zero-suminc.  staff      2596 Nov 19 14:55 HUMAN-needed.json
drwxr-xr-x@  6 zero-suminc.  staff       192 Nov 19 08:41 capture
-rw-------@  1 zero-suminc.  staff      8944 Nov 19 14:59 claimcheck.json
-rw-r--r--@  1 zero-suminc.  staff      7350 Nov 19 14:55 claims.md
-rw-r--r--@  1 zero-suminc.  staff     10537 Nov 19 14:55 fidelity.md
-rw-r--r--@  1 zero-suminc.  staff  73389078 Nov 19 14:55 film-16x9.mp4
-rw-r--r--@  1 zero-suminc.  staff  27802180 Nov 19 14:55 film-1x1.mp4
drwxr-xr-x@ 92 zero-suminc.  staff      2944 Nov 19 08:50 jev-frames
-rw-------@  1 zero-suminc.  staff     44274 Nov 19 14:55 jev.json
-rw-------@  1 zero-suminc.  staff      6796 Nov 19 14:55 manifest.json
-rw-r--r--@  1 zero-suminc.  staff    792443 Nov 19 14:55 proxy-16x9.mp4
-rw-r--r--@  1 zero-suminc.  staff    396661 Nov 19 14:55 proxy-1x1.mp4
-rw-r--r--@  1 zero-suminc.  staff    406203 Nov 19 14:55 proxy-9x16.mp4
-rw-------@  1 zero-suminc.  staff      1331 Nov 19 14:55 rights.json
-rw-------@  1 zero-suminc.  staff     15589 Nov 19 14:55 scenes.json
drwxr-xr-x@ 18 zero-suminc.  staff       576 Nov 19 15:00 v2
-rw-r--r--@  1 zero-suminc.  staff  27932326 Nov 19 14:55 vertical-9x16.mp4

07-outputs/acceptance-01/stills:
total 2272
drwxr-xr-x@ 19 zero-suminc.  staff     608 Nov 19 13:57 .
drwxr-xr-x@ 12 zero-suminc.  staff     384 Nov 19 18:25 ..
-rw-------@  1 zero-suminc.  staff    6780 Nov 19 13:57 alt.json
-rw-------@  1 zero-suminc.  staff   39048 Nov 19 13:57 audit.json
-rw-------@  1 zero-suminc.  staff    1574 Nov 19 13:57 build-qc.json
-rw-r--r--@  1 zero-suminc.  staff  141237 Nov 19 13:57 cover-01.png
-rw-r--r--@  1 zero-suminc.  staff  145580 Nov 19 13:57 cover-02.png
-rw-r--r--@  1 zero-suminc.  staff  169282 Nov 19 13:57 cover-03.png
-rw-------@  1 zero-suminc.  staff   16394 Nov 19 13:57 jev.json
-rw-------@  1 zero-suminc.  staff   12476 Nov 19 13:57 manifest.json
drwxr-xr-x@ 17 zero-suminc.  staff     544 Nov 19 03:54 readback
-rw-------@  1 zero-suminc.  staff     685 Nov 19 13:57 rights.json
-rw-r--r--@  1 zero-suminc.  staff  151505 Nov 19 13:57 slide-01.png
-rw-r--r--@  1 zero-suminc.  staff   78805 Nov 19 13:57 slide-02.png
-rw-r--r--@  1 zero-suminc.  staff   50536 Nov 19 13:57 slide-03.png
-rw-r--r--@  1 zero-suminc.  staff   53520 Nov 19 13:57 slide-04.png
-rw-r--r--@  1 zero-suminc.  staff  111503 Nov 19 13:57 slide-05.png
-rw-r--r--@  1 zero-suminc.  staff  145757 Nov 19 13:57 slide-06.png
drwxr-xr-x@ 12 zero-suminc.  staff     384 Nov 19 03:47 source

exec
/bin/zsh -lc 'ls -l 03-pipelines 05-brand 06-templates/motion data data/_rehearsal; rg --files --hidden 08-audit/acceptance-01/blind/still' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines:
total 0
drwxr-xr-x@ 20 zero-suminc.  staff  640 Nov 19 02:56 _lib
drwxr-xr-x@ 18 zero-suminc.  staff  576 Nov 19 04:42 aeo
drwxr-xr-x@  5 zero-suminc.  staff  160 Nov 19 03:15 audit
drwxr-xr-x@  5 zero-suminc.  staff  160 Nov 19 05:40 calendar
drwxr-xr-x@ 25 zero-suminc.  staff  800 Nov 19 14:03 cut
drwxr-xr-x@ 12 zero-suminc.  staff  384 Nov 19 03:48 digest
drwxr-xr-x@  7 zero-suminc.  staff  224 Nov 19 02:45 doctor
drwxr-xr-x@ 17 zero-suminc.  staff  544 Nov 19 04:42 email
drwxr-xr-x@ 19 zero-suminc.  staff  608 Nov 19 03:15 gate
drwxr-xr-x@  5 zero-suminc.  staff  160 Nov 19 03:15 handoff
drwxr-xr-x@ 18 zero-suminc.  staff  576 Nov 19 05:01 intel
drwxr-xr-x@ 14 zero-suminc.  staff  448 Nov 19 04:23 judge
drwxr-xr-x@ 15 zero-suminc.  staff  480 Nov 19 07:48 learn
drwxr-xr-x@  8 zero-suminc.  staff  256 Nov 19 03:48 links
drwxr-xr-x@ 16 zero-suminc.  staff  512 Nov 19 07:37 measure
drwxr-xr-x@ 14 zero-suminc.  staff  448 Nov 19 16:38 ops
drwxr-xr-x@ 11 zero-suminc.  staff  352 Nov 19 06:52 plan
drwxr-xr-x@ 23 zero-suminc.  staff  736 Nov 19 14:01 product
drwxr-xr-x@ 11 zero-suminc.  staff  352 Nov 19 06:43 qc
drwxr-xr-x@ 14 zero-suminc.  staff  448 Nov 19 06:10 script
drwxr-xr-x@  5 zero-suminc.  staff  160 Nov 19 03:15 send
drwxr-xr-x@ 17 zero-suminc.  staff  544 Nov 19 04:23 stills
drwxr-xr-x@ 18 zero-suminc.  staff  576 Nov 19 17:37 verify

05-brand:
total 48
-rw-r--r--@ 1 zero-suminc.  staff  3457 Nov 19 03:11 brand.json
-rw-r--r--@ 1 zero-suminc.  staff  3528 Nov 19 03:10 claims.md
drwxr-xr-x@ 7 zero-suminc.  staff   224 Nov 19 02:31 fonts
-rw-r--r--@ 1 zero-suminc.  staff   850 Nov 19 02:33 lexicon.txt
-rw-r--r--@ 1 zero-suminc.  staff  3325 Nov 19 03:06 people.json
drwxr-xr-x@ 6 zero-suminc.  staff   192 Nov 19 02:54 references
-rw-r--r--@ 1 zero-suminc.  staff  4054 Nov 19 03:25 safe-zones.json
-rw-r--r--@ 1 zero-suminc.  staff  2620 Nov 19 02:33 voice.md

06-templates/motion:
total 0
drwxr-xr-x@  6 zero-suminc.  staff  192 Nov 19 02:47 _reports
drwxr-xr-x@  5 zero-suminc.  staff  160 Nov 19 02:39 _shared
drwxr-xr-x@  7 zero-suminc.  staff  224 Nov 19 03:31 _tests
drwxr-xr-x@  7 zero-suminc.  staff  224 Nov 19 03:31 _tools
drwxr-xr-x@ 10 zero-suminc.  staff  320 Nov 19 02:45 checklist-reveal
drwxr-xr-x@ 10 zero-suminc.  staff  320 Nov 19 02:45 counter
drwxr-xr-x@ 10 zero-suminc.  staff  320 Nov 19 02:45 day-label
drwxr-xr-x@ 10 zero-suminc.  staff  320 Nov 19 02:45 end-question
drwxr-xr-x@ 10 zero-suminc.  staff  320 Nov 19 02:45 hook-title
drwxr-xr-x@ 10 zero-suminc.  staff  320 Nov 19 02:45 lower-third
drwxr-xr-x@ 10 zero-suminc.  staff  320 Nov 19 02:45 name-reveal
drwxr-xr-x@ 10 zero-suminc.  staff  320 Nov 19 02:45 quote-card
drwxr-xr-x@ 10 zero-suminc.  staff  320 Nov 19 03:22 screen-frame-zoom
drwxr-xr-x@ 10 zero-suminc.  staff  320 Nov 19 02:45 split-compare
drwxr-xr-x@ 10 zero-suminc.  staff  320 Nov 19 02:45 timeline
drwxr-xr-x@ 10 zero-suminc.  staff  320 Nov 19 02:50 word-caption

data:
total 35576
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
-rw-r--r--@ 1 zero-suminc.  staff    3571 Nov 19 03:21 aeo_checks.jsonl
-rw-r--r--@ 1 zero-suminc.  staff   13032 Nov 19 03:20 creators.jsonl
-rw-r--r--@ 1 zero-suminc.  staff    3206 Nov 19 16:39 experiments.jsonl
-rw-r--r--@ 1 zero-suminc.  staff  102752 Nov 19 03:27 hooks.jsonl
-rw-r--r--@ 1 zero-suminc.  staff   43927 Nov 19 03:28 keywords.jsonl
-rw-r--r--@ 1 zero-suminc.  staff  164160 Nov 19 07:48 metrics.jsonl
-rw-r--r--@ 1 zero-suminc.  staff   57174 Nov 19 03:20 outliers.jsonl
-rw-r--r--@ 1 zero-suminc.  staff   17732 Nov 19 07:48 posts.jsonl
-rw-r--r--@ 1 zero-suminc.  staff    2514 Nov 19 16:39 reviews.jsonl
-rw-r--r--@ 1 zero-suminc.  staff  467070 Nov 19 16:44 runs.jsonl
-rw-r--r--@ 1 zero-suminc.  staff    6526 Nov 19 07:48 scripts.jsonl
-rw-r--r--@ 1 zero-suminc.  staff   92942 Nov 19 03:28 signals.jsonl
-rw-r--r--@ 1 zero-suminc.  staff   22856 Nov 19 07:48 specs.jsonl
-rw-r--r--@ 1 zero-suminc.  staff     485 Nov 19 05:19 spend.jsonl
-rw-r--r--@ 1 zero-suminc.  staff   33499 Nov 19 03:28 trends.jsonl
08-audit/acceptance-01/blind/still/carousel/pack/ledger.jsonl
08-audit/acceptance-01/blind/still/carousel/pack/.ledger.lock
08-audit/acceptance-01/blind/still/carousel/verdict.json
08-audit/acceptance-01/blind/still/carousel/pack/pack.json
08-audit/acceptance-01/blind/still/covers/pack/ledger.jsonl
08-audit/acceptance-01/blind/still/carousel/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/still/covers/verdict.json
08-audit/acceptance-01/blind/still/covers/pack/pack.json
08-audit/acceptance-01/blind/still/covers/pack/.ledger.lock
08-audit/acceptance-01/blind/still/carousel/pack/ballots/carbon.json
08-audit/acceptance-01/blind/still/carousel/pack/ballots/grok.json
08-audit/acceptance-01/blind/still/carousel/pack/ballots/opus.json
08-audit/acceptance-01/blind/still/carousel/pack/judges/grok/items/B/timeline.json
08-audit/acceptance-01/blind/still/carousel/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/still/carousel/pack/sealed/key.enc.json
08-audit/acceptance-01/blind/still/carousel/pack/judges/opus/items/B/timeline.json
08-audit/acceptance-01/blind/still/carousel/pack/judges/grok/items/E/timeline.json
08-audit/acceptance-01/blind/still/carousel/pack/judges/grok/items/C/timeline.json
08-audit/acceptance-01/blind/still/carousel/pack/judges/grok/items/D/timeline.json
08-audit/acceptance-01/blind/still/carousel/pack/judges/grok/items/B/frames/001.png
08-audit/acceptance-01/blind/still/carousel/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/still/carousel/pack/judges/grok/items/A/timeline.json
08-audit/acceptance-01/blind/still/carousel/pack/judges/opus/items/B/frames/001.png
08-audit/acceptance-01/blind/still/carousel/pack/judges/grok/items/E/frames/001.png
08-audit/acceptance-01/blind/still/covers/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/still/covers/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/still/covers/pack/ballots/carbon.json
08-audit/acceptance-01/blind/still/covers/pack/ballots/grok.json
08-audit/acceptance-01/blind/still/covers/pack/ballots/opus.json
08-audit/acceptance-01/blind/still/covers/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/still/covers/pack/sealed/key.enc.json
08-audit/acceptance-01/blind/still/carousel/pack/judges/grok/items/C/frames/001.png
08-audit/acceptance-01/blind/still/carousel/pack/judges/grok/items/D/frames/001.png
08-audit/acceptance-01/blind/still/carousel/pack/judges/grok/items/A/frames/001.png
08-audit/acceptance-01/blind/still/covers/pack/judges/grok/items/B/timeline.json
08-audit/acceptance-01/blind/still/carousel/pack/judges/opus/items/A/timeline.json
08-audit/acceptance-01/blind/still/carousel/pack/judges/carbon/items/B/timeline.json
08-audit/acceptance-01/blind/still/covers/pack/judges/grok/items/C/timeline.json
08-audit/acceptance-01/blind/still/covers/pack/judges/grok/items/A/timeline.json
08-audit/acceptance-01/blind/still/covers/pack/judges/grok/items/D/timeline.json
08-audit/acceptance-01/blind/still/carousel/pack/judges/opus/items/C/timeline.json
08-audit/acceptance-01/blind/still/carousel/pack/judges/opus/items/D/timeline.json
08-audit/acceptance-01/blind/still/covers/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/still/carousel/pack/judges/carbon/items/B/frames/001.png
08-audit/acceptance-01/blind/still/carousel/pack/judges/opus/items/A/frames/001.png
08-audit/acceptance-01/blind/still/carousel/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/still/covers/pack/judges/grok/items/A/frames/001.png
08-audit/acceptance-01/blind/still/carousel/pack/judges/opus/items/D/frames/001.png
08-audit/acceptance-01/blind/still/carousel/pack/judges/carbon/items/C/timeline.json
08-audit/acceptance-01/blind/still/covers/pack/judges/grok/items/D/frames/001.png
08-audit/acceptance-01/blind/still/carousel/pack/judges/opus/items/C/frames/001.png
08-audit/acceptance-01/blind/still/carousel/pack/judges/carbon/items/E/timeline.json
08-audit/acceptance-01/blind/still/covers/pack/judges/opus/items/C/timeline.json
08-audit/acceptance-01/blind/still/covers/pack/judges/opus/items/D/timeline.json
08-audit/acceptance-01/blind/still/carousel/pack/judges/carbon/items/D/timeline.json
08-audit/acceptance-01/blind/still/covers/pack/judges/opus/items/E/timeline.json
08-audit/acceptance-01/blind/still/covers/pack/judges/opus/items/A/timeline.json
08-audit/acceptance-01/blind/still/carousel/pack/judges/carbon/items/E/frames/001.png
08-audit/acceptance-01/blind/still/covers/pack/judges/opus/items/C/frames/001.png
08-audit/acceptance-01/blind/still/carousel/pack/judges/carbon/items/C/frames/001.png
08-audit/acceptance-01/blind/still/covers/pack/judges/grok/items/C/frames/001.png
08-audit/acceptance-01/blind/still/carousel/pack/judges/carbon/items/D/frames/001.png
08-audit/acceptance-01/blind/still/carousel/pack/judges/opus/items/E/timeline.json
08-audit/acceptance-01/blind/still/covers/pack/judges/grok/items/B/frames/001.png
08-audit/acceptance-01/blind/still/covers/pack/judges/opus/items/D/frames/001.png
08-audit/acceptance-01/blind/still/covers/pack/judges/opus/items/A/frames/001.png
08-audit/acceptance-01/blind/still/covers/pack/judges/grok/items/E/timeline.json
08-audit/acceptance-01/blind/still/carousel/pack/judges/carbon/items/A/timeline.json
08-audit/acceptance-01/blind/still/covers/pack/judges/opus/items/E/frames/001.png
08-audit/acceptance-01/blind/still/covers/pack/judges/opus/items/B/timeline.json
08-audit/acceptance-01/blind/still/carousel/pack/judges/carbon/items/A/frames/001.png
08-audit/acceptance-01/blind/still/covers/pack/judges/opus/items/B/frames/001.png
08-audit/acceptance-01/blind/still/covers/pack/judges/carbon/items/D/timeline.json
08-audit/acceptance-01/blind/still/covers/pack/judges/carbon/items/A/timeline.json
08-audit/acceptance-01/blind/still/carousel/pack/judges/opus/items/E/frames/001.png
08-audit/acceptance-01/blind/still/covers/pack/judges/carbon/items/C/timeline.json
08-audit/acceptance-01/blind/still/covers/pack/judges/grok/items/E/frames/001.png
08-audit/acceptance-01/blind/still/covers/pack/judges/carbon/items/B/timeline.json
08-audit/acceptance-01/blind/still/covers/pack/judges/carbon/items/A/frames/001.png
08-audit/acceptance-01/blind/still/covers/pack/judges/carbon/items/D/frames/001.png
08-audit/acceptance-01/blind/still/covers/pack/judges/carbon/items/C/frames/001.png
08-audit/acceptance-01/blind/still/covers/pack/judges/carbon/items/E/timeline.json
08-audit/acceptance-01/blind/still/covers/pack/judges/carbon/items/B/frames/001.png
08-audit/acceptance-01/blind/still/covers/pack/judges/carbon/items/E/frames/001.png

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
/bin/zsh -lc 'cat 07-outputs/acceptance-01/day01/{change-request-v2.json,recovery-test.json,approval-demo.json}' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{
  "from_version": 1,
  "limit_s": 600,
  "note": "use L3-t3",
  "resolved": [],
  "schema": "change-request-v1",
  "to_version": 2,
  "v1_manifest_sha256": "7ff423bf49e82ad30762fe2e1662910e5b8c8f731ee28646474165a88c8b72ce",
  "v1_unchanged": true,
  "v2_manifest_sha256": "29749e9d18718751f3b7dc170784c7ed82b31d0baf3edd524f1e577b360b1074",
  "wall_s": 136.0,
  "within_limit": true
}
{
  "after_kill": {
    "exit": -9,
    "final_exists": false,
    "killed_after_s": 12.4,
    "out_dir": [],
    "partials_left_behind": [
      "work/staging/.render.partial.hf-transaction-eeXCej"
    ]
  },
  "day": 1,
  "edl_replay": {
    "day": 1,
    "edl_sha256": "71e7acc68edcd89fd714462f13a4cf5e59de1a2488916d3ab33ffa974191b3b6",
    "identical_edl": true,
    "model_calls": 0,
    "network": "none used: whisper, ffmpeg and file reads only",
    "schema": "replay-v1",
    "stored_edl_sha256": "71e7acc68edcd89fd714462f13a4cf5e59de1a2488916d3ab33ffa974191b3b6",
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
    "seconds": 16.3,
    "sha256": "5c06edc369f0710f4e14d32f3b0a76cb872ab55656cab6b57747f5c738f068e1",
    "staging_dir_left": false
  },
  "schema": "recovery-test-v1",
  "version": 3
}
{
  "changed_fields": [
    "files[0].bytes",
    "files[0].sha256",
    "files[1].bytes",
    "files[1].role",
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
      "short": "a450534f048d",
      "step": "v1 registered and approved by a person (rehearsal Slack reply)"
    },
    {
      "allowed": false,
      "changed": [
        "files[0].bytes",
        "files[0].sha256",
        "files[1].bytes",
        "files[1].role",
        "files[1].sha256",
        "files[2].bytes",
        "files[2].role",
        "files[2].sha256",
        "payload.final_sha256",
        "payload.version"
      ],
      "reasons": [
        "request differs from the approved version a450534f048d (changed: files[0].bytes, files[0].sha256, files[1].bytes, files[1].role, files[1].sha256, files[2].bytes, files[2].role, files[2].sha256, payload.final_sha256, payload.version); approvals bind to exact bytes, so a new approval is needed",
        "no person has approved 73fd82443411"
      ],
      "short": "73fd82443411",
      "step": "v2 presented before it is registered: refused, approvals bind to exact bytes"
    },
    {
      "allowed": false,
      "changed": [],
      "reasons": [
        "no person has approved 73fd82443411"
      ],
      "short": "73fd82443411",
      "step": "v2 registered, nobody has approved it yet"
    },
    {
      "allowed": false,
      "changed": [
        "files[0].bytes",
        "files[0].sha256",
        "files[1].bytes",
        "files[1].role",
        "files[1].sha256",
        "files[2].bytes",
        "files[2].role",
        "files[2].sha256",
        "payload.final_sha256",
        "payload.version"
      ],
      "reasons": [
        "a450534f048d is an old version: 73fd82443411 replaced it (changed: files[0].bytes, files[0].sha256, files[1].bytes, files[1].role, files[1].sha256, files[2].bytes, files[2].role, files[2].sha256, payload.final_sha256, payload.version)",
        "approval apr_da7930f3cce4458d3141 is void"
      ],
      "short": "a450534f048d",
      "step": "v1's old approval used again after v2 exists"
    },
    {
      "allowed": true,
      "changed": [],
      "reasons": [],
      "short": "73fd82443411",
      "step": "v2 approved by its own reply"
    },
    {
      "allowed": false,
      "changed": [
        "files[0].bytes",
        "files[0].sha256",
        "files[1].bytes",
        "files[1].role",
        "files[1].sha256",
        "files[2].bytes",
        "files[2].role",
        "files[2].sha256",
        "payload.final_sha256",
        "payload.version"
      ],
      "reasons": [
        "a450534f048d is an old version: 73fd82443411 replaced it (changed: files[0].bytes, files[0].sha256, files[1].bytes, files[1].role, files[1].sha256, files[2].bytes, files[2].role, files[2].sha256, payload.final_sha256, payload.version)",
        "approval apr_da7930f3cce4458d3141 is void"
      ],
      "short": "a450534f048d",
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
          "a450534f048d is superseded by a newer registration of cut-day01"
        ]
      },
      "v2": {
        "tick_approver": null,
        "tick_ok": false,
        "tick_reasons": [
          "73fd82443411: no review card on slack_thread"
        ]
      }
    },
    {
      "step": "v2 replied",
      "v1": {
        "tick_approver": null,
        "tick_ok": false,
        "tick_reasons": [
          "a450534f048d is superseded by a newer registration of cut-day01"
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
  "v1_digest": "a450534f048da7598d9b156c71d5eedb99baa291a292a960ff7034c148b0db74",
  "v2_digest": "73fd82443411dc29e4b9ccb72709dc8ea294d95aebc039b763230750c23f2416"
}

exec
/bin/zsh -lc "cat 07-outputs/acceptance-01/day01/v1/{redactions.json,judge.json} 07-outputs/acceptance-01/day01/seeded-tests.json; jq 'keys' 07-outputs/acceptance-01/day01/v1/{qc,edl,inputs}.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
    "video_sha256": "36ea516c94cf140ba610cb05acbe193ead6e4b4d2b452977b760300db134dc2d"
  },
  "first_pass": {
    "frames": 44,
    "hits": []
  },
  "fps": 2,
  "frames": 44,
  "frames_expected": 43,
  "hits": [],
  "human_tick": null,
  "human_tick_note": "HUMAN: a person ticks this box on review.html (it exports a tick file) and replies on the Slack card. The scan cannot tick it.",
  "human_tick_text": "I looked for anything private",
  "jev_expected": 8,
  "jev_frames": 8,
  "jev_note": "8 frames, highest p(secret) 0.31",
  "jev_ok": true,
  "jev_p": {
    "0.0": 0.27,
    "12.0": 0.09,
    "15.0": 0.04,
    "18.0": 0.08,
    "21.0": 0.08,
    "3.0": 0.07,
    "6.0": 0.31,
    "9.0": 0.06
  },
  "masked_hits": 0,
  "masks": [],
  "ocr_frames": 44,
  "pending_masks": [],
  "review": [],
  "schema": "redactions-v1",
  "unmasked_hits": 0,
  "video": "final-9x16.mp4",
  "video_sha256": "6bf6bdad8e7f6e28df8813dc3a8b627b7431e5adc0a17839ab6dac038aa13719"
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
  "all_caught": true,
  "day": 1,
  "pack": "v3",
  "ran_at": "2026-11-19T22:46:18Z",
  "schema": "seeded-tests-v1",
  "tests": [
    {
      "caught": true,
      "clean_control": {
        "heard": "One company. We do. Not. Have a name yet. We are building it",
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
      "seconds": 9.0,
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
        "highest_p": 0.99,
        "note": "8 frames, highest p(secret) 0.99",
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
      "seconds": 46.6,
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
      "seconds": 35.1,
      "split_cues_hit": true,
      "squashed_hit": true,
      "text_control_hit": false,
      "text_hit": true,
      "title": "a withheld product name in a caption or on a frame must fail rule 6"
    }
  ]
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

exec
/bin/zsh -lc "cat 05-brand/brand.json; cat 07-outputs/acceptance-01/product/rights.json; jq 'keys' 07-outputs/acceptance-01/product/{jev.json,scenes.json,manifest.json,claimcheck.json}; ls -l 07-outputs/acceptance-01/day01/seeded; ls -l 03-pipelines/{product,qc,cut}" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 19ms:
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
{
  "ai_disclosure": "b-roll: one AI-generated clip (Seedance 2.0 via Higgsfield, abstract, no person, no UI). Copy and layout written by Claude; the music is code-generated. The product screens are recreations of real captures, labelled simplified on screen.",
  "inputs": [
    "05-brand/brand.json",
    "05-brand/fonts (Cormorant Garamond, Inter, Roboto Mono; OFL 1.1)",
    "06-templates/video/product-v1/template.py",
    "07-outputs/acceptance-01/product/capture (screen captures of the zs-business owner dashboard build 26a948cc7097)",
    "assets/audio/product-bed-*.m4a (original, code-synthesised in 03-pipelines/product/music.py)",
    "assets/generated/broll-01/clip.mp4 (ast_7501ab0efcc7ac80ed0b, Higgsfield job 25e3ae18-61c0-485d-85e1-00c825b1b83d)"
  ],
  "internal_rehearsal": true,
  "job_ids": [
    "25e3ae18-61c0-485d-85e1-00c825b1b83d"
  ],
  "licence": "Own work; fonts SIL OFL 1.1; b-roll under the Higgsfield account terms (a person confirms commercial use before any public post); music is original code",
  "scope": "Internal acceptance example. A person approves claims.md and the film before any public post (BRIEF rule 6). Not for posting.",
  "source": "Own layout built from screen captures of the pilot build (invented business), one generated b-roll clip, and an original synthesised music bed"
}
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
  "claims",
  "created_at",
  "inputs",
  "jev",
  "judges",
  "min_p_supported",
  "note",
  "passed",
  "schema",
  "sol",
  "version"
]
total 680
-rw-r--r--@ 1 zero-suminc.  staff  175138 Nov 19 14:45 planted-secret-frame.png
-rw-r--r--@ 1 zero-suminc.  staff  168134 Nov 19 14:45 planted-secret-masked.png
03-pipelines/cut:
total 504
-rw-r--r--@  1 zero-suminc.  staff   3271 Nov 19 05:57 PIPELINE.md
-rw-r--r--@  1 zero-suminc.  staff     90 Nov 19 05:02 __init__.py
drwxr-xr-x@ 19 zero-suminc.  staff    608 Nov 19 14:17 __pycache__
-rw-r--r--@  1 zero-suminc.  staff   5615 Nov 19 06:45 cli.py
-rw-r--r--@  1 zero-suminc.  staff   9174 Nov 19 05:06 common.py
-rw-r--r--@  1 zero-suminc.  staff   5148 Nov 19 05:36 ctc_worker.py
-rw-r--r--@  1 zero-suminc.  staff   4317 Nov 19 05:04 draw_worker.py
-rw-r--r--@  1 zero-suminc.  staff  11682 Nov 19 06:28 edl.py
-rw-r--r--@  1 zero-suminc.  staff   5546 Nov 19 06:34 ingest.py
-rw-r--r--@  1 zero-suminc.  staff   2547 Nov 19 05:22 jev.py
-rw-r--r--@  1 zero-suminc.  staff   9044 Nov 19 06:36 pack.py
-rw-r--r--@  1 zero-suminc.  staff   1043 Nov 19 05:48 plant_worker.py
-rw-r--r--@  1 zero-suminc.  staff   5623 Nov 19 14:07 provenance.py
-rw-r--r--@  1 zero-suminc.  staff   9023 Nov 19 14:03 rehearsal.py
-rw-r--r--@  1 zero-suminc.  staff   6060 Nov 19 14:01 rehearsal_script.py
-rw-r--r--@  1 zero-suminc.  staff  21233 Nov 19 14:17 render.py
-rw-r--r--@  1 zero-suminc.  staff   6818 Nov 19 06:46 review.py
-rw-r--r--@  1 zero-suminc.  staff  33250 Nov 19 14:05 run.py
-rw-r--r--@  1 zero-suminc.  staff  28932 Nov 19 06:50 seeded.py
-rw-r--r--@  1 zero-suminc.  staff  14540 Nov 19 06:36 sensitive.py
-rw-r--r--@  1 zero-suminc.  staff  10518 Nov 19 05:13 takes.py
drwxr-xr-x@  7 zero-suminc.  staff    224 Nov 19 14:43 tests
-rw-r--r--@  1 zero-suminc.  staff  11792 Nov 19 06:27 timing.py

03-pipelines/product:
total 456
-rw-r--r--@  1 zero-suminc.  staff   5761 Nov 19 15:07 PIPELINE.md
-rw-r--r--@  1 zero-suminc.  staff      0 Nov 19 07:29 __init__.py
drwxr-xr-x@ 19 zero-suminc.  staff    608 Nov 19 14:44 __pycache__
-rw-r--r--@  1 zero-suminc.  staff  17334 Nov 19 08:54 build.py
-rw-r--r--@  1 zero-suminc.  staff  15204 Nov 19 08:35 capture.py
-rw-r--r--@  1 zero-suminc.  staff  22911 Nov 19 08:32 checks.py
-rw-r--r--@  1 zero-suminc.  staff  19810 Nov 19 14:44 claimcheck.py
-rw-r--r--@  1 zero-suminc.  staff  10866 Nov 19 14:27 claims.py
-rw-r--r--@  1 zero-suminc.  staff   6480 Nov 19 14:01 cli.py
-rw-r--r--@  1 zero-suminc.  staff    209 Nov 19 08:35 demo-origins.json
-rw-r--r--@  1 zero-suminc.  staff  14196 Nov 19 14:23 fidelity.py
-rw-r--r--@  1 zero-suminc.  staff   4018 Nov 19 07:50 footage.py
-rw-r--r--@  1 zero-suminc.  staff  17497 Nov 19 08:39 jevcheck.py
-rw-r--r--@  1 zero-suminc.  staff   6102 Nov 19 07:42 music.py
-rw-r--r--@  1 zero-suminc.  staff   9942 Nov 19 14:31 plan.py
-rw-r--r--@  1 zero-suminc.  staff   3017 Nov 19 08:32 procs.py
-rw-r--r--@  1 zero-suminc.  staff  17115 Nov 19 08:40 qc.py
-rw-r--r--@  1 zero-suminc.  staff   6667 Nov 19 08:48 render.py
-rw-r--r--@  1 zero-suminc.  staff   9227 Nov 19 08:48 revise.py
drwxr-xr-x@  7 zero-suminc.  staff    224 Nov 19 14:47 tests
-rw-r--r--@  1 zero-suminc.  staff   9253 Nov 19 08:51 tick.py

03-pipelines/qc:
total 176
-rw-r--r--@ 1 zero-suminc.  staff   1980 Nov 19 05:31 PIPELINE.md
-rw-r--r--@ 1 zero-suminc.  staff     67 Nov 19 05:02 __init__.py
drwxr-xr-x@ 7 zero-suminc.  staff    224 Nov 19 14:57 __pycache__
-rw-r--r--@ 1 zero-suminc.  staff  49301 Nov 19 14:26 checks.py
-rw-r--r--@ 1 zero-suminc.  staff   1739 Nov 19 06:44 cli.py
-rw-r--r--@ 1 zero-suminc.  staff   4319 Nov 19 06:50 pixels.py
-rw-r--r--@ 1 zero-suminc.  staff   8953 Nov 19 14:56 runner.py
drwxr-xr-x@ 6 zero-suminc.  staff    192 Nov 19 06:57 tests
-rw-r--r--@ 1 zero-suminc.  staff   4059 Nov 19 06:43 tick.py

exec
/bin/zsh -lc "ls -la 06-templates/motion/{_reports,day-label}; jq '.types.still' 08-audit/acceptance-01/blind/calibration.json; jq '{keys:keys,type,asset,subject,passed,judges:(.judges|if type==\"object\" then keys else type end)}' 08-audit/acceptance-01/blind/still/{carousel,covers}/verdict.json; cat 07-outputs/acceptance-01/day01/v1/blocks.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
06-templates/motion/_reports:
total 1968
drwxr-xr-x@  6 zero-suminc.  staff     192 Nov 19 02:47 .
drwxr-xr-x@ 19 zero-suminc.  staff     608 Nov 19 03:22 ..
-rw-r--r--@  1 zero-suminc.  staff   36668 Nov 19 03:28 check-all.txt
-rw-r--r--@  1 zero-suminc.  staff  560563 Nov 19 03:28 contact-sheet.png
-rw-r--r--@  1 zero-suminc.  staff  399141 Nov 19 03:33 rebrand-before-after.png
-rw-r--r--@  1 zero-suminc.  staff    6842 Nov 19 03:33 rebrand-test.json

06-templates/motion/day-label:
total 200
drwxr-xr-x@ 10 zero-suminc.  staff    320 Nov 19 02:45 .
drwxr-xr-x@ 19 zero-suminc.  staff    608 Nov 19 03:22 ..
-rw-r--r--@  1 zero-suminc.  staff   7983 Nov 19 02:47 block.html
-rw-------@  1 zero-suminc.  staff  16743 Nov 19 03:28 frame-000.png
-rw-------@  1 zero-suminc.  staff  13639 Nov 19 03:28 frame-025.png
-rw-------@  1 zero-suminc.  staff  13328 Nov 19 03:28 frame-050.png
-rw-------@  1 zero-suminc.  staff  13328 Nov 19 03:28 frame-075.png
-rw-------@  1 zero-suminc.  staff  13328 Nov 19 03:28 frame-100.png
-rw-r--r--@  1 zero-suminc.  staff    721 Nov 19 02:45 params.schema.json
-rw-r--r--@  1 zero-suminc.  staff   1570 Nov 19 02:45 reference.json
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
{
  "keys": [
    "candidate_sha256",
    "checked_at",
    "example_id",
    "failures",
    "families_passed",
    "judges",
    "modality",
    "pack",
    "pack_id",
    "passed",
    "revision",
    "rule",
    "subject_id",
    "type"
  ],
  "type": "still",
  "asset": null,
  "subject": null,
  "passed": false,
  "judges": [
    "carbon",
    "grok",
    "opus"
  ]
}
{
  "keys": [
    "candidate_sha256",
    "checked_at",
    "example_id",
    "failures",
    "families_passed",
    "judges",
    "modality",
    "pack",
    "pack_id",
    "passed",
    "revision",
    "rule",
    "subject_id",
    "type"
  ],
  "type": "still",
  "asset": null,
  "subject": null,
  "passed": false,
  "judges": [
    "carbon",
    "grok",
    "opus"
  ]
}
{
  "blocks": [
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
    },
    {
      "block": "timeline",
      "composition": "compositions/timeline.html",
      "composition_sha256": "aec025b813158e0de3cfdd954d8e1d4e3a7041fada562e22a8d4f19e0e9c6623",
      "dur_s": 3.469,
      "end_frame": 302,
      "end_s": 10.073,
      "instance": "timeline",
      "start_frame": 198,
      "start_s": 6.604,
      "template": "06-templates/motion/timeline/block.html",
      "template_sha256": "1f3a5d4ebae0f98f9de2aae053b4d30bf8fd456546ac3c7e972ebfbbf7a79626",
      "vars": {
        "steps": "Film|Cut",
        "title": "Our daily loop"
      }
    },
    {
      "block": "checklist-reveal",
      "composition": "compositions/checklist-reveal.html",
      "composition_sha256": "de96fc514bba88a3ae0a15a4e542c815eff34e2b172806629e97179879fcdae7",
      "dur_s": 5.068,
      "end_frame": 452,
      "end_s": 15.073,
      "instance": "checklist-reveal",
      "start_frame": 300,
      "start_s": 10.005,
      "template": "06-templates/motion/checklist-reveal/block.html",
      "template_sha256": "18452832e4d960dc66c6b8cdad557b72727f799159ae36105af4e8750d6cdc8d",
      "vars": {
        "items": "Doctor|Secrets scan",
        "title": "Checks we ran"
      }
    },
    {
      "block": "end-question",
      "composition": "compositions/end-question.html",
      "composition_sha256": "e917a333efe3a001bfb666e8e7bd72936fab51596fb485af22ae3a0e31852536",
      "dur_s": 2.806,
      "end_frame": 657,
      "end_s": 21.899,
      "instance": "end-question",
      "start_frame": 573,
      "start_s": 19.093,
      "template": "06-templates/motion/end-question/block.html",
      "template_sha256": "34fc742a94ad3ca7d93ca3bdb60bc536719ab14838a38c95b2fae11f9e74100b",
      "vars": {
        "question": "What should we build *next*?"
      }
    }
  ],
  "distinct_blocks": [
    "checklist-reveal",
    "day-label",
    "end-question",
    "hook-title",
    "timeline",
    "word-caption"
  ],
  "duration": 21.9,
  "final_sha256": "6bf6bdad8e7f6e28df8813dc3a8b627b7431e5adc0a17839ab6dac038aa13719",
  "fps": 30,
  "schema": "blocks-v1",
  "template": "daily-v1"
}

exec
/bin/zsh -lc "python3 -Bc 'import json,collections;rows=list(map(json.loads,open(\"08-audit/acceptance-01/decisions.jsonl\"))); print(rows[0].keys()); print(*[str(v)[:1200] for v in rows if any(w in str(v).lower() for w in [\"90 s\",\"privacy\",\"private\",\"timed\",\"unfamiliar\",\"D8\",\"D6\"])],sep=\"\\n\"); print(collections.Counter(r.get(\"actor\",r.get(\"author\")) for r in rows))'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
dict_keys(['carrier', 'digest', 'files', 'how', 'id', 'kind', 'reason', 'rubric', 'state', 'what', 'who'])
{'carrier': 'decisions', 'digest': '660a156d5eb1', 'files': {'07-outputs/acceptance-01/day01/v1/caption-ig.txt': 'cbbe2b8328a8d37495ba221bb6d85b20a58d4fa07e3f3e10737c9cf44c5c1f05', '07-outputs/acceptance-01/day01/v1/caption-tiktok.txt': '6cb6947c153fdffc0f59460aa6ff5fa7a0363c8898a14385633864ed18dc27f5', '07-outputs/acceptance-01/day01/v1/captions.vtt': '39426604f94fa9defbcbed3b0848d4f1a34964b11458b3c5f7ef31d581e6597d', '07-outputs/acceptance-01/day01/v1/final-9x16.mp4': '6bf6bdad8e7f6e28df8813dc3a8b627b7431e5adc0a17839ab6dac038aa13719', '07-outputs/acceptance-01/day01/v1/proof-shot.png': 'eaeb78094670a80bb15ef0acb02c1ae8173a9e8d46956db41f4eb1d0252979fe', '07-outputs/acceptance-01/day01/v1/review.html': 'c7eea48467a19e4bb04eb55e733df9279b41a2fddcec69507b80907d0928a0ab', '07-outputs/acceptance-01/day01/v1/rights.json': '1972682d363ec54b889753542f9ad883275691b1b6d0d584e6d23f04398dc8eb'}, 'how': 'reply exactly `approve 660a156d5eb1` in the card thread (#agent-inbox)', 'id': 'D8-timed-review', 'kind': 'outstanding', 'reason': 'no recorded decision', 'rubric': ['D8'], 'state': 'outstanding', 'what': 'A person who did not build the pack finds the proof shot, the rights line and both capti
{'carrier': 'gate ledger via qc/tick.py verify_tick', 'how': 'approval of final-9x16.mp4 bytes in the gate ledger (the same approval as B3)', 'id': 'D6-private-tick', 'kind': 'external', 'rubric': ['D6'], 'state': 'outstanding', 'what': "A person watches the whole final file with sound and approves the exact bytes: 'I looked for anything private'.", 'who': ['devin', 'alex', 'meagan']}
{'carrier': 'own', 'id': 'email:H6', 'kind': 'outstanding', 'rubric': [], 'source': '07-outputs/acceptance-01/email/HUMAN-needed.json', 'what': 'Put real recipient addresses in the private directory (ZS_EMAIL_DIRECTORY, outside this repo) and the commitment key in ZS Vault (ZS_EMAIL_COMMIT_KEY).', 'who': 'directory file, vault entry'}
{'carrier': 'own', 'id': 'day01:D8.reviewer_90s', 'kind': 'outstanding', 'rubric': [], 'source': '07-outputs/acceptance-01/day01/human-open.json', 'what': 'A person who did not build the pack opens review.html and finds the proof shot, the rights line and the captions in 90 seconds or less; a second person times it.', 'who': 'a person'}
{'carrier': 'own', 'id': 'day01:D6.human_tick', 'kind': 'outstanding', 'rubric': [], 'source': '07-outputs/acceptance-01/day01/human-open.json', 'what': "A person watches the whole final file with sound and confirms nothing private or sensitive shows or is said (sensitive.human_tick). The tick counts only when the approval gate's ledger holds a person's approval of the exact final-9x16.mp4 bytes (qc/tick.py verify_tick); a file in the pack, tick.json or the page checkbox never ticks it.", 'who': 'a person'}
{'carrier': 'own', 'id': 'day01:D3.safe_zone_phone', 'kind': 'outstanding', 'rubric': [], 'source': '07-outputs/acceptance-01/day01/human-open.json', 'what': 'Platform safe-zone bands are measured values (adopted_pending_phone_confirmation). A person checks a private Instagram and TikTok draft against them.', 'who': 'a person'}
Counter({None: 41})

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
/bin/zsh -lc "jq '{rules,quiet_words,tick,needs_person,source_checks:[.checks[]|select((.id//.name//\"\")|test(\"truth|provenance|event|generated|name|price|quiet\";\"i\"))]}' 07-outputs/acceptance-01/day01/v{1,2}/qc.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{
  "rules": [
    {
      "how": "static scan of 26 pipeline modules for network clients and posting hosts; the pack ends at a handoff request",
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
  "quiet_words": {
    "lost": [],
    "lost_negations": [],
    "misheard": [],
    "removed_problems": [],
    "speech_ref_db": -8.5,
    "unresolved": []
  },
  "tick": null,
  "needs_person": [
    "sensitive.human_tick"
  ],
  "source_checks": [
    {
      "detail": "[]",
      "id": "truth.negation",
      "level": "required",
      "limit": "0",
      "name": "no negation lost from the speech (quiet-word check)",
      "pass": true,
      "rubric": "D6",
      "value": "0 lost"
    },
    {
      "detail": "[]",
      "id": "truth.quiet_words",
      "level": "required",
      "limit": "0 unresolved",
      "name": "every caption word is audible; every lost content word has an editor decision",
      "pass": true,
      "rubric": "D6",
      "value": "0 lost, 0 misheard by the transcript only"
    },
    {
      "detail": "[]",
      "id": "truth.removed_words",
      "level": "required",
      "limit": "0",
      "name": "every spoken word that is not on screen is recorded; none is a negation or an undecided content word",
      "pass": true,
      "rubric": "D6",
      "value": "62 spoken words examined, 0 problems"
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
    }
  ]
}
{
  "rules": [
    {
      "how": "static scan of 26 pipeline modules for network clients and posting hosts; the pack ends at a handoff request",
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
  "quiet_words": {
    "lost": [],
    "lost_negations": [],
    "misheard": [],
    "removed_problems": [],
    "speech_ref_db": -8.5,
    "unresolved": []
  },
  "tick": null,
  "needs_person": [
    "sensitive.human_tick"
  ],
  "source_checks": [
    {
      "detail": "[]",
      "id": "truth.negation",
      "level": "required",
      "limit": "0",
      "name": "no negation lost from the speech (quiet-word check)",
      "pass": true,
      "rubric": "D6",
      "value": "0 lost"
    },
    {
      "detail": "[]",
      "id": "truth.quiet_words",
      "level": "required",
      "limit": "0 unresolved",
      "name": "every caption word is audible; every lost content word has an editor decision",
      "pass": true,
      "rubric": "D6",
      "value": "0 lost, 0 misheard by the transcript only"
    },
    {
      "detail": "[]",
      "id": "truth.removed_words",
      "level": "required",
      "limit": "0",
      "name": "every spoken word that is not on screen is recorded; none is a negation or an undecided content word",
      "pass": true,
      "rubric": "D6",
      "value": "63 spoken words examined, 0 problems"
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
    }
  ]
}

exec
/bin/zsh -lc "jq '{source,transcript_ref,note,script:.script[0:2]}' 07-outputs/acceptance-01/day01/v1/inputs.json; cat 07-outputs/acceptance-01/day01/v1/{rights.json,cut-sheet.md}" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
jq: error (at 07-outputs/acceptance-01/day01/v1/inputs.json:1137): Cannot index object with object ({"start":0,"end":2})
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
/bin/zsh -lc "jq '{ai_generated,higgsfield,footage,hook_media,outputs:(.outputs[0:1])}' 07-outputs/acceptance-01/product/manifest.json; jq '{judge,note,labels,options,versions:(.versions|keys)}' 07-outputs/acceptance-01/product/jev.json; cat data/spend.jsonl; jq '{keys:keys, note, first:(.versions|to_entries|first|.value|if type==\"object\" then keys else type end)}' 07-outputs/acceptance-01/stills/jev.json; jq '{flags,formatnames:(.formats|keys)}' 07-outputs/acceptance-01/product/scenes.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{
  "ai_generated": true,
  "higgsfield": [
    {
      "cost_probe": "reused, not regenerated: no credits spent by this run",
      "credits": 22.5,
      "job_id": "25e3ae18-61c0-485d-85e1-00c825b1b83d",
      "model": "seedance_2_0",
      "prompt": "Slow locked-off macro shot of a machined block of dark graphite metal on a seamless near-black studio surface. A single thin line of violet light travels slowly across its brushed surface like an inspection beam, catching fine texture and a few drifting dust particles. Shallow depth of field, a soft violet glow far behind, restrained, cinematic, steady camera. Avoid: no people, no hands, no faces, no screens, no interface, no text, no logos."
    }
  ],
  "footage": {
    "kind": "internal_rehearsal",
    "note": "hook is broll-01; all product screens are recreations of screen captures"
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
  "outputs": [
    {
      "bytes": 73389078,
      "path": "film-16x9.mp4",
      "role": "film-16x9",
      "sha256": "29dfb511712df273a7b72f61db20c735df46ba739cf281b0405c17b1ef6b0a11"
    }
  ]
}
{
  "judge": "TypeSafe Jev (jev-latest) via jev-decide",
  "note": "Frames sent to Jev are resized PNGs without metadata (jev-frames/). Probabilities are Jev's own. Each call's prompt carries the image digest; `validate` recomputes everything from the shipped files and requires the calls in data/runs.jsonl.",
  "labels": {
    "opt1": "The same reply after approval: marked Approved and queued, and no approve button left to press.",
    "opt2": "A wide landscape screen showing a list of customer conversations (rows with a name and status chips such as Needs reply), with no single thread open and no phone.",
    "opt3": "A reply that has been saved as a draft and is waiting, with Discard and Approve and queue buttons offered.",
    "opt4": "A narrow, tall, portrait phone-sized screen showing the conversation list in one column, with a row of tabs at the bottom.",
    "opt5": "A page of helpers: a card for a helper that follows up on website requests, with a note that nothing they write is sent until an owner approves it.",
    "opt6": "One customer's conversation open: their request with a booked showroom visit, and an empty reply box with a Save draft button below it."
  },
  "options": {
    "agents": "A page of helpers: a card for a helper that follows up on website requests, with a note that nothing they write is sent until an owner approves it.",
    "approved-queued": "The same reply after approval: marked Approved and queued, and no approve button left to press.",
    "draft-saved": "A reply that has been saved as a draft and is waiting, with Discard and Approve and queue buttons offered.",
    "inbox-list": "A wide landscape screen showing a list of customer conversations (rows with a name and status chips such as Needs reply), with no single thread open and no phone.",
    "phone-inbox": "A narrow, tall, portrait phone-sized screen showing the conversation list in one column, with a row of tabs at the bottom.",
    "thread-open": "One customer's conversation open: their request with a booked showroom visit, and an empty reply box with a Save draft button below it."
  },
  "versions": [
    "v1",
    "v2"
  ]
}
{"amount": 22.5, "cost_probe": "2026-11-19T11:59:02Z higgsfield generate cost seedance_2_0 (5s 720p 16:9, no audio): 22.5 credits", "created_at": "2026-11-19T12:02:08.081Z", "id": "spn_238634860ee31427ecc4", "idempotency_key": "higgsfield:25e3ae18-61c0-485d-85e1-00c825b1b83d", "job_id": "25e3ae18-61c0-485d-85e1-00c825b1b83d", "model": "seedance_2_0", "package": "P07", "purpose": "B-roll for the Day 1 or product film (inspection beam over graphite, no person, no UI)", "rights_note": "internal record; no third-party material", "source_url": "internal:engine", "unit": "credits", "vendor": "higgsfield"}
{"amount": 0.05, "approved_ref": "~/.claude/billing-lanes.md: DeepSeek standing default for bulk generation (Devin 2026-10-05)", "created_at": "2026-11-19T13:36:47.549Z", "id": "spn_5347a26018a303c89d4a", "idempotency_key": "script-20261119T133442Z-9f1c74:hook-variants-day04:spend", "model": "deepseek-flash", "purpose": "script:hook-variants-day04", "rights_note": "internal record; no third-party material", "run_id": "script-20261119T133442Z-9f1c74", "source_url": "internal:engine", "unit": "usd", "vendor": "deepseek"}
{"amount": 0.05, "approved_ref": "~/.claude/billing-lanes.md: DeepSeek standing default for bulk generation (Devin 2026-10-05)", "created_at": "2026-11-19T13:36:47.558Z", "id": "spn_ed10813546a4806073fa", "idempotency_key": "script-20261119T133442Z-9f1c74:hook-variants-day02:spend", "model": "deepseek-flash", "purpose": "script:hook-variants-day02", "rights_note": "internal record; no third-party material", "run_id": "script-20261119T133442Z-9f1c74", "source_url": "internal:engine", "unit": "usd", "vendor": "deepseek"}
{"amount": 0.05, "approved_ref": "~/.claude/billing-lanes.md: DeepSeek standing default for bulk generation (Devin 2026-10-05)", "created_at": "2026-11-19T13:36:47.568Z", "id": "spn_d588e751ff74e5630ed9", "idempotency_key": "script-20261119T133442Z-9f1c74:hook-variants-day03:spend", "model": "deepseek-flash", "purpose": "script:hook-variants-day03", "rights_note": "internal record; no third-party material", "run_id": "script-20261119T133442Z-9f1c74", "source_url": "internal:engine", "unit": "usd", "vendor": "deepseek"}
{"amount": 0.05, "approved_ref": "~/.claude/billing-lanes.md: DeepSeek standing default for bulk generation (Devin 2026-10-05)", "created_at": "2026-11-19T13:36:47.578Z", "id": "spn_0d014c0b48621c45de12", "idempotency_key": "script-20261119T133442Z-9f1c74:hook-variants-day01:spend", "model": "deepseek-flash", "purpose": "script:hook-variants-day01", "rights_note": "internal record; no third-party material", "run_id": "script-20261119T133442Z-9f1c74", "source_url": "internal:engine", "unit": "usd", "vendor": "deepseek"}
{"amount": 0.05, "approved_ref": "~/.claude/billing-lanes.md: DeepSeek standing default for bulk generation (Devin 2026-10-05)", "created_at": "2026-11-19T13:47:14.274Z", "id": "spn_3c296c710ee7eed746fa", "idempotency_key": "script-20261119T133442Z-9f1c74:hook-variants-day05:spend", "model": "deepseek-flash", "purpose": "script:hook-variants-day05", "rights_note": "internal record; no third-party material", "run_id": "script-20261119T133442Z-9f1c74", "source_url": "internal:engine", "unit": "usd", "vendor": "deepseek"}
{"amount": 0.05, "approved_ref": "~/.claude/billing-lanes.md: DeepSeek standing default for bulk generation (Devin 2026-10-05)", "created_at": "2026-11-19T13:53:04.372Z", "id": "spn_df738bd3af47967163db", "idempotency_key": "script-20261119T133442Z-9f1c74:hook-variants-day06:spend", "model": "deepseek-flash", "purpose": "script:hook-variants-day06", "rights_note": "internal record; no third-party material", "run_id": "script-20261119T133442Z-9f1c74", "source_url": "internal:engine", "unit": "usd", "vendor": "deepseek"}
{"amount": 0.05, "approved_ref": "~/.claude/billing-lanes.md: DeepSeek standing default for bulk generation (Devin 2026-10-05)", "created_at": "2026-11-19T13:53:13.601Z", "id": "spn_7a2685dabaaaa69492cc", "idempotency_key": "script-20261119T133442Z-9f1c74:hook-variants-day07:spend", "model": "deepseek-flash", "purpose": "script:hook-variants-day07", "rights_note": "internal record; no third-party material", "run_id": "script-20261119T133442Z-9f1c74", "source_url": "internal:engine", "unit": "usd", "vendor": "deepseek"}
{"amount": 0.05, "approved_ref": "~/.claude/billing-lanes.md: DeepSeek standing default for bulk generation (Devin 2026-10-05)", "created_at": "2026-11-19T13:53:18.412Z", "id": "spn_39cc11cc558c690fc1f9", "idempotency_key": "script-20261119T133442Z-9f1c74:hook-variants-day08:spend", "model": "deepseek-flash", "purpose": "script:hook-variants-day08", "rights_note": "internal record; no third-party material", "run_id": "script-20261119T133442Z-9f1c74", "source_url": "internal:engine", "unit": "usd", "vendor": "deepseek"}
jq: error (at 07-outputs/acceptance-01/stills/jev.json:418): null (null) has no keys
{
  "flags": {
    "name_approved": false,
    "price_approved": false
  },
  "formatnames": [
    "16x9",
    "1x1",
    "9x16"
  ]
}

exec
/bin/zsh -lc "cat 07-outputs/acceptance-01/day01/v1/excerpts.json; rg -o '.{0,80}(currentTime|addEventListener|\\.play\\(|localStorage|download =|restore the word|cutIdx|TikTok|Nine rules).{0,160}' 07-outputs/acceptance-01/day01/v1/review.html | tail -60; cat 07-outputs/acceptance-01/day01/change-request-v3.json; ls -l 07-outputs/acceptance-01/product/v2; sed -n '218,244p;361,390p;428,444p' 01-plan/SPEC.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
        "src_e": 198.233333,
        "src_s": 196.233333,
        "x_s": 18.4
      },
      "before": {
        "src_e": 186.066667,
        "src_s": 184.066667,
        "x_s": 16.4
      },
      "n": 5
    }
  ],
  "intervals": [
    {
      "src_e": 28.1,
      "src_s": 26.1,
      "x_s": 0.0
    },
    {
      "src_e": 61.7,
      "src_s": 59.7,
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
      "src_e": 198.233333,
      "src_s": 196.233333,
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
  "video_sha256": "36ea516c94cf140ba610cb05acbe193ead6e4b4d2b452977b760300db134dc2d"
}
  <a href="#overlay">IG and TikTok</a>
  <a href="#rules">Nine rules</a>
  <h2><span class="n">5</span> Instagram and TikTok overlay crops</h2>
    <textarea id="note">restore the word at 00:12</textarea>
ted_pending_phone_confirmation: a person confirms them against a private IG and TikTok draft (05-brand/references/PHONE-CAPTURE-NEEDED.md).", "rules": [{"n": 1, "rule": "A person reviews and posts. Agents never publish.", "status": "pass", "how":
function safe(v,t){try{v.currentTime=Math.max(0,t)}catch(e){}}
.05,t));safe(vC,t);var ok=seekOrig(outToSrc(t));clocks();if(play){stopAt=null;vC.play();if(ok)vO.play()}}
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
 vC.play();if(ex)vO.play();$("compare").scrollIntoView()}
.max(0,x-0.5));var xe=srcToX(r.src_e);stopAt={c:null,o:(xe==null?x+2:xe+0.5)};vO.play();$("compare").scrollIntoView()};tr.lastChild.appendChild(b);rr.appendChild(tr)});
var ph=$("phones");ph.appendChild(phone("TikTok","tiktok"));ph.appendChild(phone("Instagram Reels","reels"));ph.appendChild(phone("YouTube Shorts","shorts"));
phones.forEach(function(v){v.addEventListener("loadedmetadata",function(){safe(v,vC.currentTime||1.0)})});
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
  "v1_manifest_sha256": "29749e9d18718751f3b7dc170784c7ed82b31d0baf3edd524f1e577b360b1074",
  "v1_unchanged": true,
  "v2_manifest_sha256": "675f60bffa1b1330e7129fa4f6bbb901c3d6bcd589468db329622801e636c50e",
  "wall_s": 95.6,
  "within_limit": true
}
total 255488
-rw-------@ 1 zero-suminc.  staff      2596 Nov 19 14:53 HUMAN-needed.json
-rw-------@ 1 zero-suminc.  staff      9107 Nov 19 15:00 claimcheck.json
-rw-r--r--@ 1 zero-suminc.  staff      7359 Nov 19 14:53 claims.md
-rw-------@ 1 zero-suminc.  staff      1162 Nov 19 14:53 diff.md
-rw-r--r--@ 1 zero-suminc.  staff      7834 Nov 19 14:53 fidelity.md
-rw-r--r--@ 1 zero-suminc.  staff  73389079 Nov 19 14:52 film-16x9.mp4
-rw-r--r--@ 1 zero-suminc.  staff  27802131 Nov 19 14:52 film-1x1.mp4
-rw-------@ 1 zero-suminc.  staff      5150 Nov 19 14:53 identity.json
-rw-------@ 1 zero-suminc.  staff      7175 Nov 19 14:53 manifest.json
-rw-r--r--@ 1 zero-suminc.  staff    793317 Nov 19 14:52 proxy-16x9.mp4
-rw-r--r--@ 1 zero-suminc.  staff    396664 Nov 19 14:52 proxy-1x1.mp4
-rw-r--r--@ 1 zero-suminc.  staff    408078 Nov 19 14:52 proxy-9x16.mp4
-rw-------@ 1 zero-suminc.  staff       666 Nov 19 07:53 reviewer-note.md
-rw-------@ 1 zero-suminc.  staff      1331 Nov 19 14:53 rights.json
-rw-------@ 1 zero-suminc.  staff     15893 Nov 19 14:52 scenes.json
-rw-r--r--@ 1 zero-suminc.  staff  27932344 Nov 19 14:52 vertical-9x16.mp4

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
/bin/zsh -lc "rg -n -i 'rehearsal|synthetic|footage|caption change|turnaround' 01-plan/{SPEC,RUBRIC}.md | cut -c 1-650" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
01-plan/SPEC.md:43:| 11 | Raw footage stays out of git. Git holds manifests, cut sheets, QC, judge files, covers and a 480p proxy of 4 MB or less. |
01-plan/SPEC.md:59:| Rehearsal vs real Day 1 | Test footage counts before Day 1 | Whole package marked `internal_rehearsal` | Acceptance-01 uses rehearsal footage and is marked `internal_rehearsal`. The real Day 1 cut is a separate live attestation (L1). | Honest about what a fixture proves. |
01-plan/SPEC.md:60:| Where private data lives | Rows carry `rights_note` | Separate private namespace for rehearsal data | Rehearsal rows go in `data/_rehearsal/` and are excluded from live totals. | Dashboard totals stay true. |
01-plan/SPEC.md:70:- The 100-point rubric scores everything the machine can prove by **acceptance-01**: real research data, real baseline data, rehearsal footage, replayed metrics clearly labelled, authenticated human decisions.
01-plan/SPEC.md:82:| Raw footage to review-ready pack | 25 minutes or less, unattended, for 6 minutes of raw footage |
01-plan/SPEC.md:83:| Plain-language revision note to new version | 10 minutes or less. A one-caption change plus both previews: 5 minutes or less |
01-plan/SPEC.md:93:1. A daily vertical video (IG Reels, TikTok; Shorts from the same file) cut from real phone footage, with word-timed captions and motion graphics.
01-plan/SPEC.md:131:| Sizzle (Hyper Agent) | Rebuilds product UI in code, cuts founder footage in chat | Same two paths on HyperFrames `capture` plus our own HTML. Add a fidelity file, a claims ledger, a truth gate and a blind judge. |
01-plan/SPEC.md:221:**P4 `cut` (on footage drop).** Trigger: files land in `assets/raw/day-NN/`, then `engine cut run --day NN`.
01-plan/SPEC.md:244:**P5 `product` (sales film).** Path A, no speaker: `npx hyperframes@0.9.70 capture <demo-url>` and `agent-browser` read the real product (ZAB-39 demo first). Opus recreates the UI as HTML with our tokens and labels it "simplified". Path B, speaker: about 5 minutes of messy phone footage through P4 steps 1-7; the speaker is the hook and cut-backs. Output a 45-75 s 16:9 film, a 15-30 s 9:16 cutdown, a 1:1 render, `scenes.json` (editable scene sources), `fidelity.md` (every shown behaviour mapped to a real capture, build SHA or version and an action receipt; Jev compares each pair; at least three product states), `claims.md` 
01-plan/SPEC.md:260:JSONL in `data/` (append-only, in git) is the source of truth. `data/engine.sqlite` (git-ignored) is rebuilt by `engine db rebuild`. Every row has `id`, `created_at`, `source_url`, `rights_note`. Tables: `creators`, `outliers`, `hooks`, `signals`, `trends`, `keywords`, `events`, `ideas`, `scripts`, `specs` (the generation spec: template, blocks, caption style, length, first-frame type, prompt versions, models, Higgsfield job IDs and credits), `assets`, `renders`, `judgements`, `approvals`, `posts`, `metrics`, `experiments`, `reviews`, `aeo_checks`, `emails`, `claims`, `spend`, `runs`, `audit` (hash chain). The DDL base is 
01-plan/SPEC.md:347:| 2 | Day 1 video | `O/day01/final-9x16.mp4` and the review pack files | Real phone footage of a team member, 3 minutes or more with retakes, marked `internal_rehearsal`. Synthetic blank-background TTS fails. |
01-plan/SPEC.md:356:| 11 | Dashboard and Monday review | `O/learning/dashboard.html`, `monday.md` | SQLite; replay data in a separate rehearsal view |
01-plan/SPEC.md:377:| 3 or more minutes of test phone footage of Script 1, retakes left in | Any consenting team member | 2026-11-21 |
01-plan/SPEC.md:392:| L1 | The real Day 1 cut (not rehearsal) passes the D-section checks and the blind panel, approved by two people | After 2026-11-23 |
01-plan/SPEC.md:404:- **P0, by Sunday 2026-11-22 18:00 (Gate A, Day 1 can run):** doctor, data, ingest and normalise, transcribe, takes, EDL, `daily-v1` with six blocks (`hook-title`, `day-label`, `word-caption`, `lower-third`, `name-reveal`, `end-question`), QC core, review card, human approval read, hand-off, sensitive scan, scripts for Days 1-8, calendar seed, rules lint, gate negative tests, judge-lite, rehearsal, safe-zone check on a real phone.
01-plan/SPEC.md:491:$ME/data/          *.jsonl, _rehearsal/, engine.sqlite (ignored), inbox.txt
01-plan/RUBRIC.md:16:- Acceptance-01 uses rehearsal footage and replay metrics. They are labelled `internal_rehearsal`. Live attestations L1-L5 (SPEC 6.5) are not scored. A live fact that contradicts acceptance-01 turns the nightly verify red.
01-plan/RUBRIC.md:41:| A2 | 3 | JSONL tables exist for every table in SPEC 3.5 with schema validation. `engine db rebuild` recreates `data/engine.sqlite` from JSONL with equal row counts. Two concurrent writers produce no lost or torn row; a planted torn last record is quarantined. A repeated idempotency key writes once. Rehearsal rows sit in `data/_rehearsal/` and are excluded from live totals. | `A/checks/A2.json`, `data/` | CMD |
01-plan/RUBRIC.md:66:All D checks run on `O/day01/` (v1 and v2) from real rehearsal footage of 3 minutes or more with retakes. Synthetic TTS over a blank background fails.
01-plan/RUBRIC.md:70:| D1 | 2 | `ffprobe` of `final-9x16.mp4`: 1080x1920, H.264 high, yuv420p, constant 30 fps, AAC 48 kHz, 8-12 Mbps, duration 20-45 s, no watermark. `proxy-480.mp4` is 4 MB or less. Original footage is hashed and unchanged. | `O/day01/v1/qc.json`, `A/checks/D1.json` | CMD |
01-plan/RUBRIC.md:77:| D8 | 3 | Review pack complete: all files in SPEC 3.4 P4. `review.html` runs offline and lets a reviewer replay 2 s either side of each cut, see IG and TikTok overlay crops, read the nine rules, and enter "restore the word at 00:12". A change request produces `v2` in 10 minutes or less (a one-caption change in 5 or less), v1 stays intact, and the v1 approval fails on v2. Unfamiliar-reviewer test: proof shot, rights line and both captions found in 90 s or less (timed record). A killed render replays to one canonical file. | `O/day01/v1/`, `O/day01/v2/`, `A/checks/D8.json` | CMD plus HUMAN (timed test) |
01-plan/RUBRIC.md:106:| H1 | 3 | Replay metrics for at least 10 rehearsal posts at 24 h, 48 h and 7 d. Each metric keeps numerator, denominator, source, timezone and window. Missing shows "unavailable", never zero. A late first read cannot fill a missed window. Duplicate imports dedupe; conflicting readings both stay. Every post joins to its spec; an orphan post fails verify. Hold is never inferred from average watch. Lift normalisation matches a hand calculation on a seeded set. | `data/_rehearsal/metrics.jsonl`, `A/checks/H1.json` | CMD |
01-plan/RUBRIC.md:107:| H2 | 3 | `O/learning/dashboard.html` leads with `BRIEF.md` section 8 business measures (paid pilots, accepted work, cash, calls, citations) before asset counts. Rehearsal data sits in a separate labelled view. `monday.md` has winners and losers with shared spec fields, one experiment with a stop rule, three proposed changes, and "not tuned" for calibration below 30 posts. Every figure matches the SQL (spot check of 10). | `O/learning/`, `A/checks/H2.json` | CMD plus HUMAN (Monday review read-through) |

exec
/bin/zsh -lc "jq '{qc:(.qc|keys),inputs:(.inputs|type),models,formatinfo:.qc}' 07-outputs/acceptance-01/product/manifest.json | cut -c1-260 | head -100; cat 03-pipelines/product/PIPELINE.md; cat 05-brand/lexicon.txt; ls 07-outputs/acceptance-01/product/capture; jq 'keys,.formats[\"16x9\"][0]' 07-outputs/acceptance-01/product/scenes.json | head -50; rg -n -i 'fieldwork|planted|name.gate|withheld|ocr|price' 03-pipelines/{product/qc.py,cut/seeded.py}" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "jq '{source,transcript_ref,note,script:(.script|keys),source_changed,ai_generated}' 07-outputs/acceptance-01/day01/v1/inputs.json; jq '.checks[]|select(.id==\"rules.staged\")' 07-outputs/acceptance-01/day01/v1/qc.json; jq '.script.lines[0:2]' 07-outputs/acceptance-01/day01/v1/inputs.json; jq '.footage,.ai_generated,.inputs[:2],.outputs[:3]' 07-outputs/acceptance-01/day01/v1/manifest.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "rg -n 'function (outToSrc|srcToX|seekOrig|around|cut|compare)|<video |<source |src=|srcToX\\(|function replay' 07-outputs/acceptance-01/day01/v1/review.html | cut -c1-390 | tail -45; cat 07-outputs/acceptance-01/day01/human-open.json; ls -l 06-templates/review" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 1ms:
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
  "script": [
    "day",
    "ending",
    "evidence_ref",
    "hook",
    "lines",
    "pillar",
    "schema",
    "shots",
    "title"
  ],
  "source_changed": null,
  "ai_generated": true
}
{
  "detail": "",
  "id": "rules.staged",
  "level": "required",
  "limit": "not postable",
  "name": "rule 9: nothing staged, nothing out of order",
  "pass": true,
  "rubric": "D6",
  "value": "a rehearsal is staged by design and is marked not postable; 7/7 script lines carry an evidence_ref"
}
[
  {
    "evidence_ref": "evt_73cc1d1c898db01a450e",
    "id": "L1",
    "role": "hook",
    "text": "Nothing works yet. We start anyway."
  },
  {
    "evidence_ref": "evt_f9202890f66a5c86dbbb",
    "id": "L2",
    "role": "beat",
    "text": "Three friends. One company. We do not have a name yet."
  }
]
null
true
[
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
]
[
  {
    "bytes": 7173,
    "path": "cut-sheet.md",
    "role": "pack-file",
    "sha256": "fcfa1ad04f77e88d328f8b8e578438f7c8cf06df9974c8820651e91b55cd1b0f"
  },
  {
    "bytes": 22065,
    "path": "edl.json",
    "role": "pack-file",
    "sha256": "609ba8f6b76db72fb5da8e9fb991efd96de431fc3a4b269d3d5f7b971b15874c"
  },
  {
    "bytes": 38599,
    "path": "qc.json",
    "role": "pack-file",
    "sha256": "b97dea1e7714e3c7ab08f024b6e3661aa05bae5054658046f5587b7c69b100cb"
  }
]

 succeeded in 1ms:
125:    <div><img id="proofImg" src="proof-shot.png" alt="The proof shot: a frame where real engine output is on screen"></div>
148:        <video id="vOrig" src="original-excerpts-360.mp4" controls preload="metadata" playsinline muted></video>
152:        <video id="vCut" src="proxy-480.mp4" controls preload="metadata" playsinline></video>
260:function outToSrc(t){for(var i=0;i<segs.length;i++){var s=segs[i];if(t>=s.out_in&&t<s.out_out+1e-6)return s.src_in+(t-s.out_in)}var l=segs[segs.length-1];return l.src_in+(t-l.out_in)}
262:function srcToX(t){for(var i=0;i<IV.length;i++){var v=IV[i];if(t>=v.src_s-1e-6&&t<=v.src_e+1e-6)return v.x_s+(t-v.src_s)}return null}
265:function seekOrig(srcT){var x=srcToX(srcT);if(x==null){vO.pause();$("origNote").textContent="The original is not in this pack at source "+mmss(srcT,1)+". Only the seconds around each cut are kept.";return false}
285:function replayCut(c){var ex=D.excerpts&&D.excerpts.cuts&&D.excerpts.cuts[c.n!=null?c.n:0];var a=Math.max(0,c.out_t-2),b=Math.min(D.duration,c.out_t+2);
295: var b=el("button",{},"Show original");b.onclick=function(){vC.pause();jump=null;var x=srcToX(r.src_s);if(x==null){$("origNote").textContent="The original is not in this pack at source "+mmss(r.src_s,1)+".";$("compare").scrollIntoView();return}safe(vO,Math.max(0,x-0.5));var xe=srcToX(r.src_e);stopAt={c:null,o:(xe==null?x+2:xe+0.5)};vO.play();$("compare").scrollIntoView()};tr.lastChil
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
total 56
-rw-r--r--@ 1 zero-suminc.  staff  25891 Nov 19 06:46 review.template.html

 succeeded in 149ms:
{
  "qc": [
    "check",
    "note"
  ],
  "inputs": "array",
  "models": [
    "claude-opus-5-5",
    "jev-1.14.0"
  ],
  "formatinfo": {
    "check": "engine product check",
    "note": "run it; it re-measures the shipped files"
  }
}
# product

The product sales film (P08, ZAB-68). Path A: the real pilot dashboard is driven and captured, then recreated as HTML in
our brand tokens (labelled "simplified recreation") and rendered as a 65 s 16:9 film, a 25 s 9:16 cutdown and a 25 s
1:1 square. Path B: real phone footage goes behind the hook with one command. The engine never posts and never sends:
a person ticks `claims.md`, approves the name and the price, and posts by hand (BRIEF rule 6).

## Commands

    bin/engine product capture               drive the dashboard (agent-browser), screenshot + receipt each state, run `hyperframes capture`
    bin/engine product build [--force]       gate the plan, render 3 formats from cached per-scene segments, write scenes.json, fidelity.md, claims.md, manifest
    bin/engine product jev                   Jev judges each capture against the rendered frame of its scene (12 calls)
    bin/engine product claimcheck [--version v1|v2]   Sol (GPT-6.1 Sol) and Jev each judge every claim of claims.md against its evidence; a planted false claim (X99) must be rejected by both
    bin/engine product revise [--note F]     apply a reviewer note to one scene; build v2/ with every other scene frame-identical
    bin/engine product swap-footage CLIP [--kind phone|screen_recording|internal_rehearsal]   Path B, one command, rebuilds
    bin/engine product check [--skip-planted] [--no-jev] [--json]   the acceptance gates; exit 1 names the check that failed

## Steps

| step | tool | inputs | output | owner | approval |
|---|---|---|---|---|---|
| 1 capture | `product/capture.py` over `agent-browser` (session `zab68-product-capture`) | the pilot dashboard build (`127.0.0.1:3231`) | `capture/shots`, `capture/dom`, `receipts.json` R01-R07 (state, action, build ID, hashes) | engine | none |
| 2 design extract | `npx hyperframes@0.9.70 capture --local-file` on a mirror of the served page | the mirrored page (`capture` refuses a loopback URL with 403) | `capture/hyperframes-capture.json`, tokens, screenshots | engine | none |
| 3 plan | `product/plan.py` | `FILM` and `CUT` scene tables, `footage.json` if swapped | `scenes.json` plan, validated: whole frames, 45-75 s / 15-30 s, hook 7 words or fewer | engine | none |
| 4 gate | `plan.scan_scenes` over `06-templates/motion/_tools/hg7.py` | every string that can reach a frame, brand flags | refuses the build on a name or price while `name_approved` or `price_approved` is false | engine | none |
| 5 render | `product/render.py`, `06-templates/video/product-v1/template.py`, HyperFrames 0.9.70 | one HyperFrames project per scene, broll-01 or swapped footage | cached CBR segment per scene keyed by `scene_hash` | engine | none |
| 6 music | `product/music.py` | the score table in the file | `assets/audio/product-bed-<N>s.m4a`, -14 LUFS, row in `assets/audio/LICENCES.md` | engine | none |
| 7 join | `product/render.py join` | segments, bed | `film-16x9.mp4`, `vertical-9x16.mp4`, `film-1x1.mp4` (stream copy, closed GOPs), `proxy-*.mp4` | engine | none |
| 8 fidelity | `product/fidelity.py` | `receipts.json`, captured DOM text, dashboard source | `fidelity.md`: 6 states, 15 behaviours, each mapped to a capture, build ID and receipt | engine | none |
| 9 Jev | `product/jevcheck.py` over `stills/jevlib` (`jev-decide`) | capture screenshot, rendered frame per state | `jev.json`, `jev-frames/`; every pair consistent or the check fails | engine (Jev) | none |
| 10 claims | `product/claims.py` | scene claim ids, `05-brand/claims.md` | `claims.md`: every on-screen line mapped to a claim and its proof | engine | a person ticks (reviewed by, date) |
| 10b claim check | `product/claimcheck.py` (one Sol call, one Jev call per claim) | `claims.md` rows with the on-screen lines, the behaviours and receipts they rest on | `claimcheck.json`: every claim `supported` by Sol and p >= 0.5 by Jev, the control `unsupported` and p < 0.5; `validate` recomputes both prompts from the shipped files and needs both calls in `data/runs.jsonl` | engine (Sol, Jev) | none (the tick stays a person's) |
| 11 revise | `product/revise.py` | v1 `scenes.json`, a reviewer note with a json changes block | `v2/` (3 films, proxies, `identity.json`, `diff.md`) | engine | the note comes from a person |
| 12 check | `product/qc.py`, `product/checks.py` | the shipped files | container, loudness, label, safe zone, HG7 on frames, v2 identity, planted name and price, fidelity, Jev, E4 job | engine | none |
| 13 package | `product/build.py write_manifest` | everything above | `manifest.json`, `rights.json`, `HUMAN-needed.json` | engine | a person closes each HUMAN item |

## Gates

- Name and price (HG7): `name_approved` and `price_approved` in `05-brand/brand.json` are false. Frames show NAME PENDING
  and PRICE PENDING. The text gate refuses a planted name or price before any render; the OCR gate reads shipped frames.
- Label: every scene carries "SIMPLIFIED RECREATION / PILOT BUILD / INVENTED BUSINESS"; `check` reads it back by OCR.
- v2 identity: ffmpeg `framemd5` per scene interval; only the changed scene may differ.
- Footage kind `internal_rehearsal` never posts. Real people on camera need consent and a rights line first.

## Human items

`HUMAN-needed.json` lists them: the claims tick, phone footage, the Lyondisplay licence, the product name, the price,
and the real ZAB-39 demo. Everything up to each one is built and checked.

Order after any change to a film, a plan line or a claim: `engine product build`, `engine product revise`, `engine product jev` (it rewrites
`fidelity.md`, which holds the Jev probabilities), then `engine product claimcheck` (it binds the final `scenes.json` and `fidelity.md`), then
`engine product check`. Any new claims digest voids an earlier tick.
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
dom
hyperframes-capture.json
receipts.json
shots
jq: error (at 07-outputs/acceptance-01/product/scenes.json:480): Cannot index object with number (0)
[
  "encode",
  "flags",
  "formats",
  "fps",
  "schema",
  "template",
  "version"
]
03-pipelines/cut/seeded.py:4:                      in the take (through build_edl), a planted secret frame, a planted product name. Each has a control (the clean input must pass) so a check that fails
03-pipelines/cut/seeded.py:39:FAKE_KEY = "sk" + "-" + "planted" + "-" + "A1b2C3d4E5f6G7h8I9"          # built at run time; not a real credential
03-pipelines/cut/seeded.py:40:FAKE_NAME = "Fieldwork Studio"                                         # made up for this test; not a candidate name
03-pipelines/cut/seeded.py:165:# ---- (b) planted secret ------------------------------------------------------------------------
03-pipelines/cut/seeded.py:172:    planted = _overlay(clip, png, sc / "planted-secret.mp4", t0, t1)
03-pipelines/cut/seeded.py:174:    masked_clip, first, masks, second = sens.mask_loop(planted, sc, sc / "planted-secret-masked.mp4", use_jev=True)
03-pipelines/cut/seeded.py:179:    rnd.frame_png(planted, 6.0, ev / "planted-secret-frame.png", scale="360:-2")
03-pipelines/cut/seeded.py:180:    rnd.frame_png(masked_clip, 6.0, ev / "planted-secret-masked.png", scale="360:-2")
03-pipelines/cut/seeded.py:193:                      "(OCR + patterns + Jev) -> mask plan -> drawbox -> rescan -> finish()",
03-pipelines/cut/seeded.py:194:            "planted_window_s": [t0, t1], "clean_control_hits": len(control["hits"]), "first_pass_hits": brief(first["hits"]),
03-pipelines/cut/seeded.py:197:            "masks": masks, "mask_covers_planted_window": covered, "rescan_dense_frames": second.get("dense_frames", 0),
03-pipelines/cut/seeded.py:199:            "evidence": ["seeded/planted-secret-frame.png", "seeded/planted-secret-masked.png"], "caught": caught}
03-pipelines/cut/seeded.py:202:# ---- (c) planted product name --------------------------------------------------------------------
03-pipelines/cut/seeded.py:219:    spoken = "We chose the name Fieldwork Studio for it."
03-pipelines/cut/seeded.py:223:    res["split_cues_hit"] = bool(hg7.scan_texts([("cue 31", "Fieldwork"), ("cue 32", "Studio")], pol))
03-pipelines/cut/seeded.py:224:    res["squashed_hit"] = bool(hg7.scan_text("FieldworkStudio", pol, "caption"))
03-pipelines/cut/seeded.py:227:    planted = _overlay(clip, png, sc / "planted-name.mp4", 4.0, 7.0)
03-pipelines/cut/seeded.py:228:    f_bad, n_bad, ocr = hg7.ocr_gate(planted, pol, every_s=1.0, workdir=sc / "hg7-bad")
03-pipelines/cut/seeded.py:229:    f_ok, n_ok, _ = hg7.ocr_gate(clip, pol, every_s=1.0, workdir=sc / "hg7-ok")
03-pipelines/cut/seeded.py:230:    f_bad = [f for f in f_bad if "withheld product name" in f]          # the raw footage also trips the price gate on OCR noise; rule 6 is about names
03-pipelines/cut/seeded.py:231:    f_ok = [f for f in f_ok if "withheld product name" in f]
03-pipelines/cut/seeded.py:234:    res["ocr_frames"] = {"planted_frames": n_bad, "planted_findings": len(f_bad), "control_findings": len(f_ok), "ocr": ocr}
03-pipelines/cut/seeded.py:247:    res["rules_name_with_planted_caption"] = rules([("caption", spoken)], [])["pass"]
03-pipelines/cut/seeded.py:248:    res["rules_name_with_planted_frame"] = rules([], f_bad)["pass"]
03-pipelines/cut/seeded.py:251:              and not res["rules_name_with_planted_caption"] and not res["rules_name_with_planted_frame"] and res["rules_name_control"])
03-pipelines/cut/seeded.py:252:    return {"id": "name", "title": "a withheld product name in a caption or on a frame must fail rule 6",
03-pipelines/cut/seeded.py:254:                       "the HG7 text scan, the OCR frame gate and QC rule 6 are run on planted text and a planted frame, plus clean controls"),
03-pipelines/cut/seeded.py:255:            "planted_name": FAKE_NAME, **res, "caught": caught}
03-pipelines/cut/seeded.py:292:            out.append(f"      text {t['text_hit']}, split cues {t['split_cues_hit']}, frame findings {t['ocr_frames']['planted_findings']} "
03-pipelines/cut/seeded.py:293:                       f"(control {t['ocr_frames']['control_findings']}), rules.name pass: caption={t['rules_name_with_planted_caption']} "
03-pipelines/cut/seeded.py:294:                       f"frame={t['rules_name_with_planted_frame']} control={t['rules_name_control']}")
03-pipelines/product/qc.py:3:E1 film: container, loudness, on-screen label, safe zones, v2 frame identity, planted name and price, HG7 on frames.
03-pipelines/product/qc.py:149:        f, n = checks.hg7_frames(v, work / f"ocr-{aspect}")
03-pipelines/product/qc.py:150:        allc.append(chk(f"{aspect}.hg7-frames", "E1", "HG7 OCR gate clean on the shipped frames (no name, price or banned words)", not f and n > 0,
03-pipelines/product/qc.py:203:def run_check(*, skip_planted: bool = False, jev: bool = True, root: Path | None = None, tick_reader=None, people=None, runs_path: Path | None = None) -> dict:
03-pipelines/product/qc.py:226:    if not skip_planted:
03-pipelines/product/qc.py:227:        allc += checks.planted_checks(work / "planted", out / build.OUT_NAMES["16x9"])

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
/bin/zsh -lc "command -v tesseract ffmpeg ffprobe; ls 06-templates/motion/_tools; cat 06-templates/motion/_tools/hg7.py | head -250; jq '.formats[\"16x9\"] | keys, .scenes[0]' 07-outputs/acceptance-01/product/scenes.json; jq 'keys,.checks[0]?|if type==\"object\" then keys else . end' 07-outputs/acceptance-01/stills/audit.json | head -80; jq '.caption_ocr[0],.final_words[0],.caption_frames[0]' 07-outputs/acceptance-01/day01/v1/qc.json; jq '{types:(.versions.v1|keys)}' 07-outputs/acceptance-01/product/jev.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
/opt/homebrew/bin/tesseract
/opt/homebrew/bin/ffmpeg
/opt/homebrew/bin/ffprobe
__pycache__
hg7.py
make_rehearsal_still.py
mb
strip.py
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
[
  "render",
  "role",
  "scenes",
  "timeline"
]
{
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
[
  "built_at",
  "facts",
  "files",
  "schema"
]
null
{
  "got": "Nothing works yet.",
  "i": 0,
  "score": 1.0,
  "want": "Nothing works yet."
}
{
  "chunk": 0,
  "e": 0.54,
  "s": 0.235,
  "w": "Nothing"
}
{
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
{
  "types": [
    "distinct_film_picks",
    "films",
    "pairs",
    "scenes_sha256"
  ]
}

exec
/bin/zsh -lc "cat 07-outputs/acceptance-01/day01/v1/post-checklist.md; sed -n '248,292p' 07-outputs/acceptance-01/day01/v1/review.html | cut -c1-460; jq '.segments[0],.cuts[0]' 07-outputs/acceptance-01/day01/v1/edl.json; shasum -a 256 07-outputs/acceptance-01/day01/v{1,2}/manifest.json; jq '.id,.state,.who' 08-audit/acceptance-01/decisions.jsonl | head -60" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
# Post checklist: day 01, v1

**Internal rehearsal. Do not post this file.** It proves the pipeline. Post only a cut made from phone footage.

A person does every step below. The engine posts nothing (BRIEF rule 6).

1. Open `review.html`. Check the proof shot, the rights line and the captions (about a minute).
2. Look for anything private in the footage. The box on `review.html` is a reminder only: nothing counts until the approval below.
3. Reply `approve <12 hex>` on the Slack card. That reply is the authenticated tick: it binds to these exact bytes and a v2 needs its own.
4. Post `final-9x16.mp4` by hand from the handoff folder, with the text in `caption-ig.txt` or `caption-tiktok.txt`.
5. Set the cover to `cover.png`. Check the caption sits inside the platform overlay (review page, overlay tab).
6. Reply with the post URL. Code checks that it resolves.
7. **Turn on the AI label** on the platform (`ai_generated` is true: synthetic voice (macOS text-to-speech, voices Samantha and Daniel); no generated face or person).

## Rights line

Rights: inputs assets/raw/day-01/rehearsal-session.mp4, assets/raw/day-01/script.json; source internal rehearsal: a terminal replay of real engine output, read by a synthetic voice (macOS text-to-speech); licence internal use only; the synthetic voice and the replay are ours, no third-party material, no person recorded; scope not postable: internal rehearsal, review and QC proof only; AI: synthetic voice (macOS text-to-speech, voices Samantha and Daniel); no generated face or person.

## QC

57 of 57 required checks pass.

Needs a person: sensitive.human_tick.

The privacy tick is not recorded: it counts only when the approval reply on the Slack card is on the gate ledger for these bytes.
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
{
  "line": "L1",
  "out_in": 0.0,
  "out_out": 2.466667,
  "src_in": 25.633333,
  "src_out": 28.1,
  "take": "L1-t2",
  "words": [
    {
      "src_e": 26.16,
      "src_s": 25.87,
      "w": "Nothing"
    },
    {
      "src_e": 26.44,
      "src_s": 26.22,
      "w": "works"
    },
    {
      "src_e": 26.77,
      "src_s": 26.5,
      "w": "yet."
    },
    {
      "src_e": 27.23,
      "src_s": 27.045,
      "w": "We"
    },
    {
      "src_e": 27.44,
      "src_s": 27.22,
      "w": "start"
    },
    {
      "src_e": 27.991,
      "src_s": 27.58,
      "w": "anyway."
    }
  ],
  "zoom": 1.0
}
{
  "in_silence": true,
  "level_after_db": -67.3,
  "level_before_db": -66.7,
  "out_t": 2.466667,
  "src_after": 59.7,
  "src_before": 28.1
}
7ff423bf49e82ad30762fe2e1662910e5b8c8f731ee28646474165a88c8b72ce  07-outputs/acceptance-01/day01/v1/manifest.json
29749e9d18718751f3b7dc170784c7ed82b31d0baf3edd524f1e577b360b1074  07-outputs/acceptance-01/day01/v2/manifest.json
"H2-monday-read"
"outstanding"
[
  "devin",
  "alex",
  "meagan"
]
"D8-timed-review"
"outstanding"
[
  "devin",
  "alex",
  "meagan"
]
"G1-claims-aeo"
"outstanding"
[
  "meagan"
]
"I3-video-devin"
"outstanding"
[
  "devin"
]
"I3-video-second"
"outstanding"
[
  "alex",
  "meagan"
]
"I3-aeo"
"outstanding"
[
  "meagan"
]
"HG9-findings-accepted"
"outstanding"
[
  "devin"
]
"I3-email"
"outstanding"
[
  "devin"
]
"B3-gate-approval"
"outstanding"
[
  "devin",
  "alex",
  "meagan"
]
"D6-private-tick"
"outstanding"
[
  "devin",
  "alex",
  "meagan"
]
"E2-claims-tick"

exec
/bin/zsh -lc "python3 -Bc 'import json,collections; from pathlib import Path; print(json.loads(open(\"data/runs.jsonl\").readline()).keys()); print(*[(x[\"id\"],x.get(\"purpose\"),x.get(\"jev\"),str(x)[:240]) for x in map(json.loads,open(\"data/assets.jsonl\"))],sep=\"\\n\");' ; ls 07-outputs/acceptance-01/product/jev-frames | head -30; rg -n 'jev|generated|ai_generated' 03-pipelines/qc/checks.py | tail -25" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
dict_keys(['created_at', 'event', 'id', 'idempotency_key', 'pipeline', 'rights_note', 'run_id', 'source_url', 'started_at', 'status', 'step'])
('ast_5c64f958a3f0aaf5347f', None, None, "{'ai_generated': False, 'bytes': 92840, 'created_at': '2026-11-19T10:42:31.284Z', 'id': 'ast_5c64f958a3f0aaf5347f', 'idempotency_key': 'sha256:7a53bc47f26a96d48f1639d5bb09acf8a0c7ad7ea538e582156f6569f7b58abe', 'kind': 'golden-render', 'lice")
('ast_7501ab0efcc7ac80ed0b', None, None, "{'ai_generated': True, 'bytes': 997147, 'created_at': '2026-11-19T12:02:14.896Z', 'id': 'ast_7501ab0efcc7ac80ed0b', 'idempotency_key': 'sha256:b692585003dea0588c0cae9a74127bf37fc40757b7c33f1b8375aa4b58f73b74', 'job_ids': ['25e3ae18-61c0-485")
('ast_ee04ba367de4ae6ba787', None, None, "{'ai_generated': False, 'bytes': 1588205, 'created_at': '2026-11-19T16:07:52.423Z', 'id': 'ast_ee04ba367de4ae6ba787', 'idempotency_key': 'sha256:0e2f4e07b94d813a976d97738d0ba00368258679cc874ce8f59de90691aca1bf', 'kind': 'audio', 'licence': ")
('ast_1c48c6995b277184b1f0', None, None, "{'ai_generated': False, 'bytes': 611865, 'created_at': '2026-11-19T16:07:52.560Z', 'id': 'ast_1c48c6995b277184b1f0', 'idempotency_key': 'sha256:c95e9ad903503256fdd82354aba9557af1f2b853f488bca4e54bf39ff295e09f', 'kind': 'audio', 'licence': '")
('ast_a9d80192abe2ebb70b15', None, None, "{'ai_generated': False, 'bytes': 3439716, 'created_at': '2026-11-19T22:00:07.253Z', 'id': 'ast_a9d80192abe2ebb70b15', 'idempotency_key': 'sha256:b51e3a6cb33e5953c78ca6e91d9f89b415d05d7e4e643f6e0f70fc461a74dbf5', 'kind': 'rehearsal-proof', '")
('ast_7e5c44e15011613defda', None, None, "{'ai_generated': False, 'bytes': 569600, 'created_at': '2026-11-19T22:00:07.393Z', 'id': 'ast_7e5c44e15011613defda', 'idempotency_key': 'sha256:341ed7bef82ccf5ad79c251d03913143d3bcc5c9b7cebda2b628f8c0052d69e6', 'kind': 'rehearsal-proof', 'l")
s02-inbox-capture.png
s02-inbox-film.png
s02-inbox-film.raw.png
s03-thread-capture.png
s03-thread-film.png
s03-thread-film.raw.png
s04-draft-capture.png
s04-draft-film.png
s04-draft-film.raw.png
s05-approve-capture.png
s05-approve-film.png
s05-approve-film.raw.png
s06-agents-capture.png
s06-agents-film.png
s06-agents-film.raw.png
s07-phone-capture.png
s07-phone-film.png
s07-phone-film.raw.png
v1-16x9-s02-inbox-capture.png
v1-16x9-s02-inbox-film.png
v1-16x9-s02-inbox-film.raw.png
v1-16x9-s03-thread-capture.png
v1-16x9-s03-thread-film.png
v1-16x9-s03-thread-film.raw.png
v1-16x9-s04-draft-capture.png
v1-16x9-s04-draft-film.png
v1-16x9-s04-draft-film.raw.png
v1-16x9-s05-approve-capture.png
v1-16x9-s05-approve-film.png
v1-16x9-s05-approve-film.raw.png
486:        from cut import jev
487:        prepared = jev.prep_image(png, work / "first-frame-jev.png")
488:        doc = (ask or jev.ask)({"video": "first frame of a vertical social video", "image": "first_frame"},
489:                               {"subject": jev.yes_no("Does this picture show a real subject: a human face, a person, a physical object or a real screen recording "
491:                                "ai_person": jev.yes_no("Does this picture show a person or face that looks AI-generated, or an avatar or cartoon presenter?")},
493:        p_sub, p_ai = jev.probability(doc, "subject"), jev.probability(doc, "ai_person")
495:        out.append(chk("rules.ai_person", "D6", "rule 7: no AI avatar or AI-generated person on screen (Jev image judgment)", p_ai < 0.5, f"p={p_ai:.2f}", "< 0.5"))
499:        out.append(chk("rules.ai_person", "D6", "rule 7: no AI avatar or AI-generated person on screen", False, why, "a person looks at the cut", level="human"))
634:          sensitive: dict, rights: dict, ai_generated: bool, rehearsal: bool, postable: bool, consent: str | None, script: dict,
668:    ai_status = ("pass_internal_only" if ai_generated else "pass") if (ai_person is None or ai_person["pass"]) else ("needs_person" if ai_person["level"] == "human" else "fail")
680:        {"n": 7, "rule": "No AI avatars and no AI-generated people", "status": ai_status,
681:         "how": ("Jev image judgment of the first frame" + ("; the rehearsal voice is synthetic, so the pack is internal only and not postable" if ai_generated else ""))},
696:               f"{s['unmasked_hits']} unmasked, {s['masked_hits']} masked over {s['frames']} frames ({s['ocr_frames']} OCR'd, {s['jev_frames']} Jev-checked)", "0"),
701:           chk("sensitive.jev", "D6", "Jev image check ran on every frame it was asked to", bool(s["jev_ok"]) and s["jev_frames"] >= s.get("jev_expected", 0),
702:               f"{s['jev_frames']} of {s.get('jev_expected', '?')} frames; {s.get('jev_note', '')}"[:120], "ran on all")]
708:                       ex.get("residual_hits", 1) == 0 and ex.get("ocr_frames") == ex.get("frames") and bool(ex.get("jev_ok"))
709:                       and ex.get("jev_frames", 0) >= ex.get("jev_expected", 1),
710:                       f"{ex.get('residual_hits')} residual hits over {ex.get('frames')} frames ({ex.get('ocr_frames')} OCR'd, {ex.get('jev_frames')} Jev)", "0 residual, full coverage"))

exec
/bin/zsh -lc "python3 -Bc 'import json; from pathlib import Path; es={r[\"id\"]:r for r in map(json.loads,open(\"data/events.jsonl\"))}; s=json.load(open(\"07-outputs/acceptance-01/day01/v1/inputs.json\"))[\"script\"]; print(*[(x[\"id\"],x[\"text\"],x[\"evidence_ref\"],{k:v for k,v in es.get(x[\"evidence_ref\"],{}).items() if k in (\"title\",\"text\",\"note\",\"evidence\",\"event\",\"summary\",\"source_url\",\"date\")}) for x in s[\"lines\"]],sep=\"\\n\"); print(next(iter(es.values())).keys())'; jq '.ai_generated,.rights,.schema_version' 07-outputs/acceptance-01/day01/v2/manifest.json; rg -n 'Samantha|Daniel|say|transcript' 03-pipelines/cut/rehearsal.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
('L1', 'Nothing works yet. We start anyway.', 'evt_73cc1d1c898db01a450e', {'source_url': 'https://github.com/ZeroSum-Solutions/zs-agent-business/blob/main/meeting/decisions.md', 'summary': "The team plans one short vertical video every day for 58 days. The first hook is 'Day 1 of 58: building a company that lets anyone build a business from nothing.' It makes no money promise."})
('L2', 'Three friends. One company. We do not have a name yet.', 'evt_f9202890f66a5c86dbbb', {'source_url': 'https://github.com/ZeroSum-Solutions/zs-agent-business/blob/main/meeting/decisions.md', 'summary': 'The company name is not settled. Each person brings five name ideas to the Monday review on 2026-11-23, and the team picks one of the 15 that day.'})
('L3', 'We are building it in public, one short video every day.', 'evt_73cc1d1c898db01a450e', {'source_url': 'https://github.com/ZeroSum-Solutions/zs-agent-business/blob/main/meeting/decisions.md', 'summary': "The team plans one short vertical video every day for 58 days. The first hook is 'Day 1 of 58: building a company that lets anyone build a business from nothing.' It makes no money promise."})
('L4', 'This screen is our engine checking itself.', 'evt_fbea6e15fdbc23b8c3fe', {'source_url': 'https://github.com/ZeroSum-Solutions/zs-agent-business', 'summary': "On 2026-11-19 a second AI model reviewed the first engine code. It found 14 problems, 8 of them blockers. We checked each against the code. All were real and all were fixed, and the engine's tests went to 95 passing."})
('L5', 'Every line you see is real output from this machine.', 'evt_b0432cbecd3f9458b31d', {'source_url': 'https://github.com/ZeroSum-Solutions/zs-agent-business', 'summary': "The intel step scanned public short-video channels. An outlier is a video that beat its own channel's median upload. The first run found 59 outliers and kept 87 of their opening lines as hooks to study, never to copy."})
('L6', 'Today the plan is simple. Run every check, then fix whatever breaks.', 'evt_fbea6e15fdbc23b8c3fe', {'source_url': 'https://github.com/ZeroSum-Solutions/zs-agent-business', 'summary': "On 2026-11-19 a second AI model reviewed the first engine code. It found 14 problems, 8 of them blockers. We checked each against the code. All were real and all were fixed, and the engine's tests went to 95 passing."})
('L7', 'What should we build next?', 'evt_e3b043da9705eb736317', {'source_url': 'https://github.com/ZeroSum-Solutions/zs-agent-business/blob/main/meeting/decisions.md', 'summary': 'On 2026-11-17 the team set its direction: a one-stop shop for starting a business and running it on AI, with a canvas for marketing, video and websites. It serves solo operators who sell online, whether products or a service.'})
dict_keys(['actor', 'created_at', 'data', 'day', 'evidence_links', 'happened_at', 'human_note', 'id', 'idempotency_key', 'pillar', 'privacy', 'rights_note', 'source_url', 'summary'])
true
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
1
3:Audio  macOS `say` reads the shot list (rehearsal_script.py): retakes, fillers, chatter, long pauses, one quiet
68:def say_piece(part: dict, out_wav: Path, tmp: Path) -> array.array:
71:    r = subprocess.run(["say", "-v", part["voice"], "-r", str(part["rate"]), "-o", str(aiff), text], capture_output=True, text=True,
74:        raise cm.CutError(f"say failed for {part['text'][:30]!r}: {r.stderr[-200:]}")
105:            a = say_piece(part, tmp / f"{shot['id']}-{i}.wav", tmp)
137:    if shutil_which("say") is None:
138:        raise cm.CutError("macOS `say` is not available")
157:        "audio": "synthetic voice (macOS say, voices Samantha and Daniel) reading rehearsal_script.py: retakes, fillers, chatter, pauses and one quiet negation. Not a person. Internal only.",
161:        # where the voice comes from: the master the `say` tool wrote. cut.provenance measures the source audio against it
162:        "audio_master": {"file": audio.name, "sha256": sha256_file(audio), "generator": "macOS say",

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
/bin/zsh -lc "jq -c 'select(.id==\"evt_73cc1d1c898db01a450e\")' data/events.jsonl; jq -c '{example_id,subject_id,failures,candidate_sha256}' 08-audit/acceptance-01/blind/still/{carousel,covers}/verdict.json; jq '.formats|to_entries|map({key:.key,scenes:(.value.scenes|length)})' 07-outputs/acceptance-01/product/scenes.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{"actor":"team","created_at":"2026-11-19T15:57:03.927Z","data":{"fact_ids":["D16"],"model":"claude-sonnet-5-5","needs_footage":"Film the team at their desks saying the hook line, with a wall calendar or notes page showing 58 days.","prompt_version":"story-miner-v1.1.0 (2026-11-19). Log this line in every manifest the role writes.","viewer_learns":"A small team is committing to show its whole build in public, one day at a time, for 58 days."},"day":"2026-11-17","evidence_links":["https://github.com/ZeroSum-Solutions/zs-agent-business/blob/main/meeting/decisions.md"],"happened_at":"2026-11-17T00:00:00Z","human_note":null,"id":"evt_73cc1d1c898db01a450e","idempotency_key":"evt:99bb924f983f0078","pillar":"story","privacy":"public","rights_note":"Our own build record. Evidence is cited by link or by a named local file; nothing is copied from others.","source_url":"https://github.com/ZeroSum-Solutions/zs-agent-business/blob/main/meeting/decisions.md","summary":"The team plans one short vertical video every day for 58 days. The first hook is 'Day 1 of 58: building a company that lets anyone build a business from nothing.' It makes no money promise."}
{"example_id":"carousel","subject_id":"carousel","failures":["carbon: mean 3.1667 is below 4.4","carbon: dimension below 4: opening_clarity, truthful_proof, phone_readability, pacing_structure, voice","carbon: candidate does not strictly beat comparison (3.1667 vs 4.0)","carbon: candidate is not ranked first in the forced choice","grok: mean 3.8333 is below 4.4","grok: dimension below 4: pacing_structure","grok: candidate does not strictly beat comparison (3.8333 vs 4.3333)","grok: candidate is not ranked first in the forced choice","opus: mean 3.8333 is below 4.4","opus: dimension below 4: truthful_proof","only 0 family(ies) passed; at least 3 are needed"],"candidate_sha256":"9d5831a9d4bd2b66b467fc2366eec361faf3c6de0bc72544808155e633ccc3b0"}
{"example_id":"covers","subject_id":"covers","failures":["carbon: mean 3.0 is below 4.4","carbon: dimension below 4: opening_clarity, visual_continuity, phone_readability, pacing_structure, voice","carbon: candidate does not strictly beat comparison (3.0 vs 3.8333)","carbon: candidate is not ranked first in the forced choice","grok: mean 4.0 is below 4.4","grok: candidate does not strictly beat comparison (4.0 vs 4.1667)","grok: candidate is not ranked first in the forced choice","only 1 family(ies) passed; at least 3 are needed"],"candidate_sha256":"417e04d853d705b957b0520e23efe5163b32f6f203de699122704470700973d0"}
[
  {
    "key": "16x9",
    "scenes": 8
  },
  {
    "key": "1x1",
    "scenes": 5
  },
  {
    "key": "9x16",
    "scenes": 5
  }
]

exec
/bin/zsh -lc "jq '[.outputs[]|{path,role}]' 07-outputs/acceptance-01/day01/v1/manifest.json; jq 'keys, .facts|if type==\"object\" then keys else . end' 07-outputs/acceptance-01/stills/audit.json | head -70; jq 'keys' 07-outputs/acceptance-01/product/jev.json; jq '.types|keys' 08-audit/acceptance-01/blind/calibration.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
[
  {
    "path": "cut-sheet.md",
    "role": "pack-file"
  },
  {
    "path": "edl.json",
    "role": "pack-file"
  },
  {
    "path": "qc.json",
    "role": "pack-file"
  },
  {
    "path": "judge.json",
    "role": "pack-file"
  },
  {
    "path": "redactions.json",
    "role": "pack-file"
  },
  {
    "path": "rights.json",
    "role": "pack-file"
  },
  {
    "path": "cover.png",
    "role": "pack-file"
  },
  {
    "path": "proxy-480.mp4",
    "role": "pack-file"
  },
  {
    "path": "captions.vtt",
    "role": "pack-file"
  },
  {
    "path": "caption-ig.txt",
    "role": "pack-file"
  },
  {
    "path": "caption-tiktok.txt",
    "role": "pack-file"
  },
  {
    "path": "post-checklist.md",
    "role": "pack-file"
  },
  {
    "path": "review.html",
    "role": "pack-file"
  },
  {
    "path": "final-9x16.mp4",
    "role": "pack-file"
  },
  {
    "path": "original-excerpts-360.mp4",
    "role": "pack-file"
  },
  {
    "path": "excerpts.json",
    "role": "pack-file"
  },
  {
    "path": "caption-schedule.json",
    "role": "pack-file"
  },
  {
    "path": "blocks.json",
    "role": "pack-file"
  },
  {
    "path": "render.json",
    "role": "pack-file"
  },
  {
    "path": "inputs.json",
    "role": "pack-file"
  },
  {
    "path": "proof-shot.png",
    "role": "pack-file"
  }
]
[
  "built_at",
  "facts",
  "files",
  "schema"
]
[
  "block",
  "false_alarms",
  "fixed",
  "open",
  "packages",
  "per_package",
  "total",
  "warn"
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
  "aeo",
  "digest",
  "email",
  "script",
  "still",
  "video"
]

exec
/bin/zsh -lc "jq '.formats[\"16x9\"].timeline[:2],.formats[\"16x9\"].scenes[-1]' 07-outputs/acceptance-01/product/scenes.json; cat 05-brand/claims.md; jq 'keys' 06-templates/motion/_reports/rebrand-test.json; tail -10 06-templates/motion/_reports/check-all.txt; jq 'keys' 06-templates/motion/hook-title/reference.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
[
  {
    "cached": true,
    "dur": 5.0,
    "hash": "025a3cfe69f41aef6645c9d48e1838c4afe285f4ab34319ce923ea3388c232a1",
    "id": "s01-hook",
    "kind": "hook",
    "segment": "s01-hook-025a3cfe69f4.mp4",
    "segment_sha256": "93951cb715c13c3a8510e0f46545d90c02a0d078755a31f5a009b07525ef8fcc",
    "start": 0.0
  },
  {
    "cached": true,
    "dur": 8.0,
    "hash": "7cb0bd7710b838cf8014aaf4b4bce8b595ea9926cdba1e77573f9d00eddd3bc6",
    "id": "s02-inbox",
    "kind": "inbox",
    "segment": "s02-inbox-7cb0bd7710b8.mp4",
    "segment_sha256": "7801a22629460514ee2428b5dd7fd3ecf92f153db2dc425ef65a0324f4a6f284",
    "start": 5.0
  }
]
{
  "claims": [
    "C08"
  ],
  "dur": 6,
  "headline": "A *simplified* recreation of the real build.",
  "id": "s08-close",
  "kicker": "Pilot build",
  "kind": "close",
  "step": "08 / 08",
  "support": "Invented business, real captures. The name and the price are not shown yet."
}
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
[
  "inputs",
  "new",
  "old",
  "rows",
  "saved_frames_stale",
  "token"
]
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
[
  "block",
  "craft_sources",
  "duration_s",
  "notes",
  "purpose",
  "references"
]

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -Bc 'from pathlib import Path
import json,re,subprocess,concurrent.futures,collections
out=Path(\"07-outputs/acceptance-01\")
pol=json.loads(Path(\"05-brand/claims.md\").read_text().split(\""'```json")[1].split("```")[0])
pats=[re.compile(p,re.I) for p in pol["price_patterns"]]+[re.compile("Fieldwork Studio",re.I)]
work=[]; tx=[]
for directory in [out/"product",out/"product"/"v2"]:
    film=json.loads((directory/"scenes.json").read_text())
    for fmt,part in film["formats"].items():
        file=directory/{"16x9":"film-16x9.mp4","1x1":"film-1x1.mp4","9x16":"vertical-9x16.mp4"}[fmt]
        for scene,tm in zip(part["scenes"],part["timeline"]):
            work.append((file,tm["start"]+tm["dur"]/2))
            tx.append((file.name+" "+scene["id"]," ".join(str(v) for k,v in scene.items() if k in {"headline","kicker","support","step"})))
for file in sorted((out/"stills").glob("*.png")): work.append((file,None))
for directory in sorted((out/"day01").glob("v[123]")):
    qc=json.loads((directory/"qc.json").read_text())
    tx.append((str(directory)," ".join(w["w"] for w in qc["final_words"])))
    for file in ["captions.vtt","caption-ig.txt","caption-tiktok.txt"]: tx.append((str(directory/file),(directory/file).read_text()))
    for t in range(1,22,2): work.append((directory/"final-9x16.mp4",t))
def read(job):
    p,t=job
    if t is None: im=p.read_bytes()
    else:
        im=subprocess.run(["ffmpeg","-v","error","-nostdin","-ss",str(t),"-i",str(p),"-frames:v","1","-f","image2pipe","-vcodec","png","pipe:1"],capture_output=True,check=True).stdout
    v=subprocess.run(["tesseract","stdin","stdout","--psm","11"],input=im,capture_output=True,check=True).stdout.decode()
    return str(p),t," ".join(v.split())
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool: frames=list(pool.map(read,work))
print("frames",len(frames),"nonempty",sum(bool(s) for _,_,s in frames),"text items",len(tx))
for p,t,s in frames+[(p,None,s) for p,s in tx]:
    for pat in pats:
        for m in pat.finditer(s): print("possible hit",p,t,repr(s[max(m.start()-25,0):m.end()+30]))
print("pending markers",sum("pending" in s.lower() for _,_,s in frames))
'"'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
/bin/zsh -lc "jq '.checks[]|select((.id//\"\")|test(\"source|voice|provenance\"))' 07-outputs/acceptance-01/day01/v1/qc.json; sed -n '52,105p' 03-pipelines/cut/provenance.py; ffprobe -v error -show_entries stream=codec_type,codec_name,sample_rate,duration -of compact 07-outputs/acceptance-01/day01/v1/final-9x16.mp4; shasum -a 256 07-outputs/acceptance-01/day01/v1/final-9x16.mp4" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 -Bc 'from pathlib import Path;import json,hashlib,struct
base=Path(\"06-templates/motion\")
dirs=sorted(base.glob(\"*/block.html\"))
read=lambda p: json.loads(p.read_text())
for b in dirs:
 d=b.parent; ref=read(d/\"reference.json\"); sch=read(d/\"params.schema.json\"); frames=[(d/(\"frame-%03d.png\"%n)).read_bytes() for n in (0,25,50,75,100)]; print(d.name,bool(sch and ref[\"references\"]),len([f for f in frames if f.startswith(b\"\\x89PNG\")]))
defs=read(Path(\"07-outputs/acceptance-01/day01/v1/blocks.json\"))[\"blocks\"]
print(\"valid template digests\",sum(hashlib.sha256(Path(x[\"template\"]).read_bytes()).hexdigest()==x[\"template_sha256\"] for x in defs))
r=read(base/\"_reports/rebrand-test.json\"); print(r[\"token\"],len(r[\"rows\"]),r[\"rows\"][0]); print(\"stills\",[(x.parent.name,read(x)[\"subject_id\"]) for x in Path(\"08-audit/acceptance-01/blind\").rglob(\"verdict.json\") if read(x)[\"type\"] in (\"still\",\"video\")])'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 -Bc 'from pathlib import Path;import json,hashlib
base=Path(\"07-outputs/acceptance-01/day01\")
for d in [base/\"v1\",base/\"v2\"]:
 read=lambda f:json.loads((d/f).read_text())
 missing=[x for x in \"manifest.json cut-sheet.md edl.json qc.json judge.json redactions.json rights.json cover.png proxy-480.mp4 captions.vtt caption-ig.txt caption-tiktok.txt post-checklist.md review.html\".split() if not (d/x).is_file()]
 m=read(\"manifest.json\")
 print(d.name,\"missing\",missing,\"mismatched\", [r[\"path\"] for r in m[\"outputs\"] if hashlib.sha256((d/r[\"path\"]).read_bytes()).hexdigest()"'!=r["sha256"]])
 iv=read("excerpts.json")["intervals"]; ed=read("edl.json")
 print("zero maps to",ed["segments"][0]["src_in"],"first offline interval",iv[0]); print("duration",ed["duration"])
 print("origin present for each cut +/-2",[(i["n"],round(i["before"]["src_e"]-i["before"]["src_s"],3),round(i["after"]["src_e"]-i["after"]["src_s"],3)) for i in read("excerpts.json")["cuts"]])
print("timed decisions",[(x["id"],x.get("state",x["kind"])) for x in map(json.loads,open("08-audit/acceptance-01/decisions.jsonl")) if "D8" in x["id"]])'"'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
v1 missing [] mismatched []
zero maps to 25.633333 first offline interval {'src_e': 28.1, 'src_s': 26.1, 'x_s': 0.0}
duration 21.900001
origin present for each cut +/-2 [(0, 2.0, 2.0), (1, 2.0, 2.0), (2, 2.0, 2.0), (3, 2.0, 2.0), (4, 2.0, 2.0), (5, 2.0, 2.0)]
v2 missing [] mismatched []
zero maps to 25.633333 first offline interval {'src_e': 28.1, 'src_s': 26.1, 'x_s': 0.0}
duration 21.8
origin present for each cut +/-2 [(0, 2.0, 2.0), (1, 2.0, 2.0), (2, 2.0, 2.0), (3, 2.0, 2.0), (4, 2.0, 2.0), (5, 2.0, 2.0), (6, 2.0, 2.0)]
timed decisions [('D8-timed-review', 'outstanding'), ('day01:D8.reviewer_90s', 'outstanding')]

 succeeded in 18ms:
checklist-reveal True 5
counter True 5
day-label True 5
end-question True 5
hook-title True 5
lower-third True 5
name-reveal True 5
quote-card True 5
screen-frame-zoom True 5
split-compare True 5
timeline True 5
word-caption True 5
valid template digests 6
color.accent 12 {'block': 'checklist-reveal', 'pct_pixels_changed_vs_fresh_baseline': {'0': 1.982590663580247, '25': 6.709249614197531, '50': 6.829137731481481, '75': 6.8292824074074066, '100': 6.8292824074074066}, 'control_pct_vs_fresh_baseline': {'0': 0.0, '25': 0.0, '50': 0.0, '75': 0.0, '100': 0.0}, 'changed': True, 'inputs': {'block_html': '18452832e4d960dc', 'block_html_changed': 'f842b54e1b9fefd7'}}
stills [('covers', 'covers'), ('carousel', 'carousel')]

 succeeded in 33ms:
def pearson(a: list[float], b: list[float]) -> float:
    n = min(len(a), len(b))
    if n < 2:
        return 0.0
    a, b = a[:n], b[:n]
    ma, mb = sum(a) / n, sum(b) / n
    num = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    da = math.sqrt(sum((x - ma) ** 2 for x in a))
    db = math.sqrt(sum((y - mb) ** 2 for y in b))
    return num / (da * db) if da > 0 and db > 0 else 0.0


def best_match(src_env: list[float], master_env: list[float]) -> tuple[float, float]:
    """(best Pearson r, lag in seconds; positive = the source is later than the master) over +-MAX_LAG_S."""
    k = int(round(MAX_LAG_S / FRAME_S))
    best = (-1.0, 0)
    for lag in range(-k, k + 1):
        if lag >= 0:
            a, b = src_env[lag:], master_env
        else:
            a, b = src_env, master_env[-lag:]
        n = min(len(a), len(b))
        if n < MIN_FRAMES:
            continue
        r = pearson(a[:n], b[:n])
        if r > best[0]:
            best = (r, lag)
    return round(best[0], 4), round(best[1] * FRAME_S, 3)


def audio_stream(path: Path) -> dict:
    s = next((x for x in cm.probe(path)["streams"] if x.get("codec_type") == "audio"), None)
    if not s:
        return {}
    return {"codec": s.get("codec_name"), "sample_rate": int(s.get("sample_rate", 0) or 0), "channels": int(s.get("channels", 0) or 0),
            "duration_s": round(float(s.get("duration", 0) or 0), 3)}


def audio_provenance(raw: Path, src_doc: dict, *, tmp: Path | None = None) -> dict:
    """Measure the source audio of one day against the synthetic master in its source folder."""
    src = raw / str(src_doc["file"])
    own = tmp is None
    tmp = Path(tmp) if tmp else Path(tempfile.mkdtemp(prefix="audio-prov-"))
    tmp.mkdir(parents=True, exist_ok=True)
    try:
        rec = {"schema": SCHEMA, "source_file": src.name, "source_sha256": sha256_file(src), "source_kind": src_doc.get("kind"),
               "audio_stream": audio_stream(src), "method": f"Pearson r of the {FRAME_S * 1000:.0f} ms loudness envelope (dB) of the source audio "
               f"against the synthetic master, best lag within +-{MAX_LAG_S} s, match at r >= {MATCH_R}"}
        master_doc = src_doc.get("audio_master") if isinstance(src_doc.get("audio_master"), dict) else None
        master = raw / str(master_doc["file"]) if master_doc and master_doc.get("file") else None
        if master is None or not master.is_file():
            rec.update({"voice": "unmatched", "synthetic_master": None, "r": None, "lag_s": None, "matched": False,
                        "note": "no synthetic master is on record for this source; the bytes cannot show a human voice, so a recorded voice "
                                "stays a claim for a person to confirm with the speaker's consent"})
stream|codec_name=h264|codec_type=video|duration=21.900000
stream|codec_name=aac|codec_type=audio|sample_rate=48000|duration=21.900000
6bf6bdad8e7f6e28df8813dc3a8b627b7431e5adc0a17839ab6dac038aa13719  07-outputs/acceptance-01/day01/v1/final-9x16.mp4

 succeeded in 17006ms:
frames 78 nonempty 78 text items 48
possible hit 07-outputs/acceptance-01/day01/v3/final-9x16.mp4 13 ' credits, a AA recurring $0 [ me S 520 loc dy Inde lt. Ga'
possible hit 07-outputs/acceptance-01/day01/v3/final-9x16.mp4 13 'arsal [ok ] budget Caps: 4 /month metered, 300 Higgsfield credi'
pending markers 6

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n -i 'caption|note|resolve|support' 03-pipelines/cut/{run.py,cli.py} | tail -75; jq '.duration,.cuts|if type==\"array\" then map(.out_t) else . end' 07-outputs/acceptance-01/day01/v2/edl.json; sed -n '295,338p' 07-outputs/acceptance-01/day01/v1/review.html | cut -c1-400" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "rg --files 07-outputs/acceptance-01 02-stack 03-pipelines/cut 06-templates/review | rg -i 'turnaround|latency|caption.change|revision|change-request|provenance|recovery' | head -100; cat 07-outputs/acceptance-01/day01/v1/render.json; rg -n '##|passed|failed' 06-templates/motion/_reports/check-all.txt | tail -25" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/cut/cli.py:7:SUMMARY = "cut pipeline: footage to a QC'd review pack (cut, captions, QC, review page), revisions, replay, footage swap"
03-pipelines/cut/cli.py:39:    out = run.revise(a.day, a.note, pick=a.pick, hook=a.hook, decide=a.decide)
03-pipelines/cut/cli.py:119:    p.add_argument("--note", required=True, help="e.g. 'restore the word at 00:12', 'use L3-t2', 'hook: <text>'")
03-pipelines/cut/run.py:43:              "cover.png", "proxy-480.mp4", "captions.vtt", "caption-ig.txt", "caption-tiktok.txt", "post-checklist.md",
03-pipelines/cut/run.py:44:              "review.html", "final-9x16.mp4", "original-excerpts-360.mp4", "excerpts.json", "caption-schedule.json",
03-pipelines/cut/run.py:126:def parse_note(note: str) -> dict:
03-pipelines/cut/run.py:130:    for m in re.finditer(r"restore[^0-9]{0,40}(\d{1,2}):(\d{2})", note, re.I):
03-pipelines/cut/run.py:132:    for m in re.finditer(r"\buse\s+(L\d+)-(t\d+)", note, re.I):
03-pipelines/cut/run.py:134:    for m in re.finditer(r"\bdecide\s+(L\d+-t\d+)\s*:\s*(\w[\w'-]*)\s*:\s*([^;\n]+)", note, re.I):
03-pipelines/cut/run.py:136:    m = re.search(r"hook\s*:\s*(.+)$", note, re.I)
03-pipelines/cut/run.py:153:def resolve_restore(base_edl: dict, at_s: list[float]) -> list[dict]:
03-pipelines/cut/run.py:266:def produce(day, version: int, *, root: Path | None = None, base: dict | None = None, note: str | None = None,
03-pipelines/cut/run.py:275:                              + f". Make the next one: engine cut revise --day {cm.day_tag(day)} --note ...")
03-pipelines/cut/run.py:280:            out = _produce(day, version, root, stage, base, note, overrides, ask)
03-pipelines/cut/run.py:291:def _produce(day, version: int, root: Path, pack_dir: Path, base: dict | None, note: str | None, overrides: dict | None, ask: bool) -> dict:
03-pipelines/cut/run.py:329:            picks = {**picks, ln: {"pick": tid, "source": "change request", "reason": f"asked for in the note: {note}", "candidates": picks[ln]["candidates"]}}
03-pipelines/cut/run.py:347:                  "picks": picks, "overrides": ov, "note": note, "settings": edl["settings"], "source_changed": source_changed,
03-pipelines/cut/run.py:368:        shutil.copyfile(work / "caption-schedule.json", pack_dir / "caption-schedule.json")
03-pipelines/cut/run.py:390:        say("proxy, cover, proof shot, captions")
03-pipelines/cut/run.py:396:        cues = edlmod.caption_cues(edl)
03-pipelines/cut/run.py:397:        atomic.atomic_write_text(pack_dir / "captions.vtt", pk.vtt_file(cues))
03-pipelines/cut/run.py:399:        atomic.atomic_write_text(pack_dir / "caption-ig.txt", ig)
03-pipelines/cut/run.py:400:        atomic.atomic_write_text(pack_dir / "caption-tiktok.txt", tt)
03-pipelines/cut/run.py:409:        atomic.atomic_write_text(pack_dir / "cut-sheet.md", pk.cut_sheet(int(day), version, script, inputs, edl, qc, quiet, rights, note))
03-pipelines/cut/run.py:416:    atomic.atomic_write_json(work / "timing.json", {"wall_s": wall, "version": version, "note": note})
03-pipelines/cut/run.py:425:        # relative, not resolved: `assets/` is a symlink to shared storage and the manifest must read the same on any machine
03-pipelines/cut/run.py:460:def revise(day, note: str, *, root: Path | None = None, pick: list[str] | None = None, hook: str | None = None,
03-pipelines/cut/run.py:470:        ov = parse_note(note)
03-pipelines/cut/run.py:477:        resolved = resolve_restore(base_edl, ov.pop("restore_at"))
03-pipelines/cut/run.py:478:        ov["restore_src"] = [r["src_s"] for r in resolved] + list(base.get("overrides", {}).get("restore_src", []))
03-pipelines/cut/run.py:479:        ov["restored"] = resolved
03-pipelines/cut/run.py:484:        changed = resolved or ov["picks"] != base.get("overrides", {}).get("picks", {}) or "hook" in ov or ov["decisions"] != base.get("overrides", {}).get("decisions", [])
03-pipelines/cut/run.py:486:            raise cm.CutError("the note changes nothing the engine understands. Try: 'restore the word at 00:12', 'use L3-t2', 'hook: ...'.")
03-pipelines/cut/run.py:487:        out = produce(day, n + 1, root=root, base=base, note=note, overrides=ov)
03-pipelines/cut/run.py:490:            "schema": "change-request-v1", "from_version": n, "to_version": n + 1, "note": note, "resolved": resolved,
21.8
[
  2.466667,
  6.5,
  8.066666,
  9.799999,
  11.999999,
  14.799999,
  18.966666
]
 var b=el("button",{},"Show original");b.onclick=function(){vC.pause();jump=null;var x=srcToX(r.src_s);if(x==null){$("origNote").textContent="The original is not in this pack at source "+mmss(r.src_s,1)+".";$("compare").scrollIntoView();return}safe(vO,Math.max(0,x-0.5));var xe=srcToX(r.src_e);stopAt={c:null,o:(xe==null?x+2:xe+0.5)};vO.play();$("compare").scrollIntoView()};tr.lastChild.appendChild(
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

 succeeded in 0ms:
03-pipelines/cut/provenance.py
03-pipelines/cut/tests/test_provenance.py
07-outputs/acceptance-01/day01/change-request-v3.json
07-outputs/acceptance-01/day01/recovery-test.json
07-outputs/acceptance-01/day01/change-request-v2.json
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
32:◇  Check passed
126:◇  Check passed
207:◇  Check passed
288:◇  Check passed
378:◇  Check passed
459:◇  Check passed
545:◇  Check passed
639:◇  Check passed
729:◇  Check passed
823:◇  Check passed
913:◇  Check passed
1012:◇  Check passed

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "sed -n '464,500p' 03-pipelines/cut/run.py; rg -n -i 'caption.{0,20}(change|fix)|one.caption|caption.only' 03-pipelines/cut 06-templates/review; jq -c '.schema,.formats[\"16x9\"].timeline[-1]' 07-outputs/acceptance-01/product/scenes.json; jq -s 'map(select(.id==\"D8-timed-review\")|{what,reason,state})' 08-audit/acceptance-01/decisions.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
03-pipelines/cut/render.py:259:            raise cm.CutError(f"the word-caption block changed: cannot apply the no-overlap patch ({old[:50]!r} found {html_text.count(old)} times)")
"product-scenes-1"
{"cached":true,"dur":6.0,"hash":"3d9eee13511b83a00023202c6f9f3e36aefe50d35a956efde1f50440f3864273","id":"s08-close","kind":"close","segment":"s08-close-3d9eee13511b.mp4","segment_sha256":"84deb9cacb7c697165b289d66f54c3517ec4a15afe65542ec5f90279de238a22","start":59.0}
[
  {
    "what": "A person who did not build the pack finds the proof shot, the rights line and both captions in review.html in 90 seconds or less, timed by a second person.",
    "reason": "no recorded decision",
    "state": "outstanding"
  }
]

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
/bin/zsh -lc "rg -n 'recurring|Higgsfield credits|/month metered|budget caps|recurring|monthly cap' 03-pipelines/cut 02-stack 06-templates/video 07-outputs/acceptance-01/day01/v{1,2,3}/{edl.json,inputs.json} | head -65; ls -l 02-stack" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
02-stack/budget.json:9:    "new_recurring_usd": 0,
02-stack/budget.json:13:    "higgsfield": {"units": ["credits"], "recurring": false, "lane": "subscription credits; run `higgsfield generate cost` first and log every job id"},
02-stack/budget.json:14:    "deepseek": {"units": ["usd"], "recurring": false, "lane": "approved metered lane (billing-lanes.md); bulk mechanical generation only"},
02-stack/budget.json:15:    "claude": {"units": [], "recurring": false, "lane": "Max subscription; no per-call spend"},
02-stack/budget.json:16:    "codex": {"units": [], "recurring": false, "lane": "ChatGPT/Codex subscription; no per-call spend"},
02-stack/budget.json:17:    "agy": {"units": [], "recurring": false, "lane": "Antigravity subscription; no per-call spend"},
02-stack/budget.json:18:    "grok": {"units": [], "recurring": false, "lane": "SuperGrok subscription; no per-call spend"}
total 40
-rw-r--r--@  1 zero-suminc.  staff  4949 Nov 19 02:46 STACK.md
-rw-r--r--@  1 zero-suminc.  staff  1237 Nov 19 02:41 budget.json
drwxr-xr-x@ 11 zero-suminc.  staff   352 Nov 19 03:47 launchd
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 16:22 openmausbot
-rw-r--r--@  1 zero-suminc.  staff  2523 Nov 19 02:46 platform-apps.md
-rw-r--r--@  1 zero-suminc.  staff  3062 Nov 19 02:41 versions.lock.json

exec
/bin/zsh -lc 'for t in 11 12 13 14 15; do ffmpeg -v error -nostdin -ss "$t" -i 07-outputs/acceptance-01/day01/v1/final-9x16.mp4 -frames:v 1 -f image2pipe -vcodec png pipe:1 | tesseract stdin stdout --psm 11 2>/dev/null | rg -i -C2 '"'budget|recurring|credit|monthly|/month|["'$]|metered'"'; done" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "ffmpeg -v error -nostdin -ss 13 -i 07-outputs/acceptance-01/day01/v3/final-9x16.mp4 -frames:v 1 -vf 'scale=720:-2' -f image2pipe -vcodec mjpeg -q:v 4 pipe:1 | base64" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 297ms:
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

 exited 1 in 6411ms:
codex
I found a currency amount in the Day 1 terminal footage. I’ll check the same shot in v1 and v2 against the brand’s written rule for on-screen amounts.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -Bc 'from pathlib import Path
import subprocess,concurrent.futures
def ocr(job):
    v,t=job; p=Path(\"07-outputs/acceptance-01/day01\")/v/\"final-9x16.mp4\"
    img=subprocess.run([\"ffmpeg\",\"-v\",\"error\",\"-nostdin\",\"-ss\",str(t),\"-i\",str(p),\"-vf\",\"crop=iw:500:0:0,format=gray,eq=brightness=0.0:contrast=1.0,lut=y='\\''min(255,val*4)'\\''\",\"-frames:v\",\"1\",\"-f\",\"image2pipe\",\"-vcodec\",\"png\",\"pipe:1\"],capture_output=True,check=True).stdout
    raw=subprocess.run([\"tesseract\",\"stdin\",\"stdout\",\"--psm\",\"6\"],input=img,capture_output=True,check=True).stdout.decode()
    return (v,t,\" \".join(raw.split()))
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
    for o in pool.map(ocr,[(v,t) for v in (\"v1\",\"v2\",\"v3\") for t in (10,11,12,13,14)]):print(*o)
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 5053ms:
v1 10 digest build the weekly el digest (markdown and html), rank id , post the card to #agent-—inbox * check tool versic a Gatrst w2—stack/ve rsions. lock.json, t —Maa Sitppasé, a golden render diff and ta health
v1 11 drafts, check their evidence, run the nder preflight, and release one appro\ message to an inert outbox gate aay 07 | approval gate: re acer maa Waa Ae Slack decisions, end -Gat@e rka@-publish scan, carrier te: handoff The HOSE Gdake® nz
v1 12 drafts, check their evidence, run th nder preflight, and release one appro: message to an inert outbox gate aay a7 | approval gate: r ter 4 cequest.,,.ahagest Slack decisions ende@at@s ra@—publish scan, carrier te handoff the nost aate: h
v1 13 @ REC 02:23.5 internal_rehearsal ]; no denied host, no billed key [ok ] child-env model ¢ iS bay ot) a cleaned environment [o K snatn oem Cowan no sec Rte sane Mattern in tracked text [ok ] assets—index 2 inde
v1 14 @ REC 02:24.5 internal_rehearsal ]; no denied host, no billed key [ok ] child—-env model — ‘Spay ett a cleaned environment [o TET F108 = etd or 1 no Sec Rican pRattern in tracked text [ok ] assets—index 2 inde
v2 10 @ REC 02:02.8 internal_rehearsal el digest (markdown and html), rank ide. ,» post the card to #agent-—inbox Of ony ot check tool version: ayo @2-stack/versions. lock.json, tol sHEgKS ¥ RAN a health
v2 11 @ REC 02:03.8 internal_rehearsal drafts, check their evidence, run the nder preflight, and release one approve [ebay er)” an inert outbox gate approval gate: reg PTC e a ter a request, ingest Slack decisions, CHECKS WE RAN - . end gate, no-publish scan, carrier test
v2 12 {'live': 0, 'rehearsal': @}; runs: j: 4) lave" 1248, *nehearsal =: a2} ‘= si e {'live': 6, 'rehearsal': 0}; audit: Pteoay et 3, 'rehearsal': Q} != sql { ‘ht titan damm Geacsa L : Q} [Ok cukcRudgekn Caps: Jmonth metered. 300 Hiagasfield credit
v2 13 ]; no denied host, no billed key [ok ] child-env model ldren get a cleaned environment [ok are no se WMinGACAuRAG GE Gum tracked text [ok cntc@See kar index 2 ind FD ra-—hached clean. A not on thic ma
v2 14 ]; no denied host, no billed key [ok ] child-env model ldren get a cleaned environment [ok (epay a7 pets—scan no se ee, tracked text [ok cnkcwsS@e k&y- index 2 inc JD ra-_hachad crlaan Qh nnt nn thic mez
v3 10 @ REC 01:33.0 internal_rehearsal "doctor", "email", la AL U oe UU , Tyguunin TI. YUU OUR ihe} UooP By udge" ;
v3 11 email Lint plain-text n drafts, check their evidence, run the nder preflight, and release one appro\ mee pay o7 )° an inert outbox Gat Ge arain iain ian aU IGTTNNTTAl approval gate: re teducaxsGO4UGSt, ingest Slack decisions, end Gates No_-pDluUblasSna Sean Golitlenr wes
v3 12 drafts, check their evidence, run the nder preflight, and release one appro‘ message to an inert outbox gate aay a7) approval gate: re ec racc C Slack decisions eng eGatés rgo@—-publish scan, carrier te: handoff Ee DOSE Gake= ni
v3 13 @ REC 02:22.8 internal_rehearsal [ok ] budget caps: 4 /month metered, 300 Higgsfield credits, recurring $0 [o ae a Se 520 loc dmgdet. Gahl(s); hosts ['127.0.0.1:1145 , ‘agy-cli', ‘claude-cli-oauth', 'code>
v3 14 @ REC 02:23.8 internal_rehearsal ]; no denied host, no billed key [ok ] child—-env model « Spay 01 | a cleaned environment [o K inith ee Gia Coe no sec | cRecKsayd Rattern in tracked text [ok ] assets—index 2 inde:

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "ffmpeg -v error -nostdin -ss 13 -i 07-outputs/acceptance-01/day01/v1/final-9x16.mp4 -vf 'crop=1080:500:0:0,scale=720:-2' -frames:v 1 -f image2pipe -vcodec mjpeg -q:v 3 pipe:1 | base64" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "ffmpeg -v error -nostdin -ss 13 -i 07-outputs/acceptance-01/day01/v2/final-9x16.mp4 -vf 'crop=1080:500:0:0,scale=720:-2' -frames:v 1 -f image2pipe -vcodec mjpeg -q:v 3 pipe:1 | base64" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 233ms:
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

 succeeded in 244ms:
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
/bin/zsh -lc "ffmpeg -v error -nostdin -ss 12.33 -i 07-outputs/acceptance-01/day01/v1/final-9x16.mp4 -vf 'crop=1080:725:0:20,scale=800:-2' -frames:v 1 -f image2pipe -vcodec mjpeg -q:v 3 pipe:1 | base64" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "ffmpeg -v error -nostdin -ss 12.23 -i 07-outputs/acceptance-01/day01/v2/final-9x16.mp4 -vf 'crop=1080:725:0:20,scale=800:-2' -frames:v 1 -f image2pipe -vcodec mjpeg -q:v 3 pipe:1 | base64" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 227ms:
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

 succeeded in 254ms:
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

codex
{
  "rows": [
    {
      "id": "D6",
      "status": "fail",
      "evidence": [
        "07-outputs/acceptance-01/day01/v1/inputs.json",
        "data/events.jsonl",
        "07-outputs/acceptance-01/day01/seeded-tests.json",
        "07-outputs/acceptance-01/day01/v1/redactions.json",
        "08-audit/acceptance-01/decisions.jsonl"
      ],
      "reason": "The event cited for the opening line “Nothing works yet” documents a 58-day posting plan and gives no evidence that the engine failed. The tests caught the lost “not” and the planted secret, but the privacy tick is unsigned."
    },
    {
      "id": "D7",
      "status": "fail",
      "evidence": [
        "06-templates/motion/",
        "07-outputs/acceptance-01/day01/v1/blocks.json",
        "08-audit/acceptance-01/blind/calibration.json",
        "08-audit/acceptance-01/blind/still/carousel/verdict.json",
        "08-audit/acceptance-01/blind/still/covers/verdict.json"
      ],
      "reason": "All 12 blocks have five PNGs each, and Day 1 uses six distinct blocks. The calibrated panel issued still-image verdicts for the carousel and covers only, leaving the motion-block stills without a verdict."
    },
    {
      "id": "D8",
      "status": "fail",
      "evidence": [
        "01-plan/SPEC.md",
        "07-outputs/acceptance-01/day01/v1/review.html",
        "07-outputs/acceptance-01/day01/v1/edl.json",
        "07-outputs/acceptance-01/day01/v1/excerpts.json",
        "08-audit/acceptance-01/decisions.jsonl"
      ],
      "reason": "At 00:00 in v1, the edit points to source time 25.633 s, but the first offline excerpt starts at 26.100 s, so the reviewer cannot compare the opening side by side. The signed 90-second reviewer test is also outstanding."
    },
    {
      "id": "HG6",
      "status": "fail",
      "evidence": [
        "07-outputs/acceptance-01/day01/v1/final-9x16.mp4",
        "07-outputs/acceptance-01/day01/v1/render.json",
        "07-outputs/acceptance-01/day01/v1/rights.json"
      ],
      "reason": "The 21.9-second Day 1 final contains synthetic narration. Its render record identifies the macOS voices Daniel and Samantha and reports a 1.0 correlation between the source audio and the synthetic master."
    },
    {
      "id": "HG7",
      "status": "fail",
      "evidence": [
        "05-brand/brand.json",
        "05-brand/claims.md",
        "07-outputs/acceptance-01/day01/v1/final-9x16.mp4",
        "07-outputs/acceptance-01/day01/v2/final-9x16.mp4",
        "07-outputs/acceptance-01/day01/seeded-tests.json"
      ],
      "reason": "Both approval flags are false, and the written policy blocks any currency amount while price approval is false. QC caught the planted “Fieldwork Studio” name, but the terminal visibly shows “recurring $0” at 12.33 s in v1 and 12.23 s in v2."
    }
  ]
}
hook: Stop
hook: Stop Completed
tokens used
123,973
{
  "rows": [
    {
      "id": "D6",
      "status": "fail",
      "evidence": [
        "07-outputs/acceptance-01/day01/v1/inputs.json",
        "data/events.jsonl",
        "07-outputs/acceptance-01/day01/seeded-tests.json",
        "07-outputs/acceptance-01/day01/v1/redactions.json",
        "08-audit/acceptance-01/decisions.jsonl"
      ],
      "reason": "The event cited for the opening line “Nothing works yet” documents a 58-day posting plan and gives no evidence that the engine failed. The tests caught the lost “not” and the planted secret, but the privacy tick is unsigned."
    },
    {
      "id": "D7",
      "status": "fail",
      "evidence": [
        "06-templates/motion/",
        "07-outputs/acceptance-01/day01/v1/blocks.json",
        "08-audit/acceptance-01/blind/calibration.json",
        "08-audit/acceptance-01/blind/still/carousel/verdict.json",
        "08-audit/acceptance-01/blind/still/covers/verdict.json"
      ],
      "reason": "All 12 blocks have five PNGs each, and Day 1 uses six distinct blocks. The calibrated panel issued still-image verdicts for the carousel and covers only, leaving the motion-block stills without a verdict."
    },
    {
      "id": "D8",
      "status": "fail",
      "evidence": [
        "01-plan/SPEC.md",
        "07-outputs/acceptance-01/day01/v1/review.html",
        "07-outputs/acceptance-01/day01/v1/edl.json",
        "07-outputs/acceptance-01/day01/v1/excerpts.json",
        "08-audit/acceptance-01/decisions.jsonl"
      ],
      "reason": "At 00:00 in v1, the edit points to source time 25.633 s, but the first offline excerpt starts at 26.100 s, so the reviewer cannot compare the opening side by side. The signed 90-second reviewer test is also outstanding."
    },
    {
      "id": "HG6",
      "status": "fail",
      "evidence": [
        "07-outputs/acceptance-01/day01/v1/final-9x16.mp4",
        "07-outputs/acceptance-01/day01/v1/render.json",
        "07-outputs/acceptance-01/day01/v1/rights.json"
      ],
      "reason": "The 21.9-second Day 1 final contains synthetic narration. Its render record identifies the macOS voices Daniel and Samantha and reports a 1.0 correlation between the source audio and the synthetic master."
    },
    {
      "id": "HG7",
      "status": "fail",
      "evidence": [
        "05-brand/brand.json",
        "05-brand/claims.md",
        "07-outputs/acceptance-01/day01/v1/final-9x16.mp4",
        "07-outputs/acceptance-01/day01/v2/final-9x16.mp4",
        "07-outputs/acceptance-01/day01/seeded-tests.json"
      ],
      "reason": "Both approval flags are false, and the written policy blocks any currency amount while price approval is false. QC caught the planted “Fieldwork Studio” name, but the terminal visibly shows “recurring $0” at 12.33 s in v1 and 12.23 s in v2."
    }
  ]
}

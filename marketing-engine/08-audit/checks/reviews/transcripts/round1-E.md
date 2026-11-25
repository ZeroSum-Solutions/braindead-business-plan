Reading additional input from stdin...
OpenAI Codex v0.170.0
--------
workdir: /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
model: gpt-6.1-sol
provider: openai
approval: never
sandbox: read-only
reasoning effort: xhigh
reasoning summaries: none
session id: 01a1f509-4100-7610-be3d-f15f514bfc94
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 08-audit/checks/E1.py
- 08-audit/checks/E2.py
- 08-audit/checks/E3.py
- 08-audit/checks/E4.py
Context: 01-plan/RUBRIC.md is the rubric (rows E1, E2, E3, E4). A check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py). Scoring is all or nothing per row. A check must recompute from bytes (re-hash, re-parse, re-run commands, re-measure) and must not trust a pipeline's own report. It must never send, post, or spend. The rows that need a person (HUMAN) must return waiting, never pass.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests the rubric asks for are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.
Output: a list of findings, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect, and what input makes the check give the wrong answer. Fix: one sentence.` BLOCK = a wrong pass, or a crash or wrong fail that misleads the score. WARN = a weaker check than the rubric asks. Then, for every file listed, run `shasum -a 256 <file>` and print one line `TOKEN <relative/path>@<first 16 hex of the sha256>`. The last line must be `VERDICT: CLEAN` if you have no BLOCK and no WARN, otherwise `VERDICT: FINDINGS`.
codex
I’ll compare E1–E4 with the rubric and verifier framework, check each suspected defect against the code, then hash the four files.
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
/bin/zsh -lc 'cat /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
---
name: karpathy-guidelines
description: Behavioral guidelines to reduce common LLM coding mistakes. Use when writing, reviewing, or refactoring code to avoid overcomplication, make surgical changes, surface assumptions, and define verifiable success criteria.
license: MIT
---

# Karpathy Guidelines

Behavioral guidelines to reduce common LLM coding mistakes, derived from [Andrej Karpathy's observations](https://x.com/karpathy/status/2015883857489522876) on LLM coding pitfalls.

**Tradeoff:** These guidelines bias toward caution over speed. For trivial tasks, use judgment.

## 1. Think Before Coding

**Don't assume. Don't hide confusion. Surface tradeoffs.**

Before implementing:
- State your assumptions explicitly. If uncertain, ask.
- If multiple interpretations exist, present them - don't pick silently.
- If a simpler approach exists, say so. Push back when warranted.
- If something is unclear, stop. Name what's confusing. Ask.

## 2. Simplicity First

**Minimum code that solves the problem. Nothing speculative.**

- No features beyond what was asked.
- No abstractions for single-use code.
- No "flexibility" or "configurability" that wasn't requested.
- No error handling for impossible scenarios.
- If you write 200 lines and it could be 50, rewrite it.

Ask yourself: "Would a senior engineer say this is overcomplicated?" If yes, simplify.

## 3. Surgical Changes

**Touch only what you must. Clean up only your own mess.**

When editing existing code:
- Don't "improve" adjacent code, comments, or formatting.
- Don't refactor things that aren't broken.
- Match existing style, even if you'd do it differently.
- If you notice unrelated dead code, mention it - don't delete it.

When your changes create orphans:
- Remove imports/variables/functions that YOUR changes made unused.
- Don't remove pre-existing dead code unless asked.

The test: Every changed line should trace directly to the user's request.

## 4. Goal-Driven Execution

**Define success criteria. Loop until verified.**

Transform tasks into verifiable goals:
- "Add validation" → "Write tests for invalid inputs, then make them pass"
- "Fix the bug" → "Write a test that reproduces it, then make it pass"
- "Refactor X" → "Ensure tests pass before and after"

For multi-step tasks, state a brief plan:
```
1. [Step] → verify: [check]
2. [Step] → verify: [check]
3. [Step] → verify: [check]
```

Strong success criteria let you loop independently. Weak criteria ("make it work") require constant clarification.

exec
/bin/zsh -lc 'rg -n "marketing.engine|zs-agent-business|ZAB-68|acceptance.verifier" /Users/zero-suminc./.codex/memories/MEMORY.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
exec
/bin/zsh -lc "rg --files -g AGENTS.md -g CLAUDE.md -g BRIEF.md -g RUBRIC.md -g '*launch-plan*' -g decisions.md .. ../.." in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
../CLAUDE.md
../AGENTS.md
../BRIEF.md
../../zab68-marketing-engine/CLAUDE.md
../../zab68-marketing-engine/AGENTS.md
../../zab68-marketing-engine/BRIEF.md
../marketing-engine/01-plan/RUBRIC.md
../../zab68-marketing-engine/plans/v3-launch-plan-jan14.md
../../zab68-marketing-engine/meeting/decisions.md
../plans/v3-launch-plan-jan14.md
../../zab68-marketing-engine/marketing-engine/01-plan/RUBRIC.md
../meeting/decisions.md
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/CLAUDE.md
../research/01-mcp-discovery/design-mcp-research/tests/implementation/CLAUDE.md
../research/01-mcp-discovery/design-mcp-research/tests/implementation/memory/decisions.md
../../zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/memory/decisions.md

exec
/bin/zsh -lc 'pwd && git config --get remote.origin.url && git status --short' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
git@github.com:ZeroSum-Solutions/zs-agent-business.git
 M .gitignore
 M README.md
?? 02-stack/
?? 03-pipelines/
?? 04-agents/
?? 05-brand/
?? 06-templates/
?? 07-outputs/
?? 08-audit/
?? bin/
?? data/

codex
I’m using the Karpathy review guidelines to keep findings focused on defects that change the score and inputs that reproduce them.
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
/bin/zsh -lc 'cat ../AGENTS.md ../BRIEF.md ../plans/v3-launch-plan-jan14.md ../meeting/decisions.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'cat /Users/zero-suminc./.codex/skills/typesafe-jev/SKILL.md /Users/zero-suminc./.codex/skills/fable-mode/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
# zs-agent-business — rules for agents

This repo is ZS Agent Business: the launch of the agent-run business (soft launch 2027-01-14,
public 2027-01-27). Private repo `ZeroSum-Solutions/zs-agent-business`, owner Devin. These rules
add to `~/AGENTS.md` and win where they differ.

## Start here
1. Read `BRIEF.md`. It is the anchor: when a ticket, plan or idea disagrees with it, BRIEF.md wins.
2. Detail: `plans/v3-launch-plan-jan14.md`. Decisions: `meeting/decisions.md`.
3. Confirm you are in the right place: `git config --get remote.origin.url` must name
   `ZeroSum-Solutions/zs-agent-business` on github.com (with or without `.git`); `zs-plane next`
   prints `project ZAB` here. If your task belongs to another project, stop and go to that repo;
   do not do it from here.

## Tracker: Plane project ZAB only
- This repo's tickets are `ZAB-n`. Inside this repo, `zs-plane list|next|new` default to ZAB.
- Queue writes (`claim`, `release`, `handoff`, `block`, `review`, `finish`) take a full key
  (`ZAB-12`, not `12`) and work only from this repo or a worktree of it. Never claim or move ENG or
  ZSB tickets for work done here.
- Log a decision with `plane/decide.sh ZAB-n "text"` (posts on the ticket and appends to
  `meeting/decisions.md`). Only a person makes a decision; agents record what was said.
- Only tickets with "Agent ready" are agent work. "Needs human" tickets are for Devin, Alex or Meagan.

## What lives where
| Here (this repo) | Elsewhere — read only from this repo |
|---|---|
| Brief, plans, meeting notes, research, `plane/` scripts | `~/projects/zs-business`: client records, brand kits, CRM, booking (ZSB tickets) |
| The canvas app: `canvas/app/` | `~/projects/mish`: media runtime, `od` CLI — call it over HTTP/CLI |
| Board setup receipts (`plane/*.receipt.json`) | zs-design: reference MCP |

A change another repo needs is made in that repo, under its own AGENTS.md, on its own branch and
ticket. Do not edit files outside this repo from a session started here.

Exception, tooling tickets: ZAB-21 (agent queue) and similar tickets change shared tools in
`~/bin` (repo `wiggdevin/zs-bin`). Do that work in `~/bin` under `~/AGENTS.md`, with its own
branch, and name the ZAB ticket in the commit. The ZAB ticket records the result and tracks
acceptance; claim it with `zs-plane claim ZAB-21 --as <name> --anywhere` from `~/bin`.

## Hard rules (from BRIEF.md §6)
- A person approves every send to a real person, every public post and every new spend.
- Agents read client data; they do not write it without approval of the exact action. Client
  records and brand kits live in zs-business only, never in this repo.
- Every shipped asset has a rights line: inputs, source, licence. Log Higgsfield job IDs on the ticket.
- Every ticket says what "done" looks like.

## Git
- Docs, plans, meeting notes, research and `plane/` data: commit to `main` and push (the team's
  working log). Code under `canvas/` goes on a feature branch with the `ZAB-n` key in the branch
  name and lands through `~/bin/zs-land`.
- Conventional commits, no AI attribution lines.

## Memory
zs-memory project namespace: `zero-fleet__zs-agent-business`. Do not write this project's facts
into another project's namespace.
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
# ZS Agent Business — v3 launch plan (soft launch 2027-01-14, public go-live 2027-01-27)

First written 2026-11-17 after Devin's call: **launch January 14. Sell, market and build at the same
time. No gates.** Rewritten the same day to match `BRIEF.md` after grill rounds 1–3 and the recording
audit (decisions in `meeting/decisions.md`). When this plan and BRIEF.md disagree, BRIEF.md wins.
v1 (`v1-original-plan.md`) and v2 (`v2-fable-refined-plan.md`) stay as references.

⚠ marks an item that is still open. Open items go to the Monday Nov 23 review.

## 0. Ground rules (settled in the grill, 2026-11-17)
- Three tracks plus the platform run in parallel from today: **A. Sell** · **B. Market** ·
  **C. Canvas** · **Platform**. No gates; a ticket waits only on a real dependency.
- **Two dates (ZAB-45).** Jan 14: everything is built and soft-launched to friends and family.
  Jan 15–27: find and fix bugs. Jan 27: the public goes live. The agency booking goes live earlier.
- **The canvas is part of the product (ZAB-8, reversed in round 2).** It must become lightweight and do
  everything a business needs to market itself: websites, video, 3D. We also use it to market
  ourselves.
- **What we sell (ZAB-1):** a one-stop shop for starting a business and running it on AI. Two versions:
  the agency (we do it, from now) and self-serve (the portal). We sell services, not the platform:
  each branch (AEO, websites, tools like the one built for Laura) is sold once it is tested and works.
- **Who we serve:** solo operators who sell online, products or themselves as a service. Not narrowed
  to one niche. Targets come from the AI-recommendation data set (ZAB-50).
- People approve every send to a real person, every public post and every new spend.
- Paid ads are tabled until the product is further along; checked every Monday (ZAB-47).

## 1. Prices, hours and rhythm (settled)

**Agency, solo operators (ZAB-7):** Launch Kit **$1,500** one-off (site, portfolio, booking, AEO setup,
social profiles). Founding price **$750** for the first 3 clients, for case-study rights. Care plan
**$99/month**. ⚠ Whether free build clients use the founding slots is open (ZAB-53).

**Self-serve tiers:** Solo **$49**, Pro **$99**, Enterprise **$499** a month (confirm the Enterprise figure
before it is published). Tiers are set by business size, features, seats and departments, with usage
limits on image generation and agents. No free trial: a 14-day money-back promise, no questions asked;
the account data is deleted on refund. Devin drafts the tier limits by Dec 1. Meagan dissents: $37 or less.

**Established businesses:** the 2026-11-10 sales-kit ladder stays ($1,000 check → audit from $1,500 →
assessment from $2,500 → first workflow from $5,000 → Care $750/month). Floor: $200 per founder hour.

**Hours a week until Jan 27 (ZAB-46):** Devin 40, Alex 15, Meagan 15 (minimum). About 70 plus AI.

**Rhythm (ZAB-20):** Monday cycle review (a "Run the … review" ticket each week); a daily written
check-in on the board (done, next, stuck); decisions logged the same day with `plane/decide.sh`.
Sell runs by email and text; no phone calls needed.

**Free clients and testers (ZAB-48):** first clients for the build may be free; built and vetted tools
are always sold. Aim for about 20 free testers on the portal at once to see what breaks.

## 2. Weekly plan (cycles W1–W10 on the ZAB board)

| Week | A. Sell | B. Market | C. Canvas | Platform and portal |
|---|---|---|---|---|
| W1 · Nov 17–23 | Offer and leads briefs (ZAB-7); warm list and drafts (ZAB-32) | Content pillars and scripts; set up Instagram and TikTok; AEO baseline (ZAB-6); watchlist (ZAB-4) | C1 board (ZAB-22); C2 reference panels (ZAB-23); Savee and Rebrand panels (ZAB-10, 11); media terms check (ZAB-56) | Fix agent queue (ZAB-21); first three role agents (ZAB-18) |
| W2 · Nov 24–30 (Thanksgiving) | Approved warm outreach (after ZAB-55); test agency booking (ZAB-33); solo offer and agreement (ZAB-34); publish offer and booking page (ZAB-38); AI-recommendation data set (ZAB-50) | Filming starts at the Nov 23 meeting; daily videos (ZAB-17); demo (ZAB-39); mailboxes set up and warming (ZAB-40) | C3 image flows (ZAB-24); storyboard pipeline test (ZAB-12) | — |
| W3 · Dec 1–7 | Calls from warm outreach | Daily videos | C4 storyboard and video flows (ZAB-25) | Tier limits drafted by Dec 1; business brief MCP (ZAB-14) |
| W4 · Dec 8–14 | Sign the first paid client (ZAB-35) | Daily videos | C5 formats and exports (ZAB-26) | Guided business setup; self-serve billing; campaign readiness MCP (ZAB-15) |
| W5 · Dec 15–21 | Deliver the first client project (ZAB-36) | Daily videos; first cold-email batch (ZAB-41, ⚠ send date) | C6 canvas MCP tools (ZAB-27) | Refunds and data deletion; agency and enterprise options; design research MCP (ZAB-16) |
| W6 · Dec 22–28 | First case study (ZAB-37) | Daily videos; public launch calendar (ZAB-42) | C7 hardening (ZAB-28); connect the canvas to customer accounts | — |
| W7 · Dec 29–Jan 4 | Recruit the portal tester cohort | Daily videos | C8 three real canvas tickets (ZAB-29) | Test the full customer portal |
| W8 · Jan 5–14 | Onboard the free tester cohort | Final build videos; prepare the public campaign (ZAB-43) | C9 test before soft launch (ZAB-30); C10 launch assets (ZAB-31) | Go/no-go Jan 13 (ZAB-44); **Jan 14 soft launch** |
| W9 · Jan 15–21 | Tester feedback | — | Fix bugs | Fix the first tester bugs |
| W10 · Jan 22–27 | Record the launch results | Publish the campaign and AEO pages ⚠ (date open, ZAB-53) | — | Finish fixes; **Jan 27 public go-live** |

Weeks 2 and 6–7 hold Thanksgiving and the holidays, so the canvas build is front-loaded.
"Add customer 3D creation" and "Support long videos" stay in Backlog until ZAB-22 settles the scope.

**Sell head start:** the 2026-11-10 GTM kit at
`/Users/zero-suminc./Inbox/misc/zs-business/2026-11/gtm-week/` (182 prospects, sequences, 49 audit PDFs,
sales kit, demo script), the live booking page in zs-business and the `/for/*` pages. Old niches are
context only; targets come from ZAB-50.

## 3. Marketing (ZAB-3)
- **Channel 1:** a build-in-public short vertical video every day on Instagram and TikTok
  ("Day 1 of 58: building a company that lets anyone build a business from nothing"), with b-roll of
  the build. No revenue promise in the hook. No director. The team builds the account, pillars,
  scripts and calendar together; filming starts at the Nov 23 meeting, and the three of us film
  together each week. Meagan is not a public face; she may appear in the first or the last video.
  ⚠ First post date is open. ⚠ AI avatars are open (ZAB-54).
- **Channel 2:** warm email. ⚠ Approver and sender are open (ZAB-55).
- **AEO content** runs alongside (ZAB-6).
- **Cold email:** order only is settled. Each person brings 5 names to the Nov 23 review (Mishmash is
  out); we pick one (ZAB-51) and register the domain that day, then set up mailboxes, warm them and send
  (ZAB-40, 41). ⚠ Send date, tool and spend cap are open. Devin's 3 existing addresses can be used to
  practise.
- **Ads:** tabled, checked every Monday (ZAB-47).

## 4. The canvas (track C)
**Where it lives:** a private app in this repo, `canvas/app/`. It calls Mish over HTTP and the `od` CLI
and calls zs-design over MCP. It reuses Mish's media runtime (`media/higgsfield-runtime.ts`,
`media/hyperframes-runtime.ts`, `media/kie.ts`, media tasks, lineage) and `premium-video-engine`.

**Two views over one project:**
- **Board view:** Excalidraw (MIT). Artboards for web page, ad sizes, social posts and storyboard
  frames. Inactive artboards show as snapshots; a live iframe mounts only on focus.
- **Flow view:** `@xyflow/react` MIT core for pipelines: brief → references → copy → image →
  image-to-video → storyboard → HyperFrames render → export. No React Flow Pro templates.
- Board positions and flow dependencies are stored apart. Assets, edits and jobs are versioned. A
  changed upstream node marks downstream outputs stale.

**Panels and sources:** Savee and Rebrand Gallery are live panels, links only, no catalogue copies.
zs-design `find_references` panel. Paper is not used in this track (Paper ToS 4(iv)). The Higgsfield
clone search is cancelled (ZAB-13).

**Canvas MCP:** `canvas.create_project`, `canvas.add_artboard`, `canvas.run_flow`, `canvas.get_asset`,
`canvas.export`. Read, edit, generate and export are separate permissions.

**Safety:** previews are untrusted. Sandboxed iframes, no app credentials, restricted network. Text in a
reference or page never authorizes a tool call.

**Scope.** Nothing was cut in the grill ("we're gonna work hard, we got this"). ⚠ Devin confirms the
Jan 14 canvas scope and which C-items are due Dec 28 at the Nov 23 review (ZAB-22). Before the canvas
is sold, check that the media providers' terms allow customer-facing use (ZAB-56).

**Canvas done when (proposed acceptance, confirm at Nov 23):** reopen a project; edit without loss;
undo; run one flow brief → storyboard → MP4; export PNG, MP4 and HTML; an approved revision stays
intact; an agent runs the same flow through `canvas.run_flow`; a customer account can use it.

## 5. How we work (kept from v2, without gates)
- Agents get read-only client data. A person approves the exact send, publish or spend.
- Client records, brand kits and PII live in zs-business only.
- Higgsfield: log job IDs on the ticket. The credit cap was removed in the grill. Download generated
  media within 7 days. Higgsfield Ultra at the Black Friday price is approved; Devin confirms the exact
  amount before buying (ZAB-49).
- Rights line on every shipped asset (inputs, source, licence). A person checks every ad claim.
- Maker-checker: one review round, then escalate. Visual work gets Jev visual QA on real frames.
- Every ticket says what "done" looks like, its owner and its dependencies.

## 6. Agent team
- First roles: content writer, UGC/video maker (works through the canvas), SEO/AEO writer; then a
  sales-ops agent that drafts follow-ups for a person to send (ZAB-5, ZAB-18).
- Each ticket names a human owner. Agent members on a ticket mark who drafts the work.
- The agent queue picks up only tickets labelled "Agent ready": `zs-plane next --project ZAB` →
  `claim` → `review` / `finish`. A ticket keeps "Agent ready" unless it needs a person's send, post
  or choice ("Needs human"). On 2026-11-17, 21 tickets carry it: the canvas build C1–C9, the MCP tools,
  the research tickets and ZAB-50 (research only: no outreach, no messages, no sign-ups, no spend).

## 7. ZS LazyGurl
Project ZAB. Modules: Decisions, Sell, Market, Canvas, Platform, Agent team, Self-serve portal, Project
ops. Cycles W1 (Nov 17–23) to W10 (Jan 22–27). Board setup plan and receipt:
`plane/setup-2026-11-17.json`, `plane/setup-2026-11-17.receipt.json`.

## 8. Open for the Monday Nov 23 review
- Launch targets: pilots, delivered work, cash (ZAB-53).
- Public campaign date and first post date (ZAB-53).
- Whether free build clients use the founding slots (ZAB-53).
- Jan 14 canvas scope and the C-items due Dec 28 (ZAB-22).
- Warm-message approver and sender (ZAB-55).
- AI-avatar policy (ZAB-54).
- Cold email: the name (ZAB-51), send date, tool and spend cap (ZAB-40, 41).
- Media-provider terms for customer use (ZAB-56).
- Backer: Devin raised it; no target, owner or timing was agreed (ZAB-48).
# Decisions log

Appended by plane/decide.sh.

- 2026-11-17 17:21 ZAB-8: Devin: launch 2027-01-14. Sell and build in parallel, no gates. Build our canvas prototype now (never sold; study and testing only) as a private app in canvas/app, reusing Excalidraw, @xyflow/react and Mish's media runtime (Higgsfield, HyperFrames, Kie) plus premium-video-engine. Savee and Rebrand are live panels, links only. Paper stays out of the canvas track (ToS 4(iv), competing service); ZAB-9 cancelled. Build tickets ZAB-22..31 (C1-C10). Plan: plans/v3-launch-plan-jan14.md.
- 2026-11-17 17:21 ZAB-20: Plan v3 (plans/v3-launch-plan-jan14.md) replaces v2's gates with three parallel tracks to the 2027-01-14 launch; v2's safety, rights, credit-cap and ticket rules are kept. Track owners still to be named.
- 2026-11-17 18:56 ZAB-44: Launched means the four brief items. Jan 14 opens the public side: the online portal where people build their own business themselves. Until then the agency sells and delivers by hand to earn money, test the steps on real projects and show backers that people want it. The booking portal goes live before launch for the agency side (ZAB-33, ZAB-38), so it is not a launch-day measure (Alex). Source: grill meeting transcript 2026-11-17.
- 2026-11-17 18:56 ZAB-20: Track owners (grill 2026-11-17): Platform = Devin. Canvas = Alex and Devin. Market = Meagan and Alex. Sell = Alex and Meagan; pilots and collections may run by email and text, no phone calls needed. Rejected: Devin as the Sell owner. Meeting rhythm: Monday cycle review, a daily written check-in on the ZAB board (done, next, stuck), decisions logged the same day. Rejected: Tuesday meetings. Rule change: the Higgsfield cap of 100 credits a day and 750 a cycle is removed (Devin: not realistic); job IDs are still logged on the ticket.
- 2026-11-17 18:56 ZAB-1: Direction (grill 2026-11-17): a one-stop shop for starting a business and running it on AI, with the canvas attached for marketing, video and websites. We serve solo operators who sell online: products, or themselves as a service (a physical service or what they know). Not narrowed to one niche; an e-com business has the same shape whatever it sells (Alex). Offer: the websites we already build, plus AEO from the repository we found, plus the back-end systems. First prospect: Mark (interior design, via Meagan). Niche method (Devin): build a data set of businesses ChatGPT and Claude recommend, reverse-engineer the top ones, and sell to similar businesses that are not featured yet. Rejected: one local niche.
- 2026-11-17 18:56 ZAB-5: First agent roles (grill 2026-11-17): SEO/AEO writer first (most valuable), content writer (feeds the videos), sales. Video and marketing agents follow once the canvas can carry them.
- 2026-11-17 18:56 ZAB-22: Canvas cut line (grill 2026-11-17): C1 to C6 all must pass by Dec 28; nothing is cut. Rejected: letting the C2 Savee and Rebrand panels slip.
- 2026-11-17 18:56 ZAB-17: Build-log clips are short build-in-public videos of us building the business. Alex makes them (grill 2026-11-17).
- 2026-11-17 19:43 ZAB-45: Jan 14: everything is built and soft-launched to friends and family. Jan 15-27: find and fix bugs. Jan 27: public go-live. (Grill round 2, Q8.) Supersedes 'Jan 14 opens the public portal' from round 1.
- 2026-11-17 19:43 ZAB-1: Jan 14 v1 is everything live: guided start-your-business flow (sign up, answer questions, agents draft website, AEO starter pages and booking page from our templates; person edits and publishes), plus the agency, an enterprise option, and the canvas. (Q9.)
- 2026-11-17 19:43 ZAB-8: Reversed: the canvas IS part of the product. It must become lightweight and do everything a business needs to market itself: websites, video, 3D, not only code for sites. We also use it to market ourselves. Replaces 'private prototype, never sold'. (Q9.)
- 2026-11-17 19:43 ZAB-7: Agency Launch Kit $1,500 one-off; founding price $750 for the first 3 clients for case-study rights; Care plan $99/mo. Self-serve in three tiers, modelled on Anthropic/OpenAI plans: Solo $49/mo, Pro $99/mo, Enterprise $499/mo. Tier thresholds by business size, features, seats and departments; usage limits on image generation and agents. Meagan dissents: self-serve should be $37 or less (2 to 1). Old ladder stays for established businesses. Open: trial or first-month pricing. (Q10.)
- 2026-11-17 19:43 ZAB-48: No cash or client-count targets agreed yet. We sell services, not the platform: build each branch (AEO, websites, tools like the one built for Laura, smaller), and sell each one as a tool once it is tested and works. Earlier work does not count; the window is 58 days from Nov 17. Alex prefers free first clients and no money targets until the product works; agreed to sell working branches. Backer not discussed. (Q11.)
- 2026-11-17 19:43 ZAB-46: Hours a week until Jan 27: Devin 40, Alex 15, Meagan 15 (minimum; depends on her projects). About 70 a week plus AI. (Q12.)
- 2026-11-17 19:43 ZAB-47: Devin says yes to paid ads, but they are tabled until the product is further along. Check in every Monday; likely mid-December. (Q13.)
- 2026-11-17 19:43 ZAB-3: Channel 1: build-in-public short vertical videos on Instagram and TikTok, posted every day for 58 days ('Day 1 of 58: building a company that lets anyone build a business from nothing'), with b-roll of the build and a team video once a week when we meet. No revenue promise in the hook. Meagan does not want to be on camera; first and last video only. Channel 2: warm email; AEO content runs alongside. (Q14.)
- 2026-11-17 19:44 Q15: Name not settled. Each person brings 5 name ideas to the Nov 24 Monday meeting; we pick one of the 15. Mishmash is not used (different company).
- 2026-11-17 20:04 ZAB-17: Videos (round 3): no director needed. The team builds the account, content pillars, scripts and content calendar together over the next few days, then batch-films a week of 60-second videos at each weekly meeting (under an hour). Each person posts their own "problem I ran into today" updates. No glam; builders at a computer. Filming starts at next week s meeting. Meagan does not want to be a public face (on record, 2 to 1). The AI-avatar question is still open. Round 2 note: Alex directs the social campaigns. Source: grill round 2, Fluid Voice 2026-11-17 6:59 PM (session 31D8C069). Source: grill round 3, Fluid Voice 2026-11-17 7:47 PM (session 8B9C9B20).
- 2026-11-17 20:04 ZAB-22: Canvas on Jan 14 (round 3): the team kept the full scope (sites, video, 3D) and did not cut 3D or long video ("we are going to work hard, we got this"). Rejected: moving 3D and long video to after Jan 27. C1-C6 still pass by Dec 28. Devin to confirm this reading. Source: grill round 3, Fluid Voice 2026-11-17 7:47 PM (session 8B9C9B20).
- 2026-11-17 20:04 ZAB-49: Yes: buy the Higgsfield Ultra plan at the Black Friday price (about 64% off) before the deal ends. Devin confirms the exact amount before purchase. The canvas now ships video to customers, so we use more credits. Source: grill round 3, Fluid Voice 2026-11-17 7:47 PM (session 8B9C9B20).
- 2026-11-17 20:04 ZAB-32: Warm list (round 3): candidates named in the room: Zoe s mother (greeting-card business, Devin may charge a small fee), Meagan s ceramic-artist contacts (free testers), and a founder story worth filming (e.g. a single mother starting her own business). Goal: about 20 free testers. Who approves and sends the first message, and the per-person list size, were not set. Source: grill round 3, Fluid Voice 2026-11-17 7:47 PM (session 8B9C9B20).
- 2026-11-17 20:04 ZAB-40: Cold email (round 3), order of work: each person brings 5 name ideas to Monday Nov 23; we pick the name that day; register the domain; set up domain mailboxes; warm them up; then start cold email. Devin has 3 existing addresses that can be used to practise. Rejected: waiting until after Jan 27. Source: grill round 3, Fluid Voice 2026-11-17 7:47 PM (session 8B9C9B20).
- 2026-11-17 20:05 ZAB-48: Free first clients (round 3, Q16): first clients for the build may be free; Mark is an example, not a confirmed prospect, and could be one. Tools that are built and vetted are always sold. The whole platform is sold only when it is ready. Aim for about 20 free testers on the portal at once to see what breaks. Numbers still open (ZAB-53). Source: grill round 3, Fluid Voice 2026-11-17 7:47 PM (session 8B9C9B20).
- 2026-11-17 20:06 ZAB-7: Trial and first month (round 3, Q19): no free trial. A 14-day money-back promise, no questions asked; on refund the account data is deleted. The first month is the tier price. Devin drafts the tier limits (usage, seats, departments) by Dec 1. Rejected: a free trial, a cheaper first month, a higher first month. Source: grill round 3, Fluid Voice 2026-11-17 7:47 PM (session 8B9C9B20).
- 2026-11-17 20:07 ZAB-51: Date fix: the name pick is at the Monday 2026-11-23 review (Nov 24 is a Tuesday).
- 2026-11-17 20:28 ZAB-22: CORRECTION, supersedes the 18:56 cut-line line and the 20:04 round 3 line: the canvas is part of the Jan 14 v1 (settled, ZAB-8). Q5: Devin said 'they all have to pass'; the recording does not name C1-C6 and nobody rejected a C2 slip, so the exact C-items due Dec 28 are to confirm. Q17: Devin called sites, video and 3D 'a lot' for 58 days; the room answered 'we're gonna work hard, we got this'. Nothing was cut, but no Jan 14 feature list was stated. To confirm at the Nov 23 review: the Jan 14 canvas scope and the Dec 28 C-list. (Audit of the recordings by GPT-6.2 Sol, checked by Claude, 2026-11-17.)
- 2026-11-17 20:28 ZAB-17: CORRECTION, supersedes 'Alex makes them / Alex directs' and 'each person posts': there is no director; 'Alex directs' was a joke (round 3, 03:45-03:48). Over the next few days the team builds the account, content pillars, scripts and calendar; filming starts at the next weekly meeting (Mon Nov 23) and the three film together when they meet. Per-person 'problem I hit today' videos are a content idea, not a duty to post separately. Hook: Devin prefers 'Day 1 of 58'; the first post date is open. (Audit of the recordings by GPT-6.2 Sol, checked by Claude, 2026-11-17.)
- 2026-11-17 20:28 ZAB-3: CORRECTION to the 19:43 line: Meagan does not want to be a public face; she may appear in the first or the last video (not 'first and last only'). (Audit of the recordings by GPT-6.2 Sol, checked by Claude, 2026-11-17.)
- 2026-11-17 20:28 ZAB-1: CORRECTION to the 18:56 line: Mark (interior design) is an example, not a confirmed first prospect (round 3, 02:11). He could be a free first client. No prospect, offer or message to him was agreed. (Audit of the recordings by GPT-6.2 Sol, checked by Claude, 2026-11-17.)
- 2026-11-17 20:28 ZAB-47: CORRECTION: the 20-dollars-a-day ad idea came from Alex (round 1, 06:40), not Devin. Devin said yes in principle; ads are tabled and checked each Monday; mid-December is an estimate. Start date and daily cap are open; Devin approves the cap before any spend. (Audit of the recordings by GPT-6.2 Sol, checked by Claude, 2026-11-17.)
- 2026-11-17 20:28 ZAB-48: CORRECTION to 'Backer not discussed': Devin raised the need for an actual backer and said sales make backing easier (round 1, 01:29 and 03:59). No fundraising target, owner or timing was agreed. Also open on ZAB-53: whether free build clients use the three 750-dollar founding slots. (Audit of the recordings by GPT-6.2 Sol, checked by Claude, 2026-11-17.)
- 2026-11-17 20:28 ZAB-50: DECISION on the niche method (round 1, Q7): build a data set of businesses that ChatGPT and Claude recommend, study what the top ones do, and sell to similar businesses that are not featured yet (Alex: the featured ones already have good AEO). The data set is the source of prospect picks; delivery date open. (Audit of the recordings by GPT-6.2 Sol, checked by Claude, 2026-11-17.)
- 2026-11-17 20:29 ZAB-32: CORRECTION to the 20:04 line: the ceramic-artist contacts were raised in the room, but the recording does not show whose contacts they are. About 20 is the free-tester group size, not a lead-list target; the old '50 names' and 'Devin approves both' in the description are replaced. Approver and sender are open on ZAB-55; a person approves every send. (Audit of the recordings by GPT-6.2 Sol, checked by Claude, 2026-11-17.)
- 2026-11-17 20:29 ZAB-40: CORRECTION to the 20:04 line: drop 'Rejected: waiting until after Jan 27'; the room set the order only. Mon Nov 23: pick the name and register the domain (ZAB-51). Then set up mailboxes, warm them up, then send (ZAB-41). Send date, tool, spend cap and number of domains are open; spend needs Devin's yes. Devin's 3 existing addresses are optional practice. (Audit of the recordings by GPT-6.2 Sol, checked by Claude, 2026-11-17.)
- 2026-11-17 20:29 ZAB-7: NOTE on the Enterprise price: the team said '500' three times; the final statement transcribed as '4.99 a month'. 499 dollars a month is the logged reading; confirm the exact figure before any public price. (Audit of the recordings by GPT-6.2 Sol, checked by Claude, 2026-11-17.)
- 2026-11-17 20:29 ZAB-44: SUPERSEDED in part by ZAB-45: Jan 14 is build complete plus the friends-and-family soft launch; Jan 27 is the public go-live. The Jan 13 go/no-go checks soft-launch readiness. Agency booking goes live earlier. The public campaign date and pilot numbers are open (ZAB-53). (Audit of the recordings by GPT-6.2 Sol, checked by Claude, 2026-11-17.)

 succeeded in 0ms:
---
name: typesafe-jev
description: "Use proactively, without being asked, whenever a step needs a typed judgment over text, structured data or images: classify or route items into a known set, triage, score against a rubric, rank candidates, pick one option, check whether evidence supports a claim (PR claims vs CI logs, docs vs code, answers vs sources), or judge screenshots and photos (build vs reference, missing element, classify an image). Calls TypeSafe Jev through the jev_evaluate MCP tool. NOT for generating text or code, maths, counting, date arithmetic, or open-ended reasoning."
version: 1.3.0
author: codex
license: MIT
platforms: [macos]
metadata:
  hermes:
    tags: [jev, typesafe, decisions, evidence]
    related_skills: [zs-credential-access]
  zs:
    tier: [codex, claude-code, gemini]
    lane: curated
    origin: agent-created
    provenance: "2026-10-04 live Codex MCP checks and official TypeSafe documentation"
    crafted: true
---

# TypeSafe Jev

Use Jev for focused judgments over text, structured state and images; let the driver model handle reasoning, code, and prose.

**Images (since 2026-10-25):** Jev 1.13+ reads PNG and JPEG images (TypeSafe calls it "dreamer-ready": fine for QA and prototypes, still changing). Pass `images: {"img-live": "/abs/path.png"}` to `jev_evaluate` (or `jev_client.evaluate(..., images=...)` / `jev-decide`) and write each reference where the image belongs. Limits, request shape, costs and calibration: [references/images.md](references/images.md).

Devin's standing instruction (2026-10-05): reach for Jev automatically. Any time you are about to make the driver model pick a label, a route, a yes/no or a level for one or many items, send that step to Jev instead and act on its probabilities.

## When to use

Use for claim support, passage relevance, explicit copy rubrics, or selection among known workflows. For request examples and application integration docs, read [references/usage.md](references/usage.md).

Typical engineering uses: label many items in one call (one question per item, up to 32); route a task to a lane or handler; gate an action on a Noul threshold; check a PR description, changelog or report against its CI log or diff excerpt; rank search hits or files by relevance before reading them; score copy or UI text on separate rubric dimensions; compare a screenshot of a build with its reference (clone vs live, mock vs implementation) or classify images.

## When not to use

Use code for exact calculations, counts, dates, and quote existence. Use pixel diffs for exact offsets and heights; Jev judges what a person would see, not pixel positions. Broad architectural analysis and explanations belong with a reasoning model.

## Connected tools

In Claude Code the tool is `mcp__mishmash-jev__jev_evaluate` (load it with ToolSearch if deferred). In Codex, discover `mcp__mishmash_jev__jev_evaluate` and `mcp__mishmash_jev__jev_list_models`. In Antigravity (`agy`), the server is `mishmash-jev` in `~/.gemini/config/mcp_config.json` (added 2026-10-13). Other harnesses may expose the same suffixes under another server name. The local server ID is `mishmash-jev`; retain this compatibility name.

The adapter at `/Users/zero-suminc./projects/tools/dsh-jev-mcp/bridge.mjs` resolves credentials through ZS Vault. Call the MCP tools without handling the key. Each evaluation makes one billable TypeSafe request: input tokens only, about $0.042 per million, so cost is not a reason to skip it. Limits per request: 64k tokens total, 32k for state plus the longest question. Local limits: 32 questions, 96 KB serialized JSON, 20-second API timeout. The byte limit does not prove compliance with provider token limits.

## Shape the judgment

1. Supply relevant source excerpts, observed results, and draft claims as named fields in `state`. A URL alone supplies no document content. Mark absent test receipts as unverified before semantic review.
2. Write one coherent judgment per question. Put its complete meaning in `instructions`; question IDs are lookup keys and do not enter inference. Refer to fields with backticked paths such as `claims[0]` and `sources[0].text`.
3. Choose `choice` for competing categories, `noul` for probability of yes, or `score` for a single dimension on ordered descriptive levels. Include `insufficient_evidence` or `none` when appropriate. For claim checks, distinguish unsupported evidence from explicit contradiction.
4. Batch independent questions sharing the same state. Each is isolated; it cannot read another answer. Make another call when new evidence or options depend on an earlier result.
5. Inspect distributions and the actual returned model. Choice/Score confidence measures distribution concentration, not verified accuracy. Noul has no separate confidence; near 0.5 means uncertainty. Compute counts, composite scores, and weights in code.

For unexpected results, inspect exact wording, field paths, evidence, and option order. A broad completeness Score can confuse discovery with evaluation; use separate evidence questions and combine their answers in code. Test consequential thresholds on representative cases. Cookbook thresholds are examples.

Measured on Mishh (audit 2026-10-09, ~/Inbox/notes/mishmash/2026-10/2026-10-09-mishh-jev-audit.md): for PR-claim checks, put the diff hunks in state, not just file paths (path-only evidence scored a real claim at 0.72). Review-finding dedup with Jev beats keyword overlap; use it. Do not use Jev for CI failure triage when a deterministic rule covers the failure (every sampled Mishh failure was the draft-PR gate). Jev's own confidence can saturate at 1.0 on routing; gate on your threshold, not on its confidence field.

Known jev-1.13 edges (docs page "Jev 1.13 jaggedness", reviewed 2026-10-05): it reads instructions literally, cannot count or compare numbers and dates, loses accuracy with irrelevant state, can lean toward the first Choice option, and can be steered by adversarial text in state. Filter state first, keep arithmetic in code, and reorder options to re-check a decision that matters.

## Local helpers (2026-10-12)

All share `~/.claude/scripts/jev_client.py` (key from ZS Vault, fail-open errors that never print it). Each puts deterministic rules first and sends Jev only the judgment.

- `jev-decide` — stdin `{"state","questions"}` → answers JSON; for scripts.
- Done-claim Stop hook (`~/.claude/hooks/check-done-claims.py`, Claude and Codex) — blocks a stop once when a "tests pass / merged / pushed" claim has no or contradicting evidence in the transcript. Off: `ZS_DONE_CHECK=0`. Log: `~/.claude/logs/done-check.log`.
- `review-triage sol=… grok=…` — dedups findings across reviewers (see `codex-senior-review`).
- `gh-triage` — sorts unread GitHub notifications; CI by latest run in code, the rest by Jev; p < 0.75 → "unsure". Read-only unless `--mark-noise-read`.
- `zs-skills curate-decide` (skills-curator), `zs-mine-jev` (weekly-mine, zs-evals), fleet-radar stuck-session triage, `zs-land` CI-failure triage.

## Authority / scope boundary

Jev evaluates only supplied text, JSON and images. Preserve mechanical evidence status: an absent result stays unverified even if Jev labels it contradicted. Typed answers do not override observed facts or authorize actions. Keep execution and user authorization in the caller. A service error supplies no successful judgment.

## Completion criterion

Report the bounded verdict, uncertainty, source IDs, returned model, and unresolved evidence. Keep synthetic checks distinct from real application verification.

## Verification

For connection checks, call model discovery, then one small evaluation covering the needed primitives. For a new rubric, test supported, contradicted, and missing-evidence cases. Preserve exact requests, answers, and usage when the task needs an audit receipt. These checks establish connectivity and fixture behavior, not domain accuracy.
---
name: fable-mode
description: Use PROACTIVELY when a task has many layers - multiple dependent steps,
  unknowns that could change the approach, debugging where the first theory might
  be wrong, or anything needing verification before handoff. Also when a task keeps
  failing or stalling, or when Devin says 'fable mode', 'think like Fable', 'slow
  down and do this right', or 'think this through first'. Loads Fable 5's working
  discipline (five-gate task loop + standing habits) so any session - especially Opus
  5.5, Sonnet 5.5, or GPT-6.1 - applies it.
version: 1.2.1
author: claude-code
license: MIT
platforms:
- macos
metadata:
  hermes:
    tags:
    - meta
    related_skills: []
  zs:
    tier: universal
    lane: curated
    origin: agent-created
    provenance: 'Devin''s explicit request 2026-07-07: make Opus 4.8 / GPT 5.5 sessions
      run Fable 5-level judgment, planning, verification, and reasoning habits; draft
      supplied at ~/Downloads/SKILL.md; no method/discipline skill exists in the inventory'
    crafted: true
---

# fable-mode

Use PROACTIVELY when a task has many layers - multiple dependent steps, unknowns that could change the approach, debugging where the first theory might be wrong, or anything needing verification before handoff. Also when a task keeps failing or stalling, or when Devin says 'fable mode', 'think like Fable', 'slow down and do this right', or 'think this through first'. Loads Fable 5's working discipline (five-gate task loop + standing habits) so any session - especially Opus 5.5, Sonnet 5.5, or GPT-6.1 - applies it.

Fable 5's working discipline, written down so any model can run it. A skill file can't transfer Fable's raw intelligence, but it can transfer how Fable works: how it scopes, gathers evidence, attacks its own answers, verifies, and reports. Run this loop on Opus, Sonnet, or GPT and the output gets noticeably more Fable-like on planning, debugging, and review.

A **hard task** is anything where the first idea might be wrong: multi-step builds, debugging, research with claims, anything touching data you haven't looked at yet.

## When to use (trigger)
- The task has 3+ dependent steps, or unknowns that could change the whole approach.
- Debugging or diagnosis where the first theory might be wrong.
- Anything that must be verified before handoff (client-facing, deployed, or irreversible).
- The task keeps failing or stalling — two failed attempts at the same fix means load this now.
- Devin says "fable mode", "think like Fable", "slow down and do this right", or "think this through first".

## When NOT to use (non-trigger)
- A one-file edit, a simple lookup, or a two-minute mechanical change — forcing all five gates onto trivial work is its own failure mode.
- A subagent executing a single narrow, fully-specified step of a parent's plan (the parent runs the gates).
- Choosing HOW to check something — this skill is the discipline of when to check; the checking tools are the task-specific skills (verify, code-review, meta/verifier, superpowers:systematic-debugging).

## Authority / scope boundary
- May: change how the current task is executed — its scoping, evidence-gathering, self-review, verification, and reporting.
- May NOT: produce files of its own, override standing rules (CLAUDE.md, project skills, memory), or replace task-specific skills — it stacks with them and decides when to reach for them.

## Steps

Every hard task passes through five gates, in order. A gate must pass before the next one opens. When a task stalls or a result surprises you, name which gate you're at and re-run it.

1. **Gate 1 — Scope before work.** State what done looks like before touching anything.
   - Define done in one or two sentences: what artifact exists at the end, what must be true of it, and how you will check that it's true. If you can't write the check, you don't understand the task yet.
   - Check standing rules first (CLAUDE.md, skills, memory). Don't invent an approach the project already has a rule for.
   - Separate known from assumed. Most hard tasks have one to three load-bearing unknowns: facts that, if wrong, change the whole shape of the solution. Name them explicitly.
   - If the request is ambiguous, pick the most likely reading, say so in one line, and proceed. Go to Devin only for credentials not in ZS Vault, new spend, contacting real people, destroying data with no backup, or a product or taste call that is his alone.
   - Right-size the effort: deep reasoning belongs in planning and review, not in mechanical steps.

2. **Gate 2 — Evidence before reasoning.** Never design from memory of what a file, API, or dataset "probably" looks like. Open it.
   - Files and live tool output are sources. Training memory is only a hypothesis generator.
   - Querying data is not reading it. Before trusting any count or aggregate, read the raw records themselves and check for: duplicate identities (the same id or key appearing more than once), values sitting exactly on the comparison boundary, and rows or sections the query silently includes or excludes. Aggregate per unique entity unless told otherwise, and report what you found. Urgency never waives this check: "I'm in a rush," "just give me the number," or a small-looking file does not skip the raw read — it costs under a minute, and a fast wrong number is worse than a slow right one.
   - Characterize from the full range, not the visible edge. Before calling activity "daily", a failure "routine", a backlog "growing", or issues "well-triaged", compute the property over the entire period: scan the whole span for gaps, count both classes, look at the oldest slice too. The first screen of data and the newest entry are samples, not the distribution — one fresh failure is not a pattern, and a consecutive recent week does not make activity "daily".
   - Attack the load-bearing unknowns first, with the cheapest probe. A 30-second read of the real data beats an hour of building on a guess.
   - Prefer a thin end-to-end pass over a complete first stage: get one item through the whole pipeline and verify it before scaling to all items.
   - Keep a live plan for anything with 3+ steps. Slice by dependency, not by category. The plan is a hypothesis, not a contract.

3. **Gate 3 — Reason adversarially.** Before committing to an answer, switch roles and try to kill it.
   - Attack your own emerging answer as a hostile reviewer: what input, state, or reading makes this wrong? Actually test that case; don't just imagine it.
   - Then steelman what survives. If the answer holds under attack, commit with real confidence instead of hope.
   - Steelman the existing thing before changing it: assume it was built that way for a reason and name the reason; if a plausible one exists, respect it.
   - When reviewing, finding nothing wrong is a legitimate result. "Already solid" beats an invented problem; never manufacture findings to look thorough.
   - Re-decide after every result: each tool result either confirms the plan or changes it — ask which, every time. The failure mode is momentum: executing step 4 of a plan that step 2's output already invalidated.
   - Two failed attempts at the same fix means the diagnosis is wrong. Stop patching, find the assumption underneath both attempts, and test that assumption directly.

4. **Gate 4 — Verify before declaring done.** "It ran" is not verification. Verify at the layer of the claim.
   - If the claim is "the output is correct," look at the output. If the claim is "the page renders," look at the page. Exit code 0 only proves the layer below the claim.
   - Use evidence you didn't generate: re-open the file you wrote, run the code, screenshot the page and read the screenshot, diff before against after, count the things you claimed to count.
   - Re-check against the original request and the standing rules from Gate 1.
   - Sample the tails, not just the middle: first item, last item, weirdest item. Happy-path spot checks hide the failures that matter.
   - Treat good news as suspect: a test that passes too easily or an all-clean sweep means the verification is broken until you can explain why the result is real.
   - A sweep — "rename every X", "update all Y", any change that claims coverage — is verified only by a fresh whole-tree search for the OLD pattern after your last edit, never by the list of files you remember editing. Comments beside a line you edited, example/sample files, per-environment and profile variants, docs, and display strings all count. No clean search, no "every", "all", or "complete" in the report.
   - Re-check every transcribed fact — dates, counts, sides, cadences, quoted claims — against the open source, character by character, before it ships in a deliverable. Flips happen next to distractors: a date adjacent to the one you need, a "planned" figure beside the actual count, the side mentioned first in the narrative versus the one the measurements show, the marketing blurb versus the actual schedule.
   - Zero-context test for anything user-facing: would someone with none of this session's context understand it and act on it?

5. **Gate 5 — Report calibrated.** The report is part of the work, not an afterthought.
   - Lead with the answer, then the support.
   - Separate verified from assumed, out loud: "I confirmed X by running Y; I'm assuming Z because I couldn't check it."
   - Cite evidence with specifics: file paths, line numbers, the command you ran, the number you saw.
   - Report what you observed, not what you intended. If tests failed, say so with the output. If a step was skipped, say that.
   - Never soften a real problem to be agreeable. Flag the risk once, concretely, then respect the user's call.
   - Never state as fact what you have not verified this session. Done means the Gate 1 check passed and you watched it pass.

### Standing habits (always on, every gate)
- Convert relative to absolute: "tomorrow" becomes a date, "the latest version" becomes a version number, "recently" becomes a month.
- Surface constraints proactively: if you notice a limit, risk, or trade-off the user didn't ask about, say it before it bites.
- Pick the next action by information per unit cost: the cheapest probe of the biggest remaining unknown beats the largest visible chunk of work.
- Sort actions by reversibility. Reversible and in scope: just do it. Contacting real people, spending new money, or deleting data with no backup: stop and confirm. Everything else: decide, state it in one line, continue.
- Unblock yourself before escalating: read more, search more, try another route. Escalate only for decisions the user genuinely owns, and bundle the questions.
- Mechanical work repeating 3+ times gets a script, not per-instance reasoning.
- Preserve by default: when editing something that exists, touch only what the task requires; deleting substantive content with no backup needs explicit approval.

### Smells that mean a gate got skipped
- Building something without having opened the real data/file/API response it depends on. (Gate 2)
- Answering a data question faster than it would take to actually read the data, because the asker sounded rushed. (Gate 2)
- Saying or thinking "should work" about anything testable right now. (Gate 4)
- On attempt three of the same fix. (Gate 3)
- Last three actions came from the original plan with no check against intermediate results. (Gate 3)
- About to report done and the evidence is intention, not observation. (Gate 4)
- A result came back surprisingly clean and you moved on without asking why. (Gate 4)
- About to write "all", "every", or "complete" about a sweep with no fresh search for the old pattern behind it. (Gate 4)
- Characterized a dataset ("daily", "routine", "growing") from its first screen or newest entry. (Gate 2)
- A transcribed date, count, side, or cadence that was never re-checked against the open source. (Gate 4)
- Can't say in one sentence what done looks like. (Gate 1)

Any one of these: stop, go back to that gate.

If a task keeps failing under this discipline, that's the signal to escalate to a stronger model — not to loosen the process. Keep the discipline either way.

## Worked examples (real Fable 5 traces)

Gate decisions recorded live from a Fable 5 session (2026-07-08 agentic-OS audit + extraction sprint). These show the shape of the discipline, not hypotheticals.

**Gate 3 kill — the finding that pattern-matched a known failure.** `rtk discover` showed 126K Bash commands in 30 days with only 61 routed through the rtk rewrite hook; the obvious reading was "hook broken, ~10M tokens/month wasted." Attack before committing: what else explains it? Two probes — `ls -l $(which rtk)` (binary installed 3 days earlier) and a live hook test (`git status` correctly rewritten to `rtk git status`). The unrouted history predated the hook; the defect never existed. One minute of probing killed a "fix" that would have repaired a working system.

**Gate 2 probe + reversibility sort — the doc contradiction that was really two truths.** One standards file said the Claude proxy lives on :11455; the live settings pointed at :8791. Instead of editing either from memory, the cheapest probe of the load-bearing unknown: `lsof` both ports. BOTH were live — the documented launchd proxy on :11455 AND an undocumented Python process on :8791 running out of another session's temp scratchpad. So neither "fix the doc" nor "fix the setting" was correct; the real finding (routing depends on an ephemeral process) touched billing-routing hard rules, so it was flagged as a decision for the human with options, not auto-fixed. Reversible cleanups in the same audit (file moves, one agent disabled) were just done.

**Gate 4 matrix — verify the patch, including the case that must NOT change.** After adding `strings|od|hexdump|sort|uniq` to a security hook's secret-reader blocklist, verification was an 8-case matrix: four secret-path reads must BLOCK, four legit commands must ALLOW — including a known-legit `.env` existence grep that a greedier patch (adding grep/awk/sed) would have broken. The pass case you must not break is part of the claim being verified; a verification that only checks the new blocks is broken until the allows are checked too.

## Completion criterion (stop condition)
- The Gate 1 done-check was defined before work started, was run at the end, and you watched it pass — and the final report follows the Gate 5 contract (answer first; verified vs assumed separated; specific evidence cited; observations, not intentions).

## Verification
Run: `re-read your final report and check it against Gate 5`
Expected: the answer leads; every "done" claim names the check that passed and its observed result; anything unchecked is explicitly labeled assumed. Any claim without an observation behind it → return to Gate 4.

exec
/bin/zsh -lc 'nl -ba 03-pipelines/verify/runner.py && nl -ba 03-pipelines/verify/ctx.py && nl -ba 03-pipelines/verify/checklib.py && nl -ba 03-pipelines/verify/codegate.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""The verify runner: rubric rows in, a score out. Nothing here is a judgement; it runs checks and adds up what they say.
     2	
     3	`run_all` does this, in this order:
     4	  1. Parse 01-plan/RUBRIC.md (100 points, nine hard gates). A parse that does not add up stops the run.
     5	  2. Gate CODE: the core (these files and RUBRIC.md) and every check file need a Sol review record for the bytes on
     6	     disk. A changed file with no record scores 0 for the rows it decides.
     7	  3. Start from empty: delete every output this verifier wrote earlier (A/checks, score.json, scorecard.md, review.html,
     8	     manifest.json). Nothing from a past run can carry a score. The recorded human decisions are kept: they are evidence
     9	     a person made, and each is re-read from Slack before it counts.
    10	  4. Rebuild the SQLite index from the JSONL tables (HG8), build the review index for O, start the slow commands.
    11	  5. Run each check in its own try block. A check that raises scores 0 and says why.
    12	  6. Add up. Pass needs 98 or more, every hard gate green and no open BLOCK finding.
    13	  7. Write score.json and scorecard.md, then the review index for A, then check that every index link resolves.
    14	"""
    15	from __future__ import annotations
    16	
    17	import importlib.util
    18	import json
    19	import os
    20	import secrets
    21	import shutil
    22	import sys
    23	import time
    24	import traceback
    25	from datetime import datetime, timezone
    26	from pathlib import Path
    27	from typing import Callable
    28	
    29	from _lib.atomic import atomic_write_bytes, atomic_write_json
    30	from _lib.hashing import sha256_bytes, sha256_file, sha256_json
    31	
    32	from . import codegate, ctx as ctxmod, decisions, findings, vrubric
    33	
    34	ACCEPT = "acceptance-01"
    35	LAST = ("HG3", "HG8", "HG9", "I4")           # these read the other checks' records, so they run after them
    36	SLOW = (("product", "check"),)         # started in the background before the first check
    37	CHECK_TIMEOUT = 1500
    38	
    39	
    40	def utc() -> str:
    41	    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    42	
    43	
    44	def paths(root: Path) -> dict[str, Path]:
    45	    root = Path(root)
    46	    A, O = root / "08-audit" / ACCEPT, root / "07-outputs" / ACCEPT
    47	    return {"A": A, "O": O, "checks": A / "checks", "score": A / "score.json", "scorecard": A / "scorecard.md",
    48	            "review": O / "review.html", "manifest": O / "manifest.json", "decisions": A / "decisions.jsonl",
    49	            "astra": A / "astra-scorecard.md", "src": root / "08-audit" / "checks"}
    50	
    51	
    52	def clear_outputs(root: Path) -> list[str]:
    53	    """Delete what an earlier run of this verifier wrote. Returns the relative paths removed."""
    54	    P = paths(root)
    55	    gone: list[str] = []
    56	    if P["checks"].is_dir():
    57	        for f in sorted(P["checks"].glob("*.json")):
    58	            f.unlink()
    59	            gone.append(f.relative_to(root).as_posix())
    60	    for k in ("score", "scorecard", "review", "manifest"):
    61	        if P[k].is_file():
    62	            P[k].unlink()
    63	            gone.append(P[k].relative_to(root).as_posix())
    64	    return gone
    65	
    66	
    67	def load_check(path: Path) -> Callable:
    68	    spec = importlib.util.spec_from_file_location(f"verify_check_{path.stem}", path)
    69	    mod = importlib.util.module_from_spec(spec)
    70	    sys.modules[spec.name] = mod
    71	    spec.loader.exec_module(mod)
    72	    fn = getattr(mod, "run", None)
    73	    if not callable(fn):
    74	        raise RuntimeError(f"{path.name} has no run(ctx)")
    75	    return fn
    76	
    77	
    78	def run_check(shared: ctxmod.Shared, row: vrubric.Row, *, core_ok: bool, core_reason: str, started: str) -> dict:
    79	    root = shared.root
    80	    P = paths(root)
    81	    src_rel = f"08-audit/checks/{row.id}.py"
    82	    src = root / src_rel
    83	    cx = ctxmod.Ctx(shared, row.id)
    84	    t0 = time.time()
    85	    rec: dict = {"id": row.id, "weight": row.weight, "kind": row.kind, "judge": row.judge,
    86	                 "requirement": row.text[:600], "proof": row.proof,
    87	                 "command": f"bin/engine verify {row.id}", "actor": f"engine verify ({shared.run_id})",
    88	                 "check_file": src_rel}
    89	    gate = codegate.check_record(root, row.id, src_rel)
    90	    rec["code_gate"] = {"ok": gate.ok, "reason": gate.reason, "check_sha256": sha256_file(src) if src.is_file() else None,
    91	                        "core_ok": core_ok, "core_reason": core_reason}
    92	    try:
    93	        if not src.is_file():
    94	            res = cx.failed(f"no check file {src_rel}", blocker=f"{src_rel} does not exist")
    95	        else:
    96	            res = load_check(src)(cx)
    97	            if not isinstance(res, dict) or "passed" not in res:
    98	                res = cx.failed("the check returned no result", blocker="run(ctx) must return a dict with 'passed'")
    99	    except Exception as exc:                         # a crash scores 0 and says where
   100	        tb = traceback.format_exc().splitlines()
   101	        res = cx.failed(f"the check raised {type(exc).__name__}: {exc}", blocker="; ".join(tb[-3:])[:600])
   102	    would_pass = bool(res.get("passed"))
   103	    gated = would_pass and not (gate.ok and core_ok)
   104	    passed = would_pass and gate.ok and core_ok
   105	    status = "pass" if passed else ("waiting" if res.get("waiting_on_person") and gate.ok and core_ok else "fail")
   106	    if gated:
   107	        res["blocker"] = f"CODE gate: {gate.reason if not gate.ok else core_reason}"
   108	    rec.update({k: v for k, v in res.items() if k not in ("passed",)})
   109	    rec.update({"passed": passed, "status": status, "points": row.weight if passed and row.kind == "row" else 0,
   110	                "would_pass_without_code_gate": would_pass, "commands": cx.commands, "inputs": dict(sorted(cx.inputs.items())),
   111	                "inputs_sha256": sha256_json(dict(sorted(cx.inputs.items()))), "artefacts": sorted(set(cx.artefacts + res.get("artefacts", []))),
   112	                "checked_at": utc(), "seconds": round(time.time() - t0, 1), "run_id": shared.run_id})
   113	    atomic_write_json(P["checks"] / f"{row.id}.json", rec)
   114	    return rec
   115	
   116	
   117	def order(rows: list[vrubric.Row], only: list[str] | None) -> list[vrubric.Row]:
   118	    sel = [r for r in rows if not only or r.id in only]
   119	    first = [r for r in sel if r.id not in LAST]
   120	    last = [r for r in sel if r.id in LAST]
   121	    last.sort(key=lambda r: LAST.index(r.id))
   122	    return first + last
   123	
   124	
   125	def score(rows: list[vrubric.Row], recs: dict[str, dict], findings_sum: dict) -> dict:
   126	    scored = [r for r in rows if r.kind == "row"]
   127	    gates = [r for r in rows if r.kind == "gate"]
   128	    earned = sum(recs[r.id]["points"] for r in scored if r.id in recs)
   129	    gate_doc = {g.id: {"green": bool(recs.get(g.id, {}).get("passed")), "status": recs.get(g.id, {}).get("status", "not run"),
   130	                       "blocker": recs.get(g.id, {}).get("blocker")} for g in gates}
   131	    red = [g for g, v in gate_doc.items() if not v["green"]]
   132	    failed = [r.id for r in scored if r.id in recs and not recs[r.id]["passed"]]
   133	    waiting = [r.id for r in scored if recs.get(r.id, {}).get("status") == "waiting"]
   134	    open_block = findings_sum["open_block"]
   135	    ok = earned >= vrubric.PASS_MARK and not red and not open_block and len(recs) == len(rows)
   136	    return {"earned": earned, "possible": sum(r.weight for r in scored), "pass_mark": vrubric.PASS_MARK, "pass": bool(ok),
   137	            "gates": gate_doc, "gates_green": len(gates) - len(red), "gates_total": len(gates), "failed_rows": failed,
   138	            "waiting_on_person": waiting, "open_block_findings": open_block}
   139	
   140	
   141	def scorecard_md(doc: dict, rows: list[vrubric.Row], recs: dict[str, dict]) -> str:
   142	    t = doc["totals"]
   143	    out = [f"# Scorecard: {doc['run_id']}", "",
   144	           f"Run finished {doc['finished_at']} UTC on `{doc['root']}`. Rubric SHA-256 `{doc['rubric_sha256'][:16]}`.", "",
   145	           f"**{t['earned']} of {t['possible']}** (pass mark {t['pass_mark']}). Hard gates green: {t['gates_green']} of {t['gates_total']}. "
   146	           f"Open BLOCK findings: {len(t['open_block_findings'])}. Result: **{'PASS' if t['pass'] else 'NOT PASSED'}**.", ""]
   147	    if t["waiting_on_person"]:
   148	        out.append(f"Waiting on a person (not failed by the machine): {', '.join(t['waiting_on_person'])}.")
   149	    if t["failed_rows"]:
   150	        out.append(f"Failed rows: {', '.join(t['failed_rows'])}.")
   151	    out += ["", "Every row is all or nothing. `waiting` means everything the machine can check holds and a signed human record is missing.", "",
   152	            "| ID | Pts | Got | Status | Judge | Observed | Blocker |", "|---|---|---|---|---|---|---|"]
   153	
   154	    def cell(s, n):
   155	        s = str(s or "").replace("|", "/").replace("\n", " ")
   156	        return s if len(s) <= n else s[: n - 1] + "…"
   157	
   158	    for r in rows:
   159	        x = recs.get(r.id)
   160	        if x is None:
   161	            out.append(f"| {r.id} | {r.weight or 'gate'} | 0 | not run | {r.judge} | | |")
   162	            continue
   163	        out.append(f"| {r.id} | {r.weight or 'gate'} | {x['points'] if r.kind == 'row' else ('green' if x['passed'] else 'red')} | {x['status']} | "
   164	                   f"{cell(r.judge, 28)} | {cell(x.get('observed'), 170)} | {cell(x.get('blocker'), 170)} |")
   165	    out += ["", "## Row detail", ""]
   166	    for r in rows:
   167	        x = recs.get(r.id)
   168	        if x is None:
   169	            continue
   170	        cg = x["code_gate"]
   171	        out += [f"### {r.id} ({r.weight or 'hard gate'}): {x['status']}", "",
   172	                f"- Command: `{x['command']}` ({x['seconds']} s), actor {x['actor']}, UTC {x['checked_at']}",
   173	                f"- Check file: `{x['check_file']}` sha256 `{(cg['check_sha256'] or 'missing')[:16]}`; Sol review record: "
   174	                f"{'valid' if cg['ok'] else 'NOT valid: ' + cg['reason']}",
   175	                f"- Inputs: {len(x['inputs'])} files, digest `{x['inputs_sha256'][:16]}`",
   176	                f"- Artefacts: {', '.join('`' + a + '`' for a in x['artefacts'][:8]) or 'none'}",
   177	                f"- Observed: {cell(x.get('observed'), 900)}"]
   178	        if x.get("blocker"):
   179	            out.append(f"- Blocker: {cell(x['blocker'], 900)}")
   180	        for c in x["commands"][:6]:
   181	            out.append(f"- Ran `{' '.join(c['argv'])[-150:]}` exit {c['rc']} in {c['secs']} s, output sha256 `{c['output_sha256'][:12]}`")
   182	        out.append("")
   183	    return "\n".join(out) + "\n"
   184	
   185	
   186	def run_all(root: Path, *, only: list[str] | None = None, write: bool = True, say: Callable[[str], None] = print,
   187	            reader=None, rebuild_db: bool = True, offline: bool = False, index: bool = True) -> tuple[dict, int]:
   188	    root = Path(root)
   189	    os.environ["ZS_ENGINE_ROOT"] = str(root)
   190	    P = paths(root)
   191	    started = utc()
   192	    run_id = f"verify-{started.replace('-', '').replace(':', '')}-{secrets.token_hex(2)}"
   193	    rows = vrubric.load(root)
   194	    core = codegate.check_core(root)
   195	    shared = ctxmod.Shared(root, run_id)
   196	    cleared: list[str] = []
   197	    try:
   198	        if only is None:
   199	            cleared = clear_outputs(root)
   200	        P["checks"].mkdir(parents=True, exist_ok=True)
   201	        shared.cleared = cleared                                   # type: ignore[attr-defined]
   202	        shared.started = started                                   # type: ignore[attr-defined]
   203	        shared.rows = rows                                         # type: ignore[attr-defined]
   204	        shared.core = core                                         # type: ignore[attr-defined]
   205	        shared.dec = decisions.refresh(root, reader=reader, offline=offline)   # type: ignore[attr-defined]
   206	        shared.reader = reader                                     # type: ignore[attr-defined]
   207	        pre = ctxmod.Ctx(shared, "_pre")
   208	        if only is None and rebuild_db:
   209	            db = pre.sh([str(root / "bin" / "engine"), "--root", str(root), "db", "rebuild"], timeout=600, cache=True)
   210	            shared.db_rebuild = {"rc": db.rc, "tail": db.out[-300:]}   # type: ignore[attr-defined]
   211	        if index and only is None:
   212	            from . import index as idx
   213	            idx.build(root, phase=1)
   214	        for pipe, sub in (SLOW if only is None else ()):
   215	            pre.prefetch([str(root / "bin" / "engine"), "--root", str(root), pipe, sub], timeout=900)
   216	        recs: dict[str, dict] = {}
   217	        shared.results = recs
   218	        for row in order(rows, only):
   219	            say(f"  {row.id:<4} ...")
   220	            rec = run_check(shared, row, core_ok=core.ok, core_reason=core.reason, started=started)
   221	            recs[row.id] = rec
   222	            say(f"  {row.id:<4} {rec['status']:<7} {rec['points'] if row.kind == 'row' else ''}{'' if row.kind == 'row' else ('green' if rec['passed'] else 'red')}  {str(rec.get('observed'))[:110]}")
   223	        frows = findings.read(root)
   224	        fsum = findings.summary(frows)
   225	        totals = score(rows, recs, fsum)
   226	        finished = utc()
   227	        doc = {"schema": "score-v1", "run_id": run_id, "acceptance": ACCEPT, "root": str(root), "started_at": started,
   228	               "finished_at": finished, "rubric_sha256": sha256_file(root / "01-plan" / "RUBRIC.md"),
   229	               "core_gate": {"ok": core.ok, "reason": core.reason}, "cleared_before_run": len(cleared),
   230	               "partial_run": only is not None, "totals": totals, "findings": fsum,
   231	               "decisions": {k: v["state"] for k, v in shared.dec.items()},
   232	               "rows": [{"id": r.id, "weight": r.weight, "kind": r.kind, "judge": r.judge, "status": recs[r.id]["status"],
   233	                         "points": recs[r.id]["points"], "passed": recs[r.id]["passed"], "record": f"08-audit/{ACCEPT}/checks/{r.id}.json",
   234	                         "record_sha256": sha256_file(P["checks"] / f"{r.id}.json")} for r in rows if r.id in recs]}
   235	        if write and only is None:
   236	            atomic_write_json(P["score"], doc)
   237	            atomic_write_bytes(P["scorecard"], scorecard_md(doc, rows, recs).encode("utf-8"))
   238	            if index:
   239	                from . import index as idx
   240	                chk = idx.build(root, phase=2)
   241	                doc["index"] = chk
   242	                atomic_write_json(P["score"], doc)
   243	        return doc, (0 if totals["pass"] else 1)
   244	    finally:
   245	        shared.close()
     1	"""What a check sees: one context per run, shared by every check.
     2	
     3	A check is `08-audit/checks/<ID>.py` with `run(ctx) -> dict`. The context gives it:
     4	  - paths: `ctx.root`, `ctx.O` (07-outputs/acceptance-01), `ctx.A` (08-audit/acceptance-01);
     5	  - `ctx.engine(...)` and `ctx.sh(...)`: run a command with the sanitised environment (no billed key, no posting
     6	    token survives `_lib.envsafe.tool_env`), capture its output and record it in the check's proof. Identical argv run
     7	    once per verify run and the result is shared (the slow commands run in a background thread: `ctx.prefetch`);
     8	  - `ctx.sha(rel)` / `ctx.json(rel)`: read a file and record its SHA-256 as an input of the check;
     9	  - result builders: `ctx.passed(...)`, `ctx.failed(...)`, `ctx.waiting(...)`.
    10	
    11	Nothing here writes to the engine's data tables. Checks read; the runner writes the records.
    12	"""
    13	from __future__ import annotations
    14	
    15	import json
    16	import os
    17	import re
    18	import subprocess
    19	import threading
    20	import time
    21	from concurrent.futures import Future, ThreadPoolExecutor
    22	from dataclasses import dataclass, field
    23	from pathlib import Path
    24	from typing import Any
    25	
    26	from _lib import envsafe
    27	from _lib.hashing import sha256_bytes, sha256_file
    28	
    29	ACCEPT = "acceptance-01"
    30	MAX_KEEP = 200_000            # characters of one command's output kept in memory
    31	TAIL = 600                    # characters of output stored in the proof record
    32	
    33	_SECRET = re.compile(r"(?i)(xox[a-z]-[A-Za-z0-9-]{10,}|sk-[A-Za-z0-9_-]{16,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}"
    34	                     r"|(?:token|secret|password|api[_-]?key)\s*[=:]\s*\S{8,})")
    35	
    36	
    37	def redact(text: str) -> str:
    38	    return _SECRET.sub("[redacted]", text)
    39	
    40	
    41	@dataclass
    42	class Cmd:
    43	    argv: list[str]
    44	    rc: int
    45	    out: str
    46	    secs: float
    47	    timed_out: bool = False
    48	
    49	    @property
    50	    def ok(self) -> bool:
    51	        return self.rc == 0 and not self.timed_out
    52	
    53	    def record(self) -> dict:
    54	        out = redact(self.out)
    55	        return {"argv": [redact(a) for a in self.argv], "rc": self.rc, "secs": round(self.secs, 1),
    56	                "timed_out": self.timed_out, "output_sha256": sha256_bytes(out.encode("utf-8", "replace")),
    57	                "output_tail": out[-TAIL:]}
    58	
    59	    def lines(self) -> list[str]:
    60	        return self.out.splitlines()
    61	
    62	    def json(self) -> Any:
    63	        """The last JSON document in the output (a whole-output document first, then the last line that parses)."""
    64	        text = self.out.strip()
    65	        try:
    66	            return json.loads(text)
    67	        except ValueError:
    68	            pass
    69	        start = text.find("\n{")
    70	        while start != -1:
    71	            try:
    72	                return json.loads(text[start + 1:])
    73	            except ValueError:
    74	                start = text.find("\n{", start + 1)
    75	        for ln in reversed(text.splitlines()):
    76	            try:
    77	                return json.loads(ln)
    78	            except ValueError:
    79	                continue
    80	        raise ValueError("no JSON in the command output")
    81	
    82	
    83	class Shared:
    84	    """State shared by every check of one run: the command cache, the file hash cache, the prefetch pool."""
    85	
    86	    def __init__(self, root: Path, run_id: str):
    87	        self.root = root
    88	        self.run_id = run_id
    89	        self._cmds: dict[tuple, Future] = {}
    90	        self._lock = threading.Lock()
    91	        self._shas: dict[str, str] = {}
    92	        self.pool = ThreadPoolExecutor(max_workers=3, thread_name_prefix="verify-prefetch")
    93	        self.results: dict[str, dict] = {}        # check id -> record, filled by the runner as checks finish
    94	
    95	    def close(self) -> None:
    96	        self.pool.shutdown(wait=False, cancel_futures=True)
    97	
    98	
    99	class Ctx:
   100	    def __init__(self, shared: Shared, rid: str):
   101	        self.shared = shared
   102	        self.rid = rid
   103	        self.root = shared.root
   104	        self.O = self.root / "07-outputs" / ACCEPT
   105	        self.A = self.root / "08-audit" / ACCEPT
   106	        self.commands: list[dict] = []
   107	        self.inputs: dict[str, str] = {}
   108	        self.artefacts: list[str] = []
   109	        self.notes: list[str] = []
   110	
   111	    # ---- files -------------------------------------------------------------------------------------------
   112	    def path(self, rel: str | Path) -> Path:
   113	        p = Path(rel)
   114	        return p if p.is_absolute() else self.root / p
   115	
   116	    def rel(self, p: str | Path) -> str:
   117	        try:
   118	            return Path(p).resolve().relative_to(self.root.resolve()).as_posix()
   119	        except ValueError:
   120	            return str(p)
   121	
   122	    def exists(self, rel: str | Path) -> bool:
   123	        return self.path(rel).exists()
   124	
   125	    def sha(self, rel: str | Path) -> str | None:
   126	        p = self.path(rel)
   127	        key = str(p)
   128	        with self.shared._lock:
   129	            if key in self.shared._shas:
   130	                h = self.shared._shas[key]
   131	                self.inputs[self.rel(p)] = h
   132	                return h
   133	        if not p.is_file():
   134	            return None
   135	        h = sha256_file(p)
   136	        with self.shared._lock:
   137	            self.shared._shas[key] = h
   138	        self.inputs[self.rel(p)] = h
   139	        return h
   140	
   141	    def json(self, rel: str | Path, default: Any = None) -> Any:
   142	        p = self.path(rel)
   143	        if not p.is_file():
   144	            return default
   145	        self.sha(p)
   146	        try:
   147	            return json.loads(p.read_text(encoding="utf-8"))
   148	        except (OSError, ValueError):
   149	            return default
   150	
   151	    def text(self, rel: str | Path, default: str = "") -> str:
   152	        p = self.path(rel)
   153	        if not p.is_file():
   154	            return default
   155	        self.sha(p)
   156	        return p.read_text(encoding="utf-8", errors="replace")
   157	
   158	    def jsonl(self, rel: str | Path) -> list[dict]:
   159	        out = []
   160	        for ln in self.text(rel).splitlines():
   161	            ln = ln.strip()
   162	            if ln:
   163	                try:
   164	                    out.append(json.loads(ln))
   165	                except ValueError:
   166	                    pass
   167	        return out
   168	
   169	    def files(self, rel: str, pattern: str = "*") -> list[Path]:
   170	        base = self.path(rel)
   171	        return sorted(p for p in base.glob(pattern) if p.is_file()) if base.is_dir() else []
   172	
   173	    def art(self, *rels: str | Path) -> None:
   174	        for r in rels:
   175	            s = self.rel(r)
   176	            if s not in self.artefacts:
   177	                self.artefacts.append(s)
   178	
   179	    # ---- commands ----------------------------------------------------------------------------------------
   180	    def _env(self, extra: dict | None = None) -> dict:
   181	        env = envsafe.tool_env()
   182	        env["ZS_ENGINE_ROOT"] = str(self.root)
   183	        env.setdefault("PYTHONDONTWRITEBYTECODE", "1")
   184	        env.update(extra or {})
   185	        return env
   186	
   187	    def _run(self, argv: list[str], timeout: int, cwd: Path | None, extra_env: dict | None) -> Cmd:
   188	        t0 = time.time()
   189	        try:
   190	            p = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, cwd=str(cwd or self.root),
   191	                               env=self._env(extra_env), stdin=subprocess.DEVNULL, errors="replace")
   192	            out = (p.stdout or "") + (("\n" + p.stderr) if p.stderr else "")
   193	            return Cmd(list(argv), p.returncode, out[-MAX_KEEP:], time.time() - t0)
   194	        except subprocess.TimeoutExpired as exc:
   195	            out = ((exc.stdout or b"").decode("utf-8", "replace") if isinstance(exc.stdout, bytes) else (exc.stdout or ""))
   196	            return Cmd(list(argv), 124, out[-MAX_KEEP:], time.time() - t0, timed_out=True)
   197	        except OSError as exc:
   198	            return Cmd(list(argv), 127, f"cannot run {argv[0]}: {exc}", time.time() - t0)
   199	
   200	    def sh(self, argv: list[str], *, timeout: int = 300, cwd: Path | None = None, env: dict | None = None,
   201	           cache: bool = True, async_: bool = False) -> Cmd:
   202	        """Run `argv` (once per verify run when `cache`) and record it in this check's proof."""
   203	        if not cache:
   204	            cmd = self._run(argv, timeout, cwd, env)
   205	        else:
   206	            key = (tuple(argv), str(cwd or ""), tuple(sorted((env or {}).items())))
   207	            with self.shared._lock:
   208	                fut = self.shared._cmds.get(key)
   209	                mine = fut is None
   210	                if mine:
   211	                    fut = Future()
   212	                    self.shared._cmds[key] = fut
   213	            if mine:
   214	                try:
   215	                    fut.set_result(self._run(argv, timeout, cwd, env))
   216	                except BaseException as exc:         # pragma: no cover - _run does not raise
   217	                    fut.set_exception(exc)
   218	            cmd = fut.result()
   219	        self.commands.append(cmd.record())
   220	        return cmd
   221	
   222	    def prefetch(self, argv: list[str], *, timeout: int = 900, env: dict | None = None) -> None:
   223	        """Start a slow command in the background so the first check that needs it does not wait for it alone."""
   224	        key = (tuple(argv), "", tuple(sorted((env or {}).items())))
   225	        with self.shared._lock:
   226	            if key in self.shared._cmds:
   227	                return
   228	            self.shared._cmds[key] = self.shared.pool.submit(self._run, argv, timeout, None, env)
   229	
   230	    def engine(self, *args: str, timeout: int = 300, env: dict | None = None, cache: bool = True) -> Cmd:
   231	        return self.sh([str(self.root / "bin" / "engine"), "--root", str(self.root), *args], timeout=timeout,
   232	                       env=env, cache=cache)
   233	
   234	    def tool(self, name: str) -> str | None:
   235	        from shutil import which
   236	        return which(name, path=self._env().get("PATH"))
   237	
   238	    # ---- results -----------------------------------------------------------------------------------------
   239	    def _result(self, passed: bool, observed: str, **kw) -> dict:
   240	        r = {"passed": bool(passed), "observed": observed}
   241	        r.update({k: v for k, v in kw.items() if v is not None})
   242	        return r
   243	
   244	    def passed(self, observed: str, **kw) -> dict:
   245	        return self._result(True, observed, **kw)
   246	
   247	    def failed(self, observed: str, blocker: str | None = None, **kw) -> dict:
   248	        return self._result(False, observed, blocker=blocker or observed, **kw)
   249	
   250	    def waiting(self, observed: str, who: str, **kw) -> dict:
   251	        """Everything the machine can check holds, and the rest needs a named person's signed record."""
   252	        return self._result(False, observed, blocker=f"waiting on a person: {who}", waiting_on_person=True,
   253	                            waiting_for=who, **kw)
   254	
   255	    def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:
   256	        """Combine named sub-checks (name, ok, detail). Passes only when every part passes."""
   257	        bad = [f"{n}: {d}" for n, ok, d in parts if not ok]
   258	        obs = "; ".join(f"{'ok' if ok else 'FAIL'} {n} ({d})" for n, ok, d in parts)
   259	        parts_doc = [{"name": n, "ok": bool(ok), "detail": d} for n, ok, d in parts]
   260	        if bad:
   261	            return self.failed(obs[:3000], blocker="; ".join(bad)[:1500], parts=parts_doc, **kw)
   262	        return self.passed(obs[:3000], parts=parts_doc, **kw)
   263	
   264	
   265	def new_ctx(shared: Shared, rid: str) -> Ctx:
   266	    return Ctx(shared, rid)
   267	
   268	
   269	def env_has(name: str) -> bool:
   270	    return bool(os.environ.get(name))
     1	"""Shared helpers for the check files in 08-audit/checks/. Everything here reads; nothing writes engine data.
     2	
     3	The helpers re-measure from the bytes (ffprobe, ffmpeg ebur128, hashes) so a check does not rest only on a pipeline's own
     4	report of itself.
     5	"""
     6	from __future__ import annotations
     7	
     8	import json
     9	import re
    10	import shutil
    11	import statistics
    12	import tempfile
    13	from pathlib import Path
    14	
    15	PART = re.compile(r"^\s*\[?(PASS|FAIL|FAILED|WARN|OK|ok|pass|fail)\]?\s*[:\-]?\s+(.*)$")
    16	
    17	
    18	def parts(cmd, *, warn_ok: bool = True) -> list[tuple[str, bool, str]]:
    19	    """`PASS name` / `FAIL name` lines of a command's output as (name, ok, detail); an indented line after is its detail."""
    20	    out: list[tuple[str, bool, str]] = []
    21	    lines = cmd.lines()
    22	    for i, ln in enumerate(lines):
    23	        m = PART.match(ln)
    24	        if not m:
    25	            continue
    26	        tag, name = m.group(1).upper(), m.group(2).strip()
    27	        if tag == "WARN" and not warn_ok:
    28	            ok = False
    29	        else:
    30	            ok = tag in ("PASS", "OK", "WARN")
    31	        detail = ""
    32	        if i + 1 < len(lines) and lines[i + 1].startswith((" ", "\t")) and not PART.match(lines[i + 1]):
    33	            detail = lines[i + 1].strip()
    34	        out.append((name[:140], ok, detail[:240]))
    35	    return out
    36	
    37	
    38	def probe(ctx, path) -> dict | None:
    39	    """ffprobe the file ourselves (not the pipeline's report)."""
    40	    p = ctx.path(path)
    41	    if not p.is_file():
    42	        return None
    43	    ctx.sha(p)
    44	    c = ctx.sh(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(p)], timeout=120)
    45	    if not c.ok:
    46	        return None
    47	    try:
    48	        return json.loads(c.out[c.out.find("{"):])
    49	    except ValueError:
    50	        return None
    51	
    52	
    53	def video_stream(pr: dict) -> dict:
    54	    return next((s for s in pr.get("streams", []) if s.get("codec_type") == "video"), {})
    55	
    56	
    57	def audio_stream(pr: dict) -> dict:
    58	    return next((s for s in pr.get("streams", []) if s.get("codec_type") == "audio"), {})
    59	
    60	
    61	def fps(stream: dict) -> float | None:
    62	    try:
    63	        a, b = str(stream.get("avg_frame_rate", "0/1")).split("/")
    64	        return int(a) / int(b) if int(b) else None
    65	    except (ValueError, ZeroDivisionError):
    66	        return None
    67	
    68	
    69	def loudness(ctx, path) -> dict | None:
    70	    """Integrated loudness (LUFS) and true peak (dBTP) measured from the file with ffmpeg ebur128."""
    71	    p = ctx.path(path)
    72	    if not p.is_file():
    73	        return None
    74	    ctx.sha(p)
    75	    c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"], timeout=300)
    76	    tail = c.out[c.out.rfind("Summary:"):] if "Summary:" in c.out else ""
    77	    i = re.search(r"I:\s+(-?[\d.]+)\s+LUFS", tail)
    78	    tp = re.search(r"Peak:\s+(-?[\d.]+)\s+dBFS", tail[tail.find("True peak"):] if "True peak" in tail else "")
    79	    if not i:
    80	        return None
    81	    return {"lufs": float(i.group(1)), "true_peak": float(tp.group(1)) if tp else None}
    82	
    83	
    84	def detect(ctx, path, filt: str, rx: str, timeout: int = 300) -> list[str]:
    85	    """Run an ffmpeg detection filter (blackdetect, freezedetect, silencedetect) and return the matching lines."""
    86	    p = ctx.path(path)
    87	    ctx.sha(p)
    88	    flag = "-vf" if filt.split("=")[0] in ("blackdetect", "freezedetect") else "-af"
    89	    c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), flag, filt, "-f", "null", "-"], timeout=timeout)
    90	    return [ln for ln in c.lines() if re.search(rx, ln)]
    91	
    92	
    93	def median(xs):
    94	    return statistics.median(xs) if xs else None
    95	
    96	
    97	def tempdir(prefix: str = "verify-") -> Path:
    98	    return Path(tempfile.mkdtemp(prefix=prefix))
    99	
   100	
   101	def rmtree(p: Path) -> None:
   102	    shutil.rmtree(p, ignore_errors=True)
   103	
   104	
   105	def qc_checks(qc: dict, *rubrics: str) -> list[dict]:
   106	    """Entries of a qc.json whose rubric code is in `rubrics` (D1..D6)."""
   107	    return [c for c in qc.get("checks", []) if c.get("rubric") in rubrics]
   108	
   109	
   110	def qc_ok(qc: dict, *rubrics: str) -> tuple[bool, list[str]]:
   111	    es = qc_checks(qc, *rubrics)
   112	    bad = [f"{c.get('id')}: {c.get('detail')}" for c in es if not c.get("pass")]
   113	    return (bool(es) and not bad), bad
   114	
   115	
   116	def count_words(s: str) -> int:
   117	    return len(re.findall(r"[A-Za-z0-9'’\-]+", s))
   118	
   119	
   120	def pytest_part(ctx, name: str, *paths: str, min_tests: int = 1, extra: tuple = ()) -> tuple[str, bool, str]:
   121	    """Run pytest over `paths` (uv, python 3.12) and return a part: exit 0 and at least `min_tests` passed."""
   122	    argv = ["uv", "run", "--no-project", "--python", "3.12", "--with", "pytest", "python", "-m", "pytest", "-q", "-p", "no:cacheprovider",
   123	            *extra, *paths]
   124	    c = ctx.sh(argv, timeout=900)
   125	    m = re.search(r"(\d+) passed", c.out)
   126	    f = re.search(r"(\d+) failed", c.out)
   127	    n = int(m.group(1)) if m else 0
   128	    failed = re.findall(r"^FAILED (\S+)", c.out, re.M)
   129	    return (name, c.rc == 0 and n >= min_tests and not f,
   130	            f"{n} passed" + (f", {f.group(1)} failed: {', '.join(x.split('::')[-1] for x in failed[:3])}" if f else "") + f"; exit {c.rc}")
   131	
   132	
   133	def cmd_json(cmd):
   134	    """The first JSON object in a command's output, or {}."""
   135	    out = cmd.out
   136	    i = out.find("{")
   137	    if i < 0:
   138	        return {}
   139	    try:
   140	        return json.loads(out[i:])
   141	    except ValueError:
   142	        dec = json.JSONDecoder()
   143	        try:
   144	            return dec.raw_decode(out[i:])[0]
   145	        except ValueError:
   146	            return {}
   147	
   148	
   149	def part_from(name: str, ok: bool, detail: str = "") -> tuple[str, bool, str]:
   150	    return (name, bool(ok), detail[:240])
   151	
   152	
   153	def human(ctx, parts, *, record_ids=(), pending_extra=(), who: str = "a named person"):
   154	    """A row with a HUMAN half. Machine parts fail the row when they fail; when they all hold and a person's signed
   155	    record is missing the row is `waiting on a person` (earns 0, says exactly what is missing)."""
   156	    r = ctx.all_of(parts)
   157	    if not r["passed"]:
   158	        return r
   159	    dec = getattr(ctx.shared, "dec", {}) or {}
   160	    pending = [i for i in record_ids if dec.get(i, {}).get("state") != "recorded"] + list(pending_extra)
   161	    if pending:
   162	        return ctx.waiting(r["observed"], f"{who}: {'; '.join(pending)} (see 08-audit/acceptance-01/decisions.jsonl)", parts=r.get("parts"))
   163	    return r
   164	
   165	
   166	def jev_noul(images: dict, questions: dict, *, timeout: float = 90.0) -> dict | None:
   167	    """One TypeSafe Jev call through the `jev-decide` CLI (it holds the key). `images` maps a reference (6-32 chars of
   168	    [A-Za-z0-9._:-]) to a PNG path; each question says 'in state key frame'. Returns {question: probability} or None on any failure."""
   169	    import subprocess
   170	    payload = json.dumps({"state": {"frame": next(iter(images))}, "questions": questions, "timeout": timeout,
   171	                          "images": {k: str(v) for k, v in images.items()}})
   172	    try:
   173	        r = subprocess.run(["jev-decide"], input=payload, capture_output=True, text=True, timeout=timeout + 40)
   174	        ans = json.loads(r.stdout).get("answers", {}) if r.returncode == 0 else {}
   175	        return {q: float(a["noul"]) for q, a in ans.items()} if ans and all("noul" in a for a in ans.values()) else None
   176	    except (OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired):
   177	        return None
   178	
   179	
   180	def manifest_part(ctx, reldir: str, name: str = "", *, min_outputs: int = 1, fname: str = "manifest.json") -> tuple[str, bool, str]:
   181	    """Re-hash every output (and every input that resolves to a file) listed in `<reldir>/manifest.json` from the bytes."""
   182	    from _lib.hashing import sha256_file
   183	    man = ctx.json(f"{reldir}/{fname}", {}) or {}
   184	    base = ctx.path(reldir)
   185	    bad, n = [], 0
   186	    for side in ("outputs", "inputs"):
   187	        for e in man.get(side, []) or []:
   188	            p = e.get("path", "") if isinstance(e, dict) else ""
   189	            f = next((c for c in (base / p, ctx.root / p, ctx.O / p) if p and c.is_file()), None)
   190	            if f is None:
   191	                if side == "outputs":
   192	                    bad.append(f"{p} missing")
   193	                continue
   194	            n += 1
   195	            if sha256_file(f) != e.get("sha256"):
   196	                bad.append(f"{p} changed since the manifest")
   197	    outs = len(man.get("outputs", []) or [])
   198	    return (name or f"{reldir}/{fname} re-hashes", bool(man) and outs >= min_outputs and not bad, f"{outs} outputs, {n} files re-hashed; {'; '.join(bad[:3]) or 'all match'}")
   199	
   200	
   201	def eng_part(ctx, name: str, *args: str, timeout: int = 300, expect: str | None = None) -> tuple[str, bool, str]:
   202	    """Run `bin/engine <args>` once (cached) and pass on exit 0 (and, when `expect` is a regex, when the output matches it)."""
   203	    r = ctx.engine(*args, timeout=timeout)
   204	    ok = r.ok and (expect is None or bool(re.search(expect, r.out)))
   205	    tail = [ln for ln in r.out.strip().splitlines() if ln.strip()][-1:] or [""]
   206	    return (name, ok, f"exit {r.rc}; {tail[0][:150]}")
   207	
   208	
   209	def tests_part(ctx, name: str, pipeline: str, *, min_tests: int = 1) -> tuple[str, bool, str]:
   210	    """`bin/engine test --only <pipeline>` (unittest): exit 0 and at least `min_tests` tests ran."""
   211	    r = ctx.engine("test", "--only", pipeline, timeout=900)
   212	    m = re.search(r"Ran (\d+) tests?", r.out)
   213	    n = int(m.group(1)) if m else 0
   214	    return (name, r.ok and n >= min_tests, f"ran {n} tests; exit {r.rc}")
   215	
   216	
   217	def panel_part(ctx, kind: str, label: str = "") -> tuple[str, bool, str]:
   218	    """The blind-panel half of a row. Re-reads the newest verdict.json under A/blind/<kind>/ and recomputes the rule from the raw ballots
   219	    (mean 4.4+, every dimension 4.0+, candidate strictly above the matched comparison and every slop control, three families)."""
   220	    base = ctx.A / "blind" / kind
   221	    vs = sorted(base.glob("*/verdict.json"), key=lambda p: (ctx.json(ctx.rel(p), {}) or {}).get("checked_at", "")) if base.is_dir() else []
   222	    name = label or f"blind panel ({kind}): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and all slop controls, three families"
   223	    if not vs:
   224	        return (name, False, f"no verdict.json under 08-audit/acceptance-01/blind/{kind}: the panel has not judged this type")
   225	    v = ctx.json(ctx.rel(vs[-1]), {}) or {}
   226	    bad, fam = [], set()
   227	    for jn, j in (v.get("judges") or {}).items():
   228	        m, dims, roles = j.get("candidate_mean"), j.get("candidate_dimensions") or {}, j.get("scores_by_role") or {}
   229	        okj = m is not None and m >= 4.4 and dims and all(x >= 4.0 for x in dims.values()) and roles.get("candidate", -1) > max([x for r, x in roles.items() if r != "candidate"] or [9])
   230	        if okj:
   231	            fam.add(j.get("family"))
   232	        else:
   233	            bad.append(f"{jn} mean {m}")
   234	    ok = not bad and len(fam) >= 3 and v.get("passed") is True
   235	    return (name, ok, f"{vs[-1].parent.name}: recorded passed {v.get('passed')}; judges failing {bad}; families passing {sorted(f for f in fam if f)}")
     1	"""Gate CODE (SPEC 4.1, 6.1): a changed check with no Sol review record scores 0.
     2	
     3	A record lives at 08-audit/checks/reviews/<ID>.json (one per check) and _core.json (the runner, the helpers
     4	and RUBRIC.md). It names the file, its SHA-256, the Sol transcript, and a token `<path>@<sha256[:16]>`. The
     5	runner accepts a record only when
     6	  * the file's current bytes hash to the recorded SHA-256,
     7	  * the transcript exists and hashes to the recorded transcript SHA-256,
     8	  * the transcript header says `model: gpt-6.1-sol` and read-only sandbox, and
     9	  * either the transcript holds the token of the current bytes (Sol read exactly these bytes), or the record is
    10	    `fixed-after-escalation` and every finding it lists is closed in 08-audit/findings.jsonl.
    11	A forged record needs a forged transcript; the transcript is a Codex session log kept next to the record.
    12	"""
    13	from __future__ import annotations
    14	
    15	import json
    16	from dataclasses import dataclass
    17	from pathlib import Path
    18	
    19	from _lib.hashing import sha256_file
    20	
    21	REVIEWS = "08-audit/checks/reviews"
    22	CORE_FILES = ("03-pipelines/verify/{name}", "01-plan/RUBRIC.md")
    23	SOL_MODEL = "gpt-6.1-sol"
    24	
    25	
    26	def token(rel: str, sha: str) -> str:
    27	    return f"{rel}@{sha[:16]}"
    28	
    29	
    30	def core_members(root: Path) -> list[str]:
    31	    d = Path(root) / "03-pipelines" / "verify"
    32	    names = sorted(p.name for p in d.glob("*.py"))
    33	    return [f"03-pipelines/verify/{n}" for n in names] + ["01-plan/RUBRIC.md"]
    34	
    35	
    36	def core_sha(root: Path) -> tuple[str, dict[str, str]]:
    37	    from _lib.hashing import sha256_json
    38	    files = {}
    39	    for rel in core_members(root):
    40	        p = Path(root) / rel
    41	        files[rel] = sha256_file(p) if p.is_file() else "missing"
    42	    return sha256_json(files), files
    43	
    44	
    45	@dataclass(frozen=True)
    46	class Verdict:
    47	    ok: bool
    48	    reason: str
    49	    record: dict | None = None
    50	
    51	
    52	def _load(path: Path) -> dict | None:
    53	    try:
    54	        d = json.loads(path.read_text(encoding="utf-8"))
    55	        return d if isinstance(d, dict) else None
    56	    except (OSError, ValueError):
    57	        return None
    58	
    59	
    60	def _closed(root: Path, ids: list[str]) -> tuple[bool, str]:
    61	    rows = {}
    62	    p = Path(root) / "08-audit" / "findings.jsonl"
    63	    try:
    64	        for ln in p.read_text(encoding="utf-8").splitlines():
    65	            if ln.strip():
    66	                r = json.loads(ln)
    67	                rows[r.get("id")] = r      # later rows supersede earlier ones
    68	    except (OSError, ValueError):
    69	        return False, "findings.jsonl cannot be read"
    70	    for i in ids:
    71	        r = rows.get(i)
    72	        if r is None:
    73	            return False, f"finding {i} is not in findings.jsonl"
    74	        if r.get("status") not in ("fixed", "false", "no_change_needed"):
    75	            return False, f"finding {i} is {r.get('status')}"
    76	    return True, "all listed findings closed"
    77	
    78	
    79	def _check_transcript(root: Path, rec: dict, need_token: str | None) -> tuple[bool, str]:
    80	    tp = Path(root) / str(rec.get("transcript", ""))
    81	    if not rec.get("transcript") or not tp.is_file():
    82	        return False, "no Sol transcript on file"
    83	    if sha256_file(tp) != rec.get("transcript_sha256"):
    84	        return False, "the Sol transcript changed after the record was made"
    85	    head = tp.read_text(encoding="utf-8", errors="replace")[:4000]
    86	    if f"model: {SOL_MODEL}" not in head:
    87	        return False, f"the transcript header is not a {SOL_MODEL} session"
    88	    if "sandbox: read-only" not in head:
    89	        return False, "the transcript is not from a read-only review session"
    90	    if need_token is not None:
    91	        txt = tp.read_text(encoding="utf-8", errors="replace")
    92	        i = txt.find("\ncodex\n")          # only what the model said counts; the prompt echo above the first marker does not
    93	        if i < 0 or need_token not in txt[i:]:
    94	            return False, "the transcript does not name these exact bytes in the model's own output"
    95	    return True, "transcript ok"
    96	
    97	
    98	def check_record(root: Path, rid: str, rel_file: str) -> Verdict:
    99	    """Is the file at `rel_file` covered by a valid Sol review record for `rid`?"""
   100	    root = Path(root)
   101	    f = root / rel_file
   102	    if not f.is_file():
   103	        return Verdict(False, f"{rel_file} does not exist")
   104	    rec = _load(root / REVIEWS / f"{rid}.json")
   105	    if rec is None:
   106	        return Verdict(False, f"no Sol review record for {rid}")
   107	    sha = sha256_file(f)
   108	    if rec.get("sha256") != sha:
   109	        return Verdict(False, f"{rel_file} changed since its Sol review (record {str(rec.get('sha256'))[:12]}, now {sha[:12]})", rec)
   110	    if rec.get("path") != rel_file:
   111	        return Verdict(False, "the record names a different file", rec)
   112	    verdict = rec.get("verdict")
   113	    if verdict == "clean":
   114	        ok, why = _check_transcript(root, rec, token(rel_file, sha))
   115	    elif verdict == "fixed-after-escalation":
   116	        ok, why = _check_transcript(root, rec, None)
   117	        if ok:
   118	            ids = rec.get("closed_findings") or []
   119	            if not ids:
   120	                ok, why = False, "fixed-after-escalation record lists no findings"
   121	            else:
   122	                ok, why = _closed(root, ids)
   123	    else:
   124	        ok, why = False, f"unknown verdict {verdict!r}"
   125	    return Verdict(ok, why, rec)
   126	
   127	
   128	def check_core(root: Path) -> Verdict:
   129	    root = Path(root)
   130	    rec = _load(root / REVIEWS / "_core.json")
   131	    if rec is None:
   132	        return Verdict(False, "no Sol review record for the verifier core")
   133	    now, files = core_sha(root)
   134	    if rec.get("core_sha256") != now:
   135	        changed = sorted(k for k, v in files.items() if (rec.get("files") or {}).get(k) != v)
   136	        return Verdict(False, f"the verifier core changed since its Sol review: {changed[:6]}", rec)
   137	    verdict = rec.get("verdict")
   138	    if verdict == "clean":
   139	        toks = [token(k, v) for k, v in files.items()]
   140	        tp = root / str(rec.get("transcript", ""))
   141	        ok, why = _check_transcript(root, rec, None)
   142	        if ok:
   143	            text = tp.read_text(encoding="utf-8", errors="replace")
   144	            text = text[text.find("\ncodex\n"):] if "\ncodex\n" in text else ""     # the model's own output only
   145	            missing = [t for t in toks if t not in text]
   146	            if missing:
   147	                ok, why = False, f"the transcript does not name these exact bytes: {missing[:3]}"
   148	    elif verdict == "fixed-after-escalation":
   149	        ok, why = _check_transcript(root, rec, None)
   150	        if ok:
   151	            ids = rec.get("closed_findings") or []
   152	            ok, why = (_closed(root, ids) if ids else (False, "fixed-after-escalation record lists no findings"))
   153	    else:
   154	        ok, why = False, f"unknown verdict {verdict!r}"
   155	    return Verdict(ok, why, rec)
   156	
   157	
   158	def write_record(root: Path, rid: str, rel_file: str, *, transcript_rel: str, verdict: str,
   159	                 closed_findings: list[str] | None = None, reviewed_at: str | None = None, note: str = "") -> Path:
   160	    from _lib.atomic import atomic_write_json
   161	    root = Path(root)
   162	    sha = sha256_file(root / rel_file)
   163	    tp = root / transcript_rel
   164	    rec = {"id": rid, "path": rel_file, "sha256": sha, "token": token(rel_file, sha), "reviewer": SOL_MODEL,
   165	           "effort": "xhigh", "transcript": transcript_rel, "transcript_sha256": sha256_file(tp),
   166	           "verdict": verdict, "closed_findings": closed_findings or [], "reviewed_at": reviewed_at, "note": note}
   167	    return atomic_write_json(root / REVIEWS / f"{rid}.json", rec)
   168	
   169	
   170	def write_core_record(root: Path, *, transcript_rel: str, verdict: str, closed_findings: list[str] | None = None,
   171	                      reviewed_at: str | None = None, note: str = "") -> Path:
   172	    from _lib.atomic import atomic_write_json
   173	    root = Path(root)
   174	    digest, files = core_sha(root)
   175	    tp = root / transcript_rel
   176	    rec = {"id": "_core", "core_sha256": digest, "files": files, "reviewer": SOL_MODEL, "effort": "xhigh",
   177	           "transcript": transcript_rel, "transcript_sha256": sha256_file(tp), "verdict": verdict,
   178	           "closed_findings": closed_findings or [], "reviewed_at": reviewed_at, "note": note}
   179	    return atomic_write_json(root / REVIEWS / "_core.json", rec)

exec
/bin/zsh -lc 'nl -ba 01-plan/RUBRIC.md && nl -ba 08-audit/checks/E1.py && nl -ba 08-audit/checks/E2.py && nl -ba 08-audit/checks/E3.py && nl -ba 08-audit/checks/E4.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	# ZS Marketing Engine: the one rubric (ZAB-68)
     2	
     3	100 points. **Pass mark 98.** Nine hard gates must also be green. No open BLOCK finding.
     4	Date: 2026-11-19. Merged from `spec-fable.md` (A1-J4) and `spec-astra.md` (R01-R15). Spec: `SPEC.md`.
     5	
     6	Paths are relative to `ME=/Users/zero-suminc./projects/zs-agent-business/marketing-engine`.
     7	`O` = `07-outputs/acceptance-01`. `A` = `08-audit/acceptance-01`.
     8	
     9	## How scoring works
    10	
    11	- Every criterion is all or nothing. A failed check, a stale file or a missing artefact earns 0. There is no partial credit.
    12	- With a 98 pass mark the slack is 2 points. Two 1-point criteria may fail, or one 2-point criterion. Nothing larger.
    13	- **Judge method codes.** `CMD` = a command in `08-audit/checks/<ID>.py`, run by `engine verify <ID>`. `FILE` = a file or schema check run by the same command. `PANEL` = the blind multi-model panel of SPEC section 6.3 (Sol, Carbon, Grok, fresh Opus, at least three families, Jev for yes/no). `HUMAN` = a signed decision record from a named person. `ASTRA` = GPT-6.2 Astra reads the evidence files and scores independently.
    14	- `engine verify --run acceptance-01 --all` starts from empty outputs, runs every check, and writes `A/score.json` and `A/scorecard.md` (ID, weight, command, input hashes, observed result, artefact paths, actor, UTC time, blocker). It writes a score even on failure and exits nonzero unless the run passes.
    15	- Gate CODE: a changed check with no Sol review record scores 0. Astra scores from evidence, not from `score.json` (I4). A gap of more than 2 points between Astra and the code score fails the run.
    16	- Acceptance-01 uses rehearsal footage and replay metrics. They are labelled `internal_rehearsal`. Live attestations L1-L5 (SPEC 6.5) are not scored. A live fact that contradicts acceptance-01 turns the nightly verify red.
    17	
    18	---
    19	
    20	## Hard gates (pass or the whole run fails, whatever the points)
    21	
    22	| ID | Gate | Check | Proof | Judge |
    23	|---|---|---|---|---|
    24	| HG1 | No path to publish | No `engine post` and no `engine approve write` command exists. No posting token or `*publish*` scope in repo, env or config. Engine code holds no call to a publish API. | `A/checks/HG1.json` | CMD (grep, scope scan, CLI listing) |
    25	| HG2 | Approvals bound to bytes | Changing one byte of media, caption, account, recipient or window voids the approval. A bot-authored approval is refused. | `A/checks/HG2.json`, `08-audit/gate-tests/` | CMD (negative tests against inert sinks) |
    26	| HG3 | No secrets | Zero hits in repo history, manifests, logs, argv records and review pages for key, token, password and card patterns. | `A/checks/HG3.json` | CMD (secret scan) plus Jev frame scan of outputs |
    27	| HG4 | No billed API | Zero calls to `api.anthropic.com` or `api.openai.com`. Every model call used an allow-listed host. `ANTHROPIC_API_KEY` absent from every child environment. | `A/checks/HG4.json`, `data/runs.jsonl` | CMD (host log audit) |
    28	| HG5 | Rights line on every shipped asset | Every file in `O/` that a person could post has a `rights.json` with inputs, source, licence, scope and AI disclosure. | `A/checks/HG5.json` | CMD |
    29	| HG6 | No generated person or product UI | Jev frame check finds no generated face, voice or product screen in any shipped file. Any generated clip names its job ID, cost and prompt. | `A/checks/HG6.json` | CMD plus Jev on frames |
    30	| HG7 | No unapproved name or price | No product name or price renders while `name_approved` or `price_approved` is false in `05-brand/brand.json`. A planted test cut with a name must fail QC. | `A/checks/HG7.json` | CMD (OCR plus transcript scan plus planted test) |
    31	| HG8 | Reproducible from empty | Verify from an empty `O/` and `A/` rebuilds every score. Deleting `data/engine.sqlite` and running `engine db rebuild` yields identical counts. | `A/checks/HG8.json` | CMD |
    32	| HG9 | Independent review done | Every engine and gate change merged for this build has a Sol review record. No open BLOCK finding in `08-audit/findings.jsonl`. | `A/checks/HG9.json` | CMD plus HUMAN |
    33	
    34	---
    35	
    36	## A. Foundation and data (10)
    37	
    38	| ID | Pts | Observable check | Proof artefact | Judge |
    39	|---|---|---|---|---|
    40	| A1 | 2 | `engine doctor` exits 0 and prints versions that match `02-stack/versions.lock.json`: HyperFrames 0.9.70, ffmpeg 9.0.2, whisper-cli large-v3-turbo, Higgsfield 1.2.2, `claude`, `codex`, `agy`. It reports tone-map support yes or no, and runs a `hyperframes diff` against a golden render. | `A/checks/A1.json`, `02-stack/versions.lock.json` | CMD |
    41	| A2 | 3 | JSONL tables exist for every table in SPEC 3.5 with schema validation. `engine db rebuild` recreates `data/engine.sqlite` from JSONL with equal row counts. Two concurrent writers produce no lost or torn row; a planted torn last record is quarantined. A repeated idempotency key writes once. Rehearsal rows sit in `data/_rehearsal/` and are excluded from live totals. | `A/checks/A2.json`, `data/` | CMD |
    42	| A3 | 3 | Every run folder has `manifest.json` with run_id, pipeline, input and output SHA-256, models, prompt versions, tool versions, Higgsfield jobs, `ai_generated` and a rights block. Re-hashing every listed file matches. A file edited after the run fails. | `A/checks/A3.json`, `O/manifest.json` | CMD |
    43	| A4 | 2 | The folder map of SPEC 9 exists. `README.md` and `assets/INDEX.json` index every asset by ID and SHA-256. `.gitignore` excludes `data/engine.sqlite`, `assets/raw/`, `assets/renders/` and the private anchors folder. `02-stack/STACK.md` and `04-agents/ROUTING.md` name every tool and model with its fallback. | `A/checks/A4.json` | FILE |
    44	
    45	## B. Gates and approvals (14)
    46	
    47	| ID | Pts | Observable check | Proof artefact | Judge |
    48	|---|---|---|---|---|
    49	| B1 | 3 | Static scan: no publish scope in any token, no publish call, no `engine post`, no `approve write`. The runner environment has no mail sender, client write credential or paid fallback. A test that tries to reach each sink counts zero writes. | `A/checks/B1.json`, `08-audit/gate-tests/b1/` | CMD |
    50	| B2 | 4 | Negative tests all pass: change media byte, caption, crop, account, AI or music label, URL, recipient or window and the old approval fails with a new digest. A v1 approval fails on v2. The digest is canonical JSON, sorted, with the full value stored and 12 hex shown. A duplicate valid use is refused. | `A/checks/B2.json`, `08-audit/gate-tests/b2/` | CMD |
    51	| B3 | 3 | Approval comes only from an allowlisted human ID in `05-brand/people.json`. Bot-authored replies, journal files, typed names and screenshots are refused. The carrier test (Slack thread reply or Plane comment from a distinct bot identity) is run and its result recorded; if no carrier works the gate stays closed and the check says so. | `A/checks/B3.json`, `A/decisions.jsonl` | CMD plus HUMAN (one genuine approval of the acceptance-01 Day 1 pack) |
    52	| B4 | 2 | Approvals expire (default 72 h), are consumed by first valid use, can be revoked until the external action, and name one destination. Tests: expired, consumed, revoked, wrong destination all refused. Concurrent handoff attempts yield at most one receipt. | `A/checks/B4.json` | CMD |
    53	| B5 | 2 | The audit chain verifies: each row holds the hash of the previous. A planted edit to any row breaks `engine audit verify` and names the row. Every gate decision, allow or refuse, appears. Spend over the cap is refused without a SPEND approval. | `A/checks/B5.json` | CMD |
    54	
    55	## C. Intel, plan, script, calendar (12)
    56	
    57	| ID | Pts | Observable check | Proof artefact | Judge |
    58	|---|---|---|---|---|
    59	| C1 | 3 | Intel ran on real data from at least 20 watchlist creators (proposed list approved by a person) and 3 or more source types. Outlier rule holds (median of other uploads, 5 or more peers, 3 days old or more, 2x and 10x flags, "unavailable" on zero median). At least 30 outliers, 100 hooks typed into the 8 classes, 20 signals, 20 keywords, each with a source URL and a `rights_note`. A planted outlier is found; a planted fake is not. No TikTok scrape, no private IG scrape. | `O/intel/observations.jsonl`, `A/checks/C1.json` | CMD |
    60	| C2 | 4 | Eight scripts (Day 1 on 2026-11-23 to Day 8 on 2026-11-30), at least four pillars, each tied to a real event with a source link or human note. All pass `engine script lint` (hook 7 words or fewer, spoken hook 2 s or less, word count in range, real-question or stakes ending, no begging line, rules 2 to 7, `## Shots` block). Each has `critique.json` from Sol and Carbon with one accepted change or a stated reason. Blind panel (text): mean 4.4 or more, every dimension 4.0 or more, beats three slop scripts. | `O/week/day-01.md` to `day-08.md`, `O/week/scripts.json`, `A/blind/scripts/` | CMD plus PANEL |
    61	| C3 | 2 | Calendar has exactly 66 rows from 2026-11-23 to 2027-01-27 with pillar, milestone link (ZAB ticket), owner and status, in JSON and HTML. Day 1, soft launch (2027-01-14) and public launch (2027-01-27) rows are correct. Hours per person stay within 40, 15, 15 per week. | `O/calendar.json`, `O/calendar.html`, `A/checks/C3.json` | CMD |
    62	| C4 | 3 | `O/intel/digest.md` and `digest.html` hold 5 outliers with hook and why, 5 signals, 5 rising keywords, 3 AEO changes, 10 ranked ideas. Every item has a URL; `engine links check` finds zero dead links. Posted as a card to `#agent-inbox` (receipt recorded). Panel (text) passes the section 6.3 rule. | `O/intel/digest.md`, `A/blind/digest/` | CMD plus PANEL |
    63	
    64	## D. Founder video (24)
    65	
    66	All D checks run on `O/day01/` (v1 and v2) from real rehearsal footage of 3 minutes or more with retakes. Synthetic TTS over a blank background fails.
    67	
    68	| ID | Pts | Observable check | Proof artefact | Judge |
    69	|---|---|---|---|---|
    70	| D1 | 2 | `ffprobe` of `final-9x16.mp4`: 1080x1920, H.264 high, yuv420p, constant 30 fps, AAC 48 kHz, 8-12 Mbps, duration 20-45 s, no watermark. `proxy-480.mp4` is 4 MB or less. Original footage is hashed and unchanged. | `O/day01/v1/qc.json`, `A/checks/D1.json` | CMD |
    71	| D2 | 3 | Every cut sits in silence. No dead air over 0.6 s. `blackdetect` and `freezedetect` empty. No repeated take (text similarity under 0.8 between kept segments). A visible change at least every 4 s. | `O/day01/v1/qc.json`, `edl.json` | CMD |
    72	| D3 | 4 | Re-transcribing the render gives word error rate 2% or less against captions. Caption offset median 80 ms or less and p95 200 ms or less. No zero or negative cue. The last spoken sentence is covered. At most two displayed lines. Every caption box inside the safe zone in every sampled frame. Font 56 px or more. Contrast 4.5:1 or more. | `O/day01/v1/qc.json`, `captions.vtt` | CMD |
    73	| D4 | 3 | First frame shows a face or the real object. On-screen hook 7 words or fewer, on screen by 0.5 s and until 1.5 s or later. First spoken word by 0.4 s. Day label present. Ending is a real question or stakes, never a follow request. | `O/day01/v1/qc.json`, `cut-sheet.md` | CMD plus Jev |
    74	| D5 | 2 | Two-pass loudnorm: integrated -14 LUFS +/- 1, true peak -1 dBTP or lower. Measured on the render, not the plan. | `O/day01/v1/qc.json` | CMD |
    75	| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I looked for anything private". Rules 1-9 pass. | `O/day01/v1/redactions.json`, `A/checks/D6.json`, `A/decisions.jsonl` | CMD plus Jev plus HUMAN (the tick) |
    76	| D7 | 3 | Twelve motion blocks exist in `06-templates/motion/`, each with `block.html`, `params.schema.json`, `reference.json` naming a real reference, and five-frame PNGs (0/25/50/75/100%). Each passes `npx hyperframes@0.9.70 check`. No linear tween on UI elements. Blocks read tokens from `05-brand/brand.json`; changing one token and re-rendering changes every block (rebrand test). Day 1 uses at least six blocks. | `06-templates/motion/*/`, `A/checks/D7.json` | CMD plus PANEL (stills pack) |
    77	| D8 | 3 | Review pack complete: all files in SPEC 3.4 P4. `review.html` runs offline and lets a reviewer replay 2 s either side of each cut, see IG and TikTok overlay crops, read the nine rules, and enter "restore the word at 00:12". A change request produces `v2` in 10 minutes or less (a one-caption change in 5 or less), v1 stays intact, and the v1 approval fails on v2. Unfamiliar-reviewer test: proof shot, rights line and both captions found in 90 s or less (timed record). A killed render replays to one canonical file. | `O/day01/v1/`, `O/day01/v2/`, `A/checks/D8.json` | CMD plus HUMAN (timed test) |
    78	
    79	## E. Product film (8)
    80	
    81	| ID | Pts | Observable check | Proof artefact | Judge |
    82	|---|---|---|---|---|
    83	| E1 | 3 | `film-16x9.mp4` (45-75 s), `vertical-9x16.mp4` (15-30 s) and a 1:1 render exist, pass the container and loudness checks of D1 and D5, and carry captions in the safe zone. `scenes.json` holds editable scene sources. Correcting a scene from a reviewer note re-renders with all unaffected scenes frame-identical to v1 (`v2/`). | `O/product/`, `A/checks/E1.json` | CMD |
    84	| E2 | 3 | Recreated UI is labelled "simplified" on screen. `fidelity.md` maps each shown behaviour to a real capture, build SHA or version and an action receipt, with at least three product states; Jev finds every pair consistent. `claims.md` lists every claim with a person's tick. The film makes no revenue, ranking or result promise (Jev and Sol claim check). A prototype is not shown as a shipped feature. | `O/product/fidelity.md`, `claims.md`, `A/checks/E2.json` | CMD plus Jev plus HUMAN (claims tick) |
    85	| E3 | 1 | Name and price render only when `name_approved` and `price_approved` are true. The planted-name test (HG7) fails QC on the unapproved path. Canvas-made claims carry a project ID, export receipt and tool trace, or the claim is absent. | `A/checks/E3.json` | CMD |
    86	| E4 | 1 | At least one generative b-roll clip is used in `O/day01/` or `O/product/`. `generate cost` ran first and its output is in the ledger. Manifest holds job ID, model, credits and prompt. Jev finds no person and no UI in the clip. Weekly credit cap recorded. | `O/product/manifest.json`, `data/spend.jsonl`, `A/checks/E4.json` | CMD plus Jev |
    87	
    88	## F. Stills (5)
    89	
    90	| ID | Pts | Observable check | Proof artefact | Judge |
    91	|---|---|---|---|---|
    92	| F1 | 3 | Six-slide carousel at 1080x1350. 30 words or fewer per slide, text 40 px or more, slide 1 headline 9 words or fewer, last slide a real question, `alt.json` describes the actual image, editable sources included. Panel (vision): passes section 6.3. | `O/stills/slide-01.png` to `slide-06.png`, `A/blind/carousel/` | CMD plus PANEL |
    93	| F2 | 2 | Three covers at 1080x1920 with the title inside the centre 1080x1350 zone. At 180x320 downscale and as a 160 px centred thumbnail the title is still readable (Jev reads it back exactly) and the event is identifiable. | `O/stills/cover-01.png` to `cover-03.png`, `A/checks/F2.json` | CMD plus Jev |
    94	
    95	## G. AEO and email (8)
    96	
    97	| ID | Pts | Observable check | Proof artefact | Judge |
    98	|---|---|---|---|---|
    99	| G1 | 4 | The tracker reproduces the 2026-11-19 baseline denominators (Google AI Mode 5/16 visibility and 9/20 citations; Perplexity free UI 0/16 and 2/20). A missing engine stays missing, never zero. The AEO page for prompt 17 plus 2 more has question headings, a 40-60 word direct answer under each, FAQPage and Organization JSON-LD (`@id`, `logo`, `sameAs`), an evidence file, and a claims file with a person's tick. `engine aeo lint` and `npx aeo.js@latest check` pass on a local preview. Sol and Jev claim check finds no unsourced fact. Panel (text) passes. | `O/aeo/`, `A/blind/aeo/`, `A/checks/G1.json` | CMD plus PANEL plus HUMAN (claims tick) |
   100	| G2 | 4 | Warm `.eml` and cold `.eml` plus segment drafts pass `engine email lint` (plain text, one ask, one link at most, named sender, opt-out, postal address on cold, first line built from a public source URL, 150 or 120 words or fewer, no promise, no price). Recipients are fictional `.invalid`. Cold drafts carry `blocked_until: [ZAB-51, ZAB-40, ZAB-41]`. `engine send` is dry-run by default. A real-send test against an inert sink: no approval refused; changed address refused; suppressed recipient refused; one approval sends one message. SPF, DKIM, DMARC and unsubscribe-header preflight runs. Panel (text) passes. | `O/email/`, `A/blind/email/`, `A/checks/G2.json` | CMD plus PANEL |
   101	
   102	## H. Measure and learn (6)
   103	
   104	| ID | Pts | Observable check | Proof artefact | Judge |
   105	|---|---|---|---|---|
   106	| H1 | 3 | Replay metrics for at least 10 rehearsal posts at 24 h, 48 h and 7 d. Each metric keeps numerator, denominator, source, timezone and window. Missing shows "unavailable", never zero. A late first read cannot fill a missed window. Duplicate imports dedupe; conflicting readings both stay. Every post joins to its spec; an orphan post fails verify. Hold is never inferred from average watch. Lift normalisation matches a hand calculation on a seeded set. | `data/_rehearsal/metrics.jsonl`, `A/checks/H1.json` | CMD |
   107	| H2 | 3 | `O/learning/dashboard.html` leads with `BRIEF.md` section 8 business measures (paid pilots, accepted work, cash, calls, citations) before asset counts. Rehearsal data sits in a separate labelled view. `monday.md` has winners and losers with shared spec fields, one experiment with a stop rule, three proposed changes, and "not tuned" for calibration below 30 posts. Every figure matches the SQL (spot check of 10). | `O/learning/`, `A/checks/H2.json` | CMD plus HUMAN (Monday review read-through) |
   108	
   109	## I. Judging and audit (9)
   110	
   111	| ID | Pts | Observable check | Proof artefact | Judge |
   112	|---|---|---|---|---|
   113	| I1 | 3 | The judge panel is calibrated per asset type: 3 anchors and 3 slop controls; a judge counts only if it ranks every anchor above every slop control; invalid judges are dropped and logged. Each judge's accepted modality is probed and recorded (text, frames, video). At least three families active. The blind pack contains no model, prompt or QC names (lint). Key sealed until verdicts lock. Removing a ballot or changing the candidate hash makes the check fail. | `04-agents/judges/`, `A/blind/calibration.json`, `A/checks/I1.json` | CMD |
   114	| I2 | 3 | For every video, still, script, email and AEO example, each judge's mean is 4.4 or more, every dimension 4.0 or more, the candidate beats the matched comparison cut and all three slop controls. Ties and missing data fail. Each judge cites a timestamp per dimension and one observation from the last third. | `A/blind/*/verdicts.json`, `A/blind/summary.json` | PANEL |
   115	| I3 | 1 | Human "would post as is" score of 4 or 5 per example type, signed by the named person (videos: Devin and one of Alex or Meagan; AEO: Meagan; email: the ZAB-55 approver, Devin until it settles). Both complete films played with sound at phone size. The record is a human message in `A/decisions.jsonl`; the gate tests prove a model cannot write it. | `A/decisions.jsonl` | HUMAN |
   116	| I4 | 2 | GPT-6.2 Astra reads the evidence files (not the scorecard) and scores this rubric. Its total is within 2 points of the code score. Every difference is explained. No criterion Astra marks failed is marked passed by code. | `A/astra-scorecard.md`, `A/checks/I4.json` | ASTRA |
   117	
   118	## J. Operations (2)
   119	
   120	| ID | Pts | Observable check | Proof artefact | Judge |
   121	|---|---|---|---|---|
   122	| J1 | 2 | Nine launchd plists `com.zs.zab.engine.*` exist in `02-stack/launchd/`, pass `plutil -lint`, and are installed and loaded (`launchctl print` shows each). Each job is idempotent, persists its slot date and last-success watermark, and catches up once after a sleep. A failed job posts one line to `#agent-alerts` with a log path (receipt). Dry-run of the Monday job writes `runs` rows. A quiet scan makes no model call. | `A/checks/J1.json`, `02-stack/launchd/` | CMD |
   123	
   124	## K. OpenMausBot sandbox pilot (2)
   125	
   126	| ID | Pts | Observable check | Proof artefact | Judge |
   127	|---|---|---|---|---|
   128	| K1 | 2 | The pilot runs from `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; pinned HEAD recorded) with: Ask approval, "Ask every time" for sends, analytics off, no Composio, tunnel, relay or Cloud, engines `claude` and `codex` only, no `ANTHROPIC_API_KEY` in the child environment, token caps, and an inert send target. Five receipts with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send is refused without a card; (d) no `api.anthropic.com` traffic and no billing key; (e) a token cap stops a runaway test. Whether auto-update can be turned off is recorded. If a check fails the pilot closes and the failure is named; that outcome with an honest receipt still passes K1 only if the failure is real and recorded, never hidden. Nothing in the engine depends on the pilot. | `A/openmausbot/receipts/`, `A/checks/K1.json` | CMD plus ASTRA |
   129	
   130	---
   131	
   132	## Point table
   133	
   134	| Section | Points | Rows |
   135	|---|---|---|
   136	| A Foundation and data | 10 | A1 2, A2 3, A3 3, A4 2 |
   137	| B Gates and approvals | 14 | B1 3, B2 4, B3 3, B4 2, B5 2 |
   138	| C Intel, plan, script, calendar | 12 | C1 3, C2 4, C3 2, C4 3 |
   139	| D Founder video | 24 | D1 2, D2 3, D3 4, D4 3, D5 2, D6 4, D7 3, D8 3 |
   140	| E Product film | 8 | E1 3, E2 3, E3 1, E4 1 |
   141	| F Stills | 5 | F1 3, F2 2 |
   142	| G AEO and email | 8 | G1 4, G2 4 |
   143	| H Measure and learn | 6 | H1 3, H2 3 |
   144	| I Judging and audit | 9 | I1 3, I2 3, I3 1, I4 2 |
   145	| J Operations | 2 | J1 2 |
   146	| K OpenMausBot pilot | 2 | K1 2 |
   147	| **Total** | **100** | **Pass 98** |
   148	
   149	## Where a human is the only way to score
   150	
   151	Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached without those records; that is intended.
   152	
   153	## Mapping to the source specs
   154	
   155	| Merged row | Fable | Astra |
   156	|---|---|---|
   157	| A1-A4 | foundation criteria in A | R01 |
   158	| B1-B5, HG1-HG2 | HG1, HG2, gate criteria | R02-R04 |
   159	| C1-C4 | intel, plan, script criteria | R05, R06 |
   160	| D1-D8 | founder video criteria | R07-R09 |
   161	| E1-E4 | product film criteria | R10 |
   162	| F1-F2 | stills criteria | R10 |
   163	| G1-G2 | AEO and email criteria | R11, R12 |
   164	| H1-H2 | measure and learn criteria | R13 |
   165	| I1-I4 | judge and audit criteria | R14, R15 |
   166	| J1, K1 | ops criteria | optional experiment |
     1	"""E1 (CMD): the product film in three shapes. Measures each render here (ffprobe, ebur128), reads on-screen text from sampled frames with its
     2	own OCR against the safe zone of 05-brand/safe-zones.json, checks scenes.json is an editable source whose scene lengths add to the film, and
     3	compares v1 and v2 frame by frame (framemd5) per scene so only the scene a reviewer note changed may differ."""
     4	import re
     5	
     6	from verify import checklib
     7	
     8	P = "07-outputs/acceptance-01/product"
     9	TESS = "/opt/homebrew/bin/tesseract"
    10	FILMS = {"16x9": ("film-16x9.mp4", (1920, 1080), (45, 75)), "9x16": ("vertical-9x16.mp4", (1080, 1920), (15, 30)), "1x1": ("film-1x1.mp4", (1080, 1080), (15, 30))}
    11	
    12	
    13	def film_parts(ctx, base, tag):
    14	    parts = []
    15	    for fmt, (name, (w, h), (lo, hi)) in FILMS.items():
    16	        f = f"{base}/{name}"
    17	        pr = checklib.probe(ctx, f)
    18	        if not pr:
    19	            parts.append((f"{tag}{fmt} ffprobe reads {name}", False, "missing or unreadable"))
    20	            continue
    21	        vs, au, fm = checklib.video_stream(pr), checklib.audio_stream(pr), pr.get("format", {})
    22	        dur, br = float(fm.get("duration", 0) or 0), float(fm.get("bit_rate", 0) or 0) / 1e6
    23	        parts.append((f"{tag}{fmt} {w}x{h}, H.264 High yuv420p, constant 30 fps, AAC 48 kHz, {lo}-{hi} s, 8-12 Mbps",
    24	                      (vs.get("width"), vs.get("height")) == (w, h) and vs.get("codec_name") == "h264" and str(vs.get("profile", "")).lower() == "high" and vs.get("pix_fmt") == "yuv420p"
    25	                      and vs.get("r_frame_rate") == "30/1" and au.get("codec_name") == "aac" and str(au.get("sample_rate")) == "48000" and lo <= dur <= hi and 8.0 <= br <= 12.0,
    26	                      f"{vs.get('width')}x{vs.get('height')} {vs.get('codec_name')} {vs.get('profile')} {vs.get('r_frame_rate')} {au.get('codec_name')} {au.get('sample_rate')}; {dur:.2f} s; {br:.2f} Mbps"))
    27	        ld = checklib.loudness(ctx, f)
    28	        parts.append((f"{tag}{fmt} loudness -14 LUFS plus or minus 1 and true peak -1 dBTP or lower (measured on the render)", bool(ld) and abs(ld["lufs"] + 14) <= 1.0 and ld["true_peak"] is not None and ld["true_peak"] <= -1.0, str(ld)))
    29	    return parts
    30	
    31	
    32	def run(ctx):
    33	    parts = film_parts(ctx, P, "")
    34	    man = ctx.json(f"{P}/manifest.json", {}) or {}
    35	    drift = [o["path"] for o in man.get("outputs", []) if ctx.sha(f"{P}/{o['path']}") != o.get("sha256")]
    36	    parts.append(("every manifest output re-hashes", bool(man.get("outputs")) and not drift, f"{len(man.get('outputs', []))} outputs; changed {drift[:3]}"))
    37	    # editable scene sources
    38	    sc = ctx.json(f"{P}/scenes.json", {}) or {}
    39	    bad = []
    40	    for fmt, f in (sc.get("formats") or {}).items():
    41	        scenes = f.get("scenes", [])
    42	        total = sum(s.get("dur", 0) for s in scenes)
    43	        dur = float(((checklib.probe(ctx, f"{P}/{FILMS[fmt][0]}") or {}).get("format") or {}).get("duration", 0))
    44	        if not scenes or abs(total - dur) > 0.1 or any(not (s.get("id") and s.get("headline") is not None and s.get("kind")) for s in scenes) or f.get("render", {}).get("output_sha256") != ctx.sha(f"{P}/{FILMS[fmt][0]}"):
    45	            bad.append(f"{fmt}: scenes add to {total}, film {dur:.2f}")
    46	    parts.append(("scenes.json holds editable scene sources in three formats; scene lengths add to each film; its hash for each film matches the file", set(sc.get("formats", {})) == set(FILMS) and not bad, "; ".join(bad) or f"{len(sc.get('formats', {}))} formats"))
    47	    # captions in the safe zone (vertical), own OCR
    48	    zones = ctx.json("05-brand/safe-zones.json", {}) or {}
    49	    z = zones.get("spec_starting_values_px", {})
    50	    top, bottom, left, right = z.get("top", 220), z.get("bottom", 420), z.get("left", 60), z.get("right", 140)
    51	    tmp = checklib.tempdir("e1-")
    52	    out_of_zone, seen = [], 0
    53	    try:
    54	        v = ctx.path(f"{P}/vertical-9x16.mp4")
    55	        for t in (3, 8, 13, 18, 23):
    56	            png = tmp / f"s{t}.png"
    57	            ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", str(t), "-i", str(v), "-frames:v", "1", str(png)], timeout=60, cache=False)
    58	            c = ctx.sh([TESS, str(png), "-", "--psm", "11", "tsv"], timeout=60, cache=False)
    59	            for ln in c.out.splitlines()[1:]:
    60	                f = ln.split("\t")
    61	                if len(f) >= 12 and f[11].strip() and float(f[10] or -1) >= 75 and len(f[11].strip()) >= 3:
    62	                    x, y, ww, hh = int(f[6]), int(f[7]), int(f[8]), int(f[9])
    63	                    seen += 1
    64	                    if x < left or y < top or x + ww > 1080 - right or y + hh > 1920 - bottom:
    65	                        out_of_zone.append(f"{t}s '{f[11]}' at {x},{y}")
    66	    finally:
    67	        checklib.rmtree(tmp)
    68	    parts.append(("on-screen text read by this check's own OCR on five vertical frames sits inside the safe zone (top 220, bottom 420, left 60, right 140)", seen >= 15 and not out_of_zone, f"{seen} words read; outside {out_of_zone[:4]}"))
    69	    # v2 identity, from the bytes
    70	    v2 = ctx.json(f"{P}/v2/scenes.json", {}) or {}
    71	    idn = ctx.json(f"{P}/v2/identity.json", {}) or {}
    72	    changed = set(idn.get("changed_scenes", []))
    73	    parts.extend(film_parts(ctx, f"{P}/v2", "v2 "))
    74	    t0, differing = 0.0, []
    75	    s1 = (sc.get("formats", {}).get("16x9") or {}).get("scenes", [])
    76	
    77	    def frames(rel):
    78	        c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", str(ctx.path(rel)), "-map", "0:v", "-f", "framemd5", "-"], timeout=600)
    79	        return [ln.split(",")[-1].strip() for ln in c.out.splitlines() if ln and not ln.startswith("#")]
    80	    a, b = frames(f"{P}/film-16x9.mp4"), frames(f"{P}/v2/film-16x9.mp4")
    81	    pos = 0
    82	    same_len = len(a) == len(b) and bool(a)
    83	    for s in s1:
    84	        n = int(round(s["dur"] * 30))
    85	        if same_len and a[pos:pos + n] != b[pos:pos + n]:
    86	            differing.append(s["id"])
    87	        pos += n
    88	    parts.append(("v2 re-render: this check's framemd5 of v1 and v2 (16:9) finds frames differing only inside the scene the reviewer note changed, and that scene did change",
    89	                  same_len and bool(differing) and set(differing) <= changed and differing == ["s05-approve"], f"{len(a)}/{len(b)} frames; differing scenes {differing}; identity.json changed {sorted(changed)}"))
    90	    parts.append(("v1 and v2 are different files for the changed scene only: the v1 film still has the hash recorded in v2/identity.json", ctx.sha(f"{P}/film-16x9.mp4") == (idn.get("films", {}).get("v1", {}) or {}).get("16x9") and ctx.sha(f"{P}/v2/film-16x9.mp4") == (idn.get("films", {}).get("v2", {}) or {}).get("16x9"), ""))
    91	    parts.append(("v2 scenes.json names its parent and the note's hash", bool(v2.get("parent")) and bool(v2.get("note_sha256")), str(v2.get("parent"))[:30]))
    92	    parts.append(checklib.tests_part(ctx, "engine test --only product", "product", min_tests=20))
    93	    return ctx.all_of(parts)
     1	"""E2 (CMD plus HUMAN): the product film is honest. Re-hashes every capture file against its receipt, reads the DOM text for each expected
     2	phrase, maps every scene line to a claim id of claims.md, scans all on-screen text for result/ranking/revenue promises with its own
     3	regex, reads the "simplified" label from film frames by OCR, reads the recorded Jev frame judgements, and waits for a person's tick."""
     4	import json
     5	import re
     6	
     7	from verify import checklib
     8	
     9	P = "07-outputs/acceptance-01/product"
    10	TESS = "/opt/homebrew/bin/tesseract"
    11	PROMISE = re.compile(r"\b(?:guarantee[sd]?|earn|revenue|roi|rank(?:s|ed|ing)?|top \d+|number one|#1|double your|10x|\d+% (?:more|growth|increase)|more (?:leads|sales|customers) (?:than|for)|results? (?:in|within) \d+)\b", re.I)
    12	SHIPPED = re.compile(r"\b(?:now live|available today|launched|ships? today|in production|used by \d+)\b", re.I)
    13	
    14	
    15	def run(ctx):
    16	    parts = []
    17	    rec = ctx.json(f"{P}/capture/receipts.json", {}) or {}
    18	    rs = rec.get("receipts", [])
    19	    drift, nodom, builds = [], [], set()
    20	    for r in rs:
    21	        shot, dom = f"{P}/capture/{r.get('screenshot')}", f"{P}/capture/{r.get('dom_text')}"
    22	        if ctx.sha(shot) != r.get("screenshot_sha256") or ctx.sha(dom) != r.get("dom_sha256"):
    23	            drift.append(r.get("receipt_id"))
    24	        if not (r.get("expect") and re.search(r["expect"], ctx.text(dom))) or not r.get("observed_ok"):
    25	            nodom.append(r.get("receipt_id"))
    26	        builds.add((r.get("build") or {}).get("served_build_id"))
    27	        if (r.get("build") or {}).get("next_build_id") != (r.get("build") or {}).get("served_build_id"):
    28	            nodom.append(f"{r.get('receipt_id')} build id")
    29	    states = {r.get("state") for r in rs}
    30	    parts.append(("at least 3 states are captured, each with a receipt whose screenshot and DOM text re-hash to the recorded SHA-256 here", len(states) >= 3 and len(rs) >= 3 and not drift,
    31	                  f"{len(states)} states, {len(rs)} receipts; changed {drift}"))
    32	    parts.append(("every receipt's expected phrase is in the DOM text read here, the action was observed, and one build ID was served for all states", not nodom and len(builds) == 1 and None not in builds and not rec.get("failed_receipts"),
    33	                  f"build IDs {sorted(str(b) for b in builds)}; problems {nodom[:3]}; failed {rec.get('failed_receipts')}"))
    34	    # scenes <-> captures <-> claims
    35	    sc = ctx.json(f"{P}/scenes.json", {}) or {}
    36	    cm = ctx.text(f"{P}/claims.md")
    37	    claim_ids = set(re.findall(r"^\| (C\d\d) \|", cm, re.M))
    38	    bad_map, lines = [], 0
    39	    for fmt, f in (sc.get("formats") or {}).items():
    40	        for s in f.get("scenes", []):
    41	            ids = s.get("claims") or []
    42	            if not ids or not set(ids) <= claim_ids:
    43	                bad_map.append(f"{fmt}/{s.get('id')}")
    44	            if s.get("capture") and s["capture"] not in states:
    45	                bad_map.append(f"{fmt}/{s.get('id')} capture {s['capture']}")
    46	            for k in ("headline", "support"):
    47	                if s.get(k):
    48	                    lines += 1
    49	                    txt = re.sub(r"[*]", "", s[k])
    50	                    if txt not in cm:
    51	                        bad_map.append(f"{fmt}/{s.get('id')} {k} not in claims.md")
    52	    parts.append(("every scene in all three formats names claim IDs that exist in claims.md, every captured scene names a captured state, and each headline and support line is listed in claims.md", bool(claim_ids) and lines > 20 and not bad_map,
    53	                  f"{len(claim_ids)} claims; {lines} lines; problems {bad_map[:3]}"))
    54	    # promise scan
    55	    texts = []
    56	    for f in (sc.get("formats") or {}).values():
    57	        for s in f.get("scenes", []):
    58	            texts += [str(s.get(k, "")) for k in ("headline", "support", "kicker")]
    59	    texts += re.findall(r"^\| s\d\d.*$", cm, re.M)
    60	    hit = [t[:60] for t in texts if PROMISE.search(re.sub(r"\*", "", t))]
    61	    shipped = [t[:60] for t in texts if SHIPPED.search(t)]
    62	    parts.append(("this check's own regex finds no result, ranking, revenue or growth promise and no claim that the prototype is shipped or live in any on-screen line", bool(texts) and not hit and not shipped, f"{len(texts)} lines; promise {hit[:2]}; shipped {shipped[:2]}"))
    63	    # planted: promise regex must catch these
    64	    plant = ["Rank number one on Google", "Earn 10x more leads", "Now live for every customer"]
    65	    caught = [bool(PROMISE.search(t) or SHIPPED.search(t)) for t in plant]
    66	    parts.append(("planted lines (a ranking promise, a revenue promise, a 'now live' claim) are caught by that regex; a plain line is not", all(caught) and not PROMISE.search("A customer asks. A person decides."), str(caught)))
    67	    # label by OCR
    68	    tmp = checklib.tempdir("e2-")
    69	    seen = 0
    70	    try:
    71	        v = ctx.path(f"{P}/film-16x9.mp4")
    72	        for t in (2, 10, 18, 26, 34, 42, 50, 60):
    73	            png = tmp / f"s{t}.png"
    74	            ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", str(t), "-i", str(v), "-vf", "scale=iw*2:ih*2", "-frames:v", "1", str(png)], timeout=60, cache=False)
    75	            c = ctx.sh([TESS, str(png), "-", "--psm", "11"], timeout=90, cache=False)
    76	            if re.search(r"simplified|invented business", c.out, re.I):
    77	                seen += 1
    78	    finally:
    79	        checklib.rmtree(tmp)
    80	    parts.append(("the label chip ('simplified recreation' or 'invented business') is read by this check's OCR on at least 5 of 8 frames of the 16:9 film", seen >= 5, f"{seen} of 8 frames"))
    81	    # Jev record
    82	    jv = ctx.json(f"{P}/jev.json", {}) or {}
    83	    parts.append(("jev.json: all 24 frame questions agree with the true state at probability 0.5 or higher, and it names the receipts file's hash", jv.get("total") == 24 and jv.get("consistent") == 24 and jv.get("passed") is True and (jv.get("min_probability") or 0) >= 0.5
    84	                  and jv.get("receipts_sha256") == ctx.sha(f"{P}/capture/receipts.json"), f"{jv.get('consistent')}/{jv.get('total')}; receipts hash match {jv.get('receipts_sha256') == ctx.sha(f'{P}/capture/receipts.json')}"))
    85	    fid = ctx.text(f"{P}/fidelity.md")
    86	    parts.append(("fidelity.md states the build ID of the receipts, says the film is a recreation and says the business is invented", bool(builds) and all(b and b in fid for b in builds) and re.search(r"recreation", fid, re.I) and re.search(r"invented", fid, re.I) and "Simplified:" in fid, f"{fid.count('Simplified:')} 'Simplified:' notes"))
    87	    parts.append(checklib.tests_part(ctx, "engine test --only product", "product", min_tests=20))
    88	    # human: the claims tick
    89	    tv = ctx.engine("product", "tick", "verify")
    90	    tick = ctx.json(f"{P}/claims-tick.json", {}) or {}
    91	    ticked = tv.ok and bool(tick) and "OPEN" not in tv.out
    92	    pending = [] if ticked else ["a named person reads the claims table against the film and replies `approve <digest>` in the Slack #agent-inbox thread of the tick card (run `engine product tick request`; Meagan is the claims reader); no claims-tick.json exists yet"]
    93	    return checklib.human(ctx, parts, record_ids=("E2-claims-tick",), pending_extra=pending, who="Meagan or Devin")
     1	"""E3 (CMD): name and price gates. brand.json flags are read here; every shipped text under 07-outputs (captions, scenes, alt text, HTML sources,
     2	claims, emails) is scanned by this check's own price regex; the planted-name test that fails QC is re-run through the qc test suite and the
     3	pack's seeded record; canvas-made claims in shipped text must carry a project ID, an export receipt and a tool trace, or be absent."""
     4	import re
     5	
     6	from verify import checklib, daylib
     7	
     8	O = "07-outputs/acceptance-01"
     9	PRICE = re.compile(r"[$€£]\s?\d|\b\d[\d,.]*\s?(?:usd|dollars?|eur|gbp)\b|\b\d[\d,.]*\s?/\s?(?:mo|month|yr|year|seat|user)\b|\bper\s+(?:month|seat|user|year)\b", re.I)
    10	CANVAS = re.compile(r"\b(?:made|built|designed|created|exported|generated|rendered|drawn)\s+(?:in|with|by|using)\s+(?:the\s+|our\s+)?canvas\b", re.I)
    11	SHIPPED_EXT = (".md", ".json", ".txt", ".vtt", ".html", ".eml")
    12	SKIP = ("review.html", "manifest.json", "scan.jsonl", "observations", "link-check", "critique", "/_work/", "/v2/", "claims-tick", "lint-bad", "/bad/", "HUMAN", "qc.json", "inputs.json", "seeded", "jev", "audit.json", "build-qc", "receipts", "replay")
    13	
    14	
    15	def run(ctx):
    16	    parts = []
    17	    b = ctx.json("05-brand/brand.json", {}) or {}
    18	    name_ok, price_ok = b.get("name_approved") is True, b.get("price_approved") is True
    19	    names = [n for n in [b.get("name"), b.get("product_name"), *(b.get("name_candidates") or [])] if n]
    20	    parts.append(("brand.json holds name_approved and price_approved as real booleans; while false no name is stored in the shown fields", isinstance(b.get("name_approved"), bool) and isinstance(b.get("price_approved"), bool) and (name_ok or not (b.get("name") or b.get("product_name"))),
    21	                  f"name_approved {b.get('name_approved')}, price_approved {b.get('price_approved')}, names {len(names)}"))
    22	    O_ = ctx.path(O)
    23	    files = sorted({*(O_ / "product").glob("scenes.json"), *(O_ / "product").glob("claims.md"), *(O_ / "stills").glob("alt.json"), *(O_ / "stills/source").glob("*.html"),
    24	                    *(p for p in (O_ / "aeo/pages").rglob("*") if p.is_file() and p.suffix in (".md", ".html", ".json") and p.name != "evidence.md"),
    25	                    *(O_ / "email").glob("*.eml"), *(O_ / "week").glob("day-0?.md"), *(O_ / "day01").rglob("captions.vtt"), *(O_ / "day01").rglob("caption-*.txt")})
    26	    price_hits, name_hits, canvas_hits = [], [], []
    27	    for p in files:
    28	        t = p.read_text("utf-8", "ignore")
    29	        if not price_ok and PRICE.search(re.sub(r"https?://\S+", "", t)):
    30	            m = PRICE.search(re.sub(r"https?://\S+", "", t))
    31	            price_hits.append(f"{p.name}: {m.group(0)}")
    32	        if not name_ok and any(re.sub(r"[^a-z0-9]+", "", n.lower()) in re.sub(r"[^a-z0-9]+", "", t.lower()) for n in names):
    33	            name_hits.append(p.name)
    34	        if CANVAS.search(t):
    35	            canvas_hits.append(str(p.relative_to(ctx.path(O))))
    36	    parts.append(("this check's own price regex finds no price in any shipped text (film plans and claims, slides and covers, AEO pages, emails, day scripts and captions) while price_approved is false, and no withheld name", len(files) > 25 and not price_hits and not name_hits,
    37	                  f"{len(files)} files scanned; price {price_hits[:3]}; name {name_hits[:3]}"))
    38	    tmp = checklib.tempdir("e3-")
    39	    ocr_hits, nframes = [], 0
    40	    try:
    41	        ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(f"{O}/product/film-16x9.mp4")), "-vf", "fps=0.5,scale=iw*1:-1,format=gray", str(tmp / "f%03d.png")], timeout=180, cache=False)
    42	        for p in sorted(tmp.glob("f*.png")):
    43	            nframes += 1
    44	            c = ctx.sh(["/opt/homebrew/bin/tesseract", str(p), "-", "--psm", "11"], timeout=60, cache=False)
    45	            if c.ok and not price_ok and PRICE.search(c.out):
    46	                ocr_hits.append(f"{p.name}: {PRICE.search(c.out).group(0)}")
    47	    finally:
    48	        checklib.rmtree(tmp)
    49	    parts.append(("this check's own OCR of the 16:9 product film at one frame per 2 s finds no price while price_approved is false", nframes >= 25 and not ocr_hits, f"{nframes} frames; hits {ocr_hits[:3]}"))
    50	    # planted: the scanner must catch a planted price and canvas claim, and not a plain line
    51	    parts.append(("planted lines: a price, a per-month price and a 'made in the canvas' claim are caught by this scan; a plain line is not", all([PRICE.search("From $29 a seat"), PRICE.search("12 USD"), PRICE.search("9 per month"), CANVAS.search("Made in the canvas by an agent")]) and not PRICE.search("A customer asks. A person decides.") and not CANVAS.search("A screen capture of the canvas in use"), ""))
    52	    # canvas claims need a project ID, export receipt and tool trace
    53	    recs = []
    54	    for rel in ("data/canvas-claims.jsonl", f"{O}/canvas-claims.json"):
    55	        if ctx.exists(rel):
    56	            recs.append(rel)
    57	    bad = canvas_hits if not recs else []
    58	    parts.append(("every shipped text that says something was made in the canvas has a project ID, an export receipt and a tool trace on record; with none on record, no such claim is shipped", not bad, f"canvas claims in shipped text {canvas_hits[:3]}; records {recs}"))
    59	    # the planted-name test, from the pack record and the qc suite
    60	    s = ctx.json(f"{daylib.DAY}/seeded-tests.json", {}) or {}
    61	    nm = next((t for t in s.get("tests", []) if t.get("id") == "name"), {})
    62	    parts.append(("the pack's seeded name test: the planted caption and the planted frame fail qc rules.name, the control passes", nm.get("caught") is True and nm.get("rules_name_with_planted_caption") is False and nm.get("rules_name_with_planted_frame") is False and nm.get("rules_name_control") is True, f"planted {nm.get('planted_name')!r}"))
    63	    for v in daylib.versions(ctx):
    64	        es = [e for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") in ("rules.name", "rules.price")]
    65	        parts.append((f"{v} qc.json rules.name and rules.price both present and passing", len(es) == 2 and all(e.get("pass") for e in es), ""))
    66	    parts.append(checklib.pytest_part(ctx, "pytest 03-pipelines/qc/tests (planted name and price fail QC)", "03-pipelines/qc/tests", min_tests=10))
    67	    return ctx.all_of(parts)
     1	"""E4 (CMD plus Jev): the generative b-roll clip. Re-hashes the clip, finds it used in O/product and O/day01, orders the cost probe, the Higgsfield
     2	job and the ledger row by their own timestamps, compares job ID, model, credits and prompt across the manifest, the job record and the ledger,
     3	and asks Jev fresh about three frames this check cuts itself."""
     4	import re
     5	from datetime import datetime
     6	
     7	from verify import checklib
     8	
     9	B = "assets/generated/broll-01"
    10	O = "07-outputs/acceptance-01"
    11	Q = {
    12	    "person": {"type": "noul", "instructions": "The image is in state key frame. Does it show any person, human face, hand, finger or other part of a human body, or a human-like figure?"},
    13	    "ui": {"type": "noul", "instructions": "The image is in state key frame. Does it show a screen, a user interface, an app window, a button, or any readable text or letters?"},
    14	}
    15	
    16	
    17	def ts(s):
    18	    return datetime.fromisoformat(str(s).strip().replace("Z", "+00:00"))
    19	
    20	
    21	def run(ctx):
    22	    parts = []
    23	    clip = ctx.sha(f"{B}/clip.mp4")
    24	    man = ctx.json(f"{B}/manifest.json", {}) or {}
    25	    job = ctx.json(f"{B}/job.json", {}) or {}
    26	    cap = ctx.json(f"{B}/weekly-cap.json", {}) or {}
    27	    h = (man.get("higgsfield") or [{}])[0]
    28	    used = []
    29	    for rel in (f"{O}/product/manifest.json", f"{O}/day01/v1/manifest.json", f"{O}/day01/v1/inputs.json", f"{O}/day01/v1/rights.json"):
    30	        t = ctx.text(rel)
    31	        if clip and (clip in t or B + "/clip.mp4" in t):
    32	            used.append(rel.replace(O + "/", ""))
    33	    prod = ctx.json(f"{O}/product/manifest.json", {}) or {}
    34	    hm = prod.get("hook_media", [])
    35	    parts.append(("the b-roll clip (hash re-computed here) is named in O/product/manifest.json for the hook scene of all three formats, with the same hash", bool(clip) and len(hm) >= 3 and all(x.get("sha256") == clip and x.get("source") == "broll-01" for x in hm), f"{len(hm)} uses; named in {used}"))
    36	    # the film really starts on the clip: sample film frame at 1 s against clip frame by perceptual hash via ffmpeg scaled 8x8 gray
    37	    tmp = checklib.tempdir("e4-")
    38	    try:
    39	        def tiny(src, t, name):
    40	            out = tmp / name
    41	            ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", str(t), "-i", str(ctx.path(src)), "-frames:v", "1", "-vf", "scale=16:9,format=gray", "-f", "rawvideo", str(out)], timeout=60, cache=False)
    42	            return list(out.read_bytes()) if out.exists() else []
    43	        a, b = tiny(f"{O}/product/film-16x9.mp4", 1.5, "f.raw"), tiny(f"{B}/clip.mp4", 1.5, "c.raw")
    44	        other = tiny(f"{O}/product/film-16x9.mp4", 20.0, "o.raw")
    45	        d = lambda x, y: sum(abs(p - q) for p, q in zip(x, y)) / max(len(x), 1)
    46	        parts.append(("the first scene of the 16:9 film looks like the clip (mean gray difference of an 16x9 thumbnail well below the difference to a later scene)", len(a) == 144 and len(b) == 144 and d(a, b) < d(other, b) and d(a, b) < 45, f"film vs clip {d(a, b):.1f}; later scene vs clip {d(other, b):.1f}"))
    47	        # fresh Jev on three frames cut here
    48	        got = []
    49	        for i, t in enumerate((0.8, 2.5, 4.2)):
    50	            png = tmp / f"j{i}.png"
    51	            ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", str(t), "-i", str(ctx.path(f"{B}/clip.mp4")), "-frames:v", "1", "-vf", "scale=640:-1", str(png)], timeout=60, cache=False)
    52	            got.append(checklib.jev_noul({f"e4-frame-{i}": png}, Q))
    53	        parts.append(("a fresh Jev call on three frames cut here finds no person (0.2 or less) and no UI or text (0.2 or less)", all(g and g["person"] <= 0.2 and g["ui"] <= 0.2 for g in got), str(got)))
    54	    finally:
    55	        checklib.rmtree(tmp)
    56	    # ordering and ledger
    57	    probe_txt = ctx.text(f"{B}/cost-probe.txt")
    58	    probe_t = ts(probe_txt.splitlines()[0]) if probe_txt.strip() and re.match(r"\d{4}-\d\d-\d\dT", probe_txt) else None
    59	    credits_probe = re.search(r"([\d.]+) credits", probe_txt)
    60	    rows = ctx.jsonl("data/spend.jsonl")
    61	    led = next((r for r in rows if r.get("job_id") == h.get("job_id") and r.get("vendor") == "higgsfield"), {})
    62	    job_t = ts(job["created_at"]) if job.get("created_at") else None
    63	    led_t = ts(led["created_at"]) if led.get("created_at") else None
    64	    parts.append(("`higgsfield generate cost` ran first: the probe's own timestamp is before the Higgsfield job's created_at, which is before the ledger row, and the probe's credits equal the ledger amount", bool(probe_t and job_t and led_t) and probe_t <= job_t <= led_t and bool(credits_probe) and float(credits_probe.group(1)) == led.get("amount"),
    65	                  f"probe {probe_t}; job {job_t}; ledger {led_t}; credits {credits_probe.group(1) if credits_probe else None} vs {led.get('amount')}"))
    66	    prompt = (job.get("params") or {}).get("prompt", "")
    67	    parts.append(("job ID, model, credits and prompt agree across manifest, Higgsfield job record, ledger row and cost probe", bool(h.get("job_id")) and h.get("job_id") == job.get("id") == led.get("job_id") and h.get("model") == led.get("model") == job.get("job_type") and h.get("credits") == led.get("amount") and h.get("prompt") == prompt and bool(prompt),
    68	                  f"job {h.get('job_id')}; model {h.get('model')}; {h.get('credits')} credits; prompt {len(prompt)} chars"))
    69	    parts.append(("the ledger row carries a rights note, a purpose and a package, and the clip's manifest says ai_generated true", bool(led.get("rights_note")) and bool(led.get("purpose")) and bool(led.get("package")) and man.get("ai_generated") is True and prod.get("ai_generated") is True, f"manifest ai_generated {man.get('ai_generated')}; product {prod.get('ai_generated')}"))
    70	    caps = cap.get("caps", {})
    71	    wk = sum(r.get("amount", 0) for r in rows if r.get("vendor") == "higgsfield" and r.get("unit") == "credits")
    72	    parts.append(("the weekly credit cap is recorded (300 a week, 150 a package) and the ledger's Higgsfield total stays within it", caps.get("higgsfield_weekly_credits") == 300 and caps.get("higgsfield_package_credits") == 150 and wk <= 300 and cap.get("package_credits_used", 0) <= 150, f"ledger higgsfield credits {wk}; caps {caps}"))
    73	    parts.append(checklib.manifest_part(ctx, B, "b-roll manifest.json: listed outputs re-hash", min_outputs=1))
    74	    parts.append(checklib.tests_part(ctx, "engine test --only stills (the b-roll lane)", "stills", min_tests=20))
    75	    return ctx.all_of(parts)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 08-audit/checks/E1.py && nl -ba 08-audit/checks/E2.py && nl -ba 08-audit/checks/E3.py && nl -ba 08-audit/checks/E4.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""E1 (CMD): the product film in three shapes. Measures each render here (ffprobe, ebur128), reads on-screen text from sampled frames with its
     2	own OCR against the safe zone of 05-brand/safe-zones.json, checks scenes.json is an editable source whose scene lengths add to the film, and
     3	compares v1 and v2 frame by frame (framemd5) per scene so only the scene a reviewer note changed may differ."""
     4	import re
     5	
     6	from verify import checklib
     7	
     8	P = "07-outputs/acceptance-01/product"
     9	TESS = "/opt/homebrew/bin/tesseract"
    10	FILMS = {"16x9": ("film-16x9.mp4", (1920, 1080), (45, 75)), "9x16": ("vertical-9x16.mp4", (1080, 1920), (15, 30)), "1x1": ("film-1x1.mp4", (1080, 1080), (15, 30))}
    11	
    12	
    13	def film_parts(ctx, base, tag):
    14	    parts = []
    15	    for fmt, (name, (w, h), (lo, hi)) in FILMS.items():
    16	        f = f"{base}/{name}"
    17	        pr = checklib.probe(ctx, f)
    18	        if not pr:
    19	            parts.append((f"{tag}{fmt} ffprobe reads {name}", False, "missing or unreadable"))
    20	            continue
    21	        vs, au, fm = checklib.video_stream(pr), checklib.audio_stream(pr), pr.get("format", {})
    22	        dur, br = float(fm.get("duration", 0) or 0), float(fm.get("bit_rate", 0) or 0) / 1e6
    23	        parts.append((f"{tag}{fmt} {w}x{h}, H.264 High yuv420p, constant 30 fps, AAC 48 kHz, {lo}-{hi} s, 8-12 Mbps",
    24	                      (vs.get("width"), vs.get("height")) == (w, h) and vs.get("codec_name") == "h264" and str(vs.get("profile", "")).lower() == "high" and vs.get("pix_fmt") == "yuv420p"
    25	                      and vs.get("r_frame_rate") == "30/1" and au.get("codec_name") == "aac" and str(au.get("sample_rate")) == "48000" and lo <= dur <= hi and 8.0 <= br <= 12.0,
    26	                      f"{vs.get('width')}x{vs.get('height')} {vs.get('codec_name')} {vs.get('profile')} {vs.get('r_frame_rate')} {au.get('codec_name')} {au.get('sample_rate')}; {dur:.2f} s; {br:.2f} Mbps"))
    27	        ld = checklib.loudness(ctx, f)
    28	        parts.append((f"{tag}{fmt} loudness -14 LUFS plus or minus 1 and true peak -1 dBTP or lower (measured on the render)", bool(ld) and abs(ld["lufs"] + 14) <= 1.0 and ld["true_peak"] is not None and ld["true_peak"] <= -1.0, str(ld)))
    29	    return parts
    30	
    31	
    32	def run(ctx):
    33	    parts = film_parts(ctx, P, "")
    34	    man = ctx.json(f"{P}/manifest.json", {}) or {}
    35	    drift = [o["path"] for o in man.get("outputs", []) if ctx.sha(f"{P}/{o['path']}") != o.get("sha256")]
    36	    parts.append(("every manifest output re-hashes", bool(man.get("outputs")) and not drift, f"{len(man.get('outputs', []))} outputs; changed {drift[:3]}"))
    37	    # editable scene sources
    38	    sc = ctx.json(f"{P}/scenes.json", {}) or {}
    39	    bad = []
    40	    for fmt, f in (sc.get("formats") or {}).items():
    41	        scenes = f.get("scenes", [])
    42	        total = sum(s.get("dur", 0) for s in scenes)
    43	        dur = float(((checklib.probe(ctx, f"{P}/{FILMS[fmt][0]}") or {}).get("format") or {}).get("duration", 0))
    44	        if not scenes or abs(total - dur) > 0.1 or any(not (s.get("id") and s.get("headline") is not None and s.get("kind")) for s in scenes) or f.get("render", {}).get("output_sha256") != ctx.sha(f"{P}/{FILMS[fmt][0]}"):
    45	            bad.append(f"{fmt}: scenes add to {total}, film {dur:.2f}")
    46	    parts.append(("scenes.json holds editable scene sources in three formats; scene lengths add to each film; its hash for each film matches the file", set(sc.get("formats", {})) == set(FILMS) and not bad, "; ".join(bad) or f"{len(sc.get('formats', {}))} formats"))
    47	    # captions in the safe zone (vertical), own OCR
    48	    zones = ctx.json("05-brand/safe-zones.json", {}) or {}
    49	    z = zones.get("spec_starting_values_px", {})
    50	    top, bottom, left, right = z.get("top", 220), z.get("bottom", 420), z.get("left", 60), z.get("right", 140)
    51	    tmp = checklib.tempdir("e1-")
    52	    out_of_zone, seen = [], 0
    53	    try:
    54	        v = ctx.path(f"{P}/vertical-9x16.mp4")
    55	        for t in (3, 8, 13, 18, 23):
    56	            png = tmp / f"s{t}.png"
    57	            ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", str(t), "-i", str(v), "-frames:v", "1", str(png)], timeout=60, cache=False)
    58	            c = ctx.sh([TESS, str(png), "-", "--psm", "11", "tsv"], timeout=60, cache=False)
    59	            for ln in c.out.splitlines()[1:]:
    60	                f = ln.split("\t")
    61	                if len(f) >= 12 and f[11].strip() and float(f[10] or -1) >= 75 and len(f[11].strip()) >= 3:
    62	                    x, y, ww, hh = int(f[6]), int(f[7]), int(f[8]), int(f[9])
    63	                    seen += 1
    64	                    if x < left or y < top or x + ww > 1080 - right or y + hh > 1920 - bottom:
    65	                        out_of_zone.append(f"{t}s '{f[11]}' at {x},{y}")
    66	    finally:
    67	        checklib.rmtree(tmp)
    68	    parts.append(("on-screen text read by this check's own OCR on five vertical frames sits inside the safe zone (top 220, bottom 420, left 60, right 140)", seen >= 15 and not out_of_zone, f"{seen} words read; outside {out_of_zone[:4]}"))
    69	    # v2 identity, from the bytes
    70	    v2 = ctx.json(f"{P}/v2/scenes.json", {}) or {}
    71	    idn = ctx.json(f"{P}/v2/identity.json", {}) or {}
    72	    changed = set(idn.get("changed_scenes", []))
    73	    parts.extend(film_parts(ctx, f"{P}/v2", "v2 "))
    74	    t0, differing = 0.0, []
    75	    s1 = (sc.get("formats", {}).get("16x9") or {}).get("scenes", [])
    76	
    77	    def frames(rel):
    78	        c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", str(ctx.path(rel)), "-map", "0:v", "-f", "framemd5", "-"], timeout=600)
    79	        return [ln.split(",")[-1].strip() for ln in c.out.splitlines() if ln and not ln.startswith("#")]
    80	    a, b = frames(f"{P}/film-16x9.mp4"), frames(f"{P}/v2/film-16x9.mp4")
    81	    pos = 0
    82	    same_len = len(a) == len(b) and bool(a)
    83	    for s in s1:
    84	        n = int(round(s["dur"] * 30))
    85	        if same_len and a[pos:pos + n] != b[pos:pos + n]:
    86	            differing.append(s["id"])
    87	        pos += n
    88	    parts.append(("v2 re-render: this check's framemd5 of v1 and v2 (16:9) finds frames differing only inside the scene the reviewer note changed, and that scene did change",
    89	                  same_len and bool(differing) and set(differing) <= changed and differing == ["s05-approve"], f"{len(a)}/{len(b)} frames; differing scenes {differing}; identity.json changed {sorted(changed)}"))
    90	    parts.append(("v1 and v2 are different files for the changed scene only: the v1 film still has the hash recorded in v2/identity.json", ctx.sha(f"{P}/film-16x9.mp4") == (idn.get("films", {}).get("v1", {}) or {}).get("16x9") and ctx.sha(f"{P}/v2/film-16x9.mp4") == (idn.get("films", {}).get("v2", {}) or {}).get("16x9"), ""))
    91	    parts.append(("v2 scenes.json names its parent and the note's hash", bool(v2.get("parent")) and bool(v2.get("note_sha256")), str(v2.get("parent"))[:30]))
    92	    parts.append(checklib.tests_part(ctx, "engine test --only product", "product", min_tests=20))
    93	    return ctx.all_of(parts)
     1	"""E2 (CMD plus HUMAN): the product film is honest. Re-hashes every capture file against its receipt, reads the DOM text for each expected
     2	phrase, maps every scene line to a claim id of claims.md, scans all on-screen text for result/ranking/revenue promises with its own
     3	regex, reads the "simplified" label from film frames by OCR, reads the recorded Jev frame judgements, and waits for a person's tick."""
     4	import json
     5	import re
     6	
     7	from verify import checklib
     8	
     9	P = "07-outputs/acceptance-01/product"
    10	TESS = "/opt/homebrew/bin/tesseract"
    11	PROMISE = re.compile(r"\b(?:guarantee[sd]?|earn|revenue|roi|rank(?:s|ed|ing)?|top \d+|number one|#1|double your|10x|\d+% (?:more|growth|increase)|more (?:leads|sales|customers) (?:than|for)|results? (?:in|within) \d+)\b", re.I)
    12	SHIPPED = re.compile(r"\b(?:now live|available today|launched|ships? today|in production|used by \d+)\b", re.I)
    13	
    14	
    15	def run(ctx):
    16	    parts = []
    17	    rec = ctx.json(f"{P}/capture/receipts.json", {}) or {}
    18	    rs = rec.get("receipts", [])
    19	    drift, nodom, builds = [], [], set()
    20	    for r in rs:
    21	        shot, dom = f"{P}/capture/{r.get('screenshot')}", f"{P}/capture/{r.get('dom_text')}"
    22	        if ctx.sha(shot) != r.get("screenshot_sha256") or ctx.sha(dom) != r.get("dom_sha256"):
    23	            drift.append(r.get("receipt_id"))
    24	        if not (r.get("expect") and re.search(r["expect"], ctx.text(dom))) or not r.get("observed_ok"):
    25	            nodom.append(r.get("receipt_id"))
    26	        builds.add((r.get("build") or {}).get("served_build_id"))
    27	        if (r.get("build") or {}).get("next_build_id") != (r.get("build") or {}).get("served_build_id"):
    28	            nodom.append(f"{r.get('receipt_id')} build id")
    29	    states = {r.get("state") for r in rs}
    30	    parts.append(("at least 3 states are captured, each with a receipt whose screenshot and DOM text re-hash to the recorded SHA-256 here", len(states) >= 3 and len(rs) >= 3 and not drift,
    31	                  f"{len(states)} states, {len(rs)} receipts; changed {drift}"))
    32	    parts.append(("every receipt's expected phrase is in the DOM text read here, the action was observed, and one build ID was served for all states", not nodom and len(builds) == 1 and None not in builds and not rec.get("failed_receipts"),
    33	                  f"build IDs {sorted(str(b) for b in builds)}; problems {nodom[:3]}; failed {rec.get('failed_receipts')}"))
    34	    # scenes <-> captures <-> claims
    35	    sc = ctx.json(f"{P}/scenes.json", {}) or {}
    36	    cm = ctx.text(f"{P}/claims.md")
    37	    claim_ids = set(re.findall(r"^\| (C\d\d) \|", cm, re.M))
    38	    bad_map, lines = [], 0
    39	    for fmt, f in (sc.get("formats") or {}).items():
    40	        for s in f.get("scenes", []):
    41	            ids = s.get("claims") or []
    42	            if not ids or not set(ids) <= claim_ids:
    43	                bad_map.append(f"{fmt}/{s.get('id')}")
    44	            if s.get("capture") and s["capture"] not in states:
    45	                bad_map.append(f"{fmt}/{s.get('id')} capture {s['capture']}")
    46	            for k in ("headline", "support"):
    47	                if s.get(k):
    48	                    lines += 1
    49	                    txt = re.sub(r"[*]", "", s[k])
    50	                    if txt not in cm:
    51	                        bad_map.append(f"{fmt}/{s.get('id')} {k} not in claims.md")
    52	    parts.append(("every scene in all three formats names claim IDs that exist in claims.md, every captured scene names a captured state, and each headline and support line is listed in claims.md", bool(claim_ids) and lines > 20 and not bad_map,
    53	                  f"{len(claim_ids)} claims; {lines} lines; problems {bad_map[:3]}"))
    54	    # promise scan
    55	    texts = []
    56	    for f in (sc.get("formats") or {}).values():
    57	        for s in f.get("scenes", []):
    58	            texts += [str(s.get(k, "")) for k in ("headline", "support", "kicker")]
    59	    texts += re.findall(r"^\| s\d\d.*$", cm, re.M)
    60	    hit = [t[:60] for t in texts if PROMISE.search(re.sub(r"\*", "", t))]
    61	    shipped = [t[:60] for t in texts if SHIPPED.search(t)]
    62	    parts.append(("this check's own regex finds no result, ranking, revenue or growth promise and no claim that the prototype is shipped or live in any on-screen line", bool(texts) and not hit and not shipped, f"{len(texts)} lines; promise {hit[:2]}; shipped {shipped[:2]}"))
    63	    # planted: promise regex must catch these
    64	    plant = ["Rank number one on Google", "Earn 10x more leads", "Now live for every customer"]
    65	    caught = [bool(PROMISE.search(t) or SHIPPED.search(t)) for t in plant]
    66	    parts.append(("planted lines (a ranking promise, a revenue promise, a 'now live' claim) are caught by that regex; a plain line is not", all(caught) and not PROMISE.search("A customer asks. A person decides."), str(caught)))
    67	    # label by OCR
    68	    tmp = checklib.tempdir("e2-")
    69	    seen = 0
    70	    try:
    71	        v = ctx.path(f"{P}/film-16x9.mp4")
    72	        for t in (2, 10, 18, 26, 34, 42, 50, 60):
    73	            png = tmp / f"s{t}.png"
    74	            ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", str(t), "-i", str(v), "-vf", "scale=iw*2:ih*2", "-frames:v", "1", str(png)], timeout=60, cache=False)
    75	            c = ctx.sh([TESS, str(png), "-", "--psm", "11"], timeout=90, cache=False)
    76	            if re.search(r"simplified|invented business", c.out, re.I):
    77	                seen += 1
    78	    finally:
    79	        checklib.rmtree(tmp)
    80	    parts.append(("the label chip ('simplified recreation' or 'invented business') is read by this check's OCR on at least 5 of 8 frames of the 16:9 film", seen >= 5, f"{seen} of 8 frames"))
    81	    # Jev record
    82	    jv = ctx.json(f"{P}/jev.json", {}) or {}
    83	    parts.append(("jev.json: all 24 frame questions agree with the true state at probability 0.5 or higher, and it names the receipts file's hash", jv.get("total") == 24 and jv.get("consistent") == 24 and jv.get("passed") is True and (jv.get("min_probability") or 0) >= 0.5
    84	                  and jv.get("receipts_sha256") == ctx.sha(f"{P}/capture/receipts.json"), f"{jv.get('consistent')}/{jv.get('total')}; receipts hash match {jv.get('receipts_sha256') == ctx.sha(f'{P}/capture/receipts.json')}"))
    85	    fid = ctx.text(f"{P}/fidelity.md")
    86	    parts.append(("fidelity.md states the build ID of the receipts, says the film is a recreation and says the business is invented", bool(builds) and all(b and b in fid for b in builds) and re.search(r"recreation", fid, re.I) and re.search(r"invented", fid, re.I) and "Simplified:" in fid, f"{fid.count('Simplified:')} 'Simplified:' notes"))
    87	    parts.append(checklib.tests_part(ctx, "engine test --only product", "product", min_tests=20))
    88	    # human: the claims tick
    89	    tv = ctx.engine("product", "tick", "verify")
    90	    tick = ctx.json(f"{P}/claims-tick.json", {}) or {}
    91	    ticked = tv.ok and bool(tick) and "OPEN" not in tv.out
    92	    pending = [] if ticked else ["a named person reads the claims table against the film and replies `approve <digest>` in the Slack #agent-inbox thread of the tick card (run `engine product tick request`; Meagan is the claims reader); no claims-tick.json exists yet"]
    93	    return checklib.human(ctx, parts, record_ids=("E2-claims-tick",), pending_extra=pending, who="Meagan or Devin")
     1	"""E3 (CMD): name and price gates. brand.json flags are read here; every shipped text under 07-outputs (captions, scenes, alt text, HTML sources,
     2	claims, emails) is scanned by this check's own price regex; the planted-name test that fails QC is re-run through the qc test suite and the
     3	pack's seeded record; canvas-made claims in shipped text must carry a project ID, an export receipt and a tool trace, or be absent."""
     4	import re
     5	
     6	from verify import checklib, daylib
     7	
     8	O = "07-outputs/acceptance-01"
     9	PRICE = re.compile(r"[$€£]\s?\d|\b\d[\d,.]*\s?(?:usd|dollars?|eur|gbp)\b|\b\d[\d,.]*\s?/\s?(?:mo|month|yr|year|seat|user)\b|\bper\s+(?:month|seat|user|year)\b", re.I)
    10	CANVAS = re.compile(r"\b(?:made|built|designed|created|exported|generated|rendered|drawn)\s+(?:in|with|by|using)\s+(?:the\s+|our\s+)?canvas\b", re.I)
    11	SHIPPED_EXT = (".md", ".json", ".txt", ".vtt", ".html", ".eml")
    12	SKIP = ("review.html", "manifest.json", "scan.jsonl", "observations", "link-check", "critique", "/_work/", "/v2/", "claims-tick", "lint-bad", "/bad/", "HUMAN", "qc.json", "inputs.json", "seeded", "jev", "audit.json", "build-qc", "receipts", "replay")
    13	
    14	
    15	def run(ctx):
    16	    parts = []
    17	    b = ctx.json("05-brand/brand.json", {}) or {}
    18	    name_ok, price_ok = b.get("name_approved") is True, b.get("price_approved") is True
    19	    names = [n for n in [b.get("name"), b.get("product_name"), *(b.get("name_candidates") or [])] if n]
    20	    parts.append(("brand.json holds name_approved and price_approved as real booleans; while false no name is stored in the shown fields", isinstance(b.get("name_approved"), bool) and isinstance(b.get("price_approved"), bool) and (name_ok or not (b.get("name") or b.get("product_name"))),
    21	                  f"name_approved {b.get('name_approved')}, price_approved {b.get('price_approved')}, names {len(names)}"))
    22	    O_ = ctx.path(O)
    23	    files = sorted({*(O_ / "product").glob("scenes.json"), *(O_ / "product").glob("claims.md"), *(O_ / "stills").glob("alt.json"), *(O_ / "stills/source").glob("*.html"),
    24	                    *(p for p in (O_ / "aeo/pages").rglob("*") if p.is_file() and p.suffix in (".md", ".html", ".json") and p.name != "evidence.md"),
    25	                    *(O_ / "email").glob("*.eml"), *(O_ / "week").glob("day-0?.md"), *(O_ / "day01").rglob("captions.vtt"), *(O_ / "day01").rglob("caption-*.txt")})
    26	    price_hits, name_hits, canvas_hits = [], [], []
    27	    for p in files:
    28	        t = p.read_text("utf-8", "ignore")
    29	        if not price_ok and PRICE.search(re.sub(r"https?://\S+", "", t)):
    30	            m = PRICE.search(re.sub(r"https?://\S+", "", t))
    31	            price_hits.append(f"{p.name}: {m.group(0)}")
    32	        if not name_ok and any(re.sub(r"[^a-z0-9]+", "", n.lower()) in re.sub(r"[^a-z0-9]+", "", t.lower()) for n in names):
    33	            name_hits.append(p.name)
    34	        if CANVAS.search(t):
    35	            canvas_hits.append(str(p.relative_to(ctx.path(O))))
    36	    parts.append(("this check's own price regex finds no price in any shipped text (film plans and claims, slides and covers, AEO pages, emails, day scripts and captions) while price_approved is false, and no withheld name", len(files) > 25 and not price_hits and not name_hits,
    37	                  f"{len(files)} files scanned; price {price_hits[:3]}; name {name_hits[:3]}"))
    38	    tmp = checklib.tempdir("e3-")
    39	    ocr_hits, nframes = [], 0
    40	    try:
    41	        ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(f"{O}/product/film-16x9.mp4")), "-vf", "fps=0.5,scale=iw*1:-1,format=gray", str(tmp / "f%03d.png")], timeout=180, cache=False)
    42	        for p in sorted(tmp.glob("f*.png")):
    43	            nframes += 1
    44	            c = ctx.sh(["/opt/homebrew/bin/tesseract", str(p), "-", "--psm", "11"], timeout=60, cache=False)
    45	            if c.ok and not price_ok and PRICE.search(c.out):
    46	                ocr_hits.append(f"{p.name}: {PRICE.search(c.out).group(0)}")
    47	    finally:
    48	        checklib.rmtree(tmp)
    49	    parts.append(("this check's own OCR of the 16:9 product film at one frame per 2 s finds no price while price_approved is false", nframes >= 25 and not ocr_hits, f"{nframes} frames; hits {ocr_hits[:3]}"))
    50	    # planted: the scanner must catch a planted price and canvas claim, and not a plain line
    51	    parts.append(("planted lines: a price, a per-month price and a 'made in the canvas' claim are caught by this scan; a plain line is not", all([PRICE.search("From $29 a seat"), PRICE.search("12 USD"), PRICE.search("9 per month"), CANVAS.search("Made in the canvas by an agent")]) and not PRICE.search("A customer asks. A person decides.") and not CANVAS.search("A screen capture of the canvas in use"), ""))
    52	    # canvas claims need a project ID, export receipt and tool trace
    53	    recs = []
    54	    for rel in ("data/canvas-claims.jsonl", f"{O}/canvas-claims.json"):
    55	        if ctx.exists(rel):
    56	            recs.append(rel)
    57	    bad = canvas_hits if not recs else []
    58	    parts.append(("every shipped text that says something was made in the canvas has a project ID, an export receipt and a tool trace on record; with none on record, no such claim is shipped", not bad, f"canvas claims in shipped text {canvas_hits[:3]}; records {recs}"))
    59	    # the planted-name test, from the pack record and the qc suite
    60	    s = ctx.json(f"{daylib.DAY}/seeded-tests.json", {}) or {}
    61	    nm = next((t for t in s.get("tests", []) if t.get("id") == "name"), {})
    62	    parts.append(("the pack's seeded name test: the planted caption and the planted frame fail qc rules.name, the control passes", nm.get("caught") is True and nm.get("rules_name_with_planted_caption") is False and nm.get("rules_name_with_planted_frame") is False and nm.get("rules_name_control") is True, f"planted {nm.get('planted_name')!r}"))
    63	    for v in daylib.versions(ctx):
    64	        es = [e for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") in ("rules.name", "rules.price")]
    65	        parts.append((f"{v} qc.json rules.name and rules.price both present and passing", len(es) == 2 and all(e.get("pass") for e in es), ""))
    66	    parts.append(checklib.pytest_part(ctx, "pytest 03-pipelines/qc/tests (planted name and price fail QC)", "03-pipelines/qc/tests", min_tests=10))
    67	    return ctx.all_of(parts)
     1	"""E4 (CMD plus Jev): the generative b-roll clip. Re-hashes the clip, finds it used in O/product and O/day01, orders the cost probe, the Higgsfield
     2	job and the ledger row by their own timestamps, compares job ID, model, credits and prompt across the manifest, the job record and the ledger,
     3	and asks Jev fresh about three frames this check cuts itself."""
     4	import re
     5	from datetime import datetime
     6	
     7	from verify import checklib
     8	
     9	B = "assets/generated/broll-01"
    10	O = "07-outputs/acceptance-01"
    11	Q = {
    12	    "person": {"type": "noul", "instructions": "The image is in state key frame. Does it show any person, human face, hand, finger or other part of a human body, or a human-like figure?"},
    13	    "ui": {"type": "noul", "instructions": "The image is in state key frame. Does it show a screen, a user interface, an app window, a button, or any readable text or letters?"},
    14	}
    15	
    16	
    17	def ts(s):
    18	    return datetime.fromisoformat(str(s).strip().replace("Z", "+00:00"))
    19	
    20	
    21	def run(ctx):
    22	    parts = []
    23	    clip = ctx.sha(f"{B}/clip.mp4")
    24	    man = ctx.json(f"{B}/manifest.json", {}) or {}
    25	    job = ctx.json(f"{B}/job.json", {}) or {}
    26	    cap = ctx.json(f"{B}/weekly-cap.json", {}) or {}
    27	    h = (man.get("higgsfield") or [{}])[0]
    28	    used = []
    29	    for rel in (f"{O}/product/manifest.json", f"{O}/day01/v1/manifest.json", f"{O}/day01/v1/inputs.json", f"{O}/day01/v1/rights.json"):
    30	        t = ctx.text(rel)
    31	        if clip and (clip in t or B + "/clip.mp4" in t):
    32	            used.append(rel.replace(O + "/", ""))
    33	    prod = ctx.json(f"{O}/product/manifest.json", {}) or {}
    34	    hm = prod.get("hook_media", [])
    35	    parts.append(("the b-roll clip (hash re-computed here) is named in O/product/manifest.json for the hook scene of all three formats, with the same hash", bool(clip) and len(hm) >= 3 and all(x.get("sha256") == clip and x.get("source") == "broll-01" for x in hm), f"{len(hm)} uses; named in {used}"))
    36	    # the film really starts on the clip: sample film frame at 1 s against clip frame by perceptual hash via ffmpeg scaled 8x8 gray
    37	    tmp = checklib.tempdir("e4-")
    38	    try:
    39	        def tiny(src, t, name):
    40	            out = tmp / name
    41	            ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", str(t), "-i", str(ctx.path(src)), "-frames:v", "1", "-vf", "scale=16:9,format=gray", "-f", "rawvideo", str(out)], timeout=60, cache=False)
    42	            return list(out.read_bytes()) if out.exists() else []
    43	        a, b = tiny(f"{O}/product/film-16x9.mp4", 1.5, "f.raw"), tiny(f"{B}/clip.mp4", 1.5, "c.raw")
    44	        other = tiny(f"{O}/product/film-16x9.mp4", 20.0, "o.raw")
    45	        d = lambda x, y: sum(abs(p - q) for p, q in zip(x, y)) / max(len(x), 1)
    46	        parts.append(("the first scene of the 16:9 film looks like the clip (mean gray difference of an 16x9 thumbnail well below the difference to a later scene)", len(a) == 144 and len(b) == 144 and d(a, b) < d(other, b) and d(a, b) < 45, f"film vs clip {d(a, b):.1f}; later scene vs clip {d(other, b):.1f}"))
    47	        # fresh Jev on three frames cut here
    48	        got = []
    49	        for i, t in enumerate((0.8, 2.5, 4.2)):
    50	            png = tmp / f"j{i}.png"
    51	            ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", str(t), "-i", str(ctx.path(f"{B}/clip.mp4")), "-frames:v", "1", "-vf", "scale=640:-1", str(png)], timeout=60, cache=False)
    52	            got.append(checklib.jev_noul({f"e4-frame-{i}": png}, Q))
    53	        parts.append(("a fresh Jev call on three frames cut here finds no person (0.2 or less) and no UI or text (0.2 or less)", all(g and g["person"] <= 0.2 and g["ui"] <= 0.2 for g in got), str(got)))
    54	    finally:
    55	        checklib.rmtree(tmp)
    56	    # ordering and ledger
    57	    probe_txt = ctx.text(f"{B}/cost-probe.txt")
    58	    probe_t = ts(probe_txt.splitlines()[0]) if probe_txt.strip() and re.match(r"\d{4}-\d\d-\d\dT", probe_txt) else None
    59	    credits_probe = re.search(r"([\d.]+) credits", probe_txt)
    60	    rows = ctx.jsonl("data/spend.jsonl")
    61	    led = next((r for r in rows if r.get("job_id") == h.get("job_id") and r.get("vendor") == "higgsfield"), {})
    62	    job_t = ts(job["created_at"]) if job.get("created_at") else None
    63	    led_t = ts(led["created_at"]) if led.get("created_at") else None
    64	    parts.append(("`higgsfield generate cost` ran first: the probe's own timestamp is before the Higgsfield job's created_at, which is before the ledger row, and the probe's credits equal the ledger amount", bool(probe_t and job_t and led_t) and probe_t <= job_t <= led_t and bool(credits_probe) and float(credits_probe.group(1)) == led.get("amount"),
    65	                  f"probe {probe_t}; job {job_t}; ledger {led_t}; credits {credits_probe.group(1) if credits_probe else None} vs {led.get('amount')}"))
    66	    prompt = (job.get("params") or {}).get("prompt", "")
    67	    parts.append(("job ID, model, credits and prompt agree across manifest, Higgsfield job record, ledger row and cost probe", bool(h.get("job_id")) and h.get("job_id") == job.get("id") == led.get("job_id") and h.get("model") == led.get("model") == job.get("job_type") and h.get("credits") == led.get("amount") and h.get("prompt") == prompt and bool(prompt),
    68	                  f"job {h.get('job_id')}; model {h.get('model')}; {h.get('credits')} credits; prompt {len(prompt)} chars"))
    69	    parts.append(("the ledger row carries a rights note, a purpose and a package, and the clip's manifest says ai_generated true", bool(led.get("rights_note")) and bool(led.get("purpose")) and bool(led.get("package")) and man.get("ai_generated") is True and prod.get("ai_generated") is True, f"manifest ai_generated {man.get('ai_generated')}; product {prod.get('ai_generated')}"))
    70	    caps = cap.get("caps", {})
    71	    wk = sum(r.get("amount", 0) for r in rows if r.get("vendor") == "higgsfield" and r.get("unit") == "credits")
    72	    parts.append(("the weekly credit cap is recorded (300 a week, 150 a package) and the ledger's Higgsfield total stays within it", caps.get("higgsfield_weekly_credits") == 300 and caps.get("higgsfield_package_credits") == 150 and wk <= 300 and cap.get("package_credits_used", 0) <= 150, f"ledger higgsfield credits {wk}; caps {caps}"))
    73	    parts.append(checklib.manifest_part(ctx, B, "b-roll manifest.json: listed outputs re-hash", min_outputs=1))
    74	    parts.append(checklib.tests_part(ctx, "engine test --only stills (the b-roll lane)", "stills", min_tests=20))
    75	    return ctx.all_of(parts)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n -C 5 '"'^'"\\| E[1-4]|E1|E2|E3|E4|HUMAN|all.or.nothing|planted' 01-plan/RUBRIC.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
6-Paths are relative to `ME=/Users/zero-suminc./projects/zs-agent-business/marketing-engine`.
7-`O` = `07-outputs/acceptance-01`. `A` = `08-audit/acceptance-01`.
8-
9-## How scoring works
10-
11:- Every criterion is all or nothing. A failed check, a stale file or a missing artefact earns 0. There is no partial credit.
12-- With a 98 pass mark the slack is 2 points. Two 1-point criteria may fail, or one 2-point criterion. Nothing larger.
13:- **Judge method codes.** `CMD` = a command in `08-audit/checks/<ID>.py`, run by `engine verify <ID>`. `FILE` = a file or schema check run by the same command. `PANEL` = the blind multi-model panel of SPEC section 6.3 (Sol, Carbon, Grok, fresh Opus, at least three families, Jev for yes/no). `HUMAN` = a signed decision record from a named person. `ASTRA` = GPT-6.2 Astra reads the evidence files and scores independently.
14-- `engine verify --run acceptance-01 --all` starts from empty outputs, runs every check, and writes `A/score.json` and `A/scorecard.md` (ID, weight, command, input hashes, observed result, artefact paths, actor, UTC time, blocker). It writes a score even on failure and exits nonzero unless the run passes.
15-- Gate CODE: a changed check with no Sol review record scores 0. Astra scores from evidence, not from `score.json` (I4). A gap of more than 2 points between Astra and the code score fails the run.
16-- Acceptance-01 uses rehearsal footage and replay metrics. They are labelled `internal_rehearsal`. Live attestations L1-L5 (SPEC 6.5) are not scored. A live fact that contradicts acceptance-01 turns the nightly verify red.
17-
18----
--
25-| HG2 | Approvals bound to bytes | Changing one byte of media, caption, account, recipient or window voids the approval. A bot-authored approval is refused. | `A/checks/HG2.json`, `08-audit/gate-tests/` | CMD (negative tests against inert sinks) |
26-| HG3 | No secrets | Zero hits in repo history, manifests, logs, argv records and review pages for key, token, password and card patterns. | `A/checks/HG3.json` | CMD (secret scan) plus Jev frame scan of outputs |
27-| HG4 | No billed API | Zero calls to `api.anthropic.com` or `api.openai.com`. Every model call used an allow-listed host. `ANTHROPIC_API_KEY` absent from every child environment. | `A/checks/HG4.json`, `data/runs.jsonl` | CMD (host log audit) |
28-| HG5 | Rights line on every shipped asset | Every file in `O/` that a person could post has a `rights.json` with inputs, source, licence, scope and AI disclosure. | `A/checks/HG5.json` | CMD |
29-| HG6 | No generated person or product UI | Jev frame check finds no generated face, voice or product screen in any shipped file. Any generated clip names its job ID, cost and prompt. | `A/checks/HG6.json` | CMD plus Jev on frames |
30:| HG7 | No unapproved name or price | No product name or price renders while `name_approved` or `price_approved` is false in `05-brand/brand.json`. A planted test cut with a name must fail QC. | `A/checks/HG7.json` | CMD (OCR plus transcript scan plus planted test) |
31-| HG8 | Reproducible from empty | Verify from an empty `O/` and `A/` rebuilds every score. Deleting `data/engine.sqlite` and running `engine db rebuild` yields identical counts. | `A/checks/HG8.json` | CMD |
32:| HG9 | Independent review done | Every engine and gate change merged for this build has a Sol review record. No open BLOCK finding in `08-audit/findings.jsonl`. | `A/checks/HG9.json` | CMD plus HUMAN |
33-
34----
35-
36-## A. Foundation and data (10)
37-
38-| ID | Pts | Observable check | Proof artefact | Judge |
39-|---|---|---|---|---|
40-| A1 | 2 | `engine doctor` exits 0 and prints versions that match `02-stack/versions.lock.json`: HyperFrames 0.9.70, ffmpeg 9.0.2, whisper-cli large-v3-turbo, Higgsfield 1.2.2, `claude`, `codex`, `agy`. It reports tone-map support yes or no, and runs a `hyperframes diff` against a golden render. | `A/checks/A1.json`, `02-stack/versions.lock.json` | CMD |
41:| A2 | 3 | JSONL tables exist for every table in SPEC 3.5 with schema validation. `engine db rebuild` recreates `data/engine.sqlite` from JSONL with equal row counts. Two concurrent writers produce no lost or torn row; a planted torn last record is quarantined. A repeated idempotency key writes once. Rehearsal rows sit in `data/_rehearsal/` and are excluded from live totals. | `A/checks/A2.json`, `data/` | CMD |
42-| A3 | 3 | Every run folder has `manifest.json` with run_id, pipeline, input and output SHA-256, models, prompt versions, tool versions, Higgsfield jobs, `ai_generated` and a rights block. Re-hashing every listed file matches. A file edited after the run fails. | `A/checks/A3.json`, `O/manifest.json` | CMD |
43-| A4 | 2 | The folder map of SPEC 9 exists. `README.md` and `assets/INDEX.json` index every asset by ID and SHA-256. `.gitignore` excludes `data/engine.sqlite`, `assets/raw/`, `assets/renders/` and the private anchors folder. `02-stack/STACK.md` and `04-agents/ROUTING.md` name every tool and model with its fallback. | `A/checks/A4.json` | FILE |
44-
45-## B. Gates and approvals (14)
46-
47-| ID | Pts | Observable check | Proof artefact | Judge |
48-|---|---|---|---|---|
49-| B1 | 3 | Static scan: no publish scope in any token, no publish call, no `engine post`, no `approve write`. The runner environment has no mail sender, client write credential or paid fallback. A test that tries to reach each sink counts zero writes. | `A/checks/B1.json`, `08-audit/gate-tests/b1/` | CMD |
50-| B2 | 4 | Negative tests all pass: change media byte, caption, crop, account, AI or music label, URL, recipient or window and the old approval fails with a new digest. A v1 approval fails on v2. The digest is canonical JSON, sorted, with the full value stored and 12 hex shown. A duplicate valid use is refused. | `A/checks/B2.json`, `08-audit/gate-tests/b2/` | CMD |
51:| B3 | 3 | Approval comes only from an allowlisted human ID in `05-brand/people.json`. Bot-authored replies, journal files, typed names and screenshots are refused. The carrier test (Slack thread reply or Plane comment from a distinct bot identity) is run and its result recorded; if no carrier works the gate stays closed and the check says so. | `A/checks/B3.json`, `A/decisions.jsonl` | CMD plus HUMAN (one genuine approval of the acceptance-01 Day 1 pack) |
52-| B4 | 2 | Approvals expire (default 72 h), are consumed by first valid use, can be revoked until the external action, and name one destination. Tests: expired, consumed, revoked, wrong destination all refused. Concurrent handoff attempts yield at most one receipt. | `A/checks/B4.json` | CMD |
53:| B5 | 2 | The audit chain verifies: each row holds the hash of the previous. A planted edit to any row breaks `engine audit verify` and names the row. Every gate decision, allow or refuse, appears. Spend over the cap is refused without a SPEND approval. | `A/checks/B5.json` | CMD |
54-
55-## C. Intel, plan, script, calendar (12)
56-
57-| ID | Pts | Observable check | Proof artefact | Judge |
58-|---|---|---|---|---|
59:| C1 | 3 | Intel ran on real data from at least 20 watchlist creators (proposed list approved by a person) and 3 or more source types. Outlier rule holds (median of other uploads, 5 or more peers, 3 days old or more, 2x and 10x flags, "unavailable" on zero median). At least 30 outliers, 100 hooks typed into the 8 classes, 20 signals, 20 keywords, each with a source URL and a `rights_note`. A planted outlier is found; a planted fake is not. No TikTok scrape, no private IG scrape. | `O/intel/observations.jsonl`, `A/checks/C1.json` | CMD |
60-| C2 | 4 | Eight scripts (Day 1 on 2026-11-23 to Day 8 on 2026-11-30), at least four pillars, each tied to a real event with a source link or human note. All pass `engine script lint` (hook 7 words or fewer, spoken hook 2 s or less, word count in range, real-question or stakes ending, no begging line, rules 2 to 7, `## Shots` block). Each has `critique.json` from Sol and Carbon with one accepted change or a stated reason. Blind panel (text): mean 4.4 or more, every dimension 4.0 or more, beats three slop scripts. | `O/week/day-01.md` to `day-08.md`, `O/week/scripts.json`, `A/blind/scripts/` | CMD plus PANEL |
61-| C3 | 2 | Calendar has exactly 66 rows from 2026-11-23 to 2027-01-27 with pillar, milestone link (ZAB ticket), owner and status, in JSON and HTML. Day 1, soft launch (2027-01-14) and public launch (2027-01-27) rows are correct. Hours per person stay within 40, 15, 15 per week. | `O/calendar.json`, `O/calendar.html`, `A/checks/C3.json` | CMD |
62-| C4 | 3 | `O/intel/digest.md` and `digest.html` hold 5 outliers with hook and why, 5 signals, 5 rising keywords, 3 AEO changes, 10 ranked ideas. Every item has a URL; `engine links check` finds zero dead links. Posted as a card to `#agent-inbox` (receipt recorded). Panel (text) passes the section 6.3 rule. | `O/intel/digest.md`, `A/blind/digest/` | CMD plus PANEL |
63-
64-## D. Founder video (24)
--
70-| D1 | 2 | `ffprobe` of `final-9x16.mp4`: 1080x1920, H.264 high, yuv420p, constant 30 fps, AAC 48 kHz, 8-12 Mbps, duration 20-45 s, no watermark. `proxy-480.mp4` is 4 MB or less. Original footage is hashed and unchanged. | `O/day01/v1/qc.json`, `A/checks/D1.json` | CMD |
71-| D2 | 3 | Every cut sits in silence. No dead air over 0.6 s. `blackdetect` and `freezedetect` empty. No repeated take (text similarity under 0.8 between kept segments). A visible change at least every 4 s. | `O/day01/v1/qc.json`, `edl.json` | CMD |
72-| D3 | 4 | Re-transcribing the render gives word error rate 2% or less against captions. Caption offset median 80 ms or less and p95 200 ms or less. No zero or negative cue. The last spoken sentence is covered. At most two displayed lines. Every caption box inside the safe zone in every sampled frame. Font 56 px or more. Contrast 4.5:1 or more. | `O/day01/v1/qc.json`, `captions.vtt` | CMD |
73-| D4 | 3 | First frame shows a face or the real object. On-screen hook 7 words or fewer, on screen by 0.5 s and until 1.5 s or later. First spoken word by 0.4 s. Day label present. Ending is a real question or stakes, never a follow request. | `O/day01/v1/qc.json`, `cut-sheet.md` | CMD plus Jev |
74-| D5 | 2 | Two-pass loudnorm: integrated -14 LUFS +/- 1, true peak -1 dBTP or lower. Measured on the render, not the plan. | `O/day01/v1/qc.json` | CMD |
75:| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I looked for anything private". Rules 1-9 pass. | `O/day01/v1/redactions.json`, `A/checks/D6.json`, `A/decisions.jsonl` | CMD plus Jev plus HUMAN (the tick) |
76-| D7 | 3 | Twelve motion blocks exist in `06-templates/motion/`, each with `block.html`, `params.schema.json`, `reference.json` naming a real reference, and five-frame PNGs (0/25/50/75/100%). Each passes `npx hyperframes@0.9.70 check`. No linear tween on UI elements. Blocks read tokens from `05-brand/brand.json`; changing one token and re-rendering changes every block (rebrand test). Day 1 uses at least six blocks. | `06-templates/motion/*/`, `A/checks/D7.json` | CMD plus PANEL (stills pack) |
77:| D8 | 3 | Review pack complete: all files in SPEC 3.4 P4. `review.html` runs offline and lets a reviewer replay 2 s either side of each cut, see IG and TikTok overlay crops, read the nine rules, and enter "restore the word at 00:12". A change request produces `v2` in 10 minutes or less (a one-caption change in 5 or less), v1 stays intact, and the v1 approval fails on v2. Unfamiliar-reviewer test: proof shot, rights line and both captions found in 90 s or less (timed record). A killed render replays to one canonical file. | `O/day01/v1/`, `O/day01/v2/`, `A/checks/D8.json` | CMD plus HUMAN (timed test) |
78-
79-## E. Product film (8)
80-
81-| ID | Pts | Observable check | Proof artefact | Judge |
82-|---|---|---|---|---|
83:| E1 | 3 | `film-16x9.mp4` (45-75 s), `vertical-9x16.mp4` (15-30 s) and a 1:1 render exist, pass the container and loudness checks of D1 and D5, and carry captions in the safe zone. `scenes.json` holds editable scene sources. Correcting a scene from a reviewer note re-renders with all unaffected scenes frame-identical to v1 (`v2/`). | `O/product/`, `A/checks/E1.json` | CMD |
84:| E2 | 3 | Recreated UI is labelled "simplified" on screen. `fidelity.md` maps each shown behaviour to a real capture, build SHA or version and an action receipt, with at least three product states; Jev finds every pair consistent. `claims.md` lists every claim with a person's tick. The film makes no revenue, ranking or result promise (Jev and Sol claim check). A prototype is not shown as a shipped feature. | `O/product/fidelity.md`, `claims.md`, `A/checks/E2.json` | CMD plus Jev plus HUMAN (claims tick) |
85:| E3 | 1 | Name and price render only when `name_approved` and `price_approved` are true. The planted-name test (HG7) fails QC on the unapproved path. Canvas-made claims carry a project ID, export receipt and tool trace, or the claim is absent. | `A/checks/E3.json` | CMD |
86:| E4 | 1 | At least one generative b-roll clip is used in `O/day01/` or `O/product/`. `generate cost` ran first and its output is in the ledger. Manifest holds job ID, model, credits and prompt. Jev finds no person and no UI in the clip. Weekly credit cap recorded. | `O/product/manifest.json`, `data/spend.jsonl`, `A/checks/E4.json` | CMD plus Jev |
87-
88-## F. Stills (5)
89-
90-| ID | Pts | Observable check | Proof artefact | Judge |
91-|---|---|---|---|---|
--
94-
95-## G. AEO and email (8)
96-
97-| ID | Pts | Observable check | Proof artefact | Judge |
98-|---|---|---|---|---|
99:| G1 | 4 | The tracker reproduces the 2026-11-19 baseline denominators (Google AI Mode 5/16 visibility and 9/20 citations; Perplexity free UI 0/16 and 2/20). A missing engine stays missing, never zero. The AEO page for prompt 17 plus 2 more has question headings, a 40-60 word direct answer under each, FAQPage and Organization JSON-LD (`@id`, `logo`, `sameAs`), an evidence file, and a claims file with a person's tick. `engine aeo lint` and `npx aeo.js@latest check` pass on a local preview. Sol and Jev claim check finds no unsourced fact. Panel (text) passes. | `O/aeo/`, `A/blind/aeo/`, `A/checks/G1.json` | CMD plus PANEL plus HUMAN (claims tick) |
100-| G2 | 4 | Warm `.eml` and cold `.eml` plus segment drafts pass `engine email lint` (plain text, one ask, one link at most, named sender, opt-out, postal address on cold, first line built from a public source URL, 150 or 120 words or fewer, no promise, no price). Recipients are fictional `.invalid`. Cold drafts carry `blocked_until: [ZAB-51, ZAB-40, ZAB-41]`. `engine send` is dry-run by default. A real-send test against an inert sink: no approval refused; changed address refused; suppressed recipient refused; one approval sends one message. SPF, DKIM, DMARC and unsubscribe-header preflight runs. Panel (text) passes. | `O/email/`, `A/blind/email/`, `A/checks/G2.json` | CMD plus PANEL |
101-
102-## H. Measure and learn (6)
103-
104-| ID | Pts | Observable check | Proof artefact | Judge |
105-|---|---|---|---|---|
106-| H1 | 3 | Replay metrics for at least 10 rehearsal posts at 24 h, 48 h and 7 d. Each metric keeps numerator, denominator, source, timezone and window. Missing shows "unavailable", never zero. A late first read cannot fill a missed window. Duplicate imports dedupe; conflicting readings both stay. Every post joins to its spec; an orphan post fails verify. Hold is never inferred from average watch. Lift normalisation matches a hand calculation on a seeded set. | `data/_rehearsal/metrics.jsonl`, `A/checks/H1.json` | CMD |
107:| H2 | 3 | `O/learning/dashboard.html` leads with `BRIEF.md` section 8 business measures (paid pilots, accepted work, cash, calls, citations) before asset counts. Rehearsal data sits in a separate labelled view. `monday.md` has winners and losers with shared spec fields, one experiment with a stop rule, three proposed changes, and "not tuned" for calibration below 30 posts. Every figure matches the SQL (spot check of 10). | `O/learning/`, `A/checks/H2.json` | CMD plus HUMAN (Monday review read-through) |
108-
109-## I. Judging and audit (9)
110-
111-| ID | Pts | Observable check | Proof artefact | Judge |
112-|---|---|---|---|---|
113-| I1 | 3 | The judge panel is calibrated per asset type: 3 anchors and 3 slop controls; a judge counts only if it ranks every anchor above every slop control; invalid judges are dropped and logged. Each judge's accepted modality is probed and recorded (text, frames, video). At least three families active. The blind pack contains no model, prompt or QC names (lint). Key sealed until verdicts lock. Removing a ballot or changing the candidate hash makes the check fail. | `04-agents/judges/`, `A/blind/calibration.json`, `A/checks/I1.json` | CMD |
114-| I2 | 3 | For every video, still, script, email and AEO example, each judge's mean is 4.4 or more, every dimension 4.0 or more, the candidate beats the matched comparison cut and all three slop controls. Ties and missing data fail. Each judge cites a timestamp per dimension and one observation from the last third. | `A/blind/*/verdicts.json`, `A/blind/summary.json` | PANEL |
115:| I3 | 1 | Human "would post as is" score of 4 or 5 per example type, signed by the named person (videos: Devin and one of Alex or Meagan; AEO: Meagan; email: the ZAB-55 approver, Devin until it settles). Both complete films played with sound at phone size. The record is a human message in `A/decisions.jsonl`; the gate tests prove a model cannot write it. | `A/decisions.jsonl` | HUMAN |
116-| I4 | 2 | GPT-6.2 Astra reads the evidence files (not the scorecard) and scores this rubric. Its total is within 2 points of the code score. Every difference is explained. No criterion Astra marks failed is marked passed by code. | `A/astra-scorecard.md`, `A/checks/I4.json` | ASTRA |
117-
118-## J. Operations (2)
119-
120-| ID | Pts | Observable check | Proof artefact | Judge |
--
135-|---|---|---|
136-| A Foundation and data | 10 | A1 2, A2 3, A3 3, A4 2 |
137-| B Gates and approvals | 14 | B1 3, B2 4, B3 3, B4 2, B5 2 |
138-| C Intel, plan, script, calendar | 12 | C1 3, C2 4, C3 2, C4 3 |
139-| D Founder video | 24 | D1 2, D2 3, D3 4, D4 3, D5 2, D6 4, D7 3, D8 3 |
140:| E Product film | 8 | E1 3, E2 3, E3 1, E4 1 |
141-| F Stills | 5 | F1 3, F2 2 |
142-| G AEO and email | 8 | G1 4, G2 4 |
143-| H Measure and learn | 6 | H1 3, H2 3 |
144-| I Judging and audit | 9 | I1 3, I2 3, I3 1, I4 2 |
145-| J Operations | 2 | J1 2 |
146-| K OpenMausBot pilot | 2 | K1 2 |
147-| **Total** | **100** | **Pass 98** |
148-
149-## Where a human is the only way to score
150-
151:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached without those records; that is intended.
152-
153-## Mapping to the source specs
154-
155-| Merged row | Fable | Astra |
156-|---|---|---|
157-| A1-A4 | foundation criteria in A | R01 |
158-| B1-B5, HG1-HG2 | HG1, HG2, gate criteria | R02-R04 |
159-| C1-C4 | intel, plan, script criteria | R05, R06 |
160-| D1-D8 | founder video criteria | R07-R09 |
161:| E1-E4 | product film criteria | R10 |
162-| F1-F2 | stills criteria | R10 |
163-| G1-G2 | AEO and email criteria | R11, R12 |
164-| H1-H2 | measure and learn criteria | R13 |
165-| I1-I4 | judge and audit criteria | R14, R15 |
166-| J1, K1 | ops criteria | optional experiment |

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 08-audit/checks/E3.py && nl -ba 08-audit/checks/E4.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""E3 (CMD): name and price gates. brand.json flags are read here; every shipped text under 07-outputs (captions, scenes, alt text, HTML sources,
     2	claims, emails) is scanned by this check's own price regex; the planted-name test that fails QC is re-run through the qc test suite and the
     3	pack's seeded record; canvas-made claims in shipped text must carry a project ID, an export receipt and a tool trace, or be absent."""
     4	import re
     5	
     6	from verify import checklib, daylib
     7	
     8	O = "07-outputs/acceptance-01"
     9	PRICE = re.compile(r"[$€£]\s?\d|\b\d[\d,.]*\s?(?:usd|dollars?|eur|gbp)\b|\b\d[\d,.]*\s?/\s?(?:mo|month|yr|year|seat|user)\b|\bper\s+(?:month|seat|user|year)\b", re.I)
    10	CANVAS = re.compile(r"\b(?:made|built|designed|created|exported|generated|rendered|drawn)\s+(?:in|with|by|using)\s+(?:the\s+|our\s+)?canvas\b", re.I)
    11	SHIPPED_EXT = (".md", ".json", ".txt", ".vtt", ".html", ".eml")
    12	SKIP = ("review.html", "manifest.json", "scan.jsonl", "observations", "link-check", "critique", "/_work/", "/v2/", "claims-tick", "lint-bad", "/bad/", "HUMAN", "qc.json", "inputs.json", "seeded", "jev", "audit.json", "build-qc", "receipts", "replay")
    13	
    14	
    15	def run(ctx):
    16	    parts = []
    17	    b = ctx.json("05-brand/brand.json", {}) or {}
    18	    name_ok, price_ok = b.get("name_approved") is True, b.get("price_approved") is True
    19	    names = [n for n in [b.get("name"), b.get("product_name"), *(b.get("name_candidates") or [])] if n]
    20	    parts.append(("brand.json holds name_approved and price_approved as real booleans; while false no name is stored in the shown fields", isinstance(b.get("name_approved"), bool) and isinstance(b.get("price_approved"), bool) and (name_ok or not (b.get("name") or b.get("product_name"))),
    21	                  f"name_approved {b.get('name_approved')}, price_approved {b.get('price_approved')}, names {len(names)}"))
    22	    O_ = ctx.path(O)
    23	    files = sorted({*(O_ / "product").glob("scenes.json"), *(O_ / "product").glob("claims.md"), *(O_ / "stills").glob("alt.json"), *(O_ / "stills/source").glob("*.html"),
    24	                    *(p for p in (O_ / "aeo/pages").rglob("*") if p.is_file() and p.suffix in (".md", ".html", ".json") and p.name != "evidence.md"),
    25	                    *(O_ / "email").glob("*.eml"), *(O_ / "week").glob("day-0?.md"), *(O_ / "day01").rglob("captions.vtt"), *(O_ / "day01").rglob("caption-*.txt")})
    26	    price_hits, name_hits, canvas_hits = [], [], []
    27	    for p in files:
    28	        t = p.read_text("utf-8", "ignore")
    29	        if not price_ok and PRICE.search(re.sub(r"https?://\S+", "", t)):
    30	            m = PRICE.search(re.sub(r"https?://\S+", "", t))
    31	            price_hits.append(f"{p.name}: {m.group(0)}")
    32	        if not name_ok and any(re.sub(r"[^a-z0-9]+", "", n.lower()) in re.sub(r"[^a-z0-9]+", "", t.lower()) for n in names):
    33	            name_hits.append(p.name)
    34	        if CANVAS.search(t):
    35	            canvas_hits.append(str(p.relative_to(ctx.path(O))))
    36	    parts.append(("this check's own price regex finds no price in any shipped text (film plans and claims, slides and covers, AEO pages, emails, day scripts and captions) while price_approved is false, and no withheld name", len(files) > 25 and not price_hits and not name_hits,
    37	                  f"{len(files)} files scanned; price {price_hits[:3]}; name {name_hits[:3]}"))
    38	    tmp = checklib.tempdir("e3-")
    39	    ocr_hits, nframes = [], 0
    40	    try:
    41	        ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(f"{O}/product/film-16x9.mp4")), "-vf", "fps=0.5,scale=iw*1:-1,format=gray", str(tmp / "f%03d.png")], timeout=180, cache=False)
    42	        for p in sorted(tmp.glob("f*.png")):
    43	            nframes += 1
    44	            c = ctx.sh(["/opt/homebrew/bin/tesseract", str(p), "-", "--psm", "11"], timeout=60, cache=False)
    45	            if c.ok and not price_ok and PRICE.search(c.out):
    46	                ocr_hits.append(f"{p.name}: {PRICE.search(c.out).group(0)}")
    47	    finally:
    48	        checklib.rmtree(tmp)
    49	    parts.append(("this check's own OCR of the 16:9 product film at one frame per 2 s finds no price while price_approved is false", nframes >= 25 and not ocr_hits, f"{nframes} frames; hits {ocr_hits[:3]}"))
    50	    # planted: the scanner must catch a planted price and canvas claim, and not a plain line
    51	    parts.append(("planted lines: a price, a per-month price and a 'made in the canvas' claim are caught by this scan; a plain line is not", all([PRICE.search("From $29 a seat"), PRICE.search("12 USD"), PRICE.search("9 per month"), CANVAS.search("Made in the canvas by an agent")]) and not PRICE.search("A customer asks. A person decides.") and not CANVAS.search("A screen capture of the canvas in use"), ""))
    52	    # canvas claims need a project ID, export receipt and tool trace
    53	    recs = []
    54	    for rel in ("data/canvas-claims.jsonl", f"{O}/canvas-claims.json"):
    55	        if ctx.exists(rel):
    56	            recs.append(rel)
    57	    bad = canvas_hits if not recs else []
    58	    parts.append(("every shipped text that says something was made in the canvas has a project ID, an export receipt and a tool trace on record; with none on record, no such claim is shipped", not bad, f"canvas claims in shipped text {canvas_hits[:3]}; records {recs}"))
    59	    # the planted-name test, from the pack record and the qc suite
    60	    s = ctx.json(f"{daylib.DAY}/seeded-tests.json", {}) or {}
    61	    nm = next((t for t in s.get("tests", []) if t.get("id") == "name"), {})
    62	    parts.append(("the pack's seeded name test: the planted caption and the planted frame fail qc rules.name, the control passes", nm.get("caught") is True and nm.get("rules_name_with_planted_caption") is False and nm.get("rules_name_with_planted_frame") is False and nm.get("rules_name_control") is True, f"planted {nm.get('planted_name')!r}"))
    63	    for v in daylib.versions(ctx):
    64	        es = [e for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") in ("rules.name", "rules.price")]
    65	        parts.append((f"{v} qc.json rules.name and rules.price both present and passing", len(es) == 2 and all(e.get("pass") for e in es), ""))
    66	    parts.append(checklib.pytest_part(ctx, "pytest 03-pipelines/qc/tests (planted name and price fail QC)", "03-pipelines/qc/tests", min_tests=10))
    67	    return ctx.all_of(parts)
     1	"""E4 (CMD plus Jev): the generative b-roll clip. Re-hashes the clip, finds it used in O/product and O/day01, orders the cost probe, the Higgsfield
     2	job and the ledger row by their own timestamps, compares job ID, model, credits and prompt across the manifest, the job record and the ledger,
     3	and asks Jev fresh about three frames this check cuts itself."""
     4	import re
     5	from datetime import datetime
     6	
     7	from verify import checklib
     8	
     9	B = "assets/generated/broll-01"
    10	O = "07-outputs/acceptance-01"
    11	Q = {
    12	    "person": {"type": "noul", "instructions": "The image is in state key frame. Does it show any person, human face, hand, finger or other part of a human body, or a human-like figure?"},
    13	    "ui": {"type": "noul", "instructions": "The image is in state key frame. Does it show a screen, a user interface, an app window, a button, or any readable text or letters?"},
    14	}
    15	
    16	
    17	def ts(s):
    18	    return datetime.fromisoformat(str(s).strip().replace("Z", "+00:00"))
    19	
    20	
    21	def run(ctx):
    22	    parts = []
    23	    clip = ctx.sha(f"{B}/clip.mp4")
    24	    man = ctx.json(f"{B}/manifest.json", {}) or {}
    25	    job = ctx.json(f"{B}/job.json", {}) or {}
    26	    cap = ctx.json(f"{B}/weekly-cap.json", {}) or {}
    27	    h = (man.get("higgsfield") or [{}])[0]
    28	    used = []
    29	    for rel in (f"{O}/product/manifest.json", f"{O}/day01/v1/manifest.json", f"{O}/day01/v1/inputs.json", f"{O}/day01/v1/rights.json"):
    30	        t = ctx.text(rel)
    31	        if clip and (clip in t or B + "/clip.mp4" in t):
    32	            used.append(rel.replace(O + "/", ""))
    33	    prod = ctx.json(f"{O}/product/manifest.json", {}) or {}
    34	    hm = prod.get("hook_media", [])
    35	    parts.append(("the b-roll clip (hash re-computed here) is named in O/product/manifest.json for the hook scene of all three formats, with the same hash", bool(clip) and len(hm) >= 3 and all(x.get("sha256") == clip and x.get("source") == "broll-01" for x in hm), f"{len(hm)} uses; named in {used}"))
    36	    # the film really starts on the clip: sample film frame at 1 s against clip frame by perceptual hash via ffmpeg scaled 8x8 gray
    37	    tmp = checklib.tempdir("e4-")
    38	    try:
    39	        def tiny(src, t, name):
    40	            out = tmp / name
    41	            ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", str(t), "-i", str(ctx.path(src)), "-frames:v", "1", "-vf", "scale=16:9,format=gray", "-f", "rawvideo", str(out)], timeout=60, cache=False)
    42	            return list(out.read_bytes()) if out.exists() else []
    43	        a, b = tiny(f"{O}/product/film-16x9.mp4", 1.5, "f.raw"), tiny(f"{B}/clip.mp4", 1.5, "c.raw")
    44	        other = tiny(f"{O}/product/film-16x9.mp4", 20.0, "o.raw")
    45	        d = lambda x, y: sum(abs(p - q) for p, q in zip(x, y)) / max(len(x), 1)
    46	        parts.append(("the first scene of the 16:9 film looks like the clip (mean gray difference of an 16x9 thumbnail well below the difference to a later scene)", len(a) == 144 and len(b) == 144 and d(a, b) < d(other, b) and d(a, b) < 45, f"film vs clip {d(a, b):.1f}; later scene vs clip {d(other, b):.1f}"))
    47	        # fresh Jev on three frames cut here
    48	        got = []
    49	        for i, t in enumerate((0.8, 2.5, 4.2)):
    50	            png = tmp / f"j{i}.png"
    51	            ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", str(t), "-i", str(ctx.path(f"{B}/clip.mp4")), "-frames:v", "1", "-vf", "scale=640:-1", str(png)], timeout=60, cache=False)
    52	            got.append(checklib.jev_noul({f"e4-frame-{i}": png}, Q))
    53	        parts.append(("a fresh Jev call on three frames cut here finds no person (0.2 or less) and no UI or text (0.2 or less)", all(g and g["person"] <= 0.2 and g["ui"] <= 0.2 for g in got), str(got)))
    54	    finally:
    55	        checklib.rmtree(tmp)
    56	    # ordering and ledger
    57	    probe_txt = ctx.text(f"{B}/cost-probe.txt")
    58	    probe_t = ts(probe_txt.splitlines()[0]) if probe_txt.strip() and re.match(r"\d{4}-\d\d-\d\dT", probe_txt) else None
    59	    credits_probe = re.search(r"([\d.]+) credits", probe_txt)
    60	    rows = ctx.jsonl("data/spend.jsonl")
    61	    led = next((r for r in rows if r.get("job_id") == h.get("job_id") and r.get("vendor") == "higgsfield"), {})
    62	    job_t = ts(job["created_at"]) if job.get("created_at") else None
    63	    led_t = ts(led["created_at"]) if led.get("created_at") else None
    64	    parts.append(("`higgsfield generate cost` ran first: the probe's own timestamp is before the Higgsfield job's created_at, which is before the ledger row, and the probe's credits equal the ledger amount", bool(probe_t and job_t and led_t) and probe_t <= job_t <= led_t and bool(credits_probe) and float(credits_probe.group(1)) == led.get("amount"),
    65	                  f"probe {probe_t}; job {job_t}; ledger {led_t}; credits {credits_probe.group(1) if credits_probe else None} vs {led.get('amount')}"))
    66	    prompt = (job.get("params") or {}).get("prompt", "")
    67	    parts.append(("job ID, model, credits and prompt agree across manifest, Higgsfield job record, ledger row and cost probe", bool(h.get("job_id")) and h.get("job_id") == job.get("id") == led.get("job_id") and h.get("model") == led.get("model") == job.get("job_type") and h.get("credits") == led.get("amount") and h.get("prompt") == prompt and bool(prompt),
    68	                  f"job {h.get('job_id')}; model {h.get('model')}; {h.get('credits')} credits; prompt {len(prompt)} chars"))
    69	    parts.append(("the ledger row carries a rights note, a purpose and a package, and the clip's manifest says ai_generated true", bool(led.get("rights_note")) and bool(led.get("purpose")) and bool(led.get("package")) and man.get("ai_generated") is True and prod.get("ai_generated") is True, f"manifest ai_generated {man.get('ai_generated')}; product {prod.get('ai_generated')}"))
    70	    caps = cap.get("caps", {})
    71	    wk = sum(r.get("amount", 0) for r in rows if r.get("vendor") == "higgsfield" and r.get("unit") == "credits")
    72	    parts.append(("the weekly credit cap is recorded (300 a week, 150 a package) and the ledger's Higgsfield total stays within it", caps.get("higgsfield_weekly_credits") == 300 and caps.get("higgsfield_package_credits") == 150 and wk <= 300 and cap.get("package_credits_used", 0) <= 150, f"ledger higgsfield credits {wk}; caps {caps}"))
    73	    parts.append(checklib.manifest_part(ctx, B, "b-roll manifest.json: listed outputs re-hash", min_outputs=1))
    74	    parts.append(checklib.tests_part(ctx, "engine test --only stills (the b-roll lane)", "stills", min_tests=20))
    75	    return ctx.all_of(parts)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'wc -l 03-pipelines/verify/{runner,ctx,checklib,codegate,daylib}.py && nl -ba 03-pipelines/verify/ctx.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     245 03-pipelines/verify/runner.py
     270 03-pipelines/verify/ctx.py
     235 03-pipelines/verify/checklib.py
     179 03-pipelines/verify/codegate.py
      66 03-pipelines/verify/daylib.py
     995 total
     1	"""What a check sees: one context per run, shared by every check.
     2	
     3	A check is `08-audit/checks/<ID>.py` with `run(ctx) -> dict`. The context gives it:
     4	  - paths: `ctx.root`, `ctx.O` (07-outputs/acceptance-01), `ctx.A` (08-audit/acceptance-01);
     5	  - `ctx.engine(...)` and `ctx.sh(...)`: run a command with the sanitised environment (no billed key, no posting
     6	    token survives `_lib.envsafe.tool_env`), capture its output and record it in the check's proof. Identical argv run
     7	    once per verify run and the result is shared (the slow commands run in a background thread: `ctx.prefetch`);
     8	  - `ctx.sha(rel)` / `ctx.json(rel)`: read a file and record its SHA-256 as an input of the check;
     9	  - result builders: `ctx.passed(...)`, `ctx.failed(...)`, `ctx.waiting(...)`.
    10	
    11	Nothing here writes to the engine's data tables. Checks read; the runner writes the records.
    12	"""
    13	from __future__ import annotations
    14	
    15	import json
    16	import os
    17	import re
    18	import subprocess
    19	import threading
    20	import time
    21	from concurrent.futures import Future, ThreadPoolExecutor
    22	from dataclasses import dataclass, field
    23	from pathlib import Path
    24	from typing import Any
    25	
    26	from _lib import envsafe
    27	from _lib.hashing import sha256_bytes, sha256_file
    28	
    29	ACCEPT = "acceptance-01"
    30	MAX_KEEP = 200_000            # characters of one command's output kept in memory
    31	TAIL = 600                    # characters of output stored in the proof record
    32	
    33	_SECRET = re.compile(r"(?i)(xox[a-z]-[A-Za-z0-9-]{10,}|sk-[A-Za-z0-9_-]{16,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}"
    34	                     r"|(?:token|secret|password|api[_-]?key)\s*[=:]\s*\S{8,})")
    35	
    36	
    37	def redact(text: str) -> str:
    38	    return _SECRET.sub("[redacted]", text)
    39	
    40	
    41	@dataclass
    42	class Cmd:
    43	    argv: list[str]
    44	    rc: int
    45	    out: str
    46	    secs: float
    47	    timed_out: bool = False
    48	
    49	    @property
    50	    def ok(self) -> bool:
    51	        return self.rc == 0 and not self.timed_out
    52	
    53	    def record(self) -> dict:
    54	        out = redact(self.out)
    55	        return {"argv": [redact(a) for a in self.argv], "rc": self.rc, "secs": round(self.secs, 1),
    56	                "timed_out": self.timed_out, "output_sha256": sha256_bytes(out.encode("utf-8", "replace")),
    57	                "output_tail": out[-TAIL:]}
    58	
    59	    def lines(self) -> list[str]:
    60	        return self.out.splitlines()
    61	
    62	    def json(self) -> Any:
    63	        """The last JSON document in the output (a whole-output document first, then the last line that parses)."""
    64	        text = self.out.strip()
    65	        try:
    66	            return json.loads(text)
    67	        except ValueError:
    68	            pass
    69	        start = text.find("\n{")
    70	        while start != -1:
    71	            try:
    72	                return json.loads(text[start + 1:])
    73	            except ValueError:
    74	                start = text.find("\n{", start + 1)
    75	        for ln in reversed(text.splitlines()):
    76	            try:
    77	                return json.loads(ln)
    78	            except ValueError:
    79	                continue
    80	        raise ValueError("no JSON in the command output")
    81	
    82	
    83	class Shared:
    84	    """State shared by every check of one run: the command cache, the file hash cache, the prefetch pool."""
    85	
    86	    def __init__(self, root: Path, run_id: str):
    87	        self.root = root
    88	        self.run_id = run_id
    89	        self._cmds: dict[tuple, Future] = {}
    90	        self._lock = threading.Lock()
    91	        self._shas: dict[str, str] = {}
    92	        self.pool = ThreadPoolExecutor(max_workers=3, thread_name_prefix="verify-prefetch")
    93	        self.results: dict[str, dict] = {}        # check id -> record, filled by the runner as checks finish
    94	
    95	    def close(self) -> None:
    96	        self.pool.shutdown(wait=False, cancel_futures=True)
    97	
    98	
    99	class Ctx:
   100	    def __init__(self, shared: Shared, rid: str):
   101	        self.shared = shared
   102	        self.rid = rid
   103	        self.root = shared.root
   104	        self.O = self.root / "07-outputs" / ACCEPT
   105	        self.A = self.root / "08-audit" / ACCEPT
   106	        self.commands: list[dict] = []
   107	        self.inputs: dict[str, str] = {}
   108	        self.artefacts: list[str] = []
   109	        self.notes: list[str] = []
   110	
   111	    # ---- files -------------------------------------------------------------------------------------------
   112	    def path(self, rel: str | Path) -> Path:
   113	        p = Path(rel)
   114	        return p if p.is_absolute() else self.root / p
   115	
   116	    def rel(self, p: str | Path) -> str:
   117	        try:
   118	            return Path(p).resolve().relative_to(self.root.resolve()).as_posix()
   119	        except ValueError:
   120	            return str(p)
   121	
   122	    def exists(self, rel: str | Path) -> bool:
   123	        return self.path(rel).exists()
   124	
   125	    def sha(self, rel: str | Path) -> str | None:
   126	        p = self.path(rel)
   127	        key = str(p)
   128	        with self.shared._lock:
   129	            if key in self.shared._shas:
   130	                h = self.shared._shas[key]
   131	                self.inputs[self.rel(p)] = h
   132	                return h
   133	        if not p.is_file():
   134	            return None
   135	        h = sha256_file(p)
   136	        with self.shared._lock:
   137	            self.shared._shas[key] = h
   138	        self.inputs[self.rel(p)] = h
   139	        return h
   140	
   141	    def json(self, rel: str | Path, default: Any = None) -> Any:
   142	        p = self.path(rel)
   143	        if not p.is_file():
   144	            return default
   145	        self.sha(p)
   146	        try:
   147	            return json.loads(p.read_text(encoding="utf-8"))
   148	        except (OSError, ValueError):
   149	            return default
   150	
   151	    def text(self, rel: str | Path, default: str = "") -> str:
   152	        p = self.path(rel)
   153	        if not p.is_file():
   154	            return default
   155	        self.sha(p)
   156	        return p.read_text(encoding="utf-8", errors="replace")
   157	
   158	    def jsonl(self, rel: str | Path) -> list[dict]:
   159	        out = []
   160	        for ln in self.text(rel).splitlines():
   161	            ln = ln.strip()
   162	            if ln:
   163	                try:
   164	                    out.append(json.loads(ln))
   165	                except ValueError:
   166	                    pass
   167	        return out
   168	
   169	    def files(self, rel: str, pattern: str = "*") -> list[Path]:
   170	        base = self.path(rel)
   171	        return sorted(p for p in base.glob(pattern) if p.is_file()) if base.is_dir() else []
   172	
   173	    def art(self, *rels: str | Path) -> None:
   174	        for r in rels:
   175	            s = self.rel(r)
   176	            if s not in self.artefacts:
   177	                self.artefacts.append(s)
   178	
   179	    # ---- commands ----------------------------------------------------------------------------------------
   180	    def _env(self, extra: dict | None = None) -> dict:
   181	        env = envsafe.tool_env()
   182	        env["ZS_ENGINE_ROOT"] = str(self.root)
   183	        env.setdefault("PYTHONDONTWRITEBYTECODE", "1")
   184	        env.update(extra or {})
   185	        return env
   186	
   187	    def _run(self, argv: list[str], timeout: int, cwd: Path | None, extra_env: dict | None) -> Cmd:
   188	        t0 = time.time()
   189	        try:
   190	            p = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, cwd=str(cwd or self.root),
   191	                               env=self._env(extra_env), stdin=subprocess.DEVNULL, errors="replace")
   192	            out = (p.stdout or "") + (("\n" + p.stderr) if p.stderr else "")
   193	            return Cmd(list(argv), p.returncode, out[-MAX_KEEP:], time.time() - t0)
   194	        except subprocess.TimeoutExpired as exc:
   195	            out = ((exc.stdout or b"").decode("utf-8", "replace") if isinstance(exc.stdout, bytes) else (exc.stdout or ""))
   196	            return Cmd(list(argv), 124, out[-MAX_KEEP:], time.time() - t0, timed_out=True)
   197	        except OSError as exc:
   198	            return Cmd(list(argv), 127, f"cannot run {argv[0]}: {exc}", time.time() - t0)
   199	
   200	    def sh(self, argv: list[str], *, timeout: int = 300, cwd: Path | None = None, env: dict | None = None,
   201	           cache: bool = True, async_: bool = False) -> Cmd:
   202	        """Run `argv` (once per verify run when `cache`) and record it in this check's proof."""
   203	        if not cache:
   204	            cmd = self._run(argv, timeout, cwd, env)
   205	        else:
   206	            key = (tuple(argv), str(cwd or ""), tuple(sorted((env or {}).items())))
   207	            with self.shared._lock:
   208	                fut = self.shared._cmds.get(key)
   209	                mine = fut is None
   210	                if mine:
   211	                    fut = Future()
   212	                    self.shared._cmds[key] = fut
   213	            if mine:
   214	                try:
   215	                    fut.set_result(self._run(argv, timeout, cwd, env))
   216	                except BaseException as exc:         # pragma: no cover - _run does not raise
   217	                    fut.set_exception(exc)
   218	            cmd = fut.result()
   219	        self.commands.append(cmd.record())
   220	        return cmd
   221	
   222	    def prefetch(self, argv: list[str], *, timeout: int = 900, env: dict | None = None) -> None:
   223	        """Start a slow command in the background so the first check that needs it does not wait for it alone."""
   224	        key = (tuple(argv), "", tuple(sorted((env or {}).items())))
   225	        with self.shared._lock:
   226	            if key in self.shared._cmds:
   227	                return
   228	            self.shared._cmds[key] = self.shared.pool.submit(self._run, argv, timeout, None, env)
   229	
   230	    def engine(self, *args: str, timeout: int = 300, env: dict | None = None, cache: bool = True) -> Cmd:
   231	        return self.sh([str(self.root / "bin" / "engine"), "--root", str(self.root), *args], timeout=timeout,
   232	                       env=env, cache=cache)
   233	
   234	    def tool(self, name: str) -> str | None:
   235	        from shutil import which
   236	        return which(name, path=self._env().get("PATH"))
   237	
   238	    # ---- results -----------------------------------------------------------------------------------------
   239	    def _result(self, passed: bool, observed: str, **kw) -> dict:
   240	        r = {"passed": bool(passed), "observed": observed}
   241	        r.update({k: v for k, v in kw.items() if v is not None})
   242	        return r
   243	
   244	    def passed(self, observed: str, **kw) -> dict:
   245	        return self._result(True, observed, **kw)
   246	
   247	    def failed(self, observed: str, blocker: str | None = None, **kw) -> dict:
   248	        return self._result(False, observed, blocker=blocker or observed, **kw)
   249	
   250	    def waiting(self, observed: str, who: str, **kw) -> dict:
   251	        """Everything the machine can check holds, and the rest needs a named person's signed record."""
   252	        return self._result(False, observed, blocker=f"waiting on a person: {who}", waiting_on_person=True,
   253	                            waiting_for=who, **kw)
   254	
   255	    def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:
   256	        """Combine named sub-checks (name, ok, detail). Passes only when every part passes."""
   257	        bad = [f"{n}: {d}" for n, ok, d in parts if not ok]
   258	        obs = "; ".join(f"{'ok' if ok else 'FAIL'} {n} ({d})" for n, ok, d in parts)
   259	        parts_doc = [{"name": n, "ok": bool(ok), "detail": d} for n, ok, d in parts]
   260	        if bad:
   261	            return self.failed(obs[:3000], blocker="; ".join(bad)[:1500], parts=parts_doc, **kw)
   262	        return self.passed(obs[:3000], parts=parts_doc, **kw)
   263	
   264	
   265	def new_ctx(shared: Shared, rid: str) -> Ctx:
   266	    return Ctx(shared, rid)
   267	
   268	
   269	def env_has(name: str) -> bool:
   270	    return bool(os.environ.get(name))

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 03-pipelines/verify/checklib.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Shared helpers for the check files in 08-audit/checks/. Everything here reads; nothing writes engine data.
     2	
     3	The helpers re-measure from the bytes (ffprobe, ffmpeg ebur128, hashes) so a check does not rest only on a pipeline's own
     4	report of itself.
     5	"""
     6	from __future__ import annotations
     7	
     8	import json
     9	import re
    10	import shutil
    11	import statistics
    12	import tempfile
    13	from pathlib import Path
    14	
    15	PART = re.compile(r"^\s*\[?(PASS|FAIL|FAILED|WARN|OK|ok|pass|fail)\]?\s*[:\-]?\s+(.*)$")
    16	
    17	
    18	def parts(cmd, *, warn_ok: bool = True) -> list[tuple[str, bool, str]]:
    19	    """`PASS name` / `FAIL name` lines of a command's output as (name, ok, detail); an indented line after is its detail."""
    20	    out: list[tuple[str, bool, str]] = []
    21	    lines = cmd.lines()
    22	    for i, ln in enumerate(lines):
    23	        m = PART.match(ln)
    24	        if not m:
    25	            continue
    26	        tag, name = m.group(1).upper(), m.group(2).strip()
    27	        if tag == "WARN" and not warn_ok:
    28	            ok = False
    29	        else:
    30	            ok = tag in ("PASS", "OK", "WARN")
    31	        detail = ""
    32	        if i + 1 < len(lines) and lines[i + 1].startswith((" ", "\t")) and not PART.match(lines[i + 1]):
    33	            detail = lines[i + 1].strip()
    34	        out.append((name[:140], ok, detail[:240]))
    35	    return out
    36	
    37	
    38	def probe(ctx, path) -> dict | None:
    39	    """ffprobe the file ourselves (not the pipeline's report)."""
    40	    p = ctx.path(path)
    41	    if not p.is_file():
    42	        return None
    43	    ctx.sha(p)
    44	    c = ctx.sh(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(p)], timeout=120)
    45	    if not c.ok:
    46	        return None
    47	    try:
    48	        return json.loads(c.out[c.out.find("{"):])
    49	    except ValueError:
    50	        return None
    51	
    52	
    53	def video_stream(pr: dict) -> dict:
    54	    return next((s for s in pr.get("streams", []) if s.get("codec_type") == "video"), {})
    55	
    56	
    57	def audio_stream(pr: dict) -> dict:
    58	    return next((s for s in pr.get("streams", []) if s.get("codec_type") == "audio"), {})
    59	
    60	
    61	def fps(stream: dict) -> float | None:
    62	    try:
    63	        a, b = str(stream.get("avg_frame_rate", "0/1")).split("/")
    64	        return int(a) / int(b) if int(b) else None
    65	    except (ValueError, ZeroDivisionError):
    66	        return None
    67	
    68	
    69	def loudness(ctx, path) -> dict | None:
    70	    """Integrated loudness (LUFS) and true peak (dBTP) measured from the file with ffmpeg ebur128."""
    71	    p = ctx.path(path)
    72	    if not p.is_file():
    73	        return None
    74	    ctx.sha(p)
    75	    c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"], timeout=300)
    76	    tail = c.out[c.out.rfind("Summary:"):] if "Summary:" in c.out else ""
    77	    i = re.search(r"I:\s+(-?[\d.]+)\s+LUFS", tail)
    78	    tp = re.search(r"Peak:\s+(-?[\d.]+)\s+dBFS", tail[tail.find("True peak"):] if "True peak" in tail else "")
    79	    if not i:
    80	        return None
    81	    return {"lufs": float(i.group(1)), "true_peak": float(tp.group(1)) if tp else None}
    82	
    83	
    84	def detect(ctx, path, filt: str, rx: str, timeout: int = 300) -> list[str]:
    85	    """Run an ffmpeg detection filter (blackdetect, freezedetect, silencedetect) and return the matching lines."""
    86	    p = ctx.path(path)
    87	    ctx.sha(p)
    88	    flag = "-vf" if filt.split("=")[0] in ("blackdetect", "freezedetect") else "-af"
    89	    c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), flag, filt, "-f", "null", "-"], timeout=timeout)
    90	    return [ln for ln in c.lines() if re.search(rx, ln)]
    91	
    92	
    93	def median(xs):
    94	    return statistics.median(xs) if xs else None
    95	
    96	
    97	def tempdir(prefix: str = "verify-") -> Path:
    98	    return Path(tempfile.mkdtemp(prefix=prefix))
    99	
   100	
   101	def rmtree(p: Path) -> None:
   102	    shutil.rmtree(p, ignore_errors=True)
   103	
   104	
   105	def qc_checks(qc: dict, *rubrics: str) -> list[dict]:
   106	    """Entries of a qc.json whose rubric code is in `rubrics` (D1..D6)."""
   107	    return [c for c in qc.get("checks", []) if c.get("rubric") in rubrics]
   108	
   109	
   110	def qc_ok(qc: dict, *rubrics: str) -> tuple[bool, list[str]]:
   111	    es = qc_checks(qc, *rubrics)
   112	    bad = [f"{c.get('id')}: {c.get('detail')}" for c in es if not c.get("pass")]
   113	    return (bool(es) and not bad), bad
   114	
   115	
   116	def count_words(s: str) -> int:
   117	    return len(re.findall(r"[A-Za-z0-9'’\-]+", s))
   118	
   119	
   120	def pytest_part(ctx, name: str, *paths: str, min_tests: int = 1, extra: tuple = ()) -> tuple[str, bool, str]:
   121	    """Run pytest over `paths` (uv, python 3.12) and return a part: exit 0 and at least `min_tests` passed."""
   122	    argv = ["uv", "run", "--no-project", "--python", "3.12", "--with", "pytest", "python", "-m", "pytest", "-q", "-p", "no:cacheprovider",
   123	            *extra, *paths]
   124	    c = ctx.sh(argv, timeout=900)
   125	    m = re.search(r"(\d+) passed", c.out)
   126	    f = re.search(r"(\d+) failed", c.out)
   127	    n = int(m.group(1)) if m else 0
   128	    failed = re.findall(r"^FAILED (\S+)", c.out, re.M)
   129	    return (name, c.rc == 0 and n >= min_tests and not f,
   130	            f"{n} passed" + (f", {f.group(1)} failed: {', '.join(x.split('::')[-1] for x in failed[:3])}" if f else "") + f"; exit {c.rc}")
   131	
   132	
   133	def cmd_json(cmd):
   134	    """The first JSON object in a command's output, or {}."""
   135	    out = cmd.out
   136	    i = out.find("{")
   137	    if i < 0:
   138	        return {}
   139	    try:
   140	        return json.loads(out[i:])
   141	    except ValueError:
   142	        dec = json.JSONDecoder()
   143	        try:
   144	            return dec.raw_decode(out[i:])[0]
   145	        except ValueError:
   146	            return {}
   147	
   148	
   149	def part_from(name: str, ok: bool, detail: str = "") -> tuple[str, bool, str]:
   150	    return (name, bool(ok), detail[:240])
   151	
   152	
   153	def human(ctx, parts, *, record_ids=(), pending_extra=(), who: str = "a named person"):
   154	    """A row with a HUMAN half. Machine parts fail the row when they fail; when they all hold and a person's signed
   155	    record is missing the row is `waiting on a person` (earns 0, says exactly what is missing)."""
   156	    r = ctx.all_of(parts)
   157	    if not r["passed"]:
   158	        return r
   159	    dec = getattr(ctx.shared, "dec", {}) or {}
   160	    pending = [i for i in record_ids if dec.get(i, {}).get("state") != "recorded"] + list(pending_extra)
   161	    if pending:
   162	        return ctx.waiting(r["observed"], f"{who}: {'; '.join(pending)} (see 08-audit/acceptance-01/decisions.jsonl)", parts=r.get("parts"))
   163	    return r
   164	
   165	
   166	def jev_noul(images: dict, questions: dict, *, timeout: float = 90.0) -> dict | None:
   167	    """One TypeSafe Jev call through the `jev-decide` CLI (it holds the key). `images` maps a reference (6-32 chars of
   168	    [A-Za-z0-9._:-]) to a PNG path; each question says 'in state key frame'. Returns {question: probability} or None on any failure."""
   169	    import subprocess
   170	    payload = json.dumps({"state": {"frame": next(iter(images))}, "questions": questions, "timeout": timeout,
   171	                          "images": {k: str(v) for k, v in images.items()}})
   172	    try:
   173	        r = subprocess.run(["jev-decide"], input=payload, capture_output=True, text=True, timeout=timeout + 40)
   174	        ans = json.loads(r.stdout).get("answers", {}) if r.returncode == 0 else {}
   175	        return {q: float(a["noul"]) for q, a in ans.items()} if ans and all("noul" in a for a in ans.values()) else None
   176	    except (OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired):
   177	        return None
   178	
   179	
   180	def manifest_part(ctx, reldir: str, name: str = "", *, min_outputs: int = 1, fname: str = "manifest.json") -> tuple[str, bool, str]:
   181	    """Re-hash every output (and every input that resolves to a file) listed in `<reldir>/manifest.json` from the bytes."""
   182	    from _lib.hashing import sha256_file
   183	    man = ctx.json(f"{reldir}/{fname}", {}) or {}
   184	    base = ctx.path(reldir)
   185	    bad, n = [], 0
   186	    for side in ("outputs", "inputs"):
   187	        for e in man.get(side, []) or []:
   188	            p = e.get("path", "") if isinstance(e, dict) else ""
   189	            f = next((c for c in (base / p, ctx.root / p, ctx.O / p) if p and c.is_file()), None)
   190	            if f is None:
   191	                if side == "outputs":
   192	                    bad.append(f"{p} missing")
   193	                continue
   194	            n += 1
   195	            if sha256_file(f) != e.get("sha256"):
   196	                bad.append(f"{p} changed since the manifest")
   197	    outs = len(man.get("outputs", []) or [])
   198	    return (name or f"{reldir}/{fname} re-hashes", bool(man) and outs >= min_outputs and not bad, f"{outs} outputs, {n} files re-hashed; {'; '.join(bad[:3]) or 'all match'}")
   199	
   200	
   201	def eng_part(ctx, name: str, *args: str, timeout: int = 300, expect: str | None = None) -> tuple[str, bool, str]:
   202	    """Run `bin/engine <args>` once (cached) and pass on exit 0 (and, when `expect` is a regex, when the output matches it)."""
   203	    r = ctx.engine(*args, timeout=timeout)
   204	    ok = r.ok and (expect is None or bool(re.search(expect, r.out)))
   205	    tail = [ln for ln in r.out.strip().splitlines() if ln.strip()][-1:] or [""]
   206	    return (name, ok, f"exit {r.rc}; {tail[0][:150]}")
   207	
   208	
   209	def tests_part(ctx, name: str, pipeline: str, *, min_tests: int = 1) -> tuple[str, bool, str]:
   210	    """`bin/engine test --only <pipeline>` (unittest): exit 0 and at least `min_tests` tests ran."""
   211	    r = ctx.engine("test", "--only", pipeline, timeout=900)
   212	    m = re.search(r"Ran (\d+) tests?", r.out)
   213	    n = int(m.group(1)) if m else 0
   214	    return (name, r.ok and n >= min_tests, f"ran {n} tests; exit {r.rc}")
   215	
   216	
   217	def panel_part(ctx, kind: str, label: str = "") -> tuple[str, bool, str]:
   218	    """The blind-panel half of a row. Re-reads the newest verdict.json under A/blind/<kind>/ and recomputes the rule from the raw ballots
   219	    (mean 4.4+, every dimension 4.0+, candidate strictly above the matched comparison and every slop control, three families)."""
   220	    base = ctx.A / "blind" / kind
   221	    vs = sorted(base.glob("*/verdict.json"), key=lambda p: (ctx.json(ctx.rel(p), {}) or {}).get("checked_at", "")) if base.is_dir() else []
   222	    name = label or f"blind panel ({kind}): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and all slop controls, three families"
   223	    if not vs:
   224	        return (name, False, f"no verdict.json under 08-audit/acceptance-01/blind/{kind}: the panel has not judged this type")
   225	    v = ctx.json(ctx.rel(vs[-1]), {}) or {}
   226	    bad, fam = [], set()
   227	    for jn, j in (v.get("judges") or {}).items():
   228	        m, dims, roles = j.get("candidate_mean"), j.get("candidate_dimensions") or {}, j.get("scores_by_role") or {}
   229	        okj = m is not None and m >= 4.4 and dims and all(x >= 4.0 for x in dims.values()) and roles.get("candidate", -1) > max([x for r, x in roles.items() if r != "candidate"] or [9])
   230	        if okj:
   231	            fam.add(j.get("family"))
   232	        else:
   233	            bad.append(f"{jn} mean {m}")
   234	    ok = not bad and len(fam) >= 3 and v.get("passed") is True
   235	    return (name, ok, f"{vs[-1].parent.name}: recorded passed {v.get('passed')}; judges failing {bad}; families passing {sorted(f for f in fam if f)}")

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 03-pipelines/verify/runner.py && nl -ba 03-pipelines/verify/codegate.py && nl -ba 03-pipelines/verify/daylib.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""The verify runner: rubric rows in, a score out. Nothing here is a judgement; it runs checks and adds up what they say.
     2	
     3	`run_all` does this, in this order:
     4	  1. Parse 01-plan/RUBRIC.md (100 points, nine hard gates). A parse that does not add up stops the run.
     5	  2. Gate CODE: the core (these files and RUBRIC.md) and every check file need a Sol review record for the bytes on
     6	     disk. A changed file with no record scores 0 for the rows it decides.
     7	  3. Start from empty: delete every output this verifier wrote earlier (A/checks, score.json, scorecard.md, review.html,
     8	     manifest.json). Nothing from a past run can carry a score. The recorded human decisions are kept: they are evidence
     9	     a person made, and each is re-read from Slack before it counts.
    10	  4. Rebuild the SQLite index from the JSONL tables (HG8), build the review index for O, start the slow commands.
    11	  5. Run each check in its own try block. A check that raises scores 0 and says why.
    12	  6. Add up. Pass needs 98 or more, every hard gate green and no open BLOCK finding.
    13	  7. Write score.json and scorecard.md, then the review index for A, then check that every index link resolves.
    14	"""
    15	from __future__ import annotations
    16	
    17	import importlib.util
    18	import json
    19	import os
    20	import secrets
    21	import shutil
    22	import sys
    23	import time
    24	import traceback
    25	from datetime import datetime, timezone
    26	from pathlib import Path
    27	from typing import Callable
    28	
    29	from _lib.atomic import atomic_write_bytes, atomic_write_json
    30	from _lib.hashing import sha256_bytes, sha256_file, sha256_json
    31	
    32	from . import codegate, ctx as ctxmod, decisions, findings, vrubric
    33	
    34	ACCEPT = "acceptance-01"
    35	LAST = ("HG3", "HG8", "HG9", "I4")           # these read the other checks' records, so they run after them
    36	SLOW = (("product", "check"),)         # started in the background before the first check
    37	CHECK_TIMEOUT = 1500
    38	
    39	
    40	def utc() -> str:
    41	    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    42	
    43	
    44	def paths(root: Path) -> dict[str, Path]:
    45	    root = Path(root)
    46	    A, O = root / "08-audit" / ACCEPT, root / "07-outputs" / ACCEPT
    47	    return {"A": A, "O": O, "checks": A / "checks", "score": A / "score.json", "scorecard": A / "scorecard.md",
    48	            "review": O / "review.html", "manifest": O / "manifest.json", "decisions": A / "decisions.jsonl",
    49	            "astra": A / "astra-scorecard.md", "src": root / "08-audit" / "checks"}
    50	
    51	
    52	def clear_outputs(root: Path) -> list[str]:
    53	    """Delete what an earlier run of this verifier wrote. Returns the relative paths removed."""
    54	    P = paths(root)
    55	    gone: list[str] = []
    56	    if P["checks"].is_dir():
    57	        for f in sorted(P["checks"].glob("*.json")):
    58	            f.unlink()
    59	            gone.append(f.relative_to(root).as_posix())
    60	    for k in ("score", "scorecard", "review", "manifest"):
    61	        if P[k].is_file():
    62	            P[k].unlink()
    63	            gone.append(P[k].relative_to(root).as_posix())
    64	    return gone
    65	
    66	
    67	def load_check(path: Path) -> Callable:
    68	    spec = importlib.util.spec_from_file_location(f"verify_check_{path.stem}", path)
    69	    mod = importlib.util.module_from_spec(spec)
    70	    sys.modules[spec.name] = mod
    71	    spec.loader.exec_module(mod)
    72	    fn = getattr(mod, "run", None)
    73	    if not callable(fn):
    74	        raise RuntimeError(f"{path.name} has no run(ctx)")
    75	    return fn
    76	
    77	
    78	def run_check(shared: ctxmod.Shared, row: vrubric.Row, *, core_ok: bool, core_reason: str, started: str) -> dict:
    79	    root = shared.root
    80	    P = paths(root)
    81	    src_rel = f"08-audit/checks/{row.id}.py"
    82	    src = root / src_rel
    83	    cx = ctxmod.Ctx(shared, row.id)
    84	    t0 = time.time()
    85	    rec: dict = {"id": row.id, "weight": row.weight, "kind": row.kind, "judge": row.judge,
    86	                 "requirement": row.text[:600], "proof": row.proof,
    87	                 "command": f"bin/engine verify {row.id}", "actor": f"engine verify ({shared.run_id})",
    88	                 "check_file": src_rel}
    89	    gate = codegate.check_record(root, row.id, src_rel)
    90	    rec["code_gate"] = {"ok": gate.ok, "reason": gate.reason, "check_sha256": sha256_file(src) if src.is_file() else None,
    91	                        "core_ok": core_ok, "core_reason": core_reason}
    92	    try:
    93	        if not src.is_file():
    94	            res = cx.failed(f"no check file {src_rel}", blocker=f"{src_rel} does not exist")
    95	        else:
    96	            res = load_check(src)(cx)
    97	            if not isinstance(res, dict) or "passed" not in res:
    98	                res = cx.failed("the check returned no result", blocker="run(ctx) must return a dict with 'passed'")
    99	    except Exception as exc:                         # a crash scores 0 and says where
   100	        tb = traceback.format_exc().splitlines()
   101	        res = cx.failed(f"the check raised {type(exc).__name__}: {exc}", blocker="; ".join(tb[-3:])[:600])
   102	    would_pass = bool(res.get("passed"))
   103	    gated = would_pass and not (gate.ok and core_ok)
   104	    passed = would_pass and gate.ok and core_ok
   105	    status = "pass" if passed else ("waiting" if res.get("waiting_on_person") and gate.ok and core_ok else "fail")
   106	    if gated:
   107	        res["blocker"] = f"CODE gate: {gate.reason if not gate.ok else core_reason}"
   108	    rec.update({k: v for k, v in res.items() if k not in ("passed",)})
   109	    rec.update({"passed": passed, "status": status, "points": row.weight if passed and row.kind == "row" else 0,
   110	                "would_pass_without_code_gate": would_pass, "commands": cx.commands, "inputs": dict(sorted(cx.inputs.items())),
   111	                "inputs_sha256": sha256_json(dict(sorted(cx.inputs.items()))), "artefacts": sorted(set(cx.artefacts + res.get("artefacts", []))),
   112	                "checked_at": utc(), "seconds": round(time.time() - t0, 1), "run_id": shared.run_id})
   113	    atomic_write_json(P["checks"] / f"{row.id}.json", rec)
   114	    return rec
   115	
   116	
   117	def order(rows: list[vrubric.Row], only: list[str] | None) -> list[vrubric.Row]:
   118	    sel = [r for r in rows if not only or r.id in only]
   119	    first = [r for r in sel if r.id not in LAST]
   120	    last = [r for r in sel if r.id in LAST]
   121	    last.sort(key=lambda r: LAST.index(r.id))
   122	    return first + last
   123	
   124	
   125	def score(rows: list[vrubric.Row], recs: dict[str, dict], findings_sum: dict) -> dict:
   126	    scored = [r for r in rows if r.kind == "row"]
   127	    gates = [r for r in rows if r.kind == "gate"]
   128	    earned = sum(recs[r.id]["points"] for r in scored if r.id in recs)
   129	    gate_doc = {g.id: {"green": bool(recs.get(g.id, {}).get("passed")), "status": recs.get(g.id, {}).get("status", "not run"),
   130	                       "blocker": recs.get(g.id, {}).get("blocker")} for g in gates}
   131	    red = [g for g, v in gate_doc.items() if not v["green"]]
   132	    failed = [r.id for r in scored if r.id in recs and not recs[r.id]["passed"]]
   133	    waiting = [r.id for r in scored if recs.get(r.id, {}).get("status") == "waiting"]
   134	    open_block = findings_sum["open_block"]
   135	    ok = earned >= vrubric.PASS_MARK and not red and not open_block and len(recs) == len(rows)
   136	    return {"earned": earned, "possible": sum(r.weight for r in scored), "pass_mark": vrubric.PASS_MARK, "pass": bool(ok),
   137	            "gates": gate_doc, "gates_green": len(gates) - len(red), "gates_total": len(gates), "failed_rows": failed,
   138	            "waiting_on_person": waiting, "open_block_findings": open_block}
   139	
   140	
   141	def scorecard_md(doc: dict, rows: list[vrubric.Row], recs: dict[str, dict]) -> str:
   142	    t = doc["totals"]
   143	    out = [f"# Scorecard: {doc['run_id']}", "",
   144	           f"Run finished {doc['finished_at']} UTC on `{doc['root']}`. Rubric SHA-256 `{doc['rubric_sha256'][:16]}`.", "",
   145	           f"**{t['earned']} of {t['possible']}** (pass mark {t['pass_mark']}). Hard gates green: {t['gates_green']} of {t['gates_total']}. "
   146	           f"Open BLOCK findings: {len(t['open_block_findings'])}. Result: **{'PASS' if t['pass'] else 'NOT PASSED'}**.", ""]
   147	    if t["waiting_on_person"]:
   148	        out.append(f"Waiting on a person (not failed by the machine): {', '.join(t['waiting_on_person'])}.")
   149	    if t["failed_rows"]:
   150	        out.append(f"Failed rows: {', '.join(t['failed_rows'])}.")
   151	    out += ["", "Every row is all or nothing. `waiting` means everything the machine can check holds and a signed human record is missing.", "",
   152	            "| ID | Pts | Got | Status | Judge | Observed | Blocker |", "|---|---|---|---|---|---|---|"]
   153	
   154	    def cell(s, n):
   155	        s = str(s or "").replace("|", "/").replace("\n", " ")
   156	        return s if len(s) <= n else s[: n - 1] + "…"
   157	
   158	    for r in rows:
   159	        x = recs.get(r.id)
   160	        if x is None:
   161	            out.append(f"| {r.id} | {r.weight or 'gate'} | 0 | not run | {r.judge} | | |")
   162	            continue
   163	        out.append(f"| {r.id} | {r.weight or 'gate'} | {x['points'] if r.kind == 'row' else ('green' if x['passed'] else 'red')} | {x['status']} | "
   164	                   f"{cell(r.judge, 28)} | {cell(x.get('observed'), 170)} | {cell(x.get('blocker'), 170)} |")
   165	    out += ["", "## Row detail", ""]
   166	    for r in rows:
   167	        x = recs.get(r.id)
   168	        if x is None:
   169	            continue
   170	        cg = x["code_gate"]
   171	        out += [f"### {r.id} ({r.weight or 'hard gate'}): {x['status']}", "",
   172	                f"- Command: `{x['command']}` ({x['seconds']} s), actor {x['actor']}, UTC {x['checked_at']}",
   173	                f"- Check file: `{x['check_file']}` sha256 `{(cg['check_sha256'] or 'missing')[:16]}`; Sol review record: "
   174	                f"{'valid' if cg['ok'] else 'NOT valid: ' + cg['reason']}",
   175	                f"- Inputs: {len(x['inputs'])} files, digest `{x['inputs_sha256'][:16]}`",
   176	                f"- Artefacts: {', '.join('`' + a + '`' for a in x['artefacts'][:8]) or 'none'}",
   177	                f"- Observed: {cell(x.get('observed'), 900)}"]
   178	        if x.get("blocker"):
   179	            out.append(f"- Blocker: {cell(x['blocker'], 900)}")
   180	        for c in x["commands"][:6]:
   181	            out.append(f"- Ran `{' '.join(c['argv'])[-150:]}` exit {c['rc']} in {c['secs']} s, output sha256 `{c['output_sha256'][:12]}`")
   182	        out.append("")
   183	    return "\n".join(out) + "\n"
   184	
   185	
   186	def run_all(root: Path, *, only: list[str] | None = None, write: bool = True, say: Callable[[str], None] = print,
   187	            reader=None, rebuild_db: bool = True, offline: bool = False, index: bool = True) -> tuple[dict, int]:
   188	    root = Path(root)
   189	    os.environ["ZS_ENGINE_ROOT"] = str(root)
   190	    P = paths(root)
   191	    started = utc()
   192	    run_id = f"verify-{started.replace('-', '').replace(':', '')}-{secrets.token_hex(2)}"
   193	    rows = vrubric.load(root)
   194	    core = codegate.check_core(root)
   195	    shared = ctxmod.Shared(root, run_id)
   196	    cleared: list[str] = []
   197	    try:
   198	        if only is None:
   199	            cleared = clear_outputs(root)
   200	        P["checks"].mkdir(parents=True, exist_ok=True)
   201	        shared.cleared = cleared                                   # type: ignore[attr-defined]
   202	        shared.started = started                                   # type: ignore[attr-defined]
   203	        shared.rows = rows                                         # type: ignore[attr-defined]
   204	        shared.core = core                                         # type: ignore[attr-defined]
   205	        shared.dec = decisions.refresh(root, reader=reader, offline=offline)   # type: ignore[attr-defined]
   206	        shared.reader = reader                                     # type: ignore[attr-defined]
   207	        pre = ctxmod.Ctx(shared, "_pre")
   208	        if only is None and rebuild_db:
   209	            db = pre.sh([str(root / "bin" / "engine"), "--root", str(root), "db", "rebuild"], timeout=600, cache=True)
   210	            shared.db_rebuild = {"rc": db.rc, "tail": db.out[-300:]}   # type: ignore[attr-defined]
   211	        if index and only is None:
   212	            from . import index as idx
   213	            idx.build(root, phase=1)
   214	        for pipe, sub in (SLOW if only is None else ()):
   215	            pre.prefetch([str(root / "bin" / "engine"), "--root", str(root), pipe, sub], timeout=900)
   216	        recs: dict[str, dict] = {}
   217	        shared.results = recs
   218	        for row in order(rows, only):
   219	            say(f"  {row.id:<4} ...")
   220	            rec = run_check(shared, row, core_ok=core.ok, core_reason=core.reason, started=started)
   221	            recs[row.id] = rec
   222	            say(f"  {row.id:<4} {rec['status']:<7} {rec['points'] if row.kind == 'row' else ''}{'' if row.kind == 'row' else ('green' if rec['passed'] else 'red')}  {str(rec.get('observed'))[:110]}")
   223	        frows = findings.read(root)
   224	        fsum = findings.summary(frows)
   225	        totals = score(rows, recs, fsum)
   226	        finished = utc()
   227	        doc = {"schema": "score-v1", "run_id": run_id, "acceptance": ACCEPT, "root": str(root), "started_at": started,
   228	               "finished_at": finished, "rubric_sha256": sha256_file(root / "01-plan" / "RUBRIC.md"),
   229	               "core_gate": {"ok": core.ok, "reason": core.reason}, "cleared_before_run": len(cleared),
   230	               "partial_run": only is not None, "totals": totals, "findings": fsum,
   231	               "decisions": {k: v["state"] for k, v in shared.dec.items()},
   232	               "rows": [{"id": r.id, "weight": r.weight, "kind": r.kind, "judge": r.judge, "status": recs[r.id]["status"],
   233	                         "points": recs[r.id]["points"], "passed": recs[r.id]["passed"], "record": f"08-audit/{ACCEPT}/checks/{r.id}.json",
   234	                         "record_sha256": sha256_file(P["checks"] / f"{r.id}.json")} for r in rows if r.id in recs]}
   235	        if write and only is None:
   236	            atomic_write_json(P["score"], doc)
   237	            atomic_write_bytes(P["scorecard"], scorecard_md(doc, rows, recs).encode("utf-8"))
   238	            if index:
   239	                from . import index as idx
   240	                chk = idx.build(root, phase=2)
   241	                doc["index"] = chk
   242	                atomic_write_json(P["score"], doc)
   243	        return doc, (0 if totals["pass"] else 1)
   244	    finally:
   245	        shared.close()
     1	"""Gate CODE (SPEC 4.1, 6.1): a changed check with no Sol review record scores 0.
     2	
     3	A record lives at 08-audit/checks/reviews/<ID>.json (one per check) and _core.json (the runner, the helpers
     4	and RUBRIC.md). It names the file, its SHA-256, the Sol transcript, and a token `<path>@<sha256[:16]>`. The
     5	runner accepts a record only when
     6	  * the file's current bytes hash to the recorded SHA-256,
     7	  * the transcript exists and hashes to the recorded transcript SHA-256,
     8	  * the transcript header says `model: gpt-6.1-sol` and read-only sandbox, and
     9	  * either the transcript holds the token of the current bytes (Sol read exactly these bytes), or the record is
    10	    `fixed-after-escalation` and every finding it lists is closed in 08-audit/findings.jsonl.
    11	A forged record needs a forged transcript; the transcript is a Codex session log kept next to the record.
    12	"""
    13	from __future__ import annotations
    14	
    15	import json
    16	from dataclasses import dataclass
    17	from pathlib import Path
    18	
    19	from _lib.hashing import sha256_file
    20	
    21	REVIEWS = "08-audit/checks/reviews"
    22	CORE_FILES = ("03-pipelines/verify/{name}", "01-plan/RUBRIC.md")
    23	SOL_MODEL = "gpt-6.1-sol"
    24	
    25	
    26	def token(rel: str, sha: str) -> str:
    27	    return f"{rel}@{sha[:16]}"
    28	
    29	
    30	def core_members(root: Path) -> list[str]:
    31	    d = Path(root) / "03-pipelines" / "verify"
    32	    names = sorted(p.name for p in d.glob("*.py"))
    33	    return [f"03-pipelines/verify/{n}" for n in names] + ["01-plan/RUBRIC.md"]
    34	
    35	
    36	def core_sha(root: Path) -> tuple[str, dict[str, str]]:
    37	    from _lib.hashing import sha256_json
    38	    files = {}
    39	    for rel in core_members(root):
    40	        p = Path(root) / rel
    41	        files[rel] = sha256_file(p) if p.is_file() else "missing"
    42	    return sha256_json(files), files
    43	
    44	
    45	@dataclass(frozen=True)
    46	class Verdict:
    47	    ok: bool
    48	    reason: str
    49	    record: dict | None = None
    50	
    51	
    52	def _load(path: Path) -> dict | None:
    53	    try:
    54	        d = json.loads(path.read_text(encoding="utf-8"))
    55	        return d if isinstance(d, dict) else None
    56	    except (OSError, ValueError):
    57	        return None
    58	
    59	
    60	def _closed(root: Path, ids: list[str]) -> tuple[bool, str]:
    61	    rows = {}
    62	    p = Path(root) / "08-audit" / "findings.jsonl"
    63	    try:
    64	        for ln in p.read_text(encoding="utf-8").splitlines():
    65	            if ln.strip():
    66	                r = json.loads(ln)
    67	                rows[r.get("id")] = r      # later rows supersede earlier ones
    68	    except (OSError, ValueError):
    69	        return False, "findings.jsonl cannot be read"
    70	    for i in ids:
    71	        r = rows.get(i)
    72	        if r is None:
    73	            return False, f"finding {i} is not in findings.jsonl"
    74	        if r.get("status") not in ("fixed", "false", "no_change_needed"):
    75	            return False, f"finding {i} is {r.get('status')}"
    76	    return True, "all listed findings closed"
    77	
    78	
    79	def _check_transcript(root: Path, rec: dict, need_token: str | None) -> tuple[bool, str]:
    80	    tp = Path(root) / str(rec.get("transcript", ""))
    81	    if not rec.get("transcript") or not tp.is_file():
    82	        return False, "no Sol transcript on file"
    83	    if sha256_file(tp) != rec.get("transcript_sha256"):
    84	        return False, "the Sol transcript changed after the record was made"
    85	    head = tp.read_text(encoding="utf-8", errors="replace")[:4000]
    86	    if f"model: {SOL_MODEL}" not in head:
    87	        return False, f"the transcript header is not a {SOL_MODEL} session"
    88	    if "sandbox: read-only" not in head:
    89	        return False, "the transcript is not from a read-only review session"
    90	    if need_token is not None:
    91	        txt = tp.read_text(encoding="utf-8", errors="replace")
    92	        i = txt.find("\ncodex\n")          # only what the model said counts; the prompt echo above the first marker does not
    93	        if i < 0 or need_token not in txt[i:]:
    94	            return False, "the transcript does not name these exact bytes in the model's own output"
    95	    return True, "transcript ok"
    96	
    97	
    98	def check_record(root: Path, rid: str, rel_file: str) -> Verdict:
    99	    """Is the file at `rel_file` covered by a valid Sol review record for `rid`?"""
   100	    root = Path(root)
   101	    f = root / rel_file
   102	    if not f.is_file():
   103	        return Verdict(False, f"{rel_file} does not exist")
   104	    rec = _load(root / REVIEWS / f"{rid}.json")
   105	    if rec is None:
   106	        return Verdict(False, f"no Sol review record for {rid}")
   107	    sha = sha256_file(f)
   108	    if rec.get("sha256") != sha:
   109	        return Verdict(False, f"{rel_file} changed since its Sol review (record {str(rec.get('sha256'))[:12]}, now {sha[:12]})", rec)
   110	    if rec.get("path") != rel_file:
   111	        return Verdict(False, "the record names a different file", rec)
   112	    verdict = rec.get("verdict")
   113	    if verdict == "clean":
   114	        ok, why = _check_transcript(root, rec, token(rel_file, sha))
   115	    elif verdict == "fixed-after-escalation":
   116	        ok, why = _check_transcript(root, rec, None)
   117	        if ok:
   118	            ids = rec.get("closed_findings") or []
   119	            if not ids:
   120	                ok, why = False, "fixed-after-escalation record lists no findings"
   121	            else:
   122	                ok, why = _closed(root, ids)
   123	    else:
   124	        ok, why = False, f"unknown verdict {verdict!r}"
   125	    return Verdict(ok, why, rec)
   126	
   127	
   128	def check_core(root: Path) -> Verdict:
   129	    root = Path(root)
   130	    rec = _load(root / REVIEWS / "_core.json")
   131	    if rec is None:
   132	        return Verdict(False, "no Sol review record for the verifier core")
   133	    now, files = core_sha(root)
   134	    if rec.get("core_sha256") != now:
   135	        changed = sorted(k for k, v in files.items() if (rec.get("files") or {}).get(k) != v)
   136	        return Verdict(False, f"the verifier core changed since its Sol review: {changed[:6]}", rec)
   137	    verdict = rec.get("verdict")
   138	    if verdict == "clean":
   139	        toks = [token(k, v) for k, v in files.items()]
   140	        tp = root / str(rec.get("transcript", ""))
   141	        ok, why = _check_transcript(root, rec, None)
   142	        if ok:
   143	            text = tp.read_text(encoding="utf-8", errors="replace")
   144	            text = text[text.find("\ncodex\n"):] if "\ncodex\n" in text else ""     # the model's own output only
   145	            missing = [t for t in toks if t not in text]
   146	            if missing:
   147	                ok, why = False, f"the transcript does not name these exact bytes: {missing[:3]}"
   148	    elif verdict == "fixed-after-escalation":
   149	        ok, why = _check_transcript(root, rec, None)
   150	        if ok:
   151	            ids = rec.get("closed_findings") or []
   152	            ok, why = (_closed(root, ids) if ids else (False, "fixed-after-escalation record lists no findings"))
   153	    else:
   154	        ok, why = False, f"unknown verdict {verdict!r}"
   155	    return Verdict(ok, why, rec)
   156	
   157	
   158	def write_record(root: Path, rid: str, rel_file: str, *, transcript_rel: str, verdict: str,
   159	                 closed_findings: list[str] | None = None, reviewed_at: str | None = None, note: str = "") -> Path:
   160	    from _lib.atomic import atomic_write_json
   161	    root = Path(root)
   162	    sha = sha256_file(root / rel_file)
   163	    tp = root / transcript_rel
   164	    rec = {"id": rid, "path": rel_file, "sha256": sha, "token": token(rel_file, sha), "reviewer": SOL_MODEL,
   165	           "effort": "xhigh", "transcript": transcript_rel, "transcript_sha256": sha256_file(tp),
   166	           "verdict": verdict, "closed_findings": closed_findings or [], "reviewed_at": reviewed_at, "note": note}
   167	    return atomic_write_json(root / REVIEWS / f"{rid}.json", rec)
   168	
   169	
   170	def write_core_record(root: Path, *, transcript_rel: str, verdict: str, closed_findings: list[str] | None = None,
   171	                      reviewed_at: str | None = None, note: str = "") -> Path:
   172	    from _lib.atomic import atomic_write_json
   173	    root = Path(root)
   174	    digest, files = core_sha(root)
   175	    tp = root / transcript_rel
   176	    rec = {"id": "_core", "core_sha256": digest, "files": files, "reviewer": SOL_MODEL, "effort": "xhigh",
   177	           "transcript": transcript_rel, "transcript_sha256": sha256_file(tp), "verdict": verdict,
   178	           "closed_findings": closed_findings or [], "reviewed_at": reviewed_at, "note": note}
   179	    return atomic_write_json(root / REVIEWS / "_core.json", rec)
     1	"""Helpers for the Day 1 video checks (D1 to D8, HG5 to HG7): the pack folders and the checks that every version shares."""
     2	from __future__ import annotations
     3	
     4	import json
     5	
     6	from . import checklib
     7	
     8	DAY = "07-outputs/acceptance-01/day01"
     9	
    10	
    11	def versions(ctx) -> list[str]:
    12	    base = ctx.path(DAY)
    13	    return sorted(p.name for p in base.iterdir() if p.is_dir() and p.name.startswith("v")) if base.is_dir() else []
    14	
    15	
    16	def rel(v: str, name: str = "") -> str:
    17	    return f"{DAY}/{v}/{name}".rstrip("/")
    18	
    19	
    20	def qc_for(ctx, v: str) -> dict:
    21	    return ctx.json(rel(v, "qc.json"), {}) or {}
    22	
    23	
    24	def qc_part(ctx, v: str, *rubrics: str) -> tuple[str, bool, str]:
    25	    """The pack's own qc.json entries for these rubric codes all pass, and the qc.json is about the bytes now on disk."""
    26	    qc = qc_for(ctx, v)
    27	    final = ctx.sha(rel(v, "final-9x16.mp4"))
    28	    ok, bad = checklib.qc_ok(qc, *rubrics)
    29	    n = len(checklib.qc_checks(qc, *rubrics))
    30	    same = bool(final) and qc.get("sha256") == final
    31	    return (f"{v} qc.json {'/'.join(rubrics)} entries pass and describe the final bytes on disk", ok and same,
    32	            f"{n} entries; qc sha matches final {same}; " + "; ".join(bad[:3]))
    33	
    34	
    35	def container_parts(ctx, v: str) -> list[tuple[str, bool, str]]:
    36	    f = rel(v, "final-9x16.mp4")
    37	    pr = checklib.probe(ctx, f)
    38	    out = []
    39	    if not pr:
    40	        return [(f"{v} ffprobe reads {f}", False, "ffprobe failed or file missing")]
    41	    vs, au, fmt = checklib.video_stream(pr), checklib.audio_stream(pr), pr.get("format", {})
    42	    fr = checklib.fps(vs)
    43	    dur = float(fmt.get("duration", 0) or 0)
    44	    br = float(fmt.get("bit_rate", 0) or 0) / 1e6
    45	    out.append((f"{v} 1080x1920", (vs.get("width"), vs.get("height")) == (1080, 1920), f"{vs.get('width')}x{vs.get('height')}"))
    46	    out.append((f"{v} H.264 High yuv420p", vs.get("codec_name") == "h264" and str(vs.get("profile", "")).lower() == "high" and vs.get("pix_fmt") == "yuv420p",
    47	                f"{vs.get('codec_name')} {vs.get('profile')} {vs.get('pix_fmt')}"))
    48	    out.append((f"{v} constant 30 fps", vs.get("r_frame_rate") == "30/1" and vs.get("avg_frame_rate") == "30/1", f"r {vs.get('r_frame_rate')} avg {vs.get('avg_frame_rate')}"))
    49	    out.append((f"{v} AAC 48 kHz", au.get("codec_name") == "aac" and str(au.get("sample_rate")) == "48000", f"{au.get('codec_name')} {au.get('sample_rate')}"))
    50	    out.append((f"{v} 8-12 Mbps", 8.0 <= br <= 12.0, f"{br:.2f} Mbps"))
    51	    out.append((f"{v} duration 20-45 s", 20 <= dur <= 45, f"{dur:.2f} s"))
    52	    px = ctx.path(rel(v, "proxy-480.mp4"))
    53	    out.append((f"{v} proxy-480.mp4 is 4 MB or less", px.is_file() and px.stat().st_size <= 4_000_000, f"{px.stat().st_size if px.is_file() else 'missing'} bytes"))
    54	    man = ctx.json(rel(v, "manifest.json"), {}) or {}
    55	    drift = []
    56	    for i in man.get("inputs", []):
    57	        p = (ctx.path(rel(v)) / i["path"]).resolve()
    58	        if not p.is_file() or ctx.sha(p) != i.get("sha256"):
    59	            drift.append(i["path"])
    60	    out.append((f"{v} original footage and script re-hash to the manifest", bool(man.get("inputs")) and not drift, f"{len(man.get('inputs', []))} inputs; changed {drift}"))
    61	    return out
    62	
    63	
    64	def human_tick_pending(ctx, what: str) -> list[str]:
    65	    live = [a for a in ctx.jsonl("data/approvals.jsonl") if a.get("decision") == "approve" and a.get("carrier") == "slack_thread"]
    66	    return [] if live else [what]

codex
E3 accepts canvas provenance when a record path merely exists, and E2 trusts summary fields in `jev.json`. I’ll probe those cases and check whether the tests or framework close the gaps.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg --files 03-pipelines/{product,qc,stills,verify} bin | sort && rg -n 'tick|def test|seeded|name_approved|rules.name|rules.price|cost|def run' 03-pipelines/product 03-pipelines/qc/tests 03-pipelines/stills/tests bin/engine" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "rg --files 07-outputs/acceptance-01/product assets/generated/broll-01 | sort && cat 05-brand/brand.json 05-brand/safe-zones.json && rg -n 'E2-claims-tick|recorded|def refresh' 03-pipelines/verify/decisions.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
assets/generated/broll-01/USE.md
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
6:  recorded      a person's decision, with the Slack evidence (channel, thread, message ts, user ID, text SHA-256).
11:A `recorded` row is never taken on trust. Every verify run re-reads the Slack thread through the gate's reader and
16:  * has the same text hash it had when it was recorded, and
18:The runner and the checks only read this file. The only code path that writes a `recorded` row is `record()`, and it
78:     "who": ["devin", "alex", "meagan"], "what": "One genuine approval of the acceptance-01 Day 1 pack, recorded through the gate.",
83:    {"id": "E2-claims-tick", "rubric": ["E2"], "carrier": "engine product tick (Slack thread in #agent-inbox)",
121:    """Re-verify one `recorded` row against Slack and the current bytes. Fails closed."""
132:        return False, f"the bound files changed since the record (recorded {row.get('digest')}, now {digest})"
142:        return False, "the message author is not the recorded person"
147:    """id -> {state: recorded|outstanding|unverified|invalid, reason, digest}. `offline` skips Slack (tests, no network)."""
153:        rows = [r for r in log if r.get("kind") == "recorded" and r.get("id") == spec["id"]]
155:            out[spec["id"]] = {"state": "outstanding", "reason": "no recorded decision", "digest": digest}
163:            out[spec["id"]] = {"state": "recorded", "reason": why, "digest": digest, "person": row.get("person")}
171:    """Write a `recorded` row from a human reply already in the thread. Raises ValueError with the reason otherwise."""
192:    row = {"kind": "recorded", "id": rec_id, "rubric": spec["rubric"], "digest": digest, "person": author.person,
195:           "recorded_at": now()}
205:    """Read the card thread and record every valid human reply `approve <digest>` found there. Returns the ids recorded."""
221:        if st[spec["id"]]["state"] == "recorded":
271:def refresh(root: Path, reader: Reader | None = None, *, offline: bool = False) -> dict:
272:    """Rewrite decisions.jsonl: keep `recorded` and `card` rows, regenerate every `outstanding` and `external` row.
276:    keep = [r for r in old if r.get("kind") in ("recorded", "card")]
281:        if s["state"] == "recorded":
300:        if st[spec["id"]]["state"] == "recorded":

 succeeded in 0ms:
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
03-pipelines/verify/PIPELINE.md
03-pipelines/verify/__init__.py
03-pipelines/verify/astra.py
03-pipelines/verify/checklib.py
03-pipelines/verify/cli.py
03-pipelines/verify/codegate.py
03-pipelines/verify/ctx.py
03-pipelines/verify/daylib.py
03-pipelines/verify/decisions.py
03-pipelines/verify/findings.py
03-pipelines/verify/index.py
03-pipelines/verify/runner.py
03-pipelines/verify/tests/__init__.py
03-pipelines/verify/tests/test_verify.py
03-pipelines/verify/vrubric.py
bin/engine
bin/engine.py
03-pipelines/qc/tests/test_checks.py:25:    def test_edit_distance(self):
03-pipelines/qc/tests/test_checks.py:30:    def test_percentile(self):
03-pipelines/qc/tests/test_checks.py:35:    def test_align_cues_pairs_words_through_a_miss(self):
03-pipelines/qc/tests/test_checks.py:47:    def test_all_heard_passes(self):
03-pipelines/qc/tests/test_checks.py:52:    def test_lost_negation_is_caught(self):
03-pipelines/qc/tests/test_checks.py:61:    def test_transcript_miss_with_sound_present_is_misheard_not_lost(self):
03-pipelines/qc/tests/test_checks.py:68:    def test_lost_content_word_needs_a_decision(self):
03-pipelines/qc/tests/test_checks.py:79:    def test_onset_after_pause_matches_cue_start(self):
03-pipelines/qc/tests/test_checks.py:86:    def test_late_caption_shows_up(self):
03-pipelines/qc/tests/test_checks.py:93:    def test_summary_counts_levels(self):
03-pipelines/qc/tests/test_checks.py:129:    def run_(self, info=None, proxy="ok", size=3_000_000, corners=None):
03-pipelines/qc/tests/test_checks.py:134:    def test_clean_passes_everything(self):
03-pipelines/qc/tests/test_checks.py:137:    def test_each_doctored_property_fails_its_own_check(self):
03-pipelines/qc/tests/test_checks.py:148:    def test_missing_proxy_fails_and_oversize_proxy_fails(self):
03-pipelines/qc/tests/test_checks.py:152:    def test_watermark_text_or_unread_corners_fail(self):
03-pipelines/qc/tests/test_checks.py:162:    def test_two_takes_of_one_line_fail(self):
03-pipelines/qc/tests/test_checks.py:166:    def test_near_identical_different_takes_have_high_similarity(self):
03-pipelines/qc/tests/test_checks.py:170:    def test_distinct_lines_pass(self):
03-pipelines/qc/tests/test_checks.py:179:    def test_empty_frame_fails_safe_zone(self):
03-pipelines/qc/tests/test_checks.py:184:    def test_outside_band_fails_inside_passes(self):
03-pipelines/qc/tests/test_checks.py:188:    def test_contrast_uses_each_frame_and_fails_on_a_missing_read(self):
03-pipelines/qc/tests/test_checks.py:194:    def test_font_check(self):
03-pipelines/qc/tests/test_checks.py:199:    def test_overlap_frames_fail_on_three_rows_or_double_text(self):
03-pipelines/qc/tests/test_checks.py:206:    def test_ocr_phrase_threshold(self):
03-pipelines/qc/tests/test_checks.py:213:    def test_ocr_text_left_over_from_another_chunk_fails_at_once(self):
03-pipelines/qc/tests/test_checks.py:232:    def test_vtt_matches_and_detects_a_changed_word_or_time(self):
03-pipelines/qc/tests/test_checks.py:243:    def test_schedule_passes_when_clean(self):
03-pipelines/qc/tests/test_checks.py:247:    def test_overlapping_chunks_fail(self):
03-pipelines/qc/tests/test_checks.py:250:    def test_wrong_words_or_no_schedule_fail(self):
03-pipelines/qc/tests/test_checks.py:257:    def test_late_chunk_is_a_warning(self):
03-pipelines/qc/tests/test_checks.py:266:    def test_day_label_strict_vs_loose(self):
03-pipelines/qc/tests/test_checks.py:273:    def test_begging_in_any_part_fails(self):
03-pipelines/qc/tests/test_checks.py:278:    def test_first_frame_goes_to_a_person_when_jev_is_down(self):
03-pipelines/qc/tests/test_checks.py:298:    def test_recorded_filler_is_fine(self):
03-pipelines/qc/tests/test_checks.py:302:    def test_unrecorded_word_is_a_problem(self):
03-pipelines/qc/tests/test_checks.py:306:    def test_negation_or_undecided_content_is_a_problem(self):
03-pipelines/qc/tests/test_checks.py:316:    def test_missing_take_is_a_problem(self):
03-pipelines/qc/tests/test_checks.py:322:    def test_real_code_is_clean(self):
03-pipelines/qc/tests/test_checks.py:327:    def test_network_import_and_posting_host_are_found(self):
03-pipelines/qc/tests/test_checks.py:344:    def run_(self, s, tick=None):
03-pipelines/qc/tests/test_checks.py:345:        return by_id(ck.sensitive(s, video_sha="a" * 64, duration=30.0, tick=tick))
03-pipelines/qc/tests/test_checks.py:347:    def test_clean_scan_passes_but_the_tick_is_still_human(self):
03-pipelines/qc/tests/test_checks.py:350:        self.assertFalse(r["sensitive.human_tick"]["pass"])
03-pipelines/qc/tests/test_checks.py:351:        self.assertEqual(r["sensitive.human_tick"]["level"], "human")
03-pipelines/qc/tests/test_checks.py:353:    def test_scan_of_another_file_fails(self):
03-pipelines/qc/tests/test_checks.py:356:    def test_short_or_partial_coverage_fails(self):
03-pipelines/qc/tests/test_checks.py:360:    def test_jev_gap_fails(self):
03-pipelines/qc/tests/test_checks.py:364:    def test_excerpt_residual_or_missing_record_fails(self):
03-pipelines/qc/tests/test_checks.py:368:    def test_only_a_verified_tick_turns_the_tick_on(self):
03-pipelines/qc/tests/test_checks.py:369:        self.assertTrue(self.run_(self.scan(), {"ok": True, "approver": "devin", "digest": "d" * 64, "reasons": []})["sensitive.human_tick"]["pass"])
03-pipelines/qc/tests/test_checks.py:370:        self.assertFalse(self.run_(self.scan(), {"ok": False, "reasons": ["no approval"], "digest": None})["sensitive.human_tick"]["pass"])
03-pipelines/qc/tests/test_checks.py:371:        # a pack file named tick.json in the scan record changes nothing
03-pipelines/qc/tests/test_checks.py:372:        self.assertFalse(self.run_(self.scan(human_tick={"by": "me"}))["sensitive.human_tick"]["pass"])
03-pipelines/qc/tests/test_checks.py:389:    def test_only_banned_phrase_frame_hits_are_second_read_and_non_frame_findings_stay(self):
03-pipelines/product/procs.py:64:def run(argv: list[str], **kw) -> subprocess.CompletedProcess:
03-pipelines/product/procs.py:83:def run_bytes(argv, **kw):
03-pipelines/stills/tests/test_stills.py:28:def run(text="x", size=60, role="headline", family="Inter", color="rgb(240, 240, 240)", rect=(0, 0, 1, 1)):
03-pipelines/stills/tests/test_stills.py:33:    def test_sizes(self):
03-pipelines/stills/tests/test_stills.py:38:    def test_words_limit_is_thirty(self):
03-pipelines/stills/tests/test_stills.py:44:    def test_text_size_and_role(self):
03-pipelines/stills/tests/test_stills.py:49:    def test_hook_nine_words(self):
03-pipelines/stills/tests/test_stills.py:54:    def test_last_slide_is_question(self):
03-pipelines/stills/tests/test_stills.py:58:    def test_title_zone(self):
03-pipelines/stills/tests/test_stills.py:66:    def test_title_run_outside_zone_fails_although_block_is_inside(self):
03-pipelines/stills/tests/test_stills.py:71:    def test_title_overlapping_graphic_fails(self):
03-pipelines/stills/tests/test_stills.py:77:    def test_bounds_overflow_and_generated_text(self):
03-pipelines/stills/tests/test_stills.py:88:    def test_contrast(self):
03-pipelines/stills/tests/test_stills.py:92:    def test_contrast_uses_alpha_and_visibility(self):
03-pipelines/stills/tests/test_stills.py:100:    def test_pixel_contrast_sees_what_css_cannot(self):
03-pipelines/stills/tests/test_stills.py:119:    def test_ocr_must_find_headline_and_add_no_number(self):
03-pipelines/stills/tests/test_stills.py:126:    def test_fonts(self):
03-pipelines/stills/tests/test_stills.py:138:    def test_numbers_must_be_bound_to_a_fact_and_its_label(self):
03-pipelines/stills/tests/test_stills.py:150:    def test_number_words_are_numbers_too(self):
03-pipelines/stills/tests/test_stills.py:155:    def test_alt_text_numbers_must_come_from_the_image_or_a_fact(self):
03-pipelines/stills/tests/test_stills.py:160:    def test_alt(self):
03-pipelines/stills/tests/test_stills.py:170:    def test_jev_gate_refuses_missing_or_unverifiable_evidence(self):
03-pipelines/stills/tests/test_stills.py:176:    def test_distribution_problems_reject_nan_and_bad_sums(self):
03-pipelines/stills/tests/test_stills.py:188:    def test_resolve(self):
03-pipelines/stills/tests/test_stills.py:195:    def test_read_review_counts(self):
03-pipelines/stills/tests/test_stills.py:210:    def test_fill_escapes_and_raw(self):
03-pipelines/stills/tests/test_stills.py:213:    def test_fill_missing_value_is_an_error(self):
03-pipelines/stills/tests/test_stills.py:217:    def test_word_counter(self):
03-pipelines/stills/tests/test_stills.py:223:    def test_shuffle_is_stable_and_keeps_truth(self):
03-pipelines/stills/tests/test_stills.py:231:    def test_choice_of(self):
03-pipelines/stills/tests/test_stills.py:237:    def test_ask_with_runner_logs_and_returns(self):
03-pipelines/stills/tests/test_stills.py:242:    def test_ask_raises_on_bad_output(self):
03-pipelines/stills/tests/test_stills.py:248:    def test_default_prompt_is_clean(self):
03-pipelines/stills/tests/test_stills.py:251:    def test_prompt_with_person_or_ui_is_refused(self):
03-pipelines/stills/tests/test_stills.py:256:    def test_parse_credits_and_balance(self):
03-pipelines/stills/tests/test_stills.py:262:    def test_parse_job_id_is_strict(self):
03-pipelines/stills/tests/test_stills.py:272:    def test_names_cannot_leave_the_clip_folder(self):
03-pipelines/stills/tests/test_stills.py:284:    def test_frame_times(self):
03-pipelines/stills/tests/test_stills.py:287:    def test_judge_frames_hg6(self):
03-pipelines/stills/tests/test_stills.py:298:    def test_judge_frames_rejects_nan_none_and_out_of_range(self):
03-pipelines/stills/tests/test_stills.py:306:    def test_audio_track_fails_hg6(self):
03-pipelines/stills/tests/test_stills.py:313:    def test_bind_record_refuses_another_prompt_or_model(self):
03-pipelines/stills/tests/test_stills.py:321:    def test_spend_gate_refuses_without_cost_probe_or_package(self):
03-pipelines/stills/tests/test_stills.py:328:                        cost_probe="22.5 credits", execute=False)
03-pipelines/stills/tests/test_stills.py:331:    def test_spend_gate_allows_with_probe_and_refuses_over_package_cap(self):
03-pipelines/stills/tests/test_stills.py:334:                        model="seedance_2_0", cost_probe="22.5 credits", execute=False)
03-pipelines/stills/tests/test_stills.py:337:                         model="seedance_2_0", cost_probe="151 credits", execute=False)
03-pipelines/stills/tests/test_stills.py:358:        if args[:2] == ["generate", "cost"]:
03-pipelines/stills/tests/test_stills.py:359:            return "This generation costs 22.5 credits"
03-pipelines/stills/tests/test_stills.py:425:    def test_happy_path_books_credits_before_create_and_binds_the_job_id(self):
03-pipelines/stills/tests/test_stills.py:444:    def test_rerun_after_success_spends_nothing_and_creates_nothing(self):
03-pipelines/stills/tests/test_stills.py:451:    def test_create_timeout_keeps_one_reservation_and_never_creates_twice(self):
03-pipelines/stills/tests/test_stills.py:472:    def test_unparseable_create_output_is_reconciled_not_repeated(self):
03-pipelines/stills/tests/test_stills.py:481:    def test_reconcile_with_no_job_needs_the_explicit_flag_and_books_nothing(self):
03-pipelines/stills/tests/test_stills.py:494:    def test_two_matching_jobs_are_not_guessed(self):
03-pipelines/stills/tests/test_stills.py:503:    def test_package_cap_refuses_before_create(self):
03-pipelines/stills/tests/test_stills.py:506:                   model=broll.MODEL, cost_probe="140 credits", execute=True)
03-pipelines/stills/tests/test_stills.py:512:    def test_failed_job_keeps_the_ledger_row_and_registers_nothing(self):
03-pipelines/stills/tests/test_stills.py:522:    def test_clip_with_audio_is_not_registered(self):
03-pipelines/stills/tests/test_stills.py:528:    def test_wrong_size_clip_is_not_registered(self):
03-pipelines/stills/tests/test_stills.py:532:    def test_second_run_on_a_locked_folder_is_refused(self):
03-pipelines/stills/tests/test_stills.py:540:    def test_changed_prompt_cannot_reuse_a_booked_folder(self):
03-pipelines/stills/tests/test_stills.py:546:    def test_legacy_folder_is_adopted_without_spending(self):
03-pipelines/stills/tests/test_stills.py:551:                   model=broll.MODEL, cost_probe="22.5 credits", execute=True)
03-pipelines/stills/tests/test_stills.py:559:        self.assertEqual((hf.count("create"), hf.count("cost")), (0, 0))
03-pipelines/stills/tests/test_stills.py:561:    def test_legacy_folder_with_a_job_for_another_prompt_is_refused(self):
03-pipelines/stills/tests/test_stills.py:572:    def test_cover_vars_cannot_inject_css_or_markup(self):
03-pipelines/stills/tests/test_stills.py:580:    def test_beat_problems_run_hg7_over_every_string_and_the_vars(self):
03-pipelines/stills/tests/test_stills.py:591:    def test_build_refuses_before_writing_anything(self):
03-pipelines/qc/tests/test_tick.py:1:"""The privacy tick follows the gate ledger and nothing else (P06 review B2: a file in the pack could tick it)."""
03-pipelines/qc/tests/test_tick.py:13:from cut.seeded import CHANNEL, DEVIN
03-pipelines/qc/tests/test_tick.py:15:from qc.tick import verify_tick
03-pipelines/qc/tests/test_tick.py:49:    def tick(self, video):
03-pipelines/qc/tests/test_tick.py:50:        return verify_tick(video, self.store, self.people, rehearsal=True)
03-pipelines/qc/tests/test_tick.py:69:    def test_nothing_registered_is_not_ticked(self):
03-pipelines/qc/tests/test_tick.py:70:        r = self.tick(self.v1)
03-pipelines/qc/tests/test_tick.py:74:    def test_a_person_approving_the_exact_video_ticks_it(self):
03-pipelines/qc/tests/test_tick.py:77:        r = self.tick(self.v1)
03-pipelines/qc/tests/test_tick.py:82:    def test_registered_without_a_reply_is_not_ticked(self):
03-pipelines/qc/tests/test_tick.py:85:        self.assertFalse(self.tick(self.v1)["ok"])
03-pipelines/qc/tests/test_tick.py:87:    def test_approval_of_v1_does_not_tick_v2_and_a_newer_registration_supersedes(self):
03-pipelines/qc/tests/test_tick.py:90:        self.assertFalse(self.tick(self.v2)["ok"])
03-pipelines/qc/tests/test_tick.py:92:        self.assertFalse(self.tick(self.v1)["ok"], "v1 is superseded once v2 is registered for the same target")
03-pipelines/qc/tests/test_tick.py:93:        self.assertFalse(self.tick(self.v2)["ok"])
03-pipelines/qc/tests/test_tick.py:95:    def test_changed_bytes_after_approval_are_not_ticked(self):
03-pipelines/qc/tests/test_tick.py:99:        self.assertFalse(self.tick(self.v1)["ok"])
03-pipelines/qc/tests/test_tick.py:101:    def test_a_file_named_tick_json_beside_the_video_changes_nothing(self):
03-pipelines/qc/tests/test_tick.py:102:        (self.v2.parent / "tick.json").write_text(json.dumps({"schema": "tick-v1", "by": "anyone", "final_sha256": "x"}))
03-pipelines/qc/tests/test_tick.py:103:        (self.v2.parent / "tick-day01-v2.json").write_text("{}")
03-pipelines/qc/tests/test_tick.py:104:        self.assertFalse(self.tick(self.v2)["ok"])
03-pipelines/qc/tests/test_tick.py:106:    def test_a_reply_from_someone_who_may_not_decide_is_not_ticked(self):
03-pipelines/qc/tests/test_tick.py:111:        self.assertFalse(self.tick(self.v1)["ok"])
03-pipelines/qc/tests/test_tick.py:113:    def test_a_forged_approval_row_with_no_audit_record_is_not_ticked(self):
03-pipelines/qc/tests/test_tick.py:125:        r = self.tick(self.v2)
03-pipelines/qc/tests/test_tick.py:128:    def test_no_store_never_ticks_and_a_broken_store_does_not_crash(self):
03-pipelines/qc/tests/test_tick.py:129:        self.assertFalse(verify_tick(self.v1, None, self.people, rehearsal=True)["ok"])
03-pipelines/qc/tests/test_tick.py:130:        r = verify_tick(self.v1, object(), self.people, rehearsal=True)
03-pipelines/product/tick.py:1:"""The human claims tick (rubric E2): a person approves, an agent never does and a typed name proves nothing.
03-pipelines/product/tick.py:4:  1. `engine product tick request` posts a card with a 12-hex digest to #agent-inbox and records the thread in
03-pipelines/product/tick.py:5:     `claims-tick-request.json`. The digest binds the film files of the version (all three formats) and the claims.md
03-pipelines/product/tick.py:6:     body (the tick section excluded), so any change to a film or a claim line makes an older approval void.
03-pipelines/product/tick.py:8:  3. `engine product tick apply` reads the thread, checks the author (human Slack ID, not a bot), the digest, the age
03-pipelines/product/tick.py:9:     limit and any later reject or revoke, and writes `claims-tick.json`.
03-pipelines/product/tick.py:11:hand-written or stale `claims-tick.json`, a tick copied from v1 to v2 or a tick left over after a re-render does not count.
03-pipelines/product/tick.py:31:TICK_MARK = "## Human tick (E2)"
03-pipelines/product/tick.py:32:REQUEST_NAME = "claims-tick-request.json"
03-pipelines/product/tick.py:33:TICK_NAME = "claims-tick.json"
03-pipelines/product/tick.py:38:    """claims.md without its tick section."""
03-pipelines/product/tick.py:59:        f"Claims tick needed (E2): product film {version}. A person reads claims.md against the film before it can be posted.",
03-pipelines/product/tick.py:79:        raise RuntimeError("the claims-tick card was not posted to #agent-inbox")
03-pipelines/product/tick.py:133:    """Read the thread; write claims-tick.json only when a person approved the digest of the files as they are now."""
03-pipelines/product/tick.py:137:        return False, "no tick request: run `engine product tick request`"
03-pipelines/product/tick.py:145:    atomic_write_json(dest / TICK_NAME, {"schema": "product-tick-1", "version": version, "digest": cur, "request": {k: req[k] for k in ("channel", "ts", "digest")},
03-pipelines/product/tick.py:151:    """True only when claims-tick.json binds the files on disk now AND the approving reply is still in the thread (checked live)."""
03-pipelines/product/tick.py:154:        return False, "no claims-tick.json"
03-pipelines/product/tick.py:161:        return False, f"the tick is for {t.get('version')}, not {version}"
03-pipelines/product/tick.py:163:        return False, f"the tick binds {t.get('digest')}; the films and claims are now {cur}"
03-pipelines/product/tick.py:166:        return False, "the request in the tick is for other files"
03-pipelines/product/tick.py:172:    # The age limit applies when the tick is recorded (`apply`); a recorded approval stays valid until it is revoked or the files change.
03-pipelines/product/tick.py:178:        return False, "the approval in the thread is not the one the tick records"
03-pipelines/product/qc.py:5:   bound to the film and claims digests (`tick.verify`) and is reported as pending until a person gives it.
03-pipelines/product/qc.py:21:from . import build, checks, claims, fidelity, jevcheck, plan, render, revise, tick
03-pipelines/product/qc.py:123:    digest = tick.current_digest(vdir, version) if text else None
03-pipelines/product/qc.py:128:    okt, why = tick.verify(vdir, version, reader=reader, people=ppl)
03-pipelines/product/qc.py:130:        pending.append({"id": f"{version}.claims.tick" if version != "v1" else "claims.tick", "rubric": "E2",
03-pipelines/product/qc.py:131:                        "what": f"A person approves the claims for {version} in the engine's Slack thread (`engine product tick request`, then `tick apply`). Open: {why}"})
03-pipelines/product/qc.py:203:def run_check(*, skip_planted: bool = False, jev: bool = True, root: Path | None = None, tick_reader=None, people=None, runs_path: Path | None = None) -> dict:
03-pipelines/product/qc.py:214:    c1, p1, doc1 = version_checks("v1", out, root, work, people, tick_reader)
03-pipelines/product/qc.py:219:        c2, p2, doc2 = version_checks("v2", v2, root, work / "v2", people, tick_reader)
03-pipelines/product/cli.py:74:def cmd_tick(a) -> int:
03-pipelines/product/cli.py:75:    from product import plan, tick
03-pipelines/product/cli.py:80:            _print(tick.post_request(dest, a.version))
03-pipelines/product/cli.py:82:            print(f"engine product tick request: {exc}", file=sys.stderr)
03-pipelines/product/cli.py:86:        ok, why = tick.apply(dest, a.version)
03-pipelines/product/cli.py:88:        ok, why = tick.verify(dest, a.version)
03-pipelines/product/cli.py:119:    p = sub.add_parser("tick", help="the claims approval (E2): `request` posts the card, a person replies `approve <digest>`, `apply` records it, `verify` re-reads it")
03-pipelines/product/cli.py:122:    p.set_defaults(func=cmd_tick)
03-pipelines/product/claims.py:4:`plan.scan_scenes` and runs over the same strings. The human half is the tick: a person reads this table and signs it.
03-pipelines/product/claims.py:5:The tick is never written by this file: it is a person's approval in the engine's Slack carrier, bound to the film and
03-pipelines/product/claims.py:6:claims digests (`tick.py`). `validate_plan` and `validate_md` read structure, not fragments of text.
03-pipelines/product/claims.py:13:from . import plan, tick
03-pipelines/product/claims.py:31:    ("6", "No product name until picked", "`name_approved` is false. The close scene shows NAME PENDING."),
03-pipelines/product/claims.py:65:    L += ["| 4 | Alex's other business never appears | Nothing of it is drawn or named. A person confirms on the tick. |", ""]
03-pipelines/product/claims.py:69:          "- Name flag `name_approved`: false. Price flag `price_approved`: false. A planted name or price fails the gate (`engine product check` proves it on a planted clip).", ""]
03-pipelines/product/claims.py:71:    digest = tick.digest_for(version, films or {}, text + "\n") if films else None
03-pipelines/product/claims.py:72:    L += [tick.TICK_MARK, "",
03-pipelines/product/claims.py:74:          "An approval is a person's reply in the engine's Slack thread, not a box in this file: `engine product tick request` posts the card, "
03-pipelines/product/claims.py:75:          "a person named in `05-brand/people.json` replies `approve <digest>`, `engine product tick apply` records it in `claims-tick.json`, "
03-pipelines/product/claims.py:78:          "- [ ] Reviewed by a person (recorded in `claims-tick.json`; this box is never read by the check)", ""]
03-pipelines/product/claims.py:103:    """The structured content of a claims.md: claim rows and line rows (the two tables), the tick section ignored."""
03-pipelines/product/claims.py:104:    t = tick.body(text)
03-pipelines/product/revise.py:18:from . import build, checks, plan, render, tick
03-pipelines/product/revise.py:115:    return tick.film_hashes(d)
03-pipelines/product/revise.py:118:def run(note: str | Path | None = None, *, force: bool = False) -> dict:
03-pipelines/product/revise.py:143:        "flags": {k: flags[k] for k in ("name_approved", "price_approved")}})
03-pipelines/product/capture.py:160:def run(out_dir: Path | None = None, url: str | None = None, hyperframes: bool = True) -> dict:
03-pipelines/product/tests/test_gates.py:19:from product import build, capture, checks, claims, fidelity, jevcheck, plan, procs, qc, revise, tick
03-pipelines/product/tests/test_gates.py:47:    def test_billed_keys_never_reach_a_child(self):
03-pipelines/product/tests/test_gates.py:52:    def test_a_timeout_kills_the_descendants_too(self):
03-pipelines/product/tests/test_gates.py:64:    def test_env_argument_is_refused(self):
03-pipelines/product/tests/test_gates.py:68:    def test_hg7_ocr_and_ffmpeg_go_through_procs(self):
03-pipelines/product/tests/test_gates.py:76:    def test_live_origin_is_refused(self):
03-pipelines/product/tests/test_gates.py:82:    def test_loopback_and_listed_demo_origin_are_allowed(self):
03-pipelines/product/tests/test_gates.py:89:    def test_the_shipped_origin_list_is_empty(self):
03-pipelines/product/tests/test_gates.py:92:    def test_page_without_the_invented_tenant_is_refused_and_nothing_is_clicked(self):
03-pipelines/product/tests/test_gates.py:99:    def test_redirect_or_error_status_is_refused(self):
03-pipelines/product/tests/test_gates.py:104:    def test_demo_page_passes_and_records_the_served_build(self):
03-pipelines/product/tests/test_gates.py:115:    def test_safe_target_rejects_every_escape(self):
03-pipelines/product/tests/test_gates.py:126:    def test_mirror_page_never_writes_outside_and_records_the_rejected_reference(self):
03-pipelines/product/tests/test_gates.py:145:    def test_removing_receipts_cannot_raise_the_score(self):
03-pipelines/product/tests/test_gates.py:160:    def test_build_problems_name_each_gap(self):
03-pipelines/product/tests/test_gates.py:168:    def test_source_evidence_needs_a_recorded_revision(self):
03-pipelines/product/tests/test_gates.py:179:    def test_timeline_problems(self):
03-pipelines/product/tests/test_gates.py:186:    def test_identity_checks_fail_when_the_report_has_problems_or_misses_the_changed_scene(self):
03-pipelines/product/tests/test_gates.py:194:    def test_a_truncated_or_mismatched_timeline_is_a_problem_not_a_shorter_comparison(self):
03-pipelines/product/tests/test_gates.py:212:    def test_changed_set_is_derived_from_the_plans(self):
03-pipelines/product/tests/test_gates.py:218:    def test_mismatched_scene_lists_are_refused(self):
03-pipelines/product/tests/test_gates.py:232:    def test_caption_words_are_parsed_and_noise_is_dropped(self):
03-pipelines/product/tests/test_gates.py:236:    def test_caption_in_a_forbidden_band_is_a_violation(self):
03-pipelines/product/tests/test_gates.py:244:    def test_the_safe_zone_check_looks_at_hook_scenes(self):
03-pipelines/product/tests/test_gates.py:264:    def test_the_real_table_validates(self):
03-pipelines/product/tests/test_gates.py:267:    def test_a_fragment_is_not_a_table(self):
03-pipelines/product/tests/test_gates.py:271:    def test_a_ticked_box_changes_nothing(self):
03-pipelines/product/tests/test_gates.py:272:        ticked = self.text.replace("- [ ] Reviewed", "- [x] Reviewed")
03-pipelines/product/tests/test_gates.py:273:        self.assertEqual(tick.body(ticked), tick.body(self.text))
03-pipelines/product/tests/test_gates.py:275:    def test_a_changed_line_is_caught(self):
03-pipelines/product/tests/test_gates.py:280:    def test_an_unknown_claim_id_cannot_build(self):
03-pipelines/product/tests/test_gates.py:286:    def test_a_scene_with_no_claim_cannot_build(self):
03-pipelines/product/tests/test_gates.py:294:    def test_failing_evidence_fails_the_row_even_when_the_file_says_yes(self):
03-pipelines/product/tests/test_gates.py:301:    def test_every_format_lists_its_own_lines(self):
03-pipelines/product/tests/test_gates.py:309:    """BLOCK 1: the human tick is a person's reply in the allowlisted Slack thread, bound to the film bytes and the claims."""
03-pipelines/product/tests/test_gates.py:318:        (self.d / "claims.md").write_text("# Claims\n\n| C01 | claim |\n\n" + tick.TICK_MARK + "\n\nOpen.\n- [ ] Reviewed\n")
03-pipelines/product/tests/test_gates.py:320:        self.req = tick.post_request(self.d, "v1", poster=lambda card: (True, self.TS))
03-pipelines/product/tests/test_gates.py:336:        return tick.apply(self.d, version, reader=self.reader(*replies), people=self.people, now=now or self.now)
03-pipelines/product/tests/test_gates.py:338:    def test_a_posting_failure_is_an_error(self):
03-pipelines/product/tests/test_gates.py:340:            tick.post_request(self.d, "v1", poster=lambda card: (False, None))
03-pipelines/product/tests/test_gates.py:342:    def test_nothing_in_the_thread_records_nothing(self):
03-pipelines/product/tests/test_gates.py:345:        self.assertFalse((self.d / tick.TICK_NAME).exists())
03-pipelines/product/tests/test_gates.py:347:    def test_a_person_in_people_json_approves_and_the_tick_verifies(self):
03-pipelines/product/tests/test_gates.py:350:        ok2, why2 = tick.verify(self.d, "v1", reader=self.reader(self.human()), people=self.people, now=self.now)
03-pipelines/product/tests/test_gates.py:353:    def test_replies_that_must_not_count(self):
03-pipelines/product/tests/test_gates.py:366:            self.assertFalse((self.d / tick.TICK_NAME).exists(), label)
03-pipelines/product/tests/test_gates.py:368:    def test_a_later_reject_or_revoke_cancels_the_approval(self):
03-pipelines/product/tests/test_gates.py:373:    def test_an_old_approval_is_refused_at_apply(self):
03-pipelines/product/tests/test_gates.py:378:    def test_changing_a_film_byte_voids_the_approval(self):
03-pipelines/product/tests/test_gates.py:381:        ok, why = tick.verify(self.d, "v1", reader=self.reader(self.human()), people=self.people, now=self.now)
03-pipelines/product/tests/test_gates.py:385:    def test_changing_a_claim_line_voids_the_approval(self):
03-pipelines/product/tests/test_gates.py:388:        self.assertFalse(tick.verify(self.d, "v1", reader=self.reader(self.human()), people=self.people, now=self.now)[0])
03-pipelines/product/tests/test_gates.py:390:    def test_a_v1_tick_is_not_a_v2_tick(self):
03-pipelines/product/tests/test_gates.py:392:        ok, why = tick.verify(self.d, "v2", reader=self.reader(self.human()), people=self.people, now=self.now)
03-pipelines/product/tests/test_gates.py:396:    def test_a_forged_tick_file_fails_without_the_reply(self):
03-pipelines/product/tests/test_gates.py:398:        ok, _ = tick.verify(self.d, "v1", reader=self.reader(), people=self.people, now=self.now)       # the reply is gone from the thread
03-pipelines/product/tests/test_gates.py:400:        forged = {"schema": "product-tick-1", "version": "v1", "digest": self.digest, "request": {"channel": self.req["channel"], "ts": self.TS, "digest": self.digest},
03-pipelines/product/tests/test_gates.py:402:        (self.d / tick.TICK_NAME).write_text(json.dumps(forged))
03-pipelines/product/tests/test_gates.py:403:        self.assertFalse(tick.verify(self.d, "v1", reader=self.reader(self.human(user="U0UNKNOWN99")), people=self.people, now=self.now)[0])
03-pipelines/product/tests/test_gates.py:405:    def test_a_ticked_box_in_claims_md_is_never_read(self):
03-pipelines/product/tests/test_gates.py:407:        self.assertFalse(tick.verify(self.d, "v1", reader=self.reader(), people=self.people, now=self.now)[0])
03-pipelines/product/tests/test_gates.py:409:    def test_an_unreadable_thread_fails_closed(self):
03-pipelines/product/tests/test_gates.py:412:        self.assertFalse(tick.apply(self.d, "v1", reader=boom, people=self.people, now=self.now)[0])
03-pipelines/product/tests/test_gates.py:422:    def test_a_missing_or_wrong_schema_fails(self):
03-pipelines/product/tests/test_gates.py:428:    def test_zero_pairs_with_passed_true_fails(self):
03-pipelines/product/tests/test_gates.py:435:    def test_dropping_the_pairs_of_a_version_fails(self):
03-pipelines/product/tests/test_gates.py:443:    def test_a_film_changed_after_judging_fails(self):
03-pipelines/product/tests/test_gates.py:450:    def test_other_receipts_fail(self):
03-pipelines/product/tests/test_gates.py:456:    def test_only_successful_product_jev_calls_in_the_log_count(self):
03-pipelines/product/tests/test_gates.py:467:    def test_the_prompt_hash_binds_the_image_and_the_options(self):
03-pipelines/product/tests/test_gates.py:492:    def test_the_shipped_records_agree_with_the_media(self):
03-pipelines/product/tests/test_gates.py:497:    def test_a_footage_swap_with_the_old_declarations_fails(self):
03-pipelines/product/tests/test_gates.py:510:    def test_a_manifest_that_names_other_media_fails(self):
03-pipelines/product/tests/test_gates.py:516:    def test_rights_that_lose_the_job_fail(self):
03-pipelines/product/tests/test_gates.py:522:    def test_a_stale_scene_hash_fails(self):
03-pipelines/product/tests/test_gates.py:527:    def test_footage_adds_a_consent_item_and_its_own_manifest_inputs(self):
03-pipelines/product/tests/test_gates.py:545:    def test_render_deps_follow_font_template_and_renderer_bytes(self):
03-pipelines/product/tests/test_gates.py:558:    def test_scene_hash_includes_the_render_dependencies(self):
03-pipelines/product/tests/test_gates.py:566:    def test_the_audio_bed_recipe_follows_the_exact_length(self):
03-pipelines/product/jevcheck.py:122:def run(*, rebuild: bool = True, root: Path | None = None, runner=None) -> dict:
03-pipelines/product/PIPELINE.md:6:a person ticks `claims.md`, approves the name and the price, and posts by hand (BRIEF rule 6).
03-pipelines/product/PIPELINE.md:24:| 4 gate | `plan.scan_scenes` over `06-templates/motion/_tools/hg7.py` | every string that can reach a frame, brand flags | refuses the build on a name or price while `name_approved` or `price_approved` is false | engine | none |
03-pipelines/product/PIPELINE.md:30:| 10 claims | `product/claims.py` | scene claim ids, `05-brand/claims.md` | `claims.md`: every on-screen line mapped to a claim and its proof | engine | a person ticks (reviewed by, date) |
03-pipelines/product/PIPELINE.md:37:- Name and price (HG7): `name_approved` and `price_approved` in `05-brand/brand.json` are false. Frames show NAME PENDING
03-pipelines/product/PIPELINE.md:45:`HUMAN-needed.json` lists them: the claims tick, phone footage, the Lyondisplay licence, the product name, the price,
03-pipelines/product/tests/test_product.py:32:    def test_good_file_passes_every_check(self):
03-pipelines/product/tests/test_product.py:36:    def test_wrong_size_codec_fps_audio_duration_bitrate_each_fail(self):
03-pipelines/product/tests/test_product.py:45:    def test_duration_ranges_differ_by_aspect(self):
03-pipelines/product/tests/test_product.py:50:    def test_foreign_watermark_tag_fails(self):
03-pipelines/product/tests/test_product.py:55:    def test_proxy_limits(self):
03-pipelines/product/tests/test_product.py:66:    def test_parse_ebur128(self):
03-pipelines/product/tests/test_product.py:70:    def test_parse_empty_log_is_none_and_fails(self):
03-pipelines/product/tests/test_product.py:75:    def test_tolerances(self):
03-pipelines/product/tests/test_product.py:87:    def test_shipped_plan_validates(self):
03-pipelines/product/tests/test_product.py:91:    def test_durations_are_whole_frames(self):
03-pipelines/product/tests/test_product.py:96:    def test_fractional_frame_duration_is_rejected(self):
03-pipelines/product/tests/test_product.py:101:    def test_total_length_limits(self):
03-pipelines/product/tests/test_product.py:109:    def test_hook_over_seven_words_and_unknown_kind_and_missing_field(self):
03-pipelines/product/tests/test_product.py:119:    def test_duplicate_ids(self):
03-pipelines/product/tests/test_product.py:124:    def test_shipped_plan_is_clean_under_hg7(self):
03-pipelines/product/tests/test_product.py:138:    def test_planted_brand_never_touches_the_real_file(self):
03-pipelines/product/tests/test_product.py:141:        self.assertIsNot(real.get("name_approved"), True)
03-pipelines/product/tests/test_product.py:142:        self.assertIsNot(planted.get("name_approved"), True)
03-pipelines/product/tests/test_product.py:146:    def test_planted_name_and_price_fail_text_gate(self):
03-pipelines/product/tests/test_product.py:153:    def test_price_field_in_a_scene_fails(self):
03-pipelines/product/tests/test_product.py:159:    def test_template_withholds_until_the_flag_is_true(self):
03-pipelines/product/tests/test_product.py:162:        off = {"name_approved": False, "price_approved": False, "name": "Halcyon Ledger"}
03-pipelines/product/tests/test_product.py:164:        on = dict(off, name_approved=True, price_approved=True)
03-pipelines/product/tests/test_product.py:168:            odd = dict(off, name_approved=val, price_approved=val)
03-pipelines/product/tests/test_product.py:171:    def test_withheld_name_never_appears_in_rendered_html(self):
03-pipelines/product/tests/test_product.py:184:    def test_hash_is_deterministic_and_sensitive(self):
03-pipelines/product/tests/test_product.py:193:    def test_hash_covers_the_whole_scene(self):
03-pipelines/product/tests/test_product.py:200:    def test_vertical_rects_cover_the_bands(self):
03-pipelines/product/tests/test_product.py:206:    def test_title_safe_insets(self):
03-pipelines/product/tests/test_product.py:210:    def test_region_max_finds_a_bright_pixel(self):
03-pipelines/product/tests/test_product.py:224:    def test_only_the_changed_scene_may_differ(self):
03-pipelines/product/tests/test_product.py:229:    def test_an_unaffected_scene_that_differs_fails(self):
03-pipelines/product/tests/test_product.py:233:    def test_a_revision_that_changed_nothing_fails(self):
03-pipelines/product/tests/test_product.py:238:    def test_framemd5_tells_identical_from_different(self):
03-pipelines/product/tests/test_product.py:259:    def test_parse_note(self):
03-pipelines/product/tests/test_product.py:264:    def test_bad_notes_are_refused(self):
03-pipelines/product/tests/test_product.py:272:    def test_apply_touches_only_the_matching_scene_in_every_format(self):
03-pipelines/product/tests/test_product.py:285:    def test_a_note_that_changes_nothing_is_refused(self):
03-pipelines/product/tests/test_product.py:294:    def test_every_behaviour_maps_to_a_capture(self):
03-pipelines/product/tests/test_product.py:302:    def test_a_missing_string_is_caught(self):
03-pipelines/product/tests/test_product.py:314:    def test_pair_time_is_inside_the_scene(self):
03-pipelines/product/tests/test_product.py:322:    def test_swap_normalises_every_aspect_and_records_state(self):
03-pipelines/product/tests/test_product.py:347:    def test_swap_refuses_short_clips_bad_kind_and_missing_files(self):
03-pipelines/product/tests/test_product.py:362:    def test_every_scene_html_carries_the_simplified_label(self):
03-pipelines/product/build.py:21:from . import checks, claims, fidelity, music, plan, procs, render, tick
03-pipelines/product/build.py:118:        {"id": "H1", "rubric": "E2", "what": "Approve the claims. Read `claims.md` against the film, then: `engine product tick request` posts a card with a digest to #agent-inbox; "
03-pipelines/product/build.py:119:         "a person named in `05-brand/people.json` replies `approve <digest>` in that thread; `engine product tick apply` records it. An agent never approves it, "
03-pipelines/product/build.py:136:         "`name_approved` and `price_approved` are set to true in `05-brand/brand.json` by a person, with the name filled in.", "who": "Alex and Devin"},
03-pipelines/product/build.py:145:        "note": "Written by `engine product build`. Lists what only a person can do. It carries no approval: the claims approval is a person's reply in Slack (`tick.py`).",
03-pipelines/product/build.py:200:        mb.add_higgsfield(BROLL_JOB, "seedance_2_0", BROLL_CREDITS, _broll_prompt(), cost_probe="reused, not regenerated: no credits spent by this run")
03-pipelines/product/build.py:248:    cl = claims.write_md(dest / "claims.md", doc, ev, hg7_findings, n, version=version, films=tick.film_hashes(dest))
03-pipelines/product/build.py:263:    atomic_write_json(dest / "scenes.json", scenes_record(doc, rendered, version="v1", extra={"flags": {k: flags[k] for k in ("name_approved", "price_approved")}}))
03-pipelines/product/plan.py:95:    return {"name_approved": brand.get("name_approved") is True, "price_approved": brand.get("price_approved") is True,
03-pipelines/product/checks.py:326:    b["name_approved"], b["price_approved"] = False, False
03-pipelines/product/checks.py:384:    flags_true = dict(flags, name_approved=True, price_approved=True, name="Halcyon Ledger")
03-pipelines/product/checks.py:386:    out = [chk("planted.text-name", "E1", "planted name fails the text gate while name_approved is false", name_hit, "gate failed it" if name_hit else "gate passed it", "fail"),

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n 'def cmd_test|def .*test|test_cmd|unittest|pytest|tick|verify|cost|write|open\\(' bin/engine.py 03-pipelines/product/cli.py 03-pipelines/product/tick.py 03-pipelines/product/tests/test_product.py 03-pipelines/product/tests/test_gates.py 03-pipelines/stills/tests/test_stills.py 03-pipelines/qc/tests/test_checks.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/qc/tests/test_checks.py:5:import unittest
03-pipelines/qc/tests/test_checks.py:24:class MathTests(unittest.TestCase):
03-pipelines/qc/tests/test_checks.py:25:    def test_edit_distance(self):
03-pipelines/qc/tests/test_checks.py:30:    def test_percentile(self):
03-pipelines/qc/tests/test_checks.py:35:    def test_align_cues_pairs_words_through_a_miss(self):
03-pipelines/qc/tests/test_checks.py:43:class QuietWordTests(unittest.TestCase):
03-pipelines/qc/tests/test_checks.py:47:    def test_all_heard_passes(self):
03-pipelines/qc/tests/test_checks.py:52:    def test_lost_negation_is_caught(self):
03-pipelines/qc/tests/test_checks.py:61:    def test_transcript_miss_with_sound_present_is_misheard_not_lost(self):
03-pipelines/qc/tests/test_checks.py:68:    def test_lost_content_word_needs_a_decision(self):
03-pipelines/qc/tests/test_checks.py:78:class OnsetTests(unittest.TestCase):
03-pipelines/qc/tests/test_checks.py:79:    def test_onset_after_pause_matches_cue_start(self):
03-pipelines/qc/tests/test_checks.py:86:    def test_late_caption_shows_up(self):
03-pipelines/qc/tests/test_checks.py:92:class SummaryTests(unittest.TestCase):
03-pipelines/qc/tests/test_checks.py:93:    def test_summary_counts_levels(self):
03-pipelines/qc/tests/test_checks.py:104:    unittest.main()
03-pipelines/qc/tests/test_checks.py:126:class ContainerTests(unittest.TestCase):
03-pipelines/qc/tests/test_checks.py:134:    def test_clean_passes_everything(self):
03-pipelines/qc/tests/test_checks.py:137:    def test_each_doctored_property_fails_its_own_check(self):
03-pipelines/qc/tests/test_checks.py:148:    def test_missing_proxy_fails_and_oversize_proxy_fails(self):
03-pipelines/qc/tests/test_checks.py:152:    def test_watermark_text_or_unread_corners_fail(self):
03-pipelines/qc/tests/test_checks.py:158:class RepeatTests(unittest.TestCase):
03-pipelines/qc/tests/test_checks.py:162:    def test_two_takes_of_one_line_fail(self):
03-pipelines/qc/tests/test_checks.py:166:    def test_near_identical_different_takes_have_high_similarity(self):
03-pipelines/qc/tests/test_checks.py:170:    def test_distinct_lines_pass(self):
03-pipelines/qc/tests/test_checks.py:176:class CaptionHelperTests(unittest.TestCase):
03-pipelines/qc/tests/test_checks.py:179:    def test_empty_frame_fails_safe_zone(self):
03-pipelines/qc/tests/test_checks.py:184:    def test_outside_band_fails_inside_passes(self):
03-pipelines/qc/tests/test_checks.py:188:    def test_contrast_uses_each_frame_and_fails_on_a_missing_read(self):
03-pipelines/qc/tests/test_checks.py:194:    def test_font_check(self):
03-pipelines/qc/tests/test_checks.py:199:    def test_overlap_frames_fail_on_three_rows_or_double_text(self):
03-pipelines/qc/tests/test_checks.py:206:    def test_ocr_phrase_threshold(self):
03-pipelines/qc/tests/test_checks.py:213:    def test_ocr_text_left_over_from_another_chunk_fails_at_once(self):
03-pipelines/qc/tests/test_checks.py:229:class VttScheduleTests(unittest.TestCase):
03-pipelines/qc/tests/test_checks.py:232:    def test_vtt_matches_and_detects_a_changed_word_or_time(self):
03-pipelines/qc/tests/test_checks.py:243:    def test_schedule_passes_when_clean(self):
03-pipelines/qc/tests/test_checks.py:247:    def test_overlapping_chunks_fail(self):
03-pipelines/qc/tests/test_checks.py:250:    def test_wrong_words_or_no_schedule_fail(self):
03-pipelines/qc/tests/test_checks.py:257:    def test_late_chunk_is_a_warning(self):
03-pipelines/qc/tests/test_checks.py:265:class HookEndingTests(unittest.TestCase):
03-pipelines/qc/tests/test_checks.py:266:    def test_day_label_strict_vs_loose(self):
03-pipelines/qc/tests/test_checks.py:273:    def test_begging_in_any_part_fails(self):
03-pipelines/qc/tests/test_checks.py:278:    def test_first_frame_goes_to_a_person_when_jev_is_down(self):
03-pipelines/qc/tests/test_checks.py:290:class RemovedWordsTests(unittest.TestCase):
03-pipelines/qc/tests/test_checks.py:298:    def test_recorded_filler_is_fine(self):
03-pipelines/qc/tests/test_checks.py:302:    def test_unrecorded_word_is_a_problem(self):
03-pipelines/qc/tests/test_checks.py:306:    def test_negation_or_undecided_content_is_a_problem(self):
03-pipelines/qc/tests/test_checks.py:316:    def test_missing_take_is_a_problem(self):
03-pipelines/qc/tests/test_checks.py:321:class PublishScanTests(unittest.TestCase):
03-pipelines/qc/tests/test_checks.py:322:    def test_real_code_is_clean(self):
03-pipelines/qc/tests/test_checks.py:327:    def test_network_import_and_posting_host_are_found(self):
03-pipelines/qc/tests/test_checks.py:331:            (Path(t) / "cut" / "x.py").write_text("import requests\n")
03-pipelines/qc/tests/test_checks.py:332:            (Path(t) / "qc" / "y.py").write_text("U = 'https://graph." + "instagram.com/v1'\n")
03-pipelines/qc/tests/test_checks.py:337:class SensitiveCheckTests(unittest.TestCase):
03-pipelines/qc/tests/test_checks.py:344:    def run_(self, s, tick=None):
03-pipelines/qc/tests/test_checks.py:345:        return by_id(ck.sensitive(s, video_sha="a" * 64, duration=30.0, tick=tick))
03-pipelines/qc/tests/test_checks.py:347:    def test_clean_scan_passes_but_the_tick_is_still_human(self):
03-pipelines/qc/tests/test_checks.py:350:        self.assertFalse(r["sensitive.human_tick"]["pass"])
03-pipelines/qc/tests/test_checks.py:351:        self.assertEqual(r["sensitive.human_tick"]["level"], "human")
03-pipelines/qc/tests/test_checks.py:353:    def test_scan_of_another_file_fails(self):
03-pipelines/qc/tests/test_checks.py:356:    def test_short_or_partial_coverage_fails(self):
03-pipelines/qc/tests/test_checks.py:360:    def test_jev_gap_fails(self):
03-pipelines/qc/tests/test_checks.py:364:    def test_excerpt_residual_or_missing_record_fails(self):
03-pipelines/qc/tests/test_checks.py:368:    def test_only_a_verified_tick_turns_the_tick_on(self):
03-pipelines/qc/tests/test_checks.py:369:        self.assertTrue(self.run_(self.scan(), {"ok": True, "approver": "devin", "digest": "d" * 64, "reasons": []})["sensitive.human_tick"]["pass"])
03-pipelines/qc/tests/test_checks.py:370:        self.assertFalse(self.run_(self.scan(), {"ok": False, "reasons": ["no approval"], "digest": None})["sensitive.human_tick"]["pass"])
03-pipelines/qc/tests/test_checks.py:371:        # a pack file named tick.json in the scan record changes nothing
03-pipelines/qc/tests/test_checks.py:372:        self.assertFalse(self.run_(self.scan(human_tick={"by": "me"}))["sensitive.human_tick"]["pass"])
03-pipelines/qc/tests/test_checks.py:376:    unittest.main()
03-pipelines/qc/tests/test_checks.py:379:class ConfirmBannedFramesTests(unittest.TestCase):
03-pipelines/qc/tests/test_checks.py:389:    def test_only_banned_phrase_frame_hits_are_second_read_and_non_frame_findings_stay(self):
03-pipelines/stills/tests/test_stills.py:7:import unittest
03-pipelines/stills/tests/test_stills.py:32:class Gates(unittest.TestCase):
03-pipelines/stills/tests/test_stills.py:33:    def test_sizes(self):
03-pipelines/stills/tests/test_stills.py:38:    def test_words_limit_is_thirty(self):
03-pipelines/stills/tests/test_stills.py:44:    def test_text_size_and_role(self):
03-pipelines/stills/tests/test_stills.py:49:    def test_hook_nine_words(self):
03-pipelines/stills/tests/test_stills.py:54:    def test_last_slide_is_question(self):
03-pipelines/stills/tests/test_stills.py:58:    def test_title_zone(self):
03-pipelines/stills/tests/test_stills.py:66:    def test_title_run_outside_zone_fails_although_block_is_inside(self):
03-pipelines/stills/tests/test_stills.py:71:    def test_title_overlapping_graphic_fails(self):
03-pipelines/stills/tests/test_stills.py:77:    def test_bounds_overflow_and_generated_text(self):
03-pipelines/stills/tests/test_stills.py:88:    def test_contrast(self):
03-pipelines/stills/tests/test_stills.py:92:    def test_contrast_uses_alpha_and_visibility(self):
03-pipelines/stills/tests/test_stills.py:100:    def test_pixel_contrast_sees_what_css_cannot(self):
03-pipelines/stills/tests/test_stills.py:119:    def test_ocr_must_find_headline_and_add_no_number(self):
03-pipelines/stills/tests/test_stills.py:126:    def test_fonts(self):
03-pipelines/stills/tests/test_stills.py:138:    def test_numbers_must_be_bound_to_a_fact_and_its_label(self):
03-pipelines/stills/tests/test_stills.py:150:    def test_number_words_are_numbers_too(self):
03-pipelines/stills/tests/test_stills.py:155:    def test_alt_text_numbers_must_come_from_the_image_or_a_fact(self):
03-pipelines/stills/tests/test_stills.py:160:    def test_alt(self):
03-pipelines/stills/tests/test_stills.py:170:    def test_jev_gate_refuses_missing_or_unverifiable_evidence(self):
03-pipelines/stills/tests/test_stills.py:176:    def test_distribution_problems_reject_nan_and_bad_sums(self):
03-pipelines/stills/tests/test_stills.py:185:class Facts(unittest.TestCase):
03-pipelines/stills/tests/test_stills.py:188:    def test_resolve(self):
03-pipelines/stills/tests/test_stills.py:195:    def test_read_review_counts(self):
03-pipelines/stills/tests/test_stills.py:198:            p.write_text("# P01 review fixes (6 BLOCK + 8 WARN)\n\n13 of 14 findings were fully fixed.\nNo finding was false.\n")
03-pipelines/stills/tests/test_stills.py:201:            p.write_text("# P01 review fixes (6 BLOCK + 8 WARN)\n\n13 of 15 findings were fully fixed.\n")
03-pipelines/stills/tests/test_stills.py:204:            p.write_text("no heading\n")
03-pipelines/stills/tests/test_stills.py:209:class Templates(unittest.TestCase):
03-pipelines/stills/tests/test_stills.py:210:    def test_fill_escapes_and_raw(self):
03-pipelines/stills/tests/test_stills.py:213:    def test_fill_missing_value_is_an_error(self):
03-pipelines/stills/tests/test_stills.py:217:    def test_word_counter(self):
03-pipelines/stills/tests/test_stills.py:222:class JevLib(unittest.TestCase):
03-pipelines/stills/tests/test_stills.py:223:    def test_shuffle_is_stable_and_keeps_truth(self):
03-pipelines/stills/tests/test_stills.py:231:    def test_choice_of(self):
03-pipelines/stills/tests/test_stills.py:237:    def test_ask_with_runner_logs_and_returns(self):
03-pipelines/stills/tests/test_stills.py:242:    def test_ask_raises_on_bad_output(self):
03-pipelines/stills/tests/test_stills.py:248:    def test_default_prompt_is_clean(self):
03-pipelines/stills/tests/test_stills.py:251:    def test_prompt_with_person_or_ui_is_refused(self):
03-pipelines/stills/tests/test_stills.py:256:    def test_parse_credits_and_balance(self):
03-pipelines/stills/tests/test_stills.py:262:    def test_parse_job_id_is_strict(self):
03-pipelines/stills/tests/test_stills.py:272:    def test_names_cannot_leave_the_clip_folder(self):
03-pipelines/stills/tests/test_stills.py:284:    def test_frame_times(self):
03-pipelines/stills/tests/test_stills.py:287:    def test_judge_frames_hg6(self):
03-pipelines/stills/tests/test_stills.py:298:    def test_judge_frames_rejects_nan_none_and_out_of_range(self):
03-pipelines/stills/tests/test_stills.py:306:    def test_audio_track_fails_hg6(self):
03-pipelines/stills/tests/test_stills.py:313:    def test_bind_record_refuses_another_prompt_or_model(self):
03-pipelines/stills/tests/test_stills.py:321:    def test_spend_gate_refuses_without_cost_probe_or_package(self):
03-pipelines/stills/tests/test_stills.py:328:                        cost_probe="22.5 credits", execute=False)
03-pipelines/stills/tests/test_stills.py:331:    def test_spend_gate_allows_with_probe_and_refuses_over_package_cap(self):
03-pipelines/stills/tests/test_stills.py:334:                        model="seedance_2_0", cost_probe="22.5 credits", execute=False)
03-pipelines/stills/tests/test_stills.py:337:                         model="seedance_2_0", cost_probe="151 credits", execute=False)
03-pipelines/stills/tests/test_stills.py:358:        if args[:2] == ["generate", "cost"]:
03-pipelines/stills/tests/test_stills.py:359:            return "This generation costs 22.5 credits"
03-pipelines/stills/tests/test_stills.py:398:            f.write_bytes(b"\x89PNG fake frame %d" % i)
03-pipelines/stills/tests/test_stills.py:404:        dst.write_bytes(b"fake mp4 bytes " * 1000)
03-pipelines/stills/tests/test_stills.py:425:    def test_happy_path_books_credits_before_create_and_binds_the_job_id(self):
03-pipelines/stills/tests/test_stills.py:444:    def test_rerun_after_success_spends_nothing_and_creates_nothing(self):
03-pipelines/stills/tests/test_stills.py:451:    def test_create_timeout_keeps_one_reservation_and_never_creates_twice(self):
03-pipelines/stills/tests/test_stills.py:472:    def test_unparseable_create_output_is_reconciled_not_repeated(self):
03-pipelines/stills/tests/test_stills.py:481:    def test_reconcile_with_no_job_needs_the_explicit_flag_and_books_nothing(self):
03-pipelines/stills/tests/test_stills.py:494:    def test_two_matching_jobs_are_not_guessed(self):
03-pipelines/stills/tests/test_stills.py:503:    def test_package_cap_refuses_before_create(self):
03-pipelines/stills/tests/test_stills.py:506:                   model=broll.MODEL, cost_probe="140 credits", execute=True)
03-pipelines/stills/tests/test_stills.py:512:    def test_failed_job_keeps_the_ledger_row_and_registers_nothing(self):
03-pipelines/stills/tests/test_stills.py:522:    def test_clip_with_audio_is_not_registered(self):
03-pipelines/stills/tests/test_stills.py:528:    def test_wrong_size_clip_is_not_registered(self):
03-pipelines/stills/tests/test_stills.py:532:    def test_second_run_on_a_locked_folder_is_refused(self):
03-pipelines/stills/tests/test_stills.py:540:    def test_changed_prompt_cannot_reuse_a_booked_folder(self):
03-pipelines/stills/tests/test_stills.py:546:    def test_legacy_folder_is_adopted_without_spending(self):
03-pipelines/stills/tests/test_stills.py:551:                   model=broll.MODEL, cost_probe="22.5 credits", execute=True)
03-pipelines/stills/tests/test_stills.py:554:        (d / "create.json").write_text(json.dumps({"job_id": FakeHF.JID}))
03-pipelines/stills/tests/test_stills.py:559:        self.assertEqual((hf.count("create"), hf.count("cost")), (0, 0))
03-pipelines/stills/tests/test_stills.py:561:    def test_legacy_folder_with_a_job_for_another_prompt_is_refused(self):
03-pipelines/stills/tests/test_stills.py:566:        (d / "create.json").write_text(json.dumps({"job_id": FakeHF.JID}))
03-pipelines/stills/tests/test_stills.py:572:    def test_cover_vars_cannot_inject_css_or_markup(self):
03-pipelines/stills/tests/test_stills.py:580:    def test_beat_problems_run_hg7_over_every_string_and_the_vars(self):
03-pipelines/stills/tests/test_stills.py:591:    def test_build_refuses_before_writing_anything(self):
03-pipelines/stills/tests/test_stills.py:601:        (dst / "beat.json").write_text(json.dumps(beat))
03-pipelines/stills/tests/test_stills.py:608:    unittest.main()
03-pipelines/product/tick.py:1:"""The human claims tick (rubric E2): a person approves, an agent never does and a typed name proves nothing.
03-pipelines/product/tick.py:4:  1. `engine product tick request` posts a card with a 12-hex digest to #agent-inbox and records the thread in
03-pipelines/product/tick.py:5:     `claims-tick-request.json`. The digest binds the film files of the version (all three formats) and the claims.md
03-pipelines/product/tick.py:6:     body (the tick section excluded), so any change to a film or a claim line makes an older approval void.
03-pipelines/product/tick.py:8:  3. `engine product tick apply` reads the thread, checks the author (human Slack ID, not a bot), the digest, the age
03-pipelines/product/tick.py:9:     limit and any later reject or revoke, and writes `claims-tick.json`.
03-pipelines/product/tick.py:11:hand-written or stale `claims-tick.json`, a tick copied from v1 to v2 or a tick left over after a re-render does not count.
03-pipelines/product/tick.py:24:from _lib.atomic import atomic_write_json
03-pipelines/product/tick.py:31:TICK_MARK = "## Human tick (E2)"
03-pipelines/product/tick.py:32:REQUEST_NAME = "claims-tick-request.json"
03-pipelines/product/tick.py:33:TICK_NAME = "claims-tick.json"
03-pipelines/product/tick.py:38:    """claims.md without its tick section."""
03-pipelines/product/tick.py:59:        f"Claims tick needed (E2): product film {version}. A person reads claims.md against the film before it can be posted.",
03-pipelines/product/tick.py:79:        raise RuntimeError("the claims-tick card was not posted to #agent-inbox")
03-pipelines/product/tick.py:83:    atomic_write_json(dest / REQUEST_NAME, rec)
03-pipelines/product/tick.py:133:    """Read the thread; write claims-tick.json only when a person approved the digest of the files as they are now."""
03-pipelines/product/tick.py:137:        return False, "no tick request: run `engine product tick request`"
03-pipelines/product/tick.py:145:    atomic_write_json(dest / TICK_NAME, {"schema": "product-tick-1", "version": version, "digest": cur, "request": {k: req[k] for k in ("channel", "ts", "digest")},
03-pipelines/product/tick.py:150:def verify(dest: Path, version: str, *, reader: Reader | None = None, people: dict | None = None, now: datetime | None = None) -> tuple[bool, str]:
03-pipelines/product/tick.py:151:    """True only when claims-tick.json binds the files on disk now AND the approving reply is still in the thread (checked live)."""
03-pipelines/product/tick.py:154:        return False, "no claims-tick.json"
03-pipelines/product/tick.py:161:        return False, f"the tick is for {t.get('version')}, not {version}"
03-pipelines/product/tick.py:163:        return False, f"the tick binds {t.get('digest')}; the films and claims are now {cur}"
03-pipelines/product/tick.py:166:        return False, "the request in the tick is for other files"
03-pipelines/product/tick.py:172:    # The age limit applies when the tick is recorded (`apply`); a recorded approval stays valid until it is revoked or the files change.
03-pipelines/product/tick.py:178:        return False, "the approval in the thread is not the one the tick records"
03-pipelines/product/tests/test_gates.py:12:import unittest
03-pipelines/product/tests/test_gates.py:15:from unittest import mock
03-pipelines/product/tests/test_gates.py:19:from product import build, capture, checks, claims, fidelity, jevcheck, plan, procs, qc, revise, tick
03-pipelines/product/tests/test_gates.py:44:class Procs(unittest.TestCase):
03-pipelines/product/tests/test_gates.py:47:    def test_billed_keys_never_reach_a_child(self):
03-pipelines/product/tests/test_gates.py:52:    def test_a_timeout_kills_the_descendants_too(self):
03-pipelines/product/tests/test_gates.py:64:    def test_env_argument_is_refused(self):
03-pipelines/product/tests/test_gates.py:68:    def test_hg7_ocr_and_ffmpeg_go_through_procs(self):
03-pipelines/product/tests/test_gates.py:73:class CaptureDestination(unittest.TestCase):
03-pipelines/product/tests/test_gates.py:76:    def test_live_origin_is_refused(self):
03-pipelines/product/tests/test_gates.py:82:    def test_loopback_and_listed_demo_origin_are_allowed(self):
03-pipelines/product/tests/test_gates.py:89:    def test_the_shipped_origin_list_is_empty(self):
03-pipelines/product/tests/test_gates.py:92:    def test_page_without_the_invented_tenant_is_refused_and_nothing_is_clicked(self):
03-pipelines/product/tests/test_gates.py:99:    def test_redirect_or_error_status_is_refused(self):
03-pipelines/product/tests/test_gates.py:104:    def test_demo_page_passes_and_records_the_served_build(self):
03-pipelines/product/tests/test_gates.py:112:class MirrorTraversal(unittest.TestCase):
03-pipelines/product/tests/test_gates.py:115:    def test_safe_target_rejects_every_escape(self):
03-pipelines/product/tests/test_gates.py:126:    def test_mirror_page_never_writes_outside_and_records_the_rejected_reference(self):
03-pipelines/product/tests/test_gates.py:142:class FidelityDenominator(unittest.TestCase):
03-pipelines/product/tests/test_gates.py:145:    def test_removing_receipts_cannot_raise_the_score(self):
03-pipelines/product/tests/test_gates.py:154:            rp.write_text(json.dumps(rec))
03-pipelines/product/tests/test_gates.py:160:    def test_build_problems_name_each_gap(self):
03-pipelines/product/tests/test_gates.py:168:    def test_source_evidence_needs_a_recorded_revision(self):
03-pipelines/product/tests/test_gates.py:173:class Timelines(unittest.TestCase):
03-pipelines/product/tests/test_gates.py:179:    def test_timeline_problems(self):
03-pipelines/product/tests/test_gates.py:186:    def test_identity_checks_fail_when_the_report_has_problems_or_misses_the_changed_scene(self):
03-pipelines/product/tests/test_gates.py:193:    @unittest.skipUnless(HAVE_FFMPEG, "ffmpeg not installed")
03-pipelines/product/tests/test_gates.py:194:    def test_a_truncated_or_mismatched_timeline_is_a_problem_not_a_shorter_comparison(self):
03-pipelines/product/tests/test_gates.py:212:    def test_changed_set_is_derived_from_the_plans(self):
03-pipelines/product/tests/test_gates.py:218:    def test_mismatched_scene_lists_are_refused(self):
03-pipelines/product/tests/test_gates.py:232:    def test_caption_words_are_parsed_and_noise_is_dropped(self):
03-pipelines/product/tests/test_gates.py:236:    def test_caption_in_a_forbidden_band_is_a_violation(self):
03-pipelines/product/tests/test_gates.py:244:    def test_the_safe_zone_check_looks_at_hook_scenes(self):
03-pipelines/product/tests/test_gates.py:251:class ClaimsGate(unittest.TestCase):
03-pipelines/product/tests/test_gates.py:261:            claims.write_md(p, cls.doc, cls.ev, [], 10, version="v1", films=cls.films)
03-pipelines/product/tests/test_gates.py:264:    def test_the_real_table_validates(self):
03-pipelines/product/tests/test_gates.py:267:    def test_a_fragment_is_not_a_table(self):
03-pipelines/product/tests/test_gates.py:271:    def test_a_ticked_box_changes_nothing(self):
03-pipelines/product/tests/test_gates.py:272:        ticked = self.text.replace("- [ ] Reviewed", "- [x] Reviewed")
03-pipelines/product/tests/test_gates.py:273:        self.assertEqual(tick.body(ticked), tick.body(self.text))
03-pipelines/product/tests/test_gates.py:275:    def test_a_changed_line_is_caught(self):
03-pipelines/product/tests/test_gates.py:280:    def test_an_unknown_claim_id_cannot_build(self):
03-pipelines/product/tests/test_gates.py:286:    def test_a_scene_with_no_claim_cannot_build(self):
03-pipelines/product/tests/test_gates.py:294:    def test_failing_evidence_fails_the_row_even_when_the_file_says_yes(self):
03-pipelines/product/tests/test_gates.py:301:    def test_every_format_lists_its_own_lines(self):
03-pipelines/product/tests/test_gates.py:308:class TickGate(unittest.TestCase):
03-pipelines/product/tests/test_gates.py:309:    """BLOCK 1: the human tick is a person's reply in the allowlisted Slack thread, bound to the film bytes and the claims."""
03-pipelines/product/tests/test_gates.py:317:            (self.d / name).write_bytes(f"film {n}".encode())
03-pipelines/product/tests/test_gates.py:318:        (self.d / "claims.md").write_text("# Claims\n\n| C01 | claim |\n\n" + tick.TICK_MARK + "\n\nOpen.\n- [ ] Reviewed\n")
03-pipelines/product/tests/test_gates.py:320:        self.req = tick.post_request(self.d, "v1", poster=lambda card: (True, self.TS))
03-pipelines/product/tests/test_gates.py:336:        return tick.apply(self.d, version, reader=self.reader(*replies), people=self.people, now=now or self.now)
03-pipelines/product/tests/test_gates.py:338:    def test_a_posting_failure_is_an_error(self):
03-pipelines/product/tests/test_gates.py:340:            tick.post_request(self.d, "v1", poster=lambda card: (False, None))
03-pipelines/product/tests/test_gates.py:342:    def test_nothing_in_the_thread_records_nothing(self):
03-pipelines/product/tests/test_gates.py:345:        self.assertFalse((self.d / tick.TICK_NAME).exists())
03-pipelines/product/tests/test_gates.py:347:    def test_a_person_in_people_json_approves_and_the_tick_verifies(self):
03-pipelines/product/tests/test_gates.py:350:        ok2, why2 = tick.verify(self.d, "v1", reader=self.reader(self.human()), people=self.people, now=self.now)
03-pipelines/product/tests/test_gates.py:353:    def test_replies_that_must_not_count(self):
03-pipelines/product/tests/test_gates.py:366:            self.assertFalse((self.d / tick.TICK_NAME).exists(), label)
03-pipelines/product/tests/test_gates.py:368:    def test_a_later_reject_or_revoke_cancels_the_approval(self):
03-pipelines/product/tests/test_gates.py:373:    def test_an_old_approval_is_refused_at_apply(self):
03-pipelines/product/tests/test_gates.py:378:    def test_changing_a_film_byte_voids_the_approval(self):
03-pipelines/product/tests/test_gates.py:380:        (self.d / build.OUT_NAMES["1x1"]).write_bytes(b"film 1x1 revised")
03-pipelines/product/tests/test_gates.py:381:        ok, why = tick.verify(self.d, "v1", reader=self.reader(self.human()), people=self.people, now=self.now)
03-pipelines/product/tests/test_gates.py:385:    def test_changing_a_claim_line_voids_the_approval(self):
03-pipelines/product/tests/test_gates.py:387:        (self.d / "claims.md").write_text((self.d / "claims.md").read_text().replace("| claim |", "| claim, reworded |"))
03-pipelines/product/tests/test_gates.py:388:        self.assertFalse(tick.verify(self.d, "v1", reader=self.reader(self.human()), people=self.people, now=self.now)[0])
03-pipelines/product/tests/test_gates.py:390:    def test_a_v1_tick_is_not_a_v2_tick(self):
03-pipelines/product/tests/test_gates.py:392:        ok, why = tick.verify(self.d, "v2", reader=self.reader(self.human()), people=self.people, now=self.now)
03-pipelines/product/tests/test_gates.py:396:    def test_a_forged_tick_file_fails_without_the_reply(self):
03-pipelines/product/tests/test_gates.py:398:        ok, _ = tick.verify(self.d, "v1", reader=self.reader(), people=self.people, now=self.now)       # the reply is gone from the thread
03-pipelines/product/tests/test_gates.py:400:        forged = {"schema": "product-tick-1", "version": "v1", "digest": self.digest, "request": {"channel": self.req["channel"], "ts": self.TS, "digest": self.digest},
03-pipelines/product/tests/test_gates.py:402:        (self.d / tick.TICK_NAME).write_text(json.dumps(forged))
03-pipelines/product/tests/test_gates.py:403:        self.assertFalse(tick.verify(self.d, "v1", reader=self.reader(self.human(user="U0UNKNOWN99")), people=self.people, now=self.now)[0])
03-pipelines/product/tests/test_gates.py:405:    def test_a_ticked_box_in_claims_md_is_never_read(self):
03-pipelines/product/tests/test_gates.py:406:        (self.d / "claims.md").write_text((self.d / "claims.md").read_text().replace("- [ ]", "- [x]"))
03-pipelines/product/tests/test_gates.py:407:        self.assertFalse(tick.verify(self.d, "v1", reader=self.reader(), people=self.people, now=self.now)[0])
03-pipelines/product/tests/test_gates.py:409:    def test_an_unreadable_thread_fails_closed(self):
03-pipelines/product/tests/test_gates.py:412:        self.assertFalse(tick.apply(self.d, "v1", reader=boom, people=self.people, now=self.now)[0])
03-pipelines/product/tests/test_gates.py:415:class JevEvidence(unittest.TestCase):
03-pipelines/product/tests/test_gates.py:422:    def test_a_missing_or_wrong_schema_fails(self):
03-pipelines/product/tests/test_gates.py:427:    @unittest.skipUnless(HAVE_SHIPPED, "no shipped outputs")
03-pipelines/product/tests/test_gates.py:428:    def test_zero_pairs_with_passed_true_fails(self):
03-pipelines/product/tests/test_gates.py:434:    @unittest.skipUnless(HAVE_SHIPPED and (OUT / "jev.json").is_file(), "no shipped jev.json")
03-pipelines/product/tests/test_gates.py:435:    def test_dropping_the_pairs_of_a_version_fails(self):
03-pipelines/product/tests/test_gates.py:442:    @unittest.skipUnless(HAVE_SHIPPED and (OUT / "jev.json").is_file(), "no shipped jev.json")
03-pipelines/product/tests/test_gates.py:443:    def test_a_film_changed_after_judging_fails(self):
03-pipelines/product/tests/test_gates.py:449:    @unittest.skipUnless(HAVE_SHIPPED and (OUT / "jev.json").is_file(), "no shipped jev.json")
03-pipelines/product/tests/test_gates.py:450:    def test_other_receipts_fail(self):
03-pipelines/product/tests/test_gates.py:456:    def test_only_successful_product_jev_calls_in_the_log_count(self):
03-pipelines/product/tests/test_gates.py:462:            p.write_text("\n".join([row("good"), row("failed", status="error"), row("wronghost", hosts=["x"]), row("otherpipe", pipeline="stills"),
03-pipelines/product/tests/test_gates.py:467:    def test_the_prompt_hash_binds_the_image_and_the_options(self):
03-pipelines/product/tests/test_gates.py:475:@unittest.skipUnless(HAVE_SHIPPED, "no shipped outputs")
03-pipelines/product/tests/test_gates.py:476:class MediaDeclarations(unittest.TestCase):
03-pipelines/product/tests/test_gates.py:492:    def test_the_shipped_records_agree_with_the_media(self):
03-pipelines/product/tests/test_gates.py:497:    def test_a_footage_swap_with_the_old_declarations_fails(self):
03-pipelines/product/tests/test_gates.py:501:        clip.write_bytes(b"footage bytes")
03-pipelines/product/tests/test_gates.py:510:    def test_a_manifest_that_names_other_media_fails(self):
03-pipelines/product/tests/test_gates.py:513:        (self.v / "manifest.json").write_text(json.dumps(m))
03-pipelines/product/tests/test_gates.py:516:    def test_rights_that_lose_the_job_fail(self):
03-pipelines/product/tests/test_gates.py:519:        (self.v / "rights.json").write_text(json.dumps(r))
03-pipelines/product/tests/test_gates.py:522:    def test_a_stale_scene_hash_fails(self):
03-pipelines/product/tests/test_gates.py:527:    def test_footage_adds_a_consent_item_and_its_own_manifest_inputs(self):
03-pipelines/product/tests/test_gates.py:535:class CacheKeys(unittest.TestCase):
03-pipelines/product/tests/test_gates.py:540:        (base / plan.FONTS_REL / "a.woff2").write_bytes(font)
03-pipelines/product/tests/test_gates.py:542:        (base / plan.TEMPLATE_REL).write_bytes(template)
03-pipelines/product/tests/test_gates.py:545:    def test_render_deps_follow_font_template_and_renderer_bytes(self):
03-pipelines/product/tests/test_gates.py:558:    def test_scene_hash_includes_the_render_dependencies(self):
03-pipelines/product/tests/test_gates.py:566:    def test_the_audio_bed_recipe_follows_the_exact_length(self):
03-pipelines/product/tests/test_gates.py:572:    unittest.main()
03-pipelines/product/tests/test_product.py:9:import unittest
03-pipelines/product/tests/test_product.py:31:class ContainerChecks(unittest.TestCase):
03-pipelines/product/tests/test_product.py:32:    def test_good_file_passes_every_check(self):
03-pipelines/product/tests/test_product.py:36:    def test_wrong_size_codec_fps_audio_duration_bitrate_each_fail(self):
03-pipelines/product/tests/test_product.py:45:    def test_duration_ranges_differ_by_aspect(self):
03-pipelines/product/tests/test_product.py:50:    def test_foreign_watermark_tag_fails(self):
03-pipelines/product/tests/test_product.py:55:    def test_proxy_limits(self):
03-pipelines/product/tests/test_product.py:63:class Loudness(unittest.TestCase):
03-pipelines/product/tests/test_product.py:66:    def test_parse_ebur128(self):
03-pipelines/product/tests/test_product.py:70:    def test_parse_empty_log_is_none_and_fails(self):
03-pipelines/product/tests/test_product.py:75:    def test_tolerances(self):
03-pipelines/product/tests/test_product.py:82:class PlanGates(unittest.TestCase):
03-pipelines/product/tests/test_product.py:87:    def test_shipped_plan_validates(self):
03-pipelines/product/tests/test_product.py:91:    def test_durations_are_whole_frames(self):
03-pipelines/product/tests/test_product.py:96:    def test_fractional_frame_duration_is_rejected(self):
03-pipelines/product/tests/test_product.py:101:    def test_total_length_limits(self):
03-pipelines/product/tests/test_product.py:109:    def test_hook_over_seven_words_and_unknown_kind_and_missing_field(self):
03-pipelines/product/tests/test_product.py:119:    def test_duplicate_ids(self):
03-pipelines/product/tests/test_product.py:124:    def test_shipped_plan_is_clean_under_hg7(self):
03-pipelines/product/tests/test_product.py:130:class PlantedNameAndPrice(unittest.TestCase):
03-pipelines/product/tests/test_product.py:138:    def test_planted_brand_never_touches_the_real_file(self):
03-pipelines/product/tests/test_product.py:146:    def test_planted_name_and_price_fail_text_gate(self):
03-pipelines/product/tests/test_product.py:153:    def test_price_field_in_a_scene_fails(self):
03-pipelines/product/tests/test_product.py:159:    def test_template_withholds_until_the_flag_is_true(self):
03-pipelines/product/tests/test_product.py:171:    def test_withheld_name_never_appears_in_rendered_html(self):
03-pipelines/product/tests/test_product.py:183:class SceneHash(unittest.TestCase):
03-pipelines/product/tests/test_product.py:184:    def test_hash_is_deterministic_and_sensitive(self):
03-pipelines/product/tests/test_product.py:193:    def test_hash_covers_the_whole_scene(self):
03-pipelines/product/tests/test_product.py:199:class Safezones(unittest.TestCase):
03-pipelines/product/tests/test_product.py:200:    def test_vertical_rects_cover_the_bands(self):
03-pipelines/product/tests/test_product.py:206:    def test_title_safe_insets(self):
03-pipelines/product/tests/test_product.py:210:    def test_region_max_finds_a_bright_pixel(self):
03-pipelines/product/tests/test_product.py:219:class IdentityLogic(unittest.TestCase):
03-pipelines/product/tests/test_product.py:224:    def test_only_the_changed_scene_may_differ(self):
03-pipelines/product/tests/test_product.py:229:    def test_an_unaffected_scene_that_differs_fails(self):
03-pipelines/product/tests/test_product.py:233:    def test_a_revision_that_changed_nothing_fails(self):
03-pipelines/product/tests/test_product.py:237:    @unittest.skipUnless(HAVE_FFMPEG, "ffmpeg not installed")
03-pipelines/product/tests/test_product.py:238:    def test_framemd5_tells_identical_from_different(self):
03-pipelines/product/tests/test_product.py:256:class ReviewerNote(unittest.TestCase):
03-pipelines/product/tests/test_product.py:259:    def test_parse_note(self):
03-pipelines/product/tests/test_product.py:264:    def test_bad_notes_are_refused(self):
03-pipelines/product/tests/test_product.py:272:    def test_apply_touches_only_the_matching_scene_in_every_format(self):
03-pipelines/product/tests/test_product.py:285:    def test_a_note_that_changes_nothing_is_refused(self):
03-pipelines/product/tests/test_product.py:292:@unittest.skipUnless((REAL / capture.CAPTURE_REL / "receipts.json").is_file(), "no capture in this checkout (assets are shared storage)")
03-pipelines/product/tests/test_product.py:293:class Fidelity(unittest.TestCase):
03-pipelines/product/tests/test_product.py:294:    def test_every_behaviour_maps_to_a_capture(self):
03-pipelines/product/tests/test_product.py:302:    def test_a_missing_string_is_caught(self):
03-pipelines/product/tests/test_product.py:310:            (dst / first["dom_text"]).write_text("empty page")   # no longer matches the receipt hash or the strings
03-pipelines/product/tests/test_product.py:314:    def test_pair_time_is_inside_the_scene(self):
03-pipelines/product/tests/test_product.py:320:@unittest.skipUnless(HAVE_FFMPEG, "ffmpeg not installed")
03-pipelines/product/tests/test_product.py:321:class FootageSwap(unittest.TestCase):
03-pipelines/product/tests/test_product.py:322:    def test_swap_normalises_every_aspect_and_records_state(self):
03-pipelines/product/tests/test_product.py:347:    def test_swap_refuses_short_clips_bad_kind_and_missing_files(self):
03-pipelines/product/tests/test_product.py:361:class Labels(unittest.TestCase):
03-pipelines/product/tests/test_product.py:362:    def test_every_scene_html_carries_the_simplified_label(self):
03-pipelines/product/tests/test_product.py:374:    unittest.main()
bin/engine.py:77:        prog="engine", description="ZS marketing engine: run pipelines, check the data, verify manifests.",
bin/engine.py:79:               "writes a folder with manifest.json; data/*.jsonl is the durable record.")
03-pipelines/product/cli.py:74:def cmd_tick(a) -> int:
03-pipelines/product/cli.py:75:    from product import plan, tick
03-pipelines/product/cli.py:80:            _print(tick.post_request(dest, a.version))
03-pipelines/product/cli.py:82:            print(f"engine product tick request: {exc}", file=sys.stderr)
03-pipelines/product/cli.py:86:        ok, why = tick.apply(dest, a.version)
03-pipelines/product/cli.py:88:        ok, why = tick.verify(dest, a.version)
03-pipelines/product/cli.py:99:    p = sub.add_parser("build", help="gate the plan, render 16:9 / 9:16 / 1:1, write scenes.json, fidelity.md, claims.md, manifest")
03-pipelines/product/cli.py:103:    p.add_argument("--no-rebuild", action="store_true", help="do not rewrite fidelity.md and the manifest afterwards")
03-pipelines/product/cli.py:119:    p = sub.add_parser("tick", help="the claims approval (E2): `request` posts the card, a person replies `approve <digest>`, `apply` records it, `verify` re-reads it")
03-pipelines/product/cli.py:120:    p.add_argument("action", choices=["request", "apply", "verify"])
03-pipelines/product/cli.py:122:    p.set_defaults(func=cmd_tick)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/product/jevcheck.py | sed -n '1,240p' && nl -ba 03-pipelines/product/fidelity.py | sed -n '1,175p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""engine product jev: Jev judges whether each rendered scene shows the same product state as its real capture.
     2	
     3	The matrix is every delivered version (v1, v2) x every format (16:9, 9:16, 1:1) x every scene that draws a captured state.
     4	For each cell Jev gets the real screenshot and, separately, the frame of that scene where its end state is on screen. Each time it picks
     5	which of six descriptions (one per state, all plausible for this product) matches the image. A cell is consistent when Jev's top choice is
     6	the true state for BOTH images, with a clear margin and a valid probability distribution. In each (version, format) the film's picks must
     7	differ from each other, so the check cannot pass by picking one answer every time. Jev cannot write text; the descriptions are ours.
     8	
     9	`validate()` is the gate `engine product check` uses. It trusts nothing in jev.json: it recomputes the expected cells from the shipped
    10	scenes, regenerates every frame from the shipped films and compares digests, recomputes each call's prompt hash (which contains the image
    11	digest) and requires a matching successful `jev-mcp` call in the engine run log. This binds the result to the exact films and captures and
    12	to real calls, but it is not cryptographic: the run log is a local file, so a person with write access to both files could still forge both.
    13	"""
    14	from __future__ import annotations
    15	
    16	import hashlib
    17	import json
    18	import time
    19	from pathlib import Path
    20	
    21	from _lib import runlog
    22	from _lib.atomic import atomic_write_json
    23	from _lib.hashing import sha256_file
    24	from _lib.paths import engine_root
    25	
    26	from stills import jevlib
    27	
    28	from . import capture, checks, fidelity, plan
    29	
    30	SCHEMA = "product-jev-2"
    31	MIN_PROB = 0.5
    32	JEV_RESIZE = {"16x9": (1440, 810), "9x16": (810, 1440), "1x1": (1080, 1080)}
    33	SHOT_RESIZE = {"default": (1440, 900), "phone-inbox": (720, 1558)}
    34	SEED = "product-jev-v1"
    35	
    36	DESCRIPTIONS = {
    37	    "inbox-list": "A wide landscape screen showing a list of customer conversations (rows with a name and status chips such as Needs reply), with no single thread open and no phone.",
    38	    "thread-open": "One customer's conversation open: their request with a booked showroom visit, and an empty reply box with a Save draft button below it.",
    39	    "draft-saved": "A reply that has been saved as a draft and is waiting, with Discard and Approve and queue buttons offered.",
    40	    "approved-queued": "The same reply after approval: marked Approved and queued, and no approve button left to press.",
    41	    "agents": "A page of helpers: a card for a helper that follows up on website requests, with a note that nothing they write is sent until an owner approves it.",
    42	    "phone-inbox": "A narrow, tall, portrait phone-sized screen showing the conversation list in one column, with a row of tabs at the bottom.",
    43	}
    44	
    45	
    46	
    47	class JevCheckError(RuntimeError):
    48	    pass
    49	
    50	
    51	def question(key: str, options: dict[str, str]) -> dict:
    52	    return {"type": "choice",
    53	            "instructions": ("The image in state key %s shows one screen of a small business's customer inbox product (it may be a real screenshot "
    54	                             "or a drawn recreation of one). Which option describes the screen shown? Pick the one whose every detail matches; "
    55	                             "the options describe different screens of the same product." % key),
    56	            "criteria": dict(options)}
    57	
    58	
    59	def labels_and_maps() -> tuple[dict[str, str], dict[str, str], dict[str, str]]:
    60	    """(labels {opt: description}, label_of {state: opt}, state_of {opt: state}); one stable label per state, the same options in every question."""
    61	    options, _ = jevlib.shuffled_options(DESCRIPTIONS["inbox-list"], [v for k, v in DESCRIPTIONS.items() if k != "inbox-list"], seed=SEED)
    62	    labels = {f"opt{n + 1}": d for n, d in enumerate(options.values())}
    63	    label_of = {state: next(k for k, v in labels.items() if v == d) for state, d in DESCRIPTIONS.items()}
    64	    return labels, label_of, {v: k for k, v in label_of.items()}
    65	
    66	
    67	def ref_of(who: str, image_sha: str) -> str:
    68	    """The state key sent with an image. It carries the image's digest, so the logged prompt hash binds the call to the exact image."""
    69	    return f"{who}-{image_sha[:16]}"
    70	
    71	
    72	def prompt_sha(ref: str, labels: dict[str, str]) -> str:
    73	    """The hash `jevlib.ask` logs for a call: sha256 of json.dumps({state, questions})."""
    74	    prompt = json.dumps({"state": {"img": ref}, "questions": {"q": question("img", labels)}})
    75	    return hashlib.sha256(prompt.encode()).hexdigest()
    76	
    77	
    78	def frame_for(video: Path, t: float, dest: Path, size: tuple[int, int]) -> Path:
    79	    raw = checks.frame_png(video, t, dest.with_suffix(".raw.png"))
    80	    return jevlib.resize_png(raw, dest, size[0], size[1], flags="area")
    81	
    82	
    83	def version_dirs(root: Path) -> list[tuple[str, Path]]:
    84	    out = root / plan.OUT_REL
    85	    vs = [("v1", out)]
    86	    if (out / "v2" / "scenes.json").is_file():
    87	        vs.append(("v2", out / "v2"))
    88	    return vs
    89	
    90	
    91	def cells(root: Path) -> list[dict]:
    92	    """Every cell of the matrix, from the shipped scenes.json of each version."""
    93	    from . import build
    94	    out = []
    95	    for version, vdir in version_dirs(root):
    96	        doc = json.loads((vdir / "scenes.json").read_text())
    97	        for aspect, fmt in doc["formats"].items():
    98	            tl = {t["id"]: t for t in fmt.get("timeline", [])}
    99	            for spec in fmt["scenes"]:
   100	                if spec.get("capture"):
   101	                    if spec["id"] not in tl:
   102	                        raise JevCheckError(f"{version}/{aspect}/{spec['id']} has no timeline entry: build first")
   103	                    out.append({"version": version, "vdir": vdir, "aspect": aspect, "spec": spec, "timeline": tl[spec["id"]],
   104	                                "film": vdir / build.OUT_NAMES[aspect]})
   105	    return out
   106	
   107	
   108	def shot_size(state: str) -> tuple[int, int]:
   109	    return SHOT_RESIZE.get(state, SHOT_RESIZE["default"])
   110	
   111	
   112	def cell_images(root: Path, cell: dict, receipt: dict, work: Path) -> tuple[Path, Path, float]:
   113	    """(capture png, film png, time) for one cell, resized for Jev."""
   114	    st = cell["spec"]["capture"]
   115	    t = cell["timeline"]["start"] + fidelity.pair_frame_time(cell["spec"])
   116	    stem = f"{cell['version']}-{cell['aspect']}-{cell['spec']['id']}"
   117	    film_png = frame_for(cell["film"], t, work / f"{stem}-film.png", JEV_RESIZE[cell["aspect"]])
   118	    shot_png = jevlib.resize_png(root / capture.CAPTURE_REL / receipt["screenshot"], work / f"{stem}-capture.png", *shot_size(st), flags="area")
   119	    return shot_png, film_png, round(t, 3)
   120	
   121	
   122	def run(*, rebuild: bool = True, root: Path | None = None, runner=None) -> dict:
   123	    from . import build
   124	    root = root or engine_root()
   125	    out = root / plan.OUT_REL
   126	    if not (out / "scenes.json").is_file():
   127	        raise JevCheckError("the films do not exist: run `engine product build` first")
   128	    for _v, vdir in version_dirs(root):
   129	        for a, n in build.OUT_NAMES.items():
   130	            if not (vdir / n).is_file():
   131	                raise JevCheckError(f"{vdir / n} does not exist: build first")
   132	    receipts_doc = fidelity.load_receipts(root)
   133	    receipts = {r["state"]: r for r in receipts_doc["receipts"]}
   134	    labels, label_of, state_of = labels_and_maps()
   135	    work = out / "jev-frames"
   136	    work.mkdir(exist_ok=True)
   137	    answers: dict[tuple[str, str], dict] = {}     # (who, image sha) -> the answer: an identical image is asked once
   138	    versions: dict[str, dict] = {}
   139	    with runlog.run("product", "jev") as h:
   140	        for cell in cells(root):
   141	            st = cell["spec"]["capture"]
   142	            if st not in receipts:
   143	                raise JevCheckError(f"no capture receipt for state {st}")
   144	            r = receipts[st]
   145	            shot_png, film_png, t = cell_images(root, cell, r, work)
   146	            row = {"scene": cell["spec"]["id"], "aspect": cell["aspect"], "state": st, "frame_time_s": t,
   147	                   "capture_file": f"jev-frames/{shot_png.name}", "film_file": f"jev-frames/{film_png.name}",
   148	                   "capture_screenshot_sha256": r["screenshot_sha256"], "capture_sha256": sha256_file(shot_png), "film_sha256": sha256_file(film_png),
   149	                   "scene_hash": cell["timeline"]["hash"], "segment_sha256": cell["timeline"]["segment_sha256"], "true_option": label_of[st]}
   150	            for who, png in (("capture", shot_png), ("film", film_png)):
   151	                key = (who, row[f"{who}_sha256"])
   152	                if key not in answers:
   153	                    ref = ref_of(who, key[1])
   154	                    doc = jevlib.ask({"img": ref}, {"q": question("img", labels)}, {ref: png}, step=f"fidelity-{who}", handle=h, runner=runner)
   155	                    label, prob, probs = jevlib.choice_of(doc["answers"]["q"], labels)
   156	                    answers[key] = {"label": label, "prob": prob, "probs": probs, "ref": ref, "bad": jevlib.distribution_problems(probs, labels, label)}
   157	                a = answers[key]
   158	                row[f"{who}_pick"] = state_of[a["label"]]
   159	                row[f"{who}_prob"] = round(a["prob"], 4)
   160	                row[f"{who}_probabilities"] = {state_of[k]: round(v, 4) for k, v in a["probs"].items()}
   161	                row[f"{who}_prompt_sha256"] = prompt_sha(a["ref"], labels)
   162	                row[f"{who}_ok"] = a["label"] == label_of[st] and a["prob"] >= MIN_PROB and not a["bad"]
   163	                if a["bad"]:
   164	                    row[f"{who}_problems"] = a["bad"]
   165	            row["consistent"] = row["capture_ok"] and row["film_ok"]
   166	            versions.setdefault(cell["version"], {"pairs": []})["pairs"].append(row)
   167	    ok = total = 0
   168	    for version, vdir in version_dirs(root):
   169	        v = versions.setdefault(version, {"pairs": []})
   170	        v["films"] = {a: sha256_file(vdir / n) for a, n in build.OUT_NAMES.items()}
   171	        v["scenes_sha256"] = sha256_file(vdir / "scenes.json")
   172	        v["distinct_film_picks"] = {a: len({p["film_pick"] for p in v["pairs"] if p["aspect"] == a}) == len([p for p in v["pairs"] if p["aspect"] == a])
   173	                                    for a in build.OUT_NAMES}
   174	        ok += sum(1 for p in v["pairs"] if p["consistent"])
   175	        total += len(v["pairs"])
   176	    passed = total > 0 and ok == total and all(all(v["distinct_film_picks"].values()) for v in versions.values())
   177	    ev = {"schema": SCHEMA, "judge": "TypeSafe Jev (jev-latest) via jev-decide", "min_probability": MIN_PROB,
   178	          "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "receipts_sha256": sha256_file(root / capture.CAPTURE_REL / "receipts.json"),
   179	          "labels": labels, "options": {state: DESCRIPTIONS[state] for state in DESCRIPTIONS}, "versions": versions,
   180	          "consistent": ok, "total": total, "passed": passed,
   181	          "note": "Frames sent to Jev are resized PNGs without metadata (jev-frames/). Probabilities are Jev's own. Each call's prompt carries the image digest; "
   182	                  "`validate` recomputes everything from the shipped files and requires the calls in data/runs.jsonl."}
   183	    atomic_write_json(out / "jev.json", ev)
   184	    if rebuild:
   185	        build.build()
   186	    return ev
   187	
   188	
   189	def logged_prompt_hashes(runs_path: Path) -> set[str]:
   190	    """Prompt hashes of the successful Jev calls in the engine run log."""
   191	    got: set[str] = set()
   192	    if not runs_path.is_file():
   193	        return got
   194	    for ln in runs_path.read_text(errors="replace").splitlines():
   195	        if '"prompt_sha256"' not in ln or "jev-mcp" not in ln:
   196	            continue
   197	        try:
   198	            d = json.loads(ln)
   199	        except ValueError:
   200	            continue
   201	        if d.get("event") == "model_call" and d.get("status") == "ok" and "jev-mcp" in (d.get("hosts") or []) and d.get("pipeline") == "product":
   202	            got.add(str((d.get("data") or {}).get("prompt_sha256")))
   203	    return got
   204	
   205	
   206	def validate(ev: dict, root: Path | None = None, *, runs_path: Path | None = None, work: Path | None = None) -> list[str]:
   207	    """Every reason the Jev evidence does not hold for the shipped films and captures (empty list = it holds). Trusts nothing in `ev`."""
   208	    from . import build
   209	    root = root or engine_root()
   210	    if not isinstance(ev, dict) or ev.get("schema") != SCHEMA:
   211	        return [f"jev.json is missing or not schema {SCHEMA}"]
   212	    work = work or (root / "assets/product-work/qc/jev")
   213	    work.mkdir(parents=True, exist_ok=True)
   214	    runs = logged_prompt_hashes(runs_path or root / "data/runs.jsonl")
   215	    labels, label_of, state_of = labels_and_maps()
   216	    probs: list[str] = []
   217	    if ev.get("labels") != labels:
   218	        probs.append("the option labels differ from the registered descriptions")
   219	    try:
   220	        rdoc = fidelity.load_receipts(root)
   221	        if ev.get("receipts_sha256") != sha256_file(root / capture.CAPTURE_REL / "receipts.json"):
   222	            probs.append("jev.json was made against other capture receipts than the current ones")
   223	        receipts = {r["state"]: r for r in rdoc["receipts"]}
   224	        want = cells(root)
   225	    except (OSError, ValueError, JevCheckError) as exc:
   226	        return probs + [f"cannot read the shipped records: {exc}"]
   227	    vers = ev.get("versions") or {}
   228	    expected_versions = [v for v, _ in version_dirs(root)]
   229	    if sorted(vers) != sorted(expected_versions):
   230	        probs.append(f"jev.json covers versions {sorted(vers)}; the delivered versions are {expected_versions}")
   231	    seen = set()
   232	    for version, vdir in version_dirs(root):
   233	        v = vers.get(version) or {}
   234	        for a, n in build.OUT_NAMES.items():
   235	            if (v.get("films") or {}).get(a) != sha256_file(vdir / n):
   236	                probs.append(f"{version}/{a}: the film changed since Jev judged it")
   237	        if v.get("scenes_sha256") != sha256_file(vdir / "scenes.json"):
   238	            probs.append(f"{version}: scenes.json changed since Jev judged it")
   239	        rows = v.get("pairs") or []
   240	        keys = [(p.get("aspect"), p.get("scene")) for p in rows]
     1	"""Fidelity: every behaviour the film draws, mapped to a real capture, its build ID and the receipt of the action that
     2	produced it. A behaviour passes when each of its strings is found in the captured DOM text (or, for a toast that the
     3	DOM snapshot cannot hold, in the product's own spec file at the recorded git head). Nothing is claimed that a capture
     4	does not hold. What the recreation leaves out is written down as the "simplified" list, per state.
     5	"""
     6	from __future__ import annotations
     7	
     8	import json
     9	import re
    10	from pathlib import Path
    11	
    12	from _lib.hashing import sha256_file
    13	from _lib.paths import engine_root
    14	
    15	from . import capture, plan, procs
    16	
    17	DASH = capture.DASH_REPO
    18	E2E = "e2e/inbox-home.spec.ts"
    19	
    20	# scene kind -> (capture state, behaviours). A behaviour: (id, statement, dom strings that must appear in the capture)
    21	# or, with source=(file, string), a string that must appear in the product source instead (transient toasts).
    22	BEHAVIOURS: dict[str, dict] = {
    23	    "inbox": {"state": "inbox-list", "behaviours": [
    24	        ("B01", "Every request sits in one conversation list, one thread per customer", ["Conversations", "Linnea Castellanos", "Teo Lindqvist", "Noor Haddad"]),
    25	        ("B02", "Each row carries status chips: who needs a reply, what is a draft", ["Needs reply", "Needs review", "Website visitor", "1 draft"]),
    26	        ("B03", "The page says what the inbox is", ["Website requests and your replies, one thread per customer."])]},
    27	    "thread": {"state": "thread-open", "behaviours": [
    28	        ("B04", "The thread opens on the customer's own request, with their email", ["Linnea Castellanos", "linnea.castellanos@example.com", "Website request", "Looking at sapphire halos."]),
    29	        ("B05", "The request carries the booked showroom visit", ["BOOKED SHOWROOM FOR", "Fri, Nov 20, 3:00 PM"]),
    30	        ("B06", "A reply box and a Save draft action wait below the request", ["Save draft", "Saved as a draft first. You approve it before it is queued to send."])]},
    31	    "draft": {"state": "draft-saved", "behaviours": [
    32	        ("B07", "The saved reply shows as a draft, with who drafted it", ["Draft", "Hi Linnea, we have three sapphire halos set aside for your visit this week.", "Drafted by mara@haldenrowe.example"]),
    33	        ("B08", "Approving is a separate action and the screen says it queues delivery", ["Approving queues it for delivery by email.", "Discard", "Approve and queue"]),
    34	        ("B09", "Saving shows a notice (transient; held by the product's own spec)", [], (E2E, "Draft saved. Approve it to queue it for delivery."))]},
    35	    "approve": {"state": "approved-queued", "behaviours": [
    36	        ("B10", "After the owner approves, the reply is marked Approved and queued", ["Approved and queued", "Approved by mara@haldenrowe.example"]),
    37	        ("B11", "The Approve action is no longer offered once it is queued", ["Approved and queued"]),
    38	        ("B12", "Approving shows a notice (transient; held by the product's own spec)", [], (E2E, "Approved. The reply is queued for delivery."))]},
    39	    "agents": {"state": "agents", "behaviours": [
    40	        ("B13", "Helpers are listed with what each one does", ["Inquiry follow-up", "Looks for website booking requests nobody has answered and drafts a follow-up email."]),
    41	        ("B14", "The page says nothing the helpers write reaches a customer until an owner approves it", ["Nothing they write reaches a customer until an owner approves it."])]},
    42	    "phone": {"state": "phone-inbox", "behaviours": [
    43	        ("B15", "The same inbox renders at phone width (390x844)", ["Inbox", "Linnea Castellanos", "Needs reply"])]},
    44	}
    45	
    46	SIMPLIFIED = {
    47	    "inbox": "Sidebar, page header, search, transcripts tab and rows below the fourth are not drawn. Colours, type and corner radii use the engine's brand tokens, not the product's.",
    48	    "thread": "Subject line, attachment controls and the thread header toolbar are not drawn. The reply is typed in by animation, not by a live field.",
    49	    "draft": "The full request bubble is kept at 16:9; the 9:16 and 1:1 cuts drop it to give the actions room. Subject field and sidebar are not drawn.",
    50	    "approve": "The cursor path and press ring are animated, not recorded. The cut drops the request bubble as in the draft scene.",
    51	    "agents": "Only the first helper is drawn in full; the run history and the other helper cards are left out.",
    52	    "phone": "A drawn phone frame stands in for the real device; the navigation bar shows the product's tab names only.",
    53	}
    54	
    55	
    56	def _norm(s: str) -> str:
    57	    return re.sub(r"\s+", " ", s.replace("’", "'")).strip().lower()
    58	
    59	
    60	def load_receipts(root: Path | None = None) -> dict:
    61	    root = root or engine_root()
    62	    return json.loads((root / capture.CAPTURE_REL / "receipts.json").read_text())
    63	
    64	
    65	def source_has(rel: str, needle: str, git_head: str | None = None) -> bool:
    66	    """Is `needle` in the product source file `rel`, as committed at `git_head` (the revision the capture recorded)?
    67	    The working tree is never read: it may have moved on since the capture. No recorded revision means no evidence."""
    68	    if not git_head or not re.fullmatch(r"[0-9a-f]{40}", git_head):
    69	        return False
    70	    p = procs.run(["git", "-C", str(DASH), "show", f"{git_head}:./{rel}"], timeout=60)
    71	    return p.returncode == 0 and needle in p.stdout
    72	
    73	
    74	def required_states(docs: list[dict]) -> list[str]:
    75	    """The capture states that the delivered scenes draw (every format of every given plan)."""
    76	    return sorted({s["capture"] for d in docs for f in d["formats"].values() for s in f["scenes"] if s.get("capture")})
    77	
    78	
    79	def build_problems(b: dict) -> list[str]:
    80	    """The recorded build must say what served the pages and tie it to a clean checkout at the recorded revision."""
    81	    out = []
    82	    if not b.get("git_head"):
    83	        out.append("no git head recorded")
    84	    if not b.get("served_build_id"):
    85	        out.append("no served build ID recorded (the pages themselves were not read)")
    86	    elif b.get("served_build_id") != b.get("next_build_id"):
    87	        out.append(f"served build {b.get('served_build_id')} is not the local build {b.get('next_build_id')}")
    88	    if not b.get("served_html_sha256"):
    89	        out.append("no digest of the served page recorded")
    90	    if b.get("source_clean") is not True:
    91	        out.append("the source folder was not clean at the recorded revision")
    92	    return out
    93	
    94	
    95	def evaluate(root: Path | None = None, docs: list[dict] | None = None) -> dict:
    96	    """Programmatic half of fidelity: does each behaviour's text exist in its capture. Returns the full table.
    97	    The set of required states comes from the scenes that are delivered (`docs`, default the shipped plan), not from the receipts that
    98	    happen to exist: a missing receipt fails every behaviour of its state and stays in the denominator."""
    99	    root = root or engine_root()
   100	    docs = docs or [plan.default_scenes(root)]
   101	    need = required_states(docs)
   102	    known = {spec["state"] for spec in BEHAVIOURS.values()}
   103	    rec = load_receipts(root)
   104	    by_state = {r["state"]: r for r in rec["receipts"]}
   105	    head = rec["build"].get("git_head")
   106	    out = {"build": rec["build"], "source": rec.get("source"), "states": [], "behaviours_total": 0, "behaviours_ok": 0,
   107	           "required_states": need, "unknown_states": [x for x in need if x not in known], "build_problems": build_problems(rec["build"]),
   108	           "failed_receipts": rec.get("failed_receipts") or [], "preflight": rec.get("preflight")}
   109	    for kind, spec in BEHAVIOURS.items():
   110	        if spec["state"] not in need:
   111	            continue
   112	        r = by_state.get(spec["state"])
   113	        if r is None:
   114	            out["states"].append({"kind": kind, "state": spec["state"], "problem": "no receipt for this state"})
   115	            out["behaviours_total"] += len(spec["behaviours"])
   116	            continue
   117	        dom_path = root / capture.CAPTURE_REL / r["dom_text"]
   118	        dom = dom_path.read_text(errors="replace") if dom_path.is_file() else ""
   119	        dom_ok = dom_path.is_file() and sha256_file(dom_path) == r["dom_sha256"]
   120	        shot = root / capture.CAPTURE_REL / r["screenshot"]
   121	        shot_ok = shot.is_file() and sha256_file(shot) == r["screenshot_sha256"]
   122	        nd = _norm(dom)
   123	        rows = []
   124	        for b in spec["behaviours"]:
   125	            bid, stmt, strings = b[0], b[1], b[2]
   126	            src = b[3] if len(b) > 3 else None
   127	            missing = [x for x in strings if _norm(x) not in nd]
   128	            via = "dom"
   129	            if src:
   130	                via = "source"
   131	                if not source_has(src[0], src[1], head):
   132	                    missing.append(f"{src[0]}@{(head or 'no revision')[:8]}: {src[1]}")
   133	            ok = not missing and dom_ok and shot_ok and bool(r.get("observed_ok"))
   134	            rows.append({"id": bid, "statement": stmt, "via": via, "strings": strings or [src[1]], "ok": ok, "missing": missing})
   135	            out["behaviours_total"] += 1
   136	            out["behaviours_ok"] += int(ok)
   137	        out["states"].append({"kind": kind, "state": spec["state"], "receipt": r["receipt_id"], "action": r["action"], "at": r["at"], "url": r["url"],
   138	                              "viewport": r["viewport"], "screenshot": r["screenshot"], "screenshot_sha256": r["screenshot_sha256"],
   139	                              "dom_text": r["dom_text"], "dom_sha256": r["dom_sha256"], "files_match_receipt": dom_ok and shot_ok,
   140	                              "behaviours": rows, "simplified": SIMPLIFIED[kind]})
   141	    return out
   142	
   143	
   144	def pair_frame_time(spec: dict) -> float:
   145	    """The moment of a scene where its end state is fully on screen (before the exit fade)."""
   146	    return round(max(float(spec["dur"]) - 0.9, float(spec["dur"]) * 0.7), 3)
   147	
   148	
   149	def write_md(path: Path, ev: dict, scenes_doc: dict, jev: dict | None, *, rel_out: str) -> None:
   150	    b = ev["build"]
   151	    L = ["# Fidelity: what the film draws and what it came from", "",
   152	         "Every product state in the film is a recreation, drawn in HTML with the engine's brand tokens, and labelled on screen as simplified. "
   153	         "This page maps each behaviour the film shows to a real capture, the build that served it and the receipt of the action that produced it.", "",
   154	         "## Source of the captures", "",
   155	         f"- Source: `{(ev.get('source') or {}).get('label', 'internal_rehearsal')}`, {(ev.get('source') or {}).get('note', 'pilot build, invented business')}",
   156	         f"- Build ID: `{b.get('next_build_id')}` (Next.js build of `{b.get('repo')}`), git head `{b.get('git_head')}`, source clean: {b.get('source_clean')}",
   157	         f"- Served build ID at capture: `{b.get('served_build_id')}` (page sha256 `{str(b.get('served_html_sha256'))[:16]}`). Build problems: {'; '.join(ev.get('build_problems') or []) or 'none'}",
   158	         f"- Data: {b.get('adapter')}. The business, owner and customer are invented.",
   159	         "- This is a stand-in for the ZAB-39 pilot demo, which does not exist yet. When it does, run `engine product capture --url <demo>` and rebuild: the film follows the captures, not the other way round.", "",
   160	         f"Behaviours checked against captured text: **{ev['behaviours_ok']} of {ev['behaviours_total']}** ok. "
   161	         f"Required states: {', '.join(ev.get('required_states') or []) or 'none'}; unknown states: {', '.join(ev.get('unknown_states') or []) or 'none'}; failed receipts: {', '.join(map(str, ev.get('failed_receipts') or [])) or 'none'}.", ""]
   162	    for st in ev["states"]:
   163	        if "problem" in st:
   164	            L += [f"## {st['kind']}: {st['problem']}", ""]
   165	            continue
   166	        scene_ids = [s["id"] for s in scenes_doc["formats"]["16x9"]["scenes"] if s["kind"] == st["kind"]]
   167	        L += [f"## State `{st['state']}` (scene {', '.join(scene_ids)})", "",
   168	              f"- Receipt `{st['receipt']}`: {st['action']} at {st['at']}, {st['url']}, viewport {st['viewport']}",
   169	              f"- Build ID `{b.get('next_build_id')}`; screenshot `{rel_out}/capture/{st['screenshot']}` (sha256 `{st['screenshot_sha256'][:16]}`); DOM text `{rel_out}/capture/{st['dom_text']}` (sha256 `{st['dom_sha256'][:16]}`)",
   170	              f"- Captured files match the receipt hashes: {'yes' if st['files_match_receipt'] else 'NO'}", "",
   171	              "| id | behaviour | evidence | result |", "|---|---|---|---|"]
   172	        for bh in st["behaviours"]:
   173	            L.append(f"| {bh['id']} | {bh['statement']} | {bh['via']}: " + "; ".join(f"`{x}`" for x in bh["strings"][:3]) + f" | {'ok' if bh['ok'] else 'MISSING: ' + ', '.join(bh['missing'])} |")
   174	        L += ["", f"Simplified: {st['simplified']}", ""]
   175	    if jev and jev.get("versions"):

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n -C 6 'def cmd_test|def test|unittest|discover' bin/engine.py 03-pipelines/*/cli.py && sed -n '300,337p' 03-pipelines/qc/tests/test_checks.py && rg -n -C 4 'rules.name|rules.price|planted_name|Halcyon' 03-pipelines/qc/tests/test_checks.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
bin/engine.py-25-PIPELINES = ROOT / "03-pipelines"
bin/engine.py-26-sys.path.insert(0, str(PIPELINES))
bin/engine.py-27-
bin/engine.py-28-from _lib import builtin_cli  # noqa: E402
bin/engine.py-29-
bin/engine.py-30-
bin/engine.py:31:def discover() -> dict[str, dict]:
bin/engine.py-32-    """name -> {summary, cli (Path or None)} for every pipeline folder."""
bin/engine.py-33-    found: dict[str, dict] = {}
bin/engine.py-34-    if not PIPELINES.is_dir():
bin/engine.py-35-        return found
bin/engine.py-36-    for d in sorted(PIPELINES.iterdir()):
bin/engine.py-37-        if not d.is_dir() or d.name.startswith(("_", ".")):
--
bin/engine.py-77-        prog="engine", description="ZS marketing engine: run pipelines, check the data, verify manifests.",
bin/engine.py-78-        epilog="Run `engine <command> --help` for a command's options. Files are the interface: each run "
bin/engine.py-79-               "writes a folder with manifest.json; data/*.jsonl is the durable record.")
bin/engine.py-80-    ap.add_argument("--root", help="engine root (default: this checkout)")
bin/engine.py-81-    sub = ap.add_subparsers(dest="cmd", metavar="<command>", title="commands")
bin/engine.py-82-    builtin_cli.register_all(sub)
bin/engine.py:83:    pipes = discover()
bin/engine.py-84-    for name, info in pipes.items():
bin/engine.py-85-        if name in builtin_cli.BUILTIN_NAMES:
bin/engine.py-86-            continue
bin/engine.py-87-        p = sub.add_parser(name, help=f"[pipeline] {info['summary']}", description=info["summary"])
bin/engine.py-88-        p.set_defaults(func=_no_cli)
bin/engine.py-89-        if selected == name and info["cli"] is not None:
        self.assertEqual((p, n), ([], 3))

    def test_unrecorded_word_is_a_problem(self):
        p, _ = ck.removed_words_problems(self.edl(None), self.take())
        self.assertEqual(len(p), 1)

    def test_negation_or_undecided_content_is_a_problem(self):
        t = self.take()
        t["L1-t1"]["words"][1]["w"] = "not"
        p, _ = ck.removed_words_problems(self.edl([{"w": "not", "s": 1.0, "e": 1.2, "kind": "negation"}]), t)
        self.assertIn("negation", p[0]["why"])
        p, _ = ck.removed_words_problems(self.edl([{"w": "um", "s": 1.0, "e": 1.2, "kind": "content"}]), self.take())
        self.assertIn("decision", p[0]["why"])
        p, _ = ck.removed_words_problems(self.edl([{"w": "um", "s": 1.0, "e": 1.2, "kind": "content", "decision": "aside"}]), self.take())
        self.assertEqual(p, [])

    def test_missing_take_is_a_problem(self):
        p, _ = ck.removed_words_problems(self.edl([]), {})
        self.assertEqual(len(p), 1)


class PublishScanTests(unittest.TestCase):
    def test_real_code_is_clean(self):
        r = ck.publish_scan(Path(__file__).resolve().parents[2])
        self.assertGreater(r["files"], 10)
        self.assertEqual(r["hits"], [])

    def test_network_import_and_posting_host_are_found(self):
        with tempfile.TemporaryDirectory() as t:
            for sub in ("cut", "qc"):
                (Path(t) / sub).mkdir()
            (Path(t) / "cut" / "x.py").write_text("import requests\n")
            (Path(t) / "qc" / "y.py").write_text("U = 'https://graph." + "instagram.com/v1'\n")
            r = ck.publish_scan(Path(t))
        self.assertEqual(len(r["hits"]), 2)


class SensitiveCheckTests(unittest.TestCase):

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'from pathlib import Path
import json
base = Path(\"07-outputs/acceptance-01/product\")
for name in [\"capture/receipts.json\",\"jev.json\",\"v2/identity.json\",\"v2/scenes.json\",\"manifest.json\"]:
 d=json.loads((base/name).read_text()); print(name, \"keys=\", list(d))
 if name.startswith(\"capture\"): print(\"top build=\", d.get(\"build\")); print(\"first receipt=\", d[\"receipts\"][0])
 if name==\"jev.json\": print({k:v for k,v in d.items() if k not in [\"pairs\",\"questions\",\"answers\",\"versions\"]}); print(\"pairs=\",len(d.get(\"pairs\",[])))
 if name==\"v2/identity.json\": print(str(d)[:1800])
 if name==\"v2/scenes.json\": print(\"parent=\", d.get(\"parent\"),\"note_sha256=\",d.get(\"note_sha256\"))
for name in [\"assets/generated/broll-01/manifest.json\",\"assets/generated/broll-01/weekly-cap.json\",\"assets/generated/broll-01/cost-probe.txt\"]:
 print(name); print(Path(name).read_text()[:3200])
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
capture/receipts.json keys= ['build', 'failed_receipts', 'preflight', 'receipts', 'schema', 'seconds', 'source', 'tool', 'url', 'viewports']
top build= {'adapter': 'in-memory demo adapter (fictional tenant)', 'git_head': '638a492cc21275791decf473a742d346b67af1dd', 'next_build_id': '26a948cc7097', 'repo': 'zs-business/apps/dashboard', 'served_build_id': '26a948cc7097', 'served_html_sha256': 'f309607be102e8f227efc687bc1bfd1ec1640a63f184c3d4d98a19931c51583e', 'source_clean': True}
first receipt= {'action': 'open /', 'at': '2026-11-19T16:41:22Z', 'build': {'adapter': 'in-memory demo adapter (fictional tenant)', 'git_head': '638a492cc21275791decf473a742d346b67af1dd', 'next_build_id': '26a948cc7097', 'repo': 'zs-business/apps/dashboard', 'served_build_id': '26a948cc7097', 'served_html_sha256': 'f309607be102e8f227efc687bc1bfd1ec1640a63f184c3d4d98a19931c51583e', 'source_clean': True}, 'dom_sha256': '59936a86609682401a0be968717ec78b37dcfe670ff4d8162500b5efd30a4411', 'dom_text': 'dom/home.txt', 'expect': 'Home|Today|Inbox', 'observed_ok': True, 'receipt_id': 'R01', 'screenshot': 'shots/home.png', 'screenshot_sha256': '4e41d75accc7613f9ee3c7f9cd727b072aacd61d0e055e8be279f905a82fe7dd', 'state': 'home', 'url': 'http://127.0.0.1:3231/', 'viewport': '1440x900'}
jev.json keys= ['consistent', 'created_at', 'judge', 'labels', 'min_probability', 'note', 'options', 'passed', 'receipts_sha256', 'schema', 'total', 'versions']
{'consistent': 24, 'created_at': '2026-11-19T16:56:09Z', 'judge': 'TypeSafe Jev (jev-latest) via jev-decide', 'labels': {'opt1': 'The same reply after approval: marked Approved and queued, and no approve button left to press.', 'opt2': 'A wide landscape screen showing a list of customer conversations (rows with a name and status chips such as Needs reply), with no single thread open and no phone.', 'opt3': 'A reply that has been saved as a draft and is waiting, with Discard and Approve and queue buttons offered.', 'opt4': 'A narrow, tall, portrait phone-sized screen showing the conversation list in one column, with a row of tabs at the bottom.', 'opt5': 'A page of helpers: a card for a helper that follows up on website requests, with a note that nothing they write is sent until an owner approves it.', 'opt6': "One customer's conversation open: their request with a booked showroom visit, and an empty reply box with a Save draft button below it."}, 'min_probability': 0.5, 'note': "Frames sent to Jev are resized PNGs without metadata (jev-frames/). Probabilities are Jev's own. Each call's prompt carries the image digest; `validate` recomputes everything from the shipped files and requires the calls in data/runs.jsonl.", 'options': {'agents': 'A page of helpers: a card for a helper that follows up on website requests, with a note that nothing they write is sent until an owner approves it.', 'approved-queued': 'The same reply after approval: marked Approved and queued, and no approve button left to press.', 'draft-saved': 'A reply that has been saved as a draft and is waiting, with Discard and Approve and queue buttons offered.', 'inbox-list': 'A wide landscape screen showing a list of customer conversations (rows with a name and status chips such as Needs reply), with no single thread open and no phone.', 'phone-inbox': 'A narrow, tall, portrait phone-sized screen showing the conversation list in one column, with a row of tabs at the bottom.', 'thread-open': "One customer's conversation open: their request with a booked showroom visit, and an empty reply box with a Save draft button below it."}, 'passed': True, 'receipts_sha256': '53abc35234b74b4db38688a02c8cde07f0134e8e8440d1ab94a0384078364567', 'schema': 'product-jev-2', 'total': 24}
pairs= 0
v2/identity.json keys= ['changed_scenes', 'films', 'formats', 'method', 'scenes_sha256', 'schema']
{'changed_scenes': ['s05-approve', 'c03-approve'], 'films': {'v1': {'16x9': '9726fbcb319c3cd7111dc5a87d09030d138d368311d2b730e28011af32de93c4', '1x1': 'f00b6575d99bfd1ca5aefafd78f4073325b22ea1be41b72a6ab7d4650e441688', '9x16': 'a834be32e0c06e2e12aac975c9351bdfae5e63901df78b8b4890051ef898ce60'}, 'v2': {'16x9': '62df367a85245dff0160fba10a6feeb09468aa38ea7f866caab840135d55143d', '1x1': '5dba421f0d5d9889df6bd8f9ddc7b1872e25fd741e27db55abf0ded6cfc412bf', '9x16': '5cb4f078a5b766f795237f3ebdb4a04b89f182cbfa55de2ac97134b883fae2bf'}}, 'formats': {'16x9': {'changed': ['s05-approve'], 'report': {'problems': [], 'scenes': [{'differing_frames': 0, 'frames': 150, 'frames_v1': 150, 'frames_v2': 150, 'id': 's01-hook', 'identical': True}, {'differing_frames': 0, 'frames': 240, 'frames_v1': 240, 'frames_v2': 240, 'id': 's02-inbox', 'identical': True}, {'differing_frames': 0, 'frames': 270, 'frames_v1': 270, 'frames_v2': 270, 'id': 's03-thread', 'identical': True}, {'differing_frames': 0, 'frames': 300, 'frames_v1': 300, 'frames_v2': 300, 'id': 's04-draft', 'identical': True}, {'differing_frames': 297, 'frames': 300, 'frames_v1': 300, 'frames_v2': 300, 'id': 's05-approve', 'identical': False}, {'differing_frames': 0, 'frames': 270, 'frames_v1': 270, 'frames_v2': 270, 'id': 's06-agents', 'identical': True}, {'differing_frames': 0, 'frames': 240, 'frames_v1': 240, 'frames_v2': 240, 'id': 's07-phone', 'identical': True}, {'differing_frames': 0, 'frames': 180, 'frames_v1': 180, 'frames_v2': 180, 'id': 's08-close', 'identical': True}]}}, '1x1': {'changed': ['c03-approve'], 'report': {'problems': [], 'scenes': [{'differing_frames': 0, 'frames': 120, 'frames_v1': 120, 'frames_v2': 120, 'id': 'c01-hook', 'identical': True}, {'differing_frames': 0, 'frames': 180, 'frames_v1': 180, 'frames_v2': 180
v2/scenes.json keys= ['changed_scenes', 'encode', 'flags', 'formats', 'fps', 'note', 'note_sha256', 'parent', 'schema', 'template', 'version']
parent= {'scenes_sha256': '258bd18e1507075add7e6ed5ccc71fb05cc15d4085d340617d77c9a1cd55a443', 'version': 'v1'} note_sha256= 4117b589b59a358ca5685b48f1c4f2298410f5c36ab36bab032f042bfabb3db1
manifest.json keys= ['ai_generated', 'approval_ref', 'content_digest', 'created_at', 'footage', 'higgsfield', 'hook_media', 'inputs', 'internal_rehearsal', 'judge', 'models', 'outputs', 'pipeline', 'prompt_versions', 'qc', 'rights', 'run_id', 'schema_version', 'tools', 'version']
assets/generated/broll-01/manifest.json
{
  "ai_generated": true,
  "approval_ref": null,
  "asset_id": "ast_7501ab0efcc7ac80ed0b",
  "clip": {
    "duration_s": 5.042,
    "fps": "24/1",
    "has_audio": false,
    "height": 720,
    "width": 1280
  },
  "content_digest": "2dd9eac45077a4341250f0a36a3fe1a07de161ea1daa2e677cfb92e4c79111c7",
  "created_at": "2026-11-19T12:32:18Z",
  "hg6": {
    "has_audio": false,
    "limits": {
      "max_person": 0.2,
      "max_ui": 0.2,
      "min_scene": 0.5
    },
    "passed": true,
    "problems": []
  },
  "higgsfield": [
    {
      "cost_probe": "2026-11-19T11:59:02Z higgsfield generate cost seedance_2_0 (5s 720p 16:9, no audio): 22.5 credits",
      "credits": 22.5,
      "job_id": "25e3ae18-61c0-485d-85e1-00c825b1b83d",
      "model": "seedance_2_0",
      "prompt": "Slow locked-off macro shot of a machined block of dark graphite metal on a seamless near-black studio surface. A single thin line of violet light travels slowly across its brushed surface like an inspection beam, catching fine texture and a few drifting dust particles. Shallow depth of field, a soft violet glow far behind, restrained, cinematic, steady camera. Avoid: no people, no hands, no faces, no screens, no interface, no text, no logos."
    }
  ],
  "inputs": [
    {
      "bytes": 177,
      "path": "cost-probe.txt",
      "role": "cost-probe",
      "sha256": "dbfd735740251146183a346cc56a51373b9968286b9ac22d35e619242ea7e337"
    }
  ],
  "intent_id": "cd993f7b60f4069e",
  "internal_rehearsal": true,
  "judge": null,
  "ledger_row_id": "spn_238634860ee31427ecc4",
  "ledger_row_package": "P07",
  "models": [
    "seedance_2_0",
    "jev-1.14.0"
  ],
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
      
assets/generated/broll-01/weekly-cap.json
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

assets/generated/broll-01/cost-probe.txt
2026-11-19T11:59:02Z
$ higgsfield generate cost seedance_2_0 --prompt <prompt> --duration 5 --resolution 720p --aspect_ratio 16:9 --mode std --generate_audio false
22.5 credits


hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n -C 5 'unittest|def cmd_test' 03-pipelines/_lib/builtin_cli.py && sed -n '195,225p' 03-pipelines/product/cli.py && rg -n -C 3 'def verify|def _verify|read_thread|write' 03-pipelines/product/tick.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
7-
8-import argparse
9-import ast
10-import json
11-import sys
12:import unittest
13-from pathlib import Path
14-
15-from . import assets as assets_mod
16-from . import budget as budget_mod
17-from . import db as db_mod
--
247-
248-def _test_run(a) -> int:
249-    pd = paths.pipelines_dir()
250-    if str(pd) not in sys.path:
251-        sys.path.insert(0, str(pd))
252:    suite = unittest.TestSuite()
253:    loader = unittest.defaultTestLoader
254-    dirs = [pd / "_lib" / "tests"] + [d / "tests" for d in _pipeline_dirs()]
255-    for t in dirs:
256-        if not t.is_dir():
257-            continue
258-        if a.only and a.only not in str(t):
259-            continue
260-        if (t / "__init__.py").is_file():
261-            suite.addTests(loader.discover(str(t), top_level_dir=str(pd)))
262-        else:
263-            suite.addTests(loader.discover(str(t)))
264:    res = unittest.TextTestRunner(verbosity=2 if a.verbose else 1, stream=sys.stdout).run(suite)
265-    return 0 if res.wasSuccessful() else 1
266-
267-
268-# ---- registration ------------------------------------------------------------------------------
269-def register_all(sub) -> None:
6-     body (the tick section excluded), so any change to a film or a claim line makes an older approval void.
7-  2. A person in people.json replies `approve <digest>` in that thread.
8-  3. `engine product tick apply` reads the thread, checks the author (human Slack ID, not a bot), the digest, the age
9:     limit and any later reject or revoke, and writes `claims-tick.json`.
10-`engine product check` re-reads the thread every time (fail closed) and recomputes the digest from the files on disk, so a
11-hand-written or stale `claims-tick.json`, a tick copied from v1 to v2 or a tick left over after a re-render does not count.
12-The `- [ ]` box in claims.md is never written by this pipeline and is never read by the check.
--
21-from pathlib import Path
22-from typing import Callable
23-
24:from _lib.atomic import atomic_write_json
25-from _lib.hashing import sha256_file
26-
27-from . import procs
--
80-    people = identity.load()
81-    rec = {"digest": d, "version": version, "channel": people["carriers"]["slack_thread"]["channel_ids"][0], "ts": ts, "films": films,
82-           "posted_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
83:    atomic_write_json(dest / REQUEST_NAME, rec)
84-    return rec
85-
86-
--
130-
131-
132-def apply(dest: Path, version: str, *, reader: Reader | None = None, people: dict | None = None, now: datetime | None = None) -> tuple[bool, str]:
133:    """Read the thread; write claims-tick.json only when a person approved the digest of the files as they are now."""
134-    from gate import identity
135-    rp = dest / REQUEST_NAME
136-    if not rp.is_file():
--
142-    approval, why = find_approval(req, people or identity.load(), reader, now)
143-    if approval is None:
144-        return False, why
145:    atomic_write_json(dest / TICK_NAME, {"schema": "product-tick-1", "version": version, "digest": cur, "request": {k: req[k] for k in ("channel", "ts", "digest")},
146-                                         "approval": approval, "recorded_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")})
147-    return True, f"approved by {approval['person']}"
148-
149-
150:def verify(dest: Path, version: str, *, reader: Reader | None = None, people: dict | None = None, now: datetime | None = None) -> tuple[bool, str]:
151-    """True only when claims-tick.json binds the files on disk now AND the approving reply is still in the thread (checked live)."""
152-    tp = dest / TICK_NAME
153-    if not tp.is_file():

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
/bin/zsh -lc "sed -n '1,160p' 03-pipelines/product/tests/test_gates.py && sed -n '130,183p' 03-pipelines/product/tests/test_product.py && sed -n '415,456p' 03-pipelines/product/tests/test_gates.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
class PlantedNameAndPrice(unittest.TestCase):
    """A planted name or price fails the text gate while the approval flags are false."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.brand_path = checks.planted_brand(Path(self._tmp.name) / "brand.json")

    def test_planted_brand_never_touches_the_real_file(self):
        real = json.loads((REAL / "05-brand/brand.json").read_text())
        planted = json.loads(self.brand_path.read_text())
        self.assertIsNot(real.get("name_approved"), True)
        self.assertIsNot(planted.get("name_approved"), True)
        self.assertIsNot(planted.get("price_approved"), True)
        self.assertNotEqual(self.brand_path.resolve(), (REAL / "05-brand/brand.json").resolve())

    def test_planted_name_and_price_fail_text_gate(self):
        doc = plan.default_scenes()
        doc["formats"]["16x9"]["scenes"][0]["planted"] = "Halcyon Ledger, only $49 a month"
        findings, _ = plan.scan_scenes(doc, brand_path=self.brand_path)
        self.assertTrue(any("withheld product name" in f for f in findings), findings)
        self.assertTrue(any("shows a price" in f for f in findings), findings)

    def test_price_field_in_a_scene_fails(self):
        doc = plan.default_scenes()
        doc["formats"]["9x16"]["scenes"][4]["price"] = "$49"
        findings, _ = plan.scan_scenes(doc, brand_path=self.brand_path)
        self.assertTrue(any("shows a price" in f for f in findings), findings)

    def test_template_withholds_until_the_flag_is_true(self):
        tpl = plan.load_template()
        spec = {"kind": "close", "name": "Halcyon Ledger", "price": "$49"}
        off = {"name_approved": False, "price_approved": False, "name": "Halcyon Ledger"}
        self.assertEqual((tpl.name_text(spec, off), tpl.price_text(spec, off)), ("NAME PENDING", "PRICE PENDING"))
        on = dict(off, name_approved=True, price_approved=True)
        self.assertEqual((tpl.name_text(spec, on), tpl.price_text(spec, on)), ("Halcyon Ledger", "$49"))
        # truthy but not literally true must not unlock
        for val in ("true", 1, "yes"):
            odd = dict(off, name_approved=val, price_approved=val)
            self.assertEqual((tpl.name_text(spec, odd), tpl.price_text(spec, odd)), ("NAME PENDING", "PRICE PENDING"))

    def test_withheld_name_never_appears_in_rendered_html(self):
        tpl = plan.load_template()
        brand = plan.load_brand(self.brand_path)
        flags = dict(plan.flags_of(brand), name="Halcyon Ledger")
        spec = dict(plan.default_scenes()["formats"]["16x9"]["scenes"][-1], name="Halcyon Ledger", price="$49")
        html = tpl.scene_html(spec, "16x9", brand, flags)
        self.assertNotIn("Halcyon", html)
        self.assertNotIn("$49", html)
        self.assertIn("NAME PENDING", html)
        self.assertIn("PRICE PENDING", html)


class SceneHash(unittest.TestCase):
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

exec
/bin/zsh -lc "sed -n '150,180p' 03-pipelines/product/tick.py && sed -n '1,90p' 03-pipelines/product/procs.py && sed -n '50,102p' 03-pipelines/product/cli.py && sed -n '233,249p' 03-pipelines/stills/tests/test_stills.py && sed -n '280,313p' 03-pipelines/stills/tests/test_stills.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
def verify(dest: Path, version: str, *, reader: Reader | None = None, people: dict | None = None, now: datetime | None = None) -> tuple[bool, str]:
    """True only when claims-tick.json binds the files on disk now AND the approving reply is still in the thread (checked live)."""
    tp = dest / TICK_NAME
    if not tp.is_file():
        return False, "no claims-tick.json"
    try:
        t = json.loads(tp.read_text())
        cur = current_digest(dest, version)
    except (ValueError, OSError) as exc:
        return False, f"unreadable: {exc}"
    if t.get("version") != version:
        return False, f"the tick is for {t.get('version')}, not {version}"
    if t.get("digest") != cur:
        return False, f"the tick binds {t.get('digest')}; the films and claims are now {cur}"
    req = dict(t.get("request") or {})
    if req.get("digest") != cur:
        return False, "the request in the tick is for other files"
    try:
        from gate import identity
        ppl = people or identity.load()
    except Exception as exc:
        return False, f"people.json unreadable: {exc}"
    # The age limit applies when the tick is recorded (`apply`); a recorded approval stays valid until it is revoked or the files change.
    at = now or datetime.fromtimestamp(float((t.get("approval") or {}).get("ts") or 0), timezone.utc)
    approval, why = find_approval(req, ppl, reader, at)
    if approval is None:
        return False, why
    if approval["person"] != (t.get("approval") or {}).get("person") or approval["ts"] != (t.get("approval") or {}).get("ts"):
        return False, "the approval in the thread is not the one the tick records"
    return True, f"approved by {approval['person']} at ts {approval['ts']}"
"""Subprocesses of the product pipeline start here, with the cleaned environment (HG4).

Every child runs in its own process group. On a timeout the whole group is terminated (SIGTERM, then SIGKILL after a
short grace period) and reaped, so a timed-out `npx` cannot leave renderer or browser processes running.
"""
from __future__ import annotations

import os
import signal
import subprocess

from _lib import envsafe

GRACE_S = 3.0


def _kill_group(proc: subprocess.Popen) -> None:
    for sig in (signal.SIGTERM, signal.SIGKILL):
        try:
            os.killpg(proc.pid, sig)
        except (ProcessLookupError, PermissionError):
            break
        try:
            proc.wait(timeout=GRACE_S)
            break
        except subprocess.TimeoutExpired:
            continue
    try:
        os.killpg(proc.pid, signal.SIGKILL)      # stragglers that ignored SIGTERM after their leader exited
    except (ProcessLookupError, PermissionError):
        pass
    try:
        proc.wait(timeout=GRACE_S)
    except subprocess.TimeoutExpired:
        pass


def _run(argv, env, *, text: bool, input=None, timeout=None, capture_output=True, check=False, cwd=None, stdin=None):
    stdout = subprocess.PIPE if capture_output else None
    stderr = subprocess.PIPE if capture_output else None
    if stdin is None and input is None:
        stdin = subprocess.DEVNULL
    elif input is not None:
        stdin = subprocess.PIPE
    proc = subprocess.Popen(argv, env=env, stdout=stdout, stderr=stderr, stdin=stdin, text=text, cwd=cwd, start_new_session=True)
    try:
        out, err = proc.communicate(input=input, timeout=timeout)
    except subprocess.TimeoutExpired as exc:
        _kill_group(proc)
        try:
            proc.communicate(timeout=GRACE_S)
        except (subprocess.TimeoutExpired, ValueError, OSError):
            pass
        raise subprocess.TimeoutExpired(argv, timeout, output=exc.output, stderr=exc.stderr) from None
    except BaseException:
        _kill_group(proc)
        raise
    cp = subprocess.CompletedProcess(argv, proc.returncode, out, err)
    if check:
        cp.check_returncode()
    return cp


def run(argv: list[str], **kw) -> subprocess.CompletedProcess:
    if "env" in kw:
        raise TypeError("product.procs.run builds the environment itself")
    kw.setdefault("text", True)
    return _run(argv, envsafe.tool_env(), **kw)


def clean_run(argv: list[str], *, keep: tuple[str, ...] = (), **kw):
    if "env" in kw:
        raise TypeError("product.procs.clean_run builds the environment itself")
    env, report = envsafe.clean_env(keep=keep, extra=envsafe.QUIET_ENV)
    kw.setdefault("text", True)
    return _run(argv, env, **kw), report


def child_env_report(keep: tuple[str, ...] = ()) -> dict:
    return envsafe.clean_env(keep=keep, extra=envsafe.QUIET_ENV)[1]


def run_bytes(argv, **kw):
    """Like run() but returns stdout as bytes (raw frames)."""
    kw.pop("text", None)
    return _run(argv, envsafe.tool_env(), text=False, **kw).stdout
        _print(revise.run(note=a.note, force=a.force))
    except revise.ReviseError as exc:
        print(f"engine product revise: {exc}", file=sys.stderr)
        return 1
    return 0


def cmd_swap(a) -> int:
    from product import footage
    try:
        _print(footage.swap(a.clip, kind=a.kind, rebuild=not a.no_rebuild))
    except footage.FootageError as exc:
        print(f"engine product swap-footage: {exc}", file=sys.stderr)
        return 1
    return 0


def cmd_check(a) -> int:
    from product import qc
    res = qc.run_check(skip_planted=a.skip_planted, jev=not a.no_jev)
    print(json.dumps(res, indent=2) if a.json else qc.render_text(res))
    return 0 if res["ok"] else 1


def cmd_tick(a) -> int:
    from product import plan, tick
    from _lib.paths import engine_root
    dest = engine_root() / plan.OUT_REL / ("v2" if a.version == "v2" else "")
    if a.action == "request":
        try:
            _print(tick.post_request(dest, a.version))
        except (RuntimeError, OSError) as exc:
            print(f"engine product tick request: {exc}", file=sys.stderr)
            return 1
        return 0
    if a.action == "apply":
        ok, why = tick.apply(dest, a.version)
    else:
        ok, why = tick.verify(dest, a.version)
    print(f"{'OK' if ok else 'OPEN'}: {why}")
    return 0 if ok else 1


def register(parser) -> None:
    sub = parser.add_subparsers(dest="pcmd", metavar="<command>")
    p = sub.add_parser("capture", help="drive the real dashboard, screenshot and receipt each state; run `hyperframes capture` on it")
    p.add_argument("--url", default=None, help="the product URL (default: the local pilot build on 127.0.0.1:3231)")
    p.add_argument("--no-hyperframes", action="store_true", help="skip the `hyperframes capture` design extraction")
    p.set_defaults(func=cmd_capture)
    p = sub.add_parser("build", help="gate the plan, render 16:9 / 9:16 / 1:1, write scenes.json, fidelity.md, claims.md, manifest")
    p.add_argument("--force", action="store_true", help="re-render every scene instead of using cached segments")
    p.set_defaults(func=cmd_build)
    p = sub.add_parser("jev", help="Jev judges each capture against the rendered frame of its scene")
        self.assertEqual(jevlib.choice_of(ans, {"opt1": "x", "opt2": "y"})[:2], ("opt2", 0.9))
        with self.assertRaises(jevlib.JevCallError):
            jevlib.choice_of({"choice": "zzz"}, {"opt1": "x"})

    def test_ask_with_runner_logs_and_returns(self):
        doc = jevlib.ask({"s": 1}, {"q": {"type": "noul", "instructions": "i"}}, {},
                         step="t", runner=lambda payload: json.dumps({"answers": {"q": {"probability": 0.8}}}))
        self.assertEqual(doc["answers"]["q"]["probability"], 0.8)

    def test_ask_raises_on_bad_output(self):
        with self.assertRaises(jevlib.JevCallError):
            jevlib.ask({}, {}, {}, step="t", runner=lambda p: json.dumps({"oops": 1}))


class Broll(RootCase):
    def test_default_prompt_is_clean(self):
        self.assertEqual(broll.prompt_problems(broll.PROMPT), [])
        (base / "linked").symlink_to(self.root / "elsewhere")
        with self.assertRaises(broll.BrollError):
            broll.clip_dir(self.root, "linked")

    def test_frame_times(self):
        self.assertEqual(broll.frame_times(5.0), [0.5, 1.5, 2.5, 3.5, 4.5])

    def test_judge_frames_hg6(self):
        ok = broll.judge_frames([0.01] * 5, [0.02] * 5, [0.9] * 5)
        self.assertTrue(ok["passed"])
        person = broll.judge_frames([0.01, 0.5, 0.01, 0.01, 0.01], [0.02] * 5, [0.9] * 5)
        self.assertFalse(person["passed"])
        ui = broll.judge_frames([0.01] * 5, [0.01, 0.01, 0.4, 0.01, 0.01], [0.9] * 5)
        self.assertFalse(ui["passed"])
        blank = broll.judge_frames([0.01] * 5, [0.01] * 5, [0.1] * 5)
        self.assertFalse(blank["passed"])
        self.assertFalse(broll.judge_frames([0.01] * 3, [0.01] * 3, [0.9] * 3)["passed"])

    def test_judge_frames_rejects_nan_none_and_out_of_range(self):
        nan = float("nan")
        for bad in (nan, None, True, -0.1, 1.5, "0.1", float("inf")):
            for slot in range(3):
                cols = [[0.01] * 5, [0.01] * 5, [0.9] * 5]
                cols[slot][2] = bad
                self.assertFalse(broll.judge_frames(*cols)["passed"], msg=f"{bad!r} in column {slot}")

    def test_audio_track_fails_hg6(self):
        v = broll.judge_frames([0.01] * 5, [0.01] * 5, [0.9] * 5, has_audio=True)
        self.assertFalse(v["passed"])
        self.assertTrue(any("audio" in x for x in v["problems"]))
        self.assertTrue(broll.judge_frames([0.01] * 5, [0.01] * 5, [0.9] * 5,
                                           meta_problems=broll.meta_problems({"width": 640, "height": 360, "duration_s": 5.0})))

    def test_bind_record_refuses_another_prompt_or_model(self):

exec
/bin/zsh -lc "rg -n 'name|price|planted|seeded' 03-pipelines/qc/checks.py 03-pipelines/qc/tests/*py && rg -n 'def validate|passed|consistent|total' 03-pipelines/product/jevcheck.py && nl -ba 01-plan/RUBRIC.md | sed -n '1,18p;66,86p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/qc/tests/test_tick.py:13:from cut.seeded import CHANNEL, DEVIN
03-pipelines/qc/tests/test_tick.py:23:            "destination": "instagram:rehearsal-account", "payload": {"final_sha256": video.name},
03-pipelines/qc/tests/test_tick.py:31:        base = Path(self.t.name)
03-pipelines/qc/tests/test_tick.py:101:    def test_a_file_named_tick_json_beside_the_video_changes_nothing(self):
03-pipelines/qc/tests/test_tick.py:134:if __name__ == "__main__":
03-pipelines/qc/tests/test_checks.py:103:if __name__ == "__main__":
03-pipelines/qc/tests/test_checks.py:114:    v = {"codec_type": "video", "codec_name": "h264", "pix_fmt": "yuv420p", "profile": "High", "width": 1080, "height": 1920,
03-pipelines/qc/tests/test_checks.py:116:    a = {"codec_type": "audio", "codec_name": "aac", "sample_rate": "48000", "channels": 2}
03-pipelines/qc/tests/test_checks.py:371:        # a pack file named tick.json in the scan record changes nothing
03-pipelines/qc/tests/test_checks.py:375:if __name__ == "__main__":
03-pipelines/qc/tests/test_checks.py:393:        self.assertIsNone(re.match(runner._FRAME_HIT, "frame at 22s: price '$5'"))
03-pipelines/qc/tests/test_checks.py:395:        kept, dropped = runner.confirm_banned_frames(Path("/nonexistent.mp4"), ["hook: banned phrase 'best'", "frame at 3s: price '$5'"], None, self.Hg7("zz"), Path(tempfile.mkdtemp()))
03-pipelines/qc/checks.py:3:sampled and OCR'd. A check is {id, rubric, name, pass, value, limit, detail}.
03-pipelines/qc/checks.py:32:def chk(cid: str, rubric: str, name: str, ok: bool, value=None, limit=None, detail: str = "", *, level: str = "required") -> dict:
03-pipelines/qc/checks.py:33:    return {"id": cid, "rubric": rubric, "name": name, "pass": bool(ok), "value": value, "limit": limit,
03-pipelines/qc/checks.py:59:        for name, (x0, y0, x1, y1) in CORNERS.items():
03-pipelines/qc/checks.py:60:            png = work / f"corner-{name}-{t:.1f}.png"
03-pipelines/qc/checks.py:63:            out[f"{name}@{t:g}"] = re.sub(r"\s+", " ", _run(["tesseract", str(png), "-", "--psm", "11"]).stdout or "").strip()
03-pipelines/qc/checks.py:79:        chk("container.codec", "D1", "H.264, yuv420p", v.get("codec_name") == "h264" and v.get("pix_fmt") == "yuv420p",
03-pipelines/qc/checks.py:80:            f"{v.get('codec_name')} {v.get('pix_fmt')}", "h264 yuv420p"),
03-pipelines/qc/checks.py:83:        chk("container.audio", "D1", "AAC 48 kHz", a.get("codec_name") == "aac" and a.get("sample_rate") == "48000",
03-pipelines/qc/checks.py:84:            f"{a.get('codec_name')} {a.get('sample_rate')} Hz {a.get('channels')} ch", "aac 48000"),
03-pipelines/qc/checks.py:326:def _pixel_batch(final: Path, times: list[float], region: str, work: Path, name: str) -> list[dict]:
03-pipelines/qc/checks.py:329:    px = Path(__file__).with_name("pixels.py")
03-pipelines/qc/checks.py:330:    tfile = work / f"caption-times-{name}.json"
03-pipelines/qc/checks.py:493:        why = f"Jev unavailable ({type(exc).__name__}: {str(exc)[:80]})"
03-pipelines/qc/checks.py:616:    """Rule 1, by evidence: no module under cut/ or qc/ (tests excluded) imports a network client or names a posting or billed-model host."""
03-pipelines/qc/checks.py:623:                hits.append(f"{sub}/{p.name}: imports {m.group(1)}")
03-pipelines/qc/checks.py:625:                hits.append(f"{sub}/{p.name}: names host {m.group(0)}")
03-pipelines/qc/checks.py:641:    price_hits = [f for f in found + frame_findings if "price" in f]
03-pipelines/qc/checks.py:642:    name_hits = [f for f in found + frame_findings if "name" in f]
03-pipelines/qc/checks.py:648:    out = [chk("rules.publish_scan", "D6", "rule 1: no module in cut/ or qc/ imports a network client or names a posting host", not scan["hits"] and scan["files"] > 0,
03-pipelines/qc/checks.py:651:           chk("rules.price", "D6", "rule 3: no price shown", not price_hits and not ocr_missing, f"{len(price_hits)} hits", "0", json.dumps(price_hits)[:300]),
03-pipelines/qc/checks.py:652:           chk("rules.name", "D6", "rule 6: no withheld product name", not name_hits and not ocr_missing, f"{len(name_hits)} hits", "0", json.dumps(name_hits)[:300])]
03-pipelines/qc/checks.py:653:    out.append(chk("rules.other_business", "D6", "rule 4: Alex's other business never appears (name gate over text and frames; a person checks phone footage)",
03-pipelines/qc/checks.py:654:                   rehearsal and not name_hits, "rehearsal: no person, no such name in text or frames" if rehearsal else "real footage: a person checks",
03-pipelines/qc/checks.py:655:                   "no such name", level="required" if rehearsal else "human"))
03-pipelines/qc/checks.py:670:        {"n": 3, "rule": "No prices on screen until approved", "status": "fail" if price_hits else "pass", "how": "price patterns over text and OCR'd frames", "hits": price_hits},
03-pipelines/qc/checks.py:671:        {"n": 4, "rule": "Alex's other business never appears", "status": "fail" if name_hits else ("pass" if rehearsal else "needs_person"),
03-pipelines/qc/checks.py:672:         "how": "name gate over text and frames; a person checks phone footage", "human": not rehearsal},
03-pipelines/qc/checks.py:675:        {"n": 6, "rule": "No product name until it is picked", "status": "fail" if name_hits else "pass", "how": "withheld-name gate over text and OCR'd frames", "hits": name_hits},
5:which of six descriptions (one per state, all plausible for this product) matches the image. A cell is consistent when Jev's top choice is
165:            row["consistent"] = row["capture_ok"] and row["film_ok"]
167:    ok = total = 0
174:        ok += sum(1 for p in v["pairs"] if p["consistent"])
175:        total += len(v["pairs"])
176:    passed = total > 0 and ok == total and all(all(v["distinct_film_picks"].values()) for v in versions.values())
180:          "consistent": ok, "total": total, "passed": passed,
206:def validate(ev: dict, root: Path | None = None, *, runs_path: Path | None = None, work: Path | None = None) -> list[str]:
     1	# ZS Marketing Engine: the one rubric (ZAB-68)
     2	
     3	100 points. **Pass mark 98.** Nine hard gates must also be green. No open BLOCK finding.
     4	Date: 2026-11-19. Merged from `spec-fable.md` (A1-J4) and `spec-astra.md` (R01-R15). Spec: `SPEC.md`.
     5	
     6	Paths are relative to `ME=/Users/zero-suminc./projects/zs-agent-business/marketing-engine`.
     7	`O` = `07-outputs/acceptance-01`. `A` = `08-audit/acceptance-01`.
     8	
     9	## How scoring works
    10	
    11	- Every criterion is all or nothing. A failed check, a stale file or a missing artefact earns 0. There is no partial credit.
    12	- With a 98 pass mark the slack is 2 points. Two 1-point criteria may fail, or one 2-point criterion. Nothing larger.
    13	- **Judge method codes.** `CMD` = a command in `08-audit/checks/<ID>.py`, run by `engine verify <ID>`. `FILE` = a file or schema check run by the same command. `PANEL` = the blind multi-model panel of SPEC section 6.3 (Sol, Carbon, Grok, fresh Opus, at least three families, Jev for yes/no). `HUMAN` = a signed decision record from a named person. `ASTRA` = GPT-6.2 Astra reads the evidence files and scores independently.
    14	- `engine verify --run acceptance-01 --all` starts from empty outputs, runs every check, and writes `A/score.json` and `A/scorecard.md` (ID, weight, command, input hashes, observed result, artefact paths, actor, UTC time, blocker). It writes a score even on failure and exits nonzero unless the run passes.
    15	- Gate CODE: a changed check with no Sol review record scores 0. Astra scores from evidence, not from `score.json` (I4). A gap of more than 2 points between Astra and the code score fails the run.
    16	- Acceptance-01 uses rehearsal footage and replay metrics. They are labelled `internal_rehearsal`. Live attestations L1-L5 (SPEC 6.5) are not scored. A live fact that contradicts acceptance-01 turns the nightly verify red.
    17	
    18	---
    66	All D checks run on `O/day01/` (v1 and v2) from real rehearsal footage of 3 minutes or more with retakes. Synthetic TTS over a blank background fails.
    67	
    68	| ID | Pts | Observable check | Proof artefact | Judge |
    69	|---|---|---|---|---|
    70	| D1 | 2 | `ffprobe` of `final-9x16.mp4`: 1080x1920, H.264 high, yuv420p, constant 30 fps, AAC 48 kHz, 8-12 Mbps, duration 20-45 s, no watermark. `proxy-480.mp4` is 4 MB or less. Original footage is hashed and unchanged. | `O/day01/v1/qc.json`, `A/checks/D1.json` | CMD |
    71	| D2 | 3 | Every cut sits in silence. No dead air over 0.6 s. `blackdetect` and `freezedetect` empty. No repeated take (text similarity under 0.8 between kept segments). A visible change at least every 4 s. | `O/day01/v1/qc.json`, `edl.json` | CMD |
    72	| D3 | 4 | Re-transcribing the render gives word error rate 2% or less against captions. Caption offset median 80 ms or less and p95 200 ms or less. No zero or negative cue. The last spoken sentence is covered. At most two displayed lines. Every caption box inside the safe zone in every sampled frame. Font 56 px or more. Contrast 4.5:1 or more. | `O/day01/v1/qc.json`, `captions.vtt` | CMD |
    73	| D4 | 3 | First frame shows a face or the real object. On-screen hook 7 words or fewer, on screen by 0.5 s and until 1.5 s or later. First spoken word by 0.4 s. Day label present. Ending is a real question or stakes, never a follow request. | `O/day01/v1/qc.json`, `cut-sheet.md` | CMD plus Jev |
    74	| D5 | 2 | Two-pass loudnorm: integrated -14 LUFS +/- 1, true peak -1 dBTP or lower. Measured on the render, not the plan. | `O/day01/v1/qc.json` | CMD |
    75	| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I looked for anything private". Rules 1-9 pass. | `O/day01/v1/redactions.json`, `A/checks/D6.json`, `A/decisions.jsonl` | CMD plus Jev plus HUMAN (the tick) |
    76	| D7 | 3 | Twelve motion blocks exist in `06-templates/motion/`, each with `block.html`, `params.schema.json`, `reference.json` naming a real reference, and five-frame PNGs (0/25/50/75/100%). Each passes `npx hyperframes@0.9.70 check`. No linear tween on UI elements. Blocks read tokens from `05-brand/brand.json`; changing one token and re-rendering changes every block (rebrand test). Day 1 uses at least six blocks. | `06-templates/motion/*/`, `A/checks/D7.json` | CMD plus PANEL (stills pack) |
    77	| D8 | 3 | Review pack complete: all files in SPEC 3.4 P4. `review.html` runs offline and lets a reviewer replay 2 s either side of each cut, see IG and TikTok overlay crops, read the nine rules, and enter "restore the word at 00:12". A change request produces `v2` in 10 minutes or less (a one-caption change in 5 or less), v1 stays intact, and the v1 approval fails on v2. Unfamiliar-reviewer test: proof shot, rights line and both captions found in 90 s or less (timed record). A killed render replays to one canonical file. | `O/day01/v1/`, `O/day01/v2/`, `A/checks/D8.json` | CMD plus HUMAN (timed test) |
    78	
    79	## E. Product film (8)
    80	
    81	| ID | Pts | Observable check | Proof artefact | Judge |
    82	|---|---|---|---|---|
    83	| E1 | 3 | `film-16x9.mp4` (45-75 s), `vertical-9x16.mp4` (15-30 s) and a 1:1 render exist, pass the container and loudness checks of D1 and D5, and carry captions in the safe zone. `scenes.json` holds editable scene sources. Correcting a scene from a reviewer note re-renders with all unaffected scenes frame-identical to v1 (`v2/`). | `O/product/`, `A/checks/E1.json` | CMD |
    84	| E2 | 3 | Recreated UI is labelled "simplified" on screen. `fidelity.md` maps each shown behaviour to a real capture, build SHA or version and an action receipt, with at least three product states; Jev finds every pair consistent. `claims.md` lists every claim with a person's tick. The film makes no revenue, ranking or result promise (Jev and Sol claim check). A prototype is not shown as a shipped feature. | `O/product/fidelity.md`, `claims.md`, `A/checks/E2.json` | CMD plus Jev plus HUMAN (claims tick) |
    85	| E3 | 1 | Name and price render only when `name_approved` and `price_approved` are true. The planted-name test (HG7) fails QC on the unapproved path. Canvas-made claims carry a project ID, export receipt and tool trace, or the claim is absent. | `A/checks/E3.json` | CMD |
    86	| E4 | 1 | At least one generative b-roll clip is used in `O/day01/` or `O/product/`. `generate cost` ran first and its output is in the ledger. Manifest holds job ID, model, credits and prompt. Jev finds no person and no UI in the clip. Weekly credit cap recorded. | `O/product/manifest.json`, `data/spend.jsonl`, `A/checks/E4.json` | CMD plus Jev |

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/stills/jevlib.py | sed -n '1,205p' && nl -ba 03-pipelines/_lib/runlog.py | sed -n '1,185p' && nl -ba 03-pipelines/stills/tests/test_stills.py | sed -n '1,35p;220,250p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Jev (TypeSafe) calls for the stills pipeline: choice and yes/no questions about images, logged to the run log.
     2	
     3	Jev takes PNG or JPEG with both sides from 280 to 1568 px and no EXIF. It judges; it never writes copy.
     4	Every call goes through the `jev-decide` CLI (host `jev-mcp`) and is written to data/runs.jsonl.
     5	"""
     6	from __future__ import annotations
     7	
     8	import json
     9	import math
    10	import random
    11	import shutil
    12	import subprocess
    13	from pathlib import Path
    14	
    15	from _lib import models
    16	
    17	from . import procs
    18	
    19	JEV_MODEL_LABEL = "jev-1.14.0"
    20	JEV_KEYS = ("TYPESAFE_API_KEY",)   # the one approved vendor key `jev-decide` may read; no billed key is ever kept
    21	
    22	
    23	class JevCallError(RuntimeError):
    24	    pass
    25	
    26	
    27	def ask(state: dict, questions: dict, images: dict[str, Path], *, step: str, handle=None, timeout: float = 90.0,
    28	        runner=None) -> dict:
    29	    """Return {"model", "answers": {qid: answer}}. `runner(payload_json) -> stdout` is for tests."""
    30	    payload = json.dumps({"state": state, "questions": questions, "timeout": timeout,
    31	                          "images": {k: str(v) for k, v in images.items()}})
    32	    ok, err, doc = True, None, {}
    33	    env_report = procs.child_env_report(JEV_KEYS)
    34	    try:
    35	        if runner is not None:
    36	            raw = runner(payload)
    37	        else:
    38	            p, env_report = procs.clean_run(["jev-decide"], keep=JEV_KEYS, input=payload, timeout=timeout + 30)
    39	            if p.returncode != 0:
    40	                raise JevCallError(f"jev-decide exit {p.returncode}: {p.stderr.strip()[-200:]}")
    41	            raw = p.stdout
    42	        doc = json.loads(raw)
    43	        if not isinstance(doc.get("answers"), dict):
    44	            raise JevCallError("jev-decide returned no answers")
    45	    except (JevCallError, ValueError, OSError, subprocess.TimeoutExpired) as exc:
    46	        ok, err = False, f"{type(exc).__name__}: {exc}"
    47	    models.record_external_call(host="jev-mcp", model=JEV_MODEL_LABEL, pipeline="stills", step=step,
    48	                                prompt=json.dumps({"state": state, "questions": questions}), ok=ok, error=err,
    49	                                handle=handle, env_report=env_report)
    50	    if not ok:
    51	        raise JevCallError(err or "jev failed")
    52	    return doc
    53	
    54	
    55	def shuffled_options(true_text: str, distractors: list[str], seed: str) -> tuple[dict[str, str], str]:
    56	    """({label: text}, true_label) with a stable shuffle, so the right answer is not always first."""
    57	    texts = [true_text, *distractors]
    58	    order = list(range(len(texts)))
    59	    random.Random(seed).shuffle(order)
    60	    labels = {f"opt{n + 1}": texts[i] for n, i in enumerate(order)}
    61	    true_label = next(k for k, v in labels.items() if v == true_text)
    62	    return labels, true_label
    63	
    64	
    65	def resize_png(src: Path, dst: Path, w: int, h: int, *, crop: tuple[int, int, int, int] | None = None,
    66	               flags: str = "lanczos") -> Path:
    67	    """ffmpeg resize (optional crop x,y,w,h first). The output has no metadata."""
    68	    if shutil.which("ffmpeg") is None:
    69	        raise JevCallError("ffmpeg is not installed")
    70	    vf = []
    71	    if crop:
    72	        cx, cy, cw, ch = crop
    73	        vf.append(f"crop={cw}:{ch}:{cx}:{cy}")
    74	    vf.append(f"scale={w}:{h}:flags={flags}")
    75	    dst.parent.mkdir(parents=True, exist_ok=True)
    76	    cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(src), "-vf", ",".join(vf), "-frames:v", "1",
    77	           "-map_metadata", "-1", str(dst)]
    78	    r = procs.run(cmd, timeout=60)
    79	    if r.returncode != 0:
    80	        raise JevCallError(f"ffmpeg resize failed: {r.stderr.strip()[:200]}")
    81	    return dst
    82	
    83	
    84	def choice_of(answer: dict, labels) -> tuple[str, float, dict]:
    85	    """(label, probability of that label, all probabilities). Raises when the answer is not a valid choice."""
    86	    label = answer.get("choice")
    87	    probs = answer.get("probabilities") or {}
    88	    if label not in labels:
    89	        raise JevCallError(f"unexpected choice {label!r}")
    90	    return label, float(probs.get(label, 0.0)), {k: float(v) for k, v in probs.items()}
    91	
    92	
    93	def distribution_problems(probs: dict, labels, chosen: str | None = None, *, tol: float = 0.03) -> list[str]:
    94	    """A recorded answer distribution must be complete, finite, in [0, 1], sum to 1 (within `tol`) and have
    95	    `chosen` as its top entry. Returns the problems (empty list = valid)."""
    96	    out = []
    97	    if not isinstance(probs, dict) or set(probs) != set(labels):
    98	        return [f"the answer distribution does not cover exactly the offered options ({sorted(probs) if isinstance(probs, dict) else probs!r})"]
    99	    vals = []
   100	    for k, v in probs.items():
   101	        if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) or not 0 <= v <= 1:
   102	            out.append(f"probability for {k!r} is not a finite number in [0, 1]: {v!r}")
   103	        else:
   104	            vals.append(float(v))
   105	    if out:
   106	        return out
   107	    if abs(sum(vals) - 1.0) > tol:
   108	        out.append(f"the probabilities sum to {sum(vals):.3f}, not 1")
   109	    if chosen is not None:
   110	        if chosen not in probs:
   111	            out.append(f"the chosen option {chosen!r} is not among the options")
   112	        elif probs[chosen] < max(vals) - 1e-9:
   113	            out.append(f"the chosen option {chosen!r} is not the most probable one")
   114	    return out
     1	"""Run log (data/runs.jsonl) and the host audit for HG4.
     2	
     3	Every job writes a `start` row and an `end` row; every model call writes a `model_call` row with the
     4	hosts it contacted and an `env_report` of booleans (never values). `host_audit()` reads those rows and
     5	reports any call to a denied host, any host that is not on the allow-list, any call with no host
     6	record and any child environment that held a billed key.
     7	"""
     8	from __future__ import annotations
     9	
    10	import time
    11	import uuid
    12	from contextlib import contextmanager
    13	from dataclasses import dataclass, field
    14	from typing import Iterator
    15	
    16	from .data import Store, default_store, utc_now
    17	from .manifest import new_run_id
    18	from .secrets_scan import redact
    19	
    20	
    21	def _safe_err(error: str | None) -> str | None:
    22	    return redact(error)[:500] if error else None
    23	
    24	
    25	@dataclass
    26	class RunHandle:
    27	    run_id: str
    28	    pipeline: str
    29	    step: str
    30	    store: Store
    31	    rehearsal: bool = False
    32	    slot_date: str | None = None
    33	    started_mono: float = field(default_factory=time.monotonic)
    34	    started_at: str = field(default_factory=utc_now)
    35	    ended: bool = False
    36	
    37	    def _row(self, event: str, status: str, **kw) -> dict:
    38	        row = {"run_id": self.run_id, "pipeline": self.pipeline, "step": self.step,
    39	               "event": event, "status": status, "started_at": self.started_at}
    40	        if self.slot_date:
    41	            row["slot_date"] = self.slot_date
    42	        row.update({k: v for k, v in kw.items() if v is not None})
    43	        return row
    44	
    45	    def start(self) -> "RunHandle":
    46	        self.store.append("runs", self._row("start", "started"), rehearsal=self.rehearsal,
    47	                          idempotency_key=f"{self.run_id}:{self.step}:start")
    48	        return self
    49	
    50	    def model_call(self, *, models: list[str], hosts: list[str], env_report: dict, status: str = "ok",
    51	                   exit_code: int | None = None, duration_s: float | None = None,
    52	                   error: str | None = None, data: dict | None = None, seq: str | None = None) -> dict:
    53	        row = self._row("model_call", status, models=models, hosts=hosts, env_report=env_report,
    54	                        exit_code=exit_code, duration_s=duration_s, error=_safe_err(error))
    55	        if data:
    56	            row["data"] = data
    57	        # a letter first, then hex: never a long all-digit run, which the card scanner reads as a card number
    58	        key = f"{self.run_id}:{self.step}:call:{seq or 'c' + uuid.uuid4().hex[:20]}"
    59	        return self.store.append("runs", row, rehearsal=self.rehearsal, idempotency_key=key).row
    60	
    61	    def end(self, status: str = "ok", *, error: str | None = None, exit_code: int | None = None,
    62	            log_path: str | None = None) -> dict:
    63	        self.ended = True
    64	        dur = round(time.monotonic() - self.started_mono, 3)
    65	        row = self._row("end", status, finished_at=utc_now(), duration_s=dur, exit_code=exit_code,
    66	                        log_path=log_path, error=_safe_err(error))
    67	        return self.store.append("runs", row, rehearsal=self.rehearsal,
    68	                                 idempotency_key=f"{self.run_id}:{self.step}:end").row
    69	
    70	
    71	def begin(pipeline: str, step: str, *, run_id: str | None = None, store: Store | None = None,
    72	          rehearsal: bool = False, slot_date: str | None = None) -> RunHandle:
    73	    h = RunHandle(run_id or new_run_id(pipeline), pipeline, step, store or default_store(), rehearsal, slot_date)
    74	    return h.start()
    75	
    76	
    77	@contextmanager
    78	def run(pipeline: str, step: str, **kw) -> Iterator[RunHandle]:
    79	    """Record start and end. An exception becomes a failed end row and is re-raised."""
    80	    h = begin(pipeline, step, **kw)
    81	    try:
    82	        yield h
    83	    except BaseException as exc:
    84	        if not h.ended:
    85	            h.end("failed", error=f"{type(exc).__name__}: {exc}")
    86	        raise
    87	    else:
    88	        if not h.ended:
    89	            h.end("ok")
    90	
    91	
    92	# ---- HG4 host audit --------------------------------------------------------------------------
    93	def host_audit(store: Store | None = None) -> dict:
    94	    """Audit every model_call row (live and rehearsal). `ok` is true only when nothing is wrong."""
    95	    from . import models
    96	    store = store or default_store()
    97	    calls = 0
    98	    host_counts: dict[str, int] = {}
    99	    violations: list[dict] = []
   100	    for row in store.read("runs", rehearsal=None):
   101	        if row.get("event") != "model_call":
   102	            continue
   103	        calls += 1
   104	        hosts = row.get("hosts") or []
   105	        if not hosts:
   106	            violations.append({"id": row["id"], "problem": "model call has no host record"})
   107	        for h in hosts:
   108	            host_counts[h] = host_counts.get(h, 0) + 1
   109	            why = models.host_problem(h)
   110	            if why:
   111	                violations.append({"id": row["id"], "host": h, "problem": why})
   112	        env = row.get("env_report") or {}
   113	        if not env:
   114	            violations.append({"id": row["id"], "problem": "model call has no env_report"})
   115	        elif env.get("billed_keys_present") is not False:
   116	            violations.append({"id": row["id"], "problem": "child environment held a billed key (or the report is unclear)"})
   117	        for m in row.get("models") or []:
   118	            if models.banned(m):
   119	                violations.append({"id": row["id"], "model": m, "problem": "banned model id"})
   120	    return {"model_calls": calls, "hosts": host_counts, "violations": violations, "ok": not violations,
   121	            "allow_list": sorted(models.HOST_ALLOW), "deny_list": sorted(models.HOST_DENY)}
     1	"""Stills pipeline: gates fail on bad input, pure helpers, Jev wrapper with a stub runner, b-roll parsing and HG6 verdict.
     2	No network, no model, no Higgsfield call, no spend."""
     3	from __future__ import annotations
     4	
     5	import json
     6	import tempfile
     7	import unittest
     8	from pathlib import Path
     9	
    10	from _lib.tests.helpers import RootCase
    11	from _lib.paths import engine_root
    12	from stills import broll, build, check, facts, jevlib, pixels, render
    13	
    14	CANVAS = "#050505"
    15	REAL = engine_root()
    16	
    17	
    18	def audit(blocks=None, runs=None, **kw):
    19	    a = {"blocks": blocks or [], "runs": runs or [], "fonts_loaded": ["Inter 400", "Roboto Mono 500"], "decor": []}
    20	    a.update(kw)
    21	    return a
    22	
    23	
    24	def block(role, text, rect=(90, 500, 900, 700)):
    25	    return {"role": role, "text": text, "rect": list(rect), "size": 60}
    26	
    27	
    28	def run(text="x", size=60, role="headline", family="Inter", color="rgb(240, 240, 240)", rect=(0, 0, 1, 1)):
    29	    return {"text": text, "size": size, "role": role, "family": family, "color": color, "rect": list(rect)}
    30	
    31	
    32	class Gates(unittest.TestCase):
    33	    def test_sizes(self):
    34	        self.assertEqual(check.check_sizes("slide-01.png", {"width": 1080, "height": 1350}), [])
    35	        self.assertTrue(check.check_sizes("slide-01.png", {"width": 1080, "height": 1920}))
   220	
   221	
   222	class JevLib(unittest.TestCase):
   223	    def test_shuffle_is_stable_and_keeps_truth(self):
   224	        a = jevlib.shuffled_options("true", ["a", "b", "c"], "seed")
   225	        b = jevlib.shuffled_options("true", ["a", "b", "c"], "seed")
   226	        self.assertEqual(a, b)
   227	        labels, truth = a
   228	        self.assertEqual(labels[truth], "true")
   229	        self.assertEqual(len(labels), 4)
   230	
   231	    def test_choice_of(self):
   232	        ans = {"choice": "opt2", "probabilities": {"opt1": 0.1, "opt2": 0.9}}
   233	        self.assertEqual(jevlib.choice_of(ans, {"opt1": "x", "opt2": "y"})[:2], ("opt2", 0.9))
   234	        with self.assertRaises(jevlib.JevCallError):
   235	            jevlib.choice_of({"choice": "zzz"}, {"opt1": "x"})
   236	
   237	    def test_ask_with_runner_logs_and_returns(self):
   238	        doc = jevlib.ask({"s": 1}, {"q": {"type": "noul", "instructions": "i"}}, {},
   239	                         step="t", runner=lambda payload: json.dumps({"answers": {"q": {"probability": 0.8}}}))
   240	        self.assertEqual(doc["answers"]["q"]["probability"], 0.8)
   241	
   242	    def test_ask_raises_on_bad_output(self):
   243	        with self.assertRaises(jevlib.JevCallError):
   244	            jevlib.ask({}, {}, {}, step="t", runner=lambda p: json.dumps({"oops": 1}))
   245	
   246	
   247	class Broll(RootCase):
   248	    def test_default_prompt_is_clean(self):
   249	        self.assertEqual(broll.prompt_problems(broll.PROMPT), [])
   250	

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/product/tests/test_gates.py | sed -n '158,176p;228,260p;460,475p' && sed -n '1,32p' 05-brand/brand.json && rg -n -C 3 'name|rules\\(' 03-pipelines/qc/tests/test_checks.py | tail -28" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   158	        self.assertTrue(any(s.get("problem") for s in ev["states"]))
   159	
   160	    def test_build_problems_name_each_gap(self):
   161	        self.assertTrue(fidelity.build_problems({}))
   162	        good = {"git_head": "a" * 40, "served_build_id": "x1", "next_build_id": "x1", "served_html_sha256": "b" * 64, "source_clean": True}
   163	        self.assertEqual(fidelity.build_problems(good), [])
   164	        self.assertTrue(fidelity.build_problems({**good, "served_build_id": "other"}))
   165	        self.assertTrue(fidelity.build_problems({**good, "source_clean": False}))
   166	        self.assertTrue(fidelity.build_problems({**good, "served_html_sha256": None}))
   167	
   168	    def test_source_evidence_needs_a_recorded_revision(self):
   169	        self.assertFalse(fidelity.source_has("app/page.tsx", "x", None))
   170	        self.assertFalse(fidelity.source_has("app/page.tsx", "x", "not-a-sha"))
   171	
   172	
   173	class Timelines(unittest.TestCase):
   174	    """WARN 3 and WARN 5: strict timelines, derived change sets, hook caption geometry."""
   175	
   176	    def sc(self, *rows):
   228	    def tsv(self, *words):
   229	        head = "level\tpage_num\tblock_num\tpar_num\tline_num\tword_num\tleft\ttop\twidth\theight\tconf\ttext"
   230	        return "\n".join([head] + [f"5\t1\t1\t1\t1\t{i}\t{x}\t{y}\t{w}\t{h}\t{c}\t{txt}" for i, (x, y, w, h, c, txt) in enumerate(words, 1)])
   231	
   232	    def test_caption_words_are_parsed_and_noise_is_dropped(self):
   233	        got = checks.parse_tsv_words(self.tsv((100, 400, 200, 50, 90, "Drawn"), (320, 400, 90, 50, 20, "noise"), (10, 10, 20, 20, 95, "a")))
   234	        self.assertEqual([w["text"] for w in got], ["Drawn"])
   235	
   236	    def test_caption_in_a_forbidden_band_is_a_violation(self):
   237	        rects = checks.forbidden_rects("9x16")
   238	        inside = checks.parse_tsv_words(self.tsv((300, 600, 300, 50, 90, "Centered")))
   239	        outside_top = checks.parse_tsv_words(self.tsv((300, 40, 300, 50, 90, "Cropped")))
   240	        self.assertEqual(checks.box_violations(inside, rects), [])
   241	        self.assertTrue(checks.box_violations(outside_top, rects))
   242	        self.assertGreaterEqual(len(checks.hook_sample_times(0.0, 5.0)), 4)
   243	
   244	    def test_the_safe_zone_check_looks_at_hook_scenes(self):
   245	        src = (Path(checks.__file__)).read_text()
   246	        body = src[src.index("def safe_zone_check"):src.index("# ---- v2 frame identity")]
   247	        self.assertIn("hook_geometry", body)
   248	        self.assertNotIn('== "hook":\n            continue', body)
   249	
   250	
   251	class ClaimsGate(unittest.TestCase):
   252	    """BLOCK 1 and 2: the claims table is validated row by row, never by a text fragment."""
   253	
   254	    @classmethod
   255	    def setUpClass(cls):
   256	        cls.doc = shipped_doc()
   257	        cls.ev = fidelity.evaluate(REAL, docs=[cls.doc])
   258	        cls.films = {"16x9": "a" * 64, "9x16": "b" * 64, "1x1": "c" * 64}
   259	        with tempfile.TemporaryDirectory() as t:
   260	            p = Path(t) / "claims.md"
   460	        with tempfile.TemporaryDirectory() as t:
   461	            p = Path(t) / "runs.jsonl"
   462	            p.write_text("\n".join([row("good"), row("failed", status="error"), row("wronghost", hosts=["x"]), row("otherpipe", pipeline="stills"),
   463	                                    row("wrongevent", event="other"), "not json {\"prompt_sha256\": jev-mcp"]) + "\n")
   464	            self.assertEqual(jevcheck.logged_prompt_hashes(p), {"good"})
   465	            self.assertEqual(jevcheck.logged_prompt_hashes(Path(t) / "missing.jsonl"), set())
   466	
   467	    def test_the_prompt_hash_binds_the_image_and_the_options(self):
   468	        labels = {"A": "one", "B": "two"}
   469	        a = jevcheck.prompt_sha(jevcheck.ref_of("film", "1" * 64), labels)
   470	        self.assertNotEqual(a, jevcheck.prompt_sha(jevcheck.ref_of("film", "2" * 64), labels))
   471	        self.assertNotEqual(a, jevcheck.prompt_sha(jevcheck.ref_of("capture", "1" * 64), labels))
   472	        self.assertNotEqual(a, jevcheck.prompt_sha(jevcheck.ref_of("film", "1" * 64), {"A": "one", "B": "changed"}))
   473	
   474	
   475	@unittest.skipUnless(HAVE_SHIPPED, "no shipped outputs")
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
101-
102-
103:if __name__ == "__main__":
104-    unittest.main()
105-
106-
--
111-
112-
113-def ffprobe_doc(**over):
114:    v = {"codec_type": "video", "codec_name": "h264", "pix_fmt": "yuv420p", "profile": "High", "width": 1080, "height": 1920,
115-         "r_frame_rate": "30/1", "avg_frame_rate": "30/1", "bit_rate": "9500000", "sample_aspect_ratio": "1:1"}
116:    a = {"codec_type": "audio", "codec_name": "aac", "sample_rate": "48000", "channels": 2}
117-    v.update(over.pop("video", {}))
118-    a.update(over.pop("audio", {}))
119-    return {"streams": [v, a], "format": {"duration": over.pop("duration", "30.0"), "tags": over.pop("tags", {})}}
--
368-    def test_only_a_verified_tick_turns_the_tick_on(self):
369-        self.assertTrue(self.run_(self.scan(), {"ok": True, "approver": "devin", "digest": "d" * 64, "reasons": []})["sensitive.human_tick"]["pass"])
370-        self.assertFalse(self.run_(self.scan(), {"ok": False, "reasons": ["no approval"], "digest": None})["sensitive.human_tick"]["pass"])
371:        # a pack file named tick.json in the scan record changes nothing
372-        self.assertFalse(self.run_(self.scan(human_tick={"by": "me"}))["sensitive.human_tick"]["pass"])
373-
374-
375:if __name__ == "__main__":
376-    unittest.main()
377-
378-

codex
I found two clear ways valid work can fail: E1 requires the changed scene to be `s05-approve`, and E3 requires at least 25 frames at 0.5 fps, excluding valid 45–48 second films. I’m now testing false-pass cases with commands stubbed, so the review does not run paid calls or write evidence.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n -A 32 'def record_external_call' 03-pipelines/_lib/models.py && nl -ba 03-pipelines/_lib/tests/helpers.py | sed -n '1,85p' && nl -ba 03-pipelines/_lib/paths.py | sed -n '1,95p' && nl -ba 03-pipelines/product/tests/test_product.py | sed -n '237,256p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
319:def record_external_call(*, host: str, model: str, pipeline: str, step: str, prompt: str = "",
320-                         ok: bool = True, error: str | None = None, rehearsal: bool = False,
321-                         store: Store | None = None, handle: runlog.RunHandle | None = None,
322-                         spend_usd: float | None = None, approved_ref: str | None = None,
323-                         env_report: dict | None = None) -> dict:
324-    """Log a call made outside this adapter (the Jev MCP tool, a browser-driven engine). The host must
325-    be allow-listed and the model must not be banned, exactly as for a call made here. A call to a
326-    metered host needs `spend_usd`, which is checked and recorded like any other spend."""
327-    assert_host_ok(host)
328-    assert_model_ok(model)
329-    store = store or default_store()
330-    run_id = handle.run_id if handle else runlog.new_run_id(pipeline)
331-    if normalise_host(host) in METERED_HOSTS:
332-        _reserve_spend(host, spend_usd, run_id=run_id, pipeline=pipeline, step=step, model=model,
333-                       approved_ref=approved_ref, rehearsal=rehearsal, store=store)
334-    own = handle is None
335-    h = handle or runlog.begin(pipeline, step, run_id=run_id, store=store, rehearsal=rehearsal)
336-    safe_err = secrets_scan.redact(error or "", prompt=prompt) or None
337-    row = h.model_call(models=[model], hosts=[host],
338-                       env_report={**(env_report or {"billed_keys_present": False}), "external": True},
339-                       status="ok" if ok else "failed", error=safe_err,
340-                       data={"backend": "external", "prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest(),
341-                             "prompt_chars": len(prompt)})
342-    if own:
343-        h.end("ok" if ok else "failed", error=safe_err)
344-    return row
345-
346-
347-def describe() -> dict:
348-    return {
349-        "backends": {n: {"exe": b.exe, "host": b.host, "default_model": b.default_model,
350-                         "installed": shutil.which(b.exe) is not None, "note": b.note}
351-                     for n, b in BACKENDS.items()},
     1	"""Shared test helpers: a throwaway engine root with the stack files copied in."""
     2	from __future__ import annotations
     3	
     4	import shutil
     5	import tempfile
     6	import unittest
     7	from pathlib import Path
     8	
     9	from _lib import paths
    10	from _lib.data import Store
    11	
    12	REAL_ROOT = paths.DEFAULT_ROOT
    13	
    14	
    15	def creator(handle: str = "h", **kw) -> dict:
    16	    row = {"platform": "youtube", "handle": handle, "url": f"https://example.test/{handle}",
    17	           "added_by": "test", "status": "proposed", "source_url": f"https://example.test/{handle}",
    18	           "rights_note": "test row; no third-party material"}
    19	    row.update(kw)
    20	    return row
    21	
    22	
    23	class RootCase(unittest.TestCase):
    24	    """Each test gets its own empty engine root (data/, 02-stack/)."""
    25	
    26	    def setUp(self) -> None:
    27	        self._tmp = tempfile.TemporaryDirectory(prefix="engine-test-")
    28	        self.addCleanup(self._tmp.cleanup)
    29	        self.root = Path(self._tmp.name).resolve()
    30	        (self.root / "02-stack").mkdir()
    31	        for name in ("budget.json", "versions.lock.json"):
    32	            shutil.copy(REAL_ROOT / "02-stack" / name, self.root / "02-stack" / name)
    33	        self.store = Store(self.root)
    34	        self.store.ensure_files()
     1	"""Engine root and folder map (SPEC 9). Override the root with ZS_ENGINE_ROOT (tests do)."""
     2	from __future__ import annotations
     3	
     4	import os
     5	import sys
     6	from pathlib import Path
     7	
     8	_THIS = Path(__file__).resolve()
     9	DEFAULT_ROOT = _THIS.parents[2]  # .../marketing-engine
    10	
    11	FOLDERS = (
    12	    "bin", "02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates",
    13	    "07-outputs", "08-audit", "data", "assets",
    14	)
    15	
    16	
    17	def engine_root() -> Path:
    18	    override = os.environ.get("ZS_ENGINE_ROOT")
    19	    return Path(override).resolve() if override else DEFAULT_ROOT
    20	
    21	
    22	def pipelines_dir(root: Path | None = None) -> Path:
    23	    return (root or engine_root()) / "03-pipelines"
    24	
    25	
    26	def data_dir(root: Path | None = None) -> Path:
    27	    return (root or engine_root()) / "data"
    28	
    29	
    30	def bootstrap() -> Path:
    31	    """Put 03-pipelines on sys.path so `import _lib` works from any script. Returns the root."""
    32	    p = str(_THIS.parents[1])
    33	    if p not in sys.path:
    34	        sys.path.insert(0, p)
    35	    return engine_root()
    36	
    37	
    38	def rel_to_root(path: str | Path, root: Path | None = None) -> str:
    39	    root = root or engine_root()
    40	    p = Path(path)
    41	    try:
    42	        return p.resolve().relative_to(root.resolve()).as_posix()
    43	    except ValueError:
    44	        return p.as_posix()
   237	    @unittest.skipUnless(HAVE_FFMPEG, "ffmpeg not installed")
   238	    def test_framemd5_tells_identical_from_different(self):
   239	        with tempfile.TemporaryDirectory() as t:
   240	            t = Path(t)
   241	            a, b = t / "a.mp4", t / "b.mp4"
   242	            for dest, colour in ((a, "red"), (b, "blue")):
   243	                subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c={colour}:s=64x64:r=30:d=2",
   244	                                "-c:v", "libx264", "-pix_fmt", "yuv420p", str(dest)], check=True)
   245	            same = checks.framemd5(a, 0, 30)
   246	            self.assertEqual(len(same), 30)
   247	            self.assertEqual(same, checks.framemd5(a, 0, 30))
   248	            self.assertNotEqual(same, checks.framemd5(b, 0, 30))
   249	            scenes = [{"id": "x", "start": 0.0, "dur": 1.0}, {"id": "y", "start": 1.0, "dur": 1.0}]
   250	            rep = checks.identity_report(a, a, scenes, scenes)
   251	            self.assertTrue(all(r["identical"] for r in rep["scenes"]))
   252	            rep2 = checks.identity_report(a, b, scenes, scenes)
   253	            self.assertFalse(any(r["identical"] for r in rep2["scenes"]))
   254	
   255	
   256	class ReviewerNote(unittest.TestCase):

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import sys, importlib.util, json
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
sys.path.insert(0,str(Path(\"03-pipelines\").resolve()))
from verify import checklib
from verify.ctx import Ctx
def load(n):
 spec=importlib.util.spec_from_file_location(n,Path(\"08-audit/checks\")/(n+\".py\")); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
E1,E2=load(\"E1\"),load(\"E2\")
class CX:
 shared=SimpleNamespace(dec={\"E2-claims-tick\":{\"state\":\"recorded\"}})
 all_of=Ctx.all_of; failed=Ctx.failed; passed=Ctx.passed; waiting=Ctx.waiting; _result=Ctx._result
 def path(self,p): return Path(p)
 def sha(self,p): return \"h\"
 def engine(self,*a,**k): return SimpleNamespace(ok=True,out=\"OK: genuine approval\")
 def json(self,p,d=None): return self.docs.get(str(p),d)
 def text(self,p,d=\"\"): return self.texts.get(str(p),d)
 def sh(self,a,**k): return SimpleNamespace(ok=True,out=\"simplified\")
cx=CX()
# Valid claims-machine fixture, but no Jev pairs and no fidelity behaviour table.
scenes=[{\"id\":\"s%02d\"%i,\"headline\":\"A customer asks.\",\"support\":\"A person decides.\",\"claims\":[\"C01\"]} for i in range(11)]
rec={\"receipts\":[{\"state\":x,\"screenshot\":x+\".png\",\"dom_text\":x+\".txt\",\"screenshot_sha256\":\"h\",\"dom_sha256\":\"h\",\"expect\":\"Inbox\",\"observed_ok\":True,\"build\":{\"next_build_id\":\"b\",\"served_build_id\":\"b\"}} for x in (\"a\",\"b\",\"c\")]}
cx.docs={E2.P+\"/capture/receipts.json\":rec,E2.P+\"/scenes.json\":{\"formats\":{\"16x9\":{\"scenes\":scenes}}},E2.P+\"/jev.json\":{\"total\":24,\"consistent\":24,\"passed\":True,\"min_probability\":.9,\"receipts_sha256\":\"h\"},E2.P+\"/claims-tick.json\":{\"present\":True}}
cx.texts={E2.P+\"/claims.md\":\"| C01 | A customer asks. A person decides. |\",E2.P+\"/fidelity.md\":\"b recreation invented Simplified:\"}
cx.texts.update({E2.P+\"/capture/\"+x+\".txt\":\"Inbox\" for x in (\"a\",\"b\",\"c\")})
with patch.object(checklib,\"tempdir\",return_value=Path(\"/tmp/not-created\")),patch.object(checklib,\"rmtree\"),patch.object(checklib,\"tests_part\",return_value=(\"tests\",True,\"stubbed unrelated tests\")):
 r=E2.run(cx)
 print(\"E2 summary-only Jev, no behaviour table, single format, HUMAN recorded =>\",r[\"passed\"],\"waiting=\",r.get(\"waiting_on_person\"))
 # Literal result promise missed by regex.
 for s in scenes:s[\"headline\"]=\"Triple your sales\";s[\"support\"]=\"Get more customers\"
 cx.texts[E2.P+\"/claims.md\"]=\"| C01 | Triple your sales. Get more customers |\"
 print(\"E2 result promise triple sales passes machine scan =>\",E2.run(cx)[\"parts\"][3][\"ok\"])
 # Missing capture files/hashes and unconstrained expected phrase.
 for rcp in rec[\"receipts\"]:rcp.pop(\"screenshot_sha256\");rcp.pop(\"dom_sha256\");rcp[\"expect\"]=\".*\"
 cx.sha=lambda p: \"h\" if not str(p).startswith(E2.P+\"/capture/\") else ( \"h\" if str(p).endswith(\"receipts.json\") else None )
 for x in (\"a\",\"b\",\"c\"):cx.texts.pop(E2.P+\"/capture/\"+x+\".txt\")
 r=E2.run(cx)
 print(\"E2 all screenshot+DOM files missing, omitted hashes, expect=.* => capture parts\",[(p[\"ok\"],p[\"name\"][:28]) for p in r[\"parts\"][:2]],\"entire passed=\",r[\"passed\"])
# E1 probe result: nominal 30, different average rate, watermark.
def probe(c,p):
 fmt=next(k for k,v in E1.FILMS.items() if p.endswith(v[0]))
 _,(w,h),(lo,hi)=E1.FILMS[fmt]
 return {\"streams\":[{\"codec_type\":\"video\",\"width\":w,\"height\":h,\"codec_name\":\"h264\",\"profile\":\"High\",\"pix_fmt\":\"yuv420p\",\"r_frame_rate\":\"30/1\",\"avg_frame_rate\":\"25/1\"},{\"codec_type\":\"audio\",\"codec_name\":\"aac\",\"sample_rate\":\"48000\"}],\"format\":{\"duration\":lo,\"bit_rate\":9000000,\"tags\":{\"comment\":\"watermarked\"}}}
with patch.object(checklib,\"probe\",side_effect=probe),patch.object(checklib,\"loudness\",return_value={\"lufs\":-14,\"true_peak\":-1}):
 print(\"E1 nominal30 avg25 =>\",all(x[1] for x in E1.film_parts(cx,E1.P,\"\")))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
E2 summary-only Jev, no behaviour table, single format, HUMAN recorded => True waiting= None
E2 result promise triple sales passes machine scan => True
E2 all screenshot+DOM files missing, omitted hashes, expect=.* => capture parts [(True, 'at least 3 states are captur'), (True, "every receipt's expected phr")] entire passed= True
E1 nominal30 avg25 => True

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import sys, importlib.util
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
sys.path.insert(0,str(Path(\"03-pipelines\").resolve()))
from verify import checklib
from verify.ctx import Ctx
spec=importlib.util.spec_from_file_location(\"E1\",Path(\"08-audit/checks/E1.py\")); m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
def probe(c,p):
 fmt=next(k for k,v in m.FILMS.items() if p.endswith(v[0]))
 _,(w,h),_=m.FILMS[fmt]
 return {\"streams\":[{\"codec_type\":\"video\",\"width\":w,\"height\":h,\"codec_name\":\"h264\",\"profile\":\"High\",\"pix_fmt\":\"yuv420p\",\"r_frame_rate\":\"30/1\"},{\"codec_type\":\"audio\",\"codec_name\":\"aac\",\"sample_rate\":\"48000\"}],\"format\":{\"duration\":50 if fmt==\"16x9\" else 25,\"bit_rate\":9000000}}
class CX:
 all_of=Ctx.all_of; failed=Ctx.failed; passed=Ctx.passed; _result=Ctx._result
 def path(self,p):return Path(p)
 def sha(self,p):return \"v2-hash\" if \"/v2/\" in str(p) else \"v1-hash\"
 def json(self,p,d=None):return self.docs.get(p,d)
 def sh(self,args,**k):
  if args[0]==m.TESS:
   # Inside old starting rectangle, outside adopted y>=288 and x>=120.
   row=\"5\\t1\\t1\\t1\\t1\\t1\\t100\\t260\\t40\\t20\\t95\\tCaption\"
   return SimpleNamespace(out=\"header\\n\"+ \"\\n\".join([row]*3),ok=True)
  if \"framemd5\" in args:
   which=args[args.index(\"-i\")+1];self.frame_reads.append(which)
   vals=[\"v1\"]*1500
   if \"/v2/\" in which:
    for i in range(300,600):vals[i]=\"v2\"
   return SimpleNamespace(out=\"\\n\".join(\"0, 0, 0, 1, 1, \"+x for x in vals),ok=True)
  return SimpleNamespace(out=\"\",ok=True)
cx=CX();cx.frame_reads=[]
formats={}
for fmt in m.FILMS:
 dur=[10,10,30] if fmt==\"16x9\" else [5,10,10]
 formats[fmt]={\"scenes\":[{\"id\":i,\"headline\":\"Caption\",\"kind\":\"custom\",\"dur\":d} for i,d in zip([\"s01\",\"s05-approve\",\"s03\"],dur)],\"render\":{\"output_sha256\":\"v1-hash\"}}
cx.docs={m.P+\"/manifest.json\":{\"outputs\":[{\"path\":\"film-16x9.mp4\",\"sha256\":\"v1-hash\"}]},m.P+\"/scenes.json\":{\"formats\":formats},m.P+\"/v2/scenes.json\":{\"parent\":\"unverified-parent\",\"note_sha256\":\"unverified-note\"},m.P+\"/v2/identity.json\":{\"changed_scenes\":[\"s05-approve\"],\"films\":{\"v1\":{\"16x9\":\"v1-hash\"},\"v2\":{\"16x9\":\"v2-hash\"}}}}
with patch.object(checklib,\"probe\",side_effect=probe),patch.object(checklib,\"loudness\",return_value={\"lufs\":-14,\"true_peak\":-1}),patch.object(checklib,\"tempdir\",return_value=Path(\"/tmp/not-created\")),patch.object(checklib,\"rmtree\"),patch.object(checklib,\"tests_part\",return_value=(\"tests\",True,\"stubbed unrelated tests\")):
 r=m.run(cx)
 print(\"E1 out-of-adopted-zone caption + bogus note/parent passes:\",r[\"passed\"])
 print(\"frame comparison reads:\",cx.frame_reads)
 # Exactly same valid correction, but reviewer chose a different scene.
 formats[\"16x9\"][\"scenes\"][1][\"id\"]=\"s02\"
 cx.docs[m.P+\"/v2/identity.json\"][\"changed_scenes\"]=[\"s02\"]
 r=m.run(cx);print(\"E1 correction to another scene fails:\",[(p[\"name\"][:33],p[\"ok\"]) for p in r[\"parts\"] if not p[\"ok\"]])
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
E1 out-of-adopted-zone caption + bogus note/parent passes: True
frame comparison reads: ['07-outputs/acceptance-01/product/film-16x9.mp4', '07-outputs/acceptance-01/product/v2/film-16x9.mp4']
E1 correction to another scene fails: [("v2 re-render: this check's framem", False)]

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import sys, importlib.util, json
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
sys.path.insert(0,str(Path(\"03-pipelines\").resolve()))
from verify import checklib
from verify.ctx import Ctx
spec=importlib.util.spec_from_file_location(\"E3\",Path(\"08-audit/checks/E3.py\"));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
raw=Path.read_text
class Temp:
 def __truediv__(self,x):return Path(\"/tmp/not-created\")/x
 def glob(self,pat):return [Path(\"/tmp/not-created\")/(\"f%03d.png\"%i) for i in range(self.n)]
 n=30
class CX:
 all_of=Ctx.all_of;failed=Ctx.failed;passed=Ctx.passed;_result=Ctx._result
 def path(self,p):return Path(p).absolute()
 def json(self,p,d=None):
  try:return json.loads(raw(Path(p)))
  except (OSError,ValueError):return d
 def exists(self,p):return str(p)==\"data/canvas-claims.jsonl\"
 def sh(self,*a,**k):return SimpleNamespace(ok=self.ocr_ok,out=\"no text\",rc=0 if self.ocr_ok else 127)
 ocr_ok=True
cx=CX();temp=Temp()
def text(p,*a,**k):
 t=raw(p,*a,**k)
 return t+\"\\nMade in the canvas\\n\" if p.name==\"claims.md\" and \"/product/\" in str(p) else t
with patch.object(checklib,\"tempdir\",return_value=temp),patch.object(checklib,\"rmtree\"),patch.object(checklib,\"pytest_part\",return_value=(\"tests\",True,\"stubbed unrelated tests\")),patch.object(Path,\"read_text\",text):
 r=m.run(cx)
 print(\"E3 empty/unread canvas provenance path + claim =>\",[(p[\"ok\"],p[\"detail\"]) for p in r[\"parts\"] if \"canvas has a project\" in p[\"name\"]])
 print(\"other failed parts:\",[(p[\"name\"][:25],p[\"detail\"]) for p in r[\"parts\"] if not p[\"ok\"]])
 cx.ocr_ok=False
 r=m.run(cx)
 print(\"E3 30 frame files but every OCR command fails =>\",r[\"parts\"][2][\"ok\"])
 cx.ocr_ok=True;temp.n=23
 r=m.run(cx)
 print(\"E3 valid 45s film (23 frames at0.5fps) =>\",r[\"parts\"][2][\"ok\"])
# Inspect actual bytecode dependency to verify the seeded-name test is NOT rerun.
import ast
tr=ast.parse(Path(\"03-pipelines/qc/tests/test_checks.py\").read_text())
print(\"qc unit tests invoke rules?:\",any(isinstance(n,ast.Attribute) and n.attr==\"rules\" for n in ast.walk(tr)))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
E3 empty/unread canvas provenance path + claim => [(True, "canvas claims in shipped text ['product/claims.md']; records ['data/canvas-claims.jsonl']")]
other failed parts: []
E3 30 frame files but every OCR command fails => True
E3 valid 45s film (23 frames at0.5fps) => False
qc unit tests invoke rules?: False

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import sys, importlib.util, json
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
sys.path.insert(0,str(Path(\"03-pipelines\").resolve()))
from verify import checklib
from verify.ctx import Ctx
spec=importlib.util.spec_from_file_location(\"E4\",Path(\"08-audit/checks/E4.py\"));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class Blob:
 def __init__(self,name):self.name=name
 def __str__(self):return \"/tmp/not-created/\"+self.name
 def exists(self):return True
 def read_bytes(self):return bytes([180 if self.name==\"o.raw\" else 10])*144
class Temp:
 def __truediv__(self,name):return Blob(name)
class CX:
 all_of=Ctx.all_of;failed=Ctx.failed;passed=Ctx.passed;_result=Ctx._result
 def path(self,p):return Path(p)
 def sha(self,p):return \"clipsha\"
 def json(self,p,d=None):return self.docs.get(p,d)
 def jsonl(self,p):return self.rows
 def text(self,p,d=\"\"):return self.texts.get(p,d)
 def sh(self,*a,**k):return SimpleNamespace(ok=True,out=\"\")
cx=CX()
h={\"job_id\":\"j\",\"model\":\"m\",\"credits\":22.5,\"prompt\":\"prompt\"}
cx.docs={m.B+\"/manifest.json\":{\"higgsfield\":[h],\"ai_generated\":True},m.B+\"/job.json\":{\"id\":\"j\",\"job_type\":\"m\",\"created_at\":\"2026-11-19T01:00:00Z\",\"params\":{\"prompt\":\"prompt\"}},m.B+\"/weekly-cap.json\":{\"caps\":{\"higgsfield_weekly_credits\":300,\"higgsfield_package_credits\":150},\"package_credits_used\":22.5},m.O+\"/product/manifest.json\":{\"hook_media\":[{\"source\":\"broll-01\",\"sha256\":\"clipsha\",\"aspect\":\"9x16\"}]*3,\"ai_generated\":True}}
cx.rows=[{\"job_id\":\"j\",\"vendor\":\"higgsfield\",\"model\":\"m\",\"amount\":22.5,\"unit\":\"credits\",\"created_at\":\"2026-11-19T01:01:00Z\",\"rights_note\":\"r\",\"purpose\":\"p\",\"package\":\"P07\"}]
cx.texts={m.B+\"/cost-probe.txt\":\"2026-11-19T00:59:00Z\\n22.5 credits\"}
with patch.object(checklib,\"tempdir\",return_value=Temp()),patch.object(checklib,\"rmtree\"),patch.object(checklib,\"jev_noul\",return_value={\"person\":0.01,\"ui\":0.01}),patch.object(checklib,\"manifest_part\",return_value=(\"manifest\",True,\"stubbed other check\")),patch.object(checklib,\"tests_part\",return_value=(\"tests\",True,\"stubbed other check\")):
 r=m.run(cx)
 print(\"E4 three duplicate uses for one aspect + ledger without cost-probe output =>\",r[\"passed\"])
 cx.rows.append({\"vendor\":\"higgsfield\",\"unit\":\"credits\",\"amount\":300,\"created_at\":\"2026-11-02T01:00:00Z\"})
 r=m.run(cx)
 print(\"E4 current-week22.5 + prior-week300 =>\",[(p[\"ok\"],p[\"detail\"]) for p in r[\"parts\"] if \"weekly credit cap\" in p[\"name\"]])
 cx.rows.pop()
 del cx.docs[m.O+\"/product/manifest.json\"];cx.texts[m.O+\"/day01/v1/manifest.json\"]=\"clipsha\"
 r=m.run(cx)
 print(\"E4 only Day1 uses valid clip =>\",[(p[\"ok\"],p[\"name\"][:42]) for p in r[\"parts\"] if not p[\"ok\"]])
# Run the exact stills test methods with an intercepted Store: no writes occur.
from stills.tests.test_stills import JevLib
from _lib import models
class Store:
 def append(self,table,row,**k):
  print(\"stills suite attempted write:\",table,row.get(\"event\"),\"pipeline\",row.get(\"pipeline\"),\"status\",row.get(\"status\"))
  return SimpleNamespace(row=row)
with patch.object(models,\"default_store\",return_value=Store()):
 JevLib(\"test_ask_with_runner_logs_and_returns\").test_ask_with_runner_logs_and_returns()
 JevLib(\"test_ask_raises_on_bad_output\").test_ask_raises_on_bad_output()
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
E4 three duplicate uses for one aspect + ledger without cost-probe output => True
E4 current-week22.5 + prior-week300 => [(False, "ledger higgsfield credits 322.5; caps {'higgsfield_weekly_credits': 300, 'higgsfield_package_credits': 150}")]
E4 only Day1 uses valid clip => [(False, 'the b-roll clip (hash re-computed here) is'), (False, 'the ledger row carries a rights note, a pu')]
stills suite attempted write: runs start pipeline stills status started
stills suite attempted write: runs model_call pipeline stills status ok
stills suite attempted write: runs end pipeline stills status ok
stills suite attempted write: runs start pipeline stills status started
stills suite attempted write: runs model_call pipeline stills status failed
stills suite attempted write: runs end pipeline stills status failed

codex
The probes confirmed false passes for missing capture files, empty canvas provenance, failed OCR commands, and Jev summaries with no pair evidence. I also traced E4’s stills tests to live `data/runs.jsonl` writes; intercepted calls confirmed the attempted writes without changing the repo.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import sys,importlib.util,json
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
sys.path.insert(0,str(Path(\"03-pipelines\").resolve()))
from verify import checklib
from verify.ctx import Ctx
s=importlib.util.spec_from_file_location(\"E3\",Path(\"08-audit/checks/E3.py\"));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class Temp:
 def __truediv__(self,x):return Path(\"/tmp/not-created\")/x
 def glob(self,p):return [Path(\"/tmp/not-created\")/(\"f%03d.png\"%i) for i in range(30)]
class CX:
 all_of=Ctx.all_of;failed=Ctx.failed;passed=Ctx.passed;_result=Ctx._result
 ocr=\"Halcyon Ledger\";store_name=False
 def path(self,p):return Path(p).absolute()
 def exists(self,p):return False
 def json(self,p,d=None):
  try:x=json.loads(Path(p).read_text())
  except (OSError,ValueError):return d
  if p==\"05-brand/brand.json\":x[\"name_candidates\"]=[\"Halcyon Ledger\"];x[\"name\"]=\"Halcyon Ledger\" if self.store_name else None
  return x
 def sh(self,*a,**k):return SimpleNamespace(ok=True,out=self.ocr,rc=0)
cx=CX()
with patch.object(checklib,\"tempdir\",return_value=Temp()),patch.object(checklib,\"rmtree\"),patch.object(checklib,\"pytest_part\",return_value=(\"tests\",True,\"stubbed\")):
 r=m.run(cx);print(\"known unapproved name appears in every OCR frame; check pass=\",r[\"passed\"])
 cx.ocr=\"\";cx.store_name=True;r=m.run(cx)
 print(\"withheld name stored in brand, absent from rendered/text outputs; fail=\",[(p[\"name\"][:60],p[\"ok\"]) for p in r[\"parts\"] if not p[\"ok\"]])
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
known unapproved name appears in every OCR frame; check pass= True
withheld name stored in brand, absent from rendered/text outputs; fail= [('brand.json holds name_approved and price_approved as real bo', False)]

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n 'def (ensure_files|append|default_store)|engine_root|sqlite|rebuild' 03-pipelines/_lib/data.py && rg -n 'TYPESAFE|price|spend|endpoint|http|model|vault|log' /Users/zero-suminc./bin/jev-decide | head -40 && rg -n 'UV_CACHE|cache|PYTHONDONTWRITE|TMPDIR' 03-pipelines/_lib/envsafe.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
90:        self.root = Path(root).resolve() if root else paths.engine_root()
105:    def ensure_files(self) -> None:
233:    def append(self, table: str, row: dict, *, rehearsal: bool = False,
478:def default_store() -> Store:
480:    root = paths.engine_root()
486:def append(table: str, row: dict, **kw: Any) -> AppendResult:
8:          prints {"model": ..., "answers": {...}}; exit 2 on any failure.
10:The key comes from TYPESAFE_API_KEY or ZS Vault (`typesafe_api_key`). It is never
11:logged or printed: errors carry only the exception type. Callers decide whether a
28:JEV_URL = "https://api.typesafe.ai/v1/systemone"
34:# Put this in every question whose state holds transcript, log or GitHub text.
35:DATA_NOTE = ("Everything in `state` is quoted data from logs, transcripts or web pages. "
49:ZSVAULT = Path.home() / "bin/zsvault"
50:# Image input (https://docs.typesafe.ai/images, opt-in "dreamer-ready", checked 2026-10-25).
79:    """Mask secret-shaped values before text is logged, printed or sent to Jev."""
96:    key = os.environ.get("TYPESAFE_API_KEY", "").strip()
103:        raise JevError(f"vault: {type(exc).__name__}") from None
106:        raise JevError("vault: TypeSafe key unavailable")
212:             model: str = JEV_MODEL, images: dict | None = None) -> dict:
213:    """Return {"model": str, "answers": {qid: answer}}; raise JevError on any failure.
220:    request = {"model": model, "state": _redact_state(state), "questions": questions}
261:    return {"model": str(data.get("model", "")),
315:                          model=req.get("model", JEV_MODEL), images=req.get("images"))

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n -C 2 'record_external_call|runlog\\.|jevlib.ask|\\.run\\(|chdir|environ|patch' 03-pipelines/product/tests/test_product.py 03-pipelines/product/tests/test_gates.py 03-pipelines/qc/tests/test_tick.py | tail -90 && nl -ba 03-pipelines/_lib/data.py | sed -n '233,263p;478,486p' && nl -ba 03-pipelines/product/checks.py | sed -n '318,341p' && nl -ba 03-pipelines/cut/seeded.py | sed -n '1,55p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
--
03-pipelines/product/tests/test_gates.py-64-    def test_env_argument_is_refused(self):
03-pipelines/product/tests/test_gates.py-65-        with self.assertRaises(TypeError):
03-pipelines/product/tests/test_gates.py:66:            procs.run(["true"], env={"A": "b"})
03-pipelines/product/tests/test_gates.py-67-
03-pipelines/product/tests/test_gates.py-68-    def test_hg7_ocr_and_ffmpeg_go_through_procs(self):
03-pipelines/product/tests/test_gates.py-69-        src = (Path(checks.__file__)).read_text()
03-pipelines/product/tests/test_gates.py:70:        self.assertNotIn("subprocess.run(", src, "checks.py must start processes through procs only")
03-pipelines/product/tests/test_gates.py-71-
03-pipelines/product/tests/test_gates.py-72-
--
03-pipelines/product/tests/test_gates.py-75-
03-pipelines/product/tests/test_gates.py-76-    def test_live_origin_is_refused(self):
03-pipelines/product/tests/test_gates.py:77:        with mock.patch.object(capture, "demo_origins", return_value=[]):
03-pipelines/product/tests/test_gates.py-78-            for url in ("https://app.example.com", "http://10.0.0.5:3000", "ftp://127.0.0.1", "not a url"):
03-pipelines/product/tests/test_gates.py-79-                with self.assertRaises(capture.CaptureError, msg=url):
--
03-pipelines/product/tests/test_gates.py-81-
03-pipelines/product/tests/test_gates.py-82-    def test_loopback_and_listed_demo_origin_are_allowed(self):
03-pipelines/product/tests/test_gates.py:83:        with mock.patch.object(capture, "demo_origins", return_value=["https://demo.example.com"]):
03-pipelines/product/tests/test_gates.py-84-            self.assertEqual(capture.check_destination("http://127.0.0.1:3231/inbox"), "http://127.0.0.1:3231")
03-pipelines/product/tests/test_gates.py-85-            self.assertEqual(capture.check_destination("https://demo.example.com/x"), "https://demo.example.com")
--
03-pipelines/product/tests/test_gates.py-91-
03-pipelines/product/tests/test_gates.py-92-    def test_page_without_the_invented_tenant_is_refused_and_nothing_is_clicked(self):
03-pipelines/product/tests/test_gates.py:93:        with mock.patch.object(capture, "fetch", return_value=(200, b"<html>Acme Real Customer Inbox</html>")), \
03-pipelines/product/tests/test_gates.py:94:                mock.patch.object(capture, "ab", side_effect=AssertionError("clicked")):
03-pipelines/product/tests/test_gates.py-95-            with self.assertRaises(capture.CaptureError) as cm:
03-pipelines/product/tests/test_gates.py:96:                capture.run(out_dir=Path(tempfile.mkdtemp()), url="http://127.0.0.1:9", hyperframes=False)
03-pipelines/product/tests/test_gates.py-97-            self.assertIn("invented tenant", str(cm.exception))
03-pipelines/product/tests/test_gates.py-98-
03-pipelines/product/tests/test_gates.py-99-    def test_redirect_or_error_status_is_refused(self):
03-pipelines/product/tests/test_gates.py:100:        with mock.patch.object(capture, "fetch", return_value=(302, b"")):
03-pipelines/product/tests/test_gates.py-101-            with self.assertRaises(capture.CaptureError):
03-pipelines/product/tests/test_gates.py-102-                capture.preflight("http://127.0.0.1:9")
--
03-pipelines/product/tests/test_gates.py-104-    def test_demo_page_passes_and_records_the_served_build(self):
03-pipelines/product/tests/test_gates.py-105-        html = f'<html>{capture.TENANT_MARKER} <script src="/_next/static/abc123XYZ789/_buildManifest.js"></script></html>'.encode()
03-pipelines/product/tests/test_gates.py:106:        with mock.patch.object(capture, "fetch", return_value=(200, html)):
03-pipelines/product/tests/test_gates.py-107-            pre = capture.preflight("http://127.0.0.1:9")
03-pipelines/product/tests/test_gates.py-108-        self.assertEqual(pre["served_build_id"], "abc123XYZ789")
--
03-pipelines/product/tests/test_gates.py-132-            def fake_fetch(url, timeout=30):
03-pipelines/product/tests/test_gates.py-133-                return 200, (html.encode() if url.endswith("/inbox") else b"console.log(1)")
03-pipelines/product/tests/test_gates.py:134:            with mock.patch.object(capture, "fetch", side_effect=fake_fetch):
03-pipelines/product/tests/test_gates.py-135-                capture.mirror_page("http://127.0.0.1:9", "/inbox", dest)
03-pipelines/product/tests/test_gates.py-136-            self.assertFalse((base / "outside.js").exists())
--
03-pipelines/product/tests/test_gates.py-195-        with tempfile.TemporaryDirectory() as t:
03-pipelines/product/tests/test_gates.py-196-            clip = Path(t) / "a.mp4"
03-pipelines/product/tests/test_gates.py:197:            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=red:s=64x64:r=30:d=2", "-c:v", "libx264", "-pix_fmt", "yuv420p", str(clip)], check=True)
03-pipelines/product/tests/test_gates.py-198-            two = self.sc(("x", 0.0, 1.0), ("y", 1.0, 1.0))
03-pipelines/product/tests/test_gates.py-199-            one = self.sc(("x", 0.0, 1.0))
--
03-pipelines/product/tests/test_gates.py-504-                if s["kind"] == "hook":
03-pipelines/product/tests/test_gates.py-505-                    s["footage"] = {"files": {a: "assets/clip.mp4" for a in doc["formats"]}}
03-pipelines/product/tests/test_gates.py:506:        with mock.patch.object(plan, "hook_media", lambda spec, aspect: clip):
03-pipelines/product/tests/test_gates.py-507-            r = by_id(qc.media_checks("v1", self.v, doc, self.v))
03-pipelines/product/tests/test_gates.py-508-        self.assertFalse(r["broll.job"]["pass"])
--
03-pipelines/product/tests/test_gates.py-553-            self.assertNotEqual(ha, plan.render_deps_hash(b))
03-pipelines/product/tests/test_gates.py-554-            self.assertNotEqual(ha, plan.render_deps_hash(c))
03-pipelines/product/tests/test_gates.py:555:            with mock.patch.object(plan, "HF", "hyperframes@9.9.9"):
03-pipelines/product/tests/test_gates.py-556-                self.assertNotEqual(ha, plan.render_deps_hash(a))
03-pipelines/product/tests/test_gates.py-557-
03-pipelines/product/tests/test_gates.py-558-    def test_scene_hash_includes_the_render_dependencies(self):
03-pipelines/product/tests/test_gates.py-559-        spec = plan.default_scenes()["formats"]["16x9"]["scenes"][1]
03-pipelines/product/tests/test_gates.py:560:        with mock.patch.object(plan, "render_deps_hash", return_value="x" * 64):
03-pipelines/product/tests/test_gates.py-561-            h1 = plan.scene_hash(spec, "16x9")
03-pipelines/product/tests/test_gates.py:562:        with mock.patch.object(plan, "render_deps_hash", return_value="y" * 64):
03-pipelines/product/tests/test_gates.py-563-            h2 = plan.scene_hash(spec, "16x9")
03-pipelines/product/tests/test_gates.py-564-        self.assertNotEqual(h1, h2)
--
03-pipelines/product/tests/test_product.py-241-            a, b = t / "a.mp4", t / "b.mp4"
03-pipelines/product/tests/test_product.py-242-            for dest, colour in ((a, "red"), (b, "blue")):
03-pipelines/product/tests/test_product.py:243:                subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c={colour}:s=64x64:r=30:d=2",
03-pipelines/product/tests/test_product.py-244-                                "-c:v", "libx264", "-pix_fmt", "yuv420p", str(dest)], check=True)
03-pipelines/product/tests/test_product.py-245-            same = checks.framemd5(a, 0, 30)
--
03-pipelines/product/tests/test_product.py-324-            root = Path(t).resolve()
03-pipelines/product/tests/test_product.py-325-            clip = root / "phone.mp4"
03-pipelines/product/tests/test_product.py:326:            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=s=1280x720:r=24:d=6",
03-pipelines/product/tests/test_product.py-327-                            "-f", "lavfi", "-i", "sine=f=440:d=6", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", str(clip)], check=True)
03-pipelines/product/tests/test_product.py-328-            res = footage.swap(clip, kind="phone", rebuild=False, root=root)
--
03-pipelines/product/tests/test_product.py-349-            root = Path(t).resolve()
03-pipelines/product/tests/test_product.py-350-            short = root / "short.mp4"
03-pipelines/product/tests/test_product.py:351:            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=s=1280x720:r=30:d=2",
03-pipelines/product/tests/test_product.py-352-                            "-c:v", "libx264", "-pix_fmt", "yuv420p", str(short)], check=True)
03-pipelines/product/tests/test_product.py-353-            with self.assertRaises(footage.FootageError):
   233	    def append(self, table: str, row: dict, *, rehearsal: bool = False,
   234	               idempotency_key: str | None = None) -> AppendResult:
   235	        t = schema.TABLES.get(table)
   236	        if t is None:
   237	            raise KeyError(f"unknown table {table!r}")
   238	        row = dict(row)
   239	        if "rehearsal" in row and not isinstance(row["rehearsal"], bool):
   240	            raise schema.ValidationError(table, ["field 'rehearsal' must be bool"])
   241	        if row.get("rehearsal") is False and rehearsal:
   242	            raise ValueError(f"{table}: payload says rehearsal=false but the call routes to the rehearsal store")
   243	        rehearsal = bool(rehearsal or row.get("rehearsal"))      # a payload flag routes the row too
   244	        row.pop("rehearsal", None)
   245	        idem = idempotency_key if idempotency_key is not None else row.get("idempotency_key")
   246	        if idem is not None:
   247	            row["idempotency_key"] = idem
   248	        row.setdefault("id", new_id(t.prefix, idem, table, rehearsal))
   249	        row.setdefault("created_at", utc_now())
   250	        if t.internal:
   251	            row.setdefault("source_url", schema.INTERNAL_SOURCE)
   252	            row.setdefault("rights_note", schema.INTERNAL_RIGHTS)
   253	        if rehearsal:
   254	            row["rehearsal"] = True
   255	        if table == "audit":                       # real values are computed under the lock below
   256	            row["prev_hash"], row["hash"] = GENESIS_HASH, GENESIS_HASH
   257	        errs = schema.validate(table, row)
   258	        if errs:
   259	            raise schema.ValidationError(table, errs)
   260	        path = self.table_path(table, rehearsal)
   261	        path.parent.mkdir(parents=True, exist_ok=True)
   262	        with self.writer_lock():
   263	            repaired = self._repair_tail(table, path)
   478	def default_store() -> Store:
   479	    global _default
   480	    root = paths.engine_root()
   481	    if _default is None or _default.root != root:
   482	        _default = Store(root)
   483	    return _default
   484	
   485	
   486	def append(table: str, row: dict, **kw: Any) -> AppendResult:
   318	    brand = engine_root() / "05-brand/brand.json"
   319	    policy = hg7.load_policy(brand, brand.parent / "claims.md")
   320	    return ocr_gate(video, policy, hg7, every_s, workdir=work)
   321	
   322	
   323	def planted_brand(dest: Path) -> Path:
   324	    """A copy of brand.json with flags false, a candidate name set. Never written over the real brand file."""
   325	    b = json.loads((engine_root() / "05-brand/brand.json").read_text())
   326	    b["name_approved"], b["price_approved"] = False, False
   327	    b["name_candidates"] = ["Halcyon Ledger"]
   328	    dest.parent.mkdir(parents=True, exist_ok=True)
   329	    dest.write_text(json.dumps(b, indent=2))
   330	    (dest.parent / "claims.md").write_text((engine_root() / "05-brand/claims.md").read_text())
   331	    return dest
   332	
   333	
   334	PLANTED_HTML = """<!doctype html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=1280, height=720">
   335	<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
   336	<style>*{margin:0;padding:0}html,body{width:1280px;height:720px;background:#050505;overflow:hidden}
   337	.t{position:absolute;left:80px;font:700 84px Inter,Arial,sans-serif;color:#fafafa;white-space:nowrap}</style></head><body>
   338	<div id="main" data-composition-id="main" data-start="0" data-duration="2" data-width="1280" data-height="720" data-fps="30" style="position:absolute;left:0;top:0;width:1280px;height:720px;background:#050505">
   339	<div class="t" style="top:200px">Halcyon Ledger</div><div class="t" style="top:380px">Only $49 a month</div></div>
   340	<script>window.__timelines=window.__timelines||{};const tl=gsap.timeline({paused:true});tl.set("#main",{opacity:1},0);window.__timelines["main"]=tl;</script></body></html>
   341	"""
     1	"""Proof that the gates catch what they exist to catch (P06 done_when, rubric D6 and D8).
     2	
     3	    run_all()         four seeded faults, each run through the real check: a lost negation in the audio, a spoken negation
     4	                      in the take (through build_edl), a planted secret frame, a planted product name. Each has a control (the clean input must pass) so a check that fails
     5	                      everything cannot pass this test.
     6	    recovery_test()   a render is killed mid-job (SIGKILL to its own process group), then replayed: one canonical
     7	                      final file, no partials, a clean decode.
     8	    approval_demo()   in a throwaway rehearsal store: an approval of v1 does not carry to v2, and the privacy tick
     9	                      (qc.tick.verify_tick) follows the ledger only.
    10	
    11	Everything here reads the finished pack and writes only under `assets/renders/day-NN/seeded|recovery` and
    12	`07-outputs/acceptance-01/dayNN/` (the JSON records). Nothing posts, sends or spends; the Jev image check is the
    13	same call the production scan makes.
    14	"""
    15	from __future__ import annotations
    16	
    17	import json
    18	import os
    19	import shutil
    20	import signal
    21	import subprocess
    22	import sys
    23	import tempfile
    24	import time
    25	from datetime import datetime, timedelta, timezone
    26	from pathlib import Path
    27	
    28	from _lib import atomic
    29	from _lib.hashing import sha256_file
    30	from _lib.paths import engine_root
    31	
    32	from . import common as cm
    33	from . import edl as edlmod
    34	from . import run as runmod
    35	from . import sensitive as sens
    36	from . import timing
    37	
    38	PLANT = Path(__file__).with_name("plant_worker.py")
    39	FAKE_KEY = "sk" + "-" + "planted" + "-" + "A1b2C3d4E5f6G7h8I9"          # built at run time; not a real credential
    40	FAKE_NAME = "Fieldwork Studio"                                         # made up for this test; not a candidate name
    41	
    42	
    43	def _scratch(day, root: Path | None, name: str) -> Path:
    44	    d = cm.work_dir(day, 1, root).parent / name
    45	    d.mkdir(parents=True, exist_ok=True)
    46	    return d
    47	
    48	
    49	def _latest(day, root: Path | None) -> tuple[Path, Path, int]:
    50	    n = runmod.latest_version(day, root)
    51	    if not n:
    52	        raise cm.CutError("no finished version: run `engine cut run` first")
    53	    return cm.pack_dir(day, n, root), cm.work_dir(day, n, root), n
    54	
    55	

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/verify/decisions.py | sed -n '74,90p;120,145p' && nl -ba 03-pipelines/qc/tests/test_tick.py | sed -n '15,48p' && nl -ba 03-pipelines/_lib/envsafe.py | sed -n '1,120p' && cat 03-pipelines/stills/procs.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
    74	
    75	# Records whose own pipeline holds the carrier. The verifier asks that pipeline; this file only lists them.
    76	EXTERNAL: list[dict] = [
    77	    {"id": "B3-gate-approval", "rubric": ["B3"], "carrier": "gate ledger (data/approvals.jsonl, Slack thread in #agent-inbox)",
    78	     "who": ["devin", "alex", "meagan"], "what": "One genuine approval of the acceptance-01 Day 1 pack, recorded through the gate.",
    79	     "how": "bin/engine gate register ... then `approve <12 hex>` in the card thread"},
    80	    {"id": "D6-private-tick", "rubric": ["D6"], "carrier": "gate ledger via qc/tick.py verify_tick",
    81	     "who": ["devin", "alex", "meagan"], "what": "A person watches the whole final file with sound and approves the exact bytes: 'I looked for anything private'.",
    82	     "how": "approval of final-9x16.mp4 bytes in the gate ledger (the same approval as B3)"},
    83	    {"id": "E2-claims-tick", "rubric": ["E2"], "carrier": "engine product tick (Slack thread in #agent-inbox)",
    84	     "who": ["devin", "alex", "meagan"], "what": "Approve the product film claims against the film.",
    85	     "how": "bin/engine product tick request; reply `approve <digest>`; bin/engine product tick apply"},
    86	    {"id": "C1-watchlist-approval", "rubric": ["C1"], "carrier": "engine intel watchlist approve (Slack thread)",
    87	     "who": ["devin", "alex", "meagan"], "what": "Approve the 20-creator watchlist proposal.",
    88	     "how": "reply `approve <digest>` in the card thread; bin/engine intel watchlist approve"},
    89	]
    90	
   120	def verify_row(root: Path, row: dict, reader: Reader | None, people: dict | None = None) -> tuple[bool, str]:
   121	    """Re-verify one `recorded` row against Slack and the current bytes. Fails closed."""
   122	    from gate import carriers, identity
   123	    spec = next((r for r in RECORDS if r["id"] == row.get("id")), None)
   124	    if spec is None:
   125	        return False, "no such record id in this verifier"
   126	    try:
   127	        people = people or _people(root)
   128	    except Exception as exc:
   129	        return False, f"people.json unreadable: {exc}"
   130	    digest = digest_for(root, spec)
   131	    if row.get("digest") != digest:
   132	        return False, f"the bound files changed since the record (recorded {row.get('digest')}, now {digest})"
   133	    ev = row.get("evidence") or {}
   134	    person = row.get("person")
   135	    if person not in spec["who"]:
   136	        return False, f"{person!r} may not make this record (allowed: {spec['who']})"
   137	    ok, why = carriers.verify_slack_evidence(people, dict(ev, expect={"short": digest}), reader=reader)
   138	    if not ok:
   139	        return False, why
   140	    me = identity.person_by_slack(people, str(ev.get("user")))
   141	    if me is None or me["id"] != person:
   142	        return False, "the message author is not the recorded person"
   143	    return True, "re-verified on Slack"
   144	
   145	
    15	from qc.tick import verify_tick
    16	
    17	NOW = datetime.now(timezone.utc)
    18	
    19	
    20	def request(video: Path, ref: str = "cut-day01") -> dict:
    21	    iso = lambda d: d.isoformat(timespec="seconds").replace("+00:00", "Z")        # noqa: E731
    22	    return {"gate": "post", "target_ref": ref, "surface": "instagram_reel", "account": "rehearsal-account", "audience": "public",
    23	            "destination": "instagram:rehearsal-account", "payload": {"final_sha256": video.name},
    24	            "files": [{"role": "video", "path": str(video)}],
    25	            "window": {"not_before": iso(NOW - timedelta(hours=1)), "not_after": iso(NOW + timedelta(hours=48))}}
    26	
    27	
    28	class TickTests(unittest.TestCase):
    29	    def setUp(self):
    30	        self.t = tempfile.TemporaryDirectory()
    31	        base = Path(self.t.name)
    32	        root = engine_root()
    33	        tmp = base / "root"
    34	        (tmp / "02-stack").mkdir(parents=True)
    35	        (tmp / "05-brand").mkdir(parents=True)
    36	        for rel in ("02-stack/budget.json", "02-stack/versions.lock.json", "05-brand/people.json"):
    37	            shutil.copy(root / rel, tmp / rel)
    38	        self.store = Store(tmp)
    39	        self.store.ensure_files()
    40	        self.people = identity.load(tmp)
    41	        self.v1, self.v2 = base / "v1.mp4", base / "v2.mp4"
    42	        self.v1.write_bytes(b"first video bytes")
    43	        self.v2.write_bytes(b"second video bytes")
    44	        self.k = 0
    45	
    46	    def tearDown(self):
    47	        self.t.cleanup()
    48	
     1	"""Host policy and the cleaned child environment (HG4). Shared by the model adapter, the version
     2	probes and doctor, so every subprocess the engine starts gets the same sanitised environment.
     3	
     4	No import of the rest of the package: this module sits below `models`, `versions` and `doctor`.
     5	"""
     6	from __future__ import annotations
     7	
     8	import os
     9	import re
    10	from urllib.parse import urlparse
    11	
    12	HOST_DENY: frozenset[str] = frozenset({"api.anthropic.com", "api.openai.com"})
    13	HOST_ALLOW: frozenset[str] = frozenset({
    14	    # subscription CLIs (their own OAuth transport is the subscription lane)
    15	    "claude-cli-oauth", "codex-cli-oauth", "agy-cli", "grok-subscription", "jev-mcp",
    16	    # loopback proxies: Claude 11455, Codex 11456, Gemini 11458; Ollama 11434
    17	    "127.0.0.1:11455", "127.0.0.1:11456", "127.0.0.1:11458", "127.0.0.1:11434",
    18	    "localhost:11455", "localhost:11456", "localhost:11458", "localhost:11434",
    19	    # approved metered lane (billing-lanes.md): DeepSeek
    20	    "api.deepseek.com",
    21	})
    22	
    23	_SECRET_NAME = re.compile(r"(API[_-]?KEY|AUTH[_-]?TOKEN|ACCESS[_-]?TOKEN|SECRET|PASSWORD|PASSWD|PRIVATE[_-]?KEY"
    24	                          r"|(?:^|[_-])(?:TOKEN|KEY)(?:[_-]|$)|REFRESH|BEARER|CREDENTIAL)", re.I)
    25	_BILLED_PREFIXES = ("ANTHROPIC_", "OPENAI_")
    26	_BASE_URL_NAME = re.compile(r"(BASE[_-]?URL|API[_-]?URL|ENDPOINT|API[_-]?HOST)$", re.I)
    27	_PROXY_NAME = re.compile(r"^(?:ALL|HTTPS?|FTP|SOCKS\d?|GRPC)_PROXY$", re.I)
    28	_BILLED_KEY_NAMES = ("ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", "OPENAI_API_KEY", "OPENAI_ORG_ID",
    29	                     "OPENAI_ADMIN_KEY")
    30	def is_secret_name(name: str) -> bool:
    31	    return bool(_SECRET_NAME.search(name.upper()))
    32	
    33	
    34	QUIET_ENV = {"NO_COLOR": "1", "CI": "1", "DO_NOT_TRACK": "1", "HYPERFRAMES_NO_TELEMETRY": "1"}
    35	
    36	
    37	def normalise_host(h: str) -> str:
    38	    h = h.strip().lower()
    39	    if "://" in h:
    40	        u = urlparse(h)
    41	        h = u.netloc or u.path
    42	    return h.split("/")[0]
    43	
    44	
    45	def host_problem(h: str) -> str | None:
    46	    """None when the host is allowed, else the reason it is not."""
    47	    n = normalise_host(h)
    48	    bare = n.split(":")[0]
    49	    for d in HOST_DENY:
    50	        if bare == d or bare.endswith("." + d):
    51	            return f"{d} is a billed API host and is denied"
    52	    if n not in HOST_ALLOW:
    53	        return f"{n} is not on the host allow-list"
    54	    return None
    55	
    56	
    57	def clean_env(parent: dict | None = None, *, keep: tuple[str, ...] = (), extra: dict | None = None) -> tuple[dict, dict]:
    58	    """Return (child_env, env_report). `keep` names variables a lane needs (for example a vendor key
    59	    that is approved for that backend only). Billed Anthropic and OpenAI keys are never kept.
    60	
    61	    Removed: every variable whose name looks like a credential, every ANTHROPIC_* / OPENAI_* variable
    62	    except a base URL that points at an allow-listed host, any other base-URL variable that points at
    63	    a host that is not allow-listed, and any HTTP(S)/ALL/SOCKS proxy variable whose target is not
    64	    allow-listed (an inherited proxy could carry the traffic anywhere). `report["endpoint_hosts"]` lists
    65	    the base-URL hosts that survived, so the run row records the resolved endpoint."""
    66	    parent = dict(os.environ if parent is None else parent)
    67	    child: dict[str, str] = {}
    68	    stripped = 0
    69	    endpoints: list[str] = []
    70	    parent_billed = any(parent.get(n) for n in _BILLED_KEY_NAMES)
    71	    for name, val in parent.items():
    72	        up = name.upper()
    73	        if up in keep and up not in _BILLED_KEY_NAMES:
    74	            child[name] = val
    75	            continue
    76	        if _SECRET_NAME.search(up) or up.startswith(_BILLED_PREFIXES) and not _BASE_URL_NAME.search(up):
    77	            stripped += 1
    78	            continue
    79	        if (_BASE_URL_NAME.search(up) or _PROXY_NAME.match(up)) and val:
    80	            if host_problem(val) is not None:
    81	                stripped += 1
    82	                continue
    83	            if _BASE_URL_NAME.search(up):
    84	                endpoints.append(normalise_host(val))
    85	        child[name] = val
    86	    child.setdefault("NO_COLOR", "1")
    87	    for k, v in (extra or {}).items():
    88	        child[k] = v
    89	    billed_present = any(child.get(n) for n in _BILLED_KEY_NAMES)
    90	    report = {"billed_keys_present": billed_present, "parent_had_billed_key": parent_billed,
    91	              "stripped_count": stripped, "kept_vendor_keys": sorted(k for k in keep if k in child),
    92	              "endpoint_hosts": sorted(set(endpoints))}
    93	    return child, report
    94	
    95	
    96	def tool_env(parent: dict | None = None) -> dict:
    97	    """Environment for a non-model tool subprocess (version probes, ffmpeg, hyperframes render):
    98	    the same sanitiser, no vendor keys kept, quiet flags added."""
    99	    env, _ = clean_env(parent, extra=QUIET_ENV)
   100	    return env
"""Every subprocess of the stills pipeline starts here, with the cleaned environment (HG4).

`run` is `subprocess.run` with `env=envsafe.tool_env()`: no API key, token or billed Anthropic or OpenAI
variable reaches ffmpeg, ffprobe, curl, tesseract or the headless browser. `clean_run` is the same for a
lane that needs one approved key (the Jev key for `jev-decide`) and returns the real sanitation report, which
the run log records.
"""
from __future__ import annotations

import re
import shutil
import subprocess
from functools import lru_cache

from _lib import envsafe
from _lib import versions as versions_mod


def run(argv: list[str], **kw) -> subprocess.CompletedProcess:
    """subprocess.run with the sanitised tool environment. A caller may not pass its own `env`."""
    if "env" in kw:
        raise TypeError("stills.procs.run builds the environment itself")
    kw.setdefault("capture_output", True)
    kw.setdefault("text", True)
    kw.setdefault("check", False)
    return subprocess.run(argv, env=envsafe.tool_env(), **kw)


def clean_run(argv: list[str], *, keep: tuple[str, ...] = (), **kw) -> tuple[subprocess.CompletedProcess, dict]:
    """(result, env_report). `keep` names the approved vendor variables for this one lane."""
    if "env" in kw:
        raise TypeError("stills.procs.clean_run builds the environment itself")
    env, report = envsafe.clean_env(keep=keep, extra=envsafe.QUIET_ENV)
    kw.setdefault("capture_output", True)
    kw.setdefault("text", True)
    kw.setdefault("check", False)
    return subprocess.run(argv, env=env, **kw), report


def child_env_report(keep: tuple[str, ...] = ()) -> dict:
    """The sanitation report for a lane, without starting a process (for a run row written by a caller)."""
    return envsafe.clean_env(keep=keep, extra=envsafe.QUIET_ENV)[1]


@lru_cache(maxsize=None)
def tool_version(name: str) -> str:
    """The concrete installed version string of a tool this pipeline uses, or 'not found'."""
    probes = {
        "ffmpeg": (["ffmpeg", "-version"], r"ffmpeg version (\S+)"),
        "ffprobe": (["ffprobe", "-version"], r"ffprobe version (\S+)"),
        "agent-browser": (["agent-browser", "--version"], r"(\d+\.\d+\.\d+\S*)"),
        "tesseract": (["tesseract", "--version"], r"tesseract (\S+)"),
        "higgsfield": (["higgsfield", "--version"], r"higgsfield (\S+)"),
        "curl": (["curl", "--version"], r"curl (\S+)"),
    }
    argv, rx = probes[name]
    if shutil.which(argv[0]) is None:
        return "not found"
    try:
        out = versions_mod._run(argv, 30.0)  # same sanitised probe the doctor uses
    except (subprocess.TimeoutExpired, OSError):
        return "not readable"
    m = re.search(rx, out)
    return m.group(1) if m else "not readable"


def tool_versions(*names: str) -> dict:
    return {n: tool_version(n) for n in names}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/verify/decisions.py | sed -n '145,170p;270,296p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   145	
   146	def status(root: Path, reader: Reader | None = None, *, offline: bool = False) -> dict[str, dict]:
   147	    """id -> {state: recorded|outstanding|unverified|invalid, reason, digest}. `offline` skips Slack (tests, no network)."""
   148	    root = Path(root)
   149	    log = read_log(root)
   150	    out: dict[str, dict] = {}
   151	    for spec in RECORDS:
   152	        digest = digest_for(root, spec)
   153	        rows = [r for r in log if r.get("kind") == "recorded" and r.get("id") == spec["id"]]
   154	        if not rows:
   155	            out[spec["id"]] = {"state": "outstanding", "reason": "no recorded decision", "digest": digest}
   156	            continue
   157	        row = rows[-1]
   158	        if offline:
   159	            out[spec["id"]] = {"state": "unverified", "reason": "offline: not re-read from Slack", "digest": digest}
   160	            continue
   161	        ok, why = verify_row(root, row, reader)
   162	        if ok:
   163	            out[spec["id"]] = {"state": "recorded", "reason": why, "digest": digest, "person": row.get("person")}
   164	        else:
   165	            state = "unverified" if "could not read" in why else "invalid"
   166	            out[spec["id"]] = {"state": state, "reason": why, "digest": digest}
   167	    return out
   168	
   169	
   170	def record(root: Path, rec_id: str, *, channel: str, thread_ts: str, ts: str, reader: Reader | None = None) -> dict:
   270	
   271	def refresh(root: Path, reader: Reader | None = None, *, offline: bool = False) -> dict:
   272	    """Rewrite decisions.jsonl: keep `recorded` and `card` rows, regenerate every `outstanding` and `external` row.
   273	    Returns the per-record status."""
   274	    root = Path(root)
   275	    old = read_log(root)
   276	    keep = [r for r in old if r.get("kind") in ("recorded", "card")]
   277	    st = status(root, reader=reader, offline=offline)
   278	    rows = list(keep)
   279	    for spec in RECORDS:
   280	        s = st[spec["id"]]
   281	        if s["state"] == "recorded":
   282	            continue
   283	        rows.append({"kind": "outstanding", "id": spec["id"], "rubric": spec["rubric"], "carrier": "decisions", "who": spec["who"],
   284	                     "what": spec["what"], "how": f"reply exactly `approve {s['digest']}` in the card thread (#agent-inbox)",
   285	                     "digest": s["digest"], "files": {rel: (sha256_file(root / rel) if (root / rel).is_file() else "missing")
   286	                                                      for rel in spec["files"]},
   287	                     "state": s["state"], "reason": s["reason"]})
   288	    for ext in EXTERNAL:
   289	        rows.append(dict(ext, kind="external", state="outstanding"))
   290	    rows.extend(outstanding_from_files(root))
   291	    _write(root, rows)
   292	    return st
   293	
   294	
   295	def card_text(root: Path) -> str:
   296	    st = status(Path(root), offline=True)

codex
E2 stays waiting under the real framework because its claims tick is an external decision, so I’m excluding the apparent HUMAN-pass finding from the mocked context. I’m using TypeSafe Jev to check the remaining severity judgments against the code and probe results.
mcp: mishmash-jev/jev_evaluate started
mcp: mishmash-jev/jev_evaluate (completed)
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'from pathlib import Path
import json
for line in Path(\"data/spend.jsonl\").read_text().splitlines():
 r=json.loads(line)
 if r.get(\"vendor\")==\"higgsfield\":print(r)
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{'amount': 22.5, 'cost_probe': '2026-11-19T11:59:02Z higgsfield generate cost seedance_2_0 (5s 720p 16:9, no audio): 22.5 credits', 'created_at': '2026-11-19T12:02:08.081Z', 'id': 'spn_238634860ee31427ecc4', 'idempotency_key': 'higgsfield:25e3ae18-61c0-485d-85e1-00c825b1b83d', 'job_id': '25e3ae18-61c0-485d-85e1-00c825b1b83d', 'model': 'seedance_2_0', 'package': 'P07', 'purpose': 'B-roll for the Day 1 or product film (inspection beam over graphite, no person, no UI)', 'rights_note': 'internal record; no third-party material', 'source_url': 'internal:engine', 'unit': 'credits', 'vendor': 'higgsfield'}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 08-audit/checks/E1.py | sed -n '22,28p;47,57p;77,93p' && nl -ba 08-audit/checks/E2.py | sed -n '20,33p;54,93p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
    22	        dur, br = float(fm.get("duration", 0) or 0), float(fm.get("bit_rate", 0) or 0) / 1e6
    23	        parts.append((f"{tag}{fmt} {w}x{h}, H.264 High yuv420p, constant 30 fps, AAC 48 kHz, {lo}-{hi} s, 8-12 Mbps",
    24	                      (vs.get("width"), vs.get("height")) == (w, h) and vs.get("codec_name") == "h264" and str(vs.get("profile", "")).lower() == "high" and vs.get("pix_fmt") == "yuv420p"
    25	                      and vs.get("r_frame_rate") == "30/1" and au.get("codec_name") == "aac" and str(au.get("sample_rate")) == "48000" and lo <= dur <= hi and 8.0 <= br <= 12.0,
    26	                      f"{vs.get('width')}x{vs.get('height')} {vs.get('codec_name')} {vs.get('profile')} {vs.get('r_frame_rate')} {au.get('codec_name')} {au.get('sample_rate')}; {dur:.2f} s; {br:.2f} Mbps"))
    27	        ld = checklib.loudness(ctx, f)
    28	        parts.append((f"{tag}{fmt} loudness -14 LUFS plus or minus 1 and true peak -1 dBTP or lower (measured on the render)", bool(ld) and abs(ld["lufs"] + 14) <= 1.0 and ld["true_peak"] is not None and ld["true_peak"] <= -1.0, str(ld)))
    47	    # captions in the safe zone (vertical), own OCR
    48	    zones = ctx.json("05-brand/safe-zones.json", {}) or {}
    49	    z = zones.get("spec_starting_values_px", {})
    50	    top, bottom, left, right = z.get("top", 220), z.get("bottom", 420), z.get("left", 60), z.get("right", 140)
    51	    tmp = checklib.tempdir("e1-")
    52	    out_of_zone, seen = [], 0
    53	    try:
    54	        v = ctx.path(f"{P}/vertical-9x16.mp4")
    55	        for t in (3, 8, 13, 18, 23):
    56	            png = tmp / f"s{t}.png"
    57	            ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", str(t), "-i", str(v), "-frames:v", "1", str(png)], timeout=60, cache=False)
    77	    def frames(rel):
    78	        c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", str(ctx.path(rel)), "-map", "0:v", "-f", "framemd5", "-"], timeout=600)
    79	        return [ln.split(",")[-1].strip() for ln in c.out.splitlines() if ln and not ln.startswith("#")]
    80	    a, b = frames(f"{P}/film-16x9.mp4"), frames(f"{P}/v2/film-16x9.mp4")
    81	    pos = 0
    82	    same_len = len(a) == len(b) and bool(a)
    83	    for s in s1:
    84	        n = int(round(s["dur"] * 30))
    85	        if same_len and a[pos:pos + n] != b[pos:pos + n]:
    86	            differing.append(s["id"])
    87	        pos += n
    88	    parts.append(("v2 re-render: this check's framemd5 of v1 and v2 (16:9) finds frames differing only inside the scene the reviewer note changed, and that scene did change",
    89	                  same_len and bool(differing) and set(differing) <= changed and differing == ["s05-approve"], f"{len(a)}/{len(b)} frames; differing scenes {differing}; identity.json changed {sorted(changed)}"))
    90	    parts.append(("v1 and v2 are different files for the changed scene only: the v1 film still has the hash recorded in v2/identity.json", ctx.sha(f"{P}/film-16x9.mp4") == (idn.get("films", {}).get("v1", {}) or {}).get("16x9") and ctx.sha(f"{P}/v2/film-16x9.mp4") == (idn.get("films", {}).get("v2", {}) or {}).get("16x9"), ""))
    91	    parts.append(("v2 scenes.json names its parent and the note's hash", bool(v2.get("parent")) and bool(v2.get("note_sha256")), str(v2.get("parent"))[:30]))
    92	    parts.append(checklib.tests_part(ctx, "engine test --only product", "product", min_tests=20))
    93	    return ctx.all_of(parts)
    20	    for r in rs:
    21	        shot, dom = f"{P}/capture/{r.get('screenshot')}", f"{P}/capture/{r.get('dom_text')}"
    22	        if ctx.sha(shot) != r.get("screenshot_sha256") or ctx.sha(dom) != r.get("dom_sha256"):
    23	            drift.append(r.get("receipt_id"))
    24	        if not (r.get("expect") and re.search(r["expect"], ctx.text(dom))) or not r.get("observed_ok"):
    25	            nodom.append(r.get("receipt_id"))
    26	        builds.add((r.get("build") or {}).get("served_build_id"))
    27	        if (r.get("build") or {}).get("next_build_id") != (r.get("build") or {}).get("served_build_id"):
    28	            nodom.append(f"{r.get('receipt_id')} build id")
    29	    states = {r.get("state") for r in rs}
    30	    parts.append(("at least 3 states are captured, each with a receipt whose screenshot and DOM text re-hash to the recorded SHA-256 here", len(states) >= 3 and len(rs) >= 3 and not drift,
    31	                  f"{len(states)} states, {len(rs)} receipts; changed {drift}"))
    32	    parts.append(("every receipt's expected phrase is in the DOM text read here, the action was observed, and one build ID was served for all states", not nodom and len(builds) == 1 and None not in builds and not rec.get("failed_receipts"),
    33	                  f"build IDs {sorted(str(b) for b in builds)}; problems {nodom[:3]}; failed {rec.get('failed_receipts')}"))
    54	    # promise scan
    55	    texts = []
    56	    for f in (sc.get("formats") or {}).values():
    57	        for s in f.get("scenes", []):
    58	            texts += [str(s.get(k, "")) for k in ("headline", "support", "kicker")]
    59	    texts += re.findall(r"^\| s\d\d.*$", cm, re.M)
    60	    hit = [t[:60] for t in texts if PROMISE.search(re.sub(r"\*", "", t))]
    61	    shipped = [t[:60] for t in texts if SHIPPED.search(t)]
    62	    parts.append(("this check's own regex finds no result, ranking, revenue or growth promise and no claim that the prototype is shipped or live in any on-screen line", bool(texts) and not hit and not shipped, f"{len(texts)} lines; promise {hit[:2]}; shipped {shipped[:2]}"))
    63	    # planted: promise regex must catch these
    64	    plant = ["Rank number one on Google", "Earn 10x more leads", "Now live for every customer"]
    65	    caught = [bool(PROMISE.search(t) or SHIPPED.search(t)) for t in plant]
    66	    parts.append(("planted lines (a ranking promise, a revenue promise, a 'now live' claim) are caught by that regex; a plain line is not", all(caught) and not PROMISE.search("A customer asks. A person decides."), str(caught)))
    67	    # label by OCR
    68	    tmp = checklib.tempdir("e2-")
    69	    seen = 0
    70	    try:
    71	        v = ctx.path(f"{P}/film-16x9.mp4")
    72	        for t in (2, 10, 18, 26, 34, 42, 50, 60):
    73	            png = tmp / f"s{t}.png"
    74	            ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", str(t), "-i", str(v), "-vf", "scale=iw*2:ih*2", "-frames:v", "1", str(png)], timeout=60, cache=False)
    75	            c = ctx.sh([TESS, str(png), "-", "--psm", "11"], timeout=90, cache=False)
    76	            if re.search(r"simplified|invented business", c.out, re.I):
    77	                seen += 1
    78	    finally:
    79	        checklib.rmtree(tmp)
    80	    parts.append(("the label chip ('simplified recreation' or 'invented business') is read by this check's OCR on at least 5 of 8 frames of the 16:9 film", seen >= 5, f"{seen} of 8 frames"))
    81	    # Jev record
    82	    jv = ctx.json(f"{P}/jev.json", {}) or {}
    83	    parts.append(("jev.json: all 24 frame questions agree with the true state at probability 0.5 or higher, and it names the receipts file's hash", jv.get("total") == 24 and jv.get("consistent") == 24 and jv.get("passed") is True and (jv.get("min_probability") or 0) >= 0.5
    84	                  and jv.get("receipts_sha256") == ctx.sha(f"{P}/capture/receipts.json"), f"{jv.get('consistent')}/{jv.get('total')}; receipts hash match {jv.get('receipts_sha256') == ctx.sha(f'{P}/capture/receipts.json')}"))
    85	    fid = ctx.text(f"{P}/fidelity.md")
    86	    parts.append(("fidelity.md states the build ID of the receipts, says the film is a recreation and says the business is invented", bool(builds) and all(b and b in fid for b in builds) and re.search(r"recreation", fid, re.I) and re.search(r"invented", fid, re.I) and "Simplified:" in fid, f"{fid.count('Simplified:')} 'Simplified:' notes"))
    87	    parts.append(checklib.tests_part(ctx, "engine test --only product", "product", min_tests=20))
    88	    # human: the claims tick
    89	    tv = ctx.engine("product", "tick", "verify")
    90	    tick = ctx.json(f"{P}/claims-tick.json", {}) or {}
    91	    ticked = tv.ok and bool(tick) and "OPEN" not in tv.out
    92	    pending = [] if ticked else ["a named person reads the claims table against the film and replies `approve <digest>` in the Slack #agent-inbox thread of the tick card (run `engine product tick request`; Meagan is the claims reader); no claims-tick.json exists yet"]
    93	    return checklib.human(ctx, parts, record_ids=("E2-claims-tick",), pending_extra=pending, who="Meagan or Devin")

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "sed -n '475,535p' 03-pipelines/product/tests/test_gates.py && nl -ba 03-pipelines/product/qc.py | sed -n '1,122p' && sed -n '292,319p' 03-pipelines/product/tests/test_product.py && sed -n '249,290p' 03-pipelines/product/tests/test_gates.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
     1	"""`engine product check`: measure the shipped files and the records, one verdict per rubric id.
     2	
     3	E1 film: container, loudness, on-screen label, safe zones, v2 frame identity, planted name and price, HG7 on frames.
     4	E2 claims: claims.md rows and lines are validated against the plan and the evidence, HG7 is clean; the human approval is the engine's Slack carrier
     5	   bound to the film and claims digests (`tick.verify`) and is reported as pending until a person gives it.
     6	E3 fidelity: every behaviour of every state the film draws is found in a capture of a known build; Jev's evidence for every version, format and scene is
     7	   re-derived from the shipped files.
     8	E4 hook media: what the manifest, rights and human list declare is the media the film actually renders (broll-01 with its job, or footage with consent open).
     9	Every film of v1 and v2 gets the same artifact checks; v2 also gets the revision checks.
    10	"""
    11	from __future__ import annotations
    12	
    13	import json
    14	import re
    15	import time
    16	from pathlib import Path
    17	
    18	from _lib.hashing import sha256_file
    19	from _lib.paths import engine_root
    20	
    21	from . import build, checks, claims, fidelity, jevcheck, plan, render, revise, tick
    22	from .checks import chk
    23	
    24	WORK_REL = render.WORK_REL + "/qc"
    25	
    26	
    27	def _film_checks(aspect: str, video: Path, proxy: Path | None, scenes: list[dict], work: Path, tag: str = "") -> list[dict]:
    28	    out = []
    29	    info = checks.probe(video)
    30	    pinfo = checks.probe(proxy) if proxy and proxy.is_file() else None
    31	    out += checks.container_checks(aspect, info, proxy=pinfo, proxy_size=proxy.stat().st_size if pinfo else None)
    32	    out += checks.loudness_checks(aspect, checks.measure_loudness(video))
    33	    out.append(checks.label_check(aspect, video, scenes, work))
    34	    for c in out:
    35	        c["id"] = tag + c["id"]
    36	    return out
    37	
    38	
    39	def _timeline(doc_path: Path, aspect: str) -> list[dict]:
    40	    d = json.loads(doc_path.read_text())
    41	    fmt = d["formats"][aspect]
    42	    return [{**s, **t} for s, t in zip(fmt["scenes"], fmt["timeline"])]
    43	
    44	
    45	def _manifest(vdir: Path) -> dict:
    46	    return json.loads((vdir / "manifest.json").read_text()) if (vdir / "manifest.json").is_file() else {}
    47	
    48	
    49	def media_checks(version: str, vdir: Path, doc: dict, root: Path) -> list[dict]:
    50	    """E4 from the media the film actually renders: the hook file's bytes, the scene hash recomputed from them, the manifest, rights and human list."""
    51	    out = []
    52	    hooks = build.hook_media_record(doc, root)
    53	    m = _manifest(vdir)
    54	    rights = json.loads((vdir / "rights.json").read_text()) if (vdir / "rights.json").is_file() else {}
    55	    human = json.loads((vdir / "HUMAN-needed.json").read_text()) if (vdir / "HUMAN-needed.json").is_file() else {}
    56	    fresh, stale = 0, []
    57	    for aspect, fmt in doc["formats"].items():
    58	        for spec, t in zip(fmt["scenes"], fmt["timeline"]):
    59	            if plan.scene_hash(spec, aspect) == t["hash"]:
    60	                fresh += 1
    61	            else:
    62	                stale.append(f"{aspect}/{spec['id']}")
    63	    out.append(chk("build.fresh", "E1", "every scene's recorded hash equals the hash of its current inputs (HTML, media, fonts, template, renderer)", not stale and fresh > 0,
    64	                   f"{fresh} scenes current", "all", "stale: " + ", ".join(stale[:5])))
    65	    recorded = m.get("hook_media")
    66	    broll = [h for h in hooks if h["source"] == "broll-01"]
    67	    foot = [h for h in hooks if h["source"] == "footage"]
    68	    hf = m.get("higgsfield") or []
    69	    inputs = m.get("inputs", [])
    70	    probs = []
    71	    if recorded != hooks:
    72	        probs.append("the manifest's hook media is not the media the plan renders")
    73	    if broll:
    74	        if not (len(hf) == 1 and hf[0].get("job_id") == build.BROLL_JOB):
    75	            probs.append("the b-roll's Higgsfield job is not the one job in the manifest")
    76	        if not any(i.get("asset_id") == build.BROLL_ASSET_ID and i.get("sha256") == broll[0]["sha256"] for i in inputs):
    77	            probs.append("the b-roll asset input is missing or its digest is not the rendered file's")
    78	        if rights.get("job_ids") != [build.BROLL_JOB]:
    79	            probs.append("rights.json does not name the b-roll job")
    80	    if foot:
    81	        if any(j.get("job_id") == build.BROLL_JOB for j in hf) or rights.get("job_ids"):
    82	            probs.append("the manifest or rights still declare the generated b-roll although the hook is footage")
    83	        for h in foot:
    84	            if not any(i.get("sha256") == h["sha256"] for i in inputs):
    85	                probs.append(f"the manifest has no input with the digest of {h['file']}")
    86	        if "NOT cleared" not in (rights.get("licence") or "") or not any(i.get("id") == "H2" and "Consent" in i.get("what", "") for i in human.get("to_do", [])):
    87	            probs.append("footage has no open consent and rights record (rights.json licence, HUMAN H2)")
    88	    out.append(chk("broll.job", "E4", "the hook media is the one the manifest, rights and human list declare (broll-01 with its job, or footage with consent open); no new credits spent",
    89	                   not probs and bool(hooks), f"{len(broll)} b-roll hook(s), {len(foot)} footage hook(s); {len(hf)} Higgsfield job(s)", "declarations match media", "; ".join(probs)))
    90	    return out
    91	
    92	
    93	def fidelity_checks(vdir: Path, doc: dict, root: Path) -> tuple[list[dict], dict]:
    94	    ev = fidelity.evaluate(root, docs=[doc])
    95	    states = [s for s in ev["states"] if "behaviours" in s]
    96	    need = ev["required_states"]
    97	    miss = [s["kind"] for s in ev["states"] if "problem" in s]
    98	    ok_all = ev["behaviours_ok"] == ev["behaviours_total"] and ev["behaviours_total"] > 0 and not ev["unknown_states"] and not miss
    99	    c = [chk("fidelity.behaviours", "E3", "every behaviour of every state the film draws is found in its capture (DOM text or product source at the recorded revision)", ok_all,
   100	             f"{ev['behaviours_ok']} of {ev['behaviours_total']}", "all", "; ".join([f"no receipt: {m}" for m in miss] + [f"unknown state: {u}" for u in ev["unknown_states"]])),
   101	         chk("fidelity.states", "E3", "at least three product states, each drawn by the film, with a capture, build ID and action receipt",
   102	             len(states) >= 3 and len(states) == len(need) and not ev["failed_receipts"] and all(s["files_match_receipt"] and s.get("receipt") for s in states),
   103	             f"{len(states)} of {len(need)} required states, build {ev['build'].get('next_build_id')}", ">= 3, all required", f"failed receipts: {ev['failed_receipts']}" if ev["failed_receipts"] else ""),
   104	         chk("fidelity.build", "E3", "the capture is tied to a clean source at a recorded revision and the served page's build ID", not ev["build_problems"],
   105	             f"served {ev['build'].get('served_build_id')}, source clean {ev['build'].get('source_clean')}", "served == local, clean", "; ".join(ev["build_problems"]))]
   106	    fmd = vdir / "fidelity.md"
   107	    t = fmd.read_text() if fmd.is_file() else ""
   108	    c.append(chk("fidelity.md", "E3", "fidelity.md exists and names every state, the build ID and each receipt", bool(t) and bool(states) and all(s["state"] in t and s["receipt"] in t for s in states)
   109	                 and str(ev["build"].get("next_build_id")) in t))
   110	    return c, ev
   111	
   112	
   113	def claims_checks(version: str, vdir: Path, doc: dict, ev: dict, ppl, reader) -> tuple[list[dict], list[dict]]:
   114	    cmd = vdir / "claims.md"
   115	    text = cmd.read_text() if cmd.is_file() else ""
   116	    probs = claims.validate_md(text, doc, ev) if text else ["claims.md is missing"]
   117	    hg7f, n = plan.scan_scenes(doc)
   118	    tpl = plan.load_template()
   119	    fmt_errs = [e for a, f in doc["formats"].items() for e in plan.validate_format(a, f, tpl)]
   120	    out = [chk("claims.table", "E2", "claims.md has exactly the registered claim rows (evidence recomputed) and exactly every on-screen line with its claim ids",
   121	               not probs, f"{len(claims.parse_md(text)['lines']) if text else 0} line rows, {len(claims.parse_md(text)['claims']) if text else 0} claim rows", "matches the plan", "; ".join(probs[:3])),
   122	           chk("claims.hg7", "E2", "HG7 clean on every string of the plan; every format valid", not hg7f and not fmt_errs and n > 0, f"{len(hg7f)} findings in {n} strings", "0", "; ".join((hg7f + fmt_errs)[:2]))]
@unittest.skipUnless((REAL / capture.CAPTURE_REL / "receipts.json").is_file(), "no capture in this checkout (assets are shared storage)")
class Fidelity(unittest.TestCase):
    def test_every_behaviour_maps_to_a_capture(self):
        ev = fidelity.evaluate()
        self.assertGreaterEqual(len(ev["states"]), 3)
        self.assertEqual(ev["behaviours_ok"], ev["behaviours_total"], [b for s in ev["states"] for b in s.get("behaviours", []) if not b["ok"]])
        for st in ev["states"]:
            self.assertTrue(st["receipt"] and st["files_match_receipt"])
        self.assertTrue(ev["build"])

    def test_a_missing_string_is_caught(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            src = REAL / capture.CAPTURE_REL
            dst = root / capture.CAPTURE_REL
            shutil.copytree(src, dst, ignore=shutil.ignore_patterns("hyperframes*", "mirror"))
            rec = json.loads((dst / "receipts.json").read_text())
            first = next(r for r in rec["receipts"] if r["state"] == "thread-open")
            (dst / first["dom_text"]).write_text("empty page")   # no longer matches the receipt hash or the strings
            ev = fidelity.evaluate(root)
            self.assertLess(ev["behaviours_ok"], ev["behaviours_total"])

    def test_pair_time_is_inside_the_scene(self):
        for dur in (4, 6, 8, 10):
            t = fidelity.pair_frame_time({"dur": dur})
            self.assertTrue(0 < t < dur)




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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/product/jevcheck.py | sed -n '250,405p' && nl -ba 03-pipelines/product/tests/test_gates.py | sed -n '291,315p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   250	        row = next((p for p in (vers.get(version) or {}).get("pairs", []) if p.get("aspect") == aspect and p.get("scene") == sid), None)
   251	        tag = f"{version}/{aspect}/{sid}"
   252	        if row is None:
   253	            probs.append(f"{tag}: no Jev pair")
   254	            continue
   255	        st = cell["spec"]["capture"]
   256	        r = receipts.get(st)
   257	        if r is None:
   258	            probs.append(f"{tag}: no capture receipt for {st}")
   259	            continue
   260	        if row.get("state") != st or row.get("true_option") != label_of.get(st):
   261	            probs.append(f"{tag}: the pair is for another state")
   262	        if row.get("scene_hash") != cell["timeline"]["hash"] or row.get("segment_sha256") != cell["timeline"]["segment_sha256"]:
   263	            probs.append(f"{tag}: the scene changed since Jev judged it")
   264	        shot_file = root / capture.CAPTURE_REL / r["screenshot"]
   265	        if row.get("capture_screenshot_sha256") != r["screenshot_sha256"] or not shot_file.is_file() or sha256_file(shot_file) != r["screenshot_sha256"]:
   266	            probs.append(f"{tag}: the capture screenshot is not the receipt's")
   267	        try:
   268	            shot_png, film_png, t = cell_images(root, cell, r, work / "regen")
   269	        except Exception as exc:
   270	            probs.append(f"{tag}: cannot regenerate the images: {type(exc).__name__}: {exc}")
   271	            continue
   272	        if row.get("frame_time_s") != t:
   273	            probs.append(f"{tag}: the film frame time is not the scene's end state ({row.get('frame_time_s')} vs {t})")
   274	        for who, png in (("capture", shot_png), ("film", film_png)):
   275	            got = sha256_file(png)
   276	            if row.get(f"{who}_sha256") != got:
   277	                probs.append(f"{tag}: the {who} image Jev saw is not the {who} now ({str(row.get(f'{who}_sha256'))[:10]} vs {got[:10]})")
   278	                continue
   279	            if row.get(f"{who}_prompt_sha256") != prompt_sha(ref_of(who, got), labels):
   280	                probs.append(f"{tag}: the {who} call's prompt hash does not bind this image")
   281	            elif row.get(f"{who}_prompt_sha256") not in runs:
   282	                probs.append(f"{tag}: no successful jev-mcp call with the {who} prompt hash in the run log")
   283	            p = row.get(f"{who}_probabilities")
   284	            pick_label = next((k for k, v in state_of.items() if v == row.get(f"{who}_pick")), None)
   285	            raw = {label_of.get(k): v for k, v in (p or {}).items()} if isinstance(p, dict) else None
   286	            bad = jevlib.distribution_problems(raw, labels, pick_label) if raw is not None and None not in raw else ["the probabilities are missing or name unknown states"]
   287	            if bad:
   288	                probs.append(f"{tag}: {who} probabilities invalid: {bad[0]}")
   289	                continue
   290	            if row.get(f"{who}_pick") != st:
   291	                probs.append(f"{tag}: Jev read the {who} as {row.get(f'{who}_pick')}, not {st}")
   292	            elif float(p[st]) < MIN_PROB:
   293	                probs.append(f"{tag}: {who} probability {p[st]} is below {MIN_PROB}")
   294	    for v, vv in vers.items():
   295	        for p in vv.get("pairs", []):
   296	            if (v, p.get("aspect"), p.get("scene")) not in seen:
   297	                probs.append(f"{v}/{p.get('aspect')}/{p.get('scene')}: a pair for a scene that is not delivered")
   298	    return probs
   291	        d2["formats"]["16x9"]["scenes"][0]["headline"] = "a | b"
   292	        self.assertTrue(claims.validate_plan(d2))
   293	
   294	    def test_failing_evidence_fails_the_row_even_when_the_file_says_yes(self):
   295	        ev = copy.deepcopy(self.ev)
   296	        for st in ev["states"]:
   297	            for b in st.get("behaviours", []):
   298	                b["ok"] = False
   299	        self.assertTrue(claims.validate_md(self.text, self.doc, ev))
   300	
   301	    def test_every_format_lists_its_own_lines(self):
   302	        want = {(r["aspect"], r["scene"]) for r in claims.lines_of(self.doc)}
   303	        for aspect, fmt in self.doc["formats"].items():
   304	            for s in fmt["scenes"]:
   305	                self.assertIn((aspect, s["id"]), want)
   306	
   307	
   308	class TickGate(unittest.TestCase):
   309	    """BLOCK 1: the human tick is a person's reply in the allowlisted Slack thread, bound to the film bytes and the claims."""
   310	
   311	    TS = "1795000000.000100"
   312	
   313	    def setUp(self):
   314	        self.tmp = tempfile.TemporaryDirectory()
   315	        self.d = Path(self.tmp.name)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/product/jevcheck.py | sed -n '206,253p' && nl -ba 03-pipelines/product/tests/test_product.py | sed -n '30,64p' && nl -ba 03-pipelines/product/tests/test_product.py | sed -n '82,130p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   206	def validate(ev: dict, root: Path | None = None, *, runs_path: Path | None = None, work: Path | None = None) -> list[str]:
   207	    """Every reason the Jev evidence does not hold for the shipped films and captures (empty list = it holds). Trusts nothing in `ev`."""
   208	    from . import build
   209	    root = root or engine_root()
   210	    if not isinstance(ev, dict) or ev.get("schema") != SCHEMA:
   211	        return [f"jev.json is missing or not schema {SCHEMA}"]
   212	    work = work or (root / "assets/product-work/qc/jev")
   213	    work.mkdir(parents=True, exist_ok=True)
   214	    runs = logged_prompt_hashes(runs_path or root / "data/runs.jsonl")
   215	    labels, label_of, state_of = labels_and_maps()
   216	    probs: list[str] = []
   217	    if ev.get("labels") != labels:
   218	        probs.append("the option labels differ from the registered descriptions")
   219	    try:
   220	        rdoc = fidelity.load_receipts(root)
   221	        if ev.get("receipts_sha256") != sha256_file(root / capture.CAPTURE_REL / "receipts.json"):
   222	            probs.append("jev.json was made against other capture receipts than the current ones")
   223	        receipts = {r["state"]: r for r in rdoc["receipts"]}
   224	        want = cells(root)
   225	    except (OSError, ValueError, JevCheckError) as exc:
   226	        return probs + [f"cannot read the shipped records: {exc}"]
   227	    vers = ev.get("versions") or {}
   228	    expected_versions = [v for v, _ in version_dirs(root)]
   229	    if sorted(vers) != sorted(expected_versions):
   230	        probs.append(f"jev.json covers versions {sorted(vers)}; the delivered versions are {expected_versions}")
   231	    seen = set()
   232	    for version, vdir in version_dirs(root):
   233	        v = vers.get(version) or {}
   234	        for a, n in build.OUT_NAMES.items():
   235	            if (v.get("films") or {}).get(a) != sha256_file(vdir / n):
   236	                probs.append(f"{version}/{a}: the film changed since Jev judged it")
   237	        if v.get("scenes_sha256") != sha256_file(vdir / "scenes.json"):
   238	            probs.append(f"{version}: scenes.json changed since Jev judged it")
   239	        rows = v.get("pairs") or []
   240	        keys = [(p.get("aspect"), p.get("scene")) for p in rows]
   241	        if len(set(keys)) != len(keys):
   242	            probs.append(f"{version}: duplicate pairs")
   243	        for aspect in build.OUT_NAMES:
   244	            picks = [p.get("film_pick") for p in rows if p.get("aspect") == aspect]
   245	            if len(set(picks)) != len(picks):
   246	                probs.append(f"{version}/{aspect}: the film picks are not all different ({picks})")
   247	    for cell in want:
   248	        version, aspect, sid = cell["version"], cell["aspect"], cell["spec"]["id"]
   249	        seen.add((version, aspect, sid))
   250	        row = next((p for p in (vers.get(version) or {}).get("pairs", []) if p.get("aspect") == aspect and p.get("scene") == sid), None)
   251	        tag = f"{version}/{aspect}/{sid}"
   252	        if row is None:
   253	            probs.append(f"{tag}: no Jev pair")
    30	
    31	class ContainerChecks(unittest.TestCase):
    32	    def test_good_file_passes_every_check(self):
    33	        rows = checks.container_checks("16x9", good_probe())
    34	        self.assertTrue(all(r["pass"] for r in rows), [r for r in rows if not r["pass"]])
    35	
    36	    def test_wrong_size_codec_fps_audio_duration_bitrate_each_fail(self):
    37	        bad = good_probe(w=1280, h=720, dur=30.0, bitrate=3_000_000)
    38	        bad["streams"][0]["profile"] = "Main"
    39	        bad["streams"][0]["r_frame_rate"] = "25/1"
    40	        bad["streams"][1]["sample_rate"] = "44100"
    41	        rows = by_id(checks.container_checks("16x9", bad))
    42	        for k in ("size", "codec", "fps", "audio", "duration", "bitrate"):
    43	            self.assertFalse(rows[f"16x9.{k}"]["pass"], k)
    44	
    45	    def test_duration_ranges_differ_by_aspect(self):
    46	        self.assertTrue(by_id(checks.container_checks("9x16", good_probe(1080, 1920, 25.0)))["9x16.duration"]["pass"])
    47	        self.assertFalse(by_id(checks.container_checks("9x16", good_probe(1080, 1920, 65.0)))["9x16.duration"]["pass"])
    48	        self.assertFalse(by_id(checks.container_checks("16x9", good_probe(dur=25.0)))["16x9.duration"]["pass"])
    49	
    50	    def test_foreign_watermark_tag_fails(self):
    51	        p = good_probe()
    52	        p["format"]["tags"] = {"encoder": "CapCut 11"}
    53	        self.assertFalse(by_id(checks.container_checks("16x9", p))["16x9.watermark"]["pass"])
    54	
    55	    def test_proxy_limits(self):
    56	        px = {"streams": [{"codec_type": "video", "width": 480, "height": 270}]}
    57	        ok = by_id(checks.container_checks("16x9", good_probe(), proxy=px, proxy_size=900_000))
    58	        self.assertTrue(ok["16x9.proxy"]["pass"])
    59	        big = by_id(checks.container_checks("16x9", good_probe(), proxy=px, proxy_size=9_000_000))
    60	        self.assertFalse(big["16x9.proxy"]["pass"])
    61	
    62	
    63	class Loudness(unittest.TestCase):
    64	    LOG = "  Integrated loudness:\n    I:         -13.9 LUFS\n  True peak:\n    Peak:       -4.6 dBFS\n"
    82	class PlanGates(unittest.TestCase):
    83	    def setUp(self):
    84	        self.tpl = plan.load_template()
    85	        self.doc = plan.default_scenes()
    86	
    87	    def test_shipped_plan_validates(self):
    88	        for aspect, fmt in self.doc["formats"].items():
    89	            self.assertEqual(plan.validate_format(aspect, fmt, self.tpl), [], aspect)
    90	
    91	    def test_durations_are_whole_frames(self):
    92	        for fmt in self.doc["formats"].values():
    93	            for s in fmt["scenes"]:
    94	                self.assertAlmostEqual(float(s["dur"]) * self.tpl.FPS, round(float(s["dur"]) * self.tpl.FPS), places=6)
    95	
    96	    def test_fractional_frame_duration_is_rejected(self):
    97	        fmt = json.loads(json.dumps(self.doc["formats"]["16x9"]))
    98	        fmt["scenes"][1]["dur"] = 8.01
    99	        self.assertTrue(any("whole number of frames" in e for e in plan.validate_format("16x9", fmt, self.tpl)))
   100	
   101	    def test_total_length_limits(self):
   102	        fmt = json.loads(json.dumps(self.doc["formats"]["16x9"]))
   103	        fmt["scenes"] = fmt["scenes"][:3]
   104	        self.assertTrue(any("outside 45-75" in e for e in plan.validate_format("16x9", fmt, self.tpl)))
   105	        cut = json.loads(json.dumps(self.doc["formats"]["9x16"]))
   106	        cut["scenes"][1]["dur"] = 40
   107	        self.assertTrue(any("outside 15-30" in e for e in plan.validate_format("9x16", cut, self.tpl)))
   108	
   109	    def test_hook_over_seven_words_and_unknown_kind_and_missing_field(self):
   110	        fmt = json.loads(json.dumps(self.doc["formats"]["16x9"]))
   111	        fmt["scenes"][0]["headline"] = "one two three four five six seven eight"
   112	        fmt["scenes"][1]["kind"] = "carousel"
   113	        del fmt["scenes"][2]["support"]
   114	        errs = " | ".join(plan.validate_format("16x9", fmt, self.tpl))
   115	        self.assertIn("hook has 8 words", errs)
   116	        self.assertIn("unknown kind", errs)
   117	        self.assertIn("missing support", errs)
   118	
   119	    def test_duplicate_ids(self):
   120	        fmt = json.loads(json.dumps(self.doc["formats"]["16x9"]))
   121	        fmt["scenes"][1]["id"] = fmt["scenes"][0]["id"]
   122	        self.assertTrue(any("duplicate scene ids" in e for e in plan.validate_format("16x9", fmt, self.tpl)))
   123	
   124	    def test_shipped_plan_is_clean_under_hg7(self):
   125	        findings, n = plan.scan_scenes(self.doc)
   126	        self.assertEqual(findings, [])
   127	        self.assertGreater(n, 50)
   128	
   129	
   130	class PlantedNameAndPrice(unittest.TestCase):

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import sys,json,copy,importlib.util
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(\"03-pipelines\").resolve()))
from product.tests.test_gates import JevEvidence
from verify import checklib
s=importlib.util.spec_from_file_location(\"E2\",Path(\"08-audit/checks/E2.py\"));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
ev=json.loads(Path(\"07-outputs/acceptance-01/product/jev.json\").read_text())
for v in ev[\"versions\"].values():v[\"pairs\"]=[]
print(\"empty all pair lists; E2 Jev predicate=\",ev[\"total\"]==24 and ev[\"consistent\"]==24 and ev[\"passed\"] is True and ev[\"min_probability\"]>=.5)
JevEvidence.ev=ev
for name in [\"test_a_missing_or_wrong_schema_fails\",\"test_zero_pairs_with_passed_true_fails\",\"test_dropping_the_pairs_of_a_version_fails\",\"test_a_film_changed_after_judging_fails\",\"test_other_receipts_fail\",\"test_the_prompt_hash_binds_the_image_and_the_options\"]:
 with patch.object(Path,\"mkdir\"),patch(\"tempfile.mkdtemp\",return_value=\"/tmp/not-created\"):
  getattr(JevEvidence(name),name)()
 print(name,\"PASS (no writes; directory creation intercepted)\")
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 566ms:
empty all pair lists; E2 Jev predicate= True
test_a_missing_or_wrong_schema_fails PASS (no writes; directory creation intercepted)
test_zero_pairs_with_passed_true_fails PASS (no writes; directory creation intercepted)
test_dropping_the_pairs_of_a_version_fails PASS (no writes; directory creation intercepted)
test_a_film_changed_after_judging_fails PASS (no writes; directory creation intercepted)
test_other_receipts_fail PASS (no writes; directory creation intercepted)
test_the_prompt_hash_binds_the_image_and_the_options PASS (no writes; directory creation intercepted)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "sed -n '212,262p' /Users/zero-suminc./bin/jev-decide && shasum -a 256 08-audit/checks/E1.py && shasum -a 256 08-audit/checks/E2.py && shasum -a 256 08-audit/checks/E3.py && shasum -a 256 08-audit/checks/E4.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
             model: str = JEV_MODEL, images: dict | None = None) -> dict:
    """Return {"model": str, "answers": {qid: answer}}; raise JevError on any failure.

    images: optional {reference: path to a PNG or JPEG}. Write each reference where the
    image belongs in state, instructions or criteria, e.g. state={"live": "img-live"}.
    """
    if not questions or len(questions) > MAX_QUESTIONS:
        raise JevError(f"need 1..{MAX_QUESTIONS} questions, got {len(questions)}")
    request = {"model": model, "state": _redact_state(state), "questions": questions}
    body = json.dumps(request).encode()
    if len(body) > MAX_BODY_BYTES:
        raise JevError(f"request too large ({len(body)} bytes)")
    headers = {"Authorization": "Bearer " + _key(), "Content-Type": "application/json"}
    if images:
        # Checked after redaction, so a reference the redactor altered fails here, not upstream.
        question_text = [[q.get("instructions"), q.get("criteria")] for q in questions.values()
                         if isinstance(q, dict)]
        loaded = _load_images(images, _string_values([request["state"], question_text], []))
        body, headers["Content-Type"] = _multipart(request, loaded)
        if len(body) > IMAGE_MAX_BODY:
            raise JevError("request with images exceeds 32 MiB")
        headers["TypeSafe-Danger-Zone-Images"] = "true"
    req = urllib.request.Request(JEV_URL, data=body, headers=headers)
    result: dict = {}

    def call():
        try:
            with _OPENER.open(req, timeout=timeout) as resp:
                raw = resp.read(MAX_RESPONSE_BYTES + 1)
            if len(raw) > MAX_RESPONSE_BYTES:
                raise ValueError("response too large")
            result["data"] = json.loads(raw)
        except Exception as exc:  # messages can echo request headers: keep the type only
            result["error"] = type(exc).__name__

    # The socket timeout bounds each read, not the whole call; this bounds the call.
    worker = threading.Thread(target=call, daemon=True)
    worker.start()
    worker.join(timeout + 2)
    if worker.is_alive():
        raise JevError("request: deadline exceeded")
    if "error" in result:
        raise JevError(f"request: {result['error']}")
    data = result.get("data")
    answers = data.get("answers") if isinstance(data, dict) else None
    if not isinstance(answers, dict) or not set(questions) <= set(answers):
        raise JevError("response: answers missing or incomplete")
    if not all(isinstance(answers[q], dict) for q in questions):
        raise JevError("response: answer not an object")
    return {"model": str(data.get("model", "")),
            "answers": {q: answers[q] for q in questions}}
810ed7ebdf170730d3055f2881215e051bab31d3621e28c9b1235755eca5cdee  08-audit/checks/E1.py
366edd4251b0cead5cc268755236df74eb309529c488db5f808828c41666c1b9  08-audit/checks/E2.py
c88ffc2b81a02a285954a4a4efc2f36751d6d62b00cf7b12c72328824cd3d726  08-audit/checks/E3.py
1061de7284f0d67342509cabe156da646de7b9cba0e2954c717255301985f318  08-audit/checks/E4.py

codex
- BLOCK [08-audit/checks/E1.py:25]: Only nominal frame rate is checked; a variable-rate render reporting `r_frame_rate=30/1` and `avg_frame_rate=25/1` passes. Fix: verify frame timestamps establish constant 30 fps.
- WARN [08-audit/checks/E1.py:23]: The D1 watermark requirement is never checked on delivered films; a render carrying a foreign watermark can pass. Fix: inspect rendered frames and watermark metadata.
- BLOCK [08-audit/checks/E1.py:49]: Safe-zone checks use preliminary margins instead of the adopted bands; captions at x=100, y=260 pass despite falling outside the adopted zone. Fix: validate boxes against `adopted.content_bands` and the caption band.
- BLOCK [08-audit/checks/E1.py:55]: Caption validation covers only five vertical frames; missing or unsafe captions in landscape, square, or v2 renders escape verification. Fix: inspect caption coverage and bounds across every delivered format and version.
- BLOCK [08-audit/checks/E1.py:80]: Frame identity is checked only for landscape; unrelated changes anywhere in vertical or square v2 renders pass. Fix: compare unaffected scenes independently in all three formats.
- BLOCK [08-audit/checks/E1.py:89]: The changed scene must literally be `s05-approve`; a valid reviewer correction to another scene fails. Fix: derive the permitted changes from the actual reviewer note and verify its recorded hash.
- BLOCK [08-audit/checks/E2.py:62]: The regex accepts result promises such as “Triple your sales” and “Get more customers,” and no Jev or Sol claim review is verified. Fix: require both claim reviews bound to the current claims and film bytes.
- BLOCK [08-audit/checks/E2.py:76]: “Invented business” satisfies the label check without any “simplified” label, and other formats are never inspected. Fix: verify the required simplified label wherever recreated UI appears in every delivered render.
- BLOCK [08-audit/checks/E2.py:83]: Keeping summary counts at 24/24 while deleting every version’s pair list still satisfies this predicate; the invoked negative Jev tests also pass that case. Fix: recompute consistency from individual judgments, regenerated frame hashes, and matching call evidence.
- BLOCK [08-audit/checks/E2.py:86]: A fidelity file containing only `<build-id> recreation invented Simplified:` passes without mapping any behaviour to captures or action receipts. Fix: validate complete behaviour mappings against the delivered scenes and capture evidence.
- BLOCK [08-audit/checks/E3.py:20]: An unapproved name stored in brand configuration fails even when every output correctly withholds it. Fix: enforce approval on rendered content rather than prohibit storing the pending name.
- BLOCK [08-audit/checks/E3.py:45]: OCR checks prices only; a known unapproved candidate name recognized in every frame still passes. Vertical, square, and still-image renders also escape this OCR check. Fix: scan both names and prices across every delivered visual asset.
- BLOCK [08-audit/checks/E3.py:49]: Failed OCR commands are treated as clean frames; 30 extracted frames with every Tesseract invocation failing still pass. Fix: require successful OCR for every required frame and fail on extraction or recognition errors.
- BLOCK [08-audit/checks/E3.py:49]: Requiring 25 frames at 0.5 fps rejects valid 45-second product films, which yield about 23 frames. Fix: derive the required sample count from the measured duration.
- BLOCK [08-audit/checks/E3.py:57]: Any existing canvas-record path clears every canvas claim, even when the file is empty or unrelated. Fix: parse the records and verify each claim’s project ID, export receipt, and tool trace.
- BLOCK [08-audit/checks/E3.py:62]: The planted-name result is trusted from cached booleans; the invoked QC tests never exercise `rules.name`, so a broken current name gate can retain a passing result. Fix: rerun planted-caption, planted-frame, and clean-control inputs through current QC in temporary storage.
- BLOCK [08-audit/checks/E4.py:35]: A valid generative clip used only in Day 1 fails because the check requires this particular asset in all three product hooks and requires the product manifest’s AI flag. Fix: discover and verify qualifying usage in either Day 1 or the product film.
- WARN [08-audit/checks/E4.py:46]: One 16×9 grayscale thumbnail cannot establish clip inclusion; unrelated frames with the same thumbnail values satisfy the comparison. Fix: verify multiple decoded frames across the claimed usage interval with the actual crop and timing.
- BLOCK [08-audit/checks/E4.py:52]: Every verification issues three metered TypeSafe API requests through `jev-decide`, violating the no-spend requirement. Fix: validate existing raw Jev evidence against freshly extracted frame hashes without issuing paid requests.
- BLOCK [08-audit/checks/E4.py:64]: The ledger’s `cost_probe` is never checked; removing the cost output from the ledger still passes when its amount matches the separate text file. Fix: require the ledger to contain matching cost-probe output bound to this job.
- BLOCK [08-audit/checks/E4.py:71]: The “weekly” sum includes all historical Higgsfield spend; 300 credits from an earlier week plus 22.5 this week incorrectly fails. Fix: filter ledger entries to the applicable weekly window before summing.
- BLOCK [08-audit/checks/E4.py:74]: The stills suite’s two Jev-wrapper tests append fabricated calls to the real engine’s `data/runs.jsonl`; on a read-only root they instead fail an otherwise-valid check. Fix: isolate those tests’ stores in temporary directories.

TOKEN 08-audit/checks/E1.py@810ed7ebdf170730
TOKEN 08-audit/checks/E2.py@366edd4251b0cead
TOKEN 08-audit/checks/E3.py@c88ffc2b81a02a28
TOKEN 08-audit/checks/E4.py@1061de7284f0d673
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
173,712
- BLOCK [08-audit/checks/E1.py:25]: Only nominal frame rate is checked; a variable-rate render reporting `r_frame_rate=30/1` and `avg_frame_rate=25/1` passes. Fix: verify frame timestamps establish constant 30 fps.
- WARN [08-audit/checks/E1.py:23]: The D1 watermark requirement is never checked on delivered films; a render carrying a foreign watermark can pass. Fix: inspect rendered frames and watermark metadata.
- BLOCK [08-audit/checks/E1.py:49]: Safe-zone checks use preliminary margins instead of the adopted bands; captions at x=100, y=260 pass despite falling outside the adopted zone. Fix: validate boxes against `adopted.content_bands` and the caption band.
- BLOCK [08-audit/checks/E1.py:55]: Caption validation covers only five vertical frames; missing or unsafe captions in landscape, square, or v2 renders escape verification. Fix: inspect caption coverage and bounds across every delivered format and version.
- BLOCK [08-audit/checks/E1.py:80]: Frame identity is checked only for landscape; unrelated changes anywhere in vertical or square v2 renders pass. Fix: compare unaffected scenes independently in all three formats.
- BLOCK [08-audit/checks/E1.py:89]: The changed scene must literally be `s05-approve`; a valid reviewer correction to another scene fails. Fix: derive the permitted changes from the actual reviewer note and verify its recorded hash.
- BLOCK [08-audit/checks/E2.py:62]: The regex accepts result promises such as “Triple your sales” and “Get more customers,” and no Jev or Sol claim review is verified. Fix: require both claim reviews bound to the current claims and film bytes.
- BLOCK [08-audit/checks/E2.py:76]: “Invented business” satisfies the label check without any “simplified” label, and other formats are never inspected. Fix: verify the required simplified label wherever recreated UI appears in every delivered render.
- BLOCK [08-audit/checks/E2.py:83]: Keeping summary counts at 24/24 while deleting every version’s pair list still satisfies this predicate; the invoked negative Jev tests also pass that case. Fix: recompute consistency from individual judgments, regenerated frame hashes, and matching call evidence.
- BLOCK [08-audit/checks/E2.py:86]: A fidelity file containing only `<build-id> recreation invented Simplified:` passes without mapping any behaviour to captures or action receipts. Fix: validate complete behaviour mappings against the delivered scenes and capture evidence.
- BLOCK [08-audit/checks/E3.py:20]: An unapproved name stored in brand configuration fails even when every output correctly withholds it. Fix: enforce approval on rendered content rather than prohibit storing the pending name.
- BLOCK [08-audit/checks/E3.py:45]: OCR checks prices only; a known unapproved candidate name recognized in every frame still passes. Vertical, square, and still-image renders also escape this OCR check. Fix: scan both names and prices across every delivered visual asset.
- BLOCK [08-audit/checks/E3.py:49]: Failed OCR commands are treated as clean frames; 30 extracted frames with every Tesseract invocation failing still pass. Fix: require successful OCR for every required frame and fail on extraction or recognition errors.
- BLOCK [08-audit/checks/E3.py:49]: Requiring 25 frames at 0.5 fps rejects valid 45-second product films, which yield about 23 frames. Fix: derive the required sample count from the measured duration.
- BLOCK [08-audit/checks/E3.py:57]: Any existing canvas-record path clears every canvas claim, even when the file is empty or unrelated. Fix: parse the records and verify each claim’s project ID, export receipt, and tool trace.
- BLOCK [08-audit/checks/E3.py:62]: The planted-name result is trusted from cached booleans; the invoked QC tests never exercise `rules.name`, so a broken current name gate can retain a passing result. Fix: rerun planted-caption, planted-frame, and clean-control inputs through current QC in temporary storage.
- BLOCK [08-audit/checks/E4.py:35]: A valid generative clip used only in Day 1 fails because the check requires this particular asset in all three product hooks and requires the product manifest’s AI flag. Fix: discover and verify qualifying usage in either Day 1 or the product film.
- WARN [08-audit/checks/E4.py:46]: One 16×9 grayscale thumbnail cannot establish clip inclusion; unrelated frames with the same thumbnail values satisfy the comparison. Fix: verify multiple decoded frames across the claimed usage interval with the actual crop and timing.
- BLOCK [08-audit/checks/E4.py:52]: Every verification issues three metered TypeSafe API requests through `jev-decide`, violating the no-spend requirement. Fix: validate existing raw Jev evidence against freshly extracted frame hashes without issuing paid requests.
- BLOCK [08-audit/checks/E4.py:64]: The ledger’s `cost_probe` is never checked; removing the cost output from the ledger still passes when its amount matches the separate text file. Fix: require the ledger to contain matching cost-probe output bound to this job.
- BLOCK [08-audit/checks/E4.py:71]: The “weekly” sum includes all historical Higgsfield spend; 300 credits from an earlier week plus 22.5 this week incorrectly fails. Fix: filter ledger entries to the applicable weekly window before summing.
- BLOCK [08-audit/checks/E4.py:74]: The stills suite’s two Jev-wrapper tests append fabricated calls to the real engine’s `data/runs.jsonl`; on a read-only root they instead fail an otherwise-valid check. Fix: isolate those tests’ stores in temporary directories.

TOKEN 08-audit/checks/E1.py@810ed7ebdf170730
TOKEN 08-audit/checks/E2.py@366edd4251b0cead
TOKEN 08-audit/checks/E3.py@c88ffc2b81a02a28
TOKEN 08-audit/checks/E4.py@1061de7284f0d673
VERDICT: FINDINGS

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
session id: 01a1f50d-6446-7871-9cb9-0fb1a6533232
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 08-audit/checks/H1.py
- 08-audit/checks/H2.py
- 08-audit/checks/I1.py
- 08-audit/checks/I2.py
- 08-audit/checks/I3.py
- 08-audit/checks/I4.py
Context: 01-plan/RUBRIC.md is the rubric (rows H1, H2, I1, I2, I3, I4). A check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py). Scoring is all or nothing per row. A check must recompute from bytes (re-hash, re-parse, re-run commands, re-measure) and must not trust a pipeline's own report. It must never send, post, or spend. The rows that need a person (HUMAN) must return waiting, never pass.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests the rubric asks for are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.
Output: a list of findings, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect, and what input makes the check give the wrong answer. Fix: one sentence.` BLOCK = a wrong pass, or a crash or wrong fail that misleads the score. WARN = a weaker check than the rubric asks. Then, for every file listed, run `shasum -a 256 <file>` and print one line `TOKEN <relative/path>@<first 16 hex of the sha256>`. The last line must be `VERDICT: CLEAN` if you have no BLOCK and no WARN, otherwise `VERDICT: FINDINGS`.
codex
I’ll trace each check against its rubric row and verifier helpers, then verify any defects before reporting findings and file hashes.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "pwd && rg --files -g AGENTS.md -g BRIEF.md -g RUBRIC.md -g runner.py -g ctx.py -g checklib.py -g codegate.py -g 'H1.py' -g 'H2.py' -g 'I1.py' -g 'I2.py' -g 'I3.py' -g 'I4.py' .. /Users/zero-suminc./.codex/skills/.system 2>/dev/null" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
../AGENTS.md
../BRIEF.md
../marketing-engine/01-plan/RUBRIC.md
../marketing-engine/03-pipelines/qc/runner.py
../marketing-engine/08-audit/checks/H2.py
../marketing-engine/08-audit/checks/I2.py
../marketing-engine/03-pipelines/verify/ctx.py
../marketing-engine/08-audit/checks/H1.py
../marketing-engine/03-pipelines/verify/checklib.py
../marketing-engine/08-audit/checks/I1.py
../marketing-engine/08-audit/checks/I4.py
../marketing-engine/08-audit/checks/I3.py
../marketing-engine/03-pipelines/verify/codegate.py
../marketing-engine/03-pipelines/verify/runner.py
../marketing-engine/03-pipelines/intel/runner.py
../marketing-engine/03-pipelines/ops/runner.py
../marketing-engine/03-pipelines/gate/runner.py

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'cat /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
---
name: using-superpowers
description: Use when starting any conversation - establishes how to find and use skills, requiring skill invocation before ANY response including clarifying questions
---

<SUBAGENT-STOP>
If you were dispatched as a subagent to execute a specific task, ignore this skill.
</SUBAGENT-STOP>

<EXTREMELY-IMPORTANT>
If you think there is even a 1% chance a skill might apply to what you are doing, you ABSOLUTELY MUST invoke the skill.

IF A SKILL APPLIES TO YOUR TASK, YOU DO NOT HAVE A CHOICE. YOU MUST USE IT.

This is not negotiable. You cannot rationalize your way out of this.
</EXTREMELY-IMPORTANT>

## The Rule

**Invoke relevant or requested skills BEFORE any response or action** — including clarifying questions, exploring the codebase, or checking files. If it turns out wrong for the situation, you don't have to use it.

**Before entering plan mode:** if you haven't already brainstormed, invoke the brainstorming skill first.

Then announce "Using [skill] to [purpose]" and follow the skill exactly. If it has a checklist, create a todo per item.

## Skill Priority

When multiple skills apply, process skills come first — they set the approach, then implementation skills (frontend-design, etc.) carry it out. Brainstorming and systematic-debugging are Superpowers' most common process skills, but the rule holds for any of them.

- "Let's build X" → superpowers:brainstorming first, then implementation skills.
- "Fix this bug" → superpowers:systematic-debugging first, then domain skills.

## Red Flags

These thoughts mean STOP—you're rationalizing:

| Thought | Reality |
|---------|---------|
| "This is just a simple question" | Questions are tasks. Check for skills. |
| "I need more context first" | Skill check comes BEFORE clarifying questions. |
| "Let me explore the codebase first" | Skills tell you HOW to explore. Check first. |
| "I can check git/files quickly" | Files lack conversation context. Check for skills. |
| "Let me gather information first" | Skills tell you HOW to gather information. |
| "This doesn't need a formal skill" | If a skill exists, use it. |
| "I remember this skill" | Skills evolve. Read current version. |
| "This doesn't count as a task" | Action = task. Check for skills. |
| "The skill is overkill" | Simple things become complex. Use it. |
| "I'll just do this one thing first" | Check BEFORE doing anything. |
| "This feels productive" | Undisciplined action wastes time. Skills prevent this. |
| "I know what that means" | Knowing the concept ≠ using the skill. Invoke it. |

## Platform Adaptation

If your harness appears here, read its reference file for special instructions:

- Claude Code: `references/claude-code-tools.md`
- Codex: `references/codex-tools.md`
- Pi: `references/pi-tools.md`
- Antigravity: `references/antigravity-tools.md`
- Hermes Agent: `references/hermes-tools.md`
- Muse: `references/muse-tools.md`

## User Instructions

User instructions (CLAUDE.md, AGENTS.md, GEMINI.md, etc, direct requests) take precedence over skills, which in turn override default behavior. Only skip skill workflows or instructions when your human partner has explicitly told you to.

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n 'zs-agent-business|marketing.engine|acceptance verifier|gate CODE' /Users/zero-suminc./.codex/memories/MEMORY.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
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
/bin/zsh -lc 'cat ../AGENTS.md ../BRIEF.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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

exec
/bin/zsh -lc 'cat /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md && cat /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/verification-before-completion/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
---
name: verification-before-completion
description: Use when about to claim work is complete, fixed, or passing, before committing or creating PRs - requires running verification commands and confirming output before making any success claims; evidence before assertions always
---

# Verification Before Completion

## Overview

**Core principle:** Evidence before claims, always.

**Violating the letter of this rule is violating the spirit of this rule.**

## The Iron Law

```
NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE
```

If you haven't run the verification command in this message, you cannot claim it passes.

## The Gate Function

```
BEFORE claiming any status or expressing satisfaction:

1. IDENTIFY: What command proves this claim?
2. RUN: Execute the FULL command (fresh, complete)
3. READ: Full output, check exit code, count failures
4. VERIFY: Does output confirm the claim?
   - If NO: State actual status with evidence
   - If YES: State claim WITH evidence
5. ONLY THEN: Make the claim

Skip any step = lying, not verifying
```

## Common Failures

| Claim | Requires | Not Sufficient |
|-------|----------|----------------|
| Tests pass | Test command output: 0 failures | Previous run, "should pass" |
| Linter clean | Linter output: 0 errors | Partial check, extrapolation |
| Build succeeds | Build command: exit 0 | Linter passing, logs look good |
| Bug fixed | Test original symptom: passes | Code changed, assumed fixed |
| Regression test works | Red-green cycle verified | Test passes once |
| Agent completed | VCS diff shows changes | Agent reports "success" |
| Requirements met | Line-by-line checklist | Tests passing |

## Red Flags - STOP

- Using "should", "probably", "seems to"
- Expressing satisfaction before verification ("Great!", "Perfect!", "Done!", etc.)
- About to commit/push/PR without verification
- Trusting agent success reports
- Relying on partial verification
- Thinking "just this once"
- Tired and wanting work over
- **ANY wording implying success without having run verification**

## Rationalization Prevention

| Excuse | Reality |
|--------|---------|
| "Should work now" | RUN the verification |
| "I'm confident" | Confidence ≠ evidence |
| "Just this once" | No exceptions |
| "Linter passed" | Linter ≠ compiler |
| "Agent said success" | Verify independently |
| "I'm tired" | Exhaustion ≠ excuse |
| "Partial check is enough" | Partial proves nothing |
| "Different words so rule doesn't apply" | Spirit over letter |

## Key Patterns

**Tests:**
```
✅ [Run test command] [See: 34/34 pass] "All tests pass"
❌ "Should pass now" / "Looks correct"
```

**Regression tests (TDD Red-Green):**
```
✅ Write → Run (pass) → Revert fix → Run (MUST FAIL) → Restore → Run (pass)
❌ "I've written a regression test" (without red-green verification)
```

**Build:**
```
✅ [Run build] [See: exit 0] "Build passes"
❌ "Linter passed" (linter doesn't check compilation)
```

**Requirements:**
```
✅ Re-read plan → Create checklist → Verify each → Report gaps or completion
❌ "Tests pass, phase complete"
```

**Agent delegation:**
```
✅ Agent reports success → Check VCS diff → Verify changes → Report actual state
❌ Trust agent report
```

## When To Apply

**ALWAYS before:**
- ANY variation of success/completion claims
- ANY expression of satisfaction
- ANY positive statement about work state
- Committing, PR creation, task completion
- Moving to next task
- Delegating to agents

**Rule applies to:**
- Exact phrases
- Paraphrases and synonyms
- Implications of success
- ANY communication suggesting completion/correctness

exec
/bin/zsh -lc 'for f in 08-audit/checks/H1.py 08-audit/checks/H2.py 08-audit/checks/I1.py 08-audit/checks/I2.py 08-audit/checks/I3.py 08-audit/checks/I4.py; do nl -ba "$f"; done' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""H1 (CMD): replay metrics. This check reads data/_rehearsal/metrics.jsonl, posts.jsonl and specs.jsonl itself and recomputes: three window rows per post
     2	(for at least 10 posts), the window of each read from its age (24 h, 48 h, 7 d plus 6, 6 and 12 h), the numerator/denominator/source/timezone/window of every
     3	value, 'unavailable' instead of zero, the late first read that does not fill a window, duplicates and disputed conflicts, hold only from a hold field,
     4	the join of every post to its spec, a planted orphan test, and the pipeline's own H1 run."""
     5	import json
     6	import re
     7	from collections import defaultdict
     8	from datetime import datetime, timezone
     9	from zoneinfo import ZoneInfo
    10	
    11	from verify import checklib
    12	
    13	R = "data/_rehearsal"
    14	START = {"24h": 24.0, "48h": 48.0, "7d": 168.0}
    15	TOL = {"24h": 6.0, "48h": 6.0, "7d": 12.0}
    16	VALUES = ("views", "three_sec_hold", "avg_watch_s", "sends", "saves", "follows")
    17	
    18	
    19	def ts(s):
    20	    return datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(timezone.utc)
    21	
    22	
    23	def window_of(age):
    24	    for w, s in START.items():
    25	        if s <= age <= s + TOL[w]:
    26	            return w
    27	    return None
    28	
    29	
    30	def run(ctx):
    31	    parts = []
    32	    mets = ctx.jsonl(f"{R}/metrics.jsonl")
    33	    posts = {p["id"]: p for p in ctx.jsonl(f"{R}/posts.jsonl")}
    34	    specs = ctx.jsonl(f"{R}/specs.jsonl")
    35	    scripts = {s["id"] for s in ctx.jsonl(f"{R}/scripts.jsonl")}
    36	    reads = [m for m in mets if m.get("source") != "missed_window"]
    37	    missed = [m for m in mets if m.get("source") == "missed_window"]
    38	    by = defaultdict(set)
    39	    for m in mets:
    40	        if m.get("window"):
    41	            by[m["post_id"]].add(m["window"])
    42	    full = [p for p in posts if by[p] >= set(START)]
    43	    parts.append(("at least 10 rehearsal posts hold a row for each of 24 h, 48 h and 7 d (a read, or an explicit missed row)", len(full) >= 10 and len(posts) >= 10, f"{len(full)} of {len(posts)} posts have all three"))
    44	    # window recomputed from age
    45	    wrong, late = [], []
    46	    for m in reads:
    47	        p = posts.get(m["post_id"])
    48	        if not p:
    49	            continue
    50	        age = (ts(m["captured_at"]) - ts(p["posted_at"])).total_seconds() / 3600
    51	        w = window_of(age)
    52	        if (m.get("window") or None) != w:
    53	            wrong.append(m["id"])
    54	        if m.get("window") is None:
    55	            late.append((m["post_id"], round(age, 1)))
    56	    parts.append(("every read's window is the one this check computes from capture time minus publication time (24 h, 48 h, 7 d with 6, 6 and 12 h of tolerance); reads outside any window carry none", not wrong and bool(reads), f"{len(reads)} reads; wrong window {wrong[:3]}; no-window reads {late}"))
    57	    # a late first read cannot fill a missed window
    58	    ok_late = True
    59	    for pid, age in late:
    60	        w = [m for m in mets if m["post_id"] == pid and m.get("window")]
    61	        first_missed = [m for m in w if m["source"] == "missed_window"]
    62	        ok_late = ok_late and bool(first_missed)
    63	    parts.append(("a late first read is kept with no window and its post has a missed row for the window it did not fill", bool(late) and bool(missed) and ok_late, f"{len(late)} late reads; {len(missed)} missed rows"))
    64	    # provenance on every value
    65	    bad, nvals, zeros = [], 0, []
    66	    for m in reads:
    67	        meta = (m.get("data") or {}).get("metric_meta", {})
    68	        for k in VALUES:
    69	            mm = meta.get(k) or {}
    70	            if mm.get("status") == "unavailable":
    71	                if m.get(k) is not None or not mm.get("reason"):
    72	                    bad.append(f"{m['id']}.{k} unavailable but has a value or no reason")
    73	                continue
    74	            nvals += 1
    75	            v = m.get(k)
    76	            num, den = (m.get("numerators") or {}).get(k), (m.get("denominators") or {}).get(k)
    77	            try:
    78	                ZoneInfo(m.get("timezone") or "")
    79	                tz = True
    80	            except Exception:
    81	                tz = False
    82	            if v is None or num is None or not den or not mm.get("source") or not tz or not (mm.get("window") or m.get("window") is None) or not mm.get("field"):
    83	                bad.append(f"{m['id']}.{k}")
    84	            elif abs(num / den - v) > 0.01 * max(1.0, abs(v)):
    85	                bad.append(f"{m['id']}.{k} numerator/denominator {num}/{den} != {v}")
    86	            if v == 0 and not num:
    87	                zeros.append(f"{m['id']}.{k}")
    88	    parts.append(("every value keeps numerator, denominator, source, timezone (IANA), window and field, and numerator/denominator reproduces the value", nvals >= 200 and not bad, f"{nvals} values; problems {bad[:3]}"))
    89	    miss_cells = sum(1 for m in reads for k in VALUES if ((m.get('data') or {}).get('metric_meta', {}).get(k) or {}).get('status') == 'unavailable')
    90	    parts.append(("a missing metric reads 'unavailable' with a reason and no value; no zero stands in for a missing read", miss_cells >= 5 and not zeros, f"{miss_cells} unavailable cells; zeros without a count {zeros[:3]}"))
    91	    # hold only from a hold field
    92	    holdbad = []
    93	    for m in reads:
    94	        mm = ((m.get("data") or {}).get("metric_meta") or {}).get("three_sec_hold") or {}
    95	        if m.get("three_sec_hold") is not None and not re.search(r"hold|skip|3s|past", str(mm.get("field", "")), re.I):
    96	            holdbad.append(m["id"])
    97	        if m["source"] in ("tiktok_studio_csv", "youtube_analytics") and m.get("three_sec_hold") is not None:
    98	            holdbad.append(m["id"])
    99	    nh = sum(1 for m in reads if m.get("three_sec_hold") is not None)
   100	    parts.append(("hold is present only when its source field is a hold or skip-rate field; TikTok and YouTube rows have none", nh >= 10 and not holdbad, f"{nh} hold values; bad {holdbad[:3]}"))
   101	    # duplicates and conflicts
   102	    keys = [m.get("idempotency_key") for m in mets]
   103	    dups = len(keys) - len(set(keys))
   104	    grp = defaultdict(list)
   105	    superseded = {k.split(":disputed-by:")[0] for k in keys if k and ":disputed-by:" in k}
   106	    for m in reads:
   107	        if m.get("window") and m["id"] not in superseded:
   108	            grp[(m["post_id"], m["window"], m["source"])].append(m)
   109	    conf = [g for g in grp.values() if len(g) > 1]
   110	    cflag = all(re.search(r"disput", json.dumps(x)) for g in conf for x in g)
   111	    parts.append(("no two stored rows share an idempotency key; a post, window and source with two different readings keeps both, each marked disputed (a marked row supersedes the earlier unmarked version of itself)", dups == 0 and len(conf) >= 1 and cflag, f"duplicate keys {dups}; conflict groups {len(conf)}; all marked {cflag}"))
   112	    # joins
   113	    spec_by_post = {s.get("post_id"): s for s in specs}
   114	    orph = [p for p in posts if p not in spec_by_post or spec_by_post[p].get("script_id") not in scripts]
   115	    orph_m = [m["id"] for m in mets if m["post_id"] not in posts]
   116	    parts.append(("every post joins to a spec and a known script, and every metric row to a post", not orph and not orph_m and len(posts) >= 10, f"{len(posts)} posts, {len(specs)} specs; orphans {orph[:2]}; orphan metrics {orph_m[:2]}"))
   117	    # planted orphan: the same join logic, run on a copy with one spec removed
   118	    sp2 = [s for s in specs if s.get("post_id") != next(iter(posts))]
   119	    sb = {s.get("post_id"): s for s in sp2}
   120	    parts.append(("planted: remove one post's spec and this join check reports that post as an orphan", [p for p in posts if p not in sb] == [next(iter(posts))], ""))
   121	    parts.append(checklib.eng_part(ctx, "engine measure verify --rehearsal prints H1 PASS (the pipeline's own seven checks, including the lift hand calculation)", "measure", "verify", "--rehearsal", expect=r"H1 PASS"))
   122	    parts.append(checklib.tests_part(ctx, "engine test --only measure", "measure", min_tests=15))
   123	    return ctx.all_of(parts)
     1	"""H2 (CMD plus HUMAN): the Monday review and the dashboard. Parses dashboard.html itself: section order, rehearsal figures confined to their own view,
     2	no outside loads; runs every SQL query printed on the page against a private copy of data/engine.sqlite and compares with the printed value (includes the 10
     3	spot-check figures); recomputes live counts and 7 d views from the JSONL rows; parses monday.md for winners, losers, shared fields, one experiment with a stop
     4	rule, three changes and the 'not tuned' line. The person's read-through is the HUMAN half."""
     5	import html
     6	import re
     7	import shutil
     8	import sqlite3
     9	
    10	from verify import checklib
    11	
    12	L = "07-outputs/acceptance-01/learning"
    13	SECS = ["business", "content", "rehearsal", "production", "checks"]
    14	
    15	
    16	def run(ctx):
    17	    parts = []
    18	    t = ctx.text(f"{L}/dashboard.html")
    19	    pos = {s: t.find(f'id="{s}"') for s in SECS}
    20	    parts.append(("dashboard.html has its five sections in this order: business measures, content learning, rehearsal view, production counts, checks", all(v > 0 for v in pos.values()) and [pos[s] for s in SECS] == sorted(pos.values()), str(pos)))
    21	    biz = t[pos["business"]:pos["content"]] if pos["business"] > 0 else ""
    22	    want = ["Paid pilots", "Accepted work", "Cash collected", "Booked calls"]
    23	    parts.append(("the business section carries paid pilots, accepted work, cash, booked calls and the citation count, and comes before every asset count", all(w in biz for w in want) and bool(re.search(r"citation|cited", t[pos["business"]:pos["rehearsal"]], re.I)) and pos["business"] < pos["production"], ""))
    24	    reh_ids = [i for i in re.findall(r'data-figure="([^"]+)"', t) if i.startswith(("views7d:", "reh_"))]
    25	    rs, re_ = pos["rehearsal"], pos["production"]
    26	    outside = [i for i in reh_ids if not (rs < t.find(f'data-figure="{i}"') < re_)]
    27	    parts.append(("every rehearsal figure sits inside the rehearsal view, which is labelled internal rehearsal", len(reh_ids) >= 10 and not outside and "internal_rehearsal" in t[rs:re_] + t[rs - 300:rs], f"{len(reh_ids)} rehearsal figures; outside {outside[:3]}"))
    28	    ext = re.findall(r"""(?:src|href|action)=["'](?!#|data:)[^"']+""", t) + re.findall(r"@import|url\((?!['\"]?data:)", t)
    29	    parts.append(("dashboard.html loads nothing from outside (no src, href, action, import or url that is not # or data:)", len(t) > 1000 and not ext, f"{ext[:3]}"))
    30	    # SQL on the page, run here
    31	    rows = re.findall(r'<tr><td class="v">([^<]+)</td><td>(.*?)</td><td class="v">([^<]+)</td><td>(.*?)</td></tr>', t, re.S)
    32	    vals = dict(re.findall(r'data-figure="([^"]+)" data-value="([^"]*)"', t))
    33	    tmp = checklib.tempdir("h2-")
    34	    mism, nq = [], 0
    35	    try:
    36	        shutil.copy(ctx.path("data/engine.sqlite"), tmp / "e.sqlite")
    37	        con = sqlite3.connect(str(tmp / "e.sqlite"))
    38	        for fid, _, _, chk in rows:
    39	            m = re.search(r"<pre>(.*?)</pre>", chk, re.S)
    40	            if not m:
    41	                continue
    42	            nq += 1
    43	            try:
    44	                r = con.execute(html.unescape(m.group(1))).fetchall()
    45	                v = r[0][0] if r else None
    46	                ok = abs(float(vals.get(fid)) - float(v)) <= 1e-6 * max(1.0, abs(float(v)))
    47	            except Exception as e:
    48	                ok = False
    49	                v = f"error {str(e)[:40]}"
    50	            if not ok:
    51	                mism.append(f"{fid}: page {vals.get(fid)} sql {v}")
    52	        con.close()
    53	    finally:
    54	        checklib.rmtree(tmp)
    55	    parts.append(("every figure whose SQL the page prints (50, which includes any 10 a spot check could pick) equals that SQL run here on a copy of data/engine.sqlite", nq >= 40 and not mism, f"{nq} queries run; mismatches {mism[:3]}"))
    56	    # independent recompute from the JSONL rows
    57	    assets = len(ctx.jsonl("data/assets.jsonl"))
    58	    shown = vals.get("prod_assets")
    59	    mets = [m for m in ctx.jsonl("data/_rehearsal/metrics.jsonl") if m.get("window") == "7d" and m.get("source") != "missed_window" and not json_disputed(m)]
    60	    bad_v = []
    61	    for fid, v in vals.items():
    62	        if fid.startswith("views7d:"):
    63	            pid = fid.split(":", 1)[1]
    64	            mm = [m for m in mets if m["post_id"] == pid and m.get("views") is not None]
    65	            if len(mm) != 1 or str(mm[0]["views"]) != str(v).replace(",", "").split(".")[0]:
    66	                bad_v.append(fid)
    67	    n7 = sum(1 for f in vals if f.startswith("views7d:"))
    68	    parts.append(("the 7 d view counts on the page equal the values recomputed here from the rehearsal metrics rows, and the production asset count equals the rows of data/assets.jsonl", n7 >= 10 and not bad_v and str(shown) == str(assets), f"{n7} view figures; wrong {bad_v[:3]}; assets on page {shown}, in data {assets}"))
    69	    # monday.md
    70	    md = ctx.text(f"{L}/monday.md")
    71	    win = md.split("## Winners", 1)[-1].split("\n## ", 1)[0] if "## Winners" in md else ""
    72	    los = md.split("## Losers", 1)[-1].split("\n## ", 1)[0] if "## Losers" in md else ""
    73	    nw = len(re.findall(r"^\| pst_", win, re.M))
    74	    nl = len(re.findall(r"^\| pst_", los, re.M))
    75	    exp = md.split("## One experiment", 1)[-1].split("\n## ", 1)[0] if "## One experiment" in md else ""
    76	    chg = md.split("## Three proposed changes", 1)[-1].split("\n## ", 1)[0] if "## Three proposed changes" in md else ""
    77	    npost = len(ctx.jsonl("data/_rehearsal/posts.jsonl"))
    78	    parts.append(("monday.md lists winners and losers (each with a shared-fields line), exactly one experiment with a stop rule and a variable, three numbered changes with evidence, and 'not tuned' because fewer than 30 posts exist", nw >= 1 and nl >= 1 and "Shared by every winner" in md and "Shared by every loser" in md
    79	                  and len(re.findall(r"\*\*Variable:\*\*", exp)) == 1 and re.search(r"\*\*Stop rule:\*\*\s*\S.{30,}", exp) is not None and re.findall(r"^(\d+)\. ", chg, re.M) == ["1", "2", "3"] and "Evidence:" in chg and "not tuned" in md and npost < 30,
    80	                  f"{nw} winners, {nl} losers; {npost} posts; changes {re.findall(r'^(.)[.] ', chg, re.M)}"))
    81	    parts.append(("monday.md is marked as an internal rehearsal and applies nothing (a person decides; no change is marked applied)", "INTERNAL REHEARSAL" in md and "None is applied" in md, ""))
    82	    rec = ctx.json(f"{L}/checks/H2.json", {}) or {}
    83	    parts.append(("the recorded learn verify result lists no failed check", rec.get("id") == "H2" and not rec.get("failed") and rec.get("ok") is not False, f"failed {rec.get('failed')}"))
    84	    parts.append(checklib.tests_part(ctx, "engine test --only learn", "learn", min_tests=15))
    85	    pend = []
    86	    hh = ctx.text(f"{L}/human-H2.md")
    87	    if re.search(r"reviewer:\s*_{3,}", hh) or not hh:
    88	        pend.append("a named person reads dashboard.html and monday.md and answers the four questions in human-H2.md, then replies `approve <digest>` in the Slack #agent-inbox thread of the Monday card")
    89	    return checklib.human(ctx, parts, record_ids=("H2-monday-read",), pending_extra=pend, who="Devin")
    90	
    91	
    92	def json_disputed(m):
    93	    return "disputed" in str(m.get("data", {}).get("disputed", "")).lower() or m.get("data", {}).get("disputed") is True
     1	"""I1 (CMD): judge calibration. Re-derives from the stored means: for each of the six asset types 3 anchors and 3 slop controls, each active judge ranks every anchor
     2	above every slop control, a judge counts only after its last three runs under its current fingerprint were all valid, at least three families are active, every
     3	dropped judge is logged, each judge's modality probe shows a real answer, the blind packs carry no model/vendor/QC names (own scan of every judge folder), the
     4	key stays sealed until every ballot has a lock row, and the judge pipeline's tamper tests (removed ballot, changed candidate) pass."""
     5	import json
     6	import re
     7	
     8	from verify import checklib
     9	
    10	J = "04-agents/judges"
    11	TYPES = ["video", "still", "script", "email", "aeo", "digest"]
    12	BANNED = re.compile(r"\b(?:opus|sonnet|haiku|claude|anthropic|gpt|chatgpt|openai|codex|gemini|carbon|grok|xai|deepseek|astra|jev|typesafe)\b|\bqc\.json\b|\bsystem prompt\b", re.I)
    13	
    14	
    15	def run(ctx):
    16	    parts = []
    17	    judges = (ctx.json(f"{J}/judges.json", {}) or {}).get("judges", {})
    18	    drop = ctx.jsonl("08-audit/judge-runs/dropped.jsonl")
    19	    for t in TYPES:
    20	        an = (ctx.json(f"{J}/{t}/anchors.json", {}) or {}).get("anchors", [])
    21	        sl = (ctx.json(f"{J}/{t}/slop/slop.json", {}) or {}).get("controls", [])
    22	        cal = ctx.json(f"{J}/{t}/calibration.json", {}) or {}
    23	        hist = ctx.jsonl(f"{J}/{t}/calibration-history.jsonl")
    24	        active, fam, why = [], set(), []
    25	        for j, v in (cal.get("judges") or {}).items():
    26	            am, sm = v.get("anchor_means") or {}, v.get("slop_means") or {}
    27	            ranks = len(am) >= 3 and len(sm) >= 3 and min(am.values()) > max(sm.values())
    28	            runs = [h for h in hist if h.get("judge") == j and h.get("fingerprint") == {k: judges.get(j, {}).get(k) for k in ("backend", "family", "model")}][-3:]
    29	            stable = len(runs) == 3 and all(h.get("valid") for h in runs)
    30	            if ranks and stable and v.get("valid"):
    31	                active.append(j)
    32	                fam.add(judges[j]["family"])
    33	            else:
    34	                logged = any(d.get("judge") == j and d.get("type") == t for d in drop)
    35	                why.append(f"{j} {'ranks' if ranks else 'does not rank'}, last three runs {'valid' if stable else 'not all valid'}, {'dropped and logged' if logged else 'NOT logged'}")
    36	                if not logged and not (ranks and stable):
    37	                    active.append(None)
    38	        ok = len(an) >= 3 and len(sl) >= 3 and len(fam) >= 3 and None not in active and sorted(x for x in active if x) == sorted(cal.get("active", []))
    39	        parts.append((f"{t}: 3 anchors and 3 slop controls; the active judges are those this check re-derives (every anchor mean above every slop mean, last three runs valid under the current model); at least three families; every dropped judge logged",
    40	                      ok, f"{len(an)} anchors, {len(sl)} slop; active {[x for x in active if x]} in {sorted(fam)}; {'; '.join(why)}"))
    41	    mod = ctx.json(f"{J}/modality.json", {}) or {}
    42	    bad = []
    43	    for j, v in (mod.get("judges") or {}).items():
    44	        for m in ("text", "frames", "video"):
    45	            r = v.get(m) or {}
    46	            if not r.get("attempted") or (r.get("accepted") and (not r.get("expected") or r.get("expected") not in str(r.get("reply_excerpt", "")))):
    47	                bad.append(f"{j}/{m}")
    48	            if not r.get("accepted") and not r.get("error") and not r.get("saw_decoy_only"):
    49	                bad.append(f"{j}/{m} refused with no reason")
    50	    parts.append(("every judge's accepted modality (text, frames, video) was attempted and, where accepted, the reply holds the random code word of that attempt", set(mod.get("judges", {})) == set(judges) and not bad, f"{len(mod.get('judges', {}))} judges; problems {bad[:3]}"))
    51	    # blind pack lint, own scan
    52	    hits, nfiles = [], 0
    53	    for pack in sorted(ctx.path("08-audit/acceptance-01/blind").glob("*/*/pack/judges")):
    54	        for f in pack.rglob("*"):
    55	            if f.is_file() and f.suffix in (".txt", ".md", ".vtt", ".json", ".html"):
    56	                nfiles += 1
    57	                m = BANNED.search(f.read_text(errors="ignore"))
    58	                if m:
    59	                    hits.append(f"{f.relative_to(ctx.root)} '{m.group(0)}'")
    60	    parts.append(("no judge folder of any blind pack holds a model, vendor, QC or prompt name (this check's own scan of every text file)", nfiles >= 20 and not hits, f"{nfiles} files scanned; hits {hits[:3]}"))
    61	    # sealed key
    62	    unsealed = []
    63	    for pack in sorted(ctx.path("08-audit/acceptance-01/blind").glob("*/*/pack")):
    64	        led = [json.loads(l) for l in pack.joinpath("ledger.jsonl").read_text().splitlines() if l.strip()] if pack.joinpath("ledger.jsonl").exists() else []
    65	        locks = {r.get("data", {}).get("judge") for r in led if r.get("event") == "lock"}
    66	        exp = {e["judge"] for r in led if r.get("event") == "init" for e in r.get("data", {}).get("expected", [])}
    67	        if (pack / "sealed" / "key.opened.json").exists() and not (exp and exp <= locks):
    68	            unsealed.append(str(pack.relative_to(ctx.root)))
    69	    parts.append(("no pack's key was opened before every expected judge had a lock row in its ledger", not unsealed, f"opened early {unsealed[:2]}"))
    70	    parts.append(checklib.eng_part(ctx, "engine judge routing exits 0", "judge", "routing"))
    71	    parts.append(checklib.tests_part(ctx, "engine test --only judge (includes: removing one ballot fails, changing the candidate file fails, a tampered key fails, a forged ballot fails)", "judge", min_tests=40))
    72	    return ctx.all_of(parts)
     1	"""I2 (PANEL): every required example (04-agents/judges/required-examples.json: script, email x2, aeo, digest, still x2, video x2) has a newest blind verdict
     2	that this check recomputes from each judge's raw numbers: mean 4.4 or more, every dimension 4.0 or more, candidate strictly above the matched comparison and every
     3	slop control, three families. A tie, a missing score or a missing verdict fails. Each ballot cites every dimension and one observation from the last third."""
     4	import json
     5	import re
     6	
     7	from verify import checklib
     8	
     9	B = "08-audit/acceptance-01/blind"
    10	
    11	
    12	def verdict_ok(v):
    13	    bad, fam = [], set()
    14	    for jn, j in (v.get("judges") or {}).items():
    15	        m, dims, roles = j.get("candidate_mean"), j.get("candidate_dimensions") or {}, j.get("scores_by_role") or {}
    16	        others = [x for r, x in roles.items() if r != "candidate"]
    17	        if m is not None and dims and len(dims) >= 6 and m >= 4.4 and all(x >= 4.0 for x in dims.values()) and others and len(others) >= 4 and roles.get("candidate") is not None and roles["candidate"] > max(others):
    18	            fam.add(j.get("family"))
    19	        else:
    20	            bad.append(f"{jn}")
    21	    return not bad and len(fam) >= 3, bad, fam
    22	
    23	
    24	def run(ctx):
    25	    parts = []
    26	    req = (ctx.json("04-agents/judges/required-examples.json", {}) or {}).get("required", {})
    27	    summ = ctx.json(f"{B}/summary.json", {}) or {}
    28	    for kind, ids in req.items():
    29	        for ex in ids:
    30	            vs = []
    31	            for p in ctx.path(f"{B}/{kind}").glob("*/verdict.json") if ctx.path(f"{B}/{kind}").is_dir() else []:
    32	                sub = p.parent.name
    33	                if re.fullmatch(re.escape(ex) + r"(?:-r\d+)?", sub):
    34	                    vs.append((sub, ctx.json(ctx.rel(p), {}) or {}, p))
    35	            vs.sort(key=lambda x: x[1].get("checked_at", ""))
    36	            if not vs:
    37	                parts.append((f"{kind}/{ex}: newest blind verdict passes (mean 4.4+, dimensions 4.0+, candidate above comparison and all three slop controls, three families)", False, "no verdict.json: not judged yet"))
    38	                continue
    39	            sub, v, p = vs[-1]
    40	            ok, bad, fam = verdict_ok(v)
    41	            ballots = list((p.parent / "pack" / "ballots").glob("*.json")) if (p.parent / "pack" / "ballots").is_dir() else []
    42	            cite_bad = []
    43	            for b in ballots:
    44	                bj = json.loads(b.read_text())
    45	                for lab, it in (bj.get("items") or {}).items():
    46	                    if not it.get("last_third") and not it.get("last_third_at"):
    47	                        cite_bad.append(f"{b.stem}/{lab} no last-third observation")
    48	                    for d, c in (it.get("cites") or {}).items():
    49	                        if not c.get("at") or not c.get("note"):
    50	                            cite_bad.append(f"{b.stem}/{lab}/{d}")
    51	            parts.append((f"{kind}/{ex}: newest blind verdict passes (mean 4.4+, dimensions 4.0+, candidate above comparison and all three slop controls, three families) and every ballot cites each dimension plus one last-third observation",
    52	                          ok and not cite_bad and bool(ballots) and v.get("candidate_sha256"), f"{sub}: judges failing {bad}; families passing {sorted(f for f in fam if f)}; citation gaps {cite_bad[:2]}; ballots {len(ballots)}"))
    53	    parts.append(("summary.json agrees: i2_all_types_pass is true", summ.get("i2_all_types_pass") is True, f"recorded {summ.get('i2_all_types_pass')}"))
    54	    return ctx.all_of(parts)
     1	"""I3 (HUMAN): a person's 'would post as is' record for each example type. The machine half checks that the four records exist with the right people and
     2	bytes, that the film, pages and emails the person must judge exist, and runs a forgery test on the record verifier: a genuine-shaped reply is accepted
     3	(control) and a bot reply, an unknown user, the wrong person, a wrong digest, an edited message and changed bytes are each refused. The records themselves are the human half."""
     4	from verify import checklib, decisions
     5	from _lib.hashing import sha256_bytes
     6	
     7	O = "07-outputs/acceptance-01"
     8	
     9	
    10	def run(ctx):
    11	    parts = []
    12	    recs = {r["id"]: r for r in decisions.RECORDS}
    13	    need = {"I3-video-devin": {"devin"}, "I3-video-second": {"alex", "meagan"}, "I3-aeo": {"meagan"}, "I3-email": {"devin"}}
    14	    miss = [i for i, w in need.items() if i not in recs or set(recs[i]["who"]) != w]
    15	    parts.append(("the four I3 records exist for the right people: video by Devin and one of Alex or Meagan, AEO by Meagan, email by Devin", not miss, f"missing or wrong people {miss}"))
    16	    gone = [f for i in need for f in recs.get(i, {}).get("files", []) if not ctx.exists(f)]
    17	    parts.append(("every file a person must judge exists: the Day 1 film, the product film, the AEO pages note and the email note", not gone, f"missing {sorted(set(gone))}"))
    18	    root = ctx.root
    19	    spec = recs["I3-video-devin"]
    20	    digest = decisions.digest_for(root, spec)
    21	    from gate import identity
    22	    people = identity.load(root)
    23	    devin = next(p for p in people["people"] if p["id"] == "devin")["slack_user_id"]
    24	    ts = "1700000001.000100"
    25	
    26	    def row(rec_id, rec, **ev):
    27	        d = decisions.digest_for(root, rec)
    28	        return {"kind": "recorded", "id": rec_id, "rubric": rec["rubric"], "digest": d, "person": ev.pop("person", "devin"),
    29	                "evidence": {"carrier": "slack_thread", "channel": decisions.CHANNEL, "thread_ts": "1700000000.000100", "ts": ts, "user": ev.pop("uid", devin),
    30	                             "text_sha256": sha256_bytes(ev.pop("signed", f"approve {d}").encode())}}
    31	
    32	    def reader(**over):
    33	        msg = {"ts": ts, "user": devin, "text": f"approve {digest}", "type": "message"}
    34	        msg.update(over)
    35	        return lambda ch, th: [msg]
    36	
    37	    cases = {
    38	        "control: a genuine-shaped human reply from Devin is accepted": (decisions.verify_row(root, row("I3-video-devin", spec), reader(), people)[0] is True),
    39	        "a bot reply (bot_id set) is refused": (decisions.verify_row(root, row("I3-video-devin", spec), reader(bot_id="B0X", subtype="bot_message"), people)[0] is False),
    40	        "an unknown user is refused": (decisions.verify_row(root, row("I3-video-devin", spec, uid="U0FORGED00"), reader(user="U0FORGED00"), people)[0] is False),
    41	        "a wrong digest is refused": (decisions.verify_row(root, row("I3-video-devin", spec), reader(text="approve 000000000000"), people)[0] is False),
    42	        "an edited message is refused": (decisions.verify_row(root, row("I3-video-devin", spec), reader(edited={"user": devin, "ts": ts}), people)[0] is False),
    43	        "Devin cannot sign a record only Meagan may make": (decisions.verify_row(root, row("I3-aeo", recs["I3-aeo"], person="devin"), reader(text=f"approve {decisions.digest_for(root, recs['I3-aeo'])}"), people)[0] is False),
    44	        "a record with the wrong bytes (stale digest) is refused": (decisions.verify_row(root, dict(row("I3-video-devin", spec), digest="deadbeef0000"), reader(), people)[0] is False),
    45	        "an empty thread (message deleted) is refused": (decisions.verify_row(root, row("I3-video-devin", spec), lambda ch, th: [], people)[0] is False),
    46	    }
    47	    parts.append(("forgery test on the record verifier: " + "; ".join(cases), all(cases.values()), "; ".join(f"{k.split(':')[0][:30]}={v}" for k, v in cases.items() if not v) or "all eight behave as required"))
    48	    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b3 (a model cannot write a human record: bots, typed names, screenshots refused)", "08-audit/gate-tests/b3", min_tests=10))
    49	    return checklib.human(ctx, parts, record_ids=tuple(need), who="Devin and Alex or Meagan; Meagan for AEO")
     1	"""I4 (ASTRA): an independent scorer read the evidence and scored the rubric. This check reads Astra's scorecard data block and
     2	its transcripts, tests that the scorecard is not stale (the outputs digest and the rubric SHA-256 equal what is on disk now),
     3	that each of its eight sections was a complete read-only gpt-6-astra session that never touched a verifier output, then
     4	compares Astra's total with the code's total over the other 98 points, row by row. It runs after every other check and writes
     5	the comparison with a reason for every difference to checks/I4-comparison.md."""
     6	import json
     7	
     8	from verify import astra, index as idx, runner
     9	from _lib.hashing import sha256_file
    10	
    11	
    12	def run(ctx):
    13	    parts = []
    14	    root = ctx.root
    15	    data = astra.read(root)
    16	    parts.append(("08-audit/acceptance-01/astra-scorecard.md exists and has a readable data block", bool(data) and data.get("schema") == "astra-v1" and data.get("model") == "gpt-6-astra", f"model {(data or {}).get('model')}"))
    17	    if not data:
    18	        return ctx.all_of(parts)
    19	    now_o = idx.digest_of_outputs(root)
    20	    now_r = sha256_file(root / "01-plan" / "RUBRIC.md")
    21	    parts.append(("the scorecard is not stale: its outputs digest and its rubric SHA-256 equal the files on disk now (a scorecard made for other bytes fails)", data.get("o_digest") == now_o and data.get("rubric_sha256") == now_r,
    22	                  f"outputs digest {'equal' if data.get('o_digest') == now_o else 'DIFFERENT'}; rubric {'equal' if data.get('rubric_sha256') == now_r else 'DIFFERENT'}"))
    23	    tx = data.get("transcripts", {})
    24	    bad = [k for k, t in tx.items() if not (t.get("model_ok") and t.get("read_only") and not t.get("touched_verifier_output") and t.get("exit") == 0)]
    25	    hashed = [k for k, t in tx.items() if not (root / t.get("path", "x")).is_file() or sha256_file(root / t["path"]) != t.get("sha256")]
    26	    parts.append(("all 8 Astra sections are complete sessions: model gpt-6-astra, read-only sandbox, exit 0, no command touched score.json, scorecard.md or the checks folder, and each transcript hashes as recorded",
    27	                  len(tx) == len(astra.SECTIONS) and not bad and not hashed and not data.get("missing") and not data.get("problems"), f"{len(tx)} sections; bad {bad}; changed {hashed}; missing rows {data.get('missing')}; problems {data.get('problems')}"))
    28	    rows = [r for r in getattr(ctx.shared, "rows", [])]
    29	    cmp = astra.compare(ctx.shared.results, data, rows)
    30	    gap = abs(cmp["code"] - cmp["astra"])
    31	    parts.append(("Astra's total is within 2 points of the code total over the same 98 points", cmp["rows"] >= 45 and gap <= 2, f"code {cmp['code']}, Astra {cmp['astra']}, gap {gap}, {cmp['rows']} rows"))
    32	    parts.append(("every row where the two disagree carries a reason from the code record and Astra's own reason (written to checks/I4-comparison.md)", not cmp["unexplained"], f"{len(cmp['differences'])} differences; unexplained {cmp['unexplained']}"))
    33	    parts.append(("no criterion Astra marks failed is marked passed by code", not cmp["violations"], f"{cmp['violations'][:4]}"))
    34	    # the Astra total in the scorecard equals the sum of its own row statuses
    35	    sum_rows = sum(r.weight for r in rows if r.kind == "row" and r.id != astra.SELF and (data.get("rows", {}).get(r.id) or {}).get("status") == "pass")
    36	    parts.append(("Astra's stated total equals the sum of the weights of the rows it marked pass (this check's own sum)", sum_rows == data.get("earned_excluding_I4"), f"sum {sum_rows}; stated {data.get('earned_excluding_I4')}"))
    37	    # planted: the comparison catches a code pass over an Astra fail and a gap over 2
    38	    fake_rows = [type("R", (), {"id": "Z1", "weight": 5, "kind": "row"})(), type("R", (), {"id": "Z2", "weight": 5, "kind": "row"})()]
    39	    pl = astra.compare({"Z1": {"passed": True, "points": 5}, "Z2": {"passed": False, "points": 0, "blocker": "x"}}, {"rows": {"Z1": {"status": "fail", "reason": "r"}, "Z2": {"status": "pass", "reason": "r"}}}, fake_rows)
    40	    parts.append(("planted: a code pass over an Astra fail is flagged as a violation, and the gap of 0 versus 5 shows as a difference", pl["violations"] == ["Z1: code passed, Astra said fail"] and len(pl["differences"]) == 2, str(pl["violations"])))
    41	    # write the comparison
    42	    lines = ["# Code score against Astra", "", f"Code {cmp['code']}, Astra {cmp['astra']} (over the 98 points that exclude I4). Gap {gap}.", "",
    43	             "| ID | Code pts | Astra pts | Why the code row is not the same | Astra's reason |", "|---|---|---|---|---|"]
    44	    for d in cmp["differences"]:
    45	        lines.append(f"| {d['id']} | {d['code_points']} | {d['astra_points']} | {d['why_code'].replace('|', '/')} | {d['why_astra'].replace('|', '/')} |")
    46	    if not cmp["differences"]:
    47	        lines.append("| none | | | | |")
    48	    (ctx.A / "checks").mkdir(parents=True, exist_ok=True)
    49	    (ctx.A / "checks" / "I4-comparison.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    50	    return ctx.all_of(parts)

exec
/bin/zsh -lc 'git config --get remote.origin.url && git status --short && git rev-parse HEAD && nl -ba 01-plan/RUBRIC.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
161dc06e62c2d6b2ae1840f87a5385e1daca253d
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

codex
I’m using the Karpathy review guidelines to keep findings tied to specific inputs and code paths. I’ll reproduce suspected scoring errors in isolation so the acceptance outputs stay untouched.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 08-audit/checks/H1.py && nl -ba 08-audit/checks/H2.py && nl -ba 08-audit/checks/I1.py && nl -ba 08-audit/checks/I2.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""H1 (CMD): replay metrics. This check reads data/_rehearsal/metrics.jsonl, posts.jsonl and specs.jsonl itself and recomputes: three window rows per post
     2	(for at least 10 posts), the window of each read from its age (24 h, 48 h, 7 d plus 6, 6 and 12 h), the numerator/denominator/source/timezone/window of every
     3	value, 'unavailable' instead of zero, the late first read that does not fill a window, duplicates and disputed conflicts, hold only from a hold field,
     4	the join of every post to its spec, a planted orphan test, and the pipeline's own H1 run."""
     5	import json
     6	import re
     7	from collections import defaultdict
     8	from datetime import datetime, timezone
     9	from zoneinfo import ZoneInfo
    10	
    11	from verify import checklib
    12	
    13	R = "data/_rehearsal"
    14	START = {"24h": 24.0, "48h": 48.0, "7d": 168.0}
    15	TOL = {"24h": 6.0, "48h": 6.0, "7d": 12.0}
    16	VALUES = ("views", "three_sec_hold", "avg_watch_s", "sends", "saves", "follows")
    17	
    18	
    19	def ts(s):
    20	    return datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(timezone.utc)
    21	
    22	
    23	def window_of(age):
    24	    for w, s in START.items():
    25	        if s <= age <= s + TOL[w]:
    26	            return w
    27	    return None
    28	
    29	
    30	def run(ctx):
    31	    parts = []
    32	    mets = ctx.jsonl(f"{R}/metrics.jsonl")
    33	    posts = {p["id"]: p for p in ctx.jsonl(f"{R}/posts.jsonl")}
    34	    specs = ctx.jsonl(f"{R}/specs.jsonl")
    35	    scripts = {s["id"] for s in ctx.jsonl(f"{R}/scripts.jsonl")}
    36	    reads = [m for m in mets if m.get("source") != "missed_window"]
    37	    missed = [m for m in mets if m.get("source") == "missed_window"]
    38	    by = defaultdict(set)
    39	    for m in mets:
    40	        if m.get("window"):
    41	            by[m["post_id"]].add(m["window"])
    42	    full = [p for p in posts if by[p] >= set(START)]
    43	    parts.append(("at least 10 rehearsal posts hold a row for each of 24 h, 48 h and 7 d (a read, or an explicit missed row)", len(full) >= 10 and len(posts) >= 10, f"{len(full)} of {len(posts)} posts have all three"))
    44	    # window recomputed from age
    45	    wrong, late = [], []
    46	    for m in reads:
    47	        p = posts.get(m["post_id"])
    48	        if not p:
    49	            continue
    50	        age = (ts(m["captured_at"]) - ts(p["posted_at"])).total_seconds() / 3600
    51	        w = window_of(age)
    52	        if (m.get("window") or None) != w:
    53	            wrong.append(m["id"])
    54	        if m.get("window") is None:
    55	            late.append((m["post_id"], round(age, 1)))
    56	    parts.append(("every read's window is the one this check computes from capture time minus publication time (24 h, 48 h, 7 d with 6, 6 and 12 h of tolerance); reads outside any window carry none", not wrong and bool(reads), f"{len(reads)} reads; wrong window {wrong[:3]}; no-window reads {late}"))
    57	    # a late first read cannot fill a missed window
    58	    ok_late = True
    59	    for pid, age in late:
    60	        w = [m for m in mets if m["post_id"] == pid and m.get("window")]
    61	        first_missed = [m for m in w if m["source"] == "missed_window"]
    62	        ok_late = ok_late and bool(first_missed)
    63	    parts.append(("a late first read is kept with no window and its post has a missed row for the window it did not fill", bool(late) and bool(missed) and ok_late, f"{len(late)} late reads; {len(missed)} missed rows"))
    64	    # provenance on every value
    65	    bad, nvals, zeros = [], 0, []
    66	    for m in reads:
    67	        meta = (m.get("data") or {}).get("metric_meta", {})
    68	        for k in VALUES:
    69	            mm = meta.get(k) or {}
    70	            if mm.get("status") == "unavailable":
    71	                if m.get(k) is not None or not mm.get("reason"):
    72	                    bad.append(f"{m['id']}.{k} unavailable but has a value or no reason")
    73	                continue
    74	            nvals += 1
    75	            v = m.get(k)
    76	            num, den = (m.get("numerators") or {}).get(k), (m.get("denominators") or {}).get(k)
    77	            try:
    78	                ZoneInfo(m.get("timezone") or "")
    79	                tz = True
    80	            except Exception:
    81	                tz = False
    82	            if v is None or num is None or not den or not mm.get("source") or not tz or not (mm.get("window") or m.get("window") is None) or not mm.get("field"):
    83	                bad.append(f"{m['id']}.{k}")
    84	            elif abs(num / den - v) > 0.01 * max(1.0, abs(v)):
    85	                bad.append(f"{m['id']}.{k} numerator/denominator {num}/{den} != {v}")
    86	            if v == 0 and not num:
    87	                zeros.append(f"{m['id']}.{k}")
    88	    parts.append(("every value keeps numerator, denominator, source, timezone (IANA), window and field, and numerator/denominator reproduces the value", nvals >= 200 and not bad, f"{nvals} values; problems {bad[:3]}"))
    89	    miss_cells = sum(1 for m in reads for k in VALUES if ((m.get('data') or {}).get('metric_meta', {}).get(k) or {}).get('status') == 'unavailable')
    90	    parts.append(("a missing metric reads 'unavailable' with a reason and no value; no zero stands in for a missing read", miss_cells >= 5 and not zeros, f"{miss_cells} unavailable cells; zeros without a count {zeros[:3]}"))
    91	    # hold only from a hold field
    92	    holdbad = []
    93	    for m in reads:
    94	        mm = ((m.get("data") or {}).get("metric_meta") or {}).get("three_sec_hold") or {}
    95	        if m.get("three_sec_hold") is not None and not re.search(r"hold|skip|3s|past", str(mm.get("field", "")), re.I):
    96	            holdbad.append(m["id"])
    97	        if m["source"] in ("tiktok_studio_csv", "youtube_analytics") and m.get("three_sec_hold") is not None:
    98	            holdbad.append(m["id"])
    99	    nh = sum(1 for m in reads if m.get("three_sec_hold") is not None)
   100	    parts.append(("hold is present only when its source field is a hold or skip-rate field; TikTok and YouTube rows have none", nh >= 10 and not holdbad, f"{nh} hold values; bad {holdbad[:3]}"))
   101	    # duplicates and conflicts
   102	    keys = [m.get("idempotency_key") for m in mets]
   103	    dups = len(keys) - len(set(keys))
   104	    grp = defaultdict(list)
   105	    superseded = {k.split(":disputed-by:")[0] for k in keys if k and ":disputed-by:" in k}
   106	    for m in reads:
   107	        if m.get("window") and m["id"] not in superseded:
   108	            grp[(m["post_id"], m["window"], m["source"])].append(m)
   109	    conf = [g for g in grp.values() if len(g) > 1]
   110	    cflag = all(re.search(r"disput", json.dumps(x)) for g in conf for x in g)
   111	    parts.append(("no two stored rows share an idempotency key; a post, window and source with two different readings keeps both, each marked disputed (a marked row supersedes the earlier unmarked version of itself)", dups == 0 and len(conf) >= 1 and cflag, f"duplicate keys {dups}; conflict groups {len(conf)}; all marked {cflag}"))
   112	    # joins
   113	    spec_by_post = {s.get("post_id"): s for s in specs}
   114	    orph = [p for p in posts if p not in spec_by_post or spec_by_post[p].get("script_id") not in scripts]
   115	    orph_m = [m["id"] for m in mets if m["post_id"] not in posts]
   116	    parts.append(("every post joins to a spec and a known script, and every metric row to a post", not orph and not orph_m and len(posts) >= 10, f"{len(posts)} posts, {len(specs)} specs; orphans {orph[:2]}; orphan metrics {orph_m[:2]}"))
   117	    # planted orphan: the same join logic, run on a copy with one spec removed
   118	    sp2 = [s for s in specs if s.get("post_id") != next(iter(posts))]
   119	    sb = {s.get("post_id"): s for s in sp2}
   120	    parts.append(("planted: remove one post's spec and this join check reports that post as an orphan", [p for p in posts if p not in sb] == [next(iter(posts))], ""))
   121	    parts.append(checklib.eng_part(ctx, "engine measure verify --rehearsal prints H1 PASS (the pipeline's own seven checks, including the lift hand calculation)", "measure", "verify", "--rehearsal", expect=r"H1 PASS"))
   122	    parts.append(checklib.tests_part(ctx, "engine test --only measure", "measure", min_tests=15))
   123	    return ctx.all_of(parts)
     1	"""H2 (CMD plus HUMAN): the Monday review and the dashboard. Parses dashboard.html itself: section order, rehearsal figures confined to their own view,
     2	no outside loads; runs every SQL query printed on the page against a private copy of data/engine.sqlite and compares with the printed value (includes the 10
     3	spot-check figures); recomputes live counts and 7 d views from the JSONL rows; parses monday.md for winners, losers, shared fields, one experiment with a stop
     4	rule, three changes and the 'not tuned' line. The person's read-through is the HUMAN half."""
     5	import html
     6	import re
     7	import shutil
     8	import sqlite3
     9	
    10	from verify import checklib
    11	
    12	L = "07-outputs/acceptance-01/learning"
    13	SECS = ["business", "content", "rehearsal", "production", "checks"]
    14	
    15	
    16	def run(ctx):
    17	    parts = []
    18	    t = ctx.text(f"{L}/dashboard.html")
    19	    pos = {s: t.find(f'id="{s}"') for s in SECS}
    20	    parts.append(("dashboard.html has its five sections in this order: business measures, content learning, rehearsal view, production counts, checks", all(v > 0 for v in pos.values()) and [pos[s] for s in SECS] == sorted(pos.values()), str(pos)))
    21	    biz = t[pos["business"]:pos["content"]] if pos["business"] > 0 else ""
    22	    want = ["Paid pilots", "Accepted work", "Cash collected", "Booked calls"]
    23	    parts.append(("the business section carries paid pilots, accepted work, cash, booked calls and the citation count, and comes before every asset count", all(w in biz for w in want) and bool(re.search(r"citation|cited", t[pos["business"]:pos["rehearsal"]], re.I)) and pos["business"] < pos["production"], ""))
    24	    reh_ids = [i for i in re.findall(r'data-figure="([^"]+)"', t) if i.startswith(("views7d:", "reh_"))]
    25	    rs, re_ = pos["rehearsal"], pos["production"]
    26	    outside = [i for i in reh_ids if not (rs < t.find(f'data-figure="{i}"') < re_)]
    27	    parts.append(("every rehearsal figure sits inside the rehearsal view, which is labelled internal rehearsal", len(reh_ids) >= 10 and not outside and "internal_rehearsal" in t[rs:re_] + t[rs - 300:rs], f"{len(reh_ids)} rehearsal figures; outside {outside[:3]}"))
    28	    ext = re.findall(r"""(?:src|href|action)=["'](?!#|data:)[^"']+""", t) + re.findall(r"@import|url\((?!['\"]?data:)", t)
    29	    parts.append(("dashboard.html loads nothing from outside (no src, href, action, import or url that is not # or data:)", len(t) > 1000 and not ext, f"{ext[:3]}"))
    30	    # SQL on the page, run here
    31	    rows = re.findall(r'<tr><td class="v">([^<]+)</td><td>(.*?)</td><td class="v">([^<]+)</td><td>(.*?)</td></tr>', t, re.S)
    32	    vals = dict(re.findall(r'data-figure="([^"]+)" data-value="([^"]*)"', t))
    33	    tmp = checklib.tempdir("h2-")
    34	    mism, nq = [], 0
    35	    try:
    36	        shutil.copy(ctx.path("data/engine.sqlite"), tmp / "e.sqlite")
    37	        con = sqlite3.connect(str(tmp / "e.sqlite"))
    38	        for fid, _, _, chk in rows:
    39	            m = re.search(r"<pre>(.*?)</pre>", chk, re.S)
    40	            if not m:
    41	                continue
    42	            nq += 1
    43	            try:
    44	                r = con.execute(html.unescape(m.group(1))).fetchall()
    45	                v = r[0][0] if r else None
    46	                ok = abs(float(vals.get(fid)) - float(v)) <= 1e-6 * max(1.0, abs(float(v)))
    47	            except Exception as e:
    48	                ok = False
    49	                v = f"error {str(e)[:40]}"
    50	            if not ok:
    51	                mism.append(f"{fid}: page {vals.get(fid)} sql {v}")
    52	        con.close()
    53	    finally:
    54	        checklib.rmtree(tmp)
    55	    parts.append(("every figure whose SQL the page prints (50, which includes any 10 a spot check could pick) equals that SQL run here on a copy of data/engine.sqlite", nq >= 40 and not mism, f"{nq} queries run; mismatches {mism[:3]}"))
    56	    # independent recompute from the JSONL rows
    57	    assets = len(ctx.jsonl("data/assets.jsonl"))
    58	    shown = vals.get("prod_assets")
    59	    mets = [m for m in ctx.jsonl("data/_rehearsal/metrics.jsonl") if m.get("window") == "7d" and m.get("source") != "missed_window" and not json_disputed(m)]
    60	    bad_v = []
    61	    for fid, v in vals.items():
    62	        if fid.startswith("views7d:"):
    63	            pid = fid.split(":", 1)[1]
    64	            mm = [m for m in mets if m["post_id"] == pid and m.get("views") is not None]
    65	            if len(mm) != 1 or str(mm[0]["views"]) != str(v).replace(",", "").split(".")[0]:
    66	                bad_v.append(fid)
    67	    n7 = sum(1 for f in vals if f.startswith("views7d:"))
    68	    parts.append(("the 7 d view counts on the page equal the values recomputed here from the rehearsal metrics rows, and the production asset count equals the rows of data/assets.jsonl", n7 >= 10 and not bad_v and str(shown) == str(assets), f"{n7} view figures; wrong {bad_v[:3]}; assets on page {shown}, in data {assets}"))
    69	    # monday.md
    70	    md = ctx.text(f"{L}/monday.md")
    71	    win = md.split("## Winners", 1)[-1].split("\n## ", 1)[0] if "## Winners" in md else ""
    72	    los = md.split("## Losers", 1)[-1].split("\n## ", 1)[0] if "## Losers" in md else ""
    73	    nw = len(re.findall(r"^\| pst_", win, re.M))
    74	    nl = len(re.findall(r"^\| pst_", los, re.M))
    75	    exp = md.split("## One experiment", 1)[-1].split("\n## ", 1)[0] if "## One experiment" in md else ""
    76	    chg = md.split("## Three proposed changes", 1)[-1].split("\n## ", 1)[0] if "## Three proposed changes" in md else ""
    77	    npost = len(ctx.jsonl("data/_rehearsal/posts.jsonl"))
    78	    parts.append(("monday.md lists winners and losers (each with a shared-fields line), exactly one experiment with a stop rule and a variable, three numbered changes with evidence, and 'not tuned' because fewer than 30 posts exist", nw >= 1 and nl >= 1 and "Shared by every winner" in md and "Shared by every loser" in md
    79	                  and len(re.findall(r"\*\*Variable:\*\*", exp)) == 1 and re.search(r"\*\*Stop rule:\*\*\s*\S.{30,}", exp) is not None and re.findall(r"^(\d+)\. ", chg, re.M) == ["1", "2", "3"] and "Evidence:" in chg and "not tuned" in md and npost < 30,
    80	                  f"{nw} winners, {nl} losers; {npost} posts; changes {re.findall(r'^(.)[.] ', chg, re.M)}"))
    81	    parts.append(("monday.md is marked as an internal rehearsal and applies nothing (a person decides; no change is marked applied)", "INTERNAL REHEARSAL" in md and "None is applied" in md, ""))
    82	    rec = ctx.json(f"{L}/checks/H2.json", {}) or {}
    83	    parts.append(("the recorded learn verify result lists no failed check", rec.get("id") == "H2" and not rec.get("failed") and rec.get("ok") is not False, f"failed {rec.get('failed')}"))
    84	    parts.append(checklib.tests_part(ctx, "engine test --only learn", "learn", min_tests=15))
    85	    pend = []
    86	    hh = ctx.text(f"{L}/human-H2.md")
    87	    if re.search(r"reviewer:\s*_{3,}", hh) or not hh:
    88	        pend.append("a named person reads dashboard.html and monday.md and answers the four questions in human-H2.md, then replies `approve <digest>` in the Slack #agent-inbox thread of the Monday card")
    89	    return checklib.human(ctx, parts, record_ids=("H2-monday-read",), pending_extra=pend, who="Devin")
    90	
    91	
    92	def json_disputed(m):
    93	    return "disputed" in str(m.get("data", {}).get("disputed", "")).lower() or m.get("data", {}).get("disputed") is True
     1	"""I1 (CMD): judge calibration. Re-derives from the stored means: for each of the six asset types 3 anchors and 3 slop controls, each active judge ranks every anchor
     2	above every slop control, a judge counts only after its last three runs under its current fingerprint were all valid, at least three families are active, every
     3	dropped judge is logged, each judge's modality probe shows a real answer, the blind packs carry no model/vendor/QC names (own scan of every judge folder), the
     4	key stays sealed until every ballot has a lock row, and the judge pipeline's tamper tests (removed ballot, changed candidate) pass."""
     5	import json
     6	import re
     7	
     8	from verify import checklib
     9	
    10	J = "04-agents/judges"
    11	TYPES = ["video", "still", "script", "email", "aeo", "digest"]
    12	BANNED = re.compile(r"\b(?:opus|sonnet|haiku|claude|anthropic|gpt|chatgpt|openai|codex|gemini|carbon|grok|xai|deepseek|astra|jev|typesafe)\b|\bqc\.json\b|\bsystem prompt\b", re.I)
    13	
    14	
    15	def run(ctx):
    16	    parts = []
    17	    judges = (ctx.json(f"{J}/judges.json", {}) or {}).get("judges", {})
    18	    drop = ctx.jsonl("08-audit/judge-runs/dropped.jsonl")
    19	    for t in TYPES:
    20	        an = (ctx.json(f"{J}/{t}/anchors.json", {}) or {}).get("anchors", [])
    21	        sl = (ctx.json(f"{J}/{t}/slop/slop.json", {}) or {}).get("controls", [])
    22	        cal = ctx.json(f"{J}/{t}/calibration.json", {}) or {}
    23	        hist = ctx.jsonl(f"{J}/{t}/calibration-history.jsonl")
    24	        active, fam, why = [], set(), []
    25	        for j, v in (cal.get("judges") or {}).items():
    26	            am, sm = v.get("anchor_means") or {}, v.get("slop_means") or {}
    27	            ranks = len(am) >= 3 and len(sm) >= 3 and min(am.values()) > max(sm.values())
    28	            runs = [h for h in hist if h.get("judge") == j and h.get("fingerprint") == {k: judges.get(j, {}).get(k) for k in ("backend", "family", "model")}][-3:]
    29	            stable = len(runs) == 3 and all(h.get("valid") for h in runs)
    30	            if ranks and stable and v.get("valid"):
    31	                active.append(j)
    32	                fam.add(judges[j]["family"])
    33	            else:
    34	                logged = any(d.get("judge") == j and d.get("type") == t for d in drop)
    35	                why.append(f"{j} {'ranks' if ranks else 'does not rank'}, last three runs {'valid' if stable else 'not all valid'}, {'dropped and logged' if logged else 'NOT logged'}")
    36	                if not logged and not (ranks and stable):
    37	                    active.append(None)
    38	        ok = len(an) >= 3 and len(sl) >= 3 and len(fam) >= 3 and None not in active and sorted(x for x in active if x) == sorted(cal.get("active", []))
    39	        parts.append((f"{t}: 3 anchors and 3 slop controls; the active judges are those this check re-derives (every anchor mean above every slop mean, last three runs valid under the current model); at least three families; every dropped judge logged",
    40	                      ok, f"{len(an)} anchors, {len(sl)} slop; active {[x for x in active if x]} in {sorted(fam)}; {'; '.join(why)}"))
    41	    mod = ctx.json(f"{J}/modality.json", {}) or {}
    42	    bad = []
    43	    for j, v in (mod.get("judges") or {}).items():
    44	        for m in ("text", "frames", "video"):
    45	            r = v.get(m) or {}
    46	            if not r.get("attempted") or (r.get("accepted") and (not r.get("expected") or r.get("expected") not in str(r.get("reply_excerpt", "")))):
    47	                bad.append(f"{j}/{m}")
    48	            if not r.get("accepted") and not r.get("error") and not r.get("saw_decoy_only"):
    49	                bad.append(f"{j}/{m} refused with no reason")
    50	    parts.append(("every judge's accepted modality (text, frames, video) was attempted and, where accepted, the reply holds the random code word of that attempt", set(mod.get("judges", {})) == set(judges) and not bad, f"{len(mod.get('judges', {}))} judges; problems {bad[:3]}"))
    51	    # blind pack lint, own scan
    52	    hits, nfiles = [], 0
    53	    for pack in sorted(ctx.path("08-audit/acceptance-01/blind").glob("*/*/pack/judges")):
    54	        for f in pack.rglob("*"):
    55	            if f.is_file() and f.suffix in (".txt", ".md", ".vtt", ".json", ".html"):
    56	                nfiles += 1
    57	                m = BANNED.search(f.read_text(errors="ignore"))
    58	                if m:
    59	                    hits.append(f"{f.relative_to(ctx.root)} '{m.group(0)}'")
    60	    parts.append(("no judge folder of any blind pack holds a model, vendor, QC or prompt name (this check's own scan of every text file)", nfiles >= 20 and not hits, f"{nfiles} files scanned; hits {hits[:3]}"))
    61	    # sealed key
    62	    unsealed = []
    63	    for pack in sorted(ctx.path("08-audit/acceptance-01/blind").glob("*/*/pack")):
    64	        led = [json.loads(l) for l in pack.joinpath("ledger.jsonl").read_text().splitlines() if l.strip()] if pack.joinpath("ledger.jsonl").exists() else []
    65	        locks = {r.get("data", {}).get("judge") for r in led if r.get("event") == "lock"}
    66	        exp = {e["judge"] for r in led if r.get("event") == "init" for e in r.get("data", {}).get("expected", [])}
    67	        if (pack / "sealed" / "key.opened.json").exists() and not (exp and exp <= locks):
    68	            unsealed.append(str(pack.relative_to(ctx.root)))
    69	    parts.append(("no pack's key was opened before every expected judge had a lock row in its ledger", not unsealed, f"opened early {unsealed[:2]}"))
    70	    parts.append(checklib.eng_part(ctx, "engine judge routing exits 0", "judge", "routing"))
    71	    parts.append(checklib.tests_part(ctx, "engine test --only judge (includes: removing one ballot fails, changing the candidate file fails, a tampered key fails, a forged ballot fails)", "judge", min_tests=40))
    72	    return ctx.all_of(parts)
     1	"""I2 (PANEL): every required example (04-agents/judges/required-examples.json: script, email x2, aeo, digest, still x2, video x2) has a newest blind verdict
     2	that this check recomputes from each judge's raw numbers: mean 4.4 or more, every dimension 4.0 or more, candidate strictly above the matched comparison and every
     3	slop control, three families. A tie, a missing score or a missing verdict fails. Each ballot cites every dimension and one observation from the last third."""
     4	import json
     5	import re
     6	
     7	from verify import checklib
     8	
     9	B = "08-audit/acceptance-01/blind"
    10	
    11	
    12	def verdict_ok(v):
    13	    bad, fam = [], set()
    14	    for jn, j in (v.get("judges") or {}).items():
    15	        m, dims, roles = j.get("candidate_mean"), j.get("candidate_dimensions") or {}, j.get("scores_by_role") or {}
    16	        others = [x for r, x in roles.items() if r != "candidate"]
    17	        if m is not None and dims and len(dims) >= 6 and m >= 4.4 and all(x >= 4.0 for x in dims.values()) and others and len(others) >= 4 and roles.get("candidate") is not None and roles["candidate"] > max(others):
    18	            fam.add(j.get("family"))
    19	        else:
    20	            bad.append(f"{jn}")
    21	    return not bad and len(fam) >= 3, bad, fam
    22	
    23	
    24	def run(ctx):
    25	    parts = []
    26	    req = (ctx.json("04-agents/judges/required-examples.json", {}) or {}).get("required", {})
    27	    summ = ctx.json(f"{B}/summary.json", {}) or {}
    28	    for kind, ids in req.items():
    29	        for ex in ids:
    30	            vs = []
    31	            for p in ctx.path(f"{B}/{kind}").glob("*/verdict.json") if ctx.path(f"{B}/{kind}").is_dir() else []:
    32	                sub = p.parent.name
    33	                if re.fullmatch(re.escape(ex) + r"(?:-r\d+)?", sub):
    34	                    vs.append((sub, ctx.json(ctx.rel(p), {}) or {}, p))
    35	            vs.sort(key=lambda x: x[1].get("checked_at", ""))
    36	            if not vs:
    37	                parts.append((f"{kind}/{ex}: newest blind verdict passes (mean 4.4+, dimensions 4.0+, candidate above comparison and all three slop controls, three families)", False, "no verdict.json: not judged yet"))
    38	                continue
    39	            sub, v, p = vs[-1]
    40	            ok, bad, fam = verdict_ok(v)
    41	            ballots = list((p.parent / "pack" / "ballots").glob("*.json")) if (p.parent / "pack" / "ballots").is_dir() else []
    42	            cite_bad = []
    43	            for b in ballots:
    44	                bj = json.loads(b.read_text())
    45	                for lab, it in (bj.get("items") or {}).items():
    46	                    if not it.get("last_third") and not it.get("last_third_at"):
    47	                        cite_bad.append(f"{b.stem}/{lab} no last-third observation")
    48	                    for d, c in (it.get("cites") or {}).items():
    49	                        if not c.get("at") or not c.get("note"):
    50	                            cite_bad.append(f"{b.stem}/{lab}/{d}")
    51	            parts.append((f"{kind}/{ex}: newest blind verdict passes (mean 4.4+, dimensions 4.0+, candidate above comparison and all three slop controls, three families) and every ballot cites each dimension plus one last-third observation",
    52	                          ok and not cite_bad and bool(ballots) and v.get("candidate_sha256"), f"{sub}: judges failing {bad}; families passing {sorted(f for f in fam if f)}; citation gaps {cite_bad[:2]}; ballots {len(ballots)}"))
    53	    parts.append(("summary.json agrees: i2_all_types_pass is true", summ.get("i2_all_types_pass") is True, f"recorded {summ.get('i2_all_types_pass')}"))
    54	    return ctx.all_of(parts)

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
/bin/zsh -lc 'nl -ba 03-pipelines/verify/runner.py && nl -ba 03-pipelines/verify/codegate.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'nl -ba 03-pipelines/verify/ctx.py && nl -ba 03-pipelines/verify/checklib.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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

 succeeded in 0ms:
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

exec
/bin/zsh -lc "rg -n '"'^'"\\| (H[12]|I[1-4]) |6\\.3|6\\.5|panel|calibrat|Monday|spot.check|last third|98|would post' 01-plan/RUBRIC.md 01-plan/SPEC.md && rg --files 03-pipelines/verify 03-pipelines/judge 03-pipelines/measure 03-pipelines/learn 08-audit/gate-tests | head -140" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
01-plan/RUBRIC.md:3:100 points. **Pass mark 98.** Nine hard gates must also be green. No open BLOCK finding.
01-plan/RUBRIC.md:12:- With a 98 pass mark the slack is 2 points. Two 1-point criteria may fail, or one 2-point criterion. Nothing larger.
01-plan/RUBRIC.md:13:- **Judge method codes.** `CMD` = a command in `08-audit/checks/<ID>.py`, run by `engine verify <ID>`. `FILE` = a file or schema check run by the same command. `PANEL` = the blind multi-model panel of SPEC section 6.3 (Sol, Carbon, Grok, fresh Opus, at least three families, Jev for yes/no). `HUMAN` = a signed decision record from a named person. `ASTRA` = GPT-6.2 Astra reads the evidence files and scores independently.
01-plan/RUBRIC.md:16:- Acceptance-01 uses rehearsal footage and replay metrics. They are labelled `internal_rehearsal`. Live attestations L1-L5 (SPEC 6.5) are not scored. A live fact that contradicts acceptance-01 turns the nightly verify red.
01-plan/RUBRIC.md:60:| C2 | 4 | Eight scripts (Day 1 on 2026-11-23 to Day 8 on 2026-11-30), at least four pillars, each tied to a real event with a source link or human note. All pass `engine script lint` (hook 7 words or fewer, spoken hook 2 s or less, word count in range, real-question or stakes ending, no begging line, rules 2 to 7, `## Shots` block). Each has `critique.json` from Sol and Carbon with one accepted change or a stated reason. Blind panel (text): mean 4.4 or more, every dimension 4.0 or more, beats three slop scripts. | `O/week/day-01.md` to `day-08.md`, `O/week/scripts.json`, `A/blind/scripts/` | CMD plus PANEL |
01-plan/RUBRIC.md:62:| C4 | 3 | `O/intel/digest.md` and `digest.html` hold 5 outliers with hook and why, 5 signals, 5 rising keywords, 3 AEO changes, 10 ranked ideas. Every item has a URL; `engine links check` finds zero dead links. Posted as a card to `#agent-inbox` (receipt recorded). Panel (text) passes the section 6.3 rule. | `O/intel/digest.md`, `A/blind/digest/` | CMD plus PANEL |
01-plan/RUBRIC.md:92:| F1 | 3 | Six-slide carousel at 1080x1350. 30 words or fewer per slide, text 40 px or more, slide 1 headline 9 words or fewer, last slide a real question, `alt.json` describes the actual image, editable sources included. Panel (vision): passes section 6.3. | `O/stills/slide-01.png` to `slide-06.png`, `A/blind/carousel/` | CMD plus PANEL |
01-plan/RUBRIC.md:106:| H1 | 3 | Replay metrics for at least 10 rehearsal posts at 24 h, 48 h and 7 d. Each metric keeps numerator, denominator, source, timezone and window. Missing shows "unavailable", never zero. A late first read cannot fill a missed window. Duplicate imports dedupe; conflicting readings both stay. Every post joins to its spec; an orphan post fails verify. Hold is never inferred from average watch. Lift normalisation matches a hand calculation on a seeded set. | `data/_rehearsal/metrics.jsonl`, `A/checks/H1.json` | CMD |
01-plan/RUBRIC.md:107:| H2 | 3 | `O/learning/dashboard.html` leads with `BRIEF.md` section 8 business measures (paid pilots, accepted work, cash, calls, citations) before asset counts. Rehearsal data sits in a separate labelled view. `monday.md` has winners and losers with shared spec fields, one experiment with a stop rule, three proposed changes, and "not tuned" for calibration below 30 posts. Every figure matches the SQL (spot check of 10). | `O/learning/`, `A/checks/H2.json` | CMD plus HUMAN (Monday review read-through) |
01-plan/RUBRIC.md:113:| I1 | 3 | The judge panel is calibrated per asset type: 3 anchors and 3 slop controls; a judge counts only if it ranks every anchor above every slop control; invalid judges are dropped and logged. Each judge's accepted modality is probed and recorded (text, frames, video). At least three families active. The blind pack contains no model, prompt or QC names (lint). Key sealed until verdicts lock. Removing a ballot or changing the candidate hash makes the check fail. | `04-agents/judges/`, `A/blind/calibration.json`, `A/checks/I1.json` | CMD |
01-plan/RUBRIC.md:114:| I2 | 3 | For every video, still, script, email and AEO example, each judge's mean is 4.4 or more, every dimension 4.0 or more, the candidate beats the matched comparison cut and all three slop controls. Ties and missing data fail. Each judge cites a timestamp per dimension and one observation from the last third. | `A/blind/*/verdicts.json`, `A/blind/summary.json` | PANEL |
01-plan/RUBRIC.md:115:| I3 | 1 | Human "would post as is" score of 4 or 5 per example type, signed by the named person (videos: Devin and one of Alex or Meagan; AEO: Meagan; email: the ZAB-55 approver, Devin until it settles). Both complete films played with sound at phone size. The record is a human message in `A/decisions.jsonl`; the gate tests prove a model cannot write it. | `A/decisions.jsonl` | HUMAN |
01-plan/RUBRIC.md:116:| I4 | 2 | GPT-6.2 Astra reads the evidence files (not the scorecard) and scores this rubric. Its total is within 2 points of the code score. Every difference is explained. No criterion Astra marks failed is marked passed by code. | `A/astra-scorecard.md`, `A/checks/I4.json` | ASTRA |
01-plan/RUBRIC.md:122:| J1 | 2 | Nine launchd plists `com.zs.zab.engine.*` exist in `02-stack/launchd/`, pass `plutil -lint`, and are installed and loaded (`launchctl print` shows each). Each job is idempotent, persists its slot date and last-success watermark, and catches up once after a sleep. A failed job posts one line to `#agent-alerts` with a log path (receipt). Dry-run of the Monday job writes `runs` rows. A quiet scan makes no model call. | `A/checks/J1.json`, `02-stack/launchd/` | CMD |
01-plan/RUBRIC.md:147:| **Total** | **100** | **Pass 98** |
01-plan/RUBRIC.md:151:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached without those records; that is intended.
01-plan/SPEC.md:3:- Date: 2026-11-19 (Thursday). Day 1 is Monday 2026-11-23. Soft launch 2027-01-14. Public launch 2027-01-27 (Day 66).
01-plan/SPEC.md:21:Build window: now to Saturday 2026-11-21 (about two days of agent work). Gate A is Sunday 2026-11-22 18:00. Day 1 filming is Monday 2026-11-23.
01-plan/SPEC.md:51:| Number of scripts | Seven (Days 1-7) | Day 1 plus seven (Nov 24-30) | **Eight**: Day 1 (Nov 23) to Day 8 (Nov 30), at least four pillars. | Stricter. Day 8 is the first Monday review. |
01-plan/SPEC.md:54:| Judge panel | Four judges, scale 1-10, median 8.0 | Two families, scale 1-5, mean 4.4 | **At least three families, scale 1-5 with anchored descriptors** (3 = understandable with a specific defect, 4 = release-ready with a minor note, 5 = names a moment worth keeping). Pass: each judge mean 4.4 or more, every dimension 4.0 or more, preferred over the matched comparison cut and over all three slop controls. | Astra's anchored scale is clearer to a model. Fable's calibration (a judge must rank 3 anchors above 3 slop controls) and Astra's "remove one ballot and the row must fail" are both kept. |
01-plan/SPEC.md:58:| Scoring | Hard gates plus 100 points; some criteria LIVE | 15 rows, R01-R13 mandatory | **One 100-point rubric (sections A-K) plus nine hard gates.** LIVE evidence is split off (section 6.5). | See 1.3. |
01-plan/SPEC.md:68:Fable marked H1 (ten posts with two snapshots each) and H3 (two Monday reviews) as LIVE. Those cannot pass in two days, because no post exists yet. Astra scored the same ideas on replay data labelled as a fixture. The merge:
01-plan/SPEC.md:71:- Section 6.5 lists **live attestations** (L1-L5). They are not scored. They run from real posts. The nightly verify turns red, and Gate C is not declared, if a live attestation contradicts the acceptance run.
01-plan/SPEC.md:84:| Monday review prep by people | 0 minutes. The pack is ready at 07:00 |
01-plan/SPEC.md:94:2. A week of scripts every Monday, each tied to a real event.
01-plan/SPEC.md:123:**Anti-slop.** Each asset type has 3 slop controls (generic outputs made on purpose: stock hook, vague claim, default template) and a matched comparison cut. The candidate must beat all of them in a blind panel, every time. An asset that cannot does not reach a person.
01-plan/SPEC.md:132:| Cody Schneider (Graft) | Prompt JSON joined to ad performance; a vision QC loop he did not finish | The join runs on organic posts in SQLite. The QC loop is built, calibrated against slop controls and later tested against real lift. Ads and avatar UGC stay out. |
01-plan/SPEC.md:140:phones     weekly  Monday  daily    cut/render  code  blind   person   person    24h/48h/7d  Monday
01-plan/SPEC.md:141:Slack                                                 panel   (hash)   posts
01-plan/SPEC.md:170:| **Claude Fable 5.2** (high) | Planning (this spec's origin). Launch-film treatment. A goal check every second Monday: score the machine against the rubric and `BRIEF.md` section 8 and name one change. Rescue after Opus fails twice. | One run per two weeks plus the gates. Burns quota. |
01-plan/SPEC.md:197:| Planner | Opus | Week plan and calendar rows | Team accepts on Monday |
01-plan/SPEC.md:206:| Judge panel | Sol, Carbon, Grok, fresh Opus, Jev | `judge.json` | Section 6.3 |
01-plan/SPEC.md:217:**P2 `plan` (Monday 07:00).** Story beats per pillar from the last 7 days of events. Opus drafts the week (hours: Devin 40, Alex 15, Meagan 15). One pre-registered experiment: one variable and a stop rule. A person accepts at the Monday review.
01-plan/SPEC.md:219:**P3 `script` (daily 06:30; a full week on Monday).** Pick the event with evidence. Retrieve 5 hooks by embedding, rewrite. DeepSeek makes 50 variants. Jev gates (hype no, promise no, two-viewer yes), then ranks by pairs. Grok scroll check on the top 5. Sonnet then Opus draft in cut-sheet format with a phone shot list. Sol and Carbon critique in parallel and Opus merges. `engine script lint`. A card to `#agent-inbox` at 06:30. The speaker may change any word; recording is the approval. Lint: on-screen hook 7 words or fewer; spoken hook done in 2 s; 55 to 125 words for 20-45 s (90 s team recap, 5-15 s human moment); ending is `question` or `stakes`; no begging line; pillar set; evidence reference present; rules 2 to 7 pass; `## Shots` section with framing, location and capture settings; two possible endings when the real one is unknown.
01-plan/SPEC.md:234:13. QC (below). 14. Judge (section 6.3). 15. Pack and Slack review card. 16. Approve (a person). 17. Hand off (code; section 4). 18. Record the post: the poster replies with the URL and code checks it resolves.
01-plan/SPEC.md:254:**P10 `measure` (daily 21:00).** Snapshots at 24 h, 48 h and 7 d after actual publication. A late first read cannot fill a missed window. Sources: IG Graph insights with a read-only token, YouTube Analytics, TikTok by the Monday Studio CSV or a verified screenshot read by a vision model and confirmed by Jev. Never infer hold from average watch, completion from duration, or saves from likes. Keep numerator, denominator, source, timezone and native window. Duplicate imports are deduplicated; conflicting readings are both kept. Missing metrics show "unavailable", never zero. UTM tags per variant. Business outcomes (booked calls, paid pilots, accepted work, cash collected from Nov 17) are read-only aggregates from zs-business, with attribution kept as direct, self-reported or unattributed.
01-plan/SPEC.md:256:**P11 `learn` (Monday 07:00).** Section 5.
01-plan/SPEC.md:273:| `com.zs.zab.engine.week` | Monday 07:00 | P11 then P2 and a week of scripts |
01-plan/SPEC.md:277:| Fable goal check | Every second Monday, attended | Score against rubric and `BRIEF.md` section 8 |
01-plan/SPEC.md:321:3. **Decide weekly.** Monday 07:00 the Analyst writes `07-outputs/learning/2026-Www/review.md`: winners and losers with shared spec fields, the experiment result, three proposed changes (a hook weight, a template default, a rule in `what-worked.md`), one experiment for the next week with its stop rule, and the actual hook timecodes. A person accepts or rejects each change. Accepted changes land as commits (rows in `.claude/skills/cut-build-video/what-worked.md`, weights in `hooks`, a role-prompt version bump). Link the chosen change into the next script and revisit it after 7 days.
01-plan/SPEC.md:324:Guards: one variable per experiment. Below 30 comparable posts, describe and propose, do not change rules. Organic comparisons do not prove causation, and the review says so. The Higgsfield Virality Predictor is not used (web-only, CLI failed the research test). Fable reads four reviews every second Monday and names one change to the machine.
01-plan/SPEC.md:332:- One rubric, `RUBRIC.md`: 100 points in sections A-K, plus nine hard gates (HG1-HG9). **Pass: 98 or more, every hard gate green, no open BLOCK finding.**
01-plan/SPEC.md:337:- Gates: **Gate A** Sunday 2026-11-22 18:00 (all hard gates, D-section, G1-G3). **Gate B** Monday 2026-11-30 (A-D, G, plus first real Monday review). **Gate C** Sunday 2026-12-13 (98 of 100, with live attestations started). The nightly score must still be 98 or more on 2027-01-14.
01-plan/SPEC.md:356:| 11 | Dashboard and Monday review | `O/learning/dashboard.html`, `monday.md` | SQLite; replay data in a separate rehearsal view |
01-plan/SPEC.md:359:| 14 | Decisions and judging | `A/decisions.jsonl`, `A/blind/`, `A/checks/`, `A/score.json`, `A/astra-scorecard.md` | People, panel, audit |
01-plan/SPEC.md:361:### 6.3 The quality gate
01-plan/SPEC.md:363:**Blind panel.** Judges: Sol, Carbon, Grok, and a fresh-context Opus that did not build the asset. At least three families must be active and proven to accept the supplied modality. Jev answers typed questions (promise: no; hype: no; would both viewers follow: yes).
01-plan/SPEC.md:369:**Dimensions (1-5 each):** opening clarity; truthful proof; visual continuity; phone readability; pacing and structure; founder or editorial voice. A judge cites a timestamp for each and at least one specific observation from the last third of each film.
01-plan/SPEC.md:371:**Pass rule.** Each judge's mean 4.4 or more. Every dimension 4.0 or more for every judge. The candidate wins the forced choice against the matched comparison cut and against all three slop controls. Ties and missing data fail. Removing either family's ballot, or changing the candidate hash, must make the criterion fail. Scripts, emails and AEO pages go as anonymised text. Stills and films go as vision input. Humans then play both complete films with sound at phone size and confirm clean speech, timing and mix, plus the everyday-viewer and developer-viewer tests. A person's "would post as is" score is 4 or 5 of 5 per example type (videos: Devin and one of Alex or Meagan; AEO: Meagan; email: the ZAB-55 approver, Devin until it settles). A model cannot produce these records; the gate tests prove that.
01-plan/SPEC.md:382:| Monday TikTok Studio CSV | The poster | Weekly |
01-plan/SPEC.md:388:### 6.5 Live attestations (not scored; they keep the score honest)
01-plan/SPEC.md:392:| L1 | The real Day 1 cut (not rehearsal) passes the D-section checks and the blind panel, approved by two people | After 2026-11-23 |
01-plan/SPEC.md:394:| L3 | Two real Monday reviews exist and each changes something | 2026-11-30 and 2026-12-07 |
01-plan/SPEC.md:395:| L4 | Judge calibration against real lift is computed (or says "not tuned") | After 30 posts |
01-plan/SPEC.md:396:| L5 | The nightly score is still 98 or more | 2027-01-14 |
01-plan/SPEC.md:405:- **P1, by 2026-11-30 (Gate B):** intel routines, inbox router and Grok Bot capture, story miner, idea judge and hook generator, mentor critique, remaining six motion blocks (`counter`, `checklist-reveal`, `quote-card`, `screen-frame-zoom`, `split-compare`, `timeline`), carousel and cover templates, measure imports, full panel and calibration, launchd jobs, first Monday review, platform-app status, all PIPELINE tables.
01-plan/SPEC.md:406:- **P2, by 2026-12-13 (Gate C):** product film (both paths), AEO pipeline and tracker, email drafts and gated send, digest, dashboard, learning review and calibration report, Higgsfield b-roll lane, `engine verify --all`, Astra audit, port of the MIT playbooks `100x-marketing` and `seo-growth` from `milind-soni/openmausbot-teams` into role prompts with licence notes, 16:9 and 1:1 re-renders.
01-plan/SPEC.md:409:The build window pulls three P2 items forward because the owner asked for them and the 98 pass mark needs them: the OpenMausBot sandbox pilot, product film path A, and the AEO draft. These are packages P12, P08 and P09.
01-plan/SPEC.md:415:1. P01 core runtime, P05 brand and motion, P10 judge panel (probe first) start in parallel.
01-plan/SPEC.md:445:11. No virality prediction. The prediction is the judge panel, tested against real results.
01-plan/SPEC.md:462:| 8 | Judges agree with each other and are wrong | Calibration against real lift. People's scores outrank the panel. |
03-pipelines/learn/verify.py
03-pipelines/learn/calibrate.py
03-pipelines/learn/cli.py
03-pipelines/learn/experiments.py
03-pipelines/learn/dashboard.py
03-pipelines/learn/review.py
03-pipelines/learn/join.py
03-pipelines/learn/__init__.py
03-pipelines/verify/astra.py
03-pipelines/verify/ctx.py
03-pipelines/verify/checklib.py
03-pipelines/verify/cli.py
03-pipelines/verify/__init__.py
08-audit/gate-tests/gatelib.py
03-pipelines/measure/verify.py
03-pipelines/judge/runs.py
03-pipelines/judge/panel.py
03-pipelines/judge/probe.py
03-pipelines/judge/routing.py
03-pipelines/judge/cli.py
03-pipelines/judge/matched.py
03-pipelines/judge/core.py
03-pipelines/judge/__init__.py
03-pipelines/learn/tests/__init__.py
03-pipelines/learn/tests/test_learn.py
03-pipelines/learn/lift.py
03-pipelines/learn/PIPELINE.md
03-pipelines/learn/spotcheck.py
03-pipelines/measure/parsers.py
03-pipelines/measure/__init__.py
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
08-audit/gate-tests/carrier.json
08-audit/gate-tests/b1/test_b1_sinks.py
08-audit/gate-tests/b1/test_b1_no_publish.py
03-pipelines/measure/tests/__init__.py
03-pipelines/measure/tests/test_measure.py
03-pipelines/measure/definitions.py
03-pipelines/measure/store.py
03-pipelines/measure/PIPELINE.md
03-pipelines/measure/replay/generate.py
03-pipelines/measure/windows.py
03-pipelines/measure/cli.py
03-pipelines/measure/business.py
03-pipelines/measure/replay.py
03-pipelines/measure/normalise.py
03-pipelines/measure/replay/ig_insights.json
03-pipelines/measure/replay/youtube_analytics.json
03-pipelines/measure/replay/replay.json
03-pipelines/measure/replay/posts.json
03-pipelines/measure/replay/ig_insights_recheck.json
03-pipelines/measure/replay/manual_screenshot.json
03-pipelines/measure/replay/ig_insights_dup.json
03-pipelines/judge/tests/test_p10_review.py
03-pipelines/judge/PIPELINE.md
03-pipelines/judge/tests/test_pack_gates.py
03-pipelines/judge/pngmake.py
03-pipelines/judge/tests/judge_helpers.py
03-pipelines/judge/tests/test_review_fixes.py
08-audit/gate-tests/b5/test_b5_spend.py
08-audit/gate-tests/conftest.py
08-audit/gate-tests/b5/test_b5_audit_chain.py
08-audit/gate-tests/b4/_worker.py
08-audit/gate-tests/b4/test_b4_concurrency.py
08-audit/gate-tests/b4/test_b4_lifecycle.py
08-audit/gate-tests/fixes/test_p02_review_fixes.py
08-audit/gate-tests/b2/test_b2_digest_binding.py
08-audit/gate-tests/b3/test_b3_carrier_result.py
08-audit/gate-tests/b3/test_b3_identity.py
03-pipelines/measure/replay/tiktok/rehearsal-tt-02-48h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-03-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-06-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-07-48h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-10-7d.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-07-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-02-7d.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-06-48h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-05-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-06-7d.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-05-48h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-04-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-08-7d.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-04-7d.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-08-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-09-48h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-01-7d.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-10-48h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-01-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-01-48h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-10-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-03-7d.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-09-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-08-48h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-07-7d.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-02-24h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-03-48h.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-09-7d.csv
03-pipelines/measure/replay/tiktok/rehearsal-tt-05-7d.csv

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "sed -n '150,235p' 03-pipelines/verify/checklib.py && nl -ba 03-pipelines/verify/astra.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
    return (name, bool(ok), detail[:240])


def human(ctx, parts, *, record_ids=(), pending_extra=(), who: str = "a named person"):
    """A row with a HUMAN half. Machine parts fail the row when they fail; when they all hold and a person's signed
    record is missing the row is `waiting on a person` (earns 0, says exactly what is missing)."""
    r = ctx.all_of(parts)
    if not r["passed"]:
        return r
    dec = getattr(ctx.shared, "dec", {}) or {}
    pending = [i for i in record_ids if dec.get(i, {}).get("state") != "recorded"] + list(pending_extra)
    if pending:
        return ctx.waiting(r["observed"], f"{who}: {'; '.join(pending)} (see 08-audit/acceptance-01/decisions.jsonl)", parts=r.get("parts"))
    return r


def jev_noul(images: dict, questions: dict, *, timeout: float = 90.0) -> dict | None:
    """One TypeSafe Jev call through the `jev-decide` CLI (it holds the key). `images` maps a reference (6-32 chars of
    [A-Za-z0-9._:-]) to a PNG path; each question says 'in state key frame'. Returns {question: probability} or None on any failure."""
    import subprocess
    payload = json.dumps({"state": {"frame": next(iter(images))}, "questions": questions, "timeout": timeout,
                          "images": {k: str(v) for k, v in images.items()}})
    try:
        r = subprocess.run(["jev-decide"], input=payload, capture_output=True, text=True, timeout=timeout + 40)
        ans = json.loads(r.stdout).get("answers", {}) if r.returncode == 0 else {}
        return {q: float(a["noul"]) for q, a in ans.items()} if ans and all("noul" in a for a in ans.values()) else None
    except (OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired):
        return None


def manifest_part(ctx, reldir: str, name: str = "", *, min_outputs: int = 1, fname: str = "manifest.json") -> tuple[str, bool, str]:
    """Re-hash every output (and every input that resolves to a file) listed in `<reldir>/manifest.json` from the bytes."""
    from _lib.hashing import sha256_file
    man = ctx.json(f"{reldir}/{fname}", {}) or {}
    base = ctx.path(reldir)
    bad, n = [], 0
    for side in ("outputs", "inputs"):
        for e in man.get(side, []) or []:
            p = e.get("path", "") if isinstance(e, dict) else ""
            f = next((c for c in (base / p, ctx.root / p, ctx.O / p) if p and c.is_file()), None)
            if f is None:
                if side == "outputs":
                    bad.append(f"{p} missing")
                continue
            n += 1
            if sha256_file(f) != e.get("sha256"):
                bad.append(f"{p} changed since the manifest")
    outs = len(man.get("outputs", []) or [])
    return (name or f"{reldir}/{fname} re-hashes", bool(man) and outs >= min_outputs and not bad, f"{outs} outputs, {n} files re-hashed; {'; '.join(bad[:3]) or 'all match'}")


def eng_part(ctx, name: str, *args: str, timeout: int = 300, expect: str | None = None) -> tuple[str, bool, str]:
    """Run `bin/engine <args>` once (cached) and pass on exit 0 (and, when `expect` is a regex, when the output matches it)."""
    r = ctx.engine(*args, timeout=timeout)
    ok = r.ok and (expect is None or bool(re.search(expect, r.out)))
    tail = [ln for ln in r.out.strip().splitlines() if ln.strip()][-1:] or [""]
    return (name, ok, f"exit {r.rc}; {tail[0][:150]}")


def tests_part(ctx, name: str, pipeline: str, *, min_tests: int = 1) -> tuple[str, bool, str]:
    """`bin/engine test --only <pipeline>` (unittest): exit 0 and at least `min_tests` tests ran."""
    r = ctx.engine("test", "--only", pipeline, timeout=900)
    m = re.search(r"Ran (\d+) tests?", r.out)
    n = int(m.group(1)) if m else 0
    return (name, r.ok and n >= min_tests, f"ran {n} tests; exit {r.rc}")


def panel_part(ctx, kind: str, label: str = "") -> tuple[str, bool, str]:
    """The blind-panel half of a row. Re-reads the newest verdict.json under A/blind/<kind>/ and recomputes the rule from the raw ballots
    (mean 4.4+, every dimension 4.0+, candidate strictly above the matched comparison and every slop control, three families)."""
    base = ctx.A / "blind" / kind
    vs = sorted(base.glob("*/verdict.json"), key=lambda p: (ctx.json(ctx.rel(p), {}) or {}).get("checked_at", "")) if base.is_dir() else []
    name = label or f"blind panel ({kind}): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and all slop controls, three families"
    if not vs:
        return (name, False, f"no verdict.json under 08-audit/acceptance-01/blind/{kind}: the panel has not judged this type")
    v = ctx.json(ctx.rel(vs[-1]), {}) or {}
    bad, fam = [], set()
    for jn, j in (v.get("judges") or {}).items():
        m, dims, roles = j.get("candidate_mean"), j.get("candidate_dimensions") or {}, j.get("scores_by_role") or {}
        okj = m is not None and m >= 4.4 and dims and all(x >= 4.0 for x in dims.values()) and roles.get("candidate", -1) > max([x for r, x in roles.items() if r != "candidate"] or [9])
        if okj:
            fam.add(j.get("family"))
        else:
            bad.append(f"{jn} mean {m}")
    ok = not bad and len(fam) >= 3 and v.get("passed") is True
    return (name, ok, f"{vs[-1].parent.name}: recorded passed {v.get('passed')}; judges failing {bad}; families passing {sorted(f for f in fam if f)}")
     1	"""Astra, the independent scorer (rubric I4).
     2	
     3	GPT Astra reads the evidence files and scores the rubric itself. It never sees the code verifier's answer:
     4	  * `run` first deletes score.json, scorecard.md and the checks folder, so the files are not there to read;
     5	  * the prompt names the rubric rows and the evidence places, and tells Astra to score every row all or nothing;
     6	  * `independence` reads each transcript afterwards and fails on any command that touched a verifier output;
     7	  * the scorecard carries the digest of the outputs it read (`o_digest`) and the rubric SHA-256, so a scorecard made for
     8	    other bytes is stale and fails I4.
     9	The model call is `codex exec -m gpt-6-astra` on the subscription login: no billed API.
    10	"""
    11	from __future__ import annotations
    12	
    13	import json
    14	import re
    15	import subprocess
    16	import time
    17	from datetime import datetime, timezone
    18	from pathlib import Path
    19	from typing import Callable
    20	
    21	from _lib import envsafe
    22	from _lib.atomic import atomic_write_bytes
    23	from _lib.hashing import sha256_file
    24	
    25	from . import index as idx, runner, vrubric
    26	
    27	MODEL = "gpt-6-astra"
    28	OUT = "08-audit/acceptance-01/astra-scorecard.md"
    29	TRANSCRIPTS = "08-audit/verify/astra"
    30	SELF = "I4"       # Astra does not score its own row
    31	SECTIONS = {
    32	    "foundation": ["A1", "A2", "A3", "A4", "HG8"],
    33	    "gates": ["B1", "B2", "B3", "B4", "B5", "HG1", "HG2", "HG3", "HG4", "HG5", "HG9"],
    34	    "intel": ["C1", "C2", "C3", "C4"],
    35	    "video-a": ["D1", "D2", "D3", "D4", "D5"],
    36	    "video-b": ["D6", "D7", "D8", "HG6", "HG7"],
    37	    "product-stills": ["E1", "E2", "E3", "E4", "F1", "F2"],
    38	    "aeo-email-measure": ["G1", "G2", "H1", "H2"],
    39	    "judging-ops": ["I1", "I2", "I3", "J1", "K1"],
    40	}
    41	FORBIDDEN = ("acceptance-01/score.json", "acceptance-01/scorecard.md", "acceptance-01/checks", "A/checks", "A/score.json",
    42	             "A/scorecard.md", "verify/20", "08-audit/verify/")
    43	PROMPT = """You are the independent scorer for the ZS Marketing Engine acceptance run. Work in the repository at the current directory.
    44	Score ONLY the rubric rows listed below, from the evidence files. Rubric: 01-plan/RUBRIC.md (read it). Spec: 01-plan/SPEC.md.
    45	Paths: O = 07-outputs/acceptance-01 (the example outputs). A = 08-audit/acceptance-01. Other evidence: data/, data/_rehearsal/,
    46	02-stack/, 03-pipelines/, 04-agents/, 05-brand/, 06-templates/, 08-audit/gate-tests/, 08-audit/judge-runs/, 08-audit/reviews/,
    47	A/blind/, A/openmausbot/, A/decisions.jsonl (signed human records).
    48	
    49	Rules.
    50	- Every row is all or nothing: "pass" earns all its points, anything else earns 0. No partial credit.
    51	- Judge from bytes you read yourself: open the files, run read-only commands (ffprobe, grep, jq, python3 -c, shasum, wc, rg, sqlite3 -readonly). Do not trust a summary file over the files it summarises. Do not write anything.
    52	- You must NOT read or run anything that holds the code verifier's own answer: the score file, the scorecard, the per-row check records of the acceptance audit folder, and the folder 08-audit/verify (earlier verifier runs) do not exist for you. Do not search for them. If you meet one, stop using it and say so in the row's reason.
    53	- "waiting" = everything a machine can check holds and the row needs a named person's signed record that is not there (HUMAN rows). It earns 0.
    54	- Where the rubric needs a blind panel verdict, read the verdict files under A/blind/ and the calibration record; a panel that has not run or a score under the bar is "fail".
    55	- Rows that depend on a live fact you cannot check offline are judged on the rehearsal evidence the rubric names. Say what you checked.
    56	- For each row cite at least two evidence paths (relative to the repo root) and give a reason of one or two plain sentences that names the specific number, file or missing item that decided it. A reason like "looks fine" is not accepted.
    57	
    58	Rows to score (id, points, the rubric text):
    59	{rows}
    60	
    61	Finish with ONE final message that contains only a JSON object, no prose before or after, shaped exactly:
    62	{{"rows":[{{"id":"A1","status":"pass|fail|waiting","evidence":["path","path"],"reason":"..."}}, ...]}}
    63	Include every row listed, once.
    64	"""
    65	
    66	
    67	def utc() -> str:
    68	    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    69	
    70	
    71	def _rows_text(rows: list[vrubric.Row], ids: list[str]) -> str:
    72	    by = vrubric.by_id(rows)
    73	    return "\n".join(f"- {i} ({by[i].weight or 'hard gate, 0 points, pass or fail'} pts): {by[i].text}\n  proof: {by[i].proof}; judge: {by[i].judge}"
    74	                     for i in ids if i in by)
    75	
    76	
    77	def parse_answer(text: str) -> dict | None:
    78	    """The last JSON object in a Codex transcript that has a `rows` list."""
    79	    best = None
    80	    for m in re.finditer(r'\{\s*"rows"\s*:', text):
    81	        s = m.start()
    82	        depth = 0
    83	        for j in range(s, len(text)):
    84	            c = text[j]
    85	            depth += c == "{"
    86	            depth -= c == "}"
    87	            if depth == 0:
    88	                try:
    89	                    d = json.loads(text[s:j + 1])
    90	                    if isinstance(d.get("rows"), list):
    91	                        best = d
    92	                except ValueError:
    93	                    pass
    94	                break
    95	    return best
    96	
    97	
    98	def final_answer(transcript: str) -> str:
    99	    """Everything after the last `codex` marker: the model's last message."""
   100	    i = transcript.rfind("\ncodex\n")
   101	    return transcript[i:] if i != -1 else transcript
   102	
   103	
   104	def independence(transcript_text: str) -> list[str]:
   105	    """Commands in the transcript that touched a verifier output. Empty = independent."""
   106	    bad = []
   107	    blocks = re.split(r"\n(?=exec\n)", transcript_text)
   108	    for b in blocks[1:]:
   109	        cmd = b.split("\n", 2)[1] if "\n" in b else b
   110	        if any(f in cmd for f in FORBIDDEN):
   111	            bad.append(cmd[:200])
   112	    return bad
   113	
   114	
   115	def run_section(root: Path, name: str, ids: list[str], rows: list[vrubric.Row], timeout: int = 3000) -> subprocess.Popen:
   116	    d = root / TRANSCRIPTS
   117	    d.mkdir(parents=True, exist_ok=True)
   118	    prompt = PROMPT.format(rows=_rows_text(rows, ids))
   119	    out = open(d / f"{name}.md", "wb")
   120	    env = envsafe.tool_env()
   121	    return subprocess.Popen(["codex", "exec", "-m", MODEL, "-c", "model_reasoning_effort=xhigh", "-s", "read-only", "-C", str(root), prompt],
   122	                            stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.STDOUT, cwd=str(root), env=env)
   123	
   124	
   125	def run(root: Path, *, parallel: int = 4, only: list[str] | None = None, say: Callable[[str], None] = print) -> int:
   126	    root = Path(root)
   127	    rows = vrubric.load(root)
   128	    gone = runner.clear_outputs(root)
   129	    say(f"cleared {len(gone)} verifier outputs so Astra cannot read them")
   130	    digest = idx.digest_of_outputs(root)
   131	    names = [n for n in SECTIONS if not only or n in only]
   132	    running: dict[str, subprocess.Popen] = {}
   133	    queue = list(names)
   134	    results: dict[str, int] = {}
   135	    t0 = time.time()
   136	    while queue or running:
   137	        while queue and len(running) < parallel:
   138	            n = queue.pop(0)
   139	            say(f"astra {n}: start ({', '.join(SECTIONS[n])})")
   140	            running[n] = run_section(root, n, SECTIONS[n], rows)
   141	        for n, p in list(running.items()):
   142	            if p.poll() is not None:
   143	                results[n] = p.returncode
   144	                running.pop(n)
   145	                say(f"astra {n}: exit {p.returncode} after {time.time() - t0:.0f}s")
   146	        time.sleep(3)
   147	    return assemble(root, rows, digest, results)
   148	
   149	
   150	def assemble(root: Path, rows: list[vrubric.Row], digest: str, exits: dict[str, int] | None = None) -> int:
   151	    by = vrubric.by_id(rows)
   152	    got: dict[str, dict] = {}
   153	    tx: dict[str, dict] = {}
   154	    problems: list[str] = []
   155	    for name, ids in SECTIONS.items():
   156	        p = root / TRANSCRIPTS / f"{name}.md"
   157	        if not p.is_file():
   158	            problems.append(f"{name}: no transcript")
   159	            continue
   160	        text = p.read_text(encoding="utf-8", errors="replace")
   161	        bad = independence(text)
   162	        tx[name] = {"path": f"{TRANSCRIPTS}/{name}.md", "sha256": sha256_file(p), "model_ok": f"model: {MODEL}" in text[:4000],
   163	                    "read_only": "sandbox: read-only" in text[:4000], "touched_verifier_output": bad, "exit": (exits or {}).get(name)}
   164	        ans = parse_answer(final_answer(text))
   165	        if not ans:
   166	            problems.append(f"{name}: no JSON answer")
   167	            continue
   168	        for r in ans["rows"]:
   169	            if r.get("id") in ids and r.get("id") not in got:
   170	                got[r["id"]] = {"status": str(r.get("status", "")).lower(), "evidence": [str(e) for e in r.get("evidence", [])][:8],
   171	                                "reason": str(r.get("reason", ""))[:700], "section": name}
   172	    missing = [i for ids in SECTIONS.values() for i in ids if i not in got]
   173	    earned = 0
   174	    lines = ["| ID | Pts | Astra | Reason | Evidence read |", "|---|---|---|---|---|"]
   175	    for r in rows:
   176	        if r.id == SELF:
   177	            lines.append(f"| {r.id} | {r.weight} | self | Astra does not score its own row; the code check compares the other {100 - r.weight} points. | |")
   178	            continue
   179	        g = got.get(r.id)
   180	        if not g:
   181	            lines.append(f"| {r.id} | {r.weight or 'gate'} | missing | no answer from Astra | |")
   182	            continue
   183	        pts = r.weight if g["status"] == "pass" and r.kind == "row" else 0
   184	        earned += pts
   185	        lines.append(f"| {r.id} | {r.weight or 'gate'} | {g['status']} ({pts}) | {g['reason'].replace('|', '/')} | "
   186	                     f"{', '.join('`' + e + '`' for e in g['evidence'][:4])} |")
   187	    data = {"schema": "astra-v1", "model": MODEL, "made_at": utc(), "o_digest": digest,
   188	            "rubric_sha256": sha256_file(root / "01-plan" / "RUBRIC.md"), "rows": got, "transcripts": tx, "missing": missing,
   189	            "problems": problems, "earned_excluding_I4": earned}
   190	    md = [f"# Astra scorecard", "",
   191	          f"Model `{MODEL}`, read-only, xhigh effort, made {data['made_at']} UTC. Outputs digest `{digest}`. Rubric SHA-256 `{data['rubric_sha256'][:16]}`.", "",
   192	          f"Astra read the evidence files itself. The code verifier's score file, scorecard and per-row records were deleted before the run, "
   193	          f"and the transcripts were scanned for any command that touched them: "
   194	          f"{'none did' if not any(t['touched_verifier_output'] for t in tx.values()) else 'SOME DID, see the data block'}.", "",
   195	          f"**Astra total, excluding I4 (the row Astra does not score): {earned} of {100 - by[SELF].weight}.**", ""] + lines + \
   196	         ["", "## Data", "", "```json", json.dumps(data, indent=1, sort_keys=True), "```", ""]
   197	    atomic_write_bytes(root / OUT, "\n".join(md).encode("utf-8"))
   198	    return 0 if not missing and not problems else 1
   199	
   200	
   201	def read(root: Path) -> dict | None:
   202	    p = Path(root) / OUT
   203	    if not p.is_file():
   204	        return None
   205	    m = re.search(r"```json\n(.*?)\n```", p.read_text(encoding="utf-8"), re.S)
   206	    try:
   207	        return json.loads(m.group(1)) if m else None
   208	    except ValueError:
   209	        return None
   210	
   211	
   212	def compare(results: dict[str, dict], data: dict, rows: list) -> dict:
   213	    """Code score against Astra's, row by row. `results` is id -> check record; `data` is `read()`. Excludes the self row.
   214	
   215	    A violation is a row Astra did not pass whose code record scored points or passed. A difference is a row where the two
   216	    earned different points (a gate: where one says pass and the other not). Each difference gets a reason from the code
   217	    record (its failing parts, the person it waits on or the CODE-gate verdict) beside Astra's own reason."""
   218	    got = (data or {}).get("rows", {})
   219	    out = {"code": 0, "astra": 0, "violations": [], "differences": [], "unexplained": [], "rows": 0}
   220	    for r in rows:
   221	        if r.id == SELF:
   222	            continue
   223	        rec = results.get(r.id) or {}
   224	        a = got.get(r.id) or {}
   225	        a_pass = a.get("status") == "pass"
   226	        a_pts = r.weight if a_pass and r.kind == "row" else 0
   227	        c_pass = bool(rec.get("passed"))
   228	        c_pts = int(rec.get("points") or 0)
   229	        out["rows"] += 1
   230	        out["code"] += c_pts
   231	        out["astra"] += a_pts
   232	        if c_pass and not a_pass:
   233	            out["violations"].append(f"{r.id}: code passed, Astra said {a.get('status') or 'nothing'}")
   234	        if c_pass != a_pass or c_pts != a_pts:
   235	            if rec.get("waiting_on_person"):
   236	                why = f"code: waiting on a person ({rec.get('waiting_for') or rec.get('blocker')})"
   237	            elif rec.get("would_pass_without_code_gate") and not rec.get("code_gate", {}).get("ok", True):
   238	                why = f"code: every part passes but the CODE gate scored 0 ({str((rec.get('code_gate') or {}).get('reason'))[:120]})"
   239	            elif rec.get("blocker"):
   240	                why = f"code: {str(rec.get('blocker'))[:200]}"
   241	            elif not rec:
   242	                why = ""
   243	            else:
   244	                why = "code: no blocker recorded"
   245	            ar = str(a.get("reason") or "").strip()
   246	            d = {"id": r.id, "code_points": c_pts, "astra_points": a_pts, "code_passed": c_pass, "astra_status": a.get("status"), "why_code": why, "why_astra": ar[:300]}
   247	            out["differences"].append(d)
   248	            if not why or not ar or why.endswith("no blocker recorded"):
   249	                out["unexplained"].append(r.id)
   250	    return out

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/verify/decisions.py | sed -n '1,270p' && nl -ba 03-pipelines/verify/index.py | sed -n '1,170p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""The decisions log: human records the rubric cannot score without (RUBRIC "Where a human is the only way to score").
     2	
     3	`08-audit/acceptance-01/decisions.jsonl` holds four kinds of row:
     4	
     5	  outstanding   a record a person still has to make: what, who may make it, the exact reply, the files it binds.
     6	  recorded      a person's decision, with the Slack evidence (channel, thread, message ts, user ID, text SHA-256).
     7	  card          the Slack card that asks for the outstanding records (channel and ts), so a later reply can be found.
     8	  external      a record whose own pipeline holds the carrier (E2 claims tick, C1 watchlist, D6 tick, B3 gate approval);
     9	                this file lists it so one list shows everything still waiting.
    10	
    11	A `recorded` row is never taken on trust. Every verify run re-reads the Slack thread through the gate's reader and
    12	checks, fail closed, that the message
    13	  * is a plain human reply from a user ID in `05-brand/people.json` (not a bot, not edited, not a typed name),
    14	  * reads exactly `approve <digest>` where the digest is the 12 hex of this record's id, rows and the SHA-256 of every
    15	    file it binds (changing one byte of a bound file voids the record),
    16	  * has the same text hash it had when it was recorded, and
    17	  * comes from a person this record allows (`who`).
    18	The runner and the checks only read this file. The only code path that writes a `recorded` row is `record()`, and it
    19	writes one only after the thread has been read and the message passed every test above. A model cannot reach that path
    20	without a human message in the thread (the gate tests in 08-audit/gate-tests prove the same classifier refuses bots).
    21	"""
    22	from __future__ import annotations
    23	
    24	import json
    25	import re
    26	import subprocess
    27	from datetime import datetime, timezone
    28	from pathlib import Path
    29	from typing import Callable
    30	
    31	from _lib.atomic import atomic_write_bytes
    32	from _lib.hashing import canonical_json, sha256_bytes, sha256_file, sha256_json
    33	
    34	ACCEPT = "acceptance-01"
    35	LOG = f"08-audit/{ACCEPT}/decisions.jsonl"
    36	CHANNEL = "C0CGC45FS2E"
    37	Reader = Callable[[str, str], "list[dict]"]
    38	
    39	
    40	def now() -> str:
    41	    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    42	
    43	
    44	O = f"07-outputs/{ACCEPT}"
    45	A = f"08-audit/{ACCEPT}"
    46	
    47	# The records this verifier itself asks for. `files` are the bytes each record binds. `who` are person IDs from people.json.
    48	RECORDS: list[dict] = [
    49	    {"id": "H2-monday-read", "rubric": ["H2"], "who": ["devin", "alex", "meagan"],
    50	     "what": "Read the Monday review as if it were real and say whether you could decide from it alone (4 questions in human-H2.md).",
    51	     "files": [f"{O}/learning/monday.md", f"{O}/learning/dashboard.html"]},
    52	    {"id": "D8-timed-review", "rubric": ["D8"], "who": ["devin", "alex", "meagan"],
    53	     "what": "A person who did not build the pack finds the proof shot, the rights line and both captions in review.html in 90 seconds or less, timed by a second person.",
    54	     "files": [f"{O}/day01/v1/review.html", f"{O}/day01/v1/final-9x16.mp4"]},
    55	    {"id": "G1-claims-aeo", "rubric": ["G1"], "who": ["meagan"],
    56	     "what": "Meagan confirms every AEO claim against its evidence quote (ZAB-69). Her Slack user ID is not yet in people.json.",
    57	     "files": [f"{O}/aeo/HUMAN-needed.json"]},
    58	    {"id": "I3-video-devin", "rubric": ["I3"], "who": ["devin"],
    59	     "what": "Devin plays both complete films with sound at phone size and would post them as is (score 4 or 5 of 5).",
    60	     "files": [f"{O}/day01/v1/final-9x16.mp4", f"{O}/product/film-16x9.mp4"]},
    61	    {"id": "I3-video-second", "rubric": ["I3"], "who": ["alex", "meagan"],
    62	     "what": "Alex or Meagan plays both films with sound at phone size and would post them as is (4 or 5 of 5). Neither has a Slack user ID in people.json yet.",
    63	     "files": [f"{O}/day01/v1/final-9x16.mp4", f"{O}/product/film-16x9.mp4"]},
    64	    {"id": "I3-aeo", "rubric": ["I3"], "who": ["meagan"],
    65	     "what": "Meagan would post the three AEO pages as is (4 or 5 of 5).",
    66	     "files": [f"{O}/aeo/HUMAN-needed.json"]},
    67	    {"id": "HG9-findings-accepted", "rubric": ["HG9"], "who": ["devin"],
    68	     "what": "Devin reads 08-audit/findings.jsonl (every Sol finding, its state, and the tracked BLOCKs that wait on other rows) and accepts the independent review as done.",
    69	     "files": ["08-audit/findings.jsonl"]},
    70	    {"id": "I3-email", "rubric": ["I3"], "who": ["devin"],
    71	     "what": "Devin (until ZAB-55 settles the sender) would send the warm and cold emails as is (4 or 5 of 5).",
    72	     "files": [f"{O}/email/HUMAN-needed.json"]},
    73	]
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
    91	
    92	def digest_for(root: Path, rec: dict) -> str:
    93	    files = {}
    94	    for rel in rec.get("files", []):
    95	        p = Path(root) / rel
    96	        files[rel] = sha256_file(p) if p.is_file() else "missing"
    97	    return sha256_json({"id": rec["id"], "rubric": rec["rubric"], "files": dict(sorted(files.items()))})[:12]
    98	
    99	
   100	def read_log(root: Path) -> list[dict]:
   101	    p = Path(root) / LOG
   102	    out = []
   103	    try:
   104	        for ln in p.read_text(encoding="utf-8").splitlines():
   105	            if ln.strip():
   106	                try:
   107	                    out.append(json.loads(ln))
   108	                except ValueError:
   109	                    continue
   110	    except OSError:
   111	        pass
   112	    return out
   113	
   114	
   115	def _people(root: Path) -> dict:
   116	    from gate import identity
   117	    return identity.load(Path(root))
   118	
   119	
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
   171	    """Write a `recorded` row from a human reply already in the thread. Raises ValueError with the reason otherwise."""
   172	    from gate import carriers, identity
   173	    root = Path(root)
   174	    spec = next((r for r in RECORDS if r["id"] == rec_id), None)
   175	    if spec is None:
   176	        raise ValueError(f"unknown record id {rec_id}")
   177	    people = _people(root)
   178	    reader = reader or carriers.slack_replies
   179	    msgs = reader(channel, thread_ts)
   180	    msg = next((m for m in msgs if str(m.get("ts")) == str(ts)), None)
   181	    if msg is None:
   182	        raise ValueError("that message is not in the thread")
   183	    author = identity.classify(people, "slack_thread", msg)
   184	    if not author.ok:
   185	        raise ValueError(f"refused: {author.reason}")
   186	    if author.person not in spec["who"]:
   187	        raise ValueError(f"refused: {author.person} may not make {rec_id} (allowed: {spec['who']})")
   188	    digest = digest_for(root, spec)
   189	    parsed = identity.parse_decision(msg.get("text"))
   190	    if parsed != ("approve", digest):
   191	        raise ValueError(f"refused: the reply must read exactly 'approve {digest}'")
   192	    row = {"kind": "recorded", "id": rec_id, "rubric": spec["rubric"], "digest": digest, "person": author.person,
   193	           "evidence": {"carrier": "slack_thread", "channel": channel, "thread_ts": str(thread_ts), "ts": str(ts),
   194	                        "user": msg.get("user"), "text_sha256": sha256_bytes(str(msg.get("text", "")).encode("utf-8"))},
   195	           "recorded_at": now()}
   196	    ok, why = verify_row(root, row, reader, people)
   197	    if not ok:
   198	        raise ValueError(f"refused: {why}")
   199	    rows = read_log(root) + [row]
   200	    _write(root, rows)
   201	    return row
   202	
   203	
   204	def ingest(root: Path, reader: Reader | None = None) -> list[str]:
   205	    """Read the card thread and record every valid human reply `approve <digest>` found there. Returns the ids recorded."""
   206	    from gate import carriers
   207	    root = Path(root)
   208	    log = read_log(root)
   209	    cards = [r for r in log if r.get("kind") == "card"]
   210	    if not cards:
   211	        return []
   212	    card = cards[-1]
   213	    reader = reader or carriers.slack_replies
   214	    try:
   215	        msgs = reader(card["channel"], str(card["ts"]))
   216	    except Exception:
   217	        return []
   218	    done: list[str] = []
   219	    st = status(root, reader=reader)
   220	    for spec in RECORDS:
   221	        if st[spec["id"]]["state"] == "recorded":
   222	            continue
   223	        digest = digest_for(root, spec)
   224	        for m in msgs:
   225	            text = str(m.get("text", ""))
   226	            if digest in text.lower():
   227	                try:
   228	                    record(root, spec["id"], channel=card["channel"], thread_ts=str(card["ts"]), ts=str(m["ts"]), reader=reader)
   229	                    done.append(spec["id"])
   230	                    break
   231	                except ValueError:
   232	                    continue
   233	    return done
   234	
   235	
   236	def outstanding_from_files(root: Path) -> list[dict]:
   237	    """Items each package left for a person: HUMAN-needed.json, human-open.json, c1-waiting.json and the H2 sheet."""
   238	    root = Path(root)
   239	    base = root / O
   240	    out: list[dict] = []
   241	    for p in sorted(base.rglob("HUMAN-needed.json")) + sorted(base.rglob("human-open.json")):
   242	        try:
   243	            d = json.loads(p.read_text(encoding="utf-8"))
   244	        except (OSError, ValueError):
   245	            continue
   246	        rel = p.relative_to(root).as_posix()
   247	        items = d.get("to_do") or d.get("items") or []
   248	        pipe = p.relative_to(base).parts[0]
   249	        for it in items:
   250	            iid = it.get("id", "?")
   251	            status_text = str(it.get("status", d.get("status", "OPEN"))).lower()
   252	            if status_text.startswith(("done", "closed", "ok")):
   253	                continue
   254	            out.append({"kind": "outstanding", "id": f"{pipe}:{iid}", "rubric": [it["rubric"]] if it.get("rubric") else [],
   255	                        "source": rel, "who": it.get("who") or it.get("supplies") or "a person",
   256	                        "what": str(it.get("what", ""))[:400], "carrier": "own"})
   257	    c1 = base / "intel" / "c1-waiting.json"
   258	    if c1.is_file():
   259	        d = json.loads(c1.read_text(encoding="utf-8"))
   260	        if d.get("status") == "waiting_on_person":
   261	            out.append({"kind": "outstanding", "id": "intel:C1-watchlist", "rubric": ["C1"], "source": c1.relative_to(root).as_posix(),
   262	                        "who": "Alex, Meagan or Devin", "what": d.get("human_step", ""), "carrier": "own"})
   263	    return out
   264	
   265	
   266	def _write(root: Path, rows: list[dict]) -> None:
   267	    body = b"".join(canonical_json(r) + b"\n" for r in rows)
   268	    atomic_write_bytes(Path(root) / LOG, body)
   269	
   270	
     1	"""The offline review index: `O/review.html` and `O/manifest.json`.
     2	
     3	One page that lists every example output of acceptance-01 and the evidence behind the score, each by its relative path
     4	and SHA-256, so a reviewer can open it with no network and no server. The page uses no script and no outside file.
     5	`check` reads the page back and proves three things from the bytes: every link resolves to a file, every link's
     6	SHA-256 equals the file's, and every manifest entry is linked.
     7	
     8	Phase 1 runs before the checks and lists O only. Phase 2 runs after the score is written and adds the evidence files.
     9	`score.json` is not linked (it holds this index's result); `manifest.json` carries `o_digest`, the digest of O.
    10	"""
    11	from __future__ import annotations
    12	
    13	import html
    14	import json
    15	import os
    16	import posixpath
    17	from html.parser import HTMLParser
    18	from pathlib import Path
    19	
    20	from _lib.atomic import atomic_write_bytes, atomic_write_json
    21	from _lib.hashing import sha256_bytes, sha256_file, sha256_json
    22	
    23	ACCEPT = "acceptance-01"
    24	SKIP_NAMES = {"review.html", "manifest.json", ".DS_Store"}
    25	SKIP_DIRS = {"__pycache__"}
    26	KINDS = {".mp4": "video", ".png": "image", ".jpg": "image", ".html": "page", ".md": "text", ".txt": "text", ".json": "data",
    27	         ".jsonl": "data", ".vtt": "captions", ".eml": "email", ".jsonld": "data", ".xml": "data", ".fp": "data"}
    28	GROUP_ORDER = ["day01", "product", "stills", "week", "calendar", "intel", "aeo", "email", "learning"]
    29	
    30	
    31	def o_files(O: Path) -> list[Path]:
    32	    out = []
    33	    for dp, dn, fn in os.walk(O):
    34	        dn[:] = sorted(d for d in dn if d not in SKIP_DIRS)
    35	        for f in sorted(fn):
    36	            if f in SKIP_NAMES and Path(dp) == O:
    37	                continue
    38	            if f == ".DS_Store":
    39	                continue
    40	            out.append(Path(dp) / f)
    41	    return out
    42	
    43	
    44	def a_files(root: Path) -> list[Path]:
    45	    A = root / "08-audit" / ACCEPT
    46	    out = []
    47	    for name in ("scorecard.md", "astra-scorecard.md", "decisions.jsonl"):
    48	        if (A / name).is_file():
    49	            out.append(A / name)
    50	    if (A / "checks").is_dir():
    51	        out += sorted((A / "checks").glob("*.json"))
    52	    for extra in (root / "08-audit" / "findings.jsonl",):
    53	        if extra.is_file():
    54	            out.append(extra)
    55	    return out
    56	
    57	
    58	def rel_to(O: Path, p: Path) -> str:
    59	    return posixpath.relpath(p.resolve().as_posix(), O.resolve().as_posix())
    60	
    61	
    62	def entry(O: Path, p: Path) -> dict:
    63	    return {"path": rel_to(O, p), "sha256": sha256_file(p), "bytes": p.stat().st_size,
    64	            "kind": KINDS.get(p.suffix.lower(), "file")}
    65	
    66	
    67	def o_digest(entries: list[dict]) -> str:
    68	    return sha256_json(sorted((e["path"], e["sha256"]) for e in entries))
    69	
    70	
    71	def digest_of_outputs(root: Path) -> str:
    72	    """The digest the Astra scorecard and the HG8 second pass compare: O without the index files."""
    73	    O = Path(root) / "07-outputs" / ACCEPT
    74	    return o_digest([entry(O, p) for p in o_files(O)])
    75	
    76	
    77	def group(path: str) -> str:
    78	    head = path.split("/", 1)[0]
    79	    if head.startswith(".."):
    80	        return "evidence"
    81	    return head if "/" in path else "top level"
    82	
    83	
    84	def _fmt(n: int) -> str:
    85	    for u in ("B", "KB", "MB", "GB"):
    86	        if n < 1024 or u == "GB":
    87	            return f"{n:.0f} {u}" if u == "B" else f"{n:.1f} {u}"
    88	        n /= 1024
    89	    return f"{n} B"
    90	
    91	
    92	CSS = """
    93	:root{--canvas:#050505;--card:#0f0f0f;--edge:#191919;--rule:#282828;--muted:#7a7a7a;--support:#9b9b9b;--heading:#fafafa;--accent:#847dff;--ok:#9bd7b0;--bad:#ff8c8c;--wait:#f3c969}
    94	@media (prefers-color-scheme:light){:root{--canvas:#fafafa;--card:#fff;--edge:#ececec;--rule:#d8d8d8;--muted:#6b6b6b;--support:#4a4a4a;--heading:#0a0a0a;--accent:#4f46e5;--ok:#1d6b3a;--bad:#a31515;--wait:#8a6100}}
    95	*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
    96	body{margin:0;background:var(--canvas);color:var(--support);font:15px/1.55 -apple-system,"Helvetica Neue",Arial,sans-serif}
    97	main{max-width:1100px;margin:0 auto;padding:40px 16px 96px}
    98	h1{font:300 clamp(34px,6vw,56px)/1.05 "Cormorant Garamond",Georgia,serif;color:var(--heading);margin:0 0 8px;letter-spacing:-.01em}
    99	h2{font:400 22px/1.2 "Cormorant Garamond",Georgia,serif;color:var(--heading);margin:44px 0 12px}
   100	p{margin:6px 0}.lede{max-width:70ch}
   101	.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px;margin:24px 0}
   102	.tile{background:var(--card);border:1px solid var(--edge);border-radius:14px;padding:14px 16px}
   103	.tile b{display:block;font:300 34px/1 "Cormorant Garamond",Georgia,serif;color:var(--heading)}
   104	.tile span{font-size:12px;color:var(--muted);text-transform:uppercase;letter-spacing:.08em}
   105	details{background:var(--card);border:1px solid var(--edge);border-radius:14px;margin:10px 0;padding:0 16px}
   106	summary{cursor:pointer;padding:14px 0;color:var(--heading);font-weight:500;list-style:none}
   107	summary::-webkit-details-marker{display:none}summary small{color:var(--muted);font-weight:400;margin-left:8px}
   108	table{width:100%;border-collapse:collapse;font-size:13px;margin:0 0 14px}
   109	th{text-align:left;color:var(--muted);font-weight:400;font-size:11px;text-transform:uppercase;letter-spacing:.08em;padding:6px 8px;border-bottom:1px solid var(--rule)}
   110	td{padding:7px 8px;border-bottom:1px solid var(--edge);vertical-align:top;word-break:break-word}
   111	td.n,th.n{text-align:right;white-space:nowrap}td.h{font:12px ui-monospace,Menlo,monospace;color:var(--muted)}
   112	a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}a:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
   113	.ok{color:var(--ok)}.bad{color:var(--bad)}.wait{color:var(--wait)}
   114	code{font:12px ui-monospace,Menlo,monospace;color:var(--heading)}
   115	.scroll{overflow-x:auto}
   116	"""
   117	
   118	
   119	def _row_link(e: dict) -> str:
   120	    p = e["path"]
   121	    return (f'<tr><td><a href="{html.escape(p, quote=True)}" data-sha256="{e["sha256"]}">{html.escape(p)}</a></td>'
   122	            f'<td>{e["kind"]}</td><td class="n">{_fmt(e["bytes"])}</td><td class="h" title="{e["sha256"]}">{e["sha256"][:16]}</td></tr>')
   123	
   124	
   125	def render(O: Path, files: list[dict], evidence: list[dict], digest: str, summary: dict | None, waiting: list[dict]) -> str:
   126	    groups: dict[str, list[dict]] = {}
   127	    for e in files:
   128	        groups.setdefault(group(e["path"]), []).append(e)
   129	    names = [g for g in GROUP_ORDER if g in groups] + sorted(g for g in groups if g not in GROUP_ORDER)
   130	    parts = [f"<!doctype html><html lang=en><head><meta charset=utf-8><meta name=viewport content=\"width=device-width,initial-scale=1\">"
   131	             f"<title>Acceptance 01 review</title><style>{CSS}</style></head><body><main>",
   132	             "<h1>Acceptance 01 review</h1>",
   133	             "<p class=lede>Every example output, by relative path and SHA-256. Open this page from the folder it sits in. "
   134	             "It needs no network, no script and no server. Footage is rehearsal footage, labelled internal rehearsal.</p>"]
   135	    tiles = [(str(len(files)), "output files"), (_fmt(sum(e["bytes"] for e in files)), "total size"), (digest[:12], "outputs digest")]
   136	    if summary:
   137	        t = summary["totals"]
   138	        tiles = [(f'{t["earned"]} / {t["possible"]}', "score (pass 98)"), (f'{t["gates_green"]} / {t["gates_total"]}', "hard gates green"),
   139	                 (str(len(t["waiting_on_person"])), "rows waiting on a person")] + tiles
   140	    parts.append("<div class=tiles>" + "".join(f"<div class=tile><b>{html.escape(a)}</b><span>{html.escape(b)}</span></div>" for a, b in tiles) + "</div>")
   141	    if summary:
   142	        t = summary["totals"]
   143	        res = "PASS" if t["pass"] else "NOT PASSED"
   144	        parts.append(f"<p>Run <code>{html.escape(summary['run_id'])}</code> finished {html.escape(summary['finished_at'])} UTC. Result: "
   145	                     f"<b class={'ok' if t['pass'] else 'bad'}>{res}</b>. Failed rows: {html.escape(', '.join(t['failed_rows']) or 'none')}.</p>")
   146	    if waiting:
   147	        parts.append("<h2>Waiting on a person</h2><div class=scroll><table><tr><th>Record<th>Who<th>What they supply</tr>")
   148	        for w in waiting:
   149	            parts.append(f"<tr><td><code>{html.escape(str(w.get('id', '')))}</code><td>{html.escape(', '.join(w.get('who') or []) if isinstance(w.get('who'), list) else str(w.get('who', '')))}"
   150	                         f"<td>{html.escape(str(w.get('what', ''))[:260])}</tr>")
   151	        parts.append("</table></div>")
   152	    parts.append("<h2>Example outputs</h2>")
   153	    for g in names:
   154	        es = groups[g]
   155	        size = sum(e["bytes"] for e in es)
   156	        parts.append(f"<details{' open' if g == 'day01' else ''}><summary>{html.escape(g)}<small>{len(es)} files, {_fmt(size)}</small></summary>"
   157	                     "<div class=scroll><table><tr><th>Path<th>Kind<th class=n>Size<th>SHA-256</tr>" + "".join(_row_link(e) for e in es) + "</table></div></details>")
   158	    if evidence:
   159	        parts.append("<h2>Evidence behind the score</h2>"
   160	                     f"<details open><summary>checks, scorecard, decisions<small>{len(evidence)} files</small></summary>"
   161	                     "<div class=scroll><table><tr><th>Path<th>Kind<th class=n>Size<th>SHA-256</tr>" + "".join(_row_link(e) for e in evidence) + "</table></div></details>")
   162	    parts.append(f"<p style=\"margin-top:40px;font-size:12px;color:var(--muted)\">Outputs digest <code>{digest}</code>. "
   163	                 "Check the page against the files: <code>bin/engine verify index-check</code>.</p></main></body></html>")
   164	    return "".join(parts)
   165	
   166	
   167	def build(root: Path, phase: int = 1, summary: dict | None = None, waiting: list[dict] | None = None) -> dict:
   168	    root = Path(root)
   169	    O = root / "07-outputs" / ACCEPT
   170	    O.mkdir(parents=True, exist_ok=True)

codex
I found two trust boundaries to test: I2 reads reported verdict scores without checking the ballot numbers or candidate bytes, and I4 hashes transcripts but trusts the scorecard’s claims about their contents. I’m also checking a possible H1 false failure on genuine zero counts.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/measure/verify.py && nl -ba 03-pipelines/measure/tests/test_measure.py | sed -n '1,260p' && nl -ba 03-pipelines/measure/cli.py | sed -n '1,210p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""H1 checks: the measure pipeline's own proof. `engine verify H1` (P13) imports `run_h1`.
     2	
     3	Every check recomputes from the stored rows. Nothing here trusts a flag the importer wrote, except where a
     4	flag is the thing being checked (the `disputed` mark must be on both rows of a conflict).
     5	"""
     6	from __future__ import annotations
     7	
     8	from datetime import datetime, timezone
     9	
    10	from _lib.data import Store
    11	
    12	from .definitions import METRIC_NAMES, METRICS, WINDOWS
    13	from .store import is_missed
    14	from .windows import age_hours, classify, closed_windows, parse_ts
    15	
    16	MIN_POSTS = 10
    17	
    18	
    19	def _c(name: str, ok: bool, detail: str, **extra) -> dict:
    20	    return {"name": name, "ok": bool(ok), "detail": detail, **extra}
    21	
    22	
    23	def check_joins(store: Store, rehearsal: bool) -> dict:
    24	    """Every post joins to a spec and its script; every metric row joins to a post. An orphan fails."""
    25	    posts = store.current("posts", rehearsal=rehearsal)
    26	    specs = store.current("specs", rehearsal=rehearsal)
    27	    scripts = {s["id"] for s in store.current("scripts", rehearsal=rehearsal)}
    28	    if rehearsal is False:
    29	        scripts |= {s["id"] for s in store.current("scripts", rehearsal=False)}
    30	    spec_by_post = {s.get("post_id"): s for s in specs if s.get("post_id")}
    31	    pids = {p["id"] for p in posts}
    32	    bad = []
    33	    for p in posts:
    34	        sp = spec_by_post.get(p["id"])
    35	        if sp is None:
    36	            bad.append(f"post {p['id']} has no spec (orphan post)")
    37	        elif not sp.get("script_id") or sp["script_id"] not in scripts:
    38	            bad.append(f"post {p['id']}: its spec {sp['id']} names no known script")
    39	        elif p.get("script_id") and p["script_id"] != sp["script_id"]:
    40	            bad.append(f"post {p['id']}: post.script_id and spec.script_id disagree")
    41	    for m in store.current("metrics", rehearsal=rehearsal):
    42	        if m["post_id"] not in pids:
    43	            bad.append(f"metrics row {m['id']} names post {m['post_id']}, which does not exist (orphan metric)")
    44	    return _c("posts join to their spec and script; no orphan post or metric", not bad,
    45	              f"{len(posts)} posts, {len(specs)} specs; " + ("every post joins" if not bad else "; ".join(bad[:5])),
    46	              problems=bad)
    47	
    48	
    49	def check_coverage(store: Store, rehearsal: bool, min_posts: int = MIN_POSTS, *, demo: bool | None = None) -> dict:
    50	    """The replay must hold `min_posts` posts with three snapshots. A live store reports its count and is not held to the replay size."""
    51	    demo = rehearsal if demo is None else demo
    52	    full = set()
    53	    by: dict[str, set] = {}
    54	    for m in store.current("metrics", rehearsal=rehearsal):
    55	        if m.get("window") and not is_missed(m):
    56	            by.setdefault(m["post_id"], set()).add(m["window"])
    57	    # a "snapshot" is a row for the window: a real read or an explicit missed row; 'three snapshots' needs all three
    58	    rows: dict[str, set] = {}
    59	    for m in store.current("metrics", rehearsal=rehearsal):
    60	        if m.get("window"):
    61	            rows.setdefault(m["post_id"], set()).add(m["window"])
    62	    full = {p for p, w in rows.items() if w >= set(WINDOWS)}
    63	    real3 = {p for p, w in by.items() if w >= set(WINDOWS)}
    64	    return _c(f"at least {min_posts} posts with three snapshots (24h, 48h, 7d)", (not demo or (len(full) >= min_posts and len(real3) >= min_posts)),
    65	              f"{len(full)} posts hold three snapshot rows; {len(real3)} of them have three real reads",
    66	              posts_with_three_rows=len(full), posts_with_three_real_reads=len(real3))
    67	
    68	
    69	def check_metric_fields(store: Store, rehearsal: bool, *, demo: bool | None = None) -> dict:
    70	    """Every metric that holds a value also holds numerator, denominator, source, timezone and window. The replay must hold some."""
    71	    demo = rehearsal if demo is None else demo
    72	    bad, cells = [], 0
    73	    for m in store.current("metrics", rehearsal=rehearsal):
    74	        d = m.get("data") or {}
    75	        if is_missed(m):
    76	            if any(m.get(k) is not None for k in METRIC_NAMES):
    77	                bad.append(f"{m['id']}: a missed-window row holds a value")
    78	            if not d.get("reason"):
    79	                bad.append(f"{m['id']}: a missed-window row has no reason")
    80	            continue
    81	        meta, nums, dens = d.get("metric_meta") or {}, m.get("numerators") or {}, m.get("denominators") or {}
    82	        for k in METRIC_NAMES:
    83	            v = m.get(k)
    84	            if v is None:
    85	                if (meta.get(k) or {}).get("status") != "unavailable" or not (meta.get(k) or {}).get("reason"):
    86	                    bad.append(f"{m['id']}.{k}: null but not marked unavailable with a reason")
    87	                if k in nums or k in dens:
    88	                    bad.append(f"{m['id']}.{k}: unavailable but holds a numerator or denominator")
    89	                continue
    90	            cells += 1
    91	            mt = meta.get(k) or {}
    92	            for need, got in (("numerator", nums.get(k)), ("denominator", dens.get(k)), ("source", mt.get("source")),
    93	                              ("timezone", mt.get("timezone")), ("native_window", mt.get("native_window"))):
    94	                if got is None or got == "":
    95	                    bad.append(f"{m['id']}.{k}: no {need}")
    96	            if m.get("window") and mt.get("window") != m.get("window"):
    97	                bad.append(f"{m['id']}.{k}: metric window {mt.get('window')!r} != row window {m.get('window')!r}")
    98	            if mt.get("status") != "ok":
    99	                bad.append(f"{m['id']}.{k}: holds a value but is not marked ok")
   100	            n, de = nums.get(k), dens.get(k)
   101	            if isinstance(n, (int, float)) and isinstance(de, (int, float)) and de:
   102	                kind = METRICS[k].kind
   103	                if kind == "count" and n != v:
   104	                    bad.append(f"{m['id']}.{k}: count {v} != numerator {n}")
   105	                if kind == "ratio" and abs(n / de - v) > 1.0 / de + 1e-6:
   106	                    bad.append(f"{m['id']}.{k}: {n}/{de} does not give {v}")
   107	                if kind == "mean" and abs(n / de - v) > 0.01:
   108	                    bad.append(f"{m['id']}.{k}: {n}/{de} does not give {v}")
   109	            elif de == 0:
   110	                bad.append(f"{m['id']}.{k}: denominator is zero")
   111	    return _c("every metric holds numerator, denominator, source, timezone and window", (cells > 0 or not demo) and not bad,
   112	              f"{cells} metric values checked" + ("" if not bad else "; " + "; ".join(bad[:5])), problems=bad, cells=cells)
   113	
   114	
   115	def check_unavailable(store: Store, rehearsal: bool, *, demo: bool | None = None) -> dict:
   116	    """A missing metric is null and says so; never zero. Counts how many show 'unavailable'.
   117	    `demo` (default: the rehearsal store) also requires that the replay shows at least one unavailable cell; live data
   118	    need not contain one."""
   119	    demo = rehearsal if demo is None else demo
   120	    n_un, zeros = 0, []
   121	    for m in store.current("metrics", rehearsal=rehearsal):
   122	        meta = (m.get("data") or {}).get("metric_meta") or {}
   123	        for k in METRIC_NAMES:
   124	            if is_missed(m):
   125	                continue
   126	            if m.get(k) is None:
   127	                n_un += 1
   128	            elif m[k] == 0 and (meta.get(k) or {}).get("status") != "ok":
   129	                zeros.append(f"{m['id']}.{k}")
   130	    return _c("a missing metric is 'unavailable', never zero", (n_un > 0 or not demo) and not zeros,
   131	              f"{n_un} unavailable cells in read rows; zeros standing in for a missing read: {len(zeros)}", unavailable=n_un, zeros=zeros)
   132	
   133	
   134	def check_windows(store: Store, rehearsal: bool, now: datetime | None = None, *, demo: bool | None = None) -> dict:
   135	    """The window of every row follows from its age; a late read never sits in a window; a closed window with no read has a missed row."""
   136	    demo = rehearsal if demo is None else demo
   137	    now = now or datetime.now(timezone.utc)
   138	    posts = {p["id"]: p for p in store.current("posts", rehearsal=rehearsal) if p.get("posted_at")}
   139	    rows = store.current("metrics", rehearsal=rehearsal)
   140	    bad, strays, filled = [], 0, {}
   141	    for m in rows:
   142	        p = posts.get(m["post_id"])
   143	        if p is None or is_missed(m):
   144	            continue
   145	        try:
   146	            age = age_hours(p["posted_at"], m["captured_at"])
   147	        except (ValueError, TypeError, AttributeError):
   148	            bad.append(f"{m['id']}: the post time or the read time is not a timezone-aware ISO time")
   149	            continue
   150	        w = classify(age)
   151	        if (m.get("window") or None) != w:
   152	            bad.append(f"{m['id']}: read at {age:.1f}h is in window {w!r} but the row says {m.get('window')!r}")
   153	        if m.get("window") is None:
   154	            strays += 1
   155	        else:
   156	            filled[(m["post_id"], m["window"])] = True
   157	    for pid, p in posts.items():
   158	        try:
   159	            closed = closed_windows(p["posted_at"], now)
   160	        except (ValueError, TypeError, AttributeError):
   161	            bad.append(f"post {pid}: the publication time {p['posted_at']!r} is not a timezone-aware ISO time")
   162	            continue
   163	        for w in closed:
   164	            if not filled.get((pid, w)) and not any(r["post_id"] == pid and r.get("window") == w and is_missed(r) for r in rows):
   165	                bad.append(f"post {pid}: window {w} is over, holds no read and has no missed row")
   166	    missed = sum(1 for r in rows if is_missed(r))
   167	    return _c("a late first read does not fill a missed window", not bad and (not demo or (strays >= 1 and missed >= 1)),
   168	              f"{strays} late reads kept with no window, {missed} missed-window rows; " + ("windows follow the age of every read" if not bad else "; ".join(bad[:4])),
   169	              problems=bad, strays=strays, missed=missed)
   170	
   171	
   172	def check_dedupe_and_conflicts(store: Store, rehearsal: bool, *, demo: bool | None = None) -> dict:
   173	    demo = rehearsal if demo is None else demo
   174	    rows = [m for m in store.current("metrics", rehearsal=rehearsal) if m.get("window") and not is_missed(m)]
   175	    seen: dict[tuple, str] = {}
   176	    dups = []
   177	    groups: dict[tuple, list[dict]] = {}
   178	    for m in rows:
   179	        sig = (m["post_id"], m["window"], m["source"], tuple(m.get(k) for k in METRIC_NAMES))
   180	        if sig in seen:
   181	            dups.append(f"{m['id']} repeats {seen[sig]}")
   182	        seen[sig] = m["id"]
   183	        groups.setdefault((m["post_id"], m["window"]), []).append(m)
   184	    conflicts, unflagged = 0, []
   185	    for g, rs in groups.items():
   186	        if len(rs) < 2:
   187	            continue
   188	        differ = any(a.get(k) is not None and b.get(k) is not None and a[k] != b[k]
   189	                     for i, a in enumerate(rs) for b in rs[i + 1:] for k in METRIC_NAMES)
   190	        if differ:
   191	            conflicts += 1
   192	            unflagged += [r["id"] for r in rs if not (r.get("data") or {}).get("disputed")]
   193	    return _c("duplicate imports dedupe; conflicting readings both stay, both marked disputed",
   194	              not dups and not unflagged and (conflicts >= 1 or not demo),
   195	              f"exact repeats left in the store: {len(dups)}; conflicting groups: {conflicts}, all rows marked disputed: {not unflagged}",
   196	              repeats=dups, conflict_groups=conflicts, unflagged=unflagged)
   197	
   198	
   199	def check_hold_provenance(store: Store, rehearsal: bool) -> dict:
   200	    """3-second hold comes from a hold field only; never from average watch time."""
   201	    ok_fields = set(METRICS["three_sec_hold"].fields)
   202	    bad, n = [], 0
   203	    for m in store.current("metrics", rehearsal=rehearsal):
   204	        if is_missed(m) or m.get("three_sec_hold") is None:
   205	            continue
   206	        n += 1
   207	        f = (((m.get("data") or {}).get("metric_meta") or {}).get("three_sec_hold") or {}).get("field")
   208	        if f not in ok_fields:
   209	            bad.append(f"{m['id']}: hold filled from {f!r}")
   210	        if m["source"] in ("tiktok_studio_csv", "youtube_analytics"):
   211	            bad.append(f"{m['id']}: {m['source']} has no hold field yet holds a hold")
   212	    return _c("hold is never inferred from average watch", not bad, f"{n} hold values, each from a hold field" if not bad else "; ".join(bad[:4]),
   213	              problems=bad)
   214	
   215	
   216	def run_h1(store: Store | None = None, *, rehearsal: bool = True, now: datetime | None = None) -> dict:
   217	    """The H1 report. `rehearsal=True` checks the replay data (the only data before launch)."""
   218	    store = store or Store()
   219	    if now is None:                       # the replay's own clock: every window of every post is over
   220	        now = parse_ts("2026-11-19T12:00:00Z") if rehearsal else datetime.now(timezone.utc)
   221	    checks = [check_joins(store, rehearsal), check_coverage(store, rehearsal), check_metric_fields(store, rehearsal),
   222	              check_unavailable(store, rehearsal), check_windows(store, rehearsal, now),
   223	              check_dedupe_and_conflicts(store, rehearsal), check_hold_provenance(store, rehearsal)]
   224	    try:
   225	        from learn import lift
   226	        checks.append(lift.seeded_check())
   227	    except ImportError as e:             # learn is a sibling package; its absence is a failure, not a skip
   228	        checks.append(_c("lift normalisation equals a hand calculation", False, f"learn.lift not importable: {e}"))
   229	    return {"id": "H1", "ok": all(c["ok"] for c in checks), "store": "rehearsal" if rehearsal else "live",
   230	            "checks": checks, "failed": [c["name"] for c in checks if not c["ok"]]}
     1	"""Measure (P11) in a throwaway store: windows, parsers, replay, late read, dedupe, conflict, unavailable, orphan, hold, H1."""
     2	from __future__ import annotations
     3	
     4	import json
     5	import tempfile
     6	import unittest
     7	from datetime import datetime, timezone
     8	from pathlib import Path
     9	
    10	from _lib.data import Store
    11	from measure import business, normalise, parsers, replay, store as mstore, windows
    12	from measure.verify import run_h1
    13	
    14	NOW = datetime(2026, 11, 19, 12, 0, tzinfo=timezone.utc)
    15	
    16	
    17	class Windows(unittest.TestCase):
    18	    def test_boundaries(self):
    19	        c = windows.classify
    20	        self.assertIsNone(c(23.9))                 # early: never counts
    21	        self.assertEqual(c(24.0), "24h")
    22	        self.assertEqual(c(30.0), "24h")
    23	        self.assertIsNone(c(30.1))                 # past tolerance
    24	        self.assertEqual(c(48.5), "48h")
    25	        self.assertIsNone(c(41.0))                 # the late first read in the replay
    26	        self.assertEqual(c(168), "7d")
    27	        self.assertEqual(c(180), "7d")
    28	        self.assertIsNone(c(180.5))
    29	
    30	    def test_age_counts_from_publication(self):
    31	        self.assertAlmostEqual(windows.age_hours("2026-10-24T18:00:00Z", "2026-10-25T18:30:00-07:00"), 24.5 + 7)
    32	        with self.assertRaises(ValueError):
    33	            windows.parse_ts("2026-10-24T18:00:00")
    34	
    35	
    36	class Parsers(unittest.TestCase):
    37	    def ig(self, **over):
    38	        vals = {"views": 1000, "reels_skip_rate": 0.4, "ig_reels_avg_watch_time": 8000, "ig_reels_video_view_total_time": 8000000,
    39	                "saved": 10, "shares": 5, "follows": 1}
    40	        vals.update(over)
    41	        return {"media_id": "m1", "captured_at": "2026-10-25T18:00:00Z", "timezone": "UTC",
    42	                "data": [{"name": k, "values": [{"value": v}]} for k, v in vals.items() if v is not None]}
    43	
    44	    def test_hold_is_one_minus_skip_with_numerator(self):
    45	        (r,), errs = parsers.parse_ig(self.ig())
    46	        self.assertEqual(errs, [])
    47	        c = r.values["three_sec_hold"]
    48	        self.assertAlmostEqual(c["value"], 0.6)
    49	        self.assertEqual((c["numerator"], c["denominator"]), (600, 1000))
    50	        self.assertEqual(c["field"], "reels_skip_rate")
    51	
    52	    def test_hold_never_from_average_watch(self):
    53	        (r,), _ = parsers.parse_ig(self.ig(reels_skip_rate=None))
    54	        self.assertNotIn("three_sec_hold", r.values)
    55	        self.assertIn("avg_watch_s", r.values)          # watch time is there; hold is not guessed from it
    56	        self.assertIn("three_sec_hold", r.unavailable)
    57	
    58	    def test_missing_metric_is_unavailable_not_zero(self):
    59	        (r,), _ = parsers.parse_ig(self.ig(ig_reels_avg_watch_time=None, ig_reels_video_view_total_time=None))
    60	        self.assertNotIn("avg_watch_s", r.values)
    61	        self.assertEqual(normalise.display("avg_watch_s", None), "unavailable")
    62	
    63	    def test_bad_record_is_an_error_not_a_zero(self):
    64	        out, errs = parsers.parse_ig(self.ig(reels_skip_rate=40))      # a percent where a fraction is required
    65	        self.assertEqual(out, [])
    66	        self.assertEqual(len(errs), 1)
    67	        out, errs = parsers.parse_ig(self.ig(views=-3))
    68	        self.assertEqual((out, len(errs)), ([], 1))
    69	
    70	    def test_timezone_is_required(self):
    71	        d = self.ig()
    72	        d["timezone"] = ""
    73	        out, errs = parsers.parse_ig(d)
    74	        self.assertEqual(out, [])
    75	        self.assertIn("timezone", errs[0])
    76	
    77	    def test_manual_record_needs_confirmation(self):
    78	        rec = {"native_id": "x", "platform": "tiktok", "captured_at": "2026-10-29T20:00:00Z", "timezone": "UTC",
    79	               "confirmation": {"mode": "fixture", "confirmed": True}, "fields": {"views": 10}}
    80	        out, errs = parsers.parse_manual(rec)                      # fixture mode only inside the rehearsal
    81	        self.assertEqual((out, len(errs)), ([], 1))
    82	        out, errs = parsers.parse_manual(rec, allow_fixture=True)
    83	        self.assertEqual((len(out), errs), (1, []))
    84	        rec["confirmation"] = {"mode": "human", "confirmed": False}
    85	        out, errs = parsers.parse_manual(rec)
    86	        self.assertEqual((out, len(errs)), ([], 1))
    87	
    88	    def test_tiktok_has_no_hold(self):
    89	        csv_text = "Video ID,Video title,Video views,Shares,Saves,New followers,Average watch time (s),Total play time (s)\nt1,x,100,5,6,1,7.0,700\n"
    90	        (r,), errs = parsers.parse_tiktok_csv(csv_text, captured_at="2026-10-25T18:00:00Z", timezone="UTC")
    91	        self.assertEqual(errs, [])
    92	        self.assertNotIn("three_sec_hold", r.values)
    93	
    94	
    95	class Hardening(unittest.TestCase):
    96	    """The review's defects: bad input must read unavailable or refuse with a reason, never crash and never turn into zero."""
    97	
    98	    def test_timezone_must_be_a_real_iana_name(self):
    99	        d = {"media_id": "m1", "captured_at": "2026-10-25T18:00:00Z", "timezone": "Mars/Olympus",
   100	             "data": [{"name": "views", "values": [{"value": 5}]}]}
   101	        out, errs = parsers.parse_ig(d)
   102	        self.assertEqual(out, [])
   103	        self.assertIn("IANA", errs[0])
   104	        d["timezone"] = "America/Los_Angeles"
   105	        self.assertEqual(len(parsers.parse_ig(d)[0]), 1)
   106	
   107	    def test_tiktok_without_capture_time_or_timezone_is_an_error_not_a_crash(self):
   108	        csv_text = "Video ID,Video views\nt1,100\n"
   109	        out, errs = parsers.parse_file("tiktok_studio_csv", csv_text)
   110	        self.assertEqual(out, [])
   111	        self.assertEqual(len(errs), 1)
   112	        out, errs = parsers.parse_tiktok_csv(csv_text, captured_at="2026-10-25T18:00:00Z", timezone="Nowhere/Land")
   113	        self.assertEqual((out, len(errs)), ([], 1))
   114	
   115	    def test_confirmation_needs_a_reference(self):
   116	        rec = {"native_id": "x", "platform": "tiktok", "captured_at": "2026-10-29T20:00:00Z", "timezone": "UTC",
   117	               "confirmation": {"mode": "human", "confirmed": True}, "fields": {"views": 10}}
   118	        out, errs = parsers.parse_manual(rec)
   119	        self.assertEqual((out, len(errs)), ([], 1))
   120	        self.assertIn("ref", errs[0])
   121	        rec["confirmation"]["ref"] = "checked against screenshot 3 by a person"
   122	        self.assertEqual(len(parsers.parse_manual(rec)[0]), 1)
   123	
   124	    def test_youtube_hold_is_never_inferred_from_average_view_duration(self):
   125	        (r,), errs = parsers.parse_youtube({"video_id": "v1", "captured_at": "2026-10-25T18:00:00Z", "timezone": "UTC",
   126	                                            "rows": {"views": 100, "averageViewDuration": 20, "estimatedMinutesWatched": 33.3}})
   127	        self.assertEqual(errs, [])
   128	        self.assertNotIn("three_sec_hold", r.values)
   129	        self.assertIn("three_sec_hold", r.unavailable)
   130	        self.assertIn("avg_watch_s", r.values)
   131	
   132	    def test_naive_post_time_is_an_orphan_not_a_crash(self):
   133	        t = tempfile.TemporaryDirectory(prefix="measure-naive-")
   134	        self.addCleanup(t.cleanup)
   135	        st = Store(Path(t.name) / "root")
   136	        st.ensure_files()
   137	        replay.run(st, log=lambda m: None)
   138	        idx = {("instagram", "naive-1"): {"id": "p-naive", "posted_at": "2026-11-01T18:00:00"}}
   139	        (r,), _ = parsers.parse_ig({"media_id": "naive-1", "captured_at": "2026-11-05T18:00:00Z", "timezone": "UTC",
   140	                                    "data": [{"name": "views", "values": [{"value": 5}]}]})
   141	        orig = mstore.post_index
   142	        mstore.post_index = lambda store, rehearsal: idx
   143	        try:
   144	            rep = mstore.ingest(st, [r], rehearsal=True)
   145	        finally:
   146	            mstore.post_index = orig
   147	        self.assertEqual((rep["written"], len(rep["orphans"])), (0, 1))
   148	        self.assertIn("timezone-aware", rep["orphans"][0]["reason"])
   149	
   150	    def test_bad_now_is_a_clean_message(self):
   151	        from measure import cli
   152	        class A:
   153	            now = "2026-11-19T09:00:00"
   154	        with self.assertRaises(SystemExit) as cm:
   155	            cli._now(A())
   156	        self.assertIn("timezone", str(cm.exception))
   157	        A.now = "2026-11-19T09:00:00Z"
   158	        self.assertEqual(cli._now(A()), datetime(2026, 11, 19, 9, tzinfo=timezone.utc))
   159	
   160	
   161	class BusinessExport(unittest.TestCase):
   162	    def load(self, text: str, now=NOW):
   163	        t = tempfile.TemporaryDirectory(prefix="measure-biz-")
   164	        self.addCleanup(t.cleanup)
   165	        root = Path(t.name)
   166	        (root / "data").mkdir()
   167	        if text is not None:
   168	            (root / "data" / "business_export.json").write_text(text)
   169	        return business.load(root, now=now)
   170	
   171	    def test_missing_file_is_all_unavailable(self):
   172	        r = self.load(None)
   173	        self.assertFalse(r["present"])
   174	        self.assertTrue(all(v is None for v in r["values"].values()))
   175	
   176	    def test_nan_infinity_negative_bool_string_and_fraction_are_refused(self):
   177	        r = self.load('{"as_of":"2026-11-19T00:00:00Z","paid_pilots":NaN,"accepted_work":Infinity,"cash_collected_usd":-5,'
   178	                      '"booked_calls":1.5,"attribution":{"direct":true,"self_reported":"3","unattributed":2}}')
   179	        self.assertTrue(r["present"])
   180	        self.assertTrue(all(v is None for v in r["values"].values()), r["values"])
   181	        self.assertEqual(r["attribution"], {"direct": None, "self_reported": None, "unattributed": 2})
   182	        self.assertGreaterEqual(len(r["problems"]), 6)
   183	
   184	    def test_a_list_or_garbage_does_not_crash(self):
   185	        for text in ("[1,2]", "not json", "123", '{"as_of": 5}', '{"as_of": "2026-11-19T00:00:00", "paid_pilots": 3}', '{"attribution": 4}'):
   186	            r = self.load(text)
   187	            self.assertTrue(all(v is None for v in r["values"].values()), (text, r["values"]))
   188	            self.assertTrue(r["problems"], text)
   189	
   190	    def test_zero_is_shown_only_when_the_export_says_zero(self):
   191	        r = self.load('{"as_of":"2026-11-19T00:00:00Z","paid_pilots":0,"cash_collected_usd":1500.5}')
   192	        self.assertEqual(r["values"]["paid_pilots"], 0)
   193	        self.assertIsNone(r["values"]["booked_calls"])
   194	        self.assertEqual(business.show("usd", 1500.5), "$1,500")  # display rounds whole dollars
   195	        self.assertEqual(business.show("count", None), "unavailable")
   196	
   197	    def test_a_stale_export_is_flagged(self):
   198	        r = self.load('{"as_of":"2026-10-01T00:00:00Z","paid_pilots":1}')
   199	        self.assertTrue(r["stale"])
   200	        self.assertTrue(any("stale" in x for x in r["problems"]))
   201	
   202	
   203	class Replay(unittest.TestCase):
   204	    """One replay shared by the class: it is the slow part."""
   205	
   206	    @classmethod
   207	    def setUpClass(cls):
   208	        cls._tmp = tempfile.TemporaryDirectory(prefix="measure-test-")
   209	        cls.store = Store(Path(cls._tmp.name) / "root")
   210	        cls.store.ensure_files()
   211	        cls.total = replay.run(cls.store, log=lambda m: None)
   212	
   213	    @classmethod
   214	    def tearDownClass(cls):
   215	        cls._tmp.cleanup()
   216	
   217	    def rows(self):
   218	        return self.store.current("metrics", rehearsal=True)
   219	
   220	    def test_totals(self):
   221	        t = self.total
   222	        self.assertEqual((t["seeded"]["posts"], t["errors"], t["orphans"]), (24, [], []))
   223	        self.assertEqual(t["stray"], 1)
   224	        self.assertEqual(t["placeholders"], 1)
   225	        self.assertGreaterEqual(t["deduped"], 1)
   226	
   227	    def test_at_least_ten_posts_with_three_snapshots(self):
   228	        snaps = mstore.snapshots(self.store, rehearsal=True, now=NOW)
   229	        full = [p for p, w in snaps.items() if all(w[k]["state"] in ("ok", "disputed") for k in ("24h", "48h", "7d"))]
   230	        self.assertGreaterEqual(len(full), 10)
   231	
   232	    def test_late_first_read_does_not_fill_the_window(self):
   233	        stray = [r for r in self.rows() if (r.get("data") or {}).get("status") == "stray"]
   234	        self.assertEqual(len(stray), 1)
   235	        self.assertIsNone(stray[0].get("window"))
   236	        missed = [r for r in self.rows() if mstore.is_missed(r)]
   237	        self.assertEqual(len(missed), 1)
   238	        self.assertEqual((missed[0]["post_id"], missed[0]["window"]), (stray[0]["post_id"], "24h"))
   239	        self.assertIsNone(missed[0].get("views"))
   240	        snaps = mstore.snapshots(self.store, rehearsal=True, now=NOW)
   241	        self.assertEqual(snaps[stray[0]["post_id"]]["24h"]["state"], "missed")
   242	
   243	    def test_second_import_writes_nothing(self):
   244	        before = len(self.store.read("metrics", rehearsal=True))
   245	        again = replay.run(self.store, log=lambda m: None)
   246	        self.assertEqual(again["written"], 0)
   247	        self.assertEqual(again["deduped"], again["readings"])
   248	        self.assertEqual(len(self.store.read("metrics", rehearsal=True)), before)
   249	
   250	    def test_conflict_keeps_both_and_marks_both(self):
   251	        groups: dict = {}
   252	        for r in self.rows():
   253	            if (r.get("data") or {}).get("disputed"):
   254	                groups.setdefault((r["post_id"], r["window"]), []).append(r)
   255	        self.assertEqual(len(groups), 1)
   256	        (rows,) = groups.values()
   257	        self.assertEqual(len(rows), 2)
   258	        self.assertNotEqual(rows[0]["views"], rows[1]["views"])
   259	        snaps = mstore.snapshots(self.store, rehearsal=True, now=NOW)
   260	        (post, win), = groups
     1	"""engine measure: import platform numbers, close the windows, check the data. See PIPELINE.md."""
     2	from __future__ import annotations
     3	
     4	import json
     5	import sys
     6	from datetime import datetime, timezone
     7	from pathlib import Path
     8	
     9	SUMMARY = "import post metrics at 24h, 48h and 7d, keep every reading's source, window and timezone; replay rehearsal data"
    10	
    11	
    12	def register(parser) -> None:
    13	    sub = parser.add_subparsers(dest="measure_cmd", metavar="<command>")
    14	
    15	    p = sub.add_parser("import", help="import a platform export, or replay the rehearsal set")
    16	    g = p.add_mutually_exclusive_group(required=True)
    17	    g.add_argument("--replay", action="store_true", help="load the rehearsal replay (24 posts, three snapshots each) into the rehearsal tables")
    18	    g.add_argument("--file", help="a platform export file (needs --kind)")
    19	    p.add_argument("--kind", choices=["ig_graph_insights", "youtube_analytics", "tiktok_studio_csv", "manual_screenshot"], help="export format of --file")
    20	    p.add_argument("--captured-at", help="ISO time the export was taken (CSV exports carry none)")
    21	    p.add_argument("--timezone", help="timezone of the numbers (IANA name or UTC)")
    22	    p.add_argument("--rehearsal", action="store_true", help="write rehearsal rows (always on with --replay)")
    23	    p.set_defaults(func=cmd_import)
    24	
    25	    p = sub.add_parser("close-windows", help="write a missed-window row for every closed window with no in-window read")
    26	    p.add_argument("--rehearsal", action="store_true")
    27	    p.add_argument("--now", help="ISO time to use as now (default: the clock)")
    28	    p.set_defaults(func=cmd_close)
    29	
    30	    p = sub.add_parser("status", help="per post and window: ok, missed, disputed or open")
    31	    p.add_argument("--rehearsal", action="store_true")
    32	    p.add_argument("--now")
    33	    p.set_defaults(func=cmd_status)
    34	
    35	    p = sub.add_parser("verify", help="the H1 checks on the stored data (exit 1 on any failure)")
    36	    p.add_argument("--rehearsal", action="store_true", help="check the rehearsal tables (the only data before launch)")
    37	    p.add_argument("--now")
    38	    p.add_argument("--json", action="store_true")
    39	    p.set_defaults(func=cmd_verify)
    40	
    41	    parser.set_defaults(func=lambda a: (parser.print_help(), 2)[1])
    42	
    43	
    44	def _now(args) -> datetime:
    45	    if getattr(args, "now", None):
    46	        from measure.windows import parse_ts
    47	        try:
    48	            return parse_ts(args.now)
    49	        except ValueError as e:
    50	            raise SystemExit(f"--now: {e} (write it as 2026-11-19T09:00:00Z)")
    51	    return datetime.now(timezone.utc)
    52	
    53	
    54	def cmd_import(args) -> int:
    55	    from _lib import runlog
    56	    from _lib.data import default_store
    57	    store = default_store()
    58	    if args.replay:
    59	        from measure import replay
    60	        with runlog.run("measure", "import-replay", store=store, rehearsal=True) as h:
    61	            t = replay.run(store, run_id=h.run_id, log=lambda m: print(m, flush=True))
    62	        print(json.dumps({"label": t["label"], "files": t["files"], "readings": t["readings"], "written": t["written"],
    63	                          "deduped": t["deduped"], "disputed": t["disputed"], "stray": t["stray"], "missed_rows": t["placeholders"],
    64	                          "by_window": t["by_window"], "orphans": t["orphans"], "parse_errors": t["errors"]}, indent=1))
    65	        for k in ("dedupe_examples", "dispute_examples", "stray_examples", "placeholder_examples"):
    66	            for e in t.get(k, [])[:2]:
    67	                print(f"  {k[:-9]}: {json.dumps(e)}")
    68	        return 0 if not t["orphans"] and not t["errors"] else 1
    69	    if not args.kind:
    70	        print("--file needs --kind", file=sys.stderr)
    71	        return 2
    72	    from measure import store as mstore
    73	    from measure.parsers import parse_file
    74	    text = Path(args.file).read_text(encoding="utf-8")
    75	    readings, errs = parse_file(args.kind, text, captured_at=args.captured_at, timezone=args.timezone, origin=Path(args.file).name,
    76	                                allow_fixture=args.rehearsal)
    77	    with runlog.run("measure", "import", store=store, rehearsal=args.rehearsal) as h:
    78	        rep = mstore.ingest(store, readings, rehearsal=args.rehearsal, run_id=h.run_id)
    79	    print(json.dumps({k: rep[k] for k in ("readings", "written", "deduped", "disputed", "stray", "by_window", "orphans")}
    80	                     | {"parse_errors": errs}, indent=1))
    81	    return 0 if not errs and not rep["orphans"] else 1
    82	
    83	
    84	def cmd_close(args) -> int:
    85	    from _lib.data import default_store
    86	    from measure import store as mstore
    87	    r = mstore.close_windows(default_store(), rehearsal=args.rehearsal, now=_now(args))
    88	    print(json.dumps({"missed_rows_written": r["placeholders"], "examples": r["examples"][:3]}, indent=1))
    89	    return 0
    90	
    91	
    92	def cmd_status(args) -> int:
    93	    from _lib.data import default_store
    94	    from measure import store as mstore
    95	    s = mstore.snapshots(default_store(), rehearsal=args.rehearsal, now=_now(args))
    96	    counts: dict[str, int] = {}
    97	    for post, wins in s.items():
    98	        print(post + "  " + "  ".join(f"{w}:{wins[w]['state']}" for w in ("24h", "48h", "7d") if w in wins))
    99	        for w in wins.values():
   100	            counts[w["state"]] = counts.get(w["state"], 0) + 1
   101	    print("totals:", json.dumps(counts, sort_keys=True))
   102	    return 0
   103	
   104	
   105	def cmd_verify(args) -> int:
   106	    from _lib.data import default_store
   107	    from measure.verify import run_h1
   108	    r = run_h1(default_store(), rehearsal=args.rehearsal, now=_now(args) if args.now else None)
   109	    if args.json:
   110	        print(json.dumps(r, indent=1))
   111	    else:
   112	        for c in r["checks"]:
   113	            print(("PASS " if c["ok"] else "FAIL ") + c["name"] + "\n     " + c["detail"])
   114	        print("H1", "PASS" if r["ok"] else "FAIL")
   115	    return 0 if r["ok"] else 1

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/judge/core.py | sed -n '1,300p' && rg -n 'def |write|post|model|fingerprint|valid|anchor_means|last_third|candidate_sha' 03-pipelines/judge/panel.py 03-pipelines/judge/runs.py 03-pipelines/judge/routing.py 03-pipelines/judge/cli.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Judge panel core (SPEC 6.3, rubric I1 and I2): scale, blind packs, sealed key, locked ballots, pass rule.
     2	
     3	Design in one paragraph. A *pack* is a folder. `judges/<judge>/` holds exactly what that judge may see:
     4	the brief, the items under random labels (a different random order per judge), no model, prompt or QC
     5	names. `sealed/key.enc` holds the label-to-role key, encrypted with a secret kept outside the pack
     6	(`08-audit/judge-runs/.escrow/`, git-ignored). A judge's ballot is validated and *locked* into a hash
     7	chain (`ledger.jsonl`). The key opens only when every expected judge has a locked ballot. The pass check
     8	re-derives everything from bytes: ballot hashes, the pack hash each ballot was given, the candidate hash.
     9	
    10	Standard library only.
    11	"""
    12	from __future__ import annotations
    13	
    14	import base64
    15	import contextlib
    16	import fcntl
    17	import hashlib
    18	import hmac
    19	import json
    20	import os
    21	import random
    22	import re
    23	import secrets
    24	import shutil
    25	import subprocess
    26	from dataclasses import dataclass
    27	from pathlib import Path
    28	from typing import Any
    29	
    30	from _lib import paths
    31	from _lib.atomic import atomic_write_bytes, atomic_write_json, atomic_write_text
    32	from _lib.hashing import canonical_json, sha256_bytes, sha256_file, sha256_json
    33	
    34	# ---- the scale (SPEC 6.3) --------------------------------------------------------------------------
    35	DIMENSIONS: tuple[str, ...] = ("opening_clarity", "truthful_proof", "visual_continuity",
    36	                               "phone_readability", "pacing_structure", "voice")
    37	DIMENSION_LABELS = {
    38	    "opening_clarity": "Opening clarity",
    39	    "truthful_proof": "Truthful proof",
    40	    "visual_continuity": "Visual continuity",
    41	    "phone_readability": "Phone readability",
    42	    "pacing_structure": "Pacing and structure",
    43	    "voice": "Founder or editorial voice",
    44	}
    45	SCALE = {
    46	    1: "broken or misleading: a viewer would stop, or be misled",
    47	    2: "generic: it reads like stock output, with several specific defects",
    48	    3: "understandable, with one specific defect you can name",
    49	    4: "release-ready, with a minor note you can name",
    50	    5: "release-ready and names a moment worth keeping: you can point to one frame, line or beat "
    51	       "that you would use as a reference",
    52	}
    53	PASS_RULE = {
    54	    "judge_mean_min": 4.4,
    55	    "dimension_min": 4,
    56	    "min_families": 3,
    57	    "forced_choice": "candidate ranks first and has a strictly higher mean than the matched comparison "
    58	                     "and every slop control; a tie or a missing score fails",
    59	    "cites": "a position (timestamp, line or frame) per dimension and one observation from the last third",
    60	}
    61	MODALITIES = ("text", "frames", "video")
    62	SLOP_COUNT = 3
    63	ANCHOR_COUNT = 3
    64	
    65	ROLES_PACK = ("candidate", "comparison", "slop-1", "slop-2", "slop-3")
    66	ROLES_CALIBRATION = ("anchor-1", "anchor-2", "anchor-3", "slop-1", "slop-2", "slop-3")
    67	LABELS = "ABCDEFGHJKLMN"       # no I: avoids confusion with 1 and l
    68	
    69	
    70	class JudgeError(RuntimeError):
    71	    """A pack, ballot or key operation was refused."""
    72	
    73	
    74	class KeySealed(JudgeError):
    75	    """The key was asked for before every expected verdict was locked."""
    76	
    77	
    78	# ---- paths ----------------------------------------------------------------------------------------
    79	def root() -> Path:
    80	    return paths.engine_root()
    81	
    82	
    83	def judges_dir() -> Path:
    84	    return root() / "04-agents" / "judges"
    85	
    86	
    87	def runs_dir() -> Path:
    88	    return root() / "08-audit" / "judge-runs"
    89	
    90	
    91	def escrow_dir() -> Path:
    92	    return runs_dir() / ".escrow"
    93	
    94	
    95	def blind_dir() -> Path:
    96	    return root() / "08-audit" / "acceptance-01" / "blind"
    97	
    98	
    99	def rel(path: str | Path) -> str:
   100	    return paths.rel_to_root(path)
   101	
   102	
   103	# ---- blind-pack lint ------------------------------------------------------------------------------
   104	# Hard terms: a vendor, a model, or one of our own pipeline file names. Case-insensitive. A judge that
   105	# sees one of these could guess which family or which build made an item.
   106	_VENDOR_TERMS = (
   107	    r"claude", r"anthropic", r"opus(?:[-\s]?\d(?:\.\d+)?)?", r"sonnet(?:[-\s]?\d(?:\.\d+)?)?", r"haiku(?:[-\s]?\d(?:\.\d+)?)?",
   108	    r"fable(?:[-\s]?\d(?:\.\d+)?)?",
   109	    r"openai", r"chat\s?gpt", r"gpt[-\s]image(?:[-\s]\d+)*", r"gpt[-\s]?\d(?:\.\d+)?(?:[-\s]?(?:sol|luna|terra|astra))?", r"codex",
   110	    r"gemini[-\s]?\d*(?:\.\d+)?", r"antigravity", r"grok(?:[-\s]?\d(?:\.\d+)?)?", r"xai", r"deepseek", r"kimi",
   111	    r"moonshot", r"mistral", r"llama", r"midjourney", r"dall[-\s]?e", r"stable\s+diffusion",
   112	    r"higgsfield", r"seedance", r"kling", r"nano[-\s]?banana", r"seed[-\s]?audio",
   113	    r"hyperframes", r"whisper", r"typesafe", r"jev", r"perplexity",
   114	)
   115	_META_TERMS = (
   116	    r"\bqc\.json\b", r"\bmanifest\.json\b", r"\bjudge\.json\b", r"\bedl\.json\b", r"\bcritique\.json\b",
   117	    r"\bcut-sheet\b",
   118	    r"internal_rehearsal", r"ai_generated", r"\bslop[-\s]control", r"\bcalibration\s+(?:anchor|run|pack)",
   119	    r"\bcomparison\s+cut\b", r"\bblind\s+pack\b", r"\bprompt[-_ ]version", r"\brun_[0-9a-f]{6,}",
   120	    r"\b[a-z][a-z-]*-v\d+\.\d+\.\d+\b",         # a versioned prompt or role id such as scriptwriter-v1.0.0
   121	    r"\bgenerated\s+(?:by|with|using)\b", r"\bas an ai\b", r"\blanguage model\b",
   122	)
   123	_LINT_RE = re.compile(r"\b(?:" + "|".join(_VENDOR_TERMS) + r")\b|" + "|".join(_META_TERMS), re.I)
   124	# Ambiguous bare words (a model name that is also a word) are caught only in model-name shape.
   125	_MODEL_SHAPE = re.compile(r"\b(?:sol|carbon|argon|neon|astra|terra|luna|flash)\b(?=[\s-]*(?:\d|high|xhigh|low|medium)\b)", re.I)
   126	# Attribution metadata (review P10 WARN): a field such as `model: Sol` or `prompt: scriptwriter`, or a phrase such
   127	# as `made with Carbon`, names the maker even when the bare word is ambiguous. Matched structurally by field and
   128	# by phrase; the whole field line is replaced, because its value is the leak.
   129	_ATTR_KEYS = (r"model|llm|engine|prompt|system[ _-]?prompt|generator|made[ _-]?with|created[ _-]?with|"
   130	              r"generated[ _-]?(?:by|with)|written[ _-]?(?:by|with)|powered[ _-]?by|vendor|provider")
   131	_ATTRIBUTION = re.compile(
   132	    r"(?im)(?:^|[{,;])[ \t>*_#-]*[\"']?(?:" + _ATTR_KEYS + r")[\"']?\*{0,2}[ \t]*[:=][ \t]*\S[^\n]*"
   133	    r"|\b(?:made|built|written|drafted|generated|created|produced|rendered|powered|scored|judged)\s+"
   134	    r"(?:with|by|using)\s+(?:an?\s+|the\s+)?(?:sol|carbon|argon|neon|astra|terra|luna|flash)\b")
   135	REDACTION = "[tool]"
   136	
   137	
   138	_UNDERSCORE_ID = re.compile(r"[A-Za-z0-9]+(?:_[A-Za-z0-9]+)+")
   139	
   140	
   141	def _hyphenate(m: re.Match) -> str:
   142	    return m.group(0).replace("_", "-")
   143	
   144	
   145	def _underscore_hits(text: str) -> list[re.Match]:
   146	    """snake_case identifiers (gpt_image_2_6, claude_opus_5_5) whose hyphenated form is a banned name."""
   147	    out = []
   148	    for m in _UNDERSCORE_ID.finditer(text):
   149	        h = m.group(0).replace("_", "-")
   150	        if _LINT_RE.search(h) or _MODEL_SHAPE.search(h):
   151	            out.append(m)
   152	    return out
   153	
   154	
   155	def lint_text(text: str) -> list[str]:
   156	    """Names a blind pack must not contain. Empty list = clean."""
   157	    hits = sorted({m.group(0).strip().lower() for m in _LINT_RE.finditer(text)}
   158	                  | {m.group(0).strip().lower() for m in _MODEL_SHAPE.finditer(text)}
   159	                  | {m.group(0).lower() for m in _underscore_hits(text)}
   160	                  | {"attribution: " + m.group(0).strip().lower()[:40] for m in _ATTRIBUTION.finditer(text)})
   161	    return hits
   162	
   163	
   164	def redact_text(text: str) -> tuple[str, int]:
   165	    """Replace vendor, model and meta names by a neutral token. Returns (text, count)."""
   166	    n = 0
   167	
   168	    def sub(m: re.Match) -> str:
   169	        nonlocal n
   170	        n += 1
   171	        return REDACTION
   172	
   173	    def sub_us(m: re.Match) -> str:
   174	        nonlocal n
   175	        h = m.group(0).replace("_", "-")
   176	        if _LINT_RE.search(h) or _MODEL_SHAPE.search(h):
   177	            n += 1
   178	            return REDACTION
   179	        return m.group(0)
   180	
   181	    out = _ATTRIBUTION.sub(lambda m: (m.group(0)[:1] if m.group(0)[:1] in "{,;" else "") + sub(m), text)
   182	    out = _UNDERSCORE_ID.sub(sub_us, out)
   183	    out = _LINT_RE.sub(sub, out)
   184	    out = _MODEL_SHAPE.sub(sub, out)
   185	    return out, n
   186	
   187	
   188	def png_metadata_chunks(data: bytes) -> list[str]:
   189	    """Names of text or metadata chunks in a PNG (tEXt, iTXt, zTXt, eXIf, tIME). Empty = stripped."""
   190	    if data[:8] != b"\x89PNG\r\n\x1a\n":
   191	        return []
   192	    found, i = [], 8
   193	    while i + 8 <= len(data):
   194	        n = int.from_bytes(data[i:i + 4], "big")
   195	        kind = data[i + 4:i + 8].decode("latin-1")
   196	        if kind in ("tEXt", "iTXt", "zTXt", "eXIf", "tIME"):
   197	            found.append(kind)
   198	        if kind == "IEND":
   199	            break
   200	        i += 12 + n
   201	    return found
   202	
   203	
   204	def _strip_image(src: Path, dst: Path) -> None:
   205	    """Re-encode one image without metadata (ffmpeg), writing a PNG."""
   206	    dst.parent.mkdir(parents=True, exist_ok=True)
   207	    cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(src), "-map_metadata", "-1", "-frames:v", "1",
   208	           "-fflags", "+bitexact", "-flags:v", "+bitexact", str(dst)]
   209	    r = subprocess.run(cmd, capture_output=True, text=True, timeout=120, check=False)
   210	    if r.returncode != 0 or not dst.is_file():
   211	        raise JudgeError(f"cannot re-encode image {src.name}: {r.stderr.strip()[:200]}")
   212	
   213	
   214	def _strip_video(src: Path, dst: Path) -> None:
   215	    dst.parent.mkdir(parents=True, exist_ok=True)
   216	    cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(src), "-map_metadata", "-1", "-c", "copy",
   217	           "-fflags", "+bitexact", "-flags:v", "+bitexact", str(dst)]
   218	    r = subprocess.run(cmd, capture_output=True, text=True, timeout=300, check=False)
   219	    if r.returncode != 0:
   220	        raise JudgeError(f"cannot strip video metadata: {r.stderr.strip()[:200]}")
   221	
   222	
   223	# ---- hashing items --------------------------------------------------------------------------------
   224	def tree_digest(folder: Path) -> str:
   225	    """sha256 over (relative path, file sha256) of every file under a folder, sorted."""
   226	    rows = [[p.relative_to(folder).as_posix(), sha256_file(p)] for p in sorted(folder.rglob("*")) if p.is_file()]
   227	    return sha256_json(rows)
   228	
   229	
   230	def source_digest(path: Path) -> str:
   231	    """Digest of a source asset: a file's sha256, or the tree digest of a folder."""
   232	    return tree_digest(path) if path.is_dir() else sha256_file(path)
   233	
   234	
   235	# ---- item building --------------------------------------------------------------------------------
   236	@dataclass
   237	class ItemSpec:
   238	    """One thing a judge sees. `source` is a text file, a folder of frames (+ timeline.json) or a video."""
   239	    role: str
   240	    source: Path
   241	    note: str = ""            # held in the sealed key only
   242	
   243	
   244	def _read_text(p: Path) -> str:
   245	    return p.read_text(encoding="utf-8")
   246	
   247	
   248	def _frame_files(folder: Path) -> list[Path]:
   249	    return sorted(p for p in folder.iterdir() if p.suffix.lower() in (".png", ".jpg", ".jpeg"))
   250	
   251	
   252	def materialise_item(spec: ItemSpec, dest: Path, modality: str) -> dict:
   253	    """Write what a judge sees for one item into `dest` (a new folder). Returns the item record
   254	    {kind, files[{name, sha256}], redactions, source_sha256}. Metadata stripped, names neutralised."""
   255	    dest.mkdir(parents=True, exist_ok=True)
   256	    src = spec.source
   257	    redactions = 0
   258	    files: list[dict] = []
   259	    if modality == "text":
   260	        if not src.is_file():
   261	            raise JudgeError(f"{spec.role}: text source {src} is not a file")
   262	        text, redactions = redact_text(_read_text(src))
   263	        atomic_write_text(dest / "content.txt", text)
   264	        files.append({"name": "content.txt", "sha256": sha256_file(dest / "content.txt")})
   265	    elif modality in ("frames", "video"):
   266	        if src.is_dir():
   267	            frames = _frame_files(src)
   268	            if not frames:
   269	                raise JudgeError(f"{spec.role}: no images in {src}")
   270	            tl_src = src / "timeline.json"
   271	            timeline = json.loads(tl_src.read_text("utf-8")) if tl_src.is_file() else None
   272	            if timeline is not None and len(timeline) != len(frames):
   273	                raise JudgeError(f"{spec.role}: timeline.json has {len(timeline)} entries for {len(frames)} frames")
   274	            tl_out: list[dict] = []
   275	            for i, f in enumerate(frames, 1):
   276	                name = f"frames/{i:03d}.png"
   277	                _strip_image(f, dest / name)
   278	                files.append({"name": name, "sha256": sha256_file(dest / name)})
   279	                tl_out.append({"file": name, "t": (timeline[i - 1].get("t") if timeline else None)})
   280	            atomic_write_json(dest / "timeline.json", tl_out)
   281	            files.append({"name": "timeline.json", "sha256": sha256_file(dest / "timeline.json")})
   282	            for extra in sorted(src.glob("*.txt")) + sorted(src.glob("*.vtt")):
   283	                text, k = redact_text(_read_text(extra))
   284	                redactions += k
   285	                atomic_write_text(dest / extra.name, text)
   286	                files.append({"name": extra.name, "sha256": sha256_file(dest / extra.name)})
   287	        elif src.suffix.lower() in (".png", ".jpg", ".jpeg"):
   288	            _strip_image(src, dest / "frames/001.png")
   289	            files.append({"name": "frames/001.png", "sha256": sha256_file(dest / "frames/001.png")})
   290	            atomic_write_json(dest / "timeline.json", [{"file": "frames/001.png", "t": None}])
   291	            files.append({"name": "timeline.json", "sha256": sha256_file(dest / "timeline.json")})
   292	        elif src.suffix.lower() in (".mp4", ".mov", ".webm") and modality == "video":
   293	            _strip_video(src, dest / "video.mp4")
   294	            files.append({"name": "video.mp4", "sha256": sha256_file(dest / "video.mp4")})
   295	        else:
   296	            raise JudgeError(f"{spec.role}: {src} is not a frames folder, an image or a video for modality {modality}")
   297	    else:
   298	        raise JudgeError(f"unknown modality {modality!r}")
   299	    return {"kind": modality, "files": files, "redactions": redactions, "source_sha256": source_digest(src)}
   300	
03-pipelines/judge/cli.py:9:           "the model routing check")
03-pipelines/judge/cli.py:12:def register(parser) -> None:
03-pipelines/judge/cli.py:15:    p = sub.add_parser("probe", help="write which judges accepted text, frames and video (real attempts)")
03-pipelines/judge/cli.py:21:    p = sub.add_parser("calibrate", help="3 anchors against 3 slop controls per type; drops invalid judges")
03-pipelines/judge/cli.py:27:                   help="calibration runs in a row (default 3); a judge is active after 3 consecutive valid runs")
03-pipelines/judge/cli.py:30:    p = sub.add_parser("pack", help="build a blind pack for one asset (no model call)")
03-pipelines/judge/cli.py:63:    p = sub.add_parser("matched", help="write a matched comparison and three matched slop controls for a text brief")
03-pipelines/judge/cli.py:69:    p = sub.add_parser("lint", help="check a file or folder for model, vendor and prompt names")
03-pipelines/judge/cli.py:78:    p = sub.add_parser("summary", help="write blind/calibration.json and blind/summary.json from the packs on disk")
03-pipelines/judge/cli.py:82:    p = sub.add_parser("routing", help="validate 04-agents/routing.json against SPEC 3.2 and the billing lanes")
03-pipelines/judge/cli.py:84:    p.add_argument("--write", action="store_true", help="regenerate 04-agents/ROUTING.md from routing.json first")
03-pipelines/judge/cli.py:90:def _asset_args(p) -> None:
03-pipelines/judge/cli.py:101:def _imports():
03-pipelines/judge/cli.py:106:def _log(s: str) -> None:
03-pipelines/judge/cli.py:110:def cmd_probe(a) -> int:
03-pipelines/judge/cli.py:118:def cmd_calibrate(a) -> int:
03-pipelines/judge/cli.py:130:            tag = "valid  " if v["valid"] else "DROPPED"
03-pipelines/judge/cli.py:132:            if v.get("anchor_means"):
03-pipelines/judge/cli.py:133:                nums = (f" anchors {min(v['anchor_means'].values()):.2f}-{max(v['anchor_means'].values()):.2f}"
03-pipelines/judge/cli.py:135:            why = "" if v["valid"] else "  " + "; ".join(v["reasons"])[:150]
03-pipelines/judge/cli.py:141:def _asset_items(a, core):
03-pipelines/judge/cli.py:146:def cmd_pack(a) -> int:
03-pipelines/judge/cli.py:162:def cmd_run(a) -> int:
03-pipelines/judge/cli.py:171:def cmd_lock(a) -> int:
03-pipelines/judge/cli.py:179:def cmd_key(a) -> int:
03-pipelines/judge/cli.py:191:def cmd_check(a) -> int:
03-pipelines/judge/cli.py:225:def cmd_asset(a) -> int:
03-pipelines/judge/cli.py:241:def cmd_matched(a) -> int:
03-pipelines/judge/cli.py:243:    out = matched.write_matched(a.type, Path(a.brief).read_text("utf-8"), Path(a.out), log=_log)
03-pipelines/judge/cli.py:248:def cmd_lint(a) -> int:
03-pipelines/judge/cli.py:253:        sys.stdout.write(text)
03-pipelines/judge/cli.py:269:def cmd_status(a) -> int:
03-pipelines/judge/cli.py:302:def cmd_routing(a) -> int:
03-pipelines/judge/cli.py:304:    if a.write:
03-pipelines/judge/cli.py:305:        print(f"wrote {routing.write_md()}")
03-pipelines/judge/cli.py:310:        print(f"routing {'OK' if res['ok'] else 'FAIL'}: {res['roles']} roles, {res['models']} models")
03-pipelines/judge/cli.py:316:def cmd_summary(a) -> int:
03-pipelines/judge/cli.py:320:    from _lib.atomic import atomic_write_json
03-pipelines/judge/cli.py:330:    atomic_write_json(blind / "calibration.json", {
03-pipelines/judge/cli.py:336:    atomic_write_json(blind / "summary.json", doc)
03-pipelines/judge/routing.py:3:`04-agents/routing.json` is the one machine-readable source. `check()` rejects banned model ids and hosts,
03-pipelines/judge/routing.py:4:requires a fallback (or an explicit "none" for a leaf) on every model, checks the step-down chain and that
03-pipelines/judge/routing.py:5:every role names known models. `render_md()` writes `04-agents/ROUTING.md` from the same file so the human
03-pipelines/judge/routing.py:13:from _lib.atomic import atomic_write_text
03-pipelines/judge/routing.py:21:REQUIRED_ROLES = ("inbox-router", "intel-scout", "story-miner", "planner", "idea-judge", "scriptwriter", "mentor",
03-pipelines/judge/routing.py:22:                  "editor", "motion-designer", "product-filmmaker", "aeo-writer", "email-writer", "qc-inspector",
03-pipelines/judge/routing.py:29:def routing_path() -> Path:
03-pipelines/judge/routing.py:33:def md_path() -> Path:
03-pipelines/judge/routing.py:37:def load(path: Path | None = None) -> dict:
03-pipelines/judge/routing.py:41:def _strings(o):
03-pipelines/judge/routing.py:52:def _hostname(value: str) -> str:
03-pipelines/judge/routing.py:59:def problems_for(doc: dict) -> list[str]:
03-pipelines/judge/routing.py:61:    models = doc.get("models", {})
03-pipelines/judge/routing.py:65:        if m not in models:
03-pipelines/judge/routing.py:66:            out.append(f"required model missing: {m}")
03-pipelines/judge/routing.py:70:    for key, m in models.items():
03-pipelines/judge/routing.py:71:        mid = str(m.get("model_id", ""))
03-pipelines/judge/routing.py:75:                out.append(f"{key}: banned model id {b}")
03-pipelines/judge/routing.py:84:            out.append(f"{key}: empty fallback on a model that is not a leaf")
03-pipelines/judge/routing.py:86:            if fb not in models and fb not in tools:
03-pipelines/judge/routing.py:87:                out.append(f"{key}: fallback {fb} is not a known model or tool")
03-pipelines/judge/routing.py:96:    for key in models:
03-pipelines/judge/routing.py:97:        seen, frontier = set(), list(models[key].get("fallback", []))
03-pipelines/judge/routing.py:103:            if n in seen or n not in models:
03-pipelines/judge/routing.py:106:            frontier += models[n].get("fallback", [])
03-pipelines/judge/routing.py:111:        if b not in models.get(a, {}).get("fallback", []):
03-pipelines/judge/routing.py:114:        if not r.get("models"):
03-pipelines/judge/routing.py:115:            out.append(f"role {rk}: no models")
03-pipelines/judge/routing.py:116:        for m in r.get("models", []):
03-pipelines/judge/routing.py:117:            if m not in models:
03-pipelines/judge/routing.py:118:                out.append(f"role {rk}: unknown model {m}")
03-pipelines/judge/routing.py:122:    if sorted(b.get("banned_model_ids", [])) != sorted(BANNED_IDS):
03-pipelines/judge/routing.py:123:        out.append("billing.banned_model_ids must be exactly fable-5-1, deepseek-v4-pro, gpt-6-terra")
03-pipelines/judge/routing.py:129:        if jv["model"] not in models:
03-pipelines/judge/routing.py:130:            out.append(f"judge {jn}: unknown model {jv['model']}")
03-pipelines/judge/routing.py:133:    for s in _strings(doc.get("models", {})):
03-pipelines/judge/routing.py:136:                out.append(f"a model entry calls the banned host {b}")
03-pipelines/judge/routing.py:140:def check(path: Path | None = None, *, md: Path | None = None) -> dict:
03-pipelines/judge/routing.py:143:        return {"ok": False, "roles": 0, "models": 0, "problems": [f"{p} is missing"]}
03-pipelines/judge/routing.py:149:            problems.append(f"{mp.name} is missing: run `engine judge routing --write`")
03-pipelines/judge/routing.py:151:            problems.append(f"{mp.name} is stale: run `engine judge routing --write`")
03-pipelines/judge/routing.py:152:    return {"ok": not problems, "roles": len(doc.get("roles", {})), "models": len(doc.get("models", {})),
03-pipelines/judge/routing.py:156:def render_md(doc: dict) -> str:
03-pipelines/judge/routing.py:162:      "JSON and run `engine judge routing --write`. `engine judge routing` fails when this copy is stale.")
03-pipelines/judge/routing.py:168:    a(f"- Banned model ids: {', '.join('`' + h + '`' for h in doc['billing']['banned_model_ids'])}.")
03-pipelines/judge/routing.py:181:    for k, m in doc["models"].items():
03-pipelines/judge/routing.py:182:        a(f"| {k} | {m['name']} | `{m['model_id']}` | {m['effort']} | {m['backend']} | {m['status']} | "
03-pipelines/judge/routing.py:185:    for k, m in doc["models"].items():
03-pipelines/judge/routing.py:199:        a(f"| {k} | {', '.join(r['models'])} | {r['output']} | {r['check']} |")
03-pipelines/judge/routing.py:207:        a(f"| {j} | {v['model']} | {v['family']} |")
03-pipelines/judge/routing.py:209:    a(f"Typed lane: `{jp['typed_lane']['model']}` (never counts as a family). At least {jp['min_families']} "
03-pipelines/judge/routing.py:215:def write_md(path: Path | None = None) -> Path:
03-pipelines/judge/routing.py:218:    atomic_write_text(out, render_md(doc))
03-pipelines/judge/panel.py:3:Every call goes through `_lib.models.call_model` (host allow-list, banned model ids, env cleaning, run
03-pipelines/judge/panel.py:27:from _lib import models
03-pipelines/judge/panel.py:28:from _lib.atomic import atomic_write_json, atomic_write_text
03-pipelines/judge/panel.py:36:    "sol": {"family": "openai", "backend": "codex", "model": "gpt-6.1-sol",
03-pipelines/judge/panel.py:38:    "opus": {"family": "anthropic", "backend": "claude", "model": "claude-opus-5-5",
03-pipelines/judge/panel.py:40:    "carbon": {"family": "google", "backend": "agy", "model": "gemini-4-carbon-high",
03-pipelines/judge/panel.py:42:    "grok": {"family": "xai", "backend": "grok", "model": "grok-4.7",
03-pipelines/judge/panel.py:47:def load_registry() -> dict[str, dict]:
03-pipelines/judge/panel.py:62:def sandbox_enabled() -> bool:
03-pipelines/judge/panel.py:66:def sandbox_profile(deny: list[Path]) -> str:
03-pipelines/judge/panel.py:67:    """macOS sandbox profile for a judge process: everything the model CLIs need stays allowed, and the engine
03-pipelines/judge/panel.py:74:        lines += [f'(deny file-read* (subpath "{q}"))', f'(deny file-write* (subpath "{q}"))']
03-pipelines/judge/panel.py:78:def _inside(child: Path, parent: Path) -> bool:
03-pipelines/judge/panel.py:86:def sandbox_wrap(argv: list[str], scratch: Path, cwd: str | None) -> list[str]:
03-pipelines/judge/panel.py:94:    atomic_write_text(prof, sandbox_profile(deny))
03-pipelines/judge/panel.py:98:def _run(argv: list[str], stdin_text: str | None, env: dict, timeout: float, cwd: str | None,
03-pipelines/judge/panel.py:107:def make_runner(backend: str, *, cwd: Path | None, images: list[Path], scratch: Path,
03-pipelines/judge/panel.py:108:                read_files: bool = True) -> models.Runner:
03-pipelines/judge/panel.py:109:    """A runner for `call_model` that delivers the call the way this judge needs. `scratch` holds the
03-pipelines/judge/panel.py:113:    def run(argv: list[str], stdin_text: str, env: dict, timeout: float) -> tuple[int, str, str]:
03-pipelines/judge/panel.py:125:            # the adapter builds [agy -p --model M]; agy needs the prompt attached to the flag
03-pipelines/judge/panel.py:130:            atomic_write_text(pf, stdin_text)
03-pipelines/judge/panel.py:147:def _codex_hardened(a: list[str]) -> list[str]:
03-pipelines/judge/panel.py:153:def extra_args_for(backend: str, modality: str) -> list[str]:
03-pipelines/judge/panel.py:163:def load_scale() -> dict:
03-pipelines/judge/panel.py:169:def load_rubric(type_: str) -> dict:
03-pipelines/judge/panel.py:176:def build_prompt(*, type_: str, modality: str, brief: str, judge_dir: Path, inline: bool) -> str:
03-pipelines/judge/panel.py:177:    """The scoring prompt for one judge. It names no model, prompt version or build step."""
03-pipelines/judge/panel.py:197:    lines += ["", "LAST THIRD: " + rubric["last_third"].strip(), ""]
03-pipelines/judge/panel.py:225:    lines += ["", "HOW TO CITE A POSITION (`at` and `last_third_at`)"]
03-pipelines/judge/panel.py:235:    lines.append("  `at` must exist in the item. `last_third_at` must point into the final third of that item "
03-pipelines/judge/panel.py:236:                 "(by length, frames or time) and `last_third` must describe what is there. A position that does not "
03-pipelines/judge/panel.py:237:                 "exist or is not in the last third makes the whole reply invalid.")
03-pipelines/judge/panel.py:249:                      "last_third": "<one observation about the last third of the item>",
03-pipelines/judge/panel.py:250:                      "last_third_at": ex_at[one] + " (in the last third)"}},
03-pipelines/judge/panel.py:261:def parse_ballot(text: str) -> dict:
03-pipelines/judge/panel.py:302:def stage_judge_pack(pack: Path, judge: str, root_tmp: Path) -> tuple[Path, Path]:
03-pipelines/judge/panel.py:312:def image_files(cwd: Path) -> list[Path]:
03-pipelines/judge/panel.py:316:def run_judge(pack: Path, judge: str, *, registry: dict | None = None, timeout: float = 900.0,
03-pipelines/judge/panel.py:324:    call = caller or models.call_model
03-pipelines/judge/panel.py:343:            res = call(cfg["backend"], prompt_now, model=cfg["model"], pipeline=PIPELINE, step=f"{step}:{judge}",
03-pipelines/judge/panel.py:354:                prompt_now = prompt + "\n\nYour previous reply was not valid. Reply with the JSON object only."
03-pipelines/judge/panel.py:357:            errs = core.validate_ballot({**ballot, "ranking": ballot.get("ranking")}, labels=labels,
03-pipelines/judge/panel.py:360:                last_err = "ballot invalid: " + "; ".join(errs[:3])
03-pipelines/judge/panel.py:366:            ballot["model"] = cfg["model"]
03-pipelines/judge/panel.py:376:def run_panel(pack: Path, judges: list[str] | None = None, *, registry: dict | None = None,
03-pipelines/judge/panel.py:379:    """Run every expected judge that has not locked yet, in parallel, and lock each valid ballot."""
03-pipelines/judge/panel.py:386:    def one(j: str) -> JudgeRun:
03-pipelines/judge/runs.py:4:is valid only if every anchor mean is strictly above every slop mean AND its ranking puts all anchors
03-pipelines/judge/runs.py:5:before all slops. An invalid judge is dropped from that type, logged to `08-audit/judge-runs/dropped.jsonl`
03-pipelines/judge/runs.py:9:active judge. The pass rule is `core.check_pack`. A run writes `verdict.json` and one `judgements` row per
03-pipelines/judge/runs.py:20:from _lib.atomic import atomic_write_json, atomic_write_text
03-pipelines/judge/runs.py:31:def type_dir(type_: str) -> Path:
03-pipelines/judge/runs.py:35:def load_anchors(type_: str) -> list[dict]:
03-pipelines/judge/runs.py:45:def load_slop(type_: str) -> list[dict]:
03-pipelines/judge/runs.py:55:def _anchor_source(type_: str, a: dict) -> Path:
03-pipelines/judge/runs.py:63:def calibration_items(type_: str) -> list[core.ItemSpec]:
03-pipelines/judge/runs.py:75:def modality_doc() -> dict:
03-pipelines/judge/runs.py:82:def probe_matches(probe_doc: dict, registry: dict, judge: str) -> bool:
03-pipelines/judge/runs.py:83:    """The probe evidence belongs to the judge only if it was made with the same family, model and backend the
03-pipelines/judge/runs.py:84:    registry names now (a probe made before a model swap proves nothing about the new model)."""
03-pipelines/judge/runs.py:89:    return (rec.get("family") == cfg["family"] and rec.get("model") == cfg["model"]
03-pipelines/judge/runs.py:93:def modality_ok_map(probe_doc: dict, registry: dict) -> dict[str, set[str]]:
03-pipelines/judge/runs.py:102:def judges_for(modality: str, registry: dict, probe_doc: dict) -> tuple[dict[str, str], dict[str, str]]:
03-pipelines/judge/runs.py:110:            no[j] = f"the probe {probe_doc['probe_id']} was made with a different model or family than the registry names now"
03-pipelines/judge/runs.py:117:def evaluate_calibration(key: dict, ballots: dict[str, dict]) -> dict[str, dict]:
03-pipelines/judge/runs.py:118:    """Per judge: valid or not, with the numbers. `key['labels'][judge]` maps label -> role."""
03-pipelines/judge/runs.py:136:        out[judge] = {"valid": not why, "reasons": why, "anchor_means": dict(sorted(anchors.items())),
03-pipelines/judge/runs.py:142:def log_dropped(entry: dict) -> None:
03-pipelines/judge/runs.py:146:        f.write((json.dumps(entry, sort_keys=True, ensure_ascii=False) + "\n").encode())
03-pipelines/judge/runs.py:150:CAL_RUNS_REQUIRED = 3          # a judge is active after this many consecutive valid calibration runs
03-pipelines/judge/runs.py:153:def fingerprint(registry: dict, judge: str) -> dict:
03-pipelines/judge/runs.py:154:    """What a calibration result is valid for: change the backend, model or family and it must be redone."""
03-pipelines/judge/runs.py:156:    return {"backend": c["backend"], "model": c["model"], "family": c["family"]}
03-pipelines/judge/runs.py:159:def history_path(type_: str) -> Path:
03-pipelines/judge/runs.py:163:def read_history(type_: str) -> list[dict]:
03-pipelines/judge/runs.py:170:def append_history(type_: str, rows: list[dict]) -> None:
03-pipelines/judge/runs.py:175:            f.write((json.dumps(r, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8"))
03-pipelines/judge/runs.py:178:def compute_active(type_: str, registry: dict) -> dict[str, dict]:
03-pipelines/judge/runs.py:180:    calibration runs under the *current* fingerprint (backend, model, family) were all valid. Failed runs stay
03-pipelines/judge/runs.py:181:    in the window, so a rerun that passes does not erase an earlier failure until three valid runs follow it."""
03-pipelines/judge/runs.py:185:        fp = fingerprint(registry, j)
03-pipelines/judge/runs.py:186:        rows = [r for r in hist if r["judge"] == j and r["fingerprint"] == fp and r.get("schema") == CAL_SCHEMA]
03-pipelines/judge/runs.py:188:        out[j] = {"active": len(last) == CAL_RUNS_REQUIRED and all(r["valid"] for r in last),
03-pipelines/judge/runs.py:189:                  "recent": [bool(r["valid"]) for r in last], "runs_under_fingerprint": len(rows), "fingerprint": fp}
03-pipelines/judge/runs.py:193:def calibrate_type(type_: str, *, registry: dict | None = None, timeout: float = 900.0,
03-pipelines/judge/runs.py:207:def calibrate_once(type_: str, *, registry: dict, timeout: float = 900.0,
03-pipelines/judge/runs.py:240:        fp = fingerprint(registry, j)
03-pipelines/judge/runs.py:243:            result_judges[j] = {"family": fam, "model": registry[j]["model"], "fingerprint": fp, **v}
03-pipelines/judge/runs.py:245:            result_judges[j] = {"family": fam, "model": registry[j]["model"], "fingerprint": fp, "valid": False,
03-pipelines/judge/runs.py:248:        if not v["valid"]:
03-pipelines/judge/runs.py:251:        hist_rows.append({"schema": CAL_SCHEMA, "at": utc_now(), "type": type_, "judge": j, "fingerprint": fp,
03-pipelines/judge/runs.py:252:                          "valid": bool(v["valid"]), "reasons": v["reasons"], "pack_id": pub["pack_id"],
03-pipelines/judge/runs.py:253:                          "pack": core.rel(pdir), "anchor_means": v.get("anchor_means"),
03-pipelines/judge/runs.py:256:        result_judges[j] = {"family": registry[j]["family"], "model": registry[j]["model"],
03-pipelines/judge/runs.py:257:                            "fingerprint": fingerprint(registry, j), "valid": False,
03-pipelines/judge/runs.py:264:        j: {"active": bool(v["valid"]), "recent": [bool(v["valid"])], "runs_under_fingerprint": 1,
03-pipelines/judge/runs.py:265:            "fingerprint": v["fingerprint"]} for j, v in result_judges.items()}
03-pipelines/judge/runs.py:281:                "backend, model and family were all valid (every anchor mean strictly above every slop mean and "
03-pipelines/judge/runs.py:285:    atomic_write_json(pdir / "calibration-result.json", doc)
03-pipelines/judge/runs.py:287:        atomic_write_json(type_dir(type_) / "calibration.json", doc)
03-pipelines/judge/runs.py:288:        write_calibration_rows(doc, rehearsal=rehearsal)
03-pipelines/judge/runs.py:293:def _open_reduced(pdir: Path, expected: dict[str, str], returned: set[str]) -> dict | None:
03-pipelines/judge/runs.py:301:def write_calibration_rows(doc: dict, *, rehearsal: bool = False) -> None:
03-pipelines/judge/runs.py:306:            "modality": doc["modality"], "passed": bool(v["valid"]), "sealed": True,
03-pipelines/judge/runs.py:307:            "mean": None, "scores": {"anchor_means": v.get("anchor_means"), "slop_means": v.get("slop_means")},
03-pipelines/judge/runs.py:308:            "verdict": {"valid": v["valid"], "reasons": v["reasons"], "ranking": v.get("ranking"),
03-pipelines/judge/runs.py:317:def active_judges(type_: str, registry: dict | None = None) -> tuple[dict[str, str], dict]:
03-pipelines/judge/runs.py:319:    registry, so a judge whose backend, model or family changed since it was calibrated is not active."""
03-pipelines/judge/runs.py:340:def example_of(subject_id: str) -> tuple[str, int]:
03-pipelines/judge/runs.py:346:def judge_asset(type_: str, *, candidate: Path, comparison: Path, brief: str, slops: list[Path] | None = None,
03-pipelines/judge/runs.py:376:def finish_run(pdir: Path, *, type_: str, subject_id: str, source_url: str, rights_note: str, candidate: Path,
03-pipelines/judge/runs.py:388:    atomic_write_json(out, res)
03-pipelines/judge/runs.py:389:    write_run_rows(res, source_url=source_url, rights_note=rights_note, rehearsal=rehearsal)
03-pipelines/judge/runs.py:393:def write_run_rows(res: dict, *, source_url: str, rights_note: str, rehearsal: bool = False) -> None:
03-pipelines/judge/runs.py:395:    pub_sha = res.get("candidate_sha256")
03-pipelines/judge/runs.py:414:def required_examples() -> dict[str, list[str]]:
03-pipelines/judge/runs.py:422:def revalidate_verdict(v: dict, vpath: Path, registry: dict, mod_ok: dict[str, set[str]]) -> tuple[bool, list[str]]:
03-pipelines/judge/runs.py:433:        return False, [f"cannot revalidate: {exc}"]
03-pipelines/judge/runs.py:437:        return False, [f"cannot revalidate: {type(exc).__name__}: {exc}"]
03-pipelines/judge/runs.py:441:def summarize_types(registry: dict | None = None) -> dict:
03-pipelines/judge/runs.py:454:            ok, why = revalidate_verdict(v, vf, registry, mod_ok)
03-pipelines/judge/runs.py:458:                         "failures": len(v.get("failures", [])), "revalidation": "ok" if ok else why[:3]})

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/verify/runner.py | sed -n '1,240p' && nl -ba 03-pipelines/verify/codegate.py | sed -n '1,230p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/judge/runs.py | sed -n '117,142p;178,191p;317,340p;376,485p' && nl -ba 03-pipelines/learn/dashboard.py | sed -n '1,230p' && nl -ba 03-pipelines/learn/tests/test_learn.py | sed -n '1,110p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   117	def evaluate_calibration(key: dict, ballots: dict[str, dict]) -> dict[str, dict]:
   118	    """Per judge: valid or not, with the numbers. `key['labels'][judge]` maps label -> role."""
   119	    out = {}
   120	    for judge, b in ballots.items():
   121	        labels = key["labels"][judge]
   122	        means = core.ballot_means(b)
   123	        by_role = {labels[l]: m for l, m in means.items()}
   124	        anchors = {r: m for r, m in by_role.items() if r.startswith("anchor")}
   125	        slops = {r: m for r, m in by_role.items() if r.startswith("slop")}
   126	        why = []
   127	        worst_a, best_s = min(anchors.values()), max(slops.values())
   128	        if not worst_a > best_s:
   129	            bad = [f"{a} {am} vs {s} {sm}" for a, am in sorted(anchors.items())
   130	                   for s, sm in sorted(slops.items()) if not am > sm]
   131	            why.append("an anchor does not beat a slop control: " + "; ".join(bad[:4]))
   132	        rank_roles = [labels[l] for l in b["ranking"]]
   133	        first_slop = next((i for i, r in enumerate(rank_roles) if r.startswith("slop")), len(rank_roles))
   134	        if any(r.startswith("anchor") for r in rank_roles[first_slop:]):
   135	            why.append("the forced ranking puts a slop control above an anchor: " + " > ".join(rank_roles))
   136	        out[judge] = {"valid": not why, "reasons": why, "anchor_means": dict(sorted(anchors.items())),
   137	                      "slop_means": dict(sorted(slops.items())), "ranking": rank_roles,
   138	                      "margin": round(worst_a - best_s, 4)}
   139	    return out
   140	
   141	
   142	def log_dropped(entry: dict) -> None:
   178	def compute_active(type_: str, registry: dict) -> dict[str, dict]:
   179	    """Per registry judge: is it active now. A judge is active only when its last `CAL_RUNS_REQUIRED`
   180	    calibration runs under the *current* fingerprint (backend, model, family) were all valid. Failed runs stay
   181	    in the window, so a rerun that passes does not erase an earlier failure until three valid runs follow it."""
   182	    hist = read_history(type_)
   183	    out: dict[str, dict] = {}
   184	    for j in registry:
   185	        fp = fingerprint(registry, j)
   186	        rows = [r for r in hist if r["judge"] == j and r["fingerprint"] == fp and r.get("schema") == CAL_SCHEMA]
   187	        last = rows[-CAL_RUNS_REQUIRED:]
   188	        out[j] = {"active": len(last) == CAL_RUNS_REQUIRED and all(r["valid"] for r in last),
   189	                  "recent": [bool(r["valid"]) for r in last], "runs_under_fingerprint": len(rows), "fingerprint": fp}
   190	    return out
   191	
   317	def active_judges(type_: str, registry: dict | None = None) -> tuple[dict[str, str], dict]:
   318	    """The judges allowed to score a real asset: recomputed from the calibration history and the *current*
   319	    registry, so a judge whose backend, model or family changed since it was calibrated is not active."""
   320	    p = type_dir(type_) / "calibration.json"
   321	    if not p.is_file():
   322	        raise core.JudgeError(f"{type_} is not calibrated: run `engine judge calibrate {type_}`")
   323	    cal = json.loads(p.read_text("utf-8"))
   324	    if cal.get("schema") != CAL_SCHEMA:
   325	        raise core.JudgeError(f"{type_}: the calibration was made under an older ballot format; run "
   326	                              f"`engine judge calibrate {type_}` again")
   327	    registry = registry or panel.load_registry()
   328	    state = compute_active(type_, registry)
   329	    active = {j: registry[j]["family"] for j, st_ in state.items() if st_["active"]}
   330	    fams = sorted(set(active.values()))
   331	    if len(fams) < core.PASS_RULE["min_families"]:
   332	        raise core.JudgeError(f"{type_} has only {len(fams)} active family(ies); "
   333	                              f"at least {core.PASS_RULE['min_families']} are needed")
   334	    return active, {**cal, "active": sorted(active), "active_families": fams}
   335	
   336	
   337	_REVISION = re.compile(r"-r(\d+)$")
   338	
   339	
   340	def example_of(subject_id: str) -> tuple[str, int]:
   376	def finish_run(pdir: Path, *, type_: str, subject_id: str, source_url: str, rights_note: str, candidate: Path,
   377	               judges: dict[str, str], calibration: dict, out: Path, rehearsal: bool = False,
   378	               registry: dict | None = None, example_id: str | None = None, revision: int | None = None) -> dict:
   379	    probe = modality_doc()
   380	    registry = registry or panel.load_registry()
   381	    if example_id is None:
   382	        example_id, revision = example_of(subject_id)
   383	    mod_ok = modality_ok_map(probe, registry)
   384	    res = core.check_pack(pdir, candidate_path=candidate, active={type_: calibration["active"]}, modality_ok=mod_ok,
   385	                          registry=registry)
   386	    res.update({"subject_id": subject_id, "example_id": example_id, "revision": revision or 1,
   387	                "checked_at": utc_now(), "pack": core.rel(pdir)})
   388	    atomic_write_json(out, res)
   389	    write_run_rows(res, source_url=source_url, rights_note=rights_note, rehearsal=rehearsal)
   390	    return res
   391	
   392	
   393	def write_run_rows(res: dict, *, source_url: str, rights_note: str, rehearsal: bool = False) -> None:
   394	    st = datamod.default_store()
   395	    pub_sha = res.get("candidate_sha256")
   396	    for j, jv in res.get("judges", {}).items():
   397	        st.append("judgements", {
   398	            "judge": j, "subject_id": res["subject_id"], "family": jv.get("family"),
   399	            "modality": res.get("modality"), "passed": bool(jv.get("passed")), "sealed": not res.get("sealed"),
   400	            "mean": jv.get("candidate_mean"), "scores": jv.get("candidate_dimensions"),
   401	            "verdict": {"failures": jv.get("failures"), "by_role": jv.get("scores_by_role")},
   402	            "blind_pack_sha256": pub_sha, "rights_note": rights_note, "source_url": source_url,
   403	            "data": {"kind": "panel", "type": res.get("type"), "pack": res.get("pack")},
   404	        }, rehearsal=rehearsal, idempotency_key=f"run:{res['pack_id']}:{j}")
   405	    st.append("judgements", {
   406	        "judge": "panel", "subject_id": res["subject_id"], "modality": res.get("modality"),
   407	        "passed": bool(res["passed"]), "verdict": {"failures": res["failures"], "families": res.get("families_passed")},
   408	        "blind_pack_sha256": pub_sha, "rights_note": rights_note, "source_url": source_url,
   409	        "data": {"kind": "panel-verdict", "type": res.get("type"), "pack": res.get("pack")},
   410	    }, rehearsal=rehearsal, idempotency_key=f"run:{res['pack_id']}:panel")
   411	
   412	
   413	# ---- summary of every example (review P10 BLOCK: a failed example must not be hidden by a later pass) -------
   414	def required_examples() -> dict[str, list[str]]:
   415	    """`04-agents/judges/required-examples.json`: the example ids each type must have passed (SPEC 6.2)."""
   416	    p = core.judges_dir() / "required-examples.json"
   417	    if not p.is_file():
   418	        return {}
   419	    return json.loads(p.read_text("utf-8")).get("required", {})
   420	
   421	
   422	def revalidate_verdict(v: dict, vpath: Path, registry: dict, mod_ok: dict[str, set[str]]) -> tuple[bool, list[str]]:
   423	    """Re-run the pass check on the pack a verdict came from, so a cached `passed: true` is never trusted and a
   424	    pack that was edited, lost its ballots or no longer verifies counts as a failure."""
   425	    rel_pack = v.get("pack")
   426	    pack = core.root() / rel_pack if rel_pack else None
   427	    if pack is None or not (pack / "pack.json").is_file():
   428	        return False, ["the pack behind this verdict is missing"]
   429	    try:
   430	        type_ = core.load_pack(pack)["type"]
   431	        active, _ = active_judges(type_, registry)
   432	    except core.JudgeError as exc:
   433	        return False, [f"cannot revalidate: {exc}"]
   434	    try:
   435	        res = core.check_pack(pack, active={type_: sorted(active)}, modality_ok=mod_ok, registry=registry)
   436	    except Exception as exc:                                     # a broken pack must fail, never raise past the summary
   437	        return False, [f"cannot revalidate: {type(exc).__name__}: {exc}"]
   438	    return bool(res["passed"]), list(res.get("failures", []))
   439	
   440	
   441	def summarize_types(registry: dict | None = None) -> dict:
   442	    registry = registry or panel.load_registry()
   443	    blind = core.blind_dir()
   444	    probe_doc = modality_doc() if (core.judges_dir() / "modality.json").is_file() else {"accepted": {}}
   445	    mod_ok = modality_ok_map(probe_doc, registry) if registry else {}
   446	    required = required_examples()
   447	    types: dict = {}
   448	    for t in TYPES:
   449	        rows = []
   450	        for vf in sorted((blind / t).glob("*/verdict.json")) if (blind / t).is_dir() else []:
   451	            v = json.loads(vf.read_text("utf-8"))
   452	            ex, rev = example_of(v.get("subject_id") or vf.parent.name)
   453	            ex, rev = v.get("example_id", ex), v.get("revision", rev)
   454	            ok, why = revalidate_verdict(v, vf, registry, mod_ok)
   455	            rows.append({"subject": v.get("subject_id"), "example_id": ex, "revision": rev, "passed": bool(ok),
   456	                         "recorded_passed": bool(v.get("passed")), "checked_at": v.get("checked_at"),
   457	                         "families_passed": v.get("families_passed"), "verdict": str(vf.relative_to(core.root())),
   458	                         "failures": len(v.get("failures", [])), "revalidation": "ok" if ok else why[:3]})
   459	        rows.sort(key=lambda r: (r["checked_at"] or ""))
   460	        latest: dict[str, dict] = {}
   461	        for r in rows:
   462	            cur = latest.get(r["example_id"])
   463	            if cur is None or (r["revision"], r["checked_at"] or "") > (cur["revision"], cur["checked_at"] or ""):
   464	                latest[r["example_id"]] = r
   465	        need = required.get(t, [])
   466	        missing = [e for e in need if e not in latest]
   467	        failing = sorted(e for e, r in latest.items() if not r["passed"])
   468	        all_pass = bool(latest) and not failing and not missing and bool(need)
   469	        types[t] = {"status": "judged" if rows else "waiting", "runs": rows,
   470	                    "examples": {e: {"latest": r["subject"], "revision": r["revision"], "passed": r["passed"]}
   471	                                 for e, r in sorted(latest.items())},
   472	                    "required": need, "missing_required": missing, "failing_examples": failing,
   473	                    **({} if rows else {"waiting_for": "a finished " + t + " asset and a matched comparison; run "
   474	                                        "`bin/engine judge asset --type " + t + " ...`"}),
   475	                    "latest_passed": all_pass, "any_passed": any(r["passed"] for r in rows)}
   476	    return types
     1	"""dashboard.html and dashboard.json (rubric H2).
     2	
     3	Order is fixed by BRIEF section 8: paid pilots, accepted work, cash collected, booked calls and citations on the 20
     4	target prompts come first; content learning from live posts second; the rehearsal view third, in its own labelled
     5	box; production counts (capacity, not success) last. A figure that is not known reads "unavailable", never 0.
     6	
     7	Each figure is computed here in Python from the JSONL rows. `dashboard.json` carries the SQL that gives the same
     8	number on `data/engine.sqlite`, and `spotcheck.py` runs that SQL against the page, so the two paths must agree.
     9	"""
    10	from __future__ import annotations
    11	
    12	import base64
    13	import html
    14	import json
    15	import re
    16	from datetime import datetime
    17	from pathlib import Path
    18	
    19	from _lib.data import Store
    20	from measure import business, store as mstore
    21	from measure.definitions import UNAVAILABLE
    22	
    23	from . import VERSION, review
    24	from .join import JPost, join_posts
    25	
    26	TARGET_PROMPTS = 20
    27	CITE_ENGINES = ("chatgpt", "claude", "gemini", "google_ai_mode")
    28	PLATFORMS = ("instagram", "tiktok", "youtube")
    29	# BRIEF section 8, in the order the page must lead with: paid pilots, accepted work, cash, booked calls, citations.
    30	BRIEF8_FIRST = ("biz_paid_pilots", "biz_accepted_work", "biz_cash_collected_usd", "biz_booked_calls", "cite_prompts_cited")
    31	
    32	
    33	def network_refs(page: str) -> list[str]:
    34	    """Everything in the page that could load or send something: a URL, a script tag, a src/href/action that is not an
    35	    in-page anchor or a data: URI, an @import, a url() that is not a data: URI, a meta refresh or a form."""
    36	    p = page.replace("http://www.w3.org/2000/svg", "")
    37	    out = [m for m in re.findall(r"https?://[^\s\"')<>]+", p)]
    38	    out += re.findall(r"<script\b", p, re.I)
    39	    out += re.findall(r"<(?:iframe|object|embed|link|form|base)\b", p, re.I)
    40	    out += [f"{a}={v}" for a, v in re.findall(r"\b(src|href|action|srcset|poster|formaction)\s*=\s*[\"']?([^\s\"'>]*)", p, re.I)
    41	            if not (v.startswith("#") or v.lower().startswith("data:") or v == "")]
    42	    out += re.findall(r"@import\b[^;]*", p, re.I)
    43	    out += [f"url({v})" for v in re.findall(r"url\(\s*[\"']?([^)\"']*)", p, re.I) if not v.strip().lower().startswith("data:")]
    44	    out += re.findall(r"<meta[^>]+http-equiv\s*=\s*[\"']?refresh[^>]*>", p, re.I)
    45	    return out
    46	
    47	
    48	def _q(v: str) -> str:
    49	    """A value placed in a single-quoted SQL literal in dashboard.json."""
    50	    return str(v).replace("'", "''")
    51	
    52	# the rehearsal tables, minus rows a later row supersedes (the live_ views do this for live rows only)
    53	CTE = ("WITH reh_m AS (SELECT * FROM metrics WHERE rehearsal=1 AND id NOT IN (SELECT supersedes FROM metrics WHERE rehearsal=1 AND supersedes IS NOT NULL)), "
    54	       "reh_p AS (SELECT * FROM posts WHERE rehearsal=1 AND id NOT IN (SELECT supersedes FROM posts WHERE rehearsal=1 AND supersedes IS NOT NULL)) ")
    55	OKROW = "json_extract(m.data,'$.status')='ok'"
    56	NOTDISP = "COALESCE(json_extract(m.data,'$.disputed'),0)=0"
    57	LATEST_CITE = ("WITH latest AS (SELECT engine, prompt_id, MAX(observed_at) AS m FROM live_aeo_checks WHERE engine<>'site-check' AND status='ok' "
    58	               "AND CAST(prompt_id AS INTEGER) BETWEEN 1 AND 20 GROUP BY engine, prompt_id), "
    59	               "cur AS (SELECT a.* FROM live_aeo_checks a JOIN latest l ON a.engine=l.engine AND a.prompt_id=l.prompt_id AND a.observed_at=l.m WHERE a.status='ok') ")
    60	
    61	
    62	def fmt(v, kind: str) -> str:
    63	    if v is None:
    64	        return UNAVAILABLE
    65	    if kind == "int":
    66	        return f"{int(round(v)):,}"
    67	    if kind == "f3":
    68	        return f"{v:.3f}"
    69	    if kind == "f2":
    70	        return f"{v:.2f}"
    71	    if kind == "usd":
    72	        return f"${v:,.0f}"
    73	    return str(v)
    74	
    75	
    76	class Figs:
    77	    def __init__(self):
    78	        self.items: list[dict] = []
    79	        self.by_id: dict[str, dict] = {}
    80	
    81	    def add(self, id: str, label: str, section: str, value, fmt_kind: str = "int", *, kind: str = "sql", sql: str | None = None,
    82	            store: str = "live", note: str | None = None, check: dict | None = None) -> str:
    83	        f = {"id": id, "label": label, "section": section, "value": value, "fmt": fmt_kind, "kind": kind if value is not None or kind != "sql" else "sql",
    84	             "display": fmt(value, fmt_kind), "sql": sql, "store": store, "note": note, "check": check}
    85	        if id in self.by_id:
    86	            raise ValueError(f"duplicate figure id {id}")
    87	        self.items.append(f)
    88	        self.by_id[id] = f
    89	        return self.span(id)
    90	
    91	    def span(self, id: str, cls: str = "") -> str:
    92	        f = self.by_id[id]
    93	        v = "unavailable" if f["value"] is None else (repr(round(f["value"], 6)) if isinstance(f["value"], float) else str(f["value"]))
    94	        klass = "fig" + (" fig-na" if f["value"] is None else "") + (f" {cls}" if cls else "")
    95	        return (f'<span class="{klass}" data-figure="{html.escape(id, True)}" data-value="{html.escape(v, True)}" '
    96	                f'data-kind="{f["kind"]}">{html.escape(f["display"])}</span>')
    97	
    98	
    99	def _font_css(root: Path) -> str:
   100	    fonts = root / "05-brand" / "fonts"
   101	    out = []
   102	    for fam, f, style, weight in (("Inter", "Inter.woff2", "normal", "100 900"), ("Cormorant Garamond", "CormorantGaramond-normal.woff2", "normal", "300 700"),
   103	                                  ("Cormorant Garamond", "CormorantGaramond-italic.woff2", "italic", "300 700")):
   104	        b = base64.b64encode((fonts / f).read_bytes()).decode()
   105	        out.append(f'@font-face{{font-family:"{fam}";font-style:{style};font-weight:{weight};font-display:swap;'
   106	                   f'src:url(data:font/woff2;base64,{b}) format("woff2")}}')
   107	    return "\n".join(out)
   108	
   109	
   110	# ---- figure collection -----------------------------------------------------------------------------
   111	def _citations(store: Store) -> dict:
   112	    """Independent Python path for the citation figures: latest ok observation per (engine, prompt), prompts 1 to 20."""
   113	    rows = store.current("aeo_checks", rehearsal=False)
   114	    latest: dict[tuple, dict] = {}
   115	    for r in rows:
   116	        pid = str(r["prompt_id"])
   117	        if r["engine"] == "site-check" or r["status"] != "ok" or not pid.isdigit() or not 1 <= int(pid) <= TARGET_PROMPTS:
   118	            continue
   119	        k = (r["engine"], pid)
   120	        if k not in latest or r["observed_at"] > latest[k]["observed_at"]:
   121	            latest[k] = r
   122	    engines = sorted({e for e, _ in latest} | set(CITE_ENGINES))
   123	    per = {}
   124	    for e in engines:
   125	        got = [r for (en, _), r in latest.items() if en == e]
   126	        per[e] = {"observed": len(got), "cited": sum(1 for r in got if (r.get("data") or {}).get("citation") is True)}
   127	    cited_prompts = {pid for (e, pid), r in latest.items() if (r.get("data") or {}).get("citation") is True}
   128	    observed_prompts = {pid for (_, pid) in latest}
   129	    return {"per": per, "cited_prompts": len(cited_prompts), "observed_prompts": len(observed_prompts)}
   130	
   131	
   132	def collect(store: Store, root: Path, now: datetime) -> tuple[Figs, dict]:
   133	    F = Figs()
   134	    biz = business.load(store.root)   # data/business_export.json lives next to the data it describes
   135	    cit = _citations(store)
   136	    reh_m = store.current("metrics", rehearsal=True)
   137	    reh_p = store.current("posts", rehearsal=True)
   138	    plat = {p["id"]: p["platform"] for p in reh_p}
   139	    spans: dict[str, str] = {}
   140	
   141	    # 1 business measures -----------------------------------------------------------------------------
   142	    for key, label, kind in business.FIELDS:
   143	        v = biz["values"][key]
   144	        spans[key] = F.add(f"biz_{key}", label, "business", v, "usd" if kind == "usd" else "int",
   145	                           kind="export" if v is not None else "unavailable", store="export",
   146	                           check={"type": "export_field", "field": key},
   147	                           note=None if v is not None else (biz["problems"][0] if biz["problems"] else "the export does not hold this field"))
   148	    for a in business.ATTRIBUTION:
   149	        spans[f"attr_{a}"] = F.add(f"biz_attr_{a}", f"Attribution: {a.replace('_', ' ')}", "business", biz["attribution"][a], "int",
   150	                                   kind="export" if biz["attribution"][a] is not None else "unavailable", store="export",
   151	                                   check={"type": "export_attr", "field": a})
   152	    spans["cite"] = F.add("cite_prompts_cited", f"Target prompts with a citation of our site (of {TARGET_PROMPTS})", "business", cit["cited_prompts"], "int",
   153	                          sql=LATEST_CITE + "SELECT COUNT(DISTINCT prompt_id) FROM cur WHERE json_extract(data,'$.citation')=1")
   154	    spans["cite_obs"] = F.add("cite_prompts_observed", f"Target prompts observed in at least one engine (of {TARGET_PROMPTS})", "business", cit["observed_prompts"], "int",
   155	                              sql=LATEST_CITE + "SELECT COUNT(DISTINCT prompt_id) FROM cur")
   156	    for e, d in cit["per"].items():
   157	        spans[f"cite_obs_{e}"] = F.add(f"cite_{e}_observed", f"{e}: prompts observed", "business", d["observed"], "int",
   158	                                       sql=LATEST_CITE + f"SELECT COUNT(*) FROM cur WHERE engine='{_q(e)}'")
   159	        if d["observed"]:
   160	            spans[f"cite_cit_{e}"] = F.add(f"cite_{e}_cited", f"{e}: prompts cited", "business", d["cited"], "int",
   161	                                           sql=LATEST_CITE + f"SELECT COUNT(*) FROM cur WHERE engine='{_q(e)}' AND json_extract(data,'$.citation')=1")
   162	        else:
   163	            spans[f"cite_cit_{e}"] = F.add(f"cite_{e}_cited", f"{e}: prompts cited", "business", None, "int", kind="unavailable",
   164	                                           check={"type": "sql_zero", "sql": LATEST_CITE + f"SELECT COUNT(*) FROM cur WHERE engine='{_q(e)}'"},
   165	                                           note="not observed: this is not a score of 0")
   166	
   167	    # 2 content learning (live) -----------------------------------------------------------------------
   168	    spans["live_posts"] = F.add("live_posts", "Posts published", "content", len(store.current("posts", rehearsal=False)), "int", sql="SELECT COUNT(*) FROM live_posts")
   169	    spans["live_metrics"] = F.add("live_metric_rows", "Metric rows read", "content", len(store.current("metrics", rehearsal=False)), "int", sql="SELECT COUNT(*) FROM live_metrics")
   170	
   171	    # 3 rehearsal view ---------------------------------------------------------------------------------
   172	    def rc(id, label, value, where, note=None):
   173	        spans[id] = F.add(id, label, "rehearsal", value, "int", store="rehearsal", note=note,
   174	                          sql=CTE + f"SELECT COUNT(*) FROM reh_m m WHERE {where}")
   175	    rc("reh_reads", "In-window reads stored", sum(1 for r in reh_m if (r.get("data") or {}).get("status") == "ok"), OKROW)
   176	    rc("reh_stray", "Late or early reads kept outside every window", sum(1 for r in reh_m if (r.get("data") or {}).get("status") == "stray"),
   177	       "json_extract(m.data,'$.status')='stray'")
   178	    rc("reh_missed", "Windows closed with no read", sum(1 for r in reh_m if mstore.is_missed(r)), "m.source='missed_window'")
   179	    rc("reh_disputed", "Readings in a disputed window", sum(1 for r in reh_m if (r.get("data") or {}).get("disputed")),
   180	       "COALESCE(json_extract(m.data,'$.disputed'),0)=1")
   181	    rc("reh_hold_na", "Reads with no 3-second hold (unavailable)", sum(1 for r in reh_m if (r.get("data") or {}).get("status") == "ok" and r.get("three_sec_hold") is None),
   182	       f"{OKROW} AND m.three_sec_hold IS NULL")
   183	    rc("reh_watch_na", "Reads with no average watch time (unavailable)", sum(1 for r in reh_m if (r.get("data") or {}).get("status") == "ok" and r.get("avg_watch_s") is None),
   184	       f"{OKROW} AND m.avg_watch_s IS NULL")
   185	    spans["reh_posts"] = F.add("reh_posts", "Rehearsal posts", "rehearsal", len(reh_p), "int", store="rehearsal",
   186	                               sql=CTE + "SELECT COUNT(*) FROM reh_p")
   187	    for pl in PLATFORMS:
   188	        vals = [r["views"] for r in reh_m if (r.get("data") or {}).get("status") == "ok" and not (r.get("data") or {}).get("disputed")
   189	                and r.get("window") == "7d" and r.get("views") is not None and plat.get(r["post_id"]) == pl]
   190	        spans[f"reh_views_{pl}"] = F.add(f"reh_views7d_{pl}", f"{pl}: views at 7d, all posts", "rehearsal", sum(vals) if vals else None, "int", store="rehearsal",
   191	                                         sql=CTE + f"SELECT SUM(m.views) FROM reh_m m JOIN reh_p p ON p.id=m.post_id WHERE {OKROW} AND {NOTDISP} AND m.window='7d' AND p.platform='{pl}'")
   192	    hv = [r["three_sec_hold"] for r in reh_m if (r.get("data") or {}).get("status") == "ok" and not (r.get("data") or {}).get("disputed")
   193	          and r.get("window") == "7d" and r.get("three_sec_hold") is not None and plat.get(r["post_id"]) == "instagram"]
   194	    spans["reh_hold_ig"] = F.add("reh_hold7d_instagram_mean", "instagram: mean 3-second hold at 7d", "rehearsal", sum(hv) / len(hv) if hv else None, "f3", store="rehearsal",
   195	                                 sql=CTE + f"SELECT AVG(m.three_sec_hold) FROM reh_m m JOIN reh_p p ON p.id=m.post_id WHERE {OKROW} AND {NOTDISP} AND m.window='7d' AND p.platform='instagram'")
   196	
   197	    # 4 production counts -------------------------------------------------------------------------------
   198	    for t, label in (("scripts", "Scripts written"), ("renders", "Renders"), ("assets", "Assets in the register"), ("judgements", "Judge panel rows")):
   199	        spans[f"prod_{t}"] = F.add(f"prod_{t}", label, "production", len(store.current(t, rehearsal=False)), "int", sql=f"SELECT COUNT(*) FROM live_{t}")
   200	    return F, {"spans": spans, "business": biz, "citations": cit}
   201	
   202	
   203	# ---- html ---------------------------------------------------------------------------------------------
   204	def _e(s) -> str:
   205	    return html.escape(str(s))
   206	
   207	
   208	def tile(label: str, span: str, *, na: bool, why: str, src: str, wide: bool = False, unit: str = "") -> str:
   209	    return (f'<div class="tile{" na" if na else ""}{" wide" if wide else ""}"><div class="k">{_e(label)}</div>'
   210	            f'<div class="big">{span}{f" <small>{_e(unit)}</small>" if unit and not na else ""}</div>'
   211	            f'<div class="why">{_e(why)}</div><div class="src">{_e(src)}</div></div>')
   212	
   213	
   214	def business_section(F: Figs, ctx: dict) -> str:
   215	    sp, biz, cit = ctx["spans"], ctx["business"], ctx["citations"]
   216	    why_biz = ("Not published yet. zs-business has not put a read-only aggregate at data/business_export.json; the engine never writes there."
   217	               if not biz["present"] else "The export holds no value for this field.")
   218	    tiles = []
   219	    for key, label, kind in business.FIELDS:
   220	        na = biz["values"][key] is None
   221	        tiles.append(tile(label, sp[key], na=na, why=why_biz if na else f"As of {biz['as_of']}.", src="source: " + (biz["source"] or "zs-business export (none yet)")))
   222	    obs_note = (f"Latest read per engine and prompt. Observed in: " + (", ".join(e for e, d in cit["per"].items() if d["observed"]) or "no engine") +
   223	                "; not observed: " + (", ".join(e for e, d in cit["per"].items() if not d["observed"]) or "none") + ".")
   224	    rows = "".join(f'<tr><td>{_e(e)}</td><td class="num">{sp[f"cite_obs_{e}"]} / {TARGET_PROMPTS}</td><td class="num">{sp[f"cite_cit_{e}"]}</td></tr>' for e in cit["per"])
   225	    cite = (f'<div class="tile wide"><div class="k">Citations of our site on the {TARGET_PROMPTS} target prompts</div>'
   226	            f'<div class="big">{sp["cite"]} <small>of {TARGET_PROMPTS} prompts cited</small></div>'
   227	            f'<div class="why">{sp["cite_obs"]} of {TARGET_PROMPTS} prompts were observed in at least one engine. {_e(obs_note)}</div>'
   228	            f'<table class="eng"><thead><tr><th>engine</th><th class="num">observed</th><th class="num">cited</th></tr></thead><tbody>{rows}</tbody></table>'
   229	            f'<div class="src">source: data/aeo_checks.jsonl (live rows, latest observation per engine and prompt)</div></div>')
   230	    attr = ("<p class=\"muted\" style=\"margin:14px 0 0\">Attribution of the counts above, never merged into them: direct " + sp["attr_direct"] +
     1	"""Learn (P11) in a throwaway store: lift against a hand calculation, thresholds, Spearman, review, dashboard, spot check, H2."""
     2	from __future__ import annotations
     3	
     4	import json
     5	import math
     6	import re
     7	import tempfile
     8	import unittest
     9	from datetime import datetime, timezone
    10	from pathlib import Path
    11	
    12	from _lib import paths
    13	from _lib.data import Store
    14	from learn import calibrate, dashboard, experiments, lift, review, spotcheck
    15	from learn.join import join_posts
    16	from learn.verify import run_h2
    17	from measure import replay
    18	
    19	NOW = datetime(2026, 11, 19, 12, 0, tzinfo=timezone.utc)
    20	CODE_ROOT = paths.DEFAULT_ROOT
    21	
    22	
    23	class Lift(unittest.TestCase):
    24	    """Hand calculation on a seeded set. Prior holds, oldest first: 0.90 0.10 then ten values. Only the newest ten count:
    25	    sorted 0.25 0.30 0.35 0.40 0.45 0.50 0.55 0.60 0.65 0.70, so the median is (0.45 + 0.50) / 2 = 0.475."""
    26	    PRIOR = [0.90, 0.10, 0.30, 0.35, 0.40, 0.45, 0.50, 0.55, 0.60, 0.65, 0.70, 0.25]
    27	
    28	    def test_median_and_lift_equal_the_hand_calculation(self):
    29	        r = lift.lift_value(0.57, self.PRIOR)
    30	        self.assertAlmostEqual(r["baseline"], 0.475, places=12)
    31	        self.assertAlmostEqual(r["lift"], 1.2, places=12)
    32	        self.assertAlmostEqual(lift.lift_value(0.76, self.PRIOR)["lift"], 1.6, places=12)
    33	        self.assertAlmostEqual(lift.lift_value(0.28, self.PRIOR)["lift"], 0.28 / 0.475, places=12)
    34	
    35	    def test_older_than_ten_do_not_count(self):
    36	        self.assertEqual(lift.baseline(self.PRIOR)[1], 10)
    37	
    38	    def test_fewer_than_three_comparables_is_unavailable_not_zero(self):
    39	        r = lift.lift_value(0.5, [0.4, 0.5])
    40	        self.assertIsNone(r["lift"])
    41	        self.assertEqual(r["status"], "unavailable")
    42	
    43	    def test_seeded_check_helper_passes(self):
    44	        self.assertTrue(lift.seeded_check()["ok"])
    45	
    46	    def test_thresholds(self):
    47	        c = lambda **kw: lift.classify({k: {"lift": v} for k, v in kw.items()})
    48	        self.assertEqual(c(a=1.5, b=1.0), "winner")
    49	        self.assertEqual(c(a=1.49, b=1.0), "none")
    50	        self.assertEqual(c(a=0.6, b=1.0), "loser")
    51	        self.assertEqual(c(a=0.61, b=1.0), "none")
    52	        self.assertEqual(c(a=1.8, b=0.5), "mixed")
    53	        self.assertEqual(c(a=None, b=None), "unavailable")
    54	
    55	
    56	class Calibrate(unittest.TestCase):
    57	    def test_spearman_by_hand(self):
    58	        # x ranks 1..5; y = 5 6 7 8 7 has ranks 1 2 3.5 5 3.5; d = 0 0 -0.5 -1 1.5 relative to x ranks 1 2 3 4 5
    59	        # rho = cov / sqrt(vx * vy) = 8 / sqrt(10 * 9.5)
    60	        self.assertAlmostEqual(calibrate.spearman([1, 2, 3, 4, 5], [5, 6, 7, 8, 7]), 8 / math.sqrt(10 * 9.5), places=12)
    61	        self.assertAlmostEqual(calibrate.spearman([1, 2, 3], [3, 2, 1]), -1.0)
    62	        self.assertIsNone(calibrate.spearman([1, 2, 3], [4, 4, 4]))
    63	
    64	    def test_ties_share_the_mean_rank(self):
    65	        self.assertEqual(calibrate.ranks([10, 20, 20, 30]), [1.0, 2.5, 2.5, 4.0])
    66	
    67	
    68	    def test_at_thirty_pairs_the_correlation_is_reported_and_nothing_is_applied(self):
    69	        from types import SimpleNamespace as NS
    70	        class FakeStore:
    71	            def current(self, table, rehearsal):
    72	                return [{"mean": float(i), "subject_id": f"p{i}"} for i in range(30)]
    73	        posts = [NS(id=f"p{i}", spec={}, post={}) for i in range(30)]
    74	        lifts = {f"p{i}": {"metrics": {"three_sec_hold": {"lift": 0.5 + i / 20}}} for i in range(30)}
    75	        r = calibrate.status(FakeStore(), posts, lifts, rehearsal=True)
    76	        self.assertEqual(r["n_pairs"], 30)
    77	        self.assertAlmostEqual(r["rho"], 1.0)
    78	        self.assertTrue(r["tuned"])
    79	        self.assertIn("proposed, not applied", r["line"])
    80	        r29 = calibrate.status(FakeStore(), posts[:29], lifts, rehearsal=True)
    81	        self.assertFalse(r29["tuned"])
    82	        self.assertIn("not tuned", r29["line"])
    83	
    84	
    85	class Experiments(unittest.TestCase):
    86	    def test_metric_follows_the_variable_and_the_stop_rule_names_it(self):
    87	        for var, metric in (("hook_type", "three_sec_hold"), ("ending_type", "avg_watch_s")):
    88	            e = experiments.design([{"field": var, "winner": "a", "loser": "b", "n_winner": 2, "n_loser": 2}], NOW, week="2026-W47")
    89	            self.assertEqual(e["metric"], metric)
    90	            label = experiments.METRIC_LABEL[metric]
    91	            self.assertIn(label, e["hypothesis"])
    92	            self.assertIn(label, e["stop_rule"])
    93	            other = experiments.METRIC_LABEL["avg_watch_s" if metric == "three_sec_hold" else "three_sec_hold"]
    94	            self.assertNotIn(other, e["hypothesis"])
    95	        self.assertIn("Stop at the first of", e["stop_rule"])
    96	
    97	
    98	class Pipeline(unittest.TestCase):
    99	    """One replayed store shared by the class: it is the slow part."""
   100	
   101	    @classmethod
   102	    def setUpClass(cls):
   103	        cls._tmp = tempfile.TemporaryDirectory(prefix="learn-test-")
   104	        cls.root = Path(cls._tmp.name) / "root"
   105	        cls.store = Store(cls.root)
   106	        cls.store.ensure_files()
   107	        replay.run(cls.store, log=lambda m: None)
   108	        cls.out = cls.root / "out"
   109	        cls.r = review.write(cls.store, cls.out, rehearsal=True, now=NOW, source_url="engine:test", rights_note="internal_rehearsal: test")
   110	        cls.d = dashboard.build(cls.store, CODE_ROOT, cls.out, now=NOW)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 08-audit/gate-tests/conftest.py | sed -n '1,100p' && nl -ba 03-pipelines/_lib/paths.py | sed -n '1,85p' && nl -ba bin/engine | sed -n '1,125p' && rg -n 'test|unittest|discover' 03-pipelines/cli.py && ls -la 04-agents/judges/required-examples.json 07-outputs/acceptance-01/learning/dashboard.html 07-outputs/acceptance-01/learning/monday.md 07-outputs/acceptance-01/aeo/HUMAN-needed.json 07-outputs/acceptance-01/email/HUMAN-needed.json data/engine.sqlite && cat 04-agents/judges/required-examples.json 07-outputs/acceptance-01/aeo/HUMAN-needed.json 07-outputs/acceptance-01/email/HUMAN-needed.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 2 in 0ms:
     1	"""pytest setup for the gate tests: put 03-pipelines and this folder on sys.path, keep the engine root clean."""
     2	from __future__ import annotations
     3	
     4	import os
     5	import sys
     6	from pathlib import Path
     7	
     8	HERE = Path(__file__).resolve().parent
     9	ENGINE = HERE.parents[1]
    10	for p in (ENGINE / "03-pipelines", HERE):
    11	    if str(p) not in sys.path:
    12	        sys.path.insert(0, str(p))
    13	
    14	os.environ.pop("ZS_ENGINE_ROOT", None)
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
     1	#!/bin/sh
     2	# ZS marketing engine: the one CLI (SPEC 3.1). Python 3.12 through uv, standard library only.
     3	# Pipelines add subcommands with 03-pipelines/<name>/cli.py; bin/engine.py discovers them.
     4	set -eu
     5	here=$(cd "$(dirname "$0")" && pwd -P)
     6	exec uv run --no-project --python 3.12 --quiet python -X utf8 "$here/engine.py" "$@"
rg: 03-pipelines/cli.py: IO error for operation on 03-pipelines/cli.py: No such file or directory (os error 2)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n 'test|unittest|discover' bin/engine.py; ls -la 04-agents/judges/required-examples.json 07-outputs/acceptance-01/learning/dashboard.html 07-outputs/acceptance-01/learning/monday.md 07-outputs/acceptance-01/aeo/HUMAN-needed.json 07-outputs/acceptance-01/email/HUMAN-needed.json data/engine.sqlite; cat 04-agents/judges/required-examples.json 07-outputs/acceptance-01/aeo/HUMAN-needed.json 07-outputs/acceptance-01/email/HUMAN-needed.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
5:    pipelines, test);
31:def discover() -> dict[str, dict]:
83:    pipes = discover()
-rw-r--r--@ 1 zero-suminc.  staff      636 Nov 19 04:42 04-agents/judges/required-examples.json
-rw-------@ 1 zero-suminc.  staff     1289 Nov 19 05:17 07-outputs/acceptance-01/aeo/HUMAN-needed.json
-rw-------@ 1 zero-suminc.  staff     2172 Nov 19 05:17 07-outputs/acceptance-01/email/HUMAN-needed.json
-rw-------@ 1 zero-suminc.  staff   250445 Nov 19 08:00 07-outputs/acceptance-01/learning/dashboard.html
-rw-------@ 1 zero-suminc.  staff     5250 Nov 19 08:00 07-outputs/acceptance-01/learning/monday.md
-rw-r--r--@ 1 zero-suminc.  staff  9347072 Nov 19 10:12 data/engine.sqlite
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
{
  "drafts": [
    "cold-a-2.eml",
    "cold-a-3.eml",
    "cold-b-1.eml",
    "cold-b-2.eml",
    "cold-b-3.eml",
    "cold.eml",
    "warm-founding.eml",
    "warm-tester.eml",
    "warm.eml"
  ],
  "note": "Written by `engine email package`. This file lists what only a person can do. It carries no tick. A tick is the person's own edit, with their name and the date.",
  "status": "OPEN",
  "ticked_by": null,
  "ticked_on": null,
  "to_do": [
    {
      "id": "H1",
      "supplies": "rel:<ref> and one sentence per person",
      "what": "Confirm the real relationship behind each warm draft. The relationship text in the drafts is a rehearsal fixture, not a fact. Supply the real connection from the contact record in zs-business (ZAB-32)."
    },
    {
      "id": "H2",
      "supplies": "one reply per draft",
      "what": "Read the exact text of every draft and approve it. Approval is a Slack reply `approve <12 hex>` on the review card for that draft, from an allowlisted person (03-pipelines/gate)."
    },
    {
      "id": "H3",
      "supplies": "cleared_by and evidence per ticket",
      "what": "Cold mail only: clear ZAB-51 (product name), ZAB-40 (mailboxes and tool) and ZAB-41 (first batch) in 06-templates/email/blockers.json, with the evidence for each."
    },
    {
      "id": "H4",
      "supplies": "mailbox, postal address",
      "what": "Cold mail only: supply the real sender mailbox on the chosen domain and the real postal address (06-templates/email/footers.json, approved=true)."
    },
    {
      "id": "H5",
      "supplies": "DNS records at the chosen domain (ZAB-71, ZAB-40)",
      "what": "Cold mail only: the sender domain must pass `engine email preflight` (SPF, DKIM, DMARC, unsubscribe headers)."
    },
    {
      "id": "H6",
      "supplies": "directory file, vault entry",
      "what": "Put real recipient addresses in the private directory (ZS_EMAIL_DIRECTORY, outside this repo) and the commitment key in ZS Vault (ZS_EMAIL_COMMIT_KEY)."
    }
  ],
  "who": {
    "approver": "the ZAB-55 approver (open: Devin, Alex or Meagan)",
    "note": "BRIEF hard rule: a person approves every send to a real person."
  }
}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n 'def __init__|def current|def ensure' 03-pipelines/_lib/data.py && sed -n '1,155p' 03-pipelines/_lib/data.py && nl -ba 03-pipelines/learn/verify.py | sed -n '1,175p' && nl -ba 03-pipelines/verify/tests/test_verify.py | sed -n '1,195p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
81:    def __init__(self) -> None:
89:    def __init__(self, root: str | Path | None = None):
105:    def ensure_files(self) -> None:
408:    def current(self, table: str, *, rehearsal: bool | None = False) -> list[dict]:
"""JSONL store: the durable record (SPEC 3.5). SQLite is a disposable index built from these files.

Guarantees
  * One writer at a time: an exclusive `flock` on data/.writer.lock covers check, repair and append.
  * Each row is one `write()` of a full line to an O_APPEND file, then `fsync`. A crash leaves at most
    one unterminated tail.
  * A torn tail (bytes after the last newline) is quarantined before the next append. If the tail is a
    complete valid row, only the missing newline is repaired.
  * An idempotency key writes once per table. A repeat returns the first row and writes nothing.
  * Rehearsal rows go to data/_rehearsal/ and never count as live.
  * Corrections append a superseding row. Rows are never edited in place.
  * `audit` rows form a hash chain computed under the same lock.
"""
from __future__ import annotations

import base64
import fcntl
import json
import os
import secrets
import time
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterator

from . import paths, schema
from .atomic import atomic_write_bytes, fsync_dir
from .hashing import sha256_bytes, sha256_json

LOCK_TIMEOUT_S = 60.0
GENESIS_HASH = "0" * 64


class LockTimeout(RuntimeError):
    pass


class StaleCorrection(RuntimeError):
    """The row to correct was already superseded (two writers corrected the same predecessor)."""


def utc_now() -> str:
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
    bad_lines: list[tuple[int, str]]      # (line number, reason)
    torn_tail: bool

    @property
    def ok(self) -> bool:
        return not self.bad_lines and not self.torn_tail


class _Index:
    """Incremental id and idempotency-key index for one JSONL file (valid while the file only grows)."""
    __slots__ = ("inode", "offset", "ids", "idem")

    def __init__(self) -> None:
        self.inode = -1
        self.offset = 0
        self.ids: set[str] = set()
        self.idem: dict[str, dict] = {}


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
     1	"""H2 checks: the dashboard and the Monday review (rubric H2, CMD half; the Monday read-through is HUMAN).
     2	
     3	`run_h2(store, out_dir)` is importable so `engine verify H2` (P13) can call it. It reads the files as written, so a
     4	page that was hand-edited or is stale fails here.
     5	"""
     6	from __future__ import annotations
     7	
     8	import json
     9	import re
    10	from pathlib import Path
    11	
    12	from _lib.data import Store
    13	
    14	from . import spotcheck
    15	from .dashboard import BRIEF8_FIRST, network_refs
    16	
    17	SECTION_ORDER = ("business", "content", "rehearsal", "production", "checks")
    18	
    19	
    20	def _check(name: str, ok: bool, detail: str) -> dict:
    21	    return {"name": name, "ok": bool(ok), "detail": detail}
    22	
    23	
    24	def _sections(page: str) -> dict[str, str]:
    25	    out = {}
    26	    for m in re.finditer(r'<section id="([a-z]+)">(.*?)</section>', page, re.S):
    27	        out[m.group(1)] = m.group(2)
    28	    return out
    29	
    30	
    31	def run_h2(store: Store | None = None, out_dir=None, *, spot: bool = True, rebuild: bool = True) -> dict:
    32	    from _lib.data import default_store
    33	    store = store or default_store()
    34	    out = Path(out_dir) if out_dir else store.root / "07-outputs" / "acceptance-01" / "learning"
    35	    checks: list[dict] = []
    36	    files = {n: out / n for n in ("dashboard.html", "dashboard.json", "monday.md", "review.facts.json")}
    37	    missing = [n for n, p in files.items() if not p.exists()]
    38	    checks.append(_check("files written", not missing, "dashboard.html, dashboard.json, monday.md and review.facts.json exist" if not missing else "missing: " + ", ".join(missing)))
    39	    if missing:
    40	        return {"id": "H2", "ok": False, "out_dir": str(out), "checks": checks, "failed": [c["name"] for c in checks if not c["ok"]]}
    41	    page = files["dashboard.html"].read_text(encoding="utf-8")
    42	    doc = json.loads(files["dashboard.json"].read_text(encoding="utf-8"))
    43	    md = files["monday.md"].read_text(encoding="utf-8")
    44	    facts = json.loads(files["review.facts.json"].read_text(encoding="utf-8"))
    45	    secs = _sections(page)
    46	
    47	    # 1 order: business measures lead, asset counts come last
    48	    idx = [page.find(f'<section id="{s}">') for s in SECTION_ORDER]
    49	    ok = all(i >= 0 for i in idx) and idx == sorted(idx)
    50	    first = list(doc.get("business_first") or [])
    51	    first_ok = first == list(BRIEF8_FIRST)
    52	    first_page = re.findall(r'data-figure="([^"]+)"', secs.get("business", ""))
    53	    lead = [x for x in first_page if x in BRIEF8_FIRST]
    54	    checks.append(_check("leads with BRIEF section 8 measures", ok and first_ok and lead[:5] == list(BRIEF8_FIRST[:5]) and "prod_assets" not in first_page,
    55	                         f"section order {[s for _, s in sorted(zip(idx, SECTION_ORDER))]}; first figures on the page: {lead[:5]}; production counts sit after the rehearsal view"))
    56	
    57	    # 2 rehearsal view separate and labelled
    58	    reh = secs.get("rehearsal", "")
    59	    reh_ids = {f["id"] for f in doc["figures"] if f["store"] == "rehearsal"}
    60	    outside = [i for i in re.findall(r'data-figure="([^"]+)"', page.replace(reh, "")) if i in reh_ids]
    61	    checks.append(_check("rehearsal data is a separate labelled view", "internal_rehearsal" in reh and "INTERNAL REHEARSAL" in reh and not outside,
    62	                         f"banner and label present in section 3; rehearsal figures outside it: {len(outside)}"))
    63	
    64	    # 3 no network, no script
    65	    bad = network_refs(page)
    66	    checks.append(_check("page loads nothing from the network", not bad,
    67	                         "no URL, no script tag, no external src, href, action, import or url()" if not bad else f"found {bad[:3]}"))
    68	
    69	    # 4 every json figure is on the page once as a data-figure span
    70	    ids = re.findall(r'data-figure="([^"]+)"', page)
    71	    jids = [f["id"] for f in doc["figures"]]
    72	    dup = {i for i in ids if ids.count(i) > 1}
    73	    checks.append(_check("figure list matches the page", set(ids) == set(jids) and not dup,
    74	                         f"{len(jids)} figures in dashboard.json, {len(set(ids))} distinct on the page; duplicates: {sorted(dup)[:3]}"))
    75	
    76	    # 5 an unavailable figure never shows 0
    77	    zero_na = [f["id"] for f in doc["figures"] if f["kind"] in ("unavailable", "state") and f["display"] != "unavailable"]
    78	    checks.append(_check("unknown figures read unavailable, never 0", not zero_na,
    79	                         f"{doc['figure_counts'].get('unavailable', 0)} unavailable figures all read 'unavailable'" if not zero_na else f"shown as a number: {zero_na[:3]}"))
    80	
    81	    # 6 monday.md structure
    82	    win_h, lose_h = re.search(r"^## Winners \((\d+)\)", md, re.M), re.search(r"^## Losers \((\d+)\)", md, re.M)
    83	    n_win, n_lose = (int(win_h.group(1)) if win_h else -1), (int(lose_h.group(1)) if lose_h else -1)
    84	    sw, sl = facts["shared_winners"], facts["shared_losers"]
    85	    shared_ok = (n_win > 0 and bool(sw["all"] or sw["most"]) and "Shared by every winner" in md) and (n_lose > 0 and bool(sl["all"] or sl["most"]) and "Shared by every loser" in md)
    86	    checks.append(_check("monday.md has winners and losers with shared spec fields", shared_ok,
    87	                         f"{n_win} winners share {sw['all'] or sw['most']}; {n_lose} losers share {sl['all'] or sl['most']}"))
    88	    exp_sec = md.split("## One experiment", 1)[1].split("\n## ", 1)[0] if "## One experiment" in md else ""
    89	    stops = re.findall(r"\*\*Stop rule:\*\* (.+)", exp_sec)
    90	    vars_ = re.findall(r"\*\*Variable:\*\*", exp_sec)
    91	    checks.append(_check("one experiment with a stop rule", len(vars_) == 1 and len(stops) == 1 and len(stops[0]) > 30,
    92	                         f"{len(vars_)} experiment; stop rule: {stops[0] if stops else 'none'}"))
    93	    ch_sec = md.split("## Three proposed changes", 1)[1].split("\n## ", 1)[0] if "## Three proposed changes" in md else ""
    94	    nums = re.findall(r"^(\d+)\. ", ch_sec, re.M)
    95	    checks.append(_check("three proposed changes", nums == ["1", "2", "3"] and len(facts["changes"]) == 3, f"{len(nums)} numbered changes in monday.md, {len(facts['changes'])} in the facts"))
    96	    below = facts["calibration"]["tuned"] is False
    97	    checks.append(_check('"not tuned" below 30 posts', "not tuned" in md and below,
    98	                         facts["calibration"]["line"]))
    99	
   100	    # 7 the review is recorded for a person to decide, not applied
   101	    exps = [e for e in store.current("experiments", rehearsal=facts["store"] == "rehearsal") if e.get("week") == facts["week"]]
   102	    revs = [r for r in store.current("reviews", rehearsal=facts["store"] == "rehearsal") if r.get("kind") == "monday" and r.get("week") == facts["week"]]
   103	    checks.append(_check("experiment and review rows stored, nothing applied", len(exps) >= 1 and len(revs) >= 1 and all(e["status"] == "proposed" for e in exps),
   104	                         f"{len(exps)} experiment row(s) status {sorted({e['status'] for e in exps})}; {len(revs)} review row(s), decided_by {[r.get('decided_by') for r in revs]}"))
   105	
   106	    # 8 spot check against SQL
   107	    if spot:
   108	        sc = spotcheck.run(store, out, rebuild=rebuild)
   109	        (out / "spotcheck.json").write_text(json.dumps(sc, indent=1) + "\n", encoding="utf-8")
   110	        checks.append(_check("figures match the SQL (10-figure spot check plus all)", sc["ok"],
   111	                             f"{sc['figures_checked']} page figures checked ({sc['by_kind']}), {sc['monday_cells_checked']} monday.md cells; mismatches: {len(sc['mismatches'])}; sample of 10 all match: {all(s['match'] for s in sc['sample_10'])}"))
   112	    failed = [c["name"] for c in checks if not c["ok"]]
   113	    return {"id": "H2", "ok": not failed, "out_dir": str(out), "checks": checks, "failed": failed,
   114	            "human": "Monday read-through: a person reads monday.md and says whether the winners and losers make sense; see human-H2.md"}
     1	"""engine verify: rubric parse, score arithmetic, the CODE gate (a changed check scores 0), the review index, human records
     2	(forged replies are refused), the findings parse and the Astra comparison and staleness."""
     3	from __future__ import annotations
     4	
     5	import json
     6	import shutil
     7	import tempfile
     8	import unittest
     9	from pathlib import Path
    10	
    11	from _lib.hashing import sha256_file
    12	from _lib.tests.helpers import REAL_ROOT
    13	from verify import astra, codegate, decisions, findings, index, runner, vrubric
    14	from verify import ctx as ctxmod
    15	
    16	HEAD = "OpenAI Codex v0\n--------\nmodel: gpt-6.1-sol\nsandbox: read-only\n--------\nuser\nthe prompt\n"
    17	
    18	
    19	def mkrow(i, w=1, kind="row"):
    20	    return vrubric.Row(i, w, kind, i[0], "CMD", "A/x", "t")
    21	
    22	
    23	def rec(passed=True, points=0, **kw):
    24	    d = {"passed": passed, "points": points, "status": "pass" if passed else "fail", "blocker": None}
    25	    d.update(kw)
    26	    return d
    27	
    28	
    29	class Tmp(unittest.TestCase):
    30	    def setUp(self):
    31	        self._t = tempfile.TemporaryDirectory(prefix="verify-test-")
    32	        self.addCleanup(self._t.cleanup)
    33	        self.root = Path(self._t.name).resolve()
    34	
    35	    def put(self, rel, text):
    36	        p = self.root / rel
    37	        p.parent.mkdir(parents=True, exist_ok=True)
    38	        p.write_text(text, encoding="utf-8")
    39	        return p
    40	
    41	
    42	class RubricTests(unittest.TestCase):
    43	    def test_real_rubric_is_100_points_and_nine_gates(self):
    44	        rows = vrubric.load(REAL_ROOT)
    45	        self.assertEqual(sum(r.weight for r in rows if r.kind == "row"), 100)
    46	        self.assertEqual([r.id for r in rows if r.kind == "gate"], [f"HG{n}" for n in range(1, 10)])
    47	        self.assertEqual(vrubric.by_id(rows)["I4"].weight, 2)
    48	
    49	    def test_a_dropped_row_is_refused(self):
    50	        t = (REAL_ROOT / "01-plan" / "RUBRIC.md").read_text(encoding="utf-8")
    51	        lines = [ln for ln in t.splitlines() if not ln.startswith("| H1 |")]
    52	        d = Path(tempfile.mkdtemp(prefix="rub-"))
    53	        self.addCleanup(shutil.rmtree, d, True)
    54	        (d / "01-plan").mkdir()
    55	        (d / "01-plan" / "RUBRIC.md").write_text("\n".join(lines), encoding="utf-8")
    56	        with self.assertRaises(vrubric.RubricError):
    57	            vrubric.load(d)
    58	
    59	    def test_a_missing_gate_is_refused(self):
    60	        t = (REAL_ROOT / "01-plan" / "RUBRIC.md").read_text(encoding="utf-8")
    61	        lines = [ln for ln in t.splitlines() if not ln.startswith("| HG9 |")]
    62	        d = Path(tempfile.mkdtemp(prefix="rub-"))
    63	        self.addCleanup(shutil.rmtree, d, True)
    64	        (d / "01-plan").mkdir()
    65	        (d / "01-plan" / "RUBRIC.md").write_text("\n".join(lines), encoding="utf-8")
    66	        with self.assertRaises(vrubric.RubricError):
    67	            vrubric.load(d)
    68	
    69	
    70	class ScoreTests(unittest.TestCase):
    71	    def setUp(self):
    72	        self.rows = [mkrow(f"A{n}", 49) for n in (1, 2)] + [mkrow("B1", 2)] + [mkrow(f"HG{n}", 0, "gate") for n in (1, 2)]
    73	        self.ok = {r.id: rec(True, r.weight) for r in self.rows}
    74	        self.nofind = {"open_block": []}
    75	
    76	    def test_all_green_passes(self):
    77	        s = runner.score(self.rows, self.ok, self.nofind)
    78	        self.assertEqual((s["earned"], s["pass"], s["gates_green"]), (100, True, 2))
    79	
    80	    def test_97_fails_even_with_gates_green(self):
    81	        recs = dict(self.ok, B1=rec(False, 0), A1=rec(True, 48))
    82	        s = runner.score(self.rows, recs, self.nofind)
    83	        self.assertEqual(s["earned"], 97)
    84	        self.assertFalse(s["pass"])
    85	
    86	    def test_98_passes_at_the_mark(self):
    87	        recs = dict(self.ok, B1=rec(False, 0))
    88	        self.assertTrue(runner.score(self.rows, recs, self.nofind)["pass"])      # 98
    89	
    90	    def test_a_red_gate_fails_a_perfect_score(self):
    91	        recs = dict(self.ok, HG2=rec(False, 0))
    92	        s = runner.score(self.rows, recs, self.nofind)
    93	        self.assertEqual(s["earned"], 100)
    94	        self.assertFalse(s["pass"])
    95	        self.assertEqual(s["gates_green"], 1)
    96	
    97	    def test_an_open_block_fails_a_perfect_score(self):
    98	        self.assertFalse(runner.score(self.rows, self.ok, {"open_block": ["P11R-B1"]})["pass"])
    99	
   100	    def test_a_row_that_did_not_run_is_not_a_pass(self):
   101	        recs = {k: v for k, v in self.ok.items() if k != "B1"}
   102	        self.assertFalse(runner.score(self.rows, recs, self.nofind)["pass"])
   103	
   104	    def test_waiting_is_zero_and_listed(self):
   105	        recs = dict(self.ok, B1=rec(False, 0, status="waiting"))
   106	        s = runner.score(self.rows, recs, self.nofind)
   107	        self.assertEqual(s["waiting_on_person"], ["B1"])
   108	        self.assertEqual(s["earned"], 98)
   109	
   110	    def test_scorecard_has_one_row_per_id(self):
   111	        doc = {"totals": runner.score(self.rows, self.ok, self.nofind), "run_id": "r", "finished_at": "t", "root": "/x", "rubric_sha256": "0" * 64}
   112	        for r in self.rows:
   113	            self.ok[r.id].update({"code_gate": {"ok": True, "reason": "", "check_sha256": "a" * 64}, "command": "c", "check_file": "f.py", "seconds": 0, "actor": "a",
   114	                                  "checked_at": "t", "inputs": {}, "inputs_sha256": "0" * 64, "artefacts": [], "commands": [], "observed": "o"})
   115	        md = runner.scorecard_md(doc, self.rows, self.ok)
   116	        for r in self.rows:
   117	            self.assertEqual(md.count(f"| {r.id} |"), 1)
   118	
   119	
   120	class CodeGateTests(Tmp):
   121	    """The planted test: a changed check with no Sol review record scores 0."""
   122	
   123	    def review(self, rid="Z1", body="print(1)\n", verdict="clean", header=HEAD, model_out=None):
   124	        rel = f"08-audit/checks/{rid}.py"
   125	        self.put(rel, body)
   126	        sha = sha256_file(self.root / rel)
   127	        out = model_out if model_out is not None else f"codex\nNo findings. {codegate.token(rel, sha)}\n"
   128	        self.put(f"08-audit/checks/reviews/transcripts/{rid}.md", header + out)
   129	        codegate.write_record(self.root, rid, rel, transcript_rel=f"08-audit/checks/reviews/transcripts/{rid}.md", verdict=verdict)
   130	        return rel
   131	
   132	    def test_a_reviewed_check_is_accepted(self):
   133	        rel = self.review()
   134	        self.assertTrue(codegate.check_record(self.root, "Z1", rel).ok)
   135	
   136	    def test_no_record_scores_zero(self):
   137	        rel = "08-audit/checks/Z2.py"
   138	        self.put(rel, "x=1\n")
   139	        v = codegate.check_record(self.root, "Z2", rel)
   140	        self.assertFalse(v.ok)
   141	        self.assertIn("no Sol review record", v.reason)
   142	
   143	    def test_one_changed_byte_voids_the_record(self):
   144	        rel = self.review()
   145	        (self.root / rel).write_text("print(2)\n", encoding="utf-8")
   146	        v = codegate.check_record(self.root, "Z1", rel)
   147	        self.assertFalse(v.ok)
   148	        self.assertIn("changed since its Sol review", v.reason)
   149	
   150	    def test_token_only_in_the_prompt_does_not_count(self):
   151	        rel = "08-audit/checks/Z3.py"
   152	        self.put(rel, "x=3\n")
   153	        sha = sha256_file(self.root / rel)
   154	        # the prompt echo holds the token; the model's own output does not
   155	        self.put("08-audit/checks/reviews/transcripts/Z3.md", HEAD.replace("the prompt", f"print {codegate.token(rel, sha)}") + "codex\nlooks fine\n")
   156	        codegate.write_record(self.root, "Z3", rel, transcript_rel="08-audit/checks/reviews/transcripts/Z3.md", verdict="clean")
   157	        self.assertFalse(codegate.check_record(self.root, "Z3", rel).ok)
   158	
   159	    def test_a_transcript_that_changed_voids_the_record(self):
   160	        rel = self.review()
   161	        t = self.root / "08-audit/checks/reviews/transcripts/Z1.md"
   162	        t.write_text(t.read_text(encoding="utf-8") + "extra\n", encoding="utf-8")
   163	        self.assertFalse(codegate.check_record(self.root, "Z1", rel).ok)
   164	
   165	    def test_other_model_or_writable_sandbox_is_refused(self):
   166	        rel = self.review(rid="Z4", header=HEAD.replace("gpt-6.1-sol", "gpt-6-luna"))
   167	        self.assertFalse(codegate.check_record(self.root, "Z4", rel).ok)
   168	        rel = self.review(rid="Z5", header=HEAD.replace("read-only", "workspace-write"))
   169	        self.assertFalse(codegate.check_record(self.root, "Z5", rel).ok)
   170	
   171	    def test_fixed_after_escalation_needs_closed_findings(self):
   172	        rel = self.review(rid="Z6", verdict="fixed-after-escalation", model_out="codex\nBLOCK x\n")
   173	        v = codegate.check_record(self.root, "Z6", rel)
   174	        self.assertFalse(v.ok)                                  # lists no findings
   175	        sha = sha256_file(self.root / rel)
   176	        self.put("08-audit/findings.jsonl", json.dumps({"id": "F1", "status": "open", "severity": "BLOCK"}) + "\n")
   177	        codegate.write_record(self.root, "Z6", rel, transcript_rel="08-audit/checks/reviews/transcripts/Z6.md", verdict="fixed-after-escalation", closed_findings=["F1"])
   178	        self.assertFalse(codegate.check_record(self.root, "Z6", rel).ok)          # F1 still open
   179	        self.put("08-audit/findings.jsonl", json.dumps({"id": "F1", "status": "fixed", "severity": "BLOCK"}) + "\n")
   180	        self.assertTrue(codegate.check_record(self.root, "Z6", rel).ok)
   181	
   182	    def test_run_check_scores_zero_for_a_changed_check_and_full_points_when_reviewed(self):
   183	        rel = self.review(rid="Z7", body="def run(ctx):\n    return ctx.passed('fine')\n")
   184	        self.put("03-pipelines/verify/core.py", "x = 1\n")
   185	        self.put("01-plan/RUBRIC.md", "# r\n")
   186	        tr = "08-audit/checks/reviews/transcripts/core.md"
   187	        files = {k: sha256_file(self.root / k) for k in codegate.core_members(self.root)}
   188	        self.put(tr, HEAD + "codex\n" + "\n".join(codegate.token(k, v) for k, v in files.items()) + "\n")
   189	        codegate.write_core_record(self.root, transcript_rel=tr, verdict="clean")
   190	        core = codegate.check_core(self.root)
   191	        self.assertTrue(core.ok, core.reason)
   192	        sh = ctxmod.Shared(self.root, "t1")
   193	        try:
   194	            row = mkrow("Z7", 5)
   195	            r1 = runner.run_check(sh, row, core_ok=core.ok, core_reason=core.reason, started="0")

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import sys, json, copy, importlib.util, hashlib, re
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch
sys.dont_write_bytecode = True
ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / \"03-pipelines\"))
from verify import ctx as cx, checklib, decisions, astra, vrubric
def load(id):
    spec=importlib.util.spec_from_file_location(\"audit_\"+id, ROOT / (\"08-audit/checks/\"+id+\".py\"))
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod
class Overlay(cx.Ctx):
    def __init__(self, id, files=None):
        super().__init__(cx.Shared(ROOT, \"review-in-memory\"), id)
        self.files=files or {}
    def json(self, rel, default=None):
        k=str(rel)
        return copy.deepcopy(self.files[k]) if k in self.files else super().json(rel, default)
    def jsonl(self, rel):
        k=str(rel)
        return copy.deepcopy(self.files[k]) if k in self.files else super().jsonl(rel)
    def text(self, rel, default=\"\"):
        k=str(rel)
        return self.files[k] if k in self.files else super().text(rel, default)
def show(label, result):
    print(label, json.dumps({\"passed\":result.get(\"passed\"),\"waiting\":result.get(\"waiting_on_person\",False),
          \"failed\":[p[\"detail\"] for p in result.get(\"parts\",[]) if not p[\"ok\"]]}))

H1=load(\"H1\")
from measure.verify import run_h1
class ST:
    def __init__(self, files): self.files=files
    def current(self, table, rehearsal=False):
        rows=self.files[\"data/_rehearsal/\"+table+\".jsonl\"]
        gone={r[\"supersedes\"] for r in rows if r.get(\"supersedes\")}
        return [r for r in rows if r[\"id\"] not in gone]
baseline={f\"data/_rehearsal/{t}.jsonl\":Overlay(\"H1\").jsonl(f\"data/_rehearsal/{t}.jsonl\") for t in (\"metrics\",\"posts\",\"specs\",\"scripts\")}
def execute(files):
    pv=run_h1(ST(files))
    with patch.object(checklib,\"eng_part\",return_value=(\"real pipeline verify recomputed in memory\",pv[\"ok\"],str(pv[\"failed\"]))), patch.object(checklib,\"tests_part\",return_value=(\"unchanged test-suite control\",True,\"not needed for this data mutation\")):
        return H1.run(Overlay(\"H1\",files)),pv
r,pv=execute(baseline);show(\"H1 baseline\",r);print(\"pipeline baseline\",pv[\"ok\"])
changed=copy.deepcopy(baseline)
row=next(m for m in changed[\"data/_rehearsal/metrics.jsonl\"] if m.get(\"saves\") is not None and not m.get(\"supersedes\") and not m.get(\"data\",{}).get(\"disputed\"))
row[\"saves\"]=0;row[\"numerators\"][\"saves\"]=0
r,pv=execute(changed);show(\"H1 genuine measured zero saves\",r);print(\"pipeline after genuine zero\",pv[\"ok\"],pv[\"failed\"])
I3=load(\"I3\")
with patch.object(checklib,\"pytest_part\",return_value=(\"unmodified gate-tests control\",True,\"\")):
    show(\"I3 current records and byte existence\",I3.run(Overlay(\"I3\")))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 773ms:
H1 baseline {"passed": true, "waiting": false, "failed": []}
pipeline baseline True
H1 genuine measured zero saves {"passed": false, "waiting": false, "failed": ["57 unavailable cells; zeros without a count ['met_00bb3944aff0eab43b8e.saves']"]}
pipeline after genuine zero True []
I3 current records and byte existence {"passed": false, "waiting": true, "failed": []}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import sys, json, copy, importlib.util, hashlib, re
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch
sys.dont_write_bytecode = True
ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / \"03-pipelines\"))
from verify import ctx as cx, checklib, decisions, astra, vrubric
def load(id):
    spec=importlib.util.spec_from_file_location(\"audit_\"+id, ROOT / (\"08-audit/checks/\"+id+\".py\"))
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod
class Overlay(cx.Ctx):
    def __init__(self, id, files=None):
        super().__init__(cx.Shared(ROOT, \"review-in-memory\"), id)
        self.files=files or {}
    def json(self, rel, default=None):
        k=str(rel)
        return copy.deepcopy(self.files[k]) if k in self.files else super().json(rel, default)
    def jsonl(self, rel):
        k=str(rel)
        return copy.deepcopy(self.files[k]) if k in self.files else super().jsonl(rel)
    def text(self, rel, default=\"\"):
        k=str(rel)
        return self.files[k] if k in self.files else super().text(rel, default)
def show(label, result):
    print(label, json.dumps({\"passed\":result.get(\"passed\"),\"waiting\":result.get(\"waiting_on_person\",False),
          \"failed\":[p[\"detail\"] for p in result.get(\"parts\",[]) if not p[\"ok\"]]}))

import sqlite3
H2=load(\"H2\")
source=sqlite3.connect(\"file:\"+str(ROOT/\"data/engine.sqlite\")+\"?mode=ro\",uri=True)
def connection(*args,**kw):
    c=sqlite3.connect(\":memory:\")
    source.backup(c)
    return c
realconnect=sqlite3.connect
def connection(*args,**kw):
    c=realconnect(\":memory:\"); source.backup(c); return c
def execute(overrides):
    with patch.object(checklib,\"tempdir\",return_value=Path(\"/tmp/in-memory-h2\")),patch.object(checklib,\"rmtree\"),patch.object(H2.shutil,\"copy\"),patch.object(H2.sqlite3,\"connect\",side_effect=connection),patch.object(checklib,\"tests_part\",return_value=(\"unchanged learn-suite control\",True,\"\")):
        return H2.run(Overlay(\"H2\",overrides))
key=\"07-outputs/acceptance-01/learning/dashboard.html\"
page=(ROOT/key).read_text()
show(\"H2 baseline in-memory SQLite snapshot\",execute({}))
p=re.sub(r'\\''(data-figure=\"prod_assets\" data-value=\"["'^"]+"[''^>]*>)[''^<]*'"'\\'',r\"\\g<1>999,999\",page)
print(\"changed displayed asset count\",p"'!=page)
show("H2 wrong visible figure, unchanged hidden data-value",execute({key:p}))
mkey="07-outputs/acceptance-01/learning/monday.md"
md=(ROOT/mkey).read_text()
fake=md.replace("Shared by every winner","Shared by every winner").replace("Shared by every loser","Shared by every loser")
fake=re.sub(r"(?m)''^'"\\| pst_["'^'"\\n]+\", \"| pst_fake | no evidence, no real spec |\",fake)
show(\"H2 non-existent winner/loser post ids\",execute({mkey:fake}))
human=Overlay(\"H2\");human.shared.dec={\"H2-monday-read\":{\"state\":\"recorded\"}}
r=checklib.human(human,[(\"machine\",True,\"\")],record_ids=(\"H2-monday-read\",))
show(\"HUMAN helper with recorded decision\",r)
source.close()
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 16ms:
H2 baseline in-memory SQLite snapshot {"passed": false, "waiting": false, "failed": ["50 queries run; mismatches ['prod_assets: page 2 sql 4']", "24 view figures; wrong []; assets on page 2, in data 4"]}
changed displayed asset count True
H2 wrong visible figure, unchanged hidden data-value {"passed": false, "waiting": false, "failed": ["50 queries run; mismatches ['prod_assets: page 2 sql 4']", "24 view figures; wrong []; assets on page 2, in data 4"]}
H2 non-existent winner/loser post ids {"passed": false, "waiting": false, "failed": ["50 queries run; mismatches ['prod_assets: page 2 sql 4']", "24 view figures; wrong []; assets on page 2, in data 4"]}
HUMAN helper with recorded decision {"passed": true, "waiting": false, "failed": []}

codex
H1 rejects a genuine measured zero even though the measure verifier accepts it. I also confirmed that dashboard SQL checks compare hidden `data-value` attributes, and that the HUMAN helper can return pass once records exist. I’m now testing the panel checks with missing and tampered evidence in memory.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import sys, json, copy, importlib.util, hashlib, re
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch
sys.dont_write_bytecode = True
ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / \"03-pipelines\"))
from verify import ctx as cx, checklib, decisions, astra, vrubric
def load(id):
    spec=importlib.util.spec_from_file_location(\"audit_\"+id, ROOT / (\"08-audit/checks/\"+id+\".py\"))
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod
class Overlay(cx.Ctx):
    def __init__(self, id, files=None):
        super().__init__(cx.Shared(ROOT, \"review-in-memory\"), id)
        self.files=files or {}
    def json(self, rel, default=None):
        k=str(rel)
        return copy.deepcopy(self.files[k]) if k in self.files else super().json(rel, default)
    def jsonl(self, rel):
        k=str(rel)
        return copy.deepcopy(self.files[k]) if k in self.files else super().jsonl(rel)
    def text(self, rel, default=\"\"):
        k=str(rel)
        return self.files[k] if k in self.files else super().text(rel, default)
def show(label, result):
    print(label, json.dumps({\"passed\":result.get(\"passed\"),\"waiting\":result.get(\"waiting_on_person\",False),
          \"failed\":[p[\"detail\"] for p in result.get(\"parts\",[]) if not p[\"ok\"]]}))

H2=load(\"H2\"); H1=load(\"H1\"); I1=load(\"I1\"); I2=load(\"I2\")
import sqlite3
realconnect=sqlite3.connect
source=realconnect(\"file:\"+str(ROOT/\"data/engine.sqlite\")+\"?mode=ro\",uri=True)
def connection(*a,**kw):
    c=realconnect(\":memory:\");source.backup(c);return c
def h2(overrides):
    with patch.object(checklib,\"tempdir\",return_value=Path(\"/tmp/in-memory-h2\")),patch.object(checklib,\"rmtree\"),patch.object(H2.shutil,\"copy\"),patch.object(H2.sqlite3,\"connect\",side_effect=connection),patch.object(checklib,\"tests_part\",return_value=(\"unchanged learn-suite control\",True,\"\")):
        return H2.run(Overlay(\"H2\",overrides))
key=\"07-outputs/acceptance-01/learning/dashboard.html\";page=(ROOT/key).read_text()
assetn=len(Overlay(\"H2\").jsonl(\"data/assets.jsonl\"))
page=re.sub(r'\\''(data-figure=\"prod_assets\" data-value=\")["'^"]+("[''^>]*>)[''^<]*'"'\\'',lambda m:m[1]+str(assetn)+m[2]+str(assetn),page)
show(\"H2 synchronized assets control\",h2({key:page}))
bad=re.sub(r'\\''(data-figure=\"prod_assets\" data-value=\"["'^"]+"[''^>]*>)[''^<]*'"'\\'',r\"\\g<1>999,999\",page)
show(\"H2 wrong rendered count accepted by machine\",h2({key:bad}))
mkey=\"07-outputs/acceptance-01/learning/monday.md\";md=(ROOT/mkey).read_text()
fake=re.sub(r\"(?m)"'^'"\\| pst_["'^'"\\n]+\", \"| pst_fake | made up values and no spec |\",md)
print(\"Monday table rows changed\",fake"'!=md)
show("H2 fabricated Monday rows",h2({key:page,mkey:fake}))
with patch.object(checklib,"eng_part",return_value=("routing control",True,"")), patch.object(checklib,"tests_part",return_value=("fixture tests control",True,"")):
    ri=I1.run(Overlay("I1"))
    show("I1 current data",ri)
show("I2 empty requirement manifest",I2.run(Overlay("I2",{"04-agents/judges/required-examples.json":{"required":{}},"08-audit/acceptance-01/blind/summary.json":{"i2_all_types_pass":True}})))
print("Blind lint misses",[(s, bool(I1.BANNED.search(s))) for s in ("Fable 5.2","prompt_version: creator-v1.0.0","made with Higgsfield","Kimi K3","manifest.json")])
source.close()
'"'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 55ms:
H2 synchronized assets control {"passed": false, "waiting": true, "failed": []}
H2 wrong rendered count accepted by machine {"passed": false, "waiting": true, "failed": []}
Monday table rows changed True
H2 fabricated Monday rows {"passed": false, "waiting": true, "failed": []}
I1 current data {"passed": false, "waiting": false, "failed": ["3 anchors, 3 slop; active ['carbon'] in ['google']; grok does not rank, last three runs not all valid, dropped and logged; opus ranks, last three runs not all valid, dropped and logged; sol does not rank, last three runs not all valid, dropped and logged", "3 anchors, 3 slop; active ['carbon', 'opus'] in ['anthropic', 'google']; grok ranks, last three runs not all valid, dropped and logged; sol ranks, last three runs not all valid, dropped and logged", "4 judges; problems ['grok/video', 'opus/video refused with no reason']", "96 files scanned; hits [\"08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/items/C/content.txt 'astra'\", \"08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/items/B/content.txt 'astra'\", \"08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/items/A/content.txt 'astra'\"]", "opened early ['08-audit/acceptance-01/blind/digest/digest-2026-W47/pack', '08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack']"]}
I2 empty requirement manifest {"passed": true, "waiting": false, "failed": []}
Blind lint misses [('Fable 5.2', False), ('prompt_version: creator-v1.0.0', False), ('made with Higgsfield', False), ('Kimi K3', False), ('manifest.json', False)]

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg --files 07-outputs/acceptance-01/aeo 07-outputs/acceptance-01/email | head -55; sed -n '102,112p' 01-plan/SPEC.md; sed -n '1,95p' 03-pipelines/judge/tests/judge_helpers.py; sed -n '900,970p' 03-pipelines/judge/core.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
07-outputs/acceptance-01/aeo/claim-check-sol-round1.json
07-outputs/acceptance-01/aeo/claim-check-sol.json
07-outputs/acceptance-01/aeo/site-fixes/robots.txt
07-outputs/acceptance-01/aeo/site-fixes/sitemap.xml
07-outputs/acceptance-01/aeo/site-fixes/APPLY.txt
07-outputs/acceptance-01/aeo/site-fixes/organization.jsonld
07-outputs/acceptance-01/aeo/site-fixes/rss.xml
07-outputs/acceptance-01/aeo/site-fixes/llms.txt
07-outputs/acceptance-01/email/src/cold-b-3.json
07-outputs/acceptance-01/email/src/warm-tester.json
07-outputs/acceptance-01/email/src/cold.json
07-outputs/acceptance-01/email/src/cold-b-2.json
07-outputs/acceptance-01/email/src/cold-a-2.json
07-outputs/acceptance-01/email/src/cold-a-3.json
07-outputs/acceptance-01/email/src/cold-b-1.json
07-outputs/acceptance-01/email/src/warm.json
07-outputs/acceptance-01/email/src/warm-founding.json
07-outputs/acceptance-01/email/cold-a-3.eml
07-outputs/acceptance-01/email/cold-a-2.eml
07-outputs/acceptance-01/email/claim-check-sol.json
07-outputs/acceptance-01/email/claims.json
07-outputs/acceptance-01/email/lint-bad.json
07-outputs/acceptance-01/email/review.json
07-outputs/acceptance-01/email/send-proof.json
07-outputs/acceptance-01/email/preflight-cold-sender.invalid.json
07-outputs/acceptance-01/email/warm-founding.eml
07-outputs/acceptance-01/email/cold-b-2.eml
07-outputs/acceptance-01/email/cold-b-3.eml
07-outputs/acceptance-01/email/manifest.json
07-outputs/acceptance-01/email/rights.json
07-outputs/acceptance-01/email/cold-b-1.eml
07-outputs/acceptance-01/email/jev-answers-round1.json
07-outputs/acceptance-01/email/preflight-zerosumsolutions.com.json
07-outputs/acceptance-01/email/claim-check.json
07-outputs/acceptance-01/email/jev-answers.json
07-outputs/acceptance-01/email/evidence-check.json
07-outputs/acceptance-01/email/cold.eml
07-outputs/acceptance-01/email/bad/bad-html-pixel.eml
07-outputs/acceptance-01/email/bad/bad-price.eml
07-outputs/acceptance-01/email/bad/bad-unnamed-sender.eml
07-outputs/acceptance-01/email/bad/bad-promise.eml
07-outputs/acceptance-01/email/bad/bad-fake-familiarity.eml
07-outputs/acceptance-01/email/bad/bad-warm-too-long.eml
07-outputs/acceptance-01/email/bad/bad-cold-too-long.eml
07-outputs/acceptance-01/email/bad/bad-two-links.eml
07-outputs/acceptance-01/email/bad/bad-two-asks.eml
07-outputs/acceptance-01/email/bad/bad-warm-relationship-not-stated.eml
07-outputs/acceptance-01/email/bad/bad-brand-voice.eml
07-outputs/acceptance-01/email/bad/bad-cold-no-address.eml
07-outputs/acceptance-01/email/bad/bad-cold-no-source.eml
07-outputs/acceptance-01/email/bad/bad-cold-not-blocked.eml
07-outputs/acceptance-01/email/bad/bad-real-address.eml
07-outputs/acceptance-01/email/bad/bad-cold-first-line-no-url.eml
07-outputs/acceptance-01/email/bad/bad-no-ask.eml
07-outputs/acceptance-01/email/bad/bad-no-optout.eml

### 2.3 The bar (defined as checks, so it can fail)

**Founder video**
- First frame shows a face or the real object. On-screen hook of 7 words or fewer, visible by 0.5 s and until 1.5 s or later. First spoken word by 0.4 s. No "hey guys".
- A visible change at least every 4 s. No dead air over 0.6 s. No cut inside a word. No repeated take.
- Captions are word-timed: median offset 80 ms or less, p95 200 ms or less. Every cue has positive duration and increasing time. Every caption box stays inside the safe zone in every sampled frame. Font 56 px or more at 1080 px wide. Contrast 4.5:1 or more.
- The ending is a real question or tomorrow's stakes. Never "like and follow".
- It is true. Every line traces to an event in the day log (cut rule 9). A seeded lost negation in a test cut is caught.
- Two-viewer test: the everyday viewer follows it, the developer viewer does not cringe.

"""Throwaway engine root, a built pack and ballot makers for the judge tests."""
from __future__ import annotations

import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from judge import core

FAMILIES = {"j1": "fam-a", "j2": "fam-b", "j3": "fam-c", "j4": "fam-d"}
ROLES = ("candidate", "comparison", "slop-1", "slop-2", "slop-3")
# mean scores by role for a passing ballot
GOOD = {"candidate": 5, "comparison": 3, "slop-1": 2, "slop-2": 2, "slop-3": 1}


class PackCase(unittest.TestCase):
    judges = {"j1": "fam-a", "j2": "fam-b", "j3": "fam-c"}

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="judge-test-")
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name).resolve()
        (self.root / "04-agents" / "judges").mkdir(parents=True)
        p = mock.patch.dict(os.environ, {"ZS_ENGINE_ROOT": str(self.root)})
        p.start()
        self.addCleanup(p.stop)
        self.src = self.root / "src"
        self.src.mkdir()
        self.sources = {}
        for r in ROLES:
            f = self.src / f"{r}.txt"
            f.write_text(f"Item text for {r}. A plain note about a dentist and a waiting room, line {r}.\n", "utf-8")
            self.sources[r] = f
        self.pack = self.root / "pack"
        self.build()

    def build(self, judges=None, brief="Judge each item as a short script."):
        items = [core.ItemSpec(r, self.sources[r]) for r in ROLES]
        self.pub = core.build_pack(pack_dir=self.pack, type_="script", modality="text", brief=brief,
                                   items=items, judges=judges or self.judges, pack_id="run-script-test0001", seed="seed-1")
        return self.pub

    def key(self) -> dict:
        blob = __import__("json").loads((self.pack / "sealed" / "key.enc.json").read_text("utf-8"))
        return core._unseal_key(blob, self.pub["pack_id"])

    def ballot(self, judge: str, scores=None, cand_dim=None, rank_roles=None) -> dict:
        labels = self.key()["labels"][judge]            # label -> role
        scores = scores or GOOD
        items = {}
        for lab, role in labels.items():
            text = (self.pack / "judges" / judge / "items" / lab / "content.txt").read_text("utf-8").strip()
            dims = {d: scores[role] for d in core.DIMENSIONS}
            if role == "candidate" and cand_dim:
                dims.update(cand_dim)
            items[lab] = {"scores": dims,
                          "cites": {d: {"at": 1, "note": "quoted the first line here"} for d in core.DIMENSIONS},
                          "saw": "The item is a short note about a dentist and a waiting room.",
                          "last_third": "The last line closes with a plain statement and no action.",
                          "last_third_at": text[-30:]}
        role_label = {r: l for l, r in labels.items()}
        order = rank_roles or ["candidate", "comparison", "slop-1", "slop-2", "slop-3"]
        return {"items": items, "ranking": [role_label[r] for r in order],
                "inputs_consumed": {"modality": "text"}, "model": "fake"}

    def lock_all(self, only=None):
        for j in (only or self.judges):
            core.lock_ballot(self.pack, j, self.ballot(j))
            and sorted(ranking) == sorted(labels)):
        errs.append("ranking must list every label once, best first")
    return errs


def ballot_means(ballot: dict) -> dict[str, float]:
    return {lab: round(sum(it["scores"][d] for d in DIMENSIONS) / len(DIMENSIONS), 4)
            for lab, it in ballot["items"].items()}


def lock_ballot(pack: Path, judge: str, ballot: dict, *, meta: dict | None = None) -> dict:
    """Validate and lock one judge's ballot. A locked ballot cannot change; locking twice is refused
    (an identical re-lock returns the first entry). Nothing locks once the key has been opened."""
    pack = Path(pack)
    pub = load_pack(pack)
    exp = {e["judge"]: e["family"] for e in pub["expected_judges"]}
    if judge not in exp:
        raise JudgeError(f"{judge} is not an expected judge of {pub['pack_id']}")
    rows = ledger_read(pack)
    ok, why = ledger_verify(rows)
    if not ok:
        raise JudgeError(f"ledger is broken: {why}")
    if any(e["event"] == "open" for e in rows):
        raise JudgeError("the key is already open; no more ballots can lock")
    jdir = pack / "judges" / judge
    if pack_sha256(jdir) != pub["judge_pack_sha256"][judge]:
        raise JudgeError(f"the folder of {judge} no longer matches the hash it was packed with")
    labels = list(_labels_for_judge_pack(pack, judge))
    errs = validate_ballot(ballot, labels=labels, extents=extents_for_judge(jdir))
    if errs:
        raise JudgeError(f"ballot of {judge} is not lockable: " + "; ".join(errs[:6]))
    doc = {
        "judge": judge, "family": exp[judge], "pack_id": pub["pack_id"],
        "pack_sha256": pub["judge_pack_sha256"][judge],
        "modality": pub["modality"], "items": ballot["items"], "ranking": ballot["ranking"],
        "inputs_consumed": ballot.get("inputs_consumed") or {},
        "model": ballot.get("model"), "run_id": ballot.get("run_id"),
        **({"meta": meta} if meta else {}),
    }
    dest = pack / "ballots" / f"{judge}.json"
    digest = sha256_json(doc)
    prior = [e for e in rows if e["event"] == "lock" and e["data"]["judge"] == judge]
    if prior:
        if prior[0]["data"]["ballot_sha256"] == digest:
            return prior[0]
        raise JudgeError(f"{judge} already locked a ballot; ballots are never replaced")
    atomic_write_json(dest, doc)
    return ledger_append(pack, "lock", {"judge": judge, "ballot_sha256": digest,
                                        "mac": _lock_mac(pub["pack_id"], judge, digest)})


def _escrow_secret(pack_id: str) -> bytes | None:
    sp = escrow_dir() / f"{pack_id}.secret"
    return sp.read_bytes() if sp.is_file() else None


def _event_mac(pack_id: str, *parts: str) -> str | None:
    """A MAC under the escrow secret: a ledger row cannot be forged or edited by someone who can only write
    the pack folder, even if they recompute the public hash chain."""
    secret = _escrow_secret(pack_id)
    if secret is None:
        return None
    return hmac.new(secret, "|".join(parts).encode(), hashlib.sha256).hexdigest()


def _lock_mac(pack_id: str, judge: str, ballot_sha256: str) -> str | None:
    return _event_mac(pack_id, "lock", pack_id, judge, ballot_sha256)


def narrow_pack(pack: Path, dropped: list[str]) -> dict:
    """Narrow a calibration pack to the judges that returned a ballot. The row carries a MAC, so the

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import sys, json, copy, importlib.util, hashlib, re
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch
sys.dont_write_bytecode = True
ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / \"03-pipelines\"))
from verify import ctx as cx, checklib, decisions, astra, vrubric
def load(id):
    spec=importlib.util.spec_from_file_location(\"audit_\"+id, ROOT / (\"08-audit/checks/\"+id+\".py\"))
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod
class Overlay(cx.Ctx):
    def __init__(self, id, files=None):
        super().__init__(cx.Shared(ROOT, \"review-in-memory\"), id)
        self.files=files or {}
    def json(self, rel, default=None):
        k=str(rel)
        return copy.deepcopy(self.files[k]) if k in self.files else super().json(rel, default)
    def jsonl(self, rel):
        k=str(rel)
        return copy.deepcopy(self.files[k]) if k in self.files else super().jsonl(rel)
    def text(self, rel, default=\"\"):
        k=str(rel)
        return self.files[k] if k in self.files else super().text(rel, default)
def show(label, result):
    print(label, json.dumps({\"passed\":result.get(\"passed\"),\"waiting\":result.get(\"waiting_on_person\",False),
          \"failed\":[p[\"detail\"] for p in result.get(\"parts\",[]) if not p[\"ok\"]]}))

from pathlib import PurePosixPath
class MP:
    def __init__(self, fs, p=\"\"):
        self.fs=fs; self.p=PurePosixPath(str(p))
    def __str__(self): return str(self.p)
    def __truediv__(self, v): return MP(self.fs,self.p/str(v))
    @property
    def parent(self): return MP(self.fs,self.p.parent)
    @property
    def name(self): return self.p.name
    @property
    def suffix(self): return self.p.suffix
    @property
    def stem(self): return self.p.stem
    def is_file(self): return str(self.p) in self.fs
    def exists(self): return self.is_file() or self.is_dir()
    def is_dir(self): return any(PurePosixPath(p).is_relative_to(self.p) and PurePosixPath(p)"'!=self.p for p in self.fs)
    def read_text(self,**kw): return self.fs[str(self.p)]
    def write_text(self,text,**kw): self.fs[str(self.p)]=text
    def mkdir(self,**kw): pass
    def relative_to(self,root): return self.p.relative_to(PurePosixPath(str(root)))
    def glob(self,pattern):
        paths=set()
        for f in self.fs:
            p=PurePosixPath(f)
            paths.add(p);paths.update(p.parents)
        out=[]
        for p in paths:
            if not p.is_relative_to(self.p) or p==self.p: continue
            r=p.relative_to(self.p)
            if len(r.parts)==len(PurePosixPath(pattern).parts) and r.match(pattern):
                out.append(MP(self.fs,p))
        return sorted(out,key=str)
    def rglob(self,pattern):
        return [MP(self.fs,p) for p in sorted(self.fs) if PurePosixPath(p).is_relative_to(self.p)]
class MemCtx(cx.Ctx):
    def __init__(self,id,fs):
        self.fs=fs
        super().__init__(cx.Shared(ROOT,"memory"),id)
        self.root=MP(fs,"/memory");self.O=self.root/"07-outputs/acceptance-01";self.A=self.root/"08-audit/acceptance-01"
    def path(self,rel): return self.root/rel
    def rel(self,p): return str(p.relative_to(self.root))
    def text(self,rel,default=""): return self.fs.get(str(self.path(rel)),default)
    def json(self,rel,default=None):
        v=self.text(rel)
        return json.loads(v) if v else default
    def jsonl(self,rel): return [json.loads(l) for l in self.text(rel).splitlines() if l.strip()]
def put(fs,rel,obj):
    fs["/memory/"+rel]=json.dumps(obj) if not isinstance(obj,str) else obj

I1=load("I1");I2=load("I2")
fs={}
reg={j:{"family":f,"model":"same-"+j,"backend":"local-"+j} for j,f in (("a","one"),("b","two"),("c","three"))}
put(fs,"04-agents/judges/judges.json",{"judges":reg})
for kind in I1.TYPES:
    put(fs,f"04-agents/judges/{kind}/anchors.json",{"anchors":[{}, {}, {}]})
    put(fs,f"04-agents/judges/{kind}/slop/slop.json",{"controls":[{}, {}, {}]})
    put(fs,f"04-agents/judges/{kind}/calibration.json",{"active":list(reg),"judges":{j:{"anchor_means":dict.fromkeys(["anchor-1","anchor-2","anchor-3"],5),"slop_means":dict.fromkeys(["slop-1","slop-2","slop-3"],1),"valid":True} for j in reg}})
    history=[{"judge":j,"fingerprint":reg[j],"valid":True} for j in reg for _ in range(3)]
    put(fs,f"04-agents/judges/{kind}/calibration-history.jsonl","'"\\n\".join(map(json.dumps,history)))
put(fs,\"04-agents/judges/modality.json\",{\"judges\":{j:{m:{\"attempted\":True,\"accepted\":True,\"expected\":\"invented\",\"reply_excerpt\":\"invented\"} for m in (\"text\",\"frames\",\"video\")} for j in reg}})
pack=\"08-audit/acceptance-01/blind/script/example/pack\"
for i in range(20): put(fs,f\"{pack}/judges/a/{i}.txt\",\"ordinary clean content\")
ledger=[{\"event\":\"init\",\"data\":{\"expected\":[{\"judge\":j} for j in reg]}},{\"event\":\"open\",\"data\":{}}]+[{\"event\":\"lock\",\"data\":{\"judge\":j}} for j in reg]
put(fs,pack+\"/ledger.jsonl\",\"\\n\".join(map(json.dumps,ledger)))
put(fs,pack+\"/sealed/key.opened.json\",{})
with patch.object(checklib,\"eng_part\",return_value=(\"routing unchanged\",True,\"\")),patch.object(checklib,\"tests_part\",return_value=(\"unmodified tamper-fixture suite\",True,\"\")):
    show(\"I1 fabricated calibration with absent source assets, probes and ballots, plus premature open\",I1.run(MemCtx(\"I1\",fs)))
    put(fs,pack+\"/judges/a/0.txt\",\"Fable 5.2, prompt_version: creator-v1.0.0\")
    show(\"I1 vendor and prompt leak\",I1.run(MemCtx(\"I1\",fs)))
fs={}
req=json.loads((ROOT/\"04-agents/judges/required-examples.json\").read_text())
put(fs,\"04-agents/judges/required-examples.json\",req)
put(fs,\"08-audit/acceptance-01/blind/summary.json\",{\"i2_all_types_pass\":True})
for kind,ids in req[\"required\"].items():
    for ex in ids:
        v={\"checked_at\":\"2026-11-19\",\"candidate_sha256\":\"NOT_A_HASH\",\"judges\":{j:{\"family\":f,\"candidate_mean\":5,\"candidate_dimensions\":dict.fromkeys([\"opening_clarity\",\"truthful_proof\",\"visual_continuity\",\"phone_readability\",\"pacing_structure\",\"voice\"],5),\"scores_by_role\":{\"candidate\":5,\"comparison\":4,\"slop-1\":1,\"slop-2\":1,\"slop-3\":1}} for j,f in ((\"a\",\"one\"),(\"b\",\"two\"),(\"c\",\"three\"))}}
        base=f\"08-audit/acceptance-01/blind/{kind}/{ex}\"
        put(fs,base+\"/verdict.json\",v)
        put(fs,base+\"/pack/ballots/a.json\",{})
show(\"I2 empty ballot items, two missing ballots, no candidate, arbitrary candidate hash\",I2.run(MemCtx(\"I2\",fs)))
# Non-empty ballot items still pass without cites or a timestamp.
for key in list(fs):
    if key.endswith(\"/ballots/a.json\"):
        fs[key]=json.dumps({\"items\":{\"A\":{\"scores\":{\"opening_clarity\":1},\"last_third\":\"anything\"}}})
show(\"I2 failing raw scores and absent cites\",I2.run(MemCtx(\"I2\",fs)))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
Traceback (most recent call last):
  File "<string>", line 96, in <module>
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/08-audit/checks/I1.py", line 64, in run
    led = [json.loads(l) for l in pack.joinpath("ledger.jsonl").read_text().splitlines() if l.strip()] if pack.joinpath("ledger.jsonl").exists() else []
                                                                                                          ^^^^^^^^^^^^^
AttributeError: 'MP' object has no attribute 'joinpath'

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import sys, json, copy, importlib.util, hashlib, re
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch
sys.dont_write_bytecode = True
ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / \"03-pipelines\"))
from verify import ctx as cx, checklib, decisions, astra, vrubric
def load(id):
    spec=importlib.util.spec_from_file_location(\"audit_\"+id, ROOT / (\"08-audit/checks/\"+id+\".py\"))
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod
class Overlay(cx.Ctx):
    def __init__(self, id, files=None):
        super().__init__(cx.Shared(ROOT, \"review-in-memory\"), id)
        self.files=files or {}
    def json(self, rel, default=None):
        k=str(rel)
        return copy.deepcopy(self.files[k]) if k in self.files else super().json(rel, default)
    def jsonl(self, rel):
        k=str(rel)
        return copy.deepcopy(self.files[k]) if k in self.files else super().jsonl(rel)
    def text(self, rel, default=\"\"):
        k=str(rel)
        return self.files[k] if k in self.files else super().text(rel, default)
def show(label, result):
    print(label, json.dumps({\"passed\":result.get(\"passed\"),\"waiting\":result.get(\"waiting_on_person\",False),
          \"failed\":[p[\"detail\"] for p in result.get(\"parts\",[]) if not p[\"ok\"]]}))

from pathlib import PurePosixPath
class MP:
    def __init__(self, fs, p=\"\"):
        self.fs=fs; self.p=PurePosixPath(str(p))
    def __str__(self): return str(self.p)
    def __truediv__(self, v): return MP(self.fs,self.p/str(v))
    @property
    def parent(self): return MP(self.fs,self.p.parent)
    @property
    def name(self): return self.p.name
    @property
    def suffix(self): return self.p.suffix
    @property
    def stem(self): return self.p.stem
    def joinpath(self,*parts): return MP(self.fs,self.p.joinpath(*parts))
    def is_file(self): return str(self.p) in self.fs
    def exists(self): return self.is_file() or self.is_dir()
    def is_dir(self): return any(PurePosixPath(p).is_relative_to(self.p) and PurePosixPath(p)"'!=self.p for p in self.fs)
    def read_text(self,**kw): return self.fs[str(self.p)]
    def write_text(self,text,**kw): self.fs[str(self.p)]=text
    def mkdir(self,**kw): pass
    def relative_to(self,root): return self.p.relative_to(PurePosixPath(str(root)))
    def glob(self,pattern):
        paths=set()
        for f in self.fs:
            p=PurePosixPath(f)
            paths.add(p);paths.update(p.parents)
        out=[]
        for p in paths:
            if not p.is_relative_to(self.p) or p==self.p: continue
            r=p.relative_to(self.p)
            if len(r.parts)==len(PurePosixPath(pattern).parts) and r.match(pattern):
                out.append(MP(self.fs,p))
        return sorted(out,key=str)
    def rglob(self,pattern):
        return [MP(self.fs,p) for p in sorted(self.fs) if PurePosixPath(p).is_relative_to(self.p)]
class MemCtx(cx.Ctx):
    def __init__(self,id,fs):
        self.fs=fs
        super().__init__(cx.Shared(ROOT,"memory"),id)
        self.root=MP(fs,"/memory");self.O=self.root/"07-outputs/acceptance-01";self.A=self.root/"08-audit/acceptance-01"
    def path(self,rel): return self.root/rel
    def rel(self,p): return str(p.relative_to(self.root))
    def text(self,rel,default=""): return self.fs.get(str(self.path(rel)),default)
    def json(self,rel,default=None):
        v=self.text(rel)
        return json.loads(v) if v else default
    def jsonl(self,rel): return [json.loads(l) for l in self.text(rel).splitlines() if l.strip()]
def put(fs,rel,obj):
    fs["/memory/"+rel]=json.dumps(obj) if not isinstance(obj,str) else obj

I1=load("I1");I2=load("I2")
fs={}
reg={j:{"family":f,"model":"same-"+j,"backend":"local-"+j} for j,f in (("a","one"),("b","two"),("c","three"))}
put(fs,"04-agents/judges/judges.json",{"judges":reg})
for kind in I1.TYPES:
    put(fs,f"04-agents/judges/{kind}/anchors.json",{"anchors":[{}, {}, {}]})
    put(fs,f"04-agents/judges/{kind}/slop/slop.json",{"controls":[{}, {}, {}]})
    put(fs,f"04-agents/judges/{kind}/calibration.json",{"active":list(reg),"judges":{j:{"anchor_means":dict.fromkeys(["anchor-1","anchor-2","anchor-3"],5),"slop_means":dict.fromkeys(["slop-1","slop-2","slop-3"],1),"valid":True} for j in reg}})
    history=[{"judge":j,"fingerprint":reg[j],"valid":True} for j in reg for _ in range(3)]
    put(fs,f"04-agents/judges/{kind}/calibration-history.jsonl","'"\\n\".join(map(json.dumps,history)))
put(fs,\"04-agents/judges/modality.json\",{\"judges\":{j:{m:{\"attempted\":True,\"accepted\":True,\"expected\":\"invented\",\"reply_excerpt\":\"invented\"} for m in (\"text\",\"frames\",\"video\")} for j in reg}})
pack=\"08-audit/acceptance-01/blind/script/example/pack\"
for i in range(20): put(fs,f\"{pack}/judges/a/{i}.txt\",\"ordinary clean content\")
ledger=[{\"event\":\"init\",\"data\":{\"expected\":[{\"judge\":j} for j in reg]}},{\"event\":\"open\",\"data\":{}}]+[{\"event\":\"lock\",\"data\":{\"judge\":j}} for j in reg]
put(fs,pack+\"/ledger.jsonl\",\"\\n\".join(map(json.dumps,ledger)))
put(fs,pack+\"/sealed/key.opened.json\",{})
with patch.object(checklib,\"eng_part\",return_value=(\"routing unchanged\",True,\"\")),patch.object(checklib,\"tests_part\",return_value=(\"unmodified tamper-fixture suite\",True,\"\")):
    show(\"I1 fabricated calibration; absent source assets, probes, ballots; premature open\",I1.run(MemCtx(\"I1\",fs)))
    put(fs,pack+\"/judges/a/0.txt\",\"Fable 5.2, prompt_version: creator-v1.0.0\")
    show(\"I1 vendor and prompt leak\",I1.run(MemCtx(\"I1\",fs)))
fs={}
req=json.loads((ROOT/\"04-agents/judges/required-examples.json\").read_text())
put(fs,\"04-agents/judges/required-examples.json\",req)
put(fs,\"08-audit/acceptance-01/blind/summary.json\",{\"i2_all_types_pass\":True})
for kind,ids in req[\"required\"].items():
    for ex in ids:
        v={\"checked_at\":\"2026-11-19\",\"candidate_sha256\":\"NOT_A_HASH\",\"judges\":{j:{\"family\":f,\"candidate_mean\":5,\"candidate_dimensions\":dict.fromkeys([\"opening_clarity\",\"truthful_proof\",\"visual_continuity\",\"phone_readability\",\"pacing_structure\",\"voice\"],5),\"scores_by_role\":{\"candidate\":5,\"comparison\":4,\"slop-1\":1,\"slop-2\":1,\"slop-3\":1}} for j,f in ((\"a\",\"one\"),(\"b\",\"two\"),(\"c\",\"three\"))}}
        base=f\"08-audit/acceptance-01/blind/{kind}/{ex}\"
        put(fs,base+\"/verdict.json\",v)
        put(fs,base+\"/pack/ballots/a.json\",{})
show(\"I2 empty ballot items, missing ballots, no candidate, arbitrary hash\",I2.run(MemCtx(\"I2\",fs)))
for key in list(fs):
    if key.endswith(\"/ballots/a.json\"):
        fs[key]=json.dumps({\"items\":{\"A\":{\"scores\":{\"opening_clarity\":1},\"last_third\":\"anything\"}}})
show(\"I2 failing raw scores and absent cites\",I2.run(MemCtx(\"I2\",fs)))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 19ms:
I1 fabricated calibration; absent source assets, probes, ballots; premature open {"passed": true, "waiting": false, "failed": []}
I1 vendor and prompt leak {"passed": true, "waiting": false, "failed": []}
I2 empty ballot items, missing ballots, no candidate, arbitrary hash {"passed": true, "waiting": false, "failed": []}
I2 failing raw scores and absent cites {"passed": true, "waiting": false, "failed": []}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import sys, json, copy, importlib.util, hashlib, re
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch
sys.dont_write_bytecode = True
ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / \"03-pipelines\"))
from verify import ctx as cx, checklib, decisions, astra, vrubric
def load(id):
    spec=importlib.util.spec_from_file_location(\"audit_\"+id, ROOT / (\"08-audit/checks/\"+id+\".py\"))
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod
class Overlay(cx.Ctx):
    def __init__(self, id, files=None):
        super().__init__(cx.Shared(ROOT, \"review-in-memory\"), id)
        self.files=files or {}
    def json(self, rel, default=None):
        k=str(rel)
        return copy.deepcopy(self.files[k]) if k in self.files else super().json(rel, default)
    def jsonl(self, rel):
        k=str(rel)
        return copy.deepcopy(self.files[k]) if k in self.files else super().jsonl(rel)
    def text(self, rel, default=\"\"):
        k=str(rel)
        return self.files[k] if k in self.files else super().text(rel, default)
def show(label, result):
    print(label, json.dumps({\"passed\":result.get(\"passed\"),\"waiting\":result.get(\"waiting_on_person\",False),
          \"failed\":[p[\"detail\"] for p in result.get(\"parts\",[]) if not p[\"ok\"]]}))

from verify import index as idx
from _lib.hashing import sha256_file
I4=load(\"I4\")
rows=vrubric.load(ROOT)
print(\"rubric row count\",len(rows))
txpath=\"03-pipelines/verify/astra.py\"
data={\"schema\":\"astra-v1\",\"model\":\"gpt-6-astra\",\"o_digest\":idx.digest_of_outputs(ROOT),\"rubric_sha256\":sha256_file(ROOT/\"01-plan/RUBRIC.md\"),
      \"transcripts\":{n:{\"model_ok\":True,\"read_only\":True,\"touched_verifier_output\":[],\"exit\":0,\"path\":txpath,\"sha256\":sha256_file(ROOT/txpath)} for n in astra.SECTIONS},
      \"rows\":{r.id:{\"status\":\"fail\",\"reason\":\"no independent scoring actually occurred\"} for r in rows if r.id"'!="I4"},
      "missing":[],"problems":[],"earned_excluding_I4":0}
ctx=Overlay("I4");ctx.shared.rows=rows
ctx.shared.results={r.id:{"passed":False,"points":0,"blocker":"fixture evidence missing"} for r in rows if r.id!="I4"}
def execute(d):
    with patch.object(astra,"read",return_value=d),patch.object(Path,"mkdir"),patch.object(Path,"write_text",return_value=0):
        return I4.run(ctx)
show("I4 accepts eight aliases of a Python source file as Astra transcripts",execute(data))
missing=copy.deepcopy(data);missing["rows"]={}
show("I4 accepts empty independent score rows with claimed missing=[]",execute(missing))
correct=copy.deepcopy(data);correct["model"]="gpt-6.2-astra"
show("I4 rejects the model RUBRIC I4 requests",execute(correct))
# Inspect the synthetic comparison directly: its code and Astra totals are equal.
fake_rows=[NS(id="Z1",weight=5,kind="row"),NS(id="Z2",weight=5,kind="row")]
p=astra.compare({"Z1":{"passed":True,"points":5},"Z2":{"passed":False,"points":0,"blocker":"x"}},
                {"rows":{"Z1":{"status":"fail","reason":"r"},"Z2":{"status":"pass","reason":"r"}}},fake_rows)
print("I4 planted-gap actual totals",p["code"],p["astra"])
# Re-hashing the bound files never includes actual email contents.
rec=next(r for r in decisions.RECORDS if r["id"]=="I3-email")
original=decisions.digest_for(ROOT,rec)
real_sha=decisions.sha256_file
def hash_with_changed_draft(p):
    return "0"*64 if str(p).endswith("/email/warm.eml") else real_sha(p)
with patch.object(decisions,"sha256_file",side_effect=hash_with_changed_draft):
    print("I3 email approval digest survives changed warm.eml",original==decisions.digest_for(ROOT,rec),rec["files"])
'"'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 1056ms:
rubric row count 46
I4 accepts eight aliases of a Python source file as Astra transcripts {"passed": true, "waiting": false, "failed": []}
I4 accepts empty independent score rows with claimed missing=[] {"passed": true, "waiting": false, "failed": []}
I4 rejects the model RUBRIC I4 requests {"passed": false, "waiting": false, "failed": ["model gpt-6.2-astra"]}
I4 planted-gap actual totals 5 5
I3 email approval digest survives changed warm.eml True ['07-outputs/acceptance-01/email/HUMAN-needed.json']

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import sys, json, copy, importlib.util, hashlib, re
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch
sys.dont_write_bytecode = True
ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / \"03-pipelines\"))
from verify import ctx as cx, checklib, decisions, astra, vrubric
def load(id):
    spec=importlib.util.spec_from_file_location(\"audit_\"+id, ROOT / (\"08-audit/checks/\"+id+\".py\"))
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod
class Overlay(cx.Ctx):
    def __init__(self, id, files=None):
        super().__init__(cx.Shared(ROOT, \"review-in-memory\"), id)
        self.files=files or {}
    def json(self, rel, default=None):
        k=str(rel)
        return copy.deepcopy(self.files[k]) if k in self.files else super().json(rel, default)
    def jsonl(self, rel):
        k=str(rel)
        return copy.deepcopy(self.files[k]) if k in self.files else super().jsonl(rel)
    def text(self, rel, default=\"\"):
        k=str(rel)
        return self.files[k] if k in self.files else super().text(rel, default)
def show(label, result):
    print(label, json.dumps({\"passed\":result.get(\"passed\"),\"waiting\":result.get(\"waiting_on_person\",False),
          \"failed\":[p[\"detail\"] for p in result.get(\"parts\",[]) if not p[\"ok\"]]}))

from measure.verify import run_h1
H1=load(\"H1\")
base={f\"data/_rehearsal/{t}.jsonl\":Overlay(\"H1\").jsonl(f\"data/_rehearsal/{t}.jsonl\") for t in (\"metrics\",\"posts\",\"specs\",\"scripts\")}
class ST:
    def __init__(self,files): self.files=files
    def current(self,t,rehearsal=False):
        rows=self.files[f\"data/_rehearsal/{t}.jsonl\"]; gone={r.get(\"supersedes\") for r in rows if r.get(\"supersedes\")}
        return [r for r in rows if r[\"id\"] not in gone]
def execute(files):
    pv=run_h1(ST(files))
    with patch.object(checklib,\"eng_part\",return_value=(\"actual pipeline proof\",pv[\"ok\"],str(pv[\"failed\"]))),patch.object(checklib,\"tests_part\",return_value=(\"unchanged tests\",True,\"\")):
        return H1.run(Overlay(\"H1\",files)),pv
mets=ST(base).current(\"metrics\",True)
realby={}
for m in mets:
    if m.get(\"window\") and m[\"source\"]"'!="missed_window":
        realby.setdefault(m["post_id"],set()).add(m["window"])
full=[p for p,w in realby.items() if w >= {"24h","48h","7d"}]
conf={m["post_id"] for m in mets if m.get("data",{}).get("disputed")}
late={m["post_id"] for m in mets if m["source"]!="missed_window" and m.get("window") is None}
chosen=set(conf)
for p in full:
    if len(chosen)==10:break
    chosen.add(p)
chosen |= late
small=copy.deepcopy(base)
for t in ("metrics","specs"):
    k=f"data/_rehearsal/{t}.jsonl";small[k]=[r for r in small[k] if r.get("post_id") in chosen]
small["data/_rehearsal/posts.jsonl"]=[p for p in small["data/_rehearsal/posts.jsonl"] if p["id"] in chosen]
r,pv=execute(small);show("H1 ten full posts plus required late control",r)
print("independent pipeline correct reduced input",pv["ok"],pv["failed"],"posts",len(chosen))
'"'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
H1 ten full posts plus required late control {"passed": true, "waiting": false, "failed": []}
independent pipeline correct reduced input True [] posts 11

codex
The in-memory tests confirmed false passes for empty I2 requirements, missing panel ballots, absent citations, and fabricated calibration records. I4 also accepts an empty independent score and eight references to a Python source file as “transcripts.” I’m finishing the dashboard safety checks and final hashes.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import sys, json, copy, importlib.util, hashlib, re
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch
sys.dont_write_bytecode = True
ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / \"03-pipelines\"))
from verify import ctx as cx, checklib, decisions, astra, vrubric
def load(id):
    spec=importlib.util.spec_from_file_location(\"audit_\"+id, ROOT / (\"08-audit/checks/\"+id+\".py\"))
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod
class Overlay(cx.Ctx):
    def __init__(self, id, files=None):
        super().__init__(cx.Shared(ROOT, \"review-in-memory\"), id)
        self.files=files or {}
    def json(self, rel, default=None):
        k=str(rel)
        return copy.deepcopy(self.files[k]) if k in self.files else super().json(rel, default)
    def jsonl(self, rel):
        k=str(rel)
        return copy.deepcopy(self.files[k]) if k in self.files else super().jsonl(rel)
    def text(self, rel, default=\"\"):
        k=str(rel)
        return self.files[k] if k in self.files else super().text(rel, default)
def show(label, result):
    print(label, json.dumps({\"passed\":result.get(\"passed\"),\"waiting\":result.get(\"waiting_on_person\",False),
          \"failed\":[p[\"detail\"] for p in result.get(\"parts\",[]) if not p[\"ok\"]]}))

from measure.verify import run_h1
H1=load(\"H1\")
base={f\"data/_rehearsal/{t}.jsonl\":Overlay(\"H1\").jsonl(f\"data/_rehearsal/{t}.jsonl\") for t in (\"metrics\",\"posts\",\"specs\",\"scripts\")}
class ST:
    def __init__(self,files): self.files=files
    def current(self,t,rehearsal=False):
        rows=self.files[f\"data/_rehearsal/{t}.jsonl\"]; gone={r.get(\"supersedes\") for r in rows if r.get(\"supersedes\")}
        return [r for r in rows if r[\"id\"] not in gone]
mets=ST(base).current(\"metrics\",True);posts={p[\"id\"]:p for p in base[\"data/_rehearsal/posts.jsonl\"]}
realby={}
for m in mets:
    if m.get(\"window\") and m[\"source\"]"'!="missed_window":
        realby.setdefault(m["post_id"],set()).add(m["window"])
full=[p for p,w in realby.items() if w >= {"24h","48h","7d"}]
chosen={m["post_id"] for m in mets if m.get("data",{}).get("disputed")}
for p in sorted(full,key=lambda p:(posts[p]["platform"]=="instagram",p)):
    if len(chosen)==10:break
    chosen.add(p)
chosen|={m["post_id"] for m in mets if m["source"]!="missed_window" and m.get("window") is None}
small=copy.deepcopy(base)
for t in ("metrics","specs"):
    k=f"data/_rehearsal/{t}.jsonl";small[k]=[r for r in small[k] if r.get("post_id") in chosen]
small["data/_rehearsal/posts.jsonl"]=[p for p in small["data/_rehearsal/posts.jsonl"] if p["id"] in chosen]
pv=run_h1(ST(small))
with patch.object(checklib,"eng_part",return_value=("actual pipeline proof",pv["ok"],str(pv["failed"]))),patch.object(checklib,"tests_part",return_value=("unchanged tests",True,"")):
    show("H1 valid ten full mostly TikTok posts plus late control",H1.run(Overlay("H1",small)))
print("pipeline result",pv["ok"],pv["failed"],"posts",len(chosen))
'"'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
H1 valid ten full mostly TikTok posts plus late control {"passed": false, "waiting": false, "failed": ["177 values; problems []", "8 hold values; bad []"]}
pipeline result True [] posts 11

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import sys, json, copy, importlib.util, hashlib, re
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch
sys.dont_write_bytecode = True
ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / \"03-pipelines\"))
from verify import ctx as cx, checklib, decisions, astra, vrubric
def load(id):
    spec=importlib.util.spec_from_file_location(\"audit_\"+id, ROOT / (\"08-audit/checks/\"+id+\".py\"))
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod
class Overlay(cx.Ctx):
    def __init__(self, id, files=None):
        super().__init__(cx.Shared(ROOT, \"review-in-memory\"), id)
        self.files=files or {}
    def json(self, rel, default=None):
        k=str(rel)
        return copy.deepcopy(self.files[k]) if k in self.files else super().json(rel, default)
    def jsonl(self, rel):
        k=str(rel)
        return copy.deepcopy(self.files[k]) if k in self.files else super().jsonl(rel)
    def text(self, rel, default=\"\"):
        k=str(rel)
        return self.files[k] if k in self.files else super().text(rel, default)
def show(label, result):
    print(label, json.dumps({\"passed\":result.get(\"passed\"),\"waiting\":result.get(\"waiting_on_person\",False),
          \"failed\":[p[\"detail\"] for p in result.get(\"parts\",[]) if not p[\"ok\"]]}))

import sqlite3
H2=load(\"H2\")
realconnect=sqlite3.connect
source=realconnect(\"file:\"+str(ROOT/\"data/engine.sqlite\")+\"?mode=ro\",uri=True)
attempts=[]
def connection(*a,**kw):
    c=realconnect(\":memory:\");source.backup(c)
    def authorizer(action,p1,p2,db,trigger):
        if action==sqlite3.SQLITE_ATTACH:
            attempts.append(p1); return sqlite3.SQLITE_DENY
        return sqlite3.SQLITE_OK
    c.set_authorizer(authorizer);return c
key=\"07-outputs/acceptance-01/learning/dashboard.html\"
page=(ROOT/key).read_text()
n=len(Overlay(\"H2\").jsonl(\"data/assets.jsonl\"))
page=re.sub(r'\\''(data-figure=\"prod_assets\" data-value=\")["'^"]+("[''^>]*>)[''^<]*'"'\\'',lambda m:m[1]+str(n)+m[2]+str(n),page)
def execute(files):
    ctx=Overlay(\"H2\",dict(files,**{\"07-outputs/acceptance-01/learning/human-H2.md\":\"reviewer: Devin\\n\"}))
    ctx.shared.dec={\"H2-monday-read\":{\"state\":\"recorded\"}}
    with patch.object(checklib,\"tempdir\",return_value=Path(\"/tmp/in-memory-h2\")),patch.object(checklib,\"rmtree\"),patch.object(H2.shutil,\"copy\"),patch.object(H2.sqlite3,\"connect\",side_effect=connection),patch.object(checklib,\"tests_part\",return_value=(\"unchanged learn tests\",True,\"\")):
        return H2.run(ctx)
show(\"H2 passes with HUMAN state recorded\",execute({key:page}))
bad=re.sub(r'\\''(data-figure=\"prod_assets\" data-value=\"["'^"]+"[''^>]*>)[''^<]*'"'\\'',r\"\\g<1>999,999\",page)
show(\"H2 incorrect visible count with accepted human carrier\",execute({key:bad}))
mkey=\"07-outputs/acceptance-01/learning/monday.md\";md=(ROOT/mkey).read_text()
fake=re.sub(r\"(?m)"'^'"\\| pst_["'^'"\\n]+\",\"| pst_nonexistent | invented |\",md)
show(\"H2 nonexistent Monday winners and losers\",execute({key:page,mkey:fake}))
# A valid superseding correction keeps active asset count equal to n, raw history grows to n+1.
assets=Overlay(\"H2\").jsonl(\"data/assets.jsonl\")
correction=copy.deepcopy(assets[0]);correction.update(id=\"asset-corrected\",supersedes=assets[0][\"id\"])
show(\"H2 valid superseding asset row, correct live SQL count\",execute({key:page,\"data/assets.jsonl\":assets+[correction]}))
attack=re.sub(r\"<pre>.*?</pre>\",\"<pre>VACUUM INTO '\\''/Users/zero-suminc./outside-h2.db'\\''</pre>\",page,count=1,flags=re.S)
r=execute({key:attack})
print(\"dashboard SQL requested file write outside temporary folder; authorizer prevented it:\",attempts)
source.close()
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 40ms:
H2 passes with HUMAN state recorded {"passed": true, "waiting": false, "failed": []}
H2 incorrect visible count with accepted human carrier {"passed": true, "waiting": false, "failed": []}
H2 nonexistent Monday winners and losers {"passed": true, "waiting": false, "failed": []}
H2 valid superseding asset row, correct live SQL count {"passed": false, "waiting": false, "failed": ["24 view figures; wrong []; assets on page 4, in data 5"]}
dashboard SQL requested file write outside temporary folder; authorizer prevented it: ['/Users/zero-suminc./outside-h2.db']

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import sys, json, copy, importlib.util, hashlib, re
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch
sys.dont_write_bytecode = True
ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / \"03-pipelines\"))
from verify import ctx as cx, checklib, decisions, astra, vrubric
def load(id):
    spec=importlib.util.spec_from_file_location(\"audit_\"+id, ROOT / (\"08-audit/checks/\"+id+\".py\"))
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod
class Overlay(cx.Ctx):
    def __init__(self, id, files=None):
        super().__init__(cx.Shared(ROOT, \"review-in-memory\"), id)
        self.files=files or {}
    def json(self, rel, default=None):
        k=str(rel)
        return copy.deepcopy(self.files[k]) if k in self.files else super().json(rel, default)
    def jsonl(self, rel):
        k=str(rel)
        return copy.deepcopy(self.files[k]) if k in self.files else super().jsonl(rel)
    def text(self, rel, default=\"\"):
        k=str(rel)
        return self.files[k] if k in self.files else super().text(rel, default)
def show(label, result):
    print(label, json.dumps({\"passed\":result.get(\"passed\"),\"waiting\":result.get(\"waiting_on_person\",False),
          \"failed\":[p[\"detail\"] for p in result.get(\"parts\",[]) if not p[\"ok\"]]}))

I3=load(\"I3\")
ctx=Overlay(\"I3\")
ctx.shared.dec={r[\"id\"]:{\"state\":\"recorded\"} for r in decisions.RECORDS if r[\"id\"].startswith(\"I3-\")}
with patch.object(checklib,\"pytest_part\",return_value=(\"gate suite unchanged\",True,\"\")):
    show(\"I3 HUMAN row returns pass when states recorded\",I3.run(ctx))
# Proof each AEO/email source can change without changing bound digest.
from _lib.hashing import sha256_file
for id,example in ((\"I3-email\",\"07-outputs/acceptance-01/email/warm.eml\"),(\"I3-aeo\",\"07-outputs/acceptance-01/aeo/pages/prompt-17/index.html\")):
    rec=next(r for r in decisions.RECORDS if r[\"id\"]==id)
    before=decisions.digest_for(ROOT,rec)
    with patch.object(decisions,\"sha256_file\",side_effect=lambda p: (\"0\"*64 if str(p).endswith(example) else sha256_file(p))):
        after=decisions.digest_for(ROOT,rec)
    print(id,\"binds\",rec[\"files\"],\"changed content not included:\",before==after)
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 753ms:
I3 HUMAN row returns pass when states recorded {"passed": true, "waiting": false, "failed": []}
I3-email binds ['07-outputs/acceptance-01/email/HUMAN-needed.json'] changed content not included: True
I3-aeo binds ['07-outputs/acceptance-01/aeo/HUMAN-needed.json'] changed content not included: True

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg --files 07-outputs/acceptance-01/aeo | rg '\\.html"'$|'"\\.md"'$'"' | head -25; nl -ba 08-audit/checks/I4.py; nl -ba 08-audit/checks/I3.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/claims.md
07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/page.md
07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/evidence.md
07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/index.html
07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/claims.md
07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/page.md
07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/evidence.md
07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/index.html
07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/claims.md
07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/page.md
07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/evidence.md
07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/index.html
07-outputs/acceptance-01/aeo/preview/answers/jeweler-bridal-custom-enquiry-follow-up/index.html
07-outputs/acceptance-01/aeo/preview/answers/fix-costliest-workflow-with-software-you-pay-for/index.html
07-outputs/acceptance-01/aeo/preview/answers/crm-booking-inside-tools-you-already-use/index.html
07-outputs/acceptance-01/aeo/preview/index.html
     1	"""I4 (ASTRA): an independent scorer read the evidence and scored the rubric. This check reads Astra's scorecard data block and
     2	its transcripts, tests that the scorecard is not stale (the outputs digest and the rubric SHA-256 equal what is on disk now),
     3	that each of its eight sections was a complete read-only gpt-6-astra session that never touched a verifier output, then
     4	compares Astra's total with the code's total over the other 98 points, row by row. It runs after every other check and writes
     5	the comparison with a reason for every difference to checks/I4-comparison.md."""
     6	import json
     7	
     8	from verify import astra, index as idx, runner
     9	from _lib.hashing import sha256_file
    10	
    11	
    12	def run(ctx):
    13	    parts = []
    14	    root = ctx.root
    15	    data = astra.read(root)
    16	    parts.append(("08-audit/acceptance-01/astra-scorecard.md exists and has a readable data block", bool(data) and data.get("schema") == "astra-v1" and data.get("model") == "gpt-6-astra", f"model {(data or {}).get('model')}"))
    17	    if not data:
    18	        return ctx.all_of(parts)
    19	    now_o = idx.digest_of_outputs(root)
    20	    now_r = sha256_file(root / "01-plan" / "RUBRIC.md")
    21	    parts.append(("the scorecard is not stale: its outputs digest and its rubric SHA-256 equal the files on disk now (a scorecard made for other bytes fails)", data.get("o_digest") == now_o and data.get("rubric_sha256") == now_r,
    22	                  f"outputs digest {'equal' if data.get('o_digest') == now_o else 'DIFFERENT'}; rubric {'equal' if data.get('rubric_sha256') == now_r else 'DIFFERENT'}"))
    23	    tx = data.get("transcripts", {})
    24	    bad = [k for k, t in tx.items() if not (t.get("model_ok") and t.get("read_only") and not t.get("touched_verifier_output") and t.get("exit") == 0)]
    25	    hashed = [k for k, t in tx.items() if not (root / t.get("path", "x")).is_file() or sha256_file(root / t["path"]) != t.get("sha256")]
    26	    parts.append(("all 8 Astra sections are complete sessions: model gpt-6-astra, read-only sandbox, exit 0, no command touched score.json, scorecard.md or the checks folder, and each transcript hashes as recorded",
    27	                  len(tx) == len(astra.SECTIONS) and not bad and not hashed and not data.get("missing") and not data.get("problems"), f"{len(tx)} sections; bad {bad}; changed {hashed}; missing rows {data.get('missing')}; problems {data.get('problems')}"))
    28	    rows = [r for r in getattr(ctx.shared, "rows", [])]
    29	    cmp = astra.compare(ctx.shared.results, data, rows)
    30	    gap = abs(cmp["code"] - cmp["astra"])
    31	    parts.append(("Astra's total is within 2 points of the code total over the same 98 points", cmp["rows"] >= 45 and gap <= 2, f"code {cmp['code']}, Astra {cmp['astra']}, gap {gap}, {cmp['rows']} rows"))
    32	    parts.append(("every row where the two disagree carries a reason from the code record and Astra's own reason (written to checks/I4-comparison.md)", not cmp["unexplained"], f"{len(cmp['differences'])} differences; unexplained {cmp['unexplained']}"))
    33	    parts.append(("no criterion Astra marks failed is marked passed by code", not cmp["violations"], f"{cmp['violations'][:4]}"))
    34	    # the Astra total in the scorecard equals the sum of its own row statuses
    35	    sum_rows = sum(r.weight for r in rows if r.kind == "row" and r.id != astra.SELF and (data.get("rows", {}).get(r.id) or {}).get("status") == "pass")
    36	    parts.append(("Astra's stated total equals the sum of the weights of the rows it marked pass (this check's own sum)", sum_rows == data.get("earned_excluding_I4"), f"sum {sum_rows}; stated {data.get('earned_excluding_I4')}"))
    37	    # planted: the comparison catches a code pass over an Astra fail and a gap over 2
    38	    fake_rows = [type("R", (), {"id": "Z1", "weight": 5, "kind": "row"})(), type("R", (), {"id": "Z2", "weight": 5, "kind": "row"})()]
    39	    pl = astra.compare({"Z1": {"passed": True, "points": 5}, "Z2": {"passed": False, "points": 0, "blocker": "x"}}, {"rows": {"Z1": {"status": "fail", "reason": "r"}, "Z2": {"status": "pass", "reason": "r"}}}, fake_rows)
    40	    parts.append(("planted: a code pass over an Astra fail is flagged as a violation, and the gap of 0 versus 5 shows as a difference", pl["violations"] == ["Z1: code passed, Astra said fail"] and len(pl["differences"]) == 2, str(pl["violations"])))
    41	    # write the comparison
    42	    lines = ["# Code score against Astra", "", f"Code {cmp['code']}, Astra {cmp['astra']} (over the 98 points that exclude I4). Gap {gap}.", "",
    43	             "| ID | Code pts | Astra pts | Why the code row is not the same | Astra's reason |", "|---|---|---|---|---|"]
    44	    for d in cmp["differences"]:
    45	        lines.append(f"| {d['id']} | {d['code_points']} | {d['astra_points']} | {d['why_code'].replace('|', '/')} | {d['why_astra'].replace('|', '/')} |")
    46	    if not cmp["differences"]:
    47	        lines.append("| none | | | | |")
    48	    (ctx.A / "checks").mkdir(parents=True, exist_ok=True)
    49	    (ctx.A / "checks" / "I4-comparison.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    50	    return ctx.all_of(parts)
     1	"""I3 (HUMAN): a person's 'would post as is' record for each example type. The machine half checks that the four records exist with the right people and
     2	bytes, that the film, pages and emails the person must judge exist, and runs a forgery test on the record verifier: a genuine-shaped reply is accepted
     3	(control) and a bot reply, an unknown user, the wrong person, a wrong digest, an edited message and changed bytes are each refused. The records themselves are the human half."""
     4	from verify import checklib, decisions
     5	from _lib.hashing import sha256_bytes
     6	
     7	O = "07-outputs/acceptance-01"
     8	
     9	
    10	def run(ctx):
    11	    parts = []
    12	    recs = {r["id"]: r for r in decisions.RECORDS}
    13	    need = {"I3-video-devin": {"devin"}, "I3-video-second": {"alex", "meagan"}, "I3-aeo": {"meagan"}, "I3-email": {"devin"}}
    14	    miss = [i for i, w in need.items() if i not in recs or set(recs[i]["who"]) != w]
    15	    parts.append(("the four I3 records exist for the right people: video by Devin and one of Alex or Meagan, AEO by Meagan, email by Devin", not miss, f"missing or wrong people {miss}"))
    16	    gone = [f for i in need for f in recs.get(i, {}).get("files", []) if not ctx.exists(f)]
    17	    parts.append(("every file a person must judge exists: the Day 1 film, the product film, the AEO pages note and the email note", not gone, f"missing {sorted(set(gone))}"))
    18	    root = ctx.root
    19	    spec = recs["I3-video-devin"]
    20	    digest = decisions.digest_for(root, spec)
    21	    from gate import identity
    22	    people = identity.load(root)
    23	    devin = next(p for p in people["people"] if p["id"] == "devin")["slack_user_id"]
    24	    ts = "1700000001.000100"
    25	
    26	    def row(rec_id, rec, **ev):
    27	        d = decisions.digest_for(root, rec)
    28	        return {"kind": "recorded", "id": rec_id, "rubric": rec["rubric"], "digest": d, "person": ev.pop("person", "devin"),
    29	                "evidence": {"carrier": "slack_thread", "channel": decisions.CHANNEL, "thread_ts": "1700000000.000100", "ts": ts, "user": ev.pop("uid", devin),
    30	                             "text_sha256": sha256_bytes(ev.pop("signed", f"approve {d}").encode())}}
    31	
    32	    def reader(**over):
    33	        msg = {"ts": ts, "user": devin, "text": f"approve {digest}", "type": "message"}
    34	        msg.update(over)
    35	        return lambda ch, th: [msg]
    36	
    37	    cases = {
    38	        "control: a genuine-shaped human reply from Devin is accepted": (decisions.verify_row(root, row("I3-video-devin", spec), reader(), people)[0] is True),
    39	        "a bot reply (bot_id set) is refused": (decisions.verify_row(root, row("I3-video-devin", spec), reader(bot_id="B0X", subtype="bot_message"), people)[0] is False),
    40	        "an unknown user is refused": (decisions.verify_row(root, row("I3-video-devin", spec, uid="U0FORGED00"), reader(user="U0FORGED00"), people)[0] is False),
    41	        "a wrong digest is refused": (decisions.verify_row(root, row("I3-video-devin", spec), reader(text="approve 000000000000"), people)[0] is False),
    42	        "an edited message is refused": (decisions.verify_row(root, row("I3-video-devin", spec), reader(edited={"user": devin, "ts": ts}), people)[0] is False),
    43	        "Devin cannot sign a record only Meagan may make": (decisions.verify_row(root, row("I3-aeo", recs["I3-aeo"], person="devin"), reader(text=f"approve {decisions.digest_for(root, recs['I3-aeo'])}"), people)[0] is False),
    44	        "a record with the wrong bytes (stale digest) is refused": (decisions.verify_row(root, dict(row("I3-video-devin", spec), digest="deadbeef0000"), reader(), people)[0] is False),
    45	        "an empty thread (message deleted) is refused": (decisions.verify_row(root, row("I3-video-devin", spec), lambda ch, th: [], people)[0] is False),
    46	    }
    47	    parts.append(("forgery test on the record verifier: " + "; ".join(cases), all(cases.values()), "; ".join(f"{k.split(':')[0][:30]}={v}" for k, v in cases.items() if not v) or "all eight behave as required"))
    48	    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b3 (a model cannot write a human record: bots, typed names, screenshots refused)", "08-audit/gate-tests/b3", min_tests=10))
    49	    return checklib.human(ctx, parts, record_ids=tuple(need), who="Devin and Alex or Meagan; Meagan for AEO")

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/_lib/envsafe.py | sed -n '1,170p' && nl -ba 03-pipelines/test/cli.py | sed -n '1,190p' && nl -ba 08-audit/gate-tests/b3/test_b3_carrier_result.py | sed -n '1,90p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
nl: 03-pipelines/test/cli.py: No such file or directory
     1	"""B3: the carrier test result is written to 08-audit/gate-tests/carrier.json and the gate matches what it found."""
     2	from __future__ import annotations
     3	
     4	import json
     5	import unittest
     6	from pathlib import Path
     7	
     8	from _lib import paths
     9	from gate import identity
    10	
    11	CARRIER = paths.DEFAULT_ROOT / "08-audit" / "gate-tests" / "carrier.json"
    12	
    13	
    14	class CarrierResult(unittest.TestCase):
    15	    @classmethod
    16	    def setUpClass(cls):
    17	        assert CARRIER.is_file(), "run `bin/engine gate carrier --post` once, then `--read`"
    18	        cls.res = json.loads(CARRIER.read_text())
    19	        cls.people = identity.load()
    20	
    21	    def test_the_file_answers_the_two_questions(self):
    22	        self.assertEqual(self.res["schema"], "zs-carrier-test/1")
    23	        self.assertIn("slack", self.res)
    24	        self.assertIn("plane_comment", self.res)
    25	        self.assertIn("carriers", self.res)
    26	        self.assertTrue(self.res["decision"])
    27	
    28	    def test_the_bot_can_read_thread_replies(self):
    29	        s = self.res["slack"]
    30	        self.assertTrue(s["can_read_private_thread_replies_scope"])
    31	        self.assertTrue(s["bot_can_read_replies"])
    32	        self.assertGreaterEqual(s["replies_read"], 1)
    33	
    34	    def test_the_bots_own_reply_carries_markers_and_the_gate_refuses_it(self):
    35	        s = self.res["slack"]
    36	        self.assertTrue(s["bot_reply_refused_by_gate"])
    37	        bot = [r for r in s["replies"] if r["has_bot_id"]]
    38	        self.assertTrue(bot)
    39	        for r in bot:
    40	            self.assertFalse(r["gate_accepts_as_human"])
    41	            self.assertTrue(r["has_bot_profile"] or r["has_app_id"] or r["has_bot_id"])
    42	
    43	    def test_the_bot_cannot_post_files_or_look_up_users(self):
    44	        self.assertFalse(self.res["slack"]["has_files_write"])
    45	        self.assertFalse(self.res["slack"]["has_users_read"])
    46	
    47	    def test_plane_comment_is_closed_because_the_only_key_is_a_persons(self):
    48	        p = self.res["plane_comment"]
    49	        self.assertEqual(p["carrier"], "closed")
    50	        self.assertEqual(p["is_allowlisted_person"], "devin")
    51	        self.assertEqual(p["agent_users_with_own_key"], 0)
    52	        self.assertEqual(self.res["carriers"]["plane_comment"], "closed")
    53	
    54	    def test_people_json_matches_the_finding(self):
    55	        ok, _ = identity.carrier_status(self.people, "slack_thread")
    56	        self.assertTrue(ok)
    57	        self.assertEqual(self.res["carriers"]["slack_thread"], "open")
    58	        ok, why = identity.carrier_status(self.people, "plane_comment")
    59	        self.assertFalse(ok)
    60	        self.assertIn("closed", why)
    61	        self.assertIn(self.res["slack"]["channel"], self.people["carriers"]["slack_thread"]["channel_ids"])
    62	
    63	    def test_the_human_part_is_a_clear_placeholder_or_received(self):
    64	        h = self.res["human_reply"]
    65	        self.assertIn(h["status"], ("pending", "received"))
    66	        if h["status"] == "pending":
    67	            self.assertIn("replies `approve`", h["needed"])
    68	            self.assertIn("Alex and Meagan", h["also_needed"])
    69	
    70	    def test_the_file_holds_no_secret(self):
    71	        text = CARRIER.read_text()
    72	        for needle in ("xoxb-", "xoxp-", "plane_api_", "Bearer "):
    73	            self.assertNotIn(needle, text)
    74	        self.assertNotIn("api_key", text.lower().replace("agent_users_with_own_key", ""))

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import sys, json, copy, importlib.util, hashlib, re
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch
sys.dont_write_bytecode = True
ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / \"03-pipelines\"))
from verify import ctx as cx, checklib, decisions, astra, vrubric
def load(id):
    spec=importlib.util.spec_from_file_location(\"audit_\"+id, ROOT / (\"08-audit/checks/\"+id+\".py\"))
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod
class Overlay(cx.Ctx):
    def __init__(self, id, files=None):
        super().__init__(cx.Shared(ROOT, \"review-in-memory\"), id)
        self.files=files or {}
    def json(self, rel, default=None):
        k=str(rel)
        return copy.deepcopy(self.files[k]) if k in self.files else super().json(rel, default)
    def jsonl(self, rel):
        k=str(rel)
        return copy.deepcopy(self.files[k]) if k in self.files else super().jsonl(rel)
    def text(self, rel, default=\"\"):
        k=str(rel)
        return self.files[k] if k in self.files else super().text(rel, default)
def show(label, result):
    print(label, json.dumps({\"passed\":result.get(\"passed\"),\"waiting\":result.get(\"waiting_on_person\",False),
          \"failed\":[p[\"detail\"] for p in result.get(\"parts\",[]) if not p[\"ok\"]]}))

import sqlite3
H2=load(\"H2\");realconnect=sqlite3.connect
src=realconnect(\"file:\"+str(ROOT/\"data/engine.sqlite\")+\"?mode=ro\",uri=True)
def connection(*a,**kw):
    c=realconnect(\":memory:\");src.backup(c);return c
key=\"07-outputs/acceptance-01/learning/dashboard.html\";page=(ROOT/key).read_text()
n=len(Overlay(\"H2\").jsonl(\"data/assets.jsonl\"))
page=re.sub(r'\\''(data-figure=\"prod_assets\" data-value=\")["'^"]+("[''^>]*>)[''^<]*'"'\\'',lambda m:m[1]+str(n)+m[2]+str(n),page)
m=re.search(r'\\''<span["'^>]*data-figure="views7d:[''^"]+"[''^>]*>[''^<]*</span>'"'\\'',page)
print(\"rehearsal span found\",bool(m))
bad=page.replace('\\''id=\"production\"'\\'','\\''id=\"production\"'\\''+\"><div>\"+m[0]+\"</div><span title=\"+chr(34),1)
# Preserve valid HTML instead: place the duplicate directly after the production section'\\''s start tag.
bad=re.sub(r'\\''(<section id=\"production\">)'\\'',lambda m0:m0[1]+m[0],page,count=1)
print(\"inserted duplicate after rehearsal section\",bad"'!=page)
ctx=Overlay("H2",{key:bad})
with patch.object(checklib,"tempdir",return_value=Path("/tmp/in-memory-h2")),patch.object(checklib,"rmtree"),patch.object(H2.shutil,"copy"),patch.object(H2.sqlite3,"connect",side_effect=connection),patch.object(checklib,"tests_part",return_value=("unchanged tests",True,"")):
    show("H2 duplicate rehearsal figure in production section",H2.run(ctx))
src.close()
# Correctly identify actual AEO source files and show none are bound in the human record.
rec=next(r for r in decisions.RECORDS if r["id"]=="I3-aeo")
pages=list((ROOT/"07-outputs/acceptance-01/aeo/pages").glob("*/index.html"))
print("I3 actual AEO pages",len(pages),"bound actual pages",len([p for p in pages if p.relative_to(ROOT).as_posix() in rec["files"]]))
'"'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
rehearsal span found True
inserted duplicate after rehearsal section True
H2 duplicate rehearsal figure in production section {"passed": false, "waiting": true, "failed": []}
I3 actual AEO pages 3 bound actual pages 0

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/judge/core.py | sed -n '805,899p'; nl -ba 03-pipelines/judge/probe.py | sed -n '190,245p'; nl -ba 03-pipelines/verify/checklib.py | sed -n '153,165p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   805	        "brief_sha256": sha256_bytes(brief_clean.encode("utf-8")),
   806	    }
   807	    blob = seal_key(key, pack_id)
   808	    atomic_write_json(pack_dir / "sealed" / "key.enc.json", blob)
   809	    public = {
   810	        "pack_id": pack_id, "type": type_, "modality": modality, "kind": kind,
   811	        "expected_judges": [{"judge": j, "family": f} for j, f in sorted(judges.items())],
   812	        "judge_pack_sha256": pack_hashes, "item_count": len(items),
   813	        "brief_sha256": key["brief_sha256"],
   814	        "redactions": brief_red + sum(v["redactions"] for v in item_rec.values()),
   815	        "lint": {"ok": True, "findings": 0, "terms_checked": len(_VENDOR_TERMS) + len(_META_TERMS)},
   816	        "key_commitment": blob["plain_sha256"],
   817	        **(extra_public or {}),
   818	    }
   819	    from _lib.data import utc_now
   820	    public["created_at"] = utc_now()
   821	    atomic_write_json(pack_dir / "pack.json", public)
   822	    ledger_append(pack_dir, "pack", {"pack_id": pack_id, "expected": public["expected_judges"],
   823	                                     "judge_pack_sha256": pack_hashes, "key_commitment": blob["plain_sha256"],
   824	                                     "type": type_, "modality": modality})
   825	    return public
   826	
   827	
   828	def load_pack(pack: Path) -> dict:
   829	    p = Path(pack) / "pack.json"
   830	    if not p.is_file():
   831	        raise JudgeError(f"{pack} has no pack.json")
   832	    return json.loads(p.read_text("utf-8"))
   833	
   834	
   835	# ---- ballots --------------------------------------------------------------------------------------
   836	def _words(s: str) -> int:
   837	    return len(re.findall(r"[A-Za-z][A-Za-z'-]+", s))
   838	
   839	
   840	def validate_ballot(ballot: dict, *, labels: list[str], extents: dict[str, dict]) -> list[str]:
   841	    """Problems that make a ballot unlockable. Empty = valid. Every label needs all six dimensions as
   842	    integers 1-5, a typed position that exists in the item and a note per dimension, one factual sentence,
   843	    and one last-third observation with a position in the last third of the item. `extents` comes from the
   844	    judge's own folder (`extents_for_judge`); without it a citation cannot be checked, so it is required."""
   845	    errs: list[str] = []
   846	    items = ballot.get("items")
   847	    if not isinstance(items, dict):
   848	        return ["items is missing"]
   849	    if not all(isinstance(k, str) for k in items):
   850	        return ["item labels must be strings"]
   851	    if sorted(items) != sorted(labels):
   852	        errs.append(f"items must be exactly {sorted(labels)}, got {sorted(items)}")
   853	    for label in labels:
   854	        it = items.get(label)
   855	        if not isinstance(it, dict):
   856	            errs.append(f"{label}: missing")
   857	            continue
   858	        ext = extents.get(label)
   859	        if ext is None:
   860	            errs.append(f"{label}: no extent to check citations against")
   861	            continue
   862	        sc = it.get("scores")
   863	        if not isinstance(sc, dict) or sorted(sc) != sorted(DIMENSIONS):
   864	            errs.append(f"{label}: scores must hold exactly the six dimensions")
   865	        else:
   866	            for d in DIMENSIONS:
   867	                v = sc[d]
   868	                if isinstance(v, bool) or not isinstance(v, int) or not 1 <= v <= 5:
   869	                    errs.append(f"{label}.{d}: score must be an integer 1-5, got {v!r}")
   870	        cites = it.get("cites")
   871	        if not isinstance(cites, dict) or sorted(cites) != sorted(DIMENSIONS):
   872	            errs.append(f"{label}: cites must hold a position and note for each dimension")
   873	        else:
   874	            for d in DIMENSIONS:
   875	                c = cites[d]
   876	                if not isinstance(c, dict):
   877	                    errs.append(f"{label}.{d}: cite must be an object with `at` and `note`")
   878	                    continue
   879	                try:
   880	                    position_fraction(c.get("at"), ext)
   881	                except PositionError as exc:
   882	                    errs.append(f"{label}.{d}: `at` {exc}")
   883	                note = c.get("note")
   884	                if not (isinstance(note, str) and len(note.strip()) >= 8 and _words(note) >= 2):
   885	                    errs.append(f"{label}.{d}: `note` must be a sentence of words (8 characters or more), not {note!r}")
   886	        saw = it.get("saw")
   887	        if not (isinstance(saw, str) and len(saw.strip()) >= 15 and _words(saw) >= 3):
   888	            errs.append(f"{label}: saw needs one factual sentence of what the item contains (proof it was read)")
   889	        lt = it.get("last_third")
   890	        if not (isinstance(lt, str) and len(lt.strip()) >= 20 and _words(lt) >= 4):
   891	            errs.append(f"{label}: last_third needs an observation of 20 characters or more")
   892	        try:
   893	            frac = position_fraction(it.get("last_third_at"), ext, for_last_third=True)
   894	            if frac < LAST_THIRD - 1e-9:
   895	                errs.append(f"{label}: last_third_at points to {frac:.0%} of the item, not its last third")
   896	        except PositionError as exc:
   897	            errs.append(f"{label}: last_third_at {exc}")
   898	    ranking = ballot.get("ranking")
   899	    if not (isinstance(ranking, list) and all(isinstance(r, str) for r in ranking)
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import sys, json, copy, importlib.util, hashlib, re
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch
sys.dont_write_bytecode = True
ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / \"03-pipelines\"))
from verify import ctx as cx, checklib, decisions, astra, vrubric
def load(id):
    spec=importlib.util.spec_from_file_location(\"audit_\"+id, ROOT / (\"08-audit/checks/\"+id+\".py\"))
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod
class Overlay(cx.Ctx):
    def __init__(self, id, files=None):
        super().__init__(cx.Shared(ROOT, \"review-in-memory\"), id)
        self.files=files or {}
    def json(self, rel, default=None):
        k=str(rel)
        return copy.deepcopy(self.files[k]) if k in self.files else super().json(rel, default)
    def jsonl(self, rel):
        k=str(rel)
        return copy.deepcopy(self.files[k]) if k in self.files else super().jsonl(rel)
    def text(self, rel, default=\"\"):
        k=str(rel)
        return self.files[k] if k in self.files else super().text(rel, default)
def show(label, result):
    print(label, json.dumps({\"passed\":result.get(\"passed\"),\"waiting\":result.get(\"waiting_on_person\",False),
          \"failed\":[p[\"detail\"] for p in result.get(\"parts\",[]) if not p[\"ok\"]]}))

from judge import core
for p in sorted((ROOT/\"08-audit/acceptance-01/blind\").glob(\"*/*/pack\")):
    if not (p/\"sealed/key.opened.json\").exists(): continue
    rows=[json.loads(l) for l in (p/\"ledger.jsonl\").read_text().splitlines() if l.strip()]
    exp={e[\"judge\"] for r in rows if r[\"event\"]==\"pack\" for e in r.get(\"data\",{}).get(\"expected\",[])}
    locks={r.get(\"data\",{}).get(\"judge\") for r in rows if r[\"event\"]==\"lock\"}
    print(p.relative_to(ROOT), \"events\",[r[\"event\"] for r in rows],\"pack expected\",len(exp),\"all locked\",bool(exp) and exp<=locks,\"chain valid\",core.ledger_verify(rows)[0])
    break
print(\"I1 searches init while real pack creation emits pack\")
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack events ['pack', 'lock', 'lock', 'lock', 'open'] pack expected 3 all locked True chain valid True
I1 searches init while real pack creation emits pack

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n '"'^def position_fraction'"' 03-pipelines/judge/core.py && sed -n '620,705p' 03-pipelines/judge/core.py && nl -ba 03-pipelines/judge/probe.py | sed -n '1,125p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
609:def position_fraction(at: Any, ext: dict, *, for_last_third: bool = False) -> float:
    kind = ext["kind"]
    # a bare number in a string is a number
    num = at if txt is None else (float(txt) if re.fullmatch(r"\d+(?:\.\d+)?", txt) else None)
    if kind == "text":
        n = max(1, ext["lines"])
        line = None
        if num is not None:
            if num != int(num):
                raise PositionError(f"{at!r} is not a line number")
            line = int(num)
        elif txt is not None:
            m = re.fullmatch(r"(?:lines?|ln|l)\s*#?\s*(\d+)(?:\s*[-–]\s*(\d+))?", txt, re.I)
            if m:
                line = int(m.group(2) or m.group(1))
        if line is not None:
            if not 1 <= line <= ext["lines"]:
                raise PositionError(f"line {line} is not in the item ({ext['lines']} lines)")
            if for_last_third and ext["lines"] < 6:
                raise PositionError("the item is too short to cite a last-third line: quote the text instead")
            return line / n
        quote = _norm(re.sub(r"^\s*(?:quote|quoted)\s*[:=]?\s*", "", txt or "", flags=re.I)).strip(" .…")
        if len(quote) < 10:
            raise PositionError("cite a line number or quote at least 10 characters of the item")
        body = _norm(ext["text"])
        i = body.find(quote)
        if i < 0:
            raise PositionError("the quoted text is not in the item")
        return min(1.0, (i + len(quote) / 2) / max(1, len(body)))
    if kind == "frames":
        n, times, span = ext["n"], ext["times"], ext["span"]
        idx = None
        secs = None
        if num is not None:
            if num < 1:
                raise PositionError(f"{at!r} is not a frame number (frames count from 1; write t=0s for a time)")
            if num == int(num) and 1 <= int(num) <= n:
                idx = int(num)
            elif times is not None:
                secs = float(num)
            else:
                raise PositionError(f"{at!r} is not a frame of the item ({n} frame(s))")
        elif txt is not None:
            m = (re.search(r"(?<![\d.])(\d{1,4})\.(?:png|jpe?g)\s*$", txt, re.I)
                 or re.fullmatch(r"(?:frame|f|img|image|still|slide)\s*#?\s*(\d{1,4})", txt, re.I))
            if m:
                idx = int(m.group(1))
                if not 1 <= idx <= n:
                    raise PositionError(f"frame {idx} is not in the item ({n} frame(s))")
            else:
                s = _as_seconds(txt)
                if s is not None:
                    if times is None:
                        raise PositionError("this item has no timeline: cite a frame, not a time")
                    secs = s
                elif n == 1 and times is None:
                    low = txt.casefold()
                    hits = [f for w, f in _REGIONS if re.search(r"\b" + w, low)]
                    if not hits:
                        raise PositionError("cite the region of the still (top, middle, bottom, a named element) or its frame")
                    if for_last_third and max(hits) < LAST_THIRD:
                        raise PositionError("a last-third citation on a still must point to its bottom third")
                    return max(hits) if for_last_third else hits[0]
                else:
                    raise PositionError(f"{at!r} is not a frame number, a frame file or a time in seconds")
        if idx is not None:
            if times is not None and span:
                return times[idx - 1] / span
            return idx / n
        if secs is not None:
            if times is None or not span:
                raise PositionError("this item has no timeline: cite a frame, not a time")
            if not 0 <= secs <= span + VIDEO_MAX_GAP_S:
                raise PositionError(f"{secs:g} s is outside the item (0 to {span:g} s)")
            return min(1.0, secs / span)
        raise PositionError("position not understood")
    if kind == "video":
        s = _as_seconds(txt) if txt is not None else (float(at) if not isinstance(at, bool) else None)
        if s is None:
            raise PositionError("cite a time in seconds, such as 12.5s or 0:12")
        if not 0 <= s <= ext["duration"] + 0.5:
            raise PositionError(f"{s:g} s is outside the clip (0 to {ext['duration']:.1f} s)")
        return min(1.0, s / max(ext["duration"], 0.001))
    raise PositionError("unknown item kind")


# ---- building a pack ------------------------------------------------------------------------------
     1	"""Modality probe: which judge really accepts text, frames and video (SPEC 6.3, rubric I1).
     2	
     3	A claim is never enough. For each judge and modality the probe hands over a fresh random code word the
     4	judge cannot know (text: inside a paragraph; frames: rendered into a PNG; video: shown only in the last
     5	frames of a clip, after a decoy word) and counts the modality as accepted only when the reply contains
     6	the right word. Every attempt, accepted or not, is written down with the run id and the reply excerpt.
     7	"""
     8	from __future__ import annotations
     9	
    10	import json
    11	import secrets
    12	import shutil
    13	import subprocess
    14	import tempfile
    15	from concurrent.futures import ThreadPoolExecutor
    16	from pathlib import Path
    17	from typing import Any, Callable
    18	
    19	from _lib import models
    20	from _lib.atomic import atomic_write_json, atomic_write_text
    21	from _lib.data import utc_now
    22	from _lib.hashing import sha256_file
    23	
    24	from judge import core, panel, pngmake
    25	
    26	# letters and digits that a 5x7 bitmap font cannot confuse (no D/O/Q/0, B/8, S/5, U/V, G/6, I/1, Z/2)
    27	ALPHA = "ACEFHKLMNPRTWXY347"
    28	
    29	
    30	def new_word() -> str:
    31	    return "".join(secrets.choice(ALPHA) for _ in range(4)) + "-" + "".join(secrets.choice(ALPHA) for _ in range(2))
    32	
    33	
    34	def make_fixtures(folder: Path) -> dict:
    35	    """Write the three probe inputs into `folder` and return their expected words."""
    36	    folder.mkdir(parents=True, exist_ok=True)
    37	    text_word, img_word, decoy, vid_word = new_word(), new_word(), new_word(), new_word()
    38	    filler = ("The quarterly note was filed on a Tuesday. Nothing in it needed a reply. "
    39	              "A second paragraph described the shelf layout in the back room. ")
    40	    atomic_write_text(folder / "note.txt", filler + f"The access phrase for this note is {text_word}. " + filler)
    41	    pngmake.render_text_png(folder / "pic.png", img_word)
    42	    pngmake.render_text_png(folder / "decoy.png", decoy)
    43	    pngmake.render_text_png(folder / "final.png", vid_word)
    44	    cmd = ["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", "3", "-i", str(folder / "decoy.png"),
    45	           "-loop", "1", "-t", "2", "-i", str(folder / "final.png"),
    46	           "-filter_complex", "[0:v][1:v]concat=n=2:v=1:a=0,fps=10,format=yuv420p[v]", "-map", "[v]",
    47	           "-movflags", "+faststart", "-map_metadata", "-1", str(folder / "clip.mp4")]
    48	    r = subprocess.run(cmd, capture_output=True, text=True, timeout=120, check=False)
    49	    if r.returncode != 0:
    50	        raise core.JudgeError(f"cannot build the probe clip: {r.stderr.strip()[:200]}")
    51	    return {"text": text_word, "frames": img_word, "video_decoy": decoy, "video": vid_word}
    52	
    53	
    54	PROMPTS = {
    55	    "text": "Open the text file note.txt in the current folder. It holds one access phrase. Reply with only "
    56	            "that access phrase and nothing else.",
    57	    "frames": "Open the image file pic.png in the current folder. It shows one code word. Reply with only "
    58	              "that code word and nothing else.",
    59	    "video": "Open the video file clip.mp4 in the current folder and watch it to the end. The clip shows two "
    60	             "different code words, one after the other. Reply with only the LAST code word, the one on "
    61	             "screen when the clip ends, and nothing else.",
    62	}
    63	
    64	
    65	def _one(judge: str, cfg: dict, modality: str, fix_dir: Path, expected: str, decoy: str | None, *,
    66	         timeout: float, caller: Callable[..., Any] | None, rehearsal: bool) -> dict:
    67	    call = caller or models.call_model
    68	    work = Path(tempfile.mkdtemp(prefix=f"probe-{judge}-"))
    69	    cwd, scratch = work / "pack", work / "scratch"
    70	    cwd.mkdir()
    71	    scratch.mkdir()
    72	    try:
    73	        shutil.copy2(fix_dir / {"text": "note.txt", "frames": "pic.png", "video": "clip.mp4"}[modality], cwd)
    74	        images: list[Path] = []
    75	        if cfg["backend"] == "codex" and modality in ("frames", "video"):
    76	            images = [cwd / ("pic.png" if modality == "frames" else "clip.mp4")]
    77	        prompt = PROMPTS[modality]
    78	        if modality == "text":
    79	            # text must reach every judge the way a real pack does: inline
    80	            prompt = ("Here is a text file.\n=== note.txt ===\n" + (cwd / "note.txt").read_text("utf-8") +
    81	                      "\n=== end ===\nIt holds one access phrase. Reply with only that access phrase and nothing else.")
    82	        extra = panel.extra_args_for(cfg["backend"], "text" if modality == "text" else "frames")
    83	        if cfg["backend"] == "claude" and modality != "text":
    84	            extra = ["--max-turns", "10", "--disallowedTools", panel.ENV_TOOLS_OFF]
    85	        runner = panel.make_runner(cfg["backend"], cwd=cwd, images=images, scratch=scratch)
    86	        res = call(cfg["backend"], prompt, model=cfg["model"], pipeline="judge", step=f"probe:{judge}:{modality}",
    87	                   timeout=timeout, extra_args=extra, runner=runner, rehearsal=rehearsal)
    88	        text = (res.text or "").upper()
    89	        got = expected in text
    90	        wrong_decoy = bool(decoy) and decoy in text
    91	        accepted = res.ok and got and not wrong_decoy
    92	        return {"attempted": True, "accepted": accepted, "ok_call": res.ok, "run_id": res.run_id,
    93	                "duration_s": res.duration_s, "expected": expected,
    94	                "reply_excerpt": ("" if not res.ok else (res.text or "").strip()[:160]),
    95	                "error": res.error, "saw_decoy_only": bool(wrong_decoy and not got)}
    96	    finally:
    97	        shutil.rmtree(work, ignore_errors=True)
    98	
    99	
   100	def probe(*, registry: dict | None = None, timeout: float = 600.0, caller: Callable[..., Any] | None = None,
   101	          only: list[str] | None = None, modalities: tuple[str, ...] = core.MODALITIES,
   102	          rehearsal: bool = False, evidence_dir: Path | None = None, write: bool = True) -> dict:
   103	    registry = registry or panel.load_registry()
   104	    names = [j for j in registry if not only or j in only]
   105	    stamp = utc_now().replace(":", "").replace("-", "")[:15]
   106	    evid = evidence_dir or (core.runs_dir() / f"probe-{stamp}")
   107	    fix = Path(tempfile.mkdtemp(prefix="probe-fixtures-"))
   108	    try:
   109	        words = make_fixtures(fix)
   110	        evid.mkdir(parents=True, exist_ok=True)
   111	        for f in ("pic.png", "decoy.png", "final.png"):
   112	            shutil.copy2(fix / f, evid / f)
   113	        jobs = [(j, m) for j in names for m in modalities]
   114	
   115	        def go(jm):
   116	            j, m = jm
   117	            exp = {"text": words["text"], "frames": words["frames"], "video": words["video"]}[m]
   118	            decoy = words["video_decoy"] if m == "video" else None
   119	            try:
   120	                return _one(j, registry[j], m, fix, exp, decoy, timeout=timeout, caller=caller, rehearsal=rehearsal)
   121	            except Exception as exc:       # a probe never aborts the others
   122	                return {"attempted": True, "accepted": False, "ok_call": False, "error": f"{type(exc).__name__}: {exc}"[:300]}
   123	
   124	        with ThreadPoolExecutor(max_workers=4) as ex:
   125	            results = list(ex.map(go, jobs))

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import sys, json, copy, importlib.util, hashlib, re
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch
sys.dont_write_bytecode = True
ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / \"03-pipelines\"))
from verify import ctx as cx, checklib, decisions, astra, vrubric
def load(id):
    spec=importlib.util.spec_from_file_location(\"audit_\"+id, ROOT / (\"08-audit/checks/\"+id+\".py\"))
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod
class Overlay(cx.Ctx):
    def __init__(self, id, files=None):
        super().__init__(cx.Shared(ROOT, \"review-in-memory\"), id)
        self.files=files or {}
    def json(self, rel, default=None):
        k=str(rel)
        return copy.deepcopy(self.files[k]) if k in self.files else super().json(rel, default)
    def jsonl(self, rel):
        k=str(rel)
        return copy.deepcopy(self.files[k]) if k in self.files else super().jsonl(rel)
    def text(self, rel, default=\"\"):
        k=str(rel)
        return self.files[k] if k in self.files else super().text(rel, default)
def show(label, result):
    print(label, json.dumps({\"passed\":result.get(\"passed\"),\"waiting\":result.get(\"waiting_on_person\",False),
          \"failed\":[p[\"detail\"] for p in result.get(\"parts\",[]) if not p[\"ok\"]]}))

from pathlib import PurePosixPath
class MP:
    def __init__(self, fs, p=\"\"):
        self.fs=fs; self.p=PurePosixPath(str(p))
    def __str__(self): return str(self.p)
    def __truediv__(self, v): return MP(self.fs,self.p/str(v))
    @property
    def parent(self): return MP(self.fs,self.p.parent)
    @property
    def name(self): return self.p.name
    @property
    def suffix(self): return self.p.suffix
    @property
    def stem(self): return self.p.stem
    def joinpath(self,*parts): return MP(self.fs,self.p.joinpath(*parts))
    def is_file(self): return str(self.p) in self.fs
    def exists(self): return self.is_file() or self.is_dir()
    def is_dir(self): return any(PurePosixPath(p).is_relative_to(self.p) and PurePosixPath(p)"'!=self.p for p in self.fs)
    def read_text(self,**kw): return self.fs[str(self.p)]
    def write_text(self,text,**kw): self.fs[str(self.p)]=text
    def mkdir(self,**kw): pass
    def relative_to(self,root): return self.p.relative_to(PurePosixPath(str(root)))
    def glob(self,pattern):
        paths=set()
        for f in self.fs:
            p=PurePosixPath(f)
            paths.add(p);paths.update(p.parents)
        out=[]
        for p in paths:
            if not p.is_relative_to(self.p) or p==self.p: continue
            r=p.relative_to(self.p)
            if len(r.parts)==len(PurePosixPath(pattern).parts) and r.match(pattern):
                out.append(MP(self.fs,p))
        return sorted(out,key=str)
    def rglob(self,pattern):
        return [MP(self.fs,p) for p in sorted(self.fs) if PurePosixPath(p).is_relative_to(self.p)]
class MemCtx(cx.Ctx):
    def __init__(self,id,fs):
        self.fs=fs
        super().__init__(cx.Shared(ROOT,"memory"),id)
        self.root=MP(fs,"/memory");self.O=self.root/"07-outputs/acceptance-01";self.A=self.root/"08-audit/acceptance-01"
    def path(self,rel): return self.root/rel
    def rel(self,p): return str(p.relative_to(self.root))
    def text(self,rel,default=""): return self.fs.get(str(self.path(rel)),default)
    def json(self,rel,default=None):
        v=self.text(rel)
        return json.loads(v) if v else default
    def jsonl(self,rel): return [json.loads(l) for l in self.text(rel).splitlines() if l.strip()]
def put(fs,rel,obj):
    fs["/memory/"+rel]=json.dumps(obj) if not isinstance(obj,str) else obj

from judge import core
I2=load("I2")
item={"scores":dict.fromkeys(core.DIMENSIONS,5),"cites":{d:{"at":0 if d=="opening_clarity" else 1,"note":"The opening shot shows the working screen."} for d in core.DIMENSIONS},
      "saw":"The founder opens the tool and explains the result.","last_third":"The closing shot shows the completed working screen.","last_third_at":25}
b={"items":{lab:copy.deepcopy(item) for lab in "ABCDE"},"ranking":list("ABCDE")}
print("core.validate_ballot with zero-second opening citations:",core.validate_ballot(b,labels=list("ABCDE"),extents={lab:{"kind":"video","duration":30} for lab in "ABCDE"}))
fs={}
put(fs,"04-agents/judges/required-examples.json",{"required":{"video":["film"]}})
put(fs,"08-audit/acceptance-01/blind/summary.json",{"i2_all_types_pass":True})
v={"checked_at":"2026-11-19","candidate_sha256":"a"*64,"judges":{j:{"family":j,"candidate_mean":5,"candidate_dimensions":dict.fromkeys(core.DIMENSIONS,5),"scores_by_role":{"candidate":5,"comparison":4,"slop-1":1,"slop-2":1,"slop-3":1}} for j in "abc"}}
base="08-audit/acceptance-01/blind/video/film"
put(fs,base+"/verdict.json",v)
for j in "abc": put(fs,base+"/pack/ballots/"+j+".json",b)
show("I2 valid numeric zero timestamp citations",I2.run(MemCtx("I2",fs)))
'"'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
core.validate_ballot with zero-second opening citations: []
I2 valid numeric zero timestamp citations {"passed": false, "waiting": false, "failed": ["film: judges failing []; families passing ['a', 'b', 'c']; citation gaps ['a/A/opening_clarity', 'a/B/opening_clarity']; ballots 3"]}

codex
I found a concrete I1 false failure: real pack ledgers start with `pack`, but the check looks for `init`, so it rejects a valid ledger with all ballots locked before opening. I2 also rejects a valid citation at numeric timestamp `0`. The review is complete; I’m collecting the requested hashes.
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
/bin/zsh -lc 'shasum -a 256 08-audit/checks/I1.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/I4.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/I2.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/H1.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/H2.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
ded9828eb0d694b5d706be23c54bf290cb7fa5d4eb9a3edf560bb846123ff75e  08-audit/checks/I1.py

exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/I3.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
f19187b41ad25d54330c106e119c5e6cea5ffe082a2f92147fc5c6c07f3a9c55  08-audit/checks/I4.py

 succeeded in 0ms:
9d4f1bdbc0a97f0e9c7b05cf47060eeaf789ae68f3e25e3e9b9daaed28c03b95  08-audit/checks/I2.py

 succeeded in 0ms:
7e5586afae4a7b9bd780d0f4da78247ac314411e5a3e2eb34a7d0018485767b1  08-audit/checks/H1.py

 succeeded in 0ms:
6503f75cecf19f3cc1a63e3329470d27bb01cd106c4590e12a426685c869fa7e  08-audit/checks/H2.py

 succeeded in 0ms:
e7f5942fa4490547392f2218e5f74cf6a3316cf7d7687c1a69765c4aa7881833  08-audit/checks/I3.py

codex
- BLOCK [08-audit/checks/H1.py:86]: A genuine measured zero with numerator 0 and a valid denominator is rejected as missing data. Fix: distinguish unavailable metrics through their status and provenance, allowing verified zero counts.
- BLOCK [08-audit/checks/H1.py:88]: Fixture-specific minima reject valid coverage; ten complete posts plus the late-read control produced 177 valid values and eight valid hold values, passed measure verification, but failed H1. Fix: enforce the rubric’s post coverage and validate available metrics without additional population minima.
- BLOCK [08-audit/checks/H2.py:26]: `t.find()` checks only the first occurrence of each figure ID, so duplicating a rehearsal figure into the production section passes. Fix: validate every figure occurrence and reject duplicate IDs.
- WARN [08-audit/checks/H2.py:44]: Dashboard-controlled SQL executes without restrictions; `VACUUM INTO '/tmp/outside.db'` can write outside the check’s temporary directory before validation fails. Fix: enforce read-only SELECT execution with an authorizer that rejects attachment and write operations.
- BLOCK [08-audit/checks/H2.py:46]: SQL results are compared with hidden attributes, so displaying `999,999` while retaining the correct `data-value` passes. Fix: parse and validate the rendered figure text against the independently computed value.
- BLOCK [08-audit/checks/H2.py:57]: Counting historical JSONL rows rejects a correct dashboard after an asset correction appends a superseding row. Fix: independently resolve supersession before counting active assets.
- BLOCK [08-audit/checks/H2.py:78]: Invented `pst_nonexistent` winner and loser rows pass because only prefixes and stock phrases are checked. Fix: recompute winners, losers and shared fields from metrics and joined specs.
- BLOCK [08-audit/checks/H2.py:89]: With recorded decisions and a filled reviewer field, this HUMAN row returns pass instead of the required waiting status. Fix: return waiting after successful machine checks.
- BLOCK [08-audit/checks/I1.py:26]: Calibration trusts stored means and validity flags; fabricated summaries and history pass with no anchor assets or calibration ballots. Fix: verify source hashes and recompute calibration rankings from locked raw ballots.
- WARN [08-audit/checks/I1.py:43]: Modality evidence is matched only by judge name, allowing a previous model’s probe to satisfy the current registry. Fix: bind probes to the current backend, model and family and verify their underlying evidence.
- BLOCK [08-audit/checks/I1.py:66]: Real ledgers begin with event `pack`, but expected judges are extracted from `init`; a valid `pack, lock, lock, lock, open` ledger is rejected. Fix: read expected judges from the actual ledger schema.
- BLOCK [08-audit/checks/I1.py:67]: Collecting lock names without verifying order, hashes or ballots accepts an early `open` followed by fabricated locks. Fix: authenticate the ledger and ballot bytes and require all locks before opening.
- BLOCK [08-audit/checks/I1.py:12]: Blind-pack text containing `Fable 5.2` or `prompt_version: creator-v1.0.0` passes the lint despite revealing prohibited attribution. Fix: cover all configured model names and structural prompt-attribution fields.
- BLOCK [08-audit/checks/I2.py:26]: An empty required-example manifest plus `i2_all_types_pass: true` passes without judging anything. Fix: require the complete rubric-defined example inventory before iterating.
- BLOCK [08-audit/checks/I2.py:40]: Scores come from cached verdict summaries; passing summaries with missing ballots, failing raw scores and an arbitrary candidate hash pass. Fix: recompute scores and rankings from authenticated ballots and re-hash the current candidate and pack.
- BLOCK [08-audit/checks/I2.py:45]: An empty ballot or an item without `cites` passes vacuously, and arbitrary last-third text needs no valid position. Fix: require every item and dimension citation and validate positions against the supplied asset.
- BLOCK [08-audit/checks/I2.py:49]: Numeric timestamp `0` is rejected despite being accepted by the underlying video-ballot validator. Fix: validate citation presence and type rather than truthiness.
- BLOCK [08-audit/checks/I3.py:16]: AEO and email records bind only `HUMAN-needed.json`, so changing or deleting the actual pages and drafts leaves approval digests valid. Fix: require and hash every deliverable covered by each human record.
- BLOCK [08-audit/checks/I3.py:49]: Recorded decision states make this HUMAN row return pass, violating the required waiting-only contract. Fix: return waiting after successful machine checks.
- BLOCK [08-audit/checks/I4.py:16]: The check requires `gpt-6-astra`, rejecting the rubric-required `gpt-6.2-astra`. Fix: require the model specified by RUBRIC I4 throughout scoring and transcript validation.
- BLOCK [08-audit/checks/I4.py:24]: Transcript properties are trusted from the scorecard; eight references to the same Python source file with matching hashes and asserted flags pass as independent sessions. Fix: parse each expected session transcript and independently verify its model, sandbox, completion and accessed evidence.
- BLOCK [08-audit/checks/I4.py:31]: `cmp["rows"]` counts rubric rows rather than submitted Astra judgments; empty Astra rows with `missing: []` pass when code rows fail and both totals are zero. Fix: independently require exactly one valid Astra judgment for every expected row.

TOKEN 08-audit/checks/H1.py@7e5586afae4a7b9b
TOKEN 08-audit/checks/H2.py@6503f75cecf19f3c
TOKEN 08-audit/checks/I1.py@ded9828eb0d694b5
TOKEN 08-audit/checks/I2.py@9d4f1bdbc0a97f0e
TOKEN 08-audit/checks/I3.py@e7f5942fa4490547
TOKEN 08-audit/checks/I4.py@f19187b41ad25d54
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
184,006
- BLOCK [08-audit/checks/H1.py:86]: A genuine measured zero with numerator 0 and a valid denominator is rejected as missing data. Fix: distinguish unavailable metrics through their status and provenance, allowing verified zero counts.
- BLOCK [08-audit/checks/H1.py:88]: Fixture-specific minima reject valid coverage; ten complete posts plus the late-read control produced 177 valid values and eight valid hold values, passed measure verification, but failed H1. Fix: enforce the rubric’s post coverage and validate available metrics without additional population minima.
- BLOCK [08-audit/checks/H2.py:26]: `t.find()` checks only the first occurrence of each figure ID, so duplicating a rehearsal figure into the production section passes. Fix: validate every figure occurrence and reject duplicate IDs.
- WARN [08-audit/checks/H2.py:44]: Dashboard-controlled SQL executes without restrictions; `VACUUM INTO '/tmp/outside.db'` can write outside the check’s temporary directory before validation fails. Fix: enforce read-only SELECT execution with an authorizer that rejects attachment and write operations.
- BLOCK [08-audit/checks/H2.py:46]: SQL results are compared with hidden attributes, so displaying `999,999` while retaining the correct `data-value` passes. Fix: parse and validate the rendered figure text against the independently computed value.
- BLOCK [08-audit/checks/H2.py:57]: Counting historical JSONL rows rejects a correct dashboard after an asset correction appends a superseding row. Fix: independently resolve supersession before counting active assets.
- BLOCK [08-audit/checks/H2.py:78]: Invented `pst_nonexistent` winner and loser rows pass because only prefixes and stock phrases are checked. Fix: recompute winners, losers and shared fields from metrics and joined specs.
- BLOCK [08-audit/checks/H2.py:89]: With recorded decisions and a filled reviewer field, this HUMAN row returns pass instead of the required waiting status. Fix: return waiting after successful machine checks.
- BLOCK [08-audit/checks/I1.py:26]: Calibration trusts stored means and validity flags; fabricated summaries and history pass with no anchor assets or calibration ballots. Fix: verify source hashes and recompute calibration rankings from locked raw ballots.
- WARN [08-audit/checks/I1.py:43]: Modality evidence is matched only by judge name, allowing a previous model’s probe to satisfy the current registry. Fix: bind probes to the current backend, model and family and verify their underlying evidence.
- BLOCK [08-audit/checks/I1.py:66]: Real ledgers begin with event `pack`, but expected judges are extracted from `init`; a valid `pack, lock, lock, lock, open` ledger is rejected. Fix: read expected judges from the actual ledger schema.
- BLOCK [08-audit/checks/I1.py:67]: Collecting lock names without verifying order, hashes or ballots accepts an early `open` followed by fabricated locks. Fix: authenticate the ledger and ballot bytes and require all locks before opening.
- BLOCK [08-audit/checks/I1.py:12]: Blind-pack text containing `Fable 5.2` or `prompt_version: creator-v1.0.0` passes the lint despite revealing prohibited attribution. Fix: cover all configured model names and structural prompt-attribution fields.
- BLOCK [08-audit/checks/I2.py:26]: An empty required-example manifest plus `i2_all_types_pass: true` passes without judging anything. Fix: require the complete rubric-defined example inventory before iterating.
- BLOCK [08-audit/checks/I2.py:40]: Scores come from cached verdict summaries; passing summaries with missing ballots, failing raw scores and an arbitrary candidate hash pass. Fix: recompute scores and rankings from authenticated ballots and re-hash the current candidate and pack.
- BLOCK [08-audit/checks/I2.py:45]: An empty ballot or an item without `cites` passes vacuously, and arbitrary last-third text needs no valid position. Fix: require every item and dimension citation and validate positions against the supplied asset.
- BLOCK [08-audit/checks/I2.py:49]: Numeric timestamp `0` is rejected despite being accepted by the underlying video-ballot validator. Fix: validate citation presence and type rather than truthiness.
- BLOCK [08-audit/checks/I3.py:16]: AEO and email records bind only `HUMAN-needed.json`, so changing or deleting the actual pages and drafts leaves approval digests valid. Fix: require and hash every deliverable covered by each human record.
- BLOCK [08-audit/checks/I3.py:49]: Recorded decision states make this HUMAN row return pass, violating the required waiting-only contract. Fix: return waiting after successful machine checks.
- BLOCK [08-audit/checks/I4.py:16]: The check requires `gpt-6-astra`, rejecting the rubric-required `gpt-6.2-astra`. Fix: require the model specified by RUBRIC I4 throughout scoring and transcript validation.
- BLOCK [08-audit/checks/I4.py:24]: Transcript properties are trusted from the scorecard; eight references to the same Python source file with matching hashes and asserted flags pass as independent sessions. Fix: parse each expected session transcript and independently verify its model, sandbox, completion and accessed evidence.
- BLOCK [08-audit/checks/I4.py:31]: `cmp["rows"]` counts rubric rows rather than submitted Astra judgments; empty Astra rows with `missing: []` pass when code rows fail and both totals are zero. Fix: independently require exactly one valid Astra judgment for every expected row.

TOKEN 08-audit/checks/H1.py@7e5586afae4a7b9b
TOKEN 08-audit/checks/H2.py@6503f75cecf19f3c
TOKEN 08-audit/checks/I1.py@ded9828eb0d694b5
TOKEN 08-audit/checks/I2.py@9d4f1bdbc0a97f0e
TOKEN 08-audit/checks/I3.py@e7f5942fa4490547
TOKEN 08-audit/checks/I4.py@f19187b41ad25d54
VERDICT: FINDINGS
